"""Conservative reference removal; no semantic reclassification."""
import copy

def recover_references(response,payload):
    """Only remove unsupported GIP links; never change design or invent evidence."""
    result=copy.deepcopy(response); log=[]
    for i,m in enumerate(result.get('mechanics',[])):
        if 'topic_ids_note' in m:
            log.append({'action':'DROP_KNOWN_EXTRA_FIELD','path':f'mechanics.{i}.topic_ids_note','before':m.pop('topic_ids_note'),'after':None})
    cards={c['entity_id']:c for c in payload['game_entity_candidates']}
    mechanics={m['mechanic_id']:m for m in result['mechanics']}
    refs=[]
    for r in result['game_research_references']:
        valid=all(mid in mechanics and r['entity_id'] in mechanics[mid]['entity_ids'] for mid in r['mechanic_ids'])
        supported=any(e['app_id']==r['app_id'] and e['game_name']==r['game_name'] and set(r['evidence_ids'])<=set(e['evidence_ids']) for e in cards.get(r['entity_id'],{}).get('game_evidence',[]))
        if valid and supported: refs.append(r)
        else: log.append({'action':'DROP_UNSUPPORTED_GIP_REFERENCE','before':r,'after':None})
    result['game_research_references']=refs
    return result,log

