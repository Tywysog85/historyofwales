"""The fuller place pages, monuments of Wales, batch 36, part 82 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled standing-stone monuments of old Radnorshire: the
Court Standing Stone, Glascwm (RD225), the Court Stone Row, Glascwm (RD224), the Cwm Standing Stone, Glascwm (RD229),
the Cwm-Maerdy Standing Stone (RD113; Cadw's record page names New Radnor, its list Glascwm) and the Ffrwd Standing
Stone (RD238; Cadw's record page names Llandrindod Wells, its list Penybont). Page id
"court-stones-and-the-standing-stones-of-glascwm", pinned at the Court standing stone.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night36.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the Internet Archive:
Jonathan Williams, The History of Radnorshire (Tenby, 1859), pp. 289-292, 'Clascwm' (pp. 290 and 291 checked on the
page images); R. W. Banks, 'On Prehistoric Remains in the Edwy Valley, Radnorshire', Archaeologia Cambrensis, fourth
series, vol. VI (1875), pp. 246-253; with Geiriadur Prifysgol Cymru for maerdy, ffrwd and gwiber.
Reused keys: m61-cadw-fedw (the Six Stones and Fedw page); m55-cadw-gellihill (the Radnor and Builth circles page);
m73-cadw-broomyhill, m73-cadw-bryntwppa, m73-cadw-brynymaen, m73-davies-antiquities (the Llandrindod, Glascwm and
Radnor Forest page); cf-elfa-lloyd-ch8 (the cantref of Elfael page); sb-gerald-itin (the saints' bells page); rc-ifans
(the Radnorshire Cymraeg page); f33a-lbs-david (Rhygyfarch's Life, as quoted in the Lives of the British Saints);
m14-gpc-cwm, m13-gpc-gwern, m09-gpc-carreg (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date and for the fifth stone of the Court row; "fallen" is used only
where Cadw uses it; no alignment, purpose, dig or find is claimed at any of the five; the pools and ponds are told only
as Cadw records them, with no purpose given. Williams's great erect stone near the Bryn-llwyd tumulus and Banks's
"Maen" on the Rhos near the Fedw are told as theirs and are not matched to any Cadw stone. Williams's reading of the
name Glascwm is told as his. Williams's guesses about which people built the camps are left out. The Bangu bell, the
old woman of Glascwm and the Bryntwppa row are told on their own pages: named in a line and linked, not retold.
Cwm-Maerdy is not the Caermaerdy (Caermyrddu) farm of the cromlech, and no link between them is made. The name
"Court" is not glossed. Gilwern is glossed only for its second part, gwern.
Distances from lat/lon (Cadw: Court stone 52.20209,-3.34076; Court row 52.20325,-3.33441; Cwm 52.19765,-3.31554;
Cwm-Maerdy 52.22065,-3.25739; Ffrwd 52.23001,-3.33315; file 73: Bryntwppa 52.17814,-3.33227, Broomy Hill 52.22616,
-3.36063, Bryn y Maen 52.20311,-3.23596; file 55: Gelli Hill 52.21632,-3.32524; file 61: Fedw 52.21321,-3.25538, Six
Stones 52.15707,-3.22506; site places: Colwyn Castle 52.17675,-3.30743; Cefnllys Castle 52.2429,-3.3379; Crug Eryr
52.22544,-3.23478): Court stone to Court row 0.3 miles ENE; Court stone to Cwm 1.1 ESE; Court row to Cwm 0.9 ESE;
Court stone to Ffrwd 2.0 N; Court row to Ffrwd 1.8 N; Cwm to Ffrwd 2.4 NNW; Cwm to Cwm-Maerdy 2.9 ENE; Ffrwd to
Cwm-Maerdy 3.3 ESE; Court stone to Cwm-Maerdy 3.8 ENE (the widest pair); Court stone to Gelli Hill 1.2 NNE; to
Bryntwppa 1.7 SSE; to Broomy Hill 1.9 NNW; to Colwyn Castle 2.2 SE; to Cefnllys Castle 2.8 N; Cwm to Colwyn Castle
1.5 SSE; to Bryntwppa 1.5 SSW; to Gelli Hill 1.4 NNW; Ffrwd to Cefnllys Castle 0.9 NNW; to Gelli Hill 1.0 SSE; to
Broomy Hill 1.2 WSW; Cwm-Maerdy to the Fedw 0.5 S; to Crug Eryr 1.0 ENE; to Bryn y Maen 1.5 SE; to Six Stones 4.6 SSE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only for
sizes and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have
the prefix m82-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_CS = "m82-cadw-court"
_CR = "m82-cadw-courtrow"
_CW = "m82-cadw-cwm"
_CM = "m82-cadw-cwmmaerdy"
_FF = "m82-cadw-ffrwd"
_WG = "m82-williams-glascwm"
_BK = "m82-banks1875"
_MAERDY = "m82-gpc-maerdy"
_FFRWD = "m82-gpc-ffrwd"
_GWIBER = "m82-gpc-gwiber"
_FD = "m61-cadw-fedw"
_GH = "m55-cadw-gellihill"
_BH = "m73-cadw-broomyhill"
_BT = "m73-cadw-bryntwppa"
_BY = "m73-cadw-brynymaen"
_DVA = "m73-davies-antiquities"
_DVC = "m73-davies-cefnllys"
_CE = "tcr-cadw-crugeryr"
_RF = "m61-rcrad-fedw"
_SS = "m61-cadw-sixstones"
_LLOYD = "cf-elfa-lloyd-ch8"
_GE = "sb-gerald-itin"
_IF = "rc-ifans"
_RHY = "f33a-lbs-david"
_CWMW = "m14-gpc-cwm"
_GWERN = "m13-gpc-gwern"
_CARREG = "m09-gpc-carreg"
_ALL = _CS + "," + _CR + "," + _CW + "," + _CM + "," + _FF


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CS] = src(
    "Cadw: RD225", "Cadw: RD225", "Court Standing Stone, Glascwm, scheduled monument RD225", *_CADW,
    "Cadw’s description: an impressive standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a massive block of stone, standing 2.2 m in height and measuring 1.2 m in thickness and 1.1 m in width. The standing stone leans towards the west and a small boggy pool surrounds its base. It is situated on a slight terrace.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc anferth o garreg ydyw, 2.2 m o uchder, 1.2 m o drwch ac 1.1 m o led. Mae’r maen yn gwyro tua’r gorllewin ac mae pwll bach corsiog o gwmpas ei fôn. Saif ar deras bychan.",
    url=_AM + "129086-court-standing-stone-glascwm")
CITES[_CR] = src(
    "Cadw: RD224", "Cadw: RD224", "Court Stone Row, Glascwm, scheduled monument RD224", *_CADW,
    "Cadw’s description: the remains of a stone row, probably dating to the Bronze Age (c. 2300–800 BC), situated within open moorland on a summit of a large rounded eminence in a natural amphitheatre on the south-west-facing slopes of Gilwern hill. The row contains at least four stones, three of which have fallen. From the westernmost, a large slab measuring 2.4 m in length, to the easternmost, a small upright standing stone up to 0.4 m in height, the row measures 6 m in length. A further stone is situated about 18 m to the NNE; this is a large fallen slab measuring 2 m in length and is probably associated, as the surrounding area is devoid of larger surface rocks and boulders.",
    "Disgrifiad Cadw: gweddillion rhes feini, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar weundir agored ar gopa bryncyn mawr crwn mewn amffitheatr naturiol ar lethrau Gilwern sy’n wynebu’r de-orllewin. Mae yn y rhes o leiaf bedwar maen, a thri ohonynt wedi syrthio. O’r mwyaf gorllewinol, slab mawr 2.4 m o hyd, i’r mwyaf dwyreiniol, maen hir bach ar ei sefyll hyd at 0.4 m o uchder, mae’r rhes yn 6 m o hyd. Mae maen arall tua 18 m i’r gogledd-gogledd-ddwyrain; slab mawr wedi syrthio yw hwn, 2 m o hyd, ac mae’n perthyn i’r rhes yn ôl pob tebyg, gan nad oes creigiau na chlogfeini mwy ar wyneb y tir o’i gwmpas.",
    url=_AM + "129087-court-stone-row-glascwm")
CITES[_CW] = src(
    "Cadw: RD229", "Cadw: RD229", "Cwm Standing Stone, Glascwm, scheduled monument RD229", *_CADW,
    "Cadw’s description: a standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing 1 m in height and measuring 0.6 m in thickness from ESE to WNW and 0.5 m in width. The standing stone is situated in disturbed pasture on a slight terrace, overlooking a large boggy pond to the north-west.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o garreg ydyw, 1 m o uchder, 0.6 m o drwch o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin a 0.5 m o led. Saif mewn porfa wedi’i haflonyddu ar deras bychan, yn edrych dros bwll mawr corsiog i’r gogledd-orllewin.",
    url=_AM + "129267-cwm-standing-stone-glascwm")
CITES[_CM] = src(
    "Cadw: RD113", "Cadw: RD113", "Cwm-Maerdy Standing Stone, New Radnor (listed under Glascwm), scheduled monument RD113", *_CADW,
    "Cadw’s description: a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The Cwm-Maerdy Standing Stone is sited on the crest of a low rounded hill and is almost square at the base, measuring c. 0.87 m by c. 0.7 m, but tapers to a rough point at the top. It leans at an angle of 80 degrees towards the west and is now c. 1.47 m high.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif Maen Hir Cwm-Maerdy ar grib bryn isel crwn; mae bron yn sgwâr wrth ei fôn, tua 0.87 m wrth tua 0.7 m, ond yn meinhau i bwynt garw ar y brig. Mae’n gwyro ar ongl o 80 gradd tua’r gorllewin ac mae bellach tua 1.47 m o uchder.",
    url=_AM + "129287-cwm-maerdy-standing-stone-new-radnor")
CITES[_FF] = src(
    "Cadw: RD238", "Cadw: RD238", "Ffrwd Standing Stone, Llandrindod Wells (listed under Penybont), scheduled monument RD238", *_CADW,
    "Cadw’s description: a standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing about 0.9 m in height and measuring 0.8 m in thickness and 0.7 m in width. The standing stone is situated in enclosed rough grazing on a slight saddle in between two knolls on the Careg-wiber Bank. A large boggy pond is situated nearby, to the west of the standing stone.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o garreg ydyw, tua 0.9 m o uchder, 0.8 m o drwch a 0.7 m o led. Saif mewn tir pori garw caeedig ar gyfrwy bychan rhwng dau fryncyn ar y Careg-wiber Bank. Mae pwll mawr corsiog gerllaw, i’r gorllewin o’r maen.",
    url=_AM + "129600-ffrwd-standing-stone-llandrindod-wells")
CITES[_WG] = src(
    "Williams, History of Radnorshire, 1859, pp. 289–292", "Williams, History of Radnorshire, 1859, tt. 289–292",
    "Jonathan Williams, The History of Radnorshire (Tenby: R. Mason, 1859), pp. 289–292, ‘Clascwm’",
    "Jonathan Williams (scan on the Internet Archive)", "Jonathan Williams (sgan ar yr Internet Archive)",
    "‘Clâs is the name of a river that intersects this parish, and therefore Clâscwm signifies the vale or dingle of the Clâs.’ 4,500 acres, about 3,000 inclosed and cultivated, 1,500 ‘uninclosed and uncultivated wastes’; two townships, ‘Drewern, or the orl township, and Faenor-glâs, or the summit impending over the rivulet Glâs’; ‘Faenor-glâs is a lordship belonging to the Bishop of St. David’s’; ‘The celebrated wells of Blaen-Edw are situated in this parish.’ A quarter of a mile north-east of the village, ‘the remains of a very strong camp on a farm named Wern’, double-entrenched, ‘distinguished by the name of Clâs-gwyr’; about a mile and a half to the west ‘a small tumulus, or barrow, of great antiquity, supposed to have been used as a beacon’; on the farm of Bryn-llwyd several barrows, one with ‘a deep trench and high vallum’, and a camp of about two acres beside it; silver coins found near the tumulus about twenty years before, ‘none, however, were preserved’, and in 1806 silver coins ‘of the reign of King William’ found ‘by a shepherd’s boy in a mole-hill on the hills’; ‘At a short distance from the before-mentioned tumulus is a large stone, placed erect, seven feet broad, two feet thick. About two or three yards from this stone is another of nearly equal dimensions, lying flat upon the ground, and has been apparently undermined, from motives of avarice or curiosity.’ Brynllys Castle, on a farm named Llwyn-y—, with the castle meadow and the castle field.",
    "Enw afon sy’n rhedeg drwy’r plwyf yw Clâs, ac felly mae Clâscwm yn golygu dyffryn neu gwm y Clâs. 4,500 erw, tua 3,000 wedi’u cau a’u trin, 1,500 yn dir gwyllt heb ei gau na’i drin; dwy drefgordd, Drewern a Faenor-glâs, sef y copa sy’n crogi uwchben nant Glâs; arglwyddiaeth yn perthyn i Esgob Tyddewi yw Faenor-glâs; mae ffynhonnau enwog Blaen Edw yn y plwyf hwn. Chwarter milltir i’r gogledd-ddwyrain o’r pentref, olion gwersyll cryf iawn ar fferm o’r enw Wern, â ffos ddwbl, a elwid Clâs-gwyr; tua milltir a hanner i’r gorllewin, crug bach hen iawn y tybid iddo fod yn goelcerth; ar fferm Bryn-llwyd sawl crug, un â ffos ddofn a chlawdd uchel, a gwersyll o tua dwy erw wrth ei ochr; cafwyd darnau arian ger y crug tua ugain mlynedd ynghynt, ond ni chadwyd yr un, ac yn 1806 cafodd bachgen bugail ddarnau arian o deyrnasiad y Brenin William mewn twmpath gwadd ar y bryniau; heb fod ymhell o’r crug mae maen mawr ar ei sefyll, saith troedfedd o led a dwy droedfedd o drwch; ddwy neu dair llathen ohono mae un arall o faint tebyg iawn yn gorwedd ar y ddaear, ac mae’n ymddangos i rywun gloddio oddi tano, o drachwant neu chwilfrydedd. Castell Brynllys, ar fferm o’r enw Llwyn-y—, a dôl y castell a chae’r castell gerllaw.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_BK] = src(
    "Banks, Edwy valley, 1875", "Banks, dyffryn Edw, 1875",
    "R. W. Banks, ‘On Prehistoric Remains in the Edwy Valley, Radnorshire’, Archaeologia Cambrensis, fourth series, vol. VI (1875), pp. 246–253",
    "Archaeologia Cambrensis (scan on the Internet Archive)", "Archaeologia Cambrensis (sgan ar yr Internet Archive)",
    "P. 247: from the highest part of the road over Radnor Forest, the valley is bounded on the west by hills ‘commencing with the Carneddau at Builth, and ending with Llandegley rocks’, ‘while the lofty ranges of the Glascomb Hills, in part clad with heather, and the Forest of Colwyn, bare of all but herbage, shut it in on the east’. P. 248: on the Rhos, ‘an object which stands out clearly on the rising ground on the right bank of Edwy amidst the heather; it proves to be a large piece of trap rock, between four and five feet in height, placed on end in the ground and inclining to the north. Its position is indicated in the Ordnance Survey as “Maen”.’ Banks took it to be connected with ‘the stone circle on the opposite bank of the river’. P. 252: Penarth mound ‘overlooks the approaches by the narrow defiles of the Glascomb valley and lower valley of the Edwy’.",
    "T. 247: o ran uchaf y ffordd dros Fforest Clud, mae’r dyffryn yn cael ei gau ar y gorllewin gan fryniau sy’n dechrau â’r Carneddau ger Llanfair-ym-Muallt ac yn gorffen â chreigiau Llandeglau, a’r bryniau Glasgwm uchel, rhannau ohonynt dan rug, a Fforest Colwyn, heb ddim ond glaswellt arni, yn ei gau ar y dwyrain. T. 248: ar y Rhos, gwrthrych sy’n sefyll allan yn glir ar y tir sy’n codi ar lan dde Edw ynghanol y grug; darn mawr o graig drap ydyw, rhwng pedair a phum troedfedd o uchder, wedi’i osod ar ei ben yn y ddaear ac yn gwyro tua’r gogledd; nodir ei safle ar fap yr Arolwg Ordnans fel ‘Maen’. Tybiai Banks fod cysylltiad rhyngddo a’r cylch cerrig ar lan arall yr afon. T. 252: mae tomen Penarth yn edrych dros y ffyrdd i mewn drwy fylchau cul dyffryn Glasgwm a dyffryn isaf Edw.",
    url=_IA + "archaeologiacamb1875unse")
CITES[_MAERDY] = src(
    "GPC: maerdy", "GPC: maerdy", "Geiriadur Prifysgol Cymru, ‘maerdy’", *_GPC,
    "maerdy, from maer and tŷ, masculine noun, plural maerdyau, maerdai: ‘summer dwelling for the tending of cattle, dairy, dairy farm; farm-house; ?“maerdref”, demesne, home farm, land supervised by a reeve or steward’.",
    "maerdy, o maer a tŷ, enw gwrywaidd, lluosog maerdyau, maerdai: ‘Hafoty, llaethdy, fferm laeth; tŷ fferm; ?maerdref, tir dan ofal maer neu stiward’.",
    url=_GPCU + "72969", lang="cy")
CITES[_FFRWD] = src(
    "GPC: ffrwd", "GPC: ffrwd", "Geiriadur Prifysgol Cymru, ‘ffrwd’", *_GPC,
    "ffrwd, plural ffrydiau, ffrydoedd: ‘swift stream, torrent, flood, current’.",
    "ffrwd, lluosog ffryd(i)au, ffrydoedd: ‘Afonig neu nant lifeiriol, gofer rhedegog, llif chwyrn, ffrydlif, llifeiriant’.",
    url=_GPCU + "46412", lang="cy")
CITES[_GWIBER] = src(
    "GPC: gwiber", "GPC: gwiber", "Geiriadur Prifysgol Cymru, ‘gwiber’", *_GPC,
    "gwiber, feminine noun, borrowed from Latin vipera: ‘viper, adder, poisonous snake’.",
    "gwiber, enw benywaidd, benthyg o’r Lladin vipera: ‘Neidr wenwynig’.",
    url=_GPCU + "55196", lang="cy")


# ---------- the page ----------
LONG["court-stones-and-the-standing-stones-of-glascwm"] = _page([
    ("In the hills of old Radnorshire, round Glascwm, five monuments of the Bronze Age are protected by law, and this page tells them together. Two bear the name Court: a massive leaning stone with a pool round its foot, and a row of stones on a rounded knoll in a natural amphitheatre on Gilwern Hill. The Cwm stone stands on a terrace above a boggy pond. The Cwm-Maerdy stone stands on the crest of a low hill near the Fedw stone circle. And the Ffrwd stone stands on a saddle of the Careg-wiber Bank near Cefnllys.[[cite:" + _ALL + "]]",
     "Ym mryniau hen sir Faesyfed, o gwmpas Glasgwm, mae pum heneb o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae dwy yn dwyn yr enw Court: maen anferth sy’n gwyro a phwll o gwmpas ei droed, a rhes o feini ar fryncyn crwn mewn amffitheatr naturiol ar Gilwern. Saif maen Cwm ar deras uwchben pwll corsiog. Saif maen Cwm-Maerdy ar grib bryn isel ger cylch cerrig y Fedw. A saif maen Ffrwd ar gyfrwy ar y Careg-wiber Bank ger Cefn-llys.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them: the parish of Glascwm as Jonathan Williams described it in his History of Radnorshire of 1859, with its camps, barrows and a great stone of its own; the Glascomb Hills as R. W. Banks saw them in 1875; and the church of Dewi at Glascwm, one of the old mother churches of Elfael.[[cite:" + _ALL + "," + _WG + "," + _BK + "," + _LLOYD + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas: plwyf Glasgwm fel y disgrifiodd Jonathan Williams ef yn ei History of Radnorshire yn 1859, gyda’i wersylloedd, ei grugiau a maen mawr o’i eiddo’i hun; bryniau Glasgwm fel y gwelodd R. W. Banks hwy yn 1875; ac eglwys Dewi yng Nglasgwm, un o hen fameglwysi Elfael.[[cite:" + _ALL + "," + _WG + "," + _BK + "," + _LLOYD + "]]"),
    ("|| Kind | Four scheduled standing stones and one stone row[[cite:" + _ALL + "]]",
     "|| Math | Pedwar maen hir cofrestredig ac un rhes feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Court Standing Stone, Glascwm (RD225); Court Stone Row, Glascwm (RD224); Cwm Standing Stone, Glascwm (RD229); Cwm-Maerdy Standing Stone (RD113); Ffrwd Standing Stone (RD238)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Court, Glasgwm (RD225); Rhes Feini Court, Glasgwm (RD224); Maen Hir Cwm, Glasgwm (RD229); Maen Hir Cwm-Maerdy (RD113); Maen Hir Ffrwd (RD238)[[cite:" + _ALL + "]]"),
    ("|| Where | Powys (old Radnorshire): Glascwm, with Cwm-Maerdy by the Fedw and Ffrwd on the Careg-wiber Bank; 3.8 miles from end to end[[cite:" + _ALL + "]]",
     "|| Ble | Powys (hen sir Faesyfed): Glasgwm, gyda Chwm-Maerdy ger y Fedw a Ffrwd ar y Careg-wiber Bank; 3.8 milltir o un pen i’r llall[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | The Court standing stone, 2.2 metres high[[cite:" + _CS + "]]",
     "|| Talaf | Maen hir Court, 2.2 metr o uchder[[cite:" + _CS + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Jonathan Williams (1859); R. W. Banks (1875)[[cite:" + _ALL + "," + _WG + "," + _BK + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Jonathan Williams (1859); R. W. Banks (1875)[[cite:" + _ALL + "," + _WG + "," + _BK + "]]"),

    ("## Where Are the Court Stones and the Standing Stones of Glascwm?",
     "## Ble Mae Meini Court a Meini Hirion Glasgwm?"),
    ("The five lie within a small country of hills. The two Court monuments are only 0.3 miles apart, the row to the east-north-east of the great stone. The Cwm stone is 1.1 miles east-south-east of the Court stone and 0.9 miles from the row. The Ffrwd stone is 2.0 miles due north of the Court stone. The Cwm-Maerdy stone is the farthest to the east, 2.9 miles east-north-east of the Cwm stone and 3.3 miles east-south-east of Ffrwd, and the 3.8 miles from the Court stone to Cwm-Maerdy is the whole width of the page.[[cite:" + _ALL + "]]",
     "Mae’r pump o fewn gwlad fach o fryniau. Dim ond 0.3 milltir sydd rhwng dwy heneb Court, a’r rhes i’r dwyrain-gogledd-ddwyrain o’r maen mawr. Mae maen Cwm 1.1 milltir i’r dwyrain-de-ddwyrain o faen Court a 0.9 milltir o’r rhes. Mae maen Ffrwd 2.0 milltir yn union i’r gogledd o faen Court. Maen Cwm-Maerdy yw’r pellaf i’r dwyrain, 2.9 milltir i’r dwyrain-gogledd-ddwyrain o faen Cwm a 3.3 milltir i’r dwyrain-de-ddwyrain o Ffrwd, a’r 3.8 milltir o faen Court i Gwm-Maerdy yw holl led y dudalen.[[cite:" + _ALL + "]]"),
    ("Other monuments of the same hills are told on their own pages. The Gelli Hill stone circle is 1.2 miles north-north-east of the Court stone, and the Bryntwppa stone row 1.7 miles to its south-south-east. The three Broomy Hill stones begin 1.9 miles to the north-north-west of it, and 1.2 miles west-south-west of Ffrwd. The Fedw stone circle lies 0.5 miles south of Cwm-Maerdy, and the Bryn y Maen row 1.5 miles to its south-east.[[cite:" + _GH + "," + _BT + "," + _BH + "," + _FD + "," + _BY + "," + _ALL + "]]",
     "Adroddir henebion eraill yr un bryniau ar eu tudalennau eu hunain. Mae cylch cerrig Gelli Hill 1.2 milltir i’r gogledd-gogledd-ddwyrain o faen Court, a rhes feini Bryntwppa 1.7 milltir i’r de-de-ddwyrain ohono. Mae tri maen Broomy Hill yn dechrau 1.9 milltir i’r gogledd-gogledd-orllewin ohono, ac 1.2 milltir i’r gorllewin-de-orllewin o Ffrwd. Mae cylch cerrig y Fedw 0.5 milltir i’r de o Gwm-Maerdy, a rhes Bryn y Maen 1.5 milltir i’r de-ddwyrain ohono.[[cite:" + _GH + "," + _BT + "," + _BH + "," + _FD + "," + _BY + "," + _ALL + "]]"),
    ("The castles of later ages stand close by as well. Colwyn Castle is 2.2 miles south-east of the Court stone and 1.5 miles south-south-east of the Cwm stone. Cefnllys Castle, on its hill almost surrounded by the river Ithon, is 0.9 miles north-north-west of the Ffrwd stone. Crug Eryr, the motte and bailey that Cadw names as almost certainly of Welsh origin, is 1.0 mile east-north-east of Cwm-Maerdy.[[cite:" + _ALL + "," + _DVC + "," + _CE + "]]",
     "Mae cestyll oesoedd diweddarach gerllaw hefyd. Mae Castell Colwyn 2.2 milltir i’r de-ddwyrain o faen Court ac 1.5 milltir i’r de-de-ddwyrain o faen Cwm. Mae Castell Cefn-llys, ar ei fryn a’r afon Ieithon bron o’i gwmpas, 0.9 milltir i’r gogledd-gogledd-orllewin o faen Ffrwd. Mae Crugerydd, y mwnt a beili y mae Cadw yn ei enwi’n Gymreig ei darddiad bron yn sicr, 1.0 milltir i’r dwyrain-gogledd-ddwyrain o Gwm-Maerdy.[[cite:" + _ALL + "," + _DVC + "," + _CE + "]]"),

    ("## The Court Standing Stone",
     "## Maen Hir Court"),
    ("Cadw calls the Court stone ‘an impressive standing stone’. It is a massive block, 2.2 metres high, 1.2 metres thick and 1.1 metres wide, the tallest of the five monuments on this page. It leans towards the west, and a small boggy pool surrounds its base. It stands on a slight terrace. Cadw dates it, like the others, probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _CS + "]]",
     "Mae Cadw yn galw maen Court yn ‘faen hir trawiadol’. Bloc anferth ydyw, 2.2 metr o uchder, 1.2 metr o drwch ac 1.1 metr o led, y talaf o’r pum heneb ar y dudalen hon. Mae’n gwyro tua’r gorllewin, ac mae pwll bach corsiog o gwmpas ei fôn. Saif ar deras bychan. Mae Cadw yn ei ddyddio, fel y lleill, i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _CS + "]]"),
    ("Its thickness, 1.2 metres, is a little greater than its width, 1.1 metres: a block rather than a slab. Of all the stones on this page it is the only one Cadw describes with the word ‘massive’, and with its height of more than two metres it stands well above the other single stones, which range from about 0.9 metres to 1.47 metres high.[[cite:" + _CS + "," + _CW + "," + _CM + "," + _FF + "]]",
     "Mae ei drwch, 1.2 metr, ychydig yn fwy na’i led, 1.1 metr: bloc yn hytrach na slab. O’r holl feini ar y dudalen hon, dyma’r unig un y mae Cadw yn ei ddisgrifio â’r gair ‘anferth’, a chyda’i uchder o dros ddau fetr mae’n sefyll ymhell uwchlaw’r meini unigol eraill, sydd rhwng tua 0.9 metr ac 1.47 metr o uchder.[[cite:" + _CS + "," + _CW + "," + _CM + "," + _FF + "]]"),

    ("## The Court Stone Row on Gilwern Hill",
     "## Rhes Feini Court ar Gilwern"),
    ("A short way to the east-north-east, 0.3 miles away, is the Court stone row. Cadw places it ‘within open moorland on a summit of a large rounded eminence in a natural amphitheatre on the SW-facing slopes of Gilwern hill’. The row holds at least four stones, and three of them have fallen.[[cite:" + _CR + "," + _CS + "]]",
     "Daith fer i’r dwyrain-gogledd-ddwyrain, 0.3 milltir i ffwrdd, mae rhes feini Court. Mae Cadw yn ei gosod ar weundir agored ar gopa bryncyn mawr crwn mewn amffitheatr naturiol ar lethrau Gilwern sy’n wynebu’r de-orllewin. Mae yn y rhes o leiaf bedwar maen, a thri ohonynt wedi syrthio.[[cite:" + _CR + "," + _CS + "]]"),
    ("!! mon-court-stone-row", "!! mon-court-stone-row"),
    ("At its western end lies a large slab, 2.4 metres long. At its eastern end stands a small upright stone, up to 0.4 metres high. From the one to the other the row measures 6 metres. About 18 metres to the north-north-east lies a further stone, a large fallen slab 2 metres long. Cadw judges it probably part of the same monument, ‘as the surrounding area is devoid of larger surface rocks and boulders’.[[cite:" + _CR + "]]",
     "Ar ei phen gorllewinol mae slab mawr, 2.4 metr o hyd. Ar ei phen dwyreiniol saif maen bach ar ei sefyll, hyd at 0.4 metr o uchder. O’r naill i’r llall mae’r rhes yn 6 metr. Tua 18 metr i’r gogledd-gogledd-ddwyrain mae maen arall, slab mawr wedi syrthio, 2 fetr o hyd. Barn Cadw yw ei fod yn perthyn i’r un heneb yn ôl pob tebyg, gan nad oes creigiau na chlogfeini mwy ar wyneb y tir o’i gwmpas.[[cite:" + _CR + "]]"),
    ("The second part of the hill’s name is gwern, the Cymraeg (Welsh) word for alder trees and for the wet ground where they grow: an alder grove, an alder marsh, a damp meadow.[[cite:" + _GWERN + "]] Another stone row of Glascwm, the short row of three stones at Bryntwppa, 1.7 miles to the south-south-east of the Court stone, is told on the page for the standing stones of Llandrindod, Glascwm and Radnor Forest.[[cite:" + _CR + "," + _BT + "]]",
     "Ail ran enw’r bryn yw gwern, y gair Cymraeg am goed gwern ac am y tir gwlyb lle tyfant: gwernen, cors wern, gweirglodd laith.[[cite:" + _GWERN + "]] Adroddir rhes feini arall yng Nglasgwm, rhes fer o dri maen ym Mryntwppa, 1.7 milltir i’r de-de-ddwyrain o faen Court, ar dudalen meini hirion Llandrindod, Glasgwm a Fforest Clud.[[cite:" + _CR + "," + _BT + "]]"),

    ("## The Cwm Standing Stone",
     "## Maen Hir Cwm"),
    ("The Cwm stone stands 1.1 miles east-south-east of the Court stone. Cadw describes ‘a large block of stone, standing 1m in height and measuring 0.6m in thickness from ESE to WNW and 0.5m in width’. It is situated in disturbed pasture on a slight terrace, and it overlooks a large boggy pond to the north-west.[[cite:" + _CW + "]]",
     "Saif maen Cwm 1.1 milltir i’r dwyrain-de-ddwyrain o faen Court. Mae Cadw yn disgrifio bloc mawr o garreg, 1 metr o uchder, 0.6 metr o drwch o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin a 0.5 metr o led. Saif mewn porfa wedi’i haflonyddu ar deras bychan, ac mae’n edrych dros bwll mawr corsiog i’r gogledd-orllewin.[[cite:" + _CW + "]]"),
    ("Its name is the plain Cymraeg word cwm, a deep, narrow valley, a glen or a hollow, the same word that ends the name of Glascwm itself. The stone lies 1.5 miles north-north-east of the Bryntwppa row, 1.4 miles south-south-east of the Gelli Hill circle and 1.5 miles north-north-west of Colwyn Castle.[[cite:" + _CWMW + "," + _CW + "," + _BT + "," + _GH + "]]",
     "Ei enw yw’r gair Cymraeg plaen cwm, dyffryn cul a dwfn, glyn neu bant, yr un gair sy’n diweddu enw Glasgwm ei hun. Mae’r maen 1.5 milltir i’r gogledd-gogledd-ddwyrain o res Bryntwppa, 1.4 milltir i’r de-de-ddwyrain o gylch Gelli Hill ac 1.5 milltir i’r gogledd-gogledd-orllewin o Gastell Colwyn.[[cite:" + _CWMW + "," + _CW + "," + _BT + "," + _GH + "]]"),

    ("## The Cwm-Maerdy Standing Stone by the Fedw",
     "## Maen Hir Cwm-Maerdy ger y Fedw"),
    ("Far to the east, near the Fedw circle, the Cwm-Maerdy stone is ‘sited on the crest of a low rounded hill’. Cadw records it as almost square at the base, about 0.87 metres by 0.7 metres, tapering to a rough point at the top. It leans at an angle of 80 degrees towards the west and is now about 1.47 metres high. Cadw’s record page names it under New Radnor, and its list of monuments under Glascwm.[[cite:" + _CM + "]]",
     "Ymhell i’r dwyrain, ger cylch y Fedw, saif maen Cwm-Maerdy ar grib bryn isel crwn. Mae Cadw yn ei gofnodi bron yn sgwâr wrth ei fôn, tua 0.87 metr wrth 0.7 metr, ac yn meinhau i bwynt garw ar y brig. Mae’n gwyro ar ongl o 80 gradd tua’r gorllewin ac mae bellach tua 1.47 metr o uchder. Mae tudalen cofnod Cadw yn ei enwi dan Faesyfed, a’i restr o henebion dan Glasgwm.[[cite:" + _CM + "]]"),
    ("!! mon-cwm-maerdy-stone", "!! mon-cwm-maerdy-stone"),
    ("The name joins cwm with maerdy, a word made from maer and tŷ. Geiriadur Prifysgol Cymru gives its meanings as a summer dwelling for the tending of cattle, a dairy or dairy farm, a farmhouse, and the home farm or demesne land looked after by a reeve or steward.[[cite:" + _MAERDY + "," + _CWMW + "]]",
     "Mae’r enw’n cyfuno cwm â maerdy, gair a wnaed o maer a tŷ. Mae Geiriadur Prifysgol Cymru yn rhoi ei ystyron fel hafoty, llaethdy neu fferm laeth, tŷ fferm, a’r faerdref neu’r tir dan ofal maer neu stiward.[[cite:" + _MAERDY + "," + _CWMW + "]]"),
    ("The Fedw stone circle is only 0.5 miles to the south, on the Rhos by the Edw; its story, from Edward Lhuyd’s count of 36 stones to the Royal Commission’s visit, is told on its own page. Crug Eryr stands 1.0 mile to the east-north-east, and the Bryn y Maen row 1.5 miles to the south-east. Six Stones, the circle that Cadw lists under Glascwm, is 4.6 miles to the south-south-east.[[cite:" + _FD + "," + _RF + "," + _CM + "," + _BY + "," + _SS + "]]",
     "Mae cylch cerrig y Fedw ddim ond 0.5 milltir i’r de, ar y Rhos ger Edw; adroddir ei hanes, o gyfrif Edward Lhuyd o 36 maen hyd at ymweliad y Comisiwn Brenhinol, ar ei dudalen ei hun. Saif Crugerydd 1.0 milltir i’r dwyrain-gogledd-ddwyrain, a rhes Bryn y Maen 1.5 milltir i’r de-ddwyrain. Mae Six Stones, y cylch y mae Cadw yn ei restru dan Glasgwm, 4.6 milltir i’r de-de-ddwyrain.[[cite:" + _FD + "," + _RF + "," + _CM + "," + _BY + "," + _SS + "]]"),
    ("R. W. Banks described the Rhos by the upper Edw in 1875 and recorded a standing stone there. Looking over the heather, he wrote, ‘attention is called to an object which stands out clearly on the rising ground on the right bank of Edwy amidst the heather; it proves to be a large piece of trap rock, between four and five feet in height, placed on end in the ground and inclining to the north. Its position is indicated in the Ordnance Survey as “Maen”.’ He took it to be connected with the circle on the opposite bank. His stone is told here in his own words, beside Cadw’s record, not matched to it.[[cite:" + _BK + "]]",
     "Disgrifiodd R. W. Banks y Rhos ger rhan uchaf Edw yn 1875 a chofnodi maen hir yno. Wrth edrych dros y grug, meddai, tynnir sylw at wrthrych sy’n sefyll allan yn glir ar y tir sy’n codi ar lan dde Edw ynghanol y grug; darn mawr o graig drap ydyw, rhwng pedair a phum troedfedd o uchder, wedi’i osod ar ei ben yn y ddaear ac yn gwyro tua’r gogledd, a nodir ei safle ar fap yr Arolwg Ordnans fel ‘Maen’. Tybiai fod cysylltiad rhyngddo a’r cylch ar lan arall yr afon. Adroddir ei faen yma yn ei eiriau ef, ochr yn ochr â chofnod Cadw, heb ei gysylltu ag ef.[[cite:" + _BK + "]]"),

    ("## The Ffrwd Stone on the Careg-wiber Bank",
     "## Maen Ffrwd ar y Careg-wiber Bank"),
    ("The northernmost of the five, the Ffrwd stone, stands 2.0 miles north of the Court stone. Cadw records ‘a large block of stone, standing about 0.9m in height and measuring 0.8m in thickness and 0.7m in width’. It is the lowest of the four single stones. It stands in enclosed rough grazing ‘on a slight saddle in between two knolls on the Careg-wiber Bank’, and a large boggy pond lies nearby, to its west. Cadw’s record page names it under Llandrindod Wells, and its list under Penybont.[[cite:" + _FF + "]]",
     "Saif y mwyaf gogleddol o’r pump, maen Ffrwd, 2.0 milltir i’r gogledd o faen Court. Mae Cadw yn cofnodi bloc mawr o garreg, tua 0.9 metr o uchder, 0.8 metr o drwch a 0.7 metr o led. Dyma’r isaf o’r pedwar maen unigol. Saif mewn tir pori garw caeedig ar gyfrwy bychan rhwng dau fryncyn ar y Careg-wiber Bank, ac mae pwll mawr corsiog gerllaw, i’r gorllewin ohono. Mae tudalen cofnod Cadw yn ei enwi dan Landrindod, a’i restr dan Ben-y-bont.[[cite:" + _FF + "]]"),
    ("Its own name and the name of its bank hold Cymraeg words. Ffrwd is a swift stream, a torrent or a current. The bank it stands on holds the words carreg, a stone or rock, and gwiber, the viper or adder, here in its softened form wiber.[[cite:" + _FFRWD + "," + _CARREG + "," + _GWIBER + "]]",
     "Mae ei enw ei hun ac enw’r bryn yn cynnwys geiriau Cymraeg. Ffrwd yw nant chwim, llifeiriant neu lif. Mae enw’r bryn y saif arno yn cynnwys y geiriau carreg, maen neu graig, a gwiber, y neidr wenwynig, yma yn ei ffurf dreigledig, wiber.[[cite:" + _FFRWD + "," + _CARREG + "," + _GWIBER + "]]"),
    ("Cefnllys Castle stands 0.9 miles to the north-north-west. The Gelli Hill circle is 1.0 mile to the south-south-east, and the stones of Broomy Hill 1.2 miles to the west-south-west.[[cite:" + _FF + "," + _GH + "," + _BH + "]]",
     "Saif Castell Cefn-llys 0.9 milltir i’r gogledd-gogledd-orllewin. Mae cylch Gelli Hill 1.0 milltir i’r de-de-ddwyrain, a meini Broomy Hill 1.2 milltir i’r gorllewin-de-orllewin.[[cite:" + _FF + "," + _GH + "," + _BH + "]]"),

    ("## What the Five Stones Share",
     "## Beth sy’n Gyffredin i’r Pum Maen"),
    ("Cadw dates every one of the five probably to the Bronze Age, c. 2300–800 BC. Their sizes differ widely: from the massive Court stone, 2.2 metres high, to the Ffrwd block at about 0.9 metres, and the small upright at the end of the Court row, no more than 0.4 metres. Two of them lean the same way: the Court stone leans towards the west, and so does Cwm-Maerdy, at 80 degrees.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio pob un o’r pump i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Mae eu meintiau’n amrywio’n fawr: o faen anferth Court, 2.2 metr o uchder, i floc Ffrwd tua 0.9 metr, a’r maen bach ar ei sefyll ar ben rhes Court, heb fod yn fwy na 0.4 metr. Mae dau ohonynt yn gwyro i’r un cyfeiriad: mae maen Court yn gwyro tua’r gorllewin, a Chwm-Maerdy hefyd, ar 80 gradd.[[cite:" + _ALL + "]]"),
    ("Three of Cadw’s five records name water beside the stone. A small boggy pool surrounds the base of the Court stone; the Cwm stone overlooks a large boggy pond to the north-west; and a large boggy pond lies to the west of the Ffrwd stone. Two of the single stones stand on slight terraces, one on a saddle between knolls and one on the crest of a low hill, and the row lies on the summit of a rounded knoll on the slopes of Gilwern. These are the facts the records give, and I add no reason for them.[[cite:" + _ALL + "]]",
     "Mae tri o bum cofnod Cadw yn enwi dŵr wrth ymyl y maen. Mae pwll bach corsiog o gwmpas bôn maen Court; mae maen Cwm yn edrych dros bwll mawr corsiog i’r gogledd-orllewin; ac mae pwll mawr corsiog i’r gorllewin o faen Ffrwd. Saif dau o’r meini unigol ar derasau bychain, un ar gyfrwy rhwng bryncynnau ac un ar grib bryn isel, ac mae’r rhes ar gopa bryncyn crwn ar lethrau Gilwern. Dyma’r ffeithiau a rydd y cofnodion, ac nid wyf yn ychwanegu rheswm drostynt.[[cite:" + _ALL + "]]"),

    ("## Glascwm, the Cwm of the Clâs",
     "## Glasgwm, Cwm y Clâs"),
    ("Jonathan Williams, whose History of Radnorshire was printed in 1859, read the parish name from its river: ‘Clâs is the name of a river that intersects this parish, and therefore Clâscwm signifies the vale or dingle of the Clâs.’ He gave the parish 4,500 acres, about 3,000 of them enclosed and cultivated and the other 1,500 open waste.[[cite:" + _WG + "]]",
     "Darllenodd Jonathan Williams, a argraffodd ei History of Radnorshire yn 1859, enw’r plwyf o’i afon: Clâs, meddai, yw enw afon sy’n rhedeg drwy’r plwyf, ac felly mae Clâscwm yn golygu dyffryn neu gwm y Clâs. Rhoddodd i’r plwyf 4,500 erw, tua 3,000 ohonynt wedi’u cau a’u trin a’r 1,500 arall yn dir agored.[[cite:" + _WG + "]]"),
    ("The parish had two townships, ‘Drewern, or the orl township, and Faenor-glâs, or the summit impending over the rivulet Glâs’. Williams added that ‘Faenor-glâs is a lordship belonging to the Bishop of St. David’s’, and that ‘The celebrated wells of Blaen-Edw are situated in this parish.’ Drewern holds the same Cymraeg word gwern as Gilwern.[[cite:" + _WG + "," + _GWERN + "]]",
     "Roedd dwy drefgordd yn y plwyf, Drewern a Faenor-glâs, sef, yng ngeiriau Williams, y copa sy’n crogi uwchben nant Glâs. Ychwanegodd Williams mai arglwyddiaeth yn perthyn i Esgob Tyddewi oedd Faenor-glâs, a bod ffynhonnau enwog Blaen Edw yn y plwyf. Mae Drewern yn cynnwys yr un gair Cymraeg, gwern, â Gilwern.[[cite:" + _WG + "," + _GWERN + "]]"),
    ("That lordship of the bishop had a long history behind it. J. E. Lloyd, the historian of early Wales, wrote in 1911 that the clas of Glascwm was a daughter community of Mynyw, Dewi’s own church at St Davids, and that Glascwm came to be regarded as a manor of the bishop of St Davids.[[cite:" + _LLOYD + "]]",
     "Roedd hanes hir y tu ôl i arglwyddiaeth honno’r esgob. Ysgrifennodd J. E. Lloyd, hanesydd Cymru gynnar, yn 1911 fod clas Glasgwm yn ferch-gymuned i Fynyw, eglwys Dewi ei hun yn Nhyddewi, ac i Lasgwm ddod i’w chyfrif yn faenor i esgob Tyddewi.[[cite:" + _LLOYD + "]]"),

    ("## Camps, Barrows and a Great Stone",
     "## Gwersylloedd, Crugiau a Maen Mawr"),
    ("Williams wrote that the parish and the land round it ‘abounds in barrows and camps’. A quarter of a mile north-east of the village stood ‘the remains of a very strong camp on a farm named Wern’, with a double bank round three-quarters of its hilltop, ‘distinguished by the name of Clâs-gwyr’. About a mile and a half to the west was ‘a small tumulus, or barrow, of great antiquity, supposed to have been used as a beacon’.[[cite:" + _WG + "]]",
     "Ysgrifennodd Williams fod y plwyf a’r tir o’i gwmpas yn llawn crugiau a gwersylloedd. Chwarter milltir i’r gogledd-ddwyrain o’r pentref safai olion gwersyll cryf iawn ar fferm o’r enw Wern, â chlawdd dwbl o gwmpas tri chwarter pen ei fryn, a elwid Clâs-gwyr. Tua milltir a hanner i’r gorllewin roedd crug bach hen iawn y tybid iddo gael ei ddefnyddio’n goelcerth.[[cite:" + _WG + "]]"),
    ("On the farm of Bryn-llwyd he counted several barrows, one of them far larger than the rest, with ‘a deep trench and high vallum’, and a camp of about two acres beside it. A farmer clearing brushwood near that barrow had found silver pieces and coins, ‘of which some were circular, others square; none, however, were preserved’; and in 1806 more silver coins, ‘of the reign of King William’, were found ‘by a shepherd’s boy in a mole-hill on the hills’.[[cite:" + _WG + "]]",
     "Ar fferm Bryn-llwyd cyfrifodd sawl crug, un ohonynt yn llawer mwy na’r lleill, â ffos ddofn a chlawdd uchel, a gwersyll o tua dwy erw wrth ei ochr. Roedd ffermwr a oedd yn clirio prysgwydd ger y crug hwnnw wedi cael darnau arian a cheiniogau, rhai’n grwn ac eraill yn sgwâr, ond ni chadwyd yr un ohonynt; ac yn 1806 cafodd bachgen bugail ragor o ddarnau arian, o deyrnasiad y Brenin William, mewn twmpath gwadd ar y bryniau.[[cite:" + _WG + "]]"),
    ("Then Williams recorded a stone. ‘At a short distance from the before-mentioned tumulus is a large stone, placed erect, seven feet broad, two feet thick. About two or three yards from this stone is another of nearly equal dimensions, lying flat upon the ground, and has been apparently undermined, from motives of avarice or curiosity.’ He gave no farm for the pair beyond the barrow of Bryn-llwyd, and his stones are told here in his words, not matched to any of Cadw’s five. Lewis Davies, writing the county book of Radnorshire in 1912, also named Glascwm in his list of the places where its menhirs, the meini hirion, were to be seen.[[cite:" + _WG + "," + _DVA + "]]",
     "Yna cofnododd Williams faen. Heb fod ymhell o’r crug, meddai, mae maen mawr ar ei sefyll, saith troedfedd o led a dwy droedfedd o drwch; ddwy neu dair llathen ohono mae un arall o faint tebyg iawn yn gorwedd ar y ddaear, ac mae’n ymddangos i rywun gloddio oddi tano, o drachwant neu o chwilfrydedd. Ni roddodd fferm i’r ddau y tu hwnt i grug Bryn-llwyd, ac adroddir ei feini yma yn ei eiriau ef, heb eu cysylltu ag un o bump Cadw. Enwodd Lewis Davies hefyd, wrth ysgrifennu llyfr sir Faesyfed yn 1912, Lasgwm yn ei restr o’r lleoedd lle gellid gweld meini hirion y sir.[[cite:" + _WG + "," + _DVA + "]]"),
    ("Williams went on to a castle. On a farm whose name is left unfinished in his book, ‘Llwyn-y—’, stood Brynllys Castle, whose foundations still remained, with fields beside it called the castle meadow and the castle field. He judged it a point ‘extremely well chosen to guard the narrow defile leading from the village of Clâscwm to the river Edw’.[[cite:" + _WG + "]]",
     "Aeth Williams yn ei flaen at gastell. Ar fferm y gadawyd ei henw ar ei hanner yn ei lyfr, ‘Llwyn-y—’, safai Castell Brynllys, a’i sylfeini’n aros o hyd, a chaeau gerllaw a elwid dôl y castell a chae’r castell. Barnodd ei fod yn fan wedi’i ddewis yn dda iawn i warchod y bwlch cul sy’n arwain o bentref Clâscwm i afon Edw.[[cite:" + _WG + "]]"),

    ("## Dewi’s Church in Elfael",
     "## Eglwys Dewi yn Elfael"),
    ("Glascwm lies in Elfael, the old cantref of south Radnorshire, which Lloyd described as a region of grassy highlands. Its most notable ancient church, he wrote, was Glascwm, ‘one of the greater Dewi churches’, founded, as was believed, by the saint himself. In Rhygyfarch’s Life of Dewi, Glascwm is among the places where the saint founded his monasteries.[[cite:" + _LLOYD + "," + _RHY + "]]",
     "Mae Glasgwm yn Elfael, hen gantref de sir Faesyfed, a ddisgrifiwyd gan Lloyd fel gwlad o ucheldir glaswelltog. Pennaf o’i hen eglwysi, meddai, oedd Glasgwm, un o eglwysi mawr Dewi, a sefydlwyd, yn ôl y gred, gan y sant ei hun. Ym Muchedd Dewi gan Rygyfarch, mae Glasgwm ymysg y lleoedd lle sefydlodd y sant ei fynachlogydd.[[cite:" + _LLOYD + "," + _RHY + "]]"),
    ("Gwynfardd Brycheiniog, singing of the churches of Dewi, called it, in Lloyd’s English, the ‘Church by the green hillside, / Towering among the thickets, a sanctuary that faileth not’. Here was kept Dewi’s portable bell, Bangu, which Gerald of Wales recorded in 1188; its story is told on the page of the saints’ bells.[[cite:" + _LLOYD + "," + _GE + "]]",
     "Galwodd Gwynfardd Brycheiniog, wrth ganu am eglwysi Dewi, hi’n ‘A glascwm ae eglwys gyr glas uynyt’; yng nghyfieithiad Saesneg Lloyd, eglwys ger y llechwedd glas, yn codi ymysg y drysni, noddfa na phalla. Yma y cedwid cloch gludadwy Dewi, Bangu, a gofnododd Gerallt Gymro yn 1188; adroddir ei hanes ar dudalen clychau’r saint.[[cite:" + _LLOYD + "," + _GE + "]]"),
    ("The parish kept its Cymraeg for a long time too. Its vicar, Mr Marsden, told Francis Kilvert of an old woman of Glascwm, lately dead, who had been the last there to speak ‘her native Radnorshire Welsh’; that story is told on the page about Radnorshire’s Cymraeg.[[cite:" + _IF + "]]",
     "Cadwodd y plwyf ei Gymraeg am amser hir hefyd. Adroddodd ei ficer, Mr Marsden, wrth Francis Kilvert am hen wraig o Lasgwm, a fu farw’n ddiweddar, a fu’r olaf yno i siarad Cymraeg brodorol Maesyfed; adroddir yr hanes hwnnw ar y dudalen am Gymraeg sir Faesyfed.[[cite:" + _IF + "]]"),

    ("## The Glascomb Hills",
     "## Bryniau Glasgwm"),
    ("R. W. Banks described the whole of this country from the highest part of the road over Radnor Forest, about 1,200 feet above the sea. To the west, he wrote, hills of ‘a very varied and picturesque outline’ ran from the Carneddau at Builth to the Llandegley rocks, ‘while the lofty ranges of the Glascomb Hills, in part clad with heather, and the Forest of Colwyn, bare of all but herbage, shut it in on the east’.[[cite:" + _BK + "]]",
     "Disgrifiodd R. W. Banks y wlad hon i gyd o ran uchaf y ffordd dros Fforest Clud, tua 1,200 troedfedd uwchben y môr. I’r gorllewin, meddai, rhedai bryniau amrywiol a hardd eu llun o’r Carneddau ger Llanfair-ym-Muallt hyd at greigiau Llandeglau, a bryniau uchel Glasgwm, rhannau ohonynt dan rug, a Fforest Colwyn, heb ddim arni ond glaswellt, yn cau’r dyffryn ar y dwyrain.[[cite:" + _BK + "]]"),
    ("Further down the valley, he wrote, the mound of Penarth ‘overlooks the approaches by the narrow defiles of the Glascomb valley and lower valley of the Edwy’. The stones on this page belong to those same uplands: the Court stones on the slopes of Gilwern, the Cwm stone on its terrace, Cwm-Maerdy near the Fedw, and Ffrwd on its saddle near Cefnllys.[[cite:" + _BK + "," + _ALL + "]]",
     "Yn is i lawr y dyffryn, meddai, mae tomen Penarth yn edrych dros y ffyrdd i mewn drwy fylchau cul dyffryn Glasgwm a dyffryn isaf Edw. Mae meini’r dudalen hon yn perthyn i’r un ucheldir: meini Court ar lethrau Gilwern, maen Cwm ar ei deras, Cwm-Maerdy ger y Fedw, a Ffrwd ar ei gyfrwy ger Cefn-llys.[[cite:" + _BK + "," + _ALL + "]]"),

    ("## The Stones in the Story of Wales",
     "## Y Meini yn Hanes Cymru"),
    ("From the Court stone to Cwm-Maerdy is 3.8 miles, and the five monuments between them belong to one country of moorland, pasture and boggy pools in the hills of Glascwm. The people of the Bronze Age set up their stones there, alone and in a row, on terraces, knolls and saddles. Long afterwards Dewi’s church rose at Glascwm with its bell Bangu, the bishop of St Davids held the lordship of Faenor-glâs, the castles of Colwyn, Cefnllys and Crug Eryr rose on their hills, and the Cymry of the parish named every farm and bank round the stones in their own tongue: Gilwern, Cwm-Maerdy, Ffrwd and Careg-wiber. Cadw now protects all five by law, and they stand or lie where Cadw recorded them, as part of the long story of Radnorshire and of Wales.[[cite:" + _ALL + "," + _LLOYD + "," + _GE + "," + _WG + "]]",
     "O faen Court i Gwm-Maerdy mae 3.8 milltir, ac mae’r pum heneb rhyngddynt yn perthyn i un wlad o weundir, porfa a phyllau corsiog ym mryniau Glasgwm. Gosododd pobl yr Oes Efydd eu meini yno, ar eu pennau eu hunain ac mewn rhes, ar derasau, bryncynnau a chyfrwyau. Ymhell wedi hynny cododd eglwys Dewi yng Nglasgwm gyda’i chloch Bangu, daliodd esgob Tyddewi arglwyddiaeth Faenor-glâs, cododd cestyll Colwyn, Cefn-llys a Chrugerydd ar eu bryniau, ac enwodd Cymry’r plwyf bob fferm a bryn o gwmpas y meini yn eu hiaith eu hunain: Gilwern, Cwm-Maerdy, Ffrwd a Careg-wiber. Mae Cadw yn awr yn gwarchod y pump drwy’r gyfraith, ac maent yn sefyll neu’n gorwedd lle cofnododd Cadw hwy, yn rhan o hanes hir sir Faesyfed a Chymru.[[cite:" + _ALL + "," + _LLOYD + "," + _GE + "," + _WG + "]]"),

    ("-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Standing Stones of Llandrindod, Glascwm and Radnor Forest",
     "-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Meini Hirion Llandrindod, Glasgwm a Fforest Clud"),
    ("-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, the Fedw and Y Capel Stone Circles",
     "-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, y Fedw ac Y Capel: Cylchoedd Cerrig Glasgwm a Dwyriw"),
    ("-> place-stone-circles-of-radnor-and-builth.html | The Stone Circles of Radnorshire and Builth",
     "-> place-stone-circles-of-radnor-and-builth.html | Cylchoedd Cerrig Maesyfed a Buellt"),
    ("-> place-cantref-elfael.html | The Cantref of Elfael",
     "-> place-cantref-elfael.html | Cantref Elfael"),
    ("-> place-colwyn-castle.html | Colwyn Castle",
     "-> place-colwyn-castle.html | Castell Colwyn"),
    ("-> place-cefnllys-castle.html | Cefnllys Castle",
     "-> place-cefnllys-castle.html | Castell Cefnllys"),
    ("-> place-crug-eryr-castle.html | Crug Eryr Castle",
     "-> place-crug-eryr-castle.html | Castell Crugerydd"),
    ("-> story-saints-bells.html | The Hand-Bells of the Welsh Saints",
     "-> story-saints-bells.html | Clychau Llaw Saint Cymru"),
    ("-> story-radnorshire-cymraeg.html | When Radnorshire Spoke Cymraeg",
     "-> story-radnorshire-cymraeg.html | Pan Siaradai Maesyfed Gymraeg"),
    ("-> town-llandrindod-wells.html | Llandrindod Wells",
     "-> town-llandrindod-wells.html | Llandrindod"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("court-stones-and-the-standing-stones-of-glascwm", "The Court Stones and the Standing Stones of Glascwm", "Meini Court a Meini Hirion Glasgwm", "ancient", 52.20209, -3.34076,
     "Bronze Age", "stone", "",
     "Five Bronze Age monuments in the hills of Glascwm, old Radnorshire: the massive leaning Court stone and the Court stone row on Gilwern Hill, the Cwm stone, the Cwm-Maerdy stone by the Fedw and the Ffrwd stone on the Careg-wiber Bank.",
     "Pum heneb o’r Oes Efydd ym mryniau Glasgwm, hen sir Faesyfed: maen anferth Court sy’n gwyro a rhes feini Court ar Gilwern, maen Cwm, maen Cwm-Maerdy ger y Fedw a maen Ffrwd ar y Careg-wiber Bank."),
]

PHOTOS = {
 'court-stones-and-the-standing-stones-of-glascwm': ('Stone And Moorland - geograph.org.uk - 4967381.jpg', 'A great standing stone on the moorland at Court, Glascwm', 'Maen hir mawr ar y rhostir yn Court, Glasgwm', 'Chris Andrews, CC BY-SA 2.0'),
}
