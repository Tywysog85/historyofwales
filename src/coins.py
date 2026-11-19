# Coins found in Wales: the gold of the Britons, Hywel's penny and the princes' mints: the long read on the coins found in
# Wales, the older the better, with the markings on each one read and explained (story-coins.html, at
# /en/long-reads/coins and /cy/erthyglau/hen-ddarnau-arian: CY_NAMES in src/routes.py). Asked for by Ifan on
# 18 November 2026: "a page on the coins found in wales, especially ones by kings and princes, the markings on them,
# pictures of them, the older the better", and "make it very in depth".
# The text is in src/coins_en.py and src/coins_cy.py (paragraph for paragraph). Each coin picture is followed by
# "|| Front | ..." rows that read its markings.
#
# Checked 18 November 2026. Read in full: the National Museum Wales pages (Llangoed news 1330, Llanvaches 1171,
# Rogiet 1375, Vikings 1019 and 1348, Norman Cardiff 1959, objects 90.74H and 70.42H/3), the Brut in the site's library,
# Lloyd's History of Wales, the Commons and PAS records of each picture. Read only through search results (the sites
# refuse this machine): the British Museum records (Hywel's penny, Pembroke), the British Numismatic Journal papers
# (Carlyon-Britton 1905, Blunt 1982, Besly 1995 and 2006), the Welsh Journals note on Hywel's coin, Spink, the
# Pembrokeshire Historical Society, coin dealers on Rhuddlan, and de la Bedoyere's reading of RSR.
#  - Never "Celtic": the Iron Age coins are of the Britons (EDITORIAL.md); the PAS file names keep the index's name only
#    in the link to Commons, never in the words of the page.
#  - Hywel's penny: Lloyd and the British Museum take it as Hywel Dda's; the doubt (Dykes, Blunt 1982) gets one line.
#  - Rhuddlan: "thought to be issued under the princes of Gwynedd" (Besly 1995 calls the coins Welsh); the Brut gives
#    1167 (Owain Gwynedd takes the castle) and 1213 (Llywelyn ap Iorwerth takes it).
#  - St Davids: the PAXS link with Rhys ap Tewdwr is told as a suggestion only (Pembrokeshire Historical Society).
#  - Legends are given only where the picture's own record, or the source, gives them.
# Pictures: Wikimedia Commons, November 2026 (looked up with the Commons API; credits below).

from coins_en import P as _EN
from coins_cy import P as _CY
from refs import P as _O, B as _B, W as _W
from battle_long_chron1 import brut as _brut

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_BY2 = ("CC BY 2.0", _C + "by/2.0")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA25 = ("CC BY-SA 2.5", _C + "by-sa/2.5")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")
_OX = "Oxford University and the Portable Antiquities Scheme"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the Llanvaches hoard at Caerleon.
TOP = "Llanvaches Roman coins.jpg"
TOP_CREDIT = ("Helen Hall", _SA2[0], _SA2[1],
              "Silver denarii from the Llanfaches hoard, buried about AD 160 in a cooking pot and found in 2006",
              "Denarii arian o gelc Llanfaches, a gladdwyd tua 160 OC mewn pot coginio ac a gafwyd yn 2006")

FIGS = {
    "stater-mon": _f("An Iron Age Gold stater from MONMOUTHSHIRE of Corio Dobunni Celtic Coin Index reference, 99.1061 (FindID 324259).jpg",
                     _OX, _SA2,
                     "A gold stater of the Dobunni with the name CORIO, found in Monmouthshire",
                     "Stater aur y Dobunni â’r enw CORIO, a gafwyd yn Sir Fynwy", 1937, 1001),
    "stater-conwy": _f("An Iron Age Gold stater from CONWY Corieltavi Celtic Coin Index reference, 69.0114 (FindID 307902).jpg",
                       _OX, _SA2,
                       "A gold stater of the Corieltavi found in Conwy county, of the people who made the Llangoed hoard",
                       "Stater aur y Corieltafiaid a gafwyd yn sir Conwy, o’r bobl a wnaeth gelc Llangoed", 1888, 1069),
    "cunobelinus": _f("Iron Age gold stater of Cunobelinus, Linear series, dating AD8-41. (FindID 782088).jpg",
                      "Colchester and Ipswich Museum Service, Ben Paites", _SA4,
                      "A gold stater of Cunobelinus, father of Caradog, struck between AD 8 and 41",
                      "Stater aur Cunobelinus, tad Caradog, a fathwyd rhwng 8 a 41 OC", 1570, 930),
    "cara": _f("Iron Age coin , Silver unit of Cara (FindID 142904).jpg", "West Berkshire Museum, Paula Levick", _SA4,
               "A silver coin of CARA, Caradog, son of Cunobelinus",
               "Darn arian CARA, Caradog fab Cunobelinus", 1836, 780),
    "caerleon": _f("Caerleon, Roman Legionary Museum, Part of a display of Roman coins from AD 251-378 - geograph.org.uk - 7604414.jpg",
                   "Michael Garlick", _SA2,
                   "Roman coins on show at the National Roman Legion Museum, Caerleon, where the Llanfaches hoard is kept",
                   "Darnau arian Rhufeinig yn Amgueddfa Lleng Rufeinig Cymru, Caerllion, lle cedwir celc Llanfaches", 6479, 4319),
    "carausius": _f("Roman coin, Denarius of Carausius (obverse, reverse) (FindID 254630).jpg", "Birmingham Museums Trust, Duncan", _SA2,
                    "A silver denarius of Carausius with the words EXPECTATE VENI",
                    "Denarius arian Carausius â’r geiriau EXPECTATE VENI", 3226, 1499),
    "fratres": _f("Antoninianus of Carausius with Diocletian and Maximian.jpg", "Classical Numismatic Group", _SA25,
                  "Carausius and his brothers: Carausius with Diocletian and Maximian, about AD 292",
                  "Carausius a’i frodyr: Carausius gyda Diocletian a Maximian, tua 292 OC", 800, 377),
    "allectus": _f("Roman Coin,Quinarius of Allectus (FindID 446724).jpg", "The Portable Antiquities Scheme, Sim Johnson", _SA2,
                   "A coin of Allectus with a war galley and its rowers",
                   "Darn arian Allectus â gali ryfel a’i rhwyfwyr", 3605, 1976),
    "maximus": _f("Roman siliqua of Magnus Maximus (FindID 503236).jpg", "National Museums Liverpool, Vanessa Oakden", _SA2,
                  "A silver siliqua of Magnus Maximus, Macsen Wledig",
                  "Siliqua arian Magnus Maximus, Macsen Wledig", 3600, 2120),
    "offa": _f("Silver penny of Offa of Mercia (780-798) (FindID 925297).jpg", "National Museum Wales, Susie White", _BY2,
               "A silver penny of Offa, king of Mercia, found in Wrexham county",
               "Ceiniog arian Offa, brenin Mersia, a gafwyd yn sir Wrecsam", 6480, 4372),
    "eadred": _f("Silver early medieval penny of Eadred (946-955) (FindID 877190).jpg", "National Museum Wales, Susie White", _BY2,
                 "A two-line penny of Eadred, found in Wales: Hywel’s penny is of this same design",
                 "Ceiniog dwy linell Eadred, a gafwyd yng Nghymru: o’r un cynllun y mae ceiniog Hywel", 7896, 5094),
    "paxs": _f("Medieval coin, penny of William I (1066-87) (FindID 96077).jpg", "The Portable Antiquities Scheme, Mark Lodwick", _SA4,
               "Part of a PAXS penny of William I found in south Wales, perhaps struck at St Davids",
               "Rhan o geiniog PAXS Gwilym I a gafwyd yn ne Cymru, a drawyd yn Nhyddewi efallai", 2799, 1416),
    "matilda": _f("Empress Matilda silver penny from the Oxford Mint.jpg", "C. L. Stainer", _PD,
                  "An old drawing of a penny of the Empress Matilda (Oxford mint), of the kind struck for her at Cardiff",
                  "Hen lun o geiniog yr Ymerodres Matilda (bathdy Rhydychen), o’r math a fathwyd iddi yng Nghaerdydd", 605, 309),
    "stephen": _f("Medieval silver coin of Stephen (FindID 496877).jpg", "The Portable Antiquities Scheme, Mark Lodwick", _SA4,
                  "A penny of King Stephen of the Swansea mint, about 1140",
                  "Ceiniog y Brenin Steffan o fathdy Abertawe, tua 1140", 2036, 1098),
    "rhuddlan": _f("Medieval Coin, Probably Princes of Gwynedd 'Short Cross' penny in the name of Henry of England (FindID 647516).jpg",
                   "The Portable Antiquities Scheme, Wenke Domscheit", _SA2,
                   "A short cross penny of Rhuddlan in the name of Henry, probably struck under the princes of Gwynedd",
                   "Ceiniog croes fer Rhuddlan yn enw Harri, a drawyd dan dywysogion Gwynedd yn ôl pob tebyg", 4721, 2635),
}

STORY = dict(id="coins", era="kings", art="roman", mins=17, figs=FIGS,
  people=["caratacus", "macsen-wledig", "rhodri-mawr", "hywel-dda", "rhys-ap-tewdwr", "owain-gwynedd", "llywelyn-fawr", "thomas-bushell"],
  places=["caerleon", "caerwent", "cardiff", "stdavids", "swansea", "pembroke", "rhuddlan", "aberystwyth-castle"],
  events=[],
  links=[("story-hywel.html", "Hywel Dda and the laws of Wales", "Hywel Dda a chyfraith Cymru"),
         ("story-caradog.html", "King Caradog: the Briton who stood against Rome", "Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain"),
         ("story-macsen.html", "Macsen Wledig: the emperor from Britain and the birth of Wales", "Macsen Wledig: yr ymerawdwr o Brydain a geni Cymru"),
         ("story-silver-and-lead.html", "Silver in the hills: the ‘Welsh Potosi’ and the King’s Mint at Aberystwyth", "Arian yn y bryniau: ‘Potosí Cymru’ a Bathdy’r Brenin yn Aberystwyth"),
         ("person-hywel-dda.html", "Hywel Dda", "Hywel Dda"),
         ("person-rhys-ap-tewdwr.html", "Rhys ap Tewdwr", "Rhys ap Tewdwr"),
         ("place-caerleon.html", "Caerleon", "Caerllion"),
         ("place-rhuddlan.html", "Rhuddlan", "Rhuddlan")],
  en="Coins found in Wales: the gold of the Britons, Hywel’s penny and the princes’ mints",
  cy="Darnau arian a gafwyd yng Nghymru: aur y Brythoniaid, ceiniog Hywel a bathdai’r tywysogion",
  sumEn="From the gold staters of the Britons found on Anglesey to Roman hoards, the island emperors Carausius and Allectus, the one penny of Hywel Dda and the princes’ mint at Rhuddlan: the coins found in Wales, and how to read their markings.",
  sumCy="O staterau aur y Brythoniaid a gafwyd ym Môn i gelciau Rhufeinig, ymerawdwyr yr ynys Carausius ac Allectus, unig geiniog Hywel Dda a bathdy’r tywysogion yn Rhuddlan: y darnau arian a gafwyd yng Nghymru, a sut i ddarllen eu marciau.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "coins": dict(dwb=["hywel-dda", "rhys-ap-tewdwr"], items=[
   (_B, "Edward Besly", "The Rogiet hoard and the coinage of Allectus", "British Numismatic Journal 76 (2006), 45–146",
    "The full study of the Rogiet hoard by the National Museum’s coin expert, with its coins of Carausius and Allectus.",
    "Yr astudiaeth lawn o gelc Rogiet gan arbenigwr darnau arian yr Amgueddfa Genedlaethol, gyda’i ddarnau Carausius ac Allectus."),
   (_B, "Edward Besly", "Short cross and other medieval coins from Llanfaes, Anglesey", "British Numismatic Journal 65 (1995)",
    "The coins of the princes’ trading town on Anglesey, and the Welsh short cross pennies of Rhuddlan.",
    "Darnau tref fasnach y tywysogion ym Môn, a cheiniogau croes fer Cymreig Rhuddlan.",
    "https://www.britnumsoc.org/publications/Digital%20BNJ/pdfs/1995_BNJ_65_6.pdf"),
   (_B, "P. W. P. Carlyon-Britton", "The Saxon, Norman and Plantagenet coinage of Wales", "British Numismatic Journal 2 (1905)",
    "The first study of the coins struck in Wales, from Hywel’s penny to the Norman mints, with DEVITVN for St Davids.",
    "Yr astudiaeth gyntaf o’r darnau a fathwyd yng Nghymru, o geiniog Hywel i fathdai’r Normaniaid, gyda DEVITVN am Dyddewi.",
    "https://www.britnumsoc.org/publications/Digital%20BNJ/pdfs/1905_BNJ_2_6.pdf"),
   (_B, "Guy de la Bédoyère", "Carausius and the marks RSR and INPCDA", "Numismatic Chronicle 158 (1998), 79–88",
    "How Carausius put the words of Virgil on his coins.", "Sut y rhoddodd Carausius eiriau Fyrsil ar ei ddarnau arian."),
   (_W, "National Museum Wales", "Norman Cardiff and minting coins", "museum.wales",
    "Edward Besly and Mark Webster on the Cardiff mint, the Coed-y-Wenallt hoard and the first coins of Swansea.",
    "Edward Besly a Mark Webster ar fathdy Caerdydd, celc Coed-y-Wenallt a darnau cyntaf Abertawe.",
    "https://museum.wales/blog/1959/Norman-Cardiff-and-minting-coins/"),
   (_W, "National Museum Wales", "Treasure found in Anglesey", "museum.wales",
    "The Llangoed hoard of gold staters, the first hoard of its kind found in Wales.",
    "Celc Llangoed o staterau aur, y celc cyntaf o’i fath a gafwyd yng Nghymru.",
    "https://museum.wales/news/1330/TREASURE-FOUND-IN-ANGLESEY/"),
   (_W, "Portable Antiquities Scheme", "The finds database", "finds.org.uk",
    "Search the coins found in Wales and recorded by the Scheme, with photographs.",
    "Chwiliwch y darnau arian a gafwyd yng Nghymru ac a gofnodwyd gan y Cynllun, gyda lluniau.",
    "https://finds.org.uk/database"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_MW = ("National Museum Wales", "Amgueddfa Cymru")
CITES = dict([
    _src("cn-mw-llangoed", *_MW, "Treasure found in Anglesey (news, 10 August 2023)", *_MW,
         "Fifteen Iron Age gold staters found at Llangoed, Anglesey, between July 2021 and March 2022 by Peter Cockton, Lloyd Roberts and Tim Watson were declared treasure on 9 August 2023; the first hoard of such coins found in Wales; struck about 60–20 BC at three mints in Lincolnshire by the Corieltavi, after the gold staters of Philip II of Macedon, with Apollo’s wreath and hair and a stylised triangular-headed horse; the tribes of Wales did not make coins and rarely used them; perhaps gifts or offerings, with links suggested to the druids, Llyn Cerrig Bach and the copper of Parys Mountain and the Great Orme; Oriel Môn hopes to acquire the hoard.",
         "Cyhoeddwyd bod pymtheg stater aur o’r Oes Haearn a gafwyd yn Llangoed, Môn, rhwng Gorffennaf 2021 a Mawrth 2022 gan Peter Cockton, Lloyd Roberts a Tim Watson yn drysor ar 9 Awst 2023; y celc cyntaf o’r fath a gafwyd yng Nghymru; fe’u bathwyd tua 60–20 CC mewn tri bathdy yn Swydd Lincoln gan y Corieltafiaid, ar ôl staterau aur Philip II o Facedon, â thorch a gwallt Apolo a cheffyl arddulliedig â phen trionglog; ni wnâi llwythau Cymru ddarnau arian ac anaml y defnyddient hwy; rhoddion neu offrymau efallai, gyda chysylltiadau a awgrymir â’r derwyddon, Llyn Cerrig Bach a chopr Mynydd Parys a’r Gogarth; mae Oriel Môn yn gobeithio caffael y celc.",
         url="https://museum.wales/news/1330/TREASURE-FOUND-IN-ANGLESEY/"),
    _src("cn-mw-dobunni", *_MW, "Gold stater of the Dobunni (item 90.74H)", "National Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Gold stater of the Dobunni, AD 10–40, 5.291 g, found in December 1989 at Mynydd Twyn-Glas, Cwmbran; there is no evidence that the tribes of Wales minted coins, and finds in the south-east show wider networks of exchange.",
         "Stater aur y Dobunni, 10–40 OC, 5.291 g, a gafwyd ym mis Rhagfyr 1989 ar Fynydd Twyn-Glas, Cwmbrân; nid oes tystiolaeth i lwythau Cymru fathu darnau arian, ac mae darganfyddiadau yn y de-ddwyrain yn dangos rhwydweithiau cyfnewid ehangach.",
         url="https://museum.wales/collections/online/object/33a0de8c-8afa-3bd8-a3e7-ac39d12dc778"),
    _src("cn-mv-dobunni", "Museums Victoria", "Museums Victoria", "Coin, stater of the Dobunni", "Museums Victoria Collections", "Casgliadau Museums Victoria",
         "The rulers of the Dobunni named on their coins, among them CORIO, BODVOC, ANTED, COMVX, EISV and CATTI, are known only from the coins themselves.",
         "Mae rheolwyr y Dobunni a enwir ar eu darnau arian, yn eu plith CORIO, BODVOC, ANTED, COMVX, EISV a CATTI, yn hysbys o’r darnau eu hunain yn unig.",
         url="https://collections.museumsvictoria.com.au/items/53428"),
    _src("cn-pas-staters", "Portable Antiquities Scheme", "Cynllun Henebion Cludadwy", "Iron Age gold staters recorded from Wales", "Portable Antiquities Scheme and Oxford University", "Cynllun Henebion Cludadwy a Phrifysgol Rhydychen",
         "Gold staters recorded from Monmouthshire, Torfaen, Swansea, the Vale of Glamorgan, Carmarthenshire, Ceredigion and Conwy, mostly of the Dobunni (for example FindIDs 324259, 323698, 323699, 322941, 324258) and of the Corieltavi (307902, 309166).",
         "Staterau aur a gofnodwyd o Sir Fynwy, Torfaen, Abertawe, Bro Morgannwg, Sir Gaerfyrddin, Ceredigion a Chonwy, y rhan fwyaf o eiddo’r Dobunni (er enghraifft FindIDs 324259, 323698, 323699, 322941, 324258) ac o eiddo’r Corieltafiaid (307902, 309166).",
         url="https://finds.org.uk/database/artefacts/record/id/324259"),
    _src("cn-pas-cunobelinus", "Portable Antiquities Scheme", "Cynllun Henebion Cludadwy", "Iron Age gold stater of Cunobelinus (FindID 782088)", "Portable Antiquities Scheme", "Cynllun Henebion Cludadwy",
         "A gold stater of Cunobelinus, Linear series, AD 8–41: an ear of barley with CA and MV for Camulodunum, and a horse with CVNO.",
         "Stater aur Cunobelinus, cyfres Linear, 8–41 OC: tywysen haidd â CA ac MV am Camulodunum, a cheffyl â CVNO.",
         url="https://finds.org.uk/database/artefacts/record/id/782088"),
    _src("cn-atg-caratacus", "Antiques Trade Gazette", "Antiques Trade Gazette", "Gold stater of King Caratacus sets auction record for a British Iron Age coin", "Antiques Trade Gazette, November 2020", "Antiques Trade Gazette, Tachwedd 2020",
         "A gold stater inscribed CVNO and CARAT, found near Newbury on 10 November 2019, shows that CARA was Caratacus, son of Cunobelinus; it sold for £88,000, a record for a British Iron Age coin. The silver units of CARA show a head in a lion skin and an eagle.",
         "Mae stater aur ag arno CVNO a CARAT, a gafwyd ger Newbury ar 10 Tachwedd 2019, yn dangos mai Caratacus, mab Cunobelinus, oedd CARA; fe’i gwerthwyd am £88,000, record am ddarn arian o Oes Haearn Prydain. Mae darnau arian CARA yn dangos pen mewn croen llew ac eryr.",
         url="https://cdn.antiquestradegazette.com/print-edition/2020/november/2469/news/gold-stater-of-king-caratacus-sets-auction-record-for-a-british-iron-age-coin"),
    _src("cn-mw-llanvaches", *_MW, "The Llanvaches Roman coin hoard", *_MW,
         "Found in 2006 and declared treasure in July 2007: 599 silver denarii in a locally made cooking pot, buried about AD 160, between Caerleon and Caerwent; a denarius was about a day’s pay, the hoard about two years’ wages; twelve emperors and four empresses from Nero to Marcus Aurelius as Caesar, including Vespasian, once commander of the Second Augustan Legion; reverses with Arabia and a camel, Judaea, Trajan’s Column and the wolf and twins; two forgeries of Hadrian; the largest of eight Welsh hoards of the reign of Antoninus Pius; shown at the National Roman Legion Museum.",
         "Fe’i cafwyd yn 2006 a chyhoeddwyd ei fod yn drysor ym mis Gorffennaf 2007: 599 o ddenarii arian mewn pot coginio lleol, a gladdwyd tua 160 OC, rhwng Caerllion a Chaer-went; roedd denarius tua chyflog diwrnod, a’r celc tua dwy flynedd o gyflog; deuddeg ymerawdwr a phedair ymerodres o Nero hyd Marcus Aurelius yn Gesar, gan gynnwys Vespasian, a fu’n bennaeth yr Ail Leng Awgwstaidd; cefnau ag Arabia a chamel, Jwdea, Colofn Trajan a’r blaidd a’r efeilliaid; dau ffugiad o Hadrian; y mwyaf o wyth celc Cymreig o deyrnasiad Antoninus Pius; fe’i dangosir yn Amgueddfa Lleng Rufeinig Cymru.",
         url="https://museum.wales/articles/1171/The-Llanvaches-Roman-coin-hoard"),
    _src("cn-mw-rogiet", *_MW, "Metal detector discoveries from Monmouthshire: two spectacular treasure finds", *_MW,
         "The Rogiet hoard, found in September 1998 by Colin Roberts and declared treasure in December 1998: about 3,750 coins, perhaps in a wooden box, buried about AD 295–6, covering about forty years and twenty-two emperors; over 750 coins of Carausius (287–93) and Allectus (293–96), including rare warship coins and perhaps the finest known coin of ‘Carausius and his brothers’; Carausius was murdered by Allectus.",
         "Celc Rogiet, a gafwyd ym mis Medi 1998 gan Colin Roberts ac a gyhoeddwyd yn drysor ym mis Rhagfyr 1998: tua 3,750 o ddarnau, mewn blwch pren efallai, a gladdwyd tua 295–6 OC, yn rhychwantu tua deugain mlynedd a dau ar hugain o ymerawdwyr; dros 750 o ddarnau Carausius (287–93) ac Allectus (293–96), gan gynnwys darnau prin â llong ryfel ac efallai’r enghraifft orau sy’n hysbys o ‘Carausius a’i frodyr’; llofruddiwyd Carausius gan Allectus.",
         url="https://museum.wales/blog/1375/Metal-detector-discoveries-from-Monmouthshire-Two-spectacular-treasure-finds"),
    _src("cn-besly-rogiet", "Edward Besly", "Edward Besly", "The Rogiet hoard and the coinage of Allectus", "British Numismatic Journal 76 (2006), 45–146", "British Numismatic Journal 76 (2006), 45–146",
         "The full publication of the Rogiet hoard.", "Cyhoeddiad llawn celc Rogiet."),
    _src("cn-bm-rebels", "British Museum", "Yr Amgueddfa Brydeinig", "Rebel emperors of Roman Britain", "British Museum, with Sam Moorhead", "Yr Amgueddfa Brydeinig, gyda Sam Moorhead",
         "Carausius rebelled in AD 286 and ruled Britain, followed by Allectus, until 296; their coins tell much of the story.",
         "Gwrthryfelodd Carausius yn 286 OC a rheoli Prydain, ac Allectus ar ei ôl, hyd 296; mae eu darnau arian yn adrodd llawer o’r hanes.",
         url="https://www.britishmuseum.org/events/rebel-emperors-roman-britain"),
    _src("cn-cw-rebels", "CoinsWeekly", "CoinsWeekly", "Rebel emperors of Britannia: Carausius and Allectus", "CoinsWeekly", "CoinsWeekly",
         "Allectus, whom Carausius had put in charge of his treasury, murdered him in 293 and took power; in 296 Constantius and his praetorian prefect Asclepiodotus invaded, and Allectus was defeated and killed.",
         "Llofruddiodd Allectus, a roddwyd gan Carausius yn bennaeth ar ei drysorfa, ef yn 293 a chipio’r grym; yn 296 ymosododd Constantius a’i swyddog Asclepiodotus, a gorchfygwyd a lladdwyd Allectus.",
         url="https://new.coinsweekly.com/article-of-the-week/rebel-emperors-of-britannia-carausius-and-allectus/"),
    _src("cn-bedoyere", "Guy de la Bédoyère", "Guy de la Bédoyère", "Carausius and the marks RSR and INPCDA", "Numismatic Chronicle 158 (1998), 79–88", "Numismatic Chronicle 158 (1998), 79–88",
         "RSR on the coins of Carausius stands for Redeunt Saturnia Regna, from Virgil’s fourth Eclogue, and INPCDA for the following line; EXPECTATE VENI echoes the Aeneid, book II.",
         "Saif RSR ar ddarnau Carausius am Redeunt Saturnia Regna, o bedwaredd Eclog Fyrsil, ac INPCDA am y llinell nesaf; mae EXPECTATE VENI yn adleisio’r Aeneid, llyfr II."),
    _src("cn-bho-london", "British History Online", "British History Online", "Roman London: the mint", "Victoria County History of London, British History Online", "Victoria County History Llundain, British History Online",
         "The London mint, signed AVG for Augusta, struck gold and silver again only briefly, under Magnus Maximus.",
         "Bathodd bathdy Llundain, a lofnodwyd AVG am Augusta, aur ac arian eto am gyfnod byr yn unig, dan Magnus Maximus.",
         url="https://prod.british-history.ac.uk/node/101347"),
    ("cn-brut-offa", _brut("681-899", "784 and 796",
         "King Offa spoiled the Britons in summer time; the year after, Offa died, with Maredudd, king of Dyfed, and a battle took place at Rhuddlan.",
         "Anrheithiodd y brenin Offa y Brythoniaid yn yr haf; y flwyddyn wedyn bu farw Offa, a Maredudd brenin Dyfed, a bu brwydr yn Rhuddlan.")),
    _src("cn-mw-llanbedrgoch", *_MW, "Vikings on Anglesey", *_MW,
         "Llanbedrgoch was found in 1994 from a penny of Cynethryth (787–792), a penny of Archbishop Wulfred (about 810) and three Viking lead weights; a styca of Archbishop Wigmund too; halls used about 890–970; the coins peak in the tenth century with Viking trade.",
         "Darganfuwyd Llanbedrgoch yn 1994 o geiniog Cynethryth (787–792), ceiniog yr Archesgob Wulfred (tua 810) a thri phwysyn plwm Llychlynnaidd; styca yr Archesgob Wigmund hefyd; neuaddau a ddefnyddiwyd tua 890–970; mae’r darnau ar eu mwyaf yn y ddegfed ganrif gyda masnach y Llychlynwyr.",
         url="https://museum.wales/blog/1348/Vikings-on-Anglesey/"),
    _src("cn-mw-vikings", *_MW, "When the Vikings invaded north Wales", *_MW,
         "The first recorded raid was in 852 and Rhodri Mawr killed Gorm in 855; hoards from Bangor (about 925 and 970) and Bryn Maelgwyn near Llandudno (buried in the mid-1020s, perhaps Viking loot, pennies of Æthelred II and Cnut).",
         "Roedd y cyrch cyntaf a gofnodwyd yn 852 a lladdodd Rhodri Mawr Gorm yn 855; celciau o Fangor (tua 925 a 970) a Bryn Maelgwyn ger Llandudno (a gladdwyd yng nghanol y 1020au, ysbail Llychlynwyr efallai, ceiniogau Æthelred II a Cnut).",
         url="https://museum.wales/blog/1019/When-the-Vikings-invaded-North-Wales/"),
    _src("cn-bm-hywel", "British Museum", "Yr Amgueddfa Brydeinig", "Penny of Hywel Dda (1917,0104.1)", "British Museum collection", "Casgliad yr Amgueddfa Brydeinig",
         "The unique silver penny with the legend HOWÆL REX, by the moneyer Gillys, of the two-line type.",
         "Yr unig geiniog arian â’r arysgrif HOWÆL REX, gan y bathwr Gillys, o’r math dwy linell.",
         url="https://www.britishmuseum.org/collection/object/C_1917-0104-1"),
    _src("cn-nlw-hywelcoin", "Welsh Journals", "Cylchgronau Cymru", "Note on the penny of Hywel Dda", "Welsh Journals, National Library of Wales", "Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
         "Hywel’s penny was probably struck at Chester by Gillys, a moneyer of the English kings there; a hoard found at Chester in 1950 held a penny of Eadred by Gillys.",
         "Mae’n debyg i geiniog Hywel gael ei tharo yng Nghaer gan Gillys, bathwr brenhinoedd Lloegr yno; roedd ceiniog Eadred gan Gillys mewn celc a gafwyd yng Nghaer yn 1950.",
         url="https://journals.library.wales/view/1169834/1170880/43"),
    _src("cn-numista-hywel", "Numista", "Numista", "1 Penny, Hywel Dda", "Numista catalogue", "Catalog Numista",
         "Penny of Hywel Dda, about 942–950, of the two-line type, struck at Chester by the moneyer Gillys.",
         "Ceiniog Hywel Dda, tua 942–950, o’r math dwy linell, a drawyd yng Nghaer gan y bathwr Gillys.",
         url="https://en.numista.com/102744"),
    _src("cn-blunt-hywel", "C. E. Blunt", "C. E. Blunt", "The cabinet of the Marquess of Ailesbury and the penny of Hywel Dda", "British Numismatic Journal 52 (1982)", "British Numismatic Journal 52 (1982)",
         "The history of Hywel’s penny and of the doubts raised over which Hywel it names.",
         "Hanes ceiniog Hywel a’r amheuon a godwyd ynghylch pa Hywel a enwir arni."),
    _src("cn-mw-cardiff", *_MW, "Norman Cardiff and minting coins", "Edward Besly and Mark Webster, National Museum Wales, 5 October 2018", "Edward Besly a Mark Webster, Amgueddfa Cymru, 5 Hydref 2018",
         "There was no tradition of minting in Wales before the Normans; the Cardiff mint was probably set up soon after the castle was founded in 1081, signing CAIRDI or CIVRDI, with an obverse die borrowed and re-engraved and the moneyer IÐHINI (perhaps Æthelwine); four issues of William and four of Henry I, all very rare; a penny of William II bought in 2017–18; the Coed-y-Wenallt hoard of 1980, over 100 coins, mostly of the Empress Matilda struck at Cardiff, trebled her known coins, and held baronial issues of Cardiff and Swansea, the earliest record of the name Swansea.",
         "Nid oedd traddodiad o fathu yng Nghymru cyn y Normaniaid; mae’n debyg i fathdy Caerdydd gael ei sefydlu’n fuan wedi sefydlu’r castell yn 1081, gan lofnodi CAIRDI neu CIVRDI, â dei blaen wedi’i fenthyg a’i ailysgythru a’r bathwr IÐHINI (Æthelwine efallai); pedwar rhifyn o Wilym a phedwar o Harri I, pob un yn brin iawn; prynwyd ceiniog Gwilym II yn 2017–18; treblodd celc Coed-y-Wenallt, 1980, dros 100 o ddarnau, y rhan fwyaf o eiddo’r Ymerodres Matilda a fathwyd yng Nghaerdydd, ei darnau hysbys, ac roedd ynddo rifynnau barwnol Caerdydd ac Abertawe, y cofnod cynharaf o’r enw Swansea.",
         url="https://museum.wales/blog/1959/Norman-Cardiff-and-minting-coins/"),
    ("cn-brut-cardiff", _brut("1039-1099", "1080",
         "The building of Cardiff began.", "Dechreuwyd adeiladu Caerdydd.")),
    ("cn-brut-menevia", _brut("1039-1099", "1079; truly 1081",
         "William the Bastard, king of the Saxons and the French and the Britons, came for prayer on a pilgrimage to Menevia.",
         "Daeth Gwilym Fastard, brenin y Saeson a’r Ffrancod a’r Brythoniaid, i weddïo ar bererindod i Fynyw.")),
    _src("cn-carlyon-1905", "P. W. P. Carlyon-Britton", "P. W. P. Carlyon-Britton", "The Saxon, Norman and Plantagenet coinage of Wales", "British Numismatic Journal 2 (1905)", "British Numismatic Journal 2 (1905)",
         "DEVITVN on pennies of William I is the Norman rendering of St David’s.",
         "DEVITVN ar geiniogau Gwilym I yw ffurf Normanaidd Tyddewi.",
         url="https://www.britnumsoc.org/publications/Digital%20BNJ/pdfs/1905_BNJ_2_6.pdf"),
    _src("cn-fitz-devitun", "Fitzwilliam Museum", "Amgueddfa Fitzwilliam", "Penny of William I, PAXS type, ‘? St Davids’", "Fitzwilliam Museum, Cambridge", "Amgueddfa Fitzwilliam, Caergrawnt",
         "A PAXS penny of about 1083–6 attributed with a query to St Davids; the dies are crude and the lettering sometimes retrograde.",
         "Ceiniog PAXS tua 1083–6 a briodolir, â gofynnod, i Dyddewi; mae’r deiau’n arw a’r llythrennau weithiau o chwith.",
         url="https://data.fitzmuseum.cam.ac.uk/id/object/78550"),
    _src("cn-spink-devitun", "Spink", "Spink", "William I, PAXS type penny, St Davids", "Spink, London, 2019", "Spink, Llundain, 2019",
         "Obverse pillelmvs rex, reverse devitvn; 1.25 g.", "Blaen pillelmvs rex, cefn devitvn; 1.25 g.",
         url="https://www.spink.com/lot/19026000640"),
    _src("cn-phs-paxs", "Pembrokeshire Historical Society", "Cymdeithas Hanes Sir Benfro", "The PAXS coins of Wales", "Pembrokeshire Historical Society", "Cymdeithas Hanes Sir Benfro",
         "Discusses the PAXS pennies attributed to St Davids and suggests a link with Rhys ap Tewdwr and his agreement with William I.",
         "Mae’n trafod y ceiniogau PAXS a briodolir i Dyddewi ac yn awgrymu cysylltiad â Rhys ap Tewdwr a’i gytundeb â Gwilym I.",
         url="https://www.pembrokeshirehistoricalsociety.co.uk/the-paxs-coins-of-wales/"),
    _src("cn-mw-stdavids", *_MW, "Penny of William I found at St Davids (item 70.42H/3)", "National Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "A silver penny of William I, 1.06 g, found by chance in November 1937 while the courtyard of the Bishop’s Palace, St Davids, was cleared, some 70–80 feet from a penny of Harold II.",
         "Ceiniog arian Gwilym I, 1.06 g, a gafwyd ar ddamwain ym mis Tachwedd 1937 wrth glirio cwrt Llys yr Esgob, Tyddewi, tua 70–80 troedfedd o geiniog Harold II.",
         url="https://museum.wales/collections/online/object/335c5762-a1e5-3592-9f4c-66a4a76637e0"),
    _src("cn-spink-matilda", "Spink", "Spink", "Empress Matilda, penny of Cardiff, moneyer Elwine (Coed-y-Wenallt hoard)", "Spink, London", "Spink, Llundain",
         "A penny of Matilda struck at Cardiff by Elwine, of the Cross Plumée type, from the Coed-y-Wenallt hoard; the hoard also held Swansea coins in the names of Stephen and of Henry of Neubourg, lord of Gower, with new moneyers Elwine and Joli.",
         "Ceiniog Matilda a drawyd yng Nghaerdydd gan Elwine, o’r math Cross Plumée, o gelc Coed-y-Wenallt; roedd yn y celc hefyd ddarnau Abertawe yn enwau Steffan a Harri o Neubourg, arglwydd Gŵyr, gyda bathwyr newydd Elwine a Joli.",
         url="https://spink.com/lot/18048000448"),
    _src("cn-bm-pembroke", "British Museum", "Yr Amgueddfa Brydeinig", "Penny of Stephen, Pembroke mint, moneyer Gilpatrick", "British Museum collection, after Mack 1966", "Casgliad yr Amgueddfa Brydeinig, ar ôl Mack 1966",
         "A penny of Stephen struck at Pembroke by the moneyer Gilpatrick (Mack 1966, p. 44, no. 27).",
         "Ceiniog Steffan a drawyd ym Mhenfro gan y bathwr Gilpatrick (Mack 1966, t. 44, rhif 27)."),
    ("cn-brut-rhuddlan1167", _brut("1136-1170", "1167",
         "Owain and Cadwaladr, princes of Gwynedd, and the Lord Rhys came against the castle of Rhuddlan in Tegeingl and sat before it three months; then they got the castle, broke it and burned it, to the glory of the Welsh.",
         "Daeth Owain a Chadwaladr, tywysogion Gwynedd, a’r Arglwydd Rhys yn erbyn castell Rhuddlan yn Nhegeingl ac eistedd o’i flaen dri mis; yna cawsant y castell, ei dorri a’i losgi, er gogoniant i’r Cymry.")),
    ("cn-brut-rhuddlan1213", _brut("1201-1240", "1213",
         "In that year Llywelyn, son of Iorwerth, reduced the castle of Degannwy and the castle of Rhuddlan.",
         "Y flwyddyn honno darostyngodd Llywelyn ap Iorwerth gastell Degannwy a chastell Rhuddlan.")),
    # was a Sovereign Rarities sale page (404 by 19 Nov 2026, outside review): now the Fitzwilliam Museum's permanent record
    _src("cn-sovr-rhuddlan", "Fitzwilliam Museum", "Amgueddfa Fitzwilliam", "Cut halfpenny, Rhuddlan mint, moneyer Tomas (object 266021)", "Fitzwilliam Museum, Cambridge, collection record", "Amgueddfa Fitzwilliam, Caergrawnt, cofnod casgliad",
         "A short cross cut halfpenny struck at Rhuddlan by the moneyer Tomas (Brand class IId, 0.54 g), from the Rogers collection, given to the museum in 2000.",
         "Hanner ceiniog croes fer wedi’i thorri, a drawyd yn Rhuddlan gan y bathwr Tomas (dosbarth Brand IId, 0.54 g), o gasgliad Rogers, a roddwyd i’r amgueddfa yn 2000.",
         url="https://data.fitzmuseum.cam.ac.uk/id/object/266021"),
    _src("cn-df-rhuddlan", "Detecting Finds", "Detecting Finds", "Rhuddlan mint penny", "detectingfinds.co.uk", "detectingfinds.co.uk",
         "A Rhuddlan short cross penny found by a detectorist, with notes on the mint, its local dies and its moneyers.",
         "Ceiniog croes fer Rhuddlan a gafwyd gan chwiliwr metel, gyda nodiadau ar y bathdy, ei ddeiau lleol a’i fathwyr.",
         url="https://detectingfinds.co.uk/rhuddlan-mint-penny"),
    _src("cn-besly-llanfaes", "Edward Besly", "Edward Besly", "Short cross and other medieval coins from Llanfaes, Anglesey", "British Numismatic Journal 65 (1995)", "British Numismatic Journal 65 (1995)",
         "The coins found at Llan-faes, the trading town of the princes of Gwynedd on Anglesey; the Rhuddlan short cross pennies are Welsh.",
         "Y darnau a gafwyd yn Llan-faes, tref fasnach tywysogion Gwynedd ym Môn; mae ceiniogau croes fer Rhuddlan yn Gymreig.",
         url="https://www.britnumsoc.org/publications/Digital%20BNJ/pdfs/1995_BNJ_65_6.pdf"),
])
