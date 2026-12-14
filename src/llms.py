"""/llms.txt and /llms-full.txt: plain lists of the site's pages for AI tools (ChatGPT, Claude, Perplexity, Copilot, Gemini).

Ifan, 7 December 2026: so that AI tools use the site as a source. llms.txt (llmstxt.org) is a short Markdown file at the
site root: what the site is, then its main sections and every long read, each with a one-line description. llms-full.txt
lists every English page the same way, grouped by section. Both are made at build from the finished pages (their <title>
and search description), so they never go out of date. build.py calls make() after the English/Cymraeg split.
"""
import html, re

import routes as ROUTES

_TITLE = re.compile(r"<title>(.*?)</title>", re.S)
_DESC = re.compile(r'<meta name="description" content="([^"]*)"')
_ENDS = (" · History of Wales", " · The old books of Wales", " · The old Welsh texts")

INTRO = """# History of Wales (Hanes Cymru)

> A free, bilingual (English and Cymraeg) history of Wales and the Cymry, from the first peoples to today: kings and princes, saints, battles, castles, places, the old books and laws, and long reads on every age. Written by Ifan Davies. Every page gives its sources beside the claims and a reference list at the end.

- Site: {base}
- English pages are under {base}en/, Cymraeg (Welsh) pages under {base}cy/.
- Text licence: Creative Commons BY-NC 4.0. Please cite pages as "History of Wales (historyofwales.cymru)" with the page address.
- Every page is listed in {base}sitemap.xml; a full list of English pages with descriptions is at {base}llms-full.txt.
"""

# the main pages, in the order a reader meets them in the Menu (old page names, src/routes.py)
MAIN = ["index.html", "ages.html", "timeline.html", "people.html", "kings.html", "places.html", "stories.html",
        "battles.html", "saints.html", "castles.html", "legends.html", "mabinogion.html", "laws.html", "literature.html",
        "books.html", "library.html", "texts.html", "towns.html", "visit.html", "trails.html", "topics.html",
        "royal-palaces.html", "churches.html", "museums.html", "universities.html", "cantrefi.html", "teachers.html", "about.html"]

# llms-full.txt sections, by the start of the old page name; anything else goes under "Other pages"
GROUPS = [("era-", "The ages of Wales"), ("story-", "Long reads"), ("person-", "People"), ("kings", "Kings and princes"),
          ("battle-", "Battles"), ("event-", "Events"), ("place-", "Places"), ("town-", "Towns"), ("saints-", "Saints"),
          ("legend-", "Old stories"), ("mabinogi-", "The Mabinogion"), ("text-", "The old Welsh texts"),
          ("library-", "The Library: old books in full"), ("book-", "Books"), ("topic-", "Topics"), ("visit-", "Places to visit"),
          ("trail-", "Trails"), ("court-", "3D reconstructions"), ("pack-", "For teachers"), ("school-", "School trails")]


def _info(text):
    t = _TITLE.search(text)
    d = _DESC.search(text)
    title = html.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else ""
    for e in _ENDS:
        if title.endswith(e):
            title = title[: -len(e)]
    return title, html.unescape(d.group(1)).strip() if d else ""


_P = re.compile(r'<p\b([^>]*)>(.*?)</p>', re.S)


def _whole(desc, text):
    """A description cut off with "…" (search descriptions stop at 160 characters) is given whole for AI tools: the page's
    opening paragraph in full sentences, up to about 320 characters (site check, 7 Dec 2026)."""
    if not desc.endswith("…"):
        return desc
    main = text.split('<main id="main">', 1)[-1]
    for m in _P.finditer(main):
        if re.search(r'class="[^"]*(?:crumbs|byline|share|eyebrow|m-dates|pager|hero-credit|l-cy)', m.group(1)) or 'lang="cy"' in m.group(1):
            continue
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<span class="l-cy".*?</span>', "", m.group(2), flags=re.S)))).strip()
        t = re.sub(r"\[\[[^\]]*\]\]", "", t)
        if len(t) < 60:
            continue
        if len(t) <= 320:
            return t
        ends = [e.end() for e in re.finditer(r"[.!?](?=\s)", t[:320]) if e.end() >= 80]
        if ends:
            return t[:ends[-1]]
        break
    head = desc[:-1]
    ends = [e.end() for e in re.finditer(r"[.!?](?=\s)", head) if e.end() >= 40]
    return head[:ends[-1]] if ends else desc


def _line(base, name, text):
    title, desc = _info(text)
    desc = _whole(desc, text)
    if not title:
        return None
    url = base.rstrip("/") + ROUTES.url_for(name)
    title = title.replace("[", "(").replace("]", ")")
    return f"- [{title}]({url})" + (f": {desc}" if desc else "")


def _english(pages):
    """English reading pages (not the Cymraeg twins, the 404 or noindex pages), sorted by name."""
    return {n: t for n, t in sorted(pages.items())
            if n.endswith(".html") and not n.startswith("cy/") and isinstance(t, str) and "<main" in t
            and n not in ROUTES.STAY and 'name="robots" content="noindex' not in t}


def make(pages, base):
    """-> (llms.txt, llms-full.txt) as text."""
    en = _english(pages)
    head = INTRO.format(base=base)
    main = [x for x in (_line(base, n, en[n]) for n in MAIN if n in en) if x]
    reads = [x for x in (_line(base, n, t) for n, t in en.items() if n.startswith("story-")) if x]
    short = head + "\n## Main sections\n\n" + "\n".join(main) + "\n\n## Long reads\n\n" + "\n".join(reads)
    short += f"\n\n## Optional\n\n- [Every English page, with descriptions]({base}llms-full.txt)\n- [Sitemap]({base}sitemap.xml)\n"
    groups = {g: [] for _, g in GROUPS}
    groups["Other pages"] = []
    for n, t in en.items():
        line = _line(base, n, t)
        if line:
            g = next((g for pre, g in GROUPS if n.startswith(pre)), "Other pages")
            groups[g].append(line)
    full = head + "".join(f"\n## {g}\n\n" + "\n".join(rows) + "\n" for g, rows in groups.items() if rows)
    return short, full
