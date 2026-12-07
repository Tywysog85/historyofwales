"""Reading times worked out from the page itself (Ifan, 4 December 2026: "correct the labels").

Before this, each "N minute read" label came from a number typed by hand (mins=12 in a STORY dict) or from a count
made before the page's top-ups were added, so labels and pages drifted apart (a long read said 17 min for 11 minutes
of text). fix(site) runs at the end of build.py, after every page is written:

1. It counts the words of the main article on every page in _site/en and _site/cy: from the start of the write-up
   (story, prose, library columns) to the pager, "Read next", the reference list or the end of <main>. It counts the
   poem or old text shown in full, headings, lists and tables; not the menu, buttons, picture captions, the side boxes
   (<aside>) or the hidden notes inside source chips.
2. Minutes = words / 230, rounded, at least 1 (RATE).
3. It rewrites the page's own labels ("N minute read" in the byline, "N sections · N min" in the contents list) and
   every card or list entry on any page that links to a counted page ("· N min" on long-read cards, "N min" in Browse,
   "N min read" on trail stops), plus the long-read cards' data-time length filter and the hub's "from N to N minutes".
The audio player's length (class ls-len) is the length of the recording and is left alone.
"""
import html
import os
import re

RATE = 230

_START = re.compile(r'class="[^"]*\b(story|prose|lib-cols|vp-day)\b')
_STOPS = ('class="pager"', "<!--read-next-->", 'class="same-time"', "page-refs", 'class="pinfo"', "<footer", "</main>")
_DROP = re.compile(r"(?s)<(script|style|svg|nav|button|template|dialog|figcaption|aside|select)\b.*?</\1>")
_CITE = re.compile(r'(?s)<span[^>]*class="[^"]*\bcite\b[^"]*"[^>]*>.*?</span>')
_TAG = re.compile(r"<[^>]+>")
_LSLEN = re.compile(r'(?s)<span class="ls-len">.*?</span>')


def words(page):
    """Words of the main article on one built page."""
    i = page.find("<main")
    if i < 0:
        return 0
    h = page[i:]
    m = _START.search(h)
    if m:
        h = h[h.rfind("<", 0, m.start()):]
    for stop in _STOPS:
        j = h.find(stop)
        if j > 0:
            h = h[:j]
    h = _CITE.sub(" ", _DROP.sub(" ", _LSLEN.sub(" ", h)))
    return len(html.unescape(_TAG.sub(" ", h)).split())


def minutes(n):
    return max(1, round(n / RATE))


# the page's own labels
_OWN = re.compile(r'(?<![\d,])\d+(?=[ -](?:<span class="l-(?:en|cy)" lang="(?:en|cy)">)?(?:minute read|munud o ddarllen)\b)')
# "18-minute read", hyphenated (outside review, 7 December 2026)
_HYPH = re.compile(r'(?<![\d,])(\d+) ((?:<span class="l-en" lang="en">)?)minute read\b')
_TOC = re.compile(r'(\d+ (?:sections|adran) · )\d+( (?:min|munud)</small>)')
# a link and what it holds; the label inside or just after it
_A = re.compile(r'(?s)<a\b([^>]*?)\bhref="(/(?:en|cy)/[^"#?]*)"([^>]*)>(.*?)</a>(<small>\d+ (?:min|munud)</small>)?')
_IN = re.compile(r'(?<![\d,])(?<!mewn )(?<!in )\d+(?= (?:<span class="l-(?:en|cy)" lang="(?:en|cy)">)?(?:min read|min|munud)(?:</span>)?(?![\w’]))')
_LI = re.compile(r'(?s)<li class="wl-card[^"]*"[^>]*><span class="tm">.*?</li>')   # trail stops: label before the link
_TM = re.compile(r'(?<=<span class="tm">)((?:<span class="l-(?:en|cy)" lang="(?:en|cy)">)?)\d+(?= (?:min read|munud)<)')
_HREF = re.compile(r'href="(/(?:en|cy)/[^"#?]*)"')
_TIME = re.compile(r'\bdata-time="(mid|long)"')


def _key(site, path):
    rel = os.path.relpath(path, site).replace(os.sep, "/")[:-5]
    if rel.endswith("/index"):
        rel = rel[:-6]
    return "/" + rel


def fix(site):
    files, mins = [], {}
    for lang in ("en", "cy"):
        for dp, _, fs in os.walk(os.path.join(site, lang)):
            for f in fs:
                if f.endswith(".html"):
                    p = os.path.join(dp, f)
                    files.append(p)
                    with open(p, encoding="utf-8") as fh:
                        mins[_key(site, p)] = minutes(words(fh.read()))

    def card(m):
        attrs, href, attrs2, inner, small = m.groups()
        n = mins.get(href.rstrip("/") or href)
        if n is None:
            return m.group(0)
        head = f'<a{attrs}href="{href}"{attrs2}>'
        if "ls-len" not in inner:
            inner = _IN.sub(str(n), inner)
        head = _TIME.sub(f'data-time="{"mid" if n <= 15 else "long"}"', head)
        if small:
            small = re.sub(r"\d+", str(n), small, count=1)
        return f"{head}{inner}</a>{small or ''}"

    hubs = _hub_range(mins)
    def stop(m):
        h = _HREF.search(m.group(0))
        n = mins.get(h.group(1)) if h else None
        return _TM.sub(lambda k: k.group(1) + str(n), m.group(0)) if n else m.group(0)

    changed = 0
    for p in files:
        with open(p, encoding="utf-8") as fh:
            s = fh.read()
        n = str(mins[_key(site, p)])
        t = _HYPH.sub(r"\1-\2minute read", _OWN.sub(n, s))
        t = _TOC.sub(lambda m: m.group(1) + n + m.group(2), t)
        t = _LI.sub(stop, _A.sub(card, t))
        for pat, rep in hubs:
            t = re.sub(pat, rep, t)
        if t != s:
            changed += 1
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(t)
    print(f"Reading times: {len(files)} pages counted at {RATE} words a minute, labels set on {changed} pages (src/read_time.py)")
    return mins


def _hub_range(mins):
    """The Long Reads hub's "from N to N minutes" follows the real lengths: [(pattern, replacement)]."""
    out = []
    for lang, sec, pat in (("en", "long-reads", r"(?<=history, )from \d+ to \d+ minutes"), ("cy", "erthyglau", r"(?<=Cymru, )o \d+ i \d+ munud")):
        ms = [v for k, v in mins.items() if k.startswith(f"/{lang}/{sec}/")]
        if ms:
            out.append((pat, f"from {min(ms)} to {max(ms)} minutes" if lang == "en" else f"o {min(ms)} i {max(ms)} munud"))
    return out
