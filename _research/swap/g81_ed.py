"""usage: python3 g81_ed.py patch.py ; patch defines E = list of
  ("R", file, old, new)               exact replace, old must occur once
  ("K", file, anchor, oldmarker, newmarker)  replace first oldmarker after unique anchor (newmarker '' deletes)
"""
import sys, runpy
p = runpy.run_path(sys.argv[1])
cache = {}
for e in p["E"]:
    f = "/home/user/historyofwales/src/" + e[1]
    t = cache.get(f) or open(f, encoding="utf-8").read()
    if e[0] == "R":
        n = t.count(e[2]); assert n == 1, (e[1], n, e[2][:90])
        t = t.replace(e[2], e[3])
    else:
        n = t.count(e[2]); assert n == 1, (e[1], "anchor", n, e[2][:90])
        i = t.index(e[2]); j = t.index(e[3], i)
        assert j - i < 6000, ("far", e[2][:60])
        t = t[:j] + e[4] + t[j+len(e[3]):]
    cache[f] = t
for f, t in cache.items():
    open(f, "w", encoding="utf-8").write(t)
print("ok", len(p["E"]))
