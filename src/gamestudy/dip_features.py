"""Compute dynamic matching without modifying baseline artifacts."""
import copy
from pathlib import Path
import numpy as np
import pandas as pd
from .gdp_recommender import read_json
from .dip_pipeline import validate_profile

def attach_profile(engine,root,profile,model):
    validate_profile(profile); root=Path(root); dip=root/'data/discipline_intelligence'
    fc=read_json(dip/'features/feature_config_v01.json'); mc=read_json(dip/'matching/matching_config_v01.json')
    e=copy.copy(engine); pid=profile['profile_id']; e.profiles={**engine.profiles,pid:copy.deepcopy(profile)}
    topics=profile['topics']; texts=[]; features=[]
    control=set(profile['assessment']['current']); control.add(profile['assessment']['final'])
    for t in topics:
        text=' '.join([t['title'],t['content_summary'],*[a for a in t['activities'] if a not in control]])
        norm=text.lower().replace('ё','е')
        features.append({k:int(any(s.lower().replace('ё','е') in norm for s in fc['feature_definitions'][k])) for k in fc['feature_columns']})
        links=set(t['indicator_codes']); outcomes=[o for c in profile['competencies'] if c['indicator'] in links or c['code'] in links for o in c['outcomes']]
        texts.append('query: '+text+' '+' '.join(outcomes))
    f=pd.DataFrame(features).mean(); e.features=engine.features.drop(index=pid,errors='ignore').copy(); e.features.loc[pid]=f
    index=pd.read_csv(dip/'matching/game_entity_index_v01.csv'); ids=index.entity_id.tolist()
    emb=np.load(dip/'matching/game_entity_embeddings_v01.npy',allow_pickle=False)
    if len(ids)!=len(set(ids)) or set(ids)!=set(engine.cards) or emb.shape!=(len(ids),fc['embedding_dimension']): raise ValueError('Несогласованный индекс embeddings')
    q=np.asarray(model.encode(texts,normalize_embeddings=True)); emb=emb/np.linalg.norm(emb,axis=1,keepdims=True)
    sim=q@emb.T
    if not np.isfinite(sim).all(): raise ValueError('Некорректные embeddings')
    top=np.argsort(-sim,axis=1,kind='stable')[:,:mc['top_k_per_topic']]; w=mc['aggregation_weights']; rows=[]
    for j,eid in enumerate(ids):
        vals=sim[:,j]; mean=float(vals.mean()); top3=float(np.sort(vals)[-3:].mean()); coverage=float(np.mean(np.any(top==j,axis=1))); best=topics[int(vals.argmax())]
        score=w['mean_similarity']*(mean+1)/2+w['top3_mean_similarity']*(top3+1)/2+w['topic_coverage']*coverage
        rows.append(dict(profile_id=pid,discipline=profile['title'],entity_id=eid,class_id=engine.cards[eid]['class_id'],entity_definition=engine.cards[eid]['definition_short'],topic_count=len(topics),mean_similarity=mean,max_similarity=float(vals.max()),top3_mean_similarity=top3,topic_coverage=coverage,best_topic=best['title'],best_topic_uid=pid+':'+best['topic_id'],semantic_score=score))
    r=pd.DataFrame(rows).sort_values(['semantic_score','entity_id'],ascending=[False,True]); r['discipline_rank']=range(1,len(r)+1)
    e.candidates=pd.concat([engine.candidates[engine.candidates.profile_id!=pid],r],ignore_index=True)
    e.transfer=engine.transfer.drop(index=pid,errors='ignore').copy()
    mapping=engine.design['transfer_mapping']; scores={eid:float(np.mean([f[k] for k,values in mapping.items() if eid in values])) if any(eid in values for values in mapping.values()) else 0. for eid in ids}
    e.transfer.loc[pid]=pd.Series(scores)
    return e
