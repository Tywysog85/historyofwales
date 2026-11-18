"""usage: python3 g62_rep.py patch.py ; patch defines FILE (src module name) and REPS=[(old,new),...]"""
import sys, runpy
p = runpy.run_path(sys.argv[1])
path = f"/home/user/historyofwales/src/{p['FILE']}.py"
t = open(path, encoding="utf-8").read()
for old, new in p["REPS"]:
    n = t.count(old)
    assert n == 1, (n, old[:100])
    t = t.replace(old, new)
open(path, "w", encoding="utf-8").write(t)
print("ok", len(p["REPS"]))
