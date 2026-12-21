"""Pen y Gaer, Llanbedr-y-cennin: the stone-walled hillfort above the Conwy valley, guarded by fields of upright pointed
stones (chevaux-de-frise), rare in Britain; described by Pennant as Pen Caer Helen, and dug for one week in September
1905 by Harold Hughes for the Nant Conwy Antiquarian Society, with Willoughby Gardner on the defences (Archaeologia
Cambrensis 1906). Note: the 1905 dig was led by Hughes, not Baring-Gould. Ten-minute hillfort page, batch 2 (15 Dec
2026), writer b. Place id "pen-y-gaer-llanbedr", page place-pen-y-gaer-llanbedr.html.

Sources read 15 Dec 2026 (prefix pygl-): Coflein (RCAHMW) NPRN 95289, read in the browser on the PC; Heneb HER
(archwilio) PRN 663; Harold Hughes, The Exploration of Pen-y-Gaer above Llanbedr-y-Cenin, with J. E. Lloyd's note on
the name, and Willoughby Gardner, Note on the Defences of Pen-y-Gaer, Archaeologia Cambrensis 6th ser. vol. 6 (1906)
pp. 241-266 (archive.org archaeologiacam06moorgoog); W. Boyd Dawkins, Tre'r Ceiri: introductory note, Arch. Camb. 6th
ser. vol. 7 (1907) pp. 35-36 (archive.org archaeologiacam12assogoog); Thomas Pennant, Tours in Wales, ed. Rhys (1883)
vol. III pp. 129-130 (archive.org toursinwales03penn); Samuel Lewis, Topographical Dictionary of Wales (1849),
Caerhên and Llanbedr-y-cennin (British History Online); George Smith, Hillforts and Hut Groups of North-West Wales,
Internet Archaeology 48 (2018).
House rules (EDITORIAL.md): no feelings, no "I visited"; Britons, never Celts; miles and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_AC06 = "https://archive.org/details/archaeologiacam06moorgoog"

CITES["pygl-coflein"] = src(
    "Coflein 95289", "Coflein 95289", "Pen-y-Gaer Hillfort (NPRN 95289)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 1950",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), 1950",
    "A strongly walled fort crowning a hill at the east end of a long ridge running down from the Carneddau to the Conwy "
    "valley; three ramparts, almost certainly the work of several periods; the entrance at the west end, at the easiest "
    "approach; outside the outer rampart on the south and west two areas set with pointed stones to form a "
    "chevaux-de-frise, local rocks 0.3 to 0.9 m long, mostly the shorter; 20 huts inside and between the ramparts, one "
    "with evidence of iron working.",
    "Caer gref â muriau ar ben bryn ym mhen dwyreiniol cefnen hir sy’n rhedeg i lawr o’r Carneddau i ddyffryn Conwy; "
    "tri rhagfur, gwaith sawl cyfnod bron yn sicr; y fynedfa yn y pen gorllewinol, lle mae’r ffordd ati hawddaf; y tu "
    "allan i’r rhagfur allanol ar y de a’r gorllewin ddwy ardal o gerrig pigfain wedi’u gosod i wneud chevaux-de-frise, "
    "creigiau lleol 0.3 i 0.9 m o hyd, y rhai byrraf gan mwyaf; 20 o gytiau y tu mewn a rhwng y rhagfuriau, ac un yn "
    "dangos gweithio haearn.",
    url="https://coflein.gov.uk/en/site/95289")

CITES["pygl-her"] = src(
    "Archwilio, PRN 663", "Archwilio, PRN 663", "Pen y Gaer Hillfort, Llanbedr y Cennin (PRN 663)",
    "Heneb, the Trust for Welsh Archaeology, Historic Environment Record",
    "Heneb, Ymddiriedolaeth Archaeoleg Cymru, y Cofnod Amgylchedd Hanesyddol",
    "A later prehistoric hillfort of the first millennium BC, a scheduled monument, in a dramatic position, its complex "
    "defences showing long use and remodelling; a chevaux-de-frise at the entrance and outside the ramparts on the "
    "south, rare in Britain; up to three ramparts on the south and west, the inner of stone, about 15 ft thick and "
    "enclosing the whole fort, the others of stone and earth; the fort at 1,247 ft above sea level; the western entrance "
    "passage lined with drystone walls; foundations of 12 huts visible, round platforms for houses; a sheepfold built "
    "over the entrance in the early nineteenth century; two round barrows north-west of the entrance; part excavation "
    "in 1939.",
    "Bryngaer gynhanesyddol ddiweddar o’r mileniwm cyntaf CC, heneb gofrestredig, mewn safle trawiadol, a’i "
    "hamddiffynfeydd cymhleth yn dangos defnydd hir ac ailwampio; chevaux-de-frise wrth y fynedfa a thu allan i’r "
    "rhagfuriau ar y de, prin ym Mhrydain; hyd at dri rhagfur ar y de a’r gorllewin, y mewnol o gerrig, tua 15 "
    "troedfedd o drwch ac yn amgáu’r gaer gyfan, y lleill o gerrig a phridd; y gaer 1,247 troedfedd uwchben y môr; "
    "tramwyfa’r fynedfa orllewinol â muriau sych o boptu; sylfeini 12 cwt i’w gweld, llwyfannau crwn i dai; corlan a "
    "godwyd dros y fynedfa yn gynnar yn y bedwaredd ganrif ar bymtheg; dau grug crwn i’r gogledd-orllewin o’r fynedfa; "
    "cloddio rhannol yn 1939.",
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT663")

CITES["pygl-hughes"] = src(
    "Hughes, Arch. Camb. 1906", "Hughes, Arch. Camb. 1906", "The Exploration of Pen-y-Gaer, above Llanbedr-y-Cenin",
    "Harold Hughes, Archaeologia Cambrensis, 6th series, vol. 6 (1906), pp. 241-256; archive.org",
    "Harold Hughes, Archaeologia Cambrensis, 6ed gyfres, cyf. 6 (1906), tt. 241-256; archive.org",
    "A week’s digging from 18 September 1905 for the Nant Conwy Antiquarian Society, by leave of the owner Major Ashley; "
    "six local labourers; the Parish Enclosures Map of 1858 the earliest plan; the eastern part of the camp the land of "
    "General Gough; two cremation mounds outside the fort, one with copper, one with bronze; fifteen sites opened inside; "
    "a hut 19 ft across with walls of slabs on edge and a hearth; many rubbing-stones of conglomerate, pebbles and "
    "sling-stones, half a spindle-whorl; slag run out from an iron-smelting furnace on site VII and a lump of iron with "
    "slag at site IXa, analysed at Bangor by Dr Kennedy Orton and William Roberts; the south wall 14 ft 6 in thick, "
    "robbed for field walls about the middle of the nineteenth century; forty fallen pointed stones in 35 square feet of "
    "the second ditch; iron was worked in the camp.",
    "Wythnos o gloddio o 18 Medi 1905 i Gymdeithas Hynafiaethau Nant Conwy, drwy ganiatâd y perchennog yr Uwchgapten "
    "Ashley; chwe gweithiwr lleol; Map Cau Tiroedd y Plwyf 1858 yw’r cynllun cynharaf; rhan ddwyreiniol y gwersyll yn "
    "dir y Cadfridog Gough; dau dwmpath amlosgi y tu allan i’r gaer, un â chopr, un ag efydd; agorwyd pymtheg safle y tu "
    "mewn; cwt 19 troedfedd ar draws â muriau o lechi ar eu hochr ac aelwyd; llawer o gerrig rhwbio o gydgreigiau, "
    "cerrig crynion a cherrig ffon dafl, hanner troell gwerthyd; sorod wedi rhedeg o ffwrnais doddi haearn ar safle VII "
    "a thalp o haearn â sorod ar safle IXa, a ddadansoddwyd ym Mangor gan Dr Kennedy Orton a William Roberts; y mur "
    "deheuol 14 troedfedd 6 modfedd o drwch, a ysbeiliwyd am furiau caeau tua chanol y bedwaredd ganrif ar bymtheg; "
    "deugain o gerrig pigfain wedi syrthio mewn 35 troedfedd sgwâr o’r ail ffos; gweithid haearn yn y gwersyll.",
    url=_AC06)

CITES["pygl-lloyd"] = src(
    "Lloyd, in Arch. Camb. 1906", "Lloyd, yn Arch. Camb. 1906", "Note on the name of Pen-y-Gaer",
    "J. E. Lloyd, in Harold Hughes, Archaeologia Cambrensis, 6th series, vol. 6 (1906), pp. 242-243; archive.org",
    "J. E. Lloyd, yn Harold Hughes, Archaeologia Cambrensis, 6ed gyfres, cyf. 6 (1906), tt. 242-243; archive.org",
    "Pennant was the first to note the fort, which he understood to be called Pen Caer Helen, and climbed it hoping to "
    "find the Roman road called Sarn Helen; Egerton Phillimore gave the name as Pen Caer Llin; the old one-inch Ordnance "
    "map (engraved 1841) has Pen y Gaer; Lady Charlotte Guest’s notes to the Mabinogion made it the Caer Dathal of the "
    "Red Book, but Caer Dathal is said to be in Arfon, near the sea, while Pen y Gaer is in Arllechwedd Isaf.",
    "Pennant oedd y cyntaf i sylwi ar y gaer, a ddeallodd ei bod yn cael ei galw’n Pen Caer Helen, a’i dringo yn y "
    "gobaith o gael y ffordd Rufeinig a elwir Sarn Helen; rhoddodd Egerton Phillimore yr enw fel Pen Caer Llin; mae’r "
    "hen fap Ordnans modfedd (a ysgythrwyd 1841) yn rhoi Pen y Gaer; gwnaeth nodiadau’r Fonesig Charlotte Guest i’r "
    "Mabinogion hi’n Gaer Dathal y Llyfr Coch, ond dywedir bod Caer Dathal yn Arfon, ger y môr, a Phen y Gaer yn "
    "Arllechwedd Isaf.",
    url=_AC06)

CITES["pygl-gardner"] = src(
    "Gardner, Arch. Camb. 1906", "Gardner, Arch. Camb. 1906", "Note on the Defences of Pen-y-Gaer",
    "Willoughby Gardner, Archaeologia Cambrensis, 6th series, vol. 6 (1906), pp. 257-266; archive.org",
    "Willoughby Gardner, Archaeologia Cambrensis, 6ed gyfres, cyf. 6 (1906), tt. 257-266; archive.org",
    "The south side, a slope about 70 ft wide between two bosses of rock, the eastern scarped into a flanking bastion; "
    "the great rubble wall 14½ ft thick and now about 5 ft high, probably once twice that; below it a berm of 20 ft, a "
    "ditch, a low rampart, a slope of 40 ft, a second ditch, a second rampart, a steep scarp of 33 ft, a third ditch, a "
    "glacis some 60 ft long and a small fourth ditch; on the glacis Pennant’s ‘sharp-pointed stones’, set close along "
    "its lower edge (seven in 9 ft 6 in), of slate from the central ridge and grit from the bastion rock, 1 ft to 2 ft "
    "4 in long; in the bottom of the second ditch a hidden belt of spikes, one still upright 3 ft 1 in long, sunk 1 ft "
    "3 in and wedged with flat stones, forty found in 35 square feet.",
    "Yr ochr ddeheuol, llethr tua 70 troedfedd o led rhwng dau dalp o graig, a’r un dwyreiniol wedi’i dorri’n fastiwn i "
    "amddiffyn yr ystlys; y mur rwbel mawr 14½ troedfedd o drwch a thua 5 troedfedd o uchder heddiw, ddwywaith hynny "
    "unwaith mae’n debyg; islaw berm 20 troedfedd, ffos, rhagfur isel, llethr 40 troedfedd, ail ffos, ail ragfur, llethr "
    "serth 33 troedfedd, trydedd ffos, rhiw tua 60 troedfedd o hyd a phedwaredd ffos fach; ar y rhiw ‘gerrig pigfain’ "
    "Pennant, yn agos at ei gilydd ar hyd ei hymyl isaf (saith mewn 9 troedfedd 6 modfedd), o lechfaen o’r grib ganol a "
    "grut o graig y bastiwn, 1 droedfedd i 2 droedfedd 4 modfedd o hyd; yng ngwaelod yr ail ffos lain gudd o bigau, un yn "
    "dal i sefyll 3 troedfedd 1 fodfedd o hyd, wedi’i suddo 1 droedfedd 3 modfedd a’i lletemu â cherrig gwastad, deugain "
    "wedi’u cael mewn 35 troedfedd sgwâr.",
    url=_AC06)

CITES["pygl-pennant"] = src(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. III, pp. 129-130",
    "Thomas Pennant, Tours in Wales, edited by John Rhys (Caernarvon, 1883); archive.org",
    "Thomas Pennant, Tours in Wales, golygwyd gan John Rhys (Caernarfon, 1883); archive.org",
    "Caer Hen, the old Conovium, near the river, with Roman bricks, one stamped Leg. X, and a hypocaust; then up a very "
    "steep road by the church of Llanbedr to the summit of Pen Caer Helen, in search of Helen’s road; ‘a British post of "
    "great strength, and in some parts singularly guarded’, with fosses, vast ramparts of stone, the facing of walls and "
    "three or four round buildings, and ‘two considerable spaces of ground thickly set with sharp-pointed stones, set "
    "upright in the earth, as if they had been to serve the use of chevaux de frise’; the views of Carnedd Llywelyn and "
    "of the whole fertile Nant Conwy.",
    "Caer Hen, yr hen Conovium, ger yr afon, â brics Rhufeinig, un â’r stamp Leg. X, a hypocawst; yna i fyny ffordd "
    "serth iawn heibio i eglwys Llanbedr at gopa Pen Caer Helen, i chwilio am ffordd Helen; ‘amddiffynfa Frythonig o "
    "gryfder mawr, ac wedi’i gwarchod yn hynod mewn rhai mannau’, â ffosydd, rhagfuriau anferth o gerrig, wyneb muriau a "
    "thri neu bedwar adeilad crwn, a ‘dau ddarn sylweddol o dir wedi’u gosod yn drwch â cherrig pigfain, ar eu sefyll "
    "yn y ddaear, fel petaent i wasanaethu fel chevaux de frise’; golygfeydd Carnedd Llywelyn a holl Nant Conwy "
    "ffrwythlon.",
    url="https://archive.org/details/toursinwales03penn")

CITES["pygl-dawkins"] = src(
    "Boyd Dawkins, Arch. Camb. 1907", "Boyd Dawkins, Arch. Camb. 1907", "Tre’r Ceiri: introductory note",
    "W. Boyd Dawkins, Archaeologia Cambrensis, 6th series, vol. 7 (1907), pp. 35-36; archive.org",
    "W. Boyd Dawkins, Archaeologia Cambrensis, 6ed gyfres, cyf. 7 (1907), tt. 35-36; archive.org",
    "Pen-y-Gaer, some two miles south-west of the Roman fort of Caerhun on the Conwy, where the approaches are made "
    "difficult by a chevaux-de-frise of blocks of stone planted in the ground to prevent a rush; no such arrangement at "
    "Tre’r Ceiri.",
    "Pen-y-Gaer, rhyw ddwy filltir i’r de-orllewin o’r gaer Rufeinig yng Nghaerhun ar afon Conwy, lle gwneir y ffordd "
    "ati’n anodd gan chevaux-de-frise o flociau carreg wedi’u plannu yn y ddaear i rwystro rhuthr; dim trefn o’r fath "
    "yn Nhre’r Ceiri.",
    url="https://archive.org/details/archaeologiacam12assogoog")

CITES["pygl-lewis"] = src(
    "Lewis, 1849", "Lewis, 1849", "Caerhên and Llanbedr-y-cennin, Caernarfonshire",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online",
    "Caerhên, the Conovium of the Romans, on the west bank of the Conwy; the fort a square of 260 ft a side, about 167 "
    "yards from the river; coins, lamps, vases and bricks, one inscribed Leg. X; a Roman building of five rooms and a sweating-room "
    "found in 1801; a cake of copper of forty pounds with an inscription. Llanbedr-y-cennin: a parish on the Conwy, with a "
    "fair on 3 and 4 October for mountain ponies (merlynod); a road from the village climbs the mountain to the old "
    "Roman road from Caerhên to Aber through the pass of Bwlch y Ddeufaen, named from two great stones.",
    "Caerhên, Conovium y Rhufeiniaid, ar lan orllewinol Conwy; y gaer yn sgwâr 260 troedfedd bob ochr, tua 167 llath o’r "
    "afon; darnau arian, lampau, llestri a brics, un â’r arysgrif Leg. X; adeilad Rhufeinig o bum ystafell ac ystafell chwysu a "
    "gafwyd yn 1801; talp o gopr deugain pwys ag arysgrif. Llanbedr-y-cennin: plwyf ar afon Conwy, â ffair ar 3 a 4 Hydref i "
    "ferlod mynydd (merlynod); mae ffordd o’r pentref yn dringo’r mynydd at yr hen ffordd Rufeinig o Gaerhên i Aber drwy "
    "fwlch y Ddeufaen, a enwyd o ddau faen mawr.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp139-150")

CITES["pygl-smith"] = src(
    "Smith, Internet Archaeology 48", "Smith, Internet Archaeology 48", "Hillforts and Hut Groups of North-West Wales",
    "George Smith (Gwynedd Archaeological Trust), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "George Smith (Ymddiriedolaeth Archaeolegol Gwynedd), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "West of the Conwy the upland grazing is dominated by the two major forts of Pen y Gaer and Caer Seion; Pen-y-gaer "
    "(Conwy) is among the forts with house platforms but no evidence of Roman-period occupation; Caer Helen, ‘the Fort "
    "of Elen’, among the hillforts named after people.",
    "I’r gorllewin o’r Conwy mae’r porfeydd mynydd yn cael eu rheoli gan ddwy brif gaer, Pen y Gaer a Chaer Seion; mae "
    "Pen-y-gaer (Conwy) ymhlith y caerau â llwyfannau tai ond heb dystiolaeth o fyw yno yng nghyfnod Rhufain; Caer Helen, "
    "‘Caer Elen’, ymhlith y bryngaerau a enwyd ar ôl pobl.",
    url="https://intarch.ac.uk/journal/issue48/6/1.html")

LONG["pen-y-gaer-llanbedr"] = dict(
    en=[
        "Pen y Gaer stands on a high knoll above Llanbedr-y-cennin, at the end of a long ridge that runs down from the "
        "Carneddau to the Conwy valley. Its builders ringed it with a great stone wall and ramparts, and then did "
        "something that almost no other fort-builders in Britain did: on the gentle slopes where an enemy could charge, "
        "they planted fields of sharp stones upright in the ground, points to the sky.[[cite:pygl-coflein,pygl-her]] "
        "These stone spikes, called chevaux-de-frise, are still there, and they make Pen y Gaer one of the most "
        "remarkable hillforts in Wales.",
        "|| Where | Above Llanbedr-y-cennin, on the west side of the Conwy valley[[cite:pygl-coflein]]",
        "|| Height | About 1,247 feet (380 metres) above the sea[[cite:pygl-her]]",
        "|| The defences | A stone wall about 15 feet thick and up to three ramparts on the south and west[[cite:pygl-her]]",
        "|| The spikes | Two fields of pointed stones outside the ramparts on the south and west[[cite:pygl-coflein]]",
        "|| The houses | Twenty hut sites, one with an iron-smelting hearth[[cite:pygl-coflein,pygl-hughes]]",
        "|| Other names | Pen Caer Helen; Caer Helen[[cite:pygl-lloyd,pygl-smith]]",
        "## Above the Vale of Conwy",
        "The Conwy is the great river of north Wales, and its valley runs from the mountains to the sea at Conwy. On "
        "its western side the land climbs steeply to the high moors of the Carneddau, and one of the long ridges that "
        "comes down from them ends in a rocky knoll above the village of Llanbedr-y-cennin. On that knoll, at about "
        "1,247 feet above the sea, the Britons built Pen y Gaer.[[cite:pygl-coflein,pygl-her]] Heneb, the Trust for "
        "Welsh Archaeology, describes its position as dramatic.[[cite:pygl-her]]",
        "Thomas Pennant climbed to it in the 1770s and wrote of the view in two directions. One way lay a wild and barren "
        "prospect of Carnedd Llywelyn and ‘a long tract of rude hills and stoney bottoms’. The other way could be seen "
        "‘the whole extent of the fertile Nant Conwy’.[[cite:pygl-pennant]] The fort stands between the two worlds of "
        "the people who built it: the summer grazing of the mountain behind, and the fields and river of the valley "
        "below. George Smith of the Gwynedd Archaeological Trust counts Pen y Gaer, with Caer Seion near Conwy, as one "
        "of the two major forts that dominate the upland west of the river.[[cite:pygl-smith]]",
        "## Pennant Finds Pen Caer Helen",
        "Pennant was the first to write about the fort. He came up from the Roman fort at Caerhun, the old Conovium, "
        "and turned up a very steep road by the church of Llanbedr, hoping to find more of ‘Helen’s noted road’, the "
        "Roman road the Cymry call Sarn Helen. He did not find the road. Instead, he wrote, his pains ‘were rewarded by "
        "the sight of a British post of great strength, and in some parts singularly guarded’.[[cite:pygl-pennant,pygl-lloyd]]",
        "He saw ditches, ‘vast ramparts of stones, with some remains of the facing of walls, and the foundations of three "
        "or four round buildings’. Then came the sight that has drawn people to the hill ever since: ‘two considerable "
        "spaces of ground thickly set with sharp-pointed stones, set upright in the earth, as if they had been to serve "
        "the use of chevaux de frise, to impede the approach of an enemy’.[[cite:pygl-pennant]]",
        "## The Name of the Fort",
        "Pennant understood that the hill was called Pen Caer Helen, the top of Helen’s fort. J. E. Lloyd, writing in "
        "1906, noted that Egerton Phillimore gave the name instead as Pen Caer Llin, and that the old one-inch Ordnance "
        "map, engraved in 1841, has the short form, Pen y Gaer.[[cite:pygl-lloyd]] George Smith lists Caer Helen, ‘the "
        "Fort of Elen’, among the hillforts of the north-west named after people.[[cite:pygl-smith]] The name ties the "
        "fort to Elen of the Hosts, whose roads, Welsh tradition holds, crossed the country.",
        "Lady Charlotte Guest, in the notes to her Mabinogion, took Pen y Gaer to be Caer Dathal, the court of Math son "
        "of Mathonwy in the Fourth Branch. Lloyd set this aside: the Mabinogi places Caer Dathal in Arfon, near the sea "
        "and close to Aber Menai, Dinas Dinlle and Caer Arianrhod, while Pen y Gaer lies in Arllechwedd Isaf, and ‘a "
        "mediaeval writer was not in the least likely to confound’ the two.[[cite:pygl-lloyd]]",
        "## The Week of the Dig, 1905",
        "On Monday 18 September 1905 the Nant Conwy Antiquarian Society began a week of digging at Pen y Gaer. The owner, "
        "Major Ashley, gave his leave, and the society asked Harold Hughes to direct the work. Its secretary, W. B. "
        "Halhed, had done much to start it; members came up the mountain during the week; and Willoughby Gardner took "
        "the defences on the south side as his own study.[[cite:pygl-hughes]] W. O. Roberts of Plas Dulyn, Llanbedr, "
        "found six local men to dig: Robert Williams of Coed-ty-mawr, Rowland Jones of Tan-y-bwlch, Thomas Roberts, "
        "David Davies, Evan Evans and Hugh Roberts. Hughes wrote that the first two ‘displayed great intelligence and "
        "interest in their work’.[[cite:pygl-hughes]]",
        "The aim was to find the age of the fort. There was no time to clear the gateways or to make a full plan, so "
        "Hughes enlarged the Ordnance map and marked on it the fifteen places they dug inside the walls. The oldest plan "
        "of the fort he found on the Parish Enclosures Map of 1858, kept by the schoolmaster at Llanbedr. The eastern part "
        "of the camp belonged to General Gough and was not dug.[[cite:pygl-hughes]] Every trench was filled in and "
        "re-turfed when the week was done.",
        "## Cremations on the Hillside",
        "Outside the walls, to the north-west, stand two low round mounds. The diggers opened both. Under the first, 2 "
        "feet high and about 21 by 23 feet across, nearly the whole ground was covered in charcoal mixed with burnt bone, "
        "and among it lay a small piece of copper. The body had been burned where it lay, on a pyre on the hillside, and "
        "earth dug from around it piled over the ashes, leaving a shallow ring of ditch. The second mound had been dug "
        "into two years before, but it held the same charcoal and burnt bone, with tiny fragments of bronze.[[cite:pygl-hughes]] "
        "Heneb records the two as round barrows.[[cite:pygl-her]] Hughes thought they probably held the ashes of people "
        "of the fort.",
        "## The Houses and the Iron Furnace",
        "Inside the fort, round hollows and platforms mark the places of the houses, many of them cut back into the rock "
        "so that they rise one above another up the hill. The best was a hut about 19 feet across, its walls 2 feet wide, "
        "faced inside and out with slabs set on edge and filled with rubble. Its door faced south-south-west, a raised "
        "platform ran along the north side, and the hearth was against the east wall, with much charcoal and burnt "
        "stone.[[cite:pygl-hughes]] The Royal Commission later counted twenty huts in and between the ramparts, and "
        "Heneb lists twelve whose foundations can still be seen, round platforms that once carried houses of "
        "wood.[[cite:pygl-coflein,pygl-her]]",
        "The finds were the tools of daily life. There were many broken rubbing-stones of hard conglomerate, some round "
        "and some oval, with smooth flat faces worn by grinding; whetstones; half a spindle-whorl for spinning wool; and "
        "a great number of river pebbles, some smooth with use and some certainly sling-stones. In one hut lay "
        "thirty-four pebbles.[[cite:pygl-hughes]]",
        "The most important find came from one of the huts on the rocky ground near the south gate. In its floor were "
        "patches of reddish material like clay. Hughes sent samples to Dr Kennedy Orton, professor of chemistry at the "
        "University College of North Wales in Bangor, and William Roberts of Llangefni analysed them. It was slag, "
        "‘the typical appearance of old slag, probably from the smelting of iron’, run out from a furnace that had stood "
        "on that very spot. A lump of iron crusted with slag lay by the south wall.[[cite:pygl-hughes]] ‘We can, "
        "however, feel certain’, Hughes wrote, ‘that iron was employed and worked in the camp.’[[cite:pygl-hughes]] The "
        "people of Pen y Gaer smelted their own iron on their own mountain.",
        "## Who Built Pen y Gaer?",
        "Hughes could not name the century of the fort from his finds, and no dig since has given it a firm date. Heneb "
        "places it in the first millennium BC, a hillfort of the later prehistoric age, and reads its many lines of "
        "defence as the work of a long life, with the walls remodelled and the houses rearranged more than "
        "once.[[cite:pygl-her]] The Royal Commission says the three ramparts are almost certainly the work of several "
        "periods.[[cite:pygl-coflein]] It was built by the Britons of the Conwy valley before Rome came, and George Smith "
        "notes that it shows no sign of being lived in during the Roman period, though the Roman fort at Caerhun stood "
        "only about two miles away.[[cite:pygl-smith,pygl-dawkins]]",
        "## The Great Wall and the Ditches",
        "The heart of the fort is its inner wall, built wholly of stone and running right round the hilltop, about 15 "
        "feet thick, of rubble faced with dry masonry of large blocks. Outside it on the south and west, where the "
        "ground is easier, stand a middle and an outer rampart of earth and stone. The gate is at the west end, at the "
        "easiest approach, and its passage through the inner wall is lined with drystone walling.[[cite:pygl-her,pygl-coflein]]",
        "Willoughby Gardner measured the southern defences in 1905, along a line down the slope. Here the hill falls "
        "gently between two bosses of rock, and the eastern boss was cut back into a kind of bastion, so that slingers "
        "on it could strike the flank of anyone climbing the slope. At the top stood the great wall, 14½ feet thick and "
        "still about 5 feet high, ‘probably at least twice its present height’ before it was quarried. Below it came a "
        "level berm 20 feet wide and a ditch; a low rampart; a slope of 40 feet down to a second ditch; a second "
        "rampart; a steep scarp of 33 feet to a third ditch; then a long gentle glacis some 60 feet down the hill, ending "
        "in a fourth small ditch.[[cite:pygl-gardner]] Four ditches and two ramparts lay between an attacker and the wall.",
        "## The Stone Spikes",
        "On that long glacis lies the first of Pennant’s ‘spaces of ground thickly set with sharp-pointed stones’. Gardner "
        "and Hughes dug a trench up through it. Along the lower edge the stones were set in a close line, seven of them "
        "in a space only 9½ feet long. Further up they stood further apart, and many have fallen or been taken. They were "
        "from 1 foot to 2 feet 4 inches long and up to 10 inches thick, many still sharply pointed, some of slate split "
        "from the rock ridge across the middle of the fort and others of hard grit cut from the bastion rock beside "
        "them.[[cite:pygl-gardner]] Higher up the slope, Gardner thought, the points may only just have shown above the "
        "ground, ‘and were thus, owing to being less easily seen, even more dangerous’.[[cite:pygl-gardner]]",
        "Then came the surprise. In the bottom of the second ditch two pointed stones stuck up through the turf. The "
        "diggers cleared round them and found a hidden field of spikes. The larger stone was 3 feet 1 inch long, about 10 "
        "inches by 8, its blunt end sunk 1 foot 3 inches into the red clay and wedged with flat stones, its point once "
        "standing nearly 2 feet above the ground. Around it, in only 35 square feet, they found forty more long, pointed "
        "stones lying where they had fallen, with the slabs that had propped them.[[cite:pygl-gardner,pygl-hughes]] A "
        "belt of spikes about 7 feet wide had lined the bottom of the ditch, out of sight until an attacker came over "
        "the bank above it.",
        "Gardner pictured an assault on the south wall. Attackers charging up the slope would be brought to a halt by the "
        "first row of spikes, and then would have to pick their way for 45 feet or more through the points while stones "
        "from slings rained down on them from the wall and from the bastion on their flank. Those who got through, "
        "rushing over the next bank, would fall into the hidden spikes of the ditch beyond, ‘with the impetus of their "
        "dash over the bank and the pressure of the throng behind’.[[cite:pygl-gardner]] Few, he judged, would ever "
        "reach the foot of the wall.",
        "## Rare in Britain",
        "The Royal Commission describes the spikes as local rocks from about a foot to three feet long, most of them the "
        "shorter, set in two areas outside the outer rampart on the south and west, and another field guards the "
        "entrance.[[cite:pygl-coflein,pygl-her]] Heneb calls these defences rare in Britain.[[cite:pygl-her]] In 1907 "
        "William Boyd Dawkins, introducing the report on Tre’r Ceiri, pointed to Pen y Gaer as the place where the "
        "approaches ‘are rendered difficult by a chevaux-de-frise of blocks of stone’, and said that he could find no "
        "such arrangement among the tumbled stones of Tre’r Ceiri.[[cite:pygl-dawkins]] At Pen y Gaer this hard and "
        "clever way of guarding a hill can still be seen on the ground.",
        "## The Fort and the Valley Below",
        "Two miles to the north-east, on the west bank of the Conwy, the Romans later built their fort of Kanovium at "
        "Caerhun, a square of about 260 feet a side, where bricks stamped Leg. X, coins, pottery and a Roman building "
        "with a sweating-room have been found.[[cite:pygl-lewis,pygl-pennant,pygl-dawkins]] A road climbs from Llanbedr-y-cennin to the old Roman "
        "road from Caerhun to Aber, which crosses the mountains by the pass of Bwlch y Ddeufaen, named from its two "
        "great standing stones.[[cite:pygl-lewis]] The people of the valley kept their old ways on the mountain too: "
        "Samuel Lewis recorded in 1849 that Llanbedr held a fair every October for the little mountain ponies, the "
        "merlynod, that were bred on these hills.[[cite:pygl-lewis]]",
        "## The Wall That Built the Fields",
        "The great wall stood much higher once. Hughes was told that its stones had been carried away to build the many "
        "field walls of the neighbourhood, most of them about the middle of the nineteenth century when the common land "
        "was enclosed, and that the wide zig-zag path up through the southern ditches was made, or widened, as a cart "
        "track to fetch the stone.[[cite:pygl-hughes]] Gardner wrote that the fortress was ‘quarried to build the miles "
        "of sheep walls which extend over the valley below’.[[cite:pygl-gardner]] Early in the nineteenth century a "
        "large sheepfold was built over part of the entrance, with smaller folds just inside the wall.[[cite:pygl-her]] "
        "The walls that cross the hillside today are made of the fort.",
        "## Pen y Gaer Today",
        "Pen y Gaer is a scheduled monument.[[cite:pygl-her]] Paths climb to it from Llanbedr-y-cennin. The "
        "inner wall can be traced right round the hilltop, the ditches still curve below it on the south and west, and "
        "on the slopes outside them the stone spikes still stand in the grass where the Britons set them. Please keep "
        "to the paths and leave every stone in place.",
        "From the summit the view is the one Pennant described: Carnedd Llywelyn and the high moors behind, and the "
        "whole green length of the Vale of Conwy below. The people who lived here smelted iron, spun wool, ground their "
        "grain and buried their dead on the hillside, and they guarded their home with walls, ditches and fields of "
        "stone spikes as clever as any defence built in Britain before Rome. Their walls became the field walls of the "
        "valley, but the spikes they planted are still on the hill, and Pen y Gaer still stands as their work.",
        "-> place-caerseion.html | Caer Seion on Conwy Mountain, the other great fort west of the Conwy",
        "-> place-trerceiri.html | Tre’r Ceiri, the stone town on Yr Eifl",
        "-> place-segontium.html | Segontium, the Roman fort at Caernarfon",
        "-> town-llanrwst.html | Llanrwst, in the Vale of Conwy",
        "-> person-elen-luyddog.html | Elen of the Hosts, whose name the fort carries",
        "-> person-thomas-pennant.html | Thomas Pennant, who first described the spikes",
        "-> mabinogi-math.html | Math son of Mathonwy, and Caer Dathal",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Saif Pen y Gaer ar fryncyn uchel uwchben Llanbedr-y-cennin, ym mhen cefnen hir sy’n rhedeg i lawr o’r Carneddau "
        "i ddyffryn Conwy. Amgylchynodd ei hadeiladwyr hi â mur cerrig mawr a rhagfuriau, ac yna gwneud rhywbeth na "
        "wnaeth bron neb arall a gododd gaerau ym Mhrydain: ar y llethrau graddol lle gallai gelyn ruthro, plannasant "
        "gaeau o gerrig miniog ar eu sefyll yn y ddaear, a’u pigau at yr awyr.[[cite:pygl-coflein,pygl-her]] Mae’r pigau "
        "carreg hyn, a elwir yn chevaux-de-frise, yno o hyd, ac maen nhw’n gwneud Pen y Gaer yn un o fryngaerau mwyaf "
        "hynod Cymru.",
        "|| Ble | Uwchben Llanbedr-y-cennin, ar ochr orllewinol dyffryn Conwy[[cite:pygl-coflein]]",
        "|| Uchder | Tua 1,247 troedfedd (380 metr) uwchben y môr[[cite:pygl-her]]",
        "|| Yr amddiffynfeydd | Mur cerrig tua 15 troedfedd o drwch a hyd at dri rhagfur ar y de a’r gorllewin[[cite:pygl-her]]",
        "|| Y pigau | Dau gae o gerrig pigfain y tu allan i’r rhagfuriau ar y de a’r gorllewin[[cite:pygl-coflein]]",
        "|| Y tai | Ugain safle cwt, ac un ag aelwyd doddi haearn[[cite:pygl-coflein,pygl-hughes]]",
        "|| Enwau eraill | Pen Caer Helen; Caer Helen[[cite:pygl-lloyd,pygl-smith]]",
        "## Uwchben Dyffryn Conwy",
        "Conwy yw afon fawr gogledd Cymru, ac mae ei dyffryn yn rhedeg o’r mynyddoedd i’r môr yng Nghonwy. Ar ei ochr "
        "orllewinol mae’r tir yn dringo’n serth at rostiroedd uchel y Carneddau, ac mae un o’r cefnennau hir sy’n dod i "
        "lawr ohonynt yn gorffen mewn bryncyn creigiog uwchben pentref Llanbedr-y-cennin. Ar y bryncyn hwnnw, tua 1,247 "
        "troedfedd uwchben y môr, cododd y Brythoniaid Ben y Gaer.[[cite:pygl-coflein,pygl-her]] Mae Heneb, "
        "Ymddiriedolaeth Archaeoleg Cymru, yn disgrifio’i safle fel un trawiadol.[[cite:pygl-her]]",
        "Dringodd Thomas Pennant ati yn y 1770au ac ysgrifennu am yr olygfa i ddau gyfeiriad. Ar un llaw roedd golwg wyllt "
        "a diffaith ar Garnedd Llywelyn ac ‘ehangder hir o fryniau garw a phantiau caregog’. Ar y llall gellid gweld ‘holl "
        "hyd Nant Conwy ffrwythlon’.[[cite:pygl-pennant]] Saif y gaer rhwng dau fyd y bobl a’i cododd: porfa haf y mynydd "
        "y tu ôl, a chaeau ac afon y dyffryn islaw. Mae George Smith o Ymddiriedolaeth Archaeolegol Gwynedd yn cyfrif Pen "
        "y Gaer, gyda Chaer Seion ger Conwy, yn un o’r ddwy brif gaer sy’n rheoli’r ucheldir i’r gorllewin o’r afon.[[cite:pygl-smith]]",
        "## Pennant yn Cael Pen Caer Helen",
        "Pennant oedd y cyntaf i ysgrifennu am y gaer. Daeth i fyny o’r gaer Rufeinig yng Nghaerhun, yr hen Conovium, a "
        "throi i fyny ffordd serth iawn heibio i eglwys Llanbedr, yn y gobaith o gael mwy o ‘ffordd enwog Helen’, y ffordd "
        "Rufeinig a eilw’r Cymry’n Sarn Helen. Ni chafodd y ffordd. Yn hytrach, ysgrifennodd, fe’i ‘gwobrwywyd gan olwg ar "
        "amddiffynfa Frythonig o gryfder mawr, ac wedi’i gwarchod yn hynod mewn rhai mannau’.[[cite:pygl-pennant,pygl-lloyd]]",
        "Gwelodd ffosydd, ‘rhagfuriau anferth o gerrig, â rhai olion o wyneb muriau, a sylfeini tri neu bedwar adeilad "
        "crwn’. Yna daeth yr olygfa sydd wedi denu pobl i’r bryn byth ers hynny: ‘dau ddarn sylweddol o dir wedi’u gosod "
        "yn drwch â cherrig pigfain, ar eu sefyll yn y ddaear, fel petaent i wasanaethu fel chevaux de frise, i rwystro "
        "gelyn rhag nesáu’.[[cite:pygl-pennant]]",
        "## Enw’r Gaer",
        "Deallodd Pennant mai Pen Caer Helen oedd enw’r bryn. Nododd J. E. Lloyd, yn ysgrifennu yn 1906, fod Egerton "
        "Phillimore yn rhoi’r enw yn hytrach fel Pen Caer Llin, a bod yr hen fap Ordnans modfedd, a ysgythrwyd yn 1841, yn "
        "rhoi’r ffurf fer, Pen y Gaer.[[cite:pygl-lloyd]] Mae George Smith yn rhestru Caer Helen, ‘Caer Elen’, ymhlith "
        "bryngaerau’r gogledd-orllewin a enwyd ar ôl pobl.[[cite:pygl-smith]] Mae’r enw’n clymu’r gaer wrth Elen "
        "Luyddog, y croesai ei ffyrdd y wlad yn ôl traddodiad Cymreig.",
        "Yn y nodiadau i’w Mabinogion, cymerodd y Fonesig Charlotte Guest mai Pen y Gaer oedd Caer Dathal, llys Math fab "
        "Mathonwy yn y Bedwaredd Gainc. Rhoddodd Lloyd hynny o’r neilltu: mae’r Mabinogi’n gosod Caer Dathal yn Arfon, ger "
        "y môr ac yn agos at Aber Menai, Dinas Dinlle a Chaer Arianrhod, tra bod Pen y Gaer yn Arllechwedd Isaf, ac ‘nid "
        "oedd awdur canoloesol yn debygol o gwbl o gymysgu’ y ddau.[[cite:pygl-lloyd]]",
        "## Wythnos y Cloddio, 1905",
        "Ddydd Llun 18 Medi 1905 dechreuodd Cymdeithas Hynafiaethau Nant Conwy wythnos o gloddio ym Mhen y Gaer. Rhoddodd "
        "y perchennog, yr Uwchgapten Ashley, ei ganiatâd, a gofynnodd y gymdeithas i Harold Hughes gyfarwyddo’r gwaith. "
        "Roedd ei hysgrifennydd, W. B. Halhed, wedi gwneud llawer i’w gychwyn; daeth aelodau i fyny’r mynydd yn ystod yr "
        "wythnos; a chymerodd Willoughby Gardner amddiffynfeydd yr ochr ddeheuol yn astudiaeth iddo’i hun.[[cite:pygl-hughes]] "
        "Cafodd W. O. Roberts o Blas Dulyn, Llanbedr, chwe dyn lleol i gloddio: Robert Williams o Goed-tŷ-mawr, Rowland "
        "Jones o Dan-y-bwlch, Thomas Roberts, David Davies, Evan Evans a Hugh Roberts. Ysgrifennodd Hughes fod y ddau "
        "gyntaf wedi ‘dangos deallusrwydd a diddordeb mawr yn eu gwaith’.[[cite:pygl-hughes]]",
        "Y nod oedd cael oed y gaer. Nid oedd amser i glirio’r pyrth nac i wneud cynllun llawn, felly chwyddodd Hughes y "
        "map Ordnans a nodi arno’r pymtheg lle y cloddiwyd y tu mewn i’r muriau. Cafodd gynllun hynaf y gaer ar Fap Cau "
        "Tiroedd y Plwyf 1858, yng ngofal ysgolfeistr Llanbedr. Roedd rhan ddwyreiniol y gwersyll yn eiddo i’r Cadfridog "
        "Gough ac ni chloddiwyd hi.[[cite:pygl-hughes]] Llanwyd pob ffos a’i thywarchu eto pan ddaeth yr wythnos i ben.",
        "## Amlosgiadau ar Ochr y Bryn",
        "Y tu allan i’r muriau, i’r gogledd-orllewin, saif dau dwmpath crwn isel. Agorodd y cloddwyr y ddau. O dan y "
        "cyntaf, 2 droedfedd o uchder a thua 21 wrth 23 troedfedd ar draws, roedd bron yr holl dir wedi’i orchuddio â "
        "golosg yn gymysg ag asgwrn llosg, ac yn ei ganol gorweddai darn bach o gopr. Llosgwyd y corff lle gorweddai, ar "
        "goelcerth ar ochr y bryn, a thomenwyd pridd a gloddiwyd o’i amgylch dros y lludw, gan adael cylch bas o ffos. "
        "Roedd rhywun wedi cloddio i’r ail dwmpath ddwy flynedd ynghynt, ond roedd ynddo’r un golosg ac asgwrn llosg, â "
        "darnau bach iawn o efydd.[[cite:pygl-hughes]] Mae Heneb yn cofnodi’r ddau fel crugiau crwn.[[cite:pygl-her]] "
        "Tybiai Hughes eu bod fwy na thebyg yn dal lludw rhai o bobl y gaer.",
        "## Y Tai a’r Ffwrnais Haearn",
        "Y tu mewn i’r gaer, mae pantiau a llwyfannau crwn yn nodi lleoedd y tai, llawer ohonynt wedi’u torri’n ôl i’r "
        "graig fel eu bod yn codi’r naill uwchben y llall i fyny’r bryn. Y gorau oedd cwt tua 19 troedfedd ar draws, a’i "
        "furiau 2 droedfedd o led, ag wyneb o lechi ar eu hochr tu mewn a thu allan a rwbel yn eu llenwi. Wynebai ei ddrws "
        "tua’r de-dde-orllewin, rhedai llwyfan uchel ar hyd yr ochr ogleddol, ac roedd yr aelwyd yn erbyn y mur "
        "dwyreiniol, â llawer o olosg a cherrig llosg.[[cite:pygl-hughes]] Yn ddiweddarach cyfrifodd y Comisiwn Brenhinol "
        "ugain o gytiau yn y rhagfuriau a rhyngddynt, ac mae Heneb yn rhestru deuddeg y gellir gweld eu sylfeini o hyd, "
        "llwyfannau crwn a fu unwaith yn cario tai o bren.[[cite:pygl-coflein,pygl-her]]",
        "Offer bywyd bob dydd oedd y darganfyddiadau. Roedd llawer o gerrig rhwbio toredig o gydgreigiau caled, rhai’n "
        "grwn a rhai’n hirgrwn, ag wynebau llyfn gwastad wedi treulio wrth falu; hogfeini; hanner troell gwerthyd i nyddu "
        "gwlân; a nifer fawr o gerrig crynion o’r afon, rhai’n llyfn gan ddefnydd a rhai’n sicr yn gerrig ffon dafl. Mewn "
        "un cwt gorweddai tri deg pedwar o gerrig crynion.[[cite:pygl-hughes]]",
        "Daeth y darganfyddiad pwysicaf o un o’r cytiau ar y tir creigiog ger y porth deheuol. Yn ei lawr roedd clytiau "
        "o ddefnydd cochlyd fel clai. Anfonodd Hughes samplau at Dr Kennedy Orton, athro cemeg yng Ngholeg Prifysgol "
        "Gogledd Cymru ym Mangor, a dadansoddodd William Roberts o Langefni hwy. Sorod oedd hyn, ‘â golwg nodweddiadol hen "
        "sorod, o doddi haearn mae’n debyg’, wedi rhedeg allan o ffwrnais a safai ar yr union fan. Gorweddai talp o haearn "
        "â chrwst o sorod wrth y mur deheuol.[[cite:pygl-hughes]] ‘Gallwn, fodd bynnag, fod yn sicr’, ysgrifennodd Hughes, "
        "‘fod haearn wedi’i ddefnyddio a’i weithio yn y gwersyll.’[[cite:pygl-hughes]] Toddai pobl Pen y Gaer eu haearn "
        "eu hunain ar eu mynydd eu hunain.",
        "## Pwy a Gododd Ben y Gaer?",
        "Ni allai Hughes enwi canrif y gaer o’i ddarganfyddiadau, ac nid oes cloddio ers hynny wedi rhoi dyddiad cadarn "
        "iddi. Mae Heneb yn ei gosod yn y mileniwm cyntaf CC, bryngaer o’r oes gynhanesyddol ddiweddar, ac yn darllen ei "
        "llinellau amddiffyn niferus fel gwaith oes hir, a’r muriau wedi’u hailwampio a’r tai wedi’u haildrefnu fwy nag "
        "unwaith.[[cite:pygl-her]] Dywed y Comisiwn Brenhinol mai gwaith sawl cyfnod yw’r tri rhagfur bron yn sicr.[[cite:pygl-coflein]] "
        "Fe’i codwyd gan Frythoniaid dyffryn Conwy cyn i Rufain ddod, ac mae George Smith yn nodi nad oes arwydd o fyw "
        "ynddi yng nghyfnod Rhufain, er mai dim ond tua dwy filltir i ffwrdd y safai’r gaer Rufeinig yng Nghaerhun.[[cite:pygl-smith,pygl-dawkins]]",
        "## Y Mur Mawr a’r Ffosydd",
        "Calon y gaer yw ei mur mewnol, wedi’i godi’n gyfan gwbl o gerrig ac yn rhedeg yr holl ffordd o amgylch pen y "
        "bryn, tua 15 troedfedd o drwch, o rwbel ag wyneb o waith maen sych o flociau mawr. Y tu allan iddo ar y de a’r "
        "gorllewin, lle mae’r tir yn haws, saif rhagfur canol a rhagfur allanol o bridd a cherrig. Mae’r porth yn y pen "
        "gorllewinol, lle mae’r ffordd ati hawddaf, ac mae muriau sych o boptu i’w dramwyfa drwy’r mur mewnol.[[cite:pygl-her,pygl-coflein]]",
        "Mesurodd Willoughby Gardner yr amddiffynfeydd deheuol yn 1905, ar hyd llinell i lawr y llethr. Yma mae’r bryn "
        "yn disgyn yn raddol rhwng dau dalp o graig, a thorrwyd y talp dwyreiniol yn ôl yn fath o fastiwn, fel y gallai "
        "taflwyr ffon dafl arno daro ystlys unrhyw un a ddringai’r llethr. Ar y brig safai’r mur mawr, 14½ troedfedd o "
        "drwch a thua 5 troedfedd o uchder o hyd, ‘ddwywaith ei uchder presennol o leiaf mae’n debyg’ cyn ei chwarelu. "
        "Islaw iddo roedd berm gwastad 20 troedfedd o led a ffos; rhagfur isel; llethr 40 troedfedd i lawr at ail ffos; "
        "ail ragfur; llethr serth 33 troedfedd at drydedd ffos; yna rhiw hir graddol tua 60 troedfedd i lawr y bryn, yn "
        "gorffen mewn pedwaredd ffos fach.[[cite:pygl-gardner]] Roedd pedair ffos a dau ragfur rhwng ymosodwr a’r mur.",
        "## Y Pigau Carreg",
        "Ar y rhiw hir honno gorwedd y cyntaf o ‘ddarnau o dir wedi’u gosod yn drwch â cherrig pigfain’ Pennant. Cloddiodd "
        "Gardner a Hughes ffos i fyny drwyddo. Ar hyd yr ymyl isaf gosodwyd y cerrig mewn llinell glos, saith ohonynt mewn "
        "lle dim ond 9½ troedfedd o hyd. Yn uwch i fyny safent ymhellach oddi wrth ei gilydd, ac mae llawer wedi syrthio "
        "neu wedi’u cymryd. Roeddent rhwng 1 droedfedd a 2 droedfedd 4 modfedd o hyd a hyd at 10 modfedd o drwch, llawer "
        "yn finiog o hyd, rhai o lechfaen wedi’i hollti o’r grib graig ar draws canol y gaer ac eraill o rut caled wedi’i "
        "dorri o graig y bastiwn wrth eu hochr.[[cite:pygl-gardner]] Yn uwch i fyny’r llethr, tybiai Gardner, efallai mai "
        "prin y dangosai’r pigau uwchben y ddaear, ‘ac felly, am eu bod yn llai hawdd eu gweld, yn fwy peryglus fyth’.[[cite:pygl-gardner]]",
        "Yna daeth y syndod. Yng ngwaelod yr ail ffos roedd dwy garreg bigfain yn codi drwy’r dywarchen. Cliriodd y "
        "cloddwyr o’u hamgylch a chael cae cudd o bigau. Roedd y garreg fwyaf yn 3 troedfedd 1 fodfedd o hyd, tua 10 "
        "modfedd wrth 8, a’i phen di-fin wedi’i suddo 1 droedfedd 3 modfedd i’r clai coch a’i lletemu â cherrig gwastad, "
        "a’i blaen unwaith yn sefyll bron 2 droedfedd uwchben y ddaear. O’i hamgylch, mewn dim ond 35 troedfedd sgwâr, "
        "cawsant ddeugain o gerrig hir pigfain eraill yn gorwedd lle syrthiasant, gyda’r llechi a’u daliai i fyny.[[cite:pygl-gardner,pygl-hughes]] "
        "Roedd llain o bigau tua 7 troedfedd o led wedi leinio gwaelod y ffos, o’r golwg nes i ymosodwr ddod dros y "
        "clawdd uwch ei ben.",
        "Darluniodd Gardner ymosodiad ar y mur deheuol. Byddai ymosodwyr a ruthrai i fyny’r llethr yn cael eu hatal gan "
        "y rhes gyntaf o bigau, ac yna’n gorfod dewis eu ffordd am 45 troedfedd neu fwy drwy’r pigau tra byddai cerrig o "
        "ffyn tafl yn bwrw arnynt o’r mur ac o’r bastiwn ar eu hystlys. Byddai’r rhai a ddôi drwodd, wrth ruthro dros y "
        "clawdd nesaf, yn syrthio i bigau cudd y ffos y tu hwnt, ‘gyda nerth eu rhuthr dros y clawdd a gwasgfa’r dyrfa y "
        "tu ôl’.[[cite:pygl-gardner]] Ychydig, barnai, a fyddai byth yn cyrraedd troed y mur.",
        "## Prin ym Mhrydain",
        "Mae’r Comisiwn Brenhinol yn disgrifio’r pigau fel creigiau lleol rhwng tua throedfedd a thair troedfedd o hyd, y "
        "rhai byrraf gan mwyaf, wedi’u gosod mewn dwy ardal y tu allan i’r rhagfur allanol ar y de a’r gorllewin, ac mae "
        "cae arall yn gwarchod y fynedfa.[[cite:pygl-coflein,pygl-her]] Mae Heneb yn galw’r amddiffynfeydd hyn yn brin "
        "ym Mhrydain.[[cite:pygl-her]] Yn 1907 cyfeiriodd William Boyd Dawkins, wrth gyflwyno’r adroddiad ar Dre’r Ceiri, "
        "at Ben y Gaer fel y lle y ‘gwneir y ffordd ati’n anodd gan chevaux-de-frise o flociau carreg’, a dywedodd na "
        "allai gael trefn o’r fath ymhlith cerrig syrthiedig Tre’r Ceiri.[[cite:pygl-dawkins]] Ym Mhen y Gaer gellir dal i "
        "weld y ffordd galed a chlyfar hon o warchod bryn ar y ddaear.",
        "## Y Gaer a’r Dyffryn Islaw",
        "Ddwy filltir i’r gogledd-ddwyrain, ar lan orllewinol Conwy, cododd y Rhufeiniaid yn ddiweddarach eu caer Kanovium "
        "yng Nghaerhun, sgwâr tua 260 troedfedd bob ochr, lle cafwyd brics â’r stamp Leg. X, darnau arian, crochenwaith ac "
        "adeilad Rhufeinig ag ystafell chwysu.[[cite:pygl-lewis,pygl-pennant,pygl-dawkins]] Mae ffordd yn dringo o Lanbedr-y-cennin at yr hen ffordd "
        "Rufeinig o Gaerhun i Aber, sy’n croesi’r mynyddoedd drwy fwlch y Ddeufaen, a enwyd o’i ddau faen hir mawr.[[cite:pygl-lewis]] "
        "Cadwodd pobl y dyffryn eu hen arferion ar y mynydd hefyd: cofnododd Samuel Lewis yn 1849 fod Llanbedr yn cynnal "
        "ffair bob mis Hydref i’r merlod mynydd bach, y merlynod, a fegid ar y bryniau hyn.[[cite:pygl-lewis]]",
        "## Y Mur a Gododd y Caeau",
        "Safai’r mur mawr yn llawer uwch unwaith. Dywedwyd wrth Hughes fod ei gerrig wedi’u cario ymaith i godi muriau "
        "caeau niferus y gymdogaeth, y rhan fwyaf ohonynt tua chanol y bedwaredd ganrif ar bymtheg pan gaewyd y tir comin, "
        "a bod y llwybr igam-ogam llydan i fyny drwy’r ffosydd deheuol wedi’i wneud, neu ei ledu, yn ffordd drol i gyrchu’r "
        "garreg.[[cite:pygl-hughes]] Ysgrifennodd Gardner fod y gaer wedi’i ‘chwarelu i godi’r milltiroedd o furiau "
        "defaid sy’n ymestyn dros y dyffryn islaw’.[[cite:pygl-gardner]] Yn gynnar yn y bedwaredd ganrif ar bymtheg "
        "codwyd corlan fawr dros ran o’r fynedfa, â chorlannau llai ychydig y tu mewn i’r mur.[[cite:pygl-her]] O’r gaer y "
        "gwnaed y muriau sy’n croesi’r llethr heddiw.",
        "## Pen y Gaer Heddiw",
        "Mae Pen y Gaer yn heneb gofrestredig.[[cite:pygl-her]] Mae llwybrau’n dringo ati o Lanbedr-y-cennin. "
        "Gellir olrhain y mur mewnol yr holl ffordd o amgylch pen y bryn, mae’r ffosydd yn dal i grymu islaw iddo ar y de "
        "a’r gorllewin, ac ar y llethrau y tu allan iddynt mae’r pigau carreg yn dal i sefyll yn y glaswellt lle gosododd "
        "y Brythoniaid hwy. Cadwch at y llwybrau a gadewch bob carreg yn ei lle.",
        "O’r copa mae’r olygfa’r un a ddisgrifiodd Pennant: Carnedd Llywelyn a’r rhostiroedd uchel y tu ôl, a holl hyd "
        "gwyrdd Dyffryn Conwy islaw. Toddai’r bobl a fu’n byw yma haearn, nyddent wlân, malent eu grawn a chladdent eu "
        "meirw ar ochr y bryn, a gwarchodasant eu cartref â muriau, ffosydd a chaeau o bigau carreg mor glyfar ag unrhyw "
        "amddiffynfa a godwyd ym Mhrydain cyn Rhufain. Aeth eu muriau’n furiau caeau’r dyffryn, ond mae’r pigau a "
        "blannwyd ganddynt yn dal ar y bryn, ac mae Pen y Gaer yn dal i sefyll yn waith iddynt.",
        "-> place-caerseion.html | Caer Seion ar Fynydd y Dref, y gaer fawr arall i’r gorllewin o’r Conwy",
        "-> place-trerceiri.html | Tre’r Ceiri, y dref gerrig ar yr Eifl",
        "-> place-segontium.html | Segontium, y gaer Rufeinig yng Nghaernarfon",
        "-> town-llanrwst.html | Llanrwst, yn Nyffryn Conwy",
        "-> person-elen-luyddog.html | Elen Luyddog, y mae’r gaer yn cario’i henw",
        "-> person-thomas-pennant.html | Thomas Pennant, a ddisgrifiodd y pigau gyntaf",
        "-> mabinogi-math.html | Math fab Mathonwy, a Chaer Dathal",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
