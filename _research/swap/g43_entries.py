import sys, re, collections
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
f = sys.argv[1]
t = open(f, encoding="utf-8").read()
cur=None; c=collections.OrderedDict()
for ln, line in enumerate(t.splitlines(), 1):
    m = re.match(r'\s*(ADD|LONG|GROW)\["([^"]+)"\]', line)
    if m: cur = m.group(2); c.setdefault(cur, [ln, collections.Counter()])
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", line):
        for k in m.group(1).split(","):
            k = k.strip()
            if k in W: c.setdefault(cur,[ln,collections.Counter()])[1][k]+=1
for p,(ln,cc) in c.items():
    if cc: print(ln, p, dict(cc))
