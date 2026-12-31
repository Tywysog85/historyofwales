"""The fuller place pages, monuments of Wales, batch 36, part 81 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing stones between the Gwili, the Loughor and
the Tawe: Bryn Maen Standing Stone, Llannon (CM192), Bryn-y-Rhyd Standing Stone, Llanedi (CM193), Cockett standing
stone, Swansea (GM582), and Bon y Maen Standing Stone, Bonymaen, Swansea (GM177). Page id
"standing-stones-of-llannon-llanedi-and-swansea", pinned at Bryn Maen.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night36.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the Internet Archive:
Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Blaenau' (Llannon), and vol. 2, 'Llanedy',
'Loughor (Llychwyr)' (the hamlet in Llanedy), 'Llannon', 'Llansamlet', and the appendix on the electoral boundaries of
the boroughs (Swansea); S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV (1913), p. 24 (Non),
p. 130 (Samled) and p. 204 (Sulien); the Ministry of Works, List of Ancient Monuments in England and Wales (1961),
p. 127 (Glamorgan); Geiriadur Prifysgol Cymru for rhyd and bon.
Reused keys: m18-gpc-bryn, m16-gpc-maen; cf-egin-lloyd-ch8, cf-egin-lloyd-v2, cf-egin-lewis-swansea,
cf-egin-cadw-swansea, cf-egin-cadw-loughor (src/place_long_cantref_eginog.py); m71-cadw-pencelli (file 71);
m27-cadw-carnllechart (file 27); m51-cadw-cefnbryn (file 51); m52-cadw-graigfawr (file 52).
Care taken: Cadw's "probably" stays for three dates, and Bryn-y-Rhyd's "thought to" stays; Cadw's "religious or
ceremonial" line is given only for Bryn-y-Rhyd, whose record has it; Bryn-y-Rhyd's "aligned E-W" is told as the way
its long side runs, never as an alignment on anything; quartz conglomerate is named only for Cockett (and, from its own
record, the Burry Menhir in Gower), sandstone only for Bonymaen; no material is given for Bryn Maen or Bryn-y-Rhyd
beyond Cadw's words; no dig, find or old writer is claimed for any of the four stones, since none was found in the
sources read; the Bryn Maen and Bryn-y-Rhyd stones are not in the 1961 Carmarthenshire list and the page says nothing
about them there; the battle of 1136 is told only as "between Loughor and Swansea", Lloyd's words, and is not placed at
Cockett; Bonymaen and Llansamlet are told only as far as Lewis's boundary lane and his parish entry go; the name
Bon-y-maen is glossed from the dictionary and is not said to come from this stone. Lewis's "St. Edith" for Llanedi
church is given as his. The Gwili of this page is the stream that rises at Blaenau in Llannon (Lewis), not the Gwili
of Abergwili.
Distances from lat/lon (Cadw: Bryn Maen 51.74088,-4.09388; Bryn-y-Rhyd 51.75610,-4.04671; Cockett 51.63510,-3.98773;
Bonymaen 51.64044,-3.91116; Burry Menhir 51.58857,-4.21858; file 71 Pen Celli 51.80103,-4.26470; file 27 Carn Llechart
51.73990,-3.88902; file 51 Cefn Bryn 51.57811,-4.15514; file 52 Graig Fawr 51.73727,-4.01647; site places: Swansea
Castle 51.6203,-3.9418; Loughor Castle 51.66221,-4.07711; Llanelli 51.684,-4.163): Bryn Maen to Bryn-y-Rhyd 2.3 miles
ENE; Bryn-y-Rhyd to Cockett 8.7 SSE; Bryn Maen to Cockett 8.6 SSE; Cockett to Bonymaen 3.3 E; Bryn Maen to Bonymaen
10.5 SE; Bryn Maen 4.9 NE of Llanelli and 5.5 N of Loughor Castle; Bryn-y-Rhyd 6.6 NNE of Loughor Castle; Graig Fawr
1.8 SE of Bryn-y-Rhyd and 3.3 E of Bryn Maen; Pen Celli 8.4 WNW of Bryn Maen; Cockett 2.2 WNW of Swansea Castle and
4.3 ESE of Loughor Castle; Cefn Bryn 8.2 WSW of Cockett; Burry Menhir 10.4 WSW of Cockett; Bonymaen 1.9 NE of
Swansea Castle; Carn Llechart 6.9 N of Bonymaen.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m81-. No Wikipedia.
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
_LBS = ("S. Baring-Gould and J. Fisher (scan on the Internet Archive)", "S. Baring-Gould a J. Fisher (sgan ar yr Internet Archive)")
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_BM = "m81-cadw-brynmaen"
_BR = "m81-cadw-brynyrhyd"
_CK = "m81-cadw-cockett"
_BY = "m81-cadw-bonymaen"
_BU = "m81-cadw-burry"
_LN = "m81-lewis-llannon"
_BL = "m81-lewis-blaenau"
_LE = "m81-lewis-llanedy"
_LH = "m81-lewis-loughor-hamlet"
_LS = "m81-lewis-llansamlet"
_LB = "m81-lewis-boundaries"
_NON = "m81-lbs-non"
_SAM = "m81-lbs-samled"
_SUL = "m81-lbs-sulien"
_MOW = "m81-mow1961"
_RHYD = "m81-gpc-rhyd"
_BON = "m81-gpc-bon"
_BRYN = "m18-gpc-bryn"
_MAEN = "m16-gpc-maen"
_L8 = "cf-egin-lloyd-ch8"
_L2 = "cf-egin-lloyd-v2"
_LSW = "cf-egin-lewis-swansea"
_CSW = "cf-egin-cadw-swansea"
_CLO = "cf-egin-cadw-loughor"
_PC = "m71-cadw-pencelli"
_CL = "m27-cadw-carnllechart"
_CB = "m51-cadw-cefnbryn"
_GF = "m52-cadw-graigfawr"
_ALL = _BM + "," + _BR + "," + _CK + "," + _BY


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BM] = src(
    "Cadw: CM192", "Cadw: CM192", "Bryn Maen Standing Stone, Llannon, scheduled monument CM192", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and which stands on flat ground on a low hill on the east side of the Gwilli Valley. The standing stone measures c. 4 m in height, and has a 1 by 0.5 m rectangular cross-section.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), sy’n sefyll ar dir gwastad ar fryn isel ar ochr ddwyreiniol Dyffryn Gwili. Mae’r maen hir tua 4 m o uchder, a’i drawstoriad yn betryal, 1 wrth 0.5 m.",
    url=_AM + "128272-bryn-maen-standing-stone-llannon")
CITES[_BR] = src(
    "Cadw: CM193", "Cadw: CM193", "Bryn-y-Rhyd Standing Stone, Llanedi, scheduled monument CM193", *_CADW,
    "Cadw’s description: a very large unshaped standing stone located in the middle of an enclosed field towards the bottom of a south-east facing slope on a terrace overlooking a watercourse. The stone measures c. 2.45 m tall, 2.1 m wide and 0.5 m thick. It is aligned east–west. The stone is earthfast. It is roughly rectangular in shape on plan and in section. It rises to a flat top with a slight central point. The surface of the stone is notable for its distinctive layering. The standing stone is thought to be of religious or ceremonial significance and to date to the Bronze Age (c. 2300–800 BC).",
    "Disgrifiad Cadw: maen hir anferth heb ei naddu, yng nghanol cae caeedig tua gwaelod llethr sy’n wynebu’r de-ddwyrain, ar deras uwchben cwrs dŵr. Mae’r maen tua 2.45 m o uchder, 2.1 m o led a 0.5 m o drwch. Mae’n gorwedd o’r dwyrain i’r gorllewin. Mae’r maen yn sownd yn y ddaear. Mae’n fras yn betryal ar ei gynllun ac yn ei drawstoriad. Mae’n codi i ben gwastad â phwynt bach yn y canol. Mae wyneb y maen yn nodedig am ei haenau amlwg. Credir bod i’r maen hir arwyddocâd crefyddol neu seremonïol, a’i fod yn dyddio o’r Oes Efydd (tua 2300–800 CC).",
    url=_AM + "128316-bryn-y-rhyd-standing-stone-llanedi")
CITES[_CK] = src(
    "Cadw: GM582", "Cadw: GM582", "Cockett standing stone, Cockett, Swansea, scheduled monument GM582", *_CADW,
    "Cadw’s description: an impressive standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a slab of quartz conglomerate, set on end and standing 1.2 m in height and measuring 1.2 m in thickness from east to west and 0.4 m in width.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Slab o gyd-dyrfaen cwarts ydyw, wedi’i osod ar ei ben, 1.2 m o uchder, 1.2 m o drwch o’r dwyrain i’r gorllewin a 0.4 m o led.",
    url=_AM + "129001-cockett-standing-stone-cockett")
CITES[_BY] = src(
    "Cadw: GM177", "Cadw: GM177", "Bon y Maen Standing Stone, Bonymaen, Swansea, scheduled monument GM177", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is of sandstone and measures 1.3 m high with a base 1.2 m by 0.5 m. It is leaning slightly to the south.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Tywodfaen yw’r maen, 1.3 m o uchder, a’i fôn yn 1.2 m wrth 0.5 m. Mae’n gwyro ychydig tua’r de.",
    url=_AM + "128202-bon-y-maen-standing-stone-bonymaen")
CITES[_BU] = src(
    "Cadw: GM134", "Cadw: GM134", "Burry Menhir, Port Eynon, scheduled monument GM134", *_CADW,
    "Cadw’s description: the remains of a recumbent stone, which probably dates to the Bronze Age. The stone is a quartz conglomerate measuring 3 m long, lying in a slight hollow. The stone fell from an upright position in 1947; in 1948 its site was excavated by H. N. Savory and J. G. Rutter.",
    "Disgrifiad Cadw: gweddillion maen ar ei orwedd, o’r Oes Efydd yn ôl pob tebyg. Cyd-dyrfaen cwarts yw’r maen, 3 m o hyd, yn gorwedd mewn pant bach. Syrthiodd y maen o’i safle unionsyth yn 1947; yn 1948 cloddiwyd ei safle gan H. N. Savory a J. G. Rutter.",
    url=_AM + "128355-burry-menhir-port-eynon")
CITES[_LN] = src(
    "Lewis, 1834, ‘Llannon’", "Lewis, 1834, ‘Llannon’", _LEWIS2 + ", ‘Llannon (Llan-Non)’", *_LEWIS,
    "A parish in the hundred of Carnwallon, county of Carmarthen, 14 miles south-east by south of Carmarthen, 1,582 inhabitants. ‘This parish, which derives its name from the dedication of its church, is pleasantly situated on elevated ground, in the south-eastern part of the county, and extends six miles in length from north to south, and four miles and a half in breadth, from east to west.’ ‘The surface is varied, being in some parts mountainous: the lands, with the exception of a comparatively small portion, consisting of part of the Great Mountain, the Little Mountain, and Mynydd Sylan, are mostly enclosed, and in a good state of cultivation.’ ‘The great turnpike road from Swansea to Carmarthen intersects the parish, and the mail coach through Bristol to Milford passes through the village: the tram-road from the works in the Great Mountain is continued through the parish to the port of Llanelly.’ Fairs on 6 July and 12 December. ‘The church, dedicated to St. Non, the mother of St. David, the Patron of Wales, is not distinguished by any remarkable architectural details.’",
    "Plwyf yng nghantref (hundred) Carnwallon, sir Gaerfyrddin, 14 milltir i’r de-ddwyrain wrth dde o Gaerfyrddin, ag 1,582 o drigolion. Mae’r plwyf yn cael ei enw o gysegriad ei eglwys; saif yn ddymunol ar dir uchel yn rhan dde-ddwyreiniol y sir, ac mae’n ymestyn chwe milltir o hyd o’r gogledd i’r de, a phedair milltir a hanner o led o’r dwyrain i’r gorllewin. Mae’r wyneb yn amrywiol, ac yn fynyddig mewn mannau; ac eithrio darn cymharol fach, sef rhan o’r Mynydd Mawr, y Mynydd Bach a Mynydd Sylan, mae’r tir wedi’i gau gan mwyaf ac mewn cyflwr da o drin. Mae’r tyrpeg mawr o Abertawe i Gaerfyrddin yn croesi’r plwyf, ac mae’r goets fawr drwy Fryste i Aberdaugleddau yn mynd drwy’r pentref; mae’r dramffordd o’r gweithfeydd yn y Mynydd Mawr yn parhau drwy’r plwyf i borthladd Llanelli. Ffeiriau ar 6 Gorffennaf a 12 Rhagfyr. Mae’r eglwys wedi’i chysegru i Non, mam Dewi, nawddsant Cymru.",
    url=_IA + "topographicaldic12lewi")
CITES[_BL] = src(
    "Lewis, 1834, ‘Blaenau’ (Llannon)", "Lewis, 1834, ‘Blaenau’ (Llannon)", _LEWIS1 + ", ‘Blaenau’, a hamlet in the parish of Llannon", *_LEWIS,
    "‘BLAENAU, a hamlet in the parish of Llannon, hundred of Carnwallon, county of Carmarthen … It is situated near the source of the Gwili stream, at the head of which coal abounds, and contiguous to the southern declivity of the Mynydd-Mawr mountain, over which the road from Llanelly to Llandilo-Vawr passes, after proceeding through this place.’",
    "Pentrefan ym mhlwyf Llannon, cantref (hundred) Carnwallon, sir Gaerfyrddin; saif ger tarddiad nant Gwili, lle mae digonedd o lo ym mhen y nant, ac wrth lethr deheuol y Mynydd Mawr, y mae’r ffordd o Lanelli i Landeilo Fawr yn ei groesi ar ôl mynd drwy’r lle hwn.",
    url=_IA + "topographicaldic11lewi")
CITES[_LE] = src(
    "Lewis, 1834, ‘Llanedy’", "Lewis, 1834, ‘Llanedi’", _LEWIS2 + ", ‘Llanedy (Llan-Edi)’", *_LEWIS,
    "A parish in the hundred of Carnwallon, county of Carmarthen, 10 miles south of Llandilo-Vawr, 1,001 inhabitants. ‘This parish is situated on the river Loughor, by which it is separated from the county of Glamorgan, and is intersected by the turnpike road from Swansea to Llandilo-Vawr: it extends nearly six miles in length, and is about a mile in breadth, and contains a considerable tract of fertile land. Coal is found here, but it is worked only for the supply of the immediate neighbourhood.’ A fair on 8 November. ‘The church, dedicated to St. Edith, has recently received an addition of one hundred and twenty free sittings.’ ‘At a cottage near Forest Hall, a deserted mansion in this parish, was born, in 1721, the Rev. John Walters, M.A., the learned author of Dissertations on the Welsh Language, a Welsh and English Dictionary, and other works.’",
    "Plwyf yng nghantref (hundred) Carnwallon, sir Gaerfyrddin, 10 milltir i’r de o Landeilo Fawr, ag 1,001 o drigolion. Saif y plwyf ar afon Llwchwr, sy’n ei wahanu oddi wrth sir Forgannwg, ac mae’r tyrpeg o Abertawe i Landeilo Fawr yn ei groesi; mae bron i chwe milltir o hyd a thua milltir o led, ac mae’n cynnwys darn helaeth o dir ffrwythlon. Ceir glo yma, ond dim ond ar gyfer y gymdogaeth agos y’i cloddir. Ffair ar 8 Tachwedd. Mae’r eglwys, a gysegrwyd i ‘St. Edith’ yn ôl Lewis, newydd gael cant ac ugain o seddau rhydd ychwanegol. Mewn bwthyn ger Forest Hall, plasty anghyfannedd yn y plwyf, ganed yn 1721 y Parch. John Walters, M.A., awdur dysgedig Dissertations on the Welsh Language, geiriadur Cymraeg a Saesneg a gweithiau eraill.",
    url=_IA + "topographicaldic12lewi")
CITES[_LH] = src(
    "Lewis, 1834, ‘Loughor (Llychwyr)’, hamlet", "Lewis, 1834, ‘Loughor (Llychwyr)’, pentrefan", _LEWIS2 + ", ‘Loughor (Llychwyr)’, a hamlet in the parish of Llanedy", *_LEWIS,
    "‘LOUGHOR (LLYCHWYR), a hamlet in the parish of Llanedy, hundred of Carnwallon, county of Carmarthen, South Wales, 12 miles (N. N. W.) from Swansea. The population is returned with the parish. The road from Pont ar Dulas to Llandebie passes through this hamlet, and is, for the greater part, carried along the ridge of a hill, which overlooks a valley on each side, the declivities of which are ornamented with thick plantations and enclosures. The Loughor river bounds it on the east, and separates the parish from Glamorganshire.’",
    "Pentrefan Llwchwr ym mhlwyf Llanedi, cantref (hundred) Carnwallon, sir Gaerfyrddin, 12 milltir i’r gogledd-gogledd-orllewin o Abertawe. Mae’r ffordd o Bontarddulais i Landybïe yn mynd drwy’r pentrefan, ac am y rhan fwyaf o’r ffordd mae’n rhedeg ar hyd cefn bryn sy’n edrych dros ddyffryn bob ochr, a’u llethrau wedi’u harddu â phlanhigfeydd trwchus a chaeau. Afon Llwchwr yw ei ffin ar y dwyrain, ac mae’n gwahanu’r plwyf oddi wrth sir Forgannwg.",
    url=_IA + "topographicaldic12lewi")
CITES[_LS] = src(
    "Lewis, 1834, ‘Llansamlet’", "Lewis, 1834, ‘Llansamlet’", _LEWIS2 + ", ‘Llansamlet (Llan-Samled)’", *_LEWIS,
    "A parish in the hundred of Llangyvelach, county of Glamorgan, 3½ miles north-east by north of Swansea, in Higher and Lower divisions, 3,187 inhabitants. Its lands, ‘intersected by the river Tawy, and by the turnpike road from Swansea to Neath, are, with the exception of a small portion, enclosed and in a good state of cultivation’; ‘some extensive collieries, the principal of which, belonging to C. H. Smith, Esq., afford constant employment to about five hundred men’; in the Lower division ‘three copper-works upon an extensive scale’, their produce ‘conveyed to the port of Swansea by a canal and tram-road which pass through the parish, and by the river Tawy, which is navigable to the works’; ‘A large portion of the parish is included within the new limits of the borough of Swansea.’ ‘The church, dedicated to St. Samled, is a small edifice, consisting of a nave and chancel.’ A school ‘supported, at the expense of the three copper companies, for the gratuitous instruction of the workmen’s children’.",
    "Plwyf yng nghantref (hundred) Llangyfelach, sir Forgannwg, 3½ milltir i’r gogledd-ddwyrain wrth ogledd o Abertawe, yn rhaniadau Uchaf ac Isaf, â 3,187 o drigolion. Mae afon Tawe a’r tyrpeg o Abertawe i Gastell-nedd yn croesi ei dir, sydd, ac eithrio darn bach, wedi’i gau ac mewn cyflwr da o drin; mae yno lofeydd helaeth, a’r pennaf, eiddo C. H. Smith, Ysw., yn rhoi gwaith cyson i tua phum cant o ddynion; yn y rhaniad isaf mae tri gwaith copr mawr, a’u cynnyrch yn cael ei gludo i borthladd Abertawe ar hyd camlas a thramffordd drwy’r plwyf, ac ar afon Tawe, sy’n fordwyol hyd at y gweithfeydd; mae rhan fawr o’r plwyf o fewn ffiniau newydd bwrdeistref Abertawe. Eglwys fach o gorff a changell yw eglwys Samled. Cynhelir ysgol ar gost y tri chwmni copr i addysgu plant y gweithwyr yn rhad.",
    url=_IA + "topographicaldic12lewi")
CITES[_LB] = src(
    "Lewis, 1834, boundaries: Swansea", "Lewis, 1834, ffiniau: Abertawe", _LEWIS2 + ", appendix ‘describing the electoral boundaries of the several boroughs, as defined by the late Act’: County of Glamorgan, Swansea District, Swansea", *_LEWIS,
    "The boundary runs ‘Eastward, along the Turnpike Road to Neath to the Point at which the same is met near the Star Public House by a Lane which leads from the Southern Extremity of the Parish of Llansamlet, over Cilvay Hill and by Bon-y-maen, to Llansamlet Church; thence along the last-mentioned Lane to the Point at which the same meets the Boundary of the Hamlet of St. Thomas near Tregwl’.",
    "Mae’r ffin yn rhedeg tua’r dwyrain ar hyd y tyrpeg i Gastell-nedd hyd y man lle daw lôn ati ger tafarn y Star, lôn sy’n arwain o ben deheuol plwyf Llansamlet, dros Fryn Cilfái a heibio i Fôn-y-maen, i eglwys Llansamlet; yna ar hyd y lôn honno hyd y man lle mae’n cwrdd â ffin pentrefan St Thomas ger Tregwl.",
    url=_IA + "topographicaldic12lewi")
CITES[_NON] = src(
    "Lives of the British Saints IV: Non", "Lives of the British Saints IV: Non",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV (London, 1913), p. 24, ‘S. Non, Matron’", *_LBS,
    "‘The dedications to S. Non in Wales are Llanerchaeron and Llannon (a chapel under Llansantffraid, replacing an earlier one in ruins), in Cardiganshire; and Llannon, in Carmarthenshire. There were chapels, now extinct, called Llannon, under Llanbadarn y Garreg (Cregrina), in Radnorshire … There is also a ruined chapel of hers, a little to the south of S. David’s, on the edge of the cliffs. Near it is her Holy Well.’",
    "Y cysegriadau i Non yng Nghymru yw Llanerchaeron a Llannon (capel dan Lansanffraid, yn lle un cynharach a oedd yn adfail) yng Ngheredigion, a Llannon yn Sir Gaerfyrddin. Roedd capeli, sydd wedi diflannu bellach, o’r enw Llannon dan Lanbadarn-y-garreg (Cregrina) yn Sir Faesyfed. Mae hefyd gapel adfeiliedig iddi ychydig i’r de o Dyddewi, ar ymyl y clogwyni, a’i ffynnon sanctaidd gerllaw.",
    url=_IA + "livesofbritishsa04bariuoft")
CITES[_SAM] = src(
    "Lives of the British Saints IV: Samled", "Lives of the British Saints IV: Samled",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV (London, 1913), p. 130, ‘S. Samled, Confessor’", *_LBS,
    "‘In the Iolo MSS. he is stated to have his church at Cilfai, in the cantref of Gorfynydd, in Glamorganshire, which is known as Llansamlet. His name is also spelt Saimled and Siamled. The parish is given as Llansambled in the Valor of 1535.’ ‘“Fons S’ti Yltuti” is mentioned in the fourteenth century as being in Llansamlet.’",
    "Yn Llawysgrifau Iolo dywedir bod ei eglwys yng Nghilfái, yng nghantref Gorfynydd ym Morgannwg, a elwir Llansamlet. Sillefir ei enw hefyd yn Saimled a Siamled. Rhoddir y plwyf fel Llansambled yn y Valor yn 1535. Sonnir yn y bedwaredd ganrif ar ddeg am ‘Fons S’ti Yltuti’, ffynnon Illtud, yn Llansamlet.",
    url=_IA + "livesofbritishsa04bariuoft")
CITES[_SUL] = src(
    "Lives of the British Saints IV: Sulien", "Lives of the British Saints IV: Sulien",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV (London, 1913), p. 204, ‘S. Sulien’", *_LBS,
    "‘The Tumble Mission Church (modern) in the parish of Llannon, Carmarthenshire, is dedicated to him.’",
    "Mae Eglwys Genhadol y Tymbl (fodern) ym mhlwyf Llannon, Sir Gaerfyrddin, wedi’i chysegru iddo.",
    url=_IA + "livesofbritishsa04bariuoft")
CITES[_MOW] = src(
    "Ministry of Works, 1961", "Y Weinyddiaeth Gwaith, 1961",
    "Ministry of Works, List of Ancient Monuments in England and Wales (London, 1961), preface and p. 127: Glamorgan, Burial Mounds and Megalithic Monuments",
    "Ministry of Works (scan on the Internet Archive)", "Y Weinyddiaeth Gwaith (sgan ar yr Internet Archive)",
    "The preface: the list includes all monuments ‘listed and remaining under the protection of the Acts on 31st December 1960’. Under Glamorgan, among the burial mounds and megalithic monuments, it names ‘Swansea, Bon-y-maen standing stone’, with ‘Nicholaston, Cefn Bryn burial chamber’ and the burial chamber near Carn Llechart.",
    "Y rhagair: mae’r rhestr yn cynnwys pob heneb a oedd ar y rhestr ac yn dal dan warchodaeth y Deddfau ar 31 Rhagfyr 1960. O dan Forgannwg, ymysg y crugiau claddu a’r henebion megalithig, mae’n enwi ‘Swansea, Bon-y-maen standing stone’, gyda siambr gladdu Cefn Bryn yn Nicholaston a’r siambr gladdu ger Carn Llechart.",
    url=_IA + "in.ernet.dli.2015.117645")
CITES[_RHYD] = src(
    "GPC: rhyd", "GPC: rhyd", "Geiriadur Prifysgol Cymru, ‘rhyd’ (1)", *_GPC,
    "rhyd, plural rhydiau, rhydau, rhydoedd: ‘a shallow place in a river, etc., which can be crossed on foot, on horseback, etc.’: ford, also figuratively; strait.",
    "rhyd, lluosog rhydiau, rhydau, rhydoedd: ‘Lle bas mewn afon, &c., y gellir ei groesi ar droed, ar gefn ceffyl, &c.’, hefyd yn ffigurol; culfor.",
    url=_GPCU + "90622", lang="cy")
CITES[_BON] = src(
    "GPC: bôn", "GPC: bôn", "Geiriadur Prifysgol Cymru, ‘bôn’ (1)", *_GPC,
    "bôn, masculine noun, plural bonion, bonau: ‘bottom, base; tree trunk, (tree) stock, stump, stem, root, also figuratively’.",
    "bôn, enw gwrywaidd, lluosog bonion, bonau: ‘Gwaelod, sail; boncyff, cyff neu goesyn prennaidd coeden neu lwyn, rhan isaf boncyff coeden, coesyn, gwraidd, hefyd yn ffigurol’.",
    url=_GPCU + "15619", lang="cy")


# ---------- the page ----------
LONG["standing-stones-of-llannon-llanedi-and-swansea"] = _page([
    ("Between the Gwili, the Loughor and the Tawe, in the old coal country of south-east Carmarthenshire and west Glamorgan, four standing stones of the Bronze Age are protected by law, and this page tells them together. Bryn Maen, the tallest of the four at about 4 metres, stands on a low hill in the parish of Llannon. Bryn-y-Rhyd, a broad, layered slab, stands in a field above a stream in Llanedi. Two more stand within the bounds of Swansea: a slab of quartz conglomerate at Cockett, west of the town, and a leaning sandstone pillar at Bonymaen, east of the Tawe.[[cite:" + _ALL + "]]",
     "Rhwng Gwili, Llwchwr a Thawe, yn hen wlad y glo yn ne-ddwyrain Sir Gaerfyrddin a gorllewin Morgannwg, mae pedwar maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif Bryn Maen, y talaf o’r pedwar, tua 4 metr, ar fryn isel ym mhlwyf Llannon. Saif Bryn-y-Rhyd, slab llydan haenog, mewn cae uwchben nant yn Llanedi. Mae dau arall o fewn ffiniau Abertawe: slab o gyd-dyrfaen cwarts yng Nghocyd, i’r gorllewin o’r dref, a cholofn o dywodfaen sy’n gwyro ym Môn-y-maen, i’r dwyrain o Dawe.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so I tell them here with the country round them as the old writers described it: Non’s parish of Llannon on its high ground, Llanedi on the Loughor, and the lane over Cilfai Hill to Samled’s church at Llansamlet. Samuel Lewis described these parishes in 1834, the Lives of the British Saints gathered the memory of their saints, and J. E. Lloyd gave the old commotes of Carnwyllion and Gower, the lands in which the stones stand.[[cite:" + _ALL + "," + _LN + "," + _LE + "," + _LS + "," + _NON + "," + _SAM + "," + _L8 + "]]",
     "Mae cofnodion Cadw am y pedwar yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: plwyf Non yn Llannon ar ei dir uchel, Llanedi ar Lwchwr, a’r lôn dros Fryn Cilfái i eglwys Samled yn Llansamlet. Disgrifiodd Samuel Lewis y plwyfi hyn yn 1834, casglodd y Lives of the British Saints gof eu seintiau, a rhoddodd J. E. Lloyd hen gymydau Carnwyllion a Gŵyr, y tiroedd lle saif y meini.[[cite:" + _ALL + "," + _LN + "," + _LE + "," + _LS + "," + _NON + "," + _SAM + "," + _L8 + "]]"),
    ("|| Kind | Four scheduled standing stones[[cite:" + _ALL + "]]",
     "|| Math | Pedwar maen hir cofrestredig[[cite:" + _ALL + "]]"),
    ("|| Monuments | Bryn Maen Standing Stone, Llannon (CM192); Bryn-y-Rhyd Standing Stone, Llanedi (CM193); Cockett standing stone, Swansea (GM582); Bon y Maen Standing Stone, Bonymaen, Swansea (GM177)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Bryn Maen, Llannon (CM192); Maen Hir Bryn-y-Rhyd, Llanedi (CM193); Maen Hir Cocyd, Abertawe (GM582); Maen Hir Bôn-y-maen, Abertawe (GM177)[[cite:" + _ALL + "]]"),
    ("|| Where | South-east Carmarthenshire (Llannon, Llanedi) and Swansea (Cockett, Bonymaen), 10.5 miles from end to end[[cite:" + _ALL + "]]",
     "|| Ble | De-ddwyrain Sir Gaerfyrddin (Llannon, Llanedi) ac Abertawe (Cocyd, Bôn-y-maen), 10.5 milltir o un pen i’r llall[[cite:" + _ALL + "]]"),
    ("|| Date | Bronze Age, c. 2300–800 BC (Cadw: “probably” for three, “thought to” for Bryn-y-Rhyd)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Yr Oes Efydd, tua 2300–800 CC (Cadw: “yn ôl pob tebyg” i dri, “credir” i Fryn-y-Rhyd)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Bryn Maen, about 4 metres high[[cite:" + _BM + "]]",
     "|| Talaf | Bryn Maen, tua 4 metr o uchder[[cite:" + _BM + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Ministry of Works list (1961) for Bonymaen; Samuel Lewis (1834) for the parishes[[cite:" + _ALL + "," + _MOW + "," + _LN + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; rhestr y Weinyddiaeth Gwaith (1961) ar gyfer Bôn-y-maen; Samuel Lewis (1834) ar gyfer y plwyfi[[cite:" + _ALL + "," + _MOW + "," + _LN + "]]"),

    ("## Where Are the Standing Stones of Llannon, Llanedi and Swansea?",
     "## Ble Mae Meini Hirion Llannon, Llanedi ac Abertawe?"),
    ("The two Carmarthenshire stones stand close together in the north. Bryn Maen is 4.9 miles north-east of Llanelli and 5.5 miles north of Loughor Castle. Bryn-y-Rhyd stands 2.3 miles east-north-east of it, 6.6 miles north-north-east of Loughor Castle. The two Swansea stones lie to the south-east. Cockett is 8.6 miles south-south-east of Bryn Maen and 2.2 miles west-north-west of Swansea Castle. Bonymaen stands 3.3 miles east of Cockett and 1.9 miles north-east of Swansea Castle, so that 10.5 miles separate Bryn Maen from the stone at Bonymaen.[[cite:" + _ALL + "," + _CLO + "," + _CSW + "]]",
     "Saif y ddau faen yn Sir Gaerfyrddin yn agos at ei gilydd yn y gogledd. Mae Bryn Maen 4.9 milltir i’r gogledd-ddwyrain o Lanelli a 5.5 milltir i’r gogledd o Gastell Casllwchwr. Saif Bryn-y-Rhyd 2.3 milltir i’r dwyrain-gogledd-ddwyrain ohono, 6.6 milltir i’r gogledd-gogledd-ddwyrain o Gastell Casllwchwr. Mae dau faen Abertawe i’r de-ddwyrain. Mae Cocyd 8.6 milltir i’r de-dde-ddwyrain o Fryn Maen a 2.2 milltir i’r gorllewin-gogledd-orllewin o Gastell Abertawe. Saif Bôn-y-maen 3.3 milltir i’r dwyrain o Gocyd ac 1.9 milltir i’r gogledd-ddwyrain o Gastell Abertawe, fel bod 10.5 milltir rhwng Bryn Maen a maen Bôn-y-maen.[[cite:" + _ALL + "," + _CLO + "," + _CSW + "]]"),
    ("Three rivers frame them. Cadw places Bryn Maen on the east side of the valley of the Gwili, and Lewis put the source of ‘the Gwili stream’ at Blaenau, a hamlet of Llannon parish on the southern slope of the Mynydd Mawr. This is the Gwili of Llannon, not the river of the same name that meets the Tywi at Abergwili. Lewis gave the Loughor as the bound of Llanedi, the river that ‘separates the parish from Glamorganshire’. And the Tawe runs between the two Swansea stones, Cockett to its west and Bonymaen to its east.[[cite:" + _BM + "," + _BL + "," + _LH + "," + _CK + "," + _BY + "]]",
     "Mae tair afon yn eu fframio. Mae Cadw yn gosod Bryn Maen ar ochr ddwyreiniol dyffryn Gwili, a rhoddodd Lewis darddiad ‘nant Gwili’ ym Mlaenau, pentrefan ym mhlwyf Llannon ar lethr deheuol y Mynydd Mawr. Gwili Llannon yw hon, nid yr afon o’r un enw sy’n cwrdd â Thywi yn Abergwili. Rhoddodd Lewis Lwchwr yn ffin i Lanedi, yr afon sy’n gwahanu’r plwyf oddi wrth sir Forgannwg. Ac mae Tawe’n rhedeg rhwng dau faen Abertawe, Cocyd i’r gorllewin ohoni a Bôn-y-maen i’r dwyrain.[[cite:" + _BM + "," + _BL + "," + _LH + "," + _CK + "," + _BY + "]]"),
    ("Other monuments of the same country are told on their own pages. The two burial chambers on Graig Fawr above Pontarddulais lie 1.8 miles south-east of Bryn-y-Rhyd and 3.3 miles east of Bryn Maen. The Pen Celli stone in Llangyndeyrn is 8.4 miles west-north-west of Bryn Maen. From Cockett, the Cefn Bryn burial chamber in Gower is 8.2 miles to the west-south-west, and the Burry Menhir 10.4 miles in the same direction. The burial chamber near Carn Llechart, above the Tawe valley at Pontardawe, is 6.9 miles north of Bonymaen.[[cite:" + _GF + "," + _PC + "," + _CB + "," + _BU + "," + _CL + "," + _ALL + "]]",
     "Adroddir henebion eraill yr un wlad ar eu tudalennau eu hunain. Mae’r ddwy siambr gladdu ar Graig Fawr uwchben Pontarddulais 1.8 milltir i’r de-ddwyrain o Fryn-y-Rhyd a 3.3 milltir i’r dwyrain o Fryn Maen. Mae maen Pen Celli yn Llangyndeyrn 8.4 milltir i’r gorllewin-gogledd-orllewin o Fryn Maen. O Gocyd, mae siambr gladdu Cefn Bryn yng Ngŵyr 8.2 milltir i’r gorllewin-de-orllewin, a Maen Hir Burry 10.4 milltir i’r un cyfeiriad. Mae’r siambr gladdu ger Carn Llechart, uwchben dyffryn Tawe ym Mhontardawe, 6.9 milltir i’r gogledd o Fôn-y-maen.[[cite:" + _GF + "," + _PC + "," + _CB + "," + _BU + "," + _CL + "," + _ALL + "]]"),

    ("## Bryn Maen, the Tallest of the Four",
     "## Bryn Maen, y Talaf o’r Pedwar"),
    ("Cadw records Bryn Maen as the remains of a standing stone, probably of the Bronze Age, c. 2300–800 BC, which ‘stands on flat ground on a low hill on the east side of the Gwilli Valley’. It measures about 4 metres in height, and its cross-section is rectangular, 1 metre by half a metre.[[cite:" + _BM + "]]",
     "Mae Cadw yn cofnodi Bryn Maen fel gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, sy’n sefyll ar dir gwastad ar fryn isel ar ochr ddwyreiniol Dyffryn Gwili. Mae tua 4 metr o uchder, a’i drawstoriad yn betryal, metr wrth hanner metr.[[cite:" + _BM + "]]"),
    ("Those figures make it a tall, narrow pillar. It stands more than one and a half times the height of Bryn-y-Rhyd and more than three times the height of either Swansea stone, and its thickness of half a metre is the same as Bryn-y-Rhyd’s.[[cite:" + _BM + "," + _BR + "," + _CK + "," + _BY + "]]",
     "Mae’r ffigurau hynny’n ei wneud yn golofn dal, gul. Mae fwy nag unwaith a hanner uchder Bryn-y-Rhyd a mwy na theirgwaith uchder y naill neu’r llall o feini Abertawe, ac mae ei drwch o hanner metr yr un fath â thrwch Bryn-y-Rhyd.[[cite:" + _BM + "," + _BR + "," + _CK + "," + _BY + "]]"),
    ("Its name is plain Cymraeg (Welsh). Bryn is a hill, a piece of land rising higher than the land around it, and maen is a stone, so Bryn Maen is ‘stone hill’, the low hill of Cadw’s record with its stone upon it.[[cite:" + _BRYN + "," + _MAEN + "," + _BM + "]]",
     "Cymraeg plaen yw ei enw. Bryn yw darn o dir sy’n codi’n uwch na’r tir o’i gwmpas, a maen yw carreg, felly Bryn Maen yw bryn y maen, y bryn isel yng nghofnod Cadw a’i faen arno.[[cite:" + _BRYN + "," + _MAEN + "," + _BM + "]]"),

    ("## The Parish of Non",
     "## Plwyf Non"),
    ("Llannon takes its name from its church. Lewis wrote that the parish ‘derives its name from the dedication of its church’, and that the church is ‘dedicated to St. Non, the mother of St. David, the Patron of Wales’. The Lives of the British Saints lists the churches of Non in Wales: Llanerchaeron and the chapel of Llannon in Cardiganshire, ‘and Llannon, in Carmarthenshire’, with chapels of her name, now gone, in Radnorshire and Glamorgan, and her ruined chapel and holy well on the cliffs a little south of St Davids.[[cite:" + _LN + "," + _NON + "]]",
     "Mae Llannon yn cael ei enw o’i eglwys. Ysgrifennodd Lewis fod y plwyf yn cael ei enw o gysegriad ei eglwys, a bod yr eglwys wedi’i chysegru i Non, mam Dewi, nawddsant Cymru. Mae’r Lives of the British Saints yn rhestru eglwysi Non yng Nghymru: Llanerchaeron a chapel Llannon yng Ngheredigion, a Llannon yn Sir Gaerfyrddin, gyda chapeli yn dwyn ei henw, sydd wedi diflannu bellach, yn Sir Faesyfed a Morgannwg, a’i chapel adfeiliedig a’i ffynnon sanctaidd ar y clogwyni ychydig i’r de o Dyddewi.[[cite:" + _LN + "," + _NON + "]]"),
    ("Lewis described a parish ‘pleasantly situated on elevated ground, in the south-eastern part of the county’, six miles long from north to south and four and a half miles broad. Its surface was ‘varied, being in some parts mountainous’, and most of its land was enclosed and well farmed, except a part of the Great Mountain, the Little Mountain and Mynydd Sylan. The views from the higher ground, he wrote, ‘embrace some interesting and extensive prospects’. Bryn Maen stands on one low hill of that high country.[[cite:" + _LN + "," + _BM + "]]",
     "Disgrifiodd Lewis blwyf mewn safle dymunol ar dir uchel yn rhan dde-ddwyreiniol y sir, chwe milltir o hyd o’r gogledd i’r de a phedair milltir a hanner o led. Roedd ei wyneb yn amrywiol, ac yn fynyddig mewn mannau, ac roedd y rhan fwyaf o’i dir wedi’i gau a’i drin yn dda, ac eithrio rhan o’r Mynydd Mawr, y Mynydd Bach a Mynydd Sylan. Roedd y golygfeydd o’r tir uwch, meddai, yn cynnwys rhagolygon diddorol ac eang. Saif Bryn Maen ar un bryn isel o’r wlad uchel honno.[[cite:" + _LN + "," + _BM + "]]"),
    ("It was already a parish of roads and coal in 1834. ‘The great turnpike road from Swansea to Carmarthen intersects the parish’, Lewis wrote, ‘and the mail coach through Bristol to Milford passes through the village: the tram-road from the works in the Great Mountain is continued through the parish to the port of Llanelly.’ At Blaenau, by the source of the Gwili, ‘coal abounds’. Fairs were held in Llannon every 6 July and 12 December, and in later times a new mission church at Tumble, in the same parish, was given to the saint Sulien.[[cite:" + _LN + "," + _BL + "," + _SUL + "]]",
     "Roedd eisoes yn blwyf o ffyrdd a glo yn 1834. Mae’r tyrpeg mawr o Abertawe i Gaerfyrddin yn croesi’r plwyf, ysgrifennodd Lewis, ac mae’r goets fawr drwy Fryste i Aberdaugleddau yn mynd drwy’r pentref; mae’r dramffordd o’r gweithfeydd yn y Mynydd Mawr yn parhau drwy’r plwyf i borthladd Llanelli. Ym Mlaenau, ger tarddiad Gwili, roedd digonedd o lo. Cynhelid ffeiriau yn Llannon bob 6 Gorffennaf a 12 Rhagfyr, ac yn ddiweddarach cysegrwyd eglwys genhadol newydd yn y Tymbl, yn yr un plwyf, i’r sant Sulien.[[cite:" + _LN + "," + _BL + "," + _SUL + "]]"),

    ("## Bryn-y-Rhyd in Llanedi",
     "## Bryn-y-Rhyd yn Llanedi"),
    ("Bryn-y-Rhyd is the broadest of the four. Cadw describes ‘a very large unshaped standing stone located in the middle of an enclosed field towards the bottom of a SE facing slope on a terrace overlooking a watercourse’. It measures about 2.45 metres tall, 2.1 metres wide and half a metre thick, and Cadw records it as ‘aligned E-W’: its long side runs from east to west.[[cite:" + _BR + "]]",
     "Bryn-y-Rhyd yw’r lletaf o’r pedwar. Mae Cadw yn disgrifio maen hir anferth heb ei naddu, yng nghanol cae caeedig tua gwaelod llethr sy’n wynebu’r de-ddwyrain, ar deras uwchben cwrs dŵr. Mae tua 2.45 metr o uchder, 2.1 metr o led a hanner metr o drwch, ac mae Cadw yn ei gofnodi’n gorwedd o’r dwyrain i’r gorllewin: mae ei ochr hir yn rhedeg o’r dwyrain i’r gorllewin.[[cite:" + _BR + "]]"),
    ("The stone is earthfast, set firm in the ground. It is roughly rectangular, both on plan and in section, and it rises to a flat top with a slight point in the middle. Cadw notes its surface above all: ‘notable for its distinctive layering’. Of the four records, this is the one that adds Cadw’s line on purpose: the stone ‘is thought to be of religious or ceremonial significance’, and to date to the Bronze Age, c. 2300–800 BC.[[cite:" + _BR + "]]",
     "Mae’r maen yn sownd yn y ddaear. Mae’n fras yn betryal, ar ei gynllun ac yn ei drawstoriad, ac mae’n codi i ben gwastad â phwynt bach yn y canol. Mae Cadw yn nodi ei wyneb yn anad dim: mae’n nodedig am ei haenau amlwg. O’r pedwar cofnod, hwn yw’r un sy’n ychwanegu llinell Cadw am ei bwrpas: credir bod i’r maen arwyddocâd crefyddol neu seremonïol, a’i fod yn dyddio o’r Oes Efydd, tua 2300–800 CC.[[cite:" + _BR + "]]"),
    ("Its name sits well with the watercourse below it. Bryn is a hill, and rhyd is a ford, ‘a shallow place in a river’ that can be crossed on foot or on horseback, so Bryn-y-Rhyd is ‘the hill of the ford’.[[cite:" + _BRYN + "," + _RHYD + "," + _BR + "]]",
     "Mae ei enw’n gweddu i’r cwrs dŵr islaw iddo. Bryn yw bryn, a rhyd yw lle bas mewn afon y gellir ei groesi ar droed neu ar gefn ceffyl, felly Bryn-y-Rhyd yw bryn y rhyd.[[cite:" + _BRYN + "," + _RHYD + "," + _BR + "]]"),

    ("## Llanedi on the Loughor",
     "## Llanedi ar Lwchwr"),
    ("Lewis described Llanedi as a long, narrow parish, ‘situated on the river Loughor, by which it is separated from the county of Glamorgan’. It extended ‘nearly six miles in length’ and was ‘about a mile in breadth’, with ‘a considerable tract of fertile land’, and the turnpike road from Swansea to Llandeilo ran through it. Coal was found there, but in 1834 it was worked ‘only for the supply of the immediate neighbourhood’. A fair was held in the village on 8 November, and Lewis gave the church’s dedication as ‘St. Edith’.[[cite:" + _LE + "]]",
     "Disgrifiodd Lewis Lanedi fel plwyf hir, cul, ar afon Llwchwr, sy’n ei wahanu oddi wrth sir Forgannwg. Roedd bron i chwe milltir o hyd a thua milltir o led, â darn helaeth o dir ffrwythlon, ac roedd y tyrpeg o Abertawe i Landeilo yn rhedeg drwyddo. Ceid glo yno, ond yn 1834 dim ond ar gyfer y gymdogaeth agos y’i cloddid. Cynhelid ffair yn y pentref ar 8 Tachwedd, a rhoddodd Lewis gysegriad yr eglwys fel ‘St. Edith’.[[cite:" + _LE + "]]"),
    ("Within Llanedi lay a hamlet that shared its name with the river, Loughor. Lewis wrote that the road from Pontarddulais to Llandybie ran through it, ‘for the greater part, carried along the ridge of a hill, which overlooks a valley on each side, the declivities of which are ornamented with thick plantations and enclosures’. The Loughor bounded the hamlet on the east.[[cite:" + _LH + "]]",
     "O fewn Llanedi roedd pentrefan a rannai ei enw â’r afon, Llwchwr. Ysgrifennodd Lewis fod y ffordd o Bontarddulais i Landybïe yn rhedeg drwyddo, gan mwyaf ar hyd cefn bryn sy’n edrych dros ddyffryn bob ochr, a’u llethrau wedi’u harddu â phlanhigfeydd trwchus a chaeau. Llwchwr oedd ffin y pentrefan ar y dwyrain.[[cite:" + _LH + "]]"),
    ("The parish also gave Wales one of its scholars of the language. ‘At a cottage near Forest Hall, a deserted mansion in this parish’, Lewis recorded, ‘was born, in 1721, the Rev. John Walters, M.A., the learned author of Dissertations on the Welsh Language, a Welsh and English Dictionary, and other works.’ The same fields that hold the Bronze Age stone of Bryn-y-Rhyd raised the man who gathered the words of Cymraeg into a dictionary.[[cite:" + _LE + "," + _BR + "]]",
     "Rhoddodd y plwyf hefyd un o ysgolheigion yr iaith i Gymru. Mewn bwthyn ger Forest Hall, plasty anghyfannedd yn y plwyf, cofnododd Lewis, ganed yn 1721 y Parch. John Walters, M.A., awdur dysgedig Dissertations on the Welsh Language, geiriadur Cymraeg a Saesneg a gweithiau eraill. Magodd yr un caeau sy’n dal maen Bryn-y-Rhyd o’r Oes Efydd y gŵr a gasglodd eiriau’r Gymraeg yn eiriadur.[[cite:" + _LE + "," + _BR + "]]"),

    ("## The Land of Carnwyll",
     "## Tir Carnwyll"),
    ("In 1834 Llannon and Llanedi both lay in the hundred of Carnwallon, and the name is older than the hundred. J. E. Lloyd gave Carnwyllion as one of the three commotes of Cantref Eginog, the land between the Tywi and the Tawe, with Cydweli and Gower. The ‘land of Carnwyll’, he wrote, lay along the Loughor, ‘rising in mountainous masses which confronted the eastern sun’.[[cite:" + _LN + "," + _LE + "," + _L8 + "]]",
     "Yn 1834 roedd Llannon a Llanedi ill dau yng nghantref (hundred) Carnwallon, ac mae’r enw’n hŷn na’r hundred. Rhoddodd J. E. Lloyd Garnwyllion yn un o dri chwmwd Cantref Eginog, y tir rhwng Tywi a Thawe, gyda Chydweli a Gŵyr. Roedd ‘tir Carnwyll’, ysgrifennodd, ar hyd Llwchwr, a’i fynyddoedd yn codi’n dalpiau mawr yn wynebu haul y dwyrain.[[cite:" + _LN + "," + _LE + "," + _L8 + "]]"),
    ("The princes of Deheubarth fought for this land. Lloyd tells how in 1189 the Lord Rhys made a great raid in which ‘Rhos, Penfro, Gower, and Carnwyllion were overrun’. At Aberdyfi early in 1216, at the gathering Lloyd called ‘virtually a Welsh parliament’, Rhys Gryg received the commotes of Cydweli and Carnwyllion, and on 29 August 1220 he gave up Kidwelly and Carnwyllion.[[cite:" + _L2 + "]]",
     "Bu tywysogion Deheubarth yn ymladd am y tir hwn. Mae Lloyd yn adrodd sut y gwnaeth yr Arglwydd Rhys gyrch mawr yn 1189 pan oresgynnwyd Rhos, Penfro, Gŵyr a Charnwyllion. Yn Aberdyfi yn gynnar yn 1216, yn y cynulliad a alwodd Lloyd yn senedd Gymreig i bob pwrpas, cafodd Rhys Gryg gymydau Cydweli a Charnwyllion, ac ar 29 Awst 1220 ildiodd Gydweli a Charnwyllion.[[cite:" + _L2 + "]]"),

    ("## The Cockett Stone",
     "## Maen Cocyd"),
    ("Cadw calls the Cockett stone ‘an impressive standing stone’, probably of the Bronze Age, c. 2300–800 BC. It is ‘a slab of quartz conglomerate, set on end’, standing 1.2 metres high. It is as thick as it is tall, 1.2 metres from east to west, but only 0.4 metres wide.[[cite:" + _CK + "]]",
     "Mae Cadw yn galw maen Cocyd yn ‘faen hir trawiadol’, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Slab o gyd-dyrfaen cwarts ydyw, wedi’i osod ar ei ben, 1.2 metr o uchder. Mae cyn drwched ag y mae o uchel, 1.2 metr o’r dwyrain i’r gorllewin, ond dim ond 0.4 metr o led.[[cite:" + _CK + "]]"),
    ("Its stone links it with Gower. Cadw names the same stone, quartz conglomerate, for the Burry Menhir near Port Eynon, 10.4 miles to the west-south-west, a stone 3 metres long that fell in 1947 and whose site was dug by H. N. Savory and J. G. Rutter in 1948.[[cite:" + _CK + "," + _BU + "]]",
     "Mae ei garreg yn ei gysylltu â Gŵyr. Mae Cadw yn enwi’r un garreg, cyd-dyrfaen cwarts, ar gyfer Maen Hir Burry ger Porth Einon, 10.4 milltir i’r gorllewin-de-orllewin, maen 3 metr o hyd a syrthiodd yn 1947 ac y cloddiwyd ei safle gan H. N. Savory a J. G. Rutter yn 1948.[[cite:" + _CK + "," + _BU + "]]"),
    ("Cockett stands in the old commote of Gower. Lloyd wrote that Gower ‘was the largest in all Wales; it included not only the cliff-bound peninsula which stretches westward from Swansea, but also the wilder country to the north, between the Llwchwr and the Tawe, as far as the foot of the Black Mountains’. Cockett lies between Loughor and Swansea, 4.3 miles east-south-east of Loughor Castle. It was in the country between those two places, Lloyd tells, that Hywel ap Maredudd of Brycheiniog won a battle on 1 January 1136, killing more than five hundred, and in 1151 Maredudd and Rhys crossed the Loughor into Gower and destroyed the castle that guarded the passage of the river.[[cite:" + _L8 + "," + _L2 + "," + _CK + "," + _CLO + "]]",
     "Saif Cocyd yn hen gwmwd Gŵyr. Ysgrifennodd Lloyd mai Gŵyr oedd y cwmwd mwyaf yng Nghymru, gan gynnwys nid yn unig y penrhyn a’i glogwyni sy’n ymestyn i’r gorllewin o Abertawe, ond hefyd y wlad wylltach i’r gogledd, rhwng Llwchwr a Thawe, hyd at droed y Mynydd Du. Mae Cocyd rhwng Casllwchwr ac Abertawe, 4.3 milltir i’r dwyrain-de-ddwyrain o Gastell Casllwchwr. Yn y wlad rhwng y ddau le hynny, medd Lloyd, yr enillodd Hywel ap Maredudd o Frycheiniog frwydr ar 1 Ionawr 1136, gan ladd dros bum cant, ac yn 1151 croesodd Maredudd a Rhys Lwchwr i Ŵyr a dinistrio’r castell a warchodai’r rhyd dros yr afon.[[cite:" + _L8 + "," + _L2 + "," + _CK + "," + _CLO + "]]"),
    ("Swansea itself, in Lloyd’s words, was then young. Before the Normans the mouth of the Tawe was ‘but a stretch of sand, the haunt of sea-gull and plover’, and it was Earl Henry of Warwick who fixed the centre of his lordship there ‘and thus became the founder of Swansea’. Lewis gave its Cymraeg name as ‘Abertawy’, from the mouth of the Tawe. The stone at Cockett was already standing, 2.2 miles to the west-north-west of where the castle would rise.[[cite:" + _L8 + "," + _L2 + "," + _LSW + "," + _CSW + "," + _CK + "]]",
     "Roedd Abertawe ei hun, yng ngeiriau Lloyd, yn ifanc bryd hynny. Cyn y Normaniaid nid oedd aber Tawe ond llain o dywod, cynefin gwylan a chwtiad, a’r Iarll Henry o Warwick a sefydlodd ganolfan ei arglwyddiaeth yno, a thrwy hynny daeth yn sylfaenydd y dref. Rhoddodd Lewis ei henw Cymraeg fel ‘Abertawy’, o aber Tawe. Roedd maen Cocyd eisoes yn sefyll, 2.2 milltir i’r gorllewin-gogledd-orllewin o’r man lle byddai’r castell yn codi.[[cite:" + _L8 + "," + _L2 + "," + _LSW + "," + _CSW + "," + _CK + "]]"),

    ("## Bonymaen and the Way to Llansamlet",
     "## Bôn-y-maen a’r Ffordd i Lansamlet"),
    ("The fourth stone stands east of the Tawe at Bonymaen. Cadw records it as the remains of a standing stone, probably of the Bronze Age, c. 2300–800 BC. It is of sandstone, 1.3 metres high, with a base 1.2 metres by half a metre, and it leans slightly to the south. It is the one stone of the four that Cadw names as sandstone.[[cite:" + _BY + "]]",
     "Saif y pedwerydd maen i’r dwyrain o Dawe ym Môn-y-maen. Mae Cadw yn ei gofnodi fel gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Tywodfaen ydyw, 1.3 metr o uchder, a’i fôn yn 1.2 metr wrth hanner metr, ac mae’n gwyro ychydig tua’r de. Dyma’r unig faen o’r pedwar y mae Cadw yn ei enwi’n dywodfaen.[[cite:" + _BY + "]]"),
    ("!! mon-bon-y-maen-stone", "!! mon-bon-y-maen-stone"),
    ("It has been protected for a long time. The Ministry of Works list of 1961, which gave every monument under the protection of the Acts on 31 December 1960, already names ‘Swansea, Bon-y-maen standing stone’ among the burial mounds and megalithic monuments of Glamorgan, on the same page as the Cefn Bryn burial chamber in Gower and the burial chamber near Carn Llechart.[[cite:" + _MOW + "]]",
     "Mae wedi’i warchod ers amser maith. Mae rhestr y Weinyddiaeth Gwaith yn 1961, a roddai bob heneb dan warchodaeth y Deddfau ar 31 Rhagfyr 1960, eisoes yn enwi maen hir Bôn-y-maen yn Abertawe ymysg crugiau claddu a henebion megalithig Morgannwg, ar yr un dudalen â siambr gladdu Cefn Bryn yng Ngŵyr a’r siambr gladdu ger Carn Llechart.[[cite:" + _MOW + "]]"),
    ("The words of the place name are simple Cymraeg. Bôn is a base, the bottom or foot of a thing, like the stump of a tree, and maen is a stone, so Bon-y-maen reads ‘the base of the stone’.[[cite:" + _BON + "," + _MAEN + "]]",
     "Mae geiriau enw’r lle yn Gymraeg syml. Bôn yw gwaelod neu sail peth, fel boncyff coeden, a maen yw carreg, felly mae Bôn-y-maen yn darllen ‘gwaelod y maen’.[[cite:" + _BON + "," + _MAEN + "]]"),
    ("Lewis’s book of 1834 traces a lane through this ground. In setting out the new bounds of the borough of Swansea, it follows ‘a Lane which leads from the Southern Extremity of the Parish of Llansamlet, over Cilvay Hill and by Bon-y-maen, to Llansamlet Church’. Llansamlet itself Lewis described as a parish ‘intersected by the river Tawy, and by the turnpike road from Swansea to Neath’, with collieries employing about five hundred men and three copper-works, their produce carried to the port of Swansea by canal, tram-road and river.[[cite:" + _LB + "," + _LS + "]]",
     "Mae llyfr Lewis yn 1834 yn olrhain lôn drwy’r tir hwn. Wrth osod ffiniau newydd bwrdeistref Abertawe, mae’n dilyn lôn sy’n arwain o ben deheuol plwyf Llansamlet, dros Fryn Cilfái a heibio i Fôn-y-maen, i eglwys Llansamlet. Disgrifiodd Lewis Lansamlet ei hun fel plwyf y mae afon Tawe a’r tyrpeg o Abertawe i Gastell-nedd yn ei groesi, â glofeydd yn cyflogi tua phum cant o ddynion a thri gwaith copr, a’u cynnyrch yn cael ei gludo i borthladd Abertawe ar hyd camlas, tramffordd ac afon.[[cite:" + _LB + "," + _LS + "]]"),
    ("Cilfai is the name of Samled’s church. The Lives of the British Saints records that in the Iolo Manuscripts the saint Samled ‘is stated to have his church at Cilfai, in the cantref of Gorfynydd, in Glamorganshire, which is known as Llansamlet’, and that a well of Illtud, ‘Fons S’ti Yltuti’, is named in Llansamlet in the fourteenth century. The lane by Bon-y-maen led to that church, and Lewis gave its dedication as ‘St. Samled’.[[cite:" + _SAM + "," + _LS + "," + _LB + "]]",
     "Enw eglwys Samled yw Cilfái. Mae’r Lives of the British Saints yn cofnodi bod Llawysgrifau Iolo yn dweud bod eglwys y sant Samled yng Nghilfái, yng nghantref Gorfynydd ym Morgannwg, a elwir Llansamlet, a bod ffynnon Illtud, ‘Fons S’ti Yltuti’, yn cael ei henwi yn Llansamlet yn y bedwaredd ganrif ar ddeg. Arweiniai’r lôn heibio i Fôn-y-maen i’r eglwys honno, a rhoddodd Lewis ei chysegriad i Samled.[[cite:" + _SAM + "," + _LS + "," + _LB + "]]"),

    ("## Four Stones Side by Side",
     "## Pedwar Maen Ochr yn Ochr"),
    ("Set together, Cadw’s figures show four different stones. Bryn Maen is the tall one, about 4 metres high and only a metre across. Bryn-y-Rhyd is the broad one, 2.1 metres wide and 2.45 metres tall, layered on its face. Cockett is short and deep, 1.2 metres high and 1.2 metres thick. Bonymaen, 1.3 metres high, is the sandstone pillar that leans to the south.[[cite:" + _ALL + "]]",
     "O’u gosod gyda’i gilydd, mae ffigurau Cadw yn dangos pedwar maen gwahanol. Bryn Maen yw’r un tal, tua 4 metr o uchder a dim ond metr ar draws. Bryn-y-Rhyd yw’r un llydan, 2.1 metr o led a 2.45 metr o uchder, a’i wyneb yn haenog. Mae Cocyd yn fyr ac yn ddwfn, 1.2 metr o uchder ac 1.2 metr o drwch. Bôn-y-maen, 1.3 metr o uchder, yw’r golofn dywodfaen sy’n gwyro tua’r de.[[cite:" + _ALL + "]]"),
    ("Cadw dates all four to the Bronze Age, c. 2300–800 BC: ‘probably’ for Bryn Maen, Cockett and Bonymaen, and ‘thought to’ for Bryn-y-Rhyd. No dig is recorded at any of the four, and no find is recorded from them. Their records describe each stone as it stands now, in its field or on its hill.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pedwar i’r Oes Efydd, tua 2300–800 CC: ‘yn ôl pob tebyg’ ar gyfer Bryn Maen, Cocyd a Bôn-y-maen, a ‘credir’ ar gyfer Bryn-y-Rhyd. Nid oes cofnod o gloddio yn yr un o’r pedwar, na chofnod o ddim a gafwyd ohonynt. Mae eu cofnodion yn disgrifio pob maen fel y saif heddiw, yn ei gae neu ar ei fryn.[[cite:" + _ALL + "]]"),
    ("They are part of a wider country of monuments. The tombs on Graig Fawr above Pontarddulais belong to the age of the first farmers, older than the stones; the burial chambers of Cefn Bryn and Carn Llechart are of the same age. The standing stones of Llangyndeyrn to the west, and the Burry stones in west Gower, are of the same Bronze Age as these four.[[cite:" + _GF + "," + _CB + "," + _CL + "," + _PC + "," + _BU + "," + _ALL + "]]",
     "Maent yn rhan o wlad ehangach o henebion. Perthyn y beddrodau ar Graig Fawr uwchben Pontarddulais i oes y ffermwyr cyntaf, yn hŷn na’r meini; o’r un oes y mae siambrau claddu Cefn Bryn a Charn Llechart. Mae meini hirion Llangyndeyrn i’r gorllewin, a meini Burry yng ngorllewin Gŵyr, o’r un Oes Efydd â’r pedwar hyn.[[cite:" + _GF + "," + _CB + "," + _CL + "," + _PC + "," + _BU + "," + _ALL + "]]"),

    ("## The Stones in Their Country",
     "## Y Meini yn Eu Gwlad"),
    ("These four stones stand in a country that has changed more than most in Wales. Lewis’s parishes of 1834 were already full of turnpikes, tram-roads, collieries and copper-works, and two of the stones now stand within Swansea. Each keeps its place: Bryn Maen on its low hill above the Gwili, Bryn-y-Rhyd in its field above the watercourse, the conglomerate slab at Cockett and the leaning sandstone at Bonymaen.[[cite:" + _LN + "," + _LE + "," + _LS + "," + _ALL + "]]",
     "Saif y pedwar maen hyn mewn gwlad a newidiodd yn fwy na’r rhan fwyaf o Gymru. Roedd plwyfi Lewis yn 1834 eisoes yn llawn tyrpegau, tramffyrdd, glofeydd a gweithfeydd copr, ac mae dau o’r meini bellach o fewn Abertawe. Mae pob un yn cadw ei le: Bryn Maen ar ei fryn isel uwchben Gwili, Bryn-y-Rhyd yn ei gae uwchben y cwrs dŵr, slab cyd-dyrfaen Cocyd a’r tywodfaen sy’n gwyro ym Môn-y-maen.[[cite:" + _LN + "," + _LE + "," + _LS + "," + _ALL + "]]"),
    ("Their names are Cymraeg, and they tell the stones plainly: the hill of the stone, the hill of the ford, the base of the stone. Around them are the churches of Non, mother of Dewi, and of Samled, the birthplace of John Walters, and the old lands of Carnwyllion and Gower that the princes of Deheubarth fought to hold. The people of the Bronze Age raised these stones between the Gwili and the Tawe, and they stand there still, in the land of the Cymry, under names given in Cymraeg.[[cite:" + _BRYN + "," + _RHYD + "," + _BON + "," + _MAEN + "," + _NON + "," + _SAM + "," + _LE + "," + _L8 + "," + _L2 + "," + _ALL + "]]",
     "Cymraeg yw eu henwau, ac maent yn adrodd y meini’n blaen: bryn y maen, bryn y rhyd, gwaelod y maen. O’u cwmpas mae eglwysi Non, mam Dewi, a Samled, man geni John Walters, a hen diroedd Carnwyllion a Gŵyr y bu tywysogion Deheubarth yn ymladd i’w dal. Cododd pobl yr Oes Efydd y meini hyn rhwng Gwili a Thawe, ac maent yn sefyll yno o hyd, yng ngwlad y Cymry, dan enwau a roddwyd yn Gymraeg.[[cite:" + _BRYN + "," + _RHYD + "," + _BON + "," + _MAEN + "," + _NON + "," + _SAM + "," + _LE + "," + _L8 + "," + _L2 + "," + _ALL + "]]"),

    ("-> town-llanelli.html | The Town of Llanelli",
     "-> town-llanelli.html | Tref Llanelli"),
    ("-> town-pontarddulais.html | The Town of Pontarddulais",
     "-> town-pontarddulais.html | Tref Pontarddulais"),
    ("-> town-swansea.html | The City of Swansea",
     "-> town-swansea.html | Dinas Abertawe"),
    ("-> town-loughor.html | Loughor on Its River",
     "-> town-loughor.html | Casllwchwr ar Ei Afon"),
    ("-> place-swansea-castle.html | Swansea Castle",
     "-> place-swansea-castle.html | Castell Abertawe"),
    ("-> place-loughor-castle.html | Loughor Castle",
     "-> place-loughor-castle.html | Castell Casllwchwr"),
    ("-> place-cantref-eginog.html | The Cantref of Eginog",
     "-> place-cantref-eginog.html | Cantref Eginog"),
    ("-> person-non.html | Saint Non, Mother of Dewi",
     "-> person-non.html | Santes Non, Mam Dewi"),
    ("-> place-graig-fawr-and-coed-y-cwm-tombs.html | The Tombs of Graig Fawr and Coed-y-Cwm",
     "-> place-graig-fawr-and-coed-y-cwm-tombs.html | Beddrodau Graig Fawr a Choed-y-cwm"),
    ("-> place-standing-stones-of-llangyndeyrn-and-kidwelly.html | The Standing Stones of Llangyndeyrn and Kidwelly",
     "-> place-standing-stones-of-llangyndeyrn-and-kidwelly.html | Meini Hirion Llangyndeyrn a Chydweli"),
    ("-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | The Tombs of Gower: Cefn Bryn, Penmaen and Sweyne’s Howe",
     "-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | Beddrodau Gŵyr: Cefn Bryn, Penmaen a Sweyne’s Howe"),
    ("-> place-burry-stones-and-newton-henge-gower.html | The Burry Stones and Newton Henge, Gower",
     "-> place-burry-stones-and-newton-henge-gower.html | Meini Burry a Henge Newton, Gŵyr"),
    ("-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart and Pen-yr-Alltwen: Tombs Above the Tawe",
     "-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart a Phen-yr-Alltwen: Beddrodau uwchben Tawe"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-cilymaenllwyd-cross-pwll.html | The Cross-Marked Stone at Cilymaenllwyd, Pwll",
     "-> place-cilymaenllwyd-cross-pwll.html | Y Garreg â Chroes yng Nghilymaenllwyd, y Pwll"),
])


PLACES = [
    ("standing-stones-of-llannon-llanedi-and-swansea", "The Standing Stones of Llannon, Llanedi and Swansea", "Meini Hirion Llannon, Llanedi ac Abertawe", "ancient", 51.74088, -4.09388,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing stones between the Gwili, the Loughor and the Tawe: tall Bryn Maen in Llannon, the broad layered slab of Bryn-y-Rhyd in Llanedi, and the stones of Cockett and Bonymaen in Swansea.",
     "Pedwar maen hir o’r Oes Efydd rhwng Gwili, Llwchwr a Thawe: Bryn Maen tal yn Llannon, slab llydan haenog Bryn-y-Rhyd yn Llanedi, a meini Cocyd a Bôn-y-maen yn Abertawe."),
]

PHOTOS = {
 'standing-stones-of-llannon-llanedi-and-swansea': ('Maenhir Brynrhyd Standing Stone - geograph.org.uk - 2136850.jpg', 'The Bryn-y-Rhyd standing stone in Llanedi, with its layered face', 'Maen hir Bryn-y-Rhyd yn Llanedi, a’i wyneb haenog', 'Alan Richards, CC BY-SA 2.0'),
}
