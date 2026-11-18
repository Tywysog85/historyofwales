import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
for k in sys.argv[1:]:
    s = cites.S.get(k)
    if not s: print(k, "MISSING"); continue
    n = s.get("note"); n = n[0] if isinstance(n, tuple) else n
    print(f"{k} [{ 'WIKI' if cites.is_wikipedia(s) else 'ok'}] | {s.get('t')} | {s.get('url')}\n   {n}\n")
