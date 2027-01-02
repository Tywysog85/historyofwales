"""The full write-ups of the battles (Ifan, 17 November 2026: a full page for every battle, major ones first).

Each batch has its own file, battle_long_<x>.py, holding:

  LONG[battle id, as in src/ref_battles.py] = dict(
      en=[...], cy=[...],        the text, in the long-read codes: "## heading", "> quote | source", "|| left | right",
                                  "!! key" for a picture, [[cite:key]] after a full stop (src/cites.py)
      figs={key: (Commons file, maker, licence, licence link, caption EN, caption CY, width, height)},
      refs=[reading-list items in the src/refs.py format],
      dwb=[person ids],          optional: Dictionary of Welsh Biography links in the reading list
      people=[person ids],       optional: people pages to show and link back (they also list the battle)
      top="key" or "g:..."       optional: the picture behind the title
      visit=dict(see=(en, cy), access=(en, cy), pc="")   optional: a Visiting box for a battlefield with no place page)
  CITES = {key: dict(...)}       the sources for the chips, in the src/cites.py format

src/battlepages.py puts the facts at a glance (date, place, who fought, against whom, how it ended) above the text, so
the write-up starts with the story. Follow EDITORIAL.md: proud, true, sources beside the claims, Arthur is a king,
Britons not Celts, evidence labels in Ifan's words only.
"""
import battle_long_a as _a
import battle_long_b as _b
import battle_long_c as _c
import battle_long_d as _d
import battle_long_e as _e
import battle_long_chron1 as _ch1
import battle_long_chron2 as _ch2
import battle_long_chron3 as _ch3

FILES = [_a, _b, _c, _d, _e, _ch1, _ch2, _ch3]
import battle_long_arthur_a as _ar1  # noqa: E402  (Arthur's battles: Glein, Dubglas, Bassas, Celidon, 23 Dec 2026)
FILES.append(_ar1)
import battle_long_arthur_b as _ar2  # noqa: E402  (Arthur's battles: Guinnion, Legion, Tribruit, Agned, 23 Dec 2026)
FILES.append(_ar2)
import battle_long_denbigh1294 as _d94  # noqa: E402  (the Battle of Denbigh, 1294, 1 Jan 2027)
FILES.append(_d94)
# three-minute write-ups for the battles that had only their short line (Ifan, 18 November 2026: "all pages are meant to
# be at least a 3 minute read"): battle_long_3min_<a..l>.py, same format
import importlib as _il  # noqa: E402
for _x in "abcdefghijklm":
    try:
        FILES.append(_il.import_module("battle_long_3min_" + _x))
    except ModuleNotFoundError as _err:
        if _err.name != "battle_long_3min_" + _x:
            raise

importlib = _il
# The big castles, one file per castle (Ifan, 23 November 2026): battle_long_castle_<castle>.py, same format
CASTLES = ("caernarfon", "harlech", "conwy", "dinefwr", "beaumaris", "dolwyddelan", "dolbadarn", "criccieth", "bere", "cardiff", "caerphilly", "pembroke", "chepstow", "kidwelly", "carreg_cennen", "raglan", "rhuddlan", "denbigh", "aberystwyth", "cardigan", "montgomery", "dinas_bran", "monmouth", "flint") + tuple("b%02d" % _i for _i in range(1, 41))
for _c in CASTLES:
    try:
        FILES.append(importlib.import_module("battle_long_castle_" + _c))
    except ModuleNotFoundError as _err:
        if _err.name != "battle_long_castle_" + _c:
            raise

LONG, CITES = {}, {}
for _m in FILES:
    for _k, _v in _m.LONG.items():
        if _k in LONG:
            raise SystemExit(f"src/battle_long: the battle '{_k}' is written up twice")
        LONG[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/battle_long: source key '{_k}' is used twice")
        CITES[_k] = _v

# Five-minute top-ups (Ifan, 23 November 2026), src/five_*.py: added to the end of the battle's write-up
import five as _five  # noqa: E402
_five.append(LONG, "battle", "src/battle_long_*.py")
_five.weave(LONG, "battle", "src/battle_long_*.py")  # pages rewoven into one story (src/woven_*.py)
import woven_sd11b as _wsd11b  # noqa: E402  Helmand 2009 pictures in the text (five.weave carries no figs)
LONG["helmand2009"]["figs"] = dict(LONG["helmand2009"].get("figs") or {}, **_wsd11b.FIGS)
import woven_sd16a as _wsd16a  # noqa: E402  Gwerthrynion pictures in the text
LONG["gwerthrynion1202"]["figs"] = dict(LONG["gwerthrynion1202"].get("figs") or {}, **_wsd16a.FIGS)
import woven_sd16b as _wsd16b  # noqa: E402  Painscastle pictures in the text
LONG["painscastle"]["figs"] = dict(LONG["painscastle"].get("figs") or {}, **{k: v for k, v in _wsd16b.FIGS.items() if k in ("sd16b-haycastle", "sd16b-painscastle")})
import woven_v31b as _wv31b  # noqa: E402  Minden and Waterloo pictures in the text (night run v31)
for _k in ("minden1759", "waterloo1815"):
    LONG[_k]["figs"] = dict(LONG[_k].get("figs") or {}, **_wv31b.FIGS)
import woven_v32a as _wv32a  # noqa: E402  Owain Lawgoch on Guernsey pictures in the text (night run v32)
LONG["guernsey"]["figs"] = dict(LONG["guernsey"].get("figs") or {}, **_wv32a.FIGS)
import woven_v33b as _wv33b  # noqa: E402  Gheluvelt pictures in the text (night run v33)
LONG["gheluvelt1914"]["figs"] = dict(LONG["gheluvelt1914"].get("figs") or {}, **_wv33b.FIGS)
import woven_v34b as _wv34b  # noqa: E402  Reichswald: Tasker Watkins statue in the text (night run v34)
LONG["reichswald1945"]["figs"] = dict(LONG["reichswald1945"].get("figs") or {}, **_wv34b.FIGS)
# The page-top picture: the first fig would otherwise be Conwy (a text picture), so name Gheluvelt's own (1 Jan 2027)
LONG["gheluvelt1914"]["figs"]["gheluvelt-top"] = ("German Machine guns and minenwerfers captured at Gheluvelt in front of a German , Bestanddeelnr 158-1090.jpg",
    "Nationaal Archief", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
    "Gheluvelt on the Menin Road, where the 1st South Wales Borderers held the château grounds in 1914: German machine guns and trench mortars captured there later in the war",
    "Gheluvelt ar ffordd Menin, lle daliodd y 1af Cyffinwyr De Cymru dir y château yn 1914: gynnau peiriant a morterau Almaenig a gipiwyd yno yn nes ymlaen yn y rhyfel",
    1280, 977)
LONG["gheluvelt1914"]["top"] = "gheluvelt-top"


def check(by_id):
    """Stop the build if a write-up names a battle that is not on the list, or its English and Welsh do not pair up."""
    bad = [k for k in LONG if k not in by_id]
    if bad:
        raise SystemExit("src/battle_long: these battles are not in src/ref_battles.py: " + ", ".join(bad))
    for k, x in LONG.items():
        he = [a for a in x["en"] if a.startswith("## ")]
        hc = [a for a in x["cy"] if a.startswith("## ")]
        fe = [a for a in x["en"] if a.startswith("!! ")]
        fc = [a for a in x["cy"] if a.startswith("!! ")]
        if len(he) != len(hc) or fe != fc:
            raise SystemExit(f"src/battle_long: '{k}': the English and Welsh must have the same headings and pictures in the same order")


def minutes(x):
    words = sum(len(a.split()) for a in x["en"] if not a.startswith("!! "))
    return max(1, round(words / 220))
