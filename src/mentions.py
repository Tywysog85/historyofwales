"""People and places named in a long read link to their own pages (outside navigation review, Ifan 28 Nov 2026, item 12).

The first time a long read names a person, a historic place or a town that has a page of its own, the name becomes a
link to that page, in the English text and in the Welsh text alike. Only words inside paragraphs are touched: never a
heading, a picture caption, a link already there, or the sources beside the claims. Each name is linked once per
language. A small "People and Places in This Story" panel after the text lists them all.

Names come from the search index (search_index() in build.py), so every person, place and town page counts. A name
must be two words or more, or one word of six letters or more, so short words that are also English words are left.
"""
import html as _html
import re

_NAMES = {}   # "en" / "cy" -> (compiled regex, {name: (href, en, cy, kind)})
SKIP_ONE_WORD = {"Britain", "Wales", "England", "Ireland", "Scotland", "London", "Europe", "Cymru", "Lloegr", "Prydain", "Iwerddon", "Rhufain",
                 "Rome", "France", "America", "Albion", "Normandy", "Brittany", "Valley", "Nelson", "Camber", "Montgomery", "Holywell", "Knighton", "Llydaw", "Llundain", "Gwynedd", "Powys", "Morgannwg", "Gwent", "Dyfed"}


# Many Cymry share a name ("Thomas Jones", "David Jones", "William Williams"): a farmer of 1813 is not the painter born in
# 1895 (outside review, 7 December 2026, item 1). A person whose name ends in one of these surnames is linked only when
# the same paragraph names a year inside that person's own life; otherwise the name stays plain text.
COMMON = {"Jones", "Davies", "Davis", "Williams", "Thomas", "Evans", "Roberts", "Hughes", "Lewis", "Morgan", "Griffiths", "Griffith",
          "Edwards", "Owen", "Owens", "Lloyd", "Price", "Rees", "Rhys", "Jenkins", "Powell", "Phillips", "James", "Richards", "Parry",
          "Pugh", "Bowen", "Vaughan", "Howells", "Howell", "Watkins", "Harries", "Harris", "Morris", "Jenkin", "Prichard", "Pritchard",
          "Humphreys", "Ellis", "Llewelyn", "Llewellyn", "Matthews", "Rowlands", "Hopkins", "Walters", "Gwyn", "Wynn", "Wynne",
          "Hanbury"}  # the Pontypool ironmasters: John Hanbury (1664–1734) is not the shareholder of 1793
# A "bridge end" or a "new town" is found all over Wales: link these towns only when the story is plainly about them
# (Erwood's own bridge end is not the Glamorgan town, outside review 7 December 2026, item 2).
GENERIC = {"town-bridgend.html": r"Ogmore|Ogwr|Glamorgan|Morgannwg|Coity|Coety|Porthcawl|Maesteg|Laleston|Merthyr Mawr|Tondu",
           "town-newtown.html": r"Montgomery|Trefaldwyn|Robert Owen|Llanllwchaiarn|Severn valley|Dyffryn Hafren|Drenewydd|Pryce Jones",
           # Castell Coch above Ystradfellte (Fforest Fawr) is not Burges's castle at Tongwynlais (fact-check n14-02)
           "place-castell-coch.html": r"Tongwynlais|Burges|Bute|Taff's Well|Taff’s Well|Ffynnon Taf",
           # whole-site audit, 16 Dec 2026, H04: Bethesda chapels are all over Wales: link the quarry town only in its own story
           "town-bethesda.html": r"Ogwen|Penrhyn|Llandygai|Llandegai|Bangor|Caernarfon|Arfon|quarry|quarrymen|chwarel|chwarelwyr",}
# ...and towns not to link when the story is plainly about their namesake (whole-site audit, 16 Dec 2026, H04): Llanelli
# (Llanelly) parish by Gilwern in Breconshire; Clydach by Gilwern or Clydach Vale in the Rhondda, not Clydach on the Tawe
NOT_IF = {"town-llanelli.html": r"Gilwern|Llanelly|Clydach Gorge|Ceunant Clydach",
          # John Jones the astronomer is not John Jones, Shoni Sguborfawr of the Rebecca Riots (story-shoni-and-dai.html, 22 Dec 2026)
          "person-john-jones-seryddwr.html": r"Sguborfawr|Rebecca|Beca",
          # Steve Jones the geneticist is not Steve Jones the marathon runner (person-steve-jones-runner.html, 22 Dec 2026)
          "person-steve-jones.html": r"[Mm]arathon|[Aa]thlet|Nos Galan|[Rr]unner|[Rr]hedwr|[Rr]as ",
          # Sulien the Corwen saint is not Bishop Sulien of Llanbadarn, Rhygyfarch's father (17 Dec 2026)
          "person-sulien-sant.html": r"Llanbadarn|Rhygyfarch|[Bb]ishop Sulien|[Ee]sgob Sulien|St Davids|Tyddewi",
          "town-clydach.html": r"Gilwern|Llanelly|Brynmawr|Gelli-felen|Clydach Gorge|Ceunant Clydach|Clydach Ironworks|Gwaith Haearn Clydach|Rhondda|Tonypandy|Blaenclydach|Clydach Vale|Cwm Clydach"}
_ART = [""]
# A calling named beside a shared name must match the person's own page: "the photographer John Thomas" is not the
# harpist Pencerdd Gwalia, "the Reverend Robert Williams" is not the farmer-poet Robert ap Gwilym Ddu.
CALLINGS = [r"photograph", r"harp", r"paint|artist", r"mason|builder", r"farm", r"printer|publisher", r"poet|bard|prydydd",
            r"reverend|rev\.|minister|preacher|clergy|vicar|rector|curate|priest|bishop", r"doctor|surgeon|physician", r"engineer",
            r"miner|collier", r"drover|drovers|porthmon|porthmyn", r"soldier|captain|colonel|general", r"composer|musician|singer", r"architect", r"weaver|tailor|smith|carpenter|shoemaker",
            r"edit|scholar|antiquar|translat|golyg|argraffiad", r"squire|constable|archer|yswain|cwnstabl|saethwr", r"servant|\bgwas\b"]
BLURB = {}  # href -> the person's own short description, lower case
PAGES, _PAGE_TXT = {}, {}   # every page's html (for the home and bardic-name check), and its words once read
LIFE = {}   # href -> (first year, last year) of a person, from the search index "y"


def _life(y):
    y = (y or [""])[0] if isinstance(y, list) else (y or "")
    if "BC" in y or "CC" in y:
        return None
    ns = [int(n) for n in re.findall(r"(?<!\d)(\d{3,4})(?!\d)", y)]
    return (min(ns), max(ns)) if ns else None


PATRONYMIC = {"ap", "ab", "fab", "ferch", "verch", "mab"}


def ambiguous(n, kind):
    """A name many people bore: a common surname, or a patronymic like "Llywelyn ap Gruffudd" (the 1297 squire is not the
    prince who died in 1282, outside review 7 December 2026 afternoon, item 1)."""
    w = n.split()
    if kind != "person":
        return False
    return (2 <= len(w) <= 3 and w[-1] in COMMON) or (len(w) == 3 and w[1] in PATRONYMIC)


def _fits(href, ctx):
    life = LIFE.get(href)
    if not life:
        return False
    a, b = life
    if b - a < 15:   # only one year known ("fl. 1215"): allow a lifetime around it
        a, b = a - 40, b + 40
    return any(a <= int(y) <= b for y in re.findall(r"(?<![\d£,.])(\d{3,4})(?![\d,])", re.sub(r"\[\[[^\]]*\]\]", " ", ctx)))


def setup(index, pages):
    """index: the search index; pages: the page names the site has (a dict of page html, when the build passes it)."""
    if isinstance(pages, dict):
        PAGES.update(pages)
    for lang in ("en", "cy"):
        names = {}
        for x in sorted(index, key=lambda x: "(" in (x.get("a") or x["t"])):   # "Newport" is the Gwent town before "Newport (Pembrokeshire)"
            if x["k"] not in ("person", "place", "town") or "#" in x["u"] or x["u"] not in pages:
                continue
            ns = [x["t"] if lang == "en" else (x["c"] or x["t"])] + ([x["a"]] if lang == "en" and x.get("a") else [])   # a town's English name too
            for n in ns:
                n = re.sub(r"\s*\(.*?\)\s*$", "", _html.unescape(n).strip())   # "Llandaff (Llandaf)" -> "Llandaff"
                if not n or n in SKIP_ONE_WORD or (" " not in n and len(n) < 6):
                    continue
                names.setdefault(n, (x["u"], x.get("a") or x["t"], x["c"] or x["t"], x["k"]))
            if x["k"] == "person":
                LIFE[x["u"]] = _life(x.get("y"))
                b = x.get("b") or ""
                BLURB[x["u"]] = (" ".join(b) if isinstance(b, list) else str(b)).lower()
        alts = sorted(names, key=len, reverse=True)
        rx = re.compile(r"(?<![\w’'-])(" + "|".join(re.escape(a) for a in alts) + r")(?![\w-]|[’']r\b)") if alts else None
        _NAMES[lang] = (rx, names)


_TAG = re.compile(r"(<[^>]+>)")
_BLOCK = re.compile(r'<div class="prose (l-en|l-cy)" lang="(en|cy)">')
_NO = ("a", "h1", "h2", "h3", "h4", "figure", "figcaption", "sup", "button", "script", "style", "summary", "aside", "blockquote", "nav")


def _link_block(text, lang, own, seen):
    rx, names = _NAMES.get(lang, (None, {}))
    if not rx:
        return text
    out, stack_no, in_p = [], 0, 0
    _ART[0] = _TAG.sub(" ", text)
    paras = [(m.start(), m.end()) for m in re.finditer(r"(?s)<p\b[^>]*>.*?</p>", text)]
    pos = 0
    for part in _TAG.split(text):
        at, pos = pos, pos + len(part)
        ctx = next((_TAG.sub(" ", text[a:b]) for a, b in paras if a <= at < b), part)
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m:
                tag, close = m.group(2).lower(), m.group(1) == "/"
                if tag in _NO and not part.endswith("/>"):
                    stack_no += -1 if close else 1
                elif tag == "p":
                    in_p += -1 if close else 1
            out.append(part)
            continue
        if not part or stack_no > 0 or in_p <= 0 or "[[" in part:
            out.append(part if "[[" not in part else _cites(part, lang, own, seen, rx, names, ctx))
            continue
        out.append(_sub(part, lang, own, seen, rx, names, ctx))
    return "".join(out)


def _sub(part, lang, own, seen, rx, names, ctx=""):
    def one(m):
        h = names[m.group(1)][0]
        # never link a name that is only the start of a longer one: "Clydach" in "Clydach Vale" is another place
        if re.match(r"\s+[A-Z][a-zâêîôûŵŷ]|\s+(ab|ap|fab|ferch|verch)\s", m.string[m.end():m.end() + 8]) or h == own or h in seen:   # "Taliesin ab Iolo" is not Taliesin
            return m.group(0)
        if names[m.group(1)][3] in ("town", "place") and (_tail_of_name(m.string[:m.start()]) or _in_longer(m)):
            return m.group(0)
        if names[m.group(1)][3] == "person" and _in_longer(m):   # "David Jones" inside "John David Jones" is another man
            return m.group(0)
        if h in GENERIC and not re.search(GENERIC[h], _ART[0]):
            return m.group(0)
        if h in NOT_IF and re.search(NOT_IF[h], _ART[0]):
            return m.group(0)
        if ambiguous(m.group(1), names[m.group(1)][3]):   # a shared name: only with a year of that life, and no other calling
            near = (m.string[max(0, m.start() - 60):m.start()] + " " + m.string[m.end():m.end() + 40]).lower()
            if not _fits(h, ctx) or any(re.search(c, near) and not re.search(c, BLURB.get(h, "")) for c in CALLINGS):
                return m.group(0)
            if not _own_sentence_fits(h, m) or _other_epithet(h, names[m.group(1)], m):
                return m.group(0)
        seen[h] = names[m.group(1)]
        return f'<a class="mention" href="{h}">{m.group(1)}</a>'
    return rx.sub(one, part)


def _own_sentence_fits(h, m):
    """A shared name straight after a year ("in 1839 John Parry, Bardd Alaw"): that year must fall in the linked person's
    life, or it is someone else (the blind harper Parri Ddall died in 1782; whole-site audit, 16 Dec 2026, H04)."""
    life = LIFE.get(h)
    y = re.search(r"(?<![\d£,.(])(\d{4})(?![\d,)])[^.;\d),]{0,22}$", m.string[max(0, m.start() - 30):m.start()])
    if not life or not y:
        return True
    a, b = life
    if b - a < 15:
        a, b = a - 40, b + 40
    return a - 5 <= int(y.group(1)) <= b + 5


def _page_text(h):
    """The linked page's own words, lower case (for checking a home or bardic name against it)."""
    if h not in _PAGE_TXT:
        name = h.split("/")[-1]
        t = PAGES.get(name) or PAGES.get(name if name.endswith(".html") else name + ".html") or ""
        _PAGE_TXT[h] = _html.unescape(_TAG.sub(" ", t)).lower() if isinstance(t, str) else ""
    return _PAGE_TXT[h]


def _other_epithet(h, rec, m):
    """A shared name followed by its own home or bardic name ("John Jones of Myddfai", "D. J. Williams of Corris",
    "John Parry, Bardd Alaw, printed"): when the linked person's own page never names it, it is someone else (audit, 16 Dec 2026, H04)."""
    after = m.string[m.end():m.end() + 60]
    o = re.match(r"\s+o\s+([A-ZÂÊÎÔÛŴŶ][\w’'-]+)", after)   # Cymraeg "o" + soft mutation: "o Fyddfai" is Myddfai
    if o:
        w = o.group(1)
        forms = {w} | {r + w[len(k):] for k, rs in (("Dd", ["D"]), ("B", ["P"]), ("D", ["T"]), ("G", ["C"]), ("F", ["B", "M"]),
                                                     ("L", ["Ll"]), ("R", ["Rh"])) if w.startswith(k) and not w.startswith("Ll") and not w.startswith("Rh") for r in rs}
        if w[0] in "AEIOUWYÂÊÎÔÛŴŶ":
            forms.add("G" + w.lower())
        text = _page_text(h)
        return bool(text) and not any(f.lower() in text for f in forms)
    x = (re.match(r"\s+of\s+([A-ZÂÊÎÔÛŴŶ][\w’'-]+(?:[\s-]+(?:y|yr|ar|[A-ZÂÊÎÔÛŴŶ][\w’'-]*)){0,3})", after)
         or re.match(r",\s+([A-ZÂÊÎÔÛŴŶ][\w’'-]+(?:\s+(?:y|yr|ap|ab|[A-ZÂÊÎÔÛŴŶ][\w’'-]*)){0,3}),\s+[a-z]", after))
    if not x:
        return False
    text = _page_text(h)
    if not text:
        return False
    return x.group(1).lower() not in text


# Capitalised words that may stand just before a place's own name without being part of a longer name.
_LEAD = {"In", "At", "From", "To", "Near", "By", "The", "And", "Of", "On", "Through", "Past", "Beyond", "Around", "Outside",
         "Inside", "Above", "Below", "Between", "Into", "Towards", "Toward", "For", "With", "Like", "Both", "Then", "Old",
         "Yn", "Yng", "Ym", "O", "I", "Ac", "A", "Ger", "Wrth", "Rhwng", "Heibio", "Tua", "Drwy", "Trwy", "Ar", "Hen",
         "St", "Saint", "Sant", "Battle", "Brwydr"}


def _in_longer(m):
    """True when the name is part of a longer place name listed in src/shared_names.py LONGER ("Tafarn Talgarth",
    "Llandeilo'r Fan"): that is somewhere else (Ifan's fact-check rule, 7 Dec 2026)."""
    import shared_names as SHN
    before = m.string[max(0, m.start() - 30):m.start()].replace("’", "'")
    after = m.string[m.end():m.end() + 30].replace("’", "'")
    n = m.group(1)
    for x in SHN.LONGER:
        x = x.replace("’", "'")
        if x != n and n in x:
            i = x.index(n)
            if before.endswith(x[:i]) and after.startswith(x[i + len(n):]):
                return True
    return False


# Words that begin the name of an inn, chapel, house or bridge: the place name after them belongs to that name
# (Tafarn Talgarth at Cynghordy is not the town of Talgarth, outside review 7 December 2026, Epynt inns).
_NAME_HEADS = {"Tafarn", "Capel", "Plas", "Llys", "Pont", "Castell", "Neuadd", "Ffynnon"}


def _tail_of_name(before):
    """True when the place name follows another capitalised word of the same name, mid-sentence: "the Taff Bargoed valley"
    (outside review 7 December 2026 afternoon, item 1). A word that starts a sentence does not count."""
    m = re.search(r"(^|[\s(“‘\"])([A-ZÂÊÎÔÛŴŶ][\w’'-]*)\s+$", before[-40:])
    if not m or m.group(2) in _LEAD:
        return False
    if m.group(2) in _NAME_HEADS:   # "Tafarn Talgarth" is an inn, not the town, even at the start of a sentence
        return True
    head = before[:len(before) - len(before[-40:]) + m.start(2)].rstrip()
    return bool(head) and not re.search(r"[.!?:;—–]$|[.!?]\W$", head)


def _cites(part, lang, own, seen, rx, names, ctx=""):
    """Text holding [[cite:...]] markers: link only outside the markers."""
    bits = re.split(r"(\[\[[^\]]*\]\])", part)
    return "".join(b if b.startswith("[[") else _sub(b, lang, own, seen, rx, names, ctx) for b in bits)


def add(name, text, bi):
    """Link the names in one long read (pages["story-x.html"]), and put the panel after its text."""
    if not name.startswith("story-") or not isinstance(text, str) or 'class="prose l-' not in text:
        return text
    own = name
    starts = [m for m in _BLOCK.finditer(text)]
    if not starts:
        return text
    seen = {"en": {}, "cy": {}}
    out, at = [], 0
    for k, m in enumerate(starts):
        end = starts[k + 1].start() if k + 1 < len(starts) else text.find("<!--read-next-->", m.end()) if "<!--read-next-->" in text[m.end():] else _end_of_article(text, m.end())
        out.append(text[at:m.end()])
        out.append(_link_block(text[m.end():end], m.group(2), own, seen[m.group(2)]))
        at = end
    out.append(text[at:])
    text = "".join(out)
    found = list(seen["en"].items())[:14]
    if len(found) < 2:
        return text
    order = {"person": 0, "town": 1, "place": 2}
    found.sort(key=lambda kv: order.get(kv[1][3], 3))
    chips = "".join(f'<a href="{h}">{bi(en, cy)}</a>' for h, (_, en, cy, _k) in found)
    panel = (f'<div class="mentions-box" role="group" aria-label="People and places in this story"><p class="eyebrow">{bi("People and Places in This Story", "Pobl a Lleoedd yn y Stori Hon")}</p>'
             f'<p class="mentions-row">{chips}</p></div>')
    i = _end_of_article(text, starts[-1].end())
    return text[:i] + panel + text[i:]


def _end_of_article(text, frm):
    """Where the long read's own words end: before its end-of-text buttons, or before the article section closes."""
    for mark in ('<p class="l-links">', "</div></section>"):
        i = text.find(mark, frm)
        if i >= 0:
            return i
    return len(text)
