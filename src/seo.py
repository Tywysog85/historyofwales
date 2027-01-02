"""Search engine extras, added to every page automatically by build.py.

Nothing here needs filling in by hand. Any page made with page() in build.py gets:
  * a tidy title and description (shortened if Google would cut them off),
  * structured data (JSON-LD) that tells Google what the page is: the page's own
    data (Person, Place, Article...) plus the site name and a breadcrumb trail,
    read from the "History of Wales / Legends" crumbs shown at the top of the page,
  * an entry in the sitemap (sitemap.xml is an index of sitemap-people.xml, sitemap-places.xml...) with the date the page last really changed, and its pictures.

The home page also says, in structured data, that the site is called
"History of Wales" (Hanes Cymru), so Google can show that name in results.
"""
import hashlib, html, json, os, re, time, urllib.request, datetime

SITE_EN = "History of Wales"
SITE_CY = "Hanes Cymru"
SUFFIX = " · History of Wales"
INDEXNOW_KEY = "0f018dbe52162810deccbb68ce860fd8"   # public by design: the key file sits at the site root
# Search engines' "prove this site is yours" codes, added as <meta name="..." content="..."> to every page.
# To add one: paste the code the search engine shows (only the part inside content="...") after its name.
SITE_VERIFY = {
    "yandex-verification": "3e8cc9c1dbdb13bf",   # Yandex Webmaster (webmaster.yandex.com); verified by the file src/static/yandex_3e8cc9c1dbdb13bf.html too
}
LASTMOD_FILE = "seo-lastmod.json"                    # page -> [content fingerprint, date it last changed]
AUTHOR = None   # the author's name (set by build.py from src/about.py); None: articles are credited to the site


def verify_tags():
    return "".join(f'<meta name="{k}" content="{html.escape(v)}">\n' for k, v in SITE_VERIFY.items() if v.strip())


def _strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


# Hub pages get titles in the words people type into Google ("Welsh history timeline", "Welsh legends").
# The page itself is unchanged; only the title in the browser tab and in search results.
TITLES = {
    # one chapter in two old histories: the title says which book (titles check, 24 Nov 2026)
    "library-historie-cambria-dafydd-ab-owain.html": "Dafydd ab Owain and Young Llywelyn (Historie of Cambria)",
    "library-wynne-history-wales-dafydd-ab-owain.html": "Dafydd ab Owain and Young Llywelyn (William Wynne, 1697)",
    "library-historie-cambria-llywelyn-ab-iorwerth.html": "Llywelyn the Great (The Historie of Cambria, 1584)",
    "library-wynne-history-wales-llywelyn-ab-iorwerth.html": "Llywelyn the Great (William Wynne’s History of Wales, 1697)",
    "timeline.html": "Welsh history timeline: 230,000 BC to today",
    "quiz.html": "Welsh history quiz",
    "people.html": "Famous Welsh people from every age",
    "map.html": "Map of Welsh history: historic places and kingdoms",
    "play.html": "Welsh history games and quizzes",
    "daily.html": "Daily Welsh history challenge",
    "stories.html": "Long reads on Welsh history",
    "legends.html": "Welsh legends, myths and folk stories",
    "trails.html": "Welsh history trails",
    "gallery.html": "Pictures of Welsh history: the gallery",
    "teachers.html": "Welsh history for teachers and schools",
    "names.html": "Welsh surnames and what they mean",
    "family-history.html": "Welsh family history: surnames, ap and ferch, and tracing your Welsh ancestors",
    "symbols.html": "Welsh symbols and traditions",
    "map-game.html": "Where in Wales? A Welsh history map game",
    "era-ancient.html": "The Stone Age in Wales (230,000–2500 BC)",
    "era-britons.html": "Bronze Age and Iron Age Wales: the Britons and the hillforts (2500 BC–AD 48)",
    "era-roman.html": "Roman Wales (AD 48–410)",
    "era-saints.html": "The Age of Saints in Wales (410–800)",
    "era-kings.html": "The Age of Kings in Wales (800–1100)",
    "era-medieval.html": "The Age of the Welsh Princes (1100–1282)",
    "era-glyndwr.html": "Owain Glyndŵr’s Wales: conquest, risings and poets (1282–1485)",
    "era-tudor.html": "Tudor and Stuart Wales (1485–1700)",
    "era-revival.html": "Wales in the 1700s: the Methodist revival, circulating schools and eisteddfod (1700–1800)",
    "era-industrial.html": "Industrial Wales (1800–1914)",
    "era-modern.html": "Twentieth-century Wales (1914–1997)",
    "era-today.html": "Wales today: devolution and the Senedd (1997–today)",
    # the pages Google showed most in the week to 22 Nov 2026 (notes/searchconsole-latest.json), in the words people searched
    "event-tonypandy-riots.html": "Tonypandy riots 1910: Rhondda miners, police and troops",
    "town-port-eynon.html": "Port Eynon (Porth Einon), Gower: history and name",
    "town-milford-haven.html": "Milford Haven (Aberdaugleddau): history and name",
    "event-the-welsh-tract.html": "The Welsh Tract, Pennsylvania (1682): Welsh Quakers in America",
    "story-longbow.html": "The Welsh longbow: the bow of Gwent that won Crécy and Agincourt",
    "event-the-britannia-bridge.html": "The Britannia Bridge over the Menai Strait (1850)",
    "event-owain-gwynedd-dies.html": "Owain Gwynedd dies (1170): king and Prince of the Welsh",
    "place-chirk.html": "Chirk Castle (Castell y Waun): history of the border castle",
    "legend-dragons.html": "The red dragon and the white: how Wales got its dragon",
    "place-stadiwm.html": "Principality Stadium, Cardiff: the national stadium of Wales",
    # five englynion with one long name: the search title gives each poem's own words (site check, 23 Nov 2026)
    "text-pb-maredudd-aestromrut.html": "Y Prydydd Bychan to Maredudd ab Owain: the red shield",
    "text-pb-maredudd-prut.html": "Y Prydydd Bychan to Maredudd ab Owain: the pillar of the Welsh",
    "text-pb-maredudd-oesuyrr.html": "Y Prydydd Bychan to Maredudd ab Owain: the wisdom of Uthr’s son",
    "text-pb-maredudd-gwalch.html": "Y Prydydd Bychan to Maredudd ab Owain: the hawk of Tewdwr’s line",
    "text-pb-maredudd-fragment.html": "Y Prydydd Bychan to Maredudd ab Owain: a fragment",
}
DESCS = {   # hand-written search descriptions for the same pages (under 160 characters)
    "battle-the-second-battle-of-badon.html": "The Welsh Annals for AD 665 record the Saxons’ first Easter, the second battle of Badon and the death of Morgan.",
    "event-tonypandy-riots.html": "In November 1910 striking miners of the Rhondda clashed with police at Tonypandy, and troops were sent into the valleys. The story of the riots.",
    "town-port-eynon.html": "Port Eynon on the south coast of Gower: a village of oyster fishermen, mariners and quarrymen, near Paviland Cave and the Red Lady of Paviland.",
    "town-bridgend.html": "Bridgend, Pen-y-bont ar Ogwr, the end of the bridge on the Ogmore: a market town since the sixteenth century, between the castles of Newcastle and Coity.",
    "event-the-britannia-bridge.html": "Robert Stephenson’s tubular iron bridge of 1850 carried the railway across the Menai Strait to Môn. How it was built, and what became of it.",
    "legend-dragons.html": "Why King Gwrtheyrn’s tower on Dinas Emrys kept falling down, the two dragons found beneath it, and how the red dragon became the dragon of Wales.",
}


# Welsh search titles and descriptions for a page's cy/ twin: page(..., cy=(title, desc)) fills it, welshpages.split() reads it.
# Without one the Welsh page takes its h1 and its lede (titles sweep, 23 Nov 2026).
CY = {}
TITLES_CY = {
    "castles.html": "Cestyll Cymru: map o bob castell yng Nghymru",
    "event-owain-gwynedd-dies.html": "Marw Owain Gwynedd (1170): brenin a Thywysog y Cymry",
    "town-port-eynon.html": "Porth Einon (Port Eynon), Gŵyr: hanes a’r enw",
    "place-chirk.html": "Castell y Waun (Chirk): hanes y castell ar y ffin",
    "legend-dragons.html": "Y ddraig goch a’r ddraig wen: sut cafodd Cymru ei draig",
    # one chapter in two old histories: the title says which book (site check, 23 Nov 2026)
    "library-historie-cambria-dafydd-ab-owain.html": "Dafydd ab Owain a Llywelyn ab Iorwerth (Historie of Cambria, 1584)",
    "library-wynne-history-wales-dafydd-ab-owain.html": "Dafydd ab Owain a Llywelyn ab Iorwerth (William Wynne, 1697)",
    # two pages with one Welsh title: the poet or the kind of page says which (titles check, 24 Nov 2026)
    "text-meilyr-gruffudd.html": "Marwnad Gruffudd ap Cynan gan Feilyr Brydydd",
    "text-prydydd-moch-marwnad-gruffudd.html": "Marwnad Gruffudd ap Cynan gan Brydydd y Moch",
    "text-pb-maredudd-aestromrut.html": "‘Maredut aestromrut’: englynion y Prydydd Bychan i Faredudd",
    "text-pb-maredudd-gwalch.html": "‘Gwalch o lin dewdwr’: englynion y Prydydd Bychan i Faredudd",
    "books-and-authors-law.html": "Llyfrau ac awduron: Cyfreithiau Hywel Dda",
    "timeline.html": "Llinell amser hanes Cymru: 230,000 CC hyd heddiw",
    "people.html": "Pobl enwog Cymru o bob oes",
    "map.html": "Map hanes Cymru: safleoedd hanesyddol a theyrnasoedd",
    "legends.html": "Chwedlau Cymru: Arthur, y Mabinogi a mwy",
    "stories.html": "Ysgrifau hir ar hanes Cymru",
    "quiz.html": "Cwis hanes Cymru",
    "teachers.html": "Hanes Cymru i athrawon ac ysgolion",
    "names.html": "Cyfenwau Cymreig a’u hystyr",
}


# Pages Google shows, retitled to be clicked (Ifan, 23 Nov 2026): src/seo_gsc.py wins over the entries above.
from seo_gsc import T as _T, D as _D, TC as _TC, DC as DESCS_CY
import titlecase as TC   # name_words: ferch, ap, ab stay small in titles
TITLES.update(_T); DESCS.update(_D); TITLES_CY.update(_TC)

# First words of a "what they are known for" line that keep their capital after the name and a colon.
_KEEP_CAP = set("""Alfred’s Arthur’s Augusta British Briton Cadog Cadog’s Cadwaladr Conwy’s Dracula Dracula’r Edward Falklands Germanus Garmon
Gwerthefyr Hywel I International Jemima Lawrence Llanddowror Llywelyn Lynn Merv Alfie, MP AS Nobel Nye Olympic Paralympic Oscar Owain Plaid Q Rhodri
Richard Ryan Sparky Telecoms Tiger Victoria Vortimer Wales’s Welsh Welsh-speaking Woosie Shakespeare Grande Merthyr Total Top Bardd
King King, Queen Prince Princess Saint Lady Lord Earl Archbishop Emperor Empress Brenin Brenin, Brenhines Tywysog Tywysoges Sant Santes
Arglwydd Arglwyddes Iarll Archesgob Ymerawdwr Ymerodres Nawddsant Nawddsantes""".split())


def with_role(name, role, suffix, limit=65):
    """'Edward Lhuyd: naturalist and linguist · History of Wales' when it fits, so a search result says who they were.
    Too long with the ending: without it; too long even then: the name alone, as before (titles sweep, 23 Nov 2026)."""
    role = re.sub(r"\s+", " ", role or "").strip().rstrip(".")
    if not role or role.lower().startswith(name.lower()) or len(role) < 4:
        return name + suffix
    first = role.split(" ", 1)[0]
    if first in ("Of", "From", "O", "O’r"):   # "Thomas Charles of Bala"
        t = f"{name} {role[0].lower()}{role[1:]}"
        return t + suffix if len(t + suffix) <= limit else (t if len(t) <= limit else name + suffix)
    if first in ("Who", "To", "Those", "Roeddwn"):
        return name + suffix
    if first not in _KEEP_CAP and not (first.isupper() and len(first) > 1) and first not in name.split():   # "Colin Jones: Jones the Punch"
        role = role[0].lower() + role[1:]
    t = f"{name}: {role}"
    if len(t + suffix) <= limit:
        return t + suffix
    return t if len(t) <= limit else name + suffix


def title_for(path, title):
    """The page's search title: a better-worded one for hub pages, otherwise the page's own."""
    if path in TITLES:
        return TITLES[path] + SUFFIX
    return title


ENDINGS = (SUFFIX, " · Hanes Cymru", " · The old books of Wales", " · Hen lyfrau Cymru", " · The old Welsh texts", " · Hen destunau Cymru")


def tidy_title(title, limit=65):
    """Google shows about 60 characters. Long titles lose the ' · History of Wales' (or ' · Hanes Cymru') ending first.
    One still too long is cut at its last natural break (a comma, a colon or "and") that fits, so the long reads'
    titles read whole in search results: "The Welsh Not: how they tried to wipe out our language"."""
    title = TC.name_words(title.strip())   # ferch, ap, ab stay small in titles (src/titlecase.py)
    for end in ENDINGS:   # in this order, so "… · The old books of Wales · History of Wales" can lose both
        if len(title) > min(limit, 60) and title.endswith(end):   # the ending goes past 60 (outside review, 25 Nov 2026)
            title = title[: -len(end)]
    if len(title) > limit + 1:
        cuts = [m.start() for m in re.finditer(r"(?:, |: | and )(?=[a-zà-ÿŵŷ’])| \(| – ", title) if 20 <= m.start() <= limit and _closed(title[: m.start()])]  # not inside a list of names, brackets or quotes
        if cuts:
            title = title[: max(cuts)]
    if limit + 1 < len(title) <= 80:   # a little long, but whole: better than cut mid-name (site review, 4 Dec 2026)
        return title
    if len(title) > limit + 1:   # a colon or dash before a capital is a whole phrase too ("Hywel Dda and the Laws of Wales: Welsh …")
        cuts = [m.start() for m in re.finditer(r": | – | — ", title) if 20 <= m.start() <= limit and _closed(title[: m.start()])]
        if cuts:
            title = title[: max(cuts)]
    if len(title) > limit + 1 and len(title) <= 100:   # still no break: a whole title, never one cut mid-name (site review, 4 Dec 2026)
        return title
    if len(title) > limit + 1:   # no natural break: cut at a word (fourth audit, 19 Nov 2026: library titles ran to 201 characters)
        title = title[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:–—-·(")
        while not _closed(title) and " " in title:   # never end inside ‘…’ or (…): go back to before it opened (titles check, 24 Nov 2026)
            i = max(title.rfind("‘"), title.rfind("("), title.rfind("“"))
            title = title[:i].rstrip(" ,;:–—-·(") if i > 10 else title.rsplit(" ", 1)[0]
        title += "…"
    return title


def _closed(t):
    return t.count("(") <= t.count(")") and t.count("‘") <= t.count("’") - len(re.findall(r"\w’\w", t)) and t.count("“") <= t.count("”")


def tidy_desc(desc, limit=160):
    """Google shows about 155-160 characters of a description; cut at a word, not mid-word."""
    desc = re.sub(r"\s+", " ", desc or "").strip()
    if len(desc) <= limit:
        return desc
    # whole sentences read better in Google than a line cut off with "…" (titles sweep, 23 Nov 2026)
    ends = [m.end() for m in re.finditer(r"[.!?’”)](?= [A-ZÀ-ÝŴŶ‘“(0-9])", desc[:limit]) if m.end() >= 90]
    if ends and desc[ends[-1] - 1] in ".!?’”)" and not re.search(r"\b(?:c|St|Mr|Dr|No|ap|ab)\.$|\b[A-Z]\.$", desc[: ends[-1]]):
        return desc[: ends[-1]]
    cut = desc[: limit - 1]
    cut = cut[: cut.rfind(" ")] if " " in cut else cut
    return cut.rstrip(" ,;:–—-") + "…"


_DESC_META = re.compile(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)(")')


def retidy_descs(page, limit=160):
    """Cut every search and share description in a finished page back to the limit, counting the decoded characters.
    The place-name and Cymraeg rules run after tidy_desc and can lengthen a line ("Môn" becomes "Anglesey"); 11 English
    descriptions reached 161 to 164 characters that way (audit, 14 Dec 2026)."""
    import html as H
    head_end = page.find("</head>")
    if head_end < 0:
        return page
    def fix(m):
        d = H.unescape(m.group(2))
        if len(d) <= limit:
            return m.group(0)
        return m.group(1) + H.escape(tidy_desc(d, limit), quote=True).replace("&#x27;", "'") + m.group(3)
    return _DESC_META.sub(fix, page[:head_end]) + page[head_end:]


# The site's own text is shared under Creative Commons BY-NC 4.0 (see footer() in build.py); photos keep their own licences.
LICENSE = "https://creativecommons.org/licenses/by-nc/4.0/"


# The site's own Wikidata item, made by Ifan on 14 Dec 2026
WIKIDATA = "https://www.wikidata.org/wiki/Q142571585"


def website_ld(base):
    return {"@type": "WebSite", "@id": base + "#website", "name": SITE_EN, "alternateName": [SITE_CY, "historyofwales.cymru"],
            "url": base, "inLanguage": ["en-GB", "cy"],
            "description": "Welsh history from the first people to the present day, in English and Cymraeg.",
            "publisher": {"@id": base + "#org"}, "license": LICENSE, "sameAs": [WIKIDATA]}


def org_ld(base):
    return {"@type": "Organization", "@id": base + "#org", "name": SITE_EN, "alternateName": SITE_CY, "url": base,
            "logo": {"@type": "ImageObject", "url": base + "icon-512.png", "width": 512, "height": 512},
            "sameAs": [WIKIDATA, "https://www.patreon.com/cw/historyofwales", "https://ko-fi.com/historyofwales"]}


def home_ld(base):
    return {"@context": "https://schema.org", "@graph": [website_ld(base), org_ld(base),
            {"@type": "WebPage", "@id": base + "#webpage", "url": base, "name": "History of Wales · Hanes Cymru",
             "isPartOf": {"@id": base + "#website"}, "about": {"@type": "Country", "name": "Wales", "alternateName": "Cymru",
                                                               "sameAs": "https://en.wikipedia.org/wiki/Wales"},
             "inLanguage": ["en-GB", "cy"], "primaryImageOfPage": {"@type": "ImageObject", "url": base + "cards/index.jpg"}, "license": LICENSE}]}


def _crumbs(base, path, main_html, title):
    """The breadcrumb trail already shown on the page (<p class="crumbs">), as structured data."""
    m = re.search(r'<p class="crumbs">(.*?)</p>', main_html, re.S)
    items = []
    if m:
        for href, inner in re.findall(r'<a href="([^"]+)">(.*?)</a>', m.group(1), re.S):
            en = re.search(r'class="l-en[^"]*" lang="en">(.*?)</span>', inner, re.S)
            name = _strip(en.group(1) if en else inner)
            url = base if href in ("index.html", "./", "") else base + href
            if name and "#" not in href:
                items.append((name, url))
    if not items or items[0][1] != base:
        items.insert(0, (SITE_EN, base))
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", main_html, re.S)
    here = None
    if h1:
        en = re.search(r'class="l-en[^"]*" lang="en">(.*?)</span>', h1.group(1), re.S)
        here = _strip(en.group(1) if en else h1.group(1))
    here = here or (title[: -len(SUFFIX)] if title.endswith(SUFFIX) else title)
    items.append((here, base + path))
    seen, out = set(), []
    for n, u in items:
        if u not in seen:
            seen.add(u)
            out.append((n, u))
    if len(out) < 2:
        return None
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(out)]}


def first_image(base, main_html):
    """The page's main picture: the first content picture that has a description (alt text)."""
    for tag in re.findall(r"<img\b[^>]*>", main_html):
        src = re.search(r'\ssrc="([^"]+)"', tag)
        alt = re.search(r'\salt="([^"]+)"', tag)
        if src and alt and not src.group(1).startswith(("http", "data:")):
            return base + src.group(1)
    return None


def author_ld(base):
    if not AUTHOR:
        return {"@id": base + "#org"}
    return {"@type": "Person", "@id": base + "#author", "name": AUTHOR, "url": base + "about.html"}


QUIZ_PAGES = ("quiz.html", "weekly-quiz.html", "daily.html", "laws-quiz.html")


def page_ld(base, path, title, desc, og_type, ld, main_html, card=None, published=None):
    """Structured data for one page: its own data, filled out, plus the site and the breadcrumb trail."""
    url = base + path
    title = title_for(path, title)
    if ld and "@graph" not in ld:
        main = {k: v for k, v in ld.items() if k != "@context"}
    else:
        kind = {"article": "Article", "profile": "ProfilePage", "place": "WebPage"}.get(og_type, "WebPage")
        if path in ("play.html", "gallery.html", "stories.html", "legends.html", "trails.html", "whatsnew.html"):
            kind = "CollectionPage" if kind == "WebPage" else kind
        main = {"@type": kind, ("headline" if kind == "Article" else "name"): title[: -len(SUFFIX)] if title.endswith(SUFFIX) else title}
        if path in QUIZ_PAGES:   # the games are quizzes: schema.org Quiz (review, 4 Dec 2026)
            main["@type"] = "Quiz"
            main.update({"about": {"@type": "Thing", "name": "History of Wales"}, "educationalUse": "self-assessment",
                         "learningResourceType": "Quiz", "isAccessibleForFree": True})
    main.setdefault("description", desc)
    main.setdefault("url", url)
    main.setdefault("inLanguage", ["en-GB", "cy"])
    main["dateModified"] = "@@LM@@"   # build.py puts in the date the page last really changed (sitemap() below)
    if published:
        main.setdefault("datePublished", published)
    img = first_image(base, main_html) or (base + card if card else None)
    if img:
        main.setdefault("image", img)
    if main.get("@type") in ("Article",):
        main.setdefault("mainEntityOfPage", url)
        main.setdefault("author", author_ld(base))
        main.setdefault("publisher", {"@id": base + "#org"})
        main["isPartOf"] = {"@id": base + "#website"}
    elif main.get("@type") in ("WebPage", "CollectionPage", "ProfilePage", "Map", "AboutPage", "Quiz"):
        main["isPartOf"] = {"@id": base + "#website"}
        if AUTHOR:
            main.setdefault("author", author_ld(base))
    else:  # a Person, a Place...: say which page of ours is about them, and who wrote it and when (Ifan, 7 Dec 2026)
        page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": main.get("name") or title,
                "isPartOf": {"@id": base + "#website"}, "inLanguage": main.get("inLanguage", ["en-GB", "cy"]),
                "dateModified": "@@LM@@", "license": LICENSE}
        if published:
            page["datePublished"] = published
        if AUTHOR:
            page["author"] = author_ld(base)
        main.setdefault("mainEntityOfPage", {"@id": url + "#page"} if "mainEntityOfPage" not in main else main["mainEntityOfPage"])
    if main.get("@type") in ("Article", "WebPage", "CollectionPage", "ProfilePage", "Map", "Quiz"):
        main.setdefault("license", LICENSE)
    graph = [main, website_ld(base), org_ld(base)]
    if main.get("mainEntityOfPage") == {"@id": url + "#page"}:
        page["mainEntity"] = {"@id": url + "#main"}
        main.setdefault("@id", url + "#main")
        graph.insert(1, page)
    bc = _crumbs(base, path, main_html, title)
    if bc:
        graph.append(bc)
    return {"@context": "https://schema.org", "@graph": graph}


def _no_echo(o):
    """Drops an alternateName that only repeats the name (outside review, 24 Nov 2026)."""
    if isinstance(o, dict):
        return {k: _no_echo(v) for k, v in o.items() if not (k == "alternateName" and v == o.get("name"))}
    if isinstance(o, list):
        return [_no_echo(v) for v in o]
    return o


def ld_script(obj):
    obj = _no_echo(obj)
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{s}</script>'


# ---------- sitemap with real "last changed" dates ----------
def _fingerprint(doc):
    """What a reader sees: the <main> part (or the body), without the scripts. Menus and styles don't count."""
    m = re.search(r"<main\b.*?</main>", doc, re.S) or re.search(r"<body\b.*?</body>", doc, re.S)
    s = m.group(0) if m else doc
    s = re.sub(r"<script\b.*?</script>", "", s, flags=re.S)
    s = re.sub(r"<!--pi-->.*?<!--/pi-->", "", s, flags=re.S)       # the author and date lines (src/about.py)
    s = re.sub(r' <span class="new-tag">.*?</span></span>', "", s)  # "New" badges come off by themselves after two weeks
    s = re.sub(r"\?v=[0-9a-f]+", "", s)
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:16]


FP_VERSION = 4   # the third item of each seo-lastmod.json row: 4 = _fingerprint4, 3 = _fingerprint3, 2 = _fingerprint2, none = _fingerprint


def _fingerprint2(doc):
    """Only the words and the pictures a reader sees in <main>, so the date moves on only when they change
    (outside review, 24 Nov 2026): not for a new class or layout, not for a heading put into Title Case
    (src/titlecase.py), not for the picture-credit strip. Letter case and spacing are ignored."""
    m = re.search(r"<main\b.*?</main>", doc, re.S) or re.search(r"<body\b.*?</body>", doc, re.S)
    s = m.group(0) if m else doc
    for pat in (r"<script\b.*?</script>", r"<style\b.*?</style>", r"<!--pi-->.*?<!--/pi-->",
                r' <span class="new-tag">.*?</span></span>', r'<section class="tight pic-cr">.*?</section>',
                r'<nav class="toc page-toc".*?</nav>'):   # the contents list only repeats the headings
        s = re.sub(pat, "", s, flags=re.S)
    pics = " ".join(re.sub(r"\?.*$", "", x) for x in re.findall(r'<img\b[^>]*?\ssrc="([^"]+)"', s))
    words = re.sub(r"<[^>]+>", " ", s)
    words = re.sub(r"\s+", " ", html.unescape(words)).strip().lower()
    return hashlib.sha1((words + "\n" + pics).encode("utf-8")).hexdigest()[:16]


def _drop_blocks(s, tag, cls):
    """Remove every <tag class="cls"> (that exact class list) with all it holds, counting nested tags of the same kind."""
    opener = re.compile(rf'<{tag}\s+class="{cls}"[^>]*>')
    any_tag = re.compile(rf"<(/?){tag}\b[^>]*>")
    while True:
        m = opener.search(s)
        if not m:
            return s
        depth, end = 0, len(s)
        for t in any_tag.finditer(s, m.start()):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                end = t.end()
                break
        s = s[:m.start()] + s[end:]


def _fingerprint3(doc):
    """As _fingerprint2, without the rows of links to other pages (Read Next, Nearby, Before and After, the pager, the
    People of the Text: <section class="tight">), the byline box and the book-shop card. Those change whenever any
    page is added, so before this nearly every page's "last changed" date moved every day and Google stopped trusting
    the sitemap dates (Search Console, 30 Nov 2026). Now the date moves only when the page's own words change."""
    m = re.search(r"<main\b.*?</main>", doc, re.S)
    s = m.group(0) if m else doc
    s = _drop_blocks(s, "section", "tight")
    s = _drop_blocks(s, "section", "pinfo")
    s = _drop_blocks(s, "div", "buy-books")
    s = _drop_blocks(s, "span", "by-top")   # "By ... · Updated ..." at the top (src/about.py top_byline): not the page's words
    # which copy of a book a source link opens (volume links, "second edition, 1912" for "1911"): notes on the source, not
    # new history, so 3,000 pages do not all say "Updated 23 December" for it (src/booklinks.py, 23 Dec 2026)
    s = _drop_blocks(s, "span", "ref-n ref-vols")
    s = s.replace("second edition, 1912", "1911").replace("ail argraffiad, 1912", "1911")
    s = re.sub(r"(Lloyd[^<]{0,40}?)1912", r"\g<1>1911", s)   # the name on its source button
    s = re.sub(r'(<span class="ref-d">\()<span class="l-(?:en|cy)" lang="(?:en|cy)">([^<]*(?:second edition|ail argraffiad)[^<]*)</span>\)', r"\1\2)", s)
    return _fingerprint2(s)


# The short sections that only point to other pages. They change whenever any page is added, so they never move a date.
# Every other section counts, whatever its class (Ifan's list, 23 Dec 2026: "The Story" on the Archives page, 5,000 words,
# the Six Stops of the school trails and the pupils' sheets were left out because they share class="tight").
LINK_SECTIONS = {h.lower() for h in (
    "Read Next on This Subject|Lived at the Same Time|Historic Places Nearby|The Full Story|Around Here|Before and After|The People|"
    "People of the Text|People of the Tale|People of the Book|People of the Mabinogi|Where It Happened|Battles Before and After|"
    "Places to Visit|On the Timeline|Collect the Set|Collect the Sets|Towns Nearby|Castles Nearby|Read the Long Read|"
    "Battles Fought Nearby|Battles Fought Here|Battles and Documents of the Time|Read More on This Site|Battles|What Happened Here|"
    "Towns in This Story|Also in This Age|The Wider Story on the Timeline|Nearby, in 3D|Arthur’s Circle|"
    "Gwŷr y Gogledd, the Men of the North|Contents|People|Timeline|Kings and Princes of Wales|Writers Who Recorded Early Wales|"
    "More Topic Guides|More to See Nearby|More Days Out|Documents, Battles and Places|"
    "Darllen nesaf ar y pwnc hwn|Yn fyw yr un pryd|Lleoedd hanesyddol gerllaw|Y stori lawn|O amgylch y lle|Cyn ac wedyn|Y bobl|"
    "Pobl y testun|Pobl y chwedl|Pobl y llyfr|Pobl y Mabinogi|Lle digwyddodd|Brwydrau cyn ac wedyn|Lleoedd i ymweld â nhw|"
    "Ar y llinell amser|Casglwch y set|Casglwch y setiau|Trefi gerllaw|Cestyll gerllaw|Darllen yr erthygl|Brwydrau gerllaw|"
    "Brwydrau a ymladdwyd yma|Brwydrau a dogfennau’r cyfnod|Darllen mwy ar y wefan hon|Brwydrau|Beth ddigwyddodd yma|"
    "Trefi yn y stori hon|Hefyd yn yr oes hon|Yr hanes ehangach ar y llinell amser|Gerllaw, mewn 3D|Cylch Arthur|Gwŷr y Gogledd|"
    "Cynnwys|Pobl|Llinell amser|Brenhinoedd a thywysogion Cymru|Awduron a gofnododd Gymru gynnar|Rhagor o ganllawiau pwnc|"
    "Mwy i’w weld gerllaw|Mwy o ddiwrnodau allan|Dogfennau, brwydrau a lleoedd").split("|")}
_LINK_SRC = re.compile(r'<a\b[^>]*?\shref="(https?://[^"]+)"')
_NOT_SRC = re.compile(r"https?://(?:[\w.-]*historyofwales[\w.-]*|commons\.wikimedia\.org|(?:uk\.)?bookshop\.org|localhost|127\.0\.0\.1)(?=[/:?#]|$)")


def _link_section(block):
    """True for a tight section that only points to other pages (or to one letter of the picture-credit lists)."""
    m = re.search(r"<h[2-4]\b[^>]*>(.*?)</h[2-4]>", block, re.S)
    if not m:
        return 'class="pager' in block or 'class="share' in block
    langs = re.findall(r'<span class="l-(?:en|cy)"[^>]*>(.*?)</span>', m.group(1), re.S) or [m.group(1)]
    heads = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip().lower() for h in langs]
    return any(h in LINK_SECTIONS or re.fullmatch(r"[a-z#]", h) for h in heads)


def _drop_link_sections(s):
    out, at = [], 0
    any_tag = re.compile(r"<(/?)section\b[^>]*>")
    for m in re.finditer(r'<section\s+class="tight"[^>]*>', s):
        if m.start() < at:
            continue
        depth, end = 0, len(s)
        for t in any_tag.finditer(s, m.start()):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                end = t.end()
                break
        if _link_section(s[m.start():end]):
            out.append(s[at:m.start()])
            at = end
    return "".join(out) + s[at:]


def _fingerprint4(doc):
    """As _fingerprint3, but every section of the page's own words counts, and so do the addresses of its sources: a
    corrected date in a short section, or a mended source link, now gives the page a new date (Ifan's list, 23 Dec 2026)."""
    m = re.search(r"<main\b.*?</main>", doc, re.S)
    s = m.group(0) if m else doc
    s = _drop_link_sections(s)
    s = _drop_blocks(s, "section", "pinfo")
    s = _drop_blocks(s, "div", "buy-books")
    s = _drop_blocks(s, "span", "by-top")
    t = re.sub(r'<section class="tight pic-cr">.*?</section>', "", s, flags=re.S)
    urls = sorted({html.unescape(u) for u in _LINK_SRC.findall(t) if not _NOT_SRC.match(u)})
    return hashlib.sha1((_fingerprint2(s) + "\n" + "\n".join(urls)).encode("utf-8")).hexdigest()[:16]


_LOCAL_PREV = {}
OLD_DOC_FIXES = []   # (now, before) pairs put back before the old fingerprint is taken, for markup changed in the same build


def _no_toc(doc):
    """The page as it was before the contents list (src/contents.py, 24 Nov 2026): no list, and no heading ids it added."""
    m = re.search(r'<nav class="toc page-toc".*?</nav>', doc, re.S)
    if not m:
        return doc
    for hid in re.findall(r'href="[^"#]*#([^"]+)"', m.group(0)):
        doc = doc.replace(f'<h2 id="{hid}"', "<h2", 1)
    return doc[:m.start()] + doc[m.end():]


def _legacy_fingerprint(doc):
    for now, before in OLD_DOC_FIXES:
        doc = doc.replace(now, before)
    return _fingerprint(_no_toc(doc))


def remember_local(path):
    """The last build's own seo-lastmod.json, read before the output folder is emptied: used when the live one can't be
    read, so a failed download no longer dates every page today."""
    global _LOCAL_PREV
    try:
        with open(path, encoding="utf-8") as fh:
            _LOCAL_PREV = json.load(fh)
    except Exception:
        _LOCAL_PREV = {}


def _previous(base):
    """The dates from the live site, so unchanged pages keep their old date."""
    if os.environ.get("SEO_OFFLINE"):
        return {}
    # Tried three times: if it can't be read, every page would show today as its "Last updated" date.
    for wait in (0, 5, 15):
        time.sleep(wait)
        try:
            req = urllib.request.Request(base + LASTMOD_FILE, headers={"User-Agent": "historyofwales-build"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            continue
    if _LOCAL_PREV:
        print("Could not read the live " + LASTMOD_FILE + ": using the last build's own copy")
        return _LOCAL_PREV
    print("Could not read the live " + LASTMOD_FILE + ": every page is dated today")
    return {}


def sitemap(base, pages, skip=("404.html",)):
    """Returns (sitemap.xml text, {page: [fingerprint, date it last changed]})."""
    today = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    prev = _previous(base)
    marks, rows = {}, []
    for p, doc in pages.items():
        if p in skip or 'name="robots" content="noindex' in doc:
            continue
        if p.startswith("cy/") and re.search(r'<link rel="canonical" href="(?![^"]*/cy/)', doc):
            continue   # a Cymraeg copy that points Google to its English page (src/welshpages.py, SAME_WORDS_KINDS)
        fp = _fingerprint4(doc)
        old = prev.get(p)
        if old and len(old) > 2 and old[2] == FP_VERSION:
            same = old[0] == fp
        elif old and len(old) > 2 and old[2] == 3:   # a row from before _fingerprint4: compared the 3 way, once, so no date moves
            same = old[0] == _fingerprint3(doc)
        elif old and len(old) > 2 and old[2] == 2:   # a row from before _fingerprint3: compared the 2 way, once
            same = old[0] == _fingerprint2(doc)
        else:   # a row from before the words-only fingerprint: compared the old way, once
            same = bool(old) and old[0] == _legacy_fingerprint(doc)
        when = old[1] if old and same else today
        marks[p] = [fp, when, FP_VERSION]
        imgs = []
        m = re.search(r"<main\b.*?</main>", doc, re.S)
        for tag in re.findall(r"<img\b[^>]*>", m.group(0) if m else doc):
            src = re.search(r'\ssrc="([^"]+)"', tag)
            alt = re.search(r'\salt="([^"]+)"', tag)
            if src and alt and not src.group(1).startswith(("http", "data:")):
                u = base + src.group(1)
                if u not in imgs:
                    imgs.append(u)
        loc = base + re.sub(r"(^|/)index\.html$", r"\1", p)   # the home pages are / and /cy/, as their canonical says
        img_xml = "".join(f"<image:image><image:loc>{_x(u)}</image:loc></image:image>" for u in imgs[:30])
        # The page's English/Cymraeg twins, also in the sitemap: a second hreflang signal, so Google shows English
        # searchers the English page and Welsh searchers the Cymraeg one (24 Nov 2026).
        alt_xml = "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{href}"/>' for lang, href in
                          re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', doc))
        # On This Day: this month's page (and the hub) change every day, the other months yearly (review point 18, 4 Dec 2026)
        freq = ""
        otd = re.match(r"(?:cy/)?(?:en/)?(?:onthisday|arydyddhwn)(?:-([a-z]+))?\.html$", p)
        if otd:
            month = datetime.datetime.utcnow().strftime("%B").lower()
            freq = "<changefreq>daily</changefreq>" if otd.group(1) in (None, month) else "<changefreq>monthly</changefreq>"
        rows.append(f"  <url><loc>{_x(loc)}</loc><lastmod>{when}</lastmod>{freq}{alt_xml}{img_xml}</url>\n")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "".join(rows) + "</urlset>\n")
    return xml, marks


def _x(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# Search Console shows how many pages of each sitemap are indexed, so the sitemap is split by kind of page
# (people, places, events...): sitemap.xml is then an index that lists the smaller sitemaps.
SITEMAP_GROUPS = [("people", ("en/people/", "cy/pobl/")), ("places", ("en/places/", "cy/lleoedd/", "en/3d/", "cy/3d/")),
                  ("events", ("en/events/", "cy/digwyddiadau/")), ("towns", ("en/towns/", "cy/trefi/")),
                  ("long-reads", ("en/long-reads/", "cy/erthyglau/")),
                  ("legends", ("en/legends/", "cy/chwedlau/", "en/mabinogion/", "cy/mabinogion/"))]


def split_sitemap(xml, base):
    """One sitemap with every page -> {file name: text}: sitemap.xml (the index) and sitemap-<kind>.xml for each kind."""
    head, _, rest = xml.partition("\n")
    open_tag = re.search(r"<urlset\b[^>]*>", xml).group(0)
    groups = {}
    for row in re.findall(r"  <url>.*?</url>\n", xml):
        path = re.search(r"<loc>([^<]*)</loc>", row).group(1)[len(base):]
        name = next((g for g, pre in SITEMAP_GROUPS if path.startswith(pre)), "pages")
        groups.setdefault(name, []).append(row)
    out, index = {}, []
    for name in [g for g, _ in SITEMAP_GROUPS] + ["pages"]:
        rows = groups.get(name)
        if not rows:
            continue
        fname = f"sitemap-{name}.xml"
        out[fname] = head + "\n" + open_tag + "\n" + "".join(rows) + "</urlset>\n"
        last = max(re.findall(r"<lastmod>([^<]*)</lastmod>", "".join(rows)) or [""])
        index.append(f"  <sitemap><loc>{_x(base + fname)}</loc>" + (f"<lastmod>{last}</lastmod>" if last else "") + "</sitemap>\n")
    out["sitemap.xml"] = (head + '\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                          + "".join(index) + "</sitemapindex>\n")
    return out


# AI search and answer tools named one by one, so they can read and cite the site (Ifan, 7 Dec 2026). Never disallow them.
AI_BOTS = ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot",
           "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot", "DuckAssistBot", "MistralAI-User")


# Content Signals (contentsignals.org; Cloudflare's AI agents check, 8 Dec 2026): how the site may be used once read.
# search = search results, ai-input = AI answers that quote and link the site, ai-train = AI models may learn from it.
CONTENT_SIGNAL = "search=yes, ai-input=yes, ai-train=yes"   # ai-train: Ifan chose yes, 8 Dec 2026


def security_txt(base, email, today=None):
    """/.well-known/security.txt (RFC 9116): where to report a security problem. The standard asks for an end date less
    than a year away, so each build sets it to the 1st of the month eleven months on and it never runs out."""
    import datetime
    d = today or datetime.date.today()
    m = d.month - 1 + 11
    ends = datetime.date(d.year + m // 12, m % 12 + 1, 1)
    return (f"# Found a security problem on this site? Please email the address below.\n"
            f"# Wedi dod o hyd i broblem ddiogelwch ar y wefan hon? Anfonwch e-bost i'r cyfeiriad isod.\n"
            f"Contact: mailto:{email}\nExpires: {ends.isoformat()}T00:00:00Z\nPreferred-Languages: en, cy\n"
            f"Canonical: {base}.well-known/security.txt\n")


def robots(base):
    ai = "".join(f"User-agent: {b}\n" for b in AI_BOTS)
    sig = "# Content Signals: search = may show in search results; ai-input = may be quoted in AI answers; ai-train = AI models may learn from it.\n"
    return (f"{sig}User-agent: *\nContent-Signal: {CONTENT_SIGNAL}\nAllow: /\nDisallow: /{LASTMOD_FILE}\n\n"
            f"# AI tools are welcome to read and cite this site.\n{ai}Content-Signal: {CONTENT_SIGNAL}\nAllow: /\n"
            f"Disallow: /{LASTMOD_FILE}\n\nSitemap: {base}sitemap.xml\n# For AI tools: {base}llms.txt (Cymraeg: {base}cy/llms.txt)\n")
