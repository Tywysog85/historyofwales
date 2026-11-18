"""usage: python3 g35_ed.py patchfile.py  -- patchfile defines F (path) and R = [(old, new), ...]"""
import sys
ns = {}
exec(open(sys.argv[1], encoding="utf-8").read(), ns)
F = ns["F"]; R = ns["R"]
t = open(F, encoding="utf-8").read()
for old, new in R:
    n = t.count(old)
    assert n == 1, (n, old[:120])
    t = t.replace(old, new)
open(F, "w", encoding="utf-8").write(t)
print("ok", len(R))
