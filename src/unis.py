"""The universities and colleges of Wales, from the first schools of the saints to today (Ifan, 4 December 2026: "Add pages
for all the universities and colleges of Wales, from the first to todays"). The hub is src/unishub.py (universities.html,
in the Menu under Places and Maps). Each college has its own text file, src/place_long_uni_<id>.py, holding CITES, LONG
and ROWS (the short data: names, year, map point, one-line description, picture, links, people), the same shape as
src/place_long_modern_e.py. src/place_long.py loads the text; this file turns ROWS into the map entry (places3.py),
the links, the people and the page-top picture (pictures.py). Add a new college's file name to FILES and its page to
GROUPS in src/unishub.py. The full list of pages still to write: /mnt/project-files/universities/list.md.
"""
import importlib

FILES = ("lampeter", "aberystwyth", "cardiff", "bangor", "bangor_normal", "swansea", "medicine", "trinity_carmarthen",
         "carmarthen_academy", "swansea_training", "caerleon", "barry", "coleg_harlech", "brecon_memorial", "bala",
         "trefeca", "ystrad_meurig", "baptist_south", "baptist_north", "bala_bangor", "st_michaels",
         "usw", "cardiff_met", "wrexham", "uwtsd", "rwcmd", "coleg_cymraeg",
         "dewi_school", "brynllywarch", "abergavenny_academy", "farming_colleges", "fe_colleges")
MODS = []
for _f in FILES:
    try:
        MODS.append(importlib.import_module("place_long_uni_" + _f))
    except ModuleNotFoundError as _err:
        if _err.name != "place_long_uni_" + _f:
            raise

HUB = ("universities.html", "The Universities and Colleges of Wales", "Prifysgolion a Cholegau Cymru")
_LIC = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
        "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
        "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
        "CC0": "https://creativecommons.org/publicdomain/zero/1.0/", "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/"}

# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy) for places3.P()
PLACES, LINKS, PEOPLE, FIGS = [], {}, {}, {}
for _m in MODS:
    for _id, _r in _m.ROWS.items():
        _era = _r.get("era") or ("modern" if int(str(_r["year"])[:4]) >= 1914 else "industrial")
        PLACES.append((_id, _r["en"], _r["cy"], _era, _r["lat"], _r["lon"], _r["year"], _r.get("ill", "book"), "", _r["dEn"], _r["dCy"]))
        LINKS[_id] = [HUB] + [_l for _l in _r.get("links", []) if _l[0] != HUB[0]]
        if _r.get("people"):
            PEOPLE[_id] = list(_r["people"])
        if _r.get("photo"):
            _f, _ce, _cc, _cr = _r["photo"]
            _f = _f.replace("_", " ")  # Commons names use spaces, as the kept copies in photo_files.json do
            _who, _lic = _cr.rsplit(", ", 1)
            FIGS[_id] = (_f, _who, _lic, _LIC[_lic], _ce, _cc)

# Pages already on the site that tell part of the story: each links back to the hub
OLD_PAGES = ["event-the-school-of-illtud.html", "event-cadog-at-llancarfan.html", "event-padarn-at-llanbadarn-fawr.html",
             "event-the-family-at-trefeca.html", "event-jesus-college-oxford.html", "event-a-university-for-wales.html",
             "event-colleges-at-cardiff-and-bangor.html", "event-the-university-of-wales.html"]
