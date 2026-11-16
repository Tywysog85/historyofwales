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
    for _s in ("", "_b", "_c", "_d", "_e", "_f", "_g", "_h"):
        try:
            FILES.append(importlib.import_module(f"place_long_{_g}{_s}"))
        except ModuleNotFoundError as _err:
            if _err.name != f"place_long_{_g}{_s}":
                raise

LONG, CITES = {}, {}
for _m in FILES:
    for _k, _v in _m.LONG.items():
        if _k in LONG:
            raise SystemExit(f"src/place_long: the place '{_k}' is written up twice")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/place_long: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        LONG[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/place_long: source key '{_k}' is used twice")
        CITES[_k] = _v
