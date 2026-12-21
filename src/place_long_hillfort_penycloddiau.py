"""Penycloddiau, the Clwydian Range: the greatest hillfort of the range and one of the largest in Wales, nearly half a mile
long on the summit ridge above Llangwyfan, its first timber palisade set up in the twelfth to tenth centuries BC, dug by
the University of Liverpool field school from 2012. A ten-minute hillfort page (batch 2 of 15 December 2026, writer "a").
Same format as src/place_long.py; the place id is "penycloddiau", so the page is place-penycloddiau.html.

Sources read 15 Dec 2026 (prefix pcl-): Coflein (RCAHMW) 306898 and 500532 (the cairn), read in the browser on the PC;
Atlas of Hillforts of Britain and Ireland WA1155; the University of Liverpool project page; the Clwydian Range and Dee
Valley National Landscape page on Penycloddiau; E. A. Powell, Archaeology magazine Nov/Dec 2015; Thomas Pennant, Tours in
Wales vol. II (1883 ed.); Samuel Lewis, Topographical Dictionary of Wales (1834) vol. II, Llandyrnog and Nannerch;
W. Wynne Ffoulkes, 'Castra Clwydiana', Archaeologia Cambrensis 1850; J. Forde-Johnston, 'The hill-forts of the Clwyds',
Archaeologia Cambrensis 114 (1965) and 'Fieldwork on the hillforts of north Wales' (1964), and W. Gardner's presidential
address, Archaeologia Cambrensis 1926, as Welsh Journals snippets. House rules: no doubt words; miles, feet and acres."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["pcl-coflein"] = src(
    "Coflein 306898", "Coflein 306898", "Penycloddiau Hillfort, Llangwyfan (NPRN 306898)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): W. B. Horton 2007, John Wiles 2008, T. Driver",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): W. B. Horton 2007, John Wiles 2008, T. Driver",
    "A great 18.9 ha earthwork fortress crowning a mountain rising from the Vale of Clwyd; an irregular enclosure roughly "
    "794 m north-west to south-east by 134-332 m, on the southern part of the summit ridge; a single rampart and ditch, "
    "sometimes with a counterscarp, above the steepest slopes on the south-west and south-east; the ramparts doubled where "
    "the slopes are gentler; original inturned entrances on the north-east face and at the southern end, at least two on "
    "the east; up to four ramparts where the circuit cuts across the level ridge at the north-west end; an internal quarry "
    "ditch all round; an occasional pond in a small saddle; building platforms seen after burning in 1962 and 2003, the "
    "latter recorded from the air, and a ground survey in 2006 for CPAT; likely active in the Iron Age and into the Roman "
    "period; the ramparts crowned by timber breastworks, the interior crowded with great thatched roundhouses, a place of "
    "display, ritual and ceremony; new excavations by Richard Mason and Rachel Pope of the University of Liverpool from 2012.",
    "Caer bridd fawr 18.9 ha yn coroni mynydd sy’n codi o Ddyffryn Clwyd; amgaead afreolaidd tua 794 m o’r gogledd-orllewin "
    "i’r de-ddwyrain wrth 134-332 m, ar ran ddeheuol y grib; un rhagfur a ffos, weithiau â gwrthglawdd, uwchben y llethrau "
    "mwyaf serth ar y de-orllewin a’r de-ddwyrain; y rhagfuriau’n ddwbl lle mae’r llethrau’n fwynach; mynedfeydd gwreiddiol "
    "wedi’u troi i mewn ar y gogledd-ddwyrain ac yn y pen deheuol, o leiaf ddwy ar y dwyrain; hyd at bedwar rhagfur lle mae’r "
    "cylch yn croesi’r grib wastad yn y pen gogledd-orllewinol; ffos chwarel fewnol yr holl ffordd o gwmpas; pwll achlysurol "
    "mewn pant bach; llwyfannau adeiladau a welwyd ar ôl llosgi yn 1962 a 2003, a’r olaf wedi’i gofnodi o’r awyr, ac arolwg "
    "tir yn 2006 i YAC-P; yn weithredol yn Oes yr Haearn ac i’r cyfnod Rhufeinig yn ôl pob tebyg; y rhagfuriau â chanllawiau "
    "pren, y tu mewn yn llawn tai crwn mawr â tho gwellt, man arddangos, defod a seremoni; cloddio newydd gan Richard Mason a "
    "Rachel Pope o Brifysgol Lerpwl o 2012.",
    url="https://coflein.gov.uk/en/site/306898")

CITES["pcl-cairn"] = src(
    "Coflein 500532", "Coflein 500532", "Penycloddiau Cairn (NPRN 500532)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): W. B. Horton 2007, T. Driver 2009",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): W. B. Horton 2007, T. Driver 2009",
    "A mound of rubble stone, once topped by a triangulation point, marked on the first edition Ordnance Survey map; "
    "erosion from the nearby Offa's Dyke Path led CPAT to an evaluation in 2008 and a larger excavation in May 2009; the "
    "mound proved artificial, with a large pit at its centre, possibly a robbed Bronze Age cist; concluded to be a former "
    "Bronze Age burial cairn, much disturbed by the triangulation point and a walkers' cairn; to be reconstructed by the "
    "Heather and Hillforts Project.",
    "Twmpath o rwbel cerrig, â phwynt triongli arno ar un adeg, wedi’i nodi ar fap cyntaf yr Arolwg Ordnans; arweiniodd "
    "erydiad gan Lwybr Clawdd Offa gerllaw at werthusiad gan YAC-P yn 2008 a chloddio mwy ym mis Mai 2009; profwyd bod y "
    "twmpath yn artiffisial, â phwll mawr yn ei ganol, cist o Oes yr Efydd a ysbeiliwyd efallai; daethpwyd i’r casgliad mai "
    "carnedd gladdu o Oes yr Efydd ydoedd, wedi’i tharfu’n fawr gan y pwynt triongli a charnedd cerddwyr; i’w hailgodi gan "
    "Brosiect Grug a Bryngaerau.",
    url="https://coflein.gov.uk/en/site/500532")

CITES["pcl-atlas"] = src(
    "Atlas of Hillforts WA1155", "Atlas Bryngaerau WA1155", "Penycloddiau, Flintshire (WA1155)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford and University of Edinburgh",
    "Atlas of Hillforts of Britain and Ireland, Prifysgol Rhydychen a Phrifysgol Caeredin",
    "Very large and outstanding partial contour hillfort, one of the largest in Wales, on a high spur of Ordovician rocks "
    "near Llangwyfan, dominating one of the main passes through the upland; altitude 440 m; Moel Arthur about 1.1 miles away; about "
    "794 m by 134-332 m, internal area about 21 ha; at the highest point to the north up to four banks and ditches, with a "
    "Bronze Age cairn; the fourth bank separated by a berm about 6 m wide, and the ditch outside it perhaps unfinished; to "
    "the north the ramparts largely of stone; an inner quarry ditch all round, rock-cut in places; the south gate flanked "
    "by inturned banks of unequal length, as at Castell Cawr, Abergele, with a possible guard chamber; the east entrance "
    "inturned like those of Moel Arthur and Moel y Gaer, Bodfari, but with an added hornwork and no guard chambers; possible "
    "33 roundhouse platforms in the interior and 49 more close to the ramparts; S. Lewis recorded the tumulus; heather burns "
    "of 1962 and 2003; CPAT ground survey 2006; cairn excavated and reinstated by CPAT 2009; Heather and Hillforts scheme "
    "2006-2011; excavation by Rachel Pope and Richard Mason from 2012.",
    "Bryngaer gyfuchlin rannol fawr iawn a nodedig, un o’r mwyaf yng Nghymru, ar esgair uchel o greigiau Ordoficaidd ger "
    "Llangwyfan, yn tra-arglwyddiaethu ar un o’r prif fylchau drwy’r ucheldir; uchder 440 m; Moel Arthur tua 1.1 milltir i ffwrdd; tua "
    "794 m wrth 134-332 m, arwynebedd mewnol tua 21 ha; yn y pwynt uchaf i’r gogledd hyd at bedwar clawdd a ffos, â charnedd "
    "o Oes yr Efydd; y pedwerydd clawdd wedi’i wahanu gan silff tua 6 m o led, a’r ffos y tu allan iddo’n anorffenedig efallai; "
    "i’r gogledd y rhagfuriau o gerrig yn bennaf; ffos chwarel fewnol yr holl ffordd o gwmpas, wedi’i thorri yn y graig mewn "
    "mannau; y porth deheuol rhwng cloddiau wedi’u troi i mewn o hyd anghyfartal, fel yng Nghastell Cawr, Abergele, â chell "
    "warchod bosibl; y fynedfa ddwyreiniol wedi’i throi i mewn fel rhai Moel Arthur a Moel y Gaer, Bodfari, ond â gwaith corn "
    "ychwanegol a heb gelloedd gwarchod; 33 o lwyfannau tai crwn posibl y tu mewn a 49 arall yn agos at y rhagfuriau; cofnododd "
    "S. Lewis y twmpath; llosgi grug yn 1962 a 2003; arolwg tir YAC-P 2006; cloddio’r garnedd a’i hadfer gan YAC-P 2009; "
    "cynllun Grug a Bryngaerau 2006-2011; cloddio gan Rachel Pope a Richard Mason o 2012.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1155.html")

CITES["pcl-liverpool"] = src(
    "University of Liverpool: Penycloddiau", "Prifysgol Lerpwl: Penycloddiau", "Penycloddiau Hillfort excavations",
    "University of Liverpool, Archaeology, Classics and Egyptology; Dr Rachel Pope (director), Richard Mason and Jenn Danis",
    "Prifysgol Lerpwl, Archaeoleg, Clasuron ac Eifftoleg; Dr Rachel Pope (cyfarwyddwr), Richard Mason a Jenn Danis",
    "The Liverpool field school at Penycloddiau, with Cadw, Denbighshire County Council and the Institute for Field Research; "
    "19 ha, the largest hillfort in Wales, at 440 m on the Clwydian Range routeway; 430 undergraduates trained, 60-80 a "
    "season; Area 1 an open trench 36 x 8 m across quarry scoop, inner rampart, ditch and outer rampart, Area 3 a house "
    "platform 12 x 12 m; phases: an oak palisade of the 12th-10th centuries cal. BC; a hazel wattle fence of the early to "
    "mid 9th century cal. BC; a low timber and stone 'box' rampart 2.5 m wide and 0.6 m high, burnt about 820 cal. BC; an "
    "Early Iron Age boulder-faced rampart, core 2.5 m wide and 0.9 m high, built from a V-shaped rock-cut ditch 1.9 m deep "
    "and topped by a hedge; about the 4th century BC a rampart 2.5 m wide and 1.8 m high, built in three rapid phases, then "
    "collapsed; about the 3rd century BC a rampart 5 m wide and 1.9 m high, refaced, lime-capped and over-built; a house "
    "platform 6 m across with organic walls, a south-east door and a beaten earth floor, dated to the 2nd century cal. BC; "
    "2012 pilot recording sheep-scrape damage for Cadw; 2015 lime capping found and a kerbed, metalled walkway along the "
    "ditch edge; 2016 the ditch, backfilled with 40 tonnes of stone; 2017 geophysics of the whole interior; 2018 Bronze Age "
    "levels; 2019 no evidence of arable farming despite sampling every context, and Late Bronze Age hazel coppicing; 2020 "
    "radiocarbon dating of seven phases; on Digging for Britain in 2018; Pope, Mason and Campbell, Penycloddiau and "
    "Britain's First Hillforts, in preparation.",
    "Ysgol faes Lerpwl ym Mhenycloddiau, gyda Cadw, Cyngor Sir Ddinbych a’r Institute for Field Research; 19 ha, y fryngaer "
    "fwyaf yng Nghymru, ar 440 m ar ffordd Bryniau Clwyd; 430 o israddedigion wedi’u hyfforddi, 60-80 bob tymor; Ardal 1 yn "
    "ffos agored 36 x 8 m ar draws y pant chwarel, y rhagfur mewnol, y ffos a’r rhagfur allanol, Ardal 3 yn llwyfan tŷ 12 x 12 "
    "m; cyfnodau: palis derw o’r 12fed-10fed ganrif CC; ffens plethwaith cyll o ddechrau i ganol y 9fed ganrif CC; rhagfur "
    "‘bocs’ isel o bren a cherrig 2.5 m o led a 0.6 m o uchder, a losgwyd tua 820 CC; rhagfur â wyneb o glogfeini o Oes yr "
    "Haearn Gynnar, craidd 2.5 m o led a 0.9 m o uchder, a godwyd o ffos siâp V 1.9 m o ddyfnder yn y graig, â gwrych ar ei ben; "
    "tua’r 4edd ganrif CC rhagfur 2.5 m o led a 1.8 m o uchder, a godwyd mewn tri chyfnod cyflym ac a gwympodd wedyn; tua’r "
    "3edd ganrif CC rhagfur 5 m o led a 1.9 m o uchder, ag wyneb newydd, cap o galch ac adeiladu drosto; llwyfan tŷ 6 m ar "
    "draws â muriau organig, drws ar y de-ddwyrain a llawr o bridd wedi’i guro, o’r 2il ganrif CC; 2012 cofnodi difrod crafu "
    "defaid i Cadw; 2015 cap calch a llwybr metlin ag ymyl ar hyd y ffos; 2016 cloddio’r ffos a’i hôl-lenwi â 40 tunnell o gerrig; 2017 "
    "geoffiseg yr holl du mewn; 2018 haenau Oes yr Efydd; 2019 dim tystiolaeth o dir âr er samplu pob haen, a phrysgoedio cyll "
    "o Oes yr Efydd Ddiweddar; 2020 dyddio radiocarbon saith cyfnod; ar Digging for Britain yn 2018.",
    url="https://www.liverpool.ac.uk/archaeology-classics-and-egyptology/research/projects/penycloddiau-hillfort-excavations/")

CITES["pcl-aonb"] = src(
    "Clwydian Range and Dee Valley: Penycloddiau", "Bryniau Clwyd a Dyffryn Dyfrdwy: Penycloddiau", "Penycloddiau",
    "Clwydian Range and Dee Valley National Landscape (AONB), Denbighshire County Council",
    "Tirwedd Genedlaethol Bryniau Clwyd a Dyffryn Dyfrdwy (AHNE), Cyngor Sir Ddinbych",
    "The largest hillfort on the Clwydian Range and one of the largest in Wales, with multiple ditches and extensive "
    "ramparts to the north and north-west; entrances in the southern and eastern ramparts and possibly the western; "
    "roundhouses throughout, a possible enclosure and central ponds that may have supplied water; Forde-Johnston proposed "
    "three stages of building in the 1960s, confirmed by the Heather and Hillforts project; no excavations known before "
    "2004; the Heather and Hillforts project (2004-2010) found 43 possible platforms by topographical survey, CPAT dug a "
    "trench on the possible Bronze Age mound, and geophysics by Engineering Archaeology Services and volunteers revealed new "
    "roundhouses and a possible enclosure; the Liverpool field school of 2012-2018 under Dr Rachel Pope and Richard Mason "
    "excavated part of the eastern rampart and a roundhouse platform: the rampart was once a 3 m wide dry stone wall with a "
    "track round its outside and a 2.5 m ditch; few artefacts survived, so dating rests on radiocarbon; a Llandyrnog "
    "community coffee morning helped pay for some of the dating; Offa's Dyke National Trail runs through the fort.",
    "Y fryngaer fwyaf ar Fryniau Clwyd ac un o’r mwyaf yng Nghymru, â sawl ffos a rhagfuriau helaeth i’r gogledd a’r "
    "gogledd-orllewin; mynedfeydd yn y rhagfuriau deheuol a dwyreiniol ac efallai’r gorllewinol; tai crwn drwyddi, amgaead "
    "posibl a phyllau canolog a allai fod wedi rhoi dŵr; cynigiodd Forde-Johnston dri chyfnod adeiladu yn y 1960au, a "
    "gadarnhawyd gan brosiect Grug a Bryngaerau; dim cloddio hysbys cyn 2004; cafodd prosiect Grug a Bryngaerau (2004-2010) 43 "
    "o lwyfannau posibl drwy arolwg topograffig, cloddiodd YAC-P ffos ar y twmpath posibl o Oes yr Efydd, a datgelodd "
    "geoffiseg gan Engineering Archaeology Services a gwirfoddolwyr dai crwn newydd ac amgaead posibl; cloddiodd ysgol faes "
    "Lerpwl 2012-2018 dan Dr Rachel Pope a Richard Mason ran o’r rhagfur dwyreiniol a llwyfan tŷ crwn: bu’r rhagfur unwaith "
    "yn fur sych 3 m o led â llwybr o’i gwmpas y tu allan a ffos 2.5 m; ychydig o arteffactau a oroesodd, felly mae’r dyddio’n "
    "dibynnu ar radiocarbon; helpodd bore coffi cymunedol yn Llandyrnog i dalu am rywfaint o’r dyddio; mae Llwybr Cenedlaethol "
    "Clawdd Offa’n rhedeg drwy’r gaer.",
    url="https://www.clwydianrangeanddeevalleyaonb.org.uk/penycloddiau/")

CITES["pcl-powell"] = src(
    "Powell, Archaeology 2015", "Powell, Archaeology 2015", "Hillforts of the Iron Age (Letter from Wales)",
    "Eric A. Powell, Archaeology magazine, November/December 2015, 54-63",
    "Eric A. Powell, cylchgrawn Archaeology, Tachwedd/Rhagfyr 2015, 54-63",
    "Penycloddiau about 60 acres, the largest hillfort in Wales, almost 1,500 feet up; one calculation estimates that "
    "10,400 trees were felled to build it; 70 roundhouses identified; Rachel Pope's team digging the rampart at the east "
    "entrance found 'chaotic and dense layers of rocks', with signs of repair or rebuilding over a long period; co-director "
    "Rich Mason found a previously unknown entrance due west of the dig; Pope: 'We need to understand the region on its own terms.'",
    "Penycloddiau tua 60 erw, y fryngaer fwyaf yng Nghymru, bron 1,500 troedfedd i fyny; mae un cyfrif yn amcangyfrif y "
    "torrwyd 10,400 o goed i’w chodi; 70 o dai crwn wedi’u nodi; cafodd tîm Rachel Pope, wrth gloddio’r rhagfur wrth y "
    "fynedfa ddwyreiniol, haenau anhrefnus a thrwchus o gerrig, ag arwyddion trwsio neu ailgodi dros gyfnod hir; cafodd y "
    "cyd-gyfarwyddwr Rich Mason fynedfa anhysbys hyd hynny yn union i’r gorllewin o’r cloddio; Pope: rhaid deall yr ardal ar ei "
    "thelerau ei hun.",
    url="https://archaeology.org/?p=4404")

CITES["pcl-pennant"] = src(
    "Pennant, Tours in Wales II", "Pennant, Tours in Wales II", "Tours in Wales, vol. II: British posts",
    "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778-83), vol. II, pp. 61-62; Internet Archive",
    "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778-83), cyf. II, tt. 61-62; Internet Archive",
    "'The third are the vast entrenchments on Bryn y Cloddiau, or the hill of ditches. This is the largest we have; being "
    "a mile and a half in circuit, and defended by single, double, triple, and even quadruple ditches, according to the "
    "exigencies of the sides. In the foss next to the area, are numbers of hollows, as if designed for lodgments of men, on "
    "a particular guard'; the posts always within sight of one another, so that notice might be given by fire or signal.",
    "Y trydydd yw cloddiau enfawr Bryn y Cloddiau, y fwyaf sydd gennym, filltir a hanner o gylch, wedi’i hamddiffyn gan "
    "ffosydd sengl, dwbl, triphlyg a hyd yn oed bedwarplyg yn ôl gofynion yr ochrau; yn y ffos nesaf at y tu mewn mae nifer "
    "o bantiau, fel petaent wedi’u bwriadu i letya gwŷr ar wyliadwriaeth; yr amddiffynfeydd bob amser o fewn golwg i’w "
    "gilydd, er mwyn rhoi rhybudd drwy dân neu arwydd.",
    url="https://archive.org/details/toursinwales02penn")

CITES["pcl-lewis"] = src(
    "Lewis, Topographical Dictionary 1834", "Lewis, Topographical Dictionary 1834", "A Topographical Dictionary of Wales, vol. II: Llandyrnog and Nannerch",
    "Samuel Lewis (London: S. Lewis and Co., 1834); Internet Archive",
    "Samuel Lewis (Llundain: S. Lewis and Co., 1834); Internet Archive",
    "Llandyrnog: the principal military post on the Clwydian mountains 'from its strong fortifications was called Bryn y "
    "Cloddiau, or \"the hill of ditches\"'; the enclosed area one mile and three-quarters in circumference, defended by "
    "single, double, triple and quadruple entrenchments; the principal entrance on the west, with only a single fosse; on "
    "the north five fosses; within, several hollows, 'now filled with pools of water'; in the centre of the camp a large "
    "tumulus. Nannerch: Pen y Cloddiau 'the most extensive British fortification in this part of the principality'.",
    "Llandyrnog: gelwid yr amddiffynfa bennaf ar Fryniau Clwyd yn Fryn y Cloddiau oherwydd ei hamddiffynfeydd cryf; y tir a "
    "amgaewyd filltir a thri chwarter o gylch, wedi’i amddiffyn gan ffosydd sengl, dwbl, triphlyg a phedwarplyg; y brif "
    "fynedfa ar y gorllewin, ag un ffos yn unig; ar y gogledd bum ffos; y tu mewn, sawl pant, wedi’u llenwi â phyllau dŵr "
    "bellach; yng nghanol y gaer dwmpath mawr. Nannerch: Pen y Cloddiau, yr amddiffynfa Frythonig helaethaf yn y rhan hon o’r "
    "dywysogaeth.",
    url="https://archive.org/details/topographicaldic12lewi")

CITES["pcl-ffoulkes"] = src(
    "Ffoulkes, Arch. Camb. 1850", "Ffoulkes, Arch. Camb. 1850", "Castra Clwydiana",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis new series vol. 1 (1850), 174-87 (p. 186); Internet Archive",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis cyfres newydd cyf. 1 (1850), 174-87 (t. 186); Internet Archive",
    "'The most remarkable encampment in the whole chain, Pen y Cloddiau ... meets our view next'; 'its extraordinary size, "
    "the multiplicity, strength, and boldness of its fortifications, bespeak for it a high place in the catalogue of ancient "
    "encampments existing in this island'; 'now reduced to the humble and strangely contrasted condition of a sheep pasture'.",
    "‘Y gaer fwyaf nodedig yn yr holl gadwyn, Pen y Cloddiau’; mae ei maint anghyffredin, a nifer, cryfder a beiddgarwch ei "
    "hamddiffynfeydd, yn hawlio iddi le uchel ymhlith hen gaerau’r ynys hon; bellach wedi’i darostwng i fod yn borfa defaid.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1850-07_1_3")

CITES["pcl-clwyds"] = src(
    "Forde-Johnston, Arch. Camb. 1965", "Forde-Johnston, Arch. Camb. 1965", "The hill-forts of the Clwyds",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78 (Pen-y-Cloddiau, 163-8); Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78 (Pen-y-Cloddiau, 163-8); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Pen-y-Cloddiau, in Ysgeifiog and Nannerch (Flintshire) and Llandyrnog (Denbighshire), 'is situated just over a mile "
    "north-west of Moel Arthur and is one of the largest hill-forts in Wales. Its overall area is about 64 acres, the "
    "defences occupying about 12 acres'.",
    "Saif Pen-y-Cloddiau, ym mhlwyfi Ysgeifiog a Nannerch (Sir y Fflint) a Llandyrnog (Sir Ddinbych), ychydig dros filltir i’r "
    "gogledd-orllewin o Foel Arthur ac mae’n un o fryngaerau mwyaf Cymru; tua 64 erw i gyd, a’r amddiffynfeydd yn cymryd tua 12 erw.",
    url=_WJ + "Pen-y-Cloddiau+area+acres")

CITES["pcl-fieldwork"] = src(
    "Forde-Johnston, Fieldwork 1964", "Forde-Johnston, Fieldwork 1964", "Fieldwork on the hillforts of north Wales",
    "J. Forde-Johnston, Flintshire Historical Society Publications 21 (1964), 1-20; Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 21 (1964), 1-20; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "'At Pen-y-Cloddiau the defences of the southern half of the hillfort in general follow the contours. At the northern "
    "end, however, they can be seen to swing across the top of the hill, embracing, but only just, the highest point of the hill.'",
    "Ym Mhen-y-Cloddiau mae amddiffynfeydd hanner deheuol y fryngaer yn dilyn y cyfuchliniau ar y cyfan; yn y pen gogleddol, "
    "fodd bynnag, gwelir hwy’n troi ar draws pen y bryn, gan gofleidio, o drwch blewyn, bwynt uchaf y bryn.",
    url=_WJ + "Pen-y-Cloddiau+Forde-Johnston+quadruple")

CITES["pcl-gardner"] = src(
    "Gardner, Arch. Camb. 1926", "Gardner, Arch. Camb. 1926", "Presidential address",
    "Willoughby Gardner, Archaeologia Cambrensis 7th series vol. 6 (1926), 221-82; Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 7fed gyfres cyf. 6 (1926), 221-82; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Y Corddyn, 37 acres in all, 'is the largest hill-fort in North Wales, with the exception of that on Pen y Cloddiau on "
    "the Clwyd range, which has an interior area, in one enclosure only, of about fifty acres'.",
    "Y Corddyn, 37 erw i gyd, yw’r fryngaer fwyaf yn y gogledd, ac eithrio honno ar Ben y Cloddiau ar Fryniau Clwyd, sydd â "
    "thu mewn, mewn un amgaead yn unig, o tua hanner can erw.",
    url=_WJ + "Pen-y-Cloddiau+area+acres")

LONG["penycloddiau"] = dict(
    en=[
        "Penycloddiau is the greatest hillfort of the Clwydian Range and one of the largest in Wales. Its ramparts close in "
        "about 47 acres of the summit ridge above Llangwyfan, nearly half a mile from end to end, and the Liverpool "
        "archaeologists who dug there for seven summers count it the largest hillfort in Wales.[[cite:pcl-coflein,pcl-liverpool]] "
        "Its name tells what the people of the Vale saw in it: Pen y Cloddiau, the top of the ditches, and in older writing "
        "Bryn y Cloddiau, ‘the hill of ditches’.[[cite:pcl-pennant,pcl-lewis]] The digging has shown that people first fenced "
        "this hilltop with oak timber some three thousand years ago, and built and rebuilt its walls for nearly a thousand "
        "years after.[[cite:pcl-liverpool]] This page tells what the old writers saw and what the spade has found.",
        "|| Where | The summit ridge between Llangwyfan and Nannerch, Clwydian Range, on the Flintshire-Denbighshire border[[cite:pcl-coflein,pcl-clwyds]]",
        "|| Height | About 1,445 feet (440 metres)[[cite:pcl-liverpool,pcl-atlas]]",
        "|| Size | About 870 yards long and up to 360 yards wide; about 47 acres inside[[cite:pcl-coflein]]",
        "|| Defences | One rampart on the steep sides, two on the gentler, up to four across the northern ridge[[cite:pcl-coflein,pcl-atlas]]",
        "|| First fence | An oak palisade of the twelfth to tenth centuries BC[[cite:pcl-liverpool]]",
        "|| Digs | CPAT on the summit cairn, 2008-09; the University of Liverpool, 2012-2018[[cite:pcl-cairn,pcl-liverpool]]",
        "## The Hill of Ditches",
        "Thomas Pennant counted Bryn y Cloddiau the third of the chain of forts along the Clwydian hills, after Moel Hiraddug "
        "and Moel y Gaer, and the greatest of them all. ‘This is the largest we have,’ he wrote, ‘being a mile and a half in "
        "circuit, and defended by single, double, triple, and even quadruple ditches, according to the exigencies of the "
        "sides.’[[cite:pcl-pennant]] In the ditch nearest the interior he saw many hollows, ‘as if designed for lodgments of "
        "men, on a particular guard’.[[cite:pcl-pennant]]",
        "Samuel Lewis, in his dictionary of 1834, gave it the same name and the same meaning, ‘the hill of ditches’, and made "
        "the circuit a mile and three-quarters. He placed the main entrance on the west, where there was only a single ditch, "
        "counted five ditches on the north, where the hill is easiest to climb, and noted that the hollows inside were ‘now "
        "filled with pools of water’. In the centre of the camp, he wrote, there was a large mound.[[cite:pcl-lewis]] Under the "
        "parish of Nannerch he called Pen y Cloddiau ‘the most extensive British fortification in this part of the "
        "principality’.[[cite:pcl-lewis]]",
        "Wynne Ffoulkes, who dug at the forts to the south in 1849, did not reach Penycloddiau, but he looked on it with awe. He "
        "called it ‘the most remarkable encampment in the whole chain’, and wrote that ‘its extraordinary size, the multiplicity, "
        "strength, and boldness of its fortifications, bespeak for it a high place in the catalogue of ancient encampments "
        "existing in this island’.[[cite:pcl-ffoulkes]] In his day the greatest fort of the range was a sheep pasture.[[cite:pcl-ffoulkes]]",
        "## A Fortress Along a Ridge",
        "The fort lies along the southern part of a long summit ridge that rises from the Vale of Clwyd, on a high spur of "
        "Ordovician rock near Llangwyfan.[[cite:pcl-coflein,pcl-atlas]] It commands one of the main passes through the hills.[[cite:pcl-atlas]] "
        "Moel Arthur stands just over a mile to the south-east, and the two forts are in plain sight of each other.[[cite:pcl-clwyds,pcl-atlas]] "
        "The boundary between Flintshire and Denbighshire runs across the hill, so the fort lies in three parishes: Ysgeifiog "
        "and Nannerch on the Flintshire side and Llandyrnog on the Denbighshire side.[[cite:pcl-clwyds]]",
        "The enclosure is long and irregular, about 870 yards from north-west to south-east and between 145 and 360 yards "
        "across.[[cite:pcl-coflein]] The measures of its area vary with the way they are taken. The Royal Commission gives about "
        "47 acres inside the ramparts; the Atlas of Hillforts gives about 52; Willoughby Gardner, in 1926, gave ‘about fifty "
        "acres’ in one enclosure; and Forde-Johnston, counting the banks and ditches too, made the whole work about 64 "
        "acres.[[cite:pcl-coflein,pcl-atlas,pcl-gardner,pcl-clwyds]] However it is measured, Gardner judged it the largest "
        "hillfort in north Wales.[[cite:pcl-gardner]]",
        "The builders let the hill do much of the work. On the south-west and on the southern part of the east side the slopes "
        "fall away steeply, and there a single rampart and ditch was enough, sometimes with a low bank beyond the ditch. Where "
        "the slopes are gentler the ramparts are doubled.[[cite:pcl-coflein]] Forde-Johnston saw that in the southern half the "
        "defences follow the contours of the hill, but at the northern end they swing across the top of the ridge, ‘embracing, "
        "but only just, the highest point of the hill’.[[cite:pcl-fieldwork]]",
        "That northern end, where the ridge runs on level and open, was the weakest side, and there the defences are deepest: "
        "up to four banks and ditches, largely of stone.[[cite:pcl-coflein,pcl-atlas]] The fourth, outermost bank is set apart "
        "by a level strip about twenty feet wide, and the ditch beyond it may never have been finished.[[cite:pcl-atlas]] All the "
        "way round, inside the ramparts, runs the quarry ditch from which their stone and earth were dug, cut into the rock in "
        "places.[[cite:pcl-coflein,pcl-atlas]]",
        "## The Gates",
        "The first gateways open onto the gentler slopes on the north-east face and at the southern end.[[cite:pcl-coflein]] The "
        "southern gate was set further down the hill than it need have been, between inturned banks of unequal length, like the "
        "gate of Castell Cawr above Abergele, and there may have been a guard chamber just inside.[[cite:pcl-atlas]] The eastern "
        "gate, where the ground falls steeply away, is inturned like the gates of Moel Arthur and of Moel y Gaer above "
        "Bodfari, but with an extra outwork on its south side and no guard chambers.[[cite:pcl-atlas]]",
        "There are at least two entrances on the east side.[[cite:pcl-coflein]] During the Liverpool excavations the "
        "co-director Richard Mason found another, unknown until then, due west of the dig, and the national landscape office "
        "lists a possible western entrance beside the southern and eastern ones.[[cite:pcl-powell,pcl-aonb]] Lewis, in 1834, had "
        "already placed the main entrance on the west.[[cite:pcl-lewis]]",
        "## A Town of Roundhouses",
        "Penycloddiau was not an empty refuge. When the heather was burned in 1962 and again in 2003, the level platforms "
        "where houses had stood showed clearly, and in 2003 they were recorded from the air by the Royal Commission.[[cite:pcl-coflein,pcl-atlas]] "
        "A ground survey for the Clwyd-Powys Archaeological Trust followed in 2006.[[cite:pcl-coflein]] The Heather and Hillforts "
        "project found 43 possible platforms in its survey, and its geophysical survey, carried out by Engineering "
        "Archaeology Services with volunteers, revealed more roundhouses and a possible enclosure.[[cite:pcl-aonb]]",
        "The Atlas of Hillforts counts some 33 possible house platforms in the open interior and 49 more tucked in close to the "
        "ramparts, and by 2015 the Liverpool team had identified about 70 roundhouses.[[cite:pcl-atlas,pcl-powell]] In a small "
        "saddle in the interior a pond lies at times, and Lewis saw hollows inside the fort filled with pools; they may have given the people water.[[cite:pcl-coflein,pcl-aonb,pcl-lewis]] "
        "The Royal Commission pictures the fort in its prime: ramparts crowned with timber breastworks, an interior crowded "
        "with great thatched roundhouses, and a place of display, ritual and ceremony.[[cite:pcl-coflein]]",
        "## The Cairn on the Summit",
        "At the northern end, on the highest point of the hill, the ramparts wrap round a mound of stone.[[cite:pcl-atlas]] It is "
        "the ‘large tumulus’ that Lewis recorded, and it was once topped by an Ordnance Survey triangulation point.[[cite:pcl-lewis,pcl-cairn]] "
        "Offa’s Dyke Path runs past it, and walkers’ feet began to wear it away. So in 2008 and in May 2009 the Clwyd-Powys "
        "Archaeological Trust dug into it to learn what it was.[[cite:pcl-cairn]]",
        "The mound proved to be made by people, with a large pit at its centre, perhaps the place of a stone burial chest of "
        "the Bronze Age that had been robbed long ago. The Trust concluded that it was a burial cairn of the Bronze Age, much "
        "disturbed in later times by the triangulation point and by a walkers’ cairn heaped on top.[[cite:pcl-cairn]] After the "
        "dig the Heather and Hillforts project rebuilt it.[[cite:pcl-cairn,pcl-atlas]] The highest point of the hill was a place "
        "of burial before it was a fortress, and the fort’s builders drew their ramparts round it.",
        "## Seven Summers of Digging",
        "Before 2004 no excavation at Penycloddiau was known.[[cite:pcl-aonb]] In 2012 the University of Liverpool began a field "
        "school there, led by Dr Rachel Pope with Richard Mason and Jenn Danis, in partnership with Cadw, Denbighshire County "
        "Council and the Institute for Field Research.[[cite:pcl-liverpool]] Over seven seasons 430 students learned their "
        "craft on the hill, between 60 and 80 each summer, and some came from the United States, Canada and Australia.[[cite:pcl-liverpool]]",
        "The first season, in 2012, was a pilot. Sheep had scraped hollows into the inner rampart, and the team "
        "recorded the damage for Cadw and found that deep prehistoric layers lay beneath.[[cite:pcl-liverpool]] From then on "
        "the main work was one long, open trench, about 118 feet by 26, cut across the eastern defences from the quarry hollow "
        "inside, through the inner rampart and ditch, to the outer rampart.[[cite:pcl-liverpool]] A second area, about 40 feet "
        "square, took in a house platform.[[cite:pcl-liverpool]]",
        "Few objects survived on the hill, so the story of the fort has been built from the layers themselves "
        "and from radiocarbon dates.[[cite:pcl-aonb]] Some of that dating was paid for by a community coffee morning in "
        "Llandyrnog.[[cite:pcl-aonb]] Rachel Pope put the aim of the work plainly: ‘We need to understand the region on its own "
        "terms.’[[cite:pcl-powell]]",
        "## A Thousand Years of Walls",
        "What the trench revealed is one of the longest stories of any hillfort in Britain. The first enclosure was a palisade "
        "of oak posts, set up in the twelfth to tenth centuries BC, in the Late Bronze Age.[[cite:pcl-liverpool]] It was "
        "followed in the early to middle ninth century BC by a fence of woven hazel.[[cite:pcl-liverpool]] Then came a low "
        "rampart of timber and stone built as a box, about eight feet wide and two feet high, which was burnt about 820 BC.[[cite:pcl-liverpool]]",
        "In the Early Iron Age the builders raised a rampart faced with boulders, its stone core about eight feet wide and three "
        "feet high. They dug its material from a V-shaped ditch cut into the rock, more than six feet deep, and planted a hedge "
        "along the top.[[cite:pcl-liverpool]] Around the fourth century BC the rampart was raised again, eight feet wide and "
        "about six feet high, in three quick stages, and later it fell.[[cite:pcl-liverpool]] Around the third century BC it was "
        "rebuilt on a grand scale, some sixteen feet wide and more than six feet high, with a new face and a capping of lime, "
        "and later built over.[[cite:pcl-liverpool]]",
        "Other details bring the walls to life. The ditch edge was joined to a kerbed walkway with a hard-metalled surface, "
        "found in 2015; in 2016 the diggers emptied the rock-cut ditch and filled it in again with forty tonnes of stone.[[cite:pcl-liverpool]] The national "
        "landscape office describes the eastern rampart at one stage as a dry-stone wall about ten feet wide, with a track "
        "running round its outside and a ditch beyond.[[cite:pcl-aonb]] The diggers of 2015 met ‘chaotic and dense layers of "
        "rocks’ at the east entrance, the mark of a wall repaired and rebuilt over a long time.[[cite:pcl-powell]] One "
        "calculation reckoned that 10,400 trees were felled to build the fort.[[cite:pcl-powell]]",
        "By 2020 the radiocarbon dates had sorted the whole sequence into seven phases: two palisades of the Late Bronze Age, "
        "the burnt box rampart, three phases of Iron Age rampart, and a house.[[cite:pcl-liverpool]] The team is writing the "
        "full account under the title Penycloddiau and Britain’s First Hillforts.[[cite:pcl-liverpool]]",
        "## A House of the Second Century BC",
        "The house platform was dug completely. On it had stood a round house about twenty feet across, with walls of timber, "
        "wattle or other organic stuff, a door facing south-east and a floor of beaten earth. Its occupation is dated to the "
        "second century BC.[[cite:pcl-liverpool]] It is one of the many platforms that fill the fort, and the first to be "
        "opened.[[cite:pcl-liverpool,pcl-atlas]]",
        "The soil samples held a surprise. Thirty litres were sieved from every layer, and none showed signs of growing crops: "
        "no evidence of ploughed fields was found.[[cite:pcl-liverpool]] They did show that in the Late Bronze Age the hazel "
        "woods round the hill were managed by coppicing, cut back so that they grew again in straight poles of the kind "
        "used in a wattle fence.[[cite:pcl-liverpool]] The people of Penycloddiau knew their woods and their hills, and "
        "worked them over many generations.",
        "## The Fort on Screen and Underfoot",
        "In 2018 the work at Penycloddiau was shown on the television series Digging for Britain, and in 2015 the American "
        "magazine Archaeology told its readers about it.[[cite:pcl-liverpool,pcl-powell]] The University of Oxford’s dig at "
        "Moel y Gaer, Bodfari, ran alongside it on the next fort to the north.[[cite:pcl-liverpool]]",
        "Today Offa’s Dyke Path runs through the fort, and the hill is reached from Llangwyfan by a small car park about a "
        "quarter of a mile away.[[cite:pcl-aonb]] The ramparts and the house platforms lie under rough grass and heather, and "
        "the national landscape office suggests that building the fort, perhaps over several generations, may itself have "
        "drawn the communities of the hills together.[[cite:pcl-aonb]]",
        "## The Greatest Fort of the Range",
        "Pennant called it the largest of all, Ffoulkes the most remarkable in the whole chain, and Gardner the largest in "
        "north Wales.[[cite:pcl-pennant,pcl-ffoulkes,pcl-gardner]] The spade has added depth to that size. On this ridge the "
        "people of the Clwydian hills set an oak fence round their hilltop in the Late Bronze Age, and over nearly a thousand "
        "years they rebuilt it in wattle, in timber and stone, and at last in great walls of boulders, rock and lime, with a "
        "hedge along the top and a paved walk beside the ditch.[[cite:pcl-liverpool]] Inside stood dozens of roundhouses, and "
        "at the head of the ridge the Bronze Age cairn of their ancestors, which they took inside their walls.[[cite:pcl-atlas,pcl-cairn]] "
        "Penycloddiau, the hill of ditches, is among the first hillforts of Britain and one of the greatest in Wales, the work "
        "of many generations of the Britons who lived along the Clwydian Range.[[cite:pcl-liverpool,pcl-coflein]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> place-foel-fenlli.html | Foel Fenlli",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Penycloddiau yw bryngaer fwyaf Bryniau Clwyd ac un o’r mwyaf yng Nghymru. Mae ei rhagfuriau’n amgáu tua 47 erw o’r "
        "grib uwchben Llangwyfan, bron hanner milltir o un pen i’r llall, ac mae archaeolegwyr Lerpwl a fu’n cloddio yno am saith "
        "haf yn ei chyfrif yn fryngaer fwyaf Cymru.[[cite:pcl-coflein,pcl-liverpool]] Mae ei henw’n dweud beth a welai pobl y "
        "Dyffryn ynddi: Pen y Cloddiau, ac mewn hen ysgrifau Bryn y Cloddiau.[[cite:pcl-pennant,pcl-lewis]] Mae’r cloddio wedi "
        "dangos bod pobl wedi ffensio pen y bryn hwn gyntaf â phren derw tua thair mil o flynyddoedd yn ôl, ac wedi codi ac "
        "ailgodi ei muriau am bron i fil o flynyddoedd wedyn.[[cite:pcl-liverpool]] Mae’r dudalen hon yn dweud beth a welodd yr "
        "hen awduron a beth a gafodd y rhaw.",
        "|| Ble | Y grib rhwng Llangwyfan a Nannerch, Bryniau Clwyd, ar ffin Sir y Fflint a Sir Ddinbych[[cite:pcl-coflein,pcl-clwyds]]",
        "|| Uchder | Tua 1,445 troedfedd (440 metr)[[cite:pcl-liverpool,pcl-atlas]]",
        "|| Maint | Tua 870 llath o hyd a hyd at 360 llath o led; tua 47 erw y tu mewn[[cite:pcl-coflein]]",
        "|| Amddiffynfeydd | Un rhagfur ar yr ochrau serth, dau ar y rhai mwyn, hyd at bedwar ar draws y grib ogleddol[[cite:pcl-coflein,pcl-atlas]]",
        "|| Y ffens gyntaf | Palis derw o’r ddeuddegfed i’r ddegfed ganrif CC[[cite:pcl-liverpool]]",
        "|| Cloddio | YAC-P ar y garnedd ar y copa, 2008-09; Prifysgol Lerpwl, 2012-2018[[cite:pcl-cairn,pcl-liverpool]]",
        "## Bryn y Cloddiau",
        "Cyfrifai Thomas Pennant Fryn y Cloddiau’n drydedd yn y gadwyn o gaerau ar hyd Bryniau Clwyd, ar ôl Moel Hiraddug a Moel "
        "y Gaer, a’r fwyaf ohonynt i gyd. ‘Hon yw’r fwyaf sydd gennym,’ ysgrifennodd, ‘yn filltir a hanner o gylch, ac wedi’i "
        "hamddiffyn gan ffosydd sengl, dwbl, triphlyg a hyd yn oed bedwarplyg, yn ôl gofynion yr ochrau.’[[cite:pcl-pennant]] Yn y "
        "ffos nesaf at y tu mewn gwelai lawer o bantiau, ‘fel petaent wedi’u bwriadu i letya gwŷr ar wyliadwriaeth arbennig’.[[cite:pcl-pennant]]",
        "Rhoddodd Samuel Lewis, yn ei eiriadur yn 1834, yr un enw a’r un ystyr iddi, a gwneud y cylch yn filltir a thri chwarter. "
        "Gosododd y brif fynedfa ar y gorllewin, lle nad oedd ond un ffos, cyfrifodd bum ffos ar y gogledd, lle mae’r bryn hawsaf ei "
        "ddringo, a nododd fod y pantiau y tu mewn ‘wedi’u llenwi â phyllau dŵr bellach’. Yng nghanol y gaer, ysgrifennodd, roedd "
        "twmpath mawr.[[cite:pcl-lewis]] O dan blwyf Nannerch galwodd Ben y Cloddiau’n ‘amddiffynfa Frythonig helaethaf y rhan hon o’r "
        "dywysogaeth’.[[cite:pcl-lewis]]",
        "Ni chyrhaeddodd Wynne Ffoulkes, a gloddiodd yn y caerau i’r de yn 1849, Benycloddiau, ond edrychai arni â pharchedig ofn. "
        "Galwodd hi’n ‘y gaer fwyaf nodedig yn yr holl gadwyn’, ac ysgrifennodd fod ‘ei maint anghyffredin, a nifer, cryfder a "
        "beiddgarwch ei hamddiffynfeydd, yn hawlio iddi le uchel ymhlith hen gaerau’r ynys hon’.[[cite:pcl-ffoulkes]] Yn ei ddydd "
        "ef porfa defaid oedd caer fwyaf y bryniau.[[cite:pcl-ffoulkes]]",
        "## Caer ar Hyd Crib",
        "Gorwedd y gaer ar hyd rhan ddeheuol crib hir sy’n codi o Ddyffryn Clwyd, ar esgair uchel o graig Ordoficaidd ger "
        "Llangwyfan.[[cite:pcl-coflein,pcl-atlas]] Mae’n tra-arglwyddiaethu ar un o’r prif fylchau drwy’r bryniau.[[cite:pcl-atlas]] "
        "Saif Moel Arthur ychydig dros filltir i’r de-ddwyrain, ac mae’r ddwy gaer o fewn golwg glir i’w gilydd.[[cite:pcl-clwyds,pcl-atlas]] "
        "Mae’r ffin rhwng Sir y Fflint a Sir Ddinbych yn rhedeg ar draws y bryn, felly mae’r gaer mewn tri phlwyf: Ysgeifiog a "
        "Nannerch ar ochr Sir y Fflint a Llandyrnog ar ochr Sir Ddinbych.[[cite:pcl-clwyds]]",
        "Mae’r amgaead yn hir ac afreolaidd, tua 870 llath o’r gogledd-orllewin i’r de-ddwyrain a rhwng 145 a 360 llath ar "
        "draws.[[cite:pcl-coflein]] Mae mesurau ei harwynebedd yn amrywio yn ôl y ffordd y’u cymerir. Rhydd y Comisiwn Brenhinol "
        "tua 47 erw o fewn y rhagfuriau; rhydd Atlas y Bryngaerau tua 52; rhoddodd Willoughby Gardner, yn 1926, ‘tua hanner can "
        "erw’ mewn un amgaead; a gwnaeth Forde-Johnston, gan gyfrif y cloddiau a’r ffosydd hefyd, yr holl waith yn tua 64 "
        "erw.[[cite:pcl-coflein,pcl-atlas,pcl-gardner,pcl-clwyds]] Sut bynnag y’i mesurir, barnai Gardner mai hi oedd bryngaer fwyaf "
        "y gogledd.[[cite:pcl-gardner]]",
        "Gadawodd yr adeiladwyr i’r bryn wneud llawer o’r gwaith. Ar y de-orllewin ac ar ran ddeheuol yr ochr ddwyreiniol mae’r "
        "llethrau’n disgyn yn serth, ac yno roedd un rhagfur a ffos yn ddigon, weithiau â chlawdd isel y tu hwnt i’r ffos. Lle mae’r "
        "llethrau’n fwynach mae’r rhagfuriau’n ddwbl.[[cite:pcl-coflein]] Gwelodd Forde-Johnston fod yr amddiffynfeydd yn yr hanner "
        "deheuol yn dilyn cyfuchliniau’r bryn, ond yn y pen gogleddol eu bod yn troi ar draws pen y grib, ‘gan gofleidio, o drwch "
        "blewyn, bwynt uchaf y bryn’.[[cite:pcl-fieldwork]]",
        "Y pen gogleddol hwnnw, lle mae’r grib yn rhedeg ymlaen yn wastad ac agored, oedd yr ochr wannaf, ac yno mae’r amddiffynfeydd "
        "ddyfnaf: hyd at bedwar clawdd a ffos, o gerrig yn bennaf.[[cite:pcl-coflein,pcl-atlas]] Mae’r pedwerydd clawdd, y pellaf, "
        "wedi’i osod ar wahân gan lain wastad tua ugain troedfedd o led, ac efallai na orffennwyd y ffos y tu hwnt iddo erioed.[[cite:pcl-atlas]] "
        "Yr holl ffordd o gwmpas, y tu mewn i’r rhagfuriau, mae’r ffos chwarel y cloddiwyd eu cerrig a’u pridd ohoni, wedi’i thorri "
        "i’r graig mewn mannau.[[cite:pcl-coflein,pcl-atlas]]",
        "## Y Pyrth",
        "Mae’r pyrth cyntaf yn agor ar y llethrau mwynach ar wyneb y gogledd-ddwyrain ac yn y pen deheuol.[[cite:pcl-coflein]] Gosodwyd "
        "y porth deheuol ymhellach i lawr y bryn nag oedd angen, rhwng cloddiau wedi’u troi i mewn o hyd anghyfartal, fel porth "
        "Castell Cawr uwchben Abergele, ac efallai fod cell warchod ychydig y tu mewn.[[cite:pcl-atlas]] Mae’r porth dwyreiniol, lle "
        "mae’r tir yn disgyn yn serth, wedi’i droi i mewn fel pyrth Moel Arthur a Moel y Gaer uwchben Bodfari, ond â gwaith allanol "
        "ychwanegol ar ei ochr ddeheuol a heb gelloedd gwarchod.[[cite:pcl-atlas]]",
        "Mae o leiaf ddwy fynedfa ar yr ochr ddwyreiniol.[[cite:pcl-coflein]] Yn ystod cloddio Lerpwl cafodd y cyd-gyfarwyddwr "
        "Richard Mason un arall, anhysbys hyd hynny, yn union i’r gorllewin o’r cloddio, ac mae swyddfa’r dirwedd genedlaethol yn "
        "rhestru mynedfa orllewinol bosibl wrth ochr y rhai deheuol a dwyreiniol.[[cite:pcl-powell,pcl-aonb]] Roedd Lewis, yn 1834, "
        "eisoes wedi gosod y brif fynedfa ar y gorllewin.[[cite:pcl-lewis]]",
        "## Tref o Dai Crwn",
        "Nid lloches wag oedd Penycloddiau. Pan losgwyd y grug yn 1962 ac eto yn 2003, dangosodd y llwyfannau gwastad lle safai tai’n "
        "glir, ac yn 2003 fe’u cofnodwyd o’r awyr gan y Comisiwn Brenhinol.[[cite:pcl-coflein,pcl-atlas]] Dilynodd arolwg tir i "
        "Ymddiriedolaeth Archaeolegol Clwyd-Powys yn 2006.[[cite:pcl-coflein]] Cafodd prosiect Grug a Bryngaerau 43 o lwyfannau "
        "posibl yn ei arolwg, a datgelodd ei arolwg geoffisegol, gan Engineering Archaeology Services a gwirfoddolwyr, ragor o dai "
        "crwn ac amgaead posibl.[[cite:pcl-aonb]]",
        "Mae Atlas y Bryngaerau’n cyfrif tua 33 o lwyfannau tai posibl yn y tu mewn agored a 49 arall wedi’u swatio’n agos at y "
        "rhagfuriau, ac erbyn 2015 roedd tîm Lerpwl wedi nodi tua 70 o dai crwn.[[cite:pcl-atlas,pcl-powell]] Mewn pant bach yn y "
        "tu mewn mae pwll ar adegau, a gwelodd Lewis bantiau y tu mewn i’r gaer yn llawn pyllau; gallent fod wedi rhoi dŵr i’r bobl.[[cite:pcl-coflein,pcl-aonb,pcl-lewis]] Mae’r Comisiwn "
        "Brenhinol yn darlunio’r gaer yn ei hanterth: rhagfuriau â chanllawiau pren ar eu pennau, y tu mewn yn llawn tai crwn mawr "
        "â tho gwellt, a man arddangos, defod a seremoni.[[cite:pcl-coflein]]",
        "## Y Garnedd ar y Copa",
        "Yn y pen gogleddol, ar bwynt uchaf y bryn, mae’r rhagfuriau’n lapio o gwmpas twmpath o gerrig.[[cite:pcl-atlas]] Dyma’r "
        "‘twmpath mawr’ a gofnododd Lewis, a bu pwynt triongli’r Arolwg Ordnans ar ei ben ar un adeg.[[cite:pcl-lewis,pcl-cairn]] Mae "
        "Llwybr Clawdd Offa’n rhedeg heibio iddo, a dechreuodd traed cerddwyr ei dreulio. Felly yn 2008 ac ym mis Mai 2009 cloddiodd "
        "Ymddiriedolaeth Archaeolegol Clwyd-Powys iddo i ddysgu beth ydoedd.[[cite:pcl-cairn]]",
        "Profodd y twmpath yn waith dwylo pobl, â phwll mawr yn ei ganol, safle cist gladdu o gerrig o Oes yr Efydd efallai a "
        "ysbeiliwyd ers talwm. Daeth yr Ymddiriedolaeth i’r casgliad mai carnedd gladdu o Oes yr Efydd ydoedd, wedi’i tharfu’n fawr "
        "mewn oesoedd diweddarach gan y pwynt triongli a chan garnedd cerddwyr a bentyrrwyd ar ei phen.[[cite:pcl-cairn]] Ar ôl y "
        "cloddio fe’i hailgododd prosiect Grug a Bryngaerau.[[cite:pcl-cairn,pcl-atlas]] Roedd pwynt uchaf y bryn yn fan claddu cyn "
        "iddo fod yn gaer, a thynnodd adeiladwyr y gaer eu rhagfuriau o’i gwmpas.",
        "## Saith Haf o Gloddio",
        "Cyn 2004 ni wyddid am unrhyw gloddio ym Mhenycloddiau.[[cite:pcl-aonb]] Yn 2012 dechreuodd Prifysgol Lerpwl ysgol faes yno, "
        "dan arweiniad Dr Rachel Pope gyda Richard Mason a Jenn Danis, mewn partneriaeth â Cadw, Cyngor Sir Ddinbych a’r Institute for "
        "Field Research.[[cite:pcl-liverpool]] Dros saith tymor dysgodd 430 o fyfyrwyr eu crefft ar y bryn, rhwng 60 ac 80 bob haf, a "
        "daeth rhai o’r Unol Daleithiau, Canada ac Awstralia.[[cite:pcl-liverpool]]",
        "Tymor prawf oedd y cyntaf, yn 2012. Roedd defaid wedi crafu pantiau yn y rhagfur mewnol, a chofnododd y "
        "tîm y difrod i Cadw a chael bod haenau cynhanesyddol dwfn odano.[[cite:pcl-liverpool]] O hynny ymlaen y prif waith oedd un "
        "ffos hir, agored, tua 118 troedfedd wrth 26, a dorrwyd ar draws yr amddiffynfeydd dwyreiniol o’r pant chwarel y tu mewn, "
        "drwy’r rhagfur mewnol a’r ffos, at y rhagfur allanol.[[cite:pcl-liverpool]] Roedd ail ardal, tua 40 troedfedd wrth 40 troedfedd, yn "
        "cynnwys llwyfan tŷ.[[cite:pcl-liverpool]]",
        "Ychydig o wrthrychau a oroesodd ar y bryn, felly adeiladwyd stori’r gaer o’r haenau eu hunain ac o ddyddiadau "
        "radiocarbon.[[cite:pcl-aonb]] Talwyd am rywfaint o’r dyddio hwnnw gan fore coffi cymunedol yn Llandyrnog.[[cite:pcl-aonb]] "
        "Gosododd Rachel Pope nod y gwaith yn blaen: rhaid deall yr ardal ar ei thelerau ei hun.[[cite:pcl-powell]]",
        "## Mil o Flynyddoedd o Furiau",
        "Mae’r hyn a ddatgelodd y ffos yn un o storïau hiraf unrhyw fryngaer ym Mhrydain. Palis o byst derw oedd yr amgaead cyntaf, a "
        "godwyd yn y ddeuddegfed i’r ddegfed ganrif CC, yn Oes yr Efydd Ddiweddar.[[cite:pcl-liverpool]] Fe’i dilynwyd ar ddechrau i "
        "ganol y nawfed ganrif CC gan ffens o gyll wedi’i blethu.[[cite:pcl-liverpool]] Yna daeth rhagfur isel o bren a cherrig wedi’i "
        "godi fel bocs, tua wyth troedfedd o led a dwy droedfedd o uchder, a losgwyd tua 820 CC.[[cite:pcl-liverpool]]",
        "Yn Oes yr Haearn Gynnar cododd yr adeiladwyr ragfur ag wyneb o glogfeini, a’i graidd cerrig tua wyth troedfedd o led a thair "
        "troedfedd o uchder. Cloddiasant ei ddefnydd o ffos siâp V a dorrwyd i’r graig, dros chwe throedfedd o ddyfnder, a phlannu "
        "gwrych ar hyd ei ben.[[cite:pcl-liverpool]] Tua’r bedwaredd ganrif CC codwyd y rhagfur eto, wyth troedfedd o led a thua chwe "
        "throedfedd o uchder, mewn tri cham cyflym, ac yn ddiweddarach syrthiodd.[[cite:pcl-liverpool]] Tua’r drydedd ganrif CC fe’i "
        "hailgodwyd ar raddfa fawreddog, tua un droedfedd ar bymtheg o led a dros chwe throedfedd o uchder, ag wyneb newydd a chap o "
        "galch, ac adeiladwyd drosto’n ddiweddarach.[[cite:pcl-liverpool]]",
        "Mae manylion eraill yn dod â’r muriau’n fyw. Roedd ymyl y ffos wedi’i chysylltu â llwybr ag ymyl o gerrig ac wyneb caled o "
        "fetlin, a gafwyd yn 2015; yn 2016 gwagiodd y cloddwyr y ffos yn y graig a’i llenwi eto â deugain tunnell o gerrig.[[cite:pcl-liverpool]] Mae swyddfa’r "
        "dirwedd genedlaethol yn disgrifio’r rhagfur dwyreiniol ar un cyfnod fel mur sych tua deg troedfedd o led, â llwybr yn rhedeg "
        "o gwmpas y tu allan iddo a ffos y tu hwnt.[[cite:pcl-aonb]] Cyfarfu cloddwyr 2015 â ‘haenau anhrefnus a thrwchus o gerrig’ "
        "wrth y fynedfa ddwyreiniol, ôl mur a drwsiwyd ac a ailgodwyd dros amser hir.[[cite:pcl-powell]] Amcangyfrifodd un cyfrif y "
        "torrwyd 10,400 o goed i godi’r gaer.[[cite:pcl-powell]]",
        "Erbyn 2020 roedd y dyddiadau radiocarbon wedi didoli’r holl ddilyniant yn saith cyfnod: dau balis o Oes yr Efydd Ddiweddar, "
        "y rhagfur bocs llosg, tri chyfnod o ragfur Oes yr Haearn, a thŷ.[[cite:pcl-liverpool]] Mae’r tîm yn ysgrifennu’r hanes llawn "
        "dan y teitl Penycloddiau and Britain’s First Hillforts.[[cite:pcl-liverpool]]",
        "## Tŷ o’r Ail Ganrif CC",
        "Cloddiwyd llwyfan y tŷ yn llwyr. Arno safai tŷ crwn tua ugain troedfedd ar draws, â muriau o bren, plethwaith neu ddefnydd "
        "organig arall, drws yn wynebu’r de-ddwyrain a llawr o bridd wedi’i guro. Dyddir ei fywyd i’r ail ganrif CC.[[cite:pcl-liverpool]] "
        "Mae’n un o’r llwyfannau lawer sy’n llenwi’r gaer, a’r cyntaf i’w agor.[[cite:pcl-liverpool,pcl-atlas]]",
        "Roedd syndod yn y samplau pridd. Rhidyllwyd deg litr ar hugain o bob haen, ac nid oedd yr un yn dangos ôl tyfu cnydau: ni "
        "chafwyd tystiolaeth o gaeau wedi’u haredig.[[cite:pcl-liverpool]] Dangosent fod coedydd cyll o gwmpas y bryn yn Oes yr Efydd "
        "Ddiweddar yn cael eu rheoli drwy brysgoedio, eu torri’n ôl fel y tyfent eto’n bolion syth o’r math "
        "a ddefnyddir mewn ffens blethwaith.[[cite:pcl-liverpool]] Roedd pobl Penycloddiau’n adnabod eu coedydd a’u bryniau, ac yn eu gweithio dros lawer o "
        "genedlaethau.",
        "## Y Gaer ar y Sgrin a Dan Draed",
        "Yn 2018 dangoswyd y gwaith ym Mhenycloddiau ar y gyfres deledu Digging for Britain, ac yn 2015 dywedodd y cylchgrawn "
        "Americanaidd Archaeology wrth ei ddarllenwyr amdano.[[cite:pcl-liverpool,pcl-powell]] Rhedai cloddio Prifysgol Rhydychen ym "
        "Moel y Gaer, Bodfari, ochr yn ochr ag ef ar y gaer nesaf i’r gogledd.[[cite:pcl-liverpool]]",
        "Heddiw mae Llwybr Clawdd Offa’n rhedeg drwy’r gaer, a chyrhaeddir y bryn o Langwyfan o faes parcio bach tua chwarter milltir "
        "i ffwrdd.[[cite:pcl-aonb]] Mae’r rhagfuriau a’r llwyfannau tai dan laswellt garw a grug, ac mae swyddfa’r dirwedd "
        "genedlaethol yn awgrymu y gallai codi’r gaer, dros sawl cenhedlaeth efallai, fod wedi tynnu cymunedau’r bryniau ynghyd.[[cite:pcl-aonb]]",
        "## Caer Fwyaf y Bryniau",
        "Galwodd Pennant hi’r fwyaf oll, Ffoulkes y fwyaf nodedig yn yr holl gadwyn, a Gardner y fwyaf yn y gogledd.[[cite:pcl-pennant,pcl-ffoulkes,pcl-gardner]] "
        "Mae’r rhaw wedi rhoi dyfnder i’r maint hwnnw. Ar y grib hon gosododd pobl Bryniau Clwyd ffens dderw o gwmpas pen eu bryn yn "
        "Oes yr Efydd Ddiweddar, a thros bron i fil o flynyddoedd fe’i hailgodasant mewn plethwaith, mewn pren a cherrig, ac o’r diwedd "
        "mewn muriau mawr o glogfeini, craig a chalch, â gwrych ar hyd y pen a llwybr palmantog wrth ymyl y ffos.[[cite:pcl-liverpool]] "
        "Y tu mewn safai dwsinau o dai crwn, ac ym mhen y grib garnedd eu hynafiaid o Oes yr Efydd, a gymerasant i mewn o fewn eu "
        "muriau.[[cite:pcl-atlas,pcl-cairn]] Mae Penycloddiau, bryn y cloddiau, ymhlith bryngaerau cyntaf Prydain ac yn un o’r mwyaf "
        "yng Nghymru, gwaith llawer o genedlaethau o’r Brythoniaid a fu’n byw ar hyd Bryniau Clwyd.[[cite:pcl-liverpool,pcl-coflein]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> place-foel-fenlli.html | Moel Fenlli",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
