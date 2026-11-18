"""The Red Book's shorter histories for the library (src/library_texts/red-book-histories.json).

Usage: python3 tools/library/make_redbook.py <textofbrutsfromr00rhys_hocr.html> <myvyrianarchaiol00joneuoft_hocr.html#bytes=60787892-62172327>

The Welsh of Ystorya Dared (pp. 1-39), Brut y Saesson (pp. 385-403) and "O oes Gwrtheyrn Gwrtheneu" (pp. 404-406)
comes from the Red Book of Hergest as Rhys and Evans printed it letter by letter in The Text of the Bruts (1890).
The scan reads the long s as f, the r rotunda as z or x, the stroked w as O, 6 or G, and ll as TT or IT; each word
is put back by trying those readings against the words of the library's other Red Book texts (Brut y Tywysogion,
the Mabinogion), and `MANUAL` mends the rest by hand. The red capitals that open a sentence are read as junk
("J[c", "°^x"): `INITIALS` puts them back. The Prophecy of the Eagle is the Myvyrian's copy (1870, p. 561, from a
manuscript of the Brut in London): the Red Book's own copy was never printed. None of these has an old English
translation, so the pages are Welsh only.
"""
import collections, itertools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from make_tysilio import hocr_pages  # noqa: E402

# (chapter, first leaf, last leaf, text that opens it, text that ends it)
PIECES = [("dares", 49, 87, r"^elleaf aoed", r"teruyna yft\S*ya"),
          ("saesson", 435, 453, r"kadwaladyz vendigeit", None),
          ("gwrtheyrn", 454, 456, r"^Ooes g", None)]

LETTERS = "a-zA-ZÀ-ÿ"


def lexicon():
    c = collections.Counter()
    for f in ("brut-tywysogion", "mabinogion", "meddygon-myddfai", "hanes-gruffudd-ap-cynan"):
        for ch in json.load(open(os.path.join(ROOT, "src", "library_texts", f + ".json"), encoding="utf-8"))["chapters"]:
            for p in ch.get("welsh", []):
                c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p))
    return c


def body_lines(pages, a, b, start, stop):
    out, on = [], False
    for p in pages:
        if not a <= p["leaf"] <= b:
            continue
        for i, l in enumerate(p["lines"]):
            t = l["text"].strip()
            if l["size"] >= 75 or l["size"] < 55 or (i == 0 and l["y0"] < 450):
                continue   # running heads, titles, the dates and notes in the margin
            if not on:
                if re.search(start, t):
                    on = True
                else:
                    continue
            letters = len(re.findall(f"[{LETTERS}]", t))
            if letters < 0.5 * len(t.replace(" ", "")) or letters < 3:
                continue   # a row of specks
            out.append(t)
            if stop and re.search(stop, t):
                return out
    return out


def join(lines):
    s = ""
    for t in lines:
        s = s[:-1] + t if re.search(f"[{LETTERS}]-$", s) else (s + " " + t).strip()
    return s


# the red capitals at the start of a sentence, as the scan reads them
INITIALS = [(r"(?<!\S)(?:J[\[£l!tIf\(]?c|Jtc|Jfc|JIc|Mc|3\.c|31e|J\[e|J£c|J\[c)(?!\S)", "Ac"),
            (r"(?<!\S)(?:J[J\^!l]f|\^f|J\^f)(?!\S)", "Ef"),
            (r"(?<!\S)(?:°\^[xi]|°\^x \*|\"f z|°\^x)(?!\S)", "Yr"),
            (r"(?<!\S)(?:If|\"f|\"jf|Jf)(?!\S)", "Y"),
            (r"(?<!\S)(?:J\[|Jt|3i)(?=[a-z])", "A"),
            (r"(?<!\S)J\[(?!\S)", "A"),
            (r"(?<!\S)@(?=wedy)", "G"), (r"(?<!\S)©(?=[a-z])", "O"), (r"(?<!\S)\(Uh", "Chw"), (r"(?<!\S)\)P", "P"),
            (r"(?<!\S)\^(?=edweryd)", "P"), (r"(?<!\S)\^(?=da[O6G])", "I"), (r"(?<!\S)\|£", "I"), (r"(?<!\S)%%b", "G"),
            (r"(?<!\S)1\|any\?", "Kanys"), (r"(?<!\S)1\|", "K"),
            (r"(?<!\S)(?:Il|Is|JI|Ii|J\|)(?=gwedy)", "A"), (r"(?<!\S)(?:If|Tf|Ii)(?=wnnw)", "H"), (r"(?<!\S)(?:3c|J\|c|rEc|e)(?!\S)", "Ac"),
            (r"(?<!\S)jlr(?!\S)", "Ar"), (r"(?<!\S)\[pf(?!\S)", "Ef"), (r"(?<!\S)Cfh", "Ch"), (r"(?<!\S)Ml(?=vr)", "A"),
            (r"(?<!\S)ct(?=ch)", "A"), (r"(?<!\S)J(?=[a-z])", "I"), (r"(?<!\S)f ?na(?!\S)", "Yna"), (r"(?<!\S)lanys(?!\S)", "Kanys"),
            (r"(?<!\S)3£r(?!\S)", "Yr"), (r"(?<!\S)j(?=[A-Z])", ""), (r"(?<!\S)Det(?= yr arglwyd)", "Oet"), (r"(?<!\S)Iuw(?= pasc)", "Duw"),
            (r"(?<!\S)r(?= amherawdyr)", "Yr"), (r"(?<!\S)edeir(?= blyned)", "Pedeir"), (r"(?<!\S)\(?[A-Z]\*[A-Z](?!\S)", ""),
            (r"(?<!\S)(?:jlc|JLc|JKc|36c)(?!\S)", "Ac")]
# words still wrong after the mending, put right by hand
POST = [("ncudhwmbyrlont", "nordhwmbyrlont"), (" aun ", " auu "), ("Lloegy.", "Lloegyr."), (" avn ", " avu "), ("Llctor", "Ector")]

# put right by hand, from the sense
MANUAL = {"elleas": "Pelleas", "elleaf": "Pelleas", "jafon": "iason", "jason": "iason", "lueirhyon": "weithyon", "luydyd": "trydyd",
          "iiudeng": "deudeng", "ijsudeng": "deudeng", "rneib": "meib", "cnut": "cnut", "iafon": "iason", "ooes": "o oes", "gwitheym": "gwrtheyrn", "gwigi": "gwrgi",
          "rdaw": "idaw", "efer": "essex", "swthfer": "swthsex", "ofwalt": "oswalt", "ofwi": "oswi", "jleithuet": "seithuet", "oiyn": "ofyn", "ycroen": "y croen"}

# (scan, printed): tried on every word that is not already a known word
AMB = [("f", "s"), ("ff", "ss"), ("o", "w"), ("O", "w"), ("6", "w"), ("G", "w"), ("H", "ll"), ("I", "ll"), ("Il", "ll"),
       ("b", "h"), ("h", "b"), ("c", "e"), ("e", "c"), ("n", "u"), ("u", "n"), ("rn", "m"), ("m", "rn"), ("i", "l"), ("l", "i")]


def sure(w):
    """Readings that are always right: z and x are r, TT is ll, a w-sign between letters is w."""
    w = re.sub(r"vv", "w", w)
    w = re.sub(r"TT|IT|Tl|lT|TI|ITI|ll|lI|Il(?=[a-z])", "ll", w)
    w = w.replace("z", "r").replace("x", "r").replace("Z", "R").replace(":", "r").replace("2", "r")
    w = re.sub(r"(?<=[a-z])[O6GÓ]|[O6G](?=[a-z]*[O6G])", "w", w)
    w = re.sub(r"(?<=[a-z])0|0(?=[a-z])", "o", w)
    w = re.sub(r"(?<=[a-z])1|1(?=[a-z])", "l", w)
    w = re.sub(r"(?<=[a-z])[\^\*\"'`~|]+(?=[a-z])", "", w)
    w = re.sub(r"^J(?=[a-z])", "I", w)                 # the capital I of the print
    w = re.sub(r"f(?=[cgtpkm])", "s", w)               # a long s before a stop: esgob, dysc, kastell
    w = re.sub(r"^f(?=[aeiouwy])", "s", w)             # seith, sef, saesson (the Red Book writes v for the sound of f)
    w = re.sub(r"^F(?=[aeiouwy])", "S", w)
    w = re.sub(r"ff(?=(?:ant|ei|ynt|it|ech|em|wn|ut|wyd|er|ych|wch|et)\b)", "ss", w)   # -assant, -assei: the verb endings
    return w


def score(w, lex):
    lw = w.lower()
    if lw in lex:
        return lex[lw]
    best = 0
    for i in range(1, min(4, len(lw) - 1)):   # the Red Book writes "a", "y", "o", "yr" joined to the next word
        if lw[:i] in ("a", "y", "o", "e", "yr", "ar", "ac", "ae", "oe", "yn", "or", "ny", "na") and lw[i:] in lex:
            best = max(best, lex[lw[i:]] // 4 + 1)
    return best


def mend(w, lex, cache):
    if w in cache:
        return cache[w]
    if w.lower() in MANUAL:
        r = MANUAL[w.lower()]
        cache[w] = r[:1].upper() + r[1:] if w[:1].isupper() else r
        return cache[w]
    s = sure(w)
    best, bf = s, score(s, lex)
    base = bf
    if True:
        sites = [(m.start(), m.end(), b) for a, b in AMB for m in re.finditer(re.escape(a), s)]
        for k in (1, 2, 3):
            for combo in itertools.combinations(sites, k):
                spans = sorted(combo)
                if any(spans[i][1] > spans[i + 1][0] for i in range(len(spans) - 1)):
                    continue
                v, last = "", 0
                for a, b2, rep in spans:
                    v, last = v + s[last:a] + rep, b2
                v += s[last:]
                f = score(v, lex)
                if f > bf and (f >= k if not base else f > max(bf, 2 * base + 2) * (1 + k) // 2):
                    best, bf = v, f
    if w[:1] in "O6G" and best[:1] in "wW" and w[1:2].islower():
        best = "w" + best[1:]   # a w-sign at the head of a word, not a capital
    if bf == 0 and re.search(r"(?<=[aeiouwy])ff(?=[aeiouwy])", best):
        best = re.sub(r"(?<=[aeiouwy])ff(?=[aeiouwy])", "ss", best)   # an unknown word: the long s is the likelier
    if w[:1].isupper() and best[:1].islower() and w[:1] not in "O6G":
        best = best[:1].upper() + best[1:]
    cache[w] = best
    return best


def clean(s, lex, cache):
    s = re.sub(r"\[\d{3,4}\]", " ", s)   # the Red Book's column numbers
    for a, b in INITIALS:
        s = re.sub(a, b, s)
    s = re.sub(r"[()]", "", s)              # letters the editors put back where the leaf is torn
    out = []
    for tok in re.split(r"(\s+)", s):
        m = re.fullmatch(r"([(\[]?)(.*?)([.,;:!?)\]]*)", tok)
        pre, core, post = m.groups()
        if re.search(f"[{LETTERS}]", core):
            core = re.sub(r"^[^\w(]+|[^\w)]+$", "", core)
            core = mend(core, lex, cache)
        out.append(pre + core + post)
    s = "".join(out)
    s = re.sub(r"(?<=\s)[\W\d_]+(?=\s)", " ", " " + s + " ")   # specks
    s = re.sub(r"\s+([.,;:])", r"\1", s)
    s = re.sub(r"\.(?=[A-Za-z])", ". ", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return _fix(" " + s + " ", POST).strip()


def paragraphs(s, years=False, size=150):
    sents = re.split(r"(?<=[.]) (?=[A-Z])", s)
    pars, cur = [], []
    for x in sents:
        n = sum(len(y.split()) for y in cur)
        new_year = years and re.search(r"\boet crist\b|\boed oet\b", x[:160]) and n > 25
        if cur and (new_year or (n >= size and re.match(r"(Ac|A|Ar|Yna|Gwedy|Ac yna|Odyna) ", x))):
            pars.append(" ".join(cur))
            cur = []
        cur.append(x)
    if cur:
        pars.append(" ".join(cur))
    return pars


# the Prophecy of the Eagle: the Myvyrian's note (leaf 598), its misreadings put right by hand
EAGLE_FIX = [("ybrwrw", "ybwrw"), ("aiuthyr", "aruthyr"), ("ochwjrthat", "ochwythat"), ("gwenwjmic", "gwenwynic"), ("ydechryu", "ydechryn"),
             ("Hew", "llew"), ("anesao", "anessa"), ("ailynessa", "anessa"), ("ygj^rn", "ygyrn"), ("kedemyt", "kedernyt"), ("ydeymas", "ydeyrnas"),
             ("defynyd", "defnyd"), ("v^is", "val"), ("oL ", "ol. "), ("erbyu", "erbyn"), ("gorUewiu", "gorllewin"), ("adiwTeida", "adiwreida"),
             ("jgostvrag", "ygostwng"), ("kjmgreir-", "kyngreir-"), ("elechawL", "elechawl."), ("jrwrth", "yrwrth"), ("Envhvndep", "anvhvndep"),
             ("andl.", "arall."), ("jrteytnassoed", "yrteyrnassoed"), ("ykeflfir", "ykeffir"), ("ogj'lch", "ogylch"), ("atkjrweirdeb", "atkyweirdeb"),
             ("b3rt", "byt"), ("mljmed", "mlyned"), ("Ac jma", "Ac yna"), ("ac j n ychydic", "ac yn ychydic"), ("iŷw eryr", "kyw eryr"),
             ("jmys", "ynys"), ("aralL", "arall."), ("argorUewjm", "argorllewin"), ("Uuniethir", "lluniethir"), ("Uithyr", "llithyr"),
             ("ny thai dym", "ny thal dym"), ("fiuyf", "furyf"), ("paub", "pawb"), ("araU", "arall"), ("hoU", "holl"), ("Ue ", "lle "),
             ("gar Uaw", "gar llaw"), ("allydaw", "a llydaw"), ("ochwant", "o chwant"), ("kjmgreirier", "kyngreirier"), ("yperherjn", "yperheryn"),
             (" ;", ";")]


def eagle(myv):
    pages = hocr_pages(myv)
    p = next(p for p in pages if p["leaf"] == 598)
    i = next(k for k, l in enumerate(p["lines"]) if l["text"].startswith("Megis"))
    lines = []
    for l in p["lines"][i:]:
        if l["x0"] > 110:   # the next note
            break
        lines.append(l["text"].strip())
    s = join(lines)
    for a, b in EAGLE_FIX:
        s = s.replace(a, b)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return paragraphs(s, size=120)


CHAPTERS = [  # (id, English title, Welsh title, the piece, its paragraphs from .. to, about, about label)
    ("dares-1", "The History of Dares, part 1: the Argonauts, Helen and the war begun", "Ystorya Dared, rhan 1", "dares", (0, 27)),
    ("dares-2", "The History of Dares, part 2: the long war and the fall of Troy", "Ystorya Dared, rhan 2", "dares", (27, None)),
    ("saesson", "The Chronicle of the Saxons", "Brut y Saesson", "saesson", (0, None)),
    ("gwrtheyrn", "From Gwrtheyrn Gwrtheneu to King John", "O oes Gwrtheyrn Gwrtheneu hyd y Brenin Ieuan", "gwrtheyrn", (0, None)),
    ("eryr", "The Prophecy of the Eagle", "Proffwydoliaeth yr Eryr", "eryr", (0, None))]
LINKS = {"dares-1": ("story-brutus.html", ("Brutus of Troy", "Brutus o Gaerdroea"), []),
         "dares-2": ("story-brutus.html", ("Brutus of Troy", "Brutus o Gaerdroea"), []),
         "saesson": ("book-brut-tywysogion.html", ("About Brut y Tywysogion", "Am Brut y Tywysogion"), []),
         "gwrtheyrn": ("text-vortigern.html", ("About this chronicle", "Am y cronicl hwn"), []),
         "eryr": ("book-brut-brenhinedd.html", ("About Brut y Brenhinedd", "Am Brut y Brenhinedd"), [])}
HEADS = {"dares": "## YSTORYA DARED", "saesson": "## LLYMA WEITHYON DECHREU BRUT Y SAESSON AC MAL Y GWLEDYCHASSANT",
         "gwrtheyrn": "## O OES GWRTHEYRN GWRTHENEU HYT WEITH BADWN", "eryr": "## PROFFWYDOLIAETH YR ERYR"}
GWR_FIX = [(" r ", ", "), ("kaerlleonr", "kaer lleon,"), ("venhinr", "vrenhin,"), ("vabmaredudr", "vab maredud,"), ("carnr", "carn,"),
           ("Wvarw", "O varw"), ("Chpan", "Or pan"), ("aphared.", "a pheredur"), ("kadwaladyi", "kadwaladyr"), ("Ogadwalady ", "O gadwaladyr "),
           ("goiuv", "gornu"), ("gwitheym", "gwrtheyrn"), ("wvarw", "O varw"), ("gwigi", "gwrgi"), ("rodii", "rodri"), ("earno", "carno"),
           ("fdwal", "idwal"), ("orun ruffud", "oruu ruffud"), ("yfaessonr", "y saesson,"), ("Orodri", "O rodri"), ("Ogamlan", "O gamlan"), ("Oweith", "O weith")]


def main(bruts, myv):
    lex = lexicon()
    cache = {}
    pages = hocr_pages(bruts)
    texts = {}
    for cid, a, b, start, stop in PIECES:
        raw = join(body_lines(pages, a, b, start, stop))
        texts[cid] = paragraphs(clean(raw, lex, cache), years=cid != "dares")
    texts["gwrtheyrn"] = [_fix(p, GWR_FIX) for p in texts["gwrtheyrn"]]
    texts["eryr"] = eagle(myv)
    chapters = []
    for cid, en, cy, piece, (a, b) in CHAPTERS:
        pars = texts[piece][a:b]
        if a == 0:
            pars = [HEADS[piece]] + pars
        about, lab, also = LINKS[cid]
        src = ("the Myvyrian Archaiology of 1870, printed from a manuscript of the Brut in London" if piece == "eryr"
               else "the Red Book of Hergest, as Rhys and Evans printed it in 1890")
        srccy = ("y Myvyrian Archaiology o 1870, a argraffwyd o lawysgrif o’r Brut yn Llundain" if piece == "eryr"
                 else "Llyfr Coch Hergest, fel yr argraffodd Rhys ac Evans ef yn 1890")
        chapters.append(dict(id=cid, en=en, cy=cy, welsh=pars, sumEn=f"{en} ({cy}): the whole of it, in the Welsh of {src}.",
                             sumCy=f"{cy}: y cyfan, yng Nghymraeg {srccy}.", about=about, aboutLab=list(lab), also=also))
    json.dump({"chapters": chapters}, open(os.path.join(ROOT, "src", "library_texts", "red-book-histories.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]))


def _fix(s, pairs):
    for a, b in pairs:
        s = s.replace(a, b)
    return s


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
