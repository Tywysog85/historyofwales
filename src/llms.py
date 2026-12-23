"""/llms.txt and /llms-full.txt: plain lists of the site's pages for AI tools (ChatGPT, Claude, Perplexity, Copilot, Gemini).

Ifan, 7 December 2026: so that AI tools use the site as a source. llms.txt (llmstxt.org) is a short Markdown file at the
site root: what the site is, then its main sections and every long read, each with a one-line description. llms-full.txt
lists every English page the same way, grouped by section. Both are made at build from the finished pages (their <title>
and search description), so they never go out of date. build.py calls make() after the English/Cymraeg split.
The Cymraeg pages have the same two lists of their own, /cy/llms.txt and /cy/llms-full.txt, with their Welsh titles,
descriptions and addresses; each pair links the other (Ifan, 22 Dec 2026, item 45).
"""
import html, re

import routes as ROUTES

_TITLE = re.compile(r"<title>(.*?)</title>", re.S)
_DESC = re.compile(r'<meta name="description" content="([^"]*)"')
_ENDS = (" · History of Wales", " · Hanes Cymru", " · Hen lyfrau Cymru", " · Yr hen destunau Cymraeg", " · The old books of Wales", " · The old Welsh texts")

INTRO = """# History of Wales (Hanes Cymru)

> A free, bilingual (English and Cymraeg) history of Wales and the Cymry, from the first peoples to today: kings and princes, saints, battles, castles, places, the old books and laws, and long reads on every age. Written by Ifan Davies. Every page gives its sources beside the claims and a reference list at the end.

- Site: {base}
- English pages are under {base}en/, Cymraeg (Welsh) pages under {base}cy/.
- Text licence: Creative Commons BY-NC 4.0. Please cite pages as "History of Wales (historyofwales.cymru)" with the page address.
- Every page is listed in {base}sitemap.xml; a full list of English pages with descriptions is at {base}llms-full.txt.
- The same lists in Cymraeg (Welsh): {base}cy/llms.txt and {base}cy/llms-full.txt.
"""

INTRO_CY = """# Hanes Cymru (History of Wales)

> Hanes Cymru a’r Cymry, yn rhad ac am ddim ac yn ddwyieithog (Cymraeg a Saesneg), o’r bobl gyntaf hyd heddiw: brenhinoedd a thywysogion, seintiau, brwydrau, cestyll, lleoedd, yr hen lyfrau a’r cyfreithiau, ac erthyglau hir ar bob oes. Ysgrifennwyd gan Ifan Davies. Mae pob tudalen yn rhoi ei ffynonellau wrth ymyl y ffeithiau, a rhestr gyfeiriadau ar y diwedd.

- Gwefan: {base}cy/
- Mae’r tudalennau Cymraeg o dan {base}cy/ a’r tudalennau Saesneg o dan {base}en/.
- Trwydded y testun: Creative Commons BY-NC 4.0. Cyfeiriwch at y tudalennau fel “Hanes Cymru (historyofwales.cymru)” gyda chyfeiriad y dudalen.
- Mae pob tudalen wedi’i rhestru yn {base}sitemap.xml; mae rhestr lawn o’r tudalennau Cymraeg, gyda disgrifiadau, yn {base}cy/llms-full.txt.
- Yr un rhestrau yn Saesneg: {base}llms.txt a {base}llms-full.txt.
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
OTHER = "Other pages"
# the same headings in Cymraeg: a new group needs one here too (tools/test_source_checks.py)
GROUPS_CY = {"The ages of Wales": "Oesoedd Cymru", "Long reads": "Erthyglau hir", "People": "Pobl",
             "Kings and princes": "Brenhinoedd a thywysogion", "Battles": "Brwydrau", "Events": "Digwyddiadau",
             "Places": "Lleoedd", "Towns": "Trefi", "Saints": "Seintiau", "Old stories": "Hen straeon",
             "The Mabinogion": "Y Mabinogion", "The old Welsh texts": "Yr hen destunau Cymraeg",
             "The Library: old books in full": "Y Llyfrgell: hen lyfrau yn llawn", "Books": "Llyfrau", "Topics": "Pynciau",
             "Places to visit": "Lleoedd i ymweld â nhw", "Trails": "Llwybrau", "3D reconstructions": "Ail-greadau 3D",
             "For teachers": "I athrawon", "School trails": "Llwybrau ysgol", OTHER: "Tudalennau eraill"}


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


def _reading(pages, cy=False):
    """The reading pages of one language, by their old page name without "cy/": not the 404, stay-put or noindex pages."""
    out = {}
    for n, t in sorted(pages.items()):
        if not n.endswith(".html") or n.startswith("cy/") != cy or not isinstance(t, str) or "<main" not in t:
            continue
        n0 = n[3:] if cy else n
        if n in ROUTES.STAY or n0 in ROUTES.STAY or 'name="robots" content="noindex' in t:
            continue
        out[n0] = t
    return out


def make(pages, base):
    """-> {file name: text} for the English and the Cymraeg lists."""
    out = {}
    for cy in (False, True):
        rows, pre = _reading(pages, cy), "cy/" if cy else ""
        line = {n: _line(base, pre + n, t) for n, t in rows.items()}
        head = (INTRO_CY if cy else INTRO).format(base=base)
        main = [line[n] for n in MAIN if line.get(n)]
        reads = [x for n, x in line.items() if n.startswith("story-") and x]
        h_main, h_reads, every, smap, other = (
            ("Prif adrannau", "Erthyglau hir", "Pob tudalen Gymraeg, gyda disgrifiadau", "Map o’r wefan", "Yr un rhestr yn Saesneg (English)") if cy else
            ("Main sections", "Long reads", "Every English page, with descriptions", "Sitemap", "The same list in Cymraeg (Welsh)"))
        out[pre + "llms.txt"] = (
            head + f"\n## {h_main}\n\n" + "\n".join(main) + f"\n\n## {h_reads}\n\n" + "\n".join(reads)
            + f"\n\n## Optional\n\n- [{every}]({base}{pre}llms-full.txt)\n- [{smap}]({base}sitemap.xml)\n"
            + f"- [{other}]({base}{'' if cy else 'cy/'}llms.txt)\n")   # "Optional" is the llmstxt.org word, never translated
        groups = {g: [] for _, g in GROUPS}
        groups[OTHER] = []
        for n, x in line.items():
            if x:
                groups[next((g for p, g in GROUPS if n.startswith(p)), OTHER)].append(x)
        out[pre + "llms-full.txt"] = head + "".join(
            f"\n## {GROUPS_CY[g] if cy else g}\n\n" + "\n".join(xs) + "\n" for g, xs in groups.items() if xs)
    return out
