"""The manuscript itself, on the pages of old texts (Ifan, 18 November 2026: "can we use the manuscripts themselves and
put them on the pages?"). Each page in src/ms_images.json shows photographs of the manuscript pages that hold the text,
from the library that keeps it, with the shelf mark, the pages, the licence and a link to the library's own viewer. The
photographs are in src/static/manuscripts/ (web-sized from the libraries' IIIF images, fetched on Ifan's PC). Only
pictures whose licence allows a non-commercial site are used.
The introduction says nothing about whether or when a text was printed: that is history, and goes in PRINTED only with a
source that has been read (Ifan, 22 December 2026).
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


_AR = "https://archive.org/details/"
CITES = {
    "ms-evans-pen134": dict(
        short=("Evans, Report, 1899, p. 837", "Evans, Report, 1899, t. 837"),
        t="Peniarth MS 134 (Hengwrt MS 107): pedigrees, Llyfr Mawr Gruffudd Hiraethog",
        by=("J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, vol. I, part II: Peniarth, Historical Manuscripts Commission, 1899",
            "J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, cyf. I, rhan II: Peniarth, y Comisiwn Llawysgrifau Hanesyddol, 1899"),
        note=("Evans prints the Welsh of page 131 of the manuscript, with Iarddur’s line back to March son of Meirchion and the story of March’s ears (p. 837). John Rhŷs points to the same page in Celtic Folklore, 1901, vol. II, p. 573.",
              "Mae Evans yn argraffu Cymraeg tudalen 131 y llawysgrif, gydag ach Iarddur yn ôl at March fab Meirchion a hanes clustiau March (t. 837). Cyfeiria John Rhŷs at yr un dudalen yn Celtic Folklore, 1901, cyf. II, t. 573."),
        url=_AR + "cu31924091752034", lang="en"),
    "ms-phillimore-202": dict(
        short=("Phillimore, Y Cymmrodor VII, 1886", "Phillimore, Y Cymmrodor VII, 1886"),
        t="A Fragment from Hengwrt MS. No. 202",
        by=("Egerton G. B. Phillimore, Y Cymmrodor, vol. VII, Honourable Society of Cymmrodorion, 1886",
            "Egerton G. B. Phillimore, Y Cymmrodor, cyf. VII, Anrhydeddus Gymdeithas y Cymmrodorion, 1886"),
        note=("Section VIII, pp. 134–135, prints the Welsh signs for New Year’s Day on each day of the week, from leaves of the White Book of Rhydderch then kept as Hengwrt MS 202.",
              "Mae adran VIII, tt. 134–135, yn argraffu’r arwyddion Cymraeg at ddydd Calan ar bob diwrnod o’r wythnos, o ddail Llyfr Gwyn Rhydderch a gedwid bryd hynny fel Llsgr. Hengwrt 202."),
        url=_AR + "ycymmrodor07cymmuoft", lang="en"),
    "ms-stokes-1860": dict(
        short=("Bodleian Library, MS. Auct. F. 4. 32", "Llyfrgell Bodley, MS. Auct. F. 4. 32"),
        t="MS. Auct. F. 4. 32",
        by=("Medieval Manuscripts in Oxford Libraries, Bodleian Library", "Medieval Manuscripts in Oxford Libraries, Llyfrgell Bodley"),
        note=("The library’s catalogue lists the printings of the Old Welsh glosses in the book, among them Whitley Stokes in the Transactions of the Philological Society for 1860–1.",
              "Mae catalog y llyfrgell yn rhestru argraffiadau’r glosau Hen Gymraeg yn y llyfr, yn eu plith un Whitley Stokes yn Transactions of the Philological Society, 1860–1."),
        url="https://medieval.bodleian.ox.ac.uk/catalog/manuscript_675", lang="en"),
    "ms-myvyrian-cynddylan": dict(
        short=("Myvyrian Archaiology, 1870", "Myvyrian Archaiology, 1870"),
        t="Marwnad Cynddylan ab Cyndrwyn",
        by=("The Myvyrian Archaiology of Wales, ed. Owen Jones, Edward Williams and William Owen Pughe, second edition, Denbigh, 1870",
            "The Myvyrian Archaiology of Wales, gol. Owen Jones, Edward Williams a William Owen Pughe, ail argraffiad, Dinbych, 1870"),
        note=("A version of the elegy, with other readings at the foot of the page.", "Fersiwn o’r farwnad, gyda darlleniadau eraill wrth droed y dudalen."),
        url=_AR + "myvyrianarchaiol00jone", lang="cy"),
    "ms-pryse-lleucu": dict(
        short=("Evans, Some Specimens, Pryse edition, c. 1862", "Evans, Some Specimens, argraffiad Pryse, tua 1862"),
        t="Cywydd Marwnad Lleucu Llwyd",
        by=("Evan Evans, Some Specimens of the Poetry of the Ancient Welsh Bards, John Pryse, Llanidloes, about 1862",
            "Evan Evans, Some Specimens of the Poetry of the Ancient Welsh Bards, John Pryse, Llanidloes, tua 1862"),
        note=("The Welsh poem is on pp. 176–180, after an English prose version.", "Mae’r gerdd Gymraeg ar dt. 176–180, ar ôl fersiwn Saesneg mewn rhyddiaith."),
        url=_AR + "cu31924026877294", lang="en"),
    "ms-matthews-xxx": dict(
        short=("Gwaith Sion Cent, 1914, XXX", "Gwaith Sion Cent, 1914, XXX"),
        t="Myfyrdod ar y Byd, a’i Wagedd",
        by=("Gwaith Sion Cent, ed. Thomas Matthews, Cyfres y Fil, Ab Owen, Llanuwchllyn, 1914",
            "Gwaith Sion Cent, gol. Thomas Matthews, Cyfres y Fil, Ab Owen, Llanuwchllyn, 1914"),
        note=("Poem XXX, a version that opens ‘Pand angall na ddeallwn’.", "Cerdd XXX, fersiwn sy’n agor ‘Pand angall na ddeallwn’."),
        url="https://cy.wikisource.org/wiki/Gwaith_Sion_Cent_(testun_cyfansawdd)", lang="cy"),
    "ms-matthews-xxvii": dict(
        short=("Gwaith Sion Cent, 1914, XXVII", "Gwaith Sion Cent, 1914, XXVII"),
        t="Twyll y Byd",
        by=("Gwaith Sion Cent, ed. Thomas Matthews, Cyfres y Fil, Ab Owen, Llanuwchllyn, 1914",
            "Gwaith Sion Cent, gol. Thomas Matthews, Cyfres y Fil, Ab Owen, Llanuwchllyn, 1914"),
        note=("Poem XXVII, a version that opens ‘Pruddlawn fydd y corff priddlyd’.", "Cerdd XXVII, fersiwn sy’n agor ‘Pruddlawn fydd y corff priddlyd’."),
        url="https://cy.wikisource.org/wiki/Gwaith_Sion_Cent/Twyll_y_Byd", lang="cy"),
}

# Where a text was printed, for the pages that do not already say so just above. Each one read in its source on
# 22 December 2026. Never "first printed" unless that has been shown on its own evidence.
PRINTED = {
    "modron": (
        "The story was written in the inner margin of page 10 and the outer margin of page 11 of Peniarth MS 147. J. Gwenogvryn Evans printed the Welsh text in his Report on Manuscripts in the Welsh Language, volume I, part II (1899), page 911.[[cite:pt1222b-evans-pen147]]",
        "Ysgrifennwyd y stori ar ymyl fewnol tudalen 10 ac ar ymyl allanol tudalen 11 o Lawysgrif Peniarth 147. Argraffodd J. Gwenogvryn Evans y testun Cymraeg yn ei Report on Manuscripts in the Welsh Language, cyfrol I, rhan II (1899), tudalen 911.[[cite:pt1222b-evans-pen147]]"),
    "march": (
        "J. Gwenogvryn Evans printed the Welsh account of March’s ears from Peniarth MS 134 in his Report on Manuscripts in the Welsh Language, volume I, part II (1899), page 837.[[cite:ms-evans-pen134]]",
        "Argraffodd J. Gwenogvryn Evans yr hanes Cymraeg am glustiau March o Lawysgrif Peniarth 134 yn ei Report on Manuscripts in the Welsh Language, cyfrol I, rhan II (1899), tudalen 837.[[cite:ms-evans-pen134]]"),
    "auguries": (
        "Egerton Phillimore printed the Welsh text of the signs of the year in Y Cymmrodor, volume VII (1886), pages 134–135.[[cite:ms-phillimore-202]]",
        "Argraffodd Egerton Phillimore destun Cymraeg arwyddion y flwyddyn yn Y Cymmrodor, cyfrol VII (1886), tudalennau 134–135.[[cite:ms-phillimore-202]]"),
    "demensuris": (
        "Whitley Stokes published the Old Welsh glosses on weights and measures in 1860–61.[[cite:ms-stokes-1860]]",
        "Cyhoeddodd Whitley Stokes y glosau Hen Gymraeg ar bwysau a mesurau yn 1860–61.[[cite:ms-stokes-1860]]"),
    "cynddylan": (
        "A version of Marwnad Cynddylan was printed in The Myvyrian Archaiology of Wales and appears in its 1870 edition.[[cite:ms-myvyrian-cynddylan]]",
        "Argraffwyd fersiwn o Farwnad Cynddylan yn The Myvyrian Archaiology of Wales, ac fe’i ceir yn argraffiad 1870.[[cite:ms-myvyrian-cynddylan]]"),
    "lleucu-llwyd": (
        "A Welsh version of the elegy for Lleucu Llwyd was printed in the John Pryse edition of Some Specimens of the Poetry of the Ancient Welsh Bards, published around 1862.[[cite:ms-pryse-lleucu]]",
        "Argraffwyd fersiwn Gymraeg o’r farwnad i Leucu Llwyd yn argraffiad John Pryse o Some Specimens of the Poetry of the Ancient Welsh Bards, a gyhoeddwyd tua 1862.[[cite:ms-pryse-lleucu]]"),
    "byd-a-bywyd": (
        "Thomas Matthews printed a version of this poem under the title Myfyrdod ar y Byd, a’i Wagedd in Gwaith Sion Cent (1914).[[cite:ms-matthews-xxx]]",
        "Argraffodd Thomas Matthews fersiwn o’r gerdd hon o dan y teitl Myfyrdod ar y Byd, a’i Wagedd yn Gwaith Sion Cent (1914).[[cite:ms-matthews-xxx]]"),
    "gwagedd": (
        "A version of this poem appears under the title Twyll y Byd in Thomas Matthews’s edition of Gwaith Sion Cent (1914).[[cite:ms-matthews-xxvii]]",
        "Ceir fersiwn o’r gerdd hon o dan y teitl Twyll y Byd yn argraffiad Thomas Matthews o Gwaith Sion Cent (1914).[[cite:ms-matthews-xxvii]]"),
}

FIGS, EXTRA = {}, {}
for _id, _m in DATA.items():
    _imgs = "".join(f'<a href="{_e(_m["viewer"])}" target="_blank" rel="noopener"><img src="manuscripts/{_e(f)}" width="{w}" height="{h}" '
                    f'loading="lazy" alt="{_e(_m["credit"])}"></a>' for f, w, h in _m["files"])
    _l = _lic(_m["licence"])
    FIGS[f"ms-{_id}"] = (f'<figure class="msf"><div class="msf-imgs">{_imgs}</div>'
                         f'<figcaption>{_e(_m["credit"])}. {_bi(*_l)}. <a href="{_e(_m["viewer"])}" target="_blank" rel="noopener">'
                         f'{_bi("See the whole manuscript in the library’s viewer", "Gweld y llawysgrif gyfan yng ngwyliwr y llyfrgell")} ↗</a></figcaption></figure>')
    EXTRA[_id] = (
        [
            "## The manuscript",
            "Here is the manuscript itself, photographed by the library that keeps it. Tap a page to open the library’s own viewer, where you can turn the leaves and zoom in.",
            f"!! ms-{_id}",
        ],
        [
            "## Y llawysgrif",
            "Dyma’r llawysgrif ei hun mewn llun gan y llyfrgell sy’n ei chadw. Tapiwch dudalen i agor gwyliwr y llyfrgell ei hun, lle gallwch droi’r dail a chwyddo.",
            f"!! ms-{_id}",
        ],
    )
for _id, _p in PRINTED.items():  # the printing first, then the manuscript
    for _side, _line in zip(EXTRA[_id], _p):
        _side.insert(1, _line)

CSS = """
/* manuscript pages (src/ms_images.py) */
.prose figure.msf { margin: 1.6rem 0 2rem }
.prose .msf-imgs { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: .8rem }
.prose .msf-imgs img { width: 100%; height: auto; border-radius: 10px; border: 1px solid var(--line); background: #fff }
.prose figure.msf figcaption { margin-top: .6rem; font-size: .85rem; color: var(--muted) }
"""
