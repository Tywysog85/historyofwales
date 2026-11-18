import sys, re
sys.path.insert(0, "/home/user/historyofwales/src")
import importlib, os
os.chdir("/home/user/historyofwales")
m = importlib.import_module("event_more_industrial_b")
for name in sys.argv[1:]:
    d = m.ADD[name]
    print("#####", name)
    for i, p in enumerate(d["en"]):
        if p.startswith("##"): continue
        for j, s in enumerate(re.split(r"(?<=\]\])\s*", p)):
            if s.strip(): print(f"[{i}.{j}] {s}")
