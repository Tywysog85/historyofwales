import sys, re, collections
sys.path.insert(0, "src")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
t = open("src/person_long_britons.py", encoding="utf-8").read()
c = collections.Counter(); allk = collections.Counter()
for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", t):
    for k in m.group(1).split(","):
        k = k.strip(); allk[k] += 1
        if k in W: c[k] += 1
print("WIKI:", c.most_common())
print("NONWIKI:", [(k, n) for k, n in allk.most_common() if k not in W])
for k in allk:
    if k not in W:
        s = cites.S[k]; print(k, "|", s.get("t"), "|", s.get("url"))
