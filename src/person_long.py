"""Fuller person pages (Ifan, 15 November 2026: "I'd like all pages expanded"), the way the timeline events were.

Each age has its own file, person_long_<age>.py, holding:

  LONG[person id, as in data.py] = dict(
      en=[...], cy=[...],        the text, in the long-read codes: "## heading", "> quote | source", "|| left | right",
                                  "!! key" for a picture, [[cite:key]] after a full stop (src/cites.py)
      figs={key: (Commons file, maker, licence, licence link, caption EN, caption CY, width, height)},   optional
      refs=[reading-list items in the src/refs.py format],   the "Further reading and references" at the foot
      dwb=[person ids])          optional: Dictionary of Welsh Biography links in the reading list
  CITES = {key: dict(...)}       the sources for the chips, in the src/cites.py format

When a person is written up here, build.py's person_page() shows this text, laid out like a long read (contents list
when there are four or more headings, linkable headings, pictures with credits, a reading time), in place of the
short text from src/long.py or data.py. The person's portrait stays at the top. The sound of the page (src/listen.py)
reads this text too.
"""
import importlib
import re

AGES = ["ancient", "britons", "roman", "saints", "kings", "medieval", "glyndwr", "tudor", "revival", "industrial", "modern", "today"]
FILES = []
for _a in AGES:  # person_long_<age>.py, and person_long_<age>_b.py and so on for a big age
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h", "_i", "_j", "_k", "_l", "_m", "_n", "_o", "_p", "_q", "_r", "_s", "_t", "_u", "_v", "_w", "_x", "_y", "_z"):
        try:
            FILES.append(importlib.import_module(f"person_long_{_a}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"person_long_{_a}{_s}":
                raise

FILES.append(importlib.import_module("person_long_figures"))  # the major figures added 18 November 2026 (src/figures.py)
FILES.append(importlib.import_module("person_long_boxers"))  # Joe Calzaghe, Johnny Owen (src/person_long_boxers.py)
FILES.append(importlib.import_module("person_long_boxers_b"))  # Freddie Welsh, Jim Driscoll, Jimmy Wilde, Tommy Farr, Howard Winstone
FILES.append(importlib.import_module("person_long_boxers_c"))  # Colin Jones, Steve Robinson, Robbie Regan
FILES.append(importlib.import_module("person_long_boxers_d"))  # Enzo Maccarinelli, Nathan Cleverly
FILES.append(importlib.import_module("person_long_boxers_e"))  # Gavin Rees, Lee Selby, Joe Cordina, Jay Harris, Liam Williams
FILES.append(importlib.import_module("person_long_five"))  # Lord Davies, Gwilym Davies, Thomas Jones (Khasi), Geraint H. Jenkins
FILES.append(importlib.import_module("person_long_eight"))  # the eight new people of the week of 30 Nov 2026 (src/eightpeople.py)
for _e8 in ("eight_a", "eight_b", "eight_c", "maredudd_rg", "singers_a", "singers_b", "singers_c"):  # the other eight new people, 30 Nov 2026: text in the same file as the entries
    FILES.append(importlib.import_module(_e8))
for _s in ("a", "b", "c"):  # the Welsh overseas: Michael D. Jones, Lewis Jones, Rachel Jenkins, Edwyn Cynrig Roberts, Love Jones-Parry
    try:
        FILES.append(importlib.import_module(f"person_long_overseas_{_s}"))
    except ModuleNotFoundError as _err:
        if _err.name != f"person_long_overseas_{_s}":
            raise
FILES.append(importlib.import_module("person_long_ww2"))  # Lynette Roberts, Wales at War part 3 (src/ww2.py)
FILES.append(importlib.import_module("person_long_defenders_b"))  # Theophilus Evans, Ieuan Fardd, Sharon Turner grown to ten minutes (28 Nov 2026)
# The big castles, one file per castle (Ifan, 23 November 2026): person_long_castle_<castle>.py, same format
CASTLES = ("caernarfon", "harlech", "conwy", "dinefwr", "beaumaris", "dolwyddelan", "dolbadarn", "criccieth", "bere", "cardiff", "caerphilly", "pembroke", "chepstow", "kidwelly", "carreg_cennen", "raglan", "rhuddlan", "denbigh", "aberystwyth", "cardigan", "montgomery", "dinas_bran", "monmouth", "flint") + tuple("b%02d" % _i for _i in range(1, 41))
for _c in CASTLES:
    try:
        FILES.append(importlib.import_module("person_long_castle_" + _c))
    except ModuleNotFoundError as _err:
        if _err.name != "person_long_castle_" + _c:
            raise
FILES.append(importlib.import_module("person_long_fishlock"))  # Jess Fishlock, full ten-minute page (14 Dec 2026)
for _sp in ("gerald_davies", "liza_burgess", "billy_boston", "ryan_giggs", "sophie_ingle", "maurice_turnbull", "percy_jones", "steve_jones_runner", "arthur_linton", "mervyn_davies", "jonathan_davies", "gareth_thomas_rugby", "ieuan_evans", "neil_jenkins", "arthur_gould", "leigh_halfpenny", "phil_woosnam", "jim_sullivan", "scott_gibbs", "george_north", "jasmine_joyce", "carwyn_james", "bleddyn_williams", "jj_williams", "gus_risman", "dan_biggar", "colin_charvis", "jonathan_thomas_rugby", "rob_howley", "adam_jones_rugby", "lewis_jones_rugby", "jamie_roberts", "gethin_jenkins", "haydn_tanner", "non_evans", "john_dawes", "dominic_dale", "graham_price", "ken_jones_rugby", "clive_rowlands", "david_watkins", "sioned_harries", "martyn_williams", "mike_phillips", "trevor_foster"):  # top Welsh sportspeople, night 1 (15 Dec 2026; /mnt/project-files/sports/list.md)
    FILES.append(importlib.import_module("person_long_sport_" + _sp))
FILES.append(importlib.import_module("person_long_fychan"))  # Llywelyn ap Gruffudd Fychan as one story (Ifan, 4 Dec 2026)
FILES.append(importlib.import_module("person_long_rf"))  # Rhirid Flaidd, lord in Penllyn, patron of Cynddelw (23 Dec 2026; entry src/people2rf.py)
FILES.append(importlib.import_module("person_long_gr"))  # Gwenllian ferch Rhys, wife of Ednyfed Fychan (23 Dec 2026; entry src/people2gr.py)
FILES.append(importlib.import_module("person_long_md"))  # Mared ferch Gruffudd, sister of Llywelyn ap Gruffudd (28 Dec 2026; entry src/people2md.py)
FILES.append(importlib.import_module("person_long_edm"))  # Sir Edmund Mortimer, Owain Glyndŵr's son-in-law (29 Dec 2026; entry src/people2edm.py)
FILES.append(importlib.import_module("person_long_mhan"))  # Margaret Hanmer, Owain Glyndŵr's wife (30 Dec 2026; entry src/people2mhan.py)
FILES.append(importlib.import_module("person_long_dsi"))  # Dafydd ap Siencyn (31 Dec 2026; entry src/people2dsi.py)
FILES.append(importlib.import_module("saintpages"))  # every Welsh saint with a page (src/saintpages.py)

LONG, CITES = {}, {}
for _m in FILES:
    for _k, _v in _m.LONG.items():
        if _k in LONG:
            raise SystemExit(f"src/person_long: the person '{_k}' is written up twice")
        LONG[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/person_long: source key '{_k}' is used twice")
        CITES[_k] = _v

# More for the shorter person pages (Ifan, 17 November 2026: every person page to a three-minute read), kept in
# src/person_more_<age>.py (and _b, _c ... for a big age) as ADD[person id] = dict(en=[...], cy=[...]) plus CITES.
# Each is added after the end of that person's write-up above, in both languages.
MORE = []
for _a in AGES:
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h", "_i", "_j", "_k", "_l", "_m", "_n"):
        try:
            MORE.append(importlib.import_module(f"person_more_{_a}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"person_more_{_a}{_s}":
                raise
for _s in ("", "_b", "_c", "_d", "_e"):  # Ifan, 18 November 2026: "all pages are meant to be at least a 3 minute read"
    try:
        MORE.append(importlib.import_module(f"person_more_3min{_s}"))
    except ModuleNotFoundError as _err:
        if _err.name != f"person_more_3min{_s}":
            raise
for _m in MORE:
    for _k, _v in _m.ADD.items():
        if _k not in LONG:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has no write-up in src/person_long_*.py to add to")
        LONG[_k] = dict(LONG[_k], en=list(LONG[_k]["en"]) + list(_v["en"]), cy=list(LONG[_k]["cy"]) + list(_v["cy"]),
                        figs=dict(LONG[_k].get("figs") or {}, **(_v.get("figs") or {})))
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v

# The people whose short text lives in src/long.py or data.py, not here (Ifan, 17 November 2026: "Yes, write all 55").
# src/person_grow_<age>.py (and _b, _c ...) holds GROW[person id] = dict(en=[...], cy=[...]) plus CITES; grow() below
# puts that short text and the new text together into LONG. build.py calls grow() once long.py and data.py are loaded
# (they cannot be imported here: they load src/cites.py, which loads this file).
GROWN = []
for _a in AGES:
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h"):
        try:
            GROWN.append(importlib.import_module(f"person_grow_{_a}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"person_grow_{_a}{_s}":
                raise
for _m in GROWN:
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v

# Five-minute top-ups (Ifan, 23 November 2026), src/five_*.py: added now for people written up above, in grow() for the rest
import five as _five  # noqa: E402
_FIVE_DONE = set()
for _k, _v in _five.adds("person").items():
    if _k in LONG:
        LONG[_k] = dict(LONG[_k], en=list(LONG[_k]["en"]) + list(_v["en"]), cy=list(LONG[_k]["cy"]) + list(_v["cy"]))
        _FIVE_DONE.add(_k)


def grow(short):
    """Write up each person in a person_grow file: their short text (short(id) -> (en, cy)) followed by the new text."""
    for _m in GROWN:
        for k, v in _m.GROW.items():
            if k in LONG:
                raise SystemExit(f"src/{_m.__name__}: '{k}' is already written up in src/person_long_*.py")
            base = short(k)
            if not base:
                raise SystemExit(f"src/{_m.__name__}: '{k}' has no short text in src/long.py or data.py")
            LONG[k] = dict(en=list(base[0]) + list(v["en"]), cy=list(base[1]) + list(v["cy"]), figs=v.get("figs") or {})
    for k, v in _five.adds("person").items():  # five-minute top-ups for the people written up just above
        if k not in _FIVE_DONE:
            if k not in LONG:  # a person with only a short text in src/long.py or data.py (30 Nov 2026): that text, then the top-up
                base = short(k)
                if not base:
                    raise SystemExit(f"src/five_*.py: person '{k}' has no write-up to add to")
                LONG[k] = dict(en=list(base[0]), cy=list(base[1]), figs={})
            LONG[k] = dict(LONG[k], en=list(LONG[k]["en"]) + list(v["en"]), cy=list(LONG[k]["cy"]) + list(v["cy"]))
            _FIVE_DONE.add(k)
    _five.weave(LONG, "person", "src/person_long_*.py")  # pages rewoven into one story (src/woven_*.py)
    import woven_sd12b as _w12b  # Briog pictures in the text (five.weave carries no figs)
    LONG["briog"]["figs"] = dict(LONG["briog"].get("figs") or {}, **_w12b.FIGS)
    import woven_sd13b as _w13b  # Clara Novello Davies and Cranogwen pictures in the text
    for _k in ("clara-novello-davies", "cranogwen"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_w13b.FIGS)
    import woven_sd14a as _w14a  # pictures in the text, batch 14a
    for _k in ('cynan', 'clydog'):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_w14a.FIGS)
    import woven_sd14b as _w14b  # pictures in the text, batch 14b
    for _k in ('cynan-garwyn', 'clydno-eidyn'):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_w14b.FIGS)
    import woven_sd14c as _w14c  # pictures in the text, batch 14c
    for _k in ('ceredig-ap-gwallog', 'cigfa'):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_w14c.FIGS)
    import woven_sd15a as _w15a  # Daniel Owen pictures in the text, batch 15a
    LONG["daniel-owen"]["figs"] = dict(LONG["daniel-owen"].get("figs") or {}, **_w15a.FIGS)
    import woven_sd16b as _w16b  # Mary Dillwyn pictures in the text, batch 16b
    LONG["mary-dillwyn"]["figs"] = dict(LONG["mary-dillwyn"].get("figs") or {}, **_w16b.FIGS)
    import woven_sd17a as _w17a  # Stanley Baker picture in the text, batch 17a
    LONG["stanley-baker"]["figs"] = dict(LONG["stanley-baker"].get("figs") or {}, **_w17a.FIGS)
    import woven_sd19b as _w19b  # Pwyll picture in the text, batch 19b
    LONG["pwyll"]["figs"] = dict(LONG["pwyll"].get("figs") or {}, **_w19b.FIGS)
    import woven_sd18c as _w18c  # Brunt and Emanuel pictures in the text, batch 18c
    for _k in ("david-brunt", "david-emanuel"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_w18c.FIGS)
    import woven_v25f as _w25f  # Dunwyd: St Donat's Castle picture in the text, night run v25
    LONG["dunwyd"]["figs"] = dict(LONG["dunwyd"].get("figs") or {}, **_w25f.FIGS)
    import woven_vis24b as _wv24b  # Sir Thomas Lewis: Llangorse Lake picture in the text (visited pages 24 Dec)
    LONG["thomas-lewis"]["figs"] = dict(LONG["thomas-lewis"].get("figs") or {}, **_wv24b.FIGS)
    import woven_v27a as _wv27a  # Elfoddw, Elgar: Commons pictures in the text (night run v27)
    for _k in ("elfoddw", "elgar"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wv27a.FIGS)
    import woven_v27c as _wv27c  # Elli, Ellis Wynne: Commons pictures in the text (night run v27)
    for _k in ("elli", "ellis-wynne"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wv27c.FIGS)
    import woven_vis26a as _wvis26a  # Hugh Owen Thomas: Bodedern church picture in the text (visited pages 26 Dec)
    LONG["hugh-owen-thomas"]["figs"] = dict(LONG["hugh-owen-thomas"].get("figs") or {}, **_wvis26a.FIGS)
    import woven_v28b as _wv28b  # Gilfaethwy, Glywys Cernyw: pictures in the text (night run v28)
    for _k in ("gilfaethwy", "glywys-cernyw"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wv28b.FIGS)
    import woven_d27d as _wd27d  # Griffith John: Memorial College, Brecon picture in the text (daytime batch 27 Dec)
    LONG["griffith-john"]["figs"] = dict(LONG["griffith-john"].get("figs") or {}, **_wd27d.FIGS)
    import woven_d27t as _wd27t  # Malo: Llancarfan church picture in the text (night batch 27 Dec)
    LONG["malo"]["figs"] = dict(LONG["malo"].get("figs") or {}, **_wd27t.FIGS)
    import woven_d27u as _wd27u  # Owain Tudur, W. H. Davies, Pryce Pryce-Jones pictures in the text (night batch 27 Dec)
    for _k in ("owain-tudur", "w-h-davies", "pryce-pryce-jones"):
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wd27u.FIGS)
    import woven_v31b as _wv31b  # T. E. Lawrence: Jesus College founder and Merthyr Mawr pictures in the text (night run v31)
    LONG["t-e-lawrence"]["figs"] = dict(LONG["t-e-lawrence"].get("figs") or {}, **_wv31b.FIGS)
    import woven_v33i as _wv33i  # Morgan John Rhys: Pontypool and Merion pictures in the text (night run v33)
    LONG["morgan-john-rhys"]["figs"] = dict(LONG["morgan-john-rhys"].get("figs") or {}, **_wv33i.FIGS)
    import woven_v33j as _wv33j  # Tommy Cooper: Caerphilly Castle from the air in the text (night run v33)
    LONG["tommy-cooper"]["figs"] = dict(LONG["tommy-cooper"].get("figs") or {}, **_wv33j.FIGS)
    import woven_v34a as _wv34a  # Ivor Novello, Neil Kinnock: pictures in the text (night run v34)
    for _k, _ids in _wv34a.FIGS_BY_PAGE.items():
        LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **{i: _wv34a.FIGS[i] for i in _ids})
    import person_pics_sport as _pps  # pictures through the sports people's stories (Ifan, 14 Dec 2026)
    _pps.place(LONG)
    import person_pics_n01 as _pp1  # pictures in the text, night 1 (15 Dec 2026): 40 more people
    _pp1.place(LONG)
    import person_pics_n02 as _pp2  # pictures in the text, night 2 (16 Dec 2026): 15 more people
    _pp2.place(LONG)
    import person_pics_eph as _ppe  # pictures in the text, Elizabeth Phillips Hughes ten-minute job (19 Dec 2026)
    _ppe.place(LONG)
    import person_pics_fb19 as _ppf; _ppf.place(LONG)  # pictures in the text, Facebook pages (19 Dec 2026): Desmond Llewelyn, John Dee
    import person_pics_ct19 as _ppc; _ppc.place(LONG)  # pictures in the text, Cybi and Tudno (19 Dec 2026)
    import person_pics_n03 as _pp3; _pp3.place(LONG)  # pictures in the text, night 3 (21 Dec 2026): 15 more people
    import person_pics_n04 as _pp4; _pp4.place(LONG)  # pictures in the text, night 5 (28 Dec 2026): 14 more people
    import person_pics_n05 as _pp5; _pp5.place(LONG)  # pictures in the text, night 6 (30 Dec 2026): 15 more people
    import person_pics_n06 as _pp6; _pp6.place(LONG)  # pictures in the text, night 7 (1 Jan 2027): 25 more people
    import person_pics_fb22 as _ppf22; _ppf22.place(LONG)  # pictures in the text, Richey Edwards (22 Dec 2026)
    for _u in _pps.UNTIED:  # a picture whose caption ties to nothing in the story: give it an AT phrase (Ifan, 15 Dec 2026)
        print(f"WARNING {_u[0]}: '{_u[1]}' picture not tied to the text, add an AT phrase: {_u[2][:80]}")


def check(people):
    """Stop the build if a write-up names a person who is not on the site, or the two languages do not pair up."""
    ids = {p[0] for p in people}
    bad = [k for k in LONG if k not in ids]
    if bad:
        raise SystemExit("src/person_long: these people are not in data.py: " + ", ".join(bad))
    for k, x in LONG.items():
        he = [a for a in x["en"] if a.startswith("## ")]
        hc = [a for a in x["cy"] if a.startswith("## ")]
        fe = [a for a in x["en"] if a.startswith("!! ")]
        fc = [a for a in x["cy"] if a.startswith("!! ")]
        if len(he) != len(hc) or fe != fc:
            raise SystemExit(f"src/person_long: '{k}': the English and Welsh must have the same headings and pictures in the same order")


def minutes(x):
    """The reading time shown on the page: the words a reader reads (source chips and picture keys left out)."""
    words = sum(len(re.sub(r"\[\[cite:[^\]]*\]\]", " ", a).split()) for a in x["en"] if not a.startswith("!! "))
    return max(1, round(words / 220))
