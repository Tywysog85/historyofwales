"""usage: python3 g04_apply.py edits.py  (edits.py defines E = [(old, new), ...]) -> applies to src/event_more_medieval.py"""
import sys, runpy
F = "/home/user/historyofwales/src/event_more_medieval.py"
E = runpy.run_path(sys.argv[1])["E"]
t = open(F, encoding="utf-8").read()
for i, (o, n) in enumerate(E):
    c = t.count(o)
    if c != 1:
        print(f"EDIT {i} matches {c} times: {o[:120]!r}"); sys.exit(1)
    t = t.replace(o, n)
open(F, "w", encoding="utf-8").write(t)
print(f"applied {len(E)} edits")
