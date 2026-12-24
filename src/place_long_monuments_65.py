"""The fuller place pages, monuments of Wales, batch 31, part 65 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled monuments of Gwent: Grey Hill Stone Circle, Caerwent
(MM031), Llangibby Bottom Standing Stone, Llangybi (MM106), the Standing Stone 252m South of Bencroft Lane, Rogiet
(MM068), and the Druidstone Standing Stone, Michaelstone-y-Fedw (MM032). Page id
"grey-hill-and-the-standing-stones-of-gwent", pinned at Grey Hill.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night31.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: William Coxe, An Historical Tour in Monmouthshire (London, 1801), Introduction p. 3 (the Silures and
Caerwent), pp. 24-25 (Caerwent), pp. 33-35 (Llanfair Discoed castle, the Grey Hill and Wentwood; page 35 checked on the
page image, which prints 'Mynwdd Llwyd'), p. 61 (Llanfihangel-y-fedw and the Rhymni), p. 117 (Llangybi);
Herbert A. Evans, Monmouthshire, Cambridge County Geographies (Cambridge, 1911), pp. 90-91 (Mynydd Lwyd; page 91
figures checked on the page image) and the gazetteer, 'Llanfair Discoed'; T. Wakeman, 'Pre-historic Remains in
Monmouthshire', Archaeologia Cambrensis, 1855, pp. 120-122 (Trellech; Gwal y filast in St Mellons); J. Kyrle
Fletcher, Cardiff: Notes Picturesque and Biographical (Cardiff, 1917), p. 116 (the groves of Druidstone seen from Cefn
Mabli); Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Llanvedw'. Lewis's Wales leaves out
Monmouthshire, so no Lewis entry is used for Caerwent, Llanfair Discoed, Llangybi or Rogiet.
Reused keys: m26-evans1911 and m26-wakeman1855 (Gaer Llwyd), lm-lewis-michaelston (the parish of Michaelston-y-Fedw),
m16-gpc-maen, m35-gpc-hir and m18-gpc-llwyd (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date; no alignment or purpose is claimed. Evans's circle of 32 feet and
his two standing stones of 7 ft 6 in and 5 ft 9 in are given as his record, not matched to Cadw's stones. Evans's
unnamed 'large menhir' two miles south-west of the Gwern y Cleppa dolmen is not tied to the Druidstone. No dig or find
is claimed at any of the four: none is in their Cadw texts.
Distances from lat/lon (Cadw: Grey Hill 51.63798,-2.81368; Llangibby Bottom 51.66281,-2.89712; Rogiet 51.58596,
-2.80213; Druidstone 51.54464,-3.09575; site lists: Caerwent 51.611,-2.768; Llanmelin 51.62908,-2.77981; Penhow Castle
51.6136,-2.83385; Gaer Llwyd 51.66666,-2.80006; Llangibby Castle 51.67185,-2.92103; Usk Castle 51.69944,-2.8988;
Caldicot Castle 51.5931,-2.7423; Gwern y Cleppa 51.55969,-3.04520; Ruperra Castle 51.5702,-3.1271): Grey Hill to
Caerwent 2.7 miles SE; to Llanmelin 1.6 miles ESE; to Penhow Castle 1.9 miles SSW; to Gaer Llwyd 2.1 miles NNE; to
Llangibby Bottom 4.0 miles WNW; to Rogiet 3.6 miles S; to the Druidstone 13.7 miles WSW; Llangibby Bottom to Llangibby
Castle 1.2 miles WNW, to Usk Castle 2.5 miles N; Rogiet to Caerwent 2.3 miles NE, to Caldicot Castle 2.6 miles E;
Druidstone to Gwern y Cleppa 2.4 miles ENE, to Ruperra Castle 2.2 miles NW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. Gwent is told as part of
Wales. New sources have the prefix m65-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_COXBY = ("William Coxe (scan on the Internet Archive)", "William Coxe (sgan ar yr Internet Archive)")
_COXT = "William Coxe, An Historical Tour in Monmouthshire (London, 1801)"
_COXU = _IA + "historicaltourin00coxe"

_GH = "m65-cadw-greyhill"
_LB = "m65-cadw-llangibby"
_RO = "m65-cadw-rogiet"
_DS = "m65-cadw-druidstone"
_CXS = "m65-coxe-silures"
_CXC = "m65-coxe-caerwent"
_CXL = "m65-coxe-llanvair"
_CXG = "m65-coxe-greyhill"
_CXV = "m65-coxe-vedw"
_CXB = "m65-coxe-langibby"
_EVG = "m65-evans-greyhill"
_EVL = "m65-evans-llanfair"
_WKT = "m65-wakeman-trellech"
_FL = "m65-fletcher1917"
_LV = "m65-lewis-llanvedw"
_EV26 = "m26-evans1911"
_WK26 = "m26-wakeman1855"
_LMI = "lm-lewis-michaelston"
_GMA = "m16-gpc-maen"
_GHI = "m35-gpc-hir"
_GLW = "m18-gpc-llwyd"
_ALL = _GH + "," + _LB + "," + _RO + "," + _DS
_STONES = _LB + "," + _RO + "," + _DS


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_GH] = src(
    "Cadw: MM031", "Cadw: MM031", "Grey Hill Stone Circle, Caerwent, scheduled monument MM031", *_CADW,
    "Cadw’s description: the remains of a stone circle, which probably dates to the Bronze Age (c. 2300–800 BC). There are 13 visible stones on the site, 11 of which form the circle, which is around 10 m in diameter. The stones protrude up to 0.5 m from the ground and are roughly rectangular blocks of conglomerate; lumps in the turf in the gaps between some stones indicate more stones. The spacing varies, some nearly touching and others more widely spaced. On the E side is a large fallen stone 2.2 m long and 0.6 m wide; on the W side a smaller stone 1.2 m long and 0.4 m wide. Around 3 m E of the circle is a standing stone 1.8 m high, 0.5 m wide and 0.7 m deep, in a slight hollow with small stones at its foot on the N and S sides; 3 m S of it is a smaller stone 0.4 m high, 0.6 m wide and 0.6 m deep. To the N of the circle are three large stones 0.4 m high, and beyond these a large standing stone 2 m high, 1 m wide and 0.4 m deep, leaning slightly towards the E and also standing in a slight hollow.",
    "Disgrifiad Cadw: gweddillion cylch cerrig, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae 13 maen i’w gweld ar y safle, ac 11 ohonynt yn ffurfio’r cylch, sydd tua 10 m ar draws. Mae’r meini’n codi hyd at 0.5 m o’r ddaear ac yn flociau go betryal o gyd-dyrfaen; mae twmpathau yn y dywarchen yn y bylchau rhwng rhai meini’n dangos bod meini eraill yno. Mae’r bylchau’n amrywio, rhai bron yn cyffwrdd ac eraill ymhellach oddi wrth ei gilydd. Ar yr ochr ddwyreiniol mae maen mawr wedi cwympo, 2.2 m o hyd a 0.6 m o led; ar yr ochr orllewinol maen llai, 1.2 m o hyd a 0.4 m o led. Tua 3 m i’r dwyrain o’r cylch mae maen hir 1.8 m o uchder, 0.5 m o led a 0.7 m o ddyfnder, mewn pant bach, a cherrig bychain wrth ei droed ar yr ochrau gogleddol a deheuol; 3 m i’r de ohono mae maen llai, 0.4 m o uchder, 0.6 m o led a 0.6 m o ddyfnder. I’r gogledd o’r cylch mae tri maen mawr 0.4 m o uchder, a thu hwnt iddynt faen hir mawr 2 m o uchder, 1 m o led a 0.4 m o ddyfnder, yn gwyro ychydig tua’r dwyrain ac yntau hefyd mewn pant bach.",
    url=_AM + "129840-grey-hill-stone-circle-caerwent")
CITES[_LB] = src(
    "Cadw: MM106", "Cadw: MM106", "Llangibby Bottom Standing Stone, Llangybi, scheduled monument MM106", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC), in a field on the flood plain of the river Usk E of Llangibby. It is of a reddish conglomerate and measures 1.7 m high, 0.3 m thick and 1.8 m wide at the base, tapering to a point at the top. It stands in a shallow depression 3 m long by 2 m wide.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn cae ar orlifdir afon Wysg i’r dwyrain o Langybi. Mae o gyd-dyrfaen cochlyd ac yn 1.7 m o uchder, 0.3 m o drwch ac 1.8 m o led wrth ei fôn, yn meinhau i bwynt ar y brig. Saif mewn pant bas 3 m o hyd a 2 m o led.",
    url=_AM + "130261-llangibby-bottom-standing-stone-llangybi")
CITES[_RO] = src(
    "Cadw: MM068", "Cadw: MM068", "Standing Stone 252m South of Bencroft Lane, Rogiet, scheduled monument MM068", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is 2.4 m high and 1.5 m wide, and tapers to a point at the top. It stands in a shallow depression 0.3 m deep and leans slightly towards the N.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 2.4 m o uchder ac 1.5 m o led, ac yn meinhau i bwynt ar y brig. Saif mewn pant bas 0.3 m o ddyfnder ac mae’n gwyro ychydig tua’r gogledd.",
    url=_AM + "131613-standing-stone-252m-south-of-bencroft-lane-rogiet")
CITES[_DS] = src(
    "Cadw: MM032", "Cadw: MM032", "Druidstone Standing Stone, Michaelstone-y-Fedw, scheduled monument MM032", *_CADW,
    "Cadw’s description: the remains of a large standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It is of sandstone and measures 3 m high by 2.1 m wide by 0.70 m thick. It has been preserved as a garden feature in the grounds of the Victorian house which has taken its name.",
    "Disgrifiad Cadw: gweddillion maen hir mawr, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae o dywodfaen ac yn 3 m o uchder, 2.1 m o led a 0.70 m o drwch. Fe’i cadwyd yn nodwedd gardd yn nhir y tŷ Fictoraidd a gymerodd ei enw ohono.",
    url=_AM + "129434-druidstone-standing-stone-michaelstone-y-fedw")
CITES[_CXS] = src(
    "Coxe, 1801, Introduction, p. 3", "Coxe, 1801, Rhagarweiniad, t. 3", _COXT + ", Introduction, section 1, p. 3", *_COXBY,
    "‘At the time of the Roman invasion Monmouthshire was part of the territory inhabited by the Silures’; ‘Caerwent, which afterwards became a Roman station under the name of Venta Silurum, was their capital’.",
    "Adeg goresgyniad y Rhufeiniaid roedd Sir Fynwy yn rhan o diriogaeth y Silwriaid; Caer-went, a ddaeth wedyn yn orsaf Rufeinig dan yr enw Venta Silurum, oedd eu prifddinas.",
    url=_COXU)
CITES[_CXC] = src(
    "Coxe, 1801, pp. 24–25", "Coxe, 1801, tt. 24–25", _COXT + ", chapter 4, pp. 24–25", *_COXBY,
    "p. 24: ‘A gentle rise leads to the eastern gate of Caerwent, the Venta Silurum of the Romans, now reduced to an inconsiderable village.’ The walls enclose ‘an area of little more than a mile in circumference; the longer sides being 505 yards, and the shorter 390’. p. 25: ‘I more than once made the circuit of the walls, which I was able to trace in every direction.’ ‘The height of the walls appeared to be from 12 to 24 feet’; ‘The southern wall is the most perfect, and for a considerable length almost entire’.",
    "t. 24: mae codiad graddol yn arwain at borth dwyreiniol Caer-went, Venta Silurum y Rhufeiniaid, a oedd wedi dirywio’n bentref di-nod. Mae’r muriau’n cau tir ychydig dros filltir o gylchedd, a’r ochrau hwyaf yn 505 llath a’r byrraf yn 390. t. 25: cerddodd Coxe gylch y muriau fwy nag unwaith a gallai eu holrhain i bob cyfeiriad; roedd y muriau’n ymddangos rhwng 12 a 24 troedfedd o uchder; y mur deheuol oedd y mwyaf cyflawn, bron yn gyfan am gryn hyd.",
    url=_COXU)
CITES[_CXL] = src(
    "Coxe, 1801, pp. 33–34", "Coxe, 1801, tt. 33–34", _COXT + ", chapter 5, pp. 33–34", *_COXBY,
    "p. 33: ‘Lanvair castle is situated about a mile and a half from Penhow, and two miles to the north-west of Caerwent, near the high road leading from the new passage to Usk. The ruins occupy a gentle eminence above the church.’ p. 34: ‘The castle was once a large building, as is evident from the foundations’; the walls ‘in no part’ are ‘less than seven feet’ thick; the top of the round tower ‘commands a pleasing prospect of an undulating and woody country.’",
    "t. 33: saif castell Llanfair tua milltir a hanner o Ben-hŵ a dwy filltir i’r gogledd-orllewin o Gaer-went, ger y briffordd o’r New Passage i Frynbuga; mae’r adfeilion ar godiad tir graddol uwchben yr eglwys. t. 34: bu’r castell unwaith yn adeilad mawr, fel y dengys y sylfeini; nid yw’r muriau yn unman yn llai na saith troedfedd o drwch; o ben y tŵr crwn ceir golygfa ddymunol dros wlad donnog a choediog.",
    url=_COXU)
CITES[_CXG] = src(
    "Coxe, 1801, p. 35", "Coxe, 1801, t. 35", _COXT + ", chapter 5, p. 35", *_COXBY,
    "‘The castle takes its name from the contiguous church, which is dedicated to St. Mary; Lan-vair in Welsh signifying “The church of Mary.” It is also called Lan-vair is Coed, or “below the wood.” The village is situated under two hills of an oblong shape, covered with heath and russet herbage, which make a conspicuous figure, and are seen at a considerable distance. The one is called Mynwdd Llwyd, or the Grey Hill, and the other Allt yr Arfaid, or Wolves’ Cliff.’ The road from Lanvair to Striguil castle ‘crosses the Wentwood, a large forest, remarkable in the history of Monmouthshire. It was once of very considerable extent, but is now more confined, and contains 2170 acres.’",
    "Mae’r castell yn cymryd ei enw o’r eglwys gyfagos, sydd wedi’i chysegru i Fair; ystyr Llanfair yn Gymraeg yw ‘eglwys Fair’. Fe’i gelwir hefyd yn Llanfair Is Coed, sef ‘islaw’r coed’. Saif y pentref dan ddau fryn hirgul, wedi’u gorchuddio â grug a phorfa goch-frown, sy’n amlwg iawn ac i’w gweld o bell. Gelwir y naill yn ‘Mynwdd Llwyd’, y Bryn Llwyd, a’r llall yn Allt yr Arfaid, Clogwyn y Bleiddiaid. Mae’r ffordd o Lanfair i gastell Striguil yn croesi Coed Gwent, coedwig fawr, nodedig yn hanes Sir Fynwy, a fu unwaith yn helaeth iawn ond sydd bellach yn llai, ac yn cynnwys 2,170 erw.",
    url=_COXU)
CITES[_CXV] = src(
    "Coxe, 1801, p. 61", "Coxe, 1801, t. 61", _COXT + ", chapter 7, p. 61", *_COXBY,
    "‘At the half-way house between Newport and Caerdiff, we turned to the right, and passing the church of Lanvihangel Vedw, a handsome gothic edifice, reached the frontiers. The counties of Monmouth and Glamorgan are separated by the Rumney, over which is a stone bridge, leading to Kevenmably.’",
    "Wrth y tŷ hanner ffordd rhwng Casnewydd a Chaerdydd, trodd Coxe a’i gwmni i’r dde, a chan fynd heibio i eglwys Llanfihangel-y-fedw, adeilad Gothig hardd, cyrraedd y ffin. Mae afon Rhymni yn gwahanu siroedd Mynwy a Morgannwg, a phont garreg drosti yn arwain i Gefn Mabli.",
    url=_COXU)
CITES[_CXB] = src(
    "Coxe, 1801, p. 117", "Coxe, 1801, t. 117", _COXT + ", chapter 13, p. 117", *_COXBY,
    "‘I descended to Langibby, which takes its name from the church, dedicated to St. Cibby, or Kebbius.’ From Langibby house ‘the Usk sweeps along a rich and narrow vale’.",
    "Disgynnodd Coxe i Langybi, sy’n cymryd ei enw o’r eglwys a gysegrwyd i Gybi Sant. O dŷ Llangybi mae Wysg yn ysgubo ar hyd dyffryn cyfoethog a chul.",
    url=_COXU)
CITES[_EVG] = src(
    "Evans, Monmouthshire, 1911, pp. 90–91", "Evans, Monmouthshire, 1911, tt. 90–91",
    "Herbert A. Evans, Monmouthshire, Cambridge County Geographies (Cambridge University Press, 1911), pp. 90–91",
    "Herbert A. Evans (scan on the Internet Archive)", "Herbert A. Evans (sgan ar yr Internet Archive)",
    "p. 90: ‘Other menhirs and various remains are found at Trellech and on the Mynydd Lwyd (Grey Hill).’ ‘On the Mynydd Lwyd are three or four groups of burial mounds’ p. 91: ‘consisting of earth and stones, some still containing cists, the most interesting of which is enclosed by a stone circle 32 ft. in diameter. There are also two menhirs 7 ft. 6 in. and 5 ft. 9 in. in height. All these remains have suffered much from treasure-seekers and others, but enough is left to show that this hill must long have been used as a cemetery by the early inhabitants of the district.’",
    "t. 90: ceir meini hirion eraill a gweddillion amrywiol yn Nhryleg ac ar Fynydd Llwyd (Grey Hill). Ar Fynydd Llwyd mae tri neu bedwar grŵp o dwmpathau claddu, t. 91: o bridd a cherrig, rhai’n dal i gynnwys cistiau, a’r mwyaf diddorol ohonynt wedi’i amgáu gan gylch cerrig 32 troedfedd ar draws. Mae yno hefyd ddau faen hir, 7 troedfedd 6 modfedd a 5 troedfedd 9 modfedd o uchder. Dioddefodd yr holl weddillion hyn lawer gan helwyr trysor ac eraill, ond erys digon i ddangos bod y bryn hwn wedi bod yn fynwent am amser hir i drigolion cynnar yr ardal.",
    url=_IA + "monmouthshire00evanuoft")
CITES[_EVL] = src(
    "Evans, Monmouthshire, 1911, gazetteer", "Evans, Monmouthshire, 1911, rhestr y lleoedd",
    "Herbert A. Evans, Monmouthshire, Cambridge County Geographies (Cambridge University Press, 1911), gazetteer, ‘Llanfair Discoed’ and ‘Llangibby’",
    "Herbert A. Evans (scan on the Internet Archive)", "Herbert A. Evans (sgan ar yr Internet Archive)",
    "‘Llanfair Discoed (149), a small village at the foot of the Grey Hill, two miles north-west of Caerwent, with ruins of a thirteenth century castle.’ ‘Llangibby (428), on the Usk, about three miles south of the town of Usk has an interesting unspoilt church, and the ruins of a castle.’",
    "Llanfair Is Coed: pentref bach wrth droed Grey Hill, ddwy filltir i’r gogledd-orllewin o Gaer-went, ag adfeilion castell o’r drydedd ganrif ar ddeg. Llangybi: ar lan Wysg, tua thair milltir i’r de o dref Brynbuga, ag eglwys ddiddorol heb ei difetha ac adfeilion castell.",
    url=_IA + "monmouthshire00evanuoft")
CITES[_WKT] = src(
    "Wakeman, 1855, pp. 120–121", "Wakeman, 1855, tt. 120–121",
    "T. Wakeman, ‘Pre-historic Remains in Monmouthshire’, Archaeologia Cambrensis, third series, vol. I, no. 2 (April 1855), pp. 120–121",
    "Thomas Wakeman (scan on the Internet Archive)", "Thomas Wakeman (sgan ar yr Internet Archive)",
    "p. 120: ‘The three meini-hirion at Trellech, or Trillech, in this county’ stand close to the old turnpike road from Monmouth; the place is named Trillech in a grant in the Liber Landavensis. ‘The three stones stand in a line running nearly east and west; the largest is on the west, and is about 15 feet above the ground’. p. 121: ‘Before the inclosure there was another maen-hir standing on the common, about a mile and a half north of the village, on a mound surrounded by a slight fosse; this has been broken up to mend the roads’.",
    "t. 120: saif tri maen hir Tryleg yn agos at yr hen ffordd dyrpeg o Drefynwy; enwir y lle yn Trillech mewn rhodd yn Llyfr Llandaf. Saif y tri maen mewn rhes bron o’r dwyrain i’r gorllewin; y mwyaf sydd i’r gorllewin, tua 15 troedfedd uwchben y ddaear. t. 121: cyn cau’r tir roedd maen hir arall yn sefyll ar y comin, tua milltir a hanner i’r gogledd o’r pentref, ar dwmpath a ffos fas o’i amgylch; fe’i torrwyd i drwsio’r ffyrdd.",
    url=_IA + "sim_archaeologia-cambrensis_1855-04_1_2")
CITES[_FL] = src(
    "Fletcher, Cardiff, 1917, p. 116", "Fletcher, Cardiff, 1917, t. 116",
    "J. Kyrle Fletcher, Cardiff: Notes Picturesque and Biographical (Cardiff: Western Mail, 1917), p. 116",
    "J. Kyrle Fletcher (scan on the Internet Archive)", "J. Kyrle Fletcher (sgan ar yr Internet Archive)",
    "Of Cefn Mably, rebuilt and extended by Sir Charles Kemeys: ‘From the green lawn on the top terrace the view of the Bristol Channel, over the green groves of Druidstone is fair to look upon’.",
    "Am Gefn Mabli, a ailadeiladwyd ac a estynnwyd gan Syr Charles Kemeys: o’r lawnt werdd ar y teras uchaf mae’r olygfa dros Fôr Hafren, dros lwyni gwyrdd Druidstone, yn hyfryd i’w gweld.",
    url=_IA + "cardiffnotespict00fletiala")
CITES[_LV] = src(
    "Lewis, 1834, ‘Llanvedw’", "Lewis, 1834, ‘Llanvedw’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanvedw’",
    "Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)",
    "‘LLANVEDW, a hamlet in that part of the parish of Michaelston le vedw which is in the hundred of Caerphilly, county of Glamorgan, South Wales, 5½ miles (N. N. E.) from Cardiff, containing 293 inhabitants. It is situated on the right bank of the river Romney, over which there is a stone bridge. In this hamlet are two ancient family seats, Ruperrah and Cevn Mably’.",
    "Llanfedw: pentrefan yn y rhan o blwyf Llanfihangel-y-fedw sydd yng nghantref Caerffili, Sir Forgannwg, pum milltir a hanner i’r gogledd-gogledd-ddwyrain o Gaerdydd, â 293 o drigolion. Saif ar lan dde afon Rhymni, a phont garreg drosti. Yn y pentrefan mae dau hen blasty teuluol, Rhiwperra a Chefn Mabli.",
    url=_IA + "topographicaldic12lewi")


LONG["grey-hill-and-the-standing-stones-of-gwent"] = _page([
    ("Gwent, between the Wye and the Rhymni, keeps four scheduled monuments of the Bronze Age that this page tells together. On Grey Hill above Llanfair Discoed a ring of conglomerate blocks lies in the heather, with two tall stones beside it. On the flood plain of the Usk below Llangybi stands a reddish stone that tapers to a point. At Rogiet near Caldicot stands another, taller still. And at Michaelston-y-Fedw, on the edge of Cardiff, the great sandstone pillar called the Druidstone stands in a Victorian garden.[[cite:" + _ALL + "]]",
     "Mae Gwent, rhwng Gwy a Rhymni, yn cadw pedair heneb gofrestredig o’r Oes Efydd a adroddir gyda’i gilydd ar y dudalen hon. Ar Grey Hill uwchben Llanfair Is Coed mae cylch o flociau cyd-dyrfaen yn gorwedd yn y grug, a dau faen tal wrth ei ochr. Ar orlifdir Wysg islaw Llangybi saif maen cochlyd sy’n meinhau i bwynt. Yn Rogiet ger Cil-y-coed saif un arall, talach eto. Ac yn Llanfihangel-y-fedw, ar gyrion Caerdydd, saif y golofn fawr o dywodfaen a elwir y Druidstone mewn gardd Fictoraidd.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so their story is told here with the country round them: the hill that William Coxe named Mynydd Llwyd in 1801, the burial mounds that Herbert Evans counted on it in 1911, the castle of Llanfair Discoed and the walls of Caerwent below, the vale of the Usk at Llangybi, and the old parish of Michaelston-y-Fedw on the Rhymni.[[cite:" + _ALL + "," + _CXG + "," + _EVG + "]]",
     "Mae cofnodion Cadw am y pedair yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: y bryn a enwodd William Coxe yn Fynydd Llwyd yn 1801, y twmpathau claddu a gyfrifodd Herbert Evans arno yn 1911, castell Llanfair Is Coed a muriau Caer-went islaw, dyffryn Wysg yn Llangybi, a hen blwyf Llanfihangel-y-fedw ar lan Rhymni.[[cite:" + _ALL + "," + _CXG + "," + _EVG + "]]"),
    ("|| Kind | A stone circle with two standing stones beside it, and three single standing stones[[cite:" + _ALL + "]]",
     "|| Math | Cylch cerrig a dau faen hir wrth ei ochr, a thri maen hir unigol[[cite:" + _ALL + "]]"),
    ("|| Monuments | Grey Hill Stone Circle, Caerwent (MM031); Llangibby Bottom Standing Stone, Llangybi (MM106); Standing Stone 252m South of Bencroft Lane, Rogiet (MM068); Druidstone Standing Stone, Michaelston-y-Fedw (MM032)[[cite:" + _ALL + "]]",
     "|| Henebion | Cylch Cerrig Grey Hill, Caer-went (MM031); Maen Hir Llangibby Bottom, Llangybi (MM106); Maen Hir 252m i’r De o Lôn Bencroft, Rogiet (MM068); Maen Hir Druidstone, Llanfihangel-y-fedw (MM032)[[cite:" + _ALL + "]]"),
    ("|| Where | Gwent: Grey Hill above Llanfair Discoed and Caerwent; the Usk below Llangybi; Rogiet near Caldicot; Michaelston-y-Fedw by Cardiff[[cite:" + _ALL + "]]",
     "|| Ble | Gwent: Grey Hill uwchben Llanfair Is Coed a Chaer-went; Wysg islaw Llangybi; Rogiet ger Cil-y-coed; Llanfihangel-y-fedw ger Caerdydd[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | The Druidstone, 3 metres high[[cite:" + _DS + "]]",
     "|| Talaf | Y Druidstone, 3 metr o uchder[[cite:" + _DS + "]]"),
    ("|| Recorded | Cadw scheduled monument records; William Coxe (1801); Herbert Evans (1911)[[cite:" + _ALL + "," + _CXG + "," + _EVG + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; William Coxe (1801); Herbert Evans (1911)[[cite:" + _ALL + "," + _CXG + "," + _EVG + "]]"),

    ("## Where Are Grey Hill and the Standing Stones of Gwent?",
     "## Ble Mae Grey Hill a Meini Hirion Gwent?"),
    ("Grey Hill, the pin of this page, rises above the village of Llanfair Discoed, on the southern edge of Wentwood. Caerwent, the old town of the Silures, is 2.7 miles to the south-east of the circle; the Iron Age hillfort of Llanmelin Wood is 1.6 miles to the east-south-east; Penhow Castle is 1.9 miles to the south-south-west; and the burial chamber of Gaer Llwyd is 2.1 miles to the north-north-east.[[cite:" + _GH + "," + _EVL + "]]",
     "Mae Grey Hill, pin y dudalen hon, yn codi uwchben pentref Llanfair Is Coed, ar ymyl ddeheuol Coed Gwent. Mae Caer-went, hen dref y Silwriaid, 2.7 milltir i’r de-ddwyrain o’r cylch; mae bryngaer Oes yr Haearn Coed Llanmelin 1.6 milltir i’r dwyrain-de-ddwyrain; mae Castell Pen-hŵ 1.9 milltir i’r de-de-orllewin; ac mae siambr gladdu Gaer Llwyd 2.1 milltir i’r gogledd-gogledd-ddwyrain.[[cite:" + _GH + "," + _EVL + "]]"),
    ("The three standing stones lie farther off, one in each direction. The Llangibby Bottom stone is 4.0 miles to the west-north-west of Grey Hill, in the vale of the Usk. The Rogiet stone is 3.6 miles to the south, in the low country towards the Severn. The Druidstone is the farthest, 13.7 miles to the west-south-west, in the parish of Michaelston-y-Fedw, which lay across the Rhymni, the old boundary between Gwent and Morgannwg.[[cite:" + _STONES + "," + _CXV + "," + _LMI + "]]",
     "Mae’r tri maen hir ymhellach i ffwrdd, un i bob cyfeiriad. Mae maen Llangibby Bottom 4.0 milltir i’r gorllewin-gogledd-orllewin o Grey Hill, yn nyffryn Wysg. Mae maen Rogiet 3.6 milltir i’r de, yn y tir isel tua Hafren. Y Druidstone yw’r pellaf, 13.7 milltir i’r gorllewin-de-orllewin, ym mhlwyf Llanfihangel-y-fedw, a orweddai ar draws afon Rhymni, yr hen ffin rhwng Gwent a Morgannwg.[[cite:" + _STONES + "," + _CXV + "," + _LMI + "]]"),

    ("## What Is on Grey Hill?",
     "## Beth Sydd ar Grey Hill?"),
    ("Cadw records ‘the remains of a stone circle, which probably dates to the Bronze Age’. Thirteen stones can be seen on the site, and eleven of them form the circle, which is around 10 metres across. They are low stones, rising no more than 0.5 metres from the ground, and Cadw describes them as ‘roughly rectangular blocks of conglomerate’.[[cite:" + _GH + "]]",
     "Mae Cadw yn cofnodi gweddillion cylch cerrig o’r Oes Efydd yn ôl pob tebyg. Gellir gweld tri maen ar ddeg ar y safle, ac un ar ddeg ohonynt yn ffurfio’r cylch, sydd tua 10 metr ar draws. Meini isel ydynt, yn codi dim mwy na 0.5 metr o’r ddaear, ac mae Cadw yn eu disgrifio fel blociau go betryal o gyd-dyrfaen.[[cite:" + _GH + "]]"),
    ("The ring is not evenly set. Some of the stones nearly touch one another, while others stand more widely spaced, and in the gaps between some of them, Cadw notes, ‘are lumps in the turf that indicate the presence of additional stones’. The circle holds more stones than the eye can count, some of them under the grass.[[cite:" + _GH + "]]",
     "Nid yw’r cylch wedi’i osod yn wastad. Mae rhai o’r meini bron yn cyffwrdd â’i gilydd, tra bo eraill ymhellach oddi wrth ei gilydd, ac yn y bylchau rhwng rhai ohonynt, yn ôl Cadw, mae twmpathau yn y dywarchen sy’n dangos bod meini eraill yno. Mae’r cylch yn dal mwy o feini nag y gall y llygad eu cyfrif, rhai ohonynt dan y glaswellt.[[cite:" + _GH + "]]"),
    ("On the east side of the ring lies ‘a large fallen stone’, 2.2 metres long and 0.6 metres wide; on the west side is another, smaller stone, 1.2 metres long and 0.4 metres wide. The fallen stone on the east is the longest stone of the circle as Cadw measures it.[[cite:" + _GH + "]]",
     "Ar ochr ddwyreiniol y cylch mae maen mawr wedi cwympo, 2.2 metr o hyd a 0.6 metr o led; ar yr ochr orllewinol mae maen arall, llai, 1.2 metr o hyd a 0.4 metr o led. Y maen sydd wedi cwympo ar yr ochr ddwyreiniol yw maen hwyaf y cylch yn ôl mesuriadau Cadw.[[cite:" + _GH + "]]"),

    ("## The Two Tall Stones Beside the Circle",
     "## Y Ddau Faen Tal wrth Ochr y Cylch"),
    ("Outside the ring stand two standing stones, one to the east and one to the north. Around 3 metres east of the circle is a stone 1.8 metres high, 0.5 metres wide and 0.7 metres deep. It sits in a slight hollow, with small stones at its foot on the north and south sides, and 3 metres to the south of it is a smaller stone, 0.4 metres high and 0.6 metres wide and deep.[[cite:" + _GH + "]]",
     "Y tu allan i’r cylch saif dau faen hir, un i’r dwyrain ac un i’r gogledd. Tua 3 metr i’r dwyrain o’r cylch mae maen 1.8 metr o uchder, 0.5 metr o led a 0.7 metr o ddyfnder. Saif mewn pant bach, a cherrig bychain wrth ei droed ar yr ochrau gogleddol a deheuol, a 3 metr i’r de ohono mae maen llai, 0.4 metr o uchder a 0.6 metr o led a dyfnder.[[cite:" + _GH + "]]"),
    ("!! mon-grey-hill-stone", "!! mon-grey-hill-stone"),
    ("To the north of the circle lie three large stones, each 0.4 metres high, and beyond them rises the tallest stone on the hill: ‘a large standing stone 2m high, 1m wide and 0.4m deep.’ It leans slightly towards the east and, like its partner, it stands in a slight hollow.[[cite:" + _GH + "]]",
     "I’r gogledd o’r cylch gorwedd tri maen mawr, pob un 0.4 metr o uchder, a thu hwnt iddynt cwyd y maen talaf ar y bryn: maen hir mawr 2 fetr o uchder, 1 metr o led a 0.4 metr o ddyfnder. Mae’n gwyro ychydig tua’r dwyrain ac, fel ei bartner, saif mewn pant bach.[[cite:" + _GH + "]]"),
    ("So Grey Hill holds more than a ring. It holds a circle of eleven stones, two fallen and the rest low in the turf, with a tall stone at its east side and a taller one beyond a row of three to its north, and smaller stones at their feet. Cadw counts all of these as one scheduled monument.[[cite:" + _GH + "]]",
     "Felly mae Grey Hill yn dal mwy na chylch. Mae’n dal cylch o un maen ar ddeg, dau wedi cwympo a’r gweddill yn isel yn y dywarchen, â maen tal wrth ei ochr ddwyreiniol ac un talach y tu hwnt i res o dri i’r gogledd ohono, a cherrig llai wrth eu traed. Mae Cadw yn cyfrif y cyfan yn un heneb gofrestredig.[[cite:" + _GH + "]]"),

    ("## Why Is It Called Grey Hill?",
     "## Pam y’i Gelwir yn Grey Hill?"),
    ("William Coxe gave the hill its Cymraeg (Welsh) name in his Historical Tour in Monmouthshire of 1801. Of the village of Llanfair Discoed he wrote: ‘The village is situated under two hills of an oblong shape, covered with heath and russet herbage, which make a conspicuous figure, and are seen at a considerable distance. The one is called Mynwdd Llwyd, or the Grey Hill, and the other Allt yr Arfaid, or Wolves’ Cliff.’[[cite:" + _CXG + "]]",
     "Rhoddodd William Coxe enw Cymraeg y bryn yn ei Historical Tour in Monmouthshire yn 1801. Am bentref Llanfair Is Coed, ysgrifennodd fod y pentref yn sefyll dan ddau fryn hirgul, wedi’u gorchuddio â grug a phorfa goch-frown, sy’n amlwg iawn ac i’w gweld o bell. Yn ei eiriau ef, gelwir y naill yn ‘Mynwdd Llwyd’, y Bryn Llwyd, a’r llall yn Allt yr Arfaid, Clogwyn y Bleiddiaid.[[cite:" + _CXG + "]]"),
    ("Coxe printed the first word as ‘Mynwdd’; Herbert Evans, in 1911, wrote ‘the Mynydd Lwyd (Grey Hill)’. Mynydd is a mountain or hill, and llwyd, in the words of the University of Wales dictionary, is ‘grey, faint (of colour, light, &c.); pale, pallid, wan; russet, brown’. The English name Grey Hill is the Cymraeg name turned word for word.[[cite:" + _CXG + "," + _EVG + "," + _GLW + "]]",
     "Argraffodd Coxe y gair cyntaf yn ‘Mynwdd’; ysgrifennodd Herbert Evans, yn 1911, ‘the Mynydd Lwyd (Grey Hill)’. Ystyr mynydd yw mynydd neu fryn, a llwyd, yng ngeiriau Geiriadur Prifysgol Cymru, yw ‘O liw sy’n gymysgedig o ddu a gwyn, o liw lludw neu blwm’. Mae’r enw Saesneg Grey Hill yn troi’r enw Cymraeg air am air.[[cite:" + _CXG + "," + _EVG + "," + _GLW + "]]"),
    ("The same colour word names the tomb on the far side of the hill. Evans called Gaer Llwyd, 2.1 miles to the north-north-east, ‘the Gaer Lwyd (or more correctly the Garn Lwyd), that is the Grey Cairn’. Its story is told on its own page.[[cite:" + _EV26 + "]]",
     "Mae’r un gair lliw yn enwi’r beddrod ar ochr bellaf y bryn. Galwodd Evans Gaer Llwyd, 2.1 milltir i’r gogledd-gogledd-ddwyrain, yn Garn Lwyd, sef y Garnedd Lwyd. Adroddir ei hanes ar ei thudalen ei hun.[[cite:" + _EV26 + "]]"),
    ("Coxe also gave the meaning of the village name. The castle, he wrote, ‘takes its name from the contiguous church, which is dedicated to St. Mary; Lan-vair in Welsh signifying “The church of Mary.” It is also called Lan-vair is Coed, or “below the wood.”’ The wood is Wentwood, the great forest that the road from the village crossed.[[cite:" + _CXG + "]]",
     "Rhoddodd Coxe hefyd ystyr enw’r pentref. Yn ei eiriau ef, mae’r castell yn cymryd ei enw o’r eglwys gyfagos, a gysegrwyd i Fair; ystyr Llanfair yw eglwys Fair, ac fe’i gelwir hefyd yn Llanfair Is Coed, sef islaw’r coed. Y coed yw Coed Gwent, y goedwig fawr a groesai’r ffordd o’r pentref.[[cite:" + _CXG + "]]"),

    ("## What Did Herbert Evans Record on Mynydd Llwyd?",
     "## Beth a Gofnododd Herbert Evans ar Fynydd Llwyd?"),
    ("In his Monmouthshire of 1911 Herbert Evans set down the antiquities of the hill in a single paragraph. ‘Other menhirs and various remains are found at Trellech and on the Mynydd Lwyd (Grey Hill),’ he began, and went on: ‘On the Mynydd Lwyd are three or four groups of burial mounds consisting of earth and stones, some still containing cists, the most interesting of which is enclosed by a stone circle 32 ft. in diameter.’[[cite:" + _EVG + "]]",
     "Yn ei Monmouthshire yn 1911 cofnododd Herbert Evans hynafiaethau’r bryn mewn un paragraff. Dechreuodd trwy ddweud bod meini hirion eraill a gweddillion amrywiol i’w cael yn Nhryleg ac ar Fynydd Llwyd, ac aeth ymlaen: ar Fynydd Llwyd, meddai, mae tri neu bedwar grŵp o dwmpathau claddu o bridd a cherrig, rhai’n dal i gynnwys cistiau, a’r mwyaf diddorol ohonynt wedi’i amgáu gan gylch cerrig 32 troedfedd ar draws.[[cite:" + _EVG + "]]"),
    ("He added: ‘There are also two menhirs 7 ft. 6 in. and 5 ft. 9 in. in height.’ Menhir is the word that the University of Wales dictionary sets beside the Cymraeg maen hir, the long stone: it gives maen hir as ‘long-stone, standing stone, monolith, menhir’, and hir as ‘long, tall, lengthy, extensive’.[[cite:" + _EVG + "," + _GMA + "," + _GHI + "]]",
     "Ychwanegodd fod yno hefyd ddau faen hir, 7 troedfedd 6 modfedd a 5 troedfedd 9 modfedd o uchder. Defnyddiodd Evans y gair menhir, a rydd y geiriadur wrth ochr y gair Cymraeg maen hir: mae Geiriadur Prifysgol Cymru yn rhoi maen hir am garreg ar ei sefyll, monolith, ac ystyr hir yw ‘long, tall, lengthy, extensive’.[[cite:" + _EVG + "," + _GMA + "," + _GHI + "]]"),
    ("Evans’s record and Cadw’s are told here side by side, each in its own figures: Evans’s circle of 32 feet and his two standing stones, and Cadw’s circle of around 10 metres with a stone of 2 metres to its north and one of 1.8 metres to its east. Evans also wrote of burial mounds and cists, which Cadw’s record of the circle does not describe.[[cite:" + _EVG + "," + _GH + "]]",
     "Adroddir cofnod Evans a chofnod Cadw yma ochr yn ochr, pob un yn ei ffigurau ei hun: cylch Evans o 32 troedfedd a’i ddau faen hir, a chylch Cadw o tua 10 metr â maen 2 fetr i’r gogledd ohono ac un 1.8 metr i’r dwyrain. Ysgrifennodd Evans hefyd am dwmpathau claddu a chistiau, nad yw cofnod Cadw o’r cylch yn eu disgrifio.[[cite:" + _EVG + "," + _GH + "]]"),
    ("He closed his account with a judgement on the hill as a whole: ‘All these remains have suffered much from treasure-seekers and others, but enough is left to show that this hill must long have been used as a cemetery by the early inhabitants of the district.’[[cite:" + _EVG + "]]",
     "Caeodd ei ddisgrifiad â barn ar y bryn cyfan: dioddefodd yr holl weddillion hyn lawer gan helwyr trysor ac eraill, meddai, ond erys digon i ddangos bod y bryn hwn wedi bod yn fynwent am amser hir i drigolion cynnar yr ardal.[[cite:" + _EVG + "]]"),

    ("## Llanfair Discoed and Caerwent Below the Hill",
     "## Llanfair Is Coed a Chaer-went islaw’r Bryn"),
    ("Evans described Llanfair Discoed as ‘a small village at the foot of the Grey Hill, two miles north-west of Caerwent, with ruins of a thirteenth century castle.’ Coxe had described that castle more than a century before. ‘Lanvair castle,’ he wrote, ‘is situated about a mile and a half from Penhow, and two miles to the north-west of Caerwent, near the high road leading from the new passage to Usk. The ruins occupy a gentle eminence above the church.’[[cite:" + _EVL + "," + _CXL + "]]",
     "Disgrifiodd Evans Lanfair Is Coed fel pentref bach wrth droed Grey Hill, ddwy filltir i’r gogledd-orllewin o Gaer-went, ag adfeilion castell o’r drydedd ganrif ar ddeg. Roedd Coxe wedi disgrifio’r castell hwnnw fwy na chanrif ynghynt. Yn ei eiriau ef, saif castell Llanfair tua milltir a hanner o Ben-hŵ a dwy filltir i’r gogledd-orllewin o Gaer-went, ger y briffordd o’r New Passage i Frynbuga, a’r adfeilion ar godiad tir graddol uwchben yr eglwys.[[cite:" + _EVL + "," + _CXL + "]]"),
    ("‘The castle was once a large building,’ Coxe went on, ‘as is evident from the foundations’, and its walls were in no part less than seven feet thick. From the top of its round tower he looked out on ‘a pleasing prospect of an undulating and woody country.’[[cite:" + _CXL + "]]",
     "Aeth Coxe ymlaen i ddweud bod y castell unwaith yn adeilad mawr, fel y dengys y sylfeini, ac nad oedd ei furiau yn unman yn llai na saith troedfedd o drwch. O ben ei dŵr crwn gwelodd olygfa ddymunol dros wlad donnog a choediog.[[cite:" + _CXL + "]]"),
    ("Behind the village and the hill lay the forest. The road from Llanfair to Striguil castle, Coxe wrote, ‘crosses the Wentwood, a large forest, remarkable in the history of Monmouthshire. It was once of very considerable extent, but is now more confined, and contains 2170 acres.’[[cite:" + _CXG + "]]",
     "Y tu ôl i’r pentref a’r bryn roedd y goedwig. Mae’r ffordd o Lanfair i gastell Striguil, ysgrifennodd Coxe, yn croesi Coed Gwent, coedwig fawr, nodedig yn hanes Sir Fynwy, a fu unwaith yn helaeth iawn ond sydd bellach yn llai, ac yn cynnwys 2,170 erw.[[cite:" + _CXG + "]]"),
    ("South-east of the hill lies Caerwent. Coxe wrote that at the coming of the Romans this country was part of the territory of the Silures, and that ‘Caerwent, which afterwards became a Roman station under the name of Venta Silurum, was their capital’. In his day the town was ‘now reduced to an inconsiderable village’, but its walls still stood: he ‘more than once made the circuit of the walls’, measured the longer sides at 505 yards and the shorter at 390, and judged their height to be ‘from 12 to 24 feet’, the southern wall ‘the most perfect, and for a considerable length almost entire’.[[cite:" + _CXS + "," + _CXC + "]]",
     "I’r de-ddwyrain o’r bryn mae Caer-went. Ysgrifennodd Coxe fod y wlad hon, pan ddaeth y Rhufeiniaid, yn rhan o diriogaeth y Silwriaid, ac mai Caer-went, a ddaeth wedyn yn orsaf Rufeinig dan yr enw Venta Silurum, oedd eu prifddinas. Yn ei ddydd ef roedd y dref wedi dirywio’n bentref di-nod, ond roedd ei muriau’n dal i sefyll: cerddodd eu cylch fwy nag unwaith, mesurodd yr ochrau hwyaf yn 505 llath a’r byrraf yn 390, a barnodd eu bod rhwng 12 a 24 troedfedd o uchder, a’r mur deheuol y mwyaf cyflawn, bron yn gyfan am gryn hyd.[[cite:" + _CXS + "," + _CXC + "]]"),
    ("The stones on Grey Hill are older by far than those walls. Cadw dates the circle probably to the Bronze Age, c. 2300–800 BC, so the ring stood on the hill long before Caerwent was the capital of the Silures. The stories of the hillfort and the Roman town are told on their own pages.[[cite:" + _GH + "," + _CXS + "]]",
     "Mae meini Grey Hill yn llawer hŷn na’r muriau hynny. Mae Cadw yn dyddio’r cylch i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, felly safai’r cylch ar y bryn ymhell cyn i Gaer-went fod yn brifddinas y Silwriaid. Adroddir hanes y fryngaer a’r dref Rufeinig ar eu tudalennau eu hunain.[[cite:" + _GH + "," + _CXS + "]]"),

    ("## The Llangibby Bottom Stone by the Usk",
     "## Maen Llangibby Bottom ger Wysg"),
    ("West of Wentwood lies the vale of the Usk. Cadw places the Llangibby Bottom stone ‘in a field on the flood plain of the river Usk E of Llangibby’. It is a stone of ‘a reddish conglomerate’, 1.7 metres high, only 0.3 metres thick, and 1.8 metres wide at the base, wider than it is high, and it ‘tapers to a point at the top’. It stands in a shallow depression 3 metres long by 2 metres wide.[[cite:" + _LB + "]]",
     "I’r gorllewin o Goed Gwent mae dyffryn Wysg. Mae Cadw yn gosod maen Llangibby Bottom mewn cae ar orlifdir afon Wysg i’r dwyrain o Langybi. Maen o gyd-dyrfaen cochlyd ydyw, 1.7 metr o uchder, dim ond 0.3 metr o drwch, ac 1.8 metr o led wrth ei fôn, yn lletach nag y mae’n uchel, ac mae’n meinhau i bwynt ar y brig. Saif mewn pant bas 3 metr o hyd a 2 fetr o led.[[cite:" + _LB + "]]"),
    ("Its shape is that of a broad, thin blade: a wide face of red stone that narrows upwards to a point. Llangibby Castle stands 1.2 miles to the west-north-west of it, west of the village, and Usk Castle is 2.5 miles to the north.[[cite:" + _LB + "]]",
     "Llafn llydan, tenau yw ei siâp: wyneb llydan o garreg goch sy’n culhau tuag i fyny at bwynt. Saif Castell Tregrug 1.2 milltir i’r gorllewin-gogledd-orllewin ohono, i’r gorllewin o’r pentref, ac mae Castell Brynbuga 2.5 milltir i’r gogledd.[[cite:" + _LB + "]]"),
    ("Coxe came down to the village by the upper road from Caerleon. ‘I descended to Langibby,’ he wrote, ‘which takes its name from the church, dedicated to St. Cibby, or Kebbius.’ From the house below the castle, he wrote, ‘the Usk sweeps along a rich and narrow vale’. Evans, in 1911, placed Llangybi ‘on the Usk, about three miles south of the town of Usk’, with ‘an interesting unspoilt church, and the ruins of a castle.’[[cite:" + _CXB + "," + _EVL + "]]",
     "Daeth Coxe i lawr i’r pentref ar hyd y ffordd uchaf o Gaerllion. Yn ei eiriau ef, disgynnodd i Langybi, sy’n cymryd ei enw o’r eglwys a gysegrwyd i Gybi Sant. O’r tŷ islaw’r castell, meddai, mae Wysg yn ysgubo ar hyd dyffryn cyfoethog a chul. Gosododd Evans, yn 1911, Langybi ar lan Wysg, tua thair milltir i’r de o dref Brynbuga, ag eglwys ddiddorol heb ei difetha ac adfeilion castell.[[cite:" + _CXB + "," + _EVL + "]]"),
    ("The stone in the field below stands in that rich and narrow vale, on the low ground by the river that Cadw calls the flood plain of the Usk.[[cite:" + _LB + "," + _CXB + "]]",
     "Saif y maen yn y cae islaw yn y dyffryn cyfoethog a chul hwnnw, ar y tir isel ger yr afon a eilw Cadw yn orlifdir Wysg.[[cite:" + _LB + "," + _CXB + "]]"),

    ("## The Rogiet Stone",
     "## Maen Rogiet"),
    ("South of Grey Hill, towards the Severn, 3.6 miles south of the circle, stands the stone that Cadw names by its place: the Standing Stone 252m South of Bencroft Lane, Rogiet. It is 2.3 miles south-west of Caerwent and 2.6 miles west of Caldicot Castle.[[cite:" + _RO + "]]",
     "I’r de o Grey Hill, tua Hafren, 3.6 milltir i’r de o’r cylch, saif y maen y mae Cadw yn ei enwi wrth ei le: y Maen Hir 252m i’r De o Lôn Bencroft, Rogiet. Mae 2.3 milltir i’r de-orllewin o Gaer-went a 2.6 milltir i’r gorllewin o Gastell Cil-y-coed.[[cite:" + _RO + "]]"),
    ("!! mon-rogiet-stone", "!! mon-rogiet-stone"),
    ("It is a tall stone, 2.4 metres high and 1.5 metres wide, and like the Llangibby stone it ‘tapers to a point at the top’. It stands in a shallow depression 0.3 metres deep, and it leans slightly towards the north.[[cite:" + _RO + "]]",
     "Maen tal ydyw, 2.4 metr o uchder ac 1.5 metr o led, ac fel maen Llangybi mae’n meinhau i bwynt ar y brig. Saif mewn pant bas 0.3 metr o ddyfnder, ac mae’n gwyro ychydig tua’r gogledd.[[cite:" + _RO + "]]"),
    ("The Rogiet stone, the Llangibby Bottom stone and the two tall stones on Grey Hill each stand in a slight hollow or shallow depression, as Cadw records for every one of them.[[cite:" + _GH + "," + _LB + "," + _RO + "]]",
     "Mae maen Rogiet, maen Llangibby Bottom a’r ddau faen tal ar Grey Hill bob un yn sefyll mewn pant bach neu bant bas, fel y mae Cadw yn ei gofnodi ar gyfer pob un ohonynt.[[cite:" + _GH + "," + _LB + "," + _RO + "]]"),

    ("## The Druidstone at Michaelston-y-Fedw",
     "## Y Druidstone yn Llanfihangel-y-fedw"),
    ("The greatest of the four stands at the western edge of Gwent. Cadw records the Druidstone as ‘a large standing stone’ of sandstone, 3 metres high, 2.1 metres wide and 0.70 metres thick: the tallest stone on this page by more than half a metre. ‘It has been preserved as a garden feature in the grounds of the Victorian house which has taken its name.’[[cite:" + _DS + "]]",
     "Saif y mwyaf o’r pedwar ar ymyl orllewinol Gwent. Mae Cadw yn cofnodi’r Druidstone fel maen hir mawr o dywodfaen, 3 metr o uchder, 2.1 metr o led a 0.70 metr o drwch: y maen talaf ar y dudalen hon o fwy na hanner metr. Fe’i cadwyd yn nodwedd gardd yn nhir y tŷ Fictoraidd a gymerodd ei enw ohono.[[cite:" + _DS + "]]"),
    ("The house took the stone’s name, then, and not the other way round. The name joins the stone to the Druids, and it passed from the stone to the house and its grounds. In 1917 J. Kyrle Fletcher described the view from the top terrace of Cefn Mabli: ‘the view of the Bristol Channel, over the green groves of Druidstone is fair to look upon’.[[cite:" + _DS + "," + _FL + "]]",
     "Y tŷ a gymerodd enw’r maen, felly, nid fel arall. Mae’r enw’n cysylltu’r maen â’r derwyddon, ac fe aeth o’r maen i’r tŷ a’i dir. Yn 1917 disgrifiodd J. Kyrle Fletcher yr olygfa o deras uchaf Cefn Mabli: golygfa dros Fôr Hafren, dros lwyni gwyrdd Druidstone, sy’n hyfryd i’w gweld.[[cite:" + _DS + "," + _FL + "]]"),
    ("The stone is scheduled under Michaelston-y-Fedw, Llanfihangel-y-fedw, a parish that lay across the Rhymni. Samuel Lewis described it as lying in the most eastern part of Glamorgan, among Machen, Bassaleg, Marshfield, St Mellons, Llanedeyrn and Rudry, its surface mountainous, with much wood and water, fine meadows by the river, and a view of the Bristol Channel from its higher ground. Its Glamorgan hamlet of Llanvedw, he wrote, stood ‘on the right bank of the river Romney, over which there is a stone bridge’, and held two old family seats, Ruperra and Cefn Mabli.[[cite:" + _DS + "," + _LMI + "," + _LV + "]]",
     "Mae’r maen wedi’i gofrestru dan Lanfihangel-y-fedw, plwyf a orweddai ar draws afon Rhymni. Disgrifiodd Samuel Lewis ef yn rhan fwyaf dwyreiniol Morgannwg, rhwng Machen, Basaleg, Maerun, Llaneirwg, Llanedern a Rhydri, ei dir yn fynyddig, â llawer o goed a dŵr, dolydd braf ger yr afon, a golwg ar Fôr Hafren o’r tir uchaf. Safai ei bentrefan ym Morgannwg, Llanfedw, meddai, ar lan dde afon Rhymni, a phont garreg drosti, ac ynddo roedd dau hen blasty teuluol, Rhiwperra a Chefn Mabli.[[cite:" + _DS + "," + _LMI + "," + _LV + "]]"),
    ("Coxe crossed the same country. Turning off at the half-way house between Newport and Cardiff, he passed ‘the church of Lanvihangel Vedw, a handsome gothic edifice’, and came to the boundary: ‘The counties of Monmouth and Glamorgan are separated by the Rumney, over which is a stone bridge, leading to Kevenmably.’ Llanfedw keeps the name of Saint Medwy, whose story is told on his own page.[[cite:" + _CXV + "," + _LMI + ",lm-lbs-medwy]]",
     "Croesodd Coxe yr un wlad. Gan droi wrth y tŷ hanner ffordd rhwng Casnewydd a Chaerdydd, aeth heibio i eglwys Llanfihangel-y-fedw, adeilad Gothig hardd yn ei eiriau ef, a chyrraedd y ffin; mae afon Rhymni yn gwahanu siroedd Mynwy a Morgannwg, a phont garreg drosti yn arwain i Gefn Mabli. Mae Llanfedw yn cadw enw Medwy Sant, yr adroddir ei hanes ar ei dudalen ei hun.[[cite:" + _CXV + "," + _LMI + ",lm-lbs-medwy]]"),
    ("The Druidstone has old monuments round it. Gwern y Cleppa, the dolmen that Evans placed ‘near Tredegar Park’, is 2.4 miles to the east-north-east, and Ruperra Castle is 2.2 miles to the north-west. In 1855 Thomas Wakeman wrote that the name Gwal y filast, given ‘to several such monuments in Wales’, suggested that a cromlech once stood at a place of that name in St Mellons, the parish next to Michaelston-y-Fedw, ‘of which I believe there are now no remains.’[[cite:" + _DS + "," + _EV26 + "," + _WK26 + "," + _LMI + "]]",
     "Mae henebion hynafol o gwmpas y Druidstone. Mae Gwern y Cleppa, y gromlech a osododd Evans ger Parc Tredegyr, 2.4 milltir i’r dwyrain-gogledd-ddwyrain, ac mae Castell Rhiwperra 2.2 milltir i’r gogledd-orllewin. Yn 1855 ysgrifennodd Thomas Wakeman fod yr enw Gwâl y Filast, a roddir i sawl heneb o’r fath yng Nghymru, yn awgrymu bod cromlech wedi sefyll unwaith mewn lle o’r enw hwnnw yn Llaneirwg, y plwyf nesaf at Lanfihangel-y-fedw, ond nad oedd dim ohoni ar ôl, hyd y gwyddai ef.[[cite:" + _DS + "," + _EV26 + "," + _WK26 + "," + _LMI + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates all four monuments the same way: each probably dates to the Bronze Age, c. 2300–800 BC. They were raised by the people of Gwent in that age, who set a ring of stones on Grey Hill with tall stones beside it, and single stones by the Usk, towards the Severn and at Michaelston-y-Fedw.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pedair heneb yn yr un ffordd: pob un o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Fe’u codwyd gan bobl Gwent yn yr oes honno, a osododd gylch o feini ar Grey Hill a meini tal wrth ei ochr, a meini unigol ger Wysg, tua Hafren ac yn Llanfihangel-y-fedw.[[cite:" + _ALL + "]]"),
    ("Cadw names the rock of three of them. The blocks of the Grey Hill circle are conglomerate, the Llangibby Bottom stone is ‘a reddish conglomerate’, and the Druidstone is sandstone. Cadw gives no rock for the Rogiet stone, and so none is given here. Where Cadw gives heights, the Druidstone is the tallest at 3 metres, then the Rogiet stone at 2.4 metres, the northern stone on Grey Hill at 2 metres, its eastern stone at 1.8 metres, and the Llangibby Bottom stone at 1.7 metres.[[cite:" + _ALL + "]]",
     "Mae Cadw yn enwi craig tri ohonynt. Cyd-dyrfaen yw blociau cylch Grey Hill, cyd-dyrfaen cochlyd yw maen Llangibby Bottom, a thywodfaen yw’r Druidstone. Nid yw Cadw yn rhoi craig maen Rogiet, ac felly ni roddir dim yma. Lle mae Cadw yn rhoi uchder, y Druidstone yw’r talaf, yn 3 metr, yna maen Rogiet yn 2.4 metr, maen gogleddol Grey Hill yn 2 fetr, ei faen dwyreiniol yn 1.8 metr, a maen Llangibby Bottom yn 1.7 metr.[[cite:" + _ALL + "]]"),
    ("No dig is recorded at any of the four in their Cadw records, and no find.[[cite:" + _ALL + "," + _EVG + "]]",
     "Nid yw cofnodion Cadw yn nodi cloddio yn yr un o’r pedair, na dim a ddarganfuwyd.[[cite:" + _ALL + "," + _EVG + "]]"),

    ("## The Standing Stones of Gwent",
     "## Meini Hirion Gwent"),
    ("These four belong with other old stones of Gwent. The best known stand at Trellech. Thomas Wakeman wrote in 1855 that ‘the three meini-hirion at Trellech’ stood ‘in a line running nearly east and west; the largest is on the west, and is about 15 feet above the ground’, and that the place is named Trillech in a grant in the Book of Llandaf. He also recorded a loss: ‘Before the inclosure there was another maen-hir standing on the common, about a mile and a half north of the village, on a mound surrounded by a slight fosse; this has been broken up to mend the roads’. Harold’s Stones are told on their own page.[[cite:" + _WKT + "]]",
     "Mae’r pedwar hyn yn perthyn gyda meini hynafol eraill Gwent. Saif yr enwocaf yn Nhryleg. Ysgrifennodd Thomas Wakeman yn 1855 fod tri maen hir Tryleg yn sefyll mewn rhes bron o’r dwyrain i’r gorllewin, a’r mwyaf i’r gorllewin, tua 15 troedfedd uwchben y ddaear, a bod y lle’n cael ei enwi’n Trillech mewn rhodd yn Llyfr Llandaf. Cofnododd golled hefyd: cyn cau’r tir, meddai, roedd maen hir arall yn sefyll ar y comin, tua milltir a hanner i’r gogledd o’r pentref, ar dwmpath a ffos fas o’i amgylch, ac fe’i torrwyd i drwsio’r ffyrdd. Adroddir hanes Cerrig Harold ar eu tudalen eu hunain.[[cite:" + _WKT + "]]"),
    ("The older tombs of the first farmers stand among them: Gaer Llwyd beyond Grey Hill, Heston Brake and Thornwell by the Severn, and Gwern y Cleppa near the Druidstone. Across Wales the same company of standing stones and circles runs from Maen Llia in Brycheiniog to the circles of the Usk headwaters and the Harold Stone in Pembrokeshire, each told on its own page on this site.[[cite:" + _EV26 + ",m26-cadw-heston,m26-cadw-thornwell,d10s-cadw-llia,m59-cadw-nanttarw]]",
     "Mae beddrodau hŷn y ffermwyr cyntaf yn sefyll yn eu plith: Gaer Llwyd y tu hwnt i Grey Hill, Heston Brake a Thornwell ger Hafren, a Gwern y Cleppa ger y Druidstone. Ar draws Cymru mae’r un cwmni o feini hirion a chylchoedd yn ymestyn o Faen Llia ym Mrycheiniog i gylchoedd blaenau Wysg a Maen Harold yn Sir Benfro, pob un wedi’i adrodd ar ei dudalen ei hun ar y wefan hon.[[cite:" + _EV26 + ",m26-cadw-heston,m26-cadw-thornwell,d10s-cadw-llia,m59-cadw-nanttarw]]"),

    ("## Grey Hill and the Stones of Gwent Today",
     "## Grey Hill a Meini Gwent Heddiw"),
    ("From the ring on Grey Hill to the pillar in the garden at Michaelston-y-Fedw, these four monuments mark Gwent from Wentwood to the Rhymni. Their builders set eleven blocks of conglomerate in a circle on the hill with tall stones beside it, raised a red blade of stone by the Usk, a tall pointed stone at Rogiet, and a great slab of sandstone at Michaelston-y-Fedw. Long after them Caerwent below the hill became the capital of the Silures, a castle rose at Llanfair, and the Cymry named the hill Mynydd Llwyd, the Grey Hill, a name that William Coxe set down in 1801. The stones still stand in their hollows, the circle still holds its stones under the turf, and the Druidstone still carries the name that it gave to the house beside it.[[cite:" + _ALL + "," + _CXS + "," + _CXL + "," + _CXG + "]]",
     "O’r cylch ar Grey Hill i’r golofn yn yr ardd yn Llanfihangel-y-fedw, mae’r pedair heneb hyn yn nodi Gwent o Goed Gwent i Rymni. Gosododd eu codwyr un bloc ar ddeg o gyd-dyrfaen mewn cylch ar y bryn a meini tal wrth ei ochr, codi llafn coch o garreg ger Wysg, maen tal pigfain yn Rogiet, a slab mawr o dywodfaen yn Llanfihangel-y-fedw. Ymhell ar eu hôl daeth Caer-went islaw’r bryn yn brifddinas y Silwriaid, codwyd castell yn Llanfair, ac enwodd y Cymry y bryn yn Fynydd Llwyd, enw a gofnododd William Coxe yn 1801. Mae’r meini’n dal i sefyll yn eu pantiau, mae’r cylch yn dal ei feini dan y dywarchen, ac mae’r Druidstone yn dal i gario’r enw a roddodd i’r tŷ wrth ei ochr.[[cite:" + _ALL + "," + _CXS + "," + _CXL + "," + _CXG + "]]"),

    ("-> place-caerwent.html | Caerwent (Roman site)",
     "-> place-caerwent.html | Caer-went (safle Rhufeinig)"),
    ("-> place-churchyard-crosses-of-bedwas-bedwellty-and-st-mellons.html | The Churchyard Crosses of Bedwas, Bedwellty and St Mellons",
     "-> place-churchyard-crosses-of-bedwas-bedwellty-and-st-mellons.html | Croesau Mynwentydd Bedwas, Bedwellte a Llaneirwg"),
    ("-> town-caerwent.html | Caerwent (town)",
     "-> town-caerwent.html | Caer-went (tref)"),
    ("-> place-llanmelin.html | Llanmelin Wood hillfort",
     "-> place-llanmelin.html | Bryngaer Coed Llanmelin"),
    ("-> place-gaer-llwyd-burial-chamber.html | Gaer Llwyd Burial Chamber",
     "-> place-gaer-llwyd-burial-chamber.html | Siambr Gladdu Gaer Llwyd"),
    ("-> place-heston-brake-and-thornwell-long-barrows.html | Heston Brake and Thornwell: Long Barrows by the Severn",
     "-> place-heston-brake-and-thornwell-long-barrows.html | Heston Brake a Thornwell: Hirgrugau Glan Hafren"),
    ("-> place-gwern-y-cleppa-long-barrow.html | Gwern y Cleppa Long Barrow",
     "-> place-gwern-y-cleppa-long-barrow.html | Hirgrug Gwern y Cleppa"),
    ("-> place-harolds-stones-trellech.html | Harold’s Stones, Trellech",
     "-> place-harolds-stones-trellech.html | Cerrig Harold, Tryleg"),
    ("-> place-penhow-castle.html | Penhow Castle",
     "-> place-penhow-castle.html | Castell Pen-hŵ"),
    ("-> place-llangibby-castle.html | Llangibby Castle",
     "-> place-llangibby-castle.html | Castell Tregrug"),
    ("-> place-usk-castle.html | Usk Castle",
     "-> place-usk-castle.html | Castell Brynbuga"),
    ("-> place-caldicot-castle.html | Caldicot Castle",
     "-> place-caldicot-castle.html | Castell Cil-y-coed"),
    ("-> place-ruperra-castle.html | Ruperra Castle",
     "-> place-ruperra-castle.html | Castell Rhiwperra"),
    ("-> person-medwy.html | Saint Medwy",
     "-> person-medwy.html | Medwy Sant"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> place-stone-circles-of-the-usk-headwaters.html | The Stone Circles of the Usk Headwaters",
     "-> place-stone-circles-of-the-usk-headwaters.html | Cylchoedd Cerrig Blaenau Wysg a’r Mynydd Du"),
    ("-> place-harold-stone-and-the-stones-of-rhos.html | The Harold Stone and the Standing Stones of Rhos",
     "-> place-harold-stone-and-the-stones-of-rhos.html | Maen Harold a Meini Hirion Rhos"),
    ("-> town-usk.html | Usk",
     "-> town-usk.html | Brynbuga"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("grey-hill-and-the-standing-stones-of-gwent", "Grey Hill and the Standing Stones of Gwent", "Grey Hill a Meini Hirion Gwent", "ancient", 51.63798, -2.81368,
     "Bronze Age", "stone", "",
     "Four Bronze Age monuments of Gwent: the stone circle and its two tall stones on Grey Hill above Llanfair Discoed, and the standing stones of Llangibby Bottom by the Usk, Rogiet near Caldicot, and the Druidstone at Michaelston-y-Fedw.",
     "Pedair heneb o’r Oes Efydd yng Ngwent: y cylch cerrig a’i ddau faen tal ar Grey Hill uwchben Llanfair Is Coed, a meini hirion Llangibby Bottom ger Wysg, Rogiet ger Cil-y-coed, a’r Druidstone yn Llanfihangel-y-fedw."),
]

PHOTOS = {
 'grey-hill-and-the-standing-stones-of-gwent': ('Stone Circle and Standing Stone on Gray Hill - geograph.org.uk - 3199505.jpg', 'The stone circle and standing stone on Grey Hill, above Llanfair Discoed', 'Y cylch cerrig a’r maen hir ar Grey Hill, uwchben Llanfair Is Coed', "Jeremy Bolwell, CC BY-SA 2.0"),
}
