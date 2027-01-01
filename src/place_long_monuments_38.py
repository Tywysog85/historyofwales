"""The fuller place pages, monuments of Wales, batch 20, part 38 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): TWO shared pages for standing stones of south and west Pembrokeshire.
Page 1, "devils-quoits-of-stackpole", pinned at Stackpole Farm: the three stones called the Devil's Quoits, Sampson Cross
Standing Stone (PE345), Stackpole Farm Standing Stone (PE346) and Stackpole Warren Standing Stone (PE365).
Page 2, "harold-stone-and-the-stones-of-rhos", pinned at the Harold Stone: the Harold Stone, The Havens (PE362), Standing
Stones near Upper Lodge (PE134), Hang Stone Davey near Lamber Smithy (PE078), Standing Stone 290 m South of Mabesgate
(PE113) and Standing Stone NNW of Sandy Haven House (PE358).
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night20.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given; the 1990 Stackpole Warren
excavation report could not be reached, so the dig is told only from Cadw's record), and old printed accounts read on
archive.org, every figure checked on the page image: the Royal Commission's Inventory of the Ancient Monuments in Wales
and Monmouthshire, VII, County of Pembroke (1925), nos. 276, 277 and 280 (pp. 107-108, leaves n234-n235), 286 (p. 111,
leaf n238), 1046 (p. 371, leaf n576), 1072-1073 (p. 381, leaf n586) and 1097-1098 and 1101 (p. 387, leaf n594);
Richard Fenton, A Historical Tour through Pembrokeshire (1811), pp. 157-160 (Haroldston West, Broad Haven, the camps
across Roos, Walwyn's Castle), p. 176 (St Ismael's and Haroldston), p. 226 (the Perrots and Sir Richard Harold) and
pp. 416-418 (the Stackpole estuary and the three stones), page numbers read from the printed headers in the text;
Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Ishmael's (St.)', 'Petrox (St.)', 'Stackpool-Elidur' and
'Walton (West)'; Geiriadur Prifysgol Cymru, 'rhos' (2) and 'Sais'. Reused keys, checked by earlier threads:
rh-gerald-harold (Gerald, Description of Wales, ii. 7), b3d-asc-1063 (the English Chronicle), b3d-lloyd2-fall and
rh-lloyd2-1063 (J. E. Lloyd), g34-lloyd-gruffudd, m34-gpc-coetan, m16-gpc-maen, m31-fenton-stackpole.
Care taken: the Inventory OCR gives 64 feet for the Sampson's Farm stone (the page reads 6 1/2 feet), 28 inches for the
breadth of the Haroldston stone (the page reads 23), 1078 for no. 1073, and 37' as 87'; all read on the page images.
Fenton's three Stackpole stones are matched to Cadw's by his own order (the most eastward in Stackpole Warren; the
middle one on a mound in Horestone Park; the third further west) and by the Inventory, which puts the second in the yard
of Stackpole Farm; the likeness of his middle stone to Cadw's Stackpole Farm stone is given as a comparison of the two
records. Fenton links the stones with Harold; that is given as his. The Harold Stone of The Havens is the Inventory's
no. 276, Haroldston Maenhir, by its latitude and longitude and by Fenton's own words, which the Inventory quotes under
it. The Inventory's lost stone circle opposite Cliff Cottage, built into the garden walls of Upper Lodge, is told
beside Cadw's two stones near Upper Lodge without saying they were part of it. The Inventory's Long Stones near Sandy
Haven House and on Mabes gate Farm are matched to Cadw's by name and position. No source read explains the name Hang
Stone Davey, and none is offered. Fenton's view of the Harold names differs between his p. 158 and his p. 176: both are
given as his. Lewis's line on Caradog at St Ismael's is left out (Fenton, p. 176, places that hermit near
Haverfordwest).
Distances from lat/lon (Cadw records; King's Quoit 51.64081, -4.80602; Devil's Quoit, Angle 51.66650, -5.05755; Pembroke
Castle 51.677, -4.921; Haverfordwest 51.8017, -4.9691; Milford Haven centre 51.7142, -5.0427): Sampson Cross to Stackpole
Farm 0.5 mi SE (about 760 m), Stackpole Farm to Stackpole Warren 1.0 mi ESE, Sampson Cross to the Warren 1.4 mi ESE;
Sampson Cross to Pembroke Castle 3.5 mi NNE; the Warren to the King's Quoit 5.0 mi ENE; Sampson Cross to the Devil's
Quoit at Angle 5.5 mi WNW. Harold Stone to Upper Lodge 0.27 mi S (about 430 m), to Hang Stone Davey 2.1 mi E, to Sandy
Haven 4.0 mi S, to Mabesgate 4.9 mi SSW, to Haverfordwest 5.7 mi E; Hang Stone Davey to Haverfordwest 3.6 mi WSW of
the town; Sandy Haven stone to Mabesgate 1.4 mi WSW; Sandy Haven stone to Milford Haven 3.4 mi WNW of the town.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only for
sizes; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix
m38-. No Wikipedia.
Growth, 23 Dec 2026 (batch 25): a section on Higgons Well (PE430, 51.79700, -4.95741), from Cadw’s record, the 1925
Inventory, p. 403, no. 1135A and fig. 330 (OCR also reads 11854 and 380/880; the figure caption and list order give
330 and 1135A), and Lewis (1834), vol. 2, ‘Uzmaston’; new keys m38g-. Distances: 0.6 mi ESE of Haverfordwest centre,
4.1 mi E of Hang Stone Davey. The Inventory gives the Uzmaston church as St David’s and Lewis as St Ismael’s: neither
is used. Uzmaston is in Dungleddy, not Rhos (Lewis), so the well is told as across the Western Cleddau from Rhos.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_SCAN = ("scan on the Internet Archive", "sgan ar yr Internet Archive")
_FEN = ("Richard Fenton (Wellcome Collection copy on the Internet Archive)",
        "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)")
_INVBY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (" + _SCAN[1] + ")")
_LEW = ("Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")")
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
_INV = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), "
_TOUR = "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), "

# page 1 keys
_SA = "m38-cadw-sampson"
_SF = "m38-cadw-stackpolefarm"
_SW = "m38-cadw-warren"
_P1 = ",".join([_SA, _SF, _SW])
_IPE = "m38-inv-stpetrox"
_IEL = "m38-inv-elidyr"
_FST = "m38-fenton-stackpole"
_LST = "m38-lewis-stackpool"
_LPE = "m38-lewis-petrox"
_GSA = "m38-gpc-sais"
# page 2 keys
_HA = "m38-cadw-harold"
_UL = "m38-cadw-upperlodge"
_HD = "m38-cadw-hangstone"
_MB = "m38-cadw-mabesgate"
_SH = "m38-cadw-sandyhaven"
_P2 = ",".join([_HA, _UL, _HD, _MB, _SH])
_IHW = "m38-inv-haroldston"
_IIS = "m38-inv-ishmaels"
_ISK = "m38-inv-skomer"
_FHW = "m38-fenton-haroldston"
_FRO = "m38-fenton-roos"
_FIS = "m38-fenton-ismael"
_FPE = "m38-fenton-perrot"
_LIS = "m38-lewis-ishmaels"
_LWW = "m38-lewis-walton"
_GRH = "m38-gpc-rhos"
_HW = "m38g-cadw-higgonswell"
_IHG = "m38g-inv-higgonswell"
_LUZ = "m38g-lewis-uzmaston"
# reused keys
_GER = "rh-gerald-harold"
_ASC = "b3d-asc-1063"
_LFA = "b3d-lloyd2-fall"
_L63 = "rh-lloyd2-1063"
_LGR = "g34-lloyd-gruffudd"
_GCO = "m34-gpc-coetan"
_GMN = "m16-gpc-maen"
_FS31 = "m31-fenton-stackpole"


def _c(*keys):
    return "[[cite:" + ",".join(keys) + "]]"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources: page 1 ----------
CITES[_SA] = src(
    "Cadw: PE345", "Cadw: PE345", "Sampson Cross Standing Stone, Stackpole and Castlemartin, scheduled monument PE345", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age (about 2300–800 BC), on ground sloping gently to the north-east. It measures 5 ft 6 in high, 4 ft wide and 2 ft thick, and faces north-west. Its back is smooth and rounded and bears cup marks.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar dir sy’n goleddfu’n raddol tua’r gogledd-ddwyrain. Mae’n mesur 5 troedfedd 6 modfedd o uchder, 4 troedfedd o led a 2 droedfedd o drwch, ac yn wynebu’r gogledd-orllewin. Mae ei gefn yn llyfn ac yn grwn ac mae nodau cwpan arno.",
    url=_AM + "131443-sampson-cross-standing-stone-stackpole-and-castlemartin")
CITES[_SF] = src(
    "Cadw: PE346", "Cadw: PE346", "Stackpole Farm Standing Stone, Stackpole and Castlemartin, scheduled monument PE346", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age (about 2300–800 BC), about 2 m high and 1.7 m wide by 0.4 m deep at its base. It stands on a low mound of stones of uncertain origin.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), tua 2 m o uchder ac 1.7 m o led wrth 0.4 m o ddyfnder wrth ei fôn. Saif ar dwmpath isel o gerrig o darddiad ansicr.",
    url=_AM + "131602-stackpole-farm-standing-stone-stackpole-and-castlemartin")
CITES[_SW] = src(
    "Cadw: PE365", "Cadw: PE365", "Stackpole Warren Standing Stone, Stackpole and Castlemartin, scheduled monument PE365", *_CADW,
    "Cadw’s description: a Bronze Age standing stone 1.7 m high, 1.5 m wide and 0.4 m deep. It was reset in 1978 during excavations about its site. These showed that it had been erected on the site of a circular structure that burnt down about 1395 BC, and that it was part of a complex setting of small stones. A cremation was inserted about 940 BC. The site later formed part of an Iron Age and Romano-British settlement or ritual complex.",
    "Disgrifiad Cadw: maen hir o’r Oes Efydd 1.7 m o uchder, 1.5 m o led a 0.4 m o ddyfnder. Fe’i hailosodwyd yn 1978 yn ystod cloddiadau o amgylch ei safle. Dangosodd y rhain iddo gael ei godi ar safle adeilad crwn a losgodd tua 1395 CC, a’i fod yn rhan o drefniant cymhleth o gerrig bach. Rhoddwyd amlosgiad yno tua 940 CC. Yn ddiweddarach daeth y safle yn rhan o anheddiad neu gyfadail defodol o’r Oes Haearn a’r cyfnod Rhufeinig-Brydeinig.",
    url=_AM + "131604-stackpole-warren-standing-stone-stackpole-and-castlemartin")
CITES[_IPE] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1072–1073", "Rhestr CBHC, Penfro, 1925, rhifau 1072–1073",
    _INV + "p. 381, nos. 1072, ‘The Devil’s Quoit or Sampson’s Farm Stone’, and 1073, ‘The Devil’s Quoit or Stackpole Farm Stone’, parish of St. Petrocs", *_INVBY,
    "No. 1072 (lat. 51° 37′ 46″, long. 4° 56′ 35″): ‘On the field known as East Hole Stone (Tithe Schedule, No. 31), appurtenant to Sampson’s Farm, is an erect stone. It rises 6½ feet clear of the ground and is rudely pointed. This is one of the three stones locally known as the Devil’s Quoits. Fenton (Tour, p. 418) records the tradition that the stones met annually “to dance the hay at a place called Sais’s [the Saxon’s] Ford; and then, the dance over, resumed their stations.”—Visited, 26th May, 1922.’ No. 1073 (lat. 51° 37′ 8″, long. 4° 55′ 37″): ‘The second of the Devil’s Quoits is now in the yard of Stackpole Farm. It has a height of some 7 feet above the soil.—Visited, 26th May, 1922. The third stone stands in the parish of Stackpole Elidyr (see No. 1098).’",
    "Rhif 1072 (lledred 51° 37′ 46″, hydred 4° 56′ 35″): ‘On the field known as East Hole Stone (Tithe Schedule, No. 31), appurtenant to Sampson’s Farm, is an erect stone. It rises 6½ feet clear of the ground and is rudely pointed. This is one of the three stones locally known as the Devil’s Quoits. Fenton (Tour, p. 418) records the tradition that the stones met annually “to dance the hay at a place called Sais’s [the Saxon’s] Ford; and then, the dance over, resumed their stations.”—Visited, 26th May, 1922.’ Rhif 1073 (lledred 51° 37′ 8″, hydred 4° 55′ 37″): ‘The second of the Devil’s Quoits is now in the yard of Stackpole Farm. It has a height of some 7 feet above the soil.—Visited, 26th May, 1922. The third stone stands in the parish of Stackpole Elidyr (see No. 1098).’",
    url=_IA + "bwb_KV-186-425")
CITES[_IEL] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1097–1098, 1101", "Rhestr CBHC, Penfro, 1925, rhifau 1097–1098, 1101",
    _INV + "p. 387, nos. 1097, ‘Lort’s Cave Tumulus’, 1098, ‘The Devil’s Quoit’, and 1101, ‘The Parish Church’, parish of Stackpole Elidyr", *_INVBY,
    "No. 1098 (lat. 51° 37′ 4″, long. 4° 55′ 2″): ‘This is an erect stone standing within the prehistoric village of Stackpole Warren, but not marked on the 6 in. Ord. sheet. Its height above the shifting sands is about 6 feet; it tapers to a blunt point, and at present it leans slightly to the west. According to the Pem. Arch. Survey (p. 107) this maenhir is “one of the three stones which are known as ‘Devil’s Quoits’;” the others are in the next parish of St. Petrocs (Nos. 1072–3).—Visited, 18th June, 1922.’ No. 1097, Lort’s Cave Tumulus, a mound that had practically vanished, ‘entered in the county Survey as a small tumulus, within which was discovered an “urn between two stones. Burnt animal bones.”’ No. 1101, the parish church, dedicated to St Teilo (Elidyr, or Eliud), or St James.",
    "Rhif 1098 (lledred 51° 37′ 4″, hydred 4° 55′ 2″): ‘This is an erect stone standing within the prehistoric village of Stackpole Warren, but not marked on the 6 in. Ord. sheet. Its height above the shifting sands is about 6 feet; it tapers to a blunt point, and at present it leans slightly to the west. According to the Pem. Arch. Survey (p. 107) this maenhir is “one of the three stones which are known as ‘Devil’s Quoits’;” the others are in the next parish of St. Petrocs (Nos. 1072–3).—Visited, 18th June, 1922.’ Rhif 1097, Tomen Ogof Lort, twmpath a oedd bron wedi diflannu, ‘entered in the county Survey as a small tumulus, within which was discovered an “urn between two stones. Burnt animal bones.”’ Rhif 1101, eglwys y plwyf, wedi’i chysegru i Sant Teilo (Elidyr, neu Eliud), neu Sant Iago.",
    url=_IA + "bwb_KV-186-425")
CITES[_FST] = src(
    "Fenton, 1811, pp. 416–418", "Fenton, 1811, tt. 416–418",
    _TOUR + "pp. 416–418", *_FEN,
    "Passing through Bosherston, Fenton crosses an arm of the estuary of Stackpole under a tongue of land ‘covered with a strong encampment’; near a small cavern in the limestone, ‘here in digging for a fox, were found human bones and a brazen spear head; and in the morass separating it from the encampment, an old sword with a deer’s horn handle.’ ‘The estuary of Stackpool is the only landing place safe and easy of access, for a great force from Fresh Water West, and therefore may be supposed not to have been unknown to Harold, who is said to have much infested this coast, and to have left behind him rude monuments of his predatory victories; which Giraldus says were very numerous, and inscribed HIC HAROLDUS VICTOR FUIT. There are three upright stones at the distance of about a mile from each other, pointed out here’. ‘One, the most eastward, stands in Stackpool Warren; the other, surmounting a carnedd or stone tumulus, in a field on Stackpool Demesne, known by the name of Horestone Park, perhaps a corruption of Haroldstone; and the third in the same line but still more westerly.’ ‘The one in the sandy burrows, pitched on end like the others, I could distinguish at a distance but did not examine nearer’. ‘The second in order is a great flat mass of limestone, placed erect, about six feet in height above the ground and about five in breadth, and a foot or fourteen inches thick; it is bedded in an elevated circular mound of stones almost sodded over, and merits investigation’. ‘There must be a considerable portion of the stone out of sight, and on that possibly the victor’s vaunting inscription might be found. The third, the tallest of the three, is a stone of a singular coloured serpentine, if one may judge from its grain in a small piece chipped off’.",
    "Wrth fynd trwy Bosherston, mae Fenton yn croesi braich o aber Ystagbwll islaw tafod o dir ‘covered with a strong encampment’; ger ogof fach yn y garreg galch, ‘here in digging for a fox, were found human bones and a brazen spear head; and in the morass separating it from the encampment, an old sword with a deer’s horn handle.’ ‘The estuary of Stackpool is the only landing place safe and easy of access, for a great force from Fresh Water West, and therefore may be supposed not to have been unknown to Harold, who is said to have much infested this coast, and to have left behind him rude monuments of his predatory victories; which Giraldus says were very numerous, and inscribed HIC HAROLDUS VICTOR FUIT. There are three upright stones at the distance of about a mile from each other, pointed out here’. ‘One, the most eastward, stands in Stackpool Warren; the other, surmounting a carnedd or stone tumulus, in a field on Stackpool Demesne, known by the name of Horestone Park, perhaps a corruption of Haroldstone; and the third in the same line but still more westerly.’ ‘The one in the sandy burrows, pitched on end like the others, I could distinguish at a distance but did not examine nearer’. ‘The second in order is a great flat mass of limestone, placed erect, about six feet in height above the ground and about five in breadth, and a foot or fourteen inches thick; it is bedded in an elevated circular mound of stones almost sodded over, and merits investigation’. ‘There must be a considerable portion of the stone out of sight, and on that possibly the victor’s vaunting inscription might be found. The third, the tallest of the three, is a stone of a singular coloured serpentine, if one may judge from its grain in a small piece chipped off’.",
    url=_IA + "b22013179")
CITES[_LST] = src(
    "Lewis, 1834: Stackpool-Elidur", "Lewis, 1834: Stackpool-Elidur",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Stackpool-Elidur’", *_LEW,
    "‘a parish in the hundred of Castlemartin, county of Pembroke, South Wales, 3½ miles (S.) from Pembroke’. ‘The name of this place is derived from the Stack rock at the mouth of the Broad Haven, at the head of which it is situated, in the Bristol channel; and its adjunct from St. Elidur, to whom the original foundation of its church is attributed.’ Stackpool Court, a seat of Earl Cawdor, stands in a deep wooded valley with an artificial lake. ‘On a tongue of land commanding a branch of the Stackpool aestuary there is a strong encampment, near which, in several places, have been found human bones, a brazen spear-head, and an ancient sword, probably memorials of some of those conflicts which frequently took place along this coast, between the natives and the invaders of their country.’",
    "‘a parish in the hundred of Castlemartin, county of Pembroke, South Wales, 3½ miles (S.) from Pembroke’. ‘The name of this place is derived from the Stack rock at the mouth of the Broad Haven, at the head of which it is situated, in the Bristol channel; and its adjunct from St. Elidur, to whom the original foundation of its church is attributed.’ Saif Llys Ystagbwll, un o seddau’r Iarll Cawdor, mewn cwm dwfn coediog â llyn gwneud. ‘On a tongue of land commanding a branch of the Stackpool aestuary there is a strong encampment, near which, in several places, have been found human bones, a brazen spear-head, and an ancient sword, probably memorials of some of those conflicts which frequently took place along this coast, between the natives and the invaders of their country.’",
    url=_IA + "topographicaldic12lewi")
CITES[_LPE] = src(
    "Lewis, 1834: Petrox (St.)", "Lewis, 1834: Petrox (St.)",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Petrox (St.)’", *_LEW,
    "‘a parish in the hundred of Castlemartin, county of Pembroke, South Wales, 3 miles (S. W.) from Pembroke’. ‘This parish, which is also called Llan Pedrog, derives its name from the dedication of its church to St. Pedrog, a British saint, who flourished about the commencement of the seventh century.’ The church ‘is a neat edifice, with a handsome square tower, and is situated on an eminence commanding a pleasing view over the adjacent country.’",
    "‘a parish in the hundred of Castlemartin, county of Pembroke, South Wales, 3 miles (S. W.) from Pembroke’. ‘This parish, which is also called Llan Pedrog, derives its name from the dedication of its church to St. Pedrog, a British saint, who flourished about the commencement of the seventh century.’ Mae’r eglwys ‘is a neat edifice, with a handsome square tower, and is situated on an eminence commanding a pleasing view over the adjacent country.’",
    url=_IA + "topographicaldic12lewi")
CITES[_GSA] = src(
    "GPC: Sais", "GPC: Sais", "Geiriadur Prifysgol Cymru, ‘Sais’", *_GPC,
    "Sais, masculine noun, plural Saeson, borrowed from Latin Saxo: a native of England, one of English descent or nationality; a Saxon (Anglo-Saxon); a (non-Welsh-speaking) English-speaker.",
    "Sais, enw gwrywaidd, lluosog Saeson, benthyciad o’r Lladin Saxo: brodor o Loegr, un o dras neu genedligrwydd Seisnig; Sacson; siaradwr Saesneg (di-Gymraeg).",
    url=_GPCU + "91507", lang="cy")

# ---------- the sources: page 2 ----------
CITES[_HA] = src(
    "Cadw: PE362", "Cadw: PE362", "Harold Stone, The Havens, scheduled monument PE362", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age (about 2300–800 BC), now standing in the garden of the bungalow called St Catherine’s. It measures 5 ft 6 in high, 3 ft 3 in wide and 2 ft 6 in thick.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), sydd bellach yn sefyll yng ngardd y byngalo o’r enw St Catherine’s. Mae’n mesur 5 troedfedd 6 modfedd o uchder, 3 troedfedd 3 modfedd o led a 2 droedfedd 6 modfedd o drwch.",
    url=_AM + "129915-harold-stone-the-havens")
CITES[_UL] = src(
    "Cadw: PE134", "Cadw: PE134", "Standing Stones near Upper Lodge, The Havens, scheduled monument PE134", *_CADW,
    "Cadw’s description: two standing stones, probably of the Bronze Age, set in a hedge bank. The northern stone stands 1.3 m high above the bank and is about 1 m square; the southern stone stands 1.3 m high above the bank and is 1 m wide and 0.6 m thick.",
    "Disgrifiad Cadw: dau faen hir, o’r Oes Efydd yn ôl pob tebyg, wedi’u gosod mewn clawdd. Saif y maen gogleddol 1.3 m o uchder uwchben y clawdd ac mae tua 1 m yn sgwâr; saif y maen deheuol 1.3 m o uchder uwchben y clawdd ac mae’n 1 m o led a 0.6 m o drwch.",
    url=_AM + "131651-standing-stones-near-upper-lodge-the-havens")
CITES[_HD] = src(
    "Cadw: PE078", "Cadw: PE078", "Hang Stone Davey near Lamber Smithy, The Havens, scheduled monument PE078", *_CADW,
    "Cadw’s description: a stone with a cross carved on it, probably medieval, in the hedge bank on the south side of the road. The boulder is upright but slopes back towards the hedge; it is 1 m high, 0.6 m wide and 0.2 m deep, and the cross is incised on its back (north) face.",
    "Disgrifiad Cadw: maen â chroes wedi’i cherfio arno, o’r Oesoedd Canol yn ôl pob tebyg, yn y clawdd ar ochr ddeheuol y ffordd. Mae’r clogfaen yn unionsyth ond yn gogwyddo’n ôl tua’r clawdd; mae’n 1 m o uchder, 0.6 m o led a 0.2 m o ddyfnder, ac mae’r groes wedi’i thorri ar ei wyneb cefn (gogleddol).",
    url=_AM + "129910-hang-stone-davey-near-lamber-smithy-the-havens")
CITES[_MB] = src(
    "Cadw: PE113", "Cadw: PE113", "Standing Stone 290 m South of Mabesgate, St Ishmael’s, scheduled monument PE113", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age, of hard red sandstone, 3 m high, 2.3 m wide and 2 m deep.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg, o dywodfaen coch caled, 3 m o uchder, 2.3 m o led a 2 m o ddyfnder.",
    url=_AM + "131615-standing-stone-290m-south-of-mabesgate-st-ishmaels")
CITES[_SH] = src(
    "Cadw: PE358", "Cadw: PE358", "Standing Stone NNW of Sandy Haven House, St Ishmael’s, scheduled monument PE358", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age, near a hedge in a field north of the road. It measures 6 ft 6 in high, 3 ft broad and 1 ft 8 in thick.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg, ger clawdd mewn cae i’r gogledd o’r ffordd. Mae’n mesur 6 troedfedd 6 modfedd o uchder, 3 troedfedd o led ac 1 droedfedd 8 modfedd o drwch.",
    url=_AM + "131637-standing-stone-nnw-of-sandy-haven-house-st-ishmaels")
CITES[_IHW] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 276–277, 280", "Rhestr CBHC, Penfro, 1925, rhifau 276–277, 280",
    _INV + "pp. 107–108, nos. 276, ‘Haroldston Maenhir’, 277, ‘Cliff Cottage Circle’, and 280, ‘The Parish Church’, parish of Haroldston West", *_INVBY,
    "No. 276 (lat. 51° 47′ 20″, long. 5° 6′ 8″): ‘An erect stone standing about 50 yards south-east of Ord. b.m. 209. 4, on the west side of Haroldston Hill. It has a height above the level of 74 inches, a breadth of 23 inches, and a width of 16 inches. The stone does not appear to have been one of the supporters of a vanished cromlech; but it may have had some connection with the stone circle next described.—Visited, 18th September, 1920.’ The note quotes Fenton, Tour, 158. No. 277 (lat. 51° 47′ 10″, long. 5° 6′ 2″): ‘On the side of the road immediately opposite to Cliff Cottage, and constituting part of the garden walls of Upper Lodge, are numerous boulders which formed a well-defined stone circle. A few years ago they were moved, dressed, and used for walling. The entrance to the circle is said to have faced north-east. The southern portion was still visible about the year 1896 (Pem. Arch. Survey). About 100 yards to the north is the maenhir (No. 276).—Visited, 18th September, 1920.’ No. 280, the parish church, dedicated to St Madog: ‘In a fine of the year 1373 the church is described as that of St. Aidan in Villa Haroldi by the sea (Old Pembroke Families, 64).’",
    "Rhif 276 (lledred 51° 47′ 20″, hydred 5° 6′ 8″): ‘An erect stone standing about 50 yards south-east of Ord. b.m. 209. 4, on the west side of Haroldston Hill. It has a height above the level of 74 inches, a breadth of 23 inches, and a width of 16 inches. The stone does not appear to have been one of the supporters of a vanished cromlech; but it may have had some connection with the stone circle next described.—Visited, 18th September, 1920.’ Mae’r nodyn yn dyfynnu Fenton, Tour, 158. Rhif 277 (lledred 51° 47′ 10″, hydred 5° 6′ 2″): ‘On the side of the road immediately opposite to Cliff Cottage, and constituting part of the garden walls of Upper Lodge, are numerous boulders which formed a well-defined stone circle. A few years ago they were moved, dressed, and used for walling. The entrance to the circle is said to have faced north-east. The southern portion was still visible about the year 1896 (Pem. Arch. Survey). About 100 yards to the north is the maenhir (No. 276).—Visited, 18th September, 1920.’ Rhif 280, eglwys y plwyf, wedi’i chysegru i Sant Madog: ‘In a fine of the year 1373 the church is described as that of St. Aidan in Villa Haroldi by the sea (Old Pembroke Families, 64).’",
    url=_IA + "bwb_KV-186-425")
CITES[_IIS] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1046", "Rhestr CBHC, Penfro, 1925, rhif 1046",
    _INV + "p. 371, no. 1046, ‘Long Stone’, parish of St. Ismaels", *_INVBY,
    "‘(i) (6 in. Ord. Surv. sheet, Pem. 32 S.E.; lat. 51° 43′ 27″, long. 5° 6′ 38″). On Skerryback Farm. Tithe Schedule, No. 520. (ii) ditto (lat. 51° 43′ 53″, long. 5° 7′ 8″). Near Sandy Haven House. Tithe Schedule, No. 477. (iii) ditto (lat. 51° 43′ 28″, long. 5° 8′ 35″). On Mabes [?Mabus] gate Farm. Tithe Schedule, No. 166. Three erect stones which may be early monuments.—Visited, 29th July, 1st October, 28th July, 1920.’",
    "‘(i) (6 in. Ord. Surv. sheet, Pem. 32 S.E.; lat. 51° 43′ 27″, long. 5° 6′ 38″). On Skerryback Farm. Tithe Schedule, No. 520. (ii) ditto (lat. 51° 43′ 53″, long. 5° 7′ 8″). Near Sandy Haven House. Tithe Schedule, No. 477. (iii) ditto (lat. 51° 43′ 28″, long. 5° 8′ 35″). On Mabes [?Mabus] gate Farm. Tithe Schedule, No. 166. Three erect stones which may be early monuments.—Visited, 29th July, 1st October, 28th July, 1920.’",
    url=_IA + "bwb_KV-186-425")
CITES[_ISK] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 286", "Rhestr CBHC, Penfro, 1925, rhif 286",
    _INV + "p. 111, no. 286, ‘Harold Stone’, Skomer Island", *_INVBY,
    "‘An erect stone “about 8 feet high,” 100 yards south-west of North Castle cliff in the north-east corner of the island (Pem. Arch. Survey).’ A footnote explains that on each of the few occasions when the Assistant Inspecting Officer tried to visit Skomer Island he was driven back by bad weather, so the accounts of its antiquities are taken from printed sources.",
    "‘An erect stone “about 8 feet high,” 100 yards south-west of North Castle cliff in the north-east corner of the island (Pem. Arch. Survey).’ Esbonia troednodyn i’r Is-Swyddog Arolygu gael ei yrru’n ôl gan dywydd garw bob tro y ceisiodd ymweld ag Ynys Sgomer, felly cymerwyd yr hanes am ei henebion o ffynonellau printiedig.",
    url=_IA + "bwb_KV-186-425")
CITES[_FHW] = src(
    "Fenton, 1811, pp. 157–158", "Fenton, 1811, tt. 157–158",
    _TOUR + "pp. 157–158", *_FEN,
    "In the parish of Nolton, at Drewson Chapel, ‘The stones that composed the druidical circle were removed in 1740 to build with’. Then, past ‘the church of Haroldstone, pleasantly situated on the edge of a hill’: ‘A little further on I alight to examine a stone pitched on end near the cliff to the right of the road, to try if I could perceive the remains of any thing like characters, on a supposition that this column, as being near the coast, and on the farm of Haroldstone, might have been one of those stones referred to by Giraldus, who says, Harold raised them on the western coast of Wales after he had ravaged it, inscribed, HIC HARALDUS VICTOR FUIT; but though I cleansed it of the minutest lichen that adhered to it, and removed the sod at its base, yet I found nothing that the most visionary antiquary would have tortured into a character of any meaning’. ‘But still it is rather remarkable that there should be so many places called Haroldstone, or at least with Harold prefixed in this county, the most western of Wales. Our pedigrees indeed give us the name of Harold, but subsequent much to the time when the places I refer to were so denominated, so that the places could not be indebted to this Advena in our genealogical annals, but look back to a much more distant period for their origin.’ He goes on to ‘the sands of Broad Haven, of late become a favourite resort for bathing’, ‘not exceeding the distance of seven miles from Haverfordwest’.",
    "Ym mhlwyf Nolton, yn Drewson Chapel, ‘The stones that composed the druidical circle were removed in 1740 to build with’. Yna, heibio i ‘the church of Haroldstone, pleasantly situated on the edge of a hill’: ‘A little further on I alight to examine a stone pitched on end near the cliff to the right of the road, to try if I could perceive the remains of any thing like characters, on a supposition that this column, as being near the coast, and on the farm of Haroldstone, might have been one of those stones referred to by Giraldus, who says, Harold raised them on the western coast of Wales after he had ravaged it, inscribed, HIC HARALDUS VICTOR FUIT; but though I cleansed it of the minutest lichen that adhered to it, and removed the sod at its base, yet I found nothing that the most visionary antiquary would have tortured into a character of any meaning’. ‘But still it is rather remarkable that there should be so many places called Haroldstone, or at least with Harold prefixed in this county, the most western of Wales. Our pedigrees indeed give us the name of Harold, but subsequent much to the time when the places I refer to were so denominated, so that the places could not be indebted to this Advena in our genealogical annals, but look back to a much more distant period for their origin.’ Aiff ymlaen i ‘the sands of Broad Haven, of late become a favourite resort for bathing’, ‘not exceeding the distance of seven miles from Haverfordwest’.",
    url=_IA + "b22013179")
CITES[_FRO] = src(
    "Fenton, 1811, pp. 159–160", "Fenton, 1811, tt. 159–160",
    _TOUR + "pp. 159–160", *_FEN,
    "‘Hence to Little Haven, separated from Broad Haven by a narrow rocky projection’. On the heights of Howelston, above the little valley running up towards Walton West, ‘a strong earth work encampment presents itself, well placed to repel an invading enemy, one of a chain of such posts running across the promontory of Roos from Little Haven on this side to Sandy Haven on the Milford side, being the most accessible inlets either way. Higher up in the country, and in the same line, is Walwyn’s Castle, or in Welsh Castell Gualchmai, where it is recorded that the body of Gualchmai, of a gigantic stature, was dug up in the time of William the Conqueror. This Walwyn was said to be the cousin of Arthur’.",
    "‘Hence to Little Haven, separated from Broad Haven by a narrow rocky projection’. Ar uchelderau Howelston, uwchben y cwm bach sy’n rhedeg i fyny tua Walton West, ‘a strong earth work encampment presents itself, well placed to repel an invading enemy, one of a chain of such posts running across the promontory of Roos from Little Haven on this side to Sandy Haven on the Milford side, being the most accessible inlets either way. Higher up in the country, and in the same line, is Walwyn’s Castle, or in Welsh Castell Gualchmai, where it is recorded that the body of Gualchmai, of a gigantic stature, was dug up in the time of William the Conqueror. This Walwyn was said to be the cousin of Arthur’.",
    url=_IA + "b22013179")
CITES[_FIS] = src(
    "Fenton, 1811, p. 176", "Fenton, 1811, t. 176",
    _TOUR + "p. 176", *_FEN,
    "Leaving St. Ismael’s to the right, Fenton writes that ‘the church now called Haroldstown near Haverfordwest is dedicated to St. Ismael, and most probably went by that name in Caradoc’s time, for I suspect the name of that Haroldstown to be of more modern date, and assumed after the family of Harold came to settle there.’",
    "Wrth adael St. Ismael’s ar y dde, ysgrifenna Fenton fod ‘the church now called Haroldstown near Haverfordwest is dedicated to St. Ismael, and most probably went by that name in Caradoc’s time, for I suspect the name of that Haroldstown to be of more modern date, and assumed after the family of Harold came to settle there.’",
    url=_IA + "b22013179")
CITES[_FPE] = src(
    "Fenton, 1811, p. 226", "Fenton, 1811, t. 226",
    _TOUR + "p. 226", *_FEN,
    "Following the foot of the hill above the Priory marsh at Haverfordwest, Fenton comes ‘to Haroldstone, for three hundred years the residence of one of the greatest families of this county, the Perrotts, who came into the possession of it by a marriage with Alice, daughter and sole heiress of Sir Richard Harold.’",
    "Wrth ddilyn troed y bryn uwchben cors y Priordy yn Hwlffordd, daw Fenton ‘to Haroldstone, for three hundred years the residence of one of the greatest families of this county, the Perrotts, who came into the possession of it by a marriage with Alice, daughter and sole heiress of Sir Richard Harold.’",
    url=_IA + "b22013179")
CITES[_LIS] = src(
    "Lewis, 1834: Ishmael’s (St.)", "Lewis, 1834: Ishmael’s (St.)",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Ishmael’s (St.)’, hundred of Rhos", *_LEW,
    "‘a parish in the hundred of Rhos, county of Pembroke, South Wales, 5½ miles (W. by N.) from Milford, containing 527 inhabitants. It is situated on the northern shore of Milford Haven, and is separated from the parish of Herbrandston by Sandy haven.’ ‘The church is romantically situated in a deep sequestered valley, watered by a small aestuary which falls into Milford Haven, a short distance below it.’ ‘In the village is a remarkable tumulus, but nothing is known of its history, nor does it appear to have been opened.’",
    "‘a parish in the hundred of Rhos, county of Pembroke, South Wales, 5½ miles (W. by N.) from Milford, containing 527 inhabitants. It is situated on the northern shore of Milford Haven, and is separated from the parish of Herbrandston by Sandy haven.’ ‘The church is romantically situated in a deep sequestered valley, watered by a small aestuary which falls into Milford Haven, a short distance below it.’ ‘In the village is a remarkable tumulus, but nothing is known of its history, nor does it appear to have been opened.’",
    url=_IA + "topographicaldic11lewi")
CITES[_LWW] = src(
    "Lewis, 1834: Walton (West)", "Lewis, 1834: Walton (West)",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Walton (West)’", *_LEW,
    "‘a parish in the hundred of Rhos, county of Pembroke, South Wales, 6 miles (W. by S.) from Haverfordwest, containing 411 inhabitants. This parish is situated upon the coast of St. Bride’s bay, by which it is bounded on the west.’ ‘the view over the bay is enlivened by the passing and repassing of vessels.’",
    "‘a parish in the hundred of Rhos, county of Pembroke, South Wales, 6 miles (W. by S.) from Haverfordwest, containing 411 inhabitants. This parish is situated upon the coast of St. Bride’s bay, by which it is bounded on the west.’ ‘the view over the bay is enlivened by the passing and repassing of vessels.’",
    url=_IA + "topographicaldic12lewi")
CITES[_GRH] = src(
    "GPC: rhos (2)", "GPC: rhos (2)", "Geiriadur Prifysgol Cymru, ‘rhos’ (2)", *_GPC,
    "rhos, feminine noun, plural rhosydd, in place names (compare Cornish Rose, Roose, Rouse): a stretch of open (high) uncultivated land, often marshy and covered in heather; (upland) moor, heath(land), down; plain. William Salesbury, 1547: ‘Ros ne rosfa A hethe’; John Davies, 1632: ‘Rhôs, Planities irrigua’.",
    "rhos, enw benywaidd, lluosog rhosydd, mewn enwau lleoedd (cymharer y Gernyweg Rose, Roose, Rouse): ehangder o dir agored (uchel) heb ei drin sydd yn aml yn gorsiog ac yn orchuddiedig â grug; rhostir; gwastadedd. William Salesbury, 1547: ‘Ros ne rosfa A hethe’; John Davies, 1632: ‘Rhôs, Planities irrigua’.",
    url=_GPCU + "90050", lang="cy")

CITES[_HW] = src(
    "Cadw: PE430", "Cadw: PE430", "Higgons Well, Uzmaston, Boulston and Slebech, scheduled monument PE430", *_CADW,
    "Cadw’s description: a holy well, a site of religious significance and of great repute in the medieval period. A rectangular vaulted building of millstone grit, 3 m long, 2.5 m wide and 2 m high to the top of the vault, covers the well, a rectangular pool fed by a stream from the east; the water leaves by an arched entrance on the west side. Against the east gable are the ruined north and east walls of what was probably a small chapel.",
    "Disgrifiad Cadw: ffynnon sanctaidd, safle o arwyddocâd crefyddol ac o fri mawr yn yr Oesoedd Canol. Mae adeilad petryal â chromen, o grut melinfaen, 3 m o hyd, 2.5 m o led a 2 m o uchder i ben y gromen, yn gorchuddio’r ffynnon, pwll petryal a fwydir gan nant o’r dwyrain; mae’r dŵr yn gadael trwy fynedfa fwaog ar yr ochr orllewinol. Yn erbyn y talcen dwyreiniol mae muriau gogleddol a dwyreiniol adfeiliedig yr hyn a oedd, yn ôl pob tebyg, yn gapel bach.",
    url=_AM + "129961-higgons-well-uzmaston-boulston-and-slebech")
CITES[_IHG] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1135A", "Rhestr CBHC, Penfro, 1925, rhif 1135A",
    _INV + "p. 403, no. 1135A, ‘Higgon’s Well’, parish of Uzmaston, with fig. 330, i and ii", *_INVBY,
    "Division V (Miscellaneous—Wells). ‘Higgon’s Well (6 in. Ord. Surv. sheet, Pem. 27 N.E.; lat. 51° 47′ 47″). A farm, a short mile to the south-east of the town of Haverfordwest, where formerly stood a well and well-chapel of great repute and popularity in medieval times, but of which few memories now continue. Fortunately Charles Norris, of Tenby, made two charming sketches of the interior of the well-chapel and of the outlet for the escaping water which we are glad to reproduce.’ Fig. 330: ‘UZMASTON. Higgon’s Well, Haverfordwest (No. 1135a). i. Exterior, showing outlet. ii. Interior of well-chamber.’",
    "Adran V (Amrywiol—Ffynhonnau). ‘Higgon’s Well (6 in. Ord. Surv. sheet, Pem. 27 N.E.; lat. 51° 47′ 47″). A farm, a short mile to the south-east of the town of Haverfordwest, where formerly stood a well and well-chapel of great repute and popularity in medieval times, but of which few memories now continue. Fortunately Charles Norris, of Tenby, made two charming sketches of the interior of the well-chapel and of the outlet for the escaping water which we are glad to reproduce.’ Ffig. 330: ‘UZMASTON. Higgon’s Well, Haverfordwest (No. 1135a). i. Exterior, showing outlet. ii. Interior of well-chamber.’",
    url=_IA + "bwb_KV-186-425")
CITES[_LUZ] = src(
    "Lewis, 1834: Uzmaston", "Lewis, 1834: Uzmaston",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Uzmaston’", *_LEW,
    "‘a parish in the hundred of Dungleddy, county of Pembroke, South Wales’, ‘containing 525 inhabitants. This parish, commonly called “Ismiston,” is situated on the Western Cleddy river, and comprises a moderate extent of enclosed and cultivated land’; ‘the inhabitants are chiefly employed in agriculture.’",
    "‘a parish in the hundred of Dungleddy, county of Pembroke, South Wales’, ‘containing 525 inhabitants. This parish, commonly called “Ismiston,” is situated on the Western Cleddy river, and comprises a moderate extent of enclosed and cultivated land’; ‘the inhabitants are chiefly employed in agriculture.’",
    url=_IA + "topographicaldic12lewi")


# ---------- page 1: the Devil's Quoits of Stackpole ----------
LONG["devils-quoits-of-stackpole"] = _page([
    ("Three standing stones stand in a rough line across the farmland of Stackpole, in the south of the Castlemartin peninsula below Pembroke. They have long been called by one name, the Devil’s Quoits. From west to east they are the Sampson Cross stone, the stone at Stackpole Farm and the stone in Stackpole Warren, and all three are protected by law as scheduled monuments." + _c(_P1, _IPE),
     "Saif tri maen hir mewn llinell fras ar draws tir fferm Ystagbwll, yn ne penrhyn Castell Martin islaw Penfro. Ers amser maith fe’u gelwir wrth un enw, Coetanau’r Diafol (the Devil’s Quoits). O’r gorllewin i’r dwyrain, maen Sampson Cross ydynt, y maen ar Fferm Ystagbwll a’r maen yng Nghwningar Ystagbwll, ac mae’r tri wedi’u gwarchod gan y gyfraith fel henebion cofrestredig." + _c(_P1, _IPE)),
    ("Cadw dates them to the Bronze Age, about 2300–800 BC. One of them, the Warren stone, has been excavated, and the dig dated a burnt round building on its site to about 1395 BC, more than two thousand years before the Harold with whom Fenton later linked the stones." + _c(_P1, _SW),
     "Mae Cadw yn eu dyddio i’r Oes Efydd, tua 2300–800 CC. Cloddiwyd un ohonynt, maen y Gwningar, a dyddiodd y cloddio adeilad crwn llosgedig ar ei safle i tua 1395 CC, fwy na dwy fil o flynyddoedd cyn yr Harold y cysylltodd Fenton y meini ag ef yn ddiweddarach." + _c(_P1, _SW)),
    ("|| Kind | Bronze Age standing stones: three single stones known together as the Devil’s Quoits" + _c(_P1, _IPE),
     "|| Math | Meini hirion o’r Oes Efydd: tri maen unigol a elwir gyda’i gilydd yn Goetanau’r Diafol" + _c(_P1, _IPE)),
    ("|| Monuments | Sampson Cross Standing Stone (PE345); Stackpole Farm Standing Stone (PE346); Stackpole Warren Standing Stone (PE365)" + _c(_P1),
     "|| Henebion | Maen Hir Sampson Cross (PE345); Maen Hir Fferm Ystagbwll (PE346); Maen Hir Cwningar Ystagbwll (PE365)" + _c(_P1)),
    ("|| Where | Stackpole, in the community of Stackpole and Castlemartin, south Pembrokeshire, about 3½ miles south of Pembroke" + _c(_P1, _LST),
     "|| Ble | Ystagbwll, yng nghymuned Ystagbwll a Chastell Martin, de Sir Benfro, tua 3½ milltir i’r de o Benfro" + _c(_P1, _LST)),
    ("|| Date | Bronze Age, about 2300–800 BC (Cadw); at the Warren, a burnt round building of about 1395 BC and a cremation of about 940 BC" + _c(_P1, _SW),
     "|| Dyddiad | Yr Oes Efydd, tua 2300–800 CC (Cadw); yn y Gwningar, adeilad crwn a losgwyd tua 1395 CC ac amlosgiad o tua 940 CC" + _c(_P1, _SW)),
    ("|| Tallest | Stackpole Farm, about 2 m (Cadw), some 7 feet (1925 Inventory)" + _c(_SF, _IPE),
     "|| Talaf | Fferm Ystagbwll, tua 2 m (Cadw), rhyw 7 troedfedd (Rhestr 1925)" + _c(_SF, _IPE)),
    ("|| Other names | The Devil’s Quoit or Sampson’s Farm Stone; the Devil’s Quoit or Stackpole Farm Stone; the Devil’s Quoit (1925); Horestone Park, the field of the middle stone (Fenton, 1811)" + _c(_IPE, _IEL, _FST),
     "|| Enwau eraill | The Devil’s Quoit or Sampson’s Farm Stone; the Devil’s Quoit or Stackpole Farm Stone; the Devil’s Quoit (1925); Horestone Park, cae’r maen canol (Fenton, 1811)" + _c(_IPE, _IEL, _FST)),
    ("|| Excavated | Stackpole Warren, with the stone reset in 1978 (Cadw)" + _c(_SW),
     "|| Cloddiwyd | Cwningar Ystagbwll, a’r maen wedi’i ailosod yn 1978 (Cadw)" + _c(_SW)),

    ("## Where Are the Devil’s Quoits?",
     "## Ble Mae Coetanau’r Diafol?"),
    ("Stackpole lies on the south coast of Pembrokeshire, between Bosherston and Freshwater East. Samuel Lewis, in 1834, explained the name of the parish of Stackpole Elidor: it ‘is derived from the Stack rock at the mouth of the Broad Haven, at the head of which it is situated, in the Bristol channel; and its adjunct from St. Elidur, to whom the original foundation of its church is attributed.’ This Broad Haven is the bay at Stackpole, not the larger village of the same name on St Brides Bay." + _c(_LST),
     "Mae Ystagbwll ar arfordir deheuol Sir Benfro, rhwng Bosherston a Freshwater East. Esboniodd Samuel Lewis, yn 1834, enw plwyf Stackpole Elidor: ‘is derived from the Stack rock at the mouth of the Broad Haven, at the head of which it is situated, in the Bristol channel; and its adjunct from St. Elidur, to whom the original foundation of its church is attributed.’ Y bae yn Ystagbwll yw’r Broad Haven hwn, nid y pentref mwy o’r un enw ar Fae Sain Ffraid (Aberllydan)." + _c(_LST)),
    ("The three stones stand across two old parishes. The Royal Commission, which listed the monuments of Pembrokeshire in 1925, put the Sampson’s Farm stone and the Stackpole Farm stone in the parish of St Petrox, and the Warren stone in the parish of Stackpole Elidyr. Lewis wrote that St Petrox ‘is also called Llan Pedrog’ and took its name from the dedication of its church to St Pedrog, ‘a British saint, who flourished about the commencement of the seventh century’. The Commission gave the church of Stackpole Elidyr as dedicated to St Teilo (Elidyr, or Eliud), or St James." + _c(_IPE, _IEL, _LPE),
     "Saif y tri maen mewn dau hen blwyf. Rhoddodd y Comisiwn Brenhinol, a restrodd henebion Sir Benfro yn 1925, faen Fferm Sampson a maen Fferm Ystagbwll ym mhlwyf St Petrox, a maen y Gwningar ym mhlwyf Stackpole Elidyr. Ysgrifennodd Lewis fod St Petrox ‘is also called Llan Pedrog’ a’i fod yn cymryd ei enw o gysegru ei eglwys i Sant Pedrog, ‘a British saint, who flourished about the commencement of the seventh century’. Rhoddodd y Comisiwn eglwys Stackpole Elidyr fel un wedi’i chysegru i Sant Teilo (Elidyr, neu Eliud), neu Sant Iago." + _c(_IPE, _IEL, _LPE)),
    ("Measured on the map from Cadw’s positions, the Sampson Cross stone is the westernmost. The Stackpole Farm stone is half a mile to its south-east, about 760 metres away, and the Warren stone is a mile further east-south-east, 1.4 miles from Sampson Cross. Pembroke Castle is 3.5 miles north-north-east of the Sampson Cross stone." + _c(_P1),
     "O’u mesur ar y map o safleoedd Cadw, maen Sampson Cross yw’r mwyaf gorllewinol. Mae maen Fferm Ystagbwll hanner milltir i’r de-ddwyrain ohono, tua 760 metr i ffwrdd, a maen y Gwningar filltir ymhellach i’r dwyrain-de-ddwyrain, 1.4 milltir o Sampson Cross. Mae Castell Penfro 3.5 milltir i’r gogledd-gogledd-ddwyrain o faen Sampson Cross." + _c(_P1)),
    ("Richard Fenton, the Pembrokeshire historian who toured the county for his book of 1811, gave the same order. ‘There are three upright stones at the distance of about a mile from each other’, he wrote. ‘One, the most eastward, stands in Stackpool Warren; the other, surmounting a carnedd or stone tumulus, in a field on Stackpool Demesne, known by the name of Horestone Park, perhaps a corruption of Haroldstone; and the third in the same line but still more westerly.’" + _c(_FST),
     "Rhoddodd Richard Fenton, hanesydd Sir Benfro a deithiodd y sir ar gyfer ei lyfr yn 1811, yr un drefn. ‘There are three upright stones at the distance of about a mile from each other’, ysgrifennodd. ‘One, the most eastward, stands in Stackpool Warren; the other, surmounting a carnedd or stone tumulus, in a field on Stackpool Demesne, known by the name of Horestone Park, perhaps a corruption of Haroldstone; and the third in the same line but still more westerly.’" + _c(_FST)),

    ("## The Sampson Cross Stone",
     "## Maen Sampson Cross"),
    ("The western stone stands on ground that slopes gently to the north-east. Cadw records it as 5 ft 6 in high, 4 ft wide and 2 ft thick, facing north-west. Its back is smooth and rounded, and it bears cup marks, the small round hollows found pecked into some prehistoric stones." + _c(_SA),
     "Saif y maen gorllewinol ar dir sy’n goleddfu’n raddol tua’r gogledd-ddwyrain. Mae Cadw yn ei gofnodi’n 5 troedfedd 6 modfedd o uchder, 4 troedfedd o led a 2 droedfedd o drwch, yn wynebu’r gogledd-orllewin. Mae ei gefn yn llyfn ac yn grwn, ac mae nodau cwpan arno, y pantiau bach crwn a geir wedi’u naddu ar rai meini cynhanesyddol." + _c(_SA)),
    ("The Royal Commission visited it on 26 May 1922 and named it ‘The Devil’s Quoit or Sampson’s Farm Stone’. ‘On the field known as East Hole Stone (Tithe Schedule, No. 31), appurtenant to Sampson’s Farm, is an erect stone. It rises 6½ feet clear of the ground and is rudely pointed.’ The field name was taken from the tithe map, the great survey of field names and owners made parish by parish in the nineteenth century." + _c(_IPE),
     "Ymwelodd y Comisiwn Brenhinol ag ef ar 26 Mai 1922 a’i enwi’n ‘The Devil’s Quoit or Sampson’s Farm Stone’. ‘On the field known as East Hole Stone (Tithe Schedule, No. 31), appurtenant to Sampson’s Farm, is an erect stone. It rises 6½ feet clear of the ground and is rudely pointed.’ Daeth enw’r cae o’r map degwm, yr arolwg mawr o enwau caeau a’u perchnogion a wnaed fesul plwyf yn y bedwaredd ganrif ar bymtheg." + _c(_IPE)),
    ("This was the stone that Fenton placed furthest west, and he examined it himself. ‘The third, the tallest of the three,’ he wrote, ‘is a stone of a singular coloured serpentine, if one may judge from its grain in a small piece chipped off, the principal part being so incrusted with a minute lichen that it is difficult perfectly to ascertain its quality.’ The 1925 figure of 6½ feet makes it a little taller than the 6 feet the Commission gave for the Warren stone." + _c(_FST, _IPE, _IEL),
     "Hwn oedd y maen a roddodd Fenton bellaf i’r gorllewin, a’i archwilio ei hun. ‘The third, the tallest of the three,’ ysgrifennodd, ‘is a stone of a singular coloured serpentine, if one may judge from its grain in a small piece chipped off, the principal part being so incrusted with a minute lichen that it is difficult perfectly to ascertain its quality.’ Mae ffigur 1925 o 6½ troedfedd yn ei wneud ychydig yn dalach na’r 6 troedfedd a roddodd y Comisiwn i faen y Gwningar." + _c(_FST, _IPE, _IEL)),

    ("## The Stackpole Farm Stone and Its Mound",
     "## Maen Fferm Ystagbwll a’i Dwmpath"),
    ("The middle stone is the broadest of the three. Cadw records it as about 2 m high and 1.7 m wide by 0.4 m deep at its base, a flat slab rather than a pillar, and notes that it stands on a low mound of stones of uncertain origin." + _c(_SF),
     "Y maen canol yw’r lletaf o’r tri. Mae Cadw yn ei gofnodi’n tua 2 m o uchder ac 1.7 m o led wrth 0.4 m o ddyfnder wrth ei fôn, slab gwastad yn hytrach na philer, ac yn nodi ei fod yn sefyll ar dwmpath isel o gerrig o darddiad ansicr." + _c(_SF)),
    ("Fenton’s middle stone stood on just such a mound. ‘The second in order is a great flat mass of limestone, placed erect, about six feet in height above the ground and about five in breadth, and a foot or fourteen inches thick; it is bedded in an elevated circular mound of stones almost sodded over, and merits investigation’. His six feet by five by a foot or more sits close to Cadw’s 2 m by 1.7 m by 0.4 m, and his ‘mound of stones’ to Cadw’s low mound." + _c(_FST, _SF),
     "Safai maen canol Fenton ar dwmpath o’r fath. ‘The second in order is a great flat mass of limestone, placed erect, about six feet in height above the ground and about five in breadth, and a foot or fourteen inches thick; it is bedded in an elevated circular mound of stones almost sodded over, and merits investigation’. Mae ei chwe throedfedd wrth bump wrth droedfedd a mwy yn agos at 2 m wrth 1.7 m wrth 0.4 m Cadw, a’i ‘mound of stones’ at dwmpath isel Cadw." + _c(_FST, _SF)),
    ("Fenton called the mound ‘a carnedd or stone tumulus’, using the Cymraeg (Welsh) word carnedd, a cairn. The Royal Commission wrote in 1922 that ‘The second of the Devil’s Quoits is now in the yard of Stackpole Farm. It has a height of some 7 feet above the soil.’" + _c(_FST, _IPE),
     "Galwodd Fenton y twmpath yn ‘a carnedd or stone tumulus’, gan ddefnyddio’r gair Cymraeg carnedd. Ysgrifennodd y Comisiwn Brenhinol yn 1922: ‘The second of the Devil’s Quoits is now in the yard of Stackpole Farm. It has a height of some 7 feet above the soil.’" + _c(_FST, _IPE)),
    ("This is the stone whose field Fenton knew as Horestone Park, ‘perhaps a corruption of Haroldstone’, and it was this stone above all that set him thinking of Harold. ‘From its name and position so near this principal estuary,’ he wrote, ‘there is reason to suppose it may have reference to the ravaging invader, whose stone trophies Giraldus mentions, as existing on many parts of the coast in his time. There must be a considerable portion of the stone out of sight, and on that possibly the victor’s vaunting inscription might be found.’" + _c(_FST),
     "Dyma’r maen y gwyddai Fenton am ei gae fel Horestone Park, ‘perhaps a corruption of Haroldstone’, a’r maen hwn yn anad dim a’i gwnaeth i feddwl am Harold. ‘From its name and position so near this principal estuary,’ ysgrifennodd, ‘there is reason to suppose it may have reference to the ravaging invader, whose stone trophies Giraldus mentions, as existing on many parts of the coast in his time. There must be a considerable portion of the stone out of sight, and on that possibly the victor’s vaunting inscription might be found.’" + _c(_FST)),

    ("## The Stackpole Warren Stone and What the Dig Found",
     "## Maen Cwningar Ystagbwll a’r Hyn a Gafwyd wrth Gloddio"),
    ("The eastern stone stands in Stackpole Warren, the sandy ground above the coast. Cadw records it as 1.7 m high, 1.5 m wide and 0.4 m deep. It is the stone whose story is known best, because it was dug. During excavations about its site the stone was reset in 1978." + _c(_SW),
     "Saif y maen dwyreiniol yng Nghwningar Ystagbwll, y tir tywodlyd uwchben yr arfordir. Mae Cadw yn ei gofnodi’n 1.7 m o uchder, 1.5 m o led a 0.4 m o ddyfnder. Hwn yw’r maen yr adwaenir ei stori orau, am iddo gael ei gloddio. Yn ystod cloddiadau o amgylch ei safle ailosodwyd y maen yn 1978." + _c(_SW)),
    ("The excavations showed that the stone had been raised on the site of a circular structure that burnt down about 1395 BC, and that it was part of a complex setting of small stones. About 940 BC a cremation was placed in the site. Long afterwards the place became part of an Iron Age and Romano-British settlement or ritual complex. So the ground about this one stone was in use, by Cadw’s record, from the middle of the Bronze Age into the time of Rome." + _c(_SW),
     "Dangosodd y cloddiadau fod y maen wedi’i godi ar safle adeilad crwn a losgodd tua 1395 CC, a’i fod yn rhan o drefniant cymhleth o gerrig bach. Tua 940 CC rhoddwyd amlosgiad yn y safle. Ymhell wedyn daeth y lle yn rhan o anheddiad neu gyfadail defodol o’r Oes Haearn a’r cyfnod Rhufeinig-Brydeinig. Felly roedd y tir o amgylch y maen unigol hwn yn cael ei ddefnyddio, yn ôl cofnod Cadw, o ganol yr Oes Efydd hyd oes Rhufain." + _c(_SW)),
    ("The Royal Commission had already seen that the stone stood among older remains. In June 1922 it described ‘an erect stone standing within the prehistoric village of Stackpole Warren, but not marked on the 6 in. Ord. sheet. Its height above the shifting sands is about 6 feet; it tapers to a blunt point, and at present it leans slightly to the west.’ It quoted the Pembrokeshire Archaeological Survey for the stone being ‘one of the three stones which are known as “Devil’s Quoits”’." + _c(_IEL),
     "Roedd y Comisiwn Brenhinol eisoes wedi gweld bod y maen yn sefyll ymhlith olion hŷn. Ym Mehefin 1922 disgrifiodd ‘an erect stone standing within the prehistoric village of Stackpole Warren, but not marked on the 6 in. Ord. sheet. Its height above the shifting sands is about 6 feet; it tapers to a blunt point, and at present it leans slightly to the west.’ Dyfynnodd Arolwg Archaeolegol Sir Benfro fod y maen yn ‘one of the three stones which are known as “Devil’s Quoits”’." + _c(_IEL)),
    ("Fenton never reached it. ‘The one in the sandy burrows, pitched on end like the others, I could distinguish at a distance but did not examine nearer’. The Commission saw it leaning slightly to the west in 1922; it was reset in 1978." + _c(_FST, _IEL, _SW),
     "Ni chyrhaeddodd Fenton ef. ‘The one in the sandy burrows, pitched on end like the others, I could distinguish at a distance but did not examine nearer’. Gwelodd y Comisiwn ef yn gogwyddo ychydig tua’r gorllewin yn 1922; fe’i hailosodwyd yn 1978." + _c(_FST, _IEL, _SW)),
    ("Nearby, in the same parish, the Commission listed a vanished mound above Lort’s Cave, ‘entered in the county Survey as a small tumulus, within which was discovered an “urn between two stones. Burnt animal bones.”’ The urn held burnt animal bones; the one dated burial beside these stones is the cremation placed at the Warren about 940 BC." + _c(_IEL, _SW),
     "Gerllaw, yn yr un plwyf, rhestrodd y Comisiwn dwmpath diflanedig uwchben Ogof Lort, ‘entered in the county Survey as a small tumulus, within which was discovered an “urn between two stones. Burnt animal bones.”’ Esgyrn anifeiliaid wedi’u llosgi oedd yn yr wrn; yr unig gladdedigaeth ddyddiedig wrth y meini hyn yw’r amlosgiad a roddwyd yn y Gwningar tua 940 CC." + _c(_IEL, _SW)),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates the Warren stone to the Bronze Age outright and the other two as probably Bronze Age, in the span of about 2300–800 BC. The dig at the Warren puts flesh on that date: the round building that burnt about 1395 BC, the stone raised on its site with a setting of smaller stones about it, and the burial added more than four centuries later." + _c(_P1),
     "Mae Cadw yn dyddio maen y Gwningar i’r Oes Efydd yn bendant a’r ddau arall i’r Oes Efydd yn ôl pob tebyg, yn y cyfnod tua 2300–800 CC. Mae’r cloddio yn y Gwningar yn rhoi cnawd ar y dyddiad hwnnw: yr adeilad crwn a losgodd tua 1395 CC, y maen a godwyd ar ei safle â threfniant o gerrig llai o’i gwmpas, a’r gladdedigaeth a ychwanegwyd dros bedair canrif yn ddiweddarach." + _c(_P1)),
    ("The people who raised them were the Britons of the Bronze Age, who lived on this coast and, as the Warren shows, burned and buried their dead here. They chose big stones: the Stackpole Farm slab, 1.7 m wide at the base, is limestone by Fenton’s account, the rock of this southern shore, and Fenton took the Sampson’s Farm stone for serpentine." + _c(_SW, _SF, _FST),
     "Y bobl a’u cododd oedd Brythoniaid yr Oes Efydd, a oedd yn byw ar yr arfordir hwn ac, fel y dengys y Gwningar, yn llosgi ac yn claddu eu meirw yma. Dewisasant feini mawr: mae slab Fferm Ystagbwll, 1.7 m o led wrth ei fôn, yn garreg galch yn ôl Fenton, craig y glannau deheuol hyn, a thybiodd Fenton mai serpentin oedd maen Fferm Sampson." + _c(_SW, _SF, _FST)),
    ("The cup marks on the back of the Sampson Cross stone are their work too. Cadw records the marks but gives no meaning for them, and none is offered here." + _c(_SA),
     "Eu gwaith hwy hefyd yw’r nodau cwpan ar gefn maen Sampson Cross. Mae Cadw yn cofnodi’r nodau ond heb roi ystyr iddynt, ac ni chynigir yr un yma." + _c(_SA)),

    ("## Why Are They Called the Devil’s Quoits?",
     "## Pam y Gelwir Hwy’n Goetanau’r Diafol?"),
    ("A quoit is a flat ring or disc thrown at a mark in an old game. Cymraeg borrowed the word as coetan, and Geiriadur Prifysgol Cymru, the great dictionary of the language, records coeten Arthur as a name for ancient monuments like the cromlechs, said to have been thrown by Arthur. Across Wales great stones carry the name of a giant thrower." + _c(_GCO),
     "Modrwy neu ddisgen wastad a deflir at nod mewn hen gêm yw coetan. Benthyciodd y Gymraeg y gair o’r Saesneg quoit, ac mae Geiriadur Prifysgol Cymru yn cofnodi coeten Arthur fel enw ar henebion hynafol tebyg i’r cromlechi, y dywedid i Arthur eu taflu. Ar draws Cymru mae meini mawr yn dwyn enw taflwr cawraidd." + _c(_GCO)),
    ("South of Milford Haven the thrower was the Devil. The Royal Commission wrote of ‘the three stones locally known as the Devil’s Quoits’, and gave each stone the name. The tomb at Angle, 5.5 miles west-north-west of the Sampson Cross stone, is also called the Devil’s Quoit, and 5 miles east-north-east of the Warren stands the King’s Quoit at Manorbier." + _c(_IPE, _IEL, _P1, "m31-inv-angle"),
     "I’r de o Aberdaugleddau, y Diafol oedd y taflwr. Ysgrifennodd y Comisiwn Brenhinol am ‘the three stones locally known as the Devil’s Quoits’, a rhoi’r enw i bob maen. Gelwir y beddrod yn Angl, 5.5 milltir i’r gorllewin-gogledd-orllewin o faen Sampson Cross, yn Devil’s Quoit hefyd, a 5 milltir i’r dwyrain-gogledd-ddwyrain o’r Gwningar saif Coetan y Brenin ym Maenorbŷr." + _c(_IPE, _IEL, _P1, "m31-inv-angle")),
    ("Fenton recorded the story told of the three. ‘A vulgar tradition is, that these three stones on a certain day meet and come down to dance the hay at a place near called Sais’s, that is the Saxon’s Ford; and then, their dance over, resume their stations.’ The Royal Commission repeated the story in 1925, saying the stones met annually." + _c(_FS31, _IPE),
     "Cofnododd Fenton y stori a adroddid am y tri. ‘A vulgar tradition is, that these three stones on a certain day meet and come down to dance the hay at a place near called Sais’s, that is the Saxon’s Ford; and then, their dance over, resume their stations.’ Ailadroddodd y Comisiwn Brenhinol y stori yn 1925, gan ddweud bod y meini’n cwrdd yn flynyddol." + _c(_FS31, _IPE)),
    ("The name of the ford is Cymraeg. Sais means an Englishman, a Saxon, an English-speaker; Fenton gave it as ‘the Saxon’s Ford’. So the dancing stones go down to a place whose name was given in Cymraeg, in the south of the county." + _c(_GSA, _FST),
     "Cymraeg yw enw’r rhyd. Ystyr Sais yw un o Loegr, Sacson, siaradwr Saesneg; rhoddodd Fenton ef fel ‘the Saxon’s Ford’. Felly mae’r meini sy’n dawnsio’n mynd i lawr at le a enwyd yn Gymraeg, yn ne’r sir." + _c(_GSA, _FST)),

    ("## Harold and the Estuary of Stackpole",
     "## Harold ac Aber Ystagbwll"),
    ("Fenton came to the stones by the estuary. Below Bosherston he crossed ‘an arm of the estuary of Stackpool, under a tongue of land covered with a strong encampment’. There, he wrote, ‘in digging for a fox, were found human bones and a brazen spear head; and in the morass separating it from the encampment, an old sword with a deer’s horn handle.’" + _c(_FST),
     "Daeth Fenton at y meini ar hyd yr aber. Islaw Bosherston croesodd ‘an arm of the estuary of Stackpool, under a tongue of land covered with a strong encampment’. Yno, ysgrifennodd, ‘in digging for a fox, were found human bones and a brazen spear head; and in the morass separating it from the encampment, an old sword with a deer’s horn handle.’" + _c(_FST)),
    ("Lewis repeated these finds in 1834 and called them ‘probably memorials of some of those conflicts which frequently took place along this coast, between the natives and the invaders of their country.’ Fenton went further and named one invader. ‘The estuary of Stackpool’, he wrote, ‘is the only landing place safe and easy of access, for a great force from Fresh Water West, and therefore may be supposed not to have been unknown to Harold, who is said to have much infested this coast, and to have left behind him rude monuments of his predatory victories; which Giraldus says were very numerous, and inscribed HIC HAROLDUS VICTOR FUIT.’" + _c(_LST, _FST),
     "Ailadroddodd Lewis y darganfyddiadau hyn yn 1834 a’u galw’n ‘probably memorials of some of those conflicts which frequently took place along this coast, between the natives and the invaders of their country.’ Aeth Fenton ymhellach ac enwi un goresgynnwr. ‘The estuary of Stackpool’, ysgrifennodd, ‘is the only landing place safe and easy of access, for a great force from Fresh Water West, and therefore may be supposed not to have been unknown to Harold, who is said to have much infested this coast, and to have left behind him rude monuments of his predatory victories; which Giraldus says were very numerous, and inscribed HIC HAROLDUS VICTOR FUIT.’" + _c(_LST, _FST)),
    ("Giraldus is Gerald of Wales. Writing in the 1190s, he told how Harold went through every part of Wales on foot with light-armed men, and that ‘many stones may be found in Wales bearing this inscription: “HIC VICTOR FUIT HAROLDUS”’, here Harold conquered. Gerald did not name Stackpole, and no stone with those words is known to survive." + _c(_GER),
     "Giraldus yw Gerallt Gymro. Gan ysgrifennu yn y 1190au, adroddodd fel yr aeth Harold trwy bob rhan o Gymru ar droed gyda gwŷr arfau ysgafn, a bod ‘llawer maen yng Nghymru â’r arysgrif hon arno: “HIC VICTOR FUIT HAROLDUS”’, yma y gorchfygodd Harold. Nid enwodd Gerallt Ystagbwll, ac ni wyddys am yr un maen â’r geiriau hynny wedi goroesi." + _c(_GER)),

    ("## Gruffudd ap Llywelyn, King Over All the Welsh",
     "## Gruffudd ap Llywelyn, Brenin ar Holl Gymry"),
    ("The Harold of these stories is the Earl Harold who made war in 1063 on Gruffudd ap Llywelyn, king of all Wales. Gruffudd had become king of Gwynedd and Powys in 1039, beaten a Mercian army at Rhyd y Groes on the Severn, and in 1055 made himself master of the whole of Wales. Allied with Ælfgar of Mercia, he was safe from attack until the end of 1062." + _c(_LGR, _LFA),
     "Yr Harold yn y straeon hyn yw’r Iarll Harold a ryfelodd yn 1063 yn erbyn Gruffudd ap Llywelyn, brenin Cymru gyfan. Roedd Gruffudd wedi dod yn frenin Gwynedd a Phowys yn 1039, wedi trechu byddin o Fersia yn Rhyd y Groes ar Hafren, ac yn 1055 wedi’i wneud ei hun yn feistr ar Gymru gyfan. Mewn cynghrair ag Ælfgar o Fersia, roedd yn ddiogel rhag ymosodiad hyd ddiwedd 1062." + _c(_LGR, _LFA)),
    ("In the spring of 1063 Harold sailed from Bristol in a fleet round the greater part of Wales, while his brother Tostig came by land. The men of Deheubarth, the southern kingdom in which Pembrokeshire lay, gave Harold hostages. Gruffudd was driven from one hiding place to another, and on 5 August 1063 he was slain by his own men." + _c(_ASC, _L63, _LFA),
     "Yng ngwanwyn 1063 hwyliodd Harold o Fryste mewn llynges o amgylch y rhan fwyaf o Gymru, tra daeth ei frawd Tostig dros y tir. Rhoddodd gwŷr Deheubarth, y deyrnas ddeheuol yr oedd Sir Benfro ynddi, wystlon i Harold. Gyrrwyd Gruffudd o un lloches i’r llall, ac ar 5 Awst 1063 fe’i lladdwyd gan ei wŷr ei hun." + _c(_ASC, _L63, _LFA)),
    ("Even the English chronicler gave the Welsh king his due: ‘He was king over all the Welsh nation.’ That is the war Gerald remembered when he wrote of Harold’s stones, and Fenton carried Gerald’s words to the stones of Stackpole." + _c(_ASC, _GER),
     "Rhoddodd hyd yn oed y croniclydd Seisnig ei haeddiant i’r brenin Cymreig: ‘Roedd yn frenin dros holl genedl y Cymry.’ Dyna’r rhyfel a gofiai Gerallt pan ysgrifennodd am feini Harold, a chariodd Fenton eiriau Gerallt at feini Ystagbwll." + _c(_ASC, _GER)),
    ("The stones themselves are far older. The round building at the Warren burnt about 1395 BC, some two thousand four hundred years before Harold’s fleet sailed. Fenton read the name of the middle stone’s field, Horestone Park, as Haroldstone; the stones were raised by the Britons of the Bronze Age." + _c(_SW, _FST),
     "Mae’r meini eu hunain yn llawer hŷn. Llosgodd yr adeilad crwn yn y Gwningar tua 1395 CC, rhyw ddwy fil a phedwar cant o flynyddoedd cyn i lynges Harold hwylio. Darllenodd Fenton enw cae’r maen canol, Horestone Park, fel Haroldstone; Brythoniaid yr Oes Efydd a gododd y meini." + _c(_SW, _FST)),

    ("## The Stones Among the Standing Stones of Pembrokeshire",
     "## Y Meini ymhlith Meini Hirion Sir Benfro"),
    ("Pembrokeshire is rich in standing stones, from the moors below Preseli to the shores of the Haven. North of the Haven, in Rhos, another stone carries Harold’s name: the Harold Stone above Broad Haven on St Brides Bay, where Fenton cleaned off the lichen in search of the same Latin words, and found none." + _c(_FST),
     "Mae Sir Benfro yn gyfoethog mewn meini hirion, o’r rhosydd islaw’r Preseli i lannau’r Aberdaugleddau. I’r gogledd o’r hafan, yn Rhos, mae maen arall yn dwyn enw Harold: Maen Harold uwchben Aberllydan ar Fae Sain Ffraid, lle glanhaodd Fenton y cen oddi arno i chwilio am yr un geiriau Lladin, heb gael dim." + _c(_FST)),
    ("In Gwent, Harold’s Stones at Trellech carry his name too, three great stones in a row. In Pembrokeshire the Long Stone near Milford Haven, the Waun Lwyd pair in Mynachlog-ddu and the stones of Maenclochog belong to the same age as the Devil’s Quoits. The Cymraeg name for all of them is maen hir, long stone, plural meini hirion." + _c(_GMN),
     "Yng Ngwent, mae Cerrig Harold yn Nhryleg yn dwyn ei enw hefyd, tri maen mawr mewn rhes. Yn Sir Benfro mae’r Maen Hir ger Aberdaugleddau, pâr Waun Lwyd ym Mynachlog-ddu a meini Maenclochog yn perthyn i’r un oes â Choetanau’r Diafol. Yr enw Cymraeg ar bob un ohonynt yw maen hir, lluosog meini hirion." + _c(_GMN)),

    ("## Three Stones and One Story",
     "## Tri Maen ac Un Stori"),
    ("The Devil’s Quoits are three stones in a line across the land above the estuary of Stackpole: the pointed stone of Sampson’s Farm with the cup marks on its back, the broad limestone slab on its mound at Stackpole Farm, and the Warren stone in the sands, raised on the ashes of a round building of about 1395 BC and given a burial of about 940 BC. The people of the Bronze Age raised them; the people of later ages gave them names." + _c(_P1, _FST),
     "Tri maen mewn llinell ar draws y tir uwchben aber Ystagbwll yw Coetanau’r Diafol: maen pigfain Fferm Sampson â’r nodau cwpan ar ei gefn, y slab llydan o garreg galch ar ei dwmpath ar Fferm Ystagbwll, a maen y Gwningar yn y tywod, a godwyd ar ludw adeilad crwn o tua 1395 CC ac a gafodd gladdedigaeth tua 940 CC. Pobl yr Oes Efydd a’u cododd; pobl yr oesoedd diweddarach a roddodd enwau iddynt." + _c(_P1, _FST)),
    ("The Devil threw them as quoits; they come down on a certain day to dance the hay at the Saxon’s Ford; Fenton read Harold’s name in the name of one field, Harold who sailed round Wales against Gruffudd ap Llywelyn, king over all the Welsh nation. Fenton dug at none of them and found no inscription, and the stones keep the story of their own age, told in the ashes and the setting of small stones found at the Warren in 1978." + _c(_FS31, _FST, _ASC, _SW),
     "Taflodd y Diafol hwy fel coetanau; dônt i lawr ar ddiwrnod arbennig i ddawnsio’r hay yn Rhyd y Sais; darllenodd Fenton enw Harold yn enw un cae, yr Harold a hwyliodd o amgylch Cymru yn erbyn Gruffudd ap Llywelyn, brenin dros holl genedl y Cymry. Ni chloddiodd Fenton wrth yr un ohonynt ac ni chafodd arysgrif, ac mae’r meini’n cadw stori eu hoes eu hunain, a adroddir yn y lludw a’r trefniant o gerrig bach a gafwyd yn y Gwningar yn 1978." + _c(_FS31, _FST, _ASC, _SW)),

    ("-> place-harold-stone-and-the-stones-of-rhos.html | The Harold Stone and the Standing Stones of Rhos",
     "-> place-harold-stone-and-the-stones-of-rhos.html | Maen Harold a Meini Hirion Rhos"),
    ("-> place-devils-quoit-and-the-tombs-of-the-haven.html | The Devil’s Quoit Tomb at Angle and the Tombs of the Haven",
     "-> place-devils-quoit-and-the-tombs-of-the-haven.html | Beddrod Coetan y Diafol yn Angl a Beddrodau’r Hafan"),
    ("-> place-kings-quoit-manorbier.html | The King’s Quoit, Manorbier",
     "-> place-kings-quoit-manorbier.html | Coetan y Brenin, Maenorbŷr"),
    ("-> place-harolds-stones-trellech.html | Harold’s Stones, Trellech",
     "-> place-harolds-stones-trellech.html | Cerrig Harold, Tryleg"),
    ("-> place-standing-stones-of-maenclochog.html | The Standing Stones of Maenclochog",
     "-> place-standing-stones-of-maenclochog.html | Meini Hirion Maenclochog"),
    ("-> place-standing-stones-of-mynachlog-ddu.html | The Standing Stones of Mynachlog-ddu",
     "-> place-standing-stones-of-mynachlog-ddu.html | Meini Hirion Mynachlog-ddu"),
    ("-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, King of All Wales",
     "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, Brenin Cymru Gyfan"),
    ("-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Harold’s War on Gruffudd ap Llywelyn, 1063",
     "-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Rhyfel Harold yn erbyn Gruffudd ap Llywelyn, 1063"),
    ("-> person-gerallt-gymro.html | Gerald of Wales",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> person-teilo.html | Saint Teilo",
     "-> person-teilo.html | Sant Teilo"),
    ("-> place-penally-cross-knightston-and-llan.html | The Penally Cross, the Knightston Stone and Llan",
     "-> place-penally-cross-knightston-and-llan.html | Croes Penalun, Maen Knightston a Llan"),
    ("-> town-pembroke.html | The Town of Pembroke",
     "-> town-pembroke.html | Tref Penfro"),
])


# ---------- page 2: the Harold Stone and the standing stones of Rhos ----------
LONG["harold-stone-and-the-stones-of-rhos"] = _page([
    ("Rhos is the old cantref of Dyfed between the Western Cleddau and St Brides Bay, running south to the northern shore of Milford Haven. Five of its prehistoric and early stones are protected by law: the Harold Stone above Broad Haven, the pair of stones near Upper Lodge, the cross-carved Hang Stone Davey near Lamber, and two great standing stones in the parish of St Ishmael’s, south of Mabesgate and near Sandy Haven. Just across the Western Cleddau, beside Haverfordwest, a sixth protected site keeps a later story: Higgon’s Well, a holy well of great repute in the Middle Ages." + _c(_P2, _LWW, _LIS, _HW),
     "Rhos yw hen gantref Dyfed rhwng Cleddau Wen a Bae Sain Ffraid, yn ymestyn i’r de at lan ogleddol Aberdaugleddau. Mae pump o’i meini cynhanesyddol a chynnar wedi’u gwarchod gan y gyfraith: Maen Harold uwchben Aberllydan, y pâr o feini ger Upper Lodge, Hang Stone Davey a’i groes gerfiedig ger Lamber, a dau faen hir mawr ym mhlwyf Llanisan-yn-Rhos, i’r de o Mabesgate a ger Sandy Haven. Yr ochr draw i Gleddau Wen, ger Hwlffordd, mae chweched safle gwarchodedig yn cadw stori ddiweddarach: Higgon’s Well, ffynnon sanctaidd o fri mawr yn yr Oesoedd Canol." + _c(_P2, _LWW, _LIS, _HW)),
    ("Cadw dates the standing stones as probably Bronze Age, about 2300–800 BC, and the cross on the Hang Stone as probably medieval. The Harold Stone carries the name of the English earl who made war on Gruffudd ap Llywelyn in 1063; the stone is far older than its name." + _c(_P2, _ASC),
     "Mae Cadw yn dyddio’r meini hirion i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, a’r groes ar yr Hang Stone i’r Oesoedd Canol yn ôl pob tebyg. Mae Maen Harold yn dwyn enw’r iarll Seisnig a ryfelodd yn erbyn Gruffudd ap Llywelyn yn 1063; mae’r maen yn llawer hŷn na’i enw." + _c(_P2, _ASC)),
    ("|| Kind | Bronze Age standing stones (four sites, one a pair) and a cross-carved stone; a medieval holy well, Higgon’s Well" + _c(_P2, _HW),
     "|| Math | Meini hirion o’r Oes Efydd (pedwar safle, un yn bâr) a maen â chroes wedi’i cherfio arno; ffynnon sanctaidd ganoloesol, Higgon’s Well" + _c(_P2, _HW)),
    ("|| Monuments | Harold Stone, The Havens (PE362); Standing Stones near Upper Lodge (PE134); Hang Stone Davey near Lamber Smithy (PE078); Standing Stone 290 m South of Mabesgate (PE113); Standing Stone NNW of Sandy Haven House (PE358); Higgons Well, Uzmaston, Boulston and Slebech (PE430)" + _c(_P2, _HW),
     "|| Henebion | Maen Harold, The Havens (PE362); Meini Hirion ger Upper Lodge (PE134); Hang Stone Davey ger Gefail Lamber (PE078); Maen Hir 290 m i’r De o Mabesgate (PE113); Maen Hir i’r Gogledd-gogledd-orllewin o Sandy Haven House (PE358); Higgons Well, Uzmaston, Boulston a Slebets (PE430)" + _c(_P2, _HW)),
    ("|| Where | The Havens (Broad Haven and Lamber) and St Ishmael’s, in Rhos, west Pembrokeshire; Higgon’s Well in Uzmaston, by Haverfordwest, across the Western Cleddau" + _c(_P2, _HW, _LUZ),
     "|| Ble | The Havens (Aberllydan a Lamber) a Llanisan-yn-Rhos, yn Rhos, gorllewin Sir Benfro; Higgon’s Well yn Uzmaston, ger Hwlffordd, yr ochr draw i Gleddau Wen" + _c(_P2, _HW, _LUZ)),
    ("|| Date | Standing stones probably Bronze Age, about 2300–800 BC; the cross probably medieval (Cadw); Higgon’s Well of great repute in the medieval period (Cadw)" + _c(_P2, _HW),
     "|| Dyddiad | Meini hirion o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC; y groes o’r Oesoedd Canol yn ôl pob tebyg (Cadw); Higgon’s Well o fri mawr yn yr Oesoedd Canol (Cadw)" + _c(_P2, _HW)),
    ("|| Tallest | Mabesgate, 3 m high, 2.3 m wide and 2 m deep, of hard red sandstone (Cadw)" + _c(_MB),
     "|| Talaf | Mabesgate, 3 m o uchder, 2.3 m o led a 2 m o ddyfnder, o dywodfaen coch caled (Cadw)" + _c(_MB)),
    ("|| Other names | Haroldston Maenhir (the Harold Stone, 1925); Long Stone (Sandy Haven House and Mabes gate Farm, 1925); Higgon’s Well (1925; Cadw: Higgons Well)" + _c(_IHW, _IIS, _IHG),
     "|| Enwau eraill | Haroldston Maenhir (Maen Harold, 1925); Long Stone (Sandy Haven House a Fferm Mabes gate, 1925); Higgon’s Well (1925; Cadw: Higgons Well)" + _c(_IHW, _IIS, _IHG)),

    ("## Where Is Rhos?",
     "## Ble Mae Rhos?"),
    ("Rhos is a Cymraeg (Welsh) word for open land: Geiriadur Prifysgol Cymru gives moor, heath, down and plain, and compares the Cornish place names Rose and Roose. Fenton wrote it the old English way, ‘the promontory of Roos’, and the Royal Commission in 1925 still placed the churches of the district in the rural deanery of Roose." + _c(_GRH, _FRO, _IHW),
     "Gair Cymraeg am dir agored yw rhos: mae Geiriadur Prifysgol Cymru yn rhoi rhostir, gwastadedd a thir uchel heb ei drin, ac yn cymharu’r enwau lleoedd Cernyweg Rose a Roose. Ysgrifennodd Fenton ef yn yr hen ffordd Saesneg, ‘the promontory of Roos’, ac roedd y Comisiwn Brenhinol yn 1925 yn dal i osod eglwysi’r ardal yn neoniaeth wledig Roose." + _c(_GRH, _FRO, _IHW)),
    ("In 1834 Samuel Lewis set both Walton West, on St Brides Bay, and St Ishmael’s, on Milford Haven, ‘in the hundred of Rhos’. Walton West, he wrote, ‘is situated upon the coast of St. Bride’s bay, by which it is bounded on the west’, and ‘the view over the bay is enlivened by the passing and repassing of vessels.’ St Ishmael’s ‘is situated on the northern shore of Milford Haven, and is separated from the parish of Herbrandston by Sandy haven.’" + _c(_LWW, _LIS),
     "Yn 1834 gosododd Samuel Lewis Walton West, ar Fae Sain Ffraid, a Llanisan-yn-Rhos, ar Aberdaugleddau, ill dau ‘in the hundred of Rhos’. Mae Walton West, ysgrifennodd, ‘is situated upon the coast of St. Bride’s bay, by which it is bounded on the west’, ac ‘the view over the bay is enlivened by the passing and repassing of vessels.’ Mae Llanisan ‘is situated on the northern shore of Milford Haven, and is separated from the parish of Herbrandston by Sandy haven.’" + _c(_LWW, _LIS)),
    ("The stones of this page stand at both ends of that land. Fenton saw a chain of earthwork camps ‘running across the promontory of Roos from Little Haven on this side to Sandy Haven on the Milford side, being the most accessible inlets either way.’ The Harold Stone and the Upper Lodge pair stand above Broad Haven, beside Little Haven, at the northern end; the Sandy Haven and Mabesgate stones stand by the Haven at the southern end, 4 and 4.9 miles from the Harold Stone." + _c(_FRO, _P2),
     "Saif meini’r dudalen hon ar ddau ben y tir hwnnw. Gwelodd Fenton gadwyn o wersylloedd pridd ‘running across the promontory of Roos from Little Haven on this side to Sandy Haven on the Milford side, being the most accessible inlets either way.’ Saif Maen Harold a phâr Upper Lodge uwchben Aberllydan, ger Aber Bach, yn y pen gogleddol; saif meini Sandy Haven a Mabesgate ger yr hafan yn y pen deheuol, 4 a 4.9 milltir o Faen Harold." + _c(_FRO, _P2)),
    ("Between them, Hang Stone Davey stands near Lamber, 2.1 miles east of the Harold Stone and 3.6 miles west-south-west of Haverfordwest. The Sandy Haven stone is 3.4 miles west-north-west of the town of Milford Haven, and the Mabesgate stone 1.4 miles further west-south-west." + _c(_P2),
     "Rhyngddynt, saif Hang Stone Davey ger Lamber, 2.1 milltir i’r dwyrain o Faen Harold a 3.6 milltir i’r gorllewin-de-orllewin o Hwlffordd. Mae maen Sandy Haven 3.4 milltir i’r gorllewin-gogledd-orllewin o dref Aberdaugleddau, a maen Mabesgate 1.4 milltir ymhellach i’r gorllewin-de-orllewin." + _c(_P2)),

    ("## The Harold Stone at Broad Haven",
     "## Maen Harold yn Aberllydan"),
    ("The Harold Stone now stands in the garden of the bungalow called St Catherine’s. Cadw records it as 5 ft 6 in high, 3 ft 3 in wide and 2 ft 6 in thick, and dates it as probably Bronze Age." + _c(_HA),
     "Saif Maen Harold bellach yng ngardd y byngalo o’r enw St Catherine’s. Mae Cadw yn ei gofnodi’n 5 troedfedd 6 modfedd o uchder, 3 troedfedd 3 modfedd o led a 2 droedfedd 6 modfedd o drwch, ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg." + _c(_HA)),
    ("The Royal Commission listed it in 1925 as ‘Haroldston Maenhir’, in the parish of Haroldston West, using the Cymraeg word maen hir for a standing stone. It described ‘An erect stone standing about 50 yards south-east of Ord. b.m. 209. 4, on the west side of Haroldston Hill. It has a height above the level of 74 inches, a breadth of 23 inches, and a width of 16 inches.’ Its figures differ from Cadw’s, and each is given here as its own." + _c(_IHW, _GMN, _HA),
     "Rhestrodd y Comisiwn Brenhinol ef yn 1925 fel ‘Haroldston Maenhir’, ym mhlwyf Haroldston West, gan ddefnyddio’r gair Cymraeg maen hir. Disgrifiodd ‘An erect stone standing about 50 yards south-east of Ord. b.m. 209. 4, on the west side of Haroldston Hill. It has a height above the level of 74 inches, a breadth of 23 inches, and a width of 16 inches.’ Mae ei ffigurau’n wahanol i rai Cadw, a rhoddir pob un yma fel ei eiddo ei hun." + _c(_IHW, _GMN, _HA)),
    ("The Commission’s officer visited it on 18 September 1920 and judged that ‘The stone does not appear to have been one of the supporters of a vanished cromlech; but it may have had some connection with the stone circle next described.’ That circle stood just to the south, and its story belongs to the next stones on this page." + _c(_IHW),
     "Ymwelodd swyddog y Comisiwn ag ef ar 18 Medi 1920 a barnu: ‘The stone does not appear to have been one of the supporters of a vanished cromlech; but it may have had some connection with the stone circle next described.’ Safai’r cylch hwnnw ychydig i’r de, ac mae ei stori’n perthyn i’r meini nesaf ar y dudalen hon." + _c(_IHW)),

    ("## Fenton’s Search for Harold’s Words",
     "## Chwilio Fenton am Eiriau Harold"),
    ("Richard Fenton came this way on the tour he published in 1811, past ‘the church of Haroldstone, pleasantly situated on the edge of a hill’. ‘A little further on’, he wrote, ‘I alight to examine a stone pitched on end near the cliff to the right of the road, to try if I could perceive the remains of any thing like characters, on a supposition that this column, as being near the coast, and on the farm of Haroldstone, might have been one of those stones referred to by Giraldus, who says, Harold raised them on the western coast of Wales after he had ravaged it, inscribed, HIC HARALDUS VICTOR FUIT’." + _c(_FHW),
     "Daeth Richard Fenton y ffordd hon ar y daith a gyhoeddodd yn 1811, heibio i ‘the church of Haroldstone, pleasantly situated on the edge of a hill’. ‘A little further on’, ysgrifennodd, ‘I alight to examine a stone pitched on end near the cliff to the right of the road, to try if I could perceive the remains of any thing like characters, on a supposition that this column, as being near the coast, and on the farm of Haroldstone, might have been one of those stones referred to by Giraldus, who says, Harold raised them on the western coast of Wales after he had ravaged it, inscribed, HIC HARALDUS VICTOR FUIT’." + _c(_FHW)),
    ("He worked hard at it. ‘But though I cleansed it of the minutest lichen that adhered to it, and removed the sod at its base, yet I found nothing that the most visionary antiquary would have tortured into a character of any meaning’. The Royal Commission quoted these words under its entry for Haroldston Maenhir in 1925, and so tied Fenton’s stone to this one." + _c(_FHW, _IHW),
     "Gweithiodd yn galed wrthi. ‘But though I cleansed it of the minutest lichen that adhered to it, and removed the sod at its base, yet I found nothing that the most visionary antiquary would have tortured into a character of any meaning’. Dyfynnodd y Comisiwn Brenhinol y geiriau hyn dan ei gofnod am Haroldston Maenhir yn 1925, a thrwy hynny glymu maen Fenton wrth hwn." + _c(_FHW, _IHW)),
    ("Gerald of Wales, writing in the 1190s, had said that Harold went through every part of Wales on foot with light-armed men, and that ‘many stones may be found in Wales bearing this inscription: “HIC VICTOR FUIT HAROLDUS”’. He named no place for them, and no such stone is known to survive. Fenton tried the same idea on the Devil’s Quoits of Stackpole, south of the Haven, and found no letters there either." + _c(_GER, _FST),
     "Roedd Gerallt Gymro, gan ysgrifennu yn y 1190au, wedi dweud i Harold fynd trwy bob rhan o Gymru ar droed gyda gwŷr arfau ysgafn, a bod ‘llawer maen yng Nghymru â’r arysgrif hon arno: “HIC VICTOR FUIT HAROLDUS”’. Nid enwodd le iddynt, ac ni wyddys am yr un maen o’r fath wedi goroesi. Profodd Fenton yr un syniad ar Goetanau’r Diafol yn Ystagbwll, i’r de o’r hafan, ac ni chafodd lythrennau yno chwaith." + _c(_GER, _FST)),

    ("## Gruffudd ap Llywelyn and Harold’s War",
     "## Gruffudd ap Llywelyn a Rhyfel Harold"),
    ("Harold’s war was fought against the greatest Welsh king of his century. Gruffudd ap Llywelyn became king of Gwynedd and Powys in 1039 and in 1055 became master of the whole of Wales; with his ally Ælfgar he marched on Hereford and took it. The English Chronicle, no friend of his, wrote at his death: ‘He was king over all the Welsh nation.’" + _c(_LGR, _ASC),
     "Ymladdwyd rhyfel Harold yn erbyn brenin Cymreig mwyaf ei ganrif. Daeth Gruffudd ap Llywelyn yn frenin Gwynedd a Phowys yn 1039 ac yn 1055 daeth yn feistr ar Gymru gyfan; gyda’i gynghreiriad Ælfgar ymdeithiodd ar Henffordd a’i chipio. Ysgrifennodd Cronicl y Saeson, nad oedd yn gyfaill iddo, ar ei farwolaeth: ‘Roedd yn frenin dros holl genedl y Cymry.’" + _c(_LGR, _ASC)),
    ("After a winter raid on Gruffudd’s court at Rhuddlan, straight after the Christmas of 1062, Harold came again in the spring of 1063. He sailed from Bristol at the end of May in a fleet round the greater part of Wales, and the men of Deheubarth gave him hostages; his brother Tostig came by land. Gruffudd was driven from one hiding place to another, and fell at the hands of his own men on 5 August 1063." + _c(_LFA, _L63, _ASC),
     "Wedi cyrch gaeaf ar lys Gruffudd yn Rhuddlan, yn syth wedi Nadolig 1062, daeth Harold eto yng ngwanwyn 1063. Hwyliodd o Fryste ddiwedd Mai mewn llynges o amgylch y rhan fwyaf o Gymru, a rhoddodd gwŷr Deheubarth wystlon iddo; daeth ei frawd Tostig dros y tir. Gyrrwyd Gruffudd o un lloches i’r llall, a syrthiodd dan law ei wŷr ei hun ar 5 Awst 1063." + _c(_LFA, _L63, _ASC)),
    ("Gerald’s words about Harold’s stones kept the memory of that war alive, and Fenton went looking for them on the coast of Rhos. The Harold Stone itself had then been standing for two thousand years and more; the name was given later." + _c(_GER, _FHW, _HA),
     "Cadwodd geiriau Gerallt am feini Harold gof y rhyfel hwnnw’n fyw, ac aeth Fenton i chwilio amdanynt ar arfordir Rhos. Roedd Maen Harold ei hun wedi sefyll erbyn hynny ers dwy fil o flynyddoedd a mwy; rhoddwyd yr enw yn ddiweddarach." + _c(_GER, _FHW, _HA)),

    ("## Where Did the Harold Name Come From?",
     "## O Ble Daeth Enw Harold?"),
    ("The stone takes its name from the parish and farm of Haroldston West, and that name is old. The Royal Commission found that ‘In a fine of the year 1373 the church is described as that of St. Aidan in Villa Haroldi by the sea’: the township of Harold by the sea. The church was dedicated to St Madog when the Commission visited it in 1920." + _c(_IHW),
     "Mae’r maen yn cymryd ei enw o blwyf a fferm Haroldston West, ac mae’r enw hwnnw’n hen. Cafodd y Comisiwn Brenhinol fod ‘In a fine of the year 1373 the church is described as that of St. Aidan in Villa Haroldi by the sea’: trefgordd Harold ger y môr. Roedd yr eglwys wedi’i chysegru i Sant Madog pan ymwelodd y Comisiwn â hi yn 1920." + _c(_IHW)),
    ("Fenton was struck by how many such names there were. ‘But still it is rather remarkable’, he wrote, ‘that there should be so many places called Haroldstone, or at least with Harold prefixed in this county, the most western of Wales.’ Here he thought the places older than any family of the name: ‘Our pedigrees indeed give us the name of Harold, but subsequent much to the time when the places I refer to were so denominated’." + _c(_FHW),
     "Trawyd Fenton gan nifer yr enwau o’r fath. ‘But still it is rather remarkable’, ysgrifennodd, ‘that there should be so many places called Haroldstone, or at least with Harold prefixed in this county, the most western of Wales.’ Yma tybiai fod y lleoedd yn hŷn nag unrhyw deulu o’r enw: ‘Our pedigrees indeed give us the name of Harold, but subsequent much to the time when the places I refer to were so denominated’." + _c(_FHW)),
    ("Of the other Haroldston, beside Haverfordwest, he took the opposite view. That church, he wrote, ‘is dedicated to St. Ismael’, and ‘I suspect the name of that Haroldstown to be of more modern date, and assumed after the family of Harold came to settle there.’ Later in his tour he told how the Perrots came to that house ‘by a marriage with Alice, daughter and sole heiress of Sir Richard Harold.’ Both views are Fenton’s own, and he gave them for two different places." + _c(_FIS, _FPE),
     "Am yr Haroldston arall, ger Hwlffordd, cymerodd y farn groes. Mae’r eglwys honno, ysgrifennodd, ‘is dedicated to St. Ismael’, ac ‘I suspect the name of that Haroldstown to be of more modern date, and assumed after the family of Harold came to settle there.’ Yn ddiweddarach yn ei daith adroddodd sut y daeth y Perrotiaid i’r tŷ hwnnw ‘by a marriage with Alice, daughter and sole heiress of Sir Richard Harold.’ Barn Fenton ei hun yw’r ddwy, a rhoddodd hwy am ddau le gwahanol." + _c(_FIS, _FPE)),
    ("Off the coast of Rhos another stone bears the same name. The Royal Commission listed a ‘Harold Stone’ on Skomer Island, ‘An erect stone “about 8 feet high,” 100 yards south-west of North Castle cliff in the north-east corner of the island’. Its officer was driven back from Skomer by bad weather on each try, so the entry was taken from the Pembrokeshire Archaeological Survey." + _c(_ISK),
     "Oddi ar arfordir Rhos mae maen arall yn dwyn yr un enw. Rhestrodd y Comisiwn Brenhinol ‘Harold Stone’ ar Ynys Sgomer, ‘An erect stone “about 8 feet high,” 100 yards south-west of North Castle cliff in the north-east corner of the island’. Gyrrwyd ei swyddog yn ôl o Sgomer gan dywydd garw bob tro y ceisiodd, felly cymerwyd y cofnod o Arolwg Archaeolegol Sir Benfro." + _c(_ISK)),

    ("## The Stones by Upper Lodge and the Lost Circle",
     "## Y Meini ger Upper Lodge a’r Cylch Coll"),
    ("About 430 metres south of the Harold Stone, a quarter of a mile, two more standing stones are set in a hedge bank near Upper Lodge. Cadw records the northern stone as 1.3 m high above the bank and about 1 m square, and the southern as 1.3 m high above the bank, 1 m wide and 0.6 m thick. Both are probably Bronze Age." + _c(_UL, _HA),
     "Tua 430 metr i’r de o Faen Harold, chwarter milltir, mae dau faen hir arall wedi’u gosod mewn clawdd ger Upper Lodge. Mae Cadw yn cofnodi’r maen gogleddol yn 1.3 m o uchder uwchben y clawdd a thua 1 m yn sgwâr, a’r deheuol yn 1.3 m o uchder uwchben y clawdd, 1 m o led a 0.6 m o drwch. Mae’r ddau o’r Oes Efydd yn ôl pob tebyg." + _c(_UL, _HA)),
    ("The same ground once held a stone circle. In 1920 the Royal Commission recorded the Cliff Cottage Circle: ‘On the side of the road immediately opposite to Cliff Cottage, and constituting part of the garden walls of Upper Lodge, are numerous boulders which formed a well-defined stone circle. A few years ago they were moved, dressed, and used for walling. The entrance to the circle is said to have faced north-east.’" + _c(_IHW),
     "Roedd cylch cerrig ar yr un tir ar un adeg. Yn 1920 cofnododd y Comisiwn Brenhinol Gylch Cliff Cottage: ‘On the side of the road immediately opposite to Cliff Cottage, and constituting part of the garden walls of Upper Lodge, are numerous boulders which formed a well-defined stone circle. A few years ago they were moved, dressed, and used for walling. The entrance to the circle is said to have faced north-east.’" + _c(_IHW)),
    ("‘The southern portion was still visible about the year 1896’, the entry goes on, ‘About 100 yards to the north is the maenhir (No. 276)’, the Harold Stone. So in the nineteenth century the Harold Stone had a circle of stones beside it, and the Commission thought the two might belong together. Cadw’s two stones near Upper Lodge stand in the same place, and they are the stones scheduled there." + _c(_IHW, _UL),
     "‘The southern portion was still visible about the year 1896’, medd y cofnod, ‘About 100 yards to the north is the maenhir (No. 276)’, Maen Harold. Felly yn y bedwaredd ganrif ar bymtheg roedd cylch o gerrig wrth ochr Maen Harold, a thybiai’r Comisiwn y gallai’r ddau berthyn i’w gilydd. Saif dau faen Cadw ger Upper Lodge yn yr un lle, a hwy yw’r meini cofrestredig yno." + _c(_IHW, _UL)),
    ("It was not the only circle in Rhos to go into walls. A little to the north, in the parish of Nolton, Fenton wrote of Drewson Chapel that ‘The stones that composed the druidical circle were removed in 1740 to build with’." + _c(_FHW),
     "Nid hwn oedd yr unig gylch yn Rhos i fynd yn waliau. Ychydig i’r gogledd, ym mhlwyf Nolton, ysgrifennodd Fenton am Drewson Chapel fod ‘The stones that composed the druidical circle were removed in 1740 to build with’." + _c(_FHW)),

    ("## Hang Stone Davey",
     "## Hang Stone Davey"),
    ("Near Lamber Smithy, in the hedge bank on the south side of the road, stands a stone of another kind. Cadw records a boulder 1 m high, 0.6 m wide and 0.2 m deep, upright but sloping back towards the hedge, with a cross incised on its back, the north face. Cadw dates the carving as probably medieval." + _c(_HD),
     "Ger Gefail Lamber, yn y clawdd ar ochr ddeheuol y ffordd, saif maen o fath arall. Mae Cadw yn cofnodi clogfaen 1 m o uchder, 0.6 m o led a 0.2 m o ddyfnder, yn unionsyth ond yn gogwyddo’n ôl tua’r clawdd, â chroes wedi’i thorri ar ei gefn, yr wyneb gogleddol. Mae Cadw yn dyddio’r cerfio i’r Oesoedd Canol yn ôl pob tebyg." + _c(_HD)),
    ("!! mon-hang-stone-davey", "!! mon-hang-stone-davey"),
    ("It is the one Christian monument of Rhos on this page, cut on a stone many centuries after the standing stones were raised. The name Hang Stone Davey is recorded by Cadw; none of the sources read for this page tells its story, and none is made up here." + _c(_HD, _P2),
     "Hon yw’r unig heneb Gristnogol yn Rhos ar y dudalen hon, wedi’i thorri ar faen ganrifoedd lawer wedi codi’r meini hirion. Cadw sy’n cofnodi’r enw Hang Stone Davey; nid yw’r un o’r ffynonellau a ddarllenwyd ar gyfer y dudalen hon yn adrodd ei stori, ac ni ddyfeisir un yma." + _c(_HD, _P2)),

    ("## Higgon’s Well by Haverfordwest",
     "## Higgon’s Well ger Hwlffordd"),
    ("From Hang Stone Davey the land runs east to the Western Cleddau and the town of Haverfordwest. Just across the river, 0.6 miles east-south-east of the centre of the town and 4.1 miles east of Hang Stone Davey, is a monument of another kind: Higgons Well, as Cadw spells it, a holy well protected by law as a scheduled monument. Cadw records it as a site of religious significance and of great repute in the medieval period." + _c(_HW, _HD),
     "O Hang Stone Davey mae’r tir yn rhedeg tua’r dwyrain at Gleddau Wen a thref Hwlffordd. Yr ochr draw i’r afon, 0.6 milltir i’r dwyrain-de-ddwyrain o ganol y dref a 4.1 milltir i’r dwyrain o Hang Stone Davey, mae heneb o fath arall: Higgons Well, fel y’i sillefir gan Cadw, ffynnon sanctaidd a warchodir gan y gyfraith fel heneb gofrestredig. Mae Cadw yn ei chofnodi fel safle o arwyddocâd crefyddol ac o fri mawr yn yr Oesoedd Canol." + _c(_HW, _HD)),
    ("The well stands in the parish of Uzmaston, which lies outside Rhos. Samuel Lewis set it in 1834 ‘in the hundred of Dungleddy’, and wrote: ‘This parish, commonly called “Ismiston,” is situated on the Western Cleddy river, and comprises a moderate extent of enclosed and cultivated land’." + _c(_LUZ, _IHG),
     "Saif y ffynnon ym mhlwyf Uzmaston, sydd y tu allan i Rhos. Fe’i gosododd Samuel Lewis yn 1834 ‘in the hundred of Dungleddy’, sef cantref Daugleddau, ac ysgrifennodd: ‘This parish, commonly called “Ismiston,” is situated on the Western Cleddy river, and comprises a moderate extent of enclosed and cultivated land’." + _c(_LUZ, _IHG)),
    ("A rectangular vaulted building of millstone grit covers the well. Cadw records it as 3 metres long, 2.5 metres wide and 2 metres high to the top of the vault. Inside is a rectangular pool, fed by a stream from the east, and the water leaves by an arched entrance on the west side. Against the east gable stand the ruined north and east walls of what was probably a small chapel." + _c(_HW),
     "Mae adeilad petryal â chromen, o grut melinfaen, yn gorchuddio’r ffynnon. Mae Cadw yn ei gofnodi’n 3 metr o hyd, 2.5 metr o led a 2 fetr o uchder i ben y gromen. Y tu mewn mae pwll petryal, a fwydir gan nant o’r dwyrain, ac mae’r dŵr yn gadael trwy fynedfa fwaog ar yr ochr orllewinol. Yn erbyn y talcen dwyreiniol saif muriau gogleddol a dwyreiniol adfeiliedig yr hyn a oedd, yn ôl pob tebyg, yn gapel bach." + _c(_HW)),
    ("The Royal Commission listed it in 1925 as Higgon’s Well, among the wells of Pembrokeshire: ‘A farm, a short mile to the south-east of the town of Haverfordwest, where formerly stood a well and well-chapel of great repute and popularity in medieval times, but of which few memories now continue.’" + _c(_IHG),
     "Rhestrodd y Comisiwn Brenhinol hi yn 1925 fel Higgon’s Well, ymysg ffynhonnau Sir Benfro: ‘A farm, a short mile to the south-east of the town of Haverfordwest, where formerly stood a well and well-chapel of great repute and popularity in medieval times, but of which few memories now continue.’" + _c(_IHG)),
    ("In place of a long description, the Commission printed two drawings. ‘Fortunately Charles Norris, of Tenby, made two charming sketches of the interior of the well-chapel and of the outlet for the escaping water which we are glad to reproduce.’ They appear as its figure 330: the exterior, showing the outlet, and the interior of the well-chamber. Norris’s two subjects are the two parts that Cadw’s record describes: the vaulted house over the pool, and the opening on the west where the water leaves." + _c(_IHG, _HW),
     "Yn lle disgrifiad hir, argraffodd y Comisiwn ddau lun. ‘Fortunately Charles Norris, of Tenby, made two charming sketches of the interior of the well-chapel and of the outlet for the escaping water which we are glad to reproduce.’ Ymddangosant fel ei ffigur 330: y tu allan, yn dangos yr allfa, a thu mewn siambr y ffynnon. Dau bwnc Norris yw’r ddwy ran y mae cofnod Cadw yn eu disgrifio: y tŷ â chromen dros y pwll, a’r agoriad ar y gorllewin lle mae’r dŵr yn gadael." + _c(_IHG, _HW)),
    ("Higgon’s Well belongs to the same Christian centuries as the cross on Hang Stone Davey. The standing stones of Rhos were raised in the Bronze Age; in the Middle Ages the well and its chapel by Haverfordwest won great repute, and the vaulted house of millstone grit still covers the pool." + _c(_HD, _P2, _HW, _IHG),
     "Mae Higgon’s Well yn perthyn i’r un canrifoedd Cristnogol â’r groes ar Hang Stone Davey. Codwyd meini hirion Rhos yn yr Oes Efydd; yn yr Oesoedd Canol enillodd y ffynnon a’i chapel ger Hwlffordd fri mawr, ac mae’r tŷ â chromen o grut melinfaen yn dal i orchuddio’r pwll." + _c(_HD, _P2, _HW, _IHG)),

    ("## The Long Stones of St Ishmael’s",
     "## Meini Hirion Llanisan-yn-Rhos"),
    ("At the southern end of Rhos, the parish of St Ishmael’s runs along the northern shore of Milford Haven. Lewis wrote in 1834 that its church ‘is romantically situated in a deep sequestered valley, watered by a small aestuary which falls into Milford Haven, a short distance below it’, and that ‘In the village is a remarkable tumulus, but nothing is known of its history, nor does it appear to have been opened.’ The parish takes its name from Ismael, the saint whose churches stand in Rhos." + _c(_LIS),
     "Ym mhen deheuol Rhos, mae plwyf Llanisan-yn-Rhos yn rhedeg ar hyd glan ogleddol Aberdaugleddau. Ysgrifennodd Lewis yn 1834 fod ei eglwys ‘is romantically situated in a deep sequestered valley, watered by a small aestuary which falls into Milford Haven, a short distance below it’, a bod ‘In the village is a remarkable tumulus, but nothing is known of its history, nor does it appear to have been opened.’ Mae’r plwyf yn cymryd ei enw o Ismael, y sant y saif ei eglwysi yn Rhos." + _c(_LIS)),
    ("The Royal Commission found three stones in the parish, each called the Long Stone in the tithe schedule: one on Skerryback Farm, one near Sandy Haven House and one on ‘Mabes [?Mabus] gate Farm’. It called them ‘Three erect stones which may be early monuments’, and visited them on 29 July, 1 October and 28 July 1920." + _c(_IIS),
     "Cafodd y Comisiwn Brenhinol dri maen yn y plwyf, pob un o’r enw Long Stone yn rhestr y degwm: un ar Fferm Skerryback, un ger Sandy Haven House ac un ar ‘Mabes [?Mabus] gate Farm’. Fe’u galwodd yn ‘Three erect stones which may be early monuments’, ac ymweld â hwy ar 29 Gorffennaf, 1 Hydref a 28 Gorffennaf 1920." + _c(_IIS)),
    ("Two of the three are among the scheduled stones of this page. The stone south of Mabesgate is the giant of this page: Cadw records it as 3 m high, 2.3 m wide and 2 m deep, of hard red sandstone, probably Bronze Age. Its bulk, nearly as deep as it is wide, sets it apart from the thin slabs of Stackpole." + _c(_MB),
     "Mae dau o’r tri ymhlith meini cofrestredig y dudalen hon. Y maen i’r de o Mabesgate yw cawr y dudalen hon: mae Cadw yn ei gofnodi’n 3 m o uchder, 2.3 m o led a 2 m o ddyfnder, o dywodfaen coch caled, o’r Oes Efydd yn ôl pob tebyg. Mae ei swmp, bron mor ddwfn ag ydyw o led, yn ei osod ar wahân i slabiau tenau Ystagbwll." + _c(_MB)),
    ("The stone north-north-west of Sandy Haven House stands near a hedge in a field north of the road. Cadw records it as 6 ft 6 in high, 3 ft broad and 1 ft 8 in thick, probably Bronze Age. It stands above Sandy Haven, the inlet that Lewis gave as the boundary with Herbrandston and that Fenton gave as the southern end of his chain of camps across Roos." + _c(_SH, _LIS, _FRO),
     "Saif y maen i’r gogledd-gogledd-orllewin o Sandy Haven House ger clawdd mewn cae i’r gogledd o’r ffordd. Mae Cadw yn ei gofnodi’n 6 troedfedd 6 modfedd o uchder, 3 troedfedd o led ac 1 droedfedd 8 modfedd o drwch, o’r Oes Efydd yn ôl pob tebyg. Saif uwchben Sandy Haven, y gilfach a roddodd Lewis fel y ffin â Herbrandston ac a roddodd Fenton fel pen deheuol ei gadwyn o wersylloedd ar draws Roos." + _c(_SH, _LIS, _FRO)),

    ("## Gwalchmai and the Old Stories of Rhos",
     "## Gwalchmai a Hen Straeon Rhos"),
    ("The stones of Rhos stand in a country with its own Arthurian memory. Fenton wrote that ‘Higher up in the country, and in the same line’ as the camps ‘is Walwyn’s Castle, or in Welsh Castell Gualchmai, where it is recorded that the body of Gualchmai, of a gigantic stature, was dug up in the time of William the Conqueror. This Walwyn was said to be the cousin of Arthur’." + _c(_FRO),
     "Saif meini Rhos mewn gwlad â’i chof Arthuraidd ei hun. Ysgrifennodd Fenton fod ‘Higher up in the country, and in the same line’ â’r gwersylloedd ‘is Walwyn’s Castle, or in Welsh Castell Gualchmai, where it is recorded that the body of Gualchmai, of a gigantic stature, was dug up in the time of William the Conqueror. This Walwyn was said to be the cousin of Arthur’." + _c(_FRO)),
    ("So the land between St Brides Bay and Milford Haven keeps names from many ages at once: Gwalchmai of Arthur’s court at Castell Gwalchmai, Ismael at St Ishmael’s, Harold at Haroldston, and the Long Stones of the tithe maps, which are older than them all." + _c(_FRO, _LIS, _IHW, _IIS),
     "Felly mae’r tir rhwng Bae Sain Ffraid ac Aberdaugleddau yn cadw enwau o lawer oes ar unwaith: Gwalchmai o lys Arthur yng Nghastell Gwalchmai, Ismael yn Llanisan, Harold yn Haroldston, a Meini Hirion y mapiau degwm, sy’n hŷn na’r cwbl." + _c(_FRO, _LIS, _IHW, _IIS)),

    ("## The Stones Among the Standing Stones of Pembrokeshire",
     "## Y Meini ymhlith Meini Hirion Sir Benfro"),
    ("South across the Haven, the three Devil’s Quoits of Stackpole stand in their line above the estuary, and there too Fenton looked for Harold’s inscription; at the Stackpole Warren stone a dig in 1978 showed a round building burnt about 1395 BC on the site where the stone was raised. On the Haven itself, the Long Stone near Milford Haven and the tombs of Burton and Angle belong to the same old country." + _c(_FST, _SW, "m31-cadw-longstone"),
     "I’r de ar draws yr hafan, saif tri Choetan y Diafol yn Ystagbwll yn eu llinell uwchben yr aber, ac yno hefyd chwiliodd Fenton am arysgrif Harold; ym maen Cwningar Ystagbwll dangosodd cloddio yn 1978 adeilad crwn a losgwyd tua 1395 CC ar y safle lle codwyd y maen. Ar yr hafan ei hun, mae’r Maen Hir ger Aberdaugleddau a beddrodau Burton ac Angl yn perthyn i’r un hen wlad." + _c(_FST, _SW, "m31-cadw-longstone")),
    ("In Gwent, Harold’s Stones at Trellech carry the same earl’s name, and they have their own page. Here in Rhos, as at Stackpole, the name came long after the stones: Cadw dates every standing stone on this page as probably Bronze Age." + _c(_P2),
     "Yng Ngwent, mae Cerrig Harold yn Nhryleg yn dwyn enw’r un iarll, ac mae ganddynt eu tudalen eu hunain. Yma yn Rhos, fel yn Ystagbwll, daeth yr enw ymhell ar ôl y meini: mae Cadw yn dyddio pob maen hir ar y dudalen hon i’r Oes Efydd yn ôl pob tebyg." + _c(_P2)),

    ("## Five Stones Across Rhos",
     "## Pum Maen ar Draws Rhos"),
    ("From Broad Haven to Sandy Haven, five scheduled sites mark the land of Rhos: the Harold Stone on the west side of Haroldston Hill, cleaned of its lichen by Fenton, as he told in 1811; the pair near Upper Lodge, where a circle of boulders went into garden walls; the cross-cut boulder of Hang Stone Davey by Lamber; the great red sandstone block south of Mabesgate; and the Long Stone above Sandy Haven. Just beyond Rhos, across the Western Cleddau, Higgon’s Well keeps the later story of the medieval centuries under its vault of millstone grit." + _c(_P2, _FHW, _IHW, _HW),
     "O Aberllydan i Sandy Haven, mae pum safle cofrestredig yn nodi gwlad Rhos: Maen Harold ar ochr orllewinol Bryn Haroldston, a lanhawyd o’i gen gan Fenton, fel yr adroddodd yn 1811; y pâr ger Upper Lodge, lle aeth cylch o glogfeini yn waliau gardd; clogfaen croesog Hang Stone Davey ger Lamber; y bloc mawr o dywodfaen coch i’r de o Mabesgate; a’r Maen Hir uwchben Sandy Haven. Ychydig y tu hwnt i Rhos, yr ochr draw i Gleddau Wen, mae Higgon’s Well yn cadw stori ddiweddarach yr Oesoedd Canol dan ei chromen o grut melinfaen." + _c(_P2, _FHW, _IHW, _HW)),
    ("The Harold of the name sailed round Wales in 1063 against Gruffudd ap Llywelyn, ‘king over all the Welsh nation’, and the name of Harold stood at Villa Haroldi by the sea by 1373. The stones are older by eighteen centuries and more. They were raised by the Britons of the Bronze Age, and they still stand in the fields and hedges of Rhos, on the land between St Brides Bay and Milford Haven." + _c(_ASC, _IHW, _P2),
     "Hwyliodd yr Harold yn yr enw o amgylch Cymru yn 1063 yn erbyn Gruffudd ap Llywelyn, ‘brenin dros holl genedl y Cymry’, ac roedd enw Harold yn Villa Haroldi ger y môr erbyn 1373. Mae’r meini’n hŷn o ddeunaw canrif a mwy. Brythoniaid yr Oes Efydd a’u cododd, ac maent yn dal i sefyll yng nghaeau a chloddiau Rhos, ar y tir rhwng Bae Sain Ffraid ac Aberdaugleddau." + _c(_ASC, _IHW, _P2)),

    ("-> place-devils-quoits-of-stackpole.html | The Devil’s Quoits: Standing Stones of Stackpole",
     "-> place-devils-quoits-of-stackpole.html | Coetanau’r Diafol: Meini Hirion Ystagbwll"),
    ("-> place-cantref-rhos-dyfed.html | The Cantref of Rhos in Dyfed",
     "-> place-cantref-rhos-dyfed.html | Cantref Rhos yn Nyfed"),
    ("-> place-devils-quoit-and-the-tombs-of-the-haven.html | The Long Stone and the Tombs of the Haven",
     "-> place-devils-quoit-and-the-tombs-of-the-haven.html | Y Maen Hir a Beddrodau’r Hafan"),
    ("-> place-harolds-stones-trellech.html | Harold’s Stones, Trellech",
     "-> place-harolds-stones-trellech.html | Cerrig Harold, Tryleg"),
    ("-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, King of All Wales",
     "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, Brenin Cymru Gyfan"),
    ("-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Harold’s War on Gruffudd ap Llywelyn, 1063",
     "-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Rhyfel Harold yn erbyn Gruffudd ap Llywelyn, 1063"),
    ("-> person-gerallt-gymro.html | Gerald of Wales",
     "-> person-gerallt-gymro.html | Gerallt Gymro"),
    ("-> person-ismael.html | Saint Ismael",
     "-> person-ismael.html | Sant Ismael"),
    ("-> person-gwalchmai.html | Gwalchmai, Arthur’s Kinsman",
     "-> person-gwalchmai.html | Gwalchmai, Câr Arthur"),
    ("-> town-haverfordwest.html | The Town of Haverfordwest",
     "-> town-haverfordwest.html | Tref Hwlffordd"),
    ("-> place-stones-of-ramsey-skomer-pen-cnwc-and-rosepool.html | Standing Stones of Ramsey, Skomer, Pen Cnwc and Rosepool",
     "-> place-stones-of-ramsey-skomer-pen-cnwc-and-rosepool.html | Meini Hirion Ynys Dewi, Ynys Sgomer, Pen Cnwc a Rosepool"),
])


PLACES = [
    ("devils-quoits-of-stackpole", "The Devil’s Quoits: Standing Stones of Stackpole", "Coetanau’r Diafol: Meini Hirion Ystagbwll", "ancient", 51.62471, -4.93742,
     "Bronze Age", "stone", "",
     "Three Bronze Age standing stones at Stackpole in south Pembrokeshire, the Sampson Cross, Stackpole Farm and Stackpole Warren stones, known together as the Devil’s Quoits.",
     "Tri maen hir o’r Oes Efydd yn Ystagbwll yn ne Sir Benfro, meini Sampson Cross, Fferm Ystagbwll a Chwningar Ystagbwll, a elwir gyda’i gilydd yn Goetanau’r Diafol."),
    ("harold-stone-and-the-stones-of-rhos", "The Harold Stone and the Standing Stones of Rhos", "Maen Harold a Meini Hirion Rhos", "ancient", 51.79011, -5.10214,
     "Bronze Age", "stone", "",
     "The Harold Stone above Broad Haven, the Upper Lodge pair, the cross-carved Hang Stone Davey near Lamber and the great standing stones of Mabesgate and Sandy Haven in St Ishmael’s, in Rhos, west Pembrokeshire, with the medieval holy well of Higgon’s Well by Haverfordwest.",
     "Maen Harold uwchben Aberllydan, pâr Upper Lodge, Hang Stone Davey a’i groes gerfiedig ger Lamber a meini hirion mawr Mabesgate a Sandy Haven yn Llanisan-yn-Rhos, yn Rhos, gorllewin Sir Benfro, gyda ffynnon sanctaidd ganoloesol Higgon’s Well ger Hwlffordd."),
]

PHOTOS = {
 "devils-quoits-of-stackpole": ("Devils Quoit Standing Stone, Stackpole - geograph.org.uk - 6152455.jpg", "The Stackpole Warren standing stone, one of the three Devil’s Quoits", "Maen hir Cwningar Ystagbwll, un o dair Coetan y Diafol", "Colin Cheesman, CC BY-SA 2.0"),
 "harold-stone-and-the-stones-of-rhos": ("Mabesgate standing stone - geograph.org.uk - 67952.jpg", "The great red sandstone stone south of Mabesgate, St Ishmael’s", "Y maen tywodfaen coch mawr i’r de o Mabesgate, Llanisan-yn-Rhos", "Ruth Jowett, CC BY-SA 2.0"),
}
