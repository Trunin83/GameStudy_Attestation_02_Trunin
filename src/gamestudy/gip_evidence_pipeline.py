"""Bounded, cached HTML acquisition for GameStudy; no LLM calls.
Only fetch public URLs explicitly listed by the researcher. Respect robots and access restrictions.
"""
import json, time, hashlib, re
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
import requests
import pandas as pd
from bs4 import BeautifulSoup
from .gip_schemas import GameSource, GameEvidence

VERSION='0.1.0'
UA='GameStudyResearch/0.1 (academic research; single-page requests)'

def sha(b): return hashlib.sha256(b).hexdigest()
def enc(obj): return (json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode('utf-8')
def freeze(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        if p.read_bytes()!=b: raise ValueError(f'Frozen artifact differs: {p}')
    else:
        with p.open('xb') as f: f.write(b)

def extract(html):
    soup=BeautifulSoup(html,'html.parser')
    title=soup.title.get_text(' ',strip=True) if soup.title else 'Untitled page'
    root=soup.select_one('.mw-parser-output, #mw-content-text, #game_area_description, article, main') or soup.body or soup
    for n in root.select('script,style,nav,footer,header,aside,noscript,.mw-editsection,.navbox,.toc'): n.decompose()
    parts=[]; heading='Introduction'
    for node in root.find_all(['h1','h2','h3','h4','p','li','tr']):
        if node.find_parent(['li','tr','p']): continue
        text=' '.join(node.get_text(' ',strip=True).split())
        if node.name.startswith('h'):
            heading=text or heading; continue
        if len(text)<40: continue
        parts.append((heading,text))
    return title,parts

def acquire(seed_path, output_dir, allow_network=False, delay=2.0):
    seeds=json.loads(Path(seed_path).read_text(encoding='utf-8-sig'))
    if not isinstance(seeds,list) or not seeds: raise ValueError('empty seed list')
    keys=[(s['app_id'],s['url']) for s in seeds]
    if len(set(keys))!=len(keys): raise ValueError('duplicate seeds')
    for s in seeds:
        u=urlsplit(s['url'])
        if u.scheme!='https' or not u.hostname or u.username or u.password: raise ValueError('HTTPS public URLs only')
    root=Path(output_dir)/('acquisition-'+sha(enc([VERSION,seeds]))[:16]); root.mkdir(parents=True,exist_ok=True)
    freeze(root/'seed_manifest.json',enc(seeds))
    session=requests.Session(); session.headers['User-Agent']=UA
    robots={}; summary=[]; all_sources=[]; all_evidence=[]
    def permitted(url):
        u=urlsplit(url); host=f'{u.scheme}://{u.netloc}'
        if host not in robots:
            time.sleep(delay)
            r=session.get(host+'/robots.txt',timeout=20,allow_redirects=False)
            if r.status_code==404: robots[host]=True
            elif r.status_code==200:
                rp=RobotFileParser(); rp.parse(r.text.splitlines()); robots[host]=rp
            else: robots[host]=False
        rule=robots[host]
        return rule if isinstance(rule,bool) else rule.can_fetch(UA,url)
    try:
        for s in seeds:
            app=int(s['app_id']); url=s['url']; key=sha(enc(s))[:20]; folder=root/'pages'/key
            folder.mkdir(parents=True,exist_ok=True)
            rec=folder/'result.json'; cached=rec.exists()
            if cached:
                result=json.loads(rec.read_text(encoding='utf-8'))
            elif not allow_network:
                result={'status':'NOT_FETCHED','detail':'Network not enabled'}
            else:
                try:
                    if not permitted(url): raise RuntimeError('ROBOTS_DENIED_OR_UNAVAILABLE')
                    time.sleep(delay)
                    with session.get(url,timeout=(10,30),stream=True,allow_redirects=False) as r:
                        if 300<=r.status_code<400: raise RuntimeError(f'REDIRECT_REVIEW_REQUIRED {r.status_code}: {r.headers.get("Location", "")}')
                        r.raise_for_status()
                        if 'html' not in r.headers.get('Content-Type','').lower(): raise RuntimeError('UNSUPPORTED_CONTENT_TYPE')
                        chunks=[]; size=0
                        for chunk in r.iter_content(65536):
                            size+=len(chunk)
                            if size>4_000_000: raise RuntimeError('RESPONSE_TOO_LARGE')
                            chunks.append(chunk)
                        raw=b''.join(chunks)
                    title,parts=extract(raw)
                    if not parts: raise RuntimeError('NO_TEXT_EXTRACTED')
                    # No inference from extraction success; pages may still be irrelevant or incomplete.
                    freeze(folder/'raw.html',raw)
                    freeze(folder/'paragraphs.json',enc([{'section':h,'text':t} for h,t in parts]))
                    sid=f'SRC-{app}-{sha(enc([url,sha(raw)]))[:16]}'
                    src=GameSource(source_id=sid,app_id=app,source_type=s['source_type'],locator=url,title=title,retrieved_at=datetime.now(timezone.utc),game_version=None,content_sha256=sha(raw),snapshot_path=(folder/'raw.html').relative_to(root).as_posix(),acquisition_method='PUBLIC_HTML_HTTP')
                    ev=[]
                    for i,(h,t) in enumerate(parts):
                        # One exact normalized paragraph/row, not an LLM-generated claim.
                        eid=f'EVD-{app}-{sha(enc([sid,i,t]))[:16]}'
                        ev.append(GameEvidence(evidence_id=eid,source_id=sid,app_id=app,evidence_text=t,locator=f'{(folder/"paragraphs.json").relative_to(root).as_posix()}#/{i}/text',observation_mode='OBS01',context=f'{h}; game version unknown',content_sha256=sha(t.encode())).model_dump(mode='json'))
                    result={'status':'EXTRACTED_UNREVIEWED','source':src.model_dump(mode='json'),'evidence':ev}
                except Exception as exc:
                    result={'status':'REVIEW_REQUIRED','detail':str(exc)}
                freeze(rec,enc(result))
            source=result.get('source'); evidence=result.get('evidence',[])
            if source:
                src=GameSource.model_validate_json(enc(source)); raw=(root/src.snapshot_path).read_bytes()
                if sha(raw)!=src.content_sha256: raise ValueError('Snapshot hash mismatch')
                paragraphs=json.loads((folder/'paragraphs.json').read_text(encoding='utf-8'))
                for i,e in enumerate(evidence):
                    obj=GameEvidence.model_validate_json(enc(e))
                    if obj.source_id!=src.source_id or obj.app_id!=app or obj.evidence_text!=paragraphs[i]['text'] or obj.content_sha256!=sha(obj.evidence_text.encode()): raise ValueError('Evidence integrity failure')
                all_sources.append(source); all_evidence.extend(evidence)
            summary.append({'app_id':app,'url':url,'source_type':s['source_type'],'status':result['status'],'fragments':len(evidence),'words':sum(len(e['evidence_text'].split()) for e in evidence),'detail':result.get('detail','')})
    finally: session.close()
    # Dry runs never freeze final exports, so the same directory can be used for acquisition.
    if all((root/'pages'/sha(enc(s))[:20]/'result.json').exists() for s in seeds):
        freeze(root/'sources.jsonl',b''.join(enc(x).replace(b'\n',b' ') + b'\n' for x in all_sources))
        freeze(root/'evidence.jsonl',b''.join(enc(x).replace(b'\n',b' ') + b'\n' for x in all_evidence))
        freeze(root/'summary.csv',pd.DataFrame(summary).to_csv(index=False).encode('utf-8-sig'))
    return {'run_dir':root,'summary':pd.DataFrame(summary),'sources':all_sources,'evidence':all_evidence}
