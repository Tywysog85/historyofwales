"""Rebuild four old English books about Wales for the library (englishOnly=True in src/library.py) from archive.org scans.

    python3 tools/library/make_english2.py <fulltext dir>            (the dir holds <id>/<id>_chocr.html.gz)
    python3 tools/library/make_english2.py <fulltext dir> --cands    (also print sentences to read for CUTS)

writes src/library_texts/cymry-of-76.json, church-of-the-cymry.json, ecclesiastical-antiquities.json, gomer.json:

  Alexander Jones, The Cymry of '76 (New York, 1855)                    cymryof76orwelsh00jone
  William Hughes, A History of the Church of the Cymry (London, 1894)    historyofchurcho0000revw_t3x0
  John Williams (ab Ithel), The Ecclesiastical Antiquities of the Cymry (London, 1844)
                                                                         ecclesiasticalan00willuoft, vote: ecclesiasticalan00will
  John Williams, Gomer; or, A Brief Analysis of the Language and Knowledge of the Ancient Cymry (London, 1854)
                                                                         gomerorbriefanal00willuoft

The scans' hOCR (archive.org "_chocr.html.gz") gives each printed line with its type size and place on the page, so
the page can be read as a printer set it: the running head (first line, with a page figure) and the page figure or
signature at the foot are dropped; footnotes are the paragraphs at the foot of a page in smaller type than the page's
body (`foot` in BOOKS) and are dropped; lines set in from both margins are verse and keep their line breaks; a short
line in capitals or larger type is a heading. Paragraphs run on across pages where a sentence does. Then the scan
slips are mended: where a second scan exists the two vote (make_enwogion.vote), then make_enwogion.mend, words run
together are parted (make_enwogion.segment), and en_spell mends lower-case words the library's English never uses.
Chapters start at the book's own heads (`chapter` in BOOKS); parts are runs of chapters of ~7,000-12,000 words, long
chapters cut at a paragraph. Words unkind to a figure of Welsh history, the Druids, Arthur, Brutus or Iolo are left
out with "…" (`CUTS`: first words and last words of each passage; the script stops if one no longer matches).
"""
import collections, gzip, html, json, os, re, statistics, sys
if os.environ.get('PYTHONHASHSEED') != '0':      # speller ties follow set order:
    os.environ['PYTHONHASHSEED'] = '0'           # fix it so every run is the same
    os.execv(sys.executable, [sys.executable] + sys.argv)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import en_spell                                   # noqa: E402
import make_enwogion as EN                        # noqa: E402

OUTDIR = os.path.join(HERE, "..", "..", "src", "library_texts")


# ----------------------------------------------------------------------------------------------------------------------
# the scan, line by line

def parse_hocr(path):
    """[page] -> [paragraph] -> [(text, size, x0, y0, x1, y1)]"""
    raw = gzip.open(path, "rt", encoding="utf-8").read()
    pages = []
    for pg in raw.split('<div class="ocr_page"')[1:]:
        paras = []
        for par in pg.split('<p class="ocr_par"')[1:]:
            lines = []
            for ln in par.split('<span class="ocr_line"')[1:]:
                m = re.search(r"bbox (\d+) (\d+) (\d+) (\d+);.*?x_size ([\d.]+)", ln)
                ws = []
                for w in ln.split('<span class="ocrx_word"')[1:]:
                    w = w[w.index(">") + 1:]
                    w = html.unescape(re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", w)))
                    if w:
                        ws.append(w)
                if m and ws:
                    x0, y0, x1, y1, xs = m.groups()
                    lines.append((" ".join(ws), round(float(xs)), int(x0), int(y0), int(x1), int(y1)))
            if lines:
                paras.append(lines)
        pages.append(paras)
    return pages


ROMAN_W = r"[IVXLCivxlc1l]{1,7}\.?"
FOOT_MARK = re.compile(r"^[\s\"'“‘(]*(\*|†|‡|§|\|\||¶|t\s|f\s|J\s|%|\d{1,2}[\s.,)]|\(\d+\)|[a-d]\s)")


def is_running_head(t):
    ws = t.split()
    if not ws or len(ws) > 10:
        return False
    if re.fullmatch(r"[\W\d]*\d+[\W\d]*", t) or re.fullmatch(r"\W*" + ROMAN_W + r"\W*", t):
        return True
    first, last = ws[0], ws[-1]
    num = re.compile(r"^[\W]*(\d{1,3}|" + ROMAN_W + r")[\W]*$")
    letters = re.sub(r"[^A-Za-z]", "", t)
    caps = letters and sum(c.isupper() for c in letters) >= 0.7 * len(letters)
    return bool((num.match(first) or num.match(last)) and (caps or len(ws) <= 6))


def page_blocks(pages, lo, hi, foot, body, rh=None, skip=()):
    """The book's pages lo..hi as blocks: (kind, text) with kind 'head', 'para' (lines joined later), 'verse'."""
    out = []
    for pno in range(lo, hi):
        if pno in skip:
            continue
        pg = pages[pno]
        lines = [(k, l) for k, pa in enumerate(pg) for l in pa]
        big = [l for _, l in lines if len(l[0].split()) >= 3]
        if not big:
            continue
        bl = [l for l in big if abs(l[1] - body) <= 0.06 * body] or big
        left = statistics.median(l[2] for l in bl)
        rights = sorted(l[4] for l in bl)
        right = rights[int(len(rights) * 0.85)]
        width = max(1, right - left)
        # running head and page figure at the top; figure or signature at the foot
        while lines and (is_running_head(lines[0][1][0]) or rh and re.match(rh, lines[0][1][0].strip())) \
                and lines[0][1][3] < 0.25 * lines[-1][1][5] + 400 and lines[0][1][1] < 1.15 * body:
            lines.pop(0)
        while lines and re.fullmatch(r"[\W\d]*\d+[\W\d]*|[A-Z]{1,2}\.?( ?\d)?|[a-z] ?\d|\W+", lines[-1][1][0].strip()):
            lines.pop()
        # footnotes: the run of lines in small type at the foot of the page
        if foot:
            sizes = collections.Counter(l[1] for _, l in lines if l[1] < 1.15 * body)
            n = sum(sizes.values()) or 1
            ref = max([z for z, c in sizes.items() if c >= 0.2 * n] or [body])
            ys = [l[3] for _, l in lines]
            gaps = sorted(b - a for a, b in zip(ys, ys[1:]) if b > a)
            step = gaps[len(gaps) // 2] if gaps else 60
            k = len(lines)
            odd = 0
            while k > 0:
                z = lines[k - 1][1][1]
                if z < foot * ref:
                    k -= 1
                elif odd == 0 and k > 1 and lines[k - 2][1][1] < foot * ref:
                    k -= 1
                    odd += 1
                else:
                    break
            if k < len(lines):
                first = lines[k][1]
                gap = first[3] - lines[k - 1][1][3] if k > 0 else 999
                if gap > 1.45 * step or FOOT_MARK.match(first[0]) or statistics.median(l[1] for _, l in lines[k:]) < (foot - 0.04) * ref:
                    lines = lines[:k]
            # where the scan gives one size to the whole page: footnotes are set closer, below a wider gap
            bottom = lines[-1][1][5] if lines else 0
            one = lines and collections.Counter(l[1] for _, l in lines).most_common(1)[0][1] >= 0.95 * len(lines)
            for k in range(1, len(lines) if one else 0):
                l, up = lines[k][1], lines[k - 1][1]
                if l[3] < 0.45 * bottom or l[3] - up[3] <= 1.35 * step:
                    continue
                below = [b[3] - a[3] for (_, a), (_, b) in zip(lines[k:], lines[k + 1:]) if b[3] > a[3]]
                tight = below and statistics.median(below) < 0.9 * step
                if tight and (FOOT_MARK.match(l[0]) or l[0][:1].islower()) or not below and FOOT_MARK.match(l[0]):
                    lines = lines[:k]
                    break
        # blocks
        prev_k = None
        for k, l in lines:
            t, size, x0, y0, x1, y1 = l
            t = t.strip()
            if not t:
                continue
            letters = re.sub(r"[^A-Za-z]", "", t)
            caps = not re.search(r"[a-z]", letters) if letters else True
            centred = x0 > left + 0.08 * width and x1 < right - 0.08 * width
            if (size >= 1.15 * body and len(t.split()) <= 14) or (caps and len(t.split()) <= 14 and len(letters) >= 4
                                                                  and (centred or len(letters) >= 0.6 * len(t.replace(" ", "")))):
                if out and out[-1][0] == "head" and out[-1][2] == pno and prev_k is not None and k - prev_k <= 1:
                    out[-1] = ("head", out[-1][1] + " " + t, pno)
                else:
                    out.append(("head", t, pno))
                prev_k = k
                continue
            verse = x0 > left + 0.04 * width and x1 < right - 0.12 * width and len(t.split()) >= 2
            indent = x0 > left + 0.025 * width
            new_par = (k != prev_k) or (indent and out and out[-1][0] == "para" and re.search(r"[.?!:”\"']$", out[-1][1][-1]))
            prev_k = k
            if verse and size < body * 0.97:
                if out and out[-1][0] == "verse" and out[-1][2] in (pno, pno - 1) and k == out[-1][3]:
                    out[-1][1].append(t)
                else:
                    out.append(("verse", [t], pno, k))
                continue
            if new_par or not out or out[-1][0] != "para":
                out.append(("para", [t], pno))
            else:
                out[-1][1].append(t)
        out.append(("page", None, pno))
    return out


def join_lines(ls):
    t = ""
    for s in ls:
        s = s.strip()
        if t.endswith("-") and not t.endswith("--") and s[:1].islower():
            t = t[:-1] + s
        elif t.endswith("-") and s[:1].isupper() and len(t) > 1 and t[-2].isalpha():
            t = t + s                       # Llan- Gadwaladr: keep the hyphen
        else:
            t = (t + " " + s).strip()
    return t


def run_on(blocks):
    """(kind, text, page): paragraphs and verse; a paragraph broken by a page (no full stop at its end) runs on."""
    out = []
    open_para = False
    for b in blocks:
        kind, pno = b[0], b[2]
        if kind == "page":
            continue
        if kind == "head":
            out.append(["head", b[1], pno])
            open_para = False
            continue
        if kind == "verse":
            out.append(["verse", list(b[1]), pno])
            continue
        t = join_lines(b[1])
        last = out[-1] if out else None
        if last and last[0] == "para" and last[2] == pno and t[:1].islower() and not re.search(r"[.?!:;”\"']\s*$", last[1]):
            last[1] = (last[1][:-1] + t) if last[1].endswith("-") else (last[1] + " " + t)
            continue
        if last and last[0] == "para" and open_para and last[2] != pno and \
                (t[:1].islower() or not re.search(r"[.?!:”\"']\s*$", last[1])):
            if last[1].endswith("-") and t[:1].islower():
                last[1] = last[1][:-1] + t
            else:
                last[1] = last[1] + " " + t
        else:
            out.append(["para", t, pno])
        open_para = True
    return out


# ----------------------------------------------------------------------------------------------------------------------
# mending

FOOTREF = [
    (re.compile(r"(?<=[\w.,;:”\"’')\]])\s?[*†‡§¶|]+(?=[\s,.;:)”\"]|$)"), ""),
    (re.compile(r"(?<=[a-z][.,;:”\"’)])[!’'¹²³⁴⁵⁶⁷⁸⁹]+(?=\s|$)"), ""),
    (re.compile(r"(?<=[a-z][.,;:”\"’)])\d{1,2}(?=\s+[A-Z“\"(]|$)"), ""),
    (re.compile(r"(?<=[a-z]{3})[*†‡§]\s"), " "),
    (re.compile(r"(?<=[a-z][.,;:”\"’)])[ftJ%°§|]{1,2}(?=\s|$)"), ""),
    (re.compile(r"(?<=[.,;:])\s?[“\"]?[ft](?=\s|$)"), ""),
    (re.compile(r"(?<=[a-z][.,;:”\"’)]) (II|\|\||\|)(?=\s|$)"), ""),
]


def clean(s):
    for a, b in FOOTREF:
        s = a.sub(b, s)
    s = s.replace("ſ", "s").replace("ﬁ", "fi").replace("ﬂ", "fl")
    s = re.sub(r"\s—\s?|—\s", "—", s) if False else s
    return s


class Mender:
    def __init__(self, own_texts):
        self.vocab = collections.Counter()      # the English of the library's other books (never these four)
        for f in os.listdir(OUTDIR):
            if f.endswith(".json") and f[:-5] not in [b["name"] for b in BOOKS] + [EN.NAME]:
                for ch in json.load(open(os.path.join(OUTDIR, f), encoding="utf-8"))["chapters"]:
                    for p in ch.get("english", []):
                        self.vocab.update(w.lower() for w in re.findall(r"[A-Za-z']+", p))
        self.own = collections.Counter()
        for t in own_texts:
            self.own.update(w.lower() for w in re.findall(r"[A-Za-z']+", t))
        both = collections.Counter(self.vocab)
        for w, c in self.own.items():
            if c >= 3:
                both[w] += c
        self.both = both
        self.known = EN.Known(self.vocab, self.own)
        self.cy = collections.Counter()
        for f in os.listdir(OUTDIR):
            if f.endswith(".json"):
                for ch in json.load(open(os.path.join(OUTDIR, f), encoding="utf-8"))["chapters"]:
                    for p in ch.get("welsh", []):
                        self.cy.update(w.lower() for w in re.findall(r"[A-Za-zâêîôûŵŷ']+", p))

        self.fix = en_spell.speller(both, self.own)

    def garbled(self, t):
        """A line of scan specks (a picture read as words): few of its words are English or Welsh."""
        ws = [w for w in re.findall(r"[A-Za-zâêîôûŵŷ']+", t) if len(w) >= 2]
        if not ws:
            return True

        def ok(w):
            n = max(self.both[w.lower()], self.cy[w.lower()])
            return n >= 3 if len(w) >= 3 else n >= 50 and w.islower() or w in ("St", "Mr", "Dr", "Ll")
        good = sum(1 for w in ws if ok(w))
        return good < (0.4 if len(ws) >= 25 else 0.6) * len(ws)

    def split_runs(self, s):
        """'celebratedmercantile' -> 'celebrated mercantile', 'MediterraneanSea' -> 'Mediterranean Sea'."""
        both = self.both

        def one(m):
            w = m.group(0)
            lw = w.lower()
            if len(lw) < 5 or both[lw] >= 2:
                return w
            m2 = re.fullmatch(r"([A-Za-z]{3,}[a-z])([A-Z][a-z]{2,})", w)
            if m2 and not re.match(r"Ma?c$", m2.group(1)) and both[m2.group(1).lower()] and both[m2.group(2).lower()]:
                return m2.group(1) + " " + m2.group(2)
            best, bw = None, 0
            for i in range(2, len(lw) - 1):
                a, b = lw[:i], lw[i:]
                ca, cb = both[a], both[b]
                if len(a) == 2 and ca < 500 or len(b) == 2 and cb < 500:
                    continue
                sc = min(ca, cb)
                if sc >= 8 and sc > bw:
                    best, bw = i, sc
            if best:
                return w[:best] + " " + w[best:]
            return w
        return re.sub(r"[A-Za-z]+", one, s)

    def spell(self, s):
        # lower-case words only: names and Welsh words are left as printed
        return re.sub(r"(?<![A-Za-z’'])[a-z][a-z]+(?![A-Za-z’'])", lambda m: self.fix(m), s)

    def __call__(self, s, verse=False):
        s = clean(s)
        s = self.split_runs(s)
        s = EN.mend(s) if not verse else EN.quotes(s.replace("“", '"').replace("”", '"')).replace("'", "’")
        s = self.spell(s)
        s = re.sub(r"\s{2,}", " ", s)
        return s.strip()


def vote(a, b, known):
    """make_enwogion.vote without its inserts (the other scan's footnotes must not come in): the reading that is a
    known word wins, word by word or stretch by stretch."""
    import difflib
    wa, wb = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    out = []
    ops = sm.get_opcodes()
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        A, B = wa[i1:i2], wb[j1:j2]
        if op == "replace" and len(A) == len(B):
            for x, y in zip(A, B):
                out.append(y if (EN.bad(x, known) and not EN.bad(y, known)) else x)
        elif op == "replace" and 0 < k < len(ops) - 1:
            ua, ub = EN.unk_chars(A, known), EN.unk_chars(B, known)
            la, lb = len("".join(A)), len("".join(B))
            out += B if (ub < ua and lb <= la * 1.5 + 4) else A
        else:
            out += A
    return " ".join(out)


def vote_scans(main, other, known):
    """main/other: run_on() lists. Each paragraph of the main scan is compared with the stretch of the other scan
    that holds the same words (found by its first and last words), and the better reading is taken word by word."""
    import difflib
    ow = []          # flat words of the other scan
    for kind, t, _ in other:
        if kind == "para":
            ow += t.split()
    idx = collections.defaultdict(list)
    for i in range(len(ow) - 3):
        idx[" ".join(ow[i:i + 4])].append(i)
    out = []
    pos = 0
    for kind, t, pno in main:
        if kind != "para":
            out.append([kind, t, pno])
            continue
        ws = t.split()
        start = None
        for j in range(0, min(len(ws) - 3, 40)):
            for i in idx.get(" ".join(ws[j:j + 4]), []):
                if pos - 200 <= i - j <= pos + 4000:
                    start = max(0, i - j)
                    break
            if start is not None:
                break
        if start is None or len(ws) < 6:
            out.append([kind, t, pno])
            continue
        b = " ".join(ow[start:start + len(ws) + 20])
        sm = difflib.SequenceMatcher(None, ws, b.split(), autojunk=False)
        mb = [m for m in sm.get_matching_blocks() if m.size]
        if not mb:
            out.append([kind, t, pno])
            continue
        end = mb[-1].b + mb[-1].size
        b = " ".join(b.split()[:end])
        pos = start + end
        out.append([kind, vote(t, b, known), pno])
    return out


# ----------------------------------------------------------------------------------------------------------------------
# books

def wc(ps):
    return sum(len(p.split()) for p in ps)


def roman(n):
    out = ""
    for v, s in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def tidy_head(t):
    t = re.sub(r"\s+", " ", t).strip(" .,;:-—")
    small = {"of", "the", "and", "in", "a", "an", "to", "on", "at", "by", "for", "with", "from", "or", "its", "their", "as"}
    out = []
    for i, w in enumerate(t.split()):
        lw = w.lower()
        if i and lw in small:
            out.append(lw)
        elif re.fullmatch(r"[IVXLC]+\.?", w):
            out.append(w)
        else:
            out.append(lw[:1].upper() + lw[1:])
    return " ".join(out)


def chunk(units, lo=7000, hi=12000):
    """units: [(title_en, title_cy, paras)] -> [(labels_en, labels_cy, paras)]; a long unit is cut at a paragraph
    into pieces of about 10,000 words, short runs are joined, and a piece under 5,000 words joins a neighbour."""
    pieces = []
    for en, cy, ps in units:
        n = wc(ps)
        if n <= hi:
            pieces.append(([en], [cy], list(ps), False))
            continue
        k = -(-n // 10000)
        size = n / k
        cur, acc, part = [], 0, 1
        for p in ps:
            cur.append(p)
            acc += len(p.split())
            if acc >= size * part and part < k and not p.startswith("## "):
                pieces.append(([f"{en} ({part} of {k})"], [f"{cy} ({part} o {k})"], cur, True))
                cur, part = [], part + 1
        pieces.append(([f"{en} ({part} of {k})"], [f"{cy} ({part} o {k})"], cur, True))
    groups = []
    for ens, cys, ps, split in pieces:
        n = wc(ps)
        if groups and not split and not groups[-1][3] and wc(groups[-1][2]) + n <= hi and (wc(groups[-1][2]) < lo or n < 2500):
            g = groups[-1]
            groups[-1] = (g[0] + ens, g[1] + cys, g[2] + ps, False)
        else:
            groups.append((ens, cys, list(ps), split))
    k = 0
    while k < len(groups):
        g = groups[k]
        if wc(g[2]) < 5000 and len(groups) > 1:
            j = k - 1 if k > 0 and (k == len(groups) - 1 or wc(groups[k - 1][2]) <= wc(groups[k + 1][2])) else k + 1
            a, b = (groups[j], g) if j < k else (g, groups[j])
            groups[min(j, k)] = (a[0] + b[0], a[1] + b[1], a[2] + b[2], True)
            del groups[max(j, k)]
            k = 0
            continue
        k += 1
    return groups


def _low(t):
    return "the" + t[3:] if t.startswith("The ") else t


def _a(t):
    """Welsh 'and' before a title: a + aspirate mutation, ac before a vowel, a'r for y/yr."""
    m = re.match(r"(Yr|Y) (.*)", t)
    if m:
        return "a’r " + m.group(2)
    if re.match(r"[AEIOUWYÂÊÎÔÛ]", t):
        return "ac " + t
    if re.match(r"[PTC][^hH]", t):
        return "a " + t[0] + "h" + t[1:]
    return "a " + t


def name_group(g):
    ens, cys = g[0], g[1]
    if len(ens) == 1:
        return ens[0], cys[0]
    if len(ens) == 2:
        return f"{ens[0]}, and {_low(ens[1])}", f"{cys[0]}, {_a(cys[1])}"
    return f"{ens[0]} to {_low(ens[-1])}", f"{cys[0]} hyd {cys[-1]}"


def slug(s):
    s = re.sub(r"\((\d+) of \d+\)", r"\1", s)
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return "-".join([w for w in s.split("-") if w not in ("the", "and", "of", "a", "s")][:4])


# ----------------------------------------------------------------------------------------------------------------------
# the four books: scans, type sizes, pages, chapters (page, a regex for the block that opens it), titles

CH76 = [
    (11, r"PREFACE", "Preface", "Rhagair"),
    (17, r"ADDRESS", "The Address: the Cymry of ’76", "Yr Anerchiad: Cymry ’76"),
    (45, r"APPENDIX", "Appendix: notes on the history of the Cymry", "Atodiad: nodiadau ar hanes y Cymry"),
    (74, r"ADDRESS OF REV", "Appendix: David Jones, Sir Rhys ap Thomas and the men of the Commonwealth",
     "Atodiad: David Jones, Syr Rhys ap Thomas a gwŷr y Werinlywodraeth"),
    (96, r"Letter of SAMUEL", "Samuel Jenkins’s letter on the famous men of Wales", "Llythyr Samuel Jenkins am enwogion Cymru"),
    (108, r"CYMBRIC OR WELSH NAMES", "Welsh names and their meaning", "Enwau Cymraeg a’u hystyr"),
    (125, r"ADDENDA", "Addenda and conclusion", "Ychwanegiadau a diweddglo"),
    (129, r"HISTORICAL SKETCH", "The St David’s Benevolent Society of New York", "Cymdeithas Elusengar Dewi Sant Efrog Newydd"),
]

CH_HUGHES = [
    (21, r"CHAPTER|INTRODUCTORY", "Ancient Britain and the Druids", "Prydain gynnar a’r derwyddon"),
    (29, None, "The coming of Christianity to Britain", "Dyfodiad Cristnogaeth i Brydain"),
    (38, None, "The Diocletian persecution", "Erledigaeth Diocletian"),
    (49, None, "The departure of the Romans", "Ymadawiad y Rhufeiniaid"),
    (55, None, "Saint Garmon and the Hallelujah Victory", "Sant Garmon a Buddugoliaeth yr Haleliwia"),
    (71, None, "The British churches of the Roman age", "Eglwysi Brythonig oes Rhufain"),
    (77, None, "The settlement of the British Church in Wales", "Sefydlu’r Eglwys Frythonig yng Nghymru"),
    (84, r"CHAT|A\.D|FOUNDING", "The first dioceses of Wales", "Esgobaethau cyntaf Cymru"),
    (98, None, "Saint David, apostle of the Cymry", "Dewi Sant, apostol y Cymry"),
    (105, None, "The Welsh bishops and Augustine", "Esgobion Cymru ac Awstin"),
    (119, None, "The Welsh monasteries", "Mynachlogydd Cymru"),
    (128, None, "Bardsey, the island of the saints", "Enlli, ynys y saint"),
    (136, None, "The Welsh saints", "Saint Cymru"),
    (147, None, "After Cadwaladr: the Easter dispute ends", "Wedi Cadwaladr: diwedd dadl y Pasg"),
    (154, None, "The Welsh and English churches draw together", "Eglwysi Cymru a Lloegr yn closio"),
    (159, None, "Hywel Dda", "Hywel Dda"),
    (165, None, "The Normans and the first Norman bishop", "Y Normaniaid a’r esgob Normanaidd cyntaf"),
    (172, None, "Bishop Bernard and the twelfth century", "Yr Esgob Bernard a’r ddeuddegfed ganrif"),
    (181, None, "The friars and the abbeys of Wales", "Brodyr ac abatai Cymru"),
    (196, None, "Preaching the Crusade in Wales", "Pregethu’r Groesgad yng Nghymru"),
    (204, None, "Gerald of Wales", "Gerallt Gymro"),
    (216, None, "Llywelyn, the last prince of Wales", "Llywelyn, ein Llyw Olaf"),
    (227, None, "The Statute of Rhuddlan", "Statud Rhuddlan"),
    (233, None, "After the fall of Llywelyn", "Wedi cwymp Llywelyn"),
    (255, None, "The Reformation", "Y Diwygiad Protestannaidd"),
    (274, None, "Edward VI and Mary", "Edward VI a Mari"),
    (284, None, "Elizabeth", "Elisabeth"),
    (302, None, "The Welsh New Testament and Prayer Book of 1567", "Testament Newydd a Llyfr Gweddi Cymraeg 1567"),
    (312, None, "Bishop William Morgan’s Welsh Bible", "Beibl Cymraeg yr Esgob William Morgan"),
    (331, None, "James I", "Iago I"),
    (341, None, "Charles I", "Siarl I"),
    (356, None, "The Commonwealth", "Y Werinlywodraeth"),
    (372, None, "Charles II and James II", "Siarl II ac Iago II"),
    (379, None, "William and Mary, and Anne", "Wiliam a Mari, ac Anne"),
    (389, None, "George I and George II", "Siôr I a Siôr II"),
    (400, None, "George III, George IV and William IV", "Siôr III, Siôr IV a Wiliam IV"),
    (425, None, "Victoria", "Victoria"),
]

CH_ITHEL = [
    (11, r"PREFACE", "Preface", "Rhagair"),
    (47, r"INTRODUCTION|BARDISM", "Introduction: Bardism", "Rhagymadrodd: Barddas"),
    (93, None, "The coming of Christianity", "Dyfodiad Cristnogaeth"),
    (107, None, "The Church established in the nation", "Sefydlu’r Eglwys yn y genedl"),
    (121, None, "The councils of Arles, Sardica and Ariminum", "Cynghorau Arles, Sardica ac Ariminum"),
    (139, None, "The rise and fall of Pelagianism", "Twf a chwymp Pelagiaeth"),
    (161, None, "Defenders of the faith", "Amddiffynwyr y ffydd"),
    (183, None, "The trial of the Church", "Prawf yr Eglwys"),
    (197, None, "The submission of the Church", "Ymostyngiad yr Eglwys"),
    (211, None, "The Church and the bards", "Yr Eglwys a’r beirdd"),
    (221, None, "Church and state", "Eglwys a gwladwriaeth"),
    (225, None, "The founding and endowment of churches", "Sefydlu a gwaddoli eglwysi"),
    (239, None, "The apostolic succession", "Yr olyniaeth apostolaidd"),
    (247, None, "Dioceses and parishes", "Esgobaethau a phlwyfi"),
    (255, None, "The monasteries", "Y mynachlogydd"),
    (277, None, "Councils", "Cynghorau"),
    (291, None, "Heresies", "Heresïau"),
    (297, None, "Relation to other churches", "Perthynas ag eglwysi eraill"),
    (311, None, "The liturgy", "Y litwrgi"),
    (319, None, "The canonical hours", "Yr oriau canonaidd"),
    (321, None, "Music", "Cerddoriaeth"),
    (325, None, "Baptism and the Lord’s Supper", "Bedydd a Swper yr Arglwydd"),
    (331, None, "Matrimony", "Priodas"),
    (335, None, "The burial of the dead", "Claddu’r meirw"),
    (339, None, "Ordination", "Urddo"),
    (341, None, "Festivals and fasts", "Gwyliau ac ymprydiau"),
    (353, None, "Miscellaneous particulars", "Manylion amrywiol"),
    (359, None, "Doctrine", "Athrawiaeth"),
]

CH_GOMER = [
    (12, r"PREFATORY|COUNTRYMEN", "A letter to his countrymen", "Llythyr at ei gydwladwyr"),
    (28, None, "Introduction", "Rhagymadrodd"),
    (46, None, "The philosophy of the mind", "Athroniaeth y meddwl"),
    (51, None, "The philosophy of perception", "Athroniaeth canfyddiad"),
    (62, None, "Thought and the conditional", "Meddwl a’r amodol"),
    (72, None, "Prefixes of compound words in Welsh", "Rhagddodiaid geiriau cyfansawdd yn y Gymraeg"),
    (105, None, "Words of being, mind and the senses", "Geiriau bod, meddwl a’r synhwyrau"),
    (146, None, "“Gwedd” and its derivatives", "“Gwedd” a’i tharddeiriau"),
    (152, None, "Time and place", "Amser a lle"),
    (160, None, "Quotations from the bards", "Dyfyniadau o’r beirdd"),
    (173, None, "Conclusion", "Diweddglo"),
    (182, None, "Appendix: Hellas and Britain", "Atodiad: Hellas a Phrydain"),
    (217, None, "Appendix: from the Archdeacon’s letters", "Atodiad: o lythyrau’r Archddiacon"),
    (225, None, "Appendix: the ancient stones of testimony", "Atodiad: hen feini’r dystiolaeth"),
]

BOOKS = [
    dict(name="cymry-of-76", scans=["cymryof76orwelsh00jone"], body=48, foot=0.87, end=145, skip={13, 14, 15, 142},
         rh=r"^\W*\d*\W*(A\s*[PF1']\s*[PF1']?\s*E\s*[NX]\s*[DJ]?\s*[IJ]?\s*N?\s*D?\s*I\s*X|ADDRESS)\W*\d*\W*$", chapters=CH76),
    dict(name="church-of-the-cymry", scans=["historyofchurcho0000revw_t3x0"], body=48, foot=0.9, end=463, skip={148, 149} | set(range(138, 147)) | set(range(191, 196)),
         rh=r"^\S{0,3}\s?[^a-z]{0,90}$", chapters=CH_HUGHES, heads=False, lists=True, garbled=True),
    dict(name="ecclesiastical-antiquities", scans=["ecclesiasticalan00willuoft", "ecclesiasticalan00will"], body=55, foot=0.87,
         end=383, skip=set(range(23, 47)), rh=None, chapters=CH_ITHEL, notes=True, other=dict(lo=43, hi=380)),
    dict(name="gomer", scans=["gomerorbriefanal00willuoft"], body=83, foot=0.0, end=230, skip=set(), rh=None, chapters=CH_GOMER),
]

HEADS = {
    "cymry-of-76": ["Preface", "Address", "Appendix", "Appendix (continued)", "Letter of Samuel Jenkins, Esq., of Philadelphia",
                    "Cymbric or Welsh Names", "Addenda", "Historical Sketch of St. David’s Benevolent Society"],
    "church-of-the-cymry": [
        "Chapter I. Introductory: Ancient Britain", "Chapter II. Introduction of Christianity into Britain",
        "Chapter III. The Diocletian Persecution", "Chapter IV. Departure of the Romans", "Chapter V. The Pelagian Heresy",
        "Chapter VI. Britanno-Roman Churches", "Chapter VII. Settlement of the British Church in Wales",
        "Chapter VIII. Founding of the Diocesan Episcopate in Wales", "Chapter IX. S. Dewi, Apostle of the Cymry",
        "Chapter X. Conferences of the Welsh Bishops with Augustine", "Chapter XI. Welsh Monasteries",
        "Chapter XII. A Saints’ Rest", "Chapter XIII. Welsh Saints",
        "Chapter XIV. From the Death of Cadwaladr to the End of the Schism between the Welsh and English Churches",
        "Chapter XV. Fusion of the Welsh and English Churches", "Chapter XVI. Howel Dda",
        "Chapter XVII. From the Norman Conquest to the Consecration of the First Norman Bishop of Wales",
        "Chapter XVIII. From the Consecration of Bernard to the Visitation of Archbishop Baldwin",
        "Chapter XIX. The Mendicant Orders in Wales", "Chapter XX. Preaching the Crusades in Wales",
        "Chapter XXI. Gerald the Welshman", "Chapter XXII. From the Death of Gerald to the Fall of Llewelyn, the Last Prince of Wales",
        "Chapter XXIII. Statute of Rhuddlan", "Chapter XXIV. From the Fall of Llewelyn to the Accession of Henry Tudor",
        "Chapter XXV. The Reformation", "Chapter XXVI. Edward VI. and Mary", "Chapter XXVII. Elizabeth",
        "Chapter XXVIII. Welsh Translation of the New Testament and of the Book of Common Prayer",
        "Chapter XXIX. Translation of the Bible into the Welsh Language", "Chapter XXX. James I.", "Chapter XXXI. Charles I.",
        "Chapter XXXII. Oliver Cromwell", "Chapter XXXIII. Charles II. and James II.", "Chapter XXXIV. William and Mary, and Anne",
        "Chapter XXXV. George I. and George II.", "Chapter XXXVI. George III., George IV. and William IV.", "Chapter XXXVII. Victoria"],
    "ecclesiastical-antiquities": [
        "Preface", "Introduction: Bardism", "Chapter I. Introduction of Christianity", "Chapter II. National Establishment of the Church",
        "Chapter III. Councils of Arles, Sardica, and Ariminum", "Chapter IV. Rise and Suppression of Pelagianism",
        "Chapter V. Defenders of the Faith", "Chapter VI. Trial of the Church", "Chapter VII. Submission of the Church",
        "Chapter VIII. Church and Bardism", "Chapter IX. Church and State", "Chapter X. Foundation and Endowment of Churches",
        "Chapter XI. Apostolical Succession", "Chapter XII. Dioceses and Parishes", "Chapter XIII. Monasteries",
        "Chapter XIV. Councils", "Chapter XV. Heresies", "Chapter XVI. Relation to Other Churches", "Chapter XVII. Liturgy",
        "Chapter XVIII. Canonical Hours", "Chapter XIX. Music", "Chapter XX. Baptism and the Lord’s Supper",
        "Chapter XXI. Matrimony", "Chapter XXII. Burial of the Dead", "Chapter XXIII. Ordination",
        "Chapter XXIV. Festivals and Fasts", "Chapter XXV. Miscellaneous Particulars", "Chapter XXVI. Doctrine"],
    "gomer": [
        "A Prefatory Letter addressed to his Countrymen by the Author", "Introduction",
        "Chapter I. Philosophy of the Mind, also called Metaphysics", "Chapter II. On the Philosophy of Perception",
        "Chapter III. On the Limitation of Thought to the Conditional",
        "Chapter IV. On certain Prefixes of Compound Words in the Cymraeg or Welsh Language",
        "Chapter V. Words connected with Existence, Intellect, and the Senses", "Chapter VI. Of “Gwedd” and its Derivatives",
        "Chapter VII. Time and Place", "Chapter VIII. Quotations in Illustration of the Subject of the Inquiry", "Conclusion",
        "Appendix. A Letter from the Archdeacon of Cardigan respecting the ancient connection between Hellas and Great Britain",
        "Appendix No. 2. Extracts from Archaeological Letters of the Archdeacon of Cardigan",
        "Appendix No. 3. Extract from an unpublished Archaeological Paper"],
}

TOKEN_OK = re.compile(r"^[\"'“‘(\[]*([A-Za-zÀ-ſ][A-Za-zÀ-ſ'’\-]*|\d+[\d,.\-—]*|&c|[ivxlcIVXLC]+)[\"'”’)\].,;:!?—\-]*$")


def junk(t):
    ws = t.split()
    if not ws:
        return True
    if len(ws) < 40 and sum(1 for w in ws if re.fullmatch(r"\W*\d+\W*", w)) >= 0.3 * len(ws):
        return True     # a row of a table
    ok = sum(1 for w in ws if TOKEN_OK.match(w))
    return ok < 0.6 * len(ws) or (len(ws) <= 2 and not re.search(r"[A-Za-z]{3}", t))


def chapters_of(bk, items):
    """Split the run_on items at each chapter's opening block; drop the book's own head blocks there."""
    starts = []
    for page, rx, en, cy in bk["chapters"]:
        k = None
        for i, it in enumerate(items):
            if it[2] >= page and (rx is None or re.search(rx, it[1] if isinstance(it[1], str) else "")):
                k = i
                break
            if it[2] > page + 2:
                break
        assert k is not None, f"{bk['name']}: no opening found for {en} (page {page})"
        if rx is not None and items[k][0] == "para":
            k += 1                        # the book's own heading, set in the type of the text
        starts.append((k, en, cy))
    out = []
    for n, (k, en, cy) in enumerate(starts):
        stop = starts[n + 1][0] if n + 1 < len(starts) else len(items)
        out.append((en, cy, items[k:stop]))
    return out


def render(bk, its, M):
    """Items of one chapter -> paragraphs; the chapter's own opening heads (chapter number, title) are dropped."""
    ps = []
    lead = True
    for kind, t, pno in its:
        letters = re.sub(r"[^A-Za-z]", "", t if isinstance(t, str) else "")
        if kind == "para" and lead and sum(c.isupper() for c in letters) >= 0.7 * max(1, len(letters)):
            continue
        if bk.get("lists") and kind == "para" and (len(re.findall(r"\d{3,4}\s?[—–-]+\s?\d{1,4}", t)) >= 2 and len(t.split()) < 90
                                                    or re.search(r"\d{3,4}\s?[—–-]+\s?\d{1,4}", t) and len(t.split()) < 12
                                                    or re.match(r"^\W*(Arch)?[Bb][Ii][Ss][Hh][Oo][Pp][Ss] [Oo][Ff]", t)):
            continue
        if kind == "para" and bk.get("garbled") and M.garbled(t):
            continue
        if kind == "head":
            ws = re.findall(r"\S+", t)
            if lead or junk(t) or len(t) < 4 or not bk.get("heads", True) or re.search(r"\d|APPENDIX|A ?P ?P ?E|CONTENTS|CHAPTER", t) \
                    or any(len(re.sub(r"\W", "", w)) < 2 and w.lower() not in ("a", "&") for w in ws) \
                    or sum(1 for w in ws if M.both[re.sub(r"[^a-z]", "", w.lower())] >= 3) < 0.75 * len(ws):
                continue
            h = tidy_head(M(t))
            if not ps or not ps[-1].startswith("## "):
                ps.append("## " + h)
            continue
        if kind == "verse":
            if bk.get("garbled"):
                t = [x for x in t if not M.garbled(x)]
                if not t:
                    continue
            if bk.get("lists") and any(re.search(r"\d{3,4}\s?[—–-]+\s?\d{1,4}|^(Arch)?[Bb]ishops? of", x) for x in t):
                continue
            if bk.get("notes") and re.match(r"^[§†‡+*|]|^(II|f|J|t|X|H|\|\|) [A-Z]", t[0]):
                continue
            lines = [M(x, verse=True) for x in t if not junk(x)]
            if lines:
                ps.append("\n".join(lines))
                lead = False
            continue
        if junk(t) or bk.get("notes") and re.match(r"^[§†‡+*|%]|^(II|f|J|t|X|H|\|\|) [A-Z]", t) and len(t.split()) < 40:
            continue
        lead = False
        ps.append(M(t))
    while ps and ps[-1].startswith("## "):
        ps.pop()
    return ps


def build(bk, S, M=None):
    def items_of(scan, lo, hi):
        pages = parse_hocr(os.path.join(S, scan, scan + "_chocr.html.gz"))
        return run_on(page_blocks(pages, lo, hi, bk["foot"], bk["body"], bk["rh"], bk["skip"]))
    lo = bk["chapters"][0][0]
    items = items_of(bk["scans"][0], lo, bk["end"])
    return items


def main(S):
    errors = []
    raw = {}
    for bk in BOOKS:
        raw[bk["name"]] = build(bk, S)
        if bk.get("other"):
            o = bk["other"]
            pages = parse_hocr(os.path.join(S, bk["scans"][1], bk["scans"][1] + "_chocr.html.gz"))
            bk["_other"] = run_on(page_blocks(pages, o["lo"], o["hi"], bk["foot"], bk["body"], None, ()))
    own = [it[1] for v in raw.values() for it in v if it[0] == "para"]
    M = Mender(own)
    for bk in BOOKS:
        items = raw[bk["name"]]
        if bk.get("_other"):
            items = vote_scans(items, bk["_other"], M.known)
        units = []
        hs = HEADS[bk["name"]]
        assert len(hs) == len(bk["chapters"]), bk["name"]
        for (en, cy, its), h in zip(chapters_of(bk, items), hs):
            ps = apply_cuts(bk["name"], fix(bk["name"], ["## " + h] + render(bk, its, M)))
            units.append((en, cy, ps))
        chs = []
        used = set()
        for g in chunk(units):
            en, cy = name_group(g)
            pid = slug(g[0][0])
            while pid in used:
                pid += "-2"
            used.add(pid)
            body = g[2]
            chs.append({"id": pid, "en": en, "cy": cy, "english": body})
        errors += check_cuts(bk["name"])
        fn = os.path.join(OUTDIR, bk["name"] + ".json")
        json.dump({"chapters": chs}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(bk["name"], len(chs), "parts:", [wc(c["english"]) for c in chs], "words:", sum(wc(c["english"]) for c in chs))
        if "--cands" in sys.argv:
            for c in chs:
                for p in c["english"]:
                    for s_ in EN.sentences(p):
                        if HOSTILE.search(s_):
                            print("  CAND", bk["name"], c["id"], "|", s_[:400])
    assert not errors, "\n".join(errors)


# ----------------------------------------------------------------------------------------------------------------------
# what is left out

HOSTILE = re.compile(r"\b(fable|fabulous|fabled|myth|mythical|legend|legendary|forger|forgery|forged|forgeries|fabricat|"
                     r"impostor|imposture|spurious|human sacrifice|human victims|sacrific|barbarous|barbarian|savage|"
                     r"superstitio|rebel|rebellion|traitor|treacher|drunk|cruel|ignoran|idle tale|romance|fiction|fanatic|"
                     r"Celt|wicked|vile\b|base\b|cowardly|liar|lie\b|lies\b|dishonest|immoral|savages)", re.I)

# (book, first words, last words): the passage from the first words to the last words is left out, "…" marks the gap.
# Last words None: to the end of the sentence; "¶": the whole paragraph.
C76, HUG, ITH = "cymry-of-76", "church-of-the-cymry", "ecclesiastical-antiquities"
CUTS = [
    (C76, "He was succeeded by his imbecile son", None),                          # Cadwaladr
    (C76, "’This was ever the great error of the Cymry", None),
    (C76, "“Mr. Theophilus Jones, in his history of Breconshire, denies", "¶"),    # the Druids
    (C76, "Ambitious, turbulent, and crafty", "with his powerful neighbors, he"),  # Gruffudd ap Nicolas
    (C76, "Plotting, wily, and persevering, he", "Plotting, wily, and persevering, he"),   # the abbot of Talley
    (C76, ", with the treachery of the bishop of Bangor,", ", with the treachery of the bishop of Bangor,"),
    (HUG, "who, we are told, were rude and warlike tribes", "clad in skins and tattooed."),
    (HUG, "Druidical sacrifices consisted", "¶"), (HUG, "When a human sacrifice was offered", "¶"),
    (HUG, "Druidical Priest offering", "¶"), (HUG, "offering all grand expiatory", "sacrifices, and"),
    (HUG, "The so-called Druidism of the present day", "¶"),                      # the Gorsedd and Iolo
    (HUG, "or the altars on which the victims were sacrificed, and", "or the altars on which the victims were sacrificed, and"),
    (HUG, ", of wide celebrity as a hero of poetry and romance", ", of wide celebrity as a hero of poetry and romance"),
    (HUG, "His history is, however, so covered", "will still continue to bloom.”"),    # Arthur
    (HUG, "legendary account of Geoffrey", "legendary"),
    (HUG, "In the past as well as the present, the characteristic weakness", None),
    (HUG, "And the period now in question is no exception to the rule.", None),
    (HUG, "the hasty nature of the Celtic blood, coupled with", "the hasty nature of the Celtic blood, coupled with"),
    (HUG, "a creature of the Earl of Leicester’s", "put my trust.”"),             # Dr Elis Prys
    (HUG, "fanatic and confident", "fanatic and confident"),
    (HUG, "and herein their example", "than their creed"),
    (HUG, "The Nonconformists of the present day are better than their forefathers.", None),
    (HUG, "The cry comes with singular inappropriateness", None),
    (HUG, "two noted schismatics,", "two noted schismatics,"), (HUG, "that lead away many simple people after them,", "that lead away many simple people after them,"),
    (HUG, "being a bold, ignorant young fellow,", "being a bold, ignorant young fellow,"),
    (HUG, "Treated roughly and ignored", None),
    (HUG, "he had his failings asa man.", "in his time."), (HUG, ", with all his faults", ", with all his faults"),   # Owain Gwynedd
    (HUG, "but his early life was disgraced", "founding of the see of Llanelwy, but"),        # Maelgwn
    (HUG, "Though the most credulous", "no doubt that"),                                   # Joseph of Arimathea
    (HUG, "and it is now generally rejected", "test its accuracy."),
    (HUG, "The traditional massacre of the bards", "celebrated ode.”"),
    (HUG, "Of course, Glendower is called a rebel", "English Crown.”"),
    (HUG, "With the fanaticism, which marked", "the execution of Charles I."),
    (ITH, "Gwrtheyrn is branded in the Triads", "treacherous meetings of the Isle of Britain.”"),
    (ITH, ", though the former part of his life was marked with immorality of the darkest hue",
     ", though the former part of his life was marked with immorality of the darkest hue"),          # Maelgwn
    (ITH, "In the Life of St. Padarn, by John of Teignmouth", "so did Tydecho."),
    (ITH, "The death of criminals who surrender themselves voluntarily", None),
    (ITH, "profane Christmas", "profane"),                                             # Arthur
]
USED = collections.Counter()


# scan slips that no rule mends: (book, regex, replacement), applied to each paragraph after mending
FIX = [
    ("ecclesiastical-antiquities", r"^Thts college", "This college"),
    ("cymry-of-76", r"tne Ahiencan; Revolution", "the American Revolution"),
    ("cymry-of-76", r"cannot\) fail tO!i’ntpt; est the people of this country, and especially, ttoie cf", "cannot fail to interest the people of this country, and especially, those of"),
    ("cymry-of-76", r"accededto by the Speaker\. The Meptipg, was then dismissed by the Rev\. Mr\. Griffith, Pastoy of ’tha’ chiiiih\.",
     "acceded to by the Speaker. The Meeting was then dismissed by the Rev. Mr. Griffith, Pastor of the church."),
    ("church-of-the-cymry", r"^[A-Z¥@QWNYVAXO]{0,4} ?(?:XHE|AHE|QHE|WHE|HE|UE)(?= (?![A-Z]{2,}))", "The"),
    ("church-of-the-cymry", r"^GEES part", "That part"), ("church-of-the-cymry", r"^C= early", "The early"),
    ("church-of-the-cymry", r"^LL Welsh Saints", "All Welsh Saints"), ("church-of-the-cymry", r"^AAHERE", "There"),
    ("church-of-the-cymry", r"^FYNHOUGH", "Though"), ("church-of-the-cymry", r"^SY EXT", "Next"),
    ("church-of-the-cymry", r"^NX LTHOUGH", "Although"), ("church-of-the-cymry", r"^ANIRALDUS", "Giraldus"),
    ("church-of-the-cymry", r"Gerald AX the", "Gerald the"), ("church-of-the-cymry", r"^NYS ENLLI", "Ynys Enlli"),
    ("church-of-the-cymry", r"^¥P to", "Up to"), ("church-of-the-cymry", r"^A the accession", "At the accession"),
    ("church-of-the-cymry", r"Non-X conformists", "Nonconformists"), ("church-of-the-cymry", r"by e Sancroft", "by Sancroft"),
    ("church-of-the-cymry", r"melanw U holy", "melancholy"), ("church-of-the-cymry", r"exww travagant", "extravagant"),
    ("church-of-the-cymry", r"William ¥ Salesbury", "William Salesbury"), ("church-of-the-cymry", r"public -\* worship", "public worship"),
    ("church-of-the-cymry", r"^ece period", "The period"),
    ("church-of-the-cymry", r"^(ALL b|if ite Al 7 ike|IND, g|MAP oF WALES 2|e rare the\)|The Rew gh ea|RAY|RAS|HADDAN AND Stusss\.)$", ""),
    ("church-of-the-cymry", r"^\(LP yma.r Man lle mae mode\nLT gathyPerl god hap wedd$", ""),
    ("church-of-the-cymry", r"^OLD SARUM COoLLEcT 1$", "Old Sarum Collect."),
    ("cymry-of-76", r"Luther turned lie former", "Luther turned Reformer"),
    ("cymry-of-76", r"\bLies ah Coel", "Lles ab Coel"),
    ("gomer", r"^METCA.*", ""),
]
LIE = re.compile(r"\b([Ll])ie (was|is|had|has|became|went|died|wrote|left|lived|took|married|returned|appears|seems|"
                 r"says|said|would|could|should|will|did|does|made|gave|then|also|committed|tells|adds|held|knew|saw|came)\b")


def fix(book, ps):
    out = []
    for p in ps:
        for b, a, z in FIX:
            if b == book:
                p2 = re.sub(a, z, p)
                if p2 != p:
                    USED[(b, a)] += 1
                    p = p2
        p = LIE.sub(lambda m: ("H" if m.group(1) == "L" else "h") + "e " + m.group(2), p)
        if p.strip():
            out.append(p)
    return out


def apply_cuts(book, ps):
    out = []
    for p in ps:
        for b, a, z in CUTS:
            if b != book or a not in p:
                continue
            USED[(b, a)] += 1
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
            p = re.sub(r"…\.? …", "…", p)
        if p.strip() not in ("…", ""):
            out.append(p)
    return out


def check_cuts(book):
    left = [a for b, a, z in CUTS + FIX if b == book and not USED[(b, a)] and not a.startswith("^[A-Z¥")]
    return [f"{book}: CUTS or FIX that no longer match: {left}"] if left else []


if __name__ == "__main__":
    main(sys.argv[1])
