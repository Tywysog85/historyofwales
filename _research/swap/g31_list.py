import sys, re, collections
sys.path.insert(0, "src"); sys.path.insert(0, ".")
sys.argv=sys.argv[:1]
import build, cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
for f in ["src/event_long_britons.py","src/event_long_dafydd.py","src/event_long_glyndwr.py"]:
    t=open(f).read()
    c=collections.Counter()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", t):
        for k in m.group(1).split(","):
            k=k.strip()
            if k in W: c[k]+=1
    print(f, sum(c.values()))
    for k,v in c.most_common(): print("   ",k,v, cites.S[k].get("url"))
