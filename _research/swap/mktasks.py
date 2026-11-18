import json, re, sys
sys.path.insert(0, '/home/user/historyofwales/src')
import cites
W = set(cites.WIKIPEDIA)
c = json.load(open('/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/markercounts.json'))
TARGET = 440
units = []  # (file, [entry ids] or None, count)
BOUND = re.compile(r'''^(?:[A-Z][A-Z0-9_]*\[\s*["'](.+?)["']\s*\]\s*=|    ["']([^"']+)["']\s*:\s*dict\()''')
for f, n in c.items():
    if 'battle_long' in f: continue
    if n <= TARGET * 1.3:
        units.append((f, None, n)); continue
    lines = open('/home/user/historyofwales/' + f, encoding='utf-8').read().splitlines()
    entries = []; cur = None; cnt = 0
    for ln in lines:
        m = BOUND.match(ln)
        if m and not ln.startswith('CITES['):
            if cur is not None: entries.append((cur, cnt))
            cur = m.group(1) or m.group(2); cnt = 0
        for mm in re.finditer(r'\[\[cite:([^\]]+)\]\]', ln):
            if any(k.strip() in W for k in mm.group(1).split(',')): cnt += 1
    if cur is not None: entries.append((cur, cnt))
    # chunk
    parts = max(2, round(n / TARGET)); per = n / parts
    chunk, s = [], 0
    for e, k in entries:
        chunk.append(e); s += k
        if s >= per and len(units) >= 0:
            units.append((f, chunk, s)); chunk, s = [], 0
    if chunk: units.append((f, chunk, s))
# pack small whole-file units by family
def fam(f):
    b = f.split('/')[-1].replace('.py', '').replace('.json', '')
    return re.sub(r'_[a-z]$', '', b)
tasks = []
big = [u for u in units if u[1] is not None or u[2] >= TARGET * 0.7]
small = sorted([u for u in units if u not in big], key=lambda u: (fam(u[0]), u[0]))
for u in big: tasks.append([u])
cur, s = [], 0
for u in small:
    if s + u[2] > TARGET and cur:
        tasks.append(cur); cur, s = [], 0
    cur.append(u); s += u[2]
if cur: tasks.append(cur)
out = []
for i, t in enumerate(tasks, 1):
    out.append(dict(id=f"g{i:02d}", units=[dict(file=u[0], entries=u[1], markers=u[2]) for u in t], markers=sum(u[2] for u in t)))
json.dump(out, open('/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/tasks.json', 'w'), ensure_ascii=False, indent=1)
print(len(out))
for t in out: print(t['id'], t['markers'], ' + '.join(u['file'].split('/')[-1] + (f"[{len(u['entries'])} entries]" if u['entries'] else '') for u in t['units']))
