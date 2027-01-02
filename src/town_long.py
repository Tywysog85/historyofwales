"""The story of each town, for its own page (town-<slug>.html, made by src/townpages.py). Ifan, 14 November 2026.

LONG["town-<slug>"] = dict(en=[paragraphs], cy=[paragraphs], era=<age id for the page's colours>). The one-line history in
src/ref_towns.py (or src/towns_more.py) is shown above these paragraphs, so don't repeat it: carry the story on.
The slug is the English name in lower case with hyphens, as on towns.html. A town gets its page once it has an entry.
Follow EDITORIAL.md: proud, true, Britons/Cymry (never Celts), kings are kings. Sources beside superlatives: [[cite:key]].

PEOPLE["town-<slug>"] = person slugs to show under "People of ..." (anyone whose short life says they were born there is
found by itself). PICS["town-<slug>"] = a picture ref for the top of the page (see src/pictures.py); without one the page
takes the picture of a historic place in or beside the town. ALSO["town-<slug>"] = other spellings to find the town by.
The text of each region is in its own file: town_long_north.py, town_long_mid.py, town_long_south.py.
"""
LONG, PEOPLE, PICS, ALSO = {}, {}, {}, {}
FIGS = {}   # ready-made picture boxes a town page may place with "!! key" (src/town_brynamman.py)

for _m in ("town_long_north", "town_long_mid", "town_long_south", "village_long_north", "village_long_mid", "village_long_south", "town_brynamman", "town_cwmgwili", "town_risca", "town_abertillery", "town_glynneath", "town_pencoed", "town_newbridge", "town_abersychan", "town_nantyglo", "town_blaina", "town_ystrad_mynach", "town_pontllanfraith", "town_talbot_green", "town_pontycymer", "townfigs"):
    try:
        _mod = __import__(_m)
    except ModuleNotFoundError:
        continue
    for _name in ("LONG", "PEOPLE", "PICS", "ALSO"):
        _d = getattr(_mod, _name, {})
        _clash = set(_d) & set(globals()[_name])
        assert not _clash, f"{_m}.{_name}: town given twice: {sorted(_clash)}"
        globals()[_name].update(_d)

# the fuller stories (Ifan, 16 November 2026: "expand every page"): town_rich_<region>.py and village_rich_<region>.py hold
# LONG entries with rich=True in the long-read format (## headings, || facts, [[cite:key]]) and their own CITES. They
# replace the short story of the same town.
CITES = {}
for _m in ("town_rich_north", "town_rich_mid", "town_rich_south", "village_rich_north", "village_rich_mid", "village_rich_south", "town_brynamman", "town_cwmgwili", "town_risca", "town_abertillery", "town_glynneath", "town_pencoed", "town_newbridge", "town_abersychan", "town_nantyglo", "town_blaina", "town_ystrad_mynach", "town_pontllanfraith", "town_talbot_green", "town_pontycymer", "townfigs"):
    try:
        _mod = __import__(_m)
    except ModuleNotFoundError as _err:
        if _err.name != _m:
            raise
        continue
    for _k, _v in _mod.LONG.items():
        assert _k in LONG, f"{_m}: {_k} is not a town with a page"
        assert len(_v["en"]) == len(_v["cy"]), f"{_m}: {_k} has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh"
        LONG[_k] = {**LONG[_k], **_v}
    for _k, _v in getattr(_mod, "CITES", {}).items():
        assert _k not in CITES, f"{_m}: source key {_k} used twice"
        CITES[_k] = _v
    FIGS.update(getattr(_mod, "FIGS", {}))

# three-minute top-ups (Ifan, 18 November 2026: "all pages are meant to be at least a 3 minute read"): town_more_3min*.py
# hold ADD["town-<slug>"] = dict(en=[...], cy=[...]) in the long-read format, added to the end of that town's story.
for _m in ("town_more_3min", "town_more_3min_b", "town_more_3min_c", "town_more_3min_d", "town_more_3min_e", "town_more_3min_f", "town_more_5min"):
    try:
        _mod = __import__(_m)
    except ModuleNotFoundError as _err:
        if _err.name != _m:
            raise
        continue
    for _k, _v in _mod.ADD.items():
        assert _k in LONG and LONG[_k].get("rich"), f"{_m}: {_k} is not a town with a rich page"
        assert len(_v["en"]) == len(_v["cy"]), f"{_m}: {_k} has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh"
        LONG[_k] = {**LONG[_k], "en": list(LONG[_k]["en"]) + _v["en"], "cy": list(LONG[_k]["cy"]) + _v["cy"]}
    for _k, _v in getattr(_mod, "CITES", {}).items():
        assert _k not in CITES, f"{_m}: source key {_k} used twice"
        CITES[_k] = _v

# five-minute top-ups (Ifan, 23 November 2026), src/five_*.py: added to the end of the town's story
import five as _five  # noqa: E402
_five.append(LONG, "town", "src/town_long.py")
_five.weave(LONG, "town", "src/town_long.py")  # pages rewoven into one story (src/woven_*.py)

# the photo at the top of each town page, picked from Wikimedia Commons (src/town_pics.py)
import town_pics as _TP  # noqa: E402
PICS.update({k: v for k, v in _TP.PICS.items() if k not in PICS})
