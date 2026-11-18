"""g46_set.py FILE ENTRY PLAN.py  -- PLAN.py defines P = {idx: (en_text, cy_text)} (either may be None to keep)
and optionally ROWS = [(old_line_text, new_line_text)] exact replacements of whole string literals inside the entry.
Replaces whole paragraph string literals (single-line) by index, re-reading the file fresh."""
import sys, os, json, runpy
sys.path.insert(0, "/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
import importlib.util
spec = importlib.util.spec_from_file_location("g46_tool_mod", "/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/g46_tool.py")
path, entry, planf = sys.argv[1], sys.argv[2], sys.argv[3]
plan = runpy.run_path(planf)
os.chdir("/home/user/historyofwales")
import ast
def locate(path, entry):
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript):
            t = node.targets[0]
            if getattr(t.value, "id", None) == "LONG" and isinstance(t.slice, ast.Constant) and t.slice.value == entry:
                out = {}
                for kw in node.value.keywords:
                    if kw.arg in ("en", "cy"):
                        out[kw.arg] = [(e.lineno, e.end_lineno, e.value, e.col_offset, e.end_col_offset) for e in kw.value.elts]
                return out
    raise SystemExit("entry not found " + entry)
loc = locate(path, entry)
lines = open(path, encoding="utf-8").read().split("\n")
for idx, pair in plan["P"].items():
    for lang, new in zip(("en", "cy"), pair):
        if new is None: continue
        a, b, old, c0, c1 = loc[lang][int(idx)]
        assert a == b, (idx, lang, "multiline")
        line = lines[a-1].encode("utf-8")
        lit = json.dumps(new, ensure_ascii=False).encode("utf-8")
        lines[a-1] = (line[:c0] + lit + line[c1:]).decode("utf-8")
for old, new in plan.get("ROWS", []):
    hits = [i for i, l in enumerate(lines) if json.dumps(old, ensure_ascii=False) in l]
    # restrict to the entry's line range
    lo = min(x[0] for x in loc["en"]); hi = max(x[1] for x in loc["cy"])
    hits = [i for i in hits if lo - 1 <= i <= hi - 1]
    assert len(hits) == 1, (old, hits)
    i = hits[0]
    lines[i] = lines[i].replace(json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False))
src = "\n".join(lines)
ast.parse(src)
open(path, "w", encoding="utf-8").write(src)
print("set", entry, len(plan["P"]), "paragraphs")
