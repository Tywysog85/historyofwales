"""Pick the Welsh sentences for this round and write rhan-NN.txt files.
Round 1: home, timeline, ages pages, the menu/footer (lines on 200+ pages), and every
sentence that is new since the site before 23 Nov 2026 (old.tsv).
"""
import re, sys, collections
sys.path.insert(0, r"D:\Website\historyofwales.cymru\tools\cysill")
from filt import score

def load(fn):
    return [l.rstrip('\n').split('\t') for l in open(fn, encoding='utf-8')]

def welsh(p):
    w, e, c = score(p)
    if re.search(r'\b(Press|edition|published|eds?\.|trans\.|University|Books|AbeBooks)\b', p): return False
    if e > 0 and e >= c: return False
    if not [x for x in re.findall(r"[^\W\d_]+", p) if x[0].islower()]: return False
    return len(w) >= 3 and c >= 1 or (len(w) >= 6 and c > e)

new = load('new.tsv')
old = set(r[2] for r in load('old.tsv'))
pages = collections.defaultdict(set)
quoted = collections.Counter(); total = collections.Counter()
for f, q, s in new:
    pages[s].add(f); total[s] += 1
    if q: quoted[s] += 1

CORE = re.compile(r'^(index\.html|timeline\.html|oesoedd/.*|era-.*\.html)$')
pick = collections.OrderedDict()
why = collections.Counter()
order = sorted(new, key=lambda r: (0 if CORE.match(r[0]) else 1, r[0]))
for f, q, s in order:
    if s in pick or quoted[s] == total[s]: continue
    if not welsh(s): continue
    if CORE.match(f): pick[s] = f; why['core'] += 1
    elif len(pages[s]) >= 200: pick[s] = 'menu/footer'; why['menu'] += 1
    elif s not in old: pick[s] = f; why['new'] += 1

lines = list(pick)
print(why, len(lines), sum(len(s) for s in lines))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
open('picked.tsv', 'w', encoding='utf-8').write(''.join(f"{pick[s]}\t{s}\n" for s in lines))
for i in range(0, len(lines), N):
    open(f'rhan-{i // N + 1:02d}.txt', 'w', encoding='utf-8-sig').write('\r\n'.join(lines[i:i + N]) + '\r\n')
c = collections.Counter(pick[s].split('/')[0] for s in lines)
print(c.most_common(25))
