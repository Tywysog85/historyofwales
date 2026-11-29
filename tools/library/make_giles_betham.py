"""Three old books on the ancient Britons for the library, from archive.org scans (two scans of each vote):

    python3 tools/library/make_giles_betham.py <fulltext dir>            (the dir holds <id>/<id>_chocr.html.gz)
    python3 tools/library/make_giles_betham.py <fulltext dir> --cands    (also print sentences to read for CUTS)

  J. A. Giles, Historical Documents concerning the Ancient Britons (London, 1847)  -> giles-documents.json (latinOnly)
        historicaldocume00gileuoft, vote: historicaldocume00gile
  J. A. Giles, History of the Ancient Britons (London, 1847)                    -> giles-ancient-britons.json (englishOnly)
        historyofancient00gileuoft, vote: historyofancient00gile
  Sir William Betham, The Gael and Cymbri (Dublin, 1834)                         -> gael-and-cymbri.json (englishOnly)
        gaelcymbriorinqu00bethuoft, vote: gaelcymbriorinqu00beth

The page reading (running heads, footnotes, verse, run-on paragraphs) and the English mending are make_english2.py's.
The Documents are the Greek and Latin sources alone (Giles's English preface is left out): their text is kept under
"welsh" with lang "la". Its scans lost the æ (Britanniz, Galliz, que): `latin()` puts back the sure ones. A Greek
paragraph the scanner could not read (fewer than 3 in 4 words clean Greek) becomes "[Greek text: see the scan]".
In the two English books a word both scans read the same way is never "mended" (Betham's Gaelic and Welsh words).
Giles's History never calls the Britons Celts here: each sentence where he does is cut (CUTS, marked "celt").
Betham argues the Cymry are not Celts, so his book keeps every "Celt"; only words unkind to Welsh figures, and the
Druids' sacrifices, are cut. Every CUTS entry must still match, or the script stops.
"""
import collections, json, os, re, sys
if os.environ.get('PYTHONHASHSEED') != '0':
    os.environ['PYTHONHASHSEED'] = '0'
    os.execv(sys.executable, [sys.executable] + sys.argv)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_english2 as E2                        # noqa: E402
import make_enwogion as EN                        # noqa: E402

OUTDIR = E2.OUTDIR
DOC, HIS, BET = "giles-documents", "giles-ancient-britons", "gael-and-cymbri"

# ----------------------------------------------------------------------------------------------------------------------
# the two English books: (scan page, regex for the opening block or None, part name EN, CY), and the book's own heads

CH_HIS = [
    (10, r"PREFACE", "Preface", "Rhagair"),
    (18, None, "The first navigators", "Y morwyr cyntaf"),
    (31, None, "Caesar’s first landing", "Glaniad cyntaf Cesar"),
    (46, None, "Caesar’s second invasion", "Ail ymosodiad Cesar"),
    (62, None, "Geoffrey of Monmouth", "Sieffre o Fynwy"),
    (70, None, "Rome hears of Britain", "Rhufain yn clywed am Brydain"),
    (86, None, "Claudius and Plautius", "Clawdiws a Plautius"),
    (97, None, "Caradog", "Caradog"),
    (113, None, "Buddug", "Buddug"),
    (127, None, "The governors after Nero", "Y llywodraethwyr wedi Nero"),
    (137, None, "Agricola and the Caledonians", "Agricola a’r Caledoniaid"),
    (170, None, "Trade and the Druids", "Masnach a’r derwyddon"),
    (196, None, "The first Christians in Britain", "Y Cristnogion cyntaf ym Mhrydain"),
    (217, None, "King Lucius", "Y Brenin Lles"),
    (236, None, "Severus", "Severus"),
    (263, None, "Carausius", "Carawsiws"),
    (289, None, "Saint Alban", "Sant Alban"),
    (299, None, "Constantine the Great", "Cystennin Fawr"),
    (318, None, "The sons of Constantine", "Meibion Cystennin"),
    (330, None, "Britain saved by Theodosius", "Prydain wedi’i hachub gan Theodosius"),
    (343, None, "Macsen Wledig", "Macsen Wledig"),
    (358, None, "Constantine of Britain", "Cystennin o Brydain"),
    (373, None, "Britain free again", "Prydain yn rhydd eto"),
    (394, None, "Palladius and Patrick", "Palladius a Phadrig"),
    (398, None, "Vortigern and the Saxons", "Gwrtheyrn a’r Saeson"),
    (412, r"ADDITIONAL", "Additional notes", "Nodiadau ychwanegol"),
]
HEADS_HIS = [
    "Preface", "Chapter I. Introduction: Grecian, Roman, and Phoenician Navigators",
    "Chapter II. Caesar’s Invasion of Britain in the Month of August, B.C. 55", "Chapter III. Caesar’s Second Invasion",
    "Chapter IV. Geoffrey of Monmouth: his History of Britain before the Time of Caesar, and his Account of Caesar’s Invasion",
    "Chapter V. The British Expedition heard of at Rome: Augustus: Notices of Britain by Poets and Geographers",
    "Chapter VI. Tiberius, Caligula and Claudius: the Conquest by Plautius: Vespasian",
    "Chapter VII. Plautius, Vespasian, Ostorius Scapula, Caractacus",
    "Chapter VIII. The Britons rise under Boadicea: Camalodunum, London and Verulam burnt: Suetonius Paulinus returns from Anglesey",
    "Chapter IX. Galba, Otho, Vitellius: Petronius Turpilianus, Trebellius Maximus and Vettius Bolanus, Governors of Britain",
    "Chapter X. Vespasian, Titus and Domitian: Cerealis, Frontinus and Agricola: Galgacus and the Caledonians",
    "Chapter XI. Nerva, Trajan and Hadrian: the Trade and Productions of Britain: the Druids",
    "Chapter XII. Whether Christianity came to Britain before A.D. 120: St. Paul, St. Peter, Simon Zelotes, Pomponia Graecina, Claudia, Gildas",
    "Chapter XIII. Antoninus Pius, Marcus Aurelius, Commodus: Lucius, King of the Britons, becomes a Christian",
    "Chapter XIV. Pertinax, Didius Julianus and Severus: Severus in Britain, his Wall, his Death at York",
    "Chapter XV. Caracalla and Geta: Ossian’s Poems: Diocletian and Maximian: Carausius and Allectus: Constantius",
    "Chapter XVI. The Persecution of the Christians, A.D. 303 to 313: Saint Alban",
    "Chapter XVII. Constantius in Britain: Constantine the Great: the Synods of Arles and Nice",
    "Chapter XVIII. The Sons of Constantine: Magnentius, a Briton: Paulus Catena: Julian in Gaul",
    "Chapter XIX. Constantius: the Synod of Rimini and the British Bishops: Picts and Scots: Britain saved by Theodosius",
    "Chapter XX. Gratian and Valentinian II: Maximus made Emperor in Britain: Maximus and Theodosius",
    "Chapter XXI. Britain and its Emigrations: Stilicho: Constantine made Emperor in Britain, conquers Gaul and Spain",
    "Chapter XXII. Britain free again, governed by her Native Rulers: Germanus and Lupus come from Gaul",
    "Chapter XXIII. The Missions of Palladius and St. Patrick to Ireland",
    "Chapter XXIV. Britain in the Fifth Century: Vortigern: Aurelius Ambrosius: Hengist and Horsa: Conclusion",
    "Additional Notes"]

CH_BET = [
    (12, None, "Preliminary observations", "Sylwadau rhagarweiniol"),
    (28, None, "Whom the ancients called Celtae", "Pwy a alwai’r hynafiaid yn Celtae"),
    (56, None, "The Phenicians and their sea trade", "Y Ffeniciaid a’u masnach ar y môr"),
    (98, None, "The siege of Tyre", "Gwarchae Tyrus"),
    (114, None, "The Phenicians in Britain", "Y Ffeniciaid ym Mhrydain"),
    (142, None, "Phenician names in the Mediterranean and Spain", "Enwau Ffenicaidd ym Môr y Canoldir a Sbaen"),
    (184, None, "Gaul, and the Welsh no Celts", "Gâl, a’r Cymry nid yn Geltiaid"),
    (232, None, "The language of Gaul", "Iaith Gâl"),
    (266, None, "The gods of the Gauls and Britons", "Duwiau’r Galiaid a’r Brythoniaid"),
    (302, None, "Gildas", "Gildas"),
    (330, None, "Nennius", "Nennius"),
    (360, None, "Geoffrey of Monmouth", "Sieffre o Fynwy"),
    (412, None, "The Welsh and Irish languages compared", "Cymharu’r Gymraeg a’r Wyddeleg"),
    (424, None, "The Cymbri", "Y Cymbri"),
    (464, None, "The Irish history", "Hanes Iwerddon"),
]
HEADS_BET = [
    "Preliminary Observations",
    "Chapter I. Who were unquestionably Celtae: Caesar: Tacitus: the Errors of Modern Writers",
    "Chapter II. The Skill of the Ancients in Navigation: the History of the Phenicians",
    "Chapter II.* The Siege of Tyre by Alexander the Great",
    "Chapter III. Aylett Sammes and the Phenicians in Britain",
    "Chapter IV. The Phenicians gave Names to the Countries of the Mediterranean and Spain",
    "Chapter V. Celtic Gaul: the Welsh not Celts",
    "Chapter VI. The Gaelic compared with the Language of the People of Gaul",
    "Chapter VII. The Gods of the Gauls and Britons, the same: the Druids",
    "Gildas", "Nennius", "Geoffrey of Monmouth",
    "Chapter XI. A Comparative View of the Welsh and Irish Languages", "The Cymbri",
    "Chapter XII. The Irish History"]

ENG = [
    dict(name=HIS, scans=["historyofancient00gileuoft", "historyofancient00gile"], body=63, foot=0.87, end=424, skip={16, 17},
         rh=None, chapters=CH_HIS, heads=HEADS_HIS, other=dict(lo=5, hi=422, body=62)),
    dict(name=BET, scans=["gaelcymbriorinqu00bethuoft", "gaelcymbriorinqu00beth"], body=80, foot=0.87, end=489,
         skip={301}, rh=r"^[^a-z]{3,70}$", chapters=CH_BET, heads=HEADS_BET, other=dict(lo=8, hi=487, body=58)),
]

# ----------------------------------------------------------------------------------------------------------------------
# the Documents: sections by scan page (start, end), title EN, CY

DOC_SCANS = ["historicaldocume00gileuoft", "historicaldocume00gile"]
DOC_SECTIONS = [
    (24, 248, "x", "Greek and Latin writers on Britain", "Awduron Groeg a Lladin am Brydain"),
    (248, 324, "gildas", "Gildas, On the Ruin of Britain", "Gildas, Am Ddinistr Prydain"),
    (324, 369, "nennius", "Nennius, The History of the Britons", "Nennius, Hanes y Brythoniaid"),
    (369, 403, "bede", "Bede on the Britons", "Beda am y Brythoniaid"),
    (403, 443, "richard", "On the Situation of Britain: Charles Bertram’s Eighteenth-Century Forgery Attributed to Richard of Cirencester", "Am Sefyllfa Prydain: ffugiad Charles Bertram o’r ddeunawfed ganrif a briodolwyd i Richard o Cirencester"),
    (444, 450, "vita1", "The Life of Gildas by Caradog of Llancarfan", "Buchedd Gildas gan Garadog o Lancarfan"),
    (450, 478, "vita2", "The Life of Gildas by an unknown author", "Buchedd Gildas gan awdur anhysbys"),
    (480, 503, "inscr", "Inscriptions on coins and stones", "Arysgrifau ar ddarnau arian a meini"),
    (504, 514, "notes", "Giles’s notes on Gildas and Nennius", "Nodiadau Giles ar Gildas a Nennius"),
]
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
GREEK_WORD = re.compile(r"^[\"'“‘(\[]*[Ͱ-Ͽἀ-῿᾿᾽’']+[\"'”’)\].,;:·!?—\-]*$")


def latin(s):
    """The æ the scanner lost, where it is sure: a Latin word never ends in z, & or #."""
    s = re.sub(r"(?<=[A-Za-z]{2})[z&#®]\b|(?<=[A-Za-z]{2})[z&#®](?=[\s.,;:)\]]|$)", lambda m: "æ" if m.group(0) == "z" else "Æ", s)
    s = re.sub(r"(?<=[A-Z]{2})Z\b", "Æ", s)
    for a, b in ((r"\bque\b", "quæ"), (r"\bQue\b", "Quæ"), (r"\bhee\b|\bhec\b", "hæc"), (r"\bHee\b|\bHec\b", "Hæc"),
                 (r"\bC(?:s|)esar", "Cæsar"), (r"\bCzesar", "Cæsar"), (r"\bpreter\b", "præter"), (r"\bpre(?=fect|dict|dix|ter|sid|mitt)", "præ"),
                 (r"\bseculo", "sæculo"), (r"\bBrittannie\b", "Brittanniæ")):
        s = re.sub(a, b, s)
    return s


def greek_ok(p):
    """A paragraph mostly in Greek is kept only if at least 3 in 4 of its Greek-looking words are clean Greek."""
    ws = p.split()
    g = [w for w in ws if GREEK.search(w)]
    if len(g) < 0.5 * max(1, len([w for w in ws if re.search(r"[A-Za-zͰ-Ͽἀ-῿]", w)])):
        return True
    junky = [w for w in ws if re.search(r"[A-Za-z]", w) and not re.fullmatch(r"\W*([ivxlcIVXLC]+|[A-Z][a-z]?\.?)\W*", w)
             or re.search(r"[�<>{}~^|]", w)]
    clean = sum(1 for w in g if GREEK_WORD.match(w))
    return clean >= 0.75 * (len(g) + len(junky))


def doc_build(S, cands):
    import pickle
    pages = [E2.parse_hocr(os.path.join(S, s, s + "_chocr.html.gz")) for s in DOC_SCANS]
    main_items, other_items = [], None
    secs = []
    for lo, hi, key, en, cy in DOC_SECTIONS:
        its = E2.run_on(E2.page_blocks(pages[0][0] if False else pages[0], lo, hi, 0.87, 55, None, {443, 479, 503}))
        secs.append((key, en, cy, its))
        main_items += [it for it in its if it[0] == "para"]
    other = E2.run_on(E2.page_blocks(pages[1], 20, len(pages[1]), 0.87, 55, None, ()))
    counts = collections.Counter()
    for it in main_items + [it for it in other if it[0] == "para"]:
        counts.update(EN.core(w).lower() for w in it[1].split())

    def known(w):
        c = EN.core(w).lower()
        return not c or counts[c] >= 2 and not re.search(r"[�<>{}~^|]", w)
    greek_dropped = 0
    chapters = []
    excerpt_units = []
    for key, en, cy, its in secs:
        its = E2.vote_scans(its, other, known) if key != "inscr" else its
        ps = []
        lead = True
        for kind, t, pno in its:
            if kind == "verse" and len(t) == 1 and key == "x" and XHEAD.match(t[0]):
                kind, t = "head", t[0]
            if key == "inscr" and kind == "head":
                kind = "para"
            if kind in ("head", "para") and isinstance(t, str):
                t = RH.sub("", t) if kind == "head" else t
                if kind == "head" and not t.strip():
                    continue
                if key == "x" and len(t.split()) <= 16 and XHEAD.match(t):
                    kind = "head"
            if kind == "head":
                h = latin(re.sub(r"\s+", " ", t)).strip(" .,;:-—_|")
                if len(re.sub(r"[^A-Za-z]", "", h)) < 4 or djunk(h) or re.fullmatch(r"[\W\d]+", h):
                    continue
                if not XHEAD.match(h) and re.search(r"[EF]xcerpta \[|\b\d{2,3}\W*$", h, re.I) and len(h.split()) <= 6 or len(re.sub(r"[^A-Za-z]", "", h)) < 8:
                    continue                # a running head the page reading kept, or a scrap
                if key == "x" and XHEAD.match(h):
                    ps.append("§§" + h)
                    continue
                if lead:
                    continue
                ps.append("## " + E2.tidy_head(h))
                continue
            if kind == "verse":
                lines = [latin(x) for x in t if not djunk(x)]
                if lines:
                    ps.append("\n".join(lines))
                    lead = False
                continue
            if key != "inscr" and djunk(t):
                continue
            t = E2.clean(t) if not GREEK.search(t) else t
            t = latin(re.sub(r"\s{2,}", " ", t)).strip()
            if key != "inscr":
                t = re.sub(r"\s{2,}", " ", STRAY.sub(" ", " " + t + " ")).strip()
            if not greek_ok(t):
                greek_dropped += 1
                t = "[Greek text: see the scan]"
                if ps and ps[-1] == t:
                    continue
            lead = False
            ps.append(t)
        if key == "x":
            cur = None
            for p in ps:
                if p.startswith("§§"):
                    h = p[2:]
                    m = re.match(r"^\W*([IVXLCHli1Χι]+)[.,]?\s*E", h)
                    num = None
                    if m:
                        r = m.group(1).replace("Χ", "X").replace("ι", "I").upper().replace("H", "II").replace("1", "I")
                        num = roman_val(r)
                    prev = cur[0] if cur else 0
                    if num is None or not prev < num <= prev + 6:
                        num = prev + 1      # the numbers run 1 to 118: a misread one is the next
                    h = re.sub(r"^\W*([IVXLCHli1Χι]+[.,]?\s*)?", "", h)
                    cur = [num, ["## " + roman(num) + ". " + E2.tidy_head(h)]]
                    excerpt_units.append(cur)
                elif cur:
                    cur[1].append(p)
                else:
                    cur = [0, [p]]
                    excerpt_units.append(cur)
            groups, acc = [], []
            for u in excerpt_units:
                acc.append(u)
                if sum(E2.wc(x[1]) for x in acc) >= 9000:
                    groups.append(acc)
                    acc = []
            if acc:
                if groups and sum(E2.wc(x[1]) for x in acc) < 5000:
                    groups[-1] += acc
                else:
                    groups.append(acc)
            for g in groups:
                a, b = roman(max(1, g[0][0])), roman(g[-1][0])
                ab = a if a == b else f"{a}–{b}"
                body = [p for u in g for p in u[1]]
                chapters.append(dict(id=f"writers-{a.lower()}" + ("" if a == b else f"-{b.lower()}"), en=f"{en}, {ab}", cy=f"{cy}, {ab}", welsh=body, lang="la"))
            continue
        for ens, cys, body, _ in E2.chunk([(en, cy, ps)], lo=6000, hi=12000):
            pid = key + ("-" + re.search(r"\((\d+) of", ens[0]).group(1) if "(" in ens[0] else "")
            chapters.append(dict(id=pid, en=ens[0], cy=cys[0], welsh=body, lang="la"))
    # the two Lives and the inscriptions with the notes are short: join them
    out = []
    for c in chapters:
        if out and c["id"] == "vita2" and out[-1]["id"] == "vita1":
            out[-1].update(id="lives-of-gildas", en="The two Lives of Gildas, by Caradog of Llancarfan and by an unknown author",
                           cy="Dwy Fuchedd Gildas, gan Garadog o Lancarfan a chan awdur anhysbys", welsh=out[-1]["welsh"] + c["welsh"])
            continue
        if out and E2.wc(c["welsh"]) < 4000 and out[-1]["id"].startswith(("vita", "inscr")):
            o = out[-1]
            o["en"], o["cy"] = o["en"] + "; " + E2._low(c["en"]), o["cy"] + "; " + c["cy"]
            o["welsh"] = o["welsh"] + c["welsh"]
            continue
        out.append(c)
    print(DOC, len(out), "parts:", [(c["id"], E2.wc(c["welsh"])) for c in out], "words:", sum(E2.wc(c["welsh"]) for c in out),
          "Greek paragraphs dropped:", greek_dropped)
    json.dump({"chapters": out}, open(os.path.join(OUTDIR, DOC + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def roman(n):
    out = ""
    for v, r in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += r
            n -= v
    return out


RH = re.compile(r"^[\W\d_]*\d+[\W\d_]*\s*(EXCERPTA|EX\.? BEDA|NENNI\w*|HISTORIA BRITONUM|GILD\S* SAPIENTIS|DE EXCIDIO\S* ?\S*|RICARDI CICESTRENSIS"
                r"|DE SITU \S+|VITA\S* \S+ ?\S*|INSCRIPTIONES \S+|DE BRITANNIA|NOT\S* AD \S+)[^\[\]]{0,6}(\[(ANTE|ANNO)[^\]]{0,14}\]?)?[\s\W\d]*",
                re.I)
XHEAD = re.compile(r"^\W*([IVXLCHli1Χι]+[.,]?\s*)?E[Xx]?\s+[A-Z][A-Za-z]")


def djunk(t):
    """make_english2.junk, with Greek letters counted as letters."""
    return E2.junk(re.sub(r"[\u0370-\u03ff\u1f00-\u1fff᾿᾽]", "a", t))
STRAY = re.compile(r"(?<=\s)([_~—|¦•]+|[bcdfghjklmnpqrstvwxz])(?=\s)")


def roman_val(r):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    try:
        n = 0
        for i, ch in enumerate(r):
            x = v[ch]
            n += -x if i + 1 < len(r) and v[r[i + 1]] > x else x
        return n if n > 0 else None
    except KeyError:
        return None


# ----------------------------------------------------------------------------------------------------------------------
# the English books

class Mender(E2.Mender):
    """make_english2's mending, but a word both scans read alike is left as printed."""
    def __init__(self, own, protect):
        super().__init__(own)
        self.protect = protect

    def spell(self, s):
        return re.sub(r"(?<![A-Za-z’'])[a-z][a-z]+(?![A-Za-z’'])",
                      lambda m: m.group(0) if m.group(0) in self.protect else self.fix(m), s)


def eng_build(S, cands):
    E2.BOOKS = E2.BOOKS + [dict(name=b["name"]) for b in ENG] + [dict(name=DOC)]
    E2.CUTS, E2.FIX = CUTS, FIX
    raw, other, protect = {}, {}, set()
    for bk in ENG:
        pages = E2.parse_hocr(os.path.join(S, bk["scans"][0], bk["scans"][0] + "_chocr.html.gz"))
        raw[bk["name"]] = E2.run_on(E2.page_blocks(pages, bk["chapters"][0][0], bk["end"], bk["foot"], bk["body"], bk["rh"], bk["skip"]))
        o = bk["other"]
        pages = E2.parse_hocr(os.path.join(S, bk["scans"][1], bk["scans"][1] + "_chocr.html.gz"))
        other[bk["name"]] = E2.run_on(E2.page_blocks(pages, o["lo"], o["hi"], bk["foot"], o["body"], bk["rh"], ()))
        a = {w.lower() for it in raw[bk["name"]] if it[0] == "para" for w in re.findall(r"[A-Za-z]+", it[1])}
        b = {w.lower() for it in other[bk["name"]] if it[0] == "para" for w in re.findall(r"[A-Za-z]+", it[1])}
        protect |= a & b
    own = [it[1] for v in raw.values() for it in v if it[0] == "para"]
    M = Mender(own, protect)
    errors = []
    for bk in ENG:
        items = E2.vote_scans(raw[bk["name"]], other[bk["name"]], M.known)
        units = []
        for (en, cy, its), h in zip(E2.chapters_of(bk, items), bk["heads"]):
            ps = E2.apply_cuts(bk["name"], E2.fix(bk["name"], ["## " + h] + E2.render(bk, its, M)))
            units.append((en, cy, ps))
        chs, used = [], set()
        for g in E2.chunk(units):
            en, cy = E2.name_group(g)
            pid = E2.slug(g[0][0])
            while pid in used:
                pid += "-2"
            used.add(pid)
            chs.append({"id": pid, "en": en, "cy": cy, "english": g[2]})
        errors += E2.check_cuts(bk["name"])
        json.dump({"chapters": chs}, open(os.path.join(OUTDIR, bk["name"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(bk["name"], len(chs), "parts:", [(c["id"], E2.wc(c["english"])) for c in chs], "words:", sum(E2.wc(c["english"]) for c in chs))
        if cands:
            for c in chs:
                for p in c["english"]:
                    for s_ in EN.sentences(p):
                        if E2.HOSTILE.search(s_) or re.search(r"\b(Geoffrey|Triad|Taliesin|Arthur|Brut|bard)", s_) and \
                                re.search(r"fabl|fabric|fictio|absurd|contempt|forg|impost|false|lying|invent|monk", s_, re.I):
                            print("  CAND", bk["name"], c["id"], "|", s_[:500])
    assert not errors, "\n".join(errors)


# ----------------------------------------------------------------------------------------------------------------------
# what is left out: (book, first words, last words); last words None: to the end of the sentence; "¶": the paragraph

CUTS = [
    # Giles: where he gives the early peoples of Britain and the west the name Celts ("celt")
    (HIS, "It is a theory generally received amongst the learned", None),                       # celt
    (HIS, "“The river Ister,” says this writer", None),                                           # celt
    (HIS, "In another place the same author says", "towards the west.”"),                         # celt
    (HIS, "The only way to Britain was by sea through the straits", None),                        # celt
    (HIS, "The Celtic nations admitted women", None),                                             # celt
    (HIS, "The inhabitantsof Armorica without doubt", None),                                      # celt
    (HIS, "In confirmation of this opinion we have the important fact", "the case with Cornwall also."),   # celt
    # Giles: Geoffrey of Monmouth and Brutus
    (HIS, "This fable appears to derive its origin", None),
    (HIS, "Of this legend it is sufficient to say", "¶"),
    (HIS, "Of these sovereigns, Lud and Leir figure", "first catalogued them."),
    (HIS, ", as related in the fabulous British legend,", ", as related in the fabulous British legend,"),
    (HIS, "This narrative, which was until the sixteenth century", "to adorn the early annals."),
    # Giles: the Druids
    (HIS, " and fanatics", " and fanatics"),
    (HIS, ", which had been the consecrated scenes of the most barbarous superstitions,", ", which had been the consecrated scenes of the most barbarous superstitions,"),
    (HIS, "It had been their practice to sacrifice on the altars", None),
    (HIS, "“All the Gallic nation are much given to superstition", "¶"),
    (HIS, "and more especially, when they deliberate on matters of moment", "long-standing observance."),
    (HIS, "They strike the man destined for sacrifice", "and men together.”"),
    (HIS, ", in the practice and manner of their superstitions", ", in the practice and manner of their superstitions"),
    (HIS, "If we may judge by these examples", None),
    (HIS, "We can hardly doubt that the Roman who suffered", None),
    (HIS, "If the superstition revived afterwards in Britain", None),
    (HIS, "of all the superstitions of the Druids,", "of all the superstitions of the Druids,"),
    # Giles: King Lucius, the Triads, Saint Alban, Germanus, Arthur
    (HIS, "But great suspicion is cast over the whole story", None),
    (HIS, "Of the Welsh versions of this part of our history", "as they were composed many hundred"),
    (HIS, "The speculations of some modern writers are not more reasonable than the fictions of the Triads", None),
    (HIS, "The history of King Lucius has been rendered still more suspicious", None),
    (HIS, "This letter is nothing more than a most audacious and manifest forgery.", None),
    (HIS, "It is unfortunate for the cause of truth", None),
    (HIS, "The preceding account of Saint Alban’s martyrdom bears", None),
    (HIS, "But other doubts arise from the gradual increase which the legend", None),
    (HIS, "Ecclesiastical legends alone, such as those of Germanus", None),
    (HIS, "We cannot but lament the indiscretion", "unworthy of serious attention,"),
    # Betham: Geoffrey of Monmouth, Nennius, Gildas, the Triads and the Welsh writers; the Druids' sacrifices
    (BET, "The j p false statements respecting", None),
    (BET, "Indeed there is nothing against that idea but the contemptible fabrications", None),
    (BET, "even the fables of Geoffrey of Monmouth,", "even the fables of Geoffrey of Monmouth,"),
    (BET, "and all sacrificed to him human victims by fire", "as did the Celtse"),
    (BET, "they either sacrifice men as an oblation", "they spare not the innocent."),
    (BET, "’ For upon his altars, human sacrifices were slain.", None),
    (BET, "The Moloch of the Gauls seem to have been", None),
    (BET, "Allowing this story to be true, it only amounts to this", "¶"),
    (BET, "duction, of some fanciful visionary writer", "¶"),
    (BET, "Polydore Vergil, after speaking in great praise of Gildas", None),
    (BET, "“And, in more recent times, to excuse the Britons", "¶"),
    (BET, "This is severe, but not altogether unjust criticism.", None),
    (BET, "“By this means an importance has been given to them", "¶"),
    (BET, "“Having considered and examined the whole of these writings attentively", None),
    (BET, "Mr. Roberts’ pedigree of Gildas is not worthy of notice", "fictitious genealogy;"),
    (BET, "All that can be said of the attempt is, that the writer wanted", "invented one”"),
    (BET, "That he was one or the other, I believe; and, perhaps, both.”", None),
    (BET, "and it is a matter of no small surprise and astonishment", "which it totally demolishes."),
    (BET, "I will not adduce argument in answer to this unsound logic, further than to observe, that", "I will not adduce argument in answer to this unsound logic, further than to observe, that"),
    (BET, "The whole is evidently a fiction made up", None),
    (BET, "Impressed with an anxious desire, if possible, to discover some solidity", "¶"),
    (BET, "I have great reluctance in troubling the reader with further remarks upon the specious, but unsound, speculations of Mr. Davies, but it might be suppposed I did that gentleman injustice; I, therefore,", "I have great reluctance in troubling the reader with further remarks upon the specious, but unsound, speculations of Mr. Davies, but it might be suppposed I did that gentleman injustice; I, therefore,"),
    (BET, "How contradictory, if not absurd, these sentences appear.", None),
    (BET, "The Welsh triads are modern fictions", None),
    (BET, ", and even a prejudiced", ", and even a prejudiced"),
    (BET, "still does his anxiety to preserve for his country", "bewilder his imagination,"),
    (BET, ", by a species of frivolous and trifling arguments, even below contempt,", ", by a species of frivolous and trifling arguments, even below contempt,"),
    (BET, "; but he did so, evidently, with the apprehension of exciting", "animosity of his countrymen."),
    (HIS, "“But the reader” — if I may be allowed", None),
    (BET, ", but adheres to the fabulous history of Geoffrey", "warmth and tenacity"),
    (BET, ", having its origin in the frauds and forgeries of Geoffrey", "doubting Holy Writ."),
]
FIX = [
    (BET, r"^GEOFFIiEY OF MON MOUTH\.$", ""),
    (HIS, r"A\.D\. 303— 313\.\] LEGEND OF ST\. ALBAN, 2\?5 ", ""),
    (HIS, r"(?<=[a-z]{2})\.(?=[A-Z][a-z])", ". "), (BET, r"(?<=[a-z]{2})\.(?=[A-Z][a-z])", ". "),
]


def main(S):
    cands = "--cands" in sys.argv
    if "--eng-only" not in sys.argv:
        doc_build(S, cands)
    if "--doc-only" not in sys.argv:
        eng_build(S, cands)


if __name__ == "__main__":
    main(sys.argv[1])
