import re,sys
sys.path.insert(0,"/home/user/historyofwales/src")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open("/home/user/historyofwales/src/event_more_kings.py",encoding="utf-8").read()
ENTRIES=["Early written Welsh", "Merfyn Frych", "The History of the Britons", "Rhodri ap Merfyn", "The Pillar of Eliseg", "The songs of Heledd", "Rhodri gains Powys", "Rhodri Mawr defeats the Vikings", "Rhodri gains Seisyllwg", "Rhodri Mawr falls", "Revenge for Rhodri", "Asser writes Alfred’s life", "The Vikings driven from Môn", "Hywel goes to Rome", "Armes Prydein", "Hywel rules most of Wales", "The laws of Hywel Dda", "Hywel Dda dies", "The Annals of Wales", "Morgan Hen"]
from collections import Counter
tot=0;allk=Counter()
for e in ENTRIES:
    i=t.index('ADD["%s"] = dict('%e); j=t.index("\n])",i)
    blk=t[i:j]
    c=Counter()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",blk):
        ks=[k.strip() for k in m.group(1).split(",")]
        if any(k in W for k in ks):
            c[e]+=1
            for k in ks:
                if k in W: allk[k]+=1
    tot+=c[e]; print(e,c[e])
print("total",tot)
for k,v in allk.most_common(): print(v,k)
