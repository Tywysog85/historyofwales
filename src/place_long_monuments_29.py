"""The fuller place pages, monuments of Wales, batch 15, part 29 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled Neolithic burial chambers in north Pembrokeshire,
between Wolfscastle and Puncheston: Garn Turne Burial Chamber, Wolfscastle (PE061), Parc-y-Llyn Burial Chamber,
Ambleston (PE133), and Colston Burial Chamber, Puncheston (PE025). Page id "garn-turne-and-the-tombs-of-wolfscastle",
pinned at Garn Turne.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night15.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given), the site's existing cite for the
2011-12 dig at Garn Turne (g40-ca-dolmen, Vicki Cummings and Colin Richards in Current Archaeology), and old printed
accounts read on archive.org: Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 333-340
(Ad Vicessimum and Castle Flemish, Little Newcastle, Carn Twrne with his footnote quoting George Owen's manuscript
on the bounds of the manor of Rinaston, St Dogwells, Castell Coning, Wolf's Castle); Samuel Lewis, A Topographical
Dictionary of Wales (1834), vol. 1, 'Dogwell's, St.'; the report of the Haverfordwest meeting of the Cambrian
Archaeological Association, Archaeologia Cambrensis, 5th series, vol. 15 (1898), p. 281; Glyn Daniel, 'The
"Dolmens" of Southern Britain', Antiquity, vol. 11, no. 42 (June 1937), pp. 194 and 198; Geiriadur Prifysgol Cymru
for terfyn, taran, parc and llyn (and the site's key m27-gpc-carn).
Care taken: Fenton's two readings of the name (Carn Terfynau, Carn Taranau) are given as his, in his words; George
Owen's bounds are given as Fenton quoted them from Owen's manuscript; Lewis's 'cromlech' in St Dogwells parish is not
named by him, so the page does not say which tomb he meant; Lewis's note of a
Glyndwr birth and burial tradition is left out (second check), as it clashes with the site's own Owain Glyndwr page. The 'oldest' claim in the site's
Current Archaeology note is not repeated. Cadw gives no height for the fallen stone south-east of Garn Turne, so none
is given. The Sealy and the Anghof are not said to be one river, as no source here says so. Distances from lat/lon
(Cadw records; Wolfscastle village 51.8727, -4.9679, estimated centre; Haverfordwest 51.8017, -4.9691; Fishguard
51.9938, -4.9763; Pentre Ifan 51.999, -4.770; Carreg Samson 51.960, -5.135; Carreg Coetan Arthur 52.019, -4.828;
Cerrig y Gof 52.01367, -4.86266; Garn Wen 52.0117, -4.9909): Garn Turne to Parc-y-Llyn 0.4 miles SSE; to Colston
0.6 miles NNE; Parc-y-Llyn to Colston 1.0 mile N; Wolfscastle 2.7 miles SSW of Garn Turne; Haverfordwest 7.4 miles
S; Fishguard 6.2 miles NNW; Pentre Ifan 9.6 miles NE; Carreg Samson 9.1 miles WNW; Carreg Coetan Arthur 9.1 miles NNE;
Cerrig y Gof 8.0 miles NNE; Garn Wen 7.6 miles NNW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m29-.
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
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
_GT = "m29-cadw-garnturne"
_PY = "m29-cadw-parcyllyn"
_CO = "m29-cadw-colston"
_ALL = _GT + "," + _PY + "," + _CO
_FC = "m29-fenton-carntwrne"
_FW = "m29-fenton-wolfscastle"
_FA = "m29-fenton-ambleston"
_LD = "m29-lewis-dogwells"
_AC = "m29-ac1898"
_DN = "m29-daniel1937"
_CR = "g40-ca-dolmen"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_GT] = src(
    "Cadw: PE061", "Cadw: PE061", "Garn Turne Burial Chamber, Wolfscastle, scheduled monument PE061", *_CADW,
    "Cadw’s description: a Neolithic (c. 4,400–2,900 BC) burial chamber with an enormous capstone, 4 m by 6 m and 1.2 m thick, supported on one side by a fallen side-stone and dry-stone walling. On the north side are the remains of a forecourt, with six stones still standing in a semicircle. A recumbent stone 1 m across at the base, about 17 m south-east of the chamber, was recorded as standing in 1981. The remains of a long cairn stretch south of the chamber, apparently enclosed by a kerb.",
    "Disgrifiad Cadw: siambr gladdu Neolithig (tua 4,400–2,900 CC) â maen capan anferth, 4 m wrth 6 m ac 1.2 m o drwch, wedi’i gynnal ar un ochr gan faen ochr sydd wedi syrthio a chan walio sych. Ar yr ochr ogleddol mae olion blaengwrt, a chwe maen yn dal i sefyll mewn hanner cylch. Cofnodwyd bod maen gorweddol, 1 m ar draws wrth ei fôn, tua 17 m i’r de-ddwyrain o’r siambr, yn sefyll yn 1981. Mae olion carnedd hir yn ymestyn i’r de o’r siambr, wedi’i hamgáu gan ymylfaen yn ôl pob golwg.",
    url=_AM + "129718-garn-turne-burial-chamber-wolfscastle")
CITES[_PY] = src(
    "Cadw: PE133", "Cadw: PE133", "Parc-y-Llyn Burial Chamber, Ambleston, scheduled monument PE133", *_CADW,
    "Cadw’s description: a burial chamber, probably Neolithic, in a field bank in improved arable land east of the meeting of the Afon Anghof and the Cleddau Wen (Western Cleddau). The visible monoliths of the chamber stand on a small truncated mound of stones, with many large stones in the hedge line. The chamber probably faced north-west; only its north-west end survives, the south-east end being only a slight stony spread in the field east of the hedge. The chamber is about 2.4 m north-west to south-east by about 2.2 m across, and up to 0.9 m high.",
    "Disgrifiad Cadw: siambr gladdu, Neolithig yn ôl pob tebyg, mewn clawdd cae mewn tir âr wedi’i wella i’r dwyrain o gymer Afon Anghof a’r Gleddau Wen. Saif meini gweladwy’r siambr ar dwmpath bach o gerrig sydd wedi’i dorri, a llawer o gerrig mawr yn llinell y clawdd. Mae’n debyg i’r siambr wynebu tua’r gogledd-orllewin; dim ond ei phen gogledd-orllewinol sydd wedi goroesi, a’r pen de-ddwyreiniol yn ddim ond gwasgariad caregog ysgafn yn y cae i’r dwyrain o’r clawdd. Mae’r siambr tua 2.4 m o’r gogledd-orllewin i’r de-ddwyrain wrth tua 2.2 m ar draws, a hyd at 0.9 m o uchder.",
    url=_AM + "130890-parc-y-llyn-burial-chamber-ambleston")
CITES[_CO] = src(
    "Cadw: PE025", "Cadw: PE025", "Colston Burial Chamber, Puncheston, scheduled monument PE025", *_CADW,
    "Cadw’s description: a Neolithic burial chamber forming part of a modern hedge bank. A large capstone 1.8 m long, 1.7 m wide and 1 m thick is supported on the north by two side-stones, both slumped but still upright; on the south it apparently rests on the ground, earthfast. The small chamber is about 0.5 m high and 1.5 m square in section. The raised ground round the chamber is natural to the north but at least enhanced by people to the south, forming a mound about 20 m across.",
    "Disgrifiad Cadw: siambr gladdu Neolithig sy’n rhan o glawdd terfyn modern. Mae maen capan mawr 1.8 m o hyd, 1.7 m o led ac 1 m o drwch wedi’i gynnal ar y gogledd gan ddau faen ochr, y ddau wedi suddo ond yn dal yn unionsyth; ar y de mae’n gorffwys ar y ddaear yn ôl pob golwg, yn sownd yn y tir. Mae’r siambr fach tua 0.5 m o uchder ac 1.5 m wrth 1.5 m mewn trawstoriad. Mae’r tir uchel o amgylch y siambr yn naturiol i’r gogledd ond wedi’i godi’n uwch o leiaf gan bobl i’r de, gan ffurfio twmpath tua 20 m ar draws.",
    url=_AM + "129055-colston-burial-chamber-puncheston")
CITES[_FC] = src(
    "Fenton, 1811, pp. 337–338", "Fenton, 1811, tt. 337–338",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 337–338",
    "Richard Fenton (Wellcome Collection copy on the Internet Archive)", "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)",
    "Above Little Newcastle Fenton climbs to the camp at Smurton, ‘the principal of all those that commanded or overlooked the vale through which the barrier river Sealy runs’, which ‘falls in with the Cleddau at Wolf’s Castle’. ‘Repassing the Sealy below Little New Castle I turn to the right, and enter a field covered with detached fragments of broken rock, called Carn Twrne, noted for being the boundary of the three hundreds of Dewisland, Cemaes, and Daugleddau, and therefore may be a corruption of Carn Terfynau, or the Rock of the Boundaries, unless I might hazard another etymology, and suppose it Carn Taranau, the Rock of the Thunders, as shivered by lightning into the forms they now wear. It appears to have been a great resort of the Druids, if to them are to be ascribed those monuments called cromlechs, for here occurs one, now dislodged from its supporters, of a dimension exceeding that at Pentre Evan, for it measured in length about sixteen feet and a half by thirteen and a half in breadth, and from four to five feet five inches mean thickness, and in circumference sixty-three feet eight inches. This immense incumbent stone and its three columnar props stood in a circle of upright stones, some of them yet standing.’ Near it were ‘traces of other inclosures’. His footnote quotes George Owen’s manuscript on the bounds of the manor of Renaston: ‘a landsker pitched with stones, leading towards Carn Twrne … a long standing stone, and close by it another broader, lying flat on the ground, on the way leading east from Carn Twrne, which flat stone is called the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship, viz. the Bishop of St. David’s for Dewisland, the lord of Cemaes, and the lord of Daugleddau.’",
    "Uwchben Casnewydd-bach mae Fenton yn dringo at y gaer yn Smurton, ‘the principal of all those that commanded or overlooked the vale through which the barrier river Sealy runs’, sy’n ‘falls in with the Cleddau at Wolf’s Castle’. ‘Repassing the Sealy below Little New Castle I turn to the right, and enter a field covered with detached fragments of broken rock, called Carn Twrne, noted for being the boundary of the three hundreds of Dewisland, Cemaes, and Daugleddau, and therefore may be a corruption of Carn Terfynau, or the Rock of the Boundaries, unless I might hazard another etymology, and suppose it Carn Taranau, the Rock of the Thunders, as shivered by lightning into the forms they now wear. It appears to have been a great resort of the Druids, if to them are to be ascribed those monuments called cromlechs, for here occurs one, now dislodged from its supporters, of a dimension exceeding that at Pentre Evan, for it measured in length about sixteen feet and a half by thirteen and a half in breadth, and from four to five feet five inches mean thickness, and in circumference sixty-three feet eight inches. This immense incumbent stone and its three columnar props stood in a circle of upright stones, some of them yet standing.’ Gerllaw roedd ‘traces of other inclosures’. Mae ei droednodyn yn dyfynnu llawysgrif George Owen ar derfynau maenor Renaston: ‘a landsker pitched with stones, leading towards Carn Twrne … a long standing stone, and close by it another broader, lying flat on the ground, on the way leading east from Carn Twrne, which flat stone is called the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship, viz. the Bishop of St. David’s for Dewisland, the lord of Cemaes, and the lord of Daugleddau.’",
    url=_IA + "b22013179")
CITES[_FW] = src(
    "Fenton, 1811, pp. 338–340", "Fenton, 1811, tt. 338–340",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 338–340",
    "Richard Fenton (Wellcome Collection copy on the Internet Archive)", "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)",
    "From Carn Twrne ‘the road takes me to the village of St. Dogwells, or, as in Welsh, it is called Llanty Dewi’. Across the river, at a mass of rock east of Sealyham, he found ‘a circular entrenchment, involving those rocks which had attracted my attention, called Castell Coning’, and in a ledge of the rocks ‘a maen sigyl, or rocking stone, of about three ton weight’. Then ‘I follow the ridge of the hill at the back of the woods that embosom it, and reach Wolf’s Castle, a small village, so denominated from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau, and the much-frequented ford over it, called in old writings (but why I never could learn) Gibbrick’s Ford.’",
    "O Garn Twrne ‘the road takes me to the village of St. Dogwells, or, as in Welsh, it is called Llanty Dewi’. Dros yr afon, wrth glwstwr o graig i’r dwyrain o Sealyham, cafodd ‘a circular entrenchment, involving those rocks which had attracted my attention, called Castell Coning’, ac mewn silff o’r creigiau ‘a maen sigyl, or rocking stone, of about three ton weight’. Yna ‘I follow the ridge of the hill at the back of the woods that embosom it, and reach Wolf’s Castle, a small village, so denominated from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau, and the much-frequented ford over it, called in old writings (but why I never could learn) Gibbrick’s Ford.’",
    url=_IA + "b22013179")
CITES[_FA] = src(
    "Fenton, 1811, pp. 333–336", "Fenton, 1811, tt. 333–336",
    "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), pp. 333–336",
    "Richard Fenton (Wellcome Collection copy on the Internet Archive)", "Richard Fenton (copi Casgliad Wellcome ar yr Internet Archive)",
    "Fenton follows the road to ‘the supposed Roman station of the Ad Vicessimum of Richard of Cirencester, lying about a mile to the north-east of the church of Ambleston’, ‘almost a perfect square, its sides measuring about two hundred and sixty feet each’; ‘The popular name of the spot the station occupies is Castle Flemish’. Then ‘turning northward, I cross the Sealy to Little New Castle’, where ‘was born’ Bartholomew Roberts, who in 1719 left England as second mate of the Princess and was killed in action on 10 February 1721–2.",
    "Mae Fenton yn dilyn y ffordd at ‘the supposed Roman station of the Ad Vicessimum of Richard of Cirencester, lying about a mile to the north-east of the church of Ambleston’, ‘almost a perfect square, its sides measuring about two hundred and sixty feet each’; ‘The popular name of the spot the station occupies is Castle Flemish’. Yna ‘turning northward, I cross the Sealy to Little New Castle’, lle ganwyd Bartholomew Roberts, a adawodd Loegr yn 1719 yn is-fêt ar y Princess ac a laddwyd mewn brwydr ar 10 Chwefror 1721–2.",
    url=_IA + "b22013179")
CITES[_LD] = src(
    "Lewis, 1834: St Dogwell’s", "Lewis, 1834: Llantydewi",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Dogwell’s, St. (St. Dogvael’s)’",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish in the hundred of Dewisland, 9 miles north of Haverfordwest on the road to Fishguard, with 514 inhabitants. Sealy Ham ‘is an elegant modernized mansion on the bank of a small stream, called the Sealy’. ‘Within the limits of the parish are, a cromlech, and other remains of antiquity, some of which, supposed to have been Druidical altars, are at present little more than an indiscriminate heap of stones’.",
    "Plwyf yng nghantref Pebidiog, 9 milltir i’r gogledd o Hwlffordd ar y ffordd i Abergwaun, gyda 514 o drigolion. Mae Sealy Ham ‘is an elegant modernized mansion on the bank of a small stream, called the Sealy’. ‘Within the limits of the parish are, a cromlech, and other remains of antiquity, some of which, supposed to have been Druidical altars, are at present little more than an indiscriminate heap of stones’.",
    url=_IA + "topographicaldic11lewi")
CITES[_AC] = src(
    "Archaeologia Cambrensis, 1898, p. 281", "Archaeologia Cambrensis, 1898, t. 281",
    "‘Haverfordwest Meeting.—Report’, Archaeologia Cambrensis, 5th series, vol. 15, no. 59 (July 1898), p. 281",
    "Cambrian Archaeological Association (" + _SCAN[0] + ")", "Cymdeithas Hynafiaethau Cymru (" + _SCAN[1] + ")",
    "‘Carn Turne.—Supposed to be a corruption of Carn Terfynau, the boundary of the three hundreds of Dewsland, Kemes, and Daugleddy. George Owen, describing this place says: “which flat stone is called the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship.”’",
    "‘Carn Turne.—Supposed to be a corruption of Carn Terfynau, the boundary of the three hundreds of Dewsland, Kemes, and Daugleddy. George Owen, describing this place says: “which flat stone is called the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship.”’",
    url=_IA + "sim_archaeologia-cambrensis_1898-07_15_59")
CITES[_DN] = src(
    "Daniel, Antiquity, 1937, pp. 194, 198", "Daniel, Antiquity, 1937, tt. 194, 198",
    "Glyn Daniel, ‘The “Dolmens” of Southern Britain’, Antiquity, vol. 11, no. 42 (June 1937), pp. 183–200, at pp. 194 and 198",
    "Glyn Daniel, Antiquity (" + _SCAN[0] + ")", "Glyn Daniel, Antiquity (" + _SCAN[1] + ")",
    "Of south-western Wales: ‘The site between Newport and Dinas in north Pembrokeshire, variously referred to as Cerrig y Gof and Cerrig Atgof, consists of a number of rectangular chambers arranged in a circle. Pentre Ifan and Carn Turne are almost certainly of this type’ (p. 194). ‘Many burial-chambers of the Zennor type preserve features which unambiguously connect them with more elaborate monuments in the British Isles. Thus Dyffryn, Zennor, and Trethevy have traces of segmentation, while Pentre Ifan and Carn Turne have orthostatically walled semi-circular forecourts’ (p. 198).",
    "Am dde-orllewin Cymru: ‘The site between Newport and Dinas in north Pembrokeshire, variously referred to as Cerrig y Gof and Cerrig Atgof, consists of a number of rectangular chambers arranged in a circle. Pentre Ifan and Carn Turne are almost certainly of this type’ (t. 194). ‘Many burial-chambers of the Zennor type preserve features which unambiguously connect them with more elaborate monuments in the British Isles. Thus Dyffryn, Zennor, and Trethevy have traces of segmentation, while Pentre Ifan and Carn Turne have orthostatically walled semi-circular forecourts’ (t. 198).",
    url=_IA + "antiquity_1937-06_11_42")
CITES["m29-gpc-terfyn"] = src(
    "GPC: terfyn", "GPC: terfyn", "Geiriadur Prifysgol Cymru, ‘terfyn’", *_GPC,
    "terfyn, masculine noun, plural terfynau, from Latin terminus: a line marking the limit of a district or territory, ‘boundary(-stone), border, frontier, bordering land, territory, place’.",
    "terfyn, enw gwrywaidd, lluosog terfynau, benthyg o’r Lladin terminus: ‘Llinell sy’n nodi ffin ardal, tiriogaeth, &c.’, ffin, goror, carreg derfyn, tir cyffiniol.",
    url=_GPCU + "99006", lang="cy")
CITES["m29-gpc-taran"] = src(
    "GPC: taran", "GPC: taran", "Geiriadur Prifysgol Cymru, ‘taran’ (1)", *_GPC,
    "taran, feminine noun, plural taranau: the loud deep noise that comes with lightning, ‘thunder, thunderclap, thunderbolt’.",
    "taran, enw benywaidd, lluosog taranau: ‘Sŵn mawr uchel neu sŵn trystiog dwfn a achosir gan ehangiad cyflym nwyon atmosfferig a dwymir yn sydyn gan fellt’.",
    url=_GPCU + "98234", lang="cy")
CITES["m29-gpc-parc"] = src(
    "GPC: parc", "GPC: parc", "Geiriadur Prifysgol Cymru, ‘parc’", *_GPC,
    "parc, masculine noun: open land, a large enclosed piece of land, ‘(public, town, national, game, &c.) park, field’.",
    "parc, enw gwrywaidd: tir agored, darn mawr amgaeedig o dir, cae, maes.",
    url=_GPCU + "81652", lang="cy")
CITES["m29-gpc-llyn"] = src(
    "GPC: llyn", "GPC: llyn", "Geiriadur Prifysgol Cymru, ‘llyn’ (1)", *_GPC,
    "llyn: a body of water surrounded by land, ‘lake, pool, pond, puddle, pool (in river, &c.), fishpond, moat’.",
    "llyn: ‘Cronfa helaeth o ddŵr a amgylchynir gan dir, pwll, corbwll’.",
    url=_GPCU + "72144", lang="cy")


# ---------- the page ----------
LONG["garn-turne-and-the-tombs-of-wolfscastle"] = _page([
    ("In the farmland of north Pembrokeshire, between Wolfscastle and Puncheston, three Neolithic burial chambers lie within a mile of one another. The greatest is Garn Turne, where a capstone six metres long and more than a metre thick lies beside the outcrop of rock it came from, among the stones of a forecourt and the remains of a long cairn. Less than half a mile to the south-south-east, the end of a chamber survives in a field bank at Parc-y-Llyn, above the meeting of the Afon Anghof and the Western Cleddau. A little over half a mile to the north-north-east, a squat capstone sits in a hedge bank at Colston. All three are protected by law as scheduled monuments.[[cite:" + _ALL + "]]",
     "Yn nhir amaeth gogledd Sir Benfro, rhwng Cas-blaidd a Chas-mael, mae tair siambr gladdu Neolithig o fewn milltir i’w gilydd. Y fwyaf yw Garn Turne, lle mae maen capan chwe metr o hyd a thros fetr o drwch yn gorwedd wrth ymyl y brigiad craig y daeth ohono, ymysg meini blaengwrt ac olion carnedd hir. Lai na hanner milltir i’r de-dde-ddwyrain, mae pen siambr wedi goroesi mewn clawdd cae ym Mharc-y-Llyn, uwchben cymer Afon Anghof a’r Gleddau Wen. Ychydig dros hanner milltir i’r gogledd-gogledd-ddwyrain, mae maen capan isel yn eistedd mewn clawdd yn Colston. Mae’r tair wedi’u gwarchod gan y gyfraith fel henebion cofrestredig.[[cite:" + _ALL + "]]"),
    ("|| Kind | Three Neolithic burial chambers[[cite:" + _ALL + "]]",
     "|| Math | Tair siambr gladdu Neolithig[[cite:" + _ALL + "]]"),
    ("|| Monuments | Garn Turne Burial Chamber, Wolfscastle (PE061); Parc-y-Llyn Burial Chamber, Ambleston (PE133); Colston Burial Chamber, Puncheston (PE025)[[cite:" + _ALL + "]]",
     "|| Henebion | Siambr Gladdu Garn Turne, Cas-blaidd (PE061); Siambr Gladdu Parc-y-Llyn, Treamlod (PE133); Siambr Gladdu Colston, Cas-mael (PE025)[[cite:" + _ALL + "]]"),
    ("|| Where | North Pembrokeshire, between Wolfscastle, Ambleston and Puncheston[[cite:" + _ALL + "]]",
     "|| Ble | Gogledd Sir Benfro, rhwng Cas-blaidd, Treamlod a Chas-mael[[cite:" + _ALL + "]]"),
    ("|| Date | Neolithic: Cadw gives c. 4,400–2,900 BC for Garn Turne[[cite:" + _GT + "]]",
     "|| Dyddiad | Neolithig: mae Cadw yn rhoi tua 4,400–2,900 CC i Garn Turne[[cite:" + _GT + "]]"),
    ("|| Capstone | Garn Turne, 6 m by 4 m and 1.2 m thick, about 80 tonnes[[cite:" + _GT + "," + _CR + "]]",
     "|| Maen capan | Garn Turne, 6 m wrth 4 m ac 1.2 m o drwch, tua 80 tunnell[[cite:" + _GT + "," + _CR + "]]"),
    ("|| Dug | Garn Turne, 2011 and 2012, by Vicki Cummings and Colin Richards[[cite:" + _CR + "]]",
     "|| Cloddio | Garn Turne, 2011 a 2012, gan Vicki Cummings a Colin Richards[[cite:" + _CR + "]]"),
    ("## Where Are Garn Turne and Its Neighbours?",
     "## Ble Mae Garn Turne a’i Chymdogion?"),
    ("Garn Turne lies 2.7 miles north-north-east of the village of Wolfscastle, 7.4 miles north of Haverfordwest and 6.2 miles south-south-east of Fishguard, in the rolling country between the coast and the Preseli hills. Parc-y-Llyn lies 0.4 miles to its south-south-east, in the parish of Ambleston, and Colston 0.6 miles to its north-north-east, in the parish of Puncheston; from Parc-y-Llyn to Colston is 1.0 mile, almost due north.[[cite:" + _ALL + "]]",
     "Mae Garn Turne 2.7 milltir i’r gogledd-gogledd-ddwyrain o bentref Cas-blaidd, 7.4 milltir i’r gogledd o Hwlffordd a 6.2 milltir i’r de-dde-ddwyrain o Abergwaun, yn y wlad donnog rhwng yr arfordir a bryniau’r Preseli. Mae Parc-y-Llyn 0.4 milltir i’r de-dde-ddwyrain ohoni, ym mhlwyf Treamlod, a Cholston 0.6 milltir i’r gogledd-gogledd-ddwyrain ohoni, ym mhlwyf Cas-mael; o Barc-y-Llyn i Golston mae 1.0 milltir, bron yn union tua’r gogledd.[[cite:" + _ALL + "]]"),
    ("This is the country of the Western Cleddau, the Cleddau Wen, which runs south past Wolfscastle and Treffgarne to Haverfordwest. Cadw places the Parc-y-Llyn chamber east of the point where the Afon Anghof meets it.[[cite:" + _PY + "]] Richard Fenton, who travelled these lanes for his Historical Tour through Pembrokeshire of 1811, followed the little river Sealy down through the same country, past a chain of old camps, ‘till it falls in with the Cleddau at Wolf’s Castle’.[[cite:" + _FC + "]]",
     "Dyma wlad y Gleddau Wen, sy’n rhedeg tua’r de heibio i Gas-blaidd a Threfgarn i Hwlffordd. Mae Cadw yn gosod siambr Parc-y-Llyn i’r dwyrain o’r man lle mae Afon Anghof yn ymuno â hi.[[cite:" + _PY + "]] Dilynodd Richard Fenton, a deithiodd y lonydd hyn ar gyfer ei Historical Tour through Pembrokeshire yn 1811, afon fach Sealy i lawr trwy’r un wlad, heibio i gadwyn o hen gaerau, ‘till it falls in with the Cleddau at Wolf’s Castle’.[[cite:" + _FC + "]]"),
    ("The place was a meeting point long after the tombs were built. Fenton wrote that Carn Twrne, as he spelt it, was ‘noted for being the boundary of the three hundreds of Dewisland, Cemaes, and Daugleddau’: the lands of the Bishop of St Davids, the lordship of Cemaes in the north, and the lordship of Daugleddau to the south-east all met at these rocks.[[cite:" + _FC + "]]",
     "Roedd y lle yn fan cyfarfod ymhell wedi codi’r beddrodau. Ysgrifennodd Fenton fod Carn Twrne, fel y sillafai ef yr enw, yn ‘noted for being the boundary of the three hundreds of Dewisland, Cemaes, and Daugleddau’: roedd tiroedd Esgob Tyddewi ym Mhebidiog, arglwyddiaeth Cemais yn y gogledd, ac arglwyddiaeth Daugleddau i’r de-ddwyrain i gyd yn cyfarfod wrth y creigiau hyn.[[cite:" + _FC + "]]"),
    ("## What Is Garn Turne?",
     "## Beth Yw Garn Turne?"),
    ("Garn Turne is a Neolithic burial chamber, and its great feature is its capstone. Cadw describes it as enormous: 6 metres by 4 metres, and 1.2 metres thick. It no longer stands high. On one side it is held up by a side-stone that has fallen beneath it and by walling of dry stone, and the rest of its weight lies close to the ground.[[cite:" + _GT + "]]",
     "Siambr gladdu Neolithig yw Garn Turne, a’i nodwedd fawr yw ei maen capan. Mae Cadw yn ei ddisgrifio’n anferth: 6 metr wrth 4 metr, ac 1.2 metr o drwch. Nid yw’n sefyll yn uchel mwyach. Ar un ochr fe’i delir i fyny gan faen ochr sydd wedi syrthio oddi tano a chan walio o gerrig sych, ac mae gweddill ei bwysau yn gorwedd yn agos at y ddaear.[[cite:" + _GT + "]]"),
    ("On the north side of the chamber are the remains of a forecourt. Six stones still stand there in a semicircle, the curved front of the monument where the builders made an open space before the tomb. About 17 metres south-east of the chamber lies a stone some 1 metre across at its base; it was recorded as standing in 1981.[[cite:" + _GT + "]]",
     "Ar ochr ogleddol y siambr mae olion blaengwrt. Mae chwe maen yn dal i sefyll yno mewn hanner cylch, blaen crwm yr heneb lle gwnaeth yr adeiladwyr le agored o flaen y beddrod. Tua 17 metr i’r de-ddwyrain o’r siambr gorwedd maen tua 1 metr ar draws wrth ei fôn; cofnodwyd ei fod yn sefyll yn 1981.[[cite:" + _GT + "]]"),
    ("Behind the chamber, stretching away to the south, are the remains of a long cairn, a mound of stones that seems to have been edged with a kerb. So Garn Turne was more than a single great stone: it had a walled forecourt to the north, the chamber under its capstone, and a long cairn running back from it.[[cite:" + _GT + "]]",
     "Y tu ôl i’r siambr, yn ymestyn tua’r de, mae olion carnedd hir, twmpath o gerrig yr ymddengys iddo gael ei ymylu ag ymylfaen. Felly roedd Garn Turne yn fwy nag un maen mawr: roedd ganddi flaengwrt muriog i’r gogledd, y siambr dan ei maen capan, a charnedd hir yn rhedeg yn ôl ohoni.[[cite:" + _GT + "]]"),
    ("## How Was Garn Turne Built?",
     "## Sut y Codwyd Garn Turne?"),
    ("In 2011 and 2012 the archaeologists Vicki Cummings and Colin Richards dug at Garn Turne, and what they found there shows how the builders of such tombs worked. The capstone was not dragged from far away. The builders prised the top off a rocky outcrop, or sometimes took a boulder left by the ice, and shaped its underside.[[cite:" + _CR + "]]",
     "Yn 2011 a 2012 bu’r archaeolegwyr Vicki Cummings a Colin Richards yn cloddio yng Ngharn Turne, ac mae’r hyn a gawsant yno yn dangos sut y gweithiai adeiladwyr beddrodau o’r fath. Ni lusgwyd y maen capan o bell. Byddai’r adeiladwyr yn hollti pen brigiad o graig, neu weithiau’n cymryd clogfaen a adawyd gan yr iâ, ac yn siapio’i waelod.[[cite:" + _CR + "]]"),
    ("Then they built the monument where the capstone lay. They raised it with levers and chocks, a few inches at a time, first one end and then the other, then set the uprights beneath it and took the chocks away. That was far easier than hauling a stone of this size up a ramp.[[cite:" + _CR + "]]",
     "Yna codent yr heneb lle gorweddai’r maen capan. Codent ef â throsolion a blociau, ychydig fodfeddi ar y tro, un pen yn gyntaf ac yna’r llall, yna gosod y meini unionsyth oddi tano a thynnu’r blociau ymaith. Roedd hynny’n llawer haws na thynnu maen o’r maint hwn i fyny ramp.[[cite:" + _CR + "]]"),
    ("At Garn Turne the stone was about 80 tonnes, and in the end it was too much. The dig showed that the capstone fell when the last support was taken away. The flakes of stone struck from it as it was shaped have been dated to 3790–3640 BC, which gives the time when the builders were at work on it.[[cite:" + _CR + "]]",
     "Yng Ngharn Turne roedd y maen tua 80 tunnell, ac yn y diwedd roedd yn ormod. Dangosodd y cloddio i’r maen capan syrthio pan dynnwyd y cynhalydd olaf. Mae’r naddion carreg a drawyd ohono wrth ei siapio wedi’u dyddio i 3790–3640 CC, sy’n rhoi’r cyfnod pan oedd yr adeiladwyr wrthi arno.[[cite:" + _CR + "]]"),
    ("Cummings and Richards argue too that the point of such a monument was the capstone itself, raised up and shown. Dolmens were meant to be seen and admired, not hidden in a mound, and the cairn stones found around them were packing to hold the uprights in place.[[cite:" + _CR + "]] At Garn Turne the forecourt faces north, and the great stone sits before it.[[cite:" + _GT + "]]",
     "Dadleua Cummings a Richards hefyd mai diben heneb o’r fath oedd y maen capan ei hun, wedi’i godi a’i ddangos. Bwriadwyd i gromlechi gael eu gweld a’u hedmygu, nid eu cuddio mewn twmpath, a phacio i ddal y meini unionsyth yn eu lle oedd y cerrig carnedd a geir o’u cwmpas.[[cite:" + _CR + "]] Yng Ngharn Turne mae’r blaengwrt yn wynebu tua’r gogledd, a’r maen mawr yn eistedd o’i flaen.[[cite:" + _GT + "]]"),
    ("## Who Raised the Tombs, and When?",
     "## Pwy a Gododd y Beddrodau, a Phryd?"),
    ("All three chambers belong to the Neolithic, the New Stone Age, the time of the first farmers in Wales. Cadw dates Garn Turne to the Neolithic of about 4,400 to 2,900 BC, records Colston as Neolithic, and gives Parc-y-Llyn as probably Neolithic. The evidence is archaeology: the form of the tombs, and at Garn Turne the dated flakes from its capstone.[[cite:" + _ALL + "," + _CR + "]]",
     "Mae’r tair siambr yn perthyn i’r Oes Neolithig, Oes Newydd y Cerrig, cyfnod y ffermwyr cyntaf yng Nghymru. Mae Cadw yn dyddio Garn Turne i’r Oes Neolithig, tua 4,400 i 2,900 CC, yn cofnodi Colston yn Neolithig, ac yn rhoi Parc-y-Llyn yn Neolithig yn ôl pob tebyg. Archaeoleg yw’r dystiolaeth: ffurf y beddrodau, ac yng Ngharn Turne y naddion o’i maen capan a ddyddiwyd.[[cite:" + _ALL + "," + _CR + "]]"),
    ("The people who raised them cleared and farmed this land, and built for their dead in stone. Three tombs so close together show a farming people settled on these slopes above the Cleddau, each tomb a work of many hands, each raised to last.[[cite:" + _ALL + "]]",
     "Y bobl a’u cododd a gliriodd ac a ffermiodd y tir hwn, gan adeiladu i’w meirw mewn carreg. Mae tri beddrod mor agos at ei gilydd yn dangos pobl amaethyddol wedi ymsefydlu ar y llethrau hyn uwchben y Gleddau, pob beddrod yn waith llawer o ddwylo, pob un wedi’i godi i bara.[[cite:" + _ALL + "]]"),
    ("## What Did Richard Fenton Find?",
     "## Beth a Gafodd Richard Fenton?"),
    ("Fenton came to Garn Turne from Little Newcastle. ‘Repassing the Sealy below Little New Castle I turn to the right,’ he wrote, ‘and enter a field covered with detached fragments of broken rock, called Carn Twrne’.[[cite:" + _FC + "]]",
     "Daeth Fenton at Garn Turne o Gasnewydd-bach. ‘Repassing the Sealy below Little New Castle I turn to the right,’ ysgrifennodd, ‘and enter a field covered with detached fragments of broken rock, called Carn Twrne’.[[cite:" + _FC + "]]"),
    ("He measured the great stone with care. It was ‘now dislodged from its supporters, of a dimension exceeding that at Pentre Evan, for it measured in length about sixteen feet and a half by thirteen and a half in breadth, and from four to five feet five inches mean thickness, and in circumference sixty-three feet eight inches.’ Sixteen and a half feet is about 5 metres, and Cadw’s own measure of the capstone is 6 metres by 4.[[cite:" + _FC + "," + _GT + "]]",
     "Mesurodd y maen mawr yn ofalus. Roedd ‘now dislodged from its supporters, of a dimension exceeding that at Pentre Evan, for it measured in length about sixteen feet and a half by thirteen and a half in breadth, and from four to five feet five inches mean thickness, and in circumference sixty-three feet eight inches.’ Mae un droedfedd ar bymtheg a hanner tua 5 metr, a mesur Cadw ei hun o’r maen capan yw 6 metr wrth 4.[[cite:" + _FC + "," + _GT + "]]"),
    ("Fenton saw more than the capstone. ‘This immense incumbent stone and its three columnar props stood in a circle of upright stones, some of them yet standing,’ he wrote, and near it were ‘traces of other inclosures’.[[cite:" + _FC + "]] Today Cadw records six stones of the forecourt still standing in a semicircle on the north side of the chamber.[[cite:" + _GT + "]]",
     "Gwelodd Fenton fwy na’r maen capan. ‘This immense incumbent stone and its three columnar props stood in a circle of upright stones, some of them yet standing,’ ysgrifennodd, a gerllaw roedd ‘traces of other inclosures’.[[cite:" + _FC + "]] Heddiw mae Cadw yn cofnodi chwe maen o’r blaengwrt yn dal i sefyll mewn hanner cylch ar ochr ogleddol y siambr.[[cite:" + _GT + "]]"),
    ("As writers of his day often did, Fenton linked such monuments with the Druids. The place, he wrote, ‘appears to have been a great resort of the Druids, if to them are to be ascribed those monuments called cromlechs’.[[cite:" + _FC + "]] Archaeology has since given the tomb to the first farmers, thousands of years before the Druids, but Fenton’s measurements and his circle of stones are a true record of the monument as it stood in his time.[[cite:" + _GT + "," + _CR + "]]",
     "Fel y gwnâi awduron ei ddydd yn aml, cysylltai Fenton henebion o’r fath â’r derwyddon. Yn ôl Fenton roedd y lle yn ‘appears to have been a great resort of the Druids, if to them are to be ascribed those monuments called cromlechs’.[[cite:" + _FC + "]] Mae archaeoleg ers hynny wedi rhoi’r beddrod i’r ffermwyr cyntaf, filoedd o flynyddoedd cyn y derwyddon, ond mae mesuriadau Fenton a’i gylch o feini yn gofnod cywir o’r heneb fel y safai yn ei amser ef.[[cite:" + _GT + "," + _CR + "]]"),
    ("## What Does the Name Mean?",
     "## Beth Yw Ystyr yr Enw?"),
    ("Carn, in Cymraeg (Welsh), is a cairn or a rock, a heap of rough stones, and a word found in the names of many hills.[[cite:m27-gpc-carn]] Fenton spelt the name Carn Twrne, and he offered two readings of it. Because the rocks marked where three hundreds met, he wrote, the name ‘may be a corruption of Carn Terfynau, or the Rock of the Boundaries’; or else it was ‘Carn Taranau, the Rock of the Thunders, as shivered by lightning into the forms they now wear’.[[cite:" + _FC + "]]",
     "Ystyr carn yn Gymraeg yw carnedd neu graig, pentwr o gerrig garw, a gair a geir yn enwau llawer o fryniau.[[cite:m27-gpc-carn]] Sillafai Fenton yr enw yn Carn Twrne, a chynigiodd ddau ddarlleniad ohono. Am fod y creigiau’n nodi lle’r oedd tri chantref yn cyfarfod, ysgrifennodd, ‘may be a corruption of Carn Terfynau, or the Rock of the Boundaries’; neu ynteu ‘Carn Taranau, the Rock of the Thunders, as shivered by lightning into the forms they now wear’.[[cite:" + _FC + "]]"),
    ("Both words are plain Cymraeg. Terfyn, plural terfynau, is a boundary, a border or a boundary stone, from the Latin terminus.[[cite:m29-gpc-terfyn]] Taran, plural taranau, is thunder, the great deep noise that comes with lightning.[[cite:m29-gpc-taran]] When the Cambrian Archaeological Association met at Haverfordwest, its report printed in 1898 gave the first of Fenton’s readings: ‘Carn Turne.—Supposed to be a corruption of Carn Terfynau, the boundary of the three hundreds of Dewsland, Kemes, and Daugleddy.’[[cite:" + _AC + "]]",
     "Mae’r ddau air yn Gymraeg plaen. Ystyr terfyn, lluosog terfynau, yw ffin, goror neu garreg derfyn, o’r Lladin terminus.[[cite:m29-gpc-terfyn]] Ystyr taran, lluosog taranau, yw’r sŵn mawr dwfn a ddaw gyda mellt.[[cite:m29-gpc-taran]] Pan gyfarfu Cymdeithas Hynafiaethau Cymru yn Hwlffordd, rhoddodd ei hadroddiad a argraffwyd yn 1898 y cyntaf o ddarlleniadau Fenton: ‘Carn Turne.—Supposed to be a corruption of Carn Terfynau, the boundary of the three hundreds of Dewsland, Kemes, and Daugleddy.’[[cite:" + _AC + "]]"),
    ("## The Stone of the Three Lords",
     "## Maen y Tri Arglwydd"),
    ("The boundary had its own stone. In a footnote Fenton quoted the manuscript of George Owen of Henllys, the Elizabethan historian of Pembrokeshire, on the bounds of the manor of Rinaston, which Owen called Renaston. The bounds ran by ‘a landsker pitched with stones, leading towards Carn Twrne’, and on to ‘a long standing stone, and close by it another broader, lying flat on the ground, on the way leading east from Carn Twrne’.[[cite:" + _FC + "]]",
     "Roedd gan y ffin ei maen ei hun. Mewn troednodyn dyfynnodd Fenton lawysgrif George Owen o Henllys, hanesydd Oes Elisabeth Sir Benfro, ar derfynau maenor Rinaston, a alwai Owen yn Renaston. Rhedai’r terfynau heibio i ‘a landsker pitched with stones, leading towards Carn Twrne’, ac ymlaen at ‘a long standing stone, and close by it another broader, lying flat on the ground, on the way leading east from Carn Twrne’.[[cite:" + _FC + "]]"),
    ("That flat stone, Owen wrote, ‘is called the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship, viz. the Bishop of St. David’s for Dewisland, the lord of Cemaes, and the lord of Daugleddau.’[[cite:" + _FC + "," + _AC + "]] So the country of the old tombs became, in the Middle Ages, the place where three lordships met, and where three courts could sit on one stone, each lord on his own land.",
     "Gelwid y maen gwastad hwnnw, ysgrifennodd Owen, yn ‘the Three Lords, for that three lords may keep three several courts on the same, and every lord and his tenants standing on his own lordship, viz. the Bishop of St. David’s for Dewisland, the lord of Cemaes, and the lord of Daugleddau.’[[cite:" + _FC + "," + _AC + "]] Felly daeth gwlad yr hen feddrodau, yn yr Oesoedd Canol, yn fan lle’r oedd tair arglwyddiaeth yn cyfarfod, a lle gallai tri llys eistedd ar un maen, pob arglwydd ar ei dir ei hun."),
    ("## Parc-y-Llyn Burial Chamber",
     "## Siambr Gladdu Parc-y-Llyn"),
    ("The chamber at Parc-y-Llyn stands in a field bank in arable land, east of the meeting of the Afon Anghof and the Western Cleddau. Its standing stones rise from a small mound of stones that has been cut back, and many more large stones lie in the line of the hedge.[[cite:" + _PY + "]]",
     "Saif y siambr ym Mharc-y-Llyn mewn clawdd cae mewn tir âr, i’r dwyrain o gymer Afon Anghof a’r Gleddau Wen. Mae ei meini sefyll yn codi o dwmpath bach o gerrig a dorrwyd yn ôl, ac mae llawer mwy o gerrig mawr yn gorwedd yn llinell y clawdd.[[cite:" + _PY + "]]"),
    ("!! mon-parc-y-llyn", "!! mon-parc-y-llyn"),
    ("Only part of the tomb survives. Cadw reads it as a chamber that probably faced north-west, and only that north-west end remains; the south-east end is no more than a slight spread of stones in the field east of the hedge. The chamber measures about 2.4 metres from north-west to south-east and about 2.2 metres across, and stands up to 0.9 metres high.[[cite:" + _PY + "]]",
     "Dim ond rhan o’r beddrod sydd wedi goroesi. Mae Cadw yn ei darllen fel siambr a wynebai tua’r gogledd-orllewin yn ôl pob tebyg, a dim ond y pen gogledd-orllewinol hwnnw sydd ar ôl; nid yw’r pen de-ddwyreiniol yn ddim mwy na gwasgariad ysgafn o gerrig yn y cae i’r dwyrain o’r clawdd. Mae’r siambr tua 2.4 metr o’r gogledd-orllewin i’r de-ddwyrain a thua 2.2 metr ar draws, ac yn sefyll hyd at 0.9 metr o uchder.[[cite:" + _PY + "]]"),
    ("The name is Cymraeg. Parc is a field or an enclosed piece of land, and llyn is a lake or a pool; Parc-y-Llyn is the field of the pool.[[cite:m29-gpc-parc,m29-gpc-llyn]][[cite:" + _PY + "]]",
     "Enw Cymraeg yw hwn. Ystyr parc yw cae neu ddarn amgaeedig o dir, ac ystyr llyn yw llyn neu bwll; Parc-y-Llyn yw cae’r llyn.[[cite:m29-gpc-parc,m29-gpc-llyn]][[cite:" + _PY + "]]"),
    ("## Colston Burial Chamber",
     "## Siambr Gladdu Colston"),
    ("At Colston, too, the tomb has become part of a hedge bank, a modern one. Its large capstone is 1.8 metres long, 1.7 metres wide and a full metre thick. On the north it rests on two side-stones, both slumped but still upright; on the south it seems to rest on the ground itself, earthfast.[[cite:" + _CO + "]]",
     "Yn Colston hefyd mae’r beddrod wedi dod yn rhan o glawdd, un modern. Mae ei faen capan mawr yn 1.8 metr o hyd, 1.7 metr o led a metr llawn o drwch. Ar y gogledd mae’n gorffwys ar ddau faen ochr, y ddau wedi suddo ond yn dal yn unionsyth; ar y de ymddengys ei fod yn gorffwys ar y ddaear ei hun, yn sownd yn y tir.[[cite:" + _CO + "]]"),
    ("The chamber beneath is small, about 0.5 metres high and 1.5 metres square. Around it the ground rises: to the north the rise is natural, but to the south people at least built it up, making a mound about 20 metres across.[[cite:" + _CO + "]]",
     "Mae’r siambr oddi tano yn fach, tua 0.5 metr o uchder ac 1.5 metr wrth 1.5 metr. O’i chwmpas mae’r tir yn codi: i’r gogledd mae’r codiad yn naturiol, ond i’r de fe’i codwyd yn uwch o leiaf gan bobl, gan wneud twmpath tua 20 metr ar draws.[[cite:" + _CO + "]]"),
    ("## The Country Round Wolfscastle",
     "## Y Wlad o Amgylch Cas-blaidd"),
    ("From Garn Turne Fenton went on to St Dogwells, ‘or, as in Welsh, it is called Llanty Dewi’. Across the river, at a mass of rock near Sealyham, he found ‘a circular entrenchment’ called Castell Coning, and in a ledge of the rocks ‘a maen sigyl, or rocking stone, of about three ton weight’.[[cite:" + _FW + "]] Cadw’s records for the country round the tombs include the camps at Sealyham Rocks and Sealyham Quarries, the castle mound at Wolfscastle, an inscribed stone in Wolfscastle churchyard, and a standing stone south-south-east of Lower Broadmoor Farm.[[cite:" + _GT + "]]",
     "O Garn Turne aeth Fenton ymlaen i Lantydewi, ‘or, as in Welsh, it is called Llanty Dewi’. Dros yr afon, wrth glwstwr o graig ger Sealyham, cafodd ‘a circular entrenchment’ o’r enw Castell Coning, ac mewn silff o’r creigiau ‘a maen sigyl, or rocking stone, of about three ton weight’.[[cite:" + _FW + "]] Mae cofnodion Cadw ar gyfer y wlad o amgylch y beddrodau yn cynnwys y gwersylloedd yng Nghreigiau Sealyham a Chwareli Sealyham, y domen gastell yng Nghas-blaidd, maen arysgrifedig ym mynwent Cas-blaidd, a maen hir i’r de-dde-ddwyrain o Fferm Lower Broadmoor.[[cite:" + _GT + "]]"),
    ("Wolfscastle itself, Fenton wrote, was ‘so denominated from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau, and the much-frequented ford over it, called in old writings (but why I never could learn) Gibbrick’s Ford.’[[cite:" + _FW + "]]",
     "Cafodd Cas-blaidd ei hun ei enw, ysgrifennodd Fenton, ‘from having one of those large tomens close to it, so placed as to command the embouchure of the Sealy at its junction with the Cleddau, and the much-frequented ford over it, called in old writings (but why I never could learn) Gibbrick’s Ford.’[[cite:" + _FW + "]]"),
    ("Samuel Lewis, in his Topographical Dictionary of Wales of 1834, described St Dogwells as a parish of 514 people in the hundred of Dewisland, 9 miles north of Haverfordwest on the road to Fishguard. Its great house, Sealy Ham, was ‘an elegant modernized mansion on the bank of a small stream, called the Sealy’, and within the parish, he wrote, were ‘a cromlech, and other remains of antiquity’.[[cite:" + _LD + "]] Joseph Harris, Gomer, who founded Seren Gomer, the weekly paper in Cymraeg, was born at Llantydewi near Wolfscastle in 1773.[[cite:d5b-gomer-dwb]]",
     "Disgrifiodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1834, Lantydewi fel plwyf o 514 o bobl yng nghantref Pebidiog, 9 milltir i’r gogledd o Hwlffordd ar y ffordd i Abergwaun. Ei blasty mawr, Sealy Ham, oedd ‘an elegant modernized mansion on the bank of a small stream, called the Sealy’, ac o fewn y plwyf, meddai, roedd ‘a cromlech, and other remains of antiquity’.[[cite:" + _LD + "]] Ganwyd Joseph Harris, Gomer, a sefydlodd Seren Gomer, y papur wythnosol Cymraeg, yn Llantydewi ger Cas-blaidd yn 1773.[[cite:d5b-gomer-dwb]]"),
    ("Fenton’s road to the tombs had passed other old places. About a mile north-east of Ambleston church he came to the square earthwork called Castle Flemish, ‘almost a perfect square, its sides measuring about two hundred and sixty feet each’, which he took for the Roman station of Ad Vicessimum. At Little Newcastle, just north of Garn Turne, he recorded the birthplace of Bartholomew Roberts, Barti Ddu, the great sea captain.[[cite:" + _FA + "]]",
     "Roedd ffordd Fenton at y beddrodau wedi mynd heibio i hen leoedd eraill. Tua milltir i’r gogledd-ddwyrain o eglwys Treamlod daeth at y gwrthglawdd sgwâr a elwir Castle Flemish, ‘almost a perfect square, its sides measuring about two hundred and sixty feet each’, a gymerai ef yn orsaf Rufeinig Ad Vicessimum. Yng Nghasnewydd-bach, ychydig i’r gogledd o Garn Turne, cofnododd fan geni Bartholomew Roberts, Barti Ddu, y capten môr mawr.[[cite:" + _FA + "]]"),
    ("## The Family of Great Stone Tombs",
     "## Teulu’r Beddrodau Cerrig Mawr"),
    ("Garn Turne belongs to the great family of stone tombs of north Pembrokeshire. Fenton himself set it beside Pentre Ifan, and found its capstone the larger.[[cite:" + _FC + "]] In 1937 the archaeologist Glyn Daniel, writing on the ‘dolmens’ of southern Britain, grouped the two together again. Of the ring of chambers at Cerrig y Gof near Newport he wrote: ‘Pentre Ifan and Carn Turne are almost certainly of this type’.[[cite:" + _DN + "]]",
     "Mae Garn Turne yn perthyn i deulu mawr beddrodau cerrig gogledd Sir Benfro. Gosododd Fenton ei hun hi wrth ochr Pentre Ifan, a chael ei maen capan yn fwy.[[cite:" + _FC + "]] Yn 1937 rhoddodd yr archaeolegydd Glyn Daniel, yn ysgrifennu ar ‘dolmens’ de Prydain, y ddau gyda’i gilydd eto. Am y cylch o siambrau yng Ngherrig y Gof ger Trefdraeth ysgrifennodd: ‘Pentre Ifan and Carn Turne are almost certainly of this type’.[[cite:" + _DN + "]]"),
    ("Daniel pointed to the feature that Garn Turne shares with Pentre Ifan: ‘Pentre Ifan and Carn Turne have orthostatically walled semi-circular forecourts’, curved fronts walled with upright stones.[[cite:" + _DN + "]]",
     "Tynnodd Daniel sylw at y nodwedd sy’n gyffredin i Garn Turne a Phentre Ifan: ‘Pentre Ifan and Carn Turne have orthostatically walled semi-circular forecourts’, blaenau crwm wedi’u murio â meini unionsyth.[[cite:" + _DN + "]]"),
    ("The family lies all around. Pentre Ifan stands 9.6 miles to the north-east, under the Preseli hills; Cerrig y Gof is 8.0 miles to the north-north-east, and Carreg Coetan Arthur at Newport 9.1 miles in the same direction. Carreg Samson above Abercastle is 9.1 miles to the west-north-west, and the Garn Wen chambers at Goodwick 7.6 miles to the north-north-west.[[cite:" + _GT + "]] Each was raised by the first farmers of this corner of Wales.",
     "Mae’r teulu o gwmpas ym mhobman. Saif Pentre Ifan 9.6 milltir i’r gogledd-ddwyrain, dan fryniau’r Preseli; mae Cerrig y Gof 8.0 milltir i’r gogledd-gogledd-ddwyrain, a Charreg Coetan Arthur yn Nhrefdraeth 9.1 milltir i’r un cyfeiriad. Mae Carreg Samson uwchben Abercastell 9.1 milltir i’r gorllewin-gogledd-orllewin, a siambrau Garn Wen yn Wdig 7.6 milltir i’r gogledd-gogledd-orllewin.[[cite:" + _GT + "]] Codwyd pob un gan ffermwyr cyntaf y gornel hon o Gymru."),
    ("## Three Tombs, One Story",
     "## Tri Beddrod, Un Hanes"),
    ("Garn Turne, Parc-y-Llyn and Colston tell one story across five thousand years. The first farmers of the Cleddau country raised them, and at Garn Turne they prised a stone of about eighty tonnes from the rock and lifted it where it lay, in the centuries around 3700 BC. In the Middle Ages the same rocks marked the meeting of three lordships, where the Bishop of St Davids, the lord of Cemaes and the lord of Daugleddau could each keep his court on the Stone of the Three Lords. Fenton measured the fallen capstone and its curve of standing stones in 1811, and Glyn Daniel set it beside Pentre Ifan in 1937. Today the great stone still lies at the foot of its outcrop, its forecourt still faces north, and its two neighbours stand in the field banks close by: a family of tombs of the first farmers of Wales.[[cite:" + _ALL + "," + _CR + "," + _FC + "," + _DN + "]]",
     "Mae Garn Turne, Parc-y-Llyn a Cholston yn adrodd un hanes ar draws pum mil o flynyddoedd. Ffermwyr cyntaf gwlad y Gleddau a’u cododd, ac yng Ngharn Turne holltasant faen o tua phedwar ugain tunnell o’r graig a’i godi lle gorweddai, yn y canrifoedd o gwmpas 3700 CC. Yn yr Oesoedd Canol nododd yr un creigiau gyfarfod tair arglwyddiaeth, lle gallai Esgob Tyddewi, arglwydd Cemais ac arglwydd Daugleddau bob un gadw ei lys ar Faen y Tri Arglwydd. Mesurodd Fenton y maen capan a syrthiodd a’i gylch o feini sefyll yn 1811, a gosododd Glyn Daniel hi wrth ochr Pentre Ifan yn 1937. Heddiw mae’r maen mawr yn dal i orwedd wrth droed ei frigiad, mae ei blaengwrt yn dal i wynebu tua’r gogledd, a’i dwy gymdoges yn sefyll yn y cloddiau gerllaw: teulu o feddrodau ffermwyr cyntaf Cymru.[[cite:" + _ALL + "," + _CR + "," + _FC + "," + _DN + "]]"),
    ("-> place-pentreifan.html | Pentre Ifan",
     "-> place-pentreifan.html | Pentre Ifan"),
    ("-> place-bedd-yr-afanc-and-mountain-tombs.html | Bedd yr Afanc and the Mountain Burial Chamber",
     "-> place-bedd-yr-afanc-and-mountain-tombs.html | Bedd yr Afanc a Siambr Gladdu Mountain"),
    ("-> place-tombs-of-dewisland.html | Tombs of Dewisland",
     "-> place-tombs-of-dewisland.html | Beddrodau Pebidiog"),
    ("-> place-cerrig-y-gof-newport.html | Cerrig y Gof, Newport",
     "-> place-cerrig-y-gof-newport.html | Cerrig y Gof, Trefdraeth"),
    ("-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Newport",
     "-> place-carreg-coetan-arthur-chambered-tomb.html | Carreg Coetan Arthur, Trefdraeth"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen and Pen-rhiw, Goodwick",
     "-> place-garn-wen-and-pen-rhiw-tombs-of-goodwick.html | Garn Wen a Phen-rhiw, Wdig"),
    ("-> place-standing-stones-of-hayscastle-and-wolfscastle.html | Standing Stones of Hayscastle and Wolfscastle",
     "-> place-standing-stones-of-hayscastle-and-wolfscastle.html | Meini Hirion Cas-lai a Chas-blaidd"),
    ("-> town-haverfordwest.html | Haverfordwest",
     "-> town-haverfordwest.html | Hwlffordd"),
    ("-> town-fishguard.html | Fishguard",
     "-> town-fishguard.html | Abergwaun"),
    ("-> person-george-owen-henllys.html | George Owen of Henllys",
     "-> person-george-owen-henllys.html | George Owen o Henllys"),
    ("-> person-joseph-harris-gomer.html | Joseph Harris (Gomer)",
     "-> person-joseph-harris-gomer.html | Joseph Harris (Gomer)"),
    ("-> person-barti-ddu.html | Barti Ddu, Sea Captain",
     "-> person-barti-ddu.html | Barti Ddu, Capten Môr"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
])

PLACES = [
    ("garn-turne-and-the-tombs-of-wolfscastle", "Garn Turne and the Tombs of Wolfscastle", "Garn Turne a Beddrodau Cas-blaidd", "ancient", 51.90720, -4.93855,
     "Neolithic", "dolmen", "",
     "Three Neolithic burial chambers near Wolfscastle in north Pembrokeshire: Garn Turne with its fallen capstone of about 80 tonnes and its forecourt, and the chambers at Parc-y-Llyn and Colston.",
     "Tair siambr gladdu Neolithig ger Cas-blaidd yng ngogledd Sir Benfro: Garn Turne â’i maen capan o tua 80 tunnell a syrthiodd a’i blaengwrt, a’r siambrau ym Mharc-y-Llyn a Cholston."),
]

PHOTOS = {
 "garn-turne-and-the-tombs-of-wolfscastle": ("Garn Turne burial chamber - geograph.org.uk - 1423733.jpg", "Garn Turne burial chamber near Wolfscastle, with its great fallen capstone", "Siambr gladdu Garn Turne ger Cas-blaidd, a’i maen capan mawr a syrthiodd", "ceridwen, CC BY-SA 2.0"),
}
