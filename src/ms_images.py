"""The manuscript itself, on pages of texts that were never printed before about 1925 (Ifan, 18 November 2026: "can we
use the manuscripts themselves and put them on the pages?"). Each page in src/ms_images.json shows photographs of the
manuscript pages that hold the text, from the library that keeps it, with the shelf mark, the pages, the licence and a
link to the library's own viewer. The photographs are in src/static/manuscripts/ (web-sized from the libraries' IIIF
images, fetched on Ifan's PC). Only pictures whose licence allows a non-commercial site are used.
"""
import json
import os

from poembox import _bi, _e

with open(os.path.join(os.path.dirname(__file__), "ms_images.json"), encoding="utf-8") as _fh:
    DATA = json.load(_fh)


def _lic(s):
    s = s.lower()
    if "by-nc" in s:
        return ("Licence: CC BY-NC 4.0", "Trwydded: CC BY-NC 4.0")
    if "cc by" in s:
        return ("Licence: CC BY 4.0", "Trwydded: CC BY 4.0")
    if "public" in s:
        return ("Public domain", "Parth cyhoeddus")
    return ("Shown with the library’s leave for non-commercial use", "Dangosir gyda chaniatâd y llyfrgell at ddefnydd anfasnachol")


# Texts that were printed before 1925 after all (21 Dec 2026 audit, D53): plain wording, no "no printing found" claim.
PLAIN = {"amlyn", "branhorn"}

FIGS, EXTRA = {}, {}
for _id, _m in DATA.items():
    _imgs = "".join(f'<a href="{_e(_m["viewer"])}" target="_blank" rel="noopener"><img src="manuscripts/{_e(f)}" width="{w}" height="{h}" '
                    f'loading="lazy" alt="{_e(_m["credit"])}"></a>' for f, w, h in _m["files"])
    _l = _lic(_m["licence"])
    FIGS[f"ms-{_id}"] = (f'<figure class="msf"><div class="msf-imgs">{_imgs}</div>'
                         f'<figcaption>{_e(_m["credit"])}. {_bi(*_l)}. <a href="{_e(_m["viewer"])}" target="_blank" rel="noopener">'
                         f'{_bi("See the whole manuscript in the library’s viewer", "Gweld y llawysgrif gyfan yng ngwyliwr y llyfrgell")} ↗</a></figcaption></figure>')
    if _id in PLAIN:
        EXTRA[_id] = (["## The manuscript",
                       "Here is the manuscript itself, photographed by the library that keeps it. Tap a page to open the "
                       "library’s own viewer, where you can turn the leaves and zoom in.", f"!! ms-{_id}"],
                      ["## Y llawysgrif",
                       "Dyma’r llawysgrif ei hun mewn llun gan y llyfrgell sy’n ei chadw. Tapiwch dudalen i agor gwyliwr y "
                       "llyfrgell ei hun, lle gallwch droi’r dail a chwyddo.", f"!! ms-{_id}"])
        continue
    EXTRA[_id] = (["## The manuscript",
                   "No printing of this text from before about 1925 has been found, so here is the manuscript itself: the "
                   "page or pages where the scribe wrote it, photographed by the library that keeps it. Tap a page to open the "
                   "library’s own viewer, where you can turn the leaves and zoom in.", f"!! ms-{_id}"],
                  ["## Y llawysgrif",
                   "Ni chafwyd argraffiad o’r testun hwn o cyn tua 1925, felly dyma’r llawysgrif ei hun: y dudalen neu’r "
                   "tudalennau lle’i hysgrifennodd y copïydd, wedi’u tynnu gan y llyfrgell sy’n ei chadw. Tapiwch dudalen i "
                   "agor gwyliwr y llyfrgell ei hun, lle gallwch droi’r dail a chwyddo.", f"!! ms-{_id}"])

CSS = """
/* manuscript pages (src/ms_images.py) */
.prose figure.msf { margin: 1.6rem 0 2rem }
.prose .msf-imgs { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: .8rem }
.prose .msf-imgs img { width: 100%; height: auto; border-radius: 10px; border: 1px solid var(--line); background: #fff }
.prose figure.msf figcaption { margin-top: .6rem; font-size: .85rem; color: var(--muted) }
"""
