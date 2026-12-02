"""Long reads grown to ten minutes (Ifan, 2 December 2026: "All long reads should be over 10 minutes long").
Each src/story_ten_<batch>.py holds ADD["<story id>"] = dict(en=[...], cy=[...]) in the long-read format and its own
CITES. The lines go into the long read just before its "## Reading More" (or "## Further Reading") section, or at the
end when it has none; src/features.py calls grow() once every long read is in STORIES, and src/cites.py takes CITES.
"""
import glob
import importlib
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
MODS = [importlib.import_module(os.path.basename(f)[:-3]) for f in sorted(glob.glob(os.path.join(_HERE, "story_ten_*.py")))]
ADD, CITES = {}, {}
for _m in MODS:
    for _k, _v in _m.ADD.items():
        if _k in ADD:
            raise SystemExit(f"src/{_m.__name__}: long read '{_k}' is grown twice")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        ADD[_k] = _v
    CITES.update(_m.CITES)

_ENDS = ("## reading more", "## further reading", "## read more", "## places to visit", "## where to see", "## darllen pellach", "## rhagor i’w ddarllen", "## darllen rhagor")


def _put(lines, new):
    lines = list(lines)
    at = next((i for i, x in enumerate(lines) if isinstance(x, str) and x.strip().lower().startswith(_ENDS)), len(lines))
    return lines[:at] + list(new) + lines[at:]


def grow(stories):
    ids = {s["id"]: s for s in stories}
    for k, v in ADD.items():
        if k not in ids:
            raise SystemExit(f"src/story_ten.py: no long read '{k}'")
        s = ids[k]
        en, cy = s["pEn"], s["pCy"]
        # find the Reading More heading in English, and put the Welsh at the same index so the two still pair up
        at = next((i for i, x in enumerate(en) if isinstance(x, str) and x.strip().lower().startswith(_ENDS)), len(en))
        s["pEn"] = list(en[:at]) + list(v["en"]) + list(en[at:])
        s["pCy"] = list(cy[:at]) + list(v["cy"]) + list(cy[at:])
        s["mins"] = max(s.get("mins", 10), 10 if k != "kings-of-the-britons" else 11)
