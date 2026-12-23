"""The fuller place pages, monuments of Wales, batch 14, part 27 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for two scheduled Neolithic chambered tombs in the Tawe valley above
Pontardawe: the burial chamber near Carn Llechart, Pontardawe (GM480), and the burial chamber at Pen-yr-Alltwen,
Cilybebyll (GM514). Page id "carn-llechart-and-pen-yr-alltwen", pinned at the Carn Llechart tomb.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night14.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and old printed accounts read on
archive.org: Edward Lhuyd's additions for Glamorgan in William Camden, Britannia, ed. Edmund Gibson (1753 printing),
col. 739 (Karn Lhechart and the carved stone on Mynydd Gellionnen); Edward Davies, The Mythology and Rites of the
British Druids (London, 1809), p. 395; David Peter, Hanes Crefydd yn Nghymru (1816), p. 98, footnote; D. Rhys
Stephen's letter 'Carn Llechart', Archaeologia Cambrensis, vol. 2, no. 8 (October 1847), pp. 375-376; Samuel Lewis,
A Topographical Dictionary of Wales (1834), 'Kilybebill' (vol. 1) and 'Llangyvelach' (vol. 2); Charles S. Evans,
The Story of Glamorgan (1908), p. 258; Geiriadur Prifysgol Cymru for carn, llech, allt, gwyn, pen and cist.
Care taken: every old account (Lhuyd, Davies, Peter, Stephen, Evans) describes the stone circle on the hill, with the
cist at its centre, not the chambered tomb below it; the page keeps the two apart and tells the circle as the tomb's
neighbour, from Cadw's own entry for it. No old account of the Pen-yr-Alltwen tomb was found, so it is told from Cadw
alone, with no measurements because Cadw's summary gives none. Cadw's two records give different end dates for the
Neolithic (c. 4,400-2,400 BC for GM480, c. 4,400-2,900 BC for GM514); each is given as its own record has it. The name
Llechart is not glossed beyond what Lhuyd wrote of the flat stones 'such as we call Lhecher'. Lewis's claim about the
builder of the bridge at Pontardawe is given in his words, with William Edwards named as the builder of the
Pontypridd bridge. Distances from lat/lon (Cadw records; Swansea 51.621, -3.944; Neath 51.663, -3.804; Maen Ceti
51.594, -4.180; Tinkinswood 51.452, -3.308; St Lythans 51.443, -3.295): Carn Llechart to Pen-yr-Alltwen 2.8 miles SE;
Carn Llechart to Swansea 8.5 miles SSW; Pen-yr-Alltwen to Swansea 7.9 miles SW; Pen-yr-Alltwen to Neath 3.8 miles SSE;
Carn Llechart to Maen Ceti 16.0 miles SW; Pen-yr-Alltwen to Tinkinswood 29.1 miles SE, to St Lythans 29.9 miles SE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m27-.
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
_CL = "m27-cadw-carnllechart"
_PA = "m27-cadw-penyralltwen"
_CC = "m27-cadw-circle"
_BOTH = _CL + "," + _PA
_LH = "m27-lhuyd-camden"
_DV = "m27-davies1809"
_PT = "m27-peter1816"
_ST = "m27-stephen1847"
_LK = "m27-lewis-kilybebill"
_LG = "m27-lewis-llangyfelach"
_EV = "m27-evans1908"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CL] = src(
    "Cadw: GM480", "Cadw: GM480", "Burial chamber near Carn Llechart, Pontardawe, scheduled monument GM480", *_CADW,
    "Cadw’s description: a Neolithic (c. 4,400–2,400 BC) chambered tomb in the uplands of Glamorgan, on ground falling to the south-west just below the brow of a ridge in open moorland. A huge capstone 5.3 m long, 2.4 m wide and 0.8 m thick was formerly supported by the long slab resting vertically at its north side and by the slab lying beside it on the south. Three earthfast stones (one leaning outwards) and two more displaced slabs inside form the north side of the tomb.",
    "Disgrifiad Cadw: beddrod siambr Neolithig (tua 4,400–2,400 CC) yn ucheldir Morgannwg, ar dir sy’n disgyn tua’r de-orllewin ychydig islaw ael cefnen mewn rhostir agored. Arferai maen capan anferth 5.3 m o hyd, 2.4 m o led a 0.8 m o drwch gael ei gynnal gan y slab hir sy’n gorffwys yn fertigol ar ei ochr ogleddol a chan y slab sy’n gorwedd wrth ei ymyl ar y de. Mae tri maen â’u gwreiddiau yn y ddaear (un yn gwyro tuag allan) a dau slab arall wedi’u symud y tu mewn yn ffurfio ochr ogleddol y beddrod.",
    url=_AM + "128333-burial-chamber-nr-carn-llechart-pontardawe")
CITES[_PA] = src(
    "Cadw: GM514", "Cadw: GM514", "Burial chamber at Pen-yr-Alltwen, Cilybebyll, scheduled monument GM514", *_CADW,
    "Cadw’s description: a Neolithic (c. 4,400–2,900 BC) chambered tomb of two chambers, both built of large upright sandstone slabs, originally covered by a large capstone.",
    "Disgrifiad Cadw: beddrod siambr Neolithig (tua 4,400–2,900 CC) â dwy siambr, y ddwy wedi’u codi o slabiau tywodfaen mawr unionsyth, a orchuddiwyd yn wreiddiol gan faen capan mawr.",
    url=_AM + "128331-burial-chamber-at-pen-yr-alltwen-cilybebyll")
CITES[_CC] = src(
    "Cadw: Carn Llechart stone circle", "Cadw: cylch cerrig Carn Llechart", "Carn Llechart stone circle, Pontardawe, scheduled monument", *_CADW,
    "Cadw’s record for the ring cairn or stone circle of the Bronze Age on the same hill as the chambered tomb.",
    "Cofnod Cadw ar gyfer y garnedd gylch neu’r cylch cerrig o’r Oes Efydd ar yr un bryn â’r beddrod siambr.",
    url=_AM + "128605-carn-llechart-stone-circle-pontardawe")
CITES[_LH] = src(
    "Lhuyd in Camden, cols. 739 and 815", "Lhuyd yn Camden, colofnau 739 ac 815",
    "William Camden, Britannia, ed. Edmund Gibson, vol. 2 (London, 1753 printing), col. 739: Edward Lhuyd’s additions for Glamorgan, and col. 815",
    "Edward Lhuyd’s notes on Wales, first printed in Gibson’s English Camden of 1695 (" + _SCAN[0] + ")",
    "Nodiadau Edward Lhuyd ar Gymru, a argraffwyd gyntaf yn Camden Saesneg Gibson yn 1695 (" + _SCAN[1] + ")",
    "On Mynydd Gellionnen in the parish of Llangyfelach, a carved stone that ‘stood lately in the midst of a small Karn or heap of stones, but is now thrown down and broken in three or four pieces’, its round head ‘adorn’d with a kind of flourishing cross, like a Garden-knot’, with a man’s face and hands below. ‘Not far from hence, within the same Parish, is Karn Lhechart, a Monument that gives denomination to the Mountain on which it is erected. It is a circle of rude stones, which are somewhat of a flat form, such as we call Lhecher, disorderly pitch’d in the ground, of about seventeen or eighteen yards diameter; the highest of which now standing, is not above a yard in height. It has but one entry into it, which is about four foot wide: and in the center of the Area, it has such a Cell or Hut, as is seen in several places of Wales, and call’d Kist vaen … This at Karn Lhechart is about six foot in length, and four foot wide, and has no top-stone now for a cover; but a very large one lies by, which seems to have slipt off.’ Col. 815, of stone chests such as ‘that of Karn Lhechart’: ‘that they really are some of their Monuments’ (the Druids’), ‘I scarce question’.",
    "Ar Fynydd Gellionnen ym mhlwyf Llangyfelach, maen cerfiedig a oedd ‘stood lately in the midst of a small Karn or heap of stones, but is now thrown down and broken in three or four pieces’, ei ben crwn ‘adorn’d with a kind of flourishing cross, like a Garden-knot’, ac wyneb a dwylo dyn oddi tano. ‘Not far from hence, within the same Parish, is Karn Lhechart, a Monument that gives denomination to the Mountain on which it is erected. It is a circle of rude stones, which are somewhat of a flat form, such as we call Lhecher, disorderly pitch’d in the ground, of about seventeen or eighteen yards diameter; the highest of which now standing, is not above a yard in height. It has but one entry into it, which is about four foot wide: and in the center of the Area, it has such a Cell or Hut, as is seen in several places of Wales, and call’d Kist vaen … This at Karn Lhechart is about six foot in length, and four foot wide, and has no top-stone now for a cover; but a very large one lies by, which seems to have slipt off.’ Col. 815, am gistiau cerrig fel ‘that of Karn Lhechart’: ‘that they really are some of their Monuments’ (henebion y derwyddon), ‘I scarce question’.",
    url=_IA + "bim_eighteenth-century_britannia-or-a-chorogr_camden-william_1753_2")
CITES[_DV] = src(
    "Davies, 1809, p. 395", "Davies, 1809, t. 395",
    "Edward Davies, The Mythology and Rites of the British Druids (London, 1809), p. 395",
    "Edward Davies (" + _SCAN[0] + ")", "Edward Davies (" + _SCAN[1] + ")",
    "Quoting Gibson’s Camden on Pembrokeshire: ‘There are in this county (Pembrokeshire) several such circular stone monuments as that described in Carmarthenshire, by the name of Meineu Gwyr; and Kevn Llechart, in Glamorganshire.’",
    "Gan ddyfynnu Camden Gibson ar Sir Benfro: ‘There are in this county (Pembrokeshire) several such circular stone monuments as that described in Carmarthenshire, by the name of Meineu Gwyr; and Kevn Llechart, in Glamorganshire.’",
    url=_IA + "mythologyritesof00davirich")
CITES[_PT] = src(
    "Peter, 1816, p. 98", "Peter, 1816, t. 98",
    "David Peter, Hanes Crefydd yn Nghymru (1816), p. 98, footnote",
    "David Peter (" + _SCAN[0] + ")", "David Peter (" + _SCAN[1] + ")",
    "‘Yr oedd teml Carnllechart, yn mhlwyf Llangyfelach, yn sir Forganwg, oddi amgylch i gant a thri ugain troedfedd o gylched, a chromlech fawr a elwid Cistfaen yn ei chanol hi.’ (The temple of Carnllechart, in the parish of Llangyfelach, in Glamorgan, was about a hundred and sixty feet round, with a great cromlech called Cistfaen in its middle.)",
    "‘Yr oedd teml Carnllechart, yn mhlwyf Llangyfelach, yn sir Forganwg, oddi amgylch i gant a thri ugain troedfedd o gylched, a chromlech fawr a elwid Cistfaen yn ei chanol hi.’",
    url=_IA + "hanescrefyddynn01petegoog", lang="cy")
CITES[_ST] = src(
    "Archaeologia Cambrensis, 1847, pp. 375–376", "Archaeologia Cambrensis, 1847, tt. 375–376",
    "D. Rhys Stephen, ‘Carn Llechart’, letter to the editors, Archaeologia Cambrensis, vol. 2, no. 8 (October 1847), pp. 375–376",
    "Archaeologia Cambrensis (" + _SCAN[0] + ")", "Archaeologia Cambrensis (" + _SCAN[1] + ")",
    "Writing from Manchester on 21 September 1847, Stephen asked ‘the antiquaries of Swansea and its neighbourhood’ for a description of Carn Llechart, ‘on the hill side, near the top ridge’, in the parish of Llangyfelach: ‘From Swansea, the way to it is up the vale to Pontardawe, and then a lane on the left may be safely followed for a mile or so; a question addressed to the first cottager will then put the tourist right in the way of the circle, which he will find in a state of almost perfect preservation.’",
    "Gan ysgrifennu o Fanceinion ar 21 Medi 1847, gofynnodd Stephen i ‘the antiquaries of Swansea and its neighbourhood’ am ddisgrifiad o Garn Llechart, ‘on the hill side, near the top ridge’, ym mhlwyf Llangyfelach: ‘From Swansea, the way to it is up the vale to Pontardawe, and then a lane on the left may be safely followed for a mile or so; a question addressed to the first cottager will then put the tourist right in the way of the circle, which he will find in a state of almost perfect preservation.’",
    url=_IA + "sim_archaeologia-cambrensis_1847-10_2_8")
CITES[_LK] = src(
    "Lewis, 1834: Kilybebill", "Lewis, 1834: Cilybebyll",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Kilybebill (Cil Bebyll)’",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish in the hundred of Neath, 4½ miles north of Neath, with 398 inhabitants; its name ‘signifies “the retreat of the tents”’; ‘situated in a pleasant glen, opening at its southern extremity into the Vale of Neath, and is separated from the parish of Llanguicke by the river Tawy, over which is a handsome stone bridge of one arch, called Pont ar Dawe, constructed by the self-taught architect of Pont y Prydd: the span of the arch is about eighty feet’; ‘The parish is comprised in the vast mineral basin of South Wales’, its coal carried to Swansea by the Swansea canal; the church dedicated to St John the Evangelist; ‘On the hill called March Hywel are several tumuli, on opening one of which a platform of stone was found, exhibiting strong appearances of the action of fire; and on one side of it was an urn of unbaked clay, containing ashes, remnants of bones, and charcoal, as fresh apparently as when first deposited.’",
    "Plwyf yng nghantref Castell-nedd, 4½ milltir i’r gogledd o Gastell-nedd, gyda 398 o drigolion; ystyr ei enw yn ôl Lewis yw ‘the retreat of the tents’; ‘situated in a pleasant glen, opening at its southern extremity into the Vale of Neath, and is separated from the parish of Llanguicke by the river Tawy, over which is a handsome stone bridge of one arch, called Pont ar Dawe, constructed by the self-taught architect of Pont y Prydd: the span of the arch is about eighty feet’; ‘The parish is comprised in the vast mineral basin of South Wales’, a’i lo yn cael ei gludo i Abertawe ar gamlas Abertawe; yr eglwys wedi’i chysegru i Sant Ioan yr Efengylydd; ‘On the hill called March Hywel are several tumuli, on opening one of which a platform of stone was found, exhibiting strong appearances of the action of fire; and on one side of it was an urn of unbaked clay, containing ashes, remnants of bones, and charcoal, as fresh apparently as when first deposited.’",
    url=_IA + "topographicaldic11lewi")
CITES[_LG] = src(
    "Lewis, 1834: Llangyvelach", "Lewis, 1834: Llangyfelach",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llangyvelach’",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish 4 miles north by west of Swansea with 7,753 inhabitants, its hamlets including Upper and Lower Rhwngdwy Clydach; ‘more than ten miles in length, and in many parts six in breadth’; ‘About the year 990, Howel, Prince of South Wales, and his nephew Edwin, having entered the dominions of Ithel, Prince of Glamorgan, and ravaged them without mercy, were met, on their return, at a place called Cors Eineon, in this parish, by Howel, the brother of Ithel, who had suddenly raised the country in their rear’, and routed them; coal ‘procured in great quantities’ and copper-works employing more than 1,500 men; the church dedicated to St Cyfelach.",
    "Plwyf 4 milltir i’r gogledd wrth orllewin o Abertawe gyda 7,753 o drigolion, a’i bentrefannau’n cynnwys Rhwng-dwy-Glydach Uchaf ac Isaf; ‘more than ten miles in length, and in many parts six in breadth’; ‘About the year 990, Howel, Prince of South Wales, and his nephew Edwin, having entered the dominions of Ithel, Prince of Glamorgan, and ravaged them without mercy, were met, on their return, at a place called Cors Eineon, in this parish, by Howel, the brother of Ithel, who had suddenly raised the country in their rear’, a’u gyrru ar ffo; glo ‘procured in great quantities’ a gweithfeydd copr yn cyflogi dros 1,500 o ddynion; yr eglwys wedi’i chysegru i Sant Cyfelach.",
    url=_IA + "topographicaldic12lewi")
CITES[_EV] = src(
    "Evans, 1908, p. 258", "Evans, 1908, t. 258",
    "Charles S. Evans, The Story of Glamorgan (Cardiff, 1908), p. 258",
    "Charles S. Evans (" + _SCAN[0] + ")", "Charles S. Evans (" + _SCAN[1] + ")",
    "‘There are several reputed stone circles in the county, but the best example is situated in the parish of Llangyfelach, near Swansea. It is known as Carnllechart, and consists of a number of large flat stones standing upright in a circle. The circle has an entrance, and in the centre is a cist-faen or stone chest, with a flat stone as a cover. This is no doubt the grave of some great man in olden times.’ The other cromlechs of the county named on the same page: Arthur’s Stone in Gower, Yr Hen Eglwys at Marcross, and cromlechs at Creigiau, Tythegston and Cae Letwych near Coity, with the great tomb in Dyffryn Golwg between St Lythans and St Nicholas.",
    "‘There are several reputed stone circles in the county, but the best example is situated in the parish of Llangyfelach, near Swansea. It is known as Carnllechart, and consists of a number of large flat stones standing upright in a circle. The circle has an entrance, and in the centre is a cist-faen or stone chest, with a flat stone as a cover. This is no doubt the grave of some great man in olden times.’ Cromlechi eraill y sir a enwir ar yr un dudalen: Maen Ceti ym Mro Gŵyr, yr Hen Eglwys ym Marcroes, a chromlechi yng Nghreigiau, Llandudwg a Chae Letwych ger Coety, gyda’r beddrod mawr yn Nyffryn Golwg rhwng Llwyneliddon a Sain Nicolas.",
    url=_IA + "storyofglamorgan00evaniala")
CITES["m27-gpc-carn"] = src(
    "GPC: carn", "GPC: carn", "Geiriadur Prifysgol Cymru, ‘carn’ (1)", *_GPC,
    "carn: ‘cairn, barrow, tumulus, mound, rock; heap, pile’; a heap of rough stones raised as a tomb in the pre-Christian period, often found in the names of hills and mountains, such as Carn Fadrun, Carn Ingli and Carn Arthur.",
    "carn: ‘Carnedd, gwyddfa, crug, tomen o gerrig garw (wedi ei chodi fel beddrod yn y cyfnod cyn-Gristionogol; fe’i ceir yn aml mewn enwau bryniau a mynyddoedd, e.e. Carn Fadrun, Carn Ingli, Carn Arthur)’.",
    url=_GPCU + "20228", lang="cy")
CITES["m27-gpc-allt"] = src(
    "GPC: allt", "GPC: allt", "Geiriadur Prifysgol Cymru, ‘allt’", *_GPC,
    "allt, feminine noun: ‘hill(side), (steep) gradient or slope, steep road or path, (steep) ascent, cliff; woods, wooded slope’.",
    "allt, enw benywaidd: ‘(Ochr) bryn, llethr (serth), rhiw, heol neu lwybr serth, dringfa (serth), clogwyn; coedwig, llechwedd coediog’.",
    url=_GPCU + "4449", lang="cy")


# ---------- the page ----------
LONG["carn-llechart-and-pen-yr-alltwen"] = _page([
    ("High above the River Tawe, on either side of the valley at Pontardawe, two Neolithic chambered tombs are protected by law. On the moorland west of the river, just below the brow of the ridge that carries the name of Carn Llechart, a huge capstone more than five metres long lies among the slabs that once held it up. Across the valley to the south-east, on the hill above Alltwen in the parish of Cilybebyll, the slabs of a second tomb stand at Pen-yr-Alltwen, built as two chambers of great upright sandstone stones. This page tells the two together.[[cite:" + _BOTH + "]]",
     "Yn uchel uwchben Afon Tawe, bob ochr i’r dyffryn ym Mhontardawe, mae dau feddrod siambr Neolithig wedi’u gwarchod gan y gyfraith. Ar y rhostir i’r gorllewin o’r afon, ychydig islaw ael y gefnen sy’n dwyn enw Carn Llechart, mae maen capan anferth dros bum metr o hyd yn gorwedd ymysg y slabiau a fu unwaith yn ei ddal i fyny. Ar draws y dyffryn i’r de-ddwyrain, ar y bryn uwchben Alltwen ym mhlwyf Cilybebyll, saif slabiau ail feddrod ym Mhen-yr-Alltwen, wedi’i godi’n ddwy siambr o feini tywodfaen mawr unionsyth. Mae’r dudalen hon yn adrodd y ddau gyda’i gilydd.[[cite:" + _BOTH + "]]"),
    ("|| Kind | Two Neolithic chambered tombs[[cite:" + _BOTH + "]]",
     "|| Math | Dau feddrod siambr Neolithig[[cite:" + _BOTH + "]]"),
    ("|| Monuments | Burial chamber near Carn Llechart, Pontardawe (GM480); Burial chamber at Pen-yr-Alltwen, Cilybebyll (GM514)[[cite:" + _BOTH + "]]",
     "|| Henebion | Siambr gladdu ger Carn Llechart, Pontardawe (GM480); Siambr gladdu ym Mhen-yr-Alltwen, Cilybebyll (GM514)[[cite:" + _BOTH + "]]"),
    ("|| Where | The hills either side of the Tawe valley at Pontardawe, Glamorgan[[cite:" + _BOTH + "]]",
     "|| Ble | Y bryniau bob ochr i ddyffryn Tawe ym Mhontardawe, Morgannwg[[cite:" + _BOTH + "]]"),
    ("|| Date | Neolithic: Cadw gives c. 4,400–2,400 BC for Carn Llechart and c. 4,400–2,900 BC for Pen-yr-Alltwen[[cite:" + _BOTH + "]]",
     "|| Dyddiad | Neolithig: mae Cadw yn rhoi tua 4,400–2,400 CC i Garn Llechart a thua 4,400–2,900 CC i Ben-yr-Alltwen[[cite:" + _BOTH + "]]"),
    ("|| Capstone | Carn Llechart, 5.3 m long, 2.4 m wide, 0.8 m thick[[cite:" + _CL + "]]",
     "|| Maen capan | Carn Llechart, 5.3 m o hyd, 2.4 m o led, 0.8 m o drwch[[cite:" + _CL + "]]"),
    ("|| Neighbour | Carn Llechart stone circle, Bronze Age, on the same hill[[cite:" + _CC + "]]",
     "|| Cymydog | Cylch cerrig Carn Llechart, o’r Oes Efydd, ar yr un bryn[[cite:" + _CC + "]]"),
    ("## Where Are Carn Llechart and Pen-yr-Alltwen?",
     "## Ble Mae Carn Llechart a Phen-yr-Alltwen?"),
    ("The Tawe runs south out of the hills to the sea at Swansea, and at Pontardawe its valley narrows between high ground on both banks. The Carn Llechart tomb lies on the west side, in the uplands of Glamorgan, on ground that falls to the south-west just below the brow of a ridge in open moorland. The Pen-yr-Alltwen tomb lies on the east side, in the parish of Cilybebyll. The two are 2.8 miles apart, Pen-yr-Alltwen to the south-east of Carn Llechart, with the river between them.[[cite:" + _BOTH + "]]",
     "Mae Afon Tawe yn rhedeg tua’r de allan o’r bryniau i’r môr yn Abertawe, ac ym Mhontardawe mae ei dyffryn yn culhau rhwng tir uchel ar y ddwy lan. Mae beddrod Carn Llechart ar yr ochr orllewinol, yn ucheldir Morgannwg, ar dir sy’n disgyn tua’r de-orllewin ychydig islaw ael cefnen mewn rhostir agored. Mae beddrod Pen-yr-Alltwen ar yr ochr ddwyreiniol, ym mhlwyf Cilybebyll. Mae’r ddau 2.8 milltir oddi wrth ei gilydd, Pen-yr-Alltwen i’r de-ddwyrain o Garn Llechart, a’r afon rhyngddynt.[[cite:" + _BOTH + "]]"),
    ("Swansea lies 8.5 miles to the south-south-west of the Carn Llechart tomb and 7.9 miles to the south-west of Pen-yr-Alltwen. Neath is 3.8 miles to the south-south-east of Pen-yr-Alltwen, over the hill and down into the next valley.[[cite:" + _BOTH + "]] In 1834 Samuel Lewis described Cilybebyll as a parish ‘situated in a pleasant glen, opening at its southern extremity into the Vale of Neath’, and ‘separated from the parish of Llanguicke by the river Tawy’.[[cite:" + _LK + "]] The parish lies between those two valleys, the Tawe and the Neath.",
     "Mae Abertawe 8.5 milltir i’r de-dde-orllewin o feddrod Carn Llechart a 7.9 milltir i’r de-orllewin o Ben-yr-Alltwen. Mae Castell-nedd 3.8 milltir i’r de-dde-ddwyrain o Ben-yr-Alltwen, dros y bryn ac i lawr i’r dyffryn nesaf.[[cite:" + _BOTH + "]] Yn 1834 disgrifiodd Samuel Lewis Gilybebyll fel plwyf ‘situated in a pleasant glen, opening at its southern extremity into the Vale of Neath’, ac ‘separated from the parish of Llanguicke by the river Tawy’.[[cite:" + _LK + "]] Mae’r plwyf rhwng y ddau ddyffryn hynny, Tawe a Nedd."),
    ("The Carn Llechart tomb belongs to the old parish of Llangyfelach, a great parish that Lewis measured at ‘more than ten miles in length, and in many parts six in breadth’, reaching from the hills down towards Swansea.[[cite:" + _LG + "]] When D. Rhys Stephen wrote about the hill to the antiquaries of his day in 1847, he gave the road plainly: ‘From Swansea, the way to it is up the vale to Pontardawe, and then a lane on the left may be safely followed for a mile or so’.[[cite:" + _ST + "]]",
     "Mae beddrod Carn Llechart yn perthyn i hen blwyf Llangyfelach, plwyf mawr a fesurodd Lewis yn ‘more than ten miles in length, and in many parts six in breadth’, yn ymestyn o’r bryniau i lawr tuag Abertawe.[[cite:" + _LG + "]] Pan ysgrifennodd D. Rhys Stephen am y bryn at hynafiaethwyr ei ddydd yn 1847, rhoddodd y ffordd yn blaen: ‘From Swansea, the way to it is up the vale to Pontardawe, and then a lane on the left may be safely followed for a mile or so’.[[cite:" + _ST + "]]"),
    ("## What Is the Tomb Near Carn Llechart?",
     "## Beth Yw’r Beddrod ger Carn Llechart?"),
    ("Cadw records the tomb as a Neolithic chambered tomb, and its great feature is its capstone. The stone is huge: 5.3 metres long, 2.4 metres wide and 0.8 metres thick. It no longer rests high on its supports. It was formerly held up by the long slab that now rests upright at its north side, and by the slab lying beside it on the south.[[cite:" + _CL + "]]",
     "Mae Cadw yn cofnodi’r beddrod fel beddrod siambr Neolithig, a’i nodwedd fawr yw ei faen capan. Mae’r maen yn anferth: 5.3 metr o hyd, 2.4 metr o led a 0.8 metr o drwch. Nid yw’n gorffwys yn uchel ar ei gynhalwyr mwyach. Fe’i daliwyd i fyny gynt gan y slab hir sydd bellach yn gorffwys ar ei sefyll ar ei ochr ogleddol, a chan y slab sy’n gorwedd wrth ei ymyl ar y de.[[cite:" + _CL + "]]"),
    ("The rest of the chamber survives on its north side. There three earthfast stones still stand, set firm in the ground where the builders placed them, and one of them leans outwards. Inside the line of the chamber lie two more slabs that have been moved from their places, and together with the earthfast stones they make up the north side of the tomb.[[cite:" + _CL + "]]",
     "Mae gweddill y siambr wedi goroesi ar ei hochr ogleddol. Yno mae tri maen â’u gwreiddiau yn y ddaear yn dal i sefyll, yn gadarn yn y tir lle gosododd yr adeiladwyr hwy, ac mae un ohonynt yn gwyro tuag allan. Y tu mewn i linell y siambr mae dau slab arall a symudwyd o’u lle, a chyda’r meini sydd â’u gwreiddiau yn y ddaear maent yn ffurfio ochr ogleddol y beddrod.[[cite:" + _CL + "]]"),
    ("When the tomb was whole, the capstone rested on its slabs, the long slab on the north and the slab on the south carrying its weight. The slabs of the chamber stood beneath it like the walls of a small room, and the capstone, more than five metres from end to end and close to a metre thick, was its roof.[[cite:" + _CL + "]]",
     "Pan oedd y beddrod yn gyfan, gorffwysai’r maen capan ar ei slabiau, y slab hir ar y gogledd a’r slab ar y de yn cario ei bwysau. Safai slabiau’r siambr oddi tano fel muriau ystafell fechan, a’r maen capan, dros bum metr o un pen i’r llall a bron i fetr o drwch, oedd ei tho.[[cite:" + _CL + "]]"),
    ("## What Is the Tomb at Pen-yr-Alltwen?",
     "## Beth Yw’r Beddrod ym Mhen-yr-Alltwen?"),
    ("The tomb at Pen-yr-Alltwen is a chambered tomb of a different plan. Cadw records two chambers, side by side in one monument, and both are built of large upright slabs of sandstone. The two chambers were originally covered by a large capstone.[[cite:" + _PA + "]]",
     "Mae’r beddrod ym Mhen-yr-Alltwen yn feddrod siambr o gynllun gwahanol. Mae Cadw yn cofnodi dwy siambr, yn yr un heneb, a’r ddwy wedi’u codi o slabiau mawr unionsyth o dywodfaen. Gorchuddiwyd y ddwy siambr yn wreiddiol gan faen capan mawr.[[cite:" + _PA + "]]"),
    ("Sandstone is the stone of these hills. Lewis wrote that the parish of Cilybebyll ‘is comprised in the vast mineral basin of South Wales’, and in his day its coal was carried down to Swansea on the Swansea canal.[[cite:" + _LK + "]] The builders of the tomb set great slabs of that sandstone upright to make the walls of its two chambers.[[cite:" + _PA + "]]",
     "Tywodfaen yw maen y bryniau hyn. Ysgrifennodd Lewis fod plwyf Cilybebyll ‘is comprised in the vast mineral basin of South Wales’, ac yn ei ddydd ef roedd ei lo yn cael ei gludo i lawr i Abertawe ar gamlas Abertawe.[[cite:" + _LK + "]] Gosododd adeiladwyr y beddrod slabiau mawr o’r tywodfaen hwnnw ar eu sefyll i wneud muriau ei ddwy siambr.[[cite:" + _PA + "]]"),
    ("Cadw’s summary gives no measurements for the Pen-yr-Alltwen stones, so none are given here. What it records is the plan: two chambers of upright slabs under one great cover stone. A tomb of two chambers held more than one burial place in a single monument, a design the first farmers used in tombs across Wales.[[cite:" + _PA + "]]",
     "Nid yw crynodeb Cadw yn rhoi mesuriadau ar gyfer meini Pen-yr-Alltwen, felly ni roddir dim yma. Yr hyn a gofnodir yw’r cynllun: dwy siambr o slabiau unionsyth dan un maen gorchudd mawr. Roedd beddrod dwy siambr yn dal mwy nag un man claddu mewn un heneb, cynllun a ddefnyddiodd y ffermwyr cyntaf mewn beddrodau ar draws Cymru.[[cite:" + _PA + "]]"),
    ("## Who Built the Tombs, and When?",
     "## Pwy a Gododd y Beddrodau, a Phryd?"),
    ("Both tombs belong to the Neolithic, the New Stone Age, the time of the first farmers in Wales. Cadw dates the Carn Llechart tomb to the Neolithic of about 4,400 to 2,400 BC, and the Pen-yr-Alltwen tomb to the Neolithic of about 4,400 to 2,900 BC. The evidence for those dates is archaeology: the form of the tombs, which matches the chambered tombs of the first farmers across Wales.[[cite:" + _BOTH + "]]",
     "Mae’r ddau feddrod yn perthyn i’r Oes Neolithig, Oes Newydd y Cerrig, cyfnod y ffermwyr cyntaf yng Nghymru. Mae Cadw yn dyddio beddrod Carn Llechart i’r Oes Neolithig, tua 4,400 i 2,400 CC, a beddrod Pen-yr-Alltwen i’r Oes Neolithig, tua 4,400 i 2,900 CC. Archaeoleg yw’r dystiolaeth am y dyddiadau hynny: ffurf y beddrodau, sy’n cyfateb i feddrodau siambr y ffermwyr cyntaf ar draws Cymru.[[cite:" + _BOTH + "]]"),
    ("The people who raised them were the first to farm the land of the Tawe. They built for their dead in stone, high above the valley floor: on the moorland slope below the ridge of Carn Llechart, and on the hill above Alltwen. There they set up chambers of great slabs, and the slabs are still there.[[cite:" + _BOTH + "]]",
     "Y bobl a’u cododd oedd y cyntaf i ffermio tir Tawe. Roeddent yn adeiladu i’w meirw mewn carreg, yn uchel uwchben llawr y dyffryn: ar lethr y rhostir islaw cefnen Carn Llechart, ac ar y bryn uwchben Alltwen. Yno codasant siambrau o slabiau mawr, ac mae’r slabiau yno o hyd.[[cite:" + _BOTH + "]]"),
    ("## What Do the Names Mean?",
     "## Beth Yw Ystyr yr Enwau?"),
    ("Carn, in Cymraeg (Welsh), is a cairn: a heap of rough stones raised as a tomb in the ages before Christianity, and a word often found in the names of hills, such as Carn Ingli and Carn Arthur.[[cite:m27-gpc-carn]] Edward Lhuyd, who described the hill at the end of the seventeenth century, wrote that the monument on it ‘gives denomination to the Mountain on which it is erected’: the hill took its name from the stones. He described those stones as ‘somewhat of a flat form, such as we call Lhecher’. Llech is a slab of stone, and llechau are slabs.[[cite:" + _LH + ",m13-gpc-llech]]",
     "Ystyr carn yn Gymraeg yw carnedd: pentwr o gerrig garw a godwyd fel beddrod yn yr oesoedd cyn Cristnogaeth, a gair a geir yn aml yn enwau bryniau, megis Carn Ingli a Charn Arthur.[[cite:m27-gpc-carn]] Ysgrifennodd Edward Lhuyd, a ddisgrifiodd y bryn ar ddiwedd yr ail ganrif ar bymtheg, am yr heneb arno ei bod yn ‘gives denomination to the Mountain on which it is erected’: cymerodd y bryn ei enw oddi wrth y meini. Disgrifiodd y meini hynny fel ‘somewhat of a flat form, such as we call Lhecher’. Slab o garreg yw llech, a llechau yw slabiau.[[cite:" + _LH + ",m13-gpc-llech]]"),
    ("Pen-yr-Alltwen is a plain description of the place. Pen is a head, and also the top or highest point of a thing. Allt is a hillside or a steep slope, and also a wooded slope. Gwen is the feminine form of gwyn, white or bright. Pen-yr-Alltwen is the top of the Alltwen, the head of the white hillside, and the same words make the name of the village of Alltwen below.[[cite:m18-gpc-pen,m27-gpc-allt,m16-gpc-gwyn]]",
     "Disgrifiad plaen o’r lle yw Pen-yr-Alltwen. Pen yw rhan uchaf corff, a hefyd copa neu fan uchaf peth. Allt yw ochr bryn neu lethr serth, a hefyd llechwedd coediog. Gwen yw ffurf fenywaidd gwyn, sef can neu ddisglair. Pen-yr-Alltwen yw pen yr Alltwen, copa’r llechwedd gwyn, ac mae’r un geiriau yn gwneud enw pentref Alltwen islaw.[[cite:m18-gpc-pen,m27-gpc-allt,m16-gpc-gwyn]]"),
    ("That name has a place in the literature of the Cymry. The poet David James Jones, born in Pontardawe in 1899, grew up in Alltwen across the river, and he made his bardic name by turning the name of the village round: Alltwen became Gwenallt. Twice winner of the Chair of the National Eisteddfod, he carried the name of this hillside into Cymraeg poetry.[[cite:pm-gwen-dwb,g53-swansea-gwenallt]]",
     "Mae lle i’r enw hwnnw yn llenyddiaeth y Cymry. Magwyd y bardd David James Jones, a aned ym Mhontardawe yn 1899, yn Alltwen ar draws yr afon, a gwnaeth ei enw barddol trwy droi enw’r pentref o chwith: daeth Alltwen yn Gwenallt. Enillodd Gadair yr Eisteddfod Genedlaethol ddwywaith, a chariodd enw’r llechwedd hwn i farddoniaeth Gymraeg.[[cite:pm-gwen-dwb,g53-swansea-gwenallt]]"),
    ("## The Stone Circle on Carn Llechart",
     "## Y Cylch Cerrig ar Garn Llechart"),
    ("The chambered tomb is not alone on its hill. On the same hill stands Carn Llechart stone circle, a ring cairn of the Bronze Age, raised long after the tomb by the descendants of its builders.[[cite:" + _CC + "]] It is the circle, not the tomb, that the old writers described, and their accounts give the hill its place in the antiquarian record of Wales.",
     "Nid yw’r beddrod siambr ar ei ben ei hun ar ei fryn. Ar yr un bryn saif cylch cerrig Carn Llechart, carnedd gylch o’r Oes Efydd, a godwyd ymhell ar ôl y beddrod gan ddisgynyddion ei adeiladwyr.[[cite:" + _CC + "]] Y cylch, nid y beddrod, a ddisgrifiodd yr hen awduron, a’u hadroddiadau hwy sy’n rhoi i’r bryn ei le yng nghofnod hynafiaethol Cymru."),
    ("!! mon-carn-llechart", "!! mon-carn-llechart"),
    ("Edward Lhuyd came to it in the parish of Llangyfelach for his additions to Camden’s Britannia, first printed in 1695. He wrote: ‘It is a circle of rude stones, which are somewhat of a flat form, such as we call Lhecher, disorderly pitch’d in the ground, of about seventeen or eighteen yards diameter; the highest of which now standing, is not above a yard in height. It has but one entry into it, which is about four foot wide’.[[cite:" + _LH + "]]",
     "Daeth Edward Lhuyd ato ym mhlwyf Llangyfelach ar gyfer ei ychwanegiadau at Britannia Camden, a argraffwyd gyntaf yn 1695. Ysgrifennodd: ‘It is a circle of rude stones, which are somewhat of a flat form, such as we call Lhecher, disorderly pitch’d in the ground, of about seventeen or eighteen yards diameter; the highest of which now standing, is not above a yard in height. It has but one entry into it, which is about four foot wide’.[[cite:" + _LH + "]]"),
    ("At the heart of the ring Lhuyd found a stone chest. ‘In the center of the Area, it has such a Cell or Hut, as is seen in several places of Wales, and call’d Kist vaen’, he wrote, and ‘This at Karn Lhechart is about six foot in length, and four foot wide, and has no top-stone now for a cover; but a very large one lies by, which seems to have slipt off.’[[cite:" + _LH + "]] Cist is a chest or coffer, and a cistfaen is a chest of stone.[[cite:m15-gpc-cist]] Lhuyd held that such monuments were the work of the Druids: ‘that they really are some of their Monuments, I scarce question’.[[cite:" + _LH + "]]",
     "Yng nghanol y cylch cafodd Lhuyd gist garreg. ‘In the center of the Area, it has such a Cell or Hut, as is seen in several places of Wales, and call’d Kist vaen’, ysgrifennodd, a ‘This at Karn Lhechart is about six foot in length, and four foot wide, and has no top-stone now for a cover; but a very large one lies by, which seems to have slipt off.’[[cite:" + _LH + "]] Ystyr cist yw coffr neu flwch, a chistfaen yw cist o garreg.[[cite:m15-gpc-cist]] Credai Lhuyd mai gwaith y derwyddon oedd henebion o’r fath: ‘that they really are some of their Monuments, I scarce question’.[[cite:" + _LH + "]]"),
    ("In the same passage, just before the circle, Lhuyd recorded another monument of the same parish, on Mynydd Gellionnen. It was a carved stone that ‘stood lately in the midst of a small Karn or heap of stones, but is now thrown down and broken in three or four pieces’. Its round head was ‘adorn’d with a kind of flourishing cross, like a Garden-knot’, with a man’s face and hands carved below. Of the circle he wrote that it lay ‘Not far from hence, within the same Parish’.[[cite:" + _LH + "]]",
     "Yn yr un darn, yn union cyn y cylch, cofnododd Lhuyd heneb arall yn yr un plwyf, ar Fynydd Gellionnen. Maen cerfiedig ydoedd, ac yn ôl Lhuyd ‘stood lately in the midst of a small Karn or heap of stones, but is now thrown down and broken in three or four pieces’. Roedd ei ben crwn ‘adorn’d with a kind of flourishing cross, like a Garden-knot’, ac wyneb a dwylo dyn wedi’u cerfio oddi tano. Am y cylch ysgrifennodd ei fod ‘Not far from hence, within the same Parish’.[[cite:" + _LH + "]]"),
    ("Lhuyd’s account travelled. Edward Davies, in The Mythology and Rites of the British Druids of 1809, quoted Camden’s Pembrokeshire pages, which name ‘several such circular stone monuments as that described in Carmarthenshire, by the name of Meineu Gwyr; and Kevn Llechart, in Glamorganshire’.[[cite:" + _DV + "]] In 1816 David Peter, writing in Cymraeg in his Hanes Crefydd yn Nghymru, gave the circle among the old temples of the island: ‘Yr oedd teml Carnllechart, yn mhlwyf Llangyfelach, yn sir Forganwg, oddi amgylch i gant a thri ugain troedfedd o gylched, a chromlech fawr a elwid Cistfaen yn ei chanol hi’, the temple of Carnllechart, about a hundred and sixty feet round, with a great cromlech called Cistfaen in its middle.[[cite:" + _PT + "]]",
     "Teithiodd adroddiad Lhuyd. Dyfynnodd Edward Davies, yn The Mythology and Rites of the British Druids yn 1809, dudalennau Camden ar Sir Benfro, sy’n enwi ‘several such circular stone monuments as that described in Carmarthenshire, by the name of Meineu Gwyr; and Kevn Llechart, in Glamorganshire’.[[cite:" + _DV + "]] Yn 1816 rhoddodd David Peter, yn ysgrifennu yn Gymraeg yn ei Hanes Crefydd yn Nghymru, y cylch ymhlith hen demlau’r ynys: ‘Yr oedd teml Carnllechart, yn mhlwyf Llangyfelach, yn sir Forganwg, oddi amgylch i gant a thri ugain troedfedd o gylched, a chromlech fawr a elwid Cistfaen yn ei chanol hi’.[[cite:" + _PT + "]]"),
    ("In 1847 D. Rhys Stephen, writing from Manchester to the journal Archaeologia Cambrensis, asked ‘the antiquaries of Swansea and its neighbourhood’ to send a description of Carn Llechart, ‘on the hill side, near the top ridge’. A question to the first cottager, he wrote, ‘will then put the tourist right in the way of the circle, which he will find in a state of almost perfect preservation.’[[cite:" + _ST + "]]",
     "Yn 1847 gofynnodd D. Rhys Stephen, yn ysgrifennu o Fanceinion at y cylchgrawn Archaeologia Cambrensis, i ‘the antiquaries of Swansea and its neighbourhood’ anfon disgrifiad o Garn Llechart, ‘on the hill side, near the top ridge’. Byddai cwestiwn i’r bwthynnwr cyntaf, ysgrifennodd, yn rhoi’r teithiwr ar ben y ffordd: ‘will then put the tourist right in the way of the circle, which he will find in a state of almost perfect preservation.’[[cite:" + _ST + "]]"),
    ("Charles S. Evans named it the best example of its kind in the county in The Story of Glamorgan of 1908: ‘the best example is situated in the parish of Llangyfelach, near Swansea. It is known as Carnllechart, and consists of a number of large flat stones standing upright in a circle. The circle has an entrance, and in the centre is a cist-faen or stone chest, with a flat stone as a cover. This is no doubt the grave of some great man in olden times.’[[cite:" + _EV + "]]",
     "Enwodd Charles S. Evans ef yr enghraifft orau o’i fath yn y sir yn The Story of Glamorgan yn 1908: ‘the best example is situated in the parish of Llangyfelach, near Swansea. It is known as Carnllechart, and consists of a number of large flat stones standing upright in a circle. The circle has an entrance, and in the centre is a cist-faen or stone chest, with a flat stone as a cover. This is no doubt the grave of some great man in olden times.’[[cite:" + _EV + "]]"),
    ("So the hill holds two ages of burial. Below the brow lies the chambered tomb of the first farmers, with its huge fallen capstone. Higher on the same hill stands the ring of flat slabs with its stone chest at the centre, raised by the people of the Bronze Age who came after them. Both were built for the dead, and both are of the flat stones that gave the hill its name.[[cite:" + _CL + "," + _CC + "," + _LH + "]]",
     "Felly mae’r bryn yn dal dwy oes o gladdu. Islaw’r ael gorwedd beddrod siambr y ffermwyr cyntaf, â’i faen capan anferth wedi syrthio. Yn uwch ar yr un bryn saif y cylch o slabiau gwastad â’i gist garreg yn y canol, a godwyd gan bobl yr Oes Efydd a ddaeth ar eu hôl. Codwyd y ddau ar gyfer y meirw, ac mae’r ddau o’r meini gwastad a roddodd i’r bryn ei enw.[[cite:" + _CL + "," + _CC + "," + _LH + "]]"),
    ("## The Parishes of Llangyfelach and Cilybebyll",
     "## Plwyfi Llangyfelach a Chilybebyll"),
    ("The two tombs stand in parishes with long histories of their own. Lewis wrote that in Llangyfelach, ‘About the year 990, Howel, Prince of South Wales, and his nephew Edwin, having entered the dominions of Ithel, Prince of Glamorgan, and ravaged them without mercy, were met, on their return, at a place called Cors Eineon, in this parish, by Howel, the brother of Ithel, who had suddenly raised the country in their rear’, and that the men of Glamorgan routed them and won back the plunder.[[cite:" + _LG + "]] The church of the parish is dedicated to St Cyfelach, and in Lewis’s day its coal pits and copper works gave work to thousands.[[cite:" + _LG + "]]",
     "Saif y ddau feddrod mewn plwyfi â hanes hir eu hunain. Ysgrifennodd Lewis fod yn Llangyfelach, ‘About the year 990, Howel, Prince of South Wales, and his nephew Edwin, having entered the dominions of Ithel, Prince of Glamorgan, and ravaged them without mercy, were met, on their return, at a place called Cors Eineon, in this parish, by Howel, the brother of Ithel, who had suddenly raised the country in their rear’, a bod gwŷr Morgannwg wedi’u gyrru ar ffo ac wedi ennill yr ysbail yn ôl.[[cite:" + _LG + "]] Mae eglwys y plwyf wedi’i chysegru i Sant Cyfelach, ac yn nydd Lewis rhoddai ei phyllau glo a’i gweithfeydd copr waith i filoedd.[[cite:" + _LG + "]]"),
    ("Cilybebyll, on the east bank, is a smaller parish. Lewis recorded the bridge that gave Pontardawe its name, ‘a handsome stone bridge of one arch, called Pont ar Dawe, constructed by the self-taught architect of Pont y Prydd: the span of the arch is about eighty feet’. The builder of the great bridge at Pontypridd was William Edwards.[[cite:" + _LK + ",pv-wedwards-dwb]] Lewis also recorded older burials on the hill called March Hywel in the parish, where several tumuli stood: ‘on opening one of which a platform of stone was found, exhibiting strong appearances of the action of fire; and on one side of it was an urn of unbaked clay, containing ashes, remnants of bones, and charcoal’.[[cite:" + _LK + "]]",
     "Plwyf llai yw Cilybebyll, ar y lan ddwyreiniol. Cofnododd Lewis y bont a roddodd ei henw i Bontardawe, ‘a handsome stone bridge of one arch, called Pont ar Dawe, constructed by the self-taught architect of Pont y Prydd: the span of the arch is about eighty feet’. Adeiladydd y bont fawr ym Mhontypridd oedd William Edwards.[[cite:" + _LK + ",pv-wedwards-dwb]] Cofnododd Lewis hefyd gladdedigaethau hŷn ar y bryn a elwir March Hywel yn y plwyf, lle safai sawl crug: ‘on opening one of which a platform of stone was found, exhibiting strong appearances of the action of fire; and on one side of it was an urn of unbaked clay, containing ashes, remnants of bones, and charcoal’.[[cite:" + _LK + "]]"),
    ("Those urn burials under the mounds of March Hywel belong, like the circle on Carn Llechart, to the ages after the chambered tombs. Around the two tombs of the first farmers, the hills of the Tawe kept the graves of the people who followed them.[[cite:" + _LK + "," + _CC + "]]",
     "Mae’r claddedigaethau wrnau hynny dan dwmpathau March Hywel yn perthyn, fel y cylch ar Garn Llechart, i’r oesoedd wedi’r beddrodau siambr. O amgylch dau feddrod y ffermwyr cyntaf, cadwodd bryniau Tawe feddau’r bobl a ddaeth ar eu hôl.[[cite:" + _LK + "," + _CC + "]]"),
    ("## The Great Stone Tombs of Glamorgan",
     "## Beddrodau Cerrig Mawr Morgannwg"),
    ("Carn Llechart and Pen-yr-Alltwen belong to the family of great stone tombs of Glamorgan. Evans, writing of the county’s cromlechs in 1908, named Arthur’s Stone in Gower, Yr Hen Eglwys at Marcross, the cromlechs of Creigiau, Tythegston and Cae Letwych near Coity, and the great tomb in Dyffryn Golwg between St Lythans and St Nicholas.[[cite:" + _EV + "]]",
     "Mae Carn Llechart a Phen-yr-Alltwen yn perthyn i deulu beddrodau cerrig mawr Morgannwg. Enwodd Evans, yn ysgrifennu am gromlechi’r sir yn 1908, Faen Ceti ym Mro Gŵyr, yr Hen Eglwys ym Marcroes, cromlechi Creigiau, Llandudwg a Chae Letwych ger Coety, a’r beddrod mawr yn Nyffryn Golwg rhwng Llwyneliddon a Sain Nicolas.[[cite:" + _EV + "]]"),
    ("The nearest of the great tombs of Gower, Maen Ceti, Arthur’s Stone, on Cefn Bryn, lies 16.0 miles to the south-west of Carn Llechart. To the south-east, in the Vale of Glamorgan, the tombs of Tinkinswood and St Lythans lie 29.1 and 29.9 miles from Pen-yr-Alltwen.[[cite:" + _BOTH + "]] Between the coast of Gower and the Vale, the tombs above the Tawe carry the work of the first farmers up into the hills of west Glamorgan.",
     "Mae’r agosaf o feddrodau mawr Bro Gŵyr, Maen Ceti ar Gefn Bryn, 16.0 milltir i’r de-orllewin o Garn Llechart. I’r de-ddwyrain, ym Mro Morgannwg, mae beddrodau Tinkinswood a Llwyneliddon 29.1 a 29.9 milltir o Ben-yr-Alltwen.[[cite:" + _BOTH + "]] Rhwng arfordir Gŵyr a’r Fro, mae’r beddrodau uwchben Tawe yn cario gwaith y ffermwyr cyntaf i fyny i fryniau gorllewin Morgannwg."),
    ("## The Tombs Above the Tawe Today",
     "## Y Beddrodau uwchben Tawe Heddiw"),
    ("Both tombs are scheduled monuments, protected by Cadw as places of national importance. At Carn Llechart the great capstone lies beside the slabs that once raised it, on the moorland slope below the ridge. At Pen-yr-Alltwen the upright sandstone slabs of the two chambers still mark the tomb on the hill above the village.[[cite:" + _BOTH + "]]",
     "Mae’r ddau feddrod yn henebion cofrestredig, wedi’u gwarchod gan Cadw fel mannau o bwysigrwydd cenedlaethol. Yng Ngharn Llechart mae’r maen capan mawr yn gorwedd wrth ymyl y slabiau a fu unwaith yn ei godi, ar lethr y rhostir islaw’r gefnen. Ym Mhen-yr-Alltwen mae slabiau tywodfaen unionsyth y ddwy siambr yn dal i nodi’r beddrod ar y bryn uwchben y pentref.[[cite:" + _BOTH + "]]"),
    ("The Tawe valley below them has changed beyond measure. Lewis knew it as a land of coal pits, canal and copper works, and the town of Pontardawe grew up around the bridge that he described.[[cite:" + _LK + "," + _LG + "]] Above all of it, the two tombs and the circle have kept their places on the hills for thousands of years.[[cite:" + _BOTH + "," + _CC + "]]",
     "Mae dyffryn Tawe islaw iddynt wedi newid y tu hwnt i fesur. Roedd Lewis yn ei adnabod fel gwlad pyllau glo, camlas a gweithfeydd copr, a thyfodd tref Pontardawe o amgylch y bont a ddisgrifiodd.[[cite:" + _LK + "," + _LG + "]] Uwchlaw’r cyfan, mae’r ddau feddrod a’r cylch wedi cadw eu lle ar y bryniau am filoedd o flynyddoedd.[[cite:" + _BOTH + "," + _CC + "]]"),
    ("These are the tombs of the first people to farm the valley of the Tawe. One lies on Carn Llechart, the cairn of the slabs, its huge capstone fallen on the moorland where a Bronze Age ring later rose beside it, the ring that Lhuyd measured and that Evans called the best example in Glamorgan. The other stands at Pen-yr-Alltwen, two chambers of upright sandstone on the white hillside whose name became a poet’s name. Across 2.8 miles of valley, the two tombs face each other still, raised by the ancestors of the Britons and the Cymry who have farmed, mined and sung in these hills ever since.[[cite:" + _BOTH + "," + _CC + "," + _LH + "," + _EV + "]]",
     "Dyma feddrodau’r bobl gyntaf i ffermio dyffryn Tawe. Mae un yn gorwedd ar Garn Llechart, carnedd y llechau, a’i faen capan anferth wedi syrthio ar y rhostir lle cododd cylch o’r Oes Efydd wrth ei ymyl yn ddiweddarach, y cylch a fesurodd Lhuyd ac a alwodd Evans yr enghraifft orau ym Morgannwg. Saif y llall ym Mhen-yr-Alltwen, dwy siambr o dywodfaen unionsyth ar y llechwedd gwyn y daeth ei enw yn enw bardd. Ar draws 2.8 milltir o ddyffryn, mae’r ddau feddrod yn dal i wynebu ei gilydd, wedi’u codi gan hynafiaid y Brythoniaid a’r Cymry sydd wedi ffermio, cloddio a chanu yn y bryniau hyn byth oddi ar hynny.[[cite:" + _BOTH + "," + _CC + "," + _LH + "," + _EV + "]]"),
    ("-> town-pontardawe.html | The Town of Pontardawe",
     "-> town-pontardawe.html | Tref Pontardawe"),
    ("-> town-swansea.html | The City of Swansea",
     "-> town-swansea.html | Dinas Abertawe"),
    ("-> town-neath.html | The Town of Neath",
     "-> town-neath.html | Tref Castell-nedd"),
    ("-> person-gwenallt.html | Gwenallt, Poet of Alltwen",
     "-> person-gwenallt.html | Gwenallt, Bardd Alltwen"),
    ("-> person-edward-lhuyd.html | Edward Lhuyd, Antiquary",
     "-> person-edward-lhuyd.html | Edward Lhuyd, Hynafiaethydd"),
    ("-> person-william-edwards.html | William Edwards, Bridge Builder",
     "-> person-william-edwards.html | William Edwards, Adeiladydd Pontydd"),
    ("-> place-maenceti.html | Maen Ceti, Arthur’s Stone in Gower",
     "-> place-maenceti.html | Maen Ceti ym Mro Gŵyr"),
    ("-> place-tinkinswood.html | Tinkinswood Burial Chamber",
     "-> place-tinkinswood.html | Siambr Gladdu Tinkinswood"),
    ("-> place-st-lythans-chambered-tomb.html | St Lythans Chambered Tomb",
     "-> place-st-lythans-chambered-tomb.html | Beddrod Siambr Llwyneliddon"),
    ("-> place-cromlechs-coity-tythegston-creigiau.html | The Cromlechs of Coity, Tythegston and Creigiau",
     "-> place-cromlechs-coity-tythegston-creigiau.html | Cromlechi Coety, Llandudwg a Chreigiau"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
])

PLACES = [
    ("carn-llechart-and-pen-yr-alltwen", "Carn Llechart and Pen-yr-Alltwen: Tombs Above the Tawe", "Carn Llechart a Phen-yr-Alltwen: Beddrodau uwchben Tawe", "ancient", 51.73990, -3.88902,
     "Neolithic", "dolmen", "",
     "Two Neolithic chambered tombs either side of the Tawe valley at Pontardawe: a huge fallen capstone near Carn Llechart and a two-chambered tomb at Pen-yr-Alltwen above Alltwen.",
     "Dau feddrod siambr Neolithig bob ochr i ddyffryn Tawe ym Mhontardawe: maen capan anferth wedi syrthio ger Carn Llechart a beddrod dwy siambr ym Mhen-yr-Alltwen uwchben Alltwen."),
]

PHOTOS = {
 "carn-llechart-and-pen-yr-alltwen": ("Burial Chamber at Carn Llechart - geograph.org.uk - 3695958.jpg", "The burial chamber near Carn Llechart with its great capstone, above the Tawe valley", "Y siambr gladdu ger Carn Llechart a’i maen capan mawr, uwchben cwm Tawe", "John Finch, CC BY-SA 2.0"),
}
