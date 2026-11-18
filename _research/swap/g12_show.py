"""usage: g12_show.py "<entry>"  -> numbered en paragraphs (all), marks wiki keys"""
import sys,re,os
sys.path.insert(0,"/home/user/historyofwales/src"); sys.path.insert(0,"/home/user/historyofwales")
os.chdir("/home/user/historyofwales")
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import build, cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
import importlib
m=importlib.import_module("event_more_revival")
e=m.ADD[sys.argv[1]]
lang=sys.argv[2] if len(sys.argv)>2 else "en"
for i,p in enumerate(e[lang]):
    ks=set(k for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",p) for k in mm.group(1).split(","))
    flag="*" if ks&W else " "
    print(f"{flag}{i}: {p}")
