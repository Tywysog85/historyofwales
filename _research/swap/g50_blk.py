"""usage: g50_blk.py patch.py  -- like g50_ed but replaces lines (incl. headings) by index within the LONG block only."""
import sys, importlib, runpy, json
sys.path.insert(0, "/home/user/historyofwales/src")
p = runpy.run_path(sys.argv[1]); FILE, PAGE, EDITS = p["FILE"], p["PAGE"], p["EDITS"]
mod = importlib.import_module(FILE); e = mod.LONG[PAGE]
path = f"/home/user/historyofwales/src/{FILE}.py"
t = open(path, encoding="utf-8").read()
start = t.index(f'LONG["{PAGE}"] = dict(')
end = t.find('\nLONG["', start + 10); end = len(t) if end < 0 else end
blk = t[start:end]
reps = []
for i, ne, nc in EDITS:
    for old, new in ((e["en"][i], ne), (e["cy"][i], nc)):
        if new is None: continue
        if isinstance(new, tuple) and new[0] == "keys":
            import re as _re
            new = _re.sub(r"\[\[cite:[^\]]*\]\]", f"[[cite:{new[1]}]]", old)
        o = json.dumps(old, ensure_ascii=False); 
        # find the literal as written: try both quote styles
        cands = ['"' + old.replace('\\', '\\\\').replace('"', '\\"') + '"', "'" + old.replace('\\', '\\\\').replace("'", "\\'") + "'"]
        c = [x for x in cands if blk.count(x) == 1]
        assert c, (i, old[:60], [blk.count(x) for x in cands])
        pos = blk.index(c[0]); reps.append((pos, len(c[0]), json.dumps(new, ensure_ascii=False)))
for pos, ln, new in sorted(reps, reverse=True):
    blk = blk[:pos] + new + blk[pos+ln:]
t = t[:start] + blk + t[end:]
open(path, "w", encoding="utf-8").write(t); print("ok", len(EDITS))
