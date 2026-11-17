"""Make src/library_texts/meddygon-myddfai.json: The Physicians of Myddvai (Llandovery: Welsh MSS. Society, 1861), the
Welsh of the two collections beside John Pughe's English, section by section, and the legend of the Lady of Llyn y Fan
from the preface.

Usage: python3 tools/library/make_myddfai.py <the scan: physiciansofmydd00llan> [another scan of the same printing:
physiciansmyddv00myddgoog] (their _djvu.txt, fetched by the research Action); the second scan votes with the first.

The book: the Welsh of the Red Book of Hergest (part one, sections 1-188), then Pughe's English of it; the Welsh of the
Llanover manuscript (part two, sections 1-815), then his English of it, then Weights and Measures. Each section opens
"§ N." and most in part two have a heading in capitals; the two languages are paired by their section numbers."""
import json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_brut  # noqa: E402  (vote)
import confusions  # noqa: E402
import brut_english  # noqa: E402  (tidy_word: a reader's marks in the margin left out)

HEAD = re.compile(r"^\W*(?:[\dIlOSB]{1,3}|[XVILxvil]{1,6})?\W*(?:THE\s+)?(?:\S{0,3}EDD\S*\s+M\S*|\S*S\S{1,2}CIANS\s+O\S\s+M\S*|PREFACE|LEGEND\s+OF\s+LL\S*.*|OR\s+THE\s+LADY\s+OF\s+THE\s+LAKE)[\W\dIlOoXVxvi]{0,9}$")
SEC = re.compile(r"^\W?(?:§|\$|S|f)?\s*([0-9SlIOoGB](?: ?[0-9SlIOoGB]){0,3})\s*[.,:]\s+")
HEAD2 = re.compile(r"(?i)\bm\S{0,2}d\S{0,3}y\S{0,3}\s*\S?\s*m\S{0,3}d\S{0,4}(?:fai|vai|veu|vei|val|vel)\W|ph\S{1,4}ci\S{0,2}ns\s+o\S\s+m")
SEC_ANY = re.compile(r"^\W?§\s*(\S{1,3}(?: ?\S)?)\s*[.,:]\s*")
NOTE = re.compile(r"^(?:[*†‡^]|[1-9]\d?\s+(?!\d)\S|\d{1,2}\s+(?:[A-Z][a-z]+,?\s+)?(?:[A-Z]\.|T\.|yn\s+T)|[A-Za-z]\s*$)")


def caps(s):
    letters = [c for c in s if c.isalpha()]
    return len(letters) >= 3 and sum(c.isupper() for c in letters) >= 0.85 * len(letters) and len(s) < 70


def lines_between(L, a, b):
    """The body lines from a to b: page heads, page numbers, signature letters and footnotes left out."""
    out, on = [], True
    for l in L[a:b]:
        s = re.sub(r"^0 (?=[a-z])", "o ", re.sub(r"\s+", " ", l.strip()))   # the word o, read as a nought
        if not s:
            continue
        if HEAD.match(s) or re.fullmatch(r"[\dIlOXVxvi]{1,5}\W?", s) or (len(s) < 48 and caps(s) and HEAD2.search(s)):
            on = True
            continue
        if NOTE.match(s) and not SEC.match(s):
            on = False   # a footnote: the rest of the page is notes
            continue
        if on:
            out.append(s)
    return out


def items(lines):
    """[(section, heading or None, text)] from the lines: a § opens a section, a line in capitals is the heading of the
    section that follows it."""
    out, head, last = [], None, 0
    cur = None
    after_head = False
    for s in lines:
        m = SEC.match(s) or SEC_ANY.match(s) or (after_head and re.match(r"^(\S{1,3}(?: ?\S)?)\s?[.,:]\s+(?=[A-Z])", s))
        after_head = False
        if m:
            n = m.group(1).replace(" ", "").translate(str.maketrans("SlIOoGB]J", "511006811"))
            n = int(n) if n.isdigit() else last + 1
            if not last < n <= last + 20:
                if "§" not in s[:m.end()] and m.re is SEC:
                    m = None    # a line that only begins with a figure
                else:
                    n = last + 1    # a misread figure: the sections run in order
        if m:
            last = n
            cur = [n, head, s[m.end():]]
            out.append(cur)
            head = None
            continue
        if caps(s):
            head = (head[:-1] + s if head.endswith("-") else head + " " + s) if head else s
            after_head = True
            continue
        if cur:
            cur[2] = cur[2][:-1] + s if cur[2].endswith("-") else cur[2] + " " + s
    return [(n, h, re.sub(r"\s+", " ", t).strip()) for n, h, t in out]


def find(L, pat, start=0):
    rx = re.compile(pat)
    return next(i for i in range(start, len(L)) if rx.search(L[i]))


def parts(path):
    L = open(path, encoding="utf-8", errors="replace").read().split("\n")
    w1 = find(L, r"Yma\s+gan\s+borth")
    e1 = find(L, r"He\w{1,2}\s+by\s+the\s+help\s+of\s+God,\s+the\s+supreme", w1)
    w2 = find(L, r"Yn\s+enw.r\s+Tad\s+a.r\s+Mab", e1)
    w2end = find(L, r"§\s*815\s*\.", w2) + 8
    e2 = find(L, r"\s1\s*\.\s+Take\s+parsley", w2end)
    wm = find(L, r"^\s*WEIGHTS\s+AND\s+MEASURES", e2)
    idx = find(L, r"^\s*INDEX\.?\s*$", wm)
    lg = find(L, r"LEGEND\s+OF\s+LLYN")
    lg = find(L, r"When\s+the\s+eventful\s+struggle", lg) - 1
    lgend = w1 - 2
    return dict(cy1=items(lines_between(L, w1, e1 - 3)), en1=items(lines_between(L, e1, w2)),
                cy2=items(lines_between(L, w2, w2end)), en2=items(lines_between(L, e2, wm)),
                weights=lines_between(L, wm + 1, idx), legend=lines_between(L, lg + 1, lgend))


def as_rows(its):
    return [(n, (f"## {h}\x01" if h else "") + f"§ {n}. {t}") for n, h, t in its]


def voted(a, b):
    """The sections of scan a, mended by scan b where the two read the same section."""
    if not b:
        return a
    ra, rb = as_rows(a), as_rows(b)
    out = make_brut.vote(ra, [rb])
    res = []
    for (n, h, _), (_, p) in zip(a, out):
        if "\x01" in p:
            h, p = p.split("\x01", 1)
            h = h[3:].strip()
        p = re.sub(r"^§\s*\d+\.\s*", "", p.strip())
        res.append((n, h or None, p))
    return res


def sentence_case(h, seen):
    """A heading printed in capitals, in ordinary letters: a word keeps its capital where the text prints it so."""
    words = h.lower().rstrip(".").split()
    out = []
    for k, w in enumerate(words):
        core = re.sub(r"\W", "", w)
        if k == 0 or seen[core.capitalize()] > seen[core]:
            w = w[:1].upper() + w[1:] if k == 0 else w.replace(core, core.capitalize(), 1)
        out.append(w)
    return " ".join(out)


def paras(its, seen):
    out = []
    for n, h, t in its:
        if h:
            h = re.sub(r"(?i)^.{0,30}?\bm\S{0,4}d\S{0,4}(?:fai|vai)\.\s*", "", h)   # a page head run into the heading
            out.append("## " + sentence_case(h, seen))
        out.append(f"§ {n}. {t}")
    return out


def prose(lines):
    """Lines of running prose made into paragraphs: a short line ends a paragraph."""
    out, cur = [], ""
    for s in lines:
        cur = cur[:-1] + s if cur.endswith("-") else (cur + " " + s).strip()
        if len(s) < 45 and re.search(r"[.!?\"”]$", s):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


# (id, part, first section, last section, English title, Welsh title)
CHAPTERS = [
    ("red-book-1", 1, 1, 94, "The Red Book: sections 1–94", "Y Llyfr Coch: adrannau 1–94"),
    ("red-book-2", 1, 95, 999, "The Red Book: sections 95–188", "Y Llyfr Coch: adrannau 95–188"),
] + [(f"remedies-{a}-{b}", 2, a, b, f"The book of remedies: sections {a}–{b}", f"Llyfr y meddyginiaethau: adrannau {a}–{b}")
     for a, b in ((1, 100), (101, 200), (201, 300), (301, 400), (401, 500), (501, 600), (601, 700), (701, 815))]


def red_book_w(t):
    """The Red Book Welsh of part one: ab Ithel's v-shaped w, which the scan reads as tf, <?, ^ and the like."""
    t = re.sub(r"(?<=[A-Za-z])(?:tf|<\?|\^+|<|f<)(?=[a-z]|\b)", "w", t)
    t = re.sub(r"(?<![.:;] )(?<=\s)U(?=[aeoiuwy])", "ll", t)          # Uosceu: a capital mid-sentence is ll
    # this scan reads the w as v: after a consonant and before a vowel (gvaet, dvy, chvydu), and at the end of a word
    # after a vowel (yv, llav), v is the w; a v that begins a word (vlwydyn, vyd) is the old v
    t = re.sub(r"(?<=[bcdfghklmnprst])v(?=[aeiouyw])", "w", t)
    t = re.sub(r"(?<=[aeiouy])v\b", "w", t)
    t = re.sub(r"(?<=g)v|(?<=[bdtc])v(?=[rl])", "w", t)               # gvlybvr
    t = re.sub(r"(?<=[a-z])[3'^\"]+(?=[a-z])|[\^\"]+", "", t)
    return t


def red_book_words():
    """How often each word comes in the Red Book Welsh already printed in the library (Brut y Tywysogion is in the
    same spelling): the dictionary against which a misread word of part one is put right."""
    c = Counter()
    for f in ("brut-tywysogion.json",):
        for ch in json.load(open(os.path.join(ROOT, "src", "library_texts", f), encoding="utf-8"))["chapters"]:
            c.update(w.lower() for p in ch["welsh"] for w in re.findall(r"[a-zA-Zâêîôûŵŷ]+", p))
    return c


SWAPS = [("v", "w"), ("f", "w"), ("li", "h"), ("c", "e"), ("ii", "u"), ("ii", "n"), ("rn", "m"), ("n", "u"), ("u", "n"),
         ("t", "c"), ("i", "l"), ("l", "i"), ("y", "v"), ("b", "h"), ("cl", "d"), ("e", "c")]


def dict_mend(t, dic, local):
    """A word of part one not in the dictionary becomes the word one or two of the usual misreadings away that is."""
    def fix(m):
        w = m.group(0)
        lw = w.lower()
        if dic[lw] >= 3 or len(lw) < 3:
            return w
        cands = {lw}
        for _ in range(2):
            for c in list(cands):
                for a, b in SWAPS:
                    for k in [i for i in range(len(c)) if c.startswith(a, i)]:
                        cands.add(c[:k] + b + c[k + len(a):])
        best = max(cands, key=lambda c: (dic[c], local[c], c == lw))
        if best == lw or dic[best] < max(3, 3 * dic[lw]):
            return w
        return best[:1].upper() + best[1:] if w[:1].isupper() else best
    t = re.sub(r"(?<=[a-z])[\^<•■»«]+(?=[a-z])", "w", t)
    t = re.sub(r"\s[\^<•■»«'*]+(?=\s)|(?<=[a-z])[\^*]+(?=[\s.,;:]|$)", "", t)
    return re.sub(r"[A-Za-z]+", fix, t)


def tidy_en(t):
    return " ".join(filter(None, (brut_english.tidy_word(w) for w in t.split())))


def mend_lists(lists):
    """confusions.mend (li read for h, rn for m, and the like) on lists of paragraphs."""
    ch = [dict(id=str(k), welsh=l) for k, l in enumerate(lists)]
    confusions.mend(ch, skip=())
    return [c["welsh"] for c in ch]


def main(scan, other=None):
    A = parts(scan)
    B = parts(other) if other else None
    for k in ("cy1", "en1", "cy2", "en2"):
        A[k] = voted(A[k], B[k] if B else None)
    A["cy1"] = [(n, h, red_book_w(t)) for n, h, t in A["cy1"]]
    dic = red_book_words()
    local = Counter(w.lower() for _, _, t in A["cy1"] for w in re.findall(r"[A-Za-z]+", t))
    A["cy1"] = [(n, h, dict_mend(t, dic, local)) for n, h, t in A["cy1"]]
    for k in ("en1", "en2"):
        A[k] = [(n, h and tidy_en(h), tidy_en(t)) for n, h, t in A[k]]
    A["legend"] = [tidy_en(x) for x in A["legend"]]
    A["weights"] = [tidy_en(x) for x in A["weights"]]
    seen = Counter(w for k in ("cy1", "en1", "cy2", "en2") for _, _, t in A[k] for w in re.findall(r"[A-Za-z]+", t))
    chapters = [dict(id="lady-of-llyn-y-fan", en="The Lady of Llyn y Fan", cy="Morwyn Llyn y Fan", about="legend-llynyfan.html",
                     labEn=["The legend, as William Rees of Tonn wrote it down in 1841", "Y chwedl, fel yr ysgrifennodd William Rees o’r Tonn hi i lawr yn 1841"],
                     sumEn="The Lady of Llyn y Fan Fach, the fairy bride from the lake and mother of the Physicians of Myddfai, as William Rees of Tonn wrote the legend down in 1841 and printed it at the front of the book.",
                     sumCy="Morwyn Llyn y Fan Fach, y briodferch o’r llyn a mam Meddygon Myddfai, fel yr ysgrifennodd William Rees o’r Tonn y chwedl i lawr yn 1841 a’i hargraffu ar ddechrau’r llyfr.",
                     english=prose(A["legend"]))]
    for cid, part, a, b, en, cy in CHAPTERS:
        cym = [x for x in A[f"cy{part}"] if a <= x[0] <= b]
        eng = [x for x in A[f"en{part}"] if a <= x[0] <= b]
        if part == 1 and cid.endswith("2"):
            last = max(x[0] for x in cym + eng)
            en, cy = en.replace("188", str(last)), cy.replace("188", str(last))
        chapters.append(dict(id=cid, en=en, cy=cy, welsh=paras(cym, seen), english=paras(eng, seen)))
    chapters.append(dict(id="weights-and-measures", en="Weights and measures", cy="Pwysau a mesurau", english=prose(A["weights"]),
                         sumEn="The weights and measures every physician should use, from grains of wheat to the gallon, in John Pughe’s English.",
                         sumCy="Y pwysau a’r mesurau y dylai pob meddyg eu defnyddio, o ronynnau gwenith i’r galwyn, yn Saesneg John Pughe."))
    confusions.mend([c for c in chapters if c.get("welsh")], skip=())
    eng = mend_lists([c["english"] for c in chapters])
    for c, e in zip(chapters, eng):
        c["english"] = e
    out = os.path.join(ROOT, "src", "library_texts", "meddygon-myddfai.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for c in chapters:
        print(c["id"], len(c.get("welsh", [])), sum(len(p.split()) for p in c.get("welsh", [])),
              len(c.get("english", [])), sum(len(p.split()) for p in c.get("english", [])))


if __name__ == "__main__":
    main(*sys.argv[1:])
