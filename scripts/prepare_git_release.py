"""Stage a separate Git directory from the author's latest local project. No Git/API writes."""
import argparse
import hashlib
import importlib.metadata as md
import json
import platform
import re
import shutil
import textwrap
from pathlib import Path
from check_release import check

SEED = Path(__file__).resolve().parents[1]
ALLOW = {'.py','.ipynb','.csv','.json','.jsonl','.npy','.npz','.parquet','.md','.png','.jpg','.jpeg','.svg','.txt','.yaml','.yml','.webp'}
BLOCK = {'.git','secrets','credentials','cache','.cache','__pycache__','.ipynb_checkpoints','.venv','venv','node_modules'}
SECRET = re.compile(rb'(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|hf_[A-Za-z0-9]{20,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)')

def safe_copy(src,dst):
    if not src.is_file() or src.is_symlink(): return
    if src.suffix.lower() not in ALLOW or src.name.startswith('.env'): return
    if src.suffix.lower() in {'.py','.ipynb','.csv','.json','.jsonl','.md','.txt','.yaml','.yml'} and SECRET.search(src.read_bytes()):
        raise RuntimeError(f'Potential credential pattern; review before export: {src.name}')
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)

def copy_tree(src,dst):
    if not src.is_dir(): return
    for p in src.rglob('*'):
        rel=p.relative_to(src)
        if any(x.lower() in BLOCK or x.startswith('.env') for x in rel.parts): continue
        safe_copy(p,dst/rel)

def source_text(c): return ''.join(c.get('source',[]))

def portable_notebook(src,dst,conclusions):
    n=json.loads(src.read_text(encoding='utf-8-sig'))
    n['cells'][0]['source']=['# GameStudy — промежуточная аттестация № 2\n','## Прогнозирование пользовательской активности игр и нейросетевой поиск игровых сущностей\n','**Автор:** Трунин Григорий Александрович.\n','Экспериментальные результаты зафиксированы в отчётах от 17.12.2026. Сохранённые выводы ячеек отражают предыдущие локальные запуски. Онлайн-вызовы отключены по умолчанию.\n']
    for c in n['cells']:
        s=source_text(c)
        if c.get('cell_type')!='code': continue
        if 'BASE_DIR = Path(' in s and 'SEED = 42' in s:
            a=s.index('BASE_DIR = Path(');b=s.index('SEED = 42',a)
            s=s[:a]+'''# Run Jupyter from the repository root.
ROOT = Path.cwd().resolve()
OLD_ROOT = ROOT  # compatibility with historical fallback paths
SRC = ROOT / "sources"
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)
DATA = ROOT / "data" / "game_profile_v1.parquet"
ENABLE_ONLINE_REQUESTS = False  # explicit opt-in only; do not use Run All when enabled

'''+s[b:]
        if 'client.models.list()' in s:
            s='''# Offline default: historical model ID is a configuration value, not a live check.
import os
HISTORICAL_MODEL_ID = "deepseek-flash"
SECRETS_PATH = Path(os.environ.get("GAMESTUDY_SECRETS_PATH", str(Path.home() / "AppData" / "Local" / "GameStudy" / "secrets" / ".env")))
if ENABLE_ONLINE_REQUESTS:
'''+textwrap.indent(s,'    ')+'''\nelse:
    available_models = []
    print("Offline mode: live model availability not checked.")
'''
        elif 'execute_identification(' in s and not s.lstrip().startswith('def '):
            s='if ENABLE_ONLINE_REQUESTS:\n'+textwrap.indent(s,'    ')+'\nelse:\n    print("Offline mode: paid request skipped.")\n'
        elif 'filename="07_03_llm_preflight.md"' in s:
            s='if ENABLE_ONLINE_REQUESTS:\n'+textwrap.indent(s,'    ')+'\nelse:\n    print("Archived preflight report retained.")\n'
        c['source']=s.splitlines(keepends=True)
    # Append only once; do not fabricate executed outputs.
    if not any('## Обобщающие выводы по аттестации № 2' in source_text(c) for c in n['cells']):
        n['cells'].append({'cell_type':'markdown','metadata':{},'source':('## Обобщающие выводы по аттестации № 2\n\n'+conclusions.split('\n',1)[1]).splitlines(keepends=True)})
    # Redact local account paths in saved text outputs; leave numerical outputs unchanged.
    raw=json.dumps(n,ensure_ascii=False,indent=1)
    raw=raw.replace('C:\\\\Users\\\\truni', '<USER_HOME>').replace('C:/Users/truni','<USER_HOME>')
    if SECRET.search(raw.encode()): raise RuntimeError('Potential credential pattern in notebook; review locally.')
    json.loads(raw)
    dst.write_text(raw+'\n',encoding='utf-8')


def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--destination',type=Path,required=True);p.add_argument('--notebook',type=Path);p.add_argument('--old-root',type=Path);a=p.parse_args()
    source=a.source.resolve();dest=a.destination.resolve();old=(a.old_root or source.parent/'_1 - Attestation').resolve()
    notebook=(a.notebook or source/'GameStudy_Attestation_02.ipynb').resolve()
    if not source.is_dir() or not notebook.is_file(): raise SystemExit('Source or latest notebook not found. Use --notebook for the actual saved filename.')
    if dest==source or source in dest.parents or dest==SEED or SEED in dest.parents or (dest.exists() and any(dest.iterdir())):
        raise SystemExit('Destination must be a separate new/empty directory outside source and template.')
    dest.mkdir(parents=True,exist_ok=True)
    for f in ('README.md','CONCLUSIONS.md','summary_metrics.json','requirements.txt','.gitignore'):
        shutil.copy2(SEED/f,dest/f)
    for folder in ('sources','src','codebook','reports','data','outputs','scripts'):
        copy_tree(SEED/folder,dest/folder)
    for folder in ('sources','src/gamestudy','codebook/working/operational_v01/export/full_pilot_consolidated_v02','reports','outputs','data/neural','data/identification/historical/pilot_v02','data/identification/reproduction_v02'):
        copy_tree(source/folder,dest/folder)
    for name in ('game_profile_v1.parquet','binary_feature_dictionary_v1.csv'):
        for candidate in (source/'data'/name,old/'data/processed'/name):
            if candidate.is_file(): safe_copy(candidate,dest/'data'/name);break
    portable_notebook(notebook,dest/'GameStudy_Attestation_02.ipynb',(dest/'CONCLUSIONS.md').read_text(encoding='utf-8'))
    versions={}
    for line in (dest/'requirements.txt').read_text().splitlines():
        if not line.strip() or line.startswith('#'):continue
        name=line.split('==')[0].strip()
        try:versions[name]=md.version(name)
        except md.PackageNotFoundError:versions[name]=None
    (dest/'requirements-local.txt').write_text('\n'.join(f'{k}=={v}' if v else k for k,v in versions.items())+'\n',encoding='utf-8')
    (dest/'environment.json').write_text(json.dumps({'python':platform.python_version(),'direct_dependencies':versions},indent=2)+'\n',encoding='utf-8')
    errors=check(dest)
    (dest/'release_check.json').write_text(json.dumps({'passed':not errors,'errors':errors,'notebook_end_to_end_tested':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    manifest={str(f.relative_to(dest)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(dest.rglob('*')) if f.is_file()}
    (dest/'SHA256SUMS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Staged:',dest);print('\n'.join(errors) if errors else 'Input and archived-run checks: PASSED.')
    if errors: print('Do not publish as fully reproducible until missing artifacts are resolved.')
    return int(bool(errors))
if __name__=='__main__': raise SystemExit(main())
