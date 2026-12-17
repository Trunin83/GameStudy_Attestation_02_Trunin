"""GameStudy pilot: frozen requests, budget-controlled execution, structural validation."""
import json, hashlib, time
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL
from .gip_schemas import GameClaim, EntityAnnotation, GameEvidence, BLOCKS
from .codebook_generation_pipeline import freeze, read, dump
from .usage_tracker import calculate_usage_cost


def validate_response(response, request):
    p = json.loads(request['messages'][1]['content'])
    app = p['app_id']
    cards = {c['entity_id']: c for c in p['codebook']}
    evidence = {}
    for row in p['evidence']:
        e = GameEvidence.model_validate({k:v for k,v in row.items() if k != 'chunk_id'})
        if e.app_id != app or e.evidence_id in evidence or hashlib.sha256(e.evidence_text.encode()).hexdigest() != e.content_sha256:
            raise ValueError('Invalid evidence registry')
        evidence[e.evidence_id] = e
    def keys(row, required):
        if not isinstance(row, dict) or set(row) != set(required.split()):
            raise ValueError('Unexpected fields: '+str(row)[:200])
    def refs(ids, required=False):
        if not isinstance(ids,list) or any(not isinstance(i,str) for i in ids) or len(ids)!=len(set(ids)) or not set(ids)<=evidence.keys() or (required and not ids):
            raise ValueError('Invalid evidence references')
    def uid(kind, value):
        return str(uuid5(NAMESPACE_URL, f'gamestudy:pilot:{app}:{kind}:{dump(value)}'))
    keys(response,'claims annotations')
    if not isinstance(response['claims'],list) or not isinstance(response['annotations'],list):
        raise ValueError('Expected arrays')
    claims=[]; annotations=[]; decisions=[]; seen=set()
    for c in response['claims']:
        keys(c,'block statement context evidence_ids'); refs(c['evidence_ids'],True)
        if c['block'] in ('psychological_effects','technologies','game_dynamics'):
            status='REVIEW_REQUIRED'
        else: status='PROVISIONAL'
        claims.append(GameClaim.model_validate(dict(c,app_id=app,claim_id=uid('claim',c),status=status)).model_dump(mode='json'))
    if len({c['claim_id'] for c in claims}) != len(claims): raise ValueError('Duplicate claims')
    for a in response['annotations']:
        keys(a,'entity_id context claim_type presence intensity observation_mode evidence_ids criterion_decisions rationale')
        eid=a['entity_id']; card=cards[eid]
        if eid in seen: raise ValueError('Duplicate entity '+eid)
        seen.add(eid)
        if a['presence'] is not None and (type(a['presence']) is not int or a['presence']!=1): raise ValueError('Only 1 or null permitted')
        if a['intensity'] is not None or a['observation_mode']!='OBS01': raise ValueError('Invalid mode or intensity')
        refs(a['evidence_ids'],a['presence']==1)
        expected={c['criterion_id'] for c in card['inclusion_criteria']}
        verdicts={}; aid=uid('annotation',eid)
        if not isinstance(a['criterion_decisions'],list): raise ValueError('Criteria array required')
        for d in a['criterion_decisions']:
            keys(d,'criterion_id decision evidence_ids rationale')
            cid=d['criterion_id']; v=d['decision']
            if cid not in expected or cid in verdicts or v not in ('MET','NOT_MET','UNKNOWN'): raise ValueError('Invalid criterion '+eid)
            if not isinstance(d['rationale'],str) or not d['rationale'].strip(): raise ValueError('Missing criterion rationale')
            refs(d['evidence_ids'],v=='MET')
            if not set(d['evidence_ids'])<=set(a['evidence_ids']): raise ValueError('Criterion evidence not in annotation')
            verdicts[cid]=v; decisions.append(dict(d,annotation_id=aid,app_id=app,entity_id=eid))
        if set(verdicts)!=expected: raise ValueError('Incomplete criteria '+eid)
        if a['presence']==1:
            if card['class_id'] in ('PE','TS','DY') or a['claim_type'] not in ('AVAILABLE','DOCUMENTED') or 'OBS01' not in card['observation_modes']:
                raise ValueError('Unsupported positive for store-only pilot '+eid)
            if card['class_id']=='GI' and a['claim_type']!='AVAILABLE': raise ValueError('GI requires AVAILABLE in pilot')
        row=dict(a,criterion_decisions=verdicts,app_id=app,annotation_id=aid,status='PROVISIONAL' if a['presence']==1 else 'REVIEW_REQUIRED')
        annotations.append(EntityAnnotation.model_validate(row).model_dump(mode='json'))
    if seen!=set(cards): raise ValueError('Incomplete annotation coverage')
    return dict(claims=claims,annotations=annotations,criterion_decisions=decisions)


def execute_identification(run_dir, app_id, ledger, secrets_path, *, prices, usd_rub_rate=100, scope_limit=30, approved=False, max_output_tokens=14000):
    d=Path(run_dir); item=next(i for i in read(d/'request_inventory.json') if i['app_id']==app_id)
    raw_request=(d/item['filename']).read_bytes()
    if hashlib.sha256(raw_request).hexdigest()!=item['sha256']: raise ValueError('Request hash mismatch')
    req=json.loads(raw_request); p=json.loads(req['messages'][1]['content'])
    if p['app_id']!=app_id or len(p['codebook'])!=20 or len({c['entity_id'] for c in p['codebook']})!=20: raise ValueError('Invalid pilot scope')
    # Preserve original request; record exact amended execution payload separately.
    req['messages'][0]['content'] += '\nПилот OBS01: для PE, TS, DY presence всегда null. Для GI положительный результат только AVAILABLE. Для остальных положительный результат AVAILABLE или DOCUMENTED. evidence_ids аннотации включает все ссылки её критериев. criterion_decisions — массив, каждый Ixx ровно один раз. Для неподтверждённых решений null, не 0. Не выдавай утверждения о измеренных эффектах, алгоритмах или динамике как установленные факты. Ответ только claims и annotations.'
    artifact=dict(request=req,original_sha256=item['sha256'],prices=prices,usd_rub_rate=usd_rub_rate,max_output_tokens=max_output_tokens)
    rid=str(uuid5(NAMESPACE_URL,'gamestudy:gip:'+dump(artifact)))
    out=d/'results'/rid
    result=out/'validated_response.json'
    if result.exists(): return validate_response(read(out/'parsed_response.json'),req),read(out/'cost.json'),rid
    if not approved: raise PermissionError('Paid request not approved')
    if out.exists() and any(out.iterdir()): raise PermissionError('Existing attempt; inspect saved response; no retry')
    from dotenv import dotenv_values
    from openai import OpenAI
    key=dotenv_values(secrets_path).get('DEEPSEEK_API_KEY')
    if not key: raise ValueError('Missing DeepSeek credentials')
    client=OpenAI(api_key=key,base_url='https://api.deepseek.com',max_retries=0,timeout=180)
    estimate=((len(dump(req['messages']).encode('utf-8'))+512)*prices['input_cache_miss']+max_output_tokens*prices['output'])/1e6*usd_rub_rate
    ledger.reserve(rid,'gip_identification_pilot_v01',estimate,scope_limit)
    freeze(out/'execution_request.json',artifact)
    freeze(out/'attempt_started.json',dict(request_id=rid,reserved_rub=estimate))
    start=time.monotonic()
    r=client.chat.completions.create(model=req['model_id'],messages=req['messages'],max_tokens=max_output_tokens,response_format={'type':'json_object'},stream=False,extra_body={'thinking':{'type':'disabled'}})
    raw=r.model_dump(mode='json'); freeze(out/'raw_response.json',raw)
    freeze(out/'usage.json',dict(elapsed_seconds=time.monotonic()-start,actual_model=raw.get('model'),usage=raw.get('usage')))
    if raw.get('usage') is None: raise ValueError('Missing usage; reservation retained')
    cost=calculate_usage_cost(raw['usage'],prices,usd_rub_rate); freeze(out/'cost.json',cost); ledger.settle(rid,cost['estimated_cost_rub'])
    choice=raw['choices'][0]
    if choice['finish_reason']!='stop': raise ValueError('Incomplete response; raw preserved')
    parsed=json.loads(choice['message']['content']); freeze(out/'parsed_response.json',parsed)
    validated=validate_response(parsed,req); freeze(result,validated)
    return validated,cost,rid
