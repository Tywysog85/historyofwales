"""Apply (old, new) pairs to every src file except src/library_texts/. Reports phrases that
only occur split across a Python string break, for fixing by hand."""
import os, re, sys
def run(FIX, root, apply):
    files = [os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.join(root, 'src')) for f in fn
             if f.endswith(('.py', '.html', '.json', '.txt')) and 'library_texts' not in dp]
    texts = {f: open(f, encoding='utf-8', newline='').read() for f in files}
    total = 0
    for old, new in FIX:
        words = old.split(' ')
        rxs = re.compile(r'(?:"\s*\n\s*")?'.join([re.escape(w + ' ') for w in words[:-1]] + [re.escape(words[-1])]))
        tot = 0; where = []; split = []
        for f, t in texts.items():
            n = t.count(old)
            if any('\n' in m.group(0) for m in rxs.finditer(t)): split.append(os.path.basename(f))
            if n:
                tot += n; where.append(os.path.basename(f))
                if apply: texts[f] = t.replace(old, new)
        total += tot
        print(tot, old, '->', new, where[:5], ('SPLIT IN ' + str(split)) if split else '')
    if apply:
        for f in files:
            if texts[f] != open(f, encoding='utf-8', newline='').read():
                open(f, 'w', encoding='utf-8', newline='').write(texts[f])
    print('TOTAL', total)
