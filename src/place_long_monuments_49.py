"""The fuller place pages, monuments of Wales, batch 25, part 49 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled monuments of Radnorshire: Beddau Folau Chambered
Tomb, Rhayader (RD202), Clyro Court Chambered Tomb, Clyro (RD203), Cefn Troedrhiw-drain cist, Rhayader (RD214) and
Nant y Llyn cist, Rhayader (RD211). Page id "beddau-folau-clyro-and-the-cists-of-rhayader", pinned at Beddau Folau.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night25.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales, vol. I (1834), 'Clyro (Claerwy)' and
'Cwm-toyddwr (Cwm-dauddwr)'; Archaeologia Cambrensis, fourth series, vol. XI (1880): R. W. B. [R. W. Banks], 'The
Grange of Cwmtoyddwr', p. 33 (Leland's road into Cwmtoyddwr), and G. E. R. on the huts in Montgomeryshire, p. 30
('Cerrig y Beddau (or the Stones of the Graves)'); Lewis Davies, Radnorshire (Cambridge County Geographies, 1912),
pp. 13, 26, 28-29, 36-38, 95-97. Site cites reused by key: cf-gwce-lewis-rhayader and cf-gwce-lloyd-ch8
(src/place_long_cantref_gwerthrynion_ceri.py), rc-ifans (src/lr_radnorshire_cymraeg.py), pcr-guest
(src/place_long_hillfort_pen_y_crug.py), m46-amw-farmers (src/place_long_monuments_46.py).
Care taken: Cadw's measurements as Cadw gives them; the cists' date stays "probably" Bronze Age as Cadw has it; the
Clyro tomb is given no date range beyond Cadw's "Neolithic"; no family (Cotswold-Severn or other) is claimed for
either tomb, since no source read here names one; the second word of Beddau Folau is left unexplained, since no source
read here explains it; G. E. R.'s Cerrig y Beddau is in Montgomeryshire and is used only for the meaning of the word;
Leland's words are kept to the road Banks traced through Cwmtoyddwr; no monument is placed in a parish or valley that
its source does not give; Kilvert is told as fact only, with no diary words. Davies (1912) is cited for facts and
short phrases only; his words on the early peoples are not used.
Distances from lat/lon (Cadw: Beddau Folau 52.28148, -3.58170; Clyro Court 52.08107, -3.15096; Cefn Troedrhiw-drain
52.28687, -3.63147; Nant y Llyn 52.30825, -3.56908; site places: Rhayader Castle 52.30072, -3.51451; Claerwen dam
52.2660, -3.6650; Hay Castle 52.0737, -3.1257; Builth Castle 52.1492, -3.39855; file 47: Pen-y-Wyrlod, Llanigon
52.05176, -3.13195; Little Lodge 52.03492, -3.19337; Pipton 52.02747, -3.22518; Ffostyll 52.00653, -3.19751; file 48:
Gwernvale 51.86599, -3.14710): Beddau Folau to Rhayader Castle 3.1 miles (Beddau Folau lies WSW of the castle, bearing
of the castle from the tomb 65), to Cefn Troedrhiw-drain 2.1 W (280), to Nant y Llyn 1.9 NNE (16), to Clyro Court
22.9 SE (127), to Builth Castle 12.0 SE (140); Cefn Troedrhiw-drain to Rhayader Castle 5.0 (cist lies W of the
castle), to the Claerwen dam 2.0 (cist lies NE of the dam; bearing to the dam 225); Nant y Llyn to Rhayader Castle
2.4 (cist lies WNW), to Cefn Troedrhiw-drain 3.0 WSW (241); Clyro Court to Hay Castle 1.2 (tomb lies WNW of the
castle; bearing to the castle 115), to Pen-y-Wyrlod 2.2 SSE (158), to Little Lodge 3.7 SSW (209), to Pipton 4.9 SW
(220), to Ffostyll 5.5 SSW (201), to Gwernvale 14.9 S (179).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m49-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"

_CB = "m49-cadw-beddaufolau"
_CC = "m49-cadw-clyrocourt"
_CT = "m49-cadw-troedrhiwdrain"
_CN = "m49-cadw-nantyllyn"
_ALL = _CB + "," + _CC + "," + _CT + "," + _CN
_CISTS = _CT + "," + _CN
_LC = "m49-lewis-clyro"
_LW = "m49-lewis-cwmtoyddwr"
_BK = "m49-banks1880"
_GE = "m49-ger1880"
_DV = "m49-davies1912"
_LR = "cf-gwce-lewis-rhayader"
_LD = "cf-gwce-lloyd-ch8"
_IF = "rc-ifans"
_GU = "pcr-guest"
_AF = "m46-amw-farmers"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CB] = src(
    "Cadw: RD202", "Cadw: RD202", "Beddau Folau Chambered Tomb, Rhayader, scheduled monument RD202", *_CADW,
    "Cadw’s description: a chambered tomb of the Neolithic (c. 4,400–2,900 BC). An oval, turf-covered cairn about 6.7 m long by 5.8 m wide, laid out north to south. Inside it is a megalithic burial chamber of six large slabs, four upright and two recumbent.",
    "Disgrifiad Cadw: beddrod siambr o’r cyfnod Neolithig (tua 4,400–2,900 CC). Carnedd hirgron dan dywarch, tua 6.7 m o hyd a 5.8 m o led, wedi’i gosod o’r gogledd i’r de. Y tu mewn iddi mae siambr gladdu fegalithig o chwe slab mawr, pedwar yn sefyll a dau’n gorwedd.",
    url=_AM + "128127-beddau-folau-chambered-tomb-rhayader")
CITES[_CC] = src(
    "Cadw: RD203", "Cadw: RD203", "Clyro Court Chambered Tomb, Clyro, scheduled monument RD203", *_CADW,
    "Cadw’s description: a Neolithic chambered tomb in improved pasture on the leading edge of a substantial, prominent, south-facing river terrace. A grass-covered stony cairn, oval, about 32 m from north-east to south-west by up to 16.5 m wide and up to 0.7 m high. The remains of the chamber lie at the south-west end: five earthfast orthostats, the largest 1.8 m long and 0.3 m thick. The tomb would have had a chamber and an entrance passage under an earthen barrow or stone cairn.",
    "Disgrifiad Cadw: beddrod siambr Neolithig mewn porfa wedi’i gwella ar ymyl blaen teras afon sylweddol, amlwg, sy’n wynebu’r de. Carnedd garegog dan laswellt, hirgron, tua 32 m o’r gogledd-ddwyrain i’r de-orllewin a hyd at 16.5 m o led a hyd at 0.7 m o uchder. Mae gweddillion y siambr yn y pen de-orllewinol: pum orthostat wedi’u sodro yn y ddaear, y mwyaf yn 1.8 m o hyd a 0.3 m o drwch. Byddai gan y beddrod siambr a chyntedd mynediad dan grug pridd neu garnedd gerrig.",
    url=_AM + "128996-clyro-court-chambered-tomb-clyro")
CITES[_CT] = src(
    "Cadw: RD214", "Cadw: RD214", "Cefn Troedrhiw-drain cist, Rhayader, scheduled monument RD214", *_CADW,
    "Cadw’s description: a burial cist, probably of the Bronze Age (c. 2300–800 BC), in open moorland on the upland plateau of Cefn Troedrhiw-drain. It is stone-built and sub-rectangular, about 0.9 m from north to south by 0.75 m, made of small earthfast orthostats set at least 0.35 m deep. It is now open.",
    "Disgrifiad Cadw: cist gladdu, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar rostir agored ar lwyfandir uchel Cefn Troedrhiw-drain. Mae wedi’i chodi o gerrig ac yn is-betryal, tua 0.9 m o’r gogledd i’r de wrth 0.75 m, o orthostatau bach wedi’u sodro yn y ddaear o leiaf 0.35 m o ddyfnder. Mae’n agored bellach.",
    url=_AM + "128893-cefn-troedrhiw-drain-cist-rhayader")
CITES[_CN] = src(
    "Cadw: RD211", "Cadw: RD211", "Nant y Llyn cist, Rhayader, scheduled monument RD211", *_CADW,
    "Cadw’s description: a burial cist, probably of the Bronze Age (c. 2300–800 BC), in open moorland on the east-facing plateau of Cefn Rhydoldog, immediately below and east of Esgair Penygarreg. It is sub-rectangular, about 1.2 m from north to south by 0.6 m, made of large earthfast orthostats set at least 0.45 m deep. It is now open.",
    "Disgrifiad Cadw: cist gladdu, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar rostir agored ar lwyfandir Cefn Rhydoldog sy’n wynebu’r dwyrain, yn union islaw Esgair Penygarreg ac i’r dwyrain ohoni. Mae’n is-betryal, tua 1.2 m o’r gogledd i’r de wrth 0.6 m, o orthostatau mawr wedi’u sodro yn y ddaear o leiaf 0.45 m o ddyfnder. Mae’n agored bellach.",
    url=_AM + "130690-nant-y-llyn-cist-rhayader")
CITES[_LC] = src(
    "Lewis, Topographical Dictionary (1834): Clyro", "Lewis, Topographical Dictionary (1834): Cleirwy",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Clyro (Claerwy)’",
    "Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)",
    "‘CLYRO (CLAERWY), a parish in the hundred of Painscastle, county of Radnor … 1 mile (N.W.) from Hay’, with 933 inhabitants; ‘nearly four miles in breadth, extends for about seven miles along the banks of the river Wye, which separates it from the county of Brecknock’; ‘Some vestiges of an ancient castle are discernible’; a monastery founded at a very early period is remembered in the name of lands called ‘Tir y Myneich’; two villas the property of Thomas Baskerville Mynors Baskerville; the church dedicated to St Michael; ‘a mineral spring, the water of which is regarded as efficacious in the cure of diseases of the eye.’",
    "‘CLYRO (CLAERWY), a parish in the hundred of Painscastle, county of Radnor … 1 mile (N.W.) from Hay’, â 933 o drigolion; bron bedair milltir o led, yn ymestyn am tua saith milltir ar hyd glannau afon Gwy, sy’n ei gwahanu oddi wrth sir Frycheiniog; mae olion hen gastell i’w gweld; cofir mynachlog a sefydlwyd yn gynnar iawn yn enw tiroedd a elwir ‘Tir y Myneich’; dau fila yn eiddo i Thomas Baskerville Mynors Baskerville; yr eglwys wedi’i chysegru i Sant Mihangel; ffynnon fwynol y credid bod ei dŵr yn gwella clefydau’r llygad.",
    url=_IA + "topographicaldic11lewi")
CITES[_LW] = src(
    "Lewis, Topographical Dictionary (1834): Cwm-toyddwr", "Lewis, Topographical Dictionary (1834): Cwm Deuddwr",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Cwm-toyddwr (Cwm-dauddwr)’",
    "Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)",
    "‘CWM-TOYDDWR (CWM-DAUDDWR), otherwise LLANSANTFRAID CWM-TOYDDWR’, a parish west-south-west of Rhaiadr, across the Wye, 867 inhabitants; the name signifies ‘the dingle of the two rivers’, from its place near the meeting of the Wye and the Elain; the parish ‘extends nearly ten miles in length, and in the central part is nearly five miles in breadth’; the rest, being chiefly mountainous, ‘affords excellent pasturage to numerous flocks of sheep and herds of cattle’; ‘some of the loftiest hills command a fine view, extending to the Brecknockshire Beacons, and the mountains of Plinlimmon and Cader Idris’; the Cwm Elain lead mines, discovered in 1796; the church of St Bridget rebuilt in 1778; a chapel of ease at Nant Wyllt built in 1772.",
    "‘CWM-TOYDDWR (CWM-DAUDDWR), otherwise LLANSANTFRAID CWM-TOYDDWR’, plwyf i’r gorllewin-de-orllewin o Raeadr, dros afon Gwy, 867 o drigolion; ystyr yr enw yw ‘cwm y ddwy afon’, o’i le ger cymer Gwy ac Elan; mae’r plwyf bron yn ddeng milltir o hyd a bron yn bum milltir o led yn ei ganol; mae’r gweddill, sy’n fynyddig gan mwyaf, yn borfa ragorol i ddiadelloedd o ddefaid a gyrroedd o wartheg; mae golygfa o rai o’r bryniau uchaf hyd at Fannau Brycheiniog, Pumlumon a Chadair Idris; mwyngloddiau plwm Cwm Elan, a ddarganfuwyd yn 1796; eglwys Sant Ffraid a ailgodwyd yn 1778; capel anwes yn Nantgwyllt a godwyd yn 1772.",
    url=_IA + "topographicaldic11lewi")
CITES[_BK] = src(
    "Arch. Camb., 1880, The Grange of Cwmtoyddwr, p. 33", "Arch. Camb., 1880, Maenor Cwmdeuddwr, t. 33",
    "‘The Grange of Cwmtoyddwr’, Archaeologia Cambrensis, fourth series, vol. XI (1880), pp. 30–50 (p. 33)",
    "R. W. B. [R. W. Banks] (scan on the Internet Archive)", "R. W. B. [R. W. Banks] (sgan ar yr Internet Archive)",
    "John Leland visited Strata Florida ‘about the time of its surrender in 1538’ and went on into Cwmtoyddwr: ‘Thens I went a good half mile by the vale, and a mile and a half up the craggi and stony mountains to Llin Tive, and two miles beyond it to Cregnaulin. I standing on Creggenaugllin saw no place within sight, no wood, but al hill pastures.’ Banks traced the journey on the Ordnance Survey across Claerdu and the swampy ground of Cwmtoyddwr, by Clawdd du mawr to Carn Bicet, ‘the traditionary monks’ road’, and then by mountain tracks to the river Elan and the old Aberystwyth road.",
    "Ymwelodd John Leland ag Ystrad Fflur ‘about the time of its surrender in 1538’, yng ngeiriau Banks, ac aeth ymlaen i Gwmdeuddwr: ‘Thens I went a good half mile by the vale, and a mile and a half up the craggi and stony mountains to Llin Tive, and two miles beyond it to Cregnaulin. I standing on Creggenaugllin saw no place within sight, no wood, but al hill pastures.’ Olrheiniodd Banks y daith ar fap yr Arolwg Ordnans dros Glaerddu a thir corsiog Cwmdeuddwr, heibio i Glawdd Du Mawr at Garn Bicet, ‘the traditionary monks’ road’, ac yna ar hyd llwybrau mynydd at afon Elan a’r hen ffordd i Aberystwyth.",
    url=_IA + "archaeologiacamb1880unse")
CITES[_GE] = src(
    "Arch. Camb., 1880, p. 30", "Arch. Camb., 1880, t. 30",
    "On the old huts at Craig Rhiwarth, Montgomeryshire, Archaeologia Cambrensis, fourth series, vol. XI (1880), p. 30",
    "G. E. R. (scan on the Internet Archive)", "G. E. R. (sgan ar yr Internet Archive)",
    "Of a site across the moorland from the huts in Montgomeryshire: ‘“Cerrig y Beddau” (or the Stones of the Graves), with ruined dolmens, circle, and avenue’. Used here only for the meaning of the word beddau.",
    "Am safle ar draws y rhostir o’r cytiau yn sir Drefaldwyn: ‘“Cerrig y Beddau” (or the Stones of the Graves), with ruined dolmens, circle, and avenue’. Fe’i defnyddir yma ar gyfer ystyr y gair beddau yn unig.",
    url=_IA + "archaeologiacamb1880unse")
CITES[_DV] = src(
    "Davies, Radnorshire, 1912", "Davies, Radnorshire, 1912",
    "Radnorshire (Cambridge County Geographies, Cambridge University Press, 1912), pp. 13, 26, 28–29, 36–38, 95–97",
    "Lewis Davies (scan on the Internet Archive)", "Lewis Davies (sgan ar yr Internet Archive)",
    "p. 13: west of Rhayader, ‘overlooking the Elan reservoirs, is a separate group of mountains’; the hills ‘generally designated by the Welsh terms’ such as esgair (ridge), carn (cairn) and cefn (back). p. 26: ‘Llowes and Clyro, both on the left bank’ of the Wye, with Boatside, Monachty, Court-Evan-Gwynne and Clyro Court, ‘houses well known to artists and antiquaries of many a shire’. pp. 28–29: the Elan rises in a morass between Rhayader and Cwmystwyth; Nantgwyllt and Cwm Elan ‘now lie fathoms deep beneath the waters of the Birmingham reservoirs’; their surplus water joins the Wye about a mile below Rhayader town. pp. 36–38: the Caban Coch dam, at the junction of the Claerwen and the Elan, ‘the first of a series of dams’, with the Penygareg and Craig Goch supply reservoirs; the dams at 820, 945 and 1040 feet; Birmingham had acquired upwards of 40,000 acres in the watershed. pp. 95–97: in November 1910 a stone hammer, perforated by a hole an inch across, was found on Esgyrnderw Hill near Rhayader; barrows at Rhayader, St Harmon’s and Court Evan Gwynne (Clyro) among the county’s prehistoric graves; a mound opened near Llanelwedd in 1906 held a cistfaen, ‘or stone chamber’.",
    "t. 13: i’r gorllewin o Raeadr, uwchben cronfeydd Elan, mae grŵp ar wahân o fynyddoedd; gelwir y bryniau fel arfer wrth dermau Cymraeg megis esgair (crib), carn (carnedd) a cefn. t. 26: Llowes a Chleirwy, ill dau ar lan chwith Gwy, gyda Boatside, Monachty, Cwrt Evan Gwynne a Clyro Court, tai adnabyddus i arlunwyr a hynafiaethwyr o lawer sir. tt. 28–29: tardda Elan mewn cors rhwng Rhaeadr a Chwmystwyth; mae Nantgwyllt a Chwm Elan bellach yn gorwedd yn ddwfn dan ddyfroedd cronfeydd Birmingham; ymuna eu dŵr dros ben â Gwy tua milltir islaw tref Rhaeadr. tt. 36–38: argae Caban Coch, ar gymer Claerwen ac Elan, y cyntaf o gyfres o argaeau, gyda chronfeydd cyflenwi Pen-y-garreg a Chraig Goch; yr argaeau ar 820, 945 a 1040 troedfedd; roedd Birmingham wedi prynu dros 40,000 erw yn y dalgylch. tt. 95–97: ym mis Tachwedd 1910 cafwyd morthwyl carreg, â thwll modfedd ar ei draws, ar Fryn Esgyrnderw ger Rhaeadr; crugiau yn Rhaeadr, Sant Harmon a Chwrt Evan Gwynne (Cleirwy) ymhlith beddau cynhanesyddol y sir; roedd twmpath a agorwyd ger Llanelwedd yn 1906 yn dal cistfaen, ‘or stone chamber’.",
    url=_IA + "radnorshire0000lewi")


# ---------- the page ----------
LONG["beddau-folau-clyro-and-the-cists-of-rhayader"] = _page([
    ("Four monuments of the first farmers and the people who came after them lie on this page, in the old county of Radnorshire, between the Wye and the hills. Three stand in the uplands west of Rhayader, across the Wye from the town: the chambered tomb of Beddau Folau, and two stone burial cists on the moorland plateaux of Cefn Troedrhiw-drain and Cefn Rhydoldog. The fourth lies far down the Wye, near Hay-on-Wye: the chambered tomb of Clyro Court, on a river terrace above the valley.[[cite:" + _ALL + "]]",
     "Mae pedair heneb o waith y ffermwyr cyntaf a’r bobl a ddaeth ar eu hôl ar y dudalen hon, yn hen sir Faesyfed, rhwng Gwy a’r bryniau. Mae tair yn yr ucheldir i’r gorllewin o Raeadr Gwy, dros afon Gwy o’r dref: beddrod siambr Beddau Folau, a dwy gist gladdu o gerrig ar lwyfandiroedd rhostir Cefn Troedrhiw-drain a Chefn Rhydoldog. Mae’r bedwaredd ymhell i lawr dyffryn Gwy, ger y Gelli Gandryll: beddrod siambr Clyro Court, ar deras afon uwchben y dyffryn.[[cite:" + _ALL + "]]"),
    ("The two tombs belong to the Neolithic, the age when farming came to Wales, and the two cists to a later age, probably the Bronze Age in Cadw’s reckoning. Together they give a record of burial in this part of Wales across thousands of years. I give them here one by one, with what Cadw has recorded of each and what the old writers set down about the country round them.[[cite:" + _ALL + "]]",
     "Perthyn y ddau feddrod i’r cyfnod Neolithig, yr oes pan ddaeth ffermio i Gymru, a’r ddwy gist i oes ddiweddarach, yr Oes Efydd yn ôl pob tebyg yng nghyfrif Cadw. Gyda’i gilydd maent yn gofnod o gladdu yn y rhan hon o Gymru dros filoedd o flynyddoedd. Rwy’n eu rhoi yma fesul un, gyda’r hyn a gofnododd Cadw am bob un a’r hyn a ysgrifennodd yr hen awduron am y wlad o’u cwmpas.[[cite:" + _ALL + "]]"),
    ("|| Kind | Two Neolithic chambered tombs and two burial cists, probably of the Bronze Age[[cite:" + _ALL + "]]",
     "|| Math | Dau feddrod siambr Neolithig a dwy gist gladdu, o’r Oes Efydd yn ôl pob tebyg[[cite:" + _ALL + "]]"),
    ("|| Monuments | Beddau Folau Chambered Tomb, Rhayader (RD202); Clyro Court Chambered Tomb, Clyro (RD203); Cefn Troedrhiw-drain cist, Rhayader (RD214); Nant y Llyn cist, Rhayader (RD211)[[cite:" + _ALL + "]]",
     "|| Henebion | Beddrod Siambr Beddau Folau, Rhaeadr Gwy (RD202); Beddrod Siambr Clyro Court, Cleirwy (RD203); cist Cefn Troedrhiw-drain, Rhaeadr Gwy (RD214); cist Nant y Llyn, Rhaeadr Gwy (RD211)[[cite:" + _ALL + "]]"),
    ("|| Where | The hills west of Rhayader, across the Wye; a river terrace above the Wye near Clyro and Hay-on-Wye; Radnorshire, Powys[[cite:" + _ALL + "]]",
     "|| Ble | Y bryniau i’r gorllewin o Raeadr Gwy, dros afon Gwy; teras afon uwchben Gwy ger Cleirwy a’r Gelli Gandryll; Sir Faesyfed, Powys[[cite:" + _ALL + "]]"),
    ("|| Date | Beddau Folau Neolithic, c. 4,400–2,900 BC; Clyro Court Neolithic; the two cists probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Beddau Folau Neolithig, tua 4,400–2,900 CC; Clyro Court Neolithig; y ddwy gist o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Sizes | Beddau Folau cairn about 6.7 m by 5.8 m; Clyro Court cairn about 32 m by 16.5 m; cists about 0.9 m by 0.75 m and 1.2 m by 0.6 m (Cadw)[[cite:" + _ALL + "]]",
     "|| Maint | Carnedd Beddau Folau tua 6.7 m wrth 5.8 m; carnedd Clyro Court tua 32 m wrth 16.5 m; cistiau tua 0.9 m wrth 0.75 m ac 1.2 m wrth 0.6 m (Cadw)[[cite:" + _ALL + "]]"),

    ("## Where Do These Four Monuments Lie?",
     "## Ble Mae’r Pedair Heneb Hyn?"),
    ("Radnorshire is a county of hills, bounded on its south-western side by the Wye. The river comes down out of the mountains past Rhayader, where, as Samuel Lewis wrote, the name ‘signifies a cataract’; the Welsh call the town Rhaeadr Gwy from its place on the Wye, whose water rushed over a ledge of rocks with a roar heard far off until a stone bridge was built in 1780 and the rocks were cleared.[[cite:" + _LR + "]]",
     "Sir o fryniau yw Sir Faesyfed, ac afon Gwy yn ffin iddi ar ei hochr dde-orllewinol. Daw’r afon i lawr o’r mynyddoedd heibio i Raeadr, lle, fel yr ysgrifennodd Samuel Lewis, mae’r enw’n golygu rhaeadr; geilw’r Cymry’r dref yn Rhaeadr Gwy am ei bod ar Wy, y rhuthrai ei dŵr dros silff o greigiau â rhu i’w glywed o bell nes codi pont gerrig yn 1780 a chlirio’r creigiau.[[cite:" + _LR + "]]"),
    ("Across the river from the town lies the country of the two waters, where the Elan comes down to meet the Wye. Lewis gave its parish the name Cwm-toyddwr, or Llansantffraid Cwmdeuddwr, ‘the dingle of the two rivers’, from its place near the meeting of the Wye and the Elan. J. E. Lloyd, the historian of early Wales, counted Cwmwd Deuddwr among the small commotes of Rhwng Gwy a Hafren, the land between the Wye and the Severn.[[cite:" + _LW + "," + _LD + "]]",
     "Dros yr afon o’r dref mae gwlad y ddau ddŵr, lle daw Elan i lawr i gwrdd â Gwy. Rhoddodd Lewis yr enw Cwm-toyddwr, neu Lansanffraid Cwmdeuddwr, i’w phlwyf, ‘cwm y ddwy afon’, o’i le ger cymer Gwy ac Elan. Cyfrifai J. E. Lloyd, hanesydd Cymru gynnar, Gwmwd Deuddwr ymhlith cymydau bychain Rhwng Gwy a Hafren, y tir rhwng Gwy a Hafren.[[cite:" + _LW + "," + _LD + "]]"),
    ("The three upland monuments lie close together in these hills. Beddau Folau is 3.1 miles west-south-west of Rhayader Castle. Cefn Troedrhiw-drain lies 2.1 miles west of Beddau Folau, and Nant y Llyn 1.9 miles north-north-east of it; the two cists are 3.0 miles apart. Lewis Davies, writing his book on Radnorshire in 1912, described this country west of Rhayader, ‘overlooking the Elan reservoirs’, as ‘a separate group of mountains’, almost as high as Radnor Forest in the middle of the county.[[cite:" + _ALL + "," + _DV + "]]",
     "Mae’r tair heneb ucheldir yn agos at ei gilydd yn y bryniau hyn. Mae Beddau Folau 3.1 milltir i’r gorllewin-de-orllewin o Gastell Rhaeadr. Mae Cefn Troedrhiw-drain 2.1 milltir i’r gorllewin o Feddau Folau, a Nant y Llyn 1.9 milltir i’r gogledd-gogledd-ddwyrain ohono; mae’r ddwy gist 3.0 milltir oddi wrth ei gilydd. Disgrifiodd Lewis Davies, wrth ysgrifennu ei lyfr ar Sir Faesyfed yn 1912, y wlad hon i’r gorllewin o Raeadr, uwchben cronfeydd Elan, fel grŵp ar wahân o fynyddoedd, bron mor uchel â Fforest Clud yng nghanol y sir.[[cite:" + _ALL + "," + _DV + "]]"),
    ("Clyro Court lies 22.9 miles to the south-east of Beddau Folau, far down the Wye, where the river runs along the edge of Brycheiniog. The tomb lies 1.2 miles west-north-west of Hay Castle, on the Radnorshire bank of the river. Lewis put the village of Clyro a mile north-west of Hay, and wrote that the parish stretched for about seven miles along the Wye, ‘which separates it from the county of Brecknock’.[[cite:" + _CC + "," + _LC + "]]",
     "Mae Clyro Court 22.9 milltir i’r de-ddwyrain o Feddau Folau, ymhell i lawr dyffryn Gwy, lle mae’r afon yn llifo ar hyd ymyl Brycheiniog. Mae’r beddrod 1.2 milltir i’r gorllewin-gogledd-orllewin o Gastell y Gelli, ar lan Maesyfed i’r afon. Gosododd Lewis bentref Cleirwy filltir i’r gogledd-orllewin o’r Gelli, ac ysgrifennodd fod y plwyf yn ymestyn am tua saith milltir ar hyd Gwy, sy’n ei wahanu oddi wrth sir Frycheiniog.[[cite:" + _CC + "," + _LC + "]]"),

    ("## What Does the Name Beddau Folau Mean?",
     "## Beth Yw Ystyr yr Enw Beddau Folau?"),
    ("The first word of the name is plain Cymraeg (Welsh). Beddau is the plural of bedd, a grave, so that the name begins ‘the graves’. The same word stands in other old names for burial places in the hills of Wales. A writer in Archaeologia Cambrensis in 1880, describing stones across the moorland from some old huts in Montgomeryshire, gave the name Cerrig y Beddau in English as ‘the Stones of the Graves’.[[cite:" + _GE + "]]",
     "Cymraeg plaen yw gair cyntaf yr enw. Lluosog bedd yw beddau, fel bod yr enw’n dechrau ‘y beddau’. Saif yr un gair mewn hen enwau eraill ar fannau claddu ym mryniau Cymru. Rhoddodd awdur yn Archaeologia Cambrensis yn 1880, wrth ddisgrifio cerrig ar draws y rhostir o hen gytiau yn sir Drefaldwyn, yr enw Cerrig y Beddau yn Saesneg fel ‘the Stones of the Graves’.[[cite:" + _GE + "]]"),
    ("So the people of the parish who named the place knew it as a place of graves, long before any archaeologist recorded the slabs inside the mound. The name speaks of more than one grave, and the tomb holds a chamber of six great stones. The second word, Folau, is not explained in any source I have read, and I leave it as the place has kept it.[[cite:" + _CB + "]]",
     "Felly roedd pobl y plwyf a enwodd y lle yn ei adnabod fel man beddau, ymhell cyn i unrhyw archaeolegydd gofnodi’r slabiau y tu mewn i’r twmpath. Mae’r enw’n sôn am fwy nag un bedd, ac mae’r beddrod yn dal siambr o chwe maen mawr. Nid yw’r ail air, Folau, wedi’i egluro mewn unrhyw ffynhonnell a ddarllenais, ac rwy’n ei adael fel y mae’r lle wedi’i gadw.[[cite:" + _CB + "]]"),
    ("The other names on this page are just as plain to anyone who knows Cymraeg. Davies wrote in 1912 that the high ground of Radnorshire was ‘generally designated by the Welsh terms’ for its shapes, and he gave among them esgair, a ridge, carn, a cairn, and cefn, a back. Cefn Troedrhiw-drain and Cefn Rhydoldog are two such backs of high ground, and Esgair Penygarreg, above the Nant y Llyn cist, is a ridge. Nant y Llyn means the stream of the lake.[[cite:" + _DV + "," + _CISTS + "]]",
     "Mae’r enwau eraill ar y dudalen hon yr un mor blaen i unrhyw un sy’n medru’r Gymraeg. Ysgrifennodd Davies yn 1912 fod tir uchel Sir Faesyfed fel arfer yn cael ei enwi wrth dermau Cymraeg am ei siapiau, a rhoddodd yn eu plith esgair, carn a cefn. Dau gefn o dir uchel felly yw Cefn Troedrhiw-drain a Chefn Rhydoldog, ac esgair yw Esgair Penygarreg, uwchben cist Nant y Llyn. Ystyr Nant y Llyn yw nant y llyn.[[cite:" + _DV + "," + _CISTS + "]]"),

    ("## What Is Beddau Folau?",
     "## Beth Yw Beddau Folau?"),
    ("Beddau Folau, RD202 in Cadw’s list, is a chambered tomb of the Neolithic, which Cadw dates to about 4,400 to 2,900 BC. What shows today is an oval cairn covered in turf, about 6.7 metres long by 5.8 metres wide, laid out from north to south. It is a small cairn beside the long cairns of the Black Mountains, but it keeps the heart of the tomb.[[cite:" + _CB + "]]",
     "Beddrod siambr o’r cyfnod Neolithig yw Beddau Folau, RD202 yn rhestr Cadw, ac mae Cadw yn ei ddyddio i tua 4,400 i 2,900 CC. Yr hyn sydd i’w weld heddiw yw carnedd hirgron dan dywarch, tua 6.7 metr o hyd a 5.8 metr o led, wedi’i gosod o’r gogledd i’r de. Carnedd fach yw hi o’i chymharu â charneddau hir y Mynyddoedd Duon, ond mae’n cadw calon y beddrod.[[cite:" + _CB + "]]"),
    ("Inside the cairn is a megalithic burial chamber, built of six large slabs. Four still stand upright and two lie flat. In a tomb of this kind the upright slabs formed the walls of the chamber, and great flat stones made its roof. Six large slabs is the whole record that Cadw gives of the chamber, and it is enough to show a true megalithic tomb, built of stones that took many hands to move.[[cite:" + _CB + "]]",
     "Y tu mewn i’r garnedd mae siambr gladdu fegalithig, wedi’i chodi o chwe slab mawr. Mae pedwar yn dal i sefyll a dau’n gorwedd yn wastad. Mewn beddrod o’r math hwn y slabiau unionsyth oedd waliau’r siambr, a meini mawr gwastad oedd ei tho. Chwe slab mawr yw’r cyfan a rydd Cadw yn ei gofnod o’r siambr, ac mae’n ddigon i ddangos beddrod megalithig go iawn, wedi’i godi o feini a oedd yn gofyn llawer pâr o ddwylo i’w symud.[[cite:" + _CB + "]]"),
    ("Its name kept the memory of what it was. Lewis described the parish in 1834 as a land of mountain pasture for flocks of sheep and herds of cattle, and through all the centuries of that pasture the turf grew over the cairn and the six slabs stayed in their mound in the hills west of Rhayader.[[cite:" + _CB + "," + _LW + "]]",
     "Cadwodd ei enw’r cof am yr hyn ydoedd. Disgrifiodd Lewis y plwyf yn 1834 fel gwlad o borfa fynydd i ddiadelloedd o ddefaid a gyrroedd o wartheg, a thrwy holl ganrifoedd y borfa honno tyfodd y dywarchen dros y garnedd ac arhosodd y chwe slab yn eu twmpath yn y bryniau i’r gorllewin o Raeadr.[[cite:" + _CB + "," + _LW + "]]"),

    ("## Who Raised the Tomb at Beddau Folau?",
     "## Pwy a Gododd y Beddrod ym Meddau Folau?"),
    ("The builders of Beddau Folau were among the first farmers of Wales. Amgueddfa Cymru – Museum Wales dates the coming of farming to about 6,000 years ago. The first farmers cleared the woodland with axes and fire and kept animals, among them small brown sheep like the Soay sheep of today. Their stone tombs, raised for their dead, still stand in the fields and hills they farmed.[[cite:" + _AF + "]]",
     "Roedd adeiladwyr Beddau Folau ymhlith ffermwyr cyntaf Cymru. Mae Amgueddfa Cymru yn dyddio dyfodiad ffermio i tua 6,000 o flynyddoedd yn ôl. Cliriodd y ffermwyr cyntaf y coetir â bwyeill a thân a chadw anifeiliaid, yn eu plith ddefaid bach brown fel defaid Soay heddiw. Mae eu beddrodau cerrig, a godwyd i’w meirw, yn dal i sefyll yn y caeau a’r bryniau a ffermient.[[cite:" + _AF + "]]"),
    ("A tomb like this one was work for many hands. The slabs had to be found, prised loose and dragged into place, and the chamber built so that its walls held up the weight of its roof. Then the cairn was raised round it, and it marked the place of the dead on the hillside.[[cite:" + _CB + "]]",
     "Gwaith llawer pâr o ddwylo oedd beddrod fel hwn. Rhaid oedd dod o hyd i’r slabiau, eu rhyddhau a’u llusgo i’w lle, a chodi’r siambr fel bod ei waliau’n dal pwysau ei tho. Yna codwyd y garnedd o’i chwmpas, ac roedd yn nodi man y meirw ar ochr y bryn.[[cite:" + _CB + "]]"),
    ("Beddau Folau stands apart from the great long cairns of south-east Wales. Clyro Court, the other tomb on this page, lies 22.9 miles to the south-east, close to the long cairns of the Black Mountains round Talgarth and Hay, and their story is told on the site’s pages on the long barrows of Talgarth and of Pipton and Ffostyll. Beddau Folau is a smaller tomb, alone in its hills, but it was raised in the same age by the same farming people of Wales.[[cite:" + _CB + "," + _AF + "]]",
     "Saif Beddau Folau ar wahân i garneddau hir mawr de-ddwyrain Cymru. Mae Clyro Court, y beddrod arall ar y dudalen hon, 22.9 milltir i’r de-ddwyrain, yn agos at garneddau hir y Mynyddoedd Duon o amgylch Talgarth a’r Gelli, ac adroddir eu hanes ar dudalennau’r wefan ar hirgrugiau Talgarth ac ar Pipton a Ffostyll. Beddrod llai yw Beddau Folau, ar ei ben ei hun yn ei fryniau, ond fe’i codwyd yn yr un oes gan yr un bobl ffermio yng Nghymru.[[cite:" + _CB + "," + _AF + "]]"),

    ("## The Hills of Cwmdeuddwr",
     "## Bryniau Cwmdeuddwr"),
    ("Lewis described in 1834 a parish ‘nearly ten miles in length, and in the central part nearly five miles in breadth’, of which only a small part was ploughed. The rest, ‘being chiefly mountainous, affords excellent pasturage to numerous flocks of sheep and herds of cattle’. He wrote that ‘some of the loftiest hills command a fine view, extending to the Brecknockshire Beacons, and the mountains of Plinlimmon and Cader Idris’.[[cite:" + _LW + "]]",
     "Disgrifiodd Lewis yn 1834 blwyf bron yn ddeng milltir o hyd a bron yn bum milltir o led yn ei ganol, ac ychydig ohono’n unig dan yr aradr. Roedd y gweddill, yn fynyddig gan mwyaf, yn borfa ragorol i ddiadelloedd niferus o ddefaid a gyrroedd o wartheg. Ysgrifennodd fod golygfa o rai o’r bryniau uchaf hyd at Fannau Brycheiniog a mynyddoedd Pumlumon a Chadair Idris.[[cite:" + _LW + "]]"),
    ("He knew the valley of the Elan too, where the Cwm Elan lead mines had been found in 1796, and a small chapel of ease at Nantgwyllt, built in 1772, about four miles from the parish church of St Bridget. That church had been rebuilt in 1778. All of this was the country of hill farms, sheep walks and moorland in which the monuments on this page still lie.[[cite:" + _LW + "]]",
     "Roedd yn adnabod dyffryn Elan hefyd, lle cafwyd mwyngloddiau plwm Cwm Elan yn 1796, a chapel anwes bach yn Nantgwyllt, a godwyd yn 1772, tua phedair milltir o eglwys y plwyf, eglwys Sant Ffraid. Roedd yr eglwys honno wedi’i hailgodi yn 1778. Gwlad ffermydd mynydd, rhosydd defaid a rhostir oedd hyn i gyd, a dyma’r wlad lle mae’r henebion ar y dudalen hon o hyd.[[cite:" + _LW + "]]"),
    ("Long before Lewis, John Leland crossed into these hills from the abbey of Strata Florida. R. W. Banks, writing in Archaeologia Cambrensis in 1880, placed the journey about the time of the abbey’s surrender, and traced Leland’s road across the swampy ground of Cwmtoyddwr by the old monks’ road and then by mountain tracks to the river Elan. From the high ground Leland wrote: ‘I standing on Creggenaugllin saw no place within sight, no wood, but al hill pastures.’[[cite:" + _BK + "]]",
     "Ymhell cyn Lewis, croesodd John Leland i’r bryniau hyn o abaty Ystrad Fflur. Gosododd R. W. Banks, yn ysgrifennu yn Archaeologia Cambrensis yn 1880, y daith tua adeg ildio’r abaty, ac olrhain ffordd Leland ar draws tir corsiog Cwmdeuddwr ar hyd hen ffordd y mynachod ac yna ar hyd llwybrau mynydd at afon Elan. O’r tir uchel ysgrifennodd Leland: ‘I standing on Creggenaugllin saw no place within sight, no wood, but al hill pastures.’[[cite:" + _BK + "]]"),
    ("This was Welsh country through and through. The Welsh scholar Dafydd Ifans, writing for the Honourable Society of Cymmrodorion, showed that Cymraeg lasted longer in Cwmdeuddwr, west of Rhayader, than in St Harmon, which Kilvert had heard was by then the only Welsh-speaking parish in Radnorshire; it held on above all on the farms that bordered Cardiganshire. The hill farmers who kept the old tongue were the last neighbours of these stones to know their names in the language that gave them.[[cite:" + _IF + "]]",
     "Gwlad Gymreig i’r carn oedd hon. Dangosodd yr ysgolhaig Dafydd Ifans, yn ysgrifennu i Anrhydeddus Gymdeithas y Cymmrodorion, fod y Gymraeg wedi para’n hwy yng Nghwmdeuddwr, i’r gorllewin o Raeadr, nag yn Sant Harmon, y clywsai Kilvert mai hwnnw erbyn hynny oedd yr unig blwyf Cymraeg yn Sir Faesyfed; daliodd ei thir yn enwedig ar y ffermydd a ffiniai â Cheredigion. Y ffermwyr mynydd a gadwodd yr hen iaith oedd cymdogion olaf y meini hyn i adnabod eu henwau yn yr iaith a’u rhoddodd.[[cite:" + _IF + "]]"),

    ("## What Are the Cists of Cefn Troedrhiw-drain and Nant y Llyn?",
     "## Beth Yw Cistiau Cefn Troedrhiw-drain a Nant y Llyn?"),
    ("A cist is a small box of stone slabs, set into the ground to hold a burial; Davies called it by its Cymraeg name, cistfaen, ‘or stone chamber’. It is far smaller than the chambers of the great tombs of the first farmers. Cadw dates both of the cists on this page as probably of the Bronze Age, about 2300 to 800 BC.[[cite:" + _CISTS + "]]",
     "Blwch bach o slabiau cerrig yw cist, wedi’i osod yn y ddaear i ddal claddedigaeth; galwodd Davies hi wrth ei henw Cymraeg, cistfaen, ‘or stone chamber’. Mae’n llawer llai na siambrau beddrodau mawr y ffermwyr cyntaf. Mae Cadw yn dyddio’r ddwy gist ar y dudalen hon i’r Oes Efydd yn ôl pob tebyg, tua 2300 i 800 CC.[[cite:" + _CISTS + "]]"),
    ("The Cefn Troedrhiw-drain cist, RD214, lies in open moorland on the upland plateau of Cefn Troedrhiw-drain, 2.1 miles west of Beddau Folau and 2.0 miles north-east of the Claerwen dam. It is stone-built and sub-rectangular, about 0.9 metres from north to south by 0.75 metres across. Its sides are small slabs set upright in the ground, earthfast to a depth of at least 0.35 metres. The cist is now open to the sky.[[cite:" + _CT + "]]",
     "Mae cist Cefn Troedrhiw-drain, RD214, ar rostir agored ar lwyfandir uchel Cefn Troedrhiw-drain, 2.1 milltir i’r gorllewin o Feddau Folau a 2.0 filltir i’r gogledd-ddwyrain o argae Claerwen. Mae wedi’i chodi o gerrig ac yn is-betryal, tua 0.9 metr o’r gogledd i’r de a 0.75 metr ar draws. Slabiau bach wedi’u gosod yn unionsyth yn y ddaear yw ei hochrau, wedi’u sodro yno i ddyfnder o 0.35 metr o leiaf. Mae’r gist yn agored i’r awyr bellach.[[cite:" + _CT + "]]"),
    ("The Nant y Llyn cist, RD211, lies 1.9 miles north-north-east of Beddau Folau, in open moorland on the east-facing plateau of Cefn Rhydoldog, immediately below and east of Esgair Penygarreg. It is a little longer and narrower than its neighbour, about 1.2 metres from north to south by 0.6 metres across, and it is built of larger slabs, earthfast to at least 0.45 metres. It too is now open.[[cite:" + _CN + "]]",
     "Mae cist Nant y Llyn, RD211, 1.9 milltir i’r gogledd-gogledd-ddwyrain o Feddau Folau, ar rostir agored ar lwyfandir Cefn Rhydoldog sy’n wynebu’r dwyrain, yn union islaw Esgair Penygarreg ac i’r dwyrain ohoni. Mae ychydig yn hwy ac yn gulach na’i chymydog, tua 1.2 metr o’r gogledd i’r de a 0.6 metr ar draws, ac mae wedi’i chodi o slabiau mwy, wedi’u sodro yn y ddaear i 0.45 metr o leiaf. Mae hithau’n agored bellach hefyd.[[cite:" + _CN + "]]"),
    ("Both cists are small, neither more than 1.2 metres long, and both lie on the high plateaux rather than in the valleys. Cadw gives each its longer side from north to south, and both are now open, so that their stone walls stand open on the moor. Their builders chose the high ground of the hills west of Rhayader, as the builder of Beddau Folau had done long before them.[[cite:" + _CISTS + "," + _CB + "]]",
     "Mae’r ddwy gist yn fach, dim mwy na 1.2 metr o hyd yr un, ac mae’r ddwy ar y llwyfandiroedd uchel yn hytrach nag yn y dyffrynnoedd. Mae Cadw yn rhoi ochr hwyaf pob un o’r gogledd i’r de, ac mae’r ddwy’n agored bellach, fel bod eu waliau cerrig yn sefyll yn agored ar y rhos. Dewisodd eu hadeiladwyr dir uchel y bryniau i’r gorllewin o Raeadr, fel y gwnaethai adeiladydd Beddau Folau ymhell o’u blaen.[[cite:" + _CISTS + "," + _CB + "]]"),

    ("## Other Ancient Graves Round Rhayader",
     "## Beddau Hynafol Eraill o Gwmpas Rhaeadr"),
    ("These cists are not alone in the district. Davies wrote in 1912 that there was ‘scarcely a district in the whole shire’ without its ancient mounds, and he named Rhayader and St Harmon in the north among the places with well-known specimens of ‘these prehistoric graves’. He told of a mound opened near Llanelwedd in 1906 which held a cistfaen, ‘or stone chamber’, set in the centre of a stone circle.[[cite:" + _DV + "]]",
     "Nid yw’r cistiau hyn ar eu pennau eu hunain yn yr ardal. Ysgrifennodd Davies yn 1912 mai prin oedd unrhyw ardal yn y sir gyfan heb ei hen dwmpathau, ac enwodd Raeadr a Sant Harmon yn y gogledd ymhlith y lleoedd ag enghreifftiau adnabyddus o’r beddau cynhanesyddol hyn. Adroddodd am dwmpath a agorwyd ger Llanelwedd yn 1906 a ddaliai gistfaen, ‘or stone chamber’, wedi’i gosod yng nghanol cylch cerrig.[[cite:" + _DV + "]]"),
    ("The hills round Rhayader keep the tools of these early people too. In November 1910, Davies recorded, a stone hammer was unearthed on Esgyrnderw Hill near Rhayader, ‘a good specimen’, perforated by a hole an inch across for its handle. The bronze tools and weapons of Radnorshire, among them a blade from Cwmdeuddwr, have their own page on the site.[[cite:" + _DV + "]]",
     "Mae’r bryniau o gwmpas Rhaeadr yn cadw offer y bobl gynnar hyn hefyd. Ym mis Tachwedd 1910, cofnododd Davies, cloddiwyd morthwyl carreg ar Fryn Esgyrnderw ger Rhaeadr, ‘a good specimen’, â thwll modfedd ar ei draws ar gyfer ei goes. Mae gan offer ac arfau efydd Sir Faesyfed, yn eu plith lafn o Gwmdeuddwr, eu tudalen eu hunain ar y wefan.[[cite:" + _DV + "]]"),

    ("## The Lakes Below the Cists",
     "## Y Llynnoedd Islaw’r Cistiau"),
    ("The valleys below these moors have changed more than the moors themselves. The city of Birmingham dammed the Elan and the Claerwen to send their water to the city. Davies described the Caban Coch dam, at the junction of the Claerwen and the Elan, as ‘the first of a series of dams’ which turned the valley into three great lakes, the Caban Coch reservoir and the Penygarreg and Craig Goch supply reservoirs above it, with their dams at 820, 945 and 1040 feet.[[cite:" + _DV + "]]",
     "Mae’r dyffrynnoedd islaw’r rhosydd hyn wedi newid mwy na’r rhosydd eu hunain. Argaeodd dinas Birmingham Elan a Chlaerwen i anfon eu dŵr i’r ddinas. Disgrifiodd Davies argae Caban Coch, ar gymer Claerwen ac Elan, fel y cyntaf o gyfres o argaeau a drodd y dyffryn yn dri llyn mawr, cronfa Caban Coch a chronfeydd cyflenwi Pen-y-garreg a Chraig Goch uwch ei phen, â’u hargaeau ar 820, 945 a 1040 troedfedd.[[cite:" + _DV + "]]"),
    ("By 1912, he wrote, Birmingham had acquired upwards of 40,000 acres of land in the watershed. The houses of Nantgwyllt and Cwm Elan, both linked with the poet Shelley’s stay in Radnorshire, ‘now lie fathoms deep beneath the waters of the Birmingham reservoirs’. The story of the drowned farms, chapel and school of the Elan is told on the site’s page on the Elan Valley dams.[[cite:" + _DV + "]]",
     "Erbyn 1912, ysgrifennodd, roedd Birmingham wedi prynu dros 40,000 erw o dir yn y dalgylch. Mae tai Nantgwyllt a Chwm Elan, ill dau’n gysylltiedig ag arhosiad y bardd Shelley yn Sir Faesyfed, bellach yn gorwedd yn ddwfn dan ddyfroedd cronfeydd Birmingham. Adroddir hanes ffermydd, capel ac ysgol Elan a foddwyd ar dudalen y wefan ar argaeau Cwm Elan.[[cite:" + _DV + "]]"),
    ("The cists lie above all this, on the plateaux. The Nant y Llyn cist is immediately below Esgair Penygarreg, a ridge that shares its name with the Penygarreg reservoir, one of the Elan lakes; Cefn Troedrhiw-drain is 2.0 miles from the Claerwen dam. The water filled the valleys, but the high moor where the Bronze Age people laid their dead is still open ground.[[cite:" + _CISTS + "," + _DV + "]]",
     "Mae’r cistiau uwchlaw hyn i gyd, ar y llwyfandiroedd. Mae cist Nant y Llyn yn union islaw Esgair Penygarreg, crib sy’n rhannu ei henw â chronfa Pen-y-garreg, un o lynnoedd Elan; mae Cefn Troedrhiw-drain 2.0 filltir o argae Claerwen. Llanwodd y dŵr y dyffrynnoedd, ond mae’r rhos uchel lle gosododd pobl yr Oes Efydd eu meirw yn dir agored o hyd.[[cite:" + _CISTS + "," + _DV + "]]"),

    ("## What Is Clyro Court Chambered Tomb?",
     "## Beth Yw Beddrod Siambr Clyro Court?"),
    ("Far down the Wye, Clyro Court Chambered Tomb, RD203, is a Neolithic tomb on a river terrace. Cadw places it in improved pasture on the leading edge of a substantial, prominent terrace that faces south over the river. What shows is a grass-covered stony cairn, oval, about 32 metres long from north-east to south-west, up to 16.5 metres wide and up to 0.7 metres high.[[cite:" + _CC + "]]",
     "Ymhell i lawr dyffryn Gwy, beddrod Neolithig ar deras afon yw Beddrod Siambr Clyro Court, RD203. Mae Cadw yn ei osod mewn porfa wedi’i gwella ar ymyl blaen teras sylweddol, amlwg, sy’n wynebu’r de dros yr afon. Yr hyn sydd i’w weld yw carnedd garegog dan laswellt, hirgron, tua 32 metr o hyd o’r gogledd-ddwyrain i’r de-orllewin, hyd at 16.5 metr o led a hyd at 0.7 metr o uchder.[[cite:" + _CC + "]]"),
    ("!! mon-clyro-court", "!! mon-clyro-court"),
    ("At its south-western end lie the remains of the chamber: five orthostats, great slabs still set firm in the earth. The largest is 1.8 metres long and 0.3 metres thick. In Cadw’s description the tomb would have had a chamber and an entrance passage, under an earthen barrow or a stone cairn.[[cite:" + _CC + "]]",
     "Yn ei phen de-orllewinol mae gweddillion y siambr: pum orthostat, slabiau mawr sy’n dal yn gadarn yn y ddaear. Mae’r mwyaf yn 1.8 metr o hyd a 0.3 metr o drwch. Yn nisgrifiad Cadw byddai gan y beddrod siambr a chyntedd mynediad, dan grug pridd neu garnedd gerrig.[[cite:" + _CC + "]]"),
    ("So Clyro Court is a much longer mound than Beddau Folau, more than four times its length, with its chamber at one end. Its builders chose a site that stands out: the front edge of a terrace above the Wye, facing south across the river towards the Black Mountains. Its five great stones are still earthfast, held in the ground where they were set.[[cite:" + _CC + "," + _CB + "]]",
     "Felly mae Clyro Court yn dwmpath llawer hwy na Beddau Folau, fwy na phedair gwaith ei hyd, a’i siambr yn un pen. Dewisodd ei adeiladwyr safle amlwg: ymyl blaen teras uwchben Gwy, yn wynebu’r de ar draws yr afon tua’r Mynyddoedd Duon. Mae ei bum maen mawr yn dal wedi’u sodro yn y ddaear lle gosodwyd hwy.[[cite:" + _CC + "," + _CB + "]]"),

    ("## Clyro on the Wye",
     "## Cleirwy ar Lan Gwy"),
    ("The tomb takes its name from Clyro Court, a house in the parish of Clyro. Lewis gave the Welsh form of the parish name as Claerwy. Davies, in 1912, set Llowes and Clyro on the left bank of the Wye and named among their houses Court-Evan-Gwynne and Clyro Court, ‘houses well known to artists and antiquaries of many a shire’. Lewis had found two villas in the parish in 1834 that were the property of Thomas Baskerville Mynors Baskerville.[[cite:" + _LC + "," + _DV + "]]",
     "Mae’r beddrod yn cymryd ei enw o Clyro Court, tŷ ym mhlwyf Cleirwy. Rhoddodd Lewis ffurf Gymraeg enw’r plwyf fel Claerwy. Gosododd Davies, yn 1912, Lowes a Chleirwy ar lan chwith Gwy ac enwi ymhlith eu tai Gwrt Evan Gwynne a Clyro Court, tai adnabyddus i arlunwyr a hynafiaethwyr o lawer sir. Roedd Lewis wedi cael dau fila yn y plwyf yn 1834 a oedd yn eiddo i Thomas Baskerville Mynors Baskerville.[[cite:" + _LC + "," + _DV + "]]"),
    ("The parish has a long record. By the time the Roman governor Frontinus arrived in AD 73 or 74, in the wars against the Silures, Roman soldiers had been stationed in a fort at Clyro on the Wye for up to twenty years. Lewis noted vestiges of an ancient castle, and the memory of an early monastery in lands still called Tir y Myneich, the land of the monks. The church is dedicated to St Michael, and the parish had, in Lewis’s words, ‘a mineral spring, the water of which is regarded as efficacious in the cure of diseases of the eye’.[[cite:" + _GU + "," + _LC + "]]",
     "Mae gan y plwyf hanes hir. Erbyn i’r llywodraethwr Rhufeinig Frontinus gyrraedd yn 73 neu 74 OC, yn y rhyfeloedd yn erbyn y Silwriaid, roedd milwyr Rhufeinig wedi’u lleoli mewn caer yng Nghleirwy ar lan Gwy ers hyd at ugain mlynedd. Nododd Lewis olion hen gastell, a’r cof am fynachlog gynnar mewn tiroedd a elwir o hyd yn Tir y Myneich. Mae’r eglwys wedi’i chysegru i Sant Mihangel, ac roedd yn y plwyf, yng ngeiriau Lewis, ffynnon fwynol y credid bod ei dŵr yn gwella clefydau’r llygad.[[cite:" + _GU + "," + _LC + "]]"),
    ("One of Clyro’s curates carried its name far. Francis Kilvert served as curate of Clyro from 1865 to 1872, and his famous diary is full of the Radnorshire people he visited. Dafydd Ifans showed that Kilvert learned enough Cymraeg to read the place-names round him, and that the old language had left its words in the English of the parish. Davies listed Court Evan Gwynne in Clyro among the places in the south of the county with well-known prehistoric graves.[[cite:" + _IF + "," + _DV + "]]",
     "Aeth un o guradiaid Cleirwy ag enw’r plwyf ymhell. Bu Francis Kilvert yn gurad Cleirwy o 1865 hyd 1872, ac mae ei ddyddiadur enwog yn llawn o bobl Maesyfed yr ymwelai â hwy. Dangosodd Dafydd Ifans fod Kilvert wedi dysgu digon o Gymraeg i ddeall yr enwau lleoedd o’i gwmpas, a bod yr hen iaith wedi gadael ei geiriau yn Saesneg y plwyf. Rhestrodd Davies Gwrt Evan Gwynne yng Nghleirwy ymhlith y lleoedd yn ne’r sir â beddau cynhanesyddol adnabyddus.[[cite:" + _IF + "," + _DV + "]]"),

    ("## Neighbours Across the Wye",
     "## Cymdogion Dros Afon Gwy"),
    ("Clyro Court looks south over the Wye to the country of the long cairns of the Black Mountains. The nearest of them, Pen-y-Wyrlod on the common above Llanigon, lies 2.2 miles to the south-south-east, across the river. Little Lodge lies 3.7 miles to the south-south-west, Pipton 4.9 miles to the south-west and the twin barrows of Ffostyll 5.5 miles to the south-south-west. Gwernvale, by Crickhowell, is 14.9 miles to the south.[[cite:" + _CC + "]]",
     "Mae Clyro Court yn edrych tua’r de dros Wy at wlad carneddau hir y Mynyddoedd Duon. Mae’r agosaf ohonynt, Pen-y-wyrlod ar y comin uwchben Llanigon, 2.2 milltir i’r de-dde-ddwyrain, dros yr afon. Mae Little Lodge 3.7 milltir i’r de-dde-orllewin, Pipton 4.9 milltir i’r de-orllewin a dau hirgrug Ffostyll 5.5 milltir i’r de-dde-orllewin. Mae Gwernvale, ger Crucywel, 14.9 milltir i’r de.[[cite:" + _CC + "]]"),
    ("Those tombs are told on their own pages, with the long cairns of Talgarth and Llangors and the story of how the first farmers of the Black Mountains built them. Clyro Court stands on the northern bank of the same stretch of the Wye, and Beddau Folau far up the river in the hills above Rhayader. Between them they show the first farmers of Wales raising their tombs at both ends of the Wye’s course through Radnorshire, in the valley by Hay and on the moorland by the Elan.[[cite:" + _CC + "," + _CB + "]]",
     "Adroddir hanes y beddrodau hynny ar eu tudalennau eu hunain, gyda charneddau hir Talgarth a Llan-gors a’r hanes sut y codwyd hwy gan ffermwyr cyntaf y Mynyddoedd Duon. Saif Clyro Court ar lan ogleddol yr un darn o Wy, a Beddau Folau ymhell i fyny’r afon yn y bryniau uwchben Rhaeadr. Rhyngddynt maent yn dangos ffermwyr cyntaf Cymru yn codi eu beddrodau ar ddau ben cwrs Gwy drwy Sir Faesyfed, yn y dyffryn ger y Gelli ac ar y rhostir ger Elan.[[cite:" + _CC + "," + _CB + "]]"),

    ("## What Do These Four Monuments Tell Together?",
     "## Beth Mae’r Pedair Heneb yn ei Adrodd Gyda’i Gilydd?"),
    ("Taken together, the four tell the story of burial in Radnorshire across two great ages. Beddau Folau, the place of graves, keeps its chamber of six slabs under the turf in the hills west of Rhayader, raised by the first farmers of Wales between about 4,400 and 2,900 BC. Clyro Court keeps its five standing stones at the end of its long oval cairn on its terrace above the Wye, looking towards the Black Mountains and the tombs of Talgarth and Llanigon.[[cite:" + _CB + "," + _CC + "]]",
     "Gyda’i gilydd, mae’r pedair yn adrodd hanes claddu yn Sir Faesyfed dros ddwy oes fawr. Mae Beddau Folau, man y beddau, yn cadw ei siambr o chwe slab dan y dywarchen yn y bryniau i’r gorllewin o Raeadr, a godwyd gan ffermwyr cyntaf Cymru rhwng tua 4,400 a 2,900 CC. Mae Clyro Court yn cadw ei bum maen ar ben ei garnedd hirgron ar ei deras uwchben Gwy, yn edrych tua’r Mynyddoedd Duon a beddrodau Talgarth a Llanigon.[[cite:" + _CB + "," + _CC + "]]"),
    ("The cists of Cefn Troedrhiw-drain and Nant y Llyn belong to the people who came after, probably in the Bronze Age, who laid their dead in small boxes of stone on the high plateaux. Below them the Elan and the Claerwen now lie under the lakes, and the hill farms of Cwmdeuddwr, where Cymraeg held on late, still graze the moors. The stones have stayed where they were set, in the uplands and by the river, and they are kept today as monuments of the earliest people of this part of Wales.[[cite:" + _CISTS + "," + _DV + "," + _IF + "]]",
     "Perthyn cistiau Cefn Troedrhiw-drain a Nant y Llyn i’r bobl a ddaeth wedyn, yn yr Oes Efydd yn ôl pob tebyg, a osododd eu meirw mewn blychau bach o gerrig ar y llwyfandiroedd uchel. Islaw iddynt mae Elan a Chlaerwen bellach dan y llynnoedd, ac mae ffermydd mynydd Cwmdeuddwr, lle daliodd y Gymraeg ei thir yn hir, yn pori’r rhosydd o hyd. Mae’r meini wedi aros lle gosodwyd hwy, yn yr ucheldir ac wrth yr afon, ac fe’u cedwir heddiw yn henebion o bobl gynharaf y rhan hon o Gymru.[[cite:" + _CISTS + "," + _DV + "," + _IF + "]]"),

    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Mawr Cerrig Cymru"),
    ("-> place-long-barrows-of-gwernyfed-and-llanigon.html | The Long Barrows of Pipton, Ffostyll, Little Lodge and Pen-y-Wyrlod",
     "-> place-long-barrows-of-gwernyfed-and-llanigon.html | Hirgrugiau Pipton, Ffostyll, Little Lodge a Phen-y-wyrlod"),
    ("-> place-long-barrows-of-talgarth-and-llangors.html | The Long Barrows of Talgarth and Llangors",
     "-> place-long-barrows-of-talgarth-and-llangors.html | Hirgrugiau Talgarth a Llan-gors"),
    ("-> place-gwernvale-garn-coch-and-bailey-bach.html | Gwernvale, Garn Coch and Bailey Bach",
     "-> place-gwernvale-garn-coch-and-bailey-bach.html | Gwernvale, Garn Goch a Bailey Bach"),
    ("-> event-the-first-farmers.html | The First Farmers",
     "-> event-the-first-farmers.html | Y Ffermwyr Cyntaf"),
    ("-> town-rhayader.html | The Town of Rhayader",
     "-> town-rhayader.html | Tref Rhaeadr Gwy"),
    ("-> place-rhayader-castle.html | Rhayader Castle",
     "-> place-rhayader-castle.html | Castell Rhaeadr Gwy"),
    ("-> place-elan.html | The Elan Valley Dams",
     "-> place-elan.html | Argaeau Cwm Elan"),
    ("-> place-claerwen.html | Claerwen Dam",
     "-> place-claerwen.html | Argae Claerwen"),
    ("-> story-grange-of-cwmdeuddwr.html | The Grange of Cwmdeuddwr",
     "-> story-grange-of-cwmdeuddwr.html | Maenor Cwmdeuddwr"),
    ("-> place-cantref-gwerthrynion-ceri.html | Gwerthrynion and Ceri",
     "-> place-cantref-gwerthrynion-ceri.html | Gwerthrynion a Cheri"),
    ("-> story-radnorshire-cymraeg.html | When Radnorshire Spoke Cymraeg",
     "-> story-radnorshire-cymraeg.html | Pan Siaradai Maesyfed Gymraeg"),
    ("-> story-radnorshire-bronze-tools.html | Radnorshire’s Bronze Tools and Weapons",
     "-> story-radnorshire-bronze-tools.html | Offer ac Arfau Efydd Sir Faesyfed"),
    ("-> place-cantref-elfael.html | The Cantref of Elfael",
     "-> place-cantref-elfael.html | Cantref Elfael"),
    ("-> town-hay-on-wye.html | Hay-on-Wye",
     "-> town-hay-on-wye.html | Y Gelli Gandryll"),
    ("-> place-hay-castle.html | Hay Castle",
     "-> place-hay-castle.html | Castell y Gelli"),
])

PLACES = [
    ("beddau-folau-clyro-and-the-cists-of-rhayader", "Beddau Folau, Clyro and the Cists of Rhayader", "Beddau Folau, Cleirwy a Chistiau Rhaeadr Gwy", "ancient", 52.28148, -3.58170,
     "Neolithic", "dolmen", "",
     "Four Radnorshire monuments: the Neolithic chambered tombs of Beddau Folau in the hills west of Rhayader and Clyro Court above the Wye near Hay, and two Bronze Age burial cists on the moors of Cefn Troedrhiw-drain and Cefn Rhydoldog.",
     "Pedair heneb yn Sir Faesyfed: beddrodau siambr Neolithig Beddau Folau yn y bryniau i’r gorllewin o Raeadr Gwy a Clyro Court uwchben Gwy ger y Gelli, a dwy gist gladdu o’r Oes Efydd ar rosydd Cefn Troedrhiw-drain a Chefn Rhydoldog."),
]

PHOTOS = {
 "beddau-folau-clyro-and-the-cists-of-rhayader": ("Esgair Penygarreg - geograph.org.uk - 1241722.jpg", "The summit of Esgair Penygarreg in the hills west of Rhayader, above the cist of Nant y Llyn", "Copa Esgair Penygarreg yn y bryniau i’r gorllewin o Raeadr Gwy, uwchben cist Nant y Llyn", "Anton Ciritis, CC BY-SA 2.0"),
}
