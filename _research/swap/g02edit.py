"""g02 helper: edit one LONG entry in src/town_rich_mid.py.
usage: python3 g02edit.py show <entry>            -> numbered en/cy items
       python3 g02edit.py apply <spec.json>       -> spec = {"entry":..., "ops":[{"i":n,"keys":"k1,k2"} | {"i":n,"en_old":..,"en_new":..,"cy_old":..,"cy_new":..} | {"i":n,"drop":true}]}
keys "" removes the marker. Text replacements apply before key changes. Ops on index i affect en[i] and cy[i]."""
import sys, json, re
F = "/home/user/historyofwales/src/town_rich_mid.py"
def block(lines, entry):
    st = next(i for i, l in enumerate(lines) if l.startswith('LONG["%s"]' % entry))
    mid = next(i for i in range(st, len(lines)) if lines[i].startswith("], cy=["))
    end = next(i for i in range(mid, len(lines)) if lines[i].startswith("])"))
    return list(range(st + 1, mid)), list(range(mid + 1, end))
lines = open(F, encoding="utf-8").read().split("\n")
if sys.argv[1] == "show":
    en, cy = block(lines, sys.argv[2])
    for n, (a, b) in enumerate(zip(en, cy)):
        print(n, "EN", lines[a].strip()); print(n, "CY", lines[b].strip())
    sys.exit()
spec = json.load(open(sys.argv[2]))
en, cy = block(lines, spec["entry"])
assert len(en) == len(cy), (len(en), len(cy))
drops = []
for op in spec["ops"]:
    i = op["i"]
    for lang, idx in (("en", en[i]), ("cy", cy[i])):
        l = lines[idx]
        if op.get("drop"):
            drops.append(idx); continue
        if lang + "_old" in op:
            assert l.count(op[lang + "_old"]) == 1, (i, lang, op[lang + "_old"], l)
            l = l.replace(op[lang + "_old"], op[lang + "_new"])
        if "keys" in op:
            ms = re.findall(r"\[\[cite:[^\]]*\]\]", l)
            assert len(ms) == 1, (i, lang, l)
            l = l.replace(ms[0], ("[[cite:%s]]" % op["keys"]) if op["keys"] else "")
        lines[idx] = l
for idx in sorted(drops, reverse=True):
    del lines[idx]
open(F, "w", encoding="utf-8").write("\n".join(lines))
print("ok", spec["entry"], len(spec["ops"]), "ops")
