import sys, os, re
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
args=sys.argv[1:]
if args and args[0]=="-g":
    pat=re.compile(args[1], re.I)
    ks=[k for k,s in cites.S.items() if not cites.is_wikipedia(s) and (pat.search(k) or pat.search(str(s.get("t"))) or pat.search(str(s.get("note","")[0])) or pat.search(str(s.get("url"))))]
else: ks=args
for k in ks:
    s=cites.S.get(k)
    if not s: print(k,"MISSING"); continue
    print(f"## {k} | {s.get('t')} | {s.get('url')}\n   {s.get('note',('',))[0]}")
