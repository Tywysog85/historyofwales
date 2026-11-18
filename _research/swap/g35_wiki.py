"""print lines of an entry with markers naming wiki: python3 g35_wiki.py file 'LONG key'"""
import sys, re, os
sys.path.insert(0, "/home/user/historyofwales/src"); os.chdir("/home/user/historyofwales")
import cites
W = set(k for k, s in cites.S.items() if cites.is_wikipedia(s))
t = open(sys.argv[1], encoding="utf-8").read().splitlines()
start = [i for i, l in enumerate(t) if l.startswith('LONG["' + sys.argv[2])][0]
for i in range(start, len(t)):
    if i > start and t[i].startswith("LONG["): break
    l = t[i]
    if any(k.strip() in W for m in re.finditer(r"\[\[cite:([^\]]*)\]\]", l) for k in m.group(1).split(",")) or l.lstrip().startswith(("refs", '"||')):
        print(i + 1, l.strip())
