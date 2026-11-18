import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
for k in sys.argv[1:]:
    s = cites.S.get(k)
    if not s: print(k, "MISSING"); continue
    print("##", k, "|", s.get("t"), "|", s.get("url"))
    print("   EN:", s.get("note", ("", ""))[0])
