import re,sys
sys.path.insert(0,"/home/user/historyofwales/src")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open("/home/user/historyofwales/src/event_more_kings.py",encoding="utf-8").read()
e=sys.argv[1]
i=t.index('ADD["%s"] = dict('%e); j=t.index("\n])",i); blk=t[i:j]
en,cy=blk.split("cy=[",1)
pe=re.findall(r'\n    "((?:[^"\\]|\\.)*)"',en); pc=re.findall(r'\n    "((?:[^"\\]|\\.)*)"',cy)
print(len(pe),len(pc))
for a,b in zip(pe,pc):
    if any(k in W for m in re.findall(r'cite:([^\]]*)',a) for k in m.split(',')):
        print("EN:",a);print("CY:",b);print()
