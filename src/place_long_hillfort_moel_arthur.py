"""Moel Arthur, the Clwydian Range: the small, strong hillfort on the summit between Penycloddiau and Moel Famau, which
bears the name of Arthur, was dug by Wynne Ffoulkes in 1849, gave up a hoard of three copper flat axes in 1962, and
has been explored since by the Clwydian Range Archaeology Group. A ten-minute hillfort page (batch 2 of 15 December
2026, writer "a"). Same format as src/place_long.py; the place id is "moel-arthur", so the page is place-moel-arthur.html.

Sources read 15 Dec 2026 (prefix mar-): Coflein (RCAHMW) 306899, read in the browser on the PC, with its listing of the
CRAG 2017 report; Atlas of Hillforts of Britain and Ireland WA1156; W. Wynne Ffoulkes, 'Castra Clwydiana',
Archaeologia Cambrensis new series 1 (1850), 174-87, full text on the Internet Archive; Thomas Pennant, Tours in Wales
vol. II (1883 ed.), the British posts; Samuel Lewis, Topographical Dictionary of Wales (1834) vol. II, Nannerch;
J. Forde-Johnston, 'A hoard of flat axes from Moel Arthur', Flintshire Historical Society Publications 21 (1964), 99-100,
and 'Fieldwork on the hillforts of north Wales', ibid. 1-20, as Welsh Journals snippets; the presidential address in
Archaeologia Cambrensis 138 (1989), as a Welsh Journals snippet; the Clwydian Range and Dee Valley National Landscape
page on Moel Arthur; Stone Pages news of 24 March 2014 on the burnt mound; E. A. Powell, Archaeology magazine Nov/Dec
2015; G. Guilbert, Internet Archaeology 48 (2018), section 2.1. House rules: Arthur never myth; traditions told in their
own words; no doubt words; miles and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["mar-coflein"] = src(
    "Coflein 306899", "Coflein 306899", "Moel Arthur, Hillfort (NPRN 306899)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), John Wiles, 4 January 2008",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), John Wiles, 4 Ionawr 2008",
    "A small, powerfully enclosed hillfort crowning the summit; oval or sub-circular, roughly 160 m north-south by 140 m, "
    "1.8 ha; a single terraced rampart where the slopes fall headlong on the south-west, south and east, the quarry scarp "
    "behind giving the impression of a second inner rampart; strong double ramparts and ditches to the north; an inturned "
    "north-east-facing entrance contriving an oblique approach; a broad terrace behind the ramparts on the north and east; "
    "building platforms seen after heather burning in 1938; diggings of 1849 found coarse red pottery, said to be Roman, "
    "near platforms on the north, and a massive drystone construction 4.6 m long and up to 2.6 m thick, since destroyed; "
    "the pottery not described closely enough to be sure it was Roman rather than prehistoric; the archive holds the "
    "Clwydian Range Archaeology Group report 'Archaeological Excavation at Moel Arthur 2017' by Dr Wendy Whitby and Karen "
    "Lowery (excavation 2017-2018).",
    "Bryngaer fach, wedi’i hamgáu’n gadarn, ar gopa’r mynydd; hirgrwn neu bron yn grwn, tua 160 m o’r gogledd i’r de wrth "
    "140 m, 1.8 ha; un rhagfur teras lle mae’r llethrau’n disgyn yn serth ar y de-orllewin, y de a’r dwyrain, a’r sgarp "
    "chwarel y tu ôl iddo’n edrych fel ail ragfur mewnol; rhagfuriau a ffosydd dwbl cryf i’r gogledd; mynedfa wedi’i throi i "
    "mewn yn wynebu’r gogledd-ddwyrain, a’r ffordd ati ar osgo; teras llydan y tu ôl i’r rhagfuriau ar y gogledd a’r "
    "dwyrain; llwyfannau adeiladau a welwyd ar ôl llosgi’r grug yn 1938; cafwyd crochenwaith coch bras, Rhufeinig yn ôl y "
    "sôn, yng nghloddio 1849 ger llwyfannau ar y gogledd, ac adeiladwaith sych enfawr 4.6 m o hyd a hyd at 2.6 m o drwch, a "
    "ddinistriwyd; ni ddisgrifiwyd y crochenwaith yn ddigon manwl i fod yn sicr mai Rhufeinig ydoedd; mae’r archif yn dal "
    "adroddiad Grŵp Archaeoleg Bryniau Clwyd ar gloddio 2017 gan Dr Wendy Whitby a Karen Lowery (cloddio 2017-2018).",
    url="https://coflein.gov.uk/en/site/306899")

CITES["mar-atlas"] = src(
    "Atlas of Hillforts WA1156", "Atlas Bryngaerau WA1156", "Moel Arthur, Flintshire (WA1156)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford and University of Edinburgh",
    "Atlas of Hillforts of Britain and Ireland, Prifysgol Rhydychen a Phrifysgol Caeredin",
    "A fine contour hillfort on a high spur of Ordovician rocks near Nannerch above the Vale of Clwyd; altitude 456 m; "
    "about 2 ha; on the less steep north-east two strong ramparts and ditches, the outer higher and built before the inner; "
    "an inturned north-east entrance, the inturns curved in claw-like fashion, with guard chambers; hut platforms seen after "
    "the 1938 burn, but recent survey found only two or three, round the entrance; dug by the Rev. W. Wynne Ffoulkes in 1849; "
    "two dry-stone 'pieces' in the quarry terrace south of the entrance, with ashes and flint about them, long destroyed, "
    "a possible votive significance suggested (Brown 2004); a hoard of Bronze Age Irish flat axes in the south part of the "
    "enclosure; Mesolithic worked flint in the vicinity; clearly intervisible with Penycloddiau; part of the Heather and "
    "Hillforts Landscape Partnership Scheme of Denbighshire County Council, 2006-2011; within Moel Famau Country Park; "
    "stream about a quarter of a mile outside the fort; community excavation on the slopes below from about 2013.",
    "Bryngaer gyfuchlin gain ar esgair uchel o greigiau Ordoficaidd ger Nannerch uwchben Dyffryn Clwyd; uchder 456 m; tua "
    "2 ha; ar y gogledd-ddwyrain llai serth ddau ragfur cryf â ffosydd, yr allanol yn uwch ac wedi’i godi cyn y mewnol; mynedfa "
    "wedi’i throi i mewn ar y gogledd-ddwyrain, a’r troadau’n crymu fel crafangau, â chelloedd gwarchod; llwyfannau cytiau "
    "ar ôl llosgi 1938, ond dim ond dau neu dri a gafwyd mewn arolwg diweddar, o gwmpas y fynedfa; cloddiwyd gan y Parch. W. "
    "Wynne Ffoulkes yn 1849; dau ddarn o waith cerrig sych yn y teras chwarel i’r de o’r fynedfa, â lludw a fflint o’u "
    "cwmpas, a ddinistriwyd ers tro, ac awgrymwyd ystyr offrymol iddynt (Brown 2004); celc o fwyeill fflat Gwyddelig o Oes "
    "yr Efydd yn rhan ddeheuol y gaer; fflint wedi’i weithio o’r Oes Fesolithig gerllaw; i’w gweld yn glir o Benycloddiau; "
    "rhan o Gynllun Partneriaeth Tirwedd Grug a Bryngaerau Cyngor Sir Ddinbych, 2006-2011; ym Mharc Gwledig Moel Famau; "
    "nant tua chwarter milltir y tu allan i’r gaer; cloddio cymunedol ar y llethrau islaw o tua 2013.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1156.html")

CITES["mar-ffoulkes"] = src(
    "Ffoulkes, Arch. Camb. 1850", "Ffoulkes, Arch. Camb. 1850", "Castra Clwydiana",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis new series vol. 1 (1850), 174-87 (section III, Moel Arthur, 181-6); Internet Archive",
    "W. Wynne Ffoulkes, Archaeologia Cambrensis cyfres newydd cyf. 1 (1850), 174-87 (adran III, Moel Arthur, 181-6); Internet Archive",
    "Moel Arthur 'the next and last examined', the funds at his command running out and the weather cold; the camp on the "
    "summit of a very conical hill, unapproachable on the west, south and east, on the northern side of a pass, four or five "
    "miles east of Denbigh; local tradition makes it the residence of a prince and a spot charmed against the spade; an old "
    "woman said in Welsh to the diggers after a wet day: 'Whoever digs there is always driven away by thunder, and "
    "lightning, and storm; you have been served like every body else who has made the attempt'; treasure in an iron chest "
    "with a ring-handle, lit at night by a light, the handle grasped by some before a tempest wrested it away; he names "
    "Ritson's 'Iardurus or Iarddur ab Diwrig' and King Arthur, whose ninth battle was at Caerleon, either Chester or "
    "Caerleon-on-Usk, Chester being within twenty-five miles; Bwrdd Arthur twelve or thirteen miles west; a low bank round "
    "from the north-west by the south to the gate, the ramparts trebled on the north and fifteen or twenty feet high from the "
    "bottom of the trench, of earth and loose stones; one gate with a bank each side projecting several feet into the area; "
    "from the summit several camps in Flintshire distinctly seen; one or two pieces of coarse red Roman pottery on the "
    "north-west, veins of black soil, fragments of flint arrowheads or knives and corroded iron; two pieces of solid dry "
    "walling south of the gate, the larger fourteen feet long, eight feet thick and about three feet high, its back against "
    "the rock, the other triangular, about six feet by four, with a small lump of ashes, which he pulled down and 'afterwards "
    "regretted'; no spring or well on the mountain; a counterpart of Moel Fenlli; Pen y Cloddiau 'the most remarkable "
    "encampment in the whole chain', its size and the strength of its fortifications calling forth wonder.",
    "Moel Arthur ‘oedd yr olaf a archwiliwyd’, wrth i’r arian ddod i ben a’r tywydd droi’n oer; y gaer ar gopa bryn conigol "
    "iawn, na ellid ymosod arno o’r gorllewin, y de na’r dwyrain, ar ochr ogleddol bwlch, bedair neu bum milltir i’r dwyrain o "
    "Ddinbych; mae traddodiad lleol yn ei gwneud yn gartref tywysog ac yn fan wedi’i swyno rhag rhaw’r hynafiaethydd; "
    "dywedodd hen wraig yn Gymraeg wrth y cloddwyr ar ôl diwrnod gwlyb fod pwy bynnag a gloddia yno yn cael ei yrru ymaith "
    "bob amser gan daranau, mellt a storm, a’u bod hwythau wedi cael yr un driniaeth â phawb arall a geisiodd; trysor mewn "
    "cist haearn â dolen fodrwy, wedi’i goleuo liw nos, a rhai wedi gafael yn y ddolen cyn i dymestl ei chipio; enwa "
    "‘Iarddur ab Diwrig’ Ritson a’r Brenin Arthur, yr oedd ei nawfed frwydr yng Nghaerllion, naill ai Caer neu Gaerllion-ar-"
    "Wysg, a Chaer o fewn pum milltir ar hugain; Bwrdd Arthur ddeuddeg neu dair milltir ar ddeg i’r gorllewin; clawdd isel o’r "
    "gogledd-orllewin heibio’r de at y porth, y rhagfuriau’n driphlyg ar y gogledd a phymtheg neu ugain troedfedd o uchder "
    "o waelod y ffos, o bridd a cherrig rhydd; un porth â chlawdd bob ochr yn ymwthio sawl troedfedd i’r tu mewn; o’r copa "
    "gwelir sawl caer yn Sir y Fflint yn glir; darn neu ddau o grochenwaith Rhufeinig coch bras ar y gogledd-orllewin, "
    "gwythiennau o bridd du, darnau o flaenau saethau neu gyllyll fflint a haearn wedi rhydu; dau ddarn o furio sych solet i’r "
    "de o’r porth, y mwyaf yn bedair troedfedd ar ddeg o hyd, wyth troedfedd o drwch a thua thair troedfedd o uchder, a’i gefn "
    "at y graig, a’r llall yn drionglog, tua chwe throedfedd wrth bedair, â lwmp bach o ludw, a dynnodd i lawr ac a "
    "edifarhaodd wedyn; dim ffynnon ar y mynydd; cymar i Foel Fenlli; Pen y Cloddiau ‘y gaer fwyaf nodedig yn yr holl "
    "gadwyn’, ei maint a chryfder ei hamddiffynfeydd yn ennyn rhyfeddod.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1850-07_1_3")

CITES["mar-pennant"] = src(
    "Pennant, Tours in Wales II", "Pennant, Tours in Wales II", "Tours in Wales, vol. II: Penbedw, British posts, Moel Arthur",
    "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778-83), vol. II, pp. 60-63; Internet Archive",
    "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778-83), cyf. II, tt. 60-63; Internet Archive",
    "On a summit high above Penbedw 'a very strong British post, with two ditches of prodigious depth, with suitable dikes on "
    "the accessible sides: and on that which is inaccessible, is a smooth terrace, levelled along the hill'; 'This post is "
    "called Moel Arthur, perhaps in honor of our celebrated prince'; one of the chain of posts that defended the country of "
    "the Ordovices; generally destitute of water, so temporary retreats for families, herds and flocks; 'always placed within "
    "sight of one another; so that by fire, or other signals, notice might be given'; the chain: Moel Hiraddug, Moel y Gaer "
    "(Bodfari), Bryn y Cloddiau, Moel Arthur, Moel Fenlli and Moel y Gaer below it.",
    "Ar gopa uwchben Penbedw ‘amddiffynfa Frythonig gref iawn, â dwy ffos o ddyfnder aruthrol’, a theras llyfn ar hyd y bryn "
    "ar yr ochr na ellir ei dringo; ‘gelwir yr amddiffynfa hon yn Foel Arthur, efallai er anrhydedd i’n tywysog enwog’; un o "
    "gadwyn o amddiffynfeydd a warchodai wlad yr Ordoficiaid; heb ddŵr gan amlaf, felly lloches dros dro i deuluoedd, "
    "gyrroedd a phreiddiau; wedi’u gosod bob amser o fewn golwg i’w gilydd, er mwyn rhoi rhybudd drwy dân neu arwyddion eraill; "
    "y gadwyn: Moel Hiraddug, Moel y Gaer (Bodfari), Bryn y Cloddiau, Moel Arthur, Moel Fenlli a Moel y Gaer islaw iddi.",
    url="https://archive.org/details/toursinwales02penn")

CITES["mar-lewis"] = src(
    "Lewis, Topographical Dictionary 1834", "Lewis, Topographical Dictionary 1834", "A Topographical Dictionary of Wales, vol. II: Nannerch",
    "Samuel Lewis (London: S. Lewis and Co., 1834); Internet Archive",
    "Samuel Lewis (Llundain: S. Lewis and Co., 1834); Internet Archive",
    "Near the boundary of the parish of Nannerch 'is Moel Arthur, a very extensive British encampment, occupying the summit of "
    "a lofty eminence; and near it are the remains of Pen y Cloddiau, the most extensive British fortification in this part "
    "of the principality'.",
    "Ger ffin plwyf Nannerch mae Moel Arthur, gwersyll Brythonig helaeth iawn ar gopa bryn uchel, a gerllaw iddo olion Pen y "
    "Cloddiau, yr amddiffynfa Frythonig helaethaf yn y rhan hon o’r dywysogaeth.",
    url="https://archive.org/details/topographicaldic12lewi")

CITES["mar-axes"] = src(
    "Forde-Johnston, Flints. Hist. Soc. 1964", "Forde-Johnston, Cymd. Hanes Sir y Fflint 1964", "A hoard of flat axes from Moel Arthur, Flintshire",
    "J. Forde-Johnston, Flintshire Historical Society Publications 21 (1964), 99-100; Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 21 (1964), 99-100; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "'The three flat axes which make up the hoard were found within the defences of the Iron Age fort on Moel Arthur by Paul "
    "Radcliffe, a schoolboy from Bromborough, Cheshire. The discovery was made in September, 1962, on a day following a "
    "severe overnight rainstorm which seems to have caused a small landslip on the sloping ground'; the small hoard set "
    "against the 'organised bronze industry of later periods' seen in the larger and more varied hoards of the developed "
    "Bronze Age.",
    "Cafwyd y tair bwyell fflat sy’n gwneud y celc o fewn amddiffynfeydd caer Oes yr Haearn ar Foel Arthur gan Paul "
    "Radcliffe, bachgen ysgol o Bromborough, Swydd Gaer, ym mis Medi 1962, ar ddiwrnod wedi storm law drom dros nos a "
    "achosodd dirlithriad bach ar y tir llethrog; cyferbynnir y celc bach â ‘diwydiant efydd trefnus’ cyfnodau diweddarach.",
    url=_WJ + "%22Moel+Arthur%22+axes")

CITES["mar-fieldwork"] = src(
    "Forde-Johnston, Fieldwork 1964", "Forde-Johnston, Fieldwork 1964", "Fieldwork on the hillforts of north Wales",
    "J. Forde-Johnston, Flintshire Historical Society Publications 21 (1964), 1-20; Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 21 (1964), 1-20; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Plates of Moel Arthur: a general view from the south showing multiple defences on the east and a simple ledge on the "
    "west and south, and a detail of the ledge, 'which accounts for about two thirds of circuit (out-throw from quarry ditch)'.",
    "Platiau o Foel Arthur: golwg gyffredinol o’r de yn dangos amddiffynfeydd lluosog ar y dwyrain a silff syml ar y "
    "gorllewin a’r de, a manylyn o’r silff, sy’n cyfrif am tua dwy ran o dair o’r cylch (gwaith wedi’i daflu allan o’r ffos chwarel).",
    url=_WJ + "%22Moel+Arthur%22+hill-fort+Forde-Johnston")

CITES["mar-address"] = src(
    "Arch. Camb. 138 (1989)", "Arch. Camb. 138 (1989)", "Presidential address",
    "Archaeologia Cambrensis 138 (1989), p. 14; Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis 138 (1989), t. 14; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Of early metalworking in Wales: with the 'Moel Arthur hoard (Forde-Johnston 1964) and later with bronze flat axes, it "
    "is using Irish designs and techniques. In North Wales, where both ores and moulds are to be found, the imported "
    "commodity is likely to have been knowledge, leading to the development of local working.'",
    "Am waith metel cynnar yng Nghymru: gyda chelc Moel Arthur ac yn ddiweddarach â bwyeill fflat efydd, defnyddir cynlluniau "
    "a dulliau Gwyddelig; yn y gogledd, lle ceir mwynau a mowldiau, gwybodaeth oedd y nwydd a fewnforiwyd yn ôl pob tebyg, gan "
    "arwain at waith lleol.",
    url=_WJ + "flat+axes+Moel+Arthur+copper+Irish")

CITES["mar-aonb"] = src(
    "Clwydian Range and Dee Valley: Moel Arthur", "Bryniau Clwyd a Dyffryn Dyfrdwy: Moel Arthur", "Moel Arthur",
    "Clwydian Range and Dee Valley National Landscape (AONB), Denbighshire County Council",
    "Tirwedd Genedlaethol Bryniau Clwyd a Dyffryn Dyfrdwy (AHNE), Cyngor Sir Ddinbych",
    "A small circular hillfort of only two hectares on a very prominent hill south of Penycloddiau, with 'some of the largest "
    "banks and ditches of all our hillforts'; the ramparts slight on the west, where they form the Flintshire-Denbighshire "
    "boundary, and much stronger to the north; one inturned entrance on the north-east; a possible Bronze Age burial mound in "
    "the centre; quarrying on the southern edge; Wynne Ffoulkes dug in 1849 for the Middletons of Ruthin Castle; three copper "
    "flat axes found within the defences in 1962 after a severe rainstorm; Forde-Johnston noted guard chambers and thought the "
    "inner north bank came first, while a 2006 topographical survey by Engineering Archaeology Services concluded that the "
    "outer banks are older; the Clwydian Range Archaeology Group has carried out geophysical surveys and excavations most "
    "summers, finding a Bronze Age burnt mound, a possible earlier oven and tools of flint, chert and limestone.",
    "Bryngaer fach gron o ddwy hectar yn unig ar fryn amlwg iawn i’r de o Benycloddiau, â rhai o gloddiau a ffosydd mwyaf "
    "holl fryngaerau’r ardal; y rhagfuriau’n wan ar y gorllewin, lle maent yn ffin rhwng Sir y Fflint a Sir Ddinbych, ac yn "
    "llawer cryfach i’r gogledd; un fynedfa wedi’i throi i mewn ar y gogledd-ddwyrain; twmpath claddu posibl o Oes yr Efydd "
    "yn y canol; chwarela ar yr ymyl ddeheuol; cloddiodd Wynne Ffoulkes yn 1849 dros deulu Middleton o Gastell Rhuthun; cafwyd "
    "tair bwyell fflat gopr o fewn yr amddiffynfeydd yn 1962 ar ôl storm law drom; nododd Forde-Johnston gelloedd gwarchod a "
    "chredai mai’r clawdd mewnol ar y gogledd a ddaeth gyntaf, ond daeth arolwg yn 2006 gan Engineering Archaeology Services i’r "
    "casgliad mai’r cloddiau allanol sydd hynaf; mae Grŵp Archaeoleg Bryniau Clwyd wedi arolygu a chloddio y rhan fwyaf o "
    "hafau, gan ddod o hyd i dwmpath llosg o Oes yr Efydd, popty cynharach posibl ac offer o fflint, chert a chalchfaen.",
    url="https://www.clwydianrangeanddeevalleyaonb.org.uk/moel-arthur/")

CITES["mar-firepit"] = src(
    "Stone Pages, 24 March 2014", "Stone Pages, 24 Mawrth 2014", "Bronze Age firepit discovered in north-east Wales",
    "Stone Pages archaeo news, 24 March 2014, from The Leader of 17 March 2014",
    "Newyddion archaeoleg Stone Pages, 24 Mawrth 2014, o’r Leader, 17 Mawrth 2014",
    "Amateur archaeologists of the Clwydian Range Archaeology Group, following up a magnetic response found by geophysical "
    "survey on the north-western flanks of Moel Arthur, uncovered a waterlogged pit with burnt stones and much charcoal, the "
    "charcoal dated to between 2617 and 2462 BC; one of the first such sites, called burnt mounds, in north-east Wales; "
    "suggested uses include cooking, brewing and a sauna; earlier digs on the hillside found Neolithic and Early Bronze Age "
    "flints including a barbed and tanged arrowhead; students of Coleg Cambria and the Clwyd-Powys Archaeological Trust helped.",
    "Daeth archaeolegwyr amatur Grŵp Archaeoleg Bryniau Clwyd, wrth ddilyn ymateb magnetig a gafwyd mewn arolwg geoffisegol ar "
    "lethrau gogledd-orllewinol Moel Arthur, o hyd i bwll dyfrlawn â cherrig llosg a llawer o olosg, a’r golosg wedi’i ddyddio "
    "i rhwng 2617 a 2462 CC; un o’r safleoedd cyntaf o’r fath, twmpathau llosg, yn y gogledd-ddwyrain; awgrymir coginio, "
    "bragu a sawna; cafwyd fflintiau Neolithig ac o Oes yr Efydd Gynnar mewn cloddio cynharach, gan gynnwys blaen saeth â "
    "barbau a choes; bu myfyrwyr Coleg Cambria ac Ymddiriedolaeth Archaeolegol Clwyd-Powys yn helpu.",
    url="https://www.stonepages.com/news/archives/005235.html")

CITES["mar-powell"] = src(
    "Powell, Archaeology 2015", "Powell, Archaeology 2015", "Hillforts of the Iron Age (Letter from Wales)",
    "Eric A. Powell, Archaeology magazine, November/December 2015, 54-63",
    "Eric A. Powell, cylchgrawn Archaeology, Tachwedd/Rhagfyr 2015, 54-63",
    "Moel Arthur one of the smallest hillforts in the Clwydian Range and more overtly defensive than the others, its north and "
    "east ramparts still standing up to six feet high.",
    "Moel Arthur yn un o fryngaerau lleiaf Bryniau Clwyd ac yn fwy amlwg amddiffynnol na’r lleill, a’i rhagfuriau gogleddol a "
    "dwyreiniol yn dal i sefyll hyd at chwe throedfedd o uchder.",
    url="https://archaeology.org/?p=4404")

CITES["mar-guilbert"] = src(
    "Guilbert, Internet Archaeology 48", "Guilbert, Internet Archaeology 48", "Historical Excavation and Survey of Hillforts in Wales: some critical issues",
    "Graeme Guilbert, Internet Archaeology 48 (2018), section 2.1",
    "Graeme Guilbert, Internet Archaeology 48 (2018), adran 2.1",
    "Ffoulkes's 'Castra Clwydiana' of 1850 reviewed; the significance of his discoveries at Moel Fenlli, Moel y Gaer and "
    "Moel Arthur 'remains obscure to this day', and will do so until far more disciplined excavations are undertaken on a "
    "much greater scale.",
    "Adolygir ‘Castra Clwydiana’ Ffoulkes o 1850; mae arwyddocâd ei ddarganfyddiadau ym Moel Fenlli, Moel y Gaer a Moel "
    "Arthur yn aneglur hyd heddiw, a bydd felly nes cloddio llawer mwy disgybledig ar raddfa lawer mwy.",
    url="https://doi.org/10.11141/ia.48.3")

CITES["mar-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapter 32",
    "Tacitus, translated by A. J. Church and W. J. Brodribb; MIT Internet Classics Archive",
    "Tacitus, cyfieithiad A. J. Church a W. J. Brodribb; MIT Internet Classics Archive",
    "'Then the army was marched against the Cangi; their territory was ravaged, spoil taken everywhere without the enemy "
    "venturing on an engagement'; Ostorius came 'within a little distance of the sea, facing the island Hibernia'.",
    "Gyrrwyd y fyddin wedyn yn erbyn y Cangi; difrodwyd eu tir a chymryd ysbail ym mhobman heb i’r gelyn fentro brwydr; "
    "daeth Ostorius o fewn ychydig bellter i’r môr sy’n wynebu ynys Iwerddon.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")

LONG["moel-arthur"] = dict(
    en=[
        "Moel Arthur is the steep, rounded summit in the middle of the Clwydian Range, between Penycloddiau to the north and "
        "Moel Famau to the south, and its top is closed in by a small, strong hillfort, between four and five acres inside its "
        "banks.[[cite:mar-coflein,mar-atlas]] It carries the name of Arthur. Thomas Pennant wrote in his Tours in Wales that the post was "
        "called Moel Arthur ‘perhaps in honor of our celebrated prince’, and the people of the district told the first man who "
        "dug there that it had been the home of a prince.[[cite:mar-pennant,mar-ffoulkes]] The hill has given up a hoard of "
        "copper axes from the first age of metal, the stones and banks of a fortress, and the charcoal of fires lit on its "
        "slopes some four and a half thousand years ago.[[cite:mar-axes,mar-firepit]] This page sets out what each of "
        "them tells.",
        "|| Where | The summit of Moel Arthur, Clwydian Range, on the boundary of Flintshire and Denbighshire, above Nannerch[[cite:mar-atlas,mar-aonb]]",
        "|| Height | About 1,495 feet (456 metres)[[cite:mar-atlas]]",
        "|| Size | About 175 by 155 yards, between four and five acres inside[[cite:mar-coflein,mar-atlas]]",
        "|| Defences | One terraced rampart on the steep sides; two strong ramparts and ditches on the north; one inturned gateway[[cite:mar-coflein]]",
        "|| Finds | Three copper flat axes (1962); coarse red pottery, flints and iron (1849)[[cite:mar-axes,mar-ffoulkes]]",
        "|| Tradition | The home of a prince, guarded by storm against the spade[[cite:mar-ffoulkes]]",
        "## The Hill in the Middle of the Range",
        "The Clwydian Range runs along the eastern side of the Vale of Clwyd, and a chain of hillforts stands along its tops. "
        "Thomas Pennant listed them from north to south: Moel Hiraddug above the sea, Moel y Gaer above Bodfari, the vast "
        "entrenchments of Bryn y Cloddiau, Moel Arthur, Moel Fenlli, and the smaller Moel y Gaer below it.[[cite:mar-pennant]] "
        "He saw them as one system, built by the Ordovices and their successors against invaders, and noticed that they were "
        "‘always placed within sight of one another; so that by fire, or other signals, notice might be given of the approach "
        "of an enemy’.[[cite:mar-pennant]]",
        "Moel Arthur stands on a high spur of hard Ordovician rock near Nannerch, with the whole Vale of Clwyd spread out below "
        "it on the west.[[cite:mar-atlas]] Penycloddiau, the greatest fort of the range, lies just over a mile to the north-west, "
        "and the two forts are in clear sight of each other.[[cite:mar-atlas,mar-fieldwork]] When Wynne Ffoulkes climbed the hill in 1849 he wrote that from its "
        "summit several other camps in Flintshire could be seen distinctly to the east.[[cite:mar-ffoulkes]]",
        "Ffoulkes described the hill as ‘a very conical hill, quite unapproachable for the purpose of attack on the west, south, "
        "and east’, standing on the northern side of one of the passes through the range, four or five miles east of Denbigh. "
        "He judged that the fort had been made to guard that pass.[[cite:mar-ffoulkes]] Samuel Lewis, writing in 1834, called it "
        "‘a very extensive British encampment, occupying the summit of a lofty eminence’, and set it beside Pen y Cloddiau as "
        "one of the two great works on the edge of the parish of Nannerch.[[cite:mar-lewis]]",
        "## A Small Fort with Great Walls",
        "The fort is oval, about 175 yards from north to south and 155 yards across.[[cite:mar-coflein]] It is one of the "
        "smallest forts in the Clwydian Range, and also one of the most plainly built for defence.[[cite:mar-powell]] On the "
        "south-west, south and east the mountain falls away headlong, and there a single rampart was enough: it runs as a "
        "terrace round the slope, and the quarry dug behind it for stone leaves a scarp that looks at first like a second "
        "rampart within the first.[[cite:mar-coflein]] J. Forde-Johnston, who surveyed the forts of north Wales for a paper "
        "of 1964, noted that this simple ledge, thrown out from the quarry ditch, makes up about two thirds of the circuit.[[cite:mar-fieldwork]]",
        "On the north, where the slopes are gentler, the builders put their strength. There two strong ramparts with ditches "
        "rise one above the other.[[cite:mar-coflein]] The national landscape office counts them among ‘the largest banks and "
        "ditches of all our hillforts’, and in 2015 they still stood up to six feet high.[[cite:mar-aonb,mar-powell]] Pennant saw "
        "‘two ditches of prodigious depth, with suitable dikes on the accessible sides’, and on the steep side ‘a smooth terrace, "
        "levelled along the hill’.[[cite:mar-pennant]] Ffoulkes measured the northern works at fifteen or twenty feet from the "
        "bottom of the trench to the top of the bank, and found them made of earth and loose stones heaped together.[[cite:mar-ffoulkes]]",
        "The order in which the banks were raised has been read two ways. Forde-Johnston thought the inner bank on the north "
        "came first; a survey of 2006 by Engineering Archaeology Services found that the outer banks are the older.[[cite:mar-aonb]] "
        "The Atlas of Hillforts follows the newer survey: the outer, higher rampart was built first, and the inner one added "
        "later, so the fort grew stronger over time.[[cite:mar-atlas]] Along the west the banks are low, and there they still "
        "mark the boundary between Flintshire and Denbighshire.[[cite:mar-aonb]]",
        "## The Gate with Claws",
        "There is one gateway, on the north-east. It sits at the edge of the steep slopes and uses their line, so that anyone "
        "coming in had to approach at a slant, along the face of the defences.[[cite:mar-coflein]] The ends of the rampart turn "
        "inward on either side of the passage, and they curve like claws.[[cite:mar-atlas]] Forde-Johnston recorded guard "
        "chambers in the turned-in ends, small rooms from which the gate could be watched.[[cite:mar-aonb,mar-atlas]] Ffoulkes, "
        "a century before, described the same thing in his own words: one gate, ‘protected by an agger on either side "
        "projecting several feet into the area’.[[cite:mar-ffoulkes]]",
        "Gateways of this kind belong to a family on the range. The eastern gate of Penycloddiau, a mile away, has the same "
        "inturned plan, and so does the gate of Moel y Gaer above Bodfari.[[cite:mar-atlas]] The builders of the Clwydian "
        "forts shared one way of making an entrance strong.",
        "## Inside the Ramparts",
        "Inside, the ground rises gently to a rounded summit.[[cite:mar-coflein]] A broad terrace runs behind the ramparts on "
        "the north and east, and when the heather was burned in 1938 several level platforms for buildings could be seen.[[cite:mar-coflein]] "
        "A later survey found only two or three, clustered round the gate.[[cite:mar-atlas]] On the very top there is a mound "
        "that may be a burial place of the Bronze Age, older than the fort, and there are signs of later quarrying on the "
        "southern edge.[[cite:mar-aonb]]",
        "There is no spring on the hill. Ffoulkes looked for one and could find no spring or well anywhere about the mountain, "
        "and the nearest stream runs about a quarter of a mile outside the fort.[[cite:mar-ffoulkes,mar-atlas]] Pennant believed "
        "that forts without water were never meant for long living, but were ‘temporary retreats for their families, herds, and "
        "flocks, on a sudden invasion’, while ‘the fighting men kept the field’.[[cite:mar-pennant]] Ffoulkes reached the same "
        "view of Moel Arthur: whoever held it held it for short spells.[[cite:mar-ffoulkes]]",
        "## The Diggings of 1849",
        "The first man to dig at Moel Arthur was the Rev. W. Wynne Ffoulkes, in the autumn of 1849.[[cite:mar-atlas,mar-ffoulkes]] "
        "He worked for the Middletons of Ruthin Castle, and in the same weeks he dug at Moel Fenlli and at Moel y Gaer.[[cite:mar-aonb,mar-ffoulkes]] "
        "Moel Arthur was the last of the three. By then his money was spent and the weather so cold that he had to stop at "
        "the end of his fourth week.[[cite:mar-ffoulkes]]",
        "He found little. On the north-west there were one or two pieces of coarse red pottery, which he took to be Roman, "
        "veins of black soil, fragments of flint arrowheads or knives, and corroded iron.[[cite:mar-ffoulkes]] The Royal "
        "Commission notes that his account of the pottery is not full enough to tell whether it was Roman or older.[[cite:mar-coflein]] "
        "Graeme Guilbert, reviewing these Victorian diggings in 2018, judged that what Ffoulkes found on the three hills will stay "
        "unclear until far larger and more careful excavations are made.[[cite:mar-guilbert]]",
        "His strangest find lay just south of the gateway, about a foot under the turf. There, alongside the rampart, were two "
        "solid pieces of dry-stone walling. The larger was fourteen feet long and eight feet thick, rounded at both ends, about "
        "three feet high for most of its length, and built with its back against the rock; its front was faced like a wall. "
        "The smaller was triangular, about six feet by four, and on one of its stones lay a small lump of ashes, with more ash "
        "and chips of flint in the soil round both.[[cite:mar-ffoulkes]]",
        "Ffoulkes could not guess their use. He had them pulled down in the hope of finding something beneath, ‘and I afterwards "
        "regretted I had done so’.[[cite:mar-ffoulkes]] Nothing of them survives today.[[cite:mar-coflein]] Later writers have "
        "suggested that the stones, with the ash and flint about them, may have been made for offerings.[[cite:mar-atlas]]",
        "## The Old Woman and the Storm",
        "Ffoulkes wrote down what the people of the district told him, and it is the richest part of his report. Local "
        "tradition pointed to the hill ‘as the residence of a prince, and as a spot charmed against the spade of the "
        "antiquary’.[[cite:mar-ffoulkes]] One wet evening, as his labourers walked home after a drenching day, an old woman "
        "spoke to them in Cymraeg (Welsh): ‘Whoever digs there is always driven away by thunder, and lightning, and storm; you "
        "have been served like every body else who has made the attempt.’[[cite:mar-ffoulkes]]",
        "There was more. It was believed that treasure lay buried in the camp in an iron chest with a ring for a handle, and "
        "that the place was often lit at night by a light not of this world. Several people had seen the light. Some, luckier "
        "than the rest, had even taken hold of the handle of the chest, ‘when an outburst of wild tempest wrested it from their "
        "audacious hold’.[[cite:mar-ffoulkes]]",
        "Ffoulkes offered two readings of the story. It might keep the fame of some great chief who had held the hill and won "
        "power and renown there; or it might have been spread by people who had truly found treasure on the hill and wished to "
        "keep others away. He had heard enough on the Clwydian hills to believe that treasure had been found on them and quietly "
        "carried off.[[cite:mar-ffoulkes]] Either way, the tradition of the district held the hill to be a place of power, "
        "kept by the weather itself.",
        "## Whose Name Is on the Hill",
        "Pennant, the first to write of the fort, gave the name its plain meaning: the hill is Moel Arthur ‘perhaps in honor of "
        "our celebrated prince’.[[cite:mar-pennant]] Ffoulkes weighed two "
        "Arthurs. In Joseph Ritson’s life of King Arthur he found a lesser man, ‘Iardurus or Iarddur ab Diwrig’, of whom nothing "
        "more was known. The other was the renowned King Arthur himself.[[cite:mar-ffoulkes]]",
        "Ffoulkes recalled that Arthur fought his ninth battle at the City of the Legion, which he took to be either Chester or "
        "Caerleon on the Usk. If it was Chester, he reasoned, the hill might have won its name from some deed of Arthur’s at that "
        "time, for it stands within twenty-five miles of Chester.[[cite:mar-ffoulkes]] He also pointed to Bwrdd Arthur, Arthur’s "
        "Table, twelve or thirteen miles to the west across the Vale, near Mynydd y Gaer above Llannefydd, where the name of "
        "Arthur is kept in the land as well.[[cite:mar-ffoulkes]]",
        "The hill keeps the name to this day, on the map and on the lips of those who walk it. It is one of the places in "
        "north-east Wales where Arthur’s name was set on the land itself, on the summit of a fortress that the Britons built.",
        "## The Axes of 1962",
        "In September 1962, the morning after a heavy storm of rain, a schoolboy from Bromborough in Cheshire named Paul "
        "Radcliffe was walking inside the defences of Moel Arthur. The night’s rain had caused a small landslip on the sloping "
        "ground, and in it lay three flat axes.[[cite:mar-axes]] They were found in the southern part of the fort.[[cite:mar-atlas]]",
        "The axes are made of copper, and they are flat, without the flanges and sockets of later bronze axes.[[cite:mar-aonb,mar-axes]] "
        "That makes them some of the earliest metal tools in Wales. J. Forde-Johnston, who published them in 1964, set the small "
        "hoard against the ‘organised bronze industry of later periods’ seen in the larger and more varied hoards of the developed "
        "Bronze Age.[[cite:mar-axes]] They are of the Irish type.[[cite:mar-atlas]]",
        "A later survey of early metalworking in Wales used the Moel Arthur hoard as a marker. It found that the first metal "
        "of north Wales followed Irish designs and Irish ways of working, and that in the north, where both ores and moulds are "
        "found, ‘the imported commodity is likely to have been knowledge, leading to the development of local working’.[[cite:mar-address]] "
        "The three axes on Moel Arthur stand near the start of that story: the skill of working metal came to the hills of "
        "north-east Wales, and the people there made it their own.",
        "Why the axes were left on the summit, nobody recorded. But a hoard placed on a high hilltop, many centuries before any "
        "rampart was raised there, shows that Moel Arthur was a special place to the people of the Vale long before it became "
        "a fortress.[[cite:mar-axes,mar-atlas]]",
        "## Fires on the North-West Slope",
        "In the twenty-first century the hill has had diggers again. Volunteers of the Clwydian Range Archaeology Group "
        "have carried out geophysical surveys and excavations on the slopes below "
        "the fort most summers.[[cite:mar-aonb,mar-atlas]] Their report on the season of 2017, by Dr Wendy Whitby and Karen "
        "Lowery, is kept in the national archive of the Royal Commission.[[cite:mar-coflein]]",
        "Their best-known find came from the north-western flanks of the hill. A geophysical survey picked up a strong magnetic "
        "response there, and when the volunteers dug, they found a waterlogged pit full of burnt stones and charcoal.[[cite:mar-firepit]] "
        "The charcoal was dated by radiocarbon to between 2617 and 2462 BC. A site of this kind is called a burnt mound, and "
        "this was one of the first known in north-east Wales.[[cite:mar-firepit]] Stones were heated in a fire and dropped into "
        "water in the pit; the diggers suggested cooking, brewing, or a sweat-house like a sauna.[[cite:mar-firepit]] Students of "
        "Coleg Cambria and the Clwyd-Powys Archaeological Trust worked beside them.[[cite:mar-firepit]]",
        "The slopes have given more. Earlier digs found worked flints of the Neolithic and the Early Bronze Age, among them a "
        "barbed and tanged arrowhead, and the group has found a possible oven older than the burnt mound and tools of flint, "
        "chert and limestone.[[cite:mar-firepit,mar-aonb]] Worked flint of the Mesolithic, the age of the hunters, has also been "
        "found near the hill.[[cite:mar-atlas]] People came to this mountain for thousands of years before the fort was built.",
        "## Caring for the Hill",
        "Moel Arthur lies within Moel Famau Country Park, cared for by Denbighshire County Council, and its heather is part of "
        "a protected site for nature.[[cite:mar-atlas]] Offa’s Dyke Path runs round the side of the fort.[[cite:mar-atlas]] From "
        "2006 to 2011 the hill was part of the Heather and Hillforts project, funded by the Heritage Lottery Fund, which surveyed "
        "the fort, explained it to visitors and cared for the paths they walk.[[cite:mar-atlas]] The ramparts survive well.[[cite:mar-atlas]]",
        "## The Fort and Its People",
        "The people who raised these banks were the Britons of the Clwydian hills. When the Roman army first came this way, "
        "Tacitus records that it was marched against the Cangi, and their land was laid waste; the forts of the range stood in "
        "that land.[[cite:mar-tacitus]] Whether Moel Arthur was "
        "still held when the legions came, the ground has not yet told, but Ffoulkes believed it was ‘of Cambro-British "
        "construction’, the work of the native people, like Moel Fenlli.[[cite:mar-ffoulkes]]",
        "Moel Arthur is small, but it is complete. It has the steep hill and the strong banks on the easy side, the gate with "
        "its curved claws and guard rooms, the summit mound of an older age, and a view along the whole chain of forts from "
        "Penycloddiau to Moel Famau.[[cite:mar-coflein,mar-atlas,mar-aonb]] Its story runs from the hunters’ flints and the "
        "fires of the burnt mound, through the copper axes of the first metal-workers and the ramparts of the Britons, to the "
        "old woman who warned the diggers of 1849 that the hill would send them a storm, and to the volunteers who dig there "
        "now with care. Through all of it the summit has kept the name of Arthur, a fortress of the Britons standing in the "
        "middle of the range that guarded the Vale of Clwyd.[[cite:mar-pennant,mar-ffoulkes,mar-axes,mar-firepit]]",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-foel-fenlli.html | Foel Fenlli",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> person-arthur.html | Arthur",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> event-rome-meets-the-deceangli.html | Rome Meets the Deceangli",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Moel Arthur yw’r copa serth, crwn yng nghanol Bryniau Clwyd, rhwng Penycloddiau i’r gogledd a Moel Famau i’r de, ac mae "
        "bryngaer fach, gref yn amgáu ei ben, rhwng pedair a phum erw o fewn ei chloddiau.[[cite:mar-coflein,mar-atlas]] Mae’n "
        "dwyn enw Arthur. Ysgrifennodd Thomas Pennant yn ei Tours in Wales y gelwid yr amddiffynfa’n Foel Arthur ‘efallai er anrhydedd i’n "
        "tywysog enwog’, a dywedodd pobl yr ardal wrth y dyn cyntaf a gloddiodd yno mai cartref tywysog ydoedd.[[cite:mar-pennant,mar-ffoulkes]] "
        "Mae’r bryn wedi rhoi celc o fwyeill copr o oes gyntaf y metel, cerrig a chloddiau caer, a golosg tanau a gyneuwyd ar ei "
        "lethrau tua phedair mil a hanner o flynyddoedd yn ôl.[[cite:mar-axes,mar-firepit]] Mae’r dudalen hon yn gosod allan yr "
        "hyn y mae pob un ohonynt yn ei ddweud.",
        "|| Ble | Copa Moel Arthur, Bryniau Clwyd, ar y ffin rhwng Sir y Fflint a Sir Ddinbych, uwchben Nannerch[[cite:mar-atlas,mar-aonb]]",
        "|| Uchder | Tua 1,495 troedfedd (456 metr)[[cite:mar-atlas]]",
        "|| Maint | Tua 175 wrth 155 llath, rhwng pedair a phum erw y tu mewn[[cite:mar-coflein,mar-atlas]]",
        "|| Amddiffynfeydd | Un rhagfur teras ar yr ochrau serth; dau ragfur cryf â ffosydd ar y gogledd; un porth wedi’i droi i mewn[[cite:mar-coflein]]",
        "|| Darganfyddiadau | Tair bwyell fflat gopr (1962); crochenwaith coch bras, fflintiau a haearn (1849)[[cite:mar-axes,mar-ffoulkes]]",
        "|| Traddodiad | Cartref tywysog, wedi’i warchod gan storm rhag y rhaw[[cite:mar-ffoulkes]]",
        "## Y Bryn yng Nghanol y Bryniau",
        "Mae Bryniau Clwyd yn rhedeg ar hyd ochr ddwyreiniol Dyffryn Clwyd, ac mae cadwyn o fryngaerau ar hyd eu copaon. Rhestrodd "
        "Thomas Pennant hwy o’r gogledd i’r de: Moel Hiraddug uwchben y môr, Moel y Gaer uwchben Bodfari, cloddiau enfawr Bryn y "
        "Cloddiau, Moel Arthur, Moel Fenlli, a’r Foel y Gaer lai islaw iddi.[[cite:mar-pennant]] Gwelai hwy fel un gyfundrefn, a "
        "godwyd gan yr Ordoficiaid a’u holynwyr yn erbyn goresgynwyr, a sylwodd eu bod ‘wedi’u gosod bob amser o fewn golwg i’w "
        "gilydd, fel y gellid rhoi rhybudd drwy dân neu arwyddion eraill fod gelyn yn nesáu’.[[cite:mar-pennant]]",
        "Saif Moel Arthur ar esgair uchel o graig Ordoficaidd galed ger Nannerch, a holl Ddyffryn Clwyd ar led islaw iddi ar y "
        "gorllewin.[[cite:mar-atlas]] Mae Penycloddiau, caer fwyaf y bryniau, ychydig dros filltir i’r gogledd-orllewin, ac mae’r "
        "ddwy gaer o fewn golwg glir i’w gilydd.[[cite:mar-atlas,mar-fieldwork]] Pan ddringodd Wynne Ffoulkes y bryn yn 1849 ysgrifennodd y gellid gweld o’r copa sawl gwersyll arall "
        "yn Sir y Fflint yn glir i’r dwyrain.[[cite:mar-ffoulkes]]",
        "Disgrifiodd Ffoulkes y bryn fel ‘bryn conigol iawn, na ellir ymosod arno o gwbl o’r gorllewin, y de na’r dwyrain’, yn "
        "sefyll ar ochr ogleddol un o’r bylchau drwy’r bryniau, bedair neu bum milltir i’r dwyrain o Ddinbych. Barnai fod y gaer "
        "wedi’i gwneud i warchod y bwlch hwnnw.[[cite:mar-ffoulkes]] Galwodd Samuel Lewis, yn 1834, hi’n ‘wersyll Brythonig helaeth "
        "iawn ar gopa bryn uchel’, a’i gosod wrth ochr Pen y Cloddiau fel un o’r ddau waith mawr ar ymyl plwyf Nannerch.[[cite:mar-lewis]]",
        "## Caer Fach â Muriau Mawr",
        "Mae’r gaer yn hirgrwn, tua 175 llath o’r gogledd i’r de a 155 llath ar draws.[[cite:mar-coflein]] Mae’n un o gaerau "
        "lleiaf Bryniau Clwyd, a hefyd yn un o’r rhai a godwyd amlycaf i amddiffyn.[[cite:mar-powell]] Ar y de-orllewin, y de a’r "
        "dwyrain mae’r mynydd yn disgyn yn serth, ac yno roedd un rhagfur yn ddigon: mae’n rhedeg fel teras o gwmpas y llethr, ac "
        "mae’r chwarel a gloddiwyd y tu ôl iddo am gerrig yn gadael sgarp sy’n edrych ar yr olwg gyntaf fel ail ragfur o fewn y "
        "cyntaf.[[cite:mar-coflein]] Nododd J. Forde-Johnston, a arolygodd gaerau’r gogledd ar gyfer papur yn 1964, fod y silff syml "
        "hon, a daflwyd allan o’r ffos chwarel, yn gwneud tua dwy ran o dair o’r cylch.[[cite:mar-fieldwork]]",
        "Ar y gogledd, lle mae’r llethrau’n fwynach, y gosododd yr adeiladwyr eu nerth. Yno mae dau ragfur cryf â ffosydd yn "
        "codi un uwchben y llall.[[cite:mar-coflein]] Mae swyddfa’r dirwedd genedlaethol yn eu cyfrif ymhlith cloddiau a ffosydd "
        "mwyaf holl fryngaerau’r ardal, ac yn 2015 roeddent yn dal i sefyll hyd at chwe throedfedd o uchder.[[cite:mar-aonb,mar-powell]] "
        "Gwelodd Pennant ‘ddwy ffos o ddyfnder aruthrol, â chloddiau addas ar yr ochrau y gellir eu dringo’, ac ar yr ochr serth "
        "‘deras llyfn, wedi’i lefelu ar hyd y bryn’.[[cite:mar-pennant]] Mesurodd Ffoulkes y gweithiau gogleddol yn bymtheg neu "
        "ugain troedfedd o waelod y ffos i ben y clawdd, a chafodd eu bod o bridd a cherrig rhydd wedi’u pentyrru ynghyd.[[cite:mar-ffoulkes]]",
        "Darllenwyd trefn codi’r cloddiau mewn dwy ffordd. Credai Forde-Johnston mai’r clawdd mewnol ar y gogledd a ddaeth "
        "gyntaf; cafodd arolwg yn 2006 gan Engineering Archaeology Services mai’r cloddiau allanol sydd hynaf.[[cite:mar-aonb]] Mae "
        "Atlas y Bryngaerau’n dilyn yr arolwg newydd: codwyd y rhagfur allanol, uwch, yn gyntaf, ac ychwanegwyd yr un mewnol yn "
        "ddiweddarach, felly tyfodd y gaer yn gryfach dros amser.[[cite:mar-atlas]] Ar hyd y gorllewin mae’r cloddiau’n isel, ac "
        "yno maent yn dal i nodi’r ffin rhwng Sir y Fflint a Sir Ddinbych.[[cite:mar-aonb]]",
        "## Y Porth â Chrafangau",
        "Mae un porth, ar y gogledd-ddwyrain. Saif ar ymyl y llethrau serth ac mae’n defnyddio eu llinell, fel bod rhaid i bawb a "
        "ddeuai i mewn nesáu ar osgo, ar hyd wyneb yr amddiffynfeydd.[[cite:mar-coflein]] Mae pennau’r rhagfur yn troi i mewn bob "
        "ochr i’r dramwyfa, ac maent yn crymu fel crafangau.[[cite:mar-atlas]] Cofnododd Forde-Johnston gelloedd gwarchod yn y "
        "pennau a drowyd i mewn, ystafelloedd bach lle gellid gwylio’r porth.[[cite:mar-aonb,mar-atlas]] Disgrifiodd Ffoulkes, ganrif "
        "ynghynt, yr un peth yn ei eiriau ei hun: un porth, ‘wedi’i warchod gan glawdd bob ochr yn ymwthio sawl troedfedd i’r tu "
        "mewn’.[[cite:mar-ffoulkes]]",
        "Mae pyrth o’r fath yn perthyn i deulu ar y bryniau. Mae gan borth dwyreiniol Penycloddiau, filltir i ffwrdd, yr un cynllun "
        "wedi’i droi i mewn, ac felly porth Moel y Gaer uwchben Bodfari.[[cite:mar-atlas]] Rhannai adeiladwyr caerau Bryniau Clwyd "
        "un ffordd o wneud mynedfa’n gryf.",
        "## O Fewn y Rhagfuriau",
        "Y tu mewn, mae’r tir yn codi’n raddol at gopa crwn.[[cite:mar-coflein]] Mae teras llydan yn rhedeg y tu ôl i’r rhagfuriau "
        "ar y gogledd a’r dwyrain, a phan losgwyd y grug yn 1938 gellid gweld sawl llwyfan gwastad ar gyfer adeiladau.[[cite:mar-coflein]] "
        "Dim ond dau neu dri a gafwyd mewn arolwg diweddarach, wedi’u clystyru o gwmpas y porth.[[cite:mar-atlas]] Ar y copa ei hun "
        "mae twmpath a allai fod yn fan claddu o Oes yr Efydd, yn hŷn na’r gaer, ac mae olion chwarela diweddarach ar yr ymyl "
        "ddeheuol.[[cite:mar-aonb]]",
        "Nid oes ffynnon ar y bryn. Chwiliodd Ffoulkes am un ac ni chafodd ffynnon na phydew yn unman ar y mynydd, ac mae’r nant "
        "agosaf yn rhedeg tua chwarter milltir y tu allan i’r gaer.[[cite:mar-ffoulkes,mar-atlas]] Credai Pennant na fwriadwyd "
        "caerau heb ddŵr ar gyfer byw’n hir, ond eu bod yn ‘lloches dros dro i’w teuluoedd, eu gyrroedd a’u preiddiau ar ymosodiad "
        "sydyn’, tra ‘cadwai’r gwŷr ymladd y maes’.[[cite:mar-pennant]] Daeth Ffoulkes i’r un farn am Foel Arthur: pwy bynnag a’i "
        "daliai, a’i daliai am gyfnodau byr.[[cite:mar-ffoulkes]]",
        "## Cloddio 1849",
        "Y dyn cyntaf i gloddio ar Foel Arthur oedd y Parch. W. Wynne Ffoulkes, yn hydref 1849.[[cite:mar-atlas,mar-ffoulkes]] "
        "Gweithiai dros deulu Middleton o Gastell Rhuthun, ac yn yr un wythnosau cloddiodd ar Foel Fenlli ac ar Foel y "
        "Gaer.[[cite:mar-aonb,mar-ffoulkes]] Moel Arthur oedd yr olaf o’r tair. Erbyn hynny roedd ei arian wedi darfod a’r "
        "tywydd mor oer fel y bu rhaid iddo roi’r gorau iddi ar ddiwedd ei bedwaredd wythnos.[[cite:mar-ffoulkes]]",
        "Ychydig a gafodd. Ar y gogledd-orllewin roedd darn neu ddau o grochenwaith coch bras, a gymerodd yn Rhufeinig, gwythiennau "
        "o bridd du, darnau o flaenau saethau neu gyllyll fflint, a haearn wedi rhydu.[[cite:mar-ffoulkes]] Noda’r Comisiwn "
        "Brenhinol nad yw ei ddisgrifiad o’r crochenwaith yn ddigon llawn i ddweud ai Rhufeinig ydoedd ynteu hŷn.[[cite:mar-coflein]] "
        "Barnodd Graeme Guilbert, wrth adolygu’r cloddio Fictoraidd hwn yn 2018, y bydd yr hyn a gafodd Ffoulkes ar y tri bryn yn "
        "aros yn aneglur nes cloddio llawer mwy a gofalus.[[cite:mar-guilbert]]",
        "Roedd ei ddarganfyddiad rhyfeddaf ychydig i’r de o’r porth, tua throedfedd dan y dywarchen. Yno, ochr yn ochr â’r rhagfur, "
        "roedd dau ddarn solet o furio cerrig sych. Roedd y mwyaf yn bedair troedfedd ar ddeg o hyd ac wyth troedfedd o drwch, yn "
        "grwn ar y ddau ben, tua thair troedfedd o uchder ar hyd y rhan fwyaf ohono, ac wedi’i godi â’i gefn at y graig; roedd ei "
        "wyneb wedi’i orffen fel mur. Roedd y lleiaf yn drionglog, tua chwe throedfedd wrth bedair, ac ar un o’i gerrig gorweddai "
        "lwmp bach o ludw, â rhagor o ludw a sglodion fflint yn y pridd o gwmpas y ddau.[[cite:mar-ffoulkes]]",
        "Ni allai Ffoulkes ddyfalu eu diben. Fe’u tynnodd i lawr yn y gobaith o gael rhywbeth odanynt, ‘ac edifarheais wedyn imi "
        "wneud hynny’.[[cite:mar-ffoulkes]] Nid oes dim ohonynt ar ôl heddiw.[[cite:mar-coflein]] Awgrymodd awduron diweddarach y "
        "gallai’r cerrig, â’r lludw a’r fflint o’u cwmpas, fod wedi’u gwneud ar gyfer offrymau.[[cite:mar-atlas]]",
        "## Yr Hen Wraig a’r Storm",
        "Cofnododd Ffoulkes yr hyn a ddywedodd pobl yr ardal wrtho, a dyna ran gyfoethocaf ei adroddiad. Dangosai traddodiad lleol "
        "y bryn ‘fel cartref tywysog, ac fel man wedi’i swyno rhag rhaw’r hynafiaethydd’.[[cite:mar-ffoulkes]] Un noson wlyb, wrth "
        "i’w weithwyr gerdded adref ar ôl diwrnod o law trwm, siaradodd hen wraig â hwy yn Gymraeg: ‘Pwy bynnag a gloddia yno, "
        "fe’i gyrrir ymaith bob amser gan daranau, a mellt, a storm; cawsoch chwithau’r un driniaeth â phawb arall a fentrodd.’[[cite:mar-ffoulkes]]",
        "Roedd rhagor. Credid bod trysor wedi’i gladdu yn y gaer mewn cist haearn â modrwy’n ddolen, a bod y fan yn aml wedi’i "
        "goleuo liw nos gan olau nad oedd o’r byd hwn. Roedd sawl un wedi gweld y golau. Roedd rhai, yn fwy ffodus na’r lleill, "
        "hyd yn oed wedi gafael yn nolen y gist, ‘pan gipiodd tymestl wyllt hi o’u gafael hy’.[[cite:mar-ffoulkes]]",
        "Cynigiodd Ffoulkes ddau ddarlleniad o’r stori. Gallai gadw enwogrwydd rhyw bennaeth mawr a ddaliodd y bryn ac a enillodd "
        "rym a bri yno; neu gallai fod wedi’i lledu gan bobl a gafodd drysor ar y bryn mewn gwirionedd ac a fynnai gadw eraill "
        "draw. Clywsai ddigon ar Fryniau Clwyd i gredu bod trysor wedi’i gael arnynt a’i gludo ymaith yn dawel.[[cite:mar-ffoulkes]] "
        "Y naill ffordd neu’r llall, daliai traddodiad yr ardal fod y bryn yn fan o rym, wedi’i gadw gan y tywydd ei hun.",
        "## Enw Pwy Sydd ar y Bryn",
        "Rhoddodd Pennant, y cyntaf i ysgrifennu am y gaer, ei ystyr plaen i’r enw: Moel Arthur yw’r bryn ‘efallai er anrhydedd i’n "
        "tywysog enwog’.[[cite:mar-pennant]] Pwysodd Ffoulkes ddau Arthur. Ym mywyd "
        "y Brenin Arthur gan Joseph Ritson cafodd ŵr llai, ‘Iardurus neu Iarddur ab Diwrig’, na wyddid dim mwy amdano. Y llall "
        "oedd y Brenin Arthur enwog ei hun.[[cite:mar-ffoulkes]]",
        "Cofiodd Ffoulkes i Arthur ymladd ei nawfed frwydr yn Ninas y Lleng, a gymerai naill ai’n Gaer neu’n Gaerllion ar Wysg. Os "
        "Caer oedd hi, rhesymai, gallai’r bryn fod wedi cael ei enw oddi wrth ryw orchest gan Arthur bryd hynny, gan ei fod o fewn "
        "pum milltir ar hugain i Gaer.[[cite:mar-ffoulkes]] Cyfeiriodd hefyd at Fwrdd Arthur, ddeuddeg neu dair milltir ar ddeg i’r "
        "gorllewin dros y Dyffryn, ger Mynydd y Gaer uwchben Llannefydd, lle cedwir enw Arthur yn y tir yntau.[[cite:mar-ffoulkes]]",
        "Mae’r bryn yn cadw’r enw hyd heddiw, ar y map ac ar wefusau’r rhai sy’n ei gerdded. Mae’n un o’r mannau yng ngogledd-"
        "ddwyrain Cymru lle gosodwyd enw Arthur ar y tir ei hun, ar gopa caer a gododd y Brythoniaid.",
        "## Bwyeill 1962",
        "Ym mis Medi 1962, y bore ar ôl storm law drom, roedd bachgen ysgol o Bromborough yn Swydd Gaer o’r enw Paul Radcliffe yn "
        "cerdded o fewn amddiffynfeydd Moel Arthur. Roedd glaw’r nos wedi achosi tirlithriad bach ar y tir llethrog, ac ynddo "
        "gorweddai tair bwyell fflat.[[cite:mar-axes]] Fe’u cafwyd yn rhan ddeheuol y gaer.[[cite:mar-atlas]]",
        "Mae’r bwyeill o gopr, ac maent yn fflat, heb fflansiau a socedi bwyeill efydd diweddarach.[[cite:mar-aonb,mar-axes]] Mae "
        "hynny’n eu gwneud yn rhai o offer metel cynharaf Cymru. Gosododd J. Forde-Johnston, a’u cyhoeddodd yn 1964, y celc bach "
        "yn erbyn ‘diwydiant efydd trefnus cyfnodau diweddarach’ a welir yng nghelciau mwy ac amrywiol Oes yr Efydd ddatblygedig.[[cite:mar-axes]] "
        "Maent o’r math Gwyddelig.[[cite:mar-atlas]]",
        "Defnyddiodd arolwg diweddarach o waith metel cynnar yng Nghymru gelc Moel Arthur fel nod. Cafodd fod metel cyntaf y "
        "gogledd yn dilyn cynlluniau Gwyddelig a ffyrdd Gwyddelig o weithio, ac mai yn y gogledd, lle ceir mwynau a mowldiau, "
        "‘gwybodaeth oedd y nwydd a fewnforiwyd yn ôl pob tebyg, gan arwain at ddatblygu gwaith lleol’.[[cite:mar-address]] Saif "
        "y tair bwyell ar Foel Arthur ger dechrau’r stori honno: daeth y grefft o weithio metel i fryniau’r gogledd-ddwyrain, a "
        "gwnaeth y bobl yno hi’n eiddo iddynt eu hunain.",
        "Pam y gadawyd y bwyeill ar y copa, ni chofnododd neb. Ond mae celc a osodwyd ar ben bryn uchel, ganrifoedd lawer cyn codi "
        "unrhyw ragfur yno, yn dangos bod Moel Arthur yn fan arbennig i bobl y Dyffryn ymhell cyn iddi droi’n gaer.[[cite:mar-axes,mar-atlas]]",
        "## Tanau ar y Llethr Gogledd-orllewinol",
        "Yn yr unfed ganrif ar hugain mae cloddwyr wedi dod i’r bryn eto. Mae gwirfoddolwyr Grŵp Archaeoleg Bryniau Clwyd "
        "wedi gwneud arolygon geoffisegol a chloddio ar y llethrau islaw’r gaer y rhan fwyaf o "
        "hafau.[[cite:mar-aonb,mar-atlas]] Cedwir eu hadroddiad ar dymor 2017, gan Dr Wendy Whitby a Karen Lowery, yn archif "
        "genedlaethol y Comisiwn Brenhinol.[[cite:mar-coflein]]",
        "Daeth eu darganfyddiad enwocaf o lethrau gogledd-orllewinol y bryn. Cododd arolwg geoffisegol ymateb magnetig cryf yno, a "
        "phan gloddiodd y gwirfoddolwyr, cawsant bwll dyfrlawn yn llawn cerrig llosg a golosg.[[cite:mar-firepit]] Dyddiwyd y golosg "
        "drwy radiocarbon i rhwng 2617 a 2462 CC. Twmpath llosg yw’r enw ar safle o’r fath, a hwn oedd un o’r rhai cyntaf y gwyddys "
        "amdanynt yn y gogledd-ddwyrain.[[cite:mar-firepit]] Câi cerrig eu twymo mewn tân a’u gollwng i ddŵr yn y pwll; awgrymodd "
        "y cloddwyr goginio, bragu, neu dŷ chwys fel sawna.[[cite:mar-firepit]] Gweithiodd myfyrwyr Coleg Cambria ac Ymddiriedolaeth "
        "Archaeolegol Clwyd-Powys wrth eu hochr.[[cite:mar-firepit]]",
        "Mae’r llethrau wedi rhoi rhagor. Cafwyd fflintiau wedi’u gweithio o’r Oes Neolithig ac Oes yr Efydd Gynnar mewn cloddio "
        "cynharach, yn eu plith flaen saeth â barbau a choes, ac mae’r grŵp wedi cael popty posibl hŷn na’r twmpath llosg ac offer o "
        "fflint, chert a chalchfaen.[[cite:mar-firepit,mar-aonb]] Cafwyd fflint wedi’i weithio o’r Oes Fesolithig, oes yr helwyr, "
        "ger y bryn hefyd.[[cite:mar-atlas]] Daeth pobl i’r mynydd hwn am filoedd o flynyddoedd cyn codi’r gaer.",
        "## Gofalu am y Bryn",
        "Mae Moel Arthur o fewn Parc Gwledig Moel Famau, dan ofal Cyngor Sir Ddinbych, ac mae ei grug yn rhan o safle a "
        "warchodir er mwyn natur.[[cite:mar-atlas]] Mae Llwybr Clawdd Offa’n rhedeg o gwmpas ochr y gaer.[[cite:mar-atlas]] O 2006 i "
        "2011 roedd y bryn yn rhan o brosiect Grug a Bryngaerau, a ariannwyd gan Gronfa Dreftadaeth y Loteri, a arolygodd y gaer, "
        "ei hesbonio i ymwelwyr a gofalu am y llwybrau a gerddant.[[cite:mar-atlas]] Mae’r rhagfuriau wedi goroesi’n dda.[[cite:mar-atlas]]",
        "## Y Gaer a’i Phobl",
        "Y bobl a gododd y cloddiau hyn oedd Brythoniaid Bryniau Clwyd. Pan ddaeth byddin Rhufain y ffordd hon gyntaf, cofnoda "
        "Tacitus iddi gael ei gyrru yn erbyn y Cangi, a’u tir yn cael ei ddifrodi; safai caerau’r bryniau yn y tir hwnnw.[[cite:mar-tacitus]] A oedd Moel Arthur yn dal i gael ei dal pan ddaeth y "
        "llengoedd, nid yw’r ddaear wedi dweud eto, ond credai Ffoulkes ei bod ‘o adeiladwaith Cymro-Frythonig’, gwaith y bobl "
        "frodorol, fel Moel Fenlli.[[cite:mar-ffoulkes]]",
        "Mae Moel Arthur yn fach, ond mae’n gyflawn. Mae ganddi’r bryn serth a’r cloddiau cryf ar yr ochr hawdd, y porth â’i "
        "grafangau crwm a’i ystafelloedd gwarchod, twmpath copa oes hŷn, a golygfa ar hyd yr holl gadwyn o gaerau o Benycloddiau i "
        "Foel Famau.[[cite:mar-coflein,mar-atlas,mar-aonb]] Mae ei stori’n rhedeg o fflintiau’r helwyr a thanau’r twmpath llosg, "
        "drwy fwyeill copr y gweithwyr metel cyntaf a rhagfuriau’r Brythoniaid, at yr hen wraig a rybuddiodd gloddwyr 1849 y "
        "byddai’r bryn yn anfon storm atynt, ac at y gwirfoddolwyr sy’n cloddio yno heddiw yn ofalus. Drwy’r cyfan mae’r copa wedi "
        "cadw enw Arthur, caer y Brythoniaid yn sefyll yng nghanol y bryniau a warchodai Ddyffryn Clwyd.[[cite:mar-pennant,mar-ffoulkes,mar-axes,mar-firepit]]",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-foel-fenlli.html | Moel Fenlli",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> person-arthur.html | Arthur",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> event-rome-meets-the-deceangli.html | Rhufain a’r Deceangli",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
