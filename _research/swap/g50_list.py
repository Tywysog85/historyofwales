import sys, re, collections, importlib
sys.path.insert(0, "/home/user/historyofwales/src"); sys.argv=sys.argv[:1]
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
tot=0
for f in ["person_long_kings","person_long_medieval","person_long_medieval_b"]:
    mod=importlib.import_module(f)
    for pid,e in mod.LONG.items():
        c=collections.Counter(); n=0
        for s in e["en"]+e["cy"]:
            for m in re.findall(r"\[\[cite:([^\]]*)\]\]", s):
                ks=[k.strip() for k in m.split(",")]
                if any(k in W for k in ks): n+=1
                for k in ks:
                    if k in W: c[k]+=1
        tot+=n
        if n: print(f, pid, n, dict(c))
print("total", tot)
