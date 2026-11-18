import re,sys
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
txt=open("src/event_more_medieval.py",encoding="utf-8").read()
want=sys.argv[1] if len(sys.argv)>1 else None
lines=txt.split("\n")
for i,l in enumerate(lines,1):
    for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",l):
        ks=[k.strip() for k in mm.group(1).split(",")]
        if any(k in W for k in ks):
            if want and want not in mm.group(1): continue
            st=max(l.rfind(". ",0,mm.start()-1),l.rfind("]] ",0,mm.start()-1),l.rfind('"',0,mm.start()-1))
            print(i, l[st+1:mm.end()].strip()[:600]); print()
