import sys, os, re, importlib
sys.path.insert(0, "/home/user/historyofwales/src"); sys.path.insert(0, "/home/user/historyofwales")
os.chdir("/home/user/historyofwales")
mod, ent = sys.argv[1], sys.argv[2]
cyto = len(sys.argv) > 3
sys.argv=sys.argv[:1]
m = importlib.import_module(mod)
d = m.ADD[ent]
for lang in (["en","cy"] if cyto else ["en"]):
    for i,p in enumerate(d[lang]):
        print(f"[{lang}{i}] {p}\n")
