import sys
sys.path.insert(0,'/home/user/historyofwales/src')
import importlib, person_long_modern_e as m
k=sys.argv[1]; idx=[int(x) for x in sys.argv[2:]] if len(sys.argv)>2 else None
d=m.LONG[k]
for i,s in enumerate(d['cy']):
    if s.startswith('||'): continue
    if idx is None or i in idx: print(i, s)
