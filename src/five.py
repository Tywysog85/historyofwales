"""The five-minute floor (Ifan, 23 November 2026: "Make sure every page on the site is at least a 5 minute read before
expanding the pages to 10 minutes plus").

Each src/five_<batch>.py holds ADD["<kind>:<key>"] = dict(en=[...], cy=[...]) in the long-read format (paragraphs,
"## " headings, [[cite:...]] marks) and its own CITES. <kind> is person (person id), event (English event title),
place (place id), town (town-<slug>), battle (battle id), book (book id), legend (legend id), realm (kingdom id, the
/kings/ pages), saints (region id), trail (trail id) or text (old text id, src/welshtexts.py): the page's name in its address for the last five. The text is
added to the end of that page's write-up by its own loader (person_long, event_long, place_long, town_long,
battle_long, book_rich, legend_rich, realm_rich, saints_rich, trail_rich); CITES are added in src/cites.py.
One file per helper batch, so no two helpers ever edit the same file. A five_ten*.py file may add to a page an earlier
file topped up (its lines go after the earlier ones).
"""
import glob
import importlib
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
MODS = [importlib.import_module(os.path.basename(f)[:-3]) for f in sorted(glob.glob(os.path.join(_HERE, "five_*.py")))]

KINDS = ("person", "event", "place", "town", "battle", "book", "legend", "realm", "saints", "trail", "text", "mabinogion", "battle-new")
ADD, CITES = {}, {}
for _m in MODS:
    for _k, _v in _m.ADD.items():
        if _k in ADD and _m.__name__.startswith("five_ten") and len(_v["en"]) == len(_v["cy"]):
            # the ten-minute files (top searched pages, 25 Nov 2026) carry on a page an earlier file topped up
            ADD[_k] = dict(en=list(ADD[_k]["en"]) + list(_v["en"]), cy=list(ADD[_k]["cy"]) + list(_v["cy"]))
            continue
        if _k in ADD:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' is topped up twice")
        if ":" not in _k or _k.split(":", 1)[0] not in KINDS:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' must start with one of {KINDS} and a colon")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        ADD[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v


# Woven pages (Ifan, 2 and 3 December 2026: pages must flow like a book). A src/woven_*.py file holds
# WOVEN["<kind>:<key>"] = dict(en=[...], cy=[...]): the page's WHOLE write-up, its old text and every top-up rewritten
# as one story in chapters. Its top-ups above are then dropped, and weave() puts the woven text in place of the old.
WOVEN = {}
for _f in sorted(glob.glob(os.path.join(_HERE, "woven_*.py"))):
    _m = importlib.import_module(os.path.basename(_f)[:-3])
    for _k, _v in _m.WOVEN.items():
        if _k in WOVEN:
            raise SystemExit(f"src/{_m.__name__}: '{_k}' is woven twice")
        if _k.split(":", 1)[0] not in ("person", "event", "town", "battle", "place", "legend", "realm", "book", "mabinogion", "text"):
            raise SystemExit(f"src/{_m.__name__}: '{_k}': only person, event, town, battle, place, legend, realm, book, mabinogion and text pages can be woven")
        if len(_v["en"]) != len(_v["cy"]):
            raise SystemExit(f"src/{_m.__name__}: '{_k}' has {len(_v['en'])} English lines and {len(_v['cy'])} Welsh")
        WOVEN[_k] = _v
    for _k, _v in getattr(_m, "CITES", {}).items():
        if _k in CITES:
            raise SystemExit(f"src/{_m.__name__}: source key '{_k}' is used twice")
        CITES[_k] = _v


def adds(kind):
    """{key: dict(en, cy)} for one kind of page (not the woven ones: their top-ups are in their woven text)."""
    p = kind + ":"
    return {k[len(p):]: v for k, v in ADD.items() if k.startswith(p) and k not in WOVEN}


def woven(kind):
    """{key: dict(en, cy)}: the woven write-ups of one kind (7 Dec 2026: place, legend, realm, book, mabinogion and text
    pages too; each module puts them in place of its own text, see SKILLS.md "Weaving more kinds of page")."""
    p = kind + ":"
    return {k[len(p):]: v for k, v in WOVEN.items() if k.startswith(p)}


def weave(long, kind, where):
    """Put each woven write-up of this kind in place of the page's old text (keeping its pictures and reading list)."""
    p = kind + ":"
    for k, v in WOVEN.items():
        if k.startswith(p):
            key = k[len(p):]
            if key not in long and kind == "person":
                long[key] = dict(figs={})
            if key not in long:
                raise SystemExit(f"src/woven_*.py: {kind} '{key}' has no write-up in {where}")
            long[key] = dict(long[key], en=list(v["en"]), cy=list(v["cy"]), **({"refs": v["refs"]} if v.get("refs") else {}))


def append(long, kind, where):
    """Add each top-up of this kind to the end of long[key]; stop the build if the page is not there.
    Kind "battle-new" (30 Nov 2026) is a whole write-up for a battle that had none, with optional figs/refs."""
    if kind == "battle":
        for k, v in adds("battle-new").items():
            if k in long:
                raise SystemExit(f"src/five_*.py: battle-new '{k}' already has a write-up in {where}; use battle")
            long[k] = dict(en=list(v["en"]), cy=list(v["cy"]), figs=v.get("figs") or {}, refs=v.get("refs") or [])
    for k, v in adds(kind).items():
        if k not in long:
            raise SystemExit(f"src/five_*.py: {kind} '{k}' has no write-up in {where} to add to")
        long[k] = dict(long[k], en=_before_more(long[k]["en"], v["en"], "## More to Read"),
                       cy=_before_more(long[k]["cy"], v["cy"], "## Rhagor i’w Ddarllen"))


def _before_more(old, new, head):
    """Put a top-up before the page's closing "More to Read" links (some castle pages end with them), else at the end."""
    old = list(old)
    if head in old:
        i = old.index(head)
        return old[:i] + list(new) + old[i:]
    return old + list(new)


def merge(add, kind, en="en", cy="cy"):
    """Add each top-up of this kind to the end of add[key] (an ADD or RICH table of the rich-line pages)."""
    for k, v in adds(kind).items():
        o = add.setdefault(k, {en: [], cy: []})
        o[en] = list(o.get(en, [])) + list(v["en"])
        o[cy] = list(o.get(cy, [])) + list(v["cy"])
