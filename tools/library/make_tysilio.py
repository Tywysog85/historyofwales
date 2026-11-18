"""Make src/library_texts/brut-tysilio.json: Brut y Brenhinedd in the copy called the Brut of Tysilio, the Welsh of the
Myvyrian Archaiology (second edition, Denbigh: Thomas Gee, 1870) beside Peter Roberts's English, The Chronicle of the
Kings of Britain (London, 1811).

Usage: python3 tools/library/make_tysilio.py <myvyrian hocr.html> <roberts hocr.html>
(both fetched by the research Action from archive.org: myvyrianarchaiol00joneuoft_hocr.html#bytes=41778728-50335168,
leaves 448-515 only, and chronicleofkings00geof_hocr.html).

The Welsh: leaves 471-512 of the Myvyrian scan, two columns a page, ending with the colophon of Walter, Archdeacon of
Oxford. The scan reads the old printed w (a w with a stroke) as 6 or ó, and often reads h as b, ll as U or Il, and the
footnote numbers as ^ * ' ®. clean_welsh() puts these right: the w's always, the rest only where the changed word is one
the book (or another book of the library) uses far more often than the scan's word.
The English: leaves 85-274 of Roberts. In Book I each page prints the Brut of Tysilio at the top and, under a gap, the
copy of the Book of Basingwerk in a closer-set type (61 units between lines against 67), and under both the notes in
smaller type or two columns. Only the Brut of Tysilio is kept. Roberts's four books are the chapters, the long fourth
book cut in three at the same places in both languages (CUTS)."""
import collections, glob, html, itertools, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

CHAPTERS = [
    ("1", "Book I: Brutus and the coming of the Britons to the Island", "Llyfr I: Brutus a dyfodiad y Brythoniaid i’r Ynys"),
    ("2", "Book II: the kings of Britain, from Locrinus to Lludd", "Llyfr II: brenhinoedd Prydain, o Locrinus hyd Ludd"),
    ("3", "Book III: Caswallon, the Romans, Macsen and Constantine", "Llyfr III: Caswallon, y Rhufeiniaid, Macsen a Chystennin"),
    ("4", "Book IV, part 1: Vortigern, Merlin, Emrys and Uther", "Llyfr IV, rhan 1: Gwrtheyrn, Myrddin, Emrys ac Uthr"),
    ("5", "Book IV, part 2: Arthur", "Llyfr IV, rhan 2: Arthur"),
    ("6", "Book IV, part 3: from Arthur to Cadwaladr", "Llyfr IV, rhan 3: o Arthur hyd Gadwaladr"),
]
# where chapters 2-6 begin: (Welsh words, English words), each found once in its text
CUTS = [
    ("Ac yna hwynt a ranassant yr ynys", "## Book the Second"),
    ("Ac wedy yrdaw Casswallawn yn vrenin", "## Book the Third"),
    ("Ac yna wedy marw Custennin y by anundeb", "## Book the Fourth"),
    ("Ac yna anvon awnaeth y saeson hyt yn sermania", "The Saxons now sent to Germany for auxiliaries"),
    ("Ac wedy coroni Gystennin yn vrenin", None),   # English: the paragraph after "Here ends the history of Arthur"
]
LINKS = {"1": ("story-brutus.html", ("About Brutus of Troy", "Am Brutus o Gaerdroea"), []),
         "2": ("person-lludd.html", ("About Lludd", "Am Ludd"), ["person-beli-mawr.html"]),
         "3": ("person-caswallon.html", ("About Caswallon", "Am Gaswallon"), ["person-cynfelyn.html", "person-macsen-wledig.html", "person-elen-luyddog.html"]),
         "4": ("person-myrddin.html", ("About Myrddin", "Am Fyrddin"), ["person-emrys-wledig.html", "person-uthr-bendragon.html", "person-gwrthefyr.html"]),
         "5": ("person-arthur.html", ("About Arthur", "Am Arthur"), ["story-arthur.html"]),
         "6": ("person-cadwaladr.html", ("About Cadwaladr", "Am Gadwaladr"), ["person-cadwallon.html"])}
WELSH_LEAVES = (471, 512)
ENGLISH_LEAVES = (85, 274)


def hocr_pages(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    out = []
    for pm in re.finditer(r'<div class="ocr_page" id="page_(\d+)" title="bbox 0 0 (\d+) (\d+)(.*?)(?=<div class="ocr_page"|\Z)', t, re.S):
        leaf, W, H, body = int(pm.group(1)), int(pm.group(2)), int(pm.group(3)), pm.group(4)
        lines = []
        for lm in re.finditer(r'<span class="ocr_line"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+); x_size ([\d.]+)[^"]*"[^>]*>(.*?)</span>\s*(?=<span class="ocr_line"|</p>)', body, re.S):
            x0, y0, x1, y1, xs = (float(v) for v in lm.groups()[:5])
            words = [html.unescape(w).strip() for w in re.findall(r'<span class="ocrx_word"[^>]*>(.*?)</span>', lm.group(6), re.S)]
            lines.append(dict(x0=x0, y0=y0, x1=x1, y1=y1, size=xs, text=" ".join(w for w in words if w)))
        out.append(dict(leaf=leaf, W=W, H=H, lines=lines))
    return out


# ---------------------------------------------------------------- the Welsh

def welsh_lines(pages):
    out = []
    for p in pages:
        if not WELSH_LEAVES[0] <= p["leaf"] <= WELSH_LEAVES[1]:
            continue
        W = p["W"]
        L = [l for l in p["lines"] if l["size"] < 70 and l["y0"] > 240 and not re.search(r"B\S{1,2}T\s+T\S{1,3}L\S{0,2}O|^\d{3}$", l["text"].strip())]
        L = [l for l in L if not re.fullmatch(r"[\W\diIlk]{0,2}", l["text"].strip())]
        for col in (sorted([l for l in L if l["x0"] < W * 0.45], key=lambda l: l["y0"]), sorted([l for l in L if l["x0"] >= W * 0.45], key=lambda l: l["y0"])):
            for k, l in enumerate(col):   # the pages are a little skewed: a line is indented against its neighbours
                here = statistics.median([m["x0"] for m in col[max(0, k - 4):k + 5]])
                out.append((l["text"].strip(), l["x0"] - here > 30))
    return out


def welsh_paragraphs(lines):
    lines = [x for x in lines if not re.match(r"D\.\s?S\.", x[0]) and not re.fullmatch(r"B\S+ G\. ab A\S+\.?", x[0])]   # the note and running head of the next Brut
    pars, cur = [], ""
    for text, ind in lines:
        if ind and cur:
            pars.append(cur)
            cur = ""
        cur = cur[:-1] + text if cur.endswith("-") else (cur + " " + text).strip()
        if re.search(r"o ladin yng\S*\.?$", text):   # the colophon: the Brut ends here
            break
    return pars + ([cur] if cur else [])


W_SIGNS = "6óöòôŵẃèẅÖ"
SURE = [(r"[àáâä]", "a"), (r"é", "e"), (r"ý", "y"), (r"ú", "u"), (r"[ìî]", "i"), (r"Ì", "l"),
        (r"[\\}][T']", "y"), (r"\\i", "u"), (r"\\v", "w"), (r"\\V", "W"), (r"3r|3", "y"), (r"(?<=[a-z])8", "s"), (r"[}]", "y"),
        (r"(?<=[A-Za-z])11|^11(?=[a-z])", "ll"), (r"(?<=[A-Za-z])1|^1(?=[a-z])", "l"), (r"(?<=[A-Za-z])0|^0(?=[a-z])", "o"),
        (r"^\](?=[a-z])", "ll"), (r"(?<=[a-z])\((?=[a-z])", ""), (r"(?<=[a-z])<(?=[a-z])", "w"), (r"i-$", "r"), (r"ü", "il"),
        (r"^íF|^íf", "ff"), (r"íF|íf|fí", "ff"), (r"cb", "ch"), (r"tb", "th"), (r"ngb", "ngh"), (r"pb", "ph")]
# the scan's usual misreadings, tried on the lower-cased word: (scan, printed, cost); cost 2 only for unknown words
AMB = [("b", ["h"], 1), ("li", ["h", "ll"], 1), ("ii", ["ll", "h", "u", "n"], 1), ("il", ["ll"], 1), ("u", ["ll"], 1),
       ("è", ["w", "e"], 1), ("í", ["f", "ff"], 1), ("ü", ["il", "ill", "ll", "w"], 1), ("1", ["l"], 1), ("11", ["ll"], 1),
       ("0", ["o"], 1), ("&", ["w", "s"], 1), ("«", ["a"], 1), ("»", ["a", ""], 1), ("bi", ["br"], 1),
       ("rn", ["m"], 2), ("m", ["rn"], 2), ("u", ["n"], 2), ("n", ["u"], 2), ("c", ["e"], 2), ("e", ["c"], 2),
       ("i", ["l"], 2), ("l", ["i"], 2), ("y", ["v"], 2), ("v", ["y"], 2)]
# put right by hand, from the sense
MANUAL = {"eyfain": "ryfain", "biydain": "brydain", "gorineys": "corineys", "iiwuw": "hwnw", "uyfr": "llyfr", "lie": "lle",
          "latiniis": "latinus", "aidiap": "eidial", "cemiw": "cerniw", "viyttys": "vryttys", "yays": "ynys",
          "raarwcustennin": "marw Custennin", "elwkl": "elwid", "oil": "oll", "jtnlaen": "ymlaen", "ynilad": "ymlad",
          "omc": "oruc", "caeruion": "caerllion", "affan": "a phan", "eneaa": "eneas", "inewn": "mewn", "atenin": "vrenin", "gwrtheym": "gwrtheyrn", "wrtheym": "wrtheyrn", "medrtt": "medrot", "i-an": "ran", "oi-uc": "oruc", "ornc": "oruc"}
MARKS = r"[\^\*®°\"'’‘`•■©%£]"


def lexicon():
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if f.endswith("brut-tysilio.json"):
            continue
        for ch in json.load(open(f, encoding="utf-8"))["chapters"]:
            if ch.get("lang") != "la":
                for p in ch.get("welsh", []):
                    c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p))
    return c


def sure(w):
    for ch in W_SIGNS:
        w = w.replace(ch, "w")
    for a, b in SURE:
        w = re.sub(a, b, w)
    return w


def variants(w, limit=600):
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
        return self.own.get(w, 0) + 2 * min(self.ext.get(w, 0), 50)

    def fix(self, w):
        if w not in self.cache:
            self.cache[w] = self._fix(w)
        return self.cache[w]

    def _fix(self, w):
        lw = w.lower()
        if lw in MANUAL:
            best = MANUAL[lw]
        elif len(lw) <= 2 and "b" in lw:   # by (bu), bo: real words
            return w
        else:
            base = self.f(lw)
            best, bf = lw, base
            for v, cost in variants(lw).items():
                if v == lw or (base >= 2 and cost > 1):
                    continue
                fv = self.f(v)
                if base >= 2:
                    need = max((5 if "b" in lw and "h" in v else 2) * base, base + 4)
                else:
                    need = max(5 * base, {1: 2, 2: 3, 3: 10}[cost])
                if fv >= need and fv > bf:
                    best, bf = v, fv
            best = MANUAL.get(best, best)
        if best == lw:
            return w
        return best[:1].upper() + best[1:] if w[:1].isupper() else best


def clean_welsh(text, mender):
    text = re.sub(MARKS + r"+\d{0,3}" + MARKS + "*", " ", text)
    text = re.sub(r"\s+([.,;:])", r"\1", text)
    out = []
    for tok in re.split(r"(\s+)", text):
        pre, core, post = re.fullmatch(r"([(\[]?)(.*?)([.,;:!?)\]]*)", tok).groups()
        if core and re.search(r"[A-Za-z]", core):
            new = mender.fix(sure(core))
            if core[:1] in "IU" and new[:1].isupper() and new[:1] not in "IU" and out and not re.search(r"[.!?]\s*$", "".join(out[-2:])):
                new = new.lower()   # a capital I or U the scan made of an l or h
            core = new
        out.append(pre + core + post)
    s = re.sub(r"(?<=[a-z] )H(e|ad|as|aw|ys|yd)\b", r"ll\1", "".join(out))   # "y He" is "y lle", "a Had" is "a llad"
    s = re.sub(r"(?<=\s)[\W\d_]+(?=\s)", " ", " " + s + " ")   # specks: a lone mark or figure
    s = re.sub(r"(?<=[.,;:])-+|(?<=[a-z])-(?=\s)", "", s)
    s = re.sub(r"(?<=\w)í(?=a)", "i", s).replace("í", "f")
    s = re.sub(r"\.(?=[A-Za-z])", ". ", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def split_long(p, size=170):
    """The Myvyrian prints the Brut in very long paragraphs: cut at a sentence that opens "Ac ..." near every 170 words."""
    sents = re.split(r"(?<=[.]) (?=(?:Ac|A|Ar|Sev|Ag|Yna|Ac yna|Ac wedy|Ac velly) )", p)
    out, cur = [], []
    for s in sents:
        cur.append(s)
        if sum(len(x.split()) for x in cur) >= size:
            out.append(" ".join(cur))
            cur = []
    if cur:
        if out and sum(len(x.split()) for x in cur) < 60:
            out[-1] += " " + " ".join(cur)
        else:
            out.append(" ".join(cur))
    return out


# ---------------------------------------------------------------- the English

def runs(p):
    L = [l for l in p["lines"] if not (l["y0"] < 340 and re.search(r"CHRON|KINGS|BRIT|^\W*\d+\W*$", l["text"]))]
    L = sorted([l for l in L if not re.fullmatch(r"[\W\d]{0,3}[A-Za-z]?[\W\d]{0,3}", l["text"].strip())], key=lambda l: l["y0"])
    out, cur = [], []
    for l in L:
        if cur and l["y0"] - cur[-1]["y0"] > 100:
            out.append(cur)
            cur = []
        cur.append(l)
    out += [cur] if cur else []
    res = []
    for r in out:
        pitch = statistics.median([b["y0"] - a["y0"] for a, b in zip(r, r[1:])]) if len(r) > 1 else 0
        half = sum(1 for l in r if l["x1"] - l["x0"] < 0.5 * p["W"]) / len(r)
        res.append(dict(lines=r, pitch=pitch, half=half))
    return res


def english_lines(pages):
    out = []
    for p in pages:
        if not ENGLISH_LEAVES[0] <= p["leaf"] <= ENGLISH_LEAVES[1]:
            continue
        for r in runs(p):
            L, t0 = r["lines"], r["lines"][0]["text"]
            if re.search(r"BOOK\s+THE|Book\s+the\s+First", t0):
                out.append(("## " + t0, "head"))
            elif 74 <= r["pitch"] <= 90 and len(L) <= 3:     # the line under a book's title
                out.append((" ".join(l["text"] for l in L), "sub"))
            elif 63.5 <= r["pitch"] <= 72 and r["half"] < 0.5 and not re.search(r"Basingwe", " ".join(l["text"] for l in L[:3])):
                left = statistics.median([l["x0"] for l in L])
                out += [(l["text"].strip(), "ind" if l["x0"] - left > 50 else "") for l in L]
    return out


def english_paragraphs(lines):
    pars, cur = [], ""
    for text, kind in lines:
        if kind in ("head", "sub"):
            if cur:
                pars.append(cur)
                cur = ""
            if kind == "sub" and pars and pars[-1].startswith("## "):
                pars[-1] = pars[-1].rstrip(". ") + ": " + text.rstrip(",. ")
            else:
                pars.append(text)
            continue
        if kind == "ind" and len(cur) > 3:
            pars.append(cur)
            cur = ""
        cur = cur[:-1] + text if re.search(r"[a-z]-$", cur) else (cur + " " + text).strip()
        if len(cur) <= 3:   # the drop capital of a book's first word, set apart from the rest
            continue
        if "Latin into Welsh" in text:
            break
    return pars + ([cur] if cur else [])


EN_FIX = [("## Book the First. History of Brutus.", "## Book the First: History of Brutus"),
          ("## BOOK THE SECOND: ", "## Book the Second: "), ("## BOOK THE THIRD: ", "## Book the Third: "), ("## BOOK THE FOURTH: ", "## Book the Fourth: "),
          ("El rNEAS 1 Whiteshield", "ÆNEAS Whiteshield"), ("Wi HEN Brutus", "WHEN Brutus"), ("ASWALLON, having", "CASWALLON, having"),
          ("JL HE death", "THE death"), ("Cadwailader", "Cadwallader"), ("tanquil", "tranquil"), ("Forth Lludd", "Porth Lludd"),
          ("G)nstantine", "Constantine"), ("Constantino ", "Constantine "), ("Iiimself", "himself"), ("GoITar", "Goffar"), ("GoiFar", "Goffar"),
          ("GofTar", "Goffar"), ("Gqffhr", "Goffar"), ("Enirys", "Emrys"), ("MymbeH", "Mymbert"), (" hiin", " him"), (" Ihe ", " the "),
          (" Uie ", " the "), (" aud ", " and "), ("capti\\ ity", "captivity"), ("kingof", "king of"), ("Turnu?", "Turnus"),
          ("Rutuliaus", "Rutulians"), ("ghips", "ships"), ("coiitest", "contest"), ("eneny", "enemy"), ("islaad", "island"),
          ("amongsf", "amongst"), ("infornied", "informed"), ("pennanent", "permanent"), ("oastle", "castle"), ("Scverus", "Severus"),
          (" 5 a About", " About")]


# words the scan garbled past mending by rule, put right by hand from the sense
EN_WORDS = {"wiire": "where", "jn": "in", "rdies": "dies", "rethed": "retired", "chapiet": "chaplet", "innage": "image",
            "nornight": "nor night", "bf": "of", "owl{": "own", "nding": "unding", "ainong-t": "amongst", "theniselves": "themselves",
            "4ts": "its", "fromhim": "from him", "breajk": "break", "the?ea": "these", "nQ\\f": "now", "on5": "ons", "tluck": "thick",
            "giring": "giving", "vay": "way", "off\"ected": "affected", "th€": "the", "dygn": "dyn", "})erceiving": "perceiving",
            "re.-:lored": "restored", "yfnwal": "Dyfnwal", "lor": "for", "mea>;ures": "measures", "towai'ds": "towards", "5n": "in",
            "messengefs": "messengers", "v.-as": "was", "unthonght": "unthought", "Iju(Ps": "Lludd's", "h'fe": "life", "comnioa": "common",
            "who5;e": "whose", "hii5": "his", "by?ports": "by sports", "Cse&ar": "Cæsar", "irtere": "were", "Avarw}": "Avarwy", "oif": "off",
            "i-emained": "remained", "filteen": "fifteen", "iiomansj": "Romans", "hirti": "him", "As!-oon": "As soon", "ttie": "the",
            "agiiinst": "against", "pa,y": "pay", "betv.'een": "between", "Ca?sar": "Cæsar", "cojne": "come", "priacipal": "principal",
            "citie": "cities", "large.army": "large army", "dnd": "and", "wl;o": "who", "on\\-e": "one", "lo-e": "lose", "adver-e": "adverse",
            "frojii": "from", "I\\or\\vcgian": "Norwegian", "Britons.that": "Britons that", "vrho": "who", "r-etired": "retired",
            "hini": "him", "nu'ght": "might", "Loves/d": "Lovesyd", "surveyej!-": "surveyed", "myrddddyn": "Myrddin", "Uther,the": "Uther, the",
            "cro vned": "crowned", "oxt": "on", "pronnised": "promised", "ifitercepted": "intercepted", "ofi": "off", "ta": "to",
            "message.Beli": "message. Beli", "Iceland": "Iceland", "abo- nding": "abounding", "prophe cied": "prophecied", "wa": "was",
            "eaaie": "came", "arclibi hop": "archbishop", "pian": "plan", "roniaiu": "remain", "fretjuently": "frequently", "atIio": "who",
            "tiiem": "them", "xind": "and", "coaiirmed": "confirmed", "giadly": "gladly", "tiiat": "that", "sufiicient": "sufficient",
            "ffovern": "govern", "sivord": "sword", "kaight": "knight", "lavorite": "favorite", "disgracefid": "disgraceful", "ibot": "foot",
            "anotiier": "another", "blesdug": "blessing", "sufler": "suffer", "raade": "made", "matclicd": "matched", "beliy": "belly",
            "iiim": "him", "witk": "with", "tbeu": "then", "jof": "of", "lawce": "lance", "interprtetation": "interpretation", "massire": "massive",
            "oji": "on", "treops": "troops", "fyst": "first", "inj": "in", "blowsr": "blows", "detnand": "demand", "chiels": "chiefs",
            "ihe": "the", "havirg": "having", "llarch": "Llarch", "nmnber": "number", "lown": "own", "acknoxsctedged": "acknowledged",
            "vear": "year", "vou": "you", "ntver": "never", "agabond": "vagabond", "hostagei": "hostages", "sn": "so", "smn": "son",
            "feister": "sister", "sentfrom": "sent from", "chacc": "chace", "anions": "unions", "sou": "son", "ihre": "the",
            "Conetantine": "Constantine", "Tranior,": "Tremorin,", "(Jnibrosius)": "(Ambrosius)", "jMerddyn": "Merddyn", "aud": "and"}


def english_vocab():
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if not f.endswith("brut-tysilio.json"):
            for ch in json.load(open(f, encoding="utf-8"))["chapters"]:
                for p in ch.get("english", []):
                    c.update(w.lower() for w in re.findall(r"[A-Za-z]+", p))
    return c


EN_PAIRS = [("Av", "w"), ("AV", "W"), ("li", "h"), ("lI", "h"), ("Ii", "h"), ("ii", "h"), ("ii", "u"), ("ii", "n"), ("tl", "th"),
            ("iU", "ill"), ("rn", "m"), ("ri", "n"), ("cl", "d"), ("c", "e"), ("e", "c"), ("l)", "b"), ("j)", "p"), ("5", "s"),
            ("?", "s"), (">", "s"), ("=", "s"), ("f", "s"), ("vv", "w"), ("aa", "ea"), ("n", "u"), ("u", "n"), ("i", "l"),
            ("l", "i"), ("t", "f"), ("a", "o"), ("o", "a"), ("€", "e"), (";", "h"), ("]i", "h"), ("[)", "ph"), ("!=", "s"),
            ("3", "y"), ("7", "v"), ("4", "a"), ("I\\", "N"), ("\\v", "w"), ("tf", "n"), ("j", "i"), ("x", "o"), ("y", "v")]


def en_variants(w):
    out = set()
    for a, b in EN_PAIRS:
        for m in re.finditer(re.escape(a), w):
            out.add(w[:m.start()] + b + w[m.end():])
        if w.count(a) > 1:
            out.add(w.replace(a, b))
    for v in list(out):   # two different slips in one word
        for a, b in EN_PAIRS[:24]:
            for m in re.finditer(re.escape(a), v):
                out.add(v[:m.start()] + b + v[m.end():])
    return out


def clean_english(s, vocab, own):
    s = re.sub(r"(?:\^|/E|/E|iE|jE|\.Zlli|\.ZE)(?=n[ec]as)", "Æ", s).replace("Æncas", "Æneas")
    s = re.sub(r"^['\s]+(?=[A-Z])", "", s)
    for a, b in EN_FIX:
        s = s.replace(a, b)
    s = re.sub(r"[\^\*•■»«†‡§¥~]+", " ", s)
    s = re.sub(r"(?<=\s)'(?=\s)", " ", s)        # a note mark read as a lone quote
    s = re.sub(r"\s+([,;:.!?)])", r"\1", s)
    s = s.replace(",,", ",")

    def word(m):
        w = m.group(0)
        lw = w.lower()
        if vocab[lw] >= 2 or own[lw] >= 8 or len(w) < 3 or not re.search(r"[a-z]", w):
            return w
        f = lambda x: vocab[x.lower()] + own[x.lower()]
        best, bf = w, f(w)
        for v in en_variants(w):
            if f(v) >= max(4, 4 * bf + 1) and f(v) > bf:
                best, bf = v, f(v)
        return best
    s = re.sub(r"(?<![\w>?=])[A-Za-z][\w>?=()!;\[\]€]*[A-Za-z]|[A-Za-z]{3,}", word, s)
    s = " ".join(EN_WORDS.get(t, EN_WORDS.get(t.rstrip(".,;:"), t.rstrip(".,;:")) + t[len(t.rstrip(".,;:")):] if t.rstrip(".,;:") in EN_WORDS else t) for t in s.split(" "))
    for a, b in EN_WORDS.items():
        if " " in a:
            s = s.replace(a, b)
    return re.sub(r"\s{2,}", " ", s).strip()


def cut(pars, anchors):
    """Cut a list of paragraphs before each anchor (a paragraph is split if the anchor is inside it)."""
    chapters, cur = [], []
    todo = list(anchors)
    for p in pars:
        while todo and todo[0] and todo[0] in p:
            i = p.index(todo[0])
            if p[:i].strip():
                cur.append(p[:i].strip())
            chapters.append(cur)
            cur, p = [], p[i:]
            todo.pop(0)
        cur.append(p)
        if todo and todo[0] is None and p.endswith("Here ends the history of Arthur and Medrod."):
            chapters.append(cur)
            cur = []
            todo.pop(0)
    chapters.append(cur)
    assert not todo and len(chapters) == len(anchors) + 1, f"tysilio: anchors not found: {todo}"
    return chapters


def main(myv, rob):
    ext = lexicon()
    wp = welsh_paragraphs(welsh_lines(hocr_pages(myv)))
    tokens = [sure(t) for p in wp for t in re.findall(r"[^\s.,;:!?()\[\]^*®°\"'’‘`]+", p)]
    mender = Mender(tokens, ext)
    wp = [q for p in wp for q in split_long(clean_welsh(p, mender))]
    vocab = english_vocab()
    raw = english_paragraphs(english_lines(hocr_pages(rob)))
    own = collections.Counter(w.lower() for p in raw for w in re.findall(r"[A-Za-z]+", p))   # the book's own words count too
    ep = [clean_english(p, vocab, own) for p in raw]
    ep = [p for p in ep if p]
    W = cut(wp, [a for a, _ in CUTS])
    E = cut(ep, [b for _, b in CUTS])
    chapters = []
    for (cid, en, cy), w, e in zip(CHAPTERS, W, E):
        about, lab, also = LINKS[cid]
        chapters.append(dict(id=cid, en=en, cy=cy, welsh=split_long_all(w), english=e,
                             sumEn=f"{en}: the whole of it, the Welsh of the Myvyrian Archaiology beside Peter Roberts’s English of 1811.",
                             sumCy=f"{cy}: y cyfan, Cymraeg y Myvyrian Archaiology wrth ochr Saesneg Peter Roberts o 1811.",
                             about=about, aboutLab=list(lab), also=also))
    out = os.path.join(ROOT, "src", "library_texts", "brut-tysilio.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


def split_long_all(pars):
    return [q for p in pars for q in (split_long(p) if len(p.split()) > 260 else [p])]


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
