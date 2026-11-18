"""Marker swaps by line: MK = [(en_line, cy_line, "old,keys", "new,keys"), ...] ; both lines must hold [[cite:old]] once."""
import sys
F = "/home/user/historyofwales/src/person_long_britons.py"
ns = {}; exec(open(sys.argv[1], encoding="utf-8").read(), ns)
L = open(F, encoding="utf-8").read().split("\n")
for a, b, old, new in ns["MK"]:
    for n in (a, b):
        o = "[[cite:" + old + "]]"
        if L[n-1].count(o) != 1: sys.exit(f"line {n}: {o} found {L[n-1].count(o)} times")
        L[n-1] = L[n-1].replace(o, "[[cite:" + new + "]]")
open(F, "w", encoding="utf-8").write("\n".join(L))
print("ok", len(ns["MK"]))
