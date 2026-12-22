"""Garn Fadryn (Carn Fadrun, Carn Madryn), Llŷn: the great stone hillfort at the heart of the peninsula, with the hill
village in its ruins and, on its summit crag, the stone castle that Gerald of Wales saw newly built in 1188 for the sons
of Owain Gwynedd. Ten-minute hillfort page, batch 2 (15 Dec 2026), writer b. Place id "garn-fadryn", page
place-garn-fadryn.html.

Sources read 15 Dec 2026 (prefix gfd-): Coflein (RCAHMW) NPRN 95275 Carn Fadryn, which gives the full Caernarvonshire
Inventory III (1964) description no. 1650, Louise Barker's summary (2008) and Toby Driver's note on the 2023 LiDAR
(2026), read in the browser on the PC; Gerald of Wales, Itinerary through Wales II.6 (Hoare's translation, Project
Gutenberg 1148); Thomas Pennant, Tours in Wales, ed. Rhys (1883) vol. II pp. 366-7 (archive.org toursinwales02penn);
Samuel Lewis, Topographical Dictionary of Wales (1849), Llaniestyn (British History Online); J. E. Lloyd, A History
of Wales (1911) vol. II pp. 550-2, 564-5, 587-9, 612 (archive.org historyofwalesfr02lloyuoft); George Smith,
Hillforts and Hut Groups of North-West Wales, Internet Archaeology 48 (2018).
House rules (EDITORIAL.md): no feelings, no "I visited"; Britons, never Celts; miles and feet."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["gfd-coflein"] = src(
    "Coflein 95275", "Coflein 95275", "Carn Fadryn (NPRN 95275)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW): Caernarvonshire Inventory III, West "
    "(1964), pp. 69-70, no. 1650; summary by Louise Barker (2008); LiDAR note by Toby Driver (2026)",
    "Comisiwn Brenhinol Henebion Cymru (CBHC): Caernarvonshire Inventory III, West (1964), tt. 69-70, rhif 1650; "
    "crynodeb gan Louise Barker (2008); nodyn LiDAR gan Toby Driver (2026)",
    "A hill of igneous rock, the dominating feature of western Llŷn, its summit at 1,217 ft above sea level; two strong "
    "stone walls, probably two periods of pre-Roman fortification, a smaller fort of about 12 acres succeeded by a "
    "larger of about 26 acres (4.8 ha and 10.7 ha); walls of unmortared rubble about 10 ft thick, between 8 and 15 ft; "
    "a north and a south gate in each period; round huts 15 to 25 ft across, nine or ten inside and many on the slopes; "
    "a mass of small irregular huts in the ruins of the earlier rampart, like those of Tre’r Ceiri of the later Roman "
    "period; a robbed Bronze Age cist; terraced zig-zag tracks; on the summit crag a drystone wall about 8 ft wide with "
    "its parapet walk, a blocked entrance and a slab-lined well, almost certainly the ‘castle of the sons of Owain’ "
    "named as newly built in 1188, one of a group of early stone castles of Gwynedd with Castell Deudraeth, Dinas Emrys, "
    "Tomen Castell and Castell Pen-y-garn; the 2023 LiDAR shows a dense ‘hill village’ on the southern slopes.",
    "Bryn o graig igneaidd, nodwedd amlycaf gorllewin Llŷn, a’i gopa 1,217 troedfedd uwchben y môr; dau fur cerrig "
    "cryf, dau gyfnod o gaerau cyn y Rhufeiniaid mae’n debyg, caer lai o tua 12 erw a ddilynwyd gan un fwy o tua 26 erw "
    "(4.8 ha a 10.7 ha); muriau o rwbel heb forter tua 10 troedfedd o drwch, rhwng 8 a 15 troedfedd; porth i’r gogledd "
    "ac i’r de ym mhob cyfnod; cytiau crwn 15 i 25 troedfedd ar draws, naw neu ddeg y tu mewn a llawer ar y llethrau; "
    "llu o gytiau bach afreolaidd yn adfeilion y rhagfur cynharaf, fel rhai Tre’r Ceiri o ddiwedd cyfnod Rhufain; cist "
    "o’r Oes Efydd a ysbeiliwyd; llwybrau igam-ogam ar derasau; ar graig y copa mur sych tua 8 troedfedd o led a’i rodfa, "
    "mynedfa a gaewyd a ffynnon â llechi, bron yn sicr ‘castell meibion Owain’ y dywedir ei fod newydd ei godi yn 1188, "
    "un o grŵp o gestyll cerrig cynnar Gwynedd gyda Chastell Deudraeth, Dinas Emrys, Tomen Castell a Chastell "
    "Pen-y-garn; mae LiDAR 2023 yn dangos ‘pentref bryn’ trwchus ar y llethrau deheuol.",
    url="https://coflein.gov.uk/en/site/95275")

CITES["gfd-gerald"] = src(
    "Gerald, 1188", "Gerallt, 1188", "The Itinerary through Wales, book II, chapter 6",
    "Gerald of Wales, translated by Sir Richard Colt Hoare; Project Gutenberg",
    "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare; Project Gutenberg",
    "Crossing the Traeth Mawr and Traeth Bychan, where two stone castles had newly been raised: Deudraeth, belonging to "
    "the sons of Cynan, in Eifionydd, and Carn Madryn, ‘the property of the sons of Owen’, on the headland of Llŷn; that "
    "night they slept at Nefyn, on the eve of Palm Sunday, where the archdeacon found the book of Myrddin.",
    "Wrth groesi’r Traeth Mawr a’r Traeth Bychan, lle roedd dau gastell cerrig newydd eu codi: Deudraeth, eiddo meibion "
    "Cynan, yn Eifionydd, a Charn Fadryn, ‘eiddo meibion Owain’, ar benrhyn Llŷn; y noson honno cysgasant yn Nefyn, "
    "noswyl Sul y Blodau, lle cafodd yr archddiacon lyfr Myrddin.",
    url="https://www.gutenberg.org/ebooks/1148")

CITES["gfd-pennant"] = src(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. II, pp. 366-367",
    "Thomas Pennant, Tours in Wales, edited by John Rhys (Caernarvon, 1883); archive.org",
    "Thomas Pennant, Tours in Wales, golygwyd gan John Rhys (Caernarfon, 1883); archive.org",
    "A ride of about five miles inland from Nefyn to Carn Madryn, ‘a lofty rocky insulated hill, noted for having been a "
    "strong hold of the sons of Owen Gwynedd, Roderick and Malgwyn’; its bottom, sides and top filled with cells, "
    "oblong, oval or circular; the princes on the top, the people with their cattle on the sides in times of "
    "invasion; the summit walled; views over the bays of Caernarfon and Cardigan, Sarn Badrig, south Wales, Ireland and "
    "Snowdonia; Madryn at its foot, passed by bequest to Love Parry of Wern Fawr.",
    "Taith o tua phum milltir i’r tir o Nefyn i Garn Fadryn, ‘bryn creigiog uchel ar ei ben ei hun, a fu’n gadarnle i "
    "feibion Owain Gwynedd, Rhodri a Maelgwn’; ei waelod, ei ochrau a’i gopa’n llawn celloedd, hirgul, hirgrwn neu "
    "grwn; y penaethiaid ar y copa, y bobl a’u gwartheg ar yr ochrau adeg goresgyniad; mur o amgylch y copa; golygfeydd "
    "dros fae Caernarfon a bae Ceredigion, Sarn Badrig, de Cymru, Iwerddon ac Eryri; Madryn wrth ei droed, a aeth drwy "
    "ewyllys i Love Parry o’r Wern Fawr.",
    url="https://archive.org/details/toursinwales02penn")

CITES["gfd-lewis"] = src(
    "Lewis, 1849", "Lewis, 1849", "Llaniestyn (Llan-Iestyn), Caernarfonshire",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online",
    "The village of Llaniestyn lies at the foot of Carn Madryn, ‘a lofty, barren, isolated hill’, once a stronghold of "
    "Rhodri and Maelgwn, sons of Owain Gwynedd; the summit wall traceable all round and several feet high in parts, with "
    "round buildings inside and many round and square buildings near the base.",
    "Saif pentref Llaniestyn wrth droed Carn Fadryn, ‘bryn uchel, llwm, ar ei ben ei hun’, a fu’n gadarnle i Rodri a "
    "Maelgwn, meibion Owain Gwynedd; mur y copa i’w olrhain yr holl ffordd o amgylch ac yn sawl troedfedd o uchder mewn "
    "mannau, ag adeiladau crwn y tu mewn a llawer o adeiladau crwn a sgwâr ger y gwaelod.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")

CITES["gfd-lloyd-partition"] = src(
    "J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales", "A History of Wales, vol. II, pp. 550-552, 564-565",
    "J. E. Lloyd (London, 1911); archive.org", "J. E. Lloyd (Llundain, 1911); archive.org",
    "After Owain Gwynedd’s death in 1170 his sons fought: Hywel fell near Pentraeth; Dafydd imprisoned Rhodri, who "
    "escaped and won Anglesey and Eryri; by 1175 Dafydd and Rhodri divided Gwynedd with the Conwy as the boundary, the "
    "sons of Cynan holding Meirionnydd, Ardudwy and Eifionydd; Gwalchmai praised Rhodri as the ‘great rampart of his "
    "people’; in 1188 there had been no change, and Rhodri married a daughter of the Lord Rhys.",
    "Wedi marw Owain Gwynedd yn 1170 ymladdodd ei feibion: syrthiodd Hywel ger Pentraeth; carcharodd Dafydd Rodri, a "
    "ddihangodd ac ennill Môn ac Eryri; erbyn 1175 rhannodd Dafydd a Rhodri Wynedd â’r Conwy yn ffin, a meibion Cynan "
    "yn dal Meirionnydd, Ardudwy ac Eifionydd; canmolodd Gwalchmai Rodri fel ‘mur mawr ei bobl’; yn 1188 nid oedd dim "
    "wedi newid, a phriododd Rhodri ferch i’r Arglwydd Rhys.",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["gfd-lloyd-rhodri"] = src(
    "J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales", "A History of Wales, vol. II, pp. 587-589, 612",
    "J. E. Lloyd (London, 1911); archive.org", "J. E. Lloyd (Llundain, 1911); archive.org",
    "About 1190 the sons of Cynan drove Rhodri out of Anglesey; he married a daughter of Reginald, king of Man, and in "
    "1193 with Manx help won back Aberffraw, the ‘Gaelic summer’, before being driven out again; in 1194 Llywelyn ab "
    "Iorwerth beat Dafydd at the mouth of the Conwy; Rhodri died in 1195; in 1188 Llŷn was ‘of the sons of Owain’, that "
    "is, of Rhodri, and it passed to Gruffudd ap Cynan, probably in 1194 or 1195; when Gruffudd died in 1200 Llywelyn took Arfon, Anglesey and Arllechwedd.",
    "Tua 1190 gyrrodd meibion Cynan Rodri o Fôn; priododd ferch i Reginald, brenin Manaw, ac yn 1193 â help o Fanaw "
    "enillodd Aberffraw yn ôl, ‘haf y Gwyddyl’, cyn ei yrru allan eto; yn 1194 trechodd Llywelyn ab Iorwerth Ddafydd "
    "wrth aber Conwy; bu farw Rhodri yn 1195; yn 1188 roedd Llŷn yn eiddo ‘meibion Owain’, hynny yw Rhodri, ac aeth i "
    "Ruffudd ap Cynan, yn 1194 neu 1195 mae’n debyg; pan fu farw Gruffudd yn 1200 cymerodd Llywelyn Arfon, Môn ac Arllechwedd.",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["gfd-smith"] = src(
    "Smith, Internet Archaeology 48", "Smith, Internet Archaeology 48", "Hillforts and Hut Groups of North-West Wales",
    "George Smith (Gwynedd Archaeological Trust), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "George Smith (Ymddiriedolaeth Archaeolegol Gwynedd), Internet Archaeology 48 (2018), doi 10.11141/ia.48.6",
    "Garn Fadryn has produced a middle Bronze Age looped palstave and a bead of middle Iron Age date; 17 curvilinear "
    "enclosures inside the fort, which holds some 50 houses, seem to be courtyards of settlement units, with 10 more on "
    "the lower slopes just outside; its inner ‘citadel’ is identified as the probable stronghold of the sons of Owain.",
    "Cafwyd ar Garn Fadryn balstaf dolennog o ganol yr Oes Efydd a glain o ganol Oes yr Haearn; mae 17 o glostiroedd "
    "crwm y tu mewn i’r gaer, sy’n dal tua 50 o dai, yn edrych fel cowtiau unedau anheddu, a 10 arall ar y llethrau "
    "isaf ychydig y tu allan; nodir ei ‘chadarnle’ mewnol fel cadarnle tebygol meibion Owain.",
    url="https://intarch.ac.uk/journal/issue48/6/1.html")

LONG["garn-fadryn"] = dict(
    en=[
        "Garn Fadryn is the great rock in the middle of Llŷn. It rises alone from the farmland of the peninsula, above "
        "the village of Llaniestyn, to a rocky summit 1,217 feet above the sea, and from every road in western Llŷn the "
        "eye goes to it.[[cite:gfd-coflein,gfd-lewis]] On its top the Britons built two stone forts, one after the "
        "other, and filled the hill with their houses. Centuries later a hill village grew in the ruins of the older "
        "wall. And on the highest crag, in the years after the death of Owain Gwynedd, his sons raised a stone castle, "
        "which Gerald of Wales saw newly built when he passed through Llŷn in 1188.[[cite:gfd-coflein,gfd-gerald]] Few "
        "hills in Wales hold so many lives in one place.",
        "|| Where | Llaniestyn, in the middle of Llŷn, about five miles inland from Nefyn[[cite:gfd-pennant,gfd-lewis]]",
        "|| Height | 1,217 feet (371 metres) at the summit crag[[cite:gfd-coflein]]",
        "|| The forts | A first fort of about 12 acres, then a greater fort of about 26 acres, both walled in stone[[cite:gfd-coflein]]",
        "|| The huts | Round huts inside and on the slopes; a hill village of small huts in the ruins of the first wall[[cite:gfd-coflein]]",
        "|| The castle | ‘The castle of the sons of Owain’, newly built in 1188[[cite:gfd-gerald,gfd-coflein]]",
        "|| Other names | Carn Fadrun, Carn Madryn[[cite:gfd-coflein,gfd-pennant]]",
        "## The Rock at the Heart of Llŷn",
        "Garn Fadryn is a hill of hard igneous rock. Its sides climb steeply for more than 200 feet, broken by crags "
        "and long slopes of scree, so that the way up is hard though never closed. A little above 1,000 feet the slope "
        "eases, and the top of the hill is a broad, nearly level space at about 1,120 feet. Along its western side the "
        "ground rises again into a rocky ridge, and the highest point of that ridge, 1,217 feet above the sea, carries "
        "the Ordnance Survey pillar today.[[cite:gfd-coflein]] It is the natural citadel of the peninsula: a flat top "
        "big enough for a town, ringed by slopes that an enemy could climb only slowly.",
        "Thomas Pennant rode out to it in the 1770s, about five miles inland from Nefyn, and wrote down what can be seen "
        "from the summit. Caernarfon Bay lies on one side and Cardigan Bay on the other. Sarn Badrig runs out from "
        "Meirionnydd across the water. South Wales can be seen plainly, Ireland in clear weather, and in front ‘the "
        "whole tract of Snowdonia exhibits a most magnificent and stupendous barrier’.[[cite:gfd-pennant]] Whoever held "
        "Garn Fadryn could see every boat on both seas and every road across Llŷn.",
        "## The First Stone Fort",
        "The Royal Commission surveyed the hill for its Caernarvonshire Inventory, published in 1964, and its account is "
        "still the fullest ever made. It found two lines of strong stone wall on the summit, which it read as two "
        "periods of fortification before the Romans came. The first fort enclosed about 12 acres of the summit, and it "
        "was later replaced by a much larger one of about 26 acres.[[cite:gfd-coflein]] In today’s measure the two "
        "forts cover about 4.8 and 10.7 hectares.",
        "The inner wall is the older of the two. It is more ruined than the outer wall and has been robbed of much of "
        "its stone, so that on the east of the hill it can no longer be traced at all; a gap in its eastern side is a "
        "later breach. North of the summit, though, a good stretch of its outer face still stands, built of large blocks "
        "with an almost upright face.[[cite:gfd-coflein]] Each fort had one gate on the north and one on the south, "
        "where the easiest paths come up the hill.",
        "Older still is a stone grave. On the edge of the summit lies a ruined cist, about 8 feet by 4, its sides of "
        "large slabs set on edge, with loose boulders around it from a cairn that was later robbed to build the wall "
        "beside it. The Commission dated it to the Bronze Age, long before any fort.[[cite:gfd-coflein]] The people who "
        "built the first wall found a burial of their own forefathers already on the hill.",
        "## The Greater Fort",
        "The second fort took in the first and added the land to the north and south of it, for about 26 acres in all. "
        "Its wall, joined to the natural crags, still makes a complete ring round the hill. Both walls were built in the "
        "same way, of unmortared rubble with almost vertical faces of big blocks, about 10 feet thick on average and "
        "between 8 and 15 feet in places.[[cite:gfd-coflein]] Today they look like long banks of tumbled boulders, but "
        "here and there the old face shows through.",
        "This greater fort was made to be lived in and used every day. Terraced tracks climb the hill in zig-zags to its "
        "north and south gates, and they stop at the gates, so they belong to the same period as the outer wall. The "
        "southern track is especially well built and evenly graded, a road for people and cattle, not a goat path.[[cite:gfd-coflein]] "
        "Pennant was told that in times of invasion the people of the country came up with their cattle to the sides of "
        "the hill, while the princes lived on the top.[[cite:gfd-pennant]] The tracks show how they came.",
        "## The Houses of the Hill",
        "The Britons of Garn Fadryn lived in round stone houses. Nine or ten can still be picked out inside the greater "
        "fort, from 15 to 25 feet across, with walls 3 to 4 feet thick, faced with laid stone or sometimes with slabs "
        "set upright. One has been divided by a cross-wall, like houses at Tre’r Ceiri. Far more stand outside the "
        "walls, on every side of the hill but the east, and most of all on the north and north-west, where they are cut "
        "into the steep slope as level platforms from 10 to 25 feet across. These are very well preserved.[[cite:gfd-coflein]]",
        "By comparing the hill with Garn Boduan above Nefyn, where the round huts belong with the ramparts, the "
        "Commission judged that the round houses of Garn Fadryn are the homes of the people who built the two forts.[[cite:gfd-coflein]] "
        "So the hill was not only a refuge. It was a town, with houses inside the walls and more on the terraces below, "
        "looking out over the fields of Llŷn.",
        "New eyes have shown more. Aerial photographs and the LiDAR survey of 2023, which sees the shape of the ground "
        "through grass and heather, have found dense clusters of round, square and irregular buildings on the southern "
        "slopes, where the zig-zag track climbs to the fort, and more on the south-western slopes. Toby Driver of the "
        "Royal Commission calls them ‘essentially a hill village’, shown only in outline on the 1964 plan.[[cite:gfd-coflein]] "
        "The town on Garn Fadryn was bigger than anyone had drawn.",
        "George Smith of the Gwynedd Archaeological Trust counts some fifty houses inside the fort, with seventeen "
        "walled yards among them, courtyards that belonged to groups of houses, and ten more enclosures on the lower "
        "slopes just outside. Two chance finds speak for the long life of the hill: a looped bronze palstave, an axe of "
        "the middle Bronze Age, and a bead of the middle Iron Age.[[cite:gfd-smith]]",
        "## The Village in the Ruins",
        "The most striking remains inside the fort are not the round houses at all. Across the ruins of the first wall "
        "lies a mass of small huts, irregular or roughly square, built into the scree and the fallen stone, with little "
        "yards and garden plots walled with piled stones beside them.[[cite:gfd-coflein]] They were built after the inner "
        "wall had fallen, from its own stones.",
        "The Commission matched them with the huts of Tre’r Ceiri on Yr Eifl, which are probably of the later half of "
        "the Roman period, and with the walled plots outside the main rampart there.[[cite:gfd-coflein]] On Garn Fadryn "
        "the same kind of village sits inside the fort instead. The north gate of the second fort was given a new stone "
        "lining on each side of its passage after its wall had fallen into ruin, and the Commission thought this most "
        "likely the work of the people of these huts. Small huts also stand on the slopes, on the north inside an "
        "irregular loop of wall joined to the main rampart, and on the south-east behind a slighter wall with two simple "
        "gates.[[cite:gfd-coflein]]",
        "Louise Barker of the Royal Commission summed it up in 2008: the buildings inside the fort and those scattered "
        "thickly over the slopes below ‘may well represent activity here from the Iron Age through to the Roman period "
        "and possibly later’.[[cite:gfd-coflein]] In the Roman centuries, when the legions held Segontium at Caernarfon, "
        "the people of Llŷn went on living on their mountain.",
        "## Who Built the Castle on Garn Fadryn?",
        "On the highest crag of the western ridge stands the last fortress on the hill. A wall of drystone was built "
        "round the summit rock to make a small castle, using the narrow rock platform as a ready-made mound. The "
        "approach is hard on every side but the north-east, where the lowest courses of a wall remain. On the lower "
        "ground to the south the work is better kept: the wall is about 8 feet wide and still about 3 feet high on the "
        "outside, and the walk along its top, where the defenders stood, survives for most of its length. The stones are "
        "smaller than those of the old ramparts, with chips packed between the larger blocks.[[cite:gfd-coflein]]",
        "Its entrance was a plain gap about 6 feet wide near the north end of the east wall, and at some time long ago it "
        "was deliberately blocked. Inside the wall the only other feature is a well, a pit about 2 feet square and 18 "
        "inches deep, lined with slabs.[[cite:gfd-coflein]] There is no mortar, and the work looks like no other "
        "medieval building known, but the Commission had ‘little doubt’ who built it. This is the castle that Gerald of "
        "Wales named.[[cite:gfd-coflein]]",
        "## Gerald of Wales Passes By, 1188",
        "In the spring of 1188 Baldwin, archbishop of Canterbury, travelled round Wales to preach the Third Crusade, and "
        "Gerald of Wales went with him and wrote the journey down. Coming north from Meirionnydd they crossed the sands "
        "of Traeth Mawr and Traeth Bychan, ‘where two stone castles have newly been erected’. One was Deudraeth in "
        "Eifionydd, which belonged to the sons of Cynan. The other was Carn Madryn, ‘the property of the sons of Owen’, "
        "on the headland of Llŷn.[[cite:gfd-gerald]]",
        "That night the travellers slept at Nefyn, on the eve of Palm Sunday, and there, Gerald says, the archdeacon "
        "found the book of Myrddin after long searching. The next day the archbishop preached, many took the cross, and "
        "the company went on towards Bangor.[[cite:gfd-gerald]] It is one line in Gerald’s book, but it is recorded, and "
        "it gives Garn Fadryn a firm date: its castle was new in 1188.",
        "## The Sons of Owain Gwynedd",
        "Owain Gwynedd, the great king of Gwynedd, died in 1170, and his sons at once fought for his land. Hywel, the "
        "warrior-poet, fell in battle near Pentraeth in Anglesey before the year was out, overcome by Owain’s widow "
        "Christina and her sons Dafydd and Rhodri. Dafydd then imprisoned his brother Rhodri, but Rhodri escaped and won "
        "over the men of Anglesey and Eryri, and drove Dafydd back east of the Conwy.[[cite:gfd-lloyd-partition]]",
        "By about 1175 the two brothers had divided Gwynedd between them, with the river Conwy as the boundary: Dafydd "
        "in the east, Rhodri in the west, and their nephews the sons of Cynan in Meirionnydd, Ardudwy and Eifionydd. The "
        "poet Gwalchmai, who had served Owain, came to praise Rhodri as the ‘great rampart of his people’.[[cite:gfd-lloyd-partition]] "
        "In 1188, J. E. Lloyd showed, the division still stood, and Llŷn belonged to Rhodri: when Gerald wrote that "
        "Carn Madryn was the property of the sons of Owain, he meant Rhodri’s land.[[cite:gfd-lloyd-partition,gfd-lloyd-rhodri]]",
        "Welsh tradition on the hill names two brothers. Pennant wrote that Carn Madryn was ‘noted for having been a "
        "strong hold of the sons of Owen Gwynedd, Roderick and Malgwyn, to whom this part of the country belonged’, and "
        "Samuel Lewis repeated it in 1849.[[cite:gfd-pennant,gfd-lewis]] Maelgwn ab Owain was a son of Owain by "
        "Gwladus, daughter of Llywarch ap Trahaearn, and he too claimed a share of Gwynedd.[[cite:gfd-lloyd-partition]] "
        "The record of 1188 and the tradition of the hill agree on the family: the castle was built by the sons of Owain "
        "Gwynedd, and Rhodri was lord of Llŷn.",
        "## A Family of Stone Castles",
        "Garn Fadryn was not alone. The Royal Commission places it in a small cluster of early stone castles built in "
        "Gwynedd at the end of the twelfth century: Castell Deudraeth (Castell Aber Iâ), Dinas Emrys, Tomen Castell and "
        "Castell Pen-y-garn. These, it says, ‘were not placed to withstand alien invasion, but were rather an expression "
        "of a Prince’s power and lordship’ in the unsettled years after 1170, when the land was divided between Owain’s "
        "sons.[[cite:gfd-coflein]]",
        "That is what the castle on Garn Fadryn says from the ground. It sits inside the ancient fort, on the highest "
        "rock in the middle of Llŷn, where it could be seen from every farm in the cantref. A prince of Gwynedd who built "
        "his stronghold there was taking up the seat of the old kings of the hill, and showing every household in Llŷn "
        "whose land it was.",
        "## Rhodri’s Last Years",
        "Rhodri held western Gwynedd for some fifteen years. He married a daughter of the Lord Rhys of Deheubarth and "
        "looked to him for support.[[cite:gfd-lloyd-partition]] About 1190 the sons of Cynan drove him out of Anglesey. "
        "He married again, a daughter of Reginald, king of Man, and in 1193, with Manx men beside him, he won back "
        "Aberffraw, in the season the chroniclers called ‘the Gaelic summer’. Before the year was out the sons of Cynan "
        "had driven him out once more.[[cite:gfd-lloyd-rhodri]]",
        "In 1194 his young nephew Llywelyn ab Iorwerth, the future Llywelyn the Great, beat Dafydd in battle at the "
        "mouth of the Conwy, and Rhodri died in 1195. Llŷn passed to Gruffudd ap Cynan, probably in 1194 or 1195, and when "
        "Gruffudd died in 1200 Llywelyn took Arfon, Anglesey and Arllechwedd.[[cite:gfd-lloyd-rhodri]] Within a generation the whole of Gwynedd was "
        "united again under one prince, and small castles like the one on Garn Fadryn had done their work.",
        "## The Hill in Later Times",
        "On the slopes of the hill a few buildings stand apart from the rest: a long building beside the footpath, and "
        "two others more regular in plan than the mass of small huts. The Commission could not say from the surface "
        "whether they belong with the twelfth-century castle or are the remains of later hafodau, the summer dwellings "
        "of farmers who brought their herds up the mountain.[[cite:gfd-coflein]] The hill went on being used by the "
        "people of Llŷn long after the last prince left it.",
        "At its foot lies Madryn, which gave the hill one of its names. Pennant knew it as the old seat of a family "
        "called Madryn; it was sold, passed by will to a nephew and then to a sister, and was left to William Lewis of "
        "Llysdulas in Anglesey, whose eldest niece brought it in marriage to Love Parry of Wern Fawr.[[cite:gfd-pennant]] "
        "So the hill and the house below it have shared a name for centuries.",
        "## What the Evidence Shows",
        "The evidence for Garn Fadryn comes in three kinds. The ground itself, as recorded by the Royal Commission, shows "
        "two stone forts of the Iron Age, one replacing the other, with round houses inside and on the slopes; a hill "
        "village of small huts of the Roman period in the ruins of the first wall; and a drystone castle on the summit "
        "crag.[[cite:gfd-coflein]] The record of Gerald of Wales, written down within a few years of 1188, names the "
        "castle and its owners.[[cite:gfd-gerald]] And the history of Gwynedd, as J. E. Lloyd set it out, shows who those "
        "owners were.[[cite:gfd-lloyd-partition,gfd-lloyd-rhodri]] The spade has never yet been put into the hill, so the "
        "exact dates of the forts wait for a dig, but the order of the story is clear.",
        "## Garn Fadryn Today",
        "Garn Fadryn is open hill, and paths climb to its summit from the hamlet of Garnfadryn on its south side, up the "
        "line of the old zig-zag road. The two walls, the round houses, the huts in the ruins and the castle wall on the "
        "crag can all be seen from the paths, so keep to them and leave the stones where they lie.",
        "From the top, all of Llŷn is laid out below: Nefyn and Garn Boduan to the north, Bardsey to the west, the long "
        "line of Cardigan Bay to the south, and Eryri along the eastern sky. The Britons built their town here because "
        "nothing in Llŷn could move without being seen from it, and the sons of Owain Gwynedd built their castle on the "
        "same crag for the same reason. For more than two thousand years the people of the peninsula looked up to this "
        "rock, and the princes of Gwynedd made it the sign of their rule. Garn Fadryn still stands over Llŷn, and its "
        "walls still carry the story of both.",
        "-> place-garn-boduan.html | Garn Boduan, the stone fort above Nefyn",
        "-> place-tombs-and-stones-of-west-llyn.html | The tombs and standing stones of west Llŷn",
        "-> place-trerceiri.html | Tre’r Ceiri, the town of the fortresses on Yr Eifl",
        "-> place-castell-deudraeth.html | Castell Deudraeth, the castle of the sons of Cynan",
        "-> place-cantref-llyn.html | The cantref of Llŷn",
        "-> person-owain-gwynedd.html | Owain Gwynedd, king of Gwynedd",
        "-> person-gerallt-gymro.html | Gerald of Wales, who saw the castle new in 1188",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, who reunited Gwynedd",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Garn Fadryn yw’r graig fawr yng nghanol Llŷn. Mae’n codi ar ei phen ei hun o dir fferm y penrhyn, uwchben "
        "pentref Llaniestyn, at gopa creigiog 1,217 troedfedd uwchben y môr, ac o bob ffordd yng ngorllewin Llŷn mae’r "
        "llygad yn mynd ati.[[cite:gfd-coflein,gfd-lewis]] Ar ei phen cododd y Brythoniaid ddwy gaer gerrig, y naill ar "
        "ôl y llall, a llenwi’r bryn â’u tai. Ganrifoedd yn ddiweddarach tyfodd pentref bryn yn adfeilion y mur hŷn. Ac "
        "ar y graig uchaf, yn y blynyddoedd wedi marw Owain Gwynedd, cododd ei feibion gastell cerrig, a welodd Gerallt "
        "Gymro newydd ei godi pan aeth drwy Lŷn yn 1188.[[cite:gfd-coflein,gfd-gerald]] Ychydig o fryniau yng Nghymru "
        "sy’n dal cymaint o fywydau mewn un lle.",
        "|| Ble | Llaniestyn, yng nghanol Llŷn, tua phum milltir i’r tir o Nefyn[[cite:gfd-pennant,gfd-lewis]]",
        "|| Uchder | 1,217 troedfedd (371 metr) ar graig y copa[[cite:gfd-coflein]]",
        "|| Y caerau | Caer gyntaf o tua 12 erw, yna caer fwy o tua 26 erw, y ddwy â muriau cerrig[[cite:gfd-coflein]]",
        "|| Y cytiau | Cytiau crwn y tu mewn ac ar y llethrau; pentref bryn o gytiau bach yn adfeilion y mur cyntaf[[cite:gfd-coflein]]",
        "|| Y castell | ‘Castell meibion Owain’, newydd ei godi yn 1188[[cite:gfd-gerald,gfd-coflein]]",
        "|| Enwau eraill | Carn Fadrun, Carn Madryn[[cite:gfd-coflein,gfd-pennant]]",
        "## Y Graig yng Nghalon Llŷn",
        "Bryn o graig igneaidd galed yw Garn Fadryn. Mae ei hochrau’n dringo’n serth am dros 200 troedfedd, wedi’u torri "
        "gan glogwyni a llethrau hir o farian, fel bod y ffordd i fyny’n galed er nad yw byth ar gau. Ychydig uwchben "
        "1,000 troedfedd mae’r llethr yn llacio, ac mae pen y bryn yn llecyn eang, bron yn wastad, tua 1,120 troedfedd. Ar "
        "hyd ei ochr orllewinol mae’r tir yn codi eto’n grib greigiog, ac ar bwynt uchaf y grib honno, 1,217 troedfedd "
        "uwchben y môr, saif piler yr Arolwg Ordnans heddiw.[[cite:gfd-coflein]] Dyma gadarnle naturiol y penrhyn: pen "
        "gwastad digon mawr i dref, a llethrau o’i amgylch na allai gelyn eu dringo ond yn araf.",
        "Marchogodd Thomas Pennant ati yn y 1770au, tua phum milltir i’r tir o Nefyn, ac ysgrifennu’r hyn sydd i’w weld "
        "o’r copa. Mae bae Caernarfon ar un ochr a bae Ceredigion ar y llall. Mae Sarn Badrig yn rhedeg allan o "
        "Feirionnydd ar draws y dŵr. Gellir gweld de Cymru’n eglur, Iwerddon pan fo’n glir, ac o’r blaen ‘mae holl dir "
        "Eryri’n dangos mur rhyfeddol ac aruthrol’.[[cite:gfd-pennant]] Gallai pwy bynnag a ddaliai Garn Fadryn weld pob "
        "cwch ar y ddau fôr a phob ffordd ar draws Llŷn.",
        "## Y Gaer Gerrig Gyntaf",
        "Arolygodd y Comisiwn Brenhinol y bryn ar gyfer ei Caernarvonshire Inventory, a gyhoeddwyd yn 1964, a’i adroddiad "
        "yw’r llawnaf a wnaed erioed. Cafodd ddwy linell o fur cerrig cryf ar y copa, a’u darllen fel dau gyfnod o gaerau "
        "cyn i’r Rhufeiniaid ddod. Amgaeai’r gaer gyntaf tua 12 erw o’r copa, a daeth un lawer mwy o tua 26 erw yn ei "
        "lle yn ddiweddarach.[[cite:gfd-coflein]] Ym mesur heddiw mae’r ddwy gaer yn cwmpasu tua 4.8 a 10.7 hectar.",
        "Y mur mewnol yw’r hynaf o’r ddau. Mae’n fwy adfeiliedig na’r mur allanol ac mae llawer o’i gerrig wedi’u dwyn, "
        "fel na ellir ei olrhain o gwbl ar ochr ddwyreiniol y bryn; bwlch diweddarach yw’r bwlch yn ei ochr "
        "ddwyreiniol. I’r gogledd o’r copa, serch hynny, mae darn da o’i wyneb allanol yn dal i sefyll, wedi’i godi o "
        "flociau mawr ag wyneb bron yn unionsyth.[[cite:gfd-coflein]] Roedd gan bob caer un porth ar y gogledd ac un ar y "
        "de, lle daw’r llwybrau hawddaf i fyny’r bryn.",
        "Hŷn eto yw bedd carreg. Ar ymyl y copa gorwedd cist adfeiliedig, tua 8 troedfedd wrth 4, a’i hochrau o lechi "
        "mawr ar eu hochr, â chlogfeini rhydd o’i hamgylch o garnedd a ysbeiliwyd yn ddiweddarach i godi’r mur wrth ei "
        "hochr. Dyddiodd y Comisiwn hi i’r Oes Efydd, ymhell cyn unrhyw gaer.[[cite:gfd-coflein]] Cafodd y bobl a gododd "
        "y mur cyntaf gladdedigaeth eu cyndeidiau eu hunain eisoes ar y bryn.",
        "## Y Gaer Fwy",
        "Cymerodd yr ail gaer y gyntaf i mewn ac ychwanegu’r tir i’r gogledd ac i’r de ohoni, tua 26 erw i gyd. Mae ei "
        "mur, wedi’i gysylltu â’r clogwyni naturiol, yn dal i wneud cylch cyflawn o amgylch y bryn. Codwyd y ddau fur yn "
        "yr un modd, o rwbel heb forter ag wynebau bron yn unionsyth o flociau mawr, tua 10 troedfedd o drwch ar "
        "gyfartaledd a rhwng 8 a 15 troedfedd mewn mannau.[[cite:gfd-coflein]] Heddiw maen nhw’n edrych fel cloddiau hir "
        "o glogfeini wedi cwympo, ond yma ac acw mae’r hen wyneb i’w weld.",
        "Gwnaed y gaer fwy hon i fyw ynddi a’i defnyddio bob dydd. Mae llwybrau ar derasau’n dringo’r bryn yn igam-ogam "
        "at ei phyrth gogleddol a deheuol, ac maen nhw’n stopio wrth y pyrth, felly perthynant i’r un cyfnod â’r mur "
        "allanol. Mae’r llwybr deheuol wedi’i godi’n arbennig o dda a’i raddio’n wastad, ffordd i bobl a gwartheg, nid "
        "llwybr gafr.[[cite:gfd-coflein]] Dywedwyd wrth Pennant y deuai pobl y wlad i fyny â’u gwartheg i ochrau’r bryn "
        "adeg goresgyniad, tra bod y penaethiaid yn byw ar y copa.[[cite:gfd-pennant]] Mae’r llwybrau’n dangos sut y "
        "daethant.",
        "## Tai’r Bryn",
        "Roedd Brythoniaid Garn Fadryn yn byw mewn tai cerrig crwn. Gellir dal i weld naw neu ddeg y tu mewn i’r gaer "
        "fwy, rhwng 15 a 25 troedfedd ar draws, â muriau 3 i 4 troedfedd o drwch, a’u hwyneb o gerrig wedi’u gosod neu "
        "weithiau o lechi ar eu sefyll. Mae un wedi’i rannu gan groesfur, fel tai yn Nhre’r Ceiri. Mae llawer mwy y tu "
        "allan i’r muriau, ar bob ochr i’r bryn ond y dwyrain, a mwyaf oll ar y gogledd a’r gogledd-orllewin, lle maen "
        "nhw wedi’u torri i’r llethr serth yn llwyfannau gwastad rhwng 10 a 25 troedfedd ar draws. Mae’r rhain wedi’u "
        "cadw’n dda iawn.[[cite:gfd-coflein]]",
        "Drwy gymharu’r bryn â Garn Boduan uwchben Nefyn, lle mae’r cytiau crwn yn perthyn i’r rhagfuriau, barnodd y "
        "Comisiwn mai tai crwn Garn Fadryn yw cartrefi’r bobl a gododd y ddwy gaer.[[cite:gfd-coflein]] Felly nid lloches "
        "yn unig oedd y bryn. Tref oedd hi, â thai y tu mewn i’r muriau a rhagor ar y terasau islaw, yn edrych allan dros "
        "gaeau Llŷn.",
        "Mae llygaid newydd wedi dangos mwy. Mae lluniau o’r awyr ac arolwg LiDAR 2023, sy’n gweld siâp y tir drwy’r "
        "glaswellt a’r grug, wedi cael clystyrau trwchus o adeiladau crwn, sgwâr ac afreolaidd ar y llethrau deheuol, "
        "lle mae’r llwybr igam-ogam yn dringo at y gaer, a rhagor ar y llethrau de-orllewinol. Mae Toby Driver o’r "
        "Comisiwn Brenhinol yn eu galw ‘yn ei hanfod yn bentref bryn’, na ddangosir ond ei amlinell ar gynllun 1964.[[cite:gfd-coflein]] "
        "Roedd y dref ar Garn Fadryn yn fwy nag a luniodd neb.",
        "Mae George Smith o Ymddiriedolaeth Archaeolegol Gwynedd yn cyfrif tua hanner cant o dai y tu mewn i’r gaer, ag "
        "17 o iardiau caeedig yn eu plith, cowtiau a berthynai i grwpiau o dai, a deg clostir arall ar y "
        "llethrau isaf ychydig y tu allan. Mae dau ddarganfyddiad damweiniol yn tystio i oes hir y bryn: palstaf efydd "
        "dolennog, bwyell o ganol yr Oes Efydd, a glain o ganol Oes yr Haearn.[[cite:gfd-smith]]",
        "## Y Pentref yn yr Adfeilion",
        "Nid y tai crwn yw’r olion mwyaf trawiadol y tu mewn i’r gaer o gwbl. Ar draws adfeilion y mur cyntaf gorwedd "
        "llu o gytiau bach, afreolaidd neu’n fras sgwâr, wedi’u codi i’r marian a’r cerrig a gwympodd, ag iardiau bach a "
        "lleiniau gardd wedi’u hamgáu â cherrig pentyrrog wrth eu hochr.[[cite:gfd-coflein]] Fe’u codwyd wedi i’r mur "
        "mewnol gwympo, o’i gerrig ei hun.",
        "Cyplysodd y Comisiwn hwy â chytiau Tre’r Ceiri ar yr Eifl, sydd fwy na thebyg o ail hanner cyfnod Rhufain, ac â’r "
        "lleiniau caeedig y tu allan i’r prif ragfur yno.[[cite:gfd-coflein]] Ar Garn Fadryn mae’r un math o bentref y "
        "tu mewn i’r gaer yn hytrach. Rhoddwyd leinin carreg newydd i borth gogleddol yr ail gaer ar bob ochr i’w "
        "dramwyfa wedi i’w mur fynd yn adfail, a thybiodd y Comisiwn mai gwaith pobl y cytiau hyn oedd hynny fwy na "
        "thebyg. Saif cytiau bach ar y llethrau hefyd, ar y gogledd y tu mewn i ddolen afreolaidd o fur wedi’i chysylltu "
        "â’r prif ragfur, ac ar y de-ddwyrain y tu ôl i fur ysgafnach â dau borth syml.[[cite:gfd-coflein]]",
        "Crynhodd Louise Barker o’r Comisiwn Brenhinol y cyfan yn 2008: gall yr adeiladau y tu mewn i’r gaer a’r rhai a "
        "wasgarwyd yn drwch dros y llethrau islaw ‘gynrychioli gweithgarwch yma o Oes yr Haearn hyd gyfnod y Rhufeiniaid "
        "ac efallai’n ddiweddarach’.[[cite:gfd-coflein]] Yn y canrifoedd Rhufeinig, pan ddaliai’r llengoedd Segontium "
        "yng Nghaernarfon, daliodd pobl Llŷn i fyw ar eu mynydd.",
        "## Pwy a Gododd y Castell ar Garn Fadryn?",
        "Ar graig uchaf y grib orllewinol saif caer olaf y bryn. Codwyd mur sych o amgylch craig y copa i wneud castell "
        "bach, gan ddefnyddio’r llwyfan cul o graig fel tomen barod. Mae’r ffordd ato’n galed ar bob ochr ond y "
        "gogledd-ddwyrain, lle mae cyrsiau isaf mur yn aros. Ar y tir is i’r de mae’r gwaith wedi’i gadw’n well: mae’r mur "
        "tua 8 troedfedd o led a thua 3 troedfedd o uchder ar y tu allan o hyd, ac mae’r rhodfa ar hyd ei ben, lle "
        "safai’r amddiffynwyr, yn aros am y rhan fwyaf o’i hyd. Mae’r cerrig yn llai na rhai’r hen ragfuriau, â "
        "naddion wedi’u pacio rhwng y blociau mwy.[[cite:gfd-coflein]]",
        "Bwlch plaen tua 6 troedfedd o led ger pen gogleddol y mur dwyreiniol oedd ei fynedfa, ac amser maith yn ôl fe’i "
        "caewyd yn fwriadol. Y tu mewn i’r mur yr unig nodwedd arall yw ffynnon, pwll tua 2 droedfedd sgwâr a 18 modfedd "
        "o ddyfnder, â llechi o’i amgylch.[[cite:gfd-coflein]] Nid oes morter, ac nid yw’r gwaith yn debyg i unrhyw "
        "adeilad canoloesol arall y gwyddys amdano, ond roedd gan y Comisiwn ‘fawr o amheuaeth’ pwy a’i cododd. Dyma’r "
        "castell a enwodd Gerallt Gymro.[[cite:gfd-coflein]]",
        "## Gerallt Gymro’n Mynd Heibio, 1188",
        "Yng ngwanwyn 1188 teithiodd Baldwin, archesgob Caergaint, o amgylch Cymru i bregethu’r Drydedd Groesgad, ac aeth "
        "Gerallt Gymro gydag ef ac ysgrifennu hanes y daith. Gan ddod i’r gogledd o Feirionnydd croesasant draethau’r "
        "Traeth Mawr a’r Traeth Bychan, ‘lle codwyd dau gastell cerrig o’r newydd’. Un oedd Deudraeth yn Eifionydd, eiddo "
        "meibion Cynan. Y llall oedd Carn Fadryn, ‘eiddo meibion Owain’, ar benrhyn Llŷn.[[cite:gfd-gerald]]",
        "Y noson honno cysgodd y teithwyr yn Nefyn, noswyl Sul y Blodau, ac yno, medd Gerallt, cafodd yr archddiacon "
        "lyfr Myrddin wedi chwilio hir. Drannoeth pregethodd yr archesgob, cymerodd llawer y groes, ac aeth y cwmni "
        "ymlaen tua Bangor.[[cite:gfd-gerald]] Un llinell yw hi yn llyfr Gerallt, ond mae wedi’i chofnodi, ac mae’n rhoi "
        "dyddiad cadarn i Garn Fadryn: roedd ei chastell yn newydd yn 1188.",
        "## Meibion Owain Gwynedd",
        "Bu farw Owain Gwynedd, brenin mawr Gwynedd, yn 1170, ac ymladdodd ei feibion ar unwaith am ei dir. Syrthiodd "
        "Hywel, y bardd-ryfelwr, mewn brwydr ger Pentraeth ym Môn cyn diwedd y flwyddyn, wedi’i drechu gan Gristin, "
        "gweddw Owain, a’i meibion Dafydd a Rhodri. Yna carcharodd Dafydd ei frawd Rhodri, ond dihangodd Rhodri ac ennill "
        "gwŷr Môn ac Eryri, a gyrru Dafydd yn ôl i’r dwyrain o’r Conwy.[[cite:gfd-lloyd-partition]]",
        "Erbyn tua 1175 roedd y ddau frawd wedi rhannu Gwynedd rhyngddynt, ag afon Conwy yn ffin: Dafydd yn y dwyrain, "
        "Rhodri yn y gorllewin, a’u neiaint meibion Cynan ym Meirionnydd, Ardudwy ac Eifionydd. Daeth y bardd Gwalchmai, "
        "a fu’n gwasanaethu Owain, i foli Rhodri fel ‘mur mawr ei bobl’.[[cite:gfd-lloyd-partition]] Yn 1188, dangosodd "
        "J. E. Lloyd, roedd y rhaniad yn dal, ac roedd Llŷn yn eiddo i Rodri: pan ysgrifennodd Gerallt fod Carn Fadryn "
        "yn eiddo meibion Owain, tir Rhodri a olygai.[[cite:gfd-lloyd-partition,gfd-lloyd-rhodri]]",
        "Mae traddodiad Cymreig y bryn yn enwi dau frawd. Ysgrifennodd Pennant fod Carn Fadryn ‘yn adnabyddus fel "
        "cadarnle meibion Owain Gwynedd, Rhodri a Maelgwn, a oedd yn berchen ar y rhan hon o’r wlad’, ac ailadroddodd "
        "Samuel Lewis hynny yn 1849.[[cite:gfd-pennant,gfd-lewis]] Mab i Owain o Wladus, merch Llywarch ap Trahaearn, oedd "
        "Maelgwn ab Owain, a hawliodd yntau gyfran o Wynedd.[[cite:gfd-lloyd-partition]] Mae cofnod 1188 a thraddodiad y "
        "bryn yn cytuno ar y teulu: codwyd y castell gan feibion Owain Gwynedd, ac arglwydd Llŷn oedd Rhodri.",
        "## Teulu o Gestyll Cerrig",
        "Nid oedd Garn Fadryn ar ei phen ei hun. Mae’r Comisiwn Brenhinol yn ei gosod mewn clwstwr bach o gestyll cerrig "
        "cynnar a godwyd yng Ngwynedd ar ddiwedd y ddeuddegfed ganrif: Castell Deudraeth (Castell Aber Iâ), Dinas Emrys, "
        "Tomen Castell a Chastell Pen-y-garn. Nid oedd y rhain, meddai, ‘wedi’u gosod i wrthsefyll goresgyniad estron, "
        "ond yn hytrach yn fynegiant o rym ac arglwyddiaeth Tywysog’ yn y blynyddoedd ansefydlog wedi 1170, pan rannwyd y "
        "tir rhwng meibion Owain.[[cite:gfd-coflein]]",
        "Dyna a ddywed y castell ar Garn Fadryn o’r ddaear. Saif y tu mewn i’r gaer hynafol, ar y graig uchaf yng "
        "nghanol Llŷn, lle gellid ei weld o bob fferm yn y cantref. Roedd tywysog o Wynedd a gododd ei gadarnle yno’n "
        "cymryd sedd hen frenhinoedd y bryn, ac yn dangos i bob aelwyd yn Llŷn eiddo pwy oedd y tir.",
        "## Blynyddoedd Olaf Rhodri",
        "Daliodd Rhodri orllewin Gwynedd am ryw bymtheng mlynedd. Priododd ferch i’r Arglwydd Rhys o Ddeheubarth gan "
        "edrych ato am gefnogaeth.[[cite:gfd-lloyd-partition]] Tua 1190 gyrrodd meibion Cynan ef o Fôn. Priododd eto, "
        "ferch i Reginald, brenin Manaw, ac yn 1193, â gwŷr Manaw wrth ei ochr, enillodd Aberffraw yn ôl, yn y tymor a "
        "alwodd y croniclwyr yn ‘haf y Gwyddyl’. Cyn diwedd y flwyddyn roedd meibion Cynan wedi’i yrru allan unwaith "
        "eto.[[cite:gfd-lloyd-rhodri]]",
        "Yn 1194 trechodd ei nai ifanc Llywelyn ab Iorwerth, Llywelyn Fawr i ddod, Ddafydd mewn brwydr wrth aber Conwy, "
        "a bu farw Rhodri yn 1195. Aeth Llŷn i Ruffudd ap Cynan, yn 1194 neu 1195 mae’n debyg, a phan "
        "fu farw Gruffudd yn 1200 cymerodd Llywelyn Arfon, Môn ac Arllechwedd.[[cite:gfd-lloyd-rhodri]] O fewn cenhedlaeth roedd Gwynedd gyfan wedi’i huno eto dan un "
        "tywysog, ac roedd cestyll bach fel yr un ar Garn Fadryn wedi gwneud eu gwaith.",
        "## Y Bryn yn y Cyfnod Diweddarach",
        "Ar lethrau’r bryn saif ambell adeilad ar wahân i’r gweddill: adeilad hir wrth ymyl y llwybr, a dau arall mwy "
        "rheolaidd eu cynllun na’r llu o gytiau bach. Ni allai’r Comisiwn ddweud o’r wyneb a ydynt yn perthyn i’r castell "
        "o’r ddeuddegfed ganrif ynteu’n olion hafodau diweddarach, anheddau haf ffermwyr a ddôi â’u gyrroedd i fyny’r "
        "mynydd.[[cite:gfd-coflein]] Daliodd pobl Llŷn i ddefnyddio’r bryn ymhell wedi i’r tywysog olaf ei adael.",
        "Wrth ei droed gorwedd Madryn, a roddodd un o’i enwau i’r bryn. Roedd Pennant yn ei adnabod fel hen gartref "
        "teulu o’r enw Madryn; fe’i gwerthwyd, aeth drwy ewyllys i nai ac yna i chwaer, a’i adael i William Lewis o "
        "Lysdulas ym Môn, y daeth ei nith hynaf ag ef yn waddol priodas i Love Parry o’r Wern Fawr.[[cite:gfd-pennant]] "
        "Felly mae’r bryn a’r tŷ islaw wedi rhannu enw ers canrifoedd.",
        "## Yr Hyn a Ddengys y Dystiolaeth",
        "Daw’r dystiolaeth am Garn Fadryn mewn tri math. Mae’r ddaear ei hun, fel y’i cofnodwyd gan y Comisiwn Brenhinol, "
        "yn dangos dwy gaer gerrig o Oes yr Haearn, y naill yn dilyn y llall, â thai crwn y tu mewn ac ar y llethrau; "
        "pentref bryn o gytiau bach o gyfnod Rhufain yn adfeilion y mur cyntaf; a chastell sych ar graig y copa.[[cite:gfd-coflein]] "
        "Mae cofnod Gerallt Gymro, a ysgrifennwyd o fewn ychydig flynyddoedd i 1188, yn enwi’r castell a’i berchnogion.[[cite:gfd-gerald]] "
        "Ac mae hanes Gwynedd, fel y’i gosododd J. E. Lloyd, yn dangos pwy oedd y perchnogion hynny.[[cite:gfd-lloyd-partition,gfd-lloyd-rhodri]] "
        "Nid aeth y rhaw i’r bryn erioed eto, felly mae union ddyddiadau’r caerau’n aros am gloddio, ond mae trefn y "
        "stori’n eglur.",
        "## Garn Fadryn Heddiw",
        "Bryn agored yw Garn Fadryn, ac mae llwybrau’n dringo i’w chopa o bentref bach Garnfadryn ar ei hochr ddeheuol, "
        "ar hyd llinell yr hen ffordd igam-ogam. Gellir gweld y ddau fur, y tai crwn, y cytiau yn yr adfeilion a mur y "
        "castell ar y graig o’r llwybrau, felly cadwch atynt a gadewch y cerrig lle maen nhw.",
        "O’r copa mae Llŷn gyfan wedi’i gosod islaw: Nefyn a Garn Boduan i’r gogledd, Enlli i’r gorllewin, llinell hir "
        "bae Ceredigion i’r de, ac Eryri ar hyd awyr y dwyrain. Cododd y Brythoniaid eu tref yma am na allai dim yn Llŷn "
        "symud heb ei weld ohoni, a chododd meibion Owain Gwynedd eu castell ar yr un graig am yr un rheswm. Am fwy na "
        "dwy fil o flynyddoedd edrychodd pobl y penrhyn i fyny at y graig hon, a gwnaeth tywysogion Gwynedd hi’n arwydd "
        "o’u rheolaeth. Mae Garn Fadryn yn dal i sefyll uwchben Llŷn, a’i muriau’n dal i gario stori’r ddau.",
        "-> place-garn-boduan.html | Garn Boduan, y gaer gerrig uwchben Nefyn",
        "-> place-tombs-and-stones-of-west-llyn.html | Beddau a meini hirion gorllewin Llŷn",
        "-> place-trerceiri.html | Tre’r Ceiri, tref y caerau ar yr Eifl",
        "-> place-castell-deudraeth.html | Castell Deudraeth, castell meibion Cynan",
        "-> place-cantref-llyn.html | Cantref Llŷn",
        "-> person-owain-gwynedd.html | Owain Gwynedd, brenin Gwynedd",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a welodd y castell yn newydd yn 1188",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, a unodd Wynedd eto",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
