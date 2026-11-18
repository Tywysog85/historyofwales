import sys,os
sys.path.insert(0,"/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
for k in sys.argv[1:]:
    s=cites.S.get(k); print("##",k); 
    if not s: print("  MISSING"); continue
    for f in ("short","t","by","url","url_cy","lang"): print("  ",f,"=",s.get(f))
    n=s.get("note"); print("   note.en =",n[0] if isinstance(n,tuple) else n)
