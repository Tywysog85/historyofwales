import sys, os
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src"); sys.argv=sys.argv[:1]
import cites
out=open("/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/g62_allproper.txt","w")
for k,s in cites.S.items():
    if cites.is_wikipedia(s): continue
    note=s.get("note",("",""))
    n=note[0] if isinstance(note,tuple) else str(note)
    out.write(f"{k} | {s.get('short',('',))[0]} | {s.get('t','')} | {s.get('url','')} | {n}\n")
