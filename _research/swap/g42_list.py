import sys, re, collections
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
t = open("src/event_more_industrial_c.py", encoding="utf-8").read()
c = collections.Counter(); first = {}
cur = None
for ln, line in enumerate(t.splitlines(), 1):
    m = re.match(r'ADD\["([^"]+)"\]', line)
    if m: cur = m.group(1)
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", line):
        for k in m.group(1).split(","):
            k = k.strip()
            if k in W:
                c[(cur, k)] += 1
for (p, k), n in c.items(): print(n, p, "|", k)
print(sum(c.values()))
