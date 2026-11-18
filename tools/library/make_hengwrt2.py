"""Rebuild the library books from Robert Williams's Selections from the Hengwrt MSS., vol. II (London, 1892).

    python3 tools/library/make_hengwrt2.py <selectionsfromhe01willuoft_djvu.txt> [--stats]

The archive.org id says 01, but the scan is volume II (volume I, Y Seint Greal, is 02: make_greal.py). The volume prints
all the Welsh first (pp. 1-456), then all the English (pp. 437-747: Williams's translation, continued after the middle of
Purdan Padric by G. Hartwell Jones), then notes. Every piece has its English in the volume. Each piece is found here by
the lines of the scan where its Welsh and its English begin and end (`PIECES`; the titles, the editors' notes and the
page footnotes are left out, `DROP`). Inside a piece the chapters are numbered alike in both languages ("IV. —"), so they
are paired by number, as in make_greal.py, whose mending code is used here (`close_gaps`, `sure_cy`, `mend_rare`), with
make_tysilio.py's English mender (`clean_english`). Running heads are dropped by their capitals or by likeness to the
known heads (`HEADS`). Pages 334-335 of the Welsh (the end of Gwlat Ieuan, the start of Ipotis) are too badly scanned to
read; a note stands in their place. Six books are written (`BOOKS`), one JSON each in src/library_texts/.
"""
import collections, difflib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_greal as G      # noqa: E402
import make_tysilio as T    # noqa: E402
import en_spell as SP       # noqa: E402

OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")

# key: (Welsh first line, Welsh end line (not included), English first line, English end, first chapter number or 0 if
# the piece has no numbered chapters). Line numbers are those of the djvu text of selectionsfromhe01willuoft.
PIECES = {
    "charlymaen": (120, 5336, 20368, 24768, 1),
    "bown": (5339, 8412, 24771, 27385, 1),
    "purdan": (8415, 9401, 27490, 28331, 1),      # the English of chapters I-III is scanned twice (27388-27484): the second copy is used
    "meir": (9428, 10559, 28341, 29289, 1),
    "pechawt": (10569, 10797, 29292, 29485, 1),
    "croes": (10800, 11136, 29488, 29778, 1),
    "groglith": (11143, 11865, 29781, 30385, 1),
    "pilatus": (11868, 12192, 30388, 30671, 1),   # Pilatus I-VIII and Judas IX-XIV run on in one numbering
    "arwydon": (12194, 12262, 30674, 30760, 0),
    "sibli": (12266, 12645, 30763, 31097, 1),
    "pawl": (12648, 12947, 31100, 31387, 1),
    "pader": (12951, 13137, 31393, 31539, 1),
    "offeren": (13140, 13154, 31542, 31556, 0),
    "corff": (13157, 13176, 31559, 31579, 0),
    "gabriel": (13182, 13214, 31585, 31615, 0),
    "efengyl": (13217, 13373, 31618, 31753, 1),
    "doethion": (13380, 14429, 31759, 32639, 1),
    "olew": (14436, 14557, 32645, 32747, 1),
    "ieuan": (14561, 14918, 32752, 33023, 1),
    "ipotis": (14918, 15428, 33030, 33419, 1),
    "credo": (15431, 15539, 33426, 33513, 0),
    "lucidar": (15541, 19083, 33516, 36355, 1),
    "ymborth": (19086, 20350, 36358, 37275, 1),
}
# editors' notes, titles and footnotes inside the pieces (first, last line, both included)
DROP = [(9403, 9413), (12062, 12062), (12235, 12239), (15403, 15406), (20208, 20208), (20210, 20210), (20222, 20228),
        (20319, 20323), (20325, 20330), (30553, 30556), (33407, 33416)]
# the two pages of the Welsh that the scan could not read (pp. 334-335)
LOST = (14859, 14945)
LOST_IEUAN = ("[Ni ellir darllen tudalen 334 o argraffiad 1892 yn y sgan: mae’r llythrennau wedi’u camddarllen bron i gyd. "
              "Collir felly ddiwedd pennod XII a phenodau XIII–XV o’r Gymraeg. Mae’r Saesneg ar ei hyd.]")
LOST_IPOTIS = ("[Ni ellir darllen tudalen 335 o argraffiad 1892 yn y sgan, lle mae’r Ipotis yn dechrau. "
               "Mae’r Saesneg ar ei hyd.]")

HEADS = ["CAMPEU CHARLYMAEN", "BOWN O HAMTWN", "PURDAN PADRIC", "BUCHED MEIR WYRY", "Y SEITH PECHAWT MARWAWL",
         "EUANGEL NICODEMUS", "Y GROGLITH", "HANES PONTIUS PILATUS", "HISTORIA JUDAS", "ARWYDON CYN DYD BRAWT",
         "PROPHWYDOLYAETH SIBLI DOETH", "BREUDDWYT PAWL EBOSTOL", "PWYLL Y PADER", "RINWEDDEU GWRANDO OFFEREN",
         "RINWEDDEU GWELET CORFF CRIST", "EVENGYL IEUAN EBOSTOL", "SEITH DOETHON RUVEIN", "LLADING YN GYMRAEG",
         "YSTORYA GWLAT IEUAN VENDIGEIT", "IPOTIS YSPRYTAWL", "CREDO ST ATHANASIUS", "LUCIDAR", "YMBORTH YR ENAIT",
         "THE GESTS OF CHARLEMAGNE", "BOWN OF HAMTOUN", "PATRICKS PURGATORY", "THE LIFE OF THE VIRGIN MARY",
         "THE SEVEN DEADLY SINS", "THE GOSPEL OF NICODEMUS", "THE MASS OF GOOD FRIDAY", "THE HISTORY OF PONTIUS PILATE",
         "THE HISTORY OF JUDAS", "THE SIGNS BEFORE JUDGMENT DAY", "THE PROPHECY OF SIBYLLA THE WISE",
         "THE DREAM OF PAUL THE APOSTLE", "THE MEANING OF THE LORDS PRAYER", "THE VIRTUES OF HEARING MASS",
         "THE GOSPEL OF JOHN THE APOSTLE", "THE SEVEN WISE MEN OF ROME", "THE BLESSED OIL", "THE LAND OF THE BLESSED JOHN",
         "THE EMPEROR ADRIAN AND SPIRITUAL IPOTIS", "FATHER SON AND HOLY GHOST ONE GOD", "LUCIDARIUS", "THE FOOD OF THE SOUL"]
HEADS_L = [re.sub(r"[^A-Z]", "", h) for h in HEADS]


def is_head(line):
    """A running head, a title in capitals, a page number or a speck."""
    s = line.strip()
    if not s:
        return False
    if G.is_junk(s):
        return True
    toks = s.split()
    letters = [c for c in s if c.isalpha()]
    if len(letters) >= 5 and len(toks) <= 12 and sum(c.isupper() for c in letters) >= 0.6 * len(letters):
        return True
    if len(toks) <= 8:
        up = re.sub(r"[^A-Z]", "", s.upper())
        if len(up) >= 5 and any(difflib.SequenceMatcher(None, up, h).ratio() >= 0.72 for h in HEADS_L):
            return True
    return False


DASH = re.compile(r"^\s*['`\"]?([^\s—–]{1,12}?)\s*[\.,:;'^\-]*\s*[—–]+\s*-?\s*(.*)$")
NUM = str.maketrans({"Y": "V", "y": "V", "ý": "V", "Ỳ": "V", "A": "V", "v": "V", "T": "I", "t": "I", "J": "I", "j": "I",
                     "1": "I", "l": "I", "í": "I", "Í": "I", "ì": "I", "Ì": "I", "[": "I", "]": "I", "|": "I", "i": "I",
                     "O": "C", "0": "C", "o": "C", "G": "C", "c": "C", "x": "X", "H": "II", "U": "II", "n": "II", "u": "II",
                     "m": "III"})


def head_value(ln, n):
    """The chapter number a line opens with, if it is one of the next six after n. The scan misreads the figures
    (Y or y for V, T or l for I, n or H for II, O for C, a last I as L: XLTIL, LXyiI, XXVn, 0X1), so they are read loosely."""
    m = DASH.match(ln)
    if m and m.group(2).strip():
        s = re.sub(r"[\.,\^'`\":;\-\s]", "", m.group(1)).translate(NUM)
        for t in (s, s[:-1] + "I" if s.endswith("L") else None, s + "I", s[:-1]):
            v = G.roman(t) if t else None
            if v and n < v <= n + 6:
                return v, m.group(2)
    return G.head_value(ln, n)


def chapters(lines, first):
    """Cut a piece at its chapter heads (from `first` on, in order); lines before the first head are chapter 0."""
    out, n, cur = {0: []}, first - 1, None
    cur = out[0]
    seen_back = []
    for ln in lines:
        hv = head_value(ln, n) if first else None
        if hv:
            n = hv[0]
            cur = out.setdefault(n, [])
            ln = hv[1]
        cur.append(ln)
    if first and first not in out and any(x.strip() for x in out[0]):
        out[first] = out.pop(0)
    if not any(x.strip() for x in out.get(0, [])):
        out.pop(0, None)
    return out, seen_back


def mend_cy(t):
    t = re.sub(r"(?<=\w)l\)(?=\w)|\bl\)(?=[a-z])", "b", t)          # l) for b
    t = re.sub(r"(?<=\w)[\]\}]\)(?=\w)|\b[\]\}]\)(?=[a-z])", "p", t)
    t = G.sure_cy(t)
    t = re.sub(r"(?<=[a-z])AV|\bAV(?=[a-z])", "w", t)
    t = re.sub(r"(?<=[a-z])U\b", "ll", t)                 # hoU, ereiU
    t = re.sub(r"(?<=[a-z]{2})L\b", "l", t)               # gwreigawL
    t = re.sub(r"(?<=[a-z])\](?=[a-z])", "l", t)          # lio]I
    t = re.sub(r"\b6(?=[a-z])|(?<=[a-z])6\b", "w", t)     # the Red Book w, read as 6 (Ymborth yr Enait)
    t = re.sub(r"(?<=[a-z])[\^\*](?=\s|$)", "", t)
    t = re.sub(r"[\^\*•■]+", "", t)
    return re.sub(r"\s{2,}", " ", t).strip()


def ce_variants(w):
    """The scan reads e as c or o, a whole page at a time (thcy, othors, oscapo): every choice of those letters as e."""
    pos = [i for i, ch in enumerate(w) if ch in "co"]
    if not pos or len(pos) > 6:
        return set()
    out = set()
    for mask in range(1, 1 << len(pos)):
        v = list(w)
        for j, i in enumerate(pos):
            if mask >> j & 1:
                v[i] = "e"
        out.add("".join(v))
    return out


KEEP_EN = G.KEEP_EN | {"tho", "hast", "thee", "lo", "aye", "ye", "yc", "nay", "art", "doth", "hath", "wot", "wist", "quoth",
                       "lord", "god", "con", "coat", "cost", "cot", "cod", "cold", "colt", "cord", "core", "cope", "coy"}


def mend_word_en(vocab, own):
    """A word that is rare in the library's other English becomes the likeliest word one or two of the usual slips make
    of it (c or o for e above all: thc, tlicy, cvcr, othors), when that word is in the library (fifty times as common, if the
    misread form is there too), and in this book’s own English at least half as common as the misread form."""
    memo = {}

    def word(m):
        w = m.group(0)
        if w in memo:
            return memo[w]
        lw = w.lower()
        best = w
        if vocab[lw] < 30 and lw not in KEEP_EN and re.search(r"[a-z]", w):
            sc = -1
            for v in T.en_variants(w) | ce_variants(w):
                if not re.fullmatch(r"[A-Za-z]+", v):
                    continue
                lv = v.lower()
                f = vocab[lv] + own[lv]
                need = 3 if vocab[lw] == 0 else 50 * (vocab[lw] + 1)
                if vocab[lv] >= need and own[lv] * 2 >= own[lw] and f > sc:
                    best, sc = v, f
        memo[w] = best
        return best
    return word


def mend_en(t, word):
    t = G.sure_en(t)
    t = re.sub(r"(?<=\w)l\)(?=\w)|\bl\)(?=[a-z])", "b", t)          # l) for b
    t = re.sub(r"(?<=\w)[\]\}j]\)(?=\w)|\b[\]\}j]\)(?=[a-z])", "p", t)  # ]) for p
    t = re.sub(r";[iu]\b|;i(?=[a-z])", "a", t)
    t = re.sub(r"\((?:J|í|î|i)od\b", "God", t)
    t = re.sub(r"A\\'(?=[a-z])|\bAV(?=[a-z])", "W", t)
    t = re.sub(r"(?<=[a-z])F\b|(?<=[a-z])F(?=[a-z])", "f", t)  # ofF, difFerent
    t = re.sub(r"(?<=[a-z])U\b", "ll", t)                 # fcU, shriU
    t = re.sub(r"(?<=[a-z]{2})L\b", "l", t)
    t = re.sub(r"(?<=[A-Za-z])\](?=[a-z])", "l", t)       # a]l, ki]led
    t = re.sub(r"(?<=\w)\{\)(?=\w)", "p", t)                # ;i for a
    t = re.sub(r"(?<=[a-z]):u(?=[a-z])|\b:u(?=[a-z])", "an", t)
    t = re.sub(r"(?<=[a-z]):d\b", "al", t)
    t = re.sub(r"\((?:\||\[|j|pi|l|\]|\^)uoth|\(pioth", "quoth", t)
    t = re.sub(r"(?:^|(?<=\s))(?:11|1Í|lÍ|líí|lí|H|\^í|\*fí|íí|II)\s+(?=[A-Z\.])", "¶ ", t)   # the paragraph mark (¶)
    t = re.sub(r"(?:^|(?<=\s))(?:líí|lí|1Í)(?=[A-Z])", "¶ ", t)
    t = re.sub(r"[\^\*•■»«†‡§¥~]+", " ", t)
    t = re.sub(r"[A-Za-z][A-Za-z']*[A-Za-z]|[A-Za-z]", word, t)
    t = re.sub(r"\s+([,;:.!?)])", r"\1", t)
    return re.sub(r"\s{2,}", " ", t).strip()


CY_FIX = {"Had": "llad", "Hadawd": "lladawd", "lesu": "Iesu", "lessu": "Iessu", "leuan": "Ieuan", "losep": "Iosep",
          "loseph": "Ioseph", "rnab": "mab", "rnae": "mae", "Iiwnnw": "hwnnw", "Iiynny": "hynny"}
EN_FIX = {"0 ": "O ", "aud": "and", "Aud": "And", "thc": "the", "Thc": "The", "tlie": "the", "tliat": "that", "liis": "his",
          "hini": "him", "wliich": "which", "tbe": "the", "wbo": "who", "Ijy": "by", "uot": "not", "aiid": "and", "iu": "in",
          "ou": "on", "Charlernagne": "Charlemagne", "Charlemague": "Charlemagne", "Roiand": "Roland", "Eoland": "Roland",
          "Gharlemagne": "Charlemagne", "Charlomagne": "Charlemagne",
          "01iver": "Oliver", "Whp:n": "When", "üf": "of", "oi'": "of", "oí'": "of"}


# --- books and their pages ------------------------------------------------------------------------------------------
# page: (English title, Welsh title, [(piece, first chapter, last chapter, (English heading, Welsh heading) or None), ...])
H = {
    "charlymaen": ("The Gests of Charlemagne", "Campeu Charlymaen"),
    "bown": ("Bown of Hamtoun", "Bown o Hamtwn"),
    "purdan": ("Patrick’s Purgatory", "Purdan Padric"),
    "meir": ("The Life of the Virgin Mary", "Buched Meir Wyry"),
    "pechawt": ("The Seven Deadly Sins", "Y Seith Pechawt Marwawl"),
    "croes": ("The Gospel of Nicodemus: the story of the wood of the Cross", "Euangel Nicodemus: ystorya pren y Groc"),
    "groglith": ("The Mass of Good Friday", "Y Groglith"),
    "pilatus": ("The History of Pontius Pilate", "Hanes Pontius Pilatus"),
    "judas": ("The History of Judas", "Historia Judas"),
    "arwydon": ("The signs before Judgment Day", "Arwydon cyn dyd brawt"),
    "sibli": ("The Prophecy of Sibylla the Wise", "Prophwydolyaeth Sibli Doeth"),
    "pawl": ("The Dream of Paul the Apostle", "Breuddwyt Pawl Ebostol"),
    "pader": ("The meaning of the Lord’s Prayer, as St Hugh explains it", "Pwyll y Pader, val y traethawdd Hu Sant"),
    "offeren": ("The virtues of hearing Mass", "Rinweddeu gwrando offeren"),
    "corff": ("The virtues of seeing Christ’s Body", "Rinweddeu gwelet Corff Crist"),
    "gabriel": ("The message of the angel Gabriel to Mary", "Rhybudd Gabriel angel at Veir"),
    "efengyl": ("The Gospel of John the Apostle", "Evengyl Ieuan Ebostol"),
    "doethion": ("The Seven Wise Men of Rome", "Chwedleu Seith Doethon Rufein"),
    "olew": ("The Blessed Oil", "Ystorya yr Olew Bendigeid"),
    "ieuan": ("The Land of the Blessed John", "Ystorya Gwlat Ieuan Vendigeit"),
    "ipotis": ("The Emperor Adrian and Spiritual Ipotis", "Ipotis Ysprytawl"),
    "credo": ("How the Father, the Son and the Holy Ghost are One God", "Val y digawn y Tad ar Mab ar Yspryt Glan vot yn un Duw"),
    "lucidar": ("Lucidarius", "Lucidar"),
    "ymborth": ("The Food of the Soul", "Ymborth yr Enait"),
}

BOOKS = {
    "campeu-charlymaen": [
        ("1", "Chapters I–XX: the Pilgrimage of Charlemagne", "Penodau I–XX: Pererindod Siarlymaen",
         [("charlymaen", 1, 20, ("The Pilgrimage of Charlemagne", "Pererindod Charlymaen"))], None),
        ("2", "Chapters XXI–LIV: the Chronicle of Turpin", "Penodau XXI–LIV: Cronicl Turpin",
         [("charlymaen", 21, 54, ("The Chronicle of Turpin", "Llythyr Turpin"))], None),
        ("3", "Chapters LV–LXXIX: Otuel", "Penodau LV–LXXIX: Otfel",
         [("charlymaen", 55, 79, ("The Romance of Otuel", "Ystorya Otuel"))], None),
        ("4", "Chapters LXXX–C: the Song of Roland, Gwenwlyd’s treason", "Penodau LXXX–C: Cân Rolant, brad Gwenwlyd",
         [("charlymaen", 80, 100, ("The Song of Roland", "Cân Rolant"))], None),
        ("5", "Chapters CI–CXXI: Roncesvalles, and the end of Charlemagne", "Penodau CI–CXXI: Glyn Mieri, a diwedd Siarlymaen",
         [("charlymaen", 101, 999, None)], None),
    ],
    "bown-o-hamtwn": [
        ("1", "Chapters I–XXVI: Bown is sold, and Josian", "Penodau I–XXVI: gwerthu Bown, a Josian",
         [("bown", 1, 26, ("Bown of Hamtoun", "Bown o Hamtwn"))], None),
        ("2", "Chapters XXVII–XLVIII: Bown in prison, and his escape", "Penodau XXVII–XLVIII: Bown yng ngharchar, a’i ddianc",
         [("bown", 27, 48, None)], None),
        ("3", "Chapters XLIX–LXXI: Bown’s return, and his end", "Penodau XLIX–LXXI: dychwelyd Bown, a’i ddiwedd",
         [("bown", 49, 999, None)], None),
    ],
    "purdan-padric": [
        ("1", "Patrick’s Purgatory", "Purdan Padric", [("purdan", 0, 999, H["purdan"])], None),
        ("2", "The Life of the Virgin Mary", "Buched Meir Wyry", [("meir", 0, 999, H["meir"])], None),
        ("3", "The Seven Deadly Sins, the wood of the Cross, and the Mass of Good Friday",
         "Y Seith Pechawt Marwawl, pren y Groc, a’r Groglith",
         [("pechawt", 0, 999, H["pechawt"]), ("croes", 0, 999, H["croes"]), ("groglith", 0, 999, H["groglith"])], None),
        ("4", "Pilate, Judas, the signs of Doomsday, the Sibyl and the Dream of Paul",
         "Pilatus, Judas, arwyddion Dydd Brawd, Sibli a Breuddwyd Pawl",
         [("pilatus", 1, 8, H["pilatus"]), ("pilatus", 9, 999, H["judas"]), ("arwydon", 0, 999, H["arwydon"]),
          ("sibli", 0, 999, H["sibli"]), ("pawl", 0, 999, H["pawl"])], None),
        ("5", "The Lord’s Prayer, the Gospel of John, the Holy Oil, Prester John and Ipotis",
         "Pwyll y Pader, Efengyl Ieuan, yr Olew Bendigaid, Gwlad Ieuan Fendigaid ac Ipotis",
         [("pader", 0, 999, H["pader"]), ("offeren", 0, 999, H["offeren"]), ("corff", 0, 999, H["corff"]),
          ("gabriel", 0, 999, H["gabriel"]), ("efengyl", 0, 999, H["efengyl"]), ("olew", 0, 999, H["olew"]),
          ("ieuan", 0, 999, H["ieuan"]), ("ipotis", 0, 999, H["ipotis"]), ("credo", 0, 999, H["credo"])], None),
    ],
    "seith-doethion": [
        ("1", "The Seven Wise Men of Rome", "Chwedleu Seith Doethon Rufein", [("doethion", 0, 999, H["doethion"])], None),
    ],
    "lucidar": [],      # filled by size below
    "ymborth-yr-enaid": [],
}
# chapter `about` pages beside a whole page's (text pages of the site that tell of one piece)
ABOUT = {("purdan-padric", "4"): "text-sibyl.html", ("purdan-padric", "5"): "text-prester.html"}
ALSO = {("purdan-padric", "5"): ["text-oil.html"]}


def even_cut(nums, words, parts):
    """Cut chapter numbers into `parts` runs of near equal words."""
    total, out, acc, k = sum(words[n] for n in nums), [], 0, 1
    start = nums[0]
    for i, n in enumerate(nums):
        acc += words[n]
        if k < parts and acc >= total * k / parts and i + 1 < len(nums):
            out.append((start, n))
            start, k = nums[i + 1], k + 1
    out.append((start, nums[-1]))
    return out


def para(n, text, size):
    parts = G.split_long(text, size)
    if n:
        parts[0] = f"{G.to_roman(n)}. {parts[0][0].upper()}{parts[0][1:]}"
    return parts


def main(path, stats=False):
    raw = open(path, encoding="utf-8", errors="replace").read().split("\n")
    for a, b in DROP:
        for i in range(a - 1, b):
            raw[i] = ""
    for i in range(LOST[0] - 1, LOST[1]):
        raw[i] = ""
    raw[LOST[0] - 1] = "[…]"
    raw[LOST[0]] = "XIII. — " + LOST_IEUAN
    raw[PIECES["ipotis"][0] - 1] = "I. — " + LOST_IPOTIS
    raw = ["" if is_head(l) else l for l in raw]
    raw[LOST[0] - 1] = "[…]"

    cy_lines = [l for k, p in PIECES.items() for l in raw[p[0] - 1:p[1] - 1]]
    en_lines = [l for k, p in PIECES.items() for l in raw[p[2] - 1:p[3] - 1]]
    vocab_cy = collections.Counter(w.lower() for l in cy_lines for w in re.findall(r"[\w’'-]+", l))
    vocab_en = collections.Counter(w.lower() for l in en_lines for w in re.findall(r"[\w’'-]+", l))

    cy, en = {}, {}
    for key, (a, b, c, d, first) in PIECES.items():
        cch, _ = chapters(raw[a - 1:b - 1], first)
        ech, _ = chapters(raw[c - 1:d - 1], first)
        cy[key] = {n: G.join_lines(v, vocab_cy) for n, v in cch.items()}
        en[key] = {n: G.join_lines(v, vocab_en) for n, v in ech.items()}
        if first:
            last = max(max(cch), max(ech))
            mc = [n for n in range(first, last + 1) if n not in cch]
            me = [n for n in range(first, last + 1) if n not in ech]
            if mc or me or stats:
                print(f"{key}: chapters {first}-{last}; missing cy {mc} en {me}")

    # mend the Welsh as one body (the rare-word vote needs the whole book), then the English
    keys = [(k, n) for k in cy for n in sorted(cy[k])]
    vals = G.mend_splits([mend_cy(cy[k][n]) for k, n in keys])
    greal = os.path.join(OUTDIR, "seint-greal.json")
    others = [p for ch in json.load(open(greal, encoding="utf-8"))["chapters"] for p in ch["welsh"]] if os.path.exists(greal) else []
    vals, d1 = G.mend_rare(vals, G.PAIRS_CY, G.KEEP_CY | {"vn", "vu", "yn", "un", "dyn", "dym", "am", "an", "ym"}, others)
    for (k, n), v in zip(keys, vals):
        cy[k][n] = G.table(v, CY_FIX)
        for note in (LOST_IEUAN, LOST_IPOTIS):      # the notes as written, not as mended
            cy[k][n] = cy[k][n].replace(note.replace("’", "'"), note)
    vocab, own = collections.Counter(), collections.Counter()
    for f in os.listdir(OUTDIR):     # the English of the library's other books (not these, which are being made)
        if f.endswith(".json") and f[:-5] not in BOOKS and f != "brut-tysilio.json":
            for ch in json.load(open(os.path.join(OUTDIR, f), encoding="utf-8"))["chapters"]:
                for p in ch.get("english", []):
                    vocab.update(w.lower() for w in re.findall(r"[A-Za-z]+", p))
    for k in en:
        for n in en[k]:
            own.update(w.lower() for w in re.findall(r"[A-Za-z]+", en[k][n]))
    word = mend_word_en(vocab, own)
    for k in en:
        for n in en[k]:
            en[k][n] = G.table(mend_en(en[k][n], word), EN_FIX)
    own = collections.Counter(w.lower() for k in en for n in en[k] for w in re.findall(r"[A-Za-z]+", en[k][n]))
    fix = SP.speller(vocab, own)
    for k in en:
        for n in en[k]:
            en[k][n] = SP.apply(en[k][n], fix)

    words = {k: {n: len(cy[k].get(n, "").split()) + len(en[k].get(n, "").split()) for n in set(cy[k]) | set(en[k])} for k in cy}
    if stats:
        for k in cy:
            print(k, "cy", sum(len(v.split()) for v in cy[k].values()), "en", sum(len(v.split()) for v in en[k].values()))
    for book, key, parts, head in (("lucidar", "lucidar", 4, H["lucidar"]), ("ymborth-yr-enaid", "ymborth", 1, H["ymborth"])):
        nums = sorted(words[key])
        BOOKS[book] = [(str(i + 1), f"Chapters {G.to_roman(a)}–{G.to_roman(b)}", f"Penodau {G.to_roman(a)}–{G.to_roman(b)}",
                        [(key, a, b, head if i == 0 else None)], None) for i, (a, b) in enumerate(even_cut(nums, words[key], parts))]
        if parts == 1:
            BOOKS[book][0] = ("1", head[0], head[1]) + BOOKS[book][0][3:]

    for book, pages in BOOKS.items():
        out = []
        for pid, t_en, t_cy, runs, about in pages:
            w, e = [], []
            for key, a, b, head in runs:
                if head:
                    e.append("## " + head[0])
                    w.append("## " + head[1])
                for n in sorted(set(cy[key]) | set(en[key])):
                    if a <= n <= b:
                        if n in cy[key] and cy[key][n].strip():
                            w.extend(para(n if PIECES[key][4] else 0, cy[key][n], 170))
                        if n in en[key] and en[key][n].strip():
                            e.extend(para(n if PIECES[key][4] else 0, en[key][n], 200))
            ch = dict(id=pid, en=t_en, cy=t_cy, welsh=w, english=e)
            if about or (book, pid) in ABOUT:
                ch["about"] = about or ABOUT[(book, pid)]
            if (book, pid) in ALSO:
                ch["also"] = ALSO[(book, pid)]
            out.append(ch)
            if stats:
                print(f"  {book}-{pid}: cy {sum(len(p.split()) for p in w)} en {sum(len(p.split()) for p in e)} words")
        json.dump({"chapters": out}, open(os.path.join(OUTDIR, book + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"{book}: {len(out)} pages")
    print("mended (cy):", sum(d1.values()), d1.most_common(60 if stats else 20))


if __name__ == "__main__":
    main(sys.argv[1], "--stats" in sys.argv)
