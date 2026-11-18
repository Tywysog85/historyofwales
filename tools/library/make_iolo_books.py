"""Rebuild three of Iolo Morganwg's books for the library:

    python3 tools/library/make_iolo_books.py <books dir>

<books dir> holds the research downloads: barddas/barddas-two-volumes-in-one_djvu.txt (the sacred-texts transcription of
ab Ithel's English, vols. I 1862 and II 1874), barddas/barddasoracolle00willgoog_djvu.txt (the Google scan of vol. II,
Welsh on the even pages, English on the odd), iolo-cyfrinach-beirdd/cyfrinachbeirdd00willgoog_djvu.txt (Cyfrinach Beirdd
Ynys Prydain, Abertawe 1829) and iolo-dagrau-yr-awen (Dagrau yr Awen, 1772; its words are kept by hand in
tools/library/dagrau_yr_awen_cy.txt, because the scan of the 1772 print is too broken to mend by rule).

Barddas: the English is cut by the book's own sections (Symbol, Theology, Wisdom; Privilege and Usage) into parts of
about 9,000 words at a heading (`BARDDAS_PARTS`). The sacred-texts copy has the English only, so vol. I is in English
until a scan of its Welsh is fetched; vol. II's Welsh is taken from the scan: every block is sorted Welsh or English by
its small words, the Welsh blocks kept, and the parts cut at the same headings or triad numbers in both languages.
Footnotes ("Footnotes" to the next heading) and page marks ("p.16 p.17") are dropped; the transcription's q read as g
("guestion") is put back when the library's English knows the word with qu.
Cyfrinach: Welsh only, cut at the book's own headings (`CYF_PARTS`). Scan noise (Google marks, page numbers, stray
accents) is dropped, the usual misreadings mended by rule (make_iolomss.sure_cy, U and Il for ll, j for y, b for h) and
then by a vote against the words of the library's other Welsh books (make_greal.mend_rare).
"""
import collections, glob, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_greal as G      # noqa: E402
import make_iolomss as I    # noqa: E402
import en_spell as SP        # noqa: E402

OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")
CAP = re.compile(r"^[A-Z][A-Z .,'’()\-;:&—]{2,}$")


def lib_paras(key):
    out = []
    for fn in glob.glob(os.path.join(OUTDIR, "*.json")):
        if os.path.basename(fn) in ("barddas.json", "cyfrinach-beirdd.json", "dagrau-yr-awen.json"):
            continue
        for c in json.load(open(fn, encoding="utf-8"))["chapters"]:
            out.extend(p for p in c.get(key, []) if not p.startswith("## "))
    return out


def counter(paras):
    return collections.Counter(w.lower() for p in paras for w in re.findall(r"[\w’'-]+", p))


def title_case(s):
    s = re.sub(r"\s+", " ", s.strip()).rstrip(".;, ").strip()
    small = {"a", "ac", "ag", "ab", "ap", "ar", "o", "y", "yr", "yn", "i", "am", "and", "of", "the", "in", "to", "or", "ei",
             "eu", "by", "his", "their", "its", "with", "into", "from", "which", "are", "in", "on", "at", "a'r", "o'r", "i'r", "is"}
    ws = s.lower().split(" ")
    out = []
    for k, w in enumerate(ws):
        if k and w in small and not (out and out[-1].endswith("—")):
            out.append(w)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out).replace("St. paul", "St. Paul")


# --- Barddas: the English ----------------------------------------------------------------------------------------------

EN_JUNK = {"MVTXVY", "WW KW XX. XX", "KTR DS &", "NBCDEFUGZIVEP X SFR Y", "UNYS", "ANTOLWRRCOPONAISL", "AANAVIOOVVY YY",
           "ANANVIO OV V", "BARDISM", "Symbal,", "Burdwan,", "Chealagy.", "Barmy.", "Bards,", "Privilege amb Cange.", "Click to enlarge",
           "Title Page", "E'n", "BARU AS:", "cht Bike Giebe Sete", "“nnau."}
FALSE_HEADS = {"CYNDDELW.", "SION TUDOR.", "SION TUDUR."}


def is_head(s):
    if not CAP.match(s) or s in FALSE_HEADS or re.search(r"\d", s):
        return False
    words = re.findall(r"[A-Z]{3,}", s)
    return bool(words) and len(s.replace(" ", "")) >= 3 and re.search(r"[AEIOUY]", s) and not re.fullmatch(r"[A-Z]{5,}", s.replace(" ", "")) or s.rstrip(" .;") in {"GOD", "IAU", "ABRED", "NUMBERS", "ARITHMETIC", "MEMORIALS", "PLAGAWD", "DRUIDISM", "PEITHYNEN", "PEITHYNVAIN", "NUMERALS"}


def en_items(L, a, b):
    """Lines a..b (1-based, inclusive) of the transcription as ('head', text) and ('p', [lines]) items."""
    items, block, foot = [], [], False

    def flush():
        if block:
            items.append(("p", list(block)))
            block.clear()
    for ln in L[a - 1:b]:
        s = ln.strip()
        if re.match(r"^p[\.:]{1,2}\s*\d+", s) or s in EN_JUNK:
            continue
        if s == "Footnotes":
            flush()
            foot = True
            continue
        if foot:
            if is_head(s):
                foot = False
            else:
                continue
        if not s:
            flush()
            continue
        if is_head(s):
            flush()
            if items and items[-1][0] == "head" and not items[-1][1].endswith("."):
                items[-1] = ("head", items[-1][1] + " " + s)
            else:
                items.append(("head", s))
            continue
        block.append(s)
    flush()
    return items


def en_paras(items, vocab):
    out = []
    for kind, v in items:
        if kind == "head":
            out.append("## " + title_case(v.replace("--", " — ").replace(" — ", "—").replace("—", " — ")))
            continue
        verse = len(v) >= 2 and max(len(x) for x in v[:-1]) < 50
        if verse:
            out.append("\n".join(v))
            continue
        t = ""
        for s in v:
            if t.endswith("-") and not t.endswith("--"):
                m1, m2 = re.search(r"([\w’']+)-$", t), re.match(r"([\w’']+)", s)
                if m1 and m2 and vocab[(m1.group(1) + m2.group(1)).lower()] > vocab[(m1.group(1) + "-" + m2.group(1)).lower()]:
                    t = t[:-1] + s
                else:
                    t += s
            else:
                t = (t + " " + s) if t else s
        prev = out[-1] if out else ""
        if prev and not prev.startswith("## ") and "\n" not in prev and not re.search(r"[\.\!\?:;\"”’\)\]]$", prev) and re.match(r"[a-z]", t):
            out[-1] = prev + " " + t
        else:
            out.append(t)
    return out


EN_FIX = [("AWeN", "Awen"), ("HiS OWN", "His own"), ("JeSUs", "Jesus"), ("AISO", "Also"), ("ON Which", "On which"),
          ("At 0ne", "At one"), ("it Was", "it was"), ("about SIX", "about six"), ("GOO ", "God "), ("ANG Davydd", "And Davydd"),
          ("Glamorgan,,", "Glamorgan,")]


TABLE = "[Here the book shows the letters of the Coelbren.]"


def is_table_line(ln):
    """A line of the Coelbren letters, which the typed copy could only give as stray marks ("A A > Dd N Ll", "^A A € E")."""
    if re.search(r"[€©$^<>|{}§¥£]", ln) and len(re.findall(r"[a-z]{3,}", ln)) < 3:
        return True
    toks = ln.split()
    return len(toks) >= 4 and sum(len(t) <= 2 for t in toks) >= 0.75 * len(toks) and not re.search(r"\d", ln)


def drop_tables(ps):
    out = []
    for p in ps:
        if p.startswith("## "):
            out.append(p)
            continue
        lines = p.split("\n")
        keep = [x for x in lines if not is_table_line(x)]
        if len(keep) < len(lines):
            if out and out[-1] != TABLE:
                out.append(TABLE)
            if not keep:
                continue
        out.append("\n".join(keep))
    return out


def mend_en(t, vocab):
    t = re.sub(r"\b([A-Z])([A-Z]{1,2})([a-z][A-Za-z]*)\b", lambda m: m.group(1) + (m.group(2) + m.group(3)).lower(), t)   # COnSider
    t = re.sub(r"[\[\(]?paragraph continues[\)\]y]?\s*(p\. \d+\s*)?", "", t)
    for a, z in EN_FIX:
        t = t.replace(a, z)
    t = t.replace("»", "").replace("«", "")
    t = re.sub(r"\s>(?=\s|$)", "", t).replace(";;", ";").replace(";:", ";").replace(".;", ".")
    t = re.sub(r"(?<=[\w,]) [:;,.]{1,2}[a-z%]? (?=[a-z])", " ", t)     # note marks: "Alser, : son"
    t = re.sub(r"(?<=[a-z,]) \d (?=[a-z])", " ", t)                      # "Javan, 2 son"
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)

    def q(m):
        w = m.group(0)
        v = re.sub(r"^(.*?)([Gg]u|O[Uu])", lambda k: k.group(1) + ("qu" if k.group(2)[0] == "g" else ("QU" if k.group(2) == "OU" else "Qu")), w, count=1)
        if v != w and vocab[v.lower()] >= 2 and vocab[w.lower()] < vocab[v.lower()] / 8:
            return v
        return w
    t = re.sub(r"\b\w*(?:gu|Gu|OU|Ou)\w*\b", q, t)
    for a, z in (("reguir", "requir"), ("guick", "quick"), ("obligu", "obliqu"), ("sguar", "squar"), ("eguip", "equip"),
                 ("acgui", "acqui"), ("agueous", "aqueous"), ("liguef", "liquef"), ("egual", "equal"), ("eguiv", "equiv"),
                 ("enguir", "enquir"), ("reguis", "requis"), ("guestion", "question"), ("guant", "quant"), ("guart", "quart")):
        t = re.sub(r"\b(\w*)" + a, lambda m: m.group(1) + z, t)
    t = re.sub(r"^O\. (?=[A-Z])", "Q. ", t)      # Q. and A.: the scan reads Q as O
    for a, b in (("Triads of St Paul", "Triads of St. Paul"), (" ,", ","), ("  ", " ")):
        t = t.replace(a, b)
    return t.strip()


# --- Barddas: the Welsh of vol. II ---------------------------------------------------------------------------------------

CY_W = set("y yr yn a ac ag o i ei eu nid yw sydd hynny hynn gan ar ydd mewn nac neu fal am pob tri tair sef oedd a'r o'r i'r "
           "beirdd bardd ynys prydain gorsedd braint defod cerdd na ni hwy efe wrth heb gyda ydynt fydd bydd".split())
EN_W = set("the and of to is which that by in be are with as or it his their bards three there they he not for this on was".split())


def lang(text):
    ws = re.findall(r"[a-z']+", text.lower())
    cy, en = sum(w in CY_W for w in ws), sum(w in EN_W for w in ws)
    return "cy" if cy > en else "en" if en > cy else "?"


def running(s):
    return bool(re.match(r"^\d{1,3}\s+[A-Z][A-Z ]{3,}\.?\s*$|^[A-Z][A-Z .]{3,}\s+\d{1,3}\s*$|^\d{1,3}$", s)) or (
        re.search(r"DEF[O0]T?D|BEFOD|DEPAWD|USAGE|USAOE", s) and re.search(r"\d", s) and len(s) < 40)


def barddas_welsh(L):
    """The Welsh blocks of the vol. II scan in order, as ('head', text) and ('p', [lines]) items."""
    start = next(i for i, l in enumerate(L) if l.strip() == "LLAFAR GORSEDD.")
    end = next(i for i, l in enumerate(L) if l.startswith("THE BORROWER WILL"))
    blocks, cur = [], []
    for ln in L[start:end]:
        s = ln.strip()
        if not s:
            if cur:
                blocks.append(cur)
            cur = []
            continue
        if running(s) or G.is_junk(s) and not re.fullmatch(r"E[\.,]A[\.,]W[\.,]?", s):
            continue
        cur.append(s)
    if cur:
        blocks.append(cur)
    items, last = [], "cy"
    for bl in blocks:
        text = " ".join(bl)
        lg = lang(text)
        if lg == "?":
            lg = last if not CAP.match(text) or re.fullmatch(r"E[\.,]A[\.,]W[\.,]?", text) else ("cy" if re.search(r"TRIOEDD|LLAFAR|BEIRDD|BRAINT", text) else "en")
        last = lg
        if lg != "cy":
            continue
        if all(CAP.match(x) for x in bl) and not re.fullmatch(r"E[\.,]A[\.,]W[\.,]?", text):
            items.append(("head", text))
            continue
        items.append(("p", bl))
    return items


def cy_paras(items, vocab):
    """Welsh items to paragraphs: lines joined (a word broken at the line end joined when the book knows it), verse kept
    in lines, a paragraph broken by a page (it ends open, the next opens in small letters) joined."""
    out = []
    for kind, v in items:
        if kind == "head":
            h = title_case(re.sub(r"\.\s*—\s*", " — ", v))
            for a, z in HEAD_CY.items():
                h = h.replace(a, z)
            if not (out and out[-1] == "## " + h):
                out.append("## " + h)
            continue
        if I.is_verse(v):
            out.append("\n".join(re.sub(r"\s+", " ", x) for x in v))
            continue
        t = I.join_prose(v, vocab)
        prev = out[-1] if out else ""
        if prev and not prev.startswith("## ") and "\n" not in prev and (prev.endswith("-") or not re.search(r"[\.\!\?:;\"”’\)\]]$", prev)) and re.match(r"[a-z]", t):
            out[-1] = (prev[:-1] + t) if prev.endswith("-") and not prev.endswith("--") else prev + " " + t
        else:
            out.append(t)
    return out


def sure_cy(t):
    t = re.sub(r"\b([aoi])[\^'\"*!]{1,4}([ru])\b", r"\1'\2", t)       # a^u, i^r, a''u, a**! for a'u, i'r
    t = I.sure_cy(t)
    t = re.sub(r"[\^*]+", "", t).replace("''", "'").replace("'\"", "'")
    t = re.sub(r"\b([aoi])V(?=\s)", r"\1'r", t)            # oV, aV for o'r, a'r
    t = re.sub(r"\bVr\b", "i'r", t)
    t = re.sub(r"\b([aoi])\^?'?r\b", lambda m: m.group(0), t)
    t = re.sub(r"\bUe\b", "lle", t)
    t = re.sub(r"\bIl(?=[aeiouwy])", "ll", t)
    t = re.sub(r"\bHe\b(?= (?:bytho|bo|y|yr|na|nis|ni|mae|ydd|gellir|bai|fo|elo|ceir|caffer)\b)", "lle", t)
    t = re.sub(r"\bl(?=aith|olo|esu|euan|orwerth|on\b)", "I", t)
    t = re.sub(r"(?<=[a-z])j(?=[a-z])|\bj(?=[nr]\b)|\bj\b", "y", t)
    t = re.sub(r"\bRb(?=[aeiouwy])", "Rh", t)
    t = re.sub(r"\brb(?=[aeiouwy])", "rh", t)
    t = re.sub(r"\bBh(?=[aeiouwy])", "Rh", t)
    t = re.sub(r"\boil\b", "oll", t)
    t = re.sub(r"\s+([\.,;:!?])", r"\1", t)
    return re.sub(r" {2,}", " ", t).strip()


KEEP_CY = G.KEEP_CY | {"gyf", "gwerin", "garn", "oes", "ond", "ol", "on", "or", "os", "tri", "tair", "dri", "nid", "nis", "hynn", "hwnn",
                        "honn", "cann", "gann", "pann", "ynn"}


def sure_1829(t):
    """Slips of the 1829 scan: £ for E, 6 for G, T for Y, » and « for nothing."""
    t = t.replace("£", "E").replace("»", "").replace("«", "").replace("■", "")
    t = re.sub(r"\b6(?=[a-zA-Z])", "G", t)
    t = re.sub(r"(?<=[a-z])6(?=[a-z])", "g", t)
    t = re.sub(r"\bT(?= [a-zA-Z])", "Y", t)
    t = re.sub(r"\bTn\b", "Yn", t)
    t = re.sub(r"\bTr\b", "Yr", t)
    return t


def mend_cy(texts, lib, spell_vocab=None):
    texts = [sure_cy(sure_1829(t)) for t in texts]
    texts = G.mend_splits(texts)
    texts = I.mend_initials(texts, extra=collections.Counter(w for p in lib for w in re.findall(r"[\w’']+", p)))
    texts, done = G.mend_rare(texts, G.PAIRS_CY + [("O", "C"), ("tli", "th"), ("j", "y"), ("b", "h"), ("Il", "ll"), ("U", "Ll"), ("ö", "o")], KEEP_CY, others=lib)
    # last: a word neither the library's Welsh nor this book (three times or more) knows becomes the nearest word they
    # know by the usual scan slips, or by one small change (en_spell.speller, with the Welsh words as its vocabulary)
    if spell_vocab is None:      # a good scan (Barddas): the rules and the vote are enough
        return [G.table(t, I.CY_FIX) for t in texts], done
    own = collections.Counter(w.lower() for t in texts for w in re.findall(r"[^\W\d_]+", t))
    vocab = collections.Counter(spell_vocab)
    vocab.update({w: n for w, n in own.items() if n >= 3})
    fix = SP.speller(vocab, own)
    keep = {w for w in KEEP_CY}

    def fx(m):
        w = m.group(0)
        if w.lower() in keep or w.isupper() or len(w) < 3:
            return w
        v = fix(m)
        if v != w:
            done[(w, v)] += 1
        return v
    texts = [re.sub(r"[^\W\d_]+", fx, t) for t in texts]
    return [G.table(t, I.CY_FIX) for t in texts], done


def mend_list(paras, lib, spell_vocab=None):
    """Mend a list of paragraphs (verse line by line), keeping the headings as they are."""
    idx, txt = [], []
    for k, p in enumerate(paras):
        if p.startswith("## "):
            continue
        for m, line in enumerate(p.split("\n")):
            idx.append((k, m))
            txt.append(line)
    new, done = mend_cy(txt, lib, spell_vocab)
    out = [p.split("\n") if not p.startswith("## ") else p for p in paras]
    for (k, m), t in zip(idx, new):
        out[k][m] = t
    return ["\n".join(p) if isinstance(p, list) else p for p in out], done


# Barddas parts: (id, English, Welsh, first line of the part in the transcription). Vol. I: English only.
BARDDAS_PARTS = [
    ("symbol-1", "Symbol: the origin of letters", "Symbol: dechreuad llythyrennau", 4688),
    ("symbol-2", "Symbol: the Bardic secret, the vowels and the numbers", "Symbol: y gyfrinach farddol, y llafariaid a’r rhifau", 6606),
    ("symbol-3", "Symbol: the Coelbren of the Bards", "Symbol: Coelbren y Beirdd", 8176),
    ("theology-1", "Theology: the Triads of Bardism, God and the Circles", "Duwinyddiaeth: Trioedd Barddas, Duw a’r Cylchau", 9571),
    ("theology-2", "Theology: the Creation and the Ten Commandments of the Bards", "Duwinyddiaeth: y Creu a Deg Gorchymyn y Beirdd", 12131),
    ("theology-3", "Theology: the Triads of St. Paul", "Duwinyddiaeth: Trioedd Sant Paul", 13514),
    ("theology-4", "Theology: Bardism and usages, and the Gorsedd Prayer", "Duwinyddiaeth: Barddas a defodau, a Gweddi’r Orsedd", 14667),
    ("wisdom", "Wisdom: the elements, man, the stars and the year", "Doethineb: yr elfennau, dyn, y sêr a’r flwyddyn", 16082),
    ("usage-1", "Privilege and Usage: the Voice of Gorsedd", "Braint a Defod: Llafar Gorsedd", 19205),
    ("usage-2", "Privilege and Usage: the Triads of Privilege and Usage", "Braint a Defod: Trioedd Braint a Defod", 20153),
    ("usage-3", "Privilege and Usage: the Triads of the Bards of Cymru, 1–39", "Braint a Defod: Trioedd Beirdd Cymru, 1–39", 21768),
    ("usage-4", "Privilege and Usage: the Triads of the Bards of Cymru and of the Isle of Britain", "Braint a Defod: Trioedd Beirdd Cymru a Beirdd Ynys Prydain", 22765),
]
VOL1_END, VOL2_END = 18043, None   # vol. I ends before "Barddas, Vol. I: Page Index"; vol. II at "text breaks off"
# where each vol. II part opens in the Welsh: a heading, or ("n", triad number after the last heading)
CY_START = {"usage-1": "## Llafar Gorsedd", "usage-2": "## Trioedd Braint a Defod", "usage-3": "## Trioedd Beirdd Cymru", "usage-4": ("## Trioedd Beirdd Cymru", 40)}
HEAD_CY = {"Depawd": "Defawd", "Tbioedd": "Trioedd", "Brain T": "Braint", "Cymmru": "Cymru", "Beird ": "Beirdd "}


def build_barddas(bdir, lib_cy, lib_en):
    L = open(os.path.join(bdir, "barddas", "barddas-two-volumes-in-one_djvu.txt"), encoding="utf-8").read().split("\n")
    vocab_en = counter(lib_en) + collections.Counter(w.lower() for l in L for w in re.findall(r"[\w’'-]+", l))
    vocab_q = counter(lib_en)
    end1 = next(i for i, l in enumerate(L) if l.startswith("Barddas, Vol. I: Page Index"))
    end2 = next(i for i, l in enumerate(L) if "text breaks off here" in l)
    starts = [p[3] for p in BARDDAS_PARTS]
    chapters = []
    for k, (pid, en, cy, a) in enumerate(BARDDAS_PARTS):
        b = starts[k + 1] - 1 if k + 1 < len(starts) else end2 + 1
        if pid == "wisdom":
            b = end1
        ps = en_paras(en_items(L, a, b), vocab_en)
        if pid == "usage-1":
            ps = [p for p in ps if p != "## Bardism"]
        if pid == "usage-4":
            ps[-1] = ps[-1].replace("text breaks off here.....--JBH", "").strip() + " …"
        ps = [p if p.startswith("## ") else "\n".join(mend_en(x, vocab_q) for x in p.split("\n")) for p in ps]
        ps = drop_tables(ps)
        ch = {"id": pid, "en": en, "cy": cy, "welsh": [], "english": [p for p in ps if p.strip()]}
        if not pid.startswith("usage"):
            ch["sumEn"] = f"{en}: Barddas, volume I, in J. Williams ab Ithel’s English of 1862. The Welsh of this volume is still to come."
            ch["sumCy"] = f"{cy}: Barddas, cyfrol I, yn Saesneg J. Williams ab Ithel o 1862. Mae Cymraeg y gyfrol hon eto i ddod."
        chapters.append(ch)

    # vol. II Welsh from the scan, cut where each English part opens
    S = open(os.path.join(bdir, "barddas", "barddasoracolle00willgoog_djvu.txt"), encoding="utf-8", errors="replace").read().split("\n")
    vocab_cy = counter(lib_cy) + collections.Counter(w.lower() for l in S for w in re.findall(r"[\w’'-]+", l))
    cy = cy_paras(barddas_welsh(S), vocab_cy)
    cy, done = mend_list(cy, lib_cy)
    cuts = []
    for pid in ("usage-1", "usage-2", "usage-3", "usage-4"):
        key = CY_START[pid]
        if isinstance(key, tuple):
            h = next(i for i, p in enumerate(cy) if p == key[0])
            j = next(i for i in range(h, len(cy)) if re.match(rf"{key[1]}\. ", cy[i]))
            cuts.append(j)
        else:
            cuts.append(next(i for i, p in enumerate(cy) if p == key))
    cuts.append(len(cy))
    by = {c["id"]: c for c in chapters}
    for k, pid in enumerate(("usage-1", "usage-2", "usage-3", "usage-4")):
        by[pid]["welsh"] = cy[cuts[k]:cuts[k + 1]]
    by["usage-4"]["welsh"][-1] += " …"
    return chapters, done


# --- Cyfrinach Beirdd Ynys Prydain ---------------------------------------------------------------------------------------

def plain_accents(t, vocab):
    """The scan puts accents on letters at random (î, ì, ÿ, ú): a word keeps its accent only when the library's Welsh
    has it so more often than plain."""
    def fix(m):
        w = m.group(0)
        p = "".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch) != "Mn")
        if p == w:
            return w
        if w.lower() in {"â", "tŷ", "dŷ", "nhŷ"} or vocab[w.lower()] > max(2, vocab[p.lower()]):
            return w
        return p
    return re.sub(r"[^\W\d_]+", fix, t)


def cyf_junk(s):
    if s in {"Google", "Digitized by"} or s.startswith("Digitized by") or re.fullmatch(r"[\divxlcIVXLCtgsfçâ\.\-! ]{1,5}", s):
        return True
    if re.search(r"by\s+(Google|L\^OOgle|Lj)|Google$|^[\W\d]{0,3}(Digitized|Digiti)", s):
        return True
    letters = sum(ch.isalpha() for ch in s)
    return letters < 0.55 * len(s.replace(" ", "")) or G.is_junk(s)


CYF_PARTS = [
    # (id, English, Welsh, regex of the first line, regex of the line after the last (or None))
    ("rhagddarweiniad", "Taliesin ab Iolo’s introduction", "Rhagddarweiniad Taliesin ab Iolo", r"^AR\s+ol\s+llawer\s+galw"),
    ("edward-dafydd", "The Secret of the Bards: Edward Dafydd’s letter", "Cyfrinach y Beirdd: llythyr Edward Dafydd", r"^s,\s+LLYMMA\s+GYFRINACH"),
    ("llywelyn-sion", "Llywelyn Siôn’s treatise and the Welsh language", "Traethawd Llywelyn Siôn a’r iaith Gymraeg", r"^LLYMMA\s+DRA"),
    ("perthynasau", "The appurtenances of song", "Perthynasau cerdd", r"^YN\s+AIL\s+AR\s+BERTHYNASAU"),
    ("trioedd-cerdd", "The order of song and the Triads of Song", "Trefn cerdd a Thrioedd Cerdd", r"^LLYMMA\s+DREFN\s+WEDDUS"),
    ("rheithiadur", "The Rules of Song", "Rheithiadur Cerdd", r"^LLYMMA\s+REITHIAD"),
    ("mesurau-1", "The rules of the metres, I–XV", "Rheithiadau’r mesurau, I–XV", r"MBS[üU]BA"),
    ("mesurau-2", "The rules of the metres, XVI–XXI", "Rheithiadau’r mesurau, XVI–XXI", r"^RHEITHIAD\s+XVI\.$"),
    ("mesurau-3", "The rules of the metres, XXII–XXIV", "Rheithiadau’r mesurau, XXII–XXIV", r"^RHEITHIAD\s+XXII\.$"),
    ("simwnt-fychan-1", "Simwnt Fychan’s classification of the metres", "Dosparth Simwnt Fychan ar y mesurau", r"^LI.?YMA\s+DDOSPARTH\s+AR\s+FES"),
    ("simwnt-fychan-2", "Simwnt Fychan’s classification: consonants and the twenty-four metres", "Dosparth Simwnt Fychan: y cytseiniaid a’r pedwar mesur ar hugain", None),
    ("cynghaneddion", "The cynghanedd, the faults of song and the Carmarthen Eisteddfod", "Y cynghaneddion, beiau cerdd ac Eisteddfod Caerfyrddin", r"^CYNNWYSDREM"),
]


# the headings as the scan reads them, put right by hand from the page; "" makes a heading a plain line, None drops it
HEAD_CYF = {
    "Meurio Daftdd, yn Marwnad Wii4liam Egwad": "Meurig Dafydd, yn Marwnad William Egwad",
    "Liiywbltn Ooch T Dant": "Llywelyn Goch y Dant",
    "Gbyfftdd Daftdd Tchan, am Feibdli Tir Laruu": "Gruffydd Dafydd Fychan, am Feirdd Tir Iarll",
    "Pafydd Benwyn, Tn Marwnad Rhisfart Lorwerth, Mab Lorwerth Fynglwyd": "Dafydd Benwyn, yn Marwnad Rhisiart Iorwerth, mab Iorwerth Fynglwyd",
    "Lewys Morganwg, Ym Marwnad Lorwerth Fyrgi.wyyd": "Lewys Morganwg, ym Marwnad Iorwerth Fynglwyd",
    "Bhts Ooch, Ertbi": "Rhys Goch Eryri", "M. Cynwau": "W. Cynwal", "Edmwnd Pry8": "Edmwnd Prys",
    "S, Llymma Gyfrinach Beirdd Ynys Prydain": "Llymma Gyfrinach Beirdd Ynys Prydain", "6. Morgan Gruffudd": "",
    "Annbbch a Llwyddiant Tn Enw Duw a Phob Daiont": "At Feirdd Ynys Prydain: annerch a llwyddiant yn enw Duw a phob daioni",
    "Edward Dafydd": "", "Amen": "", "Llywelyn Sion": "",
    "Ym Mlaenaf o Berthynasau Cerdd, Sonier am y Laith Gymraeg": "Ym mlaenaf o Berthynasau Cerdd, sonier am yr Iaith Gymraeg",
    "Yn Ail ar Berthynasau Cerdd, Sonisa am Ddychymmyg a Chrebwyli": "Yn ail ar Berthynasau Cerdd, sonier am Ddychymmyg a Chrebwyll",
    "Yn Drydedd ar Rthynasau Cerao, Sojier am ei Hamcan A'i Diben": "Yn drydedd ar Berthynasau Cerdd, sonier am ei hamcan a'i diben",
    "Vn Bedwerydd ar Berthynasau Cerdd, Sonieb am": "Yn bedwerydd ar Berthynasau Cerdd, sonier am", "Cyfiawn Fyfyrdod": None,
    "Yn Bummed ar Berthynasau Cerdd Sonier am": "Yn bummed ar Berthynasau Cerdd, sonier am", "Ymddwyn ar Gerdd": None,
    "Yn Chwechfed, Sonier am": "Yn chwechfed, sonier am", "A Hynny yn Brif Berthynas Cerdd": None,
    "Sonier yn y Seithfed Le": "Sonier yn y seithfed le", "Parth Amlder Deunydd a Dychymmyg": None,
    "Sonier yn Wythfed ar Berthynasau Cerdd": "Sonier yn wythfed ar Berthynasau Cerdd",
    "Yn Nawfed 0 Berthynasau Cerdd, a Hynw o Brif Bwys a Rhaid": "Yn nawfed o Berthynasau Cerdd, a hynn o brif bwys a rhaid",
    "Sonlar am Stwiau Csrdd, Herwybi 8tlfok Ohrbwtl Ao Acb08 ag Ystyr": "Sonier am Ystyriau Cerdd, herwydd Sylfon, Crebwyll ag Achos ag Ystyr",
    "A6 yn Ol A'i Dirpeb": "ag yn ol a'i dirper",
    "A Dtnnwtd 1 Maes o'r Hen Ltfrau Bardj0n1aeth, Ao Tnddtnt T Mae Llawer o Ddtso, ag Athraw- Laeth a Barn, ar 6erdd a Barjddoniaeth":
        "A dynnwyd i maes o'r hen lyfrau Barddoniaeth, ag ynddynt y mae llawer o ddysg, ag athrawiaeth a barn, ar gerdd a barddoniaeth",
    "Rheithiad i": "Rheithiad I", "Rheithiad Iii": "Rheithiad III", "Uv0dl Dbrghai'edi": "Unodl Dderchafedig", "Pbnnill Fforchodl": "Pennill Fforchodl",
    "Rheithiad Iv": "Rheithiad IV", "Croes Oadiyyngyreh ar y Gyhydedd Lsfni": "Croes Gadwyngyrch ar y Gyhydedd Lefn",
    "Ctoimawli Ddwyfawl Ddofydd": "", "Fydd": "", "Ynfydion Dylion Dile8": "", "Gwarr Hyll": "", "O Irber Lwyn Dyner Lais": "",
    "Awenolod Parod I'm Paun": "", "Rhann": "", "Rheithiad V": "Rheithiad V",
    "Llymma Rheithiadaij'b Mbsubaij, Rheithiad i": "Llymma Rheithiadau'r Mesurau. Rheithiad I",
    "Oorchan T 6thydedd Ferr": "Gorchan y Gyhydedd Fer", "Gorchan y Gyhydbdd Fbrb, Pennii.l Pbdbysill": "Gorchan y Gyhydedd Fer, pennill pedrysill",
    "Rheithiap Il Oorcaan y Uyhydbdd 6abth": "Rheithiad II. Gorchan y Gyhydedd Gaeth", "Arally Chwebann": "Arall, y chwebann",
    "Gorchan y Aiidbdd Dr0s6l": "Gorchan y Gyhydedd Drwsgl", "Rbitladtiv": "Rheithiad IV", "Gorchan y Oyhtdedd Lefn": "Gorchan y Gyhydedd Lefn",
    "Fannill Oorchan a y Iyhyddp Lefn, Fal Hynv yn Bedyfan Blsgynnbdig. ' ' -": "Pennill Gorchan y Gyhydedd Lefn, fal hynn yn bedyfan ddisgynnedig",
    "Rheithiad V Gocrhan y Gyhydedd Waslad": "Rheithiad V. Gorchan y Gyhydedd Wastad", "Rheithiad Yl Gorcban y Gyhybbeo Osaws": "Rheithiad VI. Gorchan y Gyhydedd Draws",
    "Nbu'r Gyhydedd La89 Medd Leuan Bradford": "Neu'r Gyhydedd Las, medd Ieuan Bradford", "Rheithud Vii": "Rheithiad VII",
    "Gorchan y Gyhydelmo Wbnn": "Gorchan y Gyhydedd Wenn", "Rheithiad Yiii": "Rheithiad VIII", "Gobchan T Gthtdbdb Lab8": "Gorchan y Gyhydedd Las",
    "A Blwir Gann Rai y Gyhydbdd Y8gafn. I. B": "a elwir gann rai y Gyhydedd Ysgafn", "60rghan y Gthydedd Hir": "Gorchan y Gyhydedd Hir",
    "Rheithiad X": "Rheithiad X", "Colofn Adlaw L y Gyhydedd Gyrch": "Colofn Adlaw I. Y Gyhydedd Gyrch", "Ned Golofn Prydain. I.b": "neu Golofn Prydain",
    "Rheithiad Xii": "Rheithiad XII", "Colofn Adlaw Iil Triban Milwr-": "Colofn Adlaw III. Tribann Milwr", "Rheithiad Xiii": "Rheithiad XIII",
    "Colofn Adlaw Iv": "Colofn Adlaw IV", "Tribann Cyrch, Nbu Tribann Moroanwg": "Tribann Cyrch, neu Dribann Morganwg", "Rheithiad Xiv": "Rheithiad XIV",
    "Rheithiad Xv": "Rheithiad XV", "Colofn Adlaw Vi": "Colofn Adlaw VI", "Tk4eth0pyn": "Traethodyn",
    "A Bfenir Honn yn Well Na'r Wastad at Draethodyn": "a fernir honn yn well na'r wastad at draethodyn",
    "Rheithiad Xvi": "Rheithiad XVI", "Colofn Adlaw Vil Probst Cyfnbwidiog": "Colofn Adlaw VII. Proest Cyfnewidiog", "Rheithud Xvii": "Rheithiad XVII",
    "Colofn Adlaw Viii": "Colofn Adlaw VIII", "Proest Cadwtnodl": "Proest Cadwynodl", "Rheithiad Xviii": "Rheithiad XVIII", "Colofn Adlaw Ix": "Colofn Adlaw IX",
    "Rheithiad Xix": "Rheithiad XIX", "Colofn Adlaw X, Hyppynt, Nbu Lostodyn, Nbu'r Golofn Fraith, Nbu Awdl Losgyrniog": "Colofn Adlaw X. Hyppynt, neu Lostodyn, neu'r Golofn Fraith, neu Awdl Losgyrniog",
    "Rheithiad Xx": "Rheithiad XX", "Colofn Adtaw Xi": "Colofn Adlaw XI", "Ujiiigtbch, Nu Awpl Ddwtihg, Nsu Fforchawbl": "Cyrch a Chwta, neu Awdl Ddwbl, neu Fforchawdl",
    "Mr. Slon Bwttwn": "Mr. Sion Bwttwn", "Colofn Adlaw Xi L , Cadwynoyrch": "Colofn Adlaw XII. Cadwyngyrch", "Rheithiad Xxii": "Rheithiad XXII",
    "Colofn Adlaw Xiil Bn6lyn": "Colofn Adlaw XIII. Englyn", "Rheithiad Xxnl Colofn Ablaw Xiv": "Rheithiad XXIII. Colofn Adlaw XIV",
    "Cynoog": "Cyngog", "Rheithiad Xxiy": "Rheithiad XXIV", "Colofn Adlaw Xv": "Colofn Adlaw XV", "Tejdiv;faiinie'vahyobdd Lefn": "",
    "Liiyma Ddosparth ar Fesurau Cerdd Datod": "Llyma Ddosparth ar Fesurau Cerdd Dafod", "Lolo Morganw": "", "Lolo. Moeoavw": "", "Lolo Moaoanwo": "",
    "Lolo Moaoamwo": "", "Molo Morganwo": "", "Hedwau Mesuk Cywydd": "Henwau Mesur Cywydd", "Xplicit": "Explicit",
    "Cynnwysdrem a y Cynguanbddion": "Cynnwysdrem ar y Cynghaneddion", "Ologyrnach": "Clogyrnach", "Dyrip, Neu Garol": "Dyri, neu Garol",
    "Wo Moroanwf": "", "Cynnwtsdrbm ar Gynghanbddau Ewinog": "Cynnwysdrem ar Gynghaneddau Ewinog",
    "Traether Bellach am Feiau ag Anafau Cbrdd Dafod": "Traether bellach am Feiau ag Anafau Cerdd Dafod",
}


def fix_heads(paras):
    """Mend the headings by `HEAD_CYF`; a heading that ends "sonier am" (let us speak of) takes the short lines after it
    (None in `HEAD_CYF`: the rest of a heading the scan split)."""
    out = []
    for p in paras:
        if out and out[-1].startswith("## ") and re.search(r"\b(am|yn|o Barth)$", out[-1]) and len(p) < 45 and not p.endswith("."):
            out[-1] += " " + (p[3:] if p.startswith("## ") else p)
            continue
        if p.startswith("## "):
            h = p[3:]
            if h in HEAD_CYF:
                z = HEAD_CYF[h]
                if z is None:
                    if out and out[-1].startswith("## "):
                        out[-1] += " " + h
                    continue
                if z == "":
                    out.append({"Lolo Morganw": "Iolo Morganwg", "Lolo. Moeoavw": "Iolo Morganwg", "Lolo Moaoanwo": "Iolo Morganwg",
                                "Lolo Moaoamwo": "Iolo Morganwg", "Molo Morganwo": "Iolo Morganwg", "Wo Moroanwf": "Iolo Morganwg"}.get(h, h))
                    continue
                p = "## " + z
        out.append(p)
    for a, z in (("sonier am Bhyw", "sonier am Ryw"), ("Y Dr^n ar Chffiawn Ddyfalu^ A Hynny", "y Drefn ar Gyfiawn Ddyfalu, a hynny"),
                 ("Brif Berthynas", "brif berthynas")):
        out = [x.replace(a, z) if x.startswith("## ") else x for x in out]
    return out


def build_cyfrinach(bdir, lib_cy):
    L = open(os.path.join(bdir, "iolo-cyfrinach-beirdd", "cyfrinachbeirdd00willgoog_djvu.txt"), encoding="utf-8", errors="replace").read().split("\n")
    L = [re.sub(r"\s+", " ", l).strip() for l in L]
    vocab = counter(lib_cy) + collections.Counter(w.lower() for l in L for w in re.findall(r"[\w’'-]+", l))
    starts = []
    for k, p in enumerate(CYF_PARTS):
        if p[3] is None:     # the long Simwnt Fychan part is halved at a paragraph near its middle
            starts.append(None)
            continue
        starts.append(next(i for i in range((starts[k - 1] or 0) + 1 if k else 0, len(L)) if re.search(p[3], L[i])))
    end = next(i for i, l in enumerate(L) if re.search(r"[©D]IWED[DO]\.", l) and i > starts[-1])
    chapters, allp = [], []
    for k, (pid, en, cy, _) in enumerate(CYF_PARTS):
        if starts[k] is None:
            continue
        nxt = next((s for s in starts[k + 1:] if s is not None), end + 1)
        lines, top = [], 0
        for l in L[starts[k]:nxt]:
            if not l:
                continue
            if l == "Google" or re.fullmatch(r"\d{1,3}|[ivxlc]{1,5}", l):
                top = 2          # the running head at the top of the next page
                continue
            if cyf_junk(l):
                continue
            if top and len(l) < 34 and len(l.split()) <= 3 and not re.match(r"\d+\.|[IVXL]+\.", l):
                top -= 1
                continue
            top = 0
            lines.append(l)
        paras = fix_heads(cyf_paras(lines, vocab))
        allp.append([pid, en, cy, paras])
    # halve Simwnt Fychan
    for k, (pid, en, cy, paras) in enumerate(allp):
        if pid == "simwnt-fychan-1":
            tot = sum(len(p.split()) for p in paras)
            run, cut = 0, len(paras) // 2
            for j, p in enumerate(paras):
                run += len(p.split())
                if run >= tot * 0.5 and j > 3 and not p.startswith("## ") and re.search(r"[\.:]$", p):
                    cut = j + 1
                    break
            nx = next(p for p in CYF_PARTS if p[0] == "simwnt-fychan-2")
            allp.insert(k + 1, [nx[0], nx[1], nx[2], paras[cut:]])
            allp[k][3] = paras[:cut]
            break
    flat = [p for x in allp for p in x[3]]
    # the speller learns only from Welsh printed in the same age and spelling: the Iolo Manuscripts (1848) and Barddas
    modern = []
    for name in ("iolo-manuscripts.json", "barddas.json"):
        for c in json.load(open(os.path.join(OUTDIR, name), encoding="utf-8"))["chapters"]:
            modern.extend(p for p in c.get("welsh", []) if not p.startswith("## "))
    spell = collections.Counter(w.lower() for p in modern for w in re.findall(r"[^\W\d_]+", p))
    mended, done = mend_list(flat, lib_cy, spell)
    mended = [re.sub(r"^\W{0,3}\w?[\\/|]\s+", "", p) for p in mended]
    mended = [re.sub(r"^([A-Z])([A-Z]{3,})\b", lambda m: m.group(1) + m.group(2).lower(), p) for p in mended]
    pos = 0
    for pid, en, cy, paras in allp:
        n = len(paras)
        chapters.append({"id": pid, "en": en, "cy": cy, "welsh": [p for p in mended[pos:pos + n] if p.strip()], "english": [],
                         "sumEn": f"{en}: this part of Cyfrinach Beirdd Ynys Prydain (1829), in Welsh.",
                         "sumCy": f"{cy}: y rhan hon o Gyfrinach Beirdd Ynys Prydain (1829), yn Gymraeg."})
        pos += n
    return chapters, done


def cyf_paras(lines, vocab):
    """The 1829 print has no blank lines to trust: a paragraph ends at a short line that closes a sentence, before a
    numbered triad or rule, and at a heading (a line in capitals); runs of short lines opening in capitals are verse."""
    lines = [plain_accents(l, vocab) for l in lines]
    out, cur, verse = [], [], []

    def flush():
        if cur:
            out.append(("p", list(cur)))
            cur.clear()
        if verse:
            out.append(("v", list(verse)) if len(verse) >= 2 else ("p", list(verse)))
            verse.clear()
    for k, s in enumerate(lines):
        letters = re.sub(r"[^A-Za-z]", "", s)
        if len(letters) >= 4 and sum(ch.isupper() for ch in letters) >= 0.8 * len(letters) and len(s) < 70:
            flush()
            if out and out[-1][0] == "h" and not re.search(r"[\.;]$", out[-1][1]):
                out[-1] = ("h", out[-1][1] + " " + s)
            else:
                out.append(("h", s))
            continue
        nxt = lines[k + 1] if k + 1 < len(lines) else ""
        short = len(s) < 48
        if short and re.match(r"[A-Z‘'\"]", s) and not s.endswith("-") and (verse or (len(nxt) < 48 and re.match(r"[A-Z‘'\"]", nxt or "x"))) and not cur:
            verse.append(s)
            continue
        if verse:
            flush()
        if re.match(r"^\d{1,3}[\.,*]\s|^[IVXL]+\.\s", s) and cur:
            flush()
        cur.append(s)
        if short and re.search(r"[\.:!?]['\"]?$", s):
            flush()
    flush()
    paras = []
    for kind, v in out:
        if kind == "h":
            t = re.sub(r"[^\w\s,'’\.;:—-]", "", v).strip(" ,.;")
            paras.append("## " + title_case(t))
        elif kind == "v":
            paras.append("\n".join(v))
        else:
            t = I.join_prose(v, vocab)
            prev = paras[-1] if paras else ""
            if prev and not prev.startswith("## ") and "\n" not in prev and (prev.endswith("-") or not re.search(r"[\.\!\?:;\"”’\)\]]$", prev)) and re.match(r"[a-z]", t):
                paras[-1] = (prev[:-1] + t) if prev.endswith("-") and not prev.endswith("--") else prev + " " + t
            else:
                paras.append(t)
    return paras


# --- Dagrau yr Awen ------------------------------------------------------------------------------------------------------

def build_dagrau():
    raw = open(os.path.join(HERE, "dagrau_yr_awen_cy.txt"), encoding="utf-8").read().strip()
    paras = []
    for block in re.split(r"\n\s*\n", raw):
        block = block.strip()
        if block and not block.startswith("#!"):
            paras.append(block)
    return [{"id": "marwnad", "en": "Dagrau yr Awen: the elegy for Lewis Hopcyn", "cy": "Dagrau yr Awen: marwnad Lewis Hopcyn",
             "welsh": paras, "english": [],
             "sumEn": "Dagrau yr Awen, Iolo Morganwg’s elegy for the Glamorgan poet Lewis Hopcyn (1772), the whole poem in Welsh.",
             "sumCy": "Dagrau yr Awen, marwnad Iolo Morganwg i’r bardd o Forgannwg Lewis Hopcyn (1772), y gerdd gyfan yn Gymraeg."}]


def save(name, chapters):
    with open(os.path.join(OUTDIR, name), "w", encoding="utf-8") as f:
        json.dump({"chapters": chapters}, f, ensure_ascii=False, indent=1)
    for c in chapters:
        print(f'{name}: {c["id"]:18} cy {sum(len(p.split()) for p in c["welsh"]):6}  en {sum(len(p.split()) for p in c["english"]):6}')


def main(bdir):
    lib_cy, lib_en = lib_paras("welsh"), lib_paras("english")
    b, done_b = build_barddas(bdir, lib_cy, lib_en)
    save("barddas.json", b)
    c, done_c = build_cyfrinach(bdir, lib_cy)
    save("cyfrinach-beirdd.json", c)
    save("dagrau-yr-awen.json", build_dagrau())
    if "--stats" in sys.argv:
        for (a, z), n in (done_b + done_c).most_common(60):
            print(n, a, "->", z)


if __name__ == "__main__":
    main(sys.argv[1])
