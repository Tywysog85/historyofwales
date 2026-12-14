"""Two more English-only books for the library (englishOnly=True in src/library.py), from archive.org scans.

    python3 tools/library/make_english_books2.py <scans dir>     (the dir holds <id>/<id>_chocr.html.gz)

writes src/library_texts/prichard-eastern-origin.json and rhys-welsh-philology.json:

  J. C. Prichard, The Eastern Origin of the Celtic Nations (Oxford, 1831)   easternoriginof00pric, vote: easternoriginof00pricuoft
  John Rhys, Lectures on Welsh Philology (London, 1877, 1st edition)        lecturesonwelsh00rhysgoog

The reading of the scan is make_english2.py's (hOCR lines with type size and place): running heads, page figures,
signatures and catchwords go, the footnotes (the small type at the foot of the page) are dropped with their marks, and
paragraphs run on over the pages. The two Prichard scans vote word by word. Then the scan slips are mended, more
carefully than in make_english2: these books are full of Cymraeg, Irish, Latin and Sanskrit words, so a word is only
changed when the usual scan slips turn it into a word the library's English uses, and never a word the library's
Cymraeg uses. The Sanskrit (Devanagari) and Greek letters cannot be read by the scan: a word of them is shown "[…]".
Parts are runs of the book's own chapters (lectures) of ~7,000-12,000 words, a long one cut at a paragraph.
Left out: the title pages, contents, errata, Rhys's Additions and Corrections and his Index (page references).
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import en_spell                                   # noqa: E402
import make_english2 as E2                        # noqa: E402

OUTDIR = E2.OUTDIR

# (leaf of the scan, a regex for the block that opens it, title, Welsh title)
CH_PRICHARD = [
    (9, None, "Advertisement", "Hysbysiad"),
    (19, None, "Introduction", "Rhagymadrodd"),
    (45, None, "Chapter I: The Permutation of Consonants in the Celtic Languages",
     "Pennod I: Cyfnewid y cytseiniaid yn yr ieithoedd Celtaidd"),
    (62, None, "Chapter II: Letters Interchanged Between the Celtic and Other Languages",
     "Pennod II: Llythrennau sy’n cyfnewid rhwng yr ieithoedd Celtaidd a’r lleill"),
    (83, None, "Chapter III: The Common Words of the Celtic and Other Indo-European Languages",
     "Pennod III: Geiriau cyffredin yr ieithoedd Celtaidd a’r ieithoedd Indo-Ewropeaidd eraill"),
    (109, None, "Chapter IV: The Personal Endings of the Verbs", "Pennod IV: Terfyniadau personol y berfau"),
    (128, None, "Chapter V: The Personal Pronouns", "Pennod V: Y rhagenwau personol"),
    (157, None, "Chapter VI: The Tenses and Moods of the Verbs", "Pennod VI: Amserau a moddau’r berfau"),
    (180, None, "Chapter VII: The Verb Substantive and the Celtic Verbs", "Pennod VII: Y ferf ‘bod’ a’r berfau Celtaidd"),
]

CH_RHYS = [
    (15, None, "Preface", "Rhagair"),
    (21, None, "Lecture I: Glottology, Grimm’s Law and the Celtic Languages",
     "Darlith I: Ieithyddiaeth, Deddf Grimm a’r ieithoedd Celtaidd"),
    (56, None, "Lecture II: Welsh Consonants", "Darlith II: Cytseiniaid y Gymraeg"),
    (110, None, "Lecture III: Welsh Vowels", "Darlith III: Llafariaid y Gymraeg"),
    (160, None, "Lecture IV: A Sketch of the History of the Welsh Language", "Darlith IV: Braslun o hanes yr iaith Gymraeg"),
    (219, None, "Lecture V: History of the Welsh Alphabet", "Darlith V: Hanes yr wyddor Gymraeg"),
    (292, None, "Lecture VI: Ogams and Ogmic Inscriptions", "Darlith VI: Ogamau ac arysgrifau Ogam"),
    (349, None, "Lecture VII: The History of the Ogmic Alphabet", "Darlith VII: Hanes yr wyddor Ogam"),
    (399, None, "Appendix A: Our Early Inscriptions", "Atodiad A: Ein harysgrifau cynnar"),
    (435, r"MA[CG]{2}U", "Appendix B: Maccu, Mucoi, Maqvi, Macwy", "Atodiad B: Maccu, Mucoi, Maqvi, Macwy"),
    (440, r"METALS", "Appendix C: Some Welsh Names of Metals and Articles Made of Metal",
     "Atodiad C: Rhai enwau Cymraeg ar fetelau a phethau o fetel"),
]

BOOKS = [
    dict(name="prichard-eastern-origin", scans=["easternoriginof00pric", "easternoriginof00pricuoft"], body=76, foot=0.87,
         end=211, skip=set(range(13, 19)), rh=r"^\W*\d*\W*(EASTERN|THE CELTIC|ADVERTISEMENT|INTRODUCTION)\b.*$", chapters=CH_PRICHARD,
         other=dict(lo=9, hi=212)),
    dict(name="rhys-welsh-philology", scans=["lecturesonwelsh00rhysgoog"], body=88, foot=0.92, end=453, skip={19, 20},
         rh=r"^\W*\d*\W*(LECTURES? ON|LECTURE [IVX]+[.,]? ?\d|APPENDIX|PREFACE)\b.*$", chapters=CH_RHYS),
]

# the book's own heading at the top of each unit
HEADS = {
    "prichard-eastern-origin": [c[2] for c in CH_PRICHARD],
    "rhys-welsh-philology": [c[2] for c in CH_RHYS],
}

# letters the scan makes of Devanagari and Greek type: a word with these, or a jumble of capitals inside a word, is "[…]"
ODD = re.compile(r"[\^|<>{}\\~°•■□▪¬¦¶†‡%#@$£¥©®™«»¤¢!]|[a-z][A-Z]|^[^A-Za-z\d]*[bcdfghjklmnpqrstvwxz]{5,}[^A-Za-z]*$")
TOKEN = re.compile(r"\S+")
KEEP_SIGN = {"&", "=", "+", "—", "/", "§", "*", "&c.", "&c", "…", "–", "-"}
FULL = {"on": True}        # Prichard: Greek and Devanagari throughout; Rhys: only the plainest specks


def unreadable(w, M):
    core = re.sub(r"^[\"'“‘(\[*]+|[\"'”’)\].,;:!?—\-]+$", "", w)
    if not core or re.fullmatch(r"[\d.,—\-–]+|&c|[IVXLCivxlc]+|\d+(st|nd|rd|th|d)|[=+&/§*]+", core):
        return False
    lw = core.lower()
    if M.both[lw] >= 2 or M.cy[lw] >= 2 or (M.own[lw] >= 3 and not ODD.search(core)):
        return False
    if re.fullmatch(r"[nmbdgthv]{1,2}[A-Z][a-z]+", core):        # Irish eclipsis: mBerchon, nGael
        return False
    if ODD.search(core) or not re.search(r"[A-Za-zÀ-ſ]", core) or re.search(r"\d", core) and re.search(r"[A-Za-z]", core):
        return True
    if not FULL["on"]:
        return False
    if re.search(r"[\]\[=+]", core):
        return True
    if len(core) >= 3 and core.isupper() and lw not in M.both:      # SKO, TPT: Devanagari read as capitals
        return True
    letters = re.sub(r"[^a-zà-ſ]", "", lw)
    return any(M.bigrams[a + b] < 3 for a, b in zip(letters, letters[1:]))   # awjp, Tvvyj: Greek read as Latin letters


def pre(w, M):
    """Plain slips before the test: words run together at a capital, a note figure stuck to a word, a lone speck.
    Rhys's italic t is read as ¢ (¢eyrn, Catoti¢irni): put back where that makes a word of the book."""
    if "¢" in w:
        t = w.replace("¢", "t")
        core = re.sub(r"[^A-Za-z]", "", t).lower()
        if M.own[core] or M.both[core] or M.cy[core]:
            w = t
    m = re.fullmatch(r"([A-Za-z]{3,}[a-z])([A-Z][a-z]+)([.,;:]?)", w)
    if m and M.both[m.group(1).lower()] >= 20 and not re.fullmatch(r"Ma?c|Ap|Ab", m.group(1)):
        return [m.group(1), m.group(2) + m.group(3)]
    m = re.fullmatch(r"([A-Za-z]{3,})['’]?\d{1,2}([.,;:]?)", w)
    if m and M.both[m.group(1).lower()] >= 2:
        return [m.group(1) + m.group(2)]
    if not re.search(r"[A-Za-z\d]", w) and w not in KEEP_SIGN and not re.fullmatch(r"[\"'“”‘’()\[\].,;:—\-…*]+", w):
        return []
    return [w]


def mark_garbled(s, M):
    out = []
    for w0 in TOKEN.findall(s):
        for w in pre(w0, M):
            if unreadable(w, M):
                if not out or out[-1] != "[…]":
                    out.append("[…]")
            else:
                out.append(w)
    s = " ".join(out)
    s = re.sub(r"(\[…\][\s,;:—\-]*){2,}", "[…] ", s)
    return re.sub(r"[ \t]{2,}", " ", s).strip()


class Mender(E2.Mender):
    """make_english2.Mender, made careful for books of word lists in many languages."""

    def __init__(self, own):
        super().__init__(own)
        vocab = self.vocab
        cy = self.cy

        def fix(m):
            w = m.group(0)
            lw = w.lower()
            if len(lw) < 4 or vocab[lw] or cy[lw] or self.own[lw] >= 2:
                return w
            cands = {}
            for v in en_spell._ocr(lw):
                if vocab[v] >= 5 and not cy[lw]:
                    cands[v] = vocab[v]
            if not cands:
                return w
            v = max(cands, key=cands.get)
            return v[0].upper() + v[1:] if w[0].isupper() else v
        self.fix = lambda m: m.group(0)       # no spelling changes: old forms (faeder, mata) are not slips
        self.bigrams = collections.Counter()
        for src in (vocab, cy, self.own):
            for w, c in src.items():
                if c >= 2:
                    for a, b in zip(w, w[1:]):
                        self.bigrams[a + b] += 1

    def split_runs(self, s):
        both, cy = self.both, self.cy

        def one(m):
            w = m.group(0)
            lw = w.lower()
            if len(lw) < 8 or both[lw] or cy[lw]:
                return w
            m2 = re.fullmatch(r"([a-z]{3,})([A-Z][a-z]{2,})", w)
            if m2 and both[m2.group(1).lower()] >= 20 and both[m2.group(2).lower()] >= 20:
                return m2.group(1) + " " + m2.group(2)
            for i in range(2, len(lw) - 2):
                a, b = lw[:i], lw[i:]
                if both[a] >= (200 if len(a) < 4 else 30) and both[b] >= (200 if len(b) < 4 else 30):
                    return w[:i] + " " + w[i:]
            return w
        return re.sub(r"[A-Za-z]+", one, s)

    def __call__(self, s, verse=False):
        return mark_garbled(super().__call__(s, verse), self)


DROP_CAP = {"A HE": "The", "X HE": "The", "Tars": "This", "Ir": "If", "IMaNY": "Many"}

FIX = [
    ("rhys-welsh-philology", r"the terms arly, Old", "the terms Early, Old"),
]


def main(S):
    E2.BOOKS = BOOKS                # the Mender leaves these two books out of the library's English
    raw = {}
    for bk in BOOKS:
        raw[bk["name"]] = E2.build(bk, S)
        if bk.get("other"):
            o = bk["other"]
            pages = E2.parse_hocr(os.path.join(S, bk["scans"][1], bk["scans"][1] + "_chocr.html.gz"))
            bk["_other"] = E2.run_on(E2.page_blocks(pages, o["lo"], o["hi"], bk["foot"], bk["body"], bk["rh"], ()))
    own = [it[1] for v in raw.values() for it in v if it[0] == "para"]
    M = Mender(own)
    for bk in BOOKS:
        FULL["on"] = bk["name"].startswith("prichard")
        items = raw[bk["name"]]
        if bk.get("_other"):
            items = E2.vote_scans(items, bk["_other"], M.known)
        units = []
        for (en, cy, its), h in zip(E2.chapters_of(bk, items), HEADS[bk["name"]]):
            ps = ["## " + h] + E2.render(bk, its, M)
            out = []
            for p in ps:
                if out and not out[-1].startswith("## ") and "\n" not in p and p[:1].islower() and not re.search(r"[.?!:]$", out[-1]):
                    out[-1] = (out[-1][:-1] + p) if out[-1].endswith("-") else out[-1] + " " + p
                    continue
                for b, a, z in FIX:
                    if b == bk["name"]:
                        p = re.sub(a, z, p)
                p = p.strip()
                m = re.match(r"^(A HE|X HE|Tars|Ir|IMaNY)(?= [a-z])", p)
                if m:
                    p = DROP_CAP[m.group(1)] + p[m.end():]
                p = re.sub(r"^([A-Z])([A-Z]+)(?= [a-z])", lambda m: m.group(1) + m.group(2).lower(), p)
                if p and p not in ("[…]",) and len(re.sub(r"\[…\]|\W", "", p)) >= 2:
                    out.append(p)
            units.append((en, cy, out))
        chs, used = [], set()
        for g in E2.chunk(units):
            en, cy = E2.name_group(g)
            pid = E2.slug(g[0][0])
            while pid in used:
                pid += "-2"
            used.add(pid)
            chs.append({"id": pid, "en": en, "cy": cy, "english": g[2]})
        fn = os.path.join(OUTDIR, bk["name"] + ".json")
        json.dump({"chapters": chs}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(bk["name"], len(chs), "parts:", [E2.wc(c["english"]) for c in chs], "words:", sum(E2.wc(c["english"]) for c in chs))


if __name__ == "__main__":
    main(sys.argv[1])
