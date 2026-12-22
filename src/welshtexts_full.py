"""The whole text of poems and texts whose pages had only a guide and a few quoted lines (Ifan, 18 November 2026:
"I need the description, the poem in Latin or Welsh, whatever it was originally in, and then the translation in English").

Each text is three files in src/poems_full/:
  <id>.cy    the original (Welsh, Latin ...), one line per line, a blank line between verses or paragraphs
  <id>.en    the English, the same way (same number of verses when it can be: the box then pairs them)
  <id>.json  {"title": [en, cy], "where": [en, cy], "url": scan link, "note": a key of NOTES or [en, cy], "mine": bool,
              "lang": "cy" or "la" (optional, default cy)}
"mine": true means the English is the site's own and the box says so (never "none was printed before": not proved, 22 Dec 2026).
The box goes at the end of the page text-<id>.html, under "The whole poem" (or "The whole text" when "prose": true).
"""
import json
import os

from poembox import full

_DIR = os.path.join(os.path.dirname(__file__), "poems_full")

NOTES = {
    "skene": ("The Welsh is printed as W. F. Skene printed it from the manuscript in 1868, in the old spelling of the scribe, "
              "checked against the other old printings. The English beside it is the translation made for Skene’s book. It keeps "
              "close to the words, and in the hardest lines it can only guess, so scholars today read some lines differently.[[cite:bb-skene1,bb-skene2]]",
              "Argreffir y Gymraeg fel yr argraffodd W. F. Skene hi o’r llawysgrif yn 1868, yn hen orgraff y copïydd, wedi’i "
              "gwirio yn erbyn yr hen argraffiadau eraill. Y Saesneg wrth ei hochr yw’r cyfieithiad a wnaed i lyfr Skene. Mae’n "
              "cadw’n agos at y geiriau, ac yn y llinellau anoddaf ni all ond dyfalu, felly mae ysgolheigion heddiw yn darllen rhai "
              "llinellau yn wahanol.[[cite:bb-skene1,bb-skene2]]"),
    "mine": ("The original is printed as it stands in the old printed edition named under the box, in its own spelling. The "
             "English beside it is my own: a plain, close rendering "
             "made for this page, and in the hardest lines a careful best reading.",
             "Argreffir y gwreiddiol fel y mae yn yr hen argraffiad a enwir dan y blwch, yn ei orgraff ei hun. "
             "Fy nghyfieithiad i yw’r Saesneg wrth ei ochr: trosiad plaen, agos a "
             "wnaed i’r dudalen hon, ac yn y llinellau anoddaf y darlleniad gorau y gallaf ei roi."),
}
_MINE_KEY = ("The whole poem: the original, then my English translation", "Y gerdd gyfan: y gwreiddiol, yna fy nghyfieithiad Saesneg")
_MINE_KEY_P = ("The whole text: the original, then my English translation", "Y testun cyfan: y gwreiddiol, yna fy nghyfieithiad Saesneg")
_OLD_KEY_P = ("The whole text: the original, then an old English translation", "Y testun cyfan: y gwreiddiol, yna hen gyfieithiad Saesneg")


def _read(i, ext):
    with open(os.path.join(_DIR, f"{i}.{ext}"), encoding="utf-8") as fh:
        txt = fh.read().strip("\n")
    return txt.split("\n") if txt.strip() else []      # an empty .en: the original is English, no translation


FIGS = {}
EXTRA = {}
BUTTON = {}   # "button": [en, cy] in the .json: the words of the "Read ... in full" button at the top (audit, 11 Dec 2026: Iolo's two poems)
for _f in sorted(os.listdir(_DIR)):
    if not _f.endswith(".json"):
        continue
    _id = _f[:-5]
    with open(os.path.join(_DIR, _f), encoding="utf-8") as _fh:
        _m = json.load(_fh)
    _cy, _en = _read(_id, "cy"), _read(_id, "en")
    _prose = _m.get("prose", False)
    _kw = {}
    if _m.get("mine"):
        _kw["key"] = _MINE_KEY_P if _prose else _MINE_KEY
    elif _prose:
        _kw["key"] = _OLD_KEY_P
    if _m.get("key"):      # "key": [en, cy]: the box's own first line, where the text is an extract, not a whole poem
        _kw["key"] = tuple(_m["key"])
    _lang = _m.get("lang", "cy")
    _lab = (("The original", "Y gwreiddiol") if _lang != "cy" else ("Cymraeg", "Y Gymraeg"), ("English", "Saesneg"))
    if not _en:      # written in English (Iolo's 1794 poems): one column, no translation
        _kw["key"] = ("The whole text, in English as it was written", "Y testun cyfan, yn Saesneg fel yr ysgrifennwyd ef")
        _lab = (("As printed", "Fel yr argraffwyd"), _lab[1])
    FIGS[f"wf-{_id}"] = full(tuple(_m["title"]), _cy, _en, tuple(_m["where"]), _m.get("url", ""), labels=_lab, olang=_lang, **_kw)
    _note = NOTES[_m["note"]] if isinstance(_m["note"], str) else tuple(_m["note"])
    _h = ("## The whole text", "## Y testun cyfan") if _prose else ("## The whole poem", "## Y gerdd gyfan")
    if _m.get("heading"):
        _h = ("## " + _m["heading"][0], "## " + _m["heading"][1])
    if _m.get("button"):
        BUTTON[_id] = tuple(_m["button"])
    EXTRA[_id] = ([_h[0], _note[0], f"!! wf-{_id}"], [_h[1], _note[1], f"!! wf-{_id}"])
