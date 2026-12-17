"""Structural and referential validation; not semantic or pedagogical validation."""
from .gdp_schemas import GamificationDesignPlan

def validate_gdp(response,payload):
    plan=GamificationDesignPlan.model_validate(response)
    p=payload['discipline_profile']; c=payload['teacher_configuration']; g=payload['genre_selection']
    errors=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
    def unique(xs): return len(xs)==len(set(xs))
    cards={x['entity_id']:x for x in payload['game_entity_candidates']}
    topics={t['topic_id'] for t in p['topics']}
    check(plan.profile_id==p['profile_id'],'profile_id mismatch')
    check(plan.discipline==p['title'],'discipline mismatch')
    check(plan.primary_genre_id==g['primary']['genre_id'],'primary genre mismatch')
    check(unique(plan.secondary_genre_ids) and set(plan.secondary_genre_ids)<={x['genre_id'] for x in g['secondary_candidates']},'invalid secondary genres')
    check(plan.depth==c['depth'] and plan.competition==c['competition'],'depth or competition mismatch')
    check(set(plan.required_tools)<=set(c['tools']),'unsupported tools')
    modes={'adaptation':{'ADAPTATION'},'combination':{'ADAPTATION','COMBINATION'},'experimental':{'ADAPTATION','COMBINATION','EXPERIMENTAL'}}
    mechanics={m.mechanic_id:m for m in plan.mechanics}
    check(len(mechanics)==len(plan.mechanics),'duplicate mechanic IDs')
    for m in plan.mechanics:
        check(unique(m.entity_ids) and set(m.entity_ids)<=cards.keys(),f'{m.mechanic_id}: invalid entity IDs {sorted(set(m.entity_ids)-cards.keys())}')
        check(unique(m.topic_ids) and set(m.topic_ids)<=topics,f'{m.mechanic_id}: invalid topic IDs')
        check(m.design_type in modes[c['mechanics_mode']],f'{m.mechanic_id}: forbidden design type')
        if m.design_type=='COMBINATION': check(len(set(m.entity_ids))>=2,f'{m.mechanic_id}: combination requires two entities')
    forward={(m.mechanic_id,t) for m in plan.mechanics for t in m.topic_ids}
    reverse={(mid,t.topic_id) for t in plan.topic_integration for mid in t.mechanic_ids}
    check(forward==reverse,f'inconsistent mechanic-topic links: {sorted(forward^reverse)}')
    tids=[t.topic_id for t in plan.topic_integration]
    check(unique(tids) and set(tids)<=topics,'invalid integration topics')
    for t in plan.topic_integration: check(unique(t.mechanic_ids),f'{t.topic_id}: duplicate mechanic references')
    if c['scope']=='entire_course': check(set(tids)==topics,'incomplete course coverage')
    for r in plan.game_research_references:
        ev=cards.get(r.entity_id,{}).get('game_evidence',[])
        check(unique(r.evidence_ids) and any(e['app_id']==r.app_id and e['game_name']==r.game_name and set(r.evidence_ids)<=set(e['evidence_ids']) for e in ev),'unsupported GIP reference: '+r.entity_id)
        check(unique(r.mechanic_ids) and all(mid in mechanics and r.entity_id in mechanics[mid].entity_ids for mid in r.mechanic_ids),'GIP mechanic mismatch: '+r.entity_id)
    if errors: raise ValueError('\n'.join(errors))
    return plan
