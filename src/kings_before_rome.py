"""The kings of the Britons before Rome (2 December 2026): new long reads from the Welsh Brut (Brut Tysilio), Geoffrey of
Monmouth, the Triads and R. W. Morgan, asked for by Ifan on 1 December 2026 from the books he sent ("Find new pages in
uploaded history books"). Each long read lives in its own src/kbr_<name>.py with STORY, CITES and a WIRE entry
(Welsh address, picture, related reads, subjects, reading list); routes, pictures, related, refs, cites, features and
build.py's Menu group read them from here, the same way as src/defenders.py.
"""
import glob
import importlib
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
# kbr_*.py: the kings of the Britons (2 Dec 2026); bk_*.py: the other new long reads from the books Ifan sent (3 Dec 2026 on);
# lr_*.py: other new long reads, such as the symbols and lawbooks whose cards had no page (notes/archive/cards-to-ten.md, 3 Dec 2026)
MODS = [importlib.import_module(os.path.basename(f)[:-3]) for _p in ("kbr_*.py", "bk_*.py", "lr_*.py")
        for f in sorted(glob.glob(os.path.join(_HERE, _p)))]

STORIES, CITES, WIRE = [], {}, {}
for _m in MODS:
    STORIES.append(_m.STORY)
    for _k in _m.CITES:
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: cite '{_k}' is used twice")
    CITES.update(_m.CITES)
    WIRE.update(_m.WIRE)
IDS = [s["id"] for s in STORIES]
for _w in WIRE.values():  # a book with no address: leave the address off (the Bookshelf reads it as a 6-item entry)
    _w["refs"] = [tuple(_x[:6]) if len(_x) > 6 and not _x[6] else tuple(_x) for _x in _w["refs"]]
# refs.py wires these reading lists in when it loads; if refs loaded first, while this file was still loading (a long read
# here imports lawsacts, which imports refs), it found no WIRE yet, so add them now (4 Dec 2026, IndexNow import loop).
import sys  # noqa: E402
_refs = sys.modules.get("refs")
if _refs is not None and hasattr(_refs, "REFS"):
    for _k, _w in WIRE.items():
        _refs.REFS[_k] = dict(dwb=_w.get("dwb", []), items=[tuple(_x) for _x in _w["refs"]])
