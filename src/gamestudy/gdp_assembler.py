"""Deterministic assembly of GDP 1.1 from a reduced creative contract.
Historical repair requires explicit approval; no invented topic/entity identifiers.
"""
from copy import deepcopy
from collections import Counter

class TopicCoverageError(ValueError):
    pass

VERSION = 'gdp-assembler-v01'
FIXED_FIELDS = ('schema_version','profile_id','discipline','primary_genre_id','depth','competition','validation_status')

def creative_schema(schema):
    schema=deepcopy(schema)
    for key in FIXED_FIELDS:
        schema['properties'].pop(key)
        schema['required'].remove(key)
    topic=schema['$defs']['TopicIntegration']
    topic['properties'].pop('mechanic_ids')
    topic['required'].remove('mechanic_ids')
    return schema

def _assemble_gdp(response,payload,*,historical=False):
    """For historical replay preserve substantive mismatches for validator.
    Caller must explicitly authorize using forward topic links for old plans.
    """
    if not isinstance(response,dict) or not isinstance(response.get("mechanics"),list) or not isinstance(response.get("topic_integration"),list):
        raise ValueError("Assembler: expected JSON object with mechanics and topic_integration arrays")
    result=deepcopy(response); log=[]
    p=payload['discipline_profile']; c=payload['teacher_configuration']; g=payload['genre_selection']
    fixed={'schema_version':'1.1','profile_id':p['profile_id'],'discipline':p['title'],
           'primary_genre_id':g['primary']['genre_id'],'depth':c['depth'],'competition':c['competition'],
           'validation_status':'PENDING_HUMAN_REVIEW'}
    def set_field(obj,key,value,path):
        if key not in obj or obj[key]!=value:
            log.append({'action':'NORMALIZE_RETURNED_FIELD' if key in obj else 'DERIVE_FIELD','path':path,'before_present':key in obj,'before':deepcopy(obj.get(key)),'after':deepcopy(value)})
            obj[key]=deepcopy(value)
    for key,value in fixed.items():
        # Never silently hide a conflicting explicit setting, except canonical title
        # in a historical plan with a matching profile identity.
        if key in result and result[key]!=value:
            if not (key=='discipline' and result.get('profile_id',p['profile_id'])==p['profile_id']):
                raise ValueError(f'Assembler: conflicting explicit {key}; manual review required')
        if historical and key not in result and key!='discipline':
            raise ValueError(f'Assembler: historical field missing: {key}')
        set_field(result,key,value,key)
    if c['scope']=='entire_course' and not result.get('topic_integration'):
        raise ValueError('Assembler: topic integration missing')
    known={t['topic_id'] for t in p['topics']}
    forward={}; mids=set()
    for m in result['mechanics']:
        mid=m['mechanic_id']; tids=m['topic_ids']
        if mid in mids or not tids or len(tids)!=len(set(tids)) or not set(tids)<=known:
            raise ValueError(f'Assembler: invalid mechanic/topic IDs: {mid}')
        mids.add(mid)
        for tid in tids: forward.setdefault(tid,[]).append(mid)
    counts=Counter(t['topic_id'] for t in result['topic_integration'])
    problems=[]
    duplicates=sorted(tid for tid,n in counts.items() if n>1)
    unknown=sorted(set(counts)-known)
    uncovered=sorted((set(counts)&known)-set(forward))
    missing=sorted(set(forward)-set(counts))
    if duplicates: problems.append('duplicate integration topics: '+', '.join(duplicates))
    if unknown: problems.append('unknown integration topics: '+', '.join(unknown))
    if uncovered: problems.append('integration topics without mechanics: '+', '.join(uncovered))
    if missing: problems.append('missing integration descriptions: '+', '.join(missing))
    if c['scope']=='entire_course':
        unassigned=sorted(known-set(forward))
        if unassigned: problems.append('uncovered RPD topics: '+', '.join(unassigned))
    if problems: raise TopicCoverageError('Assembler: '+'; '.join(problems))
    seen=set()
    for i,t in enumerate(result['topic_integration']):
        tid=t['topic_id']
        seen.add(tid)
        old=t.get('mechanic_ids')
        if old is not None:
            if len(old)!=len(set(old)) or not set(old)<=mids:
                raise ValueError(f'Assembler: invalid historical reverse links: {tid}')
        prev_len=len(log)
        set_field(t,'mechanic_ids',forward[tid],f'topic_integration.{i}.mechanic_ids')
        if len(log)>prev_len:
            log[-1].update(topic_id=tid,added=sorted(set(forward[tid])-set(old or [])),removed=sorted(set(old or [])-set(forward[tid])),reason='Derived from mechanics.topic_ids; semantic review remains required')
    if seen!=set(forward): raise ValueError('Assembler: missing topic integration descriptions')
    if c['scope']=='entire_course' and seen!=known: raise ValueError('Assembler: incomplete course coverage')
    return result,log

def assemble_gdp(response,payload,*,historical=False):
    try:
        return _assemble_gdp(response,payload,historical=historical)
    except (KeyError,TypeError,AttributeError,IndexError) as exc:
        raise ValueError("Assembler: malformed response or payload structure") from exc
