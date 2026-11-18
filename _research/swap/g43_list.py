import sys, re, collections
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read()
    c = collections.Counter()
    for ln, line in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", line):
            for k in m.group(1).split(","):
                k = k.strip()
                if k in W: c[k] += 1
    print(f, sum(c.values()))
    for k, n in sorted(c.items(), key=lambda x: -x[1]): print("   ", n, k)
