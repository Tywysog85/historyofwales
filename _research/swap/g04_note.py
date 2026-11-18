import sys,os
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src")
import cites
for k in sys.argv[1:]:
    s=cites.S.get(k)
    if not s: print(k,"MISSING"); continue
    n=s.get("note"); n=n[0] if isinstance(n,tuple) else n
    print(f"## {k} | {s.get('t')} | {s.get('url')}\n{n}\n")
