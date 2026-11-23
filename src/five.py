"""The five-minute floor (Ifan, 23 November 2026: "Make sure every page on the site is at least a 5 minute read before
expanding the pages to 10 minutes plus").

Each src/five_<batch>.py holds ADD["<kind>:<key>"] = dict(en=[...], cy=[...]) in the long-read format (paragraphs,
"## " headings, [[cite:...]] marks) and its own CITES. <kind> is person (person id), event (English event title),
place (place id), town (town-<slug>) or battle (battle id). The text is added to the end of that page's write-up by
its own loader (person_long, event_long, place_long, town_long, battle_long); CITES are added in src/cites.py.
One file per helper batch, so no two helpers ever edit the same file.
"""
import glob
import importlib
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
MODS = [importlib.import_module(os.path.basename(f)[:-3]) for f in sorted(glob.glob(os.path.join(_HERE, "five_*.py")))]

ADD, CITES = {}, {}
for _m in MODS:
    for _k, _v in _m.ADD.items():
        if _k in ADD:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' is topped up twice")
        if ":" not in _k or _k.split(":", 1)[0] not in ("person", "event", "place", "town", "battle"):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' must start person:, event:, place:, town: or battle:")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        ADD[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v


def adds(kind):
    """{key: dict(en, cy)} for one kind of page."""
    p = kind + ":"
    return {k[len(p):]: v for k, v in ADD.items() if k.startswith(p)}


def append(long, kind, where):
    """Add each top-up of this kind to the end of long[key]; stop the build if the page is not there."""
    for k, v in adds(kind).items():
        if k not in long:
            raise SystemExit(f"src/five_*.py: {kind} '{k}' has no write-up in {where} to add to")
        long[k] = dict(long[k], en=list(long[k]["en"]) + list(v["en"]), cy=list(long[k]["cy"]) + list(v["cy"]))
