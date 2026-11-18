import sys,re
sys.path.insert(0,'/home/user/historyofwales/src')
import person_long_modern_e as m
for k in sys.argv[1:]:
    d=m.LONG[k]
    for i,s in enumerate(d['en']):
        if s.startswith('||'): continue
        print(i, s)
    print('refs', d.get('refs'))
