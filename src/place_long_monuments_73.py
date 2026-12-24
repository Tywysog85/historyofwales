"""The fuller place pages, monuments of Wales, batch 33, part 73 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for six scheduled standing-stone monuments of mid Wales: the three
Broomy Hill standing stones at Llandrindod Wells (RD232, RD233) and in Disserth and Trecoed (RD231), the Bryn y Maen
Alignment (Four Stones) by New Radnor (RD069), the Bryntwppa Stone Row at Glascwm (RD236) and the Begwns Standing Stone
by Painscastle (RD244). Page id "standing-stones-of-llandrindod-glascwm-and-radnor-forest", pinned at Broomy Hill
(RD232). The page name drops the opening "The" ("Standing Stones of Llandrindod, Glascwm and Radnor Forest") to keep
the search title within 60 characters.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night33.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Llandrindod', 'Radnor
(New)' and 'Llanbedr-Painscastle'; Jonathan Williams, The History of Radnorshire (Tenby, 1859), p. 33 (the barrows of
Llandrindod common), pp. 107-108 (the forest of Radnor), pp. 119-121 (New Radnor), p. 220 (the Beacons) and
pp. 272-273 (Llandrindod); Lewis Davies, Radnorshire (Cambridge County Geographies, 1912), p. 8, pp. 13-14, pp. 96-98,
p. 100 and pp. 118-119. The Royal Commission's Inventory of Radnorshire (1913) was not found on the Internet Archive, so
nothing is taken from it.
Reused keys: m55-lewis-disserth, m55-williams-disserth, m55-davies-1912, m55-cadw-gellihill, m55-cadw-cefnwylfre (the
Radnorshire and Builth circles page); m61-lewis-glascwm, m61-williams-glascwm, m61-williams-maesyfed, m61-cadw-fedw,
m61-cadw-sixstones, m61-moggridge1860 (the Six Stones and Fedw page); sb-gerald-itin (the saints' bells page);
rbt-cadw-four (the Radnorshire bronzes page); m18-gpc-bryn, m16-gpc-maen (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date, and Cadw's "very likely" stays for the two slabs at Broomy Hill; no
alignment on anything, no purpose and no dig or find is claimed at any of the six. The Bryn y Maen record carries the
name "Four Stones" in its title and describes five stones; the better-known Four Stones by Old Radnor is a different
monument and is said to be so. Williams's barrows on Llandrindod common and Lewis's seven barrows are told as theirs,
not tied to Broomy Hill; Williams's word for the spear-heads is left out. Davies's menhirs at Glascwm and Llandrindod
are told as his list, not matched to Cadw's stones. Williams's dates for the wars at Radnor differ from the site's own
(1196), so only the year 1188 is used. Lewis's word for the Welsh lords of 1188 is not used. Bryntwppa is not glossed.
Glascwm's bell Bangu is told on the Six Stones and Fedw page: linked, not retold.
Distances from lat/lon (Cadw: Broomy Hill 52.22616, -3.36063; Broomy Hill N 52.22933, -3.35966; Broomy Hill S
52.22247, -3.36424; Bryn y Maen 52.20311, -3.23596; Bryntwppa 52.17814, -3.33227; Begwns 52.09664, -3.23891; site
places: Cefnllys Castle 52.2429, -3.3379; Gelli Hill circle 52.21632, -3.32524; Castell Collen 52.256, -3.384; the
Fedw circle 52.21321, -3.25538; Six Stones 52.15707, -3.22506; Painscastle 52.10738, -3.21859; Cefn Wylfre 52.15111,
-3.25829; Colwyn Castle 52.17675, -3.30743; Builth Castle 52.1492, -3.39855): Broomy Hill to Broomy Hill N 0.2 miles N;
to Broomy Hill S 0.3 SSW; Broomy Hill N to Broomy Hill S 0.5 SSW; Broomy Hill to Cefnllys Castle 1.5 NE; to Gelli Hill
1.6 ESE; to Castell Collen 2.3 NNW; to Bryntwppa 3.5 SSE; to Bryn y Maen 5.5 ESE; to Begwns 10.3 SSE; Broomy Hill S to
Builth Castle 5.3 SSW; Bryn y Maen to the Fedw 1.1 NW; to Six Stones 3.2 S; to Bryntwppa 4.4 WSW; Bryntwppa to Colwyn
Castle 1.1 E; to Gelli Hill 2.7 N; to Cefn Wylfre 3.6 ESE; to the Fedw 4.1 NE; to Six Stones 4.8 ESE; to Begwns 6.9 SE;
Begwns to Painscastle 1.1 NE; to Cefn Wylfre 3.9 NNW; to Six Stones 4.2 N; to Bryn y Maen 7.4 N; to Builth Castle
7.7 WNW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m73-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LWT = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_LWU = _IA + "topographicaldic12lewi"
_WIBY = ("Jonathan Williams (scan on the Internet Archive)", "Jonathan Williams (sgan ar yr Internet Archive)")
_WIT = "Jonathan Williams, The History of Radnorshire (Tenby: R. Mason, 1859)"
_WIU = _IA + "historyradnorsh00willgoog"
_DVBY = ("Lewis Davies (scan on the Internet Archive)", "Lewis Davies (sgan ar yr Internet Archive)")
_DVT = "Lewis Davies, Radnorshire, Cambridge County Geographies (Cambridge University Press, 1912)"
_DVU = _IA + "radnorshire00daviuoft"

_B1 = "m73-cadw-broomyhill"
_B2 = "m73-cadw-broomyhilln"
_B3 = "m73-cadw-broomyhills"
_BY = "m73-cadw-brynymaen"
_BT = "m73-cadw-bryntwppa"
_BG = "m73-cadw-begwns"
_LLD = "m73-lewis-llandrindod"
_LNR = "m73-lewis-newradnor"
_LPC = "m73-lewis-painscastle"
_WLB = "m73-williams-barrows"
_WFR = "m73-williams-forest"
_WNR = "m73-williams-newradnor"
_WBG = "m73-williams-beacons"
_WLD = "m73-williams-llandrindod"
_DV8 = "m73-davies-welsh"
_DVS = "m73-davies-surface"
_DVA = "m73-davies-antiquities"
_DVC = "m73-davies-cefnllys"
_LD = "m55-lewis-disserth"
_WD = "m55-williams-disserth"
_DV = "m55-davies-1912"
_GH = "m55-cadw-gellihill"
_CW = "m55-cadw-cefnwylfre"
_LG = "m61-lewis-glascwm"
_WG = "m61-williams-glascwm"
_WN = "m61-williams-maesyfed"
_FD = "m61-cadw-fedw"
_SS = "m61-cadw-sixstones"
_MG = "m61-moggridge1860"
_GE = "sb-gerald-itin"
_FS = "rbt-cadw-four"
_GBR = "m18-gpc-bryn"
_MAEN = "m16-gpc-maen"
_BH = _B1 + "," + _B2 + "," + _B3
_ALL = _BH + "," + _BY + "," + _BT + "," + _BG


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_B1] = src(
    "Cadw: RD232", "Cadw: RD232", "Broomy Hill Standing Stone, Llandrindod Wells, scheduled monument RD232", *_CADW,
    "Cadw’s description: an impressive standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing 1.1 m in height and measuring 1.1 m in thickness from north-east to south-west and 0.55 m in width. It is situated on a slight knoll, overlooking a boggy pond to the north.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o faen ydyw, 1.1 m o uchder, 1.1 m o drwch o’r gogledd-ddwyrain i’r de-orllewin a 0.55 m o led. Saif ar fryncyn bychan, yn edrych dros bwll corsiog i’r gogledd.",
    url=_AM + "128240-broomy-hill-standing-stone-llandrindod-wells")
CITES[_B2] = src(
    "Cadw: RD233", "Cadw: RD233", "Broomy Hill, Standing Stone on N, Llandrindod Wells, scheduled monument RD233", *_CADW,
    "Cadw’s description: an impressive standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing 1.3 m in height and measuring 1 m in thickness from north-east to south-west and 0.7 m in width. A quartz strip runs upwards through the centre of the stone and is particularly visible on the south-east face. It is situated to the north of a boggy pond. At least two further large long slabs of stone are lying in the field bank immediately to the south of the standing stone; it is very likely that these originally stood upright and were associated.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o faen ydyw, 1.3 m o uchder, 1 m o drwch o’r gogledd-ddwyrain i’r de-orllewin a 0.7 m o led. Mae stribed o gwarts yn rhedeg i fyny drwy ganol y maen, ac mae i’w weld yn arbennig ar yr wyneb de-ddwyreiniol. Saif i’r gogledd o bwll corsiog. Mae o leiaf ddau slab hir mawr arall yn gorwedd yng nghlawdd y cae yn union i’r de o’r maen hir; mae’n debygol iawn eu bod yn sefyll yn wreiddiol ac yn perthyn iddo.",
    url=_AM + "128241-broomy-hill-standing-stone-on-n-llandrindod-wells")
CITES[_B3] = src(
    "Cadw: RD231", "Cadw: RD231", "Broomy Hill, Standing Stone on S, Disserth and Trecoed, scheduled monument RD231", *_CADW,
    "Cadw’s description: a standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing 1.1 m in height and measuring 1.3 m in thickness from east-south-east to west-north-west and 0.6 m in width.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o faen ydyw, 1.1 m o uchder, 1.3 m o drwch o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin a 0.6 m o led.",
    url=_AM + "128242-broomy-hill-standing-stone-on-s-disserth-and-trecoed")
CITES[_BY] = src(
    "Cadw: RD069", "Cadw: RD069", "Bryn y Maen Alignment (Four Stones), New Radnor, scheduled monument RD069", *_CADW,
    "Cadw’s description: the remains of a stone alignment of five stones situated to the south-west of Bryn-y-maen round barrow and probably dating to the Bronze Age (c. 2300–800 BC). The most southerly stone (A) is recumbent and c. 0.6 m high; the second (B) is c. 0.75 m high, recumbent and c. 7 m north-east of (A); (C) is c. 0.8 m high and c. 4.8 m north-east of (B); (D) is c. 0.5 m high and c. 2 m north-east of (C); (E) is c. 0.4 m high and c. 2.97 m north-east of (D).",
    "Disgrifiad Cadw: gweddillion rhes o bum maen i’r de-orllewin o grug crwn Bryn-y-maen, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen mwyaf deheuol (A) yn gorwedd ac oddeutu 0.6 m o uchder; mae’r ail (B) oddeutu 0.75 m o uchder, yn gorwedd, ac oddeutu 7 m i’r gogledd-ddwyrain o (A); mae (C) oddeutu 0.8 m o uchder ac oddeutu 4.8 m i’r gogledd-ddwyrain o (B); mae (D) oddeutu 0.5 m o uchder ac oddeutu 2 m i’r gogledd-ddwyrain o (C); mae (E) oddeutu 0.4 m o uchder ac oddeutu 2.97 m i’r gogledd-ddwyrain o (D).",
    url=_AM + "128285-bryn-y-maen-alignment-four-stones-new-radnor")
CITES[_BT] = src(
    "Cadw: RD236", "Cadw: RD236", "Bryntwppa Stone Row, Glascwm, scheduled monument RD236", *_CADW,
    "Cadw’s description: the remains of a stone row, probably dating to the Bronze Age (c. 2300–800 BC), situated at the edge of an enclosed field of improved pasture. The stones are aligned from east-south-east to west-north-west. The largest, that on the east-south-east, measures 0.9 m in height, 1.1 m in length and 0.7 m in width. The central stone measures 1.05 m in height, 0.7 m in length and 0.5 m in width. The smallest stone, that on the west-north-west, measures 0.65 m in height, 0.7 m in length and 0.5 m in width.",
    "Disgrifiad Cadw: gweddillion rhes o feini, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar ymyl cae caeedig o borfa wedi’i gwella. Mae’r meini mewn rhes o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin. Mae’r mwyaf, ar y dwyrain-de-ddwyrain, yn 0.9 m o uchder, 1.1 m o hyd a 0.7 m o led. Mae’r maen canol yn 1.05 m o uchder, 0.7 m o hyd a 0.5 m o led. Mae’r lleiaf, ar y gorllewin-gogledd-orllewin, yn 0.65 m o uchder, 0.7 m o hyd a 0.5 m o led.",
    url=_AM + "128311-bryntwppa-stone-row-glascwm")
CITES[_BG] = src(
    "Cadw: RD244", "Cadw: RD244", "Begwns Standing Stone, Painscastle, scheduled monument RD244", *_CADW,
    "Cadw’s description: a fine standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large, split block of stone, standing about 1.2 m in height and measuring 1.2 m in thickness and 0.4 m in width. It is situated below the summit of a knoll in disturbed upland pasture.",
    "Disgrifiad Cadw: maen hir gwych, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr hollt o faen ydyw, tua 1.2 m o uchder, 1.2 m o drwch a 0.4 m o led. Saif islaw copa bryncyn mewn porfa ucheldir wedi’i haflonyddu.",
    url=_AM + "128135-begwns-standing-stone-painscastle")
CITES[_LLD] = src(
    "Lewis, 1834: Llandrindod", "Lewis, 1834: Llandrindod", _LWT + ", ‘Llandrindod’", *_LWBY,
    "A parish in the hundred of Kevenlleece, county of Radnor, ‘5 miles (S. by W.) from Penybont, containing 182 inhabitants. This place, which derives its name from the dedication of its church to the Holy Trinity, is celebrated for the variety and efficacy of its mineral springs’; ‘The parish is bounded on the west by the river Ithon, a stream noted for its trout and graylings’; ‘The horizon is bounded by an entire amphitheatre of hills’; the waters ‘used from time immemorial by the inhabitants of the immediate neighbourhood’; the church ‘situated at the edge of an extensive common, near the river Ithon’; ‘Within the limits of the parish are several remains of British and Roman antiquity’; ‘On the same common are the remains of seven barrows, five of which are near each other, and the other two at a small distance from them: they have been opened, and were found to contain some rudely formed urns, with ashes of human bones.’",
    "Plwyf yng nghantref Cefn-llys, sir Faesyfed, 5 milltir (D. wrth y Gn.) o Ben-y-bont, â 182 o drigolion; daw enw’r lle o gysegru ei eglwys i’r Drindod Sanctaidd, ac mae’n enwog am amrywiaeth a rhinwedd ei ffynhonnau mwynol; ar y gorllewin mae afon Ieithon yn ffin i’r plwyf, nant sy’n enwog am ei brithyll a’i glasgangen; amffitheatr gyfan o fryniau sy’n cau’r gorwel; defnyddiwyd y dyfroedd er cyn cof gan drigolion y gymdogaeth; saif yr eglwys ar ymyl comin eang, ger afon Ieithon; mae o fewn ffiniau’r plwyf sawl olion Brythonig a Rhufeinig; ar yr un comin mae gweddillion saith crug, pump ohonynt yn agos at ei gilydd a’r ddau arall ychydig bellter oddi wrthynt: fe’u hagorwyd, a chafwyd ynddynt rai wrnau garw eu llun, gyda lludw esgyrn dynol.",
    url=_LWU)
CITES[_LNR] = src(
    "Lewis, 1834: Radnor (New)", "Lewis, 1834: Maesyfed", _LWT + ", ‘Radnor (New), or Maes-yved’", *_LWBY,
    "‘RADNOR (NEW), or MAES-YVED, a borough and parish … formerly of sufficient importance to have given its name to the county of Radnor’; ‘Its Welsh name, signifying “the imbibing meadow,” is derived from the circumstance of the little river Somergil sinking into the earth in its vicinity, and pursuing a subterraneous course for a considerable distance’; ‘In 1188, Baldwin, archbishop of Canterbury, accompanied by Giraldus Cambrensis, on his mission to preach the crusades throughout Wales, commenced his labours at this place’; ‘at this town commences Giraldus’ Itinerary’; the town ‘situated on the banks of the small river Somergil, near its descent from the mountains into the Vale of Radnor’; ‘Immediately to the north of the town is the high mountainous tract forming the forest of Radnor, on which numerous flocks of sheep are bred, and from one of the summits of which, called Wimble, is a view of great extent over several of the adjoining counties’.",
    "Bwrdeistref a phlwyf Maesyfed, a fu gynt yn ddigon pwysig i roi ei henw i sir Faesyfed; daw’r enw Cymraeg, sy’n golygu ‘y maes sy’n yfed’ yn ôl Lewis, o’r ffaith bod nant fach Somergil yn suddo i’r ddaear gerllaw ac yn dilyn cwrs tanddaearol am gryn bellter; yn 1188 dechreuodd Baldwin, archesgob Caergaint, gyda Gerallt Gymro, ei waith yma ar ei daith i bregethu’r groesgad drwy Gymru, ac yma y dechrau Hanes y Daith Gerallt; saif y dref ar lannau nant fach Somergil, lle mae’n disgyn o’r mynyddoedd i Ddyffryn Maesyfed; yn union i’r gogledd o’r dref mae’r tir mynyddig uchel sy’n ffurfio Fforest Clud, lle megir diadelloedd niferus o ddefaid, ac o un o’i chopaon, a elwir Wimble, ceir golygfa eang dros sawl sir gyfagos.",
    url=_LWU)
CITES[_LPC] = src(
    "Lewis, 1834: Llanbedr-Painscastle", "Lewis, 1834: Llanbedr Castell-paen", _LWT + ", ‘Llanbedr-Painscastle’", *_LWBY,
    "A parish in the hundred of Painscastle, ‘6½ miles (N. W. by W.) from Hay, containing 356 inhabitants’; the castle ‘occupied the summit of a steep eminence, on which a strong rampart or military station had previously been constructed by the Welsh, called Caer yn Elvael, which name was, on the erection of the castle, changed for Pain’s Castle, or Elvael Castle’; ‘Of this strong fortress there are now no remains, except the moat which surrounded the site’; the parish, about four thousand acres, separated from Llanddewi Fach by the small river Bachwy; ‘a fine sheet of water, about a mile in circumference, called Boughlyn Pool’; the church dedicated to St Peter, ‘from which circumstance the name of the place is derived’.",
    "Plwyf yng nghantref Castell-paen, 6½ milltir (G.Orll. wrth y Gn.) o’r Gelli, â 356 o drigolion; safai’r castell ar ben bryn serth, lle roedd y Cymry eisoes wedi codi rhagfur cryf neu orsaf filwrol, a elwid Caer yn Elfael, ac wrth godi’r castell newidiwyd yr enw i Gastell Paen, neu Gastell Elfael; nid oes dim ar ôl o’r gaer gref hon ond y ffos a amgylchynai’r safle; mae’r plwyf, tua phedair mil o erwau, wedi’i wahanu oddi wrth Landdewi Fach gan nant fach Bachwy; ceir ynddo lyn hardd, tua milltir o amgylch, o’r enw Llyn Bychllyn; mae’r eglwys wedi’i chysegru i Bedr Sant, ac oddi wrthi y daw enw’r lle.",
    url=_LWU)
CITES[_WLB] = src(
    "Williams, 1859, p. 33", "Williams, 1859, t. 33", _WIT + ", p. 33", *_WIBY,
    "‘On the common, in the parish of Llandrindod, are several tommenau, or tumuli, five of which are placed at a very small distance from each other’; ‘These five have been opened, and were found to contain human bones, pieces of half-burnt charcoal, and spear-heads … covered with a heap of loose stones.’",
    "Yn ôl Williams, ar y comin ym mhlwyf Llandrindod mae sawl tomen neu grug, a phump ohonynt yn agos iawn at ei gilydd; agorwyd y pump, a chafwyd ynddynt esgyrn dynol, darnau o olosg hanner llosg, a phennau gwaywffyn, dan bentwr o feini rhydd.",
    url=_WIU)
CITES[_WFR] = src(
    "Williams, 1859, pp. 107–108", "Williams, 1859, tt. 107–108", _WIT + ", pp. 107–108 (Cascob)", *_WIBY,
    "According to an inquisition taken on 3 October 1564 by commissioners for the survey of the forest of Radnor, the parish of Cascob, ‘in conjunction with those of New Radnor, Old Radnor, Blaiddfa, Llanfihangel-nant-moylyn, Llandegla, Llanfihangel-rhydieithon, is entitled to send cattle, &c., to be depastured on the forest of Radnor, on paying to the forester at the rate of 2d. for every beast or cattle, and 3d. for every score of sheep or goats.’",
    "Yn ôl ymchwiliad a wnaed ar 3 Hydref 1564 gan gomisiynwyr i arolygu Fforest Clud, roedd gan blwyf Casgob, ynghyd â phlwyfi Maesyfed, Pencraig, Bleddfa, Llanfihangel Nant Melan, Llandeglau a Llanfihangel Rhydieithon, hawl i yrru gwartheg ac ati i bori ar Fforest Clud, gan dalu i’r fforestwr 2c. am bob bwystfil neu fuwch, a 3c. am bob ugain o ddefaid neu eifr.",
    url=_WIU)
CITES[_WNR] = src(
    "Williams, 1859, pp. 119–121", "Williams, 1859, tt. 119–121", _WIT + ", pp. 119–121 (New Radnor)", *_WIBY,
    "The town an oblong square of about 26 acres within its walls; the castle ‘erected above the town, which it perfectly commanded, as well as the entrance of the defile which leads into it, between two hills, from the west’; ‘the walls of the town had four gates’; ‘In 1188 the town of Radnor was the first place in all Wales where the crusade expedition was preached by Baldwin, Archbishop of Canterbury, accompanied by Glanville, Chief Justiciary of England, Giraldus Cambrensis, &c., where they were met by Prince Rhys, and other natives of Wales, of the first rank and distinction.’",
    "Sgwâr hirgul o tua 26 erw o fewn ei muriau oedd y dref; codwyd y castell uwchlaw’r dref, gan reoli’r dref yn llwyr, a hefyd geg y bwlch sy’n arwain iddi rhwng dau fryn o’r gorllewin; roedd pedair porth ym muriau’r dref; yn 1188 tref Maesyfed oedd y lle cyntaf yng Nghymru gyfan lle pregethwyd y groesgad gan Baldwin, archesgob Caergaint, gyda Glanville, Prif Ustus Lloegr, Gerallt Gymro ac eraill, ac yno y daeth yr Arglwydd Rhys a gwŷr eraill o Gymru o’r radd flaenaf i’w cyfarfod.",
    url=_WIU)
CITES[_WBG] = src(
    "Williams, 1859, p. 220", "Williams, 1859, t. 220", _WIT + ", p. 220 (Llanbedr Painscastle)", *_WIBY,
    "‘The mountain between Pain’s Castle and Glasbury, over which the turnpike road leading from the former to the latter passes, is called the Beacons. It remains uninclosed, and extends about five miles from east to west. It has several points which command extensive views, which might have served as beacons, and used to convey intelligence to the castle, and to other fortresses in the neighbourhood. No sort of intrenchments, however, nor tumuli, or artificial mounds for observation, have been discovered upon it.’",
    "Yn ôl Williams, gelwir y mynydd rhwng Castell-paen a’r Clas-ar-Wy, y mae’r ffordd dyrpeg o’r naill i’r llall yn ei groesi, yn the Beacons; mae heb ei gau, ac yn ymestyn tua phum milltir o’r dwyrain i’r gorllewin; mae ganddo sawl man sy’n rhoi golygfeydd eang, a allai fod wedi gwasanaethu fel goleufeydd i anfon newyddion i’r castell ac i gaerau eraill y gymdogaeth; ond ni chafwyd arno unrhyw ffosydd, na chrugiau, na thwmpathau gwylio.",
    url=_WIU)
CITES[_WLD] = src(
    "Williams, 1859, pp. 272–273", "Williams, 1859, tt. 272–273", _WIT + ", pp. 272–273 (Llandrindod)", *_WIBY,
    "Of the parish: ‘It is the Montpelier of Radnorshire, preserving the health of its inhabitants to a great age’; ‘To the antiquary this parish is a most interesting spot’; on the western end of the common, near the village of Howey, ‘an ancient encampment of an elliptical form, named Caer-du’; ‘A Roman road which entered this county on the banks of the river Wye, at Newbridge, intersects this parish.’",
    "Am y plwyf: ‘It is the Montpelier of Radnorshire’, yn cadw ei drigolion yn iach hyd henaint mawr; i’r hynafiaethydd mae’r plwyf hwn yn llecyn diddorol iawn; ar ben gorllewinol y comin, ger pentref Howy, mae hen wersyll hirgrwn o’r enw Caer-du; mae ffordd Rufeinig, a ddeuai i’r sir ar lannau Gwy yn y Bontnewydd, yn croesi’r plwyf.",
    url=_WIU)
CITES[_DV8] = src(
    "Davies, 1912, p. 8", "Davies, 1912, t. 8", _DVT + ", p. 8", *_DVBY,
    "Radnorshire ‘remained Welsh in tongue and character until within a century ago, when in times of peace it forgot the Cymric language’; ‘but it can never be other than Cymric in character as long as its place-names survive, and its traditions of Llewelyn and Glyndwr linger in the land.’",
    "Arhosodd sir Faesyfed yn Gymreig ei hiaith a’i chymeriad hyd o fewn canrif, pan anghofiodd, mewn dyddiau heddwch, yr iaith Gymraeg; ond ni all hi fyth fod yn ddim ond Cymreig ei chymeriad tra pery ei henwau lleoedd, a thra bo traddodiadau Llywelyn a Glyndŵr yn aros yn y tir.",
    url=_DVU)
CITES[_DVS] = src(
    "Davies, 1912, pp. 13–14", "Davies, 1912, tt. 13–14", _DVT + ", pp. 13–14", *_DVBY,
    "‘The collective name for all the mountain tract is Radnor Forest. This occupies the centre of the county, where Glastwyn and Black Mixon rise to the height of 2186 and 2166 feet respectively.’ Round them Bach Hill, the Whimble and Whinyard Rocks. ‘The heights between Painscastle and Glasbury are called Begwns or Beacons, and although they do not approach the Brecon Beacons in height, sufficiently indicate by their name the uses they were put to when beacon fires were the readiest method of raising the alarm in time of war.’",
    "Fforest Clud yw’r enw ar yr holl dir mynyddig; mae yng nghanol y sir, lle mae Glastwyn a Black Mixon yn codi i 2186 a 2166 troedfedd; o’u cwmpas mae Bach Hill, y Whimble a Whinyard Rocks. Gelwir yr ucheldir rhwng Castell-paen a’r Clas-ar-Wy yn Begwns neu Beacons, ac er nad ydynt mor uchel â Bannau Brycheiniog, mae eu henw’n dangos yn ddigon eglur at beth y’u defnyddid pan oedd coelcerthi’n ffordd gyflymaf i godi’r larwm adeg rhyfel.",
    url=_DVU)
CITES[_DVA] = src(
    "Davies, 1912, pp. 96–98, 100", "Davies, 1912, tt. 96–98, 100", _DVT + ", pp. 96–98 and 100", *_DVBY,
    "‘Of the larger remains of primeval man Radnor has many examples. Its barrows or mounds, round huts, menhirs (meini-hirion), cromlechs (cromlechau), stone circles, and camps are so numerous as to be quite a striking feature of the county.’ A crescent-shaped object ‘found near Llandrindod in 1909’. ‘Other stone relics are the menhirs (meini-hirion, or long stones), of which specimens are seen at Cwmdauddwr (Carreg Bica), Glascwm, Abernant-y-Beddau, and Llandrindod, while only recently another has been discovered in a hedge at Newbridge-on-Wye.’ ‘On Caermaerdy farm (Glascwm), set in the midst of huge coarse stones, are the remains of the only cromlech of the county.’ P. 100: ‘a cinerary or burial urn at Llandrindod in 1910’.",
    "Mae gan Faesyfed lawer o olion mwy dyn cynnar; mae ei chrugiau, ei chytiau crwn, ei meini hirion, ei chromlechau, ei chylchoedd cerrig a’i gwersylloedd mor niferus nes eu bod yn nodwedd amlwg o’r sir. Cafwyd gwrthrych ar lun cilgant ger Llandrindod yn 1909. Ceir meini hirion yng Nghwmteuddwr (Carreg Bica), Glasgwm, Abernant-y-Beddau a Llandrindod, a chafwyd un arall yn ddiweddar mewn clawdd yn y Bontnewydd ar Wy. Ar fferm Caermaerdy (Glasgwm), ynghanol meini mawr bras, mae olion unig gromlech y sir. T. 100: wrn gladdu yn Llandrindod yn 1910.",
    url=_DVU)
CITES[_DVC] = src(
    "Davies, 1912, pp. 118–119", "Davies, 1912, tt. 118–119", _DVT + ", pp. 118–119", *_DVBY,
    "‘Cefnllys Castle, almost surrounded by the river Ithon, was built in 1242 by the Ralph Mortimer of that day. Its chief claim to notice is the fact that the Court of the Marches was often held there in the fifteenth and sixteenth centuries.’",
    "Codwyd Castell Cefn-llys, a afon Ieithon bron o’i gwmpas, yn 1242 gan Ralph Mortimer y dydd; ei brif hawl i sylw yw bod Llys y Mers yn cael ei gynnal yno’n aml yn y bymthegfed a’r unfed ganrif ar bymtheg.",
    url=_DVU)


LONG["standing-stones-of-llandrindod-glascwm-and-radnor-forest"] = _page([
    ("In the hills of the old county of Radnor, between the Ithon, the Edw and the Wye, six groups of standing stones of the Bronze Age are protected by law, and this page tells them together. Three single stones stand within half a mile of each other on Broomy Hill, south-east of Llandrindod Wells. In the community of New Radnor, five low stones make a row near the round barrow of Bryn y Maen. At Bryntwppa in Glascwm three stones stand in a line at the edge of a field. And on the Begwns by Painscastle a split block stands below the top of a knoll.[[cite:" + _ALL + "]]",
     "Ym mryniau hen sir Faesyfed, rhwng Ieithon, Edw a Gwy, mae chwe grŵp o feini hirion o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif tri maen unigol o fewn hanner milltir i’w gilydd ar Broomy Hill, i’r de-ddwyrain o Landrindod. Yng nghymuned Maesyfed mae pum maen isel yn ffurfio rhes ger crug crwn Bryn y Maen. Ym Mryntwppa yng Nglasgwm saif tri maen mewn llinell ar ymyl cae. Ac ar y Begwns ger Castell-paen saif bloc hollt islaw copa bryncyn.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the six are short, so their story is told here with the country round them: the parishes that Samuel Lewis described in 1834, the History of Radnorshire of Jonathan Williams, printed in 1859, and the county book that Lewis Davies wrote in 1912, with the spa of Llandrindod, the forest and borough of Radnor, the church of Glascwm, and the castle and beacons of Painscastle.[[cite:" + _ALL + "," + _LLD + "," + _WLD + "," + _DVA + "]]",
     "Mae cofnodion Cadw am y chwech yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: y plwyfi a ddisgrifiodd Samuel Lewis yn 1834, History of Radnorshire Jonathan Williams, a argraffwyd yn 1859, a’r llyfr am y sir a ysgrifennodd Lewis Davies yn 1912, gyda ffynhonnau Llandrindod, fforest a bwrdeistref Maesyfed, eglwys Glasgwm, a chastell a goleufeydd Castell-paen.[[cite:" + _ALL + "," + _LLD + "," + _WLD + "," + _DVA + "]]"),
    ("|| Kind | Six scheduled monuments: four single standing stones and two stone rows[[cite:" + _ALL + "]]",
     "|| Math | Chwe heneb gofrestredig: pedwar maen hir unigol a dwy res o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Broomy Hill Standing Stone, Llandrindod Wells (RD232); Broomy Hill, Standing Stone on N, Llandrindod Wells (RD233); Broomy Hill, Standing Stone on S, Disserth and Trecoed (RD231); Bryn y Maen Alignment (Four Stones), New Radnor (RD069); Bryntwppa Stone Row, Glascwm (RD236); Begwns Standing Stone, Painscastle (RD244)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Broomy Hill, Llandrindod (RD232); Maen Hir y Gogledd, Broomy Hill, Llandrindod (RD233); Maen Hir y De, Broomy Hill, Diserth a Thre’r-coed (RD231); Rhes Feini Bryn y Maen (Four Stones), Maesyfed (RD069); Rhes Feini Bryntwppa, Glasgwm (RD236); Maen Hir y Begwns, Castell-paen (RD244)[[cite:" + _ALL + "]]"),
    ("|| Where | Powys (old Radnorshire): Broomy Hill south-east of Llandrindod Wells; Bryn y Maen in the community of New Radnor; Bryntwppa in Glascwm; the Begwns by Painscastle[[cite:" + _ALL + "]]",
     "|| Ble | Powys (hen sir Faesyfed): Broomy Hill i’r de-ddwyrain o Landrindod; Bryn y Maen yng nghymuned Maesyfed; Bryntwppa yng Nglasgwm; y Begwns ger Castell-paen[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | The northern stone on Broomy Hill, 1.3 metres high[[cite:" + _B2 + "]]",
     "|| Talaf | Maen y gogledd ar Broomy Hill, 1.3 metr o uchder[[cite:" + _B2 + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Samuel Lewis (1834); Jonathan Williams (1859); Lewis Davies (1912)[[cite:" + _ALL + "," + _LLD + "," + _WLD + "," + _DVA + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Samuel Lewis (1834); Jonathan Williams (1859); Lewis Davies (1912)[[cite:" + _ALL + "," + _LLD + "," + _WLD + "," + _DVA + "]]"),

    ("## Where Are the Standing Stones of Llandrindod, Glascwm and Radnor Forest?",
     "## Ble Mae Meini Hirion Llandrindod, Glasgwm a Fforest Clud?"),
    ("The pin of this page is the Broomy Hill standing stone in the community of Llandrindod Wells. Its northern neighbour stands 0.2 miles to the north, and the southern stone, across the line into the community of Disserth and Trecoed, 0.3 miles to the south-south-west. Cefnllys Castle, almost ringed by the river Ithon, is 1.5 miles to the north-east of the pin, and the Roman fort of Castell Collen 2.3 miles to the north-north-west. The Gelli Hill stone circle is 1.6 miles to the east-south-east.[[cite:" + _BH + "," + _GH + "," + _DVC + "]]",
     "Pin y dudalen hon yw maen hir Broomy Hill yng nghymuned Llandrindod. Saif ei gymydog gogleddol 0.2 milltir i’r gogledd, a’r maen deheuol, dros y ffin yng nghymuned Diserth a Thre’r-coed, 0.3 milltir i’r de-de-orllewin. Mae Castell Cefn-llys, ag afon Ieithon bron o’i gwmpas, 1.5 milltir i’r gogledd-ddwyrain o’r pin, a chaer Rufeinig Castell Collen 2.3 milltir i’r gogledd-gogledd-orllewin. Mae cylch cerrig Gelli Hill 1.6 milltir i’r dwyrain-de-ddwyrain.[[cite:" + _BH + "," + _GH + "," + _DVC + "]]"),
    ("The other three lie to the south and east. The Bryntwppa row in Glascwm is 3.5 miles to the south-south-east of the pin, and 1.1 miles west of Colwyn Castle. The Bryn y Maen row is 5.5 miles to the east-south-east, 1.1 miles south-east of the Fedw stone circle. The Begwns stone is the farthest, 10.3 miles to the south-south-east, 1.1 miles south-west of Painscastle. From the Begwns to Bryn y Maen is 7.4 miles to the north, and from Bryntwppa to the Begwns 6.9 miles to the south-east.[[cite:" + _BT + "," + _BY + "," + _BG + "," + _FD + "]]",
     "Mae’r tri arall i’r de ac i’r dwyrain. Mae rhes Bryntwppa yng Nglasgwm 3.5 milltir i’r de-de-ddwyrain o’r pin, ac 1.1 milltir i’r gorllewin o Gastell Colwyn. Mae rhes Bryn y Maen 5.5 milltir i’r dwyrain-de-ddwyrain, 1.1 milltir i’r de-ddwyrain o gylch cerrig y Fedw. Maen y Begwns yw’r pellaf, 10.3 milltir i’r de-de-ddwyrain, 1.1 milltir i’r de-orllewin o Gastell-paen. O’r Begwns i Fryn y Maen mae 7.4 milltir tua’r gogledd, ac o Fryntwppa i’r Begwns 6.9 milltir i’r de-ddwyrain.[[cite:" + _BT + "," + _BY + "," + _BG + "," + _FD + "]]"),

    ("## The Three Stones of Broomy Hill",
     "## Tri Maen Broomy Hill"),
    ("Cadw calls the pin stone ‘an impressive standing stone’. It is a large block 1.1 metres high, 1.1 metres thick from north-east to south-west and 0.55 metres wide, and it stands on a slight knoll, overlooking a boggy pond to the north.[[cite:" + _B1 + "]]",
     "Mae Cadw yn galw maen y pin yn faen hir trawiadol. Bloc mawr ydyw, 1.1 metr o uchder, 1.1 metr o drwch o’r gogledd-ddwyrain i’r de-orllewin a 0.55 metr o led, ac mae’n sefyll ar fryncyn bychan, yn edrych dros bwll corsiog i’r gogledd.[[cite:" + _B1 + "]]"),
    ("!! mon-broomy-hill-south", "!! mon-broomy-hill-south"),
    ("On the far side of that pond stands the northern stone, which Cadw also calls impressive. It is the tallest of all the stones on this page, 1.3 metres high, 1 metre thick from north-east to south-west and 0.7 metres wide. A strip of quartz runs upwards through the centre of the stone, and it shows most clearly on the south-east face. In the field bank immediately to the south lie at least two more large, long slabs, and Cadw records that it is very likely that these once stood upright with the standing stone.[[cite:" + _B2 + "]]",
     "Yr ochr draw i’r pwll hwnnw saif y maen gogleddol, a elwir hefyd yn drawiadol gan Cadw. Dyma’r talaf o’r holl feini ar y dudalen hon, 1.3 metr o uchder, 1 metr o drwch o’r gogledd-ddwyrain i’r de-orllewin a 0.7 metr o led. Mae stribed o gwarts yn rhedeg i fyny drwy ganol y maen, ac mae i’w weld gliriaf ar yr wyneb de-ddwyreiniol. Yng nghlawdd y cae yn union i’r de mae o leiaf ddau slab hir mawr arall yn gorwedd, ac mae Cadw yn cofnodi ei bod yn debygol iawn eu bod unwaith yn sefyll gyda’r maen hir.[[cite:" + _B2 + "]]"),
    ("The southern stone is a large block 1.1 metres high, 1.3 metres thick from east-south-east to west-north-west and 0.6 metres wide. It is the broadest of the three. Its long side runs a different way from the other two, whose thickness Cadw measured from north-east to south-west.[[cite:" + _B3 + "," + _B1 + "," + _B2 + "]]",
     "Bloc mawr yw’r maen deheuol, 1.1 metr o uchder, 1.3 metr o drwch o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin a 0.6 metr o led. Dyma’r lletaf o’r tri. Mae ei ochr hir yn rhedeg ffordd wahanol i’r ddau arall, y mesurodd Cadw eu trwch o’r gogledd-ddwyrain i’r de-orllewin.[[cite:" + _B3 + "," + _B1 + "," + _B2 + "]]"),
    ("Cadw dates all three, probably, to the Bronze Age, c. 2300–800 BC. Three stones so close together, with two more slabs lying beside one of them, make Broomy Hill the fullest group on this page.[[cite:" + _BH + "]]",
     "Mae Cadw yn dyddio’r tri, yn ôl pob tebyg, i’r Oes Efydd, tua 2300–800 CC. Gyda thri maen mor agos at ei gilydd, a dau slab arall yn gorwedd wrth ymyl un ohonynt, Broomy Hill yw’r grŵp llawnaf ar y dudalen hon.[[cite:" + _BH + "]]"),

    ("## Llandrindod, the Parish of the Trinity",
     "## Llandrindod, Plwyf y Drindod"),
    ("The name of the town is plain Cymraeg (Welsh): llan, a church, and Trindod, the Trinity. Samuel Lewis wrote in 1834 that the place ‘derives its name from the dedication of its church to the Holy Trinity’, and that the parish ‘is bounded on the west by the river Ithon, a stream noted for its trout and graylings’. Of the country round it he wrote: ‘The horizon is bounded by an entire amphitheatre of hills’.[[cite:" + _LLD + "]]",
     "Cymraeg plaen yw enw’r dref: llan, sef eglwys, a Trindod. Ysgrifennodd Samuel Lewis yn 1834 fod y lle yn cymryd ei enw o gysegru ei eglwys i’r Drindod Sanctaidd, a bod afon Ieithon yn ffin i’r plwyf ar y gorllewin, nant sy’n enwog, meddai, am ei brithyll a’i glasgangen. Am y wlad o’i gwmpas ysgrifennodd fod amffitheatr gyfan o fryniau yn cau’r gorwel.[[cite:" + _LLD + "]]"),
    ("Lewis knew Llandrindod for its mineral springs, used, he wrote, ‘from time immemorial by the inhabitants of the immediate neighbourhood’. Jonathan Williams called the parish ‘the Montpelier of Radnorshire’, and added: ‘To the antiquary this parish is a most interesting spot’. He named an old camp of oval shape called Caer-du at the western end of the common, near the village of Howey, and a Roman road that crossed the parish from the Wye at Newbridge.[[cite:" + _LLD + "," + _WLD + "]]",
     "Roedd Lewis yn adnabod Llandrindod am ei ffynhonnau mwynol, a ddefnyddiwyd, meddai, er cyn cof gan drigolion y gymdogaeth. Galwodd Jonathan Williams y plwyf yn ‘Montpelier’ sir Faesyfed, gan ychwanegu bod y plwyf yn llecyn diddorol iawn i’r hynafiaethydd. Enwodd hen wersyll hirgrwn o’r enw Caer-du ar ben gorllewinol y comin, ger pentref Howy, a ffordd Rufeinig a groesai’r plwyf o afon Gwy yn y Bontnewydd.[[cite:" + _LLD + "," + _WLD + "]]"),
    ("The common of Llandrindod also held burials. Lewis counted ‘the remains of seven barrows, five of which are near each other’, and wrote that ‘they have been opened, and were found to contain some rudely formed urns, with ashes of human bones’. Williams wrote of the same group of five that they ‘were found to contain human bones, pieces of half-burnt charcoal, and spear-heads … covered with a heap of loose stones’. These barrows were on the common, not on Broomy Hill, and they are told here as part of the parish’s record of early burials.[[cite:" + _LLD + "," + _WLB + "]]",
     "Roedd claddedigaethau ar gomin Llandrindod hefyd. Cyfrifodd Lewis weddillion saith crug, pump ohonynt yn agos at ei gilydd, ac ysgrifennodd iddynt gael eu hagor a bod ynddynt rai wrnau garw eu llun, gyda lludw esgyrn dynol. Ysgrifennodd Williams am yr un grŵp o bump fod ynddynt esgyrn dynol, darnau o olosg hanner llosg, a phennau gwaywffyn, dan bentwr o feini rhydd. Roedd y crugiau hyn ar y comin, nid ar Broomy Hill, ac fe’u hadroddir yma yn rhan o gofnod y plwyf o gladdedigaethau cynnar.[[cite:" + _LLD + "," + _WLB + "]]"),
    ("Lewis Davies added more finds in 1912: a crescent-shaped object ‘found near Llandrindod in 1909’, and ‘a cinerary or burial urn at Llandrindod in 1910’. In his list of the county’s standing stones he named ‘the menhirs (meini-hirion, or long stones), of which specimens are seen at Cwmdauddwr (Carreg Bica), Glascwm, Abernant-y-Beddau, and Llandrindod’. Two of the places in his list, Llandrindod and Glascwm, have stones on this page.[[cite:" + _DVA + "]]",
     "Ychwanegodd Lewis Davies ragor o ddarganfyddiadau yn 1912: gwrthrych ar lun cilgant a gafwyd ger Llandrindod yn 1909, ac wrn gladdu a gafwyd yn Llandrindod yn 1910. Yn ei restr o feini hirion y sir enwodd y meini hirion a welir yng Nghwmteuddwr (Carreg Bica), Glasgwm, Abernant-y-Beddau a Llandrindod. Mae gan ddau o’r lleoedd yn ei restr, Llandrindod a Glasgwm, feini ar y dudalen hon.[[cite:" + _DVA + "]]"),

    ("## Disserth, Gelli Hill and Cefnllys",
     "## Diserth, Gelli Hill a Chefn-llys"),
    ("The southern Broomy Hill stone stands in the community of Disserth and Trecoed. Lewis described the parish of Disserth in 1834 as lying on the banks of the Wye, its surface ‘gently undulating, with the exception of a range of hills called Carneddau’, which gave good pasture to flocks of sheep whose wool was ‘of very superior quality and highly esteemed’.[[cite:" + _B3 + "," + _LD + "]]",
     "Saif maen deheuol Broomy Hill yng nghymuned Diserth a Thre’r-coed. Disgrifiodd Lewis blwyf Diserth yn 1834 fel plwyf ar lannau Gwy, a’i dir yn donnog yn dyner, ac eithrio cadwyn o fryniau o’r enw Carneddau, a roddai borfa dda i ddiadelloedd o ddefaid a’u gwlân o ansawdd rhagorol ac yn uchel ei barch.[[cite:" + _B3 + "," + _LD + "]]"),
    ("Jonathan Williams wrote that in Disserth ‘Neither a tommen, nor a cairn, nor a cromlech, nor a castle, have been discovered’. He did name a farmhouse called Yr Heol, ‘the street, or causeway’, through whose fold the Roman road passed on its way from the Wye to the fort on the Ithon. Today Cadw protects a standing stone, probably of the Bronze Age, within the same community.[[cite:" + _WD + "," + _B3 + "]]",
     "Ysgrifennodd Jonathan Williams na chafwyd yn Niserth na thomen, na charnedd, na chromlech, na chastell. Ond enwodd ffermdy o’r enw Yr Heol, y stryd neu’r sarn, yr âi’r ffordd Rufeinig drwy ei fuarth ar ei thaith o afon Gwy at y gaer ar Ieithon. Heddiw mae Cadw yn gwarchod maen hir, o’r Oes Efydd yn ôl pob tebyg, yn yr un gymuned.[[cite:" + _WD + "," + _B3 + "]]"),
    ("This was a Cymraeg-speaking parish. Lewis Davies told of a Shropshire solicitor who toured the county in 1744 and said of the people at the Disserth feast that ‘they played very well, but spoke, as almost everyone else did, in the Welsh tongue’.[[cite:" + _DV + "]]",
     "Plwyf Cymraeg ei iaith oedd hwn. Adroddodd Lewis Davies hanes cyfreithiwr o swydd Amwythig a deithiodd drwy’r sir yn 1744 ac a ddywedodd am y bobl yng ngwylmabsant Diserth eu bod yn chwarae’n dda iawn, ond yn siarad Cymraeg, fel bron pawb arall.[[cite:" + _DV + "]]"),
    ("Close to Broomy Hill are other monuments of the same age and later. The Gelli Hill stone circle, 1.6 miles to the east-south-east, is a ring about 22 metres across in a low col on a plateau, with eight stones visible, the tallest 0.65 metres high; it is told on the page for the stone circles of Radnorshire and Builth.[[cite:" + _GH + "]]",
     "Yn agos i Broomy Hill mae henebion eraill o’r un oes ac o oesoedd diweddarach. Mae cylch cerrig Gelli Hill, 1.6 milltir i’r dwyrain-de-ddwyrain, yn gylch tua 22 metr ar draws mewn bwlch isel ar lwyfandir, ag wyth maen i’w gweld, y talaf yn 0.65 metr o uchder; adroddir ei hanes ar dudalen cylchoedd cerrig Maesyfed a Buellt.[[cite:" + _GH + "]]"),
    ("Cefnllys Castle, 1.5 miles to the north-east, was, in Lewis Davies’s words, ‘almost surrounded by the river Ithon’ and ‘built in 1242 by the Ralph Mortimer of that day’; he added that ‘the Court of the Marches was often held there in the fifteenth and sixteenth centuries’. The parish of Llandrindod lay in the hundred that took its name from Cefnllys, which Lewis spelled Kevenlleece.[[cite:" + _DVC + "," + _LLD + "]]",
     "Roedd Castell Cefn-llys, 1.5 milltir i’r gogledd-ddwyrain, yng ngeiriau Lewis Davies, bron wedi’i amgylchynu gan afon Ieithon, ac fe’i codwyd yn 1242 gan Ralph Mortimer y dydd; ychwanegodd fod Llys y Mers yn cael ei gynnal yno’n aml yn y bymthegfed a’r unfed ganrif ar bymtheg. Roedd plwyf Llandrindod yn y cantref a gymerai ei enw o Gefn-llys, a sillafodd Lewis yn Kevenlleece.[[cite:" + _DVC + "," + _LLD + "]]"),

    ("## Bryn y Maen: Five Stones in a Row",
     "## Bryn y Maen: Pum Maen mewn Rhes"),
    ("The monument in the community of New Radnor is not a single stone but a row. Cadw records ‘the remains of a stone alignment of five stones’ to the south-west of the round barrow of Bryn y Maen. The stones are lettered from the south. Stone A, the most southerly, lies flat and is about 0.6 metres high. Stone B, about 0.75 metres high, also lies flat, about 7 metres north-east of A. Stone C is about 0.8 metres high and about 4.8 metres north-east of B. Stone D is about 0.5 metres high and about 2 metres north-east of C, and stone E about 0.4 metres high and about 2.97 metres north-east of D.[[cite:" + _BY + "]]",
     "Nid maen unigol yw’r heneb yng nghymuned Maesyfed ond rhes. Mae Cadw yn cofnodi gweddillion rhes o bum maen i’r de-orllewin o grug crwn Bryn y Maen. Rhoddir llythyren i bob maen o’r de. Mae maen A, y mwyaf deheuol, yn gorwedd ac oddeutu 0.6 metr o uchder. Mae maen B, oddeutu 0.75 metr o uchder, hefyd yn gorwedd, oddeutu 7 metr i’r gogledd-ddwyrain o A. Mae maen C oddeutu 0.8 metr o uchder ac oddeutu 4.8 metr i’r gogledd-ddwyrain o B. Mae maen D oddeutu 0.5 metr o uchder ac oddeutu 2 fetr i’r gogledd-ddwyrain o C, a maen E oddeutu 0.4 metr o uchder ac oddeutu 2.97 metr i’r gogledd-ddwyrain o D.[[cite:" + _BY + "]]"),
    ("!! mon-bryn-y-maen-row", "!! mon-bryn-y-maen-row"),
    ("Added together, Cadw’s spacings give a row about 16.8 metres long from A to E, running from south-west to north-east. Stone C, at 0.8 metres, is the tallest of the five. Cadw dates the row, probably, to the Bronze Age, c. 2300–800 BC.[[cite:" + _BY + "]]",
     "O’u hadio at ei gilydd, mae pellterau Cadw yn rhoi rhes tua 16.8 metr o hyd o A i E, yn rhedeg o’r de-orllewin i’r gogledd-ddwyrain. Maen C, yn 0.8 metr, yw’r talaf o’r pump. Mae Cadw yn dyddio’r rhes, yn ôl pob tebyg, i’r Oes Efydd, tua 2300–800 CC.[[cite:" + _BY + "]]"),
    ("The name of the place reads easily. Bryn is a hill, a piece of land rising higher than the land round it, and maen is a stone, so Bryn y Maen is the hill of the stone. The same word in the plural gives meini hirion, the long stones, the Cymraeg name for standing stones.[[cite:" + _GBR + "," + _MAEN + "]]",
     "Mae enw’r lle’n hawdd ei ddarllen. Bryn yw darn o dir sy’n codi’n uwch na’r tir o’i gwmpas, a maen yw carreg, felly Bryn y Maen yw bryn y garreg. Yr un gair yn y lluosog sy’n rhoi meini hirion, yr enw Cymraeg ar y cerrig ar eu sefyll.[[cite:" + _GBR + "," + _MAEN + "]]"),
    ("Cadw’s record carries a second name in its title, ‘Four Stones’, while its description counts five. It is a different monument from the Four Stones in the community of Old Radnor, where four large stones about 1.2 to 1.8 metres high stand in a very rough square, dated by Cadw to the late Neolithic or early Bronze Age.[[cite:" + _BY + "," + _FS + "]]",
     "Mae cofnod Cadw yn rhoi ail enw yn ei deitl, ‘Four Stones’, er bod ei ddisgrifiad yn cyfrif pump. Mae’n heneb wahanol i’r Pedwar Maen yng nghymuned Pencraig, lle saif pedwar maen mawr tua 1.2 i 1.8 metr o uchder mewn sgwâr garw iawn, wedi’u dyddio gan Cadw i ddiwedd Oes Newydd y Cerrig neu ddechrau’r Oes Efydd.[[cite:" + _BY + "," + _FS + "]]"),
    ("The Fedw stone circle is 1.1 miles to the north-west of the row. In 1860 M. Moggridge described the little hill on which that circle stands as rising out of ‘the undulating plain that intervenes between the Llandegley Hills and Radnor Forest’, with the range of Mynydd Carneddau on one hand and, on the other, ‘the hills of Radnor Forest’. The circle and its story are told on their own page.[[cite:" + _FD + "," + _MG + "]]",
     "Mae cylch cerrig y Fedw 1.1 milltir i’r gogledd-orllewin o’r rhes. Yn 1860 disgrifiodd M. Moggridge y bryn bach y saif y cylch arno fel bryn yn codi o’r gwastadedd tonnog rhwng Bryniau Llandegley a Fforest Clud, â chadwyn Mynydd Carneddau ar un llaw ac, ar y llall, fryniau Fforest Clud. Adroddir hanes y cylch ar ei dudalen ei hun.[[cite:" + _FD + "," + _MG + "]]"),

    ("## New Radnor and Radnor Forest",
     "## Maesyfed a Fforest Clud"),
    ("New Radnor, the old borough south of the forest, is Maesyfed in Cymraeg. Lewis wrote in 1834 that the town was ‘formerly of sufficient importance to have given its name to the county of Radnor’, and that its Welsh name, ‘signifying “the imbibing meadow,” is derived from the circumstance of the little river Somergil sinking into the earth in its vicinity, and pursuing a subterraneous course for a considerable distance’. Jonathan Williams read the name another way: ‘Bed is a contraction of Bedw, consequently, Maes-y-Fed, or Maes-y-Fedw, or Bedw, signifies a field of birch’.[[cite:" + _LNR + "," + _WN + "]]",
     "Maesyfed yw enw Cymraeg New Radnor, yr hen fwrdeistref i’r de o’r fforest. Ysgrifennodd Lewis yn 1834 fod y dref gynt yn ddigon pwysig i roi ei henw i sir Faesyfed, a bod yr enw Cymraeg, sy’n golygu ‘y maes sy’n yfed’ yn ei farn ef, yn dod o’r ffaith bod nant fach Somergil yn suddo i’r ddaear gerllaw ac yn dilyn cwrs tanddaearol am gryn bellter. Darllenodd Jonathan Williams yr enw mewn ffordd arall: talfyriad o Bedw yw Bed, meddai, ac felly mae Maes-y-Fed, neu Maes-y-Fedw, yn golygu maes o fedw.[[cite:" + _LNR + "," + _WN + "]]"),
    ("Williams described the old town as an oblong of about 26 acres within its walls, with four gates, and a castle ‘erected above the town, which it perfectly commanded, as well as the entrance of the defile which leads into it, between two hills, from the west’. He wrote that ‘In 1188 the town of Radnor was the first place in all Wales where the crusade expedition was preached by Baldwin, Archbishop of Canterbury’, with Gerald of Wales beside him, and that they were met there by the Lord Rhys and ‘other natives of Wales, of the first rank and distinction’. Lewis, too, wrote that ‘at this town commences Giraldus’ Itinerary’.[[cite:" + _WNR + "," + _LNR + "]]",
     "Disgrifiodd Williams yr hen dref fel sgwâr hirgul o tua 26 erw o fewn ei muriau, â phedair porth, a chastell wedi’i godi uwchlaw’r dref, gan reoli’r dref yn llwyr, a hefyd geg y bwlch sy’n arwain iddi rhwng dau fryn o’r gorllewin. Ysgrifennodd mai tref Maesyfed, yn 1188, oedd y lle cyntaf yng Nghymru gyfan lle pregethwyd y groesgad gan Baldwin, archesgob Caergaint, gyda Gerallt Gymro wrth ei ochr, ac i’r Arglwydd Rhys a gwŷr eraill o Gymru o’r radd flaenaf eu cyfarfod yno. Ysgrifennodd Lewis hefyd mai yn y dref hon y dechrau Hanes y Daith Gerallt.[[cite:" + _WNR + "," + _LNR + "]]"),
    ("North of the town rises the forest. ‘Immediately to the north of the town,’ Lewis wrote, ‘is the high mountainous tract forming the forest of Radnor, on which numerous flocks of sheep are bred, and from one of the summits of which, called Wimble, is a view of great extent over several of the adjoining counties’. Lewis Davies gave the forest as the whole mountain tract at the centre of the county, ‘where Glastwyn and Black Mixon rise to the height of 2186 and 2166 feet respectively’, with Bach Hill, the Whimble and Whinyard Rocks round them.[[cite:" + _LNR + "," + _DVS + "]]",
     "I’r gogledd o’r dref cwyd y fforest. Yn union i’r gogledd o’r dref, ysgrifennodd Lewis, mae’r tir mynyddig uchel sy’n ffurfio Fforest Clud, lle megir diadelloedd niferus o ddefaid, ac o un o’i chopaon, a elwir Wimble, ceir golygfa eang dros sawl sir gyfagos. Rhoddodd Lewis Davies y fforest fel yr holl dir mynyddig yng nghanol y sir, lle mae Glastwyn a Black Mixon yn codi i 2186 a 2166 troedfedd, gyda Bach Hill, y Whimble a Whinyard Rocks o’u cwmpas.[[cite:" + _LNR + "," + _DVS + "]]"),
    ("The forest was common pasture for the parishes round it. Williams printed the finding of commissioners who surveyed the forest of Radnor in October 1564: the parish of Cascob, with New Radnor, Old Radnor, Bleddfa, Llanfihangel Nant Melan, Llandegley and Llanfihangel Rhydithon, was ‘entitled to send cattle, &c., to be depastured on the forest of Radnor, on paying to the forester at the rate of 2d. for every beast or cattle, and 3d. for every score of sheep or goats’.[[cite:" + _WFR + "]]",
     "Roedd y fforest yn borfa gyffredin i’r plwyfi o’i chwmpas. Argraffodd Williams ganfyddiad y comisiynwyr a arolygodd Fforest Clud ym mis Hydref 1564: roedd gan blwyf Casgob, gyda Maesyfed, Pencraig, Bleddfa, Llanfihangel Nant Melan, Llandeglau a Llanfihangel Rhydieithon, hawl i yrru gwartheg ac ati i bori ar Fforest Clud, gan dalu i’r fforestwr 2c. am bob bwystfil neu fuwch, a 3c. am bob ugain o ddefaid neu eifr.[[cite:" + _WFR + "]]"),

    ("## The Bryntwppa Stone Row in Glascwm",
     "## Rhes Feini Bryntwppa yng Nglasgwm"),
    ("The second row on this page stands at Bryntwppa in the community of Glascwm, at the edge of an enclosed field of improved pasture. Cadw records three stones in a line from east-south-east to west-north-west. The largest, at the east-south-east end, is 0.9 metres high, 1.1 metres long and 0.7 metres wide. The central stone is the tallest, 1.05 metres high, 0.7 metres long and 0.5 metres wide. The smallest, at the west-north-west end, is 0.65 metres high, 0.7 metres long and 0.5 metres wide.[[cite:" + _BT + "]]",
     "Saif yr ail res ar y dudalen hon ym Mryntwppa yng nghymuned Glasgwm, ar ymyl cae caeedig o borfa wedi’i gwella. Mae Cadw yn cofnodi tri maen mewn llinell o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin. Mae’r mwyaf, ar y pen dwyrain-de-ddwyreiniol, yn 0.9 metr o uchder, 1.1 metr o hyd a 0.7 metr o led. Y maen canol yw’r talaf, 1.05 metr o uchder, 0.7 metr o hyd a 0.5 metr o led. Mae’r lleiaf, ar y pen gorllewin-gogledd-orllewinol, yn 0.65 metr o uchder, 0.7 metr o hyd a 0.5 metr o led.[[cite:" + _BT + "]]"),
    ("!! mon-bryntwppa-row", "!! mon-bryntwppa-row"),
    ("So the two rows run on different lines. At Bryn y Maen the line runs from south-west to north-east; at Bryntwppa it runs from east-south-east to west-north-west. In both rows the tallest stone is the middle one: stone C, third of the five at Bryn y Maen, and the central stone at Bryntwppa. Cadw dates both rows, probably, to the Bronze Age.[[cite:" + _BT + "," + _BY + "]]",
     "Felly mae’r ddwy res yn rhedeg ar linellau gwahanol. Ym Mryn y Maen mae’r llinell yn rhedeg o’r de-orllewin i’r gogledd-ddwyrain; ym Mryntwppa mae’n rhedeg o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin. Yn y ddwy res y maen canol yw’r talaf: maen C, y trydydd o’r pump ym Mryn y Maen, a’r maen canol ym Mryntwppa. Mae Cadw yn dyddio’r ddwy res, yn ôl pob tebyg, i’r Oes Efydd.[[cite:" + _BT + "," + _BY + "]]"),
    ("Bryntwppa lies 1.1 miles west of Colwyn Castle, in Elfael, the country that Gerald of Wales named when he wrote of the church of Glascwm. The Gelli Hill circle is 2.7 miles to the north, the Cefn Wylfre circle 3.6 miles to the east-south-east, the Fedw circle 4.1 miles to the north-east and the Six Stones circle 4.8 miles to the east-south-east.[[cite:" + _BT + "," + _GH + "," + _CW + "," + _FD + "," + _SS + "," + _GE + "]]",
     "Mae Bryntwppa 1.1 milltir i’r gorllewin o Gastell Colwyn, yn Elfael, y wlad a enwodd Gerallt Gymro wrth sôn am eglwys Glasgwm. Mae cylch Gelli Hill 2.7 milltir i’r gogledd, cylch Cefn Wylfre 3.6 milltir i’r dwyrain-de-ddwyrain, cylch y Fedw 4.1 milltir i’r gogledd-ddwyrain a chylch Six Stones 4.8 milltir i’r dwyrain-de-ddwyrain.[[cite:" + _BT + "," + _GH + "," + _CW + "," + _FD + "," + _SS + "," + _GE + "]]"),

    ("## Glascwm, the Green Dingle",
     "## Glasgwm, y Cwm Gwyrdd"),
    ("Lewis gave the meaning of Glascwm as ‘literally “the green dingle”’. He placed the parish ‘8 miles (E.) from Builth, on the road to Kington’, ‘bounded on the west by the river Edw, or Edwy, famous for its trout’, with much open land ‘applied only to the pasturage of sheep, of which great numbers are fed upon it’. ‘The parish contains several interesting remains of antiquity,’ he wrote, ‘but no historical notice of them has been preserved.’[[cite:" + _LG + "]]",
     "Rhoddodd Lewis ystyr Glasgwm fel ‘y cwm gwyrdd’, yn llythrennol. Gosododd y plwyf 8 milltir i’r dwyrain o Lanfair-ym-Muallt, ar y ffordd i Kington, â’i ffin orllewinol ar afon Edw, enwog am ei brithyll, a llawer o dir agored a ddefnyddid i bori defaid yn unig, a niferoedd mawr ohonynt. Mae yn y plwyf, ysgrifennodd, sawl olion hynafol diddorol, ond ni chadwyd dim hanes amdanynt.[[cite:" + _LG + "]]"),
    ("Jonathan Williams wrote that the parish and the land beside it ‘abounds in barrows and camps’, and named a very old cromlech under the fortification of Graig-fawr, on the farm of Caermyrddu. Lewis Davies, in 1912, put Glascwm in his list of places with menhirs, and wrote that ‘on Caermaerdy farm (Glascwm), set in the midst of huge coarse stones, are the remains of the only cromlech of the county’.[[cite:" + _WG + "," + _DVA + "]]",
     "Ysgrifennodd Jonathan Williams fod y plwyf a’r tir wrth ei ymyl yn llawn crugiau a gwersylloedd, ac enwodd gromlech hen iawn dan amddiffynfa’r Graig Fawr, ar fferm Caermyrddu. Yn 1912 rhoddodd Lewis Davies Glasgwm yn ei restr o leoedd â meini hirion, ac ysgrifennodd fod olion unig gromlech y sir ar fferm Caermaerdy (Glasgwm), ynghanol meini mawr bras.[[cite:" + _WG + "," + _DVA + "]]"),
    ("The church of Glascwm was the church of Dewi. Gerald of Wales wrote that ‘At Elevein, in the church of Glascum, is a portable bell, endowed with great virtues, called Bangu, and said to have belonged to Saint David’. The story of that bell, and of the Fedw and Six Stones circles of the parish, is told on the page for those circles.[[cite:" + _GE + "]]",
     "Eglwys Dewi oedd eglwys Glasgwm. Ysgrifennodd Gerallt Gymro fod yn Elfael, yn eglwys Glasgwm, gloch gludadwy, a rhinweddau mawr iddi, o’r enw Bangu, y dywedid iddi berthyn i Ddewi Sant. Adroddir hanes y gloch honno, a chylchoedd y Fedw a Six Stones yn y plwyf, ar dudalen y cylchoedd hynny.[[cite:" + _GE + "]]"),

    ("## The Begwns Stone by Painscastle",
     "## Maen y Begwns ger Castell-paen"),
    ("The southernmost monument on this page is the Begwns standing stone, which Cadw calls ‘a fine standing stone’. It is a large, split block, about 1.2 metres high, 1.2 metres thick and 0.4 metres wide, standing below the summit of a knoll in disturbed upland pasture. Cadw dates it, probably, to the Bronze Age, c. 2300–800 BC.[[cite:" + _BG + "]]",
     "Yr heneb fwyaf deheuol ar y dudalen hon yw maen hir y Begwns, a elwir gan Cadw yn faen hir gwych. Bloc mawr hollt ydyw, tua 1.2 metr o uchder, 1.2 metr o drwch a 0.4 metr o led, yn sefyll islaw copa bryncyn mewn porfa ucheldir wedi’i haflonyddu. Mae Cadw yn ei ddyddio, yn ôl pob tebyg, i’r Oes Efydd, tua 2300–800 CC.[[cite:" + _BG + "]]"),
    ("The hill takes its name from the beacons. Lewis Davies wrote that ‘The heights between Painscastle and Glasbury are called Begwns or Beacons’, and that they ‘sufficiently indicate by their name the uses they were put to when beacon fires were the readiest method of raising the alarm in time of war’. Jonathan Williams described the same mountain, crossed by the turnpike road from Painscastle to Glasbury, as unenclosed and stretching ‘about five miles from east to west’, with ‘several points which command extensive views’; he added that no entrenchments or mounds had been found on it.[[cite:" + _DVS + "," + _WBG + "]]",
     "Mae’r bryn yn cymryd ei enw o’r goleufeydd. Ysgrifennodd Lewis Davies mai Begwns neu Beacons yw enw’r ucheldir rhwng Castell-paen a’r Clas-ar-Wy, a bod eu henw’n dangos yn ddigon eglur at beth y’u defnyddid pan oedd coelcerthi’n ffordd gyflymaf i godi’r larwm adeg rhyfel. Disgrifiodd Jonathan Williams yr un mynydd, a’r ffordd dyrpeg o Gastell-paen i’r Clas-ar-Wy yn ei groesi, fel tir heb ei gau yn ymestyn tua phum milltir o’r dwyrain i’r gorllewin, â sawl man sy’n rhoi golygfeydd eang; ychwanegodd na chafwyd arno unrhyw ffosydd na thwmpathau.[[cite:" + _DVS + "," + _WBG + "]]"),
    ("Painscastle is 1.1 miles to the north-east of the stone. Lewis wrote in 1834 that the castle stood on a steep hill ‘on which a strong rampart or military station had previously been constructed by the Welsh, called Caer yn Elvael, which name was, on the erection of the castle, changed for Pain’s Castle, or Elvael Castle’. In his day nothing of it was left ‘except the moat which surrounded the site’.[[cite:" + _LPC + "]]",
     "Mae Castell-paen 1.1 milltir i’r gogledd-ddwyrain o’r maen. Ysgrifennodd Lewis yn 1834 fod y castell yn sefyll ar fryn serth lle roedd y Cymry eisoes wedi codi rhagfur cryf neu orsaf filwrol, a elwid Caer yn Elfael, ac i’r enw gael ei newid, wrth godi’r castell, i Gastell Paen, neu Gastell Elfael. Yn ei ddydd ef nid oedd dim ar ôl ohono ond y ffos a amgylchynai’r safle.[[cite:" + _LPC + "]]"),
    ("North of the Begwns, the Six Stones circle lies 4.2 miles away near the source of the Glasnant, and the Cefn Wylfre circle, with a round barrow inside its ring of twelve stones, 3.9 miles to the north-north-west. Builth Castle is 7.7 miles to the west-north-west.[[cite:" + _SS + "," + _CW + "]]",
     "I’r gogledd o’r Begwns, mae cylch Six Stones 4.2 milltir i ffwrdd ger tarddiad y Glasnant, a chylch Cefn Wylfre, â chrug crwn y tu mewn i’w gylch o ddeuddeg maen, 3.9 milltir i’r gogledd-gogledd-orllewin. Mae Castell Llanfair-ym-Muallt 7.7 milltir i’r gorllewin-gogledd-orllewin.[[cite:" + _SS + "," + _CW + "]]"),

    ("## Meini Hirion of the Radnorshire Hills",
     "## Meini Hirion Bryniau Maesyfed"),
    ("The Cymraeg name for a standing stone is maen hir, a long stone, and in the plural meini hirion. Lewis Davies used the same words in 1912 when he wrote of Radnorshire: ‘Its barrows or mounds, round huts, menhirs (meini-hirion), cromlechs (cromlechau), stone circles, and camps are so numerous as to be quite a striking feature of the county.’[[cite:" + _MAEN + "," + _DVA + "]]",
     "Maen hir yw’r enw Cymraeg ar garreg ar ei sefyll, ac yn y lluosog meini hirion. Defnyddiodd Lewis Davies yr un geiriau yn 1912 wrth ysgrifennu am sir Faesyfed: mae ei chrugiau, ei chytiau crwn, ei meini hirion, ei chromlechau, ei chylchoedd cerrig a’i gwersylloedd mor niferus, meddai, nes eu bod yn nodwedd amlwg o’r sir.[[cite:" + _MAEN + "," + _DVA + "]]"),
    ("The six monuments on this page show that variety in stone alone. There are single blocks, as on the Begwns; a close group of three single stones with long slabs lying beside one, as on Broomy Hill; a row of three at Bryntwppa; and a row of five at Bryn y Maen. None of the stones is tall: the highest, on Broomy Hill, is 1.3 metres. Cadw dates every one of them, probably, to the Bronze Age, c. 2300–800 BC, the same age as the stone circles of Gelli Hill, the Fedw, Six Stones and Cefn Wylfre in the same hills.[[cite:" + _ALL + "," + _GH + "," + _FD + "," + _SS + "," + _CW + "]]",
     "Mae’r chwe heneb ar y dudalen hon yn dangos yr amrywiaeth honno mewn carreg yn unig. Ceir blociau unigol, fel ar y Begwns; grŵp clòs o dri maen unigol a slabiau hir yn gorwedd wrth ymyl un ohonynt, fel ar Broomy Hill; rhes o dri ym Mryntwppa; a rhes o bump ym Mryn y Maen. Nid oes yr un o’r meini’n dal: mae’r uchaf, ar Broomy Hill, yn 1.3 metr. Mae Cadw yn dyddio pob un ohonynt, yn ôl pob tebyg, i’r Oes Efydd, tua 2300–800 CC, yr un oes â chylchoedd cerrig Gelli Hill, y Fedw, Six Stones a Chefn Wylfre yn yr un bryniau.[[cite:" + _ALL + "," + _GH + "," + _FD + "," + _SS + "," + _CW + "]]"),
    ("Lewis Davies wrote of the county that it ‘remained Welsh in tongue and character until within a century ago’, and that ‘it can never be other than Cymric in character as long as its place-names survive, and its traditions of Llewelyn and Glyndwr linger in the land’. The names on this page bear him out: Bryn y Maen, Bryntwppa, Glascwm, Llandrindod, Maesyfed and Caer yn Elfael.[[cite:" + _DV8 + "," + _BY + "," + _BT + "," + _LPC + "]]",
     "Ysgrifennodd Lewis Davies am y sir iddi aros yn Gymreig ei hiaith a’i chymeriad hyd o fewn canrif, ac na all hi fyth fod yn ddim ond Cymreig ei chymeriad tra pery ei henwau lleoedd, a thra bo traddodiadau Llywelyn a Glyndŵr yn aros yn y tir. Mae’r enwau ar y dudalen hon yn profi ei eiriau: Bryn y Maen, Bryntwppa, Glasgwm, Llandrindod, Maesyfed a Chaer yn Elfael.[[cite:" + _DV8 + "," + _BY + "," + _BT + "," + _LPC + "]]"),

    ("## Six Monuments, One Country",
     "## Chwe Heneb, Un Wlad"),
    ("From Broomy Hill to the Begwns is a little over ten miles, and the six monuments between them belong to one country of hills, commons and sheep pasture. The people of the Bronze Age set up their stones on knolls and hillsides, in rows and alone. Long afterwards the Cymry (the Welsh) built their camp of Caer yn Elfael and kept Dewi’s bell at Glascwm, the Lord Rhys met Baldwin and Gerald at Radnor in 1188, and the parishes drove their cattle and sheep onto Radnor Forest, while Lewis, Williams and Davies wrote down what the parishes held. Cadw now protects the stones by law, and each still stands or lies where Cadw recorded it, on Broomy Hill, at Bryn y Maen, at Bryntwppa and on the Begwns, as part of the long story of Radnorshire and of Wales.[[cite:" + _ALL + "," + _LPC + "," + _GE + "," + _WNR + "," + _WFR + "]]",
     "O Broomy Hill i’r Begwns mae ychydig dros ddeng milltir, ac mae’r chwe heneb rhyngddynt yn perthyn i un wlad o fryniau, comins a phorfa defaid. Gosododd pobl yr Oes Efydd eu meini ar fryncynnau a llethrau, mewn rhesi ac ar eu pennau eu hunain. Ymhell wedi hynny cododd y Cymry eu caer, Caer yn Elfael, a chadw cloch Dewi yng Nglasgwm, cyfarfu’r Arglwydd Rhys â Baldwin a Gerallt ym Maesyfed yn 1188, a gyrrodd y plwyfi eu gwartheg a’u defaid i Fforest Clud, tra cofnododd Lewis, Williams a Davies yr hyn a oedd yn y plwyfi. Mae Cadw yn awr yn gwarchod y meini drwy’r gyfraith, ac mae pob un yn dal i sefyll neu orwedd lle cofnododd Cadw ef, ar Broomy Hill, ym Mryn y Maen, ym Mryntwppa ac ar y Begwns, yn rhan o hanes hir sir Faesyfed a Chymru.[[cite:" + _ALL + "," + _LPC + "," + _GE + "," + _WNR + "," + _WFR + "]]"),

    ("-> town-llandrindod-wells.html | Llandrindod Wells",
     "-> town-llandrindod-wells.html | Llandrindod"),
    ("-> place-four-stones-of-old-radnor-and-the-stones-of-the-wye.html | The Four Stones of Old Radnor and the Stones of the Wye",
     "-> place-four-stones-of-old-radnor-and-the-stones-of-the-wye.html | Pedwar Maen Pencraig a Meini Gwy"),
    ("-> place-court-stones-and-the-standing-stones-of-glascwm.html | The Court Stones and the Standing Stones of Glascwm",
     "-> place-court-stones-and-the-standing-stones-of-glascwm.html | Meini Court a Meini Hirion Glasgwm"),
    ("-> place-cefnllys-castle.html | Cefnllys Castle",
     "-> place-cefnllys-castle.html | Castell Cefn-llys"),
    ("-> place-castell-collen.html | Castell Collen Roman Fort",
     "-> place-castell-collen.html | Caer Rufeinig Castell Collen"),
    ("-> place-stone-circles-of-radnor-and-builth.html | The Stone Circles of Radnorshire and Builth",
     "-> place-stone-circles-of-radnor-and-builth.html | Cylchoedd Cerrig Maesyfed a Buellt"),
    ("-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, the Fedw and Y Capel Stone Circles",
     "-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, y Fedw ac Y Capel: Cylchoedd Cerrig Glasgwm a Dwyriw"),
    ("-> story-tomen-castle-radnor-forest.html | Tomen Castle and the Moated Mounds of Radnor Forest",
     "-> story-tomen-castle-radnor-forest.html | Castell Tomen a Thomenni Fforest Clud"),
    ("-> story-radnor-forest-churches.html | The Churches Round Radnor Forest",
     "-> story-radnor-forest-churches.html | Eglwysi Fforest Clud"),
    ("-> place-colwyn-castle.html | Colwyn Castle",
     "-> place-colwyn-castle.html | Castell Colwyn"),
    ("-> place-painscastle-castle.html | Painscastle",
     "-> place-painscastle-castle.html | Castell Paen"),
    ("-> place-cantref-elfael.html | The Cantref of Elfael",
     "-> place-cantref-elfael.html | Cantref Elfael"),
    ("-> place-cantref-maelienydd.html | The Cantref of Maelienydd",
     "-> place-cantref-maelienydd.html | Cantref Maelienydd"),
    ("-> place-builth-castle.html | Builth Castle",
     "-> place-builth-castle.html | Castell Llanfair-ym-Muallt"),
    ("-> story-saints-bells.html | The Hand-Bells of the Welsh Saints",
     "-> story-saints-bells.html | Clychau Llaw Saint Cymru"),
    ("-> story-radnorshire-cymraeg.html | When Radnorshire Spoke Cymraeg",
     "-> story-radnorshire-cymraeg.html | Pan Siaradai Maesyfed Gymraeg"),
    ("-> story-radnorshire-bronze-tools.html | Radnorshire’s Bronze Tools and Weapons",
     "-> story-radnorshire-bronze-tools.html | Offer ac Arfau Efydd Sir Faesyfed"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-llandrindod-glascwm-and-radnor-forest", "Standing Stones of Llandrindod, Glascwm and Radnor Forest", "Meini Hirion Llandrindod, Glasgwm a Fforest Clud", "ancient", 52.22616, -3.36063,
     "Bronze Age", "stone", "",
     "Six Bronze Age standing-stone sites of old Radnorshire: three stones on Broomy Hill by Llandrindod Wells, the stone rows of Bryn y Maen in New Radnor community and Bryntwppa in Glascwm, and the Begwns stone by Painscastle.",
     "Chwe safle meini hirion o’r Oes Efydd yn hen sir Faesyfed: tri maen ar Broomy Hill ger Llandrindod, rhesi meini Bryn y Maen yng nghymuned Maesyfed a Bryntwppa yng Nglasgwm, a maen y Begwns ger Castell-paen."),
]

PHOTOS = {
 'standing-stones-of-llandrindod-glascwm-and-radnor-forest': ('Standing stone - geograph.org.uk - 752645.jpg', 'The Broomy Hill standing stone above Llandrindod Wells', 'Maen hir Broomy Hill uwchben Llandrindod', 'toby everard, CC BY-SA 2.0'),
}
