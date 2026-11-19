# The drovers, y porthmyn: three long reads made from Ifan's seven drafts (19 November 2026, "use these to build a page
# on the drovers, check it for mistakes, make sure the page is in same format as all other pages"):
#   story-long-drove.html        The long drove           /cy/erthyglau/y-daith-hir
#   story-end-of-the-drove.html  The end of the drove     /cy/erthyglau/diwedd-y-daith
#   story-drovers-roads.html     Walking the drovers' roads /cy/erthyglau/ffyrdd-y-porthmyn
# The words are in src/drovers_en.py and src/drovers_cy.py. The Black Ox Bank and David Jones have their own pages
# (src/blackox.py), so the drafts' bank chapter was folded into those.
#
# Every fact was checked on 19 November 2026 through the PC (no Wikipedia). What changed from the drafts:
#  - John Owen, drover, 1765 (the "case and opinion of John Madocks"): not found in any archive catalogue; left out.
#  - "14,000 cattle from Anglesey and Llyn by 1810": contradicted. Walter Davies (1810) gives Anglesey "not above 8000"
#    (Lewis Morris's 15,000 of 1747 an exaggeration); Pennant gives Llyn above 3,000. Those are used.
#  - Licensing applied to every drover, not only head drovers: 5 Eliz. c.12 (1563), set out in Dalton's Country Justice.
#  - The Welsh Black Cattle Society was founded at the Boar's Head "in Carmarthenshire" (the town is not named).
#  - Jones, Loyd & Co. as the Black Ox's London agents 1810-1858: not confirmed (the dates look borrowed from Lewis
#    Loyd's death, and the name is Loyd, not Lloyd); left out. "First bank in Wales" and "John Jones" (Herefordshire
#    Through Time) are wrong and not used.
#  - The Carmarthen and Cardigan Railway "1860": only its first section, and no non-Wikipedia source; left out.
#  - Geese in tar, pigs in socks and stockings to Farnham are only in Joan Featherstone's essay (Herefordshire Through
#    Time); told with "it is said" where it fits.
#  - The Crown at Llandegla is closed (Curious Travellers, 2024).

from drovers_en import LONG as _LEN, END as _EEN, ROADS as _REN
from drovers_cy import LONG as _LCY, END as _ECY, ROADS as _RCY
from refs import B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "droveroad": _f("The old drove road to Tregaron, near Nantyrhwch in Powys - geograph.org.uk - 2345199.jpg", "Roger Kidd", _SA2,
                    "The old drove road to Tregaron, near Nantyrhwch in Powys",
                    "Hen ffordd y porthmyn i Dregaron, ger Nantyrhwch ym Mhowys", 1024, 768),
    "black": _f("Welsh Black Cattle Aberdare Blog.jpg", "Darren Wyn Rees at Penderyn Online", _SA4,
                "A Welsh Black cow on a hill field near Penderyn: the black cattle that the drovers walked to England",
                "Buwch Ddu Gymreig ar gae ar y bryn ger Penderyn: y gwartheg duon a gerddai’r porthmyn i Loegr", 2304, 1728),
    "group": _f("Gwartheg Duon Cymreig - Welsh Black Cattle - geograph.org.uk - 414462.jpg", "Alan Fryer", _SA2,
                "Gwartheg Duon Cymreig: Welsh Black cows and their calves",
                "Gwartheg Duon Cymreig: buchod a’u lloi", 640, 428),
    "smithfield": _f("A Bird's Eye View of Smithfield Market Met DP884760.jpg", "After Thomas Rowlandson and Augustus Pugin, Metropolitan Museum of Art", _CC0,
                     "Smithfield Market in London, its pens full of cattle and sheep, from the Microcosm of London, 1811",
                     "Marchnad Smithfield yn Llundain, a’i chorlannau’n llawn gwartheg a defaid, o’r Microcosm of London, 1811", 3778, 2858),
    "barnet": _f("Barnet Fair c. 1849.jpg", "Unknown artist", _PD,
                 "Barnet Fair, outside London, about 1849, where the Welsh cattle were sold",
                 "Ffair Barnet, y tu allan i Lundain, tua 1849, lle gwerthid gwartheg Cymru", 1246, 782),
    "sign": _f("Drover's Arms pub sign, Brecon - geograph.org.uk - 3005231.jpg", "Jaggery", _SA2,
               "The sign of the Drovers Arms at Brecon: a drover with his stick between two cattle",
               "Arwydd y Drovers Arms yn Aberhonddu: porthmon â’i ffon rhwng dwy fuwch", 493, 640),
    "market": _f("Metropolitan Cattle Market.jpg", "Unknown engraver, Die Gartenlaube, 1855", _PD,
                 "The new Metropolitan Cattle Market at Copenhagen Fields, Islington, with its clock tower, in a German engraving of 1855",
                 "Marchnad Wartheg newydd y Metropolis ym meysydd Copenhagen, Islington, a’i thŵr cloc, mewn engrafiad Almaenig o 1855", 2425, 1441),
    "pass": _f("Abergwesyn Mountain Pass.jpg", "Our retreat", _SA4,
               "The Abergwesyn pass, looking down the valley of the Irfon on the old drovers’ road from Tregaron",
               "Bwlch Abergwesyn, yn edrych i lawr dyffryn Irfon ar hen ffordd y porthmyn o Dregaron", 5104, 3533),
    "staircase": _f("The Devil's Staircase north-west of Abergwesyn, Powys - geograph.org.uk - 6212267.jpg", "Roger D Kidd", _SA2,
                    "The hairpin bends of the Devil’s Staircase, north-west of Abergwesyn",
                    "Troadau pin gwallt y Devil’s Staircase, i’r gogledd-orllewin o Abergwesyn", 1440, 960),
    "soar": _f("Drovers' Road to Soar-y-Mynydd, Ceredigion - geograph.org.uk - 1418970.jpg", "Roger Kidd", _SA2,
               "A drovers’ road heading into the hills near Soar-y-Mynydd, Ceredigion",
               "Ffordd porthmyn yn arwain i’r bryniau ger Soar-y-Mynydd, Ceredigion", 640, 427),
    "drygarn": _f("Drygarn Fawr.jpg", "Nigel Brown", _SA2,
                  "Drygarn Fawr and its summit cairn, the highest point of Abergwesyn Common: a drove road eight to ten metres wide runs over it",
                  "Drygarn Fawr a’r garnedd ar ei chopa, man uchaf Comin Abergwesyn: mae ffordd porthmyn wyth i ddeg metr o led yn croesi drosti", 1000, 672),
    "rhydspence": _f("Rhydspence Inn, Glasbury (1294471).jpg", "Percy Benzie Abery, National Library of Wales", _CC0,
                     "The Rhydspence Inn on the border near Hay, photographed by P. B. Abery in the 1920s",
                     "Tafarn y Rhydspence ar y ffin ger y Gelli, llun gan P. B. Abery yn y 1920au", 1000, 711),
    "crown": _f("The Crown Hotel, Llandegla - geograph.org.uk - 1982788.jpg", "Roger Davies", _SA2,
                "The Crown at Llandegla, outside which the great cattle fairs were held",
                "Y Crown yn Llandegla, y cynhelid y ffeiriau gwartheg mawr y tu allan iddo", 3008, 2000),
    "clock": _f("The Caledonian Park Clock Tower - geograph.org.uk - 7015915.jpg", "Marathon", _SA2,
                "The clock tower of the Metropolitan Cattle Market, 1855, in Caledonian Park, Islington",
                "Tŵr cloc Marchnad Wartheg y Metropolis, 1855, ym Mharc Caledonian, Islington", 3200, 2400),
}
# The picture at the top of each page (PAGE and EXTRA in src/pictures.py).
TOPS = {"long-drove": "droveroad", "end-of-the-drove": "group", "drovers-roads": "soar"}

_LINKS = [("story-black-ox-bank.html", "The Black Ox Bank: the drovers’ bank of Llandovery", "Banc yr Eidion Du: banc y porthmyn yn Llanymddyfri"),
          ("person-david-jones-llandovery.html", "David Jones of Llandovery, drover and banker", "David Jones o Lanymddyfri, porthmon a bancwr"),
          ("person-thomas-pennant.html", "Thomas Pennant", "Thomas Pennant"),
          ("story-rebecca-riots.html", "Rebecca’s Roads: Land, Tolls and Rural Revolt", "Ffyrdd Beca: Tir, Tollau a Gwrthryfel Cefn Gwlad"),
          ("story-welsh-longhouse.html", "The Welsh longhouse", "Y tŷ hir Cymreig"),
          ("topic-countryside.html", "Countryside and farming", "Cefn gwlad a ffermio"),
          ("a-z.html#az-drovers", "The drovers, in the A to Z", "Y porthmyn, yn yr A i Y")]
_TOWNS = [("town-tregaron.html", "Tregaron", "Tregaron"), ("town-llandovery.html", "Llandovery", "Llanymddyfri"),
          ("town-llandeilo.html", "Llandeilo", "Llandeilo"), ("town-llanwrtyd-wells.html", "Llanwrtyd Wells", "Llanwrtyd"),
          ("town-builth-wells.html", "Builth Wells", "Llanfair-ym-Muallt"), ("town-hay-on-wye.html", "Hay-on-Wye", "Y Gelli Gandryll"),
          ("town-menai-bridge.html", "Menai Bridge", "Porthaethwy"), ("town-dolgellau.html", "Dolgellau", "Dolgellau"),
          ("town-abergavenny.html", "Abergavenny", "Y Fenni")]
_T = {"long-drove": ("The long drove: the drovers of Wales and the road to London", "Y daith hir: porthmyn Cymru a’r ffordd i Lundain"),
      "end-of-the-drove": ("The end of the drove: tollgates, railways, the cattle plague and the Welsh Black", "Diwedd y daith: y tollbyrth, y rheilffyrdd, pla’r gwartheg a’r Gwartheg Duon Cymreig"),
      "drovers-roads": ("Walking the drovers’ roads: from Tregaron to Abergwesyn, Llandegla and the border", "Cerdded ffyrdd y porthmyn: o Dregaron i Abergwesyn, Llandegla a’r ffin")}


def _story(id, mins, en, cy, sumEn, sumCy, towns):
    others = [(f"story-{k}.html", _T[k][0], _T[k][1]) for k in _T if k != id]
    return dict(id=id, era="industrial", art="horse", mins=mins, figs=FIGS,
                people=["david-jones-llandovery", "thomas-pennant", "lewis-morris"] if id == "long-drove" else ["david-jones-llandovery"],
                places=[], events=[],
                links=others + _LINKS + [t for t in _TOWNS if t[0] in towns],
                en=_T[id][0], cy=_T[id][1], sumEn=sumEn, sumCy=sumCy, pEn=en, pCy=cy)


STORIES = [
    _story("long-drove", 6, _LEN, _LCY,
           "For three hundred years the black cattle of Wales walked to London. Who the drovers were and the licence the law demanded, the cattle shod with cues, the corgis, the halfpenny fields and the three pines, the fairs from Llandegla to Barnet and Smithfield, and the banks that grew from the drovers’ money.",
           "Am dri chan mlynedd cerddodd gwartheg duon Cymru i Lundain. Pwy oedd y porthmyn a’r drwydded a fynnai’r gyfraith, y gwartheg wedi’u pedoli, y corgwn, y caeau dimai a’r tair pinwydden, y ffeiriau o Landegla i Barnet a Smithfield, a’r banciau a dyfodd o arian y porthmyn.",
           ["town-tregaron.html", "town-llandovery.html", "town-llandeilo.html", "town-menai-bridge.html", "town-hay-on-wye.html"]),
    _story("end-of-the-drove", 5, _EEN, _ECY,
           "How the long drove ended: the tollgates and Rebecca, the South Wales and Cambrian railways, Smithfield’s move to Copenhagen Fields, the cattle plague that closed South Wales in 1866, and the Welsh Black Cattle Society of 1904, whose cattle went back to Smithfield as champions.",
           "Sut y daeth y daith hir i ben: y tollbyrth a Beca, rheilffyrdd De Cymru a’r Cambrian, symud Smithfield i feysydd Copenhagen, pla’r gwartheg a gaeodd Dde Cymru yn 1866, a Chymdeithas Gwartheg Duon Cymreig 1904, yr aeth ei gwartheg yn ôl i Smithfield yn bencampwyr.",
           ["town-llandovery.html", "town-menai-bridge.html", "town-builth-wells.html", "town-dolgellau.html", "town-abergavenny.html"]),
    _story("drovers-roads", 5, _REN, _RCY,
           "A guide to the old drovers’ roads you can still follow: Tregaron over the mountain to Abergwesyn and the Devil’s Staircase, Bowen’s road of 1729, the wide droveway over Drygarn Fawr, Llandovery, the fairs of Llandegla, the Rhydspence on the border, and what to look for on the way.",
           "Canllaw i’r hen ffyrdd porthmyn y gallwch eu dilyn o hyd: Tregaron dros y mynydd i Abergwesyn a’r Devil’s Staircase, ffordd Bowen o 1729, y ffordd lydan dros Drygarn Fawr, Llanymddyfri, ffeiriau Llandegla, y Rhydspence ar y ffin, a beth i chwilio amdano ar y ffordd.",
           ["town-tregaron.html", "town-llanwrtyd-wells.html", "town-llandovery.html", "town-hay-on-wye.html", "town-builth-wells.html"]),
]

# ---------------------------------------------------------------- reading lists
_COMMON = [
   (_B, "Richard Colyer", "The Welsh Cattle Drovers", "new edition, 2002",
    "The history of the drovers, their roads and their trade with England.",
    "Hanes y porthmyn, eu ffyrdd a’u masnach â Lloegr."),
   (_W, "Joan Featherstone", "Droving", "Herefordshire Through Time, 2003",
    "The drovers’ road through Herefordshire: cues, smithies, halfpenny fields and inns.",
    "Ffordd y porthmyn drwy swydd Henffordd: pedolau, gefeiliau, caeau dimai a thafarnau.",
    "https://htt.herefordshire.gov.uk/herefordshires-past/the-post-medieval-period/transport/guest-author-essay-droving"),
]
REFS = {
 "long-drove": dict(items=_COMMON + [
   (_B, "Walter Davies", "General View of the Agriculture and Domestic Economy of North Wales", "1810",
    "The farming survey of north Wales, with the cattle and sheep sent from Anglesey to England.",
    "Arolwg amaethyddol gogledd Cymru, gyda’r gwartheg a’r defaid a anfonid o Fôn i Loegr.",
    "https://archive.org/details/bub_gb_z2Y9ffvCZKgC"),
   (_B, "Thomas Pennant", "A Tour in Wales", "1778–1783",
    "Pennant’s journeys, with the cattle fairs of Llandegla and the cattle of Llŷn.",
    "Teithiau Pennant, gyda ffeiriau gwartheg Llandegla a gwartheg Llŷn.",
    "https://archive.org/details/bim_eighteenth-century_a-tour-in-wales-mdcclxx_pennant-thomas_1778_1"),
   (_B, "Michael Dalton", "The Country Justice", "1690 edition",
    "The justices’ handbook, setting out the licence every drover needed under the Act of 1563.",
    "Llawlyfr yr ynadon, yn gosod allan y drwydded yr oedd ei hangen ar bob porthmon dan Ddeddf 1563.",
    "https://msa.maryland.gov/megafile/msa/speccol/sc2900/sc2908/000001/000153/html/am153--88.html"),
 ]),
 "end-of-the-drove": dict(items=_COMMON + [
   (_W, "Welsh Black Cattle Society", "Breed history", "",
    "The ancient breed, the founding of the Society in 1904 and its sales and prizes.",
    "Y brîd hynafol, sefydlu’r Gymdeithas yn 1904 a’i harwerthiannau a’i gwobrau.",
    "https://www.welshblackcattlesociety.com/breed-history.html"),
   (_B, "Lowri Ann Rees", "Paternalism and rural protest: the Rebecca riots and the landed interest of south-west Wales", "Agricultural History Review 59 (2011)",
    "The Rebecca riots and Lord Cawdor’s Act of 1844.",
    "Helynt Beca a Deddf yr Arglwydd Cawdor, 1844."),
   (_W, "Walter Thornbury and Edward Walford", "Old and New London, vol. 2: The Metropolitan Meat-Market", "1878, British History Online",
    "How Smithfield’s live market moved to Copenhagen Fields in 1855.",
    "Sut y symudodd marchnad anifeiliaid byw Smithfield i feysydd Copenhagen yn 1855.",
    "https://www.british-history.ac.uk/old-new-london/vol2/pp491-496"),
 ]),
 "drovers-roads": dict(items=_COMMON + [
   (_B, "Richard Moore-Colyer", "Roads and Trackways of Wales", "2001",
    "The old roads of Wales, the drovers’ routes among them, traced on the ground.",
    "Hen ffyrdd Cymru, gan gynnwys llwybrau’r porthmyn, wedi’u holrhain ar y tir."),
   (_W, "Coflein", "Llethr Garw – Drygarn Fawr, drove road (NPRN 268441)", "",
    "The wide droveway over Abergwesyn Common.",
    "Y ffordd porthmyn lydan dros Gomin Abergwesyn.",
    "https://coflein.gov.uk/en/site/268441"),
   (_W, "Archwilio", "Tregaron to Newchurch, drovers’ road (CPAT 140752)", "",
    "The drovers’ route from Tregaron to Radnorshire, as Moore-Colyer traced it.",
    "Llwybr y porthmyn o Dregaron i sir Faesyfed, fel yr olrheiniodd Moore-Colyer ef.",
    "https://www.archwilio.org.uk/arch/query/page.php?watprn=CPAT140752&dbname=cpat&tbname=core"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_ARCH = "https://www.archwilio.org.uk/arch/query/page.php?dbname=cpat&tbname=core&watprn="
_GAZ = "https://www.thegazette.co.uk/London/issue/"
CITES = dict([
    _src("dr-statutes", "Statutes of the Realm", "Statutes of the Realm", "5 Eliz. c.12 (1563) and 5 & 6 Edw. VI c.14 (1552)",
         "Statutes of the Realm, vol. 4", "Statutes of the Realm, cyf. 4",
         "Drovers to be licensed (5 Eliz. c.12 §1), and to give security (§2); the Act of 1552 had already required a written licence from three justices.",
         "Rhaid i borthmyn gael trwydded (5 Eliz. c.12 §1), a rhoi gwarant (§2); roedd Deddf 1552 eisoes yn mynnu trwydded ysgrifenedig gan dri ynad.",
         url="https://archive.org/details/pp63095207"),
    _src("dr-dalton", "Dalton, The Country Justice", "Dalton, The Country Justice", "The Country Justice (1690 edition)",
         "Michael Dalton, reprinted in Archives of Maryland vol. 153, p. 88", "Michael Dalton, adargraffwyd yn Archives of Maryland cyf. 153, t. 88",
         "Under 5 Eliz. 12 no drover licensed but at the Quarter Sessions of his county, after three years’ residence, being married, a householder ‘and not Servants or Retainers’, ‘of the age of Thirty years at least’; the licence for one year only.",
         "Dan 5 Eliz. 12 ni thrwyddedid porthmon ond yn Sesiwn Chwarter ei sir, wedi tair blynedd o breswyl, yn briod, yn ddeiliad tŷ ac nid yn was, ac yn ddeg ar hugain oed o leiaf; y drwydded am flwyddyn yn unig.",
         url="https://msa.maryland.gov/megafile/msa/speccol/sc2900/sc2908/000001/000153/html/am153--88.html"),
    _src("dr-hht", "Herefordshire Through Time", "Herefordshire Through Time", "Guest author essay: Droving",
         "Joan Featherstone, Herefordshire Through Time (Herefordshire Council), 2003", "Joan Featherstone, Herefordshire Through Time (Cyngor Swydd Henffordd), 2003",
         "Upwards of 30,000 Welsh cattle a year through Hereford by the mid-18th century; droves of 200–400 in spring and autumn; cues, two to a hoof, nails smeared in butter; shoeing at Kington and the Rhydspence; three or five pines; halfpenny fields; 15–20 miles a day; Black Ox and Drovers Arms inns; tolls avoided; geese through tar and sand, pigs in woollen socks; stockings sold at Farnham; Bromyard Down; the Welsh Way; Barnet and Smithfield; the railways ended the long drove in the mid 1800s.",
         "Dros 30,000 o wartheg Cymru y flwyddyn drwy Henffordd erbyn canol y 18fed ganrif; gyrroedd o 200–400 yn y gwanwyn a’r hydref; pedolau, dwy i bob carn, hoelion wedi’u iro â menyn; pedoli yn Kington a’r Rhydspence; tair neu bum pinwydden; caeau dimai; 15–20 milltir y dydd; tafarnau’r Black Ox a’r Drovers Arms; osgoi tollau; gwyddau drwy dar a thywod, moch mewn sanau gwlân; hosanau’n cael eu gwerthu yn Farnham; Bromyard Down; y Welsh Way; Barnet a Smithfield; y rheilffyrdd yn dod â’r daith hir i ben yng nghanol y 1800au.",
         url="https://htt.herefordshire.gov.uk/herefordshires-past/the-post-medieval-period/transport/guest-author-essay-droving"),
    _src("dr-davies", "Walter Davies, 1810", "Walter Davies, 1810", "General View of the Agriculture and Domestic Economy of North Wales",
         "Walter Davies (Gwallter Mechain), 1810, pp. 310–311, 323, 347–348", "Walter Davies (Gwallter Mechain), 1810, tt. 310–311, 323, 347–348",
         "Anglesey’s yearly export of cattle ‘not above 8000 head’ (Lewis Morris’s 15,000 of 1747 an exaggeration); the herds made to swim the Menai; 5,700 sheep bought in Anglesey by four English drovers in 1796.",
         "Allforion gwartheg Môn bob blwyddyn ‘not above 8000 head’ (15,000 Lewis Morris yn 1747 yn ormodiaeth); y gyrroedd yn gorfod nofio’r Fenai; 5,700 o ddefaid wedi’u prynu ym Môn gan bedwar porthmon o Loegr yn 1796.",
         url="https://archive.org/details/bub_gb_z2Y9ffvCZKgC"),
    _src("dr-pennant", "Pennant, Tour in Wales", "Pennant, Tour in Wales", "A Tour in Wales (1778)",
         "Thomas Pennant, vol. 1 p. 377; vol. 2 p. 200", "Thomas Pennant, cyf. 1 t. 377; cyf. 2 t. 200",
         "Llandegla ‘noted for its vast fairs for black cattle’; of Llŷn, ‘above three thousand are annually sold out of these parts’.",
         "Llandegla ‘noted for its vast fairs for black cattle’; am Lŷn, gwerthir dros dair mil o wartheg allan o’r parthau hyn bob blwyddyn.",
         url="https://archive.org/details/bim_eighteenth-century_a-tour-in-wales-mdcclxx_pennant-thomas_1778_1"),
    _src("dr-thornbury", "Old and New London", "Old and New London", "The Metropolitan Meat-Market",
         "Walter Thornbury and Edward Walford, Old and New London vol. 2 (1878), British History Online", "Walter Thornbury ac Edward Walford, Old and New London cyf. 2 (1878), British History Online",
         "An Act of 1852 removed the live market from Smithfield; the new market at Copenhagen Fields opened by the Prince Consort in 1855; Smithfield then waste ground.",
         "Symudodd Deddf 1852 y farchnad anifeiliaid byw o Smithfield; agorwyd y farchnad newydd ym meysydd Copenhagen gan y Tywysog Gydweddog yn 1855; Smithfield wedyn yn dir gwag.",
         url="https://www.british-history.ac.uk/old-new-london/vol2/pp491-496"),
    _src("dr-he-clock", "Historic England: Clock Tower", "Historic England: y Tŵr Cloc", "The Clock Tower, Caledonian Park (list entry 1298021)",
         "Historic England, National Heritage List, Grade II*", "Historic England, y Rhestr Dreftadaeth Genedlaethol, Gradd II*",
         "Built as the clock tower of the Caledonian Market, 1855, by James Bunstone Bunning; clock by John Morris of Clerkenwell, 1856.",
         "Codwyd yn dŵr cloc Marchnad Caledonian, 1855, gan James Bunstone Bunning; cloc gan John Morris o Clerkenwell, 1856.",
         url="https://historicengland.org.uk/listing/the-list/list-entry/1298021"),
    _src("dr-kc", "The Kennel Club", "The Kennel Club", "Welsh Corgi (Cardigan) and Welsh Corgi (Pembroke)",
         "The Kennel Club, breeds A to Z", "The Kennel Club, bridiau A i Y",
         "‘Traditional droving dog of Wales’; used as heelers, driving cattle by day and guarding them at night; recognised as two breeds in 1934.",
         "‘Traditional droving dog of Wales’; cŵn sodlau, yn gyrru gwartheg yn y dydd a’u gwarchod yn y nos; cydnabuwyd yn ddau frîd yn 1934.",
         url="https://www.thekennelclub.org.uk/search/breeds-a-to-z/breeds/pastoral/welsh-corgi-cardigan"),
    _src("dr-curious", "Curious Travellers", "Curious Travellers", "Pennant and Llandegla",
         "Julie Brominicks, Curious Travellers (Universities of Wales and Glasgow)", "Julie Brominicks, Curious Travellers (Prifysgolion Cymru a Glasgow)",
         "Five drovers’ roads met at Llandegla; the fairs held at a market outside the Crown on the A525, now closed; three smithies and sixteen pubs; cattle, sheep, pigs and geese; photographs of the cattle days in the village shop; St Tegla’s well by the Alyn, reached along Offa’s Dyke Path.",
         "Cyfarfyddai pum ffordd porthmyn yn Llandegla; cynhelid y ffeiriau mewn marchnad y tu allan i’r Crown ar yr A525, sydd ar gau bellach; tair gefail ac un dafarn ar bymtheg; gwartheg, defaid, moch a gwyddau; lluniau o ddyddiau’r gwartheg yn siop y pentref; ffynnon Tegla wrth afon Alun, ar Lwybr Clawdd Offa.",
         url="https://curioustravellers.ac.uk/pennant-and-llandegla/"),
    _src("dr-bbc", "BBC News, 2019", "BBC News, 2019", "Barclays closure spells end of Llandovery’s banking history",
         "BBC News Wales, June 2019", "BBC News Cymru, Mehefin 2019",
         "Highwaymen meant drovers carried as little cash as possible; Handel Jones on inns in Wiltshire and Oxfordshire with Welsh signs offering board and lodging, and banks along the routes with reciprocal arrangements; David Jones a drover at 15; his wife Anne, daughter of Rhys Jones of Cilrhedin, brought £10,000; worth £140,000 at his death in 1839; a drover in 1825–26 refused Bank of England notes for Black Ox notes; he was said to have showered a crowd with sovereigns; the sale to Lloyds in 1909 ‘from a position of strength’ (Karen Sampson, Lloyds Banking Group archives).",
         "Oherwydd lladron pen ffordd cariai’r porthmyn cyn lleied o arian ag y gallent; Handel Jones ar dafarnau yn Wiltshire a Swydd Rydychen ag arwyddion Cymraeg yn cynnig bwyd a llety, a banciau ar hyd y llwybrau â chytundebau â’i gilydd; David Jones yn borthmon yn 15 oed; daeth ei wraig Anne, merch Rhys Jones o Cilrhedin, â £10,000; gwerth £140,000 pan fu farw yn 1839; porthmon yn 1825–26 yn gwrthod papurau Banc Lloegr am bapurau’r Eidion Du; dywedid iddo daflu sofrenni at dyrfa; y gwerthiant i Lloyds yn 1909 ‘from a position of strength’ (Karen Sampson, archifau Grŵp Bancio Lloyds).",
         url="https://www.bbc.co.uk/news/uk-wales-48544298"),
    _src("dr-wbcs", "Welsh Black Cattle Society", "Cymdeithas Gwartheg Duon Cymreig", "Breed history",
         "Welsh Black Cattle Society", "Cymdeithas Gwartheg Duon Cymreig",
         "Black cattle bred in Wales for over 1,000 years, the ancient Britons’ most prized possessions; ‘the black gold from the Welsh hills’; north beef and south Castlemartin strains; founded 24 August 1904 at the Boars Head Hotel in Carmarthenshire by 25 breeders; R. M. Greaves and James Thomas; herd book 1905, 211 bulls and 698 females; first sale Menai Bridge 26 March 1915; Dolgellau 1957; sales at Dolgellau, Llandovery and Abergavenny; office on the Royal Welsh Showground; the prizes of 2000; clubs in Germany, Canada and New Zealand.",
         "Magwyd gwartheg duon yng Nghymru ers dros 1,000 o flynyddoedd, eiddo gwerthfawrocaf yr hen Frythoniaid; ‘aur du bryniau Cymru’; math cig y gogledd a math Castellmartin y de; sefydlwyd 24 Awst 1904 yng Ngwesty’r Boars Head yn sir Gaerfyrddin gan 25 o fridwyr; R. M. Greaves a James Thomas; llyfr buches 1905, 211 o deirw a 698 o fenywod; yr arwerthiant cyntaf ym Mhorthaethwy 26 Mawrth 1915; Dolgellau 1957; arwerthiannau yn Nolgellau, Llanymddyfri a’r Fenni; swyddfa ar Faes y Sioe Frenhinol; gwobrau 2000; clybiau yn yr Almaen, Canada a Seland Newydd.",
         url="https://www.welshblackcattlesociety.com/breed-history.html"),
    _src("dr-pcw-rebecca", "People’s Collection Wales", "Casgliad y Werin Cymru", "Rebecca Riots",
         "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Attacks on tollgates from 1839 to 1844, ended largely because an amendment to the turnpike trust laws in Wales lessened the burden of the tollgates.",
         "Ymosodiadau ar dollbyrth o 1839 hyd 1844, a ddaeth i ben yn bennaf am fod newid yng nghyfreithiau’r ymddiriedolaethau tyrpeg yng Nghymru wedi ysgafnhau baich y tollbyrth.",
         url="https://www.peoplescollection.wales/content/rebecca-riots"),
    _src("dr-rees", "Rees, 2011", "Rees, 2011", "Paternalism and rural protest: the Rebecca riots and the landed interest of south-west Wales",
         "Lowri Ann Rees, Agricultural History Review 59 (2011)", "Lowri Ann Rees, Agricultural History Review 59 (2011)",
         "‘Lord Cawdor’s Act’ of 1844 amended the laws of the trusts; the roads put under county roads boards and the tolls equalised.",
         "Diwygiodd ‘Deddf yr Arglwydd Cawdor’ yn 1844 gyfreithiau’r ymddiriedolaethau; rhoddwyd y ffyrdd dan fyrddau ffyrdd y siroedd a gwnaed y tollau’n gyfartal."),
    _src("dr-hansard-act", "Hansard: South Wales Turnpike Trusts Act 1844", "Hansard: South Wales Turnpike Trusts Act 1844", "South Wales Turnpike Trusts Act 1844",
         "Historic Hansard, Acts", "Historic Hansard, Deddfau",
         "The Act of 1844 that amended the turnpike laws of south Wales.",
         "Deddf 1844 a ddiwygiodd gyfreithiau tyrpeg de Cymru.",
         url="https://api.parliament.uk/historic-hansard/acts/south-wales-turnpike-trusts-act-1844"),
    _src("dr-grace-swr", "Grace’s Guide: South Wales Railway", "Grace’s Guide: Rheilffordd De Cymru", "South Wales Railway",
         "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "Chepstow to Swansea opened 18 June 1850; Carmarthen 1852; New Milford (Neyland) 1856.",
         "Agorwyd o Gas-gwent i Abertawe 18 Mehefin 1850; Caerfyrddin 1852; New Milford (Neyland) 1856.",
         url="https://www.gracesguide.co.uk/South_Wales_Railway"),
    _src("dr-grace-cambrian", "Grace’s Guide: Cambrian Railways", "Grace’s Guide: Rheilffyrdd y Cambrian", "Cambrian Railways",
         "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "Incorporated in 1864, joining four lines between Whitchurch and Machynlleth.",
         "Corfforwyd yn 1864, gan uno pedair lein rhwng Whitchurch a Machynlleth.",
         url="https://www.gracesguide.co.uk/Cambrian_Railways"),
    _src("dr-smg", "Science Museum Group", "Science Museum Group", "Cambrian Railways, 1864–1922",
         "Science Museum Group Collection", "Casgliad Science Museum Group",
         "Formed by amalgamations of 1864, 1865 and 1904; some 230 miles of line in mid Wales; part of the Great Western from 1923.",
         "Ffurfiwyd drwy uniadau 1864, 1865 a 1904; rhyw 230 milltir o lein yng nghanolbarth Cymru; rhan o’r Great Western o 1923.",
         url="https://collection.sciencemuseumgroup.org.uk/people/cp6656"),
    _src("dr-gazette-1865", "London Gazette, 3 Nov 1865", "London Gazette, 3 Tach 1865", "Cattle plague: Order in Council",
         "The London Gazette, issue 23032, p. 5139", "The London Gazette, rhifyn 23032, t. 5139",
         "Local authorities empowered to stop markets and fairs because of the cattle plague.",
         "Rhoi grym i awdurdodau lleol atal marchnadoedd a ffeiriau oherwydd pla’r gwartheg.",
         url=_GAZ + "23032/page/5139"),
    _src("dr-gazette-1866", "London Gazette, 17 Apr 1866", "London Gazette, 17 Ebr 1866", "Cattle plague: Order of 14 April 1866",
         "The London Gazette, issue 23103, p. 2453", "The London Gazette, rhifyn 23103, t. 2453",
         "No cattle to be brought by land into the counties of South Wales (Pembroke, Carmarthen, Glamorgan, Brecon, Radnor, Cardigan) and Monmouth; cattle landed by sea to be slaughtered within 48 hours; a fine of up to £20.",
         "Dim gwartheg i’w dwyn dros y tir i siroedd De Cymru (Penfro, Caerfyrddin, Morgannwg, Brycheiniog, Maesyfed, Aberteifi) a Mynwy; gwartheg a laniwyd o’r môr i’w lladd o fewn 48 awr; dirwy o hyd at £20.",
         url=_GAZ + "23103/page/2453"),
    _src("dr-hansard-1866", "Hansard, 18 May 1866", "Hansard, 18 Mai 1866", "Sales of Cattle (question)",
         "Historic Hansard, House of Commons", "Historic Hansard, Tŷ’r Cyffredin",
         "The order restricting sales at fairs and markets to be renewed; three Welsh counties, free of the cattle plague, allowed certain fairs.",
         "Adnewyddu’r gorchymyn a gyfyngai ar werthu mewn ffeiriau a marchnadoedd; caniatáu rhai ffeiriau i dair o siroedd Cymru a oedd yn rhydd o’r pla.",
         url="https://api.parliament.uk/historic-hansard/commons/1866/may/18/sales-of-cattle-question"),
    _src("dr-archwilio-bowen", "Archwilio: Bowen’s road", "Archwilio: ffordd Bowen", "Road plotted by Emanuel Bowen, Beulah to Tregaron (CPAT 140720)",
         "Archwilio, the historic environment record of Wales (Heneb)", "Archwilio, cofnod amgylchedd hanesyddol Cymru (Heneb)",
         "Bowen’s road of the 1729 wall map of South Wales: Beulah over Cribyn Bedw, Banc Paderau and Cefn Waun-lwyd to Abergwesyn, along the Irfon and over the Tywi to Tregaron; its first part now a bridleway.",
         "Ffordd Bowen ar fap wal De Cymru 1729: Beulah dros Gribyn Bedw, Banc Paderau a Chefn Waun-lwyd i Abergwesyn, ar hyd yr Irfon a thros y Tywi i Dregaron; ei rhan gyntaf yn llwybr ceffyl bellach.",
         url=_ARCH + "CPAT140720"),
    _src("dr-archwilio-route", "Archwilio: Tregaron to Newchurch", "Archwilio: Tregaron i Newchurch", "Tregaron to Newchurch, drovers’ road (CPAT 140752)",
         "Archwilio, the historic environment record of Wales (Heneb), after Moore-Colyer 2001", "Archwilio, cofnod amgylchedd hanesyddol Cymru (Heneb), ar ôl Moore-Colyer 2001",
         "The drovers’ route by Bowen’s road, Abergwesyn, Beulah, Llanafan Fawr, the Wye at Newbridge, Disserth (branch to Kington), Llansanffraed-in-Elfael, Hundred House, Cregrina, Rhulen and the pass by Glascwm Hill to Newchurch.",
         "Llwybr y porthmyn ar hyd ffordd Bowen, Abergwesyn, Beulah, Llanafan Fawr, y Gwy yn y Bontnewydd, Diserth (cangen i Kington), Llansanffraed-yn-Elfael, Hundred House, Cregrina, Rhiwlen a’r bwlch ger Bryn Glasgwm i Newchurch.",
         url=_ARCH + "CPAT140752"),
    _src("dr-coflein", "Coflein: Drygarn Fawr drove road", "Coflein: ffordd porthmyn Drygarn Fawr", "Llethr Garw – Drygarn Fawr, drove road (NPRN 268441)",
         "Coflein, the national record of the historic environment of Wales", "Coflein, cofnod cenedlaethol amgylchedd hanesyddol Cymru",
         "A drove road 8–10 m wide over Drygarn Fawr, the highest point of Abergwesyn Common, past Bronze Age cairns; a post-medieval droveway that may follow a Bronze Age trackway; 0.766 km recorded.",
         "Ffordd porthmyn 8–10 m o led dros Drygarn Fawr, man uchaf Comin Abergwesyn, heibio i garneddau Oes yr Efydd; ffordd porthmyn ôl-ganoloesol a all ddilyn llwybr o Oes yr Efydd; cofnodwyd 0.766 km.",
         url="https://coflein.gov.uk/en/site/268441"),
    _src("dr-visitmw", "Visit Mid Wales", "Visit Mid Wales", "Abergwesyn Pass scenic drive",
         "Visit Mid Wales", "Visit Mid Wales",
         "Llanwrtyd Wells to Tregaron, single track, 20 miles; a steep series of hairpins called the Devil’s Staircase.",
         "Llanwrtyd i Dregaron, un trac, 20 milltir; cyfres serth o droadau pin gwallt a elwir y Devil’s Staircase.",
         url="https://www.visitmidwales.co.uk/showmewales/things-to-do/abergwesyn-pass-scenic-drive-p1740501"),
    _src("dr-hidden", "hidden europe", "hidden europe", "The road to Abergwesyn",
         "hidden europe, issue 17", "hidden europe, rhifyn 17",
         "The old drovers’ road from Tregaron across the Cambrian mountains; the walk from Tregaron to Abergwesyn about five hours.",
         "Hen ffordd y porthmyn o Dregaron dros Fynyddoedd Cambria; y daith gerdded o Dregaron i Abergwesyn tua phum awr.",
         url="https://www.hiddeneurope.co.uk/the-magazine/issues/hidden-europe-17/the-road-to-abergwesyn/"),
    _src("dr-he-rhydspence", "Historic England: Rhydspence Inn", "Historic England: Tafarn y Rhydspence", "Rhydspence Inn, Brilley (list entry 1157306)",
         "Historic England, National Heritage List, Grade II", "Historic England, y Rhestr Dreftadaeth Genedlaethol, Gradd II",
         "House, now public house; 16th century with mid-19th and late-20th-century alterations; timber-framed; parish of Brilley, Herefordshire.",
         "Tŷ, sydd bellach yn dafarn; o’r 16eg ganrif gyda newidiadau o ganol y 19eg a diwedd yr 20fed ganrif; ffrâm bren; plwyf Brilley, swydd Henffordd.",
         url="https://historicengland.org.uk/listing/the-list/list-entry/1157306"),
])
