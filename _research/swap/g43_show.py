import sys, re
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
f, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lang = sys.argv[4] if len(sys.argv)>4 else "en"
lines = open(f, encoding="utf-8").read().splitlines()
mode = None
for ln in range(lo, hi+1):
    l = lines[ln-1]
    if "dict(en=[" in l or l.strip().startswith("en=["): mode="en"
    if "cy=[" in l: mode="cy"
    if mode==lang and any(k in l for k in W if "[[cite:" in l and re.search(r"[:,]"+re.escape(k)+r"[\],]", l)):
        print(ln, l.strip()[:3000]); print()
