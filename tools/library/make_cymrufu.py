"""Cymru Fu (Isaac Foulkes, 1862) for the library: src/library_texts/cymru-fu.json (welshOnly=True in src/library.py).

Usage: python3 tools/library/make_cymrufu.py <cymrufuyncynwysh00foul_djvu.txt>

Isaac Foulkes (Llyfrbryf) gathered Cymru Fu, the tales, traditions, legends and old customs of Wales, from the
lips of the people and from the old writers (Hughes and Son, Wrexham; preface dated 25 October 1862). The whole
book is printed here in its own Welsh, without the contents list. The scan (archive.org cymrufuyncynwysh00foul)
reads each page head as "4  CANTREF  Y  GWAELOD." or "CANTREF  Y  GWAELOD  7", or a lone page number then a head:
every line in capitals is dropped unless `HEADS` (a piece or a heading inside one, by scan line) or `KEEP` names it.
A run of three or more short lines that open with a capital is a poem (its lines kept). The usual misreadings
(U or ü for ll, li for h, cli for ch, E for R, j for y, fF for ff, ẃ for ŵ) are put right by `sure()` and by
`Mender`, which changes a word only when the changed word is far more common in this book and the library's other
Welsh books; the spelling of 1862 is kept. Where the book speaks ill of a figure of Welsh history, the words are
left out and "…" marks the gap (`CUTS`). The pieces are put into parts of about 7,000-12,000 words (`PARTS`).
"""
import collections, glob, itertools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "src", "library_texts", "cymru-fu.json")

PREFACE = (55, 74)      # scan lines of the preface (Rhagdraith), 1-based, inclusive
BODY = 257              # first line of the body: the title of Cantref y Gwaelod

# scan line -> (heading, True for a piece of the contents list, False for a heading inside a piece)
HEADS = {
    55: ("Rhagdraith", True),
    257: ("Cantref y Gwaelod", True), 374: ("Pan ddaeth y môr tros Gantref y Gwaelawd", False), 376: ("Gwyddneu a’i cant", False),
    744: ("Taliesin Ben Beirdd", True), 901: ("Dyhuddiant Elphin", False), 903: ("Taliesin a’i cant", False),
    948: ("Cader Idris", True), 1266: ("Y “Wlad” a “Syr Oracl”", True),
    1439: ("Dalen o Gôf-lyfr y Marw", True), 1477: ("Yr Enaid", False), 1501: ("Myfyrdod o dan deimlad o afiechyd", False),
    1533: ("Iarll Richmond a’r Brudiwr", True), 1567: ("Y Ffynonau", True), 1594: ("Ffynon Tegla", True),
    1636: ("Ffynon Elian", True), 1687: ("Ffynon Gwenfrewi", True), 1830: ("Twm Gelwydd Teg", True),
    1902: ("Gwylliaid Cochion Mawddwy", True), 1990: ("Syr Hywel ab Huw", True),
    2274: ("Syr Lawrence Berkrolles ac Owen Glyndwr", True), 2311: ("Ystori Doctor y Bendro", True),
    2452: ("Chwedl Rhitta Gawr", True), 2531: ("Ceubren yr Ellyll", True), 2596: ("Y Derwydd", True),
    2769: ("Ystori Cilhwch ac Olwen, neu Hanes y Twrch Trwyth", True),
    4300: ("Ffrae Farddol yn yr Hen Amser", True),
    4302: ("Dau lythyr a fu rhwng Sion Mawddwy a Meurig Dafydd oblegid barddoniaeth", False),
    4345: ("Ateb Meurig Dafydd", False), 4402: ("Glyndwr a’i Fardd", True), 4438: ("Ffowc Ffitzwarren: Dameg", True),
    4483: ("Idwal o Nant Clwyd", True), 4612: ("Wedi marw", False),
    4629: ("Priodi a Chladdu yn yr Hen Amser", True), 4649: ("Cân y Gwahoddwr", False), 4795: ("Defodau angladdau", False),
    5026: ("Y Pedair Camp ar Hugain, neu Adloniant yr Hen Gymry", True), 5062: ("Y Naw Helwriaeth", True),
    5159: ("Bedd yr Yspeilydd", True), 5342: ("Cae’r Melwr", True), 5687: ("Gwrtheyrn a’i Amseroedd", True),
    5962: ("Brwyn", False), 5971: ("Hengist", False), 5980: ("Eidiol", False), 6003: ("Saeson ar lawr", False),
    6008: ("Hengist", False), 6169: ("Proffwydoliaeth Myrddin Emrys y Dewin", False),
    6608: ("Owen Glyndwr", True), 8217: ("Math ab Mathonwy: Hen Fabinogi Gymreig", True),
    9013: ("Y Creaduriaid Hirhoedlog", True), 9094: ("Hen Ddefod Gladdu Gymreig", True),
    9112: ("Edmwnd Prys a Huw Llwyd o Gynfal", True), 9151: ("Huw Llwyd a’r Yspryd", False),
    9194: ("Y Tylwyth Teg", True), 9413: ("Eiry Mynydd", True), 9580: ("Llwyn y Nef", True),
    9641: ("Dameg yr Hen Wraig a’r Edafedd", True), 9669: ("Tudur Aled a’r Bysgodwraig", True),
    9732: ("Ystori Doethion Rhufain", True), 10679: ("Sôn am Ysprydion", True), 10699: ("Bwgan y Bryn", False),
    10939: ("Priodas yn Nant Gwrtheyrn", True), 11788: ("300 o Ddiarhebion Cymreig", True),
    12324: ("Cas bethau gwyr Rhufain", False), 12341: ("Diarhebion amaethyddol", False),
    12389: ("Robin Ddu Ddewin", True), 12793: ("Traeth yr Oerlefain", True), 12932: ("Margred uch Ifan", True),
    12999: ("Dyriau", False), 13012: ("Mân-gofion", True),
    13318: ("Llewelyn, ein Llyw Olaf: Bywgraffiad", True), 15376: ("Traddodiadau yn ei gylch", False),
    15415: ("Arwyddion Angau (Ofergoelion)", True), 15611: ("Rhys Grythor", True),
    15763: ("Branwen Ferch Llyr: Hen Fabinogi Gymreig", True), 16349: ("Diarhebion Cymreig", True),
    16355: ("“Oni byddi gryf bydd gyfrwys”", False), 16395: ("“Esmwyth cwsg potes maip”", False),
    16433: ("“Cyn belled ag y cyfarthodd ci”", False), 16470: ("Barddoniaeth ddiarebol yr hen Gymry", False),
    16532: ("Bychod", False), 16549: ("Celwydd", False), 16561: ("Cath", False),
    16597: ("Llyn y Morwynion: Chwedl", True), 17239: ("Iolo Morganwg", True),
    17454: ("Nos Galangauaf yn y Cwm", True), 17914: ("Dafydd y Garreg Wen", True),
    18098: ("Pennillion a gant y telynor wrth farw", False),
    18121: ("Ymddiddan rhwng y Bardd a’r Llwynog", True), 18438: ("Einion ap Gwalchmai a Rhian y Glasgoed: Dameg", True),
    18604: ("Jac y Lantern", True), 18680: ("Noson yn yr Hafod", True), 18833: ("Cant o Hen Bennillion Cymreig", True),
    19426: ("Twm Sion Catti", True), 19546: ("Mân-gofion", True), 19622: ("Y Diwyd a’r Diog", True),
    19850: ("Iarlles y Ffynon: Hen Fabinogi Gymreig", True), 20897: ("Nos Nadolig", True),
    20900: ("Disgwyl y Plygain", False), 21103: ("Roli Rolant y Porthmon", False), 21439: ("Diwedd Arthur Gybydd", False),
    21787: ("Robert Cyffin y Gwehydd", False), 21945: ("Huw Bifan yr Hen Sowldiwr", False),
    22173: ("Ffynon Llanddwynen", True), 22239: ("Y Gwiberod", True),
    22245: ("1. Gwiber Penhesgyn", False), 22292: ("2. Gwiber Mowddwy", False), 22308: ("3. Gwiber Coed y Moch", False),
    22493: ("4. Gwiber Llechcynfarwy", False), 22530: ("5. Gwiber Glan Hafren", False), 22652: ("7. Gwiber Llandrillo", False),
    22730: ("Y Forforwyn", True), 23275: ("Sul Coffa Ifan Delyniwr", True), 23427: ("Chwilio am Arian Daear", True),
    23630: ("Cadwaladr Lewis y Crasŵr", False), 23682: ("Y Plas a gythryblid gan rywbeth", False),
    24267: ("Traddodiadau Eryri", True), 24270: ("Y Ddwy Ddraig yn Llyn Dinas", False), 24311: ("Ogo’r Gwr Blewog", False),
    24663: ("Hafod Lwyddog", False), 24696: ("Hafod Lwyfog", False), 24817: ("Dyn yn priodi un o’r Tylwyth Teg", False),
    24950: ("Elfod y Bugail", False), 25019: ("Llam y Trwsgl", False), 25037: ("Y Tylwyth Teg", False),
    25094: ("Tref Nanhwynen", False), 25130: ("Y Crochan Coel", True), 25198: ("Pennod Cynddelw", True),
    25200: ("Gefail-gŵn", False), 25235: ("Tras a Pherthynas", False), 25359: ("Nawdd Gwraig", False),
    25374: ("Môn, Mam Cymru", False), 25392: ("Rhys Grythor", False),
    25453: ("Hen Lanciau Clogwyn y Gwin", True), 25572: ("Hen Bennillion", True), 25808: ("Mân-gofion", True),
}
# second lines of two-line titles, page heads and specks the rules miss
DROP = {2275, 2771, 4303, 9113, 18439, 16596, 22228, 25178, 1992, 15417, 13321, 5028}
# lines in capitals that are the book's own words: scan line -> the words
KEEP = {
    9116: "(Gan Cynddelw.)", 9583: "(Gan Glasynys.)", 17917: "Gan Glasynys.", 16530: "D. ab Gwilym.",
    18128: "Y Bardd.", 18240: "Y Llwynog.", 18306: "Y Bardd.", 18320: "Y Llwynog.",
    19795: "GWIRIONEDD.", 11782: None, 11783: None, 11784: None,
}
# line text put right by hand (scan line -> words)
LINE_FIX = {
    72: "Y Detholydd.", 74: "Hydref 25, 1862.", 1991: "(Chwedl oddiar lafar gwlad.)", 16350: "(Gan Cynddelw.)", 17240: "(Gan Cynddelw.)",
    16598: "Gan Glasynys.", 22174: "Gan J. Ceiriog Hughes.", 22240: "Gan Glasynys.", 25133: "Gan Nicander.",
    25455: "Gan Glasynys.", 18127: "(O hen ysgrif-lyfr.)",
}
# the fines laid on the men of Môn after the war (Owen Glyndwr), a table the scan breaks up
TABLE = (7990, 8034)
MON_TABLE = ("Cwmwd Llifon, 414 o bersonau, £100 18s. 8c.\nCwmwd Menai, 308, £65 10s. 8c.\nCwmwd Talybolion, 399, £123 16s. 4c.\n"
             "Cwmwd Twrcelyn, 279, £83 5s. 8c.\nCwmwd Malltraeth, 326, £83 16s. 0c.\nCwmwd Tindaethwy, 389, £79 19s. 8c.\n"
             "2212, £537 7s. 0c.")

# Words that speak ill of figures of Welsh history are left out (EDITORIAL.md); "…" marks the gap.
CUTS = [
    # Seithenyn, the keeper of the sluices of Cantref y Gwaelod
    r"Nid ydym yn gwybod am well testyn i’r areithydd dirwestol na bywyd Seithenyn ab Seithyn Seidi\.",
    # Rhys Grythor, the crwth player at the Caerwys eisteddfodau (Pennod Cynddelw)
    r", a’i \w+ mor ffol pan yn hen a phan ydoedd yn ieuanc",
    r"ac nid oedd tros ddeugain mlynedd o ymarferiad wedi codi ei radd un gronyn yn uwch nag o’r blaen\. "
    r"Treuliodd ei oes i ofera a chrasdafodi, eto",
    # Iolo Morganwg (by Cynddelw)
    r"Gel\w+ meddwl mai aelod a\w+ mewn cymdeithas fuasai, oddigerth gydag ychydig o feirdd y rhai a edrychasent arno fel eu horacl\.",
]

SURE = [
    (r"à", "â"), (r"[òó]", "ô"), (r"[èé]", "e"), (r"ù", "u"), (r"Ẅ", "W"), (r"Ÿ", "Y"), (r"Ò", "O"), (r"[ÈÉ]", "E"),
    (r"cÌL", "ch"), (r"Ì", "l"), (r"Í", "l"), (r"Ù", "ll"), (r"Ü", "fl"), (r"^[üÔ](?=nd\b)", "O"), (r"ö['’]?", "ff"), (r"Ö", "O"),
    (r"îí|Îí", "n"), (r"íî|íì", "ff"), (r"\\[vVyY]", "w"), (r"\\", ""), (r"(?<=[a-z])&(?=[a-z])", "a"), (r"(?<=[a-z])\}", "y"),
    (r"[ẃẁẅ]", "ŵ"), (r"[ẂẀ]", "Ŵ"), (r"(?<=[a-zŵ])[ýỳÿ]|[ýỳÿ](?=[a-z])", "ŷ"), (r"[ÝỲ]", "Y"), (r"á", "â"),
    (r"(?<=[a-zâêîôûŵŷ])U(?=[a-z]|\b)", "ll"), (r"(?<=[a-z])ü", "ll"),
    (r"fF|fP|íf|fí|íF|Fí", "ff"), (r"^ÍF|^íF", "Ff"), (r"(?<=[a-z])1(?=[a-z])|^1(?=[a-z]{2})", "l"), (r"(?<=[a-z])0(?=[a-z])|^0(?=[a-z])", "o"),
    (r"(?<=[a-z])11(?=\b|[a-z])", "ll"), (r"j['\-\^]|j(?=[bcdfghlmnprstw]{2})", "y"), (r"\^v", "w"), (r"\^V", "W"), (r"(?<=[a-z])\^", "y"),
    (r"^3'", "y'"), (r"(?<=[a-z])3(?=[a-z])", "y"), (r"^Eh(?=[a-zŵŷ])", "Rh"), (r"ì$", "i"), (r"(?<=[a-z])ì(?=[a-z])", "i"),
    (r"cli(?=[aouwy])", "ch"), (r"tli(?=[aeiouwy]|$)", "th"), (r"(?<=[a-z])tli", "th"), (r"rli(?=[aeiouwy])", "rh"),
    (r"^l(?=(?:orwerth|arll|arlles|esu|onawr|olo|euan|ago|dwal|eithydd|euaf|fan\b))", "I"),
    (r"(?<=[a-z])í(?=[aeiouwy])", "i"), (r"í(?=[bcdglmnprst])", "f"), (r"í$", "i"),
]
# the scan's usual misreadings, tried on the lower-cased word: (scan, printed, cost)
AMB = [("li", ["h", "ll"], 1), ("cli", ["ch"], 1), ("tli", ["th"], 1), ("ii", ["u", "n", "ll", "h", "ri"], 1), ("u", ["ll", "n"], 1),
       ("n", ["u"], 1), ("ui", ["ll"], 1), ("ü", ["ll", "il"], 1), ("í", ["f", "ff", "i"], 1), ("j", ["y"], 1), ("rn", ["m"], 1),
       ("m", ["rn"], 2), ("cl", ["d"], 2), ("tb", ["th"], 1), ("cb", ["ch"], 1), ("fl", ["ff"], 1), ("fi", ["ff"], 2),
       ("nnr", ["mr"], 1), ("h", ["b"], 1), ("b", ["h"], 1), ("c", ["e"], 2), ("e", ["c"], 2), ("i", ["l"], 2), ("l", ["i", "ll"], 2),
       ("t", ["f"], 2)]
# put right by hand, from the sense
MANUAL = {"jti": "yn", "jm": "yn", "jn": "yn", "jt": "yn", "j": "y", "lieb": "heb", "lolo": "Iolo", "yu": "yn", "lie": "lle",
          "ya": "yn", "iel": "fel", "fM": "ff", "rliy": "rhy", "daiileuydd": "darllenydd", "geuym": "genym", "oclir": "ochr",
          "wecli": "wedi", "crogl": "crogi", "uugwr": "ungwr", "oil": "oll", "011": "oll", "Tn": "Yn", "Tr": "Yr", "T": "Y", "Tna": "Yna",
          "eobin": "robin", "eoli": "roli", "eolant": "rolant", "eisiart": "risiart", "eichard": "richard", "eichmond": "richmond",
          "euddlan": "rhuddlan", "eoger": "roger", "ealph": "ralph", "eagfyr": "ragfyr", "euthin": "rhuthin", "euthyn": "rhuthyn",
          "euth": "ruth", "eicardi": "ricardi"}
# real words of 1862 that look like scan slips: never changed
KEEPW = {"gau", "gweli", "weithian", "clud", "hau", "eog", "tynu", "thynu", "rhanu", "gwenu", "wenu", "glynu", "cau", "gwau",
         "ffau", "garn", "wun", "dynu", "nghau", "gwanu", "canu", "ganu", "chanu", "llanu", "honu",
         "carn", "camau", "clir", "jac", "nawr", "teiau", "brau",
         "hu", "bawdd", "hwrdd", "hanadl", "hur", "bennill", "bawd", "haedd"}


# phrases put right by hand after mending
PHRASES = [("fCardigan Bayj", "(Cardigan Bay)"), ("fCardigan BayJ", "(Cardigan Bay)"), ("y iyryd", "y pryd"), ("{rnythoìogy)", "(mythology)"),
           ("“ ", "“"), (" ”", "”")]


def lexicon():
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if f.endswith("cymru-fu.json"):
            continue
        for ch in json.load(open(f, encoding="utf-8"))["chapters"]:
            if ch.get("lang") != "la":
                for p in ch.get("welsh", []):
                    c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p))
    return c


def sure(w):
    if re.fullmatch(r"[A-Z][a-z]*[A-Z][A-Za-z]*", w) and re.search(r"[a-z]", w[1:]) and not w.startswith(("Mc", "Mac")):
        w = w[0] + w[1:].lower()          # small capitals read in mixed case: NiD, EiRY
    for a, b in SURE:
        w = re.sub(a, b, w)
    return w


def variants(w, limit=800):
    sites = [(m.start(), m.end(), reps, cost) for pat, reps, cost in AMB if not (cost == 2 and len(w) < 4)
             for m in re.finditer(re.escape(pat), w)]
    out = {}
    for k in (1, 2, 3):
        for combo in itertools.combinations(sites, k):
            spans = sorted(combo)
            cost = sum(s[3] for s in spans)
            if cost > 3 or any(spans[i][1] > spans[i + 1][0] for i in range(len(spans) - 1)):
                continue
            for reps in itertools.product(*[s[2] for s in spans]):
                s, last = "", 0
                for (a, b, _, _), r in zip(spans, reps):
                    s, last = s + w[last:a] + r, b
                v = s + w[last:]
                out[v] = min(cost, out.get(v, 9))
                if len(out) > limit:
                    return out
    return out


class Mender:
    def __init__(self, tokens, ext):
        self.own, self.ext, self.cache = collections.Counter(t.lower() for t in tokens), ext, {}

    def f(self, w):
        return self.own.get(w, 0) + 3 * min(self.ext.get(w, 0), 20)

    def fix(self, w):
        if w not in self.cache:
            self.cache[w] = self._fix(w)
        return self.cache[w]

    def _fix(self, w):
        if w in MANUAL:
            return MANUAL[w]
        lw = w.lower()
        cap = w[:1].isupper()
        if lw in KEEPW or re.fullmatch(r"[IVXLC]+", w):
            return w
        if lw in MANUAL:
            best = MANUAL[lw]
        else:
            base = self.f(lw)
            best, bf = lw, base
            vs = variants(lw)
            if cap and lw[:1] == "e":   # the scan reads a capital R as E: Eobin, Eisiart
                vs.update({"r" + v[1:]: c + 1 for v, c in list(vs.items()) if v[:1] == "e"} | {"r" + lw[1:]: 1})
            for v, cost in vs.items():
                if v == lw or (base >= 3 and cost > 1) or (cost > 2 and base > 0) or not (self.ext.get(v) or self.own.get(v, 0) >= 3) \
                        or (v.endswith("nn") and lw.endswith("nu")):
                    continue
                fv = self.f(v)
                need = max(4 * base, base + 6) if base >= 3 else max(5 * base, {1: 3, 2: 8, 3: 15}.get(cost, 15))
                if fv >= need and fv > bf:
                    best, bf = v, fv
        if best == lw:
            return w
        return best[:1].upper() + best[1:] if cap else best




def mend_text(s, mender):
    out = []
    for tok in re.split(r"(\s+)", s):
        m = re.fullmatch(r"([\"'“‘(\[*•■]*)(.*?)([.,;:!?)\]\"'”’]*)", tok)
        pre, core, post = m.groups() if m else ("", tok, "")
        if core and re.search(r"[A-Za-zÀ-ÿ]", core):
            parts = re.split(r"(['’\-—])", sure(core))
            core = "".join(mender.fix(p) if re.fullmatch(r"[^\W\d_]+", p) else p for p in parts)
        out.append(pre + core + post)
    return "".join(out)


def tidy(s):
    s = re.sub(r"[■•♦©®°«»%£]+(?=[A-Za-z])", "", s)
    s = s.replace("''", '"').replace("' '", '"').replace("*'", '"').replace("•'", '"')
    s = re.sub(r"\s+([,;:!?.])", r"\1", s)
    s = re.sub(r"([;:!?])(?=[A-Za-z])", r"\1 ", s)
    s = re.sub(r":\s*—", ":—", s)
    s = re.sub(r'(^|[\s(\[—])"\s+(?=\S)', r'\1"', s)                 # the scan's space after an opening quote
    s = re.sub(r'(?<=\S)\s+"(?=[\s,.;:!?)\]—]|$)', '"', s)            # and before a closing one
    s = re.sub(r'(?:^|(?<=[\s(\[—]))"', "“", s).replace('"', "”")
    s = re.sub(r"(?<=\w)'(?=\w)|(?<=\w)'|'(?=\w)", "’", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def is_caps(t):
    let = [c for c in t if c.isalpha()]
    return len(let) >= 4 and sum(c.isupper() for c in let) / len(let) > 0.75


def is_head_line(t):
    """A running head, page number or speck."""
    let = [c for c in t if c.isalpha()]
    if len(let) < 3 and not re.search(r"[a-z]{2}", t):
        return True
    if is_caps(t):
        return True
    if re.match(r"^\d{1,3}[a-z]?\s", t) and len(t) < 30 and is_caps(re.sub(r"^\S+\s", "", t) + "XXXX"):
        return True
    return False


def lines_of(path):
    raw = open(path, encoding="utf-8").read().split("\n")
    out = []      # (kind, text, lineno): kind 'head', 'piece', 'text', 'gap'
    for n in list(range(PREFACE[0], PREFACE[1] + 1)) + list(range(BODY, len(raw) + 1)):
        t = re.sub(r"\s+", " ", raw[n - 1]).strip()
        if TABLE[0] <= n <= TABLE[1]:
            if n == TABLE[0]:
                out.append(("text", "\0T" + MON_TABLE, n))
            continue
        if n in HEADS:
            title, piece = HEADS[n]
            out.append(("piece" if piece else "head", title, n))
            continue
        if n in DROP:
            continue
        if n in LINE_FIX:
            out.append(("text", "\0S" + LINE_FIX[n], n))
            continue
        if n in KEEP:
            k = KEEP[n]
            out.append(("text", t if k is None else k if k.isupper() else "\0S" + k, n))
            continue
        if not t:
            out.append(("gap", "", n))
            continue
        if is_head_line(t):
            out.append(("page", "", n))
            continue
        if re.match(r"^\*\s*\S|^•\s+\S", t) and not t.startswith("*'"):
            out.append(("note", t, n))
            continue
        out.append(("text", t, n))
    return out


def paragraphs(items):
    """Group the lines of one piece into paragraphs and poems."""
    # drop footnotes: a "*" line and what follows it to the page end
    clean, skip = [], False
    for k, t, n in items:
        if k == "note":
            skip = True
            continue
        if k == "page":
            skip = False
            continue
        if skip and k == "text":
            continue
        clean.append((k, t, n))
    texts = [(k, t) for k, t, n in clean]
    # mark poem lines: a run of 3+ short lines each opening with a capital or a quote
    idx = [i for i, (k, t) in enumerate(texts) if k == "text"]
    verse = set()
    def versey(t):
        return len(t) < 52 and re.match(r"^[\"'“‘(\[*•]*\s*[A-ZÀ-ÝŴŶ0-9]", t) and not t.endswith("-")
    run = []
    for i in idx + [None]:
        if i is not None and versey(texts[i][1]):
            run.append(i)
            continue
        if len(run) >= 3 and i is not None and re.match(r"[a-zŵŷ]", texts[i][1]):
            run = run[:-1]          # the first line of a prose paragraph, not the last of the poem
        if len(run) >= 3:
            verse.update(run)
        run = []
    pars, cur, cur_v = [], [], False
    def flush():
        nonlocal cur
        if cur:
            pars.append(("v" if cur_v else "p", cur))
        cur = []
    prev_gap = False
    for i, (k, t) in enumerate(texts):
        if k == "gap":
            prev_gap = True
            continue
        if k != "text":
            continue
        v = i in verse
        if v != cur_v:
            flush()
            cur_v = v
        elif cur:
            last = cur[-1]
            if v:
                if prev_gap and len(cur) >= 2:
                    flush()
            elif (len(last) < 44 and re.search(r"[.!?:;\"'”]\s*$", last)) or (prev_gap and re.search(r"[.!?\"”]\s*$", last) and len(last) < 50):
                flush()
        cur.append(t)
        prev_gap = False
    flush()
    out = []
    for kind, ls in pars:
        if kind == "v":
            out.append("\n".join(ls))
        else:
            s = ""
            for l in ls:
                if s.endswith("-") and not s.endswith("--") and re.match(r"[a-zŵŷâêîôû]", l):
                    s = s[:-1] + l
                else:
                    s = (s + " " + l) if s else l
            out.append(s)
    return out


def pieces(path):
    items = lines_of(path)
    out, cur = [], None
    for k, t, n in items:
        if k == "piece":
            cur = {"title": t, "line": n, "items": [], "subs": []}
            out.append(cur)
        elif k == "head":
            cur["items"].append(("text", "\0## " + t, n))
        else:
            cur["items"].append((k, t, n))
    return out


def build(path):
    ps = pieces(path)
    ext = lexicon()
    # first pass: words for the book's own counts
    tokens = []
    for p in ps:
        for k, t, n in p["items"]:
            if k == "text" and not t.startswith("\0"):
                tokens += [sure(w) for w in re.findall(r"[^\W\d_]+", t)]
    mender = Mender(tokens, ext)
    for p in ps:
        items = p["items"]
        # headings inside a piece split it into runs
        runs, run = [], []
        for it in items:
            if it[1].startswith("\0"):
                runs.append(run)
                runs.append(it[1])
                run = []
            else:
                run.append(it)
        runs.append(run)
        pars = ["## " + p["title"]]
        for r in runs:
            if isinstance(r, str):
                pars.append(r[2:] if r[1] in "TS" else "## " + r[4:])
                continue
            for q in paragraphs(r):
                q = tidy(mend_text(q, mender)) if "\n" not in q else "\n".join(tidy(mend_text(x, mender)) for x in q.split("\n"))
                if q:
                    pars.append(q)
        p["pars"] = [cut(x) for x in pars]
    return ps, mender


def cut(s):
    for a, b in PHRASES:
        s = s.replace(a, b)
    for c in CUTS:
        s = re.sub(c, "…", s)
    return re.sub(r"…\s*…|…\.", "…", s)


def words(ps):
    return sum(len(x.split()) for p in ps for x in p["pars"] if not x.startswith("## "))


def slug(s):
    s = s.lower().replace("’", "").replace("ŵ", "w").replace("ŷ", "y").replace("â", "a").replace("ô", "o")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


ABOUT = {"Cantref y Gwaelod": ("legend-cantre.html", ("About Cantre’r Gwaelod", "Am Gantre’r Gwaelod")),
         "Ystori Cilhwch ac Olwen, neu Hanes y Twrch Trwyth": ("legend-culhwch.html", ("About Culhwch and Olwen", "Am Culhwch ac Olwen")),
         "Owen Glyndwr": ("person-owain-glyndwr.html", ("About Owain Glyndŵr", "Am Owain Glyndŵr")),
         "Math ab Mathonwy: Hen Fabinogi Gymreig": ("person-math.html", ("About Math fab Mathonwy", "Am Math fab Mathonwy")),
         "Llewelyn, ein Llyw Olaf: Bywgraffiad": ("person-llywelyn-ap-gruffudd.html", ("About Llywelyn ap Gruffudd", "Am Llywelyn ap Gruffudd")),
         "Branwen Ferch Llyr: Hen Fabinogi Gymreig": ("legend-branwen.html", ("About Branwen", "Am Franwen")),
         "Iarlles y Ffynon: Hen Fabinogi Gymreig": ("legend-owain.html", ("About the Lady of the Fountain", "Am Iarlles y Ffynnon")),
         "Y Tylwyth Teg": ("legend-tylwyth.html", ("About the Tylwyth Teg", "Am y Tylwyth Teg")),
         "Traddodiadau Eryri": ("legend-tylwyth.html", ("About the Tylwyth Teg", "Am y Tylwyth Teg")),
         "Iolo Morganwg": ("person-iolo-morganwg.html", ("About Iolo Morganwg", "Am Iolo Morganwg")),
         "Gwrtheyrn a’i Amseroedd": ("text-vortigern.html", ("About Gwrtheyrn", "Am Wrtheyrn")),
         "Twm Sion Catti": ("legend-twm.html", ("About Twm Siôn Cati", "Am Twm Siôn Cati"))}


# parts of about 7,000-12,000 words: (part id, the title its first piece starts with); Llewelyn is cut in two
PARTS = [("cantref-y-gwaelod", "Rhagdraith"), ("syr-hywel-ab-huw", "Twm Gelwydd Teg"), ("cilhwch-ac-olwen", "Ystori Cilhwch"),
         ("priodi-a-chladdu", "Ffrae Farddol"), ("gwrtheyrn", "Gwrtheyrn"), ("owen-glyndwr", "Owen Glyndwr"),
         ("math-ab-mathonwy", "Math ab Mathonwy"), ("doethion-rhufain", "Ystori Doethion"), ("nant-gwrtheyrn", "Priodas yn Nant"),
         ("robin-ddu-ddewin", "Robin Ddu"), ("llewelyn-1", "Llewelyn"), ("llewelyn-2", None), ("branwen", "Branwen"),
         ("iolo-morganwg", "Iolo Morganwg"), ("noson-yn-yr-hafod", "Noson yn yr Hafod"), ("iarlles-y-ffynon", "Iarlles y Ffynon"),
         ("nos-nadolig", "Nos Nadolig"), ("y-gwiberod", "Y Gwiberod"), ("arian-daear", "Chwilio am Arian"),
         ("traddodiadau-eryri", "Traddodiadau Eryri")]


# text pages that print a piece of the book get a "Read it in full" button to its part
ALSO = {"math-ab-mathonwy": ["text-animals.html", "text-glasynys.html"], "traddodiadau-eryri": ["text-lhuyd.html"]}


def halves(p):
    """Cut a long piece at the paragraph nearest its middle."""
    pars, half, acc = p["pars"], words([p]) / 2, 0
    for i, x in enumerate(pars):
        if not x.startswith("## "):
            acc += len(x.split())
        if acc >= half and not pars[i + 1].startswith("## "):
            return dict(p, pars=pars[:i + 1], part=1), dict(p, pars=["## " + p["title"] + " (parhad)"] + pars[i + 1:], part=2)


def group(ps):
    parts, cur = [], None
    starts = [(pid, t) for pid, t in PARTS]
    k = 0
    for p in ps:
        if k < len(starts) and starts[k][1] and p["title"].startswith(starts[k][1]):
            if starts[k][0].endswith("-1"):
                h1, h2 = halves(p)
                parts.append((starts[k][0], [h1]))
                parts.append((starts[k + 1][0], [h2]))
                k += 2
                continue
            parts.append((starts[k][0], [p]))
            k += 1
        else:
            parts[-1][1].append(p)
    assert k == len(starts), (k, starts[k:])
    return parts


def short(t):
    return re.split(r": |, neu ", t)[0].replace(" (parhad)", "")


def listing(ts, und):
    if len(ts) > 5:
        return ", ".join(ts[:4]) + (" and other pieces" if und == "and" else " a darnau eraill")
    return ", ".join(ts[:-1]) + f" {und} " + ts[-1] if len(ts) > 1 else ts[0]


def main(path):
    ps, mender = build(path)
    chapters = []
    for cid, grp in group(ps):
        first, last = grp[0], grp[-1]
        if first["title"] == "Rhagdraith" and len(grp) > 1:
            first = grp[1]
        a, b = short(first["title"]), short(last["title"])
        pa, pc = (f", part {grp[0]['part']}", f", rhan {grp[0]['part']}") if grp[0].get("part") else ("", "")
        if len(grp) == 1:
            en, cy = a + pa, a + pc
        else:
            en, cy = (f"{a}{pa}, to {b}", f"{a}{pc}, hyd {b}") if pa else (f"{a} to {b}", f"{a} hyd {b}")
        pars = [x for p in grp for x in p["pars"]]
        titles = [short(p["title"]) for p in grp if p["title"] != "Rhagdraith"]
        about = next((ABOUT[p["title"]] for p in grp if p["title"] in ABOUT), None)
        ch = dict(id=cid, en=en, cy=cy, welsh=pars,
                  sumEn=f"{listing(titles, 'and')}: from Cymru Fu, Isaac Foulkes’s book of the tales and traditions of Wales (1862), in its own Welsh.",
                  sumCy=f"{listing(titles, 'a')}: o Cymru Fu, llyfr Isaac Foulkes o chwedlau a thraddodiadau Cymru (1862), yn ei Gymraeg ei hun.")
        if about:
            ch["about"], ch["aboutLab"] = about[0], list(about[1])
        if cid in ALSO:
            ch["also"] = ALSO[cid]
        chapters.append(ch)
    if os.environ.get("DEBUG"):
        ch = collections.Counter()
        for w, v in mender.cache.items():
            if v != w:
                ch[(w, v)] = mender.own[w.lower()]
        for (w, v), n in ch.most_common(int(os.environ["DEBUG"])):
            print(n, w, "->", v)
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total = 0
    for c in chapters:
        w = sum(len(p.split()) for p in c["welsh"] if not p.startswith("## "))
        total += w
        print(c["id"], w, "|", c["en"])
    print("total", total, "parts", len(chapters))


if __name__ == "__main__":
    main(sys.argv[1])
