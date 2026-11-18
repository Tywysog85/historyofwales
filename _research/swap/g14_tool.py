"""g14 helper. usage:
  python3 g14_tool.py show "<entry>" [cy]      -> paragraphs with numbered markers
  python3 g14_tool.py set "<entry>" P M key1,key2   -> set marker M of paragraph P in EN and CY (keys '' = delete marker)
  python3 g14_tool.py text "<entry>" P en|cy  -> print raw paragraph
  python3 g14_tool.py put "<entry>" P en|cy FILE -> replace paragraph text with contents of FILE (python string literal not needed; raw text)
"""
import ast, re, sys, json
F = "/home/user/historyofwales/src/event_more_modern.py"

def load():
    return open(F, encoding="utf-8").read().split("\n")

def locate(lines, name):
    head = 'ADD[' + json.dumps(name, ensure_ascii=False) + '] = dict(en=['
    i = [k for k, l in enumerate(lines) if l.startswith(head)]
    assert len(i) == 1, (name, i)
    i = i[0]
    en, cy, k, mode = [], [], i + 1, "en"
    while True:
        l = lines[k]
        if l.strip() == "], cy=[":
            mode = "cy"
        elif l.strip() == "])":
            break
        else:
            (en if mode == "en" else cy).append(k)
        k += 1
    return en, cy

def val(line):
    s = line.strip()
    assert s.endswith(","), line[:80]
    return ast.literal_eval(s[:-1])

def enc(v):
    return "    " + json.dumps(v, ensure_ascii=False) + ","

MK = re.compile(r"\[\[cite:([^\]]*)\]\]")
cmd, name = sys.argv[1], sys.argv[2]
lines = load()
en, cy = locate(lines, name)
assert len(en) == len(cy), (len(en), len(cy))
if cmd == "show":
    lang = sys.argv[3] if len(sys.argv) > 3 else "en"
    for p, ln in enumerate(en if lang == "en" else cy):
        v = val(lines[ln])
        if v.startswith("##"):
            print(f"[{p}] {v}"); continue
        n = [0]
        def rep(m):
            n[0] += 1
            return f" <<{n[0]-1}:{m.group(1)}>>"
        print(f"[{p}] " + MK.sub(rep, v))
elif cmd == "set":
    p, mi, keys = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    for ln in (en[p], cy[p]):
        v = val(lines[ln])
        ms = list(MK.finditer(v))
        m = ms[mi]
        new = f"[[cite:{keys}]]" if keys else ""
        v = v[:m.start()] + new + v[m.end():]
        lines[ln] = enc(v)
    open(F, "w", encoding="utf-8").write("\n".join(lines))
    print("ok")
elif cmd == "text":
    p, lang = int(sys.argv[3]), sys.argv[4]
    print(val(lines[(en if lang == "en" else cy)[p]]))
elif cmd == "put":
    p, lang, fn = int(sys.argv[3]), sys.argv[4], sys.argv[5]
    t = open(fn, encoding="utf-8").read().strip("\n")
    lines[(en if lang == "en" else cy)[p]] = enc(t)
    open(F, "w", encoding="utf-8").write("\n".join(lines))
    print("ok")

# patch mode: python3 g14_tool.py patch "<entry>" patchfile.py  (patchfile defines P = {para: (en, cy)})
if cmd == "patch":
    ns = {}
    exec(open(sys.argv[3], encoding="utf-8").read(), ns)
    for p, (e, c) in ns["P"].items():
        assert val(lines[en[p]]).startswith("##") == e.startswith("##") == c.startswith("##")
        ke = [m.group(1) for m in MK.finditer(e)]; kc = [m.group(1) for m in MK.finditer(c)]
        assert ke == kc, (p, ke, kc)
        lines[en[p]] = enc(e); lines[cy[p]] = enc(c)
    open(F, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", sorted(ns["P"]))
