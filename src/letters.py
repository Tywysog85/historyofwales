# The lost letters of Welsh: from the scribes' pens to William Morgan's Bible: the long read on the letters and signs
# of medieval Welsh writing that were lost or changed with printing (story-lost-letters.html, at
# /en/long-reads/lost-letters and, with a Welsh name of its own, /cy/erthyglau/llythrennau-coll-y-gymraeg: CY_NAMES in
# src/routes.py), its pictures, sources and reading list. Asked for by Ifan after the Black Book poem (18 November 2026),
# written 19 November 2026.
#
# Every claim was checked against these sources, read through the PC (Remote Control round, 19 November 2026,
# _work\letters\): the National Library of Wales pages on the Black Book of Carmarthen, the Hendregadredd Manuscript,
# Salesbury's New Testament, the 1588 Bible and R. Geraint Gruffydd's essay on Yny lhyvyr hwnn (BBCS 1969); the
# Dictionary of Welsh Biography on Salesbury, William Morgan, John Davies of Mallwyd, Henry Perri and William Owen
# Pughe; Jerry Hunter's Yr Hen Iaith articles (Nation.Cymru) on the Black Book, Sir John Price, the 1567 Testament and
# the 1588 Bible; J. Gwenogvryn Evans's Black Book (1906); the Unicode proposal N3027 (Everson and others, 2006) on the
# Middle Welsh ll and v; and Andrew West's BabelStone note on how dd was written.
# Notes:
#  - The brief named "Ỽ / v for f and w" and "ẟ / d / t for dd". The sources say: the Middle Welsh v (Ỽ) was used beside
#    u, v and w, each standing for several sounds (N3027); dd is d or t in the old manuscripts, then dd, dh or a dotted
#    d from the late 1400s, đ in Salesbury's 1551 title, and dd from 1588 (BabelStone; DWB). The Greek-looking delta
#    is a modern scholars' letter (N3027), so the page does not say the scribes used it.
#  - "k replaced by c by the 1700s" has no source in hand: the page shows k in the Black Book and in Price (1546), and
#    c today, without a date for the change.
#  - Hunter's lines on Price and the dissolution, and the sources' words about Salesbury's spelling being hard to read,
#    are left out (nothing negative about the figures of Welsh history); what each man gave the language is told.
#  - No audio until every page is a 5-minute read (Ifan, 19 November 2026).

from letters_en import P as _EN
from letters_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "black-book": _f("Dormarch in the Black Book of Carmarthen (f. 49 r.).png", "Scribe of the Black Book; National Library of Wales", _SA4,
                     "A page of the Black Book of Carmarthen (folio 49), written about 1250, with the hound Dormarch drawn in the margin",
                     "Tudalen o Lyfr Du Caerfyrddin (ffolio 49), a ysgrifennwyd tua 1250, gyda’r ci Dormarch wedi’i dynnu ar yr ymyl", 772, 509),
    "hendregadredd": _f("Hendregadredd Manuscript-small.jpg", "Medieval scribes; National Library of Wales", _PD,
                        "A page of the Hendregadredd Manuscript, the oldest copy of the poems of the poets of the princes, begun at Strata Florida after 1282",
                        "Tudalen o Lawysgrif Hendregadredd, y copi hynaf o gerddi Beirdd y Tywysogion, a ddechreuwyd yn Ystrad Fflur ar ôl 1282", 376, 500),
    "hergest": _f("Llyfr Coch Hergest 240-241.JPG", "Hywel Fychan fab Hywel Goch of Buellt", _PD,
                  "Two pages of the Red Book of Hergest, written about 1400, each scribe with his own way of spelling",
                  "Dwy dudalen o Lyfr Coch Hergest, a ysgrifennwyd tua 1400, a ffordd ei hun o sillafu gan bob copïwr", 1280, 890),
    "alphabet": _f("Yny Lhyvyr hwnn p. 20 - alphabet.png", "Sir John Price, 1546; National Library of Wales", _CC0,
                   "The Welsh alphabet in Yny lhyvyr hwnn, 1546, the first book printed in Welsh",
                   "Yr wyddor Gymraeg yn Yny lhyvyr hwnn, 1546, y llyfr cyntaf a argraffwyd yn Gymraeg", 1212, 698),
    "salesbury": _f("William Salesbury at Gofeb y Cyfieithwyr; Salesbury on the Translators' Memorial at St Asaph 02.jpg", "Llywelyn2000", _SA4,
                    "William Salesbury on the Translators’ Memorial at St Asaph",
                    "William Salesbury ar Gofeb y Cyfieithwyr yn Llanelwy", 667, 1000),
    "bible": _f("1588 First Welsh Bible f.1.r Genesis.jpg", "William Morgan, 1588; National Library of Wales", _CC0,
                "The first page of Genesis in William Morgan’s Bible of 1588, the book that fixed the spelling of Welsh",
                "Tudalen gyntaf Genesis ym Meibl William Morgan, 1588, y llyfr a sefydlodd orgraff y Gymraeg", 632, 1000),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): a page of the Black Book itself.
TOP = "Black Book of Carmarthen (f.29.v).jpg"
TOP_CREDIT = ("Scribe of the Black Book; National Library of Wales", "CC0", _CC0[1],
              "A page of the Black Book of Carmarthen, about 1250, the oldest manuscript written wholly in Welsh",
              "Tudalen o Lyfr Du Caerfyrddin, tua 1250, y llawysgrif hynaf a ysgrifennwyd yn gyfan gwbl yn Gymraeg")

STORY = dict(id="lost-letters", era="tudor", art="book", mins=14, figs=FIGS,
  people=["william-salesbury", "william-morgan", "john-price", "richard-davies", "william-owen-pughe"],
  places=["tymawrwybrnant", "llanelwy"],
  events=[],
  links=[("book-black.html", "The Black Book of Carmarthen", "Llyfr Du Caerfyrddin"),
         ("text-graves.html", "The stanzas of the graves", "Englynion y Beddau"),
         ("book-hendregadredd.html", "The Hendregadredd Manuscript", "Llawysgrif Hendregadredd"),
         ("book-red.html", "The Red Book of Hergest", "Llyfr Coch Hergest"),
         ("book-yny.html", "Yny lhyvyr hwnn, the first Welsh printed book", "Yny lhyvyr hwnn, y llyfr Cymraeg printiedig cyntaf"),
         ("book-testament.html", "Salesbury’s New Testament, 1567", "Testament Newydd Salesbury, 1567"),
         ("book-bible.html", "William Morgan’s Bible, 1588", "Beibl William Morgan, 1588"),
         ("person-william-salesbury.html", "William Salesbury", "William Salesbury"),
         ("person-william-morgan.html", "William Morgan", "William Morgan"),
         ("place-tymawrwybrnant.html", "Tŷ Mawr Wybrnant", "Tŷ Mawr Wybrnant"),
         ("story-language.html", "The story of the Welsh language", "Hanes yr iaith Gymraeg")],
  en="The lost letters of Welsh: from the scribes’ pens to William Morgan’s Bible",
  cy="Llythrennau coll y Gymraeg: o bin y copïwr i Feibl William Morgan",
  sumEn="The Black Book wrote ‘Y beteu ae gulich y glav’: no dd, v for w, and letters the printers left behind. How Sir John Price, William Salesbury and William Morgan gave Welsh the spelling we write today.",
  sumCy="Ysgrifennodd y Llyfr Du ‘Y beteu ae gulich y glav’: dim dd, v am w, a llythrennau a adawyd ar ôl gan yr argraffwyr. Sut y rhoddodd Syr John Prys, William Salesbury a William Morgan i’r Gymraeg yr orgraff a ysgrifennwn heddiw.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "lost-letters": dict(dwb=["william-salesbury", "william-morgan"], items=[
   (_B, "J. Gwenogvryn Evans (ed.)", "The Black Book of Carmarthen", "Pwllheli, 1906",
    "The whole book printed letter by letter, with notes on the scribe’s hand and spelling.",
    "Y llyfr cyfan wedi’i argraffu lythyren wrth lythyren, gyda nodiadau ar law a sillafu’r copïwr.",
    "https://archive.org/details/blackbookofcarma00evanuoft"),
   (_O, "R. Geraint Gruffydd", "Yny lhyvyr hwnn (1546): the earliest Welsh printed book", "Bulletin of the Board of Celtic Studies 23 (1969), pp. 105–116",
    "Sir John Price, his book, his alphabet and his thoughts on Welsh spelling.",
    "Syr John Prys, ei lyfr, ei wyddor a’i syniadau am orgraff y Gymraeg.",
    "https://www.library.wales/discover-learn/digital-exhibitions/printed-material/yny-lhyvyr-hwnn/the-earliest-welsh-printed-book"),
   (_B, "Isaac Thomas", "Y Testament Newydd Cymraeg, 1551–1620", "University of Wales Press, Cardiff, 1976",
    "The Welsh New Testament from Salesbury’s Kynniver llith a ban to the Bible of 1620.",
    "Y Testament Newydd Cymraeg o Kynniver llith a ban Salesbury hyd Feibl 1620."),
   (_B, "D. Simon Evans", "A Grammar of Middle Welsh", "Dublin Institute for Advanced Studies, 1976",
    "The standard grammar of the Welsh of the medieval manuscripts.",
    "Gramadeg safonol Cymraeg y llawysgrifau canoloesol."),
   (_B, "Daniel Huws", "Medieval Welsh Manuscripts", "University of Wales Press and the National Library of Wales, Cardiff and Aberystwyth, 2000",
    "The scribes, their hands and their books, from the Black Book to the Hendregadredd Manuscript.",
    "Y copïwyr, eu dwylo a’u llyfrau, o’r Llyfr Du i Lawysgrif Hendregadredd."),
   (_W, "Michael Everson and others", "Proposal to add medievalist characters to the UCS (N3027)", "ISO/IEC JTC1/SC2/WG2, 30 January 2006",
    "The proposal that brought the Middle Welsh ll and v into Unicode.",
    "Y cynnig a ddaeth ag ll a v y Gymraeg ganol i Unicode.",
    "https://www.unicode.org/wg2/docs/n3027.pdf"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_NLW = ("National Library of Wales", "Llyfrgell Genedlaethol Cymru")
_DWB = "Dictionary of Welsh Biography"
_DWBC = "Y Bywgraffiadur Cymreig"
_NLWX = "https://www.library.wales/discover-learn/digital-exhibitions/"
CITES = dict([
    _src("lt-nlw-black", "National Library", "Y Llyfrgell Genedlaethol", "The Black Book of Carmarthen (Peniarth MS 1)", *_NLW,
         "Believed to be the earliest surviving complete manuscript written in Welsh; now thought to be the work of a single scribe writing at different periods of his life before and about 1250; named from its binding and its link with the Priory of St John the Evangelist and Teulyddog, Carmarthen; rescued by Sir John Price; later owned by Robert Vaughan of Hengwrt; bought with the Peniarth manuscripts in 1904; large letters on the first twenty folios, much smaller from folio 21.",
         "Credir mai hi yw’r llawysgrif gyflawn gynharaf sydd wedi goroesi a ysgrifennwyd yn Gymraeg; credir bellach mai gwaith un copïwr ydyw, yn ysgrifennu ar wahanol adegau yn ei fywyd cyn tua 1250 ac o’i chwmpas; caiff ei henw o’i rhwymiad ac o’i chysylltiad â Phriordy Sant Ioan Efengylwr a Theulyddog, Caerfyrddin; achubwyd hi gan Syr John Prys; yn ddiweddarach bu’n eiddo i Robert Vaughan o’r Hengwrt; prynwyd hi gyda llawysgrifau Peniarth yn 1904; llythrennau mawr ar yr ugain ffolio cyntaf, rhai llawer llai o ffolio 21.",
         url=_NLWX + "manuscripts/the-middle-ages/the-black-book-of-carmarthen"),
    _src("lt-nlw-hendre", "National Library", "Y Llyfrgell Genedlaethol", "The Hendregadredd Manuscript (NLW MS 6680B)", *_NLW,
         "The earliest witness of the works of the court poets; probably copied at Strata Florida, begun after 1282 by one main scribe, with nearly forty other hands adding to it into the mid fourteenth century; one poem possibly in the hand of Dafydd ap Gwilym.",
         "Y dyst cynharaf i waith beirdd y llys; fe’i copïwyd yn Ystrad Fflur yn ôl pob tebyg, fe’i dechreuwyd ar ôl 1282 gan un prif gopïwr, a bron i ddeugain llaw arall yn ychwanegu ati hyd ganol y bedwaredd ganrif ar ddeg; un gerdd efallai yn llaw Dafydd ap Gwilym.",
         url=_NLWX + "manuscripts/the-middle-ages/hendregadredd-manuscript"),
    _src("lt-nlw-nt", "National Library", "Y Llyfrgell Genedlaethol", "William Salesbury’s New Testament", *_NLW,
         "The 1563 Act; the Prayer Book (6 May 1567) and New Testament (7 October 1567), mostly Salesbury’s work, with parts by Richard Davies and Thomas Huet; Salesbury born at Llansannan, lived at Llanrwst; the first Welsh dictionary (1547) and Kynniver llith a ban (1551); he changed the spelling of Welsh words to make them more like Latin; his Testament was the basis of William Morgan’s Bible.",
         "Deddf 1563; y Llyfr Gweddi (6 Mai 1567) a’r Testament Newydd (7 Hydref 1567), gwaith Salesbury gan mwyaf, gyda rhannau gan Richard Davies a Thomas Huet; ganed Salesbury yn Llansannan, a bu’n byw yn Llanrwst; y geiriadur Cymraeg cyntaf (1547) a Kynniver llith a ban (1551); newidiodd sillafu geiriau Cymraeg i’w gwneud yn debycach i’r Lladin; ei Destament oedd sail Beibl William Morgan.",
         url=_NLWX + "printed-material/william-salesburys-new-testament"),
    _src("lt-nlw-1588", "National Library", "Y Llyfrgell Genedlaethol", "1588 Welsh Bible", *_NLW,
         "The first complete Welsh Bible, by William Morgan of Penmachno, printed in black letter; translated from the Hebrew and Greek, adapting Salesbury’s Testament; revised in 1620, and with some changes of orthography the version in general use until the last years of the twentieth century; Morgan moulded the classical language of the poets into the literary Welsh known today: the foundation stone of modern Welsh literature.",
         "Y Beibl Cymraeg cyflawn cyntaf, gan William Morgan o Benmachno, wedi’i argraffu mewn llythyren ddu; cyfieithiad o’r Hebraeg a’r Roeg, gan addasu Testament Salesbury; diwygiwyd yn 1620, a chydag ychydig o newidiadau orgraff dyma’r fersiwn mewn defnydd cyffredinol hyd flynyddoedd olaf yr ugeinfed ganrif; mowldiodd Morgan iaith glasurol y beirdd yn Gymraeg llenyddol heddiw: carreg sylfaen llenyddiaeth Gymraeg fodern.",
         url=_NLWX + "printed-material/1588-welsh-bible"),
    _src("lt-gruffydd", "Gruffydd, 1969", "Gruffydd, 1969", "Yny lhyvyr hwnn (1546): the earliest Welsh printed book",
         "R. Geraint Gruffydd, Bulletin of the Board of Celtic Studies 23 (1969), on the National Library’s website",
         "R. Geraint Gruffydd, Bwletin y Bwrdd Gwybodau Celtaidd 23 (1969), ar wefan y Llyfrgell Genedlaethol",
         "The earliest Welsh printed book, 1546, by Sir John Price of Brecon, printed by Edward Whitchurch; the only copy is in the National Library of Wales; it sets out the Welsh alphabet with a note on spelling and pronunciation; Price disliked oferlythyrau, ‘superfluous letters’, and would have liked to bring in the Greek alphabet, but saw that breaking yr hen ddefod, ‘the old custom’, was impossible.",
         "Y llyfr Cymraeg printiedig cynharaf, 1546, gan Syr John Prys o Aberhonddu, wedi’i argraffu gan Edward Whitchurch; mae’r unig gopi yn Llyfrgell Genedlaethol Cymru; mae’n gosod yr wyddor Gymraeg gyda nodyn ar sillafu ac ynganu; nid oedd Prys yn hoffi oferlythyrau, a byddai wedi hoffi dod â’r wyddor Roeg i mewn, ond gwelodd fod torri’r hen ddefod yn amhosibl.",
         url=_NLWX + "printed-material/yny-lhyvyr-hwnn/the-earliest-welsh-printed-book"),
    _src("lt-dwb-salesbury", _DWB, _DWBC, "Salesbury, William (1520?–1584?)", "W. Alun Mathias, Dictionary of Welsh Biography", "W. Alun Mathias, Y Bywgraffiadur Cymreig",
         "Kynniver llith a ban (1551), its title ‘… ac a đarlleir yr Eccleis pryd Commun …’; the 1567 Testament ‘gan newidio ffurf llythyreu y gairiae-dodi’; the dictionary of 1547, a book for the English to learn Welsh three years later, and Oll synnwyr pen Kembero ygyd; the most learned Welshman of his day; hard to find anybody who has rendered greater service to the Welsh nation; laid the foundations of modern Welsh prose; Morgan’s debt to him is great.",
         "Kynniver llith a ban (1551), a’i deitl ‘… ac a đarlleir yr Eccleis pryd Commun …’; Testament 1567 ‘gan newidio ffurf llythyreu y gairiae-dodi’; geiriadur 1547, llyfr i’r Saeson ddysgu Cymraeg dair blynedd wedyn, ac Oll synnwyr pen Kembero ygyd; Cymro mwyaf dysgedig ei oes; anodd cael neb a wnaeth fwy o wasanaeth i’r genedl; gosododd sylfeini rhyddiaith Gymraeg fodern; mae dyled Morgan iddo’n fawr.",
         url="https://biography.wales/article/s-SALE-WIL-1520"),
    _src("lt-dwb-morgan", _DWB, _DWBC, "Morgan, William (1545–1604)", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Born at Tŷ Mawr, Wybrnant, Penmachno; St John’s College, Cambridge; completed the translation at Llanrhaeadr; printing began in London towards the end of 1587 and the Bible appeared between September and 20 November 1588; he joined the vigour and purity of the medieval classics to a new flexibility and wider range of expression; bishop of Llandaff 1595, of St Asaph 1601; died 1604.",
         "Ganed yn Nhŷ Mawr, Wybrnant, Penmachno; Coleg Sant Ioan, Caergrawnt; cwblhaodd y cyfieithiad yn Llanrhaeadr; dechreuwyd argraffu yn Llundain tua diwedd 1587 ac ymddangosodd y Beibl rhwng Medi ac 20 Tachwedd 1588; unodd rym a phurdeb y clasuron canoloesol â hyblygrwydd newydd ac ystod ehangach o fynegiant; esgob Llandaf 1595, Llanelwy 1601; bu farw 1604.",
         url="https://biography.wales/article/s-MORG-WIL-1545"),
    _src("lt-dwb-davies", _DWB, _DWBC, "Davies, John, of Mallwyd (c. 1567–1644)", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Much of the credit for the uniformity and correctness of the language of the 1620 Bible (‘Richard Parry’s Bible’) is given to John Davies; he called Morgan the Gamaliel at whose feet he was brought up; his grammar of 1621 and Dictionarium Duplex of 1632 laid a firm foundation for the study of the Welsh language.",
         "Rhoddir llawer o’r clod am gysondeb a chywirdeb iaith Beibl 1620 (‘Beibl Richard Parry’) i John Davies; galwodd Morgan y Gamaliel y magwyd ef wrth ei draed; gosododd ei ramadeg (1621) a’i Dictionarium Duplex (1632) sylfaen gadarn i astudio’r Gymraeg.",
         url="https://biography.wales/article/s-DAVI-JOH-1567"),
    _src("lt-dwb-perri", _DWB, _DWBC, "Perri (or Parry), Henry (1560/1–1617)", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Canon of Bangor; praised as a Welsh scholar by John Davies and Thomas Wiliems; his book on rhetoric, Eglvryn Phraethineb sebh Dosparth ar Retoreg (1595).",
         "Canon ym Mangor; canmolwyd ef fel ysgolhaig Cymraeg gan John Davies a Thomas Wiliems; ei lyfr ar rethreg, Eglvryn Phraethineb sebh Dosparth ar Retoreg (1595).",
         url="https://biography.wales/article/s-PERR-HEN-1560"),
    _src("lt-dwb-pughe", _DWB, _DWBC, "Pughe, William Owen (1759–1835)", "G. J. Williams, Dictionary of Welsh Biography", "G. J. Williams, Y Bywgraffiadur Cymreig",
         "Lexicographer and grammarian; his dictionary of 1803; he changed the orthography to show the origin of words, the beginning of the orthographic controversy of the nineteenth century; he did considerable service to Welsh learning, and his dictionary was constantly in use by Welsh scholars.",
         "Geiriadurwr a gramadegydd; ei eiriadur o 1803; newidiodd yr orgraff i ddangos tarddiad geiriau, dechrau dadl yr orgraff yn y bedwaredd ganrif ar bymtheg; gwnaeth wasanaeth mawr i ddysg Gymraeg, a bu ei eiriadur mewn defnydd cyson gan ysgolheigion Cymru.",
         url="https://biography.wales/article/s-PUGH-OWE-1759"),
    _src("lt-hunter-black", "Nation.Cymru, Yr Hen Iaith 2", "Nation.Cymru, Yr Hen Iaith 2", "Yr Hen Iaith, episode 2: the Black Book of Carmarthen and the Book of Taliesin",
         "Jerry Hunter, Nation.Cymru", "Jerry Hunter, Nation.Cymru",
         "Carreg Cadfan carved c.750–820; the earliest Welsh poems written down c.850–910; the Computus fragment of the early tenth century; the Old Welsh texts show an established tradition of writing; Margam held 242 manuscripts, none known to survive; the Black Book, c.1250, the earliest manuscript written completely in Welsh, by a single scribe; Myrddin’s words ‘Can ys mi myrtin guydi taliessin / Bithaud kyffredin vy darogan’.",
         "Naddwyd Carreg Cadfan tua 750–820; ysgrifennwyd y cerddi Cymraeg cynharaf tua 850–910; darn y Computus o ddechrau’r ddegfed ganrif; mae’r testunau Hen Gymraeg yn dangos traddodiad sefydlog o ysgrifennu; roedd gan Fargam 242 o lawysgrifau, heb un yn hysbys wedi goroesi; y Llyfr Du, tua 1250, y llawysgrif gynharaf yn gyfan gwbl yn Gymraeg, gan un copïwr; geiriau Myrddin ‘Can ys mi myrtin guydi taliessin / Bithaud kyffredin vy darogan’.",
         url="https://nation.cymru/culture/yr-hen-iaith-part-two-the-black-book-of-carmarthen-and-the-book-of-taliesin/"),
    _src("lt-hunter-prys", "Nation.Cymru, Yr Hen Iaith 39", "Nation.Cymru, Yr Hen Iaith 39", "Yr Hen Iaith, part 39: A Small Book and a Big Step",
         "Jerry Hunter, Nation.Cymru, 28 April 2024", "Jerry Hunter, Nation.Cymru, 28 Ebrill 2024",
         "Sir John Price’s book of 1546, with its Gwyðor kymraeg; his words ‘lhawer o gymry a vedair darlhein kymraeg, heb vedru darlhein vn gair saesnec na lhadin’ and ‘Rhoes duw y prynt yn mysk ni er amylhau gwybodaeth y eireu bendigedic ef’.",
         "Llyfr Syr John Prys o 1546, gyda’i Gwyðor kymraeg; ei eiriau ‘lhawer o gymry a vedair darlhein kymraeg, heb vedru darlhein vn gair saesnec na lhadin’ a ‘Rhoes duw y prynt yn mysk ni er amylhau gwybodaeth y eireu bendigedic ef’.",
         url="https://nation.cymru/culture/yr-hen-iaith-part-thirty-nine-a-small-book-and-a-big-step/"),
    _src("lt-hunter-salesbury", "Nation.Cymru, Yr Hen Iaith 43", "Nation.Cymru, Yr Hen Iaith 43", "Yr Hen Iaith, part 43: the 1567 New Testament",
         "Jerry Hunter, Nation.Cymru", "Jerry Hunter, Nation.Cymru",
         "William Salesbury, shown on the Translators’ Memorial at St Asaph; the 1567 Testament translated from the Greek by Salesbury, Richard Davies and Thomas Huet.",
         "William Salesbury, ar Gofeb y Cyfieithwyr yn Llanelwy; Testament 1567 wedi’i gyfieithu o’r Roeg gan Salesbury, Richard Davies a Thomas Huet.",
         url="https://nation.cymru/culture/yr-hen-iaith-part-forty-three-politics-language-and-religion-the-1567-new-testament/"),
    _src("lt-hunter-1588", "Nation.Cymru, Yr Hen Iaith 45", "Nation.Cymru, Yr Hen Iaith 45", "Yr Hen Iaith, part 45: the 1588 Bible and the literary language",
         "Jerry Hunter, Nation.Cymru", "Jerry Hunter, Nation.Cymru",
         "Formal literary Welsh is based to a great extent on Morgan’s Bible, which drew on the language of the bards; it was read in church every week all over Wales, so Welsh speakers had one literary language and never argued over which dialect to write; Morris Kyffin (1595): ‘gwaith angenrheidiol, gorchestol, duwiol, dysgedig’; Rhys Cain: ‘Cymraeg iawn i’r Cymry i gyd: / Rhoist bob gair mewn cywair call’.",
         "Mae Cymraeg llenyddol ffurfiol wedi’i seilio i raddau helaeth ar Feibl Morgan, a dynnodd ar iaith y beirdd; fe’i darllenid yn yr eglwys bob wythnos drwy Gymru, felly roedd gan siaradwyr Cymraeg un iaith lenyddol ac ni ddadleuasant erioed ynghylch pa dafodiaith i’w hysgrifennu; Morris Kyffin (1595): ‘gwaith angenrheidiol, gorchestol, duwiol, dysgedig’; Rhys Cain: ‘Cymraeg iawn i’r Cymry i gyd: / Rhoist bob gair mewn cywair call’.",
         url="https://nation.cymru/culture/yr-hen-iaith-party-forty-five-the-1588-bible-and-the-literary-language/"),
    _src("lt-evans", "Evans, 1906", "Evans, 1906", "The Black Book of Carmarthen",
         "J. Gwenogvryn Evans (ed.), Pwllheli, 1906", "J. Gwenogvryn Evans (gol.), Pwllheli, 1906",
         "The scribe ‘was, as proved by his orthography, a native of Carmarthen, or of the near neighbourhood of its Priory’; ‘double u’ used for w, ‘hence the origin of its name’; final w in the manuscript stands as a rule for the f of modern Welsh; the poem ‘Breuduid a uelun neithwir’.",
         "Roedd y copïwr, fel y profa ei orgraff, yn frodor o Gaerfyrddin neu o gyffiniau agos ei Phriordy; defnyddir ‘u ddwbl’ am w, tarddiad enw’r llythyren; mae w ar ddiwedd gair yn y llawysgrif fel arfer yn sefyll am f y Gymraeg fodern; y gerdd ‘Breuduid a uelun neithwir’.",
         url="https://archive.org/details/blackbookofcarma00evanuoft"),
    _src("lt-graves", "Skene, 1868", "Skene, 1868", "The Four Ancient Books of Wales, vol. 2: the Black Book of Carmarthen, poem XIX",
         "William Forbes Skene, Edinburgh, 1868", "William Forbes Skene, Caeredin, 1868",
         "The Welsh text of the Stanzas of the Graves as the Black Book has it, beginning ‘Y beteu ae gulich y glav’.",
         "Testun Cymraeg Englynion y Beddau fel y mae yn y Llyfr Du, yn dechrau ‘Y beteu ae gulich y glav’.",
         url="https://archive.org/details/fourancientbooks02skenuoft"),
    _src("lt-n3027", "Unicode N3027, 2006", "Unicode N3027, 2006", "Proposal to add medievalist characters to the UCS",
         "Michael Everson and others, ISO/IEC JTC1/SC2/WG2 N3027, 30 January 2006", "Michael Everson ac eraill, ISO/IEC JTC1/SC2/WG2 N3027, 30 Ionawr 2006",
         "Medieval Welsh manuscripts have unique characters: the Middle Welsh LL, a ligatured double l, often though not always used for the voiceless ll as against l, its capital used as an abbreviation by John Morris-Jones; the Middle Welsh V, used distinctly from u, v and w, though all four are polyvalent in medieval Welsh; examples from Thomas Jones’s 1941 Brut y Tywysogyon.",
         "Mae gan lawysgrifau Cymraeg canoloesol nodau unigryw: ll y Gymraeg ganol, l ddwbl gydiedig, a ddefnyddir yn aml ond nid bob amser am yr ll ddi-lais yn hytrach nag l, a’i phriflythyren yn fyrfodd gan John Morris-Jones; v y Gymraeg ganol, a ddefnyddir ar wahân i u, v a w, er bod gwerth y pedair yn amrywio yn y Gymraeg ganol; enghreifftiau o Brut y Tywysogyon Thomas Jones (1941).",
         url="https://www.unicode.org/wg2/docs/n3027.pdf"),
    _src("lt-babelstone", "BabelStone, 2006", "BabelStone, 2006", "Welsh Double D",
         "Andrew West, BabelStone blog, 13 August 2006", "Andrew West, blog BabelStone, 13 Awst 2006",
         "In medieval Welsh manuscripts dd is almost always written d, sometimes t (the Black Book: ‘Breuduid a uelun neithir’); Peniarth MS 20 (c.1330) marks it with a special sign in its earlier pages; from the late fifteenth century it is written dd, dh or a dotted d; Yny lhyvyr hwnn (1546) prints ‘Blwydyn’ with a dotted d; the 1588 Bible used dd, and through its influence dd has been used ever since.",
         "Yn llawysgrifau Cymraeg yr Oesoedd Canol ysgrifennir dd bron bob amser fel d, weithiau t (y Llyfr Du: ‘Breuduid a uelun neithir’); mae Peniarth 20 (tua 1330) yn ei nodi ag arwydd arbennig yn ei dudalennau cynharaf; o ddiwedd y bymthegfed ganrif fe’i hysgrifennir dd, dh neu d â dot; mae Yny lhyvyr hwnn (1546) yn argraffu ‘Blwydyn’ â d ddotiog; defnyddiodd Beibl 1588 dd, a thrwy ei ddylanwad defnyddiwyd dd byth wedyn.",
         url="https://babelstone.co.uk/Blog/2006/08/welsh-double-d.html"),
])
