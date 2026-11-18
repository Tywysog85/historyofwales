import sys, os
os.chdir("/home/user/historyofwales"); sys.path.insert(0, "src")
import cites
out = open(sys.argv[1], "w")
for k, s in cites.S.items():
    if cites.is_wikipedia(s): continue
    n = s.get("note"); n = n[0] if isinstance(n, tuple) else n
    out.write(f"{k} | {s.get('t')} | {s.get('url')} | {n}\n")
