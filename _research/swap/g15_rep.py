"""usage: python3 g15_rep.py patch.py  (patch.py defines R = [(old, new), ...]) ; exact unique replacements in event_more_modern.py"""
import sys
F = "/home/user/historyofwales/src/event_more_modern.py"
ns = {}
exec(open(sys.argv[1], encoding="utf-8").read(), ns)
t = open(F, encoding="utf-8").read()
for item in ns["R"]:
    old, new = item[0], item[1]
    want = item[2] if len(item) > 2 else 1
    n = t.count(old)
    assert n == want, (n, old[:120])
    t = t.replace(old, new)
open(F, "w", encoding="utf-8").write(t)
print("ok", len(ns["R"]))
