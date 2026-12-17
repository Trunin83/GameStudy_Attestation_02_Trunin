"""Check existence of input artifacts and completeness of the archived LLM runs; no API calls."""
import argparse
import json
from pathlib import Path

REQUIRED = [
    'GameStudy_Attestation_02.ipynb', 'data/game_profile_v1.parquet',
    'data/binary_feature_dictionary_v1.csv',
    'sources/ml/ml_split_v1.csv', 'sources/ml/baseline_03_missing_values.csv',
    'sources/ml/final_04_final_test.csv',
    'data/neural/retrieval_corpus.csv', 'data/neural/retrieval_taxonomy.csv',
    *['data/neural/historical/'+x for x in ('retrieval_chunks.csv','retrieval_comparison.csv','semantic_candidates.csv','semantic_config.json','T1.npy','T2.npy','T3.npy','tfidf_candidates.csv','tfidf_summary.csv','tfidf_top20.csv')],
    'codebook/working/operational_v01/export/full_pilot_consolidated_v02/full_pilot_codebook_clean.jsonl',
    'src/gamestudy/gip_identification_pipeline.py',
    'reports/07_05_llm_reproduction_comparison.md',
]

def check(root):
    errors = [f'Missing: {x}' for x in REQUIRED if not (root/x).is_file()]
    for phase in ('historical/pilot_v02', 'reproduction_v02'):
        base = root/'data/identification'/phase
        ids = set()
        for p in (base/'results').glob('*/execution_request.json'):
            try:
                request = json.loads(p.read_text(encoding='utf-8'))
                app_id = int(json.loads(request['request']['messages'][1]['content'])['app_id'])
                if app_id in ids:
                    errors.append(f'{phase}: duplicate app_id {app_id}')
                ids.add(app_id)
                candidates = ['validated_recovered_response.json','validated_response.json']
                if phase.startswith('historical'):
                    candidates.append('parsed_response.json')
                response = next((p.parent/x for x in candidates if (p.parent/x).is_file()),None)
                if not response:
                    errors.append(f'{phase}/{app_id}: validated response absent')
                else:
                    rows = json.loads(response.read_text(encoding='utf-8'))['annotations']
                    if len(rows)!=20 or len({r['entity_id'] for r in rows})!=20:
                        errors.append(f'{phase}/{app_id}: expected 20 distinct annotations')
                if not (p.parent/'raw_response.json').is_file():
                    errors.append(f'{phase}/{app_id}: raw response absent')
            except Exception as e:
                errors.append(f'{phase}/{p.parent.name}: {type(e).__name__}: {e}')
        if ids != {570, 394360, 413150}:
            errors.append(f'{phase}: expected 3 games, found {sorted(ids)}')
    return errors

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('root',type=Path,nargs='?',default=Path.cwd());args=parser.parse_args()
    errors=check(args.root)
    print('\n'.join(errors) if errors else 'Input and archived-run checks: PASSED (not an end-to-end execution test).')
    raise SystemExit(bool(errors))
