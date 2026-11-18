import os, sys, re, importlib, glob
sys.path.insert(0, os.path.abspath('src'))
# Collect all cite dicts: find module-level dicts named CITES or S in cites.py
os.chdir('src')
allc = {}
origin = {}
for f in sorted(glob.glob('*.py')):
    mod = f[:-3]
    txt = open(f, encoding='utf-8').read()
    if 'CITES' not in txt and mod != 'cites': continue
    try:
        m = importlib.import_module(mod)
    except Exception as e:
        print('ERR', mod, e, file=sys.stderr); continue
    for name in ('CITES', 'S', 'FIRST_CITES'):
        d = getattr(m, name, None)
        if isinstance(d, dict):
            for k, v in d.items():
                if isinstance(v, dict) and 'short' in v:
                    allc.setdefault(k, v); origin.setdefault(k, mod)
wiki = {k for k, v in allc.items() if 'wikipedia' in (str(v.get('url')) + str(v.get('url_cy')) + str(v.get('short')) + str(v.get('by'))).lower() or 'wicipedia' in str(v.get('short')).lower()}
print('cites total', len(allc), 'wiki', len(wiki))
# usage
uses = {}
for root, _, fs in os.walk('.'):
    for f in fs:
        if not f.endswith('.py'): continue
        p = os.path.join(root, f)
        for m in re.finditer(r'\[\[cite:([^\]]+)\]\]', open(p, encoding='utf-8').read()):
            for k in m.group(1).split(','):
                k = k.strip(); uses.setdefault(k, []).append(p)
wu = sum(len(uses.get(k, [])) for k in wiki)
print('marker uses of wiki keys', wu, 'total uses', sum(len(v) for v in uses.values()))
only = 0
from collections import Counter
c = Counter(origin[k] for k in wiki)
print(c.most_common(80))

# fresh: use cites.S
import cites
S = cites.S
def iswiki(v):
    s = (str(v.get('url')) + str(v.get('url_cy')) + str(v.get('short')) + str(v.get('by'))).lower()
    return 'wikipedia' in s or 'wicipedia' in s
W = {k for k, v in S.items() if iswiki(v)}
print('S', len(S), 'wiki', len(W))
alone = Counter(); mixed = Counter(); byfile_alone = Counter()
for root, _, fs in os.walk('.'):
    for f in fs:
        if not f.endswith('.py'): continue
        p = os.path.join(root, f)
        for m in re.finditer(r'\[\[cite:([^\]]+)\]\]', open(p, encoding='utf-8').read()):
            ks = [k.strip() for k in m.group(1).split(',')]
            if any(k in W for k in ks):
                if all(k in W for k in ks): alone[p] += 1
                else: mixed[p] += 1
print('markers wiki-only', sum(alone.values()), 'mixed', sum(mixed.values()))
fam = Counter()
for p, n in alone.items():
    fam[re.sub(r'(_[a-z])?\.py$', '', p.split('/')[-1])] += n
print(fam.most_common(60))

# where each wiki key is defined
defs = {}
for f in glob.glob('*.py'):
    t = open(f, encoding='utf-8').read()
    for k in W:
        pass
keyfile = {}
for f in glob.glob('*.py'):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'(?:CITES\[|^\s*)["\']([a-z0-9][\w.-]*)["\']\s*(?:\]\s*=|:\s*dict\(|:\s*(?:wp|src|dwb)\()', t, re.M):
        if m.group(1) in W: keyfile.setdefault(m.group(1), f)
print('located', len(keyfile), 'of', len(W))
fam = Counter(re.sub(r'(_[a-z])?\.py$', '', f) for f in keyfile.values())
print(fam.most_common())
cyonly = [k for k in W if 'cy.wikipedia' in str(S[k].get('url'))]
print('cy-wiki chips', len(cyonly))
