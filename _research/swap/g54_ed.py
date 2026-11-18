import sys, runpy
import os
F=os.environ.get('F','/home/user/historyofwales/src/person_long_modern_e.py')
E=runpy.run_path(sys.argv[1])['EDITS']
t=open(F,encoding='utf-8').read()
for old,new in E:
    n=t.count(old)
    if n!=1:
        print('COUNT',n,'for',old[:120]); sys.exit(1)
    t=t.replace(old,new)
open(F,'w',encoding='utf-8').write(t)
print('applied',len(E))
