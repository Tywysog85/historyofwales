import sys, re, json, collections
sys.path.insert(0, "src")
sys.argv=sys.argv[:1]
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
c=collections.Counter()
for f in ["src/person_long_industrial_c.py","src/person_long_industrial_d.py"]:
    t=open(f).read()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", t):
        for k in m.group(1).split(","):
            k=k.strip()
            if k in W: c[k]+=1
for k,v in sorted(c.items()): print(v,k)
