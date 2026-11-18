import sys, re
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
pats = sys.argv[1:]
for k, s in cites.S.items():
    if cites.is_wikipedia(s): continue
    txt = " ".join(str(v) for v in s.values())
    for p in pats:
        if re.search(p, txt, re.I):
            print(k, "|", s.get("t"), "|", s.get("url"))
            print("    ", (s.get("note") or ("",))[0][:400])
            break
