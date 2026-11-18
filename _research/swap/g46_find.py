import sys, os, re
sys.path.insert(0,"/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
pat = re.compile(sys.argv[1], re.I)
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
for k, s in cites.S.items():
    if k in W: continue
    txt = " ".join(str(x) for x in [s.get("t"), s.get("note",("",))[0], s.get("by",("",))[0], s.get("url")])
    if pat.search(txt):
        print("==", k, "|", s.get("t"), "|", s.get("by",("",))[0][:90], "|", s.get("url"))
        if len(sys.argv) > 2: print("    ", s.get("note",("",))[0][:int(sys.argv[2])])
