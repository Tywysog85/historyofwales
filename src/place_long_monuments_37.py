"""The fuller place pages, monuments of Wales, batch 19, part 37 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for eight Bronze Age standing stones of north Pembrokeshire, between
Mathry, Hayscastle and Wolfscastle on the east side of Dewisland.
Page "standing-stones-of-hayscastle-and-wolfscastle", pinned at the middle stone of the Trehale alignment: Standing
Stone 100 m ENE of Blaen-llyn (PE507), Standing Stone 270 m NW of Trehale House (PE508), Standing Stone 200 m ENE of
Trehale House (PE509), Standing Stone 400 m NE of Pen-lan-Mabws (PE510), Ty-Newydd-Grug Standing Stone (PE297),
Rhyndaston-Fawr Standing Stone (PE266), Lower Broad Moor Standing Stone (PE355) and Standing Stone 450 m SSE of Lower
Broadmoor Farm (PE512).
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night19.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; the record numbers are exact, the address words after them follow the site's pattern and were not
opened; no Coflein record numbers were gathered, so no Coflein cite is given), and old printed accounts read on
archive.org, every figure checked against the page image: the Royal Commission's Inventory of the Ancient Monuments in
Wales and Monmouthshire, VII, County of Pembroke (1925), Hayscastle nos. 301-303, 305, 305A and 306 (pp. 115-117),
Mathry no. 664 (p. 219) and no. 671 (p. 221), St Dogwells no. 1016 (p. 363) and St Edrens nos. 1027-1028 (p. 366);
Richard Fenton, A Historical Tour through Pembrokeshire (1811), p. 24 (his note on the maen hir) and pp. 329-331
(Trefgarn and Ford); Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Edren's, St.' and 'Mathrey'; Geiriadur
Prifysgol Cymru, 'gweirglodd'; and the site's cites m32-lewis-hayscastle, m29-lewis-dogwells, m29-fenton-wolfscastle,
m09-gpc-carreg, m29-gpc-parc and m16-gpc-maen.
Care taken: the Inventory's figures were read on the page image (OCR misreads: 300 yards, not 800; 8 feet 3 inches,
not 8 feet 8; 30 yards, not 80; Tithe No. 320, not 820). The Inventory's stones are matched to Cadw's by the
Inventory's own latitude and longitude: no. 664 (51 55 4, 5 1 11) = PE297, 0.03 miles; no. 1016 (51 54 34, 4 58 38)
= PE355, 0.06 miles. The Inventory's Trehale Stone, no. 1028 (51 55 6, 5 4 32), lies 0.1 miles from PE509 but its
height (8 feet 3 inches) is not that of any of Cadw's three Trehale stones, so the page gives it as the Commission's
own entry and ties it to none of them. Penlan ole (no. 1027), a blasted stone, is told only as the Commission recorded
it. Cadw's 'alignment of three standing stones' is used as Cadw uses it; nothing is claimed about what it points to.
Grug in Ty-Newydd-Grug is not glossed (GPC gives grug, heather, and also grug as a form of crug). Where Cadw's and the
Inventory's heights differ, each is given as its own. Distances from lat/lon (Cadw records; Mathry 51.946, -5.087;
Wolfscastle 51.8727, -4.9679; Haverfordwest 51.8017, -4.9691; Fishguard 51.9938, -4.9763; Carreg Samson 51.960,
-5.135; Garn Turne 51.90720, -4.93855; Hayscastle church, Inventory no. 306, 51 53 20, 5 3 30; Tre-Wallter Llwyd
51.94340, -5.10301; Pen-Lan-Mebws-Uchaf 51.92790, -5.06460; Tre-Howell 51.91780, -5.06744; Clyn-Ffwrn 51.91870,
-5.05813): Blaen-llyn to Trehale middle 300 m ESE; middle to SE stone 400 m ESE; NW to SE stone 0.4 mi (700 m) ESE;
middle to Pen-lan-Mabws stone 0.6 mi NNE; Pen-lan-Mabws stone to the Pen-Lan-Mebws-Uchaf chamber 0.6 mi E, to Mathry
1.3 mi NNW, to Tre-Wallter Llwyd 1.5 mi NW; SE stone to Tre-Howell 0.4 mi ESE, to Clyn-Ffwrn 0.8 mi E; middle stone
to Mathry 1.7 mi N, to Carreg Samson 3.5 mi NW, to Ty-Newydd-Grug 2.7 mi E, to Rhyndaston-Fawr 3.2 mi SSE, to Lower
Broad Moor 4.5 mi E, to Fishguard 6.8 mi NE, to Haverfordwest 9.6 mi SSE; Ty-Newydd-Grug to Lower Broad Moor 1.8 mi
ESE, to Fishguard 5.5 mi NNE, to Garn Turne 3.5 mi ESE; Rhyndaston-Fawr to Hayscastle church 0.8 mi N, to the
Rhyndaston Fawr tumulus 0.1 mi SSW, to Hayscastle Tump 0.6 mi SE, to Ty-Newydd-Grug 3.3 mi NNE, to Lower Broad Moor
4.1 mi ENE, to Wolfscastle 3.9 mi E, to Haverfordwest 6.5 mi SE; Lower Broad Moor to the stone SSE 250 m, to Garn
Turne 1.7 mi E, to Wolfscastle 2.6 mi S, to Fishguard 5.8 mi N, to Haverfordwest 7.5 mi S; Penlan ole 0.6 mi ENE of
the Trehale SE stone.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m37-.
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
_FEN = ("Richard Fenton (Wellcome Collection copy on the Internet Archive)",
        "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)")
_INVBY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (" + _SCAN[1] + ")")
_LEW = ("Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")")
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
_INV = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), "

_BL = "m37-cadw-blaenllyn"
_TM = "m37-cadw-trehale-nw"
_TS = "m37-cadw-trehale-ene"
_PL = "m37-cadw-penlan"
_TG = "m37-cadw-tynewydd"
_RF = "m37-cadw-rhyndaston"
_LB = "m37-cadw-broadmoor"
_BS = "m37-cadw-broadmoor-sse"
_TRE = ",".join([_BL, _TM, _TS])
_ALL = ",".join([_BL, _TM, _TS, _PL, _TG, _RF, _LB, _BS])
_IHA = "m37-inv-hayscastle"
_ITG = "m37-inv-tynewydd"
_IDO = "m37-inv-dogwells"
_IED = "m37-inv-edrens"
_FMH = "m37-fenton-maenhir"
_FTR = "m37-fenton-trefgarn"
_LED = "m37-lewis-edrens"
_LMA = "m37-lewis-mathrey"
_GGW = "m37-gpc-gweirglodd"
_LHA = "m32-lewis-hayscastle"
_LDO = "m29-lewis-dogwells"
_FWO = "m29-fenton-wolfscastle"
_GCA = "m09-gpc-carreg"
_GPA = "m29-gpc-parc"
_GMA = "m16-gpc-maen"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BL] = src(
    "Cadw: PE507", "Cadw: PE507", "Standing Stone 100 m ENE of Blaen-llyn, Hayscastle, scheduled monument PE507", *_CADW,
    "Cadw’s description: a fine standing stone on a south-facing slope, 1.3 m tall, 1.1 m wide and 0.8 m deep, oriented north to south, with a bluntly pointed top; very pitted, with quartz inclusions. Standing stones are believed to be of religious or ceremonial significance and are dated to the Bronze Age (about 2300–800 BC). It is the north-western member of an alignment of three standing stones.",
    "Disgrifiad Cadw: maen hir gwych ar lethr sy’n wynebu’r de, 1.3 m o uchder, 1.1 m o led a 0.8 m o ddyfnder, yn wynebu o’r gogledd i’r de, a’i frig yn bigfain swrth; mae’n dyllog iawn, a darnau o gwarts ynddo. Credir bod meini hirion o arwyddocâd crefyddol neu seremonïol, ac fe’u dyddir i’r Oes Efydd (tua 2300–800 CC). Hwn yw aelod gogledd-orllewinol rhes o dri maen hir.",
    url=_AM + "131610-standing-stone-100m-ene-of-blaen-llyn-hayscastle")
CITES[_TM] = src(
    "Cadw: PE508", "Cadw: PE508", "Standing Stone 270 m NW of Trehale House, Hayscastle, scheduled monument PE508", *_CADW,
    "Cadw’s description: a standing stone in an enclosed field on a south-facing slope, 1.25 m tall, 1.1 m wide and 0.8 m deep, oriented north-west to south-east and tapering to a point, with many quartz inclusions. It is the middle member of an alignment of three standing stones, of the Bronze Age.",
    "Disgrifiad Cadw: maen hir mewn cae caeedig ar lethr sy’n wynebu’r de, 1.25 m o uchder, 1.1 m o led a 0.8 m o ddyfnder, yn wynebu o’r gogledd-orllewin i’r de-ddwyrain ac yn meinhau i bwynt, a llawer o ddarnau cwarts ynddo. Hwn yw aelod canol rhes o dri maen hir, o’r Oes Efydd.",
    url=_AM + "131614-standing-stone-270m-north-west-of-trehale-house-hayscastle")
CITES[_TS] = src(
    "Cadw: PE509", "Cadw: PE509", "Standing Stone 200 m ENE of Trehale House, Hayscastle, scheduled monument PE509", *_CADW,
    "Cadw’s description: a standing stone in an enclosed field on a south-facing slope, 1.6 m tall, 1.1 m wide and 0.75 m deep, oriented east-south-east to west-north-west, with a blunt rounded point; weathered, with brown and white quartz inclusions. It is the south-eastern member of an alignment of three standing stones, of the Bronze Age.",
    "Disgrifiad Cadw: maen hir mewn cae caeedig ar lethr sy’n wynebu’r de, 1.6 m o uchder, 1.1 m o led a 0.75 m o ddyfnder, yn wynebu o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin, a’i bwynt yn grwn swrth; mae wedi hindreulio, a darnau o gwarts brown a gwyn ynddo. Hwn yw aelod de-ddwyreiniol rhes o dri maen hir, o’r Oes Efydd.",
    url=_AM + "131612-standing-stone-200m-ene-of-trehale-house-hayscastle")
CITES[_PL] = src(
    "Cadw: PE510", "Cadw: PE510", "Standing Stone 400 m NE of Pen-lan-Mabws, Mathry, scheduled monument PE510", *_CADW,
    "Cadw’s description: a large, squat standing stone on the north-west shoulder of a hill, 1.3 m tall, 1.0 m wide and 0.8 m deep, 2.8 m round; it leans slightly to the north-west and has a rounded top. Strumble Head and St George’s Channel can be seen to the north. Standing stones are thought to be of religious or ceremonial significance and are dated to the Bronze Age; the stone is a local landmark and one of a number of stones nearby.",
    "Disgrifiad Cadw: maen hir mawr, sgwat ar ysgwydd ogledd-orllewinol bryn, 1.3 m o uchder, 1.0 m o led a 0.8 m o ddyfnder, 2.8 m o’i amgylch; mae’n pwyso ychydig tua’r gogledd-orllewin a’i frig yn grwn. Gellir gweld Pen Strwmbl a Sianel San Siôr i’r gogledd. Credir bod meini hirion o arwyddocâd crefyddol neu seremonïol, ac fe’u dyddir i’r Oes Efydd; mae’r maen yn dirnod lleol ac yn un o nifer o feini gerllaw.",
    url=_AM + "131619-standing-stone-400m-north-east-of-pen-lan-mabws-mathry")
CITES[_TG] = src(
    "Cadw: PE297", "Cadw: PE297", "Ty-Newydd-Grug Standing Stone, Mathry, scheduled monument PE297", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age, 9 ft high by 2 ft by 3 ft.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg, 9 troedfedd o uchder wrth 2 droedfedd wrth 3 troedfedd.",
    url=_AM + "131995-ty-newydd-grug-standing-stone-mathry")
CITES[_RF] = src(
    "Cadw: PE266", "Cadw: PE266", "Rhyndaston-Fawr Standing Stone, Hayscastle, scheduled monument PE266", *_CADW,
    "Cadw’s description: a standing stone of the Bronze Age, 2 m high, 1.3 m wide by 1 m deep at the base, tapering sharply to an L-shape at the top.",
    "Disgrifiad Cadw: maen hir o’r Oes Efydd, 2 m o uchder, 1.3 m o led wrth 1 m o ddyfnder wrth ei waelod, yn meinhau’n sydyn i siâp L ar y brig.",
    url=_AM + "131267-rhyndaston-fawr-standing-stone-hayscastle")
CITES[_LB] = src(
    "Cadw: PE355", "Cadw: PE355", "Lower Broad Moor Standing Stone, Wolfscastle, scheduled monument PE355", *_CADW,
    "Cadw’s description: a standing stone of the Bronze Age on a gentle south-east-facing slope near the confluence of the Western Cleddau and the Afon Anghof; 2.9 m high, 1.8 m wide by 0.76 m deep at the base.",
    "Disgrifiad Cadw: maen hir o’r Oes Efydd ar lethr ysgafn sy’n wynebu’r de-ddwyrain ger aber y Cleddau Wen ac Afon Anghof; 2.9 m o uchder, 1.8 m o led wrth 0.76 m o ddyfnder wrth ei waelod.",
    url=_AM + "130386-lower-broad-moor-standing-stone-wolfscastle")
CITES[_BS] = src(
    "Cadw: PE512", "Cadw: PE512", "Standing Stone 450 m SSE of Lower Broadmoor Farm, Wolfscastle, scheduled monument PE512", *_CADW,
    "Cadw’s description: a standing stone 2.2 m tall, 1.8 m wide and 0.8 m deep on a gentle east-facing slope; earthfast, oriented north to south, with a ragged profile tapering to a point; about 250 m south-south-east of the Lower Broad Moor stone (PE355). The boulder-strewn field has not been ploughed. Standing stones are thought to be of religious or ceremonial significance and are dated to the Bronze Age.",
    "Disgrifiad Cadw: maen hir 2.2 m o uchder, 1.8 m o led a 0.8 m o ddyfnder ar lethr ysgafn sy’n wynebu’r dwyrain; mae’n sownd yn y ddaear, yn wynebu o’r gogledd i’r de, a’i amlinell yn arw ac yn meinhau i bwynt; tua 250 m i’r de-de-ddwyrain o faen Lower Broad Moor (PE355). Nid yw’r cae, sy’n frith o glogfeini, wedi’i aredig. Credir bod meini hirion o arwyddocâd crefyddol neu seremonïol, ac fe’u dyddir i’r Oes Efydd.",
    url=_AM + "131621-standing-stone-450m-sse-of-lower-broadmoor-farm-wolfscastle")
CITES[_IHA] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 301–306", "Rhestr CBHC, Penfro, 1925, rhifau 301–306",
    _INV + "pp. 115–117, Parish of Hayscastle, nos. 301 (Barnard’s Hill Tumulus), 302 (Rhyndaston Fawr Tumulus), 303 (Hayscastle Tump), 305 and 305A (Ford Camp and ‘Roman Villa’) and 306 (Castell Haidd); figures checked against the page images", *_INVBY,
    "No. 301: a tumulus about 600 yards south of Barnard’s Hill, 10 feet high; ‘Both this mound and that of Rhyndaston Fawr (No. 302) are within 100 yards of an early road or trackway, which passes through the parish from east to west, a continuation of “the Causeway” of Camrose parish (see No. 111), whilst Hayscastle Tump (No. 303) stands close to it.’ No. 302: ‘About 300 yards north-west of the farm-house of Rhyndaston Fawr, in a field known as “Tump,” are the remains of a rifled tumulus. Its original height may have been from 10 to 12 feet; its circumference at base 120 feet. “Some very fine bronze age urns were discovered when it was destroyed” (Pem. Arch Survey, c. 1900).—Visited, 29th September, 1920.’ No. 303: ‘This tumulus, which, when perfect, must have been a fine example of its class, stands at the crossing of four roads’; it is still 12 feet high, 150 feet round at the base, and an opening in its eastern slope has exposed, at about 6 feet down, ‘the massive covering stone of a probable cist’. The field to the east is Parc y Twmpath. No. 305A: Fenton’s account of the Roman bath found near Ford in December 1806 is quoted; ‘Fenton was familiar with Roman remains, and his evidence may be accepted.’ A footnote of 14 March 1924 records pieces of slate roofing tiles ‘of distinctly Roman appearance’: ‘There can be no doubt that a Roman building of some description has occupied the site.’ No. 306, Castell Haidd: ‘Closely adjoining the parish church is a somewhat ruined mound, with its surrounding ditch now much choked up. The mound, which has a height of some 20 feet, is heavily clothed with vegetation.’ Note: ‘The Welsh name Castell Haidd, Barley Castle, would seem to have been evolved out of the English Hay or Hays castle’; ‘Hay or Hey is probably a personal name, and the whole may mean no more than the castle of Hay or Hey. George Owen, referring to it about 1594, spells it as Haycastell.’",
    "Rhif 301: tomen tua 600 llath i’r de o Barnard’s Hill, 10 troedfedd o uchder; ‘Both this mound and that of Rhyndaston Fawr (No. 302) are within 100 yards of an early road or trackway, which passes through the parish from east to west, a continuation of “the Causeway” of Camrose parish (see No. 111), whilst Hayscastle Tump (No. 303) stands close to it.’ Rhif 302: ‘About 300 yards north-west of the farm-house of Rhyndaston Fawr, in a field known as “Tump,” are the remains of a rifled tumulus. Its original height may have been from 10 to 12 feet; its circumference at base 120 feet. “Some very fine bronze age urns were discovered when it was destroyed” (Pem. Arch Survey, c. 1900).—Visited, 29th September, 1920.’ Rhif 303: ‘This tumulus, which, when perfect, must have been a fine example of its class, stands at the crossing of four roads’; mae’n dal yn 12 troedfedd o uchder, 150 troedfedd o amgylch ei waelod, ac mae bwlch yn ei lethr dwyreiniol wedi dinoethi, tua 6 troedfedd i lawr, ‘the massive covering stone of a probable cist’. Parc y Twmpath yw’r cae i’r dwyrain. Rhif 305A: dyfynnir hanes Fenton am y baddon Rhufeinig a gafwyd ger Ford ym mis Rhagfyr 1806; ‘Fenton was familiar with Roman remains, and his evidence may be accepted.’ Mae troednodyn 14 Mawrth 1924 yn cofnodi darnau o deils to llechi ‘of distinctly Roman appearance’: ‘There can be no doubt that a Roman building of some description has occupied the site.’ Rhif 306, Castell Haidd: ‘Closely adjoining the parish church is a somewhat ruined mound, with its surrounding ditch now much choked up. The mound, which has a height of some 20 feet, is heavily clothed with vegetation.’ Nodyn: ‘The Welsh name Castell Haidd, Barley Castle, would seem to have been evolved out of the English Hay or Hays castle’; ‘Hay or Hey is probably a personal name, and the whole may mean no more than the castle of Hay or Hey. George Owen, referring to it about 1594, spells it as Haycastell.’",
    url=_IA + "bwb_KV-186-425/page/n242")
CITES[_ITG] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 664, 671", "Rhestr CBHC, Penfro, 1925, rhifau 664, 671",
    _INV + "p. 219, Parish of Mathry, no. 664 (Ty newydd grug Tumulus), and p. 221, no. 671 (Castell Ty newydd grug); figures checked against the page image", *_INVBY,
    "No. 664: ‘On a field belonging to Ty newydd grug farm are the remains of a tumulus, and close by is a standing stone which probably had some connection with it. The mound was opened about the year 1890 by a former tenant of Ty newydd grug who used the stones “from its middle” in the erection of the present farm buildings. His daughter, the present tenant, remembers seeing “two pots” which were found in the mound: “a large one with stripes round it, and a small one; both were broken up.” When perfect the tumulus had a base circumference of about 90 feet. At a distance of 30 yards due south of this mound is an erect maenhir which gives the name of Parc y garreg (Tithe Schedule, No. 241) to the field. This imposing-looking stone rises to a height of 8 feet 9 inches from the level.—Visited, 17th May, 1921.’ No. 671: ‘On the second field east of the farm-house of Ty newydd grug, and overlooking the Western Cleddau (at this point the boundary between the parishes of Mathry and Letterston), is an hitherto unnoticed earthwork. Its discovery is due to the preservation of the name of Parc Castell in the Tithe Schedule’.",
    "Rhif 664: ‘On a field belonging to Ty newydd grug farm are the remains of a tumulus, and close by is a standing stone which probably had some connection with it. The mound was opened about the year 1890 by a former tenant of Ty newydd grug who used the stones “from its middle” in the erection of the present farm buildings. His daughter, the present tenant, remembers seeing “two pots” which were found in the mound: “a large one with stripes round it, and a small one; both were broken up.” When perfect the tumulus had a base circumference of about 90 feet. At a distance of 30 yards due south of this mound is an erect maenhir which gives the name of Parc y garreg (Tithe Schedule, No. 241) to the field. This imposing-looking stone rises to a height of 8 feet 9 inches from the level.—Visited, 17th May, 1921.’ Rhif 671: ‘On the second field east of the farm-house of Ty newydd grug, and overlooking the Western Cleddau (at this point the boundary between the parishes of Mathry and Letterston), is an hitherto unnoticed earthwork. Its discovery is due to the preservation of the name of Parc Castell in the Tithe Schedule’.",
    url=_IA + "bwb_KV-186-425/page/n362")
CITES[_IDO] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 1016", "Rhestr CBHC, Penfro, 1925, rhif 1016",
    _INV + "p. 363, Parish of St Dogwells, no. 1016 (Lower Broad Moor Stone); figures checked against the page image", *_INVBY,
    "‘Standing on a field known as Gwerglodd y garreg (Tithe Schedule, No. 320), belonging to Lower Broad Moor farmstead, is an erect stone which has every appearance of being a prehistoric monument. The stone is somewhat pointed, 92 inches high, and a girth of 14 feet at base. Facing northward it is 60 inches wide, southward 80 inches. It is locally known as the Lower Broad Moor Stone; no traditions are associated with it.—Visited, 19th August, 1915.’",
    "‘Standing on a field known as Gwerglodd y garreg (Tithe Schedule, No. 320), belonging to Lower Broad Moor farmstead, is an erect stone which has every appearance of being a prehistoric monument. The stone is somewhat pointed, 92 inches high, and a girth of 14 feet at base. Facing northward it is 60 inches wide, southward 80 inches. It is locally known as the Lower Broad Moor Stone; no traditions are associated with it.—Visited, 19th August, 1915.’",
    url=_IA + "bwb_KV-186-425/page/n568")
CITES[_IED] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1027–1028", "Rhestr CBHC, Penfro, 1925, rhifau 1027–1028",
    _INV + "p. 366, Parish of St Edrens, no. 1027 (Penlan ole Maenhir) and no. 1028 (Trehale Stone); figures checked against the page image", *_INVBY,
    "No. 1027: ‘In the second field north of Penlan ole House, known as Parc y garreg (Tithe Schedule, No. 48), is the stump of an erect stone which was blasted some few years ago to obtain material for building. It is said to have had a height of from 7 feet to 8 feet; this has been reduced to 4 feet.—Visited, 28th April, 1921.’ No. 1028 (lat. 51° 55′ 6″, long. 5° 4′ 32″): ‘A fine square-shaped stone standing on a field south of the drive to Trehale House. It measures 8 feet 3 inches clear of the soil, its four sides being, north 44 inches, south 22 inches, east 48 inches, and west 57 inches broad. It is not marked on the 6 in. sheet.—Visited, 28th April, 1921.’",
    "Rhif 1027: ‘In the second field north of Penlan ole House, known as Parc y garreg (Tithe Schedule, No. 48), is the stump of an erect stone which was blasted some few years ago to obtain material for building. It is said to have had a height of from 7 feet to 8 feet; this has been reduced to 4 feet.—Visited, 28th April, 1921.’ Rhif 1028 (lled. 51° 55′ 6″, hyd. 5° 4′ 32″): ‘A fine square-shaped stone standing on a field south of the drive to Trehale House. It measures 8 feet 3 inches clear of the soil, its four sides being, north 44 inches, south 22 inches, east 48 inches, and west 57 inches broad. It is not marked on the 6 in. sheet.—Visited, 28th April, 1921.’",
    url=_IA + "bwb_KV-186-425/page/n571")
CITES[_FMH] = src(
    "Fenton, 1811, p. 24", "Fenton, 1811, t. 24",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), p. 24, note (n)", *_FEN,
    "Note (n), on a ‘solitary Maenhir’ near Fishguard: ‘Maen hir (making Meini hirion in the plural) literally translated a long stone, is here meant to designate one of such erect stones as are numerous over every part of Wales, the rude memorials of the earliest ages serving as well to record various events, such as battles, treaties, covenants, and contracts, as to fix the boundaries of petty dynasties, and less important subdivisions of property.’",
    "Nodyn (n), ar ‘solitary Maenhir’ ger Abergwaun: ‘Maen hir (making Meini hirion in the plural) literally translated a long stone, is here meant to designate one of such erect stones as are numerous over every part of Wales, the rude memorials of the earliest ages serving as well to record various events, such as battles, treaties, covenants, and contracts, as to fix the boundaries of petty dynasties, and less important subdivisions of property.’",
    url=_IA + "b22013179/page/n41")
CITES[_FTR] = src(
    "Fenton, 1811, pp. 329–331", "Fenton, 1811, tt. 329–331",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 329–331", *_FEN,
    "‘Hence, I proceed towards Trefgarn, or the town of the Rock, still keeping the Fishguard road, that takes its course for above a mile through a long reach of wood overhanging the Cleddau, here straitened by the opposite hills of the two Trefgarns.’ In Great Trefgarn parish, ‘on a high ridge of waste ground’, ‘stand those very curious detached rocks called Trefgarn Rocks, having the appearance of ruined towers, which are seen from a great distance, and form the most remarkable features in that part of the country.’ ‘A little beyond is the village of Ford, where there is a small chapel, originally founded about the year 1627 by Margaret Symmons, of Martel, for the convenience of her tenants living there, who lay at a great distance from the parish church of Hayes Castle, Ford being at the very extremity of the parish.’",
    "‘Hence, I proceed towards Trefgarn, or the town of the Rock, still keeping the Fishguard road, that takes its course for above a mile through a long reach of wood overhanging the Cleddau, here straitened by the opposite hills of the two Trefgarns.’ Ym mhlwyf Trefgarn Fawr, ‘on a high ridge of waste ground’, ‘stand those very curious detached rocks called Trefgarn Rocks, having the appearance of ruined towers, which are seen from a great distance, and form the most remarkable features in that part of the country.’ ‘A little beyond is the village of Ford, where there is a small chapel, originally founded about the year 1627 by Margaret Symmons, of Martel, for the convenience of her tenants living there, who lay at a great distance from the parish church of Hayes Castle, Ford being at the very extremity of the parish.’",
    url=_IA + "b22013179/page/n376")
CITES[_LED] = src(
    "Lewis, 1834, ‘Edren’s, St.’", "Lewis, 1834, ‘Edren’s, St.’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Edren’s, St. (St. Edeyrn’s)’", *_LEW,
    "A parish in the hundred of Dewisland, 10 miles north-north-west of Haverfordwest, with 113 inhabitants; ‘This parish, which is of very small extent, is for the most part enclosed and cultivated.’ ‘The grass in the churchyard is asserted by many residents in the vicinity to be a specific for preserving both men and cattle from the effects of the bite of a mad dog: by the former it is eaten with bread and butter, and the latter are turned in to graze upon it’; ‘the grass is the perquisite of the parish clerk, and in the wall of the chancel is a cavity, into which is put whatever persons choose to pay for eating it.’",
    "Plwyf yng nghantref Pebidiog, 10 milltir i’r gogledd-gogledd-orllewin o Hwlffordd, gyda 113 o drigolion; ‘This parish, which is of very small extent, is for the most part enclosed and cultivated.’ ‘The grass in the churchyard is asserted by many residents in the vicinity to be a specific for preserving both men and cattle from the effects of the bite of a mad dog: by the former it is eaten with bread and butter, and the latter are turned in to graze upon it’; ‘the grass is the perquisite of the parish clerk, and in the wall of the chancel is a cavity, into which is put whatever persons choose to pay for eating it.’",
    url=_IA + "topographicaldic11lewi")
CITES[_LMA] = src(
    "Lewis, 1834, ‘Mathrey’", "Lewis, 1834, ‘Mathrey’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Mathrey (Merthyr)’", *_LEW,
    "A parish in the hundred of Dewisland, 8 miles south-west by west of Fishguard, with 860 inhabitants, ‘bounded on the north by St. George’s channel’. ‘The village, which is situated on the summit of a hill, was formerly a place of more importance than at present, and had a weekly market and an annual fair, granted by letters patent in the reign of Edward III.’; the fair ‘is still held on October 10th, and is numerously attended by the inhabitants of the surrounding district, for the purpose of hiring servants’. The church is ‘dedicated to the Holy Martyrs’.",
    "Plwyf yng nghantref Pebidiog, 8 milltir i’r de-orllewin wrth orllewin o Abergwaun, gyda 860 o drigolion, ‘bounded on the north by St. George’s channel’. ‘The village, which is situated on the summit of a hill, was formerly a place of more importance than at present, and had a weekly market and an annual fair, granted by letters patent in the reign of Edward III.’; ‘is still held on October 10th’ y mae’r ffair, ‘numerously attended by the inhabitants of the surrounding district, for the purpose of hiring servants’. Mae’r eglwys ‘dedicated to the Holy Martyrs’.",
    url=_IA + "topographicaldic12lewi")
CITES[_GGW] = src(
    "GPC: gweirglodd", "GPC: gweirglodd", "Geiriadur Prifysgol Cymru, ‘gweirglodd, gweirglod’", *_GPC,
    "gweirglodd, from gwair (hay) and clawdd; in speech gwer-, gwar- in the north and gwyr-, gwr- in the south: a piece of low, level land (often with a bank round it) set aside for growing hay, ‘(lowland) hay-field, meadow’.",
    "gweirglodd, o gwair a clawdd; ar lafar gwer-, gwar- yn y Gogledd a gwyr-, gwr- yn y De: ‘Darn o dir isel a gwastad (yn wr. a chlawdd o’i gwmpas) a neilltuir i dyfu gwair, dôl neu gae gwair, gwaun’.",
    url=_GPCU + "54389", lang="cy")


# ---------- the page ----------
LONG["standing-stones-of-hayscastle-and-wolfscastle"] = _page([
    ("Between Mathry and the valley of the Western Cleddau, on the eastern side of Dewisland in north Pembrokeshire, eight standing stones of the Bronze Age are protected by law. Three of them stand in a row near Trehale, south of Mathry; a fourth stands on a hill shoulder near Pen-lan-Mabws; a fifth at Ty-Newydd-Grug above the Western Cleddau; a sixth at Rhyndaston Fawr near Hayscastle; and two more at Lower Broad Moor, where the Western Cleddau meets the Afon Anghof north of Wolfscastle.[[cite:" + _ALL + "]]",
     "Rhwng Mathri a dyffryn y Cleddau Wen, ar ochr ddwyreiniol Pebidiog yng ngogledd Sir Benfro, mae wyth maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith. Mae tri ohonynt yn sefyll mewn rhes ger Trehale, i’r de o Fathri; saif pedwerydd ar ysgwydd bryn ger Pen-lan-Mabws; pumed yn Nhy-Newydd-Grug uwchben y Cleddau Wen; chweched yn Rhyndaston Fawr ger Cas-lai; a dau arall yn Lower Broad Moor, lle mae’r Cleddau Wen yn cwrdd ag Afon Anghof i’r gogledd o Gas-blaidd.[[cite:" + _ALL + "]]"),
    ("Cadw dates standing stones like these to the Bronze Age, about 2300–800 BC. The Royal Commission recorded stones at Ty-Newydd-Grug, Lower Broad Moor and Trehale between 1915 and 1921, and set down near them burial mounds that gave up pots and urns, a stone blasted for building, and the old Cymraeg (Welsh) names of the fields in which the stones stand.[[cite:" + _ALL + "," + _ITG + "," + _IDO + "," + _IED + "," + _IHA + "]]",
     "Mae Cadw yn dyddio meini hirion fel y rhain i’r Oes Efydd, tua 2300–800 CC. Cofnododd y Comisiwn Brenhinol feini yn Nhy-Newydd-Grug, Lower Broad Moor a Threhale rhwng 1915 ac 1921, a chofnodi gerllaw domenni claddu a roes botiau ac wrnau, maen a chwythwyd i gael deunydd adeiladu, a hen enwau Cymraeg y caeau y mae’r meini’n sefyll ynddynt.[[cite:" + _ALL + "," + _ITG + "," + _IDO + "," + _IED + "," + _IHA + "]]"),
    ("|| Kind | Bronze Age standing stones, three of them in a row[[cite:" + _ALL + "]]",
     "|| Math | Meini hirion o’r Oes Efydd, tri ohonynt mewn rhes[[cite:" + _ALL + "]]"),
    ("|| Monuments | Standing Stone 100 m ENE of Blaen-llyn (PE507); Standing Stone 270 m NW of Trehale House (PE508); Standing Stone 200 m ENE of Trehale House (PE509); Standing Stone 400 m NE of Pen-lan-Mabws (PE510); Ty-Newydd-Grug Standing Stone (PE297); Rhyndaston-Fawr Standing Stone (PE266); Lower Broad Moor Standing Stone (PE355); Standing Stone 450 m SSE of Lower Broadmoor Farm (PE512)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir 100 m i’r Dwyrain-Gogledd-Ddwyrain o Blaen-llyn (PE507); Maen Hir 270 m i’r Gogledd-Orllewin o Drehale (PE508); Maen Hir 200 m i’r Dwyrain-Gogledd-Ddwyrain o Drehale (PE509); Maen Hir 400 m i’r Gogledd-Ddwyrain o Ben-lan-Mabws (PE510); Maen Hir Ty-Newydd-Grug (PE297); Maen Hir Rhyndaston Fawr (PE266); Maen Hir Lower Broad Moor (PE355); Maen Hir 450 m i’r De-De-Ddwyrain o Fferm Lower Broadmoor (PE512)[[cite:" + _ALL + "]]"),
    ("|| Where | Between Mathry, Hayscastle and Wolfscastle, east Dewisland, north Pembrokeshire[[cite:" + _ALL + "]]",
     "|| Ble | Rhwng Mathri, Cas-lai a Chas-blaidd, dwyrain Pebidiog, gogledd Sir Benfro[[cite:" + _ALL + "]]"),
    ("|| Date | Bronze Age, about 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Yr Oes Efydd, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Lower Broad Moor, 2.9 m high (Cadw)[[cite:" + _LB + "]]",
     "|| Talaf | Lower Broad Moor, 2.9 m o uchder (Cadw)[[cite:" + _LB + "]]"),
    ("|| Field names | Parc y garreg (Ty-Newydd-Grug, 1921); Gwerglodd y garreg (Lower Broad Moor, 1915)[[cite:" + _ITG + "," + _IDO + "]]",
     "|| Enwau caeau | Parc y garreg (Ty-Newydd-Grug, 1921); Gwerglodd y garreg (Lower Broad Moor, 1915)[[cite:" + _ITG + "," + _IDO + "]]"),

    ("## Where Are the Stones of Hayscastle and Wolfscastle?",
     "## Ble Mae Meini Cas-lai a Chas-blaidd?"),
    ("The stones lie across the rolling farmland that runs east from Mathry towards the Western Cleddau, the river that flows south past Wolfscastle and Treffgarne to Haverfordwest. Samuel Lewis described Mathry in 1834 as a parish ‘bounded on the north by St. George’s channel’, its village ‘situated on the summit of a hill’ and once ‘a place of more importance than at present’, with a market and fair granted under Edward III.[[cite:" + _LMA + "]]",
     "Mae’r meini ar draws y tir fferm tonnog sy’n rhedeg i’r dwyrain o Fathri tua’r Cleddau Wen, yr afon sy’n llifo i’r de heibio i Gas-blaidd a Threfgarn i Hwlffordd. Disgrifiodd Samuel Lewis Fathri yn 1834 fel plwyf ‘bounded on the north by St. George’s channel’, a’i bentref ‘situated on the summit of a hill’ ac a fu gynt yn ‘a place of more importance than at present’, gyda marchnad a ffair a roddwyd dan Edward III.[[cite:" + _LMA + "]]"),
    ("The three stones near Trehale stand 1.7 miles south of Mathry village. From the middle one, the Pen-lan-Mabws stone is 0.6 miles to the north-north-east, Ty-Newydd-Grug 2.7 miles to the east, Rhyndaston Fawr 3.2 miles to the south-south-east, and the pair at Lower Broad Moor 4.5 miles to the east. Fishguard is 6.8 miles to the north-east, and Haverfordwest 9.6 miles to the south-south-east.[[cite:" + _ALL + "]]",
     "Saif y tri maen ger Trehale 1.7 milltir i’r de o bentref Mathri. O’r un canol, mae maen Pen-lan-Mabws 0.6 milltir i’r gogledd-gogledd-ddwyrain, Ty-Newydd-Grug 2.7 milltir i’r dwyrain, Rhyndaston Fawr 3.2 milltir i’r de-de-ddwyrain, a’r pâr yn Lower Broad Moor 4.5 milltir i’r dwyrain. Mae Abergwaun 6.8 milltir i’r gogledd-ddwyrain, a Hwlffordd 9.6 milltir i’r de-de-ddwyrain.[[cite:" + _ALL + "]]"),
    ("The same country holds the great tombs of the earlier farmers. Carreg Samson stands 3.5 miles north-west of the Trehale stones, Tre-Wallter Llwyd 1.8 miles to the north-north-west, and the ruined chambers of Pen-Lan-Mebws-Uchaf, Tre-Howell and Clyn-Ffwrn lie within a mile of them; those tombs are told on the page for the tombs of Mathry. Garn Turne, the great fallen tomb of Wolfscastle, lies 1.7 miles east of Lower Broad Moor.[[cite:" + _ALL + "]]",
     "Mae’r un wlad yn dal beddrodau mawr y ffermwyr cynharach. Saif Carreg Samson 3.5 milltir i’r gogledd-orllewin o feini Trehale, Tre-Wallter Llwyd 1.8 milltir i’r gogledd-gogledd-orllewin, ac mae siambrau adfeiliedig Pen-Lan-Mebws-Uchaf, Tre-Howell a Chlyn-Ffwrn o fewn milltir iddynt; adroddir hanes y beddrodau hynny ar dudalen beddrodau Mathri. Mae Garn Turne, bedd mawr syrthiedig Cas-blaidd, 1.7 milltir i’r dwyrain o Lower Broad Moor.[[cite:" + _ALL + "]]"),

    ("## What Is the Trehale Alignment?",
     "## Beth Yw Rhes Trehale?"),
    ("Cadw records the three stones near Blaen-llyn and Trehale House as ‘an alignment of three standing stones’. Each stands on a south-facing slope. From the north-western stone to the middle one is about 300 metres, and from the middle one to the south-eastern stone about 400 metres, so the row runs some 700 metres from west-north-west to east-south-east, a little under half a mile.[[cite:" + _TRE + "]]",
     "Mae Cadw yn cofnodi’r tri maen ger Blaen-llyn a Threhale fel ‘an alignment of three standing stones’, sef rhes o dri maen hir. Saif pob un ar lethr sy’n wynebu’r de. O’r maen gogledd-orllewinol i’r un canol mae tua 300 metr, ac o’r un canol i’r maen de-ddwyreiniol tua 400 metr, felly mae’r rhes yn rhedeg tua 700 metr o’r gorllewin-gogledd-orllewin i’r dwyrain-de-ddwyrain, ychydig o dan hanner milltir.[[cite:" + _TRE + "]]"),
    ("The north-western stone, 100 metres east-north-east of Blaen-llyn, is the one Cadw calls ‘a fine stone’. It is 1.3 metres tall, 1.1 metres wide and 0.8 metres deep, set north to south, with a bluntly pointed top. Its surface is very pitted, and pieces of quartz show in it.[[cite:" + _BL + "]]",
     "Y maen gogledd-orllewinol, 100 metr i’r dwyrain-gogledd-ddwyrain o Blaen-llyn, yw’r un y mae Cadw yn ei alw’n ‘a fine stone’, maen gwych. Mae’n 1.3 metr o uchder, 1.1 metr o led a 0.8 metr o ddyfnder, wedi’i osod o’r gogledd i’r de, a’i frig yn bigfain swrth. Mae ei wyneb yn dyllog iawn, a darnau o gwarts i’w gweld ynddo.[[cite:" + _BL + "]]"),
    ("The middle stone, 270 metres north-west of Trehale House, stands in an enclosed field. It is 1.25 metres tall, 1.1 metres wide and 0.8 metres deep, set north-west to south-east, and tapers to a point; Cadw notes many quartz inclusions in it.[[cite:" + _TM + "]]",
     "Saif y maen canol, 270 metr i’r gogledd-orllewin o Drehale, mewn cae caeedig. Mae’n 1.25 metr o uchder, 1.1 metr o led a 0.8 metr o ddyfnder, wedi’i osod o’r gogledd-orllewin i’r de-ddwyrain, ac yn meinhau i bwynt; mae Cadw yn nodi llawer o ddarnau cwarts ynddo.[[cite:" + _TM + "]]"),
    ("The south-eastern stone, 200 metres east-north-east of Trehale House, is the tallest of the three. It is 1.6 metres tall, 1.1 metres wide and 0.75 metres deep, set east-south-east to west-north-west, with a blunt rounded point. It is weathered, and brown and white quartz shows in it.[[cite:" + _TS + "]]",
     "Y maen de-ddwyreiniol, 200 metr i’r dwyrain-gogledd-ddwyrain o Drehale, yw’r talaf o’r tri. Mae’n 1.6 metr o uchder, 1.1 metr o led a 0.75 metr o ddyfnder, wedi’i osod o’r dwyrain-de-ddwyrain i’r gorllewin-gogledd-orllewin, a’i bwynt yn grwn swrth. Mae wedi hindreulio, a chwarts brown a gwyn i’w weld ynddo.[[cite:" + _TS + "]]"),
    ("So the three are close kin in size, all a little over a metre wide and under a metre deep, and all flecked with quartz. Cadw’s line for such stones is that they are believed to be of religious or ceremonial significance, and that is the line given here.[[cite:" + _TRE + "]]",
     "Felly mae’r tri yn debyg iawn o ran maint, pob un ychydig dros fetr o led ac o dan fetr o ddyfnder, a’r cyfan yn frith o gwarts. Llinell Cadw am feini o’r fath yw y credir eu bod o arwyddocâd crefyddol neu seremonïol, a dyna’r llinell a roddir yma.[[cite:" + _TRE + "]]"),

    ("## What Did the Royal Commission Find at Trehale?",
     "## Beth a Gafodd y Comisiwn Brenhinol yn Nhrehale?"),
    ("The Royal Commission’s officer came to the parish of St Edrens on 28 April 1921. The officer entered a single stone at Trehale: ‘A fine square-shaped stone standing on a field south of the drive to Trehale House. It measures 8 feet 3 inches clear of the soil, its four sides being, north 44 inches, south 22 inches, east 48 inches, and west 57 inches broad. It is not marked on the 6 in. sheet.’[[cite:" + _IED + "]]",
     "Daeth swyddog y Comisiwn Brenhinol i blwyf St Edrens ar 28 Ebrill 1921. Cofnododd y swyddog un maen yn Nhrehale: ‘A fine square-shaped stone standing on a field south of the drive to Trehale House. It measures 8 feet 3 inches clear of the soil, its four sides being, north 44 inches, south 22 inches, east 48 inches, and west 57 inches broad. It is not marked on the 6 in. sheet.’[[cite:" + _IED + "]]"),
    ("The Commission gave the stone’s place by latitude and longitude, and that point lies about 0.1 miles from the south-eastern stone of Cadw’s row. Its height of 8 feet 3 inches, about 2.5 metres, is not the height of any of the three in Cadw’s record, the tallest of which is 1.6 metres. So the Commission’s Trehale Stone is given here as its own entry, and is not tied to any one of the three.[[cite:" + _IED + "," + _TRE + "]]",
     "Rhoddodd y Comisiwn le’r maen yn ôl lledred a hydred, ac mae’r pwynt hwnnw tua 0.1 milltir o faen de-ddwyreiniol rhes Cadw. Nid yw ei uchder, 8 troedfedd 3 modfedd, tua 2.5 metr, yn uchder yr un o’r tri yng nghofnod Cadw, a’r talaf ohonynt yn 1.6 metr. Felly rhoddir Maen Trehale y Comisiwn yma fel ei gofnod ei hun, heb ei glymu wrth yr un o’r tri.[[cite:" + _IED + "," + _TRE + "]]"),
    ("On the same day the officer recorded a loss 0.6 miles to the east-north-east. In the second field north of Penlan ole House, a field called Parc y garreg, the officer found ‘the stump of an erect stone which was blasted some few years ago to obtain material for building. It is said to have had a height of from 7 feet to 8 feet; this has been reduced to 4 feet.’[[cite:" + _IED + "]]",
     "Ar yr un diwrnod cofnododd y swyddog golled 0.6 milltir i’r dwyrain-gogledd-ddwyrain. Yn yr ail gae i’r gogledd o Penlan ole, cae o’r enw Parc y garreg, cafodd ‘the stump of an erect stone which was blasted some few years ago to obtain material for building. It is said to have had a height of from 7 feet to 8 feet; this has been reduced to 4 feet.’[[cite:" + _IED + "]]"),
    ("St Edrens was a small parish. Lewis called it one ‘of very small extent’, with 113 people in 1834, and set down a belief held there: ‘The grass in the churchyard is asserted by many residents in the vicinity to be a specific for preserving both men and cattle from the effects of the bite of a mad dog: by the former it is eaten with bread and butter, and the latter are turned in to graze upon it’. The grass, he added, was ‘the perquisite of the parish clerk’, and payments went into ‘a cavity’ in the chancel wall.[[cite:" + _LED + "]]",
     "Plwyf bach oedd St Edrens. Galwodd Lewis ef yn un ‘of very small extent’, gyda 113 o bobl yn 1834, a chofnododd gred a oedd yno: ‘The grass in the churchyard is asserted by many residents in the vicinity to be a specific for preserving both men and cattle from the effects of the bite of a mad dog: by the former it is eaten with bread and butter, and the latter are turned in to graze upon it’. Roedd y glaswellt, ychwanegodd, yn ‘the perquisite of the parish clerk’, ac âi’r taliadau i ‘a cavity’ yn wal y gangell.[[cite:" + _LED + "]]"),

    ("## What Is the Stone near Pen-lan-Mabws?",
     "## Beth Yw’r Maen ger Pen-lan-Mabws?"),
    ("Six-tenths of a mile north-north-east of the Trehale row, 400 metres north-east of the farm of Pen-lan-Mabws, a large, squat stone stands on the north-west shoulder of a hill. Cadw records it as 1.3 metres tall, 1.0 metre wide and 0.8 metres deep, and 2.8 metres round. It leans slightly to the north-west, and its top is rounded.[[cite:" + _PL + "," + _TM + "]]",
     "Chwe degfed ran o filltir i’r gogledd-gogledd-ddwyrain o res Trehale, 400 metr i’r gogledd-ddwyrain o fferm Pen-lan-Mabws, saif maen mawr, sgwat ar ysgwydd ogledd-orllewinol bryn. Mae Cadw yn ei gofnodi’n 1.3 metr o uchder, 1.0 metr o led a 0.8 metr o ddyfnder, a 2.8 metr o’i amgylch. Mae’n pwyso ychydig tua’r gogledd-orllewin, a’i frig yn grwn.[[cite:" + _PL + "," + _TM + "]]"),
    ("From its hill Strumble Head and St George’s Channel can be seen to the north. Cadw calls it a local landmark and ‘one of a number of stones nearby’.[[cite:" + _PL + "]] Mathry village is 1.3 miles to the north-north-west, on the hilltop that Lewis described.[[cite:" + _PL + "," + _LMA + "]]",
     "O’i fryn gellir gweld Pen Strwmbl a Sianel San Siôr i’r gogledd. Mae Cadw yn ei alw’n dirnod lleol ac yn ‘one of a number of stones nearby’, un o nifer o feini gerllaw.[[cite:" + _PL + "]] Mae pentref Mathri 1.3 milltir i’r gogledd-gogledd-orllewin, ar ben y bryn a ddisgrifiodd Lewis.[[cite:" + _PL + "," + _LMA + "]]"),
    ("Its nearest great neighbour is a tomb. The single upright that remains of the Pen-Lan-Mebws-Uchaf burial chamber stands 0.6 miles to the east, and Tre-Wallter Llwyd lies 1.5 miles to the north-west. The burial chamber belongs to the Neolithic, the age of the first farmers; the standing stone belongs to the Bronze Age that followed, so the hill carries the work of two ages of the same farming country.[[cite:" + _PL + ",m32-cadw-penlan]]",
     "Bedd yw ei gymydog mawr agosaf. Saif yr un maen unionsyth sy’n weddill o siambr gladdu Pen-Lan-Mebws-Uchaf 0.6 milltir i’r dwyrain, ac mae Tre-Wallter Llwyd 1.5 milltir i’r gogledd-orllewin. Perthyn y siambr gladdu i’r Oes Neolithig, oes y ffermwyr cyntaf; perthyn y maen hir i’r Oes Efydd a’i dilynodd, felly mae’r bryn yn cario gwaith dwy oes o’r un wlad amaethyddol.[[cite:" + _PL + ",m32-cadw-penlan]]"),

    ("## What Is the Ty-Newydd-Grug Stone?",
     "## Beth Yw Maen Ty-Newydd-Grug?"),
    ("The tallest of the Mathry stones on this page stands at Ty-Newydd-Grug, 2.7 miles east of Trehale, above the Western Cleddau. Cadw records it as probably of the Bronze Age, 9 feet high by 2 feet by 3 feet.[[cite:" + _TG + "]]",
     "Saif y talaf o feini Mathri ar y dudalen hon yn Nhy-Newydd-Grug, 2.7 milltir i’r dwyrain o Drehale, uwchben y Cleddau Wen. Mae Cadw yn ei gofnodi fel maen o’r Oes Efydd yn ôl pob tebyg, 9 troedfedd o uchder wrth 2 droedfedd wrth 3 troedfedd.[[cite:" + _TG + "]]"),
    ("The Royal Commission came on 17 May 1921 and found the stone beside a burial mound. ‘On a field belonging to Ty newydd grug farm are the remains of a tumulus, and close by is a standing stone which probably had some connection with it. The mound was opened about the year 1890 by a former tenant of Ty newydd grug who used the stones “from its middle” in the erection of the present farm buildings.’[[cite:" + _ITG + "]]",
     "Daeth y Comisiwn Brenhinol ar 17 Mai 1921 a chael y maen wrth ymyl tomen gladdu. ‘On a field belonging to Ty newydd grug farm are the remains of a tumulus, and close by is a standing stone which probably had some connection with it. The mound was opened about the year 1890 by a former tenant of Ty newydd grug who used the stones “from its middle” in the erection of the present farm buildings.’[[cite:" + _ITG + "]]"),
    ("The tenant’s daughter was farming there in 1921, and she remembered what came out of the mound: ‘two pots’, ‘a large one with stripes round it, and a small one; both were broken up.’ When whole the mound had measured about 90 feet round its base.[[cite:" + _ITG + "]]",
     "Roedd merch y tenant yn ffermio yno yn 1921, a chofiai beth a ddaeth o’r domen: ‘two pots’, ‘a large one with stripes round it, and a small one; both were broken up.’ Pan oedd yn gyfan roedd y domen tua 90 troedfedd o amgylch ei gwaelod.[[cite:" + _ITG + "]]"),
    ("Then the stone itself: ‘At a distance of 30 yards due south of this mound is an erect maenhir which gives the name of Parc y garreg (Tithe Schedule, No. 241) to the field. This imposing-looking stone rises to a height of 8 feet 9 inches from the level.’ Cadw’s 9 feet and the Commission’s 8 feet 9 inches are close; each is given as its own.[[cite:" + _ITG + "," + _TG + "]]",
     "Yna’r maen ei hun: ‘At a distance of 30 yards due south of this mound is an erect maenhir which gives the name of Parc y garreg (Tithe Schedule, No. 241) to the field. This imposing-looking stone rises to a height of 8 feet 9 inches from the level.’ Mae 9 troedfedd Cadw ac 8 troedfedd 9 modfedd y Comisiwn yn agos; rhoddir pob un fel ei eiddo ei hun.[[cite:" + _ITG + "," + _TG + "]]"),
    ("The field name is plain Cymraeg: parc is a field and carreg a stone, so Parc y garreg is the field of the stone, and the maenhir is the long stone that gave it the name.[[cite:" + _GPA + "," + _GCA + "," + _GMA + "]] On the second field east of the farmhouse, overlooking the Western Cleddau, the same visit found an earthwork ‘hitherto unnoticed’, discovered because the old field name Parc Castell had been kept in the tithe schedule.[[cite:" + _ITG + "]]",
     "Cymraeg plaen yw enw’r cae: parc yw cae a charreg yw maen, felly Parc y garreg yw cae’r maen, a’r maenhir yw’r maen hir a roddodd yr enw iddo.[[cite:" + _GPA + "," + _GCA + "," + _GMA + "]] Ar yr ail gae i’r dwyrain o’r ffermdy, uwchben y Cleddau Wen, cafodd yr un ymweliad wrthglawdd ‘hitherto unnoticed’, a ddarganfuwyd am fod yr hen enw cae Parc Castell wedi’i gadw yn y rhestr degwm.[[cite:" + _ITG + "]]"),

    ("## What Is the Rhyndaston-Fawr Stone?",
     "## Beth Yw Maen Rhyndaston Fawr?"),
    ("South of the others, 0.8 miles south of Hayscastle church, stands the Rhyndaston-Fawr stone. Cadw records it as 2 metres high, 1.3 metres wide and 1 metre deep at the base, tapering sharply to an L-shape at the top.[[cite:" + _RF + "," + _IHA + "]]",
     "I’r de o’r lleill, 0.8 milltir i’r de o eglwys Cas-lai, saif maen Rhyndaston Fawr. Mae Cadw yn ei gofnodi’n 2 fetr o uchder, 1.3 metr o led ac 1 metr o ddyfnder wrth ei waelod, yn meinhau’n sydyn i siâp L ar y brig.[[cite:" + _RF + "," + _IHA + "]]"),
    ("It does not stand alone in the record. A tenth of a mile to the south-south-west the Royal Commission found, on 29 September 1920, ‘the remains of a rifled tumulus’, ‘About 300 yards north-west of the farm-house of Rhyndaston Fawr, in a field known as “Tump”’. Its height may once have been 10 to 12 feet, and it measured 120 feet round the base. The Commission quoted the Pembrokeshire Archaeological Survey of about 1900: ‘Some very fine bronze age urns were discovered when it was destroyed’.[[cite:" + _IHA + "]]",
     "Nid yw’n sefyll ar ei ben ei hun yn y cofnod. Ddegfed ran o filltir i’r de-de-orllewin cafodd y Comisiwn Brenhinol, ar 29 Medi 1920, ‘the remains of a rifled tumulus’, ‘About 300 yards north-west of the farm-house of Rhyndaston Fawr, in a field known as “Tump”’. Efallai iddi fod unwaith yn 10 i 12 troedfedd o uchder, ac roedd yn 120 troedfedd o amgylch ei gwaelod. Dyfynnodd y Comisiwn Arolwg Archaeolegol Sir Benfro o tua 1900: ‘Some very fine bronze age urns were discovered when it was destroyed’.[[cite:" + _IHA + "]]"),
    ("Hayscastle Tump stands 0.6 miles south-east of the stone, at a crossing of four roads, still 12 feet high and 150 feet round. An opening cut into its eastern slope had exposed, about 6 feet down, ‘the massive covering stone of a probable cist, but does not seem to have disturbed it.’[[cite:" + _IHA + "," + _RF + "]]",
     "Saif Twmpath Cas-lai 0.6 milltir i’r de-ddwyrain o’r maen, ar groesffordd pedair ffordd, yn dal yn 12 troedfedd o uchder a 150 troedfedd o’i amgylch. Roedd bwlch a dorrwyd yn ei lethr dwyreiniol wedi dinoethi, tua 6 troedfedd i lawr, ‘the massive covering stone of a probable cist, but does not seem to have disturbed it.’[[cite:" + _IHA + "," + _RF + "]]"),
    ("The Commission saw a line in these mounds. Both the Rhyndaston Fawr mound and the one south of Barnard’s Hill, it wrote, ‘are within 100 yards of an early road or trackway, which passes through the parish from east to west’, a continuation of the Causeway of Camrose parish, ‘whilst Hayscastle Tump (No. 303) stands close to it.’[[cite:" + _IHA + "]]",
     "Gwelodd y Comisiwn linell yn y tomenni hyn. Mae tomen Rhyndaston Fawr a’r un i’r de o Barnard’s Hill, ysgrifennodd, ‘are within 100 yards of an early road or trackway, which passes through the parish from east to west’, parhad o’r Causeway ym mhlwyf Camrose, ‘whilst Hayscastle Tump (No. 303) stands close to it.’[[cite:" + _IHA + "]]"),

    ("## Why Is It Called Hayscastle?",
     "## Pam y’i Gelwir yn Cas-lai?"),
    ("The castle in the name is a mound beside the church. The Royal Commission described it in 1920: ‘Closely adjoining the parish church is a somewhat ruined mound, with its surrounding ditch now much choked up. The mound, which has a height of some 20 feet, is heavily clothed with vegetation.’ It recorded the Cymraeg name Castell Haidd, ‘Barley Castle’, and noted that George Owen, ‘referring to it about 1594, spells it as Haycastell.’ Its own view was that Hay or Hey ‘is probably a personal name, and the whole may mean no more than the castle of Hay or Hey.’[[cite:" + _IHA + "]]",
     "Tomen wrth ymyl yr eglwys yw’r castell yn yr enw. Disgrifiodd y Comisiwn Brenhinol hi yn 1920: ‘Closely adjoining the parish church is a somewhat ruined mound, with its surrounding ditch now much choked up. The mound, which has a height of some 20 feet, is heavily clothed with vegetation.’ Cofnododd yr enw Cymraeg Castell Haidd, ‘Barley Castle’, a nododd fod George Owen, ‘referring to it about 1594, spells it as Haycastell.’ Ei farn ei hun oedd bod Hay neu Hey ‘is probably a personal name, and the whole may mean no more than the castle of Hay or Hey.’[[cite:" + _IHA + "]]"),
    ("Lewis found the parish ‘of considerable extent’ and ‘for the greater part enclosed, and in a good state of cultivation’, with its church dedicated to St Mary, and he added: ‘Several tumuli were formerly discernible in this parish, but they have been nearly levelled.’[[cite:" + _LHA + "]] In 1920 the Commission could still trace three burial mounds in the parish, the rifled Rhyndaston Fawr mound among them.[[cite:" + _IHA + "]]",
     "Cafodd Lewis fod y plwyf ‘of considerable extent’ ac ‘for the greater part enclosed, and in a good state of cultivation’, a’i eglwys wedi’i chysegru i Fair, ac ychwanegodd: ‘Several tumuli were formerly discernible in this parish, but they have been nearly levelled.’[[cite:" + _LHA + "]] Yn 1920 gallai’r Comisiwn olrhain tair tomen gladdu yn y plwyf o hyd, a thomen ysbeiliedig Rhyndaston Fawr yn eu plith.[[cite:" + _IHA + "]]"),
    ("The parish runs east to the Western Cleddau at Ford. Richard Fenton wrote of the chapel there, founded about 1627 by Margaret Symmons of Martel for her tenants, ‘who lay at a great distance from the parish church of Hayes Castle, Ford being at the very extremity of the parish.’[[cite:" + _FTR + "]] Near Ford, in December 1806, a labourer casting down an old hedge found Roman bricks and a flued pit, which Fenton took to be a bath; the Commission wrote that ‘Fenton was familiar with Roman remains, and his evidence may be accepted’, and after slate roofing tiles were picked up there in 1924, ‘There can be no doubt that a Roman building of some description has occupied the site.’[[cite:" + _IHA + "]]",
     "Mae’r plwyf yn ymestyn i’r dwyrain at y Cleddau Wen yn Ford. Ysgrifennodd Richard Fenton am y capel yno, a sefydlwyd tua 1627 gan Margaret Symmons o Martel ar gyfer ei thenantiaid, ‘who lay at a great distance from the parish church of Hayes Castle, Ford being at the very extremity of the parish.’[[cite:" + _FTR + "]] Ger Ford, ym mis Rhagfyr 1806, cafodd gweithiwr a oedd yn tynnu hen glawdd i lawr frics Rhufeinig a phwll â ffliwiau, a gymerodd Fenton i fod yn faddon; ysgrifennodd y Comisiwn fod ‘Fenton was familiar with Roman remains, and his evidence may be accepted’, ac ar ôl i deils to llechi gael eu codi yno yn 1924, ‘There can be no doubt that a Roman building of some description has occupied the site.’[[cite:" + _IHA + "]]"),

    ("## What Are the Stones of Lower Broad Moor?",
     "## Beth Yw Meini Lower Broad Moor?"),
    ("The tallest of the eight by Cadw’s figures stands at Lower Broad Moor, north of Wolfscastle, on a gentle slope facing south-east near the confluence of the Western Cleddau and the Afon Anghof. Cadw records it as 2.9 metres high, 1.8 metres wide and 0.76 metres deep at the base.[[cite:" + _LB + "]]",
     "Saif y talaf o’r wyth yn ôl ffigurau Cadw yn Lower Broad Moor, i’r gogledd o Gas-blaidd, ar lethr ysgafn sy’n wynebu’r de-ddwyrain ger aber y Cleddau Wen ac Afon Anghof. Mae Cadw yn ei gofnodi’n 2.9 metr o uchder, 1.8 metr o led a 0.76 metr o ddyfnder wrth ei waelod.[[cite:" + _LB + "]]"),
    ("The Royal Commission saw it on 19 August 1915, in the parish of St Dogwells: ‘Standing on a field known as Gwerglodd y garreg (Tithe Schedule, No. 320), belonging to Lower Broad Moor farmstead, is an erect stone which has every appearance of being a prehistoric monument. The stone is somewhat pointed, 92 inches high, and a girth of 14 feet at base. Facing northward it is 60 inches wide, southward 80 inches.’[[cite:" + _IDO + "]]",
     "Gwelodd y Comisiwn Brenhinol ef ar 19 Awst 1915, ym mhlwyf Llantydewi: ‘Standing on a field known as Gwerglodd y garreg (Tithe Schedule, No. 320), belonging to Lower Broad Moor farmstead, is an erect stone which has every appearance of being a prehistoric monument. The stone is somewhat pointed, 92 inches high, and a girth of 14 feet at base. Facing northward it is 60 inches wide, southward 80 inches.’[[cite:" + _IDO + "]]"),
    ("The entry ends: ‘It is locally known as the Lower Broad Moor Stone; no traditions are associated with it.’[[cite:" + _IDO + "]] The Commission’s 92 inches, 7 feet 8 inches, and Cadw’s 2.9 metres differ; each is given as its own.[[cite:" + _IDO + "," + _LB + "]]",
     "Mae’r cofnod yn gorffen: ‘It is locally known as the Lower Broad Moor Stone; no traditions are associated with it.’[[cite:" + _IDO + "]] Mae 92 modfedd y Comisiwn, 7 troedfedd 8 modfedd, a 2.9 metr Cadw yn wahanol; rhoddir pob un fel ei eiddo ei hun.[[cite:" + _IDO + "," + _LB + "]]"),
    ("The field name is Cymraeg again. Gwerglodd is a spoken form of gweirglodd, from gwair, hay, and clawdd: Geiriadur Prifysgol Cymru gives it as a piece of low, level land set aside for hay, a ‘(lowland) hay-field, meadow’. Gwerglodd y garreg is the meadow of the stone.[[cite:" + _GGW + "," + _GCA + "]]",
     "Cymraeg yw enw’r cae eto. Gwerglodd yw un o ffurfiau llafar gweirglodd, o gwair a clawdd: mae Geiriadur Prifysgol Cymru yn ei roi fel ‘Darn o dir isel a gwastad (yn wr. a chlawdd o’i gwmpas) a neilltuir i dyfu gwair, dôl neu gae gwair, gwaun’. Gwerglodd y garreg yw dôl y garreg.[[cite:" + _GGW + "," + _GCA + "]]"),
    ("About 250 metres to the south-south-east stands its companion, 450 metres south-south-east of Lower Broadmoor Farm. Cadw records it as 2.2 metres tall, 1.8 metres wide and 0.8 metres deep, on a gentle east-facing slope, earthfast, set north to south, with a ragged profile that tapers to a point. The field round it is strewn with boulders and has not been ploughed.[[cite:" + _BS + "]]",
     "Tua 250 metr i’r de-de-ddwyrain saif ei gydymaith, 450 metr i’r de-de-ddwyrain o Fferm Lower Broadmoor. Mae Cadw yn ei gofnodi’n 2.2 metr o uchder, 1.8 metr o led a 0.8 metr o ddyfnder, ar lethr ysgafn sy’n wynebu’r dwyrain, yn sownd yn y ddaear, wedi’i osod o’r gogledd i’r de, a’i amlinell arw yn meinhau i bwynt. Mae’r cae o’i amgylch yn frith o glogfeini ac nid yw wedi’i aredig.[[cite:" + _BS + "]]"),
    ("The pair stand 2.6 miles north of Wolfscastle and 1.7 miles west of Garn Turne. Fenton wrote that he followed ‘the ridge of the hill at the back of the woods’ past Sealyham and reached Wolf’s Castle, ‘a small village, so denominated from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau’.[[cite:" + _LB + "," + _FWO + "]] Lewis wrote of St Dogwells that ‘Within the limits of the parish are, a cromlech, and other remains of antiquity’.[[cite:" + _LDO + "]]",
     "Saif y pâr 2.6 milltir i’r gogledd o Gas-blaidd ac 1.7 milltir i’r gorllewin o Garn Turne. Ysgrifennodd Fenton iddo ddilyn ‘the ridge of the hill at the back of the woods’ heibio i Sealyham a chyrraedd Cas-blaidd, ‘a small village, so denominated from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau’.[[cite:" + _LB + "," + _FWO + "]] Ysgrifennodd Lewis am Lantydewi fod ‘Within the limits of the parish are, a cromlech, and other remains of antiquity’.[[cite:" + _LDO + "]]"),
    ("South of Wolfscastle the river runs through the gorge that Fenton knew: ‘Hence, I proceed towards Trefgarn, or the town of the Rock, still keeping the Fishguard road, that takes its course for above a mile through a long reach of wood overhanging the Cleddau, here straitened by the opposite hills of the two Trefgarns.’ Above it stand ‘those very curious detached rocks called Trefgarn Rocks, having the appearance of ruined towers, which are seen from a great distance’.[[cite:" + _FTR + "]]",
     "I’r de o Gas-blaidd mae’r afon yn rhedeg drwy’r ceunant a adwaenai Fenton: ‘Hence, I proceed towards Trefgarn, or the town of the Rock, still keeping the Fishguard road, that takes its course for above a mile through a long reach of wood overhanging the Cleddau, here straitened by the opposite hills of the two Trefgarns.’ Uwch ei ben saif ‘those very curious detached rocks called Trefgarn Rocks, having the appearance of ruined towers, which are seen from a great distance’.[[cite:" + _FTR + "]]"),

    ("## What Did Fenton Write of the Maen Hir?",
     "## Beth a Ysgrifennodd Fenton am y Maen Hir?"),
    ("Fenton wrote his account of the standing stone in a note on a ‘solitary Maenhir’ near Fishguard, early in his Tour: ‘Maen hir (making Meini hirion in the plural) literally translated a long stone, is here meant to designate one of such erect stones as are numerous over every part of Wales’.[[cite:" + _FMH + "]] Geiriadur Prifysgol Cymru gives maen hir as long-stone, standing stone, monolith, menhir, with ‘Meineu hirion’ in Camden’s Britannia of 1695.[[cite:" + _GMA + "]]",
     "Ysgrifennodd Fenton ei hanes am y maen hir mewn nodyn ar ‘solitary Maenhir’ ger Abergwaun, yn gynnar yn ei Tour: ‘Maen hir (making Meini hirion in the plural) literally translated a long stone, is here meant to designate one of such erect stones as are numerous over every part of Wales’.[[cite:" + _FMH + "]] Mae Geiriadur Prifysgol Cymru yn rhoi maen hir fel maen hir, carreg ar ei sefyll, monolith, gyda ‘Meineu hirion’ yn Britannia Camden yn 1695.[[cite:" + _GMA + "]]"),
    ("Fenton went on to give his own view of what such stones were for: ‘the rude memorials of the earliest ages serving as well to record various events, such as battles, treaties, covenants, and contracts, as to fix the boundaries of petty dynasties, and less important subdivisions of property.’ That is Fenton’s reading of 1811, given here in his words; Cadw’s line today is that standing stones are thought to be of religious or ceremonial significance.[[cite:" + _FMH + "," + _PL + "]]",
     "Aeth Fenton ymlaen i roi ei farn ei hun ar ddiben meini o’r fath: ‘the rude memorials of the earliest ages serving as well to record various events, such as battles, treaties, covenants, and contracts, as to fix the boundaries of petty dynasties, and less important subdivisions of property.’ Dyna ddarlleniad Fenton yn 1811, a roddir yma yn ei eiriau ef; llinell Cadw heddiw yw y credir bod meini hirion o arwyddocâd crefyddol neu seremonïol.[[cite:" + _FMH + "," + _PL + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates the standing stones to the Bronze Age, about 2300–800 BC. They were raised by the farming people of Dewisland in the centuries after the builders of Carreg Samson and Tre-Wallter Llwyd, in the same age as the burial mound at Rhyndaston Fawr from which, the Pembrokeshire survey recorded, bronze age urns came.[[cite:" + _ALL + "," + _IHA + "," + _ITG + "]]",
     "Mae Cadw yn dyddio’r meini hirion i’r Oes Efydd, tua 2300–800 CC. Fe’u codwyd gan bobl amaethyddol Pebidiog yn y canrifoedd ar ôl adeiladwyr Carreg Samson a Thre-Wallter Llwyd, yn yr un oes â’r domen gladdu yn Rhyndaston Fawr y daeth wrnau o’r Oes Efydd ohoni, yn ôl arolwg Sir Benfro.[[cite:" + _ALL + "," + _IHA + "," + _ITG + "]]"),
    ("The record ties stone and mound together in two places. At Ty-Newydd-Grug the mound that stood 30 yards from the stone held two pots, one large and striped; at Rhyndaston Fawr the mound a tenth of a mile from the stone gave up what the Pembrokeshire survey called ‘very fine bronze age urns’. The Commission thought the Ty-Newydd-Grug stone ‘probably had some connection’ with its mound, and that is as far as the record goes.[[cite:" + _ITG + "," + _IHA + "]]",
     "Mae’r cofnod yn clymu maen a thomen ynghyd mewn dau le. Yn Nhy-Newydd-Grug roedd y domen a safai 30 llath o’r maen yn dal dau bot, un mawr a streipiau arno; yn Rhyndaston Fawr rhoddodd y domen ddegfed ran o filltir o’r maen yr hyn a alwodd arolwg Sir Benfro yn ‘very fine bronze age urns’. Credai’r Comisiwn fod maen Ty-Newydd-Grug ‘probably had some connection’ â’i domen, a dyna mor bell ag yr â’r cofnod.[[cite:" + _ITG + "," + _IHA + "]]"),

    ("## How Do the Stones Stand Today?",
     "## Sut Mae’r Meini’n Sefyll Heddiw?"),
    ("All eight are scheduled monuments. The Trehale row stands on its south-facing slopes, two of its stones in enclosed fields; Pen-lan-Mabws stands on its hill shoulder, Lower Broad Moor near the meeting of the rivers, and its companion in a boulder-strewn field that has not been ploughed.[[cite:" + _ALL + "]]",
     "Mae’r wyth yn henebion cofrestredig. Saif rhes Trehale ar ei llethrau sy’n wynebu’r de, dau o’i meini mewn caeau caeedig; saif Pen-lan-Mabws ar ysgwydd ei fryn, Lower Broad Moor ger cymer yr afonydd, a’i gydymaith mewn cae sy’n frith o glogfeini ac nad yw wedi’i aredig.[[cite:" + _ALL + "]]"),
    ("The old records show what has gone round them: the Penlan ole stone, blasted to a 4-foot stump; the Ty-Newydd-Grug mound, its stones carried off for farm buildings and its pots broken; the Rhyndaston Fawr mound, rifled and destroyed. Against those losses the eight stones on this page have lasted, two of them measured by the Royal Commission a century ago, and all eight protected by Cadw today.[[cite:" + _IED + "," + _ITG + "," + _IHA + "," + _ALL + "]]",
     "Mae’r hen gofnodion yn dangos beth a aeth o’u hamgylch: maen Penlan ole, wedi’i chwythu i fonyn 4 troedfedd; tomen Ty-Newydd-Grug, a’i cherrig wedi’u cario ymaith i godi adeiladau fferm a’i photiau wedi’u torri; tomen Rhyndaston Fawr, wedi’i hysbeilio a’i dinistrio. Yn erbyn y colledion hynny mae’r wyth maen ar y dudalen hon wedi para, dau ohonynt wedi’u mesur gan y Comisiwn Brenhinol ganrif yn ôl, a’r wyth wedi’u gwarchod gan Cadw heddiw.[[cite:" + _IED + "," + _ITG + "," + _IHA + "," + _ALL + "]]"),

    ("## The Long Stones of East Dewisland",
     "## Meini Hirion Dwyrain Pebidiog"),
    ("From the hill shoulder above Pen-lan-Mabws, where Strumble Head shows to the north, to the meadow of the stone by the Western Cleddau, these eight long stones mark the farmland between Mathry, Hayscastle and Wolfscastle as a country of the Bronze Age. Three stand in Cadw’s row at Trehale, one beside the opened mound of Ty-Newydd-Grug, one with its L-shaped head near the urns of Rhyndaston Fawr, and a tall pair where the Anghof meets the Cleddau. The fields that hold them still carry the Cymraeg names Parc y garreg and Gwerglodd y garreg, the field and the meadow of the stone: the Cymry who farmed there named the land after the stones, and the stones still stand in it.[[cite:" + _ALL + "," + _ITG + "," + _IDO + "," + _IHA + "]]",
     "O ysgwydd y bryn uwchben Pen-lan-Mabws, lle gwelir Pen Strwmbl i’r gogledd, i ddôl y garreg wrth y Cleddau Wen, mae’r wyth maen hir hyn yn nodi’r tir fferm rhwng Mathri, Cas-lai a Chas-blaidd fel gwlad o’r Oes Efydd. Saif tri yn rhes Cadw yn Nhrehale, un wrth ymyl y domen a agorwyd yn Nhy-Newydd-Grug, un â’i ben siâp L ger wrnau Rhyndaston Fawr, a phâr tal lle mae’r Anghof yn cwrdd â’r Cleddau. Mae’r caeau sy’n eu dal yn dal i gario’r enwau Cymraeg Parc y garreg a Gwerglodd y garreg, cae a dôl y garreg: enwodd y Cymry a ffermiai yno’r tir ar ôl y meini, ac mae’r meini’n dal i sefyll ynddo.[[cite:" + _ALL + "," + _ITG + "," + _IDO + "," + _IHA + "]]"),

    ("-> place-tre-wallter-llwyd-and-the-tombs-of-mathry.html | Tre-Wallter Llwyd and the Tombs of Mathry",
     "-> place-tre-wallter-llwyd-and-the-tombs-of-mathry.html | Tre-Wallter Llwyd a Beddrodau Mathri"),
    ("-> place-garn-turne-and-the-tombs-of-wolfscastle.html | Garn Turne, Wolfscastle",
     "-> place-garn-turne-and-the-tombs-of-wolfscastle.html | Garn Turne, Cas-blaidd"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> place-standing-stones-of-maenclochog.html | The Standing Stones of Maenclochog",
     "-> place-standing-stones-of-maenclochog.html | Meini Hirion Maenclochog"),
    ("-> place-dyffryn-circle-and-the-stones-of-puncheston.html | Dyffryn Stone Circle and the Stones of Puncheston",
     "-> place-dyffryn-circle-and-the-stones-of-puncheston.html | Cylch Cerrig Dyffryn a Meini Cas-mael"),
    ("-> place-cantref-pebidiog.html | The Cantref of Pebidiog",
     "-> place-cantref-pebidiog.html | Cantref Pebidiog"),
    ("-> place-inscribed-stones-of-sealyham-and-llangwarren.html | The Inscribed Stones of Sealyham, Llangwarren and Mathry",
     "-> place-inscribed-stones-of-sealyham-and-llangwarren.html | Meini Arysgrifedig Sealyham, Llangwarren a Mathri"),
    ("-> town-haverfordwest.html | Haverfordwest",
     "-> town-haverfordwest.html | Hwlffordd"),
    ("-> town-fishguard.html | Fishguard",
     "-> town-fishguard.html | Abergwaun"),
    ("-> person-george-owen-henllys.html | George Owen of Henllys",
     "-> person-george-owen-henllys.html | George Owen o Henllys"),
])

PLACES = [
    ("standing-stones-of-hayscastle-and-wolfscastle", "Standing Stones of Hayscastle and Wolfscastle", "Meini Hirion Cas-lai a Chas-blaidd", "ancient", 51.92094, -5.08211,
     "Bronze Age", "stone", "",
     "Eight Bronze Age standing stones between Mathry, Hayscastle and Wolfscastle: Cadw’s row of three at Trehale, the stones of Pen-lan-Mabws, Ty-Newydd-Grug and Rhyndaston Fawr, and the Lower Broad Moor pair by the Western Cleddau.",
     "Wyth maen hir o’r Oes Efydd rhwng Mathri, Cas-lai a Chas-blaidd: rhes o dri Cadw yn Nhrehale, meini Pen-lan-Mabws, Ty-Newydd-Grug a Rhyndaston Fawr, a phâr Lower Broad Moor wrth y Cleddau Wen."),
]

PHOTOS = {
 "standing-stones-of-hayscastle-and-wolfscastle": ("Standing Stone - geograph.org.uk - 4600927.jpg", "The Rhyndaston Fawr standing stone in Hayscastle parish", "Maen hir Rhyndaston Fawr ym mhlwyf Cas-lai", "Deborah Tilley, CC BY-SA 2.0"),
}
