"""The poems of the Welsh poets after 1282, a page for each group of poems (Ifan, 2 December 2026: "All the poems written
by Welsh poets" should be on the site; plan approved the same day, begun 7 December 2026 with the poets of 1350 to 1600).

Each page is one file in src/poets_poems/ (pp_<id>.py) holding a dict P:
  id            the page is text-<id>.html
  poet          the poet's person slug (person-<poet>.html); people: more person slugs
  poetName      e.g. "Iolo Goch"; poetEn, poetCy: the fact-box line, e.g. "Iolo Goch, of Lleweni in the Vale of Clwyd"
  en, cy        page titles; they must hold the poet's name (src/poet_poems.py finds the poet's poems by it)
  date, dateCy  e.g. "Made between 1380 and 1400"
  era           an era id of the texts list ("glyndwr", "tudor" ...)
  sumEn, sumCy  one-sentence summary for the lists
  pic           a picture key ("p:<person>", "g:<gallery id>" ...), as on the other text pages
  kept          (en, cy): where the poems are kept and printed
  guideEn/Cy    the guide: "## heading" lines, paragraphs and "!!POEM1", "!!POEM2" ... where each whole poem goes.
                English and Cymraeg must have the same number of entries. At least 2,200 English words (a 10-minute read).
  poems         list of dict(en, cy titles, welsh=[lines, "" between verses], english=[lines], where=(en, cy) the edition,
                number and pages, url=the scan). The English is my own unless "old": True (an English printed before 1925).
  poems may be [] for a poet whose poems are still in copyright: then give factEn/factCy (the fact-box line) and
                noteEn/noteCy (where the whole poems are), and quote only a few lines of each poem in the guide.
  links         [(page, en, cy)]; refs: reading items like refs.P/refs.B tuples; cites: CITES entries for [[cite:key]]
The Welsh is printed in the spelling of the old edition it comes from, mending only certain scan slips.
"""
import glob
import importlib.util
import os
import re

import welshtexts_full as _FULL
from poembox import full

_MINE = ("The whole poem: the Welsh, then my English translation", "Y gerdd gyfan: y Gymraeg, yna fy nghyfieithiad Saesneg")
_NOTE = ("The Welsh of each poem is printed as it stands in the old edition named under it, in that book’s own spelling, "
         "mending only plain slips of the scan. Unless the box says otherwise, "
         "the English beside the Welsh is my own: plain and close to the words, and in the hardest "
         "lines a careful best reading.",
         "Argreffir Cymraeg pob cerdd fel y mae yn yr hen argraffiad a enwir dani, yn orgraff y llyfr hwnnw, gan drwsio dim "
         "ond gwallau amlwg y sgan. Oni ddywed y blwch yn wahanol, "
         "fy nghyfieithiad i yw’r Saesneg wrth ochr y Gymraeg: plaen ac agos at y geiriau, ac yn y llinellau anoddaf y "
         "darlleniad gorau y gallaf ei roi.")

FIGS, TEXTS, PAGES, REFS, CITES, POEMS, ITEMS, LATER = {}, [], {}, {}, {}, {}, [], []
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "poets_poems")
for _f in sorted(glob.glob(os.path.join(_DIR, "pp_*.py"))):
    _spec = importlib.util.spec_from_file_location(os.path.basename(_f)[:-3], _f)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    p = _mod.P
    _id = p["id"]
    POEMS[_id] = p
    CITES.update(p.get("cites", {}))
    figs = {}
    for n, q in enumerate(p["poems"], 1):
        fig = f"pp-{_id}-{n}"
        kw = {"key": q["key"]} if q.get("key") else ({} if q.get("old") else {"key": _MINE})
        if q.get("labels"):  # a poem written in English: labels/olang name the original's language
            kw["labels"] = tuple(tuple(x) for x in q["labels"])
        if q.get("olang"):
            kw["olang"] = q["olang"]
        FIGS[fig] = full((q["en"], q["cy"]), q["welsh"], q["english"], q["where"], q.get("url", ""), **kw)
        figs[f"!!POEM{n}"] = f"!! {fig}"
    for g in ("guideEn", "guideCy"):
        missing = [k for k in figs if k not in p[g]]
        assert not missing, f"welshtexts_pp: {_id} {g} has no place for {missing}"
    assert len(p["guideEn"]) == len(p["guideCy"]), f"welshtexts_pp: {_id} has different numbers of English and Welsh paragraphs"
    TEXTS.append(dict(id=_id, en=p["en"], cy=p["cy"], date=p["date"], dateCy=p["dateCy"], era=p.get("era", "glyndwr"),
                      sumEn=p["sumEn"], sumCy=p["sumCy"], kept=p["kept"], pic=p["pic"]))
    if p.get("button"):   # a page whose boxes are parts of one poem says so (outside audit, 28 Dec 2026, J84)
        _FULL.BUTTON[_id] = tuple(p["button"])
    nl = sum(1 for q in p["poems"] for x in q["welsh"] if x and not re.fullmatch(r"[IVXLC]+\.?", x.strip()))   # part numbers are not lines (outside audit, 28 Dec 2026, J229)
    _eng = bool(p["poems"]) and all(q.get("olang") == "en" for q in p["poems"])
    if p["poems"]:
        pen = [f"|| Poet | {p['poetEn']}", f"|| Poems | {len(p['poems'])} poems, {nl} lines in {"English" if _eng else "Welsh"}"]
        pcy = [f"|| Bardd | {p['poetCy']}", f"|| Cerddi | {len(p['poems'])} o gerddi, {nl} o linellau yn {"Saesneg" if _eng else "Gymraeg"}"]
        if p.get("whatEn"):   # "Three parts of Yr Arwr and Y Gwahodd" instead of "4 poems"
            pen[1], pcy[1] = f"|| Poems | {p['whatEn']}, {nl} lines in Welsh", f"|| Cerddi | {p['whatCy']}, {nl} o linellau yn Gymraeg"
    else:  # poems still in copyright: guide and short quotes only, the whole poems linked (noteEn/noteCy say where)
        pen = [f"|| Poet | {p['poetEn']}", f"|| Poems | {p['factEn']}"]
        pcy = [f"|| Bardd | {p['poetCy']}", f"|| Cerddi | {p['factCy']}"]
    note = (p.get("noteEn", _NOTE[0]), p.get("noteCy", _NOTE[1]))
    PAGES[_id] = dict(pEn=pen + [figs.get(x, x) for x in p["guideEn"]] + ["## The text on this page", note[0]],
                      pCy=pcy + [figs.get(x, x) for x in p["guideCy"]] + ["## Y testun ar y dudalen hon", note[1]],
                      people=[p["poet"]] + p.get("people", []),
                      links=[(f"person-{p['poet']}.html", p["poetName"], p["poetName"])] + p.get("links", []))
    REFS[f"text-{_id}"] = dict(dwb=[p["poet"]] + p.get("dwb", []), items=p.get("refs", []))
    (ITEMS if p.get("era", "glyndwr") in ("glyndwr", "tudor") else LATER).append((p["en"], p["cy"], f"text-{_id}"))


# Check for the three Guto’r Glyn pages (audit of 16 Dec 2026): six whole poems each, Welsh and English line for line,
# no stray line breaks, a permission note, and none of the old "short quotes only" wording left over.
_GG_PAGES = {"guto-r-glyn-soldiers-raglan": ["001", "003", "019", "021", "024", "029"],
             "guto-r-glyn-valle-crucis": ["110", "112", "116", "117", "118", "119"],
             "guto-r-glyn-oswestry-powys": ["102", "096", "086", "094", "078", "044"]}
_GG_OLD = ["at most four lines", "no whole poems", "poems=[]", "only short quotations", "only a few lines",
           "quoted in part here", "whole poems will be added", "dyfyniadau byrion yn unig", "pedair llinell"]


def _check_guto():
    bad = []
    for _id, nums in _GG_PAGES.items():
        p = POEMS.get(_id)
        if not p:
            bad.append(f"{_id}: missing"); continue
        got = [q["url"][-3:] for q in p["poems"]]
        if got != nums:
            bad.append(f"{_id}: poems {got}, expected {nums}")
        for q in p["poems"]:
            w, e = q["welsh"], q["english"]
            if [x == "" for x in w] != [x == "" for x in e]:
                bad.append(f"{_id} {q['url'][-3:]}: Welsh and English lines or verse breaks differ")
            if any("\n" in x for x in w + e):
                bad.append(f"{_id} {q['url'][-3:]}: a line holds a line break")
            if "gutorglyn.net/gutorglyn/poem/?poem-selection=" not in q["url"]:
                bad.append(f"{_id}: poem link is not the edition's poem page")
        for n in range(1, len(nums) + 1):
            for g in ("guideEn", "guideCy"):
                if sum(x == f"!!POEM{n}" for x in p[g]) != 1:
                    bad.append(f"{_id}: !!POEM{n} not once in {g}")
        text = open(os.path.join(_DIR, f"pp_{_id}.py"), encoding="utf-8").read()
        if "GG-2026-12-10" not in text:
            bad.append(f"{_id}: permission note (GG-2026-12-10) missing")
        for o in _GG_OLD:
            if o in text:
                bad.append(f"{_id}: old wording '{o}' left")
    if bad:
        raise SystemExit("Guto’r Glyn pages check failed:\n  " + "\n  ".join(bad))


_check_guto()
