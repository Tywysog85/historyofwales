"""Rebuild src/library_texts/seint-greal.json from the djvu text of Robert Williams's Y Seint Greal (1876).

    python3 tools/library/make_greal.py <selectionsfromhe02willuoft_djvu.txt>

The archive.org id says 02, but the scan is volume I of Selections from the Hengwrt MSS. (Y Seint Greal, 1876);
volume II (01) is Campeu Charlymaen and the rest. Williams prints the whole Welsh first (pp. 1-433), every chapter opening
"IV. —", then his English (pp. 437-720) in the same numbered chapters, so the two are paired by those numbers. The book
has 255 chapters; they are put on pages of about equal length (`PAGES`), and every chapter is one or more paragraphs
that open with its number. Running heads ("2 Y SEINT GREAL.", "THE HOLY GREAL. 451"), signature letters ("B", "3 K")
are dropped; words broken at a line end are joined; the scan's slips are mended by `sure()`, a vote against the
book's own words (`mend_rare`) and the word tables `CY_FIX`/`EN_FIX` (with Williams's own corrigenda).
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "src", "library_texts", "seint-greal.json")

ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman(s):
    s = s.replace("1", "I").replace("l", "I").replace("Y", "V")
    if not s or any(ch not in ROMAN for ch in s):
        return None
    n = 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]
        n += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return n


def to_roman(n):
    out = ""
    for v, s in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out, n = out + s, n - v
    return out


HEAD = re.compile(r"^\s*([IVXLCYl1]{1,9})\s*[\.,]\s*(?:[—–-]+\s*-?)?\s*(.*)$")
# a head the scan misread: T, J, l, 1 for I; Y for V; O, G, r for C; spaces inside; L for "I." before the dash
LOOSE = re.compile(r"^\s*[•]?\s*([IVXLCYTOGJUlrc1 ]{1,14}?)\s*[\.,\]]?-?\s*[—–]+\s*-?\s*(.*)$")


def head_value(ln, n):
    """The chapter number a line opens with, if it is the next few after n."""
    m = HEAD.match(ln)
    if m and m.group(2).strip():
        v = roman(m.group(1))
        if v and n < v <= n + 6:
            return v, m.group(2)
    m = LOOSE.match(ln)
    if m and m.group(2).strip():
        s = m.group(1).replace(" ", "")
        s = re.sub(r"[TJl1]", "I", s).replace("Y", "V")
        s = re.sub(r"[OGrc]", "C", s).replace("U", "II")
        for t in (s, s[:-1] + "I" if s.endswith("L") else s, s + "I"):
            v = roman(t)
            if v and n < v <= n + 6:
                return v, m.group(2)
    return None


RUNNING = re.compile(r"^\s*(\d+\s+)?(Y\s+S[EF]I[NM]T\s+GREAL|THE\s+HOLY\s+GREAL)\.?(\s+[\dIVXLlS]+)?\s*\.?\s*$", re.I)


def is_junk(line):
    s = line.strip()
    if not s:
        return False
    if RUNNING.match(s) or (re.search(r"[A-Z0-9]EAL\b|S[EF][I1l]NT", s) and not re.search(r"[a-z]{3}", s)):
        return True
    if re.fullmatch(r"[\divxlIVXL]{1,4}\s*[A-Z]{0,2}|[A-Z]{1,2}|[a-z]\s+[a-zA-Z]|[^\w]{1,4}|\d+\s+[A-Z]\s*\d*|[A-Z]\s+[A-Z]", s):
        return True   # page numbers, signature letters, specks
    toks = s.split()
    letters = sum(ch.isalpha() for ch in s)
    if letters < 0.6 * len(s.replace(" ", "")) or (len(toks) >= 4 and sum(len(t) for t in toks) / len(toks) < 1.8):
        return True   # a line of specks at the foot of a page
    return False


def chapters(lines, last):
    """Cut a run of lines at the chapter heads I. to `last`; heads must run in order (a misread one is found by the next)."""
    out, n, cur = {}, 0, None
    for ln in lines:
        hv = head_value(ln, n)
        if hv:
            n, cur = hv[0], []
            out[n] = cur
            ln = hv[1]
        if cur is not None:
            cur.append(ln)
    return out


def close_gaps(ln, vocab):
    """The scan puts two spaces between words, and one where it split a word ('y  my wn  hyt'): such pieces are joined
    when the book knows the whole word."""
    ln = ln.strip()
    if "  " not in ln:
        return re.sub(r"\s+", " ", ln)
    out = []
    for chunk in re.split(r"\s{2,}", ln):
        parts = chunk.split(" ")
        res = [parts[0]]
        for t in parts[1:]:
            whole = re.sub(r"[^\w’'-]", "", res[-1] + t).lower()
            if vocab[whole] >= 2 and re.search(r"\w$", res[-1]) and re.match(r"\w", t):
                res[-1] += t
            else:
                res.append(t)
        out.append(" ".join(res))
    return " ".join(out)


def join_lines(lines, vocab):
    """Page lines to one text: drop junk, join a word broken at the line end when the book knows the joined word."""
    text = ""
    for ln in lines:
        if is_junk(ln):
            continue
        s = close_gaps(ln, vocab)
        if not s:
            continue
        if text.endswith("-") and not text.endswith("--"):
            m1, m2 = re.search(r"([\w’']+)-$", text), re.match(r"([\w’']+)", s)
            if m1 and m2:
                whole = m1.group(1) + m2.group(1)
                if vocab[whole.lower()] or not vocab[(m1.group(1) + "-" + m2.group(1)).lower()]:
                    text = text[:-1] + s
                    continue
            text += s
        else:
            text = (text + " " + s) if text else s
    return text


# --- the Welsh -----------------------------------------------------------------------------------------------------

def sure_both(t):
    t = re.sub(r"\s(\d+\s+)?(THE\s+HOLY|Y\s+S[EF][I1l]NT)\s+[A-Z0-9][A-Za-z0-9]{3,6}\.?(\s+\d+\b)?", "", t)   # a running head
    t = re.sub(r"\\{1,2}v|\\{2}", "w", t)               # \v and \\ for w
    t = re.sub(r"\}['7]?", "y", t)                         # } for y
    t = re.sub(r"(?<=w)[T7](?=[a-z])", "", t)                # wThich
    t = re.sub(r"(?<=[a-z])\^(?=[a-z])", "", t).replace("^", " ")
    return t.replace("•", "")


def sure_cy(t):
    t = sure_both(t).replace("ſ", "s").replace("’", "'")
    t = re.sub(r"(?<=[a-z])[fi]F|(?<=[a-z])F(?=[a-z])", "ff", t)   # fF, iF for ff
    t = re.sub(r"(?<=[a-z])I(?=[a-z])", "l", t)                      # argIwyd
    t = re.sub(r"\b11 w\b", "llw", t)
    t = re.sub(r"\b11 (?=[a-z])", "ll", t)
    t = t.replace("e£", "ef").replace("Av", "w")
    t = re.sub(r"\blie\b", "lle", t)
    t = re.sub(r"\bLie\b", "Lle", t)
    t = re.sub(r"(?<=[a-z])U(?=[a-z])|\bU(?=[aeiouwy][a-z])", "ll", t)    # U for ll
    t = re.sub(r"(?<=[a-z])6(?=[a-z])", "w", t)
    t = re.sub(r"(?<=[a-z])0(?=[a-z])", "o", t)
    t = re.sub(r"\s+([\.,;:])", r"\1", t)
    return t


# the usual misreadings of the type; no plain vowel for vowel (gwelas and gweles, uerch and uarch are both good Welsh)
PAIRS_CY = [("li", "h"), ("rn", "m"), ("ri", "n"), ("n", "u"), ("u", "n"), ("e", "c"), ("c", "e"), ("tb", "th"), ("cb", "ch"),
            ("b", "h"), ("h", "b"), ("cl", "d"), ("in", "m"), ("ii", "u"), ("I", "l"), ("l", "I"), ("1", "l"), ("f", "t"),
            ("t", "f"), ("vv", "w"), ("rr", "m"), ("ni", "m"), ("H", "ll"), ("U", "ll"), ("ii", "n")]
PAIRS_EN = [("li", "h"), ("rn", "m"), ("ri", "n"), ("n", "u"), ("u", "n"), ("tb", "th"), ("cb", "ch"), ("cl", "d"),
            ("ii", "u"), ("1", "l"), ("vv", "w"), ("0", "O")]
KEEP_CY = {"lle", "dyn", "dyd", "dan", "gan", "gwyr", "uab", "vab", "mab", "hyt", "byt", "tec", "dec", "ban", "bann", "mor",
           "kaer", "llaw", "llys", "plas", "nef", "bed", "bet", "byd", "hen", "hon", "honn", "henn", "neb", "bob", "pob",
           "hyd", "bwyf", "fi", "ben", "gann", "cann", "kaffaf", "hed", "ha", "bawd", "gain", "hat", "of", "hob", "uam",
           "nawr", "den", "yf", "ten", "ffi", "ae", "ac", "oe", "ar", "or", "yr", "ef", "et", "ny", "nu", "no", "na", "nac", "noc", "eu", "en"}
KEEP_EN = {"bad", "bed", "bid", "hid", "her", "his", "him", "hast", "best", "nun", "run", "one", "once", "sun", "tun", "ban",
           "lie", "lies", "lion", "line", "nor", "not", "on", "no", "ho", "lo", "to", "the", "then", "than", "them", "mere", "corn",
           "clay", "barn", "turn", "burn", "fun", "nun", "gun", "bun", "sun", "won", "wan", "lid", "lit", "riot", "rein", "reins", "fine"}


def mend_rare(paras, pairs, keep, others=()):
    """A word the book has at most twice becomes the word one usual misreading makes of it, when the book has that word
    at least six times (and five times as often); a commoner word only when the other is forty times as common (rny, my)."""
    C = collections.Counter(w for p in list(paras) + list(others) for w in re.findall(r"[\w']+", p))
    done = collections.Counter()

    def variants(w):
        for a, b in pairs:
            for m in re.finditer(re.escape(a), w):
                yield w[:m.start()] + b + w[m.end():]

    def fix(m):
        w = m.group(0)
        if len(w) < 2 or w.lower() in keep or w.isupper():
            return w
        best = max(variants(w), key=lambda v: C[v], default=w)
        if C[best] >= max(6, 5 * C[w]) and (C[w] <= 2 or C[best] >= 40 * C[w]):
            done[(w, best)] += 1
            return best
        return w
    return [re.sub(r"[\w']+", fix, p) for p in paras], done


def mend_splits(paras):
    """Join two pieces of one word that the scan split ('y my wn', 'dy wawt'): when the joined word is common in the
    book and one of the pieces is rare on its own."""
    C = collections.Counter(w.lower() for p in paras for w in re.findall(r"[\w']+", p))
    def key(t):
        return re.sub(r"[^\w']", "", t).lower()

    out = []
    for p in paras:
        toks, res = p.split(" "), []
        for t in toks:
            if res and re.fullmatch(r"[\w']+", res[-1]) and re.match(r"[\w']+", t):
                a, b = key(res[-1]), key(t)
                if a and b and C[a + b] >= 4 and min(C[a], C[b]) <= max(2, C[a + b] // 20):
                    res[-1] += t
                    continue
            res.append(t)
        out.append(" ".join(res))
    return out


LOST21 = ("[Ni ellir darllen y rhan hon o dudalen 21 o argraffiad 1876 yn y sgan: torrwyd hanner pob llinell i ffwrdd. "
          "Mae’r Saesneg ar ei hyd.]")

CY_FIX = {
    # Williams's own corrigenda and slips the rules miss
    "esjynny": "esgynnu", "llaivenydd": "llawenyd", "theybygasswn": "thebygasswn", "gwalchwei": "gwalchmei",
    "walclnnei": "walchmei", "vyrck": "varch", "Kyrnryt": "Kymryt", "Apban": "Aphan", "Etna": "Ema", "Em a": "Ema",
    "By ued": "Ryued", "Trannoethy": "Trannoeth y", "rnackwy": "mackwy", "ymdidari": "ymdidan", "Aphari": "Aphan",
    "Had": "llad", "Hadawd": "lladawd", "loseus": "Ioseus", "losep": "Iosep", "lesu": "Iessu", "leuan": "Ieuan",
}
EN_FIX = {"thec": "thee", "oft'": "off", ".a ": "a ", "barkened": "hearkened", "Gwalehmei": "Gwalchmei", "Hide so": "Even so",
          "0 ": "O ", "0,": "O,", "Joseus": "Joseus"}


def table(t, fixes):
    for a, b in fixes.items():
        if re.match(r"\w", a) and re.search(r"\w$", a):
            t = re.sub(r"(?<![\w'])" + re.escape(a) + r"(?![\w'])", b, t)
        else:
            t = t.replace(a, b)
    return t


def sure_en(t):
    t = sure_both(t)
    t = re.sub(r"\s(\d{3}\s+)?\b[A-Z]{3,4}\s+HOLY((\s+[^\sa-z]+){0,3})", "", t)   # a running head the rule above missed
    t = re.sub(r"(?<=\w)1\?", "?", t)                       # also1?
    t = re.sub(r"(?<=[A-Za-z]) 1 (?=says\b|[A-Z—])", "? ", t)   # "his form 1 Lady" for "form? Lady"
    t = re.sub(r"(?<=[a-z]) 1 (?=[a-z])", " I ", t)
    t = re.sub(r"(?<=[\.;,?] )1 (?=[a-z])|^1 (?=[a-z])", "I ", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    t = re.sub(r"(?<=[a-z])0(?=[a-z])", "o", t)
    t = t.replace(" ,", ",").replace("''", '"')
    return t


def split_long(t, size):
    """Part a long chapter at a sentence end near every `size` words."""
    words = t.split(" ")
    if len(words) <= size * 1.4:
        return [t]
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= size and re.search(r"[\.!?]['\"]?$", w) and not re.fullmatch(r"(Mr|St|Sir|[A-Z])\.", w):
            out.append(" ".join(cur))
            cur = []
    if cur:
        if out and len(cur) < size * 0.4:
            out[-1] += " " + " ".join(cur)
        else:
            out.append(" ".join(cur))
    return out


# --- pages ---------------------------------------------------------------------------------------------------------
# (first chapter, last chapter, English title, Welsh title). Chapters I-LXXI are the Quest of the Holy Grail (Galaath);
# LXXII on are the second book, the High History (Perlesvaus), with Gwalchmei, Lawnslot and Peredur.
PAGES = [
    (1, 9, "Galaath comes to Arthur’s court", "Galaath yn dod i lys Arthur"),
    (10, 19, "The shield of Joseph and the first adventures", "Tarian Joseff a’r anturiaethau cyntaf"),
    (20, 29, "Peredur’s trials", "Profion Peredur"),
    (30, 38, "Lawnslot, Gwalchmei and the hermits", "Lawnslot, Gwalchmei a’r meudwyaid"),
    (39, 47, "Bwrt and his brother Lionel", "Bwrt a’i frawd Lionel"),
    (48, 58, "The ship of Solomon", "Llong Selyf"),
    (59, 70, "Galaath achieves the Grail", "Galaath yn cael y Greal"),
    (71, 89, "The second book: Arthur at the chapel of Saint Austin", "Yr ail lyfr: Arthur yng nghapel Awstin Sant"),
    (90, 108, "Gwalchmei’s quest", "Chwest Gwalchmei"),
    (109, 128, "Gwalchmei and the sword", "Gwalchmei a’r cleddyf"),
    (129, 144, "Lawnslot rides out, and Peredur comes to court", "Lawnslot yn marchogaeth, a Pheredur yn dod i’r llys"),
    (145, 163, "Peredur and the Queen of the Pavilions", "Peredur a Brenhines y Pebyll"),
    (164, 181, "Llacheu, and Peredur’s mother", "Llacheu, a mam Peredur"),
    (182, 196, "Peredur and the Lord of the Fens", "Peredur ac Arglwydd y Gweunydd"),
    (197, 214, "Arthur and Gwalchmei ride together", "Arthur a Gwalchmei yn marchogaeth ynghyd"),
    (215, 230, "Briant of the Isles and King Magdalans", "Briant o’r Ynysoedd a’r Brenin Magdalans"),
    (231, 245, "Lawnslot and King Claudas", "Lawnslot a’r Brenin Claudas"),
    (246, 255, "Peredur’s last adventures, and the end", "Anturiaethau olaf Peredur, a’r diwedd"),
]


def main(path):
    raw = open(path, encoding="utf-8", errors="replace").read().split("\n")
    # page 21 of the Welsh was scanned with the right half of each line cut off: what is left of it cannot be read,
    # and chapter X begins on it, so it is replaced by a note (the English of the chapter is whole)
    a = next(i for i in range(len(raw)) if raw[i].strip().startswith("sarras  ef  a  datkanawd"))
    b = next(i for i in range(a, len(raw)) if raw[i].strip().startswith("yny  doeth  odiwed"))
    b = next(i for i in range(b, b + 6) if raw[i].strip().startswith(")C"))   # and the specks under it
    raw[a:b + 1] = ["[…]", "X. — " + LOST21]
    i0 = next(i for i, l in enumerate(raw) if re.match(r"\s*I\.\s*—\s*MEGYS", l))
    i1 = next(i for i, l in enumerate(raw) if l.strip().startswith("Y  DIWED") or l.strip() == "Y DIWED.")
    i2 = next(i for i, l in enumerate(raw) if re.match(r"\s*I\.\s*—\s*-?\s*As\s+the\s+emperor", l))
    i3 = next(i for i, l in enumerate(raw) if i > i2 and re.match(r"\s*THE\s+END\.", l))
    cy_ch, en_ch = chapters(raw[i0:i1], 260), chapters(raw[i2:i3], 260)
    # a chapter whose head the scan lost is still in the one before it; say so
    miss_cy = [n for n in range(1, 256) if n not in cy_ch]
    miss_en = [n for n in range(1, 256) if n not in en_ch]
    vocab_cy = collections.Counter(w.lower() for l in raw[i0:i1] for w in re.findall(r"[\w’'-]+", l))
    vocab_en = collections.Counter(w.lower() for l in raw[i2:i3] for w in re.findall(r"[\w’'-]+", l))
    cy = {n: sure_cy(join_lines(v, vocab_cy)) for n, v in cy_ch.items()}
    en = {n: sure_en(join_lines(v, vocab_en)) for n, v in en_ch.items()}
    ks = sorted(cy)
    vals = mend_splits([cy[k] for k in ks])
    vals, d1 = mend_rare(vals, PAIRS_CY, KEEP_CY)
    cy = {k: table(v, CY_FIX) for k, v in zip(ks, vals)}
    # a folio of the manuscript is lost (Williams's note, which the scan cut at "CXLVII]"): keep the note whole
    en[146] = en[146] + " CXLVII] — " + en.pop(147)
    ks = sorted(en)
    vals, d2 = mend_rare([en[k] for k in ks], PAIRS_EN, KEEP_EN)
    en = {k: table(v, EN_FIX) for k, v in zip(ks, vals)}
    out = []
    for a, b, t_en, t_cy in PAGES:
        rng = f"{to_roman(a)}–{to_roman(b)}"
        w, e = [], []
        for n in range(a, b + 1):
            for src, dst, size in ((cy, w, 170), (en, e, 200)):
                if n in src:
                    parts = split_long(src[n], size)
                    parts[0] = f"{to_roman(n)}. {parts[0][0].upper()}{parts[0][1:]}"
                    dst.extend(parts)
        if a == 1:
            w.insert(0, "## Y Seint Greal")
            e.insert(0, "## The Holy Greal")
        if a == 71:
            w.insert(0, "## Yr ail lyfr")
            e.insert(0, "## The second book")
        out.append(dict(id=str(len(out) + 1), en=f"Chapters {rng}: {t_en}", cy=f"Penodau {rng}: {t_cy}", welsh=w, english=e))
    json.dump({"chapters": out}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)} pages; Welsh chapters {len(cy)}, English {len(en)}; heads lost: cy {miss_cy} en {miss_en}")
    print("mended (cy):", sum(d1.values()), d1.most_common(25))
    print("mended (en):", sum(d2.values()), d2.most_common(25))


if __name__ == "__main__":
    main(sys.argv[1])
