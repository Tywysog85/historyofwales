"""usage: python3 g81_lined.py patch.py ; patch defines F (file under src) and L = list of (prefix, newline_text)
replaces the whole line whose stripped text starts with prefix (must be unique); keeps indentation and trailing comma/bracket from the given text"""
import sys, runpy
p = runpy.run_path(sys.argv[1])
f = "/home/user/historyofwales/src/" + p["F"]
lines = open(f, encoding="utf-8").read().split("\n")
for pre, new in p["L"]:
    start = p.get("START", 0)
    idx = [i for i, l in enumerate(lines) if i >= start and l.lstrip().lstrip("\"").startswith(pre)]
    assert len(idx) == 1, (pre[:60], len(idx))
    i = idx[0]; old = lines[i]
    ind = old[:len(old) - len(old.lstrip())]
    # keep the line's tail after the closing quote of the string
    s = old.lstrip(); assert s.startswith('"')
    j = s.rindex('"'); tail = s[j+1:]
    lines[i] = ind + '"' + new + '"' + tail
open(f, "w", encoding="utf-8").write("\n".join(lines))
print("ok", len(p["L"]))
