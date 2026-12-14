"""The Breiddin, Powys: the great hillfort on the volcanic ridge above the meeting of the Severn and the Vyrnwy, dug in
1933-35 and again in 1969-76, and long upheld as the hill of Caradog's last battle against Rome in AD 51. A ten-minute
hillfort page (batch 1 of 14 December 2026, writer "a"). Same format as src/place_long.py; the place id is "breiddin",
so the page is place-breiddin.html.

Sources read 14 Dec 2026 (prefix bdn-): Coflein (RCAHMW) 141162 Breiddin Hillfort, 94037 New Pieces, 306995 the field
system and 32922 Rodney's Pillar, read in the browser on the PC (the cloud is blocked); the Atlas of Hillforts of Britain
and Ireland record WA1276 (Lock and Ralston, 2024); G. Guilbert, 'Historical excavation and survey of hillforts in Wales',
Internet Archaeology 48 (2018), sections 2.3, 2.5 and 2.7; B. H. St J. O'Neil, 'Excavations at Breiddin Hill Camp,
Montgomeryshire, 1933-35', Archaeologia Cambrensis 92 (1937), and his note on the 1933 season in Montgomeryshire
Collections 43, read as page snippets on Welsh Journals (no plain text is offered for those pages); the review of Musson's
report (CBA Research Report 76, 1991) in the Welsh History Review; 'The site of the last battle of Caractacus',
Archaeologia Cambrensis, April 1851; the Powys-land Club report in Montgomeryshire Collections 35; the account of Rodney's
Pillar in Montgomeryshire Collections 47; Tacitus, Annals XII.33-35 (Church and Brodribb, MIT Internet Classics Archive).
House rules (EDITORIAL.md): Caradog a king; the Ordovices and Cornovii are Britons, never Celts; distances in miles;
the hill's place in the Caradog story is told as the antiquaries' case, in their words."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/view/"

CITES["bdn-coflein"] = src(
    "Coflein 141162", "Coflein 141162", "Breiddin Hillfort (NPRN 141162), with New Pieces (94037), the field system (306995) and Rodney’s Pillar (32922)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), October 2006; J. Wiles, 2002",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), Hydref 2006; J. Wiles, 2002",
    "The enclosure is on the summit of an isolated and abrupt north-east to south-west ridge, about 1,150 m long and at most "
    "250 m across, defined by two or three widely spaced stone-revetted ramparts on the south-east with a central entrance, "
    "and elsewhere by precipitous slopes; excavations in 1933-5 and 1969-76 showed occupation from the seventh century BC to "
    "the fourth century AD; the Buckbean Pond on the summit points to seasonal occupation of an extensive rather than "
    "intensive kind; New Pieces, a lesser enclosure about 240-270 m to the south-east, gave Romano-British material of the "
    "late 1st to 4th century, with a field system of ruined stone walls and ‘surprisingly rich’ soil between it and the "
    "hillfort; ‘one of the supposed sites’ of Caratacus’s battle with Ostorius Scapula; partly destroyed by quarrying; "
    "Rodney’s Pillar, a monument of 1781 with an inscription in English and Welsh, crowns the enclosed area.",
    "Mae’r lloc ar gopa crib unig a serth o’r gogledd-ddwyrain i’r de-orllewin, tua 1,150 m o hyd a 250 m ar y mwyaf ar "
    "draws, wedi’i ddiffinio gan ddau neu dri rhagfur ag wyneb carreg ymhell oddi wrth ei gilydd ar y de-ddwyrain gyda "
    "mynedfa yn y canol, ac mewn mannau eraill gan lethrau dibyn; dangosodd cloddiadau 1933-5 a 1969-76 bobl yno o’r seithfed "
    "ganrif CC hyd y bedwaredd ganrif OC; mae Pwll y Ffa ar y copa yn awgrymu byw tymhorol eang yn hytrach na dwys; rhoddodd "
    "New Pieces, lloc llai tua 240-270 m i’r de-ddwyrain, ddeunydd Rhufeinig-Brydeinig o ddiwedd y ganrif 1af hyd y 4edd, gyda "
    "chaeau o waliau cerrig adfeiliedig a phridd ‘rhyfeddol o gyfoethog’ rhyngddo a’r gaer; ‘un o’r safleoedd tybiedig’ i "
    "frwydr Caradog ag Ostorius Scapula; wedi’i dinistrio’n rhannol gan chwarela; mae Colofn Rodney, cofeb o 1781 ag "
    "arysgrif Saesneg a Chymraeg, yn coroni’r lloc.",
    url=_COF + "141162")

CITES["bdn-atlas"] = src(
    "Atlas of Hillforts WA1276", "Atlas Bryngaerau WA1276", "y Breiddin, Montgomeryshire (Atlas of Hillforts of Britain and Ireland, record WA1276)",
    "Gary Lock and Ian Ralston, University of Oxford, 2024", "Gary Lock ac Ian Ralston, Prifysgol Rhydychen, 2024",
    "Large contour hillfort on a volcanic ridge commanding the Severn valley above its confluence with the Vyrnwy, the river "
    "about 1.1 miles away; internal area about 28 ha; altitude 366 m; the strong stone inner bank revetted front and back, a weaker "
    "outer bank, and a further strong outer bank with ditch; a diagonal, overlooked entrance passage on the south-east; forty "
    "radiocarbon dates give construction of the primary rampart after 990-860 BC, refortification 470-340 BC and the end of "
    "the hillfort 190-80 BC; brooches and metalwork of 1000-700 BC; many roundhouses and four-post structures; finds of "
    "metalworking, spinning and weaving, leather and wood working; a wooden sword and bowl from the pond and its cistern; a "
    "later Roman rectangular structure; part destroyed by Criggion Quarry; excavated by O’Neil 1933-5 and Musson 1969-73 "
    "before quarrying.",
    "Bryngaer gyfuchlin fawr ar grib folcanig sy’n rheoli dyffryn Hafren uwchben ei chymer ag Efyrnwy, yr afon tua 1.1 milltir i "
    "ffwrdd; arwynebedd mewnol tua 28 ha; uchder 366 m; y clawdd mewnol cryf o garreg ag wyneb o’i flaen a’i gefn, clawdd "
    "allanol gwannach, a chlawdd allanol cryf arall â ffos; mynedfa letraws dan wyliadwriaeth ar y de-ddwyrain; mae deugain o "
    "ddyddiadau radiocarbon yn rhoi codi’r rhagfur cyntaf ar ôl 990-860 CC, ail-gadarnhau 470-340 CC a diwedd y gaer 190-80 "
    "CC; tlysau a gwaith metel o 1000-700 CC; llawer o dai crwn ac adeiladau pedwar postyn; olion gwaith metel, nyddu a "
    "gwehyddu, gwaith lledr a phren; cleddyf a phowlen bren o’r pwll a’i gronfa; adeilad hirsgwar Rhufeinig diweddarach; "
    "rhan wedi’i dinistrio gan Chwarel Criggion; cloddiwyd gan O’Neil 1933-5 a Musson 1969-73 cyn y chwarela.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1276.html")

CITES["bdn-guilbert"] = src(
    "Internet Archaeology 48, 2018", "Internet Archaeology 48, 2018", "Historical Excavation and Survey of Hillforts in Wales: some critical issues",
    "Graeme Guilbert, Internet Archaeology 48 (2018), sections 2.3, 2.5 and 2.7", "Graeme Guilbert, Internet Archaeology 48 (2018), adrannau 2.3, 2.5 a 2.7",
    "The Breiddin was important ‘for putting radiocarbon-dating to good use in confirmation of its Late Bronze Age origin’; "
    "its rampart cuttings of the 1970s were among the first of sensible width in Wales, opened as true open-area digs; the "
    "areas dug inside the c. 28 ha enclosure were sizeable but selective because of the craggy ground, in the threatened "
    "south-western part; plans of numerous roundhouses and four-post structures were uncovered and a pond gave valuable "
    "environmental evidence, which soon raised questions over the purpose of the hillfort; O’Neil in 1933-5 had emptied part "
    "of an entrance passage; winter digging at the Breiddin taught the lesson later used at Moel y Gaer.",
    "Roedd y Breiddin yn bwysig am ddefnyddio dyddio radiocarbon yn dda i gadarnhau ei tharddiad yn Oes yr Efydd Ddiweddar; "
    "roedd ei thoriadau drwy’r rhagfur yn y 1970au ymhlith y rhai cyntaf o led synhwyrol yng Nghymru, wedi’u hagor fel "
    "cloddiadau ardal agored; roedd y darnau a gloddiwyd y tu mewn i’r lloc tua 28 ha yn sylweddol ond yn ddethol oherwydd y "
    "tir creigiog, yn y rhan dde-orllewinol dan fygythiad; cafwyd cynlluniau llawer o dai crwn ac adeiladau pedwar postyn a "
    "rhoddodd pwll dystiolaeth amgylcheddol werthfawr, a gododd gwestiynau’n fuan am bwrpas y gaer; roedd O’Neil yn 1933-5 "
    "wedi gwagio rhan o dramwyfa mynedfa; dysgodd cloddio yn y gaeaf ar y Breiddin y wers a ddefnyddiwyd wedyn ym Moel y Gaer.",
    url="https://intarch.ac.uk/journal/issue48/3/2-7.html")

CITES["bdn-oneil"] = src(
    "O’Neil, Arch. Camb. 1937", "O’Neil, Arch. Camb. 1937", "Excavations at Breiddin Hill Camp, Montgomeryshire, 1933-35",
    "B. H. St J. O’Neil, Archaeologia Cambrensis 92 (1937); with his note on the 1933 season, Montgomeryshire Collections 43; Welsh Journals, National Library of Wales",
    "B. H. St J. O’Neil, Archaeologia Cambrensis 92 (1937); gyda’i nodyn ar dymor 1933, Montgomeryshire Collections 43; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Trial trenches of 1933, made under the Powysland Club with help from the Cambrian Archaeological Association, cut one "
    "trench across each of the three ramparts defending the eastern part of the hill; the ramparts mainly of stone, revetted "
    "with large stones set at a batter; a layer under the masonry of the main entrance held a fragment of a Late Bronze Age "
    "socketed axe, older than the defences; two periods of the Iron Age before the Roman conquest, then destruction of the "
    "defences, most probably at the conquest; a settlement at New Pieces flourishing in the middle Roman period, from after "
    "about AD 75 until its decline in the fourth century; a final phase in the entrance of the main camp, with dark soil and "
    "potsherds, dated to the decline and end of Roman rule; Roman glass of the fourth century; a hoard of Roman coins found "
    "on the hill some time after 1865.",
    "Ffosydd prawf 1933, dan Glwb Powysland gyda help Cymdeithas Hynafiaethau Cymru, un ffos ar draws pob un o’r tri rhagfur "
    "sy’n amddiffyn rhan ddwyreiniol y bryn; y rhagfuriau o garreg yn bennaf, ag wyneb o feini mawr ar oledd; roedd haen dan "
    "waith maen y brif fynedfa’n cynnwys darn o fwyell soced o Oes yr Efydd Ddiweddar, yn hŷn na’r amddiffynfeydd; dau gyfnod "
    "yn Oes yr Haearn cyn y goresgyniad Rhufeinig, yna dinistrio’r amddiffynfeydd, yn fwyaf tebyg adeg y goresgyniad; "
    "anheddiad yn New Pieces yn ffynnu yng nghanol y cyfnod Rhufeinig, o ar ôl tua 75 OC hyd ei ddirywiad yn y bedwaredd "
    "ganrif; cyfnod olaf ym mynedfa’r brif gaer, â phridd tywyll a darnau crochenwaith, wedi’i ddyddio i ddirywiad a diwedd "
    "rheolaeth Rhufain; gwydr Rhufeinig o’r bedwaredd ganrif; celc o ddarnau arian Rhufeinig a gafwyd ar y bryn rywbryd ar "
    "ôl 1865.",
    url=_WJ + "4718179/4737663/120")

CITES["bdn-whr"] = src(
    "Welsh History Review, 1990s", "Cylchgrawn Hanes Cymru, 1990au", "Review of C. R. Musson with W. J. Britnell and A. G. Smith, The Breiddin Hillfort: a Later Prehistoric Settlement in the Welsh Marches (CBA, 1991)",
    "Welsh History Review; Welsh Journals, National Library of Wales", "Cylchgrawn Hanes Cymru; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The excavations at the Breiddin hillfort near Welshpool took place between 1969 and 1976; the report runs to 223 pages; "
    "the defences erected some time after 270±90 BC are well presented, as is the discussion of the roundhouses and the "
    "four- and six-post buildings; the wooden finds from the artificial cistern cut into the silts of Buckbean Pond form a "
    "useful group dating to about 300 BC; the excavators called themselves ‘dirt archaeologists’.",
    "Cynhaliwyd y cloddiadau ar fryngaer y Breiddin ger y Trallwng rhwng 1969 a 1976; mae’r adroddiad yn 223 tudalen; "
    "cyflwynir yn dda yr amddiffynfeydd a godwyd rywbryd ar ôl 270±90 CC, a’r drafodaeth ar y tai crwn a’r adeiladau pedwar "
    "a chwe phostyn; mae’r darganfyddiadau pren o’r gronfa artiffisial a dorrwyd i silt Pwll y Ffa yn grŵp defnyddiol o tua "
    "300 CC; galwodd y cloddwyr eu hunain yn ‘archaeolegwyr y pridd’.",
    url=_WJ + "1073091/1081601/418")

CITES["bdn-1851"] = src(
    "Arch. Camb. 1851", "Arch. Camb. 1851", "The site of the last battle of Caractacus",
    "Archaeologia Cambrensis, New Series no. VI, April 1851; Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis, Cyfres Newydd rhif VI, Ebrill 1851; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The writer traced the stone rampart of the Breidden on the ground, where it joins the natural barrier of the rock; "
    "argued that the river of Tacitus ‘seems rather to have been the Severn’, and that the Breidden lies within the land of "
    "the Ordovices, far north of the Teme and on the western side of the Severn; noted a ford a mile south-west of the hill "
    "at a farm called the Old Mills; and set out ‘the claim then of the Breidden to be the scene of Caractacus’ last "
    "struggle, founded on the merits of its antiquities’ and on its geographical position.",
    "Olrheiniodd yr awdur ragfur carreg y Breiddin ar y tir, lle mae’n cwrdd â mur naturiol y graig; dadleuodd fod afon "
    "Tacitus yn ‘hytrach yn Hafren’, a bod y Breiddin yng ngwlad yr Ordofigiaid, ymhell i’r gogledd o Deme ac ar ochr "
    "orllewinol Hafren; nododd ryd filltir i’r de-orllewin o’r bryn wrth fferm o’r enw’r Old Mills; a gosododd allan ‘hawl y "
    "Breiddin i fod yn fan brwydr olaf Caradog’, ar sail ei hynafiaethau a’i lle ar y map.",
    url=_WJ + "2919943/2990469/33")

CITES["bdn-powysland"] = src(
    "Montgomeryshire Collections 35", "Montgomeryshire Collections 35", "The Powys-land Club: report of the annual meeting",
    "Montgomeryshire Collections 35; Welsh Journals, National Library of Wales", "Montgomeryshire Collections 35; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The leaders of the club had ‘from 1851 chiefly upheld the Breiddin as the site’, both because it ‘answered the "
    "description of Tacitus’ and because of the course of the war: Ostorius drove the Silures into the country of the "
    "Ordovices, which Caractacus entered from the south to make his last stand; they answered Major Heber-Percy, who had "
    "‘thrown cold water’ on the claim; the pillar on the Breiddin was raised by the squires of Montgomeryshire, said the "
    "speaker, in memory of the bringing of Montgomeryshire oak into the navy, unknown there before 1720.",
    "Roedd arweinwyr y clwb ‘o 1851 ymlaen wedi cynnal y Breiddin fel y safle’, am ei bod yn ‘ateb disgrifiad Tacitus’ ac "
    "oherwydd hynt y rhyfel: gyrrodd Ostorius y Silwriaid i wlad yr Ordofigiaid, ac aeth Caradog i mewn iddi o’r de i wneud "
    "ei safiad olaf; atebasant yr Uwchgapten Heber-Percy, a oedd wedi ‘taflu dŵr oer’ ar yr hawl; codwyd y golofn ar y "
    "Breiddin gan sgweieriaid Maldwyn, meddai’r siaradwr, er cof am ddod â derw Maldwyn i’r llynges, nad oedd yn hysbys yno "
    "cyn 1720.",
    url=_WJ + "1238716/1239777/21")

CITES["bdn-rodney"] = src(
    "Montgomeryshire Collections 47", "Montgomeryshire Collections 47", "The Powysland Museum: an account of recent progress (Rodney’s Pillar)",
    "Montgomeryshire Collections 47, quoting the Gentleman’s Magazine of December 1803; Welsh Journals, National Library of Wales",
    "Montgomeryshire Collections 47, yn dyfynnu’r Gentleman’s Magazine, Rhagfyr 1803; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The pillar on the Breidden was erected by the gentlemen of Montgomeryshire in 1781, with a commemoration jubilee on "
    "10 August 1782; it was about 54 feet high; on the west side, facing Wales, the inscription ‘in the ancient language of "
    "the country’ reads COLOFN RODNEY, with Welsh words on the pedestal, translated ‘The highest pillars will fall, the "
    "strongest towers will decay; but the fame of Sir George Brydges Rodney shall increase continually’; a medal recalls "
    "3 February 1781, when Rodney took St Eustatius; about 1846 the pillar was badly damaged by lightning and repaired in 1847.",
    "Codwyd y golofn ar y Breiddin gan fonheddwyr Maldwyn yn 1781, gyda dathliad jiwbilî ar 10 Awst 1782; roedd tua 54 "
    "troedfedd o uchder; ar yr ochr orllewinol, yn wynebu Cymru, mae’r arysgrif ‘yn hen iaith y wlad’ yn darllen COLOFN "
    "RODNEY, gyda geiriau Cymraeg ar y bôn, ‘Y colofnau uchaf a syrthiant a’r tyrrau cadarnaf a ammharant’; mae medal yn cofio 3 "
    "Chwefror 1781, pan gipiodd Rodney St Eustatius; tua 1846 difrodwyd y golofn yn ddrwg gan fellten a’i hatgyweirio yn 1847.",
    url=_WJ + "1238716/1243447/104")

CITES["bdn-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapters 33-36",
    "Tacitus, about AD 116; translated by A. J. Church and W. J. Brodribb; Internet Classics Archive, MIT",
    "Tacitus, tua 116 OC; cyfieithiad Saesneg A. J. Church a W. J. Brodribb; Internet Classics Archive, MIT",
    "Caractacus ‘shifted the war by a stratagem into the territory of the Ordovices’; he chose a place where ‘advance and "
    "retreat alike would be difficult for our men and comparatively easy for his own’, and ‘on some lofty hills, wherever "
    "their sides could be approached by a gentle slope, he piled up stones to serve as a rampart’, with ‘a river too of "
    "varying depth’ in front; he called that day ‘the beginning of the recovery of their freedom, or of everlasting "
    "bondage’; the Romans crossed the river, broke the ‘rude, ill-compacted fence of stones’ under the testudo, and the "
    "Britons ‘retired to the heights’; his wife and daughter were taken; his fame ‘was actually celebrated in Italy’.",
    "Symudodd Caradog ‘y rhyfel drwy ystryw i wlad yr Ordofigiaid’; dewisodd fan lle byddai mynd ymlaen a chilio’n anodd i’r "
    "Rhufeiniaid ac yn hawdd i’w wŷr ei hun, ac ‘ar fryniau uchel, lle bynnag y gellid dringo’u hochrau ar oledd esmwyth, "
    "pentyrrodd gerrig yn rhagfur’, gydag afon o ddyfnder amrywiol o’i flaen; galwodd y diwrnod hwnnw’n ddechrau adennill eu "
    "rhyddid neu’n gaethiwed tragwyddol; croesodd y Rhufeiniaid yr afon, torri’r mur cerrig garw dan y testudo, a chiliodd y "
    "Brythoniaid i’r copaon; daliwyd ei wraig a’i ferch; dathlwyd ei glod hyd yn oed yn yr Eidal.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")


LONG["breiddin"] = dict(
    en=[
        "The Breiddin is the boldest hill on the border of Powys. It rises sheer out of the flat meadows of the Severn north-east "
        "of Welshpool, a ridge of old volcanic rock with cliffs on its western side, and on its summit lies one of the great "
        "hillforts of Wales: about 69 acres inside walls of stone, held by the Britons for close on a thousand years.[[cite:bdn-coflein,bdn-atlas]] "
        "It is the hill that the antiquaries of Montgomeryshire put forward, from 1851 onwards, as the place where King Caradog "
        "made his last stand against Rome. It is also one of the best-dug hillforts in Wales. This page tells both stories.",
        "|| Where | The summit of Breiddin Hill, above the meeting of the Severn and the Vyrnwy, in the community of Bausley with Criggion, Powys[[cite:bdn-atlas]]",
        "|| Size | About 69 acres, on a ridge some 1,260 yards long and up to 270 yards across, at about 1,200 feet[[cite:bdn-coflein,bdn-atlas]]",
        "|| Defences | Two or three stone-faced ramparts on the south-east, with cliffs and steep slopes elsewhere[[cite:bdn-coflein]]",
        "|| Dug | 1933-35 by B. H. St J. O’Neil; 1969-76 by C. R. Musson, before quarrying[[cite:bdn-oneil,bdn-whr]]",
        "|| In use | From about the ninth century BC to the fourth century AD[[cite:bdn-atlas,bdn-coflein]]",
        "|| Tradition | Upheld since 1851 as the hill of Caradog’s last battle, AD 51[[cite:bdn-1851,bdn-powysland]]",
        "## Where Is the Breiddin?",
        "Three hills stand together here at the edge of the Shropshire plain: the Breiddin itself, Moel y Golfa to the south-west "
        "and Middletown Hill beyond it. The Breiddin stands nearest the rivers. Its slopes fall almost straight down on the "
        "north and west, very steeply on the south, and only on the east is there a gentler way up. Below it, about a mile away, "
        "the Severn winds across its flood plain and takes in the Vyrnwy, which comes down from the hills of Montgomeryshire.[[cite:bdn-atlas]] "
        "Anyone who held the summit could see the whole of that meeting of waters and every road along them.",
        "It is easy to see why the Britons chose it. The cliffs did half the work of defence for them. They had only to build "
        "walls where the ground allowed an enemy to climb, and that was on the south-east, the side that faces the col towards "
        "the lower hill called New Pieces.[[cite:bdn-coflein]] Today a stone column, Rodney’s Pillar, stands on the highest point, "
        "and the great quarry at Criggion has cut away part of the hill on the north.[[cite:bdn-coflein,bdn-atlas]]",
        "## Walls of Stone",
        "The defences of the Breiddin are walls rather than earth banks. On the south-east side there are two or three ramparts, "
        "set well apart, with one entrance in the middle.[[cite:bdn-coflein]] The inner rampart is the strongest. It was built of "
        "stone and faced with a wall both in front and behind, so that it stood like a broad wall with a filling of rubble. "
        "Beyond it lies a weaker bank, and further out again another strong bank with a ditch and the traces of a bank outside "
        "that.[[cite:bdn-atlas]] The way in does not run straight through. It turns at a slant through the ramparts, so that "
        "anyone coming in walked along a passage watched from the walls above.[[cite:bdn-atlas]]",
        "When O’Neil cut his first trenches across the three ramparts in 1933, he found them made mainly of stone, faced with "
        "large blocks set in the soil at a steep lean.[[cite:bdn-oneil]] Below the third rampart, at the col towards New Pieces, "
        "there was also a ditch, the only one on the hill. Everywhere else the builders had no need to dig: they took the "
        "stone they needed from the hill itself.[[cite:bdn-oneil]]",
        "## Who Built the Breiddin?",
        "For a long time the fort was thought to be a work of the last centuries before Rome. The digs of 1969 to 1976 changed "
        "that. They showed that the first rampart on the hill was built at the end of the Bronze Age, and the radiocarbon "
        "dates proved it.[[cite:bdn-guilbert]] Forty dates in all have now been measured from the Breiddin. They put the "
        "building of the first rampart after about 990 to 860 BC, a great rebuilding between about 470 and 340 BC, and the end "
        "of the Iron Age fort between about 190 and 80 BC.[[cite:bdn-atlas]] Brooches and metalwork of 1000 to 700 BC were found "
        "with the earliest work.[[cite:bdn-atlas]]",
        "The first rampart was framed with timber.[[cite:bdn-atlas]] This makes the Breiddin one of the oldest hillforts in "
        "Wales. When the historian Graeme Guilbert looked back over a century of digging on the hillforts of Wales, he picked "
        "out the Breiddin as the site that used radiocarbon dating well to confirm a Late Bronze Age beginning, and noted that "
        "elsewhere in southern Britain such an early date is still rare.[[cite:bdn-guilbert]] O’Neil had seen a sign of it "
        "already in the 1930s: under the stones of the main gateway he found a piece of a Late Bronze Age socketed axe, lying "
        "in a layer older than the walls.[[cite:bdn-oneil]]",
        "So the people who first walled the Breiddin were the Britons of the Bronze Age, the forefathers of the Cymry, nearly "
        "three thousand years ago. Their work was not finished in one season. The walls were rebuilt and made larger in the "
        "Iron Age, and the review of the final report gives the date of the later defences as some time after 270 BC, give or "
        "take ninety years.[[cite:bdn-whr]]",
        "## Life on the Hill",
        "Inside the walls the digs of the 1970s found the plans of many round houses, the homes of the people who lived here, "
        "and many small square buildings standing on four or six posts.[[cite:bdn-guilbert,bdn-whr]] Buildings of this kind are "
        "usually read as granaries, raised off the ground to keep the grain dry and safe from mice. The finds show a working "
        "community: there was metalworking on the hill, spinning and weaving, and the working of leather and wood.[[cite:bdn-atlas]]",
        "The summit holds a small pool called the Buckbean Pond, and it was one of the treasures of the dig. The people of the "
        "fort had cut a cistern into its silts to hold water, and in the wet mud wood survived that would have rotted anywhere "
        "else.[[cite:bdn-whr]] Out of it came a group of wooden things from about 300 BC, among them a wooden sword and a bowl.[[cite:bdn-atlas,bdn-whr]] "
        "Very little wood survives from the Iron Age in Wales, so these simple objects from the Breiddin are rare and precious.",
        "The pond also kept seeds and pollen from the time of the fort. In 2001 a team of scholars looked at that evidence "
        "again, and asked how many people really lived on the hill all year round. Their answer was that the fort was used "
        "widely but not densely, perhaps more in some seasons than others.[[cite:bdn-coflein,bdn-guilbert]] That fits the hill. "
        "Much of the 69 acres is bare rock and crag, and the houses stood where the ground allowed. The Breiddin may have been "
        "a great meeting place for the people of the Severn valley as well as a home, a place where they gathered, stored their "
        "grain and kept watch together.",
        "Not all of the hill could be dug. The work of 1969 to 1976 was rescue archaeology, done because the quarry was coming, "
        "and it was carried out in the south-western part of the fort, the part under threat.[[cite:bdn-guilbert]] The "
        "excavators dug through the winters as well as the summers, and they learned that the faint marks of timber buildings "
        "show best in the low light and damp ground of winter. That lesson was taken to the next great dig in north-east Wales, "
        "at Moel y Gaer, Rhosesmor.[[cite:bdn-guilbert]]",
        "## Caradog’s Last Battle",
        "In AD 51 King Caradog, the Caratacus of the Romans, fought his last battle against the army of Rome. The Roman "
        "historian Tacitus tells the story. Caradog, he says, ‘shifted the war by a stratagem into the territory of the "
        "Ordovices’, the Britons of mid and north Wales, and there chose a place where ‘advance and retreat alike would be "
        "difficult for our men and comparatively easy for his own’.[[cite:bdn-tacitus]] ‘On some lofty hills, wherever their "
        "sides could be approached by a gentle slope, he piled up stones to serve as a rampart’, and in front of his lines "
        "there was ‘a river too of varying depth’.[[cite:bdn-tacitus]]",
        "Caradog went from rank to rank, says Tacitus, and told his warriors that this day would be ‘the beginning of the "
        "recovery of their freedom, or of everlasting bondage’.[[cite:bdn-tacitus]] The Romans crossed the river. While the "
        "fight was one of spears and stones, the wounds fell mostly on the legions, but when they locked their shields over "
        "their heads they tore down the wall of stones, and the Britons drew back to the heights. Caradog’s wife and daughter "
        "were taken, and he himself was later handed to Rome. Even so, Tacitus admits, his fame ‘was actually celebrated in "
        "Italy’.[[cite:bdn-tacitus]]",
        "Tacitus never named the hill. Ever since, people have looked for it along the border, and the Breiddin is one of the "
        "strongest of the places named.[[cite:bdn-coflein]] Its case was set out in Archaeologia Cambrensis in April 1851. "
        "The writer walked the hill and traced its rampart of piled stones, which runs along the slopes until it meets the "
        "natural wall of the rock. He argued that the river of Tacitus was more likely the Severn than any other, that the "
        "Breiddin stood in the land of the Ordovices, on the western side of the Severn, and he pointed to a ford a mile to "
        "the south-west, at a farm called the Old Mills, where an army could have crossed.[[cite:bdn-1851]]",
        "The men of the Powysland Club took up the claim. Their leaders, it was said at one of their meetings, had ‘from 1851 "
        "chiefly upheld the Breiddin as the site’, because it ‘answered the description of Tacitus’ and because of the course "
        "of the war, as Caradog came up from the south into the land of the Ordovices to make his stand.[[cite:bdn-powysland]] "
        "They defended it when others argued for hills further south in Shropshire. The Royal Commission still lists the "
        "Breiddin as one of the sites of the battle.[[cite:bdn-coflein]]",
        "## What the Spade Says about Rome",
        "The digs cannot prove that the battle was fought here, because a battle leaves little in the ground. But they do "
        "show something important about the coming of Rome to the Breiddin. O’Neil found that his Iron Age fort had two "
        "periods of building before the conquest, and that after them the defences were destroyed, most probably, he judged, "
        "at the time of the Roman conquest itself.[[cite:bdn-oneil]] In his view the walls of the main camp were pulled down at "
        "the order of Rome, which would not let the Britons keep a fortress like this in working order.[[cite:bdn-oneil]]",
        "The people did not leave. On the lower hill of New Pieces, just to the south-east, O’Neil found a smaller settlement "
        "that flourished in the middle Roman period, from some time after about AD 75 until the fourth century.[[cite:bdn-oneil,bdn-coflein]] "
        "Between it and the main fort lie the walls of old fields, covering an area some 600 yards long, with soil that is still "
        "surprisingly rich.[[cite:bdn-coflein]] A later Roman building stood inside the old fort, and a hoard of Roman coins was "
        "found on the hill some time after 1865.[[cite:bdn-atlas,bdn-oneil]]",
        "At the very end, O’Neil found a last chapter in the gateway of the main camp. Above the rubble of the pulled-down "
        "rampart lay a thick layer of dark soil, with pottery made after good Roman wares stopped coming, and glass of the "
        "fourth century.[[cite:bdn-oneil]] As Roman rule faded, the people of the Breiddin came back up to the old fort of "
        "their forefathers. The hill had been theirs from the Bronze Age, and it was theirs again when Rome was gone.",
        "## Rodney’s Pillar",
        "The column on the summit is far younger than the fort. It was raised by the gentlemen of Montgomeryshire in 1781, "
        "and on 10 August 1782 a great gathering was held on the hill to celebrate it.[[cite:bdn-rodney]] It honours Admiral "
        "Sir George Brydges Rodney, whose fleet took the island of St Eustatius on 3 February 1781 and won his famous victory "
        "in the West Indies the next year.[[cite:bdn-rodney]] One speaker of the Powysland Club gave another reason too: that "
        "the pillar recalled the oak of Montgomeryshire, which had gone to build the ships of the navy since about 1720.[[cite:bdn-powysland]]",
        "The pillar stood about 54 feet high. On its west side, the side that faces Wales, its builders cut the inscription in "
        "Cymraeg, in large letters: COLOFN RODNEY. Beneath it on the base are Welsh words: ‘Y colofnau uchaf a syrthiant "
        "a’r tyrrau cadarnaf a ammharant’, the highest pillars will fall and the strongest towers decay, but the good name "
        "of Rodney will grow for ever.[[cite:bdn-rodney]] Lightning struck it badly about 1846, and it was repaired the next "
        "year, and again many times since.[[cite:bdn-rodney]] The Royal Commission notes that its stone ball was once gilded.[[cite:bdn-coflein]]",
        "## The Breiddin Today",
        "The quarry at Criggion has taken away part of the hill, and that is why the great digs of the 1970s were made in "
        "time to save its story.[[cite:bdn-atlas,bdn-guilbert]] What remains is still a scheduled monument, and the walls on the "
        "south-east side, the slanting gateway and the summit with its pillar can all be traced by the paths that climb the "
        "hill. From the top the view runs across the Severn plain to the Wrekin and back into the hills of Powys.",
        "The Breiddin is a place where three stories meet. It is one of the first hillforts of Wales, walled by the Britons "
        "nearly three thousand years ago and dated by the spade beyond doubt. It is the hill that the people of Montgomeryshire "
        "have named, for more than a century and a half, as the place where Caradog called his people to fight for their "
        "freedom. And it is a hill the Britons came back to when Rome had gone. Whichever hill Caradog stood on, the Britons "
        "of the Breiddin had built walls of stone like the ones Tacitus described long before the legions came, and they "
        "were still here when the legions left.",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> person-caratacus.html | Caradog (Caratacus), king of the Britons",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> story-hillforts.html | The hillforts of Wales",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: the planned hillfort",
        "-> place-llanymynech-hill.html | Llanymynech Hill: the copper fort on the border",
        "-> place-montgomery-castle.html | Montgomery Castle",
    ],
    cy=[
        "Y Breiddin yw bryn mwyaf beiddgar ffin Powys. Mae’n codi’n syth o ddolydd gwastad Hafren i’r gogledd-ddwyrain o’r "
        "Trallwng, crib o hen graig folcanig â chlogwyni ar ei hochr orllewinol, ac ar ei chopa mae un o fryngaerau mawr "
        "Cymru: tua 69 erw y tu mewn i furiau cerrig, a ddaliwyd gan y Brythoniaid am bron i fil o flynyddoedd.[[cite:bdn-coflein,bdn-atlas]] "
        "Dyma’r bryn a gynigiodd hynafiaethwyr Maldwyn, o 1851 ymlaen, fel y man lle gwnaeth y Brenin Caradog ei safiad olaf yn "
        "erbyn Rhufain. Mae hefyd yn un o’r bryngaerau a gloddiwyd orau yng Nghymru. Mae’r dudalen hon yn adrodd y ddwy stori.",
        "|| Ble | Copa Bryn y Breiddin, uwchben cymer Hafren ac Efyrnwy, yng nghymuned Bausley gyda Chrugion, Powys[[cite:bdn-atlas]]",
        "|| Maint | Tua 69 erw, ar grib tua 1,260 llathen o hyd a hyd at 270 llathen ar draws, tua 1,200 troedfedd uwch y môr[[cite:bdn-coflein,bdn-atlas]]",
        "|| Amddiffynfeydd | Dau neu dri rhagfur ag wyneb carreg ar y de-ddwyrain, a chlogwyni a llethrau serth ym mhob man arall[[cite:bdn-coflein]]",
        "|| Cloddio | 1933-35 gan B. H. St J. O’Neil; 1969-76 gan C. R. Musson, cyn y chwarela[[cite:bdn-oneil,bdn-whr]]",
        "|| Mewn defnydd | O tua’r nawfed ganrif CC hyd y bedwaredd ganrif OC[[cite:bdn-atlas,bdn-coflein]]",
        "|| Traddodiad | Ers 1851 fe’i cynhelir fel bryn brwydr olaf Caradog, 51 OC[[cite:bdn-1851,bdn-powysland]]",
        "## Ble Mae’r Breiddin?",
        "Mae tri bryn yn sefyll gyda’i gilydd yma ar ymyl gwastadedd Swydd Amwythig: y Breiddin ei hun, Moel y Golfa i’r "
        "de-orllewin a Bryn Middletown y tu hwnt iddo. Y Breiddin sydd agosaf at yr afonydd. Mae ei llethrau’n disgyn bron yn "
        "syth ar y gogledd a’r gorllewin, yn serth iawn ar y de, a dim ond ar y dwyrain y mae ffordd haws i fyny. Islaw iddi, "
        "tua milltir i ffwrdd, mae Hafren yn ymdroelli ar draws ei gorlifdir ac yn derbyn Efyrnwy, sy’n dod i lawr o fryniau "
        "Maldwyn.[[cite:bdn-atlas]] Gallai pwy bynnag a ddaliai’r copa weld y cymer dyfroedd cyfan a phob ffordd ar eu hyd.",
        "Mae’n hawdd gweld pam y’i dewisodd y Brythoniaid. Gwnâi’r clogwyni hanner gwaith yr amddiffyn drostynt. Nid oedd "
        "ond angen codi muriau lle gadawai’r tir i elyn ddringo, a hynny ar y de-ddwyrain, yr ochr sy’n wynebu’r bwlch tua’r "
        "bryn is o’r enw New Pieces.[[cite:bdn-coflein]] Heddiw mae colofn garreg, Colofn Rodney, yn sefyll ar y man uchaf, ac "
        "mae’r chwarel fawr yng Nghrugion wedi torri ymaith ran o’r bryn ar y gogledd.[[cite:bdn-coflein,bdn-atlas]]",
        "## Muriau o Garreg",
        "Muriau yn hytrach na chloddiau pridd yw amddiffynfeydd y Breiddin. Ar yr ochr dde-ddwyreiniol mae dau neu dri "
        "rhagfur, ymhell oddi wrth ei gilydd, ag un fynedfa yn y canol.[[cite:bdn-coflein]] Y rhagfur mewnol yw’r cryfaf. "
        "Fe’i codwyd o garreg a’i wynebu â mur o’i flaen ac o’i ôl, fel ei fod yn sefyll fel mur llydan â llenwad o rwbel. Y tu "
        "hwnt iddo mae clawdd gwannach, ac ymhellach eto glawdd cryf arall â ffos ac olion clawdd y tu allan i hwnnw.[[cite:bdn-atlas]] "
        "Nid yw’r ffordd i mewn yn rhedeg yn syth drwodd. Mae’n troi ar osgo drwy’r rhagfuriau, fel bod pwy bynnag a ddôi i "
        "mewn yn cerdded ar hyd tramwyfa dan lygad y muriau uwchben.[[cite:bdn-atlas]]",
        "Pan dorrodd O’Neil ei ffosydd cyntaf ar draws y tri rhagfur yn 1933, cafodd eu bod wedi’u gwneud o garreg yn bennaf, "
        "ag wyneb o flociau mawr wedi’u gosod yn y pridd ar oledd serth.[[cite:bdn-oneil]] Islaw’r trydydd rhagfur, wrth y "
        "bwlch tua New Pieces, roedd ffos hefyd, yr unig un ar y bryn. Ym mhob man arall nid oedd angen i’r adeiladwyr gloddio: "
        "cymerasant y garreg yr oedd ei hangen arnynt o’r bryn ei hun.[[cite:bdn-oneil]]",
        "## Pwy a Gododd y Breiddin?",
        "Am amser hir credid mai gwaith y canrifoedd olaf cyn Rhufain oedd y gaer. Newidiodd cloddiadau 1969 i 1976 hynny. "
        "Dangosasant fod y rhagfur cyntaf ar y bryn wedi’i godi ar ddiwedd Oes yr Efydd, a phrofodd y dyddiadau radiocarbon "
        "hynny.[[cite:bdn-guilbert]] Mae deugain o ddyddiadau i gyd wedi’u mesur o’r Breiddin erbyn hyn. Maent yn rhoi codi’r "
        "rhagfur cyntaf ar ôl tua 990 i 860 CC, ailadeiladu mawr rhwng tua 470 a 340 CC, a diwedd caer Oes yr Haearn rhwng tua "
        "190 ac 80 CC.[[cite:bdn-atlas]] Cafwyd tlysau a gwaith metel o 1000 i 700 CC gyda’r gwaith cynharaf.[[cite:bdn-atlas]]",
        "Roedd fframwaith o bren i’r rhagfur cyntaf.[[cite:bdn-atlas]] Mae hyn yn gwneud y Breiddin yn un o fryngaerau hynaf "
        "Cymru. Pan edrychodd yr hanesydd Graeme Guilbert yn ôl dros ganrif o gloddio ar fryngaerau Cymru, dewisodd y Breiddin "
        "fel y safle a ddefnyddiodd ddyddio radiocarbon yn dda i gadarnhau dechrau yn Oes yr Efydd Ddiweddar, gan nodi bod "
        "dyddiad mor gynnar yn dal yn brin mewn rhannau eraill o dde Prydain.[[cite:bdn-guilbert]] Roedd O’Neil wedi gweld arwydd "
        "ohono eisoes yn y 1930au: dan gerrig y brif borth cafodd ddarn o fwyell soced o Oes yr Efydd Ddiweddar, mewn haen a oedd "
        "yn hŷn na’r muriau.[[cite:bdn-oneil]]",
        "Felly Brythoniaid Oes yr Efydd, hynafiaid y Cymry, oedd y bobl a gododd furiau cyntaf y Breiddin, bron i dair mil o "
        "flynyddoedd yn ôl. Ni orffennwyd eu gwaith mewn un tymor. Ailgodwyd y muriau a’u gwneud yn fwy yn Oes yr Haearn, ac mae "
        "adolygiad yr adroddiad terfynol yn rhoi dyddiad yr amddiffynfeydd diweddarach rywbryd ar ôl 270 CC, naw deg mlynedd y "
        "naill ffordd neu’r llall.[[cite:bdn-whr]]",
        "## Bywyd ar y Bryn",
        "Y tu mewn i’r muriau cafodd cloddiadau’r 1970au gynlluniau llawer o dai crwn, cartrefi’r bobl a fu’n byw yma, a llawer "
        "o adeiladau bach sgwâr yn sefyll ar bedwar neu chwe phostyn.[[cite:bdn-guilbert,bdn-whr]] Fel arfer darllenir adeiladau "
        "o’r math hwn fel ysguboriau, wedi’u codi oddi ar y llawr i gadw’r grawn yn sych ac yn ddiogel rhag llygod. Mae’r "
        "darganfyddiadau’n dangos cymuned brysur: roedd gwaith metel ar y bryn, nyddu a gwehyddu, a gwaith lledr a phren.[[cite:bdn-atlas]]",
        "Mae pwll bach ar y copa o’r enw Pwll y Ffa (Buckbean Pond), ac roedd yn un o drysorau’r cloddio. Roedd pobl y gaer wedi "
        "torri cronfa i’w silt i ddal dŵr, ac yn y llaid gwlyb goroesodd pren a fyddai wedi pydru ym mhob man arall.[[cite:bdn-whr]] "
        "Daeth ohono grŵp o bethau pren o tua 300 CC, yn eu plith gleddyf pren a phowlen.[[cite:bdn-atlas,bdn-whr]] Ychydig iawn "
        "o bren sydd wedi goroesi o Oes yr Haearn yng Nghymru, felly mae’r pethau syml hyn o’r Breiddin yn brin ac yn werthfawr.",
        "Cadwodd y pwll hefyd hadau a phaill o gyfnod y gaer. Yn 2001 edrychodd tîm o ysgolheigion ar y dystiolaeth honno eto, "
        "a gofyn faint o bobl a oedd yn byw ar y bryn drwy’r flwyddyn mewn gwirionedd. Eu hateb oedd bod y gaer yn cael ei "
        "defnyddio’n eang ond nid yn ddwys, efallai’n fwy mewn rhai tymhorau nag eraill.[[cite:bdn-coflein,bdn-guilbert]] Mae "
        "hynny’n gweddu i’r bryn. Craig noeth a chlogwyn yw llawer o’r 69 erw, a safai’r tai lle caniatâi’r tir. Efallai fod y "
        "Breiddin yn fan cyfarfod mawr i bobl dyffryn Hafren yn ogystal â chartref, yn fan lle’r ymgasglent, lle cadwent eu grawn "
        "a lle gwylient gyda’i gilydd.",
        "Nid oedd modd cloddio’r bryn i gyd. Archaeoleg achub oedd gwaith 1969 i 1976, a wnaed am fod y chwarel yn dod, ac fe’i "
        "cyflawnwyd yn rhan dde-orllewinol y gaer, y rhan dan fygythiad.[[cite:bdn-guilbert]] Cloddiodd y tîm drwy’r gaeafau yn "
        "ogystal â’r hafau, a dysgu bod olion gwan adeiladau pren yn dangos orau yng ngolau isel a thir llaith y gaeaf. Aed â’r "
        "wers honno i’r cloddiad mawr nesaf yng ngogledd-ddwyrain Cymru, ym Moel y Gaer, Rhosesmor.[[cite:bdn-guilbert]]",
        "## Brwydr Olaf Caradog",
        "Yn 51 OC ymladdodd y Brenin Caradog, Caratacus y Rhufeiniaid, ei frwydr olaf yn erbyn byddin Rhufain. Yr hanesydd "
        "Rhufeinig Tacitus sy’n adrodd y stori. Symudodd Caradog, meddai, ‘y rhyfel drwy ystryw i wlad yr Ordofigiaid’, "
        "Brythoniaid canolbarth a gogledd Cymru, a dewis yno fan lle byddai mynd ymlaen a chilio’n anodd i’r Rhufeiniaid ac yn "
        "hawdd i’w wŷr ei hun.[[cite:bdn-tacitus]] ‘Ar fryniau uchel, lle bynnag y gellid dringo’u hochrau ar oledd esmwyth, "
        "pentyrrodd gerrig yn rhagfur’, ac o flaen ei linellau roedd ‘afon hefyd o ddyfnder amrywiol’.[[cite:bdn-tacitus]]",
        "Aeth Caradog o reng i reng, medd Tacitus, a dweud wrth ei ryfelwyr y byddai’r diwrnod hwn yn ‘ddechrau adennill eu "
        "rhyddid, neu’n gaethiwed tragwyddol’.[[cite:bdn-tacitus]] Croesodd y Rhufeiniaid yr afon. Tra oedd yr ymladd yn "
        "frwydr gwaywffyn a cherrig, ar y llengoedd y syrthiodd y clwyfau’n bennaf, ond pan gloesant eu tarianau dros eu pennau "
        "fe rwygasant y mur cerrig i lawr, a chiliodd y Brythoniaid i’r copaon. Daliwyd gwraig a merch Caradog, ac fe’i "
        "trosglwyddwyd yntau i Rufain yn nes ymlaen. Er hynny, cyfaddefa Tacitus, ‘dathlwyd ei glod hyd yn oed yn yr Eidal’.[[cite:bdn-tacitus]]",
        "Ni enwodd Tacitus y bryn erioed. Byth oddi ar hynny mae pobl wedi chwilio amdano ar hyd y ffin, a’r Breiddin yw un o’r "
        "cryfaf o’r mannau a enwyd.[[cite:bdn-coflein]] Gosodwyd ei hachos allan yn Archaeologia Cambrensis yn Ebrill 1851. "
        "Cerddodd yr awdur y bryn ac olrhain ei ragfur o gerrig wedi’u pentyrru, sy’n rhedeg ar hyd y llethrau nes cwrdd â mur "
        "naturiol y graig. Dadleuodd mai Hafren oedd afon Tacitus yn fwy tebygol nag unrhyw un arall, fod y Breiddin yn sefyll "
        "yng ngwlad yr Ordofigiaid, ar ochr orllewinol Hafren, a chyfeiriodd at ryd filltir i’r de-orllewin, wrth fferm o’r enw’r "
        "Old Mills, lle gallai byddin fod wedi croesi.[[cite:bdn-1851]]",
        "Cymerodd gwŷr Clwb Powysland yr hawl i fyny. Roedd eu harweinwyr, meddid yn un o’u cyfarfodydd, ‘o 1851 ymlaen wedi "
        "cynnal y Breiddin fel y safle’ yn bennaf, am ei bod yn ‘ateb disgrifiad Tacitus’ ac oherwydd hynt y rhyfel, wrth i "
        "Garadog ddod i fyny o’r de i wlad yr Ordofigiaid i wneud ei safiad.[[cite:bdn-powysland]] Fe’i hamddiffynasant pan "
        "ddadleuai eraill dros fryniau ymhellach i’r de yn Swydd Amwythig. Mae’r Comisiwn Brenhinol yn dal i restru’r Breiddin "
        "fel un o safleoedd y frwydr.[[cite:bdn-coflein]]",
        "## Yr Hyn a Ddywed y Rhaw am Rufain",
        "Ni all y cloddiadau brofi i’r frwydr gael ei hymladd yma, oherwydd ychydig a adawa brwydr yn y ddaear. Ond maent yn "
        "dangos rhywbeth pwysig am ddyfodiad Rhufain i’r Breiddin. Cafodd O’Neil fod dau gyfnod o adeiladu i’w gaer Oes yr "
        "Haearn cyn y goresgyniad, ac ar eu hôl i’r amddiffynfeydd gael eu dinistrio, yn fwyaf tebyg, yn ei farn ef, adeg y "
        "goresgyniad Rhufeinig ei hun.[[cite:bdn-oneil]] Yn ei dyb ef tynnwyd muriau’r brif gaer i lawr ar orchymyn Rhufain, na "
        "adawai i’r Brythoniaid gadw caer fel hon mewn trefn.[[cite:bdn-oneil]]",
        "Nid ymadawodd y bobl. Ar fryn is New Pieces, ychydig i’r de-ddwyrain, cafodd O’Neil anheddiad llai a ffynnodd yng "
        "nghanol y cyfnod Rhufeinig, o rywbryd ar ôl tua 75 OC hyd y bedwaredd ganrif.[[cite:bdn-oneil,bdn-coflein]] Rhyngddo a’r "
        "brif gaer mae waliau hen gaeau, dros ardal tua 600 llathen o hyd, â phridd sy’n dal yn rhyfeddol o gyfoethog.[[cite:bdn-coflein]] "
        "Safai adeilad Rhufeinig diweddarach y tu mewn i’r hen gaer, a chafwyd celc o ddarnau arian Rhufeinig ar y bryn rywbryd "
        "ar ôl 1865.[[cite:bdn-atlas,bdn-oneil]]",
        "Ar y diwedd un, cafodd O’Neil bennod olaf ym mhorth y brif gaer. Uwchben rwbel y rhagfur a dynnwyd i lawr roedd haen "
        "drwchus o bridd tywyll, â chrochenwaith a wnaed ar ôl i lestri Rhufeinig da beidio â dod, a gwydr o’r bedwaredd "
        "ganrif.[[cite:bdn-oneil]] Wrth i reolaeth Rhufain bylu, daeth pobl y Breiddin yn ôl i fyny i hen gaer eu hynafiaid. "
        "Bu’r bryn yn eiddo iddynt o Oes yr Efydd, ac roedd yn eiddo iddynt eto pan oedd Rhufain wedi mynd.",
        "## Colofn Rodney",
        "Mae’r golofn ar y copa yn llawer iau na’r gaer. Fe’i codwyd gan fonheddwyr Maldwyn yn 1781, ac ar 10 Awst 1782 "
        "cynhaliwyd cynulliad mawr ar y bryn i’w dathlu.[[cite:bdn-rodney]] Mae’n anrhydeddu’r Llyngesydd Syr George Brydges "
        "Rodney, y cipiodd ei lynges ynys St Eustatius ar 3 Chwefror 1781 ac a enillodd ei fuddugoliaeth enwog yn India’r "
        "Gorllewin y flwyddyn wedyn.[[cite:bdn-rodney]] Rhoddodd un siaradwr yng Nghlwb Powysland reswm arall hefyd: bod y "
        "golofn yn cofio derw Maldwyn, a aethai i adeiladu llongau’r llynges ers tua 1720.[[cite:bdn-powysland]]",
        "Safai’r golofn tua 54 troedfedd o uchder. Ar ei hochr orllewinol, yr ochr sy’n wynebu Cymru, torrodd ei hadeiladwyr yr "
        "arysgrif yn Gymraeg, mewn llythrennau breision: COLOFN RODNEY. Oddi tani ar y bôn mae geiriau Cymraeg: ‘Y colofnau uchaf a "
        "syrthiant a’r tyrrau cadarnaf a ammharant’, ond fe dyf enw da Rodney am byth.[[cite:bdn-rodney]] Trawodd mellten hi’n "
        "ddrwg tua 1846, a’i hatgyweirio y flwyddyn wedyn, a sawl gwaith ers hynny.[[cite:bdn-rodney]] Noda’r Comisiwn Brenhinol "
        "fod ei phelen garreg wedi’i goreuro unwaith.[[cite:bdn-coflein]]",
        "## Y Breiddin Heddiw",
        "Mae’r chwarel yng Nghrugion wedi mynd â rhan o’r bryn, a dyna pam y gwnaed cloddiadau mawr y 1970au mewn pryd i achub "
        "ei stori.[[cite:bdn-atlas,bdn-guilbert]] Mae’r hyn sy’n weddill yn dal yn heneb gofrestredig, a gellir olrhain y muriau "
        "ar yr ochr dde-ddwyreiniol, y porth ar osgo a’r copa â’i golofn ar hyd y llwybrau sy’n dringo’r bryn. O’r copa mae’r "
        "olygfa’n ymestyn ar draws gwastadedd Hafren at y Wrekin ac yn ôl i fryniau Powys.",
        "Mae’r Breiddin yn fan lle mae tair stori’n cwrdd. Mae’n un o fryngaerau cyntaf Cymru, a godwyd gan y Brythoniaid bron "
        "i dair mil o flynyddoedd yn ôl ac a ddyddiwyd gan y rhaw y tu hwnt i amheuaeth. Dyma’r bryn y mae pobl Maldwyn wedi’i "
        "enwi, ers dros ganrif a hanner, fel y man lle galwodd Caradog ei bobl i ymladd dros eu rhyddid. Ac mae’n fryn y daeth "
        "y Brythoniaid yn ôl iddo wedi i Rufain fynd. Pa fryn bynnag y safodd Caradog arno, roedd Brythoniaid y Breiddin wedi "
        "codi muriau cerrig fel y rhai a ddisgrifiodd Tacitus ymhell cyn i’r llengoedd ddod, ac roeddent yma o hyd pan aeth y "
        "llengoedd ymaith.",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> person-caratacus.html | Caradog (Caratacus), brenin y Brythoniaid",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: y fryngaer a gynlluniwyd",
        "-> place-llanymynech-hill.html | Bryn Llanymynech: caer y copr ar y ffin",
        "-> place-montgomery-castle.html | Castell Trefaldwyn",
    ],
)
