# The great Welsh dictionaries, from Salesbury to Silvan Evans: the long read on the word-gatherers of Welsh, from
# William Salesbury's dictionary of 1547 to Daniel Silvan Evans's Geiriadur Cymraeg (1887–1906) and the University of
# Wales dictionary (story-welsh-dictionaries.html, at /en/long-reads/welsh-dictionaries and
# /cy/erthyglau/y-geiriaduron-cymraeg: CY_NAMES in src/routes.py), its pictures, sources and reading list.
# Asked for by Ifan on 19 November 2026 ("1688 Welsh Dictionary is on the site?" ... "Yes a page on all the dictionaries
# and add it"); written the same night. The dictionaries themselves are on the library shelf (DICTS in src/library.py).
#
# Fact check (sources in CITES below; no Wikipedia):
#  - Salesbury 1547: Taylor Editions (Oxford) and the DWB. The DWB says "possibly the first book printed in Welsh"; the
#    site already gives Yny lhyvyr hwnn (1546) as the first, so the page says "one of the very first books".
#  - Thomas Jones 1688: it is a WELSH–English dictionary (the library card had said English–Welsh: corrected). Title,
#    printers and contents from the 1688 title page (EEBO text at quod.lib.umich.edu); "pocket-sized, fairly cheap, for
#    ordinary readers, built on Davies's Welsh–Latin" from the National Library of Wales page. The NLW calls it "the first
#    Welsh–English dictionary to appear in published form"; that would clash with Salesbury, so the page doesn't say it.
#  - Roderick: the DWB gives no first-edition year, so the page gives none (only the 1737 edition, which is on
#    archive.org and names him on its title page).
#  - Silvan Evans: Geiriadur Cymraeg in parts 1887–1896, three volumes = 1,828 pages, A–D; fifth part (into E) 1906
#    (Y Bywgraffiadur). "Taught Welsh at Aberystwyth from 1875" is kept plain (no title claimed).
#  - Geiriadur Prifysgol Cymru: begun 1921, issued in parts from 1950, completed 2002 (NLW archives, HathiTrust).
#  - Pughe: written proudly; his roots theory given as "his own grand idea", nothing more.

from dictionaries_en import P as _EN
from dictionaries_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")
_BY3 = ("CC BY 3.0", _C + "licenses/by/3.0/")
_BY4 = ("CC BY 4.0", _C + "licenses/by/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "salesbury": _f("William Salesbury at Gofeb y Cyfieithwyr; Salesbury on the Translators' Memorial at St Asaph 02.jpg", "Llywelyn2000", _SA4,
                    "William Salesbury on the Translators’ Memorial at St Asaph: he made the first Welsh dictionary in 1547",
                    "William Salesbury ar Gofeb y Cyfieithwyr yn Llanelwy: gwnaeth y geiriadur Cymraeg cyntaf yn 1547", 667, 1000),
    "davies": _f("Statue of John Davies, Translators' Memorial, St Asaph 12.jpg", "Llywelyn2000", _SA4,
                 "Dr John Davies of Mallwyd on the Translators’ Memorial at St Asaph: his Dictionarium Duplex of 1632 was the foundation of Welsh scholarship for two hundred years",
                 "Dr John Davies, Mallwyd, ar Gofeb y Cyfieithwyr yn Llanelwy: bu ei Dictionarium Duplex o 1632 yn sylfaen ysgolheictod Cymraeg am ddau gan mlynedd", 631, 1000),
    "mallwyd": _f("St Tydechos Church, Mallwyd (geograph 2406369).jpg", "Bill Boaden", _SA2,
                  "St Tydecho’s Church, Mallwyd, where John Davies was rector for forty years and where he lies",
                  "Eglwys Sant Tydecho, Mallwyd, lle bu John Davies yn rheithor am ddeugain mlynedd a lle mae’n gorwedd", 1280, 857),
    "coity": _f("Coitycastledomesticrange.jpg", "Celia Kozlowski", _BY3,
                "Coity Castle, a short walk from Coychurch, the parish where Thomas Richards made his Thesaurus of 1753",
                "Castell Coety, daith fer o Langrallo, y plwyf lle gwnaeth Thomas Richards ei Thesaurus yn 1753", 682, 909),
    "morris": _f("Portrait of Lewis Morris, Yswain, Llewelyn Ddu o Fon (4670212).jpg", "Unknown artist; National Library of Wales", _PD,
                 "Lewis Morris, Llewelyn Ddu o Fôn, who planned an enlarged Welsh dictionary and gathered the manuscripts for it",
                 "Lewis Morris, Llewelyn Ddu o Fôn, a fwriadai eiriadur Cymraeg helaethach ac a gasglodd y llawysgrifau ar ei gyfer", 684, 1000),
    "gwyneddigion": _f("Y Gwyneddigion plaque.jpg", "Matt Brown", _BY4,
                       "The plaque to the Gwyneddigion in London, the society of the London Welsh where William Owen Pughe began his dictionary",
                       "Y plac i’r Gwyneddigion yn Llundain, cymdeithas Cymry Llundain lle dechreuodd William Owen Pughe ei eiriadur", 1280, 960),
    "pughe": _f("William_Owen_Pughe.jpg", "Unknown artist", _PD,
                "William Owen Pughe, whose Welsh and English dictionary came out in 1793 and 1803",
                "William Owen Pughe, y daeth ei eiriadur Cymraeg a Saesneg allan yn 1793 a 1803", 391, 612),
    "charles": _f("Thomas Charles, Bala.jpg", "William Roos; National Library of Wales", _PD,
                  "Thomas Charles of Bala, whose Geiriadur Ysgrythyrol explained the words, people and places of the Bible",
                  "Thomas Charles o’r Bala, yr eglurai ei Eiriadur Ysgrythyrol eiriau, pobl a lleoedd y Beibl", 832, 1000),
    "gee": _f("Portrait_of_Thomas_Gee_(4672372).jpg", "Unknown artist; National Library of Wales", _PD,
              "Thomas Gee of Denbigh, who printed Daniel Silvan Evans’s English and Welsh Dictionary",
              "Thomas Gee o Ddinbych, a argraffodd An English and Welsh Dictionary Daniel Silvan Evans", 646, 1000),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the National Library, which keeps them all.
TOP = "Aberystwyth, National Library of Wales - geograph.org.uk - 3332885.jpg"
TOP_CREDIT = ("Christopher Hilton", "CC BY-SA 2.0", _SA2[1],
              "The National Library of Wales at Aberystwyth, which keeps the old Welsh dictionaries and the manuscripts of their makers",
              "Llyfrgell Genedlaethol Cymru yn Aberystwyth, sy’n cadw’r hen eiriaduron Cymraeg a llawysgrifau eu gwneuthurwyr")

STORY = dict(id="welsh-dictionaries", era="tudor", art="book", mins=13, figs=FIGS,
  people=["william-salesbury", "john-davies-mallwyd", "lewis-morris", "william-owen-pughe", "thomas-charles", "thomas-gee", "iolo-morganwg", "edward-lhuyd"],
  places=[],
  events=["The first Welsh dictionary", "John Davies’s dictionary"],
  links=[("library.html#dictionaries", "The old Welsh dictionaries, to read in full", "Yr hen eiriaduron Cymraeg, i’w darllen yn llawn"),
         ("event-the-first-welsh-dictionary.html", "The first Welsh dictionary, 1547", "Y geiriadur Cymraeg cyntaf, 1547"),
         ("event-john-daviess-dictionary.html", "John Davies’s dictionary, 1632", "Geiriadur John Davies, 1632"),
         ("story-lost-letters.html", "The lost letters of Welsh", "Llythrennau coll y Gymraeg"),
         ("person-william-salesbury.html", "William Salesbury", "William Salesbury"),
         ("person-john-davies-mallwyd.html", "John Davies of Mallwyd", "John Davies, Mallwyd"),
         ("person-william-owen-pughe.html", "William Owen Pughe", "William Owen Pughe")],
  en="The great Welsh dictionaries, from Salesbury to Silvan Evans",
  cy="Y geiriaduron Cymraeg mawr, o Salesbury i Silvan Evans",
  sumEn="From William Salesbury’s first Welsh dictionary of 1547 to Silvan Evans’s great Geiriadur Cymraeg: the clergymen, printers and almanac-makers who gathered every word of Welsh, Thomas Jones’s Y Gymraeg yn ei Disgleirdeb of 1688 among them, and every dictionary to read in full.",
  sumCy="O eiriadur Cymraeg cyntaf William Salesbury yn 1547 hyd at Eiriadur Cymraeg mawr Silvan Evans: y clerigwyr, yr argraffwyr a’r gwneuthurwyr almanaciau a gasglodd bob gair o’r Gymraeg, Y Gymraeg yn ei Disgleirdeb Thomas Jones o 1688 yn eu plith, a phob geiriadur i’w ddarllen yn llawn.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
_IA = "https://archive.org/details/"
REFS = {
 "welsh-dictionaries": dict(dwb=["william-salesbury", "john-davies-mallwyd", "william-owen-pughe"], items=[
   (_O, "William Salesbury", "A Dictionary in Englyshe and Welshe", "London: John Waley, 1547",
    "The first Welsh dictionary, the scan of the 1547 printing.",
    "Y geiriadur Cymraeg cyntaf, sgan argraffiad 1547.",
    _IA + "bim_early-english-books-1475-1640_a-dictonary-in-englyshe-_salesbury-william_1547"),
   (_W, "Llewelyn Hopwood (ed.)", "A Dictionary in English and Welsh (1547): a digital edition", "Taylor Editions, Taylor Institution, University of Oxford",
    "A nine-page extract of Salesbury’s dictionary, edited online, with an introduction to the man and the book.",
    "Detholiad naw tudalen o eiriadur Salesbury, wedi’i olygu ar-lein, gyda chyflwyniad i’r gŵr a’r llyfr.",
    "https://ora.ox.ac.uk/objects/uuid:189be6e9-f62e-4727-bcc2-d3252a34928e"),
   (_O, "John Davies of Mallwyd", "Antiquae Linguae Britannicae et Linguae Latinae Dictionarium Duplex", "London, 1632",
    "The great Welsh–Latin and Latin–Welsh dictionary, with the Welsh proverbs.",
    "Y geiriadur mawr Cymraeg–Lladin a Lladin–Cymraeg, gyda’r diarhebion Cymraeg.",
    _IA + "b30321372"),
   (_O, "Thomas Jones", "Y Gymraeg yn ei Disgleirdeb: The British Language in its Lustre", "London, 1688",
    "The pocket Welsh–English dictionary of the almanac-maker of Tre’r Ddôl.",
    "Geiriadur poced Cymraeg–Saesneg gwneuthurwr almanaciau Tre’r Ddôl.",
    _IA + "bim_early-english-books-1641-1700_the-british-language-its_jones-thomas-of-shrewb_1688"),
   (_O, "Thomas Richards", "Antiquae Linguae Britannicae Thesaurus", "Bristol, 1753",
    "The Welsh–English dictionary of the curate of Coychurch, kept close at hand by the poets.",
    "Geiriadur Cymraeg–Saesneg curad Llangrallo, a gadwai’r beirdd wrth law.",
    _IA + "bim_eighteenth-century_antiqu-lingu-britannic_richards-thomas_1753"),
   (_O, "William Owen Pughe", "A Dictionary of the Welsh Language, Explained in English", "London, 1803",
    "Pughe’s great dictionary in two volumes, with a Welsh grammar.",
    "Geiriadur mawr Pughe mewn dwy gyfrol, gyda gramadeg Cymraeg.",
    _IA + "b2932662x_0001"),
   (_O, "D. Silvan Evans", "Geiriadur Cymraeg: A Dictionary of the Welsh Language", "Carmarthen: W. Spurrell, 1887–1906",
    "The great historical dictionary of the Victorian age, A to E.",
    "Geiriadur hanesyddol mawr oes Victoria, A hyd E.",
    _IA + "dictionarywelsh00unkngoog"),
   (_W, "University of Wales", "Geiriadur Prifysgol Cymru: A Dictionary of the Welsh Language", "free online",
    "The full historical dictionary of Welsh, the heir of all the dictionaries on this page.",
    "Geiriadur hanesyddol llawn y Gymraeg, etifedd yr holl eiriaduron ar y dudalen hon.",
    "https://geiriadur.ac.uk/"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

CITES = dict([
    _src("wd-nlw-lustre", "NLW, Lustre", "LlGC, Lustre",
         "The British language in its lustre",
         "National Library of Wales, digital exhibition: dictionaries and grammars", "Llyfrgell Genedlaethol Cymru, arddangosfa ddigidol: geiriaduron a gramadegau",
         "Thomas Jones’s dictionary of 1688, pocket-sized and fairly cheap, aimed at ordinary readers rather than the educated few who used Davies’s Latin work; it took Davies’s Welsh–Latin section as its starting point, and was meant to help people read, write and spell both Welsh and English.",
         "Geiriadur Thomas Jones o 1688, maint poced a gweddol rad, i ddarllenwyr cyffredin yn hytrach na’r ychydig dysgedig a ddefnyddiai waith Lladin Davies; cymerodd adran Gymraeg–Lladin Davies yn fan cychwyn, a’i fwriad oedd helpu pobl i ddarllen, ysgrifennu a sillafu Cymraeg a Saesneg.",
         url="https://www.library.wales/discover-learn/digital-exhibitions/europeana-rise-of-literacy/dictionaries-and-grammars/the-british-language-in-its-lustre"),
    _src("wd-umich-lustre", "Jones, 1688", "Jones, 1688",
         "The British language in its lustre, or, A copious dictionary of Welsh and English",
         "Thomas Jones (London: Lawrence Baskervile and John Marsh, 1688); text of the title page, Early English Books Online, University of Michigan",
         "Thomas Jones (Llundain: Lawrence Baskervile a John Marsh, 1688); testun yr wynebddalen, Early English Books Online, Prifysgol Michigan",
         "Title page: containing many more British words than are in Mr. Davies’s Antiquae linguae Britannicae dictionarium duplex; first, explaining the hard British words by more familiar words in the same tongue; secondly, shewing the proper English to every British word; amplified with the geographical names of the countreys, counties, cities, towns and places in Great Britain in the antient British and present English; with plain and easie directions to Welshmen for the true pronouncing of the English tongue by a short introduction in the British language. Welsh title: Y Gymraeg yn ei disgleirdeb, neu, Helaeth eir-lyfr Cymraeg a Saesnaeg.",
         "Yr wynebddalen: llawer mwy o eiriau Brythoneg nag sydd yn Dictionarium Duplex Mr Davies; yn gyntaf, yn egluro’r geiriau Brythoneg anodd â geiriau mwy cyfarwydd yn yr un iaith; yn ail, yn dangos y Saesneg priodol i bob gair Brythoneg; gydag enwau daearyddol gwledydd, siroedd, dinasoedd, trefi a lleoedd Prydain yn yr hen Frythoneg a’r Saesneg; gyda chyfarwyddiadau plaen i Gymry ynganu Saesneg mewn cyflwyniad byr yn yr iaith Frythoneg. Teitl Cymraeg: Y Gymraeg yn ei disgleirdeb, neu, Helaeth eir-lyfr Cymraeg a Saesnaeg.",
         url="https://quod.lib.umich.edu/e/eebo/A47085.0001.001/1:6?rgn=div1&view=fulltext"),
    _src("wd-nlw-davies", "NLW, Davies 1632", "LlGC, Davies 1632",
         "Antiquae linguae Britannicae",
         "National Library of Wales, digital exhibition: dictionaries and grammars", "Llyfrgell Genedlaethol Cymru, arddangosfa ddigidol: geiriaduron a gramadegau",
         "John Davies’s Dictionarium Duplex (1632): its preface presented a notable argument about the uniqueness of the Welsh language, its history and its place among the languages of the world; the book drew on Welsh poetry from about the sixth century down to the seventeenth; its publication is counted one of the most important events in the history of the Welsh language in the seventeenth century.",
         "Dictionarium Duplex John Davies (1632): cyflwynai ei ragymadrodd ddadl nodedig am arbenigrwydd yr iaith Gymraeg, ei hanes a’i lle ymhlith ieithoedd y byd; tynnai’r llyfr ar farddoniaeth Gymraeg o tua’r chweched ganrif hyd yr ail ganrif ar bymtheg; cyfrifir ei gyhoeddi yn un o ddigwyddiadau pwysicaf hanes yr iaith Gymraeg yn yr ail ganrif ar bymtheg.",
         url="https://www.library.wales/discover-learn/digital-exhibitions/books/dictionaries-and-grammars/antiquae-linguae-britannicae"),
    _src("wd-nlw-proverbs", "NLW, proverbs", "LlGC, diarhebion",
         "Proverbs, Welsh",
         "National Library of Wales Archives and Manuscripts, catalogue", "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru, catalog",
         "John Davies published in the Dictionarium Duplex just under 1,600 of the roughly 2,400 proverbs in his manuscript collection.",
         "Cyhoeddodd John Davies yn y Dictionarium Duplex ychydig dan 1,600 o’r tua 2,400 o ddiarhebion yn ei gasgliad llawysgrif.",
         url="https://archives.library.wales/index.php/proverbs-welsh-3"),
    _src("wd-dwb-wiliems", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Wiliems, Thomas (1545 or 1546 – 1622?), of Trefriw, priest, scribe, lexicographer and physician", *_DWB,
         "His Latin–Welsh dictionary, Thesaurus Linguae Latinae et Cambrobrytannicae, based in the main on the Latin–English dictionary of Thomas Thomas, gives several Welsh words for each Latin one, with quotations from the manuscripts he had read; in 1620 he wrote that gathering the material took fifty years and writing it four; three closely written quarto volumes (Peniarth MS 228); Sir John Wynn agreed to arrange its printing, but Wiliems died, probably in 1622; the manuscripts passed to Wynn, and Dr John Davies used the work as the basis of the Latin–Welsh part of the Dictionarium Duplex (1632).",
         "Ei eiriadur Lladin–Cymraeg, Thesaurus Linguae Latinae et Cambrobrytannicae, yn seiliedig yn bennaf ar eiriadur Lladin–Saesneg Thomas Thomas, yn rhoi sawl gair Cymraeg i bob un Lladin, gyda dyfyniadau o’r llawysgrifau a ddarllenasai; yn 1620 ysgrifennodd fod casglu’r deunydd wedi cymryd hanner can mlynedd a’i ysgrifennu bedair; tair cyfrol bedwarplyg o ysgrifen glòs (Peniarth 228); cytunodd Syr John Wynn i drefnu ei argraffu, ond bu farw Wiliems, yn 1622 yn ôl pob tebyg; aeth y llawysgrifau i Wynn, a defnyddiodd Dr John Davies y gwaith yn sail rhan Ladin–Gymraeg y Dictionarium Duplex (1632).",
         url="https://biography.wales/article/s-WILI-THO-1545"),
    _src("wd-dwb-roderick", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Roderick, John (John or Siôn Rhydderch) (1673 – 1735), grammarian, printer and publisher of almanacks and books, poet and eisteddfodwr", *_DWB,
         "His almanacs ran from 1715 until 1735 (for 1736), nearly all from Shrewsbury; he printed and published there his Grammadeg Cymraeg (1728); with the collaboration of John Williams of Witley, Salop, he produced and published an English and Welch Dictionary, of which three editions appeared.",
         "Rhedodd ei almanaciau o 1715 hyd 1735 (am 1736), bron i gyd o’r Amwythig; argraffodd a chyhoeddodd yno ei Grammadeg Cymraeg (1728); gyda chydweithrediad John Williams o Witley, Swydd Amwythig, cynhyrchodd a chyhoeddodd An English and Welch Dictionary, a ymddangosodd mewn tri argraffiad.",
         url="https://biography.wales/article/s-RODE-JOH-1675"),
    _src("wd-ia-roderick", "Roderick, 1737", "Roderick, 1737",
         "The English and Welch Dictionary: or, the English before the Welch",
         "John Roderick and John Williams (Shrewsbury, 1737); scan on the Internet Archive", "John Roderick a John Williams (Amwythig, 1737); sgan ar yr Internet Archive",
         "Title page: originally began by John Roderick, and now finished and completed with several hundred additional words, by the Revd. Mr John Williams; printed at Shrewsbury, 1737.",
         "Yr wynebddalen: wedi’i ddechrau gan John Roderick, ac wedi’i orffen a’i gwblhau gyda channoedd lawer o eiriau ychwanegol gan y Parch. John Williams; argraffwyd yn yr Amwythig, 1737.",
         url="https://archive.org/details/englishandwelch00conggoog"),
    _src("wd-dwb-richards", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Richards, Thomas (1710 – 1790), cleric and lexicographer", *_DWB,
         "Licensed perpetual curate of Coychurch (Llangrallo) in 1742, where he stayed until his death; Antiquæ linguæ Britannicæ thesaurus: being a British, or Welsh–English dictionary (Bristol, 1753), another edition 1759; a work kept close at hand by the bards of the second half of the eighteenth century; he was one of the men who aroused the interest of Iolo Morganwg; a prospectus for an enlarged work was issued in 1790, a few months before his death; he died 20 March 1790, aged eighty, leaving his books and manuscripts to Edward Thomas of Tre-groes.",
         "Trwyddedwyd yn gurad parhaol Llangrallo yn 1742, lle y bu hyd ei farw; Antiquæ linguæ Britannicæ thesaurus: being a British, or Welsh–English dictionary (Bryste, 1753), argraffiad arall 1759; gwaith a gadwai beirdd ail hanner y ddeunawfed ganrif wrth law; roedd yn un o’r gwŷr a ddeffrôdd ddiddordeb Iolo Morganwg; cyhoeddwyd prosbectws am waith helaethach yn 1790, ychydig fisoedd cyn ei farw; bu farw 20 Mawrth 1790, yn bedwar ugain oed, gan adael ei lyfrau a’i lawysgrifau i Edward Thomas o Dre-groes.",
         url="https://biography.wales/article/s-RICH-THO-1710"),
    _src("wd-dwb-wevans", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Evans, William (fl. 1768–1776), Presbyterian minister and lexicographer", *_DWB,
         "From Carmarthenshire; in 1771 he published at Carmarthen A new English–Welsh dictionary, of which a second edition followed; minister at Sherborne in 1776, then Moretonhampstead. The second edition (1812) was revised and corrected by Thomas Richards, as its title page says.",
         "O Sir Gaerfyrddin; yn 1771 cyhoeddodd yng Nghaerfyrddin A new English–Welsh dictionary, a gafodd ail argraffiad; gweinidog yn Sherborne yn 1776, wedyn Moretonhampstead. Diwygiwyd yr ail argraffiad (1812) gan Thomas Richards, fel y dywed ei wynebddalen.",
         url="https://biography.wales/article/s-EVAN-WIL-1776"),
    _src("wd-ia-wevans", "W. Evans, 1771", "W. Evans, 1771",
         "A new English–Welsh dictionary: containing all words necessary for reading an English author",
         "William Evans (Carmarthen: J. Ross and R. Rhydero, 1771); scan on the Internet Archive", "William Evans (Caerfyrddin: J. Ross ac R. Rhydero, 1771); sgan ar yr Internet Archive",
         "The 1771 printing, from the Bodleian copy.", "Argraffiad 1771, o gopi’r Bodleian.",
         url="https://archive.org/details/anewenglishwels00evangoog"),
    _src("wd-dwb-walters", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Walters, John (1721 – 1797), cleric and lexicographer", *_DWB,
         "Rector of Llandough near Cowbridge; part one of his English–Welsh dictionary appeared from the Cowbridge press on 5 April 1770; fourteen parts were issued between 1770 and 1783, and the remainder printed in London in 1794 with the help of Owain Myfyr; based on the unpublished dictionary of William Gambold, but Walters was assiduous in collecting material of all kinds; he showed how English idioms could be rendered in Welsh, and coined a large number of words which have become established in the Welsh vocabulary; two editions were published in the nineteenth century; it was the work Daniel Silvan Evans had at his elbow when compiling his English–Welsh dictionary.",
         "Rheithor Llandochau ger y Bont-faen; daeth rhan gyntaf ei eiriadur Saesneg–Cymraeg o wasg y Bont-faen ar 5 Ebrill 1770; cyhoeddwyd pedair rhan ar ddeg rhwng 1770 a 1783, ac argraffwyd y gweddill yn Llundain yn 1794 gyda chymorth Owain Myfyr; yn seiliedig ar eiriadur anghyhoeddedig William Gambold, ond casglodd Walters ddeunydd o bob math yn ddyfal; dangosodd sut y gellid troi idiomau Saesneg i’r Gymraeg, a bathodd nifer fawr o eiriau sydd wedi ennill eu lle yng ngeirfa’r Gymraeg; cyhoeddwyd dau argraffiad yn y bedwaredd ganrif ar bymtheg; hwn oedd y gwaith a gadwai Daniel Silvan Evans wrth ei benelin wrth lunio ei eiriadur Saesneg–Cymraeg.",
         url="https://biography.wales/article/s-WALT-JOH-1721"),
    _src("wd-dwb-rhysthomas", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Thomas, Rhys (1720? – 1790), printer", *_DWB,
         "Printer at Cowbridge; it has been suggested that he was urged to set up his press there by the lexicographer John Walters, who lived at Llandough nearby.",
         "Argraffydd yn y Bont-faen; awgrymwyd mai’r geiriadurwr John Walters, a oedd yn byw yn Llandochau gerllaw, a’i hanogodd i sefydlu ei wasg yno.",
         url="https://biography.wales/article/s-THOM-RHY-1720"),
    _src("wd-ia-pughe", "Pughe, 1803", "Pughe, 1803",
         "A dictionary of the Welsh language, explained in English; with numerous illustrations, from the literary remains and from the living speech of the Cymmry. To which is prefixed, the Welsh grammar",
         "William Owen Pughe; scan on the Internet Archive", "William Owen Pughe; sgan ar yr Internet Archive",
         "The title of Pughe’s dictionary, as printed.", "Teitl geiriadur Pughe, fel yr argraffwyd ef.",
         url="https://archive.org/details/b2932662x_0001"),
    _src("wd-ia-charles", "Charles, 1863", "Charles, 1863",
         "Geiriadur Ysgrythyrol",
         "Thomas Charles (Utica, N.Y.: E. E. Roberts, 1863), two volumes; scan of the Library of Congress copy on the Internet Archive", "Thomas Charles (Utica, Efrog Newydd: E. E. Roberts, 1863), dwy gyfrol; sgan o gopi Llyfrgell y Gyngres ar yr Internet Archive",
         "An American printing of Thomas Charles’s dictionary of the Bible, for the Welsh of the United States.",
         "Argraffiad Americanaidd o eiriadur Beiblaidd Thomas Charles, i Gymry’r Unol Daleithiau.",
         url="https://archive.org/details/geiriadurysgryth00char"),
    _src("wd-dwb-spurrell", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Spurrell family, of Carmarthen, printers", *_DWB,
         "William Spurrell (1813–1889), born at Carmarthen, apprenticed there in 1830, worked in London for Bradbury and Evans, and returned in 1840 to open his own printing works; his chief publications were a dictionary of the Welsh and English languages (1848) and an English–Welsh dictionary (1853), and a Welsh grammar (second edition 1853); editor and owner of Yr Haul from 1857 to 1884; his son Walter Spurrell carried on the dictionaries, and the revision by J. Bodvan Anwyl is known as Geiriadur Bodfan.",
         "William Spurrell (1813–1889), a aned yng Nghaerfyrddin, yn brentis yno yn 1830, bu’n gweithio yn Llundain i Bradbury and Evans, a dychwelodd yn 1840 i agor ei weithdy argraffu ei hun; ei brif gyhoeddiadau oedd geiriadur o’r ieithoedd Cymraeg a Saesneg (1848) a geiriadur Saesneg–Cymraeg (1853), a gramadeg Cymraeg (ail argraffiad 1853); golygydd a pherchennog Yr Haul o 1857 hyd 1884; parhaodd ei fab Walter Spurrell â’r geiriaduron, a gelwir adolygiad J. Bodvan Anwyl yn Eiriadur Bodfan.",
         url="https://biography.wales/article/s-SPUR-CAE-1775"),
    _src("wd-dwb-silvan", "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Evans, Daniel Silvan (1818 – 1903), cleric, translator, editor and lexicographer", *_DWB,
         "Born at Fron Wilym Uchaf, Llanarth, Cardiganshire, on 11 January 1818, son of Silvanus and Sarah Evans; in 1847 he began to publish An English and Welsh Dictionary (Denbigh, 1852–1858), the first volume completed in 1852 and the second in 1858, giving it his whole time; he taught Welsh at the University College of Wales, Aberystwyth, from 1875; Geiriadur Cymreig Cymraeg (1868); his great dictionary was never completed, though most of the material was ready, for he died on 13 April 1903, and was buried in Cemaes churchyard, near Llanwrin.",
         "Ganed yn Fron Wilym Uchaf, Llanarth, Ceredigion, ar 11 Ionawr 1818, mab Silvanus a Sarah Evans; yn 1847 dechreuodd gyhoeddi An English and Welsh Dictionary (Dinbych, 1852–1858), y gyfrol gyntaf yn gyflawn yn 1852 a’r ail yn 1858, gan roi ei holl amser iddo; bu’n dysgu Cymraeg yng Ngholeg Prifysgol Cymru, Aberystwyth, o 1875; Geiriadur Cymreig Cymraeg (1868); ni orffennwyd ei eiriadur mawr, er bod y rhan fwyaf o’r deunydd yn barod, oherwydd bu farw ar 13 Ebrill 1903, a’i gladdu ym mynwent Cemaes, ger Llanwrin.",
         url="https://biography.wales/article/s-EVAN-SIL-1818"),
    _src("wd-bywg-silvan", "Y Bywgraffiadur", "Y Bywgraffiadur",
         "Evans, Daniel Silvan (1818 – 1903), geiriadurwr",
         "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (in Welsh)", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Geiriadur Cymraeg came out in parts from 1887 to 1896, published by Spurrell at Carmarthen; three volumes, covering only A, B, C and D, reached 1,828 large double-column pages; he did not finish it; a fifth and last part, reaching only into the letter E, was published in 1906.",
         "Daeth Geiriadur Cymraeg allan fesul rhan o 1887 hyd 1896, gan Spurrell yng Nghaerfyrddin; cyrhaeddodd tair cyfrol, yn cwmpasu A, B, C a D yn unig, 1,828 o dudalennau mawr dwy golofn; ni orffennodd ef; cyhoeddwyd pumed rhan, a’r olaf, yn cyrraedd i mewn i’r llythyren E yn unig, yn 1906.",
         url="https://bywgraffiadur.cymru/article/c-EVAN-SIL-1818", lang="cy"),
    _src("wd-hathi-silvan", "HathiTrust", "HathiTrust",
         "A dictionary of the Welsh language",
         "HathiTrust Digital Library, catalogue record", "Llyfrgell Ddigidol HathiTrust, cofnod catalog",
         "D. Silvan Evans, A dictionary of the Welsh language (Carmarthen: W. Spurrell, 1887–1906), issued in parts; part 4 by D. Silvan Evans and J. Henry Silvan Evans.",
         "D. Silvan Evans, A dictionary of the Welsh language (Caerfyrddin: W. Spurrell, 1887–1906), a gyhoeddwyd fesul rhan; rhan 4 gan D. Silvan Evans a J. Henry Silvan Evans.",
         url="https://catalog.hathitrust.org/Record/100183712"),
    _src("wd-ia-silvan-en", "Silvan Evans, 1852", "Silvan Evans, 1852",
         "An English and Welsh dictionary: adapted to the present state of science and literature",
         "D. Silvan Evans (Denbigh: Thomas Gee, 1852–1858); scan on the Internet Archive", "D. Silvan Evans (Dinbych: Thomas Gee, 1852–1858); sgan ar yr Internet Archive",
         "Title page: an English and Welsh dictionary, adapted to the present state of science and literature, in which the English words are deduced from their originals, and explained by their synonyms in the Welsh language; Denbigh: printed and published by Thomas Gee.",
         "Yr wynebddalen: geiriadur Saesneg a Chymraeg, wedi’i gymhwyso at gyflwr presennol gwyddoniaeth a llenyddiaeth, lle y tarddir y geiriau Saesneg o’u gwreiddiau a’u hegluro â’u cyfystyron yn yr iaith Gymraeg; Dinbych: argraffwyd a chyhoeddwyd gan Thomas Gee.",
         url="https://archive.org/details/anenglishandwel00evangoog"),
    _src("wd-nlw-gpc", "NLW, GPC", "LlGC, GPC",
         "Geiriadur Prifysgol Cymru",
         "National Library of Wales Archives and Manuscripts; HathiTrust catalogue", "Archifau a Llawysgrifau Llyfrgell Genedlaethol Cymru; catalog HathiTrust",
         "The University of Wales dictionary of the Welsh language, begun in 1921, issued in parts from 1950, and completed in 2002.",
         "Geiriadur Prifysgol Cymru o’r iaith Gymraeg, a ddechreuwyd yn 1921, a gyhoeddwyd fesul rhan o 1950 ymlaen, ac a gwblhawyd yn 2002.",
         url="https://archives.library.wales/index.php/geiriadur-prifysgol-cymru"),
])
