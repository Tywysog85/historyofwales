"""g46 tool. show FILE ENTRY  |  apply FILE PLAN.json"""
import ast, sys, re, json, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
def wikikeys():
    import cites
    return set(k for k, s in cites.S.items() if cites.is_wikipedia(s)), cites.S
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
                        out[kw.arg] = [(e.lineno, e.end_lineno, e.value) for e in kw.value.elts]
                return out
    raise SystemExit("entry not found " + entry)
M = re.compile(r"\[\[cite:([^\]]*)\]\]")
if sys.argv[1] == "show":
    W, S = wikikeys()
    loc = locate(sys.argv[2], sys.argv[3])
    allk = set()
    for i, (a, b, t) in enumerate(loc["en"]):
        ms = M.findall(t)
        for m in ms: allk.update(m.split(","))
        flag = any(k in W for m in ms for k in m.split(","))
        cyms = M.findall(loc["cy"][i][2]) if i < len(loc["cy"]) else None
        mark = "W" if flag else " "
        print(f"[{i}]{mark} {t}")
        if cyms != ms: print("    !! CY MARKERS DIFFER:", cyms)
    print("KEYS:", ", ".join(sorted(k + ("*W" if k in W else "") for k in allk)))
elif sys.argv[1] == "cy":
    loc = locate(sys.argv[2], sys.argv[3])
    for i in map(int, sys.argv[4:]): print(f"[{i}] {loc['cy'][i][2]}")
elif sys.argv[1] == "apply":
    path = sys.argv[2]; plan = json.load(open(sys.argv[3]))
    lines = open(path, encoding="utf-8").read().split("\n")
    for entry, paras in plan.items():
        loc = locate(path, entry)
        for idx, reps in paras.items():
            for lang in ("en", "cy"):
                a, b, t = loc[lang][int(idx)]
                assert a == b, (entry, idx, "multiline")
                line = lines[a-1]
                for old, new in reps:
                    o = "[[cite:" + old + "]]"
                    n = ("[[cite:" + new + "]]") if new else ""
                    assert o in line, (entry, idx, lang, o)
                    line = line.replace(o, n, 1)
                lines[a-1] = line
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("applied")
