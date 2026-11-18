import sys, re, collections
sys.path.insert(0, "/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
c = collections.Counter(); lines=collections.defaultdict(list)
for f in sys.argv[1:]:
    for ln, line in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", line):
            for k in m.group(1).split(","):
                k=k.strip()
                if k in W: c[k]+=1; lines[k].append(ln)
tot=0
for k,n in c.most_common():
    tot+=n; print(n, k, cites.S[k].get('url'), sorted(set(lines[k]))[:12])
print("total", tot)
