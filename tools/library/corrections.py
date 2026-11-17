"""Words the scans of the old editions misread, put right by hand after reading the text against the printed page's
sense (one table per book). welsh(paragraph, chapter) applies them. A key is a whole word as the scan has it."""
import re

# Lady Charlotte Guest's Welsh Mabinogion: scan reading -> the printed word
MABINOGION = {
    # an l read as i, a capital I read as l, H for ll
    "lie": "lle", "le": "Ie", "Had": "llad", "Hall": "llall", "Hawr": "llawr", "Haw": "llaw", "Hynn": "llynn",
    "Hetty": "lletty", "Has": "llas", "Hew": "llew",
    # one word each, put right from the sense and the Red Book text
    "osKyghor": "os kyghor", "oIL": "oll", "aelwyT": "aelwyt", "11am": "llam", "N01ynny": "no hynny",
    "ymflRist": "ymffust", "agoM": "agofal", "gWalchmei": "gwalchmei", "KyuartaJrwyd": "Kyuarwyd", "gyfJunu": "gyfaruu",
    "Mynvygcret": "Myn vygcret", "mynvygcret": "myn vygcret", "artliur": "arthur", "artbur": "arthur", "portbawr": "porthawr",
    "kwynr": "kwyr", "neiiad": "neuad", "nenad": "neuad", "ofnt": "ofut", "gofnt": "gofut", "Agofnt": "Agofut",
    "agafns": "agauas", "kymiryt": "kymryt", "iidunt": "udunt", "Achynon": "A chynon", "hono": "honno", "dyyawn": "dy iawn",
    "gogyfnch": "gogyfuch", "agkyfnartal": "agkyfuartal", "ynten": "ynteu", "gyennyf": "gennyf", "orff": "orffreis",
    "cheffy": "cheffyl", "yffy'nnawn": "yffynnawn", "ffnon": "ffon", "llllawen": "llawen", "llllinon": "llinon",
    "llllwydon": "llwydon", "tanlllachar": "tanllachar", "gwystllwys": "gwystlwys", "agollwython": "a golwython",
    "arllwydassant": "arlwydassant", "Ahoffnch": "A hoffach", "Uannercb": "llannerch", "llannercb": "llannerch",
}
# whole stretches the scans garbled, put back from the Red Book text as Rhys and Evans printed it (1887), in Guest's
# spelling: chapter -> [(scan text, printed text)]; a paragraph left empty is dropped
REPL = {
    "owain": [
        ("Yr amherawdyr arthur oed ygkaerllion", "\x00"),
        ("Llawr heb y kynon teckaf", "Ha wr heb y kynon teckaf"),
        ("oed y gwr du. A hoffach o lawer oed y gwr du. A hoffach o lawer oed gan Arthur", "oed y gwr du. A hoffach o lawer oed gan Arthur"),
        ("y ymweletYelet ami.", "y ymwelet ami."),
    ],
    "manawydan": [
        (" Probably agefyt.’ t -pni odmryomeu, aeuellp''", ""), ("ar seith meirch; - y maent", "ar seith meirch y maent"),
        ("gwna yr gwerth oo Gwnaf", "gwna yr gwerth a vynnych. Gwnaf"), ("riannon 3 aphryderi", "riannon aphryderi"), ("heb yiteu", "heb ynteu"),
    ],
    "branwen": [("y vwrw —s -yny peir", "y vwrw yny peir"), ("y vwrw —s yny peir", "y vwrw yny peir"), ("obop parth yr — Ef heb hi", "obop parth yr esgeir. Ef heb hi")],
    "macsen": [("o deuy di ac odeuy — di byth", "o deuy di ac odeuy di byth")],
    "peredur": [
        ("a diot y wise", "a diot y wisc amdanaw awnaethant."),
        ("thsbdcb. ar efsa.wc", ""),
        ("7 mntanaw Awnarthann. ac ynten aaeth y dsted.", "\x00"),
        ("re:Pei lledit y pryf ny rtaJin.*?y dylyy o !?honaw\\.",
         "Pei lledit y pryf ny chaffwn i o glot vwy noc un o honawch chwitheu. A mynet awnaeth ef yr lle yd oed y pryf ae lad. a dyuot attunt wynteu. a dywedut wrthunt. Kyfriuwch awch treul yr pan doethawch yma. ami ae talaf ywch areu heb y peredur. Ef adalawd udunt kymeint ac a dywawt pawb y dylyu o honaw."),
        ("Ny difciaf ragot Etlym gledyf coch ymyFyetwir iarll", "Ny chelaf vygkystlwn ragot. Etlym gledyf coch ym gelwir iarll"),
        ("Pwy a gymem ynneu", "Pwy a gymerwn ynneu"), ("nyt o€ y minneu", "nyt oes y minneu"), ("Allawen Tninrt wrthunt", "Allawen uuwyt wrthunt"),
        ("thiycbannwT", "thrychannwr"), ("thiychannwr", "thrychannwr"),
        ("ac ar bortli y gaer t krnanni mc e y bolawc a gyuarmiaflgei ac ef krnno hTmiT. ae eicfai y vendyth aoruc.",
         "ac ar borth y gaer y kyuaruu ac ef y balawc a gyuaruuassei ac ef kynno hynny. ac erchi y vendyth aoruc."),
        ("y dyffrynn)4Irynn oed", "y dyffrynn oed"), ("a gychwyn — nwys", "a gychwynnwys"), ("awnaethant — y nos", "awnaethant y nos"),
        ("Ac y gwr- — hayssant", "Ac y gwrhayssant"),
    ],
}

# paragraphs the scans lost altogether, written out again from the Red Book text in Guest's spelling
WHOLE = {
    ("owain", "Yr amherawdyr arthur oed ygkaerllion"): "Yr amherawdyr arthur oed yg kaerllion ar wysc. Sef yd oed yn eisted diwarnawt yny ystauell. ac y gyt ac ef owein uab uryen. a chynon uab clydno. a chei uab kyner. a gwenhwyuar ae llawuorynyon yn gwniaw wrth ffenestyr. A chyt dywettit uot porthawr ar lys arthur. nyt oed yr vn. Glewlwyt gauaelawr oed yno hagen ar ureint porthawr y aruoll yspeit a phellennigyon. ac y dechreu eu hanrydedu. ac y uenegi moes y llys ae deuawt udunt. Yr neb adylyei vynet yr neuad neu yr ystauell oe venegi idaw. Yr neb adylyei letty oe venegi idaw. Ac ymperued llawr yr ystauell yd oed yr amherawdyr arthur yn eisted. ar demyl o irvrwyn a llenn o bali melyngoch ydanaw. a gobennyd ae dudet o bali coch dan penn y elin. Ar hynny y dywawt arthur. Hawyr pei nam goganewch heb ef mi a gyskwn tra uewn yn aros vy mwyt. ac ymdidan a ellwch chwitheu. a chymryt ysteneit o ued a golwython y gan gei. A chyscu aoruc yr amherawdyr. A gofyn aoruc kynon uab klydno y gei yr hynn a adawssei arthur udunt. Minneu a vynnaf yr ymdidan da a edewit y minneu heb y kei.",
    ("peredur", "7 mntanaw Awnarthann. ac ynten aaeth y dsted."): "Ac ynteu aaeth y eisted. A gwedy dyuot y bwyll idaw ac arafhau edrych aoruc ar peredur. a gouyn pwy y marchawc. Arglwyd heb yr vn or morynyon. y gwas ieuanc teckaf a bonhedickaf or a weleist eiryoet. Ac yr duw ac yr dy syberwyt pwylla wrthaw. Yrot ti mi abwyllaf ac arodaf y eneit idaw heno. ac yna peredur adoeth attunt wrth y tan. Ac agymerth bwyt allynn. ac ymdidan ar rianed aoruc. Ac yna y dywawt peredur gwedy y vrwyscaw wrth y gwr du. Ryued yw gennyf kadarnet y dywedy di dy uot. Pwy a diodes dy lygat ti. Vn om kynnedueu oed heb y gwr du. pwy bynnac aovynhei imi yr hynn ydwyt ti yn y ouyn. ny chaffei y eneit gennyf nac yn rat nac ar werth. Arglwyd heb y uorwyn kyt dywetto ef ouered o vrwysged a medawt parth ac attat ti. Kywira y geir a dywedeist gynneu ac a edeweist wrthyfi.",
}

# more scans of the same printing to vote with (see guest_welsh.SECOND)
SECOND_MORE = {t: ["h-mabinogionfroml02mabigoog-0.txt", "h-mabinogionfromll00unse_0-0.txt"] for t in ("geraint", "culhwch", "rhonabwy")}
SECOND_MORE.update({t: ["h-mabinogionfroml00mabigoog-0.txt"] for t in ("pwyll", "branwen", "manawydan", "math", "macsen", "lludd")})
SECOND_MORE["taliesin"] = ["g-mabinogionfroml01mabigoog-0.txt", "h-mabinogionfroml00mabigoog-0.txt"]

JUNK = "#$%<>=@~¥£©®±•►▼♦«»\\"


def tidy(p):
    """Marks the scans leave that were never in the print: stray symbols, and a word with a scrap of the next line
    stuck to it after a ^ or } ("teckaf^kaf" -> "teckaf")."""
    def word(m):
        w = m.group(0)
        if re.search(r"[\^}{]", w):
            pre = re.split(r"[\^}{]", w)[0]
            if len(re.sub(r"\W", "", pre)) >= 2:
                return pre
            return ""
        return w
    p = re.sub(r"\S+", word, p)
    p = "".join(ch for ch in p if ch not in JUNK)
    p = re.sub(r"(?<=\w)\*+|\*+(?=\w)", "", p)
    p = re.sub(r"(?m)^[ .,;:]+|[ \t]{2,}", lambda m: "" if m.group(0).strip(" ") else " ", p)
    p = re.sub(r"\b([A-Z])([a-z])([A-Z]{2,})\b", lambda m: m.group(1) + m.group(2) + m.group(3).lower(), p)  # "PwYLL"
    return p.strip()


# a word the scans could not have printed (capitals inside a word, j, figures, doubled ii/vv): only these are mended
BAD = re.compile(r"[a-z][A-Z]|j|vv|ii|[0-9]|U[a-z]|[a-z]U|[a-z]L\b|[a-z]I")

# the same misreadings over and over in the 1849 scans, mended by rule inside a bad word only
RULES = [
    (r"f[lI1]?[FST5]|flf|fFf?", "ff"),          # ff printed close together: fF flF flS fT -> ff
    (r"(?<=[a-z])U(?=[a-z]|\b)", "ll"),         # hoU koUas gysswUt -> holl kollas gysswllt
    (r"^U(?=[aeiouwy])", "ll"),                 # Uydan Uech -> llydan llech
    (r"(?<=[a-z])L\b", "l"),                    # aralL pwlL -> arall pwll
    (r"(?<=[a-z])[lI]?I(?=[a-z]|\b)", "ll"),     # gwystIwys tanIlachar -> gwystlwys tanllachar (I is a misread l)
    (r"jm\b", "yn"), (r"jr", "y"), (r"j", "y"),  # uorwjm -> uorwyn, chjrfarch -> chyfarch, jmolchi -> ymolchi
    (r"(?<=[a-z])ii(?=[a-z]|\b)", "n"),          # drachefii hwiiiiw -> drachefn hwnnw
    (r"vv", "w"),
    (r"(?<=[a-z])3(?=[a-z])|^3(?=[a-z])", "y"),  # eim3niu -> eimyniu
]


def mend(w):
    if not BAD.search(w):
        return w
    for a, b in RULES:
        w = re.sub(a, b, w)
    return w


def welsh(p, chapter=None, table=None, repl=None):
    t = MABINOGION if table is None else table
    p = tidy(p)
    p = re.sub(r"[\w’']+", lambda m: t.get(m.group(0)) or t.get(mend(m.group(0)), mend(m.group(0))), p)
    for a, b in (REPL if repl is None else repl).get(chapter, []):   # written against the text as mended above
        if b == "\x00":   # the whole paragraph is put back by hand
            if p.startswith(a):
                p = WHOLE[(chapter, a)]
            continue
        p = re.sub(a[3:], lambda m: b, p, flags=re.S) if a.startswith("re:") else p.replace(a, b)
    return re.sub(r"[ \t]{2,}", " ", p).strip()
