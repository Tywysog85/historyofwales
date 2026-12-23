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
        t="Marwnad Cynddylan (Meigant ai Cant)",
        by=("The Myvyrian Archaiology of Wales, ed. Owen Jones, Edward Williams and William Owen Pughe, second edition, Denbigh, 1870",
            "The Myvyrian Archaiology of Wales, gol. Owen Jones, Edward Williams a William Owen Pughe, ail argraffiad, Dinbych, 1870"),
        note=("A version of the elegy, beginning on p. 121 and given there to Meigant, with other readings at the foot of the page.",
              "Fersiwn o’r farwnad, yn dechrau ar d. 121 ac wedi’i phriodoli yno i Feigant, gyda darlleniadau eraill wrth droed y dudalen."),
        url=_AR + "myvyrianarchaiol00jone", lang="cy"),
    "ms-pryse-lleucu": dict(
        short=("Evans, Some Specimens, Pryse edition, c. 1862", "Evans, Some Specimens, argraffiad Pryse, tua 1862"),
        t="Cywydd Marwnad Lleucu Llwyd",
        by=("Evan Evans, Some Specimens of the Poetry of the Ancient Welsh Bards, John Pryse, Llanidloes, about 1862",
            "Evan Evans, Some Specimens of the Poetry of the Ancient Welsh Bards, John Pryse, Llanidloes, tua 1862"),
        note=("The Welsh poem is on pp. 176–180, after an English prose version.", "Mae’r gerdd Gymraeg ar dudalennau 176–180, ar ôl fersiwn Saesneg mewn rhyddiaith."),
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
    "ms-graves-sion": dict(
        short=("Graves, Welsh Poetry Old and New, 1912, pp. 37–39", "Graves, Welsh Poetry Old and New, 1912, tt. 37–39"),
        t="The Elegy on Sion Glyn, a Child of Five Years of Age",
        by=("Alfred Perceval Graves, Welsh Poetry Old and New, in English Verse, London, Longmans, Green and Co., 1912",
            "Alfred Perceval Graves, Welsh Poetry Old and New, in English Verse, Llundain, Longmans, Green and Co., 1912"),
        note=("The elegy in English verse, pp. 37–39.", "Y farwnad ar fydr yn Saesneg, tt. 37–39."),
        url=_AR + "welshpoetryoldne00graviala", lang="en"),
    "ms-tatlock-troelus": dict(
        short=("Tatlock, Modern Language Review, 1915", "Tatlock, Modern Language Review, 1915"),
        t="The Welsh “Troilus and Cressida” and Its Relation to the Elizabethan Drama",
        by=("John S. P. Tatlock, The Modern Language Review, vol. 10, no. 3, July 1915, pp. 265–282",
            "John S. P. Tatlock, The Modern Language Review, cyf. 10, rhif 3, Gorffennaf 1915, tt. 265–282"),
        note=("The opening scenes in English, pp. 269–275.", "Y golygfeydd agoriadol yn Saesneg, tt. 269–275."),
        url="https://www.jstor.org/stable/3712619", lang="en"),
    "ms-evans-mostyn148": dict(
        short=("Evans, Report, 1898, p. 210", "Evans, Report, 1898, t. 210"),
        t="Mostyn MS 148: Cywyddau",
        by=("J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, vol. I, part I: Mostyn, Historical Manuscripts Commission, 1898",
            "J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, cyf. I, rhan I: Mostyn, y Comisiwn Llawysgrifau Hanesyddol, 1898"),
        note=("Page 698 of the manuscript: the opening and closing lines of the cywydd asking Huw Pilstwn of Maelor for the song thrush for Mr Ifans, with Gruffudd Hiraethog’s name (p. 210).",
              "Tudalen 698 y llawysgrif: llinellau cyntaf ac olaf y cywydd yn gofyn i Huw Pilstwn o Faelor am y ceiliog bronfraith dros Mr Ifans, gydag enw Gruffudd Hiraethog (t. 210)."),
        url=_AR + "cu31924091752034", lang="en"),
}


def _evans2(ms, p, ms_p, en, cy):
    """J. Gwenogvryn Evans's Report, vol. II part II (1903): the Llanstephan manuscripts."""
    return dict(short=(f"Evans, Report, 1903, p. {p}", f"Evans, Report, 1903, t. {p}"), t=f"Llanstephan MS {ms}, {ms_p}",
                by=("J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, vol. II, part II, Historical Manuscripts Commission, 1903",
                    "J. Gwenogvryn Evans, Report on Manuscripts in the Welsh Language, cyf. II, rhan II, y Comisiwn Llawysgrifau Hanesyddol, 1903"),
                note=(en, cy), url=_AR + "reportonmanuscri22grea", lang="en")


CITES["ms-evans-mostyn158"] = dict(
    CITES["ms-evans-mostyn148"], t="Mostyn MS 158: Ellis Griffith’s history",
    short=("Evans, Report, 1898, Mostyn MS 158", "Evans, Report, 1898, Llsgr. Mostyn 158"),
    note=("Extracts in the Welsh of the chronicle, with Owain Glyndŵr’s rising on p. 220 onwards; the introduction, pp. viii–x, gives passages on Wales under Henry VIII in English.",
          "Darnau yng Nghymraeg y cronicl, gyda gwrthryfel Owain Glyndŵr o d. 220 ymlaen; mae’r rhagymadrodd, tt. viii–x, yn rhoi darnau am Gymru dan Harri VIII yn Saesneg."))
CITES["ms-evans-llan7"] = _evans2(7, 439, "p. 293", "The opening and closing lines of the elegy for Siôn (p. 439).", "Llinellau cyntaf ac olaf y farwnad i Siôn (t. 439).")
CITES["ms-evans-llan27"] = _evans2(27, 461, "f. 163v", "The first englyn of Addaon’s counsel and lines from its end (p. 461).", "Englyn cyntaf Cyngor Addaon a llinellau o’i ddiwedd (t. 461).")
CITES["ms-evans-llan28"] = _evans2(28, 462, "p. 8", "The opening words of the list of the twenty-four knights (p. 462).", "Geiriau agoriadol rhestr y pedwar marchog ar hugain (t. 462).")
CITES["ms-evans-llan52"] = _evans2(52, 532, "p. 56", "Extracts from another copy of the list: the three golden-tongued knights and the names of Arthur’s weapons (p. 532).",
                                   "Darnau o gopi arall o’r rhestr: y tri marchog aur eu tafodau ac enwau arfau Arthur (t. 532).")

# Sources for Ifan’s fourth list of manuscript corrections (23 December 2026), shared by every page that needs them.
CITES.update({
    "ms-apocryffa-cent": dict(
        short=("Bryant-Quinn, Apocryffa Siôn Cent, 2004", "Bryant-Quinn, Apocryffa Siôn Cent, 2004"),
        t="Apocryffa Siôn Cent",
        by=("M. Paul Bryant-Quinn (ed.), University of Wales Centre for Advanced Welsh and Celtic Studies, 2004",
            "M. Paul Bryant-Quinn (gol.), Canolfan Uwchefrydiau Cymreig a Cheltaidd Prifysgol Cymru, 2004"),
        note=("A scholarly edition of poems attributed to Siôn Cent that cannot be accepted into the canon of his authentic works.",
              "Golygiad ysgolheigaidd o gerddi a briodolir i Siôn Cent nad oes modd eu derbyn i ganon ei waith dilys."),
        url="https://research.aber.ac.uk/en/publications/apocryffa-si%C3%B4n-cent/", lang="cy"),
    "ms-nlw-llan28": dict(
        short=("NLW catalogue, Llanstephan MS 28", "Catalog LlGC, Llawysgrif Llansteffan 28"),
        t="Llanstephan MS 28: Theology, Cerdd Dafod, &c.",
        by=("National Library of Wales",
            "Llyfrgell Genedlaethol Cymru"),
        note=("The library’s catalogue gives the manuscript the bracketed dates 1455–1456.",
              "Mae catalog y llyfrgell yn rhoi’r dyddiadau 1455–1456 mewn bachau i’r llawysgrif."),
        url="https://archifau.llyfrgell.cymru/index.php/theology-cerdd-dafod-c", lang="en"),
    "ms-nlw-peniarth-1904": dict(
        short=("NLW Archives, Peniarth Manuscripts", "Archifau LlGC, Llawysgrifau Peniarth"),
        t="Peniarth Manuscripts Collection",
        by=("National Library of Wales",
            "Llyfrgell Genedlaethol Cymru"),
        note=("The library’s own history of the collection: the agreement with Sir John Williams was made in May 1904, and in February 1909 the greater part of the collection, with all the Hengwrt manuscripts, was transferred to the National Library.",
              "Hanes y casgliad gan y llyfrgell ei hun: gwnaed y cytundeb â Syr John Williams ym mis Mai 1904, ac ym mis Chwefror 1909 trosglwyddwyd y rhan fwyaf o’r casgliad, gyda holl lawysgrifau Hengwrt, i’r Llyfrgell Genedlaethol."),
        url="https://archifau.llyfrgell.cymru/index.php/peniarth-manuscripts-collection", lang="en"),
    "ms-breeze-arfderydd": dict(
        short=("Breeze, British Battles 493–937, 2020", "Breeze, British Battles 493–937, 2020"),
        t="573: Legends of Merlin at Arfderydd or Arthuret, Cumbria",
        by=("Andrew Breeze, British Battles 493–937: Mount Badon to Brunanburh, Anthem Press, 2020, pp. 25–34",
            "Andrew Breeze, British Battles 493–937: Mount Badon to Brunanburh, Anthem Press, 2020, tt. 25–34"),
        note=("The Harleian annals name only the battle; the sons of Eliffer and the death of Gwenddolau come in the later version, National Archives MS E 164/1.",
              "Enw’r frwydr yn unig sydd yn annales Harley; daw meibion Eliffer a marwolaeth Gwenddolau yn y fersiwn ddiweddarach, Llawysgrif E 164/1 yr Archifau Gwladol."),
        url="https://www.cambridge.org/core/books/abs/british-battles-493937/573-legends-of-merlin-at-arfderydd-or-arthuret-cumbria/C1EB5FB46F82422A6FC781AB30CACBB6", lang="en"),
    "ms-falileyev-mensuris": dict(
        short=("Falileyev, Llawlyfr Hen Gymraeg, 2016", "Falileyev, Llawlyfr Hen Gymraeg, 2016"),
        t="Llawlyfr Hen Gymraeg",
        by=("Alexander Falileyev, ed. Simon Rodway, 2016, pp. 14–15 and 22",
            "Alexander Falileyev, gol. Simon Rodway, 2016, tt. 14–15 a 22"),
        note=("The Old Welsh glosses printed and explained: the birds on folio 22v and the thumb and fingers on 23r, with teir petguared part unc read as three quarters of an ounce and the difficulties of the passage noted.",
              "Y glosau Hen Gymraeg wedi’u hargraffu a’u hesbonio: yr adar ar ffolio 22v a’r bawd a’r bysedd ar 23r, gyda teir petguared part unc yn cael ei ddehongli fel tri chwarter owns a nodyn ar anawsterau’r darn."),
        url="https://pure.aber.ac.uk/ws/files/7437551/7756846_original.pdf", lang="cy"),
    "ms-nlw-pen134": dict(
        short=("NLW catalogue, Peniarth MS 134", "Catalog LlGC, Llawysgrif Peniarth 134"),
        t="Llyfr Mawr Gruffudd Hiraethog",
        by=("National Library of Wales",
            "Llyfrgell Genedlaethol Cymru"),
        note=("The library’s catalogue dates the manuscript about 1550–1564; its dated entries run from 1550 to 1558, with additions in later hands.",
              "Mae catalog y llyfrgell yn dyddio’r llawysgrif tua 1550–1564; mae’r cofnodion dyddiedig yn rhedeg o 1550 hyd 1558, gydag ychwanegiadau mewn llaw ddiweddarach."),
        url="https://archives.library.wales/index.php/llyfr-mawr-gruffudd-hiraethog", lang="en"),
    "ms-booth-amlyn": dict(
        short=("Booth-Cockcroft, thesis, Glasgow, 2024", "Booth-Cockcroft, traethawd, Glasgow, 2024"),
        t="Llyfr Coch Hergest: studies in text and manuscript context",
        by=("Myra Booth-Cockcroft, PhD thesis, University of Glasgow, 2024",
            "Myra Booth-Cockcroft, traethawd PhD, Prifysgol Glasgow, 2024"),
        note=("The closing note of the Welsh Amlyn ac Amig, with the year 1123 and the death of St Bernard of Clairvaux.",
              "Nodyn clo yr Amlyn ac Amig Cymraeg, gyda’r flwyddyn 1123 a marwolaeth Sant Bernard o Clairvaux."),
        url="https://theses.gla.ac.uk/84371/", lang="en"),
    "ms-ccel-bernard": dict(
        short=("St Bernard of Clairvaux, CCEL", "Sant Bernard o Clairvaux, CCEL"),
        t="Bernard of Clairvaux",
        by=("Christian Classics Ethereal Library",
            "Christian Classics Ethereal Library"),
        note=("A short life of St Bernard, abbot of Clairvaux, who died on 20 August 1153.",
              "Bywyd byr Sant Bernard, abad Clairvaux, a fu farw ar 20 Awst 1153."),
        url="https://www.ccel.org/ccel/bernard", lang="en"),
    "ms-bartrum-thirteen": dict(
        short=("Bartrum, The Thirteen Treasures, 1963", "Bartrum, The Thirteen Treasures, 1963"),
        t="The Thirteen Treasures of the Island of Britain",
        by=("P. C. Bartrum, Études celtiques, 10 (1963)",
            "P. C. Bartrum, Études celtiques, 10 (1963)"),
        note=("Bartrum’s study of the copies of the list. He treats Edward Jones’s printed version as a composite text.",
              "Astudiaeth Bartrum o gopïau’r rhestr. Mae’n trin fersiwn brintiedig Edward Jones fel testun cyfansawdd."),
        url="https://www.persee.fr/doc/ecelt_0373-1928_1963_num_10_2_1372", lang="en"),
    "ms-guest-1849-treasures": dict(
        short=("Guest, The Mabinogion, vol. II, 1849", "Guest, The Mabinogion, cyf. II, 1849"),
        t="The Mabinogion, volume II: the Thirteen Treasures",
        by=("Lady Charlotte Guest, 1849, pp. 353–355",
            "Yr Arglwyddes Charlotte Guest, 1849, tt. 353–355"),
        note=("The list in Welsh, followed by her English translation.",
              "Y rhestr yn Gymraeg, wedi’i dilyn gan ei chyfieithiad Saesneg."),
        url="https://archive.org/details/b22012515_0004", lang="en"),
    "ms-lampitt-talgarth": dict(
        short=("Lampitt, The ‘French of Wales’?", "Lampitt, The ‘French of Wales’?"),
        t="The ‘French of Wales’? Possibilities, Approaches, Implications",
        by=("Matthew Lampitt, University of Cambridge repository",
            "Matthew Lampitt, ystorfa Prifysgol Caergrawnt"),
        note=("Reports Brynley F. Roberts’s case for Rhys ap Tomas, probably Hopcyn’s brother, as patron of the Red Book of Talgarth: his name is in five Latin prayers in the book.",
              "Yn adrodd dadl Brynley F. Roberts dros Rys ap Tomas, brawd Hopcyn yn ôl pob tebyg, fel noddwr Llyfr Coch Talgarth: mae ei enw mewn pum gweddi Ladin yn y llyfr."),
        url="https://api.repository.cam.ac.uk/server/api/core/bitstreams/36891251-b589-478a-aed8-7a38afb718b3/content", lang="en"),
    "ms-nlw-yny-lhyvyr": dict(
        short=("NLW, Yny lhyvyr hwnn", "LlGC, Yny lhyvyr hwnn"),
        t="Yny lhyvyr hwnn, 1546",
        by=("National Library of Wales",
            "Llyfrgell Genedlaethol Cymru"),
        note=("The earliest known printed book in Cymraeg, the work of Sir John Prise, published in 1546.",
              "Y llyfr printiedig Cymraeg cynharaf y gwyddys amdano, gwaith Syr Siôn Prys, a gyhoeddwyd yn 1546."),
        url="https://www.library.wales/discover-learn/digital-exhibitions/printed-material/yny-lhyvyr-hwnn", lang="en"),
    "ms-callander-troelus": dict(
        short=("Callander, NLW Journal XXXVII.2, 2019", "Callander, Cylchgrawn LlGC XXXVII.2, 2019"),
        t="Troelus a Chressyd: A Translation of the Welsh Adaptation of Troilus and Criseyde",
        by=("David Callander, National Library of Wales Journal, XXXVII.2 (2019), pp. 15–73",
            "David Callander, Cylchgrawn Llyfrgell Genedlaethol Cymru, XXXVII.2 (2019), tt. 15–73"),
        note=("The whole play in English, with an introduction on its date, its printed source and the two stages of John Jones’s copy.",
              "Y ddrama gyfan yn Saesneg, gyda rhagymadrodd ar ei dyddiad, ei ffynhonnell brintiedig a dau gyfnod copi John Jones."),
        url="https://www.llyfrgell.cymru/fileadmin/docs_gwefan/new_structure/catalogues/specialist_catalogues/nlw_journal/cgr_erth_XXXVII_rhif2_2019_1.pdf", lang="en"),
    "ms-gwyn-williams-troelus": dict(
        short=("Gwyn Williams (ed.), 1976", "Gwyn Williams (gol.), 1976"),
        t="Troelus a Chresyd",
        by=("Gwyn Williams (ed.), Llandysul, 1976",
            "Gwyn Williams (gol.), Llandysul, 1976"),
        note=("The play in modernised spelling, separate from W. Beynon Davies’s edition of the same year.",
              "Y ddrama mewn orgraff ddiweddar, ar wahân i argraffiad W. Beynon Davies yr un flwyddyn."),
        url="https://archives.library.wales/index.php/interliwt-troilus-cresida", lang="en"),
    "ms-bollard-myrddin": dict(
        short=("Bollard, Myrddin in Early Welsh Tradition, 1990", "Bollard, Myrddin in Early Welsh Tradition, 1990"),
        t="Myrddin in Early Welsh Tradition",
        by=("J. K. Bollard, in The Romance of Merlin, ed. Peter Goodrich, 1990, pp. 13–54",
            "J. K. Bollard, yn The Romance of Merlin, gol. Peter Goodrich, 1990, tt. 13–54"),
        note=("English translations of the Myrddin poems; Peirian Faban is cited at p. 51 in Ben Guy’s study of Manaw of the Britons.",
              "Cyfieithiadau Saesneg o gerddi Myrddin; cyfeirir at Peirian Faban ar d. 51 yn astudiaeth Ben Guy o Fanaw y Brythoniaid."),
        url="https://orca.cardiff.ac.uk/id/eprint/161165/1/Guy%20-%20Manaw%20of%20the%20Britons.pdf", lang="en"),
    "ms-myrddin-project-pf": dict(
        short=("Myrddin Poetry Project", "Prosiect Barddoniaeth Myrddin"),
        t="Peirian Faban",
        by=("Myrddin Poetry Project, Cardiff University, Swansea University and the Centre for Advanced Welsh and Celtic Studies",
            "Prosiect Barddoniaeth Myrddin, Prifysgol Caerdydd, Prifysgol Abertawe a’r Ganolfan Uwchefrydiau Cymreig a Cheltaidd"),
        note=("The project’s scholarly digital edition of the poem.",
              "Golygiad digidol ysgolheigaidd y prosiect o’r gerdd."),
        url="https://www.merlinpoetry.wales/poem/007/", lang="en"),
})

# Where a text was printed, for the pages that do not already say so just above. Each one read in its source on
# 22 December 2026. Never "first printed" unless that has been shown on its own evidence.
PRINTED = {
    "modron": (
        "J. Gwenogvryn Evans printed the Welsh text in his Report on Manuscripts in the Welsh Language, volume I, part II (1899), page 911.[[cite:pt1222b-evans-pen147]]",
        "Argraffodd J. Gwenogvryn Evans y testun Cymraeg yn ei Report on Manuscripts in the Welsh Language, cyfrol I, rhan II (1899), tudalen 911.[[cite:pt1222b-evans-pen147]]"),
    "march": (
        "J. Gwenogvryn Evans printed the Welsh account of March’s ears from Peniarth MS 134 in his Report on Manuscripts in the Welsh Language, volume I, part II (1899), page 837.[[cite:ms-evans-pen134]]",
        "Argraffodd J. Gwenogvryn Evans yr hanes Cymraeg am glustiau March o Lawysgrif Peniarth 134 yn ei Report on Manuscripts in the Welsh Language, cyfrol I, rhan II (1899), tudalen 837.[[cite:ms-evans-pen134]]"),
    "auguries": (
        "Egerton Phillimore printed the Welsh text of the signs of the year in Y Cymmrodor, volume VII (1886), pages 134–135.[[cite:ms-phillimore-202]]",
        "Argraffodd Egerton Phillimore destun Cymraeg arwyddion y flwyddyn yn Y Cymmrodor, cyfrol VII (1886), tudalennau 134–135.[[cite:ms-phillimore-202]]"),
    "demensuris": (
        "Whitley Stokes published the Old Welsh glosses on weights and measures in 1860–61.[[cite:ms-stokes-1860]] The calculation concerning the sparrows appears on folio 22v, immediately before the photographed folios 23r–23v. The gloss concerning the thumb and fingers appears on folio 23r.[[cite:ms-falileyev-mensuris]]",
        "Cyhoeddodd Whitley Stokes y glosau Hen Gymraeg ar bwysau a mesurau yn 1860–61.[[cite:ms-stokes-1860]] Mae’r cyfrifiad am adar y to ar ffolio 22v, yn union cyn y ffolios 23r–23v a welir yn y ffotograffau. Mae’r glos am y bawd a’r bysedd ar ffolio 23r.[[cite:ms-falileyev-mensuris]]"),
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
    "sion-y-glyn": (
        "In 1903 J. Gwenogvryn Evans printed the opening and closing lines of Lewys Glyn Cothi’s elegy for his son Siôn from Llanstephan MS 7.[[cite:ms-evans-llan7]] Alfred Perceval Graves published an English verse translation of the elegy in Welsh Poetry Old and New, in English Verse (1912), pp. 37–39.[[cite:ms-graves-sion]]",
        "Yn 1903 argraffodd J. Gwenogvryn Evans linellau cyntaf ac olaf marwnad Lewys Glyn Cothi i’w fab Siôn o Lawysgrif Llansteffan 7.[[cite:ms-evans-llan7]] Cyhoeddodd Alfred Perceval Graves gyfieithiad Saesneg ar fydr o’r farwnad yn Welsh Poetry Old and New, in English Verse (1912), tt. 37–39.[[cite:ms-graves-sion]]"),
    "troelus": (
        "An English translation of the opening scenes of Troelus a Chresyd appeared in J. S. P. Tatlock’s article in The Modern Language Review, volume 10 (1915), pp. 269–275.[[cite:ms-tatlock-troelus]]",
        "Cyhoeddwyd cyfieithiad Saesneg o olygfeydd agoriadol Troelus a Chresyd yn erthygl J. S. P. Tatlock yn The Modern Language Review, cyfrol 10 (1915), tt. 269–275.[[cite:ms-tatlock-troelus]]"),
    "addaon": (
        "In 1903 J. Gwenogvryn Evans printed the opening englyn and selected lines from the end of Addaon’s Counsel from the Red Book of Talgarth, Llanstephan MS 27, folio 163v.[[cite:ms-evans-llan27]]",
        "Yn 1903 argraffodd J. Gwenogvryn Evans yr englyn cyntaf a rhai llinellau o ddiwedd Cyngor Addaon o Lyfr Coch Talgarth, Llawysgrif Llansteffan 27, dalen 163v.[[cite:ms-evans-llan27]]"),
    "knights": (
        "In 1903 J. Gwenogvryn Evans printed the opening words of the list of Arthur’s twenty-four knights from Llanstephan MS 28.[[cite:ms-evans-llan28]] He also printed extracts from another copy in Llanstephan MS 52, including the three golden-tongued knights and the names of Arthur’s weapons.[[cite:ms-evans-llan52]]",
        "Yn 1903 argraffodd J. Gwenogvryn Evans eiriau agoriadol y rhestr o bedwar marchog ar hugain Arthur o Lawysgrif Llansteffan 28.[[cite:ms-evans-llan28]] Argraffodd hefyd ddarnau o gopi arall yn Llawysgrif Llansteffan 52, gan gynnwys y tri marchog aur eu tafodau ac enwau arfau Arthur.[[cite:ms-evans-llan52]]"),
    "ceiliog-bronfraith": (
        "Ceiliog Bronfraith is an extract from a longer cywydd by Gruffudd Hiraethog asking Huw Pilstwn of Maelor for a song thrush on behalf of Mr Ifans. In 1898 J. Gwenogvryn Evans printed the opening and closing lines of the longer poem from Mostyn MS 148, now NLW MS 3051D.[[cite:ms-evans-mostyn148]]",
        "Darn o gywydd hwy gan Gruffudd Hiraethog yn gofyn i Huw Pilstwn o Faelor am geiliog bronfraith ar ran Mr Ifans yw Ceiliog Bronfraith. Yn 1898 argraffodd J. Gwenogvryn Evans linellau cyntaf ac olaf y cywydd hwy o Lawysgrif Mostyn 148, sef Llawysgrif LlGC 3051D erbyn hyn.[[cite:ms-evans-mostyn148]]"),
    "huail": (
        "The photographs show Elis Gruffydd’s sixteenth-century account. Another version of the story appeared in print in 1802 and again in 1842, through the manuscript tradition of John Jones of Gellilyfdy and Edward Lhuyd.[[cite:n16-jones-bardic,n16-guest-kaw]]",
        "Dengys y ffotograffau hanes Elis Gruffydd o’r unfed ganrif ar bymtheg. Ymddangosodd fersiwn arall o’r stori mewn print yn 1802 ac eto yn 1842, drwy draddodiad llawysgrifol John Jones o Gellilyfdy ac Edward Lhuyd.[[cite:n16-jones-bardic,n16-guest-kaw]]"),
    "six-ages": (
        "In 1898 J. Gwenogvryn Evans published extracts from the second volume of Elis Gruffydd’s chronicle, then known as Mostyn MS 158 and now NLW MS 3054D. Among them was the Welsh account of Owain Glyndŵr’s uprising. Evans also translated passages describing events in the reign of Henry VIII, including the hardships suffered by the people of Wales.[[cite:ms-evans-mostyn158]] The photograph shows the first surviving leaf of the first volume, NLW MS 5276iD, which records the days of Creation.",
        "Yn 1898 cyhoeddodd J. Gwenogvryn Evans ddarnau o ail gyfrol cronicl Elis Gruffydd, a elwid bryd hynny yn Llawysgrif Mostyn 158 ac a elwir bellach yn Llawysgrif LlGC 3054D. Yn eu plith yr oedd yr hanes Cymraeg am wrthryfel Owain Glyndŵr. Cyfieithodd Evans hefyd ddarnau yn disgrifio digwyddiadau yn ystod teyrnasiad Harri VIII, gan gynnwys y caledi a ddioddefodd pobl Cymru.[[cite:ms-evans-mostyn158]] Dengys y ffotograff y ddalen gyntaf sydd wedi goroesi o’r gyfrol gyntaf, Llawysgrif LlGC 5276iD, sy’n cofnodi dyddiau’r Creu."),
    "braint": (
        "The photograph shows page 440 of Peniarth MS 120, which preserves the final surviving line of Gofara Braint. The other four lines survive in Robert Vaughan’s notebook, NLW MS 9094A.[[cite:wt-gruffydd-cadwallon]]",
        "Dengys y ffotograff dudalen 440 o Lawysgrif Peniarth 120, lle cedwir y llinell olaf sydd wedi goroesi o Gofara Braint. Cedwir y pedair llinell arall yn llyfr nodiadau Robert Vaughan, Llawysgrif LlGC 9094A.[[cite:wt-gruffydd-cadwallon]]"),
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
