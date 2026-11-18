"""usage: python3 g41_ed.py pairs.py  (pairs.py defines PAIRS = [(old, new), ...]; FILE optional)"""
import sys, runpy
d = runpy.run_path(sys.argv[1])
F = d.get("FILE", "/home/user/historyofwales/src/event_more_industrial_b.py")
t = open(F, encoding="utf-8").read()
for old, new in d["PAIRS"]:
    n = t.count(old)
    assert n == 1, (n, old[:120])
    t = t.replace(old, new)
open(F, "w", encoding="utf-8").write(t)
print("ok", len(d["PAIRS"]))
