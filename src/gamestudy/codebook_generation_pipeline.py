"""Frozen Codebook generation requests; sequential, explicit paid approval, no retry."""
import json, hashlib, time, math, re
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL
from .codebook_schemas_v02 import EntityCard
from .codebook_builder_v02 import CLASS_RULES
from .usage_tracker import calculate_usage_cost

def dump(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
def digest(x):
    return hashlib.sha256(dump(x).encode('utf-8')).hexdigest()
def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))
def freeze(p,x):
    b=dump(x).encode('utf-8'); p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        if p.read_bytes()!=b: raise ValueError(f'Frozen artifact differs: {p}')
    else:
        with p.open('xb') as f: f.write(b)
def prepare_generation(run_dir, entities, pilot, examples_path, policy_path, system_prompt, *, experiment_id, batch_size, prices, usd_rub_rate, model_id='deepseek-flash', max_output_tokens=10000):
    d=Path(run_dir); fields=['entity_id','display_code','class_id','name_ru','definition_short']
    targets=entities[fields].to_dict('records'); context=pilot[fields].to_dict('records')
    lookup={r['entity_id']:r for r in context}
    if not targets or batch_size<1 or len(lookup)!=len(context) or len({r['entity_id'] for r in targets})!=len(targets): raise ValueError('Invalid input')
    if any(lookup.get(r['entity_id'])!=r for r in targets): raise ValueError('Baseline mismatch')
    examples=[EntityCard.model_validate_json(l).model_dump(mode='json') for l in Path(examples_path).read_text(encoding='utf-8-sig').splitlines() if l.strip()]
    policy=Path(policy_path).read_text(encoding='utf-8-sig')
    items=[]
    for i in range(0,len(targets),batch_size):
        chunk=targets[i:i+batch_size]; ids={r['entity_id'] for r in chunk}; classes={r['class_id'] for r in chunk}
        # Full compact pilot registry supplies real IDs; examples vary with classes in batch.
        ex=[r for r in examples if r['class_id'] in classes]
        payload=dict(entities=chunk,pilot_reference=context,class_rules=CLASS_RULES,calibration_examples=ex,policy=policy,card_schema=EntityCard.model_json_schema(),output_format={'cards':['one complete EntityCard per target, no other keys']},review_lessons='Specify observable tests, scope and counting rules; distinguish GM rule vs GD organized route vs GS coordinated system; separate PE construct from observed achievement; references must use supplied IDs. Examples are drafts, not gold standards.')
        messages=[{'role':'system','content':system_prompt},{'role':'user','content':dump(payload)}]
        a=dict(experiment_id=experiment_id,model_id=model_id,max_output_tokens=max_output_tokens,prices=prices,usd_rub_rate=usd_rub_rate,entities=chunk,messages=messages)
        rid=str(uuid5(NAMESPACE_URL,'gamestudy:codebook:'+digest(a))); a['request_id']=rid
        estimate=( (len(dump(messages).encode('utf-8'))+512)*prices['input_cache_miss']+max_output_tokens*prices['output'])/1e6*usd_rub_rate
        item=dict(request_id=rid,filename=rid+'.json',sha256=digest(a),entities=len(chunk),reserved_rub=estimate)
        freeze(d/item['filename'],a); items.append(item)
    freeze(d/'manifest.json',dict(experiment_id=experiment_id,requests=items)); return items

def validate_cards(payload, artifact):
    if not isinstance(payload,dict) or set(payload)!= {'cards'} or not isinstance(payload['cards'],list): raise ValueError('Expected cards array only')
    cards=[EntityCard.model_validate(r) for r in payload['cards']]
    expected={r['entity_id']:r for r in artifact['entities']}
    if len(cards)!=len(expected) or {c.entity_id for c in cards}!=set(expected): raise ValueError('Missing or duplicate IDs')
    allowed={r['entity_id'] for r in json.loads(artifact['messages'][1]['content'])['pilot_reference']}
    for c in cards:
        r=expected[c.entity_id]
        if c.class_id!=r['class_id'] or c.definition_short!=r['definition_short']: raise ValueError('Canonical metadata mismatch '+c.entity_id)
        if len(set(c.observation_modes))!=len(c.observation_modes): raise ValueError('Duplicate modes')
        if not set(re.findall(r'GST-\d{6}',c.boundary))<=allowed: raise ValueError('Unknown boundary ID')
    return {'cards':[c.model_dump(mode='json') for c in cards]}

def execute_generation(run_dir, request_id, ledger, secrets_path, *, scope='codebook_generation_v01', scope_limit=50, approved=False):
    d=Path(run_dir); item=next(r for r in read(d/'manifest.json')['requests'] if r['request_id']==request_id); a=read(d/item['filename'])
    if digest(a)!=item['sha256'] or a['request_id']!=request_id: raise ValueError('Frozen request mismatch')
    out=d/'results'/request_id; result=out/'validated_response.json'
    if result.exists(): return validate_cards(read(result),a)
    if not approved: raise PermissionError('Paid request not approved')
    if out.exists() and any(out.iterdir()): raise PermissionError('Existing attempt; inspect manually')
    from dotenv import dotenv_values
    from openai import OpenAI
    key=dotenv_values(secrets_path).get('DEEPSEEK_API_KEY')
    if not key: raise ValueError('Missing DeepSeek credentials')
    client=OpenAI(api_key=key,base_url='https://api.deepseek.com',max_retries=0,timeout=180)
    estimate=((len(dump(a['messages']).encode('utf-8'))+512)*a['prices']['input_cache_miss']+a['max_output_tokens']*a['prices']['output'])/1e6*a['usd_rub_rate']
    ledger.reserve(request_id,scope,estimate,scope_limit)
    freeze(out/'attempt_started.json',dict(request_id=request_id,reserved_rub=estimate,sha256=item['sha256']))
    start=time.monotonic()
    response=client.chat.completions.create(model=a['model_id'],messages=a['messages'],max_tokens=a['max_output_tokens'],response_format={'type':'json_object'},stream=False,extra_body={'thinking':{'type':'disabled'}})
    raw=response.model_dump(mode='json'); freeze(out/'raw_response.json',raw)
    freeze(out/'usage.json',dict(elapsed_seconds=time.monotonic()-start,actual_model=raw.get('model'),usage=raw.get('usage')))
    if raw.get('usage') is None: raise ValueError('Missing usage; reservation retained')
    cost=calculate_usage_cost(raw['usage'],a['prices'],a['usd_rub_rate']); freeze(out/'cost.json',cost); ledger.settle(request_id,cost['estimated_cost_rub'])
    choice=raw['choices'][0]
    if choice['finish_reason']!='stop': raise ValueError('Incomplete response; raw preserved')
    validated=validate_cards(json.loads(choice['message']['content']),a); freeze(result,validated); return validated

def collect_generation(run_dir):
    d=Path(run_dir); cards=[]; usage=[]
    for item in read(d/'manifest.json')['requests']:
        a=read(d/item['filename']); rid=item['request_id']; out=d/'results'/rid
        if digest(a)!=item['sha256']: raise ValueError('Frozen request mismatch')
        cards.extend(validate_cards(read(out/'validated_response.json'),a)['cards'])
        u=read(out/'usage.json'); usage.append(dict(request_id=rid,entities=item['entities'],actual_model=u['actual_model'],elapsed_seconds=u['elapsed_seconds'],**read(out/'cost.json')))
    return cards,usage
