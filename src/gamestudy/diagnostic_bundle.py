"""Build a private, explicitly requested archive of one selected run."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile,ZIP_DEFLATED
import json,re
ALLOWED=('execution_request.json','parsed_response.json','validation_error.json','cost.json','usage.json','attempt_started.json','connection_error.json','assembly_log.json','assembled_response.json','product_recovery_log.json','rc094_assembly_log.json','rc094_assembled_response.json','correction_log.json','validated_plan.json','validated_repaired_plan.json','validated_product_recovered.json','validated_profile.json','manual_recovery_response.json','manual_recovery_log.json','profile_recovery_log.json')

def report_metadata(report):
    text=Path(report).read_text(encoding='utf-8')
    return json.loads(text.split('```json\n',1)[1].split('\n```',1)[0])

def make_bundle(root,report):
    root=Path(root).resolve(); report=Path(report).resolve()
    if report.parent!=root/'reports/runtime' or report.suffix!='.md': raise ValueError('Invalid report path')
    meta=report_metadata(report); rid=meta.get('run_id','')
    if not re.fullmatch(r'[0-9a-f]{64}',rid): raise ValueError('No valid experiment ID in this report')
    matches=[]
    for folder in ('data/gamification_design/plans','data/discipline_intelligence/upload_runs'):
        for p in (root/folder).rglob(rid):
            if p.is_dir() and p.resolve().is_relative_to((root/folder).resolve()): matches.append(p)
    if len(matches)!=1: raise ValueError('Expected exactly one experiment directory')
    d=matches[0]; out=BytesIO()
    with ZipFile(out,'w',ZIP_DEFLATED) as z:
        z.write(report,'diagnostics/'+report.name)
        z.writestr('manifest.json',json.dumps({'run_id':rid,'stage':meta.get('stage'),'run_path':d.relative_to(root).as_posix(),'publication_status':'PRIVATE_REVIEW_REQUIRED'},ensure_ascii=False,indent=2))
        for n in ALLOWED:
            p=d/n
            if p.is_file() and p.resolve().parent==d.resolve(): z.write(p,'experiment/'+n)
    return out.getvalue(),f'GameStudy_diagnostics_{rid[:12]}.zip'
