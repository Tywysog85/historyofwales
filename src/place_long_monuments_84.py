"""The fuller place pages, monuments of Wales, batch 37, part 84 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled monuments of the parish of Llanafanfawr in Buellt, west
of the Wye: Saith-Maen Standing Stones, a stone row (BR065), Hafen standing stone pair (BR378),
Standing Stone NE of Capel Rhos (BR090), Standing Stone SSE of Dol-y-Felin (BR091) and Pen-y-bont Standing Stone
(BR265, Cadw page name Llanyre, but Cadw's list, the BR number and the map put it in Llanafanfawr,
on the Breconshire bank of the Wye opposite Newbridge; second check 24 Dec). Page id "saith-maen-and-the-standing-stones-of-llanafanfawr", pinned at Saith Maen.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night37.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered for these five, so no Coflein cite is given for them) and printed accounts read on
the Internet Archive: Theophilus Jones, A History of the County of Brecknock, enlarged by Sir Joseph Russell Bailey,
first Baron Glanusk, vol. 2 (Brecknock, 1909), pp. 223, 225-229 (page images checked for the quotes on pp. 223 and 226); Samuel Lewis, A Topographical Dictionary of Wales,
vol. 2 (London, 1834), 'Llanavan-Vawr', 'Llanwrthwl' and 'Llanyre'; Edward Anwyl, 'The Early Settlers of Brecon',
Archaeologia Cambrensis, 6th series, vol. 3 (1903), p. 26; John Lloyd, Historical Memoranda of Breconshire (Brecon,
1903), pp. 80-81; Christopher J. Evans, Breconshire (Cambridge County Geographies, Cambridge, 1912), pp. 89-90, 159,
164.
Reused key: am1b-wcd-trwyth (src/person_long_saints_g.py: A Welsh Classical Dictionary on Cafall and Carn Gafallt).
Care taken: Cadw's "probably" stays for every date; Saith Maen is told as Cadw counts it, eight stones in a row 7 m
long, though its name says seven, and the old writers' "irregularly placed" is kept in their own words; the 1977 dig is
told only as far as Cadw's summary goes; Jones's and Lewis's battle of Llechryd stays their guess, and Lloyd's "finger
posts" his view; Anwyl's line is kept to his own words (his older theories of peoples are left out); the Dol-y-felin
tradition is told as Jones and Evans give it, and Jones's later dating of Saint Afan is left out (the site follows the
early sixth century, story-llanafan-fawr); Lewis's Maen Hir "at a small distance from the church" is not tied to any one
of the five, since he names no place; Jones's chapel of Rhos y capel is not tied to Capel Rhos; the Capel Rhos circle
or alignment stays Cadw's "suggestions"; the story of the church, the saint's tomb and Gerald's miracle is left to the
long read and only linked; no stone is said to be aligned on anything; no stone is called fallen.
Distances from lat/lon (Cadw: Saith Maen 52.23100,-3.53980; Hafen 52.22465,-3.52107; Capel Rhos 52.19079,-3.53945;
Dol-y-felin 52.18409,-3.49830; Pen-y-bont 52.21152,-3.44582; site places: Builth Wells 52.150,-3.402; Builth Castle
52.1492,-3.39855; Rhayader Castle 52.30072,-3.51451; Llandrindod Wells 52.242,-3.379; file 55 pin 52.15111,-3.25829;
file 73 pin 52.22616,-3.36063; file 85 Maen Serth 52.31687,-3.55199): Saith Maen to Hafen 0.9 miles ESE (119); Saith
Maen to Capel Rhos 2.8 S (180); Saith Maen to Dol-y-felin 3.7 SSE (152); Saith Maen to Pen-y-bont 4.2 ESE (109); Hafen
to Capel Rhos 2.5 SSW (198); Hafen to Dol-y-felin 3.0 SSE (161); Hafen to Pen-y-bont 3.3 ESE (106); Capel Rhos to
Dol-y-felin 1.8 ESE (105); Dol-y-felin to Pen-y-bont 2.9 NE (50); Saith Maen to Builth Wells 8.1 SE (134); Dol-y-felin
to Builth Wells 4.7 ESE (120); Pen-y-bont to Builth Wells 4.6 SSE (156); Saith Maen to Rhayader Castle 4.9 NNE (13);
Saith Maen to Maen Serth 6.0 N (355); Saith Maen to Llandrindod Wells 6.8 E (84); Pen-y-bont to Llandrindod Wells 3.5
NE (53); Saith Maen to file 73 pin 7.6 E (92); Saith Maen to file 55 pin 13.1 ESE (115).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m84-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_JONESB = ("Theophilus Jones (scan on the Internet Archive)", "Theophilus Jones (sgan ar yr Internet Archive)")
_JONES = ("Theophilus Jones, A History of the County of Brecknock, enlarged by Sir Joseph Russell Bailey, first Baron "
          "Glanusk, vol. 2 (Brecknock: Blissett, Davies & Co., 1909)")
_EVANSB = ("C. J. Evans (scan on the Internet Archive)", "C. J. Evans (sgan ar yr Internet Archive)")
_EVANS = "Christopher J. Evans, Breconshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1912)"

_SM = "m84-cadw-saithmaen"
_HF = "m84-cadw-hafen"
_CR = "m84-cadw-capelrhos"
_DF = "m84-cadw-dolyfelin"
_PB = "m84-cadw-penybont"
_JR = "m84-jones-rhossaithmaen"
_JA = "m84-jones-afan"
_JP = "m84-jones-parish"
_JN = "m84-jones-newbridge"
_LA = "m84-lewis-llanafan"
_LW = "m84-lewis-llanwrthwl"
_LY = "m84-lewis-llanyre"
_AN = "m84-anwyl1903"
_LL = "m84-lloyd1903"
_EA = "m84-evans-antiquities"
_EP = "m84-evans-parishes"
_WT = "am1b-wcd-trwyth"
_ALL = ",".join([_SM, _HF, _CR, _DF, _PB])


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_SM] = src(
    "Cadw: BR065", "Cadw: BR065", "Saith-Maen Standing Stones, Llanafanfawr, scheduled monument BR065", *_CADW,
    "Cadw’s description: the remains of a stone row, which probably date to the Bronze Age (c. 2300–800 BC). The row contains eight small stones set in a straight line, 7 m long and orientated E/W. The largest of the stones is 0.61 m wide and 0.51 m high while the smallest is 0.1 m wide and only partly visible above the turf. An excavation, undertaken in 1977, investigated the largest stone and the gap between the eastern two stones and the hollows of the excavation trenches are still visible.",
    "Disgrifiad Cadw: gweddillion rhes gerrig, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r rhes yn cynnwys wyth maen bach wedi’u gosod mewn llinell syth, 7 m o hyd ac yn rhedeg o’r dwyrain i’r gorllewin. Mae’r maen mwyaf yn 0.61 m o led a 0.51 m o uchder, a’r lleiaf yn 0.1 m o led a dim ond yn rhannol i’w weld uwchben y dywarchen. Mewn cloddio yn 1977 archwiliwyd y maen mwyaf a’r bwlch rhwng y ddau faen dwyreiniol, ac mae pantiau’r ffosydd cloddio i’w gweld o hyd.",
    url=_AM + "131442-saith-maen-standing-stones-llanafanfawr")
CITES[_HF] = src(
    "Cadw: BR378", "Cadw: BR378", "Hafen standing stone pair, Llanafanfawr, scheduled monument BR378", *_CADW,
    "Cadw’s description: the remains of a stone alignment, situated upon the summit of the ridge of Hafen, on the SW-facing flanks of Drum Ddu. The alignment comprises two standing stones and a small burial cairn, aligned from NE to SW along the ridge of the summit. The two standing stones are similar in size, measuring 0.9 m in height, 0.7 m in width and 0.3 m in thickness; they are situated 17.5 m apart; that to the SW leans towards the NW, while that to the NE leans towards the SW. The small burial cairn is situated 45 m to the NE (at SN 96238 59614) and measures 4.5 m in diameter and 0.2 m in height.",
    "Disgrifiad Cadw: gweddillion rhes o feini ar gopa cefnen Hafen, ar lethrau de-orllewinol Drum Ddu. Mae’r rhes yn cynnwys dau faen hir a charnedd gladdu fach, mewn llinell o’r gogledd-ddwyrain i’r de-orllewin ar hyd cefn y copa. Mae’r ddau faen hir yn debyg eu maint, 0.9 m o uchder, 0.7 m o led a 0.3 m o drwch; saif 17.5 m rhyngddynt; mae’r un de-orllewinol yn gwyro tua’r gogledd-orllewin, a’r un gogledd-ddwyreiniol tua’r de-orllewin. Mae’r garnedd gladdu fach 45 m i’r gogledd-ddwyrain (yn SN 96238 59614), 4.5 m ar draws a 0.2 m o uchder.",
    url=_AM + "129880-hafen-standing-stone-pair-llanafanfawr")
CITES[_CR] = src(
    "Cadw: BR090", "Cadw: BR090", "Standing Stone NE of Capel Rhos, Llanafanfawr, scheduled monument BR090", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). There are an additional two recumbent stones lying 3 m to the W of the standing stone, leading to suggestions that the site could be the remains of a largely destroyed stone circle or alignment. The standing stone measures 2 m high, 1.25 m wide and 0.8 m thick and has one visible packing stone at its base.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae dau faen arall yn gorwedd 3 m i’r gorllewin o’r maen hir, ac awgrymwyd o’r herwydd y gall y safle fod yn weddillion cylch cerrig neu res o feini a ddinistriwyd i raddau helaeth. Mae’r maen hir yn 2 m o uchder, 1.25 m o led a 0.8 m o drwch, ac mae un maen pacio i’w weld wrth ei fôn.",
    url=_AM + "131632-standing-stone-north-east-of-capel-rhos-llanafanfawr")
CITES[_DF] = src(
    "Cadw: BR091", "Cadw: BR091", "Standing Stone SSE of Dol-y-Felin, Llanafanfawr, scheduled monument BR091", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It comprises a large upright stone, triangular in plan and measuring 1.3 m on the N face, 1.2 m wide on the SE face and 1.7 m wide on the W face, standing to a height of 2.45 m. The top of the stone leans to the W and there are packing stones, or clearance stones, evident around its base.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Maen mawr unionsyth ydyw, trionglog ei gynllun, 1.3 m ar ei wyneb gogleddol, 1.2 m o led ar ei wyneb de-ddwyreiniol ac 1.7 m o led ar ei wyneb gorllewinol, ac yn sefyll 2.45 m o uchder. Mae pen y maen yn gwyro tua’r gorllewin, ac mae cerrig pacio, neu gerrig clirio, i’w gweld o gwmpas ei fôn.",
    url=_AM + "131646-standing-stone-sse-of-dol-y-felin-llanafanfawr")
CITES[_PB] = src(
    "Cadw: BR265", "Cadw: BR265", "Pen-y-bont Standing Stone, Llanyre, scheduled monument BR265", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is irregular in form, measuring 1.2 m x 0.7 m at its base and standing to a height of 1.75 m, with a flat top. The stone stands within a hollow measuring 3.5 m and is surrounded by packing stones.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn afreolaidd ei ffurf, 1.2 m wrth 0.7 m wrth ei fôn ac 1.75 m o uchder, â phen gwastad. Saif y maen mewn pant 3.5 m ar draws, a cherrig pacio o’i gwmpas.",
    url=_AM + "131038-pen-y-bont-standing-stone-llanyre")
CITES[_JR] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, p. 223", "Jones, Brycheiniog (arg. 1909), cyf. 2, t. 223", _JONES + ", p. 223 (Llanwrthwl)", *_JONESB,
    "‘A great part of this parish consists of lofty hills, bogs and commons ; among the first is the Drygarn or Derwydd garn, (Mount Druid or Druid’s rock), part of which is in Llanvihangel Abergwessin … On the top of this are many Carnau or Carneddau, large heaps of stones, as there are also upon a less elevated eminence not far from hence, called Gemrhiw. On the road from Llandovery and Llangamarch to Rhayader, are seen stones placed irregularly in the ground, which have given a common, partly in this parish and partly in Llanafan, the name of Rhôs saith maen, or Seven-stone common ; whether they are sepulchral, military or druidical remains, is not known, but from the name of Rhos y beddau, the common of the graves, not far from hence, nearer to the river Wye, it should seem they commemorate a battle, most likely that of Llechryd and the slaughter in the flight of Riryd and Cadwgan.’",
    "Mae rhan fawr o’r plwyf hwn yn fryniau uchel, corsydd a chomins; ymhlith y bryniau mae’r Drygarn neu Dderwydd garn (Mynydd y Derwydd neu Graig y Derwydd), a rhan ohono ym mhlwyf Llanfihangel Abergwesyn; ar ei ben mae llawer o garnau neu garneddau, tomenni mawr o gerrig, fel sydd hefyd ar fryncyn is heb fod ymhell, a elwir Gemrhiw. Ar y ffordd o Lanymddyfri a Llangamarch i Raeadr Gwy gwelir meini wedi’u gosod yn afreolaidd yn y ddaear, sydd wedi rhoi i gomin, rhan ohono yn y plwyf hwn a rhan yn Llanafan, yr enw Rhos saith maen, neu Gomin y saith maen; ni wyddys ai claddu, rhyfel neu dderwyddon a’u cododd, ond o enw Rhos y beddau, comin y beddau, heb fod ymhell, yn nes at afon Gwy, ymddengys eu bod yn coffáu brwydr, brwydr Llechryd yn fwyaf tebyg a’r lladdfa wrth i Ririd a Chadwgan ffoi.",
    url=_IA + "historyofcountyo02jone")
CITES[_JA] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, pp. 225–226", "Jones, Brycheiniog (arg. 1909), cyf. 2, tt. 225–226", _JONES + ", pp. 225–226 (Llanafan Fawr)", *_JONESB,
    "‘The church is situated upon an eminence, and is dedicated to Avan or Avanus, a bishop and martyr … acknowledged and noticed in all the MS. pedigrees of the Welsh saints’. The bishop ‘is supposed to have been murdered by the Danes in one of their irruptions into Wales, in a meadow on the Whefri side, not far below the vicarage house, where a maen hir of about six feet high was placed and still continues to preserve the memory of that flagitious deed.’ In the churchyard is the saint’s tombstone, inscribed ‘HIC JACET SANCTUS AVANUS EPISCOPUS’.",
    "Mae’r eglwys ar fryncyn, wedi’i chysegru i Afan neu Afanus, esgob a merthyr a gydnabyddir ac a nodir yn holl achau llawysgrif saint Cymru. Credir i’r esgob gael ei lofruddio gan y Daniaid yn un o’u cyrchoedd i Gymru, mewn dôl ar lan y Chwefri, heb fod ymhell islaw tŷ’r ficer, lle gosodwyd maen hir tua chwe throedfedd o uchder sy’n dal i gadw cof y weithred ysgeler honno. Yn y fynwent mae carreg fedd y sant, ac arni HIC JACET SANCTUS AVANUS EPISCOPUS.",
    url=_IA + "historyofcountyo02jone")
CITES[_JP] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, pp. 227–228", "Jones, Brycheiniog (arg. 1909), cyf. 2, tt. 227–228", _JONES + ", pp. 227–228 (Llanafan Fawr)", *_JONESB,
    "‘The general appearance of the mother parish is that of a tempestuous ocean, instantaneously arrested in its progress, and converted from solubility into a solid mass or substance’. ‘The rivers which run through this parish are the Dulas, flowing through the centre of it, and Chwefri on the east.’ ‘The vicarage house is called Persant, corruptly for Berth y Sanct, the saint’s hedge, or the hedge near which the saint was murdered. It is thus written in an old deed.’ It ‘is pleasantly situated on the banks of the Chwefri, about a quarter of a mile below the church’.",
    "Golwg gyffredinol y fam-blwyf yw môr tymhestlog wedi’i atal yn sydyn ar ei hynt a’i droi o hylif yn fàs solet. Yr afonydd sy’n rhedeg drwy’r plwyf yw’r Dulas, drwy ei ganol, a’r Chwefri ar y dwyrain. Gelwir tŷ’r ficer yn Persant, llygriad o Berth y Sanct, perth y sant, neu’r berth y llofruddiwyd y sant gerllaw iddi; felly yr ysgrifennwyd ef mewn hen weithred. Mae ar lan y Chwefri, tua chwarter milltir islaw’r eglwys.",
    url=_IA + "historyofcountyo02jone")
CITES[_JN] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, pp. 228–229", "Jones, Brycheiniog (arg. 1909), cyf. 2, tt. 228–229", _JONES + ", pp. 228–229 (Llysdinam parish, the Glanusk notes)", *_JONESB,
    "‘The hamlet of Llysdinam and the village of Newbridge on Wye were in the year 1882 created an ecclesiastical parish, carved out of Llanafan fawr in Brecknock, and Llanyre in the county of Radnor.’ ‘Newbridge and Llysdinam are connected by a bridge over the Wye.’ ‘The church of Llanyre is three miles from Newbridge, and that of Llanafan fawr in the opposite direction.’",
    "Yn 1882 gwnaed pentrefan Llys-dinam a phentref y Bontnewydd ar Wy yn blwyf eglwysig, wedi’i dorri allan o Lanafan Fawr ym Mrycheiniog a Llanllŷr yn sir Faesyfed. Mae pont dros afon Gwy yn cysylltu’r Bontnewydd a Llys-dinam. Mae eglwys Llanllŷr dair milltir o’r Bontnewydd, ac eglwys Llanafan Fawr i’r cyfeiriad arall.",
    url=_IA + "historyofcountyo02jone")
CITES[_LA] = src(
    "Lewis, 1834, ‘Llanavan-Vawr’", "Lewis, 1834, ‘Llanavan-Vawr’", _LEWIS2 + ", ‘Llanavan-Vawr (Llan-Avan-Vawr)’", *_LEWIS,
    "‘a parish in the hundred of Builth, county of Brecknock, South Wales, 6 miles (N. W. by W.) from Builth, comprising the hamlet of Llysdinam … and containing 936 inhabitants’. ‘The surface of this parish is abruptly broken into precipitous eminences and deep glens’. ‘The parish is bounded on the north by a small stream called the Whevri’. ‘The church, dedicated to St. Avan, consists only of a nave of considerable length, with a low massive tower at the western end’. ‘At a small distance from the church is a Maen Hir, or upright stone, supposed to be of Druidical erection.’",
    "Plwyf yng nghantref Buellt, sir Frycheiniog, 6 milltir i’r gogledd-orllewin wrth orllewin o Lanfair-ym-Muallt, yn cynnwys pentrefan Llys-dinam, â 936 o drigolion; mae wyneb y plwyf wedi’i dorri’n sydyn yn fryniau serth a glynnoedd dwfn; ar y gogledd mae nant fach a elwir y Chwefri yn ffin iddo; mae’r eglwys, a gysegrwyd i Afan Sant, yn ddim ond corff hir â thŵr isel cadarn yn y pen gorllewinol; heb fod ymhell o’r eglwys mae maen hir, neu garreg unionsyth, y tybir ei bod o godiad y derwyddon.",
    url=_IA + "topographicaldic12lewi")
CITES[_LW] = src(
    "Lewis, 1834, ‘Llanwrthwl’", "Lewis, 1834, ‘Llanwrthwl’", _LEWIS2 + ", ‘Llanwrthwl (Llan-Wrthwl)’", *_LEWIS,
    "Llanwrthwl, ‘in the hundred of Builth, county of Brecknock, South Wales, 3 miles (S. by E.) from Rhaiadr’. ‘On the hills are several cairns, especially on the height called Drygarn, or Derwydd Garn, implying “the Druid’s rock or mount” … There are also some cairns on an eminence of less elevation, called Gemrhiw. On Rhôs-saith-maen, or “the Seven Stone Common,” which is partly in this parish, and partly in that of Llanavan, are some stones very irregularly placed ; but whether they are military, sepulchral, or Druidical remains, cannot be precisely determined. Near this common is another, called Rhôs y beddau, or “the common of the graves,” the name of which would appear to commemorate some great battle, probably that of Llechrhŷd.’",
    "Llanwrthwl, yng nghantref Buellt, sir Frycheiniog, 3 milltir i’r de wrth ddwyrain o Raeadr Gwy; ar y bryniau mae sawl carnedd, yn enwedig ar y copa a elwir Drygarn, neu Dderwydd Garn, sef ‘craig neu fynydd y derwydd’, ac mae rhai carneddau ar fryncyn is a elwir Gemrhiw; ar Ros saith maen, neu ‘Gomin y saith maen’, sydd rhan yn y plwyf hwn a rhan ym mhlwyf Llanafan, mae rhai meini wedi’u gosod yn afreolaidd iawn, ond ni ellir dweud yn fanwl ai olion rhyfel, claddu neu dderwyddon ydynt; ger y comin hwn mae un arall, Rhos y beddau, ‘comin y beddau’, a’i enw fel petai’n coffáu rhyw frwydr fawr, brwydr Llechryd yn ôl pob tebyg.",
    url=_IA + "topographicaldic12lewi")
CITES[_LY] = src(
    "Lewis, 1834, ‘Llanyre’", "Lewis, 1834, ‘Llanyre’", _LEWIS2 + ", ‘Llanyre, or Llanhir (Llan-hir)’", *_LEWIS,
    "‘LLANYRE, or LLANHIR (LLAN-HIR), a parish in the hundred of Rhaiadr, county of Radnor, South Wales, 5 miles (N.) from Builth, on the road to Rhaiadr’. ‘This parish is situated between the rivers Wye and Ithon, by the former of which it is bounded on the west, and by the latter on the east.’ ‘There are places of worship for Baptists and Wesleyan Methodists, at Newbridge, on the border of the parish.’",
    "Llanllŷr, neu Lanhir, plwyf yng nghantref Rhaeadr, sir Faesyfed, 5 milltir i’r gogledd o Lanfair-ym-Muallt, ar y ffordd i Raeadr Gwy; mae’r plwyf rhwng afonydd Gwy ac Ieithon, â’r gyntaf yn ffin iddo ar y gorllewin a’r ail ar y dwyrain; mae addoldai i’r Bedyddwyr a’r Methodistiaid Wesleaidd yn y Bontnewydd, ar ffin y plwyf.",
    url=_IA + "topographicaldic12lewi")
CITES[_AN] = src(
    "Anwyl, Arch. Camb. 1903, p. 26", "Anwyl, Arch. Camb. 1903, t. 26", "Edward Anwyl, ‘The Early Settlers of Brecon’, Archaeologia Cambrensis, 6th series, vol. 3 (1903), p. 26",
    "Edward Anwyl (scan on the Internet Archive)", "Edward Anwyl (sgan ar yr Internet Archive)",
    "On the oldest traces on the Breconshire side of the Wye: they ‘may perhaps be represented by the two “carnau” on the mountain now called “Carn Gafallt” (the “Carn Cabal” of Nennius), and also by the “carnau,” and the monument called “Saith maen,” on “Y Gamrhiw” and “Y Drum ddu.”’ ‘Near Llanafan Fawr there are two “standing stones,” and one near the church of Llanfihangel Bryn Pabuan, while there is also a stone called Maen Cam north-west of Cefn Bran.’",
    "Am yr olion hynaf ar ochr Brycheiniog i afon Gwy: gallant gael eu cynrychioli gan y ddwy garn ar y mynydd a elwir bellach yn Garn Gafallt (Carn Cabal Nennius), a hefyd gan y carnau, a’r heneb a elwir Saith maen, ar y Gamrhiw a’r Drum Ddu. Ger Llanafan Fawr mae dau faen hir, ac un ger eglwys Llanfihangel Bryn Pabuan, ac mae hefyd faen a elwir Maen Cam i’r gogledd-orllewin o Gefn Brân.",
    url=_IA + "sim_archaeologia-cambrensis_1903-01_3_part-1")
CITES[_LL] = src(
    "Lloyd, Historical Memoranda (1903), pp. 80–81", "Lloyd, Historical Memoranda (1903), tt. 80–81", "John Lloyd, Historical Memoranda of Breconshire (Brecon: Ellis Owen, 1903), pp. 80–81",
    "John Lloyd (scan on the Internet Archive)", "John Lloyd (sgan ar yr Internet Archive)",
    "On the old maps of Breconshire: John Speed’s, ‘published in 1608’; Christopher Saxton’s, ‘made from actual survey in 1578’; and John Blaeu’s, ‘published in 1662’. ‘In the parish of Llanwrthwl, there is the well-known rhos saith maen, “Wet Place of the Seven Stones,” and all the maps give the name, Jones further drawing little figures of conical stones to represent the Seven. But it is only the old maps that show the important road that led in olden time from Rhayader by the Seven Stones past Llanafan Fawr Church and Aberanell to the well known large upright stone landmark on Maesy-gwaelog Farm near Llanwrtyd. The Seven Stones and this one stone seem to have served as finger posts. On the same important main road the old maps give a place with the curious name of Tulwr Milog, near the Seven Stones, but no such name appears in Jones (who gives very few place names) or on the modern ordnance sheet.’",
    "Am hen fapiau Brycheiniog: map John Speed, a gyhoeddwyd yn 1608; map Christopher Saxton, a wnaed o arolwg go iawn yn 1578; a map John Blaeu, a gyhoeddwyd yn 1662. Ym mhlwyf Llanwrthwl mae’r rhos saith maen adnabyddus, ‘Lle Gwlyb y Saith Maen’, ac mae’r enw ar y mapiau i gyd, a Jones yn tynnu lluniau bach o feini pigfain i gynrychioli’r Saith. Ond dim ond yr hen fapiau sy’n dangos y ffordd bwysig a arweiniai gynt o Raeadr Gwy heibio i’r Saith Maen, heibio i eglwys Llanafan Fawr ac Aberanell, at y maen unionsyth mawr adnabyddus sy’n nod tir ar fferm Maes-y-gwaelog ger Llanwrtyd. Ymddengys fod y Saith Maen a’r maen unigol hwn wedi gwasanaethu fel mynegbyst. Ar yr un briffordd bwysig mae’r hen fapiau’n rhoi lle â’r enw rhyfedd Tulwr Milog, ger y Saith Maen, ond nid yw’r enw yn Jones (sy’n rhoi ychydig iawn o enwau lleoedd) nac ar fap yr Ordnans heddiw.",
    url=_IA + "historicalmemora01lloyuoft")
CITES[_EA] = src(
    "Evans, Breconshire (1912), pp. 89–90", "Evans, Breconshire (1912), tt. 89–90", _EVANS + ", pp. 89–90", *_EVANSB,
    "‘Traces of the hut-sites of prehistoric people have been noted in the neighbourhood of Builth. Several stone circles in various stages of decay have been observed in the county. One stands on the high hill known as Y Gadair near Talgarth, and “Y Cerrig Duon” stands on a hill to the west of Devynock. There are circles near Builth, and on Mannest, a hill near Llansantffraed, are the remains of another.’",
    "Nodwyd olion safleoedd cytiau pobl gynhanesyddol yng nghyffiniau Llanfair-ym-Muallt. Gwelwyd sawl cylch cerrig, mewn gwahanol raddau o ddadfeiliad, yn y sir: un ar y bryn uchel a elwir y Gadair ger Talgarth, a’r Cerrig Duon ar fryn i’r gorllewin o Ddefynnog; mae cylchoedd ger Llanfair-ym-Muallt, ac ar Fannest, bryn ger Llansanffraid, mae olion un arall.",
    url=_IA + "breconshire00evanuoft")
CITES[_EP] = src(
    "Evans, Breconshire (1912), pp. 159, 164", "Evans, Breconshire (1912), tt. 159, 164", _EVANS + ", pp. 159, 164", *_EVANSB,
    "‘Llanafan Fawr (457) is a parish six miles north-west from Builth. In the churchyard of St Afan is an altar tomb with the inscription, “Hic Jacet Sanctus Avanus Episcopus.” In a field on a farm (Dolfelin) stands an ancient monolith believed to mark the site of the grave of a bishop slain by the Danes, and near this runs a stream known as “Nant yr Esgob.”’ ‘Llanwrthwl (1785) is a parish in an agricultural district on the northern extremity of the county, close to the Radnorshire boundary. The parish church contains a twelfth century font, and in the churchyard is a fine menhir. On Rhos Saith Maen (the meadow of the seven stones) are some stones irregularly placed, sometimes designated a stone circle’. ‘Newbridge on the Wye … is a parish partly in Radnorshire and partly in Breconshire, with some trade in lime and coal.’",
    "Plwyf chwe milltir i’r gogledd-orllewin o Lanfair-ym-Muallt yw Llanafan Fawr (457). Ym mynwent Afan Sant mae beddrod allor â’r arysgrif ‘Hic Jacet Sanctus Avanus Episcopus’. Mewn cae ar fferm (Dolfelin) saif maen hir hynafol y credir ei fod yn nodi bedd esgob a laddwyd gan y Daniaid, a gerllaw rhed nant a elwir Nant yr Esgob. Plwyf mewn ardal amaethyddol ym mhen gogleddol y sir, ger ffin Maesyfed, yw Llanwrthwl (1785); mae bedyddfaen o’r ddeuddegfed ganrif yn yr eglwys a maen hir braf yn y fynwent; ar Ros Saith Maen (dôl y saith maen) mae rhai meini wedi’u gosod yn afreolaidd, a elwir weithiau yn gylch cerrig. Plwyf rhan yn sir Faesyfed a rhan ym Mrycheiniog yw’r Bontnewydd ar Wy, â pheth masnach mewn calch a glo.",
    url=_IA + "breconshire00evanuoft")


# ---------- the page ----------
LONG["saith-maen-and-the-standing-stones-of-llanafanfawr"] = _page([
    ("In the hills of Llanafanfawr, west of the Wye, five monuments of the Bronze Age are protected by law, and this page tells them together. Best known is Saith Maen, the Seven Stones, a short straight row of small stones on the moor that took its name from them. Close by on the ridge of Hafen stand two stones and a little cairn. To the south, by Capel Rhos and by the farm of Dol-y-felin, stand two great single stones, the second remembered as the stone of Saint Afan. Down by the Wye, near Newbridge-on-Wye, the Pen-y-bont stone stands in its hollow.[[cite:" + _ALL + "]]",
     "Ym mryniau Llanafan Fawr, i’r gorllewin o afon Gwy, mae pum heneb o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Yr enwocaf yw Saith Maen, rhes fer syth o feini bach ar y rhos a gafodd ei henw ganddynt. Gerllaw ar gefnen Hafen mae dau faen a charnedd fach. I’r de, ger Capel Rhos a ger fferm Dol-y-felin, saif dau faen hir unigol mawr, a chofir yr ail fel maen Afan Sant. I lawr wrth afon Gwy, ger y Bontnewydd ar Wy, saif maen Pen-y-bont yn ei bant.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them as the old writers of Brecknockshire described it: Theophilus Jones, whose History of the county was reprinted with new notes in 1909; Samuel Lewis, whose Topographical Dictionary of Wales went through every parish in 1834; John Lloyd, who studied the old maps of the county in 1903; Edward Anwyl, who wrote of its earliest settlers in the same year; and Christopher Evans, whose Cambridge account of Breconshire came out in 1912.[[cite:" + _JR + "," + _LA + "," + _LL + "," + _AN + "," + _EP + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y disgrifiodd hen awduron Brycheiniog hi: Theophilus Jones, y cyhoeddwyd ei Hanes y sir eto gyda nodiadau newydd yn 1909; Samuel Lewis, a aeth drwy bob plwyf yn ei Topographical Dictionary of Wales yn 1834; John Lloyd, a astudiodd hen fapiau’r sir yn 1903; Edward Anwyl, a ysgrifennodd am ei hymsefydlwyr cynharaf yr un flwyddyn; a Christopher Evans, y daeth ei gyfrol Caergrawnt ar Frycheiniog allan yn 1912.[[cite:" + _JR + "," + _LA + "," + _LL + "," + _AN + "," + _EP + "]]"),
    ("|| Kind | A stone row, a pair of standing stones with a small burial cairn, and three single standing stones[[cite:" + _ALL + "]]",
     "|| Math | Rhes gerrig, pâr o feini hirion â charnedd gladdu fach, a thri maen hir unigol[[cite:" + _ALL + "]]"),
    ("|| Monuments | Saith-Maen Standing Stones (BR065); Hafen standing stone pair (BR378); Standing Stone NE of Capel Rhos (BR090); Standing Stone SSE of Dol-y-Felin (BR091); Pen-y-bont Standing Stone (BR265)[[cite:" + _ALL + "]]",
     "|| Henebion | Saith Maen (BR065); pâr meini hirion Hafen (BR378); maen hir i’r gogledd-ddwyrain o Gapel Rhos (BR090); maen hir i’r de-dde-ddwyrain o Ddol-y-felin (BR091); maen hir Pen-y-bont (BR265)[[cite:" + _ALL + "]]"),
    ("|| Where | Llanafanfawr in Buellt, west of the Wye; Saith Maen is 8.1 miles north-west of Builth Wells[[cite:" + _ALL + "," + _LA + "]]",
     "|| Ble | Llanafan Fawr ym Muellt, i’r gorllewin o afon Gwy; mae Saith Maen 8.1 milltir i’r gogledd-orllewin o Lanfair-ym-Muallt[[cite:" + _ALL + "," + _LA + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _SM + "," + _CR + "," + _DF + "," + _PB + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _SM + "," + _CR + "," + _DF + "," + _PB + "]]"),
    ("|| Dig | Saith Maen, 1977[[cite:" + _SM + "]]",
     "|| Cloddio | Saith Maen, 1977[[cite:" + _SM + "]]"),
    ("|| Tallest Stone | Dol-y-felin, 2.45 metres[[cite:" + _DF + "]]",
     "|| Maen Talaf | Dol-y-felin, 2.45 metr[[cite:" + _DF + "]]"),

    ("## Where Are Saith Maen and the Stones of Llanafanfawr?",
     "## Ble Mae Saith Maen a Meini Llanafan Fawr?"),
    ("Cadw records all five in Llanafan Fawr, on the Breconshire side of the Wye, a parish which Lewis placed in the hundred of Builth. Saith Maen, the pin of this page, is 8.1 miles north-west of Builth Wells and 4.9 miles south-south-west of Rhayader Castle. The pair on Hafen is 0.9 miles east-south-east of the row. The Capel Rhos stone is 2.8 miles due south of Saith Maen, and the Dol-y-felin stone 3.7 miles to its south-south-east. The Pen-y-bont stone, the most easterly of the five, is 4.2 miles east-south-east of the row and 4.6 miles north-north-west of Builth Wells.[[cite:" + _ALL + "]]",
     "Mae Cadw yn cofnodi’r pump yn Llanafan Fawr, ar ochr Brycheiniog i afon Gwy, plwyf a roddodd Lewis yng nghantref Buellt. Mae Saith Maen, pin y dudalen hon, 8.1 milltir i’r gogledd-orllewin o Lanfair-ym-Muallt a 4.9 milltir i’r de-dde-orllewin o Gastell Rhaeadr Gwy. Mae pâr Hafen 0.9 milltir i’r dwyrain-de-ddwyrain o’r rhes. Mae maen Capel Rhos 2.8 milltir i’r de yn union o Saith Maen, a maen Dol-y-felin 3.7 milltir i’r de-dde-ddwyrain ohoni. Mae maen Pen-y-bont, y mwyaf dwyreiniol o’r pump, 4.2 milltir i’r dwyrain-de-ddwyrain o’r rhes a 4.6 milltir i’r gogledd-gogledd-orllewin o Lanfair-ym-Muallt.[[cite:" + _ALL + "]]"),
    ("Lewis placed Llanafan Fawr ‘in the hundred of Builth, county of Brecknock’, 6 miles from Builth, a parish whose surface ‘is abruptly broken into precipitous eminences and deep glens’ and which ‘is bounded on the north by a small stream called the Whevri’. In his day it held 936 people, the hamlet of Llysdinam among them.[[cite:" + _LA + "]]",
     "Rhoddodd Lewis Lanafan Fawr yng nghantref Buellt, sir Frycheiniog, 6 milltir o Lanfair-ym-Muallt, plwyf y mae ei wyneb, yn ei eiriau ef, wedi’i dorri’n sydyn yn fryniau serth a glynnoedd dwfn, a nant fach a elwir y Chwefri yn ffin iddo ar y gogledd. Yn ei ddydd roedd 936 o bobl yn byw ynddo, gan gynnwys pentrefan Llys-dinam.[[cite:" + _LA + "]]"),
    ("Theophilus Jones described the same country, as it appears from the Brecknock Beacons, with an image of his own. ‘The general appearance of the mother parish’, he wrote, ‘is that of a tempestuous ocean, instantaneously arrested in its progress, and converted from solubility into a solid mass or substance.’ Two rivers cross it, ‘the Dulas, flowing through the centre of it, and Chwefri on the east.’[[cite:" + _JP + "]]",
     "Disgrifiodd Theophilus Jones yr un wlad, fel yr ymddengys o Fannau Brycheiniog, â darlun o’i eiddo ei hun. Golwg gyffredinol y fam-blwyf, meddai, yw môr tymhestlog wedi’i atal yn sydyn ar ei hynt a’i droi o hylif yn fàs solet. Mae dwy afon yn ei groesi, yn ei eiriau ef: y Dulas, drwy ei ganol, a’r Chwefri ar y dwyrain.[[cite:" + _JP + "]]"),

    ("## Saith Maen: The Row of the Seven Stones",
     "## Saith Maen: Rhes y Saith Maen"),
    ("Cadw records Saith Maen as the remains of a stone row, which probably dates to the Bronze Age, c. 2300–800 BC. The row holds eight small stones set in a straight line 7 metres long, running east and west. The largest is 0.61 metres wide and 0.51 metres high; the smallest is 0.1 metres wide and only partly visible above the turf.[[cite:" + _SM + "]]",
     "Mae Cadw yn cofnodi Saith Maen fel gweddillion rhes gerrig, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Mae wyth maen bach yn y rhes, wedi’u gosod mewn llinell syth 7 metr o hyd, yn rhedeg o’r dwyrain i’r gorllewin. Mae’r mwyaf yn 0.61 metr o led a 0.51 metr o uchder; mae’r lleiaf yn 0.1 metr o led a dim ond yn rhannol i’w weld uwchben y dywarchen.[[cite:" + _SM + "]]"),
    ("!! mon-saith-maen-row", "!! mon-saith-maen-row"),
    ("In 1977 the row was excavated. The dig investigated the largest stone and the gap between the two most easterly stones, and the hollows of its trenches can still be seen beside them.[[cite:" + _SM + "]]",
     "Yn 1977 cloddiwyd y rhes. Archwiliodd y cloddio y maen mwyaf a’r bwlch rhwng y ddau faen mwyaf dwyreiniol, ac mae pantiau ei ffosydd i’w gweld wrth eu hymyl o hyd.[[cite:" + _SM + "]]"),
    ("The name is plain Cymraeg (Welsh): saith maen, seven stones. Cadw counts eight in the row today, one of them barely showing through the grass; the name has kept the number by which the people of the parish knew them. The moor took its name from the row. Jones called it ‘Rhôs saith maen, or Seven-stone common’, Lewis ‘Rhôs-saith-maen, or “the Seven Stone Common”’, Lloyd the ‘“Wet Place of the Seven Stones”’ and Evans ‘the meadow of the seven stones’.[[cite:" + _SM + "," + _JR + "," + _LW + "," + _LL + "," + _EP + "]]",
     "Cymraeg plaen yw’r enw: saith maen. Mae Cadw yn cyfrif wyth yn y rhes heddiw, ac un ohonynt prin yn dangos drwy’r glaswellt; mae’r enw wedi cadw’r rhif yr adwaenai pobl y plwyf hwy wrtho. Cafodd y rhos ei henw gan y rhes. Galwodd Jones hi yn ‘Rhôs saith maen’, sef Comin y saith maen, Lewis yn ‘Rhôs-saith-maen’, sef Comin y Saith Maen, Lloyd yn Lle Gwlyb y Saith Maen ac Evans yn ddôl y saith maen.[[cite:" + _SM + "," + _JR + "," + _LW + "," + _LL + "," + _EP + "]]"),
    ("The common lies on a parish line. Jones and Lewis both wrote that it was partly in Llanwrthwl and partly in Llanafan; Lloyd and Evans placed it in Llanwrthwl. Cadw records the row under Llanafanfawr.[[cite:" + _JR + "," + _LW + "," + _LL + "," + _EP + "," + _SM + "]]",
     "Mae’r comin ar ffin plwyf. Ysgrifennodd Jones a Lewis fod rhan ohono yn Llanwrthwl a rhan yn Llanafan; rhoddodd Lloyd ac Evans ef yn Llanwrthwl. Mae Cadw yn cofnodi’r rhes dan Lanafan Fawr.[[cite:" + _JR + "," + _LW + "," + _LL + "," + _EP + "," + _SM + "]]"),

    ("## What the Old Writers Said of Rhos Saith Maen",
     "## Beth a Ddywedodd yr Hen Awduron am Ros Saith Maen"),
    ("Jones described the stones as they were seen from the road. ‘On the road from Llandovery and Llangamarch to Rhayader,’ he wrote, ‘are seen stones placed irregularly in the ground, which have given a common, partly in this parish and partly in Llanafan, the name of Rhôs saith maen’. He did not claim to know who raised them: ‘whether they are sepulchral, military or druidical remains, is not known’.[[cite:" + _JR + "]]",
     "Disgrifiodd Jones y meini fel y gwelid hwy o’r ffordd. Ar y ffordd o Lanymddyfri a Llangamarch i Raeadr Gwy, meddai, gwelir meini wedi’u gosod yn afreolaidd yn y ddaear, sydd wedi rhoi i gomin, rhan ohono yn y plwyf hwn a rhan yn Llanafan, yr enw Rhôs saith maen. Ni honnodd wybod pwy a’u cododd: ni wyddys, yn ei eiriau ef, ai claddu, rhyfel neu dderwyddon a’u gosododd yno.[[cite:" + _JR + "]]"),
    ("He found a clue in a second name near by. ‘From the name of Rhos y beddau, the common of the graves, not far from hence, nearer to the river Wye,’ Jones went on, ‘it should seem they commemorate a battle, most likely that of Llechryd and the slaughter in the flight of Riryd and Cadwgan.’ That was his reading of the two names together.[[cite:" + _JR + "]]",
     "Cafodd awgrym mewn ail enw gerllaw. O enw Rhos y beddau, comin y beddau, heb fod ymhell, yn nes at afon Gwy, aeth Jones yn ei flaen, ymddengys eu bod yn coffáu brwydr, brwydr Llechryd yn fwyaf tebyg a’r lladdfa wrth i Ririd a Chadwgan ffoi. Dyna oedd ei ddehongliad ef o’r ddau enw gyda’i gilydd.[[cite:" + _JR + "]]"),
    ("Lewis followed him closely in 1834. On Rhôs-saith-maen, he wrote, ‘are some stones very irregularly placed ; but whether they are military, sepulchral, or Druidical remains, cannot be precisely determined.’ The name of Rhôs y beddau, he added, ‘would appear to commemorate some great battle, probably that of Llechrhŷd.’[[cite:" + _LW + "]]",
     "Dilynodd Lewis ef yn agos yn 1834. Ar Ros saith maen, meddai, mae rhai meini wedi’u gosod yn afreolaidd iawn, ond ni ellir dweud yn fanwl ai olion rhyfel, claddu neu dderwyddon ydynt. Mae enw Rhos y beddau, ychwanegodd, fel petai’n coffáu rhyw frwydr fawr, brwydr Llechryd yn ôl pob tebyg.[[cite:" + _LW + "]]"),
    ("Evans, in 1912, wrote that on Rhos Saith Maen ‘are some stones irregularly placed, sometimes designated a stone circle’. Cadw’s survey sets the record straight in its own measured words: eight stones in a straight line, 7 metres long, east and west.[[cite:" + _EP + "," + _SM + "]]",
     "Ysgrifennodd Evans yn 1912 fod rhai meini ar Ros Saith Maen wedi’u gosod yn afreolaidd, ac yn cael eu galw weithiau yn gylch cerrig. Mae arolwg Cadw yn rhoi’r cofnod yn ei eiriau mesuredig ei hun: wyth maen mewn llinell syth, 7 metr o hyd, o’r dwyrain i’r gorllewin.[[cite:" + _EP + "," + _SM + "]]"),
    ("Edward Anwyl, writing on the early settlers of Brecon for the Cambrian Archaeological Association in 1903, counted the row among the oldest marks of people on the Breconshire side of the Wye. He named the cairns on Carn Gafallt, ‘and also … the “carnau,” and the monument called “Saith maen,” on “Y Gamrhiw” and “Y Drum ddu.”’ Drum Ddu is the hill on whose south-west flank the Hafen stones stand.[[cite:" + _AN + "," + _HF + "]]",
     "Cyfrifodd Edward Anwyl, a ysgrifennodd ar ymsefydlwyr cynnar Brycheiniog i Gymdeithas Hynafiaethau Cymru yn 1903, y rhes ymhlith olion hynaf pobl ar ochr Brycheiniog i afon Gwy. Enwodd y carneddau ar Garn Gafallt, a hefyd, yn ei eiriau ef, y carnau, a’r heneb a elwir Saith maen, ar y Gamrhiw a’r Drum Ddu. Drum Ddu yw’r bryn y saif meini Hafen ar ei lethr de-orllewinol.[[cite:" + _AN + "," + _HF + "]]"),

    ("## The Old Road by the Seven Stones",
     "## Yr Hen Ffordd heibio i’r Saith Maen"),
    ("The row was known far beyond the parish because a road passed it. John Lloyd, writing in 1903 of the old maps of Breconshire, set out the oldest of them: Christopher Saxton’s, ‘made from actual survey in 1578’, John Speed’s, ‘published in 1608’, and John Blaeu’s of Amsterdam, ‘published in 1662’.[[cite:" + _LL + "]]",
     "Roedd y rhes yn adnabyddus ymhell y tu hwnt i’r plwyf am fod ffordd yn mynd heibio iddi. Rhestrodd John Lloyd, a ysgrifennodd yn 1903 am hen fapiau Brycheiniog, yr hynaf ohonynt: map Christopher Saxton, a wnaed o arolwg go iawn yn 1578, map John Speed, a gyhoeddwyd yn 1608, a map John Blaeu o Amsterdam, a gyhoeddwyd yn 1662.[[cite:" + _LL + "]]"),
    ("‘In the parish of Llanwrthwl,’ Lloyd wrote, ‘there is the well-known rhos saith maen, “Wet Place of the Seven Stones,” and all the maps give the name, Jones further drawing little figures of conical stones to represent the Seven.’ So the Seven Stones were marked on the maps of Wales from the reign of Elizabeth onwards, and Theophilus Jones drew them on his own map of the county.[[cite:" + _LL + "]]",
     "Ym mhlwyf Llanwrthwl, ysgrifennodd Lloyd, mae’r rhos saith maen adnabyddus, Lle Gwlyb y Saith Maen, ac mae’r enw ar y mapiau i gyd, a Jones yn tynnu lluniau bach o feini pigfain i gynrychioli’r Saith. Felly roedd y Saith Maen wedi’u nodi ar fapiau Cymru o deyrnasiad Elisabeth ymlaen, a thynnodd Theophilus Jones hwy ar ei fap ei hun o’r sir.[[cite:" + _LL + "]]"),
    ("The old maps showed more than the name. ‘It is only the old maps’, Lloyd went on, ‘that show the important road that led in olden time from Rhayader by the Seven Stones past Llanafan Fawr Church and Aberanell to the well known large upright stone landmark on Maesy-gwaelog Farm near Llanwrtyd.’ To him, ‘The Seven Stones and this one stone seem to have served as finger posts.’[[cite:" + _LL + "]]",
     "Dangosai’r hen fapiau fwy na’r enw. Dim ond yr hen fapiau, aeth Lloyd yn ei flaen, sy’n dangos y ffordd bwysig a arweiniai gynt o Raeadr Gwy heibio i’r Saith Maen, heibio i eglwys Llanafan Fawr ac Aberanell, at y maen unionsyth mawr adnabyddus sy’n nod tir ar fferm Maes-y-gwaelog ger Llanwrtyd. Iddo ef, ymddengys fod y Saith Maen a’r maen unigol hwn wedi gwasanaethu fel mynegbyst.[[cite:" + _LL + "]]"),
    ("The same maps keep a lost name. ‘On the same important main road’, Lloyd noted, ‘the old maps give a place with the curious name of Tulwr Milog, near the Seven Stones, but no such name appears in Jones … or on the modern ordnance sheet.’ Jones, for his part, knew the road as the way from Llandovery and Llangamarch to Rhayader.[[cite:" + _LL + "," + _JR + "]]",
     "Mae’r un mapiau’n cadw enw coll. Ar yr un briffordd bwysig, nododd Lloyd, mae’r hen fapiau’n rhoi lle â’r enw rhyfedd Tulwr Milog, ger y Saith Maen, ond nid yw’r enw yn Jones nac ar fap yr Ordnans heddiw. I Jones, o’i ran ef, y ffordd o Lanymddyfri a Llangamarch i Raeadr Gwy oedd hi.[[cite:" + _LL + "," + _JR + "]]"),

    ("## The Hills Around: Drygarn, Gemrhiw and Carn Gafallt",
     "## Y Bryniau o’u Cwmpas: Drygarn, Gemrhiw a Charn Gafallt"),
    ("The hills of Llanwrthwl, on the other side of the common, are crowned with cairns. Jones wrote of ‘the Drygarn or Derwydd garn, (Mount Druid or Druid’s rock)’, on whose top ‘are many Carnau or Carneddau, large heaps of stones, as there are also upon a less elevated eminence not far from hence, called Gemrhiw.’ Lewis gave the same hills in 1834, ‘especially … the height called Drygarn, or Derwydd Garn, implying “the Druid’s rock or mount”’.[[cite:" + _JR + "," + _LW + "]]",
     "Mae carneddau ar gopaon bryniau Llanwrthwl, yr ochr arall i’r comin. Ysgrifennodd Jones am y Drygarn neu Dderwydd garn (Mynydd y Derwydd neu Graig y Derwydd), ac ar ei ben, meddai, mae llawer o garnau neu garneddau, tomenni mawr o gerrig, fel sydd hefyd ar fryncyn is heb fod ymhell, a elwir Gemrhiw. Rhoddodd Lewis yr un bryniau yn 1834, yn enwedig y copa a elwir Drygarn, neu Dderwydd Garn, sef, yn ei eiriau ef, craig neu fynydd y derwydd.[[cite:" + _JR + "," + _LW + "]]"),
    ("Anwyl named one more height in the same parish of Llanwrthwl: ‘the mountain now called “Carn Gafallt” (the “Carn Cabal” of Nennius)’. The name remembers Arthur. In the Marvels of Britain in the Historia Brittonum, Cafall, Arthur’s hound, left the print of his foot on a stone in the hunting of the boar Troit, and Arthur made a cairn with that stone on top, ‘and it is called Carn Cabal’.[[cite:" + _AN + "," + _WT + "]]",
     "Enwodd Anwyl un copa arall yn yr un plwyf, Llanwrthwl: y mynydd a elwir bellach yn Garn Gafallt (Carn Cabal Nennius). Mae’r enw’n cofio Arthur. Yn Rhyfeddodau Prydain yn yr Historia Brittonum, gadawodd Cafall, ci Arthur, ôl ei droed ar garreg wrth hela’r twrch Troit, a gwnaeth Arthur garnedd â’r garreg honno ar ei phen, a’i henw yw Carn Cafall.[[cite:" + _AN + "," + _WT + "]]"),

    ("## The Pair on Hafen",
     "## Y Pâr ar Hafen"),
    ("East-south-east of Saith Maen, 0.9 miles away, a second monument stands on high ground. Cadw records it as a stone alignment on the summit of the ridge of Hafen, on the south-west flanks of Drum Ddu. It is made of two standing stones and a small burial cairn, set from north-east to south-west along the ridge of the summit.[[cite:" + _HF + "]]",
     "I’r dwyrain-de-ddwyrain o Saith Maen, 0.9 milltir i ffwrdd, saif ail heneb ar dir uchel. Mae Cadw yn ei chofnodi fel rhes o feini ar gopa cefnen Hafen, ar lethrau de-orllewinol Drum Ddu. Mae’n cynnwys dau faen hir a charnedd gladdu fach, wedi’u gosod o’r gogledd-ddwyrain i’r de-orllewin ar hyd cefn y copa.[[cite:" + _HF + "]]"),
    ("The two stones are close in size, each 0.9 metres high, 0.7 metres wide and 0.3 metres thick, and they stand 17.5 metres apart. The south-western stone leans towards the north-west, and the north-eastern stone towards the south-west. The cairn lies 45 metres to the north-east, 4.5 metres across and 0.2 metres high.[[cite:" + _HF + "]]",
     "Mae’r ddau faen yn debyg eu maint, pob un yn 0.9 metr o uchder, 0.7 metr o led a 0.3 metr o drwch, ac maent yn sefyll 17.5 metr ar wahân. Mae’r maen de-orllewinol yn gwyro tua’r gogledd-orllewin, a’r maen gogledd-ddwyreiniol tua’r de-orllewin. Mae’r garnedd 45 metr i’r gogledd-ddwyrain, 4.5 metr ar draws a 0.2 metr o uchder.[[cite:" + _HF + "]]"),
    ("So within a mile of each other on these hills stand a row of eight small stones and a line of two stones with a burial cairn, each set out in a straight line by its builders.[[cite:" + _SM + "," + _HF + "]]",
     "Felly o fewn milltir i’w gilydd ar y bryniau hyn saif rhes o wyth maen bach a llinell o ddau faen â charnedd gladdu, pob un wedi’i gosod mewn llinell syth gan ei hadeiladwyr.[[cite:" + _SM + "," + _HF + "]]"),

    ("## The Stone by Capel Rhos",
     "## Y Maen ger Capel Rhos"),
    ("Due south of Saith Maen, 2.8 miles away and 2.5 miles south-south-west of Hafen, stands the stone that Cadw names from Capel Rhos. It is a single standing stone, probably of the Bronze Age, 2 metres high, 1.25 metres wide and 0.8 metres thick, with one packing stone showing at its base.[[cite:" + _CR + "]]",
     "I’r de yn union o Saith Maen, 2.8 milltir i ffwrdd a 2.5 milltir i’r de-dde-orllewin o Hafen, saif y maen y mae Cadw yn ei enwi ar ôl Capel Rhos. Maen hir unigol ydyw, o’r Oes Efydd yn ôl pob tebyg, 2 fetr o uchder, 1.25 metr o led a 0.8 metr o drwch, ac un maen pacio i’w weld wrth ei fôn.[[cite:" + _CR + "]]"),
    ("Two more stones lie on the ground 3 metres to its west. Cadw notes that they have led to suggestions that the site could be the remains of a largely destroyed stone circle or alignment. The record goes no further, and neither do I.[[cite:" + _CR + "]]",
     "Mae dau faen arall yn gorwedd ar y ddaear 3 metr i’r gorllewin ohono. Mae Cadw yn nodi iddynt arwain at awgrym y gall y safle fod yn weddillion cylch cerrig neu res o feini a ddinistriwyd i raddau helaeth. Nid yw’r cofnod yn mynd ymhellach, ac nid af innau chwaith.[[cite:" + _CR + "]]"),

    ("## Saint Afan’s Stone at Dol-y-felin",
     "## Maen Afan Sant yn Nol-y-felin"),
    ("The tallest of the five stands 1.8 miles east-south-east of the Capel Rhos stone, near the farm of Dol-y-felin. Cadw records a large upright stone, triangular in plan, 1.3 metres on its north face, 1.2 metres wide on its south-east face and 1.7 metres wide on its west face, standing 2.45 metres high. Its top leans to the west, and there are packing stones, or clearance stones, round its base.[[cite:" + _DF + "]]",
     "Saif y talaf o’r pump 1.8 milltir i’r dwyrain-de-ddwyrain o faen Capel Rhos, ger fferm Dol-y-felin. Mae Cadw yn cofnodi maen mawr unionsyth, trionglog ei gynllun, 1.3 metr ar ei wyneb gogleddol, 1.2 metr o led ar ei wyneb de-ddwyreiniol ac 1.7 metr o led ar ei wyneb gorllewinol, yn sefyll 2.45 metr o uchder. Mae ei ben yn gwyro tua’r gorllewin, ac mae cerrig pacio, neu gerrig clirio, o gwmpas ei fôn.[[cite:" + _DF + "]]"),
    ("This is the stone of the parish saint. Evans, in 1912, wrote: ‘In a field on a farm (Dolfelin) stands an ancient monolith believed to mark the site of the grave of a bishop slain by the Danes, and near this runs a stream known as “Nant yr Esgob.”’ The bishop’s stream keeps his title in Cymraeg beside his stone.[[cite:" + _EP + "]] A century before him, Theophilus Jones told the same tradition: Afan, the bishop to whom the church is dedicated, was murdered by the Danes ‘in a meadow on the Whefri side, not far below the vicarage house, where a maen hir of about six feet high was placed and still continues to preserve the memory of that flagitious deed.’[[cite:" + _JA + "]]",
     "Dyma faen sant y plwyf. Yn ôl Evans yn 1912, mewn cae ar fferm (Dolfelin) saif maen hir hynafol y credir ei fod yn nodi bedd esgob a laddwyd gan y Daniaid, a gerllaw rhed nant a elwir Nant yr Esgob. Mae nant yr esgob yn cadw ei deitl yn Gymraeg wrth ymyl ei faen.[[cite:" + _EP + "]] Ganrif o’i flaen, adroddodd Theophilus Jones yr un traddodiad: i Afan, yr esgob y cysegrwyd yr eglwys iddo, gael ei lofruddio gan y Daniaid mewn dôl ar lan y Chwefri, heb fod ymhell islaw tŷ’r ficer, lle gosodwyd, yn ei eiriau ef, maen hir tua chwe throedfedd o uchder sy’n dal i gadw cof y weithred ysgeler honno.[[cite:" + _JA + "]]"),
    ("Jones found the saint in the name of the vicarage too: ‘The vicarage house is called Persant, corruptly for Berth y Sanct, the saint’s hedge, or the hedge near which the saint was murdered. It is thus written in an old deed.’ Persant stands on the Chwefri, ‘about a quarter of a mile below the church’.[[cite:" + _JP + "]]",
     "Cafodd Jones y sant yn enw tŷ’r ficer hefyd: gelwir y tŷ yn Persant, meddai, llygriad o Berth y Sanct, perth y sant, neu’r berth y llofruddiwyd y sant gerllaw iddi, ac felly yr ysgrifennwyd ef mewn hen weithred. Saif Persant ar y Chwefri, tua chwarter milltir islaw’r eglwys.[[cite:" + _JP + "]]"),
    ("Lewis also wrote in 1834 that ‘At a small distance from the church is a Maen Hir, or upright stone, supposed to be of Druidical erection’, without naming the place. Cadw dates the Dol-y-felin stone probably to the Bronze Age, so it was already ancient when the parish gave it to its saint. The church, the saint’s tomb and the story of Afan are told in full on the long read on Llanafan Fawr.[[cite:" + _LA + "," + _DF + "]]",
     "Ysgrifennodd Lewis hefyd yn 1834 fod maen hir, neu garreg unionsyth, heb fod ymhell o’r eglwys, y tybir ei bod o godiad y derwyddon, heb enwi’r lle. Mae Cadw yn dyddio maen Dol-y-felin i’r Oes Efydd yn ôl pob tebyg, felly roedd eisoes yn hynafol pan roddodd y plwyf ef i’w sant. Adroddir hanes yr eglwys, bedd y sant a stori Afan yn llawn yn yr erthygl hir ar Lanafan Fawr.[[cite:" + _LA + "," + _DF + "]]"),

    ("## The Pen-y-bont Stone by the Wye",
     "## Maen Pen-y-bont wrth Afon Gwy"),
    ("The fifth stone stands 2.9 miles north-east of Dol-y-felin, on the Breconshire side of the Wye near Newbridge-on-Wye. It is irregular in form, 1.2 metres by 0.7 metres at its base and 1.75 metres high, with a flat top. It stands within a hollow 3.5 metres across and is surrounded by packing stones.[[cite:" + _PB + "]]",
     "Saif y pumed maen 2.9 milltir i’r gogledd-ddwyrain o Ddol-y-felin, ar ochr Brycheiniog i afon Gwy ger y Bontnewydd ar Wy. Mae’n afreolaidd ei ffurf, 1.2 metr wrth 0.7 metr wrth ei fôn ac 1.75 metr o uchder, â phen gwastad. Saif mewn pant 3.5 metr ar draws, a cherrig pacio o’i gwmpas.[[cite:" + _PB + "]]"),
    ("Across the river, Lewis described Llanyre, or ‘LLANHIR (LLAN-HIR)’, as a parish of Radnorshire ‘situated between the rivers Wye and Ithon, by the former of which it is bounded on the west, and by the latter on the east’, with chapels for Baptists and Wesleyan Methodists ‘at Newbridge, on the border of the parish.’[[cite:" + _LY + "]]",
     "Dros yr afon, disgrifiodd Lewis Lanllŷr, neu Lanhir, fel plwyf yn sir Faesyfed rhwng afonydd Gwy ac Ieithon, â’r gyntaf yn ffin iddo ar y gorllewin a’r ail ar y dwyrain, ac addoldai i’r Bedyddwyr a’r Methodistiaid Wesleaidd yn y Bontnewydd, ar ffin y plwyf.[[cite:" + _LY + "]]"),
    ("The river divided two counties but not the people. The notes of the 1909 edition of Jones record that ‘The hamlet of Llysdinam and the village of Newbridge on Wye were in the year 1882 created an ecclesiastical parish, carved out of Llanafan fawr in Brecknock, and Llanyre in the county of Radnor’, and that ‘Newbridge and Llysdinam are connected by a bridge over the Wye.’ Evans called Newbridge ‘a parish partly in Radnorshire and partly in Breconshire’.[[cite:" + _JN + "," + _EP + "]]",
     "Rhannai’r afon ddwy sir ond nid y bobl. Mae nodiadau argraffiad 1909 o Jones yn cofnodi i bentrefan Llys-dinam a phentref y Bontnewydd ar Wy gael eu gwneud yn blwyf eglwysig yn 1882, wedi’i dorri allan o Lanafan Fawr ym Mrycheiniog a Llanllŷr yn sir Faesyfed, a bod pont dros afon Gwy yn cysylltu’r Bontnewydd a Llys-dinam. Galwodd Evans y Bontnewydd yn blwyf rhan yn sir Faesyfed a rhan ym Mrycheiniog.[[cite:" + _JN + "," + _EP + "]]"),

    ("## Among the Stones of Buellt and Radnorshire",
     "## Ymhlith Meini Buellt a Maesyfed"),
    ("Anwyl knew the single stones of this country too. ‘Near Llanafan Fawr’, he wrote, ‘there are two “standing stones,” and one near the church of Llanfihangel Bryn Pabuan, while there is also a stone called Maen Cam north-west of Cefn Bran.’ Evans added that ‘Traces of the hut-sites of prehistoric people have been noted in the neighbourhood of Builth’ and that ‘There are circles near Builth’.[[cite:" + _AN + "," + _EA + "]]",
     "Adwaenai Anwyl feini unigol y wlad hon hefyd. Ger Llanafan Fawr, meddai, mae dau faen hir, ac un ger eglwys Llanfihangel Bryn Pabuan, ac mae hefyd faen a elwir Maen Cam i’r gogledd-orllewin o Gefn Brân. Ychwanegodd Evans fod olion safleoedd cytiau pobl gynhanesyddol wedi’u nodi yng nghyffiniau Llanfair-ym-Muallt, a bod cylchoedd ger Llanfair-ym-Muallt.[[cite:" + _AN + "," + _EA + "]]"),
    ("Those circles and many more stones of the same age are told on their own pages. The page of the standing stones of Llandrindod, Glascwm and Radnor Forest is pinned 7.6 miles east of Saith Maen, and the Pen-y-bont stone is 3.5 miles south-west of Llandrindod Wells. The stone circles of Radnorshire and Builth lie 13.1 miles east-south-east of the row. North of it, 6.0 miles away, Maen Serth is told with the stone rows of Rhayader.[[cite:" + _SM + "," + _PB + "]]",
     "Adroddir y cylchoedd hynny a llawer mwy o feini o’r un oes ar eu tudalennau eu hunain. Mae meini hirion Llandrindod, Glasgwm a Fforest Clud yn dechrau 7.6 milltir i’r dwyrain o Saith Maen, ac mae maen Pen-y-bont 3.5 milltir i’r de-orllewin o Landrindod. Mae cylchoedd cerrig Maesyfed a Buellt 13.1 milltir i’r dwyrain-de-ddwyrain o’r rhes. I’r gogledd ohoni, 6.0 milltir i ffwrdd, adroddir Maen Serth gyda rhesi meini Rhaeadr Gwy.[[cite:" + _SM + "," + _PB + "]]"),
    ("Builth Wells is 8.1 miles south-east of the row, and Builth Castle 8.2 miles from Saith Maen. The Dol-y-felin stone is 4.7 miles from Builth Wells, the nearest of the five to the town after Pen-y-bont.[[cite:" + _SM + "," + _DF + "," + _PB + "]]",
     "Mae Llanfair-ym-Muallt 8.1 milltir i’r de-ddwyrain o’r rhes, a Chastell Llanfair-ym-Muallt 8.2 milltir o Saith Maen. Mae maen Dol-y-felin 4.7 milltir o Lanfair-ym-Muallt, y nesaf o’r pump at y dref ar ôl Pen-y-bont.[[cite:" + _SM + "," + _DF + "," + _PB + "]]"),

    ("## The Stones That Remain",
     "## Y Meini Sy’n Aros"),
    ("Five monuments make up this page: the row of Saith Maen, eight small stones in a line 7 metres long, dug in 1977; the two leaning stones and small cairn on the ridge of Hafen; the stone by Capel Rhos with two more lying at its side; the great three-cornered stone of Dol-y-felin, 2.45 metres high; and the flat-topped stone of Pen-y-bont in its hollow by the Wye. Cadw dates the stones probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _ALL + "]]",
     "Pum heneb sydd ar y dudalen hon: rhes Saith Maen, wyth maen bach mewn llinell 7 metr o hyd, a gloddiwyd yn 1977; y ddau faen gwyrgam a’r garnedd fach ar gefnen Hafen; maen Capel Rhos a dau arall yn gorwedd wrth ei ochr; maen mawr tair cornel Dol-y-felin, 2.45 metr o uchder; a maen pen-gwastad Pen-y-bont yn ei bant wrth afon Gwy. Mae Cadw yn dyddio’r meini i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _ALL + "]]"),
    ("Round them the Cymry of Buellt gave the land names of their own. The Seven Stones gave their name to a moor and stood beside a road drawn on the maps of 1578, 1608 and 1662; the tallest stone became the stone of Saint Afan, beside the bishop’s stream and the saint’s hedge; Carn Gafallt in Llanwrthwl remembers Arthur’s hound. The stones were raised long before any of these names, by the people of the Bronze Age who first set them in this ground, and they remain on the hills and in the fields of Llanafanfawr.[[cite:" + _LL + "," + _JA + "," + _JP + "," + _EP + "," + _AN + "," + _WT + "," + _ALL + "]]",
     "O’u cwmpas rhoddodd Cymry Buellt eu henwau eu hunain i’r tir. Rhoddodd y Saith Maen eu henw i ros, a safent wrth ffordd a dynnwyd ar fapiau 1578, 1608 a 1662; daeth y maen talaf yn faen Afan Sant, wrth nant yr esgob a pherth y sant; mae Carn Gafallt yn Llanwrthwl yn cofio ci Arthur. Codwyd y meini ymhell cyn yr un o’r enwau hyn, gan bobl yr Oes Efydd a’u gosododd gyntaf yn y tir hwn, ac maent yn aros ar fryniau ac yng nghaeau Llanafan Fawr.[[cite:" + _LL + "," + _JA + "," + _JP + "," + _EP + "," + _AN + "," + _WT + "," + _ALL + "]]"),

    ("-> story-llanafan-fawr.html | Llanafan Fawr",
     "-> story-llanafan-fawr.html | Llanafan Fawr"),
    ("-> place-saith-maen-and-the-dorwen-stone-of-the-upper-tawe.html | Saith Maen and the Dorwen Stone of the Upper Tawe",
     "-> place-saith-maen-and-the-dorwen-stone-of-the-upper-tawe.html | Saith Maen a Maen Dorwen ym Mlaen Tawe"),
    ("-> person-afan-buellt.html | Saint Afan Buellt",
     "-> person-afan-buellt.html | Afan Buellt Sant"),
    ("-> place-cantref-buellt.html | The Cantref of Buellt",
     "-> place-cantref-buellt.html | Cantref Buellt"),
    ("-> town-builth-wells.html | Builth Wells",
     "-> town-builth-wells.html | Llanfair-ym-Muallt"),
    ("-> place-builth-castle.html | Builth Castle",
     "-> place-builth-castle.html | Castell Llanfair-ym-Muallt"),
    ("-> town-rhayader.html | Rhayader",
     "-> town-rhayader.html | Rhaeadr Gwy"),
    ("-> place-rhayader-castle.html | Rhayader Castle",
     "-> place-rhayader-castle.html | Castell Rhaeadr Gwy"),
    ("-> town-llandrindod-wells.html | Llandrindod Wells",
     "-> town-llandrindod-wells.html | Llandrindod"),
    ("-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth and the Stone Rows of Rhayader",
     "-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth a Rhesi Meini Rhaeadr Gwy"),
    ("-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Standing Stones of Llandrindod, Glascwm and Radnor Forest",
     "-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Meini Hirion Llandrindod, Glasgwm a Fforest Clud"),
    ("-> place-stone-circles-of-radnor-and-builth.html | The Stone Circles of Radnorshire and Builth",
     "-> place-stone-circles-of-radnor-and-builth.html | Cylchoedd Cerrig Maesyfed a Buellt"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("saith-maen-and-the-standing-stones-of-llanafanfawr", "Saith Maen and the Standing Stones of Llanafanfawr", "Saith Maen a Meini Hirion Llanafan Fawr", "ancient", 52.23100, -3.53980,
     "Bronze Age", "stone", "",
     "Five scheduled monuments of Llanafanfawr in Buellt, west of the Wye: the Saith Maen stone row dug in 1977, the Hafen pair with its small cairn, and the single stones of Capel Rhos, Dol-y-felin (Saint Afan’s stone) and Pen-y-bont.",
     "Pum heneb gofrestredig yn Llanafan Fawr ym Muellt, i’r gorllewin o afon Gwy: rhes Saith Maen a gloddiwyd yn 1977, pâr Hafen a’i garnedd fach, a meini unigol Capel Rhos, Dol-y-felin (maen Afan Sant) a Phen-y-bont."),
]

PHOTOS = {
 'saith-maen-and-the-standing-stones-of-llanafanfawr': ('Capel Rhos prehistoric stone row - geograph.org.uk - 6413451.jpg', 'The standing stone north-east of Capel Rhos, with fallen stones beside it', 'Y maen hir i’r gogledd-ddwyrain o Gapel Rhos, gyda meini syrthiedig wrth ei ochr', 'Sandy Gerrard, CC BY-SA 2.0'),
}
