"""Local operation reports; no document text, credentials, or raw exception messages."""
import json, time, uuid, traceback, os, platform, logging

LOG=logging.getLogger(__name__)
from datetime import datetime, timezone
from pathlib import Path
from contextlib import contextmanager

def now(): return datetime.now(timezone.utc).isoformat()

def read(p):
    try: return json.loads(p.read_text(encoding='utf-8'))
    except (OSError,ValueError): return {}

class Operation:
    def __init__(self,root,stage,**meta):
        self.root=Path(root); self.start=time.monotonic(); self.id=uuid.uuid4().hex
        self.folder=self.root/'reports/runtime'
        self.path=self.folder/(self.id+'.md'); self.data=dict(report_id=self.id,stage=stage,started_utc=now(),status='INCOMPLETE',python=platform.python_version(),app_version='0.9.4-rc',metadata=meta); self.run=None
        self.write()
    def write(self):
        """Best-effort reporting: a locked log must never abort the operation."""
        self.data['elapsed_seconds']=round(time.monotonic()-self.start,3)
        content='# GameStudy — Diagnostics\n\n```json\n'+json.dumps(self.data,ensure_ascii=False,indent=2)+'\n```\n'
        try:
            self.folder.mkdir(parents=True,exist_ok=True)
            tmp=self.folder/(self.id+'.'+uuid.uuid4().hex+'.tmp')
            try:
                tmp.write_text(content,encoding='utf-8')
                for delay in (0,0.05,0.15,0.35):
                    if delay: time.sleep(delay)
                    try:
                        os.replace(tmp,self.path)
                        return True
                    except PermissionError:
                        continue
                # The destination may be locked by Windows or synchronization.
                # Preserve the old report and create a uniquely named snapshot.
                alt=self.folder/(self.id+'-'+uuid.uuid4().hex+'.md')
                with alt.open('x',encoding='utf-8') as f: f.write(content)
                self.path=alt
                LOG.warning('Diagnostic destination locked; saved snapshot %s',alt.name)
                return True
            finally:
                try: tmp.unlink(missing_ok=True)
                except OSError: pass
        except OSError as exc:
            LOG.warning('Diagnostic write failed: %s (report %s)',type(exc).__name__,self.id)
            return False
    def bind(self,run):
        self.run=Path(run); self.data['run_id']=self.run.name
        self.data['run_path']=self.run.relative_to(self.root).as_posix() if self.run.is_relative_to(self.root) else None
        self.data['attempt_preexisting']=(self.run/'attempt_started.json').exists(); self.write()
    def finish(self,status='SUCCESS',**meta):
        self.data.update(status=status,finished_utc=now()); self.data['metadata'].update(meta); self.safe_collect(); self.write()
    def safe_collect(self):
        try: self.collect()
        except Exception as exc: LOG.warning('Diagnostic collection failed: %s',type(exc).__name__)
    def collect(self):
        if self.run is None: return
        d=self.run; names=['attempt_started.json','raw_response.json','parsed_response.json','assembled_response.json','rc094_assembled_response.json','cost.json','usage.json','validation_error.json','connection_error.json','validated_plan.json','validated_profile.json','validated_product_recovered.json','validated_repaired_plan.json','product_recovery_log.json','correction_log.json','assembly_log.json','rc094_assembly_log.json','manual_recovery_response.json','manual_recovery_log.json','profile_recovery_log.json']
        self.data['artifacts']={n:(d/n).exists() for n in names}
        for name,keys in [('cost.json',('estimated_cost_rub','prompt_tokens','completion_tokens','total_tokens')),('attempt_started.json',('reserved_rub',)),('usage.json',('actual_model','elapsed_seconds'))]:
            record=read(d/name); self.data[name]={k:record[k] for k in keys if k in record}
        usage=read(d/'usage.json').get('usage') or {}
        self.data['tokens']={k:usage[k] for k in ('prompt_tokens','completion_tokens','total_tokens') if k in usage}
        for n in ('product_recovery_log.json','correction_log.json','assembly_log.json','rc094_assembly_log.json'):
            log=read(d/n)
            if isinstance(log,list): self.data[n+'_count']=len(log)
        # Diagnostic counts and ordinary Txx identifiers, never free document text.
        for n in ('manual_recovery_log.json','profile_recovery_log.json'):
            audit=read(d/n)
            if isinstance(audit,dict) and audit.get('version')=='local-recovery-v01':
                self.data[n+'_summary']={'decisions':len(audit.get('decisions',[])),'normalizations':len(audit.get('assembly_or_reference_changes',[])),'new_api_requests':audit.get('new_api_requests'),'human_review_required':audit.get('human_review_required')}
        try:
            import re
            from .local_recovery import competency_issues,profile_from_saved,topic_issues
            req=read(d/'execution_request.json'); raw=read(d/'parsed_response.json')
            user=next(json.loads(m['content']) for m in req.get('messages',[]) if m.get('role')=='user')
            if 'research_data' in user and 'mechanics' in raw:
                info=topic_issues(raw,user['research_data'])
                self.data['topic_diagnostics']={k:({'count':len(v),'topic_ids':[t for t in v if re.fullmatch(r'T[0-9]{1,6}',t)]} if isinstance(v,list) else v) for k,v in info.items()}
            elif 'metadata' in user and 'topics' in raw and 'competencies' in raw:
                issues=competency_issues(profile_from_saved(user,raw))
                self.data['competency_diagnostics']={'unknown_reference_count':len(issues),'affected_topics':sorted({x['topic_id'] for x in issues if re.fullmatch(r'T[0-9]{1,6}',x['topic_id'])}),'format_match_count':sum(x['format_match'] is not None for x in issues)}
        except Exception:
            # Diagnostic collection must not mask the original failure.
            pass
    def fail(self,exc):
        self.safe_collect(); chain=[]; e=exc
        while e is not None and len(chain)<5:
            chain.append(type(e).__name__); e=e.__cause__ or e.__context__
        self.data['exception_types']=chain
        self.data['frames']=[{'file':Path(f.filename).name,'line':f.lineno,'function':f.name} for f in traceback.extract_tb(exc.__traceback__)]
        if hasattr(exc,'errors'):
            try: self.data['validation_errors']=[{'type':x['type'],'location':[v if isinstance(v,int) or v in ('mechanics','topic_ids_note','topic_ids','topic_integration','mechanic_ids','entity_ids','design_type','game_research_references','profile_id','discipline','primary_genre_id','depth','competition') else '<field>' for v in x['loc']]} for x in exc.errors()]
            except Exception: pass
        status='INTERNAL_ERROR'
        if any(x in chain for x in ('APIConnectionError','APITimeoutError')): status='API_OUTCOME_UNKNOWN'
        elif any(t in chain for t in ('ValidationError','ProfileReferenceError','TopicCoverageError')) or (self.run and (self.run/'validation_error.json').exists()): status='VALIDATION_FAILED'
        elif isinstance(exc,KeyboardInterrupt): status='CANCELLED'
        elif isinstance(exc,PermissionError): status='PERMISSION_BLOCKED'
        self.finish(status)

@contextmanager
def operation(root,stage,**meta):
    op=Operation(root,stage,**meta)
    try: yield op
    except (Exception,KeyboardInterrupt) as exc:
        try: op.fail(exc)
        except Exception as log_exc: LOG.warning('Diagnostic failure handling failed: %s',type(log_exc).__name__)
        raise
    else:
        if op.data['status']=='INCOMPLETE': op.finish()
