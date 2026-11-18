"""usage: python3 g08_ins.py <before-marker-line> <chunkfile>  — inserts chunk text before the first line equal to marker (or appends if marker == END)"""
import sys
F = "/home/user/historyofwales/src/proper_g08.py"
s = open(F, encoding="utf-8").read()
chunk = open(sys.argv[2], encoding="utf-8").read()
if not chunk.endswith("\n"): chunk += "\n"
m = sys.argv[1]
if m == "END":
    s = s.rstrip("\n") + "\n" + chunk
else:
    i = s.index(m + "\n"); s = s[:i] + chunk + s[i:]
open(F, "w", encoding="utf-8").write(s); print("ok")
