"""Pages read like a book, never in scraps (Ifan, 29 Dec 2026: "i dont want pages broken up so much",
"fix this page and all other pages like this. i dont want to see it again in the future").

join(): in the reading text (.prose), neighbouring short paragraphs of the same section become one full paragraph.
No word, source, link or picture is changed or moved: only the paragraph break between them goes. A break stays
where there is a heading, picture, quote, table or button, round verse, lists and lines that end without a full stop,
and between paragraphs that are already a good length. Old texts printed in full keep their own paragraphs.
"""
import datetime
import os
import re
import sys

SHORT = 60     # words: a paragraph below this is a scrap
GOOD = 100     # words: the length a joined paragraph aims at
LONG = 150     # words: joining never makes a paragraph longer than this (about 20 lines on a phone)

_PROSE = re.compile(r'<div class="(?:[^"]* )?prose(?: [^"]*)?"[^>]*>')
_DIV = re.compile(r"<div\b|</div>")
_RUN = re.compile(r"(?:<p>(?:(?!</?p\b|<br).)*</p>){2,}", re.S)
_P = re.compile(r"<p>(.*?)</p>", re.S)
_CITE = re.compile(r'<span class="cite-w">.*?</button>(?:<span class="cite-njw">.*?</span>(?=<span class="cite-pop"|</span>))?'
                   r'(?:<span class="cite-pop".*?<button type="button" class="cite-x".*?</button></span>)?</span>', re.S)
_TAG = re.compile(r"<[^>]+>")
_END = re.compile(r"[.!?…][’”')\]]*$")
_OPEN = re.compile(r"^(?:[‘“\"'•–—*]|\(?\d+[.)] )")   # speech, a verse or a numbered point begins its own paragraph


def plain(h):
    return re.sub(r"\s+", " ", _TAG.sub("", _CITE.sub("", h))).strip()


def _groups(ns, ok):
    """Best split of a run: ns = words in each paragraph, ok[i] = paragraph i may follow i-1 in one paragraph."""
    best = [(0, [])] + [None] * len(ns)
    for j in range(1, len(ns) + 1):
        for i in range(j - 1, -1, -1):
            seg = ns[i:j]
            w = sum(seg)
            if len(seg) > 1 and (w > LONG or not ok[i + 1]):
                break
            if len(seg) > 1 and min(seg) >= SHORT:   # all a good length already: left as written
                continue
            cost = 0 if len(seg) == 1 and w >= SHORT else (w - GOOD) ** 2 + (2000 if w < SHORT else 0)
            c = best[i][0] + cost
            if best[j] is None or c < best[j][0]:
                best[j] = (c, best[i][1] + [(i, j)])
    return best[-1][1]


def _join_run(m):
    ps = _P.findall(m.group(0))
    ts = [plain(p) for p in ps]
    ok = [False] + [bool(_END.search(a)) and not _OPEN.match(b) and not _OPEN.match(a) and len(b.split()) > 3 and len(a.split()) > 3
                    for a, b in zip(ts, ts[1:])]
    return "".join("<p>" + " ".join(p.strip() for p in ps[i:j]) + "</p>" for i, j in _groups([len(t.split()) for t in ts], ok))


def blocks(html):
    """(start, end) of the inside of every reading-text block."""
    pos = 0
    while True:
        m = _PROSE.search(html, pos)
        if not m:
            return
        depth, end = 1, len(html)
        for d in _DIV.finditer(html, m.end()):
            depth += 1 if d.group(0) != "</div>" else -1
            if not depth:
                end = d.start()
                break
        yield m.end(), end
        pos = end


def join(html):
    out, pos = [], 0
    for a, b in blocks(html):
        out += [html[pos:a], _RUN.sub(_join_run, html[a:b])]
        pos = b
    return "".join(out) + html[pos:]


def wanted(name):
    """Every page but the Library's old books, which keep the paragraphs they were printed with."""
    return not name.replace("\\", "/").startswith(("en/library/", "cy/llyfrgell/"))


_PIECE = re.compile(r"<h2\b|<blockquote\b|<p>(.*?)</p>", re.S)


def measure(html):
    """(paragraphs, short ones, sections, thin ones, quotes) of a page's reading text."""
    paras = short = sections = thin = quotes = 0
    for a, b in blocks(html):
        inside, words, quote = 0, 0, False
        def close():
            nonlocal sections, thin
            if inside:
                sections += 1
                thin += words < THIN
        for m in _PIECE.finditer(html, a, b):
            if m.group(1) is None:
                if m.group(0) == "<h2":
                    close()
                    inside, words = 1, 0
                else:
                    quotes += 1
                    quote = True
                continue
            n = len(plain(m.group(1)).split())
            words += n
            if quote:   # the quotation's own words
                quote = False
            elif n > 3:
                paras += 1
                short += n < SCRAP
        close()
    return paras, short, sections, thin, quotes


SCRAP, THIN = 40, 90   # words: a paragraph, and a whole section, too short to read as part of a story

HERE = os.path.dirname(os.path.abspath(__file__))
TODO = os.path.join(HERE, "flow_todo.tsv")   # pages that were already in scraps on 29 Dec 2026, worst first: page, score
FROM = "2026-12-31"   # until then only a warning, so work begun before this check still goes out
# what the shared layout must keep (Ifan, 29 Dec 2026: "make sure the better layout applies to future pages too")
MUST = ['.cite { position: relative; display: inline-block; min-width: 0; min-height: 0; margin: 0 .05em 0 .12em; padding: 0;',
        'border: 0; border-radius: 3px; background: none; font-size: 0;',
        ':root .prose .pq p { display: inline; font-family: var(--f-body); font-size: 1em;']


def score(m):
    """0 for a page that reads well; otherwise how broken up it is (1 = just over a limit)."""
    paras, short, sections, thin, quotes = m
    if paras + quotes < 8:
        return 0
    s = max(short / max(1, paras) / .35, quotes / max(1, paras) / .4, thin / sections / .5 if sections >= 4 else 0)
    return round(s, 2) if s >= 1 else 0


def _one(a):
    root, rel = a
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        m = measure(fh.read())
    return rel, m, score(m)


def survey(site):
    from concurrent.futures import ProcessPoolExecutor
    names = [os.path.relpath(os.path.join(b, f), site).replace(os.sep, "/") for lang in ("en", "cy")
             for b, _d, fs in os.walk(os.path.join(site, lang)) for f in fs if f.endswith(".html")]
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
        return [r for r in ex.map(_one, [(site, n) for n in sorted(names) if wanted(n)], chunksize=100)]


def check(site, save=False):
    with open(os.path.join(HERE, "flow.css"), encoding="utf-8") as fh:
        css = fh.read()
    with open(os.path.join(os.path.dirname(HERE), "build.py"), encoding="utf-8") as fh:
        build = fh.read()
    if any(m not in css for m in MUST) or 'read("flow.css")' not in build or "FLOW.join(" not in build:
        sys.exit("STOP: the joined-up page layout must stay on every page (Ifan, 29 Dec 2026): put back src/flow.css and FLOW.join in build.py.")
    rows = survey(site)
    bad = {n: (s, m) for n, m, s in rows if s}
    if save:
        with open(TODO, "w", encoding="utf-8") as fh:
            fh.write("".join(f"{n}\t{s}\n" for n, (s, _m) in sorted(bad.items(), key=lambda x: (-x[1][0], x[0]))))
    old = {}
    if os.path.exists(TODO):
        with open(TODO, encoding="utf-8") as fh:
            old = {a: float(b) for a, b in (ln.rstrip("\n").split("\t")[:2] for ln in fh if "\t" in ln)}
    new = [(n, *v) for n, v in bad.items() if v[0] > old.get(n, 0) + .15]
    print(f"Pages that read broken up (src/flow.py): {len(bad)} of {len(rows)}, {len(new)} of them new or worse than before")
    if new:
        print(f"WRITTEN IN SCRAPS: {len(new)} new or grown page(s). Join the short paragraphs and thin sections, and put some set-apart "
              'quotes inside the paragraphs (EDITORIAL.md, "Pages read like a book"), then build again:')
        for n, s, (p, sh, se, th, q) in new[:60]:
            print(f"  {n}: {sh} of {p} paragraphs under {SCRAP} words, {th} of {se} sections under {THIN} words, {q} set-apart quotes")
        if datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d") >= FROM:
            sys.exit(1)


if __name__ == "__main__":
    check(sys.argv[1], save="--save" in sys.argv)
