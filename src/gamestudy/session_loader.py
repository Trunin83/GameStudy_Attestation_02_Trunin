"""Read-only recovery for GameStudy checkpoint 06.02.05.8.8.
No network calls, no experiment creation, no secret values returned.
Usage: state = load_session(); globals().update(state)
"""
from pathlib import Path
from datetime import datetime
from uuid import uuid4
from time import perf_counter
import os
import sys
import json
import hashlib


def load_session(project_root=None):
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import requests
    from dotenv import dotenv_values
    from IPython.display import display
    from sklearn.metrics import cohen_kappa_score

    TAXONOMY_VERSION = '2.0-draft.1'
    CODEBOOK_VERSION = '0.1-pilot'
    RUBRIC_VERSION = '0.2-draft'
    PROMPT_VERSION = 'priority-assessment-v0.2.0'
    RANDOM_STATE = 42
    NOTEBOOK_NAME = '06 - Taxonomy Codebook.ipynb'
    def valid_root(p):
        return all((p / d).is_dir() for d in ('data','taxonomy','research_agent','codebook','src/gamestudy'))
    if project_root is None:
        cwd = Path.cwd().resolve()
        PROJECT_ROOT = next((p for p in (cwd,*cwd.parents) if valid_root(p)), None)
    else:
        PROJECT_ROOT = Path(project_root).expanduser().resolve()
    if PROJECT_ROOT is None or not valid_root(PROJECT_ROOT):
        raise FileNotFoundError('GameStudy project root not found; pass project_root explicitly.')
    TAXONOMY_DIR = PROJECT_ROOT / 'taxonomy'
    TAXONOMY_RELEASE_DIR = TAXONOMY_DIR / 'releases' / f'v{TAXONOMY_VERSION}'
    TAXONOMY_CSV_DIR = TAXONOMY_RELEASE_DIR / 'csv'
    CODEBOOK_DIR = PROJECT_ROOT / 'codebook'
    CODEBOOK_INPUT_DIR = CODEBOOK_DIR / 'input'
    CODEBOOK_WORKING_DIR = CODEBOOK_DIR / 'working'
    CODEBOOK_REVIEW_DIR = CODEBOOK_DIR / 'review'
    CODEBOOK_EVIDENCE_DIR = CODEBOOK_DIR / 'evidence'
    CODEBOOK_ANNOTATION_DIR = CODEBOOK_DIR / 'annotation'
    CODEBOOK_PROTOCOLS_DIR = CODEBOOK_DIR / 'protocols'
    CODEBOOK_RELEASE_DIR = CODEBOOK_DIR / 'releases' / f'v{CODEBOOK_VERSION}'
    CODEBOOK_REPORTS_DIR = PROJECT_ROOT / 'reports/codebook'
    CODEBOOK_FIGURES_DIR = PROJECT_ROOT / 'reports/figures/codebook'
    AGENT_ROOT = PROJECT_ROOT / 'research_agent'
    AGENT_SRC_DIR = PROJECT_ROOT / 'src/gamestudy'
    AGENT_CONFIG_DIR = PROJECT_ROOT / 'config'
    AGENT_PROMPTS_DIR = PROJECT_ROOT / 'prompts'
    AGENT_TESTS_DIR = PROJECT_ROOT / 'tests'
    AGENT_TEST_OUTPUT_DIR = AGENT_ROOT / 'test_output'
    AGENT_REQUESTS_DIR = AGENT_ROOT / 'requests'
    AGENT_RESPONSES_DIR = AGENT_ROOT / 'responses'
    AGENT_CACHE_DIR = AGENT_ROOT / 'cache'
    AGENT_LOGS_DIR = AGENT_ROOT / 'logs'
    AGENT_EVIDENCE_DIR = AGENT_ROOT / 'evidence'
    AGENT_REVIEW_DIR = AGENT_ROOT / 'review'
    API_RUNS_DIR = AGENT_ROOT / 'api_runs'
    SECRETS_DIR = Path(os.environ.get('LOCALAPPDATA', str(Path.home()/'.config'))) / 'GameStudy/secrets'
    SECRETS_ENV_PATH = SECRETS_DIR / '.env'
    api_calibration_dir = AGENT_TEST_OUTPUT_DIR / 'api_calibration_c48c8974-fed6-40db-ac2c-129edd9e59ee'
    SMOKE_RUN_DIR = API_RUNS_DIR / 'smoke_592a55d4-ef2d-47cf-9698-4dcdf782a3ce'
    A3_RUN_DIR = API_RUNS_DIR / 'calibration_A3_B05'
    deepseek_discovery_dir = AGENT_ROOT / 'provider_discovery/deepseek_df890c6e-6844-4b59-98c2-1e8091c58889'
    RECOVERY_ARTIFACTS = {
        'Taxonomy entities': TAXONOMY_CSV_DIR/'entities.csv',
        'Pilot candidates': CODEBOOK_WORKING_DIR/'pilot_candidates.csv',
        'Calibration entities': CODEBOOK_WORKING_DIR/'calibration_entities.csv',
        'Research criteria': CODEBOOK_WORKING_DIR/'research_criteria.csv',
        'Rubrics v0.2': AGENT_CONFIG_DIR/'research_rubrics_v02.csv',
        'Agent configuration': AGENT_CONFIG_DIR/'research_agent_config.json',
        'Priority prompt': AGENT_PROMPTS_DIR/'priority_assessment_v02.txt',
        'Request inventory': api_calibration_dir/'request_inventory.csv',
        'DeepSeek models': deepseek_discovery_dir/'deepseek_models.csv',
        'SMOKE assessments': SMOKE_RUN_DIR/'smoke_assessments.csv',
        'SMOKE response': SMOKE_RUN_DIR/'validated_response.json',
        'SMOKE usage': SMOKE_RUN_DIR/'usage.json',
        'A3 assessments': A3_RUN_DIR/'a3_assessments.csv',
        'A3 usage': A3_RUN_DIR/'a3_usage.csv',
        'A3 validation': A3_RUN_DIR/'a3_validation.csv',
        'DeepSeek adapter': AGENT_SRC_DIR/'deepseek_provider.py',
        'Usage tracker': AGENT_SRC_DIR/'usage_tracker.py',
        'Data schemas': AGENT_SRC_DIR/'schemas.py',
        'Response validator': AGENT_SRC_DIR/'validation.py',
        'Credentials file': SECRETS_ENV_PATH,
    }
    df_recovery_inventory = pd.DataFrame([{'artifact':n,'exists':p.is_file(),'status':'OK' if p.is_file() else 'MISSING'} for n,p in RECOVERY_ARTIFACTS.items()])
    missing = [n for n,p in RECOVERY_ARTIFACTS.items() if not p.is_file()]
    if missing:
        raise FileNotFoundError('Missing artifacts: '+', '.join(missing))
    src_path = str(PROJECT_ROOT/'src')
    if src_path not in sys.path:
        sys.path.insert(0,src_path)
    import gamestudy
    if Path(gamestudy.__file__).resolve() != (AGENT_SRC_DIR/'__init__.py').resolve():
        raise RuntimeError('Wrong gamestudy package imported; restart kernel.')
    from gamestudy.schemas import EntityInput, CriterionAssessment, AssessmentRequest, AssessmentResponse
    from gamestudy.validation import validate_assessment_response
    from gamestudy.llm_client import BaseLLMProvider, MockProvider
    from gamestudy.prompt_builder import build_priority_messages
    from gamestudy.batch_processor import build_assessment_batches
    from gamestudy.manual_provider import import_manual_response
    from gamestudy.deepseek_provider import DeepSeekProvider
    from gamestudy.usage_tracker import calculate_usage_cost
    deepseek_provider_path = AGENT_SRC_DIR/'deepseek_provider.py'
    def read_csv(path, **kwargs):
        return pd.read_csv(path, encoding='utf-8-sig', **kwargs)
    def read_json(path):
        return json.loads(path.read_text(encoding='utf-8'))
    taxonomy_tables = {p.stem:read_csv(p,dtype='string',keep_default_na=False) for p in TAXONOMY_CSV_DIR.glob('*.csv')}
    df_entities = taxonomy_tables['entities'].copy()
    df_classes = taxonomy_tables['classes'].copy()
    df_groups = taxonomy_tables['groups'].copy()
    df_sources = taxonomy_tables['sources'].copy()
    df_entity_sources = taxonomy_tables['entity_sources'].copy()
    df_pilot_candidates = read_csv(RECOVERY_ARTIFACTS['Pilot candidates'])
    df_calibration_entities = read_csv(RECOVERY_ARTIFACTS['Calibration entities'])
    df_research_criteria = read_csv(RECOVERY_ARTIFACTS['Research criteria'])
    df_research_rubrics_v02 = read_csv(RECOVERY_ARTIFACTS['Rubrics v0.2'])
    AGENT_CONFIG = read_json(RECOVERY_ARTIFACTS['Agent configuration'])
    AGENT_VERSION = AGENT_CONFIG['agent_version']
    PRIORITY_SYSTEM_PROMPT = RECOVERY_ARTIFACTS['Priority prompt'].read_text(encoding='utf-8')
    criteria_records = df_research_criteria.to_dict('records')
    rubric_records = df_research_rubrics_v02.to_dict('records')
    df_eligible_candidates = df_pilot_candidates.loc[df_pilot_candidates.eligibility_status.eq('ELIGIBLE')].sort_values('entity_id').reset_index(drop=True)
    entity_columns = ['entity_id','display_code','class_id','name_ru','definition_short']
    calibration_entity_records = df_calibration_entities.sort_values('calibration_order')[entity_columns].to_dict('records')
    full_entity_records = df_eligible_candidates[entity_columns].to_dict('records')
    df_saved_request_inventory = read_csv(RECOVERY_ARTIFACTS['Request inventory'])
    df_deepseek_models = read_csv(RECOVERY_ARTIFACTS['DeepSeek models'])
    PRIMARY_DEEPSEEK_MODEL = 'deepseek-flash'
    REVIEW_DEEPSEEK_MODEL = 'deepseek-v4-pro'
    df_a3_assessments = read_csv(RECOVERY_ARTIFACTS['A3 assessments'],dtype={'score':'Int64'})
    df_a3_usage = read_csv(RECOVERY_ARTIFACTS['A3 usage'])
    df_a3_validation = read_csv(RECOVERY_ARTIFACTS['A3 validation'])
    df_smoke_assessments = read_csv(RECOVERY_ARTIFACTS['SMOKE assessments'],dtype={'score':'Int64'})
    smoke_usage_metadata = read_json(RECOVERY_ARTIFACTS['SMOKE usage'])
    smoke_usage = smoke_usage_metadata['usage']
    smoke_response = AssessmentResponse.model_validate_json(RECOVERY_ARTIFACTS['SMOKE response'].read_text(encoding='utf-8'))
    # Historical tariff snapshot, not a live price quote.
    DEEPSEEK_PRICING = {
        'deepseek-flash':{'peak':{'input_cache_miss':.30,'input_cache_hit':.006,'output':1.20},'off_peak':{'input_cache_miss':.15,'input_cache_hit':.003,'output':.60}},
        'deepseek-v4-pro':{'peak':{'input_cache_miss':1.32,'input_cache_hit':.044,'output':3.96},'off_peak':{'input_cache_miss':.66,'input_cache_hit':.022,'output':1.98}}}
    PRICING_METADATA = {'currency':'USD','unit':'1M tokens','snapshot_date':'2026-12-09','source':'https://api-docs.deepseek.com/quick_start/pricing/'}
    USD_RUB_BUDGET_RATE = 100.0
    PROJECT_BUDGET_RUB = 500.0
    BUDGET_ALLOCATION = {'api_calibration':50,'taxonomy_priority':100,'game_profiles':150,'game_identification':100,'educational_mapping':50,'reserve':50}
    smoke_cost_recalculated = calculate_usage_cost(smoke_usage,DEEPSEEK_PRICING[PRIMARY_DEEPSEEK_MODEL]['peak'],USD_RUB_BUDGET_RATE)
    previous_a3_cost = float(df_a3_usage.estimated_cost_rub.sum())
    previous_calibration_cost = smoke_cost_recalculated['estimated_cost_rub']+previous_a3_cost
    df_recovered_budget = pd.DataFrame([{'experiment':'SMOKE','cost_rub':smoke_cost_recalculated['estimated_cost_rub']},{'experiment':'A3-B05','cost_rub':previous_a3_cost},{'experiment':'TOTAL','cost_rub':previous_calibration_cost}])
    request_integrity_checks = [(api_calibration_dir/r['filename']).is_file() and hashlib.sha256((api_calibration_dir/r['filename']).read_bytes()).hexdigest()==r['sha256'] for r in df_saved_request_inventory.to_dict('records')]
    expected_a3_keys = {(eid,f'R{i:02d}') for eid in df_calibration_entities.entity_id for i in range(1,7)}
    actual_a3_keys = set(zip(df_a3_assessments.entity_id,df_a3_assessments.criterion_id))
    def credentials_configured(path):
        return bool((dotenv_values(path,encoding='utf-8-sig',interpolate=False).get('DEEPSEEK_API_KEY') or '').strip())
    recovery_checks = {
        'taxonomy_tables_16':len(taxonomy_tables)==16,
        'taxonomy_entities_1423':len(df_entities)==1423,
        'eligible_candidates_1415':len(df_eligible_candidates)==1415,
        'calibration_entities_20':len(df_calibration_entities)==20,
        'prepared_requests_8':len(df_saved_request_inventory)==8,
        'request_hashes_valid':all(request_integrity_checks),
        'smoke_assessments_6':len(df_smoke_assessments)==6,
        'a3_assessments_120':len(df_a3_assessments)==120,
        'a3_requests_4':len(df_a3_usage)==4,
        'a3_complete_assessment_keys':expected_a3_keys==actual_a3_keys,
        'a3_no_duplicate_keys':not df_a3_assessments.duplicated(['entity_id','criterion_id']).any(),
        'a3_correct_rubric':df_a3_assessments.rubric_version.eq(RUBRIC_VERSION).all(),
        'a3_correct_prompt':df_a3_assessments.prompt_version.eq(PROMPT_VERSION).all(),
        'a3_real_results':df_a3_assessments.is_mock.astype(str).str.lower().eq('false').all(),
        'deepseek_credentials_configured':credentials_configured(SECRETS_ENV_PATH),
        'budget_recovered':np.isclose(previous_calibration_cost,1.3421616),
        'paid_requests_disabled':AGENT_CONFIG['execution']['allow_paid_requests'] is False,
    }
    df_recovery_validation = pd.DataFrame([{'check':n,'passed':bool(v),'status':'OK' if v else 'ERROR'} for n,v in recovery_checks.items()])
    if not all(recovery_checks.values()):
        display(df_recovery_validation)
        raise RuntimeError('Recovery validation failed; do not execute API experiments.')
    # Check later attempts without treating them as included in historical subtotal.
    later_attempts = sorted(str(p.parent.relative_to(API_RUNS_DIR)) for p in API_RUNS_DIR.rglob('attempt_started.json') if not p.is_relative_to(SMOKE_RUN_DIR) and not p.is_relative_to(A3_RUN_DIR))
    df_later_attempts = pd.DataFrame([{'run':p,'validated':(API_RUNS_DIR/p/'validated_response.json').is_file()} for p in later_attempts],columns=['run','validated'])
    if later_attempts:
        print('WARNING: later API attempts exist; historical subtotal excludes them. Inspect df_later_attempts before further paid requests.')
    def save_research_report(filename,title,objective,sections,conclusions,limitations=None,next_steps=None):
        if Path(filename).name != filename:
            raise ValueError('Use a filename, not a path.')
        path = CODEBOOK_REPORTS_DIR/filename
        lines = [f'# {title}','',f'Дата формирования: {datetime.now():%d.%m.%Y %H:%M:%S}','',f'Taxonomy version: {TAXONOMY_VERSION}','',f'Codebook version: {CODEBOOK_VERSION}','','## 1. Цель этапа','',objective,'','## 2. Результаты','']
        for name,content in sections.items():
            lines.extend([f'### {name}',''])
            if isinstance(content,pd.DataFrame): lines.extend(['```text',content.to_string(index=False),'```',''])
            elif isinstance(content,(dict,list)): lines.extend(['```json',json.dumps(content,ensure_ascii=False,indent=4,default=str),'```',''])
            else: lines.extend([str(content),''])
        lines.extend(['## 3. Выводы','',conclusions,''])
        if limitations: lines.extend(['## 4. Ограничения','',limitations,''])
        if next_steps: lines.extend(['## 5. Следующие действия','',next_steps,''])
        # Avoid replacing existing reports by accident.
        with path.open('x',encoding='utf-8') as f: f.write('\n'.join(lines))
        print('Отчёт сохранён:',path)
        return path
    # Explicitly restore public notebook variables; never export credential values.
    state = {k:v for k,v in locals().items() if k.startswith(('df_','AGENT_','CODEBOOK_','TAXONOMY_','SECRETS_','smoke_','previous_')) or k in {
        'PROJECT_ROOT','RUBRIC_VERSION','PROMPT_VERSION','RANDOM_STATE','NOTEBOOK_NAME','API_RUNS_DIR','api_calibration_dir','SMOKE_RUN_DIR','A3_RUN_DIR','deepseek_discovery_dir','RECOVERY_ARTIFACTS','deepseek_provider_path','taxonomy_tables','PRIORITY_SYSTEM_PROMPT','criteria_records','rubric_records','entity_columns','calibration_entity_records','full_entity_records','PRIMARY_DEEPSEEK_MODEL','REVIEW_DEEPSEEK_MODEL','DEEPSEEK_PRICING','PRICING_METADATA','USD_RUB_BUDGET_RATE','PROJECT_BUDGET_RUB','BUDGET_ALLOCATION','recovery_checks','save_research_report','credentials_configured','pd','np','plt','sns','requests','dotenv_values','display','cohen_kappa_score','gamestudy','EntityInput','CriterionAssessment','AssessmentRequest','AssessmentResponse','validate_assessment_response','BaseLLMProvider','MockProvider','build_priority_messages','build_assessment_batches','import_manual_response','DeepSeekProvider','calculate_usage_cost'}}
    state.update(Path=Path,datetime=datetime,uuid4=uuid4,perf_counter=perf_counter,os=os,sys=sys,json=json,hashlib=hashlib)
    display(df_recovery_validation)
    print('Research session: RECOVERED (17/17). New API calls: 0.')
    print(f'Historical SMOKE + A3-B05 estimate: {previous_calibration_cost:.6f} RUB')
    return state
