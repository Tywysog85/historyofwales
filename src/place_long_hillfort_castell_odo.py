"""Castell Odo, Aberdaron, Llŷn: the small double-banked hill fort on the summit of Mynydd Ystum, dug by C. E. Breese about
1930 and by Leslie Alcock in 1958 and 1959, whose first settlement is among the oldest Iron Age homes yet found in north
Wales. Place id "castell-odo", so the page is place-castell-odo.html. Hillfort batch 3 (17 December 2026), writer c.

Sources read 17 Dec 2026 (prefix cod-): Coflein (RCAHMW) records 95305 (the fort) and 24395 (the pillow mound inside it),
read in the browser on Ifan's PC; Atlas of Hillforts of Britain and Ireland record WA1693; Internet Archaeology 48 (2018),
G. Smith, box 3 on Castell Odo; Archaeologia Cambrensis 87 (1932), C. E. Breese, "Castell Odo", with W. F. Grimes's report
on the finds (Welsh Journals search text, pp. 414-427 of the volume); Archaeologia Cambrensis 109 (1960), L. Alcock, the
full excavation report (Welsh Journals search text of its pages); Samuel Lewis, A Topographical Dictionary of Wales,
vol. I, under Bodverin (Capel Odo and Bedd Odo).
House rules: no "Celts" (Alcock's own word is not repeated); miles for distances, metres and feet for heights; the
tradition of the giant Odo is told in its own words."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"

CITES["cod-coflein"] = src(
    "Coflein 95305, 24395", "Coflein 95305, 24395", "Castell Odo, hillfort (NPRN 95305), and the pillow mound within it (NPRN 24395)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); J. Wiles, 5 March 2003",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); J. Wiles, 5 Mawrth 2003",
    "A sub-circular enclosure about 50 to 56 m across on the summit of Mynydd Ystum, defined by two concentric ramparted "
    "circuits, both largely reduced to scarps; extensive excavation about 1930 and in 1958-9 showed a lengthy occupation "
    "sequence (Breese 1933, Arch. Camb. 87; Alcock 1958, Trans. Caern. Hist. Soc. 19; Alcock 1960, Arch. Camb. 109, "
    "78-135). Inside the ramparts lies a medieval or modern pillow mound about 16.8 m by 4.6 m, surrounded by a low bank; "
    "Gwynedd, old county of Caernarfonshire, grid reference SH 1870 2847.",
    "Clostir lled-grwn tua 50 i 56 m ar draws ar gopa Mynydd Ystum, wedi’i ddiffinio gan ddau gylch o ragfuriau, y ddau "
    "wedi’u treulio’n llethrau bron yn llwyr; dangosodd cloddio helaeth tua 1930 ac yn 1958-9 gyfnod hir o fyw yno "
    "(Breese 1933, Arch. Camb. 87; Alcock 1958, Trans. Caern. Hist. Soc. 19; Alcock 1960, Arch. Camb. 109, 78-135). Y tu "
    "mewn i’r rhagfuriau mae twmpath cwningod canoloesol neu ddiweddarach tua 16.8 m wrth 4.6 m, â chlawdd isel o’i "
    "amgylch; Gwynedd, hen sir Gaernarfon, cyfeirnod grid SH 1870 2847.",
    url="https://coflein.gov.uk/en/site/95305")

CITES["cod-atlas"] = src(
    "Atlas of Hillforts WA1693", "Atlas of Hillforts WA1693", "Castell Odo, Aberdaron, Caernarfonshire (record WA1693)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford",
    "Atlas Bryngaerau Prydain ac Iwerddon, Prifysgol Rhydychen",
    "Small contour hillfort on the summit of Mynydd Ystum at 146 m; sub-circular, 50 m to 56 m across, internal area 0.2 "
    "ha, two concentric ramparts about 15 m apart, up to about 1.5 m high outside; simple entrance on the north-east; no "
    "ditch; at least eight huts inside, possibly two more, about 7.5 m across; the outer bank first of earth, then "
    "revetted in stone; occupation from the late Bronze Age to the Roman period; radiocarbon dates of 800-200 cal BC from "
    "below the outer rampart; scheduled monument CN045; the Afon Daron below the hill.",
    "Bryngaer gyfuchlin fechan ar gopa Mynydd Ystum ar 146 m; lled-grwn, 50 m i 56 m ar draws, arwynebedd mewnol 0.2 ha, "
    "dau ragfur crwn tua 15 m oddi wrth ei gilydd, hyd at tua 1.5 m o uchder y tu allan; mynedfa syml ar y gogledd-"
    "ddwyrain; dim ffos; o leiaf wyth cwt y tu mewn, dau arall o bosibl, tua 7.5 m ar draws; y clawdd allanol o bridd i "
    "ddechrau, yna â wyneb o gerrig; byw yno o ddiwedd Oes yr Efydd hyd y cyfnod Rhufeinig; dyddiadau radiocarbon 800-200 "
    "CC o dan y rhagfur allanol; heneb gofrestredig CN045; afon Daron islaw’r bryn.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1693.html")

CITES["cod-smith"] = src(
    "Smith, Internet Archaeology 48", "Smith, Internet Archaeology 48",
    "Castell Odo, an Early Defensive Ringwork on the Llŷn Peninsula (box 3 of Hillforts and Hut Groups of North-West Wales)",
    "George Smith, Internet Archaeology 48 (2018), Gwynedd Archaeological Trust",
    "George Smith, Internet Archaeology 48 (2018), Ymddiriedolaeth Archaeolegol Gwynedd",
    "The only one of Llŷn’s ‘lightly defended bivallate enclosures’ to have been excavated and to have produced finds, "
    "layers and dates. Breese’s dig of 1929 found flint and stone tools and crude pottery, and the site came to be "
    "thought early medieval; Alcock’s work of 1958 and 1959 showed it prehistoric. Phase 1: an open hilltop settlement of "
    "at least two timber roundhouses, each about 9 m across, with three radiocarbon dates centring between the 6th and 3rd "
    "centuries BC and pottery to match; a timber palisade was begun but burnt before it was finished, and the site was "
    "abandoned for a time. Phase 2: a slight bank made by shallow quarrying. Phase 3: the bank enlarged with stone "
    "revetments and a second bank built inside it. Phase 4: the banks fell out of use or were levelled and stone "
    "roundhouses were built, two over the inner bank, perhaps after the Roman conquest. Similar sites in Llŷn may have "
    "equally complex histories.",
    "Yr unig un o ‘glostiroedd dwbl ysgafn eu hamddiffyn’ Llŷn i’w gloddio a rhoi darganfyddiadau, haenau a dyddiadau. "
    "Cafodd cloddio Breese yn 1929 offer fflint a cherrig a chrochenwaith garw, a daethpwyd i gredu bod y safle’n "
    "ganoloesol cynnar; dangosodd gwaith Alcock yn 1958 a 1959 ei fod yn gynhanesyddol. Cyfnod 1: pentref agored ar y "
    "copa o o leiaf ddau dŷ crwn pren, pob un tua 9 m ar draws, â thri dyddiad radiocarbon rhwng y 6ed a’r 3edd ganrif CC "
    "a chrochenwaith i gyfateb; dechreuwyd palis pren ond fe’i llosgwyd cyn ei orffen, a gadawyd y safle am gyfnod. "
    "Cyfnod 2: clawdd ysgafn o chwarelu bas. Cyfnod 3: y clawdd wedi’i helaethu â wynebau cerrig ac ail glawdd y tu mewn "
    "iddo. Cyfnod 4: aeth y cloddiau’n segur neu fe’u lefelwyd a chodwyd tai crwn o gerrig, dau dros y clawdd mewnol, efallai "
    "wedi’r goncwest Rufeinig. Efallai fod hanes yr un mor gymhleth i safleoedd tebyg yn Llŷn.",
    url="https://intarch.ac.uk/journal/issue48/6/box3.html")

CITES["cod-breese"] = src(
    "Breese, Arch. Camb. 1932", "Breese, Arch. Camb. 1932", "Castell Odo; with W. F. Grimes, Report on material from the excavation",
    "C. E. Breese, Archaeologia Cambrensis 87 (1932), Welsh Journals, National Library of Wales",
    "C. E. Breese, Archaeologia Cambrensis 87 (1932), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The fort stands on the summit of Mynydd Ystum, some two miles from Aberdaron and 400 feet above sea level, about "
    "midway between the northern and southern shores of Llŷn and five to six miles from Bardsey; it was visited by the "
    "Cambrian Archaeological Association in August 1926. Hearths were found in four of the round structures (nos. 1, 2, 6 "
    "and 7), with flint flakes and rough stone tools beside them; the one sherd of pottery lay in the charcoal ash on the "
    "hearth of no. 6; saddle querns lay near the hearth of no. 1; about a dozen sling-stones lay in ‘nests’ in no. 4; "
    "good faced drystone walling was laid bare in no. 6 against the rampart; Breese noted the ‘mathematical precision’ "
    "of the even spacing of the huts. Grimes: the finds show flint-working and grain ground on simple querns, but throw "
    "little light on the date.",
    "Saif y gaer ar gopa Mynydd Ystum, tua dwy filltir o Aberdaron a 400 troedfedd uwch y môr, tua hanner ffordd rhwng "
    "glannau gogleddol a deheuol Llŷn a phump i chwe milltir o Enlli; ymwelodd Cymdeithas Hynafiaethau Cymru â hi ym mis "
    "Awst 1926. Cafwyd aelwydydd mewn pedwar o’r adeiladau crwn (rhifau 1, 2, 6 a 7), â naddion fflint ac offer cerrig "
    "garw wrth eu hymyl; gorweddai’r unig ddarn o grochenwaith yn lludw siarcol aelwyd rhif 6; roedd breuanau cyfrwy ger "
    "aelwyd rhif 1; roedd tua dwsin o gerrig ffon dafl mewn ‘nythod’ yn rhif 4; datgelwyd walio sych â wyneb da yn rhif 6 "
    "yn erbyn y rhagfur; nododd Breese ‘gywirdeb mathemategol’ y pellter cyfartal rhwng y cytiau. Grimes: mae’r "
    "darganfyddiadau’n dangos gweithio fflint a malu grawn ar freuanau syml, ond prin yw’r golau a daflant ar y dyddiad.",
    url=_WJ + "4718179/4735292/413")

CITES["cod-alcock"] = src(
    "Alcock, Arch. Camb. 1960", "Alcock, Arch. Camb. 1960",
    "Castell Odo: an embanked settlement on Mynydd Ystum, near Aberdaron, Caernarvonshire",
    "Leslie Alcock, Archaeologia Cambrensis 109 (1960), 78-135, Welsh Journals, National Library of Wales",
    "Leslie Alcock, Archaeologia Cambrensis 109 (1960), 78-135, Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Castell Odo is ‘an Iron Age village near Aberdaron’; the Romans appear to have left Llŷn out of their roads and forts, "
    "but the peninsula lies open to the sea. Breese’s single sherd had been compared with the pottery of Pant-y-saer of the "
    "5th to 7th centuries AD, and by 1946 the suggestion ‘had hardened into dogma’, so that Castell Odo was held a classic "
    "Dark Age site, until the digs at Dinas Powys and Dinas Emrys changed the picture. Phase 1: timber houses with a "
    "drain, pottery among the earliest Iron Age pottery in Wales; ‘timber was not the natural and obvious material to "
    "use for building in Llyn at this time’; a 12-foot stretch of a palisade trench was found in Cut I in 1958, set up "
    "after the drain, and the palisade was burnt before it was completed. Phase 2: a simple enclosure bank ‘no more "
    "formidable than a modern field bank’, so that it would be misleading to call the site a hill-fort at that time. "
    "Phase 3: the double banks, whose wide spacing and the paucity of sling-stones show a plan ‘intended to suit civilian, "
    "not military, requirements’, perhaps for a pastoral economy. Then the defences and the entrance were systematically "
    "demolished, which Alcock suggested was the work of the Roman army, Llŷn being ‘forcibly demilitarized’ and left as "
    "unadministered tribal land; the later huts used the rotary quern. ‘The abiding impression left by these two seasons "
    "is of the historical complexity of a site which on the surface appeared relatively simple.’",
    "Mae Castell Odo yn ‘bentref o Oes yr Haearn ger Aberdaron’; ymddengys i’r Rhufeiniaid adael Llŷn allan o’u ffyrdd a’u "
    "caerau, ond mae’r penrhyn yn agored i’r môr. Cymharwyd unig ddarn crochenwaith Breese â chrochenwaith Pant-y-saer o’r "
    "5ed i’r 7fed ganrif OC, ac erbyn 1946 roedd yr awgrym ‘wedi caledu’n ddogma’, fel y cyfrifid Castell Odo’n safle "
    "clasurol o’r Oesoedd Tywyll, nes i’r cloddio yn Ninas Powys a Dinas Emrys newid y darlun. Cyfnod 1: tai pren â "
    "draen, a chrochenwaith ymhlith crochenwaith cynharaf Oes yr Haearn yng Nghymru; nid pren oedd y deunydd naturiol i "
    "adeiladu ag ef yn Llŷn bryd hynny; cafwyd 12 troedfedd o ffos palis yn Nhoriad I yn 1958, a godwyd wedi’r draen, a "
    "llosgwyd y palis cyn ei orffen. Cyfnod 2: clawdd clostir syml ‘dim cryfach na chlawdd cae heddiw’, fel y byddai’n "
    "gamarweiniol galw’r safle’n fryngaer bryd hynny. Cyfnod 3: y cloddiau dwbl, y mae’r bwlch llydan rhyngddynt a "
    "phrinder cerrig ffon dafl yn dangos cynllun ‘i siwtio anghenion sifil, nid milwrol’, efallai i fywyd bugeiliol. Yna "
    "dymchwelwyd yr amddiffynfeydd a’r fynedfa’n drefnus, gwaith y fyddin Rufeinig yn ôl awgrym Alcock, a Llŷn wedi’i "
    "‘ddiarfogi drwy rym’ a’i adael yn dir llwythol heb ei weinyddu; defnyddiai’r cytiau diweddarach y freuan gylchdro. "
    "Yr argraff barhaol a adawodd y ddau dymor, meddai, oedd cymhlethdod hanes safle a edrychai’n weddol syml ar yr wyneb.",
    url=_WJ + "4718179/4743056/98")

CITES["cod-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales, vol. I: Bodverin",
    "Samuel Lewis (London, 1834), Internet Archive", "Samuel Lewis (Llundain, 1834), Internet Archive",
    "Bodverin (Bodferin), Llŷn: ‘On the side of a hill, called Mynydd Moelvre, or Mynydd yr Ystum, are the ruins of an "
    "ancient chapel, named Capel Odo; and in the vicinity there is a tumulus, called Bedd Odo, or Odo’s grave, which, "
    "according to tradition, covers the remains of a giant of that name.’ The parish also holds Fynnon Bibau near "
    "Trevgraig, the source of the river Daron.",
    "Bodferin, Llŷn: ar ochr bryn o’r enw Mynydd Moelfre, neu Fynydd yr Ystum, mae adfeilion hen gapel o’r enw Capel Odo; "
    "a gerllaw mae tomen o’r enw Bedd Odo, sydd, yn ôl traddodiad, yn cuddio gweddillion cawr o’r enw hwnnw. Yn y plwyf "
    "hefyd mae Ffynnon Bibau ger Trefgraig, tarddiad afon Daron.",
    url="https://archive.org/details/topographicaldic11lewi")

LONG["castell-odo"] = dict(
    en=[
        "Castell Odo is a small round fort on the top of Mynydd Ystum, a smooth green hill near the far western tip of Llŷn, "
        "some two miles from Aberdaron and five or six miles from Bardsey. It is not grand to look at: two low, grassy banks "
        "ring the summit, worn down almost to slopes. Yet when it was dug in 1958 and 1959 it turned out to hold one of the "
        "oldest Iron Age villages yet found in north Wales, and a story of building, burning, fortifying and pulling down "
        "that runs for the best part of a thousand years.[[cite:cod-coflein,cod-breese,cod-smith]]",
        "|| Where | Summit of Mynydd Ystum, Aberdaron parish, Llŷn, Gwynedd[[cite:cod-coflein]]",
        "|| Height | 146 metres (about 480 feet) above the sea[[cite:cod-atlas]]",
        "|| The fort | Two round banks about 15 metres (50 feet) apart, the inner ring 50 to 56 metres across, about half an acre inside[[cite:cod-atlas]]",
        "|| Digs | C. E. Breese about 1930; Leslie Alcock in 1958 and 1959[[cite:cod-breese,cod-alcock]]",
        "|| Age | First homes about the 6th to 3rd centuries BC; houses still standing in the Roman period[[cite:cod-smith,cod-atlas]]",
        "|| Old names nearby | Capel Odo and Bedd Odo, Odo’s grave[[cite:cod-lewis]]",
        "## The Hill at the End of Llŷn",
        "Mynydd Ystum stands roughly halfway between the north and south shores of the peninsula. From its top the whole "
        "western end of Llŷn lies open: the fields running down to Aberdaron bay, the valley of the Afon Daron below, and "
        "out beyond the headland the island of Bardsey, Ynys Enlli. C. E. Breese, who was the first to dig there, gave the "
        "summit a height of 400 feet; the modern survey puts it at 146 metres. It is a rounded hill rather than a crag, with "
        "gentle slopes at the top and steeper ones lower down, and the fort sits just where the curve of the summit begins "
        "to fall away.[[cite:cod-breese,cod-atlas,cod-alcock]]",
        "The fort itself is small. The inner bank encloses a ring only about 50 to 56 metres across, about a fifth of a "
        "hectare, or half an acre. A second bank runs round it about 15 metres further out. There is no ditch. The one "
        "entrance faces north-east, the side where the hill is easiest to climb. Inside, the hollows and rings of at least "
        "eight round houses can still be traced, with perhaps two more, each about 7.5 metres across. Castell Odo is a "
        "scheduled ancient monument (CN045), and the land today is rough pasture, gorse and "
        "scrub.[[cite:cod-atlas,cod-coflein]]",
        "Castell Odo belongs to a family of small double-banked enclosures found in western Llŷn, places that look much "
        "alike on the ground and differ from the stone forts of the mountains to the east. What makes this one special is "
        "that it is the only one of its kind to have been dug and to have given finds, layers and dates. Everything known "
        "about how such places began and ended comes from the two digs on this hilltop.[[cite:cod-smith]]",
        "-> place-cantref-llyn.html | The Cantref of Llŷn",
        "-> place-enlli.html | Bardsey, Ynys Enlli",
        "## Who Dug Castell Odo First?",
        "The Cambrian Archaeological Association came to see the fort in August 1926, and a few years later, about 1929 or "
        "1930, Breese opened up several of the round houses. He found hearths in four of them, crusted with charcoal, and "
        "beside them flint flakes and rough stone tools. Near the hearth of one house lay saddle querns, the flat stones on "
        "which grain was rubbed into flour with a smaller stone. In another, about a dozen sling-stones lay together in "
        "little ‘nests’, smooth pebbles all of much the same size and weight. Against the rampart he laid bare a stretch of "
        "well-faced drystone walling.[[cite:cod-breese]]",
        "Breese was struck by how evenly the houses were set out, each one, as he saw it, the same distance from the next, "
        "with what he called a ‘mathematical precision’. He found just one piece of pottery, lying in the ash on a hearth. "
        "W. F. Grimes of the National Museum looked at the finds and wrote that they showed the people had worked flint "
        "and grown grain, which they ground on simple querns, but that they could hardly fix the date.[[cite:cod-breese]]",
        "In a long platform-shaped building near the gate Breese found two more sling-stones, a large quantity of charcoal "
        "and a little slag, which was not from iron. One of the houses he opened gave no finds at all. He read the whole "
        "place as a well-planned settlement, and its careful layout, he wrote, pointed to a more advanced culture than the "
        "plain finds alone suggested.[[cite:cod-breese]]",
        "That one sherd led the story astray for a generation. It was compared with the pottery of Pant-y-saer in Anglesey, "
        "then thought to belong to the fifth to seventh centuries AD, and Castell Odo was set in the same age. As Alcock "
        "later put it, by 1946 the suggestion ‘had hardened into dogma’, and the fort was treated as one of the classic "
        "sites of the post-Roman centuries in Wales. Then new digs at Dinas Powys in Glamorgan and Dinas Emrys in Eryri "
        "showed what the homes and goods of that later age really looked like, and the old dating no longer fitted.[[cite:cod-alcock]]",
        "## What Did Leslie Alcock Find?",
        "So in 1958 and 1959 Leslie Alcock, who had himself dug at Dinas Powys, came back to Mynydd Ystum. His team cut "
        "trenches across both banks, through the gateways and into several houses, testing features that could mostly be "
        "seen before a spade went in. His report filled more than fifty pages of Archaeologia Cambrensis in 1960. He opened "
        "it with a plain description: Castell Odo was ‘an Iron Age village near Aberdaron’. He also noted that the Romans "
        "seem to have left Llŷn out of their system of roads and forts, while the peninsula lay wide open to whatever came "
        "by sea.[[cite:cod-alcock,cod-smith]]",
        "Alcock was honest about how hard the evidence was to read. What looked clear and simple in 1958 had become far less "
        "so by the end of 1959, and he wrote that the abiding impression of the two seasons was ‘of the historical "
        "complexity of a site which on the surface appeared relatively simple’. He chose to tell its history as one clear "
        "story, and set out the detailed evidence separately for readers to weigh. That story, with the dates that came "
        "later, runs in four main phases.[[cite:cod-alcock]]",
        "## The First Village and the Burnt Fence",
        "The first people on the hilltop did not build a fort at all. They built an open village of round houses with walls "
        "of timber, at least two of them, each about 9 metres across, one with a stone-lined drain. That use of wood stood "
        "out, because Alcock judged that timber was not the natural building material in Llŷn at that time; the windswept "
        "peninsula had been losing its trees for a long while. With the houses came pottery, coarse but carefully made, some "
        "of it with fingertip decoration, and it is exceptional, because very little Iron Age pottery has ever been found "
        "in north-west Wales.[[cite:cod-smith,cod-alcock]]",
        "Charcoal from this first village later gave three radiocarbon dates, centring between the sixth and the third "
        "centuries BC, and the Atlas of Hillforts records dates between 800 and 200 BC from below the outer bank. Alcock saw "
        "in the pottery some of the earliest evidence anywhere in Wales for the farming communities of the Iron Age. It "
        "puts Castell Odo among the first known Iron Age homes of north Wales, built centuries before the Romans came.[[cite:cod-smith,cod-atlas,cod-alcock]]",
        "Then the villagers began to fence their hilltop. In the 1958 trench Alcock found a 12-foot stretch of a palisade "
        "trench, its packing stones locked into the sides of the older drain, which showed that the drain was already there "
        "when the stockade went up. The palisade was never finished. It was burnt down, the stones around its posts "
        "blackened by the fire, and a timber building burnt with it. After that the hilltop seems to have been left empty "
        "for a time.[[cite:cod-alcock,cod-smith]]",
        "Alcock weighed another way of reading the trenches, in which the palisade came first around an empty hilltop and "
        "the open village grew up only after it had burnt. He rejected it plainly: it was scarcely reasonable, he wrote, to "
        "suggest that a palisade would be put up around a hill-top which bore no buildings. That would reverse the natural "
        "order of things, which was that an undefended settlement should be fortified at a moment of danger. The village "
        "came first; the fence was raised to guard it.[[cite:cod-alcock]]",
        "## From Field Bank to Double Rampart",
        "When people came back, they made a simple bank around the summit, built from stone and earth dug out of shallow "
        "quarries rather than from a ditch. Alcock was careful not to make too much of it: it was ‘no more formidable than a "
        "modern field bank’, and it would be misleading, he wrote, to call Castell Odo a hill fort at that stage.[[cite:cod-alcock,cod-smith]]",
        "In the third phase the place was rebuilt in earnest. The first bank was enlarged and faced with stone, and a second "
        "bank was raised inside it, with boulders set along its face. The inner ring made the living space smaller but the "
        "whole far stronger, and the two circuits gave the fort the shape that can still be traced on the hill today, with "
        "its gate on the north-east.[[cite:cod-smith,cod-atlas]]",
        "Even so, Alcock did not see a war camp. So few sling-stones were found that the wide space between the banks could "
        "not have been planned for sling fighting, and he judged that the layout of this phase was ‘intended to suit "
        "civilian, not military, requirements’. The space between the two banks would have served a farming people well, "
        "as a safe fold for cattle and sheep close to the houses. The fort was the home of a farming community that wished "
        "to keep its people and its herds secure.[[cite:cod-alcock]]",
        "## Pulled Down, and Lived In Again",
        "The last chapter is the most striking. At some point the banks were thrown down, and the entrance deliberately "
        "slighted. Afterwards new round houses with stone walls were built on the hilltop, and two of them stand right over "
        "the remains of the inner bank, so the fort had become an open village again. Those later houses used the rotary "
        "quern, the turning millstone that had replaced the old saddle quern, a tool found in north Wales alongside the "
        "pottery of the Roman period.[[cite:cod-smith,cod-alcock]]",
        "Who pulled the banks down? Alcock argued that it was hard to believe that any purely local power had the "
        "organisation to carry out such a systematic demolition. He suggested that it was the work of the Roman army, which "
        "disarmed Llŷn by force and then left it as tribal land outside its roads and forts. Few Roman objects have been "
        "found in this corner of Wales, and none on the hill, so the case rests on the demolition itself. Either way, the "
        "people stayed. The village lived on in the open after the defences had gone.[[cite:cod-alcock,cod-smith]]",
        "-> story-wales-against-rome.html | Wales against Rome",
        "## Odo’s Chapel and Odo’s Grave",
        "The hill keeps older names than the archaeologists’ trenches. Samuel Lewis, in his Topographical Dictionary of "
        "Wales of 1834, wrote under the parish of Bodferin that on the side of the hill called Mynydd Moelfre, or Mynydd yr "
        "Ystum, stood the ruins of an ancient chapel named Capel Odo, and nearby a mound called Bedd Odo, Odo’s grave. "
        "According to tradition, he wrote, it ‘covers the remains of a giant of that name’. The fort, the chapel and the "
        "grave all carry the same name, so in the memory of Llŷn the hill was Odo’s hill.[[cite:cod-lewis]]",
        "Inside the ramparts there is one more feature, a long low mound about 17 metres by 4.6 metres with a small bank "
        "around it. The Royal Commission records it as a pillow mound of medieval or later date, an artificial warren made "
        "for rabbits, which were farmed for their meat and fur. It is a reminder that the hilltop was used, in one way or "
        "another, long after its last round houses fell.[[cite:cod-coflein,cod-atlas]]",
        "## Why Castell Odo Matters",
        "Castell Odo shows how much can lie under a modest pair of banks. Breese’s dig gave it a post-Roman date; Alcock’s "
        "showed an open timber village of the earliest Iron Age, a palisade that burnt, a field bank, a double-ringed fort, "
        "a demolition and a village again. George Smith of the Gwynedd Archaeological Trust has written that seemingly "
        "simple sites can have complex histories that the visible remains do not reveal, and geophysical surveys of the "
        "similar enclosures of Llŷn suggest that many of them may hold stories just as long.[[cite:cod-smith]]",
        "It also stands among a great company of forts on the peninsula. To the east rise the stone-walled forts of Garn "
        "Fadryn and Garn Boduan, and beyond them Tre’r Ceiri on Yr Eifl with its crowded stone houses of the Roman years. "
        "Castell Odo is smaller and older in its beginnings than any of them, a farming village at the very end of Wales "
        "that saw the Iron Age arrive.[[cite:cod-smith]]",
        "-> place-garn-fadryn.html | Garn Fadryn",
        "-> place-garn-boduan.html | Garn Boduan",
        "-> place-trerceiri.html | Tre’r Ceiri",
        "The parish church of Aberdaron, St Hywyn’s, stands by the shore below the hill, the starting point of the "
        "pilgrims’ last crossing to Bardsey. Long before the saints came, the families of Mynydd Ystum farmed the same "
        "fields, ground their grain on the hilltop and watched the same sea. Castell Odo is their home, lived in from about "
        "the sixth century BC into the Roman centuries, fenced, fortified, pulled down and lived in again. It is one of the "
        "first chapters in the long story of the people of Llŷn.[[cite:cod-smith,cod-alcock]]",
        "-> person-hywyn.html | Saint Hywyn of Aberdaron",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Caer fach gron ar ben Mynydd Ystum yw Castell Odo, bryn gwyrdd llyfn ger pen pellaf gorllewin Llŷn, tua dwy filltir "
        "o Aberdaron a phump neu chwe milltir o Enlli. Nid yw’n edrych yn fawreddog: mae dau glawdd isel, glaswelltog yn "
        "amgylchu’r copa, wedi’u treulio bron yn llethrau. Eto, pan gafodd ei gloddio yn 1958 a 1959, daeth i’r amlwg ei fod "
        "yn cuddio un o’r pentrefi hynaf o Oes yr Haearn a gafwyd eto yng ngogledd Cymru, a hanes o adeiladu, llosgi, "
        "cadarnhau a thynnu i lawr sy’n ymestyn dros bron i fil o flynyddoedd.[[cite:cod-coflein,cod-breese,cod-smith]]",
        "|| Ble | Copa Mynydd Ystum, plwyf Aberdaron, Llŷn, Gwynedd[[cite:cod-coflein]]",
        "|| Uchder | 146 metr (tua 480 troedfedd) uwch y môr[[cite:cod-atlas]]",
        "|| Y gaer | Dau glawdd crwn tua 15 metr (50 troedfedd) oddi wrth ei gilydd, y cylch mewnol 50 i 56 metr ar draws, tua hanner erw y tu mewn[[cite:cod-atlas]]",
        "|| Cloddio | C. E. Breese tua 1930; Leslie Alcock yn 1958 a 1959[[cite:cod-breese,cod-alcock]]",
        "|| Oed | Y tai cyntaf tua’r 6ed i’r 3edd ganrif CC; tai yn dal i sefyll yn y cyfnod Rhufeinig[[cite:cod-smith,cod-atlas]]",
        "|| Hen enwau gerllaw | Capel Odo a Bedd Odo[[cite:cod-lewis]]",
        "## Y Bryn ym Mhen Draw Llŷn",
        "Saif Mynydd Ystum tua hanner ffordd rhwng glannau gogleddol a deheuol y penrhyn. O’i gopa mae holl ben gorllewinol "
        "Llŷn yn agored: y caeau’n rhedeg i lawr at fae Aberdaron, dyffryn afon Daron islaw, a thu hwnt i’r trwyn ynys "
        "Enlli. Rhoddodd C. E. Breese, y cyntaf i gloddio yno, uchder o 400 troedfedd i’r copa; mae’r arolwg modern yn ei "
        "osod ar 146 metr. Bryn crwn yw ef yn hytrach na chlogwyn, â llethrau ysgafn ar y brig a rhai serthach yn is i lawr, "
        "ac mae’r gaer yn eistedd yn union lle mae crymedd y copa’n dechrau disgyn.[[cite:cod-breese,cod-atlas,cod-alcock]]",
        "Mae’r gaer ei hun yn fach. Mae’r clawdd mewnol yn amgáu cylch dim ond tua 50 i 56 metr ar draws, tua phumed ran o "
        "hectar, neu hanner erw. Mae ail glawdd yn rhedeg o’i amgylch tua 15 metr ymhellach allan. Nid oes ffos. Mae’r unig "
        "fynedfa’n wynebu’r gogledd-ddwyrain, yr ochr lle mae’r bryn hawsaf i’w ddringo. Y tu mewn gellir olrhain pantiau a "
        "chylchoedd o leiaf wyth tŷ crwn o hyd, a dau arall efallai, pob un tua 7.5 metr ar draws. Mae Castell Odo’n heneb "
        "gofrestredig (CN045), a’r tir heddiw yn borfa arw, eithin a phrysgwydd.[[cite:cod-atlas,cod-coflein]]",
        "Mae Castell Odo’n perthyn i deulu o glostiroedd bach â dau glawdd a geir yng ngorllewin Llŷn, lleoedd sy’n edrych yn "
        "debyg iawn ar y ddaear ac sy’n wahanol i gaerau cerrig y mynyddoedd i’r dwyrain. Yr hyn sy’n gwneud hwn yn arbennig "
        "yw mai dyma’r unig un o’i fath i’w gloddio a rhoi darganfyddiadau, haenau a dyddiadau. Daw popeth a wyddys am sut y "
        "dechreuodd ac y daeth lleoedd o’r fath i ben o’r ddau gloddiad ar y copa hwn.[[cite:cod-smith]]",
        "-> place-cantref-llyn.html | Cantref Llŷn",
        "-> place-enlli.html | Ynys Enlli",
        "## Pwy a Gloddiodd Gastell Odo Gyntaf?",
        "Daeth Cymdeithas Hynafiaethau Cymru i weld y gaer ym mis Awst 1926, ac ychydig flynyddoedd wedyn, tua 1929 neu 1930, "
        "agorodd Breese nifer o’r tai crwn. Cafodd aelwydydd mewn pedwar ohonynt, wedi’u crasu â siarcol, ac wrth eu hymyl "
        "naddion fflint ac offer cerrig garw. Ger aelwyd un tŷ gorweddai breuanau cyfrwy, y cerrig gwastad y rhwbid grawn "
        "arnynt yn flawd â charreg lai. Mewn un arall, gorweddai tua dwsin o gerrig ffon dafl gyda’i gilydd mewn ‘nythod’ "
        "bach, cerigos llyfn bron i gyd o’r un maint a phwysau. Yn erbyn y rhagfur datgelodd ddarn o walio sych â wyneb da.[[cite:cod-breese]]",
        "Trawyd Breese gan mor wastad y gosodwyd y tai, pob un, fel y gwelai ef, yr un pellter o’r nesaf, â’r hyn a alwodd yn "
        "‘gywirdeb mathemategol’. Cafodd un darn o grochenwaith yn unig, yn gorwedd yn y lludw ar aelwyd. Edrychodd W. F. "
        "Grimes o’r Amgueddfa Genedlaethol ar y darganfyddiadau ac ysgrifennu eu bod yn dangos i’r bobl weithio fflint a "
        "thyfu grawn, a falent ar freuanau syml, ond mai prin y gallent bennu’r dyddiad.[[cite:cod-breese]]",
        "Mewn adeilad hir ar ffurf llwyfan ger y porth cafodd Breese ddwy garreg ffon dafl arall, llawer iawn o siarcol a "
        "thipyn o slag, nad oedd o haearn. Ni roddodd un o’r tai a agorodd unrhyw ddarganfyddiad o gwbl. Darllenai’r lle cyfan "
        "fel pentref wedi’i gynllunio’n dda, ac roedd ei gynllun gofalus, meddai, yn awgrymu diwylliant mwy datblygedig nag a "
        "awgrymai’r darganfyddiadau plaen ar eu pen eu hunain.[[cite:cod-breese]]",
        "Arweiniodd yr un darn hwnnw’r hanes ar gyfeiliorn am genhedlaeth. Fe’i cymharwyd â chrochenwaith Pant-y-saer ym Môn, "
        "y credid bryd hynny ei fod yn perthyn i’r bumed i’r seithfed ganrif OC, a gosodwyd Castell Odo yn yr un oes. Fel y "
        "dywedodd Alcock yn ddiweddarach, erbyn 1946 roedd yr awgrym ‘wedi caledu’n ddogma’, a thrinid y gaer fel un o "
        "safleoedd clasurol y canrifoedd wedi Rhufain yng Nghymru. Yna dangosodd cloddio newydd yn Ninas Powys ym Morgannwg "
        "a Dinas Emrys yn Eryri sut olwg go iawn oedd ar gartrefi a nwyddau’r oes ddiweddarach honno, ac nid oedd yr hen "
        "ddyddio’n gweddu mwyach.[[cite:cod-alcock]]",
        "## Beth a Gafodd Leslie Alcock?",
        "Felly yn 1958 a 1959 daeth Leslie Alcock, a fu’n cloddio yn Ninas Powys ei hun, yn ôl i Fynydd Ystum. Torrodd ei "
        "dîm ffosydd ar draws y ddau glawdd, drwy’r pyrth ac i mewn i sawl tŷ, gan brofi nodweddion y gellid eu gweld bron i "
        "gyd cyn i raw fynd i’r ddaear. Llanwodd ei adroddiad dros hanner cant o dudalennau Archaeologia Cambrensis yn 1960. "
        "Agorodd â disgrifiad plaen: ‘pentref o Oes yr Haearn ger Aberdaron’ oedd Castell Odo. Nododd hefyd i’r Rhufeiniaid, "
        "mae’n debyg, adael Llŷn allan o’u cyfundrefn o ffyrdd a chaerau, tra bo’r penrhyn yn llydan agored i beth bynnag a "
        "ddeuai ar y môr.[[cite:cod-alcock,cod-smith]]",
        "Roedd Alcock yn onest am mor anodd oedd darllen y dystiolaeth. Roedd yr hyn a edrychai’n glir a syml yn 1958 wedi "
        "mynd yn llawer llai felly erbyn diwedd 1959, ac ysgrifennodd mai’r argraff barhaol a adawodd y ddau dymor oedd "
        "cymhlethdod hanes safle a edrychai’n weddol syml ar yr wyneb. Dewisodd adrodd ei hanes fel un stori glir, a gosod y "
        "dystiolaeth fanwl ar wahân i ddarllenwyr ei phwyso. Mae’r stori honno, gyda’r dyddiadau a ddaeth wedyn, yn rhedeg "
        "mewn pedwar prif gyfnod.[[cite:cod-alcock]]",
        "## Y Pentref Cyntaf a’r Ffens a Losgwyd",
        "Nid caer a gododd y bobl gyntaf ar y copa o gwbl. Codasant bentref agored o dai crwn â waliau pren, o leiaf ddau "
        "ohonynt, pob un tua 9 metr ar draws, ac un â draen wedi’i leinio â cherrig. Roedd y defnydd hwnnw o bren yn "
        "nodedig, oherwydd barnai Alcock nad pren oedd y deunydd adeiladu naturiol yn Llŷn bryd hynny; bu’r penrhyn gwyntog "
        "yn colli ei goed ers tro byd. Gyda’r tai daeth crochenwaith, garw ond wedi’i wneud yn ofalus, peth ohono ag addurn "
        "blaen bys, ac mae’n eithriadol, gan mai ychydig iawn o grochenwaith Oes yr Haearn a gafwyd erioed yng ngogledd-"
        "orllewin Cymru.[[cite:cod-smith,cod-alcock]]",
        "Rhoddodd siarcol o’r pentref cyntaf hwn dri dyddiad radiocarbon yn ddiweddarach, yn canoli rhwng y chweched a’r "
        "drydedd ganrif CC, ac mae Atlas y Bryngaerau’n cofnodi dyddiadau rhwng 800 a 200 CC o dan y clawdd allanol. Gwelai "
        "Alcock yn y crochenwaith beth o’r dystiolaeth gynharaf yn unman yng Nghymru am gymunedau ffermio Oes yr Haearn. Mae’n "
        "gosod Castell Odo ymhlith cartrefi cyntaf hysbys Oes yr Haearn yng ngogledd Cymru, a godwyd ganrifoedd cyn i’r "
        "Rhufeiniaid ddod.[[cite:cod-smith,cod-atlas,cod-alcock]]",
        "Yna dechreuodd y pentrefwyr ffensio’u copa. Yn ffos 1958 cafodd Alcock 12 troedfedd o ffos palis, a’i cherrig "
        "pacio wedi’u cloi yn ochrau’r draen hŷn, a ddangosai fod y draen yno eisoes pan godwyd y palis. Ni orffennwyd y "
        "palis erioed. Fe’i llosgwyd, a’r cerrig o amgylch ei byst wedi duo yn y tân, a llosgwyd adeilad pren gydag ef. Wedi "
        "hynny ymddengys i’r copa gael ei adael yn wag am gyfnod.[[cite:cod-alcock,cod-smith]]",
        "Pwysodd Alcock ffordd arall o ddarllen y ffosydd, lle daeth y palis yn gyntaf o amgylch copa gwag ac y tyfodd y "
        "pentref agored dim ond wedi iddo losgi. Gwrthododd hi’n blaen: prin ei bod yn rhesymol, meddai, awgrymu y codid palis "
        "o amgylch copa heb adeiladau arno. Byddai hynny’n troi trefn naturiol pethau wyneb i waered, sef y câi pentref heb "
        "amddiffynfa ei gadarnhau ar adeg o berygl. Y pentref a ddaeth gyntaf; codwyd y ffens i’w warchod.[[cite:cod-alcock]]",
        "## O Glawdd Cae i Ragfur Dwbl",
        "Pan ddaeth pobl yn ôl, codasant glawdd syml o amgylch y copa, o gerrig a phridd a godwyd o chwareli bas yn hytrach "
        "nag o ffos. Roedd Alcock yn ofalus i beidio â gwneud gormod ohono: roedd ‘dim cryfach na chlawdd cae heddiw’, a "
        "byddai’n gamarweiniol, meddai, galw Castell Odo’n fryngaer bryd hynny.[[cite:cod-alcock,cod-smith]]",
        "Yn y trydydd cyfnod ailadeiladwyd y lle o ddifrif. Helaethwyd y clawdd cyntaf a rhoi wyneb o gerrig iddo, a chodwyd "
        "ail glawdd y tu mewn iddo, â chlogfeini ar hyd ei wyneb. Gwnaeth y cylch mewnol y lle byw yn llai ond y cyfan yn "
        "llawer cryfach, a rhoddodd y ddau gylch i’r gaer y siâp y gellir ei olrhain ar y bryn heddiw, â’i phorth ar y "
        "gogledd-ddwyrain.[[cite:cod-smith,cod-atlas]]",
        "Er hynny, nid gwersyll rhyfel a welai Alcock. Cafwyd cyn lleied o gerrig ffon dafl fel na allai’r gofod llydan "
        "rhwng y cloddiau fod wedi’i gynllunio ar gyfer ymladd â ffyn tafl, a barnodd fod cynllun y cyfnod hwn ‘i siwtio "
        "anghenion sifil, nid milwrol’. Byddai’r gofod rhwng y ddau glawdd wedi gwasanaethu pobl ffermio’n dda, yn gorlan "
        "ddiogel i wartheg a defaid yn agos at y tai. Cartref cymuned ffermio oedd y gaer, a fynnai gadw’i phobl a’i "
        "phreiddiau’n ddiogel.[[cite:cod-alcock]]",
        "## Ei Thynnu i Lawr, a Byw Ynddi Eto",
        "Y bennod olaf yw’r fwyaf trawiadol. Ar ryw adeg taflwyd y cloddiau i lawr, a difrodwyd y fynedfa’n fwriadol. Wedi "
        "hynny codwyd tai crwn newydd â waliau cerrig ar y copa, ac mae dau ohonynt yn sefyll yn union dros weddillion y "
        "clawdd mewnol, felly roedd y gaer wedi mynd yn bentref agored eto. Defnyddiai’r tai diweddarach hynny’r freuan "
        "gylchdro, y maen melin troi a ddisodlodd yr hen freuan gyfrwy, offeryn a geir yng ngogledd Cymru ochr yn ochr â "
        "chrochenwaith y cyfnod Rhufeinig.[[cite:cod-smith,cod-alcock]]",
        "Pwy a dynnodd y cloddiau i lawr? Dadleuodd Alcock ei bod yn anodd credu bod gan unrhyw rym lleol yn unig y drefn i "
        "gyflawni dymchwel mor drefnus. Awgrymodd mai gwaith y fyddin Rufeinig ydoedd, a ddiarfogodd Lŷn drwy rym ac yna’i "
        "adael yn dir llwythol y tu allan i’w ffyrdd a’i chaerau. Ychydig o bethau Rhufeinig a gafwyd yn y gornel hon o "
        "Gymru, a dim un ar y bryn, felly mae’r achos yn gorffwys ar y dymchwel ei hun. Y naill ffordd neu’r llall, arhosodd "
        "y bobl. Bu’r pentref fyw yn yr awyr agored wedi i’r amddiffynfeydd fynd.[[cite:cod-alcock,cod-smith]]",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain",
        "## Capel Odo a Bedd Odo",
        "Mae’r bryn yn cadw enwau hŷn na ffosydd yr archaeolegwyr. Ysgrifennodd Samuel Lewis, yn ei Topographical Dictionary "
        "of Wales yn 1834, dan blwyf Bodferin fod adfeilion hen gapel o’r enw Capel Odo ar ochr y bryn a elwir Mynydd Moelfre, "
        "neu Fynydd yr Ystum, a gerllaw domen o’r enw Bedd Odo. Yn ôl traddodiad, meddai, mae’n cuddio gweddillion cawr o’r "
        "enw hwnnw. Mae’r gaer, y capel a’r bedd i gyd yn dwyn yr un enw, felly yng nghof Llŷn bryn Odo oedd y bryn.[[cite:cod-lewis]]",
        "Y tu mewn i’r rhagfuriau mae un nodwedd arall, twmpath hir isel tua 17 metr wrth 4.6 metr â chlawdd bach o’i "
        "amgylch. Mae’r Comisiwn Brenhinol yn ei gofnodi’n dwmpath cwningod canoloesol neu ddiweddarach, cwningar wedi’i "
        "gwneud ar gyfer cwningod, a fegid am eu cig a’u ffwr. Mae’n atgof i’r copa gael ei ddefnyddio, mewn un ffordd neu’r "
        "llall, ymhell wedi i’w dai crwn olaf syrthio.[[cite:cod-coflein,cod-atlas]]",
        "## Pam Mae Castell Odo’n Bwysig",
        "Mae Castell Odo’n dangos faint all orwedd dan bâr cymedrol o gloddiau. Rhoddodd cloddio Breese ddyddiad wedi Rhufain "
        "iddo; dangosodd Alcock bentref pren agored o Oes yr Haearn gynharaf, palis a losgwyd, clawdd cae, caer â dau gylch, "
        "dymchwel a phentref eto. Ysgrifennodd George Smith o Ymddiriedolaeth Archaeolegol Gwynedd y gall fod gan safleoedd "
        "sy’n ymddangos yn syml hanes cymhleth nad yw’r olion gweladwy’n ei ddatgelu, ac mae arolygon geoffisegol o "
        "glostiroedd tebyg Llŷn yn awgrymu y gall llawer ohonynt gadw hanesion yr un mor hir.[[cite:cod-smith]]",
        "Mae hefyd yn sefyll ymhlith cwmni mawr o gaerau ar y penrhyn. I’r dwyrain cyfyd caerau muriau cerrig Garn Fadryn a "
        "Garn Boduan, a thu hwnt iddynt Dre’r Ceiri ar yr Eifl â’i thai cerrig llawn o’r blynyddoedd Rhufeinig. Mae Castell "
        "Odo’n llai ac yn hŷn yn ei ddechreuad na’r un ohonynt, pentref ffermio ym mhen draw Cymru a welodd Oes yr Haearn yn "
        "cyrraedd.[[cite:cod-smith]]",
        "-> place-garn-fadryn.html | Garn Fadryn",
        "-> place-garn-boduan.html | Garn Boduan",
        "-> place-trerceiri.html | Tre’r Ceiri",
        "Saif eglwys blwyf Aberdaron, eglwys Sant Hywyn, ar y lan islaw’r bryn, man cychwyn croesiad olaf y pererinion i "
        "Enlli. Ymhell cyn i’r saint ddod, bu teuluoedd Mynydd Ystum yn ffermio’r un caeau, yn malu eu grawn ar y copa ac yn "
        "gwylio’r un môr. Castell Odo yw eu cartref, lle bu byw o tua’r chweched ganrif CC i’r canrifoedd Rhufeinig, wedi’i "
        "ffensio, ei gadarnhau, ei dynnu i lawr a’i fyw ynddo eto. Mae’n un o benodau cyntaf hanes hir pobl Llŷn.[[cite:cod-smith,cod-alcock]]",
        "-> person-hywyn.html | Sant Hywyn o Aberdaron",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
