"""The fuller place pages, monuments of Wales, batch 37, part 83 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled standing stones of the parish of Llywel and the
Cray, at the head of the Usk, the Crai and the Tawe: Cwm Henwen standing stone, Llywel (BR346), Gwern-Wyddog Standing
Stone, Llywel (BR144), Troed Rhiw Wen Prehistoric Standing Stone, Llywel (BR269), Waun Leuci Standing Stone, Cray
(BR255) and Waunewydd standing stone, Cray (BR336). Page id "standing-stones-of-llywel-and-the-cray", pinned at
Gwern-Wyddog.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night37.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered for these five, so no Coflein cite is given for them) and printed accounts read
on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Cray (Crai)',
'Devynock (Devynog)' and 'Capel-Callwen', and vol. 2, 'Llywel'; Christopher J. Evans, Breconshire (Cambridge County
Geographies, Cambridge, 1912), pp. 16-17, 92-93, 155, 164 and 167; John Lloyd, The Great Forest of Brecknock (London:
Bedford Press, 1905), pp. 1-2.
Reused keys: m59-lewis-llywel, m59-lewis-trecastle, m59-jones-boundary, m59-jones-roman, m59-jones-llywel,
m59-cadw-mynyddbach, m59-cadw-nanttarw, m59-cadw-waunllwyd (file 59); d10s-cadw-duon, d10s-cadw-llia
(src/place_long_ancient_l.py).
Care taken: Cadw's "probably" stays for every date; each stone keeps the rock Cadw gives it (no rock is named for
Waunewydd beyond Cadw's "weathered stone"); the smaller stones beside Cwm Henwen and Troed Rhiw Wen keep Cadw's own
words ("may be associated"; "now recumbent"); the stones round Gwern-Wyddog are "likely to be the result of modern
clearance", as Cadw says; no stone is said to be aligned on anything or to mark any route; Lewis's derivation of the
name Llywel and Jones's are each kept to their writer; Evans's line on the Trecastle camp is his; the Llywel Stone is
linked to its own long read and not retold; the forest boundary is told only as the 1815 paper gives it, and no stone
is placed inside or outside the forest.
Distances from lat/lon (Cadw: Cwm Henwen 51.94982,-3.70434; Gwern-Wyddog 51.94137,-3.69873; Troed Rhiw Wen
51.91735,-3.69380; Waun Leuci 51.88025,-3.66538; Waunewydd 51.89748,-3.63727; file 59: Mynydd Bach Trecastell
51.96591,-3.69975, Nant Tarw 51.91859,-3.71879, Waun Llwyd 51.90530,-3.73311; site places: Usk Reservoir
51.9459,-3.6997; Crai Reservoir 51.8820,-3.6232; Cerrig Duon 51.873,-3.670; Maen Llia 51.861,-3.563; towns_geo:
Brecon 51.9461,-3.3889, Llandovery 51.9941,-3.7964): Cwm Henwen to Gwern-Wyddog 0.6 miles SSE (158); Gwern-Wyddog to
Troed Rhiw Wen 1.7 S (173); Troed Rhiw Wen to Waun Leuci 2.8 SSE (155); Waun Leuci to Waunewydd 1.7 NE (45); Troed
Rhiw Wen to Waunewydd 2.8 ESE (120); Cwm Henwen to Waun Leuci 5.1 SSE (161); Gwern-Wyddog to the Usk Reservoir pin 0.3
N (352); Cwm Henwen to the Usk Reservoir pin 0.3 SE (144); Cwm Henwen to Mynydd Bach Trecastell 1.1 N (10); Troed
Rhiw Wen to Nant Tarw 1.1 W (275); Troed Rhiw Wen to Waun Llwyd 1.9 WSW (244); Waun Leuci to Cerrig Duon 0.5 SSW
(201); Waunewydd to the Crai Reservoir 1.2 SSE (151); Waun Leuci to Maen Llia 4.6 ESE (107); Waunewydd to Maen Llia
4.0 SE (128); Gwern-Wyddog to Brecon 13.2 E (88); Gwern-Wyddog to Llandovery 5.5 NW (311).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m83-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWIS1 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834)"
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_EVB = ("Christopher J. Evans (scan on the Internet Archive)", "Christopher J. Evans (sgan ar yr Internet Archive)")
_EV = "Christopher J. Evans, Breconshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1912)"
_LOB = ("John Lloyd (scan on the Internet Archive)", "John Lloyd (sgan ar yr Internet Archive)")

_CH = "m83-cadw-cwmhenwen"
_GW = "m83-cadw-gwernwyddog"
_TR = "m83-cadw-troedrhiwwen"
_WL = "m83-cadw-waunleuci"
_WN = "m83-cadw-waunewydd"
_LLY = "m83-lewis-llywel"
_LCR = "m83-lewis-cray"
_LDV = "m83-lewis-devynock"
_LCA = "m83-lewis-capelcallwen"
_EVR = "m83-evans-rivers"
_EVA = "m83-evans-antiquities"
_EVP = "m83-evans-parishes"
_LF = "m83-lloyd-forest"
_ML = "m59-lewis-llywel"
_MT = "m59-lewis-trecastle"
_JB = "m59-jones-boundary"
_JR = "m59-jones-roman"
_JL = "m59-jones-llywel"
_MB = "m59-cadw-mynyddbach"
_NT = "m59-cadw-nanttarw"
_WLL = "m59-cadw-waunllwyd"
_CD = "d10s-cadw-duon"
_MLL = "d10s-cadw-llia"
_LLYW = _CH + "," + _GW + "," + _TR
_CRAY = _WL + "," + _WN
_ALL = _LLYW + "," + _CRAY


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CH] = src(
    "Cadw: BR346", "Cadw: BR346", "Cwm Henwen standing stone, Llywel, scheduled monument BR346", *_CADW,
    "Cadw’s description: a fine standing stone, probably dating to the Bronze Age (c. 2300–800 BC), in enclosed rough pasture on the east-facing slopes above and to the west of Cwm Henwen, on the flanks of Mynydd Bach Trecastle, with fine views round the whole eastern arc, particularly down the valley of the Afon Usk. The stone is of an unusual old red sandstone and measures 0.85 m in height, 1.2 m in thickness from east to west by 0.4 m in width. A smaller upright stone, which may be associated, stands c. 0.8 m to the east-north-east.",
    "Disgrifiad Cadw: maen hir braf, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn porfa arw gaeedig ar y llethrau sy’n wynebu’r dwyrain uwchlaw Cwm Henwen ac i’r gorllewin ohono, ar ystlys Mynydd Bach Trecastell, â golygfeydd braf dros yr holl orwel dwyreiniol, yn enwedig i lawr dyffryn afon Wysg. Mae’r maen o hen dywodfaen coch anarferol ac yn mesur 0.85 m o uchder, 1.2 m o drwch o’r dwyrain i’r gorllewin a 0.4 m o led. Mae maen unionsyth llai, a all fod yn perthyn iddo, tua 0.8 m i’r dwyrain-gogledd-ddwyrain.",
    url=_AM + "129256-cwm-henwen-standing-stone-llywel")
CITES[_GW] = src(
    "Cadw: BR144", "Cadw: BR144", "Gwern-Wyddog Standing Stone, Llywel, scheduled monument BR144", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is roughly lozenge shaped, formed of conglomerate, 2.3 m high, 1.2 m wide and 1.4 m thick, and stands on a gentle south-east-facing slope. There are small stones round the base and a larger recumbent one just to the north, but these are likely to be the result of modern clearance.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn fras ar siâp losen, o gyd-dyrfaen, 2.3 m o uchder, 1.2 m o led ac 1.4 m o drwch, ac yn sefyll ar lethr esmwyth sy’n wynebu’r de-ddwyrain. Mae cerrig bach o gwmpas y bôn a charreg fwy ar ei gorwedd ychydig i’r gogledd, ond mae’n debyg mai clirio diweddar a’u gadawodd yno.",
    url=_AM + "129873-gwern-wyddog-standing-stone-llywel")
CITES[_TR] = src(
    "Cadw: BR269", "Cadw: BR269", "Troed Rhiw Wen Prehistoric Standing Stone, Llywel, scheduled monument BR269", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is a block of Old Red Sandstone and measures 1.3 m by 0.94 m. It stands to a height of 1.67 m above a base of stones. A second, now recumbent stone lies 1 m to the west and measures 0.81 m by 0.4 m by 1.7 m.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc o Hen Dywodfaen Coch yw’r maen, 1.3 m wrth 0.94 m. Saif 1.67 m o uchder uwchben sylfaen o gerrig. Mae ail faen, sydd bellach ar ei orwedd, 1 m i’r gorllewin ac yn mesur 0.81 m wrth 0.4 m wrth 1.7 m.",
    url=_AM + "131876-troed-rhiw-wen-prehistoric-standing-stone-llywel")
CITES[_WL] = src(
    "Cadw: BR255", "Cadw: BR255", "Waun Leuci Standing Stone, Cray, scheduled monument BR255", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is a large, flat slab of sandstone measuring 1.5 m by 0.25 m and stands to a height of 2.2 m. It stands in a prominent position on a natural terrace half way up the west-facing slope of the Tawe valley.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Slab mawr gwastad o dywodfaen yw’r maen, 1.5 m wrth 0.25 m, ac mae’n sefyll 2.2 m o uchder. Saif mewn lle amlwg ar deras naturiol hanner ffordd i fyny llethr dyffryn Tawe sy’n wynebu’r gorllewin.",
    url=_AM + "132068-waun-leuci-standing-stone-cray")
CITES[_WN] = src(
    "Cadw: BR336", "Cadw: BR336", "Waunewydd standing stone, Cray, scheduled monument BR336", *_CADW,
    "Cadw’s description: a fine standing stone, probably dating to the Bronze Age (c. 2300–800 BC), in enclosed pasture on the east-facing slopes above and to the west of the Afon Crai, in the foothills of the Black Mountain. The stone stands within an old field boundary and measures 1.7 m in height, 1.2 m in thickness from north-north-west to south-south-east by 0.8 m in width. It is a strikingly angular block of weathered stone with fine views up the valley towards the south-south-east. Much field clearance surrounds its base.",
    "Disgrifiad Cadw: maen hir braf, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn porfa gaeedig ar y llethrau sy’n wynebu’r dwyrain uwchlaw afon Crai ac i’r gorllewin ohoni, ym mryniau isaf y Mynydd Du. Saif y maen mewn hen ffin cae ac mae’n mesur 1.7 m o uchder, 1.2 m o drwch o’r gogledd-gogledd-orllewin i’r de-dde-ddwyrain a 0.8 m o led. Bloc onglog trawiadol o garreg hindreuliedig ydyw, â golygfeydd braf i fyny’r dyffryn tua’r de-dde-ddwyrain. Mae llawer o gerrig a gliriwyd o’r caeau o gwmpas ei fôn.",
    url=_AM + "132080-waunewydd-standing-stone-cray")
CITES[_LLY] = src(
    "Lewis, 1834, ‘Llywel’ (the hills and the church)", "Lewis, 1834, ‘Llywel’ (y bryniau a’r eglwys)", _LEWIS2 + ", ‘Llywel’", *_LEWIS,
    "‘The parish is situated in the western part of the county, on the confines of Carmarthenshire, and skirted by the river Usk.’ The village ‘is distant about a mile north-north-eastward from Trecastle’. ‘The surface is hilly and in some parts even mountainous; and from the highest elevation in this parish, called Trecastle Mountain, and situated near its southern confines, descend numerous rivulets, which have worn themselves deep furrows, through which they flow in almost every direction. Of these, such as issue from the north side of the mountains, descend into the river Gwydderig’, which ‘falls into the river Tawe. The streams which descend on the south side of these heights are received by the river Usk’. The church, ‘anciently called Llantrisant, from its dedication to three saints, viz., St. David, St. Padarn, and St. Teilo, is an ancient structure, consisting of a nave and chancel, with a strong tower at the west end, and is situated on ground of more lofty elevation than perhaps any other church in Brecknockshire, except that of Penderin’.",
    "Mae’r plwyf yng ngorllewin y sir, ar ffiniau Sir Gaerfyrddin, ac afon Wysg ar ei ymyl. Mae’r pentref tua milltir i’r gogledd-gogledd-ddwyrain o Drecastell. Mae’r tir yn fryniog, ac mewn mannau’n fynyddig; o’r man uchaf yn y plwyf, a elwir Mynydd Trecastell, ger ei ffiniau deheuol, mae llu o nentydd yn disgyn, ac maent wedi treulio rhigolau dwfn iddynt eu hunain, gan lifo i bron bob cyfeiriad. Mae’r rhai sy’n codi ar ochr ogleddol y mynyddoedd yn disgyn i afon Gwydderig, sy’n llifo i afon Tawe; derbynnir y nentydd ar ochr ddeheuol yr ucheldir gan afon Wysg. Mae’r eglwys, a elwid gynt yn Llantrisant o’i chysegru i dri sant, Dewi, Padarn a Theilo, yn adeilad hynafol, â chorff a changell a thŵr cadarn yn y pen gorllewinol, ac mae ar dir uwch nag unrhyw eglwys arall yn Sir Frycheiniog, efallai, ac eithrio eglwys Penderyn.",
    url=_IA + "topographicaldic12lewi")
CITES[_LCR] = src(
    "Lewis, 1834, ‘Cray (Crai)’", "Lewis, 1834, ‘Cray (Crai)’", _LEWIS1 + ", ‘Cray (Crai)’", *_LEWIS,
    "‘CRAY (CRAI), a chapelry in the parish and hundred of Devynock, county of Brecknock, South Wales, 9½ miles (W.) from Brecknock, containing 576 inhabitants. It is situated at the junction of the small river Crai with the Usk, which latter is here crossed by a bridge. The common of Little Forest, in this chapelry, was anciently attached to the Great Forest of Brecknock’. ‘There are several respectable residences in this chapelry, more especially in that part adjoining the vale of the Crai.’ ‘The chapel, dedicated to St. Hid, and sometimes called the chapel of Llan Hid, stands higher up the vale, on the eastern declivity of an eminence, and close to the left bank of the Crai rivulet.’ ‘In 1626, Sir John Davy, the owner of this property, bequeathed a portion of the tithes, amounting to £40 per annum, for erecting five almshouses and a free school’. ‘Some vestiges of ancient barrows are still discernible, and of carneddau on the adjacent hills.’",
    "‘CRAY (CRAI)’, capeliaeth ym mhlwyf a chantref Defynnog, Sir Frycheiniog, 9½ milltir i’r gorllewin o Aberhonddu, â 576 o drigolion; mae lle mae afon fach Crai yn ymuno ag afon Wysg, a phont yn croesi Wysg yno. Roedd comin y Fforest Fach, yn y gapeliaeth hon, ynghlwm gynt wrth Fforest Fawr Brycheiniog. Mae nifer o dai parchus yn y gapeliaeth, yn enwedig yn y rhan sydd wrth ddyffryn Crai. Saif y capel, a gysegrwyd i Sant Ilid ac a elwir weithiau yn gapel Llanilid, yn uwch i fyny’r dyffryn, ar lethr dwyreiniol bryncyn, yn agos at lan chwith nant Crai. Yn 1626 gadawodd Syr John Davy, perchennog yr eiddo, gyfran o’r degwm, £40 y flwyddyn, i godi pum elusendy ac ysgol rad. Mae rhai olion hen grugiau i’w gweld o hyd, a charneddau ar y bryniau cyfagos.",
    url=_IA + "topographicaldic11lewi")
CITES[_LDV] = src(
    "Lewis, 1834, ‘Devynock’", "Lewis, 1834, ‘Devynock’", _LEWIS1 + ", ‘Devynock (Devynog)’", *_LEWIS,
    "Devynock, a parish ‘comprising the hamlets of Cray, Glyn, Maescar, and Senni’. ‘The name of this extensive parish, which anciently formed part of the great forest of Devynock, is, according to the historian of Brecknockshire, derived from the same British root as that of the English county of Devon, both names being equally descriptive of the face of the country, which is every where varied by deep valleys and extensive hills. By other writers, and perhaps upon equally good authority, the name is derived from the dedication of its church to St. Dyfnog, an eminent British saint, who flourished towards the close of the sixth century.’ The tenants of the manor were bound to grind their corn at the lord’s mills, of which ‘four of them were in this parish, and situated respectively at Devynock, Cray, Glyn-Tawe, and Senni’. Of the forest country Lewis wrote of a ‘now desolate tract of country, where for miles not a single tree of any kind is to be seen, where even the fences are of stone, and where the only animals to be found are a few mountain sheep, ponies, and small hardy cattle.’",
    "Defynnog, plwyf yn cynnwys trefgorddau Crai, Glyn, Maes-car a Senni. Roedd y plwyf eang hwn gynt yn rhan o fforest fawr Defynnog, ac yn ôl hanesydd Sir Frycheiniog daw ei enw o’r un gwreiddyn Brythonig ag enw sir Dyfnaint yn Lloegr, y ddau enw yr un mor ddisgrifiadol o wyneb y wlad, sydd ym mhobman yn amrywio rhwng cymoedd dwfn a bryniau eang; yn ôl awduron eraill, ac efallai ar sail yr un mor dda, daw’r enw o gysegru’r eglwys i Sant Dyfnog, sant Brythonig amlwg a flodeuai tua diwedd y chweched ganrif. Roedd yn rhaid i denantiaid y faenor falu eu hŷd ym melinau’r arglwydd, a phedair ohonynt yn y plwyf hwn, yn Nefynnog, Crai, Glyn Tawe a Senni. Am wlad y fforest ysgrifennodd Lewis am dir diffaith bellach, lle nad oes un goeden o unrhyw fath i’w gweld am filltiroedd, lle mae hyd yn oed y cloddiau o gerrig, a lle nad oes dim anifeiliaid ond ychydig o ddefaid mynydd, merlod a gwartheg bach gwydn.",
    url=_IA + "topographicaldic11lewi")
CITES[_LCA] = src(
    "Lewis, 1834, ‘Capel-Callwen’", "Lewis, 1834, ‘Capel-Callwen’", _LEWIS1 + ", ‘Capel-Callwen, or Blaen-Glyntawe’", *_LEWIS,
    "‘CAPEL-CALLWEN, or BLAEN-GLYNTAWE, a chapelry attached to the parish of Devynock’, ‘situated at the south-western extremity of the extensive parish of Devynock, in a vale between elevated and dreary mountains, not far from the source of the river Tawe. The country about the head of this vale is strikingly romantic. Limestone rocks rise to a great height, and, being in some places totally destitute of vegetation, present the appearance of ruined castles and other picturesque combinations’. ‘Descending from the Great Forest of Devynock into the vale, a patch of thriving firs near the foot of a bold eminence, and the scattered cottages, all white-washed, have a most pleasing and lively effect in the midst of a scene remarkable for its wild and barren aspect.’",
    "‘CAPEL-CALLWEN, neu BLAEN-GLYNTAWE’, capeliaeth ynghlwm wrth blwyf Defynnog, ym mhen de-orllewinol plwyf eang Defynnog, mewn dyffryn rhwng mynyddoedd uchel a llwm, heb fod ymhell o darddiad afon Tawe. Mae’r wlad o gwmpas pen y dyffryn yn rhyfeddol o ramantus: mae creigiau calchfaen yn codi’n uchel iawn, ac, a hwythau mewn mannau heb ddim tyfiant o gwbl, yn edrych fel cestyll adfeiliedig a ffurfiau hardd eraill. Wrth ddisgyn o Fforest Fawr Defynnog i’r dyffryn, mae llecyn o goed ffynidwydd ffyniannus wrth droed bryncyn beiddgar, a’r bythynnod gwasgaredig, pob un wedi’i wyngalchu, yn creu effaith hyfryd a bywiog yng nghanol golygfa hynod am ei gwedd wyllt a diffaith.",
    url=_IA + "topographicaldic11lewi")
CITES[_EVR] = src(
    "Evans, Breconshire (1912), pp. 16–17", "Evans, Breconshire (1912), tt. 16–17", _EV + ", pp. 16–17", *_EVB,
    "P. 16: ‘The Tawe rises in Llyn y Fan Fawr on the eastern slopes of the Black Forest Mountains.’ P. 17: the Usk ‘rises on the northern slopes of the Carmarthen Van in the Black or Forest Fawr Mountains, five miles south-west of Trecastle. Its course at first is due north and here the river forms part of the county boundary on this side. Some two and a half miles from its source Mynydd Myddfai bars its way and forces it to turn to the east to flow at the foot of the southern slopes of Mynydd Trecastell.’ ‘Two miles beyond Trecastle it receives the Crai from the south. This stream rises in Y Gehirrach’.",
    "T. 16: mae afon Tawe yn tarddu yn Llyn y Fan Fawr ar lethrau dwyreiniol mynyddoedd y Fforest Ddu. T. 17: mae Wysg yn tarddu ar lethrau gogleddol Fan Sir Gâr ym mynyddoedd y Mynydd Du neu’r Fforest Fawr, bum milltir i’r de-orllewin o Drecastell; i’r gogledd yn union y mae ei chwrs ar y dechrau, ac yma mae’r afon yn rhan o ffin y sir ar yr ochr hon; tua dwy filltir a hanner o’i tharddiad mae Mynydd Myddfai yn ei rhwystro ac yn ei gorfodi i droi i’r dwyrain i lifo wrth droed llethrau deheuol Mynydd Trecastell; ddwy filltir y tu hwnt i Drecastell mae’n derbyn afon Crai o’r de, sy’n tarddu yn y Gihirych.",
    url=_IA + "breconshire00evanuoft")
CITES[_EVA] = src(
    "Evans, Breconshire (1912), pp. 92–93", "Evans, Breconshire (1912), tt. 92–93", _EV + ", pp. 92–93", *_EVB,
    "P. 92: ‘The most interesting “find” of this type is the highly polished stone axe-hammer which was discovered on the hillside near Devynock—one of the largest axe-hammers discovered in this country.’ ‘Mounds of artificial construction are also found near Dinas, Llanwrtyd Wells, Castell Madoc, Builth, at Ystradfellte, Vaynor, and Trecastle. Some of these have been opened, revealing cists or sepulchral stone chests.’ P. 93: ‘A third camp stands on Trecastle Mountain and it seems to have been a temporary station forming the base of operations for the conquest of Carmarthenshire.’",
    "T. 92: y darganfyddiad mwyaf diddorol o’r math hwn yw’r fwyell-forthwyl garreg loyw a gafwyd ar y llethr ger Defynnog, un o’r bwyeill-morthwyl mwyaf a gafwyd yn y wlad hon. Ceir twmpathau wedi’u codi gan ddyn hefyd ger Dinas, Llanwrtyd, Castell Madog, Llanfair-ym-Muallt, yn Ystradfellte, y Faenor a Threcastell; agorwyd rhai ohonynt, a chafwyd cistiau neu gistiau claddu o garreg ynddynt. T. 93: saif trydydd gwersyll ar Fynydd Trecastell, ac ymddengys mai gorsaf dros dro ydoedd, yn sylfaen i’r ymgyrch i oresgyn Sir Gaerfyrddin.",
    url=_IA + "breconshire00evanuoft")
CITES[_EVP] = src(
    "Evans, Breconshire (1912), pp. 155, 164, 167", "Evans, Breconshire (1912), tt. 155, 164, 167", _EV + ", pp. 155, 164, 167", *_EVB,
    "P. 155: ‘Cray, or Llanulid (709) is a large and scattered parish once part of the parish of Devynock. It is 12 miles from Brecon. In the Cray Valley is a large reservoir for the supply of water to the town of Swansea. It was constructed at a cost of £800,000, and comprises a concrete dam across the valley, and a tunnel three miles in length which runs underneath a mountain, terminating at Nantyrwydd, whence water is conveyed in pipes to Swansea. The dam is over a quarter of a mile long and keeps back over 1000 million gallons of water’. P. 164: ‘Llywell (654) is an ecclesiastical parish in an agricultural district on the road from Brecon to Llandovery. The church is an ancient building of red sandstone and is dedicated to St Padarn, St Teilo, and St David, hence the alternative name Llantrisant.’ P. 167: Traianglas ‘is a hamlet and ecclesiastical parish near the confluence of the Hydfer with the Usk. Both streams are favourite waters with anglers and contain trout and salmon. On Trecastle mountain in this parish is a Roman camp, and coins and other Roman remains have been found from time to time.’ Trecastle ‘is a hamlet in the ecclesiastical parish of Llywel some four or five miles from Devynock. At the New Factory some wool-dressing is carried on.’",
    "T. 155: mae Crai, neu Lanilid (709), yn blwyf mawr gwasgaredig a fu gynt yn rhan o blwyf Defynnog, 12 milltir o Aberhonddu; yng nghwm Crai mae cronfa fawr i gyflenwi dŵr i dref Abertawe, a godwyd am £800,000, ac sy’n cynnwys argae ar draws y cwm a thwnnel tair milltir o hyd o dan fynydd, yn gorffen yn Nant-yr-wydd, ac oddi yno caiff y dŵr ei gludo mewn pibellau i Abertawe; mae’r argae dros chwarter milltir o hyd ac yn dal yn ôl dros fil miliwn o alwyni o ddŵr. T. 164: mae Llywel (654) yn blwyf eglwysig mewn ardal amaethyddol ar y ffordd o Aberhonddu i Lanymddyfri; mae’r eglwys yn adeilad hynafol o dywodfaen coch, wedi’i chysegru i Badarn, Teilo a Dewi, ac felly’r enw arall arni, Llantrisant. T. 167: mae Traean-glas yn bentrefan ac yn blwyf eglwysig ger y man lle mae’r Hydfer yn cwrdd ag afon Wysg; mae’r ddwy afon yn hoff ddyfroedd y pysgotwyr, ac ynddynt mae brithyll ac eog; ar fynydd Trecastell yn y plwyf hwn mae gwersyll Rhufeinig, a chafwyd darnau arian a gweddillion Rhufeinig eraill o bryd i’w gilydd. Mae Trecastell yn bentrefan ym mhlwyf eglwysig Llywel, rhyw bedair neu bum milltir o Ddefynnog; yn y Ffatri Newydd mae peth trin gwlân yn digwydd.",
    url=_IA + "breconshire00evanuoft")
CITES[_LF] = src(
    "Lloyd, The Great Forest of Brecknock (1905), pp. 1–2", "Lloyd, Fforest Fawr Brycheiniog (1905), tt. 1–2",
    "John Lloyd, The Great Forest of Brecknock (London: Bedford Press, 1905), pp. 1–2", *_LOB,
    "The forest land ‘up to the passing of the Inclosure Act of 1815, contained about 40,000 acres, or an area of ten miles square. It lay mainly on the south side of the Usk Valley, between the Tarell and the source of the Usk river, but extended over Van gihirach and the Beacon range of mountains, and down the valley of the Tawe river nearly to Ystradgynlais’. ‘The soil was naturally strong, being mainly the Old Red Sandstone, and the pasturage abundant and sweet’. The boundary paper of 1815: the forest ‘begins at the Spring of the River Usk (Blanewysc), situate on the North side of the Long Vann (Vann hyr), and following the Course of the Usk is the Boundary between the Counties of Carmarthen and Brecknock until it enters the Parish of Llywell in the County of Brecknock, and thence to Abercray, where the River Cray falls into the Usk. Up the River Cray to Tygwynyn Cray’. ‘The Little Forest comprised the loop of land running up from the Usk between the Crai and Treweren brooks’.",
    "Hyd at Ddeddf Cau Tiroedd 1815, roedd tir y fforest yn tua 40,000 erw, neu ddeg milltir sgwâr; roedd yn bennaf ar ochr ddeheuol Dyffryn Wysg, rhwng y Tarell a tharddiad afon Wysg, ond yn ymestyn dros Fan Gihirych a chadwyn y Bannau, ac i lawr dyffryn afon Tawe bron hyd at Ystradgynlais. Roedd y pridd yn gryf o natur, o’r Hen Dywodfaen Coch yn bennaf, a’r borfa’n helaeth ac yn felys. Papur y ffin yn 1815: mae’r fforest yn dechrau wrth Darddiad Afon Wysg (Blaenwysg), ar ochr ogleddol y Fan Hir, ac yn dilyn cwrs Wysg, sef y ffin rhwng siroedd Caerfyrddin a Brycheiniog, nes iddi ddod i blwyf Llywel, ac oddi yno i Aber-crai, lle mae afon Crai yn llifo i Wysg; i fyny afon Crai i Dy-gwyn-yng-Nghrai. Roedd y Fforest Fach yn cynnwys y ddolen o dir sy’n codi o Wysg rhwng nentydd Crai a Thrywere.",
    url=_IA + "greatforestbrec00lloygoog")


# ---------- the page ----------
LONG["standing-stones-of-llywel-and-the-cray"] = _page([
    ("At the head of the Usk, where Brycheiniog meets Carmarthenshire below the Black Mountain, five standing stones of the Bronze Age are protected by law, and this page tells them together. Three stand in the parish of Llywel, on the slopes round the upper Usk: Cwm Henwen on the flanks of Mynydd Bach Trecastle, Gwern-Wyddog, the tallest of the five, and Troed Rhiw Wen further south. Two stand in the Cray: Waun Leuci on the slope of the Tawe valley, and Waunewydd above the Afon Crai.[[cite:" + _ALL + "]]",
     "Ym mlaenau Wysg, lle mae Brycheiniog yn cwrdd â Sir Gaerfyrddin islaw’r Mynydd Du, mae pum maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae tri ym mhlwyf Llywel, ar y llethrau o gwmpas Wysg uchaf: Cwm Henwen ar ystlys Mynydd Bach Trecastell, Gwern-wyddog, y talaf o’r pump, a Throed Rhiw Wen ymhellach i’r de. Mae dau yng Nghrai: Waun Leuci ar lethr dyffryn Tawe, a Waunewydd uwchlaw afon Crai.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them as the old writers described it: Samuel Lewis, whose Topographical Dictionary of Wales went through the parishes of Llywel and Devynock and the chapelry of Cray in 1834; Theophilus Jones, the historian of Brecknock; John Lloyd, who wrote the history of the Great Forest of Brecknock in 1905; and Christopher J. Evans, who wrote the Cambridge account of Breconshire in 1912.[[cite:" + _ALL + "," + _ML + "," + _LCR + "," + _JB + "," + _LF + "," + _EVP + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: Samuel Lewis, a aeth drwy blwyfi Llywel a Defynnog a chapeliaeth Crai yn ei Topographical Dictionary of Wales yn 1834; Theophilus Jones, hanesydd Brycheiniog; John Lloyd, a ysgrifennodd hanes Fforest Fawr Brycheiniog yn 1905; a Christopher J. Evans, a ysgrifennodd gyfrol Caergrawnt ar Sir Frycheiniog yn 1912.[[cite:" + _ALL + "," + _ML + "," + _LCR + "," + _JB + "," + _LF + "," + _EVP + "]]"),
    ("|| Kind | Five scheduled standing stones, two with a smaller stone beside them[[cite:" + _ALL + "]]",
     "|| Math | Pum maen hir cofrestredig, a maen llai wrth ymyl dau ohonynt[[cite:" + _ALL + "]]"),
    ("|| Monuments | Cwm Henwen standing stone (BR346); Gwern-Wyddog Standing Stone (BR144); Troed Rhiw Wen Prehistoric Standing Stone (BR269); Waun Leuci Standing Stone (BR255); Waunewydd standing stone (BR336)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen hir Cwm Henwen (BR346); Maen hir Gwern-wyddog (BR144); Maen hir cynhanesyddol Troed Rhiw Wen (BR269); Maen hir Waun Leuci (BR255); Maen hir Waunewydd (BR336)[[cite:" + _ALL + "]]"),
    ("|| Where | Llywel and Cray, at the head of the Usk, the Crai and the Tawe; 5.1 miles from Cwm Henwen to Waun Leuci[[cite:" + _ALL + "]]",
     "|| Ble | Llywel a Chrai, ym mlaenau Wysg, Crai a Thawe; 5.1 milltir o Gwm Henwen i Waun Leuci[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Heights | 2.3 m (Gwern-Wyddog); 2.2 m (Waun Leuci); 1.7 m (Waunewydd); 1.67 m (Troed Rhiw Wen); 0.85 m (Cwm Henwen)[[cite:" + _ALL + "]]",
     "|| Uchder | 2.3 m (Gwern-wyddog); 2.2 m (Waun Leuci); 1.7 m (Waunewydd); 1.67 m (Troed Rhiw Wen); 0.85 m (Cwm Henwen)[[cite:" + _ALL + "]]"),
    ("|| Rock | Old Red Sandstone, sandstone and conglomerate[[cite:" + _CH + "," + _GW + "," + _TR + "," + _WL + "]]",
     "|| Craig | Hen Dywodfaen Coch, tywodfaen a chyd-dyrfaen[[cite:" + _CH + "," + _GW + "," + _TR + "," + _WL + "]]"),

    ("## Where Are the Standing Stones of Llywel and the Cray?",
     "## Ble Mae Meini Hirion Llywel a Chrai?"),
    ("The five run from north to south over a little more than five miles. Gwern-Wyddog, the pin of this page, is 13.2 miles west of Brecon and 5.5 miles south-east of Llandovery. Cwm Henwen is 0.6 miles north-north-west of it, and Troed Rhiw Wen 1.7 miles to its south. From Troed Rhiw Wen, Waun Leuci is 2.8 miles south-south-east and Waunewydd 2.8 miles east-south-east, and those two stones of the Cray stand 1.7 miles apart.[[cite:" + _ALL + "]]",
     "Mae’r pump yn rhedeg o’r gogledd i’r de dros ychydig dros bum milltir. Mae Gwern-wyddog, pin y dudalen hon, 13.2 milltir i’r gorllewin o Aberhonddu a 5.5 milltir i’r de-ddwyrain o Lanymddyfri. Mae Cwm Henwen 0.6 milltir i’r gogledd-gogledd-orllewin ohono, a Throed Rhiw Wen 1.7 milltir i’r de. O Droed Rhiw Wen, mae Waun Leuci 2.8 milltir i’r de-dde-ddwyrain a Waunewydd 2.8 milltir i’r dwyrain-de-ddwyrain, ac mae’r ddau faen hynny yng Nghrai 1.7 milltir oddi wrth ei gilydd.[[cite:" + _ALL + "]]"),
    ("They stand in the country of three rivers. Evans wrote in 1912 that the Usk ‘rises on the northern slopes of the Carmarthen Van in the Black or Forest Fawr Mountains, five miles south-west of Trecastle. Its course at first is due north’, until ‘Mynydd Myddfai bars its way and forces it to turn to the east to flow at the foot of the southern slopes of Mynydd Trecastell.’ ‘Two miles beyond Trecastle it receives the Crai from the south.’ The Tawe, he wrote, ‘rises in Llyn y Fan Fawr on the eastern slopes of the Black Forest Mountains.’[[cite:" + _EVR + "]]",
     "Maent yng ngwlad tair afon. Ysgrifennodd Evans yn 1912 fod Wysg yn tarddu ar lethrau gogleddol Fan Sir Gâr ym mynyddoedd y Mynydd Du neu’r Fforest Fawr, bum milltir i’r de-orllewin o Drecastell, a’i bod yn llifo i’r gogledd yn union ar y dechrau, nes bod Mynydd Myddfai yn ei rhwystro ac yn ei gorfodi i droi i’r dwyrain i lifo wrth droed llethrau deheuol Mynydd Trecastell. Ddwy filltir y tu hwnt i Drecastell, meddai, mae’n derbyn afon Crai o’r de. Mae afon Tawe, yn ei eiriau ef, yn tarddu yn Llyn y Fan Fawr ar lethrau dwyreiniol mynyddoedd y Fforest Ddu.[[cite:" + _EVR + "]]"),
    ("The three stones of Llywel stand above the upper Usk, two of them near the Usk Reservoir: Gwern-Wyddog is 0.3 miles south of the reservoir’s pin and Cwm Henwen 0.3 miles north-west of it. Waun Leuci stands on the slope of the Tawe valley, and Waunewydd above the Crai.[[cite:" + _ALL + "]]",
     "Mae tri maen Llywel uwchlaw Wysg uchaf, dau ohonynt ger Cronfa Wysg: mae Gwern-wyddog 0.3 milltir i’r de o bin y gronfa a Chwm Henwen 0.3 milltir i’r gogledd-orllewin ohono. Saif Waun Leuci ar lethr dyffryn Tawe, a Waunewydd uwchlaw Crai.[[cite:" + _ALL + "]]"),

    ("## The Parish of Llywel",
     "## Plwyf Llywel"),
    ("Lewis set Llywel ‘in the western part of the county, on the confines of Carmarthenshire, and skirted by the river Usk.’ The parish held the hamlets of Traian-Glas, Traian-Mawr and Is-Clydach, with Trecastle among them, and 1,699 people in 1834. Its church, ‘anciently called Llantrisant, from its dedication to three saints, viz., St. David, St. Padarn, and St. Teilo’, stood, he wrote, ‘on ground of more lofty elevation than perhaps any other church in Brecknockshire, except that of Penderin’. Evans called it ‘an ancient building of red sandstone’.[[cite:" + _ML + "," + _LLY + "," + _EVP + "]]",
     "Gosododd Lewis Llywel yng ngorllewin y sir, ar ffiniau Sir Gaerfyrddin, ac afon Wysg ar ei ymyl. Roedd yn y plwyf drefgorddau Traean-glas, Traean-mawr ac Is-clydach, a Threcastell yn eu plith, ac 1,699 o bobl yn 1834. Roedd ei eglwys, a elwid gynt yn Llantrisant o’i chysegru i dri sant, Dewi, Padarn a Theilo, yn sefyll, meddai, ar dir uwch nag unrhyw eglwys arall yn Sir Frycheiniog, efallai, ac eithrio eglwys Penderyn. Galwodd Evans hi yn adeilad hynafol o dywodfaen coch.[[cite:" + _ML + "," + _LLY + "," + _EVP + "]]"),
    ("The high ground of the parish, Lewis wrote, is ‘Trecastle Mountain, and situated near its southern confines’, and from it ‘descend numerous rivulets, which have worn themselves deep furrows, through which they flow in almost every direction.’ Those on the north run down to the Gwydderig and so to the Tawe, and ‘The streams which descend on the south side of these heights are received by the river Usk’.[[cite:" + _LLY + "]]",
     "Yn ôl Lewis, Mynydd Trecastell, ger ffiniau deheuol y plwyf, yw ei dir uchaf, ac oddi arno mae llu o nentydd yn disgyn, ac maent wedi treulio rhigolau dwfn iddynt eu hunain, gan lifo i bron bob cyfeiriad. Mae’r rhai ar y gogledd yn rhedeg i lawr i’r Gwydderig ac felly i Dawe, a derbynnir y nentydd sy’n disgyn ar ochr ddeheuol yr ucheldir, meddai, gan afon Wysg.[[cite:" + _LLY + "]]"),
    ("Lewis gave the parish a story for its name. It was, he wrote, ‘originally “Lee Wylt,” or “the place of Wyllt,”’ from Idio Wyllt, to whom Rhys ap Tewdwr granted the lordship of Llywel, and who ‘married the daughter of Bleddyn ab Maenarch, Prince of Brycheiniog, and maintained a powerful force upon the heights of Llywel’. Jones read the name in his own way: Llywel, he wrote, ‘signifies the resort or resting place of the army’.[[cite:" + _ML + "," + _JL + "]]",
     "Rhoddodd Lewis stori i’r plwyf am ei enw. ‘Lee Wylt’, sef lle Wyllt, oedd yr enw yn wreiddiol, meddai, o Idio Wyllt, a gafodd arglwyddiaeth Llywel gan Rhys ap Tewdwr, ac a briododd ferch Bleddyn ap Maenarch, tywysog Brycheiniog, gan gadw llu cryf ar ucheldir Llywel. Darllenodd Jones yr enw yn ei ffordd ei hun: ystyr Llywel, meddai, yw cyrchfan neu orffwysfa’r fyddin.[[cite:" + _ML + "," + _JL + "]]"),

    ("## Cwm Henwen on Mynydd Bach Trecastle",
     "## Cwm Henwen ar Fynydd Bach Trecastell"),
    ("The most northerly of the five stands in enclosed rough pasture on the east-facing slopes above and to the west of Cwm Henwen, on the flanks of Mynydd Bach Trecastle. Cadw calls it ‘a fine standing stone’, probably of the Bronze Age, with fine views round the whole eastern arc, ‘but particularly down the valley containing the Afon Usk.’[[cite:" + _CH + "]]",
     "Saif y mwyaf gogleddol o’r pump mewn porfa arw gaeedig ar y llethrau sy’n wynebu’r dwyrain uwchlaw Cwm Henwen ac i’r gorllewin ohono, ar ystlys Mynydd Bach Trecastell. Mae Cadw yn ei alw’n faen hir braf, o’r Oes Efydd yn ôl pob tebyg, â golygfeydd braf dros yr holl orwel dwyreiniol, ond yn enwedig i lawr y dyffryn lle mae afon Wysg.[[cite:" + _CH + "]]"),
    ("It is low and broad: ‘an unusual old red sandstone’, 0.85 metres high, 1.2 metres thick from east to west and 0.4 metres wide. A smaller upright stone, which in Cadw’s words ‘may be associated’, stands about 0.8 metres to the east-north-east.[[cite:" + _CH + "]]",
     "Mae’n isel ac yn llydan: hen dywodfaen coch anarferol, 0.85 metr o uchder, 1.2 metr o drwch o’r dwyrain i’r gorllewin a 0.4 metr o led. Mae maen unionsyth llai, a all fod yn perthyn iddo yng ngeiriau Cadw, tua 0.8 metr i’r dwyrain-gogledd-ddwyrain.[[cite:" + _CH + "]]"),
    ("The name Henwen is on the old county boundary too. Theophilus Jones traced that boundary from Trecastle mountain ‘to a brook, called Henwen; down the same in a course nearly from West to East, ’till it falls into the Usk’, and then up the Usk to its source between the two Vans. Along that stretch, he wrote, lay ‘the parish of Llywel in the hundred of Devynnock, in Breconshire, on the left, and Myddfe and Llanddoisant parishes, in Caermarthenshire, on the right’.[[cite:" + _JB + "]]",
     "Mae’r enw Henwen ar hen ffin y sir hefyd. Olrheiniodd Theophilus Jones y ffin honno o fynydd Trecastell at nant a elwir Henwen, ac i lawr honno bron o’r gorllewin i’r dwyrain nes iddi syrthio i afon Wysg, ac yna i fyny Wysg at ei tharddiad rhwng y ddwy Fan. Ar hyd y darn hwnnw, meddai, roedd plwyf Llywel yng nghantref Defynnog, Sir Frycheiniog, ar y chwith, a phlwyfi Myddfai a Llanddeusant, Sir Gaerfyrddin, ar y dde.[[cite:" + _JB + "]]"),
    ("On the open moorland of Mynydd Bach Trecastle, 1.1 miles north of the stone, Cadw records two stone circles 45 metres apart, the larger with 25 stones round an area about 24 metres across, and a row of two stones and two sockets near the smaller. They are told on the page of the stone circles of the Usk headwaters.[[cite:" + _MB + "," + _CH + "]]",
     "Ar rostir agored Mynydd Bach Trecastell, 1.1 milltir i’r gogledd o’r maen, mae Cadw yn cofnodi dau gylch cerrig 45 metr ar wahân, y mwyaf â 25 maen o amgylch man tua 24 metr ar draws, a rhes o ddau faen a dau soced ger y lleiaf. Fe’u hadroddir ar dudalen cylchoedd cerrig blaenau Wysg.[[cite:" + _MB + "," + _CH + "]]"),

    ("## Gwern-Wyddog, the Tallest of the Five",
     "## Gwern-wyddog, y Talaf o’r Pump"),
    ("Gwern-Wyddog stands 0.6 miles south-south-east of Cwm Henwen, on a gentle south-east-facing slope. Cadw describes ‘the remains of a standing stone’, probably of the Bronze Age, ‘roughly lozenge shaped, formed of conglomerate’. It is 2.3 metres high, 1.2 metres wide and 1.4 metres thick, the greatest of the five in height and in bulk.[[cite:" + _GW + "," + _CH + "]]",
     "Saif Gwern-wyddog 0.6 milltir i’r de-dde-ddwyrain o Gwm Henwen, ar lethr esmwyth sy’n wynebu’r de-ddwyrain. Mae Cadw yn disgrifio gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, yn fras ar siâp losen, o gyd-dyrfaen. Mae’n 2.3 metr o uchder, 1.2 metr o led ac 1.4 metr o drwch, y mwyaf o’r pump o ran uchder a maint.[[cite:" + _GW + "," + _CH + "]]"),
    ("There are small stones round its base and a larger recumbent stone just to its north. Cadw judges that these ‘are likely to be the result of modern clearance’.[[cite:" + _GW + "]]",
     "Mae cerrig bach o gwmpas ei fôn a charreg fwy ar ei gorwedd ychydig i’r gogledd ohono. Barn Cadw yw mai clirio diweddar a’u gadawodd yno, yn ôl pob tebyg.[[cite:" + _GW + "]]"),
    ("From Gwern-Wyddog the stone circles by the Nant Tarw lie 1.8 miles to the south-south-west. Cadw records them on open moorland at about 400 metres above sea level near the headwaters of the Usk: two circles 110 metres apart, of 14 and 16 stones, with a round cairn about 100 metres east of the eastern circle.[[cite:" + _NT + "," + _GW + "]]",
     "O Wern-wyddog mae’r cylchoedd cerrig ger Nant Tarw 1.8 milltir i’r de-dde-orllewin. Mae Cadw yn eu cofnodi ar rostir agored tua 400 metr uwchben lefel y môr ger blaenau Wysg: dau gylch 110 metr ar wahân, o 14 ac 16 maen, a charnedd gron tua 100 metr i’r dwyrain o’r cylch dwyreiniol.[[cite:" + _NT + "," + _GW + "]]"),

    ("## Troed Rhiw Wen",
     "## Troed Rhiw Wen"),
    ("Troed Rhiw Wen stands 1.7 miles south of Gwern-Wyddog. Cadw records ‘a block of Old Red Sandstone’, probably of the Bronze Age, measuring 1.3 by 0.94 metres. It rises 1.67 metres ‘above a base of stones’.[[cite:" + _TR + "," + _GW + "]]",
     "Saif Troed Rhiw Wen 1.7 milltir i’r de o Wern-wyddog. Mae Cadw yn cofnodi bloc o Hen Dywodfaen Coch, o’r Oes Efydd yn ôl pob tebyg, 1.3 wrth 0.94 metr. Mae’n codi 1.67 metr uwchben sylfaen o gerrig.[[cite:" + _TR + "," + _GW + "]]"),
    ("A second stone, ‘now recumbent’, lies 1 metre to the west. It measures 0.81 by 0.4 by 1.7 metres.[[cite:" + _TR + "]]",
     "Mae ail faen, sydd bellach ar ei orwedd, 1 metr i’r gorllewin. Mae’n mesur 0.81 wrth 0.4 wrth 1.7 metr.[[cite:" + _TR + "]]"),
    ("The Nant Tarw circles are 1.1 miles west of Troed Rhiw Wen, and the stone setting on Waun Llwyd in Llanddeusant, which Cadw dates to the Late Neolithic or Early Bronze Age, 1.9 miles to its west-south-west, across the old county line in Carmarthenshire.[[cite:" + _NT + "," + _WLL + "," + _TR + "]]",
     "Mae cylchoedd Nant Tarw 1.1 milltir i’r gorllewin o Droed Rhiw Wen, a’r trefniant cerrig ar Waun Llwyd yn Llanddeusant, y mae Cadw yn ei ddyddio i’r Oes Neolithig Ddiweddar neu’r Oes Efydd Gynnar, 1.9 milltir i’r gorllewin-de-orllewin, dros yr hen ffin yn Sir Gaerfyrddin.[[cite:" + _NT + "," + _WLL + "," + _TR + "]]"),

    ("## The Red Rock of the Upper Usk",
     "## Craig Goch Wysg Uchaf"),
    ("Cadw names the rock of four of the stones. It gives Old Red Sandstone for Troed Rhiw Wen and ‘an unusual old red sandstone’ for Cwm Henwen, sandstone for the slab of Waun Leuci and conglomerate for Gwern-Wyddog. Of Waunewydd it says only that it is ‘a strikingly angular block of weathered stone’.[[cite:" + _ALL + "]]",
     "Mae Cadw yn enwi craig pedwar o’r meini. Mae’n rhoi Hen Dywodfaen Coch i Droed Rhiw Wen a hen dywodfaen coch anarferol i Gwm Henwen, tywodfaen i slab Waun Leuci a chyd-dyrfaen i Wern-wyddog. Am Waunewydd ni ddywed ond mai bloc onglog trawiadol o garreg hindreuliedig ydyw.[[cite:" + _ALL + "]]"),
    ("The same red rock lies under the fields. Lloyd wrote of the Great Forest south of the Usk that ‘The soil was naturally strong, being mainly the Old Red Sandstone, and the pasturage abundant and sweet’. The church of Llywel, as Evans described it, is built of red sandstone too.[[cite:" + _LF + "," + _EVP + "]]",
     "Mae’r un graig goch o dan y caeau. Ysgrifennodd Lloyd am y Fforest Fawr i’r de o Wysg fod y pridd yn gryf o natur, o’r Hen Dywodfaen Coch yn bennaf, a’r borfa’n helaeth ac yn felys. Mae eglwys Llywel, fel y disgrifiodd Evans hi, wedi’i chodi o dywodfaen coch hefyd.[[cite:" + _LF + "," + _EVP + "]]"),

    ("## Trecastle and the Old Road",
     "## Trecastell a’r Hen Ffordd"),
    ("In the parish of Llywel lies Trecastle. Lewis described it in 1834 as ‘A detached ward of the borough of Brecknock, locally in the parish of Llywel’, taking its name ‘from an ancient castle, which is said to have formerly existed here’, of which nothing remained ‘except an artificial mound or tumulus on the northern side of the turnpike road’. ‘The present small village of Trecastle seems to have formed the old town of Lluel or Llywel’, he wrote, ‘situated on the northern bank of the Usk, on the high road from Brecknock to Llandovery and Milford’.[[cite:" + _MT + "]]",
     "Ym mhlwyf Llywel mae Trecastell. Disgrifiodd Lewis hi yn 1834 fel ward ar wahân o fwrdeistref Aberhonddu, yn lleol ym mhlwyf Llywel, yn cael ei henw o hen gastell y dywedir iddo sefyll yno gynt, heb ddim ohono ar ôl heblaw twmpath neu domen artiffisial ar ochr ogleddol y ffordd dyrpeg. Ymddengys, meddai, mai pentref bach Trecastell oedd hen dref Lluel neu Llywel, ar lan ogleddol Wysg, ar y briffordd o Aberhonddu i Lanymddyfri ac Aberdaugleddau.[[cite:" + _MT + "]]"),
    ("Jones thought it ‘not improbable that the chief town or residence of the reguli of Brecknock, prior to Brychan, was at Trecastle and Llywel’. That was his reason, he wrote, for the two places being ‘ever since united and appurtenant to the town of Brecknock’.[[cite:" + _JL + "]]",
     "Barnai Jones nad oedd yn annhebygol mai yn Nhrecastell a Llywel yr oedd prif dref neu breswylfa brenhinoedd bach Brycheiniog cyn Brychan. Dyna’r rheswm, meddai, fod y ddau le wedi’u huno a’u cysylltu â thref Aberhonddu byth oddi ar hynny.[[cite:" + _JL + "]]"),
    ("The old road over these hills was Roman. The 1909 edition of Jones’s history traced a road ‘through the whole length of the Vale of Usk from its source past Brecon to Abergavenny. Passing a camp at a height of over 1,400 feet above the sea the road can be traced across the Trecastle mountain.’ Evans wrote that a camp on Trecastle Mountain ‘seems to have been a temporary station forming the base of operations for the conquest of Carmarthenshire’, and that in the hamlet of Traianglas ‘coins and other Roman remains have been found from time to time.’[[cite:" + _JR + "," + _EVA + "," + _EVP + "]]",
     "Rhufeinig oedd yr hen ffordd dros y bryniau hyn. Olrheiniodd argraffiad 1909 o hanes Jones ffordd ar hyd Dyffryn Wysg i gyd o’i tharddiad heibio i Aberhonddu i’r Fenni; wedi pasio gwersyll dros 1,400 troedfedd uwchben y môr, gellir dilyn y ffordd ar draws mynydd Trecastell. Ysgrifennodd Evans fod gwersyll ar Fynydd Trecastell, yn ôl pob golwg, yn orsaf dros dro ac yn sylfaen i’r ymgyrch i oresgyn Sir Gaerfyrddin, ac y cafwyd darnau arian a gweddillion Rhufeinig eraill o bryd i’w gilydd yn nhrefgordd Traean-glas.[[cite:" + _JR + "," + _EVA + "," + _EVP + "]]"),
    ("Jones himself told of coins found at Llys Brychan in Llanddeusant, ‘which were sold to a watchmaker in Llywel, who melted them down’.[[cite:" + _JR + "]]",
     "Adroddodd Jones ei hun am ddarnau arian a gafwyd yn Llys Brychan yn Llanddeusant ac a werthwyd, meddai, i oriadurwr yn Llywel, a’u toddodd.[[cite:" + _JR + "]]"),
    ("Evans also listed Trecastle among the places with ‘Mounds of artificial construction’, of which ‘Some of these have been opened, revealing cists or sepulchral stone chests.’ He did not say which of them had been opened.[[cite:" + _EVA + "]]",
     "Rhestrodd Evans Drecastell hefyd ymhlith y mannau lle ceir twmpathau wedi’u codi gan ddyn, ac agorwyd rhai ohonynt, meddai, a chafwyd cistiau neu gistiau claddu o garreg ynddynt. Ni ddywedodd pa rai a agorwyd.[[cite:" + _EVA + "]]"),

    ("## Waun Leuci Above the Tawe",
     "## Waun Leuci uwchlaw Tawe"),
    ("South of Llywel, the two stones of the Cray stand in the valleys of the Tawe and the Crai. Waun Leuci is 2.8 miles south-south-east of Troed Rhiw Wen. Cadw records it as ‘a large, flat slab of sandstone’, probably of the Bronze Age, 1.5 metres by 0.25 metres and 2.2 metres high. It stands ‘in a prominent position on a natural terrace half way up the west facing slope of the Tawe valley.’[[cite:" + _WL + "," + _TR + "]]",
     "I’r de o Lywel, mae dau faen Crai yn sefyll yn nyffrynnoedd Tawe a Chrai. Mae Waun Leuci 2.8 milltir i’r de-dde-ddwyrain o Droed Rhiw Wen. Mae Cadw yn ei gofnodi fel slab mawr gwastad o dywodfaen, o’r Oes Efydd yn ôl pob tebyg, 1.5 metr wrth 0.25 metr a 2.2 metr o uchder. Saif mewn lle amlwg ar deras naturiol hanner ffordd i fyny llethr dyffryn Tawe sy’n wynebu’r gorllewin.[[cite:" + _WL + "," + _TR + "]]"),
    ("Half a mile to its south-south-west is Cerrig Duon. Cadw records there a stone circle about 18 metres across, of 20 stones of pennant sandstone, on a plateau above a waterfall on the Tawe at 380 metres above sea level, with the standing stone Maen Mawr, 1.9 metres high, 10 metres to its north, and two small upright stones that mark the start of an avenue. The circle has its own page.[[cite:" + _CD + "," + _WL + "]]",
     "Hanner milltir i’r de-dde-orllewin ohono mae Cerrig Duon. Mae Cadw yn cofnodi yno gylch cerrig tua 18 metr ar draws, o 20 maen o dywodfaen pennant, ar lwyfandir uwchben rhaeadr ar afon Tawe 380 metr uwchben lefel y môr, a’r maen hir Maen Mawr, 1.9 metr o uchder, 10 metr i’r gogledd ohono, a dau faen bach unionsyth sy’n nodi dechrau rhodfa. Mae gan y cylch ei dudalen ei hun.[[cite:" + _CD + "," + _WL + "]]"),
    ("Lewis described the head of this valley in 1834, under the chapelry of Capel-Callwen, ‘in a vale between elevated and dreary mountains, not far from the source of the river Tawe.’ ‘Limestone rocks rise to a great height’, he wrote, ‘and, being in some places totally destitute of vegetation, present the appearance of ruined castles’. Coming down ‘from the Great Forest of Devynock into the vale’, the white-washed cottages stood out ‘in the midst of a scene remarkable for its wild and barren aspect.’[[cite:" + _LCA + "]]",
     "Disgrifiodd Lewis ben y dyffryn hwn yn 1834, dan gapeliaeth Capel Callwen, mewn dyffryn rhwng mynyddoedd uchel a llwm, heb fod ymhell o darddiad afon Tawe. Mae creigiau calchfaen yn codi’n uchel iawn, meddai, ac, a hwythau mewn mannau heb ddim tyfiant o gwbl, yn edrych fel cestyll adfeiliedig. Wrth ddod i lawr o Fforest Fawr Defynnog i’r dyffryn, roedd y bythynnod gwyngalchog yn sefyll allan yng nghanol golygfa hynod am ei gwedd wyllt a diffaith.[[cite:" + _LCA + "]]"),

    ("## Waunewydd Above the Afon Crai",
     "## Waunewydd uwchlaw Afon Crai"),
    ("Waunewydd stands 1.7 miles north-east of Waun Leuci, in enclosed pasture on the east-facing slopes above and to the west of the Afon Crai, ‘in the foothills of the Black Mountain.’ Cadw calls it ‘a fine standing stone’, probably of the Bronze Age, 1.7 metres high, 1.2 metres thick from north-north-west to south-south-east and 0.8 metres wide.[[cite:" + _WN + "," + _WL + "]]",
     "Saif Waunewydd 1.7 milltir i’r gogledd-ddwyrain o Waun Leuci, mewn porfa gaeedig ar y llethrau sy’n wynebu’r dwyrain uwchlaw afon Crai ac i’r gorllewin ohoni, ym mryniau isaf y Mynydd Du. Mae Cadw yn ei alw’n faen hir braf, o’r Oes Efydd yn ôl pob tebyg, 1.7 metr o uchder, 1.2 metr o drwch o’r gogledd-gogledd-orllewin i’r de-dde-ddwyrain a 0.8 metr o led.[[cite:" + _WN + "," + _WL + "]]"),
    ("It stands within an old field boundary, ‘a strikingly angular block of weathered stone’ with ‘fine views up the valley towards the SSE’. ‘Much field clearance surrounds its base.’[[cite:" + _WN + "]]",
     "Saif mewn hen ffin cae, bloc onglog trawiadol o garreg hindreuliedig, â golygfeydd braf i fyny’r dyffryn tua’r de-dde-ddwyrain. Mae llawer o gerrig a gliriwyd o’r caeau o gwmpas ei fôn.[[cite:" + _WN + "]]"),
    ("The Crai, Evans wrote, ‘rises in Y Gehirrach’ and joins the Usk two miles beyond Trecastle. Up the valley from the stone, 1.2 miles to its south-south-east, is the Crai Reservoir. Evans recorded it in 1912 as ‘a large reservoir for the supply of water to the town of Swansea’, built at a cost of £800,000, with a dam across the valley ‘over a quarter of a mile long’ and a tunnel ‘three miles in length which runs underneath a mountain’.[[cite:" + _EVR + "," + _EVP + "," + _WN + "]]",
     "Mae afon Crai, ysgrifennodd Evans, yn tarddu yn y Gihirych ac yn ymuno ag afon Wysg ddwy filltir y tu hwnt i Drecastell. I fyny’r cwm o’r maen, 1.2 milltir i’r de-dde-ddwyrain ohono, mae Cronfa Crai. Cofnododd Evans hi yn 1912 fel cronfa fawr i gyflenwi dŵr i dref Abertawe, a godwyd am £800,000, ag argae ar draws y cwm dros chwarter milltir o hyd a thwnnel tair milltir o hyd o dan fynydd.[[cite:" + _EVR + "," + _EVP + "," + _WN + "]]"),

    ("## The Chapelry of Cray",
     "## Capeliaeth Crai"),
    ("In 1834 Cray was a chapelry of the parish of Devynock. Lewis gave it its Cymraeg (Welsh) form, Crai, and set it ‘at the junction of the small river Crai with the Usk, which latter is here crossed by a bridge’, with 576 people. Its chapel, ‘dedicated to St. Hid, and sometimes called the chapel of Llan Hid, stands higher up the vale, on the eastern declivity of an eminence, and close to the left bank of the Crai rivulet.’ Evans named the parish ‘Cray, or Llanulid’, ‘a large and scattered parish once part of the parish of Devynock’.[[cite:" + _LCR + "," + _EVP + "]]",
     "Yn 1834 roedd Crai yn gapeliaeth ym mhlwyf Defynnog. Rhoddodd Lewis ei ffurf Gymraeg, Crai, a’i gosod lle mae afon fach Crai yn ymuno ag afon Wysg, a phont yn croesi Wysg yno, â 576 o bobl. Mae ei chapel, a gysegrwyd i Sant Ilid ac a elwir weithiau yn gapel Llanilid, meddai, yn uwch i fyny’r dyffryn, ar lethr dwyreiniol bryncyn, yn agos at lan chwith nant Crai. Galwodd Evans y plwyf yn Crai, neu Lanilid, plwyf mawr gwasgaredig a fu gynt yn rhan o blwyf Defynnog.[[cite:" + _LCR + "," + _EVP + "]]"),
    ("Lewis noticed the old works on the hills of the chapelry: ‘Some vestiges of ancient barrows are still discernible, and of carneddau on the adjacent hills.’ He recorded too that in 1626 Sir John Davy left a share of the tithes, £40 a year, ‘for erecting five almshouses and a free school’.[[cite:" + _LCR + "]]",
     "Sylwodd Lewis ar yr hen weithiau ar fryniau’r gapeliaeth: mae rhai olion hen grugiau i’w gweld o hyd, meddai, a charneddau ar y bryniau cyfagos. Cofnododd hefyd i Syr John Davy, yn 1626, adael cyfran o’r degwm, £40 y flwyddyn, i godi pum elusendy ac ysgol rad.[[cite:" + _LCR + "]]"),
    ("The parish of Devynock, of which Cray was a hamlet, took its name, Lewis wrote, either from ‘the same British root as that of the English county of Devon’, as the historian of Brecknockshire held, ‘both names being equally descriptive of the face of the country, which is every where varied by deep valleys and extensive hills’, or from its church’s dedication ‘to St. Dyfnog, an eminent British saint, who flourished towards the close of the sixth century.’[[cite:" + _LDV + "]]",
     "Cafodd plwyf Defynnog, yr oedd Crai yn drefgordd ynddo, ei enw, yn ôl Lewis, naill ai o’r un gwreiddyn Brythonig ag enw sir Dyfnaint yn Lloegr, fel y daliai hanesydd Sir Frycheiniog, y ddau enw yr un mor ddisgrifiadol o wyneb y wlad, sydd ym mhobman yn amrywio rhwng cymoedd dwfn a bryniau eang, neu o gysegru’r eglwys i Sant Dyfnog, sant Brythonig amlwg a flodeuai tua diwedd y chweched ganrif.[[cite:" + _LDV + "]]"),
    ("Evans counted among the prehistoric finds of Breconshire ‘the highly polished stone axe-hammer which was discovered on the hillside near Devynock—one of the largest axe-hammers discovered in this country.’[[cite:" + _EVA + "]]",
     "Cyfrifodd Evans ymhlith darganfyddiadau cynhanesyddol Sir Frycheiniog y fwyell-forthwyl garreg loyw a gafwyd ar y llethr ger Defynnog, un o’r bwyeill-morthwyl mwyaf a gafwyd yn y wlad hon, meddai.[[cite:" + _EVA + "]]"),

    ("## The Great Forest of Brecknock",
     "## Fforest Fawr Brycheiniog"),
    ("Until 1815 much of the high ground south of the Usk was the Great Forest of Brecknock. Lloyd wrote that it held, until the Inclosure Act of 1815, ‘about 40,000 acres, or an area of ten miles square. It lay mainly on the south side of the Usk Valley, between the Tarell and the source of the Usk river, but extended over Van gihirach and the Beacon range of mountains, and down the valley of the Tawe river nearly to Ystradgynlais’.[[cite:" + _LF + "]]",
     "Hyd at 1815 roedd llawer o’r tir uchel i’r de o Wysg yn Fforest Fawr Brycheiniog. Ysgrifennodd Lloyd ei bod, hyd at Ddeddf Cau Tiroedd 1815, yn tua 40,000 erw, neu ddeg milltir sgwâr, yn bennaf ar ochr ddeheuol Dyffryn Wysg, rhwng y Tarell a tharddiad afon Wysg, ond yn ymestyn dros Fan Gihirych a chadwyn y Bannau, ac i lawr dyffryn afon Tawe bron hyd at Ystradgynlais.[[cite:" + _LF + "]]"),
    ("The boundary paper he printed, dated 1815, follows the rivers of this page. The forest ‘begins at the Spring of the River Usk (Blanewysc), situate on the North side of the Long Vann (Vann hyr)’, follows the Usk as the line between Carmarthenshire and Brecknock ‘until it enters the Parish of Llywell’, ‘and thence to Abercray, where the River Cray falls into the Usk. Up the River Cray to Tygwynyn Cray’. The Little Forest, Lloyd added, ‘comprised the loop of land running up from the Usk between the Crai and Treweren brooks’.[[cite:" + _LF + "]]",
     "Mae papur y ffin a argraffodd, dyddiedig 1815, yn dilyn afonydd y dudalen hon. Mae’r fforest yn dechrau, meddai, wrth Darddiad Afon Wysg (Blaenwysg), ar ochr ogleddol y Fan Hir, yn dilyn Wysg fel y ffin rhwng Sir Gaerfyrddin a Brycheiniog nes iddi ddod i blwyf Llywel, ac oddi yno i Aber-crai, lle mae afon Crai yn llifo i Wysg, ac i fyny afon Crai i Dy-gwyn-yng-Nghrai. Roedd y Fforest Fach, ychwanegodd Lloyd, yn cynnwys y ddolen o dir sy’n codi o Wysg rhwng nentydd Crai a Thrywere.[[cite:" + _LF + "]]"),
    ("Lewis knew the forest country in its bare state. He wrote of a ‘now desolate tract of country, where for miles not a single tree of any kind is to be seen, where even the fences are of stone, and where the only animals to be found are a few mountain sheep, ponies, and small hardy cattle.’ The tenants of the manor had to grind their corn at the lord’s mills, four of them in the parish of Devynock, ‘at Devynock, Cray, Glyn-Tawe, and Senni’.[[cite:" + _LDV + "]]",
     "Adwaenai Lewis wlad y fforest yn ei chyflwr moel. Ysgrifennodd am dir diffaith bellach, lle nad oes un goeden o unrhyw fath i’w gweld am filltiroedd, lle mae hyd yn oed y cloddiau o gerrig, a lle nad oes dim anifeiliaid ond ychydig o ddefaid mynydd, merlod a gwartheg bach gwydn. Roedd yn rhaid i denantiaid y faenor falu eu hŷd ym melinau’r arglwydd, pedair ohonynt ym mhlwyf Defynnog, yn Nefynnog, Crai, Glyn Tawe a Senni.[[cite:" + _LDV + "]]"),

    ("## Among the Monuments of the Upper Usk",
     "## Ymysg Henebion Wysg Uchaf"),
    ("The five stones are part of a wider gathering of the Bronze Age at the head of the Usk, the Crai and the Tawe. Besides the circles of Mynydd Bach Trecastle and the Nant Tarw, and Cerrig Duon with Maen Mawr, the great stone of Maen Llia stands 4.6 miles east-south-east of Waun Leuci and 4.0 miles south-east of Waunewydd. Cadw records it as 3.7 metres high, roughly hexagonal, and dates it, like the five, probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _MLL + "," + _MB + "," + _NT + "," + _CD + "," + _CRAY + "]]",
     "Mae’r pum maen yn rhan o gasgliad ehangach o’r Oes Efydd ym mlaenau Wysg, Crai a Thawe. Heblaw cylchoedd Mynydd Bach Trecastell a Nant Tarw, a Cherrig Duon gyda’r Maen Mawr, saif maen mawr Maen Llia 4.6 milltir i’r dwyrain-de-ddwyrain o Waun Leuci a 4.0 milltir i’r de-ddwyrain o Waunewydd. Mae Cadw yn ei gofnodi’n 3.7 metr o uchder, yn fras yn chweochrog, ac yn ei ddyddio, fel y pump, i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _MLL + "," + _MB + "," + _NT + "," + _CD + "," + _CRAY + "]]"),
    ("The parish of Llywel holds a later stone as well: the Llywel Stone, carved with Latin and ogham, whose full story is told in its own long read. The stones of this page belong to the age long before it, when the people of the Bronze Age raised them on the slopes over the three rivers.[[cite:" + _ALL + "]]",
     "Mae gan blwyf Llywel faen diweddarach hefyd: Carreg Llywel, wedi’i naddu â Lladin ac ogam, y mae ei hanes llawn yn cael ei adrodd yn ei herthygl hir ei hun. Mae meini’r dudalen hon yn perthyn i’r oes ymhell cyn hynny, pan gododd pobl yr Oes Efydd hwy ar y llethrau uwchlaw’r tair afon.[[cite:" + _ALL + "]]"),

    ("## The Stones That Remain",
     "## Y Meini Sy’n Aros"),
    ("Five stones make up this page: the low, broad stone of red sandstone above Cwm Henwen with its small companion; the great lozenge of conglomerate at Gwern-Wyddog, 2.3 metres high; the block of Troed Rhiw Wen with its fallen partner beside it; the tall flat slab of Waun Leuci on its terrace over the Tawe; and the angular stone of Waunewydd in its old field bank above the Crai. Cadw dates them all probably to the Bronze Age.[[cite:" + _ALL + "]]",
     "Pum maen sydd ar y dudalen hon: y maen isel, llydan o dywodfaen coch uwchlaw Cwm Henwen a’i gydymaith bach; losen fawr o gyd-dyrfaen yng Ngwern-wyddog, 2.3 metr o uchder; bloc Troed Rhiw Wen a’i gymar ar ei orwedd wrth ei ymyl; slab tal gwastad Waun Leuci ar ei deras uwchlaw Tawe; a maen onglog Waunewydd yn ei hen glawdd cae uwchlaw Crai. Mae Cadw yn eu dyddio i gyd i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _ALL + "]]"),
    ("Round them the later ages left their own marks: the Roman road over Trecastle mountain, the old seat that Jones placed at Trecastle and Llywel, the church of the three saints Dewi, Padarn and Teilo, the chapel of Ilid by the Crai, the bounds of the Great Forest and the reservoir that sends the water of the Crai valley to Swansea. The stones were raised long before any of these, and they still stand among the fields and moors of the Cymry at the head of the Usk.[[cite:" + _JR + "," + _JL + "," + _LLY + "," + _LCR + "," + _LF + "," + _EVP + "," + _ALL + "]]",
     "O’u cwmpas gadawodd yr oesoedd diweddarach eu holion eu hunain: y ffordd Rufeinig dros fynydd Trecastell, yr hen breswylfa a osododd Jones yn Nhrecastell a Llywel, eglwys y tri sant Dewi, Padarn a Theilo, capel Ilid wrth afon Crai, ffiniau’r Fforest Fawr a’r gronfa sy’n anfon dŵr cwm Crai i Abertawe. Codwyd y meini ymhell cyn yr un o’r rhain, ac maent yn sefyll o hyd ymysg caeau a rhosydd y Cymry ym mlaenau Wysg.[[cite:" + _JR + "," + _JL + "," + _LLY + "," + _LCR + "," + _LF + "," + _EVP + "," + _ALL + "]]"),

    ("-> place-stone-circles-of-the-usk-headwaters.html | The Stone Circles of the Usk Headwaters",
     "-> place-stone-circles-of-the-usk-headwaters.html | Cylchoedd Cerrig Blaenau Wysg a’r Mynydd Du"),
    ("-> place-fish-stone-and-the-standing-stones-of-crickhowell.html | The Fish Stone and the Standing Stones of Crickhowell",
     "-> place-fish-stone-and-the-standing-stones-of-crickhowell.html | Y Fish Stone a Meini Hirion Crucywel"),
    ("-> place-standing-stones-of-llangynidr-talybont-and-llanhamlach.html | The Standing Stones of Llangynidr, Talybont and Llanhamlach",
     "-> place-standing-stones-of-llangynidr-talybont-and-llanhamlach.html | Meini Hirion Llangynidr, Tal-y-bont a Llanhamlach"),
    ("-> place-cerrig-duon-stone-circle.html | Cerrig Duon Stone Circle",
     "-> place-cerrig-duon-stone-circle.html | Cylch Cerrig Duon"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia",
     "-> place-maen-llia-standing-stone.html | Maen Llia"),
    ("-> story-llywel-stone.html | The Llywel Stone",
     "-> story-llywel-stone.html | Carreg Llywel"),
    ("-> place-usk-reservoir.html | Usk Reservoir",
     "-> place-usk-reservoir.html | Cronfa Wysg"),
    ("-> place-crai-reservoir.html | Crai Reservoir",
     "-> place-crai-reservoir.html | Cronfa Crai"),
    ("-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Ty Illtyd and the Stone Circles of Brycheiniog",
     "-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Tŷ Illtud a Chylchoedd Cerrig Brycheiniog"),
    ("-> town-brecon.html | Brecon",
     "-> town-brecon.html | Aberhonddu"),
    ("-> town-llandovery.html | Llandovery",
     "-> town-llandovery.html | Llanymddyfri"),
    ("-> town-myddfai.html | Myddfai",
     "-> town-myddfai.html | Myddfai"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-llywel-and-the-cray", "The Standing Stones of Llywel and the Cray", "Meini Hirion Llywel a Chrai", "ancient", 51.94137, -3.69873,
     "Bronze Age", "stone", "",
     "Five scheduled standing stones at the head of the Usk, the Crai and the Tawe: Cwm Henwen, Gwern-Wyddog and Troed Rhiw Wen in Llywel, and Waun Leuci and Waunewydd in the Cray.",
     "Pum maen hir cofrestredig ym mlaenau Wysg, Crai a Thawe: Cwm Henwen, Gwern-wyddog a Throed Rhiw Wen yn Llywel, a Waun Leuci a Waunewydd yng Nghrai."),
]

PHOTOS = {
 'standing-stones-of-llywel-and-the-cray': ('Standing stone on Waun Leuci - geograph.org.uk - 3399422.jpg', 'The Waun Leuci standing stone above the Tawe valley, in snow', 'Maen hir Waun Leuci uwchben cwm Tawe, yn yr eira', 'Alan Bowring, CC BY-SA 2.0'),
}
