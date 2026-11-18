"""Every content page is at least a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at least a
3 minute read"). At 220 words a minute that is 551 or more English words of the page's own text.

warn(site) is called at the end of build.py. It counts the words a reader reads on each English content page in
_site/en (the write-up itself: paragraphs, headings, quotes, lists and tables, from the story or prose block down to
"Lived at the same time", the pager or the reference list; not the menu, captions, source cards or buttons) and prints
a WARNING naming the pages that fall short. A warning, never a stop, so the live site always builds. Set
SHORT_READS=all to list every short page instead of the first few of each section.
"""
import html
import os
import re

WORDS = 551          # round(551 / 220) == 3
SECTIONS = ["people", "places", "events", "battles", "towns", "texts", "books", "kings", "saints", "legends",
            "trails", "long-reads", "mabinogion", "ages", "courts", "topics", "visit", "teachers"]
SKIP = {"index.html"}  # a section's own list page is not a read

_START = re.compile(r'class="[^"]*\b(story|prose|lib-cols|vp-day)\b')
_STOPS = ('class="same-time"', "page-refs", 'class="pager"', 'class="pinfo"', "<footer", "</main>")
_DROP = re.compile(r"(?s)<(script|style|nav|button|template|dialog|figcaption|figure)\b.*?</\1>")
_CITE = re.compile(r'(?s)<span[^>]*class="[^"]*cite[^"]*"[^>]*>.*?</span>')
_TEXT = re.compile(r"(?s)<(p|li|blockquote|h2|h3|td|th|dd|dt)\b[^>]*>(.*?)</\1>")
_TAG = re.compile(r"<[^>]+>")


def words(page):
    """The words of the write-up on one built page (its HTML as a string)."""
    i = page.find("<main")
    if i < 0:
        return 0
    h = page[i:]
    m = _START.search(h)
    if m:
        h = h[m.start():]
    for stop in _STOPS:
        j = h.find(stop)
        if j > 0:
            h = h[:j]
    h = _CITE.sub(" ", _DROP.sub(" ", h))
    return sum(len(html.unescape(_TAG.sub(" ", t)).split()) for _, t in _TEXT.findall(h))


def short(site):
    """{section: [(words, page name)]} for every English content page under the mark, shortest first."""
    out = {}
    for sec in SECTIONS:
        d = os.path.join(site, "en", sec)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if f.endswith(".html") and f not in SKIP:
                with open(os.path.join(d, f), encoding="utf-8") as fh:
                    n = words(fh.read())
                if n < WORDS:
                    out.setdefault(sec, []).append((n, f[:-5]))
    return {k: sorted(v) for k, v in out.items()}


def warn(site):
    s = short(site)
    total = sum(len(v) for v in s.values())
    if not total:
        print("Reading time: every content page is a three-minute read or more.")
        return s
    every = os.environ.get("SHORT_READS") == "all"
    print(f"WARNING: {total} content page(s) are under a three-minute read ({WORDS} words), Ifan's rule: "
          + ", ".join(f"{k} {len(v)}" for k, v in s.items()) + ".")
    for k, v in s.items():
        shown = v if every else v[:5]
        print(f"   {k}: " + ", ".join(f"{name} ({n})" for n, name in shown) + ("" if every or len(v) <= 5 else f" … and {len(v) - 5} more"))
    return s
