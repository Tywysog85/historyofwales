"""The fuller place pages, monuments of Wales, batch 25, part 48 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled monuments of Brycheiniog: Gwernvale Chambered
Cairn by Crickhowell (BR016) and Garn Coch, Llangattock (BR028), two long cairns of the early Neolithic on either side
of the Usk, and Bailey Bach Round Cairn and Cist, Honddu Isaf (BR207), a stone cist in the hills north of Brecon. Page
id "gwernvale-garn-coch-and-bailey-bach", pinned at Gwernvale.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night25.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: O. G. S. Crawford, The Long Barrows of the Cotswolds (1925), pp. 52 (Carn Goch, quoting the
Gentleman's Magazine of 1847), 59-60 (Gwernvale, quoting Theophilus Jones's History of Brecknock, vol. ii, 1809, p. 435,
and Sir Richard Colt Hoare's unpublished diary of 1803) and 147-148 (Arthur's Stone, Dorstone); Samuel Lewis, A
Topographical Dictionary of Wales (1834), 'Crickhowel', 'Llangattock' and 'Merthyr-Cynog'. Britnell and Savory's 1984
report on Gwernvale is named only for what the site already says of it (key m46-britnell1984).
Care taken: Jones's year for the opening (1804) and Hoare's diary date (26 May 1803) are each kept to their writer.
Crawford's orientation of the Gwernvale chamber (north-east to south-west) and Cadw's of the cairn (north-west to
south-east) are each given as their own. The 1847 report of bones in Llangattock Park is told as Crawford's reading
('presumably refers'), and the 1874 investigation as Cadw records it; the two are not merged. Crawford's capstone on
the south-east side of Garn Coch and Cadw's slab on the east side are each kept to their source. Bailey Bach has no
old account found, so it is told from Cadw's record and the country round it; the name 'Bailey' is not explained.
Crawford's remarks on rubbish in the Gwernvale chamber and on local interest are left out.
Distances from lat/lon (Cadw: Gwernvale 51.86599, -3.14710; Garn Coch 51.85244, -3.14505; Bailey Bach 52.04333,
-3.41508; page 46: Penywyrlod 51.97602, -3.23813; Ty-Isaf 51.95398, -3.19182; site places: Crickhowell Castle 51.85724,
-3.13764; Crug Hywel 51.8792, -3.1265; Tretower 51.884, -3.186; Brecon 51.947, -3.391; Merthyr Cynog 52.032, -3.483):
Gwernvale to Garn Coch 0.9 miles S; Gwernvale to Crickhowell Castle 0.7 SE; to Crug Hywel 1.3 NE; to Tretower 2.1 NW;
to Ty-Isaf 6.4 NNW; to Penywyrlod 8.5 NNW; to Brecon 11.8 WNW; to Bailey Bach 16.7 NW; Garn Coch to Crickhowell Castle
0.5 NE; Bailey Bach to Brecon 6.7 S; to Merthyr Cynog 3.0 WSW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only
for sizes and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources
have the prefix m48-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_CRAW = "O. G. S. Crawford, The Long Barrows of the Cotswolds (Gloucester, 1925)"
_CRAWBY = ("O. G. S. Crawford (scan on the Internet Archive)", "O. G. S. Crawford (sgan ar yr Internet Archive)")
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")

_CG = "m48-cadw-gwernvale"
_CC = "m48-cadw-garncoch"
_CB = "m48-cadw-baileybach"
_KG = "m48-crawford-gwernvale"
_KC = "m48-crawford-carngoch"
_KA = "m48-crawford-arthursstone"
_LC = "m48-lewis-crickhowel"
_LL = "m48-lewis-llangattock"
_LM = "m48-lewis-merthyrcynog"
_BS = "m46-britnell1984"
_ALL = _CG + "," + _CC + "," + _CB


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CG] = src(
    "Cadw: BR016", "Cadw: BR016", "Gwernvale Chambered Cairn, Crickhowell, scheduled monument BR016", *_CADW,
    "Cadw’s description: a chambered long cairn of the early Neolithic, partly excavated before the realignment of the A40 in 1977–78. A stone-built long cairn, trapezoidal, 45 m long, aligned north-west to south-east, with four stone-built chambers entered from the sides, three from the south side and one from the north; a forecourt defined by horns at the south-east end, with a false portal stone. Radiocarbon dates show use for around 500 years, from 3750 BC to 3200 BC. Below the cairn were a settlement, pits, traces of small structures and artefacts, among them a fragment of a polished stone axe, and cereal grains in the buried soil; earlier still, microliths of the late Mesolithic show the site was used between 5900 and 5600 BC.",
    "Disgrifiad Cadw: carnedd hir siambrog o’r cyfnod Neolithig cynnar, a gloddiwyd yn rhannol cyn ailosod llwybr yr A40 yn 1977–78. Carnedd hir o gerrig, ar ffurf trapesiwm, 45 m o hyd, yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain, â phedair siambr o gerrig a gyrhaeddid o’r ochrau, tair o’r ochr ddeheuol ac un o’r ogleddol; blaengwrt wedi’i ffurfio gan gyrn yn y pen de-ddwyreiniol, a maen porth ffug. Mae dyddiadau radiocarbon yn dangos defnydd am tua 500 mlynedd, o 3750 CC i 3200 CC. O dan y garnedd roedd anheddiad, pydewau, olion adeiladau bach ac arteffactau, yn eu plith ddarn o fwyell garreg wedi’i llathru, a gronynnau grawn yn y pridd claddedig; yn gynharach fyth, mae microlithau o’r cyfnod Mesolithig hwyr yn dangos bod y safle wedi’i ddefnyddio rhwng 5900 a 5600 CC.",
    url=_AM + "129872-gwernvale-chambered-cairn-crickhowell")
CITES[_CC] = src(
    "Cadw: BR028", "Cadw: BR028", "Garn Coch, Llangattock, scheduled monument BR028", *_CADW,
    "Cadw’s description: a chambered long cairn of the early Neolithic, now denuded to a roughly circular mound 17 m across and 1.7 m high at the centre. A horizontal slab on the east side may be the capstone of a central chamber, and two more stones lie on the west side. The site was investigated in 1874, when an adult male inhumation and traces of charcoal were found.",
    "Disgrifiad Cadw: carnedd hir siambrog o’r cyfnod Neolithig cynnar, sydd bellach wedi’i herydu’n dwmpath crwn bras 17 m ar draws ac 1.7 m o uchder yn y canol. Gall slab llorweddol ar yr ochr ddwyreiniol fod yn faen capan siambr ganolog, ac mae dau faen arall ar yr ochr orllewinol. Archwiliwyd y safle yn 1874, pan gafwyd claddedigaeth gorff dyn mewn oed ac olion siarcol.",
    url=_AM + "129703-garn-coch-llangattock")
CITES[_CB] = src(
    "Cadw: BR207", "Cadw: BR207", "Bailey Bach Round Cairn and Cist, Honddu Isaf, scheduled monument BR207", *_CADW,
    "Cadw’s description: a stone cist in a round cairn, probably of the Bronze Age, at the end of a ridge in upland open moorland. The mound is amorphous and may be partly natural, 42 m east–west by 14 m north–south. The cist is formed by two upright slabs beneath an enormous capstone 2.65 m long, 1.35 m wide and up to 0.4 m thick; its north edge rests on the ground and its south end on the uprights, making a small cist or chamber 1.5 m by 1 m.",
    "Disgrifiad Cadw: cist garreg mewn carnedd gron, o’r Oes Efydd yn ôl pob tebyg, ym mhen crib ar rostir agored yr ucheldir. Mae’r twmpath yn ddi-siâp ac efallai’n rhannol naturiol, 42 m o’r dwyrain i’r gorllewin wrth 14 m o’r gogledd i’r de. Ffurfir y gist gan ddau slab unionsyth dan faen capan enfawr 2.65 m o hyd, 1.35 m o led a hyd at 0.4 m o drwch; mae ei ymyl ogleddol yn gorffwys ar y ddaear a’i ben deheuol ar y slabiau unionsyth, gan wneud cist neu siambr fach 1.5 m wrth 1 m.",
    url=_AM + "128076-bailey-bach-round-cairn-and-cist-honddu-isaf")
CITES[_KG] = src(
    "Crawford 1925, pp. 59–60", "Crawford 1925, tt. 59–60", _CRAW + ", pp. 59–60 (Gwernvale)", *_CRAWBY,
    "Crawford quotes Theophilus Jones, History of the County of Brecknock, vol. ii (1809), p. 435, on the cromlech ‘immediately opposite Gwernvale, about half-a-mile from Crickhowell’, a ‘huge tablet of unhewn stone mounted upon five supporters’, and ‘the experiment in 1804’; and Sir Richard Colt Hoare’s unpublished diary for Saturday 26 May 1803, ‘opening a cromlech or kistvaen adjoining the turnpike road near Crickhowell and opposite the house of Mr. Everett’, the upper stone ‘measuring ten feet in length’. Crawford describes the chamber as he found it: about eight upright slabs about 5 feet high, a polygonal plan, the entrance on the south-west flanked by two uprights, the capstone gone. Height above O.D. 253 feet.",
    "Mae Crawford yn dyfynnu Theophilus Jones, History of the County of Brecknock, cyf. ii (1809), t. 435, am y gromlech ‘immediately opposite Gwernvale, about half-a-mile from Crickhowell’, ‘huge tablet of unhewn stone mounted upon five supporters’, ac ‘the experiment in 1804’; a dyddiadur anghyhoeddedig Syr Richard Colt Hoare am ddydd Sadwrn 26 Mai 1803, ‘opening a cromlech or kistvaen adjoining the turnpike road near Crickhowell and opposite the house of Mr. Everett’, a’r maen uchaf yn ‘measuring ten feet in length’. Mae Crawford yn disgrifio’r siambr fel y’i cafodd: tua wyth slab unionsyth tua 5 troedfedd o uchder, cynllun amlochrog, y fynedfa ar y de-orllewin rhwng dau faen unionsyth, a’r maen capan wedi mynd. Uchder uwchben y môr 253 troedfedd.",
    url=_IA + "in.ernet.dli.2015.283470")
CITES[_KC] = src(
    "Crawford 1925, p. 52", "Crawford 1925, t. 52", _CRAW + ", p. 52 (Carn Goch, Llangattock)", *_CRAWBY,
    "Crawford quotes the Gentleman’s Magazine, 1847, pt. 2, p. 526, on workmen clearing ‘a large heap of stones in Llangattock Park, the seat of his Grace the Duke of Beaufort’, who met with ‘a cist or cromlech, consisting of four rude stones put up in the ground on their edges, while a fifth covers the top’, with human bones; the interior ‘8 feet 6 inches long, 4 feet wide, reduced to 3 feet 10 inches at the other end, and 2 feet 2 inches high’. He took the account to refer ‘presumably’ to the site marked Garn Goch on the Ordnance Survey map, and visited it on 17 August 1924 with Dr Mortimer Wheeler, Director of the National Museum of Wales: ‘we agreed that the cairn was a long one of the same type as the other Brecknockshire examples’. Height above O.D. between 270 and 300 feet.",
    "Mae Crawford yn dyfynnu’r Gentleman’s Magazine, 1847, rhan 2, t. 526, am weithwyr yn clirio ‘a large heap of stones in Llangattock Park, the seat of his Grace the Duke of Beaufort’, a ddaeth ar draws ‘a cist or cromlech, consisting of four rude stones put up in the ground on their edges, while a fifth covers the top’, ag esgyrn dynol; y tu mewn yn ‘8 feet 6 inches long, 4 feet wide, reduced to 3 feet 10 inches at the other end, and 2 feet 2 inches high’. Barnodd fod yr hanes ‘presumably’ yn cyfeirio at y safle a nodir yn Garn Goch ar fap yr Arolwg Ordnans, ac ymwelodd ag ef ar 17 Awst 1924 gyda Dr Mortimer Wheeler, Cyfarwyddwr Amgueddfa Genedlaethol Cymru: ‘we agreed that the cairn was a long one of the same type as the other Brecknockshire examples’. Uchder uwchben y môr rhwng 270 a 300 troedfedd.",
    url=_IA + "in.ernet.dli.2015.283470")
CITES[_KA] = src(
    "Crawford 1925, pp. 147–148", "Crawford 1925, tt. 147–148", _CRAW + ", pp. 147–148 (Arthur’s Stone, Dorstone)", *_CRAWBY,
    "Of Arthur’s Stone, the chambered long barrow at Dorstone in Herefordshire, Crawford writes that ‘the plan of the chamber resembles that at Gwernvale (Brecknockshire), Hengwm (Merionethshire), and some of the Gloucestershire examples, but at Gwernvale the capstone is now gone.’",
    "Am Arthur’s Stone, yr hirgrug siambrog yn Dorstone yn swydd Henffordd, mae Crawford yn ysgrifennu ‘the plan of the chamber resembles that at Gwernvale (Brecknockshire), Hengwm (Merionethshire), and some of the Gloucestershire examples, but at Gwernvale the capstone is now gone.’",
    url=_IA + "in.ernet.dli.2015.283470")
CITES[_LC] = src(
    "Lewis 1834, ‘Crickhowel’", "Lewis 1834, ‘Crickhowel’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Crickhowel’", *_LEWBY,
    "‘This place derives its name from an ancient British fortress, called Crug Hywel, situated at the distance of about two miles to the north-north-east of it.’ The town stood ‘on the high road from London to Milford Haven, 13 miles (S. E.) from Brecknock’.",
    "‘This place derives its name from an ancient British fortress, called Crug Hywel, situated at the distance of about two miles to the north-north-east of it.’ Safai’r dref ‘on the high road from London to Milford Haven, 13 miles (S. E.) from Brecknock’.",
    url=_IA + "topographicaldic11lewi")
CITES[_LL] = src(
    "Lewis 1834, ‘Llangattock’", "Lewis 1834, ‘Llangattock’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llangattock (Llan-Gatwg)’", *_LEWBY,
    "The parish ‘derives its name from the dedication of its church to St. Catwg, or Cadoc the Wise, an eminent British saint, who flourished in the sixth century. It is pleasantly situated on the southern bank of the river Usk, and immediately opposite to the town of Crickhowel, with which it is connected by a handsome stone bridge of thirteen arches.’ The living was in the patronage of the Duke of Beaufort.",
    "Mae’r plwyf yn ‘derives its name from the dedication of its church to St. Catwg, or Cadoc the Wise, an eminent British saint, who flourished in the sixth century. It is pleasantly situated on the southern bank of the river Usk, and immediately opposite to the town of Crickhowel, with which it is connected by a handsome stone bridge of thirteen arches.’ Roedd y fywoliaeth yn nawdd Dug Beaufort.",
    url=_IA + "topographicaldic12lewi")
CITES[_LM] = src(
    "Lewis 1834, ‘Merthyr-Cynog’", "Lewis 1834, ‘Merthyr-Cynog’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Merthyr-Cynog’", *_LEWBY,
    "The parish comprised ‘the hamlets of Upper Dyfryn Honddu, Lower Dyfryn Honddu, Yscir-Vawr, and Yscir-Vechan’. ‘The name, signifying “Cynog the Martyr,” is derived from the erection of a church to the honour of Cynog, son of Brychan Brycheiniog, who is said to have been murdered on a mountain called the Van, in this parish, towards the close of the fifth century.’ The parish lay ‘principally between the rivers Yscir and Honddu’; its ‘surface is chiefly mountainous’, and ‘the right of common forms a very important object to the occupiers of small farms on the hills’, who ‘depend greatly on the rearing of their flocks’.",
    "Roedd y plwyf yn cynnwys ‘the hamlets of Upper Dyfryn Honddu, Lower Dyfryn Honddu, Yscir-Vawr, and Yscir-Vechan’. ‘The name, signifying “Cynog the Martyr,” is derived from the erection of a church to the honour of Cynog, son of Brychan Brycheiniog, who is said to have been murdered on a mountain called the Van, in this parish, towards the close of the fifth century.’ Gorweddai’r plwyf ‘principally between the rivers Yscir and Honddu’; roedd ei ‘surface is chiefly mountainous’, ac roedd ‘the right of common forms a very important object to the occupiers of small farms on the hills’, a oedd yn ‘depend greatly on the rearing of their flocks’.",
    url=_IA + "topographicaldic12lewi")


LONG["gwernvale-garn-coch-and-bailey-bach"] = _page([
    ("Three monuments of Brycheiniog are told together on this page. Gwernvale is a long cairn of the first farmers beside the road on the western edge of Crickhowell, where the tomb was raised on ground that hunters had used about two thousand years before. Garn Coch lies 0.9 miles to the south, over the Usk at Llangattock, a long cairn worn down to a round heap of stones. Bailey Bach lies far to the north-west, in the hills above the Honddu north of Brecon: a stone cist under one enormous capstone, from the Bronze Age that followed. Together they carry the story of this country from the last hunters to the farmers who buried their dead in stone.[[cite:" + _ALL + "]]",
     "Adroddir hanes tair heneb o Frycheiniog gyda’i gilydd ar y dudalen hon. Carnedd hir o eiddo’r ffermwyr cyntaf yw Gwernvale, wrth y ffordd ar ymyl orllewinol Crucywel, lle codwyd y beddrod ar dir y bu helwyr yn ei ddefnyddio tua dwy fil o flynyddoedd ynghynt. Mae Garn Goch 0.9 milltir i’r de, dros afon Wysg yn Llangatwg, carnedd hir sydd wedi treulio’n bentwr crwn o gerrig. Mae Bailey Bach ymhell i’r gogledd-orllewin, yn y bryniau uwchben Honddu i’r gogledd o Aberhonddu: cist garreg dan un maen capan enfawr, o’r Oes Efydd a ddaeth wedyn. Gyda’i gilydd maent yn cario hanes y wlad hon o’r helwyr olaf hyd at y ffermwyr a gladdai eu meirw mewn carreg.[[cite:" + _ALL + "]]"),
    ("|| Kind | Two chambered long cairns of the early Neolithic and a Bronze Age cist in a round cairn[[cite:" + _ALL + "]]",
     "|| Math | Dwy garnedd hir siambrog o’r cyfnod Neolithig cynnar a chist o’r Oes Efydd mewn carnedd gron[[cite:" + _ALL + "]]"),
    ("|| Monuments | Gwernvale Chambered Cairn, Crickhowell (BR016); Garn Coch, Llangattock (BR028); Bailey Bach Round Cairn and Cist, Honddu Isaf (BR207)[[cite:" + _ALL + "]]",
     "|| Henebion | Carnedd Siambrog Gwernvale, Crucywel (BR016); Garn Goch, Llangatwg (BR028); Carnedd Gron a Chist Bailey Bach, Honddu Isaf (BR207)[[cite:" + _ALL + "]]"),
    ("|| Where | The Usk valley at Crickhowell and Llangattock, and the hills of the Honddu north of Brecon, Brycheiniog (Powys)[[cite:" + _ALL + "]]",
     "|| Ble | Dyffryn Wysg yng Nghrucywel a Llangatwg, a bryniau Honddu i’r gogledd o Aberhonddu, Brycheiniog (Powys)[[cite:" + _ALL + "]]"),
    ("|| Sizes | Gwernvale 45 m long; Garn Coch 17 m across; Bailey Bach capstone 2.65 m long (Cadw)[[cite:" + _ALL + "]]",
     "|| Maint | Gwernvale 45 m o hyd; Garn Goch 17 m ar draws; maen capan Bailey Bach 2.65 m o hyd (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Dates | Gwernvale used c. 3750–3200 BC; hunters’ flints below it 5900–5600 BC; Bailey Bach probably Bronze Age (Cadw)[[cite:" + _CG + "," + _CB + "]]",
     "|| Dyddiadau | Gwernvale yn cael ei ddefnyddio tua 3750–3200 CC; fflintiau helwyr oddi tano 5900–5600 CC; Bailey Bach o’r Oes Efydd yn ôl pob tebyg (Cadw)[[cite:" + _CG + "," + _CB + "]]"),
    ("|| Digs | Gwernvale opened 1803 (Colt Hoare) and dug 1977–78; Garn Coch investigated 1874[[cite:" + _KG + "," + _CG + "," + _CC + "]]",
     "|| Cloddio | Gwernvale wedi’i agor 1803 (Colt Hoare) a’i gloddio 1977–78; Garn Goch wedi’i harchwilio 1874[[cite:" + _KG + "," + _CG + "," + _CC + "]]"),

    ("## Where Do These Three Monuments Lie?",
     "## Ble Mae’r Tair Heneb Hyn?"),
    ("The Usk runs east past Crickhowell between the Black Mountains and the limestone hills of Llangattock. Crickhowell stands on its northern bank, and Llangattock faces it across the river. Samuel Lewis, writing in 1834, described Llangattock as ‘pleasantly situated on the southern bank of the river Usk, and immediately opposite to the town of Crickhowel, with which it is connected by a handsome stone bridge of thirteen arches.’ Crickhowell itself, he wrote, stood ‘on the high road from London to Milford Haven’.[[cite:" + _LL + "," + _LC + "]]",
     "Mae afon Wysg yn llifo tua’r dwyrain heibio i Grucywel rhwng y Mynyddoedd Duon a bryniau calchfaen Llangatwg. Saif Crucywel ar ei glan ogleddol, ac mae Llangatwg yn ei wynebu dros yr afon. Disgrifiodd Samuel Lewis, wrth ysgrifennu yn 1834, Langatwg fel lle ‘pleasantly situated on the southern bank of the river Usk, and immediately opposite to the town of Crickhowel, with which it is connected by a handsome stone bridge of thirteen arches.’ Safai Crucywel ei hun, meddai, ‘on the high road from London to Milford Haven’.[[cite:" + _LL + "," + _LC + "]]"),
    ("Gwernvale lies on that old high road, the A40, on the north side of the valley, 0.7 miles north-west of Crickhowell Castle and about 253 feet above the sea by Crawford’s measure. Garn Coch lies 0.9 miles south of it, on the Llangattock side of the river, between 270 and 300 feet up, and 0.5 miles south-west of the castle. Above them to the north-east rises Crug Hywel, the hillfort on the mountain 1.3 miles from Gwernvale, which gave the town its name. Tretower lies 2.1 miles north-west of Gwernvale, up the valley of the Rhiangoll.[[cite:" + _KG + "," + _KC + "," + _LC + "]]",
     "Mae Gwernvale ar yr hen ffordd fawr honno, yr A40, ar ochr ogleddol y dyffryn, 0.7 milltir i’r gogledd-orllewin o Gastell Crucywel a thua 253 troedfedd uwchben y môr yn ôl mesur Crawford. Mae Garn Goch 0.9 milltir i’r de ohoni, ar ochr Llangatwg i’r afon, rhwng 270 a 300 troedfedd i fyny, a 0.5 milltir i’r de-orllewin o’r castell. Uwch eu pennau i’r gogledd-ddwyrain mae Crug Hywel, y fryngaer ar y mynydd 1.3 milltir o Gwernvale, a roddodd ei henw i’r dref. Mae Tretŵr 2.1 milltir i’r gogledd-orllewin o Gwernvale, i fyny dyffryn Rhiangoll.[[cite:" + _KG + "," + _KC + "," + _LC + "]]"),
    ("Bailey Bach lies in a different country altogether, 16.7 miles north-west of Gwernvale and 6.7 miles north of Brecon. It stands at the end of a ridge in open moorland in the community of Honddu Isaf, which takes its name from the River Honddu, the river that runs south to meet the Usk at Brecon, Aberhonddu, the mouth of the Honddu. The village of Merthyr Cynog lies 3.0 miles to the west-south-west, and beyond these hills to the north rises Mynydd Epynt.[[cite:" + _CB + "," + _LM + "]]",
     "Mae Bailey Bach mewn gwlad hollol wahanol, 16.7 milltir i’r gogledd-orllewin o Gwernvale a 6.7 milltir i’r gogledd o Aberhonddu. Saif ym mhen crib ar rostir agored yng nghymuned Honddu Isaf, sy’n cymryd ei henw o afon Honddu, yr afon sy’n llifo tua’r de i gwrdd ag Wysg yn Aberhonddu, aber yr Honddu. Mae pentref Merthyr Cynog 3.0 milltir i’r gorllewin-dde-orllewin, a thu hwnt i’r bryniau hyn i’r gogledd mae Mynydd Epynt yn codi.[[cite:" + _CB + "," + _LM + "]]"),

    ("## What Do the Names Mean?",
     "## Beth Yw Ystyr yr Enwau?"),
    ("Gwernvale takes its name from the house across the road from the tomb. Theophilus Jones placed the cromlech ‘immediately opposite Gwernvale, about half-a-mile from Crickhowell’, and Crawford in the 1920s found it ‘opposite the entrance drive to Gwernvale House’. The first part of the name is the Cymraeg word gwern, the alder or the alder marsh, the tree of wet ground beside rivers, joined to the English word vale.[[cite:" + _KG + "]]",
     "Mae Gwernvale yn cymryd ei henw o’r tŷ ar draws y ffordd o’r beddrod. Gosododd Theophilus Jones y gromlech ‘immediately opposite Gwernvale, about half-a-mile from Crickhowell’, a chafodd Crawford hi yn y 1920au ‘opposite the entrance drive to Gwernvale House’. Rhan gyntaf yr enw yw’r gair Cymraeg gwern, y wernen neu’r gors wern, coeden y tir gwlyb ar lan afonydd, wedi’i uno â’r gair Saesneg vale.[[cite:" + _KG + "]]"),
    ("Garn Coch is a plain Cymraeg name: carn is a cairn, a heap of stones, and coch is red, so the name means the red cairn. Cadw writes it Garn Coch; the Ordnance Survey map marked the site Garn Goch, and Crawford headed his account Carn Goch. Bailey Bach carries the Cymraeg word bach, small. Crickhowell is Crucywel, ‘Hywel’s mound’, and Lewis wrote that the town ‘derives its name from an ancient British fortress, called Crug Hywel’. Llangattock is Llangatwg, the church of Catwg: Lewis named its saint as ‘St. Catwg, or Cadoc the Wise, an eminent British saint, who flourished in the sixth century.’ Merthyr Cynog, in Lewis’s words, means ‘Cynog the Martyr’, from the church raised in honour of ‘Cynog, son of Brychan Brycheiniog’.[[cite:" + _KC + "," + _LC + "," + _LL + "," + _LM + "]]",
     "Enw Cymraeg plaen yw Garn Goch: carn yw pentwr o gerrig, a choch yw’r lliw, felly ystyr yr enw yw’r garn goch. Mae Cadw yn ei ysgrifennu’n Garn Coch; nododd map yr Arolwg Ordnans y safle’n Garn Goch, a rhoddodd Crawford y pennawd Carn Goch i’w hanes. Mae Bailey Bach yn cario’r gair Cymraeg bach. Crucywel yw ‘crug Hywel’, ac ysgrifennodd Lewis fod y dref yn ‘derives its name from an ancient British fortress, called Crug Hywel’. Llangatwg yw eglwys Catwg: enwodd Lewis ei sant fel ‘St. Catwg, or Cadoc the Wise, an eminent British saint, who flourished in the sixth century.’ Mae Merthyr Cynog, yng ngeiriau Lewis, yn golygu ‘Cynog the Martyr’, o’r eglwys a godwyd er anrhydedd i ‘Cynog, son of Brychan Brycheiniog’.[[cite:" + _KC + "," + _LC + "," + _LL + "," + _LM + "]]"),

    ("## Who Was at Gwernvale Before the Tomb?",
     "## Pwy Oedd yn Gwernvale Cyn y Beddrod?"),
    ("The ground at Gwernvale is older than the tomb. Under the cairn the diggers of 1977 and 1978 found microliths, the tiny worked flints that hunters set into arrows and spears, and Cadw dates them to the late Mesolithic: people used this spot above the Usk between 5900 and 5600 BC. These were hunters and gatherers, who lived by the forest and the river long before any field was sown in Wales.[[cite:" + _CG + "]]",
     "Mae’r tir yn Gwernvale yn hŷn na’r beddrod. O dan y garnedd cafodd cloddwyr 1977 a 1978 ficrolithau, y cerrig fflint bach wedi’u naddu a osodai helwyr yn eu saethau a’u gwaywffyn, ac mae Cadw yn eu dyddio i’r cyfnod Mesolithig hwyr: defnyddiai pobl y fan hon uwchben Wysg rhwng 5900 a 5600 CC. Helwyr a chasglwyr oedd y rhain, a oedd yn byw ar y goedwig a’r afon ymhell cyn hau unrhyw gae yng Nghymru.[[cite:" + _CG + "]]"),
    ("After them came the first farmers. Beneath the cairn lay the traces of their settlement: pits, the remains of small structures, and the things they used and dropped, among them a fragment of a polished stone axe, the tool that cleared the woods. In the old soil buried under the cairn were cereal grains, the proof that these people had corn. Their tomb was raised on the very ground where they had lived and worked.[[cite:" + _CG + "]]",
     "Ar eu holau daeth y ffermwyr cyntaf. O dan y garnedd roedd olion eu hanheddiad: pydewau, gweddillion adeiladau bach, a’r pethau a ddefnyddient ac a ollyngent, yn eu plith ddarn o fwyell garreg wedi’i llathru, yr offeryn a gliriodd y coed. Yn yr hen bridd a gladdwyd dan y garnedd roedd gronynnau grawn, y prawf bod gan y bobl hyn ŷd. Codwyd eu beddrod ar yr union dir lle buont yn byw ac yn gweithio.[[cite:" + _CG + "]]"),

    ("## How Was Gwernvale Built?",
     "## Sut y Codwyd Gwernvale?"),
    ("Gwernvale is a stone-built long cairn, trapezoidal in plan and 45 metres long, aligned north-west to south-east. At the south-east end two horns of stone curve out to frame a forecourt, and in that forecourt stands a false portal stone, a doorway that leads nowhere. The real way in lay along the sides. Four stone-built chambers stood within the cairn, three entered from the south side and one from the north. Cadw counts it among the chambered long cairns of the early Neolithic.[[cite:" + _CG + "]]",
     "Carnedd hir wedi’i chodi o gerrig yw Gwernvale, ar ffurf trapesiwm yn ei chynllun a 45 metr o hyd, yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain. Yn y pen de-ddwyreiniol mae dau gorn o gerrig yn crymu allan i fframio blaengwrt, ac yn y blaengwrt hwnnw saif maen porth ffug, drws nad yw’n arwain i unman. Ar hyd yr ochrau yr oedd y ffordd i mewn go iawn. Safai pedair siambr o gerrig o fewn y garnedd, tair a gyrhaeddid o’r ochr ddeheuol ac un o’r ogleddol. Mae Cadw yn ei chyfrif ymysg carneddau hir siambrog y cyfnod Neolithig cynnar.[[cite:" + _CG + "]]"),
    ("That plan of horns, forecourt, false portal and side chambers belongs to the family of tombs found round the Black Mountains and across the Severn: Britnell and Savory placed Gwernvale and Penywyrlod near Talgarth together in the Cotswold-Severn family. How that family was built is told on the page for the long barrows of Talgarth and Llangors. Gwernvale is one of its clearest members, because its plan was recorded in the dig before the road was realigned.[[cite:" + _BS + "," + _CG + "]]",
     "Mae’r cynllun hwnnw o gyrn, blaengwrt, porth ffug a siambrau ochr yn perthyn i’r teulu o feddrodau a geir o amgylch y Mynyddoedd Duon a thros afon Hafren: gosododd Britnell a Savory Gwernvale a Phen-y-wyrlod ger Talgarth gyda’i gilydd yn nheulu Cotswold-Hafren. Adroddir sut y codwyd y teulu hwnnw ar dudalen hirgrugiau Talgarth a Llan-gors. Mae Gwernvale yn un o’i aelodau cliriaf, am fod ei chynllun wedi’i gofnodi yn y cloddio cyn i’r ffordd gael llwybr newydd.[[cite:" + _BS + "," + _CG + "]]"),

    ("## How Long Was Gwernvale Used?",
     "## Am Ba Hyd y Defnyddiwyd Gwernvale?"),
    ("Radiocarbon dates from the dig show that the tomb was in use for around 500 years, from 3750 BC to 3200 BC. Five centuries is roughly the span from the Laws in Wales Acts of 1535 and 1542 to the present day. Through all that time the families of the Usk valley kept coming back to the same cairn, opening its side chambers and laying their dead within. A tomb like this was the work of a whole community, and it held that community’s memory across many generations.[[cite:" + _CG + "]]",
     "Mae dyddiadau radiocarbon o’r cloddio yn dangos bod y beddrod yn cael ei ddefnyddio am tua 500 mlynedd, o 3750 CC i 3200 CC. Mae pum canrif tua’r un rhychwant â’r amser o Ddeddfau Cyfreithiau yng Nghymru 1535 a 1542 hyd heddiw. Drwy’r holl amser hwnnw daliai teuluoedd dyffryn Wysg i ddod yn ôl at yr un garnedd, gan agor ei siambrau ochr a gosod eu meirw ynddynt. Gwaith cymuned gyfan oedd beddrod fel hwn, ac roedd yn dal cof y gymuned honno ar draws llawer cenhedlaeth.[[cite:" + _CG + "]]"),

    ("## What Did Theophilus Jones See?",
     "## Beth a Welodd Theophilus Jones?"),
    ("Theophilus Jones, the historian of Brecknockshire, described the tomb in the second volume of his History of the County of Brecknock in 1809. He called it a cromlech, and wrote that ‘one end of which adjoined the Brecon turnpike road on the south side’. It ‘consisted as usual of a huge tablet of unhewn stone mounted upon five supporters pitched edgewise in the ground, the superincumbent stone or cover inclining to the south and open in the front to the north’. It stood ‘on a high mound, long overrun with brushwood and brambles’.[[cite:" + _KG + "]]",
     "Disgrifiodd Theophilus Jones, hanesydd Sir Frycheiniog, y beddrod yn ail gyfrol ei History of the County of Brecknock yn 1809. Galwodd ef yn gromlech, gan ysgrifennu ‘one end of which adjoined the Brecon turnpike road on the south side’. Yn ei eiriau ef, ‘it consisted as usual of a huge tablet of unhewn stone mounted upon five supporters pitched edgewise in the ground, the superincumbent stone or cover inclining to the south and open in the front to the north’. Safai ‘on a high mound, long overrun with brushwood and brambles’.[[cite:" + _KG + "]]"),
    ("Jones saw that the road had changed the place. Stones had been ‘placed edgewise also round what is now almost a semi-circle’, and he was ‘inclined to think that the appearance of the spot was materially altered by the intersection of the highway’. He thought that the road workmen had already dug under the cromlech before ‘our attempt’, and of the opening of the tomb he wrote only that ‘the experiment in 1804 proved nothing either way’. Jones gave the year as 1804.[[cite:" + _KG + "]]",
     "Gwelodd Jones fod y ffordd wedi newid y lle. Roedd cerrig wedi’u ‘placed edgewise also round what is now almost a semi-circle’, ac roedd yn ‘inclined to think that the appearance of the spot was materially altered by the intersection of the highway’. Credai fod gweithwyr y ffordd eisoes wedi cloddio dan y gromlech cyn ‘our attempt’, ac am agor y beddrod ysgrifennodd yn unig fod ‘the experiment in 1804 proved nothing either way’. Rhoddodd Jones y flwyddyn fel 1804.[[cite:" + _KG + "]]"),

    ("## What Did Colt Hoare Find?",
     "## Beth a Gafodd Colt Hoare?"),
    ("The man who opened it was the antiquary Sir Richard Colt Hoare, on his tour through Wales in 1803. His own diary, unpublished, was owned in Crawford’s day by A. D. Passmore, and Crawford printed the entry. It is dated Saturday 26 May 1803: ‘This morning was devoted to opening a cromlech or kistvaen adjoining the turnpike road near Crickhowell and opposite the house of Mr. Everett’. With some difficulty the upper stone, ‘measuring ten feet in length’, was removed, and they dug down to the base of the upright stones beneath it.[[cite:" + _KG + "]]",
     "Y dyn a’i hagorodd oedd yr hynafiaethydd Syr Richard Colt Hoare, ar ei daith drwy Gymru yn 1803. Yn nydd Crawford roedd ei ddyddiadur ei hun, heb ei gyhoeddi, yn eiddo i A. D. Passmore, ac argraffodd Crawford y cofnod. Mae wedi’i ddyddio dydd Sadwrn 26 Mai 1803: ‘This morning was devoted to opening a cromlech or kistvaen adjoining the turnpike road near Crickhowell and opposite the house of Mr. Everett’. Gydag anhawster symudwyd y maen uchaf, a oedd yn ‘measuring ten feet in length’, a chloddiwyd i lawr at waelod y meini unionsyth oddi tano.[[cite:" + _KG + "]]"),
    ("They ‘found no signs of an interment or relics; but a few pieces of charcoal’. Hoare closed the entry with the thought that the kistvaen ‘was clearly designed for an interment.’ So Jones’s year and Hoare’s diary differ by one year, and each is given here as its writer set it down. The great capstone, ten feet long, never went back: Crawford wrote in 1925 that the capstone had been ‘removed by Sir Richard Colt Hoare’.[[cite:" + _KG + "]]",
     "Ysgrifennodd Hoare eu bod wedi ‘found no signs of an interment or relics; but a few pieces of charcoal’. Caeodd Hoare y cofnod â’r farn fod y gistfaen ‘was clearly designed for an interment.’ Felly mae blwyddyn Jones a dyddiadur Hoare yn wahanol o flwyddyn, a rhoddir pob un yma fel y’i hysgrifennwyd gan ei awdur. Ni ddychwelodd y maen capan mawr, deg troedfedd o hyd, fyth: ysgrifennodd Crawford yn 1925 fod y maen capan wedi’i ‘removed by Sir Richard Colt Hoare’.[[cite:" + _KG + "]]"),

    ("## How Did Crawford Find Gwernvale?",
     "## Sut y Cafodd Crawford Gwernvale?"),
    ("O. G. S. Crawford of the Ordnance Survey described the chamber for his book The Long Barrows of the Cotswolds, published in 1925. It stood in an allotment by the Brecon to Crickhowell road, separated from it only by a wall, ‘nearly 200 yards east of the first milestone from Crickhowell’. About eight large upright slabs were still in position, about 5 feet high. The chamber was polygonal in plan, and its entrance, on the south-west, was flanked by two uprights.[[cite:" + _KG + "]]",
     "Disgrifiodd O. G. S. Crawford o’r Arolwg Ordnans y siambr ar gyfer ei lyfr The Long Barrows of the Cotswolds, a gyhoeddwyd yn 1925. Safai mewn rhandir wrth ffordd Aberhonddu i Grucywel, wedi’i gwahanu oddi wrthi gan wal yn unig, ‘nearly 200 yards east of the first milestone from Crickhowell’. Roedd tua wyth slab mawr unionsyth yn dal yn eu lle, tua 5 troedfedd o uchder. Roedd y siambr yn amlochrog ei chynllun, a’i mynedfa, ar y de-orllewin, rhwng dau faen unionsyth.[[cite:" + _KG + "]]"),
    ("Crawford read the line of the chamber and its approach as running north-east to south-west. The mound had almost vanished in his day, but he saw that the earth was banked up much higher on the outer side of the chamber stones, and that proved to him that a mound had existed. The dig of 1977 and 1978 later gave the whole cairn’s line as north-west to south-east, and both readings are kept here to their own source. Except for the loss of its capstone, Crawford judged, the monument did not seem to have suffered much.[[cite:" + _KG + "," + _CG + "]]",
     "Darllenodd Crawford linell y siambr a’i dynesfa fel un yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Roedd y twmpath bron â diflannu yn ei ddydd ef, ond gwelodd fod y pridd wedi’i bentyrru’n llawer uwch ar ochr allanol meini’r siambr, a phrofai hynny iddo fod twmpath wedi bod yno. Rhoddodd cloddio 1977 a 1978 yn ddiweddarach linell y garnedd gyfan fel un o’r gogledd-orllewin i’r de-ddwyrain, a chedwir y ddau ddarlleniad yma i’w ffynhonnell eu hunain. Ac eithrio colli ei maen capan, barnodd Crawford, nid oedd yn ymddangos bod yr heneb wedi dioddef llawer.[[cite:" + _KG + "," + _CG + "]]"),
    ("Crawford also set Gwernvale beside a tomb that carries Arthur’s name. Writing of Arthur’s Stone, the chambered long barrow at Dorstone over the Black Mountains in Herefordshire, he noted that ‘the plan of the chamber resembles that at Gwernvale (Brecknockshire), Hengwm (Merionethshire), and some of the Gloucestershire examples, but at Gwernvale the capstone is now gone.’ The same builders’ way of making a chamber reached from the Usk to the hills beyond the Wye, and the name of Arthur stays on one of their tombs.[[cite:" + _KA + "]]",
     "Gosododd Crawford Gwernvale hefyd wrth ymyl beddrod sy’n cario enw Arthur. Wrth ysgrifennu am Arthur’s Stone, yr hirgrug siambrog yn Dorstone dros y Mynyddoedd Duon yn swydd Henffordd, nododd fod ‘the plan of the chamber resembles that at Gwernvale (Brecknockshire), Hengwm (Merionethshire), and some of the Gloucestershire examples, but at Gwernvale the capstone is now gone.’ Ymestynnai’r un ffordd o godi siambr o Wysg i’r bryniau tu hwnt i Gwy, ac mae enw Arthur yn aros ar un o’u beddrodau.[[cite:" + _KA + "]]"),

    ("## What Did the Dig of 1977 and 1978 Find?",
     "## Beth a Gafodd Cloddio 1977 a 1978?"),
    ("When the A40 was to be realigned past Crickhowell, the cairn was partly excavated in 1977 and 1978 before the work. That dig gave Gwernvale the plan told above, the four chambers, the horned forecourt and the false portal, and it found the long story under the cairn, from the hunters’ microliths to the farmers’ pits, polished axe and cereal grains. William Britnell and Hubert Savory published it in 1984, together with Penywyrlod near Talgarth, and their report set out how the long cairns of the Black Mountains were built and used.[[cite:" + _CG + "," + _BS + "]]",
     "Pan oedd yr A40 i gael llwybr newydd heibio i Grucywel, cloddiwyd y garnedd yn rhannol yn 1977 a 1978 cyn y gwaith. Rhoddodd y cloddio hwnnw i Gwernvale y cynllun a adroddwyd uchod, y pedair siambr, y blaengwrt corniog a’r porth ffug, a chafodd yr hanes hir dan y garnedd, o ficrolithau’r helwyr hyd at bydewau’r ffermwyr, y fwyell lathredig a’r gronynnau grawn. Cyhoeddodd William Britnell a Hubert Savory y gwaith yn 1984, ynghyd â Phen-y-wyrlod ger Talgarth, a dangosodd eu hadroddiad sut y codwyd ac y defnyddiwyd carneddau hir y Mynyddoedd Duon.[[cite:" + _CG + "," + _BS + "]]"),
    ("!! mon-gwernvale-dig", "!! mon-gwernvale-dig"),

    ("## What Is Garn Coch?",
     "## Beth Yw Garn Goch?"),
    ("Across the Usk, Garn Coch is the second long cairn of this stretch of the valley. Cadw records it as a chambered long cairn of the early Neolithic, now so worn down that it is a roughly circular mound, 17 metres across and 1.7 metres high at the centre. On its east side lies a horizontal slab that may be the capstone of a central chamber, and two more stones lie on its west side. The rest of the plan is lost under the heaped stone.[[cite:" + _CC + "]]",
     "Dros afon Wysg, Garn Goch yw ail garnedd hir y rhan hon o’r dyffryn. Mae Cadw yn ei chofnodi fel carnedd hir siambrog o’r cyfnod Neolithig cynnar, sydd bellach wedi treulio cymaint nes ei bod yn dwmpath crwn bras, 17 metr ar draws ac 1.7 metr o uchder yn y canol. Ar ei hochr ddwyreiniol mae slab llorweddol a all fod yn faen capan siambr ganolog, ac mae dau faen arall ar ei hochr orllewinol. Mae gweddill y cynllun ar goll dan y cerrig a bentyrrwyd.[[cite:" + _CC + "]]"),
    ("Cadw records that the site was investigated in 1874, when the burial of an adult man was found, with traces of charcoal. That find tells of a man laid to rest in the cairn, and it makes Garn Coch, like Gwernvale, a place where the dead of the Usk valley were kept.[[cite:" + _CC + "]]",
     "Mae Cadw yn cofnodi i’r safle gael ei archwilio yn 1874, pan gafwyd claddedigaeth dyn mewn oed, gydag olion siarcol. Mae’r darganfyddiad hwnnw’n sôn am ddyn a roddwyd i orffwys yn y garnedd, ac mae’n gwneud Garn Goch, fel Gwernvale, yn fan lle cedwid meirw dyffryn Wysg.[[cite:" + _CC + "]]"),

    ("## What Was Found in Llangattock Park?",
     "## Beth a Gafwyd ym Mharc Llangatwg?"),
    ("An earlier report, printed in the Gentleman’s Magazine in 1847, told of workmen ‘recently engaged in clearing away a large heap of stones in Llangattock Park, the seat of his Grace the Duke of Beaufort’. They ‘accidentally met with a cist or cromlech, consisting of four rude stones put up in the ground on their edges, while a fifth covers the top.’ When it was opened, human bones were found. Some soon crumbled to dust, but ‘the bone of the arm and also the upper part of the jaw, part of the skull, and a row of teeth, were quite perfect, all of which were carefully collected and preserved.’[[cite:" + _KC + "]]",
     "Soniodd adroddiad cynharach, a argraffwyd yn y Gentleman’s Magazine yn 1847, am weithwyr ‘recently engaged in clearing away a large heap of stones in Llangattock Park, the seat of his Grace the Duke of Beaufort’. Yn ôl yr adroddiad, fe ‘accidentally met with a cist or cromlech, consisting of four rude stones put up in the ground on their edges, while a fifth covers the top.’ Pan agorwyd hi, cafwyd esgyrn dynol. Troes rhai yn llwch yn fuan, ond roedd ‘the bone of the arm and also the upper part of the jaw, part of the skull, and a row of teeth, were quite perfect, all of which were carefully collected and preserved.’[[cite:" + _KC + "]]"),
    ("The report measured the inside of the chamber at 8 feet 6 inches long, 4 feet wide, narrowing to 3 feet 10 inches at the other end, and 2 feet 2 inches high. Crawford took this account to refer to the site marked Garn Goch on the Ordnance map, and printed it under that name; Lewis records the Duke of Beaufort as patron of Llangattock church in 1834. The 1847 find and Cadw’s 1874 investigation are told here as their sources give them.[[cite:" + _KC + "," + _LL + "," + _CC + "]]",
     "Mesurodd yr adroddiad y tu mewn i’r siambr yn 8 troedfedd 6 modfedd o hyd, 4 troedfedd o led, yn culhau i 3 troedfedd 10 modfedd yn y pen arall, a 2 droedfedd 2 fodfedd o uchder. Barnodd Crawford fod yr hanes hwn yn cyfeirio at y safle a nodir yn Garn Goch ar fap yr Arolwg Ordnans, a’i argraffu dan yr enw hwnnw; mae Lewis yn cofnodi Dug Beaufort fel noddwr eglwys Llangatwg yn 1834. Adroddir darganfyddiad 1847 ac archwiliad Cadw yn 1874 yma fel y mae eu ffynonellau’n eu rhoi.[[cite:" + _KC + "," + _LL + "," + _CC + "]]"),

    ("## When Did Crawford and Wheeler Come to Garn Coch?",
     "## Pryd y Daeth Crawford a Wheeler i Garn Goch?"),
    ("On 17 August 1924 Crawford went to Garn Coch with Dr Mortimer Wheeler, then Director of the National Museum of Wales. Together they settled what the heap of stones was: ‘we agreed that the cairn was a long one of the same type as the other Brecknockshire examples.’ On the south-eastern side Crawford saw the remnants of a large capstone, though for the rest it was impossible to make out any plan. In the wood close by on the east he noted a number of other cairns, which he thought might be of natural origin.[[cite:" + _KC + "]]",
     "Ar 17 Awst 1924 aeth Crawford i Garn Goch gyda Dr Mortimer Wheeler, Cyfarwyddwr Amgueddfa Genedlaethol Cymru ar y pryd. Gyda’i gilydd penderfynasant beth oedd y pentwr cerrig: ‘we agreed that the cairn was a long one of the same type as the other Brecknockshire examples.’ Ar yr ochr dde-ddwyreiniol gwelodd Crawford weddillion maen capan mawr, er ei bod yn amhosibl gweld unrhyw gynllun yn y gweddill. Yn y coed gerllaw i’r dwyrain nododd nifer o garneddau eraill, a allai, yn ei farn ef, fod yn naturiol.[[cite:" + _KC + "]]"),
    ("Crawford’s capstone on the south-east side and Cadw’s slab on the east side are the same kind of witness, a great stone that once roofed a chamber. With that visit Garn Coch took its place in the record beside Gwernvale, 0.9 miles away across the river: two long cairns of the first farmers facing each other over the Usk.[[cite:" + _KC + "," + _CC + "]]",
     "Mae maen capan Crawford ar yr ochr dde-ddwyreiniol a slab Cadw ar yr ochr ddwyreiniol yn dystion o’r un math, maen mawr a fu unwaith yn do ar siambr. Gyda’r ymweliad hwnnw cymerodd Garn Goch ei lle yn y cofnod wrth ymyl Gwernvale, 0.9 milltir i ffwrdd dros yr afon: dwy garnedd hir o eiddo’r ffermwyr cyntaf yn wynebu ei gilydd dros Wysg.[[cite:" + _KC + "," + _CC + "]]"),

    ("## Which Tombs Are Their Neighbours?",
     "## Pa Feddrodau Yw Eu Cymdogion?"),
    ("Gwernvale and Garn Coch stand at the southern edge of a close group of long cairns round the Black Mountains. Up the valley of the Rhiangoll, Ty-Isaf lies 6.4 miles north-north-west of Gwernvale, and the great Penywyrlod long cairn near Talgarth 8.5 miles north-north-west. Further north, between Talgarth and Hay-on-Wye, lie the long barrows of Pipton, Ffostyll, Little Lodge and Pen-y-Wyrlod, Llanigon. These are told on their own two pages, and together they make a close family of first farmers’ tombs.[[cite:" + _BS + "," + _CG + "]]",
     "Saif Gwernvale a Garn Goch ar ymyl ddeheuol grŵp clòs o garneddau hir o amgylch y Mynyddoedd Duon. I fyny dyffryn Rhiangoll, mae Tŷ-isaf 6.4 milltir i’r gogledd-gogledd-orllewin o Gwernvale, a charnedd hir fawr Pen-y-wyrlod ger Talgarth 8.5 milltir i’r gogledd-gogledd-orllewin. Ymhellach i’r gogledd, rhwng Talgarth a’r Gelli Gandryll, mae hirgrugiau Pipton, Ffostyll, Little Lodge a Phen-y-wyrlod, Llanigon. Adroddir eu hanes ar eu dwy dudalen eu hunain, a gyda’i gilydd maent yn ffurfio teulu clòs o feddrodau’r ffermwyr cyntaf.[[cite:" + _BS + "," + _CG + "]]"),
    ("The family reaches across the country: Tinkinswood near St Nicholas in the Vale of Glamorgan and Parc le Breos in Gower belong to the same tradition of long cairns with stone chambers, and the great dolmens of the west, Pentre Ifan near Nevern among them, were raised by the first farmers of other valleys. The story of all of them is told in The Great Stone Tombs of Wales.[[cite:" + _BS + "]]",
     "Mae’r teulu’n ymestyn ar draws y wlad: mae Tinkinswood ger Sain Nicolas ym Mro Morgannwg a Pharc le Breos ym Mhenrhyn Gŵyr yn perthyn i’r un traddodiad o garneddau hir â siambrau carreg, a chodwyd cromlechi mawr y gorllewin, Pentre Ifan ger Nanhyfer yn eu plith, gan ffermwyr cyntaf cymoedd eraill. Adroddir hanes pob un ohonynt yn Beddrodau Cerrig Mawr Cymru.[[cite:" + _BS + "]]"),

    ("## What Is Bailey Bach?",
     "## Beth Yw Bailey Bach?"),
    ("Bailey Bach belongs to a later age. Cadw records it as a stone cist in a round cairn, probably of the Bronze Age, standing at the end of a ridge in upland open moorland. The mound is amorphous and may be partly natural, 42 metres east to west by 14 metres north to south: the builders may have used a natural rise of the ridge and heaped their cairn upon it.[[cite:" + _CB + "]]",
     "Mae Bailey Bach yn perthyn i oes ddiweddarach. Mae Cadw yn ei chofnodi fel cist garreg mewn carnedd gron, o’r Oes Efydd yn ôl pob tebyg, yn sefyll ym mhen crib ar rostir agored yr ucheldir. Mae’r twmpath yn ddi-siâp ac efallai’n rhannol naturiol, 42 metr o’r dwyrain i’r gorllewin wrth 14 metr o’r gogledd i’r de: efallai i’r adeiladwyr ddefnyddio codiad naturiol yn y grib a phentyrru eu carnedd arno.[[cite:" + _CB + "]]"),
    ("!! mon-bailey-bach", "!! mon-bailey-bach"),
    ("The cist is the heart of it. Two upright slabs hold up an enormous capstone, 2.65 metres long, 1.35 metres wide and up to 0.4 metres thick. Its north edge rests on the ground and its south end on the uprights, so that the great stone slopes over a small cist or chamber 1.5 metres by 1 metre. A cist of this kind was made for a burial, and the size of the capstone shows the labour the people of these hills gave to the grave of one of their own.[[cite:" + _CB + "]]",
     "Y gist yw ei chalon. Mae dau slab unionsyth yn dal maen capan enfawr, 2.65 metr o hyd, 1.35 metr o led a hyd at 0.4 metr o drwch. Mae ei ymyl ogleddol yn gorffwys ar y ddaear a’i ben deheuol ar y slabiau unionsyth, fel bod y maen mawr yn goleddu dros gist neu siambr fach 1.5 metr wrth 1 metr. Gwnaed cist o’r math hwn ar gyfer claddedigaeth, ac mae maint y maen capan yn dangos y llafur a roddodd pobl y bryniau hyn i fedd un o’u pobl eu hunain.[[cite:" + _CB + "]]"),
    ("Cadw gives the Bronze Age as c. 2300 to 800 BC. By then the long cairns of the Usk valley were already ancient: Gwernvale had last been used nearly a thousand years before the earliest Bronze Age date. Bailey Bach is a grave of that later age: a single small cist under a round cairn at the end of a ridge.[[cite:" + _CB + "," + _CG + "]]",
     "Mae Cadw yn rhoi’r Oes Efydd fel tua 2300 i 800 CC. Erbyn hynny roedd carneddau hir dyffryn Wysg eisoes yn hynafol: roedd Gwernvale wedi’i defnyddio ddiwethaf bron i fil o flynyddoedd cyn dyddiad cynharaf yr Oes Efydd. Bedd o’r oes ddiweddarach honno yw Bailey Bach: un gist fach dan garnedd gron ym mhen crib.[[cite:" + _CB + "," + _CG + "]]"),

    ("## What Is the Country of Bailey Bach?",
     "## Beth Yw Gwlad Bailey Bach?"),
    ("Lewis described the parish of Merthyr Cynog in 1834 as lying ‘principally between the rivers Yscir and Honddu’, and he listed among its hamlets Upper Dyfryn Honddu and Lower Dyfryn Honddu. Its ‘surface is chiefly mountainous’, and the hill farms there depended ‘greatly on the rearing of their flocks’, with ‘the right of common’ a very important thing to them. The open moorland where Bailey Bach stands is this same upland of grazing and common.[[cite:" + _LM + "," + _CB + "]]",
     "Disgrifiodd Lewis blwyf Merthyr Cynog yn 1834 fel un yn gorwedd ‘principally between the rivers Yscir and Honddu’, a rhestrodd ymysg ei bentrefannau Dyffryn Honddu Uchaf a Dyffryn Honddu Isaf. Roedd ei ‘surface is chiefly mountainous’, ac roedd ffermydd y bryniau yno’n dibynnu ‘greatly on the rearing of their flocks’, a ‘the right of common’ yn beth pwysig iawn iddynt. Mae’r rhostir agored lle saif Bailey Bach yn rhan o’r un ucheldir hwn o bori a thir comin.[[cite:" + _LM + "," + _CB + "]]"),
    ("It is the country of Cynog, eldest son of Brychan, the king who gave Brycheiniog its name. Lewis wrote that the parish church was raised ‘to the honour of Cynog, son of Brychan Brycheiniog’, and that Cynog was murdered ‘on a mountain called the Van, in this parish, towards the close of the fifth century’. The cist on the ridge was already old beyond memory when Cynog was martyred among these hills, and his name has held the parish ever since.[[cite:" + _LM + "]]",
     "Gwlad Cynog yw hon, mab hynaf Brychan, y brenin a roddodd ei enw i Frycheiniog. Ysgrifennodd Lewis fod eglwys y plwyf wedi’i chodi ‘to the honour of Cynog, son of Brychan Brycheiniog’, a bod Cynog wedi’i lofruddio ‘on a mountain called the Van, in this parish, towards the close of the fifth century’. Roedd y gist ar y grib eisoes yn hen y tu hwnt i gof pan ferthyrwyd Cynog ymysg y bryniau hyn, ac mae ei enw wedi dal y plwyf byth ers hynny.[[cite:" + _LM + "]]"),

    ("## What Do These Three Monuments Tell?",
     "## Beth Mae’r Tair Heneb Hyn yn ei Ddweud?"),
    ("Each of these monuments has passed through many hands. The turnpike road cut across Gwernvale; Colt Hoare lifted its ten-foot capstone in 1803 and found charcoal; Theophilus Jones set down what he saw; workmen in Llangattock Park broke into a cist and gathered the bones; Crawford and Wheeler stood the worn heap of Garn Coch back among the long cairns; and in 1977 and 1978 the diggers at Gwernvale recorded its plan before the road was realigned. Cadw keeps all three today as scheduled monuments, BR016, BR028 and BR207.[[cite:" + _KG + "," + _KC + "," + _ALL + "]]",
     "Mae pob un o’r henebion hyn wedi bod drwy lawer o ddwylo. Torrodd ffordd y tyrpeg ar draws Gwernvale; cododd Colt Hoare ei maen capan deg troedfedd yn 1803 a chael siarcol; cofnododd Theophilus Jones yr hyn a welodd; torrodd gweithwyr ym Mharc Llangatwg i mewn i gist a chasglu’r esgyrn; gosododd Crawford a Wheeler bentwr treuliedig Garn Goch yn ôl ymysg y carneddau hir; ac yn 1977 a 1978 cofnododd y cloddwyr yn Gwernvale ei chynllun cyn i’r ffordd gael llwybr newydd. Mae Cadw yn cadw’r tair heddiw fel henebion cofrestredig, BR016, BR028 a BR207.[[cite:" + _KG + "," + _KC + "," + _ALL + "]]"),
    ("What they hold is a record older than any writing. At Gwernvale the hunters’ flints lie beneath the farmers’ pits and corn, and over both the cairn where the families of the Usk valley laid their dead for five hundred years. Across the river Garn Coch kept a man of the same valley. In the hills above the Honddu, many centuries later, the people of the uplands raised a great capstone over a single grave at Bailey Bach. From the last hunters to the Bronze Age, these stones carry the long beginning of the story of Brycheiniog, and they still stand on the land where that story began.[[cite:" + _CG + "," + _CC + "," + _CB + "]]",
     "Yr hyn y maent yn ei ddal yw cofnod hŷn nag unrhyw ysgrifen. Yn Gwernvale mae fflintiau’r helwyr yn gorwedd o dan bydewau ac ŷd y ffermwyr, a thros y ddau y garnedd lle gosododd teuluoedd dyffryn Wysg eu meirw am bum can mlynedd. Dros yr afon cadwodd Garn Goch ddyn o’r un dyffryn. Yn y bryniau uwchben Honddu, ganrifoedd lawer yn ddiweddarach, cododd pobl yr ucheldir faen capan mawr dros fedd unigol yn Bailey Bach. O’r helwyr olaf hyd at yr Oes Efydd, mae’r meini hyn yn cario dechrau hir hanes Brycheiniog, ac maent yn dal i sefyll ar y tir lle dechreuodd yr hanes hwnnw.[[cite:" + _CG + "," + _CC + "," + _CB + "]]"),

    ("-> place-long-barrows-of-talgarth-and-llangors.html | The Long Barrows of Talgarth",
     "-> place-long-barrows-of-talgarth-and-llangors.html | Hirgrugiau Talgarth"),
    ("-> place-long-barrows-of-gwernyfed-and-llanigon.html | The Long Barrows of Gwernyfed and Llanigon",
     "-> place-long-barrows-of-gwernyfed-and-llanigon.html | Hirgrugiau Gwernyfed a Llanigon"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Cerrig Mawr Cymru"),
    ("-> event-the-first-farmers.html | The First Farmers",
     "-> event-the-first-farmers.html | Y Ffermwyr Cyntaf"),
    ("-> town-crickhowell.html | Crickhowell Town",
     "-> town-crickhowell.html | Tref Crucywel"),
    ("-> place-crickhowell-castle.html | Crickhowell Castle",
     "-> place-crickhowell-castle.html | Castell Crucywel"),
    ("-> place-crug-hywel.html | Crug Hywel, the Hillfort Above Crickhowell",
     "-> place-crug-hywel.html | Crug Hywel, y Fryngaer uwchben Crucywel"),
    ("-> place-tretower.html | Tretower Court and Castle",
     "-> place-tretower.html | Llys a Chastell Tretŵr"),
    ("-> town-brecon.html | Brecon Town",
     "-> town-brecon.html | Tref Aberhonddu"),
    ("-> person-cynog.html | Saint Cynog",
     "-> person-cynog.html | Sant Cynog"),
    ("-> person-brychan.html | Brychan, King of Brycheiniog",
     "-> person-brychan.html | Brychan, Brenin Brycheiniog"),
    ("-> person-cadog.html | Saint Cadog",
     "-> person-cadog.html | Sant Cadog"),
    ("-> person-theophilus-jones.html | Theophilus Jones, Historian of Brecknockshire",
     "-> person-theophilus-jones.html | Theophilus Jones, Hanesydd Sir Frycheiniog"),
    ("-> story-epynt.html | Cofiwch Epynt",
     "-> story-epynt.html | Cofiwch Epynt"),
    ("-> place-tinkinswood.html | Tinkinswood Burial Chamber",
     "-> place-tinkinswood.html | Siambr Gladdu Tinkinswood"),
    ("-> place-parclebreos.html | Parc le Breos Cwm",
     "-> place-parclebreos.html | Parc le Breos Cwm"),
    ("-> place-pentreifan.html | Pentre Ifan",
     "-> place-pentreifan.html | Pentre Ifan"),
])

PLACES = [
    ("gwernvale-garn-coch-and-bailey-bach", "Gwernvale, Garn Coch and Bailey Bach", "Gwernvale, Garn Goch a Bailey Bach", "ancient", 51.86599, -3.14710,
     "Neolithic", "dolmen", "",
     "Three scheduled monuments of Brycheiniog: the Gwernvale long cairn by Crickhowell, built on a hunters’ camp and used c. 3750–3200 BC, the Garn Coch long cairn across the Usk at Llangattock, and the Bronze Age cist of Bailey Bach above the Honddu.",
     "Tair heneb gofrestredig ym Mrycheiniog: carnedd hir Gwernvale ger Crucywel, a godwyd ar wersyll helwyr ac a ddefnyddiwyd tua 3750–3200 CC, carnedd hir Garn Goch dros afon Wysg yn Llangatwg, a chist Oes Efydd Bailey Bach uwchben Honddu."),
]

PHOTOS = {
 "gwernvale-garn-coch-and-bailey-bach": ("Gwernvale Burial Chamber - geograph.org.uk - 3800488.jpg", "The stones of the Gwernvale long cairn beside the road at Crickhowell", "Meini carnedd hir Gwernvale wrth ochr y ffordd yng Nghrucywel", "Chris Andrews, CC BY-SA 2.0"),
}
