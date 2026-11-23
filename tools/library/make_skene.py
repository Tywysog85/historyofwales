"""Rebuild src/library_texts/four-ancient-books.json from the djvu text of W. F. Skene's The Four Ancient Books of Wales
(Edinburgh: Edmonston and Douglas, 1868).

    python3 tools/library/make_skene.py <fourancientbooks01skenuoft_djvu.txt> <fourancientbooks02skenuoft_djvu.txt>

Volume II prints the Welsh of the four books, each poem headed by its number in its book ("XIX."), then Skene's notes
(left out, as is his long introduction). Volume I prints the English translations in Skene's own order, each headed by
the book and number ("BLACK BOOK OF CAERMARTHEN XIX.", "Text, vol. ii. p. 28."), so the two are paired by those numbers.
The English was made by D. Silvan Evans and Robert Williams (Skene's preface).

The Welsh: running heads, page numbers, the folio and column marks ("Fol. 32, a.", "Col. 577."), footnotes (a line
opening "*" with English in it, and everything below it on the page) and the facsimile plates are dropped. A line that
opens with a word in capitals (the rubricated first word, often mangled by the scan) opens a stanza. A line that opens
in small letters is the end of a long line and is joined to it. In the Book of Taliesin and the Red Book Skene prints w
with a special letter, which the scan reads as O, C, 6, C/, (f or d: `mend_w` puts w back (inside a word always, at the
start of a word when the book's words say so). Then the usual slips (U and Il for ll, li for h, b for h) are mended by
`mend_rare` from make_greal.py and the tables `CY_FIX`/`EN_FIX`.

The English: Skene's line numbers ("10.") and stanza numbers ("IV.") are taken off (a stanza number opens a new
stanza), running heads and section titles dropped, a line in small letters joined to the line before.
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_greal import mend_rare, PAIRS_CY, PAIRS_EN, KEEP_CY, KEEP_EN, roman, to_roman, table  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "src", "library_texts", "four-ancient-books.json")

BOOKS = ("black", "aneirin", "taliesin", "red")
COUNT = {"black": 39, "aneirin": 5, "taliesin": 56, "red": 24}
NAME = {"black": ("The Black Book of Carmarthen", "Llyfr Du Caerfyrddin"), "aneirin": ("The Book of Aneirin", "Llyfr Aneirin"),
        "taliesin": ("The Book of Taliesin", "Llyfr Taliesin"), "red": ("The Red Book of Hergest", "Llyfr Coch Hergest")}

# ---------------------------------------------------------------------------------------------------------------------
# common

JUNK_CH = set("^<>«»{}\\~|@#$%&_=+[]()►©■•„♦*")


def letters_ok(s):
    """Share of tokens that look like words."""
    toks = s.split()
    if not toks:
        return 0
    good = sum(1 for t in toks if re.fullmatch(r"[\"'‘(]?[A-Za-z][A-Za-z'’\-]*[\.,;:!?)\"'’]*", t))
    return good / len(toks)


def canon(t):
    """The value of a Roman number, only when it is written the usual way (XVIL is not 64)."""
    try:
        v = roman(t)
    except Exception:
        return None
    return v if v and to_roman(v) == t else None


def loose_roman(s):
    s = s.strip().strip("•.,:;*' \"-").strip()
    s = s.replace(" ", "")
    if not s or len(s) > 9:
        return None
    t = s.upper().replace("1", "I").replace("Y", "V").replace("T", "I").replace("J", "I").replace("H", "II").replace("U", "II")
    if not re.fullmatch(r"[IVXLCM]+", t):
        return None
    out = []
    for cand in (t, t[:-1] + "I" if t.endswith("L") else None, t[:-1] if t.endswith("L") else None):
        if cand and canon(cand):
            out.append(canon(cand))
    return out


def is_roman_line(s):
    s = s.strip()
    return bool(s) and bool(re.fullmatch(r"\W{0,3}\s*[IVXLCivxlcmeHTJ1]{1,8}\s*[\.,:]?\s*\*?\s*", s))


# ---------------------------------------------------------------------------------------------------------------------
# the Welsh (volume II)

RUN_CY = re.compile(r"(BOOK|ROOK|BOOIv)\s+O[FKP]|CAERMA|ANEU\w+\.|TALIESSIN\.\s*\d|HERGEST\.|HEKGEST", re.I)
EN_WORDS = re.compile(r"\b(the|is|this|This|What|of|and|written|poem|MS|Seems|word|line|follows|same|handwriting|margin|leaf)\b")


def drop_cap(tok):
    """The first word of a stanza, its rubricated capital mangled by the scan ('^►^EEDYF', ']^]@reuduid', 'J^^evs')."""
    if not any(ch in JUNK_CH or ch in "!?;:," for ch in tok[:-1]) and not re.match(r"[\W\d]", tok):
        return tok, False
    m = re.fullmatch(r"([A-HK-Z])[\^_~]+([a-z][a-z'’]*[\.,;:]?)", tok)
    if m:                          # a stray mark inside a word ('K^inuedauc')
        return m.group(1) + m.group(2), False
    m = re.search(r"[A-Za-z][A-Za-z'’]*[\.,;:]?$", tok)
    return (m.group(0) if m else ""), True


FOLIO = re.compile(r"^((F|I'|l)[a-z]{1,2}[\.\-»]?\s*|C[o0][li1]\.?\s*)?(((\d[\dIilO\)]*|[IiOl]\d[\d\)]*)[\)\.,\-]*|[abhl1]\s*[\.,]|[IlL]\.\.|[,\.])\s*)+")


def strip_folio(s):
    """The folio or column mark at the head of a line ('Fol. 32, a.', 'Col. 1036.', and the scan's 'I'oi- 15. a.')."""
    m = FOLIO.match(s)
    if m and (re.search(r"\d", m.group(0)) or re.match(r"(F|I')[a-z]{1,2}[\.\-»]", s)) and m.end() < len(s):
        return s[m.end():].lstrip(" ,.;:'")
    if re.match(r"^[bh]\.\s+\S", s):
        return s[3:]
    return s


def clean_cy_lines(lines):
    """Page lines of a run of the Welsh to (line, starts_stanza) pairs; junk, notes and heads dropped."""
    out, in_note = [], False
    for raw in lines:
        s = re.sub(r"\s+", " ", raw).strip()
        if not s:
            continue
        if RUN_CY.search(s) and sum(c.isupper() for c in s) > 0.5 * sum(c.isalpha() for c in s):
            in_note = False
            continue
        if in_note:
            continue
        if re.match(r"^[*†‡]\s*\S", s) and len(EN_WORDS.findall(s)) >= 2:
            in_note = True
            continue
        if re.fullmatch(r"[\W\d\s]*\d[\W\d\s]*|[^\w]{1,6}|[A-Za-z]\W?|[a-zA-Z]{1,2}\s*[\d\W]*", s):
            continue
        # the folio / column mark
        if FOLIO.fullmatch(s.strip() + " ") and re.search(r"\d", s):
            continue          # a folio mark on a line of its own
        s = strip_folio(s)
        s = re.sub(r"\s+[\*\^•■]\s*$|\s+[\^•]\s+", " ", s).strip()
        s = re.sub(r"^[\*\^•■]\s+", "", s)
        if not s:
            continue
        s = re.sub(r"\(f|C/|\(;", "w", s)          # Skene's w, read as (f or C/, before the drop-capital test sees a mark
        toks = s.split()
        first, cap = drop_cap(toks[0])
        rest = toks[1:]
        test = " ".join(([first] if first else []) + rest)
        if len(rest) >= 2 and letters_ok(test) < 0.6:
            continue          # the facsimile plates
        if not test:
            continue
        caps = bool(first) and len(first.rstrip(".,;:")) >= 2 and first.rstrip(".,;:").isupper()
        if not caps and len(rest) and first in ("Y", "E", "A", "I", "O") and len(rest[0].rstrip(".,;:")) >= 2 and rest[0].rstrip(".,;:").isupper():
            caps = True
        words = test.split()
        if (len(words) >= 3 and sum(1 for w in words if w.strip(".,;:").isupper() and len(w.strip(".,;:")) > 1) >= 0.6 * len(words)
                or (out and out[-1][0] == "RUBRIC" and len(words) <= 2 and test.isupper())):
            out.append(("RUBRIC", test))
            continue
        if len(words) == 1 and re.fullmatch(r"[A-Za-z]{4,}\.?", words[0]) and (words[0].isupper() or words[0].lower().rstrip(".") in SPEAKERS):
            out.append(("SPEAKER", words[0].rstrip(".").capitalize()))
            continue
        out.append(("NEW" if (cap or caps) else "LINE", test))
    return out


SPEAKERS = {"taliessin", "talyessin", "taliesson", "myrtin", "mirtin", "myrdin", "gwendyd", "gwyn", "gwydneu", "gwydneu",
            "ugnach", "ysgolan", "llywelyn", "gwrnerth", "arthur", "kei", "glewlwyd", "elphin", "gwendyd.", "myrddin"}


def fix_caps_word(w):
    """The rubricated first word, printed in capitals: put in ordinary letters."""
    core = w.rstrip(".,;:")
    if len(core) >= 2 and core.isupper():
        return core[0] + core[1:].lower() + w[len(core):]
    return w


def poem_cy(items):
    """(kind, line) items of one poem to its title (or None) and paragraphs (stanzas with line breaks)."""
    stanzas, cur = [], []
    for i, (kind, s) in enumerate(items):
        if kind == "RUBRIC":
            # a rubric of the manuscript, printed in capitals: one paragraph in ordinary letters
            if cur:
                stanzas.append(cur)
                cur = []
            if i and items[i - 1][0] == "RUBRIC":
                stanzas[-1][0] += " " + s.lower()
            else:
                stanzas.append([s[0] + s[1:].lower()])
            continue
        if kind == "SPEAKER":
            if cur:
                stanzas.append(cur)
            cur = [s + ":"]
            continue
        toks = s.split()
        if kind == "NEW":
            toks[0] = fix_caps_word(toks[0])
            if len(toks) > 1 and toks[0] in ("Y", "E", "A", "I", "O"):
                toks[1] = toks[1].lower()
            s = " ".join(toks)
            if cur and not (len(cur) == 1 and cur[0].endswith(":")):
                stanzas.append(cur)
                cur = []
            cur.append(s)
        elif cur and re.match(r"[a-z]", s) and not re.match(r"(ac?|ar|o|y|yr|ny|na|ni|nid|nyt|neu|pan|yn|yg|ym|in|ir|oe|ae)\b", s):
            cur[-1] += " " + s
        else:
            cur.append(s)
    if cur:
        stanzas.append(cur)
    return ["\n".join(st) for st in stanzas if st]


def mend_w(text, vocab):
    """Skene's w in the Book of Taliesin and the Red Book, which the scan reads as O, C, 6, C/, (f, Cl, Ci, d."""
    t = re.sub(r"C/|\(f|\(;|Cl(?=[a-z])|Ci(?=y)|CJ", "w", text)
    t = re.sub(r"(?<=[a-z])[OC6GQ0](?=[a-z])|(?<=[a-z])[OC6Q0]\b", "w", t)
    t = re.sub(r"\b6(?=[a-z])", "w", t)
    t = re.sub(r"\b([PGKTDpgktd])[OC](?=[aeiouy])", r"\1w", t)                # POy, GOae
    t = re.sub(r"\b([GPKTgpkt])d(?=[aeiouylr])", r"\1w", t)                   # gdr, pdy, Gdlat: never Welsh

    def initial(m):
        w = m.group(0)
        if w[0] not in "OC":
            return w
        alt = "w" + w[1:]
        if w[1:2] == "y":
            return alt
        if vocab[alt.lower()] >= 3 and vocab[alt.lower()] > 3 * vocab[w.lower()]:
            return alt
        return w
    t = re.sub(r"\b[OC][a-z]+", initial, t)
    # a w at the head of a line or sentence keeps its capital
    t = re.sub(r"(^|\n|[\.:;!?] )w", lambda m: m.group(1) + "W", t)
    return t


def mend_r(t, vocab):
    """The scan reads a capital R as E ('Eac gereint', 'Eys undant'): a word so read becomes the R word when the book
    has that far more often."""
    def f(m):
        w = m.group(0)
        alt = "r" + w[1:].lower()
        if w[1:2] in "yu" and vocab[alt] >= 1 and vocab[w.lower()] <= 2:
            return "R" + w[1:]              # Ey-, Eu- open no Welsh word in these books (Eyderch, Eun for Ryderch, Run)
        return "R" + w[1:] if vocab[alt] >= 3 and vocab[alt] > 3 * vocab[w.lower()] else w
    return re.sub(r"\bE[a-z]+", f, t)


def sure_cy(t):
    t = re.sub(r"(?m)^(\S{0,6}\s+)?\d{1,4}\s*[\.,]\s*([abl1]\s*[\.,]\s*)?(?=\S)", "", t)   # folio marks the first pass missed
    t = re.sub(r"(?m)^(?!## )[^\w\n]+\s*(?=\w)", "", t)                                      # specks at the head of a line
    t = t.replace("’", "'").replace("ſ", "s")
    t = re.sub(r"\bU(?=[aeiouwy][a-z])", "ll", t)
    t = re.sub(r"(?<=[a-z])U(?=[a-z])", "ll", t)
    t = re.sub(r"\bIl(?=[aeiouwy])", "ll", t)
    t = re.sub(r"\bLl(?=[A-Z])", "Ll", t)
    t = re.sub(r"(?<=[a-z])[fi]F|(?<=[a-z])F(?=[a-z])", "ff", t)
    t = re.sub(r"(?<=[a-z])I(?=[a-z])", "l", t)
    t = re.sub(r"(?<=[a-z])1(?=[a-z])", "l", t)
    t = re.sub(r"(?<=[a-z])0(?=[a-z])", "o", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    t = re.sub(r"[\^•■„♦►©_]", "", t)
    t = re.sub(r" {2,}", " ", t)
    return t


# the Welsh of each book: (first line that is text, the line where the book ends); found by the words of the scan
def book_ranges(raw):
    def find(pat, start=0):
        rx = re.compile(pat)
        return next(i for i in range(start, len(raw)) if rx.search(raw[i]))
    bb0 = find(r"^\s*Fol\.\s*1\.\s*a\.", find(r"MS\.\s+OF\s+THE\s+12th"))
    an_head = find(r"^\s*THE\s+BOOK\s+OF\s+ANEU\w+\.\s*$")
    an0 = find(r"^\s*hwn\s+yw\s+e\s+gododin", an_head)
    tal_head = find(r"^\s*THE\s+BOOK\s+OF\s+TALIESSIN\.\s*$")
    tal0 = find(r"^\s*Fol\.\s*1\.\s*a\.", tal_head)
    red_head = find(r"^\s*THE\s+RED\s+BOOK\s+OF\s+HE\w+\.\s*$")
    red0 = find(r"^\s*I\.\s*$", red_head)
    notes = find(r"^\s*NOTES\s+AND\s+ILLUSTRATIONS\s*$")
    bb1 = max(i for i in range(an_head - 8, an_head) if re.match(r"^\s*III\.\s*$", raw[i]))
    tal1 = max(i for i in range(tal_head - 8, tal_head) if re.match(r"^\s*IV\.\s*$", raw[i]))
    return {"black": (bb0, bb1), "aneirin": (an0, tal1 - 1), "taliesin": (tal0, red_head - 1), "red": (red0, notes)}


# heads the scan lost or misread, by the words of the line: (book, number, pattern)
FORCE_HEAD = [("black", 25, r"^\s*i\s+XXV\.\s*$", None), ("black", 31, r"^\s*XXXII\.\s*$", 0), ("taliesin", 5, r"^\s*Foi\.\s*4\.\s*1,\.\s*J\^EUS", None),
              ("red", 3, r"^\s*III\.\*\s*$", None)]
# the four pieces after the Gododin: their rubrics (the line that opens each)
ANEIRIN_CUTS = [(2, r"Eman\s+edechreu\s+Gorchan"), (3, r"^\s*Ac\s+E\s+VELLY\s+E\s+TERVYNA\.\s+WEITHYON"),
                (4, r"^\s*E\s+VELLY\s+E\s+TERVYNA\s+GARCHAN"), (5, r"^\s*\*CaNU\s+VN\s+CANIAWC")]


def split_poems(raw, book, a, b):
    """{number: [lines]} for one book."""
    lines = raw[a:b]
    out, n, cur = {}, 0, None
    if book == "aneirin":
        n, cur = 1, []
        out[1] = cur
        for ln in lines:
            hit = next((k for k, p in ANEIRIN_CUTS if re.search(p, ln)), None)
            if hit:
                n, cur = hit, []
                out[n] = cur
            cur.append(ln)
        return out
    if book in ("black", "taliesin"):
        n, cur = 1, []
        out[1] = cur
    forced = {}
    for bk, num, pat, _ in FORCE_HEAD:
        if bk == book:
            for i, ln in enumerate(lines):
                if re.search(pat, ln) and (num > n):
                    forced[i] = num
                    break
    for i, ln in enumerate(lines):
        v = None
        if i in forced:
            v = forced[i]
        elif is_roman_line(ln):
            vals = loose_roman(ln) or []
            v = next((x for x in vals if n < x <= n + 2), None)
        if v:
            n, cur = v, []
            out[n] = cur
            if i in forced and book == "taliesin":
                cur.append(ln)
            continue
        if cur is not None:
            cur.append(ln)
    return out



# ---------------------------------------------------------------------------------------------------------------------
# the English (volume I)

HEAD_EN = re.compile(r"^\s*(black\s+book\s+of\s+\w+|book\s+of\s+(?:ta\.?liessin|aneu\w*)|red\s+book\s+of\s+\w+)\s+([IVXLCivxlcHE1 ]+)[\.,]?\s*\S?\s*$", re.I)


def which_book(s):
    s = s.lower()
    return "black" if "black" in s else "red" if "red" in s else "aneirin" if "ane" in s else "taliesin"


def en_value(numtxt):
    t = numtxt.replace(" ", "").upper().replace("H", "II").replace("E", "I").replace("1", "I")
    for cand in (t, t[:-1] + "I" if t.endswith("L") else t, t[:-1] if t.endswith("L") else t):
        if canon(cand):
            return canon(cand)
    return None


FIX_EN_HEAD = {}   # line number -> (book, n) for a head the scan misread


def english_poems(raw):
    """{(book, n): (title, [lines])}"""
    start = next(i for i, l in enumerate(raw) if re.match(r"^\s*TRANSLATION\s+OF\s+THE\s+POEMS", l))
    end = next(i for i, l in enumerate(raw) if re.match(r"^\s*END\s+OF\s+VOLUME", l))
    texts = [i for i in range(start, end) if re.match(r"^\s*Text,?\s+\S{2,4}[\.,]?\s+[iI1l]", raw[i])]
    # group: each poem has one or two (heading, Text) pairs
    poems = []
    for ti in texts:
        h = next(j for j in range(ti - 1, ti - 4, -1) if HEAD_EN.match(raw[j]))
        m = HEAD_EN.match(raw[h])
        key = (which_book(m.group(1)), en_value(m.group(2)))
        if poems and ti - poems[-1]["text"] <= 5:
            poems[-1]["keys"].append(key)
            poems[-1]["text"] = ti
            continue
        poems.append(dict(keys=[key], head=h, text=ti))
    # the header block of each poem: back from its first heading to its number line (and the title between)
    for p in poems:
        h = p["head"]
        top = h
        for j in range(h - 1, h - 9, -1):
            if is_roman_line(raw[j]):
                top = j
                break
        p["top"] = top
        p["title"] = " ".join(re.sub(r"\s+", " ", raw[j]).strip() for j in range(top + 1, h) if raw[j].strip())
    out = {}
    for k, p in enumerate(poems):
        stop = poems[k + 1]["top"] if k + 1 < len(poems) else end
        body = raw[p["text"] + 1:stop]
        for key in p["keys"]:
            out[key] = (p["title"], body)
    return out


RUN_EN = re.compile(r"^\s*\d*\s*\W?\s*[A-Z][A-Z ,\.'’-]{8,}\s*\d*\s*\.?\s*$")


def poem_en(lines):
    stanzas, cur = [], []
    for raw in lines:
        s = re.sub(r"\s+", " ", raw).strip()
        if not s:
            continue
        if re.fullmatch(r"[A-Z][A-Za-z]{2,}\.?", s) and s.rstrip(".").isupper() and not is_roman_line(s):
            if cur:
                stanzas.append(cur)
            cur = [s.rstrip(".").capitalize() + ":"]
            continue
        letters = [c for c in s if c.isalpha()]
        if letters and sum(c.isupper() for c in letters) > 0.8 * len(letters) and len(s.split()) >= 2 and not re.match(r"^[IVXL]+\.\s+\S", s):
            continue            # running heads, section titles
        if RUN_EN.match(s) or re.fullmatch(r"[\W\d\s]+|[A-Za-z]\W?|[A-Za-z]{1,2}\W*\d*", s) or is_roman_line(s):
            continue
        s = re.sub(r"^\d{1,3}\s*[\.,]?\s+(?=\S)", "", s)                 # line numbers
        new = False
        m = (re.match(r"^[\.,•]?\s*([IVXLC]{1,7}|[IVXL]{1,6}[lI1])\s*[\.,]\s*(?=\S)", s)
             or re.match(r"^[\.,•]?\s*([ivxlIVXL]{2,7}[lL1I]?)\s*[\.,]?\s+(?=[A-Z])", s))
        if m and loose_roman(m.group(1)) and not re.match(r"I\s", s):
            s, new = s[m.end():], True
        s = s.lstrip("*•■ ").strip()
        if not s:
            continue
        if new and cur and not (len(cur) == 1 and cur[0].endswith(":")):
            stanzas.append(cur)
            cur = []
        m = re.search(r"(?<=[\.;:!?] )([ivxl]{1,6}[lL])\.?\s+(?=[A-Z])", s)      # a stanza number inside the line
        if m and loose_roman(m.group(1)):
            s1, s = s[:m.start()].strip(), s[m.end():]
            if cur and not new and re.match(r"[a-z]", s1):
                cur[-1] += " " + s1
            else:
                cur.append(s1)
            stanzas.append(cur)
            cur, new = [], True
        if cur and not new and re.match(r"[a-z]", s):
            cur[-1] += " " + s
        else:
            cur.append(s)
    if cur:
        stanzas.append(cur)
    return ["\n".join(st) for st in stanzas]


def sure_en(t):
    t = re.sub(r"[\^•■„♦►©_]", "", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    t = re.sub(r"(?<=[a-z])0(?=[a-z])", "o", t)
    t = re.sub(r"(?<=[a-z])1(?=[a-z])", "l", t)
    t = re.sub(r"\bUw", "Llw", t)
    t = re.sub(r"\btlie\b", "the", t)
    t = re.sub(r"\s:\s?[-—]+", ":—", t)
    t = re.sub(r" {2,}", " ", t)
    return t


PAIRS_EN2 = PAIRS_EN + [("E", "R"), ("Eh", "Rh"), ("li", "h"), ("U", "ll"), ("H", "ll"), ("ii", "n"), ("m", "rn")]


# ---------------------------------------------------------------------------------------------------------------------
# fixes by hand

CY_FIX = {"truaii": "truan", "Ebetev": "Y betev", "EBETEV": "Y betev", "cbivrid": "chivrid", "gvitwaL": "gvitwal",
          "ymtiaL": "ymtial", "atlireis": "athreis", "syllwcli": "syllwch", "werydrc": "werydre", "L16cb": "Llwch",
          "galclmynyd": "galchvynyd", "delieubarth": "deheubarth", "Hum": "llum", "Han": "llan", "icget": "reget"}
# refrains whose rubricated first letter the scan lost in stanza after stanza (regex: right), per book
REFRAIN = {"black": [(r"\b(?:BiOIAN|feiOIAN|lAN|Ian) a parchellan", "Oian a parchellan"), (r"\b(?:Cr ALLEN|Cwallen|Lwallen|Lf ALLEN|Lfallen) peren", "Afallen peren"),
                     (r"\b(?:Twin|Win) y bid", "Gwin y bid"), (r"\bEdu[iy]eeaue", "Arduireaue"), (r"\bBiev y bet", "Piev y bet"),
                     (r"\bEbeteu\b", "Y beteu"), (r"\bEbet\b", "Y bet"), (r"\bTHAKKIVEIPt ar pennic", "Yth arkiveir ar pennic"),
                     (r"\bJsendith nautoryw", "Bendith nautoryw"), (r"(?m)^inuedauc diffrint", "Kinuedauc diffrint")],
           "aneirin": [(r"\b(?:SfWYE|Twye|St WE|Wye) a\b", "Gwyr a"), (r"\b(?:KLyWYEEIN|Ywyeein|LyWYEEIN)\b", "Kywyrein"),
                       (r"\bWin[vy]eith a medwei(?:th|tli)|\bWinveith a medveith", "Gwinveith a medveith"),
                       (r"\b(?:Rdyledawc|CrDYLEDAWC|Ledyledawc)\b", "Dyledawc"), (r"\b(?:Lm|tM) drynni", "Am drynni"),
                       (r"\bIsgynnwys\b", "Disgynnwys"), (r"\biiYNAWC gododin", "Mynawc gododin"), (r"\bTf gwrthodes", "Ef gwrthodes"), (r"(?m)^ogyt y neithyawr", "Nogyt y neithyawr")],
           "taliesin": [(r"(?m)^N wir dymbi", "Yn wir dymbi")],
           "red": [(r"(?m)^(?:jy|PCry|Vdj|Ptjy|POy|PCy) wledych", "Pwy wledych")]}
EN_FIX = {"woK": "wolf", "MyseK": "Myself", "difi&culty": "difficulty", "difl&culties": "difficulties", "Gwmerth": "Gwrnerth", "Piyderi": "Pryderi", "Eetuming": "Returning", "Ehydderch": "Rhydderch",
          "Eeged": "Rheged", "Eoman": "Roman", "Euler": "Ruler", "Eed": "Red", "wUl": "will", "wiQ": "will"}


def _f(table, rows):
    for book, n, *pairs in rows:
        table[(book, n)] = list(zip(pairs[::2], pairs[1::2]))
    return table


# (book, n, wrong, right, ...): the first words of a poem, whose rubricated capital the scan cannot read, put right
# from Skene's own words elsewhere and from the index of first lines in J. Gwenogvryn Evans's Black Book (1906)
FIRST_CY = _f({}, [
    ("black", 1, "iOR truan", "Mor truan"), ("black", 2, "reuduid", "Breuduid"), ("black", 3, "evs ren", "Devs ren"),
    ("black", 4, "IKiERVIT", "Hervit"), ("black", 5, "Yvaenad", "Kyvaenad"), ("black", 6, "QTnEID", "Eneid"),
    ("black", 7, "Ac im adneirmi", "Nac im adneirmi"), ("black", 8, "Jp3EI an reith", "Tri anreith"),
    ("black", 9, "Oli duu", "Moli duu"), ("black", 10, "Ogonedauc", "Gogonedauc"),
    ("black", 12, "Nenu domni", "In enu domni"), ("black", 13, "Iseenhin", "Brenhin"),
    ("black", 17, "Cjallen", "Afallen"),
    ("black", 19, "Setev", "Y betev"), ("black", 20, "Tanteeghis", "Can treghis"), ("black", 21, "Eb coffav", "Heb coffav"),
    ("black", 22, "lAC gereint", "Rac gereint"), ("black", 23, "Uv in", "Duv in"),
    ("black", 24, "Ssuynaw", "Assuynaw"), ("black", 25, "SrA vom", "Tra vom"), ("black", 26, "V dy", "Du dy"),
    ("black", 27, "Yntaw geir", "Kyntaw geir"), ("black", 28, "TVLEDIC", "Gvledic"), ("black", 29, "Endith", "Bendith"),
    ("black", 30, "JSCYM awel llum", "Llym awel llum"), ("black", 31, "A gur yv", "Pa gur yv"), ("black", 32, "tlVleinoeth", "Meinoeth"),
    ("black", 33, "IIEIaRV", "Tarv"), ("black", 34, "IyD karhwine", "Kyd karhwiue"), ("black", 35, "Akchauc agirch", "Marchauc a girch"),
    ("black", 36, "rODUEYW", "Goduryw"), ("black", 37, "MLyWARCHAW", "Kywarchaw"), ("black", 38, "Eithenhin", "Seithenhin"),
    ("black", 39, "Ec yd gan", "Tec yd gan"),
    ("aneirin", 1, "hwn yw", "Hwn yw", "Eedyf gwr", "Gredyf gwr"), ("aneirin", 2, "Leyf angk", "Aryf angk"), ("aneirin", 3, "Y phell", "Ny phell"),
    ("aneirin", 4, "Ei mi brytwn", "Pei mi brytwn"),
    ("taliesin", 2, "Echaf wedi", "Archaf wedi"), ("taliesin", 4, "TUYJSr rin", "Atwyn rin"), ("taliesin", 5, "Eus duw", "Deus duw"),
    ("taliesin", 6, "Ygogan", "Dygogan"), ("taliesin", 7, "Akd yman", "Bard yman"), ("taliesin", 8, "Tjm yn", "Bum yn"),
    ("taliesin", 9, "yFAECHAF", "Archaf"), ("taliesin", 10, "j difPerth ne%", "Duw differth nef"),
    ("taliesin", 11, "t N end gwedic", "Yn enw gwledic"), ("taliesin", 12, "JSk.ENNADEU", "Kennadeu"),
    ("taliesin", 13, "ydwyf merweryd", "Mydwyf merweryd"), ("taliesin", 14, "Olychafi", "Golychafi"),
    ("taliesin", 15, "Reith awdyl", "Areith awdyl"), ("taliesin", 16, "En rymawryr", "Ren rymawryr"),
    ("taliesin", 17, "Echymic", "Dechymic"), ("taliesin", 18, "k;K.YCHWEDYL", "Kychwedyl"), ("taliesin", 19, "Olychaf", "Golychaf"),
    ("taliesin", 21, "LeCHAF", "Archaf"), ("taliesin", 22, "rrREI", "Ebrei"), ("taliesin", 23, "Garwyn. m. broch.\n\nYnan", "Kynan"),
    ("taliesin", 24, "pop aduer", "O pop aduer"), ("taliesin", 25, "IplOKEIT", "Torrit"),
    ("taliesin", 27, "iJR clawr", "Ar clawr"), ("taliesin", 28, "Yfedaf na chiadr", "Ryfedaf na chiawr"), ("taliesin", 29, "Ld dud", "A duw"),
    ("taliesin", 30, "Olychaf", "Golychaf"), ("taliesin", 31, "rYKE gwyr", "Arwyre gwyr"), ("taliesin", 32, "Eyen yi-", "Vryen yr"),
    ("taliesin", 33, "GGOKrrOWYS", "Gorffowys"), ("taliesin", 34, "jLK vn", "Ar vn"),
    ("taliesin", 35, "Of BORE", "Y bore"), ("taliesin", 36, "rdwyre", "Ardwyre"),
    ("taliesin", 37, "rG gwrhyt", "Yg gwrhyt"), ("taliesin", 38, "fN enw", "Yn enw"), ("taliesin", 40, "Mchoeles", "Dymchoeles"),
    ("taliesin", 41, "JSLPiADAdc", "Madawc"), ("taliesin", 43, "Tal. ae cant.\n\nN duw", "Vn duw"), ("taliesin", 44, "fNEIT", "Eneit"),
    ("taliesin", 45, "fCHEYS", "Echrys"), ("taliesin", 46, "Jydwyf", "Mydwyf"), ("taliesin", 47, "Ygogan", "Dygogan"),
    ("taliesin", 48, "JSlEJJ vi", "Neu vi"), ("taliesin", 49, "Kjein", "Kein"), ("taliesin", 50, "ydyrchafwy", "Dydyrchafwy"),
    ("taliesin", 51, "Mrindawt", "Trindawt"), ("taliesin", 52, "JKIaTHYL", "Kathyl"), ("taliesin", 53, "N wir", "Yn wir"),
    ("taliesin", 54, "fN enw", "Yn enw"), ("taliesin", 55, "tVOLYCHAF", "Golychaf"), ("taliesin", 56, "Rin geneis", "Kein geneis"),
    ("red", 1, "Euthum", "Deuthum"), ("red", 2, "Twk a leueir yn j", "Gwr a leueir yn y"), ("red", 4, "flEY mynyd", "Eiry mynyd"),
    ("red", 5, "J IT goch", "Bit goch"), ("red", 6, "Nawt gwynt", "Gnawt gwynt"), ("red", 7, "JALANGAEAF", "Kalangaeaf"),
    ("red", 8, "aglawc", "Baglawc"), ("red", 9, "10EWYN", "Gorwyn"), ("red", 10, "Oeeiste", "Goreiste"),
    ("red", 11, "Ynn bum", "Kynn bum"), ("red", 13, "Aenwynn", "Maenwynn"), ("red", 16, "jefwch", "Sefwch"),
    ("red", 18, "Al rot", "Mal rot"), ("red", 20, "Jsclynghes", "Llynghes"), ("red", 21, "TeIST iessnllwyr", "Crist iessu llwyr"),
    ("red", 22, "EiOE j3 gvael", "Mor yw gvael"), ("red", 23, "Kif gyuarch", "Prif gyuarch"),
])
FIRST_EN = _f({}, [
    ("black", 1, "I ].0W sad", "How sad"), ("black", 2, "JL DREAM", "A dream"), ("black", 3, "3» OD supreme", "God supreme"),
    ("black", 4, "CCC0EDING", "According"), ("black", 5, ",L SKILFUL", "A skilful"), ("black", 6, "JOUL", "Soul"),
    ("black", 7, "JMlT us", "Let us"), ("black", 8, "JUhE three", "The three"), ("black", 9, "JET God", "Let God"),
    ("black", 10, "jE|>.AIL", "Hail"), ("black", 11, "Jfc WILL", "I will"), ("black", 12, "N the name", "In the name"),
    ("black", 13, "JHEEE is", "There is"), ("black", 14, "3fc WILL pray", "I will pray"), ("black", 15, "lg>INAS MAON", "Dinas Maon"),
    ("black", 16, "JLESSED", "Blessed"), ("black", 17, "J» WrEET", "Sweet"), ("black", 18, "JISTEN", "Listen"),
    ("black", 19, "JHE graves", "The graves"), ("black", 20, "L jEiOW gone", "Now gone"), ("black", 21, "JOT to call", "Not to call"),
    ("black", 22, "]EFOEE Geraint", "Before Geraint"), ("black", 25, "Ji-S long", "As long"), ("black", 26, "J LACK thy", "Black thy"),
    ("black", 27, "L IWKE first", "The first"), ("black", 29, ",L BLESSING", "A blessing"), ("black", 30, "!KjEEN is", "Keen is"),
    ("black", 31, "~5HAT man", "What man"), ("black", 32, ")!N\" a fine", "On a fine"), ("black", 33, "I- JL BULL", "A bull"),
    ("black", 34, "IEIhOUGH I", "Though I"), ("black", 35, "ff HOESEMAN", "A horseman"), ("black", 38, "JEITHENHIN", "Seithenhin"),
    ("black", 39, "JWEETLY", "Sweetly"),
    ("aneirin", 1, "(StY manly", "Of manly"), ("aneirin", 2, "JElHEY assemble", "They assemble"), ("aneirin", 3, "JIfIHE apple", "The apple"),
    ("aneirin", 4, "EEE I to praise", "Were I to praise"),
    ("taliesin", 1, "Ji PEIMITlVE", "A primitive"), ("taliesin", 2, "2 WILL offer", "I will offer"), ("taliesin", 3, "][EDITATING", "Meditating"),
    ("taliesin", 4, ".L PLEASANT", "A pleasant"), ("taliesin", 5, "< GOD", "O God"), ("taliesin", 6, "JEIHE Awen", "The Awen"),
    ("taliesin", 7, ",i BAED", "A bard"), ("taliesin", 8, "3l£ HAVE been", "I have been"), ("taliesin", 9, "WILL address", "I will address"),
    ("taliesin", 10, "3 OD preserve", "God preserve"), ("taliesin", 11, "3In the name", "In the name"), ("taliesin", 12, "IESSENGEKS", "Messengers"),
    ("taliesin", 13, "W AM the", "I am the"), ("taliesin", 14, "2t WILL adore", "I will adore"), ("taliesin", 15, "JpflHE declaration", "The declaration"),
    ("taliesin", 16, "JOVEEEIGN", "Sovereign"), ("taliesin", 17, "UESS who", "Guess who"), ("taliesin", 18, "Ji. rumour", "A rumour"),
    ("taliesin", 19, "WILL adore", "I will adore"), ("taliesin", 20, "EIhE qualities", "The qualities"), ("taliesin", 21, "3fc WILL pray", "I will pray"),
    ("taliesin", 22, "JltlHE Hebrews", "The Hebrews"), ("taliesin", 23, "@'YNAN", "Cynan"), ("taliesin", 24, "B\\EOM every", "From every"),
    ("taliesin", 25, "T broke out", "It broke out"), ("taliesin", 26, "JE was dexterous", "He was dexterous"), ("taliesin", 27, "i'N the face", "On the face"),
    ("taliesin", 28, "W WONDER", "I wonder"), ("taliesin", 29, "JLND God", "And God"), ("taliesin", 30, "t WILL praise", "I will praise"),
    ("taliesin", 31, "71 HE men", "The men"), ("taliesin", 32, "'imEIEN", "Urien"), ("taliesin", 33, "3N rest", "In rest"),
    ("taliesin", 34, "N one year", "In one year"), ("taliesin", 35, "2l£N the morning", "In the morning"), ("taliesin", 36, "]XTOL", "Extol"),
    ("taliesin", 37, "SliN manliness", "In manliness"), ("taliesin", 38, "3I£N the name", "In the name"), ("taliesin", 39, "JMHE lion", "The lion"),
    ("taliesin", 40, "~5EEE changed", "He changed"), ("taliesin", 41, "liADAWG", "Madawg"), ("taliesin", 42, "JPHHY large", "The large"),
    ("taliesin", 43, "CNE God", "One God"), ("taliesin", 44, "JpllIE soul", "The soul"), ("taliesin", 45, "ISTURBED", "Disturbed"),
    ("taliesin", 46, "BE am Taliesin", "I am Taliesin"), ("taliesin", 47, "IIIIHE Awen", "The Awen"), ("taliesin", 48, "..LM I not", "Am I not"),
    ("taliesin", 49, "Mi BEIGHT", "Bright"), ("taliesin", 50, "jmlAY God", "May God"), ("taliesin", 51, "J|[HE eternal", "The eternal"),
    ("taliesin", 52, "JIpIHE best", "The best"), ("taliesin", 53, "JMEULY", "Truly"), ("taliesin", 54, "3fcN the name", "In the name"),
    ("taliesin", 55, "WILL adore", "I will adore"), ("taliesin", 56, "JplHE beautiful", "The beautiful"),
    ("red", 1, "L 2IE have come", "I have come"), ("red", 2, "JltlHE man", "The man"), ("red", 4, "5il?ilOUNTAIN", "Mountain"),
    ("red", 5, "JET the cock's", "Let the cock's"), ("red", 6, "'IStSUAL", "Usual"), ("red", 7, "JplHE Calends", "The Calends"),
    ("red", 8, "JNTANGLING", "Entangling"), ("red", 9, "]] EIGHT", "Bright"), ("red", 10, "j> ITTING", "Sitting"),
    ("red", 11, "WAS formerly", "I was formerly"), ("red", 12, "IET the furious", "Let the furious"), ("red", 13, "i§AENWYN", "Maenwyn"),
    ("red", 16, "JTAND forth", "Stand forth"), ("red", 17, "3K HAVE freely", "I have freely"), ("red", 18, "JIKE a wheel", "Like a wheel"),
    ("red", 19, "J®> OON", "Soon"), ("red", 20, "IHE fleet", "The fleet"), ("red", 21, "f HEIST JESUS!", "Christ Jesus!"),
    ("red", 22, "JlOW miserable", "How miserable"), ("red", 23, "Ji PEIMITlVE", "A primitive"), ("red", 24, "rlftHE wealth", "The wealth"),
])

# the Welsh titles printed in volume II (in Skene's spelling), and the English titles of volume I put right
TITLE_CY = {("black", 19): "Englynnionn y Bedev", ("black", 20): "Kygogion. Elaeth ae cant", ("black", 21): "Elaeth a gant",
            ("black", 22): "Gereint fil Erbin", ("black", 36): "Marunad Madauc mab Maredut", ("black", 37): "Marunad Madauc fil Maredut",
            ("black", 39): "Enwev meibon Llywarch Hen",
            ("aneirin", 1): "Y Gododin", ("aneirin", 2): "Gorchan Tutvwlch", ("aneirin", 3): "Gwarchan Adebon",
            ("aneirin", 4): "Gorchan Kynvelyn", ("aneirin", 5): "Gwarchan Maelderw",
            ("taliesin", 2): "Marwnat y Vil Veib", ("taliesin", 3): "Buarth Beird", ("taliesin", 4): "Aduvyneu Taliessin",
            ("taliesin", 6): "Arymes Prydein Vawr", ("taliesin", 7): "Angar Kyfyndawt", ("taliesin", 8): "Kat Godeu",
            ("taliesin", 9): "Mab Gyfreu Taliessin", ("taliesin", 10): "Daronwy", ("taliesin", 12): "Glaswawt Taliessin",
            ("taliesin", 13): "Kadeir Taliessin", ("taliesin", 15): "Kadeir Teyrnon", ("taliesin", 16): "Kadeir Kerrituen",
            ("taliesin", 17): "Kanu y Gwynt", ("taliesin", 19): "Kanu y Med", ("taliesin", 20): "Kanu y Cwrwf",
            ("taliesin", 22): "Plaeu yr Reifft", ("taliesin", 23): "Trawsganu Kynan Garwyn mab Brochuael", ("taliesin", 24): "Lath Moessen",
            ("taliesin", 26): "Y Gofeisswys Byt", ("taliesin", 35): "Gweith Argoet Llwyfein", ("taliesin", 37): "Yspeil Taliessin",
            ("taliesin", 39): "Dadolwch Vryen", ("taliesin", 40): "Marwnat Erof", ("taliesin", 42): "Marwnat Corroi mab Dayry",
            ("taliesin", 43): "Marwnat Dylan eil Ton", ("taliesin", 44): "Marwnat Owein", ("taliesin", 48): "Marwnat Vthyr Pen",
            ("taliesin", 52): "Gwawt Lud y Mawr", ("taliesin", 54): "Ymarwar Lud Bychan", ("taliesin", 55): "Kanu y Byt Mawr",
            ("taliesin", 56): "Kanu y Byt Bychan",
            ("red", 1): "Kyfoessi Myrdin a Gwendyd y chwaer", ("red", 2): "Gwasgardgerd Vyrdin yny Bed",
            ("red", 3): "Ymatrec Llywelyn a Gwrnerth", ("red", 24): "Gossymdeith Llefoet Wynebclawr"}


# parts: (book, first, last, English title, Welsh title)
PARTS = [
    ("black", 1, 18, "The Black Book of Carmarthen I–XVIII: Myrddin and Taliesin, the apple trees and the little pig",
     "Llyfr Du Caerfyrddin I–XVIII: Myrddin a Thaliesin, yr Afallennau a’r Oianau"),
    ("black", 19, 39, "The Black Book of Carmarthen XIX–XXXIX: the Stanzas of the Graves, Geraint, and Arthur at the gate",
     "Llyfr Du Caerfyrddin XIX–XXXIX: Englynion y Beddau, Geraint, ac Arthur wrth y porth"),
    ("aneirin", 1, 5, "The Book of Aneirin: Y Gododin and the Gorchanau", "Llyfr Aneirin: Y Gododin a’r Gorchanau"),
    ("taliesin", 1, 8, "The Book of Taliesin I–VIII: the Prophecy of Britain and the Battle of the Trees",
     "Llyfr Taliesin I–VIII: Armes Prydein a Chad Goddau"),
    ("taliesin", 9, 30, "The Book of Taliesin IX–XXX: the chairs and songs of Taliesin", "Llyfr Taliesin IX–XXX: cadeiriau a chaneuon Taliesin"),
    ("taliesin", 31, 56, "The Book of Taliesin XXXI–LVI: the songs to Urien and the elegies", "Llyfr Taliesin XXXI–LVI: y canu i Urien a’r marwnadau"),
    ("red", 1, 10, "The Red Book of Hergest I–X: Myrddin and Gwenddydd, and the englynion", "Llyfr Coch Hergest I–X: Myrddin a Gwenddydd, a’r englynion"),
    ("red", 11, 24, "The Red Book of Hergest XI–XXIV: Llywarch Hen, Heledd and Cadwallon", "Llyfr Coch Hergest XI–XXIV: Llywarch Hen, Heledd a Chadwallon"),
]


def split_title(items):
    """A title printed after the poem's number ('Englynnionn y Bedev.'): a short first line straight before a stanza."""
    if len(items) >= 2 and items[0][0] == "LINE" and items[1][0] == "NEW" and len(items[0][1].split()) <= 9:
        return re.sub(r"[\*\s]+$", "", items[0][1]).rstrip("."), items[1:]
    return None, items


def incipit(paras, n=7):
    for p in paras:
        for ln in p.split("\n"):
            if not ln.endswith(":"):
                ws = ln.split()
                t = " ".join(ws[:n]).rstrip(".,;:!?—- ")
                return t + ("…" if len(ws) > n else "")
    return ""


def tidy_title_en(t):
    t = re.sub(r"\s+", " ", t).strip().rstrip(".,")
    if not t:
        return ""
    t = sure_en(t)
    if t.isupper():
        t = t.title()
    return t[0].upper() + t[1:].lower() if t.isupper() else t


def first_fix(paras, fixes, key):
    """Put right the poem's first words (the rubricated capital the scan cannot read): (wrong, right) pairs, each
    replaced once in the poem."""
    if key in fixes and paras:
        text = "\n\n".join(paras)
        for a, b in fixes[key]:
            if a in text:
                text = text.replace(a, b, 1)
            else:
                print("first-word fix not applied:", key, repr(a), repr(text[:50]))
        return [p for p in text.split("\n\n") if p.strip()]
    return paras


NO_EN = ("[Skene printed no English translation of this poem.]", )


def final_cy(t):
    """Last mends of the Welsh: ll read as U or L at a word's end, ch and th read as cli and tli, stray marks."""
    t = re.sub(r"(?<=[a-z])iU\b", "ill", t)
    t = re.sub(r"(?<=[a-z])U\b", "ll", t)
    t = re.sub(r"(?<=[a-z])L\b", "l", t)
    t = re.sub(r"(?<=[a-z])([ct])li(?=[aeiouwy]|\b)", r"\1h", t)
    t = re.sub(r"(?<=[a-z][rn])li(?=[aeiouwy])", "h", t)                      # Gwrliyt for Gwrhyt
    t = re.sub(r"(?<=[A-Za-z])6(?=[a-z])", "w", t)
    t = re.sub(r'(?<=[NP])"(?=[a-z])', "", t)
    t = re.sub(r"\b0\b", "O", t)
    t = re.sub(r"[\*\{\}<>]", "", t)
    return re.sub(r" {2,}", " ", t)


def final_en(t):
    t = re.sub(r"(?<=[a-z])U(?=[a-z]|\b)", "ll", t)
    t = re.sub(r"(?<=[a-z])L\b", "l", t)
    t = re.sub(r"\b0\b", "O", t)
    t = re.sub(r"(?<![\w\.])1(?= [a-z])", "I", t)
    t = t.replace("{", "(").replace("}", ")").replace("&c", "&c").replace("&cult", "ffcult")
    t = re.sub(r"(?<=[\w\.,;:!?])\*", "", t)
    return re.sub(r" {2,}", " ", t)


def drop_title(paras, title):
    """The poem's title, printed as its first lines, is taken out when it is the heading already."""
    import difflib
    if not title or not paras:
        return paras
    first = paras[0].split("\n")[0]
    a = re.sub(r"[^a-z]", "", first.lower())[:len(re.sub(r"[^a-z]", "", title.lower())) + 4]
    b = re.sub(r"[^a-z]", "", title.lower())
    m = re.match(r"(.{6,}?\.)\s+(\S.*)$", first)
    if m and len(m.group(1).split()) <= len(title.split()) + 3:     # the title and the first line printed as one
        a2 = re.sub(r"[^a-z]", "", m.group(1).lower())
        if difflib.SequenceMatcher(None, a2, b).ratio() > 0.6:
            return ["\n".join([m.group(2)] + paras[0].split("\n")[1:])] + paras[1:]
    if len(first.split()) <= 12 and difflib.SequenceMatcher(None, a, b).ratio() > 0.6:
        rest = paras[0].split("\n")[1:]
        return (["\n".join(rest)] if rest else []) + paras[1:]
    return paras


def build(p1, p2):
    raw1 = open(p1, encoding="utf-8", errors="replace").read().split("\n")
    raw2 = open(p2, encoding="utf-8", errors="replace").read().split("\n")
    rng = book_ranges(raw2)
    eng = english_poems(raw1)
    poems = {}
    for book in BOOKS:
        a, b = rng[book]
        cy = {}
        for n, lines in split_poems(raw2, book, a, b).items():
            title, items = split_title(clean_cy_lines(lines))
            cy[n] = (title, [sure_cy(p) for p in poem_cy(items)])
        keys = sorted(cy)
        vocab = collections.Counter(w.lower() for k in keys for p in cy[k][1] for w in re.findall(r"[\w']+", p))
        if book in ("taliesin", "red"):
            for k in keys:
                cy[k] = (cy[k][0] and mend_w(cy[k][0], vocab), [mend_w(p, vocab) for p in cy[k][1]])
        flat = [mend_r(p, vocab) for k in keys for p in cy[k][1]]
        pairs = PAIRS_CY + ([("d", "w"), ("O", "w"), ("C", "w")] if book in ("taliesin", "red") else [])
        mended, done = mend_rare(flat, pairs, KEEP_CY | {"dy", "dyd", "yd", "ryd", "rydd", "dros", "dwy", "duw"})
        print(book, "mended (cy):", sum(done.values()), done.most_common(12))
        it = iter(mended)
        for k in keys:
            paras = [table(re.sub(r"iii", "m", re.sub(r"(?<=[a-z])ii(?=[a-z]|\b)", "n", next(it))), CY_FIX) for _ in cy[k][1]]
            paras = [final_cy(p) for p in paras]
            for a_, b_ in REFRAIN[book]:
                paras = [re.sub(a_, b_, p) for p in paras]
            if (book, k) != ("aneirin", 1):
                paras = drop_title(paras, TITLE_CY.get((book, k)))
            poems[(book, k)] = dict(cyTitle=TITLE_CY.get((book, k), cy[k][0]), cy=first_fix(paras, FIRST_CY, (book, k)))
    # the English
    flat, order = [], []
    for key, (title, lines) in eng.items():
        paras = [sure_en(p) for p in poem_en(lines)]
        order.append((key, tidy_title_en(title), len(paras)))
        flat.extend(paras)
    mended, done = mend_rare(flat, PAIRS_EN2, KEEP_EN)
    print("mended (en):", sum(done.values()), done.most_common(20))
    it = iter(mended)
    for key, title, n in order:
        paras = [final_en(table(next(it), EN_FIX)) for _ in range(n)]
        if key in poems:
            poems[key].update(enTitle=TITLE_EN.get(key, title), en=first_fix(paras, FIRST_EN, key))
    return poems


TITLE_EN = {("aneirin", 1): "The Gododin", ("aneirin", 2): "The Gorchan of Tudvwlch", ("aneirin", 3): "The Gwarchan of Adebon",
            ("aneirin", 4): "The Gorchan of Cynvelyn", ("aneirin", 5): "The Gwarchan of Maelderw",
            ("taliesin", 7): "Hostile Confederacy", ("taliesin", 24): "The Rod of Moses", ("taliesin", 26): "The Contrived World",
            ("taliesin", 35): "The Affair of Argoed Llwyfain", ("taliesin", 48): "The Death-Song of Uthyr Pendragon",
            ("taliesin", 52): "The Praise of Lludd the Great", ("taliesin", 54): "The Reconciliation of Llud the Less",
            ("taliesin", 55): "Song to the Great World", ("red", 1): "A Dialogue between Myrdin and his Sister Gwendydd",
            ("red", 2): "A Fugitive Poem of Myrdin in his Grave", ("red", 3): "The Colloquy of Llywelyn and Gwrnerth",
            ("black", 39): "Names of the Sons of Llywarch Hen", ("taliesin", 3): "The Fold of the Bards"}


def heading(n, title, paras):
    return f"## {to_roman(n)}. {title or incipit(paras)}"


def main(p1, p2):
    poems = build(p1, p2)
    out = []
    for book, a, b, en, cy in PARTS:
        w, e = [], []
        for n in range(a, b + 1):
            p = poems[(book, n)]
            w.append(heading(n, p.get("cyTitle"), p["cy"]))
            w.extend(p["cy"])
            if p.get("en"):
                e.append(heading(n, p.get("enTitle"), p["en"]))
                e.extend(p["en"])
            else:
                e.append(f"## {to_roman(n)}.")
                e.extend(NO_EN)
        who = ("Robert Williams", "Robert Williams") if book == "taliesin" else ("D. Silvan Evans", "D. Silvan Evans")
        out.append(dict(id=str(len(out) + 1), en=en, cy=cy, about=ABOUT[book], also=ALSO.get(len(out) + 1, []),
                        labEn=["The English of " + who[0], "Saesneg " + who[1]], welsh=w, english=e))
        print(f"part {len(out)}: {book} {a}-{b}: cy {sum(len(x.split()) for x in w)} words, en {sum(len(x.split()) for x in e)}")
    json.dump({"chapters": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


ABOUT = {"black": "book-black.html", "aneirin": "book-aneirin.html", "taliesin": "book-taliesin.html", "red": "book-red.html"}
ALSO = {1: ["text-black.html", "text-myrddin.html", "text-horses.html"], 2: ["text-graves.html", "text-elaeth.html"],
        3: ["text-aneirin.html"], 4: ["text-taliesin.html"], 7: ["text-red.html"],
        8: ["text-llywarch.html", "text-cynddylan.html", "text-cadwallon.html"]}


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
