import sys,re,collections
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
c=collections.Counter()
for f in ["src/person_long_industrial.py","src/person_long_industrial_b.py"]:
    t=open(f).read()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",t):
        for k in m.group(1).split(","):
            k=k.strip()
            if k in W: c[k]+=1
for k,n in sorted(c.items()): print(n,k)
