import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
for k, s in cites.S.items():
    if cites.is_wikipedia(s): continue
    n = s.get('note') or ('','')
    if isinstance(n, tuple): n = n[0]
    print(f"{k} | {s.get('t')} | {s.get('url')} | {str(n)[:600]}")
