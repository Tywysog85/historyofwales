"""Peter Roberts, Sketch of the Early History of the Cymry, or Ancient Britons (London: E. Williams, 1803), for the
library (englishOnly):

    python3 tools/library/make_roberts.py <dir for the page OCR>      (the pages are fetched there the first time)
    python3 tools/library/make_roberts.py <dir> --cands               (also print sentences to read for CUTS)

The archive.org copy (10281542bsb) is the Bavarian State Library's scan; its own OCR (api.digitale-sammlungen.de/ocr,
one hOCR page per leaf) reads far better than archive.org's, so that is what is used. Each line's height stands in for
its type size, and the pages then go through make_english2 like the other English books: running head and page
figure dropped, footnotes (smaller type at the foot) dropped, paragraphs joined across pages, scan slips mended.
The errata printed at the end of the book are put in (ERRATA). Roberts calls the Welsh "the Celtic, or rather
Cimbric nations": the Cymry, not Celts, so the book passes the library rule (library-no-celts).
"""
import json, os, re, sys, urllib.request, html
if os.environ.get('PYTHONHASHSEED') != '0':
    os.environ['PYTHONHASHSEED'] = '0'
    os.execv(sys.executable, [sys.executable] + sys.argv)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_english2 as E2   # noqa: E402
import make_enwogion as EN   # noqa: E402

NAME = "sketch-of-the-cymry"
LEAVES = 176
URL = "https://api.digitale-sammlungen.de/ocr/bsb10281542/{}"


def fetch(d):
    os.makedirs(d, exist_ok=True)
    for i in range(1, LEAVES + 1):
        p = os.path.join(d, f"p{i}.html")
        if not os.path.exists(p) or not os.path.getsize(p):
            req = urllib.request.Request(URL.format(i), headers={"User-Agent": "historyofwales-library"})
            open(p, "wb").write(urllib.request.urlopen(req, timeout=60).read())


def pages_of(d):
    """[leaf] -> [paragraph] -> [(text, size, x0, y0, x1, y1)], as make_english2.parse_hocr; leaf 0 is empty."""
    pages = [[]]
    for i in range(1, LEAVES + 1):
        s = open(os.path.join(d, f"p{i}.html"), encoding="utf-8", errors="ignore").read()
        paras = []
        for par in re.split(r'class="ocr_par"', s)[1:]:
            lines = []
            for ln in re.split(r'class="ocr_line"', par)[1:]:
                m = re.match(r'\s*title="bbox (\d+) (\d+) (\d+) (\d+)', ln)
                ws = [html.unescape(re.sub(r"<[^>]+>", "", w)).strip() for w in re.findall(r'class="ocrx_word"[^>]*>(.*?)</span>', ln, re.S)]
                ws = [w for w in ws if w]
                if m and ws:
                    x0, y0, x1, y1 = map(int, m.groups())
                    lines.append((tidy(" ".join(ws)), y1 - y0, x0, y0, x1, y1))
            if lines:
                paras.append(lines)
        # one paragraph per line, in reading order: page_blocks then finds the paragraphs by indent
        flat = sorted((l for pa in paras for l in pa), key=lambda l: (l[3], l[2]))
        pages.append([[l] for l in flat])
    return pages


def tidy(t):
    """The BSB OCR sets a space before every stop: 'Britain , the' -> 'Britain, the'."""
    t = re.sub(r"\s+([,.;:!?)\]])", r"\1", t)
    t = re.sub(r"([(\[])\s+", r"\1", t)
    t = re.sub(r"\.\s\.(?=\s|$)", ".", t)
    t = re.sub(r"\s-\s(?=[a-z])", "-", t)          # Mesha - potamos
    return t.strip()


def body_lines(pages):
    """Each leaf as [(text, new_paragraph)]: the running head, page figure, signature, catchword, titles in capitals
    and the footnotes (below a wide gap, set closer, or opening with a mark) are dropped."""
    import statistics
    out = {}
    for leaf in range(1, LEAVES + 1):
        ls = [pa[0] for pa in pages[leaf]]
        ls = [l for l in ls if len(re.sub(r"[^A-Za-z]", "", l[0])) >= 2 or re.search(r"\d{2}", l[0])]
        ls = [l for l in ls if not (l[3] < 370 and (re.match(RH, l[0]) or re.fullmatch(r"[\W\divxlc]{1,6}", l[0])))]
        ls = [l for l in ls if not re.fullmatch(r"[A-Z]{1,2}\s?\d?\.?|\W*[a-z]\W*", l[0])]
        ls = [l for l in ls if not (re.fullmatch(r"[A-Z\s.,;:'’&-]{3,60}", l[0]) and len(l[0].split()) <= 7)]
        if not ls:
            continue
        xs = sorted(l[2] for l in ls)
        left = xs[len(xs) // 2]
        rights = sorted(l[4] for l in ls)
        right = rights[int(len(rights) * 0.8)]
        if len(ls) > 3 and len(ls[-1][0].split()) == 1 and ls[-1][2] > left + 0.45 * (right - left):
            ls.pop()                                           # the catchword
        ys = [l[3] for l in ls]
        gaps = [b - a for a, b in zip(ys, ys[1:])]
        up = [b - a for a, b in zip(ys, ys[1:]) if a < 1100]
        step = statistics.median(up or gaps) if gaps else 75
        for k in range(1, len(ls)):
            g = ls[k][3] - ls[k - 1][3]
            below = gaps[k:]
            tight = below and statistics.median(below) < 0.94 * step
            mark = re.match(r"^[*†‡§+|]", ls[k][0])
            if ls[k][3] > 900 and (g > 1.45 * step and (tight or mark or not below) or mark and g > 1.2 * step):
                ls = ls[:k]
                break
        while len(ls) > 3 and len(ls[-1][0].split()) <= 2 and ls[-1][2] > left + 0.45 * (right - left) \
                and not re.search(r"[.?!:;]$", ls[-1][0]):
            ls.pop()                                           # the catchword above the footnotes
        rows = []
        for k, l in enumerate(ls):
            rows.append((l[0], l[2] - left, right - l[4], k == 0 and leaf in STARTS))
        out[leaf] = rows
    return out


QMARK = re.compile(r"^(“|66|‘‘|''|¢¢|6 6|\"|“\s?“)\s*")


def paragraphs(rows, lo, hi):
    """Paragraphs by indent; a line opening with the printer's running quote mark goes on with the quotation; short
    lines set in from both sides are verse and keep their line breaks."""
    ps, verse = [], []
    for leaf in range(lo, hi):
        for t, ind, rind, start in rows.get(leaf, []):
            q = QMARK.match(t)
            if q:
                t = "“" + t[q.end():]
            open_q = ps and ps[-1].count("“") > ps[-1].count("”")
            if q and open_q and ps:
                t = t[1:].lstrip()                              # the running quote mark of a quotation
            is_verse = ind > 70 and rind > 120 and len(t.split()) >= 2
            if is_verse and not (q and open_q):
                verse.append(t)
                continue
            if verse:
                ps.append("\n".join(verse))
                verse = []
                ps.append(t)
                continue
            new = start or not ps or ind > 28 and not (q and open_q) and re.search(r"[.?!:;”\"]\W?$", ps[-1]) \
                or ind > 28 and not q and re.match(r"[A-Z]", t) and re.search(r"[.?!]\W?$", ps[-1])
            if new or "\n" in ps[-1]:
                ps.append(t)
            elif ps[-1].endswith("-") and t[:1].islower():
                ps[-1] = ps[-1][:-1] + t
            else:
                ps[-1] += JOIN + t
    if verse:
        ps.append("\n".join(verse))
    out = []
    for p in ps:                                    # a word cut by a verse line or a page: 'adven-' + 'turers'
        if out and re.search(r"[a-z]-$", out[-1]) and re.match(r"[a-z]", p):
            out[-1] = out[-1][:-1] + p
        else:
            out.append(p)
    ps = out
    return [re.sub(r"[ ]+", " ", p).strip() for p in ps]


JOIN = "\u2063"     # a line end inside a paragraph, until we know whether the scan lost a hyphen there
SHORT = set("a an the to of in on at by or as is it be he we no so do my me us up if and but for not all are was his "
            "her its who may can one two has had see our".split())


def rejoin(p, M):
    """'Mon mouth', 'except ing' (a hyphen the scan lost at a line end) -> 'Monmouth', 'excepting'."""
    def one(m):
        a, b = m.group(1), m.group(2)
        w = (a + b).lower()
        if M.both[w] >= 3 and (M.both[a.lower()] < 3 or M.both[b.lower()] < 3 or len(a) <= 3 and a.lower() not in SHORT):
            return a + b
        return a + " " + b
    p = re.sub(r"([A-Za-z]+)\u2063([a-z]+)", one, p)
    return p.replace(JOIN, " ")


# (leaf of the opening, English, Welsh) for each part of the book
UNITS = [
    (9, "Dedication and preface", "Cyflwyniad a rhagair"),
    (17, "Introduction: the Triads and the old chronicles", "Rhagymadrodd: y Trioedd a’r hen groniclau"),
    (27, None, None),
    (159, "Addenda", "Ychwanegiadau"),
]
END = 169                  # FINIS is on leaf 168; leaves 169-176 are the index and errata
SKIP = set()
STARTS = {9, 11, 17, 27, 159}
RH = r"^\W*(\d+|[ivxlc]+)?\s*(EARLY HISTORY|OF THE BR\w*|INTRODUCTION|PREFACE|DEDICATION|ADDENDA)\W*(\d+|[ivxlc]+)?\W*$"

# the printed errata (leaf 174): page 27 of the book is leaf 37, and so on
ERRATA = [   # the others are in the footnotes, which are left out, or the scan already reads them right
    (r"\bthe year 800, B\. C\.", "the year 700, B. C."), (r"\bLigar\b", "Liger"),
]
FIX = [   # scan slips the rules miss (checked against the page pictures)
    (r"\bfriend\. I conscious", "friend. Were I conscious"), (r"^THE ([a-z])", r"The \1"), (r"^HU THE MIGHTY", "Hu the mighty"),
    (r"\b(mark|inherit|except|coast) ing\b", r"\1ing"), (r"\bpage ant\b", "pageant"), (r"\b(Saturn|Turn) us\b", r"\1us"),
    (r"\binsert ion\b", "insertion"), (r"\breadie st in let\b", "readiest inlet"), (r"\bdis advantages\b", "disadvantages"),
    (r"\bpene of Tacitus", "pens of Tacitus"), (r"\bcommend upon\b", "comment upon"), (r"\bConcur ring\b", "Concurring"),
    (r"\bawe ful\b", "awful"), (r"\bsuper natural\b", "supernatural"), (r"\bin sight into\b", "insight into"),
    (r"\ban act or\b", "an actor"), (r"\bAood\b", "flood"), (r"\bre- duced\b", "reduced"), (r"\bmul- titude\b", "multitude"),
    (r"\bwas eded\b", "was ceded"), (r"\bhimt\b", "him"), (r"\bBårds\b", "Bards"), (r"\bstrength less, speech less\b", "strengthless, speechless"),
    (r"\bI have I have seen\b", "I have seen"), (r"\bchosen\. with\b", "chosen with"), (r"consideration\.\.", "consideration."),
    (r"\bthe “learned,", "the learned,"), (r"\bpre eminent\b", "pre-eminent"),
    (r"\. “Triad (\d+)", r". Triad \1"), (r"^The Poem here quoted AGES 19, 20\. appears", "Pages 19, 20. The Poem here quoted appears"),
]

# words unkind to a figure of Welsh history, Brutus, Arthur, the Druids or the old books: (first words, last words)
CUTS = [
    ("is, it must be acknowledged, though more simple", "having invented, as he has not even chosen with discrimination. He"),   # Tysilio
    ("an interpolation of the history, which has been admitted", "generally received as founded in fact,"),                       # Brutus
    ("However idle the Trojan part of this history", "its advocates were thus far justified, that"),
    ("As the error of the history appears", "the real history of the Britons, and"),
    ("(if any such person as the two last ever existed)", "(if any such person as the two last ever existed)"),
    ("however uncertain or fabulous many circumstances related by Tysilio may be,", "may be,"),
    ("apparently fabulous", "apparently fabulous"),
    ("and it is no small advantage to be able to separate the fable", "the existence of the real Prydain."),
    ("I say general correctness, because I am persuaded", "signifies the Lloegrian Colony."),
    ("though one specimen of his science", "sacred perhaps to the Sun."),                                                      # Bladud
    (", and that little is mostly fabulous", "mostly fabulous"),
    ("a description fabulous and even bordering on the ludicrous", "popular tales concerning them"),
    ("independent of the fabulous circumstances", "to account for the fact"),
    ("and Tysilio being but a poor geographer", "errors in this respect"),
    ("Nennius probably inserted this", None),
    ("hence the name of this traitor", None),                                                                               # Afarwy
    ("and the fatal treachery of the very prince", "inlet to the kingdom,"),
    ("This treachery of Afarwy is confirmed", None),
    ("Detestable and pernicious as the treachery of Afarwy proved, a", "proved, a"),
    ("in whom resentment had not totally extinguished the love of his country,", "love of his country,"),
    ("daughter of the traitor Afarwy, the too well known Cartismandua of Tacitus", "Cartismandua of Tacitus"),
    (", though inheriting the government, inherited none of that disgraceful attachment", "disgraceful attachment"),        # Cunobelinus
    ("when betrayed by one in whom treachery was hereditary,", "was hereditary,"),
    (", though unhappily for his kingdom, enervated by superstition, in the latter part of his reign", "part of his reign"), # Cadwaladr
    ("The ambition of Vortigern found a pretext", "a just and ample revenge for his treachery."),                           # Gwrtheyrn
    ("A Triad very correct in the two preceding circumstances", "¶"),                                                      # Medrawd
    (", and according to the custom of his age worked up into a narrative, that is a discredit to his history", "discredit to his history"),
]
TABLE = ("G.ab Cynan. Pedigree of P. F.", re.compile(r"Caswallon or Cassibelan ?us "))
TABLE_NOTE = ("[Here Roberts sets out the line of the kings of Britain from Hisichion to Caswallon in three columns, from Tysilio, "
              "the life of Gruffudd ap Cynan and the pedigree of the Penrhyn family, with notes on some of the names. "
              "I have left the table out.]")

USED = {}


def apply(ps, pairs):
    out = []
    for p in ps:
        for a, z in pairs:
            p2 = re.sub(a, z, p)
            if p2 != p:
                USED[a] = USED.get(a, 0) + 1
                p = p2
        out.append(p)
    return out


def cut(ps):
    out = []
    for p in ps:
        for a, z in CUTS:
            if a not in p:
                continue
            USED[a] = USED.get(a, 0) + 1
            i = p.index(a)
            if z == "¶":
                j = len(p)
            elif z is None:
                m = re.search(r"[.?!][”’\"]?(\s|$)", p[i + len(a):])
                j = i + len(a) + (m.end() if m else len(p) - i - len(a))
            else:
                j = p.index(z, i) + len(z)
            p = (p[:i].rstrip() + " … " + p[j:].lstrip()).strip()
            p = re.sub(r"(…\s*)+…", "…", p).replace(" … ,", " …,").replace(" … .", " ….")
        if p.strip() not in ("…", ""):
            out.append(p)
    return out


def main(d):
    fetch(d)
    out = os.path.join(E2.OUTDIR, NAME + ".json")
    if os.path.exists(out):
        os.remove(out)        # the Mender learns its English from the other library books, never from this one
    pages = pages_of(d)
    rows = body_lines(pages)
    raw = []
    for n, (leaf, en, cy) in enumerate(UNITS):
        stop = UNITS[n + 1][0] if n + 1 < len(UNITS) else END
        raw.append((leaf, en, cy, paragraphs(rows, leaf, stop)))
    M = E2.Mender([p.replace(JOIN, ' ') for u in raw for p in u[3]])
    # the pedigree table, set in columns, cannot be read as a text
    flat = []
    for leaf, en, cy, ps in raw:
        flat.append([leaf, en, cy, []])
        skipping = False
        for p in ps:
            q = p.replace(JOIN, " ")
            if TABLE[0] in q:
                head = q[:q.index(TABLE[0])].rstrip()
                if head:
                    flat[-1][3].append(head)
                last = flat[-1][3][-1]
                flat[-1][3][-1] = re.sub(r"\s*Tysilio\.$", "", last.replace(JOIN, " "))   # the first column's head
                flat[-1][3].append(TABLE_NOTE)
                skipping = True
                continue
            if skipping:
                m = TABLE[1].search(q)
                if m:
                    p = q[m.end():]
                    skipping = False
                else:
                    continue
            flat[-1][3].append(p)
    units = [(leaf, en, cy, cut(apply([M(rejoin(p, M)) if not p.startswith("[") else p for p in ps if not E2.junk(p.replace(JOIN, ' '))], ERRATA + FIX)))
             for leaf, en, cy, ps in flat]
    left = [a for a, _ in FIX + ERRATA if not USED.get(a)] + [a for a, _ in CUTS if not USED.get(a)]
    if left:
        print("NO MATCH:", left)
        assert "--dump" in sys.argv, "FIX, ERRATA or CUTS that no longer match"
    pre, intro, body, add = (u[3] for u in units)
    ded = pre.index(next(p for p in pre if p.startswith("The writer of the following")))
    mid = body.index(next(p for p in body if p.startswith("Of the succeeding sovereigns from Marcia")))
    chapters = [
        dict(id="preface", en="Dedication, preface and introduction", cy="Cyflwyniad, rhagair a rhagymadrodd",
             english=["## Dedication", "To Jacob Bryant, Esquire.", "My dear Sir,"] + pre[1:ded] + ["P. Roberts."] + ["## Preface"] + pre[ded:]
             + ["The Author."] + ["## Introduction"] + intro),
        dict(id="first-colonies", en="The first colonies: Hu the Mighty, Prydain and the kings to Beli",
             cy="Y gwladfeydd cyntaf: Hu Gadarn, Prydain a’r brenhinoedd hyd Feli", english=["## Sketch of the Early History of the Cymry"] + body[:mid]),
        dict(id="caswallon-to-arthur", en="Caswallon, Caradog and the Romans, the Saxons and Arthur",
             cy="Caswallon, Caradog a’r Rhufeiniaid, y Saeson ac Arthur", english=body[mid:] + ["## Addenda"] + add),
    ]
    for c in chapters:
        print(c["id"], E2.wc(c["english"]))
    if "--dump" not in sys.argv:
        json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    if "--dump" in sys.argv:
        for c in chapters:
            print("\n#####", c["id"])
            print("\n\n".join(c["english"]))
    return units, M


if __name__ == "__main__":
    main(sys.argv[1])
