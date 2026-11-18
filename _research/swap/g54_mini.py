import sys,re
sys.path.insert(0,'src')
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open('src/person_long_modern_e.py',encoding='utf-8').read()
n=0
for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",t):
    for k in m.group(1).split(','):
        if k not in cites.S: print('UNKNOWN',k)
    if any(k in W for k in m.group(1).split(',')): n+=1
print('wiki markers',n)
import proper_g54
for k,s in proper_g54.CITES.items():
    assert k.startswith('g54-')
    for f in ('short','by','note'): assert isinstance(s[f],tuple) and len(s[f])==2, (k,f)
print('chips',len(proper_g54.CITES))
