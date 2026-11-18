"""usage: python3 g08_find.py word1 [word2 ...]  -> non-Wikipedia chips whose EN note contains all words (case-insens.)"""
import sys
sys.path.insert(0,'/home/user/historyofwales/src')
import cites
ws=[w.lower() for w in sys.argv[1:]]
for k,v in cites.S.items():
    try:
        if cites.is_wikipedia(v): continue
    except Exception: pass
    n=v.get('note'); n=n[0] if isinstance(n,(tuple,list)) else str(n)
    t=(str(v.get('t',''))+' '+n).lower()
    if all(w in t for w in ws): print(k,'|',v.get('t'),'|',n[:400]); print()
