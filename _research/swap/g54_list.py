import re,sys,collections
sys.path.insert(0,'/home/user/historyofwales/src')
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open('/home/user/historyofwales/src/person_long_modern_e.py',encoding='utf-8').read()
cur=None;cnt=collections.OrderedDict()
for ln,line in enumerate(t.splitlines(),1):
    m=re.match(r'LONG\["([^"]+)"\]',line)
    if m: cur=m.group(1); cnt[cur]=[ln,0,collections.Counter()]
    for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",line):
        ks=[k.strip() for k in mm.group(1).split(",")]
        w=[k for k in ks if k in W]
        if w and cur:
            cnt[cur][1]+=1
            for k in w: cnt[cur][2][k]+=1
tot=0
for k,v in cnt.items():
    tot+=v[1]; print(k,v[0],v[1],dict(v[2]))
print(tot)
