"""Pen y Crug, Brecon: the great multivallate hillfort on the hill north-west of Brecon, looking across the Usk to the
Roman fort of Y Gaer. Ten-minute hillfort page, batch 3 (17 December 2026), writer b. Place id "pen-y-crug", so the page
is place-pen-y-crug.html. Same format as src/place_long_hillfort_mynydd_y_gaer.py.

Sources read 17 Dec 2026 (prefix pcr-): Coflein (RCAHMW) 92058 Pen-y-Crug, with T. Driver's notes of 2010 and 2014 from
the Brecknock Inventory (1986); Coflein 92001 Brecon Gaer Roman fort; Bannau Brycheiniog National Park Authority page on
Pen-y-Crug; Theophilus Jones, A History of the County of Brecknock (vol. II 1809; Glanusk edition vol. II, 1909, pp. 133–135, with
John Strange's account of 1774); H. N. Savory, 'Prehistoric Brecknock', Brycheiniog 1 (1955); Archaeologia Cambrensis 1853
and 1903 (excursions) via Welsh Journals, NLW; Peter Guest, Britannia 53 (2022); Tacitus, Annals XII (MIT).
House rules (EDITORIAL.md): the Silures are Britons; distances in miles; heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/search?query="

CITES["pcr-coflein"] = src(
    "Coflein 92058", "Coflein 92058", "Pen-y-Crug; Pen y Crug Hillfort (NPRN 92058)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): T. Driver, 7 December 2010, paraphrasing the "
    "Brecknock Inventory part ii (1986), pp. 68–70; T. Driver, site visit 15 December 2014",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): T. Driver, 7 Rhagfyr 2010, yn aralleirio Rhestr Brycheiniog rhan ii (1986), tt. "
    "68–70; T. Driver, ymweliad 15 Rhagfyr 2014",
    "A large, oval, multivallate hillfort enclosing the summit of a prominent, isolated hill about 1¼ miles north-west of the "
    "meeting of the Usk and Honddu at Brecon; ‘one of the great achievements in planning and construction of Iron Age Wales’; "
    "the interior rises to a peak of 330 m; for most of the circuit four ramparts and a counterscarp bank, three on the steeper "
    "west; banks of earth and stone, probably by ‘downward construction’, with a quarry ditch behind the innermost; inside "
    "182 m by 134 m, 1.92 ha; the whole fort 4.29 ha; outer faces up to 5.2 m high; quarrying has damaged the outer defences. "
    "2014: the steep inner and second ramparts were originally stone-walled, confirmed by traces of neat walling where erosion "
    "has exposed the face; intervening ramparts often little more than a palisade footing and terrace; five lines of defence "
    "on the east and north, the northern ramparts among the tallest; neat terminals flank the main south-east gateway; scarp "
    "terraces on the steep south-west keep the look of many ramparts from afar; on the north-west the builders chose a point "
    "to split one rampart into two, still visible.",
    "Bryngaer fawr, hirgrwn, amlgloddiog yn amgáu copa bryn amlwg ar ei ben ei hun tua milltir a chwarter i’r gogledd-orllewin "
    "o gymer Wysg a Honddu yn Aberhonddu; un o gampau mawr cynllunio ac adeiladu Cymru Oes yr Haearn; y tu mewn yn codi i "
    "gopa 330 m; am y rhan fwyaf o’r cylch pedwar rhagfur a gwrthglawdd, tri ar y gorllewin mwy serth; cloddiau o bridd a "
    "cherrig, drwy ‘adeiladu tuag i lawr’ mae’n debyg, â ffos chwarel y tu ôl i’r un mewnol; y tu mewn 182 m wrth 134 m, "
    "1.92 ha; y gaer gyfan 4.29 ha; wynebau allanol hyd at 5.2 m o uchder; mae chwarelu wedi niweidio’r amddiffynfeydd "
    "allanol. 2014: roedd y rhagfur mewnol a’r ail yn waliau cerrig yn wreiddiol, fel y dengys olion waliau taclus lle mae "
    "erydu wedi dinoethi’r wyneb; y rhagfuriau rhyngddynt yn aml fawr mwy na sylfaen palis a theras; pum llinell amddiffyn ar "
    "y dwyrain a’r gogledd, y rhagfuriau gogleddol ymhlith y talaf; pennau taclus bob ochr i’r prif borth de-ddwyreiniol; "
    "terasau ar y de-orllewin serth yn cadw golwg llawer o ragfuriau o bell; ar y gogledd-orllewin dewisodd yr adeiladwyr fan "
    "i hollti un rhagfur yn ddau, sydd i’w weld o hyd.",
    url=_COF + "92058")

CITES["pcr-bnpa"] = src(
    "National Park: Pen-y-Crug", "Parc Cenedlaethol: Pen-y-Crug", "Pen-y-Crug",
    "Bannau Brycheiniog National Park Authority (owner and manager of the site)",
    "Awdurdod Parc Cenedlaethol Bannau Brycheiniog (perchennog a rheolwr y safle)",
    "The visible remains date to the Iron Age (about 800 BC to AD 75), with some evidence of possible earlier occupation; the "
    "ramparts were once stone and earth revetments with a wooden palisade on top; a single well-guarded entrance on the "
    "south-east; round houses, stock pens and granaries once stood inside; it may have been an important political, social and "
    "religious centre; views over the central Bannau Brycheiniog and to the neighbouring hillforts of Coed Fenni Fach and Twyn "
    "y Gaer on Mynydd Illtud; in the 18th and 19th centuries parts of the hill held a brick and tile works and quarry; the site "
    "is common land owned and managed by the National Park Authority.",
    "Mae’r olion gweladwy yn dyddio o Oes yr Haearn (tua 800 CC i 75 OC), â pheth tystiolaeth o breswylio cynharach posibl; "
    "roedd y rhagfuriau gynt yn waliau cynnal o garreg a phridd â phalis pren ar eu pen; un fynedfa wedi’i gwarchod yn dda ar "
    "y de-ddwyrain; safai tai crwn, corlannau ac ysguboriau y tu mewn; efallai iddi fod yn ganolfan wleidyddol, gymdeithasol a "
    "chrefyddol bwysig; golygfeydd dros ganol Bannau Brycheiniog ac at fryngaerau cyfagos Coed Fenni Fach a Thwyn y Gaer ar "
    "Fynydd Illtud; yn y 18fed a’r 19eg ganrif roedd gwaith brics a theils a chwarel ar rannau o’r bryn; tir comin yw’r safle, "
    "yn eiddo i’r Awdurdod Parc Cenedlaethol ac yn cael ei reoli ganddo.",
    url="https://beacons-npa.gov.uk/?p=19648")

CITES["pcr-jones"] = src(
    "Theophilus Jones, 1809", "Theophilus Jones, 1809", "A History of the County of Brecknock, vol. II",
    "Theophilus Jones (1809), enlarged by Sir Joseph Bailey, Lord Glanusk (Brecknock, 1909), pp. 133–135; Internet Archive",
    "Theophilus Jones (1809), wedi’i helaethu gan Syr Joseph Bailey, yr Arglwydd Glanusk (Aberhonddu, 1909), tt. 133–135; Internet Archive",
    "On the Gaer: John Strange visited it in 1774 (his paper in Archaeologia vol. I); a parallelogram of 624 by 426 feet on the "
    "angle between the Usk and the Ysgir, its wall’s foundation entire, three to six feet high in places on the north and east, nearly 7½ feet thick, like the walls of Caerleon and Caerwent, the farmhouse built in its north-west corner; an old Roman causeway within half a mile of Gaer house; the Maen y Morwynion stone beside the road from Brecon to Gaer, its inscription defaced, read by Henry Thomas of Slwch as ‘ALANCINA CIVIS, ET CONJUNX. H.S. EST’; a brick stamped LEG II AUG and gold coins of Nero and "
    "a silver coin of Trajan found there. On Pen y crug: Strange took it to mean ‘the chief heap or burrow’, whereas ‘Pen y crug "
    "is the summit of the mount or hillock, which at once points out the situation of the camp’; ‘of an oval figure and "
    "surrounded with three very deep ditches, it appears to be one of the most curious and best preserved remains of that kind "
    "throughout the principality’; 200 yards north to south by 144; the western and south-western sides nearly precipitous; "
    "the ditches in most places five or six yards deep; the entrance from the south. Another camp in Benni wood, and one on "
    "Slwch, formerly Penginger or Pen cefn y gaer, with a double ditch.",
    "Am Y Gaer: ymwelodd John Strange â hi yn 1774 (ei bapur yn Archaeologia cyf. I); paralelogram 624 wrth 426 troedfedd ar "
    "yr ongl rhwng Wysg ac Ysgir, sylfaen ei mur yn gyfan, tair i chwe throedfedd o uchder mewn mannau ar y gogledd a’r dwyrain, bron 7½ troedfedd o drwch, fel muriau Caerllion a Chaer-went, y ffermdy yn ei chornel ogledd-orllewinol; hen sarn Rufeinig o fewn hanner milltir i dŷ’r Gaer; Maen y Morwynion wrth y ffordd o Aberhonddu i’r Gaer, ei arysgrif wedi treulio, a ddarllenwyd gan Henry Thomas o’r Slwch fel ‘ALANCINA CIVIS, ET CONJUNX. H.S. EST’; cafwyd yno fricsen â’r stamp LEG II AUG a darnau aur Nero "
    "a darn arian Trajan. Am Ben y crug: tybiai Strange mai ‘y prif bentwr neu dwmpath’ oedd yr ystyr, ond ‘pen y crug yw copa’r "
    "twmpath neu’r bryncyn, sy’n dangos ar unwaith safle’r gwersyll’; ‘o ffurf hirgrwn ac wedi’i amgylchynu gan dair ffos ddofn "
    "iawn, ymddengys yn un o’r olion rhyfeddaf a gorau eu cadw o’r math hwnnw drwy’r dywysogaeth’; 200 llath o’r gogledd i’r de "
    "wrth 144; yr ochrau gorllewinol a de-orllewinol bron yn glogwyni; y ffosydd yn y rhan fwyaf o leoedd yn bum neu chwe llath "
    "o ddyfnder; y fynedfa o’r de. Gwersyll arall yng nghoed y Fenni, ac un ar y Slwch, gynt Penginger neu Ben cefn y gaer, â "
    "ffos ddwbl.",
    url="https://archive.org/details/historyofcountyo02jone")

CITES["pcr-savory"] = src(
    "Brycheiniog 1, 1955", "Brycheiniog 1, 1955", "Prehistoric Brecknock",
    "H. N. Savory, Brycheiniog 1 (Brecknock Society, 1955), pp. 79–125, Plate VIII and Fig. 7; Welsh Journals, National Library of Wales",
    "H. N. Savory, Brycheiniog 1 (Cymdeithas Brycheiniog, 1955), tt. 79–125, Plât VIII a Ffig. 7; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Pen y Crug, on the hill north-west of Brecon, ‘has three massive inner ramparts and two weaker outer ramparts tiered round "
    "the top of the hill and flanking, with their successive inturns, the narrow passageway leading up to the entrance’; "
    "‘unlike so many well-preserved hill-forts in the Marches, Pen y Crug is not masked by trees and it can be readily studied’ "
    "as a classical example; an air view is Plate VIII, 3, and its plan is in Fig. 7, Examples of Early Iron Age earthworks.",
    "Mae gan Ben y Crug, ar y bryn i’r gogledd-orllewin o Aberhonddu, dri rhagfur mewnol anferth a dau ragfur allanol gwannach "
    "yn haenau o gwmpas pen y bryn, ac â’u troadau olynol yn ffinio’r llwybr cul sy’n arwain i fyny at y fynedfa; yn wahanol i "
    "gymaint o fryngaerau da eu cadw yn y Gororau, nid yw Pen y Crug dan goed a gellir ei hastudio’n rhwydd fel enghraifft "
    "glasurol; awyrlun yw Plât VIII, 3, a’i chynllun yn Ffig. 7.",
    url=_WJ + "Pen+y+Crug+classical+example+ramparts")

CITES["pcr-cambrians"] = src(
    "Arch. Camb. 1853, 1903", "Arch. Camb. 1853, 1903", "Excursions of the Cambrian Archaeological Association at Brecon",
    "Archaeologia Cambrensis, new series no. 15 (1853), p. 76, and 6th series vol. 3 (1903), p. 194; Welsh Journals, NLW",
    "Archaeologia Cambrensis, cyfres newydd rhif 15 (1853), t. 76, a 6ed gyfres cyf. 3 (1903), t. 194; Cylchgronau Cymru, LlGC",
    "1853: the proposed excursions from Brecon included ‘Brecknock Castle, Maendu Well, Crug, Fenni, Gaer, Maen y morwynion’. "
    "1903: the party went along the north bank of the Usk to Y Gaer (Bannium), and ‘Pen-y-crug was visited on foot from Penoyre’.",
    "1853: roedd y teithiau arfaethedig o Aberhonddu yn cynnwys Castell Aberhonddu, Ffynnon Maendu, y Crug, y Fenni, Y Gaer a "
    "Maen y Morwynion. 1903: aeth y cwmni ar hyd glan ogleddol Wysg i’r Gaer (Bannium), ac ymwelwyd â Phen-y-crug ar droed o "
    "Benoyre.",
    url=_WJ + "Pen-y-crug+camp+Brecon")

CITES["pcr-coflein-gaer"] = src(
    "Coflein 92001", "Coflein 92001", "Brecon Gaer Roman Fort (NPRN 92001)",
    "RCAHMW, J. Wiles, 5 December 2007", "CBHC, J. Wiles, 5 Rhagfyr 2007",
    "A Roman auxiliary fort, a round-angled rectangle about 195 m by 146 m (2.8 ha); dug in 1924–25 by Mortimer Wheeler of the "
    "National Museum of Wales; held by a cavalry unit some 500 strong in the late first and earlier second century, with "
    "occupation of some kind to the end of the Roman period; first of turf and timber, then rebuilt in stone, with a small "
    "bath house and a large drill hall; a large settlement outside with streets and strip buildings; the west, south and east "
    "gates are consolidated and on view.",
    "Caer gynorthwyol Rufeinig, petryal â chorneli crwn tua 195 m wrth 146 m (2.8 ha); cloddiwyd yn 1924–25 gan Mortimer "
    "Wheeler o Amgueddfa Genedlaethol Cymru; daliwyd gan uned o wŷr meirch tua 500 o gryfder ddiwedd y ganrif gyntaf a dechrau’r "
    "ail, â rhyw fath o breswylio hyd ddiwedd y cyfnod Rhufeinig; o dywyrch a phren yn gyntaf, yna wedi’i hailgodi mewn carreg, "
    "â baddondy bach a neuadd ddril fawr; anheddiad mawr y tu allan â strydoedd ac adeiladau stribed; mae pyrth y gorllewin, y "
    "de a’r dwyrain wedi’u cyfnerthu ac i’w gweld.",
    url=_COF + "92001")

CITES["pcr-guest"] = src(
    "Britannia, 2022", "Britannia, 2022", "The Forum-Basilica at Caerwent (Venta Silurum): A History of the Roman Silures",
    "Peter Guest, Britannia 53 (2022), pp. 227–267", "Peter Guest, Britannia 53 (2022), tt. 227–267",
    "The Silures first met the Roman army as early as 47 or 48 in its pursuit of Caratacus, and ‘resisted repeated efforts to "
    "subdue them’; by the time Frontinus arrived as governor in 73 or 74, Roman soldiers had been stationed in forts at "
    "Cardiff, Abergavenny, Pen-y-Gaer and Cefn-Brynich on the Usk and Clyro on the Wye for up to 20 years; Cefn-Brynich is a "
    "recently discovered Claudio-Neronian fort in the Usk valley (Davies and Driver 2015); Frontinus’s campaign seems to have "
    "ended by 77.",
    "Daeth y Silwriaid ar draws y fyddin Rufeinig mor gynnar â 47 neu 48 wrth iddi ymlid Caradog, a gwrthsefyll ymdrechion "
    "mynych i’w darostwng; erbyn i Frontinus gyrraedd yn llywodraethwr yn 73 neu 74, roedd milwyr Rhufeinig wedi’u lleoli ers "
    "hyd at 20 mlynedd mewn caerau yng Nghaerdydd, y Fenni, Pen-y-Gaer a Chefn Brynich ar Wysg a Chleirwy ar Wy; caer o oes "
    "Claudius a Nero a ddarganfuwyd yn ddiweddar yn nyffryn Wysg yw Cefn Brynich (Davies a Driver 2015); mae’n ymddangos i "
    "ymgyrch Frontinus ddod i ben erbyn 77.",
    url="https://doi.org/10.1017/S0068113X21000489")

CITES["pcr-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapters 32–40",
    "Tacitus, about AD 116; translated by A. J. Church and W. J. Brodribb; Internet Classics Archive, MIT",
    "Tacitus, tua 116 OC; cyfieithiad A. J. Church a W. J. Brodribb; Internet Classics Archive, MIT",
    "‘On the Silures neither terror nor mercy had the least effect; they persisted in war and could be quelled only by legions "
    "encamped in their country’; Caratacus ‘by many an indecisive and many a successful battle had raised himself far above all "
    "the other generals of the Britons’; ‘conspicuous above all in stubborn resistance were the Silures’.",
    "Ni chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid; daliasant ati i ryfela ac ni ellid eu tawelu ond gan "
    "lengoedd yn gwersylla yn eu gwlad; trwy lawer brwydr amhendant a llawer brwydr lwyddiannus roedd Caradog wedi codi ymhell "
    "uwchlaw holl gadfridogion eraill y Brythoniaid; y Silwriaid oedd amlycaf eu gwrthsafiad ystyfnig.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")

LONG["pen-y-crug"] = dict(
    en=[
        "Pen y Crug is the hill that stands guard over Brecon. On its summit, ring within ring, the Britons built one of the "
        "finest hillforts in Wales: four great ramparts and an outer bank wrapped around the top of the hill, rising tier upon "
        "tier to the open crown, with one guarded gate on the south-east. The Royal Commission on the Ancient and Historical "
        "Monuments of Wales calls it one of the great achievements in planning and construction of Iron Age Wales.[[cite:pcr-coflein]] "
        "Across the valley below it lies Y Gaer, the fort that Rome built to hold the Silures, so that from one hilltop the "
        "whole story of the Britons and the legions can be read on the land.[[cite:pcr-coflein-gaer]]",
        "|| Where | The hill about 1¼ miles north-west of the meeting of the Usk and Honddu at Brecon[[cite:pcr-coflein]]",
        "|| Height | The summit 330 metres (about 1,080 feet) above the sea[[cite:pcr-coflein]]",
        "|| The fort | About 4¾ acres inside, about 10½ acres in all, inside four or five ramparts[[cite:pcr-coflein]]",
        "|| Entrance | One gate on the south-east, up a narrow passage between turned-in ramparts[[cite:pcr-coflein,pcr-savory]]",
        "|| Its people | The Silures, the Britons of south-east Wales, in the Iron Age, about 800 BC to AD 75[[cite:pcr-bnpa,pcr-guest]]",
        "|| Today | Common land, owned and cared for by the Bannau Brycheiniog National Park Authority[[cite:pcr-bnpa]]",
        "## Where Is Pen y Crug?",
        "Brecon grew where the Honddu runs into the Usk, and the town is ringed by hills. The one to the north-west, standing "
        "alone and rising steeply on every side, is Pen y Crug. Its top is 330 metres above the sea, about 1,080 feet, and from "
        "the ramparts the ground falls away fairly steeply in all directions. The Royal Commission describes the position as "
        "conspicuous and commanding, and that is the plain truth of it: the fort is seen from the town, and the town is seen "
        "from the fort.[[cite:pcr-coflein]]",
        "From the summit the view runs south to the high peaks of Bannau Brycheiniog, and round to the neighbouring hillforts: "
        "Coed Fenni Fach on the next hill, now wooded, and Twyn y Gaer on Mynydd Illtud across the valley.[[cite:pcr-bnpa]] "
        "This was a land of forts, each in sight of the next, and Pen y Crug was the greatest of them around Brecon.",
        "## What Does the Name Mean?",
        "Pen y Crug means the top of the crug, the summit of the mound or hill. The name was already worth arguing about in the "
        "eighteenth century. John Strange, who described the camp after a visit in 1774, wrote that it signified the chief heap "
        "or barrow. Theophilus Jones, the historian of Brycheiniog, corrected him in 1809: Pen y Crug is the summit of the mount "
        "or hillock, and the name at once points out where the camp stands.[[cite:pcr-jones]]",
        "## Ring Within Ring",
        "The banks of Pen y Crug follow closely the contours of the upper part of the hill. For most of the circuit there are "
        "four ramparts and an outer counterscarp bank; on the west, where the slope is steepest, there are three. On the east "
        "and north the defences are at their most complex, with five lines one behind the other, and the ramparts at the "
        "north, the back of the fort, are among the tallest on the hill.[[cite:pcr-coflein]] The outer faces of the highest "
        "banks still stand about 17 feet high.[[cite:pcr-coflein]]",
        "Inside the rings the fort measures 182 by 134 metres, about 600 by 440 feet, an area of about 4¾ acres. With all its "
        "ramparts the whole hillfort covers about 10½ acres.[[cite:pcr-coflein]] Theophilus Jones measured it in his own day "
        "as 200 yards from north to south and 144 across, with ditches in most places five or six yards deep.[[cite:pcr-jones]]",
        "The builders worked in earth and stone. The Royal Commission thinks the banks were raised by what is called downward "
        "construction, digging out the hillside and throwing the spoil down to build up the rampart, and the hollow of a "
        "quarry ditch can still be seen behind the innermost bank, where stone and earth were dug to raise it.[[cite:pcr-coflein]]",
        "## Walls of Stone",
        "Today the ramparts are rounded grassy banks, but they were not built that way. When the Royal Commission’s "
        "archaeologist Toby Driver walked the fort in December 2014, he saw that the steepness of the inner and second ramparts "
        "showed they were once faced with stone, and in places where the turf had worn away the neat stone walling of their "
        "original faces could still be seen.[[cite:pcr-coflein]] The National Park describes the same: banks once revetted with "
        "stone and earth, with a palisade of timber along the top.[[cite:pcr-bnpa]]",
        "Between these great walls the lesser lines were lighter, often little more than the footing of a palisade with a "
        "terrace in front.[[cite:pcr-coflein]] So the fort, seen from the valley, would have been a hill dressed in rings of "
        "pale stone and dark timber, one above the other, up to the crown.",
        "The builders knew how their fort looked from afar. On the steep south-west corner, where standing ramparts were hard "
        "to build, they cut simpler scarp terraces along the lines of the banks, so that from a distance the fort still showed "
        "its many rings. On the north-west, where the plan changes from four ramparts to five, they chose a point to split one "
        "rampart into two, and that point can still be seen on the ground.[[cite:pcr-coflein]] These are the marks of a single "
        "design, planned and laid out by people who knew exactly what they were making.",
        "## The Gate on the South-East",
        "There was one way in, through a single well-guarded entrance on the south-east.[[cite:pcr-bnpa]] H. N. Savory of the "
        "National Museum of Wales, writing in 1955, described it best: three massive inner ramparts and two weaker outer "
        "ramparts, tiered round the top of the hill and flanking, with their successive inturns, the narrow passageway leading "
        "up to the entrance.[[cite:pcr-savory]] Anyone coming to the gate walked up a narrow lane between turned-in banks, "
        "watched from above at every step.",
        "The ramparts on either side of the main gate are on a grand scale, and the neat ends of the banks that flank the "
        "gateway passage can still be made out.[[cite:pcr-coflein]] Savory held up the whole fort as a classical example of its "
        "kind, and noted that, unlike so many well-preserved hillforts of the Marches, Pen y Crug is not hidden under trees: it "
        "can be readily seen and studied.[[cite:pcr-savory]]",
        "The ground beside the gate also shows how a great plan met a real hill. East of the main gate the outermost, fifth "
        "rampart fades away, perhaps by design and perhaps through later ploughing. West of the gate the ramparts lose their "
        "neat line near a modern quarry, where a boss of hard natural rock made the builders curve the second rampart inwards "
        "to avoid it, and the third and fourth ramparts there are especially low.[[cite:pcr-coflein]] The builders shaped their "
        "work to the stone of the hill, and the hill still carries the marks of that choice.",
        "## Life Inside the Rings",
        "Little shows above ground today of what stood inside, for the interior was ploughed in later times and is now grazing "
        "land.[[cite:pcr-coflein]] But in the Iron Age, as the National Park describes it, Pen y Crug was a busy place, with "
        "round houses, stock pens and granaries, where people lived, worked, farmed and traded. It may have been the political, "
        "social and religious centre of the country around it.[[cite:pcr-bnpa]]",
        "The fort’s rings were built in the Iron Age, about 800 BC to AD 75, and there is some evidence that people were on the "
        "hill before that.[[cite:pcr-bnpa]] The labour of it is plain to see. Every one of those banks, with its ditch and its "
        "stone face, was dug and carried by hand, by a community large enough and settled enough to give years of work to its "
        "stronghold.",
        "## The Neighbours of Pen y Crug",
        "Pen y Crug did not stand alone. Theophilus Jones listed the British works around Brecon: a camp in Benni wood, which "
        "he thought older still, and another on Slwch, once called Penginger or Pen cefn y gaer, of nearly the same form though "
        "smaller, with a double ditch. None, he wrote, was as perfect as the ditches on the Crug.[[cite:pcr-jones]] Strange "
        "before him had called Pen y Crug one of the most curious and best preserved remains of that kind throughout the "
        "principality.[[cite:pcr-jones]]",
        "## Y Gaer: Rome Below the Hill",
        "Down in the valley, on the angle where the Ysgir meets the Usk about three miles west of Brecon, stands Y Gaer, Brecon "
        "Gaer, the fort Rome built in the heart of Brycheiniog.[[cite:pcr-jones,pcr-coflein-gaer]] It is a rectangle with "
        "rounded corners, about 640 by 480 feet, nearly 7 acres. Mortimer Wheeler of the National Museum of Wales excavated it in "
        "1924 and 1925. It was held by a unit of cavalry some 500 strong in the late first and early second century; first built "
        "of turf and timber, its wall, gates and central buildings were later rebuilt in stone, with a small bath house and a "
        "great drill hall, and a town of soldiers’ families and traders grew up outside.[[cite:pcr-coflein-gaer]]",
        "The ground at Y Gaer has given up the name of a legion. Theophilus Jones recorded a brick stamped LEG II AUG, the "
        "Second Augustan Legion, dug up there, along with gold coins of Nero and a silver coin of Trajan.[[cite:pcr-jones]] The "
        "west, south and east gates are still on view today.[[cite:pcr-coflein-gaer]] From the rings of Pen y Crug the Britons "
        "could look straight down on it.",
        "John Strange, who described Y Gaer after a visit in 1774, found the foundations of its wall entire, still "
        "three to six feet high in places on the north and east, nearly 7½ feet thick and in every respect like the walls of "
        "Caerleon and Caerwent. He measured the fort at 624 by 426 feet, and noted that the farmhouse of Gaer had been built in "
        "its north-west corner. Within half a mile of the house he traced an old Roman causeway running towards the Ysgir.[[cite:pcr-jones]] "
        "Beside the road from Brecon to Gaer stood the Maen y Morwynion, the maidens’ stone, an inscribed Roman stone already worn "
        "when Theophilus Jones wrote; a reading kept by the Thomas family of Slwch gave it as the grave of a Roman citizen and his "
        "wife.[[cite:pcr-jones]] Rome had come to stay in the valley below Pen y Crug, and it buried its dead there.",
        "## The Silures Against Rome",
        "The people of Pen y Crug were the Silures, the Britons of south-east Wales. They met the Roman army as early as AD 47 "
        "or 48, when it came in pursuit of Caradog, and they resisted every effort to subdue them.[[cite:pcr-guest]] Tacitus "
        "wrote that Caradog, by many an indecisive and many a successful battle, had raised himself far above all the other "
        "generals of the Britons, and that on the Silures neither terror nor mercy had the least effect: they could be quelled "
        "only by legions encamped in their own country. Even after Caradog was taken, Tacitus wrote, the Silures were "
        "conspicuous above all in stubborn resistance.[[cite:pcr-tacitus]]",
        "Rome planted forts up the Usk to hold them. By the time the governor Frontinus arrived in AD 73 or 74, soldiers had "
        "been stationed for up to twenty years in forts at Abergavenny, Pen-y-Gaer and Cefn-Brynich, the last a fort of the "
        "first years of the conquest found only recently in the Usk valley near Brecon.[[cite:pcr-guest]] Frontinus ended the "
        "war by about AD 77, and Y Gaer was built to hold the land around Pen y Crug for good.[[cite:pcr-guest,pcr-coflein-gaer]]",
        "## Visitors to the Crug",
        "Pen y Crug has drawn students of the past for more than two hundred years. When the Cambrian Archaeological "
        "Association met at Brecon in 1853, the Crug, the Fenni and the Gaer were on its list of excursions, and when it came "
        "again in 1903 its members went along the Usk to Y Gaer and walked up to Pen y Crug on foot.[[cite:pcr-cambrians]]",
        "The hill has seen other work too. In the eighteenth and nineteenth centuries parts of it were dug for a brick and tile "
        "works and a quarry, and the leats, clay pits, old workings and kilns still show where.[[cite:pcr-bnpa]] Quarrying "
        "damaged the outer defences on the north, south and east.[[cite:pcr-coflein]] Yet the great rings survived, and today "
        "the hill is common land, owned and cared for by the National Park Authority, open to all who climb it.[[cite:pcr-bnpa]]",
        "## What Is Still to Learn",
        "No full modern excavation has yet been made inside Pen y Crug, so its houses have not been counted and its story has "
        "not been dated layer by layer.[[cite:pcr-coflein]] The questions wait for the spade: when the first rampart rose, "
        "when the outer rings were added, how many families lived inside, and whether they were still on the hill when the "
        "cavalry rode into Y Gaer below.",
        "## The Crown of Brecon",
        "Pen y Crug is a hill dressed in its defences. Four and five rings of rampart climb its slopes, faced in stone, topped "
        "with timber, split and joined by a single plan, with one gate reached by a narrow guarded lane. It was built by the "
        "Silures, the people whom Rome could quell only by planting legions in their land, and the fort Rome planted lies in "
        "full view below it at Y Gaer. Two thousand years on, the rings of Pen y Crug still crown the hill above Brecon, the "
        "work of Britons who built for their people and built to last.",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> place-ygaer.html | Y Gaer, the Roman fort near Brecon",
        "-> place-brecon-castle.html | Brecon Castle",
        "-> place-brecon-cathedral.html | Brecon Cathedral",
        "-> place-crug-hywel.html | Crug Hywel, the hillfort that named Crickhowell",
    ],
    cy=[
        "Pen y Crug yw’r bryn sy’n gwarchod Aberhonddu. Ar ei gopa, cylch o fewn cylch, cododd y Brythoniaid un o fryngaerau "
        "gorau Cymru: pedwar rhagfur mawr a chlawdd allanol wedi’u lapio am ben y bryn, yn codi’n haen ar haen at y goron "
        "agored, ag un porth wedi’i warchod ar y de-ddwyrain. Mae Comisiwn Brenhinol Henebion Cymru yn ei galw’n un o gampau "
        "mawr cynllunio ac adeiladu Cymru Oes yr Haearn.[[cite:pcr-coflein]] Ar draws y cwm islaw mae’r Gaer, y gaer a godwyd "
        "gan Rufain i ddal y Silwriaid, fel y gellir darllen holl stori’r Brythoniaid a’r llengoedd ar y tir o un copa.[[cite:pcr-coflein-gaer]]",
        "|| Ble | Y bryn tua milltir a chwarter i’r gogledd-orllewin o gymer Wysg a Honddu yn Aberhonddu[[cite:pcr-coflein]]",
        "|| Uchder | Y copa 330 metr (tua 1,080 troedfedd) uwch y môr[[cite:pcr-coflein]]",
        "|| Y gaer | Tua 4¾ erw y tu mewn, tua 10½ erw i gyd, o fewn pedwar neu bum rhagfur[[cite:pcr-coflein]]",
        "|| Mynedfa | Un porth ar y de-ddwyrain, i fyny llwybr cul rhwng rhagfuriau wedi’u troi i mewn[[cite:pcr-coflein,pcr-savory]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid de-ddwyrain Cymru, yn Oes yr Haearn, tua 800 CC i 75 OC[[cite:pcr-bnpa,pcr-guest]]",
        "|| Heddiw | Tir comin, yn eiddo i Awdurdod Parc Cenedlaethol Bannau Brycheiniog ac yn ei ofal[[cite:pcr-bnpa]]",
        "## Ble Mae Pen y Crug?",
        "Tyfodd Aberhonddu lle mae Honddu’n llifo i Wysg, ac mae bryniau o gwmpas y dref. Yr un i’r gogledd-orllewin, yn sefyll "
        "ar ei ben ei hun ac yn codi’n serth ar bob ochr, yw Pen y Crug. Mae ei ben 330 metr uwch y môr, tua 1,080 troedfedd, ac "
        "o’r rhagfuriau mae’r tir yn disgyn yn weddol serth i bob cyfeiriad. Mae’r Comisiwn Brenhinol yn disgrifio’r safle fel un "
        "amlwg a thra-arglwyddiaethol, a dyna’r gwir plaen: gwelir y gaer o’r dref, a gwelir y dref o’r gaer.[[cite:pcr-coflein]]",
        "O’r copa mae’r olygfa’n ymestyn tua’r de at gopaon uchel Bannau Brycheiniog, ac o gwmpas at y bryngaerau cyfagos: Coed "
        "Fenni Fach ar y bryn nesaf, dan goed erbyn hyn, a Thwyn y Gaer ar Fynydd Illtud ar draws y cwm.[[cite:pcr-bnpa]] Gwlad o "
        "gaerau oedd hon, pob un yng ngolwg y nesaf, a Phen y Crug oedd y fwyaf ohonynt o gwmpas Aberhonddu.",
        "## Beth Yw Ystyr yr Enw?",
        "Ystyr Pen y Crug yw pen y crug, copa’r twmpath neu’r bryn. Roedd yr enw eisoes yn destun dadl yn y ddeunawfed ganrif. "
        "Ysgrifennodd John Strange, a ddisgrifiodd y gwersyll wedi ymweliad yn 1774, mai ystyr yr enw oedd y prif bentwr neu "
        "dwmpath. Cywirodd Theophilus Jones, hanesydd Brycheiniog, ef yn 1809: pen y crug yw copa’r twmpath neu’r bryncyn, ac mae’r "
        "enw’n dangos ar unwaith ble mae’r gwersyll.[[cite:pcr-jones]]",
        "## Cylch o Fewn Cylch",
        "Mae cloddiau Pen y Crug yn dilyn yn agos gyfuchliniau rhan uchaf y bryn. Am y rhan fwyaf o’r cylch mae pedwar rhagfur a "
        "gwrthglawdd allanol; ar y gorllewin, lle mae’r llethr serthaf, mae tri. Ar y dwyrain a’r gogledd mae’r amddiffynfeydd ar "
        "eu mwyaf cymhleth, â phum llinell y naill y tu ôl i’r llall, ac mae’r rhagfuriau ar y gogledd, cefn y gaer, ymhlith y "
        "talaf ar y bryn.[[cite:pcr-coflein]] Mae wynebau allanol y cloddiau uchaf yn dal tua 17 troedfedd o uchder.[[cite:pcr-coflein]]",
        "O fewn y cylchoedd mae’r gaer yn mesur 182 wrth 134 metr, tua 600 wrth 440 troedfedd, arwynebedd o tua 4¾ erw. Gyda’i "
        "holl ragfuriau mae’r fryngaer gyfan yn cwmpasu tua 10½ erw.[[cite:pcr-coflein]] Mesurodd Theophilus Jones hi yn ei "
        "ddydd ef yn 200 llath o’r gogledd i’r de a 144 ar draws, â ffosydd bum neu chwe llath o ddyfnder yn y rhan fwyaf o "
        "leoedd.[[cite:pcr-jones]]",
        "Gweithiodd yr adeiladwyr mewn pridd a charreg. Cred y Comisiwn Brenhinol i’r cloddiau gael eu codi drwy’r hyn a elwir yn "
        "adeiladu tuag i lawr, gan gloddio’r llethr a thaflu’r pridd i lawr i godi’r rhagfur, a gellir gweld pant ffos chwarel o "
        "hyd y tu ôl i’r clawdd mewnol, lle cloddiwyd carreg a phridd i’w godi.[[cite:pcr-coflein]]",
        "## Muriau o Gerrig",
        "Heddiw cloddiau glaswelltog crwn yw’r rhagfuriau, ond nid felly y’u codwyd. Pan gerddodd archaeolegydd y Comisiwn "
        "Brenhinol, Toby Driver, o gwmpas y gaer ym mis Rhagfyr 2014, gwelodd fod serthrwydd y rhagfur mewnol a’r ail yn dangos "
        "iddynt gael wyneb o gerrig unwaith, a lle roedd y dywarchen wedi treulio gellid gweld waliau cerrig taclus eu "
        "hwynebau gwreiddiol o hyd.[[cite:pcr-coflein]] Mae’r Parc Cenedlaethol yn disgrifio’r un peth: cloddiau a gynhaliwyd "
        "gynt â charreg a phridd, â phalis o bren ar hyd y brig.[[cite:pcr-bnpa]]",
        "Rhwng y muriau mawr hyn roedd y llinellau llai yn ysgafnach, yn aml fawr mwy na sylfaen palis â theras o’i blaen.[[cite:pcr-coflein]] "
        "Felly byddai’r gaer, o’i gweld o’r cwm, wedi bod yn fryn wedi’i wisgo mewn cylchoedd o garreg olau a phren tywyll, y naill "
        "uwchben y llall, hyd at y goron.",
        "Gwyddai’r adeiladwyr sut olwg oedd ar eu caer o bell. Ar gornel serth y de-orllewin, lle roedd yn anodd codi rhagfuriau, "
        "torasant derasau syml ar hyd llinellau’r cloddiau, fel bod y gaer o bell yn dal i ddangos ei chylchoedd lawer. Ar y "
        "gogledd-orllewin, lle mae’r cynllun yn newid o bedwar rhagfur i bump, dewisasant fan i hollti un rhagfur yn ddau, a gellir "
        "gweld y man hwnnw ar y tir o hyd.[[cite:pcr-coflein]] Dyma olion un cynllun, wedi’i gynllunio a’i osod gan bobl a "
        "wyddai’n union beth roeddent yn ei wneud.",
        "## Y Porth ar y De-ddwyrain",
        "Un ffordd i mewn oedd, drwy un fynedfa wedi’i gwarchod yn dda ar y de-ddwyrain.[[cite:pcr-bnpa]] Disgrifiodd H. N. Savory "
        "o Amgueddfa Genedlaethol Cymru hi orau yn 1955: tri rhagfur mewnol anferth a dau ragfur allanol gwannach, yn haenau o "
        "gwmpas pen y bryn, ac â’u troadau olynol yn ffinio’r llwybr cul sy’n arwain i fyny at y fynedfa.[[cite:pcr-savory]] "
        "Cerddai pwy bynnag a ddeuai at y porth i fyny lôn gul rhwng cloddiau wedi’u troi i mewn, dan wyliadwriaeth oddi uchod ar "
        "bob cam.",
        "Mae’r rhagfuriau bob ochr i’r prif borth ar raddfa fawreddog, a gellir gweld o hyd bennau taclus y cloddiau sy’n ffinio "
        "llwybr y porth.[[cite:pcr-coflein]] Daliodd Savory y gaer gyfan yn enghraifft glasurol o’i math, a nododd, yn wahanol i "
        "gymaint o fryngaerau da eu cadw yn y Gororau, nad yw Pen y Crug dan goed: gellir ei gweld a’i hastudio’n rhwydd.[[cite:pcr-savory]]",
        "Mae’r tir wrth ymyl y porth hefyd yn dangos sut y cyfarfu cynllun mawr â bryn go iawn. I’r dwyrain o’r prif borth mae’r "
        "rhagfur allanol, y pumed, yn diflannu, efallai o fwriad ac efallai drwy aredig diweddarach. I’r gorllewin o’r porth mae’r "
        "rhagfuriau’n colli eu llinell daclus ger chwarel fodern, lle gwnaeth talp o graig naturiol galed i’r adeiladwyr droi’r "
        "ail ragfur i mewn i’w osgoi, ac mae’r trydydd a’r pedwerydd rhagfur yno’n arbennig o isel.[[cite:pcr-coflein]] Siapiodd "
        "yr adeiladwyr eu gwaith i garreg y bryn, ac mae’r bryn yn dal i gario olion y dewis hwnnw.",
        "## Bywyd o Fewn y Cylchoedd",
        "Ychydig sydd i’w weld uwchben y ddaear heddiw o’r hyn a safai y tu mewn, oherwydd arddwyd y tu mewn yn ddiweddarach ac "
        "mae’n dir pori erbyn hyn.[[cite:pcr-coflein]] Ond yn Oes yr Haearn, fel y mae’r Parc Cenedlaethol yn ei disgrifio, roedd "
        "Pen y Crug yn lle prysur, â thai crwn, corlannau ac ysguboriau, lle roedd pobl yn byw, yn gweithio, yn ffermio ac yn "
        "masnachu. Efallai mai hi oedd canolfan wleidyddol, gymdeithasol a chrefyddol y wlad o’i chwmpas.[[cite:pcr-bnpa]]",
        "Codwyd cylchoedd y gaer yn Oes yr Haearn, tua 800 CC i 75 OC, ac mae peth tystiolaeth fod pobl ar y bryn cyn hynny.[[cite:pcr-bnpa]] "
        "Mae’r llafur yn amlwg. Cloddiwyd a chariwyd pob un o’r cloddiau hynny, â’i ffos a’i wyneb cerrig, â llaw, gan gymuned "
        "ddigon mawr a digon sefydlog i roi blynyddoedd o waith i’w chadarnle.",
        "## Cymdogion Pen y Crug",
        "Nid oedd Pen y Crug ar ei phen ei hun. Rhestrodd Theophilus Jones y gweithfeydd Brythonig o gwmpas Aberhonddu: gwersyll "
        "yng nghoed y Fenni, a dybiai’n hŷn fyth, ac un arall ar y Slwch, a elwid gynt yn Benginger neu Ben cefn y gaer, o bron yr "
        "un ffurf ond yn llai, â ffos ddwbl. Nid oedd yr un, meddai, mor berffaith â ffosydd y Crug.[[cite:pcr-jones]] Cyn hynny "
        "roedd Strange wedi galw Pen y Crug yn un o’r olion rhyfeddaf a gorau eu cadw o’r math hwnnw drwy’r dywysogaeth.[[cite:pcr-jones]]",
        "## Y Gaer: Rhufain Islaw’r Bryn",
        "I lawr yn y cwm, ar yr ongl lle mae Ysgir yn cwrdd ag Wysg tua thair milltir i’r gorllewin o Aberhonddu, saif Y Gaer, y "
        "gaer a gododd Rhufain yng nghalon Brycheiniog.[[cite:pcr-jones,pcr-coflein-gaer]] Petryal â chorneli crwn yw hi, tua 640 "
        "wrth 480 troedfedd, bron 7 erw. Cloddiodd Mortimer Wheeler o Amgueddfa Genedlaethol Cymru hi yn 1924 a 1925. Fe’i "
        "daliwyd gan uned o wŷr meirch tua 500 o gryfder ddiwedd y ganrif gyntaf a dechrau’r ail; fe’i codwyd gyntaf o dywyrch a "
        "phren, ac ailgodwyd ei mur, ei phyrth a’i hadeiladau canol mewn carreg yn ddiweddarach, â baddondy bach a neuadd ddril "
        "fawr, a thyfodd tref o deuluoedd milwyr a masnachwyr y tu allan.[[cite:pcr-coflein-gaer]]",
        "Mae’r ddaear yn Y Gaer wedi rhoi enw lleng. Cofnododd Theophilus Jones fricsen â’r stamp LEG II AUG, yr Ail Leng "
        "Awgwstaidd, a gloddiwyd yno, ynghyd â darnau aur Nero a darn arian Trajan.[[cite:pcr-jones]] Mae pyrth y gorllewin, y de "
        "a’r dwyrain i’w gweld heddiw.[[cite:pcr-coflein-gaer]] O gylchoedd Pen y Crug gallai’r Brythoniaid edrych yn syth i lawr "
        "arni.",
        "Cafodd John Strange, a ddisgrifiodd y Gaer wedi ymweliad yn 1774, sylfeini ei mur yn gyfan, yn dal tair i "
        "chwe throedfedd o uchder mewn mannau ar y gogledd a’r dwyrain, bron 7½ troedfedd o drwch ac ym mhob ffordd fel muriau "
        "Caerllion a Chaer-went. Mesurodd y gaer yn 624 wrth 426 troedfedd, a nododd fod ffermdy’r Gaer wedi’i godi yn ei chornel "
        "ogledd-orllewinol. O fewn hanner milltir i’r tŷ olrheiniodd hen sarn Rufeinig yn rhedeg tua Ysgir.[[cite:pcr-jones]] Wrth "
        "ymyl y ffordd o Aberhonddu i’r Gaer safai Maen y Morwynion, carreg Rufeinig arysgrifedig a oedd eisoes wedi treulio pan "
        "ysgrifennodd Theophilus Jones; rhoddai darlleniad a gadwyd gan deulu Thomas o’r Slwch hi fel bedd dinesydd Rhufeinig a’i "
        "wraig.[[cite:pcr-jones]] Roedd Rhufain wedi dod i aros yn y cwm islaw Pen y Crug, ac yno y claddodd ei meirw.",
        "## Y Silwriaid yn Erbyn Rhufain",
        "Pobl Pen y Crug oedd y Silwriaid, Brythoniaid de-ddwyrain Cymru. Cyfarfuant â’r fyddin Rufeinig mor gynnar â 47 neu 48 OC, "
        "pan ddaeth i ymlid Caradog, a gwrthsefyll pob ymdrech i’w darostwng.[[cite:pcr-guest]] Ysgrifennodd Tacitus fod Caradog, "
        "trwy lawer brwydr amhendant a llawer brwydr lwyddiannus, wedi codi ymhell uwchlaw holl gadfridogion eraill y Brythoniaid, "
        "ac na chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid: ni ellid eu tawelu ond gan lengoedd yn gwersylla "
        "yn eu gwlad eu hunain. Hyd yn oed wedi dal Caradog, meddai Tacitus, y Silwriaid oedd amlycaf eu gwrthsafiad ystyfnig.[[cite:pcr-tacitus]]",
        "Plannodd Rhufain gaerau i fyny Wysg i’w dal. Erbyn i’r llywodraethwr Frontinus gyrraedd yn 73 neu 74 OC, roedd milwyr "
        "wedi’u lleoli ers hyd at ugain mlynedd mewn caerau yn y Fenni, Pen-y-Gaer a Chefn Brynich, yr olaf yn gaer o "
        "flynyddoedd cyntaf y goresgyniad a ddarganfuwyd yn ddiweddar yn nyffryn Wysg ger Aberhonddu.[[cite:pcr-guest]] Daeth "
        "Frontinus â’r rhyfel i ben erbyn tua 77 OC, a chodwyd Y Gaer i ddal y tir o gwmpas Pen y Crug am byth.[[cite:pcr-guest,pcr-coflein-gaer]]",
        "## Ymwelwyr â’r Crug",
        "Mae Pen y Crug wedi denu myfyrwyr y gorffennol ers dros ddau gan mlynedd. Pan gyfarfu Cymdeithas Hynafiaethau Cymru yn "
        "Aberhonddu yn 1853, roedd y Crug, y Fenni a’r Gaer ar ei rhestr o deithiau, a phan ddaeth eto yn 1903 aeth ei haelodau ar "
        "hyd Wysg i’r Gaer a cherdded i fyny i Ben y Crug ar droed.[[cite:pcr-cambrians]]",
        "Mae’r bryn wedi gweld gwaith arall hefyd. Yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg cloddiwyd rhannau ohono ar "
        "gyfer gwaith brics a theils a chwarel, ac mae’r ffrydiau, y pyllau clai, yr hen weithfeydd a’r odynau’n dangos ble o "
        "hyd.[[cite:pcr-bnpa]] Niweidiodd chwarelu’r amddiffynfeydd allanol ar y gogledd, y de a’r dwyrain.[[cite:pcr-coflein]] "
        "Ac eto goroesodd y cylchoedd mawr, a heddiw tir comin yw’r bryn, yn eiddo i’r Awdurdod Parc Cenedlaethol ac yn ei ofal, "
        "yn agored i bawb sy’n ei ddringo.[[cite:pcr-bnpa]]",
        "## Beth Sydd i’w Ddysgu Eto",
        "Ni wnaed cloddio modern llawn y tu mewn i Ben y Crug eto, felly nid yw ei thai wedi’u cyfrif ac nid yw ei stori wedi’i "
        "dyddio haen wrth haen.[[cite:pcr-coflein]] Mae’r cwestiynau’n aros am y rhaw: pryd y cododd y rhagfur cyntaf, pryd yr "
        "ychwanegwyd y cylchoedd allanol, faint o deuluoedd a fu’n byw y tu mewn, ac a oeddent ar y bryn o hyd pan farchogodd y "
        "gwŷr meirch i’r Gaer islaw.",
        "## Coron Aberhonddu",
        "Mae Pen y Crug yn fryn wedi’i wisgo yn ei amddiffynfeydd. Mae pedwar a phum cylch o ragfur yn dringo’i lethrau, ag wyneb "
        "o gerrig, palis o bren ar eu pen, wedi’u hollti a’u huno gan un cynllun, ag un porth a gyrhaeddir ar hyd lôn gul wedi’i "
        "gwarchod. Fe’i codwyd gan y Silwriaid, y bobl na allai Rhufain eu tawelu ond drwy blannu llengoedd yn eu gwlad, ac mae’r "
        "gaer a blannodd Rhufain yn gorwedd yng ngolwg llawn islaw iddi yn Y Gaer. Ddwy fil o flynyddoedd yn ddiweddarach, mae "
        "cylchoedd Pen y Crug yn coroni’r bryn uwchben Aberhonddu o hyd, gwaith Brythoniaid a adeiladodd i’w pobl ac a adeiladodd "
        "i bara.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> place-ygaer.html | Y Gaer, y gaer Rufeinig ger Aberhonddu",
        "-> place-brecon-castle.html | Castell Aberhonddu",
        "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu",
        "-> place-crug-hywel.html | Crug Hywel, y fryngaer a enwodd Grucywel",
    ],
)
