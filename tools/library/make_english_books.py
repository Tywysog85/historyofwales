"""Rebuild the library's English-only books (englishOnly=True in src/library.py) from their old printed editions.

    python3 tools/library/make_english_books.py <dir of sikes-british-goblins, rhys-celtic-folklore, anwyl-prolegomena>
                                                <poemslyricpastor01ioloiala_djvu.txt> <poemslyricpastor02ioloiala_djvu.txt>

writes src/library_texts/british-goblins.json, celtic-folklore.json, anwyl-prolegomena.json and iolo-poems-1794.json.

  british-goblins   Wirt Sikes, British Goblins (London, 1880): Project Gutenberg 34704, a clean text.
  celtic-folklore   John Rhys, Celtic Folklore: Welsh and Manx (Oxford, 1901), 2 vols: Gutenberg 55025 and 55989.
  anwyl-prolegomena Edward Anwyl, "Prolegomena to the Study of Old Welsh Poetry", Transactions of the Honourable
                    Society of Cymmrodorion 1903-04, pp. 59-83: the djvu text of archive.org transactions01cymmuoft.
  iolo-poems-1794   Edward Williams (Iolo Morganwg), Poems, Lyric and Pastoral (London, 1794), 2 vols: the djvu text of
                    archive.org poemslyricpastor01ioloiala and ...02...

The Gutenberg texts: headers and footers, illustrations, footnotes (Sikes prints them after each numbered section,
Rhys at the end of each volume) and the note marks ([12]) are dropped; the numbered sections (I., II.) are not kept.
Each book's own chapters are put together or cut (at a section) into parts of about 7,000-12,000 words.

Iolo's poems were printed with the long s, which the scan reads as f (fome, firft), and often as i or l (ibme, alib):
`Mender` changes a word only to a word that the clean English of the other books uses (and more often, by its
neighbours too). The page heads ("POEMS. 81"), signatures and catchwords ("E 4 Sport") are dropped; Iolo's notes stand
at the foot of the page ("* CYRIC.] The patron Saint ...") and run on over the page: they are put after the poem.
Where an old author says something unkind of the Welsh or of a Welsh figure, the passage is left out and "…" marks the
gap (`CUTS`).
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")

ROMAN = re.compile(r"^[IVXL]+\.?$")

# passages left out (old words unkind to the Welsh or to a Welsh figure): (book, first words, last words)
CUTS = [
    ("sikes", "When an Englishman is drunk", "under these circumstances; for"),
    ("rhys", "is a hopeless jumble,", "is a hopeless jumble,"),
]


def to_roman(n):
    out = ""
    for v, s in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def wc(ps):
    return sum(len(p.split()) for p in ps)


def apply_cuts(book, ps):
    out = []
    for p in ps:
        for b, a, z in CUTS:
            if b == book and a in p:
                i = p.index(a)
                j = p.index(z, i) + len(z)
                if z.endswith("for"):        # keep the word that carries on the sentence
                    j -= 3
                p = (p[:i].rstrip() + " … " + p[j:].lstrip()).strip()
        out.append(p)
    return out


# ----------------------------------------------------------------------------------------------------------------------
# Gutenberg texts

def gut_paras(lines):
    """Paragraphs as lists of raw lines (blank lines part them)."""
    out, cur = [], []
    for ln in lines:
        if ln.strip():
            cur.append(ln.rstrip())
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def tidy(s):
    s = re.sub(r"\s*\[\d+\]", "", s)
    s = s.replace("_", "").replace("--", "—")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def render(par):
    """A paragraph of raw lines: a poem (every line set in) keeps its lines, prose is joined."""
    if all(l.startswith("  ") for l in par) and len(par) > 1:
        return "\n".join(tidy(l) for l in par)
    return tidy(" ".join(l.strip() for l in par))


def title_case(s):
    small = {"of", "the", "and", "in", "a", "an", "to", "on", "at", "by", "for", "with", "from", "or", "ap", "y"}
    ws = s.lower().split()
    out = []
    for i, w in enumerate(ws):
        if i and w in small:
            out.append(w)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out).replace("Faerie", "Faerie")


def sikes(path):
    L = open(path, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(L) if l.strip() == "PREFACE.")
    i1 = next(i for i, l in enumerate(L) if l.strip() == "CONTENTS.")
    pre = [render(p) for p in gut_paras(L[i0 + 1:i1]) if not p[0].strip().startswith(("UNITED STATES", "_August"))]
    pre = [p for p in pre if not p.startswith(("UNITED STATES",)) and "August, 1879" not in p]
    b0 = next(i for i in range(i1, len(L)) if L[i].strip() == "BRITISH GOBLINS.")
    b1 = next(i for i in range(b0, len(L)) if L[i].strip() in ("INDEX", "INDEX."))
    units = [("Preface", ["## Preface"] + pre)]
    paras = gut_paras(L[b0 + 1:b1])
    book_head = None
    skip_note = skip_ill = False
    expect = None
    for par in paras:
        first = par[0].strip()
        if skip_ill:
            if "]" in " ".join(par):
                skip_ill = False
            continue
        if first.startswith("[Illustration"):
            if "]" not in " ".join(par):
                skip_ill = True
            continue
        if first in ("FOOTNOTE:", "FOOTNOTES:"):
            skip_note = True
            continue
        m = re.match(r"^(BOOK|CHAPTER) ([IVXL]+)\.$", first)
        if skip_note and not (ROMAN.match(first) or m):
            if not first.startswith("["):
                pass   # a footnote of two paragraphs
            continue
        skip_note = False
        if ROMAN.match(first) and len(par) == 1:
            continue
        if m and m.group(1) == "BOOK":
            book_head = m.group(2)
            expect = "booktitle"
            continue
        if expect == "booktitle":
            book_head = f"## Book {book_head}: {title_case(first.rstrip('.'))}"
            expect = None
            units.append(("book", [book_head]))
            continue
        if m and m.group(1) == "CHAPTER":
            units.append((f"{book_head[3:].split(':')[0]}, chapter {m.group(2)}", [f"## Chapter {m.group(2)}"]))
            expect = "synopsis"
            continue
        if expect == "synopsis":
            units[-1][1].append(tidy(" ".join(l.strip() for l in par)))
            expect = None
            continue
        units[-1][1].append(render(par))
    # a book's title and verse go with its first chapter
    out = []
    carry = []
    for name, ps in units:
        if name == "book":
            carry = ps
            continue
        out.append([name, carry + ps])
        carry = []
    # the verse under a book title came after it in the list: it is with the previous unit; move it
    for k, (name, ps) in enumerate(out):
        if k and ps[0].startswith("## Book"):
            pass
    return [(n, apply_cuts("sikes", ps)) for n, ps in out]


def rhys(vol1, vol2):
    units = []
    for path, end in ((vol1, "NOTES"), (vol2, "ADDITIONS AND CORRECTIONS")):
        L = open(path, encoding="utf-8").read().split("\n")
        if path == vol1:
            i0 = next(i for i, l in enumerate(L) if l.strip() == "PREFACE")
            i1 = next(i for i in range(i0, len(L)) if L[i].strip() == "JOHN RHYS.")
            units.append(("Preface", ["## Preface"] + [render(p) for p in gut_paras(L[i0 + 1:i1])]))
        first = next(l.strip() for l in L if re.match(r"^CHAPTER [IVXL]+$", l.strip()))
        a = max(i for i, l in enumerate(L) if l.strip() == first)      # the contents list the chapters too
        b = next(i for i in range(a, len(L)) if L[i].strip() == end)
        expect = None
        for par in gut_paras(L[a:b]):
            first = par[0].strip()
            m = re.match(r"^CHAPTER ([IVXL]+)$", first)
            if m:
                units.append((f"Chapter {m.group(1)}", []))
                expect = m.group(1)
                if len(par) > 1:
                    units[-1][1].append(f"## Chapter {expect}: {title_case(par[1].strip())}")
                    expect = None
                continue
            if expect:
                units[-1][1].append(f"## Chapter {expect}: {title_case(first)}")
                expect = None
                continue
            if ROMAN.match(first) and len(par) == 1:
                units[-1][1].append("§")       # a section mark: a part may be cut here
                continue
            units[-1][1].append(render(par))
    return [(n, apply_cuts("rhys", ps)) for n, ps in units]


def cut_long(name, ps, most=12000):
    """A unit over `most` words is cut at its section marks into near-equal parts; the marks are then dropped."""
    n = wc(ps)
    if n <= most:
        return [(name, [p for p in ps if p != "§"])]
    k = -(-n // 10500)
    target = n / k
    parts, cur, acc = [], [], 0
    for p in ps:
        goal = target * (len(parts) + 1)
        late = acc >= goal + 1500 and p != "§" and not p.startswith("##") and "\n" not in p and len(p.split()) > 40
        if cur and len(parts) < k - 1 and ((p == "§" and acc >= goal - 1800) or late):
            parts.append(cur)
            cur = []
            if p == "§":
                continue
        if p != "§":
            cur.append(p)
            acc += len(p.split())
    parts.append(cur)
    return [(f"{name} ({j + 1} of {len(parts)})", q) for j, q in enumerate(parts)]


# ----------------------------------------------------------------------------------------------------------------------
# Anwyl (djvu text, modern type)

def anwyl(path):
    L = open(path, encoding="utf-8").read().split("\n")
    a = next(i for i, l in enumerate(L) if l.startswith("PROLEGOMENA    TO    THE    STUDY    OF    OLD"))
    b = next(i for i in range(a, len(L)) if "IDEAL  OF  A  WELSH  NATIONAL" in L[i])
    L = L[a + 4:b]
    # pages: a head line opens each; footnotes are blocks at the foot that open with a figure
    keep, foot = [], False
    for ln in L:
        s = re.sub(r"\s+", " ", ln).strip()
        if re.match(r"^(\d+ )?(PROLEGOMENA TO THE|OF OLD WELSH|OP OLD WELSH|2 PROLEGOMENA)", s) or re.search(r"POETRY\. ?\d+$", s):
            foot = False
            keep.append("")
            continue
        if re.match(r"^\d{1,2} [A-Z\"]", s) and (not keep or keep[-1] == ""):
            foot = True
        if foot:
            continue
        if re.match(r"^[a-z] \d$", s) or re.match(r"^\d+$", s):   # signature "a 2", page number
            continue
        keep.append(s)
    # paragraphs: the djvu text parts them with a blank line; a blank from a page break inside a sentence is joined
    paras, cur = [], []
    for s in keep:
        if not s:
            if cur and re.search(r"[.:?!\"”]$", cur[-1]):
                paras.append(cur)
                cur = []
            continue
        cur.append(s)
    if cur:
        paras.append(cur)
    out = []
    for p in paras:
        t = ""
        for s in p:
            if t.endswith("-") and s[:1].islower():
                t = t[:-1] + s
            else:
                t = (t + " " + s).strip()
        t = re.sub(r"(?<=[a-z\"”.,;])\d{1,2}(?=[\s,.;:]|$)", "", t)     # note figures
        for a_, z in ANWYL_FIX:
            t = t.replace(a_, z)
        t = re.sub(r"\s+([,;:.])", r"\1", t).replace(",,", ",")
        out.append(t)
    head = "## Prolegomena to the Study of Old Welsh Poetry"
    return [("Prolegomena", [head, "By Professor E. Anwyl, M.A."] + out)]


ANWYL_FIX = [("King of .Alclud", "King of Alclud"), ("mediseval", "mediaeval"), ("Taliessin1", "Taliessin"), ("frainework", "framework"), ("(—", "(="), ("1. ", "l. ")]


# ----------------------------------------------------------------------------------------------------------------------
# Iolo: the long s

class Mender:
    def __init__(self, texts):
        self.uni = collections.Counter()
        self.bi = collections.Counter()
        for t in texts:
            ws = re.findall(r"[a-z']+", t.lower())
            self.uni.update(ws)
            self.bi.update(zip(ws, ws[1:]))
        for w in OLD_WORDS:
            self.uni[w] += 3

    def known(self, w):
        if w in self.uni:
            return self.uni[w]
        for a in ("un", "in", "dis", "re", "im", "mis", "over", "be", "out"):
            if w.startswith(a) and self.uni.get(w[len(a):], 0) > 1:
                return 1
        for z in ("s", "es", "ed", "d", "ing", "ly", "ness", "ment", "ful", "less", "ity", "ous", "ish", "'d", "est", "er"):
            if w.endswith(z) and len(w) - len(z) > 2 and self.uni.get(w[:-len(z)], 0) > 1:
                return 1
        return 0

    @staticmethod
    def safe(w):
        """The long s where f cannot stand: before h, p, c, k, m, n, w, q, and ft at the start of a word."""
        w = re.sub(r"f(?=[hpckmnwq])", "s", w)
        return re.sub(r"^ft", "st", w)

    def cands(self, w):
        idx = [i for i, ch in enumerate(w) if ch == "f" and i < len(w) - 1]
        out = set()
        if len(idx) <= 6:
            for mask in range(1 << len(idx)):
                x = list(w)
                for b, i in enumerate(idx):
                    if mask >> b & 1:
                        x[i] = "s"
                out.add("".join(x))
        return out

    def ocr(self, w):
        """One more slip on top of the long s: i, l or 1 for s; li for h; ii for n; rn for m; c for e; vv for w."""
        out = set()
        for a, b in (("i", "s"), ("l", "s"), ("1", "s"), ("li", "h"), ("ii", "n"), ("rn", "m"), ("c", "e"), ("vv", "w"),
                     ("fl", "sh"), ("fi", "sh"), ("fl", "st"), ("il", "st"), ("b", "h"), ("h", "b"), ("tl", "d"), ("<5", "c"), ("ri", "n"), ("e", "c"),
                     ("u", "n"), ("n", "u"), ("in", "m"), ("j", "i"), ("rf", "rs"), ("lt", "st"), ("il", "st")):
            st = 0
            while True:
                i = w.find(a, st)
                if i < 0:
                    break
                out.add(w[:i] + b + w[i + len(a):])
                st = i + 1
        return out

    def best(self, w, prev, nxt):
        lw = w.lower()
        if not re.fullmatch(r"[a-z'<5]+", lw) or (w.isupper() and len(w) > 1):
            return w
        cs = {c for c in self.cands(lw) if self.known(c)}
        if not cs and not self.known(lw):
            for v in self.ocr(lw):
                cs |= {c for c in self.cands(v) if self.known(c)}
            cs = {c for c in cs if len(c) > 2 or len(lw) <= 3}
        if not cs:
            c = self.safe(lw)
            if c == lw:
                return w
            return c[:1].upper() + c[1:] if w[:1].isupper() else c
        if len(cs) == 1 and lw in cs:
            return w

        def score(c):
            s = self.uni[c] + 1
            ctx = self.bi.get((prev, c), 0) * 40 + self.bi.get((c, nxt), 0) * 40
            return (ctx + s) * (1.0 if c != lw else 0.6)
        c = max(cs, key=score)
        if c == "same" and prev in ("his", "her", "their", "my", "thy", "its", "our", "your", "of", "to"):
            c = lw            # "their fame", not "their same"
        if c == lw:
            return w
        if w[:1].isupper():
            c = c[:1].upper() + c[1:]
        return c

    def line(self, s):
        toks = re.split(r"([A-Za-z'<5]+)", s)
        words = [t.lower() for t in toks[1::2]]
        for k in range(1, len(toks), 2):
            j = k // 2
            prev = words[j - 1] if j else ""
            nxt = words[j + 1] if j + 1 < len(words) else ""
            toks[k] = self.best(toks[k], prev, nxt)
            words[j] = toks[k].lower()
        return "".join(toks)


OLD_WORDS = """shew shewn shewed compleat publick musick extatic controul chace mov'd lov'd lift'ning wint'ry ev'ry pow'r
pow'rs bow'r tow'ring flow'rs flow'ry fav'rite heav'n heav'nly o'er e'er ne'er th' thro' tho' 'tis 'twas whilst amongst
musing swain swains nymph nymphs sylvan vernal zephyr zephyrs sooth soothing blest bosom bosoms ye thee thou thy thine
hast hath doth canst wouldst shouldst art dost sighs sigh sigh'd seek'st seest sweetest softest fairest dearest
oft wast shalt sullen resplendent shepherdess shepherdesses lass lasses sprightly blithesome mossy dewy dells mead meads
sicken'd sicken sorrow sorrows solace sweets sweet sooth'd sunbeam sunbeams sultry swell'd swells swelling sylph
sister sisters sacred sage sages season seasons sense senses sensibility senseless sincere sincerest sinks sink sinking
smiles smil'd smile smiling soar soaring soft soften soften'd softly solitude solitary soul souls source sources
spring springs springing stream streams strain strains strife strive strives strove stream'd sun suns sunny
subscribers subscriber subscription subscriptions esq bard bards bardic druid druids druidism glamorgan cambria cambrian
""".split()


# ----------------------------------------------------------------------------------------------------------------------
# Iolo: pages

HEAD = re.compile(r"^\s*(\[\s*[^\]]*\]|[\[C(]?\s*[ivxl«»]+\s*[\])]?|\S{0,4}\s*P\s*O\s*E\s*M\s*S[.,*]?\s*\S{0,4})\s*$")
LEMMA = re.compile(r"^\s*(\*|\+|f|t|J|%|\$|§|\|\||•j-|j-|-j-|•f|f\.|1|I|\^|t|ll|§)\s+[A-Z][^\]]{0,60}\]")


def iolo_lines(path):
    L = open(path, encoding="utf-8").read().split("\n")
    return [re.sub(r"\s+", " ", l).strip() for l in L]


def norm(w):
    return re.sub(r"[^a-z]", "", w.lower())


def is_head(s):
    """A page head: "POEMS. 81" however the scan reads it ("38 'poems", "6# Pqems", "Foe Ms. 15*"), or "[ xii ]", "i96"."""
    import difflib
    if not s:
        return False
    if re.fullmatch(r"[\[(C]?\s*[0-9ivxlIoO»«*.,]{3,5}\s*[\])3]?|\[[^\]]{1,12}\]|[\[C]\s+[^\s]{1,6}\s+[\]3]", s):
        return True
    t = [x for x in s.split() if len(x) > 1]
    if len(t) > 4:
        return False
    letters = re.sub(r"[^A-Za-z]", "", s).lower()
    if 3 <= len(letters) <= 8 and difflib.SequenceMatcher(None, letters, "poems").ratio() >= 0.6:
        return True
    return False


def iolo_pages(lines):
    pages, cur = [], []
    for s in lines:
        if s.upper().startswith(("VOL.", "VOL,", "V»L", "VOL ")) and len(s.split()) <= 6:
            continue          # the signature line at the foot: "VOL. I. B 2. Whem"
        if is_head(s):
            pages.append(cur)
            cur = []
            continue
        cur.append(s)
    pages.append(cur)
    return pages


def is_sig(tok):
    return bool(re.fullmatch(r"[A-Z]{1,2}|\d|[a-z]", tok))


def catchword(s):
    """The catchword of a short line at the foot of a page ("E 4 Sport" -> "Sport"), or None."""
    t = s.split()
    if not t or len(t) > 4:
        return None
    while len(t) > 1 and is_sig(t[0]):
        t = t[1:]
    t2 = [x for x in t if re.search(r"[A-Za-z]{2,}", x)]
    return t2[-1] if len(t2) == 1 else None


def split_page(pg, note_cw):
    """(main lines, note lines) of a page. note_cw: the catchword that ended the notes of the page before."""
    lines = list(pg)
    while lines and not lines[-1]:
        lines.pop()
    # drop the catchword at the foot
    if lines and catchword(lines[-1]) and len(lines[-1].split()) <= 4:
        end_cw = catchword(lines[-1])
        lines.pop()
    else:
        end_cw = None
    note_at = None
    for i, s in enumerate(lines):
        if LEMMA.match(s):
            note_at = i
            break
    # the end of a note run on from the page before: a block opening with its catchword, after the main text
    cont_at = None
    if note_cw:
        for i, s in enumerate(lines):
            if i and not lines[i - 1] and any(lines[:i]) and norm(s.split()[0] if s.split() else "") == norm(note_cw) and (note_at is None or i < note_at):
                cont_at = i
    starts = [x for x in (note_at, cont_at) if x is not None]
    if starts:
        k = min(starts)
        main, notes = lines[:k], lines[k:]
        # the catchword of the main text stands just before the notes
        while main and not main[-1]:
            main.pop()
        if main and catchword(main[-1]) and len(main[-1].split()) <= 2:
            main.pop()
        last = next((x for x in reversed(notes) if x), "")
        new_cw = end_cw if notes and end_cw and not re.search(r"[.!?]['\"]?$", last) else None
        # a note is still running at the foot when the page ends without a full stop
        if notes and end_cw is None:
            new_cw = None
        return main, notes, new_cw
    return lines, [], None


def blocks(lines):
    out, cur = [], []
    for s in lines:
        if s:
            cur.append(s)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def is_caps_title(s, least=4):
    letters = [c for c in s if c.isalpha()]
    return len(letters) >= least and sum(c.isupper() for c in letters) / len(letters) > 0.8


STANZA = re.compile(r"^[\s,.;:'\"«*-]*([0-9IilJ]{1,3}|io|ii|n|i[0-9]|[0-9][«.,:;-]?)[\s.,;:'«-]*$")


def tidy_iolo(s, M):
    s = s.replace("ſ", "s")
    s = re.sub(r"(?<=[A-Za-z'.,;!?])\s+(\*|f|t|J|%|\$|§|\|\||•j-|j-|-j-|•f|\+)(?=[\s,.;:!?]|$)", "", s)
    s = re.sub(r"\s+([,;:.!?])", r"\1", s)
    s = s.replace("—", "—").replace(" j", ";") if s.endswith(" j") else s.replace("—", "—")
    s = re.sub(r"\s[j;]$", ";", s)
    s = M.line(s)
    for a, b in IOLO_FIX:
        s = s.replace(a, b)
    return s.strip()


IOLO_FIX = [("V V H I L S T", "Whilst"), ("W HEN", "When"), ("0 !", "O!"), ("Heps", "steps"), ("lovv'r", "low'r"),
            ("fvvells", "swells"), ("vvelcom'd", "welcom'd"), ("vvint'ry", "wint'ry"), ("Ikies", "skies"),
            ("Welfh", "Welsh"), ("Welfti", "Welsh"), ("ftill", "still"), ("Mifs", "Miss")]


def contents(lines):
    """The numbered entries of a volume's contents (the poems; the notes are not numbered): [title]."""
    c0 = next(i for i, s in enumerate(lines) if s.startswith("CONTENTS"))
    c1 = next(i for i in range(c0 + 1, len(lines)) if lines[i].startswith(("PREFACE", "POEM")))
    out, cur = [], None
    for s in lines[c0 + 1:c1]:
        m = re.match(r"^(\S{1,3}?)[.,'·]{1,2}\s+(\S.*)$", s)
        if m and re.fullmatch(r"[0-9ianIlJ$]{1,3}|3\.8|44", m.group(1)) and re.match(r"[A-Za-z]", m.group(2)):
            cur = m.group(2)
            out.append(cur)
        elif cur is not None and out and re.match(r"^[a-z]", s) and not re.search(r"\d\S{0,2}\s*$", out[-1]):
            out[-1] += " " + s
    clean = []
    for t in out:
        ws = t.split()
        while ws and (not re.search(r"[A-Za-z]{3}", ws[-1]) or re.search(r"[0-9$£*]", ws[-1])) and len(ws) > 1:
            ws.pop()
        t = " ".join(ws)
        t = re.sub(r"\s*[—•-]+\s*$", "", re.sub(r"\s+", " ", t)).strip(" .,—-")
        t = t.replace("- ", "") if re.search(r"[a-z]- [a-z]", t) else t
        clean.append(t)
    return clean


def key(s):
    return re.sub(r"[^a-z]", "", s.lower().replace("f", "s"))


def iolo(path1, path2, M):
    """The poems with their notes after them, the preface first; the list of subscribers is left out."""
    units = []
    for vol, path in ((1, path1), (2, path2)):
        lines = iolo_lines(path)
        titles = contents(lines)
        # the preface (vol. 1) and the poems; the subscribers' list stands between them
        if vol == 1:
            p0 = next(i for i, s in enumerate(lines) if s == "PREFACE.")
            sub = next(i for i in range(p0, len(lines)) if re.match(r"^(LIST OF |SUBSCRIBERS|NAMES OF THE SUBSCRIBERS)", lines[i]))
            pre = lines[p0 + 1:sub]
            units.append(("Preface", ["## Preface"] + prose_paras(iolo_pages(pre), M)))
        start = next(i for i, s in enumerate(lines) if i > 50 and s.rstrip(".") == "POEMS" and i + 3 < len(lines)
                     and (lines[i + 2] or lines[i + 3]) and is_caps_title(lines[i + 2] or lines[i + 3]))
        if vol == 2:
            c0 = next(i for i, x in enumerate(lines) if x.startswith("CONTENTS"))
            c1 = next(i for i in range(c0 + 1, len(lines)) if lines[i].startswith("POEM"))
            start = next(i for i in range(c1 + 1, len(lines)) if lines[i].rstrip(". ,") == "POEMS")
        ps = poem_units(iolo_pages(lines[start + 1:]), M, titles)
        units.extend(ps)
    return units


def prose_paras(pages, M):
    text_lines = []
    cw = None
    for pg in pages:
        main, notes, cw = split_page(pg, cw)
        text_lines += main + [""]
    out, cur = [], ""
    for b in blocks(text_lines):
        for s in b:
            s = tidy_iolo(s, M)
            if cur.endswith("-") and s[:1].islower():
                cur = cur[:-1] + s
            else:
                cur = (cur + " " + s).strip()
        if re.search(r"[.:?!]$", cur):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def title_hit(s, titles, k):
    """The number of the contents entry (k, k+1 or k+2) that the capital line s opens, or None."""
    import difflib
    ks = key(s)
    if len(ks) >= 4:
        for j in range(k, min(k + 3, len(titles))):
            kt = key(titles[j])
            if difflib.SequenceMatcher(None, ks, kt[:len(ks)]).ratio() >= 0.72:
                return j
    for j in range(k, min(k + 3, len(titles))):
        kt = key(titles[j])
        al = next((v for a, v in TITLE_ALIAS.items() if kt.startswith(a)), None)
        if al and al in ks[:len(al) + 3]:
            return j
    return None


# poems whose title on the page differs from the contents: (start of the contents title, start of the title on the page)
TITLE_ALIAS = {"breakosday": "apastoralsong", "odesromthewel": "ode", "sonnetparaphrase": "sonnet", "songtoayoungwoman": "asong",
               "holidayprize": "theholidayprize", "odeonthemythology": "odemtthologt", "anaccountosthewel": "accountos",
               "theologicaltriades": "triadesosbardism", "inscriptioninawel": "inscription", "pastoralinthewel": "pastoral"}


def poem_units(pages, M, titles):
    """[(title, [paragraphs])]: each poem (an entry of the contents) with its notes after it."""
    poems = []
    k = 0
    cw = None
    for pg in pages:
        main, notes, cw = split_page(pg, cw)
        sub = False
        i = 0
        while i < len(main):
            s = main[i]
            if s and is_caps_title(s, 2):
                run, idx = [], []
                for x in range(i, min(i + 9, len(main))):
                    if not main[x]:
                        continue
                    if not is_caps_title(main[x], 2) or len(run) >= 5:
                        break
                    if not run or main[x] != run[-1]:
                        run.append(main[x])
                    idx.append(x)
                hit = None
                for n in range(1, len(run) + 1):
                    j = title_hit(" ".join(run[:n]), titles, k)
                    if j is not None and (hit is None or j <= hit[0]):
                        hit = (j, n)
                if hit:
                    j, n = hit
                    poems.append({"title": titles[j], "sub": [], "text": [], "notes": []})
                    if j > k and "--isizes" in sys.argv:
                        print("iolo: skipped", titles[k:j])
                    k = j + 1
                    sub = True
                    # skip the lines of the title
                    used, x = 0, i
                    seen = None
                    while x < len(main) and used < n:
                        if main[x] and main[x] != seen:
                            used += 1
                            seen = main[x]
                        x += 1
                    while x < len(main) and main[x] == seen:
                        x += 1
                    i = x
                    continue
                if sub and not STANZA.match(s):
                    poems[-1]["sub"].append(s)
                    i += 1
                    continue
            if s:
                sub = False
            if poems:
                poems[-1]["text"].append(s)
            i += 1
        if poems and notes:
            poems[-1]["notes"].append(notes)
        if poems:
            poems[-1]["text"].append("")
    missed = titles[k:]
    if missed:
        print("iolo: titles not found:", missed)
    return [(iolo_title(p["title"]), render_poem(p, M)) for p in poems]


def iolo_title(t):
    t = re.sub(r"\s+", " ", t).strip(" .,;")
    t = re.sub(r"\b([A-Z])\s(?=[A-Z]\b)", r"\1", t)
    t = M_TITLE.line(t.lower()).replace("pastoral", "pastoral")
    t = title_case(t)
    return t[:1].upper() + t[1:]


def junk(s):
    """A line of specks (the scan of an ornament or a blot)."""
    return len(s) >= 4 and sum(c.isalpha() or c == " " for c in s) / len(s) < 0.7


def drop_cap(s, M):
    """The large first letter and the capitals after it, which the scan reads as "JL E", "JN O W", "Ij E W AR E"."""
    m = re.match(r"^\S{0,3}?\s*((?:[A-Z]{1,2}\s+)+[A-Z]*)(?=[\s,;:.!?]|$)", s)
    if not m or len(m.group(1).split()) < 2:
        m2 = re.match(r"^([A-Z])\s+([A-Z]{1,6})\b", s)          # "W HEN"
        if m2 and M.known((m2.group(1) + m2.group(2)).lower()):
            return m2.group(1) + m2.group(2).lower() + s[m2.end():]
        return s
    core = re.sub(r"\s+", "", m.group(1))
    best, bf = None, 0
    for c in [core] + [x + core for x in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]:
        f = M.uni.get(c.lower(), 0)
        if f > bf:
            best, bf = c, f
    if not best:
        return s
    return best[:1] + best[1:].lower() + s[m.end():]


def render_poem(p, M):
    out = [f"## {iolo_title(p['title'])}"]
    stanza = []
    prose = []

    def flush():
        if stanza:
            out.append("\n".join(stanza))
            stanza.clear()

    if p["sub"]:
        out.append(tidy_iolo(" ".join(p["sub"]).title().replace(" A ", " a ").replace(" In ", " in "), M))
    first_line = True
    for b in blocks([x for x in p["text"] if not junk(x)]):
        long_lines = sum(len(s) > 52 for s in b)
        hyph = sum(1 for a, z in zip(b, b[1:]) if a.endswith("-") and z[:1].islower())
        if len(b) >= 3 and (long_lines >= max(2, len(b) * 0.6) or (hyph and long_lines >= len(b) * 0.4)):     # prose
            flush()
            t = ""
            for s in b:
                s = tidy_iolo(s, M)
                t = t[:-1] + s if t.endswith("-") and s[:1].islower() else (t + " " + s).strip()
            if out and not out[-1].startswith("##") and "\n" not in out[-1] and not re.search(r"[.:?!\"]$", out[-1]):
                out[-1] = out[-1] + " " + t
            else:
                out.append(t)
            continue
        for s in b:
            if STANZA.match(s) or not re.search(r"[A-Za-z]{2,}", s):
                flush()
                continue
            if first_line:
                s = drop_cap(s, M)
                first_line = False
            t = tidy_iolo(s, M)
            if stanza and (t[:1].islower() or stanza[-1].endswith("-")) and len(stanza[-1]) > 30:   # a long line run over
                stanza[-1] = stanza[-1][:-1] + t if stanza[-1].endswith("-") else stanza[-1] + " " + t
            else:
                stanza.append(t)
        if stanza and re.search(r"[.!?]['\"]?$", stanza[-1]) and len(stanza) >= 4:
            flush()
    flush()
    notes = []
    for ls in p["notes"]:
        for b in blocks(ls):
            for s in b:
                if LEMMA.match(s) or not notes:
                    notes.append(re.sub(r"^\S+\s+", "", s, count=1) if LEMMA.match(s) else s)
                else:
                    notes[-1] = notes[-1][:-1] + s if notes[-1].endswith("-") else notes[-1] + " " + s
    for n in notes:
        out.append("Note: " + tidy_iolo(n, M))
    return out


M_TITLE = None


# ----------------------------------------------------------------------------------------------------------------------

def parts(book, units, groups):
    """groups: [(en, cy, [unit names])]; a unit missing from every group is an error."""
    by = dict(units)
    used = set()
    chs = []
    for k, (en, cy, names) in enumerate(groups, 1):
        ps = []
        for n in names:
            ps += by[n]
            used.add(n)
        chs.append({"id": f"part-{k}", "en": en, "cy": cy, "english": [p for p in ps if p.strip()]})
    left = [n for n, _ in units if n not in used]
    assert not left, f"{book}: units not in a part: {left}"
    return chs


def write(name, chs):
    fn = os.path.join(OUTDIR, name + ".json")
    json.dump({"chapters": chs}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, len(chs), "parts:", [wc(c["english"]) for c in chs])


def main(d, iolo1, iolo2):
    global M_TITLE
    sk = sikes(os.path.join(d, "sikes-british-goblins", "pg34704.txt"))
    rh = rhys(os.path.join(d, "rhys-celtic-folklore", "pg55025-vol1.txt"), os.path.join(d, "rhys-celtic-folklore", "pg55989-vol2.txt"))
    an = anwyl(os.path.join(d, "anwyl-prolegomena", "transactions01cymmuoft_djvu.txt"))
    if "--sizes" in sys.argv:
        for n, ps in sk + rh:
            print(n, wc(ps))
        return
    write("british-goblins", parts("sikes", sk, SIKES))
    if "--noiolo" in sys.argv:
        sys.argv.append("--skipiolo")
    rh2 = []
    for n, ps in rh:
        rh2 += cut_long(n, ps)
    if "--rsizes" in sys.argv:
        for n, ps in rh2:
            print(n, wc(ps))
    groups = []
    for n, ps in rh2:
        if n == "Preface":
            continue
        m = re.match(r"Chapter ([IVXL]+)(?: \((\d+) of (\d+)\))?", n)
        t_en, t_cy = RHYS_TITLES[m.group(1)]
        k = f" ({m.group(2)} of {m.group(3)})" if m.group(2) else ""
        k_cy = f" ({m.group(2)} o {m.group(3)})" if m.group(2) else ""
        pre = not groups
        groups.append((("Preface, and " if pre else "") + f"Chapter {m.group(1)}: {t_en}{k}",
                       ("Rhagair, a Ph" + "ennod" if pre else "Pennod") + f" {m.group(1)}: {t_cy}{k_cy}", (["Preface"] if pre else []) + [n]))
    write("celtic-folklore", parts("rhys", rh2, groups))
    write("anwyl-prolegomena", [{"id": "prolegomena", "en": "Prolegomena to the Study of Old Welsh Poetry",
                                 "cy": "Rhagarweiniad i astudio’r hen farddoniaeth Gymraeg", "english": an[0][1]}])
    texts = []
    for n, ps in sk + rh:
        texts += ps
    for fn in sorted(os.listdir(OUTDIR)):     # the English of the library's other books
        if fn.endswith(".json") and not fn.startswith("iolo-poems"):
            for c in json.load(open(os.path.join(OUTDIR, fn), encoding="utf-8"))["chapters"]:
                texts += c.get("english", [])
    M = Mender(texts)
    M_TITLE = M
    io = iolo(iolo1, iolo2, M)
    if "--isizes" in sys.argv:
        for n, ps in io:
            print(n, wc(ps))
    write("iolo-poems-1794", iolo_parts(io))


TITLE_FIX = {"The Dream, a Paftorat": "The Dream, a Pastoral", "Happy Farmer, a Paiioral": "The Happy Farmer, a Pastoral",
             "The Line of Beauty, with an Account of Its Occa/ion": "The Line of Beauty, with an Account of its Occasion",
             "Epitaph on Ah Oid-samsoned Fellow": "Epitaph on an Old-fashioned Fellow", "The Thrum": "The Thrush",
             "Contenr, a Lyric Pastoral": "Content, a Lyric Pastoral", "The Parting, a Lyric Pa Floral": "The Parting, a Lyric Pastoral",
             "The Songfler, a Song": "The Songster, a Song", "Pastoral, on the Deftru&ion of a Favourite": "Pastoral, on the Destruction of a Favourite Thicket",
             "Epigram, from a Welfti Proverb": "Epigram, from a Welsh Proverb", "J°ys °f R°ras Life, a Pastoral": "Joys of Rural Life, a Pastoral",
             "Ode, on Converting a Sword Into a Pruninghook": "Ode, on Converting a Sword into a Pruning-hook",
             "Ode on the Mythology of the Ancient": "Ode on the Mythology of the Ancient British Bards",
             "Learned Ignorants, a Song": "The Learned Ignorants, a Song", "Solitude. from the Welsh": "Solitude, from the Welsh",
             "Fragment. from the Welsh": "Fragment, from the Welsh", "Sonnet on Love. from the Welsh": "Sonnet on Love, from the Welsh",
             "The Thunder Storm, from Dafydd Ab Gwilym": "The Thunder Storm, from Dafydd ab Gwilym", "Power or Innocence": "The Power of Innocence",
             "Sonnet, to the Memory of My Mother": "Sonnet, to the Memory of my Mother", "Stoicifm": "Stoicism"}
BREAK_BEFORE = {"Institutional Triades"}


def iolo_parts(units, lo=7000, hi=11500):
    units = [(TITLE_FIX.get(n, n), [("## " + TITLE_FIX.get(p[3:], p[3:])) if p.startswith("## ") else p for p in ps]) for n, ps in units]
    chs, cur, names = [], [], []
    for n, ps in units:
        if cur and ((wc(cur) + wc(ps) > hi and wc(cur) >= lo) or n in BREAK_BEFORE):
            chs.append((names, cur))
            cur, names = [], []
        cur += ps
        names.append(n)
    if cur:
        if chs and wc(cur) < 3000:
            chs[-1] = (chs[-1][0] + names, chs[-1][1] + cur)
        else:
            chs.append((names, cur))
    out = []
    for k, (names, ps) in enumerate(chs, 1):
        first, last = names[0], names[-1]
        pre_en = pre_cy = ""
        if first == "Preface":
            first, pre_en, pre_cy = names[1], "The Preface, and ", "Y Rhagair, a’r cerddi "
        out.append({"id": f"part-{k}", "en": f"{pre_en}{first} to {last}",
                    "cy": f"{pre_cy or 'Cerddi '}o ‘{first}’ hyd ‘{last}’", "english": ps})
    return out


SIKES = [
    ("The fairies of Wales and their kinds", "Tylwyth Teg Cymru a’u mathau", ["Preface", "Book I, chapter I", "Book I, chapter II"]),
    ("Lake fairies, mountain fairies and changelings", "Tylwyth Teg y llynnoedd, y Gwyllion a’r plant newid",
     ["Book I, chapter III", "Book I, chapter IV", "Book I, chapter V"]),
    ("Living with the Tylwyth Teg, and fairy music", "Byw gyda’r Tylwyth Teg, a cherddoriaeth y Tylwyth", ["Book I, chapter VI", "Book I, chapter VII"]),
    ("Fairy rings, fairy gifts and where the fairies came from", "Cylchoedd y Tylwyth Teg, eu rhoddion, ac o ble y daethant",
     ["Book I, chapter VIII", "Book I, chapter IX", "Book I, chapter X", "Book I, chapter XI"]),
    ("Ghosts, haunted houses and hidden treasure", "Ysbrydion, tai lle mae ysbryd, a thrysor cudd", ["Book II, chapter I", "Book II, chapter II"]),
    ("Phantom animals, strange ghosts and familiar spirits", "Anifeiliaid ysbryd, ysbrydion rhyfedd ac ysbrydion cyfarwydd",
     ["Book II, chapter III", "Book II, chapter IV", "Book II, chapter V"]),
    ("The Devil in Wales, and omens of death", "Y Diafol yng Nghymru, ac argoelion angau", ["Book II, chapter VI", "Book II, chapter VII"]),
    ("The tolaeth and the corpse candle", "Y tolaeth a’r gannwyll gorff", ["Book II, chapter VIII", "Book II, chapter IX"]),
    ("Old customs of the year, from New Year to Hallowe’en", "Hen arferion y flwyddyn, o’r Calan hyd Nos Galan Gaeaf",
     ["Book III, chapter I", "Book III, chapter II", "Book III, chapter III"]),
    ("Christmas, courtship and weddings", "Y Nadolig, caru a phriodasau", ["Book III, chapter IV", "Book III, chapter V", "Book III, chapter VI"]),
    ("Death and burial, bells and holy wells", "Marw a chladdu, clychau a ffynhonnau sanctaidd",
     ["Book III, chapter VII", "Book IV, chapter I", "Book IV, chapter II"]),
    ("Stones, storms, treasure and dragons", "Meini, stormydd, trysor a dreigiau", ["Book IV, chapter III", "Book IV, chapter IV", "Book IV, chapter V"]),
]
RHYS_TITLES = {
    "I": ("Undine’s Kymric Sisters", "Chwiorydd Cymreig Undine"), "II": ("The Fairies’ Revenge", "Dial y Tylwyth Teg"),
    "III": ("Fairy Ways and Words", "Ffyrdd a geiriau’r Tylwyth Teg"), "IV": ("Manx Folklore", "Llên gwerin Ynys Manaw"),
    "V": ("The Fenodyree and his Friends", "Y Fenodyree a’i gyfeillion"), "VI": ("The Folklore of the Wells", "Llên gwerin y ffynhonnau"),
    "VII": ("Triumphs of the Water-World", "Buddugoliaethau byd y dyfroedd"), "VIII": ("Welsh Cave Legends", "Chwedlau ogofâu Cymru"),
    "IX": ("Place-Name Stories", "Straeon enwau lleoedd"), "X": ("Difficulties of the Folklorist", "Anawsterau’r casglwr llên gwerin"),
    "XI": ("Folklore Philosophy", "Athroniaeth llên gwerin"), "XII": ("Race in Folklore and Myth", "Hil mewn llên gwerin a chwedl"),
}

if __name__ == "__main__":
    main(*sys.argv[1:4])
