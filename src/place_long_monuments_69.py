"""The fuller place pages, monuments of Wales, batch 32, part 69 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled monuments of north Ceredigion: Buwch a'r Llo
Standing Stones, Trefeurig (CD231); Garn Lwyd Round Cairn and Standing Stone, Blaenrheidol (CD256); the Standing Stone
c. 500m South-West of Llyn Pendam, Trefeurig, also known as Garrig Hir (CD230); the Standing Stones c. 600m North-East
of Cwmdarren, Trefeurig, also known as Garrig yr Wyn (CD229); and the Standing Stone c. 280m East of Tygwyn,
Ceulanamaesmawr (CD236). Page id "buwch-ar-llo-and-the-standing-stones-of-north-ceredigion", pinned at Buwch a'r Llo.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night32.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Trevirig', 'Melindwr' and
'Llanbadarn-Vawr' (the mines, Sir Hugh Myddelton, Mr Bushel's mint, the Cwm Symlog and Darrenvach mines in 1831,
Broginin); Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (London, 1808), introduction pp.
ccxx (Thomas Bushell's pamphlets and letter), ccxxxiv-ccxxxv (Cwmsymlog and Daren Vawr), and pp. 35-36 (the Clarach).
Reused keys: m54-lewis-ceulan (Ceulan and Talybont), m54-meyrick-rheidol (the Rheidol, Hir nant, Pont Erwyd),
m54-meyrick-taliesin (the miners' chapel on Cwmsymlog hill), m54-cadw-hirnant and m54-cadw-moelyllyn (the two stone
circles told on their own page), g02-dwb-dafydd (Brogynin), m16-gpc-maen, m35-gpc-hir, m09-gpc-carreg, m26-gpc-carn
and m18-gpc-llwyd (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date; Cadw's own glosses of the names (the cow and calf, the tall stone,
the stones of the lamb) are given as Cadw's; no alignment, purpose, dig or find is claimed, since none is in the five
records; Lewis's birth year for Dafydd ap Gwilym is left out (the site follows the Dictionary of Welsh Biography);
Bushell's words are given as Meyrick reports them; the farm name Cwmdarren and the old Darren mines are set side by
side as names only, never as one place.
Distances from lat/lon (Cadw: Buwch a'r Llo 52.43306,-3.88074; Garn Lwyd 52.43400,-3.83679; Garrig Hir 52.43425,
-3.90821; Garrig yr Wyn 52.43526,-3.93460; Tygwyn 52.47160,-3.93309; site places: Hirnant circle 52.43864,-3.83563;
Moel y Llyn circle 52.50275,-3.91534; Llywernog 52.4097,-3.8617; Nant-y-moch 52.4600,-3.8338; Aberystwyth Castle
52.4133,-4.0895; Llanbadarn Fawr 52.408,-4.065; Castell Gwallter 52.46154,-4.02965): Buwch a'r Llo to Garn Lwyd 1.9
miles E (88), to Garrig Hir 1.2 W (274), to Garrig yr Wyn 2.3 W (274), to Tygwyn 3.5 NW (320), to the Hirnant circle
1.9 ENE (79), to Llywernog 1.8 SSE (154), to Nant-y-moch 2.7 NE (47), to Aberystwyth Castle 8.9 W (261); Garn Lwyd to
the Hirnant circle 0.3 N (9), to Nant-y-moch 1.8 N (4); Garrig Hir to Garrig yr Wyn 1.1 W (274), to Llywernog 2.6 SE
(131); Garrig yr Wyn to Llanbadarn Fawr 5.8 WSW (251), to Aberystwyth Castle 6.7 WSW (257); Tygwyn to the Moel y Llyn
circle 2.3 NNE (19), to Castell Gwallter 4.1 W (260), to Garrig yr Wyn 2.5 S (181).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m69-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWT = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_MEYBY = ("Samuel Rush Meyrick (scan on the Internet Archive)", "Samuel Rush Meyrick (sgan ar yr Internet Archive)")
_MEYT = "Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (London, 1808)"

_BL = "m69-cadw-buwch"
_GL = "m69-cadw-garnlwyd"
_GH = "m69-cadw-garrighir"
_GW = "m69-cadw-garrigyrwyn"
_TG = "m69-cadw-tygwyn"
_LT = "m69-lewis-trevirig"
_LM = "m69-lewis-melindwr"
_LL = "m69-lewis-llanbadarn"
_MBU = "m69-meyrick-bushell"
_MCW = "m69-meyrick-cwmsymlog"
_MCL = "m69-meyrick-clarach"
_LC = "m54-lewis-ceulan"
_MR = "m54-meyrick-rheidol"
_MT = "m54-meyrick-taliesin"
_HI = "m54-cadw-hirnant"
_MY = "m54-cadw-moelyllyn"
_DG = "g02-dwb-dafydd"
_GMA = "m16-gpc-maen"
_GHI = "m35-gpc-hir"
_GCA = "m09-gpc-carreg"
_GCN = "m26-gpc-carn"
_GLW = "m18-gpc-llwyd"
_ALL = _BL + "," + _GL + "," + _GH + "," + _GW + "," + _TG
_TRE = _BL + "," + _GH + "," + _GW


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BL] = src(
    "Cadw: CD231", "Cadw: CD231", "Buwch a’r Llo Standing Stones, Trefeurig, scheduled monument CD231", *_CADW,
    "Cadw’s description: the remains of three earthfast standing stones probably dating to the Bronze Age (c. 2300–800 BC), on the floor of a col between Mynydd March to the N and Llechwedd Gwinau to the S. A standing stone pair (Item A), known as Buwch a’r Llo (the cow and calf), at NGR SN 72283 83347: the pair lie 2.3 m apart and are aligned ENE–WSW. The W stone is aligned NE–SW and measures 1.8 m in height, 1.6 m in length and 1.2 m in width; the E stone is aligned NE–SW and measures 1.1 m in height, 0.8 m in length and 0.7 m in width. A solitary standing stone (Item B) c. 100 m to the W at NGR SN 72178 83332, aligned NE–SW, 0.9 m in height, 1.1 m in length and 0.67 m in width; it is split vertically on its S side.",
    "Disgrifiad Cadw: gweddillion tri maen hir wedi’u sylfaenu yn y ddaear, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar lawr bwlch rhwng Mynydd March i’r gogledd a Llechwedd Gwinau i’r de. Pâr o feini hirion (Eitem A), a elwir Buwch a’r Llo, yn NGR SN 72283 83347: mae’r ddau 2.3 m oddi wrth ei gilydd mewn llinell ADG–GDG. Mae’r maen gorllewinol yn gorwedd GDd–DO ac yn 1.8 m o uchder, 1.6 m o hyd ac 1.2 m o led; mae’r maen dwyreiniol yn gorwedd GDd–DO ac yn 1.1 m o uchder, 0.8 m o hyd a 0.7 m o led. Maen hir unigol (Eitem B) tua 100 m i’r gorllewin yn NGR SN 72178 83332, yn gorwedd GDd–DO, 0.9 m o uchder, 1.1 m o hyd a 0.67 m o led; mae wedi hollti’n fertigol ar ei ochr ddeheuol.",
    url=_AM + "128360-buwch-ar-llo-standing-stones-trefeurig")
CITES[_GL] = src(
    "Cadw: CD256", "Cadw: CD256", "Garn Lwyd Round Cairn and Standing Stone, Blaenrheidol, scheduled monument CD256", *_CADW,
    "Cadw’s description: the remains of a burial cairn and a standing stone, which probably date to the Bronze Age (c. 2300–800 BC), in rough pasture on a moderate W-facing slope overlooking the Afon Rheidol. The cairn (Item A) is circular on plan, c. 20 m in diameter and a maximum of 0.8 m high. The standing stone (Item B) is c. 20 m to the SE and measures 0.5 m in height, 0.35 m in width and 0.25 m in thickness; it is earthfast and aligned N–S.",
    "Disgrifiad Cadw: gweddillion carnedd gladdu a maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn porfa arw ar lethr cymedrol sy’n wynebu’r gorllewin uwchben Afon Rheidol. Mae’r garnedd (Eitem A) yn grwn ar gynllun, tua 20 m ar draws ac 0.8 m o uchder ar y mwyaf. Mae’r maen hir (Eitem B) tua 20 m i’r de-ddwyrain ac yn 0.5 m o uchder, 0.35 m o led a 0.25 m o drwch; mae wedi’i sylfaenu yn y ddaear ac yn gorwedd o’r gogledd i’r de.",
    url=_AM + "129714-garn-lwyd-round-cairn-standing-stone-blaenrheidol")
CITES[_GH] = src(
    "Cadw: CD230", "Cadw: CD230", "Standing Stone c. 500m South-West of Llyn Pendam, Trefeurig, scheduled monument CD230", *_CADW,
    "Cadw’s description: the monument, also known as Garrig Hir (the tall stone), comprises the remains of an earthfast prehistoric standing stone, probably dating to the Bronze Age (c. 2300–800 BC), on a W-facing slope in a small enclosed field to the W of Pant y Garrig Hir farmhouse. It is diamond-shaped in cross-section and rises to a sharp point; it is aligned E–W and leans heavily to the SW. It measures 2.1 m in recumbent length and 1.5 m in height; the base measures c. 1 m in width (E–W) and 0.45 m in depth (N–S). A packing stone is visible on the E side of the stone.",
    "Disgrifiad Cadw: mae’r heneb, a elwir hefyd yn Garrig Hir, yn cynnwys gweddillion maen hir cynhanesyddol wedi’i sylfaenu yn y ddaear, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar lethr sy’n wynebu’r gorllewin mewn cae bach caeedig i’r gorllewin o ffermdy Pant y Garrig Hir. Mae ar ffurf diemwnt mewn trawstoriad ac yn codi i bwynt miniog; mae’n gorwedd o’r dwyrain i’r gorllewin ac yn gwyro’n drwm tua’r de-orllewin. Mae’n 2.1 m o hyd ar ei orwedd ac 1.5 m o uchder; mae’r bôn tua 1 m o led (D–Gn) a 0.45 m o ddyfnder (G–De). Mae maen cynnal i’w weld ar ochr ddwyreiniol y maen.",
    url=_AM + "131626-standing-stone-c-500m-south-west-of-llyn-pendam-trefeurig")
CITES[_GW] = src(
    "Cadw: CD229", "Cadw: CD229", "Standing Stones c. 600m North-East of Cwmdarren, Trefeurig, scheduled monument CD229", *_CADW,
    "Cadw’s description: the monument, also known as Garrig yr Wyn (the stones of the lamb), comprises the remains of two earthfast prehistoric standing stones, probably dating to the Bronze Age (c. 2300–800 BC). Each stands on a natural rocky outcrop on the NW-facing slopes of Banc Cwmerfyn overlooking the Nant Silo valley. Item A, the westernmost stone, measures 0.9 m in height, 0.7 m in length and 0.22 m in width; it is rectangular in cross-section, tapers to a broad point and leans slightly to the NW. Item B, upslope and c. 100 m to the E, measures 1.13 m in height, 0.55 m in length and 0.14 m in width; its parallel sides rise to a blunt point.",
    "Disgrifiad Cadw: mae’r heneb, a elwir hefyd yn Garrig yr Wyn, yn cynnwys gweddillion dau faen hir cynhanesyddol wedi’u sylfaenu yn y ddaear, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif pob un ar frigiad naturiol o graig ar lethrau Banc Cwmerfyn sy’n wynebu’r gogledd-orllewin uwchben dyffryn Nant Silo. Mae Eitem A, y maen mwyaf gorllewinol, yn 0.9 m o uchder, 0.7 m o hyd a 0.22 m o led; mae’n betryal mewn trawstoriad, yn meinhau i bwynt llydan ac yn gwyro ychydig tua’r gogledd-orllewin. Mae Eitem B, i fyny’r llethr a thua 100 m i’r dwyrain, yn 1.13 m o uchder, 0.55 m o hyd a 0.14 m o led; mae ei ochrau cyfochrog yn codi i bwynt pŵl.",
    url=_AM + "131650-standing-stones-c600m-north-east-of-cwmdarren-trefeurig")
CITES[_TG] = src(
    "Cadw: CD236", "Cadw: CD236", "Standing Stone c. 280m East of Tygwyn, Ceulanamaesmawr, scheduled monument CD236", *_CADW,
    "Cadw’s description: a standing stone, probably dating to the Bronze Age (c. 2300–800 BC), at the bottom of a gentle valley slope overlooking the Afon Cwmere to the SSW. It measures 1.68 m in height, 0.7 m in length and 0.6 m in width, and is oriented NE–SW. It tapers to a blunt point and is rectangular in cross-section at the base.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar waelod llethr dyffryn graddol uwchben Afon Cwmere i’r de-de-orllewin. Mae’n 1.68 m o uchder, 0.7 m o hyd a 0.6 m o led, ac yn gorwedd GDd–DO. Mae’n meinhau i bwynt pŵl ac yn betryal mewn trawstoriad wrth ei fôn.",
    url=_AM + "131628-standing-stone-c280m-east-of-tygwyn-ceulanamaesmawr")
CITES[_LT] = src(
    "Lewis, 1834, ‘Trevirig’", "Lewis, 1834, ‘Trevirig’", _LEWT + ", ‘Trevirig’", *_LEWBY,
    "‘TREVIRIG (TREV-VEIRIG), a township in that part of the parish of Llanbadarn-Vawr which is in the lower division of the hundred of Geneu’r-Glyn, county of Cardigan, South Wales, containing 496 inhabitants. It is situated contiguous to the valley of the Rheidiol.’",
    "Trefeurig: trefgordd yn y rhan o blwyf Llanbadarn Fawr sydd yn rhan isaf cwmwd Genau’r Glyn, Sir Aberteifi, â 496 o drigolion. Saif ger dyffryn Rheidol.",
    url=_IA + "topographicaldic12lewi")
CITES[_LM] = src(
    "Lewis, 1834, ‘Melindwr’", "Lewis, 1834, ‘Melindwr’", _LEWT + ", ‘Melindwr’", *_LEWBY,
    "‘MELINDWR (MELIN-DWR), a township in that part of the parish of Llanbadarn-Vawr which is in the lower division of the hundred of Geneu ’r Glyn, county of Cardigan, South Wales, containing 555 inhabitants’. ‘The situation of this township in the vale of the Rheidol is extremely picturesque, more especially at Pont y Pren, where the dark rocks rise on one side nearly four hundred feet above the bed of that river.’ A mountain stream forms a fine cascade and turns a small mill, reached by ‘a rude bridge composed of the trunk of a tree. This district is well wooded, and there are some lead mines.’",
    "Melindwr: trefgordd yn y rhan o blwyf Llanbadarn Fawr sydd yn rhan isaf cwmwd Genau’r Glyn, Sir Aberteifi, â 555 o drigolion. Mae safle’r drefgordd yn nyffryn Rheidol yn hardd iawn, yn enwedig ym Mhont-y-pren, lle mae’r creigiau tywyll yn codi ar un ochr bron i bedwar can troedfedd uwchben gwely’r afon. Mae nant fynydd yn ffurfio rhaeadr braf ac yn troi melin fach, a gyrhaeddir dros bont arw o foncyff coeden. Mae’r ardal yn goediog, ac mae yno rai gweithfeydd plwm.",
    url=_IA + "topographicaldic12lewi")
CITES[_LL] = src(
    "Lewis, 1834, ‘Llanbadarn-Vawr’", "Lewis, 1834, ‘Llanbadarn-Vawr’", _LEWT + ", ‘Llanbadarn-Vawr’", *_LEWBY,
    "The parish includes the hamlets of ‘Cwmrheidol, Elerch, Isa yn Dre’, Ucha yn Dre’, Isa yn Vainor, Ucha yn Vainor, Melindwr, Parcel-Canol, and Trevirig’ and others, 9,824 inhabitants. It ‘is intersected by the rivers Ystwith and Rheidol, and comprehends a district distinguished for the abundance of its mineral wealth.’ ‘The principal mineral produce is lead-ore: from the mines, which were formerly worked upon a very extensive scale, Sir Hugh Myddelton chiefly derived the princely revenue which he patriotically expended, in the reign of James I., in supplying the metropolis with water by means of the New River. After this period the mines were continued in successful operation by Mr. Bushel, who, in the reign of Charles I., obtained from that monarch the privilege of establishing a mint in the castle of Aberystwith’. ‘The Cwm Symlog and Darrenvach mines, which are situated on the estate of Pryse Pryse, Esq.’: in 1831 they raised eighty tons of ore, ‘producing about sixty tons of fine lead, containing in every ton thirty-four ounces of pure silver.’ ‘Davydd ab Gwilym, an eminent Welsh poet, was born at Broginin, in this parish’.",
    "Mae’r plwyf yn cynnwys pentrefannau Cwmrheidol, Elerch, Isa’r Dre, Ucha’r Dre, Isa’r Faenor, Ucha’r Faenor, Melindwr, Parsel Canol a Threfeurig ac eraill, â 9,824 o drigolion. Mae afonydd Ystwyth a Rheidol yn ei groesi, ac mae’n cynnwys ardal sy’n nodedig am gyfoeth ei mwynau. Mwyn plwm yw’r prif fwyn: o’r gweithfeydd, a weithiwyd unwaith ar raddfa eang iawn, y cafodd Syr Hugh Myddelton y rhan fwyaf o’r incwm tywysogaidd a wariodd, yn nheyrnasiad Iago I, ar gyflenwi dŵr i’r brifddinas trwy’r New River. Wedi hynny parhaodd y gweithfeydd yn llwyddiannus dan Mr Bushel, a gafodd gan Siarl I yr hawl i sefydlu bathdy yng nghastell Aberystwyth. Mae gweithfeydd Cwmsymlog a’r Darren Fach ar stad Pryse Pryse: yn 1831 codwyd wyth deg tunnell o fwyn ohonynt, a roddodd tua thrigain tunnell o blwm coeth, â thri deg pedair owns o arian pur ym mhob tunnell. Ganwyd Dafydd ap Gwilym, bardd Cymraeg enwog, ym Mrogynin yn y plwyf hwn, meddai Lewis.",
    url=_IA + "topographicaldic12lewi")
CITES[_MBU] = src(
    "Meyrick, Cardigan (1808), p. ccxx: Thomas Bushell", "Meyrick, Ceredigion (1808), t. ccxx: Thomas Bushell",
    _MEYT + ", introduction, p. ccxx", *_MEYBY,
    "Of Bushell’s pamphlet of 1649: In it, Meyrick wrote, Bushell ‘tells us’ that in the mountains of Broomflyd, Talybont, Goginan, ‘Cwn-erven and Daran, there were great quantities of silver and lead. And that he bought these mines, which had been granted to Lady Middleton by King James’. In a letter to Charles, Prince of Wales, Bushell wrote that he hoped ‘to make these British hills as in scituation, so in esteeme too, resemble the West Indies, or at least wise those renowned mines of Saxony.’",
    "Am bamffled Bushell yn 1649: dywed wrthym fod llawer iawn o arian a phlwm ym mynyddoedd Broomflyd, Tal-y-bont, Goginan, Cwmerfyn a’r Darren, a’i fod wedi prynu’r gweithfeydd hyn, a roddwyd i’r Fonesig Myddelton gan y Brenin Iago. Mewn llythyr at Siarl, Tywysog Cymru, ysgrifennodd Bushell ei fod yn gobeithio gwneud i’r bryniau Prydeinig hyn, o ran bri yn ogystal â safle, ymdebygu i India’r Gorllewin, neu o leiaf i fwyngloddiau enwog Sacsoni.",
    url=_IA + "b22008913")
CITES[_MCW] = src(
    "Meyrick, Cardigan (1808), pp. ccxxxiv–ccxxxv: Cwmsymlog", "Meyrick, Ceredigion (1808), tt. ccxxxiv–ccxxxv: Cwmsymlog",
    _MEYT + ", introduction, pp. ccxxxiv–ccxxxv: the silver mines", *_MEYBY,
    "‘Cwmsymlog, consists of silver ore, lead ore, and quartz. Forty ounces of silver are generally extracted from every ton of lead’; ‘This was the work which enabled Sir Hugh Middleton to undertake the New River from Ware to London. From 1750 to 1770, it was constantly worked’. ‘Daren Vawr produces silver and lead ore, and quartz’; ‘It was in its prime from 1720 to 1740.’",
    "Mae Cwmsymlog yn fwyn arian, mwyn plwm a chwarts; ceir deugain owns o arian fel arfer o bob tunnell o blwm. Dyma’r gwaith a alluogodd Syr Hugh Myddelton i ymgymryd â’r New River o Ware i Lundain; o 1750 i 1770 fe’i gweithiwyd yn gyson. Mae’r Darren Fawr yn rhoi mwyn arian a phlwm a chwarts; roedd yn ei hanterth o 1720 i 1740.",
    url=_IA + "b22008913")
CITES[_MCL] = src(
    "Meyrick, Cardigan (1808), pp. 35–36: the Clarach", "Meyrick, Ceredigion (1808), tt. 35–36: Clarach",
    _MEYT + ", pp. 35–36: the river Clarach", *_MEYBY,
    "‘The next river is the Clarach, which rises in Cwmsymlog, and after flowing a little more than two miles, is increased by another stream about the same length running down Cwm Ervin, on which is a mill called Melinhen.’ The Clarach flows ‘in a direct line from the east to the west’, down ‘a valley called Dyfryn y Pen rhyn coch’, towards Gogerthan, ‘the seat of Pryse Pryse’, and ‘then empties itself into the main ocean.’",
    "Yr afon nesaf yw Clarach, sy’n tarddu yng Nghwmsymlog, ac wedi llifo ychydig dros ddwy filltir caiff ei chwyddo gan nant arall o’r un hyd sy’n rhedeg i lawr Cwm Erfyn, a melin arni o’r enw Melin-hen. Mae Clarach yn llifo mewn llinell union o’r dwyrain i’r gorllewin, i lawr dyffryn a elwir Dyffryn Penrhyn-coch, tua Gogerddan, cartref Pryse Pryse, ac yna’n arllwys i’r môr mawr.",
    url=_IA + "b22008913")


LONG["buwch-ar-llo-and-the-standing-stones-of-north-ceredigion"] = _page([
    ("The hills east of Aberystwyth, between the Rheidol and the Clarach, keep five scheduled monuments of the Bronze Age that this page tells together. In a high col stands the pair called Buwch a’r Llo, the cow and calf, with a third stone to the west of them. Above the Rheidol a cairn and a small stone stand at Garn Lwyd. Near Llyn Pendam leans the stone called Garrig Hir, the tall stone. On Banc Cwmerfyn two thin slabs make Garrig yr Wyn, the stones of the lamb. And at Tygwyn, above the Afon Cwmere near Talybont, stands a fifth stone alone.[[cite:" + _ALL + "]]",
     "Mae’r bryniau i’r dwyrain o Aberystwyth, rhwng Rheidol a Chlarach, yn cadw pum heneb gofrestredig o’r Oes Efydd a adroddir gyda’i gilydd ar y dudalen hon. Mewn bwlch uchel saif y pâr a elwir Buwch a’r Llo, a thrydydd maen i’r gorllewin ohonynt. Uwchben Rheidol saif carnedd a maen bach yn y Garn Lwyd. Ger Llyn Pendam mae’r maen a elwir Garrig Hir yn gwyro. Ar Fanc Cwmerfyn mae dau faen tenau yn ffurfio Garrig yr Wyn. Ac yn Nhygwyn, uwchben Afon Cwmere ger Tal-y-bont, saif pumed maen ar ei ben ei hun.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so their story is told here with the country round them: the old townships of Trefeurig and Melindwr that Samuel Lewis described in 1834, the silver and lead mines of Cwmsymlog and the Darren that Samuel Rush Meyrick listed in 1808, the river Clarach and the vale of Penrhyncoch, and the Rheidol below.[[cite:" + _ALL + "," + _LT + "," + _LM + "," + _MCW + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: hen drefgorddau Trefeurig a Melindwr a ddisgrifiodd Samuel Lewis yn 1834, gweithfeydd arian a phlwm Cwmsymlog a’r Darren a restrodd Samuel Rush Meyrick yn 1808, afon Clarach a dyffryn Penrhyn-coch, a Rheidol islaw.[[cite:" + _ALL + "," + _LT + "," + _LM + "," + _MCW + "]]"),
    ("|| Kind | Standing stones, single and in pairs, and a round cairn with a standing stone[[cite:" + _ALL + "]]",
     "|| Math | Meini hirion, yn unigol ac yn barau, a charnedd gron â maen hir[[cite:" + _ALL + "]]"),
    ("|| Monuments | Buwch a’r Llo Standing Stones, Trefeurig (CD231); Garn Lwyd Round Cairn and Standing Stone, Blaenrheidol (CD256); Garrig Hir, the Standing Stone c. 500m South-West of Llyn Pendam, Trefeurig (CD230); Garrig yr Wyn, the Standing Stones c. 600m North-East of Cwmdarren, Trefeurig (CD229); Standing Stone c. 280m East of Tygwyn, Ceulanamaesmawr (CD236)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Buwch a’r Llo, Trefeurig (CD231); Carnedd Gron a Maen Hir y Garn Lwyd, Blaenrheidol (CD256); Garrig Hir, y Maen Hir tua 500m i’r De-orllewin o Lyn Pendam, Trefeurig (CD230); Garrig yr Wyn, y Meini Hirion tua 600m i’r Gogledd-ddwyrain o Gwmdarren, Trefeurig (CD229); Maen Hir tua 280m i’r Dwyrain o Dygwyn, Ceulan-a-Maesmawr (CD236)[[cite:" + _ALL + "]]"),
    ("|| Where | North Ceredigion, east and north-east of Aberystwyth: Trefeurig, Blaenrheidol and Ceulanamaesmawr[[cite:" + _ALL + "]]",
     "|| Ble | Gogledd Ceredigion, i’r dwyrain a’r gogledd-ddwyrain o Aberystwyth: Trefeurig, Blaenrheidol a Cheulan-a-Maesmawr[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | The west stone of Buwch a’r Llo, 1.8 metres high[[cite:" + _BL + "]]",
     "|| Talaf | Maen gorllewinol Buwch a’r Llo, 1.8 metr o uchder[[cite:" + _BL + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Samuel Rush Meyrick (1808); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MCW + "," + _LL + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Samuel Rush Meyrick (1808); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MCW + "," + _LL + "]]"),

    ("## Where Are Buwch a’r Llo and the Standing Stones of North Ceredigion?",
     "## Ble Mae Buwch a’r Llo a Meini Hirion Gogledd Ceredigion?"),
    ("Buwch a’r Llo, the pin of this page, stands 8.9 miles east of Aberystwyth Castle, in the upland between the Rheidol and the Clarach. Cadw places it ‘on the floor of a col between Mynydd March to the N and Llechwedd Gwinau to the S’: a saddle of low ground between two hills. The Llywernog silver-lead mine is 1.8 miles to the south-south-east, and Nant-y-moch is 2.7 miles to the north-east.[[cite:" + _BL + "]]",
     "Saif Buwch a’r Llo, pin y dudalen hon, 8.9 milltir i’r dwyrain o Gastell Aberystwyth, yn yr ucheldir rhwng Rheidol a Chlarach. Mae Cadw yn ei gosod ar lawr bwlch rhwng Mynydd March i’r gogledd a Llechwedd Gwinau i’r de: cyfrwy o dir isel rhwng dau fryn. Mae mwynfa arian a phlwm Llywernog 1.8 milltir i’r de-de-ddwyrain, ac mae Nant-y-moch 2.7 milltir i’r gogledd-ddwyrain.[[cite:" + _BL + "]]"),
    ("The other four lie east, west and north of the pair. Garn Lwyd is 1.9 miles to the east, on the slope above the Rheidol. Garrig Hir, near Llyn Pendam, is 1.2 miles to the west, and Garrig yr Wyn on Banc Cwmerfyn is 2.3 miles to the west, a further 1.1 miles beyond Garrig Hir. The Tygwyn stone is the farthest, 3.5 miles to the north-west, in the community of Ceulanamaesmawr near Talybont. Garn Lwyd is the east-most of the five, Garrig yr Wyn the west-most, and Tygwyn the north-most.[[cite:" + _ALL + "]]",
     "Mae’r pedair arall i’r dwyrain, i’r gorllewin ac i’r gogledd o’r pâr. Mae’r Garn Lwyd 1.9 milltir i’r dwyrain, ar y llethr uwchben Rheidol. Mae Garrig Hir, ger Llyn Pendam, 1.2 milltir i’r gorllewin, ac mae Garrig yr Wyn ar Fanc Cwmerfyn 2.3 milltir i’r gorllewin, 1.1 milltir arall y tu hwnt i Garrig Hir. Maen Tygwyn yw’r pellaf, 3.5 milltir i’r gogledd-orllewin, yng nghymuned Ceulan-a-Maesmawr ger Tal-y-bont. Y Garn Lwyd yw’r fwyaf dwyreiniol o’r pump, Garrig yr Wyn y fwyaf gorllewinol, a Thygwyn y fwyaf gogleddol.[[cite:" + _ALL + "]]"),
    ("Three of the five, Buwch a’r Llo, Garrig Hir and Garrig yr Wyn, are listed by Cadw under Trefeurig. Garn Lwyd is listed under Blaenrheidol, and the Tygwyn stone under Ceulanamaesmawr.[[cite:" + _ALL + "]]",
     "Mae tair o’r pump, Buwch a’r Llo, Garrig Hir a Garrig yr Wyn, wedi’u rhestru gan Cadw dan Drefeurig. Mae’r Garn Lwyd wedi’i rhestru dan Flaenrheidol, a maen Tygwyn dan Geulan-a-Maesmawr.[[cite:" + _ALL + "]]"),

    ("## What Is Buwch a’r Llo?",
     "## Beth Yw Buwch a’r Llo?"),
    ("Cadw records ‘the remains of three earthfast standing stones probably dating to the Bronze Age’. Two of them make a pair, and it is the pair that carries the name: ‘A standing stone pair (Item A), known as Buwch a’r Llo (the cow and calf)’. The two stones lie 2.3 metres apart, on a line running east-north-east to west-south-west.[[cite:" + _BL + "]]",
     "Mae Cadw yn cofnodi gweddillion tri maen hir wedi’u sylfaenu yn y ddaear, o’r Oes Efydd yn ôl pob tebyg. Mae dau ohonynt yn ffurfio pâr, a’r pâr sy’n dwyn yr enw: pâr o feini hirion, Eitem A, a elwir Buwch a’r Llo. Mae’r ddau faen 2.3 metr oddi wrth ei gilydd, ar linell sy’n rhedeg o’r dwyrain-gogledd-ddwyrain i’r gorllewin-de-orllewin.[[cite:" + _BL + "]]"),
    ("The west stone is the larger. It measures 1.8 metres high, 1.6 metres long and 1.2 metres wide: a broad, heavy block. The east stone measures 1.1 metres high, 0.8 metres long and 0.7 metres wide. Each of the two is set with its long side running north-east to south-west. Side by side they make a great stone and a smaller stone beside it, and Cadw gives the name in Cymraeg (Welsh) and in English together: the cow and the calf.[[cite:" + _BL + "]]",
     "Y maen gorllewinol yw’r mwyaf. Mae’n 1.8 metr o uchder, 1.6 metr o hyd ac 1.2 metr o led: bloc llydan, trwm. Mae’r maen dwyreiniol yn 1.1 metr o uchder, 0.8 metr o hyd a 0.7 metr o led. Mae ochr hir pob un o’r ddau yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Ochr yn ochr maent yn faen mawr a maen llai wrth ei ymyl, ac mae Cadw yn rhoi’r enw yn Gymraeg ac yn Saesneg gyda’i gilydd: y fuwch a’r llo.[[cite:" + _BL + "]]"),
    ("The west stone of Buwch a’r Llo is the tallest of all the stones on this page, at 1.8 metres. The Tygwyn stone comes next at 1.68 metres, and Garrig Hir, which leans heavily, stands 1.5 metres high though it is 2.1 metres long.[[cite:" + _BL + "," + _TG + "," + _GH + "]]",
     "Maen gorllewinol Buwch a’r Llo yw’r talaf o’r holl feini ar y dudalen hon, yn 1.8 metr. Maen Tygwyn sy’n dod nesaf, yn 1.68 metr, a Garrig Hir, sy’n gwyro’n drwm, yn 1.5 metr o uchder er ei fod yn 2.1 metr o hyd.[[cite:" + _BL + "," + _TG + "," + _GH + "]]"),

    ("## The Third Stone in the Col",
     "## Y Trydydd Maen yn y Bwlch"),
    ("The third stone stands apart. Cadw calls it ‘a solitary standing stone (Item B)’, ‘located c. 100m to the W’ of the pair. Like them, it is set north-east to south-west. It measures 0.9 metres high, 1.1 metres long and 0.67 metres wide, and ‘the stone is split vertically on its S side.’[[cite:" + _BL + "]]",
     "Saif y trydydd maen ar wahân. Mae Cadw yn ei alw’n faen hir unigol, Eitem B, tua 100 metr i’r gorllewin o’r pâr. Fel hwythau, mae’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Mae’n 0.9 metr o uchder, 1.1 metr o hyd a 0.67 metr o led, ac mae wedi hollti’n fertigol ar ei ochr ddeheuol.[[cite:" + _BL + "]]"),
    ("Cadw gives the stones of the col their places by grid reference: the pair at SN 72283 83347 and the lone stone at SN 72178 83332. All three are counted together as one scheduled monument, and all three are earthfast, set firm in the ground of the col where they were raised.[[cite:" + _BL + "]]",
     "Mae Cadw yn rhoi lle meini’r bwlch trwy gyfeirnod grid: y pâr yn SN 72283 83347 a’r maen unig yn SN 72178 83332. Cyfrifir y tri gyda’i gilydd yn un heneb gofrestredig, ac mae’r tri wedi’u sylfaenu yn y ddaear, yn gadarn ym mhridd y bwlch lle’u codwyd.[[cite:" + _BL + "]]"),

    ("## Garn Lwyd Above the Rheidol",
     "## Y Garn Lwyd uwchben Rheidol"),
    ("East of the col, the ground falls to the Rheidol. Cadw records at Garn Lwyd ‘the remains of a burial cairn and a standing stone, which probably date to the Bronze Age’, lying ‘in rough pasture on a moderate W-facing slope overlooking the Afon Rheidol.’[[cite:" + _GL + "]]",
     "I’r dwyrain o’r bwlch, mae’r tir yn disgyn at Reidol. Mae Cadw yn cofnodi yn y Garn Lwyd weddillion carnedd gladdu a maen hir, o’r Oes Efydd yn ôl pob tebyg, mewn porfa arw ar lethr cymedrol sy’n wynebu’r gorllewin uwchben Afon Rheidol.[[cite:" + _GL + "]]"),
    ("The cairn is ‘circular in shape on plan’, about 20 metres across and at most 0.8 metres high: a wide, low mound of stones. About 20 metres to its south-east stands the stone, the smallest on this page: 0.5 metres high, 0.35 metres wide and 0.25 metres thick, earthfast and set north to south.[[cite:" + _GL + "]]",
     "Mae’r garnedd yn grwn ar gynllun, tua 20 metr ar draws ac 0.8 metr o uchder ar y mwyaf: twmpath llydan, isel o gerrig. Tua 20 metr i’r de-ddwyrain ohoni saif y maen, y lleiaf ar y dudalen hon: 0.5 metr o uchder, 0.35 metr o led a 0.25 metr o drwch, wedi’i sylfaenu yn y ddaear ac yn gorwedd o’r gogledd i’r de.[[cite:" + _GL + "]]"),
    ("The name is plain Cymraeg. Carn, in the words of the University of Wales dictionary, is a ‘cairn, barrow, tumulus, mound, rock; heap, pile’, a heap of rough stones raised as a grave in the time before Christianity. Llwyd is ‘grey, faint (of colour, light, &c.); pale, pallid, wan; russet, brown’. Garn Lwyd is the grey cairn.[[cite:" + _GCN + "," + _GLW + "]]",
     "Cymraeg plaen yw’r enw. Carn, yng ngeiriau Geiriadur Prifysgol Cymru, yw pentwr o gerrig garw a godwyd yn fedd yn yr oes cyn Cristnogaeth, twmpath neu domen. Llwyd yw lliw sy’n gymysgedig o ddu a gwyn, o liw lludw neu blwm. Y Garn Lwyd yw’r garnedd lwyd.[[cite:" + _GCN + "," + _GLW + "]]"),
    ("Garn Lwyd has company close by. The stone circle and round cairns at Hirnant, in the same community of Blaenrheidol, lie only 0.3 miles to the north, and their story is told on the page of the stone circles of the Ceredigion hills. Nant-y-moch is 1.8 miles to the north.[[cite:" + _GL + "," + _HI + "]]",
     "Mae cwmni i’r Garn Lwyd gerllaw. Mae’r cylch cerrig a’r carneddau crwn yn Hirnant, yn yr un gymuned, Blaenrheidol, ddim ond 0.3 milltir i’r gogledd, ac adroddir eu hanes ar dudalen cylchoedd cerrig bryniau Ceredigion. Mae Nant-y-moch 1.8 milltir i’r gogledd.[[cite:" + _GL + "," + _HI + "]]"),
    ("Meyrick traced the Rheidol from its source in 1808. It ‘rises in a lake called Llyn Rheidol, in the Pumlumon Mountains’, and as it runs down, ‘another brook called Hir nant, or “long brook,” falls into the Rheidol, also from the east’. Lower down, he wrote, ‘The bridge over the Rheidol is called Pont Erwyd, and is one arch of stone, about thirty-six feet in diameter.’[[cite:" + _MR + "]]",
     "Dilynodd Meyrick Reidol o’i tharddiad yn 1808. Mae’n tarddu, meddai, mewn llyn o’r enw Llyn Rheidol ym mynyddoedd Pumlumon, ac wrth iddi redeg i lawr daw nant arall o’r enw Hirnant, y nant hir, i mewn iddi, hithau o’r dwyrain. Yn is i lawr, yn ei eiriau ef, gelwir y bont dros Reidol yn Bont Erwyd, un bwa carreg tua thri deg chwe throedfedd ar draws.[[cite:" + _MR + "]]"),

    ("## Garrig Hir Near Llyn Pendam",
     "## Garrig Hir ger Llyn Pendam"),
    ("West of the col, about 500 metres south-west of Llyn Pendam, stands the stone that Cadw calls by its own name: ‘The monument, also known as Garrig Hir (the tall stone)’. It stands ‘on a W-facing slope in a small enclosed field to the W of Pant y Garrig Hir farmhouse’.[[cite:" + _GH + "]]",
     "I’r gorllewin o’r bwlch, tua 500 metr i’r de-orllewin o Lyn Pendam, saif y maen y mae Cadw yn ei alw wrth ei enw ei hun: yr heneb a elwir hefyd yn Garrig Hir, y maen tal. Saif ar lethr sy’n wynebu’r gorllewin mewn cae bach caeedig i’r gorllewin o ffermdy Pant y Garrig Hir.[[cite:" + _GH + "]]"),
    ("Cadw renders the name as ‘the tall stone’: carreg is the dictionary’s ‘stone’, and hir is ‘long, tall, lengthy, extensive’. The University of Wales dictionary gives maen hir, the same words with maen for stone, as ‘long-stone, standing stone, monolith, menhir’.[[cite:" + _GCA + "," + _GHI + "," + _GMA + "]]",
     "Mae Cadw yn troi’r enw yn ‘the tall stone’, y maen tal: carreg yw maen, a hir yw o hyd mawr neu uchder mawr. Mae Geiriadur Prifysgol Cymru yn rhoi maen hir, yr un geiriau â maen am garreg, am garreg ar ei sefyll, monolith.[[cite:" + _GCA + "," + _GHI + "," + _GMA + "]]"),
    ("Its shape is its own. Cadw describes it as ‘diamond-shaped in cross-section’, rising ‘to a sharp point’. It is set east to west and ‘leans heavily to the SW’, so that it measures 2.1 metres along its length but stands only 1.5 metres high. Its base is about 1 metre wide from east to west and 0.45 metres deep from north to south, and ‘a packing stone is visible on the E side of the stone’: a stone set in the ground to wedge it upright.[[cite:" + _GH + "]]",
     "Mae ei siâp yn unigryw iddo. Mae Cadw yn ei ddisgrifio fel maen ar ffurf diemwnt mewn trawstoriad, yn codi i bwynt miniog. Mae’n gorwedd o’r dwyrain i’r gorllewin ac yn gwyro’n drwm tua’r de-orllewin, fel ei fod yn 2.1 metr ar ei hyd ond yn sefyll dim ond 1.5 metr o uchder. Mae ei fôn tua 1 metr o led o’r dwyrain i’r gorllewin a 0.45 metr o ddyfnder o’r gogledd i’r de, ac mae maen cynnal i’w weld ar ochr ddwyreiniol y maen: carreg a osodwyd yn y ddaear i’w ddal yn unionsyth.[[cite:" + _GH + "]]"),
    ("The Llywernog mine is 2.6 miles to the south-east of Garrig Hir, and Garrig yr Wyn is 1.1 miles to the west.[[cite:" + _GH + "," + _GW + "]]",
     "Mae mwynfa Llywernog 2.6 milltir i’r de-ddwyrain o Garrig Hir, ac mae Garrig yr Wyn 1.1 milltir i’r gorllewin.[[cite:" + _GH + "," + _GW + "]]"),

    ("## Garrig yr Wyn on Banc Cwmerfyn",
     "## Garrig yr Wyn ar Fanc Cwmerfyn"),
    ("Cadw names the next monument in the same way: ‘The monument, also known as Garrig yr Wyn (the stones of the lamb), comprise the remains of two earthfast prehistoric standing stones’. Each of the two stands ‘on a natural rocky outcrop on the NW-facing slopes of Banc Cwmerfyn overlooking the Nant Silo valley.’ The stones were raised on natural rock.[[cite:" + _GW + "]]",
     "Mae Cadw yn enwi’r heneb nesaf yn yr un ffordd: mae’r heneb, a elwir hefyd yn Garrig yr Wyn, yn cynnwys gweddillion dau faen hir cynhanesyddol wedi’u sylfaenu yn y ddaear. Saif pob un o’r ddau ar frigiad naturiol o graig ar lethrau Banc Cwmerfyn sy’n wynebu’r gogledd-orllewin uwchben dyffryn Nant Silo. Codwyd y meini ar graig naturiol.[[cite:" + _GW + "]]"),
    ("!! mon-garrig-yr-wyn", "!! mon-garrig-yr-wyn"),
    ("They are thin slabs. The western stone, Item A, measures 0.9 metres high, 0.7 metres long and only 0.22 metres wide; it is rectangular in cross-section, tapers to a broad point, and leans slightly to the north-west. About 100 metres to its east, upslope, stands Item B, 1.13 metres high, 0.55 metres long and just 0.14 metres wide, the thinnest stone on this page, whose ‘parallel sides rise to a blunt point.’[[cite:" + _GW + "]]",
     "Meini tenau ydynt. Mae’r maen gorllewinol, Eitem A, yn 0.9 metr o uchder, 0.7 metr o hyd a dim ond 0.22 metr o led; mae’n betryal mewn trawstoriad, yn meinhau i bwynt llydan, ac yn gwyro ychydig tua’r gogledd-orllewin. Tua 100 metr i’r dwyrain ohono, i fyny’r llethr, saif Eitem B, 1.13 metr o uchder, 0.55 metr o hyd a dim ond 0.14 metr o led, y maen teneuaf ar y dudalen hon, a’i ochrau cyfochrog yn codi i bwynt pŵl.[[cite:" + _GW + "]]"),
    ("Cwmerfyn is an old name in the story of these hills. Meyrick, in 1808, wrote that the Clarach ‘rises in Cwmsymlog, and after flowing a little more than two miles, is increased by another stream about the same length running down Cwm Ervin, on which is a mill called Melinhen.’ The river then runs ‘in a direct line from the east to the west’ down ‘a valley called Dyfryn y Pen rhyn coch’ towards Gogerddan, ‘the seat of Pryse Pryse’, and on to the sea.[[cite:" + _GW + "," + _MCL + "]]",
     "Mae Cwmerfyn yn hen enw yn hanes y bryniau hyn. Ysgrifennodd Meyrick, yn 1808, fod Clarach yn tarddu yng Nghwmsymlog, ac wedi llifo ychydig dros ddwy filltir yn cael ei chwyddo gan nant arall o’r un hyd sy’n rhedeg i lawr Cwm Erfyn, a melin arni o’r enw Melin-hen. Yna mae’r afon yn rhedeg mewn llinell union o’r dwyrain i’r gorllewin i lawr dyffryn a elwir Dyffryn Penrhyn-coch tua Gogerddan, cartref Pryse Pryse, ac ymlaen i’r môr.[[cite:" + _GW + "," + _MCL + "]]"),
    ("Llanbadarn Fawr, the church of the whole parish, is 5.8 miles to the west-south-west of Garrig yr Wyn, and Aberystwyth Castle is 6.7 miles away in the same direction.[[cite:" + _GW + "," + _LL + "]]",
     "Mae Llanbadarn Fawr, eglwys y plwyf cyfan, 5.8 milltir i’r gorllewin-de-orllewin o Garrig yr Wyn, ac mae Castell Aberystwyth 6.7 milltir i ffwrdd i’r un cyfeiriad.[[cite:" + _GW + "," + _LL + "]]"),

    ("## The Tygwyn Stone by the Afon Cwmere",
     "## Maen Tygwyn ger Afon Cwmere"),
    ("The fifth monument stands to the north, in the community of Ceulanamaesmawr. Cadw records ‘a standing stone, probably dating to the Bronze Age’, ‘located at the bottom of a gentle valley slope overlooking the Afon Cwmere to the SSW.’ It measures 1.68 metres high, 0.7 metres long and 0.6 metres wide, set north-east to south-west. It ‘tapers to a blunt point and is rectangular in cross-section at the base.’[[cite:" + _TG + "]]",
     "Saif y bumed heneb i’r gogledd, yng nghymuned Ceulan-a-Maesmawr. Mae Cadw yn cofnodi maen hir, o’r Oes Efydd yn ôl pob tebyg, ar waelod llethr dyffryn graddol uwchben Afon Cwmere i’r de-de-orllewin. Mae’n 1.68 metr o uchder, 0.7 metr o hyd a 0.6 metr o led, ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Mae’n meinhau i bwynt pŵl ac yn betryal mewn trawstoriad wrth ei fôn.[[cite:" + _TG + "]]"),
    ("Samuel Lewis described Ceulan in 1834 as ‘a joint township with Maesmawr, in the parish of Llanvihangel Geneu ’r Glyn’, taking its name from the rivers Ceulan and Maesmor. ‘The road from Aberystwith to Machynlleth crosses at the point of junction of the Ceulan and the Lery, where the small but neat village of Tal y bont is situated’.[[cite:" + _LC + "]]",
     "Disgrifiodd Samuel Lewis Geulan yn 1834 fel trefgordd ar y cyd â Maesmawr ym mhlwyf Llanfihangel Genau’r Glyn, yn cymryd ei henw o afonydd Ceulan a Maesmor. Yn ei eiriau ef, mae’r ffordd o Aberystwyth i Fachynlleth yn croesi lle mae Ceulan yn cwrdd â Leri, lle saif pentref bach ond taclus Tal-y-bont.[[cite:" + _LC + "]]"),
    ("The same community holds the Moel y Llyn stone circle, 2.3 miles to the north-north-east of the Tygwyn stone, told with Hirnant on the page of the stone circles of the Ceredigion hills. Castell Gwallter is 4.1 miles to the west, and Garrig yr Wyn is 2.5 miles to the south.[[cite:" + _TG + "," + _MY + "]]",
     "Mae’r un gymuned yn dal cylch cerrig Moel y Llyn, 2.3 milltir i’r gogledd-gogledd-ddwyrain o faen Tygwyn, a adroddir gyda Hirnant ar dudalen cylchoedd cerrig bryniau Ceredigion. Mae Castell Gwallter 4.1 milltir i’r gorllewin, ac mae Garrig yr Wyn 2.5 milltir i’r de.[[cite:" + _TG + "," + _MY + "]]"),

    ("## The Names of the Stones",
     "## Enwau’r Meini"),
    ("Three of the five monuments have names of their own in Cymraeg, and Cadw gives each with its meaning: Buwch a’r Llo, ‘the cow and calf’; Garrig Hir, ‘the tall stone’; and Garrig yr Wyn, ‘the stones of the lamb’. Two of the three name animals of the farm: the cow and calf, and the lamb. A fourth name, Garn Lwyd, names the grey cairn beside its stone. The Tygwyn stone has no name of its own in Cadw’s record, only the farm near it.[[cite:" + _BL + "," + _GH + "," + _GW + "," + _GL + "," + _TG + "]]",
     "Mae gan dair o’r pum heneb enwau Cymraeg eu hunain, ac mae Cadw yn rhoi ystyr pob un: Buwch a’r Llo, ‘the cow and calf’; Garrig Hir, ‘the tall stone’; a Garrig yr Wyn, ‘the stones of the lamb’. Mae dau o’r tri enw yn enwi anifeiliaid y fferm: y fuwch a’r llo, a’r oen. Mae pedwerydd enw, y Garn Lwyd, yn enwi’r garnedd lwyd wrth ochr ei maen. Nid oes gan faen Tygwyn enw ei hun yng nghofnod Cadw, dim ond enw’r fferm gerllaw.[[cite:" + _BL + "," + _GH + "," + _GW + "," + _GL + "," + _TG + "]]"),
    ("These are Cymraeg names, and they have lasted: the farmhouse beside Garrig Hir is called Pant y Garrig Hir, pant being a ‘hollow, depression, valley’, so the farm carries the stone’s name.[[cite:" + _GH + ",m17-gpc-pant]]",
     "Enwau Cymraeg yw’r rhain, ac maent wedi para: gelwir y ffermdy wrth ochr Garrig Hir yn Bant y Garrig Hir, a phant yw ceudod, ceuedd neu glyn, felly mae’r fferm yn dwyn enw’r maen.[[cite:" + _GH + ",m17-gpc-pant]]"),

    ("## The Townships of Trefeurig and Melindwr",
     "## Trefgorddau Trefeurig a Melindwr"),
    ("In 1834 the stones of Trefeurig stood in one of the many hamlets of the great parish of Llanbadarn Fawr. Samuel Lewis listed its hamlets as ‘Cwmrheidol, Elerch, Isa yn Dre’, Ucha yn Dre’, Isa yn Vainor, Ucha yn Vainor, Melindwr, Parcel-Canol, and Trevirig’, with others beyond, and the whole parish held 9,824 inhabitants.[[cite:" + _LL + "]]",
     "Yn 1834 safai meini Trefeurig yn un o bentrefannau niferus plwyf mawr Llanbadarn Fawr. Rhestrodd Samuel Lewis ei bentrefannau, sef Cwmrheidol, Elerch, Isa’r Dre, Ucha’r Dre, Isa’r Faenor, Ucha’r Faenor, Melindwr, Parsel Canol a Threfeurig, ac eraill y tu hwnt, ac roedd 9,824 o drigolion yn y plwyf cyfan.[[cite:" + _LL + "]]"),
    ("Of Trefeurig itself he wrote briefly: ‘TREVIRIG (TREV-VEIRIG), a township in that part of the parish of Llanbadarn-Vawr which is in the lower division of the hundred of Geneu’r-Glyn, county of Cardigan, South Wales, containing 496 inhabitants. It is situated contiguous to the valley of the Rheidiol.’[[cite:" + _LT + "]]",
     "Am Drefeurig ei hun ysgrifennodd yn fyr: trefgordd yn y rhan o blwyf Llanbadarn Fawr sydd yn rhan isaf cwmwd Genau’r Glyn, Sir Aberteifi, â 496 o drigolion, yn sefyll ger dyffryn Rheidol.[[cite:" + _LT + "]]"),
    ("Of Melindwr, its neighbour in the vale, he wrote more: ‘The situation of this township in the vale of the Rheidol is extremely picturesque, more especially at Pont y Pren, where the dark rocks rise on one side nearly four hundred feet above the bed of that river.’ A mountain stream there made ‘a fine cascade’ and turned a small mill, reached by ‘a rude bridge composed of the trunk of a tree. This district is well wooded, and there are some lead mines.’[[cite:" + _LM + "]]",
     "Am Felindwr, ei chymydog yn y dyffryn, ysgrifennodd fwy: mae safle’r drefgordd yn nyffryn Rheidol yn hardd iawn, meddai, yn enwedig ym Mhont-y-pren, lle mae’r creigiau tywyll yn codi ar un ochr bron i bedwar can troedfedd uwchben gwely’r afon. Gwnâi nant fynydd yno raeadr braf a throi melin fach, a gyrhaeddid dros bont arw o foncyff coeden. Roedd yr ardal yn goediog, ac roedd yno rai gweithfeydd plwm.[[cite:" + _LM + "]]"),
    ("Lewis described the parish as a whole as a country ‘intersected by the rivers Ystwith and Rheidol’ that ‘comprehends a district distinguished for the abundance of its mineral wealth.’ The stones of this page stand in the heart of that district.[[cite:" + _LL + "," + _ALL + "]]",
     "Disgrifiodd Lewis y plwyf cyfan fel gwlad a groesir gan afonydd Ystwyth a Rheidol, sy’n cynnwys ardal nodedig am gyfoeth ei mwynau. Saif meini’r dudalen hon yng nghanol yr ardal honno.[[cite:" + _LL + "," + _ALL + "]]"),

    ("## The Silver and Lead of the Hills",
     "## Arian a Phlwm y Bryniau"),
    ("The hills round the stones were famous for their mines. Lewis wrote that from the mines of the parish, ‘which were formerly worked upon a very extensive scale, Sir Hugh Myddelton chiefly derived the princely revenue which he patriotically expended, in the reign of James I., in supplying the metropolis with water by means of the New River.’ Meyrick named the mine: of Cwmsymlog he wrote, ‘This was the work which enabled Sir Hugh Middleton to undertake the New River from Ware to London.’[[cite:" + _LL + "," + _MCW + "]]",
     "Roedd y bryniau o gwmpas y meini yn enwog am eu gweithfeydd. Ysgrifennodd Lewis mai o weithfeydd y plwyf, a weithiwyd unwaith ar raddfa eang iawn, y cafodd Syr Hugh Myddelton y rhan fwyaf o’r incwm tywysogaidd a wariodd, yn nheyrnasiad Iago I, ar gyflenwi dŵr i Lundain trwy’r New River. Enwodd Meyrick y gwaith: am Gwmsymlog ysgrifennodd mai dyma’r gwaith a alluogodd Syr Hugh Myddelton i ymgymryd â’r New River o Ware i Lundain.[[cite:" + _LL + "," + _MCW + "]]"),
    ("Meyrick described Cwmsymlog as a mine of ‘silver ore, lead ore, and quartz’, from which ‘forty ounces of silver are generally extracted from every ton of lead’, and he recorded that on Cwmsymlog hill stood ‘the remains of a chapel erected by Sir Hugh Middleton, in the reign of King James, for the use of his miners’.[[cite:" + _MCW + "," + _MT + "]]",
     "Disgrifiodd Meyrick Gwmsymlog fel gwaith mwyn arian, mwyn plwm a chwarts, lle ceid deugain owns o arian fel arfer o bob tunnell o blwm, a chofnododd fod olion capel ar fryn Cwmsymlog a gododd Syr Hugh Myddelton yn nheyrnasiad y Brenin Iago at ddefnydd ei fwynwyr.[[cite:" + _MCW + "," + _MT + "]]"),
    ("After Myddelton came Thomas Bushell. Lewis wrote that the mines ‘were continued in successful operation by Mr. Bushel, who, in the reign of Charles I., obtained from that monarch the privilege of establishing a mint in the castle of Aberystwith’. Meyrick reported Bushell’s own pamphlet of 1649, in which Bushell told of great quantities of silver and lead in the mountains of Broomflyd, Talybont, Goginan, Cwmerfyn and Daran, mines that King James had granted to Lady Myddelton and that Bushell bought.[[cite:" + _LL + "," + _MBU + "]]",
     "Ar ôl Myddelton daeth Thomas Bushell. Ysgrifennodd Lewis fod y gweithfeydd wedi parhau’n llwyddiannus dan Mr Bushel, a gafodd gan Siarl I yr hawl i sefydlu bathdy yng nghastell Aberystwyth. Adroddodd Meyrick bamffled Bushell ei hun yn 1649, lle soniodd Bushell am lawer iawn o arian a phlwm ym mynyddoedd Broomflyd, Tal-y-bont, Goginan, Cwmerfyn a’r Darren, gweithfeydd a roddodd y Brenin Iago i’r Fonesig Myddelton ac a brynodd Bushell.[[cite:" + _LL + "," + _MBU + "]]"),
    ("Bushell set great hopes on these hills. In a letter to Charles, Prince of Wales, quoted by Meyrick, he wrote that he hoped ‘to make these British hills as in scituation, so in esteeme too, resemble the West Indies, or at least wise those renowned mines of Saxony.’[[cite:" + _MBU + "]]",
     "Rhoddodd Bushell obaith mawr yn y bryniau hyn. Mewn llythyr at Siarl, Tywysog Cymru, a ddyfynnir gan Meyrick, ysgrifennodd ei fod yn gobeithio gwneud i’r bryniau Prydeinig hyn, o ran bri yn ogystal â safle, ymdebygu i India’r Gorllewin, neu o leiaf i fwyngloddiau enwog Sacsoni.[[cite:" + _MBU + "]]"),
    ("The mines were still at work in Lewis’s day. ‘The Cwm Symlog and Darrenvach mines,’ he wrote, ‘are situated on the estate of Pryse Pryse, Esq.’, and in 1831 they raised eighty tons of ore, ‘producing about sixty tons of fine lead, containing in every ton thirty-four ounces of pure silver.’ Meyrick had recorded that Daren Vawr ‘was in its prime from 1720 to 1740.’ The farm of Cwmdarren, by Garrig yr Wyn, carries the same name, Darren, as these old mines.[[cite:" + _LL + "," + _MCW + "," + _GW + "]]",
     "Roedd y gweithfeydd yn dal i weithio yn nydd Lewis. Mae gweithfeydd Cwmsymlog a’r Darren Fach, meddai, ar stad Pryse Pryse, ac yn 1831 codwyd wyth deg tunnell o fwyn ohonynt, a roddodd tua thrigain tunnell o blwm coeth, â thri deg pedair owns o arian pur ym mhob tunnell. Roedd Meyrick wedi cofnodi bod y Darren Fawr yn ei hanterth o 1720 i 1740. Mae fferm Cwmdarren, ger Garrig yr Wyn, yn dwyn yr un enw, y Darren, â’r hen weithfeydd hyn.[[cite:" + _LL + "," + _MCW + "," + _GW + "]]"),
    ("The mines of Myddelton and Bushell belong to the 1600s and after; the stones are far older. Cadw dates every one of the five probably to the Bronze Age, c. 2300–800 BC, so the cow and calf, the tall stone and the stones of the lamb stood on these slopes long before Myddelton’s miners came.[[cite:" + _ALL + "]]",
     "Perthyn gweithfeydd Myddelton a Bushell i’r 1600au a’r cyfnod wedyn; mae’r meini’n llawer hŷn. Mae Cadw yn dyddio pob un o’r pump i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, felly safai’r fuwch a’r llo, y maen tal a meini’r oen ar y llethrau hyn ymhell cyn i fwynwyr Myddelton ddod.[[cite:" + _ALL + "]]"),

    ("## The Country of Dafydd ap Gwilym",
     "## Bro Dafydd ap Gwilym"),
    ("The same parish gave Wales the poet Dafydd ap Gwilym. The Dictionary of Welsh Biography records that Dafydd ap Gwilym was a native of the parish of Llanbadarn Fawr in north Ceredigion, and that by tradition he was born in a house called Brogynin near Penrhyncoch. Lewis, in 1834, wrote it as ‘Broginin, in this parish’.[[cite:" + _DG + "," + _LL + "]]",
     "Rhoddodd yr un plwyf y bardd Dafydd ap Gwilym i Gymru. Mae’r Bywgraffiadur yn cofnodi mai brodor o blwyf Llanbadarn Fawr yng ngogledd Ceredigion oedd Dafydd ap Gwilym, ac mai mewn tŷ o’r enw Brogynin ger Penrhyn-coch y’i ganwyd yn ôl traddodiad. Ysgrifennodd Lewis, yn 1834, ‘Broginin, in this parish’, sef Brogynin yn y plwyf hwn.[[cite:" + _DG + "," + _LL + "]]"),
    ("Some of his poems show a close knowledge of this country, and in one he pictures himself in the parish church of Llanbadarn among the girls of the parish. His story is told on his own page.[[cite:" + _DG + "]]",
     "Dengys rhai o’i gerddi adnabyddiaeth fanwl o’r wlad hon, ac mewn un mae’n ei ddarlunio ei hun yn eglwys y plwyf yn Llanbadarn ymhlith merched y plwyf. Adroddir ei hanes ar ei dudalen ei hun.[[cite:" + _DG + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates all five monuments the same way: each probably dates to the Bronze Age, c. 2300–800 BC. They were raised by the people of these hills in that age, who set a pair and a lone stone in the col below Mynydd March, a cairn and a stone above the Rheidol, a tall stone near Llyn Pendam, two slabs on the rock of Banc Cwmerfyn, and a single stone above the Afon Cwmere.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pum heneb yn yr un ffordd: pob un o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Fe’u codwyd gan bobl y bryniau hyn yn yr oes honno, a osododd bâr a maen unig yn y bwlch islaw Mynydd March, carnedd a maen uwchben Rheidol, maen tal ger Llyn Pendam, dau faen tenau ar graig Banc Cwmerfyn, a maen unigol uwchben Afon Cwmere.[[cite:" + _ALL + "]]"),
    ("Cadw records every stone as earthfast, set firm in the ground. Only Garn Lwyd is recorded as a burial place, with its cairn of about 20 metres across. No dig is recorded at any of the five in their Cadw records, and no find.[[cite:" + _ALL + "]]",
     "Mae Cadw yn cofnodi pob maen fel un wedi’i sylfaenu yn y ddaear, yn gadarn yn y pridd. Dim ond y Garn Lwyd a gofnodir yn fan claddu, â’i charnedd tua 20 metr ar draws. Nid yw cofnodion Cadw yn nodi cloddio yn yr un o’r pump, na dim a ddarganfuwyd.[[cite:" + _ALL + "]]"),

    ("## How Do They Belong with the Other Stones of Wales?",
     "## Sut Maent yn Perthyn i Feini Eraill Cymru?"),
    ("These five belong with the standing stones raised across Wales in the Bronze Age. Near them, in the same hills, stand the stone circles of Hirnant and Moel y Llyn; farther off stand single stones such as Maen Llia in Bannau Brycheiniog. The site’s long read on the standing stones of Wales tells the whole family together.[[cite:" + _HI + "," + _MY + "," + _ALL + "]]",
     "Mae’r pump hyn yn perthyn i’r meini hirion a godwyd ar draws Cymru yn yr Oes Efydd. Yn agos atynt, yn yr un bryniau, saif cylchoedd cerrig Hirnant a Moel y Llyn; ymhellach i ffwrdd saif meini unigol megis Maen Llia ym Mannau Brycheiniog. Mae erthygl hir y wefan ar feini hirion Cymru yn adrodd hanes y teulu cyfan gyda’i gilydd.[[cite:" + _HI + "," + _MY + "," + _ALL + "]]"),

    ("## The Cow, the Calf and the Lamb",
     "## Y Fuwch, y Llo a’r Oen"),
    ("The hills between the Rheidol and the Clarach hold a long story. In the Bronze Age their people raised the stones and the grey cairn. In the reign of James I, Sir Hugh Myddelton drew silver from Cwmsymlog, and Thomas Bushell after him hoped to make these hills rival the mines of Saxony. In the same parish, by tradition, Dafydd ap Gwilym was born at Brogynin.[[cite:" + _ALL + "," + _LL + "," + _MBU + "," + _DG + "]]",
     "Mae’r bryniau rhwng Rheidol a Chlarach yn dal hanes hir. Yn yr Oes Efydd cododd eu pobl y meini a’r garnedd lwyd. Yn nheyrnasiad Iago I tynnodd Syr Hugh Myddelton arian o Gwmsymlog, a gobeithiodd Thomas Bushell ar ei ôl wneud i’r bryniau hyn gystadlu â gweithfeydd Sacsoni. Yn yr un plwyf, yn ôl traddodiad, ganwyd Dafydd ap Gwilym ym Mrogynin.[[cite:" + _ALL + "," + _LL + "," + _MBU + "," + _DG + "]]"),
    ("Through all of it the stones kept their places, and they carry Cymraeg names from the farm and the field: the cow and her calf in the col below Mynydd March, the tall stone by Llyn Pendam, and the stones of the lamb on the rock of Banc Cwmerfyn. Cadw now protects all five as scheduled monuments of Wales.[[cite:" + _ALL + "]]",
     "Trwy’r cyfan cadwodd y meini eu lle, ac maent yn dwyn enwau Cymraeg o’r fferm a’r maes: y fuwch a’i llo yn y bwlch islaw Mynydd March, y maen tal ger Llyn Pendam, a meini’r oen ar graig Banc Cwmerfyn. Mae Cadw bellach yn gwarchod y pump yn henebion cofrestredig Cymru.[[cite:" + _ALL + "]]"),

    ("-> place-stone-circles-of-the-ceredigion-hills.html | The Stone Circles of the Ceredigion Hills",
     "-> place-stone-circles-of-the-ceredigion-hills.html | Cylchoedd Cerrig Bryniau Ceredigion"),
    ("-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | The Standing Stones of Tregaron and the Ceredigion Uplands",
     "-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | Meini Hirion Tregaron a Bryniau Ceredigion"),
    ("-> place-llech-gron-and-the-standing-stones-of-the-ceredigion-coast.html | Llech Gron and the Standing Stones of the Ceredigion Coast",
     "-> place-llech-gron-and-the-standing-stones-of-the-ceredigion-coast.html | Llech Gron a Meini Hirion Arfordir Ceredigion"),
    ("-> place-llywernog.html | Llywernog Silver-Lead Mine",
     "-> place-llywernog.html | Mwynfa Arian a Phlwm Llywernog"),
    ("-> place-nant-y-moch.html | Nant-y-moch and the Rheidol Scheme",
     "-> place-nant-y-moch.html | Nant-y-moch a Chynllun Rheidol"),
    ("-> place-llanbadarn.html | Llanbadarn Fawr",
     "-> place-llanbadarn.html | Llanbadarn Fawr"),
    ("-> place-aberystwyth-castle.html | Aberystwyth Castle and the King’s Mint",
     "-> place-aberystwyth-castle.html | Castell Aberystwyth a Bathdy’r Brenin"),
    ("-> place-castell-gwallter.html | Castell Gwallter",
     "-> place-castell-gwallter.html | Castell Gwallter"),
    ("-> town-aberystwyth.html | Aberystwyth (town)",
     "-> town-aberystwyth.html | Aberystwyth (tref)"),
    ("-> person-hugh-myddelton.html | Sir Hugh Myddelton",
     "-> person-hugh-myddelton.html | Syr Huw Myddelton"),
    ("-> person-thomas-bushell.html | Thomas Bushell",
     "-> person-thomas-bushell.html | Thomas Bushell"),
    ("-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym",
     "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-standing-stones-of-the-ponterwyd-uplands.html | Standing Stones and the Stone Row of the Ponterwyd Uplands",
     "-> place-standing-stones-of-the-ponterwyd-uplands.html | Meini Hirion a Rhes Feini Bryniau Ponterwyd"),
])

PLACES = [
    ("buwch-ar-llo-and-the-standing-stones-of-north-ceredigion", "Buwch a’r Llo and the Standing Stones of North Ceredigion", "Buwch a’r Llo a Meini Hirion Gogledd Ceredigion", "ancient", 52.43306, -3.88074,
     "Bronze Age", "stone", "",
     "Five Bronze Age monuments of north Ceredigion: the pair called Buwch a’r Llo, the cow and calf, and its lone stone; the Garn Lwyd cairn and stone above the Rheidol; Garrig Hir near Llyn Pendam; Garrig yr Wyn on Banc Cwmerfyn; and the Tygwyn stone near Talybont.",
     "Pum heneb o’r Oes Efydd yng ngogledd Ceredigion: y pâr a elwir Buwch a’r Llo a’i faen unig; carnedd a maen y Garn Lwyd uwchben Rheidol; Garrig Hir ger Llyn Pendam; Garrig yr Wyn ar Fanc Cwmerfyn; a maen Tygwyn ger Tal-y-bont."),
]

PHOTOS = {
 'buwch-ar-llo-and-the-standing-stones-of-north-ceredigion': ("Standing stones - Buwch a'r Llo - geograph.org.uk - 7803860.jpg", 'Buwch a’r Llo, the cow and calf stones in the col below Mynydd March', 'Buwch a’r Llo, meini’r fuwch a’r llo yn y bwlch islaw Mynydd March', "Alan Hughes, CC BY-SA 2.0"),
}
