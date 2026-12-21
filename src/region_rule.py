"""The Welsh region beside a bare area (Ifan, 23 and 30 Nov 2026).

"north-east Wales" reads "north-east Wales (Clwyd)", "gogledd-ddwyrain Cymru" reads "gogledd-ddwyrain Cymru (Clwyd)",
once in each paragraph, on every page, as the build makes it, so new pages never miss it.
Left alone: headings, links, quotes and old texts, source titles and lists (cite, ref and keep-case classes),
a phrase already followed by "(", and a paragraph that already names the region or a county or kingdom in it.
A bare "in the south-east" / "yn y de-ddwyrain" (Ifan, 30 Nov: "finish them") gets its region too, but only as a place
("in/of/across the north-east" before a full stop, comma, "and", "where" ...), never "to/from the south-east" (a direction),
and never in a paragraph about a castle's towers, a county's or parish's own corners, or a land outside Wales.
Nor (outside audit, 16 Dec 2026, M02) in a paragraph about a fort's gate or entrance, a tomb's chamber, a window, a view,
farms of one district, the commotes of a cantref or Anglesey, roads branching from a town, or Britain-wide or Roman-Empire
events (Caesar, Constantine, the Claudian invasion, Cornwall's Celliwig and Geraint, Strathclyde); the Library's old books keep their words."""
import re

EN = [
    (re.compile(r"\b([Nn]orth[- ]east(?:ern)? Wales)\b(?!\s*\()"), "Clwyd", ("Clwyd", "Flintshire", "Denbighshire", "Tegeingl", "Wrexham")),
    (re.compile(r"\b([Nn]orth[- ]west(?:ern)? Wales)\b(?!\s*\()"), "Gwynedd", ("Gwynedd", "Anglesey", "Caernarfonshire", "Eryri", "Snowdonia")),
    (re.compile(r"\b([Ss]outh[- ]west(?:ern)? Wales)\b(?!\s*\()"), "Dyfed", ("Dyfed", "Deheubarth", "Pembrokeshire", "Carmarthenshire", "Ceredigion")),
    (re.compile(r"\b([Ss]outh[- ]east(?:ern)? Wales)\b(?!\s*\()"), "Gwent and Morgannwg", ("Gwent", "Morgannwg", "Glamorgan", "Glywysing", "Monmouthshire")),
]
_CY_W = r"(?:Cymru|Chymru|Nghymru)\b(?!\s*\()"
CY = [
    (re.compile(r"\b((?:[Gg]ogledd|[Nn]gogledd|[Oo]gledd)[- ]ddwyrain " + _CY_W + ")"), "Clwyd", ("Clwyd", "Fflint", "Dinbych", "Tegeingl", "Wrecsam")),
    (re.compile(r"\b((?:[Gg]ogledd|[Nn]gogledd|[Oo]gledd)[- ]orllewin " + _CY_W + ")"), "Gwynedd", ("Gwynedd", "Môn", "Caernarfon", "Eryri")),
    (re.compile(r"\b((?:[Dd]e|[Nn]e|[Dd]de)[- ]orllewin " + _CY_W + ")"), "Dyfed", ("Dyfed", "Deheubarth", "Penfro", "Caerfyrddin", "Ceredigion")),
    (re.compile(r"\b((?:[Dd]e|[Nn]e|[Dd]de)[- ]ddwyrain " + _CY_W + ")"), "Gwent a Morgannwg", ("Gwent", "Morgannwg", "Glywysing", "Mynwy")),
]

_EN_BARE = r"\b(?:in|of|across|through|into|over|throughout|and|held|ruled|whole) the (?:far )?{}(?: of Wales)?(?=[.,;:)!?’]| and | where | who | was | were | had | of the country|\s*$)"
EN_BARE = [(re.compile(_EN_BARE.format(d)), r, n) for d, (_, r, n) in zip(
    (r"[Nn]orth-east", r"[Nn]orth-west", r"[Ss]outh-west", r"[Ss]outh-east"), EN)]
_CY_BARE = r"\b(?:yn|o|i|trwy|ar draws|dros|ac|a) (?:y|yr) {}(?=[.,;:)!?’]| a | ac | a’r | lle | Cymru|\s*$)"
CY_BARE = [(re.compile(_CY_BARE.format(d)), r, n) for d, (_, r, n) in zip(
    (r"gogledd-ddwyrain", r"gogledd-orllewin", r"de-orllewin", r"de-ddwyrain"), CY)]
# a paragraph about a building's corners, a county's own parts, or a land outside Wales keeps a bare compass word
_BARE_SKIP = re.compile(r"\b(?:tower|towers|ward|gatehouse|corner|bailey|slope|rampart|wall|nave|chancel|tŵr|thŵr|dŵr|ward|cornel|porthdy|beili|llethr|mur|"
                        r"of the county|of the parish|of the island|of the town|of the forest|views?|golygfeydd|Long Mynd|coalfield|y sir|y plwyf|yr ynys|maes glo|"
                        r"cantrefi?|gantref|Menai|Dindaethwy|Tindaethwy|inspector|arolygydd|lifeboats?|badau achub|bad achub|"   # local directions and an RNLI district (audit 17 Dec 2026, M07)
                        r"gates?|entrances?|fynedfa|mynedfa|facing|wynebu|chamber|siambr|windows?|ffenestr|ffenestri|farms?|fferm|ffermydd|olygfa|golygfa|branched|commotes?|cwmwd|cymydau|Anglesey|Môn|Fôn|"
                        r"Caesar|Cesar|Constantine|Cystennin|Empire|Ymerodraeth|Claudius|Togodumnus|Plautius|invasion|goresgyniad|Thames|Medway|Celliwig|Geraint|Strathclyde|Cumbria|Ely|Dover|"
                        r"England|Lloegr|Dumnonia|Cornwall|Cernyw|Devon|Dyfnaint|Scotland|Alban|Ireland|Iwerddon|Europe|Ewrop|America|Brittany|Llydaw|Gaul|Dyrham|Deorham|West Saxons|Sacsoniaid y Gorllewin|their kin|eu tylwyth|Dumnonii)\b")
_MAIN = re.compile(r"<main\b.*?</main>", re.S)
_BLOCK = re.compile(r"<(p|li|td|dd|figcaption)(\s[^>]*)?>(.*?)</\1>", re.S)
_SKIP_CLS = re.compile(r'class="[^"]*\b(cite-t|cite-by|ref-w|ref-d|refs?|keep-case|lib-text|verse|toc)\b')
_QUOTE = re.compile(r"<(blockquote|nav|aside|footer|details|ol class=\"refs[^\"]*\")\b.*?</(?:blockquote|nav|aside|footer|details|ol)>", re.S)
_INNER_SKIP = re.compile(r"<(a|q|cite|i|em|sup|button|span class=\"[^\"]*(?:cite|keep-case)[^\"]*\")\b.*?</(?:a|q|cite|i|em|sup|button|span)>|<[^>]+>", re.S)
_TAG = re.compile(r"<[^>]+>")
COUNT = [0]
LOWER = [0]

# "north Wales" and "south Wales" in lower case in the site's own words (Ifan, 11 Dec 2026; audit 21 Dec 2026, E54): "in North Wales"
# reads "in north Wales", "North and South Wales" reads "north and south Wales". A name stays as written: one followed by another
# capital word (North Wales Police, South Wales Borderers, the South Wales Daily News), "New South Wales", and a name made with
# "of" (University of South Wales, College of North Wales). A sentence that begins with it keeps its capital. Quotes, links, source
# titles and the Library's old texts are left alone like everything else here.
_NS = re.compile(r"(?<![\w-])(North|South)( and | or | to |–| & )?(North|South)?( Wales)\b(?!(?:’s|'s)? [A-Z]|-)")
_NS_KEEP_BEFORE = re.compile(r"(?:\bNew |\b[A-Z][\w’'.]*(?: [A-Z][\w’'.]*)* (?:of|for) (?:the )?|[.!?:]\s*[‘“]?|^\s*[‘“]?)$")


def _lower_ns(text):
    def f(m):
        if m.group(2) and not m.group(3):
            return m.group(0)   # "South to Wales" is not a region
        if not m.group(2) and m.group(3):
            return m.group(0)
        if _NS_KEEP_BEFORE.search(text[:m.start()]):
            return m.group(0)
        LOWER[0] += 1
        return m.group(1).lower() + (m.group(2) or "") + (m.group(3) or "").lower() + m.group(4)
    return _NS.sub(f, text)


def _fix_block(inner, rules, bare=()):
    plain = _TAG.sub(" ", inner)
    if _BARE_SKIP.search(plain):
        bare = ()
    parts, last, out = [], 0, []
    for m in _INNER_SKIP.finditer(inner):   # text between tags and skipped spans
        parts.append((inner[last:m.start()], True))
        parts.append((m.group(0), False))
        last = m.end()
    parts.append((inner[last:], True))
    done = set()
    for text, ok in parts:
        if ok and rules is EN and ("North" in text or "South" in text):
            text = _lower_ns(text)
        if ok and text.strip():
            for rx, region, names in list(rules) + list(bare):
                if region in done or any(n in plain for n in names):
                    continue
                m = rx.search(text)
                if m:
                    text = text[:m.end()] + f" ({region})" + text[m.end():]
                    done.add(region)
                    COUNT[0] += 1
        out.append(text)
    return "".join(out)


def _fix_main(main, rules, bare):
    skip = [(m.start(), m.end()) for m in _QUOTE.finditer(main)]

    def blk(m):
        if (m.group(2) and _SKIP_CLS.search(m.group(2))) or any(a <= m.start() < b for a, b in skip):
            return m.group(0)
        new = _fix_block(m.group(3), rules, bare)
        return m.group(0) if new == m.group(3) else f"<{m.group(1)}{m.group(2) or ''}>{new}</{m.group(1)}>"
    return _BLOCK.sub(blk, main)


def fix_page(name, text):
    if not name.endswith(".html") or "<main" not in text:
        return text
    cy = name.startswith("cy/")
    rules, bare = (CY, CY_BARE) if cy else (EN, EN_BARE)
    if "/library/" in name or name.startswith(("en/texts/", "cy/testunau/", "library-", "cy/library-", "cy/llyfrgell-")):
        bare = ()   # old texts keep their own words
    return _MAIN.sub(lambda m: _fix_main(m.group(0), rules, bare), text, count=1)


def report():
    return f"Welsh region named beside a bare area: {COUNT[0]:,} place(s); 'north/south Wales' put in lower case {LOWER[0]:,} time(s) (src/region_rule.py)"
