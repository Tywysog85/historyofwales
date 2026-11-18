import re, runpy, glob, os, sys
S=os.path.dirname(os.path.abspath(__file__))
src=open('/home/user/historyofwales/src/event_more_industrial_d.py').read()
heads=[(m.start(),m.group(1)) for m in re.finditer(r'ADD\["([^"]+)"\]',src)]
def entry(pos):
    e=None
    for p,n in heads:
        if p<=pos:e=n
    return e
order="tony1 llan coal1 pen1 rev1 rev2 pens1 ab1 tony2 pen2 hardie edu edu2 rev docks ab ab2 city cam nlw gs pen seng coal".split()
mk=re.compile(r'\[\[cite:[^\]]*\]\]')
def norm(s): return re.sub(r'\s+',' ',mk.sub('',s)).strip()
EN=re.compile(r'\b(the|and|of|was|were|in|to|his|with)\b')
CY=re.compile(r'\b(yn|y|a’r|ac|o|i’r|ei|oedd|gan)\b')
seen=set(); out={}
for o in order:
    d=runpy.run_path(f'{S}/g22_p_{o}.py')
    if 'proper' in d.get('FILE',''): continue
    for old,new in d['PAIRS']:
        if not old.strip(): continue
        nn=norm(new)
        # entry: locate new text
        key=new[:60]; pos=src.find(key) if key.strip() else -1
        ent=entry(pos) if pos>=0 else '?'
        for s in re.split(r'(?<=[.!?”])(?:\[\[cite:[^\]]*\]\])*\s+(?=[A-Z“‘"(])', old):
            sn=norm(s)
            if len(sn)<25 or sn in nn or sn in seen: continue
            if len(EN.findall(sn))<=len(CY.findall(sn)): continue
            seen.add(sn)
            out.setdefault(ent,[]).append(sn)
for e,l in out.items():
    print('##',e)
    for s in l: print('-',s)
