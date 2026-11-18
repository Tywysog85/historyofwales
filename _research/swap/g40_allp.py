import sys, os
sys.path.insert(0, "/home/user/historyofwales/src"); sys.path.insert(0, "/home/user/historyofwales")
os.chdir("/home/user/historyofwales"); sys.argv=sys.argv[:1]
import build, cites
out=open(sys.argv[0].replace("g40_allp.py","g40_allproper.txt"),"w")
for k,s in cites.S.items():
    if cites.is_wikipedia(s): continue
    out.write(f"{k} | {s.get('short',('',))[0]} | {s.get('t','')} | {s.get('url','')} | {s.get('note',('',))[0]}\n")
