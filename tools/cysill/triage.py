"""Shrink Cysill logs to the flags worth a human look.
Drops: single capitalised words with no grammar note (names), words with digits,
flags with no suggestion and no explanation, and words already judged fine (ok.txt).
Prints: n | flagged | suggestion | short explanation | context snippet
"""
import csv, sys, re, glob, os
OK = set()
if os.path.exists('ok.txt'):
    OK = set(l.strip() for l in open('ok.txt', encoding='utf-8') if l.strip())
GRAM = re.compile(r"treigl|ffurf|benywaidd|gwrywaidd|unigol|lluosog|ar ôl|o flaen|yn lle|cytuno|berf|ansoddair|Mae eisiau|Dylai|fannod|camsill", re.I)
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]
out = []
for fn in sorted(sys.argv[1:]):
    for r in csv.DictReader(open(fn, encoding='utf-8'), delimiter='\t'):
        w = r['flagged'].strip()
        ex = r['explanation']; sg = r['suggestion1']
        if w in OK or w.startswith('[no highlight'): continue
        if re.search(r'\d', w): continue
        g = bool(GRAM.search(ex))
        if not g and re.fullmatch(r"[A-ZÂÊÎÔÛŴŶ][\w’'\-]*", w): continue
        if not g and not sg: continue
        if ' / ' in w or re.search(r"[a-zâêîôûŵŷ)][.)]?[A-Z]|\.\w|\)\w|https|\.(com|org|uk|wales|cymru|net)", w): continue
        if re.search(r"llafariad|Defnyddiwch 'ac'|ailadrodd", ex): continue
        if not g:
            if sg in ('Dim awgrym', '') or not w.islower(): continue
            if lev(w, sg) > 2: continue
        ctx = r['context']; i = ctx.find(w)
        snip = ctx[max(0, i - 45): i + len(w) + 45] if i >= 0 else ctx[:140]
        exs = re.sub(r'\s*\|\s*', ' / ', ex)[:70]
        out.append(f"{os.path.basename(fn)[4:-4]}:{r['line']} | {w} | {sg} | {exs} | {snip}")
print(len(out))
print('\n'.join(out))
