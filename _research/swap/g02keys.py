import re,sys,collections
sys.path.insert(0,"/home/user/historyofwales/src")
import cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
L=open("/home/user/historyofwales/src/town_rich_mid.py").read().splitlines()
mine=["town-machynlleth", "town-brecon", "town-welshpool", "town-newtown", "town-llandrindod-wells", "town-builth-wells", "town-llanidloes", "town-montgomery", "town-hay-on-wye", "town-crickhowell", "town-llanwrtyd-wells", "town-llanrhaeadr-ym-mochnant", "town-knighton", "town-presteigne", "town-rhayader", "town-llanfyllin", "town-llanfair-caereinion", "town-talgarth", "town-ystradgynlais", "town-aberystwyth", "town-cardigan", "town-lampeter", "town-aberaeron", "town-new-quay", "town-tregaron", "town-llandysul", "town-llanbadarn-fawr", "town-st-davids"]
cur=None; tot=0
per=collections.OrderedDict()
for i,l in enumerate(L):
    m=re.match(r'LONG\["([^"]+)"\]',l)
    if m: cur=m.group(1) if m.group(1) in mine else None
    if l.startswith("])"): 
        if cur: pass
    if cur:
        for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",l):
            ks=[k.strip() for k in mm.group(1).split(",")]
            w=[k for k in ks if k in W]
            if w:
                tot+=1
                per.setdefault(cur,collections.Counter()).update(w)
    if l.startswith("])"): cur=None
print(tot)
for p,c in per.items(): print(p,sum(c.values()),dict(c))
