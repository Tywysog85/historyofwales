"""Every content page is at least a five-minute read (Ifan, 23 November 2026: the 5-minute page rule starts today;
before that, 18 November 2026, three minutes). At 220 words a minute five minutes is 1,100 English words of the page's
own text, the same count the "Bring every page up to 5 minutes" work uses.

check(site) is called at the end of build.py. It counts the words a reader reads on each English content page in
_site/en (the write-up itself: paragraphs, headings, quotes, lists and tables, from the story or prose block down to
"Lived at the same time", the pager or the reference list; not the menu, captions, source cards or buttons).

- A page on src/short_reads_known.txt (the pages that were already short on 23 November 2026, being expanded) only
  gets a WARNING. The build takes a page off that list by itself once it reaches five minutes (commit the change),
  so it can never slip back.
- A page in SHORT_OK (pages Ifan allows to be shorter, e.g. the ~100 shorter castle pages) must be three minutes.
- Any other page under five minutes (a new page, or one that has shrunk) STOPS the build: make it longer.
Set SHORT_READS=all to list every short page instead of the first few of each section.
"""
import html
import os
import re

WORDS = 1100         # five minutes at 220 words a minute
FLOOR = 551          # three minutes: the least for a page in SHORT_OK
SECTIONS = ["people", "places", "events", "battles", "towns", "texts", "books", "kings", "saints", "legends",
            "trails", "long-reads", "mabinogion", "ages", "courts", "topics", "visit", "teachers", "school-trails"]
SKIP = {"index.html"}  # a section's own list page is not a read
KNOWN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "short_reads_known.txt")
# "section/page" names allowed to be 3 to 5 minutes (Ifan: the ~100 shorter castle pages). Add them here.
SHORT_OK = set()

_START = re.compile(r'class="[^"]*\b(story|prose|lib-cols|vp-day)\b')
_STOPS = ("<!--read-next-->", 'class="sup-card"', 'class="same-time"', "page-refs", 'class="pager"', 'class="pinfo"', "<footer", "</main>")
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


def short(site, limit=WORDS):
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
                if n < limit:
                    out.setdefault(sec, []).append((n, f[:-5]))
    return {k: sorted(v) for k, v in out.items()}


def _known():
    if not os.path.exists(KNOWN):
        return []
    with open(KNOWN, encoding="utf-8") as fh:
        return [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]


def check(site):
    s = short(site)
    known = _known()
    kset = set(known)
    now = {f"{k}/{name}" for k, v in s.items() for _, name in v}
    # pages that reached five minutes (or are gone) come off the list for good
    keep = [p for p in known if p in now]
    if len(keep) < len(known):
        with open(KNOWN, encoding="utf-8") as fh:
            head = [ln for ln in fh if ln.startswith("#")]
        with open(KNOWN, "w", encoding="utf-8") as fh:
            fh.writelines(head)
            fh.write("".join(p + "\n" for p in keep))
        print(f"Reading time: {len(known) - len(keep)} page(s) now a five-minute read, taken off "
              "src/short_reads_known.txt (commit it).")
    bad, waiting = [], {}
    for k, v in s.items():
        for n, name in v:
            key = f"{k}/{name}"
            if key in kset:
                waiting.setdefault(k, []).append((n, name))
            elif key in SHORT_OK and n >= FLOOR:
                continue
            else:
                bad.append(f"{key} ({n} words)")
    total = sum(len(v) for v in waiting.values())
    if not total:
        print("Reading time: every content page is a five-minute read or more.")
    else:
        every = os.environ.get("SHORT_READS") == "all"
        print(f"WARNING: {total} older page(s) are still under a five-minute read ({WORDS} words), being expanded: "
              + ", ".join(f"{k} {len(v)}" for k, v in waiting.items()) + ".")
        for k, v in waiting.items():
            shown = v if every else v[:5]
            print(f"   {k}: " + ", ".join(f"{name} ({n})" for n, name in shown)
                  + ("" if every or len(v) <= 5 else f" … and {len(v) - 5} more"))
    if bad:
        raise SystemExit(f"Reading time: {len(bad)} page(s) are under a five-minute read ({WORDS} English words), "
                         "Ifan's rule from 23 November 2026. Make them longer (or, only if Ifan allows a shorter "
                         "page, add it to SHORT_OK in src/short_reads.py): " + ", ".join(bad[:40])
                         + (" …" if len(bad) > 40 else ""))
    return s


warn = check  # the old name
