"""The fuller place pages, monuments of Wales, batch 20, part 39 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for the standing stones, the cross-carved stone and the holy well of
Dewisland, the land of St Davids in the far west of Pembrokeshire.
Page "standing-stones-and-crosses-of-dewisland", pinned at Tre-maen-hir: Tre-Maen Hir Standing Stones, Brawdy (PE130),
the Standing Stone North-West of Trecenny Farm, St Davids (PE414), the Mesur-y-Dorth Cross-Incised Stone, Llanrhian
(PE047), and the Well South of Rhos-y-Cribed, St Davids, Pistyll Dewi (PE571). The tombs of Dewisland are on their own
page (tombs-of-dewisland, file 30) and are only linked here.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night20.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given), and old printed accounts read on
archive.org, every figure checked against the page image: the Royal Commission's Inventory of the Ancient Monuments in
Wales and Monmouthshire, VII, County of Pembroke (1925), no. 516 and the note to no. 518 (pp. 175-176), no. 940
(p. 322), the note on the lost chapels (p. 326), nos. 964-965 (p. 333) and nos. 1164-1166 and 1172-1174
(pp. 410, 412-413); Richard Fenton, A Historical Tour through Pembrokeshire (1811), pp. 36 and 51-52 (leaves n57 and
n72-73); A. W. Wade-Evans, Life of St David (London, 1923), the translation of Rhygyfarch's Life, section 7 (p. 6) and
the note on p. 77; Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Brawdy', 'Llanreithan', 'Whitchurch';
Geiriadur Prifysgol Cymru, 'torth', 'mesur', 'pistyll'; and the site's cites m16-gpc-maen, m30-gpc-tref,
m30-gpc-ffynnon and m30-lbs-ailbe.
Care taken: the Inventory's OCR misreads were checked on the page image (Hicks's find on Tre maenhir common was about
1883, not 1888; Trecenny 90 inches; Mesur y Dorth 50 yards, 6 and 2 inches; the fathom about 3 1/2 yards). The
Inventory's monuments are matched to Cadw's by the Inventory's own latitude and longitude (no. 1165 Tre maenhir =
PE130; no. 940 Trecenny = PE414; no. 516 Mesur y Dorth = PE047; no. 964 Capel y Pistill and Well = PE571). Where the
Inventory and Cadw differ (Trecenny north-east or north-west of the farm; one Tre-maen-hir stone lying in 1921), each is
given as its own. Fenton's spring under the cathedral, which he also calls Pistyll Dewi, is a different spring and is
not used. The Whitchurch Ffynnon Dewi (no. 1173) is a second well of Dewi, near Tre-maen-hir, told as such. Distances
from lat/lon (Cadw records; St Davids 51.881, -5.266; St Non's Chapel 51.873, -5.268; Carreg Samson 51.960, -5.135;
Coetan Arthur 51.90448, -5.30815; Lecha 51.89959, -5.18237; White House 51.91150, -5.16249; Tre-ffynnon 51.91504,
-5.12237; St Elvis 51.87101, -5.17974; Whitchurch Ffynnon Dewi from the Inventory, 51.885, -5.146): Tre-maen-hir to
Trecenny 3.8 mi W, to Mesur y Dorth 2.8 NNE, to the well 5.6 WSW, to St Davids 4.7 W, to Lecha 1.1 WNW, to White House
1.3 N, to Tre-ffynnon 2.2 NE, to St Elvis 1.8 SSW, to the Whitchurch Ffynnon Dewi 0.7 SE; Trecenny to St Davids 0.9
WSW, to the well 1.9 WSW, to Coetan Arthur 2.9 WNW; Mesur y Dorth to Carreg Samson 2.0 NNE, to Tre-ffynnon 1.6 SE, to
White House 1.6 SSW, to St Davids 6.2 SW; the well to St Davids 1.1 NE, to St Non's Chapel 0.7 E.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m39-.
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
_FENT = "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811)"
_INVBY = ("Royal Commission on the Ancient and Historical Monuments in Wales and Monmouthshire (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru a Mynwy (" + _SCAN[1] + ")")
_LEW = ("Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")")
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
_INV = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VII, County of Pembroke (London, 1925), "
_INVU = _IA + "bwb_KV-186-425/page/"

_TM = "m39-cadw-tremaenhir"
_TC = "m39-cadw-trecenny"
_MD = "m39-cadw-mesur"
_PD = "m39-cadw-pistyll"
_ALL = ",".join([_TM, _TC, _MD, _PD])
_ITM = "m39-inv-tremaenhir"
_IWH = "m39-inv-whitchurch"
_ITC = "m39-inv-trecenny"
_IMD = "m39-inv-mesur"
_IPD = "m39-inv-pistyll"
_ICH = "m39-inv-chapels"
_FMD = "m39-fenton-mesur"
_FBA = "m39-fenton-baptism"
_WE = "m39-wadeevans1923"
_LBR = "m39-lewis-brawdy"
_LWH = "m39-lewis-whitchurch"
_LLR = "m39-lewis-llanreithan"
_GTO = "m39-gpc-torth"
_GME = "m39-gpc-mesur"
_GPI = "m39-gpc-pistyll"
_GMA = "m16-gpc-maen"
_GTR = "m30-gpc-tref"
_GFF = "m30-gpc-ffynnon"
_LBS = "m30-lbs-ailbe"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources: Cadw ----------
CITES[_TM] = src(
    "Cadw: PE130", "Cadw: PE130", "Tre-Maen Hir Standing Stones, Brawdy, scheduled monument PE130", *_CADW,
    "Cadw’s description: two standing stones, probably of the Bronze Age (about 2300–800 BC). The north-west stone is 2.3 m high and 0.6 m square at the base, tapering to a point, and stands in open ground; the second, about 100 m to the south-east in a hedge bank, is 2.7 m high, 2 m wide and 1.7 m deep.",
    "Disgrifiad Cadw: dau faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen gogledd-orllewinol yn 2.3 m o uchder ac yn 0.6 m wrth 0.6 m yn ei fôn, yn meinhau i bwynt, ac yn sefyll ar dir agored; mae’r ail, tua 100 m i’r de-ddwyrain mewn clawdd, yn 2.7 m o uchder, 2 m o led ac 1.7 m o ddyfnder.",
    url=_AM + "131863-tre-maen-hir-standing-stones-brawdy")
CITES[_TC] = src(
    "Cadw: PE414", "Cadw: PE414", "Standing Stone North-West of Trecenny Farm, St Davids, scheduled monument PE414", *_CADW,
    "Cadw’s description: a standing stone, probably of the Bronze Age, 2 m high and 1 m by 0.6 m at the base; diamond-shaped in plan, tapering slightly to a flat-headed top.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg, 2 m o uchder ac 1 m wrth 0.6 m wrth ei fôn; siâp diemwnt ar gynllun, yn meinhau ychydig at frig gwastad.",
    url=_AM + "131640-standing-stone-north-west-of-trecenny-farm-st-davids-and-the-cathedral-close")
CITES[_MD] = src(
    "Cadw: PE047", "Cadw: PE047", "Mesur-y-Dorth Cross-Incised Stone, Llanrhian, scheduled monument PE047", *_CADW,
    "Cadw’s description: a stone with a cross carved on it, probably medieval, set into the boundary wall of a private dwelling on the Fishguard to St Davids road: a wheel-headed cross on an oblong stone about 0.9 m high and 0.5 m wide.",
    "Disgrifiad Cadw: maen â chroes wedi’i cherfio arno, o’r oesoedd canol yn ôl pob tebyg, wedi’i osod yn wal derfyn annedd breifat ar y ffordd o Abergwaun i Dyddewi: croes ben-olwyn ar faen hirsgwar tua 0.9 m o uchder a 0.5 m o led.",
    url=_AM + "130490-mesur-y-dorth-cross-incised-stone-llanrhian")
CITES[_PD] = src(
    "Cadw: PE571", "Cadw: PE571", "Well South of Rhos-y-Cribed, St Davids (Pistyll Dewi, Ffynnon Dewi), scheduled monument PE571", *_CADW,
    "Cadw’s description: a holy well, known as Pistyll Dewi or Ffynnon Dewi. A stone-built, squared wellhead about 1.5 m across covers a spring, and the water runs away to the south-east along a stone-lined channel. Tradition holds that the spring arose miraculously at the baptism of Dewi by St Elvis (Ailbe), and that its water restored the sight of Dewi’s blind godfather, who held the baby. The well is repeatedly associated with the remains of a chapel, and some accounts say the water ran under the chapel’s altar; the chapel is now hidden in undergrowth. The structure is truncated and was once covered by slabs or a vault; it is likely to be medieval. Through Elvis (Ailbe) the well recalls the early church’s links with Ireland.",
    "Disgrifiad Cadw: ffynnon sanctaidd, a elwir Pistyll Dewi neu Ffynnon Dewi. Mae pen ffynnon sgwâr o gerrig, tua 1.5 m ar draws, yn gorchuddio tarddell, ac mae’r dŵr yn rhedeg i ffwrdd i’r de-ddwyrain ar hyd sianel â leinin o gerrig. Yn ôl traddodiad cododd y darddell yn wyrthiol pan fedyddiwyd Dewi gan Sant Eilfyw (Ailbe), ac adferodd ei dŵr olwg tad bedydd dall Dewi, a ddaliai’r baban. Cysylltir y ffynnon dro ar ôl tro ag olion capel, a dywed rhai hanesion fod y dŵr yn rhedeg dan allor y capel; mae’r capel bellach o’r golwg mewn prysgwydd. Mae’r adeiladwaith wedi’i dorri’n fyr, ac fe’i gorchuddid gynt gan slabiau neu gromen; mae’n debygol o fod o’r oesoedd canol. Drwy Eilfyw (Ailbe) mae’r ffynnon yn cofio cysylltiadau’r eglwys gynnar ag Iwerddon.",
    url=_AM + "132194-well-south-of-rhos-y-cribed-st-davids-and-the-cathedral-close")

# ---------- the sources: the Royal Commission's Inventory (1925) ----------
CITES[_ITM] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1164–1166", "Rhestr CBHC, Penfro, 1925, rhifau 1164–1166",
    _INV + "p. 410, nos. 1164, 1165 and 1166, meini hirion of the parish of Whitchurch", *_INVBY,
    "No. 1164, ‘Llanungar Fawr Maenhir’: ‘A fine monolith 300 yards south-west of the farm-house of Llanungar Fawr. It stands 7 feet above the soil, and leans slightly eastward.’ Marked on the Ordnance sheet as ‘Cromlech’, but ‘there is no trace of other stones around it’; the field is Parc garreg. Visited 27 April 1920. No. 1165, ‘Stones at Tre maenhir’: ‘On the farm of Tre maenhir are two standing stones; one erect in the hedge of the farm-yard, the other recumbent on the further side of the road. Both are rude monoliths from 7 feet to 8 feet high. The initials J. G. cut on one are those of the late John Gibbon, who was born here, and occupied the farm for over 60 years. He informed the Pembrokeshire Survey enquirer that “it was a tradition in his family that before the fields were enclosd the farm was a sheep-walk, and that the ‘rounding-up’ was at three meini hirion—hence the name Tre maenhir or Tri maen hir. There can be no doubt that the former is the correct form of the farm name.—Visited, 20th April, 1921.’ No. 1166: on Parc y garreg, the second field south of Tre Cadwgan farm-house, ‘an erect stone, about 4½ feet above the level of the soil, and bluntly pointed’. Visited 13 April 1921.",
    "Rhif 1164, ‘Llanungar Fawr Maenhir’: ‘A fine monolith 300 yards south-west of the farm-house of Llanungar Fawr. It stands 7 feet above the soil, and leans slightly eastward.’ Fe’i nodir ar fap yr Ordnans fel ‘Cromlech’, ond ‘there is no trace of other stones around it’; Parc garreg yw’r cae. Ymwelwyd 27 Ebrill 1920. Rhif 1165, ‘Stones at Tre maenhir’: ‘On the farm of Tre maenhir are two standing stones; one erect in the hedge of the farm-yard, the other recumbent on the further side of the road. Both are rude monoliths from 7 feet to 8 feet high. The initials J. G. cut on one are those of the late John Gibbon, who was born here, and occupied the farm for over 60 years. He informed the Pembrokeshire Survey enquirer that “it was a tradition in his family that before the fields were enclosd the farm was a sheep-walk, and that the ‘rounding-up’ was at three meini hirion—hence the name Tre maenhir or Tri maen hir. There can be no doubt that the former is the correct form of the farm name.—Visited, 20th April, 1921.’ Rhif 1166: ar Barc y garreg, yr ail gae i’r de o ffermdy Tre Cadwgan, ‘an erect stone, about 4½ feet above the level of the soil, and bluntly pointed’. Ymwelwyd 13 Ebrill 1921.",
    url=_INVU + "n625")
CITES[_IWH] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 1172–1174", "Rhestr CBHC, Penfro, 1925, rhifau 1172–1174",
    _INV + "pp. 412–413, nos. 1172 (the parish church), 1173 (Ffynnon Dewi) and 1174 (Neolithic Factory), parish of Whitchurch", *_INVBY,
    "No. 1172: the parish church, dedicated to St David. ‘Immediately in front of the churchyard gate, on the margin of an open common, is an erect stone 22 inches above the soil and 19 inches in breadth; said with much probability to be the stump of a cross, or part of a calvary. The stone is known as Maen Dewi—St. David’s stone. It is stated that in former times all bodies were carried round this stone before entering the church.—Visited, 19th April, 1921.’ No. 1173, ‘Ffynnon Dewi’: ‘A spring, over two miles east of the church. It is still known as St. David’s Well, and its water is remembered as having been held in high repute for curative purposes.’ No. 1174: ‘On Tre maenhir common, about the year 1883, Dr. Henry Hicks, F.R.S., President of the Geological Society, discovered evidences of a factory of neolithic implements’; four stone axes from the site are in Tenby Museum, of the fine-grained ash of the district, of gabbro, of chert, and of ash ‘finely worked and polished’. No. 1175 lists the field names Parc y groes and Parc carreg on the same Ordnance sheet.",
    "Rhif 1172: eglwys y plwyf, wedi’i chysegru i Ddewi Sant. ‘Immediately in front of the churchyard gate, on the margin of an open common, is an erect stone 22 inches above the soil and 19 inches in breadth; said with much probability to be the stump of a cross, or part of a calvary. The stone is known as Maen Dewi—St. David’s stone. It is stated that in former times all bodies were carried round this stone before entering the church.—Visited, 19th April, 1921.’ Rhif 1173, ‘Ffynnon Dewi’: ‘A spring, over two miles east of the church. It is still known as St. David’s Well, and its water is remembered as having been held in high repute for curative purposes.’ Rhif 1174: ‘On Tre maenhir common, about the year 1883, Dr. Henry Hicks, F.R.S., President of the Geological Society, discovered evidences of a factory of neolithic implements’; mae pedair bwyell garreg o’r safle yn Amgueddfa Dinbych-y-pysgod, o ludw mân y fro, o gabro, o gert, ac o ludw ‘finely worked and polished’. Mae rhif 1175 yn rhestru enwau’r caeau Parc y groes a Parc carreg ar yr un ddalen Ordnans.",
    url=_INVU + "n627")
CITES[_ITC] = src(
    "RCAHMW Inventory, Pembroke, 1925, no. 940", "Rhestr CBHC, Penfro, 1925, rhif 940",
    _INV + "p. 322, no. 940, ‘Trecenny Stone’, parish of St Davids", *_INVBY,
    "‘About 100 yards north-east of Trecenny farm-house is a massive erect stone with square head, standing 90 inches above ground. Tradition is silent respecting it.—Visited, 27th September, 1921.’ The note records the Pembrokeshire Archaeological Survey’s suggestion that Trecenny may be associated with Ceneu, son of Couin ap Ceredig, and adds: ‘Trecenny may have been the tribal patrimony of a Ceneu ab Cywin’.",
    "‘About 100 yards north-east of Trecenny farm-house is a massive erect stone with square head, standing 90 inches above ground. Tradition is silent respecting it.—Visited, 27th September, 1921.’ Mae’r nodyn yn cofnodi awgrym Arolwg Archaeolegol Sir Benfro y gellir cysylltu Trecenny â Ceneu, mab Couin ap Ceredig, ac yn ychwanegu: ‘Trecenny may have been the tribal patrimony of a Ceneu ab Cywin’.",
    url=_INVU + "n499")
CITES[_IMD] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 516 and 518", "Rhestr CBHC, Penfro, 1925, rhifau 516 a 518",
    _INV + "pp. 175–176, no. 516, ‘Mesur y Dorth’, and the note to no. 518, parish of Llanreithan", *_INVBY,
    "‘Built into the wall on the side of the high-road from Fishguard to St. Davids, about 50 yards north-east of the farm-house of Mesur y Dorth, is a stone bearing an equal-armed incised cross within a circle, and having the lower limb continued 6 inches below the circle. The cross is formed of two grooved lines with a space of 2 inches between them. The circle, which is irregularly drawn, is of only one line. There is no form of decoration beyond the incised lines.—Visited, 7th July, 1920.’ Note: ‘According to Archdeacon Payne of St. Davids, “Mesur y Dorth” derived its name from a tradition that in a time of peculiar scarcity, an order was issued by the bishop as lord of the manor for fixing the assize of bread, when it was determined that the dimensions of the loaf should equal those of the circle upon this stone.’ ‘The small hamlet of Groes goch a mile to the west [in the neighbouring parish of Llanrian] “derives its name from it, unless it marks the site of another similar object” (Jones and Freeman’s St. Davids, 1856, p. 238).’ Note to no. 518: Mesur y dorth farm-house has ‘clearly a comparatively modern name derived from close propinquity to the cross-marked stone’.",
    "‘Built into the wall on the side of the high-road from Fishguard to St. Davids, about 50 yards north-east of the farm-house of Mesur y Dorth, is a stone bearing an equal-armed incised cross within a circle, and having the lower limb continued 6 inches below the circle. The cross is formed of two grooved lines with a space of 2 inches between them. The circle, which is irregularly drawn, is of only one line. There is no form of decoration beyond the incised lines.—Visited, 7th July, 1920.’ Nodyn: ‘According to Archdeacon Payne of St. Davids, “Mesur y Dorth” derived its name from a tradition that in a time of peculiar scarcity, an order was issued by the bishop as lord of the manor for fixing the assize of bread, when it was determined that the dimensions of the loaf should equal those of the circle upon this stone.’ ‘The small hamlet of Groes goch a mile to the west [in the neighbouring parish of Llanrian] “derives its name from it, unless it marks the site of another similar object” (Jones and Freeman’s St. Davids, 1856, p. 238).’ Nodyn i rif 518: mae gan ffermdy Mesur y dorth ‘clearly a comparatively modern name derived from close propinquity to the cross-marked stone’.",
    url=_INVU + "n308")
CITES[_IPD] = src(
    "RCAHMW Inventory, Pembroke, 1925, nos. 964–965", "Rhestr CBHC, Penfro, 1925, rhifau 964–965",
    _INV + "p. 333, no. 964, ‘Capel y Pistill and Well’, and no. 965, ‘Capel y Gwrhyd’, parish of St Davids", *_INVBY,
    "No. 964: ‘The site of this chapel (of which nothing remains above the soil), with its well, is distant about one mile south-west of the cathedral, at the head of Porth Clais creek. The spring is protected by a well-head of masonry and hidden beneath a dense growth of brambles.—Visited, 19th September, 1921.’ Quoting Browne Willis, Survey of St. Davids, p. 53: ‘Westwards of the town, about a mile distant, near the key [quay], stands Capel y Pistyll, which has its name from a spring that runs under it, into a cistern at the east end, under the pinion.’ ‘The spring is said to have been miraculously produced for the baptism of St. David: “Ad baptizandi namque ministerium aquae limpidissimae fons illico prorupit, qui usque hodie in loco qui Porthcleis appellatur cernentibus apparet” (Angl. Sac., ii, 631; Jones and Freeman, St. David’s, p. 228).’ No. 965: Capel y Gwrhyd, about 1¾ miles north-east of the city, on Parc yr Eglwys; the Transactions of the West Wales Historical Society: ‘The site of Capel y Gwrhyd or the chapel of the Fathom, so called according to Browne Willis, because people used to show St. David’s fathom (i.e., the length of St. David’s expanded arms, about 3½ yards long) on an arch of the chapel’. Visited 28 September 1921.",
    "Rhif 964: ‘The site of this chapel (of which nothing remains above the soil), with its well, is distant about one mile south-west of the cathedral, at the head of Porth Clais creek. The spring is protected by a well-head of masonry and hidden beneath a dense growth of brambles.—Visited, 19th September, 1921.’ Gan ddyfynnu Browne Willis, Survey of St. Davids, t. 53: ‘Westwards of the town, about a mile distant, near the key [quay], stands Capel y Pistyll, which has its name from a spring that runs under it, into a cistern at the east end, under the pinion.’ ‘The spring is said to have been miraculously produced for the baptism of St. David: “Ad baptizandi namque ministerium aquae limpidissimae fons illico prorupit, qui usque hodie in loco qui Porthcleis appellatur cernentibus apparet” (Angl. Sac., ii, 631; Jones and Freeman, St. David’s, t. 228).’ Rhif 965: Capel y Gwrhyd, tua 1¾ milltir i’r gogledd-ddwyrain o’r ddinas, ar Barc yr Eglwys; Trafodion Cymdeithas Hanes Gorllewin Cymru: ‘The site of Capel y Gwrhyd or the chapel of the Fathom, so called according to Browne Willis, because people used to show St. David’s fathom (i.e., the length of St. David’s expanded arms, about 3½ yards long) on an arch of the chapel’. Ymwelwyd 28 Medi 1921.",
    url=_INVU + "n510")
CITES[_ICH] = src(
    "RCAHMW Inventory, Pembroke, 1925, p. 326", "Rhestr CBHC, Penfro, 1925, t. 326",
    _INV + "p. 326, ‘Extinct Chapels’, parish of St Davids", *_INVBY,
    "‘Browne Willis in his Survey of the Cathedral Church of St. David (1716), copying from a memorandum of George Owen (d. 1613), who possessed an intimate and lifelong acquaintance with the district, states (p. 52) that “there were formerly several chapels about St. Davids which all belong’d to the mother church, dedicated to several saints, and were commodiously seated to draw the devotions of pilgrims.”’ He names St Non’s chapel, St Justinian’s and Capel Patrick. ‘There were also Capel y Pistyll and Capel Gwrhyd, both of which had been deserted and may have more or less disappeared when George Owen wrote his memorandum’.",
    "‘Browne Willis in his Survey of the Cathedral Church of St. David (1716), copying from a memorandum of George Owen (d. 1613), who possessed an intimate and lifelong acquaintance with the district, states (p. 52) that “there were formerly several chapels about St. Davids which all belong’d to the mother church, dedicated to several saints, and were commodiously seated to draw the devotions of pilgrims.”’ Mae’n enwi capel Non, capel Stinan a Chapel Padrig. ‘There were also Capel y Pistyll and Capel Gwrhyd, both of which had been deserted and may have more or less disappeared when George Owen wrote his memorandum’.",
    url=_INVU + "n503")

# ---------- the sources: Fenton, Wade-Evans, Lewis ----------
CITES[_FMD] = src(
    "Fenton, 1811, p. 36", "Fenton, 1811, t. 36", _FENT + ", p. 36", *_FEN,
    "‘Fall into the main road leading from Fishguard to St. David’s, at a place called Mesur y Dorth, the measure of the loaf, from a stone having a circular line sculptured on it, with a cross, one of the many that, at intervals, are remembered marking the different roads leading to St. David’s, the encouraging directory of the pilgrims frequenting it.’",
    "‘Fall into the main road leading from Fishguard to St. David’s, at a place called Mesur y Dorth, the measure of the loaf, from a stone having a circular line sculptured on it, with a cross, one of the many that, at intervals, are remembered marking the different roads leading to St. David’s, the encouraging directory of the pilgrims frequenting it.’",
    url=_IA + "b22013179/page/n57")
CITES[_FBA] = src(
    "Fenton, 1811, pp. 51–52", "Fenton, 1811, tt. 51–52", _FENT + ", pp. 51–52", *_FEN,
    "Of the birth of Dewi: ‘to minister to the child’s baptism, a fountain of the purest water broke forth, to be seen to this day, where, by Relveus, bishop of Munster, just at that instant by divine providence landed from Ireland, he was baptized, not without an additional miracle to sanctify the ceremony, for one Movi, then blind, who immersed the child, by the splashing of the holy water, was restored to sight.’",
    "Am eni Dewi: ‘to minister to the child’s baptism, a fountain of the purest water broke forth, to be seen to this day, where, by Relveus, bishop of Munster, just at that instant by divine providence landed from Ireland, he was baptized, not without an additional miracle to sanctify the ceremony, for one Movi, then blind, who immersed the child, by the splashing of the holy water, was restored to sight.’",
    url=_IA + "b22013179/page/n72")
CITES[_WE] = src(
    "Wade-Evans, Life of St David, 1923, p. 6 and p. 77", "Wade-Evans, Life of St David, 1923, t. 6 a t. 77",
    "A. W. Wade-Evans, Life of St David (London: SPCK, 1923), translation of the Life by Rhygyfarch, section 7 (p. 6), and the notes (including p. 77)",
    "A. W. Wade-Evans (" + _SCAN[0] + ")", "A. W. Wade-Evans (" + _SCAN[1] + ")",
    "§ 7: ‘Again, when he was baptized by Aelvyw, bishop of the people of Mynyw (or of the people of Munster), a fountain of clearest water, bursting forth, suddenly appeared in that place for the administration of baptism, which had never been seen before. Moreover, it cured the eyes of a blind monk, who held him while he was baptized’; the blind saint ‘took the water, wherein the body of the holy infant had been thrice dipped, and sprinkled his own face with it three times, and, sooner than said, he joyfully received the sight of his eyes and the full completion of his countenance. And all who were present glorified the Lord and holy David on that day.’ Note to § 7: ‘Aelvyw: the full Welsh form of the name of St. Ailbe, patron saint of Munster’. In the notes Wade-Evans records that Gerald of Wales has ‘the child to be baptized at Porthclais’, and that St Aelvyw’s ‘foundation in Wales is at St. Elvis near St. Davids’.",
    "§ 7: ‘Again, when he was baptized by Aelvyw, bishop of the people of Mynyw (or of the people of Munster), a fountain of clearest water, bursting forth, suddenly appeared in that place for the administration of baptism, which had never been seen before. Moreover, it cured the eyes of a blind monk, who held him while he was baptized’; cymerodd y sant dall ‘the water, wherein the body of the holy infant had been thrice dipped, and sprinkled his own face with it three times, and, sooner than said, he joyfully received the sight of his eyes and the full completion of his countenance. And all who were present glorified the Lord and holy David on that day.’ Nodyn i § 7: ‘Aelvyw: the full Welsh form of the name of St. Ailbe, patron saint of Munster’. Yn y nodiadau mae Wade-Evans yn cofnodi bod Gerallt Gymro yn rhoi ‘the child to be baptized at Porthclais’, a bod sefydliad Eilfyw ‘in Wales is at St. Elvis near St. Davids’.",
    url=_IA + "MN5136ucmf_5")
CITES[_LBR] = src(
    "Lewis, 1834: Brawdy", "Lewis, 1834: Breudeth",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Brawdy’", *_LEW,
    "‘BRAWDY, a parish in the hundred of Dewisland, county of Pembroke, South Wales, 7 miles (E.) from St. David’s, containing 768 inhabitants. This parish, which is intersected by the turnpike road from Haverfordwest to St. David’s, is, with the exception of a comparatively small portion, consisting of hills and moors, enclosed, and in a good state of cultivation.’ ‘The church is dedicated to St. David.’",
    "‘BRAWDY, a parish in the hundred of Dewisland, county of Pembroke, South Wales, 7 miles (E.) from St. David’s, containing 768 inhabitants. This parish, which is intersected by the turnpike road from Haverfordwest to St. David’s, is, with the exception of a comparatively small portion, consisting of hills and moors, enclosed, and in a good state of cultivation.’ ‘The church is dedicated to St. David.’",
    url=_IA + "topographicaldic11lewi")
CITES[_LWH] = src(
    "Lewis, 1834: Whitchurch", "Lewis, 1834: Whitchurch",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Whitchurch’ (hundred of Dewisland)", *_LEW,
    "‘WHITCHURCH, a parish in the hundred of Dewisland, county of Pembroke, South Wales, 12 miles (N. W. by W.) from Haverfordwest, containing 1028 inhabitants. This parish, which contains the small sea-port town of Solva’, ‘is situated on the coast of St. Bride’s bay, and on the turnpike road from Haverfordwest to St. David’s.’ ‘The church, dedicated to St. David, is not remarkable for any architectural details of importance.’",
    "‘WHITCHURCH, a parish in the hundred of Dewisland, county of Pembroke, South Wales, 12 miles (N. W. by W.) from Haverfordwest, containing 1028 inhabitants. This parish, which contains the small sea-port town of Solva’, ‘is situated on the coast of St. Bride’s bay, and on the turnpike road from Haverfordwest to St. David’s.’ ‘The church, dedicated to St. David, is not remarkable for any architectural details of importance.’",
    url=_IA + "topographicaldic12lewi")
CITES[_LLR] = src(
    "Lewis, 1834: Llanreithan", "Lewis, 1834: Llanrheithan",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanreithan (Llan-Rhidian)’", *_LEW,
    "‘LLANREITHAN (LLAN-RHIDIAN), a parish in the hundred of Dewisland, county of Pembroke, South Wales, 4 miles (N. E. by E.) from Solva, containing 141 inhabitants. This parish, which derives its name from the dedication of its church, is pleasantly situated in the north-western part of the county, and comprises some fertile tracts of land’; the tithes belong to the Subchanter and Minor Chapter of the cathedral church of St David’s.",
    "‘LLANREITHAN (LLAN-RHIDIAN), a parish in the hundred of Dewisland, county of Pembroke, South Wales, 4 miles (N. E. by E.) from Solva, containing 141 inhabitants. This parish, which derives its name from the dedication of its church, is pleasantly situated in the north-western part of the county, and comprises some fertile tracts of land’; mae’r degwm yn eiddo i Is-gantor a Mân Gabidwl eglwys gadeiriol Tyddewi.",
    url=_IA + "topographicaldic12lewi")

# ---------- the sources: Geiriadur Prifysgol Cymru ----------
CITES[_GTO] = src(
    "GPC: torth", "GPC: torth", "Geiriadur Prifysgol Cymru, ‘torth’", *_GPC,
    "torth, feminine noun, plural torthau, borrowed from late Latin torta: ‘loaf (of bread, also of other food)’; recorded from the ninth century (‘douceint torth’, two hundred loaves).",
    "torth, enw benywaidd, lluosog torthau, benthyg o’r Lladin diweddar torta: ‘Bara a gresir yn delpyn cymharol fawr ac a dafellir fel arfer i’w fwyta’; wedi’i gofnodi o’r nawfed ganrif (‘douceint torth’, dau gant o dorthau).",
    url=_GPCU + "100088", lang="cy")
CITES[_GME] = src(
    "GPC: mesur", "GPC: mesur", "Geiriadur Prifysgol Cymru, ‘mesur’ (1)", *_GPC,
    "mesur, masculine noun: measure, measurement, size, extent; a standard of measure.",
    "mesur, enw gwrywaidd: mesur, mesuriad, maint, hyd a lled; safon fesur.",
    url=_GPCU + "75985", lang="cy")
CITES[_GPI] = src(
    "GPC: pistyll", "GPC: pistyll", "Geiriadur Prifysgol Cymru, ‘pistyll’", *_GPC,
    "pistyll, masculine noun, plural pistylloedd, pistyllau: ‘waterfall, cataract, spring, brook; fall of water under which a vessel may be placed and filled’; water-pipe, conduit, spout.",
    "pistyll, enw gwrywaidd, lluosog pistylloedd, pistyllau: ‘Rhaeadr, sgwd, ffynnon o ddŵr codi, ffrwd fechan; disgyniad bychan o ddŵr y gellir gosod llestr dano i’w lenwi’; pibell ddŵr, cwndid, pig.",
    url=_GPCU + "84142", lang="cy")


# ---------- the page ----------
LONG["standing-stones-and-crosses-of-dewisland"] = _page([
    ("Dewisland, the land of Dewi at the western end of Wales, keeps more than its cathedral and its tombs. Across its farms stand four monuments that Cadw protects by law: the two tall stones of Tre-maen-hir in Brawdy, the flat-headed stone by Trecenny just outside the city of St Davids, the stone carved with a ringed cross at Mesur y Dorth on the old road from Fishguard, and the holy well of Pistyll Dewi above Porth Clais, where Dewi was baptised.[[cite:" + _ALL + "]]",
     "Mae Pebidiog, gwlad Dewi ym mhen gorllewinol Cymru, yn cadw mwy na’i heglwys gadeiriol a’i beddau. Ar draws ei ffermydd saif pedair heneb y mae Cadw yn eu gwarchod gan y gyfraith: dau faen tal Tre-maen-hir ym Mreudeth, y maen pen-gwastad ger Trecenny ychydig y tu allan i ddinas Tyddewi, y maen â chroes mewn cylch wedi’i cherfio arno ym Mesur y Dorth ar yr hen ffordd o Abergwaun, a ffynnon sanctaidd Pistyll Dewi uwchben Porth Clais, lle bedyddiwyd Dewi.[[cite:" + _ALL + "]]"),
    ("They span three thousand years and more. The standing stones belong to the Bronze Age, about 2300–800 BC; the cross-carved stone and the stonework of the well are medieval, from the centuries when pilgrims came by road and sea to the shrine of Dewi. Between them they tell the story of the peninsula from its early farmers to its saint.[[cite:" + _TM + "," + _TC + "," + _MD + "," + _PD + "]]",
     "Maent yn rhychwantu tair mil o flynyddoedd a mwy. Perthyn y meini hirion i’r Oes Efydd, tua 2300–800 CC; o’r oesoedd canol y daw’r maen â’r groes a gwaith cerrig y ffynnon, o’r canrifoedd pan ddeuai pererinion ar hyd y ffyrdd ac ar draws y môr at greirfa Dewi. Rhyngddynt maent yn adrodd hanes y penrhyn o’i ffermwyr cynnar hyd at ei sant.[[cite:" + _TM + "," + _TC + "," + _MD + "," + _PD + "]]"),
    ("|| Kind | Bronze Age standing stones, a medieval cross-carved stone and a holy well[[cite:" + _ALL + "]]",
     "|| Math | Meini hirion o’r Oes Efydd, maen â chroes o’r oesoedd canol a ffynnon sanctaidd[[cite:" + _ALL + "]]"),
    ("|| Monuments | Tre-Maen Hir Standing Stones, Brawdy (PE130); Standing Stone North-West of Trecenny Farm, St Davids (PE414); Mesur-y-Dorth Cross-Incised Stone, Llanrhian (PE047); Well South of Rhos-y-Cribed, St Davids: Pistyll Dewi (PE571)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Tre-maen-hir, Breudeth (PE130); Maen Hir i’r Gogledd-orllewin o Fferm Trecenny, Tyddewi (PE414); Maen Croes Mesur y Dorth, Llanrhian (PE047); Ffynnon i’r De o Ros-y-Cribed, Tyddewi: Pistyll Dewi (PE571)[[cite:" + _ALL + "]]"),
    ("|| Where | Dewisland (Pebidiog), the St Davids peninsula, Pembrokeshire[[cite:" + _ALL + "]]",
     "|| Ble | Pebidiog, penrhyn Tyddewi, Sir Benfro[[cite:" + _ALL + "]]"),
    ("|| Date | Standing stones Bronze Age, about 2300–800 BC; cross-carved stone and well probably medieval (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Meini hirion o’r Oes Efydd, tua 2300–800 CC; maen croes a ffynnon o’r oesoedd canol yn ôl pob tebyg (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | The south-east stone at Tre-maen-hir, 2.7 m high (Cadw)[[cite:" + _TM + "]]",
     "|| Talaf | Maen de-ddwyreiniol Tre-maen-hir, 2.7 m o uchder (Cadw)[[cite:" + _TM + "]]"),
    ("|| Other names | Stones at Tre maenhir; Trecenny Stone; Capel y Pistill and Well; Ffynnon Dewi (1925)[[cite:" + _ITM + "," + _ITC + "," + _IPD + "," + _PD + "]]",
     "|| Enwau eraill | Stones at Tre maenhir; Trecenny Stone; Capel y Pistill and Well; Ffynnon Dewi (1925)[[cite:" + _ITM + "," + _ITC + "," + _IPD + "," + _PD + "]]"),

    ("## Where Are These Monuments?",
     "## Ble Mae’r Henebion Hyn?"),
    ("The four lie spread across the peninsula. Tre-maen-hir lies inland from Solva; Mesur y Dorth, the easternmost, stands 2.8 miles to its north-north-east, by the road to Fishguard; Trecenny lies 3.8 miles west of Tre-maen-hir, 0.9 miles from the city of St Davids; and Pistyll Dewi is furthest west, 1.1 miles south-west of the city and 1.9 miles beyond Trecenny, above the creek of Porth Clais.[[cite:" + _ALL + "]]",
     "Mae’r pedair wedi’u gwasgaru ar draws y penrhyn. Mae Tre-maen-hir yn y tir y tu ôl i Solfach; saif Mesur y Dorth, y fwyaf dwyreiniol, 2.8 milltir i’r gogledd-gogledd-ddwyrain ohono, wrth y ffordd i Abergwaun; mae Trecenny 3.8 milltir i’r gorllewin o Dre-maen-hir, 0.9 milltir o ddinas Tyddewi; a Phistyll Dewi sydd bellaf i’r gorllewin, 1.1 milltir i’r de-orllewin o’r ddinas ac 1.9 milltir y tu hwnt i Drecenny, uwchben cilfach Porth Clais.[[cite:" + _ALL + "]]"),
    ("This was the hundred of Dewisland, the old cantref of Pebidiog, and every one of its parishes looked to the cathedral. Samuel Lewis, in 1834, found Brawdy ‘7 miles (E.) from St. David’s’, with a church ‘dedicated to St. David’; Whitchurch, on ‘the coast of St. Bride’s bay’ and taking in the little port of Solva, also had its church ‘dedicated to St. David’; and the tithes of Llanreithan belonged to the cathedral’s Subchanter and Minor Chapter.[[cite:" + _LBR + "," + _LWH + "," + _LLR + "]]",
     "Hwn oedd hwndrwd Dewisland, hen gantref Pebidiog, ac edrychai pob un o’i blwyfi at yr eglwys gadeiriol. Cafodd Samuel Lewis, yn 1834, Freudeth ‘7 miles (E.) from St. David’s’, ag eglwys ‘dedicated to St. David’; roedd eglwys Whitchurch hefyd, ar ‘the coast of St. Bride’s bay’ ac yn cynnwys porthladd bach Solfach, wedi’i ‘dedicated to St. David’; ac roedd degwm Llanrheithan yn eiddo i Is-gantor a Mân Gabidwl yr eglwys gadeiriol.[[cite:" + _LBR + "," + _LWH + "," + _LLR + "]]"),
    ("The same farms hold the tombs of the first farmers, which have their own page. Lecha lies 1.1 miles west-north-west of Tre-maen-hir, White House 1.3 miles north, Tre-ffynnon 2.2 miles north-east and the chambers of St Elvis 1.8 miles south-south-west; Carreg Samson stands 2.0 miles north-north-east of Mesur y Dorth, and Coetan Arthur on St Davids Head 2.9 miles west-north-west of Trecenny.[[cite:" + _TM + "," + _MD + "," + _TC + "]]",
     "Yn yr un ffermydd mae beddau’r ffermwyr cyntaf, sydd â’u tudalen eu hunain. Mae Lecha 1.1 milltir i’r gorllewin-gogledd-orllewin o Dre-maen-hir, White House 1.3 milltir i’r gogledd, Tre-ffynnon 2.2 milltir i’r gogledd-ddwyrain a siambrau Llaneilfyw 1.8 milltir i’r de-de-orllewin; saif Carreg Samson 2.0 milltir i’r gogledd-gogledd-ddwyrain o Fesur y Dorth, a Choetan Arthur ar Benmaen Dewi 2.9 milltir i’r gorllewin-gogledd-orllewin o Drecenny.[[cite:" + _TM + "," + _MD + "," + _TC + "]]"),

    ("## What Does Tre-maen-hir Mean?",
     "## Beth Yw Ystyr Tre-maen-hir?"),
    ("The farm carries its stones in its name. Tref is a homestead or settlement, very common as the first part of farm names, and maen hir, the long stone, is the Cymraeg (Welsh) for a standing stone; Camden’s Britannia of 1695 already printed the plural ‘Meineu hirion’. Tre-maen-hir is the farm of the long stone.[[cite:" + _GTR + "," + _GMA + "]]",
     "Mae’r fferm yn cario’i meini yn ei henw. Cartref neu anheddiad yw tref, yn gyffredin iawn yn rhan gyntaf enwau ffermydd, a maen hir yw’r gair Cymraeg am garreg ar ei sefyll; argraffodd Britannia Camden yn 1695 y lluosog ‘Meineu hirion’ eisoes. Tre-maen-hir yw fferm y maen hir.[[cite:" + _GTR + "," + _GMA + "]]"),
    ("The family who farmed there kept another story of the name. John Gibbon, ‘who was born here, and occupied the farm for over 60 years’, told the Pembrokeshire Survey that ‘it was a tradition in his family that before the fields were enclosd the farm was a sheep-walk, and that the “rounding-up” was at three meini hirion—hence the name Tre maenhir or Tri maen hir.’ The Royal Commission settled the spelling: ‘There can be no doubt that the former is the correct form of the farm name.’[[cite:" + _ITM + "]]",
     "Cadwai’r teulu a ffermiai yno hanes arall am yr enw. Dywedodd John Gibbon, ‘who was born here, and occupied the farm for over 60 years’, wrth Arolwg Sir Benfro ‘it was a tradition in his family that before the fields were enclosd the farm was a sheep-walk, and that the “rounding-up” was at three meini hirion—hence the name Tre maenhir or Tri maen hir.’ Setlodd y Comisiwn Brenhinol y sillafiad: ‘There can be no doubt that the former is the correct form of the farm name.’[[cite:" + _ITM + "]]"),

    ("## The Two Stones of Tre-maen-hir",
     "## Dau Faen Tre-maen-hir"),
    ("Cadw records two stones. The north-western stands in open ground, 2.3 metres high and 0.6 metres square at its base, tapering to a point. The second, about 100 metres to the south-east in a hedge bank, is the more massive: 2.7 metres high, 2 metres wide and 1.7 metres deep. Cadw dates them to the Bronze Age.[[cite:" + _TM + "]]",
     "Mae Cadw yn cofnodi dau faen. Saif yr un gogledd-orllewinol ar dir agored, 2.3 metr o uchder a 0.6 metr wrth 0.6 metr yn ei fôn, yn meinhau i bwynt. Yr ail, tua 100 metr i’r de-ddwyrain mewn clawdd, yw’r mwyaf swmpus: 2.7 metr o uchder, 2 fetr o led ac 1.7 metr o ddyfnder. Mae Cadw yn eu dyddio i’r Oes Efydd.[[cite:" + _TM + "]]"),
    ("The Royal Commission came on 20 April 1921. It listed the stones under the old parish of Whitchurch and wrote: ‘On the farm of Tre maenhir are two standing stones; one erect in the hedge of the farm-yard, the other recumbent on the further side of the road. Both are rude monoliths from 7 feet to 8 feet high.’ One of them bore the initials J. G., those of John Gibbon.[[cite:" + _ITM + "]]",
     "Daeth y Comisiwn Brenhinol ar 20 Ebrill 1921. Rhestrodd y meini dan hen blwyf Whitchurch ac ysgrifennu: ‘On the farm of Tre maenhir are two standing stones; one erect in the hedge of the farm-yard, the other recumbent on the further side of the road. Both are rude monoliths from 7 feet to 8 feet high.’ Roedd y llythrennau J. G. ar un ohonynt, sef rhai John Gibbon.[[cite:" + _ITM + "]]"),
    ("The Commission’s map reference for the stones matches Cadw’s record of PE130, so the two accounts describe the same pair: in 1921 one lay on the far side of the road, and Cadw now records both as standing stones, one in the open and one in a hedge bank.[[cite:" + _ITM + "," + _TM + "]]",
     "Mae cyfeirnod map y Comisiwn i’r meini yn cyfateb i gofnod Cadw o PE130, felly mae’r ddau hanes yn disgrifio’r un pâr: yn 1921 gorweddai un yr ochr draw i’r ffordd, ac mae Cadw bellach yn cofnodi’r ddau fel meini hirion, un yn yr agored ac un mewn clawdd.[[cite:" + _ITM + "," + _TM + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("People were at work on this ground long before the stones went up. On Tre maenhir common, about the year 1883, the geologist Dr Henry Hicks, President of the Geological Society, found what the Royal Commission called ‘evidences of a factory of neolithic implements’. Four stone axes from the site went to Tenby Museum: two of the fine-grained ash of the district, one finely worked and polished, one of gabbro and one of chert.[[cite:" + _IWH + "]]",
     "Roedd pobl wrth eu gwaith ar y tir hwn ymhell cyn codi’r meini. Ar gomin Tre maenhir, tua’r flwyddyn 1883, cafodd y daearegwr Dr Henry Hicks, Llywydd y Gymdeithas Ddaearegol, yr hyn a alwodd y Comisiwn Brenhinol yn ‘evidences of a factory of neolithic implements’. Aeth pedair bwyell garreg o’r safle i Amgueddfa Dinbych-y-pysgod: dwy o ludw mân y fro, un ohonynt wedi’i gweithio a’i llyfnu’n gain, un o gabro ac un o gert.[[cite:" + _IWH + "]]"),
    ("Those axes belong to the age of the tomb-builders, whose chambers at Lecha, White House and Tre-ffynnon lie within a few miles. The standing stones came after them. Cadw dates them to the Bronze Age, about 2300–800 BC. They were raised by the farming people of the peninsula who followed the first farmers on the same land.[[cite:" + _IWH + "," + _TM + "," + _TC + "]]",
     "Perthyn y bwyeill hynny i oes adeiladwyr y beddau, y mae eu siambrau yn Lecha, White House a Thre-ffynnon o fewn ychydig filltiroedd. Ar eu hôl hwy y daeth y meini hirion. Mae Cadw yn eu dyddio i’r Oes Efydd, tua 2300–800 CC. Fe’u codwyd gan bobl amaethyddol y penrhyn a ddilynodd y ffermwyr cyntaf ar yr un tir.[[cite:" + _IWH + "," + _TM + "," + _TC + "]]"),
    ("Tre-maen-hir was not alone in its parish. The Royal Commission measured ‘a fine monolith’ 7 feet high at Llanungar Fawr, leaning slightly eastward, in a field called Parc garreg, and on Parc y garreg south of Tre Cadwgan ‘an erect stone, about 4½ feet above the level of the soil, and bluntly pointed’. Its list of field names from the tithe schedule has a Parc y groes, the field of the cross, and a Parc carreg, the stone field, close to Tre maenhir.[[cite:" + _ITM + "," + _IWH + "]]",
     "Nid oedd Tre-maen-hir ar ei ben ei hun yn ei blwyf. Mesurodd y Comisiwn Brenhinol ‘a fine monolith’ 7 troedfedd o uchder yn Llanungar Fawr, yn gwyro ychydig tua’r dwyrain, mewn cae o’r enw Parc garreg, ac ar Barc y garreg i’r de o Dre Cadwgan ‘an erect stone, about 4½ feet above the level of the soil, and bluntly pointed’. Mae ei restr o enwau caeau o’r rhestr degwm yn cynnwys Parc y groes a Parc carreg yn agos at Dre maenhir.[[cite:" + _ITM + "," + _IWH + "]]"),

    ("## Maen Dewi and Ffynnon Dewi of Whitchurch",
     "## Maen Dewi a Ffynnon Dewi Whitchurch"),
    ("The parish of Tre-maen-hir kept its own stone and its own well of Dewi. In front of the churchyard gate of Whitchurch, on the edge of an open common, the Royal Commission found an upright stone 22 inches high and 19 inches broad, ‘said with much probability to be the stump of a cross, or part of a calvary. The stone is known as Maen Dewi—St. David’s stone. It is stated that in former times all bodies were carried round this stone before entering the church.’[[cite:" + _IWH + "]]",
     "Cadwai plwyf Tre-maen-hir ei faen a’i ffynnon ei hun i Ddewi. O flaen porth mynwent Whitchurch, ar ymyl comin agored, cafodd y Comisiwn Brenhinol faen ar ei sefyll 22 modfedd o uchder a 19 modfedd o led, ‘said with much probability to be the stump of a cross, or part of a calvary. The stone is known as Maen Dewi—St. David’s stone. It is stated that in former times all bodies were carried round this stone before entering the church.’[[cite:" + _IWH + "]]"),
    ("Over two miles east of the church was Ffynnon Dewi: ‘It is still known as St. David’s Well, and its water is remembered as having been held in high repute for curative purposes.’ By the Commission’s own map reference it lies 0.8 miles south-east of the stones of Tre-maen-hir.[[cite:" + _IWH + "," + _TM + "]] Ffynnon is a spring or well; the name is plain Cymraeg, Dewi’s well.[[cite:" + _GFF + "]]",
     "Dros ddwy filltir i’r dwyrain o’r eglwys roedd Ffynnon Dewi: ‘It is still known as St. David’s Well, and its water is remembered as having been held in high repute for curative purposes.’ Yn ôl cyfeirnod map y Comisiwn ei hun mae 0.8 milltir i’r de-ddwyrain o feini Tre-maen-hir.[[cite:" + _IWH + "," + _TM + "]] Tarddell neu bydew yw ffynnon; Cymraeg plaen yw’r enw, ffynnon Dewi.[[cite:" + _GFF + "]]"),

    ("## The Trecenny Stone",
     "## Maen Trecenny"),
    ("West of Tre-maen-hir, on the edge of the city of St Davids, stands the Trecenny stone. Cadw records it as 2 metres high and 1 metre by 0.6 metres at the base, diamond-shaped in plan and tapering slightly to a flat-headed top, and dates it probably to the Bronze Age.[[cite:" + _TC + "]]",
     "I’r gorllewin o Dre-maen-hir, ar gyrion dinas Tyddewi, saif maen Trecenny. Mae Cadw yn ei gofnodi’n 2 fetr o uchder ac 1 metr wrth 0.6 metr wrth ei fôn, siâp diemwnt ar gynllun ac yn meinhau ychydig at frig gwastad, ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _TC + "]]"),
    ("The Royal Commission saw it on 27 September 1921: ‘About 100 yards north-east of Trecenny farm-house is a massive erect stone with square head, standing 90 inches above ground. Tradition is silent respecting it.’ Cadw names it from the north-west of the farm; each record gives its own bearing, and the Commission’s map reference matches Cadw’s.[[cite:" + _ITC + "," + _TC + "]]",
     "Gwelodd y Comisiwn Brenhinol ef ar 27 Medi 1921: ‘About 100 yards north-east of Trecenny farm-house is a massive erect stone with square head, standing 90 inches above ground. Tradition is silent respecting it.’ Mae Cadw yn ei enwi o’r gogledd-orllewin i’r fferm; mae pob cofnod yn rhoi ei gyfeiriad ei hun, ac mae cyfeirnod map y Comisiwn yn cyfateb i un Cadw.[[cite:" + _ITC + "," + _TC + "]]"),
    ("The stone keeps no story of its own, but the farm name was read for one. The Pembrokeshire Archaeological Survey linked Trecenny with Ceneu, son of Cywin ap Ceredig, and the Royal Commission wrote that ‘Trecenny may have been the tribal patrimony of a Ceneu ab Cywin’: the tref of Ceneu.[[cite:" + _ITC + "," + _GTR + "]]",
     "Nid yw’r maen yn cadw hanes ei hun, ond darllenwyd un yn enw’r fferm. Cysylltodd Arolwg Archaeolegol Sir Benfro Drecenny â Ceneu, mab Cywin ap Ceredig, ac ysgrifennodd y Comisiwn Brenhinol ‘Trecenny may have been the tribal patrimony of a Ceneu ab Cywin’: tref Ceneu.[[cite:" + _ITC + "," + _GTR + "]]"),

    ("## Mesur y Dorth: The Measure of the Loaf",
     "## Mesur y Dorth"),
    ("On the road from Fishguard to St Davids, built into the boundary wall of a house, is a stone carved with a cross. Cadw describes a wheel-headed cross on an oblong stone about 0.9 metres high and 0.5 metres wide, probably medieval.[[cite:" + _MD + "]] The Royal Commission, on 7 July 1920, found it ‘about 50 yards north-east of the farm-house of Mesur y Dorth’: ‘a stone bearing an equal-armed incised cross within a circle, and having the lower limb continued 6 inches below the circle. The cross is formed of two grooved lines with a space of 2 inches between them. The circle, which is irregularly drawn, is of only one line.’[[cite:" + _IMD + "]]",
     "Ar y ffordd o Abergwaun i Dyddewi, wedi’i adeiladu i mewn i wal derfyn tŷ, mae maen â chroes wedi’i cherfio arno. Mae Cadw yn disgrifio croes ben-olwyn ar faen hirsgwar tua 0.9 metr o uchder a 0.5 metr o led, o’r oesoedd canol yn ôl pob tebyg.[[cite:" + _MD + "]] Cafodd y Comisiwn Brenhinol ef, ar 7 Gorffennaf 1920, ‘about 50 yards north-east of the farm-house of Mesur y Dorth’: ‘a stone bearing an equal-armed incised cross within a circle, and having the lower limb continued 6 inches below the circle. The cross is formed of two grooved lines with a space of 2 inches between them. The circle, which is irregularly drawn, is of only one line.’[[cite:" + _IMD + "]]"),
    ("!! mon-mesur-y-dorth", "!! mon-mesur-y-dorth"),
    ("The name means the measure of the loaf: mesur, a measure or standard, and torth, a loaf, a word the Cymry have used since at least the ninth century.[[cite:" + _GME + "," + _GTO + "," + _FMD + "]] Archdeacon Payne of St Davids recorded the reason, and the Royal Commission printed it: ‘in a time of peculiar scarcity, an order was issued by the bishop as lord of the manor for fixing the assize of bread, when it was determined that the dimensions of the loaf should equal those of the circle upon this stone.’[[cite:" + _IMD + "]]",
     "Ystyr yr enw yw mesur y dorth: mesur, safon fesur, a torth, gair a ddefnyddiodd y Cymry ers y nawfed ganrif o leiaf.[[cite:" + _GME + "," + _GTO + "," + _FMD + "]] Cofnododd Archddiacon Payne o Dyddewi y rheswm, ac argraffodd y Comisiwn Brenhinol ef: ‘in a time of peculiar scarcity, an order was issued by the bishop as lord of the manor for fixing the assize of bread, when it was determined that the dimensions of the loaf should equal those of the circle upon this stone.’[[cite:" + _IMD + "]]"),
    ("So the bishop of St Davids, as lord of the manor, kept the bread of his people honest in a hungry year by the ring on a roadside stone. The farm took its name from the stone, not the other way round: the Commission called Mesur y dorth ‘clearly a comparatively modern name derived from close propinquity to the cross-marked stone’.[[cite:" + _IMD + "]]",
     "Felly cadwodd esgob Tyddewi, fel arglwydd y faenor, fara ei bobl yn onest mewn blwyddyn newynog wrth y cylch ar faen ar ymyl y ffordd. O’r maen y cafodd y fferm ei henw, nid fel arall: galwodd y Comisiwn Mesur y dorth yn ‘clearly a comparatively modern name derived from close propinquity to the cross-marked stone’.[[cite:" + _IMD + "]]"),
    ("Richard Fenton, in 1811, saw the stone as one of a chain along the pilgrims’ roads. His road joined ‘the main road leading from Fishguard to St. David’s, at a place called Mesur y Dorth, the measure of the loaf, from a stone having a circular line sculptured on it, with a cross, one of the many that, at intervals, are remembered marking the different roads leading to St. David’s, the encouraging directory of the pilgrims frequenting it.’[[cite:" + _FMD + "]]",
     "Gwelodd Richard Fenton, yn 1811, y maen fel un o gadwyn ar hyd ffyrdd y pererinion. Ymunodd ei ffordd â ‘the main road leading from Fishguard to St. David’s, at a place called Mesur y Dorth, the measure of the loaf, from a stone having a circular line sculptured on it, with a cross, one of the many that, at intervals, are remembered marking the different roads leading to St. David’s, the encouraging directory of the pilgrims frequenting it.’[[cite:" + _FMD + "]]"),
    ("A mile to the west lies the hamlet of Groes goch, the red cross, in Llanrhian. Jones and Freeman, the historians of St Davids, wrote in 1856 that it ‘derives its name from it, unless it marks the site of another similar object’: either way, a cross on the road to Dewi.[[cite:" + _IMD + "]]",
     "Filltir i’r gorllewin mae pentrefan Groes goch, yn Llanrhian. Ysgrifennodd Jones a Freeman, haneswyr Tyddewi, yn 1856 ei fod yn ‘derives its name from it, unless it marks the site of another similar object’: y naill ffordd neu’r llall, croes ar y ffordd at Ddewi.[[cite:" + _IMD + "]]"),

    ("## The Fathom of Dewi",
     "## Gwrhyd Dewi"),
    ("The loaf was not the only measure kept in Dewi’s name. About 1¾ miles north-east of the city, beside the lower Fishguard road, stood Capel y Gwrhyd, the chapel of the fathom. The Royal Commission quoted the Historical Society of West Wales: it was ‘so called according to Browne Willis, because people used to show St. David’s fathom (i.e., the length of St. David’s expanded arms, about 3½ yards long) on an arch of the chapel’. By 1921 nothing of it could be traced in its field, Parc yr Eglwys.[[cite:" + _IPD + "]]",
     "Nid y dorth oedd yr unig fesur a gadwyd yn enw Dewi. Tua 1¾ milltir i’r gogledd-ddwyrain o’r ddinas, wrth y ffordd isaf i Abergwaun, safai Capel y Gwrhyd. Dyfynnodd y Comisiwn Brenhinol Gymdeithas Hanes Gorllewin Cymru: fe’i galwyd felly ‘according to Browne Willis, because people used to show St. David’s fathom (i.e., the length of St. David’s expanded arms, about 3½ yards long) on an arch of the chapel’. Erbyn 1921 ni ellid olrhain dim ohono yn ei gae, Parc yr Eglwys.[[cite:" + _IPD + "]]"),
    ("Capel y Gwrhyd was one of a ring of small chapels round the city. George Owen of Henllys, who died in 1613, wrote that ‘there were formerly several chapels about St. Davids which all belong’d to the mother church, dedicated to several saints, and were commodiously seated to draw the devotions of pilgrims’, and Browne Willis copied his words in 1716. Among them were St Non’s chapel, St Justinian’s, Capel Patrick, Capel y Gwrhyd and Capel y Pistyll, the chapel of the well.[[cite:" + _ICH + "]]",
     "Roedd Capel y Gwrhyd yn un o gylch o gapeli bach o amgylch y ddinas. Ysgrifennodd George Owen o Henllys, a fu farw yn 1613, ‘there were formerly several chapels about St. Davids which all belong’d to the mother church, dedicated to several saints, and were commodiously seated to draw the devotions of pilgrims’, a chopïodd Browne Willis ei eiriau yn 1716. Yn eu plith roedd capel Non, capel Stinan, Capel Padrig, Capel y Gwrhyd a Chapel y Pistyll, capel y ffynnon.[[cite:" + _ICH + "]]"),

    ("## Pistyll Dewi: The Well of the Baptism",
     "## Pistyll Dewi: Ffynnon y Bedydd"),
    ("Pistyll Dewi lies south of Rhos-y-Cribed, above the head of the creek of Porth Clais, 0.7 miles west of St Non’s Chapel. Cadw records a stone-built, squared wellhead about 1.5 metres across, covering a spring; the water runs away to the south-east along a stone-lined channel. The structure has been cut down, and was once covered by slabs or a vault, and Cadw judges it likely to be medieval.[[cite:" + _PD + "]]",
     "Mae Pistyll Dewi i’r de o Ros-y-Cribed, uwchben pen cilfach Porth Clais, 0.7 milltir i’r gorllewin o Gapel Non. Mae Cadw yn cofnodi pen ffynnon sgwâr o gerrig, tua 1.5 metr ar draws, dros darddell; mae’r dŵr yn rhedeg i ffwrdd i’r de-ddwyrain ar hyd sianel â leinin o gerrig. Mae’r adeiladwaith wedi’i dorri’n fyr, ac fe’i gorchuddid gynt gan slabiau neu gromen, a barn Cadw yw ei fod yn debygol o fod o’r oesoedd canol.[[cite:" + _PD + "]]"),
    ("Pistyll is a spring, a spout or a small fall of water under which a vessel can be set and filled.[[cite:" + _GPI + "]] The well gave its name to its chapel. Browne Willis wrote of ‘Capel y Pistyll, which has its name from a spring that runs under it, into a cistern at the east end, under the pinion’, the gable end, and Cadw notes accounts that the water ran under the chapel’s altar.[[cite:" + _IPD + "," + _PD + "]]",
     "Ffynnon, pig neu ddisgyniad bychan o ddŵr y gellir gosod llestr dano i’w lenwi yw pistyll.[[cite:" + _GPI + "]] Rhoddodd y ffynnon ei henw i’w chapel. Ysgrifennodd Browne Willis am ‘Capel y Pistyll, which has its name from a spring that runs under it, into a cistern at the east end, under the pinion’, sef y talcen, ac mae Cadw yn nodi hanesion fod y dŵr yn rhedeg dan allor y capel.[[cite:" + _IPD + "," + _PD + "]]"),
    ("The Royal Commission came on 19 September 1921. Of the chapel ‘nothing remains above the soil’; the well lay ‘about one mile south-west of the cathedral, at the head of Porth Clais creek. The spring is protected by a well-head of masonry and hidden beneath a dense growth of brambles.’ Its map reference matches Cadw’s record of the well, and Cadw records the chapel as still hidden in undergrowth today.[[cite:" + _IPD + "," + _PD + "]]",
     "Daeth y Comisiwn Brenhinol ar 19 Medi 1921. O’r capel ‘nothing remains above the soil’; roedd y ffynnon ‘about one mile south-west of the cathedral, at the head of Porth Clais creek. The spring is protected by a well-head of masonry and hidden beneath a dense growth of brambles.’ Mae ei gyfeirnod map yn cyfateb i gofnod Cadw o’r ffynnon, ac mae Cadw yn cofnodi’r capel yn dal o’r golwg mewn prysgwydd heddiw.[[cite:" + _IPD + "," + _PD + "]]"),

    ("## How Was Dewi Baptised?",
     "## Sut y Bedyddiwyd Dewi?"),
    ("Rhygyfarch of Llanbadarn wrote the Life of Dewi about 1090, and it tells the baptism plainly. In A. W. Wade-Evans’s translation: ‘when he was baptized by Aelvyw, bishop of the people of Mynyw (or of the people of Munster), a fountain of clearest water, bursting forth, suddenly appeared in that place for the administration of baptism, which had never been seen before. Moreover, it cured the eyes of a blind monk, who held him while he was baptized’.[[cite:" + _WE + "]]",
     "Ysgrifennodd Rhygyfarch o Lanbadarn Fuchedd Dewi tua 1090, ac mae’n adrodd y bedydd yn blaen. Yng nghyfieithiad A. W. Wade-Evans: ‘when he was baptized by Aelvyw, bishop of the people of Mynyw (or of the people of Munster), a fountain of clearest water, bursting forth, suddenly appeared in that place for the administration of baptism, which had never been seen before. Moreover, it cured the eyes of a blind monk, who held him while he was baptized’.[[cite:" + _WE + "]]"),
    ("The blind man, the Life goes on, took the water in which the child had been thrice dipped ‘and sprinkled his own face with it three times, and, sooner than said, he joyfully received the sight of his eyes and the full completion of his countenance. And all who were present glorified the Lord and holy David on that day.’[[cite:" + _WE + "]]",
     "Cymerodd y dyn dall, medd y Fuchedd, y dŵr y trochwyd y plentyn deirgwaith ynddo ‘and sprinkled his own face with it three times, and, sooner than said, he joyfully received the sight of his eyes and the full completion of his countenance. And all who were present glorified the Lord and holy David on that day.’[[cite:" + _WE + "]]"),
    ("Gerald of Wales, retelling the Life, set the baptism at Porth Clais, and the Latin Life that the Royal Commission quoted says the same: the spring burst forth for the baptism and could still be seen in its day ‘in loco qui Porthcleis appellatur’, in the place called Porth Clais.[[cite:" + _WE + "," + _IPD + "]] Fenton, in 1811, gave the blind man a name: ‘one Movi, then blind, who immersed the child, by the splashing of the holy water, was restored to sight.’ Cadw calls him Dewi’s blind godfather.[[cite:" + _FBA + "," + _PD + "]]",
     "Gosododd Gerallt Gymro, wrth ailadrodd y Fuchedd, y bedydd ym Mhorth Clais, ac mae’r Fuchedd Ladin a ddyfynnodd y Comisiwn Brenhinol yn dweud yr un peth: torrodd y darddell allan ar gyfer y bedydd ac roedd i’w gweld yn ei ddydd ef ‘in loco qui Porthcleis appellatur’, yn y lle a elwir Porth Clais.[[cite:" + _WE + "," + _IPD + "]] Rhoddodd Fenton, yn 1811, enw i’r dyn dall: ‘one Movi, then blind, who immersed the child, by the splashing of the holy water, was restored to sight.’ Mae Cadw yn ei alw’n dad bedydd dall Dewi.[[cite:" + _FBA + "," + _PD + "]]"),
    ("The bishop who baptised Dewi was Ailbe, in Cymraeg Ailfyw or Elfyw, Aelvyw in Wade-Evans’s spelling, patron saint of Munster. The Welsh genealogies made him a son of Banhadlen, sister of St Non, and so a cousin of Dewi; his Irish Life says ‘it was he who baptised and fostered him’, and his church in Wales is St Elvis, Llaneilfyw, by the coast east of Solva.[[cite:" + _WE + "," + _LBS + "]] Through him, Cadw notes, the well remembers the early church’s links across the sea with Ireland.[[cite:" + _PD + "]]",
     "Yr esgob a fedyddiodd Ddewi oedd Ailbe, yn Gymraeg Ailfyw neu Elfyw, Aelvyw yn sillafiad Wade-Evans, nawddsant Munster. Gwnâi’r achau Cymreig ef yn fab i Fanhadlen, chwaer Non, ac felly’n gefnder i Ddewi; dywed ei Fuchedd Wyddelig ‘it was he who baptised and fostered him’, a’i eglwys yng Nghymru yw Llaneilfyw, ger yr arfordir i’r dwyrain o Solfach.[[cite:" + _WE + "," + _LBS + "]] Drwyddo ef, medd Cadw, mae’r ffynnon yn cofio cysylltiadau’r eglwys gynnar dros y môr ag Iwerddon.[[cite:" + _PD + "]]"),
    ("So the well at the head of the creek of Porth Clais stands at the start of Dewi’s story, about a mile from the cathedral that grew from his monastery.[[cite:" + _PD + "," + _IPD + "]]",
     "Felly saif y ffynnon ym mhen cilfach Porth Clais ar ddechrau hanes Dewi, tua milltir o’r eglwys gadeiriol a dyfodd o’i fynachlog.[[cite:" + _PD + "," + _IPD + "]]"),

    ("## Stones, Crosses and a Well",
     "## Meini, Croesau a Ffynnon"),
    ("Across Dewisland the monuments follow one another through the ages. The farmers of the Bronze Age raised the long stones of Tre-maen-hir and Trecenny on land where the first farmers had shaped their axes and built their tombs. Centuries later the Cymry of Dewi’s land carved a ringed cross at Mesur y Dorth to guide pilgrims and to measure an honest loaf, showed Dewi’s fathom on a chapel arch, carried their dead round Maen Dewi, and walled the spring above Porth Clais where the Life of Dewi says the water burst forth at his baptism. The stones still stand, the cross is still in its wall, and the well still runs to the south-east in its stone channel, under the protection of Cadw. Together they make the far west of Wales what it has long been: the land of Dewi, read in its own stones.[[cite:" + _ALL + "," + _IMD + "," + _IPD + "," + _IWH + "," + _WE + "]]",
     "Ar draws Pebidiog mae’r henebion yn dilyn ei gilydd drwy’r oesoedd. Cododd ffermwyr yr Oes Efydd feini hirion Tre-maen-hir a Threcenny ar dir lle bu’r ffermwyr cyntaf yn llunio’u bwyeill ac yn codi’u beddau. Ganrifoedd yn ddiweddarach cerfiodd Cymry gwlad Dewi groes mewn cylch ym Mesur y Dorth i arwain pererinion ac i fesur torth onest, dangos gwrhyd Dewi ar fwa capel, cario’u meirw o amgylch Maen Dewi, a chodi muriau am y darddell uwchben Porth Clais lle mae Buchedd Dewi yn dweud i’r dŵr dorri allan adeg ei fedydd. Mae’r meini’n dal i sefyll, mae’r groes yn dal yn ei wal, ac mae’r ffynnon yn dal i redeg i’r de-ddwyrain yn ei sianel gerrig, dan warchodaeth Cadw. Gyda’i gilydd maent yn gwneud gorllewin pellaf Cymru yr hyn a fu ers amser maith: gwlad Dewi, wedi’i darllen yn ei meini ei hun.[[cite:" + _ALL + "," + _IMD + "," + _IPD + "," + _IWH + "," + _WE + "]]"),

    ("-> place-tombs-of-dewisland.html | Tombs of Dewisland: St Elvis, Lecha and Tregennis",
     "-> place-tombs-of-dewisland.html | Beddrodau Pebidiog: Llaneilfyw, Lecha a Thregennis"),
    ("-> place-cantref-pebidiog.html | The Cantref of Pebidiog",
     "-> place-cantref-pebidiog.html | Cantref Pebidiog"),
    ("-> person-dewi-sant.html | Dewi Sant, Saint David",
     "-> person-dewi-sant.html | Dewi Sant"),
    ("-> person-rhygyfarch.html | Rhygyfarch, Biographer of Dewi",
     "-> person-rhygyfarch.html | Rhygyfarch, Cofiannydd Dewi"),
    ("-> person-non.html | Non, Mother of Dewi",
     "-> person-non.html | Non, Mam Dewi"),
    ("-> town-st-davids.html | The City of St Davids",
     "-> town-st-davids.html | Dinas Tyddewi"),
    ("-> place-stnons.html | St Non’s Chapel",
     "-> place-stnons.html | Capel Non"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> place-coetan-arthur-st-davids-head.html | Coetan Arthur, St Davids Head",
     "-> place-coetan-arthur-st-davids-head.html | Coetan Arthur, Penmaen Dewi"),
    ("-> place-standing-stones-of-maenclochog.html | The Standing Stones of Maenclochog",
     "-> place-standing-stones-of-maenclochog.html | Meini Hirion Maenclochog"),
    ("-> place-stones-of-ramsey-skomer-pen-cnwc-and-rosepool.html | Standing Stones of Ramsey, Skomer, Pen Cnwc and Rosepool",
     "-> place-stones-of-ramsey-skomer-pen-cnwc-and-rosepool.html | Meini Hirion Ynys Dewi, Ynys Sgomer, Pen Cnwc a Rosepool"),
])

PLACES = [
    ("standing-stones-and-crosses-of-dewisland", "Standing Stones, Crosses and the Well of Dewisland", "Meini Hirion, Croesau a Ffynnon Pebidiog", "ancient", 51.89276, -5.15862,
     "Bronze Age", "stone", "",
     "Four monuments of the St Davids peninsula: the Bronze Age standing stones of Tre-maen-hir and Trecenny, the ringed cross of Mesur y Dorth that measured the loaf, and Pistyll Dewi, the well of Dewi’s baptism above Porth Clais.",
     "Pedair heneb ar benrhyn Tyddewi: meini hirion Tre-maen-hir a Threcenny o’r Oes Efydd, croes mewn cylch Mesur y Dorth a fesurai’r dorth, a Phistyll Dewi, ffynnon bedydd Dewi uwchben Porth Clais."),
]

PHOTOS = {
 "standing-stones-and-crosses-of-dewisland": ("Standing Stone at Tremaenhir - geograph.org.uk - 7152641.jpg", "One of the two standing stones of Tre-maen-hir in Dewisland", "Un o ddau faen hir Tre-maen-hir ym Mhebidiog", "Jeff Gogarty, CC BY-SA 2.0"),
}
