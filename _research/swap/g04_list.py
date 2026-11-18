import re,sys,json
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
ENT=["Gruffudd ap Cynan rebuilds Gwynedd", "Nest and the night at Cenarth Bychan", "Gruffudd ap Rhys comes home", "The Book of Llandaf", "Tintern Abbey", "Gwenllian and the Great Revolt", "Victory at Crug Mawr", "The History of the Kings of Britain", "Owain Gwynedd", "The Lord Rhys", "The ambush at Coed Eulo", "Strata Florida", "Henry II turned back", "The king who became prince", "Nest’s sons sail for Ireland", "Madog sails west", "Owain Gwynedd dies", "Justice of South Wales", "The first eisteddfod", "Gerald’s journey", "Llywelyn wins at Aberconwy", "The Lord Rhys dies"]
lines=open("src/event_more_medieval.py",encoding="utf-8").read().split("\n")
cur=None; tot=0; from collections import Counter; C=Counter(); per={}
for i,l in enumerate(lines,1):
    m=re.match(r'ADD\["(.*)"\]',l)
    if m: cur=m.group(1) if m.group(1) in ENT else None
    elif re.match(r'^\S',l) and not l.startswith(']') and not l.startswith('])') : 
        if not l.startswith('], cy'): cur=None if not l.startswith(']') else cur
    if cur:
        for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",l):
            ks=[k.strip() for k in mm.group(1).split(",")]
            w=[k for k in ks if k in W]
            if w:
                tot+=1; C.update(w); per.setdefault(cur,0); per[cur]+=1
print(tot); print(per); print(C)
