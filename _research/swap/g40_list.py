import sys, re, collections
sys.path.insert(0, "/home/user/historyofwales/src"); sys.path.insert(0, "/home/user/historyofwales")
import os; os.chdir("/home/user/historyofwales")
sys.argv=sys.argv[:1]
import build, cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
c = collections.Counter()
for f in ["src/event_more_ancient.py","src/event_more_britons.py"]:
    t=open(f,encoding="utf-8").read()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", t):
        for k in m.group(1).split(","):
            k=k.strip()
            if k in W: c[(f[4:],k)]+=1
for k,v in sorted(c.items()): print(v,k)
print(sum(c.values()))
