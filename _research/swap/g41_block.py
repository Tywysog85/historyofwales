import sys, re
page, newf = sys.argv[1], sys.argv[2]
p = "/home/user/historyofwales/src/event_more_industrial_b.py"
s = open(p, encoding="utf-8").read()
start = s.index('ADD["%s"] = dict(en=[' % page)
end = s.index("\n# ----", start)
new = open(newf, encoding="utf-8").read().rstrip("\n") + "\n"
s = s[:start] + new + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("replaced", page)
