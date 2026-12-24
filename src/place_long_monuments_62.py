"""The fuller place pages, monuments of Wales, batch 30, part 62 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled standing-stone monuments in the community of
Cilycwm, in the upper Tywi valley north of Llandovery, Carmarthenshire: Berrisbrook Standing Stones (CM182), Maen Bach
Standing Stone (CM300), Mynydd Mallaen Standing Stone (CM301), Troedrhiwhir Standing Stone (CM353) and Ty Newydd
Standing Stone (CM292). Page id "standing-stones-of-cilycwm-and-mynydd-mallaen", pinned at Maen Bach.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night30.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Kilycwm (Cil y Cwm)',
and vol. 2, 'Mallaen' (the two circular carneddau on the southern ridge of Mynydd Mallaen). The RCAHMW Carmarthenshire
Inventory (1917) is not on the Internet Archive and was not used. Reused keys: m09-cadw-gelli (Gelli Burial Chamber)
and m09-lewis-llanfair (Llanfair-ar-y-bryn) from file 09; cf-cm-lloyd1, cf-cm-lloyd2 and cf-cm-brut from the Cantref
Mawr page (the commote of Mallaen, the share-out at Aberdyfi in 1216); tb10-dwb-rhysapm (the Dictionary of Welsh
Biography on Rhys ap Maredudd and the woods of Mallaen); and the Geiriadur Prifysgol Cymru keys m16-gpc-maen,
m28-gpc-rhiw, m35-gpc-hir, m40-gpc-ty, m14-gpc-carnedd and m16-gpc-nant. New GPC entries (troed, bach, newydd) were
read on geiriadur.ac.uk.
Care taken: Cadw's "probably" stays for every date; no alignment or purpose is claimed beyond Cadw's words ("a line of
prehistoric cairns and standing stones which cross the Mynydd Mallaen from north-west to south-east" is Cadw's line
for Maen Bach, and only that record carries it). Lewis's two carneddau are given as his, not tied to any scheduled
monument. No dig, finder or find is claimed; none is recorded in the five Cadw texts.
Distances from lat/lon (Cadw: Berrisbrook 52.02230,-3.87248; Maen Bach 52.08939,-3.85396; Mynydd Mallaen 52.08630,
-3.84667; Troedrhiwhir 52.10964,-3.81936; Ty Newydd 52.09891,-3.78708; Gelli Burial Chamber 52.09718,-3.79653;
Llandovery Castle 51.995,-3.799 from the site's battle list): Maen Bach to Mynydd Mallaen 0.4 mile SE; Maen Bach to
Troedrhiwhir 2.0 miles NE; Troedrhiwhir to Ty Newydd 1.6 miles ESE; Ty Newydd to Gelli 0.4 mile WSW; Berrisbrook to
Maen Bach 4.7 miles N; Berrisbrook to Llandovery Castle 3.7 miles ESE; Maen Bach to Llandovery Castle 6.9 miles SSE;
Ty Newydd to Llandovery Castle 7.2 miles S; Troedrhiwhir to Llandovery Castle 8.0 miles S.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m62-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_GPCBY = ("Geiriadur Prifysgol Cymru, University of Wales", "Geiriadur Prifysgol Cymru, Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_BE = "m62-cadw-berrisbrook"
_MB = "m62-cadw-maenbach"
_MM = "m62-cadw-mallaen"
_TR = "m62-cadw-troedrhiwhir"
_TN = "m62-cadw-tynewydd"
_LK = "m62-lewis-kilycwm"
_LM = "m62-lewis-mallaen"
_GTR = "m62-gpc-troed"
_GBA = "m62-gpc-bach"
_GNE = "m62-gpc-newydd"
_GEL = "m09-cadw-gelli"
_LLF = "m09-lewis-llanfair"
_LL1 = "cf-cm-lloyd1"
_LL2 = "cf-cm-lloyd2"
_BRUT = "cf-cm-brut"
_DRM = "tb10-dwb-rhysapm"
_GMA = "m16-gpc-maen"
_GRH = "m28-gpc-rhiw"
_GHI = "m35-gpc-hir"
_GTY = "m40-gpc-ty"
_GCA = "m14-gpc-carnedd"
_GNA = "m16-gpc-nant"
_ALL = _BE + "," + _MB + "," + _MM + "," + _TR + "," + _TN
_HILL = _MB + "," + _MM + "," + _TR + "," + _TN


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BE] = src(
    "Cadw: CM182", "Cadw: CM182", "Berrisbrook Standing Stones, Cilycwm, scheduled monument CM182", *_CADW,
    "Cadw’s description: the remains of a pair of standing stones, which probably date to the Bronze Age (c. 2300–800 BC). The north-eastern stone measures 2.0 m high, 1 m wide and 0.8 m deep and is in use as a gatepost; the south-western stone, c. 70 m from the other, measures 2 m high, tapering towards the top, and is 1.6 m long and 1 m deep. Of national importance for what it can add to knowledge of prehistoric burial and ritual practices.",
    "Disgrifiad Cadw: gweddillion pâr o feini hirion, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen gogledd-ddwyreiniol yn 2.0 m o uchder, 1 m o led a 0.8 m o ddyfnder, ac fe’i defnyddir yn bost llidiart; mae’r maen de-orllewinol, tua 70 m o’r llall, yn 2 m o uchder, yn meinhau tua’r brig, ac yn 1.6 m o hyd ac 1 m o ddyfnder. O bwys cenedlaethol am y gall ychwanegu at wybodaeth am arferion claddu a defodau cynhanes.",
    url=_AM + "128138-berrisbrook-standing-stones-cilycwm")
CITES[_MB] = src(
    "Cadw: CM300", "Cadw: CM300", "Maen Bach Standing Stone, Cilycwm, scheduled monument CM300", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and is one of the most prominent features of a line of prehistoric cairns and standing stones which cross the Mynydd Mallaen from north-west to south-east. Of national importance for what it can add to knowledge of prehistoric burial and ritual practices.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ac un o nodweddion amlycaf rhes o garneddau a meini hirion cynhanesyddol sy’n croesi Mynydd Mallaen o’r gogledd-orllewin i’r de-ddwyrain. O bwys cenedlaethol am y gall ychwanegu at wybodaeth am arferion claddu a defodau cynhanes.",
    url=_AM + "130402-maen-bach-standing-stone-cilycwm")
CITES[_MM] = src(
    "Cadw: CM301", "Cadw: CM301", "Mynydd Mallaen Standing Stone, Cilycwm, scheduled monument CM301", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). Of national importance for what it can add to knowledge of prehistoric burial and ritual practices.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). O bwys cenedlaethol am y gall ychwanegu at wybodaeth am arferion claddu a defodau cynhanes.",
    url=_AM + "130619-mynydd-mallaen-standing-stone-cilycwm")
CITES[_TR] = src(
    "Cadw: CM353", "Cadw: CM353", "Troedrhiwhir Standing Stone, Cilycwm, scheduled monument CM353", *_CADW,
    "Cadw’s description: a fine standing stone, probably dating to the Bronze Age (c. 2300–800 BC), situated within sheepfolds in open moorland on Troedrhiwhir Mountain, above the confluence of the Nant Melyn and the Gwenfrwdd. It measures 2 m in height, 1.3 m in thickness from north-east to south-west by 0.3 m in width; it is overlooked by higher ground immediately to the north-west. Well preserved; of national importance for what it can add to knowledge of prehistoric ritual practices.",
    "Disgrifiad Cadw: maen hir gwych, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), o fewn corlannau defaid ar rostir agored ar Fynydd Troedrhiwhir, uwchben cymer Nant Melyn a’r Gwenfrwdd. Mae’n 2 m o uchder, 1.3 m o drwch o’r gogledd-ddwyrain i’r de-orllewin a 0.3 m o led; mae tir uwch yn edrych drosto yn union i’r gogledd-orllewin. Mewn cyflwr da; o bwys cenedlaethol am y gall ychwanegu at wybodaeth am ddefodau cynhanes.",
    url=_AM + "131879-troedrhiwhir-standing-stone-cilycwm")
CITES[_TN] = src(
    "Cadw: CM292", "Cadw: CM292", "Ty Newydd Standing Stone, Cilycwm, scheduled monument CM292", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC), set within a small stone cairn 3 m in diameter which survives to a height of 0.3 m at its highest point. The stone measures 3.2 m by 0.7 m and stands to a height of 2.6 m above ground level. Of national importance for what it can add to knowledge of prehistoric burial and ritual practices.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), wedi’i osod o fewn carnedd fach o gerrig 3 m ar draws sy’n goroesi hyd at 0.3 m o uchder yn ei man uchaf. Mae’r maen yn 3.2 m wrth 0.7 m ac yn sefyll 2.6 m uwchben lefel y ddaear. O bwys cenedlaethol am y gall ychwanegu at wybodaeth am arferion claddu a defodau cynhanes.",
    url=_AM + "131962-ty-newydd-standing-stone-cilycwm")
CITES[_LK] = src(
    "Lewis, 1834, ‘Kilycwm’", "Lewis, 1834, ‘Kilycwm’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Kilycwm (Cil y Cwm)’", *_LEWBY,
    "‘A parish in the higher division of the hundred of Cayo, county of Carmarthen, South Wales, 4 miles (N. N. W.) from Llandovery, comprising the Upper and Lower hamlets, and containing 1637 inhabitants, of which number, 924 are in the Upper, and 713 in the Lower, hamlet. This parish, which is intersected by the river Towey, extends for nearly ten miles in length, and is in some parts five miles in breadth, being for the most part enclosed. Copper and lead ores abound within its limits, and mines of both were formerly worked to a considerable extent, but they are not now in operation.’ ‘The church is dedicated to St. Michael. There are three places of worship for Baptists, and one for Calvinistic Methodists.’ Rowland Pryse left £5 a year for a charity school.",
    "Yn ôl Lewis, plwyf yn rhan uchaf cantref Caeo, Sir Gaerfyrddin, bedair milltir i’r gogledd-gogledd-orllewin o Lanymddyfri, yn cynnwys y drefgordd Uchaf a’r drefgordd Isaf, ag 1,637 o drigolion, 924 yn yr Uchaf a 713 yn yr Isaf. Mae afon Tywi yn ei groesi; mae bron i ddeng milltir o hyd ac mewn mannau bum milltir o led, a’r rhan fwyaf ohono wedi’i gau. Mae mwynau copr a phlwm yn helaeth o fewn ei ffiniau, a gweithid mwyngloddiau o’r ddau i raddau helaeth gynt, ond nid ydynt ar waith bellach. Mae’r eglwys wedi’i chysegru i Fihangel Sant; mae tri chapel gan y Bedyddwyr ac un gan y Methodistiaid Calfinaidd. Gadawodd Rowland Pryse £5 y flwyddyn at ysgol elusennol.",
    url=_IA + "topographicaldic11lewi")
CITES[_LM] = src(
    "Lewis, 1834, ‘Mallaen’", "Lewis, 1834, ‘Mallaen’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Mallaen’", *_LEWBY,
    "‘MALLAEN, a hamlet partly in the parish of Cayo, and partly in that of Kilycwm, higher division of the hundred of Cayo, county of Carmarthen, South Wales’, north-west by north of Llandovery. ‘The population is included in the return for the respective parishes. It forms a part of the lofty and barren mountain called Mynydd Mallaen, on the border of Cardiganshire, on the southern ridge of which are two circular carneddau.’",
    "Yn ôl Lewis, trefgordd yn rhannol ym mhlwyf Caeo ac yn rhannol ym mhlwyf Cil-y-cwm, yn rhan uchaf cantref Caeo, Sir Gaerfyrddin, i’r gogledd-orllewin wrth ogledd o Lanymddyfri. Cyfrifir ei phoblogaeth gyda’r plwyfi hynny. Mae’n rhan o’r mynydd uchel a diffaith a elwir Mynydd Mallaen, ar ffin Sir Aberteifi, ac ar ei esgair ddeheuol mae dwy garnedd gron.",
    url=_IA + "topographicaldic12lewi")
CITES[_GTR] = src(
    "Geiriadur Prifysgol Cymru: troed", "Geiriadur Prifysgol Cymru: troed",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘troed’", *_GPCBY,
    "troed, plural traed: the foot of a person or animal; and ‘Godre (grisiau, mynydd, &c.), gwaelod, bôn …: foot (of stairs, mountain, &c.), bottom, base’; in 1753 TR: ‘the foot of a hill, of a pillar, or of any thing’.",
    "troed, lluosog traed: rhan isaf coes person neu anifail; a ‘Godre (grisiau, mynydd, &c.), gwaelod, bôn …: foot (of stairs, mountain, &c.), bottom, base’; yn 1753 TR: ‘the foot of a hill, of a pillar, or of any thing’.",
    url=_GPCU + "101616", lang="cy")
CITES[_GBA] = src(
    "Geiriadur Prifysgol Cymru: bach", "Geiriadur Prifysgol Cymru: bach",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘bach’ (1)", *_GPCBY,
    "bach, adjective: ‘Bychan, o faint llai na’r cyffredin …: small, little, short’.",
    "bach, ansoddair: ‘Bychan, o faint llai na’r cyffredin …: small, little, short’.",
    url=_GPCU + "12725", lang="cy")
CITES[_GNE] = src(
    "Geiriadur Prifysgol Cymru: newydd", "Geiriadur Prifysgol Cymru: newydd",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘newydd’", *_GPCBY,
    "newydd, adjective: not there before, recent, newly found, made or devised: ‘new’.",
    "newydd, ansoddair: ‘Heb fod o’r blaen, diweddar, wedi ei ddarganfod, wedi ei wneud, neu wedi ei ddyfeisio yn ddiweddar’.",
    url=_GPCU + "79335", lang="cy")


LONG["standing-stones-of-cilycwm-and-mynydd-mallaen"] = _page([
    ("North of Llandovery the River Tywi runs through the parish of Cilycwm. On the hills of this parish, and on Mynydd Mallaen above it, stand five scheduled standing-stone monuments of the Bronze Age: Maen Bach and the Mynydd Mallaen stone on the mountain itself, the slab of Troedrhiwhir among its sheepfolds, the tall stone of Ty Newydd in its little cairn, and the pair at Berrisbrook to the south.[[cite:" + _ALL + "," + _LK + "]]",
     "I’r gogledd o Lanymddyfri mae afon Tywi yn rhedeg trwy blwyf Cil-y-cwm. Ar fryniau’r plwyf hwn, ac ar Fynydd Mallaen uwch ei ben, saif pum heneb gofrestredig o feini hirion o’r Oes Efydd: Maen Bach a maen Mynydd Mallaen ar y mynydd ei hun, slab Troedrhiwhir ymhlith ei gorlannau, maen tal Tŷ Newydd yn ei garnedd fach, a’r pâr ym Merrisbrook i’r de.[[cite:" + _ALL + "," + _LK + "]]"),
    ("This page tells the five together, from the mountain down to the valley. Their Cadw records are short, so their story is told here with the country round them: the line of cairns and stones that Cadw traces across Mynydd Mallaen, the two cairns that Samuel Lewis set down on its southern ridge in 1834, the parish of Cilycwm as he described it, and the commote of Mallaen in the age of the princes.[[cite:" + _ALL + "," + _LK + "," + _LM + "," + _LL2 + "]]",
     "Mae’r dudalen hon yn adrodd hanes y pump gyda’i gilydd, o’r mynydd i lawr i’r cwm. Mae cofnodion Cadw amdanynt yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: y rhes o garneddau a meini y mae Cadw yn ei holrhain ar draws Mynydd Mallaen, y ddwy garnedd a gofnododd Samuel Lewis ar ei esgair ddeheuol yn 1834, plwyf Cil-y-cwm fel y’i disgrifiodd ef, a chwmwd Mallaen yn oes y tywysogion.[[cite:" + _ALL + "," + _LK + "," + _LM + "," + _LL2 + "]]"),
    ("|| Kind | Standing stones: two single stones on Mynydd Mallaen, a slab in sheepfolds, a stone in a small cairn, and a pair[[cite:" + _ALL + "]]",
     "|| Math | Meini hirion: dau faen unigol ar Fynydd Mallaen, slab mewn corlannau, maen mewn carnedd fach, a phâr[[cite:" + _ALL + "]]"),
    ("|| Monuments | Berrisbrook Standing Stones (CM182); Maen Bach Standing Stone (CM300); Mynydd Mallaen Standing Stone (CM301); Troedrhiwhir Standing Stone (CM353); Ty Newydd Standing Stone (CM292)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Berrisbrook (CM182); Maen Hir Maen Bach (CM300); Maen Hir Mynydd Mallaen (CM301); Maen Hir Troedrhiwhir (CM353); Maen Hir Tŷ Newydd (CM292)[[cite:" + _ALL + "]]"),
    ("|| Where | Cilycwm, in the upper Tywi valley north of Llandovery, Carmarthenshire, and on Mynydd Mallaen[[cite:" + _ALL + "," + _LK + "]]",
     "|| Ble | Cil-y-cwm, yng nghwm uchaf Tywi i’r gogledd o Lanymddyfri, Sir Gaerfyrddin, ac ar Fynydd Mallaen[[cite:" + _ALL + "," + _LK + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Ty Newydd, 2.6 metres above the ground[[cite:" + _TN + "]]",
     "|| Talaf | Tŷ Newydd, 2.6 metr uwchben y ddaear[[cite:" + _TN + "]]"),
    ("|| Recorded | Cadw scheduled monument records; the parish and the mountain by Samuel Lewis (1834)[[cite:" + _ALL + "," + _LK + "," + _LM + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; y plwyf a’r mynydd gan Samuel Lewis (1834)[[cite:" + _ALL + "," + _LK + "," + _LM + "]]"),

    ("## Where Are the Standing Stones of Cilycwm?",
     "## Ble Mae Meini Hirion Cil-y-cwm?"),
    ("Four of the five stand close together in the north of the parish. Maen Bach, the pin of this page, is on Mynydd Mallaen, and the Mynydd Mallaen stone is 0.4 mile to its south-east. Troedrhiwhir is 2.0 miles north-east of Maen Bach, and Ty Newydd is 1.6 miles east-south-east of Troedrhiwhir. The fifth monument, the pair at Berrisbrook, lies apart to the south, 4.7 miles south of Maen Bach and 3.7 miles west-north-west of Llandovery Castle.[[cite:" + _ALL + "]]",
     "Mae pedwar o’r pump yn sefyll yn agos at ei gilydd yng ngogledd y plwyf. Mae Maen Bach, pin y dudalen hon, ar Fynydd Mallaen, ac mae maen Mynydd Mallaen 0.4 milltir i’r de-ddwyrain ohono. Mae Troedrhiwhir 2.0 filltir i’r gogledd-ddwyrain o Faen Bach, ac mae Tŷ Newydd 1.6 milltir i’r dwyrain-de-ddwyrain o Droedrhiwhir. Mae’r bumed heneb, y pâr ym Merrisbrook, ar wahân i’r de, 4.7 milltir i’r de o Faen Bach a 3.7 milltir i’r gorllewin-gogledd-orllewin o Gastell Llanymddyfri.[[cite:" + _ALL + "]]"),
    ("From Llandovery Castle, Maen Bach is 6.9 miles to the north-north-west, Ty Newydd 7.2 miles to the north, and Troedrhiwhir, the farthest, 8.0 miles to the north. All five are scheduled under the name of Cilycwm.[[cite:" + _ALL + "]]",
     "O Gastell Llanymddyfri, mae Maen Bach 6.9 milltir i’r gogledd-gogledd-orllewin, Tŷ Newydd 7.2 milltir i’r gogledd, a Throedrhiwhir, y pellaf, 8.0 milltir i’r gogledd. Mae’r pump wedi’u cofrestru dan enw Cil-y-cwm.[[cite:" + _ALL + "]]"),
    ("Samuel Lewis described the parish in 1834. ‘This parish,’ he wrote, ‘which is intersected by the river Towey, extends for nearly ten miles in length, and is in some parts five miles in breadth, being for the most part enclosed.’ He placed it four miles north-north-west of Llandovery, in the higher division of the hundred of Cayo, with 1,637 people in its Upper and Lower hamlets: 924 in the Upper and 713 in the Lower.[[cite:" + _LK + "]]",
     "Disgrifiodd Samuel Lewis y plwyf yn 1834. Yn ei eiriau ef, mae afon Tywi yn croesi’r plwyf, sy’n ymestyn am bron i ddeng milltir o hyd ac sydd mewn mannau bum milltir o led, a’r rhan fwyaf ohono wedi’i gau. Gosododd ef bedair milltir i’r gogledd-gogledd-orllewin o Lanymddyfri, yn rhan uchaf cantref Caeo, ag 1,637 o bobl yn ei drefgordd Uchaf a’i drefgordd Isaf: 924 yn yr Uchaf a 713 yn yr Isaf.[[cite:" + _LK + "]]"),
    ("The name of the parish carries the Cymraeg (Welsh) word cwm, which the University of Wales dictionary gives as ‘a deep narrow valley, coom, glen, dale’. Its church, Lewis recorded, was dedicated to St Michael.[[cite:m14-gpc-cwm," + _LK + "]]",
     "Mae enw’r plwyf yn cynnwys y gair Cymraeg cwm, a rydd Geiriadur Prifysgol Cymru fel ‘Dyffryn cul a dwfn ac ochrau serth iddo, glyn’. Roedd ei eglwys, yn ôl Lewis, wedi’i chysegru i Fihangel Sant.[[cite:m14-gpc-cwm," + _LK + "]]"),

    ("## What Is the Line of Stones on Mynydd Mallaen?",
     "## Beth Yw’r Rhes o Feini ar Fynydd Mallaen?"),
    ("Cadw’s record for Maen Bach gives the widest view of the group. The stone, it says, ‘is one of the most prominent features of a line of prehistoric cairns and standing stones which cross the Mynydd Mallaen from north-west to south-east.’ Maen Bach is therefore not a lone marker. It stands in a row of monuments, stones and cairns together, laid across the mountain.[[cite:" + _MB + "]]",
     "Cofnod Cadw ar gyfer Maen Bach sy’n rhoi’r olwg ehangaf ar y grŵp. Yn ôl Cadw, mae’r maen yn un o nodweddion amlycaf rhes o garneddau a meini hirion cynhanesyddol sy’n croesi Mynydd Mallaen o’r gogledd-orllewin i’r de-ddwyrain. Nid nod unig yw Maen Bach felly. Saif mewn rhes o henebion, meini a charneddau gyda’i gilydd, wedi’u gosod ar draws y mynydd.[[cite:" + _MB + "]]"),
    ("!! mon-mynydd-mallaen-stone", "!! mon-mynydd-mallaen-stone"),
    ("The Mynydd Mallaen stone stands 0.4 mile to the south-east of Maen Bach, the same direction as the line that Cadw describes. Cadw’s record for it is the shortest of the five: the remains of a standing stone, which probably dates to the Bronze Age, c. 2300–800 BC.[[cite:" + _MM + "," + _MB + "]]",
     "Saif maen Mynydd Mallaen 0.4 milltir i’r de-ddwyrain o Faen Bach, i’r un cyfeiriad â’r rhes a ddisgrifia Cadw. Ei gofnod ef yw’r byrraf o’r pump: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _MM + "," + _MB + "]]"),
    ("Long before Cadw, Samuel Lewis had written of the mountain. Under the hamlet of Mallaen, which lay partly in the parish of Cayo and partly in Cilycwm, he set down: ‘It forms a part of the lofty and barren mountain called Mynydd Mallaen, on the border of Cardiganshire, on the southern ridge of which are two circular carneddau.’[[cite:" + _LM + "]]",
     "Ymhell cyn Cadw, roedd Samuel Lewis wedi ysgrifennu am y mynydd. Dan drefgordd Mallaen, a oedd yn rhannol ym mhlwyf Caeo ac yn rhannol yng Nghil-y-cwm, nododd fod y drefgordd yn rhan o’r mynydd uchel a diffaith a elwir Mynydd Mallaen, ar ffin Sir Aberteifi, a bod dwy garnedd gron ar ei esgair ddeheuol.[[cite:" + _LM + "]]"),
    ("Lewis used the Cymraeg word carnedd, plural carneddau. The University of Wales dictionary explains it as a heap or mound of rough stones, raised as a grave in the age before Christianity: ‘cairn, tumulus, mound, heap, pile’. Lewis named no standing stone on the mountain, and he gave no closer place for his two cairns than the southern ridge; they are his record, told here in his words.[[cite:" + _GCA + "," + _LM + "]]",
     "Defnyddiodd Lewis y gair Cymraeg carnedd, lluosog carneddau. Mae Geiriadur Prifysgol Cymru yn ei egluro fel pentwr neu domen o gerrig garw, wedi’i godi’n feddrod yn y cyfnod cyn Cristnogaeth: ‘Pentwr, tomen, crug o gerrig garw’. Nid enwodd Lewis yr un maen hir ar y mynydd, ac ni roddodd le manylach i’w ddwy garnedd na’r esgair ddeheuol; ei gofnod ef ydynt, a adroddir yma yn ei eiriau ef.[[cite:" + _GCA + "," + _LM + "]]"),

    ("## Why Is It Called Maen Bach?",
     "## Pam y’i Gelwir yn Maen Bach?"),
    ("The name is two plain Cymraeg words. Maen is a stone, plural meini, and the dictionary gives maen hir as the long-stone or standing stone, the ‘maeni hirion’ that Thomas Pennant wrote of in his Tours. Bach is ‘small, little, short’. Maen Bach is the little stone.[[cite:" + _GMA + "," + _GBA + "]]",
     "Dau air Cymraeg plaen yw’r enw. Carreg yw maen, lluosog meini, ac mae’r geiriadur yn rhoi maen hir am garreg ar ei sefyll, y ‘maeni hirion’ yr ysgrifennodd Thomas Pennant amdanynt yn ei Tours. Ystyr bach yw ‘Bychan, o faint llai na’r cyffredin’. Maen Bach yw’r garreg fechan.[[cite:" + _GMA + "," + _GBA + "]]"),
    ("Cadw gives no measurements for Maen Bach, and so none are given here. Its record says only that it is one of the most prominent features of the line across the mountain, and the name and the record stand side by side: a stone called little by the people who named it, and a stone that Cadw counts among the most prominent of the row.[[cite:" + _MB + "]]",
     "Nid yw Cadw yn rhoi mesuriadau ar gyfer Maen Bach, ac felly ni roddir dim yma. Dywed ei gofnod yn unig ei fod yn un o nodweddion amlycaf y rhes ar draws y mynydd, ac mae’r enw a’r cofnod yn sefyll ochr yn ochr: maen a alwyd yn fach gan y bobl a’i henwodd, a maen y mae Cadw yn ei gyfrif ymhlith amlycaf y rhes.[[cite:" + _MB + "]]"),

    ("## What Is the Troedrhiwhir Stone?",
     "## Beth Yw Maen Troedrhiwhir?"),
    ("Two miles north-east of Maen Bach, Cadw records ‘a fine standing stone’ on Troedrhiwhir Mountain. It stands ‘within sheepfolds in open moorland’, above the place where the Nant Melyn meets the Gwenfrwdd, and it is ‘overlooked by higher ground immediately to the NW’. Cadw calls it well preserved.[[cite:" + _TR + "]]",
     "Ddwy filltir i’r gogledd-ddwyrain o Faen Bach, mae Cadw yn cofnodi maen hir gwych ar Fynydd Troedrhiwhir. Saif o fewn corlannau defaid ar rostir agored, uwchben y man lle mae Nant Melyn yn cwrdd â’r Gwenfrwdd, ac mae tir uwch yn edrych drosto yn union i’r gogledd-orllewin. Dywed Cadw ei fod mewn cyflwr da.[[cite:" + _TR + "]]"),
    ("!! mon-troedrhiwhir-stone", "!! mon-troedrhiwhir-stone"),
    ("Its shape is that of a slab. The stone is 2 metres high and 1.3 metres thick from north-east to south-west, but only 0.3 metres wide. Seen along its length it is a broad face of stone; seen end on it is a narrow blade.[[cite:" + _TR + "]]",
     "Slab yw ei siâp. Mae’r maen yn 2 fetr o uchder ac 1.3 metr o drwch o’r gogledd-ddwyrain i’r de-orllewin, ond dim ond 0.3 metr o led. O’i weld ar ei hyd mae’n wyneb llydan o garreg; o’i weld o’r pen mae’n llafn cul.[[cite:" + _TR + "]]"),
    ("The name of the mountain is a description of its ground. Troed is a foot, and the dictionary gives it also as the foot of a mountain, ‘the foot of a hill, of a pillar, or of any thing’. Rhiw is a ‘(steep) gradient or slope … hill(side)’, and hir is ‘long, tall, lengthy, extensive’. Troedrhiwhir is the foot of the long slope.[[cite:" + _GTR + "," + _GRH + "," + _GHI + "]]",
     "Mae enw’r mynydd yn disgrifio ei dir. Troed yw rhan isaf y goes, ac mae’r geiriadur yn ei roi hefyd am odre mynydd: ‘Godre (grisiau, mynydd, &c.), gwaelod, bôn’. Rhiw yw ‘Llethr (serth), allt, tyle, (ochr) bryn’, a hir yw ‘long, tall, lengthy, extensive’. Troedrhiwhir yw troed y llethr hir.[[cite:" + _GTR + "," + _GRH + "," + _GHI + "]]"),
    ("The two streams that meet below it carry names of the same kind. A nant is a stream or brook, and in place names a valley. The Gwenfrwdd and the Nant Melyn join below the stone, and Cadw places it above their meeting.[[cite:" + _GNA + "," + _TR + "]]",
     "Mae enwau o’r un math ar y ddwy nant sy’n cwrdd islaw iddo. Afon fechan neu ffrwd yw nant, ac mewn enwau lleoedd cwm. Mae’r Gwenfrwdd a Nant Melyn yn uno islaw’r maen, ac mae Cadw yn ei osod uwchben eu cymer.[[cite:" + _GNA + "," + _TR + "]]"),

    ("## What Stands at Ty Newydd?",
     "## Beth Sy’n Sefyll yn Nhŷ Newydd?"),
    ("The tallest of the five is at Ty Newydd, 1.6 miles east-south-east of Troedrhiwhir. Cadw measures the stone at 3.2 metres by 0.7 metres, and it stands 2.6 metres above the ground.[[cite:" + _TN + "]]",
     "Mae’r talaf o’r pump yn Nhŷ Newydd, 1.6 milltir i’r dwyrain-de-ddwyrain o Droedrhiwhir. Mae Cadw yn mesur y maen yn 3.2 metr wrth 0.7 metr, ac mae’n sefyll 2.6 metr uwchben y ddaear.[[cite:" + _TN + "]]"),
    ("It does not stand alone on bare ground. Cadw records that it ‘is set within a small stone cairn measuring 3m in diameter which survives to a height of 0.3m at its highest point.’ Here the two kinds of monument that Cadw names on Mynydd Mallaen, the cairn and the standing stone, are joined in one place: a tall stone rising from its own low ring of piled stones.[[cite:" + _TN + "," + _MB + "]]",
     "Nid yw’n sefyll ar ei ben ei hun ar dir moel. Mae Cadw yn cofnodi ei fod wedi’i osod o fewn carnedd fach o gerrig 3 metr ar draws, sy’n goroesi hyd at 0.3 metr o uchder yn ei man uchaf. Yma mae’r ddau fath o heneb a enwa Cadw ar Fynydd Mallaen, y garnedd a’r maen hir, wedi’u huno mewn un lle: maen tal yn codi o’i gylch isel ei hun o gerrig wedi’u pentyrru.[[cite:" + _TN + "," + _MB + "]]"),
    ("The name is a farm name. Tŷ is ‘house, home’ and common in farm and place names, and newydd is ‘new’, not there before. Ty Newydd is the new house, a name far younger than the Bronze Age stone that stands there.[[cite:" + _GTY + "," + _GNE + "," + _TN + "]]",
     "Enw fferm yw’r enw. Tŷ yw adeilad i fyw ynddo, ac mae’n gyffredin mewn enwau ffermydd a lleoedd, a newydd yw heb fod o’r blaen. Tŷ Newydd yw’r tŷ newydd, enw llawer iau na’r maen o’r Oes Efydd sy’n sefyll yno.[[cite:" + _GTY + "," + _GNE + "," + _TN + "]]"),
    ("Only 0.4 mile to the west-south-west of the Ty Newydd stone is an older kind of monument, the Gelli Burial Chamber in Llanfair-ar-y-bryn. Cadw records it as a chambered round cairn of the Neolithic or Bronze Age, c. 4200–800 BC, ‘on the edge of a scarp forming the edge of the flood plain of the Towy’: a kidney-shaped stony mound 8 metres by 10, with a chamber about 3 metres long and 1.8 metres wide, three of its upright stones still in place, and two capstones lying on the mound. Its story is told on the page of the ancient monuments of Llandovery and Llangadog.[[cite:" + _GEL + "," + _TN + "]]",
     "Dim ond 0.4 milltir i’r gorllewin-de-orllewin o faen Tŷ Newydd mae heneb o fath hŷn, Siambr Gladdu’r Gelli yn Llanfair-ar-y-bryn. Mae Cadw yn ei chofnodi fel carnedd gron siambr o’r Oes Neolithig neu’r Oes Efydd, tua 4200–800 CC, ar ymyl llethr serth sy’n ffurfio ymyl gorlifdir Tywi: twmpath caregog siâp aren 8 metr wrth 10, â siambr tua 3 metr o hyd ac 1.8 metr o led, tri o’i meini unionsyth yn dal yn eu lle, a dau faen capan yn gorwedd ar y twmpath. Adroddir ei hanes ar dudalen henebion hynafol Llanymddyfri a Llangadog.[[cite:" + _GEL + "," + _TN + "]]"),

    ("## What Are the Berrisbrook Stones?",
     "## Beth Yw Meini Berrisbrook?"),
    ("The fifth monument is a pair. At Berrisbrook, 3.7 miles west-north-west of Llandovery Castle, Cadw records ‘the remains of a pair of standing stones’, about 70 metres apart. The two are of the same height, 2 metres each, and differ in shape.[[cite:" + _BE + "]]",
     "Pâr yw’r bumed heneb. Ym Merrisbrook, 3.7 milltir i’r gorllewin-gogledd-orllewin o Gastell Llanymddyfri, mae Cadw yn cofnodi gweddillion pâr o feini hirion, tua 70 metr ar wahân. Mae’r ddau o’r un uchder, 2 fetr yr un, ac yn wahanol eu siâp.[[cite:" + _BE + "]]"),
    ("The north-eastern stone measures 2.0 metres high, 1 metre wide and 0.8 metres deep, and it is in use as a gatepost. The south-western stone is 2 metres high and tapers towards the top; it is 1.6 metres long and 1 metre deep.[[cite:" + _BE + "]]",
     "Mae’r maen gogledd-ddwyreiniol yn 2.0 fetr o uchder, 1 metr o led a 0.8 metr o ddyfnder, ac fe’i defnyddir yn bost llidiart. Mae’r maen de-orllewinol yn 2 fetr o uchder ac yn meinhau tua’r brig; mae’n 1.6 metr o hyd ac 1 metr o ddyfnder.[[cite:" + _BE + "]]"),
    ("The north-eastern stone now does the work of a gatepost, yet with its partner 70 metres away it is scheduled by Cadw as a monument that probably dates to the Bronze Age.[[cite:" + _BE + "]]",
     "Mae’r maen gogledd-ddwyreiniol bellach yn gwneud gwaith postyn llidiart, ond gyda’i bartner 70 metr i ffwrdd fe’i cofrestrwyd gan Cadw yn heneb o’r Oes Efydd yn ôl pob tebyg.[[cite:" + _BE + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates all five monuments the same way: each probably dates to the Bronze Age, c. 2300–800 BC. Where Cadw gives heights, the Ty Newydd stone is the tallest at 2.6 metres, and the Troedrhiwhir slab and both Berrisbrook stones stand 2 metres high. They were raised by the people of the Bronze Age, who set them up on Mynydd Mallaen, on Troedrhiwhir Mountain above the meeting of the streams, and at Ty Newydd and Berrisbrook.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pum heneb yn yr un ffordd: pob un o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Lle mae Cadw yn rhoi uchder, maen Tŷ Newydd yw’r talaf, yn 2.6 metr, ac mae slab Troedrhiwhir a dau faen Berrisbrook yn 2 fetr o uchder. Fe’u codwyd gan bobl yr Oes Efydd, a’u gosododd ar Fynydd Mallaen, ar Fynydd Troedrhiwhir uwchben cymer y nentydd, ac yn Nhŷ Newydd a Berrisbrook.[[cite:" + _ALL + "]]"),
    ("Cadw also says why the stones matter. For four of them the record gives the same reason: each is of national importance for what it can add to knowledge of ‘prehistoric burial and ritual practices’. For Troedrhiwhir it speaks of ‘prehistoric ritual practices’. Cadw ties the stones to the burial and ritual practices of their builders, and on Mynydd Mallaen and at Ty Newydd cairns stand with them.[[cite:" + _ALL + "]]",
     "Mae Cadw hefyd yn dweud pam mae’r meini o bwys. I bedwar ohonynt mae’r cofnod yn rhoi’r un rheswm: mae pob un o bwys cenedlaethol am y gall ychwanegu at wybodaeth am arferion claddu a defodau cynhanes. I Droedrhiwhir mae’n sôn am ddefodau cynhanes. Mae Cadw yn cysylltu’r meini ag arferion claddu a defodau eu codwyr, ac ar Fynydd Mallaen ac yn Nhŷ Newydd mae carneddau’n sefyll gyda hwy.[[cite:" + _ALL + "]]"),
    ("No dig is recorded at any of the five in their Cadw records, and no find. What they hold is told in the stones themselves and their places: the line across the mountain, the slab above the meeting of the streams, the tall stone in its cairn, and the pair in the fields towards Llandovery.[[cite:" + _ALL + "]]",
     "Nid yw cofnodion Cadw yn nodi cloddio yn yr un o’r pump, na dim a ddarganfuwyd. Adroddir yr hyn sydd ganddynt yn y meini eu hunain a’u lleoedd: y rhes ar draws y mynydd, y slab uwchben cymer y nentydd, y maen tal yn ei garnedd, a’r pâr yn y caeau tua Llanymddyfri.[[cite:" + _ALL + "]]"),

    ("## Mallaen in the Age of the Princes",
     "## Mallaen yn Oes y Tywysogion"),
    ("The mountain gave its name to a commote. In the Middle Ages Mallaen was one of the seven commotes of the Cantref Mawr, the Great Cantref of Ystrad Tywi, which J. E. Lloyd listed as Caeo, Mallaen, Maenor Deilo, Catheiniog, Widigada, Mabudryd and Mabelfyw. The Cantref Mawr lay north and west of the Tywi, between the Tywi, the Teifi and the Gwili. In the twelfth century it was the land of the Lord Rhys: Brut y Tywysogion records that ‘Rhys, son of Gruffudd, took possession of Cantrev Mawr and the castle of Dinevwr’.[[cite:" + _LL1 + "," + _BRUT + "]]",
     "Rhoddodd y mynydd ei enw i gwmwd. Yn yr Oesoedd Canol roedd Mallaen yn un o saith cwmwd y Cantref Mawr yn Ystrad Tywi, a restrodd J. E. Lloyd fel Caeo, Mallaen, Maenor Deilo, Catheiniog, Widigada, Mabudryd a Mabelfyw. Gorweddai’r Cantref Mawr i’r gogledd a’r gorllewin o Dywi, rhwng Tywi, Teifi a Gwili. Yn y ddeuddegfed ganrif tir yr Arglwydd Rhys ydoedd: mae Brut y Tywysogion yn cofnodi i Rys ap Gruffudd gymryd meddiant o’r Cantref Mawr a chastell Dinefwr.[[cite:" + _LL1 + "," + _BRUT + "]]"),
    ("Lloyd wrote that the Cantref Mawr kept more freedom than any other part of south Wales, and that its ‘wooded glens and solitary moorlands’ were the one place for a life ‘moulded in accordance with Welsh ideals’. When Gruffydd ap Rhys rose in 1116, he found shelter ‘in the impenetrable woods of the Great Cantref’.[[cite:" + _LL2 + "]]",
     "Ysgrifennodd Lloyd fod y Cantref Mawr wedi cadw mwy o ryddid na’r un rhan arall o dde Cymru, a bod ei glynnoedd coediog a’i rhosydd unig yn unig le i fywyd yn ôl delfrydau Cymreig. Pan gododd Gruffudd ap Rhys yn 1116, cafodd loches yng nghoedydd y Cantref Mawr.[[cite:" + _LL2 + "]]"),
    ("In 1216, at the council of Aberdyfi, Llywelyn ap Iorwerth shared out the lands of the south among the heirs of the Lord Rhys. Brut y Tywysogion gives Rhys Gryg ‘the whole of Cantrev Mawr, except Mallaen’, and Lloyd records that Mallaen, with Hirfryn, went to his brother Maelgwn ap Rhys.[[cite:" + _BRUT + "," + _LL2 + "]]",
     "Yn 1216, yng nghyngor Aberdyfi, rhannodd Llywelyn ab Iorwerth diroedd y de rhwng etifeddion yr Arglwydd Rhys. Mae Brut y Tywysogion yn rhoi i Rys Gryg y Cantref Mawr oll ond Mallaen, ac mae Lloyd yn cofnodi i Fallaen, gyda Hirfryn, fynd i’w frawd Maelgwn ap Rhys.[[cite:" + _BRUT + "," + _LL2 + "]]"),
    ("The woods of Mallaen come into the story again at the end of the century. Rhys ap Maredudd, lord of Dryslwyn and grandson of Rhys Gryg, rose in arms on 8 June 1287 and was still at large after Dryslwyn fell. The Dictionary of Welsh Biography records that the Brut in Peniarth MS 20, under 1290, says he was betrayed by his own men in the woods of the commote of Mallaen. He was put to death at York in 1292.[[cite:" + _DRM + "]]",
     "Daw coedydd Mallaen i’r hanes eto ar ddiwedd y ganrif. Cododd Rhys ap Maredudd, arglwydd Dryslwyn ac ŵyr Rhys Gryg, mewn gwrthryfel ar 8 Mehefin 1287 ac roedd yn dal yn rhydd wedi i Ddryslwyn gwympo. Mae’r Bywgraffiadur Cymreig yn cofnodi bod y Brut yn Llawysgrif Peniarth 20, dan 1290, yn dweud iddo gael ei fradychu gan ei wŷr ei hun yng nghoedydd cwmwd Mallaen. Fe’i dienyddiwyd yng Nghaerefrog yn 1292.[[cite:" + _DRM + "]]"),

    ("## The Parish in 1834",
     "## Y Plwyf yn 1834"),
    ("Lewis’s account of Cilycwm shows a parish of mines as well as farms. ‘Copper and lead ores abound within its limits,’ he wrote, ‘and mines of both were formerly worked to a considerable extent, but they are not now in operation.’ The church was dedicated to St Michael, and the parish had three places of worship for Baptists and one for Calvinistic Methodists; Rowland Pryse had left £5 a year for a charity school.[[cite:" + _LK + "]]",
     "Mae disgrifiad Lewis o Gil-y-cwm yn dangos plwyf o fwyngloddiau yn ogystal â ffermydd. Yn ei eiriau ef, roedd mwynau copr a phlwm yn helaeth o fewn ei ffiniau, a gweithid mwyngloddiau o’r ddau i raddau helaeth gynt, ond nid oeddent ar waith bellach. Roedd yr eglwys wedi’i chysegru i Fihangel Sant, ac roedd gan y plwyf dri chapel i’r Bedyddwyr ac un i’r Methodistiaid Calfinaidd; roedd Rowland Pryse wedi gadael £5 y flwyddyn at ysgol elusennol.[[cite:" + _LK + "]]"),
    ("In the neighbouring parish of Llanfair-ar-y-bryn, where the Gelli chamber stands, Lewis recorded lead mines in the hamlet of Rhandir Abbot, near Pwll Pradog, and wrote that ‘the surface of the parish is boldly undulated, and in some parts even mountainous.’ He added that the Roman road called Sarn Helen ‘may be distinctly traced in several parts of its course through this parish.’ The Rhandir Abbot mines, he wrote, were ‘among the principal in South Wales’ and had at different times employed from one hundred to two hundred workmen, though fewer by his day because of the long land carriage of the ore to Llanelly, where it was smelted.[[cite:" + _LLF + "]]",
     "Yn y plwyf cyfagos, Llanfair-ar-y-bryn, lle saif siambr y Gelli, cofnododd Lewis weithfeydd plwm yn nhrefgordd Rhandir Abad, ger Pwll Pradog, ac ysgrifennu bod wyneb y plwyf yn donnog iawn, ac mewn mannau hyd yn oed yn fynyddig. Ychwanegodd y gellir olrhain y ffordd Rufeinig a elwir Sarn Helen yn eglur mewn sawl rhan o’i chwrs trwy’r plwyf. Yn ôl Lewis, roedd gweithfeydd Rhandir Abad ymhlith prif weithfeydd de Cymru, a buont ar adegau’n cyflogi rhwng cant a dau gant o weithwyr, er bod llai erbyn ei ddydd ef oherwydd y daith hir dros y tir i gludo’r mwyn i Lanelli, lle y’i toddid.[[cite:" + _LLF + "]]"),
    ("So the country of the stones holds many ages at once: the Bronze Age stones and cairns on the high ground, the Neolithic or Bronze Age chamber at Gelli above the flood plain, the Roman road, the commote of the princes and its woods, and the mines and chapels of the parish that Lewis knew.[[cite:" + _ALL + "," + _GEL + "," + _LLF + "," + _LL1 + "," + _LK + "," + _DRM + "]]",
     "Felly mae gwlad y meini’n dal sawl oes ar unwaith: meini a charneddau’r Oes Efydd ar y tir uchel, siambr Neolithig neu o’r Oes Efydd y Gelli uwchben y gorlifdir, y ffordd Rufeinig, cwmwd y tywysogion a’i goedydd, a mwyngloddiau a chapeli’r plwyf a adwaenai Lewis.[[cite:" + _ALL + "," + _GEL + "," + _LLF + "," + _LL1 + "," + _LK + "," + _DRM + "]]"),

    ("## Standing Stones Across Wales",
     "## Meini Hirion Ledled Cymru"),
    ("The stones of Cilycwm belong to a great company of standing stones across Wales. In the parishes of Llangadog and Llanddeusant stand the Llwyn-du stone, 3.3 metres high on a slope above the Tywi valley, and the stone and five round cairns south of Tyle-pengam; on the high ground where the Usk rises stand the stone circles of Mynydd Bach Trecastell and Nant Tarw; and in Brycheiniog stands Maen Llia. They are told on their own pages on this site.[[cite:m09-cadw-llwyndu,m09-cadw-tyle,m59-cadw-mynyddbach,m59-cadw-nanttarw,d10s-cadw-llia]]",
     "Mae meini Cil-y-cwm yn perthyn i gwmni mawr o feini hirion ledled Cymru. Ym mhlwyfi Llangadog a Llanddeusant saif maen Llwyn-du, 3.3 metr o uchder ar lethr uwchben Dyffryn Tywi, a’r maen a’r pum carnedd gron i’r de o Dyle-pengam; ar y tir uchel lle mae Wysg yn tarddu saif cylchoedd cerrig Mynydd Bach Trecastell a Nant Tarw; ac ym Mrycheiniog saif Maen Llia. Adroddir eu hanes ar eu tudalennau eu hunain ar y wefan hon.[[cite:m09-cadw-llwyndu,m09-cadw-tyle,m59-cadw-mynyddbach,m59-cadw-nanttarw,d10s-cadw-llia]]"),

    ("## The Stones of Cilycwm Today",
     "## Meini Cil-y-cwm Heddiw"),
    ("From Maen Bach on Mynydd Mallaen to the gatepost at Berrisbrook, these five monuments mark the country of Cilycwm from the high moor down towards Llandovery. Their builders set out a line of stones and cairns across the mountain, raised a slab above the meeting of the Nant Melyn and the Gwenfrwdd, and set a tall stone in its own cairn at Ty Newydd. Long after them the mountain gave its name to the commote of Mallaen, in whose woods Rhys ap Maredudd was betrayed at the end of the age of the princes, and Samuel Lewis wrote down the two cairns on its southern ridge. The stones still stand on the hills of Cilycwm, above the Tywi, in the land of the Cantref Mawr.[[cite:" + _ALL + "," + _LM + "," + _LL1 + "," + _DRM + "]]",
     "O Faen Bach ar Fynydd Mallaen i’r postyn llidiart ym Merrisbrook, mae’r pum heneb hyn yn nodi gwlad Cil-y-cwm o’r rhos uchel i lawr tua Llanymddyfri. Gosododd eu codwyr res o feini a charneddau ar draws y mynydd, codi slab uwchben cymer Nant Melyn a’r Gwenfrwdd, a gosod maen tal yn ei garnedd ei hun yn Nhŷ Newydd. Ymhell ar eu hôl rhoddodd y mynydd ei enw i gwmwd Mallaen, y bradychwyd Rhys ap Maredudd yn ei goedydd ar ddiwedd oes y tywysogion, ac ysgrifennodd Samuel Lewis am y ddwy garnedd ar ei esgair ddeheuol. Mae’r meini’n sefyll o hyd ar fryniau Cil-y-cwm, uwchben Tywi, yng ngwlad y Cantref Mawr.[[cite:" + _ALL + "," + _LM + "," + _LL1 + "," + _DRM + "]]"),

    ("-> place-monuments-of-llandovery-and-llangadog.html | The Ancient Monuments of Llandovery and Llangadog",
     "-> place-monuments-of-llandovery-and-llangadog.html | Henebion Hynafol Llanymddyfri a Llangadog"),
    ("-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | The Standing Stones of Myddfai, Dyffryn Cennen and Caeo",
     "-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | Meini Hirion Myddfai, Dyffryn Cennen a Chaeo"),
    ("-> place-stone-circles-of-the-usk-headwaters.html | The Stone Circles of the Usk Headwaters",
     "-> place-stone-circles-of-the-usk-headwaters.html | Cylchoedd Cerrig Blaenau Wysg a’r Mynydd Du"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> place-standing-stones-of-maenclochog.html | The Standing Stones of Maenclochog",
     "-> place-standing-stones-of-maenclochog.html | Meini Hirion Maenclochog"),
    ("-> place-cantref-mawr.html | The Cantref Mawr",
     "-> place-cantref-mawr.html | Y Cantref Mawr"),
    ("-> event-the-council-at-aberdyfi.html | The Council at Aberdyfi, 1216",
     "-> event-the-council-at-aberdyfi.html | Y Cyngor yn Aberdyfi, 1216"),
    ("-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
     "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys"),
    ("-> person-rhys-ap-maredudd.html | Rhys ap Maredudd",
     "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd"),
    ("-> event-the-rising-of-rhys-ap-maredudd.html | The Rising of Rhys ap Maredudd, 1287",
     "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd, 1287"),
    ("-> town-llandovery.html | Llandovery",
     "-> town-llandovery.html | Llanymddyfri"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-cilycwm-and-mynydd-mallaen", "The Standing Stones of Cilycwm and Mynydd Mallaen", "Meini Hirion Cil-y-cwm a Mynydd Mallaen", "ancient", 52.08939, -3.85396,
     "Bronze Age", "stone", "",
     "Five Bronze Age standing-stone monuments in Cilycwm, north of Llandovery: Maen Bach and the Mynydd Mallaen stone on the mountain, the Troedrhiwhir slab in its sheepfolds, the Ty Newydd stone in its small cairn, and the Berrisbrook pair.",
     "Pum heneb o feini hirion o’r Oes Efydd yng Nghil-y-cwm, i’r gogledd o Lanymddyfri: Maen Bach a maen Mynydd Mallaen ar y mynydd, slab Troedrhiwhir yn ei gorlannau, maen Tŷ Newydd yn ei garnedd fach, a phâr Berrisbrook."),
]

PHOTOS = {
 'standing-stones-of-cilycwm-and-mynydd-mallaen': ('Maen Bâch standing stone - geograph.org.uk - 8353164.jpg', 'Maen Bach, the standing stone on the line of cairns and stones across Mynydd Mallaen', 'Maen Bach, y maen hir ar linell y carneddau a’r meini ar draws Mynydd Mallaen', "Hugh Venables, CC BY-SA 2.0"),
}
