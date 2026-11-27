"""The Myvyrian Archaiology of Wales (second edition, Denbigh: Thomas Gee, 1870) for the library:
src/library_texts/myvyrian-archaiology.json (welshOnly=True in src/library.py).

    python3 tools/library/make_myvyrian.py <myvyrianarchaiol00joneuoft_hocr.html | pages.pkl> [--heads]

then mend more slips by asking the other two scans of the same 1870 printing:
    python3 tools/library/vote_slips.py myvyrian-archaiology welsh poem <myvyrianarchaiol00jone_djvu.txt> <myvyrianarchaio00jone_djvu.txt>

The scan is archive.org's Tesseract hOCR of the Toronto copy (1,302 leaves; leaf = page + 37, + 39 later on). Every
page has a running head (the title of the piece, set across the middle of the page, with the page number) and two
columns. The editors' variant readings stand at the foot of the page in small type (x_size about 38 against 50 for the
text): every line under 42 is dropped, and so are the note marks the scan reads into the text (* " ^ ° and the small
figures). Verse is set a line to a line; a wider gap between lines is a new stanza. A line in capitals, or set larger,
is a title ("## "); a line that ends "ai cant" names the poet and is kept as its own short paragraph.

Division I, the poetry (pages 1-383), is cut into the parts in `PARTS` by printed page: a part begins at the first title
on its page. The scan's slips are mended by make_tysilio's `sure` (the stroked w read as 6 or ó, h as b or li, ll as U)
and `Mender` (a word changes only when the book, or the library's other Welsh, uses the changed word far more often).
"""
import json, os, pickle, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_tysilio as T   # noqa: E402

OUT = os.path.join(ROOT, "src", "library_texts", "myvyrian-archaiology.json")

# (first printed page, id, English title, Welsh title)
PARTS = [
    (1, "poems-01", "Aneirin: Y Gododin and the Odes of the Months", "Aneirin: Y Gododin a Gwawdodyn y Misoedd"),
    (22, "poems-02", "Taliesin I: his birth, the Battle of the Trees and the Spoils of Annwn", "Taliesin I: ei eni, Cad Goddeu a Phreiddeu Annwn"),
    (44, "poems-03", "Taliesin II: the Prophecy of Britain and the songs to Urien", "Taliesin II: Armes Prydain a’r canu i Urien"),
    (63, "poems-04", "Taliesin III: the Stanzas of the Graves and the Day of Judgement", "Taliesin III: Englynion y Beddau a Dydd Brawd"),
    (83, "poems-05", "Llywarch Hen: Geraint, Urien and Cynddylan", "Llywarch Hen: Geraint, Urien a Chynddylan"),
    (104, "poems-06", "Myrddin, Llefoed, Golyddan and Meigant", "Myrddin, Llefoed, Golyddan a Meigant"),
    (123, "poems-07", "Elaeth, Tysilio, Cuhelyn, Gwyddno and the old poems of Arthur", "Elaeth, Tysilio, Cuhelyn, Gwyddno a hen gerddi Arthur"),
    (140, "poems-08", "Meilyr, Gwalchmai and Cynddelw I", "Meilyr, Gwalchmai a Chynddelw I"),
    (161, "poems-09", "Cynddelw II: the war-band of Owain Gwynedd, the Lord Rhys and Llywelyn", "Cynddelw II: teulu Owain Gwynedd, yr Arglwydd Rhys a Llywelyn"),
    (177, "poems-10", "Cynddelw III, the Hirlas of Owain Cyfeiliog and Gwynfardd Brycheiniog", "Cynddelw III, Hirlas Owain a Gwynfardd Brycheiniog"),
    (197, "poems-11", "Hywel ab Owain Gwynedd and Prydydd y Moch", "Hywel ab Owain Gwynedd a Phrydydd y Moch"),
    (217, "poems-12", "Dafydd Benfras, Einion ap Gwgon and Meilyr ap Gwalchmai", "Dafydd Benfras, Einion ap Gwgon a Meilyr ap Gwalchmai"),
    (232, "poems-13", "Einion Wan, Llygad Gŵr, Elidir Sais and Llywelyn Fardd", "Einion Wan, Llygad Gŵr, Elidir Sais a Llywelyn Fardd"),
    (251, "poems-14", "Bleddyn Fardd, Philip Brydydd and the Prydydd Bychan", "Bleddyn Fardd, Phylip Brydydd a’r Prydydd Bychan"),
    (266, "poems-15", "Gruffudd ab yr Ynad Coch and the poets of the later 1200s", "Gruffudd ab yr Ynad Coch a beirdd diwedd y 1200au"),
    (283, "poems-16", "Casnodyn, Rhisierdyn and Gruffudd ap Maredudd", "Casnodyn, Rhisierdyn a Gruffudd ap Maredudd"),
    (301, "poems-17", "The odes of Gruffudd ap Maredudd and Gruffudd ap Dafydd ap Tudur", "Awdlau Gruffudd ap Maredudd a Gruffudd ap Dafydd ap Tudur"),
    (321, "poems-18", "Madog Dwygraig, Dafydd y Coed and the poets of the 1300s", "Madog Dwygraig, Dafydd y Coed a beirdd y 1300au"),
    (339, "poems-19", "Hywel ab Einion Lygliw, Llywelyn Goch and the Oracles of Myrddin", "Hywel ab Einion Lygliw, Llywelyn Goch a Gorddodau Myrddin"),
    (357, "poems-20", "The stanzas of the Snowy Mountain, the prophecies, the Office of Our Lady and the Black Book odes",
     "Englynion Eiry Mynydd, y daroganau, Officium B. Mariae ac awdlau’r Llyfr Du"),
]
LAST_PAGE = 382
# Divisions II and III, the prose: (first page, id, English title, Welsh title), and the page ranges done so far
PROSE_PARTS = [
    (383, "prose-01", "The preface and the Triads of the Island of Britain", "Y rhagymadrodd a Thrioedd Ynys Prydain"),
    (400, "prose-02", "The Triads of the third series, and their various readings", "Trioedd y drydedd gyfres, a’u hamrywiaethau"),
    (415, "prose-03", "Bonedd y Saint: the descent of the saints of the Island of Britain", "Bonedd Saint Ynys Prydain"),
    (476, "brut-1", "Brut Gruffudd ab Arthur I: Brutus and the coming of the Britons to the Island", "Brut Gruffudd ab Arthur I: Brutus a dyfodiad y Brythoniaid i’r Ynys"),
    (486, "brut-2", "Brut Gruffudd ab Arthur II: the kings of Britain, from Locrinus to Beli, Brân and Lludd", "Brut Gruffudd ab Arthur II: brenhinoedd Prydain, o Locrinus hyd Feli, Brân a Lludd"),
    (497, "brut-3", "Brut Gruffudd ab Arthur III: Caswallon and the Romans", "Brut Gruffudd ab Arthur III: Caswallon a’r Rhufeiniaid"),
    (508, "brut-4", "Brut Gruffudd ab Arthur IV: Macsen, Constantine and the coming of the Saxons", "Brut Gruffudd ab Arthur IV: Macsen, Cystennin a dyfodiad y Saeson"),
    (517, "brut-5", "Brut Gruffudd ab Arthur V: Emrys, Myrddin and Uthr Bendragon", "Brut Gruffudd ab Arthur V: Emrys, Myrddin ac Uthr Bendragon"),
    (529, "brut-6", "Brut Gruffudd ab Arthur VI: Arthur", "Brut Gruffudd ab Arthur VI: Arthur"),
    (544, "brut-7", "Brut Gruffudd ab Arthur VII: from Arthur to Cadwaladr", "Brut Gruffudd ab Arthur VII: o Arthur hyd Gadwaladr"),
    (602, "tywysogion-1", "Brut y Tywysogion, the Chronicle of the Princes, part 1", "Brut y Tywysogion, rhan 1"),
    (619, "tywysogion-2", "Brut y Tywysogion, the Chronicle of the Princes, part 2", "Brut y Tywysogion, rhan 2"),
    (636, "tywysogion-3", "Brut y Tywysogion, the Chronicle of the Princes, part 3", "Brut y Tywysogion, rhan 3"),
    (652, "saeson-1", "Brut y Saeson, the Chronicle of the Saxons, part 1", "Brut y Saeson, rhan 1"),
    (669, "saeson-2", "Brut y Saeson, the Chronicle of the Saxons, part 2", "Brut y Saeson, rhan 2"),
    (685, "aberpergwm-1", "Brut y Tywysogion as the wars were (the Aberpergwm copy), part 1", "Brut y Tywysogion val y bu ryfeloedd (llyfr Aberpergwm), rhan 1"),
    (701, "aberpergwm-2", "Brut y Tywysogion as the wars were (the Aberpergwm copy), part 2", "Brut y Tywysogion val y bu ryfeloedd (llyfr Aberpergwm), rhan 2"),
    (716, "brechfa-gruffudd", "Brut Ieuan Brechfa and the Life of Gruffudd ap Cynan", "Brut Ieuan Brechfa a Buchedd Gruffudd ap Cynan"),
    (735, "parthau", "Parthau Cymru and the names of the parishes of Wales", "Parthau Cymru a Henwau Plwyvau Cymru"),
    (751, "doethineb-1", "The preface to the third division, and the Wisdom of Cadog the Wise, part 1", "Rhagair y trydydd rhaniad, a Doethineb Catwg Ddoeth, rhan 1"),
    (771, "doethineb-2", "The Wisdom of Cadog the Wise, part 2", "Doethineb Catwg Ddoeth, rhan 2"),
    (789, "doethineb-3", "The Wisdom of Cadog the Wise, part 3", "Doethineb Catwg Ddoeth, rhan 3"),
    (811, "geraint", "Thomas ab Ieuan, and the Teaching of Geraint the Blue Bard", "Thomas ab Ievan, ac Athrawiaeth Geraint Vardd Glas"),
    (838, "diarhebion-1", "The Welsh proverbs, part 1", "Y Diarhebion Cymraeg, rhan 1"),
    (860, "diarhebion-2", "More proverbs, the triads of conduct and of song, the twenty-four feats and the nine huntings", "Ereill Ddiarhebion, Trioedd Moes a Cherdd, y Pedair Camp ar Ugain a’r Naw Helwriaeth"),
    (874, "trioedd-beirdd-1", "The Book of the Triads of the Bards of the Island of Britain (Thomas ab Ieuan, 1680), part 1", "Llyfr Trioedd Beirdd Ynys Prydain (Thomas ab Ievan, 1680), rhan 1"),
    (890, "trioedd-beirdd-2", "The Book of the Triads of the Bards of the Island of Britain, part 2", "Llyfr Trioedd Beirdd Ynys Prydain, rhan 2"),
    (904, "trioedd-beirdd-3", "The Book of the Triads of the Bards of the Island of Britain, part 3", "Llyfr Trioedd Beirdd Ynys Prydain, rhan 3"),
    (918, "dyfnwal-1", "The Triads of Dyfnwal Moelmud, called the Triads of the Crafts and of the Privileges, part 1", "Trioedd Dyfnwal Moelmud, a elwir Trioedd y Cludau a Thrioedd y Breiniau, rhan 1"),
    (932, "dyfnwal-2", "The Triads of Dyfnwal Moelmud, part 2", "Trioedd Dyfnwal Moelmud, rhan 2"),
    (944, "dyfnwal-3", "The Triads of Dyfnwal Moelmud, part 3, and Dosparth Cyfraith, from the laws of Hywel Dda", "Trioedd Dyfnwal Moelmud, rhan 3, a Dosparth Cyfraith, o gyfreithiau Hywel Dda"),
    (964, "cyfraith-1", "The Laws of Hywel Dda in Welsh, part 1", "Cyfreithiau Hywel Dda, rhan 1"),
    (975, "cyfraith-2", "The Laws of Hywel Dda in Welsh, part 2", "Cyfreithiau Hywel Dda, rhan 2"),
    (985, "cyfraith-3", "The Laws of Hywel Dda in Welsh, part 3", "Cyfreithiau Hywel Dda, rhan 3"),
    (997, "cyfraith-4", "The Laws of Hywel Dda in Welsh, part 4", "Cyfreithiau Hywel Dda, rhan 4"),
    (1011, "laws-1", "The Laws of Hywel Dda in English (Aneurin Owen): the preface and Book the First", "Cyfreithiau Hywel Dda yn Saesneg (Aneurin Owen): y rhagair a’r Llyfr Cyntaf"),
    (1026, "laws-2", "The Laws of Hywel Dda in English: Book the Second, part 1", "Cyfreithiau Hywel Dda yn Saesneg: yr Ail Lyfr, rhan 1"),
    (1037, "laws-3", "The Laws of Hywel Dda in English: Book the Second, part 2", "Cyfreithiau Hywel Dda yn Saesneg: yr Ail Lyfr, rhan 2"),
    (1047, "laws-4", "The Laws of Hywel Dda in English: Book the Third, part 1", "Cyfreithiau Hywel Dda yn Saesneg: y Trydydd Llyfr, rhan 1"),
    (1057, "laws-5", "The Laws of Hywel Dda in English: Book the Third, part 2, and the glossary", "Cyfreithiau Hywel Dda yn Saesneg: y Trydydd Llyfr, rhan 2, a’r eirfa"),
]
PROSE_PAGES = [(383, 431), (476, 601), (602, 750), (751, 963), (964, 1070)]
# the site's own pages about a part: (about, also)
LINKS = {"cyfraith-1": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "cyfraith-2": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "cyfraith-3": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "cyfraith-4": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "laws-1": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "laws-2": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "laws-3": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "laws-4": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), "laws-5": ("person-hywel-dda.html", ["event-the-laws-of-hywel-dda.html"]), 
         "doethineb-1": ("person-cadog.html", []), "doethineb-2": ("person-cadog.html", []), "doethineb-3": ("person-cadog.html", []),
         "geraint": ("person-iolo-morganwg.html", []), "trioedd-beirdd-1": ("person-iolo-morganwg.html", ["triads.html"]),
         "dyfnwal-1": ("person-dyfnwal-moelmud.html", []), "dyfnwal-2": ("person-dyfnwal-moelmud.html", []),
         "dyfnwal-3": ("person-dyfnwal-moelmud.html", ["person-hywel-dda.html"]),
         "poems-01": ("person-aneirin.html", ["event-y-gododdin.html"]), "poems-02": ("person-taliesin.html", ["legend-taliesin.html"]),
         "poems-03": ("person-taliesin.html", ["event-armes-prydein.html", "event-taliesin-sings-for-urien.html"]),
         "poems-04": ("person-taliesin.html", []), "poems-05": ("person-llywarch-hen.html", []),
         "poems-06": ("person-myrddin.html", []), "poems-08": ("person-gwalchmai.html", []), "poems-09": ("person-cynddelw.html", []),
         "poems-10": ("person-owain-cyfeiliog.html", []), "poems-11": ("person-prydydd-y-moch.html", []),
         "poems-15": ("person-gruffudd-ab-yr-ynad-coch.html", []), "prose-01": ("triads.html", []),
         "prose-02": ("text-third-triads.html", []), "prose-03": ("text-bonedd.html", []),
         "brut-1": ("story-brutus.html", []), "brut-5": ("person-myrddin.html", []), "brut-6": ("person-arthur.html", []),
         "brut-7": ("person-cadwaladr.html", []), "tywysogion-1": ("book-brut-tywysogion.html", []),
         "brechfa-gruffudd": ("person-gruffudd-ap-cynan.html", [])}
SMALL = {"a", "ac", "ab", "ap", "ai", "a’i", "am", "ar", "at", "i", "ir", "i’r", "o", "or", "o’r", "y", "yr", "yn", "yng", "ym",
         "ae", "a’u", "mab", "uab", "vab", "fab", "ferch", "verch", "and", "the", "of", "to", "on", "in", "with", "ei", "eu", "gan", "dros", "rhwng", "wrth"}


def load(path):
    if path.endswith(".pkl"):
        return pickle.load(open(path, "rb"))
    return T.hocr_pages(path)


def page_numbers(pages):
    """Printed page number of each leaf, from the figures in the running head, filled in between."""
    seen = {}
    for p in pages:
        nums = [int(l["text"]) for l in p["lines"] if l["y0"] < 300 and re.fullmatch(r"\d{1,4}", l["text"].strip())]
        if nums and 0 < p["leaf"] - nums[0] < 60:
            seen[p["leaf"]] = nums[0]
    out, keys = {}, sorted(seen)
    for p in pages:
        lf = p["leaf"]
        if lf in seen:
            out[lf] = seen[lf]
            continue
        before = [k for k in keys if k < lf][-1:]
        after = [k for k in keys if k > lf][:1]
        cands = [(lf - b, seen[b] + lf - b) for b in before] + [(a - lf, seen[a] - (a - lf)) for a in after]
        cands = [c for c in sorted(cands) if c[0] <= 8 and c[1] > 0]
        if cands:
            out[lf] = cands[0][1]
    return out


def is_caps(t):
    let = re.sub(r"[^A-Za-zÀ-ÿŵŷ]", "", t)
    return len(let) >= 3 and sum(c.isupper() for c in let) >= 0.75 * len(let)


def page_lines(p):
    """The page's text lines in reading order, as (text, y, size, column), without head, figures or notes."""
    W = p["W"]
    keep = []
    for l in p["lines"]:
        t = l["text"].strip()
        if l["size"] < 42 or not t:
            continue
        mid = (l["x0"] + l["x1"]) / 2
        if l["y0"] < 300 and (re.fullmatch(r"[\d\W]{1,6}", t) or abs(mid - W / 2) < 300 or re.match(r"\d{1,4}\s", t) or re.search(r"\s\d{1,4}$", t)):
            continue   # running head and page number
        if re.fullmatch(r"[\W\diIl|!]{0,3}", t):
            continue
        if l["x0"] < 40:
            t = re.sub(r"^[!|I\]\[]\s+", "", t)   # a speck at the edge of the page
        keep.append(dict(l, text=t))
    out = []
    right = lambda l: l["x0"] >= W * 0.42 or (l["x0"] > W * 0.3 and l["x1"] > W * 0.75)   # the right column starts near 0.44 W
    for c, col in enumerate((sorted([l for l in keep if not right(l)], key=lambda l: l["y0"]),
                             sorted([l for l in keep if right(l)], key=lambda l: l["y0"]))):
        for l in col:
            out.append((l["text"], l["y0"], l["size"], c, l["x0"]))
    return out


def blocks(pages, nums, lo, hi):
    """Paragraphs of Division I: ('head', text, page), ('poet', text, page) or ('verse', [lines], page)."""
    out, cur, last_y, last_page = [], None, None, None
    gaps = []
    for p in pages:
        n = nums.get(p["leaf"])
        if n is None or not lo <= n <= hi:
            continue
        lines = page_lines(p)
        for i in range(1, len(lines)):
            if lines[i][3] == lines[i - 1][3]:
                gaps.append(lines[i][1] - lines[i - 1][1])
    step = statistics.median(gaps) if gaps else 53
    prev = None
    for p in pages:
        n = nums.get(p["leaf"])
        if n is None or not lo <= n <= hi:
            continue
        for text, y, size, col, x in page_lines(p):
            if re.fullmatch(r"[ivxlcnrmIVXLCNRM]{1,6}[.,»:;]?", text):   # a stanza number (read as n., vn., IIL ...)
                cur, prev = None, ((n, col), y)
                continue
            head = (size >= 55 or is_caps(text)) and len(text) < 70
            if head:
                if out and out[-1][0] == "head" and prev and prev[0] == (n, col) and y - prev[1] < 2.2 * step:
                    a = out[-1][1]
                    out[-1] = ("head", a[:-1] + text.lower() if a.endswith("-") else a + " " + text, n)
                else:
                    out.append(("head", text, n))
                cur = None
            elif re.search(r"\b[aá]i?\s*[ck]an[t]?\.?$", text, re.I) and len(text) < 45 and (out and out[-1][0] == "head"):
                out.append(("poet", text, n))
                cur = None
            else:
                newstanza = cur is None or (prev and prev[0] == (n, col) and y - prev[1] > 1.45 * step)
                if newstanza:
                    cur = ("verse", [], n)
                    out.append(cur)
                cur[1].append(text)
            prev = ((n, col), y)
    return out


def blocks_prose(pages, nums, ranges):
    """Paragraphs of the prose: ('head', text, page) or ('prose', [lines], page); a line set in from its neighbours opens one."""
    out, cur = [], None
    for p in pages:
        n = nums.get(p["leaf"])
        if n is None or not any(a <= n <= b for a, b in ranges):
            continue
        lines = page_lines(p)
        body = statistics.mode([round(l[2]) for l in lines]) if lines else 50
        lines = [l for l in lines if l[2] >= body * 0.93 or is_caps(l[0])]   # notes are set smaller than the page's text
        for c in (0, 1):
            col = [l for l in lines if l[3] == c]
            for k, (text, y, size, _, x) in enumerate(col):
                if is_caps(text) and re.search(r"[A-Z]{4}", text) and len(text) < 70:
                    if out and out[-1][0] == "head" and out[-1][2] == n and cur is None:
                        a = out[-1][1]
                        out[-1] = ("head", a[:-1] + text.lower() if a.endswith("-") else a + " " + text, n)
                    else:
                        out.append(("head", text, n))
                    cur = None
                    continue
                if re.fullmatch(r"[ivxlcnrmIVXLCNRM]{1,6}[.,»:;]?", text):
                    continue
                here = min(m[4] for m in col[max(0, k - 3):k + 4])
                if cur is None or x - here > 30:
                    cur = ("prose", [], n)
                    out.append(cur)
                cur[1].append(text)
    return out


EN_FIX = {"Abaob. ": "", "fonns": "forms", "volnme": "volume", "Saiats axe": "Saints are", "TMs ": "This ", "Editobs": "Editors",
          "volume/ the": "volume, the", "A rchaiology": "Archaiology", "conmdered": "considered", "centuiy": "century",
          "Tysuio wi-ote": "Tysilio wrote", "difiSculty": "difficulty", "meagi-e": "meagre", "Arthui.": "Arthur.", "Llangai-van": "Llangarvan",
          "histoiy": "history", "ciixnimstance": "circumstance", "dialect'of": "dialect of", "accoimt": "account", "contempoi-ary": "contemporary",
          "intei-polations": "interpolations", "wovdd": "would", "observationTherefore": "observation. Therefore", "variety ( the": "variety of the"}
# Aneurin Owen's English of the laws (pp. 1011-1070)
EN_FIX.update({"Ho-WTEL": "HOWEL", "prince of alli> Cymru": "prince of all Cymru", "Tvith": "with", "wiUi": "with", "coontry": "country",
               "countky": "country", " bo found": " be found", "Godlmows": "God knows", "land and sou,": "land and soil,", "> evidences": "evidences",
               "h s own": "his own", "hia feet": "his feet", "Those three homa": "Those three horns", "himasdaered": "him as daered"})

ENGLISH = re.compile(r"\b(the|and|of|which|is|to|that|with|was)\b")


def title_case(t):
    t = re.sub(r"\s+", " ", t).strip(" .,:;")
    words = t.lower().split(" ")
    return " ".join(w if (i and w in SMALL) else w[:1].upper() + w[1:] for i, w in enumerate(words))


MARK = r"[\^\*®°\"“”•■©%£`»«™]"


def strip_marks(s):
    s = re.sub(MARK + r"+\d{0,3}", " ", s)
    s = re.sub(r"(?<=[A-Za-zÀ-ÿ])\d{1,3}(?=[\s.,;:]|$)", "", s)   # a note figure on a word
    s = re.sub(r"(?<![A-Za-zÀ-ÿ])['‘’]+(?![A-Za-zÀ-ÿ])|(?<![A-Za-zÀ-ÿ])['‘’]+(?=[A-Za-zÀ-ÿ])|(?<=[A-Za-zÀ-ÿ])['‘’]+(?![A-Za-zÀ-ÿ])", " ", s)
    s = re.sub(r"(?<!\w)\d{1,3}(?!\w)(?![.)])", " ", s)   # a lone note figure
    s = re.sub(r"\s+([.,;:!?])", r"\1", s)
    return re.sub(r"\s{2,}", " ", s).strip()


PRE = [(r"<fec\.?|&e\.", "&c."), (r"(?<![^\s])[\\<>|_~/♦]+(?![^\s])", ""), (r"(?<=[a-z])Av(?=[a-z])", "w"), (r"(?<=[a-z])T(?=[a-z]|\b)", "r"),
       (r"f[lI]F|fF|Ff(?=[a-z])", "ff"), (r"(?<=[a-z])U(?=[a-z]|\b)", "ll"), (r"(?<=[a-z])H(?=[a-z])", "ll"), (r"\biV(?=[a-z])", "N"),
       (r"(?<=[a-z])\\[v\\]", "w"), (r"\\", "")]


def mend_line(s, M):
    for a, b in PRE:
        s = re.sub(a, b, s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    out = []
    for tok in s.split(" "):
        m = re.fullmatch(r"([(\[]?)(.*?)([.,;:!?)\]—-]*)", tok)
        pre, core, post = m.groups()
        if core and re.search(r"[A-Za-z]", core) and "'" not in core and "’" not in core:
            new = M.fix(T.sure(core))
            if core[:1] in "IU" and new[:1].isupper() and new[:1] not in "IU" and out:
                new = new.lower()
            core = new
        out.append(pre + core + post)
    return small_caps(" ".join(out).replace("'", "’"))


def join_breaks(ls):
    """A verse line too long for the column runs on to the next line (after a hyphen, or not): put it back together."""
    out = []
    for s in ls:
        if out and out[-1].endswith("-") and s[:1].islower():
            out[-1] = out[-1][:-1] + s
        elif out and s[:1].islower():   # every verse line opens with a capital: a line in small letters is the end of the one before
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


def small_caps(s):
    """A word printed in capitals and small capitals (the first word of a poem) that the scan read as MoLAF, EwEiN."""
    return re.sub(r"\b([A-Z][a-zA-Z]*[a-z][A-Z][A-Za-z]*|[A-Z][a-z][A-Z]{2,}[A-Za-z]*)\b", lambda m: m.group(1)[0] + m.group(1)[1:].lower(), s)


# Titles and "... ai cant" lines are set in capitals and small capitals, which the scan reads worst: words put right by hand
HEAD_WORDS = {"Mamvnad": "Marwnad", "Mabwnad": "Marwnad", "Maewnad": "Marwnad", "Älarwnad": "Marwnad", "Marwxad": "Marwnad",
              "Maravnad": "Marwnad", "Makwnad": "Marwnad", "Pendragox": "Pendragon", "Casnodyx": "Casnodyn", "Ddarogax": "Ddarogan",
              "Englyniox": "Englynion", "Knglyn": "Englyn", "Arthex": "Arthen", "Gennilltn": "Gennillyn", "Owatn": "Owain",
              "Ywatn": "Ywain", "Maeed": "Mared", "Maeedudd": "Maredudd", "Gbuffudd": "Gruffudd", "Gruffüdd": "Gruffudd",
              "Ruffüdd": "Ruffudd", "Gruffüt": "Gruffut", "Tüdyb": "Tudyr", "Canü": "Canu", "Canüau": "Canuau", "Caííu": "Canu",
              "Iüruerth": "Iorweth", "Llymá": "Llyma", "Llyaia": "Llyma", "Hanîîer": "Hanner", "Arwyraîn": "Arwyrain",
              "Maeiie": "Mariae", "Gríffri": "Griffri", "Trahatarn": "Trahaearn", "Santatdd": "Santaidd", "Hopcy": "Hopcyn",
              "Camt": "Cant", "Aecant": "ae Cant", "Peydyd": "Prydyd", "Prydydjo": "Prydydd", "Breuax": "Breuan", "Ungwk": "Un Gwr",
              "Rhisserdyk": "Rhisserdyn", "Gaxt": "Gant", "Yavein": "Ywein", "Kyuakch": "Kyuarch", "Hywgsl": "Hywel", "Euq": "Eua",
              "Aeallenau": "Afallenau", "Myrdddi": "Myrddin", "Artmes": "Armes", "Deheubaeth": "Deheubarth",
              "Gogynveikdd": "Gogynveirdd", "Cynveiedd": "Cynveirdd", "Dyhtjddiant": "Dyhuddiant", "Gtfarch": "Gyfarch",
              "Taliesm": "Taliesin", "Yrymes": "Armes", "Dyddbrawd/": "Dyddbrawd", "Gayasgargerd": "Gwasgargerdd", "Yyrdin": "Vyrdin",
              "Fva": "Fwa", "Ihopcyn": "i Hopcyn", "Iorwth": "Iorwerth", "Aewyrein": "Arwyrein", "Eirid": "Ririd",
              "Varwtiad": "Varwnad", "Varynat": "Varwnat", "Iton": "Idon", "Dduvv": "Dduw", "Dduv": "Dduw", "Gennilltn": "Gennillyn",
              "Grufful": "Gruffut", "Marunad": "Marwnad", "Ynglynion": "Englynion", "Ddull": "Dduw", "Ddu'w": "Dduw"}
HEAD_FIX = {"Beut y Saeson": "Brut y Saeson", "Vrut y Tywysogion": None, "Brut Leuan Brechfa": "Brut Ieuan Brechfa",
            "Buchedd Hanes Geuffudd ab Cynan": "Buchedd neu Hanes Gruffudd ab Cynan", "Parthaü Cymru": "Parthau Cymru", "Par Thau Cymru": None,
            "Henwau Plwyvau Cymrü": "Henwau Plwyvau Cymru", "Drioedd Ynys Peydain": "Llyma Drioedd Ynys Prydain", "Llyma": None, "A Collection Historical Documents": "A Collection of Historical Documents",
            "Amr Ywi Aeth Au Pr Trioedd Blaenorol": "Amrywiaethau i’r Trioedd Blaenorol", "Waht": None, "Der": None, "Xxru": None, "Viti": None, "Môu": None, "I Anrhyfeddodau Alexan-": "Anrhyfeddodau Alexander",
            "Khas Wjutuxok Dschrkxt Gwarchan Maelderw": "Gwarchan Maelderw", "Breud D Gwalchmai": "Breuddwyd Gwalchmai",
            "Canu y y Vein Kyueilyawc": "Canu y Ywein Kyueilyawc", "Ail Vyrein": "Arwyrein", "Aw Dyl": "Awdyl",
            "Awdl Farwnad Lorw Erth fab Owain": "Awdl Farwnad Iorwerth fab Owain", "Marwnad Oron Yy Fychan a Foddoüd": "Marwnad Oronwy Fychan a Foddodd",
            "G. M. D. i Wenh ar o Fon. Marwnad. o L. E. D": "G. M. D. i Wenhwyfar o Fon. Marwnad. o L. E. D",
            "Madawg D Gratg ir Un Gwr. o L. E. D": "Madawg Dwygraig i’r Un Gwr. o L. E. D", "Dr Ndawd": "Drindawd",
            "O Saith W:eddi y Pader": "O Saith Weddi y Pader", "Attodia.d": "Attodiad", "Gwalch Iai ai Cant i Owain Gwyned": "Gwalchmai ai Cant i Owain Gwyned", "Marwnad y Tri Meib Gruffut uab Ll Velyn": "Marwnad y Tri Meib Gruffut uab Llywelyn"}
# Division III heading slips, mended inside a heading (pp. 751-963)
HEAD_SUBS = [("Elw]r", "Elwir"), ("Elwib", "Elwir"), ("Catwo ", "Catwg "), ("Catwu ", "Catwg "), ("Ddobth", "Ddoeth"),
             ("Gobeuau", "Goreuau"), ("Lolo ", "Iolo "), ("Mokganwg", "Morganwg"), ("B.b.d.", "B.B.D."), ("Hwk", "Hwn"),
             ("Diaehebion", "Diarhebion"), ("at Ye Hawddgar", "at yr Hawddgar"), ("ab Levan", "ab Ievan"), ("Babdd", "Bardd"),
             ("Ddewisbethaü", "Ddewisbethau"), ("Gw2íaethbwyd", "Gwnaethbwyd"), ("Ebeill", "Ereill"), ("Ctngb Orion Ereilu", "Cynghorion Ereill"),
             ("Eito", "Etto"), ("Araix", "Arall"), ("Ajball", "Arall"), ("a Ball Ünrhyw", "Arall Unrhyw"), ("Deuxaw", "Deuddaw"),
             ("A Collection Aphorisms", "A Collection of Aphorisms"), ("Cadell Deyrnliww", "Cadell Deyrnllwg"),
             ("Xlyma Ddoethineb Catwg Ddoeth o Lancmyáií;", "Llyma Ddoethineb Catwg Ddoeth o Lancarvan,"), ("ac Ev a Hlwiŵ", "ac Ev a Elwir"),
             ("A. Gwireddau", "1. Gwireddau"), ("Elwir Xldiau", "a Elwir Nidiau"), ("Goddegau Catwg a Elwir Ddoeth, Niau", "Goddegau Catwg Ddoeth, a Elwir Niau"),
             ("Digaid a Weles", "a Weles"), ("Lyvyr Triodd", "Llyvyr Triodd")]
HEAD_FIX.update({"Hygwel Da mab Cadel, Ty-": "=+Hywel Da mab Cadel, ty", "Hen Gyeysgrif": None,
                 "Diw Do Cyyaeituiau Ii)íyfkl Dda": "Diwedd Cyvreithiau Hywel Dda",
                 "Preface Translation of the Laws Op Howel Dda": "Preface: Translation of the Laws of Howel Dda",
                 "The Venédotlan Code. Preface": "The Venedotian Code. Preface",
                 "Glossary Welsh and Other Terms Which Oucub in the English Version Laws Op Howel Dda":
                     "Glossary of Welsh and Other Terms Which Occur in the English Version of the Laws of Howel Dda"})
HEAD_FIX.update({"Catwg Sant.i": "Catwg Sant", "Iolo Morganwg.]": None, "Gasgliadau": None,
                 "Ereill Ddiarhebion a Chwaneged Allan o Amryw": "Ereill Ddiarhebion a Chwaneged Allan o Amryw Gasgliadau",
                 "I 1. Tbiodd Doethineb, o Lyvyr Mfl Lelyvrau Tre Bryn": "1. Triodd Doethineb, o Lyvrau Tre Bryn",
                 "127. Unodd yn Mhejí Calíodd Catwg": None,
                 "A Elwir Triodd y Cludau, a Thriodd": "Llyma Driodd Dyfnwal Moelmud, a Elwir Triodd y Cludau",
                 "Un Gwlad ac Un Genedyl ar Gymru Ben-": "=un gwlad ac un genedyl ar Gymru ben"})
PARA_FIX = {"Division n.— PROSE.": "Division II. Prose.", "Lltwakch Hen t ddau hyn.": "Llywarch Hen y ddau hyn.", "Ctitdelw Bbydtd ai Cant.": "Cyndelw Brydydd ai Cant.",
            "Ctkdslw ax cakt.": "Cyndelw ai Cant.", "Cnrdklw Ai Cant.": "Cyndelw ai Cant.", "Ktsdelw Bbtdtt ai Caht.": "Kyndelw Brydyt ai Cant.",
            "Ktkdelw ae Ca:;t.": "Kyndelw ae Cant.", "A Gant Kyndelw t Htwel vab yeuaf.": "A Gant Kyndelw y Hywel vab Ieuaf.",
            "Fktdtt t Moch aje Cast.": "Prydyt y Moch ae Cant.", "A Gant Peydtd t Moch t Euffut ab Howel": "A Gant Prydyd y Moch y Ruffut ab Howel",
            "A Gant Pbtdyt y Moch t Llyweltn": "A Gant Prydyt y Moch y Llywelyn", "A Gakt Pbydtt y Moch t Ltweltn": "A Gant Prydyt y Moch y Lywelyn",
            "A Gait Petdtt t Moch t Ltwsltn": "A Gant Prydyt y Moch y Lywelyn", "A Gant Pktdtt t Moch t Ltwelyk vab": "A Gant Prydyt y Moch y Lywelyn vab",
            "A Gast Pbtdtt t Moch i Ltweltx Mab": "A Gant Prydyt y Moch i Lywelyn Mab", "A Gant Daftod Bextras i Leweltn fab": "A Gant Dafydd Benfras i Lewelyn fab",
            "Dafydd Bexfras ai Cant.": "Dafydd Benfras ai Cant.", "Dattdtd Bexfeas ai Cant.": "Dafydd Benfras ai Cant.",
            "Daftdd Bexfras ai Cant.": "Dafydd Benfras ai Cant.", "Dafadd Benfkas ai Cant.": "Dafydd Benfras ai Cant.",
            "Einiox Wanx ai Cant.": "Einion Wann ai Cant.", "Eisitaw>- Waxx ae Caxt.": "Einyawn Wann ae Cant.",
            "Seisstll Bktffwkch ai Cant.": "Seisyll Bryffwrch ai Cant.", "A Gajít Lltgad Gwr r Ltweltn vab": "A Gant Llygad Gwr y Lywelyn vab",
            "A Gaxt Elidib Sais’i Roubi ap Oweis.": "A Gant Elidir Sais i Rodri ap Owain.", "Lltweltn Fardd ai Cant. L. E. D.": "Llywelyn Fardd ai Cant. L. E. D.",
            "A Gant Lltweltn Vard t Ltweltn vab": "A Gant Llywelyn Vard y Lywelyn vab", "A Gaxt Bledtx Yard y Rts am Maredud": "A Gant Bledyn Vard y Rys ab Maredud",
            "Y Pbtdtt B. ab Ca>-t.> O L. D. D.": "Y Prydyt B. ae Cant. O L. D. D.", "A Gant t p. B. t Varedot vab Ywein.": "A Gant y P. B. y Varedut vab Ywein.",
            "T Pbtdtt Btchax ae Caxt. O L. D. D.": "Y Prydyt Bychan ae Cant. O L. D. D.", "Y p. B. AS Cast. O L. D. D.": "Y P. B. ae Cant. O L. D. D.",
            "A Gaxt t Prtdyt Btchan o Deheubarth t": "A Gant y Prydyt Bychan o Deheubarth y", "Gbuff ap tr Ynad Coch ae Cant.": "Gruff ap yr Ynad Coch ae Cant.",
            "A Gaxt Gwilym Ddu o Arfox i Syr Grltf-": "A Gant Gwilym Ddu o Arfon i Syr Gruff-", "Gkoffddd ap Maredudd ai Cant.": "Gruffudd ap Maredudd ai Cant.",
            "I Htwel o Laxddixga tn Ystkad Ttwi": "I Hywel o Landdingad yn Ystrad Tywi", "A Gant Goroxwy Gtrriog. i Wenhwitak": "A Gant Goronwy Gyrriog i Wenhwyfar",
            "A Gant mab Clochyddtn i Wenhwtfak ech": "A Gant Mab Clochyddyn i Wenhwyfar ech", "Gruffcdd. O L. E. D.": "Gruffudd. O L. E. D.",
            "Lltweltx Goch AP Meckig hex ai Caxt.": "Llywelyn Goch ap Meurig Hen ai Cant.", "Ctmry. O L. W. M.": "Cymry. O L. W. M.",
            "A Gant Heixix Fardd i Faelgwx Gwtxedd.": "A Gant Heinin Fardd i Faelgwn Gwynedd.", "A Gant Gwehnec VAB Clyddno. L. D. D.": "A Gant Gwehnec vab Clyddno. L. D. D.",
            "A Gant Ctndelw t Dedlu Madawc. M. Mae-": "A Gant Cyndelw y Deulu Madawc. M. Mar-", "A Gant Teulu Twein Ktvkiltawc’i": "A Gant Teulu Ywein Kyveilyawc",
            "Ctndelw a Seistll Brtfwrch, am Benceibd-": "Cyndelw a Seisyll Bryfwrch, am Bencerdd-", "A Gast Kysdklw t Ytnyced Brtf Cbogkn": "A Gant Kyndelw y Ednyved",
            "A Gaht th Awdtl HOKir th Abglwtt Bts.": "A Gant yr Awdyl Honn yr Arglwyt Rys.", "A Gant Bledtn Heuyt y Owein vab Gruffut": "A Gant Bledyn hevyt y Owein vab Gruffut",
            "Uot,— a, d, f, g; vot,": None, "geMaid.-LL E. D. Y hummed mvdyl aV": None, "hon yn LL E. D. Wr/ tr F": None,
            "Q. An addfwtn W. M. q. te un ac Addthtnnb": None}
IORW = (r"\b[lL](?=or[wu]e?r?th|euan|euaf|ago\b|euanc|eu\b|orwth)", "I")


def fix_head(t):
    t = re.sub(r"(\w)- (\w)", lambda m: m.group(1) + m.group(2).lower(), t)
    t = " ".join(HEAD_WORDS.get(w, w) for w in t.split(" "))
    t = re.sub(*IORW, t)
    for x, y in HEAD_SUBS:
        t = t.replace(x, y)
    return HEAD_FIX.get(t, t)


def build(pages):
    nums = page_numbers(pages)
    bl = blocks(pages, nums, 1, LAST_PAGE) + blocks_prose(pages, nums, PROSE_PAGES)
    PARTS_ALL = PARTS + PROSE_PARTS
    toks = []
    for kind, val, n in bl:
        for s in (val if kind in ("verse", "prose") else [val]):
            toks += [T.sure(w) for w in re.findall(r"[^\W\d_]+", strip_marks(s))]
    M = T.Mender(toks, T.lexicon())
    starts = [p[0] for p in PARTS_ALL]
    chapters = [dict(id=p[1], en=p[2], cy=p[3], **({"about": LINKS[p[1]][0], "also": LINKS[p[1]][1]} if p[1] in LINKS else {}), welsh=[])
                for p in PARTS_ALL]
    k, carry = 0, ""
    for kind, val, n in bl:
        if (kind == "head" or (kind == "prose" and starts[min(k + 1, len(starts) - 1)] >= 476)) \
                and k + 1 < len(PARTS_ALL) and n >= starts[k + 1]:   # the chronicles have few titles: from p. 476 parts begin by page
            k += 1
        ch = chapters[k]
        if kind == "head":
            t = fix_head(title_case(mend_line(strip_marks(val), M)))
            if t and t.startswith("="):   # not a heading: words of the next paragraph set in capitals
                carry = t[1:]
            elif t:
                ch["welsh"].append("## " + t)
        elif kind == "poet":
            t = mend_line(strip_marks(val), M)
            t = PARA_FIX.get(t, t)
            if t:
                ch["welsh"].append(re.sub(*IORW, " ".join(HEAD_WORDS.get(w, w) for w in t.split(" "))))
        elif kind == "prose":
            text = " ".join(strip_marks(x) for x in val)
            text = re.sub(r"(\w)- (\w)", r"\1\2", text)
            if carry:
                prev = ""
                if carry.startswith("+"):   # "=+": words that open the next paragraph only
                    carry = carry[1:]
                elif ch["welsh"] and not ch["welsh"][-1].startswith("## "):
                    prev = ch["welsh"].pop()
                text, carry = (prev + " " + carry + re.sub(r"^[A-Z]{3,}", lambda m: m.group(0).lower(), text)).strip(), ""
            if len(ENGLISH.findall(text)) >= 3:
                for a, b in EN_FIX.items():
                    text = text.replace(a, b)
            else:
                text = mend_line(text, M)
            text = PARA_FIX.get(text, text)
            if not text:
                continue
            text = re.sub(*IORW, text)
            if re.search(r"[A-Za-z]{2}", text):   # the Brut is printed in very long paragraphs: part them at an "Ac ..." sentence
                ch["welsh"] += T.split_long(text) if len(text.split()) > 260 and not ENGLISH.findall(text)[2:] else [text]
        else:
            ls = [mend_line(strip_marks(s), M) for s in val]
            ls = [s for s in ls if re.search(r"[A-Za-z]{2}", s)]
            ls = join_breaks(ls)
            ls = [re.sub(*IORW, x) for x in ls]
            if len(ls) == 1 and ls[0] in PARA_FIX:
                ls = [PARA_FIX[ls[0]]] if PARA_FIX[ls[0]] else []
            if ls:
                ch["welsh"].append("\n".join(ls))
    return chapters, bl


def main(argv):
    pages = load(argv[1])
    if "--heads" in argv:
        nums = page_numbers(pages)
        bl = blocks_prose(pages, nums, PROSE_PAGES)
        words = {}
        for kind, val, n in bl:
            words[n] = words.get(n, 0) + len(" ".join(val if kind in ("verse", "prose") else [val]).split())
            if kind == "head":
                print(n, val)
        print("words", sum(words.values()))
        return
    chapters, _ = build(pages)
    for c in chapters:
        print(c["id"], len(" ".join(c["welsh"]).split()), "words,", sum(p.startswith("## ") for p in c["welsh"]), "titles")
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main(sys.argv)
