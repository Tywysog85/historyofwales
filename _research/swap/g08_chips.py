import sys, re, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
pat = re.compile("|".join(sys.argv[1:]), re.I)
for k, s in cites.S.items():
    if cites.is_wikipedia(s): continue
    txt = " ".join(str(x) for x in [s.get("t"), s.get("short"), s.get("note"), s.get("url")])
    if pat.search(txt):
        n = s.get("note"); n = n[0] if isinstance(n, tuple) else n
        print(f"{k} | {s.get('t')} | {s.get('url')} | {str(n)[:300]}")
