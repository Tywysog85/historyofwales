import sys,re
sys.path.insert(0,"src")
import cites
files=sys.argv[1:]
for f in files:
    t=open(f,encoding="utf-8").read()
    ks=set()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",t):
        ks|=set(k.strip() for k in m.group(1).split(","))
    print("==",f)
    for k in sorted(ks):
        s=cites.S.get(k)
        w=cites.is_wikipedia(s) if s else None
        print(("WIKI " if w else "ok   ")+k, "|", s.get("t") if s else "MISSING", "|", (s.get("url") or "")[:90] if s else "")
