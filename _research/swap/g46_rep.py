"""usage: g46_rep.py FILE PAIRS.py  -- PAIRS.py defines R = [(old, new[, count]), ...]; old must occur exactly count (default 1) times."""
import sys
path, pf = sys.argv[1], sys.argv[2]
ns = {}; exec(open(pf, encoding="utf-8").read(), ns)
t = open(path, encoding="utf-8").read()
for item in ns["R"]:
    old, new = item[0], item[1]; c = item[2] if len(item) > 2 else 1
    n = t.count(old)
    assert n == c, (n, old[:120])
    t = t.replace(old, new)
open(path, "w", encoding="utf-8").write(t)
print("replaced", len(ns["R"]))
