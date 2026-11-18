import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); sys.path.insert(0, "/home/user/historyofwales"); os.chdir("/home/user/historyofwales")
_a = sys.argv[1:]; sys.argv = sys.argv[:1]
import build, cites
w = 1400
for k in _a:
    if k.startswith("-w"): w = int(k[2:]); continue
    s = cites.S.get(k)
    if not s: print("## MISSING", k); continue
    n = s.get("note"); n = n[0] if isinstance(n, tuple) else n
    print("##", k, "|", s.get("t"), "|", s.get("url"), "\n  ", (n or "")[:w])
