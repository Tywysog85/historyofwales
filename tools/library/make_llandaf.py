"""Make src/library_texts/liber-landavensis.json: the Book of Llandaf, the Latin (with its Old Welsh grants and bounds)
beside W. J. Rees's English, from his edition for the Welsh MSS. Society (Llandovery, 1840).

Usage: python3 tools/library/make_llandaf.py <liberlandavensi00reesgoog_djvu.xml>
(fetched by the research Action, from archive.org).

The book prints the Latin first (pages 1-280) and Rees's English after (281-622). The English is in thirteen chapters,
each opening with "CHAPTER N." on a new page; the Latin keeps the order of the manuscript, so each chapter's Latin is
found by its first words (CHAPTERS below). The djvu.xml gives each line's place and height: the running head is the top
line of the page, and the footnotes are set in smaller type (a line under 63 units high that opens with a note mark, or
that stands apart low on the page), so everything from there to the foot of the page is left out."""
import collections, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# (id, English title, Welsh title, Latin anchor (leaf range, first words), English chapter number)
CHAPTERS = [
    ("1", "Chapter I: Elgar the hermit, Saint Samson, Rome and the persecution", "Pennod I: Elgar y meudwy, Sant Samson, Rhufain a’r erlid", r"^Fu\S*\s+vi\S*,\s+A\S+\s+natione", "I"),
    ("2", "Chapter II: the first church of Llandaf and the life of Dyfrig", "Pennod II: eglwys gyntaf Llandaf a buchedd Dyfrig", r"^De\s+primo\s+statu", "II"),
    ("3", "Chapter III: the life of Teilo and the privilege of Teilo", "Pennod III: buchedd Teilo a braint Teilo", r"^De\s+vita\s+Sancti\s+Teliaui", "III"),
    ("4", "Chapter IV: the life of Euddogwy and the grants of his time", "Pennod IV: buchedd Euddogwy a rhoddion ei oes", r"^Incipit\s+Vita\s+beati\s+Oudocei", "IV"),
    ("5", "Chapter V: the grants in the time of Bishops Ufelwy to Grecielis", "Pennod V: y rhoddion yn amser yr Esgobion Ufelwy hyd Grecielis", r"^\W*UBELUUI\s+EPISCOPUS", "V"),
    ("6", "Chapter VI: the grants in the time of Bishop Berthwyn", "Pennod VI: y rhoddion yn amser yr Esgob Berthwyn", r"^\W*BERTHGUINUS\s+EPISCOPUS", "VI"),
    ("7", "Chapter VII: the grants in the time of Bishops Trychan to Nobis", "Pennod VII: y rhoddion yn amser yr Esgobion Trychan hyd Nobis", r"^\W*TRICAN\s+EPISCOPUS", "VII"),
    ("8", "Chapter VIII: the grants in the time of Bishops Pater to Gwgan", "Pennod VIII: y rhoddion yn amser yr Esgobion Pater hyd Gwgan", r"^\W*PATER\s+EPISCOPUS", "VIII"),
    ("9", "Chapter IX: the grants in the time of Bishops Marchlwys to Joseph", "Pennod IX: y rhoddion yn amser yr Esgobion Marchlwys hyd Joseff", r"^\W*MARCHLUID\s+EPISCOPUS", "IX"),
    ("10", "Chapter X: Bishop Herewald, the charter of Gruffudd ap Llywelyn, and Ergyng", "Pennod X: yr Esgob Herewald, siarter Gruffudd ap Llywelyn, ac Ergyng", r"^\W*H\S{1,3}WALDUS\s+EPISCOPUS", "X"),
    ("11", "Chapter XI: the rebuilding of Llandaf and the letters of Pope Calixtus", "Pennod XI: ailadeiladu Llandaf a llythyrau’r Pab Calixtus", r"^Radulphus,\s+Dei\s+gratia", "XI"),
    ("12", "Chapter XII: Bishop Urban, Earl Robert and Pope Honorius", "Pennod XII: yr Esgob Urban, yr Iarll Robert a’r Pab Honorius", r"fuit\s+h\S*\s+Con-?$", "XII"),
    ("13", "Chapter XIII: Cardinal John of Crema, the Council of London and Urban’s journeys to Rome", "Pennod XIII: y Cardinal Ioan o Crema, Cyngor Llundain a theithiau Urban i Rufain", r"^Frater\s+Johannes\s+Sanct", "XIII"),
    ("appendix", "Appendix: the Llandaf grants in the margins of the Book of Saint Chad", "Atodiad: rhoddion Llandaf ar ymylon Llyfr Sant Chad", r"^Adnotationes\s+antiqu", "APPENDIX"),
]
# the pages of the site each chapter tells of: (about, its button, also)
LINKS = {"1": ("person-samson.html", ("About Saint Samson", "Am Sant Samson"), []),
         "2": ("person-dyfrig.html", ("About Saint Dyfrig", "Am Sant Dyfrig"), ["event-saint-dyfrig.html"]),
         "3": ("person-teilo.html", ("About Saint Teilo", "Am Sant Teilo"), ["text-teilo.html", "event-teilo-of-llandeilo.html"]),
         "4": ("person-euddogwy.html", ("About Saint Euddogwy", "Am Sant Euddogwy"), []),
         "10": ("person-gruffudd-ap-llywelyn.html", ("About Gruffudd ap Llywelyn", "Am Gruffudd ap Llywelyn"), []),
         "appendix": ("book-llandeilo.html", ("About the Llandeilo Gospels", "Am Efengylau Llandeilo"), [])}
LATIN = (59, 344)      # the leaves of the Latin
ENGLISH = (345, 684)   # the leaves of the English, to the end of the appendix (the list of bishops after it is Rees's own)


def djvu_pages(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    out = []
    for pm in re.finditer(r'<OBJECT [^>]*width="(\d+)" height="(\d+)">(.*?)</OBJECT>', t, re.S):
        W, H, body = int(pm.group(1)), int(pm.group(2)), pm.group(3)
        lines = []
        for lm in re.finditer(r"<LINE>(.*?)</LINE>", body, re.S):
            ws = re.findall(r'<WORD coords="(\d+),(\d+),(\d+),(\d+)[^"]*"[^>]*>(.*?)</WORD>', lm.group(1), re.S)
            if not ws:
                continue
            hs = sorted(int(w[1]) - int(w[3]) for w in ws)
            words = [w[4].replace("&amp;", "&").replace("&quot;", '"').replace("&apos;", "'").replace("&gt;", ">").replace("&lt;", "<") for w in ws]
            lines.append(dict(x0=min(int(w[0]) for w in ws), x1=max(int(w[2]) for w in ws), y0=min(int(w[3]) for w in ws), h=statistics.median(hs), text=" ".join(words)))
        if W < 2000:   # a page or two were scanned at a quarter of the size: brought to the scale of the rest
            k = 3330 / W
            for l in lines:
                for f in ("x0", "x1", "y0", "h"):
                    l[f] = l[f] * k
            W, H = round(W * k), round(H * k)
        out.append(dict(W=W, H=H, lines=lines))
    return out


def body(p):
    """The text lines of a page, each (text, indented): no running head, no footnotes, no stray marks."""
    L = [l for l in p["lines"] if l["h"] >= 35 or l["y0"] == 0]   # specks the scan read as letters ("I", "f", "1") are left out
    ys = [l["y0"] for l in L if l["y0"] > 0 and l["h"] >= 45 and len(l["text"].strip()) > 1]
    if not ys:
        return []
    top = min(ys)
    xs = [l["x0"] for l in L if l["x0"] > 0 and l["h"] >= 63]
    left = statistics.median(xs) if xs else 0
    rs = [l["x1"] for l in L if l["x0"] > 0 and l["h"] >= 63 and len(l["text"]) > 30]
    right = statistics.median(rs) if rs else 0
    out, prev, short = [], None, False
    for k, l in enumerate(L):
        s = re.sub(r"\s+", " ", l["text"]).strip()
        if l["y0"] > 0 and l["y0"] <= top + 45 and len(s) < 70 and not re.match(r"CHAPTER", s):
            continue   # the running head and the page number
        if re.fullmatch(r"[\W\d]{0,3}", s):
            continue
        gap = l["y0"] - prev if prev and l["y0"] > 0 else 0
        if l["y0"] > 0:
            prev = l["y0"]
        nxt = next((m for m in L[k + 1:] if m["y0"] > 0), None)
        small = l["h"] < 63 and l["y0"] > 0 and not caps(s) and not re.match(r"\d{1,2}\s?[.,]\s?[—-]", s)
        if small and (re.match(r"[\d*†‡§°•]", s) or gap > 150 and l["y0"] > 0.6 * p["H"]):
            break      # the footnotes
        textlike = nxt and nxt["h"] >= 66 and 0 < nxt["y0"] - l["y0"] < 220   # a title in small type, with the text under it
        if not caps(s) and not textlike and l["y0"] > 0.33 * p["H"] and (gap > 200 and small and l["y0"] > 0.4 * p["H"] or gap > 160
                and (l["h"] < 70 or re.match(r"[\dI*]\s", s)) and nxt and nxt["h"] < 66 and 0 < nxt["y0"] - l["y0"] < 96):
            break      # a footnote whose mark the scan misread, set apart from the text above it
        near = [m["x0"] for m in L[max(0, k - 4):k + 5] if m["x0"] > 0 and m["h"] >= 63 and len(m["text"]) > 30]
        here = statistics.median(near) if len(near) >= 3 else left   # the page is often set a little askew: the margin near the line
        out.append((s, l["x0"] > 0 and l["x0"] - here > 50 or short))
        short = l["x0"] > 0 and right - l["x1"] > 250   # the last line of a paragraph stops short of the margin
    return out


def caps(s):
    a = [c for c in s if c.isalpha()]
    return len(a) >= 6 and sum(c.isupper() for c in a) > 0.75 * len(a)


def paragraphs(lines):
    """Lines into paragraphs: an indented line after the end of a sentence opens a paragraph; a title in capitals
    ("(BERTHGUINUS EPISCOPUS.)", "4.— LANN MAWR, THAT IS ...") is a heading; the quotation marks Rees set at the head of
    every line of a quotation are taken off all but the first."""
    out, cur = [], ""
    k = 0
    while k < len(lines):
        s, ind = lines[k]
        if (caps(s) and len(s) < 80 or re.fullmatch(r"\(?\w+,?\s+(?:bishop|episcopus)\.?\)?\.?", s, re.I)) and not cur.endswith("-"):
            head = s
            while k + 1 < len(lines) and caps(lines[k + 1][0]) and len(lines[k + 1][0]) < 80 and not re.search(r"\.\W*$", head):
                k += 1
                head += " " + lines[k][0]
            if cur:
                out.append(cur)
                cur = ""
            out.append("## " + head)
            k += 1
            continue
        if cur and ind and re.search(r"[.!?:;”\"’]\s?[\d*•°]{0,3}\W{0,3}$", cur):
            out.append(cur)
            cur = ""
        if cur and (cur.count("“") + cur.count('"')) % 2 == 1:
            s = re.sub(r"^(?:[“\"]|u\s)\s*", "", s)   # the marks down the side of a quotation
        cur = cur[:-1] + s if cur.endswith("-") else (cur + " " + s).strip()
        k += 1
    if cur:
        out.append(cur)
    return out


def clean(t):
    t = re.sub(r"(?<=[a-z])-?\s?\d{0,3}\s?LIBE[RS]\s+LANDAVEN\S*\s?(?:\d{1,3}\s)?(?:I\s)?(?=[a-z])", "", t)   # a running head inside a word
    t = re.sub(r"\s?\d{0,3}\s?LIBE[RS]\s+LANDAVEN\S*\s?(?:\d{1,3}\s)?", " ", t)
    t = re.sub(r"(?<=\w)-\s+(?=[a-z])", "", t)
    t = re.sub(r"(?<=[A-Za-z.,;:’”\"\)\]])\s?\d{1,2}(?:\s?[*•°]){0,6}(?=[\s,.;:)\]]|$)", "", t)   # note marks: aqua,1 * 3
    t = re.sub(r"(?:\s[*•°](?=\s|$))+", "", t)
    t = re.sub(r"\s+([,.;:])", r"\1", t)
    t = t.replace("&gt;", "").replace("¦", "")
    return re.sub(r"\s{2,}", " ", t).strip()


NAMES_EN, NAMES_LA = collections.Counter(), collections.Counter()   # how each word is written in the running text: a word mostly capitalised there is a name
NAMES = NAMES_EN


def tidy_head(h, names=None):
    """A title the scan read in capitals or small capitals, in ordinary letters: "4. Lann Mawr, that is, Lann Teliau"."""
    h = clean(h)
    h = re.sub(r"[\s.,]*[*»«•°■]+$", "", h).strip()
    h = re.sub(r"(?<=[a-z])[.,]?\s?\d$", "", h).rstrip(" .,")
    h = re.sub(r"^[(\[](.*?)[)\]]?$", r"\1", h.strip()) if h.startswith(("(", "[")) else h
    h = re.sub(r"^(\S{1,3}?)\s?[.,]?\s?[—-]\s?", r"\1. ", h)                  # "4.— LANN MAWR" -> "4. LANN MAWR"
    out = []
    for i, w in enumerate(h.split()):
        core = re.sub(r"\W", "", w)
        if re.fullmatch(r"[IVXL]+\.?|[ivx]+\.?", w) and i > 0:
            out.append(w.upper())
        elif i == 0 or (len(out) == 1 and re.fullmatch(r"\d+\.", out[0])):
            out.append(w[:1].upper() + w[1:].lower())
        else:
            lw = w.lower()
            cap = core.capitalize()
            nm = names if names is not None else NAMES
            name = nm[cap] > nm[core.lower()] or cap in ALWAYS_CAP or nm[core.lower()] < 3 and len(core) > 3 and core.lower() not in COMMON
            out.append(w[:1].upper() + lw[1:] if core and name else lw)
    return " ".join(out).strip()


def fix_heads(ps):
    """Running heads read as titles left out; two titles on one line parted; a chapter number the scan misread
    ("«.—", "Ŵ—") put back from the one before it."""
    out = []
    for p in ps:
        if not p.startswith("## "):
            out.append(p)
            continue
        h = p[3:]
        if re.search(r"(?i)l\W?a\W?n\W?d\W?a\W?v\W?e\W?n", h) and len(h) < 40:
            continue
        for part in re.split(r"\s(?=\d{1,2}\s?[.,]\s?[—-])", h):
            part = re.sub(r"^(?:\d\s)+(?=\d{1,2}\s?[.,]\s?[—-])", "", part)
            out.append("## " + part)
    last = 0
    for k, p in enumerate(out):
        m = re.match(r"## (\S{1,3}?)\s?[.,]?\s?[—-]\s?", p)
        if m:
            if m.group(1).isdigit():
                last = int(m.group(1))
            else:
                last += 1
                out[k] = f"## {last}." + p[m.end() - 1:] if False else f"## {last}.— " + p[m.end():]
    return out


LA_FIX = [(r"^Furr vie, Aggligena", "Fuit vir, Angligena"), (r"\bpr[sz]e(?=[a-z])", "prae"), (r"\bEcclesl®", "Ecclesiae"),
          (r"\beccleslb\b", "ecclesiae"), (r"ArchiEPISCOPI", "Archiepiscopi"), (r"\buBque\b", "usque"), (r"\bSanetuB\b", "Sanctus"),
          (r"\binteUigebat\b", "intelligebat"), (r"\bvirAmon\b", "vir Amon"), (r"mirabilisDominus", "mirabilis Dominus"), (r"\bLaudavi", "Landavi"),
          (r"(?:(?<=\s)|^)[«•](?=\w)", ""), (r"\s[«•+](?=\s)", ""), (r"\bxndB\b", "Landaviae"), (r"\bArnen\b", "Amen"), (r"\b([Qq])use", r"\1uae"), (r"\btenue pacis\b", "aeternae pacis"), (r"\bPenn> ", "Penn "), (r"Archiepisoopo", "Archiepiscopo")]
EN_FIX = [(r"\brequ< ", "request "), (r"in < diocese", "in the diocese"), (r"he ■ invested", "he is invested"), (r"for e\^ ", "for ever. "),
          (r"Archbish of Canterbury \}", "Archbishop of Canterbury;"), (r"\bWillia B", "William"), (r"church of £ Peter", "church of St. Peter"),
          (r"oblation < the", "oblation of the"), (r"chur< enjoy", "church, enjoy"), (r"Ami \$\S+ \S+ \S+", "Amen."), (r"the s< of", "the son of"),
          (r"obe< ience", "obedience"), (r"\bt< our", "to our"), (r"Bish< of", "Bishop of"), (r"came n< sent", "came nor sent"), (r"H< reford", "Hereford"),
          (r"in th< church", "in the church"), (r"pr< hibit", "prohibit"), (r"apostoli< benediction", "apostolical benediction"), (r"excus< aside", "excuse aside"),
          (r"with th< aid", "with the aid"), (r"\bto<the\b", "to the"), (r"\bBisho of\b", "Bishop of"), (r"\bArchbish of\b", "Archbishop of"),
          (r"\billustri and\b", "illustrious and"), (r"\billustrk\b", "illustrious"), (r"\bapostoli be", "apostolical be"), (r"\bthe Eai\b", "the Earl"),
          (r"\bgives ai grants\b", "gives and grants"), (r"\bmortal mam\b", "mortal man"), (r"\bhiU\b", "hill"), (r"\[1131\.\}", "[1131.]"),
          (r"\bTCnglimil\b", "England"), (r"\bI rons\b", "Barons"), (r"Although tl ship", "Although the ship"), (r"young mm\b", "young man"),
          (r"\b0\$ as\b", "off, as"), (r"\bLm™ luit\b", "Lann luit"),
          (r"(?<=\w)[*®^]+|(?<=[,.;:])[*®^]+", ""), (r"(?:(?<=\s)|^)[«•](?=\w)", ""), (r"(?<=\w)«(?=\s)", ","), (r"\s[«•](?=\s)", ""),
(r"\bbom\b", "born"), (r"«\.bun", "alms"), (r"\bLlandafF\b|\bLlandafiỳ?|\bLlandafij?\b", "Llandaff")]


LLANDAFF_OK = {"boundary", "boundaries", "boundaiy", "Sunday", "Whitsunday", "mindful", "unmindful", "Gwynda", "Cyndaf", "abundance", "abundant"}


def llandaff(t):
    """The scan reads Llandaff in forty ways (Llandaffj, LlandaiF, Tila.nda.ff, Ijla.ndfl.ff): all put back."""
    def one(m):
        w, tail = m.group(1), m.group(2)
        core = w.strip("[")
        if core in LLANDAFF_OK or core == "Llandaff" or not (6 <= len(core) <= 13):
            return m.group(0)
        if re.match(r"(?:Ll|Tl|Ti|Ij|il|i1|Tj|T\.|LT|Td|L1|Il)", core) and re.search(r"n\.?d|u\.?d|Mid|iuf", core) and re.search(r"[afFlÇ£%iJ]", core[-3:]):
            return ("[" if w.startswith("[") else "") + "Llandaff" + tail
        return m.group(0)
    return re.sub(r"(\[?[A-Za-z1][\w.&£%^Ç\-*]+?)([,.;:)’”]*)(?=\s|$)", one, t)


def fix(t, rules):
    for a, b in rules:
        t = re.sub(a, b, t)
    return t


COMMON = {"that", "with", "from", "upon", "near", "towards", "village", "church", "churches", "field", "land", "grant", "grants",
          "territory", "district", "notice", "concerning", "addressed", "consecration", "election", "requisition", "exhortation",
          "rebuilding", "epistle", "ordinances", "privilege", "persecution", "principal", "cardinals", "emperors", "construction",
          "building", "original", "account", "hermit", "confessor", "manor", "mansion", "banks", "mouth", "boundary", "seven",
          "bella", "aqua", "villa", "super", "ripam", "versus", "terrae", "modios", "florum", "episcopus", "episcopi", "cantrefs",
          "kings", "journey", "second", "first", "appeal", "making", "presence", "ministers", "ordination", "successor", "death",
          "several", "martyrs", "inhabitants", "clergy", "laity", "monks", "chaplains", "diocese", "others", "persons", "aiding",
          "pardon", "given", "legate", "priest", "council", "summons", "agreement", "between", "earl", "castle", "also", "flowers"}
ALWAYS_CAP = {"Innocent", "Henry", "Rome", "Roman", "Gower", "Rheims", "Canterbury", "Urban", "Cum", "Lann", "Ystrat", "Llanbedeul",
              "Herwald", "David’s", "Penn", "Elcu", "Porth", "Tituuc", "Dincat", "Gueithirin", "Lannmihangel", "Llanmihangel",
              "Lannguruaet", "Lannoudocui", "Lannemrdil", "Lanncatgualatyr", "Cemeis", "Guennonoe", "Lancalcuc", "Cregguri"}
HEAD_EN = [(r"\bmaximian\b", "Maximian"), (r"\bCum Barbuc\b|\bCum Bàrruc\b", "Cum Barruc"), (r"that a, Lann", "that is, Lann"),
           (r"Brunus 6 Manor", "Brunus’s Manor"), (r"Tref- Cannus", "Trefcannus"), (r"\band pen Clecir\b", "and Pen Clecir"),
           (r"Mainawr Mathru", "Mainaur Mathru"), (r"\bModip\b", "a modius"), (r"Lann Arthbodü", "Lann Arthbodu"), (r"^La2ín Coes$", "Lann Coes"),
           (r"Lannmergu all", "Lannmergualt"), (r"Lanncalcüch", "Lanncalcuch"), (r"Lannbudgu a Lan", "Lannbudgualan"), (r"^Greciexis\b", "Grecielis"),
           (r"Lanntypallai", "Lanntipallai"), (r"Chübch of ma Mouric", "Church of Ma Mouric"), (r"Tref Iris- Ceiauc", "Tref Iris-ceiauc"),
           (r"^Cerenhib\b", "Cerenhir"), (r"Llanbedeul a synod", "Llanbedeul, a synod"), (r"^Oulfbid\b", "Gulfrid"), (r"Treficakn", "Treficarn"),
           (r"Ystrad Hafben", "Ystrad Hafren"), (r"Tref LILI", "Tref Lili"), (r"Llanmih angel' Meibion Gratlaün", "Llanmihangel Meibion Gratlaun"),
           (r"Village of Jt7nabic", "Village of Junabic"), (r"near Unguern", "near Linguern"), (r"\bmainaur Crugmaes", "Mainaur Crugmaes"),
           (r"\bHeewald\b", "Herwald"), (r"con- Secration", "consecration"), (r"Rhf\.tms", "Rheims"), (r"Calixtus II At Rheims", "Calixtus II at Rheims"),
           (r"Archbisho of", "Archbishop of"), (r"\bHenr King", "Henry King"), (r"to T monks", "to the monks"), (r"Canterbur’?$", "Canterbury"),
           (r"\bRomaj\b", "Roman"), (r"William,\. Archbisiio\]", "William, Archbishop"), (r"\bInnocnet\b", "Innocent"), (r"\bUbban\b", "Urban"),
           (r"\bHonorius ii\b", "Honorius II"), (r"\bInnocent ii\b", "Innocent II"), (r"Arch- Bishop", "Archbishop"), (r"\bdavid’s\b", "David’s"),
           (r"\bmainerch\b", "Mainerch"), (r"Conscuit castle", "Conscuit Castle"), (r"Treficarn pont", "Treficarn Pont"),
           (r"King c England", "King of England"), (r"\bcli gy\b", "clergy"), (r"\bthi inhabitants", "the inhabitants"), (r"to th Archbishops", "to the Archbishops"),
           (r"held b' John", "held by John"), (r"to Bish Urban", "to Bishop Urban"), (r"\b(Honorius|Innocent) (?:H\.|IL\b)", r"\1 II."),
           (r"Lann tel Porth", "Lann Teliau Porth"), (r"Lanntypallai\. 6 V", "Lanntipallai. V"), (r"Gwent uchcoed", "Gwent Uchcoed"),
           (r"Calixtus II At Rheims", "Calixtus II at Rheims"), (r"Henry I King", "Henry I, King"), (r"Henry I\. King", "Henry I, King")]
HEAD_LA = [(r"^Clltutuc et", "Ciltutuc et"), (r"^Cllcinhinn, et VI\. Hodios terras Conuoi, et Iianngenei$", "Cilcinhinn, et VI. modios terrae Conuoi, et Lanngenei"),
           (r"^Et Lann Pencbeic$", "Et Lann Pencreic"), (r"villa Gregguri", "villa Cregguri"), (r"in guent Iscorr", "in Guent Iscoit"),
           (r"^Cllpedec in Ercicg$", "Cilpedec in Ercicg"), (r"^Argüistil\b", "Arguistil"), (r"^Heewaldus\b", "Heruualdus"), (r"^Ciueiliàuc\b", "Ciueiliauc"),
           (r"^Summonitio Wlllelmi Cantu Arien8is Archiepiscopi$", "Summonitio Willelmi Cantuariensis Archiepiscopi"), (r"^Factam Appellationem$", "Factam appellationem"),
           (r"^Treficarn pont$", "Treficarn Pont"), (r"\bEecicg\b", "Ercicg"), (r"^Tm\b", "Tir"), (r"\bBbanuc\b", "Branuc"), (r"^Tbef\b", "Tref"),
           (r"^Caie\b", "Cair"), (r"^Dm\b", "Din"), (r"\bBabbuc\b", "Barruc"), (r"\bCebniu\b", "Cerniu"), (r"Ystrathafeen", "Ystrathafren"),
           (r"Catgualatye\b", "Catgualatyr"), (r"\bPbocluui\b", "Procluui"), (r"^Tree Ret\b", "Tref Ret"), (r"Merthir itjn et aron", "Merthir Iun et Aron"),
           (r"\bCytjitj\b", "Cyuyu"), (r"^Yscurr\b", "Yscuit"), (r"Tir Cynib", "Tir Cynir"), (r"super Got$", "super Guy"), (r"\bpkima\b", "prima"),
           (r"\bEcclesl\b", "Ecclesiae"), (r"n> est Lann tel porth halavc", "id est Lann Teliau Porth Halauc"), (r"\bhathru\b", "Mathru"),
           (r"^Vella\b", "Villa"), (r"\bm Guartha Cum$", "in Guartha"), (r"\bGuinnonui\b", "Guinnonul"), (r"Lann Cumm$", "Lann Cum")]


def polish_heads(ps, rules):
    """The titles finished: note marks the scan left on them taken off, a title that ran on to the next line joined up,
    and the misreadings in `rules` put right."""
    out = []
    for p in ps:
        if not p.startswith("## "):
            if out and out[-1].startswith("## ") and len(p) < 25 and not re.search(r"[.!?]\W*$", out[-1][3:].rstrip(" *»!.'")) \
                    and re.fullmatch(r"[A-Z’'. *]+", p) and re.search(r"(?:of|the|to|Bishop|Bish|on)$", out[-1]):
                out[-1] += " " + p.strip(" .*").title()      # "... addressed to Bishop" + "URBAN."
                continue
            out.append(p)
            continue
        h = p[3:]
        for _ in range(3):
            h = re.sub(r"[\s*»«•°!'‘’“”■,~]+$", "", h)
            h = re.sub(r"(?<=[a-z])\.[istl]$", "", h)            # a note mark read as a letter: "Porthcassec.s"
            h = re.sub(r"[\s,.]+\d(?:\s\d)*$", "", h)            # or as a figure: "Lann Pencreig. 2"
        h = re.sub(r",?\s\d(?:\s\d)*\s(?=Bishop)", ", ", h)      # "Pater, 2 Bishop"
        h = re.sub(r"[»*!•°](?=[\s,]|$)", "", h)
        h = re.sub(r",\s*,", ",", h)
        if out and out[-1].startswith("## ") and re.match(r"(?i)[ivx]+\.\s", h):   # the list of seven churches, over three lines
            out[-1] += ". " + h[:h.index(".")].upper() + h[h.index("."):].rstrip(".")
            continue
        h = re.sub(r"^\S{1,3}?\.[\s~.—-]*(?=[A-Za-z])", "", h) if re.match(r"\S{1,3}?\.[\s~.—-]*[A-Za-z]", h) and not re.match(r"(?:St|Of|In)\.", h) else h
        h = re.sub(r",?\s\d(?:\s\d)*\s(?=and\b)", " ", h)        # "Lechrit, 3 and": note marks
        h = re.sub(r"\.\s\d\s(?=[IVX]+\.)", ". ", h)
        h = re.sub(r"\.$", "", h).strip()
        h = h[:1].upper() + h[1:]
        for a, b in rules:
            h = re.sub(a, b, h)
        if out and out[-1].startswith("## ") and not re.match(r"\d", h) and not re.search(r"Bishop$|Episcopus$", h) \
                and (re.search(r"(?:of|the|to|St|I|on)$", out[-1]) or re.match(r"(?:King|Bridget)\b", h)):
            out[-1] += " " + h                                   # "... Henry I" + "King of England"
            continue
        out.append("## " + h)
    return out


def renumber(ps):
    """The numbers of the titles, where the scan misread one figure ("6" for 5): put back from those on either side."""
    nums = [(k, int(m.group(1))) for k, p in enumerate(ps) for m in [re.match(r"## (\d{1,2})\. ", p)] if m]
    last = 0
    for i, (k, n) in enumerate(nums):
        nxt = nums[i + 1][1] if i + 1 < len(nums) else None
        if n != last + 1 and nxt == last + 2:
            ps[k] = re.sub(r"^## \d{1,2}\.", f"## {last + 1}.", ps[k])
            n = last + 1
        last = n
    return ps


def split_long(ps, most=260):
    """The Latin is printed in long unbroken blocks: a block over `most` words is parted at the end of a sentence,
    so that it reads on the page as the English does."""
    out = []
    for p in ps:
        if p.startswith("## ") or len(p.split()) <= most:
            out.append(p)
            continue
        parts, cur, n = [], [], 0
        sents = []
        for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z])", p):   # not after "St." or "A.D." or an initial
            if sents and re.search(r"(?:\b(?:St|Sts|viz|Bp|cal|kal|Dat|Leg|Vol|No|A\.D|[A-Z])\.|\b[xvilcm]+\.)$", sents[-1]):
                sents[-1] += " " + sent
            else:
                sents.append(sent)
        for sent in sents:
            cur.append(sent)
            n += len(sent.split())
            if n >= most * 0.6 and (cur[-1].count("“") <= cur[-1].count("”")) and " ".join(cur).count("“") <= " ".join(cur).count("”"):
                parts.append(" ".join(cur))
                cur, n = [], 0
        if cur:
            if parts and n < 40:
                parts[-1] += " " + " ".join(cur)
            else:
                parts.append(" ".join(cur))
        out += parts
    return out


AE = collections.Counter()


SE_REAL = {"se", "ipse", "Ipse", "esse", "posse", "adesse", "deesse", "inesse", "prodesse", "abesse", "obesse", "interesse", "classe", "Classe",
           "rose", "base", "case", "fuse", "use", "mense", "ense", "inse", "verse", "victoriose", "gloriose", "otiose", "pretiose", "speciose",
           "curiose", "copiose", "religiose", "studiose", "animose", "fructuose", "sumptuose", "honorifice"}


def mend_ae(t):
    """Rees's æ, which the scan reads as "se" or "»" (Landavise, quse, Britanni»): put back as "ae". A word that is Latin as
    it stands (ipse, esse, the infinitives in -isse and -asse, the adverbs in -ose) is left alone, unless the book prints
    the "ae" form more often."""
    def one(m):
        w, stem = m.group(0), m.group(1)
        if AE[stem + "ae"] >= 2 and AE[w] < AE[stem + "ae"]:
            return stem + "ae"
        if w in SE_REAL or w.endswith("sse") or w.endswith("ose") or len(w) < 4:
            return w
        return stem + "ae"
    t = re.sub(r"\b([A-Za-z]+)se\b", one, t)
    t = re.sub(r"(?<=[a-z]i)»", "ae", t)
    t = re.sub(r"(?<=[a-z])a»", "ae", t)
    t = re.sub(r"(?<=\w)[»*®^/]+|(?<=[,.;:”])(?:[*®]+|1')", "", t)
    t = re.sub(r"(?<=[a-zè])\d(?=[\s,.;:]|$)", "", t)                 # a note figure: plenè8, liberè7
    t = re.sub(r"(?<=[A-Za-zÌ])8(?=[a-zÌ])|\b8(?=[a-z])", "s", t).replace("Ì", "i")   # an s read as 8: Sam8one, 8emetipso
    return t


MISSING = json.load(open(os.path.join(HERE, "llandaf_missing.json"), encoding="utf-8"))


def put_back(ps, side):
    """Pages the scan lacks (84-85 of the Latin, 594-595 of the English), from llandaf_missing.json."""
    m = MISSING[side]
    for k, p in enumerate(ps):
        if m["after"] in p and not p.startswith("## "):
            i = p.index(m["after"]) + len(m["after"])
            parts = m["text"].split("\n\n")
            parts[0] = p[:i] + parts[0]
            parts[-1] = parts[-1] + (p[i:] if m["join"] else (" " + p[i:].strip() if p[i:].strip() else ""))
            ps[k:k + 1] = [x.strip() for x in parts]
            return ps
    return ps


def main(xml, numbers=None):
    P = djvu_pages(xml)
    lat, eng = [], []
    for leaf in range(LATIN[0], LATIN[1] + 1):
        lat += body(P[leaf - 1])
    for leaf in range(ENGLISH[0], ENGLISH[1] + 1):
        eng += body(P[leaf - 1])
    # chapter XII opens part way through a line ("... cui (Deo) gloria. Anno ab incarnatione ... fuit haec Con-"): split it
    for i, (t, ind) in enumerate(lat):
        if re.search(CHAPTERS[11][3], t):
            m = re.search(r"Anno\s+ab\s+incarnatione", t)
            if m and t[:m.start()].strip():
                lat[i:i + 1] = [(t[:m.start()].strip(), ind), (t[m.start():], True)]
            break
    for i, (t, ind) in enumerate(lat):   # its anchor is now the line that starts "Anno ab incarnatione"
        if re.match(r"Anno\s+ab\s+incarnatione", t) and re.search(CHAPTERS[11][3], t):
            lat[i] = (t, ind)
            break
    # the Latin, cut where each chapter begins
    starts = []
    for c in CHAPTERS:
        k = next((i for i, (t, _) in enumerate(lat) if re.search(c[3], t) and (c[0] != "12" or t.startswith("Anno"))), None)
        assert k is not None, f"no Latin start for chapter {c[0]}"
        starts.append(k)
    order = sorted(range(len(CHAPTERS)), key=lambda j: starts[j])
    lat_parts = {}
    for n, j in enumerate(order):
        end = starts[order[n + 1]] if n + 1 < len(order) else len(lat)
        lat_parts[j] = lat[starts[j]:end]
    # the English, cut at "CHAPTER N." and at the appendix
    marks = {}
    for i, (s, _) in enumerate(eng):
        m = re.match(r"CHAPTER\s+([IVXLHn1]+)\W*", s)
        if m:
            num = {"VH": "VII", "XI1L": "XIII", "n": "II", "XHI": "XIII"}.get(m.group(1), m.group(1))   # the scan's misreadings
            marks.setdefault(num, i)
    marks["APPENDIX"] = next(i for i, (s, _) in enumerate(eng) if re.match(r"Ancient\s+Annotations", s)) - 1
    keys = [c[4] for c in CHAPTERS]
    assert all(k in marks for k in keys), [k for k in keys if k not in marks]
    eng_parts = {}
    for j, k in enumerate(keys):
        a = marks[k] + (0 if k == "APPENDIX" else 1)   # the "CHAPTER N." line itself is left out
        b = marks[keys[j + 1]] if j + 1 < len(keys) else len(eng)
        eng_parts[j] = eng[a:b]
    for j in range(len(CHAPTERS)):
        for s, _ in lat_parts[j]:
            AE.update(re.findall(r"[A-Za-z]+", s))
    for j in range(len(CHAPTERS)):
        for part, nm in ((eng_parts[j], NAMES_EN), (lat_parts[j], NAMES_LA)):
            for t, _ in part:
                if not caps(t):
                    nm.update(w for w in re.findall(r"[A-Za-z]+", t)[1:])
    chapters = []
    for j, c in enumerate(CHAPTERS):
        la_p, en_p = paragraphs(lat_parts[j]), paragraphs(eng_parts[j])
        if c[0] != "appendix" and en_p and not en_p[0].startswith("## "):
            en_p = en_p[1:]   # Rees's summary of the chapter under its number (its small capitals read badly; the titles say it again)
        if la_p and not la_p[0].startswith("## "):
            m = re.match(r"((?:De|Incipit)\s[^.]{5,140}\.)\s+(.*)", la_p[0])
            if m:
                la_p[0:1] = ["## " + m.group(1), m.group(2)]
        if c[0] != "appendix":   # what is left of Rees's summary before the first numbered title
            k = next((i for i, p in enumerate(en_p[:4]) if re.match(r"## (?:\d|\S+(?: or \S+)?,[\s\d]*BISHOP)", p, re.I)), 0)
            en_p = en_p[k:]
        la = [fix(mend_ae(clean(p)), LA_FIX) if not p.startswith("## ") else "## " + tidy_head(p[3:], NAMES_LA) for p in fix_heads(la_p)]
        en = [llandaff(fix(clean(p), EN_FIX)) if not p.startswith("## ") else "## " + tidy_head(p[3:], NAMES_EN) for p in fix_heads(en_p)]
        la = ["## " + p.rstrip(". ") if not p.startswith("## ") and len(p.split()) <= 12 and re.match(r"[A-Z]", p) and p.endswith(".")
              and not re.search(r"\b(?:Amen|Finit|Dat|Datum|Ego)\b|\d", p) else p for p in la]   # a short line is a title: "Villa Elcon."
        la, en = split_long(put_back(polish_heads(la, HEAD_LA), "la")), split_long(put_back(polish_heads(en, HEAD_EN), "en"))
        la = [p for p in la if p.strip("# ") and not re.fullmatch(r"## (?:I|Ii|1)", p)]
        en = [p for p in en if p.strip("# ") and not re.fullmatch(r"## (?:I|Ii|1)", p)]
        ch = dict(id=c[0], en=c[1], cy=c[2], welsh=la, english=en, lang="la",
                  sumEn=f"{c[1]}: the whole of it, the Latin beside W. J. Rees’s English of 1840, from the Book of Llandaf.",
                  sumCy=f"{c[2]}: y cyfan, y Lladin wrth ochr Saesneg W. J. Rees o 1840, o Lyfr Llandaf.")
        if c[0] in LINKS:
            ch["about"], ch["aboutLab"], ch["also"] = LINKS[c[0]][0], list(LINKS[c[0]][1]), LINKS[c[0]][2]
        chapters.append(ch)
    out = os.path.join(ROOT, "src", "library_texts", "liber-landavensis.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
