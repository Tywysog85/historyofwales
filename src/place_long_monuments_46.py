"""The fuller place pages, monuments of Wales, batch 24, part 46 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled Neolithic long barrows of the Black Mountains group
round Talgarth and Llangors in Brecknockshire: Ty-Isaf Long Barrow (BR006), Cwm Fforest Long Barrow (BR007),
Penywyrlod Long Cairn (BR175) and Mynydd Troed Long Barrow (BR013). Page id "long-barrows-of-talgarth-and-llangors",
pinned at Ty-Isaf. Penywyrlod here is BR175 by Talgarth, found in 1972; it is a different place from Pen-y-Wyrlod,
Llanigon (BR012), which is told on the next page (file 47).
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night24.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: the Transactions of the Woolhope Naturalists' Field Club for 1866, pp. 150-152 (the field meeting of
24 May 1866 on Mynydd Troed, and the paper of the Rev. Henry Griffiths read on the summit); Theophilus Jones, A History
of the County of Brecknock, Glanusk edition, vol. II (1909), pp. 36-37 (Howell Harris's diary and 'Penywrlodd House
(near Trevecka)'); Geiriadur Prifysgol Cymru, 'gwyrlod'. Snippets only, the words seen and no more, from two lending
books on the Internet Archive: National Museums & Galleries of Wales, Catalogue of the Mesolithic and Neolithic
Collections (2003) ('Ty-Isaf is a long cairn with a false portal at the end of the forecourt'; Ty-Isaf 'excavated by
Grimes (1939a)'), and the title of W. F. Grimes's report on Ty-Isaf, as listed in Welsh Antiquity (1976) and
Environmental Archaeology in Wales (1990). Britnell and Savory (1984) is cited by name and fact only. The sheep bone
from Penywyrlod (about 3750 BC) is from Amgueddfa Cymru's blog 'Wales' First Farmers', as the site's own book on the
great stone tombs already gives it. Site cites reused by key: cf-talg-lewis-talgarth, cf-talg-lewis-llangorse,
cf-talg-dwb-brychan and cf-talg-dwb-harris (src/place_long_cantref_talgarth.py).
Care taken: Cadw's measurements are given as Cadw gives them (feet for Ty-Isaf, metres for the rest); the Woolhope
writer's words about the view are kept to him, and nothing says the club saw the barrow, which Cadw says was first
identified in 1921; the Harris house is told only as a house of the same name near Trefeca; the Cotswold-Severn family
is explained here in full and the next page links back to it.
Distances from lat/lon (Cadw: Ty-Isaf 51.95398, -3.19182; Cwm Fforest 51.95753, -3.19001; Penywyrlod 51.97602,
-3.23813; Mynydd Troed 51.94780, -3.22174; site places: Castell Dinas 51.9636, -3.19653; Talgarth 51.9957, -3.2316;
Llangorse crannog 51.933, -3.269; Bronllys Castle 52.0036, -3.24056; Tretower 51.884, -3.186; Tinkinswood 51.452,
-3.308; next page: Ffostyll 52.00653, -3.19751): Ty-Isaf to Cwm Fforest 0.3 miles NNE (17 degrees), to Castell Dinas
0.7 NNW (343), to Mynydd Troed 1.3 WSW (251), to Penywyrlod 2.5 NW (308), to Tretower 4.8 S (177), to Ffostyll 3.6 N
(356), to Tinkinswood 35.0 S (188); Penywyrlod to Talgarth 1.4 NNE (12), to Bronllys Castle 1.9 N (357), to Ffostyll
2.7 NE (39); Mynydd Troed to the Llangorse crannog 2.3 WSW (243), to Talgarth 3.3 N (353).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only
for sizes; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m46-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"

_CT = "m46-cadw-tyisaf"
_CF = "m46-cadw-cwmfforest"
_CP = "m46-cadw-penywyrlod"
_CM = "m46-cadw-mynyddtroed"
_ALL = _CT + "," + _CF + "," + _CP + "," + _CM
_GR = "m46-grimes1939"
_NM = "m46-nmgw2003"
_WH = "m46-woolhope1866"
_GP = "m46-gpc-gwyrlod"
_JH = "m46-jones-harris"
_AF = "m46-amw-farmers"
_BS = "m46-britnell1984"
_LT = "cf-talg-lewis-talgarth"
_LL = "cf-talg-lewis-llangorse"
_DB = "cf-talg-dwb-brychan"
_DH = "cf-talg-dwb-harris"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CT] = src(
    "Cadw: BR006", "Cadw: BR006", "Ty-Isaf Long Barrow, Talgarth, scheduled monument BR006", *_CADW,
    "Cadw’s description: a chambered long barrow of the early Neolithic (c. 4,200–3,000 BC). ‘This barrow is 95ft long.’ Two chambers are evident. Chamber A has no capstone; it is 10 ft long by 4 ft wide, its east and west end stones given as 3 ft and 1 ft 6 in, and it is floored with small stones. Chamber B has a capstone 6 ft by 5 ft 6 in; its side stones may have been removed. Other chambers may have existed, for upright stones protrude from the mound. It lies in a small grass field 100 yards north-west of Ty-isaf farm.",
    "Disgrifiad Cadw: hirgrug siambrog o’r cyfnod Neolithig cynnar (tua 4,200–3,000 CC). ‘This barrow is 95ft long.’ Mae dwy siambr i’w gweld. Nid oes maen capan ar Siambr A; mae’n 10 troedfedd o hyd a 4 troedfedd o led, rhoddir ei meini pen dwyreiniol a gorllewinol fel 3 troedfedd a throedfedd 6 modfedd, ac mae ei llawr o gerrig mân. Mae maen capan 6 troedfedd wrth 5 troedfedd 6 modfedd ar Siambr B; efallai i’w meini ochr gael eu symud. Efallai fod siambrau eraill, gan fod meini unionsyth yn ymwthio o’r twmpath. Saif mewn cae glas bach 100 llath i’r gogledd-orllewin o fferm Tŷ-isaf.",
    url=_AM + "131976-ty-isaf-long-barrow-talgarth")
CITES[_CF] = src(
    "Cadw: BR007", "Cadw: BR007", "Cwm Fforest Long Barrow, Talgarth, scheduled monument BR007", *_CADW,
    "Cadw’s description: an early Neolithic long barrow beside the stream on the steep western side of the Rhiangoll valley, in woodland. It is roughly rectangular, 18 m long and 6 m wide, aligned north-west to south-east; the north-west end is 1.4 m high with steep turf sides, and it is lower to the south. It is partly eroded on the south-west by a seasonal stream. About 12 m from the north end is a roughly rectangular possible chamber, about 1.5 m north–south by 2 m east–west, with drystone walls on three sides up to 0.8 m high; to its south two large slabs lie across the barrow, perhaps covering an entrance passage.",
    "Disgrifiad Cadw: hirgrug Neolithig cynnar wrth y nant ar ochr orllewinol serth dyffryn Rhiangoll, mewn coetir. Mae’n fras yn betryal, 18 m o hyd a 6 m o led, o’r gogledd-orllewin i’r de-ddwyrain; mae’r pen gogledd-orllewinol yn 1.4 m o uchder ag ochrau serth o dywarch, ac mae’n is tua’r de. Mae nant dymhorol wedi erydu rhan ohono ar y de-orllewin. Tua 12 m o’r pen gogleddol mae siambr bosibl fras betryal, tua 1.5 m o’r gogledd i’r de a 2 m o’r dwyrain i’r gorllewin, â waliau sych ar dair ochr hyd at 0.8 m o uchder; i’r de ohoni mae dau slab mawr yn gorwedd ar draws yr hirgrug, efallai’n gorchuddio cyntedd mynediad.",
    url=_AM + "129250-cwm-fforest-long-barrow-talgarth")
CITES[_CP] = src(
    "Cadw: BR175", "Cadw: BR175", "Penywyrlod (Pen-yr-wrlodd) Long Cairn, Talgarth, scheduled monument BR175", *_CADW,
    "Cadw’s description: an early Neolithic long cairn, ‘a very large long cairn of Cotswold-Severn type’, on the brow of a low ridge with views over the Llynfi–Wye basin and the northern Black Mountains. It was found in 1972 when the owner began quarrying what was taken to be a natural mound, and stopped when human bones and chambers appeared; by then over half the southern end had been removed, but the rest is substantially intact. Limited excavation and recording followed under H. N. Savory. The cairn is trapezoid, 60 m long, up to 25 m wide and about 3 m high, with its broad end uphill to the south-east, where a ‘horned’ or lobed forecourt flanks a false entrance portal of massive orthostats; the possible capstone lies on the mound. Its body is of tightly packed slabs of local Devonian sandstone, its edges defined by a pair of drystone revetment walls, the lower outer wall of very thin, finely bedded stones.",
    "Disgrifiad Cadw: carnedd hir Neolithig gynnar, ‘a very large long cairn of Cotswold-Severn type’, ar ael crib isel â golwg dros fasn Llynfi a Gwy a gogledd y Mynyddoedd Duon. Fe’i darganfuwyd yn 1972 pan ddechreuodd y perchennog chwarela’r hyn a dybid oedd yn dwmpath naturiol, a pheidio pan ymddangosodd esgyrn dynol a siambrau; erbyn hynny roedd dros hanner y pen deheuol wedi’i symud, ond mae’r gweddill yn gyfan i raddau helaeth. Dilynodd cloddio a chofnodi cyfyngedig dan H. N. Savory. Mae’r garnedd yn drapesoid, 60 m o hyd, hyd at 25 m o led a thua 3 m o uchder, â’i phen llydan i fyny’r llethr tua’r de-ddwyrain, lle mae blaengwrt ‘corniog’ neu labedog o boptu porth ffug o feini hirion anferth; gorwedd y maen capan posibl ar y twmpath. Mae ei chorff o slabiau tynn o dywodfaen Defonaidd lleol, a’i hymylon wedi’u nodi gan bâr o waliau cynnal sych, y wal allanol isaf o gerrig tenau iawn, mân eu haenau.",
    url=_AM + "130964-pen-y-wyrlod-long-cairn-talgarth")
CITES[_CM] = src(
    "Cadw: BR013", "Cadw: BR013", "Mynydd Troed Long Barrow, Llangors, scheduled monument BR013", *_CADW,
    "Cadw’s description: on a south-facing slope by the pass between Mynydd Troed and Mynydd Llangorse; 26 m by 15 m and 1.4 m high, roughly north-east to south-west; sub-rectangular, with a squared north end and a rounded tail to the south. There are three hollows, and in the northern one the exposed uprights of a chamber: two uprights side by side at nearly 90 degrees and a third 1.5 m to the south, thought to be an east-facing chamber; more uprights may mark more chambers. It was first identified in 1921 by O. G. S. Crawford and recorded by W. F. Grimes in 1926 (a sketch plan, three uprights, much disturbance). In 1966 two trenches were cut into the sides to recover buried soils for environmental study; they revealed a revetment wall on both sides built on the old ground surface. On the west side it had collapsed; on the east it was supported by a ‘canted pile of slabs’ and stood 22 courses (0.43 m) high. Struck flints and Neolithic pottery were found.",
    "Disgrifiad Cadw: ar lethr sy’n wynebu’r de wrth y bwlch rhwng Mynydd Troed a Mynydd Llan-gors; 26 m wrth 15 m ac 1.4 m o uchder, yn fras o’r gogledd-ddwyrain i’r de-orllewin; is-betryal, â phen gogleddol sgwâr a chynffon gron tua’r de. Mae tri phant, ac yn yr un gogleddol feini unionsyth siambr yn y golwg: dau faen ochr yn ochr bron ar 90 gradd a thrydydd 1.5 m i’r de, y tybir eu bod yn siambr yn wynebu’r dwyrain; efallai fod rhagor o feini’n dynodi rhagor o siambrau. Fe’i hadnabuwyd gyntaf yn 1921 gan O. G. S. Crawford a’i gofnodi gan W. F. Grimes yn 1926 (cynllun bras, tri maen unionsyth, llawer o aflonyddu). Yn 1966 torrwyd dwy ffos i’r ochrau i adfer priddoedd claddedig i’w hastudio; datgelwyd wal gynnal ar y ddwy ochr wedi’i chodi ar hen wyneb y tir. Ar yr ochr orllewinol roedd wedi dymchwel; ar y dwyrain fe’i cynhelid gan ‘canted pile of slabs’ a safai 22 cwrs (0.43 m) o uchder. Cafwyd callestr wedi’i naddu a chrochenwaith Neolithig.",
    url=_AM + "130634-mynydd-troed-long-barrow-llangors")
CITES[_GR] = src(
    "Grimes, 1939, Ty Isaf", "Grimes, 1939, Tŷ-isaf",
    "‘The Excavation of Ty Isaf Long Cairn, Brecknockshire’, Proceedings of the Prehistoric Society V (1939)",
    "W. F. Grimes (title as listed in Welsh Antiquity, 1976, and Environmental Archaeology in Wales, 1990; Internet Archive)",
    "W. F. Grimes (teitl fel y’i rhestrir yn Welsh Antiquity, 1976, ac Environmental Archaeology in Wales, 1990; Internet Archive)",
    "The report of W. F. Grimes on his digging of the Ty-Isaf long cairn, published in the Proceedings of the Prehistoric Society for 1939. Cited by title only.",
    "Adroddiad W. F. Grimes ar ei gloddio yng ngharnedd hir Tŷ-isaf, a gyhoeddwyd yn Proceedings of the Prehistoric Society am 1939. Cyfeirir ato wrth ei deitl yn unig.",
    url=_IA + "welshantiquityes0000unse")
CITES[_NM] = src(
    "NMGW, Catalogue, 2003", "AOCC, Catalogue, 2003",
    "Catalogue of the Mesolithic and Neolithic Collections at the National Museums & Galleries of Wales (Cardiff, 2003)",
    "National Museums & Galleries of Wales (lending copy on the Internet Archive; snippet only)",
    "Amgueddfeydd ac Orielau Cenedlaethol Cymru (copi benthyg ar yr Internet Archive; pytiau’n unig)",
    "Words seen: Ty-Isaf was ‘excavated by Grimes (1939a)’; ‘Ty-Isaf is a long cairn with a false portal at the end of the forecourt’; the catalogue holds plans of the chambered tombs of Gwernvale, Mynydd Troed and Penywyrlod.",
    "Y geiriau a welwyd: cloddiwyd Tŷ-isaf gan Grimes (1939a); ‘Ty-Isaf is a long cairn with a false portal at the end of the forecourt’; mae’r catalog yn cynnwys cynlluniau o feddrodau siambr Gwernvale, Mynydd Troed a Phen-y-wyrlod.",
    url=_IA + "catalogueofmesol0000nati")
CITES[_WH] = src(
    "Woolhope Club, 1866, Mynydd Troed", "Clwb Woolhope, 1866, Mynydd Troed",
    "Transactions of the Woolhope Naturalists’ Field Club, 1866, pp. 150–152: the first field meeting, Talgarth and Mynydd Troed, 24 May 1866",
    "Woolhope Naturalists’ Field Club (scan on the Internet Archive)", "Clwb Maes Naturiaethwyr Woolhope (sgan ar yr Internet Archive)",
    "‘The first field meeting of this club for the season took place on Thursday, May 24th, at Talgarth’. Carriages took the members from Talgarth station ‘up a gradual ascent of some three miles length to the foot of the Mynydd Troed. Here leaving the fosses and mounds of Castle Dinas to the left, the gentlemen at once began the ascent.’ From the summit they saw ‘perhaps, the most varied and extensive view afforded by the Black Mountains. The Mynydd Troed is the most westerly point of the range, and stretches out boldly into the valley much further than its neighbours.’ To the south ‘the lake of Llangorse, or Llynsafeddan, lay at the foot of the mountain’; beyond were the Breconshire Beacons and the Carmarthenshire Van. The paper of the Rev. Henry Griffiths, read on the summit: ‘Our standpoint at the moment is one of the upper beds of the socalled Devonian series’, rocks here ‘best known as constituting the Old Red Sandstone System’.",
    "‘The first field meeting of this club for the season took place on Thursday, May 24th, at Talgarth’. Aeth cerbydau â’r aelodau o orsaf Talgarth i fyny llethr graddol tua thair milltir at droed Mynydd Troed, gan adael ffosydd a thwmpathau Castell Dinas ar y chwith, a dechrau dringo ar unwaith. O’r copa gwelsant ‘perhaps, the most varied and extensive view afforded by the Black Mountains. The Mynydd Troed is the most westerly point of the range, and stretches out boldly into the valley much further than its neighbours.’ I’r de gorweddai llyn Llan-gors, neu Lyn Syfaddan, wrth droed y mynydd; y tu hwnt roedd Bannau Brycheiniog a Bannau Sir Gâr. Papur y Parch. Henry Griffiths, a ddarllenwyd ar y copa: ‘Our standpoint at the moment is one of the upper beds of the socalled Devonian series’, creigiau a elwir yma’n bennaf yr Hen Dywodfaen Coch.",
    url=_IA + "transactionsofwo66wool/page/150")
CITES[_GP] = src(
    "GPC: gwyrlod", "GPC: gwyrlod", "gwyrlod", "Geiriadur Prifysgol Cymru (University of Wales Dictionary)", "Geiriadur Prifysgol Cymru",
    "‘gwyrlod’, a form of gweirglodd (also gweirlod, gwerglod), feminine noun, plural gwyrlodydd: meadow, rich low-lying land; first recorded 1842; spoken in Glamorgan.",
    "‘gwyrlod’, ffurf ar gweirglodd (hefyd gweirlod, gwerglod), enw benywaidd, lluosog gwyrlodydd: gweirglodd, dôl, doldir; cofnodwyd gyntaf 1842; ar lafar ym Morgannwg.",
    url="https://geiriadur.ac.uk/gpc/servlet?func=entry&id=58685")
CITES[_JH] = src(
    "Jones, Brecknock (Glanusk), II, pp. 36–37", "Jones, Brycheiniog (Glanusk), II, tt. 36–37",
    "A History of the County of Brecknock, enlarged by the notes of Sir Joseph Russell Bailey, first Baron Glanusk, vol. II (Brecknock, 1909), pp. 36–37",
    "Theophilus Jones (scan on the Internet Archive)", "Theophilus Jones (sgan ar yr Internet Archive)",
    "From the diary of Howell Harris: admitted to the Brecon Society, ‘i proposed about taking the poor of the county under my care and do whatever service I could to them gratis … and I proposed giving Penywrlodd House (near Trevecka) gratis.’",
    "O ddyddiadur Hywel Harris: wedi’i dderbyn i Gymdeithas Aberhonddu, cynigiodd gymryd tlodion y sir dan ei ofal a gwneud pob gwasanaeth a allai iddynt yn rhad ac am ddim, ‘and I proposed giving Penywrlodd House (near Trevecka) gratis.’",
    url=_IA + "historyofcountyo02jone/page/36")
CITES[_AF] = src(
    "Amgueddfa Cymru, 2021", "Amgueddfa Cymru, 2021", "Wales’ First Farmers",
    "Jody Deacon, Curator of Prehistory, Amgueddfa Cymru – Museum Wales, blog, 26 February 2021",
    "Jody Deacon, Curadur Cynhanes, Amgueddfa Cymru, blog, 26 Chwefror 2021",
    "Farming began about 6,000 years ago; woodland cleared with axes and fire; the first sheep small and brown, like the Soay sheep; a sheep bone from Penywyrlod tomb dated about 3750 BC.",
    "Dechreuodd ffermio tua 6,000 o flynyddoedd yn ôl; clirio coed â bwyeill a thân; y defaid cyntaf yn fach ac yn frown, fel defaid Soay; asgwrn dafad o feddrod Penywyrlod a ddyddiwyd tua 3750 CC.",
    url="https://museum.wales/blog/2304/Wales-First-Farmers/")
CITES[_BS] = src(
    "Britnell and Savory, 1984", "Britnell a Savory, 1984",
    "Gwernvale and Penywyrlod: Two Neolithic Long Cairns in the Black Mountains of Brecknock",
    "W. J. Britnell and H. N. Savory, Cambrian Archaeological Monographs 2, Cambrian Archaeological Association, 1984",
    "W. J. Britnell a H. N. Savory, Cambrian Archaeological Monographs 2, Cymdeithas Hynafiaethau Cymru, 1984",
    "The report on two long cairns of the Black Mountains group: Gwernvale, by Crickhowell, dug in 1977–78 when the road was widened, and Penywyrlod, by Talgarth, found in 1972 in quarrying; both tombs of the Cotswold-Severn family.",
    "Yr adroddiad ar ddwy garnedd hir o grŵp y Mynyddoedd Duon: Gwernvale, ger Crucywel, a gloddiwyd yn 1977–78 pan ledwyd y ffordd, a Phen-y-wyrlod, ger Talgarth, a ddarganfuwyd yn 1972 wrth chwarela; y ddau’n feddrodau o deulu Cotswold-Hafren.",
    url=None)


# ---------- the page ----------
LONG["long-barrows-of-talgarth-and-llangors"] = _page([
    ("Four long barrows of the first farmers lie on this page, all within two and a half miles of one another at the western foot of the Black Mountains, between Talgarth and Llangorse Lake. Ty-Isaf lies in a small field below Castell Dinas. A quarter of a mile away, Cwm Fforest hides in woodland beside a stream on the steep side of the Rhiangoll valley. To the north-west, Penywyrlod, a great long cairn found only in 1972, lies on a low ridge looking over the Llynfi and the Wye. To the west, on the pass between Mynydd Troed and Mynydd Llangorse, lies the long barrow of Mynydd Troed.[[cite:" + _ALL + "]]",
     "Mae pedwar hirgrug o waith y ffermwyr cyntaf ar y dudalen hon, i gyd o fewn dwy filltir a hanner i’w gilydd wrth droed gorllewinol y Mynyddoedd Duon, rhwng Talgarth a Llyn Syfaddan. Mae Tŷ-isaf mewn cae bach islaw Castell Dinas. Chwarter milltir i ffwrdd, mae Cwm Fforest ynghudd mewn coetir wrth nant ar ochr serth dyffryn Rhiangoll. I’r gogledd-orllewin, mae Pen-y-wyrlod, carnedd hir fawr na ddarganfuwyd tan 1972, ar grib isel yn edrych dros Lynfi a Gwy. I’r gorllewin, ar y bwlch rhwng Mynydd Troed a Mynydd Llan-gors, mae hirgrug Mynydd Troed.[[cite:" + _ALL + "]]"),
    ("All four were raised in the early Neolithic, the age of the first farmers of Wales, and all four belong to one family of tombs, the long cairns that archaeologists call Cotswold-Severn. They are part of a close group of such tombs round the Black Mountains. I give them here one by one, with what Cadw, the diggers and the old writers have recorded of each.[[cite:" + _ALL + "," + _BS + "]]",
     "Codwyd y pedwar yn y cyfnod Neolithig cynnar, oes ffermwyr cyntaf Cymru, ac mae’r pedwar yn perthyn i un teulu o feddrodau, y carneddau hir y mae archaeolegwyr yn eu galw’n Cotswold-Hafren. Maent yn rhan o grŵp clòs o feddrodau o’r fath o amgylch y Mynyddoedd Duon. Rwy’n eu rhoi yma fesul un, gyda’r hyn a gofnododd Cadw, y cloddwyr a’r hen ysgrifenwyr am bob un.[[cite:" + _ALL + "," + _BS + "]]"),
    ("|| Kind | Four Neolithic chambered long barrows and long cairns of the Cotswold-Severn family[[cite:" + _ALL + "]]",
     "|| Math | Pedwar hirgrug a charnedd hir siambrog Neolithig o deulu Cotswold-Hafren[[cite:" + _ALL + "]]"),
    ("|| Monuments | Ty-Isaf Long Barrow, Talgarth (BR006); Cwm Fforest Long Barrow, Talgarth (BR007); Penywyrlod Long Cairn, Talgarth (BR175); Mynydd Troed Long Barrow, Llangors (BR013)[[cite:" + _ALL + "]]",
     "|| Henebion | Hirgrug Tŷ-isaf, Talgarth (BR006); Hirgrug Cwm Fforest, Talgarth (BR007); Carnedd Hir Pen-y-wyrlod, Talgarth (BR175); Hirgrug Mynydd Troed, Llan-gors (BR013)[[cite:" + _ALL + "]]"),
    ("|| Where | Below Castell Dinas and in the Rhiangoll valley south of Talgarth; a ridge south-south-west of Talgarth; the pass between Mynydd Troed and Mynydd Llangorse; Brecknockshire, Powys[[cite:" + _ALL + "]]",
     "|| Ble | Islaw Castell Dinas ac yn nyffryn Rhiangoll i’r de o Dalgarth; crib i’r de-dde-orllewin o Dalgarth; y bwlch rhwng Mynydd Troed a Mynydd Llan-gors; Brycheiniog, Powys[[cite:" + _ALL + "]]"),
    ("|| Date | Early Neolithic; Ty-Isaf c. 4,200–3,000 BC (Cadw); a sheep bone from Penywyrlod about 3750 BC[[cite:" + _CT + "," + _AF + "]]",
     "|| Dyddiad | Neolithig cynnar; Tŷ-isaf tua 4,200–3,000 CC (Cadw); asgwrn dafad o Ben-y-wyrlod tua 3750 CC[[cite:" + _CT + "," + _AF + "]]"),
    ("|| Sizes | Ty-Isaf 95 ft long; Cwm Fforest 18 m by 6 m; Penywyrlod 60 m long, up to 25 m wide, about 3 m high; Mynydd Troed 26 m by 15 m (Cadw)[[cite:" + _ALL + "]]",
     "|| Maint | Tŷ-isaf 95 troedfedd o hyd; Cwm Fforest 18 m wrth 6 m; Pen-y-wyrlod 60 m o hyd, hyd at 25 m o led, tua 3 m o uchder; Mynydd Troed 26 m wrth 15 m (Cadw)[[cite:" + _ALL + "]]"),

    ("## Where Are the Long Barrows of Talgarth?",
     "## Ble Mae Hirgrugiau Talgarth?"),
    ("Talgarth stands where the Black Mountains drop to the broad valley of the Llynfi, the river that runs from Llangorse Lake to the Wye at Glasbury. Samuel Lewis, in his Topographical Dictionary of Wales, took the town’s name from its place in front of the Black Mountains. The parish once held three lordships, English Talgarth, Welsh Talgarth and Dinas, and the old borough stood on rising ground above the river Ennig.[[cite:" + _LT + ",tlg-lewis," + _LL + "]]",
     "Saif Talgarth lle mae’r Mynyddoedd Duon yn disgyn i ddyffryn llydan Llynfi, yr afon sy’n llifo o Lyn Syfaddan i Wy yn y Clas-ar-Wy. Tybiai Samuel Lewis, yn ei Topographical Dictionary of Wales, mai o’i safle o flaen cadwyn y Mynyddoedd Duon y daeth enw’r dref. Bu tair arglwyddiaeth yn y plwyf gynt, Talgarth Saesneg, Talgarth Gymreig a Dinas, a safai’r hen fwrdeistref ar godiad tir uwchlaw afon Enig.[[cite:" + _LT + ",tlg-lewis," + _LL + "]]"),
    ("South of the town a narrow valley climbs into the hills, the valley of the Rhiangoll, which leads through the pass to Crickhowell and the Usk. Above that pass stands Castell Dinas, which Lewis placed on the summit of a conical hill above the way to Crickhowell and the eastern parts of the Usk valley. Ty-Isaf lies 0.7 miles south-south-east of Castell Dinas, and Cwm Fforest a quarter of a mile north-north-east of Ty-Isaf, on the steep western side of the Rhiangoll valley.[[cite:" + _LT + "," + _CT + "," + _CF + "]]",
     "I’r de o’r dref mae dyffryn cul yn dringo i’r bryniau, dyffryn Rhiangoll, sy’n arwain drwy’r bwlch i Grucywel ac Wysg. Uwchben y bwlch hwnnw saif Castell Dinas, a osododd Lewis ar gopa bryn conigol uwchben y ffordd i Grucywel a rhannau dwyreiniol dyffryn Wysg. Mae Tŷ-isaf 0.7 milltir i’r de-dde-ddwyrain o Gastell Dinas, a Chwm Fforest chwarter milltir i’r gogledd-gogledd-ddwyrain o Dŷ-isaf, ar ochr orllewinol serth dyffryn Rhiangoll.[[cite:" + _LT + "," + _CT + "," + _CF + "]]"),
    ("West of the Rhiangoll rises Mynydd Troed, and south of it the round back of Mynydd Llangorse. The long barrow of Mynydd Troed lies on the south-facing slope by the pass between the two, 1.3 miles west-south-west of Ty-Isaf. Below, 2.3 miles further on to the west-south-west, Llangorse Lake holds the crannog, the island dwelling of the kings of Brycheiniog, which has its own page. Penywyrlod lies 2.5 miles north-west of Ty-Isaf, on a low ridge 1.4 miles south-south-west of Talgarth, looking out over the Llynfi and the Wye.[[cite:" + _CM + "," + _CP + "," + _LL + "]]",
     "I’r gorllewin o Riangoll cyfyd Mynydd Troed, ac i’r de ohono gefn crwn Mynydd Llan-gors. Mae hirgrug Mynydd Troed ar y llethr sy’n wynebu’r de wrth y bwlch rhwng y ddau, 1.3 milltir i’r gorllewin-de-orllewin o Dŷ-isaf. Islaw, 2.3 milltir ymhellach i’r gorllewin-de-orllewin, mae Llyn Syfaddan a’i grannog, preswylfa ynys brenhinoedd Brycheiniog, sydd â’i dudalen ei hun. Mae Pen-y-wyrlod 2.5 milltir i’r gogledd-orllewin o Dŷ-isaf, ar grib isel 1.4 milltir i’r de-dde-orllewin o Dalgarth, yn edrych allan dros Lynfi a Gwy.[[cite:" + _CM + "," + _CP + "," + _LL + "]]"),
    ("The hills are built of the Old Red Sandstone. When the Woolhope Naturalists’ Field Club of Hereford climbed Mynydd Troed on 24 May 1866, a paper by the Rev. Henry Griffiths was read to them on the summit, and it began: ‘Our standpoint at the moment is one of the upper beds of the socalled Devonian series.’ The same Devonian sandstone, split into slabs, makes the body of the great cairn of Penywyrlod.[[cite:" + _WH + "," + _CP + "]]",
     "O’r Hen Dywodfaen Coch y gwnaed y bryniau. Pan ddringodd Clwb Maes Naturiaethwyr Woolhope o Henffordd Fynydd Troed ar 24 Mai 1866, darllenwyd papur gan y Parch. Henry Griffiths iddynt ar y copa, ac fe ddechreuai: ‘Our standpoint at the moment is one of the upper beds of the socalled Devonian series.’ Yr un tywodfaen Defonaidd, wedi’i hollti’n slabiau, yw corff carnedd fawr Pen-y-wyrlod.[[cite:" + _WH + "," + _CP + "]]"),

    ("## What Is a Cotswold-Severn Long Cairn?",
     "## Beth Yw Carnedd Hir Cotswold-Hafren?"),
    ("In the south-east of Wales the first farmers built their tombs as long mounds of stone, broad at one end and narrow at the other, edged with walls of fine dry stone. At the broad end a forecourt was set between two curving arms of walling, the ‘horns’, where the living gathered. Inside the mound were stone chambers for the dead, opening either from the forecourt or from the long sides. Tombs of this kind are found on both sides of the Severn sea, through Glamorgan and Gwent and into the Cotswolds, and archaeologists call them the Cotswold-Severn family.[[cite:" + _CP + "," + _CM + "," + _NM + "]]",
     "Yn ne-ddwyrain Cymru codai’r ffermwyr cyntaf eu beddrodau’n dwmpathau hir o gerrig, yn llydan yn un pen ac yn gul yn y llall, a waliau o gerrig sych cain ar eu hymylon. Yn y pen llydan gosodid blaengwrt rhwng dwy fraich grom o walio, y ‘cyrn’, lle ymgasglai’r byw. Y tu mewn i’r twmpath roedd siambrau cerrig i’r meirw, yn agor naill ai o’r blaengwrt neu o’r ochrau hir. Ceir beddrodau o’r math hwn ar ddwy ochr Môr Hafren, drwy Forgannwg a Gwent ac i’r Cotswolds, ac mae archaeolegwyr yn eu galw’n deulu Cotswold-Hafren.[[cite:" + _CP + "," + _CM + "," + _NM + "]]"),
    ("Some of these tombs have a false portal: a doorway of great stones at the head of the forecourt that leads nowhere, with the real chambers set into the sides of the cairn behind it. Penywyrlod has one, ‘a false entrance portal of massive orthostats’ in Cadw’s words, between the horns of its forecourt. Ty-Isaf has one too: the National Museum’s catalogue of its Neolithic collections describes it as ‘a long cairn with a false portal at the end of the forecourt’.[[cite:" + _CP + "," + _NM + "]]",
     "Mae gan rai o’r beddrodau hyn borth ffug: drws o feini mawr ym mhen y blaengwrt nad yw’n arwain i unman, a’r siambrau go iawn wedi’u gosod yn ochrau’r garnedd y tu ôl iddo. Mae un gan Ben-y-wyrlod, ‘a false entrance portal of massive orthostats’ yng ngeiriau Cadw, rhwng cyrn ei flaengwrt. Mae un gan Dŷ-isaf hefyd: mae catalog yr Amgueddfa Genedlaethol o’i chasgliadau Neolithig yn ei disgrifio fel ‘a long cairn with a false portal at the end of the forecourt’.[[cite:" + _CP + "," + _NM + "]]"),
    ("The walls that held the edges of the cairn mattered as much as the chambers. At Penywyrlod a pair of drystone revetment walls defines the edges, the lower outer wall built of very thin, finely bedded stones. At Mynydd Troed the trenches of 1966 found a revetment wall on both sides of the barrow, built on the old ground surface, and on the east side it still stood twenty-two courses high. These were tombs built with care by people who knew their stone.[[cite:" + _CP + "," + _CM + "]]",
     "Roedd y waliau a ddaliai ymylon y garnedd yr un mor bwysig â’r siambrau. Ym Mhen-y-wyrlod mae pâr o waliau cynnal sych yn nodi’r ymylon, a’r wal allanol isaf wedi’i chodi o gerrig tenau iawn, mân eu haenau. Ym Mynydd Troed cafodd ffosydd 1966 hyd i wal gynnal ar ddwy ochr yr hirgrug, wedi’i chodi ar hen wyneb y tir, ac ar yr ochr ddwyreiniol safai o hyd yn ddau gwrs ar hugain o uchder. Beddrodau oedd y rhain a godwyd yn ofalus gan bobl a adwaenai eu carreg.[[cite:" + _CP + "," + _CM + "]]"),
    ("The family reaches across Wales. Tinkinswood stands near St Nicholas in the Vale of Glamorgan, 35 miles to the south. Parc le Breos lies in its dry valley in Gower, and Capel Garmon stands high above the Conwy valley, far to the north. Round the Black Mountains the tombs stand close together: Gwernvale by Crickhowell, these four round Talgarth, and the long barrows of Pipton, Ffostyll, Little Lodge and Pen-y-Wyrlod, Llanigon, to the north, which are told on the next page. Ffostyll is 3.6 miles north of Ty-Isaf.[[cite:" + _BS + "," + _NM + "]]",
     "Mae’r teulu’n ymestyn ar draws Cymru. Saif Tinkinswood ger Sain Nicolas ym Mro Morgannwg, 35 milltir i’r de. Mae Parc le Breos yn ei ddyffryn sych ym Mhenrhyn Gŵyr, a saif Capel Garmon yn uchel uwchben dyffryn Conwy, ymhell i’r gogledd. O amgylch y Mynyddoedd Duon saif y beddrodau’n agos at ei gilydd: Gwernvale ger Crucywel, y pedwar hyn o amgylch Talgarth, a hirgrugiau Pipton, Ffostyll, Little Lodge a Phen-y-wyrlod, Llanigon, i’r gogledd, a adroddir ar y dudalen nesaf. Mae Ffostyll 3.6 milltir i’r gogledd o Dŷ-isaf.[[cite:" + _BS + "," + _NM + "]]"),

    ("## Who Built the Long Barrows?",
     "## Pwy a Gododd yr Hirgrugiau?"),
    ("Farming came to Wales about six thousand years ago. The newcomers cleared the woods with stone axes and fire, sowed the first fields, and kept small, brown, wiry sheep much like the Soay sheep of today. They were the first farmers of Wales, among the forebears of the Britons who came after them, and the long cairns were the houses they built for their dead.[[cite:" + _AF + "]]",
     "Daeth ffermio i Gymru tua chwe mil o flynyddoedd yn ôl. Cliriodd y newydd-ddyfodiaid y coed â bwyeill carreg a thân, heu’r caeau cyntaf, a chadw defaid bach, brown, gwydn, tebyg iawn i ddefaid Soay heddiw. Hwy oedd ffermwyr cyntaf Cymru, ymhlith cyndeidiau’r Brythoniaid a ddaeth ar eu hôl, a’r carneddau hir oedd y tai a godwyd ganddynt i’w meirw.[[cite:" + _AF + "]]"),
    ("Penywyrlod gives a date to that world. A sheep bone from the tomb has been dated to about 3750 BC, so farming families were bringing their dead to this ridge above the Llynfi by then. Cadw dates Ty-Isaf to the early Neolithic, c. 4,200–3,000 BC, Cwm Fforest and Penywyrlod are early Neolithic in Cadw’s records too, and Neolithic pottery came from the trenches at Mynydd Troed.[[cite:" + _AF + "," + _CT + "," + _CF + "," + _CP + "," + _CM + "]]",
     "Mae Pen-y-wyrlod yn rhoi dyddiad i’r byd hwnnw. Dyddiwyd asgwrn dafad o’r beddrod i tua 3750 CC, felly roedd teuluoedd ffermio’n dod â’u meirw i’r grib hon uwchben Llynfi erbyn hynny. Mae Cadw yn dyddio Tŷ-isaf i’r cyfnod Neolithig cynnar, tua 4,200–3,000 CC, mae Cwm Fforest a Phen-y-wyrlod yn Neolithig cynnar yng nghofnodion Cadw hefyd, a chafwyd crochenwaith Neolithig yn y ffosydd ym Mynydd Troed.[[cite:" + _AF + "," + _CT + "," + _CF + "," + _CP + "," + _CM + "]]"),
    ("The places they chose say something of them. Penywyrlod stands on the brow of a ridge with views over the Llynfi–Wye basin and the northern Black Mountains. Mynydd Troed lies high on a pass between two mountains. Cwm Fforest lies tucked beside a stream in a steep valley. A great tomb was a gathering place and a grave at once, set on the land the families had cleared.[[cite:" + _CP + "," + _CM + "," + _CF + "]]",
     "Mae’r mannau a ddewiswyd ganddynt yn dweud rhywbeth amdanynt. Saif Pen-y-wyrlod ar ael crib â golwg dros fasn Llynfi a Gwy a gogledd y Mynyddoedd Duon. Mae Mynydd Troed yn uchel ar fwlch rhwng dau fynydd. Mae Cwm Fforest yn swatio wrth nant mewn dyffryn serth. Roedd beddrod mawr yn fan ymgynnull ac yn fedd ar unwaith, wedi’i osod ar y tir a gliriodd y teuluoedd.[[cite:" + _CP + "," + _CM + "," + _CF + "]]"),

    ("## What Is Ty-Isaf?",
     "## Beth Yw Tŷ-isaf?"),
    ("Ty-Isaf Long Barrow, scheduled monument BR006, lies in a small grass field 100 yards north-west of Ty-isaf farm, from which it takes its name; Tŷ Isaf in Cymraeg (Welsh) means simply the lower house. Cadw records it as a chambered long barrow of the early Neolithic, c. 4,200–3,000 BC, and its description is short and plain: ‘This barrow is 95ft long.’[[cite:" + _CT + "]]",
     "Mae Hirgrug Tŷ-isaf, heneb gofrestredig BR006, mewn cae glas bach 100 llath i’r gogledd-orllewin o fferm Tŷ-isaf, ac oddi wrthi y cafodd ei enw; ystyr Tŷ Isaf yw’r tŷ isaf. Mae Cadw yn ei gofnodi fel hirgrug siambrog o’r cyfnod Neolithig cynnar, tua 4,200–3,000 CC, ac mae ei ddisgrifiad yn fyr ac yn blaen: ‘This barrow is 95ft long.’[[cite:" + _CT + "]]"),
    ("Two chambers can be seen. Chamber A has lost its capstone. It measures 10 feet long by 4 feet wide, its end stones on the east and west are given as 3 feet and 1 foot 6 inches, and its floor is laid with small stones. Chamber B still has its capstone, 6 feet by 5 feet 6 inches, though its side stones may have been taken away. Upright stones protrude elsewhere from the mound, and Cadw notes that other chambers may have existed.[[cite:" + _CT + "]]",
     "Gellir gweld dwy siambr. Mae Siambr A wedi colli ei maen capan. Mae’n mesur 10 troedfedd o hyd a 4 troedfedd o led, rhoddir ei meini pen ar y dwyrain a’r gorllewin fel 3 troedfedd a throedfedd 6 modfedd, ac mae ei llawr wedi’i osod â cherrig mân. Mae Siambr B yn dal i gadw ei maen capan, 6 troedfedd wrth 5 troedfedd 6 modfedd, er efallai i’w meini ochr gael eu cludo ymaith. Mae meini unionsyth yn ymwthio o’r twmpath mewn mannau eraill, ac mae Cadw yn nodi efallai fod siambrau eraill wedi bod.[[cite:" + _CT + "]]"),
    ("Ty-Isaf was dug by W. F. Grimes, and his report, ‘The Excavation of Ty Isaf Long Cairn, Brecknockshire’, appeared in the Proceedings of the Prehistoric Society in 1939. The National Museum’s catalogue of its Neolithic collections describes Ty-Isaf as ‘a long cairn with a false portal at the end of the forecourt’, the mark of the Cotswold-Severn builders: a grand doorway facing the gathering place, with the burials set into the body of the cairn behind.[[cite:" + _GR + "," + _NM + "]]",
     "Cloddiwyd Tŷ-isaf gan W. F. Grimes, a chyhoeddwyd ei adroddiad, ‘The Excavation of Ty Isaf Long Cairn, Brecknockshire’, yn Proceedings of the Prehistoric Society yn 1939. Mae catalog yr Amgueddfa Genedlaethol o’i chasgliadau Neolithig yn disgrifio Tŷ-isaf fel ‘a long cairn with a false portal at the end of the forecourt’, nod adeiladwyr Cotswold-Hafren: drws mawreddog yn wynebu’r man ymgynnull, a’r claddedigaethau wedi’u gosod yng nghorff y garnedd y tu ôl.[[cite:" + _GR + "," + _NM + "]]"),

    ("## What Is Left at Cwm Fforest?",
     "## Beth Sydd ar Ôl yng Nghwm Fforest?"),
    ("Cwm Fforest Long Barrow, BR007, lies a quarter of a mile north-north-east of Ty-Isaf, beside the stream on the steep western side of the Rhiangoll valley, and today it stands in woodland. It is roughly rectangular, 18 metres long and 6 metres wide, laid out from north-west to south-east. Its north-west end rises 1.4 metres, with steep sides of turf, and the mound grows lower towards the south.[[cite:" + _CF + "]]",
     "Mae Hirgrug Cwm Fforest, BR007, chwarter milltir i’r gogledd-gogledd-ddwyrain o Dŷ-isaf, wrth y nant ar ochr orllewinol serth dyffryn Rhiangoll, ac mae’n sefyll mewn coetir heddiw. Mae’n fras yn betryal, 18 metr o hyd a 6 metr o led, wedi’i osod o’r gogledd-orllewin i’r de-ddwyrain. Cyfyd ei ben gogledd-orllewinol 1.4 metr, ag ochrau serth o dywarch, ac mae’r twmpath yn mynd yn is tua’r de.[[cite:" + _CF + "]]"),
    ("!! mon-cwm-fforest", "!! mon-cwm-fforest"),
    ("The stream has taken its share. A seasonal stream has eroded part of the barrow on the south-west side. About 12 metres from the north end lies what may be a chamber, roughly rectangular, about 1.5 metres from north to south and 2 metres from east to west, walled with dry stone on three sides to a height of 0.8 metres. Just south of it two large slabs lie across the barrow, and Cadw suggests they may cover an entrance passage.[[cite:" + _CF + "]]",
     "Mae’r nant wedi cymryd ei chyfran. Mae nant dymhorol wedi erydu rhan o’r hirgrug ar yr ochr dde-orllewinol. Tua 12 metr o’r pen gogleddol mae’r hyn a allai fod yn siambr, fras betryal, tua 1.5 metr o’r gogledd i’r de a 2 fetr o’r dwyrain i’r gorllewin, â waliau o gerrig sych ar dair ochr hyd at 0.8 metr o uchder. Ychydig i’r de ohoni mae dau slab mawr yn gorwedd ar draws yr hirgrug, ac mae Cadw yn awgrymu efallai eu bod yn gorchuddio cyntedd mynediad.[[cite:" + _CF + "]]"),
    ("The name is plain Cymraeg: cwm, a valley, and fforest, a forest. Cwm Fforest and Ty-Isaf are two tombs a quarter of a mile apart beneath Castell Dinas, raised by the same farming people of the early Neolithic.[[cite:" + _CF + "," + _CT + "]]",
     "Cymraeg plaen yw’r enw: cwm, a fforest. Dau feddrod chwarter milltir oddi wrth ei gilydd islaw Castell Dinas yw Cwm Fforest a Thŷ-isaf, wedi’u codi gan yr un bobl ffermio yn y cyfnod Neolithig cynnar.[[cite:" + _CF + "," + _CT + "]]"),

    ("## How Was Penywyrlod Found?",
     "## Sut y Darganfuwyd Pen-y-wyrlod?"),
    ("Penywyrlod Long Cairn, BR175, was hidden in plain sight. In 1972 the owner of the land began to quarry stone from a mound on the brow of a low ridge, taking it for a natural hill. When human bones and stone chambers came to light, the quarrying stopped. By then more than half of the southern end had been removed, but the rest of the cairn is, in Cadw’s words, substantially intact.[[cite:" + _CP + "]]",
     "Roedd Carnedd Hir Pen-y-wyrlod, BR175, ynghudd yng ngolwg pawb. Yn 1972 dechreuodd perchennog y tir chwarela cerrig o dwmpath ar ael crib isel, gan dybio mai bryn naturiol ydoedd. Pan ddaeth esgyrn dynol a siambrau cerrig i’r golwg, peidiodd y chwarela. Erbyn hynny roedd dros hanner y pen deheuol wedi’i symud, ond mae gweddill y garnedd, yng ngeiriau Cadw, yn gyfan i raddau helaeth.[[cite:" + _CP + "]]"),
    ("Hubert Savory carried out limited excavation and recording, and the tomb was published in 1984 by William Britnell and Savory together with Gwernvale, the long cairn by Crickhowell dug in 1977 and 1978 when the road there was widened. Their report set out how the long cairns of the Black Mountains were built and used.[[cite:" + _CP + "," + _BS + "]]",
     "Gwnaeth Hubert Savory gloddio a chofnodi cyfyngedig, a chyhoeddwyd y beddrod yn 1984 gan William Britnell a Savory ynghyd â Gwernvale, y garnedd hir ger Crucywel a gloddiwyd yn 1977 a 1978 pan ledwyd y ffordd yno. Dangosodd eu hadroddiad sut y codwyd ac y defnyddiwyd carneddau hir y Mynyddoedd Duon.[[cite:" + _CP + "," + _BS + "]]"),
    ("Cadw calls Penywyrlod ‘a very large long cairn of Cotswold-Severn type’. It is trapezoid, 60 metres long, up to 25 metres wide and about 3 metres high, the largest of the four on this page by far. Its broad end lies uphill to the south-east, where a ‘horned’ or lobed forecourt flanks a false entrance portal of massive upright stones, and what may be its capstone lies on the mound.[[cite:" + _CP + "]]",
     "Mae Cadw yn galw Pen-y-wyrlod yn ‘a very large long cairn of Cotswold-Severn type’. Mae’n drapesoid, 60 metr o hyd, hyd at 25 metr o led a thua 3 metr o uchder, y fwyaf o bell ffordd o’r pedair ar y dudalen hon. Mae ei phen llydan i fyny’r llethr tua’r de-ddwyrain, lle mae blaengwrt ‘corniog’ neu labedog o boptu porth mynediad ffug o feini unionsyth anferth, a’r hyn a allai fod yn faen capan iddi’n gorwedd ar y twmpath.[[cite:" + _CP + "]]"),
    ("The body of the cairn is made of tightly packed slabs of the local Devonian sandstone, the stone of the hills around it. Its edges are held by a pair of drystone revetment walls, and the lower, outer wall is built of very thin, finely bedded stones, laid course on course. The sheep bone dated to about 3750 BC came from this tomb.[[cite:" + _CP + "," + _AF + "]]",
     "Mae corff y garnedd wedi’i wneud o slabiau tynn o’r tywodfaen Defonaidd lleol, carreg y bryniau o’i chwmpas. Delir ei hymylon gan bâr o waliau cynnal sych, ac mae’r wal isaf, allanol, wedi’i chodi o gerrig tenau iawn, mân eu haenau, wedi’u gosod gwrs ar gwrs. O’r beddrod hwn y daeth yr asgwrn dafad a ddyddiwyd i tua 3750 CC.[[cite:" + _CP + "," + _AF + "]]"),

    ("## What Does the Name Penywyrlod Mean?",
     "## Beth Yw Ystyr yr Enw Pen-y-wyrlod?"),
    ("Cadw gives the name in two forms, Penywyrlod and Pen-yr-wrlodd. Its last part is the Cymraeg word gwyrlod, a form of gweirglodd, meaning meadow or rich low-lying land, as the University of Wales Dictionary records it. Pen y wyrlod is the head or top of the meadow, a fair name for a ridge rising above the low ground of the Llynfi.[[cite:" + _CP + "," + _GP + "]]",
     "Mae Cadw yn rhoi’r enw mewn dwy ffurf, Penywyrlod a Pen-yr-wrlodd. Ei ran olaf yw’r gair Cymraeg gwyrlod, ffurf ar gweirglodd, sef dôl neu ddoldir, fel y’i cofnodir gan Eiriadur Prifysgol Cymru. Pen y wyrlod yw pen neu ben uchaf y weirglodd, enw teg ar grib sy’n codi uwchlaw tir isel Llynfi.[[cite:" + _CP + "," + _GP + "]]"),
    ("The name is an old one in this corner of the parish of Talgarth. A house called Penywrlodd, near Trefeca, appears in the diary of Howell Harris, the religious reformer, who was born at Trefeca in 1714. When he was admitted to the Brecon Society he offered to take the poor of the county into his care, ‘and I proposed giving Penywrlodd House (near Trevecka) gratis.’[[cite:" + _JH + "," + _DH + "]]",
     "Mae’r enw’n hen yn y gornel hon o blwyf Talgarth. Mae tŷ o’r enw Penywrlodd, ger Trefeca, yn ymddangos yn nyddiadur Hywel Harris, y diwygiwr crefyddol, a aned yn Nhrefeca yn 1714. Pan dderbyniwyd ef i Gymdeithas Aberhonddu cynigiodd gymryd tlodion y sir dan ei ofal, ‘and I proposed giving Penywrlodd House (near Trevecka) gratis.’[[cite:" + _JH + "," + _DH + "]]"),
    ("One thing must be kept clear. There are two Pen-y-wyrlods among the long barrows of Brecknockshire. This one, BR175, is the great cairn by Talgarth found in 1972. The other, Pen-y-Wyrlod, Llanigon, BR012, is a smaller long barrow near Hay-on-Wye, dug by the Woolhope Club in 1920 and 1921, and it is told on the next page. They are two different places.[[cite:" + _CP + "]]",
     "Rhaid cadw un peth yn glir. Mae dau Ben-y-wyrlod ymhlith hirgrugiau Brycheiniog. Hon, BR175, yw’r garnedd fawr ger Talgarth a ddarganfuwyd yn 1972. Y llall, Pen-y-wyrlod, Llanigon, BR012, yw hirgrug llai ger y Gelli Gandryll, a gloddiwyd gan Glwb Woolhope yn 1920 a 1921, ac fe’i hadroddir ar y dudalen nesaf. Dau le gwahanol ydynt.[[cite:" + _CP + "]]"),

    ("## What Lies on Mynydd Troed?",
     "## Beth Sydd ar Fynydd Troed?"),
    ("Mynydd Troed stands at the western end of the Black Mountains. The Woolhope writer of 1866 called it ‘the lofty mountain called “Mynydd Troed”’, and from its summit he wrote of ‘perhaps, the most varied and extensive view afforded by the Black Mountains. The Mynydd Troed is the most westerly point of the range, and stretches out boldly into the valley much further than its neighbours.’ To the south, he wrote, ‘the lake of Llangorse, or Llynsafeddan, lay at the foot of the mountain’.[[cite:" + _WH + "]]",
     "Saif Mynydd Troed ym mhen gorllewinol y Mynyddoedd Duon. Galwodd ysgrifennwr Woolhope yn 1866 ef yn ‘the lofty mountain called “Mynydd Troed”’, ac o’i gopa ysgrifennodd am ‘perhaps, the most varied and extensive view afforded by the Black Mountains. The Mynydd Troed is the most westerly point of the range, and stretches out boldly into the valley much further than its neighbours.’ I’r de, meddai, gorweddai llyn Llan-gors, neu Lyn Syfaddan, wrth droed y mynydd.[[cite:" + _WH + "]]"),
    ("!! mon-mynydd-troed", "!! mon-mynydd-troed"),
    ("The members had come by carriage from Talgarth station ‘up a gradual ascent of some three miles length to the foot of the Mynydd Troed’, and there, ‘leaving the fosses and mounds of Castle Dinas to the left, the gentlemen at once began the ascent.’ The account names no tomb. Cadw records that the long barrow on the pass was first identified in 1921, by O. G. S. Crawford.[[cite:" + _WH + "," + _CM + "]]",
     "Roedd yr aelodau wedi dod mewn cerbydau o orsaf Talgarth i fyny llethr graddol tua thair milltir at droed Mynydd Troed, ac yno, gan adael ffosydd a thwmpathau Castell Dinas ar y chwith, dechreusant ddringo ar unwaith. Nid yw’r adroddiad yn enwi’r un beddrod. Mae Cadw yn cofnodi i’r hirgrug ar y bwlch gael ei adnabod gyntaf yn 1921, gan O. G. S. Crawford.[[cite:" + _WH + "," + _CM + "]]"),
    ("Mynydd Troed Long Barrow, BR013, lies on a south-facing slope by the pass between Mynydd Troed and Mynydd Llangorse. It measures 26 metres by 15 metres and stands 1.4 metres high, laid out roughly from north-east to south-west. Its shape is sub-rectangular, with a squared north end and a rounded tail to the south.[[cite:" + _CM + "]]",
     "Mae Hirgrug Mynydd Troed, BR013, ar lethr sy’n wynebu’r de wrth y bwlch rhwng Mynydd Troed a Mynydd Llan-gors. Mae’n mesur 26 metr wrth 15 metr ac yn sefyll 1.4 metr o uchder, wedi’i osod yn fras o’r gogledd-ddwyrain i’r de-orllewin. Mae ei siâp yn is-betryal, â phen gogleddol sgwâr a chynffon gron tua’r de.[[cite:" + _CM + "]]"),
    ("Three hollows mark its top. In the northern one stand the exposed uprights of a chamber: two stones side by side, set nearly at right angles, and a third 1.5 metres to the south, thought to form a chamber facing east. More uprights may mark more chambers. W. F. Grimes recorded the barrow in 1926, drawing a sketch plan of three uprights amid much disturbance.[[cite:" + _CM + "]]",
     "Mae tri phant yn nodi ei ben. Yn yr un gogleddol saif meini unionsyth siambr yn y golwg: dau faen ochr yn ochr, bron ar ongl sgwâr, a thrydydd 1.5 metr i’r de, y tybir eu bod yn ffurfio siambr yn wynebu’r dwyrain. Efallai fod rhagor o feini’n dynodi rhagor o siambrau. Cofnododd W. F. Grimes yr hirgrug yn 1926, gan dynnu cynllun bras o dri maen unionsyth ynghanol llawer o aflonyddu.[[cite:" + _CM + "]]"),
    ("In 1966 two trenches were cut into the sides of the barrow to recover the soils buried beneath it for environmental study. They found the revetment wall on both sides, built on the old ground surface. On the west side it had fallen; on the east it was held up by a ‘canted pile of slabs’ and still stood 22 courses, 0.43 metres, high. Struck flints and Neolithic pottery were found in the trenches.[[cite:" + _CM + "]]",
     "Yn 1966 torrwyd dwy ffos i ochrau’r hirgrug i adfer y priddoedd a gladdwyd oddi tano i’w hastudio. Cawsant hyd i’r wal gynnal ar y ddwy ochr, wedi’i chodi ar hen wyneb y tir. Ar yr ochr orllewinol roedd wedi cwympo; ar y dwyrain fe’i daliwyd i fyny gan ‘canted pile of slabs’ a safai o hyd yn 22 cwrs, 0.43 metr, o uchder. Cafwyd callestr wedi’i naddu a chrochenwaith Neolithig yn y ffosydd.[[cite:" + _CM + "]]"),

    ("## How Do the Four Tombs Belong to Talgarth’s Story?",
     "## Sut Mae’r Pedwar Beddrod yn Perthyn i Hanes Talgarth?"),
    ("The land of these tombs became, thousands of years later, the heart of a kingdom. Talgarth became the chief royal residence of Brycheiniog, the kingdom named from Brychan, where, in J. E. Lloyd’s words, ‘Brychan himself is said to have held kingly state’; Brychan’s family is counted among the three saintly tribes of Wales. The island dwelling of later kings of Brycheiniog stood in Llangorse Lake, below Mynydd Troed, and in the Middle Ages the castle of Castell Dinas was raised above the pass, over Ty-Isaf and Cwm Fforest.[[cite:tlg-lloyd-brycheiniog," + _DB + "," + _LL + "," + _LT + "]]",
     "Daeth tir y beddrodau hyn, filoedd o flynyddoedd yn ddiweddarach, yn galon teyrnas. Daeth Talgarth yn brif lys brenhinol Brycheiniog, y deyrnas a enwyd ar ôl Brychan, lle, yng ngeiriau J. E. Lloyd, ‘Brychan himself is said to have held kingly state’; cyfrifir teulu Brychan ymhlith tri llwyth saint Cymru. Safai preswylfa ynys brenhinoedd diweddarach Brycheiniog yn Llyn Syfaddan, islaw Mynydd Troed, ac yn yr Oesoedd Canol codwyd castell Castell Dinas uwchben y bwlch, dros Dŷ-isaf a Chwm Fforest.[[cite:tlg-lloyd-brycheiniog," + _DB + "," + _LL + "," + _LT + "]]"),
    ("The long barrows were here before all of them. Ty-Isaf and Cwm Fforest at the mouth of the Rhiangoll, Mynydd Troed on its high pass, and Penywyrlod on its ridge above the Llynfi were raised by farming families who had cleared the same fields and climbed the same hills, more than four thousand years before Brychan. North of Penywyrlod, 1.9 miles away, stands Bronllys Castle, and 2.7 miles to the north-east lie the twin long barrows of Ffostyll, the first of the group told on the next page.[[cite:" + _ALL + "," + _AF + "]]",
     "Roedd yr hirgrugiau yma o flaen pob un ohonynt. Codwyd Tŷ-isaf a Chwm Fforest wrth geg Rhiangoll, Mynydd Troed ar ei fwlch uchel, a Phen-y-wyrlod ar ei grib uwchben Llynfi gan deuluoedd ffermio a gliriodd yr un caeau ac a ddringodd yr un bryniau, fwy na phedair mil o flynyddoedd cyn Brychan. I’r gogledd o Ben-y-wyrlod, 1.9 milltir i ffwrdd, saif Castell Bronllys, a 2.7 milltir i’r gogledd-ddwyrain mae dau hirgrug Ffostyll, y cyntaf o’r grŵp a adroddir ar y dudalen nesaf.[[cite:" + _ALL + "," + _AF + "]]"),
    ("Taken together, the four tell the story of the long cairns of Wales in one small corner of Brycheiniog. Ty-Isaf, dug by Grimes, shows the false portal of the Cotswold-Severn builders and its two chambers, one still roofed. Cwm Fforest, worn by its stream, keeps a walled chamber under the trees. Penywyrlod, saved in 1972 when the quarrying stopped, is the great one, 60 metres of Devonian stone walled with fine courses and dated by a sheep’s bone to about 3750 BC. Mynydd Troed, found by Crawford in 1921, holds its chamber and its walls on the pass above Llangorse Lake. They are houses of the dead raised by the first farmers of Wales, and they are kept in the fields and woods of Brycheiniog to this day.[[cite:" + _ALL + "," + _GR + "," + _NM + "," + _AF + "]]",
     "Gyda’i gilydd, mae’r pedwar yn adrodd hanes carneddau hir Cymru mewn un gornel fach o Frycheiniog. Mae Tŷ-isaf, a gloddiwyd gan Grimes, yn dangos porth ffug adeiladwyr Cotswold-Hafren a’i ddwy siambr, un â’i tho o hyd. Mae Cwm Fforest, wedi’i dreulio gan ei nant, yn cadw siambr â waliau dan y coed. Pen-y-wyrlod, a achubwyd yn 1972 pan beidiodd y chwarela, yw’r un fawr, 60 metr o garreg Ddefonaidd â waliau o gyrsiau cain, wedi’i dyddio gan asgwrn dafad i tua 3750 CC. Mae Mynydd Troed, a ganfuwyd gan Crawford yn 1921, yn cadw ei siambr a’i waliau ar y bwlch uwchben Llyn Syfaddan. Tai’r meirw ydynt, wedi’u codi gan ffermwyr cyntaf Cymru, ac fe’u cedwir yng nghaeau a choedydd Brycheiniog hyd heddiw.[[cite:" + _ALL + "," + _GR + "," + _NM + "," + _AF + "]]"),

    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddrodau Mawr Cerrig Cymru"),
    ("-> place-long-barrows-of-gwernyfed-and-llanigon.html | The Long Barrows of Pipton, Ffostyll, Little Lodge and Pen-y-Wyrlod",
     "-> place-long-barrows-of-gwernyfed-and-llanigon.html | Hirgrugiau Pipton, Ffostyll, Little Lodge a Phen-y-wyrlod"),
    ("-> place-gwernvale-garn-coch-and-bailey-bach.html | Gwernvale, Garn Coch and Bailey Bach",
     "-> place-gwernvale-garn-coch-and-bailey-bach.html | Gwernvale, Garn Goch a Bailey Bach"),
    ("-> place-castell-dinas-talgarth.html | Castell Dinas above the Rhiangoll",
     "-> place-castell-dinas-talgarth.html | Castell Dinas uwchben Rhiangoll"),
    ("-> place-talgarth.html | Talgarth and Llys Brychan",
     "-> place-talgarth.html | Talgarth a Llys Brychan"),
    ("-> town-talgarth.html | The Town of Talgarth",
     "-> town-talgarth.html | Tref Talgarth"),
    ("-> place-cantref-talgarth.html | Cantref Talgarth",
     "-> place-cantref-talgarth.html | Cantref Talgarth"),
    ("-> person-brychan.html | Brychan, King of Brycheiniog",
     "-> person-brychan.html | Brychan, Brenin Brycheiniog"),
    ("-> place-llangorse-crannog.html | Llangorse Crannog",
     "-> place-llangorse-crannog.html | Crannog Llan-gors"),
    ("-> place-bronllys-castle.html | Bronllys Castle",
     "-> place-bronllys-castle.html | Castell Bronllys"),
    ("-> place-tinkinswood.html | Tinkinswood Burial Chamber",
     "-> place-tinkinswood.html | Siambr Gladdu Tinkinswood"),
    ("-> place-parclebreos.html | Parc le Breos Burial Chamber",
     "-> place-parclebreos.html | Siambr Gladdu Parc le Breos"),
    ("-> place-capel-garmon-chambered-tomb.html | Capel Garmon Chambered Tomb",
     "-> place-capel-garmon-chambered-tomb.html | Beddrod Siambr Capel Garmon"),
])

PLACES = [
    ("long-barrows-of-talgarth-and-llangors", "The Long Barrows of Talgarth and Llangors", "Hirgrugiau Talgarth a Llan-gors", "ancient", 51.95398, -3.19182,
     "Neolithic", "dolmen", "",
     "Four Neolithic long barrows of the Cotswold-Severn family at the foot of the Black Mountains: Ty-Isaf and Cwm Fforest below Castell Dinas, the great long cairn of Penywyrlod found in 1972, and Mynydd Troed on the pass above Llangorse Lake.",
     "Pedwar hirgrug Neolithig o deulu Cotswold-Hafren wrth droed y Mynyddoedd Duon: Tŷ-isaf a Chwm Fforest islaw Castell Dinas, carnedd hir fawr Pen-y-wyrlod a ddarganfuwyd yn 1972, a Mynydd Troed ar y bwlch uwchben Llyn Syfaddan."),
]

PHOTOS = {
 "long-barrows-of-talgarth-and-llangors": ("Ty Isaf Chambered Long Cairn - geograph.org.uk - 6741522.jpg", "The long mound of Ty-Isaf below the Black Mountains near Talgarth", "Twmpath hir Tŷ-isaf dan y Mynyddoedd Duon ger Talgarth", "Sandy Gerrard, CC BY-SA 2.0"),
}
