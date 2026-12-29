"""Welsh pages with their own addresses: every page also goes up in Welsh at cy/<page>.html.

Until November 2026 each page held both languages and a button swapped them, so search engines saw one mixed page with an
English title. Now build.py hands every finished page to split(), which makes two:

- the English page (<page>.html): the Welsh copies of the words are taken out, the title stays English;
- the Welsh page (cy/<page>.html): the English copies are taken out, and it gets a Welsh <title> and description
  (from its own heading and opening line), lang="cy", og:locale cy_GB, and its own canonical address.

Both carry hreflang links to each other (x-default is English), so Google shows Welsh searchers the Welsh page.
Text marked with bi() (class l-en / l-cy) is what gets taken out; text a script writes later still follows the page's language.

The Welsh pages sit one folder down. <base href="../"> keeps every picture, script and style pointing at the one shared
copy; links between pages are rewritten to stay in cy/, and a small script does the same for links that scripts make.
The EN / CY switch is a pair of links to the other page, so each language has an address that can be shared and opens
in that language for anyone. The reader's choice is remembered, but only ever offered, never forced (see HOME_PREF).
"""
import html as _html
import json
import re

SKIP = {"404.html"}  # pages with no Welsh twin (the Google check file is not built here)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
_RAW = re.compile(r"<(script|style|textarea|template)\b.*?</\1\s*>", re.S | re.I)
_TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9-]*)\b([^>]*?)(/?)>", re.S)


def _strip_lang(doc, drop):
    """Remove every element whose class list holds `drop` ("l-en" or "l-cy"), with all it contains."""
    keep, pos = [], 0
    raws = [(m.start(), m.end()) for m in _RAW.finditer(doc)]
    ri = 0
    want = re.compile(r'\bclass="(?:[^"]*\s)?' + drop + r'(?:\s[^"]*)?"')
    i = 0
    while True:
        m = _TAG.search(doc, i)
        if not m:
            break
        # jump over script, style and textarea bodies
        while ri < len(raws) and raws[ri][1] <= m.start():
            ri += 1
        if ri < len(raws) and raws[ri][0] <= m.start() < raws[ri][1]:
            i = raws[ri][1]
            continue
        close, name, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if close or not want.search(attrs):
            i = m.end()
            continue
        # found an element to drop: find where it ends
        if selfc or name in VOID:
            end = m.end()
        else:
            depth, j, end = 1, m.end(), None
            same = re.compile(r"<(/?)" + re.escape(name) + r"\b[^>]*?(/?)>", re.I)
            while depth:
                n = same.search(doc, j)
                if not n:
                    end = len(doc)
                    break
                if n.group(1):
                    depth -= 1
                elif not n.group(2):
                    depth += 1
                j = n.end()
            end = end if end is not None else j
        keep.append(doc[pos:m.start()])
        pos = i = end
    keep.append(doc[pos:])
    return "".join(keep)


def _text(fragment):
    t = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", _html.unescape(t)).strip()


from seo import CY as SEO_CY, TITLES_CY, DESCS_CY  # noqa: E402  (Welsh search titles: page(..., cy=...) and hub titles)


def _lede_cy(doc):
    """The first real paragraph of the page (not the crumbs, byline or a button row), for the description."""
    main = doc.split('<main id="main">', 1)[-1]
    for m in re.finditer(r'<p\b([^>]*)>(.*?)</p>', main, re.S):
        if re.search(r'class="(?:crumbs|byline|share|eyebrow|m-dates|visit-small|pager|hero-credit|span)', m.group(1)):
            continue
        t = _text(m.group(2))
        if len(t) >= 60:
            return t
    return ""


def _first(doc, pattern):
    m = re.search(pattern, doc, re.S)
    return _text(m.group(1)) if m else ""


# A reader's remembered language ("hc-lang") is saved only when they press EN or CY (or the "read this in…" link), never just
# by opening a page. It never overrides an address: an English link opens in English and a cy/ link opens in Cymraeg, for
# everyone. The one exception is the bare home page (typing historyofwales.cymru), which takes a reader who chose Cymraeg
# to cy/, unless they came from another page of the site. On any other page a small bar offers the page in their language.
_STORED_OLD = 'try{if(localStorage.getItem("hc-lang")==="cy"){h.classList.add("cy");h.lang="cy"}}catch(e){}'
# It follows the page's own <link rel="alternate" hreflang="cy"> (never string surgery on the address, which once sent
# readers to /cy/cy/), and does nothing on a Welsh page or when the Welsh address is this one.
HOME_PREF = ('<script>(function(){try{var r=document.referrer,a=document.querySelector(\'link[rel="alternate"][hreflang="cy"]\'),'
             'u=a?a.href:location.origin+"/cy/";'   # this runs above the alternate links on the home page, so the Welsh home is the fallback
             'if(document.documentElement.lang==="en"&&/^\\/(index\\.html)?$/.test(location.pathname)&&localStorage.getItem("hc-lang")==="cy"&&!(r&&r.indexOf(location.origin+"/")===0))'
             'location.replace(u+location.search+location.hash)}catch(e){}})()</script>')
CY_HEAD = ('<base href="../">\n<script>(function(){var P=location.pathname,S=location.search,H=history,rs=H.replaceState,ps=H.pushState;'
           'function fx(u){return typeof u==="string"&&u.charAt(0)==="#"?P+S+u:u}'
           'H.replaceState=function(s,t,u){return rs.call(H,s,t,fx(u))};H.pushState=function(s,t,u){return ps.call(H,s,t,fx(u))};'
           'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||a.hasAttribute("hreflang"))return;var h=a.getAttribute("href")||"";'
           'if(h.charAt(0)==="#"){a.setAttribute("href",P+S+h);return}'
           'var u;try{u=new URL(h,document.baseURI).href.split("#")}catch(x){return}var N=function(x){return x.split("#")[0].replace(/\\/index\\.html(?=$|\\?)/,"/")};'
           'if(u.length>1&&N(u[0])===N(location.href)){a.setAttribute("href",P+S+"#"+u.slice(1).join("#"));return}'
           'if(/^[^:\\/?#]+\\.html([?#].*)?$/.test(h))a.setAttribute("href","cy/"+h.replace(/^index\\.html/,""))},true)})()</script>\n')

# EN / CY are real links to the other page's address (so they can be copied, opened in a new tab and followed by search
# engines). Pressing one remembers the choice and keeps the reader's place (#…) and choices (?…, such as filters or a planned day out) on the other page.
SWITCH_BUTTONS = ('<button type="button" id="lang-en" aria-pressed="true">EN</button>'
                  '<button type="button" id="lang-cy" aria-pressed="false">CY</button>')


def _switch(en_href, cy_href, here):
    def one(code, label, href, lang, title):
        cur = ' aria-current="true"' if code == here else ""
        return (f'<a id="lang-{code}" href="{href}" hreflang="{lang}" lang="{lang}" data-lang="{code}" title="{title}"{cur}>{label}</a>')
    # computers show the full names, phones keep EN / CY (Ifan, 24 Nov 2026; v6.css ".ln-l")
    return (one("en", '<span class="ln-s">EN</span><span class="ln-l">English</span>', en_href, "en", "Read this page in English")
            + one("cy", '<span class="ln-s">CY</span><span class="ln-l">Cymraeg</span>', cy_href, "cy", "Darllen y dudalen hon yn Gymraeg"))


SWITCH_JS = ('<script>(function(){var d=document,here=d.documentElement.lang==="cy"?"cy":"en",want=null;'
             'try{want=localStorage.getItem("hc-lang")}catch(e){}'
             # a browser set to Welsh, on an English page, by a reader who has never chosen: offer Cymraeg once (never a redirect)
             'var ask=0;if(!want&&here==="en"){var L=navigator.languages||[navigator.language||""];for(var i=0;i<L.length;i++)if(/^cy(-|$)/i.test(L[i]||""))ask=1;'
             'try{if(localStorage.getItem("hc-cyask"))ask=0;else if(ask)localStorage.setItem("hc-cyask","1")}catch(e){ask=0}if(ask)want="cy"}'
             'd.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[data-lang]");if(!a)return;'
             'try{localStorage.setItem("hc-lang",a.dataset.lang)}catch(x){}'
             'var h=a.getAttribute("href"),hs=location.hash,m;'
             'if(hs&&window.HCalt){var k=decodeURIComponent(hs.slice(1));if(HCalt[k])hs="#"+HCalt[k]}'
             'if(hs&&(m=/^#bz-(en|cy)-(.+)$/.exec(hs)))hs="#bz-"+a.dataset.lang+"-"+(a.dataset.lang==="en"?m[2].charAt(0):m[2]);'
             'if(a.dataset.lang!==here&&h.search(/[?#]/)<0&&(location.search||hs))a.setAttribute("href",h+location.search+hs)});'
             'var o=d.getElementById("lang-"+want);'
             'if(!o||want===here)return;try{if(sessionStorage.getItem("hc-hint"))return}catch(e){}'
             'var cy=want==="cy",b=d.createElement("div");b.className="lang-hint no-print";b.lang=want;'
             'b.innerHTML=\'<div class="wrap"><span>\'+(ask?"<b>Darllen yn Gymraeg?</b> Mae’r dudalen hon, a’r wefan i gyd, ar gael yn Gymraeg.":cy?"Mae’r dudalen hon ar gael yn Gymraeg.":"This page is also in English.")+\'</span>\''
             '+\'<a data-lang="\'+want+\'" hreflang="\'+want+\'" href="\'+o.getAttribute("href")+\'">\'+(cy?"Darllen yn Gymraeg":"Read it in English")+\' →</a>\''
             '+\'<button type="button" aria-label="\'+(ask?"Dim diolch":cy?"Cau":"Close")+\'">×</button></div>\';'
             'b.querySelector("button").onclick=function(){b.remove();try{sessionStorage.setItem("hc-hint","1")}catch(e){}};'
             'var m=d.getElementById("main")||d.querySelector("main");if(m)m.parentNode.insertBefore(b,m)})()</script>')

def _with_switch_js(doc):
    """The home, timeline, people and map pages are built without LANG_JS: give them the switch script too."""
    if SWITCH_JS in doc:
        return doc
    i = doc.rfind("</body>")
    return doc[:i] + SWITCH_JS + "\n" + doc[i:] if i >= 0 else doc + SWITCH_JS


# href and the Copy link buttons' data-copy, so a Welsh page copies its Welsh address (outside review, Ifan 22 Dec 2026)
_HEAD_IDS = re.compile(r'<(h[2-4])\b[^>]*\sid="([^"]+)"')
_LINK = re.compile(r'(\s(?:href|data-copy)=")([^"]*)(")')


def _cy_links(doc, name):
    # A "#part" link must name this page's own address, because <base href="../"> would send it to the English home page.
    # The home page's address is cy/, never cy/index.html: a link to cy/index.html#… from /cy/ reloaded the whole page
    # instead of scrolling (audit, November 2026). Anyone who did open /cy/index.html is kept on it by the click helper.
    here = "cy/" + ("" if name == "index.html" else name)

    def fix(m):
        h = m.group(2)
        if h.startswith("#"):
            return m.group(1) + here + h + m.group(3)
        if h == "./" or h.startswith(("./#", "./?")):   # the home page (see _home_links)
            return m.group(1) + "cy/" + h[2:] + m.group(3)
        if re.match(r"^[^:/?#]+\.html([?#].*)?$", h):
            return m.group(1) + "cy/" + h + m.group(3)
        return m.group(0)
    # only rewrite links outside scripts (scripts are handled by the click helper)
    return _outside_scripts(doc, lambda t: _LINK.sub(fix, t))


def _cy_bread(doc, base_url):
    """The breadcrumb trail in a Welsh page's structured data: Welsh addresses and the Welsh names shown on the page
    (outside review, 20 Nov 2026: Welsh pages pointed Google at the English ones)."""
    m = re.search(r'\{"@type":"BreadcrumbList","itemListElement":\[(.*?)\]\}', doc)
    if not m:
        return doc
    shown = re.search(r'<p class="crumbs">(.*?)</p>', doc, re.S)
    names = [_text(x) for x in re.findall(r'<(?:a|span)\b[^>]*class="l-cy"[^>]*>(.*?)</span>', shown.group(1), re.S)] if shown else []
    items = re.findall(r'\{"@type":"ListItem","position":(\d+),"name":("(?:[^"\\]|\\.)*"),"item":"([^"]*)"\}', m.group(1))
    if not items:
        return doc
    out = []
    for i, (pos, nm, url) in enumerate(items):
        if url.startswith(base_url) and not url.startswith(base_url + "cy/"):
            url = base_url + "cy/" + url[len(base_url):]
        if i == 0:
            nm = '"Hanes Cymru"'
        elif len(names) == len(items) - 1 and i < len(items) - 1:
            nm = json.dumps(names[i], ensure_ascii=False)
        elif i == len(items) - 1:
            t = re.search(r"<title>(.*?)</title>", doc, re.S)
            if t:
                nm = json.dumps(_html.unescape(t.group(1)).split(" · ")[0].strip(), ensure_ascii=False)
        out.append(f'{{"@type":"ListItem","position":{pos},"name":{nm},"item":"{url}"}}')
    return doc[:m.start(1)] + ",".join(out) + doc[m.end(1):]


def _outside_scripts(doc, fn):
    out, pos = [], 0
    for r in _RAW.finditer(doc):
        out.append(fn(doc[pos:r.start()]))
        out.append(doc[r.start():r.end()])
        pos = r.end()
    out.append(fn(doc[pos:]))
    return "".join(out)


def _word_gaps(doc):
    """A bold name followed straight by its date or note (<b>Bryn Celli Ddu</b><small>c. 3000 BC</small>) is read by a
    screen reader, and copied, as one word: "Bryn Celli Dduc. 3000 BC". These sit in block or flex boxes, where a space
    does not show, so one goes between them (site audit, November 2026)."""
    return _outside_scripts(doc, lambda t: re.sub(r"</(b|strong)><(small|span)\b", r"</\1> <\2", t))


def _home_links(doc):
    """Links to the home page say "./" (the address everyone uses, /), not "index.html": from / a link to index.html#chapters
    loaded the whole page again instead of scrolling to the chapters."""
    return _outside_scripts(doc, lambda t: re.sub(r'(\shref=")index\.html(?=["#?])', r"\1./", t))


def _swap_data_cy(doc):
    """Elements whose words a script swaps (data-cy="…") start out in Welsh on the Welsh page."""
    return re.sub(r'<([a-zA-Z0-9]+)(\s(?:[^<>]*?\s)?data-cy="([^"]*)"[^<>]*)>([^<]*)</\1>',
                  lambda m: f"<{m.group(1)}{m.group(2)}>{m.group(3)}</{m.group(1)}>", doc)


# An attribute that must speak one language (aria-label, title, placeholder, alt) is written "English‖Cymraeg" by the
# build (src: build.py and friends). Each page keeps only its own half, so a screen reader on the English page no longer
# hears "Search / Chwilio" (site audit, November 2026). Pages with no Welsh twin (404) keep both, as "English / Cymraeg".
_ATTR_BI = re.compile(r'(\s[\w:-]+=")([^"‖<>]*)‖([^"<>]*)(")')


def attr_lang(doc, lang=None):
    pick = {"en": lambda m: m.group(1) + m.group(2) + m.group(4), "cy": lambda m: m.group(1) + m.group(3) + m.group(4)}.get(
        lang, lambda m: m.group(1) + m.group(2) + " / " + m.group(3) + m.group(4))
    return _ATTR_BI.sub(pick, doc) if "‖" in doc else doc


_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
_PAGE_KINDS = {"Article", "WebPage", "CollectionPage", "ProfilePage", "Map", "AboutPage", "FAQPage", "ItemPage", "Book",
               "LearningResource", "Course", "Game", "DefinedTermSet", "ScholarlyArticle", "NewsArticle", "BlogPosting"}


def _cy_fields(node, lang):
    """(review list 9, no. 212) A JSON-LD entry may carry its Welsh words under "x-cy" (the Quick Answers' questions and
    answers, the A–Y's terms, with the Welsh page's section addresses): on the Welsh page they replace the English ones,
    on the English page they are dropped, so neither page shows "x-cy"."""
    if isinstance(node, list):
        for x in node:
            _cy_fields(x, lang)
    elif isinstance(node, dict):
        cy = node.pop("x-cy", None)
        for v in node.values():
            _cy_fields(v, lang)
        if lang == "cy" and isinstance(cy, dict):
            node.update(cy)


def _ld_lang(doc, lang, url, title=None, desc=None):
    """Each page's structured data in its own language (third outside review, 20 Nov 2026): the page's own entry says
    inLanguage "en-GB" on the English page and "cy" on the Welsh one, and on the Welsh page its headline (or name) and
    description are the Welsh ones shown in the <title> and description. The site-wide entries stay bilingual."""
    def fix(m):
        raw = m.group(2)
        try:
            data = json.loads(raw)
        except ValueError:
            return m.group(0)
        _cy_fields(data, lang)   # (review list 9, no. 212) nested Welsh fields ("x-cy") in on the Welsh page, out on the English
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        for n in nodes:
            if not isinstance(n, dict):
                continue
            own = n.get("url") == url or n.get("mainEntityOfPage") == url or str(n.get("@id", "")).split("#")[0] == url
            kinds = n.get("@type") if isinstance(n.get("@type"), list) else [n.get("@type")]
            if not own or "WebSite" in kinds:   # the site-wide WebSite stays ["en-GB", "cy"], on the home page too (audit 21 Dec 2026)
                continue
            if not any(k in _PAGE_KINDS for k in kinds):   # a Person, a Place...: only say which language the page is in
                if "inLanguage" in n:
                    n["inLanguage"] = "en-GB" if lang == "en" else "cy"
                if lang == "cy" and desc and n.get("description"):
                    n["description"] = desc
                continue
            n["inLanguage"] = "en-GB" if lang == "en" else "cy"
            if lang == "cy":
                if title:
                    key = "headline" if "headline" in n or "Article" in kinds else "name"
                    if n.get(key) and n.get(key) != title:
                        n.setdefault("alternativeHeadline" if key == "headline" else "alternateName", n[key])
                    n[key] = title
                if desc:
                    n["description"] = desc
        out = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        return m.group(1) + out + m.group(3)
    return _LD.sub(fix, doc)


SAME_WORDS_KINDS = ("library-", "text-")   # pages that print an old text in full, the same on both pages
CY_ANCHORS = {"saint-john-roberts": "sant-john-roberts"}   # English section id -> Welsh one, for links on Welsh pages
# Welsh editions that keep their own address in search, with language links both ways and a sitemap line (outside recheck, 10 Dec 2026)
OWN_WELSH = {"text-guto-r-glyn-soldiers-raglan.html", "text-guto-r-glyn-oswestry-powys.html", "text-guto-r-glyn-valle-crucis.html",
             "text-walter-map.html", "text-third-triads.html", "text-marwnad-llywelyn.html", "text-armes-prydein-fawr.html",
             # four more (outside audit, 11 Dec 2026)
             "text-y-gododdin.html", "text-canu-heledd.html", "text-canu-dewi.html", "text-goronwy-owen-awen.html"}


def _same_words(en, cy, share=0.6):
    """True when most of the Welsh page's words (in runs of five) are on the English page too."""
    def runs(doc):
        m = re.search(r"<main\b.*?</main>", doc, re.S)
        w = _html.unescape(re.sub(r"<[^>]+>", " ", _RAW.sub(" ", m.group(0) if m else doc))).lower().split()
        return {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}
    c = runs(cy)
    return bool(c) and len(c & runs(en)) >= share * len(c)


def split(pages, base_url, lang_boot, lang_js, tidy_title, tidy_desc):
    """Return the pages with Welsh twins added under cy/. `pages` maps file name to finished HTML."""
    out = {}
    boot = lang_boot.replace(_STORED_OLD, "")
    assert boot != lang_boot, "LANG_BOOT changed: update _STORED_OLD in welshpages.py"
    boot_en, boot_cy = boot, boot.replace('h.classList.add("js");', 'h.classList.add("js","cy");h.lang="cy";')
    for name, doc in pages.items():
        if name.endswith(".html"):
            doc = _word_gaps(_home_links(doc))
        if name in SKIP or "/" in name or not doc.lstrip().lower().startswith("<!doctype html"):
            out[name] = attr_lang(doc)
            continue
        en_url, cy_url = base_url + name, base_url + "cy/" + name
        if name == "index.html":
            en_url, cy_url = base_url, base_url + "cy/"
        # the switch's links: on the English page they are relative to it; the Welsh page has <base href="../">
        en_href = cy_href = en_href_from_cy = name if name != "index.html" else "./"
        cy_href_from_en = cy_href = "cy/" + (name if name != "index.html" else "")
        alt = (f'<link rel="alternate" hreflang="en" href="{en_url}">\n<link rel="alternate" hreflang="cy" href="{cy_url}">\n'
               f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n')

        # English
        en = attr_lang(_strip_lang(doc, "l-cy"), "en")
        en = re.sub(r'(<link rel="canonical" href="[^"]*">\n)', lambda m: m.group(1) + alt, en, count=1)
        en = en.replace(lang_boot, boot_en + (HOME_PREF if name == "index.html" else ""), 1).replace(lang_js, SWITCH_JS, 1)
        en = _with_switch_js(en.replace(SWITCH_BUTTONS, _switch(en_href, cy_href_from_en, "en"), 1))
        en = en.replace('<meta property="og:locale:alternate" content="cy_GB">\n', "", 1)
        # Bing reads the page language from this tag more than from hreflang (Ifan, 25 Nov 2026: English searchers to English pages)
        en = en.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<meta http-equiv="content-language" content="en">\n', 1)
        out[name] = en = _ld_lang(en, "en", en_url)

        # Cymraeg
        cy = attr_lang(_strip_lang(doc, "l-en"), "cy")
        cy = _swap_data_cy(cy)
        h1 = _first(cy, r"<h1\b[^>]*>(.*?)</h1>")
        lede = _first(cy, r'<p class="lede"[^>]*>(.*?)</p>') or _lede_cy(cy)
        en_title = _first(doc, r"<title>(.*?)</title>")
        if name == "index.html" or not h1:
            title = en_title.replace("History of Wales", "Hanes Cymru") if name != "index.html" else "Hanes Cymru: o’r bobl gyntaf hyd heddiw"
        else:
            title = h1 if "Hanes Cymru" in h1 else f"{h1} · Hanes Cymru"
        mine = SEO_CY.get(name) or (None, None)
        if mine[0]:
            title = mine[0]
        if name in TITLES_CY:   # hand-written ones win
            title = TITLES_CY[name] + _SUFFIX_CY
        title = tidy_title(title)
        desc = DESCS_CY.get(name) or mine[1] or lede
        if desc and len(desc) < 50 and not (DESCS_CY.get(name) or mine[1]):   # a full sentence, never "Tref lo yng Nghwm Rhymni." alone (site check, 7 Dec 2026)
            both = (f"{h1} {desc}" if h1.endswith(("?", "!", ".")) else f"{h1}: {desc}") if h1 and h1 not in desc else desc
            longer = _lede_cy(cy) if len(both) < 50 else ""
            desc = both if len(both) >= 50 or len(longer) < 50 else longer
        desc = tidy_desc(desc) if desc else None
        if name == "index.html":
            desc = ("Hanes Cymru yn llawn o’r bobl gyntaf hyd heddiw: dros 9,000 o dudalennau yn Gymraeg ac yn Saesneg, "
                    "wedi’u hadrodd o’r cofnodion gwreiddiol gyda ffynonellau.")  # matches the English home summary (Ifan, 14 Dec 2026)  # under 160 characters; the live page count goes in after the split (build.py, site review 14 Dec 2026)
        cy = re.sub(r"<html lang=\"en\"([^>]*)>", lambda m: '<html lang="cy" class="cy"' + m.group(1) + ">", cy, count=1)
        cy = cy.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<meta http-equiv="content-language" content="cy">\n', 1)
        cy = re.sub(r"<title>.*?</title>", lambda m: f"<title>{_html.escape(title, quote=False)}</title>", cy, count=1, flags=re.S)
        cy = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{_html.escape(title)}">', cy, count=1)
        if desc:
            cy = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{_html.escape(desc)}">', cy, count=1)
            cy = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{_html.escape(desc)}">', cy, count=1)
        cy = cy.replace('<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="cy_GB">',
                        '<meta property="og:locale" content="cy_GB">', 1)
        cy = cy.replace(f'<meta property="og:url" content="{en_url}">', f'<meta property="og:url" content="{cy_url}">', 1)
        cy = cy.replace(f'"{base_url}{name}"', f'"{cy_url}"').replace('"inLanguage":["en","cy"]', '"inLanguage":"cy"').replace('"inLanguage": ["en", "cy"]', '"inLanguage": "cy"')
        # the Welsh page's own WebPage entry has the Welsh address; the subject (#main) stays shared (whole-site audit, 16 Dec 2026, M03)
        cy = cy.replace(f'"{base_url}{name}#page"', f'"{cy_url}#page"')
        cy = cy.replace(lang_boot, boot_cy, 1).replace(lang_js, SWITCH_JS, 1)
        cy = re.sub(r'<link rel="canonical" href="[^"]*">\n', lambda m: f'<link rel="canonical" href="{cy_url}">\n' + alt, cy, count=1)
        cy = re.sub(r'<meta property="og:image:alt" content="[^"]*">', lambda m: f'<meta property="og:image:alt" content="{_html.escape(title)}">', cy, count=1)
        cy = re.sub(r'<meta name="twitter:image:alt" content="[^"]*">', lambda m: f'<meta name="twitter:image:alt" content="{_html.escape(title)}">', cy, count=1)   # in Cymraeg too (site review, 4 Dec 2026)
        if name == "index.html":  # the home page's own entry in the structured data (the site-wide entries stay as they are)
            cy = cy.replace(f'"@id":"{base_url}#webpage","url":"{base_url}","name":"History of Wales · Hanes Cymru"',
                            f'"@id":"{cy_url}#webpage","url":"{cy_url}","name":"Hanes Cymru · History of Wales"', 1)
            cy = cy.replace('"inLanguage":["en-GB","cy"],"primaryImageOfPage"', '"inLanguage":"cy","primaryImageOfPage"', 1)
            cy = cy.replace('aria-label="Cymru: the history of Wales"', 'aria-label="Cymru: hanes Cymru"', 1).replace('<span class="sr-only">: the history of Wales</span></h1>', '<span class="sr-only">: hanes Cymru</span></h1>', 1)
        cy = _cy_bread(cy, base_url)
        cy = _ld_lang(cy, "cy", cy_url, h1 if h1 and name != "index.html" else (title[:-len(_SUFFIX_CY)] if title.endswith(_SUFFIX_CY) else title), desc)
        cy = _cy_links(cy, name)
        cy = _with_switch_js(cy.replace(SWITCH_BUTTONS, _switch(en_href_from_cy, cy_href, "cy"), 1))  # after _cy_links, so EN stays English
        cy = cy.replace("<head>\n", "<head>\n" + CY_HEAD, 1)
        cy = cy.replace('<link rel="manifest" href="manifest.webmanifest">', '<link rel="manifest" href="manifest-cy.webmanifest">', 1)  # installs as Hanes Cymru, opens /cy/
        # Welsh pages offer the Welsh feed, feed-cy.xml (site check, 24 Nov 2026), and the English one labelled as English.
        # No hreflang on feed links (site check, 23 Nov 2026: search engines could read one as another version of the page).
        cy = cy.replace('<link rel="alternate" type="application/atom+xml" title="History of Wales: what’s new and on this day" href="' + base_url + 'feed.xml">',
                        '<link rel="alternate" type="application/atom+xml" title="Hanes Cymru: beth sy’n newydd a’r dydd hwn (yn Gymraeg)" href="' + base_url + 'feed-cy.xml">\n'
                        '<link rel="alternate" type="application/atom+xml" title="History of Wales: what’s new (in English)" href="' + base_url + 'feed.xml">', 1)
        cy = cy.replace('<a class="btn" href="feed.xml">', '<a class="btn" href="feed-cy.xml" hreflang="cy" type="application/atom+xml">')
        cy = _share_cy(_cite_cy(cy, name, base_url, h1), name)
        # Every Cymraeg edition of an old text or a Library chapter now keeps its own address in search, with language
        # links both ways and its own sitemap line (outside audits, 10 and 11 Dec 2026: the 30 Nov rule pointed them to
        # the English page; OWN_WELSH above was the first step, and the second 11 Dec audit asked for all of them).
        for k, v in CY_ANCHORS.items():   # a section whose Welsh heading gives it a Welsh id
            cy = cy.replace(f'#{k}"', f'#{v}"')
        out["cy/" + name] = cy
    _unique_titles(out, tidy_title)
    return out


_PEOPLE_WORDS = re.compile(r"\b(?:the Welsh|the Cymry|Welsh|Cymry|Cymraeg)\b")


def _cite_en(en):
    """The citation names the page as its own heading does when the search title differs only by "Welsh" for "Cymry" or
    "Cymraeg"; data-keep tells site.js to leave it (outside audit, 27 Dec 2026, J72)."""
    h1, m = _first(en, r"<h1\b[^>]*>(.*?)</h1>"), re.search(r'<span class="ct-t">([^<]*)</span>', en)
    title = (_first(en, r"<title>(.*?)</title>") or "").split(" · ")[0].strip()
    plain = lambda s: _PEOPLE_WORDS.sub("~", re.sub(r"\s+", " ", _html.unescape(s))).casefold()
    if not (h1 and m) or _html.unescape(h1) == _html.unescape(title) or plain(h1) != plain(title):
        return en
    t = _html.escape(_html.unescape(h1), quote=False)
    return re.sub(r'<span class="ct-t">[^<]*</span>', lambda _: f'<span class="ct-t" data-keep>{t}</span>', en)


def cite_en(pages):
    """Run after the Cymraeg / Cymry rule, which gives the headings their final words."""
    return {n: _cite_en(t) if isinstance(t, str) and n.endswith(".html") and not n.startswith("cy/") else t for n, t in pages.items()}


def _share_cy(cy, name):
    """The Facebook share link on a Cymraeg page carries the Cymraeg address with no script needed (outside audit, 27 Dec 2026, J20)."""
    import routes
    from urllib.parse import quote
    en, own = (quote(routes.url_for(n), safe="") for n in (name, "cy/" + name))
    return re.sub(r'(sharer\.php\?u=https%3A%2F%2F[\w.-]+)' + re.escape(en) + '"', lambda m: m.group(1) + own + '"', cy)


def _cite_cy(cy, name, base_url, h1):
    """'Dyfynnu'r dudalen hon' on a Welsh page gives the Welsh title and the /cy/ address, even before site.js runs
    (site check, 23 Nov 2026: it gave the English ones)."""
    if 'class="ct-u"' not in cy:
        return cy
    import routes
    url = base_url.rstrip("/") + routes.url_for("cy/" + name)
    cy = re.sub(r'<span class="ct-u">[^<]*</span>', f'<span class="ct-u">{_html.escape(url)}</span>', cy)
    t = _html.escape(h1 or "", quote=False)
    if t:
        cy = re.sub(r'<span class="ct-t">[^<]*</span>', lambda m: f'<span class="ct-t">{t}</span>', cy)
    return cy


# A Welsh title comes from the page's heading, so two pages on one subject shared a title: the person and their event
# (Owain Gwynedd), the legend and its Mabinogi guide, an age and its teacher pack. The audit of November 2026 found 56.
# Where titles clash, each page of these kinds says what it is; an event gives its year, as the English title does.
_KIND_CY = {"battle-": "brwydr", "pack-": "pecyn i athrawon", "trail-": "llwybr", "story-": "erthygl", "legend-": "y chwedl",
            "mabinogi-": "canllaw i’r chwedl", "topic-": "canllaw"}
_KIND_CY_MORE = {"event-": "y digwyddiad", "book-": "y llawysgrif", "text-": "y testun", "place-": "y safle", "town-": "y dref", **_KIND_CY}
_SUFFIX_CY = " · Hanes Cymru"


def _year_cy(en_title, desc_cy=""):
    m = re.search(r"\(([^()]*\d[^()]*)\)(?: · [^·]*)?$", en_title)
    if not m:   # "The Book of Llandaf Written, c. 1125", "Owain Gwynedd Becomes King, 1137: …": the year inside the words
        m = re.search(r"\b((?:c\. )?(?:AD )?\d{3,4}(?:–\d{2,4})?(?: BC)?)\b", en_title) or re.search(r"\b((?:tua )?\d{3,4}(?: CC)?)\b", desc_cy)
    if not m:
        return ""
    y = m.group(1).replace("c. ", "tua ").replace(" BC", " CC").replace("AD ", "OC ")
    return f" ({y})"


def _set_title(doc, title):
    doc = re.sub(r"<title>.*?</title>", lambda m: f"<title>{_html.escape(title, quote=False)}</title>", doc, count=1, flags=re.S)
    doc = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{_html.escape(title)}">', doc, count=1)
    doc = re.sub(r'<meta property="og:image:alt" content="[^"]*">', lambda m: f'<meta property="og:image:alt" content="{_html.escape(title)}">', doc, count=1)
    return re.sub(r'<meta name="twitter:image:alt" content="[^"]*">', lambda m: f'<meta name="twitter:image:alt" content="{_html.escape(title)}">', doc, count=1)


def _unique_titles(out, tidy_title):
    def title_of(doc):
        return _first(doc, r"<title>(.*?)</title>")

    for _round in range(2):
        seen = {}
        for name, doc in out.items():
            if name.startswith("cy/"):
                seen.setdefault(title_of(doc), []).append(name)
        clashes = [names for names in seen.values() if len(names) > 1]
        if not clashes:
            return
        for names in clashes:
            for name in names:
                page = name[3:]
                head = title_of(out[name])
                head = head[: -len(_SUFFIX_CY)] if head.endswith(_SUFFIX_CY) else head
                en = title_of(out.get(page, ""))
                if _round == 0:
                    kind = next((v for k, v in _KIND_CY.items() if page.startswith(k)), None)
                    if page.startswith("event-"):
                        new = head + _year_cy(en, _first(out[name], r'<meta name="description" content="([^"]*)"'))
                    elif kind:
                        new = f"{head}: {kind}"
                    else:
                        continue
                else:   # still the same: two people with one Welsh name (Caradog) also give their English name
                    en_name = en.split(" · ")[0]
                    if page.startswith("person-"):   # "Caradog: king of …": the name only
                        en_name = en_name.split(": ")[0]
                    book = re.search(r" o ([^.:]{4,60})\.$", _first(out[name], r'<meta name="description" content="([^"]*)"'))
                    if page.startswith("library-") and book:   # one chapter in two old histories: say which book
                        new = f"{head} ({book.group(1)})"
                    elif not page.startswith("person-"):   # never an English title in brackets on a Welsh page (titles check, 24 Nov 2026)
                        kind = next((v for k, v in _KIND_CY_MORE.items() if page.startswith(k)), None)
                        if not kind:
                            continue
                        new = f"{head}: {kind}"
                    elif not en_name or en_name == head:
                        continue
                    else:
                        new = f"{head} ({en_name})"
                if new != head:
                    out[name] = _set_title(out[name], tidy_title(new + _SUFFIX_CY))


def pair_ids(en, cy):
    """[(heading level, id), ...] of the two pages -> ({English id: Welsh id} where they differ, [ids with no partner]).
    A section with the same id on both pages is the same section, wherever it stands; it is never paired with another. Between
    two such sections, headings are paired in order, but only where both pages have the same run of heading levels. A section
    one language has and the other has not is left without a partner, and the rest still pair (item 17, 23 Dec 2026)."""
    shared = {i for _, i in en} & {i for _, i in cy}
    def runs(hs):
        out, last = {}, ""
        for lv, i in hs:
            if i in shared:
                last = i
            else:
                out.setdefault(last, []).append((lv, i))
        return out
    a, b, pairs, lone = runs(en), runs(cy), {}, []
    for k in dict.fromkeys([*a, *b]):
        x, y = a.get(k, []), b.get(k, [])
        if [lv for lv, _ in x] == [lv for lv, _ in y]:
            pairs.update({i: j for (_, i), (_, j) in zip(x, y)})
        else:
            lone += [i for _, i in x + y]
    return pairs, lone


def alt_ids(pages):
    """18. Sections whose English and Welsh headings give them different ids (/en/ages/roman#roads-across-the-hills,
    /cy/oesoedd/roman#ffyrdd-dros-y-bryniau): each page gets the other language's id for each, so the language switch keeps
    the reader's place (outside review, Ifan 22 Dec 2026). Run late in the build, once every heading has its final id."""
    alone = []
    for name in [n for n in pages if n.endswith(".html") and not n.startswith("cy/")]:
        en, cy = pages.get(name), pages.get("cy/" + name)
        if not isinstance(en, str) or not isinstance(cy, str):
            continue
        ids_en, ids_cy = _HEAD_IDS.findall(en), _HEAD_IDS.findall(cy)
        pairs, lone = pair_ids(ids_en, ids_cy)
        if lone:
            alone.append(f"{name} ({', '.join(lone[:3])})")
        if not pairs:
            continue
        js = lambda m: "<script>window.HCalt=" + json.dumps(m, ensure_ascii=False, separators=(",", ":")) + "</script>\n</body>"
        pages[name] = en.replace("</body>", js(pairs), 1)
        pages["cy/" + name] = cy.replace("</body>", js({b: a for a, b in pairs.items()}), 1)
    if alone:
        print(f"Language switch: sections with no partner in the other language on {len(alone)} page(s), so the switch opens the top of the page there: {'; '.join(alone[:8])}")
    return pages
