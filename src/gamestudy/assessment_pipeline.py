"""GameStudy priority assessment runner v0.1. No network on import or prepare.
Sequential use in one Jupyter kernel. Budget figures are estimates, not billing caps.
"""
import hashlib
import json
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from uuid import NAMESPACE_URL, uuid5

from .schemas import AssessmentRequest, AssessmentResponse
from .prompt_builder import build_priority_messages
from .validation import validate_assessment_response
from .usage_tracker import calculate_usage_cost
from .deepseek_provider import DeepSeekProvider


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)


def _hash(value):
    return hashlib.sha256(_json(value).encode('utf-8')).hexdigest()


def _freeze(path, value):
    text = _json(value)
    if path.exists():
        if path.read_text(encoding='utf-8') != text:
            raise ValueError(f'Frozen artifact differs: {path.name}')
    else:
        with path.open('x', encoding='utf-8') as f:
            f.write(text)


def _read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def prepare_experiment(run_dir, entity_records, criteria_records, rubric_records,
                       system_prompt, class_records, *, experiment_id,
                       prompt_version='priority-assessment-v0.3.0',
                       rubric_version='0.2-draft', batch_size=10,
                       max_output_tokens=10000, model_id='deepseek-flash'):
    """Freeze stable request IDs and complete messages. No API requests."""
    run_dir = Path(run_dir)
    if not entity_records or batch_size < 1:
        raise ValueError('Empty entities or invalid batch size')
    ids = [r['entity_id'] for r in entity_records]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate entity IDs')
    classes = [{k: r[k] for k in ('class_id','name_ru','name_en','analytic_layer')} for r in class_records]
    if len(classes) != 10 or len({r['class_id'] for r in classes}) != 10:
        raise ValueError('Expected ten unique classes')
    if not {r['class_id'] for r in entity_records} <= {r['class_id'] for r in classes}:
        raise ValueError('Unknown class')
    run_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for i in range(0, len(entity_records), batch_size):
        chunk = entity_records[i:i+batch_size]
        identity = _hash([experiment_id, prompt_version, rubric_version, model_id,
                          system_prompt, classes, criteria_records, rubric_records, chunk])
        rid = str(uuid5(NAMESPACE_URL, 'gamestudy:'+identity))
        req = AssessmentRequest.model_validate(dict(request_id=rid, rubric_version=rubric_version,
                     observation_mode='OBS01', entities=chunk, criteria=[f'R{j:02}' for j in range(1,7)]))
        messages = build_priority_messages(req, criteria_records, rubric_records, system_prompt)
        payload = json.loads(messages[1]['content'])
        payload['taxonomy_classes'] = classes
        messages[1]['content'] = _json(payload)
        artifact = dict(experiment_id=experiment_id, prompt_version=prompt_version,
                        model_id=model_id, max_output_tokens=max_output_tokens,
                        request=req.model_dump(mode='json'), messages=messages)
        filename = f'{rid}.json'
        _freeze(run_dir / filename, artifact)
        records.append(dict(request_id=rid, filename=filename, sha256=_hash(artifact), entities=len(chunk)))
    manifest = dict(experiment_id=experiment_id, requests=records)
    _freeze(run_dir/'manifest.json', manifest)
    return records


class BudgetLedger:
    """SQLite reservations survive kernel restart. Historical estimates seeded once."""
    def __init__(self, path, historical_rub=3.1224528, project_limit=500):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.historical = float(historical_rub)
        self.limit = float(project_limit)
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY, historical REAL, cap REAL)')
            db.execute('INSERT OR IGNORE INTO settings VALUES (1,?,?)',(self.historical,self.limit))
            if db.execute('SELECT historical,cap FROM settings WHERE id=1').fetchone() != (self.historical,self.limit):
                raise ValueError('Ledger settings differ')
            db.execute('CREATE TABLE IF NOT EXISTS attempts (id TEXT PRIMARY KEY, scope TEXT, reserved REAL, actual REAL, status TEXT, created TEXT)')

    def reserve(self, rid, scope, estimate, scope_limit):
        if not 0 < estimate <= scope_limit:
            raise ValueError('Invalid reservation')
        with sqlite3.connect(self.path) as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM attempts WHERE id=?',(rid,)).fetchone():
                raise PermissionError('Attempt already registered; no automatic retry')
            spent = db.execute('SELECT COALESCE(SUM(COALESCE(actual,reserved)),0) FROM attempts').fetchone()[0]
            scoped = db.execute('SELECT COALESCE(SUM(COALESCE(actual,reserved)),0) FROM attempts WHERE scope=?',(scope,)).fetchone()[0]
            if self.historical + spent + estimate > self.limit or scoped + estimate > scope_limit:
                raise PermissionError('Estimated budget exhausted')
            db.execute('INSERT INTO attempts VALUES (?,?,?,NULL,?,?)',
                       (rid,scope,estimate,'RESERVED',datetime.now(timezone.utc).isoformat()))

    def settle(self, rid, actual):
        if not 0 <= actual < float('inf'):
            raise ValueError('Invalid cost')
        with sqlite3.connect(self.path) as db:
            cursor = db.execute("UPDATE attempts SET actual=?,status='USAGE_RECORDED' WHERE id=? AND actual IS NULL",(actual,rid))
            if cursor.rowcount != 1:
                raise ValueError('Unknown or already settled request')

    def snapshot(self):
        with sqlite3.connect(self.path) as db:
            rows = db.execute('SELECT id,scope,reserved,actual,status,created FROM attempts ORDER BY created').fetchall()
        return [dict(zip(('request_id','scope','reserved_rub','actual_estimate_rub','status','created'),r)) for r in rows]


def execute_one(run_dir, request_id, ledger, secrets_path, prices, usd_rub_rate,
                *, scope, scope_limit, approved=False):
    """Execute a single frozen request; explicit approval required. No retries."""
    run_dir = Path(run_dir)
    manifest = _read(run_dir/'manifest.json')
    item = next(r for r in manifest['requests'] if r['request_id']==request_id)
    artifact = _read(run_dir/item['filename'])
    if _hash(artifact) != item['sha256']:
        raise ValueError('Request hash mismatch')
    req = AssessmentRequest.model_validate(artifact['request'])
    if req.request_id != request_id:
        raise ValueError('Request ID mismatch')
    result_dir = run_dir/'results'/request_id
    result_path = result_dir/'validated_response.json'
    def validate(response):
        if not all(validate_assessment_response(req,response,expected_mock=False).values()):
            raise ValueError('Response validation failed')
        if response.provider_id != 'deepseek_api' or response.model_id != artifact['model_id']:
            raise ValueError('Provider/model mismatch')
        return response
    if result_path.exists():
        return validate(AssessmentResponse.model_validate_json(result_path.read_text(encoding='utf-8')))
    if not approved:
        raise PermissionError('Paid request not approved')
    if result_dir.exists() and any(result_dir.iterdir()):
        raise PermissionError('Existing attempt artifacts; inspect before proceeding')
    result_dir.mkdir(parents=True,exist_ok=True)
    # Conservative planning heuristic, NOT a provider-enforced cap.
    estimate_input = len(_json(artifact['messages']).encode('utf-8'))+512
    estimate = (estimate_input*prices['input_cache_miss'] + artifact['max_output_tokens']*prices['output'])/1e6*usd_rub_rate
    def guard(current,messages,max_tokens):
        if current.model_dump(mode='json') != artifact['request'] or messages != artifact['messages'] or max_tokens != artifact['max_output_tokens']:
            raise PermissionError('Request differs from frozen plan')
        ledger.reserve(request_id,scope,estimate,scope_limit)
        _freeze(result_dir/'attempt_started.json',dict(request_id=request_id,sha256=item['sha256'],reserved_rub=estimate))
    def recorder(raw,metadata):
        _freeze(result_dir/'raw_response.json',raw)
        _freeze(result_dir/'usage.json',metadata)
        if metadata.get('usage') is not None:
            cost = calculate_usage_cost(metadata['usage'],prices,usd_rub_rate)
            _freeze(result_dir/'cost.json',cost)
            ledger.settle(request_id,cost['estimated_cost_rub'])
    provider = DeepSeekProvider(secrets_path=secrets_path,model_id=artifact['model_id'],
              messages_builder=lambda _: artifact['messages'],authorization_guard=guard,
              response_recorder=recorder,timeout=180,max_output_tokens=artifact['max_output_tokens'])
    response = validate(provider.assess(req))
    _freeze(result_path,response.model_dump(mode='json'))
    return response


def collect_results(run_dir):
    """Read complete validated results; fail on missing/invalid batches."""
    run_dir = Path(run_dir)
    rows, usage = [], []
    for item in _read(run_dir/'manifest.json')['requests']:
        a = _read(run_dir/item['filename'])
        if _hash(a) != item['sha256']:
            raise ValueError('Hash mismatch')
        req = AssessmentRequest.model_validate(a['request'])
        d = run_dir/'results'/req.request_id
        resp = AssessmentResponse.model_validate_json((d/'validated_response.json').read_text(encoding='utf-8'))
        if not all(validate_assessment_response(req,resp,expected_mock=False).values()) or resp.model_id != a['model_id'] or resp.provider_id != 'deepseek_api':
            raise ValueError('Invalid saved response')
        for r in resp.assessments:
            rows.append(dict(**r.model_dump(), request_id=req.request_id, experiment_id=a['experiment_id'],
                             provider_id=resp.provider_id, model_id=resp.model_id, rubric_version=req.rubric_version,
                             prompt_version=a['prompt_version'], observation_mode=req.observation_mode,
                             assessment_status='PROVISIONAL',is_mock=False))
        usage.append(dict(request_id=req.request_id, **_read(d/'cost.json'), elapsed_seconds=_read(d/'usage.json')['elapsed_seconds']))
    return rows, usage
