"""Page addresses (Ifan, 16 November 2026): every page lives at a tidy address by language and kind,
like /en/places/caernarfon and /cy/lleoedd/caernarfon, instead of /place-caernarfon.html and /cy/place-caernarfon.html.

The build still names pages the old way inside (pages["place-caernarfon.html"], links like href="place-caernarfon.html"),
so nothing else in the build has to know. At the very end relocate() moves each page to its new file and rewrites every
link that points at a page. There are no forwarding pages; since 17 November 2026 Cloudflare answers the old addresses
with a 301 to the new ones (redirects() below, Ifan's choice), until search engines stop asking for them.

The rule is the same here and in the small script at the top of every page (SHIM), which rewrites the links that the
page's own scripts make (search results, the map, the quiz...), so both always agree:
  index.html -> /            cy/index.html -> /cy/
  people.html -> /en/people/ (a list page is the folder's own page)
  person-rhys-ap-tewdwr.html -> /en/people/rhys-ap-tewdwr     cy/person-... -> /cy/pobl/rhys-ap-tewdwr
  timeline.html -> /en/timeline   (a page of its own)
GitHub Pages serves /en/people/rhys-ap-tewdwr from the file en/people/rhys-ap-tewdwr.html.
Every page has <base href="/">, so pictures, scripts and data files are found from the top of the site wherever the page is.
"""
import html as _html
import json
import os
import re

# prefix of the old name: (English folder, Welsh folder, the list page that is the folder's own page, or None)
SECTIONS = {
    "person": ("people", "pobl", "people"),
    "place": ("places", "lleoedd", "map"),   # the Places and Kingdoms map is the folder's own page: /en/places/ (Ifan, 23 Nov 2026)
    "event": ("events", "digwyddiadau", None),
    "town": ("towns", "trefi", "towns"),
    "book": ("books", "llyfrau", "books"),
    "story": ("long-reads", "erthyglau", "stories"),
    "legend": ("legends", "chwedlau", "legends"),
    "visit": ("visit", "ymweld", "visit"),
    "trail": ("trails", "llwybrau", "trails"),
    "kings": ("kings", "brenhinoedd", "kings"),
    "pack": ("teachers", "athrawon", "teachers"),
    "school": ("school-trails", "llwybrau-ysgol", "school-trails"),   # school trails and quizzes (src/schooltrails.py)
    "mabinogi": ("mabinogion", "mabinogion", "mabinogion"),
    "era": ("ages", "oesoedd", None),
    "topic": ("topics", "pynciau", "topics"),
    "saints": ("saints", "seintiau", "saints"),
    "court": ("3d", "3d", "courts"),   # the princes' courts in 3D: /en/3d/, /cy/3d/ (Ifan, 24 Nov 2026; was /en/courts/, /cy/llysoedd/)
    "text": ("texts", "testunau", "texts"),
    "battle": ("battles", "brwydrau", None),
    "library": ("library", "llyfrgell", "library"),   # the old books in full (src/library.py): /en/library/, /en/library/mabinogion-pwyll   # the list stays at /en/battles (battles.html); each battle at /en/battles/<slug>
}
# A Welsh page can have a Welsh name of its own (Ifan, 17 November 2026: the silver and lead long read is
# /cy/erthyglau/arian-a-phlwm). Old name without "cy/" and ".html" -> the Welsh ending. Every other page keeps its
# English ending in Welsh too. The SHIM below carries the same table, so links made by scripts agree.
CY_TOP = {"shop": "siop", "forum": "fforwm", "local-stories": "straeon-lleol"}   # top-level pages with a Welsh address of their own: /cy/siop
CY_NAMES = {
    "story-silver-and-lead": "arian-a-phlwm",
    "story-copper-kingdom": "teyrnas-y-copr",
    "story-copperopolis": "copperopolis",
    "story-drowned-valleys": "y-cymoedd-boddedig",
    "story-llanwddyn": "boddi-llanwddyn",
    "story-cad-goddeu": "cad-goddeu-brwydr-y-coed",
    "story-andragathius": "andragathius-arthur-cyntaf",
    "story-two-king-arthurs": "y-ddau-frenin-arthur",
    "story-arthur-ii": "arthur-ii-athrwys-fab-meurig",
    "story-earlier-madoc": "madog-morfran-562",
    "story-arthurs-battles": "brwydrau-arthur",
    "story-wool-and-the-looms": "gwlan-gwlanen-a-r-gwyddiau",
    "story-wales-at-war": "cymru-yn-y-rhyfel",
    "story-blitz-on-wales": "blits-cymru",
    "story-home-front-wales": "y-ffrynt-cartref",
    "story-welsh-regiments-1944": "catrodau-cymru-1944",
    "story-welsh-at-cassino": "y-cymry-yn-cassino",
    "story-welsh-presidents": "arlywyddion-o-dras-gymreig",
    "story-tolkien-and-cymraeg": "tolkien-a-r-gymraeg",
    "story-pen-gwyn": "pen-gwyn-enw-cymraeg-y-pengwin",
    "story-welsh-surnames": "hanes-cyfenwau-cymreig",
    "story-was-iolo-a-forger": "ai-ffugiwr-oedd-iolo",
    "story-david-samwell": "david-samwell-llawfeddyg-cook",
    "story-neglected-british-history": "hanes-brythonig-a-esgeuluswyd",
    "story-peter-roberts-chronicle": "peter-roberts-a-chronicl-y-brenhinoedd",
    "story-acton-griscom-geoffrey": "acton-griscom-a-sieffre",
    "story-john-morris-age-of-arthur": "john-morris-ac-oes-arthur",
    "story-bill-cooper-after-the-flood": "bill-cooper-ar-ol-y-dilyw",
    "story-researching-the-war": "olrhain-rhyfel-teulu",
    "story-iron-and-tinplate": "haearn-a-thunplat",
    "story-civil-war": "y-rhyfel-cartref",
    "story-kingdom-divided": "teyrnas-ranedig",
    "story-war-in-the-valleys": "y-rhyfel-yn-y-cymoedd",
    "story-second-war": "yr-ail-ryfel",
    "story-cromwell-welsh-roots": "gwreiddiau-cymreig-cromwell",
    "story-blue-books": "brad-y-llyfrau-gleision",
    "story-laws-in-wales-acts": "y-deddfau-uno",
    "story-lost-letters": "llythrennau-coll-y-gymraeg",
    "story-dust-veil": "y-llen-lwch-a-r-fad-felen",
    "story-crymych-fort": "y-gaer-rufeinig-ger-crymych",
    "story-welsh-dictionaries": "y-geiriaduron-cymraeg",
    "story-nation-of-readers": "cenedl-o-ddarllenwyr",
    "story-glyndwr-war": "rhyfel-annibyniaeth-glyndwr",
    "story-pennal-letter": "llythyr-pennal",
    "story-voice-for-peace": "llais-dros-heddwch",
    "story-peace-petition-guide": "canllaw-deiseb-heddwch",
    "story-sun-stones": "meini-ar-haul",
    "story-wales-against-rome": "cymru-yn-erbyn-rhufain",
    "story-first-britons": "y-brythoniaid-cyntaf",
    "story-pytheas": "pytheas-a-r-brythoniaid",
    "story-first-church": "yr-eglwys-gyntaf",
    "story-first-home": "cartref-cyntaf-y-ffydd",
    "story-wallace": "william-wallace-a-r-brythoniaid",
    "town-place-name-map": "map-enwau-lleoedd",
    "story-lost-tribes": "y-cymry-a-llwythau-coll-israel",
    "story-changed-the-world": "cymry-a-newidiodd-y-byd",
    "story-hillforts": "bryngaerau-cymru",
    "story-black-ox-bank": "banc-yr-eidion-du",
    "story-llandovery-college": "coleg-llanymddyfri",
    "story-long-drove": "y-daith-hir",
    "story-end-of-the-drove": "diwedd-y-daith",
    "story-drovers-roads": "ffyrdd-y-porthmyn",
    "story-coins": "hen-ddarnau-arian",
    "story-rebecca-riots": "helyntion-beca",
    "story-eisteddfod": "eisteddfod",
    "story-welsh-longhouse": "y-ty-hir",
    "story-hall-houses": "neuaddau-r-uchelwyr",
    "story-cottages": "bythynnod",
    "story-chapels": "capeli",
    "story-terraces": "tai-teras",
    "story-gentry-houses": "plastai",
    "story-old-churches": "hen-eglwysi",
    "story-place-names-2026": "enwau-lleoedd-2026",
    "story-welsh-names-return": "yr-enwau-cymraeg-adref",
}
import defenders as _DFR  # noqa: E402  the more defenders of the old records (src/defenders.py WIRE)
CY_NAMES.update({"story-" + _k: _w["cy_slug"] for _k, _w in _DFR.WIRE.items()})
import kings_before_rome as _KBRR  # noqa: E402  the kings of the Britons before Rome (src/kings_before_rome.py WIRE)
CY_NAMES.update({"story-" + _k: _w["cy_slug"] for _k, _w in _KBRR.WIRE.items()})
# Where each 3D court's old /en/courts/<id> and /cy/llysoedd/<id> address ends up (audit, 21 Dec 2026). Dolwyddelan and
# Aberffraw tours came off on 17 Dec 2026 (Ifan is making his own 3D of them), so they go to the place pages; the others
# are Ifan's own models at /en/3d/<id>. If a court moves again, change it here and in src/static/_redirects.
COURT_FINAL = {
    "sycharth": ("/en/3d/sycharth", "/cy/3d/sycharth"), "aber": ("/en/3d/aber", "/cy/3d/aber"),
    "dinefwr": ("/en/3d/dinefwr", "/cy/3d/dinefwr"), "glyndyfrdwy": ("/en/3d/glyndyfrdwy", "/cy/3d/glyndyfrdwy"),
    "dolwyddelan": ("/en/places/dolwyddelan", "/cy/lleoedd/dolwyddelan"), "aberffraw": ("/en/places/aberffraw", "/cy/lleoedd/aberffraw"),
}
# Retired addresses the build proves still land on a real page in one hop, in the right language (audit, 21 Dec 2026:
# six of these answered 404). Each is checked with and without .html (check_redirects()).
RETIRED = {
    "/llys-rhosyr": "/en/places/llysrhosyr", "/en/llys-rhosyr": "/en/places/llysrhosyr", "/cy/llys-rhosyr": "/cy/lleoedd/llysrhosyr",
    "/en/3d/aberffraw": "/en/places/aberffraw", "/cy/3d/aberffraw": "/cy/lleoedd/aberffraw",
    "/en/3d/dolwyddelan": "/en/places/dolwyddelan", "/cy/3d/dolwyddelan": "/cy/lleoedd/dolwyddelan",
    "/en/3d/dinefwr-tour": "/en/3d/dinefwr", "/cy/3d/dinefwr-tour": "/cy/3d/dinefwr",
    "/en/3d/sycharth-tour": "/en/3d/sycharth", "/cy/3d/sycharth-tour": "/cy/3d/sycharth",
    "/en/3d/glyndyfrdwy-tour": "/en/3d/glyndyfrdwy", "/cy/3d/glyndyfrdwy-tour": "/cy/3d/glyndyfrdwy",
}
RETIRED.update({f"/en/courts/{c}": en for c, (en, cy) in COURT_FINAL.items()})
RETIRED.update({f"/cy/llysoedd/{c}": cy for c, (en, cy) in COURT_FINAL.items()})
# The same, for old names that only ever ended in .html (they took two hops until the audit of 28 Dec 2026)
RETIRED_HTML = {
    "/en/court-aberffraw.html": "/en/places/aberffraw", "/en/court-dolwyddelan.html": "/en/places/dolwyddelan",
    "/en/court-dinefwr-tour.html": "/en/3d/dinefwr", "/en/court-sycharth-tour.html": "/en/3d/sycharth",
    "/en/court-glyndyfrdwy-tour.html": "/en/3d/glyndyfrdwy",
}
INDEX = {v[2]: k for k, v in SECTIONS.items() if v[2]}   # "people" -> "person"
STAY = {"404.html", "cy/404.html"}   # served by GitHub for any missing address, so it stays at the top


def _parts(name):
    """'cy/person-x.html' -> ('cy', 'person-x'); None if it is not a page name."""
    m = re.match(r"^(cy/)?([a-z0-9-]*?)(?:\.html)?$", name)
    if not m:
        return None
    return ("cy" if m.group(1) else "en"), (m.group(2) or "index")


def file_for(name):
    """The file a page is written to, from its old name: 'person-x.html' -> 'en/people/x.html'."""
    if name in STAY or not name.endswith(".html"):
        return name
    lang, base = _parts(name)
    if base == "index":
        return "index.html" if lang == "en" else "cy/index.html"
    if base in INDEX:
        sec = SECTIONS[INDEX[base]]
        return f"{lang}/{sec[0 if lang == 'en' else 1]}/index.html"
    pre, _, rest = base.partition("-")
    if rest and pre in SECTIONS:
        sec = SECTIONS[pre]
        if lang == "cy" and base in CY_NAMES:
            rest = CY_NAMES[base]
        return f"{lang}/{sec[0 if lang == 'en' else 1]}/{rest}.html"
    if lang == "cy" and base in CY_TOP:
        base = CY_TOP[base]
    return f"{lang}/{base}.html"


def url_for(name):
    """The address a page is reached at, from its old name: 'person-x.html' -> '/en/people/x', 'people.html' -> '/en/people/'."""
    f = file_for(name)
    if f.endswith("index.html"):
        return "/" + f[:-len("index.html")]
    return "/" + (f[:-5] if f.endswith(".html") else f)


def _old_target(v):
    """An old-style link as written in the built pages -> (old page name, rest '#…' or '?…'), or None.
    Every page used to have the top of the site as its base (the Welsh ones through <base href="../">)."""
    m = re.match(r"^(?:\./|/)?((?:cy/)?(?:[a-z0-9-]+\.html)?)([?#].*)?$", v)
    if not m:
        return None
    name, rest = m.group(1), m.group(2) or ""
    if name in ("", "cy/"):
        if not v.startswith(("./", "/", "cy/")) and v != "cy/":
            return None   # "#part" or "?q": stays with the page (the SHIM fixes it on a click)
        name += "index.html"
    return name, rest


def rewrite(doc, pages, base_url):
    """Point every link to a page at its new address: attributes, and the site's own full addresses anywhere."""
    def attr(m):
        v = _html.unescape(m.group(2))
        t = _old_target(v)
        if not t or (pages is not None and t[0] not in pages):
            return m.group(0)
        return m.group(1) + _html.escape(url_for(t[0]) + t[1], quote=True) + m.group(3)

    doc = re.sub(r'(\s(?:href|data-copy|data-href|data-link|action|data-share)=")([^"]*)(")', attr, doc)

    def full(m):
        name = m.group(1) or ""
        name = name + "index.html" if name in ("", "cy/") else name
        return base_url.rstrip("/") + url_for(name) if pages is None or name in pages else m.group(0)

    return re.sub(re.escape(base_url) + r"((?:cy/)?(?:[a-z0-9-]+\.html)?)(?![\w./-])", full, doc)


def shim():
    """The script at the top of every page: <base href="/"> needs "#part" links fixed, and links made by the page's
    scripts (old style, like "event-x.html") are turned into new addresses as soon as they appear."""
    table = {k: [v[0], v[1]] for k, v in SECTIONS.items()}
    index = {k: v for k, v in INDEX.items()}
    return ('<script>(function(){var d=document,P=location.pathname,S=location.search,H=history,rs=H.replaceState,ps=H.pushState,'
            'L=d.documentElement.lang==="cy"?"cy":"en",T=' + json.dumps(table, separators=(",", ":")) + ',I=' + json.dumps(index, separators=(",", ":")) + ',W=' + json.dumps(CY_NAMES, separators=(",", ":")) + ',Y=' + json.dumps(CY_TOP, separators=(",", ":")) + ';'   # Y: /cy/siop (audit 21 Dec 2026)
            'function fx(u){return typeof u==="string"&&u.charAt(0)==="#"?P+location.search+u:u}'
            'H.replaceState=function(s,t,u){return rs.call(H,s,t,fx(u))};H.pushState=function(s,t,u){return ps.call(H,s,t,fx(u))};'
            # R("person-x.html#y") -> "/en/people/x#y"; anything that is not an old page name comes back unchanged
            'function R(h,l){var m=/^(?:\\.\\/|\\/)?(cy\\/)?([a-z0-9-]+\\.html)?([?#].*)?$/.exec(h||"");if(!m||(!m[1]&&!m[2]&&!/^\\.\\//.test(h)))return h;'
            'var g=m[1]?"cy":(l||L),b=(m[2]||"index.html").slice(0,-5),r=m[3]||"",k=g==="cy"?1:0,p;'
            'if(b==="index")p=g==="cy"?"/cy/":"/";else if(I[b])p="/"+g+"/"+T[I[b]][k]+"/";'
            'else{var i=b.indexOf("-"),x=i>0?b.slice(0,i):"";p=T[x]?"/"+g+"/"+T[x][k]+"/"+(k&&W[b]?W[b]:b.slice(i+1)):"/"+g+"/"+(k&&Y[b]?Y[b]:b)}return p+r}'
            'window.hcRoute=R;'
            'function fa(a){if(a.hasAttribute("hreflang"))return;var h=a.getAttribute("href");if(h==null||h==="#")return;var hh=h.charAt(0)==="#",n=hh?P+location.search+h:R(h);if(hh)a.setAttribute("data-hh","");if(n!==h)a.setAttribute("href",n)}'
            'function sc(n){if(n.nodeType!==1)return;if(n.tagName==="A"&&n.hasAttribute("href"))fa(n);if(n.querySelectorAll)[].forEach.call(n.querySelectorAll("a[href]"),fa)}'
            'try{new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="attributes")sc(m.target);else[].forEach.call(m.addedNodes,sc)})})'
            '.observe(d.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:["href"]})}catch(e){}'
            'd.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;fa(a);var h=a.getAttribute("href")||"";'
            'if(h.charAt(0)==="#"){a.setAttribute("href",P+location.search+h);return}'   # the address as it is now, so filters chosen since the page opened stay (review list 3, no. 40)
            'var L;try{L=new URL(h,document.baseURI)}catch(x){return}var u=L.href.split("#"),N=function(x){return x.split("#")[0]};'   # an SVG map pin's a.href is not a string (audit, 14 Dec 2026)
            'if(u.length>1&&(a.hasAttribute("data-hh")||N(u[0])===N(location.href)||(L.origin===location.origin&&L.pathname===P&&!L.search)))a.setAttribute("href",P+location.search+"#"+u.slice(1).join("#"))},true)})()</script>\n')


HEAD = '<base href="/">\n' + shim()
_CY_HEAD = re.compile(r'<base href="\.\./">\n<script>\(function\(\)\{var P=location\.pathname.*?</script>\n', re.S)


_CHARSET = '<meta charset="utf-8">\n'


def _head(doc):
    if _CY_HEAD.search(doc):
        doc = _CY_HEAD.sub(lambda m: HEAD, doc, count=1)
    else:
        doc = re.sub(r"(<head\b[^>]*>\n?)", lambda m: m.group(1) + HEAD, doc, count=1)
    return charset_first(doc)


def charset_first(doc):
    """<meta charset> must sit in the first 1024 bytes (fourth audit, 19 Nov 2026): put it first in <head>, before the router."""
    if _CHARSET not in doc[:20000]:
        return doc
    doc = doc.replace(_CHARSET, "", 1)
    return re.sub(r"(<head\b[^>]*>\n?)", lambda m: m.group(1) + _CHARSET, doc, count=1)


def relocate(pages, base_url):
    """{old name: html} -> {new file: html}, with every page link pointing at the new addresses."""
    names = set(pages)
    out = {}
    for name, doc in pages.items():
        if name.endswith(".html") and doc.lstrip().lower().startswith("<!doctype html"):
            doc = root_paths(in_page(rewrite(_head(doc), names, base_url), url_for(name)))
        out[file_for(name)] = doc
    assert len(out) == len(pages), "two pages would share one address"
    return out


_KEEP = re.compile(r"(<(script|style|template)\b.*?</\2\s*>)", re.S | re.I)
_IN_PAGE = re.compile(r'(<a\b[^>]*?\shref=")#([^"]+")')


def in_page(doc, url):
    """Every page has <base href="/">, so a plain "#part" link would point at the home page: copying it (right-click,
    Copy link) or following it with scripts off went to https://historyofwales.cymru/#part (third audit, 17 Nov 2026).
    Write the page's own address in front of it. Only <a> links outside scripts; <use href="#icon"> stays as it is."""
    parts = _KEEP.split(doc)
    for i in range(0, len(parts), 3):   # split() with two groups: text, whole block, tag name, text...
        parts[i] = _IN_PAGE.sub(lambda m: m.group(1) + url + "#" + m.group(2), parts[i])
    return "".join(p for i, p in enumerate(parts) if i % 3 != 2)


_ASSET = re.compile(r"""(\s(?:src|data-src|poster)=")([A-Za-z0-9_][^"\s'+]*")""")
_SRCSET = re.compile(r'(\s(?:srcset|data-srcset)=")([^"]*)(")')


def root_paths(doc):
    """Pictures and scripts written from the top of the site: src="gallery/x.webp" becomes src="/gallery/x.webp".
    Browsers read both the same (every page has <base href="/">), but some crawlers ignore <base> and asked for
    /en/long-reads/gallery/x.webp, /en/t/photos-x.webp and /en/logo-64.png, which are not found (15 Dec 2026).
    Only outside scripts and styles, and only on pages whose base is the top of the site."""
    if '<base href="/">' not in doc:
        return doc

    def one(u):
        u = u.strip()
        return "/" + u if re.match(r"^[A-Za-z0-9_]", u) and not re.match(r"^[a-z][a-z0-9+.-]*:", u, re.I) else u

    def srcset(m):
        items = [" ".join([one(x.split()[0])] + x.split()[1:]) if x.strip() else x for x in m.group(2).split(",")]
        return m.group(1) + ", ".join(i.strip() for i in items) + m.group(3)

    parts = _KEEP.split(doc)
    for i in range(0, len(parts), 3):
        s = _ASSET.sub(lambda m: m.group(1) + m.group(2) if re.match(r"^[a-z][a-z0-9+.-]*:", m.group(2), re.I) else m.group(1) + "/" + m.group(2), parts[i])
        parts[i] = _SRCSET.sub(srcset, s)
    return "".join(p for i, p in enumerate(parts) if i % 3 != 2)


def rewrite_text(text, pages, base_url):
    """The site's full addresses in a feed, sitemap or email (pages=None: any old page name)."""
    return rewrite(text, None if pages is None else set(pages), base_url)


_A = re.compile(r'<a\b[^>]*?\shref="([^"]*)"', re.I)
_SCRIPTS = re.compile(r"<(script|style|template)\b.*?</\1\s*>", re.S | re.I)


def check(files, static):
    """Every link to a page of the site must reach a file: [(file, link)] for the ones that do not."""
    have = set(files) | set(static)
    bad = []
    for f, doc in files.items():
        if not f.endswith(".html"):
            continue
        for h in _A.findall(_SCRIPTS.sub("", doc)):
            h = _html.unescape(h).split("#")[0].split("?")[0]
            # The site's own full addresses (in source notes too) are checked like any other link (audit, 23 Nov 2026)
            h = re.sub(r"^https?://(?:www\.)?historyofwales\.cymru(?=/|$)", "", h) or ("/" if h else h)
            if not h.startswith("/") or h.startswith("//"):
                if h and not re.match(r"^[a-z][a-z0-9+.-]*:", h, re.I) and re.search(r"\.html$", h):
                    bad.append((f, h))   # an old-style page link that was not rewritten
                continue
            p = h.lstrip("/")
            last = p.rsplit("/", 1)[-1]
            if "." in last and not last.endswith(".html"):
                continue   # a picture, feed or other file, not a page
            t = p + "index.html" if (p == "" or p.endswith("/")) else (p if last.endswith(".html") else p + ".html")
            if t not in have:
                bad.append((f, h))
    return bad


# ---------- every page easy to find (Ifan, 16 November 2026) ----------
FIND_OK = {"404.html", "cy/404.html"}   # pages nobody should link to
MAX_CLICKS = 4           # the most clicks from the home page (English or Welsh) to any page


def _lang(f):
    return "cy" if f.startswith("cy/") else "en"


def _targets(doc, have):
    out = set()
    for h in _A.findall(_SCRIPTS.sub("", doc)):
        h = _html.unescape(h).split("#")[0].split("?")[0]
        if not h.startswith("/") or h.startswith("//"):
            continue
        p = h.lstrip("/")
        last = p.rsplit("/", 1)[-1]
        if "." in last and not last.endswith(".html"):
            continue
        t = p + "index.html" if (p == "" or p.endswith("/")) else (p if last.endswith(".html") else p + ".html")
        if t in have:
            out.add(t)
    return out


def findable(files):
    """Every page must be easy to reach. Returns a list of problems (empty when all is well):
    - a page that no other page in its own language links to (links made by scripts, the sitemap and the
      EN/CY switch do not count, because a reader cannot follow them to find the page);
    - a page more than MAX_CLICKS clicks from the home page;
    - a section's own list page (/en/people/, /en/towns/, /en/texts/...) that is not in the Menu or the footer."""
    have = {f for f in files if f.endswith(".html")}
    links = {f: _targets(files[f], have) for f in have}
    into = {f: set() for f in have}
    for f, ts in links.items():
        for t in ts:
            if t != f and _lang(t) == _lang(f):
                into[t].add(f)
    probs = []
    for f in sorted(have - FIND_OK):
        if not into[f]:
            probs.append(f"{f}: no page links to it")
    clicks = {"index.html": 0, "cy/index.html": 0}
    todo = list(clicks)
    while todo:
        nxt = []
        for f in todo:
            for t in links.get(f, ()):
                if t not in clicks:
                    clicks[t] = clicks[f] + 1
                    nxt.append(t)
        todo = nxt
    for f in sorted(have - FIND_OK):
        if f in into and into[f] and clicks.get(f, 99) > MAX_CLICKS:
            probs.append(f"{f}: {'not reachable' if f not in clicks else str(clicks[f]) + ' clicks'} from the home page (most allowed: {MAX_CLICKS})")
    # Each language by itself too: a Cymraeg page is found from the Cymraeg home page without going through an English one,
    # and the other way round (Ifan's list, 23 Dec 2026).
    for home in ("index.html", "cy/index.html"):
        lang = _lang(home)
        own, todo = {home: 0}, [home]
        while todo:
            nxt = []
            for f in todo:
                for t in links.get(f, ()):
                    if t not in own and _lang(t) == lang:
                        own[t] = own[f] + 1
                        nxt.append(t)
            todo = nxt
        for f in sorted(x for x in have - FIND_OK if _lang(x) == lang and into[x]):
            if f not in own:
                probs.append(f"{f}: cannot be reached from its own language's home page ({home}), only through the other language")
            elif own[f] > MAX_CLICKS and clicks.get(f, 99) <= MAX_CLICKS:
                probs.append(f"{f}: {own[f]} clicks from its own language's home page (most allowed: {MAX_CLICKS})")
    for home in ("index.html", "cy/index.html"):
        doc = files.get(home, "")
        menu = "".join(re.findall(r'<div class="menu" id="menu".*?</ul></div></div>', doc, re.S)) + "".join(re.findall(r"<footer\b.*?</footer>", doc, re.S))
        inmenu = _targets(menu, have)
        lang = _lang(home)
        for sec in SECTIONS.values():
            if sec[2]:
                hub = file_for(("cy/" if lang == "cy" else "") + sec[2] + ".html")
                if hub in have and hub not in inmenu:
                    probs.append(f"{hub}: a section's list page, but not in the Menu or the footer")
    return probs


# ---------- old addresses forward to the new ones (Ifan, 17 November 2026) ----------
# Crawlers and old links (bookmarks, weekly emails sent before 16 November) still ask for /person-x.html and
# /cy/story-x.html. Cloudflare Pages reads _redirects and answers those with a 301 to the new address. These are not
# pages: one rule per section covers every person, place, event... Ifan wants them taken out once Google, Bing and the
# other search engines have stopped asking for the old addresses (SKILLS.md, "Old addresses forward to the new ones").
# Cloudflare checks _redirects before it looks for a file, so build.py runs check_redirects() to make sure no rule can
# catch a real file. Limits: 2,000 rules with an exact address and 100 with a :placeholder.
def redirects(names):
    """The forwarding rules for _redirects, from the old page names ('person-x.html', 'cy/timeline.html'...)."""
    rules = []
    for name in sorted(n for n in names if n.endswith(".html") and n not in STAY):
        lang, base = _parts(name)
        pre, _, rest = base.partition("-")
        if lang == "cy" and base in CY_NAMES:
            rules.append(f"/{name} {url_for(name)} 301")   # a Welsh name of its own: an exact rule, ahead of the section's
            continue
        if base == "index" or (rest and pre in SECTIONS and base not in INDEX):
            continue   # the home pages stay put; section pages are covered by one rule each, below
        new = url_for(name)
        for old in ("/" + name, "/" + name[:-5]):
            if old not in (new, new.rstrip("/")) and old[1:] != file_for(name):   # still there: Cloudflare finds it itself
                rules.append(f"{old} {new} 301")
    for pre, (en, cy, _) in SECTIONS.items():
        rules.append(f"/{pre}-:slug.html /en/{en}/:slug 301")
        rules.append(f"/en/{pre}-:slug.html /en/{en}/:slug 301")   # the old name with /en/ in front (a 404 Ifan hit, 5 Dec 2026)
        rules.append(f"/cy/{pre}-:slug.html /cy/{cy}/:slug 301")
    # A folder with no page of its own (/en/places/, a shortened address someone types or a crawler tries) goes to the
    # page that lists what is in it; /en/ goes home (third audit, 17 November 2026). 302, so a real folder page can
    # take over later (check_redirects() would then stop the build until the rule is taken out).
    for pre, page in FOLDER_PAGE.items():
        en, cy, _ = SECTIONS[pre]
        for lang, folder in (("en", en), ("cy", cy)):
            name = page if lang == "en" else "cy/" + page
            if name in names:
                rules += [f"{src} {url_for(name)} 302" for src in (f"/{lang}/{folder}/", f"/{lang}/{folder}") if src != url_for(name)]
    # /en/ and /en go home: hand-written in src/static/_redirects (a second rule for them is skipped by Cloudflare)
    # The Places and Kingdoms map moved from /en/map to /en/places/ (Ifan, 23 Nov 2026)
    if "map.html" in names:
        rules += ["/en/map /en/places/ 301"]   # /cy/map comes from the old Welsh name, above
    # Crawlers that ignored <base href="/"> asked for pictures under the page's folder (/en/long-reads/gallery/x.webp,
    # /en/t/photos-x.webp, /en/logo-64.png; 15 Dec 2026). Pages now write them from the top (root_paths()), and these
    # send the addresses crawlers already noted to the real picture. /en/:section/photos/* is in src/static/_redirects.
    for lang in ("en", "cy"):
        for folder in ("gallery", "t"):   # /en/gallery/* and /en/t/* (no section): a Cloudflare Redirect Rule since 16 Dec 2026, below
            rules.append(f"/{lang}/:section/{folder}/* /{folder}/:splat 301")
        rules.append(f"/{lang}/photos/* /photos/:splat 301")
        rules += [f"/{lang}/{f} /{f} 301" for f in ROOT_PICTURES]
    # A section folder asked for without /en/ in front (/events/death-at-cilmeri, 12 Dec 2026) and /en|cy/gallery/*,
    # /en|cy/t/* are two Cloudflare Redirect Rules in the dashboard since 16 Dec 2026 ("Sections without en",
    # "Pictures without language"; /mnt/project-files/redirects/cloudflare-steps.md), freeing 9 of the 100 * rules.
    # They work on historyofwales.cymru only, not on pages.dev or a local wrangler test.
    # The princes' courts in 3D moved from /en/courts/ and /cy/llysoedd/ to /en/3d/ and /cy/3d/ (Ifan, 24 Nov 2026)
    if "courts.html" in names:
        # Each court's old address, with and without .html, goes straight to where it is now (audit, 21 Dec 2026): the
        # * rule below sent /en/courts/aberffraw.html to /en/3d/aberffraw.html, a 404 once that tour came off.
        # Exact rules sit ahead of the * rules in the final file (order_redirects()), so they win; no new * rule.
        for cid, (en, cy) in COURT_FINAL.items():
            for ext in ("", ".html"):
                rules += [f"/en/courts/{cid}{ext} {en} 301", f"/cy/llysoedd/{cid}{ext} {cy} 301"]
        rules += ["/en/courts /en/3d/ 301", "/en/courts/ /en/3d/ 301", "/en/courts/* /en/3d/:splat 301",
                  "/cy/llysoedd /cy/3d/ 301", "/cy/llysoedd/ /cy/3d/ 301", "/cy/llysoedd/* /cy/3d/:splat 301"]
    # Library books taken off the site because they call the Welsh Celts (Ifan, 18 November 2026): their pages go to the
    # library's own page. Never add these books back (EDITORIAL.md, "Britons, not Celts").
    # One exact rule per book and chapter (16 Dec 2026, was 14 * rules): the full list of their old pages, from the book
    # files deleted in PR 685, is REMOVED_BOOKS. A slash on the end is dropped by the page-not-found page.
    if "library.html" in names:
        for book, chapters in REMOVED_BOOKS.items():
            for lang, name in (("en", "library.html"), ("cy", "cy/library.html")):
                folder = SECTIONS["library"][0 if lang == "en" else 1]
                rules += [f"/{lang}/{folder}/{slug} {url_for(name)} 301" for slug in [book] + [f"{book}-{c}" for c in chapters.split()]]
    return rules


def order_redirects(text):
    """_redirects with every exact rule first, then every rule with * or :name, each group in its first order;
    comments stay with the rule under them. Returns (text, number of pattern rules). Cloudflare treats every rule after
    the first pattern as a pattern and skips all past 100 (wrangler: "Maximum number of dynamic rules supported is 100")."""
    head, static, dynamic, notes = [], [], [], []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            (notes if (static or dynamic) else head).append(line)
            continue
        src = s.split()[0]
        (dynamic if ("*" in src or re.search(r":[A-Za-z]", src)) else static).extend(notes + [line])
        notes = []
    n = sum(1 for l in dynamic if l.strip() and not l.strip().startswith("#"))
    body = head + static + ["", "# Rules with * or :name: Cloudflare needs these after every exact rule, at most 100."] + dynamic + notes
    return "\n".join(body).rstrip("\n") + "\n", n


# Pictures at the top of the site (src/static), for the rules above.
ROOT_PICTURES = sorted(f for f in os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static"))
                       if re.search(r"\.(png|webp|jpe?g|svg|ico|gif)$", f))


# Library books removed for calling the Welsh Celts (Ifan, 18 November 2026), each with its chapter ids as they were
# when the books came off (src/library_texts/<book>.json at commit 4b69242b); their old addresses forward (above).
REMOVED_BOOKS = {
    "celtic-folklore": """
        part-1 part-2 part-3 part-4 part-5 part-6 part-7 part-8 part-9 part-10 part-11 part-12 part-13 part-14
        part-15 part-16 part-17 part-18 part-19 part-20 part-21 part-22 part-23 part-24 part-25 part-26""",
    "gomer": """
        letter-to-his-countrymen thought-conditional words-being-mind-senses quotations-from-bards
        appendix-hellas-britain-2""",
    "church-of-the-cymry": """
        ancient-britain-druids saint-garmon-hallelujah-victory welsh-bishops-augustine normans-first-norman-bishop
        gerald-wales after-fall-llywelyn edward-vi-mary bishop-william-morgan-welsh charles-i william-mary-anne
        george-iii-george-iv victoria""",
    "hanes-cenedl-y-cymry": """
        darlith-1 darlith-2 darlith-3-1 darlith-3-2 darlith-4 darlith-5-1 darlith-5-2 darlith-6-1 darlith-6-2
        darlith-7-1 darlith-7-2 darlith-8-1 darlith-8-2 darlith-8-3 darlith-9-1 darlith-9-2 darlith-10 darlith-11
        darlith-12 darlith-13-14 darlith-15""",
    "cymry-of-76": """
        preface appendix-notes-on-history appendix-david-jones-sir samuel-jenkins-letter-on
        st-david-benevolent-society""",
    "ecclesiastical-antiquities": """
        preface introduction-bardism-2 coming-christianity councils-arles-sardica-ariminum defenders-faith
        submission-church founding-endowment-churches monasteries relation-to-other-churches festivals-fasts""",
    "british-goblins": """
        part-1 part-2 part-3 part-4 part-5 part-6 part-7 part-8 part-9 part-10 part-11 part-12""",
}


# The page a folder without its own page sends people to (redirects() above).
FOLDER_PAGE = {"event": "timeline.html", "era": "timeline.html", "battle": "battles.html"}


def _rule_regex(src):
    """The same pattern Cloudflare makes from a rule (workers-shared rules-engine: * and :name)."""
    s = "(?P<splat>.*)".join(re.escape(p) for p in src.split("*"))
    s = re.sub(r":([A-Za-z]\w*)", lambda m: f"(?P<{m.group(1)}>[^/]+)", s)
    return re.compile("^" + s + "$")


# Cloudflare Pages limits (developers.cloudflare.com/pages/configuration/redirects/): 2,000 exact rules, 100 with * or
# :name, 1,000 characters a line. The build warns well before them (outside redirect audit, 15 Dec 2026; SKILLS.md).
EXACT_MAX, PATTERN_MAX, LINE_MAX = 2000, 100, 1000
EXACT_WARN = ((1900, "REVIEW NEEDED"), (1800, "HIGH WARNING"), (1600, "WARNING"))
PATTERN_WARN = ((96, "REVIEW NEEDED"), (90, "HIGH WARNING"), (80, "WARNING"))


def _is_pattern(src):
    return "*" in src or bool(re.search(r":[A-Za-z]", src))


def read_redirects(text):
    """Reads the whole final _redirects. Returns (rules to check with check_redirects(), problems, capacity report).
    The 200 lines (Google's and Yandex's check files) are rewrites, not forwards, so they are counted but not checked."""
    rules, probs, seen, n_exact, n_pat, longest, after_pat = [], [], {}, 0, 0, 0, False
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        longest = max(longest, len(s))
        bits = s.split()
        if len(bits) not in (2, 3) or not bits[0].startswith("/") or (len(bits) == 3 and bits[2] not in ("200", "301", "302", "303", "307", "308")):
            probs.append(f"line {i} is not 'from to status' with a status Cloudflare takes: {s}")
            continue
        if len(s) > LINE_MAX:
            probs.append(f"line {i} is longer than {LINE_MAX} characters")
        src, dst = bits[0], bits[1]
        if src in seen:
            probs.append(f"{src} has two rules (line {seen[src]} and line {i}); Cloudflare uses only the first")
        seen[src] = i
        if _is_pattern(src):
            n_pat, after_pat = n_pat + 1, True
        else:
            n_exact += 1
            if after_pat:
                probs.append(f"line {i}: exact rule after a * or :name rule (Cloudflare would count it as one of the 100)")
        if src == dst.split("?")[0]:
            probs.append(f"{src} forwards to itself")
        if len(bits) == 3 and bits[2] == "200":
            continue
        rules.append(f"{src} {dst}")
    if n_exact > EXACT_MAX or n_pat > PATTERN_MAX:
        probs.append(f"too many rules: {n_exact} exact (most {EXACT_MAX}), {n_pat} with * or :name (most {PATTERN_MAX})")
    rep = ["CLOUDFLARE REDIRECT CAPACITY (whole _site/_redirects)",
           f"  Exact rules:    {n_exact} / {EXACT_MAX}  ({EXACT_MAX - n_exact} left)",
           f"  Pattern rules:  {n_pat} / {PATTERN_MAX}  ({PATTERN_MAX - n_pat} left)",
           f"  Longest line:   {longest} / {LINE_MAX} characters"]
    for n, limits, kind in ((n_exact, EXACT_WARN, "exact"), (n_pat, PATTERN_WARN, "pattern (* or :name)")):
        for at, word in limits:
            if n >= at:
                rep.append(f"  {word}: {n} {kind} rules, near Cloudflare's limit. Free some before adding more (SKILLS.md, \"Redirect space\").")
                break
    return rules, probs, "\n".join(rep)


def check_redirects(rules, names, served):
    """Problems with the rules (empty when all is well): a rule that would catch a real file or address, an old
    address that would land somewhere other than its page, or too many rules for Cloudflare."""
    parsed = [(r.split()[0], r.split()[1]) for r in rules]
    static = {s: t for s, t in parsed if "*" not in s and ":" not in s}
    dynamic = [(_rule_regex(s), t) for s, t in parsed if "*" in s or ":" in s]
    probs = []
    if len(static) > 2000 or len(dynamic) > 100:
        probs.append(f"too many rules: {len(static)} exact (most 2,000), {len(dynamic)} with a placeholder (most 100)")

    def go(path):
        if path in static:
            return static[path]
        for rx, t in dynamic:
            m = rx.match(path)
            if m:
                for k, v in m.groupdict().items():
                    t = t.replace(":" + k, v)
                return t
        return None

    real = set()
    for f in served:
        real.add("/" + f)
        if f.endswith("index.html"):
            real.add("/" + f[:-len("index.html")])
        elif f.endswith(".html"):
            real.add("/" + f[:-5])
    for p in sorted(real):
        if go(p) is not None and not (p.endswith("/index.html") and go(p) == p[:-len("index.html")]):   # /cy/index.html -> /cy/: one address per home page
            probs.append(f"{p} is a real file or page, but a rule would send it to {go(p)}")
    for name in names:
        if name.endswith(".html") and name not in STAY and _parts(name)[1] != "index" and "/" + name not in real:
            want, got = url_for(name), go("/" + name)
            if got != want:
                probs.append(f"/{name} would go to {got}, not {want}")
    # Retired addresses (RETIRED), with and without .html: one hop to a real page, English to English, Welsh to Welsh
    for olds, want in [((o, o + ".html"), w) for o, w in RETIRED.items()] + [((o,), w) for o, w in RETIRED_HTML.items()]:
        for path in olds:
            got = go(path)
            if path in real:
                continue   # a real page again: Cloudflare serves it, and the check above stops any rule catching it
            if got != want:
                probs.append(f"retired address {path} would go to {got}, not {want}")
            elif want not in real:
                probs.append(f"retired address {path} goes to {want}, which is not a page on the site")
            elif go(want) is not None:
                probs.append(f"retired address {path} goes to {want}, which forwards again to {go(want)} (two hops)")
            elif (path.startswith("/cy/")) != want.startswith("/cy/"):
                probs.append(f"retired address {path} goes to {want}, a page in the other language")
    return probs


def check_shim(names):
    """Problems (empty when all is well) where the page script's router (shim(), window.hcRoute) and url_for() disagree,
    for every English and Welsh page name, with a query and a #part on the end too (audit, 21 Dec 2026: the script
    missed CY_TOP, so Welsh search results went to /cy/shop, not /cy/siop). Needs node; without it, says so and passes."""
    import shutil
    import subprocess
    node = shutil.which("node")
    if not node:
        return []
    m = re.search(r"T=(\{.*?\}),I=(\{.*?\}),W=(\{.*?\}),Y=(\{.*?\});", shim())
    fn = re.search(r"(function R\(h,l\)\{.*?return p\+r\})", shim())
    if not (m and fn):
        return ["could not find the router in shim()"]
    pages = sorted(n for n in names if n.endswith(".html") and n not in STAY)
    js = (f"const T={m.group(1)},I={m.group(2)},W={m.group(3)},Y={m.group(4)},L='en';{fn.group(1)};"
          "const ns=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "process.stdout.write(JSON.stringify(ns.map(n=>[R(n),R(n+'?q=1#part'),R('/'+n)])));")
    r = subprocess.run([node, "-e", js], input=json.dumps(pages), capture_output=True, text=True)
    if r.returncode:
        return ["the router script would not run: " + r.stderr[-300:]]
    probs = []
    for n, (a, b, c) in zip(pages, json.loads(r.stdout)):
        want = url_for(n)
        for got, w in ((a, want), (b, want + "?q=1#part"), (c, want)):
            if got != w:
                probs.append(f"{n}: page script goes to {got}, the site's address is {w}")
    return probs
