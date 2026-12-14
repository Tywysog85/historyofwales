"""George Borrow, Wild Wales: Its People, Language and Scenery (London: John Murray, 1862), for the library
(englishOnly=True in src/library.py, id borrow-wild-wales).

    python3 tools/library/make_wild_wales.py <pg648.txt>

<pg648.txt> is Project Gutenberg eBook 648 (https://www.gutenberg.org/cache/epub/648/pg648.txt), a clean text of the
Murray edition of 1901 (reprinted 1907), which was collated with the first edition of 1862 so that the spelling is
Borrow's own. Writes src/library_texts/borrow-wild-wales.json.

Kept: Borrow's Introductory, his 109 chapters (with the list of contents he set at the head of each) and his closing
essay "Cumro and Cumraeg" with its list of Welsh and Sanscrit words. Left out: the Gutenberg header and footer, the
title page, the list of illustrations, the [Picture] notes, the footnotes and their marks ({12}). Old spelling and
Borrow's Cymraeg stand as printed. The chapters are joined, at chapter breaks, into parts of about 7,000-12,000 words
(make_english2.chunk), each named by its chapters and the road it covers (PLACES).
Where Borrow says something unkind of the Cymry or of a Welsh figure, the passage is left out and "…" marks the gap
(`CUTS`: first words and last words; the script stops if one no longer matches).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_english2 as E2                        # noqa: E402

OUT = os.path.join(E2.OUTDIR, "borrow-wild-wales.json")

# passages left out (unkind words of the Cymry or of a Welsh figure): (first words, last words)
CUTS = [
    ("The Welsh are afraid lest an Englishman", "their very children sympathise with them."),        # ch. XLIX, Bala
    ("He was small of stature and deformed in person", "possessed of great strength."),               # ch. LXXIX, Dafydd Gam
    ("the crooked little Welshman", "the crooked little Welshman"),                                   # ch. LXXIX
    ("Harkee, man with the broken hat,", "your lies and rogueries."),                                 # ch. LXXX
    ("Though holding offices of trust and emolument", "ravaging the English borders."),               # ch. XCVII, Griffith ap Nicholas
]
USED = set()

# the road each part covers, by its first chapter (English, Cymraeg); filled after a first run
PLACES = {
    "Introductory": ("Norfolk to Wrexham", "Norfolk i Wrecsam"),
    "Chapter VI": ("Llangollen and the Berwyn", "Llangollen a’r Berwyn"),
    "Chapter XI": ("Llangollen to Ruthin", "Llangollen i Ruthun"),
    "Chapter XVI": ("Around Llangollen", "O Amgylch Llangollen"),
    "Chapter XIX": ("The Ceiriog Valley and Llangollen Fair", "Dyffryn Ceiriog a Ffair Llangollen"),
    "Chapter XXIII": ("Corwen to Cerrigydrudion", "Corwen i Gerrigydrudion"),
    "Chapter XXVI": ("Capel Curig, Bangor and Yr Wyddfa", "Capel Curig, Bangor a’r Wyddfa"),
    "Chapter XXXI": ("Anglesey", "Môn"),
    "Chapter XXXVII": ("Anglesey to Holyhead", "Môn i Gaergybi"),
    "Chapter XLII": ("Holyhead to Beddgelert", "Caergybi i Feddgelert"),
    "Chapter XLVII": ("Ffestiniog, Bala and Llangollen", "Ffestiniog, y Bala a Llangollen"),
    "Chapter LII": ("Chirk and Llangollen", "Y Waun a Llangollen"),
    "Chapter LVIII": ("Twm o’r Nant and the Road to Wrexham", "Twm o’r Nant a’r Ffordd i Wrecsam"),
    "Chapter LXIII": ("Llanrhaeadr and Sycharth", "Llanrhaeadr a Sycharth"),
    "Chapter LXX": ("Pistyll Rhaeadr, Bala and Mallwyd", "Pistyll Rhaeadr, y Bala a Mallwyd"),
    "Chapter LXXVI": ("Mallwyd, Machynlleth and the Mines", "Mallwyd, Machynlleth a’r Gweithfeydd Mwyn"),
    "Chapter LXXXII": ("Devil’s Bridge", "Pontarfynach"),
    "Chapter LXXXVI": ("Plynlimon and Strata Florida", "Pumlumon ac Ystrad Fflur"),
    "Chapter XCII": ("Tregaron and Llanddewi Brefi", "Tregaron a Llanddewi Brefi"),
    "Chapter XCV": ("Lampeter to Llandovery", "Llanbedr Pont Steffan i Lanymddyfri"),
    "Chapter XCVIII": ("Llandovery to Swansea and Neath", "Llanymddyfri i Abertawe a Chastell-nedd"),
    "Chapter CIII": ("Neath, Merthyr and Caerphilly", "Castell-nedd, Merthyr a Chaerffili"),
    "Chapter CVIII": ("Newport and Chepstow", "Casnewydd a Chas-gwent"),
}


def paras(lines):
    out, cur = [], []
    for ln in lines:
        if ln.strip():
            cur.append(ln.rstrip())
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def tidy(s):
    s = re.sub(r"\s*\{\d+\}", "", s)
    s = s.replace("_", "").replace("--", "—")
    return re.sub(r"\s+", " ", s).strip()


def render(par):
    if len(par) > 1 and all(l.startswith("  ") for l in par):
        return "\n".join(tidy(l) for l in par)
    if len(par) == 1 and par[0].startswith("    "):
        return tidy(par[0])
    return tidy(" ".join(l.strip() for l in par))


def table_row(par, col=36):
    left = tidy(" ".join(l[:col] for l in par))
    right = tidy(" ".join(l[col:] for l in par))
    return f"{left} — {right}" if right else left


def cut(ps):
    out = []
    for p in ps:
        for a, z in CUTS:
            if a in p:
                i = p.index(a)
                j = p.index(z, i) + len(z)
                p = (p[:i].rstrip() + " … " + p[j:].lstrip()).strip().replace("… ”", "…”")
                USED.add(a)
        if p and p != "…":
            out.append(p)
    return out


def units_of(path):
    L = open(path, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(L) if l.strip() == "INTRODUCTORY")
    i1 = next(i for i, l in enumerate(L) if l.strip() == "THE END")
    units = [["Introductory", "Rhagarweiniad", ["## Introductory"]]]
    table = expect = False
    for par in paras(L[i0 + 1:i1]):
        first = par[0].strip()
        if first.startswith("[Picture") or first.startswith("* * *"):
            continue
        m = re.match(r"^CHAPTER ([IVXLC]+)$", first)
        if m:
            units.append([f"Chapter {m.group(1)}", f"Pennod {m.group(1)}", [f"## Chapter {m.group(1)}"]])
            expect = True
            continue
        if first == "CUMRO AND CUMRAEG.":
            units.append(["Cumro and Cumraeg", "Cumro a Chumraeg", ["## Cumro and Cumraeg"]])
            continue
        if expect:            # the chapter's own list of contents
            units[-1][2].append(tidy(" ".join(l.strip() for l in par)))
            expect = False
            continue
        if re.match(r"^\s+WELSH\s+SANSCRIT$", par[0]):
            table = True
            units[-1][2].append("Welsh — Sanscrit")
            continue
        if table and first.startswith("In the above list"):
            table = False
        units[-1][2].append(table_row(par) if table else render(par))
    return [(en, cy, cut(ps)) for en, cy, ps in units]


def main(path):
    units = units_of(path)
    left = [a for a, z in CUTS if a not in USED]
    if left:
        sys.exit(f"CUTS that no longer match: {left}")
    chs, used = [], set()
    for g in E2.chunk(units):
        ens, cys = g[0], g[1]
        nums = [e.split()[1] for e in ens if e.startswith("Chapter ")]
        first, last = (nums[0], nums[-1]) if nums else (None, None)
        if ens[0] == "Introductory":
            en, cy = f"Introductory and Chapters I–{last}", f"Rhagarweiniad a Phenodau I–{last}"
        elif ens[-1] == "Cumro and Cumraeg":
            en, cy = f"Chapters {first}–{last} and Cumro and Cumraeg", f"Penodau {first}–{last} a Chumro a Chumraeg"
        elif first == last:
            en, cy = f"Chapter {first}", f"Pennod {first}"
        else:
            en, cy = f"Chapters {first}–{last}", f"Penodau {first}–{last}"
        key = ens[0]
        if key in PLACES:
            en, cy = f"{en}: {PLACES[key][0]}", f"{cy}: {PLACES[key][1]}"
        pid = E2.slug(ens[0] if ens[0] != "Introductory" else "introductory")
        if first and ens[0] != "Introductory":
            pid = "chapters-" + first.lower()
        while pid in used:
            pid += "-2"
        used.add(pid)
        chs.append({"id": pid, "en": en, "cy": cy, "english": g[2]})
    json.dump({"chapters": chs}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("borrow-wild-wales", len(chs), "parts:", [(c["en"], E2.wc(c["english"])) for c in chs],
          "words:", sum(E2.wc(c["english"]) for c in chs))


if __name__ == "__main__":
    main(sys.argv[1])
