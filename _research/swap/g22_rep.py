"""usage: python3 g22_rep.py <pairs.py>  ; pairs.py defines FILE and PAIRS=[(old,new),...]"""
import sys, runpy
d = runpy.run_path(sys.argv[1])
f = d.get("FILE", "/home/user/historyofwales/src/event_more_industrial_d.py")
t = open(f, encoding="utf-8").read()
for i, (o, n) in enumerate(d["PAIRS"]):
    c = t.count(o)
    if c != 1:
        sys.exit(f"pair {i}: found {c} times: {o[:120]!r}")
    t = t.replace(o, n)
open(f, "w", encoding="utf-8").write(t)
print("applied", len(d["PAIRS"]))
