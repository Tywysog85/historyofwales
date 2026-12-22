# The Black Ox Bank: Banc yr Eidion Du of Llandovery, and the Black Sheep Bank of Aberystwyth and Tregaron: the long
# read on the drovers' banks (story-black-ox-bank.html, at /en/long-reads/black-ox-bank and, with a Welsh name of its
# own, /cy/erthyglau/banc-yr-eidion-du: CY_NAMES in src/routes.py), its pictures, sources and reading list, and the
# person David Jones of Llandovery (fuller page in src/person_long_industrial_l.py). Asked for by Ifan, 19 November 2026
# ("do a page on Black Ox Bank", "and black sheep bank", "have a page on David Jones of Llandovery"). Ifan is writing
# the drovers page himself, so the drovers are told here only as far as the bank needs them.
#
# Sources, read through the PC on 19 November 2026 (_work\blackox\, no Wikipedia): the Archives Hub records of David
# Jones & Co. and Jones, Evans & Co. (Lloyds Banking Group Archives); Cadw's listings of the King's Head (10995), Prospect
# House (10987), Bank House (10972) and the gatepiers (82880); R. O. Roberts, Welsh History Review 16 (1992), pp. 304-307;
# Ceredigion X (1987), p. 365; the British Museum and Amgueddfa Cymru records of the notes, the 1875 cheque, Mr Picton's
# letter and Richard Williams's Black Sheep notes; People's Collection Wales; the Wayback copy of Cofgar's £8 note page;
# the town council plaque (photograph on geograph); Herefordshire Through Time and the FUW for the droving roads.
# Notes:
#  - The Dictionary of Welsh Biography has no article on David Jones, his family or either bank (the PC went through its
#    whole index), so none is cited.
#  - Dates differ: born 1756 (plaque) or 1758 (gatepiers); died 1839 (Archives Hub, gatepiers, Roberts) or 1840 (plaque,
#    Cadw Bank House). The page gives both births and 1839 for the death. High Sheriff "182?" on the pier: "in the 1820s".
#  - Black Sheep Bank: about 1810 to 1814 (Roberts; Ceredigion 1987); "1815" in popular sources is not used. Its
#    partners' first names (John Evans, Joseph Jones) are found only on Wikipedia, so only "Evans, Jones, Davies & Co."
#    and William Davies, who signed the notes, are named. The £5 and £10 "rams" (Wikipedia only) are left out. The FUW's
#    "founded by sheep drovers" has no source and is not used.
#  - Roberts argues that the idea of banks founded by drovers was spread by Green, Skeel and R. T. Jenkins; the page
#    gives his finding the proud way round: of 42 Welsh banks of 1770-1815, the Black Ox alone was founded by a drover.
#  - "Banc y Ddafad Ddu Printed 1810 - 1814 Bank of Wales.png" on Commons is Richard Williams's note of 1969-70, not an
#    old note: not used. Commons has no picture of a Black Ox note.
#  - Herefordshire Through Time names the founder "John Jones": used only for the droving roads.
#  - No audio until every page is a 5-minute read (Ifan, 19 November 2026).

from blackox_en import P as _EN
from blackox_cy import P as _CY
from refs import B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "kings-head-1885": _f("The Kings Head, Llanymddyfri (8286323253).jpg", "John Thomas, National Library of Wales", _PD,
                          "The King’s Head on the Market Square at Llandovery about 1885, photographed by John Thomas: the Black Ox Bank began in its rear wing in 1799",
                          "Y King’s Head ar Sgwâr y Farchnad yn Llanymddyfri tua 1885, llun gan John Thomas: dechreuodd Banc yr Eidion Du yn ei adain gefn yn 1799", 605, 434),
    "kings-head": _f("Llanymddyfri 08 Kings Head.JPG", "Llywelyn2000", _SA3,
                     "The King’s Head today, at the corner of Stone Street and the Market Square: the lower wing to the right was the first office of the Bank of the Black Ox",
                     "Y King’s Head heddiw, ar gornel Stryd y Cerrig a Sgwâr y Farchnad: yr adain isaf ar y dde oedd swyddfa gyntaf Banc yr Eidion Du", 3648, 2048),
    "prospect": _f("High street bank, Llandovery - geograph.org.uk - 1508807.jpg", "Pauline Eccles", _SA2,
                   "Prospect House on the High Street, made the bank’s head office in 1903 and a branch of Lloyds since 1909",
                   "Prospect House ar y Stryd Fawr, a wnaed yn brif swyddfa’r banc yn 1903 ac sy’n gangen o Lloyds ers 1909", 640, 480),
    "plaque": _f("Plaque outside Lloyds Bank, Llandovery - geograph.org.uk - 7147003.jpg", "Jeff Gogarty", _SA2,
                 "The town council’s plaque outside the bank: ‘Here in 1799 was established the Black Ox Bank by the drover, David Jones of Blaen-nos’",
                 "Plac cyngor y dref y tu allan i’r banc: ‘Yma yn 1799 sefydlwyd Banc yr Eidion Du gan y porthmon, David Jones, Blaen-nos’", 1200, 1600),
    "sheep": _f("Aberystwith and Tregaron Bank, £2 banknote.jpg", "Anatiomaros", _SA4,
                "A two-pound note of the Aberystwith and Tregaron Bank, 10 January 1814: the sheep at the left tell its value",
                "Papur dwy bunt Banc Aberystwyth a Thregaron, 10 Ionawr 1814: mae’r defaid ar y chwith yn dweud ei werth", 1124, 602),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the King's Head about 1885.
TOP = FIGS["kings-head-1885"][0]
TOP_CREDIT = FIGS["kings-head-1885"][1:6]

STORY = dict(id="black-ox-bank", era="industrial", art="horse", mins=11, figs=FIGS,
  people=["david-jones-llandovery"],
  places=[],
  events=[],
  links=[("person-david-jones-llandovery.html", "David Jones of Llandovery, founder of the Black Ox Bank", "David Jones o Lanymddyfri, sylfaenydd Banc yr Eidion Du"),
         ("town-llandovery.html", "Llandovery", "Llanymddyfri"),
         ("town-tregaron.html", "Tregaron", "Tregaron"),
         ("town-lampeter.html", "Lampeter", "Llanbedr Pont Steffan"),
         ("town-llandeilo.html", "Llandeilo", "Llandeilo"),
         ("a-z.html#az-drovers", "The drovers, in the A to Z", "Y porthmyn, yn yr A i Y"),
         ("story-coins.html", "Coins found in Wales", "Darnau arian a gafwyd yng Nghymru"),
         ("story-wool-and-the-looms.html", "Wool, flannel and the looms of Wales", "Gwlân, gwlanen a gwyddiau Cymru")],
  en="The Black Ox Bank: the drovers’ bank of Llandovery, and the Black Sheep Bank",
  cy="Banc yr Eidion Du: banc y porthmyn yn Llanymddyfri, a Banc y Ddafad Ddu",
  sumEn="In 1799 David Jones opened a bank in the back of the King’s Head at Llandovery. Its notes carried a black ox, west Wales trusted it more than the Bank of England, and the ox was still on the cheques after Lloyds took it over in 1909. With its cousin, the Black Sheep Bank, whose notes were counted in sheep.",
  sumCy="Yn 1799 agorodd David Jones fanc yng nghefn y King’s Head yn Llanymddyfri. Roedd eidion du ar ei bapurau, ymddiriedai gorllewin Cymru ynddo’n fwy nag ym Manc Lloegr, ac roedd yr eidion ar y sieciau o hyd wedi i Lloyds ei gymryd yn 1909. Gyda’i gefnder, Banc y Ddafad Ddu, y cyfrifid ei bapurau mewn defaid.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the person (people2.py adds PEOPLE; the fuller page is
# in src/person_long_industrial_l.py)
from people2a import P as _P
PEOPLE = [
 _P("david-jones-llandovery", "industrial", "1756 or 1758 – 1839", "David Jones of Llandovery", "David Jones o Lanymddyfri", "Founder of the Black Ox Bank", "Sylfaenydd Banc yr Eidion Du", "", "enterprise",
    "Farmer’s son of Blaen-nos and cattle dealer who founded Banc yr Eidion Du, the Black Ox Bank, at the King’s Head in Llandovery in 1799, the drovers’ bank that west Wales trusted for a hundred and ten years.",
    "Mab fferm o Flaen-nos a deliwr gwartheg a sefydlodd Fanc yr Eidion Du yn y King’s Head yn Llanymddyfri yn 1799, banc y porthmyn yr ymddiriedodd gorllewin Cymru ynddo am gant a deg o flynyddoedd.",
    ["David Jones was the son of a farmer of Blaen-nos near Llandovery and knew the cattle trade of the Tywi valley well. With the fortune his wife brought him he opened a bank in the rear wing of the King’s Head in 1799, to serve the drovers who walked the black cattle of Carmarthenshire to London.",
     "Its notes carried a black ox, and Banc yr Eidion Du survived the crises that closed many small banks. In 1839 it took over the Lampeter bank, and he died that year; his grandsons carried it on until it joined Lloyds in 1909."],
    ["Mab i ffermwr o Flaen-nos ger Llanymddyfri oedd David Jones, ac roedd yn adnabod masnach wartheg dyffryn Tywi yn dda. Gyda’r ffortiwn a ddaeth ei wraig iddo, agorodd fanc yn adain gefn y King’s Head yn 1799, i wasanaethu’r porthmyn a gerddai wartheg duon sir Gaerfyrddin i Lundain.",
     "Roedd eidion du ar ei bapurau, a goroesodd Banc yr Eidion Du yr argyfyngau a gaeodd lawer o fanciau bach. Yn 1839 cymerodd fanc Llanbedr drosodd, a bu farw yntau’r flwyddyn honno; cariodd ei wyrion y banc ymlaen nes iddo ymuno â Lloyds yn 1909."]),
]

# ---------------------------------------------------------------- reading list
REFS = {
 "black-ox-bank": dict(items=[
   (_B, "R. O. Roberts", "Financial developments in early modern Wales and the emergence of the first banks", "Welsh History Review 16 (1992), pp. 291–307",
    "The historian of Welsh banking on the first banks of Wales, the drovers, and the Black Ox and Black Sheep banks.",
    "Hanesydd bancio yng Nghymru ar fanciau cyntaf Cymru, y porthmyn, a banciau’r Eidion Du a’r Ddafad Ddu.",
    "https://journals.library.wales/view/1073091/1081601/326"),
   (_B, "Francis Green", "Early banks in West Wales", "West Wales Historical Records 6 (1916), pp. 129–164",
    "The first full account of the banks of Cardiganshire, Carmarthenshire and Pembrokeshire, the Black Ox and the Black Sheep among them.",
    "Yr hanes llawn cyntaf o fanciau sir Aberteifi, sir Gaerfyrddin a sir Benfro, gan gynnwys yr Eidion Du a’r Ddafad Ddu."),
   (_B, "A. T. Arber-Cooke", "Pages from the History of Llandovery", "vol. 2, 1994",
    "The town’s own historian, on the King’s Head and the bank.",
    "Hanesydd y dref ei hun, ar y King’s Head a’r banc."),
   (_B, "Richard Colyer", "The Welsh Cattle Drovers", "new edition, 2002",
    "The drovers, their roads and their trade with England.",
    "Y porthmyn, eu ffyrdd a’u masnach â Lloegr."),
   (_W, "Lloyds Banking Group Archives", "David Jones & Company Records (GB 386 A/48)", "Archives Hub",
    "The bank’s own story, from its founding in 1799 to Lloyds in 1909.",
    "Hanes y banc ei hun, o’i sefydlu yn 1799 hyd Lloyds yn 1909.",
    "https://archiveshub.jisc.ac.uk/data/gb386-a/48"),
   (_W, "Cadw", "The King’s Head, 1 Market Square, Llandovery (listed building 10995)", "Full Report for Listed Buildings",
    "The inn whose rear wing was the first office of the Bank of the Black Ox.",
    "Y dafarn yr oedd ei hadain gefn yn swyddfa gyntaf Banc yr Eidion Du.",
    "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=10995"),
   (_W, "British Museum", "Banknotes of the Llandovery Bank and of the Aberystwyth & Tregaron Bank", "Collection online",
    "The notes with the black ox and the black sheep.",
    "Y papurau â’r eidion du a’r ddafad ddu.",
    "https://www.britishmuseum.org/collection/object/C_CIB-7081"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id="
_MW = "https://museum.wales/collections/online/object/"
CITES = dict([
    _src("bx-hub", "Lloyds Banking Group Archives", "Archifau Grŵp Bancio Lloyds", "David Jones & Company Records (GB 386 A/48)",
         "Lloyds Banking Group Archives, on Archives Hub", "Archifau Grŵp Bancio Lloyds, ar Archives Hub",
         "Founded at Llandovery in 1799; the district famed for its black cattle; Llandovery a meeting point of the Carmarthenshire drovers, who walked the cattle to England and London and acted as financiers for the farmers; highwaymen on the routes, so they carried little cash; Jones the son of a local farmer, his wife bringing some £10,000, his capital; notes with a black ox, hence Banc yr Eidion Du; so trusted that Bank of England notes were long viewed with suspicion in west Wales; survived the crises of the early 19th century; took over Jones, Evans & Co. in 1839; Jones died a wealthy man that year; three grandsons: John at Llandovery, David at Llandeilo (1842), William at Lampeter; one of the largest banks in Carmarthenshire when Lloyds took it over in 1909; the ox on local Lloyds cheques for another 20 years; the founder’s initials over the main entrance.",
         "Sefydlwyd yn Llanymddyfri yn 1799; ardal enwog am ei gwartheg duon; Llanymddyfri’n fan cyfarfod porthmyn sir Gaerfyrddin, a gerddai’r gwartheg i Loegr a Llundain ac a weithredai fel arianwyr i’r ffermwyr; lladron pen ffordd ar y llwybrau, felly cariasant ychydig o arian; Jones yn fab i ffermwr lleol, a’i wraig yn dod â thua £10,000, ei gyfalaf; papurau ag eidion du, felly Banc yr Eidion Du; ymddiriedid cymaint ynddo nes yr edrychid yn amheus ar bapurau Banc Lloegr yng ngorllewin Cymru; goroesodd argyfyngau dechrau’r 19eg ganrif; cymerodd Jones, Evans & Co. drosodd yn 1839; bu farw Jones yn gyfoethog y flwyddyn honno; tri ŵyr: John yn Llanymddyfri, David yn Llandeilo (1842), William yn Llanbedr; un o fanciau mwyaf sir Gaerfyrddin pan gymerodd Lloyds ef yn 1909; yr eidion ar sieciau Lloyds lleol am 20 mlynedd arall; llythrennau blaen y sylfaenydd uwchben y brif fynedfa.",
         url="https://archiveshub.jisc.ac.uk/data/gb386-a/48"),
    _src("bx-hub-lampeter", "Lloyds Banking Group Archives", "Archifau Grŵp Bancio Lloyds", "Jones, Evans & Company Records (GB 386 A/48/1)",
         "Lloyds Banking Group Archives, on Archives Hub", "Archifau Grŵp Bancio Lloyds, ar Archives Hub",
         "Jones, Evans & Company was established at Lampeter in 1831 and taken over by David Jones & Company in 1839; two general ledgers, 1831–1862.",
         "Sefydlwyd Jones, Evans & Company yn Llanbedr Pont Steffan yn 1831 a’i gymryd drosodd gan David Jones & Company yn 1839; dau gyfriflyfr cyffredinol, 1831–1862.",
         url="https://archiveshub.jisc.ac.uk/data/gb386-a/48/1"),
    _src("bx-cadw-kingshead", "Cadw: King’s Head, Llandovery", "Cadw: King’s Head, Llanymddyfri", "The King’s Head, 1 Market Square, Llandovery (listed building 10995)",
         "Cadw, Full Report for Listed Buildings, Grade II", "Cadw, Adroddiad Llawn Adeiladau Rhestredig, Gradd II",
         "An inn of 16th-century origins on the corner of Stone Street and Market Square; the rear wing to Stone Street was the original premises of the Black Ox Bank from 1799 to 1848, founded by David Jones to serve the drovers; an inn by 1810, owned by 1836 by David Jones, banker; stables added in 1843; listed partly as the first office of the Bank of the Black Ox.",
         "Tafarn o darddiad yn yr 16eg ganrif ar gornel Stryd y Cerrig a Sgwâr y Farchnad; yr adain gefn i Stryd y Cerrig oedd adeilad gwreiddiol Banc yr Eidion Du o 1799 hyd 1848, a sefydlwyd gan David Jones i wasanaethu’r porthmyn; tafarn erbyn 1810, yn eiddo i David Jones, bancwr, erbyn 1836; stablau wedi’u hychwanegu yn 1843; rhestredig yn rhannol fel swyddfa gyntaf Banc yr Eidion Du.",
         url=_CADW + "10995"),
    _src("bx-cadw-prospect", "Cadw: Prospect House, Llandovery", "Cadw: Prospect House, Llanymddyfri", "Prospect House (Lloyds Bank), 14 High Street, Llandovery (listed building 10987)",
         "Cadw, Full Report for Listed Buildings, Grade II", "Cadw, Adroddiad Llawn Adeiladau Rhestredig, Gradd II",
         "A mid-18th-century town house remodelled in 1903 for David Jones & Co., the former Bank of the Black Ox founded by David Jones in 1799; the Evans family, having inherited the Jones family bank, made it the bank office; the bank was in Stone Street by the King’s Head 1799–1848 and at 19 Market Square 1848–1903; merged with Lloyds in 1909, who bought the house in 1920; Edwardian front with pink sandstone columns; a plaster relief portrait of David Jones inside.",
         "Tŷ tref o ganol y 18fed ganrif a ailwampiwyd yn 1903 i David Jones & Co., hen Fanc yr Eidion Du a sefydlwyd gan David Jones yn 1799; gwnaeth teulu Evans, a etifeddodd fanc teulu Jones, ef yn swyddfa’r banc; bu’r banc yn Stryd y Cerrig ger y King’s Head 1799–1848 ac yn 19 Sgwâr y Farchnad 1848–1903; unodd â Lloyds yn 1909, a brynodd y tŷ yn 1920; ffrynt Edwardaidd â cholofnau o dywodfaen pinc; portread cerfwedd plastr o David Jones y tu mewn.",
         url=_CADW + "10987"),
    _src("bx-cadw-bankhouse", "Cadw: Bank House, Llandovery", "Cadw: Bank House, Llanymddyfri", "Bank House, Llandovery (listed building 10972)",
         "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn Adeiladau Rhestredig",
         "Built about 1836–40 on the site of a tavern recorded as the Plume of Feathers in 1826 and the Black Ox in 1836, owned by David Jones of the Bank of the Black Ox; probably built by him, but never a bank; a ladies’ boarding school until 1844, later part of Llandovery College.",
         "Codwyd tua 1836–40 ar safle tafarn a gofnodwyd fel y Plume of Feathers yn 1826 a’r Black Ox yn 1836, yn eiddo i David Jones o Fanc yr Eidion Du; ef a’i cododd yn ôl pob tebyg, ond ni fu erioed yn fanc; ysgol breswyl i ferched hyd 1844, wedyn yn rhan o Goleg Llanymddyfri.",
         url=_CADW + "10972"),
    _src("bx-gatepiers", "Cadw: gatepiers, Prospect House", "Cadw: pyst giât, Prospect House", "Gatepiers and railings to Prospect House, Llandovery (listed building 82880)",
         "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn Adeiladau Rhestredig",
         "Piers probably of 1903, inscribed: ‘In memory of David Jones of Blaenos Born 1758 Founded the Bank 1799’ and ‘He was High Sheriff of Carmarthen 182? and died 1839’.",
         "Pyst o 1903 yn ôl pob tebyg, ag arysgrif: ‘In memory of David Jones of Blaenos Born 1758 Founded the Bank 1799’ a ‘He was High Sheriff of Carmarthen 182? and died 1839’.",
         url=_CADW + "82880"),
    _src("bx-roberts", "Roberts, 1992", "Roberts, 1992", "Financial developments in early modern Wales and the emergence of the first banks",
         "R. O. Roberts, Welsh History Review 16 (1992), pp. 304–307", "R. O. Roberts, Cylchgrawn Hanes Cymru 16 (1992), tt. 304–307",
         "42 banking partnerships set up in Wales 1770–1815, founded mostly by landowners, lawyers, manufacturers and traders; the drovers made and received payments and carried money from place to place; Banc y Ddafad Ddu of Aberystwyth and Tregaron, c.1810–1814, and Banc yr Eidion Du of Llandovery, later also Lampeter and Llandeilo, 1799–1909; J. P. Wilkins’s evidence of 1832 of a bank whose partners, ‘originally drovers themselves’, lent £8–10,000 to buy cattle with an agent at Barnet, almost certainly the Llandovery bank; ‘David Jones, Evan Jones & Co.’ in 1817, Evan Jones (1785–1820) the eldest son; Kilsby Jones: David Jones ‘thoroughly understood the business of cattle dealer’; the Black Ox alone of the 42 founded by a drover; in 1844 the Bank of England’s Swansea manager listed David Jones & Co. of Llandovery and Llandilo among the issuing bankers.",
         "42 o bartneriaethau bancio a sefydlwyd yng Nghymru 1770–1815, gan dirfeddianwyr, cyfreithwyr, gwneuthurwyr a masnachwyr gan mwyaf; gwnâi a derbyniai’r porthmyn daliadau a chludo arian o le i le; Banc y Ddafad Ddu Aberystwyth a Thregaron, tua 1810–1814, a Banc yr Eidion Du Llanymddyfri, wedyn Llanbedr a Llandeilo hefyd, 1799–1909; tystiolaeth J. P. Wilkins yn 1832 am fanc yr oedd ei bartneriaid ‘yn borthmyn eu hunain yn wreiddiol’ yn benthyca £8–10,000 i brynu gwartheg ag asiant yn Barnet, banc Llanymddyfri bron yn sicr; ‘David Jones, Evan Jones & Co.’ yn 1817, Evan Jones (1785–1820) yn fab hynaf; Kilsby Jones: roedd David Jones yn deall busnes y deliwr gwartheg yn drwyadl; yr Eidion Du yn unig o’r 42 a sefydlwyd gan borthmon; yn 1844 rhestrodd rheolwr Banc Lloegr yn Abertawe David Jones & Co. Llanymddyfri a Llandeilo ymhlith y bancwyr a gyhoeddai bapurau.",
         url="https://journals.library.wales/view/1073091/1081601/326"),
    _src("bx-ceredigion", "Ceredigion, 1987", "Ceredigion, 1987", "The Sales-Book of Samuel Williams, Aberystwyth Printer (part 2)",
         "Ceredigion 10, no. 4 (1987), p. 365", "Ceredigion 10, rhif 4 (1987), t. 365",
         "Evans, Jones and Davies operated from 1810 to 1814, their bank known as ‘Banc y Ddafad Ddu’; from 1816 to 1818 solicitors ordered from the printer letters to creditors and ‘200 Letters to the Debtors’ of the firm.",
         "Bu Evans, Jones a Davies yn gweithredu o 1810 hyd 1814, a’u banc yn cael ei adnabod fel ‘Banc y Ddafad Ddu’; o 1816 hyd 1818 archebodd cyfreithwyr gan yr argraffydd lythyrau at gredydwyr a ‘200 o lythyrau at ddyledwyr’ y cwmni.",
         url="https://journals.library.wales/view/1093205/1097087/406"),
    _src("bx-bm-llandovery", "British Museum", "Yr Amgueddfa Brydeinig", "Banknotes of the Llandovery Bank (CIB.7193, CIB.7188, 1981,1122.325 and others)",
         "British Museum, collection online", "Yr Amgueddfa Brydeinig, casgliad ar-lein",
         "About twenty Llandovery Bank notes of 1800–1812, each with the beast engraved at the left: a £10 note of 1800 (CIB.7193), a £1 note of 1811 (CIB.7188), and a £5 specimen made by Rowe & Osborne (1981,1122.325).",
         "Tua ugain o bapurau Banc Llanymddyfri o 1800–1812, pob un â’r anifail wedi’i ysgythru ar y chwith: papur £10 o 1800 (CIB.7193), papur £1 o 1811 (CIB.7188), a sbesimen £5 gan Rowe & Osborne (1981,1122.325).",
         url="https://www.britishmuseum.org/collection/object/C_CIB-7193"),
    _src("bx-bm-sheep", "British Museum", "Yr Amgueddfa Brydeinig", "£2 notes of the Aberystwyth & Tregaron Bank, 1814 (CIB.7081, CIB.7084)",
         "British Museum, collection online and Google Arts & Culture", "Yr Amgueddfa Brydeinig, casgliad ar-lein a Google Arts & Culture",
         "Notes of Evans, Jones, Davies & Co., made by J. & G. Pickett, issued at Aberystwyth in 1814; the £2 note with two sheep at the left; popularly the Bank of the Black Sheep, the number of sheep showing the value of the note, the ten-shilling note apparently with a black lamb.",
         "Papurau Evans, Jones, Davies & Co., gwaith J. & G. Pickett, a gyhoeddwyd yn Aberystwyth yn 1814; y papur £2 â dwy ddafad ar y chwith; Banc y Ddafad Ddu ar lafar, nifer y defaid yn dangos gwerth y papur, a’r papur chweugain, mae’n debyg, ag oen du.",
         url="https://www.britishmuseum.org/collection/object/C_CIB-7081"),
    _src("bx-mw-sheep", "Amgueddfa Cymru", "Amgueddfa Cymru", "Notes of the Aberystwith & Tregaron Bank (29.317.1, 51.410.67, 29.469.3 and others)",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Banc y Ddafad Ddu notes signed by William Davies for Evans, Jones, Davies & Co.: £1, 1 October 1810; £1, 1813; £2, 10 January and 2 May 1814; ten shillings, 20 May 1814.",
         "Papurau Banc y Ddafad Ddu wedi’u llofnodi gan William Davies dros Evans, Jones, Davies & Co.: £1, 1 Hydref 1810; £1, 1813; £2, 10 Ionawr a 2 Mai 1814; chweugain, 20 Mai 1814.",
         url=_MW + "4cddf0d5-36a8-33d8-86dc-55d5af9aa6aa"),
    _src("bx-mw-cheque", "Amgueddfa Cymru", "Amgueddfa Cymru", "Llandovery Bank, cheque (49.113)",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "A ‘Llandovery Bank’ cheque for five pounds on Messrs David Jones & Company, numbered 35, dated 25 May 1875, printed in purple by E. Fisher, with a small hole from a desk spike.",
         "Siec ‘Llandovery Bank’ am bum punt ar Messrs David Jones & Company, rhif 35, dyddiedig 25 Mai 1875, wedi’i hargraffu mewn porffor gan E. Fisher, â thwll bach o bigyn desg.",
         url=_MW + "4a7bb0c8-eb65-3d5e-a99e-76eb2fe0762d"),
    _src("bx-mw-picton", "Amgueddfa Cymru", "Amgueddfa Cymru", "Letter of Major John Francis, 1931 (MS 710)",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Mr Picton of Llandeilo (1847–1927) was employed as a young man as a shoe-smith at Llandovery by the brothers Jones, great cattle dealers and founders of the ‘Bank-yr-eidon-du’; an important record of the drovers of south-west Wales (Dyfed) in the later 19th century.",
         "Cyflogwyd Mr Picton o Landeilo (1847–1927) yn ddyn ifanc yn of pedoli yn Llanymddyfri gan y brodyr Jones, delwyr gwartheg mawr a sylfaenwyr ‘Bank-yr-eidon-du’; cofnod pwysig o borthmyn de-orllewin Cymru (Dyfed) yn ail hanner y 19eg ganrif.",
         url=_MW + "2567be0b-e906-3183-b3dc-093225f9c46c"),
    _src("bx-mw-williams", "Amgueddfa Cymru", "Amgueddfa Cymru", "Bank note of the Black Sheep Company of Wales (F07.24.5)",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Richard Williams of Llandudno, answering the debate of 1968 on a Bank of Wales, registered Prif Trysorfa Cymru Limited; its payment orders and promissory notes were stamped by the Inland Revenue; made to change the name, he chose Cwmni y Ddafad Ddu, after the old Welsh bank; notes issued until about 1971.",
         "Ymatebodd Richard Williams o Landudno i ddadl 1968 ar Fanc Cymru drwy gofrestru Prif Trysorfa Cymru Cyfyngedig; stampiwyd ei orchmynion talu a’i addewidion talu gan Gyllid y Wlad; pan orfodwyd ef i newid yr enw dewisodd Cwmni y Ddafad Ddu, ar ôl yr hen fanc Cymreig; papurau hyd tua 1971.",
         url=_MW + "d4d49f6c-d9a2-3abd-8d5a-49a99c8f630a"),
    _src("bx-pcw", "People’s Collection Wales", "Casgliad y Werin Cymru", "Promissory note, Aberystwyth & Tregaron Bank, 1814",
         "People’s Collection Wales; Llanidloes Museum", "Casgliad y Werin Cymru; Amgueddfa Llanidloes",
         "A two-pound note of the Aberystwyth and Tregaron Bank of October 1814, its design with sheep; kept at Llanidloes Museum.",
         "Papur dwy bunt Banc Aberystwyth a Thregaron o Hydref 1814, a defaid yn ei gynllun; yn Amgueddfa Llanidloes.",
         url="https://www.peoplescollection.wales/items/10988"),
    _src("bx-cofgar", "Cofgar", "Cofgar", "An £8 bank note", "Carmarthenshire Museums, Cofgar (2025 copy)", "Amgueddfeydd Sir Gâr, Cofgar (copi 2025)",
         "The Black Ox Bank the most famous of the Welsh town banks, later part of Lloyds; only the Carmarthen Bank issued £8 notes; some 70 banks failed in the crash of 1825; the Carmarthen Bank closed in 1832.",
         "Banc yr Eidion Du oedd enwocaf banciau trefi Cymru, yn rhan o Lloyds wedyn; Banc Caerfyrddin yn unig a gyhoeddai bapurau £8; methodd tua 70 o fanciau yng nghwymp 1825; caeodd Banc Caerfyrddin yn 1832.",
         url="https://web.archive.org/web/20250430135435/https://cofgar.wales/discover/selected-treasure-banknote/"),
    _src("bx-plaque", "Llandovery Town Council plaque", "Plac Cyngor Tref Llanymddyfri", "The Black Ox Bank plaque outside Lloyds Bank, Llandovery",
         "Photograph by Jeff Gogarty, 2022, geograph.org.uk", "Llun gan Jeff Gogarty, 2022, geograph.org.uk",
         "‘Here in 1799 was established the Black Ox Bank by the drover, David Jones of Blaen-nos (1756–1840). In 1909 it became part of Lloyds Bank, which kept an image of a black ox on its cheques for several more years.’",
         "‘Yma yn 1799 sefydlwyd Banc yr Eidion Du gan y porthmon, David Jones, Blaen-nos (1756–1840).’ Yn 1909 daeth yn rhan o Fanc Lloyds, a gadwodd lun eidion du ar ei sieciau am rai blynyddoedd wedyn.",
         url="https://www.geograph.org.uk/photo/7147003"),
    _src("bx-hht", "Herefordshire Through Time", "Herefordshire Through Time", "Guest author essay: Droving",
         "Joan Featherstone, Herefordshire Council (2003)", "Joan Featherstone, Cyngor Swydd Henffordd (2003)",
         "Herds of 200 to 400 cattle walked from the hills of Wales towards London; shod with iron cues, two to each cloven hoof, at shoeing stations such as Kington and the Rhydspence Inn near Hay.",
         "Gyrroedd o 200 i 400 o wartheg a gerddwyd o fryniau Cymru tua Llundain; fe’u pedolwyd â chiwiau haearn, dau i bob carn fforchog, mewn mannau pedoli fel Ceintun a thafarn y Rhydspence ger y Gelli.",
         url="https://htt.herefordshire.gov.uk/herefordshires-past/the-post-medieval-period/transport/guest-author-essay-droving"),
    _src("bx-fuw", "FUW, 2018", "UAC, 2018", "Following in the footsteps of the drovers", "Farmers’ Union of Wales", "Undeb Amaethwyr Cymru",
         "The drovers took cattle, sheep and even geese to England; London the chief destination, and Smithfield the largest livestock market in the world; about twenty miles a day; routes from Tregaron and Llanddewi Brefi over the mountain to Abergwesyn.",
         "Aethai’r porthmyn â gwartheg, defaid a hyd yn oed gwyddau i Loegr; Llundain oedd y prif nod, a Smithfield y farchnad anifeiliaid fwyaf yn y byd; tua ugain milltir y dydd; llwybrau o Dregaron a Llanddewi Brefi dros y mynydd i Abergwesyn.",
         url="https://www.fuw.org.uk/news/13120-following-in-the-footsteps-of-the-drovers"),
    # Added 7 December 2026 for "Why Wales has no bank of its own today" (Ifan): the laws, the Wales Bank, Banc Cambria
    # and the Development Bank. Banc Cambria's partner stood down in July 2023 (not 2022).
    _src("bx-act1844", "Bank Charter Act 1844", "Deddf Siarter y Banc 1844", "Bank Charter Act 1844 (7 & 8 Vict. c. 32)",
         "legislation.gov.uk", "legislation.gov.uk",
         "No banker not issuing notes on 6 May 1844 may begin; existing issues held to their amount; a banker who ceases to issue may not resume; issue lapses when a bank is taken over; the Bank of England to gather the note issue.",
         "Ni chaiff unrhyw fancwr nad oedd yn cyhoeddi papurau ar 6 Mai 1844 ddechrau; cyfyngir yr hen gyhoeddiadau i’w swm; ni chaiff bancwr a roddodd y gorau i gyhoeddi ailddechrau; daw’r hawl i ben pan gymerir banc drosodd; Banc Lloegr i gasglu’r cyhoeddi papurau.",
         url="https://www.legislation.gov.uk/ukpga/Vict/7-8/32"),
    _src("bx-wla1967", "Welsh Language Act 1967", "Deddf yr Iaith Gymraeg 1967", "Welsh Language Act 1967, section 4",
         "legislation.gov.uk", "legislation.gov.uk",
         "Section 3 of the Wales and Berwick Act 1746, which provides that references in Acts of Parliament to England include Wales, no longer applies to Acts passed after 1967.",
         "Nid yw adran 3 Deddf Cymru a Berwick 1746, a bennai fod cyfeiriadau at Loegr mewn Deddfau Seneddol yn cynnwys Cymru, yn gymwys i Ddeddfau a basiwyd ar ôl 1967.",
         url="https://www.legislation.gov.uk/ukpga/1967/66/enacted"),
    _src("bx-midland1986", "Midland Bank, 1986", "Midland Bank, 1986", "The North & South Wales Bank 1836–1908: the 150th anniversary of Midland Bank’s forerunners in Wales",
         "Midland Bank exhibition booklet, 1986", "Llyfryn arddangosfa Midland Bank, 1986",
         "The ‘Wales Bank’ formed at Liverpool early in 1836 to serve the mining, manufacturing and agricultural districts of Wales; many Welsh-speaking managers and clerks; the Prince of Wales feathers on its branches; the American crisis of 1907 led to amalgamation with Midland in November 1908, with 84 branches, 24 sub-branches and deposits of £11 million.",
         "Ffurfiwyd y ‘Wales Bank’ yn Lerpwl yn gynnar yn 1836 i wasanaethu ardaloedd mwyngloddio, gweithgynhyrchu ac amaeth Cymru; llawer o reolwyr a chlercod Cymraeg; plu Tywysog Cymru ar ei ganghennau; arweiniodd argyfwng America 1907 at uno â’r Midland ym mis Tachwedd 1908, gydag 84 o ganghennau, 24 o is-ganghennau ac £11 miliwn wedi’u hadneuo.",
         url="https://www.gla.ac.uk/media/media_414010_en.pdf"),
    _src("bx-esylum", "Western Mail, 2008", "Western Mail, 2008", "Would Wales welcome a Welsh banknote?",
         "icWales (Western Mail), 8 April 2008, in The E-Sylum 11:15", "icWales (Western Mail), 8 Ebrill 2008, yn The E-Sylum 11:15",
         "The last Welsh banknotes were withdrawn in 1908 when the North & South Wales Bank was taken over by Midland Bank (now HSBC); the 1844 Act stopped new issues in England and Wales; Scotland still has notes from three banks.",
         "Tynnwyd y papurau arian Cymreig olaf yn ôl yn 1908 pan gymerwyd y North & South Wales Bank drosodd gan Fanc y Midland (HSBC heddiw); rhwystrodd Deddf 1844 gyhoeddiadau newydd yng Nghymru a Lloegr; mae gan yr Alban bapurau gan dri banc o hyd.",
         url="https://www.coinbooks.org/v11/esylum_v11n15a25.html"),
    _src("bx-union1707", "Union with Scotland Act 1706", "Deddf Uno â’r Alban 1706", "Union with Scotland Act 1706, Article XIX",
         "legislation.gov.uk", "legislation.gov.uk",
         "The Court of Session and the other courts of Scotland remain, and the laws of Scotland continue, after the Union of 1707.",
         "Erys Llys y Sesiwn a llysoedd eraill yr Alban, a pharha cyfreithiau’r Alban, wedi Uno 1707.",
         url="https://www.legislation.gov.uk/aep/Ann/6/11"),
    _src("bx-act1845", "Bank Notes (Scotland) Act 1845", "Deddf Papurau Banc (yr Alban) 1845", "Bank Notes (Scotland) Act 1845 (8 & 9 Vict. c. 38)",
         "legislation.gov.uk", "legislation.gov.uk",
         "Bankers lawfully issuing notes in Scotland in 1844 may continue, each to a certified amount, and may issue beyond it if the excess is held in coin at the head office.",
         "Caiff bancwyr a oedd yn cyhoeddi papurau’n gyfreithlon yn yr Alban yn 1844 ddal ati, pob un i swm ardystiedig, a chânt gyhoeddi mwy os cedwir y gormodedd mewn darnau arian yn y brif swyddfa.",
         url="https://www.legislation.gov.uk/ukpga/Vict/8-9/38"),
    _src("bx-banking2009", "Banking Act 2009, Part 6", "Deddf Bancio 2009, Rhan 6", "Banking Act 2009, Part 6 (banknotes: Scotland and Northern Ireland)",
         "legislation.gov.uk", "legislation.gov.uk",
         "Only authorised banks, those issuing in Scotland or Northern Ireland before the Act and banks named by regulation to take over their business, may issue banknotes, and each only in its own part of the United Kingdom.",
         "Dim ond banciau awdurdodedig, y rhai a gyhoeddai yn yr Alban neu Ogledd Iwerddon cyn y Ddeddf a banciau a enwir mewn rheoliadau i gymryd eu busnes drosodd, a gaiff gyhoeddi papurau banc, a phob un yn ei ran ei hun o’r Deyrnas Unedig yn unig.",
         url="https://www.legislation.gov.uk/ukpga/2009/1/part/6"),
    _src("bx-cambria2021", "Welsh Government, 2021", "Llywodraeth Cymru, 2021", "Economy Minister sets out plans for Banc Cambria, Wales’ new community bank",
         "Welsh Government, 14 December 2021", "Llywodraeth Cymru, 14 Rhagfyr 2021",
         "Banc Cambria to be delivered with Monmouthshire Building Society and Cambria Cydfuddiannol; everyday retail banking, bilingual, by telephone, online and face to face; around 30 outlets over the next decade in communities that have lost banking.",
         "Banc Cambria i’w ddarparu gyda Chymdeithas Adeiladu Sir Fynwy a Cambria Cydfuddiannol; bancio manwerthu bob dydd, dwyieithog, ar y ffôn, ar-lein ac wyneb yn wyneb; tua 30 o safleoedd dros y degawd nesaf mewn cymunedau a gollodd eu banciau.",
         url="https://gov.wales/economy-minister-sets-out-plans-banc-cambria-wales-new-community-bank"),
    _src("bx-cambria2023", "Welsh Government, 2023", "Llywodraeth Cymru, 2023", "Written Statement: Community Bank update",
         "Vaughan Gething MS, Minister for Economy, 12 July 2023", "Vaughan Gething AS, Gweinidog yr Economi, 12 Gorffennaf 2023",
         "Monmouthshire Building Society stood down its community bank project, citing changed market conditions and their effect on the mortgage market; the Welsh Government remains open to working with the sector.",
         "Camodd Cymdeithas Adeiladu Sir Fynwy yn ôl o’i phrosiect banc cymunedol, gan nodi amodau newidiol y farchnad a’u heffaith ar y farchnad forgeisi; erys Llywodraeth Cymru yn agored i weithio gyda’r sector.",
         url="https://www.gov.wales/written-statement-community-bank-update-0"),
    _src("bx-dbw2017", "Welsh Government, 2017", "Llywodraeth Cymru, 2017", "Development Bank of Wales opens to help more Welsh businesses succeed",
         "Welsh Government, 18 October 2017", "Llywodraeth Cymru, 18 Hydref 2017",
         "The Development Bank of Wales, created by the Welsh Government, opened on 18 October 2017 with about £440 million to invest in Welsh businesses.",
         "Agorodd Banc Datblygu Cymru, a grëwyd gan Lywodraeth Cymru, ar 18 Hydref 2017 gyda thua £440 miliwn i’w fuddsoddi mewn busnesau Cymreig.",
         url="https://www.gov.wales/development-bank-wales-opens-help-more-welsh-businesses-succeed"),
])
