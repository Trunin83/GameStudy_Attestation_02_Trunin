"""Build deterministic metadata-only GIP bundles. No network or paid API."""
import hashlib, json, math
from pathlib import Path
from datetime import datetime, timezone
from .gip_schemas import (GameSource, GameEvidence, GameProfile, GameClaim, EntityCandidate, EntityAnnotation, ResearchRun, Identification, Metadata, ResearchMetadata, SOURCE_TYPES, BLOCKS, validate_bundle)


def digest(data): return hashlib.sha256(data).hexdigest()
def encoded(obj): return (json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True,allow_nan=False)+'\n').encode('utf-8')
def freeze(path, payload):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes()!=payload: raise ValueError(f'Existing artifact differs: {path}')
    else:
        with path.open('xb') as f: f.write(payload)


def build_initial_profiles(base_path, codebook_path, output_dir, app_ids, taxonomy_version='2.0-draft.1'):
    import pandas as pd
    base_path,codebook_path,root=map(Path,(base_path,codebook_path,output_dir))
    base_hash=digest(base_path.read_bytes()); cb_hash=digest(codebook_path.read_bytes())
    ids=[int(x) for x in app_ids]
    if len(ids)!=len(set(ids)) or not ids: raise ValueError('invalid app sample')
    df=pd.read_parquet(base_path)
    if not df.app_id.is_unique or not set(ids).issubset(set(df.app_id)): raise ValueError('invalid base keys')
    run_id='gip-bootstrap-'+digest(encoded([base_hash,cb_hash,ids,taxonomy_version,'0.1-draft']))[:20]
    out=root/run_id
    run_path=out/'run.json'
    now=datetime.now(timezone.utc)
    if run_path.exists(): now=ResearchRun.model_validate_json(run_path.read_bytes()).created_at
    run=ResearchRun(run_id=run_id,created_at=now,app_ids=ids,input_sha256=base_hash,codebook_sha256=cb_hash)
    freeze(run_path,encoded(run.model_dump(mode='json')))
    def native(v):
        if hasattr(v,'tolist') and not isinstance(v,str): v=v.tolist()
        if isinstance(v,list): return [native(i) for i in v]
        if v is None or pd.isna(v): return None
        if hasattr(v,'isoformat'): return v.isoformat()
        return v
    inventory=[]; summaries=[]
    def save(rel,obj):
        p=out/rel; b=encoded(obj); freeze(p,b); inventory.append({'path':str(rel).replace('\\','/'),'sha256':digest(b),'size_bytes':len(b)})
    for cls in (GameSource,GameEvidence,GameClaim,GameProfile,EntityCandidate,EntityAnnotation,ResearchRun):
        save(Path('schemas')/f'{cls.__name__}.schema.json',cls.model_json_schema())
    save(Path('schemas/source_types.json'),SOURCE_TYPES)
    for app in ids:
        row={k:native(v) for k,v in df.set_index('app_id').loc[app].to_dict().items()}
        row['app_id']=app
        # No claim about the original collection timestamp or current game build.
        snap=Path('sources')/f'{app}_steam_metadata.json'; content=encoded(row)
        freeze(out/snap,content); inventory.append({'path':snap.as_posix(),'sha256':digest(content),'size_bytes':len(content)})
        sid=f'SRC-{app}-{digest(content)[:16]}'
        source=GameSource(source_id=sid,app_id=app,source_type='STEAM_METADATA',locator=f'{base_path.name}#app_id={app}',title='Local Steam metadata snapshot',retrieved_at=now,content_sha256=digest(content),snapshot_path=snap.as_posix(),acquisition_method='LOCAL_PARQUET_EXTRACTION')
        ev=[]
        text=row.get('short_description')
        if text and text.strip():
            ev=[GameEvidence(evidence_id=f'EVD-{app}-{digest(text.strip().encode())[:16]}',source_id=sid,app_id=app,evidence_text=text,locator='$.short_description',observation_mode='OBS01',context='Historical Steam short description; game version unknown',content_sha256=digest(text.strip().encode()))]
        meta={k:row[k] for k in Metadata.model_fields if k in row and k!='source_ids'}
        for k in ('genre_list','category_list'):
            if meta.get(k)==[]: meta[k]=None # unknown coverage, not proved absence
        # pandas can represent nullable integers as float; convert only exact integers.
        for k in ('total_positive','total_negative','peak_ccu','min_daily_peak','days_observed','total_days','genres_count','categories_count','total_reviews','description_chars','description_words'):
            if meta.get(k) is not None:
                if int(meta[k])!=meta[k]: raise ValueError(f'nonintegral {k}')
                meta[k]=int(meta[k])
        p=GameProfile(identification=Identification(app_id=app,name=row['final_name'],app_type=row['app_type']),metadata=Metadata(**meta,source_ids=[sid]),evidence=[x.evidence_id for x in ev],research_metadata=ResearchMetadata(taxonomy_version=taxonomy_version,codebook_sha256=cb_hash,base_dataset_sha256=base_hash,target_level='L3',run_id=run_id))
        validate_bundle(p,[source],ev)
        save(Path('sources')/f'{app}_registry.json',source.model_dump(mode='json'))
        save(Path('evidence')/f'{app}.json',[x.model_dump(mode='json') for x in ev])
        save(Path('profiles')/f'{app}.json',p.model_dump(mode='json'))
        summaries.append({'app_id':app,'name':p.identification.name,'sources':1,'evidence':len(ev),'claims':0,'unassessed_blocks':len(BLOCKS),'status':'METADATA_ONLY'})
    save(Path('inventory.json'),inventory.copy())
    return {'run_dir':out,'summary':pd.DataFrame(summaries),'inventory':pd.DataFrame(inventory),'run':run.model_dump(mode='json')}
