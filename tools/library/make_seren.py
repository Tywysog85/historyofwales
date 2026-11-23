"""Seren Foreu neu Ganwyll y Cymry (Rhys Prichard, 1867 edition) for the library: src/library_texts/seren-foreu.json
(welshOnly=True in src/library.py).

Usage: python3 tools/library/make_seren.py <serenforeuneugan00pric_chocr.html.gz>

The verse of Rhys Prichard (1579-1644), the Old Vicar of Llandovery, in the edition of Rice Rees with William Rees's
life of the Vicar (Wrexham: Hughes and Son, 1867, the third printing). The scan's hOCR (`chocr_lines.py`) gives the
place and size of every line: page heads go, footnotes (smaller type below the last line of the text) go, and so do
the note letters printed high in the verse. Every poem keeps the book's own number and title as a "## " heading
(`HEADS` mends the ones the scan misread, chiefly those set in black letter); the stanza numbers are dropped and
each stanza becomes one block of lines. The prose (the prefaces, the prayer, the life and the sermon) is joined into
paragraphs by the indent. Spelling is mended word by word as in make_cymrufu (`Mender`), keeping the old forms.
The poems are put into parts of about 8,000-11,000 words (`group`). The index of first lines and of subjects is
left out.
"""
import collections, json, math, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import chocr_lines                      # noqa: E402
import make_cymrufu as CF               # noqa: E402
from make_hanescenedl import lexicon    # noqa: E402

OUT = os.path.join(ROOT, "src", "library_texts", "seren-foreu.json")

# sections of the book, by scan page: (first page, last page, kind, heading)
SECTIONS = [(9, 12, "prose", "Rhagymadrodd"), (13, 16, "verse", None), (17, 301, "verse", None), (302, 302, "prose", "Gweddi"),
            (303, 324, "prose", "Hanes Bywyd y Parch. Rhys Prichard, gynt Ficer Llanymddyfri"), (325, 328, "prose", None)]
HEAD_WORDS = r"SEREN|SEREX|CANWYLL|GANWYLL|GAN\\?7YLL|GAN\\VVLL|OANWYLL|C[YrI][MN]?\]?MRY|FOREU|HANES\s+BYWYD|HAXE3|PARCH\.|PAECH|PAUCH|PREGETH\.$|DANGOSEG|RHAGYMADRODD\.$"

# poem headings the scan misread (black letter and the like), read from the book's index: number -> title
HEADS = {
    1: "Annerchiad i’r Brutaniaid", 3: "Adroddiad o dost a thruenus gyflwr dyn trwy bechod",
    4: "Genedigaeth, bywyd, a marwolaeth Crist Iesu ein Hiachawdwr", 5: "Adroddiad o gariad Crist at y byd",
    6: "Cymhelliad i Fethlehem", 9: "Crist yn cael ei bortreiadu trwy y cysgodau Iuddewig",
    10: "Hymn i’w chanu ar wyliau Nadolig, yn lle oferedd", 13: "Cynhyrfiad i foli’r Arglwydd Iesu",
    15: "Annogaeth i ddiolchgarwch am ein prynedigaeth trwy Grist", 16: "Cynghor i bechadur i ddyfod at Iesu Grist",
    17: "Cynghorion i’r sawl a ddymunai gael ffafr Duw, a maddeuant pechodau",
    18: "Cynghor i gredu yng Nghrist, a darluniad o’r dyn a gretto", 21: "Cynghorion duwiol",
    25: "Rhybudd i ddyn feddwl am Dduw y boreu pan ddihuno gyntaf o’i gwsg", 26: "Cynghor wrth weddio",
    27: "Diolch foreuol pan ddihuner", 29: "Myfyrdod foreuol, yn cyffroi dyn i fod yn ddiolchgar i Grist am ei gadwraeth",
    34: "Gweddi wrth ymwisgo, yn erfyn arfogaeth Duw i’th gadw rhag gelyniaeth a phechod", 35: "Arall wrth wisgo",
    36: "Rhybudd wrth ymolchi", 39: "Rhybudd i ymgadw rhag rhuthrau’r byd, y cnawd, a’r cythraul",
    40: "Yr arfogaeth ysprydol a ddylai pob gwir Gristion ei gwisgo a’i harferu",
    41: "Rhybudd i ddyn ymgadw ym mhob lle rhag rhwydau Satan", 44: "Cynghor rhag gwylltineb",
    45: "Cynghor i ddyfal weddio ar bob achos", 47: "Cynghor i’r llafurwr", 49: "Cynghor i’r trafaelwr",
    51: "Cynghor i’r milwr", 53: "Cynghor i’r porthmon",
    59: "Rhybudd i ddyn i ymgadw rhag lletya meddyliau drwg yn ei galon, ac i roesawu meddyliau daionus",
    61: "Gweddi am lywodraethu ein geiriau a’n genau wrth fodd Duw", 62: "Cynghor i ddyn fod bob amser o ymddygiad Crist’nogaidd",
    67: "Gras yn ol bwyd", 69: "Gras yn ol bwyd", 79: "Dyledswydd plant i’w rhieni",
    82: "Gweddi i’r hwn sydd yn myned i addoli Duw yn gyhoeddus", 83: "Parottoad i’r Cymmun", 89: "Gweddi cyn derbyn y Cymmun",
    None: "Epigrams, neu Wersau ar gynheddfau rhai dynion a phethau, ag a grybwyllir am danynt yn yr Ysgrythyr Lân, ac yn yr Apocrypha",
    90: "Am Gaersalem newydd", 91: "Pethau i’w hystyried ac i’w harferu pan ddel y nos",
    92: "Hymn i’w chanu i Dduw cyn myned i gysgu", 94: "Gweddi wrth fyned i’r gwely",
    95: "Myfyrdod pan ddihuner o gysgu ganol nos", 96: "Psalm XXIII",
    97: "Y modd y dylai dyn grasol ddeffro ei gorph a’i enaid ganol nos i glodfori Duw",
    100: "Diolch am ymwared o ddwylo gelynion", 101: "Arall, am ymwared", 103: "Psalm gwynfannus",
    104: "Psalm o ddiolchgarwch am ymwared o gystudd",
    107: "Ar y flwyddyn MDCXXIX, pan oedd y llafur neu’r ŷd yn afiachus o herwydd llawer o wlaw",
    108: "Ynghylch y cynhauaf gwlyb", 109: "Byrr yw oes dyn",
    110: "Rhybudd i Gymru i edifarhau, ynghylch yr amser yr oedd y chwarren fawr yn Llundain",
    112: "Gweddi Eglwyswr, wrth ymweled â’r cleifion yn amser y chwarren",
    115: "Rhybudd i’r claf i alw am weinidog i’w gynghori ef, ac i weddio drosto",
    116: "Gwedi cael cynghor physygwr yr enaid, cais gyfarwyddyd physygwr y corph",
    117: "Gweddi’r claf cyn cymmeryd physygwriaeth", 118: "Rhybudd i’r claf i ochelyd ceisio cymhorth swynwyr a dewiniaid",
    120: "Rhybudd i’r claf i wneuthur ei ewyllys mewn pryd, a dosparthu ei bethau mewn ofn Duw",
    121: "Llythyr yr Anrhydeddus Syr Lewis Mansel, o Fargam, yn sir Forganwg (fel yr ydys yn tybied) at Ficer Prichard",
    122: "Llythyr, addysg, cynghor, a diddanwch at yr Anrhydeddus Syr Lewis Mansel, o Fargam, yn ei glefyd; yr hyn all fod yn fuddiol i bob dyn duwiol yn ei glefyd a’i adfyd",
    123: "Rhesymau yn cyffroi’r claf i fod yn ddioddefgar",
    124: "Ymddiddanion cysurus rhwng y claf duwiol a’i enaid yn erbyn ofn angau",
    125: "Ymddiddan arall rhwng y claf duwiol a’i enaid am ofni marwolaeth",
    126: "Yn erbyn ofn angau; a’r daioni sydd yn dyfod oddiwrth dduwiol farwolaeth",
    128: "Gweddi yn cyfarwyddo’r claf am y pethau rheitaf i’w ceisio ac i fyfyrio arnynt mewn clefyd",
    131: "Gweddiau byrion i’r claf i’w harferu fel y bo achos", 132: "Gweddi i’r claf yn erbyn rhuthrau Satan",
    133: "Gweddi ferr i’r claf duwiol i’w harfer ar yr awr ddiweddaf", 136: "Cwyn a chynghor Difes i’w bum’ brodyr",
    137: "Atteb i gwestiwn ynghylch gweddio dros y marw, lle y dangosir anghyfreithlonded gweddio dros y cyfryw",
    142: "Achwyn Mr. Prichard ynghylch tref Llanymddyfri; a’i rybudd a’i gynghor ef iddi", 143: "Achwyn Eglwyswr",
    146: "Crist yw pren y bywyd", 149: "Hymn ar ddydd Nadolig", 150: "Cynghor i geisio yr Arglwydd Iesu Grist",
    151: "Psalm XXXVIII", 152: "Am y Sabboth", 153: "Gweddi am yr Eglwys, yn llawn o ddymuniadau grasol", 154: "Am dyngu",
    155: "Dyledswydd Gweinidogion", 157: "Am y purdan", 158: "Am barhau mewn ystad o ras",
    159: "Fe ddylai gwraig fagu ei phlentyn â’i llaeth ei hunan",
    161: "Rhybudd i ochelyd gorthrymu neb, ac i roddi yn ol yr hyn a dreisiwyd",
    162: "Gwahoddiad i bechaduriaid ddyfod i dderbyn pethau da a gynnygir yn yr Efengyl", 163: "Psalm C",
    164: "Croesawiad Charles, Tywysog Cymru, adref o’r Yspaen", 165: "Dyledswydd Barnwr",
    166: "Am Ddammeg y Mab Afradlon", 168: "Can ynghylch y gwrthryfel yn y flwyddyn 1641", 173: "Am Ragluniaeth Duw",
    174: "Duw sy’n trefnu pob peth", 176: "Goruchafiaeth Crist ar Satan", 178: "Rhan o’r chweched bennod o’r Datguddiad",
    180: "Serch at Grist", 187: "Am ffydd", 189: "Malachi i. 6", 194: "Dyledswydd rhieni",
    196: "Cynghor cyn bwytta ac yfed", 199: "Diwedd cyfoeth anghyfiawn", 208: "Ansicrwydd bywyd",
}
# headings inside the poems and the prose, as the scan gave them: "" leaves the line out, "+" joins it to the line before
HEADFIX = {
    "Nell": "", "Hânes bywyd": "", "Gynt Ficer Llanymddyfri": "", "Rhagymadeodd": "## Rhagymadrodd i’r trydydd argraphiad",
    "I n trydydd aegratniad": "", "Y cyhoeddwe": "Y Cyhoeddwr.", "William eees": "William Rees.",
    "Gan Mr. s. Hughes": "## Gan Mr. S. Hughes", "At y darllenydd, fel y mae yn debygol": "## At y Darllenydd, fel y mae yn debygol",
    "Duw": "+", "Cymmeryd physygwriaeth": "", "Ac i weddio drosto": "", "Y crrwaeilen fawr yn Llundain": "",
    "Droi ar gan gatechism eglwys Loegr": "+", "Oeth anghyfiawn": "", "I’r trafaelwr": "",
    "Dau ryw 0 wasanaeth": "Dau ryw o wasanaeth", "I. gwa8anabth cuefyddawl": "I. Gwasanaeth crefyddawl",
    "N. gwasanaeth mllesa’wl": "II. Gwasanaeth moesawl", "Yr ail ean": "Yr ail ran", "Y bedwaredd raíi": "Y bedwaredd ran",
    "Yr ail ran.a": "Yr ail ran", "Y drydedd ran>": "Y drydedd ran", "Moe, ey’bydus yw meddwl yr annuwiol": "",
    "Cynghor cyn myned i garu": "", "I. ffydd": "I. Ffydd", "N, edifeirwch": "II. Edifeirwch", "Ni. caniad": "III. Cariad",
    "Iv. diolchg-aylwcn": "IV. Diolchgarwch", "Yr ail ray": "Yr ail ran", "Am deîgolioii y ddis’as": "",
    "Yn dangos pa rai a gant ftked iddi": "Yn dangos pa rai a gant fyned iddi", "Catechism eglwys loegr.a": "Catechism Eglwys Loegr",
    "Addysa": "Addysg", "Yr ail eaií”.’*": "Yr ail ran", "Ye, ail ran": "Yr ail ran", "Holiad.—l": "Holiad.—1",
    "Dap. —3": "Claf.—3", "Am ddoxiaij ceist a’i gymhorth": "Am ddoniau Crist a’i gymhorth", "Am drug.miedd": "Am drugaredd",
    "Am wir gredeu’iaeth": "Am wir grediniaeth", "Samuell Prichard": "Samuell Prichard.", "Rice Prichard": "Rice Prichard.", "Maiimadure llûyde": "Marmaduke Lloyde.",
    # the Epigrams
    "Goiiorrah": "Gomorrah", "Gwlad sodoir": "Gwlad Sodom", "Selyf neu salomox": "Selyf neu Salomon", "Abllaham": "Abraham",
    "Isyiac": "Isaac", "Sofl-ieir": "Soflieir", "Bafydb": "Dafydd", "Absai.on": "Absalom", "Amnon a thamar": "Amnon a Thamar",
    "Lie/ekian": "Hezeciah", "Belsazzae": "Belsazzar", "Ffullfafen": "Ffurfafen", "Tyffern": "Uffern", "Gwyxt": "Gwynt",
    "Ympryl)": "Ympryd", "Leuengctid": "Ieuengctid", "Cwestiwtíi’": "Cwestiwn", "Daellen": "Darllen", "Llât7enydd": "Llawenydd",
    "Fndeb": "Undeb", "Adfyjd": "Adfyd", "Uflldd-dod": "Ufudd-dod", "G7ag-0baith": "Gwan-obaith", "Angiirediniaetll": "Anghrediniaeth",
    "Cytneeuliaid": "Cythreuliaid", "Ofx": "Ofn", "Doniaij": "Doniau", "Pla.nt": "Plant", "Ffrwytn": "Ffrwyth",
    "Gwyliâdwriaeth": "Gwyliadwriaeth", "Gwr": "Gŵr", "rjiyfyg": "Rhyfyg", "Ciioes": "Croes", "Yiiroad": "Ymroad",
    "Doltjr": "Dolur",
}
# whole paragraphs the scan misread: text -> the book's words ("+" joins to the paragraph before)
TEXTFIX = {
    "V/RTH FYNED FR EGLWYS, A’R MODD Y MAE YMDDWYN YNO.": "Wrth fyned i’r Eglwys, a’r modd y mae ymddwyn yno.",
    "Rhnf. vi. 23.—“Canys Ctflog pechod yw marwolaeth.": "Rhuf. vi. 23.—“Canys cyflog pechod yw marwolaeth.”",
    "Ludlowe castell, the 21 of Marche, 1G28:": "Ludlowe castell, the 21 of Marche, 1628:",
    "fonoddigion\nGlanbrâu,": "+boneddigion Glanbrân,",
}
# scan leavings with no words of the book in them
JUNK = {"km ^otm,", "GANWYLL Y CYMRY", "êgnylyr i’r", "l", "Ty", "arríj. §.)^p friríjaŵ, ^.g."}
# remarks hostile to people of Welsh history, left out and marked … (regex, replacement; None drops the paragraph)
CUTS = [
    (r"gan Bhys Tomas, Argraphydd, i r diben o greu rhyw deimlad, trwy roddi ffaith newydd a \S+ yn ei Hanes", "…"),
    (r"Yn ol y crybwylliad.*$", "…"),                                  # the goat tale told of the Vicar, which the Life itself disproves
    (r"er ei fod yn ddyn lled ofergoelus, etto ", "… "),
    (r"; ac y mae lle i ofni i Mr\. S.*?lygredigaeth, er y", "; … y"),
    (r"^“Wrth y rhannau eraill o’r Gân hon, gellir casglu", None),
    (r"; t\w+ y dywed eraill, mai o herwydd rhyw \S+ anniwair y cyflawnwyd y gyflafan", "; …"),
    (r"berthynas gwangcus ac anheilwng y Ficer", "berthynas … y Ficer"),
    (r"disgynydd anrasol ac \S+ Ficer Prichard, trwy ei wangcusrwydd,", "disgynydd Ficer Prichard, …"),
]
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman(s):
    s = s.upper().replace("1", "I").replace("L1", "LI").replace("N", "II")
    if not re.fullmatch(r"[IVXLC]+", s):
        return None
    n = 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]
        n += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return n


def to_roman(n):
    out = ""
    for v, r in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out, n = out + r, n - v
    return out


HEAD_RE = re.compile(r"^\W{0,2}([IVXLCYJlijnN1TÎy\\']{1,9})\s?[.,]?\s*[-—–~]+\s*(\S.*)$")


def edit(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (ca != cb))
    return d[-1]


def norm(tok):
    return tok.upper().replace("\\'", "V").replace("Î", "I").replace("T", "I").replace("Y", "V").replace("J", "I").replace("1", "I").replace("N", "II")


def number(tok, expect):
    """The poem number a misread numeral stands for: the nearest of the next few numbers."""
    t = norm(tok)
    for v in range(expect, expect + 9):
        if to_roman(v) == t:
            return v
    return min(range(expect, expect + 4), key=lambda k: (edit(t, to_roman(k)), k))


def section_of(p):
    for a, b, kind, head in SECTIONS:
        if a <= p <= b:
            return a, kind, head
    return None


def page_lines(L):
    """The text lines of each page, without page heads and footnotes: {page: [line]}."""
    pages = collections.defaultdict(list)
    for l in L:
        if l[8].strip():
            pages[l[0]].append(l)
    out = {}
    for p, ls in pages.items():
        if not section_of(p):
            continue
        # page heads: the running title and the page number, in the first lines
        keep = []
        for i, l in enumerate(ls):
            t = l[8].strip()
            if i < 4 and l[3] < 420 and not HEAD_RE.match(t) and (re.search(HEAD_WORDS, t) or (is_caps(t) and l[3] < 300) or re.fullmatch(r"\W*\w{0,3}\W*", t) or re.fullmatch(r"[\divxlcm.:\s'\"]+", t, re.I)):
                continue
            keep.append(l)
        ls = keep
        if not ls:
            continue
        # footnotes: smaller type below the last line of the text type
        size = collections.Counter()
        for l in ls:
            size[l[6]] += len(l[8])
        body = size.most_common(1)[0][0]
        bottom = max((l[5] for l in ls if l[6] >= body), default=0)
        ls = [l for l in ls if not (l[6] < body and l[3] > bottom - 10)]
        out[p] = (ls, body)
    return out


def is_caps(t):
    let = [c for c in t if c.isalpha()]
    return len(let) >= 3 and sum(c.isupper() for c in let) / len(let) > 0.7


def items_of(pages):
    """-> list of ('poem', n, raw title) / ('head', text) / ('stanza', [lines]) / ('para', [lines])."""
    items = []
    stanza = []
    para = []
    expect = 1

    def flush():
        nonlocal stanza, para
        if stanza:
            items.append(("stanza", stanza))
        if para:
            items.append(("para", para))
        stanza, para = [], []

    started = set()
    poem_no = 0
    for p in sorted(pages):
        ls, body = pages[p]
        a, kind, head = section_of(p)
        if a not in started:
            started.add(a)
            flush()
            if head:
                items.append(("section", head))
        # column margins (two columns in the verse and the life, one in the prefaces)
        xs = sorted(l[2] for l in ls if l[6] >= body)
        gaps = [(xs[i + 1] - xs[i], i) for i in range(4, len(xs) - 5)]
        g, i = max(gaps) if gaps else (0, 0)
        mid = (xs[i] + xs[i + 1]) // 2 if g > 500 else 10 ** 6   # the gap between the two columns, if any
        lefts = {}
        for side in (0, 1):
            xs = [l[2] for l in ls if (l[2] >= mid) == bool(side) and l[6] >= body]
            lefts[side] = statistics.median(sorted(xs)[:max(1, len(xs) // 3)]) if xs else 0
        prev = None
        for l in ls:
            t = re.sub(r"\s+", " ", l[8]).strip()
            m = HEAD_RE.match(t)
            if m and kind == "verse" and p >= 17 and (is_caps(m.group(2)[:30] + "XX") or l[6] >= body + 4):
                flush()
                if poem_no and norm(m.group(1)) == to_roman(poem_no):
                    items.append(("head", m.group(2)))      # the same number again: a further part of the poem
                    prev = "title"
                    continue
                poem_no = number(m.group(1), poem_no + 1)
                items.append(("poem", poem_no, m.group(2)))
                expect = 1
                prev = "title"
                continue
            if kind == "verse" and p > 17 and l[6] >= body + 5 and len(t) > 4 and not re.match(r"^\W*\d", t):
                flush()                                       # a title in large type with no number
                items.append(("poem", None, t))
                prev = "title"
                continue
            if prev == "title" and is_caps(t) and not re.match(r"^\d", t) and not re.search(r"\.\W*$", items[-1][-1]):
                items[-1] = items[-1][:-1] + (items[-1][-1] + " " + t,)
                continue
            if kind == "verse":
                if is_caps(t) and l[6] <= body and len(t) < 60 and not re.match(r"^\d", t):
                    # a heading inside a poem or before the poems (YR AIL RAN; AT Y DARLLENYDD)
                    flush()
                    items.append(("head", t))
                    if re.search(r"\b(AIL|DRYDEDD|BEDWAREDD|BUMMED|GYNTAF|R[AE][NI])\b", t, re.I):
                        expect = 1
                    prev = "head"
                    continue
                prev = "line"
                m = re.match(r"^\W{0,2}(\d{1,3})\.?[\s\W]*$", t)
                if m:
                    flush()
                    expect = int(m.group(1)) + 1
                    continue
                m = re.match(r"^([•.,'\"îíì]?)(\d{1,3}|[îlI]\d|So|\.fl)\.?\s+(\S.*)$", t)
                if m:
                    num = re.sub(r"\D", "", m.group(2))
                    if num and int(num) == expect or (num and abs(int(num) - expect) <= 1 and int(num) > 1):
                        flush()
                        expect = int(num) + 1
                        t = m.group(3)
                    elif m.group(2) in ("0", "1", "l"):
                        t = {"0": "O", "1": "I", "l": "I"}[m.group(2)] + " " + m.group(3)
                if t.startswith("[") and stanza:
                    stanza[-1] = stanza[-1] + " " + t[1:]
                    continue
                stanza.append(t)
            else:
                side = 1 if l[2] >= mid else 0
                i = ls.index(l)
                same = [x[2] for x in (ls[i - 1] if i else None, ls[i + 1] if i + 1 < len(ls) else None)
                        if x is not None and (x[2] >= mid) == bool(side)]
                if is_caps(t) and len(t) < 70 and l[2] - lefts[side] > 80:
                    flush()
                    items.append(("head", t))
                    continue
                if l[2] - lefts[side] > 100 and l[6] >= body - 1:
                    # verse quoted in the prose: its lines kept
                    if para:
                        items.append(("para", para))
                        para = []
                    stanza.append(t)
                    continue
                if stanza:
                    items.append(("stanza", stanza))
                    stanza = []
                if same and l[2] - min(same) > 30 and para:
                    flush()
                para.append(t)
    flush()
    return items


def title_case(t, caps):
    """A heading in capitals -> the book's own words in ordinary case."""
    t = re.sub(r"[\^*'’\"]+\s*$", "", t.strip()).strip(" .,;:-—")
    out = []
    for i, w in enumerate(t.split()):
        lw = w.lower()
        core = re.sub(r"\W", "", lw)
        if i == 0 or core in caps:
            lw = lw[:1].upper() + lw[1:]
        out.append(lw)
    s = " ".join(out)
    return re.sub(r"\bi'r\b", "i’r", s).replace("'", "’")


def join_para(ls):
    s = ""
    for l in ls:
        if s.endswith("-") and re.match(r"[a-zŵŷâêîôû]", l):
            s = s[:-1] + l
        else:
            s = (s + " " + l) if s else l
    return s


def build(path):
    L = chocr_lines.lines(path)
    pages = page_lines(L)
    items = items_of(pages)
    ext = lexicon()
    words = []
    for it in items:
        if it[0] in ("stanza", "para"):
            for x in it[1]:
                words += [CF.sure(w) for w in re.findall(r"[^\W\d_]+", x)]
    mender = CF.Mender(words, ext)
    # words the book prints with a capital more often than not (for the headings)
    up, low = collections.Counter(), collections.Counter()
    for w in words:
        (up if w[:1].isupper() else low)[w.lower()] += 1
    caps = {w for w in up if up[w] > 2 * low[w] and up[w] >= 3}

    def mend(x):
        return CF.tidy(CF.mend_text(x, mender)).replace("“ ", "“").replace(" ”", "”")

    out = []          # (kind, value)
    for it in items:
        if it[0] == "poem":
            n, raw = it[1], it[2]
            title = HEADS.get(n) or mend(clean_title(title_case(raw, caps)))
            out.append(("poem", n, title))
        elif it[0] == "section":
            out.append(("section", it[1]))
        elif it[0] == "head":
            out.append(("head", mend(title_case(it[1], caps))))
        elif it[0] == "stanza":
            ls = [x for x in it[1] if x.strip()]
            if statistics.mean(len(x) for x in ls) >= 37 and not ls[0].startswith(("“", '"', "'")):
                out.append(("text", mend(join_para(ls))))     # prose the layout made look like verse
            else:
                out.append(("text", "\n".join(mend(x) for x in ls)))
        else:
            out.append(("text", mend(join_para(it[1]))))
    return out, mender


def clean_title(t):
    t = re.sub(r"(\.a|[>*/^]+)$", "", t.strip()).strip()
    t = re.sub(r"\b0\b", "o", t)
    return re.sub(r"\bl’", "i’", t)


def cut(s, used):
    for i, (c, r) in enumerate(CUTS):
        if re.search(c, s):
            used.add(i)
            if r is None:
                return None
            s = re.sub(c, r, s)
    return re.sub(r"…\.", "…", re.sub(r"…\s*…", "…", s))


def nwords(pars):
    return sum(len(re.findall(r"[^\W\d_]+", x)) for x in pars if not x.startswith("## "))


def paragraphs(out):
    """-> (front matter, [(poem number, [paragraphs])], back matter)."""
    front, poems, back = [], [], []
    where = front
    used = set()
    for x in out:
        kind = x[0]
        if kind == "poem":
            n, title = x[1], x[2]
            poems.append((n, ["## " + (to_roman(n) + ". " if n else "") + title]))
            where = poems[-1][1]
            continue
        if kind == "section":
            if x[1] == "Gweddi":
                where = back
            where.append("## " + x[1])
            continue
        t = x[1]
        if kind == "head":
            if any(y.lower() == "## " + t.lower() for y in where[-2:]):
                continue                                  # the running title over the section's first page
            fix = HEADFIX.get(t, t)
            if fix == "":
                continue
            if fix == "+":
                where[-1] = where[-1] + " " + t
                continue
            where.append(fix)
            continue
        t = TEXTFIX.get(t, t)
        if t.startswith("+"):
            where[-1] = join_para([where[-1], t[1:]])
            continue
        if t in JUNK or len(re.findall(r"[^\W\d_]", t)) < 3:
            continue
        if t.startswith("Arglwydd uchel, na ryfedda"):
            where.append("## At ryw Arglwydd")
        if t.startswith("Rhuf. vi. 23"):
            where.append("## Pregeth")
        t = cut(t, used)
        if t is None:
            continue
        t = re.sub(r"(^|[\s“(])0 (?=[A-Z])", r"\1O ", t)
        t = re.sub(r"(?<=[a-zâêîôûŵŷ’,] )0(?= [a-zâêîôûŵŷ])", "o", t)
        if where and "\n" not in t and "\n" not in where[-1] and not where[-1].startswith("## ") \
                and re.match(r"[a-zâêîôûŵŷ’]", t) and not re.search(r"[.:;!?”—]\W*$", where[-1]):
            where[-1] = join_para([where[-1], t])         # a paragraph broken at a page or column foot
            continue
        where.append(t)
    assert used == set(range(len(CUTS))), [CUTS[i][0] for i in set(range(len(CUTS))) - used]
    return front, poems, back


def pieces(pars, k):
    """Split paragraphs into k runs of about the same number of words."""
    total = nwords(pars)
    out, cur, acc = [], [], 0
    for x in pars:
        cur.append(x)
        acc += nwords([x])
        if len(out) < k - 1 and acc >= total * (len(out) + 1) / k and not x.startswith("## "):
            out.append(cur)
            cur = []
    out.append(cur)
    return out


def main(path):
    out, mender = build(path)
    nums = [x[1] for x in out if x[0] == "poem" and x[1]]
    if os.environ.get("HEADS"):
        for x in out:
            if x[0] in ("poem", "head", "section"):
                print(x)
    print("poems", len(nums), "first", nums[:5], "last", nums[-5:])
    bad = [(a, b) for a, b in zip(nums, nums[1:]) if b != a + 1]
    print("number breaks", bad)
    front, poems, back = paragraphs(out)
    # poems into parts of about 8,000-11,000 words
    groups, cur = [], [(0, front)]
    for n, pars in poems:
        if cur and nwords([y for _, p in cur for y in p]) + nwords(pars) > 11000 and nwords([y for _, p in cur for y in p]) >= 7000:
            groups.append(cur)
            cur = []
        cur.append((n, pars))
    groups.append(cur)
    chapters = []
    for k, g in enumerate(groups):
        ns = [n for n, _ in g if n]
        a, b = to_roman(ns[0]), to_roman(ns[-1])
        pars = [y for _, p in g for y in p]
        ep = any(n is None for n, _ in g)
        chapters.append({"id": f"caniadau-{ns[0]}-{ns[-1]}", "en": f"Poems {a}–{b}" + (" and the Epigrams" if ep else ""),
                         "cy": f"Caniadau {a}–{b}" + (" a’r Epigramau" if ep else ""), "welsh": pars,
                         "sumEn": f"Poems {a} to {b} of the Vicar’s verse, in the words and spelling of the 1867 edition.",
                         "sumCy": f"Caniadau {a} hyd {b} o waith y Ficer, yng ngeiriau ac orgraff argraffiad 1867."})
    chapters[0]["sumEn"] = "The prefaces, Stephen Hughes’s verses and the Vicar’s own word to the reader, then " + chapters[0]["sumEn"][0].lower() + chapters[0]["sumEn"][1:]
    chapters[0]["sumCy"] = "Y rhagymadroddion, penillion Stephen Hughes a gair y Ficer ei hun at y darllenydd, yna " + chapters[0]["sumCy"][0].lower() + chapters[0]["sumCy"][1:]
    k = math.ceil(nwords(back) / 12000)
    for j, pars in enumerate(pieces(back, k), 1):
        if j > 1 and not pars[0].startswith("## "):
            pars = ["## Hanes Bywyd y Ficer (parhad)"] + pars
        chapters.append({"id": f"hanes-bywyd-{j}" if k > 1 else "hanes-bywyd", "en": f"The Life of the Vicar ({j} of {k})" if k > 1 else "The Life of the Vicar",
                         "cy": f"Hanes Bywyd y Ficer ({j} o {k})" if k > 1 else "Hanes Bywyd y Ficer", "welsh": pars,
                         "sumEn": "William Rees’s life of the Vicar from the 1867 edition" + (", with the prayer before it" if j == 1 else ", with the Vicar’s will and his sermon on Romans vi. 23" if j == k else "") + ".",
                         "sumCy": "Hanes bywyd y Ficer gan William Rees, o argraffiad 1867" + (", gyda’r weddi o’i flaen" if j == 1 else ", gydag ewyllys y Ficer a’i bregeth ar Rhuf. vi. 23" if j == k else "") + ".",
                         "also": ["person-rhys-prichard.html", "town-llandovery.html"]})
    # stray marks the scan reads at verse line ends (e.g. 'gweddîech,”'): drop them when the line opens no quote
    def _tidy(line):
        if "“" in line or "‘" in line:
            return line
        line = re.sub(r"([,.;:!?\-])\s*[”\"'’]+$", r"\1", line)
        return re.sub(r"(\w)[”\"]+$", r"\1", line)
    for c in chapters:
        if c["id"].startswith("caniadau"):
            c["welsh"] = ["\n".join(_tidy(x) for x in para.split("\n")) if not para.startswith("## ") else para for para in c["welsh"]]
    for c in chapters:
        print(c["id"], nwords(c["welsh"]))
    print("total", sum(nwords(c["welsh"]) for c in chapters))
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
