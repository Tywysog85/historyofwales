# A nation of readers: how the Welsh Bible taught Wales to read. The long read on the Welsh Bible and Welsh literacy,
# from Salesbury and the Act of 1563, William Morgan’s Bible of 1588, the revision of 1620 and Y Beibl Bach of 1630,
# through Stephen Hughes, Griffith Jones’s circulating schools and Madam Bevan, to Thomas Charles, the Sunday schools,
# Mary Jones and the Bible Society (story-nation-of-readers.html, at /en/long-reads/nation-of-readers and
# /cy/erthyglau/cenedl-o-ddarllenwyr: CY_NAMES in src/routes.py), its pictures, sources and reading list.
# Asked for by Ifan on 21 November 2026 (Welsh Bible and literacy page, "check the claim carefully"); written overnight
# 23 November 2026. Words: src/readers_en.py and src/readers_cy.py.
#
# Fact check of the literacy claim (sources in src/cites.py; no Wikipedia):
#  - "One of the most literate peoples in Europe in the mid-eighteenth century": E. Wyn James, Cardiff University
#    (g78-james-literate). The page says Europe, as he does, never "the world".
#  - Catherine II of Russia had a report made on the schools in 1764: BBC Wales history (g61-bbc-gjones).
#  - Welch Piety for 1761: 3,495 schools, over 158,000 scholars in 25 years (DWB, pv-gjones-dwb); "almost 200,000"
#    taught is the BBC's figure (g03-bbc-gjones) and is given as theirs. 1737: 37 schools, 2,400 scholars (DWB).
#  - Madam Bevan: 1773 the most flourishing year, 242 schools, 13,205 pupils (DWB, g12-dwb-bevan).
#  - Thomas Charles did not found the Sunday schools; the DWB says he put them on a solid foundation: worded so.
#  - Left out as unsourced: any share of the population taught; "first in the world"; numbers of the 1677 Bible.

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# All of these pictures are already on the site (the event pages on the Bible and the schools), so their copies exist.
FIGS = {
    "davies": _f("Richard Davies Esgob Llanelwy a Thyddewi Bishp of St Davids, Wales (d. 1581) 01.jpg", "Llywelyn2000", _SA4,
                 "Bishop Richard Davies on the Translators’ Memorial at St Asaph: with William Salesbury he gave Wales the New Testament of 1567",
                 "Yr Esgob Richard Davies ar Gofeb y Cyfieithwyr yn Llanelwy: gyda William Salesbury rhoddodd i Gymru Destament Newydd 1567", 2639, 3960),
    "genesis": _f("1588 First Welsh Bible f.1.r Genesis.jpg", "William Morgan", _CC0,
                  "The first page of Genesis in William Morgan’s Bible of 1588",
                  "Tudalen gyntaf Genesis ym Meibl William Morgan, 1588", 759, 1200),
    "parry": _f("Richard Parry, Cofeb Llanelwy, St Asaph 07.jpg", "Llywelyn2000", _SA4,
                "Bishop Richard Parry on the Translators’ Memorial at St Asaph: with John Davies of Mallwyd he revised the Bible in 1620",
                "Yr Esgob Richard Parry ar Gofeb y Cyfieithwyr yn Llanelwy: gyda John Davies, Mallwyd, diwygiodd y Beibl yn 1620", 2848, 4272),
    "worn": _f("Still surviving... - geograph.org.uk - 406078.jpg", "ceridwen", _SA2,
               "A well-worn Welsh family Bible: from 1630 the Bible could be kept and read at home",
               "Beibl teuluol Cymraeg wedi’i hen ddefnyddio: o 1630 gellid cadw a darllen y Beibl gartref", 640, 480),
    "jones": _f("GriffithJonesPreacher.jpg", "Contemporary portrait", _PD,
                "Griffith Jones of Llanddowror, whose circulating schools taught Wales to read",
                "Griffith Jones, Llanddowror, y dysgodd ei ysgolion cylchynol Gymru i ddarllen", 220, 241),
    "church": _f("Y Tadau Methodistaidd, Griffith Jones.jpg", "John Morgan Jones", _PD,
                 "Llanddowror church and the memorial tablet to Griffith Jones, in a drawing of 1895",
                 "Eglwys Llanddowror a’r gofeb i Griffith Jones, mewn darlun o 1895", 1162, 1784),
    "charles": _f("Thomas Charles, Bala.jpg", "William Roos", _PD,
                  "Thomas Charles of Bala, from a painting at the National Library of Wales",
                  "Thomas Charles o’r Bala, o baentiad yn y Llyfrgell Genedlaethol", 1200, 1443),
    "statue": _f("Thomas Charles o'r Bala - geograph.org.uk - 2041666.jpg", "Eirian Evans", _SA2,
                 "The statue of Thomas Charles at Bala, the father of the Welsh Sunday schools",
                 "Cerflun Thomas Charles yn y Bala, tad ysgolion Sul Cymru", 480, 640),
    "mary": _f("Mary Jones in old age with her bible.png", "Unknown engraver", _PD,
               "Mary Jones in old age with her Bible, from an engraving of 1878",
               "Mary Jones yn ei henaint gyda’i Beibl, o engrafiad o 1878", 740, 1070),
    "llanycil": _f("Eglwys Llanycil Church, Bala, Gwynedd (032).jpg", "Llywelyn2000", _SA3,
                   "A copy of Mary Jones’s Bible in St Beuno’s Church, Llanycil, near Bala",
                   "Copi o Feibl Mary Jones yn Eglwys Sant Beuno, Llanycil, ger y Bala", 2848, 4272),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Tŷ Mawr Wybrnant, where William Morgan was born.
TOP = "Tŷ Mawr Wybrnant ger Penmachno, Betws-y-coed, Conwy, Cymru Wales - home of William Morgan 01.jpg"
TOP_CREDIT = ("Llywelyn2000", "CC BY-SA 4.0", _SA4[1],
              "Tŷ Mawr Wybrnant, near Penmachno, where William Morgan, the translator of the Welsh Bible, was born",
              "Tŷ Mawr Wybrnant, ger Penmachno, lle ganed William Morgan, cyfieithydd y Beibl Cymraeg")

from readers_en import P as _EN  # noqa: E402
from readers_cy import P as _CY  # noqa: E402
from refs import P as _O, B as _B, W as _W  # noqa: E402

STORY = dict(id="nation-of-readers", era="tudor", art="book", mins=17, figs=FIGS,
  people=["william-salesbury", "richard-davies", "william-morgan", "john-davies-mallwyd", "edmwnd-prys", "rhys-prichard",
          "griffith-jones", "daniel-rowland", "howell-harris", "thomas-charles", "mary-jones", "thomas-gee"],
  places=[],
  events=["An Act for the Bible in Welsh", "The Welsh Bible", "The Bible revised", "Y Beibl Bach", "The circulating schools",
          "Thomas Charles’s schools", "Mary Jones’s walk"],
  links=[("event-an-act-for-the-bible-in-welsh.html", "An Act for the Bible in Welsh, 1563", "Deddf y Beibl Cymraeg, 1563"),
         ("event-the-welsh-bible.html", "The Welsh Bible, 1588", "Y Beibl Cymraeg, 1588"),
         ("event-the-bible-revised.html", "The Bible revised, 1620", "Diwygio’r Beibl, 1620"),
         ("event-y-beibl-bach.html", "Y Beibl Bach, 1630", "Y Beibl Bach, 1630"),
         ("event-canwyll-y-cymry.html", "Canwyll y Cymry", "Canwyll y Cymry"),
         ("event-the-circulating-schools.html", "The circulating schools, 1731", "Yr ysgolion cylchynol, 1731"),
         ("event-thomas-charless-schools.html", "Thomas Charles’s schools", "Ysgolion Thomas Charles"),
         ("event-mary-joness-walk.html", "Mary Jones’s walk, 1800", "Taith Mary Jones, 1800"),
         ("book-bible.html", "Read the Welsh Bible", "Darllen y Beibl Cymraeg"),
         ("story-welsh-dictionaries.html", "The great Welsh dictionaries", "Y geiriaduron Cymraeg mawr"),
         ("story-blue-books.html", "The Treachery of the Blue Books", "Brad y Llyfrau Gleision"),
         ("person-william-morgan.html", "William Morgan", "William Morgan"),
         ("person-griffith-jones.html", "Griffith Jones", "Griffith Jones"),
         ("person-thomas-charles.html", "Thomas Charles", "Thomas Charles")],
  en="A nation of readers: how the Welsh Bible taught Wales to read",
  cy="Cenedl o ddarllenwyr: sut y dysgodd y Beibl Cymraeg Gymru i ddarllen",
  sumEn="From William Morgan’s Bible of 1588 and the little Bible of 1630 to Griffith Jones’s circulating schools, Madam Bevan, Thomas Charles and the Sunday schools: how the Welsh learnt to read in their own language and became one of the most literate peoples in Europe.",
  sumCy="O Feibl William Morgan yn 1588 a’r Beibl Bach yn 1630 i ysgolion cylchynol Griffith Jones, Madam Bevan, Thomas Charles a’r ysgolion Sul: sut y dysgodd y Cymry ddarllen yn eu hiaith eu hun a dod yn un o bobloedd mwyaf llythrennog Ewrop.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
_IA = "https://archive.org/details/"
REFS = {
 "nation-of-readers": dict(dwb=["william-morgan", "griffith-jones", "thomas-charles", "william-salesbury"], items=[
   (_O, "Griffith Jones", "Welch Piety: or, a succinct account of the rise and progress of the circulating Welch charity schools", "London: J. and W. Oliver, 1761",
    "Griffith Jones’s own account of his schools, from 1737 to 1761, the year he died.",
    "Hanes Griffith Jones ei hun o’i ysgolion, o 1737 hyd 1761, blwyddyn ei farw."),
   (_B, "Prys Morgan", "Beibl i Gymru / A Bible for Wales", "Cymdeithas y Beibl, 1988",
    "The story of the Welsh Bible, told for its four-hundredth year, in Welsh and English.",
    "Hanes y Beibl Cymraeg, a adroddwyd ar ei bedwar canmlwyddiant, yn Gymraeg a Saesneg."),
   (_B, "Glanmor Williams", "Recovery, Reorientation and Reformation: Wales c.1415–1642", "Clarendon Press, 1987",
    "Wales from Glyndŵr to the Civil War: the Tudors, the Acts of Union and the Welsh Bible.",
    "Cymru o Glyndŵr i’r Rhyfel Cartref: y Tuduriaid, y Deddfau Uno a’r Beibl Cymraeg."),
   (_B, "D. E. Jenkins", "The Life of the Rev. Thomas Charles of Bala", "Llewelyn Jenkins, Denbigh, 1908",
    "The life and letters of Thomas Charles, in three volumes.",
    "Bywyd a llythyrau Thomas Charles, mewn tair cyfrol."),
   (_B, "John Davies", "A History of Wales", "Penguin, revised edition 2007; first published in Welsh as Hanes Cymru, 1990",
    "The standard one-volume history of Wales, from the first people to the Senedd.",
    "Y safon mewn un gyfrol, o’r bobl gyntaf hyd at y Senedd. Ar gael yn Gymraeg fel Hanes Cymru."),
   (_W, "National Library of Wales", "The 1588 Welsh Bible", "digital exhibition",
    "The Bible of 1588, with the story of William Morgan’s work.",
    "Beibl 1588, gyda hanes gwaith William Morgan.",
    "https://www.library.wales/discover-learn/digital-exhibitions/printed-material/1588-welsh-bible"),
   (_W, "E. Wyn James", "Bala and the Bible: Thomas Charles, Ann Griffiths and Mary Jones", "Ann Griffiths website, Cardiff University",
    "The circulating schools, Thomas Charles, Mary Jones and her Bible.",
    "Yr ysgolion cylchynol, Thomas Charles, Mary Jones a’i Beibl.",
    "https://www.anngriffiths.cardiff.ac.uk/bible.html"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
CITES = {
    "rd-dwb-gouge": dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Gouge, Thomas (1605? – 1681), Nonconformist divine and philanthropist",
        by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Thomas Gouge organised the Welsh Trust in 1674, with the support of leading churchmen and Nonconformists, to set up schools in Wales and to give Welsh books, among them the Welsh Bible of 1677, to the people; the schools came to an end when he died on 29 October 1681.",
              "Trefnodd Thomas Gouge yr Ymddiriedolaeth Gymreig yn 1674, gyda chefnogaeth eglwyswyr ac Anghydffurfwyr blaenllaw, i sefydlu ysgolion yng Nghymru ac i roi llyfrau Cymraeg, yn eu plith Feibl Cymraeg 1677, i’r bobl; daeth yr ysgolion i ben pan fu farw ar 29 Hydref 1681."),
        url="https://biography.wales/article/s-GOUG-THO-1605", lang="en"),
}
