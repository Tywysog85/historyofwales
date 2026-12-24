"""The fuller place pages, monuments of Wales, batch 33, part 71 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing-stone monuments of the valley of the
Gwendraeth Fach between Llangyndeyrn and Kidwelly, Carmarthenshire: Clos-Teg Standing Stones, Llangyndeyrn (CM123),
Gwempa Standing Stone, Llangyndeyrn (CM316), Pen Celli Standing Stone, Llangyndeyrn (CM122), and Pen-Lan-Uchaf
Standing Stone, Kidwelly (CM197). Page id "standing-stones-of-llangyndeyrn-and-kidwelly", pinned at Pen Celli.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night33.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud) and printed accounts read on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales
(London, 1834), vol. 1, 'Caermarthenshire' (the limestone and the marble), 'Glyn', 'Gorycoed', 'Gwempa', 'Kidwelly'
and 'Kilcarw', and vol. 2, 'Llan' (in Llangendeirn), 'Llanvihangel Aberbythic' (Golden Grove) and 'Velindre';
Edward Anwyl, 'The Early Settlers of Carmarthen', Archaeologia Cambrensis, 6th series, vol. 7 (1907), pp. 363-364
(Cedweli, the deanery of Kidwelly) and p. 384 (the barrow by Allt Cynedda called Banc Benisel); D. Daven Jones,
A History of Kidwelly (Carmarthen, 1908), pp. 6-7 and 43-44 (Y Maenllwyd Mawr).
Mynydd Llangyndeyrn, its tombs, its cairns, its ridge standing stone, the Halfway House stone, the Llechdwnni stones,
the saint and the parish already have their own page (place-stones-of-mynydd-llangyndeyrn.html,
src/place_long_monuments_08.py): they are linked, not retold.
Reused keys: m08-mow1961, m08-cadw-myn, m08-cadw-halfway, m08-cadw-llech (Mynydd Llangyndeyrn page); cb22-cadw-bettws
(Banc y Betws page); pl-cadw-kidwelly (Kidwelly Castle); m09-gpc-celli, m18-gpc-pen, m18-gpc-llwyd, m18-gpc-mawr,
m16-gpc-maen, m24-gpc-carw (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date, and Gwempa keeps its own range (Early Bronze Age, c. 2300-1200 BC);
Cadw's "religious or ceremonial" line is used only for Pen-lan-uchaf, whose record has it; packing stones only where
Cadw says "may represent". Cadw's feet and inches are given as given, with metres beside them. No stone is placed in a
hamlet that no source puts it in: Lewis's Gwempa and Velindre are told as his hamlets. Jones's Maenllwyd Mawr is told as
his account, his guesses as his; no stone of it was left in his day. Anwyl's Allt Cynedda barrow is told as he gave
it from the Archaeologia Cambrensis of 1851. Lewis's Llangendeirn entry is not quoted (see file 08).
Distances from lat/lon (Cadw: Pen Celli 51.80103,-4.26470; Clos-teg 51.81267,-4.24124; Gwempa 51.77715,-4.25525;
Pen-lan-uchaf 51.75117,-4.30171; list.md: Mynydd Llangyndeyrn tombs 51.79776,-4.19771, round cairns 51.79750,-4.19830,
Halfway House stone 51.78606,-4.24561, Llechdwnni stones 51.76797,-4.27352; site lists: Banc y Betws 51.81645,-4.23791,
Kidwelly Castle 51.740,-4.308, Carmarthen Castle 51.856,-4.30569): Pen Celli to Clos-teg 1.3 miles NE; to Gwempa 1.7
miles SSE; to Pen-lan-uchaf 3.8 miles SSW; to the Halfway House stone 1.3 miles SE; to the tombs 2.9 miles E; to
Carmarthen Castle 4.2 miles NNW; Clos-teg to Banc y Betws 0.3 miles NNE; to the tombs 2.1 miles ESE; to Pen-lan-uchaf
5.0 miles SSW; Gwempa to the Halfway House stone 0.7 miles NE; to the Llechdwnni stones 1.0 miles SW; to Pen-lan-uchaf
2.7 miles SW; Pen-lan-uchaf to Kidwelly Castle 0.8 miles SSW; to the Llechdwnni stones 1.7 miles NE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m71-. No Wikipedia.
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
_LU1 = _IA + "topographicaldic11lewi"
_LU2 = _IA + "topographicaldic12lewi"
_ANBY = ("Edward Anwyl (scan on the Internet Archive)", "Edward Anwyl (sgan ar yr Internet Archive)")
_ANT = "Edward Anwyl, ‘The Early Settlers of Carmarthen’, Archaeologia Cambrensis, 6th series, vol. 7 (1907)"
_ANU = _IA + "archaeologiacam46assogoog"
_JNBY = ("D. Daven Jones (scan on the Internet Archive)", "D. Daven Jones (sgan ar yr Internet Archive)")
_JNT = "D. Daven Jones, A History of Kidwelly (Carmarthen, 1908)"
_JNU = _IA + "historyofkidwell00jone"

_PC = "m71-cadw-pencelli"
_CT = "m71-cadw-closteg"
_GW = "m71-cadw-gwempa"
_PL = "m71-cadw-penlan"
_CRN = "m71-cadw-cairns"
_LGW = "m71-lewis-gwempa"
_LVE = "m71-lewis-velindre"
_LLN = "m71-lewis-llan"
_LKC = "m71-lewis-kilcarw"
_LGC = "m71-lewis-gorycoed"
_LGY = "m71-lewis-glyn"
_LCM = "m71-lewis-marble"
_LGG = "m71-lewis-goldengrove"
_LKD = "m71-lewis-kidwelly"
_ANC = "m71-anwyl-cedweli"
_ANB = "m71-anwyl-benisel"
_JNM = "m71-jones-maenllwyd"
_JNL = "m71-jones-llanfihangel"
_MOW = "m08-mow1961"
_MYN = "m08-cadw-myn"
_HW = "m08-cadw-halfway"
_LLE = "m08-cadw-llech"
_BB = "cb22-cadw-bettws"
_KC = "pl-cadw-kidwelly"
_CEL = "m09-gpc-celli"
_PEN = "m18-gpc-pen"
_LWY = "m18-gpc-llwyd"
_MAW = "m18-gpc-mawr"
_MAEN = "m16-gpc-maen"
_CARW = "m24-gpc-carw"
_ALL = _CT + "," + _GW + "," + _PC + "," + _PL


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_PC] = src(
    "Cadw: CM122", "Cadw: CM122", "Pen Celli Standing Stone, Llangyndeyrn, scheduled monument CM122", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone measures 11 ft high by 4 ft broad by 4 ft thick.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 11 troedfedd o uchder, 4 troedfedd o led a 4 troedfedd o drwch.",
    url=_AM + "130916-pen-celli-standing-stone-llangyndeyrn")
CITES[_CT] = src(
    "Cadw: CM123", "Cadw: CM123", "Clos-Teg Standing Stones, Llangyndeyrn, scheduled monument CM123", *_CADW,
    "Cadw’s description: the remains of two standing stones, which probably date to the Bronze Age (c. 2300–800 BC). The south-western stone measures 6 ft high by 3 ft 6 in by 4 ft, and the north-western stone measures 5 ft high by 3 ft 6 in by 4 ft 6 in and stands in a hedge.",
    "Disgrifiad Cadw: gweddillion dau faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen de-orllewinol yn 6 troedfedd o uchder wrth 3 troedfedd 6 modfedd wrth 4 troedfedd, ac mae’r maen gogledd-orllewinol yn 5 troedfedd o uchder wrth 3 troedfedd 6 modfedd wrth 4 troedfedd 6 modfedd ac yn sefyll mewn clawdd.",
    url=_AM + "128984-clos-teg-standing-stones-llangyndeyrn")
CITES[_GW] = src(
    "Cadw: CM316", "Cadw: CM316", "Gwempa Standing Stone, Llangyndeyrn, scheduled monument CM316", *_CADW,
    "Cadw’s description: a standing stone, probably dating to the Early Bronze Age (c. 2300–1200 BC). It is a large, rectangular stone, standing 1.8 m in height and measuring 1.15 m in thickness and 0.8 m in width. The stone is orientated from north-west to south-east, with the larger sides facing north-east and south-west. It is situated in improved pasture on a rounded north-east-facing slope.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2300–1200 CC). Maen mawr petryal yw, 1.8 m o uchder, 1.15 m o drwch a 0.8 m o led. Mae’r maen yn gorwedd o’r gogledd-orllewin i’r de-ddwyrain, a’i ochrau mwyaf yn wynebu’r gogledd-ddwyrain a’r de-orllewin. Saif mewn porfa wedi’i gwella ar lethr crwn sy’n wynebu’r gogledd-ddwyrain.",
    url=_AM + "129862-gwempa-standing-stone-llangyndeyrn")
CITES[_PL] = src(
    "Cadw: CM197", "Cadw: CM197", "Pen-Lan-Uchaf Standing Stone, Kidwelly, scheduled monument CM197", *_CADW,
    "Cadw’s description: a large standing stone in the middle of an enclosed field of pasture on a south-east-facing slope, on a slight knoll overlooking the river Gwendraeth Fach. The earthfast stone measures c. 1.95 m tall, 1.8 m wide and 0.9 m thick and is roughly rectangular on plan; in section its sides swell gently and rise to a bluntly pointed top. It is aligned north-west to south-east. The surface is weathered and notable for its quartz content. Stones to the north and south of the base may represent packing stones. The standing stone is thought to be of religious or ceremonial significance and to date to the Bronze Age (c. 2300–800 BC).",
    "Disgrifiad Cadw: maen hir mawr yng nghanol cae porfa caeedig ar lethr sy’n wynebu’r de-ddwyrain, ar bonc fechan sy’n edrych dros afon Gwendraeth Fach. Mae’r maen, sydd â’i fôn yn y ddaear, tua 1.95 m o uchder, 1.8 m o led a 0.9 m o drwch, ac yn fras yn betryal ar gynllun; mewn trawstoriad mae ei ochrau’n chwyddo’n dyner ac yn codi i frig pŵl. Mae’n gorwedd o’r gogledd-orllewin i’r de-ddwyrain. Mae’r wyneb wedi hindreulio ac yn nodedig am ei gwarts. Gall cerrig i’r gogledd ac i’r de o’r bôn fod yn gerrig cynnal. Credir bod i’r maen arwyddocâd crefyddol neu seremonïol a’i fod yn dyddio o’r Oes Efydd (tua 2300–800 CC).",
    url=_AM + "130989-pen-lan-uchaf-standing-stone-kidwelly")
CITES[_CRN] = src(
    "Cadw: CM203", "Cadw: CM203", "Mynydd Llangyndeyrn Round Cairns, Llangyndeyrn, scheduled monument CM203", *_CADW,
    "Cadw’s description of the standing stone on the ridge, 3 m high, which was ‘excavated in 1983 and shown to be associated with a small timber structure, a two phase ring ditch and a pit of charcoal which provided a radiocarbon date of 1150 +/- 100 BC’.",
    "Disgrifiad Cadw o’r maen hir ar y grib, 3 m o uchder, a gloddiwyd yn 1983 a dangos ei fod yn gysylltiedig â strwythur pren bach, ffos gylch o ddau gyfnod a phwll o olosg a roddodd ddyddiad radiocarbon o 1150 ± 100 CC.",
    url=_AM + "130613-mynydd-llangyndeyrn-round-cairns-llangyndeyrn")
CITES[_LGW] = src(
    "Lewis, 1834, ‘Gwempa’", "Lewis, 1834, ‘Gwempa’", _LEWIS1 + ", ‘Gwempa’", *_LEWIS,
    "‘GWEMPA, a joint hamlet with Velindre, in the parish of Llangendeirn, hundred of Kidwelly, county of Carmarthen, South Wales, 5 miles (S. S. E.) from Carmarthen. … This hamlet occupies the southern portion of the parish, and is situated on the left bank of the Gwendraeth-Vechan river, which is here crossed by a bridge, on the road from Carmarthen: the valley through which the river flows contains some well-cultivated farms.’",
    "‘GWEMPA, a joint hamlet with Velindre, in the parish of Llangendeirn, hundred of Kidwelly, county of Carmarthen, South Wales, 5 miles (S. S. E.) from Carmarthen. … This hamlet occupies the southern portion of the parish, and is situated on the left bank of the Gwendraeth-Vechan river, which is here crossed by a bridge, on the road from Carmarthen: the valley through which the river flows contains some well-cultivated farms.’",
    url=_LU1)
CITES[_LVE] = src(
    "Lewis, 1834, ‘Velindre’", "Lewis, 1834, ‘Velindre’", _LEWIS2 + ", ‘Velindre’ (in Llangendeirn)", *_LEWIS,
    "‘VELINDRE, a joint hamlet with Gwempa, in the parish of Llangendeirn, hundred of Kidwelly, county of Carmarthen, South Wales, 6 miles (S. S. E.) from Carmarthen. … This hamlet is situated on the northern declivity of some elevated ground, about a mile and a quarter to the south of the parish church.’",
    "‘VELINDRE, a joint hamlet with Gwempa, in the parish of Llangendeirn, hundred of Kidwelly, county of Carmarthen, South Wales, 6 miles (S. S. E.) from Carmarthen. … This hamlet is situated on the northern declivity of some elevated ground, about a mile and a quarter to the south of the parish church.’",
    url=_LU2)
CITES[_LLN] = src(
    "Lewis, 1834, ‘Llan’", "Lewis, 1834, ‘Llan’", _LEWIS2 + ", ‘Llan’ (joint hamlet with Blaenau, in Llangendeirn)", *_LEWIS,
    "‘The hamlet takes its name from the parochial church being situated within its limits, near the right bank of the Gwendraeth Vechan river, which flows through it. The Mynydd Llangendeirn, an abrupt and irregular mountain, on which are two ancient circular earthworks, bounds it on the east.’ Its partner hamlet of Blaenau (vol. 1) formed the north-western portion of the parish, and the road from Llangendeirn to Carmarthen passed through it.",
    "‘The hamlet takes its name from the parochial church being situated within its limits, near the right bank of the Gwendraeth Vechan river, which flows through it. The Mynydd Llangendeirn, an abrupt and irregular mountain, on which are two ancient circular earthworks, bounds it on the east.’ Ffurfiai ei phentrefan partner, Blaenau (cyf. 1), ran ogledd-orllewinol y plwyf, ac âi’r ffordd o Langyndeyrn i Gaerfyrddin drwyddo.",
    url=_LU2)
CITES[_LKC] = src(
    "Lewis, 1834, ‘Kilcarw’", "Lewis, 1834, ‘Kilcarw’", _LEWIS1 + ", ‘Kilcarw (Cil-Carw)’", *_LEWIS,
    "A joint hamlet with Gorycoed, forming the south-eastern portion of the parish of Llangendeirn, ‘between the Gwendraeth Vawr and Gwendraeth Vechan rivers; and the road from Llannon to Llangendeirn passes through it. The mountain of Mynydd Llangendeirn, running parallel with the latter river, is situated here, and, from its deep indentations, gives name to the hamlet, which implies the retreat of the stag.’",
    "Pentrefan ar y cyd â Gorycoed, yn ffurfio rhan dde-ddwyreiniol plwyf Llangyndeyrn, ‘between the Gwendraeth Vawr and Gwendraeth Vechan rivers; and the road from Llannon to Llangendeirn passes through it. The mountain of Mynydd Llangendeirn, running parallel with the latter river, is situated here, and, from its deep indentations, gives name to the hamlet, which implies the retreat of the stag.’",
    url=_LU1)
CITES[_LGC] = src(
    "Lewis, 1834, ‘Gorycoed’", "Lewis, 1834, ‘Gorycoed’", _LEWIS1 + ", ‘Gorycoed (Tor y Coed)’", *_LEWIS,
    "A joint hamlet with Kilcarw, in the parish of Llangendeirn, 6¼ miles south-east of Carmarthen: ‘The name signifies the extremity of the wood, from which it may be inferred that the neighbourhood formerly abounded with timber.’",
    "Pentrefan ar y cyd â Chilcarw, ym mhlwyf Llangyndeyrn, 6¼ milltir i’r de-ddwyrain o Gaerfyrddin: ‘The name signifies the extremity of the wood, from which it may be inferred that the neighbourhood formerly abounded with timber.’",
    url=_LU1)
CITES[_LGY] = src(
    "Lewis, 1834, ‘Glyn’", "Lewis, 1834, ‘Glyn’", _LEWIS1 + ", ‘Glyn’ (in Llangendeirn)", *_LEWIS,
    "A hamlet in the parish of Llangendeirn, 4¾ miles south-south-east of Carmarthen: ‘A branch of the Gwendraeth-Vach flows through this township, which forms the western portion of the parish.’",
    "Pentrefan ym mhlwyf Llangyndeyrn, 4¾ milltir i’r de-de-ddwyrain o Gaerfyrddin: ‘A branch of the Gwendraeth-Vach flows through this township, which forms the western portion of the parish.’",
    url=_LU1)
CITES[_LCM] = src(
    "Lewis, 1834, ‘Caermarthenshire’", "Lewis, 1834, ‘Caermarthenshire’", _LEWIS1 + ", ‘Caermarthenshire’: minerals", *_LEWIS,
    "A narrow range of limestone appears first at Pendine, dips under the bay of Carmarthen to Llansteffan, ‘whence it takes a north-easterly direction through the parishes of Kidwelly and Llangendeirn, by the lake on the Great Mountain and the village of Llandebie’; ‘In the parish of Llangendeirn are several marble quarries … this marble has a black ground variegated with white, bears a beautiful polish, and is wrought on the spot into chimney-pieces, &c, which are exported chiefly to Bristol: it is also used for tombstones in the surrounding country.’ Wheat ‘is most extensively cultivated in the Vales of Towy, Llangendeirn, and Llandebie’.",
    "Mae llain gul o galchfaen yn ymddangos gyntaf ym Mhentywyn ac yn mynd dan fae Caerfyrddin i Lansteffan, ‘whence it takes a north-easterly direction through the parishes of Kidwelly and Llangendeirn, by the lake on the Great Mountain and the village of Llandebie’; ‘In the parish of Llangendeirn are several marble quarries … this marble has a black ground variegated with white, bears a beautiful polish, and is wrought on the spot into chimney-pieces, &c, which are exported chiefly to Bristol: it is also used for tombstones in the surrounding country.’ Tyfid gwenith ‘most extensively’ yn nyffrynnoedd Tywi, Llangyndeyrn a Llandybïe.",
    url=_LU1)
CITES[_LGG] = src(
    "Lewis, 1834, ‘Llanvihangel Aberbythic’", "Lewis, 1834, ‘Llanvihangel Aberbythic’", _LEWIS2 + ", ‘Llanvihangel Aberbythic’: Golden Grove", *_LEWIS,
    "At Golden Grove the old mansion ‘has been recently taken down by the present Earl Cawdor, who has erected, in a more commanding situation, a magnificent structure of the black marble found in the vale of Llangendeirn’.",
    "Yng Ngelli Aur roedd yr hen blasty ‘has been recently taken down by the present Earl Cawdor, who has erected, in a more commanding situation, a magnificent structure of the black marble found in the vale of Llangendeirn’.",
    url=_LU2)
CITES[_LKD] = src(
    "Lewis, 1834, ‘Kidwelly’", "Lewis, 1834, ‘Kidwelly’", _LEWIS1 + ", ‘Kidwelly, or Cydweli’", *_LEWIS,
    "Kidwelly, 9 miles south by east of Carmarthen, with 1,681 people; ‘This part of the principality, according to Camden, was for many years occupied by the Scots under the sons of Keianus, who were finally expelled by the illustrious British prince, Cunedda.’ The town stands ‘on the banks of the Gwendraeth Vach, or Lesser Gwendraeth river, which divides it into two portions, called respectively the Old and the New Town, the former of which, situated on the western side, is connected with the latter by a handsome stone bridge’; the place of Gwenllian’s battle ‘is still called Maes Gwenllian, or “Gwenllian’s Field”’; the Kidwelly Canal Company extended the navigation ‘a distance of two miles up the vale of Gwendraeth’; the castle ruins ‘occupy a bold rocky eminence on the western side of the Gwendraeth Vach’.",
    "Cydweli, 9 milltir i’r de wrth ddwyrain o Gaerfyrddin, â 1,681 o bobl; ‘This part of the principality, according to Camden, was for many years occupied by the Scots under the sons of Keianus, who were finally expelled by the illustrious British prince, Cunedda.’ Saif y dref ‘on the banks of the Gwendraeth Vach, or Lesser Gwendraeth river, which divides it into two portions, called respectively the Old and the New Town, the former of which, situated on the western side, is connected with the latter by a handsome stone bridge’; gelwir maes brwydr Gwenllian o hyd yn Faes Gwenllian; estynnodd Cwmni Camlas Cydweli y fordwyaeth ‘a distance of two miles up the vale of Gwendraeth’; mae adfeilion y castell ‘occupy a bold rocky eminence on the western side of the Gwendraeth Vach’.",
    url=_LU1)
CITES[_ANC] = src(
    "Anwyl, 1907, pp. 363–364", "Anwyl, 1907, tt. 363–364", _ANT + ", pp. 363–364", *_ANBY,
    "Following Phillimore: ‘the district of Cedweli (Kidwelly) was a commot of the third hundred of Ystrad Tywi (said to have been called Cantref Eginog), and … it obtained its name as a tribal derivative of Cadwal, just as the name Arwystli comes from Arwystl’; ‘the Deanery of Kidwelly consisted of Cedweli and Carnwyllon, but did not include Iscennen. It included the parish of Llangyndeyrn (a daughter-church of Llandyfaelog), but not that of Llanddarog’.",
    "Gan ddilyn Phillimore: roedd ardal Cedweli (Cydweli) yn gwmwd o drydydd cantref Ystrad Tywi (y dywedir mai Cantref Eginog oedd ei enw), a chafodd ei henw fel tarddair llwythol o Cadwal, yn union fel y daw’r enw Arwystli o Arwystl; roedd Deoniaeth Cydweli yn cynnwys Cedweli a Charnwyllion, ond nid Is Cennen; roedd yn cynnwys plwyf Llangyndeyrn (merch-eglwys i Landyfaelog), ond nid Llanddarog.",
    url=_ANU)
CITES[_ANB] = src(
    "Anwyl, 1907, p. 384", "Anwyl, 1907, t. 384", _ANT + ", p. 384", *_ANBY,
    "Under the Bronze Age: ‘In the Arch. Camb. for 1851 (p. 159) there is a reference to Allt Cynedda, near Kidwelly, of a very perfect but ancient encampment, with two barrows or tumuli to the eastward of it. The larger of these two barrows was raised about 300 yards from the camp, and measured 56 ft. in diameter, but was only elevated about 5 ft. from the surrounding turf.’ Two feet below the old surface lay a large stone ‘cut into a hexagonal figure like an old shield’, 8 ft 4 in long, 7 ft across and 12 to 15 in thick; ‘A cist was found, in which there lay the bones nearly entire of a very tall human skeleton.’ ‘This tumulus, which is called Banc Benisel, has a circular depression at the apex about 5 ft. or 6 ft. in diameter.’",
    "Dan yr Oes Efydd: yn Arch. Camb. 1851 (t. 159) ceir cyfeiriad at Allt Cynedda, ger Cydweli, gwersyll perffaith iawn ond hynafol, â dau grug neu dwmpath i’r dwyrain ohono. Codwyd y mwyaf o’r ddau grug tua 300 llath o’r gwersyll; roedd yn 56 troedfedd ar draws, ond dim ond tua 5 troedfedd uwchben y dywarchen o’i gwmpas. Ddwy droedfedd islaw’r hen wyneb gorweddai maen mawr wedi’i dorri ar ffurf chweonglog fel hen darian, 8 troedfedd 4 modfedd o hyd, 7 troedfedd ar draws a 12 i 15 modfedd o drwch; cafwyd cist, ac ynddi esgyrn sgerbwd dynol tal iawn, bron yn gyfan. Gelwir y twmpath yn Banc Benisel, ac mae pant crwn ar ei gopa tua 5 neu 6 troedfedd ar draws.",
    url=_ANU)
CITES[_JNM] = src(
    "Daven Jones, 1908, pp. 6–7", "Daven Jones, 1908, tt. 6–7", _JNT + ", pp. 6–7", *_JNBY,
    "‘Among these are Y Maenllwyd Mawr (the great hoary stone) and Allt Cunedda (the hill of Cunedda).’ ‘Y Maenllwyd Mawr is the name by which is still generally known a large enclosure on an eminence about half a mile from the town on the old road leading eastward.’ There is a mound there, intact, ‘135 yards long, 6 yards wide, and 4 or 5 feet high’; ‘There remains however, as might have been expected in a site under cultivation, no trace of the hoary stone, probably a megalithic monument commonly called a Cromlech, after which the enclosure is named.’ ‘Allt Cunedda is the name given to the hill on the north-east of the town’; ‘in the Ordnance Map of 1842 the position in question is marked “Ancient Fortress”’.",
    "Ymhlith yr enwau hynafol mae Y Maenllwyd Mawr (y maen llwyd mawr) ac Allt Cunedda (bryn Cunedda). Y Maenllwyd Mawr yw’r enw a roddir o hyd yn gyffredin ar gae mawr caeedig ar godiad tir tua hanner milltir o’r dref ar yr hen ffordd tua’r dwyrain. Mae twmpath yno, yn gyfan, 135 llath o hyd, 6 llath o led a 4 neu 5 troedfedd o uchder; ond nid oes ôl o’r maen llwyd ei hun, cromlech yn ôl pob tebyg, yn ôl Jones, y cafodd y cae ei enw ganddo. Allt Cunedda yw’r enw ar y bryn i’r gogledd-ddwyrain o’r dref; ar fap yr Arolwg Ordnans yn 1842 nodir y safle yn ‘Ancient Fortress’.",
    url=_JNU)
CITES[_JNL] = src(
    "Daven Jones, 1908, pp. 43–44", "Daven Jones, 1908, tt. 43–44", _JNT + ", pp. 43–44", *_JNBY,
    "‘Tradition states that on the site of Maenllwyd-mawr already referred to, there stood a church called Llanfihangel’; the farmer found stone foundations there, and a large slab with a chamfered edge, 7 ft by 15 in and 7 in thick, was carted from the site and served as a bridge across a brook at the entrance to his farmyard; ‘There is, moreover, in close proximity to Maenllwyd-mawr a well, which still goes by the name of Ffynon Mihangel (Michael’s Well).’",
    "Yn ôl traddodiad safai eglwys o’r enw Llanfihangel ar safle’r Maenllwyd Mawr; cafodd y ffermwr sylfeini cerrig yno, a chariwyd slab mawr ag ymyl befel, 7 troedfedd wrth 15 modfedd a 7 modfedd o drwch, o’r safle i wasanaethu fel pont dros nant wrth fynedfa buarth ei fferm; ac yn agos iawn at y Maenllwyd Mawr mae ffynnon a elwir o hyd yn Ffynnon Mihangel.",
    url=_JNU)


LONG["standing-stones-of-llangyndeyrn-and-kidwelly"] = _page([
    ("Down the valley of the Gwendraeth Fach, from the parish of Llangyndeyrn to the hill above Kidwelly, four standing-stone monuments of the Bronze Age are protected by law, and this page tells them together. At Clos-teg, near the castle mound of Banc y Betws, a pair of stones stand, one of them in a hedge. At Pen Celli rises the tallest of them, a single stone 11 feet high. At Gwempa a broad rectangular block stands on a rounded slope. And at Pen-lan-uchaf, on a knoll overlooking the river, a weathered stone bright with quartz stands within a mile of Kidwelly Castle.[[cite:" + _ALL + "]]",
     "I lawr dyffryn y Wendraeth Fach, o blwyf Llangyndeyrn hyd at y bryn uwchben Cydweli, mae pedair heneb o feini hirion o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Yng Nghlos-teg, ger tomen castell Banc y Betws, saif pâr o feini, un ohonynt mewn clawdd. Ym Mhen Celli cwyd y talaf ohonynt, un maen 11 troedfedd o uchder. Yng Ngwempa saif bloc petryal llydan ar lethr crwn. Ac ym Mhen-lan-uchaf, ar bonc sy’n edrych dros yr afon, saif maen wedi hindreulio ac yn disgleirio gan gwarts, o fewn milltir i Gastell Cydweli.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so their story is told here with the country round them: the hamlets of Llangyndeyrn that Samuel Lewis described in 1834, the black marble of the vale, the Bronze Age burial by Allt Cynedda that Edward Anwyl gathered into his account of the early settlers of Carmarthenshire in 1907, and the great hoary stone of Kidwelly, Y Maenllwyd Mawr, whose name D. Daven Jones recorded in 1908.[[cite:" + _ALL + "," + _LGW + "," + _LCM + "," + _ANB + "," + _JNM + "]]",
     "Mae cofnodion Cadw am y pedair yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: pentrefannau Llangyndeyrn a ddisgrifiodd Samuel Lewis yn 1834, marmor du’r dyffryn, y gladdedigaeth o’r Oes Efydd ger Allt Cynedda a gasglodd Edward Anwyl i’w hanes am ymsefydlwyr cynnar Sir Gaerfyrddin yn 1907, a maen llwyd mawr Cydweli, Y Maenllwyd Mawr, y cofnododd D. Daven Jones ei enw yn 1908.[[cite:" + _ALL + "," + _LGW + "," + _LCM + "," + _ANB + "," + _JNM + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments, one of them a pair of stones[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb gofrestredig o feini hirion, ac un ohonynt yn bâr o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Clos-Teg Standing Stones, Llangyndeyrn (CM123); Gwempa Standing Stone, Llangyndeyrn (CM316); Pen Celli Standing Stone, Llangyndeyrn (CM122); Pen-Lan-Uchaf Standing Stone, Kidwelly (CM197)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Clos-teg, Llangyndeyrn (CM123); Maen Hir Gwempa, Llangyndeyrn (CM316); Maen Hir Pen Celli, Llangyndeyrn (CM122); Maen Hir Pen-lan-uchaf, Cydweli (CM197)[[cite:" + _ALL + "]]"),
    ("|| Where | The valley of the Gwendraeth Fach, Carmarthenshire: Clos-teg, Pen Celli and Gwempa in Llangyndeyrn; Pen-lan-uchaf by Kidwelly[[cite:" + _ALL + "]]",
     "|| Ble | Dyffryn y Wendraeth Fach, Sir Gaerfyrddin: Clos-teg, Pen Celli a Gwempa yn Llangyndeyrn; Pen-lan-uchaf ger Cydweli[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC; Gwempa probably Early Bronze Age, c. 2300–1200 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC; Gwempa o’r Oes Efydd Gynnar yn ôl pob tebyg, tua 2300–1200 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Pen Celli, 11 feet (about 3.4 metres) high[[cite:" + _PC + "]]",
     "|| Talaf | Pen Celli, 11 troedfedd (tua 3.4 metr) o uchder[[cite:" + _PC + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Ministry of Works list (1961); Samuel Lewis (1834); Edward Anwyl (1907); D. Daven Jones (1908)[[cite:" + _ALL + "," + _MOW + "," + _LGW + "," + _ANB + "," + _JNM + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; rhestr y Weinyddiaeth Gwaith (1961); Samuel Lewis (1834); Edward Anwyl (1907); D. Daven Jones (1908)[[cite:" + _ALL + "," + _MOW + "," + _LGW + "," + _ANB + "," + _JNM + "]]"),

    ("## Where Are the Standing Stones of Llangyndeyrn and Kidwelly?",
     "## Ble Mae Meini Hirion Llangyndeyrn a Chydweli?"),
    ("The four are spread from north-east to south-west, down the valley of the Gwendraeth Fach towards the sea. Pen Celli, the pin of this page, stands 4.2 miles south-south-east of Carmarthen Castle. The Clos-teg pair are 1.3 miles to the north-east of it, with the castle mound of Banc y Betws only 0.3 miles beyond them to the north-north-east. Gwempa is 1.7 miles to the south-south-east of Pen Celli, and Pen-lan-uchaf, the farthest down the valley, is 3.8 miles to the south-south-west, with Kidwelly Castle 0.8 miles beyond it to the south-south-west.[[cite:" + _ALL + "," + _BB + "," + _KC + "]]",
     "Mae’r pedair wedi’u gwasgaru o’r gogledd-ddwyrain i’r de-orllewin, i lawr dyffryn y Wendraeth Fach tua’r môr. Saif Pen Celli, pin y dudalen hon, 4.2 milltir i’r de-de-ddwyrain o Gastell Caerfyrddin. Mae pâr Clos-teg 1.3 milltir i’r gogledd-ddwyrain ohono, a thomen castell Banc y Betws ddim ond 0.3 milltir y tu hwnt iddynt i’r gogledd-gogledd-ddwyrain. Mae Gwempa 1.7 milltir i’r de-de-ddwyrain o Ben Celli, ac mae Pen-lan-uchaf, y pellaf i lawr y dyffryn, 3.8 milltir i’r de-de-orllewin, â Chastell Cydweli 0.8 milltir y tu hwnt iddo i’r de-de-orllewin.[[cite:" + _ALL + "," + _BB + "," + _KC + "]]"),
    ("From end to end, Clos-teg to Pen-lan-uchaf, the four sites are 5.0 miles apart. Mynydd Llangyndeyrn rises to the east of it: its two stone tombs, known as Bwrdd Arthur and Gwal y Filiast, are 2.9 miles east of Pen Celli and 2.1 miles east-south-east of Clos-teg.[[cite:" + _ALL + "," + _MYN + "]]",
     "O un pen i’r llall, o Glos-teg i Ben-lan-uchaf, mae 5.0 milltir rhwng y safleoedd. Cwyd Mynydd Llangyndeyrn i’r dwyrain ohoni: mae ei ddau fedd carreg, a elwir Bwrdd Arthur a Gwâl y Filiast, 2.9 milltir i’r dwyrain o Ben Celli a 2.1 milltir i’r dwyrain-de-ddwyrain o Glos-teg.[[cite:" + _ALL + "," + _MYN + "]]"),
    ("Between the stones of this page stand two more protected monuments that are told on the Mynydd Llangyndeyrn page: the tall stone north-east of Halfway House, 1.3 miles south-east of Pen Celli and 0.7 miles north-east of Gwempa, and the group of four stones north-east of Llechdwnni, 1.0 miles south-west of Gwempa and 1.7 miles north-east of Pen-lan-uchaf. [[cite:" + _HW + "," + _LLE + "," + _ALL + "]]",
     "Rhwng meini’r dudalen hon saif dwy heneb warchodedig arall a adroddir ar dudalen Mynydd Llangyndeyrn: y maen tal i’r gogledd-ddwyrain o Halfway House, 1.3 milltir i’r de-ddwyrain o Ben Celli a 0.7 milltir i’r gogledd-ddwyrain o Wempa, a’r grŵp o bedwar maen i’r gogledd-ddwyrain o Lechdwnni, 1.0 milltir i’r de-orllewin o Wempa ac 1.7 milltir i’r gogledd-ddwyrain o Ben-lan-uchaf. [[cite:" + _HW + "," + _LLE + "," + _ALL + "]]"),

    ("## Pen Celli, the Tallest of the Four",
     "## Pen Celli, y Talaf o’r Pedwar"),
    ("Cadw records Pen Celli as the remains of a standing stone that measures ‘11ft high x 4ft broad x 4ft thick’, about 3.4 metres high, 1.2 metres broad and 1.2 metres thick. It is the tallest stone on this page by far: more than one and a half times the height of the next, Pen-lan-uchaf. Cadw dates it probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _PC + "," + _PL + "]]",
     "Mae Cadw yn cofnodi Pen Celli fel gweddillion maen hir sy’n mesur 11 troedfedd o uchder, 4 troedfedd o led a 4 troedfedd o drwch, tua 3.4 metr o uchder, 1.2 metr o led ac 1.2 metr o drwch. Dyma’r maen talaf ar y dudalen hon o bell ffordd: mwy nag unwaith a hanner uchder yr un nesaf, Pen-lan-uchaf. Mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _PC + "," + _PL + "]]"),
    ("It is a match for the tallest stones of the parish. The stone north-east of Halfway House, 1.3 miles away, is recorded by Cadw at 10 feet 6 inches high, and the stone on the ridge of Mynydd Llangyndeyrn at 3 metres. At 11 feet, Pen Celli stands higher than either.[[cite:" + _PC + "," + _HW + "," + _CRN + "]]",
     "Mae’n cyfateb i feini talaf y plwyf. Mae Cadw yn cofnodi’r maen i’r gogledd-ddwyrain o Halfway House, 1.3 milltir i ffwrdd, yn 10 troedfedd 6 modfedd o uchder, a’r maen ar grib Mynydd Llangyndeyrn yn 3 metr. Ar 11 troedfedd, mae Pen Celli yn dalach na’r naill a’r llall.[[cite:" + _PC + "," + _HW + "," + _CRN + "]]"),
    ("The name is plain Cymraeg (Welsh). Pen is a head, and also a top or summit, the highest point of a place; celli is a grove, a copse or a woodland. Pen Celli is the top of the grove, and Cadw gives the stone that name.[[cite:" + _PEN + "," + _CEL + "," + _PC + "]]",
     "Cymraeg plaen yw’r enw. Ystyr pen yw pen, a hefyd copa neu frig, y man uchaf; celli yw llwyn o goed, coedwig neu goedlan. Pen Celli yw pen y llwyn, a dyna’r enw a rydd Cadw i’r maen.[[cite:" + _PEN + "," + _CEL + "," + _PC + "]]"),
    ("Pen Celli has been protected for a long time. The Ministry of Works list of monuments under the protection of the Ancient Monuments Acts on 31 December 1960 already names ‘Llangendeirne, Pen-celli standing stone’, beside the Clos-teg stones and the tombs on Mynydd Llangyndeyrn, using the old spelling of the parish.[[cite:" + _MOW + "]]",
     "Mae Pen Celli wedi’i warchod ers amser hir. Mae rhestr y Weinyddiaeth Gwaith o’r henebion a oedd dan warchodaeth y Deddfau Henebion ar 31 Rhagfyr 1960 eisoes yn enwi maen hir Pen-celli, ‘Llangendeirne, Pen-celli standing stone’, wrth ochr meini Clos-teg a’r beddau ar Fynydd Llangyndeyrn, gan ddefnyddio hen sillafiad y plwyf.[[cite:" + _MOW + "]]"),

    ("## The Clos-teg Pair Beside Banc y Betws",
     "## Pâr Clos-teg ger Banc y Betws"),
    ("At Clos-teg, the most northerly of the four sites, Cadw records the remains of two standing stones. The south-western stone measures 6 feet high by 3 feet 6 inches by 4 feet, about 1.8 metres high, 1.1 metres by 1.2. The north-western stone measures 5 feet high by 3 feet 6 inches by 4 feet 6 inches, about 1.5 metres high, 1.1 metres by 1.4, and it stands in a hedge. Both probably date to the Bronze Age, c. 2300–800 BC.[[cite:" + _CT + "]]",
     "Yng Nghlos-teg, y mwyaf gogleddol o’r pedwar safle, mae Cadw yn cofnodi gweddillion dau faen hir. Mae’r maen de-orllewinol yn 6 troedfedd o uchder wrth 3 troedfedd 6 modfedd wrth 4 troedfedd, tua 1.8 metr o uchder, 1.1 metr wrth 1.2. Mae’r maen gogledd-orllewinol yn 5 troedfedd o uchder wrth 3 troedfedd 6 modfedd wrth 4 troedfedd 6 modfedd, tua 1.5 metr o uchder, 1.1 metr wrth 1.4, ac mae’n sefyll mewn clawdd. Mae’r ddau o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _CT + "]]"),
    ("!! mon-clos-teg-stone", "!! mon-clos-teg-stone"),
    ("They are thick, heavy stones, each 3 feet 6 inches one way and 4 feet or more the other. The 1960 list names them as ‘Llangendeirne, Clos-teg standing stones’.[[cite:" + _CT + "," + _MOW + "]]",
     "Meini trwchus, trwm ydynt, pob un yn 3 troedfedd 6 modfedd un ffordd a 4 troedfedd neu fwy y ffordd arall. Mae rhestr 1960 yn eu henwi fel meini hirion Clos-teg, ‘Llangendeirne, Clos-teg standing stones’.[[cite:" + _CT + "," + _MOW + "]]"),
    ("Two very different ages of the valley meet here. A quarter of a mile to the north-north-east rises Banc y Betws, a medieval castle mound in the parish of Llangyndeyrn, scheduled by Cadw as monument CM124. The Clos-teg stones were already ancient when its earth was heaped up.[[cite:" + _BB + "," + _CT + "]]",
     "Mae dau gyfnod gwahanol iawn yn hanes y dyffryn yn cwrdd yma. Chwarter milltir i’r gogledd-gogledd-ddwyrain cwyd Banc y Betws, tomen castell ganoloesol ym mhlwyf Llangyndeyrn, a gofrestrwyd gan Cadw yn heneb CM124. Roedd meini Clos-teg eisoes yn hynafol pan bentyrrwyd ei phridd.[[cite:" + _BB + "," + _CT + "]]"),

    ("## Gwempa and the Hamlets of the Gwendraeth Fach",
     "## Gwempa a Phentrefannau’r Wendraeth Fach"),
    ("Cadw records the stone at Gwempa as ‘a large, rectangular stone’, 1.8 metres high, 1.15 metres thick and 0.8 metres wide. It is set from north-west to south-east, with its larger sides facing north-east and south-west, and it stands ‘in improved pasture on a rounded NE-facing slope’. Its record dates it probably to the Early Bronze Age, c. 2300–1200 BC, a closer range than the others on this page are given.[[cite:" + _GW + "]]",
     "Mae Cadw yn cofnodi’r maen yng Ngwempa fel maen mawr petryal, 1.8 metr o uchder, 1.15 metr o drwch a 0.8 metr o led. Mae wedi’i osod o’r gogledd-orllewin i’r de-ddwyrain, a’i ochrau mwyaf yn wynebu’r gogledd-ddwyrain a’r de-orllewin, ac mae’n sefyll mewn porfa wedi’i gwella ar lethr crwn sy’n wynebu’r gogledd-ddwyrain. Mae ei gofnod yn ei ddyddio i’r Oes Efydd Gynnar yn ôl pob tebyg, tua 2300–1200 CC, cyfnod culach na’r hyn a roddir i’r lleill ar y dudalen hon.[[cite:" + _GW + "]]"),
    ("Its setting matches that of Pen-lan-uchaf, the stone farther down the valley, which is also aligned north-west to south-east. The two are 2.7 miles apart.[[cite:" + _GW + "," + _PL + "]]",
     "Mae ei osodiad yn cyfateb i Ben-lan-uchaf, y maen ymhellach i lawr y dyffryn, sydd hefyd yn gorwedd o’r gogledd-orllewin i’r de-ddwyrain. Mae 2.7 milltir rhwng y ddau.[[cite:" + _GW + "," + _PL + "]]"),
    ("Gwempa is an old name in the parish. In 1834 Samuel Lewis described it as ‘a joint hamlet with Velindre, in the parish of Llangendeirn’, 5 miles south-south-east of Carmarthen. ‘This hamlet occupies the southern portion of the parish, and is situated on the left bank of the Gwendraeth-Vechan river, which is here crossed by a bridge, on the road from Carmarthen: the valley through which the river flows contains some well-cultivated farms.’[[cite:" + _LGW + "]]",
     "Mae Gwempa yn hen enw yn y plwyf. Yn 1834 disgrifiodd Samuel Lewis ef fel pentrefan ar y cyd â Felindre, ym mhlwyf Llangyndeyrn, 5 milltir i’r de-de-ddwyrain o Gaerfyrddin. Yn ei eiriau ef, mae’r pentrefan yn llenwi rhan ddeheuol y plwyf ac yn gorwedd ar lan chwith afon Gwendraeth Fach, a groesir yma gan bont ar y ffordd o Gaerfyrddin, ac mae’r dyffryn y llifa’r afon drwyddo yn dal rhai ffermydd wedi’u trin yn dda.[[cite:" + _LGW + "]]"),
    ("Its partner hamlet of Velindre, Lewis wrote, ‘is situated on the northern declivity of some elevated ground, about a mile and a quarter to the south of the parish church’.[[cite:" + _LVE + "]] The parish church itself gave its name to a third hamlet, Llan, which lay ‘near the right bank of the Gwendraeth Vechan river, which flows through it’; Lewis added that ‘the Mynydd Llangendeirn, an abrupt and irregular mountain, on which are two ancient circular earthworks, bounds it on the east’.[[cite:" + _LLN + "]]",
     "Mae ei bentrefan partner, Felindre, ysgrifennodd Lewis, yn gorwedd ar lethr gogleddol tir uchel, tua milltir a chwarter i’r de o eglwys y plwyf.[[cite:" + _LVE + "]] Rhoddodd eglwys y plwyf ei hun ei henw i drydydd pentrefan, Llan, a orweddai ger glan dde afon Gwendraeth Fach, sy’n llifo drwyddo; ychwanegodd Lewis fod Mynydd Llangyndeyrn, mynydd serth ac afreolaidd â dau hen wrthglawdd crwn arno, yn ffin iddo ar y dwyrain.[[cite:" + _LLN + "]]"),
    ("The other hamlets of the parish carry names that describe their land. Glyn, ‘which forms the western portion of the parish’, had ‘a branch of the Gwendraeth-Vach’ flowing through it.[[cite:" + _LGY + "]] Blaenau formed the north-western portion, with the road from Llangyndeyrn to Carmarthen passing through it.[[cite:" + _LLN + "]] In the south-east, between the two Gwendraeth rivers, lay Kilcarw and Gorycoed. Kilcarw took its name, Lewis wrote, from the deep folds of Mynydd Llangyndeyrn, ‘which implies the retreat of the stag’: carw is the Cymraeg word for a deer or stag.[[cite:" + _LKC + "," + _CARW + "]] Gorycoed, he wrote, ‘signifies the extremity of the wood, from which it may be inferred that the neighbourhood formerly abounded with timber’.[[cite:" + _LGC + "]]",
     "Mae enwau pentrefannau eraill y plwyf yn disgrifio’u tir. Roedd cangen o’r Wendraeth Fach yn llifo drwy Lyn, sy’n ffurfio rhan orllewinol y plwyf.[[cite:" + _LGY + "]] Ffurfiai Blaenau’r rhan ogledd-orllewinol, ac âi’r ffordd o Langyndeyrn i Gaerfyrddin drwyddo.[[cite:" + _LLN + "]] Yn y de-ddwyrain, rhwng y ddwy afon Gwendraeth, gorweddai Cilcarw a Gorycoed. Cafodd Cilcarw ei enw, ysgrifennodd Lewis, o blygiadau dwfn Mynydd Llangyndeyrn, ac mae’n golygu lloches y carw: carw yw’r gair Cymraeg am hydd.[[cite:" + _LKC + "," + _CARW + "]] Ystyr Gorycoed, meddai, yw pen draw’r coed, a gellid casglu o hynny fod y gymdogaeth gynt yn llawn coed.[[cite:" + _LGC + "]]"),

    ("## Pen-lan-uchaf Above Kidwelly",
     "## Pen-lan-uchaf uwchben Cydweli"),
    ("The fourth monument is the fullest recorded. Cadw describes ‘a large standing stone located in the middle of an enclosed field of pasture on a SE facing slope on a slight knoll overlooking the river Gwendraeth Fach’. The stone is earthfast, its base set firm in the ground, and it measures about 1.95 metres tall, 1.8 metres wide and 0.9 metres thick.[[cite:" + _PL + "]]",
     "Y bedwaredd heneb yw’r un a gofnodwyd lawnaf. Mae Cadw yn disgrifio maen hir mawr yng nghanol cae porfa caeedig ar lethr sy’n wynebu’r de-ddwyrain, ar bonc fechan sy’n edrych dros afon Gwendraeth Fach. Mae bôn y maen yn gadarn yn y ddaear, ac mae’n mesur tua 1.95 metr o uchder, 1.8 metr o led a 0.9 metr o drwch.[[cite:" + _PL + "]]"),
    ("On plan it is roughly rectangular, and in section ‘the stone’s sides swell gently and rise to a bluntly pointed top’. It is aligned north-west to south-east. ‘The surface of the stone is weathered and is notable for its quartz content’, and stones to the north and south of its base ‘may represent packing stones’, the smaller stones that hold a standing stone upright at its foot.[[cite:" + _PL + "]]",
     "Ar gynllun mae’n fras yn betryal, ac mewn trawstoriad mae ochrau’r maen yn chwyddo’n dyner ac yn codi i frig pŵl. Mae’n gorwedd o’r gogledd-orllewin i’r de-ddwyrain. Mae wyneb y maen wedi hindreulio ac yn nodedig am ei gwarts, a gall cerrig i’r gogledd ac i’r de o’i fôn fod yn gerrig cynnal, y cerrig llai sy’n dal maen hir yn unionsyth wrth ei droed.[[cite:" + _PL + "]]"),
    ("Cadw’s record ends: ‘The standing stone is thought to be of religious or ceremonial significance and to date to the Bronze Age (c. 2300 BC - 800 BC).’ It stands 0.8 miles north-north-east of Kidwelly Castle, which Lewis placed on ‘a bold rocky eminence on the western side of the Gwendraeth Vach’, and the stone and the castle both stand above the same river.[[cite:" + _PL + "," + _LKD + "," + _KC + "]]",
     "Daw cofnod Cadw i ben drwy ddweud y credir bod i’r maen hir arwyddocâd crefyddol neu seremonïol a’i fod yn dyddio o’r Oes Efydd, tua 2300–800 CC. Saif 0.8 milltir i’r gogledd-gogledd-ddwyrain o Gastell Cydweli, a osododd Lewis ar godiad creigiog beiddgar ar ochr orllewinol y Wendraeth Fach, ac mae’r maen a’r castell ill dau yn sefyll uwchben yr un afon.[[cite:" + _PL + "," + _LKD + "," + _KC + "]]"),

    ("## Y Maenllwyd Mawr, the Great Hoary Stone of Kidwelly",
     "## Y Maenllwyd Mawr, Maen Llwyd Mawr Cydweli"),
    ("Kidwelly remembers another great stone by its name alone. D. Daven Jones, opening the ancient history of the town in his History of Kidwelly of 1908, wrote that its remotest past is suggested by place-names handed down through the ages: ‘Among these are Y Maenllwyd Mawr (the great hoary stone) and Allt Cunedda (the hill of Cunedda).’[[cite:" + _JNM + "]]",
     "Mae Cydweli yn cofio maen mawr arall wrth ei enw yn unig. Ysgrifennodd D. Daven Jones, wrth agor hanes hynafol y dref yn ei History of Kidwelly yn 1908, fod enwau lleoedd a drosglwyddwyd ar hyd yr oesoedd yn awgrymu ei gorffennol pellaf, ac yn eu plith Y Maenllwyd Mawr, y maen llwyd mawr, ac Allt Cunedda, bryn Cunedda.[[cite:" + _JNM + "]]"),
    ("The words are Cymraeg: maen is a stone, llwyd is grey, the colour of ash or lead, and mawr is great or large. ‘Y Maenllwyd Mawr’, Jones wrote, ‘is the name by which is still generally known a large enclosure on an eminence about half a mile from the town on the old road leading eastward.’ In it lay a long mound, still intact in his day, ‘135 yards long, 6 yards wide, and 4 or 5 feet high’.[[cite:" + _MAEN + "," + _LWY + "," + _MAW + "," + _JNM + "]]",
     "Cymraeg yw’r geiriau: maen yw carreg, llwyd yw lliw lludw neu blwm, a mawr yw mawr. Y Maenllwyd Mawr, ysgrifennodd Jones, yw’r enw a roddir o hyd yn gyffredin ar gae mawr caeedig ar godiad tir tua hanner milltir o’r dref ar yr hen ffordd tua’r dwyrain. Ynddo gorweddai twmpath hir, yn gyfan o hyd yn ei ddydd ef, 135 llath o hyd, 6 llath o led a 4 neu 5 troedfedd o uchder.[[cite:" + _MAEN + "," + _LWY + "," + _MAW + "," + _JNM + "]]"),
    ("The stone itself had gone. ‘There remains however, as might have been expected in a site under cultivation, no trace of the hoary stone’, Jones wrote, and he took it to have been ‘probably a megalithic monument commonly called a Cromlech, after which the enclosure is named’. That was his reading of the name, and he gave it as such.[[cite:" + _JNM + "]]",
     "Roedd y maen ei hun wedi mynd. Nid oes ôl o’r maen llwyd ar ôl, ysgrifennodd Jones, fel y gellid disgwyl ar safle dan aradr, a thybiai mai heneb fegalithig ydoedd yn ôl pob tebyg, o’r math a elwir yn gyffredin yn gromlech, y cafodd y cae ei enw ganddi. Dyna oedd ei ddehongliad ef o’r enw, ac fe’i rhoddodd fel hynny.[[cite:" + _JNM + "]]"),
    ("Later ages built on the same spot. Jones recorded the tradition ‘that on the site of Maenllwyd-mawr already referred to, there stood a church called Llanfihangel’. The farmer had come upon substantial stone foundations there, and a large slab with a chamfered edge, 7 feet by 15 inches and 7 inches thick, had been carted from the site to serve as a bridge over a brook at the entrance to his farmyard. Close by was ‘a well, which still goes by the name of Ffynon Mihangel (Michael’s Well)’.[[cite:" + _JNL + "]]",
     "Adeiladodd oesoedd diweddarach ar yr un fan. Cofnododd Jones y traddodiad fod eglwys o’r enw Llanfihangel yn sefyll ar safle’r Maenllwyd Mawr. Roedd y ffermwr wedi taro ar sylfeini cerrig sylweddol yno, a chariwyd slab mawr ag ymyl befel, 7 troedfedd wrth 15 modfedd a 7 modfedd o drwch, o’r safle i wasanaethu fel pont dros nant wrth fynedfa buarth ei fferm. Gerllaw roedd ffynnon a elwir o hyd yn Ffynnon Mihangel.[[cite:" + _JNL + "]]"),
    ("No Cadw record matches the lost stone, and Jones does not say that any of the standing stones on this page was known by its name. But his account shows that the people of Kidwelly remembered a great grey stone outside their town long after it had gone, and kept its name on the land.[[cite:" + _JNM + "]]",
     "Nid oes cofnod gan Cadw sy’n cyfateb i’r maen coll, ac nid yw Jones yn dweud bod unrhyw un o’r meini hirion ar y dudalen hon yn cael ei adnabod wrth yr enw hwnnw. Ond mae ei hanes yn dangos bod pobl Cydweli yn cofio maen llwyd mawr y tu allan i’w tref ymhell wedi iddo fynd, ac yn cadw ei enw ar y tir.[[cite:" + _JNM + "]]"),

    ("## The Bronze Age by the Gwendraeth",
     "## Yr Oes Efydd ger y Wendraeth"),
    ("The valley holds more than standing stones from the age that raised them. On the ridge of Mynydd Llangyndeyrn a standing stone 3 metres high was dug in 1983 and shown to go with a small timber structure, a ring ditch of two phases and a pit of charcoal, which gave a radiocarbon date of 1150 BC, give or take a hundred years. The ridge and its cairns are told on their own page.[[cite:" + _CRN + "]]",
     "Mae’r dyffryn yn dal mwy na meini hirion o’r oes a’u cododd. Ar grib Mynydd Llangyndeyrn cloddiwyd maen hir 3 metr o uchder yn 1983, a dangoswyd ei fod yn perthyn i strwythur pren bach, ffos gylch o ddau gyfnod a phwll o olosg, a roddodd ddyddiad radiocarbon o 1150 CC, a chan mlynedd y naill ffordd neu’r llall. Adroddir hanes y grib a’i charneddau ar eu tudalen eu hunain.[[cite:" + _CRN + "]]"),
    ("Near Kidwelly, a burial of the same age was found long ago. Edward Anwyl, gathering the Bronze Age remains of Carmarthenshire in 1907, began with an account in the Archaeologia Cambrensis of 1851 of ‘Allt Cynedda, near Kidwelly, of a very perfect but ancient encampment, with two barrows or tumuli to the eastward of it’. The larger barrow, about 300 yards from the camp, was 56 feet across but only about 5 feet high.[[cite:" + _ANB + "]]",
     "Ger Cydweli, cafwyd claddedigaeth o’r un oes amser maith yn ôl. Dechreuodd Edward Anwyl, wrth gasglu olion Oes Efydd Sir Gaerfyrddin yn 1907, gydag adroddiad yn Archaeologia Cambrensis 1851 am Allt Cynedda, ger Cydweli, gwersyll perffaith iawn ond hynafol, â dau grug neu dwmpath i’r dwyrain ohono. Roedd y crug mwyaf, tua 300 llath o’r gwersyll, yn 56 troedfedd ar draws ond dim ond tua 5 troedfedd o uchder.[[cite:" + _ANB + "]]"),
    ("Two feet below the old ground surface lay a large stone ‘cut into a hexagonal figure like an old shield’, 8 feet 4 inches long, 7 feet across and 12 to 15 inches thick. Under it, ‘A cist was found, in which there lay the bones nearly entire of a very tall human skeleton.’ Anwyl gave the barrow’s name: ‘This tumulus, which is called Banc Benisel, has a circular depression at the apex about 5 ft. or 6 ft. in diameter.’[[cite:" + _ANB + "]]",
     "Ddwy droedfedd islaw’r hen wyneb gorweddai maen mawr wedi’i dorri ar ffurf chweonglog fel hen darian, 8 troedfedd 4 modfedd o hyd, 7 troedfedd ar draws a 12 i 15 modfedd o drwch. Oddi tano cafwyd cist, ac ynddi esgyrn sgerbwd dynol tal iawn, bron yn gyfan. Rhoddodd Anwyl enw’r crug: Banc Benisel, ac mae pant crwn ar ei gopa tua 5 neu 6 troedfedd ar draws.[[cite:" + _ANB + "]]"),
    ("Anwyl’s Allt Cynedda is the hill that Daven Jones spelt Allt Cunedda, ‘the hill on the north-east of the town’, marked ‘Ancient Fortress’ on the Ordnance map of 1842. So Kidwelly’s hill keeps the name of Cunedda, while a burial of the Bronze Age was found under the mound to the east of it.[[cite:" + _JNM + "," + _ANB + "]]",
     "Allt Cynedda Anwyl yw’r bryn a sillafodd Daven Jones yn Allt Cunedda, y bryn i’r gogledd-ddwyrain o’r dref, a nodir yn ‘Ancient Fortress’ ar fap yr Arolwg Ordnans yn 1842. Felly mae bryn Cydweli yn cadw enw Cunedda, tra cafwyd claddedigaeth o’r Oes Efydd dan y twmpath i’r dwyrain ohono.[[cite:" + _JNM + "," + _ANB + "]]"),

    ("## Black Marble and the Vale of Llangyndeyrn",
     "## Marmor Du a Dyffryn Llangyndeyrn"),
    ("The rock under the valley made it famous long after the stones were raised. Lewis traced a narrow range of limestone that appears first at Pendine and dips under the bay of Carmarthen to Llansteffan, ‘whence it takes a north-easterly direction through the parishes of Kidwelly and Llangendeirn, by the lake on the Great Mountain and the village of Llandebie’.[[cite:" + _LCM + "]]",
     "Gwnaeth y graig dan y dyffryn ef yn enwog ymhell wedi codi’r meini. Dilynodd Lewis lain gul o galchfaen sy’n rhedeg o Bentywyn a Llansteffan tua’r gogledd-ddwyrain drwy blwyfi Cydweli a Llangyndeyrn, heibio i’r llyn ar y Mynydd Mawr a phentref Llandybïe.[[cite:" + _LCM + "]]"),
    ("‘In the parish of Llangendeirn are several marble quarries’, he wrote; ‘this marble has a black ground variegated with white, bears a beautiful polish, and is wrought on the spot into chimney-pieces, &c, which are exported chiefly to Bristol: it is also used for tombstones in the surrounding country.’ When Earl Cawdor rebuilt the great house of Golden Grove in the Tywi valley, he raised ‘a magnificent structure of the black marble found in the vale of Llangendeirn’.[[cite:" + _LCM + "," + _LGG + "]]",
     "Roedd sawl chwarel farmor ym mhlwyf Llangyndeyrn, ysgrifennodd; roedd gan y marmor hwn gefndir du wedi’i fritho â gwyn, cymerai sglein hardd, ac fe’i gweithid yn y fan a’r lle yn silffoedd ben tân a phethau eraill, a allforid yn bennaf i Fryste; fe’i defnyddid hefyd yn gerrig beddau yn y wlad o gwmpas. Pan ailadeiladodd Iarll Cawdor blasty mawr Gelli Aur yn nyffryn Tywi, cododd adeilad godidog o’r marmor du a geid yn nyffryn Llangyndeyrn.[[cite:" + _LCM + "," + _LGG + "]]"),
    ("The vale was good farming country too: Lewis wrote that wheat was ‘most extensively cultivated in the Vales of Towy, Llangendeirn, and Llandebie’. The stones of this page stand in that farmland still, in pasture and in a hedge.[[cite:" + _LCM + "," + _ALL + "]]",
     "Roedd y dyffryn yn wlad ffermio dda hefyd: ysgrifennodd Lewis mai yn nyffrynnoedd Tywi, Llangyndeyrn a Llandybïe y tyfid gwenith fwyaf. Mae meini’r dudalen hon yn sefyll yn y tir ffermio hwnnw o hyd, mewn porfa ac mewn clawdd.[[cite:" + _LCM + "," + _ALL + "]]"),

    ("## Cydweli: the Commote and the Town",
     "## Cydweli: y Cwmwd a’r Dref"),
    ("All four stones stand in the old land of Cydweli. Anwyl, following the historian Egerton Phillimore, wrote that ‘the district of Cedweli (Kidwelly) was a commot of the third hundred of Ystrad Tywi (said to have been called Cantref Eginog)’, and that it took its name from Cadwal, ‘just as the name Arwystli comes from Arwystl’. The church followed the same bounds: the Deanery of Kidwelly ‘included the parish of Llangyndeyrn (a daughter-church of Llandyfaelog), but not that of Llanddarog’.[[cite:" + _ANC + "]]",
     "Mae’r pedwar maen yn sefyll yn hen wlad Cydweli. Ysgrifennodd Anwyl, gan ddilyn yr hanesydd Egerton Phillimore, fod ardal Cedweli yn gwmwd o drydydd cantref Ystrad Tywi, y dywedir mai Cantref Eginog oedd ei enw, a’i bod wedi cael ei henw o Cadwal, yn union fel y daw’r enw Arwystli o Arwystl. Dilynai’r eglwys yr un ffiniau: roedd Deoniaeth Cydweli yn cynnwys plwyf Llangyndeyrn, merch-eglwys i Landyfaelog, ond nid plwyf Llanddarog.[[cite:" + _ANC + "]]"),
    ("Lewis gave the oldest story of the town as Camden told it: ‘This part of the principality, according to Camden, was for many years occupied by the Scots under the sons of Keianus, who were finally expelled by the illustrious British prince, Cunedda.’ Cunedda is the prince whose name the hill of Allt Cunedda keeps.[[cite:" + _LKD + "," + _JNM + "]]",
     "Rhoddodd Lewis hanes hynaf y dref fel yr adroddodd Camden ef: bu’r rhan hon o’r dywysogaeth, yn ôl Camden, am flynyddoedd lawer yn nwylo’r Scotiaid dan feibion Keianus, nes i’r tywysog Brythonig enwog Cunedda eu gyrru allan o’r diwedd. Cunedda yw’r tywysog y mae bryn Allt Cunedda yn cadw ei enw.[[cite:" + _LKD + "," + _JNM + "]]"),
    ("The town grew on the river that runs past all four stones. Lewis found Kidwelly ‘on the banks of the Gwendraeth Vach, or Lesser Gwendraeth river, which divides it into two portions, called respectively the Old and the New Town, the former of which, situated on the western side, is connected with the latter by a handsome stone bridge’. The place of Gwenllian’s battle near the castle, he wrote, ‘is still called Maes Gwenllian, or “Gwenllian’s Field”’. In his day a canal company had carried the navigation ‘a distance of two miles up the vale of Gwendraeth’.[[cite:" + _LKD + "]]",
     "Tyfodd y dref ar yr afon sy’n rhedeg heibio i’r pedwar maen. Cafodd Lewis Gydweli ar lannau’r Wendraeth Fach, sy’n ei rhannu’n ddwy ran, yr Hen Dref a’r Dref Newydd, a’r gyntaf, ar yr ochr orllewinol, wedi’i chysylltu â’r llall gan bont gerrig hardd. Gelwir maes brwydr Gwenllian ger y castell, ysgrifennodd, o hyd yn Faes Gwenllian. Yn ei ddydd ef roedd cwmni camlas wedi estyn y fordwyaeth ddwy filltir i fyny dyffryn y Wendraeth.[[cite:" + _LKD + "]]"),

    ("## Four Stones Down One Valley",
     "## Pedwar Maen i Lawr Un Dyffryn"),
    ("From Clos-teg by the mound of Banc y Betws to Pen-lan-uchaf on its knoll above Kidwelly, the four monuments of this page follow the Gwendraeth Fach for five miles. Pen Celli rises 11 feet, the tallest of them; Clos-teg keeps a pair, one stone caught in a hedge; Gwempa stands broad on its slope, given by Cadw to the Early Bronze Age; and Pen-lan-uchaf, weathered and bright with quartz, may still have its packing stones round its foot.[[cite:" + _ALL + "," + _BB + "]]",
     "O Glos-teg ger tomen Banc y Betws i Ben-lan-uchaf ar ei bonc uwchben Cydweli, mae pedair heneb y dudalen hon yn dilyn y Wendraeth Fach am bum milltir. Cwyd Pen Celli 11 troedfedd, y talaf ohonynt; mae Clos-teg yn cadw pâr, ac un maen wedi’i ddal mewn clawdd; saif Gwempa yn llydan ar ei lethr, a roddir gan Cadw i’r Oes Efydd Gynnar; ac efallai fod gan Ben-lan-uchaf, wedi hindreulio ac yn disgleirio gan gwarts, ei gerrig cynnal o amgylch ei droed o hyd.[[cite:" + _ALL + "," + _BB + "]]"),
    ("Round them the valley has kept the marks of every age since: the tombs and the dated stone on Mynydd Llangyndeyrn, the barrow of Banc Benisel by Allt Cunedda, the lost great grey stone of Y Maenllwyd Mawr and the church of Llanfihangel on its site, the castle mound of Banc y Betws and the castle of Kidwelly, and the black marble that built Golden Grove. Through all of it the four stones raised in the Bronze Age have kept their places in the fields of Llangyndeyrn and Kidwelly, and today the law protects every one of them as a monument of the valley of the Gwendraeth.[[cite:" + _ALL + "," + _CRN + "," + _ANB + "," + _JNL + "," + _LGG + "]]",
     "O’u cwmpas mae’r dyffryn wedi cadw olion pob oes ers hynny: y beddau a’r maen dyddiedig ar Fynydd Llangyndeyrn, crug Banc Benisel ger Allt Cunedda, maen llwyd mawr coll Y Maenllwyd Mawr ac eglwys Llanfihangel ar ei safle, tomen castell Banc y Betws a chastell Cydweli, a’r marmor du a gododd Gelli Aur. Drwy’r cyfan mae’r pedwar maen a godwyd yn yr Oes Efydd wedi cadw eu lle yng nghaeau Llangyndeyrn a Chydweli, a heddiw mae’r gyfraith yn gwarchod pob un ohonynt yn heneb o ddyffryn y Wendraeth.[[cite:" + _ALL + "," + _CRN + "," + _ANB + "," + _JNL + "," + _LGG + "]]"),

    ("-> place-stones-of-mynydd-llangyndeyrn.html | The Cromlechs and Standing Stones of Mynydd Llangyndeyrn",
     "-> place-stones-of-mynydd-llangyndeyrn.html | Cromlechi a Meini Hirion Mynydd Llangyndeyrn"),
    ("-> place-standing-stones-of-llannon-llanedi-and-swansea.html | The Standing Stones of Llannon, Llanedi and Swansea",
     "-> place-standing-stones-of-llannon-llanedi-and-swansea.html | Meini Hirion Llannon, Llanedi ac Abertawe"),
    ("-> place-banc-y-betws.html | Banc y Betws Castle Mound",
     "-> place-banc-y-betws.html | Tomen Banc y Betws"),
    ("-> place-kidwelly.html | Kidwelly Castle",
     "-> place-kidwelly.html | Castell Cydweli"),
    ("-> town-kidwelly.html | Kidwelly (town)",
     "-> town-kidwelly.html | Cydweli (tref)"),
    ("-> battle-maes-gwenllian.html | The Battle of Maes Gwenllian, 1136",
     "-> battle-maes-gwenllian.html | Brwydr Maes Gwenllian, 1136"),
    ("-> person-cunedda.html | Cunedda Wledig",
     "-> person-cunedda.html | Cunedda Wledig"),
    ("-> place-cantref-eginog.html | Cantref Eginog",
     "-> place-cantref-eginog.html | Cantref Eginog"),
    ("-> town-carmarthen.html | Carmarthen",
     "-> town-carmarthen.html | Caerfyrddin"),
    ("-> place-carmarthen-castle.html | Carmarthen Castle",
     "-> place-carmarthen-castle.html | Castell Caerfyrddin"),
    ("-> place-stones-of-llansteffan-and-llangain.html | The Stones of Llansteffan and Llangain",
     "-> place-stones-of-llansteffan-and-llangain.html | Meini Llansteffan a Llangain"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-llangyndeyrn-and-kidwelly", "The Standing Stones of Llangyndeyrn and Kidwelly", "Meini Hirion Llangyndeyrn a Chydweli", "ancient", 51.80103, -4.26470,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing-stone sites down the valley of the Gwendraeth Fach: the Clos-teg pair, Pen Celli, Gwempa in Llangyndeyrn, and Pen-lan-uchaf above Kidwelly.",
     "Pedwar safle meini hirion o’r Oes Efydd i lawr dyffryn y Wendraeth Fach: pâr Clos-teg, Pen Celli, Gwempa yn Llangyndeyrn, a Phen-lan-uchaf uwchben Cydweli."),
]

PHOTOS = {
 'standing-stones-of-llangyndeyrn-and-kidwelly': ('Gwempa Standing Stone - geograph.org.uk - 2531085.jpg', 'The Gwempa standing stone, west of Meinciau in Llangyndeyrn', 'Maen hir Gwempa, i’r gorllewin o Feinciau yn Llangyndeyrn', 'Nigel Davies, CC BY-SA 2.0'),
}
