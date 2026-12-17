"""Reusable implementation of GameStudy hybrid ranking V01 for existing DIP profiles."""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class TeacherConfiguration(BaseModel):
    model_config = ConfigDict(extra='forbid')
    goals: list[Literal['application','engagement','autonomy','teamwork','decision_making','assessment']] = Field(default_factory=lambda:['application'], min_length=1)
    genre: Literal['auto','G01','G02','G03','G04','G05','G06','G07','G08']='auto'
    depth: int=Field(3,ge=1,le=5)
    competition: int=Field(2,ge=0,le=4)
    mechanics_mode: Literal['adaptation','combination','experimental']='combination'
    students: int=Field(25,ge=1,le=1000)
    group_mode: Literal['individual','team','mixed']='mixed'
    audience_description: str=''
    tools: list[Literal['paper','cards','board','messenger']]=Field(default_factory=lambda:['paper','cards','board','messenger'])
    scope: Literal['practice','lectures','self_study','entire_course']='practice'
    workload: Literal['low','medium','high']='medium'
    additional_constraints: str=''
    separate_academic_assessment: Literal[True]=True

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class GDPRecommender:
    def __init__(self, project_root):
        root=Path(project_root)
        dip=root/'data/discipline_intelligence'; gdp=root/'data/gamification_design'
        self.design=read_json(gdp/'config/gamification_design_config_v01.json')
        self.hybrid=read_json(gdp/'config/hybrid_ranking_config_v01.json')
        self.profiles={p['profile_id']:p for p in read_json(dip/'profiles/discipline_profiles_v03.json')}
        cp=root/'codebook/working/operational_v01/export/full_pilot_consolidated_v02/full_pilot_codebook_clean.jsonl'
        cards=[json.loads(line) for line in cp.read_text(encoding='utf-8-sig').splitlines() if line.strip()]
        self.cards={c['entity_id']:c for c in cards}
        if len(self.cards)!=len(cards): raise ValueError('Duplicate Codebook IDs')
        for c in cards:
            for k in ('inclusion','exclusions','boundary','operational_definition','evidence_requirement'):
                if not c.get(k): raise ValueError(f'Missing {k}: {c["entity_id"]}')
        fc=read_json(dip/'features/feature_config_v01.json'); mc=read_json(dip/'matching/matching_config_v01.json')
        if mc['codebook_sha256']!=sha(cp) or mc['dataset_sha256']!=sha(dip/'profiles/discipline_profiles_v03.json') or fc['dataset_sha256']!=mc['dataset_sha256']:
            raise ValueError('Research input hash mismatch')
        self.features=pd.read_csv(dip/'features/educational_features_v01.csv').groupby('profile_id')[fc['feature_columns']].mean()
        self.candidates=pd.read_csv(dip/'matching/discipline_entity_candidates_v01.csv')
        self.transfer=pd.read_csv(gdp/'datasets/discipline_transfer_scores_v01.csv',index_col='profile_id')
        self.genres=self.design['genres']; self.goals=self.design['goal_mapping']
        self.competitive=set(self.hybrid['competitive_entity_ids']); self.cooperative=set(self.hybrid['cooperative_entity_ids'])
        if set(self.features.index)!=set(self.profiles) or set(self.transfer.index)!=set(self.profiles) or set(self.transfer.columns)!=set(self.cards): raise ValueError('Profile or transfer registry mismatch')
        if self.candidates.duplicated(['profile_id','entity_id']).any(): raise ValueError('Duplicate candidate pairs')
        for pid in self.profiles:
            if set(self.candidates.loc[self.candidates.profile_id==pid,'entity_id'])!=set(self.cards): raise ValueError(f'Incomplete candidates: {pid}')
        for g in self.genres:
            if not set(g['core_entities'])<=self.cards.keys() or not set(g['features'])<=set(self.features.columns): raise ValueError('Invalid genre registry')
        if not all(set(ids)<=self.cards.keys() for ids in self.goals.values()): raise ValueError('Invalid goal registry')
        evidence_path=gdp/'datasets/gip_positive_evidence_v01.json'
        self.evidence=read_json(evidence_path) if evidence_path.exists() else []

    def rank_genres(self,pid,config):
        f=self.features.loc[pid]; c=self.candidates[self.candidates.profile_id==pid].set_index('entity_id')
        pct=c.semantic_score.rank(method='average',pct=True); w=self.hybrid['genre_weights']; rows=[]
        for g in self.genres:
            core=set(g['core_entities']); ed=float(f[g['features']].mean()); sem=float(pct.loc[sorted(core)].mean()); goal=float(np.mean([bool(core.intersection(self.goals[x])) for x in config.goals]))
            dm=g['depth_range'][0]<=config.depth<=g['depth_range'][1]; cm=g['competition_range'][0]<=config.competition<=g['competition_range'][1]; gm=config.group_mode in g['group_modes']
            score=(w['educational']*ed+w['semantic']*sem+w['teacher_goals']*goal)*(1 if dm else self.hybrid['depth_mismatch_multiplier'])
            rows.append(dict(genre_id=g['genre_id'],genre_name=g['name'],educational_score=ed,semantic_score=sem,goal_score=goal,depth_match=dm,competition_match=cm,group_match=gm,compatible=cm and gm,genre_score=score))
        r=pd.DataFrame(rows).sort_values(['compatible','genre_score','genre_id'],ascending=[False,False,True]).reset_index(drop=True); r['genre_rank']=r.index+1; return r

    def select_genres(self,ranking,config):
        ids=ranking.loc[ranking.compatible,'genre_id'].tolist()
        if not ids: raise ValueError('Нет совместимых жанров')
        primary=ids[0] if config.genre=='auto' else config.genre
        if primary not in ids: raise ValueError('Выбранный жанр несовместим с настройками')
        lookup={g['genre_id']:g for g in self.genres}
        return dict(selection_mode=config.genre,primary=lookup[primary],secondary_candidates=[lookup[i] for i in ids if i!=primary][:2])

    def rank_entities(self,pid,config,genres):
        r=self.candidates[self.candidates.profile_id==pid].copy().reset_index(drop=True)
        r['semantic_percentile']=r.semantic_score.rank(method='average',pct=True)
        r['transfer_score']=r.entity_id.map(self.transfer.loc[pid]).fillna(0.)
        primary=set(genres['primary']['core_entities']); secondary={i for g in genres['secondary_candidates'] for i in g['core_entities']}
        r['genre_score']=r.entity_id.map(lambda i:1. if i in primary else .5 if i in secondary else 0.)
        r['teacher_goal_score']=r.entity_id.map(lambda i:float(np.mean([i in self.goals[g] for g in config.goals])))
        r['interaction_score']=r.entity_id.map(lambda i:max(config.competition/4 if i in self.competitive else 0.,(1. if config.group_mode=='team' else .5 if config.group_mode=='mixed' else 0.) if i in self.cooperative else 0.))
        r['teacher_score']=self.hybrid['teacher_goal_weight']*r.teacher_goal_score+self.hybrid['teacher_interaction_weight']*r.interaction_score
        w=self.hybrid['hybrid_weights']; r['hybrid_score']=w['semantic']*r.semantic_percentile+w['transfer']*r.transfer_score+w['genre']*r.genre_score+w['teacher']*r.teacher_score
        def reasons(row):
            i=row.entity_id; out=[]
            if row.class_id in self.hybrid['excluded_design_classes']: out.append('PSYCHOLOGICAL_OUTCOME' if row.class_id=='PE' else 'TECHNICAL_IMPLEMENTATION')
            if config.competition<=1 and i in self.competitive: out.append('COMPETITION_RESTRICTION')
            if config.group_mode=='individual' and i in self.cooperative: out.append('GROUP_MODE_RESTRICTION')
            req=set(self.hybrid['tool_requirements'].get(i,[]))
            if req and not req.intersection(config.tools): out.append('TOOL_RESTRICTION')
            return out
        r['exclusion_reasons']=r.apply(reasons,axis=1); r['eligible']=r.exclusion_reasons.map(lambda x:not x)
        r=r.sort_values(['eligible','hybrid_score','entity_id'],ascending=[False,False,True]).reset_index(drop=True)
        r['hybrid_rank']=pd.Series(pd.NA,index=r.index,dtype='Int64'); r.loc[r.eligible,'hybrid_rank']=np.arange(1,int(r.eligible.sum())+1)
        r['rank_improvement']=r.discipline_rank-r.hybrid_rank
        return r

    def prepare(self,pid,config):
        gr=self.rank_genres(pid,config); genres=self.select_genres(gr,config); r=self.rank_entities(pid,config,genres); eligible=r[r.eligible]
        groups={'HYBRID_TOP20':set(eligible.head(self.hybrid['generation_top_k']).entity_id),'PRIMARY_GENRE':set(genres['primary']['core_entities']),'TEACHER_GOAL':{i for g in config.goals for i in self.goals[g]}}
        if config.competition>=2: groups['COMPETITION_SUPPORT']=set(eligible[eligible.entity_id.isin(self.competitive)].head(3).entity_id)
        if config.group_mode in ('team','mixed'): groups['COOPERATION_SUPPORT']=set(eligible[eligible.entity_id.isin(self.cooperative)].head(3).entity_id)
        pool=[]
        fields=('entity_id','class_id','definition_short','operational_definition','inclusion','exclusions','boundary','evidence_requirement','positive_example','negative_example','status','version')
        for row in eligible.to_dict('records'):
            i=row['entity_id']; channels=[k for k,v in groups.items() if i in v]
            if not channels: continue
            ev=[]
            for e in self.evidence:
                if e['entity_id']!=i or not isinstance(e.get('criterion_decisions'),dict) or not e['criterion_decisions'] or not all(v=='MET' for v in e['criterion_decisions'].values()): continue
                ev.append({**e,'human_review_completed':False})
            pool.append(dict(entity_id=i,class_id=row['class_id'],hybrid_rank=int(row['hybrid_rank']),selection_channels=channels,operational_card={k:self.cards[i][k] for k in fields},game_evidence=ev))
        payload=dict(experiment_id='GDP-MVP-V01',discipline_profile=self.profiles[pid],educational_features=self.features.loc[pid].to_dict(),teacher_configuration=config.model_dump(),genre_selection=genres,game_entity_candidates=pool,research_context=dict(semantic_matching='SEMANTIC_BASELINE_UNVALIDATED',transfer_mapping='DESIGN_HEURISTIC',genre_catalog='DESIGN_HYPOTHESIS',game_evidence='PROVISIONAL_RESEARCH_EVIDENCE',ml_evidence='NOT_YET_INTEGRATED'),required_output='COURSE_LEVEL_GAMIFICATION_CONCEPT',mandatory_constraints=['Сохранить цели РПД','Не требовать установки игр','Использовать разрешённые инструменты','Разделять игровое и академическое оценивание','Не выдавать гипотезы за подтверждённые эффекты','Использовать только переданные идентификаторы'])
        return gr,r,payload
