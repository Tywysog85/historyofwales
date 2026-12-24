"""The fuller place pages, monuments of Wales, batch 34, part 75 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing-stone monuments of the Ceredigion coast
country: Llech Gron, Llansantffraed (CD093); Awelon Standing Stone, 130m South of, Llangwyryfon (CD224); Garreg
Standing Stones, Penbryn (CD220); and Rhydlewis Standing Stone Pair (Parc Pwdwr), Troedyraur (CD217). Page id
"llech-gron-and-the-standing-stones-of-the-ceredigion-coast", pinned at Llech Gron.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night34.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Llangwyryvon',
'Llansantfraid' (Cardigan), 'Penbryn' and 'Troedyraur'; Samuel Rush Meyrick, The History and Antiquities of the County
of Cardigan (London, 1808), pp. 178-179 (Penbryn: the Corbalengi stone, Llech yr Ochan, the carneddau; page image of
p. 179 checked), pp. 290-291 (Llanbadarn Trefeglwys), pp. 295-298 (Llansantfraid and Llanon) and pp. 330-332
(Llangwyryfon); Ministry of Works, List of Ancient Monuments in England and Wales (London, 1961), preface and
Cardiganshire (Llech Gron listed under Llanbadarn-Trefeglwys; the Dyffryn-bern inscribed stone under Penbryn);
(The Gazetteer of Welsh Place-Names entry was dropped by the second fact-check, 24 Dec 2026: only a search snippet of a
later reprint could be seen.)
Reused keys: m30-gpc-llech, m20-gpc-crwn, m09-gpc-carreg, m29-gpc-parc, m16-gpc-gwyn (Geiriadur Prifysgol Cymru);
cf-uaer-lloyd-v2 (Lloyd's note on Morfa Mawr near Llan-non, 1256); cf-iaer-lloyd-ch8 (Lloyd on Penbryn and the
Corbalengi stone); st-corbalengus (CISP reading); pv-gjones-dwb (Griffith Jones, curate of Penbryn); d8a-ar-dwb
(Allen Raine, married at Penbryn church); d9b-ce-dwb (Caradoc Evans's childhood at Lanlas, Rhydlewis).
Care taken: Cadw's "probably" stays for every date; "may reflect field clearance" stays as Cadw's; no alignment,
purpose, dig or find is claimed for the four stones, since none is in the records; Cadw's NNW-SSE line between the two
Garreg stones is told only as where they stand; Llech yr Ochan is told as Meyrick's and Lewis's stone of Penbryn and
never joined to the Garreg pair; Meyrick's "probably from some battle" stays his guess; the urn and coins found by the
Corbalengi stone, and Lewis's Crug Mawr vessels, are given no date; the name Pwdwr is not glossed (GPC sends the form to
more than one word); Lewis's line on Penbryn's battles and his Llongborth passage are left out (his own doubt words).
Distances from lat/lon (Cadw: Llech Gron 52.26243,-4.13712; Awelon 52.27500,-4.05224; Garreg 52.15090,-4.47911;
Rhydlewis 52.10242,-4.41648; site places: Aberystwyth Castle 52.4133,-4.0895; Llanerchaeron 52.219,-4.228; Newcastle
Emlyn Castle 52.0391,-4.4634; Buwch a'r Llo 52.43306,-3.88074): Llech Gron to Awelon 3.7 miles ENE (76); to Garreg
16.4 WSW (242); to Rhydlewis 16.2 SW (227); to Aberystwyth Castle 10.6 N (11); to Llanerchaeron 4.9 SW (232); to Buwch
a'r Llo 16.0 NE (42); Awelon to Aberystwyth Castle 9.7 N (351); Garreg to Rhydlewis 4.3 SE (142); Garreg to Newcastle
Emlyn Castle 7.8 S (175); Rhydlewis to Newcastle Emlyn Castle 4.8 SSW (205).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m75-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_LU2 = _IA + "topographicaldic12lewi"
_MEY = ("Samuel Rush Meyrick (scan on the Internet Archive)", "Samuel Rush Meyrick (sgan ar yr Internet Archive)")
_MEYT = "Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (London, 1808)"
_MEYU = _IA + "b22008913"

_LG = "m75-cadw-llechgron"
_AW = "m75-cadw-awelon"
_GA = "m75-cadw-garreg"
_RH = "m75-cadw-rhydlewis"
_MOW = "m75-mow1961"
_LGW = "m75-lewis-llangwyryfon"
_LSF = "m75-lewis-llansantfraid"
_LPB = "m75-lewis-penbryn"
_LTR = "m75-lewis-troedyraur"
_MPB = "m75-meyrick-penbryn"
_MLB = "m75-meyrick-llanbadarn"
_MSF = "m75-meyrick-llansantfraid"
_MGW = "m75-meyrick-llangwyryfon"
_GLL = "m30-gpc-llech"
_GCR = "m20-gpc-crwn"
_GCA = "m09-gpc-carreg"
_GPA = "m29-gpc-parc"
_GGW = "m16-gpc-gwyn"
_LLV2 = "cf-uaer-lloyd-v2"
_LLC8 = "cf-iaer-lloyd-ch8"
_CORB = "st-corbalengus"
_GJ = "pv-gjones-dwb"
_AR = "d8a-ar-dwb"
_CE = "d9b-ce-dwb"
_ALL = _LG + "," + _AW + "," + _GA + "," + _RH


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_LG] = src(
    "Cadw: CD093", "Cadw: CD093", "Llech Gron, Llansantffraed, scheduled monument CD093", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). Llech Gron is c. 4 m high, c. 3 m wide at its base and c. 1.3 m thick, with two flattish wide faces and irregular sides. The stone is weathered and very tilted. A low mound of stones around the base may reflect field clearance during ploughing.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae Llech Gron tua 4 m o uchder, tua 3 m o led wrth ei fôn a thua 1.3 m o drwch, â dau wyneb llydan gweddol wastad ac ochrau afreolaidd. Mae’r maen wedi hindreulio ac yn gogwyddo’n fawr. Gall twmpath isel o gerrig o amgylch y bôn adlewyrchu clirio caeau wrth aredig.",
    url=_AM + "130315-llech-gron-llansantffraed")
CITES[_AW] = src(
    "Cadw: CD224", "Cadw: CD224", "Awelon Standing Stone, 130m South of, Llangwyryfon, scheduled monument CD224", *_CADW,
    "Cadw’s description: an earthfast standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is set into the top of a natural ridge-like mound on the valley floor of a tributary that flows into the Afon Ddu. It measures 1.2 m in height, 0.57 m in width and 0.23 m in depth. It is made of sandstone and is aligned NNE–SSW. Packing stones are visible around the base.",
    "Disgrifiad Cadw: maen hir â’i fôn yn y ddaear, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Fe’i gosodwyd ar ben twmpath naturiol tebyg i grib ar lawr dyffryn isafon sy’n llifo i Afon Ddu. Mae’n 1.2 m o uchder, 0.57 m o led a 0.23 m o drwch. Tywodfaen yw, ac mae’n gorwedd o’r gogledd-gogledd-ddwyrain i’r de-de-orllewin. Gwelir cerrig cynnal o amgylch y bôn.",
    url=_AM + "128073-awelon-standing-stone-130m-south-of-llangwyryfon")
CITES[_GA] = src(
    "Cadw: CD220", "Cadw: CD220", "Garreg Standing Stones, Penbryn, scheduled monument CD220", *_CADW,
    "Cadw’s description: a pair of standing stones, probably dating to the Bronze Age (c. 2300–800 BC), c. 300 m apart on a NNW–SSE alignment in adjacent fields of pasture on a gentle NW-facing slope. The S stone (Item ‘A’) measures 1.65 m in height, 1.15 m in width and 0.75 m in depth and is aligned NE–SW. The N stone (Item ‘B’) measures 1.2 m in height, 1.3 m in width and 1.25 m in depth and is aligned NE–SW.",
    "Disgrifiad Cadw: pâr o feini hirion, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), tua 300 m oddi wrth ei gilydd ar linell o’r gogledd-gogledd-orllewin i’r de-de-ddwyrain mewn caeau porfa cyfagos ar lethr dyner sy’n wynebu’r gogledd-orllewin. Mae’r maen deheuol (Eitem ‘A’) yn 1.65 m o uchder, 1.15 m o led a 0.75 m o drwch ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Mae’r maen gogleddol (Eitem ‘B’) yn 1.2 m o uchder, 1.3 m o led a 1.25 m o drwch ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin.",
    url=_AM + "129738-garreg-standing-stones-penbryn")
CITES[_RH] = src(
    "Cadw: CD217", "Cadw: CD217", "Rhydlewis Standing Stone Pair (Parc Pwdwr), Troedyraur, scheduled monument CD217", *_CADW,
    "Cadw’s description: the monument, also known as the Parc Pwdwr standing stones, comprises a pair of white quartz standing stones, probably dating to the Bronze Age (c. 2300–800 BC), within undulating enclosed pasture on the valley floor of the Afon Ceri. The stones are c. 45 m apart and aligned roughly E–W. The E stone (Item ‘A’) measures 1.11 m in height, 0.65 m in width and 0.35 m in depth and leans slightly to the W. The W stone (Item ‘B’) is at the corner of the field where two field boundaries meet; it has been used as a gatepost in the past; it measures 1.4 m in height, 0.6 m in width and 0.5 m in depth.",
    "Disgrifiad Cadw: mae’r heneb, a elwir hefyd yn feini hirion Parc Pwdwr, yn bâr o feini hirion o gwarts gwyn, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn porfa gaeedig donnog ar lawr dyffryn Afon Ceri. Mae’r meini tua 45 m oddi wrth ei gilydd ac yn gorwedd yn fras o’r dwyrain i’r gorllewin. Mae’r maen dwyreiniol (Eitem ‘A’) yn 1.11 m o uchder, 0.65 m o led a 0.35 m o drwch ac yn gwyro ychydig tua’r gorllewin. Saif y maen gorllewinol (Eitem ‘B’) yng nghornel y cae lle mae dwy ffin cae yn cwrdd; fe’i defnyddiwyd yn bostyn llidiart yn y gorffennol; mae’n 1.4 m o uchder, 0.6 m o led a 0.5 m o drwch.",
    url=_AM + "131262-rhydlewis-standing-stone-pair-troedyraur")
CITES[_MOW] = src(
    "Ministry of Works, 1961", "Y Weinyddiaeth Gwaith, 1961",
    "Ministry of Works, List of Ancient Monuments in England and Wales (London, 1961), preface and pp. 118–120: Cardiganshire",
    "Ministry of Works (scan on the Internet Archive)", "Y Weinyddiaeth Gwaith (sgan ar yr Internet Archive)",
    "The preface: the list ‘includes all monuments in England and Wales listed and remaining under the protection of the Acts on 31st December 1960’; when a monument is included, ‘the owner and occupier are required by the Acts not to demolish, remove, repair, alter or make additions to the monument without giving three months notice to the Ministry of Works’. Under Cardiganshire, burial mounds and megalithic monuments, it names ‘Llanbadarn-Trefeglwys, Llech Gron’; among the inscribed stones, ‘Penbryn, Dyffryn-bern inscribed stone’; among the camps, ‘Penbryn, Castell Nadolig’.",
    "Y rhagair: mae’r rhestr yn cynnwys pob heneb yng Nghymru a Lloegr a oedd ar y rhestr ac yn dal dan warchodaeth y Deddfau ar 31 Rhagfyr 1960; pan gynhwysir heneb, mae’r Deddfau’n mynnu nad yw’r perchennog na’r deiliad yn ei dymchwel, ei symud, ei thrwsio, ei newid nac yn ychwanegu ati heb roi tri mis o rybudd i’r Weinyddiaeth Gwaith. O dan Sir Aberteifi, twmpathau claddu a henebion megalithig, mae’n enwi ‘Llanbadarn-Trefeglwys, Llech Gron’; ymhlith y meini arysgrifedig, ‘Penbryn, Dyffryn-bern inscribed stone’; ymhlith y gwersylloedd, ‘Penbryn, Castell Nadolig’.",
    url=_IA + "in.ernet.dli.2015.117645")
CITES[_LGW] = src(
    "Lewis, 1834, ‘Llangwyryvon’", "Lewis, 1834, ‘Llangwyryvon’", _LEWIS2 + ", ‘Llangwyryvon, or Llangrwyddon’", *_LEWIS,
    "‘The name of this place signifies “the church of the Virgins,” and is derived from the dedication of its church to St. Ursula and the eleven thousand virgins. The parish is situated on the southern bank of the Wyrai river … The church, situated on an eminence, is a small ancient edifice … In the churchyard is an ancient monumental stone, highly ornamented, and having the figure of a cross sculptured upon it, but without any inscription; it is now used as a gate-post. Owing to the elevated situation of the church, the cemetery commands a fine view of the river and the surrounding country. … Within the limits of the parish are the remains of an ancient intrenchment, of a curvilinear form.’",
    "‘The name of this place signifies “the church of the Virgins,” and is derived from the dedication of its church to St. Ursula and the eleven thousand virgins. The parish is situated on the southern bank of the Wyrai river … The church, situated on an eminence, is a small ancient edifice … In the churchyard is an ancient monumental stone, highly ornamented, and having the figure of a cross sculptured upon it, but without any inscription; it is now used as a gate-post. Owing to the elevated situation of the church, the cemetery commands a fine view of the river and the surrounding country. … Within the limits of the parish are the remains of an ancient intrenchment, of a curvilinear form.’",
    url=_LU2)
CITES[_LSF] = src(
    "Lewis, 1834, ‘Llansantfraid’", "Lewis, 1834, ‘Llansantfraid’", _LEWIS2 + ", ‘Llansantfraid’ (county of Cardigan)", *_LEWIS,
    "‘LLANSANTFRAID (LLAN-SANT-FRAID), a parish in the lower division of the hundred of Ilar, county of Cardigan … 11 miles (S. by W.) from Aberystwith, containing 1206 inhabitants. The village … is situated on the road from Cardigan to Aberystwith … the parish is noted for its abundant produce of barley. … The church, dedicated to St. Bridget, is a commodious edifice, agreeably situated near the shore of Cardigan bay.’",
    "‘LLANSANTFRAID (LLAN-SANT-FRAID), a parish in the lower division of the hundred of Ilar, county of Cardigan … 11 miles (S. by W.) from Aberystwith, containing 1206 inhabitants. The village … is situated on the road from Cardigan to Aberystwith … the parish is noted for its abundant produce of barley. … The church, dedicated to St. Bridget, is a commodious edifice, agreeably situated near the shore of Cardigan bay.’",
    url=_LU2)
CITES[_LPB] = src(
    "Lewis, 1834, ‘Penbryn’", "Lewis, 1834, ‘Penbryn’", _LEWIS2 + ", ‘Penbryn (Pen-bryn)’", *_LEWIS,
    "‘This place derives its name, signifying “the Head of the Hill,” from the situation of its church on the summit of an abrupt eminence near the sea, and is sometimes also called Llanvihangel Pen y Bryn, from its dedication to St. Michael. … Fynnon Waedog, “the bloody well;” and Llech yr Ochain, “the stone of lamentation.” … The parish is situated on the bay of Cardigan … A portion of the shore, called Traeth Saith … In a field not far from the church there is an erect stone, about five feet high, with an inscription which was read, by Mr. Llwyd, cor balenci iacit ordovs. Under the heap of stones near which it then stood some silver coins, and an urn containing ashes, were found.’",
    "‘This place derives its name, signifying “the Head of the Hill,” from the situation of its church on the summit of an abrupt eminence near the sea, and is sometimes also called Llanvihangel Pen y Bryn, from its dedication to St. Michael. … Fynnon Waedog, “the bloody well;” and Llech yr Ochain, “the stone of lamentation.” … The parish is situated on the bay of Cardigan … A portion of the shore, called Traeth Saith … In a field not far from the church there is an erect stone, about five feet high, with an inscription which was read, by Mr. Llwyd, cor balenci iacit ordovs. Under the heap of stones near which it then stood some silver coins, and an urn containing ashes, were found.’",
    url=_LU2)
CITES[_LTR] = src(
    "Lewis, 1834, ‘Troedyraur’", "Lewis, 1834, ‘Troedyraur’", _LEWIS2 + ", ‘Troedyraur (Troed-yr-aur)’", *_LEWIS,
    "‘4 miles (N. N. E.) from Newcastle-Emlyn … The ancient name of this place was Llanvihangel Trev-Deyrn, and was derived from the dedication of its church to St. Michael, and from its having been the residence of some royal personage, perhaps a prince of Ceredigion. Its present name of Troedyraur, signifying “the foot of gold,” originated in an opinion that gold was formerly procured at the foot of the eminence on which the church is situated. … A tumulus in this parish, called Crug Mawr, was opened in the year 1829, under the direction of the Rev. Thomas Bowen, upon whose estate it is situated, and was found to contain two earthen vases, and two lachrymatories: one of the vases, soon after its exposure, crumbled to pieces; the other, together with the lachrymatories, was presented to the museum at Oxford.’",
    "‘4 miles (N. N. E.) from Newcastle-Emlyn … The ancient name of this place was Llanvihangel Trev-Deyrn, and was derived from the dedication of its church to St. Michael, and from its having been the residence of some royal personage, perhaps a prince of Ceredigion. Its present name of Troedyraur, signifying “the foot of gold,” originated in an opinion that gold was formerly procured at the foot of the eminence on which the church is situated. … A tumulus in this parish, called Crug Mawr, was opened in the year 1829, under the direction of the Rev. Thomas Bowen, upon whose estate it is situated, and was found to contain two earthen vases, and two lachrymatories: one of the vases, soon after its exposure, crumbled to pieces; the other, together with the lachrymatories, was presented to the museum at Oxford.’",
    url=_LU2)
CITES[_MPB] = src(
    "Meyrick, 1808, pp. 178–179", "Meyrick, 1808, tt. 178–179", _MEYT + ", pp. 178–179 (Penbryn)", *_MEY,
    "‘On another part of this farm was destroyed, about twenty years ago, a carnedd, and an earthen pot, containing ashes, found within. On the farm of Blaenhófnant, is a large carnedd; and there are two more not far off; all of these are about one mile and a half from that on Tyll coed, in the parish of Llangranog, and were formerly called the four graves. … In this parish, not far from the church, Mr. Llwydd took notice of a large rude stone, which once stood in a small heap of stones, close by which it then lay, which he read “Cor Balenci jacit Ordous” … the heap of stones he mentions were removed about two years ago, when some silver coins were found, and an urn containing ashes. The field in which this stone stands, (as it is now erect, measuring about five feet in height, two feet three inches broad at bottom, and about one foot four inches at top) is called Parc Carreg y lluniau, and is part of the estate of Dyffrin Burn, belonging to Mr. Jenkins. … There is a stone in this parish called Llêch yr ochan, near a well called Fynnon wedog, or “the bloody,” probably from some battle which happened near it.’",
    "‘On another part of this farm was destroyed, about twenty years ago, a carnedd, and an earthen pot, containing ashes, found within. On the farm of Blaenhófnant, is a large carnedd; and there are two more not far off; all of these are about one mile and a half from that on Tyll coed, in the parish of Llangranog, and were formerly called the four graves. … In this parish, not far from the church, Mr. Llwydd took notice of a large rude stone, which once stood in a small heap of stones, close by which it then lay, which he read “Cor Balenci jacit Ordous” … the heap of stones he mentions were removed about two years ago, when some silver coins were found, and an urn containing ashes. The field in which this stone stands, (as it is now erect, measuring about five feet in height, two feet three inches broad at bottom, and about one foot four inches at top) is called Parc Carreg y lluniau, and is part of the estate of Dyffrin Burn, belonging to Mr. Jenkins. … There is a stone in this parish called Llêch yr ochan, near a well called Fynnon wedog, or “the bloody,” probably from some battle which happened near it.’",
    url=_MEYU)
CITES[_MLB] = src(
    "Meyrick, 1808, pp. 290–291", "Meyrick, 1808, tt. 290–291", _MEYT + ", pp. 290–291 (Llanbadarn Trefeglwys)", *_MEY,
    "‘LLANBADARN TREVEGLWYS, Called also Llanbadarn vâch, in contradistinction to Llanbadarn vawr, in the upper part of the county, adjoins the parishes of Llanddewi Aberarth, and Llanychaëron, lying to the north-east of them. … The church is dedicated to St. Padern, or Paternus. … The church consists simply of a nave and chancel.’",
    "‘LLANBADARN TREVEGLWYS, Called also Llanbadarn vâch, in contradistinction to Llanbadarn vawr, in the upper part of the county, adjoins the parishes of Llanddewi Aberarth, and Llanychaëron, lying to the north-east of them. … The church is dedicated to St. Padern, or Paternus. … The church consists simply of a nave and chancel.’",
    url=_MEYU)
CITES[_MSF] = src(
    "Meyrick, 1808, pp. 295–298", "Meyrick, 1808, tt. 295–298", _MEYT + ", pp. 295–298 (Llansantfraid)", *_MEY,
    "‘This parish is delightfully situated on the sea-side, and consists chiefly of low land, so advantageous for barley, that when manured with the sea-weed mixed with dung, successive crops of that same corn have been raised on it for upwards of sixty years. … The church is dedicated to St. Fraid Leian, daughter of Cadwrthai, of Ireland. She is called by the English St. Bride … Leland, in his Itinerary, speaks of this church as follows: “There is a chirch caullid Llansanfride vii miles from Aberustwith upper to Cairdigan on the se side, and ther hath been great building.” … In this parish is the hamlet of Llanon, where are the remains of its ancient chapel, the architecture of which is in the pointed style. Its name has been given in consequence of its having been dedicated to St. Non.’",
    "‘This parish is delightfully situated on the sea-side, and consists chiefly of low land, so advantageous for barley, that when manured with the sea-weed mixed with dung, successive crops of that same corn have been raised on it for upwards of sixty years. … The church is dedicated to St. Fraid Leian, daughter of Cadwrthai, of Ireland. She is called by the English St. Bride … Leland, in his Itinerary, speaks of this church as follows: “There is a chirch caullid Llansanfride vii miles from Aberustwith upper to Cairdigan on the se side, and ther hath been great building.” … In this parish is the hamlet of Llanon, where are the remains of its ancient chapel, the architecture of which is in the pointed style. Its name has been given in consequence of its having been dedicated to St. Non.’",
    url=_MEYU)
CITES[_MGW] = src(
    "Meyrick, 1808, pp. 330–332", "Meyrick, 1808, tt. 330–332", _MEYT + ", pp. 330–332 (Llangwyryfon)", *_MEY,
    "The eleven thousand virgins and ‘the church of this parish was erected and dedicated to their memory, called Llany gwryfôn, or, “the Church of the Virgins.”’ ‘The church stands on an elevated spot on the southern bank of the river Wirrai, and consists simply of a nave.’ The inside was once divided by a carved screen, ‘similar to those in Llangeitho, and Llanbadarn Vawr; but this was taken down about twenty years ago.’ ‘In the church-yard is an ancient monumental stone, which now serves as a gate post, bearing the figure of a cross, much ornamented, but without any inscription. It is about five feet in height, and nearly two in breadth.’",
    "Yr un fil ar ddeg o forynion a ‘the church of this parish was erected and dedicated to their memory, called Llany gwryfôn, or, “the Church of the Virgins.”’ ‘The church stands on an elevated spot on the southern bank of the river Wirrai, and consists simply of a nave.’ Rhannwyd y tu mewn gynt gan sgrîn gerfiedig, ‘similar to those in Llangeitho, and Llanbadarn Vawr; but this was taken down about twenty years ago.’ ‘In the church-yard is an ancient monumental stone, which now serves as a gate post, bearing the figure of a cross, much ornamented, but without any inscription. It is about five feet in height, and nearly two in breadth.’",
    url=_MEYU)


# ---------- the page ----------
LONG["llech-gron-and-the-standing-stones-of-the-ceredigion-coast"] = _page([
    ("In the country between the hills of Ceredigion and the shore of Cardigan Bay, four standing-stone monuments of the Bronze Age are protected by law, and this page tells them together. In the north, inland from Llan-non, rises Llech Gron, a broad slab about 4 metres high, the tallest of the four. A short way to the east, by Llangwyryfon, a slim sandstone pillar stands on a ridge on a valley floor at Awelon. Far to the south, in the parish of Penbryn near the sea, the two Garreg stones stand in neighbouring fields. And in the valley of the Ceri at Rhydlewis, the two white quartz stones of Parc Pwdwr stand 45 metres apart.[[cite:" + _ALL + "]]",
     "Yn y wlad rhwng bryniau Ceredigion a glan Bae Ceredigion, mae pedair heneb o feini hirion o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Yn y gogledd, i mewn i’r tir o Lan-non, cwyd Llech Gron, llech lydan tua 4 metr o uchder, y dalaf o’r pedair. Ychydig i’r dwyrain, ger Llangwyryfon, saif colofn fain o dywodfaen ar grib ar lawr dyffryn yn Awelon. Ymhell i’r de, ym mhlwyf Penbryn ger y môr, saif dau faen y Garreg mewn caeau cyfagos. Ac yn nyffryn Ceri yn Rhydlewis, saif dau faen cwarts gwyn Parc Pwdwr 45 metr oddi wrth ei gilydd.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so their story is told here with the parishes round them: Llansantffraed with its barley fields and the chapel of St Non at Llan-non, Llangwyryfon and its church of the Virgins, Penbryn with its inscribed stone and its Stone of Lamentation, and Troedyraur, the foot of gold, as Samuel Rush Meyrick described them in 1808 and Samuel Lewis in 1834.[[cite:" + _ALL + "," + _MSF + "," + _LGW + "," + _MPB + "," + _LTR + "]]",
     "Mae cofnodion Cadw am y pedair yn fyr, felly adroddir eu hanes yma gyda’r plwyfi o’u cwmpas: Llansanffraid a’i chaeau haidd a chapel Santes Non yn Llan-non, Llangwyryfon a’i heglwys y Gwyryfon, Penbryn a’i maen arysgrifedig a’i Llech yr Ochain, a Throedyraur, troed yr aur, fel y’u disgrifiwyd gan Samuel Rush Meyrick yn 1808 a Samuel Lewis yn 1834.[[cite:" + _ALL + "," + _MSF + "," + _LGW + "," + _MPB + "," + _LTR + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments, two of them pairs of stones[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb gofrestredig o feini hirion, a dwy ohonynt yn barau o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Llech Gron, Llansantffraed (CD093); Awelon Standing Stone, 130m South of, Llangwyryfon (CD224); Garreg Standing Stones, Penbryn (CD220); Rhydlewis Standing Stone Pair (Parc Pwdwr), Troedyraur (CD217)[[cite:" + _ALL + "]]",
     "|| Henebion | Llech Gron, Llansanffraid (CD093); Maen Hir Awelon, 130m i’r De o, Llangwyryfon (CD224); Meini Hirion y Garreg, Penbryn (CD220); Pâr o Feini Hirion Rhydlewis (Parc Pwdwr), Troedyraur (CD217)[[cite:" + _ALL + "]]"),
    ("|| Where | Ceredigion: Llech Gron inland from Llan-non; Awelon by Llangwyryfon; the Garreg pair in Penbryn; the Parc Pwdwr pair at Rhydlewis in the valley of the Ceri[[cite:" + _ALL + "]]",
     "|| Lleoliad | Ceredigion: Llech Gron i mewn i’r tir o Lan-non; Awelon ger Llangwyryfon; pâr y Garreg ym Mhenbryn; pâr Parc Pwdwr yn Rhydlewis yn nyffryn Ceri[[cite:" + _ALL + "]]"),
    ("|| Date | Probably the Bronze Age, c. 2300–800 BC (all four records)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Yr Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (y pedwar cofnod)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Llech Gron, c. 4 m high, c. 3 m wide at its base[[cite:" + _LG + "]]",
     "|| Talaf | Llech Gron, tua 4 m o uchder, tua 3 m o led wrth ei bôn[[cite:" + _LG + "]]"),
    ("|| Stone | Llech Gron weathered and very tilted; Awelon of sandstone; the Parc Pwdwr pair of white quartz[[cite:" + _LG + "," + _AW + "," + _RH + "]]",
     "|| Maen | Llech Gron wedi hindreulio ac yn gogwyddo’n fawr; Awelon o dywodfaen; pâr Parc Pwdwr o gwarts gwyn[[cite:" + _LG + "," + _AW + "," + _RH + "]]"),
    ("|| On the 1961 list | Llech Gron, under Llanbadarn-Trefeglwys[[cite:" + _MOW + "]]",
     "|| Ar restr 1961 | Llech Gron, o dan Llanbadarn-Trefeglwys[[cite:" + _MOW + "]]"),

    ("## Where Does Llech Gron Stand?",
     "## Ble Mae Llech Gron yn Sefyll?"),
    ("Llech Gron stands inland from the coast of Cardigan Bay, 4.9 miles north-east of Llanerchaeron in the valley of the Aeron and 10.6 miles south of Aberystwyth Castle. Cadw names it under Llansantffraed; the old parish of that name lies on the sea, with the hamlet of Llan-non within it.[[cite:" + _LG + "," + _MSF + "]]",
     "Saif Llech Gron i mewn i’r tir o arfordir Bae Ceredigion, 4.9 milltir i’r gogledd-ddwyrain o Lanerchaeron yn nyffryn Aeron a 10.6 milltir i’r de o Gastell Aberystwyth. Mae Cadw yn ei henwi o dan Lansanffraid; mae’r hen blwyf o’r enw hwnnw ar lan y môr, a phentrefan Llan-non ynddo.[[cite:" + _LG + "," + _MSF + "]]"),
    ("Cadw records it as a stone about 4 metres high, about 3 metres wide at its base and about 1.3 metres thick, with two flattish wide faces and irregular sides. It is weathered and very tilted. A low mound of stones lies around its base, and Cadw notes that this may reflect field clearance during ploughing: that is, stones cleared from the field as it was ploughed may have been heaped at its foot. Cadw dates it probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _LG + "]]",
     "Mae Cadw yn ei chofnodi’n faen tua 4 metr o uchder, tua 3 metr o led wrth ei bôn a thua 1.3 metr o drwch, â dau wyneb llydan gweddol wastad ac ochrau afreolaidd. Mae wedi hindreulio ac yn gogwyddo’n fawr. Gorwedd twmpath isel o gerrig o amgylch ei bôn, ac mae Cadw yn nodi y gall hyn adlewyrchu clirio caeau wrth aredig: hynny yw, efallai i gerrig a gliriwyd o’r cae wrth ei aredig gael eu pentyrru wrth ei throed. Mae Cadw yn ei dyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _LG + "]]"),
    ("Four metres is about 13 feet, so Llech Gron stands more than twice the height of any other stone on this page. Its breadth of 3 metres at the base makes it a wide stone as well as a tall one, a broad slab rather than a pillar.[[cite:" + _ALL + "]]",
     "Mae pedwar metr tua 13 troedfedd, felly mae Llech Gron yn fwy na dwywaith uchder unrhyw faen arall ar y dudalen hon. Gyda’i lled o 3 metr wrth y bôn mae’n faen llydan yn ogystal ag yn faen tal, llech lydan yn hytrach na cholofn.[[cite:" + _ALL + "]]"),

    ("## What Does Llech Gron Mean?",
     "## Beth yw Ystyr Llech Gron?"),
    ("Llech is a feminine noun in Cymraeg (Welsh), from a root meaning ‘broad and flat’: a flat stone, a slab, a slate. Crwn is the word for round, and after a feminine noun it takes its feminine form cron, softened to gron. So Llech Gron is ‘the round slab’. The first word of the name suits the stone Cadw describes, with its two flattish wide faces.[[cite:" + _GLL + "," + _GCR + "," + _LG + "]]",
     "Enw benywaidd yn Gymraeg yw llech, o wreiddyn yn golygu ‘llydan a gwastad’: carreg wastad, llechfaen, llechen. Crwn yw’r gair am rywbeth ar lun cylch, ac ar ôl enw benywaidd daw’n cron, wedi’i dreiglo’n gron. Felly Llech Gron yw ‘y llech gron’. Mae gair cyntaf yr enw yn gweddu i’r maen y mae Cadw yn ei ddisgrifio, â’i ddau wyneb llydan gweddol wastad.[[cite:" + _GLL + "," + _GCR + "," + _LG + "]]"),

    ("## On the List of 1961",
     "## Ar Restr 1961"),
    ("Llech Gron was already under the protection of the law by 1960. The Ministry of Works published in 1961 a List of Ancient Monuments in England and Wales, with every monument that was listed and remained under the protection of the Acts on 31 December 1960. Under Cardiganshire, among the burial mounds and megalithic monuments, it names ‘Llanbadarn-Trefeglwys, Llech Gron’.[[cite:" + _MOW + "]]",
     "Roedd Llech Gron eisoes dan warchodaeth y gyfraith erbyn 1960. Cyhoeddodd y Weinyddiaeth Gwaith yn 1961 Restr o Henebion Hynafol yng Nghymru a Lloegr, gyda phob heneb a oedd ar y rhestr ac yn dal dan warchodaeth y Deddfau ar 31 Rhagfyr 1960. O dan Sir Aberteifi, ymhlith y twmpathau claddu a’r henebion megalithig, mae’n enwi ‘Llanbadarn-Trefeglwys, Llech Gron’.[[cite:" + _MOW + "]]"),
    ("The preface of that list sets out what the protection meant. When a monument was included, the owner and occupier were required by the Acts not to demolish, remove, repair, alter or add to it without giving three months’ notice to the Ministry of Works. The same Cardiganshire list names the inscribed stone of Dyffryn-bern in Penbryn, which is told below, and the camp of Castell Nadolig in the same parish.[[cite:" + _MOW + "]]",
     "Mae rhagair y rhestr honno’n egluro beth oedd ystyr y warchodaeth. Pan gynhwysid heneb, roedd y Deddfau’n mynnu nad oedd y perchennog na’r deiliad i’w dymchwel, ei symud, ei thrwsio, ei newid nac ychwanegu ati heb roi tri mis o rybudd i’r Weinyddiaeth Gwaith. Mae’r un rhestr ar gyfer Sir Aberteifi yn enwi maen arysgrifedig Dyffryn-bern ym Mhenbryn, a adroddir isod, a gwersyll Castell Nadolig yn yr un plwyf.[[cite:" + _MOW + "]]"),

    ("## Llansantffraed and the Chapel of St Non",
     "## Llansanffraid a Chapel Santes Non"),
    ("Below Llech Gron, the parish of Llansantffraed runs down to the sea. Meyrick wrote in 1808 that it was ‘delightfully situated on the sea-side’ and consisted chiefly of low land so good for barley that, manured with sea-weed mixed with dung, it had carried crops of that same corn for upwards of sixty years. Lewis wrote in 1834 that the village stood on the road from Cardigan to Aberystwyth and that the parish was ‘noted for its abundant produce of barley’.[[cite:" + _MSF + "," + _LSF + "]]",
     "Islaw Llech Gron, mae plwyf Llansanffraid yn rhedeg i lawr at y môr. Ysgrifennodd Meyrick yn 1808 ei fod mewn lle hyfryd ar lan y môr a’i fod yn dir isel gan mwyaf, mor dda i haidd nes iddo, wedi’i wrteithio â gwymon yn gymysg â thail, ddwyn cnydau o’r un ŷd am dros drigain mlynedd. Ysgrifennodd Lewis yn 1834 fod y pentref ar y ffordd o Aberteifi i Aberystwyth a bod y plwyf yn nodedig am ei gnwd helaeth o haidd.[[cite:" + _MSF + "," + _LSF + "]]"),
    ("The church is dedicated to Ffraid, whom the English call Bride; Meyrick gives her as St Fraid Leian, daughter of Cadwrthai, of Ireland, and Lewis wrote that the church stood near the shore of Cardigan Bay. Meyrick also quoted John Leland’s Itinerary on the place: ‘There is a chirch caullid Llansanfride vii miles from Aberustwith upper to Cairdigan on the se side, and ther hath been great building.’[[cite:" + _MSF + "," + _LSF + "]]",
     "Mae’r eglwys wedi’i chysegru i Ffraid, a elwir gan y Saeson yn Bride; mae Meyrick yn ei rhoi’n Ffraid Leian, merch Cadwrthai o Iwerddon, ac ysgrifennodd Lewis fod yr eglwys yn sefyll ger glan Bae Ceredigion. Dyfynnodd Meyrick hefyd Itinerary John Leland am y lle. Yn ei eiriau ef, roedd eglwys o’r enw Llansanffraid saith milltir o Aberystwyth ar y ffordd i Aberteifi ar lan y môr, a bu yno adeiladu mawr.[[cite:" + _MSF + "," + _LSF + "]]"),
    ("In the same parish is Llan-non. Meyrick wrote that the hamlet kept the remains of its ancient chapel, in the pointed style, and that its name came from its dedication to St Non. The shore below Llan-non had its own place in the wars of the princes: J. E. Lloyd records that Llywelyn ap Gruffudd was at Llanbadarn on 4 December 1256 and met Maredudd on the 6th at Morfa Mawr near Llan-non, a grange of Strata Florida.[[cite:" + _MSF + "," + _LLV2 + "]]",
     "Yn yr un plwyf mae Llan-non. Ysgrifennodd Meyrick fod y pentrefan yn cadw olion ei hen gapel, yn yr arddull bigfwaog, a bod ei enw’n dod o’i gysegru i Santes Non. Roedd i’r glannau islaw Llan-non eu lle yn rhyfeloedd y tywysogion: mae J. E. Lloyd yn cofnodi bod Llywelyn ap Gruffudd yn Llanbadarn ar 4 Rhagfyr 1256 a’i fod wedi cwrdd â Maredudd ar y 6ed ym Morfa Mawr ger Llan-non, maenor i Ystrad Fflur.[[cite:" + _MSF + "," + _LLV2 + "]]"),
    ("The other parish named for Llech Gron, on the list of 1961, is Llanbadarn Trefeglwys. Meyrick wrote that it was called also Llanbadarn Fach, the little Llanbadarn, to tell it from Llanbadarn Fawr in the north of the county, and that it lay to the north-east of Llanddewi Aberarth and Llanychaeron. Its church is dedicated to St Padarn, and in Meyrick’s day it was a church of nave and chancel only.[[cite:" + _MLB + "]]",
     "Y plwyf arall a enwir ar gyfer Llech Gron, ar restr 1961, yw Llanbadarn Trefeglwys. Ysgrifennodd Meyrick y’i gelwid hefyd yn Llanbadarn Fach, i’w gwahaniaethu oddi wrth Lanbadarn Fawr yng ngogledd y sir, a’i bod yn gorwedd i’r gogledd-ddwyrain o Landdewi Aberarth a Llanychaeron. Mae ei heglwys wedi’i chysegru i Sant Padarn, ac yn nydd Meyrick eglwys o gorff a changell yn unig oedd hi.[[cite:" + _MLB + "]]"),

    ("## Awelon by Llangwyryfon",
     "## Awelon ger Llangwyryfon"),
    ("The Awelon stone stands 3.7 miles east-north-east of Llech Gron and 9.7 miles south of Aberystwyth Castle. Cadw records it as an earthfast stone set into the top of a natural ridge-like mound on the valley floor of a tributary that flows into the Afon Ddu. It is made of sandstone, 1.2 metres high, 0.57 metres wide and only 0.23 metres deep, and is aligned north-north-east to south-south-west. Packing stones are visible around its base, and Cadw dates it probably to the Bronze Age.[[cite:" + _AW + "]]",
     "Saif maen Awelon 3.7 milltir i’r dwyrain-gogledd-ddwyrain o Llech Gron a 9.7 milltir i’r de o Gastell Aberystwyth. Mae Cadw yn ei gofnodi’n faen â’i fôn yn y ddaear wedi’i osod ar ben twmpath naturiol tebyg i grib ar lawr dyffryn isafon sy’n llifo i Afon Ddu. Tywodfaen yw, 1.2 metr o uchder, 0.57 metr o led a dim ond 0.23 metr o drwch, ac mae’n gorwedd o’r gogledd-gogledd-ddwyrain i’r de-de-orllewin. Gwelir cerrig cynnal o amgylch ei fôn, ac mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _AW + "]]"),
    ("Where Llech Gron is a broad slab, Awelon is a thin blade of stone, less than a quarter of a metre deep. The packing stones round its foot are the stones wedged in when it was raised to hold it upright, and they are still in place.[[cite:" + _LG + "," + _AW + "]]",
     "Lle mae Llech Gron yn llech lydan, mae Awelon yn llafn tenau o faen, llai na chwarter metr o drwch. Y cerrig cynnal o amgylch ei droed yw’r cerrig a wthiwyd i’w le pan godwyd ef i’w ddal yn unionsyth, ac maent yno o hyd.[[cite:" + _LG + "," + _AW + "]]"),
    ("Cadw names the stone under Llangwyryfon. Lewis wrote that the name of the parish signifies ‘the church of the Virgins’, from the dedication of its church to St Ursula and the eleven thousand virgins, and that the parish lies on the southern bank of the Wyre. Meyrick told the story behind the name: the maidens sent to Brittany in the days of Maxen Wledig, and the church of this parish ‘erected and dedicated to their memory, called Llany gwryfôn, or, “the Church of the Virgins.”’[[cite:" + _AW + "," + _LGW + "," + _MGW + "]]",
     "Mae Cadw yn enwi’r maen o dan Langwyryfon. Ysgrifennodd Lewis fod enw’r plwyf yn golygu ‘eglwys y Gwyryfon’, o gysegru ei heglwys i Santes Wrswla a’r un fil ar ddeg o forynion, a bod y plwyf ar lan ddeheuol afon Wyre. Adroddodd Meyrick y stori y tu ôl i’r enw: y morynion a anfonwyd i Lydaw yn nyddiau Macsen Wledig, ac eglwys y plwyf hwn a godwyd ac a gysegrwyd er cof amdanynt, a elwid Llany gwryfôn, sef ‘Eglwys y Gwyryfon’.[[cite:" + _AW + "," + _LGW + "," + _MGW + "]]"),
    ("The church stands high on the south bank of the river. Lewis wrote that, from its height, the churchyard ‘commands a fine view of the river and the surrounding country’. Both writers recorded another old stone there: an ancient monumental stone in the churchyard, carved with the figure of a cross, much ornamented, without any inscription, which served as a gatepost. Meyrick measured it at about five feet high and nearly two broad. Lewis also recorded in the parish the remains of an ancient entrenchment of a curving form.[[cite:" + _LGW + "," + _MGW + "]]",
     "Saif yr eglwys yn uchel ar lan ddeheuol yr afon. Ysgrifennodd Lewis fod y fynwent, o’i huchder, yn rhoi golygfa braf o’r afon a’r wlad o’i chwmpas. Cofnododd y ddau awdur hen faen arall yno: hen faen coffa yn y fynwent, wedi’i gerfio â llun croes, yn addurnedig iawn, heb arysgrif, a oedd yn bostyn llidiart. Mesurodd Meyrick ef yn tua phum troedfedd o uchder a bron i ddwy o led. Cofnododd Lewis hefyd yn y plwyf olion hen wrthglawdd ar ffurf grom.[[cite:" + _LGW + "," + _MGW + "]]"),

    ("## The Garreg Stones of Penbryn",
     "## Meini’r Garreg ym Mhenbryn"),
    ("16.4 miles west-south-west of Llech Gron, in the parish of Penbryn on the coast of Cardigan Bay, stand the two Garreg stones. Cadw records them as a pair about 300 metres apart, on a line running north-north-west to south-south-east, in neighbouring fields of pasture on a gentle slope that faces north-west.[[cite:" + _GA + "]]",
     "16.4 milltir i’r gorllewin-de-orllewin o Llech Gron, ym mhlwyf Penbryn ar arfordir Bae Ceredigion, saif dau faen y Garreg. Mae Cadw yn eu cofnodi’n bâr tua 300 metr oddi wrth ei gilydd, ar linell o’r gogledd-gogledd-orllewin i’r de-de-ddwyrain, mewn caeau porfa cyfagos ar lethr dyner sy’n wynebu’r gogledd-orllewin.[[cite:" + _GA + "]]"),
    ("The southern stone, Cadw’s Item A, is the taller: 1.65 metres high, 1.15 metres wide and 0.75 metres deep. The northern stone, Item B, is 1.2 metres high but 1.3 metres wide and 1.25 metres deep, a block nearly as thick as it is broad. Both are aligned north-east to south-west, and Cadw dates the pair probably to the Bronze Age, c. 2300–800 BC. Garreg is carreg, ‘stone’, in its softened form.[[cite:" + _GA + "," + _GCA + "]]",
     "Y maen deheuol, Eitem A Cadw, yw’r talaf: 1.65 metr o uchder, 1.15 metr o led a 0.75 metr o drwch. Mae’r maen gogleddol, Eitem B, yn 1.2 metr o uchder ond yn 1.3 metr o led a 1.25 metr o drwch, bloc bron mor drwchus ag y mae’n llydan. Mae’r ddau’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin, ac mae Cadw yn dyddio’r pâr i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Garreg yw carreg wedi’i threiglo.[[cite:" + _GA + "," + _GCA + "]]"),
    ("Lewis wrote that Penbryn takes its name, ‘the Head of the Hill’, from the church on the summit of an abrupt hill near the sea, and that it was also called Llanfihangel Pen y Bryn, from its dedication to St Michael. The parish lies on the bay of Cardigan, and its shore includes Traeth Saith.[[cite:" + _LPB + "]]",
     "Ysgrifennodd Lewis fod Penbryn yn cael ei enw, ‘pen y bryn’, o’r eglwys ar gopa bryn serth ger y môr, a’i fod hefyd yn cael ei alw’n Llanfihangel Pen y Bryn, o’i gysegru i Sant Mihangel. Mae’r plwyf ar Fae Ceredigion, ac mae Traeth Saith ar ei lan.[[cite:" + _LPB + "]]"),

    ("## The Stone of Corbalengus",
     "## Carreg Corbalengus"),
    ("Penbryn keeps another standing stone, raised long after the Bronze Age, with words on it. Meyrick wrote that Edward Lhuyd had noticed, not far from the church, a large rude stone which once stood in a small heap of stones, and read it ‘Cor Balenci jacit Ordous’. The reading accepted today is CORBALENGI IACIT ORDOVS: Corbalengus lies here, one of the Ordovices.[[cite:" + _MPB + "," + _CORB + "]]",
     "Mae Penbryn yn cadw maen hir arall, a godwyd ymhell ar ôl yr Oes Efydd, a geiriau arno. Ysgrifennodd Meyrick fod Edward Lhuyd wedi sylwi, heb fod ymhell o’r eglwys, ar faen garw mawr a safai unwaith mewn twmpath bach o gerrig, a’i ddarllen yn ‘Cor Balenci jacit Ordous’. Y darlleniad a dderbynnir heddiw yw CORBALENGI IACIT ORDOVS: yma y gorwedd Corbalengus, un o’r Ordoficiaid.[[cite:" + _MPB + "," + _CORB + "]]"),
    ("Meyrick wrote that the heap of stones had been removed about two years before his book, when some silver coins were found, and an urn containing ashes. In his day the stone stood erect, about five feet high, two feet three inches broad at the bottom and about one foot four inches at the top, in a field called Parc Carreg y Lluniau, part of the estate of Dyffryn Bern. Lewis repeated the account in 1834, and the Ministry of Works list of 1961 names it as the Dyffryn-bern inscribed stone.[[cite:" + _MPB + "," + _LPB + "," + _MOW + "]]",
     "Ysgrifennodd Meyrick fod y twmpath cerrig wedi’i symud tua dwy flynedd cyn ei lyfr, pan gafwyd rhai darnau arian, ac wrn yn cynnwys lludw. Yn ei ddydd ef safai’r maen yn unionsyth, tua phum troedfedd o uchder, dwy droedfedd tair modfedd o led wrth y gwaelod a thua troedfedd pedair modfedd wrth y brig, mewn cae o’r enw Parc Carreg y Lluniau, rhan o ystad Dyffryn Bern. Ailadroddodd Lewis yr hanes yn 1834, ac mae rhestr y Weinyddiaeth Gwaith yn 1961 yn ei enwi’n faen arysgrifedig Dyffryn-bern.[[cite:" + _MPB + "," + _LPB + "," + _MOW + "]]"),
    ("J. E. Lloyd, describing the land of Ceredig in his History of Wales, named Penbryn on the coast with its standing stone of Corbalengus.[[cite:" + _LLC8 + "]]",
     "Wrth ddisgrifio gwlad Ceredig yn ei History of Wales, enwodd J. E. Lloyd Benbryn ar yr arfordir a’i maen hir Corbalengus.[[cite:" + _LLC8 + "]]"),

    ("## Llech yr Ochain and the Four Graves",
     "## Llech yr Ochain a’r Pedwar Bedd"),
    ("Penbryn had a stone with a sorrowful name as well. Meyrick wrote: ‘There is a stone in this parish called Llêch yr ochan, near a well called Fynnon wedog, or “the bloody,” probably from some battle which happened near it.’ The battle is his guess. Lewis gave the names as Fynnon Waedog, ‘the bloody well’, and Llech yr Ochain, ‘the stone of lamentation’. Neither writer places it more closely than the well, and neither ties it to the Garreg stones.[[cite:" + _MPB + "," + _LPB + "," + _GA + "]]",
     "Roedd gan Benbryn faen ag enw trist hefyd. Ysgrifennodd Meyrick fod maen yn y plwyf o’r enw Llêch yr ochan, ger ffynnon o’r enw Fynnon wedog, ‘y waedlyd’, o ryw frwydr a fu gerllaw yn ôl pob tebyg. Ei ddyfaliad ef yw’r frwydr. Rhoddodd Lewis yr enwau’n Fynnon Waedog, ‘y ffynnon waedlyd’, a Llech yr Ochain, ‘llech y galar’. Nid yw’r naill awdur na’r llall yn ei leoli’n fanylach na’r ffynnon, ac nid yw’r naill na’r llall yn ei gysylltu â meini’r Garreg.[[cite:" + _MPB + "," + _LPB + "," + _GA + "]]"),
    ("Meyrick also recorded the cairns of the parish. A carnedd had been destroyed about twenty years before he wrote, and an earthen pot containing ashes was found inside it. On the farm of Blaenhoffnant was a large carnedd, with two more not far off, and all of them, about a mile and a half from the one on Tyllcoed in the parish of Llangrannog, ‘were formerly called the four graves’.[[cite:" + _MPB + "]]",
     "Cofnododd Meyrick hefyd garneddau’r plwyf. Dinistriwyd carnedd tua ugain mlynedd cyn iddo ysgrifennu, a chafwyd llestr pridd yn cynnwys lludw ynddi. Ar fferm Blaenhoffnant roedd carnedd fawr, a dwy arall heb fod ymhell, a gelwid y cyfan, tua milltir a hanner o’r un ar Dyllcoed ym mhlwyf Llangrannog, yn ‘y pedwar bedd’ gynt.[[cite:" + _MPB + "]]"),
    ("Penbryn has its place in later Welsh history too. Griffith Jones, who went on to found the Welsh schools of Llanddowror, which stayed three months in one place to teach the Welsh Bible, was curate of Penbryn early in his ministry. The novelist Allen Raine was married at Penbryn church on 10 April 1872, and she and her husband were both buried in Penbryn churchyard.[[cite:" + _GJ + "," + _AR + "]]",
     "Mae lle i Benbryn yn hanes diweddarach Cymru hefyd. Bu Griffith Jones, a aeth ymlaen i sefydlu ysgolion Cymraeg Llanddowror, a arhosai dri mis mewn un lle i ddysgu’r Beibl Cymraeg, yn gurad Penbryn yn gynnar yn ei weinidogaeth. Priodwyd y nofelydd Allen Raine yn eglwys Penbryn ar 10 Ebrill 1872, a chladdwyd hi a’i gŵr ill dau ym mynwent Penbryn.[[cite:" + _GJ + "," + _AR + "]]"),

    ("## Parc Pwdwr at Rhydlewis",
     "## Parc Pwdwr yn Rhydlewis"),
    ("The fourth monument lies inland, 4.3 miles south-east of the Garreg stones and 4.8 miles north-north-east of Newcastle Emlyn Castle. Cadw calls it the Rhydlewis Standing Stone Pair, also known as the Parc Pwdwr standing stones, in the community of Troedyraur: a pair of white quartz stones within undulating enclosed pasture on the valley floor of the Afon Ceri. Parc is a field, an enclosed piece of land.[[cite:" + _RH + "," + _GPA + "]]",
     "Mae’r bedwaredd heneb yn y tir, 4.3 milltir i’r de-ddwyrain o feini’r Garreg a 4.8 milltir i’r gogledd-gogledd-ddwyrain o Gastell Newydd Emlyn. Mae Cadw yn ei galw’n Bâr o Feini Hirion Rhydlewis, a elwir hefyd yn feini hirion Parc Pwdwr, yng nghymuned Troedyraur: pâr o feini cwarts gwyn mewn porfa gaeedig donnog ar lawr dyffryn Afon Ceri. Ystyr parc yw cae, darn o dir wedi’i gau.[[cite:" + _RH + "," + _GPA + "]]"),
    ("The two stones are about 45 metres apart and run roughly east to west. The eastern stone, Item A, is 1.11 metres high, 0.65 metres wide and 0.35 metres deep, and leans slightly to the west. The western stone, Item B, stands at the corner of the field where two field boundaries meet. It has been used as a gatepost in the past, and it is the taller of the two: 1.4 metres high, 0.6 metres wide and 0.5 metres deep. Cadw dates the pair probably to the Bronze Age.[[cite:" + _RH + "]]",
     "Mae’r ddau faen tua 45 metr oddi wrth ei gilydd ac yn rhedeg yn fras o’r dwyrain i’r gorllewin. Mae’r maen dwyreiniol, Eitem A, yn 1.11 metr o uchder, 0.65 metr o led a 0.35 metr o drwch, ac yn gwyro ychydig tua’r gorllewin. Saif y maen gorllewinol, Eitem B, yng nghornel y cae lle mae dwy ffin cae yn cwrdd. Fe’i defnyddiwyd yn bostyn llidiart yn y gorffennol, a dyma’r talaf o’r ddau: 1.4 metr o uchder, 0.6 metr o led a 0.5 metr o drwch. Mae Cadw yn dyddio’r pâr i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _RH + "]]"),
    ("White quartz sets these two apart from the other stones on this page. Gwyn in Cymraeg is the colour of snow or milk, white and shining, and the quartz of Parc Pwdwr is white in Cadw’s own words. Parc Pwdwr is not the only old stone of these parishes to have served as a gatepost: the cross-carved stone in Llangwyryfon churchyard was a gatepost in the days of Meyrick and Lewis.[[cite:" + _RH + "," + _GGW + "," + _LGW + "," + _MGW + "]]",
     "Mae cwarts gwyn yn gwahaniaethu’r ddau hyn oddi wrth y meini eraill ar y dudalen hon. Gwyn yn Gymraeg yw lliw eira neu laeth, can a disglair, ac mae cwarts Parc Pwdwr yn wyn yng ngeiriau Cadw ei hun. Nid Parc Pwdwr yw’r unig hen faen yn y plwyfi hyn a fu’n bostyn llidiart: roedd y maen â chroes arno ym mynwent Llangwyryfon yn bostyn llidiart yn nyddiau Meyrick a Lewis.[[cite:" + _RH + "," + _GGW + "," + _LGW + "," + _MGW + "]]"),

    ("## Troedyraur, the Foot of Gold",
     "## Troedyraur, Troed yr Aur"),
    ("Lewis wrote that the old name of Troedyraur was Llanfihangel Trefdeyrn, from its church of St Michael and from its having been the residence of some royal personage, ‘perhaps a prince of Ceredigion’. Its present name, ‘the foot of gold’, came from the belief that gold was once found at the foot of the hill on which the church stands.[[cite:" + _LTR + "]]",
     "Ysgrifennodd Lewis mai hen enw Troedyraur oedd Llanfihangel Trefdeyrn, o’i heglwys i Sant Mihangel ac o fod yno breswylfa rhyw berson brenhinol, tywysog Ceredigion efallai yn ei eiriau ef. Daeth ei henw presennol, ‘troed yr aur’, o’r gred y cafwyd aur gynt wrth droed y bryn y saif yr eglwys arno.[[cite:" + _LTR + "]]"),
    ("The parish had its own burial mound. Lewis wrote that a tumulus called Crug Mawr was opened in 1829 under the direction of the Rev. Thomas Bowen, on whose estate it lay, and was found to contain two earthen vases and two small vessels, which he called lachrymatories. One of the vases crumbled to pieces soon after it was uncovered; the other, with the two small vessels, was presented to the museum at Oxford.[[cite:" + _LTR + "]]",
     "Roedd gan y plwyf ei grug claddu ei hun. Ysgrifennodd Lewis fod crug o’r enw Crug Mawr wedi’i agor yn 1829 dan gyfarwyddyd y Parch. Thomas Bowen, yr oedd ar ei ystad, a’i fod yn cynnwys dau lestr pridd a dau lestr bach, a alwodd ef yn lachrymatories. Malodd un o’r llestri pridd yn ddarnau yn fuan wedi’i ddatguddio; rhoddwyd y llall, gyda’r ddau lestr bach, i’r amgueddfa yn Rhydychen.[[cite:" + _LTR + "]]"),
    ("Rhydlewis gave Wales a writer as well. Caradoc Evans spent most of his childhood at Lanlas, Rhydlewis, where he went to the board school before he was apprenticed to the drapery trade.[[cite:" + _CE + "]]",
     "Rhoddodd Rhydlewis awdur i Gymru hefyd. Treuliodd Caradoc Evans y rhan fwyaf o’i blentyndod yn Lanlas, Rhydlewis, lle’r aeth i’r ysgol fwrdd cyn ei brentisio i’r fasnach ddillad.[[cite:" + _CE + "]]"),

    ("## The Bronze Age in Ceredigion",
     "## Yr Oes Efydd yng Ngheredigion"),
    ("All four records give the same date: probably the Bronze Age, c. 2300–800 BC. Each stands on different ground. Llech Gron stands inland from Llan-non; Awelon on a natural ridge on a valley floor; the Garreg pair on a gentle slope; Parc Pwdwr on the floor of the valley of the Ceri.[[cite:" + _ALL + "]]",
     "Mae’r pedwar cofnod yn rhoi’r un dyddiad: yr Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Saif pob un ar dir gwahanol. Saif Llech Gron i mewn yn y tir o Lan-non; Awelon ar grib naturiol ar lawr dyffryn; pâr y Garreg ar lethr dyner; Parc Pwdwr ar lawr dyffryn Ceri.[[cite:" + _ALL + "]]"),
    ("Two of the four are pairs, and the two pairs are set very differently: the Garreg stones about 300 metres apart, the Parc Pwdwr stones only about 45. None of the four records tells of a dig or a find. North of them, the stones of north Ceredigion, Buwch a’r Llo above all, 16.0 miles north-east of Llech Gron, are told on their own page.[[cite:" + _GA + "," + _RH + "]]",
     "Mae dwy o’r pedair yn barau, ac mae’r ddau bâr wedi’u gosod yn wahanol iawn: meini’r Garreg tua 300 metr oddi wrth ei gilydd, meini Parc Pwdwr dim ond tua 45. Nid yw’r un o’r pedwar cofnod yn sôn am gloddio nac am ddim a gafwyd. I’r gogledd ohonynt, adroddir meini gogledd Ceredigion, Buwch a’r Llo yn bennaf, 16.0 milltir i’r gogledd-ddwyrain o Llech Gron, ar eu tudalen eu hunain.[[cite:" + _GA + "," + _RH + "]]"),

    ("## Four Stones Between the Hills and the Sea",
     "## Pedwar Maen rhwng y Bryniau a’r Môr"),
    ("From Llech Gron inland from Llan-non to the white quartz pair of Parc Pwdwr in the valley of the Ceri, the four monuments of this page cover the country of Ceredigion from the Wyre to the valley of the Ceri. Llech Gron, the round slab, rises 4 metres, the tallest of them; Awelon is a thin blade of sandstone still held by its packing stones; the Garreg pair stand 300 metres apart near the sea at Penbryn; and Parc Pwdwr keeps one stone that has served as a gatepost.[[cite:" + _ALL + "]]",
     "O Llech Gron i mewn i’r tir o Lan-non i bâr cwarts gwyn Parc Pwdwr yn nyffryn Ceri, mae pedair heneb y dudalen hon yn rhychwantu gwlad Ceredigion o afon Wyre hyd at ddyffryn Ceri. Cwyd Llech Gron, y llech gron, 4 metr, y dalaf ohonynt; llafn tenau o dywodfaen yw Awelon, wedi’i ddal o hyd gan ei gerrig cynnal; saif pâr y Garreg 300 metr oddi wrth ei gilydd ger y môr ym Mhenbryn; ac mae Parc Pwdwr yn cadw un maen a fu’n bostyn llidiart.[[cite:" + _ALL + "]]"),
    ("Round them the parishes have kept the marks of every age since: the chapel of St Non at Llan-non and the grange of Morfa Mawr, the church of the Virgins at Llangwyryfon with its cross-carved stone, the stone of Corbalengus and the Stone of Lamentation at Penbryn, and the burial mound of Crug Mawr at Troedyraur. Through all of it the stones raised in the Bronze Age have kept their places in the fields of Ceredigion, and today the law protects every one of them as a monument of Wales.[[cite:" + _ALL + "," + _MSF + "," + _LLV2 + "," + _LGW + "," + _MPB + "," + _LTR + "]]",
     "O’u cwmpas mae’r plwyfi wedi cadw olion pob oes ers hynny: capel Santes Non yn Llan-non a maenor Morfa Mawr, eglwys y Gwyryfon yn Llangwyryfon a’i maen â chroes arno, carreg Corbalengus a Llech yr Ochain ym Mhenbryn, a chrug claddu Crug Mawr yn Nhroedyraur. Drwy’r cyfan mae’r meini a godwyd yn yr Oes Efydd wedi cadw eu lle yng nghaeau Ceredigion, a heddiw mae’r gyfraith yn gwarchod pob un ohonynt yn heneb o Gymru.[[cite:" + _ALL + "," + _MSF + "," + _LLV2 + "," + _LGW + "," + _MPB + "," + _LTR + "]]"),

    ("-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo and the Standing Stones of North Ceredigion",
     "-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo a Meini Hirion Gogledd Ceredigion"),
    ("-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | The Standing Stones of Tregaron and the Ceredigion Uplands",
     "-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | Meini Hirion Tregaron a Bryniau Ceredigion"),
    ("-> place-stone-circles-of-the-ceredigion-hills.html | Stone Circles of the Ceredigion Hills",
     "-> place-stone-circles-of-the-ceredigion-hills.html | Cylchoedd Cerrig Bryniau Ceredigion"),
    ("-> place-cantref-uwch-aeron.html | The Cantref of Uwch Aeron",
     "-> place-cantref-uwch-aeron.html | Cantref Uwch Aeron"),
    ("-> place-cantref-is-aeron.html | The Cantref of Is Aeron",
     "-> place-cantref-is-aeron.html | Cantref Is Aeron"),
    ("-> person-non.html | St Non",
     "-> person-non.html | Santes Non"),
    ("-> person-ffraid.html | Saint Ffraid",
     "-> person-ffraid.html | Santes Ffraid"),
    ("-> person-ursula.html | Saint Ursula and the Virgins",
     "-> person-ursula.html | Santes Wrswla a’r Gwyryfon"),
    ("-> person-griffith-jones.html | Griffith Jones of Llanddowror",
     "-> person-griffith-jones.html | Griffith Jones, Llanddowror"),
    ("-> person-allen-raine.html | Allen Raine, Novelist of Tresaith",
     "-> person-allen-raine.html | Allen Raine, Nofelydd Tre-saith"),
    ("-> person-caradoc-evans.html | Caradoc Evans of Rhydlewis",
     "-> person-caradoc-evans.html | Caradoc Evans, Rhydlewis"),
    ("-> place-llanerchaeron.html | Llanerchaeron",
     "-> place-llanerchaeron.html | Llanerchaeron"),
    ("-> place-newcastle-emlyn-castle.html | Newcastle Emlyn Castle",
     "-> place-newcastle-emlyn-castle.html | Castell Newydd Emlyn"),
    ("-> story-inscribed.html | The Early Inscribed Stones of Wales",
     "-> story-inscribed.html | Meini Arysgrifedig Cynnar Cymru"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("llech-gron-and-the-standing-stones-of-the-ceredigion-coast", "Llech Gron and the Standing Stones of the Ceredigion Coast", "Llech Gron a Meini Hirion Arfordir Ceredigion", "ancient", 52.26243, -4.13712,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing-stone sites of the Ceredigion coast country: Llech Gron inland from Llan-non, Awelon by Llangwyryfon, the Garreg pair in Penbryn and the white quartz pair of Parc Pwdwr at Rhydlewis.",
     "Pedwar safle meini hirion o’r Oes Efydd yng ngwlad arfordir Ceredigion: Llech Gron i mewn i’r tir o Lan-non, Awelon ger Llangwyryfon, pâr y Garreg ym Mhenbryn a phâr cwarts gwyn Parc Pwdwr yn Rhydlewis."),
]

PHOTOS = {
 'llech-gron-and-the-standing-stones-of-the-ceredigion-coast': ('Llech Gron Standing Stone - geograph.org.uk - 6740183.jpg', 'Llech Gron, the tilted four-metre stone near Llansantffraed', 'Llech Gron, y maen pedwar metr gogwyddol ger Llansanffraid', 'Sandy Gerrard, CC BY-SA 2.0'),
}
