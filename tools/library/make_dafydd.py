"""Barddoniaeth Dafydd ab Gwilym (London, 1789) for the library: src/library_texts/barddoniaeth-dafydd-ab-gwilym.json
(welshOnly=True in src/library.py).

Usage: python3 tools/library/make_dafydd.py <barddoniaethdafy00dafy_djvu.txt> <bim_eighteenth-century_barddoniaeth-dafydd-ab-g_..._djvu.txt>

Two scans: B is the 1789 book itself (ECCO; long s read as ſ, often as f), A is the Liverpool reprint of 1873 (Cynddelw),
cleaner but with its own spelling, some readings changed and a few poems added. B leads: its numbers, its poems and its
words; A only votes. The scans are lined up line by line (exact anchors, then a fuzzy match in the gaps) and then word
by word: B's word stands when it is a known word, A's when B's is a scan slip (f for s, a lost drop capital, a garbled
word). Lines only in A (the 1873 additions) are left out; lines only in B stay if they read as clean verse.
Each poem is a "## " heading with the 1789 number and title ("## XII. Title"); the Ychwanegiad (appendix) poems are
"## Ychwanegiad I. Title"; titles the scans misread are in `TITLES`, the book's section heads in `SECTIONS`. Front: the
editors' address "At y Beirdd" (`ADDRESS`, read by hand from both scans). Left out: the two elegies on the bard before it
(1789 scan only, too torn), the English life and the English glossary at the end. The 1789 scan has some pages twice
(`drop_dup_pages`); spurious headings are found by B's own numbers read in rising order (`title_score` picks which to join).
"""
import collections, difflib, glob, itertools, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_cymrufu as CF               # noqa: E402

OUT = os.path.join(ROOT, "src", "library_texts", "barddoniaeth-dafydd-ab-gwilym.json")
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
NAMES = {"duw", "dduw", "nuw", "iesu", "mair", "fair", "crist", "morfudd", "forfudd", "dyddgu", "ddyddgu", "eiddig", "gryg", "gruffydd",
         "gruffudd", "dafydd", "madog", "benfras", "bangor", "mon", "fon", "dwynwen", "ddwynwen", "llanbadarn", "llanidloes", "rhosyr",
         "emlyn", "morganwg", "forganwg", "maesaleg", "faesaleg", "ieuan", "jeuan", "hywel", "tudur", "ednyfed", "fychan", "llewelyn",
         "lewelyn", "angharad", "fuallt", "rhydderch", "gogerddan", "nolgellau", "adda", "rhys", "rys", "wgan", "edward", "cadi",
         "fynyw", "ddyfi", "dyfi", "wenhwyfar", "feirion", "cynfrig", "cynin", "ifor", "nest", "gwilym", "meigen", "ffrainc",
         "wynedd", "gwynedd", "dyfed", "nyfed", "llanddwyn", "trefriw"}
# the 1789 titles, put right by hand from the two scans where the scan misread them (number, or "Y" + number in the Ychwanegiad)
TITLES = {
    "2": "Cennad o Faesaleg, llys Ifor Hael ym Morganwg, i Fon; yn deisyf i’w gymdeithion ei hepcor yno, o herwydd ei fawr groeso gan Ifor",
    "3": "I Ifor Hael, y bardd yn ymadaw a’i lys, i fyned i glera i Wynedd",
    "8": "I fanaches, ni welsai ond ei hwyneb gan ei chrefydd-wisg", "9": "I’r lleian", "11": "I yrru llatai i hudo manaches i’r llwyn",
    "12": "I ymddiheuro merch Ifor Hael", "14": "Mawl i Ieuan Gruffudd a’i ferch Dyddgu", "15": "I Ddyddgu", "16": "Yr iwrch yn llatai at Ddyddgu",
    "17": "I Ddyddgu ac eraill, ei gariadau", "18": "I Ddyddgu", "19": "Gwahoddiad Dyddgu i’r deildy",
    "20": "Bwriad o garu Dyddgu, — duchan i’r Bwa Bach, — a’i aflwydd am Forfudd",
    "21": "I Forfudd pan welodd y bardd hi gyntaf, yn Rhosyr ym Mon; ac yr anfonodd ei latai a gwin iddi, a hithau a’i gwrthododd, ac yn ddirmygus ei daflu am ben y gwas",
    "22": "I Forfudd, pan welodd hi yn nghor eglwys Bangor", "23": "Yn cwyno fod ei galon yn friwedig o gariad Morfudd",
    "24": "Cystudd y bardd am Forfudd", "25": "Gwallt Morfudd", "26": "Penwisg Morfudd", "28": "Yr wylan yn llatai at Morfudd",
    "29": "Arddelwi Morfudd i’r tair rhiain odidog gynt", "32": "Claddu y bardd o gariad",
    "33": "Pererindod Morfudd i Fynyw, i geisio maddeuant am ladd y bardd", "35": "Gwallt Morfudd", "36": "Traserch y bardd am Morfudd",
    "37": "I Forfudd pan ymgredodd a’r bardd", "38": "Tadmaeth serch Morfudd", "39": "Y niwl a luddiodd gywiro oed a Morfudd",
    "42": "Morfudd a’r bardd yn chwarau cnau i’m llaw", "43": "Y cae bedw, a roes Morfudd", "44": "Y daran a ddychrynasai Morfudd a’r bardd",
    "47": "Y banadl-lwyn", "48": "Cystudd ac aflwydd y bardd am Forfudd", "49": "Serchawgrwydd Morfudd",
    "50": "I’r ysgyfarnog a ddychrynasai Morfudd, a aethai i’r llwyn i gadw oed a’r bardd",
    "56": "Mawl i Forfudd, — a’i gystudd am dani, ac yn edliw ei gwyniaith a’i hanwadalrwydd",
    "58": "Y bardd yn gofyn tal i Forfudd am hir garu, — hithau yn edliw ei lyfrdra",
    "59": "Ymddyddan rhwng y bardd a Morfudd ar doriad y dydd",
    "61": "I ofyn cymmod i Forfudd a ddigiasai am ryw air amryfus", "62": "Arddelwi Morfudd i’r haul",
    "66": "I Forfudd pan oedd y gair ei bod ar briodi y Bwa Bach", "67": "Y diofryd o fyth briodi o achos rhoi Morfudd i arall",
    "70": "Chwedl y gog, — o briodi Morfudd a’r Bwa Bach", "71": "I Forfudd pan briododd y Bwa Bach",
    "72": "I yrru y cyffylog yn llatai at Forfudd gwedi iddi briodi y Bwa Bach",
    "73": "Yr hen ddihareb, “trech a gais ac a geidw”, — cywydd i Eiddig", "76": "Honaid y difwyna Eiddig wedd Morfudd",
    "78": "Y llwyn bedw", "79": "Ymbil ar Ddwynwen santes wneud llatteiaeth rhyngtho a Morfudd", "80": "Cywydd i Forfudd ar ol ei dwyn oddiar y Bwa Bach",
    "81": "Hanes fal y dygodd y bardd Forfudd oddiar y Bwa Bach", "83": "Gwahoddiad Morfudd i’r deildy",
    "85": "Yr het fedw a blethodd Morfudd i’r bardd", "87": "Morfudd a’r bardd yn y deildy",
    "88": "I Forfudd pan flinwyd y bardd a chyfraith am ei dwyn oddiar y Bwa Bach", "90": "Duchan i Eiddig",
    "91": "I Forfudd pan orfu i’r bardd ei hedfryd i’r Bwa Bach", "92": "Cwyn y bardd pan orfu arno dalu iawn i’r Bwa Bach am ddwyn Morfudd",
    "93": "Erfyniad i’r haul dywynu lles a ffyniant ar Forganwg, am i wyr y fro honno ryddhau y bardd o dan bwys cyfraith y Bwa Bach am ddwyn Morfudd",
    "94": "I Eiddig a dorodd lwyn coed",
    "99": "Dymuniad o foddi y Bwa Bach, a oedd yn myned yn rhyw swyddog gyda Rhys Gwgan i Ffrainc a 300 o wyr gantho tan Edward III.",
    "100": "Cas Eiddig i’r gog", "101": "Y Grawys, — tymor i ymwrthod a Morfudd", "107": "Mawl i’r fran",
    "111": "Yr hun felus, — y bardd yn breuddwydio am Forfudd", "113": "Duchan i’r garreg lefain a attebai y bardd",
    "114": "Duchan i’r Bwa Bach am dori llwyni lle cynhaliai y bardd oed a Morfudd, — mawl i’r eos",
    "116": "Mawl i Fai, a duchanu y mis du", "117": "Morfudd yn heuru i’r bardd heneiddio", "119": "Y cywydd diweddaf i Forfudd",
    "120": "G. Gryg yn goganu D. ab Gwilym o herwydd ei draserch am Forfudd",
    "121": "Dafydd yn atteb, gan heuru mai benthycca cerdd yr oedd G. Gryg", "122": "Ymddiffyniad G. Gryg, yn dangos y medrai ganu",
    "123": "Dafydd yn atteb trwy ymffrost, ac yn herio G. Gryg", "124": "Gwrthatteb G. Gryg, yn annog Dafydd", "125": "Dafydd yn atteb i dawelu G. Gryg",
    "126": "Gwrthatteb G. Gryg", "128": "Marwnad Gruffydd Gryg", "134": "Y cleddyf, gan ddangos ei gampau", "136": "Diweirdeb merched Llanbadarn",
    "140": "Y murddyn", "141": "I ferch a gollasai ei chydnabod a’r bardd", "143": "Y dewiniaeth", "145": "I’r biogen", "146": "I’r tafod",
    "147": "I’r cae bedw a modrwy a gawsai Madog Benfras y bardd gan ei gariad", "148": "I Wenhwyfar o Fon a achwynasai ar y bardd wrth ei gwr",
    "149": "Ymddyddan rhwng y bardd a’r brawd llwyd", "152": "Ymddiddan a merch dan ei ffenestr", "156": "I hen gariad a’i gollyngasai yn angof",
    "157": "I ofyn cymmod", "159": "I’r dylluan", "160": "I’r fedwen a wnaed yn bawl haf yn Llanidloes", "161": "I’r ffenestr dderw",
    "165": "I hen wrach a gododd o’i gwely i geisio dal y bardd", "168": "I ferch i’w gwrthod oni chai y bardd hi", "175": "Yr hiraeth",
    "177": "I ferch ni roddai atteb", "179": "I ferch a wrthododd y bardd o eisieu ei fod yn gyfoethog",
    "181": "Traethodl y gath a’r llygoden", "186": "Cyffelybiad tegwch rhiain i’r adarwr",
    "189": "I yrru’r biogen yn llatai at wraig o Feirion", "190": "I yrru’r alarch yn llatai", "193": "Amcaniad o ddwyn rhiain",
    "194": "Trwstaneiddrwydd y bardd ar y ia wrth dy ei gariad", "196": "Cyngor y bardd i wraig a briodasai gar iddo, yr hwn oedd afreolus",
    "199": "Arwyrain morwyn a’i henw ydoedd Cadi", "202": "I’r cusan", "206": "Y brithyll yn llatai", "207": "Ar waith merched yn ymbincio",
    "208": "Aflwydd y bardd ar nos dywyll, a mawl i’r ser a oleuodd yn ddiogel", "209": "Traserch y bardd am riain ni’s rhoddai obaith iddo o’i chariad",
    "210": "Ymddiddan rhwng y bardd a’r gog a anfonasai ar latteiaeth", "212": "Pan fuasai y bardd yn cyfwrdd a’i gariad",
    "214": "I ferch a anghofiasai y cariad a fuasai rhyngthi a’r bardd",
    "215": "Y bardd yn cyffelybu ei hun mewn cariad i un yn ceisio dal ei gysgod",
    "216": "I’r awrlais a ddeffroasai y bardd pan ydoedd yn breuddwydio am ei gariad",
    "217": "I un o’r brodyr llwydion a gynghorasai y bardd i ymadael a’i gariad", "220": "I ferch a adawsai y bardd, — i’w hail ymofyn",
    "223": "Traserch y bardd am riain", "225": "I ferch a roesai gollen i’r bardd",
    "228": "Awdl o folawd i Ddeon Bangor, sef Hywel ab Tudur ab Ednyfed Fychan", "229": "Awdl foliant i Ieuan o Fon",
    "230": "Duchan i Rys Meigen, yr hwn a syrthiodd yn farw pan a’i canodd D. ab Gwilym yn ei wydd, am i Rys ganu yn warthus iddo yn gyff-cler yn llys Llewelyn o Emlyn",
    "231": "Arwyrain Llewelyn ab Gwilym Fychan, o Emlyn, a’r Cryngae yn Nyfed, yswain; ewythr ac athro y bardd, — gwr cyfarwydd ar fesurau y ddwy gerdd",
    "232": "Awdl farwnad Llewelyn ab Gwilym Fychan", "233": "Cof Angharad Hael o Fuallt, gwraig Ieuan Llwyd",
    "234": "Marwnad Rhydderch ab Ieuan Llwyd o’r Gogerddan",
    "235": "Marwnad a wnaeth D. ab Gwilym pan glywodd chwedl anwir am farw ei gyfaill Madog Benfras y bardd",
    "236": "Marwnad Gruffydd ab Adda ab Dafydd y bardd, a las yn Nolgellau; yr hwn a ganodd o gylch B.A. 1290",
    "240": "Rhinweddau ein Iachawdwr", "241": "Awdl ar anedigaeth a dioddefaint ein Iachawdwr", "242": "Buchedd a dioddefaint ein Iachawdwr",
    "244": "Mawl am brynedigaeth dynol anian", "245": "Cyfaddefiad y bardd o’i gamweddau",
    "246": "Marwysgafyn y bardd, — englynion a gant ar ei glaf-wely",
    "Y1": "Arwyrain Morfudd, — yn ymbil iddi dosturio", "Y2": "Mawl i Forfudd, a thraserch y bardd am dani",
    "Y3": "Aflwyddiant am golli Morfudd, a oedd yn cael ei rhoi yn briod i’r Bwa Bach", "Y5": "Arwyrain y celli, — hyfrydwch bod efo Morfudd yno",
    "Y6": "Mawl i’r clos neu’r deildy, — gwahodd Morfudd yno", "Y7": "Trwstaneiddiwch y bardd yn myned i ymweled a Morfudd",
    "Y9": "Y bardd mewn henaint yn dwyn i gof fal y bu gynt", "Y12": "Mawl i’r haf, — cwyn o’i golli",
    "Y13": "I yrru’r fwyalchen at Ifor Hael i Faesaleg", "Y16": "Y cywydd diweddaf a gant y bardd",
}


def lexicon():
    """The library's Welsh words, without this book's own (so that a rebuild never learns its own slips)."""
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if os.path.basename(f) in ("cymru-fu.json", os.path.basename(OUT)):
            continue
        for ch in json.load(open(f, encoding="utf-8"))["chapters"]:
            if ch.get("lang") != "la":
                for p in ch.get("welsh", []):
                    c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p))
    return c


def lines_of(path):
    return [l.rstrip() for l in open(path, encoding="utf-8") if l.strip()]


def find(L, pat, start=0):
    for i in range(start, len(L)):
        if re.search(pat, L[i]):
            return i
    raise SystemExit(f"marker not found: {pat}")


def deacc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


def key(l):
    k = re.sub(r"[^a-z]", "", deacc(l.lower().replace("ſ", "s")))
    return k


def clean_b(l):
    l = l.replace("ſ", "s").replace("ﬁ", "fi").replace("ﬂ", "fl")
    l = re.sub(r"[\s|]+\d{1,3}\s*[|.,:;]?\s*$", "", l)        # the line numbers every fourth line
    l = re.sub(r"^\s*[|«»_]+\s*", "", l)
    l = re.sub(r"\s*[|_]+\s*$", "", l)
    return re.sub(r"\s+", " ", l).strip()


def clean_a(l):
    l = re.sub(r"\s+", " ", l).strip()
    # the 1873 scan's usual slips: lw read as hv, w as vv, th as lh at a word's end
    l = re.sub(r"(?<=[a-z])hv(?=[a-z])", "lw", l).replace("vv", "w")
    l = re.sub(r"(?<=[aeiouwy])lh\b", "th", l)
    l = re.sub(r"^\*\s*['’]?\s*|^\*\*\s*|^•\s*", "“", l) if re.match(r"^(\*|•)", l) and len(l) > 6 else l
    return l


def roman(s):
    s = s.upper().replace("1", "I").replace("J", "I").replace("|", "I")
    if not re.fullmatch(r"[IVXLC]+", s):
        return None
    v = 0
    for a, b in itertools.zip_longest(s, s[1:]):
        x = ROMAN[a]
        v += -x if b and ROMAN[b] > x else x
    return v


def to_roman(n):
    out = ""
    for v, r in [(100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v:
            out, n = out + r, n - v
    return out


NUM_RE = re.compile(r"^\W{0,2}([IVXLCJl1|]{1,9})\s?[.,]?\s*\|?\s*$")


def numeral(l):
    m = NUM_RE.match(l.strip())
    if not m:
        return None
    t = m.group(1).replace("l", "I")
    if len(t) < 2 and not re.search(r"[.,]", l):
        return None
    return roman(t)


def is_caps(t):
    let = [c for c in t if c.isalpha()]
    return len(let) >= 4 and sum(c.isupper() for c in let) >= 0.7 * len(let)


# ---------------------------------------------------------------- alignment

def sim(a, b):
    if not a or not b:
        return 0.0
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    if sm.real_quick_ratio() < 0.45 or sm.quick_ratio() < 0.45:
        return 0.0
    return sm.ratio()


def align(A, B):
    """Pairs of (i, j) with None for a line on one side only, in order."""
    kA = [key(x) if len(key(x)) >= 8 else f"#a{i}" for i, x in enumerate(A)]
    kB = [key(x) if len(key(x)) >= 8 else f"#b{j}" for j, x in enumerate(B)]
    sm = difflib.SequenceMatcher(None, kA, kB, autojunk=False)
    out, i0, j0 = [], 0, 0
    for i, j, n in sm.get_matching_blocks():
        out += gap(A, B, i0, i, j0, j)
        out += [(i + k, j + k) for k in range(n)]
        i0, j0 = i + n, j + n
    return out


def gap(A, B, i0, i1, j0, j1):
    n, m = i1 - i0, j1 - j0
    if n == 0 or m == 0 or n * m > 250000:
        return [(i, None) for i in range(i0, i1)] + [(None, j) for j in range(j0, j1)]
    ka = [key(A[i]) for i in range(i0, i1)]
    kb = [key(B[j]) for j in range(j0, j1)]
    S = [[0.0] * (m + 1) for _ in range(n + 1)]
    T = [[0] * (m + 1) for _ in range(n + 1)]
    for x in range(1, n + 1):
        for y in range(1, m + 1):
            best, t = S[x - 1][y], 1
            if S[x][y - 1] > best:
                best, t = S[x][y - 1], 2
            s = sim(ka[x - 1], kb[y - 1])
            if s >= 0.5 and S[x - 1][y - 1] + s - 0.4 > best:
                best, t = S[x - 1][y - 1] + s - 0.4, 3
            S[x][y], T[x][y] = best, t
    x, y, out = n, m, []
    while x or y:
        t = T[x][y] if x and y else (1 if x else 2)
        if t == 3:
            out.append((i0 + x - 1, j0 + y - 1)); x, y = x - 1, y - 1
        elif t == 1:
            out.append((i0 + x - 1, None)); x -= 1
        else:
            out.append((None, j0 + y - 1)); y -= 1
    return out[::-1]


# ---------------------------------------------------------------- word vote

TOK = re.compile(r"^([^\w]*)(.*?)([^\w]*)$")


def core(t):
    return re.sub(r"[^a-zâêîôûŵŷäëïöüẅÿáéíóúẃýàèìòùẁỳ']", "", t.lower().replace("’", "'"))


def subseq(x, y):
    it = iter(y)
    return all(c in it for c in x)


class Voter:
    def __init__(self, ext, own_b):
        self.ext, self.own_b = ext, own_b

    def valid(self, w):
        w = w.strip("'").lower()
        parts = [p for p in w.split("'") if p]
        return bool(parts) and all(self.ext.get(p, 0) >= 1 or self.own_b.get(p, 0) >= 3 or p in ("r", "m", "n", "th", "i", "y", "a", "o", "ei", "w", "u") for p in parts)

    def freq(self, w):
        return sum(self.ext.get(p, 0) + 3 * self.own_b.get(p, 0) for p in w.strip("'").split("'") if p)

    def choose(self, a, b):
        ca, cb = core(a), core(b)
        if not cb:
            return a
        if not ca:
            return b
        if deacc(ca) == deacc(cb):
            return b
        if len(ca) == len(cb) and all(x == y or (x == "s" and y == "f") for x, y in zip(ca, cb)):
            return a                        # long s read as f
        if len(ca) == len(cb) + 1 and ca.endswith(cb) and b[:1].isupper():
            return a                        # the drop capital lost
        vb, va = self.valid(cb), self.valid(ca)
        if not vb and "f" in cb.lower():
            b2 = fix_s(b, self)
            if b2 != b:
                return b2                   # long s read as f, where A misread the word too
        if va and len(cb) < len(ca) and subseq(cb, ca) and not (vb and re.sub(r"(.)\1", r"\1", ca) == cb):
            return a                        # B lost letters (a for da, FOR for IFOR)
        if vb and va and len(ca) == len(cb):
            return b if self.freq(cb) >= self.freq(ca) else a
        if vb:
            return b
        if va:
            return a
        return a

    def line(self, a, b):
        a, b = (re.sub(r"\s+([,;:!?.])", r"\1", x) for x in (a, b))
        ta, tb = a.split(), b.split()
        na, nb = [core(t) for t in ta], [core(t) for t in tb]
        out = []
        sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                out += [tb[j] if not re.search(r"[^\w'’,.;:!?\-—()“”\"]", tb[j]) else ta[i] for i, j in zip(range(i1, i2), range(j1, j2))]
            elif op == "replace" and i2 - i1 == j2 - j1:
                out += [self.choose(ta[i], tb[j]) for i, j in zip(range(i1, i2), range(j1, j2))]
            elif op == "replace":
                bs = [x for x in nb[j1:j2] if x]
                if bs and all(self.valid(x) for x in bs) and sim("".join(na[i1:i2]), "".join(nb[j1:j2])) >= 0.75:
                    out += tb[j1:j2]
                else:
                    out += ta[i1:i2]
            elif op == "delete":
                if not (len(tb) < 0.7 * len(ta) and (i1 == 0 or i2 == len(ta))):   # A joins two short lines of B
                    out += ta[i1:i2]
            else:   # only in B
                out += [tb[j] for j in range(j1, j2) if nb[j] and self.valid(nb[j]) and len(nb[j]) > 1 and not re.search(r"[^\w'’,.;:!?\-—]", tb[j])]
        return " ".join(out)


# ---------------------------------------------------------------- building

PAGEHEAD = re.compile(r"^(barddoniaeth|barddoniaet|dafyddabgwilym|dabgwilym|dafyddab|abgwilym|bardd|diwedd)")


def junk(l):
    k = key(l)
    if len(k) < 4 or (len(k) < 6 and not is_caps(l)) or (PAGEHEAD.match(k) and len(k) < 22):
        return True
    let = sum(c.isalpha() for c in l)
    return let < 0.6 * len(l.replace(" ", ""))


def fix_s(w, voter):
    """B-only words: try f -> s (long s) where the word is not known."""
    c = core(w)
    if not c or voter.valid(c) or "f" not in c:
        return w
    idx = [k for k, ch in enumerate(w) if ch in "fF"][:4]
    for r in range(1, len(idx) + 1):
        for combo in itertools.combinations(idx, r):
            v = "".join(("s" if ch == "f" else "S") if k in combo else ch for k, ch in enumerate(w))
            if voter.valid(core(v)):
                return v
    return w


def clean_verse_b(l, voter):
    toks = l.split()
    if len(toks) < 2 or re.match(r"^[*+†‡§]", l) or junk(l):
        return None
    toks = [fix_s(t, voter) for t in toks]
    cores = [core(t) for t in toks]
    if re.search(r"\d", l) or len("".join(cores)) < 8 or any(re.fullmatch(r"[A-Z]{2,}\W*", t) for t in toks[1:]):
        return None
    good = sum(voter.valid(c) and (len(c) > 1 or c in "aioyw") for c in cores if c)
    n = sum(1 for c in cores if c)
    return " ".join(toks) if good >= (n if len("".join(cores)) < 12 else 0.85 * n) else None


def drop_dup_pages(B, b0, b1, back=160):
    """The 1789 scan has some pages twice: blank the later copy (a line seen just before, and the short lines between)."""
    seen, dup = {}, []
    for j in range(b0, b1):
        k = key(B[j]).replace("f", "s")
        if len(k) < 10:
            continue
        sig = (k[:12], k[-6:])
        if (k in seen and j - seen[k] < back) or (sig in seen and j - seen[sig] < back):
            dup.append(j)
        seen[k] = seen[sig] = j
    spans = []
    for j in dup:
        if spans and j - spans[-1][1] <= 8:
            spans[-1][1], spans[-1][2] = j, spans[-1][2] + 1
        else:
            spans.append([j, j, 1])
    n = 0
    for a, b, c in spans:
        if c >= 3:
            # the copy's heading lines just before its first repeated line
            while a - 1 > b0 and (numeral(B[a - 1]) or is_caps(B[a - 1]) or junk(B[a - 1])) and a - 1 > spans[0][0] - 400:
                k = key(B[a - 1])
                if not (numeral(B[a - 1]) or junk(B[a - 1])) and not any(key(B[x]) == k for x in range(max(b0, a - back), a - 1)):
                    break
                a -= 1
            for j in range(a, b + 1):
                B[j] = ""
                n += 1
    return n


def title_score(t, voter):
    tw = [core(w) for w in t.split() if len(core(w)) >= 2]
    if not tw or not re.match(r"^[^\W\d_]", t):
        return -1
    return sum(voter.valid(w) for w in tw) / len(tw) * min(1, len(tw) / 2) - 0.5 * len(re.findall(r"[^\w\s,.;:'’—-]", t)) / max(1, len(t)) * 10


def opens_poem(items, t):
    """The first word of a poem is printed in capitals: is the next verse line (past lines only in A) such a line?"""
    while t < len(items) and items[t][1] == "a":
        t += 1
    if t >= len(items) or items[t][0] != "verse":
        return False
    w = re.sub(r"[^\w]", "", items[t][2].split()[0]) if items[t][2].split() else ""
    return len(w) >= 2 and w.isupper()


def repair(ev, A, B):
    """Pair lines left over on both sides (the 1873 reprint sets some poems in another order) by their letters."""
    ua = [i for i, j in ev if j is None and len(key(A[i])) >= 10]
    grams = collections.defaultdict(set)
    for i in ua:
        k = key(A[i])
        for g in {k[x:x + 3] for x in range(len(k) - 2)}:
            grams[g].add(i)
    used, match = set(), {}
    for i, j in ev:
        if i is not None or j is None:
            continue
        k = key(B[j])
        if len(k) < 10:
            continue
        cnt = collections.Counter()
        for g in {k[x:x + 3] for x in range(len(k) - 2)}:
            cnt.update(grams.get(g, ()))
        best, bs = None, 0.62
        for c, _ in cnt.most_common(8):
            if c in used:
                continue
            sv = sim(key(A[c]), k)
            if sv > bs:
                best, bs = c, sv
        if best is not None:
            used.add(best)
            match[j] = best
    out = []
    for i, j in ev:
        if i is not None and i in used and j is None:
            continue
        if i is None and j in match:
            out.append((match[j], j))
        else:
            out.append((i, j))
    return out


def build(pa, pb):
    A0, B0 = lines_of(pa), lines_of(pb)
    a_pre = find(A0, r"^AT\s+Y\s+BEIRDD"); a_pre_end = find(A0, r"Gorph\.\s+1,\s+1789", a_pre)
    a0 = find(A0, r"^Caniadau\s+i'w\s+Gynorthydd"); a1 = find(A0, r"ENGLISH\s+TRANSLATIONS", a0)
    b_pre = find(B0, r"BEIRDD, AC EREILL A GARANT") - 1; b_pre_end = find(B0, r"^Gorph 1, 1789", b_pre)
    b0 = find(B0, r"^CYNHWYSIAD", b_pre_end) + 1; b1 = find(B0, r"ACCOUNT OF MEN AND PLACES", b0)
    A = [clean_a(x) for x in A0]
    B = [clean_b(x) for x in B0]
    dups = drop_dup_pages(B, b0, b1)
    ext = lexicon()
    toks = [w for x in A[a0:a1] + B[b0:b1] for w in re.findall(r"[^\W\d_]+", x)]
    mender = CF.Mender(toks, ext)
    own_b = collections.Counter(w.lower() for x in B[b0:b1] for w in re.findall(r"[^\W\d_]+", x))
    voter = Voter(ext, own_b)
    VOTER[:] = [voter]
    A = [CF.mend_text(x, mender) for x in A]

    # proper names: capitalised inside a line more often than not (A, 1873, keeps the case)
    capc, lowc = collections.Counter(), collections.Counter()
    for x in A[a0:a1] + B[b0:b1]:
        for w in re.findall(r"[^\W\d_]+", x)[1:]:
            (capc if w[0].isupper() and not w.isupper() else lowc)[w.lower()] += 1
    proper = {w for w in capc if capc[w] > lowc[w] and capc[w] >= 2} | NAMES

    def title_case(t):
        t = re.sub(r"\s*[,.:;]\s*$", "", t.strip())
        ws = ["i" if w == "1" else ("i" + w[1:] if re.fullmatch(r"1['’]r", w) else w) for w in t.split()]
        out = []
        for k, w in enumerate(ws):
            lw = w.lower()
            c = core(lw).strip("'")
            if k == 0 or c in proper or c.split("'")[-1] in proper:
                m = re.match(r"^(\W*)(\w)(.*)$", lw)
                lw = (m.group(1) + m.group(2).upper() + m.group(3)) if m else lw
            out.append(lw)
        s = " ".join(out)
        s = re.sub(r"^(?:1|/|l|T|J)(?=\s|['’]r\b)", "I", s)
        s = re.sub(r"\b(Ifor|Ior|Angharad) hael\b", r"\1 Hael", s)
        s = re.sub(r"\b([Bb])wa bach\b", r"\1wa Bach", s).replace("Ieuan llwyd", "Ieuan Llwyd").replace("Jeuan", "Ieuan")
        s = re.sub(r"\s*[—–-]+\s*", " — ", s).replace("( ", "(").replace(" )", ")")
        return s

    # ---- the poems: first one stream of kinds, then headings parsed from it
    pairs = align(A[a0:a1], B[b0:b1])
    ev = [(None if i is None else a0 + i, None if j is None else b0 + j) for i, j in pairs]
    ev = repair(ev, A, B)
    items = []          # (kind, side, text, num)
    for e_k, (i, j) in enumerate(ev):
        la = A[i] if i is not None else ""
        lb = B[j] if j is not None else ""
        if j is not None and re.match(r"^Y\s?CHWANEGIAD", lb):
            items.append(("app", "b", lb, None)); continue
        nb, na = (numeral(lb) if lb else None), (numeral(la) if la else None)
        if nb or na:
            items.append(("num", "b" if nb else "a", lb if nb else la, nb or na)); continue
        if i is not None and j is not None and junk(la) != junk(lb):
            i, j, la, lb = (None, j, "", lb) if junk(la) else (i, None, la, "")
        if i is not None and j is not None:
            if junk(la) and junk(lb):
                continue
            items.append(("caps" if is_caps(la) or is_caps(lb) else "verse", "p", voter.line(la, lb), None, "" if junk(la) else la, "" if junk(lb) else lb))
        elif j is not None:
            if is_caps(lb) and not junk(lb):
                items.append(("caps", "b", lb, None, "", lb))
            else:
                v = clean_verse_b(lb, voter)
                if v:
                    items.append(("verse", "b", v, None))
        elif not junk(la):
            near_b = any(ev[x][0] is None and ev[x][1] is not None for x in range(max(0, e_k - 2), min(len(ev), e_k + 3)))
            toks = [core(w) for w in la.split() if core(w)]
            clean = len(toks) >= 3 and len("".join(toks)) >= 14 and not is_caps(la) and sum(voter.valid(w) for w in toks) >= 0.85 * len(toks) and not re.search(r"\d", la)
            items.append(("verse", "A" if near_b and clean else "a", la, None))
    if os.environ.get("ITEMS"):
        for x in items[:int(os.environ["ITEMS"])]:
            print("ITEM", x[0], x[1], x[2][:70], x[3])
    poems, cur, n, appendix = [], None, 0, False
    dropped_a, kept_b, kept_a, warn, section = [], [], [], [], None
    k = 0
    while k < len(items):
        kind, side, text, num = items[k][:4]
        if kind == "app":
            appendix, n, k = True, 0, k + 1
            continue
        if kind in ("num", "caps"):
            t, nums, caps = k, [], []
            while t < len(items) and (items[t][0] == "num" or (items[t][1] == "a" and t + 1 < len(items) and items[t + 1][0] in ("num", "caps"))):
                if items[t][0] == "num":
                    nums.append(items[t])
                t += 1
            hasb = any(x[1] == "b" for x in nums) or (kind == "caps" and side == "b" and not nums and opens_poem(items, k + 1)
                                                      and sum(voter.valid(core(w)) for w in text.split()) >= max(2, 0.7 * len(text.split())))
            while t < len(items) and items[t][0] == "caps":
                if items[t][1] == "p" or hasb or (items[t][1] == "b" and caps):
                    caps.append(items[t])
                t += 1
            if caps and re.match(r"^(caniadau|cywyddau|canuau|amrywganiadau)", key(caps[0][2])):
                section = title_case(" ".join(c[2] for c in caps))
                k = t
                continue
            if not caps or all(c[1] == "a" for c in caps):
                if caps and all(c[1] == "a" for c in caps):      # a poem the 1873 reprint added: skip it whole
                    t2 = t
                    while t2 < len(items) and items[t2][1] == "a":
                        dropped_a.append((n, appendix, items[t2][2])); t2 += 1
                    t = t2
                k = t
                continue
            n += 1
            bn = [x[3] for x in nums if x[1] == "b"]
            ta = " ".join(c[4] for c in caps if c[4]).replace("- ", "-")
            tb = " ".join(c[5] for c in caps if c[5]).replace("= ", "").replace("- ", "-")
            ta, tb = ta.lower(), tb.lower()
            title = voter.line(ta, tb) if ta and tb else (tb or ta)
            title = " ".join(fix_s(w, voter) for w in CF.mend_text(title, mender).split())
            cur = {"n": n, "bn": bn[0] if bn else None, "app": appendix, "title": title_case(title), "ta": ta, "tb": tb, "lines": [], "section": section}
            section = None
            poems.append(cur)
            k = t
            continue
        if cur is not None:
            if side == "A" and not cur["lines"] and not re.match(r"^[A-Z]{2,}\b", text):
                side = "a"                  # a title line of the reprint, not verse
            if side == "a":
                dropped_a.append((cur["n"], cur["app"], text))
            else:
                cur["lines"].append(text)
                if side == "A":
                    kept_a.append((cur["n"], text))
                if side == "b":
                    kept_b.append((cur["n"], text))
        k += 1

    tidy_poems = []
    for p in poems:
        p["raw"] = p["title"]
        p["title"] = re.sub(r"^[\d\W]+(?=[^\W\d_]{2})", "", p["title"])
        p["title"] = p["title"][:1].upper() + p["title"][1:]
        if tidy_poems and len(tidy_poems[-1]["lines"]) <= 2 and tidy_poems[-1]["app"] == p["app"]:
            q = tidy_poems.pop()
            qt, pt = key(q["title"]), key(p["title"])
            if not (pt.startswith(qt) or qt == pt or q["lines"]):
                p["title"] = q["title"] + " " + p["title"][0].lower() + p["title"][1:]
            p["section"] = p["section"] or q["section"]
            p["bn"] = p["bn"] or q["bn"]
        tidy_poems.append(p)
    # spurious headings: B's own numbers, read in rising order, say how many poems lie between; where there are too many,
    # the headings with the worst-read titles (and no number of their own) are joined to the poem before
    out = []
    for app in (False, True):
        ps = [p for p in tidy_poems if p["app"] == app]
        pts = [(k, p["bn"]) for k, p in enumerate(ps) if p["bn"]]
        best = []                                   # longest chain with rising numbers, no faster than the poems
        for k, (i, b) in enumerate(pts):
            prev = max((c for c in best if c[-1][1] < b and b - c[-1][1] <= i - c[-1][0] + 3), key=len, default=[])
            if b <= i + 4:
                best.append(prev + [(i, b)])
        chain = max(best, key=len, default=[])
        chain = [(-1, 0)] + chain + [(len(ps), (chain[-1][1] if chain else 0) + len(ps) - (chain[-1][0] if chain else -1))]
        drop = set()
        for (i, x), (j, y) in zip(chain, chain[1:]):
            extra = (j - i) - (y - x)
            if extra > 0:
                inchain = {c[0] for c in chain}
                cands = sorted((k for k in range(i + 1, j) if k not in inchain), key=lambda k: title_score(ps[k]["raw"], voter))
                drop.update(cands[:extra])
            elif extra < 0:
                warn.append(f"{-extra} poem heading(s) missing between B {x} and {y}")
        for k, p in enumerate(ps):
            if k in drop:
                warn.append(f"joined to the poem before: {p['title']!r}")
                out[-1]["lines"] += p["lines"]
            else:
                out.append(p)
    tidy_poems = out
    poems, n, app = tidy_poems, 0, False
    for p in poems:
        if p["app"] != app:
            n, app = 0, p["app"]
        n += 1
        p["n"] = n
        if p["bn"] and p["bn"] != n:
            warn.append(f"poem {'Y' if app else ''}{n} B reads {p['bn']}: {p['title'][:50]}")
    # ---- the front: the two elegies (B only) and the address (both)
    # (the two elegies on the bard printed before the address are in the 1789 scan only, and too torn to read whole: left out)
    # the address is short and both scans are torn in places: read by hand from the two (1789 spelling where the 1789 scan shows it)
    front = ADDRESS
    warn += [f"A only, kept: {x}" for x in kept_a]
    return poems, front, dropped_a, kept_b, warn, mender


def address(A, B, voter, title_case):
    """The prose address: A's paragraphs, B's words where they are good."""
    def toks(L):
        out, ends = [], []
        for x in L:
            if not x.strip():
                continue
            ws = x.split()
            if out and out[-1].endswith("-") and ws:
                out[-1] = out[-1][:-1] + ws[0]
                ws = ws[1:]
                if ends:
                    ends[-1] = False
            out += ws
            ends += [False] * len(ws)
            if ws and re.search(r"[.?!:]\W*$", ws[-1]) and len(x) < 45:
                ends[-1] = True
        return out, ends
    ta, ea = toks(A[2:])
    tb, _ = toks([x for x in B[2:] if not junk(x)])
    na, nb = [core(t) for t in ta], [core(t) for t in tb]
    out = []
    sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            out += [(i, voter.choose(ta[i], tb[j])) for i, j in zip(range(i1, i2), range(j1, j2))]
        else:
            out += [(i, ta[i]) for i in range(i1, i2)]
    paras, cur = [], []
    for i, w in out:
        cur.append(w)
        if ea[i]:
            paras.append(" ".join(cur)); cur = []
    if cur:
        paras.append(" ".join(cur))
    paras = [re.sub(r"\s*\(Rhif\. 53\)", "", p) for p in paras]
    return ["## At y Beirdd, ac Ereill a Garant Farddoniaeth Cymreig"] + paras


def finish(line):
    line = CF.tidy(line)
    line = re.sub(r"^(?:[„‚»«*•|]+|cc|ec|\(\()\s+", "", line)             # stray marks the scans read before a line
    line = re.sub(r"(\s*—){2,}", "—", line).replace(";;", ";").replace(",,", ",").replace("!!", "!").replace("??", "?")
    line = re.sub(r"\s+[,;:]$", "", line)
    # the first word of a poem is printed in capitals: keep it as a word
    return line


# the book's own section heads, before the poem that opens each (the scan reads them poorly)
SECTIONS = {1: "Caniadau i’w gynnorthydd Ifor Hael a’i deulu", 14: "Cywyddau i Ddyddgu", 21: "Amryw ganiadau i Forfudd",
            120: "Cywyddau yr ymryson rhwng Dafydd ab Gwilym a Gruffydd Gryg", 129: "Caniadau ar amryw destynau"}
ADDRESS = [
    "## At y Beirdd, ac Ereill a Garant Farddoniaeth Cymreig",
    "Ydym yn eich cyfarch â Gwaith yr hynod Fardd Dafydd ab Gwilym, yn y diwyg gorau a allasom ni iddo. — Y Bardd hwn, fal y gwyddoch, sydd yn haeddu yn dda ymgeledd a chadwraeth, canys pa un o’r Beirdd Cymreig sydd yn rhagori arno? Pwy burach a chyfoethocach ei iaith, lyfnach a gwastatach ei ymadrodd? Neu, pwy mwy melus ei beroriaeth nag ef? Ond gan ddarfod i’r cyfaill Gwilym Owain osod allan ei odidawgrwydd a’i gynneddfau awenyddol yn y Rhagymadrodd Seisnig, afreidiol yma ail adrodd, ond rhoddi rhyw ychydig hanes am drefn y casgliad a’r cyhoeddiad.",
    "Corph y gwaith a ysgrifenwyd allan o lyfrau y brodyr Lewys, Rhisiart, a Gwilym Morrus o Fon, cynneddfau a godidog gampau y gwyr hynny ni’s anghofir tra bo barddoniaeth yn yr iaith Gymraeg. Pan dderyw ini gyntaf ymdrin â’r gwaith amcanasom osod allan yr amrywiaeth yn yr ysgriflyfrau; ond pan deimlasom eu pwys ac ystyriad eu hanferth rifedi fe orfu ini ymadael a’r ymgais, ac ymegnio i ddethol y darlleniad gorau o ran purdeb iaith, synwyr, a chynghanedd. Ac fe allai i ni yn hynny gamsyniad a chamfarnu mewn llaweroedd o fanau, ond boed hynny fal y mynno, gwnaethom ein gorau yn ol yr hamdden a gorphwysdra oddiwrth amcanion a swyddau rheidiol ereill. Nid yw y cynulliad yma, er ei fod yn helaeth, yn cynnwys fawr dros hanner gwaith Dafydd ab Gwilym; ag etto rhyfedd fod cynnifer wedi ymachub rhag disgyn i drigfanau anghof.",
    "Argenfydd gwyr cyfarwydd mewn barddoniaeth laweroedd o anafau cerdd yn y gwaith, yn enwedig os barnant yn ol rheolau y pedwar-mesur-ar-hugain, mewn grym yn y ddwy ganfed ddiweddaf; ond ystyriant hwy nad chwarau teg fyddai mesur y gerdd wrth y llath nad oedd gyfreithiol yn amser y Bardd. Y mae yn ddiddadl fod y beiau, neu’r anafau hyn, yn fynych, sef tormesur, twyllodl, gormododl, twyllgynghanedd, ac ereill o is radd; ac yn ddiamau i … o naddynt ymlithro i’r gwaith wrth ei aml ddadysgrifenu; megis y dywaid y diweddar Lewys Morrus yswain, fod cywyddau Dafydd mor felus a chymmeradwy gan y gyffredin fal y medrai laweroedd eu traethu ar dafod leferydd; ac fe allai adysgrifenu rhai o ben yn fynych, ac wrth hynny colli rhai breichiau, anafu ereill, a chamosod y lleill. Dyna’r achos fod cymmaint o amrywiaeth yn y llyfrau; rhai beiau cynhenid hefyd, nid o ran anwybodaeth y Bardd, canys yr oedd yn —",
    "“Lluniwr pob deall uniawn\nA llyfr cyfraith yr iaith iawn —”",
    "Ond gwammalrwydd a diofalwch yn y cerddi masw caruaidd, weithiau yn dibrisio cynghanedd, yn enwedig y braich cyntaf, megis “Clo a roed ar ddrws y ty”. Yr oedd awen Dafydd mor ffrochwyllt a gwibiog yn hedeg yn aml uwch ben rheolau.",
    "Chwi welwch ddarfod ini wahanu y casgliad yn ol y defnyddiau a’r testunau, sef yn canlyn eu gilydd, canuau i Ifor Hael, Dyddgu, Morfudd, &c., ond yr ychwanegiad, a dderbyniwyd yn rhy ddiweddar i’w osod yn ei le. Er mwyn yr anhysbys mewn hanesion, defodau, ac arferion y cynamseroedd, y mae yn niwedd y llyfr hanes byr o naddynt, ac eglurhad geiriau anghyfiaith. Creffir ar ychydig amrywiaeth yr ysgrifyddiaeth yn y llyfr hwn: y mae’r golygwyr yn bwrw eu bod yn gyttun a chynneddfau’r iaith, ac mai afreidiol iddynt osod argau i gadw ac i amddiffyn y cyfryw.",
    "Bellach y mae y cyhoeddwyr yn tynnu tua’r diwedd, ac yn dymuno i’r barddoniaeth hyrwydd lwyddiant a chroeso gan eu cydwladwyr tra parhäont ym meddiant yr iaith a dderbyniasant o enau eu hynafiaid drwy dreiglau a damweiniau rhan fawr o oed y Byd.",
    "Llundain, Gorph. 1, 1789.",
    "Owen Jones.",
]
VOTER = []


def nwords(ps):
    return sum(len(p.split()) for p in ps)


def main(pa, pb):
    poems, front, dropped_a, kept_b, warn, mender = build(pa, pb)
    voter_ok = VOTER[0].valid
    for w in warn:
        print("WARN", w)
    print("poems", sum(not p["app"] for p in poems), "appendix", sum(p["app"] for p in poems))
    if os.environ.get("TITLES"):
        for p in poems:
            tw = [core(w) for w in p["title"].split() if core(w)]
            if os.environ["TITLES"] == "all" or str(p["n"]) in os.environ["TITLES"].split(","):
                print(("Y" if p["app"] else "") + str(p["n"]), "|", p["title"], "|A", p["ta"], "|B", p["tb"])
    if os.environ.get("DEBUG"):
        for p in poems:
            print(("Y" if p["app"] else "") + str(p["n"]), p["title"], len(p["lines"]))
        print("A only lines", len(dropped_a))
        for x in dropped_a:
            print("  A", x)
        print("B only lines kept", len(kept_b))
        for x in kept_b[:400]:
            print("  B", x)
    blocks = []
    for p in poems:
        t = TITLES.get(("Y" if p["app"] else "") + str(p["n"]), p["title"]).replace("'", "’")
        head = ("## Ychwanegiad " if p["app"] else "## ") + f"{to_roman(p['n'])}. {t}"
        ls = [finish(CF.mend_text(x, mender)) for x in p["lines"] if x.strip()]
        dd = []
        for x in ls:                         # the same line from both scans, side by side
            if dd and sim(key(dd[-1]), key(x)) >= 0.8:
                if len(key(x)) > len(key(dd[-1])):
                    dd[-1] = x
                continue
            dd.append(x)
        ls = dd
        if ls:
            w = ls[0].split(" ", 1)
            if w[0].isupper() and len(w[0]) > 1:
                ls[0] = w[0][0] + w[0][1:].lower() + (" " + w[1] if len(w) > 1 else "")
        sec = SECTIONS.get(p["n"]) if not p["app"] else None
        blocks.append((p, ([sec] if sec else []) + [head, "\n".join(ls)]))
    front = [finish(x) if not x.startswith("## ") else x for x in front]
    # parts of about 7,000-12,000 words
    groups, cur = [], []
    for p, b in blocks:
        if cur and (nwords([y for _, q in cur for y in q]) + nwords(b) > 11000 or (p["app"] and not cur[-1][0]["app"] and nwords([y for _, q in cur for y in q]) > 7000)):
            groups.append(cur); cur = []
        cur.append((p, b))
    groups.append(cur)
    if len(groups) > 1 and nwords([y for _, q in groups[-1] for y in q]) < 4000:
        groups[-2] += groups.pop()
    chapters = []
    for g in groups:
        main_ns = [p["n"] for p, _ in g if not p["app"]]
        app_ns = [p["n"] for p, _ in g if p["app"]]
        pars = [y for _, b in g for y in b]
        if main_ns:
            a, b = main_ns[0], main_ns[-1]
            cid = f"cerddi-{a}-{b}" + ("-ychwanegiad" if app_ns else "")
            en = f"Poems {to_roman(a)}–{to_roman(b)}" + (" and the Ychwanegiad" if app_ns else "")
            cy = f"Cerddi {to_roman(a)}–{to_roman(b)}" + (" a’r Ychwanegiad" if app_ns else "")
            sen = f"Poems {to_roman(a)} to {to_roman(b)} of the 1789 collection" + (", and the further poems of its Ychwanegiad" if app_ns else "") + ", in its own words and spelling."
            scy = f"Cerddi {to_roman(a)} hyd {to_roman(b)} o gasgliad 1789" + (", a cherddi’r Ychwanegiad" if app_ns else "") + ", yn ei eiriau a’i orgraff ei hun."
        else:
            cid, en, cy = "ychwanegiad", "The Ychwanegiad (further poems)", "Yr Ychwanegiad"
            sen, scy = "The further poems printed at the end of the 1789 collection, in its own words and spelling.", "Y cerddi ychwanegol ar ddiwedd casgliad 1789, yn ei eiriau a’i orgraff ei hun."
        chapters.append({"id": cid, "en": en, "cy": cy, "welsh": pars, "sumEn": sen, "sumCy": scy})
    chapters[0]["welsh"] = front + chapters[0]["welsh"]
    chapters[0]["sumEn"] = "The editors’ address to the bards and lovers of Welsh poetry, then " + chapters[0]["sumEn"][0].lower() + chapters[0]["sumEn"][1:]
    chapters[0]["sumCy"] = "Anerchiad y golygyddion at y beirdd a charwyr barddoniaeth Gymraeg, yna " + chapters[0]["sumCy"][0].lower() + chapters[0]["sumCy"][1:]
    for c in chapters:
        print(c["id"], nwords(c["welsh"]))
    print("total", sum(nwords(c["welsh"]) for c in chapters))
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
