import ast, json, sys
path, entry = sys.argv[1], sys.argv[2]
fixes = json.loads(sys.argv[3])  # list of [idx, en_heading, cy_heading]
src = open(path, encoding="utf-8").read(); tree = ast.parse(src)
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript) and getattr(node.targets[0].value,"id",None)=="LONG" and node.targets[0].slice.value==entry:
        loc = {kw.arg: kw.value.elts for kw in node.value.keywords if kw.arg in ("en","cy")}
lines = src.split("\n")
for idx, hen, hcy in fixes:
    for lang, h in (("en", hen), ("cy", hcy)):
        a = loc[lang][idx]; b = loc[lang][idx+1]
        assert a.lineno == a.end_lineno and b.lineno == b.end_lineno
        la, lb = lines[a.lineno-1], lines[b.lineno-1]
        ind = la[:len(la)-len(la.lstrip())]
        lines[b.lineno-1] = la
        lines[a.lineno-1] = ind + json.dumps(h, ensure_ascii=False) + ","
out = "\n".join(lines); ast.parse(out); open(path, "w", encoding="utf-8").write(out); print("fixed", len(fixes))
