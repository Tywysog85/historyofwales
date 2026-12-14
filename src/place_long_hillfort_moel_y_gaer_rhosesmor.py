"""Moel y Gaer, Rhosesmor, Flintshire: the hillfort on the southern end of Halkyn Mountain, dug in 1972-74 before a
reservoir was built inside it, which gave the clearest plans of round houses and planned streets of buildings from any
hillfort in Wales. A ten-minute hillfort page (batch 1 of 14 December 2026, writer "a"). Same format as
src/place_long.py; the place id is "moel-y-gaer-rhosesmor", so the page is place-moel-y-gaer-rhosesmor.html.

Sources read 14 Dec 2026 (prefix mygr-): G. Guilbert, 'Moel y Gaer, Rhosesmor, Flintshire: area-excavation of defences
and interior' (box 1) and sections 2.3 and 2.7 of 'Historical excavation and survey of hillforts in Wales', Internet
Archaeology 48 (2018); the Atlas of Hillforts record WA1165; Coflein (RCAHMW) 95090 and 307100, read in the browser on the
PC; and, as page snippets on Welsh Journals: J. E. Messham, 'The County of Flint and the rebellion of Owen Glyndwr in the
records of the Earldom of Chester', Flintshire Historical Society Journal 23 (1967-8); 'Lineage, power and land in
medieval Flintshire', Flintshire Historical Society Journal 36; 'Gadlys and Flintshire lead-mining in the eighteenth
century', Flintshire Historical Society Publications 19. House rules: the Deceangli and the Britons, never Celts; miles;
Hywel Gwynedd told as a man of Glyndŵr's rising, in the records' words."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/view/"

CITES["mygr-guilbert"] = src(
    "Guilbert, Internet Archaeology 48", "Guilbert, Internet Archaeology 48", "Moel y Gaer, Rhosesmor, Flintshire: Area-Excavation of Defences and Interior",
    "Graeme Guilbert, the excavator, in Internet Archaeology 48 (2018), box 1", "Graeme Guilbert, y cloddiwr, yn Internet Archaeology 48 (2018), blwch 1",
    "A well-preserved contour-fort on the southern end of Halkyn Mountain, overlooking the Dee estuary 300 m below; only the "
    "inner bank, about 610 m long, rings the hilltop, with an inturned east entrance with guard-chambers; an incomplete "
    "ditch and an intermittent outer bank; a mound on the highest part, usually regarded as a barrow; 2.47 ha enclosed. In "
    "the 1970s about 0.62 ha was excavated in the south-west, where a storage reservoir was to be built: Neolithic flintwork; "
    "a second, Early Bronze Age barrow levelled by the hillfort’s people; three phases of enclosed settlement in the last "
    "millennium BC, with 22 radiocarbon dates. Phase 1: double-ring post-built roundhouses, 26 measured at 6.5-11.5 m across, "
    "most entered from the east to south-east, some with porches, only eleven with a central hearth; a palisade in a "
    "rock-cut slot, about 730 m round, with an 11 m gap flanked by postholes, and a cache of pebbles in a pit in a roundhouse "
    "by that entrance. Phase 2: Rampart A, up to 6 m wide and nearly 2 m high, faced with stonework alternating with posts "
    "tied into a timber frame, its core divided into cells up to 2 m wide; stake-wall roundhouses 5.7-8.1 m across, none of "
    "the twelve with a hearth; four-post structures in a grid; buildings grouped by type in zones; short-lived, then "
    "abandoned, many timbers removed for reuse; reconstructions built by P. J. Reynolds at Butser Ancient Farm in 1981 and "
    "1983. Phase 3: rectangular sill-beam buildings and metalled yards; Rampart B heightened and capped with rubble; "
    "charred hazel twigs between the phases dated to the 4th-1st centuries cal BC; an unfinished outer rampart begun as a "
    "palisade. Later: the death of Howell Gwynedd, reputedly on the hilltop, in 1406, and a pair of timber structures for a "
    "fire-beacon in the Napoleonic wars; winter digging, ‘a lesson learnt at The Breiddin’.",
    "Caer gyfuchlin mewn cyflwr da ar ben deheuol Mynydd Helygain, yn edrych dros aber Dyfrdwy 300 m islaw; dim ond y clawdd "
    "mewnol, tua 610 m o hyd, sy’n amgylchu’r copa, â mynedfa ddwyreiniol wedi’i throi i mewn a chelloedd gwarchod; ffos "
    "anghyflawn a chlawdd allanol ysbeidiol; twmpath ar y man uchaf, a ystyrir fel arfer yn grug; 2.47 ha wedi’u hamgáu. Yn "
    "y 1970au cloddiwyd tua 0.62 ha yn y de-orllewin, lle’r oedd cronfa ddŵr i’w chodi: gwaith fflint Neolithig; ail grug, o "
    "Oes yr Efydd Gynnar, a lefelwyd gan bobl y gaer; tri chyfnod o anheddu caeedig yn y mileniwm olaf CC, â 22 dyddiad "
    "radiocarbon. Cyfnod 1: tai crwn dwy gylch ar byst, 26 wedi’u mesur yn 6.5-11.5 m ar draws, y rhan fwyaf â’u drws tua’r "
    "dwyrain neu’r de-ddwyrain, rhai â chyntedd, dim ond un ar ddeg ag aelwyd yn y canol; palis mewn rhych wedi’i dorri yn y "
    "graig, tua 730 m o gwmpas, â bwlch 11 m rhwng tyllau pyst, a chelc o gerrig mân mewn pwll mewn tŷ crwn wrth y fynedfa "
    "honno. Cyfnod 2: Rhagfur A, hyd at 6 m o led a bron 2 m o uchder, ag wyneb o waith maen bob yn ail â physt wedi’u clymu "
    "i fframwaith pren, ei graidd wedi’i rannu’n gelloedd hyd at 2 m o led; tai crwn â waliau o bolion 5.7-8.1 m ar draws, "
    "dim un o’r deuddeg ag aelwyd; adeiladau pedwar postyn mewn grid; adeiladau wedi’u grwpio fesul math mewn parthau; byr ei "
    "oes, yna’i adael, a llawer o’r coed wedi’u symud i’w hailddefnyddio; ail-gread gan P. J. Reynolds ar Fferm Hynafol "
    "Butser yn 1981 a 1983. Cyfnod 3: adeiladau hirsgwar ar drawstiau sil a buarthau metlin; codi Rhagfur B yn uwch a’i "
    "orchuddio â rwbel; brigau cyll golosg rhwng y cyfnodau wedi’u dyddio i’r 4edd-1af ganrif CC; rhagfur allanol anorffenedig "
    "a ddechreuwyd fel palis. Wedyn: marw Hywel Gwynedd, ar y copa yn ôl y sôn, yn 1406, a phâr o adeiladau pren ar gyfer "
    "coelcerth rybudd yn rhyfeloedd Napoleon; cloddio yn y gaeaf, ‘gwers a ddysgwyd ar y Breiddin’.",
    url="https://intarch.ac.uk/journal/issue48/3/box1.html")

CITES["mygr-guilbert-wales"] = src(
    "Internet Archaeology 48, 2018", "Internet Archaeology 48, 2018", "Historical Excavation and Survey of Hillforts in Wales: some critical issues",
    "Graeme Guilbert, Internet Archaeology 48 (2018), sections 2.3 and 2.7", "Graeme Guilbert, Internet Archaeology 48 (2018), adrannau 2.3 a 2.7",
    "It was not until the 1970s that rampart cuttings of sensible width were opened on hillforts in Wales, those at The "
    "Breiddin and at Moel y Gaer, Rhosesmor preceding that of 1978 at Dinorben, dismantling an unbroken stretch of earthwork "
    "layer by layer; the gentle relief of the hilltop gave those who devised the Phase 2 hillfort ‘free rein in the layout of "
    "buildings, which they chose to group by structural type, seemingly indicative of functional zoning’; a dozen of the "
    "structures of this clearly planned phase had walls founded on slender stakes, leaving no other mark bar postholes at the "
    "doorway, which could not have survived on ploughed land.",
    "Nid tan y 1970au yr agorwyd toriadau o led synhwyrol drwy ragfuriau bryngaerau yng Nghymru, y rhai ar y Breiddin ac ym "
    "Moel y Gaer, Rhosesmor yn rhagflaenu un 1978 yn Ninorben, gan ddatgymalu darn di-dor o glawdd fesul haen; rhoddodd tir "
    "esmwyth y copa ryddid llwyr i’r rhai a gynlluniodd gaer Cyfnod 2 wrth osod yr adeiladau, a dewisasant eu grwpio fesul "
    "math, sy’n awgrymu parthau at wahanol ddibenion; roedd waliau dwsin o adeiladau’r cyfnod cynlluniedig hwn wedi’u seilio "
    "ar bolion main, heb adael ôl arall ond tyllau pyst wrth y drws, na allai fod wedi goroesi ar dir a aredwyd.",
    url="https://intarch.ac.uk/journal/issue48/3/2-7.html")

CITES["mygr-atlas"] = src(
    "Atlas of Hillforts WA1165", "Atlas Bryngaerau WA1165", "Moel y Gaer, Rhosesmor, Flintshire (Atlas of Hillforts of Britain and Ireland, record WA1165)",
    "Gary Lock and Ian Ralston, University of Oxford, 2024", "Gary Lock ac Ian Ralston, Prifysgol Rhydychen, 2024",
    "Isolated contour hillfort on a low limestone knoll at Rhosesmor above the Dee estuary, with outstanding views in all "
    "directions; about 190 m north-south by 130-170 m, internal area 2.7 ha; altitude 290 m; a single bank and ditch with "
    "counterscarp around most of the circuit, a second ditch and bank on the north-east near the entrance; rescue "
    "excavation of about a fifth of the interior by G. C. Guilbert/CPAT, 1972-74, before a water storage facility; 21 "
    "radiocarbon dates (Horn, forthcoming) show a pre-rampart enclosure with roundhouses, Rampart A built about 800-540 cal BC, "
    "refurbished about 370 cal BC and replaced by Rampart B about 360 cal BC; a box rampart of upright timbers 0.6-0.9 m apart "
    "with drystone walling and large orthostats between; possible evidence of gang working; a good inturned entrance on the "
    "east and a blocked one on the west; two Bronze Age cairns, one overlain by the rampart; Neolithic flint and chert "
    "knives, scrapers, arrowheads and pottery; a path along the rampart top.",
    "Bryngaer gyfuchlin ar ei phen ei hun ar fryncyn isel o galchfaen yn Rhosesmor uwchben aber Dyfrdwy, â golygfeydd "
    "rhagorol i bob cyfeiriad; tua 190 m o’r gogledd i’r de wrth 130-170 m, arwynebedd mewnol 2.7 ha; uchder 290 m; un "
    "clawdd a ffos â gwrthglawdd o gwmpas y rhan fwyaf o’r cylch, ail ffos a chlawdd ar y gogledd-ddwyrain ger y fynedfa; "
    "cloddiad achub o tua phumed ran o’r tu mewn gan G. C. Guilbert/YAC-P, 1972-74, cyn codi cronfa ddŵr; mae 21 dyddiad "
    "radiocarbon (Horn, i ddod) yn dangos lloc cyn y rhagfur â thai crwn, codi Rhagfur A tua 800-540 CC, ei adnewyddu tua "
    "370 CC a gosod Rhagfur B yn ei le tua 360 CC; rhagfur bocs o bostion unionsyth 0.6-0.9 m oddi wrth ei gilydd â waliau "
    "sych a meini hirion rhyngddynt; tystiolaeth bosibl o weithio mewn gangiau; mynedfa dda wedi’i throi i mewn ar y dwyrain "
    "ac un wedi’i chau ar y gorllewin; dwy garnedd o Oes yr Efydd, un dan y rhagfur; cyllyll, crafwyr, pennau saethau a "
    "chrochenwaith Neolithig o fflint a chert; llwybr ar hyd pen y rhagfur.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1165.html")

CITES["mygr-coflein"] = src(
    "Coflein 95090", "Coflein 95090", "Moel-y-Gaer Camp; Moel y Gaer Hillfort (NPRN 95090) and Moel-y-Gaer barrow (NPRN 307100)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); J. Wiles, 2002",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); J. Wiles, 2002",
    "A sub-oval hilltop enclosure, about 190 m north-south by 130-170 m, generally defined by a bank, ditch and counterscarp, "
    "with some variation about the east-facing entrance; excavation in 1972-3 before reservoir construction revealed a "
    "complex early Iron Age sequence of construction and occupation; the site enfolds a tumulus on the summit, an oval mound "
    "17-15 m across and 1.3 m high.",
    "Lloc hirgrwn ar ben bryn, tua 190 m o’r gogledd i’r de wrth 130-170 m, wedi’i ddiffinio fel arfer gan glawdd, ffos a "
    "gwrthglawdd, â pheth amrywiaeth o gwmpas y fynedfa ddwyreiniol; datgelodd cloddio yn 1972-3 cyn codi cronfa ddŵr "
    "gyfres gymhleth o adeiladu a byw yn Oes yr Haearn gynnar; mae’r safle’n amgáu crug ar y copa, twmpath hirgrwn 17-15 m "
    "ar draws ac 1.3 m o uchder.",
    url=_COF + "95090")

CITES["mygr-oswestry"] = src(
    "Arch. Camb. 143, 1994", "Arch. Camb. 143, 1994", "Old Oswestry Hillfort: excavations by W. J. Varley, 1939-1940",
    "Archaeologia Cambrensis 143 (1994); Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis 143 (1994); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Comparing the hillforts of the Marches: the Iron Age hillfort at the Breiddin, with its roundhouses and four-posters, "
    "has been dated to building and rebuilding in the fifth to first centuries cal BC; the stake-wall roundhouses at Moel y "
    "Gaer were associated with dates of 2429±140 BP, corrected to 840-190 cal BC; Dinorben, Moel y Gaer, Rhosesmor and Moel "
    "Hiraddug in Clwyd are among the hillforts of the region where most work has been done.",
    "Wrth gymharu bryngaerau’r Gororau: dyddiwyd bryngaer Oes yr Haearn y Breiddin, â’i thai crwn a’i hadeiladau pedwar "
    "postyn, i adeiladu ac ailadeiladu yn y bumed hyd y ganrif gyntaf CC; roedd tai crwn waliau polion Moel y Gaer yn "
    "gysylltiedig â dyddiadau 2429±140 BP, wedi’u cywiro i 840-190 CC; mae Dinorben, Moel y Gaer, Rhosesmor a Moel Hiraddug yng "
    "Nghlwyd ymhlith bryngaerau’r ardal lle gwnaed y mwyaf o waith.",
    url=_WJ + "4718179/4751353/89")

CITES["mygr-messham"] = src(
    "Messham, Flintshire Hist. Soc. 1967-8", "Messham, Cymdeithas Hanes Sir y Fflint 1967-8", "The County of Flint and the Rebellion of Owen Glyndwr in the Records of the Earldom of Chester",
    "J. E. Messham, Flintshire Historical Society Journal 23 (1967-8); Welsh Journals, National Library of Wales",
    "J. E. Messham, Cylchgrawn Cymdeithas Hanes Sir y Fflint 23 (1967-8); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "‘Little enough is known’ of Howel Gwynedd ‘to account for the almost legendary part which has come to be ascribed to "
    "him’; he was the son of Dafydd ap Bleddyn ap Ithel Fychan, who had been killed fighting on the side of Percy at the "
    "battle of Shrewsbury, and a commission of 1408 shows his father’s lands forfeited; in the early months of 1406 the "
    "Chester administration recovered the initiative in the county of Flint, ‘for on March 6th Howel Gwynedd was slain’.",
    "Ychydig a wyddys am Hywel Gwynedd i esbonio’r rhan bron chwedlonol a roddwyd iddo; roedd yn fab i Ddafydd ap Bleddyn ap "
    "Ithel Fychan, a laddwyd yn ymladd ar ochr Percy ym mrwydr Amwythig, ac mae comisiwn o 1408 yn dangos fforffedu tiroedd "
    "ei dad; ym misoedd cyntaf 1406 adenillodd gweinyddiaeth Caer y blaen yn sir y Fflint, ‘oherwydd ar 6 Mawrth lladdwyd "
    "Hywel Gwynedd’.",
    url=_WJ + "1256711/1259704/38")

CITES["mygr-lineage"] = src(
    "Flintshire Hist. Soc. Journal 36", "Cylchgrawn Cymdeithas Hanes Sir y Fflint 36", "Lineage, power and land in medieval Flintshire",
    "Flintshire Historical Society Journal 36; Welsh Journals, National Library of Wales",
    "Cylchgrawn Cymdeithas Hanes Sir y Fflint 36; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Hywel Gwynedd, son of Dafydd ap Bleddyn ab Ithel Fychan, is ‘said to have used the hill-fort on Moel-y-Gaer, Halkyn, as "
    "his base from which he terrorised the burgesses of Flint who eventually sallied forth and beheaded him there’; after "
    "1406 the revolt in Flintshire gradually petered out.",
    "Dywedir i Hywel Gwynedd, mab Dafydd ap Bleddyn ab Ithel Fychan, ddefnyddio’r fryngaer ar Foel y Gaer, Helygain, fel ei "
    "ganolfan i boeni bwrdeisiaid y Fflint, a ddaeth allan o’r diwedd a’i ddienyddio yno; ar ôl 1406 darfu’r gwrthryfel yn "
    "sir y Fflint yn raddol.",
    url=_WJ + "1218518/1220218/75")

CITES["mygr-gadlys"] = src(
    "Flintshire Hist. Soc. Publications 19", "Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 19", "Gadlys and Flintshire lead-mining in the eighteenth century",
    "Flintshire Historical Society Publications 19; Welsh Journals, National Library of Wales",
    "Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 19; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Among the leases of the Gadlys lead company is Sir Richard Grosvenor’s lease of 1725 for 21 years ‘for Moelycria, of 36 "
    "Meers and a half near Moel y Gaer’, with Rawley’s Rake, Main Brace and Long Rake on Halkyn Mountain.",
    "Ymhlith prydlesi cwmni plwm y Gadlys mae prydles Syr Richard Grosvenor yn 1725 am 21 mlynedd ‘ar gyfer Moel y Crio, o 36 "
    "Meer a hanner ger Moel y Gaer’, gyda Rawley’s Rake, Main Brace a Long Rake ar Fynydd Helygain.",
    url=_WJ + "1256711/1259098/99")


LONG["moel-y-gaer-rhosesmor"] = dict(
    en=[
        "Moel y Gaer, the bare hill of the fort, stands on the southern end of Halkyn Mountain in Flintshire, above the village "
        "of Rhosesmor, and looks out over the Dee estuary far below.[[cite:mygr-guilbert,mygr-atlas]] From a distance its ring "
        "of banks seems simple. But in 1972 to 1974, before a covered reservoir was built inside it, the hill was dug more "
        "fully and more carefully than any other hillfort in its region, and it gave Wales its clearest picture of how the "
        "Britons of the Iron Age laid out their homes.[[cite:mygr-guilbert,mygr-atlas]] On this small hill they planned their "
        "village in rows.",
        "|| Where | The southern end of Halkyn Mountain, above Rhosesmor, Flintshire, at about 950 feet[[cite:mygr-atlas,mygr-guilbert]]",
        "|| Size | About six acres, some 210 yards from north to south[[cite:mygr-guilbert,mygr-coflein]]",
        "|| Defences | One great bank and ditch, a second bank and ditch at the east gate, an unfinished outer line[[cite:mygr-guilbert,mygr-atlas]]",
        "|| Dug | 1972-74, by Graeme Guilbert, before the reservoir was built[[cite:mygr-atlas]]",
        "|| Dated | First rampart about 800-540 BC; rebuilt about 370-360 BC[[cite:mygr-atlas]]",
        "|| Later history | Hywel Gwynedd, a man of Glyndŵr’s rising, slain on 6 March 1406[[cite:mygr-messham,mygr-guilbert]]",
        "## The Hill above the Dee",
        "Halkyn Mountain is a long, high moor of limestone between the Vale of Clwyd and the estuary of the Dee. Moel y Gaer is "
        "a low knoll at its southern end, and although its slopes are mostly gentle, it has wide views in every direction.[[cite:mygr-atlas]] "
        "Many other hillforts can be seen from it, some of them grander and on stronger hills. Yet none of them has been "
        "studied as fully as this one.[[cite:mygr-guilbert]]",
        "Only one bank goes right round the hilltop, about 670 yards long. It has two openings, but only the one on the east "
        "is truly old: there the ends of the bank turn inwards to form a passage, with small guard-rooms on either side. Outside "
        "the bank runs a ditch, not quite complete, and beyond that an outer bank that rises to a useful height only in two "
        "short stretches on the east, where it has a ditch of its own.[[cite:mygr-guilbert]] A blocked gateway lies on the west.[[cite:mygr-atlas]] "
        "On the highest point inside stands a mound about 17 yards across, most likely a burial mound of the Bronze Age.[[cite:mygr-coflein,mygr-guilbert]]",
        "## Why Was Moel y Gaer Dug?",
        "In the early 1970s a covered reservoir was planned inside the fort, on its south-western side. Before it was built, "
        "Graeme Guilbert and his team opened up about a fifth of the interior, with "
        "two lengths of the ramparts, between 1972 and 1974.[[cite:mygr-atlas,mygr-guilbert]] They dug in autumn and winter as well "
        "as summer, because the faint stains left by rotted timbers show best in low light and damp soil, a lesson learned "
        "only a few years before at the Breiddin.[[cite:mygr-guilbert]]",
        "Two things made the hill a gift to archaeology. It had never been ploughed, so even the tiniest holes left by stakes "
        "in the ground had survived. And the soil was a glacial clay with few stones, which the builders’ posts and stakes "
        "had pierced cleanly.[[cite:mygr-guilbert]] Guilbert also cut wide sections through the rampart itself, taking a long "
        "stretch apart layer by layer. With the Breiddin, these were the first rampart cuttings of a sensible width ever made on "
        "a hillfort in Wales.[[cite:mygr-guilbert-wales]]",
        "## Before the Fort",
        "People came to the hill long before there was any fort. Flint and chert tools of the Neolithic, the age of the first "
        "farmers, were found, knives, scrapers and arrowheads among them, with scraps of their pottery, and there may have been "
        "a building of that time.[[cite:mygr-guilbert,mygr-atlas]] In the Bronze Age two burial mounds were raised on the hill. "
        "One still stands on the summit. The other was levelled by the people of the fort, and the later rampart was built "
        "over part of it.[[cite:mygr-guilbert,mygr-atlas]]",
        "## The First Village and Its Palisade",
        "The first settlement on the hill, perhaps around the turn of the Bronze Age and the Iron Age, was a village of large "
        "round houses.[[cite:mygr-guilbert]] Each was built with an inner ring of posts to hold up the roof and an outer wall set "
        "less deeply in the ground. Twenty-six of them were uncovered fully enough to measure, and they ranged from about 21 to "
        "38 feet across. Most had their doors facing east or south-east, away from the weather, some through a simple doorway "
        "and some through a square porch.[[cite:mygr-guilbert]]",
        "Only eleven of the twenty-six had a hearth in the middle, so they were not all used in the same way: some were homes "
        "around a fire, others perhaps workshops, stores or byres.[[cite:mygr-guilbert]] Some overlapped, so the village grew, "
        "shrank or moved a little over time. Around it ran a palisade, a fence of timber set in a slot cut into the rock, "
        "nearly 800 yards round the hilltop.[[cite:mygr-guilbert]] It had a gap 36 feet wide flanked by posts, too wide for a "
        "gateway built only for war. Yet in a pit at the heart of a house beside that entrance lay a cache of pebbles, most "
        "likely sling-stones kept ready.[[cite:mygr-guilbert]]",
        "The first village may have been larger than the later fort. Its palisade ran close to the line of the later rampart "
        "but enclosed more ground, and Guilbert estimated the whole of the first settlement at more than ten acres, of which "
        "the dig uncovered only about an eighth.[[cite:mygr-guilbert]] A wide gate, a fence round the hilltop and a store of "
        "sling-stones: the people of the first village built, in Guilbert’s words, as much for effect as for security, a "
        "settlement meant to be seen from all round the Dee.[[cite:mygr-guilbert]]",
        "## The Planned Hillfort",
        "Then came the hillfort proper. In the second phase the great inner bank was built for the first time. Guilbert called "
        "it Rampart A. It was up to about 20 feet wide and about 6 feet high, sloping down at the back, but its outer face was "
        "built to impress: a wall of stone panels between upright timbers, tied into a wooden frame inside the bank, with great "
        "standing slabs set in the stonework.[[cite:mygr-guilbert,mygr-atlas]] Inside, the core was divided crosswise into cells, "
        "perhaps so that a breach in one part could be mended without the whole bank slumping.[[cite:mygr-guilbert]] The Atlas "
        "of Hillforts notes possible signs that it was built by gangs working on separate lengths.[[cite:mygr-atlas]] Its "
        "radiocarbon dates put the first building of this rampart between about 800 and 540 BC.[[cite:mygr-atlas]]",
        "Inside this new rampart the people built in an entirely new way. The round houses of this phase were smaller, about 19 "
        "to 27 feet across, and their walls stood on thin pointed stakes driven into the ground, with no posts inside to carry "
        "the roof. Each had a doorway framed by posts on the east, some with a short porch.[[cite:mygr-guilbert]] Beside them "
        "stood rows of small square buildings on four posts, the kind usually read as granaries raised off the ground.[[cite:mygr-guilbert]]",
        "What made Moel y Gaer famous is how these buildings were arranged. The four-post buildings stood in a grid, the round "
        "houses in their own zone, each kind of building grouped together in a tidy overall plan.[[cite:mygr-guilbert]] On the "
        "gentle top of this hill the builders had a free hand, and they chose to lay out their buildings by type, as if each "
        "part of the fort had its own work.[[cite:mygr-guilbert-wales]] It is one of the clearest pictures of a planned hillfort "
        "interior in Wales and the Marches, and it could only have survived on land that had never been ploughed, because the stake "
        "walls left nothing but tiny holes and the postholes of their doors.[[cite:mygr-guilbert-wales]]",
        "None of the twelve stake-walled houses that were dug had a hearth.[[cite:mygr-guilbert]] To test how they were built, "
        "the experimental archaeologist Peter Reynolds raised full-size copies of two of them at Butser Ancient Farm in "
        "Hampshire in 1981 and 1983, the smallest and one of the largest, framed in wood, daubed and thatched.[[cite:mygr-guilbert]] "
        "Built on the plans from Moel y Gaer, they showed that houses with walls of slender stakes could be made into "
        "real, roofed buildings.",
        "## Abandoned and Rebuilt",
        "This planned village did not last long. When it ended, many of the timbers of the four-post buildings were taken out, "
        "most likely to be used again somewhere nearby, the stake-walled houses were left to decay, and the stone face of "
        "Rampart A began to fall.[[cite:mygr-guilbert]] After a gap of unknown length came a third and final phase. Its people "
        "built rectangular houses on timber beams laid straight on the ground, with floors of stone and yards of trodden "
        "gravel around them.[[cite:mygr-guilbert]]",
        "At about the same time the inner bank was made higher and wider, with earth scraped thinly from inside the fort and "
        "capped with rubble, perhaps to hold a wooden breastwork. Guilbert called this Rampart B.[[cite:mygr-guilbert]] The best "
        "dates came from charred hazel twigs lying in a thin layer of silt above some of the old four-post buildings and under "
        "the tail of Rampart B. They fall in the fourth to first centuries BC.[[cite:mygr-guilbert]] The newer study of the dates "
        "in the Atlas of Hillforts puts the repair of Rampart A at about 370 BC and its replacement by Rampart B at about 360 BC.[[cite:mygr-atlas]]",
        "The builders of this last phase began to give the fort a second line of defence. The low outer bank is really the "
        "bank of another palisade, set in close-spaced postholes, which was built round more of the hill than the earthworks "
        "show today. Only at the east gate was it ever made into a full bank and ditch. It seems the plan was never finished.[[cite:mygr-guilbert]]",
        "## What the Soil Did Not Keep",
        "For all its fine plans, Moel y Gaer kept very little else. The soil of the hilltop is acid, and it has eaten away bone "
        "and almost every object that could be dated. No seeds or pollen survived to tell what the people grew, and the "
        "radiocarbon dates themselves are wide.[[cite:mygr-guilbert]] The stake-walled houses, for example, are linked with "
        "dates that run all the way from about 840 to 190 BC.[[cite:mygr-oswestry]] The great worth of the hill lies in its "
        "buildings: the plans of round houses, granaries, palisades and ramparts, each phase laid thinly enough over the last "
        "to be told apart.[[cite:mygr-guilbert]]",
        "Those plans have travelled far. When archaeologists in the Marches compare their own hillforts today, Moel y Gaer "
        "stands beside the Breiddin, Dinorben and Moel Hiraddug as one of the sites of the region where most has been learned.[[cite:mygr-oswestry]] "
        "Its stake-walled round houses, like those found inside other unploughed forts such as the Breiddin, showed that a "
        "building could stand on a hilltop and leave almost no trace, and that the land which had never felt the plough was "
        "the place to look for them.[[cite:mygr-guilbert-wales]]",
        "## Hywel Gwynedd and Glyndŵr’s Rising",
        "After the Iron Age the hill became quiet pasture for two thousand years, with two exceptions.[[cite:mygr-guilbert]] The "
        "first belongs to the great rising of Owain Glyndŵr. Hywel Gwynedd of Flintshire was the son of Dafydd ap Bleddyn ap "
        "Ithel Fychan, who had died fighting on the side of Percy at the battle of Shrewsbury in 1403, and his father’s lands "
        "were taken by the Crown.[[cite:mygr-messham]] Hywel carried on the fight in Flintshire. It is said that he made the "
        "old fort on Moel y Gaer his base, and that from it he struck at the English burgesses of Flint.[[cite:mygr-lineage]]",
        "In the early months of 1406 the officers of the Earldom of Chester took the war back to the rebels in Flintshire, and "
        "the records say that ‘on March 6th Howel Gwynedd was slain’.[[cite:mygr-messham]] Tradition holds that the men of "
        "Flint came out to the hill and beheaded him there, on Moel y Gaer.[[cite:mygr-lineage,mygr-guilbert]] The historian J. E. "
        "Messham noted that little is known of Hywel beyond the great name the story has given him.[[cite:mygr-messham]] He is "
        "remembered on Halkyn Mountain as one of the men who stood with Glyndŵr to the end.",
        "## Beacons, Lead and the Reservoir",
        "The second event came four centuries later. In the years of the wars against Napoleon, a pair of strong wooden frames "
        "for a warning beacon was set up on the hill, ready to be lit if the French landed, and their post-holes were found in "
        "the dig.[[cite:mygr-guilbert]] All around, Halkyn Mountain was a land of lead miners. A lease of 1725 from Sir Richard "
        "Grosvenor to the lead company at Gadlys granted thirty-six and a half meers of ground ‘near Moel y Gaer’, the meer "
        "being the old measure of a lead miner’s claim along a vein.[[cite:mygr-gadlys]]",
        "The covered reservoir was built in the part of the fort that had been dug, so the rest of the interior is still in "
        "good condition, under rough pasture and gorse.[[cite:mygr-atlas,mygr-guilbert]] A public path runs along the top of the "
        "rampart, and the inturned east gate is still the best way in.[[cite:mygr-atlas]]",
        "## What Moel y Gaer Teaches",
        "Moel y Gaer is not the biggest hillfort in Wales, nor the highest. Its gift is that it showed, house by house and post "
        "by post, how the Britons of north-east Wales lived on a fortified hill across the last thousand years before Christ: "
        "first a village of great round houses inside a fence, then a planned settlement in rows behind a stone and timber "
        "rampart, then a last rebuilding with a higher bank and a new outer line that was never finished.[[cite:mygr-guilbert]] "
        "It showed that the people who built such forts planned them with care, and its plans are still used to explain other "
        "hillforts of Wales and the Marches. And in 1406 the old fort of their forefathers gave a last stronghold to a man of Glyndŵr’s "
        "rising, on the same hill where the Britons had kept watch over the Dee two thousand years before.",
        "-> story-hillforts.html | The hillforts of Wales",
        "-> place-breiddin.html | The Breiddin: the hillfort above the Severn",
        "-> place-foel-fenlli.html | Foel Fenlli: Benlli’s hill in the Clwydian Range",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-flint-castle.html | Flint Castle",
        "-> place-llanymynech-hill.html | Llanymynech Hill: the copper fort on the border",
    ],
    cy=[
        "Saif Moel y Gaer, moel y gaer, ar ben deheuol Mynydd Helygain yn Sir y Fflint, uwchben pentref Rhosesmor, ac mae’n "
        "edrych allan dros aber Dyfrdwy ymhell islaw.[[cite:mygr-guilbert,mygr-atlas]] O bell ymddengys ei chylch o gloddiau’n "
        "syml. Ond yn 1972 i 1974, cyn codi cronfa ddŵr dan do y tu mewn iddi, cloddiwyd y bryn yn llawnach ac yn fwy gofalus "
        "nag unrhyw fryngaer arall yn ei ardal, a rhoddodd i Gymru ei darlun cliriaf o sut y gosodai Brythoniaid Oes yr Haearn "
        "eu cartrefi.[[cite:mygr-guilbert,mygr-atlas]] Ar y bryn bach hwn fe gynlluniasant eu pentref mewn rhesi.",
        "|| Ble | Pen deheuol Mynydd Helygain, uwchben Rhosesmor, Sir y Fflint, tua 950 troedfedd uwch y môr[[cite:mygr-atlas,mygr-guilbert]]",
        "|| Maint | Tua chwe erw, tua 210 llathen o’r gogledd i’r de[[cite:mygr-guilbert,mygr-coflein]]",
        "|| Amddiffynfeydd | Un clawdd a ffos fawr, ail glawdd a ffos wrth y porth dwyreiniol, llinell allanol anorffenedig[[cite:mygr-guilbert,mygr-atlas]]",
        "|| Cloddio | 1972-74, gan Graeme Guilbert, cyn codi’r gronfa ddŵr[[cite:mygr-atlas]]",
        "|| Dyddiad | Y rhagfur cyntaf tua 800-540 CC; ailgodi tua 370-360 CC[[cite:mygr-atlas]]",
        "|| Hanes diweddarach | Hywel Gwynedd, un o wŷr gwrthryfel Glyndŵr, a laddwyd ar 6 Mawrth 1406[[cite:mygr-messham,mygr-guilbert]]",
        "## Y Bryn uwchben Dyfrdwy",
        "Rhostir hir, uchel o galchfaen yw Mynydd Helygain rhwng Dyffryn Clwyd ac aber Dyfrdwy. Bryncyn isel ar ei ben deheuol "
        "yw Moel y Gaer, ac er bod ei llethrau’n esmwyth gan mwyaf, mae golygfeydd eang ohoni i bob cyfeiriad.[[cite:mygr-atlas]] "
        "Gellir gweld llawer o fryngaerau eraill ohoni, rhai’n fwy mawreddog ac ar fryniau cryfach. Eto ni astudiwyd yr un "
        "ohonynt mor llawn â hon.[[cite:mygr-guilbert]]",
        "Dim ond un clawdd sy’n mynd yr holl ffordd o gwmpas y copa, tua 670 llathen o hyd. Mae dau fwlch ynddo, ond dim ond yr "
        "un ar y dwyrain sy’n wirioneddol hen: yno mae pennau’r clawdd yn troi i mewn i ffurfio tramwyfa, â chelloedd gwarchod "
        "bach o boptu. Y tu allan i’r clawdd mae ffos, heb fod yn gyflawn, a thu hwnt i honno glawdd allanol nad yw’n codi i "
        "uchder o werth ond mewn dau ddarn byr ar y dwyrain, lle mae ffos ei hun iddo.[[cite:mygr-guilbert]] Mae porth wedi’i "
        "gau ar y gorllewin.[[cite:mygr-atlas]] Ar y man uchaf y tu mewn saif twmpath tua 17 llathen ar draws, crug claddu o "
        "Oes yr Efydd yn fwyaf tebyg.[[cite:mygr-coflein,mygr-guilbert]]",
        "## Pam y Cloddiwyd Moel y Gaer?",
        "Ar ddechrau’r 1970au cynlluniwyd cronfa ddŵr dan do y tu mewn i’r gaer, ar ei hochr dde-orllewinol. Cyn ei chodi, agorodd "
        "Graeme Guilbert a’i dîm tua phumed ran o’r tu mewn, gyda "
        "dau ddarn o’r rhagfuriau, rhwng 1972 a 1974.[[cite:mygr-atlas,mygr-guilbert]] Cloddiasant yn yr hydref a’r gaeaf yn "
        "ogystal â’r haf, oherwydd mae’r staeniau gwan a adewir gan goed wedi pydru’n dangos orau mewn golau isel a phridd llaith, "
        "gwers a ddysgwyd ychydig flynyddoedd ynghynt ar y Breiddin.[[cite:mygr-guilbert]]",
        "Gwnaeth dau beth y bryn yn rhodd i archaeoleg. Nid oedd erioed wedi’i aredig, felly roedd hyd yn oed y tyllau lleiaf a "
        "adawyd gan bolion yn y ddaear wedi goroesi. Ac roedd y pridd yn glai rhewlifol heb lawer o gerrig, a drywanwyd yn lân gan "
        "byst a pholion yr adeiladwyr.[[cite:mygr-guilbert]] Torrodd Guilbert hefyd adrannau llydan drwy’r rhagfur ei hun, gan "
        "ddatgymalu darn hir fesul haen. Gyda’r Breiddin, dyma’r toriadau cyntaf o led synhwyrol a wnaed erioed drwy ragfur "
        "bryngaer yng Nghymru.[[cite:mygr-guilbert-wales]]",
        "## Cyn y Gaer",
        "Daeth pobl i’r bryn ymhell cyn bod unrhyw gaer. Cafwyd offer fflint a chert o’r Oes Neolithig, oes y ffermwyr cyntaf, "
        "cyllyll, crafwyr a phennau saethau yn eu plith, gyda thameidiau o’u crochenwaith, ac efallai fod adeilad o’r cyfnod "
        "hwnnw.[[cite:mygr-guilbert,mygr-atlas]] Yn Oes yr Efydd codwyd dau grug claddu ar y bryn. Mae un yn dal i sefyll ar y "
        "copa. Lefelwyd y llall gan bobl y gaer, a chodwyd y rhagfur diweddarach dros ran ohono.[[cite:mygr-guilbert,mygr-atlas]]",
        "## Y Pentref Cyntaf a’i Balis",
        "Pentref o dai crwn mawr oedd yr anheddiad cyntaf ar y bryn, efallai tua throad Oes yr Efydd ac Oes yr Haearn.[[cite:mygr-guilbert]] "
        "Codwyd pob un â chylch mewnol o byst i ddal y to a wal allanol wedi’i gosod yn llai dwfn yn y ddaear. Datgelwyd chwech ar "
        "hugain ohonynt yn ddigon llawn i’w mesur, ac roeddent rhwng tua 21 a 38 troedfedd ar draws. Wynebai drysau’r rhan fwyaf "
        "tua’r dwyrain neu’r de-ddwyrain, i ffwrdd o’r tywydd, rhai drwy ddrws syml a rhai drwy gyntedd sgwâr.[[cite:mygr-guilbert]]",
        "Dim ond un ar ddeg o’r chwech ar hugain oedd ag aelwyd yn y canol, felly ni ddefnyddid hwy i gyd yn yr un ffordd: roedd "
        "rhai’n gartrefi o gwmpas tân, eraill efallai’n weithdai, stordai neu feudai.[[cite:mygr-guilbert]] Roedd rhai’n gorgyffwrdd, "
        "felly tyfodd y pentref, crebachodd neu symudodd ychydig dros amser. O’i gwmpas rhedai palis, ffens o bren wedi’i gosod "
        "mewn rhych wedi’i thorri yn y graig, bron i 800 llathen o gwmpas y copa.[[cite:mygr-guilbert]] Roedd bwlch 36 troedfedd "
        "o led ynddo rhwng pyst, rhy lydan i borth a godwyd at ryfel yn unig. Eto mewn pwll yng nghanol tŷ wrth y fynedfa honno "
        "roedd celc o gerrig mân, cerrig ffon dafl wedi’u cadw’n barod yn fwyaf tebyg.[[cite:mygr-guilbert]]",
        "Efallai fod y pentref cyntaf yn fwy na’r gaer ddiweddarach. Rhedai ei balis yn agos at linell y rhagfur diweddarach "
        "ond amgaeai fwy o dir, ac amcangyfrifodd Guilbert fod yr anheddiad cyntaf i gyd dros ddeg erw, ac na ddatgelodd y "
        "cloddio ond tua wythfed ran ohono.[[cite:mygr-guilbert]] Porth llydan, ffens o gwmpas y copa a stôr o gerrig ffon dafl: "
        "cododd pobl y pentref cyntaf, yng ngeiriau Guilbert, gymaint er mwyn yr olwg ag er diogelwch, anheddiad a fwriadwyd "
        "i’w weld o bob cwr o Ddyfrdwy.[[cite:mygr-guilbert]]",
        "## Y Fryngaer a Gynlluniwyd",
        "Yna daeth y fryngaer go iawn. Yn yr ail gyfnod codwyd y clawdd mewnol mawr am y tro cyntaf. Rhagfur A oedd enw Guilbert "
        "arno. Roedd hyd at tua 20 troedfedd o led a thua 6 troedfedd o uchder, yn goleddu i lawr yn y cefn, ond adeiladwyd ei "
        "wyneb allanol i wneud argraff: mur o baneli carreg rhwng coed unionsyth, wedi’u clymu i fframwaith pren y tu mewn i’r "
        "clawdd, â meini hirion mawr wedi’u gosod yn y gwaith maen.[[cite:mygr-guilbert,mygr-atlas]] Y tu mewn, rhannwyd y craidd "
        "ar draws yn gelloedd, efallai er mwyn trwsio bwlch mewn un rhan heb i’r clawdd cyfan suddo.[[cite:mygr-guilbert]] Noda "
        "Atlas y Bryngaerau arwyddion posibl iddo gael ei godi gan gangiau yn gweithio ar ddarnau ar wahân.[[cite:mygr-atlas]] "
        "Mae ei ddyddiadau radiocarbon yn gosod codi’r rhagfur hwn gyntaf rhwng tua 800 a 540 CC.[[cite:mygr-atlas]]",
        "Y tu mewn i’r rhagfur newydd hwn adeiladodd y bobl mewn ffordd hollol newydd. Roedd tai crwn y cyfnod hwn yn llai, tua "
        "19 i 27 troedfedd ar draws, a safai eu waliau ar bolion main pigfain wedi’u gyrru i’r ddaear, heb byst y tu mewn i "
        "gario’r to. Roedd gan bob un ddrws a ffrâm o byst ar y dwyrain, rhai â chyntedd byr.[[cite:mygr-guilbert]] Wrth eu hymyl "
        "safai rhesi o adeiladau bach sgwâr ar bedwar postyn, y math a ddarllenir fel arfer fel ysguboriau wedi’u codi oddi ar y "
        "llawr.[[cite:mygr-guilbert]]",
        "Yr hyn a wnaeth Moel y Gaer yn enwog yw sut y trefnwyd yr adeiladau hyn. Safai’r adeiladau pedwar postyn mewn grid, y "
        "tai crwn yn eu parth eu hunain, pob math o adeilad wedi’i grwpio ynghyd mewn cynllun cyffredinol taclus.[[cite:mygr-guilbert]] "
        "Ar ben esmwyth y bryn hwn roedd gan yr adeiladwyr ryddid llwyr, a dewisasant osod eu hadeiladau fesul math, fel pe bai "
        "gwaith ei hun i bob rhan o’r gaer.[[cite:mygr-guilbert-wales]] Mae’n un o’r darluniau cliriaf o du mewn bryngaer a "
        "gynlluniwyd yng Nghymru a’r Gororau, ac ni allai fod wedi goroesi ond ar dir na fu erioed dan yr aradr, oherwydd ni adawodd "
        "y waliau polion ddim ond tyllau bach a thyllau pyst eu drysau.[[cite:mygr-guilbert-wales]]",
        "Nid oedd aelwyd yn yr un o’r deuddeg tŷ â waliau polion a gloddiwyd.[[cite:mygr-guilbert]] I brofi sut y codwyd hwy, "
        "cododd yr archaeolegydd arbrofol Peter Reynolds gopïau maint llawn o ddau ohonynt ar Fferm Hynafol Butser yn Hampshire "
        "yn 1981 a 1983, y lleiaf ac un o’r mwyaf, â fframwaith pren, plastr a tho gwellt.[[cite:mygr-guilbert]] "
        "Wedi’u codi ar y cynlluniau o Foel y Gaer, dangosasant y gallai tai â waliau o bolion main wneud adeiladau go iawn â "
        "tho arnynt.",
        "## Ei Gadael a’i Hailgodi",
        "Ni pharhaodd y pentref cynlluniedig hwn yn hir. Pan ddaeth i ben, tynnwyd llawer o goed yr adeiladau pedwar postyn "
        "allan, i’w defnyddio eto rywle gerllaw yn fwyaf tebyg, gadawyd y tai â waliau polion i bydru, a dechreuodd wyneb carreg "
        "Rhagfur A ddisgyn.[[cite:mygr-guilbert]] Ar ôl bwlch o hyd anhysbys daeth trydydd cyfnod, a’r olaf. Cododd ei bobl dai "
        "hirsgwar ar drawstiau pren wedi’u gosod yn syth ar y llawr, â lloriau carreg a buarthau o raean wedi’i sathru o’u "
        "cwmpas.[[cite:mygr-guilbert]]",
        "Tua’r un pryd gwnaed y clawdd mewnol yn uwch ac yn lletach, â phridd wedi’i grafu’n denau o’r tu mewn i’r gaer a’i "
        "orchuddio â rwbel, efallai i ddal canllaw pren. Rhagfur B oedd enw Guilbert ar hwn.[[cite:mygr-guilbert]] Daeth y "
        "dyddiadau gorau o frigau cyll golosg yn gorwedd mewn haen denau o silt uwchben rhai o’r hen adeiladau pedwar postyn a "
        "than gynffon Rhagfur B. Maent yn disgyn yn y bedwaredd hyd y ganrif gyntaf CC.[[cite:mygr-guilbert]] Mae’r astudiaeth "
        "newydd o’r dyddiadau yn Atlas y Bryngaerau’n gosod trwsio Rhagfur A tua 370 CC a gosod Rhagfur B yn ei le tua 360 CC.[[cite:mygr-atlas]]",
        "Dechreuodd adeiladwyr y cyfnod olaf hwn roi ail linell amddiffyn i’r gaer. Clawdd palis arall yw’r clawdd allanol isel "
        "mewn gwirionedd, wedi’i osod mewn tyllau pyst agos at ei gilydd, a godwyd o gwmpas mwy o’r bryn nag a ddangosa’r cloddiau "
        "heddiw. Dim ond wrth y porth dwyreiniol y’i gwnaed erioed yn glawdd a ffos llawn. Ymddengys na orffennwyd y cynllun "
        "erioed.[[cite:mygr-guilbert]]",
        "## Yr Hyn na Chadwodd y Pridd",
        "Er ei chynlluniau gwych, ychydig iawn arall a gadwodd Moel y Gaer. Mae pridd y copa’n asidig, ac mae wedi bwyta asgwrn "
        "a bron pob gwrthrych y gellid ei ddyddio. Ni oroesodd hadau na phaill i ddweud beth a dyfai’r bobl, ac mae’r dyddiadau "
        "radiocarbon eu hunain yn llydan.[[cite:mygr-guilbert]] Mae’r tai â waliau polion, er enghraifft, yn gysylltiedig â "
        "dyddiadau sy’n rhedeg yr holl ffordd o tua 840 i 190 CC.[[cite:mygr-oswestry]] Yn ei hadeiladau y mae gwerth mawr y "
        "bryn: cynlluniau tai crwn, ysguboriau, palisau a rhagfuriau, pob cyfnod wedi’i osod yn ddigon tenau dros yr un o’i flaen "
        "i’w gwahaniaethu.[[cite:mygr-guilbert]]",
        "Mae’r cynlluniau hynny wedi teithio ymhell. Pan fydd archaeolegwyr yn y Gororau’n cymharu eu bryngaerau eu hunain "
        "heddiw, saif Moel y Gaer wrth ochr y Breiddin, Dinorben a Moel Hiraddug fel un o safleoedd yr ardal lle dysgwyd "
        "fwyaf.[[cite:mygr-oswestry]] Dangosodd ei thai crwn â waliau polion, fel y rhai a gafwyd y tu mewn i gaerau eraill na "
        "fuont dan yr aradr megis y Breiddin, y gallai adeilad sefyll ar ben bryn heb adael bron dim ôl, ac mai’r tir na "
        "theimlodd yr aradr erioed oedd y lle i chwilio amdanynt.[[cite:mygr-guilbert-wales]]",
        "## Hywel Gwynedd a Gwrthryfel Glyndŵr",
        "Wedi Oes yr Haearn aeth y bryn yn borfa dawel am ddwy fil o flynyddoedd, gyda dau eithriad.[[cite:mygr-guilbert]] Mae’r "
        "cyntaf yn perthyn i wrthryfel mawr Owain Glyndŵr. Roedd Hywel Gwynedd o Sir y Fflint yn fab i Ddafydd ap Bleddyn ap Ithel "
        "Fychan, a fu farw’n ymladd ar ochr Percy ym mrwydr Amwythig yn 1403, a chymerwyd tiroedd ei dad gan y Goron.[[cite:mygr-messham]] "
        "Daliodd Hywel ati i ymladd yn Sir y Fflint. Dywedir iddo wneud yr hen gaer ar Foel y Gaer yn ganolfan iddo, ac iddo daro "
        "ohoni ar fwrdeisiaid Seisnig y Fflint.[[cite:mygr-lineage]]",
        "Ym misoedd cyntaf 1406 aeth swyddogion Iarllaeth Caer â’r rhyfel yn ôl at y gwrthryfelwyr yn Sir y Fflint, ac mae’r "
        "cofnodion yn dweud ‘ar 6 Mawrth lladdwyd Hywel Gwynedd’.[[cite:mygr-messham]] Mae traddodiad yn dal i wŷr y Fflint ddod "
        "allan i’r bryn a’i ddienyddio yno, ar Foel y Gaer.[[cite:mygr-lineage,mygr-guilbert]] Nododd yr hanesydd J. E. Messham mai "
        "ychydig a wyddys am Hywel y tu hwnt i’r enw mawr a roddodd y stori iddo.[[cite:mygr-messham]] Fe’i cofir ar Fynydd "
        "Helygain fel un o’r gwŷr a safodd gyda Glyndŵr hyd y diwedd.",
        "## Coelcerthi, Plwm a’r Gronfa Ddŵr",
        "Daeth yr ail ddigwyddiad bedair canrif yn ddiweddarach. Ym mlynyddoedd y rhyfeloedd yn erbyn Napoleon, codwyd pâr o "
        "fframiau pren cryf ar gyfer coelcerth rybudd ar y bryn, yn barod i’w chynnau pe glaniai’r Ffrancwyr, a chafwyd eu tyllau "
        "pyst yn y cloddio.[[cite:mygr-guilbert]] O gwmpas, roedd Mynydd Helygain yn wlad mwynwyr plwm. Rhoddodd prydles o 1725 gan "
        "Syr Richard Grosvenor i’r cwmni plwm yn y Gadlys dri deg chwech a hanner o ‘feers’ o dir ‘ger Moel y Gaer’, y meer "
        "oedd hen fesur hawl mwynwr plwm ar hyd gwythïen.[[cite:mygr-gadlys]]",
        "Codwyd y gronfa ddŵr dan do yn y rhan o’r gaer a gloddiwyd, felly mae gweddill y tu mewn mewn cyflwr da o hyd, dan borfa "
        "arw ac eithin.[[cite:mygr-atlas,mygr-guilbert]] Mae llwybr cyhoeddus yn rhedeg ar hyd pen y rhagfur, a’r porth dwyreiniol "
        "wedi’i droi i mewn yw’r ffordd orau i mewn o hyd.[[cite:mygr-atlas]]",
        "## Yr Hyn a Ddysga Moel y Gaer",
        "Nid Moel y Gaer yw’r fryngaer fwyaf yng Nghymru, na’r uchaf. Ei rhodd yw iddi ddangos, fesul tŷ a fesul postyn, sut y "
        "bu Brythoniaid gogledd-ddwyrain Cymru yn byw ar fryn caerog dros y mil o flynyddoedd olaf cyn Crist: yn gyntaf pentref "
        "o dai crwn mawr y tu mewn i ffens, yna anheddiad cynlluniedig mewn rhesi y tu ôl i ragfur o garreg a phren, yna "
        "ailadeiladu olaf â chlawdd uwch a llinell allanol newydd na orffennwyd erioed.[[cite:mygr-guilbert]] Dangosodd fod y bobl "
        "a gododd gaerau o’r fath yn eu cynllunio’n ofalus, ac mae ei chynlluniau’n dal i gael eu defnyddio i esbonio bryngaerau "
        "eraill yng Nghymru a’r Gororau. Ac yn 1406 rhoddodd hen gaer eu hynafiaid gadarnle olaf i un o wŷr gwrthryfel Glyndŵr, ar yr un "
        "bryn lle bu’r Brythoniaid yn gwylio dros Ddyfrdwy ddwy fil o flynyddoedd ynghynt.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> place-breiddin.html | Y Breiddin: y fryngaer uwchben Hafren",
        "-> place-foel-fenlli.html | Moel Fenlli: bryn Benlli ym Mryniau Clwyd",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-flint-castle.html | Castell y Fflint",
        "-> place-llanymynech-hill.html | Bryn Llanymynech: caer y copr ar y ffin",
    ],
)
