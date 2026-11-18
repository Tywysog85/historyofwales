"""Make src/library_texts/lives-of-the-saints.json: the Lives of the Cambro-British Saints, the Latin and Welsh lives with
W. J. Rees's English, from his edition for the Welsh MSS. Society (Llandovery, 1853).

Usage: python3 tools/library/make_saints.py <the scan: livesofthecambro00reesuoft> (its _djvu.txt, fetched by the
research Action).

The book prints the lives in their own tongue first (pages 1-284), then all the English (289-622). Every page has a
running head with its number ("24 VITA SANCTI CADOCI.", "LIFE OF SAINT CADOC. 311"), and the contents give the pages of
each life in both halves. The footnotes are set wider than the text, so a long line ends the page's text."""
import collections, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import brut_english  # noqa: E402
import brut_welsh  # noqa: E402
import confusions  # noqa: E402

HEAD = re.compile(r"^(?:(\d{1,3})\s+)?([A-Z][A-Z'’.,()\s]{5,60}?)\.?(?:\s+(\d{1,3}))?\s*$")


# (id, English title, Welsh title, about page, original pages, English pages, language of the original)
LIVES = [
    ("brynach", "The Life of Saint Brynach", "Buchedd Sant Brynach", "text-vita-brynach.html", (5, 12), (289, 298), "la"),
    ("beuno", "The Life of Saint Beuno", "Buchedd Beuno Sant", "text-buchedd-beuno.html", (13, 21), (299, 308), "cy"),
    ("cadog", "The Life of Saint Cadog", "Buchedd Sant Cadog", "text-vita-cadoci.html", (22, 96), (309, 395), "la"),
    ("carannog", "The Life of Saint Carannog", "Buchedd Sant Carannog", "text-vita-carannog.html", (97, 101), (396, 401), "la"),
    ("dewi-welsh", "The Welsh Life of Saint David", "Buchedd Dewi Sant", "text-buchedd-dewi.html", (102, 116), (402, 417), "cy"),
    ("david-latin", "The Latin Life of Saint David", "Buchedd Ladin Dewi Sant", "text-vita-davidis.html", (117, 144), (418, 448), "la"),
    ("gwynllyw", "The Life of Saint Gwynllyw", "Buchedd Sant Gwynllyw", "text-vita-gwynllyw.html", (145, 157), (449, 464), "la"),
    ("illtud", "The Life of Saint Illtud", "Buchedd Sant Illtud", "text-vita-illtud.html", (158, 182), (465, 494), "la"),
    ("cybi", "The Life of Saint Cybi", "Buchedd Sant Cybi", "text-vita-cybi.html", (183, 188), (495, 501), "la"),
    ("padarn", "The Life of Saint Padarn", "Buchedd Sant Padarn", "text-vita-padarn.html", (189, 197), (502, 514), "la"),
    ("gwenfrewi", "The Life of Saint Winefride", "Buchedd Santes Gwenfrewi", "text-vita-gwenfrewi.html", (198, 209), (515, 529), "la"),
    ("catrin", "The Life of Saint Catherine", "Buchedd Santes Catrin", None, (211, 218), (531, 539), "cy"),
    ("margred", "The Life of Saint Margaret", "Buchedd Santes Margred", None, (219, 231), (540, 553), "cy"),
    ("aidus", "The Life of Saint Aidan of Ferns", "Buchedd Sant Aeddan", None, (232, 250), (554, 574), "la"),
    ("brendan", "The Life of Saint Brendan", "Buchedd Sant Brendan", None, (251, 254), (575, 579), "la"),
    ("tathyw", "The Life of Saint Tathyw", "Buchedd Sant Tathyw", "text-vita-tathyw.html", (255, 264), (580, 591), "la"),
    ("bonedd-y-saint", "The Pedigrees of the Saints", "Bonedd y Saint", "text-saints-descent.html", (265, 268), (592, 597), "cy"),
    ("bonedd-saint-cymru", "The Pedigrees of the Welsh Saints", "Achau Saint Cymru", None, (269, 271), (598, 601), "cy"),
    ("brychan", "The Account of Brychan of Brycheiniog", "Hanes Brychan Brycheiniog", None, (272, 275), (602, 608), "la"),
    ("curig", "The Hymns of the Martyr Saint Curig", "Emynau Curig Ferthyr", None, (276, 277), (609, 611), "cy"),
    ("epitome", "An Epitome of the History of Britain", "Crynodeb o Hanes Prydain", None, (278, 284), (612, 622), "la"),
]
# the saint's own page on the site, which gets a button to the life
PEOPLE = {"brynach": "brynach", "beuno": "beuno", "cadog": "cadog", "carannog": "carannog", "dewi-welsh": "dewi-sant", "gwynllyw": "gwynllyw",
          "illtud": "illtud", "cybi": "cybi", "padarn": "padarn", "gwenfrewi": "gwenfrewi", "tathyw": "tathan", "brychan": "brychan"}
STARTS = sorted(x for v in LIVES for x in (v[4][0], v[5][0]))

KEYS = re.compile(r"VITA|LIFE|BUCHED|SANCT|SAINT|PEDIGREE|BRYCHAN|BRACHAN|BRECH|CURIG|EPITOM|HISTOR|AIDU|BRENDAN|TATH|DAVID|DEWI|BEUNO|BEINO|CATH|MARG|ACHAU|BONEDD|HYMN|EMYN|BRITAN")


def pages(L, start):
    """{page number: [lines]} for the body of each page, from line `start` (after the contents). A running head's number
    is believed when it follows on from the page before (or the next heads follow on from it); a misread one takes the
    page before it plus one. A Roman figure alone on a line opens a life on a new page, which has no running head."""
    heads = []
    for i in range(start, len(L)):
        s = re.sub(r"\s+", " ", L[i].strip())
        if re.fullmatch(r"[IVXL]{1,5}\.?", s) and len(s) > 1:
            heads.append((i, -1))
            continue
        m = HEAD.match(s)
        if not s or not m or len(s) > 70 or not KEYS.search(s):
            continue
        if sum(c.isupper() for c in s) < 0.7 * max(1, sum(c.isalpha() for c in s)):
            continue
        if not (m.group(1) or m.group(3)):
            continue
        heads.append((i, int(m.group(1) or m.group(3))))
    nums, last = [], 4
    for k, (i, n) in enumerate(heads):
        if n < 0:   # a life opens: on the first of the contents' pages after the last
            last = min((x for x in STARTS if x > last), default=last + 1)
            nums.append(last)
            continue
        nxt = [m for _, m in heads[k + 1:k + 4]]
        if 0 < n - last <= 4 or (n > 0 and sum(1 for j, m in enumerate(nxt) if 0 < m - n <= 2 * (j + 1)) >= 2):
            last = n
        else:
            last += 1
        nums.append(last)
    out = {}
    for (i, _), n, nxt in zip(heads, nums, [h[0] for h in heads[1:]] + [len(L)]):
        out.setdefault(n, []).extend(s for s in (re.sub(r"\s+", " ", l.strip()) for l in L[i + 1:nxt]) if s)
    # a life whose first page lost its head and its figure opens inside the page before it
    for n in sorted(out):
        if n + 1 in STARTS and n + 1 not in out:
            ls = out[n]
            k = next((j for j in range(len(ls) - 1, 0, -1) if re.match(r"HERE BEGIN|INCIPIT", ls[j]) or re.search(r"M\.?O\.?\s?CC\.?XXX", ls[j])), None)
            if k is not None:
                if k > 0 and len(ls[k - 1]) < 30:
                    k -= 1   # the title in ornamental letters, which the scan cannot read
                out[n], out[n + 1] = ls[:k], ls[k:]
    # a page whose head the scan lost is still in the page before it, after that page's footnotes
    for n in sorted(out):
        if n + 1 not in out:
            ls = out[n]
            k = next((j for j in range(2, len(ls)) if len(ls[j]) > 70), None)
            if k is not None:
                r = next((j for j in range(k, len(ls) - 5) if all(len(x) <= 66 for x in ls[j:j + 6])
                          and (len(ls[j - 1]) <= 66 or len(ls[j]) >= 45 and not ls[j].endswith("."))), None)   # (not the short last line of a footnote)
                if r is not None:
                    out[n], out[n + 1] = ls[:r], ls[r:]
    return out


def body(lines):
    """The text of a page: the footnotes (set to a wider measure, from the first long line) cut off."""
    out = []
    for i, s in enumerate(lines):
        if i >= 2 and len(s) <= 70 and (re.match(r"(?:\d{1,2}|»|\*)\s*[A-Z]", s) and re.search(r",\s*(?:[TVN]|MSS?|Vesp)\.|\bdeest\b|\bforte\b|\bMSS?\b|\bCott\b", s)
                       or re.match(r"[A-Z][a-z]+,\s*(?:Vesp|[TVN])\.\s", s) or re.match(r"[,.]\s*(?:[TVN]\.|\d)", s)):
            continue   # a short footnote: the readings of other manuscripts ("1 Sic MSS. 2 ..., T."); a page whose
                       # head the scan lost may follow it
        if i >= 2 and (len(s) > 70 or re.match(r"(?:\d{1,2}|[*†‡§])\s+(?:From|Ex\b|See|Called|Wallice|Probably|Professor|Cott|The |This |It |He |She |A |In |Now |Some|According)", s)):
            break
        out.append(s)
    return out


def junk(s):
    """A line the scan made of an ornamental title, a printer's signature (2 N) or a stray mark."""
    if all(re.fullmatch(r"(?:[A-Z]?[a-z’'-]+|[A-Z]{2,})[.,;:!?]?", w) for w in s.split()) and re.search(r"[a-z]{2}|[A-Z]{3}", s):
        return False   # real words: the end of a paragraph ("ficavit.", "rum. AMEN.")
    words = re.findall(r"[A-Za-z]{3,}", s)
    return (len(s) < 32 and (re.search(r"[€»«£!^|]|[A-Za-z]\d|\d[A-Za-z]", s) or len(words) < 2 or not re.search(r"[aeiouyAEIOUY][A-Za-z]*\s", s + " ")))


NAMES = collections.Counter()   # how each word is written in the running text: a word mostly capitalised there is a name


def sentence_case(s):
    s = s.strip().rstrip(".")
    if sum(c.isupper() for c in s) > 0.6 * sum(c.isalpha() for c in s):
        s = s.lower()
        s = re.sub(r"[A-Za-z]+", lambda m: m.group(0).capitalize() if NAMES[m.group(0).capitalize()] > NAMES[m.group(0)] else m.group(0), s)
        s = re.sub(r"\bst\.", "St.", s)
        s = s[:1].upper() + s[1:]
    return s


VOCAB = collections.Counter()   # the English words of the library and of this book, to mend words broken at line ends


def join(cur, s, english):
    """A line added to a paragraph. Latin and Welsh keep their hyphens at line ends; the scan of the English lost them
    ("request" / "ed"), so the last word and the next are joined when together they make a word and apart they do not."""
    if cur.endswith("-"):
        return cur[:-1] + s
    if english and cur and s:
        a, b = re.search(r"(\w+)\W*$", cur), re.match(r"\W*(\w+)", s)
        if a and b and cur[a.start(1):].isalpha() and re.match(r"[a-z]", s):
            w = (a.group(1) + b.group(1)).lower()
            if VOCAB[w] >= 1 and (VOCAB[a.group(1).lower()] < 2 or VOCAB[b.group(1).lower()] < 2):
                return cur + s
    return (cur + " " + s).strip()


def paragraphs(lines, english=False, numbered=True):
    """Lines into paragraphs: a short line that ends a sentence ends a paragraph; a title in capitals ("HERE BEGINS THE
    LIFE ...", "INCIPIT VITA ...") or a numbered chapter title ("1. De angelica revelatione") is a heading."""
    out, cur, k = [], "", 0
    while k < len(lines):
        s = re.sub(r"^G\.\s(?=De\b)", "6. ", lines[k])   # a 6 read as G
        letters = [c for c in s if c.isalpha()]
        caps = len(letters) > 8 and sum(c.isupper() for c in letters) > 0.75 * len(letters)
        num = numbered and re.match(r"^(\d{1,2})(?:[.,]\s+|\s+(?=De\b|Qualiter|Quomodo))[A-Z][^.]{3,80}\.?$", s) and len(s) < 75
        if caps and re.search(r"\b(?:EXPLICIT|PASSIO|VITA|SANCT\w*|WEN\S*)\W*$", cur):   # "... Amen. EXPLICIT PASSIO / SANCTE WENEFREDE ...": the closing words
            caps = False
        if (caps or num) and not cur.endswith("-"):
            if cur:
                out.append(cur)
                cur = ""
            head = s
            while caps and k + 1 < len(lines) and not re.search(r"[.!?]\s*$", head):
                t = lines[k + 1]
                tl = [c for c in t if c.isalpha()]
                if not tl or sum(c.isupper() for c in tl) < 0.75 * len(tl):
                    break
                k += 1
                head += " " + t
            while num and k + 1 < len(lines) and not re.search(r"[.!?]\s*$", head) and len(lines[k + 1]) < 60 \
                    and re.search(r"\.\s*$", lines[k + 1]) and (head.endswith("-") or re.match(r"[a-z]", lines[k + 1])):
                k += 1   # a chapter title that runs on to a second line
                head = head[:-1] + lines[k] if head.endswith("-") else head + " " + lines[k]
            out.append("## " + sentence_case(re.sub(r"(?<=[A-Za-z])\d\b", "", head)))
            k += 1
            continue
        if not numbered and re.match(r"\d{1,2}[.,]\s+[A-Z]", s) and cur and not cur.endswith("-"):
            out.append(cur)   # an item of a numbered list (the pedigrees)
            cur = ""
        cur = join(cur, s, english)
        if len(s) < 44 and re.search(r"[.!?\"”]\s*$", s):
            out.append(cur)
            cur = ""
        k += 1
    if cur:
        out.append(cur)
    return out


def life_lines(P, a, b):
    lines = []
    for n in range(a, b + 1):
        for s in body(P.get(n, [])):
            if junk(s) or re.fullmatch(r"\d{1,3}|[A-Z]{1,2}\s?\d?|\d\s?[A-Z]{1,2}", s):
                continue
            lines.append(s)
    return lines


# letters the scan misread in the Latin and Welsh: Rees's æ (read as a3, a}, ise), v (read as \ or \7), stray marks
ORIG_FIX = [(r"J\\esu", "Jesu"), (r"\\7?(?=[a-z])", "v"), (r"\s\\\s", " "), (r"a3(?=[a-z\s,.;:])", "æ"), (r"a\}", "æ"), (r"(?<=[a-z]i)se\b", "æ"),
            (r"<[;c]\s?", '"'), (r"\.'>", '."'), (r"•\s?(?=\")", ""), (r"•\s?", ""), (r"\s?«\s?", ""), (r"-»\s", ""), (r"(?<=[a-z])7(?=[a-z])", ""),
            (r"ag>ressus", "aggressus"), (r"provmciam", "provinciam"), (r"^4£> Merchyll", "49. Merchyll"), (r"Wledie\b", "Wledic"), (r"(?<=[a-z][,.;:])\d{1,2}\b", ""), (r'(?<=[,.;:]")\d{1,2}\b', ""),
            (r"\bvitse suse\b", "vitæ suæ")]
EN_FIX = [(r"(?<=[a-z][,.;:])\d{1,2}\b", ""), (r'(?<=[,.;:]")\d{1,2}\b', ""), (r"w7ho", "who"), (r"\b111tyd\b", "Illtyd"), (r"(?<=[a-z])7(?=[a-z])", "")]


def fix_en(t):
    for a, b in EN_FIX:
        t = re.sub(a, b, t)
    return t


def clean_orig(t, lang):
    t = re.sub(r"(?<=\w)-\s+(?=[a-z])", "", t)
    t = re.sub(r"[™^]", "", t)
    for a, b in ORIG_FIX:
        t = re.sub(a, b, t)
    t = re.sub(r"(?<=[a-z,;.])\d{1,2}(?=[\s,;.:]|$)", "", t)      # footnote figures
    t = re.sub(r"\s+", " ", t)
    if lang == "cy":
        t = re.sub(r"\bH(?=aw\b|e\b|oegyr|ys\b|yfr|awer)", "ll", t)
        t = re.sub(r"\blie\b", "lle", t)
    return t.strip()


# The first words of each life, printed in ornamental letters the scan cannot read, put back where the other language
# or the sense makes them certain; elsewhere the broken letters are taken off and the life opens with the next word.
FIRST = {
    ("brynach", "o"): [(r"^lt sibi", "Elegit sibi")], ("brynach", "e"): [(r"^Lord chose", "The Lord chose")],
    ("beuno", "o"): [(r"^t bonnhedic", "Gwr bonnhedic")], ("beuno", "e"): [(r"^was formerly", "There was formerly")],
    ("cadog", "e"): [(r"^reigned formerly", "There reigned formerly")],
    ("carannog", "o"): [(r"^est hec", "Venerabilis est hec")], ("carannog", "e"): [(r"^solemnity", "This solemnity")],
    ("dewi-welsh", "o"): [(r"^vab Sant", "Dewi vab Sant")], ("dewi-welsh", "e"): [(r"^was the son of Sandde", "David was the son of Sandde")],
    ("gwynllyw", "e"): [(r"^a most noble king", "Glywys, a most noble king")],
    ("illtud", "o"): [(r"^\S+\s+provincia", "Provincia")],
    ("cybi", "o"): [(r"^\S+\s+Kepius", "Kepius")], ("cybi", "e"): [(r"^ilafnt Cybi", "Saint Cybi"), (r"day &y of", "day of")],
    ("padarn", "o"): [(r"^\S*?\s*filius Dei", "Christus filius Dei"), (r"\^coeternus", "coeternus")],
    ("padarn", "e"): [(r"^ftl tSt, the son", "Christ, the son")],
    ("gwenfrewi", "o"): [(r"^opere regis", "Quantopere regis")], ("gwenfrewi", "e"): [(r"^salutary as", "As salutary as")],
    ("catrin", "o"): [(r"^.*?\bgwarandewch", "Gwarandewch"), (r"'\*\* ywch", "ywch")],
    ("aidus", "e"): [(r"^was a certain", "There was a certain")],
    ("brendan", "o"): [(r"^.*?films Tinloc, nepos Alti, \^?\s*", "Filius Finloc, nepos Alti, ")],
    ("david-latin", "o"): [(r"^[Jj]\[\S+ noster", "Dominus noster")], ("aidus", "o"): [(r"^ICuft", "Fuit"), (r"noy mine", "nomine")],
    ("brychan", "e"): [(r"^Imrtmt uf .*", ""), (r"^received its name", "Brycheiniog received its name")],
    ("bonedd-saint-cymru", "o"): [(r"^[Aa] Dochwyn", "1. … a Dochwyn")], ("bonedd-saint-cymru", "e"): [(r"^1\. fgnait and", "1. … and")],
    ("brendan", "e"): [(r"^very holy Brenclanus", "The very holy Brendanus")],
    ("tathyw", "o"): [(r"^\)C quidam", "Rex quidam")], ("tathyw", "e"): [(r"^Oj tt i'tftltt king", "A certain king")],
    ("bonedd-y-saint", "o"): [(r"^1\. \S+ mab Sant", "1. Dewi, mab Sant")],
    ("bonedd-y-saint", "e"): [(r"^1jplritU \(David,\)", "1. Dewi (David)")],
    ("brychan", "o"): [(r"^.*?primum a Brachano", "Brecheniauc primum a Brachano"), (r"ini\S* tio", "initio")],
    ("curig", "o"): [(r"^.*?\bn enw,", "Yn enw,"), (r"a'r £ Ian Wyryf", "a'r lan Wyryf")],
    ("curig", "e"): [(r"^.*?Qf the name", "In the name")],
    ("epitome", "o"): [(r"^HltO, MO\.CC\.XXX\.", "Anno M.CC.XXX.")], ("epitome", "e"): [(r"^tt the year", "In the year")],
}


RUNNING = re.compile(r"^(?:\S{1,5}\s){0,2}\W*(?:vita sancti \w+|life of saint \w+(?:, (?:bishop and confessor|ii))?|buchedd \w+(?: \w+)?"
                     r"|achau y\W? saint|pedigrees of the welsh saints|account of brychan of brecknock|epitome of the history of britain"
                     r"|virginis et martyris)[\W\dil]*$")
HEAD_EN = [(r"\bo[pb]\b", "of")]
HEAD_FIX = [(r"\btub\b", "the"), (r"\bklng\b", "king"), (r"\bwllls\b", "wills"), (r"\bwlfe\b", "wife"),
            (r"\bwlnefred\b", "Winefred"), (r"\bvlrgin\b", "virgin"), (r"\bblshop\b", "bishop"), (r"\bplrates\b", "pirates"),
            (r"\brlngs\b", "rings"), (r"\bwllliam\b", "William"), (r"\bwebe\b", "were"), (r"\bamd\b", "and"), (r"enbankment", "embankment"),
            (r"numerofsness", "numerousness"), (r"swal lowed", "swallowed"), (r"lamen tation", "lamentation"), (r"foun tain", "fountain"),
            (r"out- laws", "outlaws"), (r"\biloav\b", "How"), (r"^(\d+\. )DE\b", r"\1De"), (r"^Amen\. here", "Here"), (r"\bavhom\b", "whom"), (r"subregtjlus", "subregulus"), (r"meirciiion", "Meirchion"),
            (r"\bdtk\b", "9th"), (r"\bgljorcinnim\b", "Gworcinnim"), (r"\blilangadwaladr\b", "Llangadwaladr"), (r"\bsanctje\b", "sancte"),
            (r"rustic!", "rustici"), (r"quadragesimal!", "quadragesimali"), (r"irjjuriam", "injuriam"), (r"interpolation e", "interpolatione"),
            (r"Sancfci", "Sancti"), (r"Cjblim", "Cyblim"), (r"nequissimo'", "nequissimo "), (r"Rustlco", "Rustico"), (r"Mlssa", "Missa"),
            (r"Evangelic Gilde", "Evangelio Gilde"), (r"resuscitate\b", "resuscitato"), (r"Braehan", "Brachan"), (r"ecclesise", "ecclesie"),
            (r"reeepto", "recepto"), (r"^\*", ""), (r"kal\. jan U aril", "ii. kal. januarii"), (r"\b11 kal\.", "ii. kal."), (r"iiiio$", "iiii."),
            (r"ytreitpiir O ach", "y treithir o ach"), (r"ac O dalym oe vuched\.?", "ac o dalym o’e vuched"), (r"\b[0O] Hen ysgrif", "o hen ysgrif"),
            (r",a a\b", ", a"), (r"(?<=[A-Za-z][,.])[\d*\"x](?=\s|$)", ""), (r"(?<=[A-Za-z])-$", ""), (r"^2\.0\b", "20."), (r"^C\.", "6."),
            (r"^\]l\.", "11."), (r"^(\d{1,2}),? (?=[A-Z])", r"\1. "), (r"^0\.", "9."), (r"^(\d{1,2})(?= [a-z])", r"\1."), (r"\bbeenaci\b", "Bernaci"), (r"\bricemarch(um)?\b", r"Ricemarch\1")]
NAMES_LA = ("cadoci", "carantoci", "gundleii", "iltuti", "kebi", "paterni", "winfrede", "wenefrede", "aidui", "brendani", "tathei",
            "margret", "beuno", "brecheiniauc", "sophie", "sophia", "vargret", "iltutus", "cefygid", "seius", "macmoillus", "rearth")


def tidy_heads(ps, english=False):
    """The running heads the scan read into the text left out; the headings' misread letters and footnote marks put right,
    and chapter numbers the scan misread (two chapters 12, a 0) put back in order."""
    out = []
    for p in ps:
        if not p.startswith("## "):
            out.append(p)
            continue
        h = p[3:]
        if RUNNING.match(h.lower()):
            continue
        if re.match(r"Amen\.\s", h, re.I) and out and not out[-1].startswith("## "):
            out[-1] += " Amen."   # the last word of the life, printed in the closing line
        for a, b in HEAD_FIX + (HEAD_EN if english else []):
            h = re.sub(a, b, h)
        h = re.sub(r"[A-Za-z]+", lambda m: m.group(0).capitalize() if m.group(0) in NAMES_LA else m.group(0), h)
        h = re.sub(r"^(\d{1,2}\. )([a-z])", lambda m: m.group(1) + m.group(2).upper(), h)
        h = h.strip().rstrip(",.").strip()
        if re.match(r"Kal", h) and out and out[-1].startswith("## "):
            out[-1] += ", " + h   # the second line of a title
            continue
        out.append("## " + h[:1].upper() + h[1:])
    idx = [k for k, p in enumerate(out) if re.match(r"## \d{1,2}\. ", p)]
    n = [int(re.match(r"## (\d+)", out[k]).group(1)) for k in idx]
    for j in range(1, len(n) - 1):
        if n[j] != n[j - 1] + 1 and n[j + 1] == n[j - 1] + 2:
            n[j] = n[j - 1] + 1
            out[idx[j]] = re.sub(r"^## \d+", f"## {n[j]}", out[idx[j]])
    return out


def first(ps, fixes):
    """The opening of a life: stray letters before it dropped, its first words put right (FIRST)."""
    for a, b in fixes:
        for k, p in enumerate(ps[:5]):
            if not p.startswith("## ") and re.search(a, p):
                ps[k] = re.sub(a, b, p, count=1).strip()
                break
    ps = [p for p in ps if p]
    while ps and not ps[0].startswith("## ") and len(ps[0].split()) < 6:
        ps = ps[1:]
    for k, p in enumerate(ps):
        if not p.startswith("## "):
            if len(p.split()) < 6:
                continue
            p = re.sub(r"^[\s,;.:]+", "", p)
            ps[k] = p[:1].upper() + p[1:]
            break
    return ps


def main(scan):
    L = open(scan, encoding="utf-8", errors="replace").read().split("\n")
    P = pages(L, next(i for i, l in enumerate(L) if "LIST OF SUBSCRIBERS" in re.sub(r"\s+", " ", l)))
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if not f.endswith("lives-of-the-saints.json"):
            for c in json.load(open(f, encoding="utf-8"))["chapters"]:
                VOCAB.update(w.lower() for p in c.get("english", []) for w in re.findall(r"[A-Za-z]+", p))
    for n in range(289, 623):
        for s in P.get(n, []):
            ws = re.findall(r"[A-Za-z]+", s)
            VOCAB.update(w.lower() for w in ws[1:-1])   # words whole within a line
            NAMES.update(ws[1:])
    chapters = []
    for lid, en, cy, about, (a, b), (c, d), lang in LIVES:
        numbered = not lid.startswith("bonedd") and lid != "brychan"   # the pedigrees are numbered lists, not chapters
        orig = [clean_orig(p, lang) for p in paragraphs(life_lines(P, a, b), numbered=numbered)]
        eng = [p if p.startswith("## ") else fix_en(brut_english.clean(p)) for p in paragraphs(life_lines(P, c, d), english=True, numbered=numbered)]
        orig, eng = tidy_heads(orig), tidy_heads(eng, True)
        orig, eng = first(orig, FIRST.get((lid, "o"), [])), first(eng, FIRST.get((lid, "e"), []))
        orig, eng = ([p for p in x if not re.search(r"^## .*\b\d \d \d", p)] for x in (orig, eng))   # a running head misread
        ch = dict(id=lid, en=en, cy=cy, welsh=[p for p in orig if p.strip("# ")], english=[p for p in eng if p.strip("# ")],
                  labCy=["The Latin", "Y Lladin"] if lang == "la" else ["The Welsh", "Y Gymraeg"], lang=lang)
        o_en, o_cy = ("the Latin", "y Lladin") if lang == "la" else ("the Welsh", "y Gymraeg")
        ch["sumEn"] = f"{en}: the whole of it, {o_en} beside W. J. Rees’s English of 1853, from The Lives of the Welsh Saints."
        ch["sumCy"] = f"{cy}: y cyfan, {o_cy} wrth ochr Saesneg W. J. Rees o 1853, o Fucheddau’r Saint."
        if about:
            ch["about"] = about
        if lid in PEOPLE:
            ch["also"] = ["person-" + PEOPLE[lid] + ".html"]
        chapters.append(ch)
    welsh = [c for c, v in zip(chapters, LIVES) if v[6] == "cy"]   # the h the scan reads as li, and its other usual misreadings
    brut_welsh.mend_li(welsh)
    confusions.mend(welsh, skip=())
    out = os.path.join(ROOT, "src", "library_texts", "lives-of-the-saints.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


if __name__ == "__main__":
    main(sys.argv[1])
