import sys,re
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
pat=re.compile(sys.argv[1],re.I)
for k,s in cites.S.items():
    if cites.is_wikipedia(s): continue
    txt=" ".join(str(s.get(f,"")) for f in ("short","t","by","note","url"))
    if pat.search(txt):
        n=s.get("note",("",""))
        print(k,"|",s.get("t"),"|",s.get("url"),"|",(n[0] if isinstance(n,tuple) else n)[:300])
