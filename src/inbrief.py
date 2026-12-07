""""In Brief" boxes: two or three plain sentences with the key dates and names near the top of a page, plus hidden
schema.org labels (who, when, where, sources) that AI tools and search engines read (Ifan, 7 Dec 2026).

PREVIEW on one page only (person-owain-glyndwr.html) until Ifan says yes to more. The story text and the hero and
intro wording stay exactly as they are (they are Ifan's own); the box goes just above "What the labels mean".
build.py calls add(name, text) on every page before the English/Cymraeg split, and ld(name, text) after it.
"""
import html, json, re

# page -> dict(en, cy: the In Brief sentences; about: who, when, where for the hidden labels)
BRIEF = {
    "person-owain-glyndwr.html": dict(
        en="Owain Glyndŵr (c. 1359–c. 1415), heir of the royal houses of Powys and Deheubarth, was proclaimed Prince of Wales in "
           "September 1400 and led the greatest rising for the freedom of Wales since Llywelyn ap Gruffudd. By 1404 he held almost "
           "the whole country: he took Harlech and Aberystwyth, held a parliament at Machynlleth and made a treaty with France. "
           "In the Pennal Letter of 31 March 1406 he set out plans for an independent Welsh Church and two universities, and he was "
           "never captured or betrayed.",
        cy="Cyhoeddwyd Owain Glyndŵr (tua 1359–tua 1415), etifedd tai brenhinol Powys a Deheubarth, yn Dywysog Cymru ym mis Medi "
           "1400, ac arweiniodd y gwrthryfel mwyaf dros ryddid Cymru ers dyddiau Llywelyn ap Gruffudd. Erbyn 1404 roedd yn dal bron "
           "y wlad gyfan: cipiodd Harlech ac Aberystwyth, cynhaliodd senedd ym Machynlleth a gwnaeth gytundeb â Ffrainc. Yn Llythyr "
           "Pennal, 31 Mawrth 1406, cynlluniodd Eglwys Gymreig annibynnol a dwy brifysgol, ac ni chafodd ei ddal na’i fradychu erioed.",
        about=dict(alternateName=["Owain ap Gruffudd", "Owain Glyn Dŵr"], jobTitle="Prince of Wales",
                   homeLocation=["Sycharth", "Glyndyfrdwy"],
                   events=[("Proclaimed Prince of Wales", "1400-09", "Glyndyfrdwy"),
                           ("The parliament at Machynlleth", "1404-06", "Machynlleth"),
                           ("The Pennal Letter", "1406-03-31", "Pennal")])),
}

CSS = """.in-brief{background:var(--slate);border:1px solid var(--edge);border-left:4px solid var(--red);border-radius:12px;padding:1rem 1.2rem;margin:0 0 1.4rem}
.in-brief .eyebrow{margin:0 0 .35rem}
.in-brief p.ib-txt{margin:0;font-size:1.05rem;line-height:1.6}
"""

_AT = '<details class="evi-what">'
SHOW = False   # the visible box stays off the live site until Ifan OKs the preview (7 Dec 2026); the hidden labels go live now


def add(name, text):
    """Puts the In Brief box on the page, just above "What the labels mean" (or after the hero if that is missing)."""
    b = BRIEF.get(name) if SHOW else None
    if not b or 'class="in-brief"' in text:
        return text
    box = ('<aside class="in-brief" aria-label="In brief"><p class="eyebrow"><span class="l-en" lang="en">In Brief</span>'
           '<span class="l-cy" lang="cy">Yn Gryno</span></p>'
           f'<p class="ib-txt"><span class="l-en" lang="en">{html.escape(b["en"], False)}</span>'
           f'<span class="l-cy" lang="cy">{html.escape(b["cy"], False)}</span></p></aside>')
    if _AT in text:
        return text.replace(_AT, box + _AT, 1)
    i = text.find("</header>")
    return text if i < 0 else text[:i + 9] + '<section><div class="wrap">' + box + "</div></section>" + text[i + 9:]


_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
_REFS = re.compile(r'<section class="tight page-refs".*?</section>', re.S)
_LI = re.compile(r"<li\b[^>]*>(.*?)</li>", re.S)


def _sources(text):
    """The page's own reference list, as plain lines (at most 40)."""
    m = _REFS.search(text)
    out = []
    for li in _LI.findall(m.group(0) if m else ""):
        li = re.sub(r'<a\b[^>]*class="[^"]*\b(bs|buy)[^"]*".*?</a>', "", li, flags=re.S)
        s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", li)))
        s = re.sub(r"Buy on Bookshop\.org\s*→|↗", "", s)
        s = re.sub(r"\s+([,.;:)])", r"\1", re.sub(r"\s+", " ", s)).strip(" ·")
        if s and s not in out:
            out.append(s[:300])
    return out[:40]


def ld(name, text):
    """Adds the hidden labels to the page's structured data: the In Brief as the page's abstract, who/when/where, and
    the sources. name is the page name after the split ('cy/...' for the Cymraeg twin)."""
    cy = name.startswith("cy/")
    b = BRIEF.get(name[3:] if cy else name)
    m = _LD.search(text) if b else None
    if not m:
        return text
    try:
        data = json.loads(m.group(2))
    except ValueError:
        return text
    graph = data.get("@graph") or []
    if not graph:
        return text
    main = graph[0]
    a = b["about"]
    main["abstract"] = b["cy" if cy else "en"]
    if main.get("@type") == "Person":
        main.setdefault("alternateName", a["alternateName"])
        main.setdefault("jobTitle", a["jobTitle"])
        main.setdefault("homeLocation", [{"@type": "Place", "name": p, "address": {"@type": "PostalAddress", "addressCountry": "GB-WLS"}} for p in a["homeLocation"]])
        main["subjectOf"] = [{"@type": "Event", "name": e, "startDate": d, "location": {"@type": "Place", "name": p}} for e, d, p in a["events"]]
    src = _sources(text)
    if src:
        main["citation"] = src
    new = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return text[:m.start(2)] + new + text[m.end(2):]
