"""Foel Drygarn, Preseli, Pembrokeshire: the hillfort of the three cairns at the east end of Mynydd Preseli, dug by
Sabine Baring-Gould and his companions in June 1899. A ten-minute hillfort page (batch 3, 17 December 2026); the place
id is "foel-drygarn", so the page is place-foel-drygarn.html.

Sources read 17 Dec 2026 (prefix fdg-): S. Baring-Gould, R. Burnard and I. K. Anderson, 'Exploration of Moel Trigarn',
Archaeologia Cambrensis 5th series XVII (1900), 189-211, archive.org (full text); Coflein (RCAHMW) 94948 the hillfort
(T. Driver, 2009), read in the browser on the PC; the Atlas of Hillforts of Britain and Ireland, record WA1895 (Lock and
Ralston, 2024); the Pembrokeshire Coast National Park page on Foel Drygarn (archaeology); Richard Fenton, A Historical
Tour through Pembrokeshire (1811), archive.org. Older keys reused: d3s-pcnp-foeldrygarn-walk (the National Park walk),
d3s-coflein-carnmenyn (the bluestone outcrops) and m02-baringgould1899 (the St David's Head dig of 1898).
The 1900 report uses an old period name for the people of the fort; the page says Iron Age and Britons (house rule)."""
from person_long_common import src

LONG, CITES = {}, {}

_IA = "https://archive.org/details/"

CITES["fdg-bg1900"] = src(
    "Baring-Gould and others, 1900", "Baring-Gould ac eraill, 1900",
    "S. Baring-Gould, R. Burnard and I. K. Anderson, ‘Exploration of Moel Trigarn’, Archaeologia Cambrensis, 5th series, vol. XVII (July 1900), 189–211",
    "Cambrian Archaeological Association; archive.org", "Cymdeithas Hynafiaethau Cymru; archive.org",
    "A bold spur of the Preseli range above the Nevern lowlands and the saddle of Crymych, which is the watershed between "
    "Cardigan Bay and Carmarthen Bay, rising to 1,200 ft; the source of the Eastern Cleddau just below, and that of the Taf at Crymych; "
    "hut-site 1 gave a white, semi-translucent pebble the size of a pigeon’s egg and an olive-green one the size of a sparrow’s egg, ‘pretty and out of the common’; "
    "hut-site 10 only a piece of iron like the pan of a flint-lock gun, dropped in later times; hut-site 11 bones and teeth of the ox and about 150 sling-stone pebbles; "
    "the cairns may be older than the fort and cover burials, or be stores of stone for repairs or missiles, or bases for signal fires, and ‘a thorough exploration’ by an experienced archaeologist was urged; within sight and signalling distance of Carn Ingli, which is in sight of "
    "Carn Fawr, which is in sight of St David’s Head, the four stone camps ‘apparently of the same period’; two concentric "
    "walls and a talus round the summit, with a pound on the north-east; three entrances: the main east gate reached by "
    "an inclined road from 400 ft below, a south gate, and a west ‘water-gate’ to a spring 100 ft down; three cairns on "
    "the summit about 20 ft high and 70 ft across in a line, much disturbed: the late James Fenton dug into one and gave "
    "up for the cost, treasure-seekers had pulled them about, and the Ordnance surveyors built a small cairn on the "
    "north-east one; about 77 floors counted in the inner area and some 63 in the second, estimated at 100 and 120; "
    "walls 10 to 15 ft thick, 8 ft 6 in at one place, robbed by masons for long tie-stones; the whole on rather more than "
    "10 acres (inner about six, outer two and a third, pound two); no hut-circles, the dwellings of perishable material on "
    "platforms dug into the slope; finds: spindle-whorls, a jet or bog-oak ring, stone lamps (one in a niche in the wall "
    "of hut-site 20), dark blue, yellow-spiral and light green glass beads, one mended, armlets of slate and wood, a "
    "supposed iron bridle-bit, a burnt hazel-nut, many fragments of iron, crude hand-made pottery in hut-site 18, great "
    "numbers of sling-stones, some in piles, probably from a gravel deposit on the road to Newport; hut-site 21 took four "
    "men five and a half days; fourteen working days with six men in ‘the great heat of last June’; trenches through the "
    "gates gave nothing; the cairns left unopened for want of time and money; the fort, like St David’s Head, ‘was "
    "occupied during the Iron Age’, its people ‘probably in residence on Trigarn well within the historic period’.",
    "Sbardun beiddgar o gadwyn y Preseli uwchben iseldir Nanhyfer a bwlch Crymych, sef y trothwy rhwng Bae Ceredigion a Bae "
    "Caerfyrddin, yn codi i 1,200 troedfedd; tarddiad Cleddau Ddu ychydig islaw, a tharddiad Taf yng Nghrymych; "
    "rhoddodd safle cwt 1 garegan wen, hanner tryloyw o faint wy colomen ac un werdd olewydd o faint wy aderyn y to, ‘pretty and out of the common’; "
    "dim ond darn o haearn fel padell gwn fflint a gafwyd yn safle cwt 10, wedi’i ollwng yn ddiweddarach; yn safle cwt 11 esgyrn a dannedd ych a thua 150 o gerigos cerrig tafl; "
    "gall y carneddau fod yn hŷn na’r gaer ac yn gorchuddio claddedigaethau, neu’n storfeydd cerrig i drwsio neu i’w taflu, neu’n sylfeini coelcerthi, ac anogwyd ‘a thorough exploration’ gan archaeolegydd profiadol; o fewn golwg a phellter arwyddo i Garn Ingli, sydd yng ngolwg Carn Fawr, sydd yng ngolwg "
    "Penmaen Dewi, a’r pedwar gwersyll cerrig ‘apparently of the same period’; dau fur cylchog a sgri o amgylch y copa, "
    "â ffald ar y gogledd-ddwyrain; tair mynedfa: y prif borth dwyreiniol a gyrhaeddir ar ffordd ar oledd o 400 troedfedd "
    "islaw, porth deheuol, a ‘water-gate’ gorllewinol at ffynnon 100 troedfedd i lawr; tair carnedd ar y copa tua 20 "
    "troedfedd o uchder a 70 troedfedd ar draws mewn rhes, wedi’u haflonyddu’n fawr: cloddiodd y diweddar James Fenton i "
    "un a rhoi’r gorau iddi oherwydd y gost, tynnodd helwyr trysor hwy o gwmpas, a chododd arolygwyr yr Ordnans garnedd "
    "fach ar yr un ogledd-ddwyreiniol; tua 77 llawr wedi’u cyfrif yn yr ardal fewnol a rhyw 63 yn yr ail, a amcangyfrifwyd "
    "yn 100 a 120; muriau 10 i 15 troedfedd o drwch, 8 troedfedd 6 modfedd mewn un man, wedi’u hysbeilio gan seiri am "
    "gerrig clymu hir; y cyfan ar ychydig dros 10 erw (y mewnol tua chwech, yr allanol dwy a thraean, y ffald dwy); dim "
    "cylchoedd cytiau, a’r anheddau o ddefnydd darfodus ar lwyfannau wedi’u cloddio i’r llethr; darganfyddiadau: troellau "
    "gwerthyd, modrwy o fuchudd neu dderw cors, lampau carreg (un mewn cilfach ym mur safle cwt 20), gleiniau gwydr glas "
    "tywyll, troellog melyn a gwyrdd golau, un wedi’i drwsio, breichledau o lechen a phren, ffrwyn haearn dybiedig, cneuen "
    "gyll wedi’i llosgi, llawer darn o haearn, crochenwaith garw wedi’i wneud â llaw yn safle cwt 18, cerrig tafl lu, rhai "
    "mewn pentyrrau, o ddyddodyn graean ar y ffordd i Drefdraeth mae’n debyg; cymerodd safle cwt 21 bedwar dyn bum diwrnod "
    "a hanner; pedwar diwrnod ar ddeg gwaith â chwe dyn yn ‘the great heat of last June’; ni chafwyd dim yn y ffosydd drwy’r "
    "pyrth; gadawyd y carneddau heb eu hagor o ddiffyg amser ac arian; meddiannwyd y gaer, fel Penmaen Dewi, ‘during the "
    "Iron Age’, a’i phobl ‘probably in residence on Trigarn well within the historic period’.",
    url=_IA + "sim_archaeologia-cambrensis_1900-07_17_67")

CITES["fdg-coflein"] = src(
    "Coflein 94948", "Coflein 94948", "Foeltrigarn; Moel Trigarn; Foel Drygarn Hillfort (NPRN 94948)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); T. Driver, 21 September 2009",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); T. Driver, 21 Medi 2009",
    "One of the most dramatically sited and visually striking Iron Age hillforts in Wales, on the easternmost ridge of "
    "Mynydd Preseli; three main enclosures of stone walls or stone-revetted banks with traces of a ditch round the inner "
    "rampart; the earliest probably the oval summit fort set against cliffs on the south, 1.2 ha, with gates east, west "
    "and south; a second enclosure on the north and east and a third outer annexe to the east, probably later; at least "
    "227 levelled house platforms and 42 fainter ones, nearly 270, not all in use at once; a long-lasting prehistoric "
    "village; Baring-Gould’s finds of 1899 including Iron Age and Roman pottery, spindle-whorls, fine glass beads and a "
    "jet ring, and sling-stones ‘in great numbers’; first detailed plan by the Royal Commission and Portsmouth Polytechnic "
    "in 1988; the three cairns on the summit, which give the hill its name, are Bronze Age burial cairns, never plundered "
    "for stone, like those inside Carn Goch, Pen Dinas and Tre’r Ceiri: ‘the occupants venerated their distant "
    "ancestors’; among the largest north Pembrokeshire hillforts with Carn-ingli, Garn Fawr and St David’s Head; probably "
    "a centre of population under a powerful regional leader, perhaps the ‘tribal capital’ of a people whose name the "
    "Romans never recorded.",
    "Un o’r bryngaerau Oes yr Haearn mwyaf trawiadol eu safle a’u golwg yng Nghymru, ar grib fwyaf dwyreiniol Mynydd "
    "Preseli; tri phrif loc o furiau cerrig neu gloddiau ag wyneb carreg ag olion ffos o amgylch y rhagfur mewnol; y "
    "cynharaf mae’n debyg yw’r gaer hirgrwn ar y copa yn erbyn clogwyni ar y de, 1.2 ha, â phyrth i’r dwyrain, y gorllewin "
    "a’r de; ail loc ar y gogledd a’r dwyrain a thrydydd atodiad allanol i’r dwyrain, yn ddiweddarach mae’n debyg; o leiaf "
    "227 o lwyfannau tai wedi’u lefelu a 42 mwy aneglur, bron 270, nid pob un yn cael ei ddefnyddio ar yr un pryd; pentref "
    "cynhanesyddol hirhoedlog; darganfyddiadau Baring-Gould yn 1899 gan gynnwys crochenwaith Oes yr Haearn a Rhufeinig, "
    "troellau gwerthyd, gleiniau gwydr cain a modrwy fuchudd, a cherrig tafl ‘in great numbers’; y cynllun manwl cyntaf gan "
    "y Comisiwn Brenhinol a Pholytechnig Portsmouth yn 1988; mae’r tair carnedd ar y copa, sy’n rhoi ei enw i’r bryn, yn "
    "garneddau claddu o Oes yr Efydd, heb eu hysbeilio am gerrig erioed, fel y rhai y tu mewn i Garn Goch, Pen Dinas a "
    "Thre’r Ceiri: ‘the occupants venerated their distant ancestors’; ymhlith bryngaerau mwyaf gogledd Sir Benfro gyda "
    "Charn Ingli, Garn Fawr a Phenmaen Dewi; canolfan boblogaeth dan arweinydd rhanbarthol grymus mae’n debyg, ‘tribal "
    "capital’ efallai pobl na chofnododd y Rhufeiniaid eu henw.",
    url="https://coflein.gov.uk/en/site/94948")

CITES["fdg-atlas"] = src(
    "Atlas of Hillforts", "Atlas of Hillforts", "Foel Drygarn, Pembrokeshire (WA1895)",
    "G. Lock and I. Ralston, Atlas of Hillforts of Britain and Ireland, 2024 (CC BY-SA 4.0)",
    "G. Lock ac I. Ralston, Atlas of Hillforts of Britain and Ireland, 2024 (CC BY-SA 4.0)",
    "A major rocky contour hillfort high above the headwaters of the Afon Taf at the east end of the Preseli range; two "
    "widely spaced stone and earth banks with traces of ditches, about 180 m east to west by 120 m, about 2.16 ha; the "
    "inner bank about 1 m above the interior and 3 to 4 m above the ditch; dry-stone facing visible on the outer bank; "
    "no built defence on the south, against cliffs; a later sub-rectangular annexe about 145 m by 75 m to the north-east; "
    "at least 227 hut platforms and 42 fainter; scheduled monument PE010, Dyfed HER 1010; on the first edition Ordnance "
    "Survey map (1889); full survey by G. H. Williams 1969; RCAHMW plan published in Driver (2007); Cambria Archaeology "
    "defended enclosures survey 2006–7; stream about a third of a mile outside; outstanding and well preserved.",
    "Bryngaer gyfuchlin greigiog fawr yn uchel uwchben blaenau Afon Taf ym mhen dwyreiniol cadwyn y Preseli; dau glawdd "
    "o gerrig a phridd ymhell oddi wrth ei gilydd ag olion ffosydd, tua 180 m o’r dwyrain i’r gorllewin wrth 120 m, tua "
    "2.16 ha; y clawdd mewnol tua 1 m uwchlaw’r tu mewn a 3 i 4 m uwchlaw’r ffos; wyneb sych i’w weld ar y clawdd allanol; "
    "dim amddiffynfa wedi’i chodi ar y de, yn erbyn clogwyni; atodiad hirsgwar diweddarach tua 145 m wrth 75 m i’r "
    "gogledd-ddwyrain; o leiaf 227 llwyfan cwt a 42 aneglurach; heneb gofrestredig PE010, CAH Dyfed 1010; ar fap cyntaf yr "
    "Arolwg Ordnans (1889); arolwg llawn gan G. H. Williams 1969; cynllun CBHC wedi’i gyhoeddi yn Driver (2007); arolwg "
    "llociau amddiffynnol Archaeoleg Cambria 2006–7; nant tua thraean milltir y tu allan; rhagorol ac mewn cyflwr da.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1895.html")

CITES["fdg-pcnp"] = src(
    "Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro", "Foel Drygarn (archaeology)",
    "Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro",
    "Dominating the skyline just west of Crymych; three Bronze Age burial cairns built about 4,000 years ago, probably "
    "symbols of a powerful family or group of spiritual leaders; the Iron Age fort built 2,000 to 2,700 years ago, more "
    "than 270 hut platforms; its people took no stone from the cairns and built a low wall around them; a place of "
    "residence for local leaders over many generations, where people spun wool, wove cloth, worked metal, traded and "
    "gathered; a 360° reconstruction of the north-east gateway; the only excavation by Sabine Baring-Gould in 1899: Iron "
    "Age and Romano-British pottery, spindle whorls, whetstones, a shale bangle, iron, oil lamps and glass beads, now in "
    "Tenby Museum; aerial photographs by the Royal Commission show hundreds of platforms in low winter light; LiDAR has "
    "revealed new features and made a 3D model (Dyfed Archaeological Trust, PRN 1010); a scheduled monument in a Site of "
    "Special Scientific Interest.",
    "Yn tra-arglwyddiaethu ar y gorwel ychydig i’r gorllewin o Grymych; tair carnedd gladdu o Oes yr Efydd a godwyd tua "
    "4,000 o flynyddoedd yn ôl, symbolau o deulu grymus neu grŵp o arweinwyr ysbrydol mae’n debyg; codwyd caer Oes yr "
    "Haearn 2,000 i 2,700 o flynyddoedd yn ôl, mwy na 270 llwyfan cwt; ni chymerodd ei phobl gerrig o’r carneddau a "
    "chodasant fur isel o’u hamgylch; cartref i arweinwyr lleol dros genedlaethau lawer, lle nyddai pobl wlân, gwehyddu "
    "brethyn, gweithio metel, masnachu ac ymgynnull; ail-greu 360° o’r porth gogledd-ddwyreiniol; yr unig gloddio gan Sabine "
    "Baring-Gould yn 1899: crochenwaith Oes yr Haearn a Brythonig-Rufeinig, troellau gwerthyd, hogfeini, breichled siâl, "
    "haearn, lampau olew a gleiniau gwydr, yn Amgueddfa Dinbych-y-pysgod bellach; dengys lluniau awyr y Comisiwn Brenhinol "
    "gannoedd o lwyfannau yng ngolau isel y gaeaf; mae LiDAR wedi datgelu nodweddion newydd a gwneud model 3D "
    "(Ymddiriedolaeth Archaeolegol Dyfed, PRN 1010); heneb gofrestredig mewn Safle o Ddiddordeb Gwyddonol Arbennig.",
    url="https://www.pembrokeshirecoast.wales/about-the-national-park/archaeology/foel-drygarn/")

CITES["fdg-fenton"] = src(
    "Fenton, 1811", "Fenton, 1811", "Richard Fenton, A Historical Tour through Pembrokeshire (London, 1811), p. 517",
    "archive.org (Wellcome Collection copy)", "archive.org (copi Casgliad Wellcome)",
    "‘The top of Moel Trygarn, crowned with an extensive encampment, and so called from including within its area three "
    "immense Cairns in a line’; three lines of loose stone ramparts on the east, the most accessible side, two on the "
    "north and two on the south, one on the precipitous west; ‘small circles of stones, as marking the site of "
    "habitations’ between the lines; between the first and second cairn a circular belt of stones as if for another "
    "grave never finished.",
    "‘The top of Moel Trygarn, crowned with an extensive encampment, and so called from including within its area three "
    "immense Cairns in a line’; tair llinell o ragfuriau cerrig rhydd ar y dwyrain, yr ochr hawsaf ei chyrraedd, dwy ar y "
    "gogledd a dwy ar y de, un ar y gorllewin serth; ‘small circles of stones, as marking the site of habitations’ rhwng y "
    "llinellau; rhwng y garnedd gyntaf a’r ail gylch o gerrig fel pe bai ar gyfer bedd arall na orffennwyd.",
    url=_IA + "b22013179")

LONG["foel-drygarn"] = dict(
    en=[
        "At the eastern end of the Preseli Hills, just west of Crymych, a steep hill rises from the moor with three great "
        "heaps of stone on its crown. This is Foel Drygarn, the bare hill of the three cairns. Its summit is ringed by the "
        "walls of an Iron Age hillfort, one of the most striking in Wales, and inside the walls the ground is pitted with "
        "the levelled platforms of nearly 270 houses.[[cite:fdg-coflein,fdg-pcnp]]",
        "It is a hill of two ages. The cairns were raised by the people of the Bronze Age about 4,000 years ago; the fort "
        "was built around them more than a thousand years later by the Britons of the Iron Age, who left their ancestors’ "
        "graves untouched at the heart of their town.[[cite:fdg-pcnp]]",
        "## The Hill of Three Cairns",
        "Richard Fenton, writing his tour of Pembrokeshire in 1811, explained the name. The hill is ‘crowned with an "
        "extensive encampment, and so called from including within its area three immense Cairns in a line’.[[cite:fdg-fenton]] "
        "When Sabine Baring-Gould and his companions measured them in 1899, each cairn rose to about 20 feet and was about "
        "70 feet across, and the three stood in a line running roughly north-east to south-west along the summit.[[cite:fdg-bg1900]]",
        "The National Park gives their height above the sea as about 1,180 feet.[[cite:d3s-pcnp-foeldrygarn-walk]] They are "
        "burial cairns of the Bronze Age, great communal monuments covering the bones or ashes of one or a few honoured "
        "people.[[cite:fdg-coflein]] Standing on the summit, they can be seen from far away, and the National Park reads them "
        "as symbols of the standing of a powerful family, or of a group of spiritual leaders, over the land around.[[cite:fdg-pcnp]]",
        "## The Hill Between Two Seas",
        "The explorers of 1899 described the hill with care. Foel Drygarn is a bold spur of the Preseli range, rising above "
        "the lowlands of the Nevern and its streams, and above the saddle on which the village of Crymych stands. That "
        "saddle is the watershed between Cardigan Bay and Carmarthen Bay: the Taf rises at Crymych, and the Eastern Cleddau "
        "rises just below the hill on the south-east, to run past Llawhaden to Milford Haven.[[cite:fdg-bg1900]] The hill "
        "stood alone enough, they wrote, to make it the best place for a fortress anywhere along this part of the range.[[cite:fdg-bg1900]]",
        "## A Fort Built Around the Dead",
        "The fort came later, between about 2,700 and 2,000 years ago.[[cite:fdg-pcnp]] Its builders needed vast amounts of "
        "stone, and the cairns were the nearest heaps of it, yet they never took the stones from them. The Royal Commission "
        "draws the lesson that the people of the fort honoured their distant ancestors, while drawing power and standing from "
        "holding so prominent and sacred a hilltop.[[cite:fdg-coflein]] The National Park adds that they built a low wall around "
        "the burial mounds, to keep them apart from the daily life of the town.[[cite:fdg-pcnp]]",
        "Baring-Gould’s team saw walls joining the south-western and the central cairns into a rough circle, though they "
        "thought that wall recent.[[cite:fdg-bg1900]] Fenton, nearly ninety years before, had noticed between the first and second "
        "cairns a circular belt of stones of the same width, as if a fourth grave had been begun and never finished.[[cite:fdg-fenton]] "
        "The same care for the old cairns is found at Garn Goch in Carmarthenshire, at Pen Dinas above Aberystwyth and at "
        "Tre’r Ceiri on Llŷn.[[cite:fdg-coflein]]",
        "## Three Enclosures",
        "The fort grew in stages. The Royal Commission identifies three main enclosures, walled in stone or with banks faced "
        "with stone, and traces of a ditch around the inner rampart. The first was probably the oval fort on the summit "
        "itself, set against cliffs on the south and covering about 3 acres, with gates on the east, west and south. A second "
        "enclosure was added to the north and east, following the line of the first, and a third, an outer annexe, was "
        "attached on the east.[[cite:fdg-coflein]] The Atlas of Hillforts measures the main circuit at about 200 yards from "
        "east to west and 130 yards from north to south, enclosing about 5 acres, with the later annexe about 160 yards by "
        "80 yards on the north-east.[[cite:fdg-atlas]]",
        "On the south the cliffs were defence enough, and no wall was built there.[[cite:fdg-atlas]] Fenton described three "
        "lines of loose stone rampart on the east, where the hill is easiest to climb, two on the north and on the south, and "
        "only one on the steep western side.[[cite:fdg-fenton]] The 1899 explorers found that where there was soil the "
        "builders dug into the slope and banked up the earth and stone behind stone facings; where bare rock came to the "
        "surface they built a wall of piled stones instead. The walls were 10 to 15 feet thick.[[cite:fdg-bg1900]]",
        "## A Town of Nearly 270 Houses",
        "The most striking thing about Foel Drygarn is its pock-marked interior. The Royal Commission records at least 227 "
        "levelled house platforms where homes of the Iron Age once stood, and fainter traces of 42 more, nearly 270 in all.[[cite:fdg-coflein]] "
        "In low winter light the shadows of hundreds of them show up clearly in the aerial photographs.[[cite:fdg-pcnp]]",
        "Not all of these houses were lived in at once. The Royal Commission reads the hill as a village occupied and enlarged "
        "over many centuries, with all its phases on show together.[[cite:fdg-coflein]] The National Park pictures a place "
        "where local leaders lived over many generations, where people spun wool, wove cloth and worked metal, and where they "
        "traded, held markets and gathered for meetings, feasts and rituals.[[cite:fdg-pcnp]]",
        "The 1899 explorers found that the houses had stood on platforms cut into the slope, the earth thrown forward to make "
        "a level floor. There were no stone hut walls beneath the turf, and they concluded that the houses had been built of "
        "wood, wattle or skins. Some huts sheltered against the inside of the north wall, and the fallen wall had buried "
        "them.[[cite:fdg-bg1900]]",
        "## Baring-Gould Comes to the Hill, 1899",
        "In 1898 Sabine Baring-Gould, Robert Burnard and J. D. Enys had dug at the stone camp on St David’s Head for the "
        "Cambrian Archaeological Association.[[cite:m02-baringgould1899]] The next year Baring-Gould and Burnard, with the Rev. "
        "Irvine K. Anderson, turned to Foel Drygarn. Their work took fourteen working days, with six men digging nearly all "
        "the time, in what they called ‘the great heat of last June’. The three gentlemen directed the work, recorded each "
        "day and surveyed the fort, and no workman was allowed to dig except under close watch.[[cite:fdg-bg1900]] Their "
        "report appeared in Archaeologia Cambrensis in July 1900, and it remains the only excavation ever made on the hill.[[cite:fdg-bg1900,fdg-pcnp]]",
        "They began on the sunny south side, where houses would have been warmest. The richest site was number 21, just "
        "inside the western gate, where the curve of the wall gave shelter from the west and north and the rise of the "
        "summit kept off the east wind. Its floor was the clearest of all, and four men spent five and a half days on it.[[cite:fdg-bg1900]]",
        "## What the Huts Gave Up",
        "From the floors came the everyday things of an Iron Age household. There were spindle-whorls of sandstone and slate, "
        "for spinning wool, one of them decorated with a groove around its edge of a kind the explorers had never seen. There "
        "were stone lamps, hollowed so as to hold oil, one of them found in a niche in the wall of a house. There were rings "
        "and armlets of slate, of stone and of black bog-oak or jet, pieces of iron rusted almost away, and one iron object "
        "that may have been part of a bridle-bit. The diggers recorded hardly any pottery: only two tiny pieces of the rim of a small hand-made "
        "pot, its clay gritty with sand and scored with horizontal lines, came from a single hut.[[cite:fdg-bg1900]]",
        "The finest finds were glass beads: small dark blue beads like those from St David’s Head, light green beads, and a "
        "clear bead coloured yellow so that the glass showed through in spiral lines. One green bead had been broken and "
        "neatly mended. A burnt hazelnut lay on one floor.[[cite:fdg-bg1900]] The National Park adds whetstones, a shale bangle "
        "and pottery of the Iron Age and the Roman centuries, and the finds are kept today in Tenby Museum.[[cite:fdg-pcnp]]",
        "Some finds were small and touching. In the first hut the diggers found a white, half-clear pebble the size of a "
        "pigeon’s egg and an olive-green one the size of a sparrow’s egg, both so pretty and unusual, they wrote, that anyone "
        "would have picked them up. Another floor held the bones and teeth of oxen, the remains of meals.[[cite:fdg-bg1900]] "
        "One hut gave only a piece of iron like the pan of a flintlock gun, dropped on the hill long after the town was empty "
        "and worked down into the soil.[[cite:fdg-bg1900]]",
        "## Sling-Stones and the Water Gate",
        "Everywhere the diggers found smooth, rounded pebbles of the size for a sling, about 150 of them on the floor of a "
        "single house and others lying in piles. The explorers thought they had been gathered from a bed of rolled stones "
        "below the hill, on the road towards Newport.[[cite:fdg-bg1900]] The Royal Commission also notes the sling-stones found "
        "‘in great numbers’.[[cite:fdg-coflein]] These were the weapons of the fort’s defenders.",
        "The fort had three gates. The main gate, on the east, was reached by a road climbing gently from about 400 feet below "
        "the summit, its outer edge marked with stones. A second gate opened to the south. The third, on the west, the explorers "
        "called the water gate, for it led down to a spring about 100 feet below that never ran dry. Trenches dug through all "
        "three gateways found nothing.[[cite:fdg-bg1900]]",
        "## The People of the Fort",
        "The explorers had no doubt about the age of the town. The finds, they wrote, proved that the fortress, like that on "
        "St David’s Head, ‘was occupied during the Iron Age’, and that its people were probably living on the hill ‘well "
        "within the historic period’.[[cite:fdg-bg1900]] Later study has borne them out: the Atlas of Hillforts dates the main "
        "activity to the centuries from about 400 BC into the Roman period.[[cite:fdg-atlas]]",
        "The Royal Commission ranks Foel Drygarn among the largest hillforts of north Pembrokeshire, with Carn Ingli, Garn "
        "Fawr and St David’s Head, and sees in it a role quite different from that of the many smaller forts such as Castell "
        "Henllys. It was most likely a great centre of population, planned and overseen by a powerful regional leader, "
        "perhaps the chief seat of a people of the Britons whose name the Romans never wrote down.[[cite:fdg-coflein]] The "
        "explorers of 1899 noted that it stood within sight and signalling distance of Carn Ingli, which could see Carn Fawr, "
        "which could see St David’s Head.[[cite:fdg-bg1900]]",
        "## The Cairns Left Unopened",
        "The explorers did not dig into the three cairns. They suggested that the cairns might be older than the fort and "
        "cover burials, or that the builders of the fort had heaped up stone there for mending walls or as missiles, or that "
        "they had served as platforms for signal fires. A thorough exploration, they wrote, should be made by an experienced "
        "archaeologist, but it would be heavy and costly work, and they had no more time to give.[[cite:fdg-bg1900]] Modern study "
        "has since settled that they are burial cairns of the Bronze Age.[[cite:fdg-coflein,fdg-pcnp]]",
        "## Saving the Walls",
        "Baring-Gould’s team wrote with alarm that masons were robbing the walls. Long stones laid across the wall to tie it "
        "together had been pulled out for building, and whenever one was taken the wall above it fell into ruin. They "
        "described the walls in detail because the hand of the despoiler had already been at them, and they feared that "
        "Foel Drygarn might be wrecked like Carn Fawr above Fishguard.[[cite:fdg-bg1900]] The cairns too had suffered: the "
        "late James Fenton had dug into one before giving up at the cost, treasure-seekers had pulled them about, and the "
        "Ordnance Survey had built a small marker cairn on top of one.[[cite:fdg-bg1900]]",
        "Today the fort is a scheduled monument, protected by law, and the hill lies within a Site of Special Scientific "
        "Interest.[[cite:fdg-pcnp]] The Royal Commission and researchers from Portsmouth Polytechnic made the first detailed "
        "plan in 1988, and a LiDAR survey by laser has since produced a three-dimensional model of the whole hill, revealing "
        "features never seen before.[[cite:fdg-coflein,fdg-pcnp]]",
        "## Among the Bluestone Hills",
        "Foel Drygarn stands at the eastern end of the same ridge as Carn Menyn, a short walk to the west. The National Park’s "
        "walk links the two.[[cite:d3s-pcnp-foeldrygarn-walk]] The spotted dolerite of Carn Menyn is the famous bluestone, "
        "shown in 1923 to be the source of stones used in the earliest phases of Stonehenge, about 175 miles to the east.[[cite:d3s-coflein-carnmenyn,d3s-pcnp-foeldrygarn-walk]] "
        "The cairn builders of Foel Drygarn lived among the same hills as the people who moved those stones.",
        "## Visiting Foel Drygarn",
        "The hill rises just west of Crymych and is reached on foot across open moorland. The National Park’s short walk to "
        "Foel Drygarn and Carn Menyn is about 2½ miles, with some 650 feet of climbing; the path is not signposted, sheep "
        "graze the hill, and dogs must be kept on a short lead.[[cite:d3s-pcnp-foeldrygarn-walk]] From the top the view runs "
        "north over the lowlands of the Nevern to the sea, and west along the whole Preseli ridge.[[cite:fdg-bg1900]]",
        "Foel Drygarn keeps two ages of the Britons in one place. The people of the Bronze Age raised three great cairns to "
        "their dead on the summit; their descendants of the Iron Age walled the hill, built nearly 270 homes inside "
        "it, spun and wove and traded there, and never disturbed the graves of those who had gone before them. The three "
        "cairns still stand in a line on the crown of the hill, and the walls of the town still ring them round.",
        "-> place-carn-ingli.html | Carn Ingli, the Mountain of the Angels",
        "-> place-carn-menyn-bluestones.html | Carn Menyn and the bluestones",
        "-> place-gors-fawr-stone-circle.html | Gors Fawr stone circle",
        "-> place-castellhenllys.html | Castell Henllys",
        "-> place-trerceiri.html | Tre’r Ceiri",
        "-> story-hillforts.html | The hillforts of Wales",
    ],
    cy=[
        "Ym mhen dwyreiniol Mynyddoedd y Preseli, ychydig i’r gorllewin o Grymych, cyfyd bryn serth o’r rhos â thri phentwr "
        "mawr o gerrig ar ei goron. Dyma Foel Drygarn, y foel â’r tair carnedd. Mae muriau bryngaer o Oes yr Haearn, un o’r "
        "rhai mwyaf trawiadol yng Nghymru, yn amgylchynu ei chopa, a thu mewn i’r muriau mae’r tir yn llawn pantiau llwyfannau "
        "gwastad bron 270 o dai.[[cite:fdg-coflein,fdg-pcnp]]",
        "Bryn dwy oes ydyw. Codwyd y carneddau gan bobl Oes yr Efydd tua 4,000 o flynyddoedd yn ôl; codwyd y gaer o’u hamgylch "
        "fwy na mil o flynyddoedd yn ddiweddarach gan Frythoniaid Oes yr Haearn, a adawodd feddau eu hynafiaid heb eu cyffwrdd "
        "yng nghalon eu tref.[[cite:fdg-pcnp]]",
        "## Bryn y Tair Carnedd",
        "Esboniodd Richard Fenton, wrth ysgrifennu ei daith drwy Sir Benfro yn 1811, yr enw. Mae’r bryn ‘crowned with an "
        "extensive encampment, and so called from including within its area three immense Cairns in a line’.[[cite:fdg-fenton]] "
        "Pan fesurodd Sabine Baring-Gould a’i gymdeithion hwy yn 1899, codai pob carnedd i tua 20 troedfedd ac roedd tua 70 "
        "troedfedd ar draws, a safai’r tair mewn rhes yn rhedeg yn fras o’r gogledd-ddwyrain i’r de-orllewin ar hyd y copa.[[cite:fdg-bg1900]]",
        "Mae’r Parc Cenedlaethol yn rhoi eu huchder uwch y môr yn tua 1,180 troedfedd.[[cite:d3s-pcnp-foeldrygarn-walk]] "
        "Carneddau claddu o Oes yr Efydd ydynt, henebion cymunedol mawr yn gorchuddio esgyrn neu lwch un neu ychydig o bobl a "
        "anrhydeddid.[[cite:fdg-coflein]] Ar y copa, gellir eu gweld o bell, ac mae’r Parc Cenedlaethol yn eu darllen fel "
        "symbolau o awdurdod teulu grymus, neu grŵp o arweinwyr ysbrydol, dros y tir o’u cwmpas.[[cite:fdg-pcnp]]",
        "## Y Bryn Rhwng Dau For",
        "Disgrifiodd archwilwyr 1899 y bryn yn ofalus. Sbardun beiddgar o gadwyn y Preseli yw Foel Drygarn, yn codi uwchben "
        "iseldir Nanhyfer a’i nentydd, ac uwchben y bwlch y saif pentref Crymych arno. Y bwlch hwnnw yw’r trothwy rhwng Bae "
        "Ceredigion a Bae Caerfyrddin: mae Taf yn tarddu yng Nghrymych, ac mae Cleddau Ddu yn tarddu ychydig islaw’r bryn ar y "
        "de-ddwyrain, i redeg heibio i Lawhaden i Aberdaugleddau.[[cite:fdg-bg1900]] Safai’r bryn yn ddigon ar ei ben ei hun, "
        "meddent, i’w wneud y lle gorau i gaer yn unman ar hyd y rhan hon o’r gadwyn.[[cite:fdg-bg1900]]",
        "## Caer a Godwyd o Amgylch y Meirw",
        "Daeth y gaer yn ddiweddarach, rhwng tua 2,700 a 2,000 o flynyddoedd yn ôl.[[cite:fdg-pcnp]] Roedd ar ei hadeiladwyr "
        "angen swm enfawr o gerrig, a’r carneddau oedd y pentyrrau agosaf, ac eto ni chymerasant y cerrig ohonynt erioed. Mae’r "
        "Comisiwn Brenhinol yn tynnu’r wers fod pobl y gaer yn anrhydeddu eu hynafiaid pell, gan dynnu grym a statws o ddal pen "
        "bryn mor amlwg a sanctaidd.[[cite:fdg-coflein]] Ychwanega’r Parc Cenedlaethol iddynt godi mur isel o amgylch y "
        "twmpathau claddu, i’w cadw ar wahân i fywyd beunyddiol y dref.[[cite:fdg-pcnp]]",
        "Gwelodd tîm Baring-Gould furiau’n cysylltu’r garnedd dde-orllewinol a’r un ganol yn gylch bras, er y tybient mai mur "
        "diweddar oedd hwnnw.[[cite:fdg-bg1900]] Sylwodd Fenton, bron naw deg mlynedd ynghynt, rhwng y garnedd gyntaf a’r ail ar "
        "gylch o gerrig o’r un lled, fel pe bai pedwerydd bedd wedi’i ddechrau a heb ei orffen.[[cite:fdg-fenton]] Ceir yr un "
        "gofal am yr hen garneddau yng Ngarn Goch yn Sir Gaerfyrddin, ym Mhen Dinas uwchben Aberystwyth ac yn Nhre’r Ceiri yn "
        "Llŷn.[[cite:fdg-coflein]]",
        "## Tri Lloc",
        "Tyfodd y gaer fesul cam. Mae’r Comisiwn Brenhinol yn adnabod tri phrif loc, â muriau cerrig neu gloddiau ag wyneb "
        "carreg, ac olion ffos o amgylch y rhagfur mewnol. Y cyntaf mae’n debyg oedd y gaer hirgrwn ar y copa ei hun, yn erbyn "
        "clogwyni ar y de ac yn gorchuddio tua 3 erw, â phyrth i’r dwyrain, y gorllewin a’r de. Ychwanegwyd ail loc i’r gogledd "
        "a’r dwyrain, yn dilyn llinell y cyntaf, a chysylltwyd trydydd, atodiad allanol, ar y dwyrain.[[cite:fdg-coflein]] Mae "
        "Atlas y Bryngaerau’n mesur y prif gylch yn tua 200 llath o’r dwyrain i’r gorllewin a 130 llath o’r gogledd i’r de, yn "
        "amgáu tua 5 erw, a’r atodiad diweddarach tua 160 llath wrth 80 llath ar y gogledd-ddwyrain.[[cite:fdg-atlas]]",
        "Ar y de roedd y clogwyni’n ddigon o amddiffynfa, ac ni chodwyd mur yno.[[cite:fdg-atlas]] Disgrifiodd Fenton dair "
        "llinell o ragfur cerrig rhydd ar y dwyrain, lle mae’r bryn hawsaf ei ddringo, dwy ar y gogledd ac ar y de, a dim ond un "
        "ar yr ochr orllewinol serth.[[cite:fdg-fenton]] Cafodd archwilwyr 1899 fod yr adeiladwyr, lle roedd pridd, wedi cloddio "
        "i’r llethr a chodi’r pridd a’r cerrig yn glawdd y tu ôl i wynebau carreg; lle deuai craig noeth i’r wyneb codasant fur "
        "o gerrig wedi’u pentyrru yn lle hynny. Roedd y muriau 10 i 15 troedfedd o drwch.[[cite:fdg-bg1900]]",
        "## Tref o Bron 270 o Dai",
        "Y peth mwyaf trawiadol am Foel Drygarn yw ei thu mewn tyllog. Mae’r Comisiwn Brenhinol yn cofnodi o leiaf 227 o "
        "lwyfannau tai wedi’u lefelu lle safai cartrefi Oes yr Haearn gynt, ac olion aneglurach 42 arall, bron 270 i gyd.[[cite:fdg-coflein]] "
        "Yng ngolau isel y gaeaf mae cysgodion cannoedd ohonynt i’w gweld yn glir yn y lluniau o’r awyr.[[cite:fdg-pcnp]]",
        "Nid oedd pobl yn byw yn yr holl dai hyn ar yr un pryd. Mae’r Comisiwn Brenhinol yn darllen y bryn fel pentref a "
        "feddiannwyd ac a helaethwyd dros ganrifoedd lawer, a’i holl gyfnodau i’w gweld gyda’i gilydd.[[cite:fdg-coflein]] Mae’r "
        "Parc Cenedlaethol yn darlunio lle y bu arweinwyr lleol yn byw dros genedlaethau lawer, lle nyddai pobl wlân, gwehyddu "
        "brethyn a gweithio metel, a lle y masnachent, cynnal marchnadoedd ac ymgynnull i gyfarfodydd, gwleddoedd a "
        "defodau.[[cite:fdg-pcnp]]",
        "Cafodd archwilwyr 1899 fod y tai wedi sefyll ar lwyfannau wedi’u torri i’r llethr, a’r pridd wedi’i daflu ymlaen i "
        "wneud llawr gwastad. Nid oedd muriau cytiau o gerrig o dan y dywarchen, a chasglasant mai o bren, plethwaith neu "
        "grwyn y codwyd y tai. Cysgodai rhai cytiau yn erbyn ochr fewnol y mur gogleddol, ac roedd y mur syrthiedig wedi’u "
        "claddu.[[cite:fdg-bg1900]]",
        "## Daw Baring-Gould i’r Bryn, 1899",
        "Yn 1898 roedd Sabine Baring-Gould, Robert Burnard a J. D. Enys wedi cloddio yn y gwersyll cerrig ar Benmaen Dewi i "
        "Gymdeithas Hynafiaethau Cymru.[[cite:m02-baringgould1899]] Y flwyddyn ganlynol trodd Baring-Gould a Burnard, gyda’r "
        "Parch. Irvine K. Anderson, at Foel Drygarn. Cymerodd eu gwaith bedwar diwrnod ar ddeg gwaith, â chwe dyn yn cloddio "
        "bron drwy’r amser, yn yr hyn a alwent yn ‘the great heat of last June’. Cyfarwyddai’r tri gŵr bonheddig y gwaith, "
        "cofnodi pob dydd ac arolygu’r gaer, ac ni chaniateid i’r un gweithiwr gloddio heb wyliadwriaeth fanwl.[[cite:fdg-bg1900]] "
        "Ymddangosodd eu hadroddiad yn Archaeologia Cambrensis yng Ngorffennaf 1900, a dyma’r unig gloddio a wnaed erioed ar y "
        "bryn.[[cite:fdg-bg1900,fdg-pcnp]]",
        "Dechreusant ar yr ochr ddeheuol heulog, lle byddai’r tai gynhesaf. Y safle cyfoethocaf oedd rhif 21, ychydig y tu mewn "
        "i’r porth gorllewinol, lle rhoddai tro’r mur gysgod rhag y gorllewin a’r gogledd a chodiad y copa’n cadw’r gwynt "
        "dwyreiniol draw. Ei lawr oedd y cliriaf oll, a threuliodd pedwar dyn bum diwrnod a hanner arno.[[cite:fdg-bg1900]]",
        "## Beth a Roddodd y Cytiau",
        "O’r lloriau daeth pethau bob dydd aelwyd o Oes yr Haearn. Roedd troellau gwerthyd o dywodfaen a llechen, i nyddu gwlân, "
        "ac un ohonynt wedi’i addurno â rhych o amgylch ei ymyl o fath na welsai’r archwilwyr erioed. Roedd lampau carreg, wedi’u "
        "cafnu i ddal olew, ac un ohonynt mewn cilfach ym mur tŷ. Roedd modrwyau a breichledau o lechen, o garreg ac o dderw cors "
        "du neu fuchudd, darnau o haearn wedi rhydu bron yn llwyr, ac un gwrthrych haearn a allai fod yn rhan o ffrwyn. Prin iawn oedd y crochenwaith a gofnododd y cloddwyr: dim ond dau ddarn bach o ymyl pot bach wedi’i wneud â "
        "llaw, ei glai’n raeanog gan dywod a llinellau llorweddol wedi’u crafu arno, a ddaeth o un cwt.[[cite:fdg-bg1900]]",
        "Y darganfyddiadau gorau oedd gleiniau gwydr: gleiniau bach glas tywyll fel rhai Penmaen Dewi, gleiniau gwyrdd golau, a "
        "glain clir wedi’i liwio’n felyn fel bod y gwydr yn dangos drwodd mewn llinellau troellog. Roedd un glain gwyrdd wedi’i "
        "dorri a’i drwsio’n daclus. Gorweddai cneuen gyll wedi’i llosgi ar un llawr.[[cite:fdg-bg1900]] Ychwanega’r Parc "
        "Cenedlaethol hogfeini, breichled siâl a chrochenwaith o Oes yr Haearn a’r canrifoedd Rhufeinig, a chedwir y "
        "darganfyddiadau heddiw yn Amgueddfa Dinbych-y-pysgod.[[cite:fdg-pcnp]]",
        "Roedd rhai darganfyddiadau’n fach ac yn annwyl. Yn y cwt cyntaf cafodd y cloddwyr garegan wen, hanner tryloyw o faint "
        "wy colomen ac un werdd olewydd o faint wy aderyn y to, y ddwy mor bert ac anarferol, meddent, fel y byddai unrhyw un "
        "wedi’u codi. Roedd esgyrn a dannedd ychen ar lawr arall, gweddillion prydau bwyd.[[cite:fdg-bg1900]] Ni roddodd un cwt "
        "ond darn o haearn fel padell gwn fflint, a ollyngwyd ar y bryn ymhell ar ôl i’r dref wagio ac a weithiodd ei ffordd i "
        "lawr i’r pridd.[[cite:fdg-bg1900]]",
        "## Cerrig Tafl a Phorth y Dŵr",
        "Ym mhobman cafodd y cloddwyr gerigos llyfn, crwn o’r maint i ffon dafl, tua 150 ohonynt ar lawr un tŷ ac eraill yn "
        "gorwedd mewn pentyrrau. Tybiai’r archwilwyr iddynt gael eu casglu o wely o gerrig treigl islaw’r bryn, ar y ffordd tua "
        "Threfdraeth.[[cite:fdg-bg1900]] Mae’r Comisiwn Brenhinol hefyd yn nodi’r cerrig tafl a gafwyd ‘in great numbers’.[[cite:fdg-coflein]] "
        "Dyma arfau amddiffynwyr y gaer.",
        "Roedd tri phorth i’r gaer. Cyrhaeddid y prif borth, ar y dwyrain, ar ffordd yn dringo’n raddol o tua 400 troedfedd "
        "islaw’r copa, a’i hymyl allanol wedi’i nodi â cherrig. Agorai ail borth i’r de. Galwodd yr archwilwyr y trydydd, ar y "
        "gorllewin, yn borth y dŵr, gan ei fod yn arwain i lawr at ffynnon tua 100 troedfedd islaw na fyddai byth yn sychu. Ni chafwyd dim yn y ffosydd a "
        "gloddiwyd drwy’r tri phorth.[[cite:fdg-bg1900]]",
        "## Pobl y Gaer",
        "Nid oedd amheuaeth gan yr archwilwyr am oed y dref. Profai’r darganfyddiadau, meddent, fod y gaer, fel honno ar "
        "Benmaen Dewi, ‘was occupied during the Iron Age’, a bod ei phobl yn byw ar y bryn mae’n debyg ‘well within the historic "
        "period’.[[cite:fdg-bg1900]] Mae astudiaeth ddiweddarach wedi cadarnhau hynny: mae Atlas y Bryngaerau’n dyddio’r prif "
        "weithgarwch i’r canrifoedd o tua 400 CC i mewn i’r cyfnod Rhufeinig.[[cite:fdg-atlas]]",
        "Mae’r Comisiwn Brenhinol yn rhestru Foel Drygarn ymhlith bryngaerau mwyaf gogledd Sir Benfro, gyda Charn Ingli, Garn "
        "Fawr a Phenmaen Dewi, ac yn gweld ynddi swyddogaeth go wahanol i un y caerau llai niferus fel Castell Henllys. Canolfan "
        "boblogaeth fawr oedd hi yn fwyaf tebygol, wedi’i chynllunio a’i goruchwylio gan arweinydd rhanbarthol grymus, prif "
        "lys pobl o’r Brythoniaid efallai na chofnododd y Rhufeiniaid eu henw erioed.[[cite:fdg-coflein]] Nododd archwilwyr 1899 "
        "ei bod o fewn golwg a phellter arwyddo i Garn Ingli, a allai weld Carn Fawr, a allai weld Penmaen Dewi.[[cite:fdg-bg1900]]",
        "## Y Carneddau Heb eu Hagor",
        "Ni chloddiodd yr archwilwyr i’r tair carnedd. Awgrymasant y gallai’r carneddau fod yn hŷn na’r gaer ac yn gorchuddio "
        "claddedigaethau, neu fod adeiladwyr y gaer wedi pentyrru cerrig yno i drwsio muriau neu i’w taflu, neu iddynt fod yn "
        "llwyfannau i goelcerthi. Dylai archaeolegydd profiadol, meddent, wneud archwiliad trylwyr, ond byddai’n waith trwm a "
        "chostus, ac nid oedd ganddynt ragor o amser i’w roi.[[cite:fdg-bg1900]] Mae astudiaeth fodern wedi setlo ers hynny mai "
        "carneddau claddu o Oes yr Efydd ydynt.[[cite:fdg-coflein,fdg-pcnp]]",
        "## Achub y Muriau",
        "Ysgrifennodd tîm Baring-Gould mewn braw fod seiri’n ysbeilio’r muriau. Roedd cerrig hir a osodwyd ar draws y mur i’w "
        "glymu wedi’u tynnu allan i adeiladu, a phryd bynnag y cymerid un syrthiai’r mur uwch ei ben yn adfail. Disgrifiasant "
        "y muriau’n fanwl am fod llaw’r ysbeiliwr eisoes wedi bod arnynt, ac ofnent y gallai Foel Drygarn gael ei dryllio fel Carn "
        "Fawr uwchben Abergwaun.[[cite:fdg-bg1900]] Roedd y carneddau hefyd wedi dioddef: roedd y diweddar James Fenton wedi "
        "cloddio i un cyn rhoi’r gorau iddi oherwydd y gost, roedd helwyr trysor wedi’u tynnu o gwmpas, ac roedd yr Arolwg "
        "Ordnans wedi codi carnedd farcio fach ar ben un.[[cite:fdg-bg1900]]",
        "Heddiw mae’r gaer yn heneb gofrestredig, wedi’i diogelu gan y gyfraith, ac mae’r bryn o fewn Safle o Ddiddordeb "
        "Gwyddonol Arbennig.[[cite:fdg-pcnp]] Gwnaeth y Comisiwn Brenhinol ac ymchwilwyr o Bolytechnig Portsmouth y cynllun manwl "
        "cyntaf yn 1988, ac mae arolwg LiDAR â laser wedi cynhyrchu model tri dimensiwn o’r bryn cyfan ers hynny, gan ddatgelu "
        "nodweddion na welwyd erioed o’r blaen.[[cite:fdg-coflein,fdg-pcnp]]",
        "## Ymhlith Bryniau’r Cerrig Gleision",
        "Saif Foel Drygarn ym mhen dwyreiniol yr un grib â Charn Menyn, dro byr i’r gorllewin. Mae taith y Parc Cenedlaethol yn "
        "cysylltu’r ddau.[[cite:d3s-pcnp-foeldrygarn-walk]] Dolerit smotiog Carn Menyn yw’r garreg las enwog, y dangoswyd yn "
        "1923 mai hi oedd ffynhonnell cerrig a ddefnyddiwyd yng nghyfnodau cynharaf Côr y Cewri, tua 175 milltir i’r "
        "dwyrain.[[cite:d3s-coflein-carnmenyn,d3s-pcnp-foeldrygarn-walk]] Roedd adeiladwyr carneddau Foel Drygarn yn byw ymhlith "
        "yr un bryniau â’r bobl a symudodd y cerrig hynny.",
        "## Ymweld â Foel Drygarn",
        "Mae’r bryn yn codi ychydig i’r gorllewin o Grymych a’i gyrraedd ar droed ar draws rhostir agored. Mae taith fer y Parc "
        "Cenedlaethol i Foel Drygarn a Charn Menyn tua 2½ milltir, â rhyw 650 troedfedd o ddringo; nid oes arwyddion ar y "
        "llwybr, mae defaid yn pori’r bryn, a rhaid cadw cŵn ar dennyn byr.[[cite:d3s-pcnp-foeldrygarn-walk]] O’r copa mae’r "
        "olygfa’n rhedeg tua’r gogledd dros iseldir Nanhyfer i’r môr, a thua’r gorllewin ar hyd holl grib y Preseli.[[cite:fdg-bg1900]]",
        "Mae Foel Drygarn yn cadw dwy oes y Brythoniaid mewn un lle. Cododd pobl Oes yr Efydd dair carnedd fawr i’w meirw ar y "
        "copa; amgaeodd eu disgynyddion yn Oes yr Haearn y bryn â muriau, codi bron 270 o gartrefi y tu mewn iddo, nyddu, "
        "gwehyddu a masnachu yno, a pheidio byth ag aflonyddu ar feddau’r rhai a fu o’u blaen. Mae’r tair carnedd yn dal i sefyll "
        "mewn rhes ar goron y bryn, a muriau’r dref yn dal i’w hamgylchynu.",
        "-> place-carn-ingli.html | Carn Ingli, Mynydd yr Angylion",
        "-> place-carn-menyn-bluestones.html | Carn Menyn a’r cerrig gleision",
        "-> place-gors-fawr-stone-circle.html | Cylch cerrig Gors Fawr",
        "-> place-castellhenllys.html | Castell Henllys",
        "-> place-trerceiri.html | Tre’r Ceiri",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
