
import json, re, os, hashlib
from pathlib import Path
def jsonc(path):
    s=Path(path).read_text(encoding="utf-8-sig")
    # Match strings before comments so URLs and quoted comment markers survive.
    s=re.sub(r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*[\s\S]*?\*/',lambda m:m.group(0) if m.group(0).startswith('"') else ' ',s)
    s=re.sub(r'"(?:\\.|[^"\\])*"|,(?=\s*[}\]])',lambda m:m.group(0) if m.group(0).startswith('"') else '',s)
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError("Duplicate JSON key: "+k)
            d[k]=v
        return d
    return json.loads(s,object_pairs_hook=unique)
def write_new(path, data):
    if path:
        p=Path(path)
        # Exclusive creation; no silent overwrites.
        with p.open('x',encoding='utf-8',newline='\n') as f:
            if isinstance(data,str): f.write(data)
            else: json.dump(data,f,ensure_ascii=False,indent=2); f.write('\n')
        return str(p)
    return None
def digest(path,algorithm='sha256'):
    h=hashlib.new(algorithm)
    with Path(path).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def replace_prefix(value,old,new):
    if not isinstance(value,str) or not old: return value
    # Compare Windows paths case-insensitively and only at directory boundaries.
    windows=bool(re.match(r'^[A-Za-z]:|^\\\\',old))
    a=value.replace('\\','/') if windows else value
    b=old.replace('\\','/').rstrip('/') if windows else old.rstrip('/')
    if not b: raise ValueError('Old prefix must not be a filesystem root')
    aa,bb=(a.casefold(),b.casefold()) if windows else (a,b)
    if aa==bb or aa.startswith(bb+'/'):
        suffix=a[len(b):].lstrip('/')
        sep='\\' if '\\' in new else '/'
        return new.rstrip('/\\')+(sep+suffix.replace('/',sep) if suffix else '')
    return value

from collections import Counter
def diag(path,root):
    rows=jsonc(path)
    if not isinstance(rows,list):raise ValueError('Expected Ruff JSON array')
    out=Counter()
    for x in rows:
        file=str(x.get('filename','')).replace('\\','/')
        if root:
            file=replace_prefix(file,root.replace('\\','/'),'.')
        out[(file,str(x.get('code','')),str(x.get('message','')))]+=1
    return out
def run(baseline,current,base_root=None,current_root=None):
    a=diag(baseline,base_root);b=diag(current,current_root)
    def items(c):return [{'file':k[0],'rule':k[1],'message':k[2],'count':v} for k,v in sorted(c.items())]
    new=b-a; fixed=a-b
    return {'ok':not new,'new':items(new),'resolved':items(fixed),'unchanged_count':sum((a&b).values())}
