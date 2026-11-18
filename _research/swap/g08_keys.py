import sys, re, json, os
sys.path.insert(0, "/home/user/historyofwales/src")
os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
t = open("src/town_rich_south.py", encoding="utf-8").read().splitlines()
start = next(i for i,l in enumerate(t) if l.startswith('LONG["town-swansea"]'))
end = next(i for i,l in enumerate(t) if l.startswith('LONG["town-ferndale"]'))
cur=None; per={}
for i in range(0, end):
    l=t[i]
    m=re.match(r'LONG\["([^"]+)"\]', l)
    if m: cur=m.group(1)
    if cur is None: continue
    for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]", l):
        for k in mm.group(1).split(","):
            k=k.strip()
            if k in W: per.setdefault(cur,{}).setdefault(k,0); per[cur][k]+=1
tot=0
for e,d in per.items():
    n=sum(d.values()); tot+=n
    print(e, n, d)
print("total", tot)
