import os, sys, json, re, urllib.parse
ROOT = '/home/user/historyofwales'
sys.path.insert(0, ROOT + '/src')
import cites, data as D, eventpages as EP
links = json.load(open(ROOT + '/src/source_links.json'))
def norm(t): return urllib.parse.unquote(t).split('#')[0].replace('_', ' ').strip().lower()
ent = {}
for p in D.PEOPLE:
    if p[9]: ent.setdefault(norm(p[9]), []).append('person:' + p[0])
for pl in D.PLACES:
    if pl.get('src'): ent.setdefault(norm(pl['src']), []).append('place:' + pl['id'])
for i, ev in enumerate(D.EVENTS):
    if ev[11]: ent.setdefault(norm(ev[11]), []).append('event:' + EP.SLUG[i])
def fkey(u):
    s = urllib.parse.urlsplit(u); lang = s.netloc.split('.')[0]
    t = urllib.parse.unquote(s.path.split('/wiki/', 1)[1]).split('#')[0]
    return lang + '-' + re.sub(r'[^A-Za-z0-9]+', '_', t).strip('_')[:110]
items = {}; chipmap = {}
for k in cites.WIKIPEDIA:
    s = cites.S[k]
    us = [u for u in (s.get('url'), s.get('url_cy')) if u and 'wikipedia.org' in u]
    chipmap[k] = []
    for u in us:
        u = u.split('#')[0]
        fk = fkey(u); chipmap[k].append(fk)
        if fk in items: continue
        title = urllib.parse.unquote(u.split('/wiki/', 1)[1])
        extra = []
        if '//en.' in u:
            for e in ent.get(norm(title), []):
                rec = links.get(e, {})
                for f in ('dwb', 'odnb', 'histparl', 'coflein', 'cadwm', 'cadwb'):
                    if rec.get(f) and rec[f] not in extra: extra.append(rec[f])
        items[fk] = dict(key=fk, wiki=[u], urls=extra)
cfg = dict(branch='claude/project-thread-j63wma', out='_research/src', shards=20, read=5, chars=5000, items=list(items.values()))
json.dump(cfg, open(ROOT + '/tools/source_research_in.json', 'w'), ensure_ascii=False, indent=1)
json.dump(chipmap, open('/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/chipmap.json', 'w'), indent=0)
print(len(items), sum(1 for x in items.values() if x['urls']))
