import sys, os, re, importlib
sys.path.insert(0, "/home/user/historyofwales/src"); sys.path.insert(0, "/home/user/historyofwales")
os.chdir("/home/user/historyofwales")
mod = sys.argv[1]; sys.argv=sys.argv[:1]
m = importlib.import_module(mod)
for ent,d in m.ADD.items():
    print("#####", ent)
    for i,p in enumerate(d["en"]):
        if "[[cite" in p or p.startswith("##"): print(f"[{i}] {p}")
    print()
