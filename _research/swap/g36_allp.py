import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
for k, s in sorted(cites.S.items()):
    if cites.is_wikipedia(s): continue
    print(k, "|", s.get("t"), "|", s.get("url"))
