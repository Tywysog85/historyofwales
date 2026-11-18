import sys, re
sys.path.insert(0, "src"); sys.argv0=sys.argv; sys.argv=sys.argv[:1]
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
import importlib
mod = importlib.import_module(sys.argv0[1])
for pid in sys.argv0[2:]:
    e = mod.LONG[pid]
    print("=====", pid)
    for i,(a,b) in enumerate(zip(e["en"], e["cy"])):
        m = re.findall(r"\[\[cite:([^\]]*)\]\]", a)
        ks = [k for x in m for k in x.split(",")]
        if any(k in W for k in ks) or "-cy" in sys.argv0[0:0]:
            print(f"[{i}] {a}")
