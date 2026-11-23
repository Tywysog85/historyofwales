"""Companion introductions for the old-text pages (/en/texts/<id>, Ifan, 23 November 2026: never touch the old
translations; give each text a full introduction in the site's own voice before it).

Each src/textintro_<batch>.py holds INTRO["<text id>"] = dict(en=[...], cy=[...]) in the long-read codes ("## "
heading, paragraphs, [[cite:key]] sources) and its own CITES. An optional at=<n> puts the introduction after the first
n lines of the page (the same n in English and Welsh); without it, it goes straight after the page's opening fact rows
("|| "). src/welshtexts.py adds the lines to PAGES[<text id>] and the CITES to its own, so cites.py picks them up.
One file per helper batch, so no two helpers ever edit the same file.
"""
import glob
import importlib
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
MODS = [importlib.import_module(os.path.basename(f)[:-3]) for f in sorted(glob.glob(os.path.join(_HERE, "textintro_*.py")))]

INTRO, CITES = {}, {}
for _m in MODS:
    for _k, _v in _m.INTRO.items():
        if _k in INTRO:
            raise SystemExit(f"src/{_m.__name__}: text '{_k}' has two introductions")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        INTRO[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v


def _facts(lines):
    n = 0
    while n < len(lines) and lines[n].startswith("|| "):
        n += 1
    return n


def insert(page, intro):
    """The page (a PAGES entry) with the introduction put in after its fact rows, or after line `at`."""
    en, cy = list(page["pEn"]), list(page["pCy"])
    at = intro.get("at")
    a_en = _facts(en) if at is None else at
    a_cy = _facts(cy) if at is None else at
    if a_en != a_cy:
        raise SystemExit(f"src/textintro: the English and Welsh pages have different fact rows ({a_en}, {a_cy})")
    return dict(page, pEn=en[:a_en] + list(intro["en"]) + en[a_en:], pCy=cy[:a_cy] + list(intro["cy"]) + cy[a_cy:])
