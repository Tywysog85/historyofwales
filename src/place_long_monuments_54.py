"""The fuller place pages, monuments of Wales, batch 27, part 54 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled stone circles in the hills of Ceredigion: Ffridd
Newydd stone circle, also known as Moel y Llyn, Ceulanamaesmawr (CD234); the stone circle and round cairns at Hirnant,
Blaenrheidol (CD014); and the stone circle and associated structures on Bryn y Gorlan, Llanddewi Brefi (CD136). Page
id "stone-circles-of-the-ceredigion-hills", pinned at Hirnant.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night27.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered for the three circles, so no Coflein cite is given for them)
and printed accounts read on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Ceulan',
'Llanvihangel Geneu 'r Glyn', 'Llanbadarn Ucha yn y Croythen', 'Llanidloes' (for Pumlumon) and 'Llandewy-Brevi'; and
Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (1808), on the rivers Rheidol, Ceulan and
Teifi, the mines, Gwely Taliesin, the circles of the county, and the parish of Llanddewi Brefi. Site cites reused by
key: g19-coflein-beddtaliesin (src/proper_g19.py); g31-coflein-hyddgen and g31-coflein-covenant (src/proper_g31.py);
banc-museum (src/event_long_britons.py).
Care taken: Cadw's words for each circle as Cadw gives them ("probably Bronze Age" stays probably; no closer date range
is given, since these three records give none); Bryn y Gorlan is described plainly as Cadw records what is there now,
with the ten stones reported in 1980 given as reported; the mound "may mark" the fallen stone's place, as Cadw has it;
no dig, find or old writer is claimed for any of the three circles, since none was found in the sources read; the
name Hirnant is matched only to Meyrick's brook of the same name, never claimed as the same spot; Meyrick's "Llyn y
voel" is given in his words and not named as the lake of Moel y Llyn; Meyrick's own doubts about Gwely Taliesin and
the Brefi ox are left out (project rule: nothing that casts doubt on Welsh traditions), and the traditions are told
in his and Lewis's words.
Distances from lat/lon (Cadw: Moel y Llyn 52.50275, -3.91534; Hirnant 52.43864, -3.83563; Bryn y Gorlan 52.17636,
-3.83044; site places: Aberystwyth Castle 52.4133, -4.0895; Nant-y-moch 52.4600, -3.8338; Llywernog 52.4097, -3.8617;
Cwmystwyth 52.357, -3.768; Llanddewi Brefi 52.180, -3.957; Tregaron 52.2195, -3.9329 (src/eisteddfod.py);
Pontrhydfendigaid 52.2826, -3.8630 (src/villages.py); Cerrig Duon 51.873, -3.670; Gors Fawr 51.931, -4.715; Druids'
Circle 53.253, -3.916): Moel y Llyn to Hirnant 5.6 miles SE (142), to Aberystwyth Castle 9.6 SW (229), to Nant-y-moch
4.5 SE (130); Hirnant to Nant-y-moch 1.5 N (2), to Llywernog 2.3 SSW (208), to Aberystwyth Castle 10.8 W (260), to
Cwmystwyth 6.3 SSE (153), to Bryn y Gorlan 18.1 S (179); Bryn y Gorlan to Llanddewi Brefi 5.4 W (272), to Tregaron
5.3 NW (304), to Pontrhydfendigaid 7.5 N (349), to Cwmystwyth 12.8 NNE (11), to Cerrig Duon 22.0 SSE (161), to Gors
Fawr 41.2 WSW (246); Moel y Llyn to the Druids' Circle 51.8 N (359).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m54-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_MEY = ("Samuel Rush Meyrick (scan on the Internet Archive)", "Samuel Rush Meyrick (sgan ar yr Internet Archive)")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_MEYT = "The History and Antiquities of the County of Cardigan (London, 1808)"

_MY = "m54-cadw-moelyllyn"
_HI = "m54-cadw-hirnant"
_BG = "m54-cadw-gorlan"
_ALL = _MY + "," + _HI + "," + _BG
_LC = "m54-lewis-ceulan"
_LG = "m54-lewis-genau"
_LY = "m54-lewis-ysbyty"
_LP = "m54-lewis-pumlumon"
_LB = "m54-lewis-brefi"
_MR = "m54-meyrick-rheidol"
_MC = "m54-meyrick-ceulan"
_MT = "m54-meyrick-taliesin"
_MM = "m54-meyrick-mines"
_MB = "m54-meyrick-brefi"
_MK = "m54-meyrick-circles"
_MG = "m54-meyrick-gorlan"
_BT = "g19-coflein-beddtaliesin"
_HY = "g31-coflein-hyddgen"
_CV = "g31-coflein-covenant"
_BM = "banc-museum"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_MY] = src(
    "Cadw: CD234", "Cadw: CD234", "Ffridd Newydd stone circle c. 600 m north-west of, Ceulanamaesmawr, scheduled monument CD234", *_CADW,
    "Cadw’s description: a stone circle, also known as Moel y Llyn, and an associated standing stone, both probably of the Bronze Age, in a saddle between Moel y Llyn to the east and Moel y Garn to the west. The circle is oval, about 23 m north to south by 21.5 m east to west, and is marked by 33 upright stones, none more than 0.4 m high; the western side is better preserved. An earthfast standing stone about 0.3 m high lies about 30 m to the west.",
    "Disgrifiad Cadw: cylch cerrig, a elwir hefyd yn Foel y Llyn, a maen hir cysylltiedig, y ddau o’r Oes Efydd yn ôl pob tebyg, mewn bwlch rhwng Moel y Llyn i’r dwyrain a Moel y Garn i’r gorllewin. Mae’r cylch yn hirgrwn, tua 23 m o’r gogledd i’r de wrth 21.5 m o’r dwyrain i’r gorllewin, a’i ffin wedi’i nodi gan 33 o feini unionsyth, dim un dros 0.4 m o uchder; mae’r ochr orllewinol mewn cyflwr gwell. Mae maen hir wedi’i sefydlu yn y ddaear, tua 0.3 m o uchder, tua 30 m i’r gorllewin.",
    url=_AM + "129591-ffridd-newydd-stone-circle-c600m-north-west-of-ceulanamaesmawr")
CITES[_HI] = src(
    "Cadw: CD014", "Cadw: CD014", "Stone Circle and Round Cairns, Hirnant, Blaenrheidol, scheduled monument CD014", *_CADW,
    "Cadw’s description: a stone circle and a pair of cairns, probably of the Bronze Age, on a gentle valley slope overlooking the Afon Rheidol to the north-west. A: a circle of 16 small irregular stones, 6 m in diameter, with an outlying upright stone about 22 m to the south. B: about 50 m south, a circular cairn 8 m in diameter, rounded, 0.7 m high. C: a rectangular open cist about 80 m south-south-west of B, aligned east to west, about 1.8 m long, 0.6 m wide and 0.3 m deep; one side stone and one end stone are missing.",
    "Disgrifiad Cadw: cylch cerrig a phâr o garneddau, o’r Oes Efydd yn ôl pob tebyg, ar lethr dyffryn graddol yn edrych dros afon Rheidol i’r gogledd-orllewin. A: cylch o 16 o feini bach afreolaidd, 6 m ar draws, â maen unionsyth allanol tua 22 m i’r de. B: tua 50 m i’r de, carnedd gron 8 m ar draws, yn grwn ei ffurf, 0.7 m o uchder. C: cist agored hirsgwar tua 80 m i’r de-dde-orllewin o B, yn gorwedd o’r dwyrain i’r gorllewin, tua 1.8 m o hyd, 0.6 m o led a 0.3 m o ddyfnder; mae un maen ochr ac un maen pen ar goll.",
    url=_AM + "131659-stone-circle-and-round-cairns-hirnant-blaenrheidol")
CITES[_BG] = src(
    "Cadw: CD136", "Cadw: CD136", "Stone Circle and Associated Structures on Bryn y Gorlan, Llanddewi Brefi, scheduled monument CD136", *_CADW,
    "Cadw’s description: a group of monuments, probably of the Bronze Age, close to the highest point of the plateau: a stone circle (SN 74890 54695), a fallen standing stone, a small mound and a stone setting. Ten stones forming a semi-circle about 18 m across were reported in 1980; four stand clear today and a fifth can be felt by probing; the highest is 0.9 m, the smallest stumps 0.1 m. The fallen monolith lies 90 m to the south-east, broken at its base, and is thought to have stood about 1.8 m high, 1.5 m wide and 0.3 m thick. A low mound 2.5 m across and 0.15 m high, with a circular hollow at its centre, may mark the stone’s former position. The stone setting is a broken ring of upright or leaning slabs round an irregular area about 1.5 m across.",
    "Disgrifiad Cadw: grŵp o henebion, o’r Oes Efydd yn ôl pob tebyg, yn agos at fan uchaf y llwyfandir: cylch cerrig (SN 74890 54695), maen hir wedi syrthio, twmpath bach a threfniant o gerrig. Cofnodwyd deg maen yn ffurfio hanner cylch tua 18 m ar draws yn 1980; mae pedwar yn sefyll yn glir heddiw a gellir teimlo’r pumed drwy brocio; yr uchaf yw 0.9 m, a’r bonion lleiaf 0.1 m. Mae’r maen hir a syrthiodd yn gorwedd 90 m i’r de-ddwyrain, wedi torri wrth ei fôn, a chredir iddo sefyll tua 1.8 m o uchder, 1.5 m o led a 0.3 m o drwch. Gallai twmpath isel 2.5 m ar draws a 0.15 m o uchder, â phant crwn yn ei ganol, nodi lle safai’r maen gynt. Cylch toredig o slabiau unionsyth neu ar ogwydd o gwmpas darn afreolaidd tua 1.5 m ar draws yw’r trefniant cerrig.",
    url=_AM + "131657-stone-circle-and-associated-structures-on-bryn-y-gorlan-llanddewi-brefi")
CITES[_LC] = src(
    "Lewis, Topographical Dictionary (1834): Ceulan", "Lewis, Topographical Dictionary (1834): Ceulan",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Ceulan’", *_LEWIS,
    "‘CEULAN, a joint township with Maesmawr, in the parish of Llanvihangel Geneu ’r Glyn … county of Cardigan … 8 miles (N. E.) from Aberystwith, containing, with Maesmawr, 607 inhabitants.’ It takes its name from the rivers Ceulan and Maesmor; ‘the road from Aberystwith to Machynlleth crosses at the point of junction of the Ceulan and the Lery, where the small but neat village of Tal y bont is situated’; ‘On a mountain in this neighbourhood, called Pen Sarn Ddu, is situated that ancient monument termed Gwely Taliesin, or Taliesin’s Bed’.",
    "‘CEULAN’, trefgordd ar y cyd â Maesmawr ym mhlwyf Llanfihangel Genau’r Glyn, sir Aberteifi, 8 milltir (G.Dd.) o Aberystwyth, â 607 o drigolion gyda Maesmawr. Daw’r enw o afonydd Ceulan a Maesmor; mae’r ffordd o Aberystwyth i Fachynlleth yn croesi lle mae Ceulan yn cwrdd â Leri, lle saif pentref bach ond taclus Tal-y-bont; ar fynydd yn y gymdogaeth, Pen Sarn Ddu, mae’r hen heneb a elwir Gwely Taliesin.",
    url=_IA + "topographicaldic11lewi")
CITES[_LG] = src(
    "Lewis, Topographical Dictionary (1834): Llanfihangel Genau’r Glyn", "Lewis, Topographical Dictionary (1834): Llanfihangel Genau’r Glyn",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llanvihangel Geneu ’r Glyn’", *_LEWIS,
    "A parish 5 miles north-east of Aberystwyth, with the townships of Ceulan and Maesmawr and others, 3,576 inhabitants, watered by the Lery, Ceulan, Maesmawr, Llyvnant and Dyvi. ‘This parish is supposed to have been the place of sepulture of the eminent bard Taliesin, whose remains are thought to have been deposited in a kistvaen on the summit of the mountain Pen Sarn Ddu, and thence called Gwely Taliesin, or “Taliesin’s Bed:” the popular tradition concerning this bed is that, should any one sleep in it for a night, he would become either a poet or an idiot.’ The gwely is of six stones, five forming an oblong chest, the cover stone more than six feet long and three feet six inches broad, ‘in the centre of a circle of stones twenty-seven feet in diameter, which is surrounded by another circle of thirty-one feet in diameter’. ‘Lead-ore is found in the parish … The number abandoned is very great; and among the mines formerly worked were some respectively producing both copper and silver.’",
    "Plwyf 5 milltir i’r gogledd-ddwyrain o Aberystwyth, â threfgorddau Ceulan a Maesmawr ac eraill, 3,576 o drigolion, a dyfrheir gan Leri, Ceulan, Maesmawr, Llyfnant a Dyfi. Tybir mai yn y plwyf hwn y claddwyd y bardd enwog Taliesin, a’i weddillion mewn cistfaen ar ben mynydd Pen Sarn Ddu, a elwir felly’n Gwely Taliesin; y traddodiad poblogaidd yw y byddai unrhyw un a gysgai ynddo am noson yn troi’n fardd neu’n ffŵl. Chwe maen yw’r gwely, pump yn ffurfio cist hirgul, a’r maen gorchudd dros chwe throedfedd o hyd a thair troedfedd a hanner o led, yng nghanol cylch o gerrig saith troedfedd ar hugain ar draws, o fewn cylch arall un droedfedd ar ddeg ar hugain ar draws. Ceir mwyn plwm yn y plwyf; mae nifer y gweithfeydd a adawyd yn fawr iawn, ac ymhlith yr hen fwyngloddiau roedd rhai a roddai gopr ac arian.",
    url=_IA + "topographicaldic12lewi")
CITES[_LY] = src(
    "Lewis, Topographical Dictionary (1834): Llanbadarn Uchaf y Creuddyn", "Lewis, Topographical Dictionary (1834): Llanbadarn Uchaf y Creuddyn",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llanbadarn Ucha yn y Croythen’", *_LEWIS,
    "A township of Llanbadarn Fawr, 12¾ miles east of Aberystwyth, ‘wild and mountainous’, on the eastern bank of the Rheidol, with the chapel of ‘Yspitty Cynvyn, dedicated to St. John the Baptist’. ‘In the burial-ground are four large stones, the largest eleven feet high and six broad, standing upright, and forming the periphery of the quadrant of a circle, having the chapel in the centre, which were probably a Druidical enclosure.’ The Parson’s Bridge and the Devil’s Bridge are in the township.",
    "Trefgordd ym mhlwyf Llanbadarn Fawr, 12¾ milltir i’r dwyrain o Aberystwyth, yn wyllt a mynyddig, ar lan ddwyreiniol Rheidol, â chapel Ysbyty Cynfyn, wedi’i gysegru i Sant Ioan Fedyddiwr. Yn y fynwent mae pedwar maen mawr, y mwyaf yn un droedfedd ar ddeg o uchder a chwe throedfedd o led, yn sefyll yn unionsyth ac yn ffurfio ymyl chwarter cylch, â’r capel yn y canol; amgaead derwyddol oeddent yn ôl pob tebyg, meddai Lewis. Mae Pont y Person a Phontarfynach yn y drefgordd.",
    url=_IA + "topographicaldic12lewi")
CITES[_LP] = src(
    "Lewis, Topographical Dictionary (1834): Llanidloes (Pumlumon)", "Lewis, Topographical Dictionary (1834): Llanidloes (Pumlumon)",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llanidloes’, on Pumlumon", *_LEWIS,
    "‘Within the limits of the parish is partly included the lofty mountain of Plinlimmon, or, more properly, Pumlumon, “the five-peaked mountain” … the summit is formed of two small heads, on each of which is a carnedd’; it gives rise to the rivers Severn, Wye, Rheidiol and Llyvnant; ‘The Rheidiol has its source in a pool called Llyn Llygad Rheidiol, and falls into the Irish sea at Aberystwith’.",
    "O fewn ffiniau’r plwyf mae rhan o fynydd uchel Pumlumon, ‘y mynydd pum copa’; mae ei gopa’n ddau ben bach, a charnedd ar bob un; ohono y tardd afonydd Hafren, Gwy, Rheidol a Llyfnant; mae Rheidol yn tarddu mewn llyn o’r enw Llyn Llygad Rheidol ac yn llifo i’r môr yn Aberystwyth.",
    url=_IA + "topographicaldic12lewi")
CITES[_LB] = src(
    "Lewis, Topographical Dictionary (1834): Llanddewi Brefi", "Lewis, Topographical Dictionary (1834): Llanddewi Brefi",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llandewy-Brevi’", *_LEWIS,
    "A parish 8 miles north-east by north of Lampeter, 2,461 inhabitants, crossed by the Teifi and the road from Lampeter to Tregaron; a Roman station at Llanio, ‘which most antiquaries agree in supposing to have been the Loventium of the Roman Itineraries’, with inscribed stones; the synod held in 519, at which ‘St. David presided’; a college founded in 1187 by Thomas Beck, Bishop of St David’s; ‘on the north and east it is environed by hills of bleak and desolate appearance’; the church ‘erected on an eminence said to be the spot on which that saint stood, while preaching’; ‘a very large horn, called by the inhabitants of the place “Mat-Korn ych Davydd,” which is said to have been in the possession of the parishioners since the time of that saint’; near the west end of the church ‘a curious old monument, called by the natives of the place “David’s Staff,” on which he is said to have leaned whilst preaching in the synod. It is an upright stone, seven feet high, and about ten inches broad’.",
    "Plwyf 8 milltir i’r gogledd-ddwyrain wrth ogledd o Lanbedr Pont Steffan, â 2,461 o drigolion, a Theifi a’r ffordd o Lanbedr i Dregaron yn ei groesi; gorsaf Rufeinig yn Llanio, Loventium yr Itinerariau yn ôl y rhan fwyaf o hynafiaethwyr, â meini arysgrifedig; y synod a gynhaliwyd yn 519, a Dewi Sant yn llywyddu; coleg a sefydlwyd yn 1187 gan Thomas Beck, esgob Tyddewi; i’r gogledd a’r dwyrain mae bryniau llwm ac anial o’i gwmpas; codwyd yr eglwys ar godiad tir y dywedir mai yno y safai’r sant wrth bregethu; corn mawr iawn a elwir gan y trigolion yn ‘Mat-Korn ych Davydd’, y dywedir iddo fod ym meddiant y plwyfolion er amser y sant; ger pen gorllewinol yr eglwys mae hen heneb a elwir yn ‘Ffon Dewi’, y dywedir iddo bwyso arni wrth bregethu yn y synod, maen unionsyth saith troedfedd o uchder a thua deng modfedd o led.",
    url=_IA + "topographicaldic12lewi")
CITES[_MR] = src(
    "Meyrick, Cardigan (1808), pp. 28–31: the Rheidol", "Meyrick, Ceredigion (1808), tt. 28–31: Rheidol",
    _MEYT + ", pp. 28–31: the river Rheidol", *_MEY,
    "The Rheidol ‘rises in a lake called Llyn Rheidol, in the Pumlumon Mountains’; Drayton’s lines: ‘But Rheidol, young’st, and least, and for the others pride / Not finding sitting roomth upon the rising side, / Alone unto the west directly takes her way’; tracing the river down, ‘A mile further another brook called Hir nant, or “long brook,” falls into the Rheidol, also from the east’; below, a stream ‘runs by the church of Spythy C’en vaen’; ‘The bridge over the Rheidol is called Pont Erwyd, and is one arch of stone, about thirty-six feet in diameter.’",
    "Mae Rheidol yn tarddu mewn llyn o’r enw Llyn Rheidol ym mynyddoedd Pumlumon; llinellau Drayton am Rheidol, yr ieuengaf a’r lleiaf, yn troi ar ei phen ei hun tua’r gorllewin; wrth ddilyn yr afon i lawr, ‘A mile further another brook called Hir nant, or “long brook,” falls into the Rheidol, also from the east’; islaw, mae nant yn rhedeg heibio i eglwys Ysbyty Cynfyn; gelwir y bont dros Rheidol yn Bont Erwyd, un bwa carreg tua thri deg chwe throedfedd ar draws.",
    url=_IA + "b22008913")
CITES[_MC] = src(
    "Meyrick, Cardigan (1808), p. 37: the Ceulan", "Meyrick, Ceredigion (1808), t. 37: Ceulan",
    _MEYT + ", p. 37: the Leri and the Ceulan", *_MEY,
    "The Leri flows ‘to a place called Tal y bont, where it receives the Ceulan from the north … The Ceulan soon after its rise is increased by a small stream, and about a mile and a half by another, which rises in a lake called Llyn y voel, and near the confluence of this with the Ceulan, is a ford called Rhyd onnen, or the ashan-ford.’",
    "Mae Leri’n llifo at Dal-y-bont, lle daw Ceulan iddi o’r gogledd; yn fuan wedi iddi godi, mae nant fach yn ymuno â Cheulan, ac ymhen tua milltir a hanner nant arall sy’n tarddu mewn llyn a elwir ‘Llyn y voel’, a ger y man lle mae’n cwrdd â Cheulan mae rhyd o’r enw Rhyd Onnen.",
    url=_IA + "b22008913")
CITES[_MT] = src(
    "Meyrick, Cardigan (1808), pp. 432–433: Gwely Taliesin", "Meyrick, Ceredigion (1808), tt. 432–433: Gwely Taliesin",
    _MEYT + ", pp. 432–433: Gwely Taliesin", *_MEY,
    "‘The most remarkable is that generally called Gwely Taliesin, or Taliesin’s bed’; ‘A large heap of earth has been raised, and surrounded by two circles of stones, the innermost of which is twenty-seven feet in diameter, and the outer one about thirty-one feet’; the chest ‘three feet in depth, six feet long, and two feet three inches broad. In this chest was, many years ago, found a human skull’; ‘situated on a mountain, called Pen Sarn ddu, between the rivers Ceulan and Clettwr’. On Cwmsymlog hill ‘are the remains of a chapel erected by Sir Hugh Middleton, in the reign of King James, for the use of his miners’.",
    "Yr hynotaf yw’r un a elwir Gwely Taliesin; codwyd twmpath mawr o bridd a dau gylch o gerrig o’i gwmpas, y mewnol saith troedfedd ar hugain ar draws a’r allanol tua un ar ddeg ar hugain; mae’r gist dair troedfedd o ddyfnder, chwe throedfedd o hyd a dwy droedfedd a thair modfedd o led, a chafwyd penglog ddynol ynddi flynyddoedd lawer yn ôl; saif ar fynydd Pen Sarn Ddu, rhwng afonydd Ceulan a Chletwr. Ar fryn Cwmsymlog mae olion capel a gododd Syr Hugh Middleton yn nheyrnasiad y Brenin Iago at ddefnydd ei fwynwyr.",
    url=_IA + "b22008913")
CITES[_MM] = src(
    "Meyrick, Cardigan (1808), pp. ccxxxiii–ccxlii: the mines", "Meyrick, Ceredigion (1808), tt. ccxxxiii–ccxlii: y mwyngloddiau",
    _MEYT + ", introduction, pp. ccxxxiii–ccxlii: the mines of the county", *_MEY,
    "In 1744 the mine company worked only Pencraigddu, Grogwynion, Cwm Ystwyth and Eurglawdd, and ‘gave up Escair hir, Talybont, Cwmsymlog, and most other leases in the county’; ‘Rhysgog, in the parish of Llanddawi Brevi, consists of lead and white spar. It lies on the manors of the Bishops of St. David’s and Smith, Esq. of Voelallt. It is now an old work, and nothing has been done at it these thirty years, and then it was worked by Thomas Johnes, Esq.’",
    "Yn 1744 dim ond Pencraig-ddu, Grogwynion, Cwmystwyth ac Eurglawdd a weithiai’r cwmni mwyngloddio, a rhoddodd y gorau i Esgair Hir, Tal-y-bont, Cwmsymlog a’r rhan fwyaf o’i brydlesau eraill yn y sir; mae Rhysgog, ym mhlwyf Llanddewi Brefi, yn fwyn plwm a sbar gwyn, ar faenorau esgobion Tyddewi a Mr Smith o’r Foelallt; hen waith ydyw, heb ddim wedi’i wneud ynddo ers deng mlynedd ar hugain, a Thomas Johnes a’i gweithiai bryd hynny.",
    url=_IA + "b22008913")
CITES[_MB] = src(
    "Meyrick, Cardigan (1808), pp. 266–270: Llanddewi Brefi", "Meyrick, Ceredigion (1808), tt. 266–270: Llanddewi Brefi",
    _MEYT + ", pp. 266–270: ‘Llanddewi Brevi’", *_MEY,
    "Llanddewi Brefi ‘is noted for the synod assembled here in 519, when St. David preached against the Pelagian heresy’; Camden: ‘it is reported, that the ground on which he stood preaching mounted up to a hillock under his feet’; the people told of two oxen drawing the stone for the church, one dying under the load, ‘Upon this the other bellowed nine times, when the hill that before presented itself as an obstacle, divided’; the triplet ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’; Leland: the village ‘is set among montaines on every side but the west’, and ‘by Landewi rinnith a streme caullyd Brevi’.",
    "Mae Llanddewi Brefi’n enwog am y synod a gyfarfu yma yn 519, pan bregethodd Dewi Sant yn erbyn heresi Pelagius; yn ôl Camden, dywedir i’r tir y safai arno wrth bregethu godi’n fryncyn dan ei draed; adroddai’r bobl am ddau ych yn llusgo’r maen at yr eglwys, un yn marw dan y llwyth, a’r llall wedyn yn brefu naw gwaith nes i’r bryn a safai yn y ffordd hollti; y triban ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’; meddai Leland, saif y pentref ymysg mynyddoedd ar bob ochr ond y gorllewin, a rhed nant o’r enw Brefi heibio iddo.",
    url=_IA + "b22008913")
CITES[_MK] = src(
    "Meyrick, Cardigan (1808), p. lxxxvii: circles", "Meyrick, Ceredigion (1808), t. lxxxvii: cylchoedd",
    _MEYT + ", introduction, p. lxxxvii", *_MEY,
    "Of the stone circles, ‘we may notice those in Cardiganshire, situated, one in Duffren Castell, which is a circle composed at present of eleven stones; another above Ystradmeirig; and a third on Alltgoch.’",
    "Am y cylchoedd cerrig, gellir nodi rhai Sir Aberteifi: un yn Nyffryn Castell, cylch o un maen ar ddeg ar hyn o bryd; un arall uwchben Ystrad Meurig; a thrydydd ar Alltgoch.",
    url=_IA + "b22008913")
CITES[_MG] = src(
    "Meyrick, Cardigan (1808), p. 5: Llyn Gorlan", "Meyrick, Ceredigion (1808), t. 5: Llyn Gorlan",
    _MEYT + ", p. 5: the Teifi lakes", *_MEY,
    "Of the lakes at the head of the Teifi, Leland wrote that ‘Llingronn hath an Issue, and semid to me hard yoinid to Llin Gorlan’; Meyrick: ‘Llyn Gorlan is about one hundred and fifty yards from these lakes, but it does not communicate with either of them, nor indeed has it any outlet.’",
    "Am y llynnoedd ym mlaen Teifi, ysgrifennodd Leland fod gan Lyn Gron ffrwd yn llifo ohono, a’i fod yn ymddangos iddo’n agos iawn at Lyn Gorlan; meddai Meyrick, mae Llyn Gorlan tua chant a hanner o lathenni o’r llynnoedd hyn, ond nid yw’n cysylltu â’r un ohonynt, ac nid oes ffrwd yn llifo ohono.",
    url=_IA + "b22008913")


# ---------- the page ----------
LONG["stone-circles-of-the-ceredigion-hills"] = _page([
    ("Three stone circles in the hills of Ceredigion share this page. In the north, in a saddle between two bare hills above Talybont, lies the oval ring of Moel y Llyn. In the middle, on a slope above the river Rheidol near Ponterwyd, lies the small circle of Hirnant with its cairns. In the south, on the high plateau east of Llanddewi Brefi, lies the circle of Bryn y Gorlan with its fallen stone. From Moel y Llyn in the north to Bryn y Gorlan in the south is 22.8 miles.[[cite:" + _ALL + "]]",
     "Mae tri chylch cerrig ym mryniau Ceredigion yn rhannu’r dudalen hon. Yn y gogledd, mewn bwlch rhwng dau fryn moel uwchben Tal-y-bont, mae cylch hirgrwn Moel y Llyn. Yn y canol, ar lethr uwchben afon Rheidol ger Ponterwyd, mae cylch bach Hirnant a’i garneddau. Yn y de, ar y llwyfandir uchel i’r dwyrain o Landdewi Brefi, mae cylch Bryn y Gorlan a’i faen a syrthiodd. O Foel y Llyn yn y gogledd i Fryn y Gorlan yn y de mae 22.8 milltir.[[cite:" + _ALL + "]]"),
    ("Cadw lists them as CD234, CD014 and CD136, and dates all three as probably of the Bronze Age. I give them here one at a time, from north to south, with what Cadw has recorded of each, and with the country round them as the old writers described it: the Ceulan and the bed of Taliesin above Talybont, the long brook and the falls of the Rheidol under Pumlumon, and the parish of Dewi at Brefi, where the ground rose under the saint’s feet.[[cite:" + _ALL + "]]",
     "Mae Cadw yn eu rhestru fel CD234, CD014 a CD136, ac yn dyddio’r tri i’r Oes Efydd yn ôl pob tebyg. Rwy’n eu rhoi yma fesul un, o’r gogledd i’r de, gyda’r hyn a gofnododd Cadw am bob un, a chyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: Ceulan a gwely Taliesin uwchben Tal-y-bont, y nant hir a rhaeadrau Rheidol dan Bumlumon, a phlwyf Dewi ym Mrefi, lle cododd y tir dan draed y sant.[[cite:" + _ALL + "]]"),
    ("|| Kind | Stone circles, with a standing stone, cairns, a cist, a fallen monolith and a stone setting beside them[[cite:" + _ALL + "]]",
     "|| Math | Cylchoedd cerrig, gyda maen hir, carneddau, cist, maen hir a syrthiodd a threfniant cerrig wrth eu hymyl[[cite:" + _ALL + "]]"),
    ("|| Monuments | Ffridd Newydd stone circle, also known as Moel y Llyn, Ceulanamaesmawr (CD234); Stone Circle and Round Cairns, Hirnant, Blaenrheidol (CD014); Stone Circle and Associated Structures on Bryn y Gorlan, Llanddewi Brefi (CD136)[[cite:" + _ALL + "]]",
     "|| Henebion | Cylch cerrig Ffridd Newydd, a elwir hefyd yn Foel y Llyn, Ceulan-a-Maesmawr (CD234); Cylch Cerrig a Charneddau Crwn, Hirnant, Blaenrheidol (CD014); Cylch Cerrig a Strwythurau Cysylltiedig ar Fryn y Gorlan, Llanddewi Brefi (CD136)[[cite:" + _ALL + "]]"),
    ("|| Where | Moel y Llyn above Talybont, 9.6 miles north-east of Aberystwyth; Hirnant above the Rheidol, 1.5 miles south of the Nant-y-moch dam; Bryn y Gorlan 5.4 miles east of Llanddewi Brefi[[cite:" + _ALL + "]]",
     "|| Ble | Moel y Llyn uwchben Tal-y-bont, 9.6 milltir i’r gogledd-ddwyrain o Aberystwyth; Hirnant uwchben Rheidol, 1.5 milltir i’r de o argae Nant-y-moch; Bryn y Gorlan 5.4 milltir i’r dwyrain o Landdewi Brefi[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Yr Oes Efydd yn ôl pob tebyg (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Sizes | Moel y Llyn about 23 m by 21.5 m, 33 stones; Hirnant 6 m across, 16 stones; Bryn y Gorlan about 18 m across, ten stones reported in 1980 (Cadw)[[cite:" + _ALL + "]]",
     "|| Maint | Moel y Llyn tua 23 m wrth 21.5 m, 33 maen; Hirnant 6 m ar draws, 16 maen; Bryn y Gorlan tua 18 m ar draws, deg maen wedi’u cofnodi yn 1980 (Cadw)[[cite:" + _ALL + "]]"),

    ("## Where Is the Circle of Moel y Llyn?",
     "## Ble Mae Cylch Moel y Llyn?"),
    ("The northernmost of the three lies in the hills east of Talybont, in the community that Cadw names Ceulanamaesmawr, 9.6 miles north-east of Aberystwyth Castle. The name of the community is old. Samuel Lewis, writing in 1834, described Ceulan as ‘a joint township with Maesmawr, in the parish of Llanvihangel Geneu ’r Glyn’, eight miles from Aberystwyth, with 607 people, and said that it took its name from the rivers Ceulan and Maesmor.[[cite:" + _MY + "," + _LC + "]]",
     "Mae’r mwyaf gogleddol o’r tri yn y bryniau i’r dwyrain o Dal-y-bont, yn y gymuned y mae Cadw yn ei henwi’n Geulan-a-Maesmawr, 9.6 milltir i’r gogledd-ddwyrain o Gastell Aberystwyth. Mae enw’r gymuned yn hen. Disgrifiodd Samuel Lewis, yn ysgrifennu yn 1834, Geulan fel trefgordd ar y cyd â Maesmawr ym mhlwyf Llanfihangel Genau’r Glyn, wyth milltir o Aberystwyth, â 607 o bobl, a dywedodd fod yr enw’n dod o afonydd Ceulan a Maesmor.[[cite:" + _MY + "," + _LC + "]]"),
    ("Cadw sets the circle in a saddle between two hills, Moel y Llyn to the east and Moel y Garn to the west. Both names are plain Cymraeg (Welsh). A moel is a bare, rounded hill, llyn is a lake and carn a cairn, so the circle sits between the bare hill of the lake and the bare hill of the cairn. Cadw gives it two names: Ffridd Newydd, from the place of that name about 600 metres to the south-east, and Moel y Llyn, from the hill beside it. A ffridd is the rough hill pasture above the fields, and newydd means new.[[cite:" + _MY + "]]",
     "Mae Cadw yn gosod y cylch mewn bwlch rhwng dau fryn, Moel y Llyn i’r dwyrain a Moel y Garn i’r gorllewin. Cymraeg plaen yw’r ddau enw. Bryn crwn, noeth yw moel, ac felly mae’r cylch yn eistedd rhwng moel y llyn a moel y garn. Mae Cadw yn rhoi dau enw iddo: Ffridd Newydd, o’r lle o’r enw hwnnw tua 600 metr i’r de-ddwyrain, a Moel y Llyn, o’r bryn wrth ei ymyl. Y ffridd yw’r borfa arw ar y llethr uwchben y caeau, a newydd yw ystyr yr ail air.[[cite:" + _MY + "]]"),

    ("## What Stands at Moel y Llyn?",
     "## Beth Sy’n Sefyll ym Moel y Llyn?"),
    ("Cadw records a stone circle and a standing stone that goes with it, both probably of the Bronze Age. The circle is not quite round but oval, about 23 metres from north to south and 21.5 metres from east to west. Its edge is marked by 33 upright stones, and none of them stands more than 0.4 metres high. These are small stones in a wide ring, and the western side of the ring is the better kept of the two.[[cite:" + _MY + "]]",
     "Mae Cadw yn cofnodi cylch cerrig a maen hir sy’n perthyn iddo, y ddau o’r Oes Efydd yn ôl pob tebyg. Nid yw’r cylch yn hollol grwn ond yn hirgrwn, tua 23 metr o’r gogledd i’r de a 21.5 metr o’r dwyrain i’r gorllewin. Mae ei ymyl wedi’i nodi gan 33 o feini unionsyth, a does dim un ohonynt yn sefyll dros 0.4 metr o uchder. Meini bach yw’r rhain mewn cylch llydan, ac ochr orllewinol y cylch yw’r orau ei chyflwr o’r ddwy.[[cite:" + _MY + "]]"),
    ("About 30 metres to the west of the circle stands the second part of the monument, a standing stone set fast in the earth, about 0.3 metres high. So at Moel y Llyn there is a ring of 33 stones and, outside it on the western side, one stone more. The circle and its outlier together make up the scheduled monument, and Cadw counts the standing stone as part of the same work as the ring.[[cite:" + _MY + "]]",
     "Tua 30 metr i’r gorllewin o’r cylch saif ail ran yr heneb, maen hir wedi’i sefydlu’n gadarn yn y ddaear, tua 0.3 metr o uchder. Felly ym Moel y Llyn mae cylch o 33 maen ac, y tu allan iddo ar yr ochr orllewinol, un maen arall. Mae’r cylch a’i faen allanol gyda’i gilydd yn ffurfio’r heneb gofrestredig, ac mae Cadw yn cyfrif y maen hir yn rhan o’r un gwaith â’r cylch.[[cite:" + _MY + "]]"),

    ("## Talybont, the Ceulan and the Bed of Taliesin",
     "## Tal-y-bont, Ceulan a Gwely Taliesin"),
    ("Below the hills lies Talybont. Lewis wrote that ‘the road from Aberystwith to Machynlleth crosses at the point of junction of the Ceulan and the Lery, where the small but neat village of Tal y bont is situated’. The name says the same in Cymraeg: tal, the end, and pont, a bridge, the village at the bridge’s end. Samuel Rush Meyrick, in his history of the county of 1808, traced the Ceulan up from Talybont and wrote that a stream joined it ‘which rises in a lake called Llyn y voel’, with a ford near the meeting of the waters ‘called Rhyd onnen, or the ashan-ford’.[[cite:" + _LC + "," + _MC + "]]",
     "Islaw’r bryniau mae Tal-y-bont. Ysgrifennodd Lewis fod y ffordd o Aberystwyth i Fachynlleth yn croesi lle mae Ceulan yn cwrdd â Leri, lle saif pentref bach ond taclus Tal-y-bont. Mae’r enw ei hun yn dweud yr un peth: tal, sef y pen, a pont, y pentref ym mhen y bont. Dilynodd Samuel Rush Meyrick, yn ei hanes o’r sir yn 1808, afon Ceulan i fyny o Dal-y-bont, ac ysgrifennodd fod nant yn ymuno â hi sy’n tarddu mewn llyn a elwir ‘Llyn y voel’, a rhyd ger cymer y dyfroedd o’r enw Rhyd Onnen, rhyd yr onnen.[[cite:" + _LC + "," + _MC + "]]"),
    ("The same hills hold a monument that the old writers knew well. ‘On a mountain in this neighbourhood, called Pen Sarn Ddu,’ Lewis wrote under Ceulan, ‘is situated that ancient monument termed Gwely Taliesin, or Taliesin’s Bed.’ Under the parish he gave the tradition in full: the parish ‘is supposed to have been the place of sepulture of the eminent bard Taliesin, whose remains are thought to have been deposited in a kistvaen on the summit of the mountain Pen Sarn Ddu’. ‘The popular tradition concerning this bed,’ he added, ‘is that, should any one sleep in it for a night, he would become either a poet or an idiot.’[[cite:" + _LC + "," + _LG + "]]",
     "Mae’r un bryniau’n dal heneb yr oedd yr hen awduron yn ei hadnabod yn dda. Ar fynydd yn y gymdogaeth o’r enw Pen Sarn Ddu, ysgrifennodd Lewis dan Geulan, mae’r hen heneb a elwir Gwely Taliesin. Dan y plwyf rhoddodd y traddodiad yn llawn: tybir mai yn y plwyf y claddwyd y bardd enwog Taliesin, a bod ei weddillion wedi’u gosod mewn cistfaen ar ben mynydd Pen Sarn Ddu. Y traddodiad poblogaidd am y gwely, ychwanegodd, yw y byddai unrhyw un a gysgai ynddo am noson yn troi naill ai’n fardd neu’n ffŵl.[[cite:" + _LC + "," + _LG + "]]"),
    ("Both writers measured it. Lewis gave a chest of five stones, with a sixth for its cover that ‘was more than six feet long and three feet six inches broad’, and set it ‘in the centre of a circle of stones twenty-seven feet in diameter, which is surrounded by another circle of thirty-one feet in diameter’. Meyrick put the chest at three feet deep, six feet long and two feet three inches broad, and wrote: ‘In this chest was, many years ago, found a human skull.’ He set the monument ‘on a mountain, called Pen Sarn ddu, between the rivers Ceulan and Clettwr’. The Royal Commission records Bedd Taliesin as an Early Bronze Age burial cairn with a ruined cist and a displaced capstone, and notes that a large skull was taken from it before about 1800.[[cite:" + _LG + "," + _MT + "," + _BT + "]]",
     "Mesurodd y ddau awdur hi. Rhoddodd Lewis gist o bum maen, a chweched yn faen gorchudd a oedd dros chwe throedfedd o hyd a thair troedfedd a hanner o led, a’i gosod yng nghanol cylch o gerrig saith troedfedd ar hugain ar draws, a chylch arall un droedfedd ar ddeg ar hugain ar draws o’i gwmpas. Rhoddodd Meyrick y gist yn dair troedfedd o ddyfnder, chwe throedfedd o hyd a dwy droedfedd a thair modfedd o led, ac ysgrifennodd y cafwyd penglog ddynol ynddi flynyddoedd lawer yn ôl. Gosododd yr heneb ar fynydd Pen Sarn Ddu, rhwng afonydd Ceulan a Chletwr. Mae’r Comisiwn Brenhinol yn cofnodi Bedd Taliesin fel carnedd gladdu o’r Oes Efydd Gynnar â chist adfeiliedig a maen capan wedi’i symud, ac yn nodi i benglog fawr gael ei chymryd ohoni cyn tua 1800.[[cite:" + _LG + "," + _MT + "," + _BT + "]]"),
    ("So the country of the Moel y Llyn circle has a second ring of stones close by, the double circle round the bed of Taliesin, and it carries the name of one of the great poets of the Britons. The circle in the saddle between the two moels and the bed on Pen Sarn Ddu belong to the same hills and the same old parish of Llanfihangel Genau’r Glyn.[[cite:" + _MY + "," + _LG + "," + _BT + "]]",
     "Felly mae gan wlad cylch Moel y Llyn ail gylch o gerrig gerllaw, y cylch dwbl o gwmpas gwely Taliesin, ac mae’n dwyn enw un o feirdd mawr y Brythoniaid. Mae’r cylch yn y bwlch rhwng y ddwy foel a’r gwely ar Ben Sarn Ddu yn perthyn i’r un bryniau ac i’r un hen blwyf, Llanfihangel Genau’r Glyn.[[cite:" + _MY + "," + _LG + "," + _BT + "]]"),

    ("## Lead and Silver in the Hills",
     "## Plwm ac Arian yn y Bryniau"),
    ("These are mining hills. Lewis wrote of the parish that ‘lead-ore is found in the parish’ and that the number of mines abandoned was ‘very great; and among the mines formerly worked were some respectively producing both copper and silver’. Meyrick recorded that in 1744 the mine company of the county gave up ‘Escair hir, Talybont, Cwmsymlog, and most other leases in the county’, and that on Cwmsymlog hill stood ‘the remains of a chapel erected by Sir Hugh Middleton, in the reign of King James, for the use of his miners’.[[cite:" + _LG + "," + _MM + "," + _MT + "]]",
     "Bryniau mwyngloddio yw’r rhain. Ysgrifennodd Lewis am y plwyf fod mwyn plwm i’w gael ynddo, a bod nifer y mwyngloddiau a adawyd yn fawr iawn, ac yn eu plith rai a roddai gopr ac arian. Cofnododd Meyrick i gwmni mwyngloddio’r sir yn 1744 roi’r gorau i Esgair Hir, Tal-y-bont, Cwmsymlog a’r rhan fwyaf o’i brydlesau eraill yn y sir, a bod olion capel ar fryn Cwmsymlog a gododd Syr Hugh Middleton yn nheyrnasiad y Brenin Iago at ddefnydd ei fwynwyr.[[cite:" + _LG + "," + _MM + "," + _MT + "]]"),
    ("The work in these hills is far older than the lead mines. At Copa Hill, Cwmystwyth, 6.3 miles south-south-east of Hirnant, Bronze Age miners dug for copper, and in 2002 a grave at Banc Tynddol near the mine gave up a gold disc made about 2450 to 2150 BC, probably a button sewn on the clothes of the person buried. Amgueddfa Cymru – Museum Wales counts it among the earliest gold objects from Wales. Cadw dates the three circles on this page, too, as probably of the Bronze Age.[[cite:" + _BM + "," + _HI + "]]",
     "Mae’r gwaith yn y bryniau hyn yn llawer hŷn na’r mwyngloddiau plwm. Ar Fryn Copa, Cwmystwyth, 6.3 milltir i’r de-dde-ddwyrain o Hirnant, bu mwynwyr Oes yr Efydd yn cloddio am gopr, ac yn 2002 cafwyd disg aur mewn bedd ym Manc Tynddol ger y mwynglawdd, wedi’i gwneud tua 2450 i 2150 CC, botwm wedi’i wnïo ar ddillad y sawl a gladdwyd, yn ôl pob tebyg. Mae Amgueddfa Cymru yn ei chyfrif ymhlith y gwrthrychau aur cynharaf o Gymru. Mae Cadw yn dyddio’r tri chylch ar y dudalen hon, hwythau, i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _BM + "," + _HI + "]]"),

    ("## Where Is the Circle of Hirnant?",
     "## Ble Mae Cylch Hirnant?"),
    ("Hirnant lies 5.6 miles south-east of Moel y Llyn, in the community of Blaenrheidol, the head of the Rheidol valley. It is 10.8 miles east of Aberystwyth Castle, 1.5 miles south of the great dam of Nant-y-moch, and 2.3 miles north-north-east of the old silver-lead mine at Llywernog. Cadw sets the monuments on a gentle valley slope overlooking the Afon Rheidol to the north-west.[[cite:" + _HI + "]]",
     "Mae Hirnant 5.6 milltir i’r de-ddwyrain o Foel y Llyn, yng nghymuned Blaenrheidol, blaen dyffryn Rheidol. Mae 10.8 milltir i’r dwyrain o Gastell Aberystwyth, 1.5 milltir i’r de o argae mawr Nant-y-moch, a 2.3 milltir i’r gogledd-gogledd-ddwyrain o hen fwynglawdd arian a phlwm Llywernog. Mae Cadw yn gosod yr henebion ar lethr dyffryn graddol yn edrych dros afon Rheidol i’r gogledd-orllewin.[[cite:" + _HI + "]]"),
    ("The name is plain Cymraeg: hir, long, and nant, a brook. Meyrick, tracing the Rheidol down from Pumlumon in 1808, came to the same name: ‘A mile further another brook called Hir nant, or “long brook,” falls into the Rheidol, also from the east.’ So the name of the place where Cadw records the circle is the name of a stream of the upper Rheidol, written down more than two hundred years ago with its meaning beside it.[[cite:" + _HI + "," + _MR + "]]",
     "Cymraeg plaen yw’r enw: hir a nant. Wrth ddilyn Rheidol i lawr o Bumlumon yn 1808, daeth Meyrick at yr un enw, gan gofnodi nant arall o’r enw Hir nant, a roddodd yn Saesneg fel ‘long brook’, yn llifo i Rheidol filltir ymhellach, hithau o’r dwyrain. Felly enw’r lle y mae Cadw yn cofnodi’r cylch ynddo yw enw nant ym mlaen Rheidol, a gofnodwyd dros ddau gan mlynedd yn ôl a’i ystyr wrth ei ochr.[[cite:" + _HI + "," + _MR + "]]"),

    ("## What Is at Hirnant?",
     "## Beth Sydd yn Hirnant?"),
    ("Cadw records a stone circle and a pair of cairns, probably of the Bronze Age, and marks the parts with letters. A is the circle: 16 small, irregular stones in a ring 6 metres across, a small ring beside the broad ring of Moel y Llyn. About 22 metres to the south of it stands a single upright stone outside the ring, an outlier, as Moel y Llyn has its own outlier to the west.[[cite:" + _HI + "," + _MY + "]]",
     "Mae Cadw yn cofnodi cylch cerrig a phâr o garneddau, o’r Oes Efydd yn ôl pob tebyg, ac yn nodi’r rhannau â llythrennau. A yw’r cylch: 16 o feini bach, afreolaidd mewn cylch 6 metr ar draws, cylch bach o’i gymharu â chylch llydan Moel y Llyn. Tua 22 metr i’r de ohono saif un maen unionsyth y tu allan i’r cylch, maen allanol, fel y mae gan Foel y Llyn ei faen allanol ei hun i’r gorllewin.[[cite:" + _HI + "," + _MY + "]]"),
    ("!! mon-rheidol-hirnant", "!! mon-rheidol-hirnant"),
    ("B lies about 50 metres to the south: a circular cairn 8 metres across, rounded and 0.7 metres high. C lies about 80 metres south-south-west of B: a rectangular open cist, a grave box of stone slabs, set east to west, about 1.8 metres long, 0.6 metres wide and 0.3 metres deep. One side stone and one end stone are gone, so the cist lies open. Ring, outlier, cairn and cist lie within about 130 metres of one another, running southward from the circle: a ring of stones with a cairn and a grave box of stone close beside it.[[cite:" + _HI + "]]",
     "Mae B tua 50 metr i’r de: carnedd gron 8 metr ar draws, yn grwn ei ffurf a 0.7 metr o uchder. Mae C tua 80 metr i’r de-dde-orllewin o B: cist agored hirsgwar, blwch bedd o slabiau cerrig, yn gorwedd o’r dwyrain i’r gorllewin, tua 1.8 metr o hyd, 0.6 metr o led a 0.3 metr o ddyfnder. Mae un maen ochr ac un maen pen wedi mynd, felly mae’r gist yn agored. Mae’r cylch, y maen allanol, y garnedd a’r gist o fewn tua 130 metr i’w gilydd, yn rhedeg tua’r de o’r cylch: cylch o feini, a charnedd a blwch bedd o gerrig yn agos wrth ei ymyl.[[cite:" + _HI + "]]"),

    ("## The Rheidol Under Pumlumon",
     "## Rheidol Dan Bumlumon"),
    ("The Rheidol rises on Pumlumon. Lewis called the mountain ‘Plinlimmon, or, more properly, Pumlumon, “the five-peaked mountain”’, and wrote that ‘the summit is formed of two small heads, on each of which is a carnedd’. ‘The Rheidiol’, he wrote, ‘has its source in a pool called Llyn Llygad Rheidiol, and falls into the Irish sea at Aberystwith.’ Meyrick quoted the poet Michael Drayton on the river that went its own way while the Severn and the Wye ran east: ‘But Rheidol, young’st, and least, and for the others pride / Not finding sitting roomth upon the rising side, / Alone unto the west directly takes her way.’[[cite:" + _LP + "," + _MR + "]]",
     "Mae Rheidol yn tarddu ar Bumlumon. Rhoddodd Lewis ddau enw i’r mynydd, Plinlimmon a Phumlumon, ‘y mynydd pum copa’, ac ysgrifennodd fod ei gopa’n ddau ben bach, a charnedd ar bob un. Mae Rheidol, ysgrifennodd, yn tarddu mewn llyn o’r enw Llyn Llygad Rheidol ac yn llifo i’r môr yn Aberystwyth. Dyfynnodd Meyrick y bardd Michael Drayton am yr afon a aeth ei ffordd ei hun tra rhedai Hafren a Gwy tua’r dwyrain, Rheidol, yr ieuengaf a’r lleiaf, yn troi ar ei phen ei hun yn syth tua’r gorllewin. Yn ei eiriau ef, ‘Alone unto the west directly takes her way.’[[cite:" + _LP + "," + _MR + "]]"),
    ("The head of the valley above Hirnant holds the memory of Owain Glyndŵr. In the summer of 1401 Owain rose with six score men in the uplands of Ceredigion, fifteen hundred men of Ceredigion, Rhos and Pembroke came to take him, and on Hyddgant Mountain two hundred of them were killed as they fled. The Royal Commission records a monument to the battle at the east end of the Nant-y-moch dam, 1.5 miles north of the Hirnant circle.[[cite:" + _HY + "," + _HI + "]]",
     "Mae blaen y dyffryn uwchben Hirnant yn cadw cof am Owain Glyndŵr. Yn haf 1401 cododd Owain â chwe ugain o wŷr yn ucheldir Ceredigion, daeth mil a hanner o wŷr Ceredigion, Rhos a Phenfro i’w ddal, ac ar Fynydd Hyddgant lladdwyd dau gant ohonynt wrth ffoi. Mae’r Comisiwn Brenhinol yn cofnodi cofeb i’r frwydr ym mhen dwyreiniol argae Nant-y-moch, 1.5 milltir i’r gogledd o gylch Hirnant.[[cite:" + _HY + "," + _HI + "]]"),
    ("Above the river Hyddgen, on the north-western slope of Pumlumon, stand two unhewn blocks of white quartz, 31 metres apart. Local tradition points to them as the place where Owain ‘held parley, and made his covenant’, and they are called Cerrig Cyfamod Glyndŵr, Glyndŵr’s Covenant Stones. Cadw dates the circles of these hills as probably of the Bronze Age; a later age of the Cymry (the Welsh) gave its own story to two stones on Pumlumon.[[cite:" + _CV + "]]",
     "Uwchben afon Hyddgen, ar lethr gogledd-orllewinol Pumlumon, saif dau faen heb eu naddu o gwarts gwyn, 31 metr oddi wrth ei gilydd. Mae traddodiad lleol yn eu dangos fel y man lle bu Owain yn trafod ac yn gwneud ei gyfamod, a’u henw yw Cerrig Cyfamod Glyndŵr. Mae Cadw yn dyddio cylchoedd y bryniau hyn i’r Oes Efydd yn ôl pob tebyg; rhoddodd oes ddiweddarach o’r Cymry ei stori ei hun i ddau faen ar Bumlumon.[[cite:" + _CV + "]]"),
    ("Further down the valley the Rheidol runs under Pont Erwyd, which Meyrick described as ‘one arch of stone, about thirty-six feet in diameter’, and past the church of Ysbyty Cynfyn. In its burial-ground, Lewis wrote, ‘are four large stones, the largest eleven feet high and six broad, standing upright, and forming the periphery of the quadrant of a circle, having the chapel in the centre’; he took them to be ‘probably a Druidical enclosure’. Below that the river falls at the Devil’s Bridge and runs on to the sea at Aberystwyth.[[cite:" + _MR + "," + _LY + "]]",
     "Ymhellach i lawr y dyffryn mae Rheidol yn rhedeg dan Bont Erwyd, a ddisgrifiodd Meyrick fel un bwa carreg tua thri deg chwe throedfedd ar draws, a heibio i eglwys Ysbyty Cynfyn. Yn ei mynwent, ysgrifennodd Lewis, mae pedwar maen mawr, y mwyaf yn un droedfedd ar ddeg o uchder a chwe throedfedd o led, yn sefyll yn unionsyth ac yn ffurfio ymyl chwarter cylch, â’r capel yn y canol; tybiai mai amgaead derwyddol oeddent yn ôl pob tebyg. Islaw hynny mae’r afon yn disgyn ym Mhontarfynach ac yn rhedeg ymlaen i’r môr yn Aberystwyth.[[cite:" + _MR + "," + _LY + "]]"),

    ("## Where Is Bryn y Gorlan?",
     "## Ble Mae Bryn y Gorlan?"),
    ("The third circle lies 18.1 miles south of Hirnant, on the hills of Llanddewi Brefi. Bryn y Gorlan is 5.4 miles east of the village of Llanddewi Brefi, 5.3 miles south-east of Tregaron and 7.5 miles south of Pontrhydfendigaid, near Strata Florida. Cadw sets the circle close to the highest point of the plateau. Lewis wrote that the parish ‘on the north and east … is environed by hills of bleak and desolate appearance’, and Bryn y Gorlan lies in those eastern hills.[[cite:" + _BG + "," + _LB + "]]",
     "Mae’r trydydd cylch 18.1 milltir i’r de o Hirnant, ar fryniau Llanddewi Brefi. Mae Bryn y Gorlan 5.4 milltir i’r dwyrain o bentref Llanddewi Brefi, 5.3 milltir i’r de-ddwyrain o Dregaron a 7.5 milltir i’r de o Bontrhydfendigaid, ger Ystrad Fflur. Mae Cadw yn gosod y cylch yn agos at fan uchaf y llwyfandir. Ysgrifennodd Lewis fod bryniau llwm ac anial o gwmpas y plwyf i’r gogledd a’r dwyrain, ac yn y bryniau dwyreiniol hynny y mae Bryn y Gorlan.[[cite:" + _BG + "," + _LB + "]]"),
    ("The name is a shepherd’s name. Bryn is a hill and corlan a sheepfold, softened to gorlan after the article, so Bryn y Gorlan is the hill of the sheepfold. The same word stands in the name of Llyn Gorlan among the lakes at the head of the Teifi. John Leland, the Tudor antiquary, wrote of one of those lakes that it ‘semid to me hard yoinid to Llin Gorlan’, and Meyrick added that Llyn Gorlan has no outlet of its own.[[cite:" + _MG + "]]",
     "Enw bugail yw’r enw. Bryn a corlan, wedi’i threiglo’n feddal i gorlan ar ôl y fannod, felly Bryn y Gorlan yw bryn y gorlan ddefaid. Saif yr un gair yn enw Llyn Gorlan ymhlith y llynnoedd ym mlaen Teifi. Ysgrifennodd John Leland, yr hynafiaethydd o oes y Tuduriaid, am un o’r llynnoedd hynny ei fod yn ymddangos iddo’n agos iawn at Lyn Gorlan, ac ychwanegodd Meyrick nad oes ffrwd yn llifo o Lyn Gorlan ei hun.[[cite:" + _MG + "]]"),

    ("## What Is on Bryn y Gorlan?",
     "## Beth Sydd ar Fryn y Gorlan?"),
    ("Cadw records a group of monuments here, probably of the Bronze Age: a stone circle, a fallen standing stone, a small mound and a stone setting. When the circle was reported in 1980 it was described as ten stones forming a semi-circle about 18 metres across. Four of them stand clear today, and a fifth lies just under the turf, where it can be felt by probing. The highest stone stands 0.9 metres, and the smallest are stumps 0.1 metres high.[[cite:" + _BG + "]]",
     "Mae Cadw yn cofnodi grŵp o henebion yma, o’r Oes Efydd yn ôl pob tebyg: cylch cerrig, maen hir a syrthiodd, twmpath bach a threfniant o gerrig. Pan gofnodwyd y cylch yn 1980, fe’i disgrifiwyd fel deg maen yn ffurfio hanner cylch tua 18 metr ar draws. Mae pedwar ohonynt yn sefyll yn glir heddiw, ac mae’r pumed ychydig dan y dywarchen, lle gellir ei deimlo drwy brocio. Mae’r maen uchaf yn 0.9 metr, a bonion 0.1 metr o uchder yw’r lleiaf.[[cite:" + _BG + "]]"),
    ("!! mon-bryn-y-gorlan", "!! mon-bryn-y-gorlan"),
    ("Ninety metres to the south-east lies the fallen monolith, broken at its base. Cadw records that it is thought to have stood about 1.8 metres high, 1.5 metres wide and 0.3 metres thick, a broad, flat slab, far taller than any stone of the circle. Beside it is a low mound 2.5 metres across and 0.15 metres high, with a circular hollow at its centre, and Cadw notes that it may mark where the great stone once stood.[[cite:" + _BG + "]]",
     "Naw deg metr i’r de-ddwyrain mae’r maen hir a syrthiodd, wedi torri wrth ei fôn. Mae Cadw yn cofnodi y credir iddo sefyll tua 1.8 metr o uchder, 1.5 metr o led a 0.3 metr o drwch, slab llydan, gwastad, yn llawer talach nag unrhyw faen yn y cylch. Wrth ei ymyl mae twmpath isel 2.5 metr ar draws a 0.15 metr o uchder, â phant crwn yn ei ganol, ac mae Cadw yn nodi y gallai nodi lle safai’r maen mawr gynt.[[cite:" + _BG + "]]"),
    ("The fourth part is the stone setting: a broken ring of upright or leaning slabs round an irregular space about 1.5 metres across. So on Bryn y Gorlan there are four works together on the top of the plateau, a circle of stones, a great standing stone, a mound and a small ring of slabs, each recorded by Cadw as part of the one scheduled monument.[[cite:" + _BG + "]]",
     "Y bedwaredd ran yw’r trefniant cerrig: cylch toredig o slabiau unionsyth neu ar ogwydd o gwmpas lle afreolaidd tua 1.5 metr ar draws. Felly ar Fryn y Gorlan mae pedwar gwaith gyda’i gilydd ar ben y llwyfandir, cylch o feini, maen hir mawr, twmpath a chylch bach o slabiau, pob un wedi’i gofnodi gan Cadw yn rhan o’r un heneb gofrestredig.[[cite:" + _BG + "]]"),

    ("## The Parish of Dewi at Brefi",
     "## Plwyf Dewi ym Mrefi"),
    ("The parish below Bryn y Gorlan is one of the most famous in Wales. Lewis wrote that it was ‘distinguished at a very early period as the place where a memorable convocation of the fathers of the Christian church was held’, a synod at which ‘St. David presided’ and which he dated to 519. Meyrick gave the same year, and quoted Camden: ‘it is reported, that the ground on which he stood preaching mounted up to a hillock under his feet.’ Lewis recorded that the church stands ‘on an eminence said to be the spot on which that saint stood, while preaching’.[[cite:" + _LB + "," + _MB + "]]",
     "Mae’r plwyf islaw Bryn y Gorlan ymhlith enwocaf Cymru. Ysgrifennodd Lewis ei fod yn hynod o’r cyfnod cynharaf fel y man lle cynhaliwyd cynulliad cofiadwy o dadau’r eglwys Gristnogol, synod a Dewi Sant yn llywyddu arno, a’i ddyddio i 519. Rhoddodd Meyrick yr un flwyddyn, a dyfynnodd Camden: dywedir i’r tir y safai Dewi arno wrth bregethu godi’n fryncyn dan ei draed. Cofnododd Lewis fod yr eglwys yn sefyll ar godiad tir y dywedir mai yno y safai’r sant wrth bregethu.[[cite:" + _LB + "," + _MB + "]]"),
    ("The people of the parish kept their own story of the church. Meyrick wrote it down: two oxen were set to draw the stone for the building, and when one died under the load, ‘the other bellowed nine times, when the hill that before presented itself as an obstacle, divided’. They kept a verse for it too, ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’, speckled Llanddewi Brefi, where the ox bellowed nine times. Lewis recorded in the church ‘a very large horn, called by the inhabitants of the place “Mat-Korn ych Davydd,” which is said to have been in the possession of the parishioners since the time of that saint’.[[cite:" + _MB + "," + _LB + "]]",
     "Cadwodd pobl y plwyf eu stori eu hunain am yr eglwys. Cofnododd Meyrick hi: rhoddwyd dau ych i lusgo’r maen ar gyfer yr adeilad, a phan fu farw un dan y llwyth, brefodd y llall naw gwaith, a holltodd y bryn a safai yn y ffordd. Cadwasant bennill amdani hefyd, ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’. Cofnododd Lewis yn yr eglwys gorn mawr iawn a elwid gan y trigolion yn ‘Mat-Korn ych Davydd’, y dywedir iddo fod ym meddiant y plwyfolion er amser y sant.[[cite:" + _MB + "," + _LB + "]]"),
    ("The parish had its own standing stones in the churchyard. Near the west end of the church, Lewis wrote, stood ‘a curious old monument, called by the natives of the place “David’s Staff,” on which he is said to have leaned whilst preaching in the synod. It is an upright stone, seven feet high, and about ten inches broad’. Down in the Teifi valley, at Llanio, he recorded the Roman station ‘which most antiquaries agree in supposing to have been the Loventium of the Roman Itineraries’, with its inscribed stones built into the walls of cottages.[[cite:" + _LB + "]]",
     "Roedd gan y plwyf ei feini hirion ei hun yn y fynwent. Ger pen gorllewinol yr eglwys, ysgrifennodd Lewis, safai hen heneb a elwid gan bobl y lle yn ‘Ffon Dewi’, y dywedir iddo bwyso arni wrth bregethu yn y synod, maen unionsyth saith troedfedd o uchder a thua deng modfedd o led. I lawr yn nyffryn Teifi, yn Llanio, cofnododd yr orsaf Rufeinig a oedd, yn ôl y rhan fwyaf o hynafiaethwyr, yn Loventium yr Itinerariau, a’i meini arysgrifedig wedi’u codi i waliau bythynnod.[[cite:" + _LB + "]]"),
    ("Leland found the village ‘set among montaines on every side but the west’, with a stream ‘caullyd Brevi’ running by it. Those mountains were worked for lead as well as for sheep: Meyrick recorded the mine of Rhysgog, ‘in the parish of Llanddawi Brevi’, a work of lead and white spar on the manors of the bishops of St Davids and of Mr Smith of Foelallt; nothing had been done there for thirty years, and then it was worked by Thomas Johnes. The shepherds of the sheepfold hill and the miners of Rhysgog worked the same uplands where the circle had stood since the Bronze Age.[[cite:" + _MB + "," + _MM + "]]",
     "Cafodd Leland y pentref ymysg mynyddoedd ar bob ochr ond y gorllewin, a nant o’r enw Brefi yn rhedeg heibio iddo. Gweithid y mynyddoedd hynny am blwm yn ogystal ag am ddefaid: cofnododd Meyrick fwynglawdd Rhysgog ym mhlwyf Llanddewi Brefi, gwaith plwm a sbar gwyn ar faenorau esgobion Tyddewi a Mr Smith o’r Foelallt; ni wnaed dim yno ers deng mlynedd ar hugain, a Thomas Johnes a’i gweithiai bryd hynny. Gweithiai bugeiliaid bryn y gorlan a mwynwyr Rhysgog yr un ucheldir lle safai’r cylch ers yr Oes Efydd.[[cite:" + _MB + "," + _MM + "]]"),

    ("## The Circles of Ceredigion and of Wales",
     "## Cylchoedd Ceredigion a Chymru"),
    ("The three circles on this page are not the only rings of stone in the county. Meyrick named three more in Cardiganshire: ‘one in Duffren Castell, which is a circle composed at present of eleven stones; another above Ystradmeirig; and a third on Alltgoch.’ Dyffryn Castell is the valley of the Castell, the river that Meyrick recorded falling into the Rheidol from the east, below the Hir nant.[[cite:" + _MK + "," + _MR + "]]",
     "Nid y tri chylch ar y dudalen hon yw’r unig gylchoedd cerrig yn y sir. Enwodd Meyrick dri arall yn Sir Aberteifi: un yn Nyffryn Castell, cylch o un maen ar ddeg ar hyn o bryd; un arall uwchben Ystrad Meurig; a thrydydd ar Alltgoch. Dyffryn Castell yw dyffryn afon Castell, yr afon a gofnododd Meyrick yn llifo i Rheidol o’r dwyrain, islaw’r Hir nant.[[cite:" + _MK + "," + _MR + "]]"),
    ("Beyond the county the family of circles runs through Wales. Cerrig Duon, at the head of the Tawe, lies 22.0 miles south-south-east of Bryn y Gorlan; Gors Fawr, under the Preseli hills, lies 41.2 miles to the west-south-west; and the Druids’ Circle above Penmaenmawr lies 51.8 miles north of Moel y Llyn. Each has its own page. Set beside them, the Ceredigion circles show three ways of building a ring: a wide oval of many small stones at Moel y Llyn, a small, close ring with cairns at Hirnant, and a circle with a great standing stone on Bryn y Gorlan.[[cite:" + _ALL + "]]",
     "Y tu hwnt i’r sir mae teulu’r cylchoedd yn rhedeg drwy Gymru. Mae Cerrig Duon, ym mlaen Tawe, 22.0 milltir i’r de-dde-ddwyrain o Fryn y Gorlan; mae Gors Fawr, dan fryniau’r Preseli, 41.2 milltir i’r gorllewin-de-orllewin; ac mae Cylch y Derwyddon uwchben Penmaenmawr 51.8 milltir i’r gogledd o Foel y Llyn. Mae gan bob un ei dudalen ei hun. O’u gosod wrth eu hochr, mae cylchoedd Ceredigion yn dangos tair ffordd o godi cylch: hirgylch llydan o lawer o feini bach ym Moel y Llyn, cylch bach, clos â charneddau yn Hirnant, a chylch â maen hir mawr ar Fryn y Gorlan.[[cite:" + _ALL + "]]"),

    ("## Three Rings on the Roof of Ceredigion",
     "## Tri Chylch ar Do Ceredigion"),
    ("From the saddle above Talybont to the plateau above Brefi, these three circles mark the high ground of Ceredigion. At Moel y Llyn, 33 small stones keep their oval between the bare hill of the lake and the bare hill of the cairn, with Taliesin’s bed on the next mountain. At Hirnant, 16 stones stand in a ring above the Rheidol, with a cairn and an open cist beside them, a mile and a half from the monument to Owain Glyndŵr’s victory at Hyddgen. On Bryn y Gorlan, four stones stand and a great slab lies beside its mound, above the church where Dewi preached on the ground that rose beneath him. The people of the Bronze Age raised these rings on the hills of Ceredigion, and every later age of the Cymry has lived and worked around them.[[cite:" + _ALL + "," + _HY + "," + _LB + "]]",
     "O’r bwlch uwchben Tal-y-bont i’r llwyfandir uwchben Brefi, mae’r tri chylch hyn yn nodi tir uchel Ceredigion. Ym Moel y Llyn, mae 33 o feini bach yn cadw eu hirgylch rhwng moel y llyn a moel y garn, a gwely Taliesin ar y mynydd nesaf. Yn Hirnant, mae 16 maen yn sefyll mewn cylch uwchben Rheidol, â charnedd a chist agored wrth eu hymyl, filltir a hanner o’r gofeb i fuddugoliaeth Owain Glyndŵr yn Hyddgen. Ar Fryn y Gorlan, mae pedwar maen yn sefyll a slab mawr yn gorwedd wrth ei dwmpath, uwchben yr eglwys lle pregethodd Dewi ar y tir a gododd dano. Pobl Oes yr Efydd a gododd y cylchoedd hyn ar fryniau Ceredigion, ac mae pob oes ddiweddarach o’r Cymry wedi byw a gweithio o’u cwmpas.[[cite:" + _ALL + "," + _HY + "," + _LB + "]]"),

    ("-> place-cerrig-duon-stone-circle.html | Cerrig Duon Stone Circle",
     "-> place-cerrig-duon-stone-circle.html | Cylch Cerrig Duon"),
    ("-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | The Standing Stones of Tregaron and the Ceredigion Uplands",
     "-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | Meini Hirion Tregaron a Bryniau Ceredigion"),
    ("-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo and the Standing Stones of North Ceredigion",
     "-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo a Meini Hirion Gogledd Ceredigion"),
    ("-> place-gors-fawr-stone-circle.html | Gors Fawr Stone Circle",
     "-> place-gors-fawr-stone-circle.html | Cylch Cerrig Gors Fawr"),
    ("-> place-druids-circle-penmaenmawr.html | The Druids’ Circle, Penmaenmawr",
     "-> place-druids-circle-penmaenmawr.html | Cylch y Derwyddon, Penmaenmawr"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-nant-y-moch.html | Nant-y-moch and the Rheidol Scheme",
     "-> place-nant-y-moch.html | Nant-y-moch a Chynllun Rheidol"),
    ("-> event-victory-at-hyddgen.html | Owain Glyndŵr’s Victory at Hyddgen, 1401",
     "-> event-victory-at-hyddgen.html | Buddugoliaeth Owain Glyndŵr yn Hyddgen, 1401"),
    ("-> place-llywernog.html | Llywernog Silver-Lead Mine",
     "-> place-llywernog.html | Mwynfa Arian a Phlwm Llywernog"),
    ("-> place-cwmystwyth.html | Cwmystwyth and Copa Hill",
     "-> place-cwmystwyth.html | Cwmystwyth a Bryn Copa"),
    ("-> story-silver-and-lead.html | Silver in the Hills: the Lead and Silver Mines of Mid Wales",
     "-> story-silver-and-lead.html | Arian yn y Bryniau: Mwyngloddiau Plwm ac Arian Canolbarth Cymru"),
    ("-> person-taliesin.html | Taliesin",
     "-> person-taliesin.html | Taliesin"),
    ("-> place-llanddewibrefi.html | Llanddewi Brefi Church",
     "-> place-llanddewibrefi.html | Eglwys Llanddewi Brefi"),
    ("-> event-the-synod-at-llanddewi-brefi.html | The Synod at Llanddewi Brefi",
     "-> event-the-synod-at-llanddewi-brefi.html | Y Synod yn Llanddewi Brefi"),
    ("-> person-dewi-sant.html | Saint David",
     "-> person-dewi-sant.html | Dewi Sant"),
    ("-> town-tregaron.html | The Town of Tregaron",
     "-> town-tregaron.html | Tref Tregaron"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> town-aberystwyth.html | The Town of Aberystwyth",
     "-> town-aberystwyth.html | Tref Aberystwyth"),
    ("-> place-cantref-penweddig.html | The Cantref of Penweddig",
     "-> place-cantref-penweddig.html | Cantref Penweddig"),
    ("-> story-leys.html | Lines Across the Land: the Ley Lines and Cairns of Wales",
     "-> story-leys.html | Llinellau Ar Draws y Tir: Llinellau Ley a Charneddau Cymru"),
])

PLACES = [
    ("stone-circles-of-the-ceredigion-hills", "Stone Circles of the Ceredigion Hills", "Cylchoedd Cerrig Bryniau Ceredigion", "ancient", 52.43864, -3.83563,
     "Bronze Age", "stone", "",
     "Three Bronze Age stone circles in the hills of Ceredigion: the oval ring of Moel y Llyn above Talybont, the small circle and cairns of Hirnant above the Rheidol, and the circle and fallen standing stone of Bryn y Gorlan above Llanddewi Brefi.",
     "Tri chylch cerrig o’r Oes Efydd ym mryniau Ceredigion: cylch hirgrwn Moel y Llyn uwchben Tal-y-bont, cylch bach a charneddau Hirnant uwchben Rheidol, a chylch a maen hir syrthiedig Bryn y Gorlan uwchben Llanddewi Brefi."),
]

PHOTOS = {
 "stone-circles-of-the-ceredigion-hills": ("Moel y Llyn - geograph.org.uk - 4071923.jpg", "Moel y Llyn under snow; its stone circle lies in the saddle to the west", "Moel y Llyn dan eira; mae ei chylch cerrig yn y bwlch i’r gorllewin", "Ian Medcalf, CC BY-SA 2.0"),
}
