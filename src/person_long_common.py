"""Shared helpers for the fuller person pages (src/person_long_*.py)."""
import json
import os

_LINKS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "source_links.json"), encoding="utf-8"))
C = "https://creativecommons.org/licenses/"
SA3, SA4, SA2, BY2, BY3, BY4 = (("CC BY-SA 3.0", C + "by-sa/3.0"), ("CC BY-SA 4.0", C + "by-sa/4.0"), ("CC BY-SA 2.0", C + "by-sa/2.0"),
                                ("CC BY 2.0", C + "by/2.0"), ("CC BY 3.0", C + "by/3.0"), ("CC BY 4.0", C + "by/4.0"))
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


def wp(title, slug, note_en, note_cy):
    """OLD: a chip for an English Wikipedia article. Do not use for anything new: Wikipedia is never a source on this
    site (EDITORIAL.md "No Wikipedia"), and the build stops on new ones. Kept only until the old chips are replaced."""
    return dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")


def dwb(pid, title, author, note_en, note_cy):
    """A chip for the person's Dictionary of Welsh Biography entry (the address comes from src/source_links.json)."""
    u = _LINKS.get(f"person:{pid}", {}).get("dwb")
    if not u:
        raise SystemExit(f"person_long: no Dictionary of Welsh Biography address for {pid} in source_links.json")
    return dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t=title,
                by=(f"{author}, Dictionary of Welsh Biography, National Library of Wales", f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
                note=(note_en, note_cy), url=u, url_cy=u.replace("https://biography.wales/", "https://bywgraffiadur.cymru/"))


def src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=None, lang="en"):
    """Any other source: a book, an old text, a museum or archive page."""
    d = dict(short=(short_en, short_cy), t=title, by=(by_en, by_cy), note=(note_en, note_cy), url=url)
    if lang:
        d["lang"] = lang
    return d
