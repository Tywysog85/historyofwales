"""The whole text of poems and texts whose pages had only a guide and a few quoted lines (Ifan, 18 November 2026:
"I need the description, the poem in Latin or Welsh, whatever it was originally in, and then the translation in English").

Each text is two plain files in src/poems_full/: <id>.cy (the original, one line per line, a blank line between verses)
and <id>.en (the English, the same way). WORKS[id] says where they come from. "mine" means there was no English
printed before 1925, so the English is the site's own, and the box says so. The box goes at the end of the text's
page (text-<id>.html) under "The whole poem", with a note on the edition.
"""
import os

from poembox import full

_DIR = os.path.join(os.path.dirname(__file__), "poems_full")

# id: (title (en, cy), source line (en, cy), link to the scan, cites, note (en, cy), mine)
_SK = ("The Four Ancient Books of Wales, W. F. Skene, 1868: Welsh text vol. 2, translation by D. Silvan Evans vol. 1",
       "The Four Ancient Books of Wales, W. F. Skene, 1868: y testun Cymraeg yng nghyfrol 2, cyfieithiad D. Silvan Evans yng nghyfrol 1")
_SK_NOTE = ("The Welsh is printed as W. F. Skene printed it from the manuscript in 1868, in the old spelling of the scribe, "
            "checked against J. Gwenogvryn Evans’s letter-by-letter printing of 1906. The English beside it is the translation "
            "made for Skene by D. Silvan Evans. It keeps close to the words, and in the hardest lines it can only guess, so "
            "scholars today read some lines differently.[[cite:bb-skene1,bb-skene2,bb-evans]]",
            "Argreffir y Gymraeg fel yr argraffodd W. F. Skene hi o’r llawysgrif yn 1868, yn hen orgraff y copïydd, wedi’i "
            "gwirio yn erbyn argraffiad llythyren-wrth-lythyren J. Gwenogvryn Evans yn 1906. Y Saesneg wrth ei hochr yw’r "
            "cyfieithiad a wnaed i Skene gan D. Silvan Evans. Mae’n cadw’n agos at y geiriau, ac yn y llinellau anoddaf ni all "
            "ond dyfalu, felly mae ysgolheigion heddiw yn darllen rhai llinellau yn wahanol.[[cite:bb-skene1,bb-skene2,bb-evans]]")
_MINE_KEY = ("The whole poem: the Welsh, then my English translation", "Y gerdd gyfan: y Gymraeg, yna fy nghyfieithiad Saesneg")

WORKS = {
    "graves": (("The Stanzas of the Graves, all 73 verses", "Englynion y Beddau, y 73 pennill i gyd"),
               ("Black Book of Carmarthen 19. " + _SK[0], "Llyfr Du Caerfyrddin 19. " + _SK[1]),
               "https://archive.org/details/fourancientbooks02skenuoft", _SK_NOTE, False),
}


def _read(i, ext):
    with open(os.path.join(_DIR, f"{i}.{ext}"), encoding="utf-8") as fh:
        return fh.read().strip("\n").split("\n")


FIGS = {}
EXTRA = {}
for _id, (_title, _where, _url, _note, _mine) in WORKS.items():
    _cy, _en = _read(_id, "cy"), _read(_id, "en")
    _kw = dict(key=_MINE_KEY) if _mine else {}
    FIGS[f"wf-{_id}"] = full(_title, _cy, _en, _where, _url, **_kw)
    EXTRA[_id] = (["## The whole poem", _note[0], f"!! wf-{_id}"],
                  ["## Y gerdd gyfan", _note[1], f"!! wf-{_id}"])
