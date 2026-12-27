"""The fuller place pages, monuments of Wales, batch 21, part 41 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled monuments of Pencaer, the rocky peninsula west of
Fishguard in north Pembrokeshire: Rhos y Clegyrn Circle and Standing Stone (PE045) in the parish of St Nicholas, the
Incised Cross at Cemetery Cross Roads above Goodwick (PE258), and the Llanwnwr Cross-Slab (PE072). Page id
"rhos-y-clegyrn-and-the-crosses-of-pencaer", pinned at the Rhos y Clegyrn standing stone.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night21.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on
the Internet Archive: the Royal Commission's Inventory of the Ancient Monuments in Wales and Monmouthshire, VII,
County of Pembroke (1925), nos. 352, 550, 558, 559, 578 and 1065 and the note on the name Rhos (p. 313), every figure
checked on the page image (p. 186, p. 190, p. 191, p. 378); Archaeologia Cambrensis 1883 (4th series, vol. 14),
pp. 343-344, the report of the Fishguard meeting of 16 August 1883; Richard Fenton, A Historical Tour through
Pembrokeshire (1811), p. 33, note (y), checked on the page image; Rice Rees, An Essay on the Welsh Saints (1836),
p. 162. Four modern books were read only in the Internet Archive's full-text search of their scans (lending copies),
so only the words seen there are used, quoted or closely followed: Sian Rees, A Guide to Ancient and Historic
Wales: Dyfed (Cadw, 1992); Aubrey Burl, From Carnac to Callanish (1993); Terry John, Sacred Stones (1994); Astrid
Caseldine, Environmental Archaeology in Wales (1990); with the National Museum's catalogue of its Mesolithic and
Neolithic collections (2003) and the bibliography of Colin Burgess, The Age of Stonehenge (1980), for the dig report.
The 1974 dig report itself (J. M. Lewis, Archaeologia Cambrensis 123 (1974), 13-42) is not on the Internet Archive,
so it is named but its contents are taken only from Cadw's summary and the books above. Site cites reused:
m33-cadw-ffyst, m33-cadw-druidion, m33-cadw-parchen, m33-inv-trellys, m33-inv-stnicholas, m04-fenton-llanwnda, m04-lewis-llanwnda, m04-cadw-wnda,
m04-cadw-gilfach.
Care taken: Rees (1836) is quoted only for what he wrote of Gynyr of Caer Gawch; the Inventory's note that the
dedication 'is said by Rees' to be to St Gynyr is quoted as the Inventory's own words, inside its Llanwnwr entry. The
Inventory (a cross stone 'removed ... from the granary steps', all-over height 63 inches), Cadw (found
built into the wall of an outhouse; 5 ft 5 in high) and the 1883 report (a sculptured stone 'now serving as a
gate-post') each keep their own account of the Llanwnwr stone; they are not joined into one story. Barnwell's
'pillar-stones' near Ffyst Samson (1872) are not tied to Rhos y Clegyrn, since he named no place. Terry John's
sentence on a cremation of 940 BC belongs to another site and is not used. The Llanwnda church crosses and the 1797
chalice are told on the Carn Wnda page (file 04) and the St Nicholas inscribed stones on the Ffyst Samson page
(file 33), so they are only touched here.
Distances from lat/lon (Cadw records; Ffyst Samson 51.97320, -5.05009; Garn Gilfach 52.00983, -5.0483; Carn Wnda
52.01291, -5.01324; Fishguard 51.9938, -4.9763; Goodwick 52.0040, -4.9940; Carreg Wastad 52.015, -4.986; Carreg
Samson 51.960, -5.135; Pentre Ifan 51.999, -4.770): Rhos y Clegyrn to Ffyst Samson 0.6 miles SW, to Garn Gilfach
2.2 N, to Goodwick 2.6 NE, to Fishguard 2.9 ENE, to the Cemetery Cross Roads cross 2.7 NNE, to Llanwnwr 3.3 NNW,
to Carreg Samson 4.2 WSW, to Pentre Ifan 11.6 E; the Cemetery Cross Roads cross to Carn Wnda 0.2 W, to Goodwick 0.8
SE, to Carreg Wastad 0.9 E, to Llanwnwr 2.7 WNW; Llanwnwr to Garn Gilfach 1.3 SE, to Carn Wnda 2.5 ESE, to Goodwick
3.5 ESE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m41-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_SCAN = ("scan on the Internet Archive", "sgan ar yr Internet Archive")
_FTS = ("read in the Internet Archive’s full-text search of the scan", "darllenwyd yn chwiliad testun llawn yr Internet Archive o’r sgan")
_AC = ("Archaeologia Cambrensis, journal of the Cambrian Archaeological Association (scan on the Internet Archive)",
       "Archaeologia Cambrensis, cylchgrawn Cymdeithas Hynafiaethau Cymru (sgan ar yr Internet Archive)")
_FEN = ("Richard Fenton (Wellcome Collection copy on the Internet Archive)",
        "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)")
_INVBY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (" + _SCAN[1] + ")")
_INV = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925)"

_CR = "m41-cadw-rhos"
_CC = "m41-cadw-cemetery"
_CL = "m41-cadw-llanwnwr"
_ALL = _CR + "," + _CC + "," + _CL
_IR = "m41-inv-rhos"
_IN = "m41-inv-names"
_IC = "m41-inv-cemetery"
_IL = "m41-inv-llanwnwr"
_ICH = "m41-inv-llanwnda-church"
_FC = "m41-fenton-clegyr"
_AC83 = "m41-ac1883"
_RS = "m41-rees1836"
_SR = "m41-rees1992"
_BU = "m41-burl1993"
_TJ = "m41-john1994"
_CA = "m41-caseldine1990"
_NM = "m41-nmgw2003"
_BG = "m41-burgess1980"
_FS = "m33-cadw-ffyst"
_FD = "m33-cadw-druidion"
_IT = "m33-inv-trellys"
_ISN = "m33-inv-stnicholas"
_PH = "m33-cadw-parchen"
_F4L = "m04-fenton-llanwnda"
_L4 = "m04-lewis-llanwnda"
_CWN = "m04-cadw-wnda"
_CGG = "m04-cadw-gilfach"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CR] = src(
    "Cadw: PE045", "Cadw: PE045", "Rhos y Clegyrn Circle and Standing Stone, Pencaer (St Nicholas), scheduled monument PE045", *_CADW,
    "Cadw’s description: an earthwork or stone-built enclosure, its date and nature unknown, with a standing stone; both are likely to be prehistoric. The enclosure is a low bank about 28 m in diameter, about 1 m wide and 0.4 m high. The standing stone stands immediately to its north-east; it is 2.7 m high and about 0.7 m square at the base, tapering to a rounded tip. Excavation showed that the stone had been one of a pair, 10 m apart, with a stony area about 15 m by 15 m, containing a Bronze Age cremation, extending to the north; beneath this lay a cluster of seven subcircular and rectangular structures.",
    "Disgrifiad Cadw: clostir o bridd neu o gerrig, nad yw ei ddyddiad na’i natur yn hysbys, a maen hir; mae’r ddau’n debygol o fod yn gynhanesyddol. Clawdd isel yw’r clostir, tua 28 m ar draws, tua 1 m o led a 0.4 m o uchder. Saif y maen hir yn union i’r gogledd-ddwyrain ohono; mae’n 2.7 m o uchder a thua 0.7 m wrth 0.7 m yn ei fôn, ac yn meinhau i flaen crwn. Dangosodd cloddio fod y maen wedi bod yn un o bâr, 10 m ar wahân, ag ardal garegog tua 15 m wrth 15 m, yn cynnwys amlosgiad o’r Oes Efydd, yn ymestyn i’r gogledd; oddi tani gorweddai clwstwr o saith adeiledd hanner crwn a phetryal.",
    url=_AM + "131241-rhos-y-clegyrn-circle-standing-stone-pencaer")
CITES[_CC] = src(
    "Cadw: PE258", "Cadw: PE258", "Incised Cross at Cemetery Cross Roads, Fishguard and Goodwick, scheduled monument PE258", *_CADW,
    "Cadw’s description: a stone with a cross carved on it, probably medieval, set into the bank on the south-east side of the crossroads; a small slab 1 m high and 0.7 m wide, with a double-outline cross incised on its front face.",
    "Disgrifiad Cadw: maen â chroes wedi’i cherfio arno, o’r Oesoedd Canol yn ôl pob tebyg, wedi’i osod yn y clawdd ar ochr dde-ddwyreiniol y groesffordd; slab bach 1 m o uchder a 0.7 m o led, â chroes amlinell ddwbl wedi’i thorri ar ei wyneb blaen.",
    url=_AM + "130116-incised-cross-at-cemetery-cross-roads-fishguard-and-goodwick")
CITES[_CL] = src(
    "Cadw: PE072", "Cadw: PE072", "Llanwnwr Cross-Slab, Pencaer, scheduled monument PE072", *_CADW,
    "Cadw’s description: a stone with a cross carved on it, probably medieval, standing in the forecourt of the farmhouse; it was found built into the wall of an outhouse. It is 5 ft 5 in high, and a cross within a circle is incised on its face, the lower limb projecting beyond the circle.",
    "Disgrifiad Cadw: maen â chroes wedi’i cherfio arno, o’r Oesoedd Canol yn ôl pob tebyg, yn sefyll ar fuarth blaen y ffermdy; fe’i cafwyd wedi’i adeiladu i mewn i fur tŷ allan. Mae’n 5 troedfedd 5 modfedd o uchder, ac mae croes o fewn cylch wedi’i thorri ar ei wyneb, a’r fraich isaf yn ymestyn y tu hwnt i’r cylch.",
    url=_AM + "130307-llanwnwr-cross-slab-pencaer")
CITES[_IR] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1065", "Rhestr CBHC, Penfro, 1925, rhif 1065",
    _INV + ", p. 378, no. 1065, ‘Rhos y Clegyrn Circle and Standing Stone’", *_INVBY,
    "Parish of St Nicholas, stone circles: ‘Three-quarters of a mile east of the parish church the Ord. Survey sheet marks “Remains of Circle,” said in the Pem. Arch. Survey, to have been “a circle of stones 27 yards by 22 yards.” It is added that “there are traces of an inner circle 8 yards by 7 yards.” All that is visible to-day is the faint outline of a circle, from which every stone has disappeared. Careful excavation would doubtless reveal further details. Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches, and tapering slightly to the base.—Visited, 29th April, 1920.’",
    "Plwyf Sain Nicolas, cylchoedd cerrig: ‘Three-quarters of a mile east of the parish church the Ord. Survey sheet marks “Remains of Circle,” said in the Pem. Arch. Survey, to have been “a circle of stones 27 yards by 22 yards.” It is added that “there are traces of an inner circle 8 yards by 7 yards.” All that is visible to-day is the faint outline of a circle, from which every stone has disappeared. Careful excavation would doubtless reveal further details. Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches, and tapering slightly to the base.—Visited, 29th April, 1920.’",
    url=_IA + "bwb_KV-186-425/page/n583")
CITES[_IN] = src(
    "RCAHMW Inventory, Pembroke, 1925, p. 313 and no. 352", "Rhestr CBHC, Penfro, 1925, t. 313 a rhif 352",
    _INV + ", p. 313, note on the parish of Rosemarket, and p. 131, no. 352, ‘Clegyr’, parish of Jordanston", *_INVBY,
    "p. 313: the cantref of Rhos: ‘The name means an unenclosed and uncleared area covered with heath and wild undergrowth, the rhos usually forming the open ground where the tribal flocks of cattle and swine were depastured. Pembrokeshire is a county of rhosydd’. p. 131, no. 352: ‘A field on the farm of Clegyrn which owes its name to a natural outcrop of rock. Tithe Schedule, No. 238.—Visited, 29th April, 1920.’",
    "t. 313: cantref Rhos: ‘The name means an unenclosed and uncleared area covered with heath and wild undergrowth, the rhos usually forming the open ground where the tribal flocks of cattle and swine were depastured. Pembrokeshire is a county of rhosydd’. t. 131, rhif 352: ‘A field on the farm of Clegyrn which owes its name to a natural outcrop of rock. Tithe Schedule, No. 238.—Visited, 29th April, 1920.’",
    url=_IA + "bwb_KV-186-425/page/n488")
CITES[_IC] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 550", "Rhestr CBHC, Penfro, 1925, rhif 550",
    _INV + ", p. 186, no. 550, ‘Cross-incised Stone’, parish of Llanwnda, illustrated fig. 57, vii", *_INVBY,
    "‘Built into the wall at the cemetery cross roads (b.m. 443–1) is a stone upon which is incised a cross of rude character. The cross, 2 feet in length, is formed by two incised lines. There is no surrounding circle. It is said locally that the other corners of these cross roads bore similarly marked stones within almost living memory. Two fields at this spot are known as Parc y groes.—Visited, 24th May, 1921.’ It cites Arch. Camb., 1883, IV, xiv, 343.",
    "‘Built into the wall at the cemetery cross roads (b.m. 443–1) is a stone upon which is incised a cross of rude character. The cross, 2 feet in length, is formed by two incised lines. There is no surrounding circle. It is said locally that the other corners of these cross roads bore similarly marked stones within almost living memory. Two fields at this spot are known as Parc y groes.—Visited, 24th May, 1921.’ Mae’n cyfeirio at Arch. Camb., 1883, IV, xiv, 343.",
    url=_IA + "bwb_KV-186-425/page/n321")
CITES[_IL] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 559, 578", "Rhestr CBHC, Penfro, 1925, rhifau 559, 578",
    _INV + ", p. 191, no. 559, ‘Llanwnwr Chapel and Burial Ground’, with fig. 163A, and p. 193, no. 578, ‘Llanwnwr Cromlech’", *_INVBY,
    "No. 559: ‘This is the larger and more important of the two chapels subordinate to Llanwnda church† mentioned by Browne Willis in his Parochiale Wallicana. The site was in or close to the fold-yard of the farm-house of Llanwnwr, 2½ miles west by north of the parish church. A considerable number of flag-lined graves have from time to time been brought to light in the yard, and after rain the outlines of burials can be traced. In 1883, on the occasion of the Cambrian Archaeological Association’s visit to the place, one of the graves was opened; it was found to be not more than a foot in depth. Some of the others was said to have contained ashes as well as bones.’ Cross-incised stone: ‘Standing against the front of the farm-house is a cross stone which was removed, some few years ago, from the granary steps. It carries a plain cross within a circle, the lower limb being extended beyond the circle. Its entire length is 22 inches; the diameter of the circle is 14 inches, and the all-over height 63 inches.’ Note †: ‘The dedication is said by Rees (Welsh Saints), to have been to St. Gynyr, father of St. Non and grandfather of St. David.’ No. 578: ‘The field immediately north-west of Llanwnwr farm-house is still known by the name “Cromlech” (Tithe Schedule, No. 451), but nothing is known of the cromlech which doubtless stood here. The surface of the field is rough and stony.—Visited, 18th May, 1921.’",
    "Rhif 559: ‘This is the larger and more important of the two chapels subordinate to Llanwnda church† mentioned by Browne Willis in his Parochiale Wallicana. The site was in or close to the fold-yard of the farm-house of Llanwnwr, 2½ miles west by north of the parish church. A considerable number of flag-lined graves have from time to time been brought to light in the yard, and after rain the outlines of burials can be traced. In 1883, on the occasion of the Cambrian Archaeological Association’s visit to the place, one of the graves was opened; it was found to be not more than a foot in depth. Some of the others was said to have contained ashes as well as bones.’ Maen â chroes: ‘Standing against the front of the farm-house is a cross stone which was removed, some few years ago, from the granary steps. It carries a plain cross within a circle, the lower limb being extended beyond the circle. Its entire length is 22 inches; the diameter of the circle is 14 inches, and the all-over height 63 inches.’ Nodyn †: ‘The dedication is said by Rees (Welsh Saints), to have been to St. Gynyr, father of St. Non and grandfather of St. David.’ Rhif 578: ‘The field immediately north-west of Llanwnwr farm-house is still known by the name “Cromlech” (Tithe Schedule, No. 451), but nothing is known of the cromlech which doubtless stood here. The surface of the field is rough and stony.—Visited, 18th May, 1921.’",
    url=_IA + "bwb_KV-186-425/page/n326")
CITES[_ICH] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 558", "Rhestr CBHC, Penfro, 1925, rhif 558",
    _INV + ", pp. 190–191, no. 558, ‘The Parish Church’ of Llanwnda: crosses and gravestone", *_INVBY,
    "‘Built into the exterior walls of the chancel, where they are showing signs of weathering, are several crosses discovered during the restoration of the building.’ (i) a double-lined cross, ‘the outer measurements are 19 inches by 14 inches’; (ii) a cross 17 inches by 10 with ‘three transverse bars distinctly marked at the head of the cross’ (Westwood), which the Inventory takes for ‘a rude canopy above the cross-head’; (iii) ‘A plain incised cross with a single line border and rounded head; 16 inches by 9½ inches’; (iv) a fragment of a cross within a circle, which could not be found. (v) ‘An incised and ornamented gravestone which was found buried in the wall of the parish church in August, 1881’, described by Professor Westwood in Arch. Camb. 1882: ‘The portion of the stone which still remains is 54 inches long, and 18 inches wide, and is marked with a large rudely-formed face surrounded by four parallel incised lines forming the outline of the face; above which is a St. Andrew’s cross’; it is set in the outside of the east wall of the south chapel.",
    "‘Built into the exterior walls of the chancel, where they are showing signs of weathering, are several crosses discovered during the restoration of the building.’ (i) croes ddwbl ei llinell, ‘the outer measurements are 19 inches by 14 inches’; (ii) croes 17 modfedd wrth 10 â ‘three transverse bars distinctly marked at the head of the cross’ (Westwood), y mae’r Rhestr yn eu cymryd yn ‘a rude canopy above the cross-head’; (iii) ‘A plain incised cross with a single line border and rounded head; 16 inches by 9½ inches’; (iv) darn o groes o fewn cylch, na ellid dod o hyd iddo. (v) ‘An incised and ornamented gravestone which was found buried in the wall of the parish church in August, 1881’, a ddisgrifiwyd gan yr Athro Westwood yn Arch. Camb. 1882: ‘The portion of the stone which still remains is 54 inches long, and 18 inches wide, and is marked with a large rudely-formed face surrounded by four parallel incised lines forming the outline of the face; above which is a St. Andrew’s cross’; mae wedi’i osod ar du allan mur dwyreiniol y capel deheuol.",
    url=_IA + "bwb_KV-186-425/page/n325")
CITES[_FC] = src(
    "Fenton, 1811, p. 33", "Fenton, 1811, t. 33",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), p. 33, note (y)", *_FEN,
    "Note on the word clegyr, written of the side stones of a cistvaen he opened in Dewisland: ‘Clegyr, in the Welsh language, is a rock, but in Pembrokeshire, almost generally, yet chiefly in the English parts of it, it is used as an adjunct to describe any large fragment of coarse stone which has not been wrought into form by the art of man.’",
    "Nodyn ar y gair clegyr, a ysgrifennwyd am feini ochr cistfaen a agorodd ym Mhebidiog: ‘Clegyr, in the Welsh language, is a rock, but in Pembrokeshire, almost generally, yet chiefly in the English parts of it, it is used as an adjunct to describe any large fragment of coarse stone which has not been wrought into form by the art of man.’",
    url=_IA + "b22013179/page/n52")
CITES[_AC83] = src(
    "Arch. Camb., 1883, pp. 343–344", "Arch. Camb., 1883, tt. 343–344",
    "‘Fishguard Meeting.—Report’, Archaeologia Cambrensis, 4th series, vol. 14 (1883), pp. 343–344 (Thursday, 16 August 1883)", *_AC,
    "The day’s excursion went to Goodwick, the hill of Penrhiw and ‘the whole of the promontory of Pencaer’, which ‘abounds in cromlechs and stone remains’. ‘At an angle of the cross roads, on the way to Llanwnda, stands a stone with an inscribed cross, one of four that existed within memory.’ At Llanwnda church ‘The chancel walls, lately rebuilt, have several early crosses built up into them which were found in the foundations’; ‘On the way from the village, at Pont Eglwys, there is a stone with a cross inscribed on it, which now forms one of the supporters of the bridge.’ ‘At the farm-house of Llanwnwr, a number of graves dug in the surface of the rock were seen in the yard, and a small one was opened for the occasion. They were not more than a foot in depth; and some of them were said to have contained ashes as well as bones. A sculptured stone, now serving as a gate-post, was found near it, and in the dingle, a little below the house, the remains of a quern.’ The members went on to Garn Fawr, Castell Poeth and St Nicholas.",
    "Aeth gwibdaith y dydd i Wdig, bryn Pen-rhiw a ‘the whole of the promontory of Pencaer’, sy’n ‘abounds in cromlechs and stone remains’. ‘At an angle of the cross roads, on the way to Llanwnda, stands a stone with an inscribed cross, one of four that existed within memory.’ Yn eglwys Llanwnda ‘The chancel walls, lately rebuilt, have several early crosses built up into them which were found in the foundations’; ‘On the way from the village, at Pont Eglwys, there is a stone with a cross inscribed on it, which now forms one of the supporters of the bridge.’ ‘At the farm-house of Llanwnwr, a number of graves dug in the surface of the rock were seen in the yard, and a small one was opened for the occasion. They were not more than a foot in depth; and some of them were said to have contained ashes as well as bones. A sculptured stone, now serving as a gate-post, was found near it, and in the dingle, a little below the house, the remains of a quern.’ Aeth yr aelodau ymlaen i Garn Fawr, Castell Poeth a Sain Nicolas.",
    url=_IA + "sim_archaeologia-cambrensis_1883-10_14_56/page/343")
CITES[_RS] = src(
    "Rees, Welsh Saints, 1836, p. 162", "Rees, Welsh Saints, 1836, t. 162",
    "Rice Rees, An Essay on the Welsh Saints (London, 1836), p. 162", "Rice Rees (" + _SCAN[0] + ")", "Rice Rees (" + _SCAN[1] + ")",
    "Gynyr of Caer Gawch ruled ‘a district in Pembrokeshire, since called Pebidiog or Dewsland, in which the town of St. David’s is situated’. By his second wife Anna, daughter of Gwrthefyr Fendigaid, he had a son, Gistlianus, and two daughters, ‘Non, the mother of St. David, and Gwen, the mother of St Cybi.’ ‘Gynyr of Caer Gawch, is said to have embraced a religious life, having given all his lands to the Church, for which reason he has been enrolled among the saints.’",
    "Roedd Gynyr o Gaer Gawch yn llywodraethu ‘a district in Pembrokeshire, since called Pebidiog or Dewsland, in which the town of St. David’s is situated’. O’i ail wraig Anna, merch Gwrthefyr Fendigaid, bu iddo fab, Gistlianus, a dwy ferch, ‘Non, the mother of St. David, and Gwen, the mother of St Cybi.’ ‘Gynyr of Caer Gawch, is said to have embraced a religious life, having given all his lands to the Church, for which reason he has been enrolled among the saints.’",
    url=_IA + "essayonwelshsain00reesrich/page/162")
CITES[_SR] = src(
    "Rees, Dyfed guide, 1992", "Rees, canllaw Dyfed, 1992",
    "Sian Rees, A Guide to Ancient and Historic Wales: Dyfed (Cadw, HMSO, 1992), no. 34, ‘Rhos y Clegyrn, St Nicholas’, and the Neolithic chapter",
    "Sian Rees, Cadw (" + _FTS[0] + ")", "Sian Rees, Cadw (" + _FTS[1] + ")",
    "No. 34: ‘Rhos y Clegyrn, St Nicholas Standing stone 2nd millennium’; ‘The fine standing stone at Rhos y Clegyrn (or “Moor of the Stones”) is 2.7m high’; ‘Rhos y Clegyrn must therefore have originally been a paired stone’. In the Neolithic chapter: ‘Remains of houses have been found only at Clegyr Boia (no. 60) and Rhos y Clegyrn (no. 34)’. Only these words, seen in the search results, are used.",
    "Rhif 34: ‘Rhos y Clegyrn, St Nicholas Standing stone 2nd millennium’; ‘The fine standing stone at Rhos y Clegyrn (or “Moor of the Stones”) is 2.7m high’; ‘Rhos y Clegyrn must therefore have originally been a paired stone’. Yn y bennod Neolithig: ‘Remains of houses have been found only at Clegyr Boia (no. 60) and Rhos y Clegyrn (no. 34)’. Dim ond y geiriau hyn, a welwyd yng nghanlyniadau’r chwiliad, a ddefnyddir.",
    url=_IA + "guidetoancienthi0000rees")
CITES[_BU] = src(
    "Burl, From Carnac to Callanish, 1993", "Burl, From Carnac to Callanish, 1993",
    "Aubrey Burl, From Carnac to Callanish: The Prehistoric Stone Rows and Avenues of Britain, Ireland and Brittany (Yale University Press, 1993)",
    "Aubrey Burl (" + _FTS[0] + ")", "Aubrey Burl (" + _FTS[1] + ")",
    "On pairs of standing stones: a food-vessel ‘and a broken slate disc came from Rhos y Clegyrn, a pair just west of the Preselis’; ‘Fragments of collared urn and food-vessel show that Rhos y Clegyrn was in use during the middle of the 2nd’ [millennium]; ‘Welsh pairs such as Rhos y Clegyrn, “the heath of stones”’. Only these words, seen in the search results, are used.",
    "Am barau o feini hirion: llestr bwyd ‘and a broken slate disc came from Rhos y Clegyrn, a pair just west of the Preselis’; ‘Fragments of collared urn and food-vessel show that Rhos y Clegyrn was in use during the middle of the 2nd’ [mileniwm]; ‘Welsh pairs such as Rhos y Clegyrn, “the heath of stones”’. Dim ond y geiriau hyn, a welwyd yng nghanlyniadau’r chwiliad, a ddefnyddir.",
    url=_IA + "fromcarnactocall0000burl")
CITES[_TJ] = src(
    "John, Sacred Stones, 1994", "John, Sacred Stones, 1994",
    "Terry John, Sacred Stones: The Standing Stones of West Wales, their History and Traditions (1994)",
    "Terry John (" + _FTS[0] + ")", "Terry John (" + _FTS[1] + ")",
    "‘One of the first stones to be excavated, in 1962 and in 1965-68, was the Rhos y Clegyrn stone, near St. Nicholas in Pembrokeshire.’ ‘The excavations at Rhos y Clegyrn provided a wealth of information for archaeologists.’ The stones of west Wales that ‘have been excavated’ ‘include sites at Rhos y Clegyrn, Stackpole, St. Ishmaels and Parc Maen in Pembrokeshire’. Only these words, seen in the search results, are used.",
    "‘One of the first stones to be excavated, in 1962 and in 1965-68, was the Rhos y Clegyrn stone, near St. Nicholas in Pembrokeshire.’ ‘The excavations at Rhos y Clegyrn provided a wealth of information for archaeologists.’ Mae meini gorllewin Cymru sydd ‘have been excavated’ yn ‘include sites at Rhos y Clegyrn, Stackpole, St. Ishmaels and Parc Maen in Pembrokeshire’. Dim ond y geiriau hyn, a welwyd yng nghanlyniadau’r chwiliad, a ddefnyddir.",
    url=_IA + "sacredstonesstan0000john")
CITES[_CA] = src(
    "Caseldine, Environmental Archaeology in Wales, 1990", "Caseldine, Environmental Archaeology in Wales, 1990",
    "Astrid Caseldine, Environmental Archaeology in Wales (Lampeter, 1990)",
    "Astrid Caseldine (" + _FTS[0] + ")", "Astrid Caseldine (" + _FTS[1] + ")",
    "On the Neolithic: ‘other Neolithic sites to have produced cereal pollen are Trefignath (Greig 1987) and Rhos-y-Clegyrn (Webley 1974, 1969)’; ‘Wheat pollen was identified at Rhos-y-Clegyrn (Webley 1974, 1969).’ Only these words, seen in the search results, are used.",
    "Am yr Oes Neolithig: ‘other Neolithic sites to have produced cereal pollen are Trefignath (Greig 1987) and Rhos-y-Clegyrn (Webley 1974, 1969)’; ‘Wheat pollen was identified at Rhos-y-Clegyrn (Webley 1974, 1969).’ Dim ond y geiriau hyn, a welwyd yng nghanlyniadau’r chwiliad, a ddefnyddir.",
    url=_IA + "environmentalarc0000case")
CITES[_NM] = src(
    "National Museum catalogue, 2003", "Catalog yr Amgueddfa Genedlaethol, 2003",
    "Catalogue of the Mesolithic and Neolithic Collections at the National Museums and Galleries of Wales (Cardiff, 2003), entries for Rhos y Clegyrn, St Nicholas",
    "National Museums and Galleries of Wales (" + _FTS[0] + ")", "Amgueddfeydd ac Orielau Cenedlaethol Cymru (" + _FTS[1] + ")",
    "Entries under ‘RHOS Y CLEGYRN, ST NICHOLAS’, Dyfed, Pembrokeshire: prehistoric finds (lithics) from ‘a ploughed field near the prehistoric site of Rhos y Clegyrn (Dunn 1968a)’; other finds from ‘the vicinity of the prehistoric site of Rhos y Clegyrn’. Only these words, seen in the search results, are used.",
    "Cofnodion dan ‘RHOS Y CLEGYRN, ST NICHOLAS’, Dyfed, Sir Benfro: darganfyddiadau cynhanesyddol (offer carreg) o ‘a ploughed field near the prehistoric site of Rhos y Clegyrn (Dunn 1968a)’; darganfyddiadau eraill o ‘the vicinity of the prehistoric site of Rhos y Clegyrn’. Dim ond y geiriau hyn, a welwyd yng nghanlyniadau’r chwiliad, a ddefnyddir.",
    url=_IA + "catalogueofmesol0000nati")
CITES[_BG] = src(
    "Burgess, The Age of Stonehenge, 1980", "Burgess, The Age of Stonehenge, 1980",
    "Colin Burgess, The Age of Stonehenge (London, 1980), bibliography of sites",
    "Colin Burgess (" + _FTS[0] + ")", "Colin Burgess (" + _FTS[1] + ")",
    "The bibliography lists ‘Rhos-y-Clegyrn, Pembrokeshire: AC, 123 (1974), 13-42’, that is, J. M. Lewis, ‘Excavations at Rhos-y-clegyrn prehistoric site, St Nicholas, Pembs.’, Archaeologia Cambrensis 123 (1974), pp. 13–42; the text names Rhos-y-clegyrn as a pair of standing stones that was dug. The report itself is not on the Internet Archive and was not read for this page.",
    "Mae’r llyfryddiaeth yn rhestru ‘Rhos-y-Clegyrn, Pembrokeshire: AC, 123 (1974), 13-42’, sef J. M. Lewis, ‘Excavations at Rhos-y-clegyrn prehistoric site, St Nicholas, Pembs.’, Archaeologia Cambrensis 123 (1974), tt. 13–42; mae’r testun yn enwi Rhos-y-clegyrn fel pâr o feini hirion a gloddiwyd. Nid yw’r adroddiad ei hun ar yr Internet Archive ac ni ddarllenwyd ef ar gyfer y dudalen hon.",
    url=_IA + "ageofstonehenge0000burg")


# ---------- the page ----------
LONG["rhos-y-clegyrn-and-the-crosses-of-pencaer"] = _page([
    ("On the open ground east of St Nicholas, on Pencaer, the rocky peninsula west of Fishguard, a tall stone stands beside the faint ring of an old enclosure. This is Rhos y Clegyrn, a scheduled monument that was dug in the 1960s and found to hold far more than one stone. Further north on the same peninsula, two carved stones of the Christian centuries are protected as well: the incised cross at Cemetery Cross Roads above Goodwick, and the cross-slab at the farm of Llanwnwr. This page tells all three.[[cite:" + _ALL + "]]",
     "Ar y tir agored i’r dwyrain o Sain Nicolas, ar Ben-caer, y penrhyn creigiog i’r gorllewin o Abergwaun, saif maen tal wrth gylch gwan hen glostir. Dyma Ros y Clegyrn, heneb gofrestredig a gloddiwyd yn y 1960au, a chafwyd ei bod yn dal llawer mwy nag un maen. Ymhellach i’r gogledd ar yr un penrhyn mae dau faen cerfiedig o’r canrifoedd Cristnogol wedi’u gwarchod hefyd: y groes a dorrwyd ar faen wrth Groesffordd y Fynwent uwchben Wdig, a’r groes-slab ar fferm Llanwnwr. Mae’r dudalen hon yn sôn am y tair.[[cite:" + _ALL + "]]"),
    ("|| Kind | A prehistoric standing stone and enclosure, and two medieval cross-carved stones[[cite:" + _ALL + "]]",
     "|| Math | Maen hir a chlostir cynhanesyddol, a dau faen â chroes wedi’i cherfio o’r Oesoedd Canol[[cite:" + _ALL + "]]"),
    ("|| Monuments | Rhos y Clegyrn Circle and Standing Stone (PE045); Incised Cross at Cemetery Cross Roads (PE258); Llanwnwr Cross-Slab (PE072)[[cite:" + _ALL + "]]",
     "|| Henebion | Cylch a Maen Hir Rhos y Clegyrn (PE045); Croes wedi’i Thorri wrth Groesffordd y Fynwent (PE258); Croes-slab Llanwnwr (PE072)[[cite:" + _ALL + "]]"),
    ("|| Where | Pencaer, west of Fishguard and Goodwick, north Pembrokeshire[[cite:" + _ALL + "]]",
     "|| Ble | Pen-caer, i’r gorllewin o Abergwaun ac Wdig, gogledd Sir Benfro[[cite:" + _ALL + "]]"),
    ("|| Date | Rhos y Clegyrn prehistoric, with a Bronze Age cremation; the crosses probably medieval (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Rhos y Clegyrn yn gynhanesyddol, ag amlosgiad o’r Oes Efydd; y croesau o’r Oesoedd Canol yn ôl pob tebyg (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Rhos y Clegyrn stone | 2.7 m high, about 0.7 m square at the base (Cadw)[[cite:" + _CR + "]]",
     "|| Maen Rhos y Clegyrn | 2.7 m o uchder, tua 0.7 m wrth 0.7 m yn ei fôn (Cadw)[[cite:" + _CR + "]]"),
    ("|| Excavated | 1962 and 1965–68[[cite:" + _TJ + "]]",
     "|| Cloddiwyd | 1962 a 1965–68[[cite:" + _TJ + "]]"),

    ("## Where Is Rhos y Clegyrn?",
     "## Ble Mae Rhos y Clegyrn?"),
    ("Pencaer is one of the old divisions of the hundred of Dewisland. Richard Fenton wrote in 1811 that it ‘includes the line of coast from Abercastle to Goodwick’.[[cite:" + _F4L + "]] Rhos y Clegyrn lies inland on its southern side, in the parish of St Nicholas. The Royal Commission placed it ‘Three-quarters of a mile east of the parish church’.[[cite:" + _IR + "]]",
     "Pen-caer yw un o hen raniadau cantref Pebidiog. Ysgrifennodd Richard Fenton yn 1811 ei fod yn ‘includes the line of coast from Abercastle to Goodwick’.[[cite:" + _F4L + "]] Mae Rhos y Clegyrn yn y tir ar ei ochr ddeheuol, ym mhlwyf Sain Nicolas. Gosododd y Comisiwn Brenhinol ef ‘Three-quarters of a mile east of the parish church’.[[cite:" + _IR + "]]"),
    ("The stone stands 2.9 miles west-south-west of Fishguard and 2.6 miles south-west of Goodwick. Its nearest neighbour among the old monuments is Ffyst Samson, the burial chamber above Trefflys, only 0.6 miles to the south-west. Garn Gilfach lies 2.2 miles to the north, and Carreg Samson above Abercastle 4.2 miles to the west-south-west.[[cite:" + _CR + "," + _FS + "," + _CGG + "]]",
     "Saif y maen 2.9 milltir i’r gorllewin-de-orllewin o Abergwaun a 2.6 milltir i’r de-orllewin o Wdig. Ei gymydog agosaf ymysg yr hen henebion yw Ffyst Samson, y siambr gladdu uwchben Trefflys, ddim ond 0.6 milltir i’r de-orllewin. Mae Garn Gilfach 2.2 milltir i’r gogledd, a Charreg Samson uwchben Abercastell 4.2 milltir i’r gorllewin-de-orllewin.[[cite:" + _CR + "," + _FS + "," + _CGG + "]]"),
    ("So the stone and the tomb share the same few fields of high ground. The Royal Commission’s visitor came to both on the same day, 29 April 1920.[[cite:" + _IR + "," + _IT + "]]",
     "Felly mae’r maen a’r bedd yn rhannu’r un ychydig gaeau o dir uchel. Daeth ymwelydd y Comisiwn Brenhinol at y ddau ar yr un diwrnod, 29 Ebrill 1920.[[cite:" + _IR + "," + _IT + "]]"),

    ("## What Does the Name Mean?",
     "## Beth Yw Ystyr yr Enw?"),
    ("The name is pure Cymraeg (Welsh), and both halves describe the land. The Royal Commission explained rhos when it wrote of the old cantref of Rhos: ‘The name means an unenclosed and uncleared area covered with heath and wild undergrowth, the rhos usually forming the open ground where the tribal flocks of cattle and swine were depastured.’ It added that ‘Pembrokeshire is a county of rhosydd’.[[cite:" + _IN + "]]",
     "Cymraeg pur yw’r enw, ac mae’r ddau hanner yn disgrifio’r tir. Esboniodd y Comisiwn Brenhinol y gair rhos wrth ysgrifennu am hen gantref Rhos: ‘The name means an unenclosed and uncleared area covered with heath and wild undergrowth, the rhos usually forming the open ground where the tribal flocks of cattle and swine were depastured.’ Ychwanegodd fod ‘Pembrokeshire is a county of rhosydd’.[[cite:" + _IN + "]]"),
    ("Clegyr is a rock. Fenton gave the word a note of its own: ‘Clegyr, in the Welsh language, is a rock, but in Pembrokeshire, almost generally, yet chiefly in the English parts of it, it is used as an adjunct to describe any large fragment of coarse stone which has not been wrought into form by the art of man.’[[cite:" + _FC + "]]",
     "Craig yw clegyr. Rhoddodd Fenton nodyn ei hun i’r gair: ‘Clegyr, in the Welsh language, is a rock, but in Pembrokeshire, almost generally, yet chiefly in the English parts of it, it is used as an adjunct to describe any large fragment of coarse stone which has not been wrought into form by the art of man.’[[cite:" + _FC + "]]"),
    ("The neighbourhood keeps the word. Just over the parish boundary in Jordanston, the Royal Commission recorded ‘A field on the farm of Clegyrn which owes its name to a natural outcrop of rock’, visited on that same April day in 1920.[[cite:" + _IN + "]] Sian Rees, in Cadw’s guide to the monuments of Dyfed, gave the meaning of the whole name as ‘Moor of the Stones’, and Aubrey Burl, writing of the paired stones of Britain, as ‘the heath of stones’.[[cite:" + _SR + "," + _BU + "]]",
     "Mae’r gymdogaeth yn cadw’r gair. Ychydig dros ffin y plwyf yn Nhrefwrdan, cofnododd y Comisiwn Brenhinol ‘A field on the farm of Clegyrn which owes its name to a natural outcrop of rock’, a ymwelwyd ag ef ar yr un diwrnod o Ebrill yn 1920.[[cite:" + _IN + "]] Rhoddodd Sian Rees, yng nghanllaw Cadw i henebion Dyfed, ystyr yr enw cyfan fel ‘Moor of the Stones’, rhos y meini, a rhoddodd Aubrey Burl, wrth ysgrifennu am barau o feini Prydain, ‘the heath of stones’.[[cite:" + _SR + "," + _BU + "]]"),

    ("## What Stands There Today?",
     "## Beth Sy’n Sefyll Yno Heddiw?"),
    ("Cadw describes two things side by side. The first is an enclosure, a low bank about 28 metres across, about a metre wide and 0.4 metres high, built of earth or stone. Cadw gives its date and purpose as unknown, and judges it likely to be prehistoric.[[cite:" + _CR + "]]",
     "Mae Cadw yn disgrifio dau beth ochr yn ochr. Y cyntaf yw clostir, clawdd isel tua 28 metr ar draws, tua metr o led a 0.4 metr o uchder, wedi’i godi o bridd neu o gerrig. Mae Cadw yn rhoi ei ddyddiad a’i bwrpas yn anhysbys, ac yn barnu ei fod yn debygol o fod yn gynhanesyddol.[[cite:" + _CR + "]]"),
    ("The second is the standing stone, immediately north-east of the bank. It is 2.7 metres high and about 0.7 metres square at its base, and it tapers to a rounded tip.[[cite:" + _CR + "]] Rees called it ‘The fine standing stone at Rhos y Clegyrn’ and gave the same height, 2.7 metres.[[cite:" + _SR + "]]",
     "Yr ail yw’r maen hir, yn union i’r gogledd-ddwyrain o’r clawdd. Mae’n 2.7 metr o uchder a thua 0.7 metr wrth 0.7 metr yn ei fôn, ac mae’n meinhau i flaen crwn.[[cite:" + _CR + "]] Galwodd Rees ef yn ‘The fine standing stone at Rhos y Clegyrn’ a rhoi’r un uchder, 2.7 metr.[[cite:" + _SR + "]]"),

    ("## What Did the Royal Commission Find in 1920?",
     "## Beth a Gafodd y Comisiwn Brenhinol yn 1920?"),
    ("The Royal Commission entered the site in its Inventory of 1925 as ‘Rhos y Clegyrn Circle and Standing Stone’, among the stone circles of the county. The Ordnance Survey map marked ‘Remains of Circle’ here. An earlier record, the Pembrokeshire Archaeological Survey, had described ‘a circle of stones 27 yards by 22 yards’, and added that ‘there are traces of an inner circle 8 yards by 7 yards.’[[cite:" + _IR + "]]",
     "Cofnododd y Comisiwn Brenhinol y safle yn ei Restr yn 1925 fel ‘Rhos y Clegyrn Circle and Standing Stone’, ymysg cylchoedd cerrig y sir. Roedd map yr Arolwg Ordnans yn nodi ‘Remains of Circle’ yma. Roedd cofnod cynharach, Arolwg Archaeolegol Sir Benfro, wedi disgrifio ‘a circle of stones 27 yards by 22 yards’, ac ychwanegu bod ‘there are traces of an inner circle 8 yards by 7 yards.’[[cite:" + _IR + "]]"),
    ("By 1920 the stones of that ring were gone. ‘All that is visible to-day is the faint outline of a circle, from which every stone has disappeared.’ Then the visitor wrote a line that the next generation would act on: ‘Careful excavation would doubtless reveal further details.’[[cite:" + _IR + "]]",
     "Erbyn 1920 roedd meini’r cylch hwnnw wedi mynd. ‘All that is visible to-day is the faint outline of a circle, from which every stone has disappeared.’ Yna ysgrifennodd yr ymwelydd linell y byddai’r genhedlaeth nesaf yn gweithredu arni: ‘Careful excavation would doubtless reveal further details.’[[cite:" + _IR + "]]"),
    ("The tall stone was still there. ‘Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches, and tapering slightly to the base.’[[cite:" + _IR + "]] Nine feet is close to the 2.7 metres that Cadw records today, so the two records describe the same tall stone.[[cite:" + _IR + "," + _CR + "]]",
     "Roedd y maen tal yno o hyd. ‘Immediately north of the circle, and distant some 10 yards from it, is a fine erect stone, 9 feet above the surface, with a girth of 12 feet 6 inches, and tapering slightly to the base.’[[cite:" + _IR + "]] Mae naw troedfedd yn agos at y 2.7 metr y mae Cadw yn ei gofnodi heddiw, felly mae’r ddau gofnod yn disgrifio’r un maen tal.[[cite:" + _IR + "," + _CR + "]]"),
    ("The records differ on the direction: the Royal Commission set the stone north of the ring, and Cadw sets it immediately north-east of the bank. I give each as its own. Both put the stone close beside the enclosure, about ten yards or less from its edge.[[cite:" + _IR + "," + _CR + "]]",
     "Mae’r cofnodion yn wahanol o ran cyfeiriad: gosododd y Comisiwn Brenhinol y maen i’r gogledd o’r cylch, ac mae Cadw yn ei osod yn union i’r gogledd-ddwyrain o’r clawdd. Rhoddaf bob un fel ei eiddo ei hun. Mae’r ddau’n rhoi’r maen yn agos wrth y clostir, tua deg llath neu lai o’i ymyl.[[cite:" + _IR + "," + _CR + "]]"),

    ("## What Did the Excavations Show?",
     "## Beth a Ddangosodd y Cloddio?"),
    ("The careful excavation came in the 1960s. Terry John, in his book on the standing stones of west Wales, wrote: ‘One of the first stones to be excavated, in 1962 and in 1965-68, was the Rhos y Clegyrn stone, near St. Nicholas in Pembrokeshire.’[[cite:" + _TJ + "]]",
     "Daeth y cloddio gofalus yn y 1960au. Ysgrifennodd Terry John, yn ei lyfr ar feini hirion gorllewin Cymru: ‘One of the first stones to be excavated, in 1962 and in 1965-68, was the Rhos y Clegyrn stone, near St. Nicholas in Pembrokeshire.’[[cite:" + _TJ + "]]"),
    ("The report of the work, by J. M. Lewis, was printed in Archaeologia Cambrensis in 1974, under the title ‘Excavations at Rhos-y-clegyrn prehistoric site, St Nicholas, Pembs.’[[cite:" + _BG + "]] Terry John summed up its worth in a single line: ‘The excavations at Rhos y Clegyrn provided a wealth of information for archaeologists.’[[cite:" + _TJ + "]]",
     "Argraffwyd adroddiad y gwaith, gan J. M. Lewis, yn Archaeologia Cambrensis yn 1974, dan y teitl ‘Excavations at Rhos-y-clegyrn prehistoric site, St Nicholas, Pembs.’[[cite:" + _BG + "]] Crynhodd Terry John ei werth mewn un llinell: ‘The excavations at Rhos y Clegyrn provided a wealth of information for archaeologists.’[[cite:" + _TJ + "]]"),
    ("The dig found a second stone. Cadw’s record says that the dig showed the tall stone had been one of a pair, standing 10 metres apart.[[cite:" + _CR + "]] Rees drew the same conclusion: ‘Rhos y Clegyrn must therefore have originally been a paired stone’.[[cite:" + _SR + "]] The Royal Commission in 1920 had seen only one.[[cite:" + _IR + "]]",
     "Cafodd y cloddio ail faen. Dywed cofnod Cadw fod y cloddio wedi dangos bod y maen tal wedi bod yn un o bâr, yn sefyll 10 metr ar wahân.[[cite:" + _CR + "]] Daeth Rees i’r un casgliad: ‘Rhos y Clegyrn must therefore have originally been a paired stone’.[[cite:" + _SR + "]] Dim ond un a welodd y Comisiwn Brenhinol yn 1920.[[cite:" + _IR + "]]"),
    ("Next to the stones lay a stony area about 15 metres by 15 metres, running away to the north. In it was a cremation of the Bronze Age, the burnt remains of the dead laid in the ground beside the stones.[[cite:" + _CR + "]]",
     "Wrth ymyl y meini gorweddai ardal garegog tua 15 metr wrth 15 metr, yn ymestyn i ffwrdd i’r gogledd. Ynddi roedd amlosgiad o’r Oes Efydd, gweddillion llosgedig y meirw wedi’u gosod yn y ddaear wrth y meini.[[cite:" + _CR + "]]"),
    ("Pottery came out of the ground as well. Burl wrote that a food-vessel ‘and a broken slate disc came from Rhos y Clegyrn, a pair just west of the Preselis’, and that ‘Fragments of collared urn and food-vessel show that Rhos y Clegyrn was in use’ in the middle of the second millennium.[[cite:" + _BU + "]] Rees heads her entry for the site ‘Standing stone 2nd millennium’.[[cite:" + _SR + "]]",
     "Daeth crochenwaith o’r ddaear hefyd. Ysgrifennodd Burl fod llestr bwyd ‘and a broken slate disc came from Rhos y Clegyrn, a pair just west of the Preselis’, a bod ‘Fragments of collared urn and food-vessel show that Rhos y Clegyrn was in use’ yng nghanol yr ail fileniwm.[[cite:" + _BU + "]] Mae Rees yn rhoi’r pennawd ‘Standing stone 2nd millennium’ i’w chofnod am y safle.[[cite:" + _SR + "]]"),

    ("## Who Lived Here Before the Stones?",
     "## Pwy a Fu’n Byw Yma Cyn y Meini?"),
    ("The dig went deeper still. Beneath the stony area lay a cluster of seven structures, some roughly round and some rectangular.[[cite:" + _CR + "]] So the stones were raised on ground that people had already built on.",
     "Aeth y cloddio’n ddyfnach eto. O dan yr ardal garegog gorweddai clwstwr o saith adeiledd, rhai’n fras yn grwn a rhai’n betryal.[[cite:" + _CR + "]] Felly codwyd y meini ar dir yr oedd pobl eisoes wedi adeiladu arno."),
    ("Rees, writing of the first farmers of Dyfed in the Neolithic, the New Stone Age, named this place with one other: ‘Remains of houses have been found only at Clegyr Boia (no. 60) and Rhos y Clegyrn (no. 34)’.[[cite:" + _SR + "]] Clegyr Boia stands near St Davids.[[cite:" + _SR + "]]",
     "Wrth ysgrifennu am ffermwyr cyntaf Dyfed yn yr Oes Neolithig, Oes Newydd y Cerrig, enwodd Rees y lle hwn gydag un arall: ‘Remains of houses have been found only at Clegyr Boia (no. 60) and Rhos y Clegyrn (no. 34)’.[[cite:" + _SR + "]] Saif Clegyr Boia ger Tyddewi.[[cite:" + _SR + "]]"),
    ("Those people farmed. Astrid Caseldine, gathering the evidence for the ancient environment of Wales, listed Rhos-y-Clegyrn among the Neolithic sites ‘to have produced cereal pollen’, with Trefignath on Anglesey, and wrote that ‘Wheat pollen was identified at Rhos-y-Clegyrn’.[[cite:" + _CA + "]] Wheat was grown on this rhos long before the stones went up.",
     "Roedd y bobl hynny’n ffermio. Rhestrodd Astrid Caseldine, wrth gasglu’r dystiolaeth am amgylchedd hynafol Cymru, Ros-y-Clegyrn ymysg y safleoedd Neolithig sydd ‘to have produced cereal pollen’, gyda Threfignath ym Môn, ac ysgrifennodd fod ‘Wheat pollen was identified at Rhos-y-Clegyrn’.[[cite:" + _CA + "]] Tyfwyd gwenith ar y rhos hon ymhell cyn codi’r meini."),
    ("Stone tools have been found in the fields around. The National Museum’s catalogue of its Mesolithic and Neolithic collections lists prehistoric stone tools from ‘a ploughed field near the prehistoric site of Rhos y Clegyrn’, and more from ‘the vicinity of the prehistoric site’.[[cite:" + _NM + "]]",
     "Cafwyd offer carreg yn y caeau o gwmpas. Mae catalog yr Amgueddfa Genedlaethol o’i chasgliadau Mesolithig a Neolithig yn rhestru offer carreg cynhanesyddol o ‘a ploughed field near the prehistoric site of Rhos y Clegyrn’, a rhagor o ‘the vicinity of the prehistoric site’.[[cite:" + _NM + "]]"),
    ("The tomb on the hill above belongs to the same people. Ffyst Samson, 0.6 miles away, is a Neolithic burial chamber, which Cadw dates to about 4,400 to 2,900 BC.[[cite:" + _FS + "]] The farmers who grew wheat at Rhos y Clegyrn and the builders of that tomb shared this small corner of Pencaer.",
     "Mae’r bedd ar y bryn uwchben yn perthyn i’r un bobl. Siambr gladdu Neolithig yw Ffyst Samson, 0.6 milltir i ffwrdd, y mae Cadw yn ei dyddio i tua 4,400 i 2,900 CC.[[cite:" + _FS + "]] Roedd y ffermwyr a dyfai wenith yn Rhos y Clegyrn ac adeiladwyr y bedd hwnnw yn rhannu’r gornel fach hon o Ben-caer."),

    ("## A Pair of Stones on Pencaer",
     "## Pâr o Feini ar Ben-caer"),
    ("Standing stones are dated by Cadw to the Bronze Age, about 2300 to 800 BC.[[cite:" + _FD + "]] At Rhos y Clegyrn the Bronze Age cremation and the urn and food-vessel pottery belong to that age, and they give the stones their place in it.[[cite:" + _CR + "," + _BU + "]]",
     "Mae Cadw yn dyddio meini hirion i’r Oes Efydd, tua 2300 i 800 CC.[[cite:" + _FD + "]] Yn Rhos y Clegyrn mae’r amlosgiad o’r Oes Efydd a’r crochenwaith wrn a llestr bwyd yn perthyn i’r oes honno, ac maen nhw’n rhoi i’r meini eu lle ynddi.[[cite:" + _CR + "," + _BU + "]]"),
    ("Rhos y Clegyrn is one of a whole family of paired stones. Burl counted it among the ‘Welsh pairs’ in his survey of the stone rows of Britain, Ireland and Brittany, and Colin Burgess wrote of it as one such pair and listed its dig report.[[cite:" + _BU + "," + _BG + "]] Terry John named it with Stackpole, St Ishmael’s and Parc Maen among the dug stones of Pembrokeshire.[[cite:" + _TJ + "]]",
     "Mae Rhos y Clegyrn yn un o deulu cyfan o feini mewn parau. Cyfrifodd Burl ef ymysg y ‘Welsh pairs’ yn ei arolwg o resi cerrig Prydain, Iwerddon a Llydaw, ac ysgrifennodd Colin Burgess amdano fel un pâr o’r fath a rhestru adroddiad ei gloddio.[[cite:" + _BU + "," + _BG + "]] Enwodd Terry John ef gyda Stackpole, St Ishmael’s a Pharc Maen ymysg meini cloddiedig Sir Benfro.[[cite:" + _TJ + "]]"),
    ("Pencaer has other tall stones of the same age. The Ffynnon Druidion stone, 2.25 metres high, and the Parc Hen stone below Carn Wnda are told on the page for Ffyst Samson.[[cite:" + _FD + "," + _PH + "]] With Rhos y Clegyrn they mark out the peninsula as a place where the people of the Bronze Age raised stones that still stand.",
     "Mae gan Ben-caer feini tal eraill o’r un oes. Adroddir hanes maen Ffynnon Druidion, 2.25 metr o uchder, a maen Parc Hen islaw Carn Wnda ar y dudalen am Ffyst Samson.[[cite:" + _FD + "," + _PH + "]] Gyda Rhos y Clegyrn maen nhw’n nodi’r penrhyn fel lle y cododd pobl yr Oes Efydd feini sy’n sefyll o hyd."),

    ("## The Cross at Cemetery Cross Roads",
     "## Y Groes wrth Groesffordd y Fynwent"),
    ("Thousands of years later, the people of Pencaer carved crosses on stone. One stands 2.7 miles north-north-east of Rhos y Clegyrn, at the crossroads by the cemetery on the hill above Goodwick, 0.8 miles to the town’s north-west and 0.2 miles east of the Carn Wnda burial chamber.[[cite:" + _CC + "," + _CWN + "]] Cadw’s record for Carn Wnda names it among that tomb’s neighbours.[[cite:" + _CWN + "]]",
     "Filoedd o flynyddoedd yn ddiweddarach, cerfiodd pobl Pen-caer groesau ar faen. Saif un 2.7 milltir i’r gogledd-gogledd-ddwyrain o Ros y Clegyrn, wrth y groesffordd ger y fynwent ar y bryn uwchben Wdig, 0.8 milltir i’r gogledd-orllewin o’r dref a 0.2 milltir i’r dwyrain o siambr gladdu Carn Wnda.[[cite:" + _CC + "," + _CWN + "]] Mae cofnod Cadw ar gyfer Carn Wnda yn ei henwi ymysg cymdogion y bedd hwnnw.[[cite:" + _CWN + "]]"),
    ("Cadw describes a small slab, 1 metre high and 0.7 metres wide, set into the bank on the south-east side of the crossroads. A double-outline cross is incised on its front face. Cadw dates it, probably, to the Middle Ages.[[cite:" + _CC + "]]",
     "Mae Cadw yn disgrifio slab bach, 1 metr o uchder a 0.7 metr o led, wedi’i osod yn y clawdd ar ochr dde-ddwyreiniol y groesffordd. Mae croes amlinell ddwbl wedi’i thorri ar ei wyneb blaen. Mae Cadw yn ei dyddio, yn ôl pob tebyg, i’r Oesoedd Canol.[[cite:" + _CC + "]]"),
    ("The Cambrian Archaeological Association passed this way on 16 August 1883, on a day spent among the monuments of ‘the whole of the promontory of Pencaer’, which, its report says, ‘abounds in cromlechs and stone remains’. Its report recorded: ‘At an angle of the cross roads, on the way to Llanwnda, stands a stone with an inscribed cross, one of four that existed within memory.’[[cite:" + _AC83 + "]]",
     "Daeth Cymdeithas Hynafiaethau Cymru heibio ar 16 Awst 1883, ar ddiwrnod a dreuliwyd ymysg henebion ‘the whole of the promontory of Pencaer’, sydd, yn ôl ei hadroddiad, yn ‘abounds in cromlechs and stone remains’. Cofnododd ei hadroddiad: ‘At an angle of the cross roads, on the way to Llanwnda, stands a stone with an inscribed cross, one of four that existed within memory.’[[cite:" + _AC83 + "]]"),
    ("The Royal Commission’s visitor came on 24 May 1921. The visitor found the stone ‘Built into the wall at the cemetery cross roads’, with ‘a cross of rude character’, 2 feet long, ‘formed by two incised lines’ and with no circle round it. ‘It is said locally that the other corners of these cross roads bore similarly marked stones within almost living memory. Two fields at this spot are known as Parc y groes.’[[cite:" + _IC + "]]",
     "Daeth ymwelydd y Comisiwn Brenhinol ar 24 Mai 1921. Cafodd y maen ‘Built into the wall at the cemetery cross roads’, â ‘a cross of rude character’, 2 droedfedd o hyd, ‘formed by two incised lines’ a heb gylch o’i hamgylch. ‘It is said locally that the other corners of these cross roads bore similarly marked stones within almost living memory. Two fields at this spot are known as Parc y groes.’[[cite:" + _IC + "]]"),
    ("Parc y groes is the field of the cross. So the fields kept the memory of the crosses after three of the four stones had gone, and one carved stone still marks the corner where the roads meet.[[cite:" + _IC + "," + _CC + "]]",
     "Parc y groes yw cae’r groes. Felly cadwodd y caeau gof y croesau ar ôl i dri o’r pedwar maen fynd, ac mae un maen cerfiedig yn dal i nodi’r gornel lle mae’r ffyrdd yn cyfarfod.[[cite:" + _IC + "," + _CC + "]]"),

    ("## Llanwnwr and Its Cross-Slab",
     "## Llanwnwr a’i Groes-slab"),
    ("The second carved stone stands at Llanwnwr, a farm on the northern side of Pencaer, 3.3 miles north-north-west of Rhos y Clegyrn and 1.3 miles north-west of the Garn Gilfach burial chamber. Cadw’s record for Garn Gilfach names the cross-slab at Llanwnwr among its neighbours.[[cite:" + _CL + "," + _CGG + "]]",
     "Saif yr ail faen cerfiedig yn Llanwnwr, fferm ar ochr ogleddol Pen-caer, 3.3 milltir i’r gogledd-gogledd-orllewin o Ros y Clegyrn ac 1.3 milltir i’r gogledd-orllewin o siambr gladdu Garn Gilfach. Mae cofnod Cadw ar gyfer Garn Gilfach yn enwi’r groes-slab yn Llanwnwr ymysg ei chymdogion.[[cite:" + _CL + "," + _CGG + "]]"),
    ("The name begins with llan, a church, and the farm stands on holy ground. The Royal Commission recorded ‘Llanwnwr Chapel and Burial Ground’: ‘This is the larger and more important of the two chapels subordinate to Llanwnda church mentioned by Browne Willis in his Parochiale Wallicana. The site was in or close to the fold-yard of the farm-house of Llanwnwr, 2½ miles west by north of the parish church.’[[cite:" + _IL + "]]",
     "Mae’r enw’n dechrau â llan, eglwys, ac mae’r fferm yn sefyll ar dir sanctaidd. Cofnododd y Comisiwn Brenhinol ‘Llanwnwr Chapel and Burial Ground’: ‘This is the larger and more important of the two chapels subordinate to Llanwnda church mentioned by Browne Willis in his Parochiale Wallicana. The site was in or close to the fold-yard of the farm-house of Llanwnwr, 2½ miles west by north of the parish church.’[[cite:" + _IL + "]]"),
    ("The graves of the old chapel lie under the farmyard. ‘A considerable number of flag-lined graves have from time to time been brought to light in the yard, and after rain the outlines of burials can be traced.’[[cite:" + _IL + "]] When the Cambrian Archaeological Association came in 1883, ‘a number of graves dug in the surface of the rock were seen in the yard, and a small one was opened for the occasion. They were not more than a foot in depth; and some of them were said to have contained ashes as well as bones.’[[cite:" + _AC83 + "]]",
     "Mae beddau’r hen gapel o dan fuarth y fferm. ‘A considerable number of flag-lined graves have from time to time been brought to light in the yard, and after rain the outlines of burials can be traced.’[[cite:" + _IL + "]] Pan ddaeth Cymdeithas Hynafiaethau Cymru yn 1883, ‘a number of graves dug in the surface of the rock were seen in the yard, and a small one was opened for the occasion. They were not more than a foot in depth; and some of them were said to have contained ashes as well as bones.’[[cite:" + _AC83 + "]]"),
    ("The same report noted two more things at the farm: ‘A sculptured stone, now serving as a gate-post, was found near it, and in the dingle, a little below the house, the remains of a quern’, the stone on which corn was ground.[[cite:" + _AC83 + "]]",
     "Nododd yr un adroddiad ddau beth arall ar y fferm: ‘A sculptured stone, now serving as a gate-post, was found near it, and in the dingle, a little below the house, the remains of a quern’, y maen y malwyd ŷd arno.[[cite:" + _AC83 + "]]"),
    ("The Royal Commission’s visitor found ‘Standing against the front of the farm-house’ a cross stone ‘which was removed, some few years ago, from the granary steps. It carries a plain cross within a circle, the lower limb being extended beyond the circle.’ The cross was 22 inches long, the circle 14 inches across, and the whole stone 63 inches high.[[cite:" + _IL + "]]",
     "Cafodd ymwelydd y Comisiwn Brenhinol ‘Standing against the front of the farm-house’ faen croes ‘which was removed, some few years ago, from the granary steps. It carries a plain cross within a circle, the lower limb being extended beyond the circle.’ Roedd y groes yn 22 modfedd o hyd, y cylch yn 14 modfedd ar draws, a’r maen cyfan yn 63 modfedd o uchder.[[cite:" + _IL + "]]"),
    ("Cadw describes the slab standing in the farmhouse forecourt today, 5 feet 5 inches high, with a cross within a circle incised on its face and the lower limb projecting. Its record says the stone was found built into the wall of an outhouse, and dates it, probably, to the Middle Ages.[[cite:" + _CL + "]] Each record tells where the stone had been put to use about the farm in its own words, and I give each as its own.[[cite:" + _IL + "," + _CL + "]]",
     "Mae Cadw yn disgrifio’r slab sy’n sefyll ar fuarth blaen y ffermdy heddiw, 5 troedfedd 5 modfedd o uchder, â chroes o fewn cylch wedi’i thorri ar ei wyneb a’r fraich isaf yn ymestyn allan. Dywed ei gofnod fod y maen wedi’i ganfod wedi’i adeiladu i mewn i fur tŷ allan, ac mae’n ei ddyddio, yn ôl pob tebyg, i’r Oesoedd Canol.[[cite:" + _CL + "]] Mae pob cofnod yn dweud yn ei eiriau ei hun lle y rhoddwyd y maen ar waith o gwmpas y fferm, a rhoddaf bob un fel ei eiddo ei hun.[[cite:" + _IL + "," + _CL + "]]"),
    ("The fields round the farm hold an older memory too. ‘The field immediately north-west of Llanwnwr farm-house is still known by the name “Cromlech”’, the Royal Commission wrote, ‘but nothing is known of the cromlech which doubtless stood here. The surface of the field is rough and stony.’[[cite:" + _IL + "]]",
     "Mae’r caeau o gwmpas y fferm yn dal cof hŷn hefyd. ‘The field immediately north-west of Llanwnwr farm-house is still known by the name “Cromlech”’, ysgrifennodd y Comisiwn Brenhinol, ‘but nothing is known of the cromlech which doubtless stood here. The surface of the field is rough and stony.’[[cite:" + _IL + "]]"),

    ("## Which Saint Belongs to Llanwnwr?",
     "## Pa Sant Sy’n Perthyn i Lanwnwr?"),
    ("In a note to its entry for the chapel, the Royal Commission added: ‘The dedication is said by Rees (Welsh Saints), to have been to St. Gynyr, father of St. Non and grandfather of St. David.’[[cite:" + _IL + "]]",
     "Mewn nodyn i’w gofnod am y capel, ychwanegodd y Comisiwn Brenhinol: ‘The dedication is said by Rees (Welsh Saints), to have been to St. Gynyr, father of St. Non and grandfather of St. David.’[[cite:" + _IL + "]]"),
    ("Rice Rees, in his Essay on the Welsh Saints of 1836, told of Gynyr of Caer Gawch as the ruler of ‘a district in Pembrokeshire, since called Pebidiog or Dewsland, in which the town of St. David’s is situated’, the very hundred to which Pencaer belongs. His daughters were ‘Non, the mother of St. David, and Gwen, the mother of St Cybi.’[[cite:" + _RS + "," + _F4L + "]]",
     "Adroddodd Rice Rees, yn ei Essay on the Welsh Saints yn 1836, am Gynyr o Gaer Gawch fel llywodraethwr ‘a district in Pembrokeshire, since called Pebidiog or Dewsland, in which the town of St. David’s is situated’, yr union gantref y mae Pen-caer yn perthyn iddo. Ei ferched oedd ‘Non, the mother of St. David, and Gwen, the mother of St Cybi.’[[cite:" + _RS + "," + _F4L + "]]"),
    ("And Rees gave the reason Gynyr is counted a saint: he ‘is said to have embraced a religious life, having given all his lands to the Church, for which reason he has been enrolled among the saints.’[[cite:" + _RS + "]] So, by the Royal Commission’s note, a chapel on Pencaer carries the name of the grandfather of Dewi Sant, the patron saint of Wales.[[cite:" + _IL + "," + _RS + "]]",
     "A rhoddodd Rees y rheswm y cyfrifir Gynyr yn sant: ‘is said to have embraced a religious life, having given all his lands to the Church, for which reason he has been enrolled among the saints.’[[cite:" + _RS + "]] Felly, yn ôl nodyn y Comisiwn Brenhinol, mae capel ar Ben-caer yn cario enw taid Dewi Sant, nawddsant Cymru.[[cite:" + _IL + "," + _RS + "]]"),
    ("The mother church of Llanwnwr is Llanwnda, the church of Gwyndaf, whose dedication Samuel Lewis gave to ‘St. Gwyndav’.[[cite:" + _L4 + "]] Gwyndaf’s story and the great tomb on the crag above his church are told on the page for Carn Wnda.",
     "Mam-eglwys Llanwnwr yw Llanwnda, eglwys Gwyndaf, y rhoddodd Samuel Lewis ei chysegriad i ‘St. Gwyndav’.[[cite:" + _L4 + "]] Adroddir hanes Gwyndaf a’r bedd mawr ar y graig uwchben ei eglwys ar y dudalen am Garn Wnda."),

    ("## The Other Crosses of Pencaer",
     "## Croesau Eraill Pen-caer"),
    ("The two scheduled crosses are not alone. In 1883 the Association found that at Llanwnda church ‘The chancel walls, lately rebuilt, have several early crosses built up into them which were found in the foundations’, and that ‘On the way from the village, at Pont Eglwys, there is a stone with a cross inscribed on it, which now forms one of the supporters of the bridge.’[[cite:" + _AC83 + "]]",
     "Nid yw’r ddwy groes gofrestredig ar eu pennau eu hunain. Yn 1883 cafodd y Gymdeithas fod ‘The chancel walls, lately rebuilt, have several early crosses built up into them which were found in the foundations’ yn eglwys Llanwnda, a bod ‘On the way from the village, at Pont Eglwys, there is a stone with a cross inscribed on it, which now forms one of the supporters of the bridge.’[[cite:" + _AC83 + "]]"),
    ("The Royal Commission measured the church crosses in 1921. One is a double-lined cross, 19 inches by 14; another, 17 inches by 10, has three bars carved across its head; a third is ‘A plain incised cross with a single line border and rounded head’. A gravestone found in the church wall in August 1881 carries ‘a large rudely-formed face’ under a St Andrew’s cross, on a stone 54 inches long.[[cite:" + _ICH + "]]",
     "Mesurodd y Comisiwn Brenhinol groesau’r eglwys yn 1921. Croes ddwbl ei llinell yw un, 19 modfedd wrth 14; mae gan un arall, 17 modfedd wrth 10, dri bar wedi’u cerfio ar draws ei phen; mae’r drydedd yn ‘A plain incised cross with a single line border and rounded head’. Mae carreg fedd a gafwyd ym mur yr eglwys ym mis Awst 1881 yn dwyn ‘a large rudely-formed face’ dan groes Sant Andreas, ar faen 54 modfedd o hyd.[[cite:" + _ICH + "]]"),
    ("At St Nicholas, close to Rhos y Clegyrn, the parish church keeps the stone of Tunccetace, wife of Daari, and two more inscribed pillar stones; they are told on the page for Ffyst Samson.[[cite:" + _ISN + "]] Taken together, the crosses at the crossroads, at Llanwnwr, at Pont Eglwys and in the walls of Llanwnda show a peninsula marked again and again with the sign of the faith.[[cite:" + _CC + "," + _CL + "," + _AC83 + "," + _ICH + "]]",
     "Yn Sain Nicolas, yn agos at Ros y Clegyrn, mae eglwys y plwyf yn cadw maen Tunccetace, gwraig Daari, a dau faen piler arysgrifedig arall; adroddir eu hanes ar y dudalen am Ffyst Samson.[[cite:" + _ISN + "]] Gyda’i gilydd, mae’r croesau wrth y groesffordd, yn Llanwnwr, ym Mhont Eglwys ac ym muriau Llanwnda yn dangos penrhyn wedi’i nodi dro ar ôl tro ag arwydd y ffydd.[[cite:" + _CC + "," + _CL + "," + _AC83 + "," + _ICH + "]]"),

    ("## Pencaer Through the Ages",
     "## Pen-caer Drwy’r Oesoedd"),
    ("These three monuments span the long story of Pencaer. At Rhos y Clegyrn the first farmers built their houses and grew wheat on the open rhos; in the Bronze Age a pair of tall stones was raised there and the dead were laid beside them. The Royal Commission found one stone standing and the ring of an enclosure in 1920, and the dig of the 1960s brought the rest back to light.[[cite:" + _SR + "," + _CA + "," + _CR + "," + _IR + "," + _TJ + "]]",
     "Mae’r tair heneb hyn yn rhychwantu hanes hir Pen-caer. Yn Rhos y Clegyrn cododd y ffermwyr cyntaf eu tai a thyfu gwenith ar y rhos agored; yn yr Oes Efydd codwyd pâr o feini tal yno a gosodwyd y meirw wrth eu hymyl. Cafodd y Comisiwn Brenhinol un maen yn sefyll a chylch clostir yn 1920, a daeth cloddio’r 1960au â’r gweddill yn ôl i’r golau.[[cite:" + _SR + "," + _CA + "," + _CR + "," + _IR + "," + _TJ + "]]"),
    ("Long afterwards, the Christian people of the same peninsula cut crosses on stone at a crossroads and at a chapel that the Royal Commission’s note gives to Gynyr, grandfather of Dewi Sant. The names of the land carried every age forward: Rhos y Clegyrn, the moor of the stones; Parc y groes, the field of the cross; and the field at Llanwnwr still called Cromlech. Moor, stone and cross stand together on Pencaer to this day.[[cite:" + _CC + "," + _CL + "," + _IL + "," + _IC + "," + _SR + "]]",
     "Ymhell wedyn, torrodd pobl Gristnogol yr un penrhyn groesau ar faen wrth groesffordd ac wrth gapel y mae nodyn y Comisiwn Brenhinol yn ei roi i Gynyr, taid Dewi Sant. Cariodd enwau’r tir bob oes ymlaen: Rhos y Clegyrn, rhos y meini; Parc y groes, cae’r groes; a’r cae yn Llanwnwr a elwir Cromlech o hyd. Mae rhos, maen a chroes yn sefyll gyda’i gilydd ar Ben-caer hyd heddiw.[[cite:" + _CC + "," + _CL + "," + _IL + "," + _IC + "," + _SR + "]]"),

    ("## More to Read",
     "## Rhagor i’w Ddarllen"),
    ("-> place-ffyst-samson-and-the-stones-of-pencaer.html | Ffyst Samson and the Stones of Pencaer",
     "-> place-ffyst-samson-and-the-stones-of-pencaer.html | Ffyst Samson a Meini Pen-caer"),
    ("-> place-garn-gilfach-pencaer.html | Garn Gilfach, Pencaer",
     "-> place-garn-gilfach-pencaer.html | Garn Gilfach, Pen-caer"),
    ("-> place-carn-wnda-llanwnda.html | Carn Wnda and Gwyndaf’s Church",
     "-> place-carn-wnda-llanwnda.html | Carn Wnda ac Eglwys Gwyndaf"),
    ("-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen and Pen-rhiw, Goodwick",
     "-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen a Phen-rhiw, Wdig"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> story-clegyr-boia.html | Clegyr Boia Above St Davids",
     "-> story-clegyr-boia.html | Clegyr Boia uwchben Tyddewi"),
    ("-> place-trefignath-chambered-tomb.html | Trefignath, Anglesey",
     "-> place-trefignath-chambered-tomb.html | Trefignath, Môn"),
    ("-> person-dewi-sant.html | Dewi Sant, Patron Saint of Wales",
     "-> person-dewi-sant.html | Dewi Sant, Nawddsant Cymru"),
    ("-> person-non.html | Saint Non, Mother of Dewi",
     "-> person-non.html | Santes Non, Mam Dewi"),
    ("-> event-the-last-invasion-of-britain.html | The French Landing on Pencaer, 1797",
     "-> event-the-last-invasion-of-britain.html | Glaniad y Ffrancwyr ar Ben-caer, 1797"),
    ("-> town-fishguard.html | Fishguard",
     "-> town-fishguard.html | Abergwaun"),
    ("-> town-goodwick.html | Goodwick",
     "-> town-goodwick.html | Wdig"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddau Mawr Carreg Cymru"),
])

PLACES = [
    ("rhos-y-clegyrn-and-the-crosses-of-pencaer", "Rhos y Clegyrn and the Crosses of Pencaer", "Rhos y Clegyrn a Chroesau Pen-caer", "ancient", 51.97829, -5.03977,
     "Bronze Age", "stone", "",
     "Three scheduled monuments on Pencaer west of Fishguard: the Rhos y Clegyrn standing stone and enclosure, dug in the 1960s, and the medieval cross-carved stones at Cemetery Cross Roads and Llanwnwr.",
     "Tair heneb gofrestredig ar Ben-caer i’r gorllewin o Abergwaun: maen hir a chlostir Rhos y Clegyrn, a gloddiwyd yn y 1960au, a’r meini â chroesau o’r Oesoedd Canol wrth Groesffordd y Fynwent ac yn Llanwnwr."),
]

PHOTOS = {
 "rhos-y-clegyrn-and-the-crosses-of-pencaer": ("Maenhir Rhos-y-Clegyrn- Rhos-y-Clegyrn Standing Stone - geograph.org.uk - 7560849.jpg", "The tall standing stone of Rhos y Clegyrn on the moor of Pencaer", "Maen hir tal Rhos y Clegyrn ar rostir Pen-caer", "Alan Richards, CC BY-SA 2.0"),
}
