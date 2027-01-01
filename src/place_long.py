"""Fuller place pages (Ifan, 15 November 2026: "I'd like all pages expanded"), the way the person pages were done.

Each group of places has its own file, place_long_<group>.py, holding:

  LONG[place id, as in data.py] = dict(
      en=[...], cy=[...])        the text, in the long-read codes: "## heading", "> quote | source", "|| left | right",
                                  [[cite:key]] after a full stop (src/cites.py). The two languages pair up line by line.
  CITES = {key: dict(...)}       the sources for the chips, in the src/cites.py format (helpers in person_long_common.py)

src/long.py puts this text into PLACE_LONG last, so it takes the place of the shorter text from places2/places3 and
the rest; build.py's place_page() lays it out like a long read, and the Listen box (src/listen.py) reads it.
The one-line description at the top of the page (dEn/dCy in data.py) is shown above it, so don't repeat it word for word.
"""
import importlib

GROUPS = ["ancient", "britons", "roman", "saints", "kings", "medieval", "glyndwr", "tudor", "revival", "industrial", "modern", "today"]  # the eras in data.py
FILES = []
for _g in GROUPS:
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h", "_i", "_j", "_k", "_l", "_m", "_n", "_o", "_p", "_q", "_r", "_s", "_t", "_u", "_v", "_w", "_x", "_y", "_z"):
        try:
            FILES.append(importlib.import_module(f"place_long_{_g}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"place_long_{_g}{_s}":
                raise

# The big castles, one file per castle (Ifan, 23 November 2026): place_long_castle_<castle>.py, same format
CASTLES = ("caernarfon", "harlech", "conwy", "dinefwr", "beaumaris", "dolwyddelan", "dolbadarn", "criccieth", "bere", "cardiff", "caerphilly", "pembroke", "chepstow", "kidwelly", "carreg_cennen", "raglan", "rhuddlan", "denbigh", "aberystwyth", "cardigan", "montgomery", "dinas_bran", "monmouth", "flint") + tuple("b%02d" % _i for _i in range(1, 41))
for _c in CASTLES:
    try:
        FILES.append(importlib.import_module("place_long_castle_" + _c))
    except ModuleNotFoundError as _err:
        if _err.name != "place_long_castle_" + _c:
            raise

# The cathedrals, abbeys and churches (Ifan, 27 November 2026), one file per place: place_long_cathedral_<place>.py
CATHEDRALS = ("stdavids", "llandaf", "newport", "stilltud_church", "llanbedr_mynydd", "llanelwy", "bangor", "brecon", "cardiff_rc", "wrexham_rc", "swansea_rc", "tintern", "vallecrucis", "basingwerk", "cymer", "talley", "st_dogmaels_abbey", "whitland_abbey", "strata_marcella", "aberconwy_abbey", "llantarnam_abbey", "caldey_island", "llanllugan_llanllyr", "beddgelert_priory", "ynys_seiriol", "llanthony", "abergavenny_priory", "usk_priory", "monmouth_priory", "haverfordwest_priory", "llangennith_priory", "carmarthen_priory", "friaries_of_wales")
for _c in CATHEDRALS:
    FILES.append(importlib.import_module("place_long_cathedral_" + _c))

# The royal palaces and courts (Ifan, 29 November 2026), one file per place: place_long_palace_<place>.py, and the
# hub page's own sources (src/palaces.py, keys rp-)
PALACES = ("dinaspowys_fort", "dindryfan", "mathern", "portskewett", "caerwrgan", "pengwern", "caerseion", "glyndyfrdwy", "llys_nefyn", "llan_faes", "ystumgwern", "bryn_euryn", "dinorben", "llanbedrgoch", "talgarth", "gwynedd_commote_courts", "southern_royal_seats")
for _c in PALACES:
    try:
        FILES.append(importlib.import_module("place_long_palace_" + _c))
    except ModuleNotFoundError as _err:
        if _err.name != "place_long_palace_" + _c:
            raise
FILES.append(importlib.import_module("palaces"))
# The hillforts that can be ten-minute reads (Ifan, 29 November 2026), one file per fort: place_long_hillfort_<place>.py
HILLFORTS = ("mynydd_y_gaer", "breiddin", "llanymynech_hill", "moel_y_gaer_rhosesmor", "foel_fenlli", "pen_dinas", "garn_boduan", "dinas_dinlle", "twmbarlwm", "sudbrook", "moel_arthur", "penycloddiau", "moel_hiraddug", "pen_y_corddyn", "garn_fadryn", "braich_y_dinas", "pen_y_gaer_llanbedr", "craig_gwrtheyrn", "ffridd_faldwyn", "garn_goch", "carn_ingli", "foel_drygarn", "cefn_carnedd", "crug_hywel", "pen_y_crug", "coed_y_bwnydd", "y_bwlwarcau", "castell_odo", "dinas_dinorwig", "moel_y_gaer_llanbedr", "gaer_fawr_guilsfield")
for _c in HILLFORTS:
    FILES.append(importlib.import_module("place_long_hillfort_" + _c))

# The monuments of Wales (Ifan, 13 December 2026): cromlechs, standing stones, circles, inscribed stones, crosses,
# holy wells, five or so a file: place_long_monuments_NN.py, each with LONG, CITES and optional PLACES and PHOTOS
for _i in range(1, 400):
    try:
        FILES.append(importlib.import_module("place_long_monuments_%02d" % _i))
    except ModuleNotFoundError as _err:
        if _err.name != "place_long_monuments_%02d" % _i:
            raise

# The universities and colleges of Wales (Ifan, 4 December 2026), one file per college: place_long_uni_<id>.py (src/unis.py)
import unis as _UNIS
FILES += _UNIS.MODS

# The cantrefi of Wales (Ifan, 8 December 2026), one file per cantref: place_long_cantref_<file>.py (src/cantrefs.py),
# and the hub page's own sources (src/cantrefhub.py, keys cf-hub-)
import cantrefs as _CANTREFS
FILES += _CANTREFS.MODS
FILES.append(importlib.import_module("cantrefhub"))

LONG, CITES = {}, {}
for _m in FILES:
    for _k, _v in getattr(_m, "LONG", {}).items():
        if _k in LONG:
            raise SystemExit(f"src/place_long: the place '{_k}' is written up twice")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/place_long: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        LONG[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/place_long: source key '{_k}' is used twice")
        CITES[_k] = _v

# Every court and stronghold on The Royal Palaces of Wales (src/palaces.py) links back to it (29 November 2026)
for _k in ("aberffraw", "llysrhosyr", "garthcelyn", "deganwy", "dinasemrys", "mathrafal", "sycharth", "dinefwr", "hendygwyn",
           "llangorse-crannog", "caerleon", "caerwent", "trerceiri", "caerytwr", "llanmelin", "castellhenllys", "caerdrewyn",
           "dolwyddelan", "cardiff-castle", "mynydd-y-gaer"):
    if _k in LONG and not any("royal-palaces.html" in _x for _x in LONG[_k]["en"]):
        LONG[_k] = dict(LONG[_k], en=list(LONG[_k]["en"]) + ["-> royal-palaces.html | The Royal Palaces of Wales"],
                        cy=list(LONG[_k]["cy"]) + ["-> royal-palaces.html | Llysoedd Brenhinol Cymru"])

# More text for the place pages (Ifan, 17 November 2026: every place page to a 3-minute read). Each place_grow_<group>.py
# holds GROW[place id] = dict(en=[...], cy=[...]), added after the text above, and its own CITES. A place whose text
# comes from elsewhere (places3, slate, factplaces ...) is grown in src/long.py, from GROW_REST.
GROWN = []
for _g in GROUPS:
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h", "_i", "_j", "_k", "_l", "_m", "_n", "_o", "_p", "_q", "_r", "_s", "_t", "_u", "_v", "_w", "_x", "_y", "_z"):
        try:
            GROWN.append(importlib.import_module(f"place_grow_{_g}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"place_grow_{_g}{_s}":
                raise
GROW_REST = {}
for _m in GROWN:
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v
    for _k, _v in _m.GROW.items():
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        if _k in GROW_REST or (_k in LONG and LONG[_k].get("grown")):
            raise SystemExit(f"src/{_m.__name__}: the place '{_k}' is grown twice")
        if _k in LONG:
            LONG[_k] = dict(en=list(LONG[_k]["en"]) + list(_v["en"]), cy=list(LONG[_k]["cy"]) + list(_v["cy"]), grown=True)
        else:
            GROW_REST[_k] = _v

# Five-minute top-ups (Ifan, 23 November 2026), src/five_*.py: to the end of the place's text, or of its GROW_REST text
import five as _five  # noqa: E402
for _k, _v in _five.adds("place").items():
    if _k in LONG:
        LONG[_k] = dict(LONG[_k], en=_five._before_more(LONG[_k]["en"], _v["en"], "## More to Read"),
                        cy=_five._before_more(LONG[_k]["cy"], _v["cy"], "## Rhagor i’w Ddarllen"))
    elif _k in GROW_REST:
        GROW_REST[_k] = dict(GROW_REST[_k], en=list(GROW_REST[_k]["en"]) + list(_v["en"]), cy=list(GROW_REST[_k]["cy"]) + list(_v["cy"]))
    else:
        GROW_REST[_k] = _v
WOVEN_WHOLE = {}
# Woven places (7 Dec 2026): the whole write-up rewritten as one story replaces the old text and its top-ups
for _k, _v in _five.woven("place").items():
    if _k in LONG:
        LONG[_k] = dict(LONG[_k], en=list(_v["en"]), cy=list(_v["cy"]))
    elif _k in GROW_REST:
        GROW_REST[_k] = dict(GROW_REST[_k], en=list(_v["en"]), cy=list(_v["cy"]))
    else:  # a place whose whole text comes from elsewhere (factplaces ...): src/long.py puts it in place of that text (31 Dec 2026)
        WOVEN_WHOLE[_k] = dict(en=list(_v["en"]), cy=list(_v["cy"]))
import joined as _joined; _joined.apply([LONG, GROW_REST], "place")  # noqa: E402  thin sections joined (src/joined.py)
import place_pics_fb19 as _ppf; _ppf.place(LONG)  # noqa: E402  pictures in the text, Llansteffan Castle (19 Dec 2026)
import place_pics_fb22 as _ppf22; _ppf22.place(LONG)  # noqa: E402  pictures in the text, Nant-y-moch (22 Dec 2026)
