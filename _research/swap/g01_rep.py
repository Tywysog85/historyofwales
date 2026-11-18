"""Exact replacements in src/person_long_britons.py for group g01.
usage: python3 g01_rep.py <json file of [[old, new], ...]>"""
import json, sys
F = "/home/user/historyofwales/src/person_long_britons.py"
ns = {}; exec(open(sys.argv[1], encoding="utf-8").read(), ns); pairs = ns["PAIRS"]
t = open(F, encoding="utf-8").read()
for old, new in pairs:
    n = t.count(old)
    if n != 1:
        sys.exit(f"FOUND {n} TIMES: {old[:120]}")
    t = t.replace(old, new)
open(F, "w", encoding="utf-8").write(t)
print("ok", len(pairs))
