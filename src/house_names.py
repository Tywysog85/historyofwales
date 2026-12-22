"""The house names in the words around a page's own text (outside audit, 22 Dec 2026, F059 and F060).

The region and place-name rules (src/region_rule.py, src/placename_rule.py) work on the reading text. This one follows them
into the places they never reached: the notes beside the sources, quotations, picture descriptions, search descriptions and
the hidden labels Google reads.
  - "north Wales" and "south Wales" in lower case, quotations included (Ifan, 11 Dec 2026).
  - Eryri, Yr Wyddfa and Bannau Brycheiniog in the source notes listed in NOTES, checked one by one for whether the mountain or
    the land is meant.
Left as written: names (North Wales Police, the South Wales Borderers, University of South Wales, "Justice of South Wales"),
titles of books, articles and pictures, headings in Title Case, verse and its translation, and the Library's old books.
"""
import re

import cymraeg_rule as CYR
import placename_rule as PLN

# (words in the note, words to use, the notes)
NOTES = [
    ("the summit of Snowdon", "the summit of Yr Wyddfa", "f13a-lewis-beddgelert"),
    ("Snowdonia (1951) and the Brecon Beacons (1957)", "Eryri (1951) and Bannau Brycheiniog (1957)", "g84-pcnpa-about"),
    ("the highest rocks of Snowdon (Eryri)", "the highest rocks of Eryri", "g36-rbge-lloydia"),
    ("the Brecon Beacons National Park", "Bannau Brycheiniog National Park", "d1s-brecon-official erw-nce g73-indep-bethlehem"),
    ("in the Snowdonia National Park", "in Eryri National Park", "g77-aber-village"),
    ("Jefferson’s Snowdon tradition", "Jefferson’s tradition about Yr Wyddfa", "usp-walescom"),
    ("Snowdonia being the old seat", "Eryri being the old seat", "ca-hnn"),
    ("the mountains of Snowdon", "the mountains of Eryri", "b3h-evans-tenby"),
    ("his Snowdonia childhood", "his childhood in Eryri", "pm-thpw-dwb"),
    ("the Snowdon mountains", "the mountains of Eryri", "f20a-bradley-1401 f22b-brad-1400 gw-brad-1401exp"),
    ("the old Snowdon café", "the old café on Yr Wyddfa", "g51-bbc-snowdoncafe"),
    ("A Snowdon tradition", "A tradition in Eryri", "b3a-wcd-camlan"),
    ("the Snowdon range", "the mountains around Yr Wyddfa", "cb23-lewis-llanrug"),
    ("Snowdonia", "Eryri", """acu-cadw-bodowyr b3g-morris-bere bm-morris-1295 bt3-madog-dwb ca-morris cb17-lloyd-1073 cb17-lloyd-1277 cb25-lloyd-arfon cf-dclw-lloyd2
co-llain-museum csn-her ct-coflein-dolwyddelan d2s-coflein-capelgarmon db-morris-1283 ddw-gardner dn-cdpq dw-lynch dw-morris-dafydd ep10-db-ponies
f11c-pennant-marged f15b-dwb-north f16a-cadw-brondanw f16a-dwb-clough-father f16a-lloyd2-1075 f16b-lewis-eglwysrhos f25c-lloyd2-1282 f28c-evans-1461
f30c-ll1-mona f7a-coflein-pygcamp g05-coflein-dolbadarn g05-coflein-irfon g05-dwb-owaingoch g07-coflein-irfon g07-dwb-owaingoch g07-lloyd-1277
g24-dwb-north g2a-dwb-jasper g43-aac-pyg g43-lloyd-ordovices g46-dwb-jasper g57-bbc-hopkins-snowdon g59-brecon-gedwards g64-wcd-emrys g64-wcd-myrddin
g81-morris-1283 g84-cnp-pembs gfd-pennant k5-dnb-owain lg3-wcd-emrys lp-dolbadarn-coflein pg-madog-dwb pl-historia-brittonum pm-kyff-dwb pm-thpw-dwb
pt1222b-wcd-cawlwyd pt1222b-wcd-trystan rfc-fc-walking rh-lloyd2-1241 rh-lloyd2-robert senedd-peckham-1282 sp-merin-enwogion-gwaelod t1b-lloyd2-1211
t1b-lloyd2-1241 t1b-lloyd2-1245 t1b-lloyd2-1255 t1c-brad-157 t1c-lloyd-1275 t1c-lloyd-1282 t2a-morris-1287 tb26-lloyd-1211 tf-ndastrat tf-sea
v16c7-houlder-rhiw v17b2-morris-1294 w18b7-lloyd-761 yb-morris-siege"""),
    ("Snowdon", "Eryri", """aib-ll2-1095 aib-ll2-1146 b3b-lloyd-isolation b3g-morris-dryslwyn b3g-morris-moelydon b3h-brad-grey2 b3h-evans-twthill b3h-usk-1401
bk-morgan-norman-snowdon bk-welsh-art-of-war-refuge cb04-usk-1401 cb20-clark-1294 cb26-lloyd-1095 cf-rhuf-lloyd-v1 ct-peckham cw-morris-1277
dw-morris-dafydd f11b-lewis-dolwyddelan f13a-lewis-beddgelert f14b-lloyd2-1095 f16a-lloyd2-1257 f16c-lloyd2-diserth f17a-lloyd2-1094
f17c-lewis-hawarden f20b-lloyd1-mercia f23b-guest-lludd f23b-lloyd2-1094 f27b-guest-lludd f28a-lloyd-offa f28c-lloyd1-rhodri f5c-lloyd1-offa
g23-lewis-criccieth g24-lewis-llanfairfechan g2b-adam-chron g34-lloyd-gruffudd g45-lloyd1-mercia g4b-lloyd-1257b lg3-lludd lr-country-stephenson
mg-asc-1095 n057-ll1-rhodri rh-lloyd2-1063 t10e5-usk-letters t1a-lloyd-1257 t1a-usk t1b-brad-mortimer t1c-lloyd-1275 t2b-lloyd-1256 t2b-lloyd-1277
t2b-usk-1401 t2c-brad-pilleth t3pa-bradley-ransom t3pa-usk-1401 tbkd1-dream tk0112c-lloyd-end v16c7-lewis-rhiw v17b2-morris-1294 yb-morris-siege"""),
    ("Snowdon", "Yr Wyddfa", """aib-ll2-sf2 b3a-wcd-camlan bk-welsh-art-of-war-paris cf-arl-lloyd-v2 db-nmw-wilson ddw-gardner f11c-pennant-marged f12a-lewis-llanberis
f12c-lewis-clynnog f13a-lewis-beddgelert f13a-lewis-towyn f16a-cadw-brondanw f17c-lewis-dolgellau f17c-lewis-hawarden f25a-lewis-llandderfel
f26a-lewis-llanberis f29b-lloyd-aberconwy f2c-lewis-beddgelert g05-lewis-hawarden g23-bbc-hafod g23-dp-smr g23-lewis-llanberis g51-bbc-snowdoncafe
g57-bbc-hopkins-snowdon g57-ind-hopkins-snowdon g60-bbc-everest g73-rb-brynygefeiliau g81-unesco-slate ha-brad-court ha-tay-tour m11-lewis-curig
pt1222b-wcd-giants pv-lhuyd-dwb pv-marged-dwb rv6-nt-hafodyllan t10t4b-stj-dinorwic t1c-brad-157 t2c-morrice t3d-lewis-llanllyfni ti3011a-mylife2
tp3-hp-capelcurig"""),
]

_NOTE_MAP = {}
for _a, _b, _ids in NOTES:
    for _i in _ids.split():
        _NOTE_MAP.setdefault(_i, []).append((_a, _b))

_NS = re.compile(r"(?<![\w-])(North|South|north|south)( and | or | nor | to |–| & )?(North|South|north|south)?( Wales)\b(?!(?:[’']s?)? [A-Z]|-[A-Z])")
# an office, a body or a title made with "of": "Justice of South Wales", "the University of South Wales"; never "Trahaearn of north Wales"
_KEEP_BEFORE = re.compile(r"(?:\bNew |\b(?:University|Universities|Colleges?|Justices?|Justiciars?|Chamberlains?|Princes?|Princess|Kings?|Queen|Lady|Lords?|Marquess|"
                          r"Admiral|Vice-Admiral|President|Principality|Province|Parliament|Council|Committee|Commission|Commissioners?|Attorney-General|General|Tribes|Bank|"
                          r"Museum|Library|Archives?|Association|Society|Union|Federation|Institute|Court|Conference|Synod|Diocese|Map|Survey|Grandmaster|Chief|Warden|Steward|"
                          r"Auditor|Receiver|Surveyor|Inspector|Bishop|Baron|History|State|Institution|Wonders|Associations|Exchequer|Sessions|March|Marches|Economy|Canals|Cromlechs|Abbeys and Churches) (?:of|for) (?:the )?)$")
_START = re.compile(r"(?:^|[.!?:]\s+|[.!?:]\s*[‘“\"]|[¶|]\s*)[‘“\"(]?$")
_PERSON = re.compile(r"\b(?:Owain|Owen|Rhys|Cadwaladr|Maredudd|Meredydd|Meredyth|Cadfan|Cadvan|Trahaearn|Gruffudd|Gruffydd|Llywelyn|Hywel|Anarawd|Dinevor|Dinefwr|Aberfrau|Aberffraw|Aberfraw) (?:of|in) $")
_WORDS = re.compile(r"[\w’'.&-]+|[^\w\s]")
_SMALL = {"of", "in", "and", "the", "for", "to", "from", "on", "at", "a", "an", "with", "by", "&"}
COUNT = {"ns": 0, "notes": 0, "labels": 0}


def _title_like(s, a, b):
    """The words around s[a:b] are a title in Title Case ("The Romans in North Wales"): three or more capital words in one run."""
    n = 0
    for w in reversed(_WORDS.findall(s[max(0, a - 120):a])):
        if w.lower() in _SMALL or w in ("North", "South", "Wales"):
            continue
        if not w[0].isupper():
            break
        n += 1
    for w in _WORDS.findall(s[b:b + 80]):
        if w.lower() in _SMALL or w in ("North", "South", "Wales"):
            continue
        if not w[0].isupper():
            break
        n += 1
    return n >= 3


def ns(s):
    """"North Wales" -> "north Wales" in one piece of text, names and titles kept."""
    if " Wales" not in s or ("North" not in s and "South" not in s):
        return s

    def f(m):
        if bool(m.group(2)) != bool(m.group(3)):   # "South to Wales" is not a region
            return m.group(0)
        if re.match(r", Told| \(1[78]\d\d\)", s[m.end():]) or not _PERSON.search(s[:m.start()]) and (_KEEP_BEFORE.search(s[:m.start()]) or _title_like(s, m.start(), m.end())):
            return m.group(0)
        first = m.group(1) if _START.search(s[:m.start()]) else m.group(1).lower()   # a sentence keeps its capital
        new = first + (m.group(2) or "") + (m.group(3) or "").lower() + m.group(4)
        COUNT["ns"] += new != m.group(0)
        return new
    return _NS.sub(f, s)


def fix_notes(S):
    """The notes beside the sources, in both languages (an English quotation in a Cymraeg note too)."""
    for k, c in S.items():
        note = c.get("note")
        if not note:
            continue
        new = [ns(n) if isinstance(n, str) else n for n in ((note,) if isinstance(note, str) else note)]
        for a, b in _NOTE_MAP.get(k, ()):
            if isinstance(new[0], str) and a in new[0]:
                COUNT["notes"] += 1
                bits, _ = CYR._split_quotes(new[0], 0)   # the note's own words only: a quotation keeps its Snowdon
                new[0] = "".join(re.sub(re.escape(a) + r"(?!\w)", b, t) if ok else t for t, ok in bits)
        new = new[0] if isinstance(note, str) else tuple(new)
        if new != note:
            c["note"] = new


_TAG = re.compile(r"<!--.*?-->|<(script|style)\b.*?</\1>|<(/?)([a-zA-Z][\w-]*)([^>]*)>", re.S)
_VOID = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "path", "circle", "rect", "line", "use", "ellipse", "polygon", "polyline", "stop"}
_SKIP_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "title", "i", "em", "cite", "code", "nav", "footer", "textarea", "button"}
_SKIP_CLS = re.compile(r'class="[^"]*(?<![\w-])(cite-t|ct-t|cite-by|cite-nj|cite-njw|ref-w|ref-d|keep-case|keep-place|lib-text|verse|pb-o|pb-t|pf-o|pf-t|toc|toc-list|pic-cr|hero-credit|page-refs|crumbs)(?![\w-])')
_ATTR = re.compile(r'(\salt=")([^"]*)(")')
_META = re.compile(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)(")')
_LDJSON = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
_LDSTR = re.compile(r'("(?:description|text|abstract|caption)":\s*")((?:[^"\\]|\\.)*)(")')


def _body(html):
    out, stack, pos = [], [], 0

    def text(s):
        return s if any(k for _, k in stack) else ns(s)
    for m in _TAG.finditer(html):
        out.append(text(html[pos:m.start()]))
        pos = m.end()
        tag = m.group(0)
        name = (m.group(3) or "").lower()
        if name and not m.group(2) and "Wales" in tag:
            tag = _ATTR.sub(lambda a: a.group(1) + ns(a.group(2)) + a.group(3), tag)
        out.append(tag)
        if not name:
            continue
        if m.group(2):
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    del stack[i:]
                    break
        elif name not in _VOID and not m.group(4).rstrip().endswith("/"):
            stack.append((name, name in _SKIP_TAGS or bool(_SKIP_CLS.search(m.group(4))) or name == "a" and "noopener" in m.group(4)))   # a link to a source outside keeps its title
    out.append(text(html[pos:]))
    return "".join(out)


def fix_page(name, html):
    """One finished page, English or Cymraeg."""
    if not name.endswith(".html") or not ("Wales" in html or "Snowdon" in html or "Brecon Beacons" in html):
        return html
    cy = name.startswith("cy/")

    def ld(m):
        def one(q):
            t = ns(q.group(2))
            if not cy and re.search(r"Snowdon|Brecon Beacons", t):   # the answer Google reads says the name the page says
                t = PLN.fix_text(t, "", False) if not re.search("[‘“][^’”]*(?:Snowdon|Brecon Beacons)", t) else t
                COUNT["labels"] += t != q.group(2)
            return q.group(1) + t + q.group(3)
        return m.group(1) + _LDSTR.sub(one, m.group(2)) + m.group(3)
    html = _LDJSON.sub(ld, html)
    html = _META.sub(lambda m: m.group(1) + ns(m.group(2)) + m.group(3), html)
    if re.match(r"(?:cy/)?(?:library-|llyfrgell-)", name):
        return html   # an old book keeps its own words
    b = html.find("<body")
    return html if b < 0 else html[:b] + _body(html[b:])


def report():
    return (f"House names in notes, quotations and hidden labels (src/house_names.py): north/south Wales {COUNT['ns']:,}, "
            f"Eryri/Yr Wyddfa/Bannau Brycheiniog in {COUNT['notes']} source note(s) and {COUNT['labels']} hidden label(s)")
