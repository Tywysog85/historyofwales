import re
from collections import Counter
t=open('/home/user/historyofwales/src/event_more_industrial_d.py').read().splitlines()
mine=["The Penrhyn lockout", "Keir Hardie for Merthyr", "The Welsh revolt", "The great revival", "The first million-pound cheque", "Wales beat the All Blacks", "Cardiff becomes a city", "National Library and Museum", "The first Grand Slam", "The first old-age pensions", "Tonypandy riots", "The Llanelli riots", "Senghenydd", "The peak of coal"]
cur=None; c=Counter(); tot=0
for l in t:
    m=re.match(r'ADD\["(.*?)"\]',l)
    if m: cur=m.group(1)
    if cur in mine:
        for mm in re.finditer(r'\[\[cite:([^\]]*)\]\]',l):
            if any(('wiki' in k) for k in mm.group(1).split(',')): c[cur]+=1; tot+=1
for k in mine: print(k, c[k])
print("total markers w/ wiki:", tot)
