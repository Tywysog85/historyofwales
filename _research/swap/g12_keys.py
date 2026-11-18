import sys,re,collections,subprocess,json
sys.path.insert(0,"/home/user/historyofwales/src"); sys.path.insert(0,"/home/user/historyofwales")
import os; os.chdir("/home/user/historyofwales")
import build, cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open("src/event_more_revival.py",encoding="utf-8").read()
# per entry
ents=[(m.start(),m.group(1)) for m in re.finditer(r'^ADD\["(.*?)"\]',t,re.M)]
for i,(p,name) in enumerate(ents):
    end=ents[i+1][0] if i+1<len(ents) else len(t)
    blk=t[p:end]
    c=collections.Counter()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",blk):
        for k in m.group(1).split(","):
            k=k.strip()
            if k in W: c[k]+=1
    print(name, dict(c))
