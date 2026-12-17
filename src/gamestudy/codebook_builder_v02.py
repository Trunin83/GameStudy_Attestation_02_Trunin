from pathlib import Path
import hashlib, json
import pandas as pd
from .codebook_schemas_v02 import EntityCard, Annotation
from .codebook_validation_v02 import validate_cards

CLASS_RULES = {
 'GE': 'Подтверждать объект и его игровую функцию; не выводить правило из одного объекта.',
 'GM': 'Подтверждать условие, действие и результат правила; не путать с объектом.',
 'GI': 'Различать доступную возможность взаимодействия и фактический эпизод поведения.',
 'GD': 'Подтверждать композицию компонентов и их связи; отдельный компонент недостаточен.',
 'GS': 'Подтверждать организованную совокупность компонентов и правил координации.',
 'DY': 'Подтверждать изменение во времени в сопоставимых условиях; один снимок недостаточен.',
 'DP': 'Подтверждать наблюдаемое воплощение принципа; намерения автора отдельно.',
 'PT': 'Подтверждать реализованную технику; не выводить психологический эффект.',
 'PE': 'Требовать данные о переживаниях или поведении согласно определению; не выводить эффект из механики.',
 'TS': 'Требовать свидетельство технической реализации; внешнее поведение недостаточно.'}

def freeze(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError(f'Existing artifact differs: {path}; use a new version')
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as f: f.write(data)

def build_calibration(baseline, calibration, draft_path, output_dir):
    output_dir = Path(output_dir)
    expected = calibration['entity_id'].tolist()
    if len(baseline) != 120 or not baseline.entity_id.is_unique or len(expected) != 20 or len(set(expected)) != 20:
        raise ValueError('Unexpected baseline or calibration population')
    cards = [EntityCard.model_validate_json(line) for line in Path(draft_path).read_text(encoding='utf-8').splitlines() if line.strip()]
    checks = validate_cards(cards, baseline, expected)
    tables = {k: [] for k in ['codebook_entities','class_coding_rules','coding_criteria','indicators','evidence_requirements','measurement_rules','coding_examples','boundary_rules','revision_history']}
    for cls, rule in CLASS_RULES.items():
        tables['class_coding_rules'].append(dict(class_id=cls,rule=rule,version='0.2-draft'))
    for c in cards:
        k=c.entity_id
        tables['codebook_entities'].append(dict(entity_id=k,class_id=c.class_id,definition_short=c.definition_short,operational_definition=c.operational_definition,inclusion_logic='ALL',status=c.status,version=c.version))
        for kind, entries in [('INCLUSION',c.inclusion),('EXCLUSION',c.exclusions)]:
            for i, t in enumerate(entries,1): tables['coding_criteria'].append(dict(criterion_id=f'{k}-{kind}-{i:02}',entity_id=k,kind=kind,rule=t))
        for i,t in enumerate(c.indicators,1): tables['indicators'].append(dict(indicator_id=f'{k}-IND-{i:02}',entity_id=k,indicator=t))
        tables['evidence_requirements'].append(dict(requirement_id=k+'-EV',entity_id=k,observation_modes=';'.join(c.observation_modes),requirement=c.evidence_requirement,absence_rule=c.absence_rule))
        tables['measurement_rules'].append(dict(measurement_id=k+'-MEAS',entity_id=k,presence_scale='0/1/NULL',measurement=c.measurement,intensity_status='NOT_CALIBRATED'))
        for kind,t in [('POSITIVE',c.positive_example),('NEGATIVE',c.negative_example)]: tables['coding_examples'].append(dict(example_id=k+'-'+kind,entity_id=k,kind=kind,example=t,is_hypothetical=True))
        tables['boundary_rules'].append(dict(boundary_id=k+'-BOUND',entity_id=k,rule=c.boundary,status='DRAFT_REVIEW_REQUIRED'))
    tables['revision_history'].append(dict(version='0.2-draft',event='Revision after DeepSeek review; content validation pending',status='DRAFT_UNVALIDATED'))
    tables['codebook_validation']=[dict(check=k,passed=v) for k,v in checks.items()]
    frames={k:pd.DataFrame(v) for k,v in tables.items()}
    artifacts={k+'.csv':v.to_csv(index=False,lineterminator='\n').encode('utf-8-sig') for k,v in frames.items()}
    artifacts['entity_cards.jsonl']=(''.join(c.model_dump_json()+'\n' for c in cards)).encode('utf-8')
    for cls in [EntityCard,Annotation]: artifacts[cls.__name__+'.schema.json']=json.dumps(cls.model_json_schema(),ensure_ascii=False,indent=2).encode('utf-8')
    inventory=pd.DataFrame([dict(filename=k,sha256=hashlib.sha256(v).hexdigest(),bytes=len(v)) for k,v in artifacts.items()])
    for name,data in artifacts.items(): freeze(output_dir/name,data)
    freeze(output_dir/'export_inventory.csv',inventory.to_csv(index=False,lineterminator='\n').encode('utf-8-sig'))
    return frames
