"""Moel y Gaer, Llanbedr Dyffryn Clwyd: the hill fort on a spur of Moel Famau above the Vale of Clwyd, dug by W. Wynne
Ffoulkes in 1849 and by Bangor University in 2009 within Denbighshire's Heather and Hillforts project, whose inner rampart
was built of burnt and glassy waste carried up from an iron-working midden. Place id "moel-y-gaer-llanbedr", so the page
is place-moel-y-gaer-llanbedr.html (not the Rhosesmor fort, place-moel-y-gaer-rhosesmor). Hillfort batch 3 (17 December
2026), writer c.

Sources read 17 Dec 2026 (prefix mgll-): Coflein (RCAHMW) record 306900, read in the browser on Ifan's PC; Atlas of
Hillforts record WA1171; R. Karl and H. Butler, Moel y Gaer Llanbedr Dyffryn Clwyd, Excavations Summer 2009, Preliminary
Report (Bangor Studies in Archaeology Report 1, 2009), read in full; W. Wynne Ffoulkes, "Castra Clwydiana II, Moel Gaer,
part of Moel Famma", Archaeologia Cambrensis New Series I (1850), 174-181 and 186, read in full from the scanned text,
with his letter on the funding of the 1849 digs (January 1850); P. Stapleton's summary of the 1849 work in Archaeologia
Cambrensis 1909. No money sums are given (the 1849 wages are left out). Distances in miles, heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"

CITES["mgll-coflein"] = src(
    "Coflein 306900", "Coflein 306900", "Moel-y-Gaer, Hillfort; Moel y Gaer, Llanbedr (NPRN 306900)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); W. B. Horton, 2007, and T. Driver, 17 May 2010",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); W. B. Horton, 2007, a T. Driver, 17 Mai 2010",
    "A great prehistoric fortress crowning a spur of Moel Famau above the Vale of Clwyd; roughly oval, about 200 m north "
    "to south by 180 m, 2.7 ha; two lines of rampart separated by a ditch, the outer a massive drystone construction; "
    "outworks of a ditch and outer bank on the north and north-east, facing the narrow neck to the main mountain; a mass "
    "of tumbled stone sealing a single sherd of Roman pottery found in the ditch in 1849; two entrances with prominent "
    "inturns about 15 m deep, the western opening onto headlong slopes, the eastern onto the neck, where the openings in "
    "the outer ramparts are offset to make a zigzag approach; thirteen circular building platforms recorded by CPAT, "
    "which would have held great thatched roundhouses; ‘rude paving’ inside the eastern entrance in 1849; likely an "
    "important local centre, possibly the site of great assemblies or festivals. Re-surveyed for the Heather and "
    "Hillforts project by Engineering Archaeological Services, whose geophysics showed areas of intense burning near the "
    "main gateway, investigated by Prof. Raimund Karl of Bangor University in 2009.",
    "Caer gynhanesyddol fawr ar sbardun o Foel Famau uwchben Dyffryn Clwyd; hirgrwn yn fras, tua 200 m o’r gogledd i’r de "
    "wrth 180 m, 2.7 ha; dwy linell o ragfur â ffos rhyngddynt, yr allanol yn adeiladwaith sych anferth; gwaith allanol "
    "o ffos a chlawdd ar y gogledd a’r gogledd-ddwyrain, yn wynebu’r gwddf cul at y prif fynydd; cafwyd darn o grochenwaith "
    "Rhufeinig dan bentwr o gerrig yn y ffos yn 1849; dwy fynedfa â throadau i mewn amlwg tua 15 m o ddyfnder, y "
    "orllewinol yn agor ar lethrau serth, y ddwyreiniol ar y gwddf, lle mae’r bylchau yn y rhagfuriau allanol wedi’u "
    "gwrthbwyso i greu ffordd igam-ogam; tri llwyfan adeiladu crwn ar ddeg a gofnodwyd gan CPAT, a fyddai wedi dal tai "
    "crwn mawr â tho gwellt; ‘palmant garw’ y tu mewn i’r fynedfa ddwyreiniol yn 1849; canolfan leol bwysig, efallai lle "
    "cynulliadau neu wyliau mawr. Ail-arolygwyd ar gyfer prosiect Grug a Bryngaerau gan Engineering Archaeological "
    "Services, y dangosodd eu geoffiseg ardaloedd o losgi dwys ger y prif borth, a archwiliwyd gan yr Athro Raimund Karl "
    "o Brifysgol Bangor yn 2009.",
    url="https://coflein.gov.uk/en/site/306900")

CITES["mgll-atlas"] = src(
    "Atlas of Hillforts WA1171", "Atlas of Hillforts WA1171", "Moel y Gaer, Llanbedr (record WA1171)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford",
    "Atlas Bryngaerau Prydain ac Iwerddon, Prifysgol Rhydychen",
    "Contour hillfort at 345 m on a prominent west-facing spur jutting from the Clwydian massif below Moel Famau; very "
    "steep slopes on the north, south and west; about 200 m by 180 m, internal area 2.63 ha; 15 hut platforms identified; "
    "radiocarbon dating of burnt wood from the excavation to the late Bronze Age or early Iron Age; evidence of "
    "metalworking. Investigated by the Rev. Wynne Ffoulkes in 1849; part of the Heather and Hillforts Landscape "
    "Partnership Scheme of Denbighshire County Council, 2006-2011, funded by the Heritage Lottery Fund, with surveys by "
    "Engineering Archaeological Services and interpretation and visitor works; excavation by R. Karl, Bangor University, "
    "2009; scheduled monument DE010; a stream about 200 yards outside the fort.",
    "Bryngaer gyfuchlin ar 345 m ar sbardun amlwg sy’n wynebu’r gorllewin o grib Bryniau Clwyd islaw Moel Famau; llethrau "
    "serth iawn ar y gogledd, y de a’r gorllewin; tua 200 m wrth 180 m, arwynebedd mewnol 2.63 ha; 15 llwyfan cwt; "
    "dyddio radiocarbon pren llosg o’r cloddio i ddiwedd Oes yr Efydd neu ddechrau Oes yr Haearn; tystiolaeth o weithio "
    "metel. Archwiliwyd gan y Parch. Wynne Ffoulkes yn 1849; rhan o Gynllun Partneriaeth Tirwedd Grug a Bryngaerau Cyngor "
    "Sir Ddinbych, 2006-2011, a ariannwyd gan Gronfa Dreftadaeth y Loteri, ag arolygon gan Engineering Archaeological "
    "Services a gwaith dehongli a gwaith i ymwelwyr; cloddio gan R. Karl, Prifysgol Bangor, 2009; heneb gofrestredig "
    "DE010; nant tua 200 llath y tu allan i’r gaer.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1171.html")

CITES["mgll-karl"] = src(
    "Karl and Butler 2009", "Karl a Butler 2009",
    "Moel y Gaer Llanbedr Dyffryn Clwyd: Excavations, Summer 2009, Preliminary Report",
    "Raimund Karl and Hazel Butler, Bangor Studies in Archaeology Report 1, Bangor University, August 2009",
    "Raimund Karl a Hazel Butler, Bangor Studies in Archaeology Adroddiad 1, Prifysgol Bangor, Awst 2009",
    "The fort lies on a spur below Moel Famau, overlooked from the main ridge; built of local Silurian mudstone and "
    "sandstone of the Elwy Formation; two ramparts, with a third on the east, the main side of approach, and on the north, "
    "where it encloses flatter ground; the outer rampart damaged by farming in the 1980s. Wynne Ffoulkes dug about six "
    "small trenches in 1849; a bronze looped palstave and a bronze ‘axe’ said to come from the site were shown at the "
    "Ruthin meeting of the Cambrian Archaeological Association in 1854 and are now lost; Gardner (1926) described "
    "chevaux de frise, unconfirmed by later survey. Surveys by EAS for the Heather and Hillforts project in 2007 (contour "
    "survey, fifteen possible hut platforms, quarry hollows, sheep scrapes exposing burnt and vitrified rampart) and 2008 "
    "(geophysics: a possible paved path into the fort and a large anomaly in the northern rampart). Excavation 20 July to "
    "18 August 2009 of two trenches, within about 200 square metres, near the north-east corner of the inner rampart, as "
    "a field school for students of Bangor and Vienna and a community project with local volunteers. Results: a dump "
    "rampart with an external drystone facing, about 4 m wide and once 2 to 3 m high; the facing would have stood perhaps "
    "3 to 5 decades before collapsing; single phase, never repaired; no earlier entrance here; the burnt and partly "
    "vitrified stone was not burnt in place but dumped from elsewhere, probably from an iron-smelting midden, and placed "
    "deliberately as a founding deposit north of the eastern entrance, continuing a late Bronze Age custom; no pottery and "
    "no bone (acid soil); the inner rampart speculatively of the 7th to 5th centuries BC, pending radiocarbon dating of "
    "eight charcoal samples; multivallation suggests a later Iron Age phase for the outer ramparts.",
    "Saif y gaer ar sbardun islaw Moel Famau, a’r brif grib yn edrych i lawr arni; o garreg leol, cerrig llaid a thywodfaen "
    "Silwraidd Ffurfiant Elwy; dau ragfur, â thrydydd ar y dwyrain, prif ochr y dynesu, ac ar y gogledd, lle mae’n amgáu "
    "tir mwy gwastad; difrodwyd y rhagfur allanol gan ffermio yn y 1980au. Cloddiodd Wynne Ffoulkes tua chwe ffos fach yn "
    "1849; dangoswyd palstaf efydd â dolen a ‘bwyell’ efydd y dywedid eu bod o’r safle yng nghyfarfod Rhuthun Cymdeithas "
    "Hynafiaethau Cymru yn 1854, ac maent ar goll; disgrifiodd Gardner (1926) feini rhwystr, heb eu cadarnhau gan arolwg "
    "diweddarach. Arolygon gan EAS i brosiect Grug a Bryngaerau yn 2007 (arolwg cyfuchlin, pymtheg llwyfan cwt posibl, pantiau "
    "chwarel, crafiadau defaid yn dangos rhagfur llosg a gwydrog) a 2008 (geoffiseg: llwybr palmantog posibl i’r gaer ac "
    "anomaledd mawr yn y rhagfur gogleddol). Cloddio 20 Gorffennaf i 18 Awst 2009, dwy ffos o fewn tua 200 metr sgwâr, ger "
    "cornel ogledd-ddwyreiniol y rhagfur mewnol, yn ysgol maes i fyfyrwyr Bangor a Fienna ac yn brosiect cymunedol â "
    "gwirfoddolwyr lleol. Canlyniadau: rhagfur tomen ag wyneb sych allanol, tua 4 m o led a 2 i 3 m o uchder gynt; byddai’r "
    "wyneb wedi sefyll 3 i 5 degawd efallai cyn syrthio; un cyfnod, heb ei drwsio; dim mynedfa gynharach yma; ni losgwyd y "
    "garreg losg a rhannol wydrog yn ei lle ond ei dympio o rywle arall, o domen mwyndoddi haearn mae’n debyg, a’i gosod yn "
    "fwriadol yn offrwm sefydlu i’r gogledd o’r fynedfa ddwyreiniol, gan barhau arfer o ddiwedd Oes yr Efydd; dim "
    "crochenwaith na dim asgwrn (pridd asidig); y rhagfur mewnol o’r 7fed i’r 5ed ganrif CC efallai, hyd nes dyddio wyth "
    "sampl siarcol; mae’r cloddiau lluosog yn awgrymu cyfnod diweddarach yn Oes yr Haearn i’r rhagfuriau allanol.",
    url="https://www.bangor.ac.uk/history-philosophy-and-social-sciences/research/history/archaeology/documents/BSIAR1.pdf")

CITES["mgll-ffoulkes"] = src(
    "Wynne Ffoulkes, Arch. Camb. 1850", "Wynne Ffoulkes, Arch. Camb. 1850",
    "Castra Clwydiana, No. II: Moel Gaer, part of Moel Famma",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis, New Series, vol. I (1850), 174-181 and 186; Internet Archive",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis, Cyfres Newydd, cyf. I (1850), 174-181 a 186; Internet Archive",
    "Moel Gaer lies about a mile and a quarter north of Moel Fenlli and about four miles from Ruthin, juts westward from "
    "Moel Famma ‘like a promontory’, and can be attacked only from the east along a narrow neck, where a third agger is "
    "added; the inner area about 500 feet east to west and 600 feet north to south; a gate on the west and another on "
    "the east, with a paved roadway of flat stones six to twelve inches long through the inner rampart; flat-bottomed "
    "trenches with upright sides, which he likened to those Caesar describes; under about three and a half feet of stone "
    "in the trench by the outer opening, ‘a piece of Roman pottery, well fabricated, and of a deep red colour, with the "
    "remains of a glaze upon it’; a cut in the north-west rampart showed ‘a quantity of stone roughly laid together, "
    "forming a sort of wall’ down its centre, while the outer rampart was ‘merely an earthwork’; on a natural mound by the "
    "inner rampart, soil and rock ‘so thoroughly burnt as to look … like brick-earth’, where ‘a rustic assured me that … "
    "two iron balls had been picked up some years ago’; ashes boxed in by three stones under a fourth; great quantities "
    "of burnt oak and the burnt stool of an oak tree two feet six inches by three feet six inches; ‘Moel’ names a hill "
    "without trees; eight days’ work. Page 186: Moel Gaer showed a different character from Moel Fenlli and Moel Arthur, "
    "and Pen y Cloddiau is the most remarkable encampment in the whole chain.",
    "Saif Moel Gaer tua milltir a chwarter i’r gogledd o Foel Fenlli a thua phedair milltir o Ruthun, yn ymestyn i’r "
    "gorllewin o Foel Famau ‘fel pentir’, ac ni ellir ymosod arni ond o’r dwyrain ar hyd gwddf cul, lle ychwanegwyd "
    "trydydd clawdd; y tu mewn tua 500 troedfedd o’r dwyrain i’r gorllewin a 600 troedfedd o’r gogledd i’r de; porth ar y "
    "gorllewin ac un arall ar y dwyrain, â ffordd o gerrig gwastad chwech i ddeuddeg modfedd o hyd drwy’r rhagfur mewnol; "
    "ffosydd gwaelod gwastad ag ochrau unionsyth, a gymharodd â rhai Cesar; dan tua thair troedfedd a hanner o gerrig yn y "
    "ffos wrth y bwlch allanol, darn o grochenwaith Rhufeinig, wedi’i wneud yn dda, yn goch dwfn, ag olion gwydredd; "
    "dangosodd toriad yn y rhagfur gogledd-orllewinol gerrig wedi’u gosod yn fras fel math o fur i lawr ei ganol, a’r "
    "rhagfur allanol yn ddim ond gwaith pridd; ar dwmpath naturiol wrth y rhagfur mewnol, pridd a chraig wedi’u llosgi "
    "cymaint nes edrych fel pridd brics, lle dywedodd gwladwr wrtho i ddwy belen haearn gael eu codi rai blynyddoedd "
    "ynghynt; lludw wedi’i amgáu gan dri maen dan bedwerydd; llawer iawn o dderw llosg a bôn llosg derwen ddwy droedfedd a "
    "hanner wrth dair troedfedd a hanner; mae ‘Moel’ yn enwi bryn heb goed; wyth diwrnod o waith. Tudalen 186: roedd "
    "natur Moel Gaer yn wahanol i Foel Fenlli a Moel Arthur, a Phen y Cloddiau yw’r gwersyll hynotaf yn yr holl gadwyn.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1850-07_1_3")

CITES["mgll-letter"] = src(
    "Wynne Ffoulkes, letter, 1850", "Wynne Ffoulkes, llythyr, 1850", "Correspondence: the Clwydian camps",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis, New Series, no. I (January 1850), 66-67; Internet Archive",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis, Cyfres Newydd, rhif I (Ionawr 1850), 66-67; Internet Archive",
    "A subscription, with a small addition of his own, let him employ five men digging for four weeks, during which Moel "
    "Fenlli, Moel Gaer and Moel Arthur were visited in turn, ‘the two last with little or no success’; the thanks of the "
    "Association were due to such liberality.",
    "Galluogodd tanysgrifiad, ag ychydig ychwanegol ganddo’i hun, iddo gyflogi pum dyn i gloddio am bedair wythnos, pan "
    "ymwelwyd â Moel Fenlli, Moel Gaer a Moel Arthur yn eu tro, ‘y ddwy olaf heb fawr ddim llwyddiant’; roedd diolch y "
    "Gymdeithas yn ddyledus am y fath haelioni.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1850-01_1_1")

LONG["moel-y-gaer-llanbedr"] = dict(
    en=[
        "Moel y Gaer, the bare hill of the fort, crowns a spur that juts out westward from Moel Famau, the highest summit of "
        "the Clwydian Range, above the village of Llanbedr Dyffryn Clwyd and the Vale of Clwyd. Its double ring of ramparts "
        "encloses almost seven acres. It was dug in 1849, one of the first forts of the Clwydian Range to be opened with a "
        "spade, and again in 2009, when the archaeologists found that its inner rampart had been built from burnt and glassy waste "
        "carried up the hill from an iron-working site. The builders had put the fire of the forge into the walls of their "
        "fort.[[cite:mgll-coflein,mgll-ffoulkes,mgll-karl]]",
        "|| Where | Llanbedr Dyffryn Clwyd, Denbighshire, on a spur of Moel Famau[[cite:mgll-coflein]]",
        "|| Height | 345 metres (about 1,130 feet) above the sea[[cite:mgll-atlas]]",
        "|| The fort | Oval, about 200 metres by 180 metres (220 by 200 yards), some 2.7 hectares (almost 7 acres)[[cite:mgll-coflein]]",
        "|| Digs | W. Wynne Ffoulkes, 1849; Bangor University, 2009[[cite:mgll-ffoulkes,mgll-karl]]",
        "|| Age | Inner rampart built in the late Bronze Age or early Iron Age[[cite:mgll-atlas,mgll-karl]]",
        "|| Protected | Scheduled ancient monument DE010[[cite:mgll-atlas]]",
        "## A Spur Below Moel Famau",
        "The Clwydian Range runs north towards the sea at Prestatyn, and along its crest the Britons built a "
        "chain of hill forts: Foel Fenlli, Moel y Gaer, Moel Arthur, Penycloddiau and others further north. Moel y Gaer stands "
        "a mile and a quarter north of Foel Fenlli and about four miles from Ruthin. Unlike most of its neighbours it does "
        "not sit on the main ridge. It sits lower down, on a spur that pushes out towards the vale, and the whole fort is "
        "overlooked from the summit of Moel Famau above it.[[cite:mgll-ffoulkes,mgll-karl]]",
        "W. Wynne Ffoulkes, who dug here in 1849, described how it ‘juts out westward towards the vale like a promontory’. "
        "Its slopes are very steep on the north, south and west. The only side open to attack is the east, where a narrow "
        "neck of land, itself steep on either side, joins it to the mountain. Everything in the plan of the fort follows from "
        "that one weak side.[[cite:mgll-ffoulkes,mgll-atlas]]",
        "The hill is made of the local rock of the range, thin beds of mudstone, siltstone and sandstone, and every part of "
        "the fort was built from it. The ramparts were raised mostly from stone quarried on the spot, and quarry hollows can "
        "still be seen along the inside of the northern rampart where the builders dug it out.[[cite:mgll-karl]]",
        "## The Shape of the Fort",
        "The fort is roughly oval, about 200 metres from north to south and 180 metres across, with an area of some 2.7 "
        "hectares, almost seven acres. Two lines of rampart, with a ditch between them, run right round it. The Royal "
        "Commission describes the outer rampart as a massive drystone construction, and the inner was probably built the "
        "same way. On the east and north, where the ground is gentlest, a third line was added: a ditch with an outer bank, "
        "which on the north swings out to take in a stretch of flatter ground that would otherwise have given an enemy a "
        "foothold.[[cite:mgll-coflein,mgll-karl,mgll-ffoulkes]]",
        "There are two gates, and both are strongly built, with the rampart ends turned inwards for about 15 metres (50 feet) "
        "to make a long passage. The western gate opens onto slopes so steep that few could have climbed them under attack. "
        "The eastern gate faces the neck of land, and here the openings in the outer ramparts were set off to one side of "
        "each other, so that anyone coming in had to follow a zigzag path, turning again and again under the defenders’ "
        "eyes.[[cite:mgll-coflein]]",
        "## Homes on the Hill",
        "The inside of the fort is uneven, but on it the surveyors have found the levelled platforms of the houses. The "
        "Clwyd-Powys Archaeological Trust recorded thirteen round building platforms, and the survey of 2007 counted fifteen "
        "possible ones, most of them on the western slope of the interior. Each would have held a great round house with a "
        "thatched roof. The Royal Commission judges that Moel y Gaer was probably an important local centre, perhaps the place "
        "where the people of the district gathered for great assemblies or festivals.[[cite:mgll-coflein,mgll-atlas,mgll-karl]]",
        "There is no spring inside the ramparts. Ffoulkes noted that the nearest good water was a strong spring of clear "
        "water about halfway down the western side of the hill, below the western gate, from which the people of the "
        "neighbourhood still drew their water in his day.[[cite:mgll-ffoulkes]]",
        "## Who First Dug Moel y Gaer?",
        "In the autumn of 1849 W. Wynne Ffoulkes set out to examine the forts of the Clwydian "
        "Range for the young Cambrian Archaeological Association. A subscription, with a little added from his own pocket, paid for five men to dig for four "
        "weeks, and in that time he worked his way along the range from Foel Fenlli to Moel y Gaer and then Moel Arthur, "
        "until the money ran out and the weather turned cold. He published his findings the next year under the title "
        "Castra Clwydiana, the camps of Clwyd.[[cite:mgll-letter,mgll-ffoulkes]]",
        "At Moel y Gaer his men worked for about eight days and opened about six small trenches. He found the trenches by "
        "the ramparts to have flat bottoms and upright sides, which reminded him of the trenches Julius Caesar described. "
        "Cutting into the rampart on the north-west, he found a core of stone ‘roughly laid together, forming a sort of "
        "wall’, carried down to the foundation, while the outermost rampart on the east was ‘merely an earthwork’ of loam, "
        "gravel and sand.[[cite:mgll-ffoulkes,mgll-karl]]",
        "His one find of note came from the trench by the outer gap on the east. Under about three and a half feet of stone, "
        "lying among ashes on the rock, was ‘a piece of Roman pottery, well fabricated, and of a deep red colour, with the "
        "remains of a glaze upon it’, but too rotten to show what kind of vessel it had been. Through the inner gate on the "
        "east he uncovered a rough pavement of flat stones six to twelve inches long, the old road into the fort.[[cite:mgll-ffoulkes,mgll-coflein]]",
        "Ffoulkes found two puzzles that would wait 160 years for an answer. By the inner rampart, north of the eastern gate, "
        "the soil and splintered rock were ‘so thoroughly burnt as to look, when fresh turned up, like brick-earth’, and a "
        "countryman told him that two iron balls had been picked up there some years before. He could not explain the "
        "burning. And all over the interior his trenches turned up great quantities of burnt oak, including the stool of an "
        "oak tree burnt where it grew. He concluded that the hill had once been wooded, and that the name ‘Moel’, a bare "
        "hill, must have come after the trees were cleared.[[cite:mgll-ffoulkes,mgll-karl]]",
        "-> place-foel-fenlli.html | Foel Fenlli, the fort Ffoulkes dug first",
        "## Bronze From the Hill",
        "Other finds were reported in the years after the dig. A bronze looped palstave, a kind of early axe, and another "
        "bronze ‘axe’ said to come from the hill were shown to the Cambrian Archaeological Association when it met at Ruthin "
        "in 1854. Both have since been lost. If they did come from Moel y Gaer, they show that people were using the hilltop "
        "in the late Bronze Age, before the first rampart rose.[[cite:mgll-karl]]",
        "## The Heather and Hillforts Project",
        "For a century and a half after Ffoulkes nobody dug at Moel y Gaer. Then, between 2006 and 2011, Denbighshire County "
        "Council ran the Heather and Hillforts Landscape Partnership Scheme, funded by the Heritage Lottery Fund, to care for "
        "the heather moorland and the hill forts of the Clwydian Range and help people to understand them. Moel y Gaer was one "
        "of its forts.[[cite:mgll-atlas]]",
        "Engineering Archaeological Services made a full contour survey of the fort in 2007, finding the hut platforms and "
        "quarry hollows. They also noticed that sheep, scraping shelters into the north-eastern corner of the inner rampart, "
        "had laid bare burnt and partly glassy stone, the same burning Ffoulkes had seen. In 2008 a geophysical survey with "
        "local volunteers picked out what may be a paved road into the fort, just where Ffoulkes had found his pavement, and "
        "a large anomaly inside the northern rampart. The sheep scrapes needed repair, and the questions needed answers.[[cite:mgll-karl,mgll-coflein]]",
        "## The Dig of 2009",
        "So from 20 July to 18 August 2009 a team from Bangor University, led by Raimund Karl with Hazel Butler, dug two "
        "trenches in the damaged corner of the inner rampart, keeping within about 200 square metres as the scheduled "
        "monument consent allowed. It was a field school for students from Bangor and from the University of Vienna, and a "
        "community dig in which local volunteers learned to excavate. When the work was done the trenches were filled in and "
        "the rampart made good.[[cite:mgll-karl]]",
        "The rampart turned out to be a bank of loose rubble, about 4 metres (13 feet) wide, faced on the outside with a "
        "drystone wall that leaned back against the bank. It had once stood at least 2 metres high, and perhaps 3. Its stone "
        "face was not finely built, and the diggers judged that it might have stood for thirty to fifty years before it "
        "slumped; in one trench they found it fallen almost to its foundation. The rampart was built in one go and never "
        "repaired.[[cite:mgll-karl]]",
        "## A Rampart Built From Fire",
        "The great surprise lay inside the bank. Its core was made of stone so fiercely burnt that some of it had melted into "
        "a light, bubbly, glassy slag. For a long time burnt and glassy ramparts like this had been read as the mark of a "
        "great fire that destroyed a fort. Here that reading failed. The ground beneath the rampart, the stone facing and the "
        "ground outside showed no sign of heat at all, and the line between the burnt core and the natural rock below was "
        "sharp. The stone had been burnt somewhere else and then carried to the hill and piled into the bank.[[cite:mgll-karl]]",
        "The slag looked like waste from smelting iron, and since there was no sign of iron-working on the hill, the team "
        "concluded that the material came from a smelting midden somewhere else and was brought up deliberately. They read it "
        "as a founding deposit: when the people built the rampart that marked out their new home, they set into it the "
        "debris of their forge, perhaps to give the boundary a protective power and to mark the place as theirs. It lay just "
        "north of the eastern gate, the same place where farmers of the late Bronze Age had laid metalworking debris in the "
        "ditches of their settlements. The custom ran on into the Iron Age at Moel y Gaer.[[cite:mgll-karl]]",
        "The dig settled the old questions too. There had been no earlier gateway in that corner, as the surveyors had "
        "wondered, and no fire had swept the rampart. Ffoulkes’s burnt ‘brick-earth’ was the forge waste built into the "
        "bank.[[cite:mgll-karl]]",
        "The finding reaches beyond this one hill. Burnt and glassy stone turns up in hill fort ramparts across Britain, and "
        "it has often been taken as proof that those forts were stormed and set on fire. Karl and Butler argued that Moel y "
        "Gaer calls that reading into question: many such ramparts may instead have been built from stone that was burnt "
        "elsewhere and laid into the bank on purpose. Offerings placed at the founding of a settlement are known across Iron "
        "Age Europe, but Karl and Butler knew of none where metalworking waste had been used to build part of a rampart.[[cite:mgll-karl]]",
        "## How Old Is Moel y Gaer?",
        "The trenches gave no pottery at all, and no bone, because the acid soil of the hill dissolves bone completely. That "
        "absence fitted an early date, for the early Iron Age in Wales used very little pottery. The diggers took eight "
        "samples of charcoal, most from the burnt turf beneath the rampart, and suggested that the inner rampart was raised "
        "between the seventh and the fifth centuries BC. The radiocarbon dating of the burnt wood has since placed it in the "
        "late Bronze Age or early Iron Age.[[cite:mgll-karl,mgll-atlas]]",
        "That makes the inner ring the first fort on the spur. Forts with several lines of rampart usually belong to the "
        "middle or later Iron Age, so the outer banks and the zigzag eastern gate were probably added later, as the fort grew "
        "into the great double-ringed stronghold that stands today. Ffoulkes’s red Roman sherd, sealed under tumbled stone in "
        "the ditch, hints that the place was still known and used in the Roman centuries.[[cite:mgll-karl,mgll-coflein]]",
        "## Neighbours Along the Range",
        "Moel y Gaer belongs to one of the finest groups of hill forts in Britain. Foel Fenlli stands a mile and a quarter to "
        "the south; to the north lie Moel Arthur and Penycloddiau, which Ffoulkes called ‘the most remarkable encampment in "
        "the whole chain’. Ffoulkes saw that Moel y Gaer was built differently from Foel Fenlli and Moel Arthur, with its "
        "stone-cored ramparts and flat-bottomed trenches. Another Moel y Gaer stands at Rhosesmor on Halkyn Mountain, a "
        "separate fort, and Ruthin with its castle lies in the vale below.[[cite:mgll-ffoulkes,mgll-karl]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor, a different fort of the same name",
        "-> place-ruthin-castle.html | Ruthin Castle, in the vale below",
        "Moel y Gaer is a fort of the first Iron Age farmers of the Vale of Clwyd, raised on a spur of Moel Famau with the waste "
        "of their forges built into its heart, widened over the centuries into a double-ringed stronghold, and still known "
        "when Rome came. It was among the first forts of the range to be dug, in 1849, and in 2009 it showed that a glassy "
        "rampart can be a builder’s offering rather than the scar of a siege. The rampart on the spur keeps the "
        "work of its builders to this day.[[cite:mgll-ffoulkes,mgll-karl,mgll-atlas]]",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Mae Moel y Gaer yn coroni sbardun sy’n ymestyn i’r gorllewin o Foel Famau, copa uchaf Bryniau Clwyd, uwchben pentref "
        "Llanbedr Dyffryn Clwyd a Dyffryn Clwyd. Mae ei chylch dwbl o ragfuriau’n amgáu bron i saith erw. Cloddiwyd hi yn 1849, "
        "un o’r caerau cyntaf ar Fryniau Clwyd i’w hagor â rhaw, ac eto yn 2009, pan gafodd yr archaeolegwyr fod ei rhagfur "
        "mewnol wedi’i godi o wastraff llosg a gwydrog a gludwyd i fyny’r bryn o safle gweithio haearn. Roedd yr adeiladwyr "
        "wedi rhoi tân yr efail ym muriau eu caer.[[cite:mgll-coflein,mgll-ffoulkes,mgll-karl]]",
        "|| Ble | Llanbedr Dyffryn Clwyd, Sir Ddinbych, ar sbardun o Foel Famau[[cite:mgll-coflein]]",
        "|| Uchder | 345 metr (tua 1,130 troedfedd) uwch y môr[[cite:mgll-atlas]]",
        "|| Y gaer | Hirgrwn, tua 200 metr wrth 180 metr (220 wrth 200 llath), rhyw 2.7 hectar (bron i 7 erw)[[cite:mgll-coflein]]",
        "|| Cloddio | W. Wynne Ffoulkes, 1849; Prifysgol Bangor, 2009[[cite:mgll-ffoulkes,mgll-karl]]",
        "|| Oed | Codwyd y rhagfur mewnol ar ddiwedd Oes yr Efydd neu ddechrau Oes yr Haearn[[cite:mgll-atlas,mgll-karl]]",
        "|| Gwarchodaeth | Heneb gofrestredig DE010[[cite:mgll-atlas]]",
        "## Sbardun Islaw Moel Famau",
        "Mae Bryniau Clwyd yn rhedeg i’r gogledd tua’r môr ym Mhrestatyn, ac ar hyd eu crib cododd y Brythoniaid "
        "gadwyn o fryngaerau: Foel Fenlli, Moel y Gaer, Moel Arthur, Penycloddiau ac eraill ymhellach i’r gogledd. Saif Moel y "
        "Gaer filltir a chwarter i’r gogledd o Foel Fenlli a thua phedair milltir o Ruthun. Yn wahanol i’r rhan fwyaf o’i "
        "chymdogion nid yw’n eistedd ar y brif grib. Mae’n eistedd yn is, ar sbardun sy’n gwthio allan tua’r dyffryn, ac mae "
        "copa Moel Famau uwch ei phen yn edrych i lawr ar y gaer gyfan.[[cite:mgll-ffoulkes,mgll-karl]]",
        "Disgrifiodd W. Wynne Ffoulkes, a gloddiodd yma yn 1849, sut y mae’n ymestyn i’r gorllewin tua’r dyffryn ‘fel pentir’. "
        "Mae ei llethrau’n serth iawn ar y gogledd, y de a’r gorllewin. Yr unig ochr sy’n agored i ymosodiad yw’r dwyrain, lle "
        "mae gwddf cul o dir, sy’n serth ar y naill ochr a’r llall, yn ei chysylltu â’r mynydd. Mae popeth yng nghynllun y "
        "gaer yn deillio o’r un ochr wan honno.[[cite:mgll-ffoulkes,mgll-atlas]]",
        "Mae’r bryn wedi’i wneud o graig leol y bryniau, haenau tenau o gerrig llaid, carreg silt a thywodfaen, a chodwyd pob "
        "rhan o’r gaer ohoni. Codwyd y rhagfuriau gan mwyaf o gerrig a chwarelwyd yn y fan a’r lle, a gellir gweld pantiau "
        "chwarel o hyd ar hyd tu mewn y rhagfur gogleddol lle’u cloddiodd yr adeiladwyr.[[cite:mgll-karl]]",
        "## Siâp y Gaer",
        "Mae’r gaer yn hirgrwn yn fras, tua 200 metr o’r gogledd i’r de a 180 metr ar draws, ag arwynebedd o ryw 2.7 hectar, "
        "bron i saith erw. Mae dwy linell o ragfur, â ffos rhyngddynt, yn rhedeg yr holl ffordd o’i chwmpas. Mae’r Comisiwn "
        "Brenhinol yn disgrifio’r rhagfur allanol fel adeiladwaith sych anferth, ac mae’n debyg i’r mewnol gael ei godi’r un "
        "ffordd. Ar y dwyrain a’r gogledd, lle mae’r tir fwyaf graddol, ychwanegwyd trydedd linell: ffos â chlawdd allanol, "
        "sydd ar y gogledd yn troi allan i gynnwys darn o dir mwy gwastad a fyddai fel arall wedi rhoi troedle i elyn.[[cite:mgll-coflein,mgll-karl,mgll-ffoulkes]]",
        "Mae dau borth, a’r ddau wedi’u codi’n gryf, â phennau’r rhagfur wedi’u troi i mewn am tua 15 metr (50 troedfedd) i "
        "wneud tramwyfa hir. Mae’r porth gorllewinol yn agor ar lethrau mor serth fel mai ychydig a allai fod wedi’u dringo dan "
        "ymosodiad. Mae’r porth dwyreiniol yn wynebu’r gwddf o dir, ac yma gosodwyd y bylchau yn y rhagfuriau allanol i’r naill "
        "ochr i’w gilydd, fel y bu’n rhaid i bawb a ddeuai i mewn ddilyn llwybr igam-ogam, gan droi dro ar ôl tro dan lygaid "
        "yr amddiffynwyr.[[cite:mgll-coflein]]",
        "## Cartrefi ar y Bryn",
        "Mae tu mewn y gaer yn anwastad, ond arno mae’r arolygwyr wedi cael llwyfannau gwastad y tai. Cofnododd Ymddiriedolaeth "
        "Archaeolegol Clwyd-Powys dri llwyfan adeiladu crwn ar ddeg, a chyfrifodd arolwg 2007 bymtheg posibl, y rhan fwyaf ar "
        "lethr gorllewinol y tu mewn. Byddai pob un wedi dal tŷ crwn mawr â tho gwellt. Barn y Comisiwn Brenhinol yw bod Moel y "
        "Gaer yn ganolfan leol bwysig, efallai’r lle y casglai pobl yr ardal ar gyfer cynulliadau neu wyliau mawr.[[cite:mgll-coflein,mgll-atlas,mgll-karl]]",
        "Nid oes ffynnon y tu mewn i’r rhagfuriau. Nododd Ffoulkes mai’r dŵr da agosaf oedd ffynnon gref o ddŵr gloyw tua "
        "hanner ffordd i lawr ochr orllewinol y bryn, islaw’r porth gorllewinol, y tynnai pobl y gymdogaeth eu dŵr ohoni o hyd "
        "yn ei ddydd ef.[[cite:mgll-ffoulkes]]",
        "## Pwy a Gloddiodd Foel y Gaer Gyntaf?",
        "Yn hydref 1849 aeth W. Wynne Ffoulkes ati i archwilio caerau Bryniau Clwyd ar ran "
        "Cymdeithas Hynafiaethau Cymru, a oedd yn ifanc bryd hynny. Talodd tanysgrifiad, ag ychydig ychwanegol o’i boced ei hun, i bum dyn gloddio am bedair "
        "wythnos, ac yn yr amser hwnnw gweithiodd ar hyd y bryniau o Foel Fenlli i Foel y Gaer ac yna Moel Arthur, nes i’r "
        "arian ddod i ben ac i’r tywydd droi’n oer. Cyhoeddodd ei ganfyddiadau y flwyddyn wedyn dan y teitl Castra Clwydiana, "
        "gwersylloedd Clwyd.[[cite:mgll-letter,mgll-ffoulkes]]",
        "Ym Moel y Gaer bu ei ddynion yn gweithio am tua wyth diwrnod gan agor tua chwe ffos fach. Cafodd fod gan y ffosydd "
        "wrth y rhagfuriau waelodion gwastad ac ochrau unionsyth, a’i hatgoffodd o’r ffosydd a ddisgrifiodd Iŵl Cesar. Wrth "
        "dorri i mewn i’r rhagfur ar y gogledd-orllewin, cafodd graidd o gerrig wedi’u gosod yn fras fel math o fur, yn mynd i "
        "lawr i’r sylfaen, tra oedd y rhagfur allanol ar y dwyrain yn ddim ond gwaith pridd o lôm, graean a thywod.[[cite:mgll-ffoulkes,mgll-karl]]",
        "Daeth ei un darganfyddiad o bwys o’r ffos wrth y bwlch allanol ar y dwyrain. Dan tua thair troedfedd a hanner o "
        "gerrig, yn gorwedd ymhlith lludw ar y graig, roedd darn o grochenwaith Rhufeinig, wedi’i wneud yn dda, yn goch dwfn, "
        "ag olion gwydredd arno, ond yn rhy bwdr i ddangos pa fath o lestr ydoedd. Drwy’r porth mewnol ar y dwyrain datgelodd "
        "balmant garw o gerrig gwastad chwech i ddeuddeg modfedd o hyd, yr hen ffordd i mewn i’r gaer.[[cite:mgll-ffoulkes,mgll-coflein]]",
        "Cafodd Ffoulkes ddau ddirgelwch a fyddai’n aros 160 o flynyddoedd am ateb. Wrth y rhagfur mewnol, i’r gogledd o’r "
        "porth dwyreiniol, roedd y pridd a’r graig hollt wedi’u llosgi cymaint nes edrych, o’u troi’n ffres, fel pridd brics, a "
        "dywedodd gwladwr wrtho i ddwy belen haearn gael eu codi yno rai blynyddoedd ynghynt. Ni allai esbonio’r llosgi. A "
        "thrwy’r tu mewn i gyd cododd ei ffosydd lawer iawn o dderw llosg, gan gynnwys bôn derwen a losgwyd lle tyfodd. Daeth "
        "i’r casgliad fod coed ar y bryn unwaith, ac mai wedi clirio’r coed y daeth yr enw ‘Moel’, bryn noeth.[[cite:mgll-ffoulkes,mgll-karl]]",
        "-> place-foel-fenlli.html | Foel Fenlli, y gaer a gloddiodd Ffoulkes gyntaf",
        "## Efydd o’r Bryn",
        "Adroddwyd am ddarganfyddiadau eraill yn y blynyddoedd wedi’r cloddio. Dangoswyd palstaf efydd â dolen, math o fwyell "
        "gynnar, a ‘bwyell’ efydd arall y dywedid eu bod o’r bryn i Gymdeithas Hynafiaethau Cymru pan gyfarfu yn Rhuthun yn "
        "1854. Mae’r ddwy ar goll ers hynny. Os o Foel y Gaer y daethant, maent yn dangos bod pobl yn defnyddio’r copa ar "
        "ddiwedd Oes yr Efydd, cyn i’r rhagfur cyntaf godi.[[cite:mgll-karl]]",
        "## Prosiect Grug a Bryngaerau",
        "Am ganrif a hanner wedi Ffoulkes ni chloddiodd neb ym Moel y Gaer. Yna, rhwng 2006 a 2011, cynhaliodd Cyngor Sir "
        "Ddinbych Gynllun Partneriaeth Tirwedd Grug a Bryngaerau, a ariannwyd gan Gronfa Dreftadaeth y Loteri, i ofalu am "
        "rostir grug a bryngaerau Bryniau Clwyd a helpu pobl i’w deall. Roedd Moel y Gaer yn un o’i chaerau.[[cite:mgll-atlas]]",
        "Gwnaeth Engineering Archaeological Services arolwg cyfuchlin llawn o’r gaer yn 2007, gan gael y llwyfannau cytiau a’r "
        "pantiau chwarel. Sylwasant hefyd fod defaid, wrth grafu cysgodfeydd yng nghornel ogledd-ddwyreiniol y rhagfur mewnol, "
        "wedi dinoethi carreg losg a rhannol wydrog, yr un llosgi ag a welodd Ffoulkes. Yn 2008 dangosodd arolwg geoffisegol "
        "gyda gwirfoddolwyr lleol yr hyn a allai fod yn ffordd balmantog i’r gaer, yn union lle cafodd Ffoulkes ei balmant, ac "
        "anomaledd mawr y tu mewn i’r rhagfur gogleddol. Roedd angen trwsio crafiadau’r defaid, ac roedd angen atebion i’r "
        "cwestiynau.[[cite:mgll-karl,mgll-coflein]]",
        "## Cloddio 2009",
        "Felly o 20 Gorffennaf hyd 18 Awst 2009 cloddiodd tîm o Brifysgol Bangor, dan arweiniad Raimund Karl gyda Hazel Butler, "
        "ddwy ffos yng nghornel ddifrodedig y rhagfur mewnol, gan gadw o fewn tua 200 metr sgwâr fel y caniatâi’r caniatâd heneb "
        "gofrestredig. Roedd yn ysgol maes i fyfyrwyr o Fangor ac o Brifysgol Fienna, ac yn gloddio cymunedol lle dysgodd "
        "gwirfoddolwyr lleol gloddio. Pan orffennwyd y gwaith llenwyd y ffosydd ac adferwyd y rhagfur.[[cite:mgll-karl]]",
        "Daeth i’r amlwg mai clawdd o rwbel rhydd oedd y rhagfur, tua 4 metr (13 troedfedd) o led, ag wyneb allanol o fur sych "
        "a bwysai’n ôl yn erbyn y clawdd. Safai unwaith o leiaf 2 fetr o uchder, ac efallai 3. Nid oedd ei wyneb cerrig wedi’i "
        "godi’n gain, a barnodd y cloddwyr y gallai fod wedi sefyll am ddeg ar hugain i hanner can mlynedd cyn llithro; mewn un "
        "ffos cawsant ef wedi syrthio bron i’w sylfaen. Codwyd y rhagfur ar un tro ac ni chafodd ei drwsio erioed.[[cite:mgll-karl]]",
        "## Rhagfur a Godwyd o Dân",
        "Roedd y syndod mawr y tu mewn i’r clawdd. Roedd ei graidd wedi’i wneud o garreg wedi’i llosgi mor ffyrnig nes i beth "
        "ohoni doddi’n slag gwydrog, ysgafn, llawn swigod. Am amser hir darllenid rhagfuriau llosg a gwydrog fel hyn fel ôl tân "
        "mawr a ddinistriodd gaer. Yma methodd y darlleniad hwnnw. Nid oedd y tir dan y rhagfur, yr wyneb cerrig na’r tir y tu "
        "allan yn dangos unrhyw arwydd o wres o gwbl, ac roedd y ffin rhwng y craidd llosg a’r graig naturiol oddi tano’n "
        "finiog. Llosgwyd y garreg yn rhywle arall a’i chario wedyn i’r bryn a’i phentyrru yn y clawdd.[[cite:mgll-karl]]",
        "Edrychai’r slag fel gwastraff mwyndoddi haearn, a chan nad oedd arwydd o weithio haearn ar y bryn, daeth y tîm i’r "
        "casgliad i’r deunydd ddod o domen fwyndoddi yn rhywle arall a’i ddwyn i fyny’n fwriadol. Darllenasant ef fel offrwm "
        "sefydlu: pan gododd y bobl y rhagfur a nodai eu cartref newydd, gosodasant ynddo weddillion eu gefail, efallai i roi "
        "grym gwarchodol i’r ffin ac i nodi’r lle’n eiddo iddynt. Gorweddai ychydig i’r gogledd o’r porth dwyreiniol, yr un man "
        "lle gosodai ffermwyr diwedd Oes yr Efydd wastraff gweithio metel yn ffosydd eu haneddiadau. Parhaodd yr arfer i Oes yr "
        "Haearn ym Moel y Gaer.[[cite:mgll-karl]]",
        "Setlodd y cloddio’r hen gwestiynau hefyd. Nid oedd porth cynharach yn y gornel honno, fel y tybiai’r arolygwyr, ac nid "
        "oedd tân wedi ysgubo’r rhagfur. ‘Pridd brics’ llosg Ffoulkes oedd gwastraff yr efail a godwyd i’r clawdd.[[cite:mgll-karl]]",
        "Mae’r darganfyddiad yn ymestyn y tu hwnt i’r un bryn hwn. Ceir carreg losg a gwydrog yn rhagfuriau bryngaerau ledled "
        "Prydain, a chymerwyd hi’n aml yn brawf i’r caerau hynny gael eu cipio a’u rhoi ar dân. Dadleuodd Karl a Butler fod Moel "
        "y Gaer yn codi amheuaeth am y darlleniad hwnnw: efallai i lawer o ragfuriau o’r fath gael eu codi yn hytrach o garreg a "
        "losgwyd yn rhywle arall ac a osodwyd yn y clawdd yn fwriadol. Mae offrymau a osodwyd wrth sefydlu anheddiad yn hysbys "
        "ledled Ewrop Oes yr Haearn, ond ni wyddai Karl a Butler am yr un lle y defnyddiwyd gwastraff gweithio metel i godi rhan o ragfur.[[cite:mgll-karl]]",
        "## Pa Mor Hen Yw Moel y Gaer?",
        "Ni roddodd y ffosydd ddim crochenwaith o gwbl, na dim asgwrn, gan fod pridd asidig y bryn yn toddi asgwrn yn llwyr. "
        "Roedd yr absenoldeb hwnnw’n gweddu i ddyddiad cynnar, oherwydd ychydig iawn o grochenwaith a ddefnyddid yn Oes yr Haearn "
        "gynnar yng Nghymru. Cymerodd y cloddwyr wyth sampl o siarcol, y rhan fwyaf o’r dywarchen losg dan y rhagfur, ac "
        "awgrymu i’r rhagfur mewnol godi rhwng y seithfed a’r bumed ganrif CC. Mae dyddio radiocarbon y pren llosg wedi’i osod "
        "ers hynny ar ddiwedd Oes yr Efydd neu ddechrau Oes yr Haearn.[[cite:mgll-karl,mgll-atlas]]",
        "Mae hynny’n gwneud y cylch mewnol yn gaer gyntaf y sbardun. Mae caerau â sawl llinell o ragfur fel arfer yn perthyn i "
        "Oes yr Haearn ganol neu ddiweddarach, felly mae’n debyg i’r cloddiau allanol a’r porth dwyreiniol igam-ogam gael eu "
        "hychwanegu’n ddiweddarach, wrth i’r gaer dyfu’n gadarnle mawr â chylch dwbl sy’n sefyll heddiw. Mae darn Rhufeinig coch "
        "Ffoulkes, dan gerrig wedi syrthio yn y ffos, yn awgrymu bod y lle’n hysbys ac yn cael ei ddefnyddio yn y canrifoedd "
        "Rhufeinig o hyd.[[cite:mgll-karl,mgll-coflein]]",
        "## Cymdogion ar Hyd y Bryniau",
        "Mae Moel y Gaer yn perthyn i un o’r grwpiau gorau o fryngaerau ym Mhrydain. Saif Foel Fenlli filltir a chwarter i’r "
        "de; i’r gogledd mae Moel Arthur a Phenycloddiau, a alwodd Ffoulkes yn ‘wersyll hynotaf yr holl gadwyn’. Gwelodd "
        "Ffoulkes fod Moel y Gaer wedi’i chodi’n wahanol i Foel Fenlli a Moel Arthur, â’i rhagfuriau craidd cerrig a’i ffosydd "
        "gwaelod gwastad. Saif Moel y Gaer arall yn Rhosesmor ar Fynydd Helygain, caer wahanol, ac mae Rhuthun a’i chastell yn y "
        "dyffryn islaw.[[cite:mgll-ffoulkes,mgll-karl]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor, caer wahanol o’r un enw",
        "-> place-ruthin-castle.html | Castell Rhuthun, yn y dyffryn islaw",
        "Caer ffermwyr cyntaf Oes yr Haearn yn Nyffryn Clwyd yw Moel y Gaer, a godwyd ar sbardun o Foel Famau â gwastraff eu "
        "gefeiliau yn ei chalon, a ledwyd dros y canrifoedd yn gadarnle â chylch dwbl, ac a oedd yn hysbys o hyd pan ddaeth "
        "Rhufain. Roedd ymhlith y caerau cyntaf ar y bryniau i’w cloddio, yn 1849, ac yn 2009 dangosodd y gall "
        "rhagfur gwydrog fod yn offrwm adeiladwr yn hytrach nag ôl gwarchae. Mae’r rhagfur ar y sbardun yn cadw gwaith "
        "ei adeiladwyr hyd heddiw.[[cite:mgll-ffoulkes,mgll-karl,mgll-atlas]]",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
