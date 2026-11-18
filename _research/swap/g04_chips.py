import sys,os,re
os.chdir("/home/user/historyofwales"); sys.path.insert(0,"src")
import cites
pat=re.compile(sys.argv[1],re.I)
for k,s in cites.S.items():
    if cites.is_wikipedia(s): continue
    t=" | ".join(str(s.get(f)) for f in ("t","url","short","by"))
    if pat.search(t) or (len(sys.argv)>2 and pat.search(str(s.get("note")))):
        print(k,"::",s.get("t"),"::",s.get("url"))
        if len(sys.argv)>2: print("   NOTE:",s.get("note")[0][:400] if isinstance(s.get("note"),tuple) else s.get("note"))
