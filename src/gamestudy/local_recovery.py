"""Explicit, offline correction of persisted DIP/GDP responses.

No network, no budget writes, no automatic choice of missing semantic links.
Original request/response files are never replaced. Final validated draft is
written last, and every changed top-level field is recorded.
"""
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import unicodedata

from .dip_pipeline import validate_profile
from .gdp_assembler import assemble_gdp
from .gdp_recovery import recover_references
from .gdp_validator import validate_gdp

META = ('schema_version', 'profile_id', 'source_file', 'source_sha256', 'review_status')
RUN_FOLDERS = {'dip': 'data/discipline_intelligence/upload_runs',
               'gdp': 'data/gamification_design/plans/mvp_v02'}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _message_data(req):
    for message in req['messages']:
        if message.get('role') == 'user':
            value = json.loads(message['content'])
            if isinstance(value, dict):
                return value
    raise ValueError('Saved request is missing its input data')


def load_run(root, kind, run_id):
    """Use a single explicit saved run, not the current widget parameters."""
    if kind not in RUN_FOLDERS or not re.fullmatch(r'[0-9a-f]{64}', run_id):
        raise ValueError('Invalid recovery run ID')
    base = (Path(root).resolve() / RUN_FOLDERS[kind]).resolve()
    d = (base / run_id).resolve()
    if d.parent != base:
        raise ValueError('Run is outside the recovery directory')
    for name in ('execution_request.json', 'parsed_response.json', 'cost.json', 'attempt_started.json'):
        if not (d / name).is_file() or (d / name).resolve().parent != d:
            raise ValueError(f'Saved attempt is missing {name}')
    if read_json(d / 'attempt_started.json').get('run_id') != run_id:
        raise ValueError('Attempt identity mismatch')
    request = read_json(d / 'execution_request.json')
    data = _message_data(request)
    raw = read_json(d / 'parsed_response.json')
    if kind == 'dip' and ('metadata' not in data or 'topics' not in raw or 'competencies' not in raw):
        raise ValueError('Not a DIP extraction response')
    if kind == 'gdp' and ('research_data' not in data or 'mechanics' not in raw):
        raise ValueError('Not a GDP response')
    return d, request, data, raw, read_json(d / 'cost.json')


def list_recoverable(root, kind):
    """List saved attempts with a response and without a final validated result."""
    base = Path(root) / RUN_FOLDERS[kind]
    final = ('validated_profile.json',) if kind == 'dip' else (
        'validated_plan.json', 'validated_repaired_plan.json', 'validated_product_recovered.json')
    rows = []
    for path in base.glob('*/parsed_response.json'):
        if any((path.parent / n).exists() for n in final):
            continue
        try:
            d, req, data, raw, cost = load_run(root, kind, path.parent.name)
            title = raw.get('title' if kind == 'dip' else 'concept_name', '')
            rows.append((d.name, str(title), path.stat().st_mtime))
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return sorted(rows, key=lambda x: x[2], reverse=True)


def profile_from_saved(data, raw):
    p = deepcopy(raw)
    meta = data['metadata']
    for k in META:
        p[k] = deepcopy(meta[k])
    return p


def known_codes(profile):
    return sorted({c['code'] for c in profile['competencies']} |
                  {c['indicator'] for c in profile['competencies'] if c.get('indicator')})


def _format_key(code):
    # Formatting equivalence only: never substitute digits or letters.
    normalized = unicodedata.normalize('NFKC', code).casefold()
    normalized = re.sub(r'[\u2010-\u2015\u2212]', '-', normalized)
    return ''.join(normalized.split())


def competency_issues(profile):
    codes = known_codes(profile)
    issues = []
    for topic in profile['topics']:
        for code in dict.fromkeys(topic.get('indicator_codes', [])):
            if code not in codes:
                matches = [c for c in codes if _format_key(c) == _format_key(code)]
                issues.append({'topic_id': topic['topic_id'], 'code': code,
                               'format_match': matches[0] if len(matches) == 1 else None})
    return issues


def repair_profile_links(profile, decisions):
    """Each unknown occurrence requires explicit exact replacement or removal.

    decisions[(topic_id, original_code)] = known code or None (exclude link).
    """
    expected = {(x['topic_id'], x['code']) for x in competency_issues(profile)}
    if set(decisions) != expected:
        raise ValueError('Every unknown reference must be resolved explicitly')
    codes = set(known_codes(profile))
    if any(v is not None and v not in codes for v in decisions.values()):
        raise ValueError('Replacement must be a code already present in the profile')
    result = deepcopy(profile)
    log = []
    for t in result['topics']:
        after = []
        for code in t.get('indicator_codes', []):
            key = (t['topic_id'], code)
            if key in decisions:
                val = decisions[key]
                log.append({'topic_id': key[0], 'before': code, 'after': val,
                            'action': 'MANUAL_EXCLUDE_UNCONFIRMED' if val is None else 'MANUAL_REPLACE_CODE'})
            else:
                val = code
            if val is not None:
                after.append(val)
        t['indicator_codes'] = after
    if log:
        result['notes'].append('Связи тем с компетенциями уточнены пользователем при локальном восстановлении; исходный ответ и журнал изменений сохранены. Экспертная проверка не заменена.')
    validate_profile(result)
    return result, log


def topic_issues(raw, payload):
    topics = payload['discipline_profile']['topics']
    known = {t['topic_id'] for t in topics}
    forward = {t for m in raw['mechanics'] for t in m['topic_ids']}
    integration = Counter(t['topic_id'] for t in raw['topic_integration'])
    return {'unknown_mechanic_topics': sorted(forward - known),
            'unknown_integration_topics': sorted(set(integration) - known),
            'duplicate_integration_topics': sorted(t for t, n in integration.items() if n > 1),
            'integration_without_mechanics': sorted(set(integration) - forward),
            'mechanics_without_integration': sorted(forward - set(integration)),
            'uncovered_rpd_topics': sorted(known - forward),
            'coverage_required': payload['teacher_configuration']['scope'] == 'entire_course'}


def add_confirmed_topic_links(raw, payload, decisions):
    """For each explicitly selected missing topic, add only approved links.

    decisions[topic_id] = {'mechanic_ids': [...], 'educational_application': str}.
    Caller must check that the mechanics actually implement the new application.
    No heuristic choice of links; missing or duplicate IDs remain invalid.
    """
    result = deepcopy(raw)
    info = topic_issues(raw, payload)
    if any(info[k] for k in ('unknown_mechanic_topics','unknown_integration_topics','duplicate_integration_topics')):
        raise ValueError('Unknown/duplicate topic IDs require manual JSON correction')
    wanted = set(info['integration_without_mechanics']) | set(info['mechanics_without_integration'])
    if info['coverage_required']:
        wanted.update(info['uncovered_rpd_topics'])
    if set(decisions) != wanted:
        raise ValueError('All missing links/descriptions must be addressed')
    mechanics = {m['mechanic_id']: m for m in result['mechanics']}
    if len(mechanics) != len(result['mechanics']):
        raise ValueError('Duplicate mechanic ID')
    integrations = {t['topic_id']: t for t in result['topic_integration']}
    log = []
    for tid, choice in sorted(decisions.items()):
        mids = choice['mechanic_ids']
        application = choice['educational_application'].strip()
        if not mids or len(mids) != len(set(mids)) or not set(mids) <= mechanics.keys() or not application:
            raise ValueError(f'{tid}: choose existing mechanics and describe educational application')
        before = [mid for mid, m in mechanics.items() if tid in m['topic_ids']]
        if not set(before) <= set(mids):
            raise ValueError(f'{tid}: existing direct links must not be discarded silently')
        for mid in mids:
            if tid not in mechanics[mid]['topic_ids']:
                mechanics[mid]['topic_ids'].append(tid)
        row = integrations.get(tid)
        if row is None:
            row = {'topic_id': tid, 'educational_application': application}
            result['topic_integration'].append(row)
        else:
            row['educational_application'] = application
        log.append({'action': 'MANUAL_TOPIC_LINK', 'topic_id': tid, 'before': before,
                    'after': mids, 'educational_application': application})
    return result, log


def preview_gdp(candidate, request, data):
    payload = data['research_data']
    assembled, changes = assemble_gdp(candidate, payload, historical=not bool(request.get('assembler_version')))
    repaired, ref_changes = recover_references(assembled, payload)
    plan = validate_gdp(repaired, payload)
    return plan, changes + ref_changes


def _write_once(path, data):
    path = Path(path)
    if path.exists():
        if read_json(path) != data:
            raise FileExistsError(f'Existing recovery differs: {path.name}. Not overwritten.')
        return
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def _audit(d, kind, original, candidate, decisions, normalizations):
    return {'version': 'local-recovery-v01', 'run_id': d.name, 'operation': kind,
            'status': 'MANUALLY_RECOVERED_STRUCTURAL_PASS', 'user_confirmed': True,
            'human_review_required': True, 'new_api_requests': 0,
            'original_response_sha256': _sha(d / 'parsed_response.json'),
            'original_request_sha256': _sha(d / 'execution_request.json'),
            'changed_fields': sorted(k for k in original.keys() | candidate.keys()
                                     if k not in original or k not in candidate or original[k] != candidate[k]),
            'decisions': decisions, 'assembly_or_reference_changes': normalizations}


def save_profile_recovery(root, run_id, candidate, decisions, *, approved=False):
    if not approved:
        raise PermissionError('Explicit approval is required')
    d, request, data, raw, cost = load_run(root, 'dip', run_id)
    original = profile_from_saved(data, raw)
    if any(candidate.get(k) != original[k] for k in META):
        raise ValueError('Source metadata cannot be changed')
    validate_profile(candidate)
    if (d / 'validated_profile.json').exists():
        raise FileExistsError('Existing validated profile must not be replaced')
    log = _audit(d, 'dip', raw, candidate, decisions, [])
    _write_once(d / 'profile_recovery_log.json', log)
    _write_once(d / 'validated_profile.json', candidate)
    return candidate, cost, d


def save_gdp_recovery(root, run_id, candidate, decisions, *, approved=False):
    if not approved:
        raise PermissionError('Explicit approval is required')
    d, request, data, raw, cost = load_run(root, 'gdp', run_id)
    if any((d / n).exists() for n in ('validated_plan.json','validated_repaired_plan.json','validated_product_recovered.json')):
        raise FileExistsError('Existing final plan must not be replaced')
    plan, normalizations = preview_gdp(candidate, request, data)
    log = _audit(d, 'gdp', raw, candidate, decisions, normalizations)
    # Save the pre-assembly corrected response separately for replay.
    _write_once(d / 'manual_recovery_response.json', candidate)
    _write_once(d / 'manual_recovery_log.json', log)
    _write_once(d / 'validated_product_recovered.json', plan.model_dump(mode='json'))
    return plan, cost, d
