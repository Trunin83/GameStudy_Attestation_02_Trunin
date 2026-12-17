"""GameStudy 06.02.09–10: reproducible draft pilot and ERP export, no API."""
from pathlib import Path
import pandas as pd
import json, hashlib, zipfile, re, unicodedata, argparse

QUOTAS={'GE':19,'GM':31,'GI':20,'GD':22,'GS':16,'DY':3,'DP':3,'PT':2,'PE':2,'TS':2}
# Explicit expert proposal; no automated educational score is implied.
ADDITIONS={
23:'Предметное: базовый объект распределения ресурсов',24:'Предметное: единица обмена и расчёта',26:'Предметное: производственный капитал',28:'Предметное: ограничение финансовых решений',
891:'Структурное: отличать начисление очков от очков и системы очков',987:'Предметное: накопление запасов',989:'Предметное: распределение ограниченных ресурсов',1000:'Предметное: правило последовательного преобразования ресурсов',1004:'Предметное: валютный обмен',1005:'Предметное: покупка',1006:'Предметное: продажа',1009:'Предметное: динамика ценообразования',1010:'Предметное: правило аукционной ставки',1011:'Предметное: инвестиционное решение',1012:'Предметное: кредитование',1014:'Предметное: налогообложение',
1146:'Предметное: планирование действий',1147:'Предметное: стратегическое планирование',1165:'Предметное: сотрудничество',1188:'Предметное: общие переговоры',1193:'Предметное: разрешение конфликта',1202:'Предметное: переговоры об экономических условиях',1209:'Предметное: организация команды',1210:'Предметное: распределение обязанностей',1211:'Предметное: делегирование полномочий',1212:'Предметное: коллективное принятие решений',1213:'Предметное: голосование',1214:'Предметное: управление ресурсами группы',1216:'Предметное: совместное планирование',1250:'Предметное: профессиональное ролевое взаимодействие',
1363:'Предметное: производственная цепочка как композиция',1367:'Предметное: управление предприятием как паттерн',1373:'Предметное: антикризисное управление',157:'Предметное: целостная игровая экономика',175:'Предметное: система управления предприятием',257:'Предметное: инфляционная динамика',379:'Структурное: осмысленность выбора как принцип',498:'Структурное: предоставление автономии как техника',628:'Калибровка: психологическая компетентность; требуются данные о переживаниях',715:'Калибровка: ошибка игрока; требуется операциональное разграничение поведения и эффекта',774:'Калибровка: псевдослучайность; требуется свидетельство реализации алгоритма',875:'Калибровка: телеметрия; требуется техническое свидетельство регистрации событий'}

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(s): return ' '.join(unicodedata.normalize('NFKC',str(s)).casefold().replace('ё','е').split())
def run(taxonomy, registry, output):
    taxonomy,registry,output=map(Path,(taxonomy,registry,output)); output.mkdir(parents=True,exist_ok=True)
    if taxonomy.is_dir():
        def read(n): return pd.read_csv(taxonomy/n,dtype=str,keep_default_na=False)
    else:
        def read(n):
            with zipfile.ZipFile(taxonomy) as z: return pd.read_csv(z.open(n),dtype=str,keep_default_na=False)
    e=read('entities.csv'); g=read('groups.csv'); src=read('entity_sources.csv'); r=pd.read_csv(registry)
    assert len(e)==1423 and e.entity_id.is_unique and len(g)==144 and g.group_id.is_unique
    assert len(r)==1415 and r.entity_id.is_unique and set(r.entity_id)<=set(e.entity_id)
    meta=['display_code','class_id','group_id','name_ru','definition_short']
    assert r.set_index('entity_id')[meta].fillna('').sort_index().equals(e.set_index('entity_id').loc[r.entity_id,meta].sort_index())
    core=set(r.loc[r.candidate_status.eq('ROBUST_CORE'),'entity_id']); extra={f'GST-{i:06d}':v for i,v in ADDITIONS.items()}
    assert len(core)==78 and len(extra)==42 and not core&extra.keys() and set(extra)<=set(r.entity_id)
    p=r[r.entity_id.isin(core|extra.keys())].copy()
    p['selection_basis']=p.entity_id.map(extra).fillna('Устойчивое ядро: включение во все шесть сценариев')
    p['selection_track']=p.selection_basis.str.split(':').str[0].map({'Устойчивое ядро':'ROBUST_CORE','Предметное':'DOMAIN','Структурное':'STRUCTURAL','Калибровка':'CALIBRATION'})
    p['pilot_status']='PROPOSED_EXPERT_REVIEW'; p['operationalization_status']='PENDING'; p['evidence_mode_hint']=p.class_id.map({'PE':'OBS02/OBS03; эффект требует соответствующего измерения','TS':'OBS01 technical documentation / OBS03 technical test'}).fillna('OBS01; OBS02/OBS03 as needed')
    p=p.sort_values(['class_id','selection_track','pri','entity_id'],ascending=[True,True,False,True]); p.insert(0,'pilot_order',range(1,len(p)+1))
    c=e.groupby('class_id').size().rename('taxonomy_entities').to_frame().join(r.groupby('class_id').size().rename('eligible_entities')).join(p.groupby('class_id').size().rename('pilot_entities')).join(p[p.entity_id.isin(core)].groupby('class_id').size().rename('core_entities')).fillna(0).astype(int); c['target']=pd.Series(QUOTAS); c['difference']=c.pilot_entities-c.target
    gb=g[['group_id','class_id']].merge(e.groupby('group_id').size().rename('taxonomy_entities'),on='group_id',how='left').merge(p.groupby('group_id').size().rename('pilot_entities'),on='group_id',how='left'); gb[['taxonomy_entities','pilot_entities']]=gb[['taxonomy_entities','pilot_entities']].fillna(0).astype(int); gb['represented']=gb.pilot_entities.gt(0)
    # Exact normalized names only; additionally record explicitly curated cross-layer pairs.
    en=e.copy(); en['norm_name']=en.name_ru.map(norm); pairs={}
    for _,grp in en.groupby('norm_name'):
        for _,a in grp.iterrows():
            for _,b in grp.iterrows():
                if a.entity_id<b.entity_id and a.class_id!=b.class_id and (a.entity_id in set(p.entity_id) or b.entity_id in set(p.entity_id)):
                    pairs[(a.entity_id,b.entity_id)]='EXACT_NORMALIZED_NAME'
    for a,b in [(35,891),(35,154),(891,154),(44,203),(37,146),(23,987),(987,270),(1000,1363),(1367,175),(1188,1202),(1146,1147),(379,498),(301+1000,1307),(1301,1299),(1301,1306),(177,20),(171,1364),(157,1361),(1010,1362)]:
        aa,bb=sorted([f'GST-{a:06d}',f'GST-{b:06d}']);
        if aa in set(p.entity_id) or bb in set(p.entity_id): pairs.setdefault((aa,bb),'CURATED_BOUNDARY_CHECK')
    ix=e.set_index('entity_id'); ov=[]
    for (a,b),reason in sorted(pairs.items()):
        if a not in ix.index or b not in ix.index: continue
        ov.append({'entity_id_a':a,'name_a':ix.at[a,'name_ru'],'class_a':ix.at[a,'class_id'],'definition_a':ix.at[a,'definition_short'],'in_pilot_a':a in set(p.entity_id),'entity_id_b':b,'name_b':ix.at[b,'name_ru'],'class_b':ix.at[b,'class_id'],'definition_b':ix.at[b,'definition_short'],'in_pilot_b':b in set(p.entity_id),'trigger':reason,'review_status':'PENDING_BOUNDARY_REVIEW'})
    overlap=pd.DataFrame(ov)
    # ERP flat table: preserve entire canonical taxonomy; add research fields without altering source.
    research_cols=[col for col in r.columns if col not in e.columns or col=='entity_id']
    erp=e.merge(r[research_cols],on='entity_id',how='left',validate='one_to_one').merge(p[['entity_id','selection_basis','selection_track','pilot_status','evidence_mode_hint']],on='entity_id',how='left',validate='one_to_one')
    erp['assessment_eligibility']=erp.entity_id.isin(r.entity_id).map({True:'ELIGIBLE',False:'REVIEW_REQUIRED'})
    erp['pilot_status']=erp.pilot_status.fillna('NOT_SELECTED'); erp['R07']=pd.NA; erp['R07_status']='DEFERRED'; erp['erp_version']='0.1-draft'; erp['operationalization_status']='NOT_STARTED'; erp['scientific_validation_status']='PENDING'; erp['taxonomy_version']='2.0-draft.1'; erp['assessment_prompt_version']=erp.entity_id.isin(r.entity_id).map({True:'priority-assessment-v0.3.0',False:''}); erp['assessment_rubric_version']=erp.entity_id.isin(r.entity_id).map({True:'0.2-draft',False:''}); erp['observation_mode']=erp.entity_id.isin(r.entity_id).map({True:'OBS01',False:''})
    assert 'source_id' in src.columns
    sources=src.groupby('entity_id').source_id.agg(lambda s:json.dumps(sorted(set(s)),ensure_ascii=False)); erp['taxonomy_source_ids']=erp.entity_id.map(sources).fillna('[]')
    checks={'pilot_120':len(p)==120,'pilot_unique':p.entity_id.is_unique,'all_core_preserved':core<=set(p.entity_id),'class_targets':c.difference.eq(0).all(),'all_classes':p.class_id.nunique()==10,'all_eligible':set(p.entity_id)<=set(r.entity_id),'erp_1423':len(erp)==1423,'erp_unique':erp.entity_id.is_unique,'erp_all_ids':set(erp.entity_id)==set(e.entity_id),'erp_pending_8':erp.assessment_eligibility.eq('REVIEW_REQUIRED').sum()==8,'r07_not_imputed':erp.R07.isna().all(),'original_nulls_preserved':erp.loc[erp.assessment_eligibility.eq('ELIGIBLE'),['R01','R02','R03','R04','R05','R06']].isna().sum().sum()==4,'all_144_groups':len(gb)==144}
    assert all(checks.values()),checks
    tables={'pilot_selection':p,'pilot_selection_rationale':p[['entity_id','selection_track','selection_basis','pilot_status']],'pilot_class_balance':c.reset_index(),'pilot_group_balance':gb,'pilot_overlap_review':overlap,'pilot_selection_validation':pd.DataFrame([{'check':k,'passed':bool(v)} for k,v in checks.items()]),'entity_research_profiles':erp}
    for n,df in tables.items(): df.to_csv(output/f'{n}.csv',index=False,encoding='utf-8-sig')
    # JSONL preserves nulls and separates research from operationalization.
    with (output/'entity_research_profiles.jsonl').open('w',encoding='utf-8') as f:
        for row in json.loads(erp.to_json(orient='records',force_ascii=False)):
            record={'entity_id':row['entity_id'],'taxonomy':{k:row[k] for k in e.columns},'research':{k:row[k] for k in research_cols if k!='entity_id'}|{'R07':None,'R07_status':'DEFERRED','assessment_eligibility':row['assessment_eligibility'],'prompt_version':row['assessment_prompt_version'],'rubric_version':row['assessment_rubric_version'],'observation_mode':row['observation_mode']},'pilot':{k:row[k] for k in ['selection_basis','selection_track','pilot_status','evidence_mode_hint']},'taxonomy_source_ids':json.loads(row['taxonomy_source_ids']),'operationalization':{'status':'NOT_STARTED','criteria':[],'indicators':[],'measurement_rules':[],'evidence_requirements':[]},'relations':{'status':'NOT_EVALUATED','items':[]},'validation':{'scientific':'PENDING'},'metadata':{'erp_version':'0.1-draft','taxonomy_version':'2.0-draft.1'}}
            f.write(json.dumps(record,ensure_ascii=False,allow_nan=False)+'\n')
    assert sum(1 for _ in (output/'entity_research_profiles.jsonl').open(encoding='utf-8'))==1423
    protocol='''# Протокол № 6.6 — 10.12.2026\n\nУтверждено пользователем: 120 сущностей; 78 устойчивых предварительных кандидатов; предметная значимость + структурное разнообразие + PRI; гибкий классовый баланс; GS в приоритетном контуре; включить калибровочные PE/TS; 1423 ERP без API; Pilot Selection → ERP → Operational Codebook → Game Intelligence.\n\nРеализация предложена ассистентом: по 2 PE и TS, целевые квоты '''+str(QUOTAS)+'''. Конкретные 42 дополнения и границы понятий ожидают экспертной проверки.\n'''
    (output/'protocol_6_6.md').write_text(protocol,encoding='utf-8')
    report=f'''# 06.02.09–10 — Pilot Selection & ERP (draft)\n\nИсточник: candidate_registry.csv SHA256 {sha(registry)}.\n\n120 кандидатов: 78 устойчивых + 42 целевых. Покрытие {gb.represented.sum()} из 144 групп. Все 10 классов.\n\n## Классы\n```text\n{c.to_string()}\n```\n\n## Основания\n```text\n{p.selection_track.value_counts().to_string()}\n```\n\n## Контроль\n{sum(checks.values())}/{len(checks)} проверок. ERP: 1423; допустимых 1415, ожидают рассмотрения 8. R07 не оценён.\n\n## Ограничения\nСостав предварительный: экспертное согласование конкретных сущностей не завершено. {len(overlap)} пар для проверки границ понятий, из них {int((overlap.in_pilot_a & overlap.in_pilot_b).sum())} внутри пилота. Проверка точных имён и выбранных пар не является полной семантической дедупликацией. Низкий PRI не исключает предметную значимость; PE/TS не считаются подтверждёнными по описаниям. ERP содержит исходные ссылки Taxonomy, а не доказательства реализации в играх. Операциональные правила и отношения ещё не разработаны. API: 0 запросов.\n\nСледующий этап: 06.03–06.06, схема Codebook и операционализация, затем тест 3 игр × 20 сущностей.\n'''
    (output/'06_02_09_10_pilot_erp_report.md').write_text(report,encoding='utf-8')
    inv=[{'filename':f.name,'sha256':sha(f),'bytes':f.stat().st_size} for f in sorted(output.iterdir()) if f.is_file() and f.name!='export_inventory.csv']; pd.DataFrame(inv).to_csv(output/'export_inventory.csv',index=False,encoding='utf-8-sig')
    print(report)
    return p,erp,gb,overlap

if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--taxonomy',required=True); a.add_argument('--registry',required=True); a.add_argument('--output',required=True); args=a.parse_args(); run(args.taxonomy,args.registry,args.output)
