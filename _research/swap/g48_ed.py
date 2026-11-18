"""usage: python3 g48_ed.py <patchfile.py>
patch file defines FILE (module name), PAGE (LONG id), and EDITS = [(i, new_en, new_cy), ...]
new_en/new_cy may be None to keep; or a ('keys', 'k1,k2') tuple to only change marker keys.
"""
import sys, re, importlib, runpy
sys.path.insert(0, "/home/user/historyofwales/src")
p = runpy.run_path(sys.argv[1])
FILE, PAGE, EDITS = p["FILE"], p["PAGE"], p["EDITS"]
mod = importlib.import_module(FILE)
e = mod.LONG[PAGE]
path = f"/home/user/historyofwales/src/{FILE}.py"
t = open(path, encoding="utf-8").read()
def lit(s):
    return s
for i, ne, nc in EDITS:
    for old, new in ((e["en"][i], ne), (e["cy"][i], nc)):
        if new is None: continue
        if isinstance(new, tuple) and new[0] == "keys":
            new = re.sub(r"\[\[cite:[^\]]*\]\]", f"[[cite:{new[1]}]]", old)
        n = t.count(old)
        assert n == 1, (i, n, old[:80])
        t = t.replace(old, new)
open(path, "w", encoding="utf-8").write(t)
print("ok", len(EDITS))
