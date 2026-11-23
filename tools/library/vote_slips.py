"""Mend scanning slips left in a library book by asking other scans of the same printed edition (23 November 2026).

    python3 tools/library/vote_slips.py <book id> <welsh|english> <mode> <scan.txt> [<scan.txt> ...] [--words <wordlist>]
                                        [--dry] [--log <file.tsv>]

Every word of the book is looked up in each other scan by its neighbours: the two words before it and the two after it
(or two and one), compared without case, stops or long s. Where they match, the word between them in that scan is that
scan's reading. A word is changed only to another reading of the same printed word, never to new wording:

  english  (a word list is given): the book's word is not an English word, a scan's reading is, and the two look alike
           (difflib ratio 0.5 or more). If no scan helps, a word with f for the long s (fequefter'd) becomes the s word
           when only that is an English word, in a paragraph that is mostly English.
  welsh    (no word list for old Welsh): at least two other scans agree on a reading that differs from the book's, more
           scans read it so than read the book's word, the reading is letters only, and it looks alike (ratio 0.6).
           A change that would only take a w out (Skene's special w, which the scans read as O, C or 6) is never made.

The book's stops, brackets and capitals are kept; only the letters of the word change. The log lists every change
(book, part, old, new, votes) for a hand check. Run it again after any make_*.py rebuild of the book.
"""
import collections, difflib, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LET = "A-Za-zÀ-ÿŵŷŴŶſ"
CORE = re.compile(rf"^([^{LET}]*)([{LET}][{LET}'’\-]*[{LET}]|[{LET}])([^{LET}]*)$")


NAMES = {"owain", "moneu", "beuder", "llan"}
SHORT = set("of to in is it we us he me my by be so no on or an as at do go if up ye lo oh ah am".split())
# Read by hand where the vote was wrong (the other scan's word was a real word, but not the printed one):
# (book, scanned word, the word before it) -> the printed word.
HAND = {
    ("iolo-poems-1794", "objecls", "rural"): "objects", ("iolo-poems-1794", "gavt", "ruthless,"): "gave",
    ("iolo-poems-1794", "fadt", "this"): "fact", ("iolo-poems-1794", "fowers", "-wonderful"): "powers",
    ("iolo-poems-1794", "chillM,", "And,"): "chill'd,", ("iolo-poems-1794", "Jhouts", "the"): "shouts",
    ("iolo-poems-1794", "fongy", "rural"): "song,", ("iolo-poems-1794", "Jiill", "Devil"): "still",
    ("iolo-poems-1794", "frowas", "The"): "frowns", ("iolo-poems-1794", "oivn,", "his"): "own,",
    ("iolo-poems-1794", "Flrtut", "And"): "Virtue", ("iolo-poems-1794", "flates", "the"): "states",
    ("iolo-poems-1794", "aiul", "worth"): "and", ("iolo-poems-1794", "Musi", "The"): "Muse",
    ("iolo-poems-1794", "fuft", "with"): "suff", ("iolo-poems-1794", "Devaftati've,", "and"): "Devastative,",
    ("iolo-poems-1794", "jiate", "connatural"): "state", ("iolo-poems-1794", "Mufet", "The"): "Muses",
    ("iolo-poems-1794", "loue,", "my"): "lone,", ("iolo-poems-1794", "loue", "my"): "lone", ("four-ancient-books", "Eachel,", "of"): "Rachel,", ("four-ancient-books", "Eome", "From"): "Rome",
}
ERRATA = re.compile(r"^(Page Line|ibid\.|\d+ \S+ .*\br\. )")   # the book's own errata list: kept as scanned


def norm(t):
    t = unicodedata.normalize("NFC", t).replace("ſ", "s").replace("’", "'").lower()
    return re.sub(rf"[^{LET}0-9']", "", t).strip("'")


def tokens(text):
    return [t for t in re.split(r"\s+", text) if t]


class Scan:
    def __init__(self, path):
        raw = open(path, encoding="utf-8", errors="replace").read()
        raw = re.sub(r"-\s*\n\s*", "", raw)          # a word broken over two lines
        self.tok = [t for t in tokens(raw) if norm(t)]
        self.n = [norm(t) for t in self.tok]
        self.left = collections.defaultdict(list)
        for i in range(2, len(self.n)):
            self.left[(self.n[i - 2], self.n[i - 1])].append(i)

    def reading(self, l2, l1, r1, r2):
        out = set()
        for i in self.left.get((l2, l1), ()):
            if i + 1 < len(self.n) and self.n[i + 1] == r1 and (r2 is None or (i + 2 < len(self.n) and self.n[i + 2] == r2)):
                out.add(self.tok[i])
        return out.pop() if len(out) == 1 else None


def w_glyph(core, r):
    """Skene prints w in a special letter that the scans read as d, C, O, G or 6: a change at such a letter of the
    book's word is most likely a w misread twice, so it is left for a hand check rather than voted."""
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, core, r).get_opcodes():
        if op != "equal" and (set(core[i1:i2]) & set("dCOG6Q0") or set(r[j1:j2]) & set("COG6Q0")):
            return True
    return False


BOOKWORDS = collections.Counter()


def own(core, words):
    """A name with its first letter misread (R as E or K, Ll as I or Il, rn as m) becomes the form that the book itself
    prints at least twice elsewhere, when the misread form is printed less often."""
    for a, b in (("E", "R"), ("K", "R"), ("Il", "Ll"), ("I", "Ll")):
        if core.startswith(a) and core[len(a):len(a) + 1].islower():
            c = b + core[len(a):]
            if words[c] >= 2 and words[c] > words[core]:
                return c
    c = re.sub(r"m$", "rn", core)
    if c != core and core[:1].isupper() and words[c] >= 2 and words[c] > words[core]:
        return c
    return None


def first_ok(core, r):
    """A capital read wrong is let change only in the usual ways (R read as E or K, W as AV or WT, l as I);
    a Welsh name stays as it is (Llan, Owain)."""
    if core.lower() in NAMES:
        return False
    if core[:1].lower() == r[:1].lower():
        return True
    return (core[:1], r[:1].upper()) in {("E", "R"), ("K", "R"), ("I", "L"), ("I", "S"), ("A", "W"), ("H", "L"), ("U", "L"),
                                         ("T", "I"), ("X", "X"), ("x", "X")} or core[:1].islower()


NU_ONLY = False      # --nu: only n read as u or u as n (for a book already made from two scans voting)


def nu_only(a, b):
    return len(a) == len(b) and a != b and all(x == y or {x, y} == {"n", "u"} for x, y in zip(a, b))


def ce_only(a, b):
    """The two differ only by c read as e or e as c, a slip that goes both ways in this type: three scans must agree."""
    return len(a) == len(b) and all(x == y or {x, y} == {"c", "e"} for x, y in zip(a, b))


def case_like(new, old):
    if old.isupper() and len(old) > 1:
        return new.upper()
    if old[:1].isupper():
        return new[:1].upper() + new[1:]
    return new.lower() if old.islower() else new


class English:
    def __init__(self, path, book):
        self.book = book
        self.w = {w.strip().lower() for w in open(path, encoding="utf-8") if w.strip()}
        self.corpus = None

    def common(self, w):
        """A word the library's other English books use three times or more: guards against the word list's odd words."""
        if self.corpus is None:
            cnt = collections.Counter()
            for fn in os.listdir(os.path.join(ROOT, "src", "library_texts")):
                if fn == self.book + ".json":
                    continue
                for c in json.load(open(os.path.join(ROOT, "src", "library_texts", fn), encoding="utf-8"))["chapters"]:
                    for p in c.get("english", []):
                        cnt.update(re.findall(r"[a-z']+", p.lower().replace("’", "'")))
            self.corpus = {w for w, n in cnt.items() if n >= 3}
        w = w.lower().replace("’", "'")
        return w in self.corpus or re.sub(r"'d$", "ed", w) in self.corpus or re.sub(r"(s|ed|ing|ly|'s)$", "", w) in self.corpus

    def known(self, w):
        w = w.lower().replace("’", "'")
        if w in self.w or w.replace("'", "") in self.w:
            return True
        b = re.sub(r"'(d|s|st|ll|n|t|ring|ry|rs|r)$", "", w)
        if b in self.w or re.sub(r"'d$", "ed", w) in self.w or re.sub(r"'st$", "est", w) in self.w:
            return True
        return bool(re.search(r"'", w)) and w.replace("'", "e") in self.w   # pow'r, heav'n, ev'ry


def long_s(core, E):
    """The long s is a small letter, never the last of a word, so only a small f before another letter is tried."""
    idx = [i for i, ch in enumerate(core[:-1]) if ch == "f"]
    if len(core) < 4:
        return None
    if not idx or len(idx) > 5:
        return None
    hits = set()
    for mask in range(1, 1 << len(idx)):
        x = list(core)
        for b, i in enumerate(idx):
            if mask >> b & 1:
                x[i] = "s"
        if E.known("".join(x)):
            hits.add("".join(x))
    return hits.pop() if len(hits) == 1 else None


def join_breaks(text, E, log, where):
    """A word broken at the end of a printed line ("com- panions", "tumult- uous") is joined again when the whole
    word is an English word and one of the two halves is not."""
    def f(m):
        a, b = m.group(1), m.group(2)
        if E.known(a + b) and not (E.known(a) and E.known(b)):
            log.append((*where, a + "- " + b, a + b, "line break", ""))
            return a + b
        return m.group(0)
    return re.sub(r"\b([A-Za-z]+)- ([a-z]+)\b", f, text)


def mend_para(text, scans, mode, E, log, where):
    if mode == "english":
        text = join_breaks(text, E, log, where)
    lines = text.split("\n")
    flat = [(li, k, t) for li, l in enumerate(lines) for k, t in enumerate(l.split(" "))]
    N = [norm(t) for _, _, t in flat]
    english_share = 0
    if E:
        ws = [n for n in N if re.fullmatch(r"[a-z']+", n)]
        english_share = sum(E.known(w) for w in ws) / max(1, len(ws))
    new = [list(l.split(" ")) for l in lines]
    for j, (li, k, tok) in enumerate(flat):
        m = CORE.match(tok)
        if not m or not N[j]:
            continue
        pre, core, post = m.groups()
        if mode == "english" and (E.known(core) or english_share < 0.7):
            continue
        reads = []
        if 2 <= j < len(flat) - 1:
            for S in scans:
                r = None
                if j + 2 < len(flat):
                    r = S.reading(N[j - 2], N[j - 1], N[j + 1], N[j + 2])
                if r is None:
                    r = S.reading(N[j - 2], N[j - 1], N[j + 1], None)
                if r is not None:
                    rm = CORE.match(r)
                    if rm:
                        reads.append(rm.group(2).replace("ſ", "s"))
        cand = None
        hand = HAND.get((where[0], tok, flat[j - 1][2] if j else ""))
        if hand:
            new[li][k] = hand
            log.append((*where, tok, hand, "by hand", ""))
            continue
        if mode == "english":
            good = collections.Counter(r for r in reads if r.lower() != core.lower() and E.known(r)
                                       and (len(r) > 2 or r.lower() in SHORT) and len(r) >= len(core) - 1
                                       and not (core.isupper() and len(core) > 1) and first_ok(core, r)
                                       and (E.common(r) or len(r) >= 6)
                                       and difflib.SequenceMatcher(None, r.lower(), core.lower()).ratio() >= 0.5)
            if good:
                cand, votes = good.most_common(1)[0][0], f"scans {len(reads)}"
            elif own(core, BOOKWORDS):
                cand, votes = own(core, BOOKWORDS), "book's own word"
            else:
                s = long_s(core, E) if not core.isupper() else None
                if s:
                    cand, votes = s, "long s"
        else:
            reads = [x for x in reads if "é" not in x]   # é is how one scan reads Skene's w
            c = collections.Counter(r.lower().replace("'", "’") for r in reads)
            same = c.get(core.lower(), 0)
            for r, n in c.most_common(1):
                if (n >= 2 and n > same and r != core.lower() and re.fullmatch(rf"[{LET}'’]+", r)
                        and difflib.SequenceMatcher(None, r, core.lower()).ratio() >= 0.6
                        and r.count("w") >= core.lower().count("w")
                        and not (ce_only(r, core.lower()) and (n < 3 or (core.endswith("c") and r.endswith("e"))))
                        and len(r) >= len(core) and not w_glyph(core, r)
                        and (not NU_ONLY or nu_only(r, core.lower()))):
                    forms = collections.Counter(x.replace("'", "’") for x in reads if x.lower().replace("'", "’") == r)
                    cand, votes = forms.most_common(1)[0][0], f"{n} of {len(reads)}"
                    if cand[:1].lower() == core[:1].lower():
                        cand = case_like(cand, core)
        if cand and FREQ is not None and votes != "by hand" and not freq_ok(core, cand):
            cand = None
        if cand and norm(cand).replace("-", "") != norm(core).replace("-", ""):
            log_ctx = " ".join(t for _, _, t in flat[max(0, j - 4):j + 5])
            if cand[:1].lower() == core[:1].lower() or votes == "long s":
                cand = case_like(cand, core)        # else the first letter was misread too: the scan's capital stands
            new[li][k] = pre + cand + post
            log.append((*where, core, cand, votes, log_ctx))
    return "\n".join(" ".join(l) for l in new)


BOOKWORDS_LOW = collections.Counter()
FREQ = None   # --freq: a Welsh vote stands only where the book and the library's other Welsh back it (scans that share slips)


def freq_ok(core, cand):
    """The new word is used more often than the old one, or the old one is rare and the change adds no li, ie, accent or '."""
    def f(w):
        w = w.lower()
        return BOOKWORDS_LOW.get(w, 0) + 2 * min(FREQ.get(w, 0), 50)
    o, n = f(core), f(cand)
    if n > o and n >= 3:
        return True
    added = lambda pat: len(re.findall(pat, cand.lower())) > len(re.findall(pat, core.lower()))
    return o <= 3 and not any(added(p) for p in (r"li", r"ie", r"[^a-zŵŷ]"))


def main(argv):
    global NU_ONLY, FREQ
    dry = "--dry" in argv
    NU_ONLY = "--nu" in argv
    if "--freq" in argv:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import make_tysilio
        FREQ = make_tysilio.lexicon()
    argv = [a for a in argv if a not in ("--dry", "--nu", "--freq")]
    words = logf = None
    if "--words" in argv:
        i = argv.index("--words"); words = argv[i + 1]; del argv[i:i + 2]
    if "--log" in argv:
        i = argv.index("--log"); logf = argv[i + 1]; del argv[i:i + 2]
    book, key, mode, paths = argv[0], argv[1], argv[2], argv[3:]
    E = English(words, book) if mode == "english" else None
    scans = [Scan(p) for p in paths]
    fn = os.path.join(ROOT, "src", "library_texts", book + ".json")
    data = json.load(open(fn, encoding="utf-8"))
    log = []
    for c in data["chapters"]:
        for p in c.get(key) or []:
            BOOKWORDS.update(m.group(2) for m in map(CORE.match, p.split()) if m)
            BOOKWORDS_LOW.update(m.group(2).lower() for m in map(CORE.match, p.split()) if m)
    for c in data["chapters"]:
        paras = c.get(key) or []
        for i, p in enumerate(paras):
            if p.startswith("## ") or p.startswith("@@") or ERRATA.match(p):
                continue
            paras[i] = mend_para(p, scans, mode, E, log, (book, c["id"]))
    print(f"{book} {key}: {len(log)} words mended", file=sys.stderr)
    if logf:
        with open(logf, "w", encoding="utf-8") as f:
            f.writelines("\t".join(r) + "\n" for r in log)
    if not dry:
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
