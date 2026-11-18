import sys, glob, os, importlib
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
for pf in sorted(glob.glob("src/proper_*.py")):
    try: mod = importlib.import_module(os.path.basename(pf)[:-3])
    except Exception as e: print("ERR", pf, e); continue
    for k, s in mod.CITES.items():
        print(f"{k} | {s.get('t')} | {s.get('url')} | {s.get('note',('',''))[0][:300]}")
