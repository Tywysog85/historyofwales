import os, sys, re, json, glob
ROOT='/home/user/historyofwales'; sys.path.insert(0, ROOT+'/src')
import cites
W=set(cites.WIKIPEDIA)
# definition file of each key
deff={}
for f in glob.glob(ROOT+'/src/*.py'):
    t=open(f,encoding='utf-8').read()
    for k in W:
        pass
pat=re.compile(r'''(?:CITES\[\s*|^\s*|\(\s*|,\s*)["']([a-z0-9][a-z0-9.-]*)["']\s*(?:\]\s*=|:\s*(?:dict\(|wp\(|src\(|dwb\(|_w\(|_year\(|_day\())''', re.M)
for f in glob.glob(ROOT+'/src/*.py'):
    t=open(f,encoding='utf-8').read()
    for m in pat.finditer(t):
        if m.group(1) in W: deff.setdefault(m.group(1), os.path.basename(f))
uses={}
for f in glob.glob(ROOT+'/src/*.py'):
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\[\[cite:([^\]]+)\]\]', t):
        for k in m.group(1).split(','):
            k=k.strip()
            if k in W: uses.setdefault(k,set()).add(os.path.basename(f))
print('located', len(deff), 'of', len(W))
missing=[k for k in W if k not in deff]
print('unlocated sample', missing[:20])
cross=[k for k in W if k in deff and uses.get(k, set())-{deff[k]}]
print('cross-file', len(cross), 'unused', sum(1 for k in W if k not in uses))
json.dump(dict(deff=deff, uses={k:sorted(v) for k,v in uses.items()}), open('/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/keyfiles.json','w'))
