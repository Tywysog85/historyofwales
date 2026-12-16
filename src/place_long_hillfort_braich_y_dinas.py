"""Braich y Dinas, Penmaenmawr: the great stone hillfort on the summit of Penmaen Mawr, described by Sir John Wynn and
Thomas Pennant, surveyed and dug by Harold Hughes from 1911 to 1922 while the granite quarry advanced, and now entirely
quarried away. Ten-minute hillfort page, batch 2 (15 Dec 2026), writer b. Place id "braich-y-dinas", page
place-braich-y-dinas.html.

Sources read 15 Dec 2026 (prefix bydn-): Coflein (RCAHMW) NPRN 56668 (Caernarvonshire Inventory I, 1956, no. 252, with
T. Driver's note of 2011) and NPRN 407068 Graig Lwyd, read in the browser on the PC; Thomas Pennant, Tours in Wales,
ed. Rhys (1883) vol. III pp. 106-112 (archive.org toursinwales03penn); Welsh Journals (NLW) search text of Archaeologia
Cambrensis 1877 (Braich y Ddinas), Harold Hughes's reports of 1912, 1913, 1915 and 1923, his notes of 1934 (bronze
mount) and 1937 (bracelets and coins), W. E. Griffiths, Excavations on Penmaenmawr, 1950 (Arch. Camb. 1954), and
R. E. M. Wheeler, Roman and Native in Wales (Trans. Cymmrodorion 1920-21); George Smith, Hillforts and Hut Groups of
North-West Wales, with the box "The Lost Hillfort", Internet Archaeology 48 (2018).
House rules (EDITORIAL.md): no feelings, no "I visited"; Britons, never Celts; miles and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"

CITES["bydn-coflein"] = src(
    "Coflein 56668", "Coflein 56668", "Braich-y-Dinas Hillfort, Penmaenmawr (NPRN 56668)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): Caernarvonshire Inventory I, East "
    "(1956), pp. 85-86, site 252; note by T. Driver (2011)",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): Caernarvonshire Inventory I, East (1956), tt. 85-86, safle 252; nodyn "
    "gan T. Driver (2011)",
    "An important hillfort on Penmaen Mawr, now entirely destroyed; massive ramparts of roughly coursed rubble, standing "
    "in places 9 ft high and 8 to 15 ft thick; 90 or more huts, mostly oval, 10 to 20 ft across, with walls 5 or 6 ft "
    "thick; all dateable objects of AD 100-400; all the Samian pottery and four of the six coins came from between the "
    "outer and middle ramparts; saddle querns but no rotary querns. Driver (2011): the plan shows a smaller summit "
    "enclosure with successive annexes down the slope to the south and south-east, a long-lived fort; summit cairns "
    "perhaps of the early Bronze Age.",
    "Bryngaer bwysig ar Benmaen-mawr, sydd bellach wedi’i dinistrio’n llwyr; rhagfuriau anferth o rwbel mewn cyrsiau "
    "bras, yn sefyll mewn mannau 9 troedfedd o uchder ac 8 i 15 troedfedd o drwch; 90 neu fwy o gytiau, hirgrwn gan "
    "mwyaf, 10 i 20 troedfedd ar draws, â muriau 5 neu 6 troedfedd o drwch; pob gwrthrych y gellir ei ddyddio o 100-400 "
    "OC; daeth yr holl grochenwaith Samaidd a phedwar o’r chwe darn arian o rhwng y rhagfuriau allanol a chanol; "
    "breuanau cyfrwy ond dim breuanau troi. Driver (2011): mae’r cynllun yn dangos clostir llai ar y copa ag atodiadau "
    "olynol i lawr y llethr i’r de a’r de-ddwyrain, caer hirhoedlog; carneddau ar y copa, o’r Oes Efydd gynnar efallai.",
    url="https://coflein.gov.uk/en/site/56668")

CITES["bydn-pennant"] = src(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. III, pp. 106-112",
    "Thomas Pennant, Tours in Wales, edited by John Rhys (Caernarvon, 1883); archive.org",
    "Thomas Pennant, Tours in Wales, golygwyd gan John Rhys (Caernarfon, 1883); archive.org",
    "The old road over Penmaen Mawr, made safe by John Sylvester about 1772; the fortifications on the summit, described "
    "in Camden from notes of Sir John Wynn of Gwydir, found ‘very just’; St Seiriol’s chapel or ‘Gweli’ on the way up; "
    "the height measured by Mr Caswell for Flamsteed at 1,545 ft from the sands; three if not four walls, one 9 ft high "
    "and 7½ ft thick; innumerable small round buildings 12 to 18 ft across, some only 5; zig-zag roads walled on both "
    "sides on the north-west and south-east; a group of cells on the top, one in the centre and five round it; a well cut "
    "in the live rock, always full; ‘of the same kind’ as Carn Madryn, Carn Boduan and Tre’r Ceiri; it covered the "
    "passage into Anglesey; the great stone circle of ten upright stones, 80 ft across, above Gwddw Glas.",
    "Yr hen ffordd dros Benmaen-mawr, a wnaed yn ddiogel gan John Sylvester tua 1772; yr amddiffynfeydd ar y copa, a "
    "ddisgrifiwyd yn Camden o nodiadau Syr John Wynn o Wydir, ‘yn gywir iawn’; capel Seiriol neu ‘Wely’ ar y ffordd i "
    "fyny; yr uchder a fesurwyd gan Mr Caswell i Flamsteed, 1,545 troedfedd o’r traeth; tri mur os nad pedwar, un 9 "
    "troedfedd o uchder a 7½ troedfedd o drwch; adeiladau crwn bach dirifedi 12 i 18 troedfedd ar draws, rhai’n ddim ond "
    "5; ffyrdd igam-ogam â muriau ar y ddwy ochr ar y gogledd-orllewin a’r de-ddwyrain; grŵp o gelloedd ar y copa, un yn "
    "y canol a phump o’i amgylch; ffynnon wedi’i thorri yn y graig, bob amser yn llawn; ‘o’r un math’ â Charn Fadryn, "
    "Carn Boduan a Thre’r Ceiri; gwarchodai’r ffordd i Fôn; y cylch cerrig mawr o ddeg maen ar eu sefyll, 80 troedfedd "
    "ar draws, uwchben Gwddw Glas.",
    url="https://archive.org/details/toursinwales03penn")

CITES["bydn-ac1877"] = src(
    "Arch. Camb. 1877", "Arch. Camb. 1877", "Braich y Ddinas",
    "Archaeologia Cambrensis, 4th series, no. 31 (July 1877), pp. 220 ff.; Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis, 4edd gyfres, rhif 31 (Gorffennaf 1877), tt. 220 ymlaen; Cylchgronau Cymru, Llyfrgell "
    "Genedlaethol Cymru",
    "The ancient fortified town of Braich y Ddinas, on the summit of Penmaenmawr, long described by Camden, Pownall, "
    "Pennant and others, but never with a plan fairly showing its state; the article gives one, and quotes Pennant on "
    "the summit cells and the rock-cut well; Pownall had called Sir John Wynn’s view that it was a fortress ‘absurd’.",
    "Tref gaerog hynafol Braich y Ddinas, ar gopa Penmaen-mawr, a ddisgrifiwyd ers tro gan Camden, Pownall, Pennant ac "
    "eraill, ond byth â chynllun yn dangos ei chyflwr yn deg; mae’r erthygl yn rhoi un, ac yn dyfynnu Pennant am "
    "gelloedd y copa a’r ffynnon yn y graig; roedd Pownall wedi galw barn Syr John Wynn mai caer oedd hi yn ‘hurt’.",
    url=_WJ + "2919943/3001914/77")

CITES["bydn-hughes1912"] = src(
    "Hughes, Arch. Camb. 1912", "Hughes, Arch. Camb. 1912",
    "Prehistoric Remains on Penmaenmawr (known as Braich y Ddinas): Report on the Survey and Excavations",
    "Harold Hughes, Archaeologia Cambrensis, 6th series, vol. 12 (April 1912), pp. 169 ff.; Welsh Journals",
    "Harold Hughes, Archaeologia Cambrensis, 6ed gyfres, cyf. 12 (Ebrill 1912), tt. 169 ymlaen; Cylchgronau Cymru",
    "In 1909 the quarrying on Penmaenmawr had advanced so far that part of the outer fortifications on the north-west "
    "had come within the workings; the part of the outer wall on the north-west was quarried away before the survey "
    "began; Brundrit and Co., the granite quarry owners (J. H. Higson, managing director), gave leave and lent quarrymen "
    "to dig under Hughes’s direction; a bronze brooch ‘decidedly of a late La Tene type’, and pottery of the Roman period.",
    "Yn 1909 roedd y chwarela ar Benmaen-mawr wedi symud mor bell nes bod rhan o’r amddiffynfeydd allanol ar y "
    "gogledd-orllewin o fewn y gweithfeydd; chwarelwyd rhan o’r mur allanol ar y gogledd-orllewin cyn dechrau’r arolwg; "
    "rhoddodd Brundrit and Co., perchnogion y chwarel ithfaen (J. H. Higson, rheolwr-gyfarwyddwr), ganiatâd a benthyg "
    "chwarelwyr i gloddio dan gyfarwyddyd Hughes; cafwyd tlws efydd ‘yn bendant o fath La Tène diweddar’, a chrochenwaith o’r cyfnod Rhufeinig.",
    url=_WJ + "4718179/4724545/222")

CITES["bydn-hughes1913"] = src(
    "Hughes, Arch. Camb. 1913", "Hughes, Arch. Camb. 1913",
    "Prehistoric Remains on Penmaenmawr (known as Braich y Ddinas): second report",
    "Harold Hughes, Archaeologia Cambrensis, 6th series, vol. 13 (1913), pp. 399-404; Welsh Journals",
    "Harold Hughes, Archaeologia Cambrensis, 6ed gyfres, cyf. 13 (1913), tt. 399-404; Cylchgronau Cymru",
    "The pottery alone proves that the place was lived in during the Roman occupation; the people seem to have been on "
    "friendly terms with the Roman rulers, who would never have allowed a hostile people to hold a strong post "
    "overlooking the road of communication along the coast; huts with hearth-stones, pebbles used as sling-stones and "
    "pot-boilers.",
    "Mae’r crochenwaith ar ei ben ei hun yn profi bod pobl yn byw yno yn ystod y cyfnod Rhufeinig; mae’n ymddangos bod y "
    "bobl ar delerau da â’r llywodraethwyr Rhufeinig, na fyddent byth wedi caniatáu i bobl elyniaethus ddal safle cryf "
    "uwchben y ffordd ar hyd yr arfordir; cytiau â cherrig aelwyd, cerrig crynion a ddefnyddiwyd fel cerrig ffon dafl "
    "a cherrig berwi.",
    url=_WJ + "4718179/4725040/403")

CITES["bydn-hughes1915"] = src(
    "Hughes, Arch. Camb. 1915", "Hughes, Arch. Camb. 1915",
    "Prehistoric Remains on Penmaenmawr (known as Braich y Ddinas): Third Report on the Survey and Excavations",
    "Harold Hughes, Archaeologia Cambrensis, 6th series, vol. 15 (1915), pp. 17 ff.; Welsh Journals",
    "Harold Hughes, Archaeologia Cambrensis, 6ed gyfres, cyf. 15 (1915), tt. 17 ymlaen; Cylchgronau Cymru",
    "With the consent and help of the North Wales Granite Company, huts N to V were dug in May 1914; photographs of the "
    "inner north-west wall, since destroyed by quarrying; hut P an elongated oval with a narrow entrance passage.",
    "Gyda chaniatâd a chymorth Cwmni Ithfaen Gogledd Cymru, cloddiwyd cytiau N i V ym Mai 1914; lluniau o’r mur mewnol "
    "gogledd-orllewinol, a ddinistriwyd wedyn gan y chwarela; cwt P yn hirgrwn hir â thramwyfa fynediad gul.",
    url=_WJ + "4718179/4726082/40")

CITES["bydn-hughes1923"] = src(
    "Hughes, Arch. Camb. 1923", "Hughes, Arch. Camb. 1923",
    "Prehistoric Remains on Penmaenmawr (known as Braich y Dinas): Fifth Report on the Survey and Excavations",
    "H. Harold Hughes, Archaeologia Cambrensis, 7th series, vol. 3 (1923), pp. 243 ff.; Welsh Journals",
    "H. Harold Hughes, Archaeologia Cambrensis, 7fed gyfres, cyf. 3 (1923), tt. 243 ymlaen; Cylchgronau Cymru",
    "A grant of fifty pounds paid for digging in the autumn of 1922, with Goronwy ap Griffith camping on the mountain; "
    "denarii of Nerva, Trajan and Hadrian, identified by Willoughby Gardner; Samian ware of the late first or early "
    "second century, dated by Dr Wheeler; many pieces of amphorae in hut T2, probably cast-offs from Segontium or "
    "Kanovium; spindle-whorls, mullers, a glass bead like those of Moel Trigarn and Segontium; the evidence favours a "
    "more intensive occupation in the second century; thanks to the Penmaenmawr and North Wales Granite Co.",
    "Talodd grant o hanner can punt am gloddio yn hydref 1922, gyda Goronwy ap Griffith yn gwersylla ar y mynydd; "
    "denarii Nerva, Trajan a Hadrian, a adnabuwyd gan Willoughby Gardner; llestri Samaidd o ddiwedd y ganrif gyntaf neu "
    "ddechrau’r ail, a ddyddiwyd gan Dr Wheeler; llawer o ddarnau o amfforâu yng nghwt T2, wedi’u taflu o Segontium neu "
    "Kanovium mae’n debyg; troellau gwerthyd, breuanau llaw, glain gwydr fel rhai Moel Trigarn a Segontium; mae’r "
    "dystiolaeth o blaid byw dwysach yn yr ail ganrif; diolch i’r Penmaenmawr and North Wales Granite Co.",
    url=_WJ + "4718179/4730517/276")

CITES["bydn-wheeler"] = src(
    "Wheeler, Roman and Native in Wales", "Wheeler, Roman and Native in Wales", "Roman and Native in Wales",
    "R. E. M. Wheeler, Transactions of the Honourable Society of Cymmrodorion 1920-21 (1922), pp. 55-62; Welsh Journals",
    "R. E. M. Wheeler, Trafodion Anrhydeddus Gymdeithas y Cymmrodorion 1920-21 (1922), tt. 55-62; Cylchgronau Cymru",
    "Photograph of the inner face of the outermost rampart of Braich y Ddinas on the north-east; upwards of twenty of "
    "the buildings inside the walls excavated by Harold Hughes; a double hut with a curved partition.",
    "Llun o wyneb mewnol y rhagfur allanol ym Mraich y Ddinas ar y gogledd-ddwyrain; dros ugain o’r adeiladau o fewn y "
    "muriau wedi’u cloddio gan Harold Hughes; cwt dwbl â pharwyd grom.",
    url=_WJ + "1386666/1397730/97")

CITES["bydn-mount1934"] = src(
    "Hughes, Arch. Camb. 1934", "Hughes, Arch. Camb. 1934", "A Bronze Mount from Braich y Dinas, Penmaenmawr",
    "H. Harold Hughes, Archaeologia Cambrensis vol. 89 (1934), pp. 205-208; Welsh Journals",
    "H. Harold Hughes, Archaeologia Cambrensis cyf. 89 (1934), tt. 205-208; Cylchgronau Cymru",
    "A bronze mount found in quarrying on Penmaenmawr, saved by the quarry foreman F. Dunbavand; with lobed ornament, "
    "cogged rims and riveted heads, compared with the handle of the Trawsfynydd tankard; of the earlier finds, much of "
    "the datable pottery is of the late first or early second century, other pieces of the third or fourth, and the "
    "datable coins are of Nerva, Trajan and Hadrian.",
    "Mownt efydd a gafwyd wrth chwarela ar Benmaen-mawr, a achubwyd gan fforman y chwarel F. Dunbavand; ag addurn "
    "llabedog, ymylon danheddog a rhybedion addurnol, wedi’i gymharu â dolen tancard Trawsfynydd; o’r darganfyddiadau "
    "cynharach, mae llawer o’r crochenwaith y gellir ei ddyddio o ddiwedd y ganrif gyntaf neu ddechrau’r ail, darnau "
    "eraill o’r drydedd neu’r bedwaredd, ac mae’r darnau arian y gellir eu dyddio o Nerva, Trajan a Hadrian.",
    url=_WJ + "4718179/4736342/205")

CITES["bydn-bracelets1937"] = src(
    "Hughes, Arch. Camb. 1937", "Hughes, Arch. Camb. 1937", "Bracelets and Coins found at Braich-y-Dinas, Penmaenmawr",
    "H. Harold Hughes, Archaeologia Cambrensis vol. 92 (1937), pp. 161-164; Welsh Journals",
    "H. Harold Hughes, Archaeologia Cambrensis cyf. 92 (1937), tt. 161-164; Cylchgronau Cymru",
    "Two massive bronze bracelets of identical design, found together near huts C and O1, at the same level as a very "
    "worn sestertius of Trajan (AD 98-117) identified by Willoughby Gardner.",
    "Dwy freichled efydd drom o’r un cynllun, a gafwyd gyda’i gilydd ger cytiau C ac O1, ar yr un lefel â sestertius "
    "Trajan (98-117 OC) wedi treulio’n arw, a adnabuwyd gan Willoughby Gardner.",
    url=_WJ + "4718179/4737663/214")

CITES["bydn-griffiths"] = src(
    "Griffiths, Arch. Camb. 1954", "Griffiths, Arch. Camb. 1954", "Excavations on Penmaenmawr, 1950",
    "W. E. Griffiths, Archaeologia Cambrensis vol. 103 (1954), pp. 66 ff.; Welsh Journals",
    "W. E. Griffiths, Archaeologia Cambrensis cyf. 103 (1954), tt. 66 ymlaen; Cylchgronau Cymru",
    "Penmaenmawr, a bold headland 5 miles west of Conwy, once reached 1,500 ft, but its summit has been entirely "
    "quarried away and the top quarry level stands at about 1,370 ft; its summit held a great hillfort of Tre’r Ceiri "
    "type, Braich y Dinas or Dinas Penmaen, completely destroyed by quarrying, whose huts Harold Hughes showed to have "
    "been lived in throughout the Roman period; in 1949 quarrying threatened the cairns and walls below, and the "
    "Ministry of Works dug them in October 1950.",
    "Roedd Penmaen-mawr, pentir beiddgar 5 milltir i’r gorllewin o Gonwy, unwaith yn cyrraedd 1,500 troedfedd, ond "
    "chwarelwyd ei gopa’n llwyr ac mae lefel uchaf y chwarel tua 1,370 troedfedd; ar ei gopa roedd bryngaer fawr o fath "
    "Tre’r Ceiri, Braich y Dinas neu Ddinas Penmaen, a ddinistriwyd yn llwyr gan y chwarela, a dangosodd Harold Hughes "
    "fod pobl yn byw yn ei chytiau drwy gydol cyfnod Rhufain; yn 1949 roedd y chwarela’n bygwth y carneddau a’r muriau "
    "islaw, a chloddiodd y Weinyddiaeth Waith hwy yn Hydref 1950.",
    url=_WJ + "4718179/4741823/77")

CITES["bydn-graiglwyd"] = src(
    "Coflein 407068", "Coflein 407068", "Axe Factory, Graig Lwyd (NPRN 407068)",
    "RCAHMW: L. Barker (2007), after the Caernarvonshire Inventory I; T. Driver (2024)",
    "CBHC: L. Barker (2007), ar ôl y Caernarvonshire Inventory I; T. Driver (2024)",
    "One of the largest Neolithic axe factories known in Wales; its igneous rock dominated the local market and reached "
    "the Peak District, Yorkshire and the Midlands; blocks from the scree and crags were flaked into roughouts, which "
    "seem to have been ground and polished elsewhere; digs of 1919-21 found five working floors; new work by the "
    "Landscape of Neolithic Axes project of the Carneddau Landscape Partnership, 2020-2025.",
    "Un o’r ffatrïoedd bwyeill Neolithig mwyaf y gwyddys amdanynt yng Nghymru; rheolai ei chraig igneaidd y farchnad "
    "leol a chyrhaeddodd Ardal y Copaon, Swydd Efrog a Chanolbarth Lloegr; naddwyd blociau o’r marian a’r clogwyni yn "
    "arw-ffurfiau, a aed â hwy i’w llyfnhau a’u caboli mewn mannau eraill mae’n debyg; cafodd cloddio 1919-21 bum llawr "
    "gwaith; gwaith newydd gan brosiect Tirwedd y Bwyeill Neolithig, Partneriaeth Tirwedd y Carneddau, 2020-2025.",
    url="https://coflein.gov.uk/en/site/407068")

CITES["bydn-smith"] = src(
    "Smith, Internet Archaeology 48", "Smith, Internet Archaeology 48",
    "Hillforts and Hut Groups of North-West Wales, with ‘The Lost Hillfort: Braich y Dinas, Penmaenmawr’",
    "George Smith (Gwynedd Archaeological Trust), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "George Smith (Ymddiriedolaeth Archaeolegol Gwynedd), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "Once the best preserved and most complete hillfort in north-west Wales, gone in the first half of the twentieth "
    "century to the granite quarry; an anonymous drawing, probably eighteenth-century, shows the defences, houses and "
    "three summit cairns; the 1877 plan shows over 100 houses on the eastern slope; a zig-zag approach, walls some 3 m "
    "high, entrances flanked by guard chambers; most finds Roman, with pottery and coins of the first and second "
    "centuries; pre-Roman finds too, spindle-whorls of Iron Age type and part of a late Iron Age bronze brooch; a middle "
    "Bronze Age looped spearhead found in quarrying; spindle-whorls mostly from the inner enclosure, iron slag from the "
    "outer; the only fort in the north-west with first-century Roman pottery and coins, perhaps with a special "
    "relationship with the Roman army; it overlooked the whole northern coastal plain.",
    "Unwaith y fryngaer orau a mwyaf cyflawn yng ngogledd-orllewin Cymru, wedi mynd yn hanner cyntaf yr ugeinfed ganrif "
    "i’r chwarel ithfaen; mae llun dienw, o’r ddeunawfed ganrif mae’n debyg, yn dangos yr amddiffynfeydd, y tai a thair "
    "carnedd ar y copa; mae cynllun 1877 yn dangos dros 100 o dai ar y llethr dwyreiniol; ffordd igam-ogam, muriau tua 3 "
    "m o uchder, mynedfeydd â chelloedd gwarchod; y rhan fwyaf o’r darganfyddiadau’n Rhufeinig, â chrochenwaith a darnau "
    "arian o’r ganrif gyntaf a’r ail; darganfyddiadau cyn y Rhufeiniaid hefyd, troellau gwerthyd o fath Oes yr Haearn a "
    "rhan o dlws efydd o ddiwedd Oes yr Haearn; pen gwaywffon dolennog o ganol yr Oes Efydd a gafwyd wrth chwarela; "
    "troellau gwerthyd o’r clostir mewnol gan mwyaf, sorod haearn o’r allanol; yr unig gaer yn y gogledd-orllewin â "
    "chrochenwaith a darnau arian Rhufeinig o’r ganrif gyntaf, efallai â pherthynas arbennig â’r fyddin Rufeinig; "
    "edrychai dros holl wastadedd arfordir y gogledd.",
    url="https://intarch.ac.uk/journal/issue48/6/box1.html")

LONG["braich-y-dinas"] = dict(
    en=[
        "Braich y Dinas, the arm of the city, was the stone town of the Britons on the summit of Penmaen Mawr, the great "
        "headland that stands over the sea between Llanfairfechan and Penmaenmawr, about five miles west of Conwy. It "
        "was ringed by walls up to 15 feet thick and held ninety huts or more, and writers from Sir John Wynn to Thomas "
        "Pennant described it.[[cite:bydn-coflein,bydn-pennant]] It is gone now. The granite quarry took the "
        "whole summit of the mountain in the first half of the twentieth century, and the fort went with it.[[cite:bydn-smith]] "
        "But before it went it was drawn, described, measured and dug, and from those records its story can still be "
        "told in full.",
        "|| Where | The summit of Penmaen Mawr, above Penmaenmawr, about five miles west of Conwy[[cite:bydn-griffiths]]",
        "|| Height | About 1,500 feet before quarrying; the top quarry level is now about 1,370 feet[[cite:bydn-griffiths]]",
        "|| The walls | Before quarrying destroyed the fort, the rubble ramparts were 8 to 15 feet thick and stood 9 feet high in places.[[cite:bydn-coflein]]",
        "|| The huts | Ninety or more, mostly oval, 10 to 20 feet across[[cite:bydn-coflein]]",
        "|| The digs | Harold Hughes, 1911 to 1922, as the quarry advanced[[cite:bydn-hughes1912,bydn-hughes1923]]",
        "|| Other name | Dinas Penmaen[[cite:bydn-griffiths]]",
        "## The Fort on the Headland",
        "Penmaen Mawr is a great mass of hard igneous rock pushed up through the softer shales of the coast, and before "
        "the quarry came it rose to about 1,500 feet, a bold headland that met the sea in cliffs.[[cite:bydn-griffiths]] "
        "In Thomas Pennant’s day the old road over its face was the "
        "terror of travellers, narrow and without a wall above a drop to the rocks or the tide, until John Sylvester "
        "widened it and walled it about 1772.[[cite:bydn-pennant]] Whoever held the summit looked down on the only road "
        "along the coast of Gwynedd between the mountains and the sea.",
        "On the top of the mountain, rising like another hill out of the headland, was Braich y Dinas. A Mr Caswell, "
        "measuring at the request of the great astronomer Flamsteed, found the height ‘from the sands 1545 feet’.[[cite:bydn-pennant]] "
        "George Smith of the Gwynedd Archaeological Trust, writing in 2018, says that the fort overlooked the whole "
        "northern coastal plain, and that it was once the best preserved and most complete hillfort in north-west "
        "Wales.[[cite:bydn-smith]]",
        "## Sir John Wynn and Thomas Pennant",
        "The first full account to be printed came from the notes of Sir John Wynn of Gwydir, published by the editor of "
        "Camden’s Britannia. Pennant noted that a physician, Sir Thomas ap William of the family "
        "of Cochwillan, who lived at Trefriw in 1594, had described it even earlier, though his account was never "
        "printed.[[cite:bydn-pennant]] Pennant climbed the mountain more than once, starting from the inn, passing the "
        "ruins of St Seiriol’s chapel, called his Gwely or bed, and coming out on to the bare stony top, and he found "
        "Sir John’s account ‘very just’.[[cite:bydn-pennant]]",
        "What he saw was a town. Among the loose stones the fronts of three, if not four, walls stood one above another, "
        "their faces of dry stone still very perfect in most places. He measured one: 9 feet high and 7½ feet thick. "
        "Between the walls on every side were ‘innumerable small buildings, mostly circular, and regularly faced within "
        "and without’, usually 12 to 18 feet across, some no more than 5. On the north-west and south-east two zig-zag "
        "roads, walled on both sides, led to the summit, and on the small top was a group of cells, one in the centre "
        "with five round it. Near them was ‘a well cut in the live rock, and always filled with water’.[[cite:bydn-pennant]]",
        "Pennant knew what kind of place it was. ‘This strong hold of the Britons’, he wrote, ‘is exactly of the same "
        "kind with those on Carn Madryn, Carn Boduan, and Tre’r Caeri’, and it was ‘most judiciously chosen, to cover "
        "the passage into Anglesey’. With its steep cliffs to the sea and its walls on the other sides it must have been "
        "invincible ‘except by famine’.[[cite:bydn-pennant]]",
        "## A Plan at Last, 1877",
        "Not everyone agreed. Pownall, writing a century before 1877, saw the mountain through druid fancies and "
        "called Sir John Wynn’s view that it was a fortress ‘absurd’. In July 1877 Archaeologia Cambrensis published a "
        "new account of ‘the ancient fortified town of Braich y Ddinas’, noting that among all the descriptions by "
        "Camden, Pownall, Pennant and others, ‘not one is accompanied by a map or plan fairly representing its existing "
        "state’, and giving one.[[cite:bydn-ac1877]] George Smith notes that the 1877 plan shows more than a hundred "
        "houses on the eastern slope.[[cite:bydn-smith]]",
        "An older picture survives too, an anonymous drawing that is probably of the eighteenth century. It is drawn "
        "with some drama, but it shows the walls and houses clearly, and three cairns on the summit of the hill.[[cite:bydn-smith]] "
        "The Royal Commission thought those summit cairns might be early Bronze Age, and a middle Bronze Age bronze "
        "spearhead with a loop was found during quarrying just outside the inner wall.[[cite:bydn-coflein,bydn-smith]] "
        "The mountain was a place of the dead and of the living long before the walls went up.",
        "## The Quarry Comes",
        "The village of Penmaenmawr grew up on granite. The stone of the mountain is hard and tough, and the quarries "
        "cut into it year after year. By 1909 the quarrying had advanced so far that part of the outer wall of the fort "
        "on the north-west had come within the workings, and a stretch of that wall had already been quarried away before "
        "anyone could survey it.[[cite:bydn-hughes1912]] A postcard of about 1910 shows the hill still whole; a "
        "photograph of 2018 from the same direction shows it gone.[[cite:bydn-smith]]",
        "The Cambrian Archaeological Association turned to the fort, and the antiquary Harold Hughes took "
        "on the work of surveying and digging it before it was lost. The quarry owners helped him. Brundrit and Co., "
        "through their managing director J. H. Higson, gave leave to dig inside the camp and sent men from the "
        "quarries to work under his directions, and later the North Wales Granite Company went on giving its consent "
        "and help.[[cite:bydn-hughes1912,bydn-hughes1915]] Every hut that Hughes opened was one that the quarry would "
        "take.",
        "## Harold Hughes Digs the Huts",
        "Hughes dug in 1911 and 1912, in May 1914 and in the autumn of 1922, and published five reports in "
        "Archaeologia Cambrensis.[[cite:bydn-hughes1912,bydn-hughes1915,bydn-hughes1923]] His last season was paid for "
        "by a grant of fifty pounds, and his helper Goronwy ap Griffith camped out on the mountain while the work went "
        "on.[[cite:bydn-hughes1923]] By 1921 more than twenty of the buildings inside the walls had been excavated, and "
        "Mortimer Wheeler used them in his study of Roman and native in Wales, with a photograph of the inner face of the "
        "outermost rampart on the north-east.[[cite:bydn-wheeler]]",
        "The huts were mostly oval, usually 10 to 20 feet across, their walls built like the ramparts, about 5 or 6 feet "
        "thick and still 4 feet high in places.[[cite:bydn-coflein]] Some had a hearth-stone just inside the door, and "
        "around the hearths lay pottery, pebbles from the beach used as sling-stones or heated for cooking, and "
        "charcoal.[[cite:bydn-hughes1913]] One was a double hut with a curved partition.[[cite:bydn-wheeler]] Another "
        "was a long, narrow oval about 14½ feet by 7½, reached by a passage 2 feet wide and 7 feet long.[[cite:bydn-hughes1915]] "
        "The entrances through the great walls had small buildings beside them that probably served as guard chambers, "
        "and the walls themselves stood some 10 feet high.[[cite:bydn-smith]]",
        "## What the People Left",
        "The finds tell how the people of Braich y Dinas lived. They spun wool: a great many spindle-whorls were found, "
        "nearly all in the houses of the inner enclosure. They worked iron: the houses of the outer enclosure produced "
        "iron slag. They ground their food with mullers and rubbing stones, but only one quern turned up, and George "
        "Smith reads that as a sign that the people of the mountain lived mainly by raising stock, sheep among "
        "them.[[cite:bydn-smith,bydn-hughes1923]] A glass bead of greenish glass was like beads found at Moel Trigarn in "
        "Pembrokeshire and at Segontium.[[cite:bydn-hughes1923]]",
        "They also owned fine things. In his first season Hughes found a bronze brooch of late La Tène type, the style of "
        "the Britons before Rome.[[cite:bydn-hughes1912,bydn-smith]] Later finds included two massive bronze bracelets "
        "of identical design, found together near the huts, and at the same level a worn sestertius of the emperor Trajan, "
        "who reigned from AD 98 to 117.[[cite:bydn-bracelets1937]] In 1934 the quarry foreman, F. Dunbavand, saved a "
        "bronze mount with lobes, cogged rims and ornamental rivet heads, which Hughes compared with the handle of the "
        "tankard from Trawsfynydd.[[cite:bydn-mount1934]] Somebody on Penmaen Mawr drank from a vessel fit for a "
        "chief.",
        "## Rome and the Mountain Town",
        "Most of the dated finds belong to the Roman centuries. The Royal Commission put every dateable object between "
        "AD 100 and 400. All the Samian pottery and four of the six coins came from between the outer and middle "
        "ramparts, where the most prosperous families seem to have lived.[[cite:bydn-coflein]] The coins were silver "
        "denarii of Nerva, Trajan and Hadrian, emperors of the years AD 96 to 138, identified by Willoughby Gardner, and "
        "Dr Wheeler dated the Samian dishes to the late first or early second century.[[cite:bydn-hughes1923]] Hut T2 "
        "held many pieces of amphorae, the great storage jars of the Roman world, which Hughes thought were probably "
        "cast-offs from the forts at Segontium or Kanovium.[[cite:bydn-hughes1923]]",
        "Hughes read the evidence plainly. The pottery alone, he wrote, proved the fort was lived in during the Roman "
        "occupation, and the people seem to have been on friendly terms with the Roman rulers, who would never have "
        "allowed a hostile people to hold so strong a post above the road along the coast.[[cite:bydn-hughes1913]] He "
        "found that the people lived on the mountain most busily in the second century, and he thought that some of "
        "them, as time went on, may have moved down to lower ground.[[cite:bydn-hughes1923]] Other pieces of pottery "
        "were of the third or fourth century, so the town was never wholly empty.[[cite:bydn-mount1934]]",
        "George Smith adds the comparison that makes Braich y Dinas stand out. Several forts in the north-west have "
        "produced Roman pottery and sometimes coins, but these are usually of the second and third centuries. Braich y "
        "Dinas is the only one to have produced pottery and coins of the first century, and so it may be the only fort "
        "in the area that stayed lived in through the Roman conquest. He suggests it may have had ‘a special "
        "relationship with the military’.[[cite:bydn-smith]] The Britons of Penmaen Mawr held their mountain town "
        "through the years when Rome came to Gwynedd, and kept it.",
        "## A Fort of Many Ages",
        "Hughes himself found no sign of more than one period of building. Later eyes have read his plans differently. "
        "In 2011 Toby Driver of the Royal Commission pointed out that the plan made before the fort was destroyed shows "
        "a smaller enclosure on the summit, with annexes and further enclosures added one after another down the slope "
        "to the south and south-east, and that this complex fort was very likely long-lived.[[cite:bydn-coflein]] With "
        "spindle-whorls of Iron Age type, the late La Tène brooch, the Bronze Age spearhead and the summit cairns, the "
        "story of the mountain runs back far beyond Rome.[[cite:bydn-smith,bydn-coflein]]",
        "## The Axe Makers of Graig Lwyd",
        "The people of Braich y Dinas were not the first to work this rock. About a mile to the east, on the slopes of "
        "Graig Lwyd, lies one of the largest Neolithic axe factories known in Wales. There, thousands of years before the "
        "fort, people chose blocks from the scree and crags and flaked them into rough axe shapes, which were taken "
        "away to be ground and polished elsewhere.[[cite:bydn-graiglwyd]] Axes of Penmaenmawr stone not only ruled the "
        "local market but reached the Peak District, Yorkshire and the Midlands of England. Digging in 1919 to 1921 "
        "found five working floors, and new work was done from 2020 to 2025 by the Landscape of Neolithic Axes project "
        "of the Carneddau Landscape Partnership.[[cite:bydn-graiglwyd]]",
        "On the moor behind the mountain stand the other monuments of that long past. Pennant, riding towards Conwy "
        "from the summit, passed a long series of stone circles and cairns above Gwddw Glas, and measured the chief "
        "circle: ten upright stones and a low bank, 80 feet across.[[cite:bydn-pennant]] The Druids’ Circle stands on "
        "that same moor today. Penmaen Mawr stood at the centre of a landscape that people had used and honoured since "
        "the first farmers.",
        "## The Last of the Mountain",
        "Hughes’s reports kept the record as the stone went. In one of them he printed a photograph of the outer face "
        "of the inner north-west wall, ‘now destroyed by the quarrying operations’.[[cite:bydn-hughes1915]] When the "
        "Royal Commission published its Caernarvonshire Inventory in 1956, Braich y Dinas was ‘now entirely destroyed’, "
        "and its account had to be built from Hughes’s reports.[[cite:bydn-coflein]] In 1949 the quarry began to "
        "threaten the cairns and walls on the slopes below, and the Ministry of Works dug them in October 1950 before "
        "they too were lost. W. E. Griffiths, who led that work, recorded that the summit had been entirely quarried "
        "away.[[cite:bydn-griffiths]]",
        "## What Remains",
        "Nothing of Braich y Dinas stands today. What remains is a record unusually rich for a fort in Wales: Sir John "
        "Wynn’s account and Pennant’s, the drawing and the plan of 1877, Hughes’s five reports with their plans and "
        "photographs, and the finds he saved, with the bracelets, the coins and the bronze mount that the quarrymen "
        "brought to him.[[cite:bydn-pennant,bydn-ac1877,bydn-hughes1923,bydn-smith]] The quarry gave the village of "
        "Penmaenmawr its living, and the quarry company also gave Hughes the "
        "men and the leave to record the fort before it went.",
        "From the beach at Penmaenmawr the cut face of the mountain still fills the sky. Somewhere above the top of "
        "the quarry, in the air, stood the walls of the Britons’ town, with its rock-cut well and its zig-zag roads, "
        "where people spun their wool and kept their herds through the Roman centuries and looked out over the sea "
        "towards Anglesey. The mountain itself has been carried away, but the town of Braich y Dinas is kept in its "
        "records, and its story belongs to the history of Gwynedd.",
        "-> town-penmaenmawr.html | Penmaenmawr, the quarry village below the mountain",
        "-> place-druids-circle-penmaenmawr.html | The Druids’ Circle on the moor above Penmaenmawr",
        "-> place-trerceiri.html | Tre’r Ceiri, the stone town on Yr Eifl",
        "-> place-garn-boduan.html | Garn Boduan, the stone fort above Nefyn",
        "-> place-segontium.html | Segontium, the Roman fort at Caernarfon",
        "-> person-seiriol.html | St Seiriol, whose chapel stood on the mountain",
        "-> person-thomas-pennant.html | Thomas Pennant, who described the fort",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Braich y Dinas oedd tref gerrig y Brythoniaid ar gopa Penmaen-mawr, y pentir mawr sy’n sefyll uwchben y môr "
        "rhwng Llanfairfechan a Phenmaen-mawr, tua phum milltir i’r gorllewin o Gonwy. Fe’i hamgylchynwyd gan furiau hyd "
        "at 15 troedfedd o drwch ac roedd ynddi naw deg o gytiau neu fwy, a disgrifiwyd hi gan awduron o Syr John Wynn hyd "
        "Thomas Pennant.[[cite:bydn-coflein,bydn-pennant]] Mae wedi mynd bellach. Cymerodd y chwarel ithfaen "
        "gopa cyfan y mynydd yn hanner cyntaf yr ugeinfed ganrif, ac aeth y gaer gydag ef.[[cite:bydn-smith]] Ond cyn "
        "iddi fynd fe’i lluniwyd, ei disgrifio, ei mesur a’i chloddio, ac o’r cofnodion hynny gellir dal i adrodd ei "
        "stori’n llawn.",
        "|| Ble | Copa Penmaen-mawr, uwchben pentref Penmaen-mawr, tua phum milltir i’r gorllewin o Gonwy[[cite:bydn-griffiths]]",
        "|| Uchder | Tua 1,500 troedfedd cyn y chwarela; mae lefel uchaf y chwarel tua 1,370 troedfedd heddiw[[cite:bydn-griffiths]]",
        "|| Y muriau | Cyn i’r chwarela ddinistrio’r gaer, roedd y rhagfuriau rwbel rhwng 8 a 15 troedfedd o drwch ac yn 9 troedfedd o uchder mewn mannau.[[cite:bydn-coflein]]",
        "|| Y cytiau | Naw deg neu fwy, hirgrwn gan mwyaf, 10 i 20 troedfedd ar draws[[cite:bydn-coflein]]",
        "|| Y cloddio | Harold Hughes, 1911 hyd 1922, wrth i’r chwarel symud ymlaen[[cite:bydn-hughes1912,bydn-hughes1923]]",
        "|| Enw arall | Dinas Penmaen[[cite:bydn-griffiths]]",
        "## Y Gaer ar y Pentir",
        "Mae Penmaen-mawr yn glamp o graig igneaidd galed a wthiwyd i fyny drwy siâl meddalach yr arfordir, a chyn i’r "
        "chwarel ddod codai i tua 1,500 troedfedd, pentir beiddgar a gyfarfu â’r môr mewn clogwyni.[[cite:bydn-griffiths]] "
        "Yn nydd Thomas Pennant roedd yr hen ffordd dros ei wyneb yn "
        "ddychryn i deithwyr, yn gul a heb fur uwchben cwymp i’r creigiau neu’r llanw, nes i John Sylvester ei lledu a’i "
        "walio tua 1772.[[cite:bydn-pennant]] Edrychai pwy bynnag a ddaliai’r copa i lawr ar yr unig ffordd ar hyd "
        "arfordir Gwynedd rhwng y mynyddoedd a’r môr.",
        "Ar ben y mynydd, yn codi fel bryn arall o’r pentir, roedd Braich y Dinas. Cafodd rhyw Mr Caswell, yn mesur ar gais "
        "y seryddwr mawr Flamsteed, yr uchder ‘o’r traeth yn 1545 troedfedd’.[[cite:bydn-pennant]] Dywed George Smith "
        "o Ymddiriedolaeth Archaeolegol Gwynedd, yn ysgrifennu yn 2018, fod y gaer yn edrych dros holl wastadedd arfordir "
        "y gogledd, a’i bod unwaith y fryngaer orau a mwyaf cyflawn yng ngogledd-orllewin Cymru.[[cite:bydn-smith]]",
        "## Syr John Wynn a Thomas Pennant",
        "Daeth yr hanes llawn cyntaf i’w argraffu o nodiadau Syr John Wynn o Wydir, a gyhoeddwyd gan olygydd Britannia "
        "Camden. Nododd Pennant fod meddyg, Syr Thomas ap William o deulu Cochwillan, a "
        "oedd yn byw yn Nhrefriw yn 1594, wedi’i disgrifio’n gynharach fyth, er na argraffwyd ei hanes erioed.[[cite:bydn-pennant]] "
        "Dringodd Pennant y mynydd fwy nag unwaith, gan gychwyn o’r dafarn, heibio i adfeilion capel Seiriol, a elwid ei "
        "Wely, a dod allan ar y copa noeth caregog, a chafodd hanes Syr John ‘yn gywir iawn’.[[cite:bydn-pennant]]",
        "Tref a welodd. Ymhlith y cerrig rhydd safai wynebau tri mur, os nad pedwar, y naill uwchben y llall, eu hwynebau "
        "o gerrig sych yn berffaith iawn o hyd yn y rhan fwyaf o fannau. Mesurodd un: 9 troedfedd o uchder a 7½ troedfedd "
        "o drwch. Rhwng y muriau ar bob ochr roedd ‘adeiladau bach dirifedi, crwn gan mwyaf, ag wyneb rheolaidd tu mewn a "
        "thu allan’, 12 i 18 troedfedd ar draws fel rheol, rhai heb fod yn fwy na 5. Ar y gogledd-orllewin a’r de-ddwyrain "
        "arweiniai dwy ffordd igam-ogam, â muriau ar y ddwy ochr, at y copa, ac ar y pen bach roedd grŵp o gelloedd, un yn "
        "y canol a phump o’i amgylch. Yn eu hymyl roedd ‘ffynnon wedi’i thorri yn y graig fyw, a dŵr ynddi bob amser’.[[cite:bydn-pennant]]",
        "Gwyddai Pennant pa fath o le oedd. ‘Mae’r cadarnle hwn o eiddo’r Brythoniaid’, ysgrifennodd, ‘yn union o’r un "
        "math â’r rhai ar Garn Fadryn, Carn Boduan a Thre’r Ceiri’, ac fe’i ‘dewiswyd yn ddoeth iawn, i warchod y ffordd "
        "i Fôn’. Â’i glogwyni serth i’r môr a’i furiau ar yr ochrau eraill rhaid ei bod yn anorchfygol ‘ond drwy "
        "newyn’.[[cite:bydn-pennant]]",
        "## Cynllun o’r Diwedd, 1877",
        "Nid oedd pawb yn cytuno. Gwelodd Pownall, yn ysgrifennu ganrif cyn 1877, y mynydd drwy ffansïon derwyddol a "
        "galw barn Syr John Wynn mai caer oedd hi yn ‘hurt’. Ym mis Gorffennaf 1877 cyhoeddodd "
        "Archaeologia Cambrensis hanes newydd o ‘dref gaerog hynafol Braich y Ddinas’, gan nodi nad oedd ymhlith holl "
        "ddisgrifiadau Camden, Pownall, Pennant ac eraill ‘yr un â map na chynllun yn dangos ei chyflwr yn deg’, a rhoi "
        "un.[[cite:bydn-ac1877]] Noda George Smith fod cynllun 1877 yn dangos mwy na chant o dai ar y llethr dwyreiniol.[[cite:bydn-smith]]",
        "Mae llun hŷn wedi goroesi hefyd, llun dienw sydd fwy na thebyg o’r ddeunawfed ganrif. Mae wedi’i dynnu â "
        "pheth drama, ond mae’n dangos y muriau a’r tai yn eglur, a thair carnedd ar gopa’r bryn.[[cite:bydn-smith]] "
        "Tybiai’r Comisiwn Brenhinol y gallai carneddau’r copa fod o’r Oes Efydd gynnar, a chafwyd pen gwaywffon efydd "
        "dolennog o ganol yr Oes Efydd wrth chwarela ychydig y tu allan i’r mur mewnol.[[cite:bydn-coflein,bydn-smith]] "
        "Roedd y mynydd yn lle i’r meirw ac i’r byw ymhell cyn codi’r muriau.",
        "## Y Chwarel yn Dod",
        "Tyfodd pentref Penmaen-mawr ar ithfaen. Mae carreg y mynydd yn galed a gwydn, a thorrodd y chwareli iddi flwyddyn "
        "ar ôl blwyddyn. Erbyn 1909 roedd y chwarela wedi symud mor bell nes bod rhan o fur allanol y gaer ar y "
        "gogledd-orllewin o fewn y gweithfeydd, ac roedd darn o’r mur hwnnw eisoes wedi’i chwarelu cyn i neb allu ei "
        "arolygu.[[cite:bydn-hughes1912]] Mae cerdyn post o tua 1910 yn dangos y bryn yn gyfan o hyd; mae llun o 2018 o’r "
        "un cyfeiriad yn dangos ei fod wedi mynd.[[cite:bydn-smith]]",
        "Trodd Cymdeithas Hynafiaethau Cymru at y gaer, ac ymgymerodd yr hynafiaethydd Harold Hughes â’r gwaith "
        "o’i harolygu a’i chloddio cyn ei cholli. Helpodd perchnogion y chwarel ef. Rhoddodd Brundrit and Co., drwy eu "
        "rheolwr-gyfarwyddwr J. H. Higson, ganiatâd i gloddio y tu mewn i’r gwersyll ac anfon dynion o’r chwareli i "
        "weithio dan ei gyfarwyddyd, ac yn ddiweddarach daliodd Cwmni Ithfaen Gogledd Cymru i roi ei ganiatâd a’i gymorth.[[cite:bydn-hughes1912,bydn-hughes1915]] "
        "Roedd pob cwt a agorodd Hughes yn un y byddai’r chwarel yn ei gymryd.",
        "## Harold Hughes yn Cloddio’r Cytiau",
        "Cloddiodd Hughes yn 1911 a 1912, ym Mai 1914 ac yn hydref 1922, a chyhoeddi pum adroddiad yn Archaeologia "
        "Cambrensis.[[cite:bydn-hughes1912,bydn-hughes1915,bydn-hughes1923]] Talwyd am ei dymor olaf gan grant o hanner "
        "can punt, a gwersyllodd ei gynorthwywr Goronwy ap Griffith ar y mynydd tra bu’r gwaith yn mynd rhagddo.[[cite:bydn-hughes1923]] "
        "Erbyn 1921 roedd dros ugain o’r adeiladau o fewn y muriau wedi’u cloddio, a defnyddiodd Mortimer Wheeler hwy yn "
        "ei astudiaeth o’r Rhufeiniwr a’r brodor yng Nghymru, gyda llun o wyneb mewnol y rhagfur allanol ar y "
        "gogledd-ddwyrain.[[cite:bydn-wheeler]]",
        "Roedd y cytiau’n hirgrwn gan mwyaf, 10 i 20 troedfedd ar draws fel rheol, a’u muriau wedi’u codi fel y "
        "rhagfuriau, tua 5 neu 6 troedfedd o drwch ac yn dal 4 troedfedd o uchder mewn mannau.[[cite:bydn-coflein]] Roedd "
        "gan rai garreg aelwyd ychydig y tu mewn i’r drws, ac o amgylch yr aelwydydd gorweddai crochenwaith, cerrig crynion "
        "o’r traeth a ddefnyddiwyd fel cerrig ffon dafl neu a dwymwyd i goginio, a golosg.[[cite:bydn-hughes1913]] Cwt "
        "dwbl â pharwyd grom oedd un.[[cite:bydn-wheeler]] Roedd un arall yn hirgrwn hir, cul, tua 14½ troedfedd wrth 7½, "
        "a thramwyfa 2 droedfedd o led a 7 troedfedd o hyd yn arwain ato.[[cite:bydn-hughes1915]] Roedd gan y mynedfeydd "
        "drwy’r muriau mawr adeiladau bach wrth eu hochr a oedd fwy na thebyg yn gelloedd gwarchod, a safai’r muriau eu "
        "hunain tua 10 troedfedd o uchder.[[cite:bydn-smith]]",
        "## Yr Hyn a Adawodd y Bobl",
        "Mae’r darganfyddiadau’n dweud sut y bu pobl Braich y Dinas yn byw. Roeddent yn nyddu gwlân: cafwyd llawer iawn o "
        "droellau gwerthyd, bron y cyfan yn nhai’r clostir mewnol. Roeddent yn gweithio haearn: cafwyd sorod haearn yn "
        "nhai’r clostir allanol. Roeddent yn malu eu bwyd â breuanau llaw a cherrig rhwbio, ond dim ond un freuan a gafwyd, "
        "ac mae George Smith yn darllen hynny fel arwydd mai magu anifeiliaid, defaid yn eu plith, oedd prif fywoliaeth pobl "
        "y mynydd.[[cite:bydn-smith,bydn-hughes1923]] Roedd glain o wydr gwyrddlas yn debyg i leiniau a gafwyd ar Foel "
        "Drygarn yn Sir Benfro ac yn Segontium.[[cite:bydn-hughes1923]]",
        "Roedd ganddynt bethau cain hefyd. Yn ei dymor cyntaf cafodd Hughes dlws efydd o fath La Tène diweddar, arddull y "
        "Brythoniaid cyn Rhufain.[[cite:bydn-hughes1912,bydn-smith]] Ymhlith darganfyddiadau diweddarach roedd dwy "
        "freichled efydd drom o’r un cynllun, gyda’i gilydd ger y cytiau, ac ar yr un lefel sestertius wedi treulio o’r ymerawdwr Trajan, "
        "a deyrnasodd o 98 hyd 117 OC.[[cite:bydn-bracelets1937]] Yn 1934 achubodd fforman y chwarel, F. Dunbavand, fownt "
        "efydd â llabedau, ymylon danheddog a phennau rhybed addurnol, a gymharodd Hughes â dolen y tancard o "
        "Drawsfynydd.[[cite:bydn-mount1934]] Yfai rhywun ar Benmaen-mawr o lestr a weddai i bennaeth.",
        "## Rhufain a Thref y Mynydd",
        "Mae’r rhan fwyaf o’r darganfyddiadau a ddyddiwyd yn perthyn i’r canrifoedd Rhufeinig. Gosododd y Comisiwn "
        "Brenhinol bob gwrthrych y gellir ei ddyddio rhwng 100 a 400 OC. Daeth yr holl grochenwaith Samaidd a phedwar o’r "
        "chwe darn arian o rhwng y rhagfuriau allanol a chanol, lle mae’n ymddangos bod y teuluoedd cyfoethocaf yn byw.[[cite:bydn-coflein]] "
        "Denarii arian Nerva, Trajan a Hadrian oedd y darnau arian, ymerawdwyr y blynyddoedd 96 hyd 138 OC, a adnabuwyd "
        "gan Willoughby Gardner, a dyddiodd Dr Wheeler y dysglau Samaidd i ddiwedd y ganrif gyntaf neu ddechrau’r ail.[[cite:bydn-hughes1923]] "
        "Roedd llawer o ddarnau o amfforâu, llestri storio mawr y byd Rhufeinig, yng nghwt T2, a thybiai Hughes eu bod fwy na "
        "thebyg wedi’u taflu o’r caerau yn Segontium neu Kanovium.[[cite:bydn-hughes1923]]",
        "Darllenodd Hughes y dystiolaeth yn blaen. Roedd y crochenwaith ar ei ben ei hun, ysgrifennodd, yn profi bod pobl "
        "yn byw yn y gaer yn ystod y cyfnod Rhufeinig, ac mae’n ymddangos bod y bobl ar delerau da â’r llywodraethwyr "
        "Rhufeinig, na fyddent byth wedi caniatáu i bobl elyniaethus ddal safle mor gryf uwchben y ffordd ar hyd yr "
        "arfordir.[[cite:bydn-hughes1913]] Cafodd mai yn yr ail ganrif y bu’r bobl yn byw ar y mynydd brysuraf, a thybiai "
        "y gallai rhai ohonynt, wrth i amser fynd heibio, fod wedi symud i lawr i dir is.[[cite:bydn-hughes1923]] Roedd "
        "darnau eraill o grochenwaith o’r drydedd neu’r bedwaredd ganrif, felly ni fu’r dref erioed yn gwbl wag.[[cite:bydn-mount1934]]",
        "Mae George Smith yn ychwanegu’r gymhariaeth sy’n gwneud i Fraich y Dinas sefyll allan. Mae sawl caer yn y "
        "gogledd-orllewin wedi rhoi crochenwaith Rhufeinig ac weithiau ddarnau arian, ond o’r ail a’r drydedd ganrif y mae’r "
        "rhain fel rheol. Braich y Dinas yw’r unig un i roi crochenwaith a darnau arian o’r ganrif gyntaf, ac felly efallai "
        "mai hi yw’r unig gaer yn yr ardal y bu pobl yn byw ynddi drwy’r goncwest Rufeinig. Mae’n awgrymu y gallai fod "
        "wedi cael ‘perthynas arbennig â’r fyddin’.[[cite:bydn-smith]] Daliodd Brythoniaid Penmaen-mawr eu tref fynydd "
        "drwy’r blynyddoedd pan ddaeth Rhufain i Wynedd, a’i chadw.",
        "## Caer o Lawer Oes",
        "Ni chafodd Hughes ei hun arwydd o fwy nag un cyfnod adeiladu. Mae llygaid diweddarach wedi darllen ei gynlluniau’n "
        "wahanol. Yn 2011 nododd Toby Driver o’r Comisiwn Brenhinol fod y cynllun a wnaed cyn dinistrio’r gaer yn dangos "
        "clostir llai ar y copa, ag atodiadau a chlostiroedd pellach wedi’u hychwanegu y naill ar ôl y llall i lawr y "
        "llethr i’r de a’r de-ddwyrain, a bod y gaer gymhleth hon fwy na thebyg yn hirhoedlog.[[cite:bydn-coflein]] Gyda "
        "throellau gwerthyd o fath Oes yr Haearn, y tlws La Tène diweddar, y waywffon o’r Oes Efydd a charneddau’r copa, "
        "mae stori’r mynydd yn rhedeg yn ôl ymhell y tu hwnt i Rufain.[[cite:bydn-smith,bydn-coflein]]",
        "## Gwneuthurwyr Bwyeill Graig Lwyd",
        "Nid pobl Braich y Dinas oedd y cyntaf i weithio’r graig hon. Tua milltir i’r dwyrain, ar lethrau Graig Lwyd, "
        "gorwedd un o’r ffatrïoedd bwyeill Neolithig mwyaf y gwyddys amdanynt yng Nghymru. Yno, filoedd o flynyddoedd cyn "
        "y gaer, dewisodd pobl flociau o’r marian a’r clogwyni a’u naddu’n siâp bwyeill bras, a aed â hwy ymaith i’w "
        "llyfnhau a’u caboli mewn mannau eraill.[[cite:bydn-graiglwyd]] Nid yn unig y rheolai bwyeill o garreg Penmaen-mawr "
        "y farchnad leol ond cyrhaeddent Ardal y Copaon, Swydd Efrog a Chanolbarth Lloegr. Cafodd cloddio 1919 hyd 1921 "
        "bum llawr gwaith, a gwnaed gwaith newydd o 2020 hyd 2025 gan brosiect Tirwedd y Bwyeill Neolithig, Partneriaeth "
        "Tirwedd y Carneddau.[[cite:bydn-graiglwyd]]",
        "Ar y rhos y tu ôl i’r mynydd saif henebion eraill y gorffennol hir hwnnw. Wrth farchogaeth tua Chonwy o’r copa "
        "aeth Pennant heibio i gyfres hir o gylchoedd cerrig a charneddau uwchben Gwddw Glas, a mesur y prif gylch: deg "
        "maen ar eu sefyll a chlawdd isel, 80 troedfedd ar draws.[[cite:bydn-pennant]] Saif Cylch y Derwyddon ar yr "
        "un rhos heddiw. Safai Penmaen-mawr yng nghanol tirwedd a ddefnyddiwyd ac a anrhydeddwyd gan bobl ers y "
        "ffermwyr cyntaf.",
        "## Diwedd y Mynydd",
        "Cadwodd adroddiadau Hughes y cofnod wrth i’r garreg fynd. Yn un ohonynt argraffodd lun o wyneb allanol y mur "
        "mewnol gogledd-orllewinol, ‘a ddinistriwyd bellach gan waith y chwarel’.[[cite:bydn-hughes1915]] Pan gyhoeddodd "
        "y Comisiwn Brenhinol ei Caernarvonshire Inventory yn 1956, roedd Braich y Dinas ‘wedi’i dinistrio’n llwyr’, a "
        "bu’n rhaid llunio’i hanes o adroddiadau Hughes.[[cite:bydn-coflein]] Yn 1949 dechreuodd y chwarel fygwth y "
        "carneddau a’r muriau ar y llethrau islaw, a chloddiodd y Weinyddiaeth Waith hwy yn Hydref 1950 cyn eu colli "
        "hwythau. Cofnododd W. E. Griffiths, a arweiniodd y gwaith hwnnw, fod y copa wedi’i chwarelu’n llwyr.[[cite:bydn-griffiths]]",
        "## Yr Hyn sy’n Aros",
        "Nid oes dim o Fraich y Dinas yn sefyll heddiw. Yr hyn sy’n aros yw cofnod anarferol o gyfoethog i gaer yng "
        "Nghymru: hanes Syr John Wynn a hanes Pennant, y llun a chynllun 1877, pum adroddiad Hughes â’u cynlluniau a’u "
        "lluniau, a’r darganfyddiadau a achubodd, gyda’r breichledau, y darnau arian a’r mownt efydd a ddaeth y chwarelwyr "
        "ag ef ato.[[cite:bydn-pennant,bydn-ac1877,bydn-hughes1923,bydn-smith]] Rhoddodd y chwarel ei bywoliaeth i bentref "
        "Penmaen-mawr, a rhoddodd cwmni’r chwarel hefyd y dynion a’r "
        "caniatâd i Hughes gofnodi’r gaer cyn iddi fynd.",
        "O’r traeth ym Mhenmaen-mawr mae wyneb toredig y mynydd yn dal i lenwi’r awyr. Rywle uwchben pen y chwarel, yn yr "
        "awyr, safai muriau tref y Brythoniaid, â’i ffynnon yn y graig a’i ffyrdd igam-ogam, lle bu pobl yn nyddu eu gwlân "
        "ac yn cadw eu gyrroedd drwy’r canrifoedd Rhufeinig ac yn edrych allan dros y môr tua Môn. Mae’r mynydd ei hun "
        "wedi’i gludo ymaith, ond mae tref Braich y Dinas wedi’i chadw yn ei chofnodion, ac mae ei stori’n rhan o hanes "
        "Gwynedd.",
        "-> town-penmaenmawr.html | Penmaen-mawr, pentref y chwarel o dan y mynydd",
        "-> place-druids-circle-penmaenmawr.html | Cylch y Derwyddon ar y rhos uwchben Penmaen-mawr",
        "-> place-trerceiri.html | Tre’r Ceiri, y dref gerrig ar yr Eifl",
        "-> place-garn-boduan.html | Garn Boduan, y gaer gerrig uwchben Nefyn",
        "-> place-segontium.html | Segontium, y gaer Rufeinig yng Nghaernarfon",
        "-> person-seiriol.html | Seiriol Sant, y safai ei gapel ar y mynydd",
        "-> person-thomas-pennant.html | Thomas Pennant, a ddisgrifiodd y gaer",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
