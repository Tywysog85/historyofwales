import sys,glob,os,importlib
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src")
import cites
out=[]
for k,s in sorted(cites.S.items()):
    if cites.is_wikipedia(s): continue
    n=s.get("note",("",""))
    n=n[0] if isinstance(n,tuple) else str(n)
    out.append(f"{k} | {s.get('t','')} | {s.get('url','')} | {n}")
open(sys.argv[1],"w").write("\n".join(out))
print(len(out))
