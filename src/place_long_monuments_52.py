"""The fuller place pages, monuments of Wales, batch 26, part 52 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for two scheduled chambered tombs of Glamorgan: Two Burial Chambers on
Graig Fawr, Pontardulais (GM513) and Coed-y-Cwm Chambered Cairn, St Nicholas and Bonvilston (GM116). Page id
"graig-fawr-and-coed-y-cwm-tombs", pinned at Graig Fawr.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night26.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given for the two tombs) and printed
accounts read on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Llandeilo, or
Llandilo-Talybont', 'Nicholas (St.)' (Glamorgan) and 'Bonvilston'. Site cites reused by key: m46-amw-farmers
(src/place_long_monuments_46.py); m05-ward-1920 and m05-lukis-vale (src/place_long_monuments_05.py);
d2s-cadw-stlythans (src/place_long_ancient_c.py); cb29-cadw-hendy (src/place_long_castle_b29.py); cb09-cadw-loughor
(src/place_long_castle_b09.py); rr-pont and rr-hendy (src/rebecca.py); v17d7-pont-potted (src/woven_v17d.py);
oc-teilo-museum and oc-teilo-coflein (src/oldchurches.py); pm-ipea-dwb (src/person_long_modern_d.py);
g08-bbc-cymdeithas (src/proper_g08.py).
Care taken: Cadw's words for the tombs as Cadw gives them ("likely" under a single mound stays "likely"; the stone
"possible capstone" stays possible); Graig Fawr's date range is Cadw's; Coed-y-Cwm is given Cadw's "Neolithic" and
no closer range; no dig, find or old writer is claimed for either tomb, since none was found in the sources read;
Lewis's single inclined stone opposite Cottrell Lodge gate is given as his record for the parish only and is not
named as Coed-y-Cwm; Graig Fawr is placed in no parish; Iolo Morganwg's word on Court y Carw and the word of Owen
Pughe and other writers on Loughor are each given to their own writers, as Lewis gives them.
Distances from lat/lon (Cadw: Graig Fawr 51.73727, -4.01647; Coed-y-Cwm 51.45564, -3.32400; site places: Hendy
Castle 51.7107, -4.04918; Loughor Castle 51.66221, -4.07711; Carn Llechart 51.73990, -3.88902; Maen Ceti 51.594,
-4.180; Parc le Breos 51.58819, -4.11277; Tinkinswood 51.452, -3.308; St Lythans 51.443, -3.295; St Fagans Castle
51.4864, -3.269): Graig Fawr to Hendy Castle 2.3 miles SW (217), to Loughor Castle 5.8 SSW (207), to Carn Llechart
5.5 E (88), to Maen Ceti 12.1 SW (215), to Parc le Breos 11.1 SSW (202), to Coed-y-Cwm 35.5 ESE (123); Coed-y-Cwm
to Tinkinswood 0.7 ESE (110; the cairn lies WNW of Tinkinswood), to St Lythans 1.5 SE (125; the cairn lies NW of
St Lythans), to St Fagans Castle 3.2 NE (48; the cairn lies SW of the castle).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m52-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"

_GF = "m52-cadw-graigfawr"
_CY = "m52-cadw-coedycwm"
_BOTH = _GF + "," + _CY
_LL = "m52-lewis-llandeilo"
_LN = "m52-lewis-stnicholas"
_LB = "m52-lewis-bonvilston"
_AF = "m46-amw-farmers"
_WD = "m05-ward-1920"
_LK = "m05-lukis-vale"
_SL = "d2s-cadw-stlythans"
_HC = "cb29-cadw-hendy"
_LC = "cb09-cadw-loughor"
_RP = "rr-pont"
_RH = "rr-hendy"
_PP = "v17d7-pont-potted"
_TM = "oc-teilo-museum"
_TC = "oc-teilo-coflein"
_PE = "pm-ipea-dwb"
_CI = "g08-bbc-cymdeithas"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_GF] = src(
    "Cadw: GM513", "Cadw: GM513", "Two Burial Chambers on Graig Fawr, Pontardulais, scheduled monument GM513", *_CADW,
    "Cadw’s description: two chambered tombs of the Neolithic (c. 4,400–2,900 BC), less than 3 m apart, likely under a single mound. Tomb A has two chambers of large upright stones, with a possible capstone nearby. Tomb B has two chambers, one of upright stones, the other of boulder walling.",
    "Disgrifiad Cadw: dau feddrod siambr o’r cyfnod Neolithig (tua 4,400–2,900 CC), llai na 3 m oddi wrth ei gilydd, dan un twmpath yn ôl pob tebyg. Mae gan Feddrod A ddwy siambr o feini mawr unionsyth, a maen capan posibl gerllaw. Mae gan Feddrod B ddwy siambr, un o feini unionsyth a’r llall o walio clogfeini.",
    url=_AM + "131894-two-burial-chambers-on-graig-fawr-pontardulais")
CITES[_CY] = src(
    "Cadw: GM116", "Cadw: GM116", "Coed-y-Cwm Chambered Cairn, St Nicholas and Bonvilston, scheduled monument GM116", *_CADW,
    "Cadw’s description: a Neolithic chambered tomb. The ruined chamber is one large stone with two smaller stones south of it. The large stone is pitted, about 2.7 m long, up to 1 m wide and up to 0.9 m thick; it tilts to the south-west and is propped on its north-eastern side by small stones, one at the south end larger.",
    "Disgrifiad Cadw: beddrod siambr Neolithig. Maen mawr yw’r siambr adfeiliedig, gyda dau faen llai i’r de ohono. Mae’r maen mawr yn dyllog, tua 2.7 m o hyd, hyd at 1 m o led a hyd at 0.9 m o drwch; mae’n gogwyddo tua’r de-orllewin ac wedi’i bropio ar ei ochr ogledd-ddwyreiniol gan gerrig bach, un yn y pen deheuol yn fwy.",
    url=_AM + "129040-coed-y-cwm-chambered-cairn-st-nicholas-and-bonvilston")
CITES[_LL] = src(
    "Lewis, Topographical Dictionary (1834): Llandeilo Talybont", "Lewis, Topographical Dictionary (1834): Llandeilo Tal-y-bont",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llandeilo, or Llandilo-Talybont’", *_LEWIS,
    "‘LLANDEILO, or LLANDILO-TALYBONT, a parish in the hundred of Swansea, county of Glamorgan … 8½ miles (N. W. by N.) from Swansea, containing 1253 inhabitants. The village is pleasantly situated on the river Loughor, which here forms a boundary between the counties of Carmarthen and Glamorgan, and on the turnpike road through Pontardulas to Swansea.’ The river ‘at high tides is navigable to the church’ and brings limestone in small craft, ‘burnt as a manure’; the parish is within the coal basin of South Wales, the mines worked ‘only for the supply of the inhabitants’; the church dedicated to St Teilo, ‘from which circumstance the parish takes its name’; places of worship for Independents and Welsh Calvinistic and Wesleyan Methodists; about two hundred yards from the Loughor ‘is a tumulus, called by the inhabitants Banc Llwyn y Domen: it is surrounded by a trench’; at Court y Carw ‘was anciently a small monastery, dependent on the abbey of Cadoxton near Neath’; according to Edward Williams of Flemingston, ‘the Bard of Glamorganshire’, this was the birthplace of St Patrick, while Owen Pugh and other writers refer it to Loughor, a mile and a half away; at Glynloughor ‘was born Ieuan Lawdden, the most celebrated poet of his time’, for many years curate of Machynlleth, who retired to his native village, ‘where he died and was buried’.",
    "‘LLANDEILO, or LLANDILO-TALYBONT’, plwyf yng nghantref Abertawe, sir Forgannwg, 8½ milltir (G.O. wrth G.) o Abertawe, â 1253 o drigolion. Saif y pentref ar afon Llwchwr, sydd yma’n ffin rhwng siroedd Caerfyrddin a Morgannwg, ac ar y ffordd dyrpeg drwy Bontarddulais i Abertawe. Ar lanw uchel gellir hwylio’r afon hyd at yr eglwys, a daw calch mewn cychod bach, a’i losgi’n wrtaith; mae’r plwyf ym maes glo’r De, a’r pyllau’n cael eu gweithio i gyflenwi’r trigolion yn unig; mae’r eglwys wedi’i chysegru i Sant Teilo, ac o hynny y daw enw’r plwyf; mannau addoli i’r Annibynwyr ac i’r Methodistiaid Calfinaidd a Wesleaidd Cymraeg; tua dau gan llath o Lwchwr mae twmpath a elwir gan y trigolion yn Banc Llwyn y Domen, â ffos o’i gwmpas; yng Nghwrt y Carw gynt roedd mynachlog fach yn dibynnu ar abaty Llangatwg ger Castell-nedd; yn ôl Edward Williams o Drefflemin, ‘the Bard of Glamorganshire’, dyma fan geni Sant Padrig, tra bo Owen Pughe ac awduron eraill yn ei roi yng Nghasllwchwr, filltir a hanner i ffwrdd; yng Nglyn Llwchwr y ganed Ieuan Lawdden, ‘the most celebrated poet of his time’, curad Machynlleth am flynyddoedd lawer, a ddychwelodd i’w bentref genedigol, lle bu farw ac y’i claddwyd.",
    url=_IA + "topographicaldic12lewi")
CITES[_LN] = src(
    "Lewis, Topographical Dictionary (1834): St Nicholas", "Lewis, Topographical Dictionary (1834): Sain Nicolas",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Nicholas (St.)’, Glamorgan", *_LEWIS,
    "‘NICHOLAS (ST.), a parish in the hundred of Dinas-Powis, county of Glamorgan … 6 miles (W. by S.) from Cardiff, containing 351 inhabitants’; it ‘takes its name from the dedication of its church’, on the turnpike road from Cardiff to Swansea, ‘a considerable tract of arable and pasture land’, nearly all enclosed and cultivated; Dyfryn House, formerly the seat of the ancient family of Price, then of the Hon. William Booth Grey, about a mile south of the village; Cottrel, the residence of Admiral Sir Charles Tyler, with a view of the Vale of Ely and Hensol castle; fairs for cattle and sheep on 19 May, 21 August and 17 December, and the petty sessions for the hundred; places of worship for Baptists and Welsh Calvinistic Methodists; ‘On the right of the road leading from the village to Dyfryn House is an ancient cromlech, said to be the largest monument of the kind in the kingdom: it consists of large flat stones nearly six feet in height, enclosing an area of seventeen feet in length and thirteen in breadth, upon which rests a table stone, twenty-four feet long, and varying in breadth from seventeen to ten feet. In a field by the road side, immediately opposite to Cottrel Lodge gate, is a single stone of the same origin, lying in an inclined position.’",
    "‘NICHOLAS (ST.)’, plwyf yng nghantref Dinas Powys, sir Forgannwg, 6 milltir (Gn. wrth D.) o Gaerdydd, â 351 o drigolion; cymer ei enw o gysegriad ei eglwys, ar y ffordd dyrpeg o Gaerdydd i Abertawe, darn sylweddol o dir âr a phorfa, bron y cyfan wedi’i gau a’i drin; Tŷ Dyffryn, gynt cartref hen deulu Price, yna’r Anrh. William Booth Grey, tua milltir i’r de o’r pentref; Cotrel, cartref y Llyngesydd Syr Charles Tyler, â golygfa o Fro Elái a chastell Hensol; ffeiriau gwartheg a defaid ar 19 Mai, 21 Awst ac 17 Rhagfyr, a’r sesiynau bach ar gyfer y cantref; mannau addoli i’r Bedyddwyr a’r Methodistiaid Calfinaidd Cymraeg; ar y dde i’r ffordd o’r pentref i Dŷ Dyffryn mae hen gromlech, ‘said to be the largest monument of the kind in the kingdom’, o feini mawr gwastad bron chwe throedfedd o uchder yn amgáu llecyn dwy droedfedd ar bymtheg o hyd a thair ar ddeg o led, a maen bwrdd pedair troedfedd ar hugain o hyd arnynt, rhwng dwy droedfedd ar bymtheg a deg o led. Mewn cae ar ochr y ffordd, yn union gyferbyn â giât Porthordy Cotrel, mae un maen o’r un tarddiad yn gorwedd ar ogwydd.",
    url=_IA + "topographicaldic12lewi")
CITES[_LB] = src(
    "Lewis, Topographical Dictionary (1834): Bonvilston", "Lewis, Topographical Dictionary (1834): Tresimwn",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Bonvilston, otherwise Bolston’", *_LEWIS,
    "‘BONVILSTON, otherwise BOLSTON, a parish in the hundred of Dinas-Powis, county of Glamorgan … 4 miles (E.) from Cowbridge, on the road to Cardiff, containing 247 inhabitants’; the village ‘ornamented with several neat cottages, and with the ancient residence of the family of Bassett’; ‘Limestone of good quality abounds in the parish’; the church dedicated to St Mary; ‘There is said to have been formerly a castle here, the site of which is still pointed out’.",
    "‘BONVILSTON, otherwise BOLSTON’, plwyf yng nghantref Dinas Powys, sir Forgannwg, 4 milltir (Dn.) o’r Bont-faen, ar y ffordd i Gaerdydd, â 247 o drigolion; y pentref wedi’i harddu â sawl bwthyn taclus ac â hen gartref teulu Bassett; mae digon o galchfaen da yn y plwyf; mae’r eglwys wedi’i chysegru i Fair; dywedir bod castell yma gynt, a dangosir ei safle o hyd.",
    url=_IA + "topographicaldic11lewi")


# ---------- the page ----------
LONG["graig-fawr-and-coed-y-cwm-tombs"] = _page([
    ("Two chambered tombs of the first farmers of Wales share this page, at the two ends of Glamorgan. In the west, on Graig Fawr by Pontarddulais, near the river Loughor where Glamorgan meets Carmarthenshire, lie two burial chambers side by side. In the east, in the Vale of Glamorgan between St Nicholas and Bonvilston, lies the ruined chamber of Coed-y-Cwm, less than a mile from the great tomb of Tinkinswood. The two places are 35.5 miles apart, but both belong to the age of the first farmers.[[cite:" + _BOTH + "]]",
     "Mae dau feddrod siambr o waith ffermwyr cyntaf Cymru yn rhannu’r dudalen hon, ar ddau ben Morgannwg. Yn y gorllewin, ar Graig Fawr ger Pontarddulais, yn agos at afon Llwchwr lle mae Morgannwg yn cwrdd â Sir Gaerfyrddin, mae dwy siambr gladdu ochr yn ochr. Yn y dwyrain, ym Mro Morgannwg rhwng Sain Nicolas a Thresimwn, mae siambr adfeiliedig Coed-y-cwm, lai na milltir o feddrod mawr Tinkinswood. Mae’r ddau le 35.5 milltir oddi wrth ei gilydd, ond perthyn y ddau i oes y ffermwyr cyntaf.[[cite:" + _BOTH + "]]"),
    ("Cadw lists the pair on Graig Fawr as GM513 and the cairn at Coed-y-Cwm as GM116. Both are Neolithic, from the age when farming came to Wales. I give them here one at a time, with what Cadw has recorded of each, and with the country round them as the old writers described it: the Loughor and its bridges, its church and its poets in the west, and in the east the farms and great houses of the Vale, where the stones of Tinkinswood and St Lythans stand close by.[[cite:" + _BOTH + "]]",
     "Mae Cadw yn rhestru’r pâr ar Graig Fawr fel GM513 a’r garnedd yng Nghoed-y-cwm fel GM116. Mae’r ddau’n Neolithig, o’r oes pan ddaeth ffermio i Gymru. Rwy’n eu rhoi yma fesul un, gyda’r hyn a gofnododd Cadw am bob un, a chyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: Llwchwr a’i phontydd, ei heglwys a’i beirdd yn y gorllewin, ac yn y dwyrain ffermydd a phlastai’r Fro, lle saif meini Tinkinswood a Llwyneliddon gerllaw.[[cite:" + _BOTH + "]]"),
    ("|| Kind | Neolithic chambered tombs: two side by side on Graig Fawr, one ruined chamber at Coed-y-Cwm[[cite:" + _BOTH + "]]",
     "|| Math | Beddrodau siambr Neolithig: dau ochr yn ochr ar Graig Fawr, un siambr adfeiliedig yng Nghoed-y-cwm[[cite:" + _BOTH + "]]"),
    ("|| Monuments | Two Burial Chambers on Graig Fawr, Pontarddulais (GM513); Coed-y-Cwm Chambered Cairn, St Nicholas and Bonvilston (GM116)[[cite:" + _BOTH + "]]",
     "|| Henebion | Dwy Siambr Gladdu ar Graig Fawr, Pontarddulais (GM513); Carnedd Siambr Coed-y-cwm, Sain Nicolas a Thresimwn (GM116)[[cite:" + _BOTH + "]]"),
    ("|| Where | Graig Fawr by Pontarddulais, near the Loughor, Swansea; Coed-y-Cwm in the Vale of Glamorgan, 0.7 miles west-north-west of Tinkinswood[[cite:" + _BOTH + "]]",
     "|| Ble | Graig Fawr ger Pontarddulais, yn agos at Lwchwr, Abertawe; Coed-y-cwm ym Mro Morgannwg, 0.7 milltir i’r gorllewin-gogledd-orllewin o Tinkinswood[[cite:" + _BOTH + "]]"),
    ("|| Date | Graig Fawr Neolithic, c. 4,400–2,900 BC; Coed-y-Cwm Neolithic (Cadw)[[cite:" + _BOTH + "]]",
     "|| Dyddiad | Graig Fawr Neolithig, tua 4,400–2,900 CC; Coed-y-cwm Neolithig (Cadw)[[cite:" + _BOTH + "]]"),
    ("|| Sizes | Graig Fawr: two tombs less than 3 m apart; Coed-y-Cwm: the large stone about 2.7 m long, up to 1 m wide and 0.9 m thick (Cadw)[[cite:" + _BOTH + "]]",
     "|| Maint | Graig Fawr: dau feddrod llai na 3 m oddi wrth ei gilydd; Coed-y-cwm: y maen mawr tua 2.7 m o hyd, hyd at 1 m o led a 0.9 m o drwch (Cadw)[[cite:" + _BOTH + "]]"),

    ("## Where Are the Tombs on Graig Fawr?",
     "## Ble Mae’r Beddrodau ar Graig Fawr?"),
    ("Pontarddulais lies by the river Loughor, on the old road to Swansea. Its name is plain Cymraeg (Welsh): pont, a bridge, ar, on, and Dulais, the name of the stream, so that the town is the bridge on the Dulais. Samuel Lewis, writing in 1834, named the turnpike road ‘through Pontardulas to Swansea’, and the river Loughor below it, ‘which here forms a boundary between the counties of Carmarthen and Glamorgan’.[[cite:" + _LL + "]]",
     "Saif Pontarddulais ger afon Llwchwr, ar yr hen ffordd i Abertawe. Cymraeg plaen yw ei henw, yn glir i unrhyw un sy’n medru’r iaith: pont, yr arddodiad ar, a Dulais, enw’r nant, fel mai’r dref yw’r bont ar Ddulais. Enwodd Samuel Lewis, yn ysgrifennu yn 1834, y ffordd dyrpeg drwy Bontarddulais i Abertawe, ac afon Llwchwr islaw iddi, sydd yma’n ffin rhwng siroedd Caerfyrddin a Morgannwg.[[cite:" + _LL + "]]"),
    ("!! mon-graig-fawr-hill", "!! mon-graig-fawr-hill"),
    ("The two burial chambers lie on Graig Fawr, on the Glamorgan side of the river, and Cadw names them from Pontarddulais. Graig is craig, a rock or crag, softened after the article as Cymraeg does, and fawr is mawr, great: the great crag. Hendy Castle, the small square earthwork on the bank of the Loughor at Hendy, is 2.3 miles to the south-west, across the river in Carmarthenshire.[[cite:" + _GF + "," + _HC + "]]",
     "Mae’r ddwy siambr gladdu ar Graig Fawr, ar ochr Morgannwg i’r afon, ac mae Cadw yn eu henwi o Bontarddulais. Craig yw graig, sef clogwyn neu graig, wedi’i threiglo’n feddal fel y gwna’r Gymraeg ar ôl y fannod, a mawr yw fawr: y graig fawr. Mae Castell yr Hendy, y gwrthglawdd bach sgwâr ar lan Llwchwr yn yr Hendy, 2.3 milltir i’r de-orllewin, dros yr afon yn Sir Gaerfyrddin.[[cite:" + _GF + "," + _HC + "]]"),
    ("Further down the river, Loughor Castle is 5.8 miles to the south-south-west, on the Loughor estuary. Cadw records that the castle commanded what was once a low-tide fording point across the estuary, that the Romans had built their fort of Leucarum on the same site a thousand years before, and that a twelfth-century earthwork castle there was burnt by the Welsh in 1151. Eastward, over the hills, the tombs of Carn Llechart above the Tawe lie 5.5 miles away.[[cite:" + _LC + "," + _GF + "]]",
     "Ymhellach i lawr yr afon, mae Castell Casllwchwr 5.8 milltir i’r de-dde-orllewin, ar aber Llwchwr. Mae Cadw yn cofnodi i’r castell reoli’r hyn a fu unwaith yn rhyd ar lanw isel ar draws yr aber, i’r Rhufeiniaid godi eu caer Leucarum ar yr un safle fil o flynyddoedd ynghynt, ac i gastell pridd o’r ddeuddegfed ganrif yno gael ei losgi gan y Cymry yn 1151. Tua’r dwyrain, dros y bryniau, mae beddrodau Carn Llechart uwchben Tawe 5.5 milltir i ffwrdd.[[cite:" + _LC + "," + _GF + "]]"),

    ("## What Is on Graig Fawr?",
     "## Beth Sydd ar Graig Fawr?"),
    ("Cadw records two chambered tombs of the Neolithic on Graig Fawr, which it dates to about 4,400 to 2,900 BC. They lie less than 3 metres apart, and in Cadw’s reading they were likely raised under a single mound. So Graig Fawr is likely one mound holding two tombs, and each tomb holds two chambers.[[cite:" + _GF + "]]",
     "Mae Cadw yn cofnodi dau feddrod siambr o’r cyfnod Neolithig ar Graig Fawr, ac yn eu dyddio i tua 4,400 i 2,900 CC. Maent lai na 3 metr oddi wrth ei gilydd, ac yn narlleniad Cadw fe’u codwyd dan un twmpath yn ôl pob tebyg. Felly mae Graig Fawr yn ôl pob tebyg yn un twmpath yn dal dau feddrod, ac mae pob beddrod yn dal dwy siambr.[[cite:" + _GF + "]]"),
    ("Cadw calls the two Tomb A and Tomb B. Tomb A has two chambers built of large upright stones, the walls of the tomb set on edge in the ground, and near it lies a stone that may be its capstone, the great flat stone that roofed a chamber of this kind. Tomb B has two chambers as well, but they are built in two ways: one of upright stones like those of Tomb A, the other of boulder walling, boulders laid to make its sides.[[cite:" + _GF + "]]",
     "Mae Cadw yn galw’r ddau’n Feddrod A a Beddrod B. Mae gan Feddrod A ddwy siambr wedi’u codi o feini mawr unionsyth, waliau’r beddrod wedi’u gosod ar eu hymyl yn y ddaear, a gerllaw mae maen a allai fod yn faen capan iddo, y maen mawr gwastad a fyddai’n do i siambr o’r math hwn. Mae gan Feddrod B ddwy siambr hefyd, ond maent wedi’u codi mewn dwy ffordd: un o feini unionsyth fel rhai Beddrod A, a’r llall o walio clogfeini, clogfeini wedi’u gosod i wneud ei hochrau.[[cite:" + _GF + "]]"),
    ("That gives four chambers in all on the one site, two in each tomb, built with both great slabs and laid boulders. It is a careful piece of work by people who knew how to raise a stone chamber and how to wall one. The stones are still there to read: the upright slabs of Tomb A, the possible capstone beside them, and the two different chambers of Tomb B.[[cite:" + _GF + "]]",
     "Mae hynny’n rhoi pedair siambr i gyd ar yr un safle, dwy ym mhob beddrod, wedi’u codi â slabiau mawr ac â chlogfeini wedi’u gosod. Mae’n waith gofalus gan bobl a wyddai sut i godi siambr gerrig a sut i’w walio. Mae’r meini yno o hyd i’w darllen: slabiau unionsyth Beddrod A, y maen capan posibl wrth eu hochr, a dwy siambr wahanol Beddrod B.[[cite:" + _GF + "]]"),

    ("## Who Raised These Tombs?",
     "## Pwy a Gododd y Beddrodau Hyn?"),
    ("The builders of Graig Fawr and Coed-y-Cwm were among the first farmers of Wales. Amgueddfa Cymru – Museum Wales dates the coming of farming to about 6,000 years ago. These people cleared the woodland with axes and fire, and kept animals, among them small brown sheep like the Soay sheep of today. A sheep bone from the tomb of Penywyrlod in Breconshire has been dated to about 3750 BC.[[cite:" + _AF + "]]",
     "Roedd adeiladwyr Graig Fawr a Choed-y-cwm ymhlith ffermwyr cyntaf Cymru. Mae Amgueddfa Cymru yn dyddio dyfodiad ffermio i tua 6,000 o flynyddoedd yn ôl. Cliriodd y bobl hyn y coed â bwyeill a thân, a chadw anifeiliaid, yn eu plith defaid bach brown fel defaid Soay heddiw. Mae asgwrn dafad o feddrod Penywyrlod ym Mrycheiniog wedi’i ddyddio i tua 3750 CC.[[cite:" + _AF + "]]"),
    ("They raised their tombs of stone for their dead, and they built them to last. A great tomb asked for many hands to drag and lift its stones. The tombs of Glamorgan, from the Loughor to the Vale, are the mark that these first farmers left on the country, and they still stand in the fields and on the hills that the farmers worked.[[cite:" + _AF + "," + _BOTH + "]]",
     "Codasant eu beddrodau o gerrig i’w meirw, a’u codi i bara. Roedd beddrod mawr yn gofyn llawer pâr o ddwylo i lusgo a chodi ei feini. Beddrodau Morgannwg, o Lwchwr i’r Fro, yw’r ôl a adawodd y ffermwyr cyntaf hyn ar y wlad, ac maent yn sefyll o hyd yn y caeau ac ar y bryniau a weithiodd y ffermwyr.[[cite:" + _AF + "," + _BOTH + "]]"),

    ("## The Parish of St Teilo on the Loughor",
     "## Plwyf Sant Teilo ar Lan Llwchwr"),
    ("Beside Pontarddulais, on the Glamorgan bank, lay the old parish of Llandeilo Talybont. Lewis gave it 1,253 inhabitants in 1834 and set its village ‘pleasantly situated on the river Loughor’. The river, he wrote, ‘at high tides is navigable to the church’, and small craft brought limestone up it, to be burnt as a manure for the farms. The parish lay within the coal basin of South Wales, but its mines were worked ‘only for the supply of the inhabitants’.[[cite:" + _LL + "]]",
     "Wrth ymyl Pontarddulais, ar lan Morgannwg, roedd hen blwyf Llandeilo Tal-y-bont. Rhoddodd Lewis 1,253 o drigolion iddo yn 1834 a gosod ei bentref yn hyfryd ar afon Llwchwr. Gellid hwylio’r afon, ysgrifennodd, hyd at yr eglwys ar lanw uchel, a deuai cychod bach â chalch i fyny’r afon, i’w losgi’n wrtaith i’r ffermydd. Roedd y plwyf ym maes glo’r De, ond gweithid ei byllau i gyflenwi’r trigolion yn unig.[[cite:" + _LL + "]]"),
    ("The church was dedicated to St Teilo, ‘from which circumstance the parish takes its name’. The Royal Commission records a thirteenth-century church that stood on a bend of the river near Pontarddulais, with exceptionally important wall paintings, among them texts in blackletter, Welsh in the nave and English in the chancel. The Commission recorded the paintings before the church was taken down and built again at St Fagans.[[cite:" + _LL + "," + _TC + "]]",
     "Roedd yr eglwys wedi’i chysegru i Sant Teilo, ac o hynny y daw enw’r plwyf. Mae’r Comisiwn Brenhinol yn cofnodi eglwys o’r drydedd ganrif ar ddeg a safai ar dro yn yr afon ger Pontarddulais, â murluniau eithriadol o bwysig, yn eu plith destunau mewn llythrennau du, Cymraeg yn y corff a Saesneg yn y gangell. Cofnododd y Comisiwn y murluniau cyn i’r eglwys gael ei thynnu i lawr a’i chodi eto yn Sain Ffagan.[[cite:" + _LL + "," + _TC + "]]"),
    ("Amgueddfa Cymru moved the church to St Fagans in 1984 and 1985 and opened it to the public in 2007. It stands there refurbished as it may have appeared about 1530, with a rood screen and loft, altars, carvings and brightly coloured paintings on all its walls. So the church of St Teilo, which stood on a bend of the Loughor, now stands in the national museum of Welsh life at the far end of Glamorgan.[[cite:" + _TM + "]]",
     "Symudodd Amgueddfa Cymru’r eglwys i Sain Ffagan yn 1984 ac 1985 a’i hagor i’r cyhoedd yn 2007. Saif yno wedi’i hadnewyddu fel yr oedd o bosibl tua 1530, â chroglen a chroglofft, allorau, cerfiadau a murluniau lliwgar ar ei holl waliau. Felly mae eglwys Sant Teilo, a safai ar dro yn afon Llwchwr, bellach yn sefyll yn amgueddfa genedlaethol bywyd Cymru ym mhen arall Morgannwg.[[cite:" + _TM + "]]"),

    ("## Saints, Poets and an Old Mound by the River",
     "## Seintiau, Beirdd a Hen Dwmpath ger yr Afon"),
    ("Lewis gathered the parish’s memories as well as its trade. At Court y Carw, he wrote, ‘was anciently a small monastery, dependent on the abbey of Cadoxton near Neath’. Edward Williams of Flemingston, Iolo Morganwg, ‘commonly known’, Lewis wrote, ‘as the Bard of Glamorganshire’, held that Court y Carw was the birthplace of St Patrick, the apostle of Ireland. Lewis added that Owen Pughe and other writers placed Patrick’s birth at Loughor, a mile and a half away.[[cite:" + _LL + "]]",
     "Casglodd Lewis atgofion y plwyf yn ogystal â’i fasnach. Yng Nghwrt y Carw, ysgrifennodd, roedd gynt fynachlog fach yn dibynnu ar abaty Llangatwg ger Castell-nedd. Daliai Edward Williams o Drefflemin, Iolo Morganwg, a elwid yn gyffredin, meddai Lewis, yn ‘the Bard of Glamorganshire’, mai Cwrt y Carw oedd man geni Sant Padrig, apostol Iwerddon. Ychwanegodd Lewis fod Owen Pughe ac awduron eraill yn gosod genedigaeth Padrig yng Nghasllwchwr, filltir a hanner i ffwrdd.[[cite:" + _LL + "]]"),
    ("The parish had its poet too. At Glynloughor, Lewis wrote, ‘was born Ieuan Lawdden, the most celebrated poet of his time’. He served for many years as curate of Machynlleth, and towards the close of his life he came home to his native village, ‘where he died and was buried’. Lewis also noted a mound about two hundred yards from the Loughor, ‘called by the inhabitants Banc Llwyn y Domen’, with a trench round it, which was ‘supposed to have been thrown up for the purpose of defending the passage of the river’.[[cite:" + _LL + "]]",
     "Roedd gan y plwyf ei fardd hefyd. Yng Nglyn Llwchwr, ysgrifennodd Lewis, y ganed Ieuan Lawdden, ‘the most celebrated poet of his time’. Bu’n gurad Machynlleth am flynyddoedd lawer, a thua diwedd ei oes daeth adref i’w bentref genedigol, lle bu farw ac y’i claddwyd. Nododd Lewis hefyd dwmpath tua dau gan llath o Lwchwr, a elwid gan y trigolion yn Banc Llwyn y Domen, â ffos o’i gwmpas, a thybid, meddai, iddo gael ei godi i amddiffyn y groesfan dros yr afon.[[cite:" + _LL + "]]"),
    ("The Loughor itself was the pride of the valley. Ivor Griffiths, the local historian of Pontarddulais, records that the river was famous for its fishing, and that its fishermen boasted that their fish beat those of the Tywi and the Teifi. Lewis counted places of worship for the Independents and for the Welsh Calvinistic and Wesleyan Methodists, in a parish of farms, fishermen and the river trade in lime.[[cite:" + _PP + "," + _LL + "]]",
     "Llwchwr ei hun oedd balchder y dyffryn. Mae Ivor Griffiths, hanesydd lleol Pontarddulais, yn cofnodi bod yr afon yn enwog am ei physgota, a bod ei physgotwyr yn honni bod eu pysgod yn well na rhai Tywi a Theifi. Cyfrifodd Lewis fannau addoli i’r Annibynwyr ac i’r Methodistiaid Calfinaidd a Wesleaidd Cymraeg, mewn plwyf o ffermydd, pysgotwyr a masnach galch yr afon.[[cite:" + _PP + "," + _LL + "]]"),

    ("## Pontarddulais in the Years of Rebecca and After",
     "## Pontarddulais yn Oes Beca a Wedyn"),
    ("The road through Pontarddulais brought the Rebecca Riots to its gate. On the night of 6 September 1843, Jack Hughes of Tŷ Isha near Tumble led an attack on the Hendy and Pontarddulais toll gates. Captain Charles Frederick Napier, chief constable of Glamorgan, lay in wait with eight police officers and three magistrates, and the police fired volleys into the crowd at the gate. Ivor Griffiths calls it the first and only pitched battle between the Rebeccaites and the civil forces.[[cite:" + _RP + "]]",
     "Daeth y ffordd drwy Bontarddulais â Helyntion Beca at ei chlwyd. Ar noson 6 Medi 1843, arweiniodd Jac Hughes o Dŷ Isha ger y Tymbl ymosodiad ar glwydi’r Hendy a Phontarddulais. Arhosai’r Capten Charles Frederick Napier, prif gwnstabl Morgannwg, amdanynt gydag wyth heddwas a thri ynad, a thaniodd yr heddlu foleau i’r dyrfa wrth y glwyd. Geilw Ivor Griffiths hi’r gyntaf a’r unig frwydr agored rhwng y Becaiaid a’r awdurdodau.[[cite:" + _RP + "]]"),
    ("Jack Hughes, his arm shattered by a pistol shot, was taken with David Jones and John Hugh. A few nights later the tollhouse at the Hendy gate was set alight, and its keeper, Sarah Williams, was killed. The inquest was held on Monday 11 September 1843 at the Black Horse in Pontarddulais, an inn built in 1835 in front of the older house of the same name.[[cite:" + _RP + "," + _RH + "," + _PP + "]]",
     "Daliwyd Jac Hughes, a’i fraich wedi’i chwalu gan ergyd pistol, gyda David Jones a John Hugh. Ychydig nosweithiau’n ddiweddarach rhoddwyd tollty clwyd yr Hendy ar dân, a lladdwyd ei geidwad, Sarah Williams. Cynhaliwyd y cwest ddydd Llun 11 Medi 1843 yn y Black Horse ym Mhontarddulais, tafarn a godwyd yn 1835 o flaen yr hen dŷ o’r un enw.[[cite:" + _RP + "," + _RH + "," + _PP + "]]"),
    ("Industry came to the valley after the riots. Griffiths records that in 1866 the Hendy Iron and Tinplate Works was built, bringing people from all parts of the country, and more tinplate works followed in 1872, 1874 and 1880. And on 4 August 1962 a motion passed at Plaid Cymru’s summer school in Pontarddulais brought Cymdeithas yr Iaith Gymraeg, the Welsh Language Society, into being. The town below Graig Fawr has a long record in the story of Wales.[[cite:" + _PP + "," + _CI + "]]",
     "Daeth diwydiant i’r dyffryn ar ôl yr helyntion. Mae Griffiths yn cofnodi i Waith Haearn a Thunplat yr Hendy gael ei godi yn 1866, gan ddenu pobl o bob rhan o’r wlad, a dilynodd rhagor o weithfeydd tunplat yn 1872, 1874 ac 1880. Ac ar 4 Awst 1962 daeth Cymdeithas yr Iaith Gymraeg i fod wedi i gynnig gael ei basio yn ysgol haf Plaid Cymru ym Mhontarddulais. Mae gan y dref islaw Graig Fawr hanes hir yn stori Cymru.[[cite:" + _PP + "," + _CI + "]]"),

    ("## Graig Fawr and the Tombs of Gower and the Tawe",
     "## Graig Fawr a Beddrodau Gŵyr a Thawe"),
    ("Graig Fawr is one of a family of tombs in the west of Glamorgan. Carn Llechart, 5.5 miles to the east above the Tawe, and its neighbour Pen-yr-Alltwen are told on their own page. To the south-west, across the Loughor estuary, lie the great tombs of Gower: Maen Ceti, Arthur’s Stone on Cefn Bryn, 12.1 miles away, and Parc le Breos, 11.1 miles to the south-south-west, each with its own page, and the other tombs of the peninsula on theirs.[[cite:" + _GF + "]]",
     "Mae Graig Fawr yn un o deulu o feddrodau yng ngorllewin Morgannwg. Adroddir hanes Carn Llechart, 5.5 milltir i’r dwyrain uwchben Tawe, a’i chymydog Pen-yr-Alltwen ar eu tudalen eu hunain. I’r de-orllewin, dros aber Llwchwr, mae beddrodau mawr Gŵyr: Maen Ceti ar Gefn Bryn, 12.1 milltir i ffwrdd, a Pharc le Breos, 11.1 milltir i’r de-dde-orllewin, pob un â’i dudalen ei hun, a beddrodau eraill y penrhyn ar eu tudalen hwythau.[[cite:" + _GF + "]]"),
    ("Among them Graig Fawr keeps something of its own: two tombs side by side, likely under one mound, with four chambers between them and two ways of building. It is a record of the first farmers in the country above the Loughor.[[cite:" + _GF + "]]",
     "Yn eu plith mae gan Graig Fawr rywbeth ei hun: dau feddrod ochr yn ochr, dan un twmpath yn ôl pob tebyg, â phedair siambr rhyngddynt a dwy ffordd o adeiladu. Mae’n gofnod o’r ffermwyr cyntaf yn y wlad uwchben Llwchwr.[[cite:" + _GF + "]]"),

    ("## Where Is Coed-y-Cwm?",
     "## Ble Mae Coed-y-cwm?"),
    ("At the other end of Glamorgan, 35.5 miles to the east-south-east of Graig Fawr, Coed-y-Cwm lies in the Vale, in the community of St Nicholas and Bonvilston. Its name too is plain Cymraeg: coed, a wood, and cwm, a valley, the wood of the valley. The cairn lies 0.7 miles west-north-west of Tinkinswood, 1.5 miles north-west of St Lythans and 3.2 miles south-west of St Fagans Castle.[[cite:" + _CY + "]]",
     "Ym mhen arall Morgannwg, 35.5 milltir i’r dwyrain-de-ddwyrain o Graig Fawr, mae Coed-y-cwm yn y Fro, yng nghymuned Sain Nicolas a Thresimwn. Cymraeg plaen yw ei enw yntau, mor glir â Graig Fawr: coed, sef coedwig, a cwm, sef dyffryn, fel mai coed y cwm yw ystyr yr enw. Mae’r garnedd 0.7 milltir i’r gorllewin-gogledd-orllewin o Tinkinswood, 1.5 milltir i’r gogledd-orllewin o Lwyneliddon a 3.2 milltir i’r de-orllewin o Gastell Sain Ffagan.[[cite:" + _CY + "]]"),
    ("Lewis described St Nicholas in 1834 as a parish of 351 inhabitants, six miles west of Cardiff on the turnpike road from Cardiff to Swansea, taking its name from the dedication of its church. It was ‘a considerable tract of arable and pasture land’, nearly all of it enclosed and farmed. Fairs for cattle and sheep were held in the village on 19 May, 21 August and 17 December, and the petty sessions for the hundred of Dinas Powys sat there.[[cite:" + _LN + "]]",
     "Disgrifiodd Lewis Sain Nicolas yn 1834 fel plwyf o 351 o drigolion, chwe milltir i’r gorllewin o Gaerdydd ar y ffordd dyrpeg o Gaerdydd i Abertawe, yn cymryd ei enw o gysegriad ei eglwys. Roedd yn ddarn sylweddol o dir âr a phorfa, bron y cyfan wedi’i gau a’i ffermio. Cynhelid ffeiriau gwartheg a defaid yn y pentref ar 19 Mai, 21 Awst ac 17 Rhagfyr, a chynhelid sesiynau bach cantref Dinas Powys yno.[[cite:" + _LN + "]]"),
    ("Dyffryn House, the old seat of the family of Price, stood about a mile south of the village, and Cottrell, the home of Admiral Sir Charles Tyler, looked out over the Vale of Ely. Bonvilston, the neighbouring parish, Lewis set four miles east of Cowbridge on the road to Cardiff, with 247 inhabitants, the ancient residence of the Bassett family and a church of St Mary. ‘Limestone of good quality abounds in the parish’, he wrote, and the site of a castle was still pointed out.[[cite:" + _LN + "," + _LB + "]]",
     "Safai Tŷ Dyffryn, hen gartref teulu Price, tua milltir i’r de o’r pentref, ac edrychai Cotrel, cartref y Llyngesydd Syr Charles Tyler, dros Fro Elái. Gosododd Lewis Dresimwn, y plwyf cyfagos, bedair milltir i’r dwyrain o’r Bont-faen ar y ffordd i Gaerdydd, â 247 o drigolion, hen gartref teulu Bassett ac eglwys Fair. Mae digon o galchfaen da yn y plwyf, ysgrifennodd, ac roedd safle castell yn cael ei ddangos o hyd.[[cite:" + _LN + "," + _LB + "]]"),

    ("## What Is Left at Coed-y-Cwm?",
     "## Beth Sydd ar Ôl yng Nghoed-y-cwm?"),
    ("Coed-y-Cwm Chambered Cairn, GM116, is a Neolithic chambered tomb. What remains is its ruined chamber: one large stone, with two smaller stones to the south of it. The large stone is pitted, about 2.7 metres long, up to 1 metre wide and up to 0.9 metres thick, a block of real weight.[[cite:" + _CY + "]]",
     "Beddrod siambr Neolithig yw Carnedd Siambr Coed-y-cwm, GM116. Yr hyn sydd ar ôl yw ei siambr adfeiliedig: un maen mawr, gyda dau faen llai i’r de ohono. Mae’r maen mawr yn dyllog, tua 2.7 metr o hyd, hyd at 1 metr o led a hyd at 0.9 metr o drwch, bloc o bwysau go iawn.[[cite:" + _CY + "]]"),
    ("Cadw records that the great stone tilts to the south-west. On its north-eastern side it is propped up by small stones, and of these one at the south end is larger. So the stone still rests on supports, as a capstone of a chamber rests on the stones beneath it, and the two smaller stones south of it mark more of the chamber that once stood here.[[cite:" + _CY + "]]",
     "Mae Cadw yn cofnodi bod y maen mawr yn gogwyddo tua’r de-orllewin. Ar ei ochr ogledd-ddwyreiniol mae wedi’i bropio gan gerrig bach, ac o’r rhain mae un yn y pen deheuol yn fwy. Felly mae’r maen yn gorffwys ar gynhalwyr o hyd, fel y gorffwys maen capan siambr ar y meini oddi tano, ac mae’r ddau faen llai i’r de ohono yn nodi rhagor o’r siambr a safai yma unwaith.[[cite:" + _CY + "]]"),
    ("Lewis, writing of the parish of St Nicholas, recorded the great cromlech on the right of the road from the village to Dyffryn House, and then one stone more: ‘In a field by the road side, immediately opposite to Cottrel Lodge gate, is a single stone of the same origin, lying in an inclined position.’ The parish has kept its stones of the first farmers through all the centuries of ploughing and enclosure that Lewis described.[[cite:" + _LN + "]]",
     "Cofnododd Lewis, wrth ysgrifennu am blwyf Sain Nicolas, y gromlech fawr ar y dde i’r ffordd o’r pentref i Dŷ Dyffryn, ac yna un maen arall: mewn cae ar ochr y ffordd, yn union gyferbyn â giât Porthordy Cotrel, roedd un maen o’r un tarddiad yn gorwedd ar ogwydd. Mae’r plwyf wedi cadw ei feini o oes y ffermwyr cyntaf drwy holl ganrifoedd yr aredig a’r cau tir a ddisgrifiodd Lewis.[[cite:" + _LN + "]]"),
    ("!! mon-cottrell-lodge", "!! mon-cottrell-lodge"),

    ("## Neighbours in the Vale: Tinkinswood and St Lythans",
     "## Cymdogion yn y Fro: Tinkinswood a Llwyneliddon"),
    ("Coed-y-Cwm’s nearest neighbour is the great tomb of Tinkinswood, 0.7 miles away. Lewis called it ‘an ancient cromlech, said to be the largest monument of the kind in the kingdom’, with a table stone twenty-four feet long. John Ward, writing in 1920, gave its capstone as 22 feet 4 inches by 15 feet 2 inches and wrote that it ‘is considered to be the largest in Great Britain’.[[cite:" + _LN + "," + _WD + "]]",
     "Cymydog agosaf Coed-y-cwm yw beddrod mawr Tinkinswood, 0.7 milltir i ffwrdd. Galwodd Lewis hi’n hen gromlech, ‘said to be the largest monument of the kind in the kingdom’, â maen bwrdd pedair troedfedd ar hugain o hyd. Rhoddodd John Ward, yn ysgrifennu yn 1920, ei maen capan fel 22 troedfedd 4 modfedd wrth 15 troedfedd 2 fodfedd, ac ysgrifennu ei fod yn ‘considered to be the largest in Great Britain’.[[cite:" + _LN + "," + _WD + "]]"),
    ("Tinkinswood was excavated in 1914. Ward recorded that the bones from its chamber, reported on by Dr Arthur Keith, ‘represented at least fifty individuals, male and female, from infants to adults of seventy years of age’. J. W. Lukis, writing in 1875, recorded that children playing among the stones told him they called them ‘Castell Corrig’. The tomb, its dig and its people are told on its own page.[[cite:" + _WD + "," + _LK + "]]",
     "Cloddiwyd Tinkinswood yn 1914. Cofnododd Ward fod yr esgyrn o’i siambr, yn ôl adroddiad Dr Arthur Keith, yn ‘represented at least fifty individuals, male and female, from infants to adults of seventy years of age’. Cofnododd J. W. Lukis, yn ysgrifennu yn 1875, i blant a chwaraeai ymhlith y meini ddweud wrtho mai ‘Castell Corrig’ oedd eu henw arnynt. Adroddir hanes y beddrod, ei gloddio a’i bobl ar ei dudalen ei hun.[[cite:" + _WD + "," + _LK + "]]"),
    ("St Lythans, 1.5 miles south-east of Coed-y-Cwm, keeps its massive capstone on three unusually tall uprights. Cadw records that excavations in 2012 showed the tomb was first buried within a large cairn of stones 30 metres long and 12 metres wide. The children Lukis met there called it ‘Stoney House’. Coed-y-Cwm, Tinkinswood and St Lythans stand within 1.5 miles of one another, a close group of tombs of the first farmers in the Vale of Glamorgan.[[cite:" + _SL + "," + _LK + "," + _CY + "]]",
     "Mae Llwyneliddon, 1.5 milltir i’r de-ddwyrain o Goed-y-cwm, yn cadw ei maen capan anferth ar dri maen unionsyth anarferol o dal. Mae Cadw yn cofnodi i gloddio yn 2012 ddangos bod y beddrod wedi’i gladdu’n gyntaf mewn carnedd fawr o gerrig 30 metr o hyd a 12 metr o led. Galwai’r plant a gyfarfu Lukis yno hi’n ‘Stoney House’. Saif Coed-y-cwm, Tinkinswood a Llwyneliddon o fewn 1.5 milltir i’w gilydd, grŵp clòs o feddrodau’r ffermwyr cyntaf ym Mro Morgannwg.[[cite:" + _SL + "," + _LK + "," + _CY + "]]"),

    ("## A Thread Between the Two",
     "## Edau Rhwng y Ddau"),
    ("A thread of Welsh history ties the two ends of this page together. Iorwerth Peate, curator of the Welsh Folk Museum from 1948 to 1971, the museum at St Fagans that now holds the church of St Teilo from the Loughor, died at St Nicholas on 19 October 1982. The church that stood near Graig Fawr was carried to St Fagans, 3.2 miles from Coed-y-Cwm, and the man who led that museum died at St Nicholas, close to Tinkinswood and Coed-y-Cwm.[[cite:" + _PE + "," + _TM + "," + _CY + "]]",
     "Mae edau o hanes Cymru yn clymu dau ben y dudalen hon. Bu farw Iorwerth Peate, curadur Amgueddfa Werin Cymru o 1948 hyd 1971, yr amgueddfa yn Sain Ffagan sydd bellach yn dal eglwys Sant Teilo o lan Llwchwr, yn Sain Nicolas ar 19 Hydref 1982. Cariwyd yr eglwys a safai ger Graig Fawr i Sain Ffagan, 3.2 milltir o Goed-y-cwm, a bu farw’r gŵr a arweiniodd yr amgueddfa honno yn Sain Nicolas, yn agos at Tinkinswood a Choed-y-cwm.[[cite:" + _PE + "," + _TM + "," + _CY + "]]"),

    ("## What Do the Two Tombs Tell Together?",
     "## Beth Mae’r Ddau Feddrod yn ei Adrodd Gyda’i Gilydd?"),
    ("Taken together, Graig Fawr and Coed-y-Cwm show the first farmers of Wales at work across the whole breadth of Glamorgan. On Graig Fawr, above the Loughor, they raised two tombs side by side, likely under one mound, with four chambers of upright slabs and boulder walling, between about 4,400 and 2,900 BC. At Coed-y-Cwm, in the farmland of the Vale, the great pitted stone of a chamber still rests on its props, 0.7 miles from Tinkinswood and 1.5 miles from St Lythans.[[cite:" + _BOTH + "]]",
     "Gyda’i gilydd, mae Graig Fawr a Choed-y-cwm yn dangos ffermwyr cyntaf Cymru wrth eu gwaith ar draws holl led Morgannwg. Ar Graig Fawr, uwchben Llwchwr, codasant ddau feddrod ochr yn ochr, dan un twmpath yn ôl pob tebyg, â phedair siambr o slabiau unionsyth a walio clogfeini, rhwng tua 4,400 a 2,900 CC. Yng Nghoed-y-cwm, yn nhir ffermio’r Fro, mae maen mawr tyllog siambr yn gorffwys ar ei bropiau o hyd, 0.7 milltir o Tinkinswood ac 1.5 milltir o Lwyneliddon.[[cite:" + _BOTH + "]]"),
    ("Round them the later story of Wales went on: St Teilo’s church on the Loughor and its painted walls, Ieuan Lawdden’s home at Glynloughor, the night of Rebecca at the Pontarddulais gate, the fairs and great houses of St Nicholas. Through it all the stones of the first farmers have stayed where they were set, at the western and eastern edges of Glamorgan, and they are kept today as monuments of the earliest farming people of this part of Wales.[[cite:" + _LL + "," + _TC + "," + _RP + "," + _LN + "," + _BOTH + "]]",
     "O’u cwmpas aeth hanes diweddarach Cymru yn ei flaen: eglwys Sant Teilo ar lan Llwchwr a’i muriau wedi’u peintio, cartref Ieuan Lawdden yng Nglyn Llwchwr, noson Beca wrth glwyd Pontarddulais, ffeiriau a phlastai Sain Nicolas. Drwy’r cyfan mae meini’r ffermwyr cyntaf wedi aros lle gosodwyd hwy, ar ymylon gorllewinol a dwyreiniol Morgannwg, ac fe’u cedwir heddiw yn henebion o bobl ffermio gynharaf y rhan hon o Gymru.[[cite:" + _LL + "," + _TC + "," + _RP + "," + _LN + "," + _BOTH + "]]"),

    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
    ("-> event-the-first-farmers.html | The First Farmers",
     "-> event-the-first-farmers.html | Y Ffermwyr Cyntaf"),
    ("-> place-tinkinswood.html | Tinkinswood Burial Chamber",
     "-> place-tinkinswood.html | Siambr Gladdu Tinkinswood"),
    ("-> place-st-lythans-chambered-tomb.html | St Lythans Chambered Tomb",
     "-> place-st-lythans-chambered-tomb.html | Beddrod Siambr Llwyneliddon"),
    ("-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart and Pen-yr-Alltwen",
     "-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart a Phen-yr-Alltwen"),
    ("-> place-maenceti.html | Maen Ceti, Arthur’s Stone",
     "-> place-maenceti.html | Maen Ceti"),
    ("-> place-parclebreos.html | Parc le Breos Burial Chamber",
     "-> place-parclebreos.html | Siambr Gladdu Parc le Breos"),
    ("-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | The Tombs of Gower",
     "-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | Beddrodau Gŵyr"),
    ("-> place-cromlechs-coity-tythegston-creigiau.html | The Cromlechs of Coity, Tythegston and Creigiau",
     "-> place-cromlechs-coity-tythegston-creigiau.html | Cromlechi Coety, Llandudwg a Chreigiau"),
    ("-> town-pontarddulais.html | The Town of Pontarddulais",
     "-> town-pontarddulais.html | Tref Pontarddulais"),
    ("-> place-hendy-castle.html | Hendy Castle",
     "-> place-hendy-castle.html | Castell yr Hendy"),
    ("-> place-loughor-castle.html | Loughor Castle",
     "-> place-loughor-castle.html | Castell Casllwchwr"),
    ("-> story-rebecca-riots.html | The Rebecca Riots",
     "-> story-rebecca-riots.html | Helyntion Beca"),
    ("-> story-old-churches.html | The Old Churches of Wales",
     "-> story-old-churches.html | Hen Eglwysi Cymru"),
    ("-> person-teilo.html | Saint Teilo",
     "-> person-teilo.html | Teilo Sant"),
    ("-> place-stfagans.html | St Fagans",
     "-> place-stfagans.html | Sain Ffagan"),
    ("-> person-iorwerth-peate.html | Iorwerth Peate",
     "-> person-iorwerth-peate.html | Iorwerth Peate"),
    ("-> person-iolo-morganwg.html | Iolo Morganwg",
     "-> person-iolo-morganwg.html | Iolo Morganwg"),
    ("-> person-patrick.html | Saint Patrick",
     "-> person-patrick.html | Sant Padrig"),
    ("-> town-cowbridge.html | The Town of Cowbridge",
     "-> town-cowbridge.html | Tref y Bont-faen"),
])

PLACES = [
    ("graig-fawr-and-coed-y-cwm-tombs", "The Tombs of Graig Fawr and Coed-y-Cwm", "Beddrodau Graig Fawr a Choed-y-cwm", "ancient", 51.73727, -4.01647,
     "Neolithic", "dolmen", "",
     "Two Neolithic chambered tomb sites of Glamorgan: a pair of tombs side by side on Graig Fawr by Pontarddulais, near the Loughor, and the ruined chamber of Coed-y-Cwm in the Vale, 0.7 miles from Tinkinswood.",
     "Dau safle beddrodau siambr Neolithig ym Morgannwg: pâr o feddrodau ochr yn ochr ar Graig Fawr ger Pontarddulais, yn agos at Lwchwr, a siambr adfeiliedig Coed-y-cwm yn y Fro, 0.7 milltir o Tinkinswood."),
]

PHOTOS = {
 "graig-fawr-and-coed-y-cwm-tombs": ("Siambr Gladdu Graig Fawr - Graig Fawr Burial Chamber - geograph.org.uk - 2176083.jpg", "The burial chambers on Graig Fawr, the hill above Pontarddulais", "Y siambrau claddu ar Graig Fawr, y bryn uwchben Pontarddulais", "Alan Richards, CC BY-SA 2.0"),
}
