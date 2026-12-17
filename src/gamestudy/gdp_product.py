"""Product adapter; preserves the V01 research recommender."""
from pathlib import Path
import copy,json,hashlib
from typing import Literal
from pydantic import Field
from .gdp_recommender import GDPRecommender, TeacherConfiguration
from .gdp_generator import build_request,canonical,generate_gdp
from .gdp_validator import validate_gdp
from .gdp_assembler import assemble_gdp

class ProductConfiguration(TeacherConfiguration):
    secondary_mode: Literal['none','auto','manual']='none'
    secondary_genres: list[str]=Field(default_factory=list,max_length=2)

class ProductRecommender(GDPRecommender):
    def select_genres(self,ranking,config):
        selected=super().select_genres(ranking,config)
        mode=getattr(config,'secondary_mode','none')
        if mode=='none': selected['secondary_candidates']=[]
        elif mode=='manual':
            ids=config.secondary_genres
            allowed=set(ranking.loc[ranking.compatible,'genre_id'])-{selected['primary']['genre_id']}
            if len(ids)!=len(set(ids)) or not set(ids)<=allowed: raise ValueError('Дополнительные жанры несовместимы или повторяются')
            lookup={g['genre_id']:g for g in self.genres}
            selected['secondary_candidates']=[lookup[i] for i in ids]
        return selected

    def prepare_product(self,pid,config,root):
        genres,ranking,payload=self.prepare(pid,config)
        payload=copy.deepcopy(payload)
        payload['experiment_id']='GDP-APP-V01'
        payload['mandatory_constraints'].append('Дополнительные жанры разрешены только из secondary_candidates. Пустой список означает отсутствие дополнительных жанров.')
        path=Path(root)/'data/gamification_design/datasets/ml_research_summary_v01.json'
        if path.exists():
            ml=json.loads(path.read_text(encoding='utf-8-sig'))
            payload['research_context']['ml_evidence']='RESEARCH_CONTEXT_ONLY'
            payload['ml_research_context']={k:ml[k] for k in ('dataset','target','selected_model','metrics','mechanic_indicators','limitations','integration_policy')}
            payload['mandatory_constraints'].append('ML — только контекст исследования CCU, не доказательство педагогической эффективности и не основание для прямого сопоставления Steam и GST.')
        return genres,ranking,payload

def run_directory(root,payload,model='deepseek-flash',max_output_tokens=12000):
    rid=hashlib.sha256(canonical(build_request(payload,model,max_output_tokens)).encode()).hexdigest()
    return Path(root)/'data/gamification_design/plans/mvp_v02'/rid

from .gdp_recovery import recover_references

def generate_product(root,payload,approved=False):
    from .codebook_generation_pipeline import freeze
    d=run_directory(root,payload)
    read=lambda p:json.loads(p.read_text(encoding='utf-8'))
    if (d/'validated_product_recovered.json').exists():
        return validate_gdp(read(d/'validated_product_recovered.json'),payload),read(d/'cost.json'),d,('MANUAL_RECOVERY' if (d/'manual_recovery_log.json').exists() else 'LOCAL_STRUCTURAL_RECOVERY')
    try:
        plan,cost,d=generate_gdp(root,payload,approved=approved)
        return plan,cost,d,'ASSEMBLED_VALIDATION'
    except ValueError:
        if not (d/'parsed_response.json').exists(): raise
        assembled,assembly_log=assemble_gdp(read(d/'parsed_response.json'),payload)
        repaired,log=recover_references(assembled,payload)
        if not log: raise
        # Any remaining structural or design errors still block export.
        plan=validate_gdp(repaired,payload)
        freeze(d/'product_recovery_log.json',log)
        freeze(d/'validated_product_recovered.json',plan.model_dump(mode='json'))
        return plan,read(d/'cost.json'),d,'LOCAL_STRUCTURAL_RECOVERY'
