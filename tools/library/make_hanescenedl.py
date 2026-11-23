"""Hanes Cenedl y Cymry (Owen Jones, Meudwy Môn, 1861) for the library: src/library_texts/hanes-cenedl-y-cymry.json
(welshOnly=True in src/library.py).

Usage: python3 tools/library/make_hanescenedl.py <hanescenedlycymr00jone_chocr.html.gz>

Owen Jones gave these fifteen lectures (darlithiau) to the Welsh of Manchester; H. Humphreys of Caernarfon printed
them in 1861 (W. Edwards, Pwllheli). The whole book is printed here in its own Welsh: the address to the reader and
the fifteen lectures, one "## " heading each; the contents list, page heads, part marks (Rhif. I.) and footnotes are
left out. The scan's hOCR (a box for every letter, `chocr_lines.py`) shows where each line stands: a line set in from
the margin opens a paragraph, a short centred line is verse, and below a wide gap at the foot of a page come the
footnotes. Slips are mended by rule and word by word against the library's Welsh (`make_cymrufu.Mender`), keeping the
spelling of 1861. Long lectures are cut in two at a paragraph near the middle, short ones go two to a part (`PARTS`).
Where the book speaks ill of a figure of Welsh history, the words are left out and "…" marks the gap (`CUTS`).
"""
import collections, glob, json, math, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import chocr_lines                      # noqa: E402
import make_cymrufu as CF               # noqa: E402

OUT = os.path.join(ROOT, "src", "library_texts", "hanes-cenedl-y-cymry.json")
MINE = ("hanes-cenedl-y-cymry.json", "seren-foreu.json")

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV"]
TITLES = [
    "Bonedd cenedl y Cymry, a’u gwladychiad yn Mrydain",
    "Crefydd y Cymry cyn dygiad Cristionogaeth i’w plith",
    "Goresgyniad Ynys Prydain gan y Rhufeiniaid",
    "Dygiad Cristionogaeth i Frydain",
    "Helynt wladol y Cymry o ymadawiad y Rhufeiniaid a’r Ynys, hyd farwolaeth Cadwaladr frenin",
    "Llygriad yr Eglwys Gymreig gan Babyddiaeth",
    "Helyntion gwladol y Cymry dan eu tywysogion, hyd farwolaeth Gruffudd ab Cynan",
    "Helyntion gwladol y Cymry dan eu tywysogion, o farwolaeth Gruffudd ab Cynan hyd uniad y dywysogaeth dan goron Lloegr",
    "Owain Glyndwr a’i amserau",
    "Toriad gwawr Protestaniaeth ar Gymru",
    "Daniel Rowlands, a’r Diwygiad Methodistaidd",
    "Charles y Bala a’i amserau",
    "Ansawdd bresenol crefydd, moesau, ac addysg yn mysg y Cymry",
    "Yr Eglwys Sefydledig ac Annghydffurfiaeth yn Nghymru",
    "Enwogion o Gymry a ragorasant mewn amryfal ganghenau o wyddonaeth",
]
SHORT_EN = ["The descent of the Cymry", "The old religion of the Cymry", "The Roman conquest", "Christianity comes to Britain",
            "From the Romans to Cadwaladr", "The Welsh Church and Rome", "The princes, to Gruffudd ap Cynan",
            "The princes, from Gruffudd ap Cynan to 1282", "Owain Glyndŵr and his times", "The dawn of the Reformation",
            "Daniel Rowland and the Methodist Revival", "Thomas Charles of Bala", "Religion, morals and learning",
            "The Established Church and Nonconformity", "Famous Welshmen of learning"]
SHORT_CY = ["Bonedd y Cymry", "Hen grefydd y Cymry", "Goresgyniad y Rhufeiniaid", "Dyfod Cristnogaeth i Brydain",
            "O’r Rhufeiniaid hyd Gadwaladr", "Yr Eglwys Gymreig a Rhufain", "Y tywysogion, hyd Ruffudd ap Cynan",
            "Y tywysogion, o Ruffudd ap Cynan hyd 1282", "Owain Glyndŵr a’i amserau", "Gwawr y Diwygiad Protestannaidd",
            "Daniel Rowland a’r Diwygiad Methodistaidd", "Thomas Charles o’r Bala", "Crefydd, moesau ac addysg",
            "Yr Eglwys Sefydledig ac Anghydffurfiaeth", "Enwogion dysg Cymru"]

# parts: (part id, lectures (1-based), half: None for whole, 1 or 2 for a half of one long lecture)
PARTS = None   # filled by plan() from the word counts

# Words that speak ill of figures of Welsh history are left out (EDITORIAL.md); "…" marks the gap.
# Each is (regex on one paragraph, what takes its place: "…", or None to leave the whole paragraph out); all must match.
CUTS = [
    # Arthur called a figure of fable (Lecture II) and the monks' "lying tales" of him (Lecture V)
    (r"Am y cyntaf, hysbys yw, y cyfarfyddir.*?ac yn y Trioedd\. ", "… "),
    (r"gan fod myneich y canoloesoedd wedi \w+ penfyrau o \w+ celwyddog,.*?o’r bron\.", "…"),
    (r"Ond nid ei wir hanes, eithr y ffugchwedlau am dano, a daenid felly drwy yr holl wledydd: ac yn y rhai hyny", "…"),
    # the Druids and human sacrifice (Lecture II)
    (r"; ac weithiau offryment aberthau dynol.*?a chyrhaedd dedwyddwch\.", "; …"),
    (r"Meddylia ereill mai ar.{0,200}?ebyrth dynol; ", "… "),
    (r"Ond yn ansawdd lygredig y meddwl dynol.*?”", "…”"),
    # Caswallawn, Afarwy, Gwrtheyrn and Medrawd called traitors and worse (Lecture III)
    (r"Dywedir ddarfod i Caswallon ladd ei frawd Lludd.*?ail gadgyrchiad Caisar\.", "…"),
    (r"; ac oni buasai bod ei ymddygiadau blaenorol.*?Caisar\.", "…"),
    (r"Afarwy o herwydd hyn, a elwir yn y Trioedd.*?Arthur\.”", "…"),
    # Aregwedd Foeddawg (Cartimandua), queen of the Brigantes
    (r", yr hwn a fradychai Gaswallon i Iwl Caisar", "…"),
    (r": pa berthynas bynag a allasai hanfodi.*?Fenusius\.", "…"),
    (r"^Pa beth a dueddai y fenyw ysgeler hon", None),
    # Morgan (Pelagius) (Lectures IV and VI)
    (r"yn blino eglwysi cred a’i athrawiaethau cyfeiliornus, a diau iddo wneuthur llawer o niwaid i wir grefydd mewn rhai parthau o Gymru", "…"),
    (r"achos hud a thwyllfarn un o’n gwlad ein hunain, .{0,60}?Morgan,", "…"),
    # Gwrtheyrn (Lectures V and VI)
    (r"yr oedd tegwch ac ystrywiau Rowenna wedi cyffroi ei drachwant.*?amryw blant;", "…;"),
    (r", y rhai yn nghyda’u mam a ddiystyrasid mor ddigywilydd", "…"),
    (r", gan ofni ei gysgod ei hun", "…"),
    (r"a’r Gwrtheyrn hwnw a wnaeth frad a chynllwyn, a lladd Cysteint, ag", "…"),
    (r"^452\.—Gwrtheyrn Gwrtheneu a ysgares", None),
    # Gwenhwyfar in a Triad
    (r"ac a dynes Wenhwyfar.{0,40}?anniweirdeb a hi;", "…;"),
    # Geoffrey of Monmouth's "monkish dreams"
    (r"Un o freuddwydion mynachaidd Sieffrey.*?flyneddoedd\.", "…"),
    # Cadwaladr (Lecture VII)
    (r"Y mae lle cryf i feddwl fod Cadwaladr o dymher a thuedd dra ofergoelus[^.]*\.", "…"),
    (r"ac yn adnabyddus hefyd o wendid meddwl Cadwaladr,", "…"),
    # Iago ab Idwal and Hywel ab Ieuaf
    (r", yr hwn, ond odid, a gefnogasai Iago yn ei ymddygiad ysgeler tuag at \w+", "…"),
    (r", ac i ddial creulondeb annaturiol Hywel ar rai o’i hiliogaeth", "…"),
    (r"^Mae yn ymddangos mai un prif reswm am weithred ysgeler Hywel", None),
    # Madog Min, bishop of Bangor
    (r", trwy frad a thwyll Madawc.*$", "…"),
    # the Welsh princes (Lecture VIII)
    (r"Yr oedd y Cymry yn greulawn yn yr attreisiau hyn; ond ", "… "),
    (r"Yr ymddygiad yma o eiddo Rhys.*?yn yr oes hono: ", "… "),
    (r"yr oedd rhyw ysfa felldigedig o drachwant a chenfigen yn gyru eu penaethiaid benben a’u gilydd: ", "… "),
    (r", a thrachwantu yr orsedd iddo ei hunan", "…"),
    (r", trwy ei fod wedi troi yn ffals i’w genedl, a \w+ at y brenin", "…"),
    (r" ar y bradwr hwnw", " …"),
    (r"^Y Cymry bradychus y cyfeiriai Llewelyn atynt", None),
    (r"(?<=bendefigion Cymreig) bradwrus", " …"),
    # Hywel Sele and Dafydd Gam (Lecture IX)
    (r"Hywel ar hyny a dynai yn ei fwa;.*$", "…"),
    (r"Ond yr oedd yn eu mysg un bradwr.*$", "…"),
    # Owain Tudur's kinsmen
    (r", ond yn dra amddifaid o ddysgeidiaeth.*$", "…"),
    # the poets named as witnesses against the morals of the nation (Lecture XIII)
    (r", fel y gellid profi o gyfansoddiadau ein beirdd, o Dafydd ab Gwilym hyd \w+ Ddu o Fon; ac", "…;"),
]
NOT_NOTES = {141}      # a verse line whose opening quote the scan read as a note mark

# words put right by hand (the scan's slips this book makes often)
MANUAL = {"lie": "lle", "Lie": "Lle", "Ian": "lan", "lien": "hen", "Hall": "llall", "oil": "oll", "Oil": "Oll", "Iwyddo": "llwyddo",
          "Iwyddodd": "llwyddodd", "Iwyddiant": "llwyddiant", "Iawer": "llawer", "Ie": "lle", "lioll": "holl", "laf": "1af"}


def lexicon():
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        if os.path.basename(f) in MINE:
            continue
        for ch in json.load(open(f, encoding="utf-8"))["chapters"]:
            if ch.get("lang") != "la":
                for p in ch.get("welsh", []):
                    c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p))
    return c


HEAD_RE = re.compile(r"^[DMB][AR]?[RK]?L?IT[HI]+\s+([IVXLl1]+)\.?\s*$")


def is_heading(t):
    t = t.strip()
    if re.match(r"^(DARLITH|DAKLITH|MRLITII|DARLITII)\s+[IVXLl1]+", t) and len(t) < 20:
        return True
    return False


def classify(L):
    """Drop page heads, part marks and footnotes; return the body lines in order as dicts."""
    pages = collections.defaultdict(list)
    for l in L:
        pages[l[0]].append(l)
    start = next(l[0] for l in L if re.search(r"AT\s+Y\s+DARLLENYDD", l[8]))
    end = next(l[0] for l in L if "MYNEGAI" in l[8])
    out, notes = [], []
    for p in sorted(pages):
        if p < start or p > end:
            continue
        ls = [l for l in pages[p] if l[8].strip()]
        if p == end:
            ls = ls[:next(i for i, l in enumerate(ls) if "MYNEGAI" in l[8])]
        # page head: the first line, in small capitals or a page number
        while ls and (CF.is_head_line(ls[0][8]) or re.search(r"DARLITHIAU\s+A|HAN[EB]S\s+[YT]\s+CYM", ls[0][8])) and not is_heading(ls[0][8]) \
                and not re.search(r"DARLLENYDD", ls[0][8]):
            ls = ls[1:]
        if not ls:
            continue
        # part marks at the foot: "Rhif. I.", a lone letter or figure
        while ls and (re.match(r"^\W*Rhif\b", ls[-1][8]) or len(re.sub(r"\W", "", ls[-1][8])) <= 2):
            ls = ls[:-1]
        # footnotes: below a gap at least half again the usual line spacing, opening with a note mark
        gaps = [b[3] - a[3] for a, b in zip(ls, ls[1:]) if 0 < b[3] - a[3] < 120]
        step = statistics.median(gaps) if gaps else 55
        cut = None
        for i in range(2, len(ls)):
            g = ls[i][3] - ls[i - 1][3]
            t = ls[i][8]
            # the note mark is printed high, so chocr_lines has dropped it and left the space after it
            if p not in NOT_NOTES and g > 1.6 * step and ls[i][3] > 1200 and re.match(r"^\s+\S|^[*†‡§¶|%]\s*\S|^[ft+]\s+[A-Z\"]", t) and not is_heading(t):
                cut = i
                break
        if cut is not None:
            notes.append((p, [l[8] for l in ls[cut:]]))
            ls = ls[:cut]
        out.append((p, ls))
    return out, notes


def paragraphs(pages):
    """Body lines -> items: ('head', n) or ('p', text) or ('v', lines)."""
    items, cur, kind = [], [], None
    lect = 0
    skip_title = False

    def flush():
        nonlocal cur, kind
        if cur:
            items.append((kind, cur))
        cur, kind = [], None

    for p, ls in pages:
        wide = [l for l in ls if l[4] - l[2] > 900]
        left = statistics.median(l[2] for l in wide) if wide else min(l[2] for l in ls)
        right = statistics.median(l[4] for l in wide) if wide else max(l[4] for l in ls)
        W = right - left
        prev_y = None
        for l in ls:
            t = re.sub(r"\s+", " ", l[8]).strip()
            gap = (l[3] - prev_y) if prev_y is not None else 0
            prev_y = l[3]
            if is_heading(t):
                flush()
                lect += 1
                items.append(("head", lect))
                skip_title = True
                continue
            if skip_title:
                if CF.is_caps(t) or len(re.sub(r"[^a-z]", "", t)) < 3:
                    continue
                skip_title = False
            if re.match(r"^AT\s+Y\s+DARLLENYDD", t):
                items.append(("head", 0))
                continue
            if re.match(r"^DARLIT\w*\s*$|^AR\s*$|^HANES\s+Y\s+CYMRY\.?$", t):
                continue
            x0, x1 = l[2] - left, right - l[4]
            verse = x0 > 0.15 * W and x1 > 0.08 * W
            if verse:
                if kind != "v" or gap > 75:
                    flush()
                    kind = "v"
                cur.append(t)
                continue
            if kind == "v":
                flush()
            indent = 20 < x0 <= 0.15 * W
            if indent or kind is None:
                flush()
                kind = "p"
            cur.append(t)
            if x1 > 0.1 * W and re.search(r"[.!?:;\"”']\s*$", t):
                flush()
    flush()
    return items


def join(ls):
    s = ""
    for l in ls:
        if s.endswith("-") and not s.endswith("--") and re.match(r"[a-zŵŷâêîôûäëïöüá-ÿ]", l):
            s = s[:-1] + l
        elif s.endswith(("—", "-—")):
            s += l
        else:
            s = (s + " " + l) if s else l
    return s


class BookMender(CF.Mender):
    def _fix(self, w):
        if w in MANUAL:
            return MANUAL[w]
        w2 = re.sub(r"(?<=[a-z])tb(?=[aeiouwy])", "th", w)
        w2 = re.sub(r"(?<=[a-z])cb(?=[aeiouwy])", "ch", w2)
        w2 = re.sub(r"^Tb(?=[aeiouwy])", "Th", re.sub(r"vv", "w", w2))
        if w2 != w:
            return self.fix(w2)
        lw = w.lower()
        # a capital I read for ll at the head of a word (Iwyddo, Iawer)
        if w[:1] == "I" and len(w) > 3 and w[1:].islower() and self.f(lw) < 2 and self.f("ll" + lw[1:]) >= 6:
            return "ll" + lw[1:]
        return super()._fix(w)


def build(path):
    L = chocr_lines.lines(path)
    pages, notes = classify(L)
    items = paragraphs(pages)
    ext = lexicon()
    tokens = [CF.sure(w) for k, v in items if k != "head" for x in v for w in re.findall(r"[^\W\d_]+", x)]
    m = BookMender(tokens, ext)
    lect, out = None, collections.OrderedDict()
    for k, v in items:
        if k == "head":
            lect = v
            out[lect] = []
            continue
        if k == "p":
            j = join(v)
            if re.match(r"^([*†‡]|[tf+] [A-Z])", j):      # a footnote the page rule missed
                notes.append((None, [j]))
                continue
            q = CF.tidy(CF.mend_text(re.sub(r"^§", "g", j), m))
        else:
            q = "\n".join(CF.tidy(CF.mend_text(x, m)) for x in v)
        q = q.replace("“ ", "“").replace(" ”", "”")
        if q and lect is None:
            print("before the first heading:", q[:80])
        elif q:
            out[lect].append(q)
    return out, notes, m


def cut(s, used):
    for i, (c, r) in enumerate(CUTS):
        if re.search(c, s):
            used.add(i)
            if r is None:
                return None
            s = re.sub(c, r, s)
    return re.sub(r"…\.", "…", re.sub(r"…\s*…", "…", s))


def words(pars):
    return sum(len(x.split()) for x in pars if not x.startswith("## "))


def pieces(pars, k):
    """Cut a lecture into k parts of near equal words, at prose paragraphs."""
    total, acc, out, cur = words(pars), 0, [], []
    for x in pars:
        cur.append(x)
        acc += len(x.split())
        if len(out) < k - 1 and acc >= total * (len(out) + 1) / k and "\n" not in x and len(x) > 200:
            out.append(cur)
            cur = []
    return out + [cur]


def main(path):
    lects, notes, m = build(path)
    assert list(lects) == list(range(16)), list(lects)
    used = set()
    for k in lects:
        lects[k] = [y for y in (cut(x, used) for x in lects[k]) if y is not None]
    assert used == set(range(len(CUTS))), [CUTS[i][0] for i in set(range(len(CUTS))) - used]
    chapters = []
    pending = []          # short lectures wait to be joined to the next
    for k in range(1, 16):
        pars = ["## Darlith " + ROMAN[k - 1] + ": " + TITLES[k - 1]] + lects[k]
        if k == 1:
            pars = ["## At y Darllenydd"] + lects[0] + pars
        n = words(pars)
        if n > 13500:
            ps = pieces(pars, math.ceil(n / 12500))
            for j, part in enumerate(ps, 1):
                if j > 1:
                    part = ["## Darlith " + ROMAN[k - 1] + " (parhad)"] + part
                chapters.append(dict(id=f"darlith-{k}-{j}", en=f"Lecture {ROMAN[k - 1]}, part {j}: {SHORT_EN[k - 1]}",
                                     cy=f"Darlith {ROMAN[k - 1]}, rhan {j}: {SHORT_CY[k - 1]}", welsh=part, n=[k]))
        elif n < 6500 and k < 14:
            pending.append((k, pars))
            continue
        else:
            ks = [x for x, _ in pending] + [k]
            allp = [x for _, ps in pending for x in ps] + pars
            pending = []
            if len(ks) == 1:
                chapters.append(dict(id=f"darlith-{k}", en=f"Lecture {ROMAN[k - 1]}: {SHORT_EN[k - 1]}",
                                     cy=f"Darlith {ROMAN[k - 1]}: {SHORT_CY[k - 1]}", welsh=allp, n=ks))
            else:
                chapters.append(dict(id=f"darlith-{ks[0]}-{ks[-1]}", en=f"Lectures {ROMAN[ks[0] - 1]}–{ROMAN[ks[-1] - 1]}: " + "; ".join(SHORT_EN[x - 1] for x in ks),
                                     cy=f"Darlithiau {ROMAN[ks[0] - 1]}–{ROMAN[ks[-1] - 1]}: " + "; ".join(SHORT_CY[x - 1] for x in ks), welsh=allp, n=ks))
    assert not pending
    for c in chapters:
        ks = c.pop("n")
        en = "; ".join(SHORT_EN[x - 1] for x in ks)
        cy = "; ".join(SHORT_CY[x - 1] for x in ks)
        c["sumEn"] = f"{en}: from Hanes Cenedl y Cymry, Owen Jones’s fifteen lectures on the history of the Welsh nation (1861), in its own Welsh."
        c["sumCy"] = f"{cy}: o Hanes Cenedl y Cymry, pymtheg darlith Owen Jones ar hanes cenedl y Cymry (1861), yn ei Gymraeg ei hun."
        if c["id"] in ALSO:
            c["also"] = ALSO[c["id"]]
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total = 0
    for c in chapters:
        n = words(c["welsh"])
        total += n
        print(c["id"], n, "|", c["en"])
    print("total", total, "parts", len(chapters))
    if os.environ.get("NOTES"):
        for p, ls in notes:
            print("NOTE", p, " / ".join(ls)[:160])
    if os.environ.get("DEBUG"):
        ch = collections.Counter()
        for w, v in m.cache.items():
            if v != w:
                ch[(w, v)] = m.own[w.lower()]
        for (w, v), n in ch.most_common(int(os.environ["DEBUG"])):
            print(n, w, "->", v)


# history pages of the site that each part tells of: they get a "Read it in full" button to the part
ALSO = {"darlith-1": ["era-britons.html"], "darlith-2": ["story-druids.html"], "darlith-3-1": ["era-roman.html", "story-caradog.html"],
        "darlith-4": ["story-christianity.html", "story-lucius.html"], "darlith-5-1": ["era-saints.html", "story-arthur.html"],
        "darlith-7-1": ["era-kings.html", "person-rhodri-mawr.html", "person-hywel-dda.html"], "darlith-7-2": ["person-gruffudd-ap-cynan.html"],
        "darlith-8-1": ["era-medieval.html", "person-owain-gwynedd.html"], "darlith-8-3": ["person-llywelyn-ap-gruffudd.html"],
        "darlith-9-1": ["era-glyndwr.html", "story-glyndwr.html"], "darlith-10": ["era-tudor.html"],
        "darlith-11": ["event-the-methodist-revival.html", "person-daniel-rowland.html"], "darlith-12": ["person-thomas-charles.html"]}

if __name__ == "__main__":
    main(sys.argv[1])
