"""usage: python3 g08_apply.py changes.json
changes.json: {"entry": "town-x", "set": {"<idx>": "k1,k2" | "" }, "text": {"<idx>": ["new en line content", "new cy line content"]}}
idx = 0-based paragraph index in en list (same in cy). "set" replaces the marker keys (empty => delete marker).
"text" replaces the whole paragraph string (must include the marker itself).
"""
import sys, json, re
F = "/home/user/historyofwales/src/town_rich_south.py"
ch = json.load(open(sys.argv[1], encoding="utf-8"))
lines = open(F, encoding="utf-8").read().split("\n")
st = next(i for i, l in enumerate(lines) if l.startswith('LONG["%s"]' % ch["entry"]))
mid = next(i for i in range(st, len(lines)) if lines[i].startswith("], cy=["))
end = next(i for i in range(mid, len(lines)) if lines[i].startswith("])"))
en = list(range(st + 1, mid)); cy = list(range(mid + 1, end))
assert len(en) == len(cy), (len(en), len(cy))
for idx, keys in ch.get("set", {}).items():
    for li in (en[int(idx)], cy[int(idx)]):
        l = lines[li]
        assert l.count("[[cite:") == 1, (idx, l)
        new = "[[cite:%s]]" % keys if keys else ""
        lines[li] = re.sub(r"\[\[cite:[^\]]*\]\]", lambda m: new, l)
for idx, (e, c) in ch.get("text", {}).items():
    for li, s in ((en[int(idx)], e), (cy[int(idx)], c)):
        assert lines[li].startswith('    "') and lines[li].endswith('",'), lines[li]
        lines[li] = '    ' + json.dumps(s, ensure_ascii=False) + ','
open(F, "w", encoding="utf-8").write("\n".join(lines))
print("ok", ch["entry"])
