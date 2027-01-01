"""English place names on English pages (Ifan, 30 Nov 2026: "On English pages, place names etc (Llandaff) should be in English").

Run by build.py on each English page after the split, like the Cymraeg rule (src/cymraeg_rule.py), so new pages follow it
without anyone remembering: "the church of Llandaf" reads "the church of Llandaff", Caerdydd reads Cardiff, Abertawe Swansea.
Only places with a common English form are in NAMES; a place with none (Aberffraw, Dinefwr, Caernarfon) keeps its own name,
and so do the old kingdoms (Gwynedd, Powys, Deheubarth, Morgannwg). Cymraeg pages (cy/) keep every Welsh form.
Left alone, like the Cymraeg rule: Welsh text (lang="cy"); anything inside <i>, <em>, <cite>, <q>, <blockquote>, <code>;
words inside quote marks (an old text's or translator's own wording); source titles and lists (cite-t, cite-by, ref-w,
ref-d); class="keep-case" or "keep-place"; the Library's old books; a Welsh form given as a gloss ("Cardiff (Caerdydd)",
"the Cymraeg name Abertawe"); and bards' names made from places (Dafydd Ddu Eryri, Hwfa Môn).
Addresses (links, slugs) never change, only the words people read.
"""
import re

import cymraeg_rule as CYR

# (Welsh form, English form). Longer names first, so "Dinbych-y-pysgod" is Tenby before "Dinbych" is Denbigh.
NAMES = [
    # counties
    ("Sir Benfro", "Pembrokeshire"), ("Sir Gaerfyrddin", "Carmarthenshire"), ("Sir Fôn", "Anglesey"), ("Sir Ddinbych", "Denbighshire"),
    ("Sir y Fflint", "Flintshire"), ("Sir Fynwy", "Monmouthshire"), ("Sir Frycheiniog", "Brecknockshire"), ("Sir Drefaldwyn", "Montgomeryshire"),
    ("Sir Feirionnydd", "Merionethshire"), ("Sir Gaernarfon", "Caernarfonshire"), ("Sir Aberteifi", "Cardiganshire"), ("Sir Faesyfed", "Radnorshire"),
    ("Sir Forgannwg", "Glamorgan"), ("Bro Morgannwg", "Vale of Glamorgan"),
    # towns, cities and villages
    ("Dinbych-y-pysgod", "Tenby"), ("Dinbych-y-Pysgod", "Tenby"), ("Caerdydd", "Cardiff"), ("Abertawe", "Swansea"), ("Llandaf", "Llandaff"),
    ("Casnewydd Bach", "Little Newcastle"), ("Casnewydd", "Newport"), ("Caerfyrddin", "Carmarthen"), ("Aberhonddu", "Brecon"), ("Aberteifi", "Cardigan"), ("Caergybi", "Holyhead"),
    ("Dinbych", "Denbigh"), ("Abergwaun", "Fishguard"), ("Hwlffordd", "Haverfordwest"), ("Penfro", "Pembroke"), ("Trefynwy", "Monmouth"),
    ("Y Fenni", "Abergavenny"), ("Cas-gwent", "Chepstow"), ("Wrecsam", "Wrexham"), ("Yr Wyddgrug", "Mold"), ("Tyddewi", "St Davids"),
    ("Llanelwy", "St Asaph"), ("Caerllion", "Caerleon"), ("Llanilltud Fawr", "Llantwit Major"), ("Cydweli", "Kidwelly"),
    ("Biwmares", "Beaumaris"), ("Rhuthun", "Ruthin"), ("Treffynnon", "Holywell"), ("Y Fflint", "Flint"), ("Merthyr Tudful", "Merthyr Tydfil"),
    ("Arberth", "Narberth"), ("Talacharn", "Laugharne"), ("Llanymddyfri", "Llandovery"), ("Trefaldwyn", "Montgomery"),
    ("Y Drenewydd", "Newtown"), ("Y Trallwng", "Welshpool"), ("Llanandras", "Presteigne"), ("Trefyclo", "Knighton"),
    ("Y Gelli Gandryll", "Hay-on-Wye"), ("Maesyfed", "Radnor"), ("Llanfair-ym-Muallt", "Builth Wells"), ("Llanfair ym Muallt", "Builth Wells"),
    ("Abermaw", "Barmouth"), ("Cricieth", "Criccieth"), ("Caerffili", "Caerphilly"), ("Penarlâg", "Hawarden"), ("Castell-nedd", "Neath"),
    ("Pen-y-bont ar Ogwr", "Bridgend"), ("Aberdaugleddau", "Milford Haven"), ("Llanbedr Pont Steffan", "Lampeter"), ("Casllwchwr", "Loughor"),
    ("Pont-y-pŵl", "Pontypool"), ("Pontypŵl", "Pontypool"), ("Glynebwy", "Ebbw Vale"), ("Aberpennar", "Mountain Ash"), ("Aberdâr", "Aberdare"),
    ("Abertyleri", "Abertillery"), ("Y Barri", "Barry"), ("Bae Colwyn", "Colwyn Bay"), ("Y Rhyl", "Rhyl"), ("Y Bala", "Bala"),
    ("Castell y Waun", "Chirk Castle"), ("Y Waun", "Chirk"), ("Rhiwabon", "Ruabon"), ("Brynbuga", "Usk"), ("Cil-y-coed", "Caldicot"),
    ("Llandudoch", "St Dogmaels"), ("Porth Tywyn", "Burry Port"),
    # added 2 Dec 2026 (Wallace's page said Rhaeadr): more towns with a common English name
    ("Rhaeadr Ewynnol", "Swallow Falls"), ("Rhaeadr Gwy", "Rhayader"), ("Rhaeadr", "Rhayader"), ("Nanhyfer", "Nevern"), ("Crucywel", "Crickhowell"),
    ("Castellnewydd Emlyn", "Newcastle Emlyn"), ("Castell Newydd Emlyn", "Newcastle Emlyn"), ("Sanclêr", "St Clears"),
    ("Hendy-gwyn ar Daf", "Whitland"), ("Hendy-gwyn", "Whitland"), ("Treforys", "Morriston"), ("Porthaethwy", "Menai Bridge"),
    ("Pontarfynach", "Devil's Bridge"), ("Bwcle", "Buckley"), ("Cei Connah", "Connah's Quay"), ("Ceinewydd", "New Quay"),
    ("Cei Newydd", "New Quay"), ("Aberafan", "Aberavon"), ("Penmaen-mawr", "Penmaenmawr"), ("Ynys Gybi", "Holy Island"),
    ("Bangor-is-y-coed", "Bangor-on-Dee"), ("Bangor Is-coed", "Bangor-on-Dee"), ("Y Mwmbwls", "Mumbles"),
    # abbeys and churches with a common English name
    ("Ystrad Fflur", "Strata Florida"), ("Glyn y Groes", "Valle Crucis"), ("Glyn-y-groes", "Valle Crucis"), ("Tyndyrn", "Tintern"),
    ("Dinas Basing", "Basingwerk"), ("Llanddewi Nant Hodni", "Llanthony"),
    # islands, land, rivers and mountains
    ("Ynys Môn", "Anglesey"), ("Ynys Enlli", "Bardsey Island"), ("Ynys Bŷr", "Caldey Island"), ("Ynys Dewi", "Ramsey Island"), ("Enlli", "Bardsey"), ("Môn", "Anglesey"),
    ("Penrhyn Gŵyr", "the Gower Peninsula"), ("Gŵyr", "Gower"),
    # official names now in English too (Ifan, 30 Nov 2026): the English page says the Cymraeg name
    ("Brecon Beacons", "Bannau Brycheiniog"), ("Snowdonia", "Eryri"), ("Snowdon", "Yr Wyddfa"),
    ("Afon Hafren", "the River Severn"), ("Afon Gwy", "the River Wye"), ("Afon Dyfrdwy", "the River Dee"),
    ("Afon Wysg", "the River Usk"), ("Afon Taf", "the River Taff"), ("Dyfrdwy", "Dee"), ("Dyffryn Clwyd", "the Vale of Clwyd"),
    # over the border
    ("Amwythig", "Shrewsbury"), ("Llundain", "London"), ("Caerloyw", "Gloucester"), ("Henffordd", "Hereford"), ("Croesoswallt", "Oswestry"),
    ("Llwydlo", "Ludlow"), ("Caerwrangon", "Worcester"), ("Caerlŷr", "Leicester"),
    ("Llanllieni", "Leominster"), ("Rhydychen", "Oxford"), ("Caergrawnt", "Cambridge"), ("Lerpwl", "Liverpool"), ("Bryste", "Bristol"),
    ("Caerwysg", "Exeter"), ("Caerfaddon", "Bath"),
]
NAMES = [(w, e) for w, e in NAMES if w != e]
ENGLISH = {w: e for w, e in NAMES}
_ALT = "|".join(re.escape(w) for w, _ in sorted(NAMES, key=lambda x: -len(x[0])))
WORD = re.compile(r"(?<![\w’'-])(?:(the )|(The ))?(" + _ALT + r")(?![\w-])")   # no "the" before an English form that brings its own
# A Welsh form given as a gloss stays: just after "(", or after "Cymraeg", "Welsh name", "called" and the like
# (also after "Cymraeg (Welsh) as", which the Cymraeg rule writes first: "known in Cymraeg (Welsh) as Maesyfed", 8 Dec 2026).
GLOSS_BEFORE = re.compile(r"(?:\(\s*|\bCymraeg \(Welsh\)[^.;()]{0,14}|\b(?:Cymraeg|Welsh|Welsh name|name|named|names|called|calls|call|spelt|spelled|spelling|form|word|"
                          r"known as|means|meaning|or|now|today)\b[^.;()]{0,14})$")
GLOSS_AFTER = re.compile(r"^\s*(?:\(|,? (?:in Cymraeg|in Welsh)\b(?! tradition)| means\b| meaning\b|,\s*‘| as\s*‘)")   # a name with its meaning after it in quotes is being explained: kept (outside audit, 16 Dec 2026, M03)   # ", in Welsh tradition," is no gloss (fact-check n16-03, 16 Dec 2026)
# bards' names made from places, and books named after them, keep the Welsh form
KEEP_AFTER = re.compile(r"^ (?:a Menai|Penarth|Ffynnon Taf|and the Tanat|Mam|Fam|Mountain Railway|Society|Ranger|[Ll]ily|Fawr|Fach|Mawr|Du|Ddu|Cynfal|Mawddach|Ogwen|Nantcol|y |yr )\b")   # waterfalls named Rhaeadr ... keep theirs; the river Rhaeadr, the bound of Powys Fadog with the Tanat (DWB, Madog ap Gruffydd), is not the town (7 Dec 2026); the Snowdonia Society is an organisation's name, never "the Eryri Society" (fact-check n15-00, 15 Dec 2026)
# the Senedd constituencies of 2026 keep their official names: Caerdydd Penarth, Caerdydd Ffynnon Taf, Ceredigion Penfro
# (outside review of 8 Dec 2026, item 6)
NO_THE = {"Bannau Brycheiniog"}   # "the Brecon Beacons" reads "Bannau Brycheiniog", with no "the"


def _talks_of_both(before, after, eng):
    """A sentence that names the place both ways ("chose Yr Wyddfa and Eryri over Snowdon and Snowdonia") is about the names: left as written."""
    a = re.split(r"(?<=[.!?])\s", before)[-1]
    z = re.split(r"(?<=[.!?])\s", after)[0]
    e = eng[4:] if eng.startswith("the ") else eng
    return bool(re.search(r"\b" + re.escape(e) + r"\b", a + " " + z))


KEEP_BEFORE = re.compile(r"(?:\bMolawd |\bin full |\bthe Cymry rendered (?:as )?|\bHawlffordd and then to |\bHawlffordd and at last |\bCeredigion |\bPistyll |\bLord |\bEarl of |\bCountess of |\bOriel (?:Ynys )?|\bDdu |\bGoch |\bHwfa |\bLlyfr (?:Du |Coch |Gwyn )?|\bBrut |\bEtm[yi][cg] |\bEdm[yi][cg] |\bAnnales |\bLlew |\bLewys |\bLewis |\bDewi |\bIoan |\bGwilym |\bIeuan |\bLlanfair |\bLlanbedr |\bIs |\bUwch |\b[Rr]iver |\bJourney to |\bObservations on the |\bCymry |\bCarn )$")   # Llanfair and Llanbedr Dyffryn Clwyd are village names (audit 17 Dec 2026, M03), not "Llanfair the Vale of Clwyd" (7 Dec 2026); the commotes Mochnant Is/Uwch Rhaeadr and the river Rhaeadr are not the town of Rhayader (fact-check p2-07, 7 Dec 2026); the bard Lewys Môn is not "Lewys Anglesey" (fact-check n08-02, 8 Dec 2026); the poem Etmyg Dinbych praises Tenby, never "Etmyg Denbigh" (fact-check n15-01, 15 Dec 2026); Pennant's book title "A Journey to Snowdon" stays as printed (fact-check n21-02, 21 Dec 2026); so does William Williams's "Observations on the Snowdon Mountains" of 1802 (audit 23 Dec 2026, B110); "Cymry Lerpwl" is a Cymraeg phrase, as in the book title Antur a Menter Cymry Lerpwl (23 Dec 2026); a hill "Carn X" keeps its name, Carn Llundain on Ramsey is never "Carn London" (1 Jan 2027)

SKIP_CLS = re.compile(r'class="[^"]*\b(cite-t|cite-by|ref-w|ref-d|keep-case|keep-place|lib-text|verse)\b')
COUNT = {}
EXAMPLES = []


def fix_text(s, page="", keep=False):
    def one(m):
        before, after = s[:m.start()], s[m.end():]
        lead = m.group(1) or m.group(2) or ""
        welsh = m.group(3)
        b = before + lead
        eng = ENGLISH[welsh]
        if after.startswith(" (" + eng.replace("the ", "", 1) + ")") or after.startswith(" (" + eng + ")"):
            pass   # "Llandaf (Llandaff)" becomes "Llandaff (Llandaff)", then plain "Llandaff" below
        elif welsh == "Rhaeadr" and re.match(r"^[ -](?!Castle\b|Bridge\b)[A-Z]", after):
            return m.group(0)   # a waterfall (Rhaeadr Rwst, Rhaeadr Cynfal) keeps its name; only the town is Rhayader
        elif welsh == "Rhaeadr" and (lead or re.search(r"\bAfon $", before)):
            return m.group(0)   # "the Rhaeadr" and "Afon Rhaeadr" are the river by Llanrhaeadr-ym-Mochnant, never the town (fact-check n08-04, 8 Dec 2026)
        elif welsh == "Snowdon" and re.search(r"\b(?:[Ll]ords?|[Jj]ustices?|[Ll]ady) of $", b):
            return m.group(0)   # the princes' title "Lord of Snowdon" (dominus Snaudonie, all Eryri) stays as written; it was never the mountain (7 Dec 2026); so do the office "Justice of Snowdon" and Eleanor's title "Lady of Snowdon" (fact-check 22 Dec 2026)
        elif welsh == "Snowdon" and re.search(r"\b(?:[Mm]en of|(?<!recesses of the )[Mm]ountains of|[Pp]eople of|[Aa]nswer from|[Gg]iving up|[Gg]ive up|[Gg]ave up) $", b):
            COUNT[welsh] = COUNT.get(welsh, 0) + 1
            return lead + "\x02Eryri\x03"   # the men of Snowdon and their answer of 1282 were the people and land of Eryri, not the summit (audit 17 Dec 2026, M13)
        elif GLOSS_BEFORE.search(b) or _talks_of_both(before, after, eng) or GLOSS_AFTER.match(after) or KEEP_AFTER.match(after) or KEEP_BEFORE.search(b):
            return m.group(0)
        if eng.startswith("the "):   # "the Brecon Beacons": the sentence's own "the" or "The" is kept, not doubled
            eng = eng[4:] if lead else ("The " + eng[4:] if not before.strip() or before.rstrip()[-1:] in ".!?:" else eng)
        if eng in NO_THE and lead:
            lead = ""
        COUNT[welsh] = COUNT.get(welsh, 0) + 1
        if len(EXAMPLES) < 12 and page:
            EXAMPLES.append(f"{page}: {welsh} → {eng}")
        return lead + "\x02" + eng + "\x03"
    out = WORD.sub(one, s)
    # "Llanilltud Fawr, Llantwit Major" or "Ynys Enlli, Bardsey Island" would read "Llantwit Major, Llantwit Major" and
    # "Bardsey, Bardsey Island": the changed name goes (outside review, 7 Dec 2026 afternoon, item 5)
    # "Cardiff (Cardiff)" or "Llandaff, Llandaff" after a change: once is enough
    out = re.sub(r"\x02?\b([A-Z][\w’' -]{2,30}?)\x03? \(\x02?\1\x03?\)", r"\1", out)
    return out if keep else drop_twice(out)


_C = r"((?:</(?:a|em|i|strong|b|span)>)*)"   # closing tags
_O = r"((?:<(?:a|em|i|strong|b|span)\b[^>]*>)*)"   # opening tags


def drop_twice(out):
    """A changed name (marked \\x02...\\x03) right beside the same English name, tags allowed between: once is enough
    ("Llanilltud Fawr, Llantwit Major" was reading "Llantwit Major, Llantwit Major", review of 7 Dec 2026 afternoon)."""
    end = r"(?![\w’'-]| [A-Z])"
    # "\x02X\x03, X" or "<a>\x02X\x03</a>, <a>X</a>" -> the first only
    out = re.sub(r"\x02([^\x03]+)\x03" + _C + r", (?:<a\b[^>]*>\1</a>|\1)" + end, r"\1\2", out)
    # "\x02X\x03, X Island" -> "X Island" (the first keeps its link)
    out = re.sub(r"\x02([^\x03]+)\x03" + _C + r", \1( [A-Z])", r"\1\2\3", out)
    # "X, \x02X\x03" or "X, <a>\x02X\x03</a>" -> "X"
    out = re.sub(r"\b([A-Z][^\x02\x03,<>]{2,40}?)" + _C + r", (?:<a\b[^>]*>\x02\1\x03</a>|\x02\1\x03)" + end, r"\1\2", out)
    # "\x02Bardsey Island\x03, Bardsey" -> "Bardsey Island"
    out = re.sub(r"\x02(([A-Z][\w’'-]+) [^\x03]+)\x03" + _C + r", \2" + end, r"\1\3", out)
    # "Bardsey, \x02Bardsey Island\x03" -> "Bardsey Island"
    out = re.sub(r"\b([A-Z][^\x02\x03,<>]{2,40}?), \x02(\1 [^\x03]+)\x03", r"\2", out)
    return out.replace("\x02", "").replace("\x03", "")


def fix_html(html, page="", skip_ranges=()):
    parts, stack, pos, quote = [], [], 0, 0

    def text(a, b):
        nonlocal quote
        s = html[a:b]
        skipped = any(x <= a < y for x, y in skip_ranges) or any(sk for _, sk in stack)
        if skipped or re.search(r"\bin full <a [^<>]*>$", html[max(0, a - 200):a]):   # "in full <a>Y Gelli Gandryll</a>": the full Cymraeg name itself (audit 28 Dec 2026, J203)
            parts.append(s)
            return
        pieces, quote = CYR._split_quotes(s, quote)
        out = []
        for i, (p, ok) in enumerate(pieces):
            if ok and WORD.search(p):
                # a name just before a quoted meaning ("Tyddewi, ‘the house of Dewi’") is being explained: the quote
                # mark is shown to the rule so GLOSS_AFTER can see it (outside audit, 16 Dec 2026, M03)
                nxt = i + 1 < len(pieces) and not pieces[i + 1][1]
                if nxt and (p.rstrip().endswith(",") or re.search(r"\bexplained \S+(?: \S+)? as\s*$", p)):   # "explained Llanymddyfri as ‘the church ...’" (22 Dec 2026, F077)
                    out.append(fix_text(p + "‘", page, True)[:-1])
                elif i == len(pieces) - 1 and re.match(r"</a>\s*,\s*‘", html[b:b + 20]):   # a linked name, its meaning after the link
                    out.append(fix_text(p + ", ‘", page, True)[:-3])
                else:
                    out.append(fix_text(p, page, True))
            else:
                out.append(p)
        parts.append("".join(out))

    for m in CYR.TAG.finditer(html):
        if m.start() > pos:
            text(pos, m.start())
        parts.append(m.group(0))
        pos = m.end()
        if m.group(0).startswith("<!--"):
            continue
        close, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    del stack[i:]
                    break
            if name in CYR.BLOCK_END:
                quote = 0
        elif name not in CYR.VOID and not attrs.rstrip().endswith("/"):
            stack.append((name, name in CYR.SKIP_TAGS or 'lang="cy"' in attrs or bool(SKIP_CLS.search(attrs))))
    if pos < len(html):
        text(pos, len(html))
    return drop_twice("".join(parts))


# Pages that teach the Welsh names themselves keep them (place-name guides, the Cymraeg lessons)
SKIP_PAGES = re.compile(r"^(?:place-?names|placenames|learn-|welsh-|cymraeg|glossary|names-|library-)")
HEADBITS = re.compile(r'(<title>)(.*?)(</title>)|(<meta (?:name="description"|property="og:(?:title|description)"|name="twitter:(?:title|description)") content=")([^"]*)(")', re.S)


def fix_page(name, html):
    """The rule on one English page (cy/ pages and pages that teach the names are left alone)."""
    if name.startswith("cy/") or not name.endswith(".html") or SKIP_PAGES.match(name) or not WORD.search(html):
        return html
    b = html.find("<body")
    head, body = (html[:b], html[b:]) if b >= 0 else ("", html)
    head = HEADBITS.sub(lambda m: (m.group(1) + fix_text(m.group(2)) + m.group(3)) if m.group(1) else (m.group(4) + fix_text(m.group(5)) + m.group(6)), head)
    return head + fix_html(body, name)


def report():
    total = sum(COUNT.values())
    if not total:
        return ""
    top = ", ".join(f"{k} {v}" for k, v in sorted(COUNT.items(), key=lambda kv: -kv[1])[:10])
    return f"English place names rule (src/placename_rule.py): {total} Welsh forms given their English name on English pages ({top})."
