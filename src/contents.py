"""A short contents list near the top of every long page (outside review, 24 Nov 2026).

Long reads already make their own (story_toc in build.py). Every other page with four or more sections of its own text
(towns, places, old texts, books, kings, ages and the rest) gets the same box, made here from its section headings,
after the English and Welsh pages are split, so each language lists its own headings. Headings without an id get one.
The box uses the long reads' look (.toc in v6.css), so nothing new to style."""
import html
import re
import unicodedata

MIN = 4   # sections needed before a page gets a contents list (the same as the long reads)
SKIP = {"index.html", "404.html", "browse.html", "a-z.html", "gallery.html", "laws.html", "picture-credits.html", "journey.html",
        "dams-and-reservoirs.html", "monuments.html", "laws-of-wales.html", "royal-palaces.html", "museums.html", "archives.html", "local-stories.html", "universities.html", "cantrefi.html", "sport.html", "remedies.html"}
SKIP |= {f"picture-credits-{k}.html" for k in "abcdefghijklmnopqrstuvwxyz"} | {"picture-credits-other.html"}   # its letter pages (4 Dec 2026)   # a hub: its cards come first (Ifan, hub pages keep cards at the top)

_H2 = re.compile(r'<h2(\s[^>]*)?>(.*?)</h2>', re.S)
_TAG = re.compile(r"<[^>]+>")
_CUT = re.compile(r"<(nav|aside|details|footer|script|style|template)\b.*?</\1>", re.S)


def _text(inner):
    inner = re.sub(r'<a class="h-link".*?</a>', "", inner, flags=re.S)
    inner = re.sub(r'<(sup|button)\b.*?</\1>', "", inner, flags=re.S)   # source markers beside a heading
    return " ".join(html.unescape(_TAG.sub("", inner)).split())


def _slug(t, seen):
    w = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    w = re.sub(r"[^a-z0-9]+", " ", w).split()
    sl = ""
    for x in w:
        if sl and len(sl) + len(x) > 40:
            break
        sl = f"{sl}-{x}" if sl else x
    base, n, sl = sl or "section", 2, sl or "section"
    while sl in seen:
        sl, n = f"{base}-{n}", n + 1
    seen.add(sl)
    return sl


def add(name, doc):
    """The page with a contents list put in, or unchanged when it is short, already has one, or is a list or a tool."""
    if not name.endswith(".html") or name.split("/")[-1] in SKIP or 'class="toc' in doc or "l-jump" in doc:
        return doc
    a, b = doc.find("<main"), doc.find("</main>")
    hend = doc.find("</header>", a)
    if a < 0 or b < 0 or hend < 0 or hend > b:
        return doc
    body = doc[hend:b]
    # the page's own sections: plain <h2> headings, not the "Read next", "Sources" and other boxes (h2.sub-h, #refs-h)
    masked = _CUT.sub(lambda m: " " * len(m.group(0)), body)
    heads = [m for m in _H2.finditer(masked) if 'class="' not in (m.group(1) or "") and 'id="refs-h"' not in (m.group(1) or "")]
    if len(heads) < MIN:
        return doc
    cy = name.startswith("cy/")
    seen = set(re.findall(r'\sid="([^"]+)"', doc))
    items, out, last = [], [], 0
    for m in heads:
        attrs, inner = m.group(1) or "", body[m.start(2):m.end(2)]
        t = _text(inner)
        if not t:
            return doc
        idm = re.search(r'\sid="([^"]+)"', attrs)
        hid = idm.group(1) if idm else _slug(t, seen)
        out.append(body[last:m.start()] + (body[m.start():m.end()] if idm else f'<h2 id="{hid}"{attrs}>{inner}</h2>'))
        last = m.end()
        items.append((hid, t))
    out.append(body[last:])
    body = "".join(out)
    lab = "Yn y bennod hon" if cy else "In this chapter"   # the site reads like a book (master list, 30 Nov 2026)
    n = len(items)
    lis = "".join(f'<li><a href="#{i}">{html.escape(t, quote=False)}</a></li>' for i, t in items)
    toc = (f'<nav class="toc page-toc" id="contents" aria-label="{lab}"><details><summary><b>{lab}</b> '
           f'<small>{n} {"adran" if cy else "sections"}</small></summary><ol class="toc-list{" two" if n > 6 else ""}">{lis}</ol></details></nav>')
    # near the top: at the start of the first part of the page under its title
    s = re.search(r'<section\b[^>]*>\s*<div class="wrap[^"]*">', body)
    if not s or s.start() > len(body) // 2:
        return doc
    body = body[:s.end()] + toc + body[s.end():]
    return doc[:hend] + body + doc[b:]
