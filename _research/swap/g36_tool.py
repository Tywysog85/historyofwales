"""g36 helper.
  g36_tool.py FILE show "<entry>" [cy]
  g36_tool.py FILE set "<entry>" P M key1,key2   (marker M of para P, EN and CY; '' deletes)
  g36_tool.py FILE patch "<entry>" patchfile.py  (P = {para: (en, cy)})
"""
import ast, re, sys, json
F = "/home/user/historyofwales/src/" + sys.argv[1]
def load(): return open(F, encoding="utf-8").read().split("\n")
def locate(lines, name):
    head = 'LONG[' + json.dumps(name, ensure_ascii=False) + '] = dict('
    i = [k for k, l in enumerate(lines) if l.startswith(head)]
    assert len(i) == 1, (name, i)
    k = i[0] + 1
    out = {}
    while not lines[k].startswith(")"):
        s = lines[k].strip()
        if s in ("en=[", "cy=["):
            lang = s[:2]; out[lang] = []; k += 1
            while lines[k].strip() != "],":
                out[lang].append(k); k += 1
        k += 1
    return out["en"], out["cy"]
def val(line):
    s = line.strip(); assert s.endswith(","), line[:80]
    return ast.literal_eval(s[:-1])
def enc(v): return "        " + json.dumps(v, ensure_ascii=False) + ","
MK = re.compile(r"\[\[cite:([^\]]*)\]\]")
cmd, name = sys.argv[2], sys.argv[3]
lines = load(); en, cy = locate(lines, name)
assert len(en) == len(cy), (len(en), len(cy))
if cmd == "show":
    lang = sys.argv[4] if len(sys.argv) > 4 else "en"
    for p, ln in enumerate(en if lang == "en" else cy):
        v = val(lines[ln])
        if v.startswith("##") or v.startswith("!!"): print(f"[{p}] {v}"); continue
        n = [0]
        def rep(m):
            n[0] += 1; return f" <<{n[0]-1}:{m.group(1)}>>"
        print(f"[{p}] " + MK.sub(rep, v))
elif cmd == "set":
    p, mi, keys = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    for ln in (en[p], cy[p]):
        v = val(lines[ln]); m = list(MK.finditer(v))[mi]
        v = v[:m.start()] + (f"[[cite:{keys}]]" if keys else "") + v[m.end():]
        lines[ln] = enc(v)
    open(F, "w", encoding="utf-8").write("\n".join(lines)); print("ok")
elif cmd == "patch":
    ns = {}; exec(open(sys.argv[4], encoding="utf-8").read(), ns)
    for p, (e, c) in ns["P"].items():
        ke = [m.group(1) for m in MK.finditer(e)]; kc = [m.group(1) for m in MK.finditer(c)]
        assert ke == kc, (p, ke, kc)
        lines[en[p]] = enc(e); lines[cy[p]] = enc(c)
    open(F, "w", encoding="utf-8").write("\n".join(lines)); print("patched", sorted(ns["P"]))
