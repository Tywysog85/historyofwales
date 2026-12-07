"""Mynydd y Gaer, Morgannwg: the hill of the fort between Bridgend and Llantrisant, held to be the fortress of Caradog
(Caratacus) in the Silures' war against Rome, AD 48-51. Ifan, 29 November 2026: "a page on mynydd y gaer tomorrow - It
is reputed to be the site of Caradoc's fortress ... what evidence is there?" and "make sure the Caradog page mentions it
too". Same format as src/place_long.py; the place id is "mynydd-y-gaer" (src/places2.py), so the page is
place-mynydd-y-gaer.html. The first of the ten-minute hillfort pages (HILLFORTS in src/place_long.py).

Sources read 30 Nov 2026 (prefix mg-): Coflein (RCAHMW) records 300096 Coedcae Gaer, 307636 Mynwent-y-Milwyr round
barrow, 404877 Mynwent y Milwyr place name (with the Glamorgan-Gwent Archaeological Trust note of a battle at Rhyd y
Milwyr) and 91968 the building platforms, read in the browser on Ifan's PC (the cloud is blocked); roman-britain.co.uk
on the fort and on the Pen-y-coedcae marching camp (RCAHMW Glamorgan Inventory I.2, 1976, no. 740). Older keys reused:
b3a-tac12-caradog and b3a-tac12-silures (Tacitus, Annals XII), b3a-guest-silures (Guest, Britannia 2022),
g37-lloyd-conquest (J. E. Lloyd), lr3-ebk-mynydd (Early British Kingdoms on Mynydd-y-Gaer and St Peter's).
Note: no written source older than the modern guides was found for the story of Caradog's grave at the east end of the
hill, so the page gives it as what is told on the mountain, with no cite, and says so in the evidence summary.
House rules (EDITORIAL.md): Caradog a king, the Silures Britons, never Celts; Arthur as Athrwys is the site's position;
nothing called myth or legend; distances in miles."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"

CITES["mg-coflein-coedcae"] = src(
    "Coflein 300096", "Coflein 300096", "Coedcae Gaer, hillfort (NPRN 300096)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); visited by D. K. Leighton, 26 October 1989",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); ymwelwyd gan D. K. Leighton, 26 Hydref 1989",
    "Small univallate hillfort at about 230 m OD on the end of a spur projecting south-east from Mynydd y Gaer; an area of "
    "1 ha enclosed by a strong bank and ditch with counterscarp bank, about 20 m wide by 3 m high overall where best "
    "preserved; the bank mainly of earth, set out in straight sections, apparently twelve, forming an irregular polygon; "
    "the entrance probably on the south, inturned on one side; the interior, now pasture, has been cultivated; Iron Age; "
    "Bridgend, old county of Glamorgan.",
    "Bryngaer un-clawdd fechan tua 230 m uwch y môr ar ben sbardun yn ymestyn tua’r de-ddwyrain o Fynydd y Gaer; erw a "
    "hanner (1 ha) wedi’u hamgáu gan glawdd a ffos gref â gwrthglawdd, tua 20 m o led a 3 m o uchder i gyd lle mae orau; "
    "y clawdd o bridd yn bennaf, wedi’i osod yn adrannau syth, deuddeg mae’n debyg, yn ffurfio polygon afreolaidd; y "
    "fynedfa ar y de mae’n debyg, wedi’i throi i mewn ar un ochr; mae’r tu mewn, sy’n borfa heddiw, wedi’i aredig; Oes "
    "yr Haearn; Pen-y-bont ar Ogwr, hen sir Forgannwg.",
    url=_COF + "300096")

CITES["mg-coflein-mynwent"] = src(
    "Coflein 307636, 404877", "Coflein 307636, 404877", "Mynwent-y-Milwyr, round barrow (NPRN 307636) and place name (NPRN 404877)",
    "RCAHMW: J. Wiles, 2003; B. A. Malaws, 2006, with the record of the Glamorgan-Gwent Archaeological Trust",
    "CBHC: J. Wiles, 2003; B. A. Malaws, 2006, gyda chofnod Ymddiriedolaeth Archaeolegol Morgannwg-Gwent",
    "Upon a summit of Mynydd-y-Gaer, a circular mound 6.1 m across and 0.3 m high, with traces of a ditch; ‘Mynwent y "
    "Milwyr’ (the soldiers’ burial ground) is shown on the early Ordnance Survey 6-inch and 25-inch maps; according to the "
    "records of the Glamorgan-Gwent Archaeological Trust a battle is said to have taken place on Mynydd y Gaer, and to "
    "the north-east, at a ford called Rhyd y Milwyr, many men were slain; the date is unknown, and there is no written "
    "record of the battle.",
    "Ar un o gopaon Mynydd y Gaer, twmpath crwn 6.1 m ar draws a 0.3 m o uchder, ag olion ffos; dangosir ‘Mynwent y "
    "Milwyr’ ar fapiau 6 modfedd a 25 modfedd cynnar yr Arolwg Ordnans; yn ôl cofnodion Ymddiriedolaeth Archaeolegol "
    "Morgannwg-Gwent dywedir i frwydr gael ei hymladd ar Fynydd y Gaer, ac i’r gogledd-ddwyrain, wrth ryd o’r enw Rhyd y "
    "Milwyr, lladdwyd llawer o wŷr; nid yw’r dyddiad yn hysbys, ac nid oes cofnod ysgrifenedig o’r frwydr.",
    url=_COF + "404877")

CITES["mg-coflein-platforms"] = src(
    "Coflein 91968", "Coflein 91968", "Mynydd-y-Gaer, building platforms (NPRN 91968)",
    "RCAHMW, D. K. Leighton, 1992", "CBHC, D. K. Leighton, 1992",
    "Two building platforms beside a track on the north-facing slope of the west end of Mynydd y Gaer, each about 11 m "
    "east to west by 4 m, cut back into the slope and built out in front; medieval or later.",
    "Dau lwyfan tŷ wrth ymyl llwybr ar lethr ogleddol pen gorllewinol Mynydd y Gaer, pob un tua 11 m o’r dwyrain i’r "
    "gorllewin wrth 4 m, wedi’u torri’n ôl i’r llethr a’u codi allan o’u blaen; canoloesol neu ddiweddarach.",
    url=_COF + "91968")

CITES["mg-rb-fort"] = src(
    "Roman Britain: Mynydd y Gaer", "Roman Britain: Mynydd y Gaer", "Mynydd y Gaer, Iron Age hillfort",
    "roman-britain.co.uk", "roman-britain.co.uk",
    "A sub-circular, partial contour fort at the end of a south-east-facing spur of Mynydd y Gaer, on the watershed "
    "between the Ewenni Fach and the Afon Clun; steep slopes on all sides but the north-west, where the spur gives "
    "access; deep stream valleys to north-east and south-west; about 1 hectare inside; the bank about 20 m wide and 3 m "
    "high, set out in straight sections, perhaps twelve, which could be evidence of gang working, the bank built by "
    "groups of workers; shown on the first edition Ordnance Survey map of 1877; minimal investigations, and the exact "
    "date remains uncertain.",
    "Caer gyfuchlin rannol, bron yn grwn, ar ben sbardun o Fynydd y Gaer sy’n wynebu’r de-ddwyrain, ar y wahanfa ddŵr "
    "rhwng yr Ewenni Fach ac Afon Clun; llethrau serth ar bob ochr ond y gogledd-orllewin, lle daw’r sbardun ati; "
    "cymoedd nentydd dwfn i’r gogledd-ddwyrain a’r de-orllewin; tua hectar y tu mewn; y clawdd tua 20 m o led a 3 m o "
    "uchder, wedi’i osod yn adrannau syth, deuddeg efallai, a all ddangos gwaith gangiau, grwpiau o weithwyr yn codi’r "
    "clawdd; dangosir ar fap cyntaf yr Arolwg Ordnans yn 1877; ychydig iawn o ymchwilio, ac nid yw’r union ddyddiad yn sicr.",
    url="https://www.roman-britain.co.uk/places/mynydd-y-gaer")

CITES["mg-rb-penycoedcae"] = src(
    "Roman Britain: Pen-y-coedcae", "Roman Britain: Pen-y-coedcae", "Pen-y-coedcae marching camp",
    "roman-britain.co.uk, after V. E. Nash-Williams, The Roman Frontier in Wales (1969), and the RCAHMW Glamorgan "
    "Inventory, vol. I part 2 (1976), no. 740",
    "roman-britain.co.uk, ar ôl V. E. Nash-Williams, The Roman Frontier in Wales (1969), a Rhestr Morgannwg CBHC, cyf. I "
    "rhan 2 (1976), rhif 740",
    "A large temporary marching camp some 6½ miles west of the fort at Caerphilly, about 1,580 by 1,030 feet, 37½ acres; "
    "attributed to the campaigns of Sextus Julius Frontinus between AD 73 and 78, with the other large camps at "
    "Blaen-cwm-bach and Twyn-y-briddallt.",
    "Gwersyll ymdaith dros dro mawr tua 6½ milltir i’r gorllewin o’r gaer yng Nghaerffili, tua 1,580 wrth 1,030 troedfedd, "
    "37½ erw; fe’i priodolir i ymgyrchoedd Sextus Julius Frontinus rhwng OC 73 a 78, gyda’r gwersylloedd mawr eraill ym "
    "Mlaen-cwm-bach a Thwyn-y-briddallt.",
    url="https://www.roman-britain.co.uk/places/penycoedcae")

LONG["mynydd-y-gaer"] = dict(
    en=[
        "Mynydd y Gaer, the mountain of the fort, is a long, high ridge of common land in the hills of Morgannwg, some five "
        "miles north-east of Bridgend, between the valley of the Ogwr and the Clun. On the end of a spur running south-east "
        "from it stands the fort of Coedcae Gaer, and it is told on the mountain that this was the fortress of Caradog, the "
        "king the Romans called Caratacus, when he led the Silures against the legions in the years about AD 48 to 50.[[cite:mg-coflein-coedcae,lr3-ebk-mynydd]] "
        "What evidence is there? That is the question I set out to answer, piece by piece, on this page.",
        "|| Where | The hills between Bridgend and Llantrisant, Morgannwg (Glamorgan)[[cite:mg-coflein-coedcae]]",
        "|| The fort | Coedcae Gaer, about 2½ acres inside a great bank, ditch and outer bank, on a spur at about 755 feet[[cite:mg-coflein-coedcae]]",
        "|| Old map name | Caer Caradog, the fort of Caradog[[cite:lr3-ebk-mynydd]]",
        "|| Its people | The Silures, the Britons of Gwent and Morgannwg[[cite:b3a-guest-silures]]",
        "|| The war | Rome against the Silures, from about AD 47 or 48; Caradog their leader until AD 51[[cite:b3a-guest-silures,b3a-tac12-caradog]]",
        "|| Other names | Mynwent y Milwyr, the soldiers’ graveyard, and Rhyd y Milwyr, the soldiers’ ford[[cite:mg-coflein-mynwent]]",
        "## The Story of the Mountain",
        "The story is a simple one, and it has been handed down on the hill for a very long time. When Rome came west after "
        "the invasion of AD 43, Caradog son of Cynfelyn refused to bow, and he went to the Silures, the strongest people of "
        "the south of Wales. Here, in the high ground of Morgannwg, he made his stronghold on Mynydd y Gaer, and from it he "
        "led the war against the governor Ostorius Scapula. It is told, too, that a mound at the eastern end of the mountain "
        "is his grave, and the fort on the spur is marked on the old maps with his name: Caer Caradog.[[cite:lr3-ebk-mynydd]]",
        "A story like this is worth asking about, because it is about the first great fight for the freedom of Wales. So I "
        "have gone through the evidence in four parts: what was written down by the Romans themselves, what the ground "
        "of the mountain shows, what the names on the land keep, and what the old histories of the Britons say. Each piece "
        "carries its own weight, and at the end I put them together.",
        "## What Rome Recorded",
        "The one writer who tells the story of Caradog’s war in any detail is the Roman historian Tacitus, writing about AD "
        "116 from the records of the time. His book, the Annals, does not name a single fort in the land of the Silures, "
        "but it tells us plainly where Caradog was and whom he led. When Ostorius marched against them, Tacitus says, the "
        "Silures were ‘full of confidence in the might of Caractacus, who by many an indecisive and many a successful battle "
        "had raised himself far above all the other generals of the Britons’.[[cite:b3a-tac12-caradog]]",
        "So the first piece of evidence is a strong one, and it is recorded: Caradog was among the Silures, and they "
        "trusted him above every other leader of the Britons. The historian Peter Guest, writing on the Roman Silures in "
        "2022, puts their first meeting with the Roman army as early as AD 47 or 48, in the pursuit of Caradog, and says "
        "that the Silures ‘resisted repeated efforts to subdue them’.[[cite:b3a-guest-silures]] The years of the story on "
        "the mountain, AD 48 to 50, are the very years Rome gives.",
        "Tacitus goes on to say that Caradog did not wait for the legions in the land of the Silures. He ‘shifted the war "
        "by a stratagem into the territory of the Ordovices’, the people of mid and north Wales, and there, in AD 51, he "
        "made his last stand on a hill above a river, with a rampart of piled stones.[[cite:b3a-tac12-caradog]] That last "
        "battlefield was in the north, and it has never been found for certain. J. E. Lloyd listed the hills that have "
        "been named for it, from the Gaer Ditches near Clun to the Breiddin.[[cite:g37-lloyd-conquest]] Mynydd y Gaer is "
        "not one of them, and the story on the mountain does not claim it. The story belongs to the years before the last "
        "battle, the years when Caradog led the war from the south.",
        "## A War of Hills and Woods",
        "What kind of war was it? Tacitus tells us that too, and it matters for Mynydd y Gaer. After Caradog was taken, the "
        "Silures fought on with even greater anger. They rushed ‘from all parts’ on the camp-prefect and the legionary "
        "cohorts who had been left ‘to establish fortified positions among the Silures’, and they killed the prefect, "
        "eight centurions and the bravest of his soldiers. A foraging party and the cavalry sent to rescue it were utterly "
        "routed.[[cite:b3a-tac12-silures]]",
        "Then came ‘a series of skirmishes, for the most part like raids, in woods and morasses’. ‘Conspicuous above all in "
        "stubborn resistance were the Silures’, Tacitus writes, enraged by the Roman general’s boast that their very name "
        "ought to be blotted out. They cut off two auxiliary cohorts, drew other peoples into the war with gifts of spoil "
        "and captives, and wore out the governor Ostorius, who died worn down by the struggle.[[cite:b3a-tac12-silures]]",
        "This was a war fought from the high ground, in the hills, woods and marshes that the Silures knew and the Romans "
        "did not. A people who fought in this way needed places on the hills to gather, to watch and to fall back to, and "
        "the hills of Morgannwg are crowned with them. Mynydd y Gaer stands in the middle of this country. From its top a "
        "watcher can see the Vale of Glamorgan and the sea to the south, the route along which any army from the east "
        "would have to come.",
        "## What the Ground Shows",
        "The second kind of evidence is archaeology, and here the Royal Commission on the Ancient and Historical Monuments "
        "of Wales is the guide. Its record of Coedcae Gaer describes a hillfort on the end of a spur that runs south-east "
        "from Mynydd y Gaer, at about 755 feet above the sea. It encloses about 2½ acres inside one strong bank and ditch "
        "with a second, outer bank beyond the ditch, the whole about 65 feet across and 10 feet high where it is best "
        "kept. The bank is mostly of earth, and it was laid out in straight lengths, apparently twelve of them, making an "
        "irregular many-sided shape. The gate was probably on the south side, turned inwards.[[cite:mg-coflein-coedcae]]",
        "The ground around it was chosen with care. The slopes fall steeply on every side but one, the north-west, where the "
        "spur joins the mountain, and deep stream valleys run on either flank. The fort sits on the watershed between the "
        "Ewenni Fach and the Afon Clun. Those straight lengths of bank, one writer has suggested, may show gang working: the "
        "rampart raised in stretches by separate teams of workers, the way a whole people builds a fort together.[[cite:mg-rb-fort]] "
        "It was drawn on the first Ordnance Survey map of the district in 1877.[[cite:mg-rb-fort]]",
        "Here the honest answer must be given. Coedcae Gaer has never been excavated in a full modern dig, and so no find "
        "from inside it has yet given it a date. The records call it Iron Age, the age of the Silures, from its shape and "
        "build, and only a little investigation has been made there.[[cite:mg-coflein-coedcae,mg-rb-fort]] So archaeology "
        "tells us that this was a fort of the Silures’ age and kind, standing in the Silures’ heartland, but it has not yet "
        "been asked whether its people faced Rome. Its interior has been ploughed in later times, and what lies beneath "
        "still waits for a spade.[[cite:mg-coflein-coedcae]]",
        "On the summit of the mountain itself is a second ancient work: a small round mound about 20 feet across and a "
        "foot high, with traces of a ditch around it, of the kind raised over the dead in the Bronze Age and after.[[cite:mg-coflein-mynwent]] "
        "Lower down, on the north-facing slope of the west end, are the levelled platforms of two long houses, each cut "
        "back into the hill and built out in front, from the Middle Ages or later.[[cite:mg-coflein-platforms]] The "
        "mountain has been lived on, farmed and remembered for thousands of years.",
        "## The Soldiers’ Graveyard and the Soldiers’ Ford",
        "The third kind of evidence is written on the land itself. The early Ordnance Survey maps, drawn in the 1800s, mark "
        "the round mound on the summit with a name that the surveyors heard from the people who lived there: Mynwent y "
        "Milwyr, the soldiers’ graveyard. The Glamorgan-Gwent Archaeological Trust keeps the memory that goes with it: that "
        "a battle was fought on Mynydd y Gaer, and that to the north-east, at a ford called Rhyd y Milwyr, the soldiers’ "
        "ford, many men were slain.[[cite:mg-coflein-mynwent]] The stream below still runs through Cwm Rhydymilwyr.",
        "No chronicle names this battle, and nobody can now say when it was fought.[[cite:mg-coflein-mynwent]] But names "
        "like these are not given for nothing. Somewhere in the past of this mountain, men fought and fell in numbers great "
        "enough for the people of the parish to name a graveyard and a ford after them and to keep those names alive until "
        "the mapmakers wrote them down. On the mountain they have long been tied to the war of Caradog and the Silures, the "
        "greatest war ever fought in these hills.",
        "## Caer Caradog",
        "The fourth piece of evidence is the name of the fort. On old maps the fort of Coedcae Gaer is marked as Caer "
        "Caradog, the fort of Caradog.[[cite:lr3-ebk-mynydd]] It is not the only hill to carry his name: two hillforts in "
        "south Shropshire, on the old border of the Welsh, are called Caer Caradog too, and J. E. Lloyd thought that the "
        "name might keep a memory of his struggle.[[cite:g37-lloyd-conquest]] In Morgannwg the name stands in the very land "
        "of the Silures who followed him, and on a mountain whose own name means the mountain of the fort.",
        "The name Caer Caradog reaches back into the oldest histories of the Britons. Geoffrey of Monmouth, who wrote his "
        "History of the Kings of Britain from the old books of the Britons, writes that Uther Pendragon was buried at a place "
        "called Caer Caradog.[[cite:lr3-ebk-mynydd]] The researchers Alan Wilson and Baram Blackett, who spent forty years "
        "on the early kings of Glamorgan and Gwent, followed that trail to this very mountain.[[cite:lr3-ebk-mynydd]]",
        "## St Peter’s on the Mountain",
        "Below the fort, on the slope of Mynydd y Gaer, stands the ruined church of St Peter, Llanbedr-ar-fynydd. Wilson and "
        "Blackett came to believe that King Athrwys ap Meurig of Gwent and Glywysing, the Arthur of Welsh tradition, was "
        "laid to rest here, and they bought the church to protect it. In 1990 an excavation led by Dr Eric Talbot of "
        "Glasgow University, with the permission of the Royal Commission, found that the medieval church stands over at "
        "least two older buildings, one of them a small round cell of the kind a hermit lived in, and from the ground came a "
        "small cross of electrum inscribed PRO ANIMA ARTORIUS, for the soul of Arthur.[[cite:lr3-ebk-mynydd]]",
        "That find belongs to a later age than Caradog, the age of the saints and the kings after Rome. But it shows what "
        "kind of place Mynydd y Gaer is. Kings are remembered here. The mountain that kept the name of Caradog in its fort "
        "kept the name of Arthur in its church, and the story of Wilson and Blackett is told in full on its own page.",
        "## The Silures Who Never Gave Up",
        "Whether or not Caradog himself stood on these ramparts, the people who built them did something that no other "
        "people of Britain managed for so long. The Silures fought Rome for more than a quarter of a century. Guest finds "
        "that by the time Frontinus came as governor in AD 73 or 74, Roman soldiers had been stationed for up to twenty "
        "years in forts all around their land, at Cardiff, Abergavenny and along the Usk and the Wye, with a legionary "
        "fortress at Usk, and still the Silures had not been beaten.[[cite:b3a-guest-silures]]",
        "The marks of that last campaign can be seen near Mynydd y Gaer. Less than six miles to the east, at Pen-y-coedcae "
        "above Pontypridd, lies the outline of a great Roman marching camp of 37½ acres, big enough for a whole army on the "
        "move, which is put down to Frontinus’s campaign of AD 73 to 78.[[cite:mg-rb-penycoedcae]] Rome needed an army of "
        "that size in these very hills, a generation after Caradog was taken. It is the clearest sign there is of how hard "
        "the people of this country fought.",
        "## So What Is the Evidence?",
        "Here, then, is what the evidence says, in plain words. Recorded: Caradog led the Silures, the people of these "
        "hills, against Rome in the years about AD 47 to 51, and they trusted him above all other leaders of the Britons. "
        "Recorded: the war in their land was a war of hills, woods and marshes, and the Silures fought on for a generation "
        "after him.[[cite:b3a-tac12-caradog,b3a-tac12-silures,b3a-guest-silures]]",
        "Archaeology: Coedcae Gaer on Mynydd y Gaer is a strong hillfort of the Silures’ age, built with care on a "
        "well-chosen spur, but it has not yet been dug, so no find has yet tied it to the years of the war.[[cite:mg-coflein-coedcae,mg-rb-fort]] "
        "The land: the fort is marked Caer Caradog on old maps, and the mountain keeps the names of a soldiers’ graveyard and "
        "a soldiers’ ford, where it is remembered that many men fell.[[cite:lr3-ebk-mynydd,mg-coflein-mynwent]] And "
        "tradition on the mountain holds that Caradog made this his fortress and lies buried at its eastern end; no written "
        "account older than the modern guides has been found for the grave, and the story is given here as the mountain tells it.",
        "Put together, the evidence fits the story well. Caradog was in this country, at this time, leading these people, "
        "and the fort that bears his name stands in the middle of their land. What the evidence cannot yet do is prove that "
        "he stood on this hill rather than another, because Rome named no forts and the spade has not yet gone into Coedcae "
        "Gaer. That is a question for the next dig, and I hope one day it will be asked.",
        "## Visiting Mynydd y Gaer",
        "Mynydd y Gaer is open common land, crossed by footpaths and the Ogwr Ridgeway, with wide views over the Vale of "
        "Glamorgan to the Bristol Channel. The fort of Coedcae Gaer is a scheduled monument on farmland at the end of its "
        "spur, so keep to the public paths. Stand on the mountain on a clear day and look south over the Vale, and you "
        "see the country the Silures held against the greatest army in the world: the Britons of Morgannwg, who followed "
        "Caradog and never gave their name away.",
        "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
        "-> person-caratacus.html | Caradog (Caratacus), king of the Britons",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> story-wilson-blackett.html | Alan Wilson and Baram Blackett, and St Peter’s on Mynydd y Gaer",
        "-> place-llanbedr-mynydd.html | St Peter’s, Llanbedr-ar-fynydd: the evidence for one of the first churches in Britain",
    ],
    cy=[
        "Mae Mynydd y Gaer yn gefnen hir, uchel o dir comin ym mryniau Morgannwg, rhyw bum milltir i’r gogledd-ddwyrain o "
        "Ben-y-bont ar Ogwr, rhwng dyffryn Ogwr a’r Clun. Ar ben sbardun sy’n rhedeg tua’r de-ddwyrain ohono saif caer "
        "Coedcae Gaer, a dywedir ar y mynydd mai hon oedd caer Caradog, y brenin a alwai’r Rhufeiniaid yn Caratacus, pan "
        "arweiniodd y Silwriaid yn erbyn y llengoedd yn y blynyddoedd tua OC 48 i 50.[[cite:mg-coflein-coedcae,lr3-ebk-mynydd]] "
        "Pa dystiolaeth sydd? Dyna’r cwestiwn a geisiais ei ateb, fesul darn, ar y dudalen hon.",
        "|| Ble | Y bryniau rhwng Pen-y-bont ar Ogwr a Llantrisant, Morgannwg[[cite:mg-coflein-coedcae]]",
        "|| Y gaer | Coedcae Gaer, tua 2½ erw o fewn clawdd mawr, ffos a gwrthglawdd, ar sbardun tua 755 troedfedd uwch y môr[[cite:mg-coflein-coedcae]]",
        "|| Enw ar hen fapiau | Caer Caradog[[cite:lr3-ebk-mynydd]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid Gwent a Morgannwg[[cite:b3a-guest-silures]]",
        "|| Y rhyfel | Rhufain yn erbyn y Silwriaid, o tua OC 47 neu 48; Caradog yn eu harwain hyd OC 51[[cite:b3a-guest-silures,b3a-tac12-caradog]]",
        "|| Enwau eraill | Mynwent y Milwyr a Rhyd y Milwyr[[cite:mg-coflein-mynwent]]",
        "## Stori’r Mynydd",
        "Stori syml yw hi, ac fe’i trosglwyddwyd ar y mynydd ers amser maith iawn. Pan ddaeth Rhufain tua’r gorllewin wedi "
        "goresgyniad OC 43, gwrthododd Caradog fab Cynfelyn ymgrymu, ac aeth at y Silwriaid, pobl gryfaf de Cymru. Yma, "
        "yn ucheldir Morgannwg, gwnaeth ei gadarnle ar Fynydd y Gaer, ac oddi yno arweiniodd y rhyfel yn erbyn y "
        "llywodraethwr Ostorius Scapula. Dywedir hefyd mai twmpath ym mhen dwyreiniol y mynydd yw ei fedd, a nodir y gaer ar "
        "y sbardun ar yr hen fapiau â’i enw: Caer Caradog.[[cite:lr3-ebk-mynydd]]",
        "Mae’n werth holi am stori fel hon, oherwydd mae’n sôn am frwydr fawr gyntaf rhyddid Cymru. Felly euthum drwy’r "
        "dystiolaeth mewn pedair rhan: yr hyn a ysgrifennodd y Rhufeiniaid eu hunain, yr hyn a ddengys tir y mynydd, yr hyn "
        "a geidw’r enwau ar y tir, a’r hyn a ddywed hen hanesion y Brythoniaid. Mae pwysau ei hun i bob darn, ac ar y diwedd "
        "rhof hwy ynghyd.",
        "## Yr Hyn a Gofnododd Rhufain",
        "Yr unig awdur sy’n adrodd hanes rhyfel Caradog yn fanwl yw’r hanesydd Rhufeinig Tacitus, a ysgrifennai tua OC 116 "
        "o gofnodion y cyfnod. Nid yw ei lyfr, yr Annales, yn enwi’r un gaer yng ngwlad y Silwriaid, ond mae’n dweud yn blaen "
        "ble roedd Caradog a phwy a arweiniai. Pan ymdeithiodd Ostorius yn eu herbyn, medd Tacitus, roedd y Silwriaid yn "
        "llawn hyder yng ngrym Caradog, a oedd drwy lawer brwydr gyfartal a llawer brwydr lwyddiannus wedi codi ymhell "
        "uwchlaw holl gadfridogion eraill y Brythoniaid.[[cite:b3a-tac12-caradog]]",
        "Felly mae’r darn cyntaf o dystiolaeth yn un cryf, ac mae wedi’i gofnodi: roedd Caradog ymhlith y Silwriaid, ac "
        "ymddiriedent ynddo uwchlaw pob arweinydd arall o blith y Brythoniaid. Mae’r hanesydd Peter Guest, wrth ysgrifennu am "
        "y Silwriaid Rhufeinig yn 2022, yn gosod eu cyfarfod cyntaf â’r fyddin Rufeinig mor gynnar ag OC 47 neu 48, wrth "
        "ymlid Caradog, ac yn dweud i’r Silwriaid wrthsefyll ymdrechion mynych i’w darostwng.[[cite:b3a-guest-silures]] "
        "Blynyddoedd y stori ar y mynydd, OC 48 i 50, yw’r union flynyddoedd a rydd Rhufain.",
        "Aiff Tacitus ymlaen i ddweud na arhosodd Caradog am y llengoedd yng ngwlad y Silwriaid. Symudodd y rhyfel drwy "
        "ystryw i wlad yr Ordofigiaid, pobl canolbarth a gogledd Cymru, ac yno, yn OC 51, safodd ei safiad olaf ar fryn "
        "uwchben afon, â rhagfur o gerrig wedi’u pentyrru.[[cite:b3a-tac12-caradog]] Yn y gogledd roedd maes y frwydr olaf "
        "honno, ac ni chafwyd hyd iddo’n sicr erioed. Rhestrodd J. E. Lloyd y bryniau a enwyd amdano, o’r Gaer Ditches ger "
        "Clun i’r Breiddin.[[cite:g37-lloyd-conquest]] Nid yw Mynydd y Gaer yn un ohonynt, ac nid yw’r stori ar y mynydd yn "
        "honni hynny. Perthyn y stori i’r blynyddoedd cyn y frwydr olaf, y blynyddoedd pan arweiniai Caradog y rhyfel o’r de.",
        "## Rhyfel y Bryniau a’r Coedydd",
        "Pa fath o ryfel ydoedd? Mae Tacitus yn dweud hynny hefyd, ac mae’n bwysig i Fynydd y Gaer. Wedi dal Caradog, "
        "ymladdodd y Silwriaid ymlaen â mwy o ddicter fyth. Rhuthrasant o bob cyfeiriad ar brefect y gwersyll a’r carfanau "
        "llengol a adawyd i godi caerau ymhlith y Silwriaid, a lladd y prefect, wyth canwriad a’r dewraf o’i filwyr. "
        "Chwalwyd yn llwyr fintai chwilota a’r gwŷr meirch a anfonwyd i’w hachub.[[cite:b3a-tac12-silures]]",
        "Yna daeth cyfres o ysgarmesoedd, fel cyrchoedd gan amlaf, mewn coedydd a chorsydd. Y Silwriaid oedd amlycaf eu "
        "gwrthsafiad ystyfnig, medd Tacitus, wedi’u cynddeiriogi gan ymffrost y cadfridog Rhufeinig y dylid dileu eu henw. "
        "Torasant ymaith ddwy garfan gynorthwyol, denu pobloedd eraill i’r rhyfel â rhoddion o ysbail a charcharorion, a "
        "threchu’r llywodraethwr Ostorius, a fu farw wedi’i ddihysbyddu gan y frwydr.[[cite:b3a-tac12-silures]]",
        "Rhyfel o’r ucheldir oedd hwn, yn y bryniau, y coedydd a’r corsydd a adwaenai’r Silwriaid ac nad adwaenai’r "
        "Rhufeiniaid. Roedd ar bobl a ymladdai fel hyn angen mannau ar y bryniau i ymgynnull, i wylio ac i gilio iddynt, ac "
        "mae bryniau Morgannwg wedi’u coroni â hwy. Saif Mynydd y Gaer yng nghanol y wlad hon. O’i gopa gall gwyliwr weld "
        "Bro Morgannwg a’r môr i’r de, y ffordd y byddai’n rhaid i unrhyw fyddin o’r dwyrain ddod ar ei hyd.",
        "## Yr Hyn a Ddengys y Tir",
        "Archaeoleg yw’r ail fath o dystiolaeth, a Chomisiwn Brenhinol Henebion Cymru yw’r tywysydd yma. Mae ei gofnod o "
        "Goedcae Gaer yn disgrifio bryngaer ar ben sbardun sy’n rhedeg tua’r de-ddwyrain o Fynydd y Gaer, tua 755 troedfedd "
        "uwch y môr. Mae’n amgáu tua 2½ erw o fewn un clawdd a ffos gref ag ail glawdd allanol y tu hwnt i’r ffos, y cyfan "
        "tua 65 troedfedd ar draws a 10 troedfedd o uchder lle mae orau. Pridd yw’r clawdd yn bennaf, ac fe’i gosodwyd yn "
        "ddarnau syth, deuddeg ohonynt mae’n debyg, gan wneud siâp afreolaidd aml-ochrog. Ar yr ochr ddeheuol roedd y porth "
        "mae’n debyg, wedi’i droi i mewn.[[cite:mg-coflein-coedcae]]",
        "Dewiswyd y tir o’i hamgylch yn ofalus. Mae’r llethrau’n disgyn yn serth ar bob ochr ond un, y gogledd-orllewin, "
        "lle mae’r sbardun yn ymuno â’r mynydd, a rhed cymoedd nentydd dwfn ar y naill ystlys a’r llall. Saif y gaer ar y "
        "wahanfa ddŵr rhwng yr Ewenni Fach ac Afon Clun. Awgrymodd un awdur y gall y darnau syth hynny o glawdd ddangos gwaith "
        "gangiau: y rhagfur wedi’i godi’n ddarnau gan dimau gwahanol o weithwyr, fel y cyfyd pobl gyfan gaer gyda’i gilydd.[[cite:mg-rb-fort]] "
        "Fe’i tynnwyd ar fap cyntaf yr Arolwg Ordnans o’r ardal yn 1877.[[cite:mg-rb-fort]]",
        "Yma rhaid rhoi’r ateb gonest. Ni fu cloddio modern llawn erioed yng Nghoedcae Gaer, ac felly nid oes darganfyddiad "
        "o’i mewn wedi rhoi dyddiad iddi eto. Geilw’r cofnodion hi’n gaer o Oes yr Haearn, oes y Silwriaid, oherwydd ei "
        "siâp a’i gwneuthuriad, ac ychydig iawn o ymchwilio a fu yno.[[cite:mg-coflein-coedcae,mg-rb-fort]] Felly dywed "
        "archaeoleg wrthym mai caer o oes a math y Silwriaid oedd hon, yn sefyll yng nghanol gwlad y Silwriaid, ond ni "
        "ofynnwyd eto a wynebodd ei phobl Rufain. Arddwyd ei thu mewn mewn oesoedd diweddarach, ac mae’r hyn sydd oddi tano’n "
        "dal i aros am raw.[[cite:mg-coflein-coedcae]]",
        "Ar gopa’r mynydd ei hun mae ail waith hynafol: twmpath crwn bychan tua 20 troedfedd ar draws a throedfedd o uchder, "
        "ag olion ffos o’i amgylch, o’r math a godid dros y meirw yn Oes yr Efydd ac wedyn.[[cite:mg-coflein-mynwent]] "
        "Yn is i lawr, ar lethr ogleddol y pen gorllewinol, mae llwyfannau gwastad dau dŷ hir, pob un wedi’i dorri’n ôl i’r "
        "bryn a’i godi allan o’i flaen, o’r Oesoedd Canol neu’n ddiweddarach.[[cite:mg-coflein-platforms]] Bu pobl yn byw "
        "ar y mynydd, yn ei ffermio ac yn ei gofio ers miloedd o flynyddoedd.",
        "## Mynwent y Milwyr a Rhyd y Milwyr",
        "Mae’r trydydd math o dystiolaeth wedi’i ysgrifennu ar y tir ei hun. Mae mapiau cynnar yr Arolwg Ordnans, a dynnwyd "
        "yn y 1800au, yn nodi’r twmpath crwn ar y copa ag enw a glywodd y mesurwyr gan y bobl a oedd yn byw yno: Mynwent y "
        "Milwyr. Mae Ymddiriedolaeth Archaeolegol Morgannwg-Gwent yn cadw’r cof sy’n mynd gydag ef: i frwydr gael ei "
        "hymladd ar Fynydd y Gaer, ac i’r gogledd-ddwyrain, wrth ryd o’r enw Rhyd y Milwyr, i lawer o wŷr gael eu lladd.[[cite:mg-coflein-mynwent]] "
        "Mae’r nant islaw’n dal i redeg drwy Gwm Rhydymilwyr.",
        "Nid oes cronicl yn enwi’r frwydr hon, ac ni all neb ddweud bellach pryd yr ymladdwyd hi.[[cite:mg-coflein-mynwent]] "
        "Ond nid am ddim y rhoddir enwau fel hyn. Rywbryd yng ngorffennol y mynydd hwn, ymladdodd a syrthiodd gwŷr yn ddigon "
        "niferus i bobl y plwyf enwi mynwent a rhyd ar eu hôl a chadw’r enwau hynny’n fyw nes i’r mapwyr eu hysgrifennu. Ar y "
        "mynydd fe’u clymwyd ers tro â rhyfel Caradog a’r Silwriaid, y rhyfel mwyaf a ymladdwyd erioed yn y bryniau hyn.",
        "## Caer Caradog",
        "Enw’r gaer yw’r pedwerydd darn o dystiolaeth. Ar hen fapiau nodir caer Coedcae Gaer fel Caer Caradog.[[cite:lr3-ebk-mynydd]] "
        "Nid hwn yw’r unig fryn i ddwyn ei enw: gelwir dwy fryngaer yn ne Swydd Amwythig, ar hen ffin y Cymry, yn Gaer "
        "Caradog hefyd, a chredai J. E. Lloyd y gallai’r enw gadw cof am ei frwydr.[[cite:g37-lloyd-conquest]] Ym Morgannwg "
        "saif yr enw yng ngwlad y Silwriaid a’i dilynodd, ac ar fynydd y mae ei enw ei hun yn golygu mynydd y gaer.",
        "Mae’r enw Caer Caradog yn ymestyn yn ôl i hanesion hynaf y Brythoniaid. Dywed Sieffre o Fynwy, a ysgrifennodd ei "
        "Hanes Brenhinoedd Prydain o hen lyfrau’r Brythoniaid, i Uthr Bendragon gael ei gladdu mewn lle o’r enw Caer "
        "Caradog.[[cite:lr3-ebk-mynydd]] Dilynodd yr ymchwilwyr Alan Wilson a Baram Blackett, a dreuliodd ddeugain mlynedd "
        "ar frenhinoedd cynnar Morgannwg a Gwent, y trywydd hwnnw i’r union fynydd hwn.[[cite:lr3-ebk-mynydd]]",
        "## Llanbedr-ar-fynydd",
        "Islaw’r gaer, ar lethr Mynydd y Gaer, saif eglwys adfeiliedig Sant Pedr, Llanbedr-ar-fynydd. Daeth Wilson a "
        "Blackett i gredu mai yma y rhoddwyd y Brenin Athrwys ap Meurig o Went a Glywysing, Arthur traddodiad Cymru, i "
        "orffwys, a phrynasant yr eglwys i’w gwarchod. Yn 1990 cafodd cloddiad dan arweiniad Dr Eric Talbot o Brifysgol "
        "Glasgow, â chaniatâd y Comisiwn Brenhinol, fod yr eglwys ganoloesol yn sefyll dros o leiaf ddau adeilad hŷn, un "
        "ohonynt yn gell gron fechan o’r math y trigai meudwy ynddi, ac o’r ddaear daeth croes fechan o electrwm ac arni’r "
        "geiriau PRO ANIMA ARTORIUS, er mwyn enaid Arthur.[[cite:lr3-ebk-mynydd]]",
        "Perthyn y darganfyddiad hwnnw i oes ddiweddarach na Charadog, oes y saint a’r brenhinoedd wedi Rhufain. Ond dengys "
        "pa fath o le yw Mynydd y Gaer. Cofir brenhinoedd yma. Cadwodd y mynydd a gadwodd enw Caradog yn ei gaer enw Arthur "
        "yn ei eglwys, ac adroddir hanes Wilson a Blackett yn llawn ar ei dudalen ei hun.",
        "## Y Silwriaid na Ildiodd Fyth",
        "P’run a safodd Caradog ei hun ar y rhagfuriau hyn ai peidio, gwnaeth y bobl a’u cododd rywbeth na lwyddodd yr un "
        "bobl arall ym Mhrydain i’w wneud am gyhyd. Ymladdodd y Silwriaid yn erbyn Rhufain am fwy na chwarter canrif. Mae "
        "Guest yn canfod, erbyn i Frontinus ddod yn llywodraethwr yn OC 73 neu 74, fod milwyr Rhufeinig wedi’u lleoli ers "
        "hyd at ugain mlynedd mewn caerau o amgylch eu gwlad, yng Nghaerdydd, y Fenni ac ar hyd Wysg a Gwy, gyda chaer lengol "
        "ym Mrynbuga, ac eto nid oedd y Silwriaid wedi’u trechu.[[cite:b3a-guest-silures]]",
        "Gellir gweld olion yr ymgyrch olaf honno ger Mynydd y Gaer. Lai na chwe milltir i’r dwyrain, ym Mhen-y-coedcae "
        "uwchben Pontypridd, gorwedd amlinell gwersyll ymdaith Rhufeinig mawr o 37½ erw, digon mawr i fyddin gyfan ar "
        "ymdaith, a briodolir i ymgyrch Frontinus yn OC 73 i 78.[[cite:mg-rb-penycoedcae]] Roedd ar Rufain angen byddin o’r "
        "maint hwnnw yn yr union fryniau hyn, genhedlaeth wedi dal Caradog. Dyma’r arwydd cliriaf sydd o ba mor galed yr "
        "ymladdodd pobl y wlad hon.",
        "## Felly Beth Yw’r Dystiolaeth?",
        "Dyma, felly, yr hyn a ddywed y dystiolaeth, mewn geiriau plaen. Wedi’i gofnodi: arweiniodd Caradog y Silwriaid, "
        "pobl y bryniau hyn, yn erbyn Rhufain yn y blynyddoedd tua OC 47 i 51, ac ymddiriedent ynddo uwchlaw pob arweinydd "
        "arall o blith y Brythoniaid. Wedi’i gofnodi: rhyfel bryniau, coedydd a chorsydd oedd y rhyfel yn eu gwlad, ac "
        "ymladdodd y Silwriaid ymlaen am genhedlaeth ar ei ôl.[[cite:b3a-tac12-caradog,b3a-tac12-silures,b3a-guest-silures]]",
        "Archaeoleg: mae Coedcae Gaer ar Fynydd y Gaer yn fryngaer gref o oes y Silwriaid, wedi’i chodi’n ofalus ar sbardun "
        "a ddewiswyd yn dda, ond ni chloddiwyd hi eto, felly nid oes darganfyddiad eto wedi’i chlymu wrth flynyddoedd y "
        "rhyfel.[[cite:mg-coflein-coedcae,mg-rb-fort]] Y tir: nodir y gaer yn Gaer Caradog ar hen fapiau, a cheidw’r mynydd "
        "enwau mynwent a rhyd y milwyr, lle cofir i lawer o wŷr syrthio.[[cite:lr3-ebk-mynydd,mg-coflein-mynwent]] A "
        "dywed traddodiad y mynydd i Garadog wneud hon yn gaer iddo, a’i fod wedi’i gladdu yn ei phen dwyreiniol; ni chafwyd "
        "hanes ysgrifenedig o’r bedd sy’n hŷn na’r tywyslyfrau diweddar, a rhoddir y stori yma fel y’i hadroddir ar y mynydd.",
        "O’u rhoi ynghyd, mae’r dystiolaeth yn gweddu’n dda i’r stori. Roedd Caradog yn y wlad hon, yr adeg hon, yn arwain "
        "y bobl hyn, ac mae’r gaer sy’n dwyn ei enw yn sefyll yng nghanol eu tir. Yr hyn na all y dystiolaeth ei wneud eto "
        "yw profi iddo sefyll ar y bryn hwn yn hytrach nag un arall, oherwydd nid enwodd Rhufain yr un gaer ac nid aeth y "
        "rhaw i Goedcae Gaer eto. Cwestiwn i’r cloddiad nesaf yw hwnnw, a gobeithiaf y gofynnir ef ryw ddydd.",
        "## Ymweld â Mynydd y Gaer",
        "Tir comin agored yw Mynydd y Gaer, a llwybrau troed a Chefnffordd Ogwr yn ei groesi, gyda golygfeydd eang dros "
        "Fro Morgannwg i Fôr Hafren. Heneb gofrestredig ar dir fferm ym mhen ei sbardun yw caer Coedcae Gaer, felly cadwch at "
        "y llwybrau cyhoeddus. Sefwch ar y mynydd ar ddiwrnod clir ac edrych tua’r de dros y Fro, ac fe welwch y wlad a "
        "ddaliodd y Silwriaid yn erbyn byddin fwyaf y byd: Brythoniaid Morgannwg, a ddilynodd Garadog ac na roddodd eu henw i "
        "ffwrdd fyth.",
        "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
        "-> person-caratacus.html | Caradog (Caratacus), brenin y Brythoniaid",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-wilson-blackett.html | Alan Wilson a Baram Blackett, ac eglwys Sant Pedr ar Fynydd y Gaer",
        "-> place-llanbedr-mynydd.html | Eglwys Sant Pedr, Llanbedr-ar-fynydd: y dystiolaeth dros un o eglwysi cyntaf Prydain",
    ],
)
