"""The old Welsh texts (src/welshtexts.py): the famous old poems on pages of their own.

Ifan (23 November 2026) said yes to giving the famous poems of the four ancient books their own guide pages: the
Gododdin and its gwarchanau, the Taliesin poems to Urien and of Arthur, the Myrddin poems of the Black Book, and the
poems of Llywarch Hen, Heledd and the Red Book. Until now they were printed in full only in the Library (Skene 1868)
and pointed to person or event pages.

Each poem is one file in src/famous_poems/ (fp_<id>.py) holding a dict P: id, en, cy, book ("aneirin", "taliesin",
"black" or "red"), num (Skene's number for the poem in that book), en/cy (titles), kindEn/kindCy, sumEn/sumCy, people,
links, guideEn and guideCy (the guide: "## heading" lines and paragraphs, with "!!POEM" where the whole poem goes), welsh
and english (the lines of
the poem, "" between verses), and optional refs (more reading) and cites. The Welsh is W. F. Skene's text (The Four
Ancient Books of Wales, vol. 2, 1868), mended by comparing five scans of it; the English is the translation printed in
vol. 1 (D. Silvan Evans for the Books of Aneirin, the Black Book and the Red Book, Robert Williams for the Book of
Taliesin). Both are out of copyright.
"""
import glob
import importlib.util
import os

from person_long_common import src
from poembox import full
from refs import P as _PR, B as _BK

_SK1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SK2 = "https://archive.org/details/fourancientbooks02skenuoft"
_EVA = "https://archive.org/details/facsimileandtext00anei"

CITES = {
    "ba-skene1": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 1",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The English translation of the Book of Aneirin, made by D. Silvan Evans.",
                     "Cyfieithiad Saesneg Llyfr Aneirin, gwaith D. Silvan Evans.", _SK1),
    "ba-skene2": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 2",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The Welsh text of the Book of Aneirin, printed from the manuscript, with notes.",
                     "Testun Cymraeg Llyfr Aneirin, wedi’i argraffu o’r llawysgrif, gyda nodiadau.", _SK2, lang="cy"),
    "ba-evans": src("Evans 1908", "Evans 1908", "Facsimile and Text of the Book of Aneirin",
                    "J. Gwenogvryn Evans, 1908", "J. Gwenogvryn Evans, 1908",
                    "The whole manuscript printed letter by letter, with pictures of its pages.",
                    "Y llawysgrif gyfan wedi’i hargraffu lythyren wrth lythyren, gyda lluniau o’i thudalennau.", _EVA, lang="cy"),
}

_SKENE = (_PR, "W. F. Skene (ed.), translations by D. Silvan Evans and Robert Williams", "The Four Ancient Books of Wales",
          "two volumes, Edmonston and Douglas, Edinburgh, 1868",
          "The Welsh text of the four books with an English translation and notes. The text this page prints.",
          "Testun Cymraeg y pedwar llyfr gyda chyfieithiad Saesneg a nodiadau. Y testun a argreffir ar y dudalen hon.", _SK1)

# book: (name EN, CY, cite keys (translation, Welsh), translator EN, CY, written EN, CY, kept EN, CY, picture, links, reading)
BOOKS = {
    "aneirin": ("the Book of Aneirin", "Llyfr Aneirin", ("ba-skene1", "ba-skene2"), "D. Silvan Evans", "D. Silvan Evans",
                "Written down about 1265", "Ysgrifennwyd tua 1265",
                "The Book of Aneirin (Cardiff MS 2.81), National Library of Wales", "Llyfr Aneirin (Caerdydd 2.81), Llyfrgell Genedlaethol Cymru",
                "g:trea-book-aneirin",
                [("book-aneirin.html", "The Book of Aneirin", "Llyfr Aneirin"), ("person-aneirin.html", "Aneirin", "Aneirin"),
                 ("texts.html#poems-aneirin", "Every poem of the Book of Aneirin", "Pob cerdd yn Llyfr Aneirin")],
                [(_PR, "J. Gwenogvryn Evans (ed.)", "Facsimile and Text of the Book of Aneirin", "Pwllheli, 1908",
                  "The manuscript printed letter by letter.", "Y llawysgrif wedi’i hargraffu lythyren wrth lythyren.", _EVA),
                 (_BK, "Ifor Williams (ed.)", "Canu Aneirin", "University of Wales Press, Cardiff, 1938",
                  "The Welsh edition of the whole book, with notes on every line.", "Golygiad Cymraeg o’r llyfr cyfan, gyda nodiadau ar bob llinell."),
                 (_BK, "A. O. H. Jarman (ed. and trans.)", "Aneirin: Y Gododdin", "Gomer, Llandysul, 1988",
                  "The poem edited with a modern English translation.", "Y gerdd wedi’i golygu gyda chyfieithiad Saesneg diweddar.")]),
    "taliesin": ("the Book of Taliesin", "Llyfr Taliesin", ("tl-skene1", "tl-skene2"), "Robert Williams of Rhydycroesau", "Robert Williams o Rydycroesau",
                 "Written down about 1350", "Ysgrifennwyd tua 1350",
                 "The Book of Taliesin (Peniarth 2), National Library of Wales", "Llyfr Taliesin (Peniarth 2), Llyfrgell Genedlaethol Cymru",
                 "g:trea-book-taliesin",
                 [("book-taliesin.html", "The Book of Taliesin", "Llyfr Taliesin"), ("person-taliesin.html", "Taliesin", "Taliesin"),
                  ("texts.html#poems-taliesin", "Every poem of the Book of Taliesin", "Pob cerdd yn Llyfr Taliesin")],
                 [(_PR, "J. Gwenogvryn Evans (ed.)", "Facsimile & Text of the Book of Taliesin", "Llanbedrog, 1910",
                   "The manuscript printed letter by letter.", "Y llawysgrif wedi’i hargraffu lythyren wrth lythyren.",
                   "https://archive.org/details/facsimiletextofb00evanuoft")]),
    "black": ("the Black Book of Carmarthen", "Llyfr Du Caerfyrddin", ("bb-skene1", "bb-skene2"), "D. Silvan Evans", "D. Silvan Evans",
              "Written down about 1250", "Ysgrifennwyd tua 1250",
              "The Black Book of Carmarthen (Peniarth 1), National Library of Wales", "Llyfr Du Caerfyrddin (Peniarth 1), Llyfrgell Genedlaethol Cymru",
              "g:trea-black-book",
              [("book-black.html", "The Black Book of Carmarthen", "Llyfr Du Caerfyrddin"),
               ("texts.html#poems-black", "Every poem of the Black Book", "Pob cerdd yn y Llyfr Du")],
              [(_PR, "J. Gwenogvryn Evans (ed.)", "The Black Book of Carmarthen", "Pwllheli, 1906",
                "The manuscript printed letter by letter.", "Y llawysgrif wedi’i hargraffu lythyren wrth lythyren.",
                "https://archive.org/details/blackbookofcarma00evanuoft"),
               (_BK, "A. O. H. Jarman (ed.)", "Llyfr Du Caerfyrddin", "University of Wales Press, Cardiff, 1982",
                "The whole book edited in Welsh, with notes on every poem.", "Y llyfr cyfan wedi’i olygu yn Gymraeg, gyda nodiadau ar bob cerdd.")]),
    "red": ("the Red Book of Hergest", "Llyfr Coch Hergest", ("rb-skene1", "rb-skene2"), "D. Silvan Evans", "D. Silvan Evans",
            "Written down about 1400", "Ysgrifennwyd tua 1400",
            "The Red Book of Hergest (Jesus College MS 111), Bodleian Library, Oxford", "Llyfr Coch Hergest (Llawysgrif Coleg Iesu 111), Llyfrgell Bodley, Rhydychen",
            "g:trea-red-book",
            [("book-red.html", "The Red Book of Hergest", "Llyfr Coch Hergest"),
             ("texts.html#poems-red", "Every poem of the Red Book", "Pob cerdd yn y Llyfr Coch")],
            [(_PR, "J. Gwenogvryn Evans (ed.)", "The Poetry in the Red Book of Hergest", "Llanbedrog, 1911",
              "The poems of the manuscript printed letter by letter.", "Cerddi’r llawysgrif wedi’u hargraffu lythyren wrth lythyren.",
              "https://archive.org/details/poetryinredbooko00evanuoft")]),
}


def _note(b):
    name_en, name_cy, (c1, c2), tr_en, tr_cy = BOOKS[b][:5]
    en = (f"The Cymraeg is printed as W. F. Skene printed it from {name_en} in 1868, in the old spelling of the scribe; the "
          "misreadings of the old scanned copies have been put right by comparing five scans of the same page. The English "
          f"beside it is the translation printed by Skene, made by {tr_en}. It keeps close to the words, and in the hardest "
          f"lines it can only guess, so scholars today read some lines differently.[[cite:{c1},{c2}]]")
    cy = (f"Mae’r Gymraeg wedi’i hargraffu fel yr argraffodd W. F. Skene hi o {('L' + name_cy[2:]) if name_cy.startswith('Ll') else name_cy} yn 1868, yn hen orgraff y copïydd; "
          "cywirwyd camddarlleniadau’r hen gopïau wedi’u sganio drwy gymharu pum sgan o’r un dudalen. Y Saesneg wrth ei hochr "
          f"yw’r cyfieithiad a argraffodd Skene, gwaith {tr_cy}. Mae’n cadw’n agos at y geiriau, ac yn y llinellau anoddaf ni "
          f"all ond dyfalu, felly mae ysgolheigion heddiw’n darllen rhai llinellau’n wahanol.[[cite:{c1},{c2}]]")
    return en, cy


FIGS, TEXTS, PAGES, REFS, POEMS = {}, [], {}, {}, {}
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "famous_poems")
for _f in sorted(glob.glob(os.path.join(_DIR, "fp_*.py"))):
    _spec = importlib.util.spec_from_file_location(os.path.basename(_f)[:-3], _f)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    p = _mod.P
    _id, b = p["id"], p["book"]
    POEMS[_id] = p
    name_en, name_cy, (c1, c2), _tre, _trc, d_en, d_cy, k_en, k_cy, pic, links, reading = BOOKS[b]
    CITES.update(p.get("cites", {}))
    fig = f"fp-{_id}"
    where = (f"{name_en[0].upper() + name_en[1:]}, poem {p['num']} in W. F. Skene, The Four Ancient Books of Wales, 1868",
             f"{name_cy}, cerdd {p['num']} yn W. F. Skene, The Four Ancient Books of Wales, 1868")
    FIGS[fig] = full((p["en"], p["cy"]), p["welsh"], p["english"], where, _SK2)
    TEXTS.append(dict(id=_id, en=p["en"], cy=p["cy"], date=d_en, dateCy=d_cy, era="medieval",
                      sumEn=p["sumEn"], sumCy=p["sumCy"], kept=(k_en, k_cy), pic=p.get("pic", pic)))
    nlines = sum(1 for x in p["welsh"] if x)
    ne, nc = _note(b)
    pen = [f"|| Book | {name_en[4:] if name_en.startswith('the ') else name_en}, poem {p['num']} in Skene’s edition",
           f"|| Kind | {p['kindEn']}", f"|| Length | {nlines} lines in Welsh"]
    pcy = [f"|| Llyfr | {name_cy}, cerdd {p['num']} yn argraffiad Skene",
           f"|| Math | {p['kindCy']}", f"|| Hyd | {nlines} o linellau yn Gymraeg"]
    PAGES[_id] = dict(pEn=pen + [f"!! {fig}" if x == "!!POEM" else x for x in p["guideEn"]] + ["## The text on this page", ne],
                      pCy=pcy + [f"!! {fig}" if x == "!!POEM" else x for x in p["guideCy"]] + ["## Y testun ar y dudalen hon", nc],
                      people=p.get("people", []), links=p.get("links", []) + links)
    REFS[f"text-{_id}"] = dict(dwb=p.get("dwb", []), items=[_SKENE] + reading + p.get("refs", []))
