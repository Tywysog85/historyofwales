"""usage: python3 g52_ed.py edits.py  -- edits.py defines E = [(old, new), ...] applied to src/person_long_modern_c.py"""
import sys
F = "/home/user/historyofwales/src/person_long_modern_c.py"
ns = {}
exec(open(sys.argv[1], encoding="utf-8").read(), ns)
t = open(F, encoding="utf-8").read()
for i, (a, b) in enumerate(ns["E"]):
    n = t.count(a)
    if n != 1:
        sys.exit(f"edit {i}: found {n} times: {a[:120]!r}")
    t = t.replace(a, b)
open(F, "w", encoding="utf-8").write(t)
print("applied", len(ns["E"]))
