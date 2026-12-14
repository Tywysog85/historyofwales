"""Sudbrook, Gwent: the great promontory fort of the Silures on the Severn shore, at the narrowing of the estuary beside
the Severn Tunnel and the village built for it. A ten-minute hillfort page (batch 1, 14 December 2026); the place id is
"sudbrook", so the page is place-sudbrook.html. The neighbouring royal page place-portskewett.html tells the story of
Harold's hall of 1065; this page is about the fort itself.

Sources read 14 Dec 2026 (prefix sbk-): Coflein (RCAHMW) 94873 Sudbrook coastal promontory fort (RCAHMW 2003, and the
edited text of Toby Driver, The Hillforts of Iron Age Wales, 2023, pp. 289-93), 308285 Sudbrook Village and 43002 the
Severn Railway Tunnel, read in the browser on the PC (the cloud is blocked); V. E. Nash-Williams, "An Early Iron Age
Coastal Camp at Sudbrook, near the Severn Tunnel, Monmouthshire", Archaeologia Cambrensis 94 (1939), pp. 42-79, and his
interim note in vol. 90 (1935), read as Welsh Journals page texts; William Coxe, An Historical Tour in Monmouthshire
(1801), chapter 3, pp. 15-16 (archive.org); W. H. Manning, "Roman Wales: past, present and future", Archaeologia
Cambrensis 164 (2015), pp. 3-4 (ADS PDF); roman-britain.co.uk, Sudbrook Camp; Arthur Bevan, "Sudbrook", Gwent Local
History (Welsh Journals page). Older keys reused: psk-cadw-sudbrook (Cadw MM048) and psk-asc-1065 (src/place_long_palace_
portskewett.py), b3a-guest-silures (Guest, Britannia 2022).
Not used: Nash-Williams's "immigrant B Celts" (house rule: the Britons); the exact distance to Killcrow Hill (Driver and
Manning differ), so the page says only that it lies just to the north.
House rules (EDITORIAL.md): the Silures are Britons; miles and feet; no doubt words, but the questions raised about the
1930s dig are given plainly, as Coflein gives them."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/view/4718179/"

CITES["sbk-cof-fort"] = src(
    "Coflein 94873", "Coflein 94873", "Sudbrook coastal promontory fort, Portskewett (NPRN 94873)",
    "RCAHMW, 24 October 2003; edited text from Toby Driver, The Hillforts of Iron Age Wales (Logaston Press, 2023), pp. 289–93",
    "CBHC, 24 Hydref 2003; testun wedi’i olygu o Toby Driver, The Hillforts of Iron Age Wales (Logaston Press, 2023), tt. 289–93",
    "On a headland at the far south-east point of Wales, one of the more massive coastal promontory forts of the south; "
    "noted in Camden’s Britannia (1637) as compassed with a triple ditch and three ramparts as high as an ordinary house, "
    "in the form of a bow whose string is the sea cliff; at the first narrowing of the estuary, the Roman ferry crossing "
    "between Black Rock and Aust; in the vanguard of Silurian territory, looking across to the Dobunni; an early Roman "
    "marching camp lies just north at Killcrow Hill; a D-shaped space within a 300 m sweep of ramparts, 3.06 ha; the "
    "north-eastern rampart 5.7 m tall; three ramparts on the west, two now on the east, where a middle one was levelled; "
    "overlapping ramparts at the central north gate; much of the interior lost to the sea; spoil from the Severn Tunnel "
    "(1873–86) dumped in the south-east corner, also protecting the church; Nash-Williams’s trenches of 1934–36 showed "
    "gravel and sand layers in the ramparts and deep V-shaped ditches; two house sites in the south-west yielded pottery, "
    "brooches, signs of glass and metal working and Roman coins; occupation from 100 BC, and perhaps a Roman takeover in "
    "the AD 50s or 60s; quern stones and bones of ox, pig and sheep or goat; sporadic later Roman and medieval use; a "
    "Second World War pillbox on the inner western rampart; his trench methods and findings have since been questioned "
    "(Knight 1971; Sell 2001), and the fort would repay fresh investigation.",
    "Ar bentir ym mhen pellaf de-ddwyrain Cymru, un o gaerau pentir arfordirol mwyaf enfawr y de; fe’i nodwyd yn "
    "Britannia Camden (1637) wedi’i amgylchynu gan ffos driphlyg a thri rhagfur cyn uched â thŷ cyffredin, ar ffurf bwa a’r "
    "clogwyn môr yn llinyn iddo; wrth gulhad cyntaf yr aber, croesfan fferi’r Rhufeiniaid rhwng y Graig Ddu ac Aust; ar "
    "flaen tiriogaeth y Silwriaid, yn edrych draw at y Dobwni; mae gwersyll ymdeithio Rhufeinig cynnar ychydig i’r gogledd "
    "ar Killcrow Hill; lle siâp D o fewn tro 300 m o ragfuriau, 3.06 ha; y rhagfur gogledd-ddwyreiniol 5.7 m o uchder; tri "
    "rhagfur ar y gorllewin, dau bellach ar y dwyrain, lle lefelwyd un canol; rhagfuriau’n gorgyffwrdd wrth y porth "
    "gogleddol canolog; collwyd llawer o’r tu mewn i’r môr; gollyngwyd rwbel Twnnel Hafren (1873–86) yn y gornel "
    "dde-ddwyreiniol, gan warchod yr eglwys hefyd; dangosodd ffosydd Nash-Williams yn 1934–36 haenau graean a thywod yn y "
    "rhagfuriau a ffosydd dwfn siâp V; cafwyd o ddau safle tŷ yn y de-orllewin grochenwaith, tlysau, arwyddion gwaith gwydr "
    "a metel a darnau arian Rhufeinig; pobl yno o 100 CC, ac efallai i’r Rhufeiniaid ei chymryd yn y 50au neu’r 60au OC; "
    "meini melin a esgyrn ych, mochyn a dafad neu afr; defnydd achlysurol Rhufeinig diweddarach a chanoloesol; blwch pils o’r "
    "Ail Ryfel Byd ar y rhagfur gorllewinol mewnol; holwyd ei ddulliau a’i ganfyddiadau ers hynny (Knight 1971; Sell 2001), "
    "a byddai’r gaer yn talu am ymchwil newydd.",
    url=_COF + "94873")

CITES["sbk-nw-1939"] = src(
    "Nash-Williams, Arch. Camb. 1939", "Nash-Williams, Arch. Camb. 1939",
    "An Early Iron Age Coastal Camp at Sudbrook, near the Severn Tunnel, Monmouthshire, Archaeologia Cambrensis 94 (1939), pp. 42–79",
    "V. E. Nash-Williams; Welsh Journals, National Library of Wales",
    "V. E. Nash-Williams; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "One of a numerous series of multiple-ramparted cliff camps along the south Wales coast; bow-shaped, the chord the "
    "eroded sea cliff, about 1,130 ft overall, the sides 700 and 660 ft as they survive; trenches were cut along the "
    "rampart in 1914–18 to defend the Severn Tunnel pumping station; the abortive Severn Bridge plan of 1935–36 would have "
    "crossed from Sudbrook; a rampart device met again at Maiden Castle; founded in the first century BC; two hut sites "
    "with lower and upper cobbled floors and thick occupation layers, giving half a dozen bronze brooches of late La Tène "
    "and early Roman types and three Roman coins, of Tiberius, Claudius (an imitation as) and Vespasian (a sestertius of AD "
    "71); pottery of three groups: Glastonbury-type wares of the first century BC, as at Llanmelin, showing close ties with "
    "Somerset; Belgic or imitation-Belgic; and Roman, with amphorae, flagons and a local copy of a Samian cup; spindle "
    "whorls; glass-working and the smelting of bronze and iron; like Lydney and Llanmelin; occupation lasted into the early "
    "second century AD and then came to an abrupt end, the people perhaps moving to Venta Silurum (Caerwent); a thick "
    "medieval layer of the 1100s and 1200s near the church.",
    "Un o gyfres niferus o wersylloedd clogwyn aml-ragfur ar hyd arfordir de Cymru; ar ffurf bwa, a’r clogwyn môr "
    "erydog yn llinyn iddo, tua 1,130 troedfedd i gyd, a’r ochrau’n 700 a 660 troedfedd fel y maent heddiw; torrwyd ffosydd "
    "ar hyd y rhagfur yn 1914–18 i amddiffyn gorsaf bwmpio Twnnel Hafren; byddai cynllun ofer Pont Hafren 1935–36 wedi "
    "croesi o Sudbrook; dyfais rhagfur a welir eto ym Maiden Castle; fe’i sefydlwyd yn y ganrif gyntaf CC; dau safle cwt "
    "â lloriau cerrig crynion isaf ac uchaf a haenau byw trwchus, a roddodd hanner dwsin o dlysau efydd o fathau La Tène "
    "diweddar a Rhufeinig cynnar a thri darn arian Rhufeinig, o Tiberius, Claudius (as ffug) a Vespasian (sestertius o 71 "
    "OC); crochenwaith o dri grŵp: nwyddau math Glastonbury o’r ganrif gyntaf CC, fel yn Llanmelin, yn dangos cysylltiad "
    "agos â Gwlad yr Haf; Belgaidd neu ffug-Felgaidd; a Rhufeinig, gydag amfforâu, fflagonau a chopi lleol o gwpan Samaidd; "
    "troellau gwerthyd; gwaith gwydr a mwyndoddi efydd a haearn; fel Lydney a Llanmelin; parhaodd y byw i ddechrau’r ail "
    "ganrif OC ac yna daeth i ben yn sydyn, a’r bobl efallai’n symud i Venta Silurum (Caer-went); haen ganoloesol drwchus "
    "o’r 1100au a’r 1200au ger yr eglwys.",
    url=_WJ + "4738579/83")

CITES["sbk-nw-1935"] = src(
    "Nash-Williams, Arch. Camb. 1935", "Nash-Williams, Arch. Camb. 1935",
    "An Early Iron Age Coastal Camp at Sudbrook, Portskewett, Monmouthshire (interim note), Archaeologia Cambrensis 90 (1935)",
    "V. E. Nash-Williams; Welsh Journals, National Library of Wales",
    "V. E. Nash-Williams; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The rampart near the gate faced with stone revetment walls, and, where the local stone was not stable enough, "
    "supported by timbering whose post holes were found; the gate was double, hung in two halves; the camp served traffic "
    "on the cross-channel route and stayed in full occupation until the final Roman conquest of south Wales, when perhaps "
    "its people were moved to the new Roman town of Venta Silurum at Caerwent, two and a half miles to the north-west.",
    "Wynebwyd y rhagfur ger y porth â waliau cynnal o gerrig, a lle nad oedd y garreg leol yn ddigon sefydlog, fe’i "
    "cynhaliwyd gan waith coed y cafwyd tyllau ei byst; roedd y porth yn ddwbl, wedi’i hongian yn ddau hanner; "
    "gwasanaethai’r gwersyll y drafnidiaeth ar y llwybr dros y môr ac arhosodd yn llawn pobl hyd goncwest derfynol de "
    "Cymru gan Rufain, pan symudwyd ei phobl efallai i dref Rufeinig newydd Venta Silurum yng Nghaer-went, dwy filltir a "
    "hanner i’r gogledd-orllewin.",
    url=_WJ + "4736781/188")

CITES["sbk-coxe"] = src(
    "Coxe, Tour in Monmouthshire (1801)", "Coxe, Tour in Monmouthshire (1801)",
    "An Historical Tour in Monmouthshire, chapter 3, ‘Sudbrook encampment, chapel, Portscwit’, pp. 15–16",
    "William Coxe, London, T. Cadell and W. Davies, 1801", "William Coxe, Llundain, T. Cadell a W. Davies, 1801",
    "West of the New Passage inn, by the ruins of Sudbrook or Trinity chapel, an entrenchment on the edge of a sheer cliff, "
    "shaped like a stretched bow with the coast as its string; a triple rampart and two ditches, the inner rampart not less "
    "than twenty feet high; heaps of stones and courses of large uncemented stones at its seaward ends; the great entrance "
    "on the north; the chord about 200 yards; once a peninsula above the Caldicot Level, half of it thought destroyed by "
    "the sea; Harris’s account of a square Roman fort is wrong, and the Roman claim rested on it and on one large coin of "
    "Elaia struck for Severus, shown by Bishop Francis of Llandaff; local farmers knew of no Roman finds; it was held to have "
    "been occupied, if not built, by Harold in his invasion of Gwent; within living memory service was held in the chapel, "
    "and a labourer had been a pall-bearer there forty years before.",
    "I’r gorllewin o dafarn y New Passage, wrth adfeilion capel Sudbrook neu’r Drindod, gwrthglawdd ar ymyl clogwyn serth, "
    "ar ffurf bwa wedi’i dynnu a’r arfordir yn llinyn iddo; rhagfur triphlyg a dwy ffos, y rhagfur mewnol heb fod yn llai "
    "nag ugain troedfedd o uchder; tomenni o gerrig a rhesi o gerrig mawr heb forter yn ei bennau tua’r môr; y brif fynedfa "
    "ar y gogledd; y llinyn tua 200 llath; penrhyn unwaith uwchben Gwastadedd Cil-y-coed, a chredid i’r môr ddinistrio ei "
    "hanner; mae disgrifiad Harris o gaer Rufeinig sgwâr yn anghywir, ac roedd yr honiad Rhufeinig yn pwyso arno ac ar un "
    "darn arian mawr o Elaia a drawyd i Severus, a ddangoswyd gan yr Esgob Francis o Landaf; ni wyddai ffermwyr lleol am "
    "ddim Rhufeinig; dywedid i Harold ei meddiannu, os nad ei chodi, wrth ymosod ar Went; o fewn cof cynhaliwyd "
    "gwasanaethau yn y capel, a bu llafurwr yn cludo arch yno ddeugain mlynedd ynghynt.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["sbk-manning"] = src(
    "Manning, Arch. Camb. 2015", "Manning, Arch. Camb. 2015",
    "Roman Wales: past, present and future (presidential address), Archaeologia Cambrensis 164 (2015), pp. 1–24",
    "W. H. Manning; Archaeology Data Service", "W. H. Manning; Archaeology Data Service",
    "The Roman reoccupation of the Iron Age coastal fort at Sudbrook, now in the shadow of the second Severn Bridge, which "
    "almost certainly controlled the western end of a ferry crossing of the Severn, confirms Roman maritime activity in the "
    "estuary in the conquest period; a small marching camp was found in 2013 at Killcrow Hill, east of Caerwent and north "
    "of Sudbrook.",
    "Mae’r Rhufeiniaid yn ailfeddiannu caer arfordirol Oes yr Haearn yn Sudbrook, yng nghysgod ail Bont Hafren heddiw, a "
    "reolai bron yn sicr ben gorllewinol croesfan fferi dros Hafren, yn cadarnhau gweithgarwch morwrol Rhufeinig yn yr aber "
    "adeg y goncwest; cafwyd gwersyll ymdeithio bach yn 2013 ar Killcrow Hill, i’r dwyrain o Gaer-went ac i’r gogledd o "
    "Sudbrook.",
    url="https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-3493-1/dissemination/164-2015/01-ArchCamb164-Manning-001-024.pdf")

CITES["sbk-cof-village"] = src(
    "Coflein 308285, 43002", "Coflein 308285, 43002",
    "Sudbrook Village (NPRN 308285) and the Severn Railway Tunnel (NPRN 43002)",
    "RCAHMW: B. A. Malaws and C. Parry, 2011; B. A. Malaws, 2003", "CBHC: B. A. Malaws a C. Parry, 2011; B. A. Malaws, 2003",
    "Sudbrook was built as a model village in 1873–86 by Thomas Walker, contractor for the Severn Tunnel, for his workmen "
    "and later railway staff: Black Rock cottages in 1877, the Terrace in 1882, Marine Terrace in 1884; nine brick terraces "
    "and one of concrete blocks; a school, post office and infirmary; the pump house held six Cornish beam engines to pump "
    "20 million gallons a day from the Great Spring; steam was withdrawn in 1964; shipbuilding slipways east of the village; "
    "the New Passage ferry a mile east preceded the tunnel. The tunnel, the longest main line railway tunnel in Britain, "
    "was begun in 1873 and opened in 1886, running between Caldicot and Pilning.",
    "Codwyd Sudbrook yn bentref model yn 1873–86 gan Thomas Walker, contractwr Twnnel Hafren, i’w weithwyr ac yn "
    "ddiweddarach i staff y rheilffordd: bythynnod y Graig Ddu yn 1877, y Teras yn 1882, Marine Terrace yn 1884; naw teras "
    "o frics ac un o flociau concrit; ysgol, swyddfa bost ac ysbyty bach; daliai’r tŷ pwmp chwe pheiriant trawst Cernywaidd "
    "i bwmpio 20 miliwn galwyn y dydd o’r Ffynnon Fawr; daeth yr ager i ben yn 1964; llithrfeydd adeiladu llongau i’r "
    "dwyrain o’r pentref; daeth fferi’r New Passage filltir i’r dwyrain cyn y twnnel. Dechreuwyd y twnnel, y twnnel "
    "rheilffordd prif lein hiraf ym Mhrydain, yn 1873 a’i agor yn 1886, gan redeg rhwng Cil-y-coed a Pilning.",
    url=_COF + "308285")

CITES["sbk-rb"] = src(
    "Roman Britain: Sudbrook Camp", "Roman Britain: Sudbrook Camp", "Sudbrook Camp", "roman-britain.co.uk", "roman-britain.co.uk",
    "The inner rampart about 6 m high, enclosing an interior now used as a football pitch; on the north-west two further "
    "banks with ditches between, the outer ditch mostly under the fence of the paper mill; the outer bank up to 2.5 m high, "
    "the middle about 1 m; the entrance on the north-east; finds suggest occupation from the second century BC to the "
    "second century AD, with tentative evidence that the Roman army held the fort about AD 50, possibly to guard the "
    "Severn crossing.",
    "Y rhagfur mewnol tua 6 m o uchder, yn amgáu tu mewn a ddefnyddir heddiw yn gae pêl-droed; ar y gogledd-orllewin dau "
    "glawdd arall a ffosydd rhyngddynt, y ffos allanol gan mwyaf dan ffens y felin bapur; y clawdd allanol hyd at 2.5 m o "
    "uchder, y canol tua 1 m; y fynedfa ar y gogledd-ddwyrain; dengys y darganfyddiadau fywyd o’r ail ganrif CC i’r ail "
    "ganrif OC, gydag arwyddion petrus i’r fyddin Rufeinig ddal y gaer tua 50 OC, efallai i warchod croesfan Hafren.",
    url="https://www.roman-britain.co.uk/places/sudbrook-camp")

CITES["sbk-bevan"] = src(
    "Bevan, Gwent Local History", "Bevan, Gwent Local History", "Sudbrook",
    "Arthur Bevan, Gwent Local History; Welsh Journals, National Library of Wales",
    "Arthur Bevan, Gwent Local History; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The present village was built to house the workers and their families who came to build the Severn Tunnel, completed "
    "in 1886; the plan of the village in 1884 marks ‘Remains of Roman Camp’; except for Marine Terrace the village was "
    "finished by 1884, Marine Terrace later rising where the miners’ cabin and blacksmith’s shop had stood.",
    "Codwyd y pentref presennol i gartrefu’r gweithwyr a’u teuluoedd a ddaeth i adeiladu Twnnel Hafren, a orffennwyd yn "
    "1886; mae cynllun y pentref yn 1884 yn nodi ‘Remains of Roman Camp’; ac eithrio Marine Terrace roedd y pentref wedi’i "
    "orffen erbyn 1884, a chododd Marine Terrace yn ddiweddarach lle bu caban y glowyr a gweithdy’r gof.",
    url="https://journals.library.wales/view/1337678/1338124/41")

LONG["sudbrook"] = dict(
    en=[
        "At the far south-eastern point of Wales, where the Severn first narrows between the two shores, a low headland of "
        "sandstone juts into the estuary at Sudbrook. On it stands one of the most massive coastal forts in the south of the "
        "country: a great bow of earthen ramparts with the sea cliff for its string, built by the Silures, the Britons of "
        "Gwent, to command the crossing into their land.[[cite:sbk-cof-fort]] Today the fort sits between the Second Severn "
        "Crossing on one side and, on the other, the village that was built for the men who dug the Severn Tunnel. This page "
        "tells its story, from the first century BC to the railway age.",
        "|| Where | Sudbrook, near Portskewett and Caldicot, on the Severn shore of Gwent (old Monmouthshire)[[cite:sbk-cof-fort]]",
        "|| The fort | A bow of up to four ramparts round about 7½ acres, the sea cliff on the south[[cite:sbk-cof-fort]]",
        "|| Great rampart | The inner bank still about 19 to 20 feet high[[cite:sbk-cof-fort,psk-cadw-sudbrook]]",
        "|| Its people | The Silures, from the first century BC[[cite:sbk-nw-1939,b3a-guest-silures]]",
        "|| Dug | By V. E. Nash-Williams, 1934 to 1936; report 1939[[cite:sbk-cof-fort,sbk-nw-1939]]",
        "|| Scheduled | 1934, with the ruined Holy Trinity church[[cite:psk-cadw-sudbrook]]",
        "## A Fort at the Gate of Wales",
        "Sudbrook was built where it is because of the river. Between the Usk and the Wye the coast of Gwent is a long, "
        "low line of saltmarsh, the Gwent Levels; at Sudbrook the ground rises a little and pushes out into the water, at "
        "the first place where the estuary narrows. It became the key crossing point of the Severn: in Roman times the "
        "ferry ran between Black Rock, beside the fort, and Aust on the English shore.[[cite:sbk-cof-fort]] Nash-Williams "
        "called it the direct sea-crossing from England and the natural land-route into south Wales.[[cite:sbk-nw-1939]]",
        "The fort stood in the very front of Silurian territory, looking boldly across the water to the lands of the "
        "Dobunni on the far shore.[[cite:sbk-cof-fort]] Every trader, every traveller and every army coming into Gwent by "
        "the short crossing had to pass beneath its ramparts. The same line has drawn every age since: the old "
        "ferries, the Severn Tunnel, a bridge planned in the 1930s and the great bridges of today all cross here, within "
        "sight of the fort.[[cite:sbk-nw-1939,sbk-cof-village]]",
        "## The Shape of the Fort",
        "The fort is shaped like a drawn bow. Its string is the cliff above the Severn, and its arc is a sweep of banks and "
        "ditches about 330 yards long, enclosing a D-shaped space of some seven and a half acres.[[cite:sbk-cof-fort]] When "
        "Nash-Williams measured it, the cliff side ran about 1,130 feet overall, and the two flattened sides of the bow, as "
        "they then survived, 700 and 660 feet.[[cite:sbk-nw-1939]] The inner rampart is the giant: on the north-east, "
        "between the fort and the village, it still stands about 19 feet tall, and the level ground inside it is now a "
        "football pitch.[[cite:sbk-cof-fort,sbk-rb]]",
        "On the west, three ramparts still stand one behind another; on the east only two remain, because the middle one was "
        "levelled long ago. Outside the great inner bank on the north-west, the middle bank is about three feet high and the "
        "outer one up to eight, with ditches about ten feet wide between them.[[cite:sbk-cof-fort,sbk-rb]] Houses have taken "
        "part of the northern defences, but enough survives at the gate, in the middle of the northern side, to show that "
        "the ramparts overlapped there, so that anyone coming in had to walk a winding path under the eyes of the defenders, "
        "slowed, confused and impressed.[[cite:sbk-cof-fort]]",
        "The south side needed no rampart, because the cliff defended it. That cliff is soft and eroding on the east, though "
        "firmer rock holds it on the west, and a large part of the inside of the fort has surely gone into the Severn over "
        "two thousand years, perhaps with gateways that once ran between the ends of the ramparts and the cliff edge.[[cite:sbk-cof-fort]] "
        "Coxe was told about 1800 that half the camp had been destroyed by the sea, and that the waves had carried off part of "
        "the churchyard as well.[[cite:sbk-coxe]]",
        "## What the Old Writers Saw",
        "William Camden noticed the fort in his Britannia of 1637: an old fortification compassed with a triple ditch and "
        "three ramparts as high as an ordinary house, cast in the form of a bow whose string is the sea cliff.[[cite:sbk-cof-fort]] "
        "William Coxe walked round it about 1800 and found the same: a triple rampart and two ditches, the inner rampart not "
        "less than twenty feet high, the great entrance on the north, and at the two seaward ends heaps of stones and courses "
        "of large stones laid without mortar, which he took for the remains of ancient buildings.[[cite:sbk-coxe]]",
        "Coxe was a careful man, and he set out to correct the writers before him. An earlier antiquary named Harris had "
        "described Sudbrook as a square Roman fort with the church in the middle, and others had copied him without ever "
        "seeing the place. The Roman claim rested on that account and on one great copper coin, struck by the city of Elaia "
        "in Asia Minor in honour of the emperor Severus, which Bishop Francis of Llandaff had shown to an earlier writer. But Coxe asked "
        "the farmers and labourers round about, and none of them knew of any coins or Roman things found in their "
        "lifetime.[[cite:sbk-coxe]] The answer to the question of who built Sudbrook had to wait for the spade.",
        "## Nash-Williams Digs Sudbrook",
        "The fort was scheduled as an ancient monument in 1934, and in the same year Victor Erle Nash-Williams began to dig it.[[cite:psk-cadw-sudbrook,sbk-cof-fort]] He worked for three seasons, to 1936, and "
        "as was the method of the time his trenches were on a military scale, great sections cut through the north-western "
        "and north-eastern defences by teams of workmen.[[cite:sbk-cof-fort]] He had already dug the fort of Llanmelin above "
        "Caerwent, and his report set the two forts side by side.[[cite:sbk-nw-1939]]",
        "His sections showed that the ramparts were carefully built, with layers of gravel and sand to steady them, and that "
        "the ditches between them had been V-shaped and far deeper than they look today.[[cite:sbk-cof-fort]] The great inner "
        "rampart had been raised in four phases, with walls of stone facing its inner edge.[[cite:psk-cadw-sudbrook]] Near "
        "the gate, where the local stone was not firm enough for a dry wall, the bank had been held up by timbering, and he "
        "found the holes of its main posts. The gate itself was double, hung in two halves.[[cite:sbk-nw-1935]] One feature "
        "of the inner rampart he met again in Britain, on a grander scale, at Maiden Castle in Dorset, where it was "
        "also used to steepen the face of the innermost bank.[[cite:sbk-nw-1939]]",
        "## The Houses Inside",
        "Inside the fort, in the south-western corner, Nash-Williams opened two house sites. Each had two floors of laid "
        "cobbles, one above the other, buried under thick layers of the debris of daily life.[[cite:sbk-nw-1939]] Here the "
        "people of Sudbrook had lived for two hundred years and more. Quern stones for grinding grain, and the bones of oxen, "
        "pigs and sheep or goats, show a thriving farm economy of fields and herds supporting the fort.[[cite:sbk-cof-fort]] "
        "Spindle whorls of stone and of reused pottery show the spinning of wool.[[cite:sbk-nw-1939]]",
        "They were craftsmen too. Scraps of glass slag and iron clinker in the floors showed that glass was made and iron "
        "worked on the spot, and Nash-Williams found signs of the smelting of bronze as well.[[cite:sbk-nw-1939]] Half a "
        "dozen bronze brooches came out of the floors, of the late La Tène style worn across Iron Age Britain and of early "
        "Roman types. One of them was of a kind found at the famous lake village of Glastonbury in Somerset, and may be "
        "older than the Roman conquest.[[cite:sbk-nw-1939]]",
        "## Pottery From Across the Water",
        "The pottery told the clearest story. The oldest was hand-made ware of the Glastonbury type, decorated with bands of "
        "scored lattice, which belongs to the first century BC. The same ware was found at Llanmelin, and Nash-Williams saw in "
        "it the close ties between south Wales and Somerset at that time: the Severn was not a barrier but a road, and the "
        "people of the two shores traded and talked across it.[[cite:sbk-nw-1939]] From the dates of this pottery he set the "
        "founding of the fort in the first century BC, and the modern view agrees, placing the first occupation from about "
        "100 BC.[[cite:sbk-nw-1939,sbk-cof-fort]]",
        "Above it came wheel-made jars and urns of the Belgic kind, many showing Roman influence, and then plainly Roman "
        "wares: pieces of amphorae, the great jars that carried wine and oil across the Roman world, flagons, and a local "
        "copy of a red Samian cup of a form that went out of fashion soon after the reign of Claudius.[[cite:sbk-nw-1939]] "
        "Three Roman coins lay in the floors: one of Tiberius, an imitation copper as of Claudius showing Minerva fighting, "
        "and a sestertius of Vespasian of AD 71, probably from the mint of Lugdunum, which was hardly worn when it was "
        "lost.[[cite:sbk-nw-1939]]",
        "## Sudbrook and Rome",
        "The Roman finds raised the great question of Sudbrook: what happened when the legions came? The Silures met the Roman "
        "army as early as AD 47 or 48 and fought it for a generation, until Frontinus subdued them in the 70s.[[cite:b3a-guest-silures]] "
        "Sudbrook, at the crossing, stood in the middle of that war. An early Roman marching camp has been found just to the "
        "north, at Killcrow Hill, showing that the fort lay in the heart of contested ground.[[cite:sbk-cof-fort,sbk-manning]]",
        "The finds suggest that the Romans took the fort over soon after the conquest, in the AD 50s or 60s.[[cite:sbk-cof-fort]] "
        "William Manning, the historian of Roman Wales, saw in Sudbrook the Roman reoccupation of an Iron Age coastal fort that "
        "almost certainly controlled the western end of a ferry across the Severn, and proof of Roman shipping in the estuary in "
        "the years of the conquest.[[cite:sbk-manning]] The Britons had chosen this headland because it held the crossing; the "
        "Romans took it for exactly the same reason.",
        "## The End of the Fort, and Some Questions",
        "Nash-Williams wrote a dramatic ending. In his first note of 1935 he said the camp stayed in full occupation until "
        "the final conquest of south Wales, and that its people were then perhaps moved to the new Roman town of Venta "
        "Silurum at Caerwent, two and a half miles to the north-west.[[cite:sbk-nw-1935]] In his full report of 1939 he set "
        "the end in the early second century AD: life at Sudbrook came to an abrupt end, the people perhaps going to "
        "Caerwent, and the camp lay empty through the Roman centuries except for the occasional squatter.[[cite:sbk-nw-1939]] "
        "Caerwent became the town of the Silures, with its own council and, about AD 115 to 120, its own forum.[[cite:b3a-guest-silures]]",
        "Later archaeologists have looked again. His great trenches and the lack of detailed plans have been questioned, and "
        "so has the reading of where his finds lay; the Royal Commission records that the fort was used now and then in the "
        "later Roman period too.[[cite:sbk-cof-fort]] Coflein’s verdict is that Sudbrook would repay fresh investigation with "
        "modern methods, and could tell a new story of coastal trade before Rome and of the Roman campaigns in south "
        "Wales.[[cite:sbk-cof-fort]]",
        "## Holy Trinity and the Medieval Village",
        "Sudbrook woke again in the Middle Ages. Nash-Williams found a thick layer of medieval occupation over the levelled "
        "outer defences at the south-east corner, near the church, from the 1100s and 1200s, and believed the church was "
        "founded as part of the same growth.[[cite:sbk-nw-1939]] The ruined church of the Holy Trinity, of large dressed "
        "blocks of the local Sudbrook sandstone, has a chancel arch of about 1200 and a trefoil-headed lancet window of the "
        "later 1200s or the 1300s. It served the hamlet of Sudbrook, was still in use in 1560 and was decayed by 1755.[[cite:psk-cadw-sudbrook]] "
        "Coxe met a labourer at the ruin who had carried a coffin to a burial there forty years before.[[cite:sbk-coxe]]",
        "In 1065 Harold Godwinson built a hunting hall at Portskewett, close by, for King Edward, and Caradog ap Gruffudd of "
        "Gwent came and tore it down.[[cite:psk-asc-1065]] Coxe recorded the tradition that Harold had held the old camp at "
        "Sudbrook too, during his invasion of Gwent.[[cite:sbk-coxe]] That story belongs to the page on Portskewett, but it "
        "shows again that whoever wanted Gwent came by this shore.",
        "## The Severn Tunnel Village",
        "The modern village of Sudbrook was born with the Severn Tunnel. Work began in 1873, and when the tunnel opened in "
        "1886 it was the longest main line railway tunnel in Britain, running more than four miles under the estuary from "
        "the Welsh shore to Pilning.[[cite:sbk-cof-village]] Its contractor, Thomas Walker, built Sudbrook as a model village "
        "for his workmen: Black Rock cottages first, in 1877, then the Terrace in 1882 and Marine Terrace in 1884, with a "
        "school, a post office and an infirmary.[[cite:sbk-cof-village]] The plan of the village drawn in 1884 marks the fort "
        "as the ‘Remains of Roman Camp’.[[cite:sbk-bevan]]",
        "The tunnel had to be pumped dry for ever, because it had struck the Great Spring. The pump house beside the fort held "
        "six Cornish beam engines that lifted 20 million gallons of water a day, until steam was retired in 1964.[[cite:sbk-cof-village]] "
        "Spoil from the tunnel was dumped in the south-east corner of the fort, and so, by chance, the railway builders shored up "
        "the eroding cliff and saved the ruins of Holy Trinity from falling into the sea.[[cite:sbk-cof-fort]]",
        "The fort was a fortress again in the two world wars. In 1914 to 1918 trenches were cut along the top of the great "
        "rampart to defend the tunnel pumping station, and in the Second World War a small concrete pillbox was set on the "
        "inner western rampart.[[cite:sbk-nw-1939,sbk-cof-fort]] Two thousand years after the Silures, soldiers once more "
        "stood on these banks to guard the crossing of the Severn.",
        "## Visiting Sudbrook",
        "The fort lies at the southern end of Sudbrook village, and the Wales Coast Path runs along the shore beside it, with "
        "wide views across the estuary to the Gloucestershire shore and along to the great bridges. The inner rampart curves "
        "round the playing field, and the ruined church stands at the south-east corner. The fort and the church are a "
        "scheduled monument, so please treat the banks with care.[[cite:psk-cadw-sudbrook]]",
        "Sudbrook holds the crossing of the Severn, and it always has. The Silures raised their great bow of ramparts here in "
        "the first century BC, traded across the water with Somerset, made glass and worked iron in their cobbled houses, and "
        "faced the legions at the gate of their land. Rome took the headland for the same reason they had chosen it; the "
        "Middle Ages built a church inside it; the Victorians drove the railway beneath it; and the soldiers of two world "
        "wars dug into its rampart. The great bank still stands nearly twenty feet high over the playing field, the first "
        "fort of Wales for anyone who crosses from the east.",
        "-> place-portskewett.html | Portskewett: Harold’s hall and King Caradog ap Gruffudd",
        "-> place-caerwent.html | Caerwent: Venta Silurum, the town of the Silures",
        "-> place-llanmelin.html | Llanmelin Wood: the fort above Caerwent",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> place-chepstow.html | Chepstow: the castle on the Wye",
    ],
    cy=[
        "Ym mhen pellaf de-ddwyrain Cymru, lle mae Hafren yn culhau gyntaf rhwng y ddwy lan, mae pentir isel o dywodfaen yn "
        "ymwthio i’r aber yn Sudbrook. Arno saif un o gaerau arfordirol mwyaf enfawr de’r wlad: bwa mawr o ragfuriau pridd a’r "
        "clogwyn môr yn llinyn iddo, a godwyd gan y Silwriaid, Brythoniaid Gwent, i reoli’r groesfan i’w gwlad.[[cite:sbk-cof-fort]] "
        "Heddiw saif y gaer rhwng Ail Groesfan Hafren ar un ochr ac, ar y llall, y pentref a godwyd i’r dynion a gloddiodd "
        "Dwnnel Hafren. Mae’r dudalen hon yn adrodd ei hanes, o’r ganrif gyntaf CC hyd oes y rheilffordd.",
        "|| Ble | Sudbrook, ger Porth Ysgewin a Chil-y-coed, ar lan Hafren yng Ngwent (hen Sir Fynwy)[[cite:sbk-cof-fort]]",
        "|| Y gaer | Bwa o hyd at bedwar rhagfur o gwmpas tua 7½ erw, a’r clogwyn môr ar y de[[cite:sbk-cof-fort]]",
        "|| Y rhagfur mawr | Y clawdd mewnol yn dal tua 19 i 20 troedfedd o uchder[[cite:sbk-cof-fort,psk-cadw-sudbrook]]",
        "|| Ei phobl | Y Silwriaid, o’r ganrif gyntaf CC[[cite:sbk-nw-1939,b3a-guest-silures]]",
        "|| Cloddiwyd | Gan V. E. Nash-Williams, 1934 i 1936; adroddiad 1939[[cite:sbk-cof-fort,sbk-nw-1939]]",
        "|| Cofrestrwyd | 1934, gydag eglwys adfeiliedig y Drindod Sanctaidd[[cite:psk-cadw-sudbrook]]",
        "## Caer wrth Borth Cymru",
        "Codwyd Sudbrook lle mae oherwydd yr afon. Rhwng Wysg a Gwy mae arfordir Gwent yn llinell hir, isel o forfa heli, "
        "Gwastadeddau Gwent; yn Sudbrook mae’r tir yn codi ychydig ac yn gwthio allan i’r dŵr, yn y lle cyntaf y mae’r aber "
        "yn culhau. Daeth yn brif groesfan Hafren: yn oes y Rhufeiniaid rhedai’r fferi rhwng y Graig Ddu, wrth ymyl y gaer, ac "
        "Aust ar y lan Seisnig.[[cite:sbk-cof-fort]] Galwodd Nash-Williams hi’n groesfan uniongyrchol dros y môr o Loegr ac yn "
        "ffordd naturiol dros y tir i dde Cymru.[[cite:sbk-nw-1939]]",
        "Safai’r gaer ar flaen tiriogaeth y Silwriaid, yn edrych yn hy dros y dŵr at diroedd y Dobwni ar y lan bellaf.[[cite:sbk-cof-fort]] "
        "Rhaid oedd i bob masnachwr, pob teithiwr a phob byddin a ddeuai i Went ar hyd y groesfan fer fynd heibio dan ei "
        "rhagfuriau. Mae’r un llinell wedi denu pob oes ers hynny: yr hen fferïau, Twnnel Hafren, pont a "
        "gynlluniwyd yn y 1930au a phontydd mawr heddiw, maent oll yn croesi yma, o fewn golwg y gaer.[[cite:sbk-nw-1939,sbk-cof-village]]",
        "## Ffurf y Gaer",
        "Mae’r gaer ar ffurf bwa wedi’i dynnu. Ei linyn yw’r clogwyn uwchben Hafren, a’i fwa yw tro o gloddiau a ffosydd tua "
        "330 llath o hyd, yn amgáu lle siâp D o ryw saith erw a hanner.[[cite:sbk-cof-fort]] Pan fesurodd Nash-Williams hi, "
        "rhedai ochr y clogwyn tua 1,130 troedfedd i gyd, a dwy ochr wastad y bwa, fel yr oeddynt wedi goroesi bryd hynny, 700 "
        "a 660 troedfedd.[[cite:sbk-nw-1939]] Y rhagfur mewnol yw’r cawr: ar y gogledd-ddwyrain, rhwng y gaer a’r pentref, "
        "mae’n dal i sefyll tua 19 troedfedd o uchder, a’r tir gwastad y tu mewn iddo yn gae pêl-droed heddiw.[[cite:sbk-cof-fort,sbk-rb]]",
        "Ar y gorllewin, mae tri rhagfur yn dal i sefyll y naill y tu ôl i’r llall; ar y dwyrain dau yn unig sydd ar ôl, "
        "oherwydd lefelwyd yr un canol amser maith yn ôl. Y tu allan i’r clawdd mewnol mawr ar y gogledd-orllewin, mae’r "
        "clawdd canol tua thair troedfedd o uchder a’r un allanol hyd at wyth, a ffosydd tua deg troedfedd o led "
        "rhyngddynt.[[cite:sbk-cof-fort,sbk-rb]] Cymerodd tai ran o’r amddiffynfeydd gogleddol, ond erys digon wrth y porth, "
        "yng nghanol yr ochr ogleddol, i ddangos bod y rhagfuriau’n gorgyffwrdd yno, fel bod rhaid i bwy bynnag a ddeuai i "
        "mewn gerdded llwybr troellog dan lygaid yr amddiffynwyr, wedi’u harafu, eu drysu a’u syfrdanu.[[cite:sbk-cof-fort]]",
        "Nid oedd angen rhagfur ar yr ochr ddeheuol, oherwydd y clogwyn a’i hamddiffynnai. Mae’r clogwyn hwnnw’n feddal ac yn "
        "erydu ar y dwyrain, er bod craig gadarnach yn ei ddal ar y gorllewin, ac mae’n sicr i ran fawr o du mewn y gaer fynd "
        "i Hafren dros ddwy fil o flynyddoedd, efallai gyda pyrth a redai unwaith rhwng pennau’r rhagfuriau ac ymyl y "
        "clogwyn.[[cite:sbk-cof-fort]] Dywedwyd wrth Coxe tua 1800 i’r môr ddinistrio hanner y gwersyll, ac i’r tonnau gludo "
        "rhan o’r fynwent ymaith hefyd.[[cite:sbk-coxe]]",
        "## Yr Hyn a Welodd yr Hen Awduron",
        "Sylwodd William Camden ar y gaer yn ei Britannia yn 1637: hen amddiffynfa wedi’i hamgylchynu gan ffos driphlyg a "
        "thri rhagfur cyn uched â thŷ cyffredin, wedi’i bwrw ar ffurf bwa a’r clogwyn môr yn llinyn iddo.[[cite:sbk-cof-fort]] "
        "Cerddodd William Coxe o’i chwmpas tua 1800 a chael yr un peth: rhagfur triphlyg a dwy ffos, y rhagfur mewnol heb fod "
        "yn llai nag ugain troedfedd o uchder, y brif fynedfa ar y gogledd, ac yn y ddau ben tua’r môr domenni o gerrig a "
        "rhesi o gerrig mawr wedi’u gosod heb forter, a gymerodd ef yn weddillion hen adeiladau.[[cite:sbk-coxe]]",
        "Gŵr gofalus oedd Coxe, a cheisiodd gywiro’r awduron o’i flaen. Roedd hynafiaethydd cynharach o’r enw Harris wedi "
        "disgrifio Sudbrook fel caer Rufeinig sgwâr a’r eglwys yn ei chanol, ac roedd eraill wedi’i gopïo heb weld y lle "
        "erioed. Pwysai’r honiad Rhufeinig ar y disgrifiad hwnnw ac ar un darn arian copr mawr, a drawyd gan ddinas Elaia yn "
        "Asia Leiaf er anrhydedd i’r ymerawdwr Severus, a ddangosodd yr Esgob Francis o Landaf i awdur cynharach. Ond holodd Coxe "
        "ffermwyr a llafurwyr y cylch, ac ni wyddai’r un ohonynt am ddarnau arian na phethau Rhufeinig a gafwyd yn eu "
        "hoes.[[cite:sbk-coxe]] Rhaid oedd i’r ateb i’r cwestiwn pwy a gododd Sudbrook aros am y rhaw.",
        "## Nash-Williams yn Cloddio Sudbrook",
        "Cofrestrwyd y gaer yn heneb yn 1934, ac yn yr un flwyddyn dechreuodd Victor Erle Nash-Williams ei "
        "chloddio.[[cite:psk-cadw-sudbrook,sbk-cof-fort]] Gweithiodd am dri thymor, hyd 1936, ac fel "
        "oedd dull yr oes roedd ei ffosydd ar raddfa filwrol, trychiadau mawr wedi’u torri drwy’r amddiffynfeydd "
        "gogledd-orllewinol a gogledd-ddwyreiniol gan dimau o weithwyr.[[cite:sbk-cof-fort]] Roedd eisoes wedi cloddio caer "
        "Llanmelin uwchben Caer-went, a gosododd ei adroddiad y ddwy gaer ochr yn ochr.[[cite:sbk-nw-1939]]",
        "Dangosodd ei drychiadau fod y rhagfuriau wedi’u codi’n ofalus, gyda haenau o raean a thywod i’w sadio, a bod y "
        "ffosydd rhyngddynt wedi bod ar ffurf V ac yn llawer dyfnach nag y maent yn edrych heddiw.[[cite:sbk-cof-fort]] Codwyd "
        "y rhagfur mewnol mawr mewn pedwar cyfnod, gyda waliau cerrig yn wynebu ei ymyl mewnol.[[cite:psk-cadw-sudbrook]] Ger "
        "y porth, lle nad oedd y garreg leol yn ddigon cadarn i wal sych, daliwyd y clawdd i fyny gan waith coed, a chafodd "
        "dyllau ei brif byst. Roedd y porth ei hun yn ddwbl, wedi’i hongian yn ddau hanner.[[cite:sbk-nw-1935]] Un nodwedd o’r "
        "rhagfur mewnol a welodd eto ym Mhrydain, ar raddfa fwy, ym Maiden Castle yn Dorset, lle defnyddiwyd hi hefyd "
        "i serthu wyneb y clawdd mwyaf mewnol.[[cite:sbk-nw-1939]]",
        "## Y Tai y Tu Mewn",
        "Y tu mewn i’r gaer, yn y gornel dde-orllewinol, agorodd Nash-Williams ddau safle tŷ. Roedd gan bob un ddau lawr o "
        "gerrig crynion wedi’u gosod, y naill uwchben y llall, wedi’u claddu dan haenau trwchus o weddillion bywyd bob "
        "dydd.[[cite:sbk-nw-1939]] Yma bu pobl Sudbrook yn byw am ddau gan mlynedd a mwy. Dengys meini melin i falu grawn, ac "
        "esgyrn ychen, moch a defaid neu eifr, economi ffermio lewyrchus o gaeau a gyrroedd yn cynnal y gaer.[[cite:sbk-cof-fort]] "
        "Dengys troellau gwerthyd o garreg ac o grochenwaith wedi’i ailddefnyddio nyddu gwlân.[[cite:sbk-nw-1939]]",
        "Crefftwyr oeddynt hefyd. Dangosodd tameidiau o sorod gwydr a marwor haearn yn y lloriau fod gwydr yn cael ei wneud a "
        "haearn yn cael ei weithio yn y fan a’r lle, a chafodd Nash-Williams arwyddion mwyndoddi efydd hefyd.[[cite:sbk-nw-1939]] "
        "Daeth hanner dwsin o dlysau efydd o’r lloriau, o arddull La Tène diweddar a wisgid ar draws Prydain Oes yr Haearn ac "
        "o fathau Rhufeinig cynnar. Roedd un ohonynt o fath a gafwyd ym mhentref llyn enwog Glastonbury yng Ngwlad yr Haf, a "
        "gall fod yn hŷn na’r goncwest Rufeinig.[[cite:sbk-nw-1939]]",
        "## Crochenwaith o Draw’r Dŵr",
        "Y crochenwaith a adroddodd y stori gliriaf. Yr hynaf oedd nwyddau wedi’u gwneud â llaw o fath Glastonbury, wedi’u "
        "haddurno â bandiau o rwyllwaith wedi’i grafu, sy’n perthyn i’r ganrif gyntaf CC. Cafwyd yr un nwyddau yn Llanmelin, a "
        "gwelodd Nash-Williams ynddynt y cysylltiad agos rhwng de Cymru a Gwlad yr Haf bryd hynny: nid rhwystr oedd Hafren ond "
        "ffordd, a phobl y ddwy lan yn masnachu a sgwrsio ar ei thraws.[[cite:sbk-nw-1939]] O ddyddiadau’r crochenwaith hwn "
        "gosododd sefydlu’r gaer yn y ganrif gyntaf CC, ac mae’r farn fodern yn cytuno, gan osod y byw cyntaf o tua 100 "
        "CC.[[cite:sbk-nw-1939,sbk-cof-fort]]",
        "Uwch ei ben daeth jariau ac wrnau o waith olwyn o’r math Belgaidd, llawer yn dangos dylanwad Rhufeinig, ac yna nwyddau "
        "Rhufeinig plaen: darnau o amfforâu, y jariau mawr a gludai win ac olew ar draws y byd Rhufeinig, fflagonau, a chopi "
        "lleol o gwpan Samaidd coch o ffurf a aeth o’r ffasiwn yn fuan ar ôl teyrnasiad Claudius.[[cite:sbk-nw-1939]] Gorweddai "
        "tri darn arian Rhufeinig yn y lloriau: un o Tiberius, as copr ffug o Claudius yn dangos Minerva’n ymladd, a "
        "sestertius o Vespasian o 71 OC, o fathdy Lugdunum yn ôl pob tebyg, prin wedi treulio pan gollwyd ef.[[cite:sbk-nw-1939]]",
        "## Sudbrook a Rhufain",
        "Cododd y darganfyddiadau Rhufeinig gwestiwn mawr Sudbrook: beth a ddigwyddodd pan ddaeth y llengoedd? Daeth y "
        "Silwriaid ar draws y fyddin Rufeinig mor gynnar â 47 neu 48 OC a’i hymladd am genhedlaeth, nes i Frontinus eu "
        "darostwng yn y 70au.[[cite:b3a-guest-silures]] Safai Sudbrook, wrth y groesfan, yng nghanol y rhyfel hwnnw. Cafwyd "
        "gwersyll ymdeithio Rhufeinig cynnar ychydig i’r gogledd, ar Killcrow Hill, sy’n dangos bod y gaer yng nghanol tir y "
        "brwydro.[[cite:sbk-cof-fort,sbk-manning]]",
        "Awgryma’r darganfyddiadau i’r Rhufeiniaid gymryd y gaer yn fuan ar ôl y goncwest, yn y 50au neu’r 60au OC.[[cite:sbk-cof-fort]] "
        "Gwelodd William Manning, hanesydd Cymru Rufeinig, yn Sudbrook ailfeddiannu caer arfordirol o Oes yr Haearn a reolai "
        "bron yn sicr ben gorllewinol fferi dros Hafren, a phrawf o longau Rhufeinig yn yr aber ym mlynyddoedd y "
        "goncwest.[[cite:sbk-manning]] Dewisodd y Brythoniaid y pentir hwn am ei fod yn dal y groesfan; cymerodd y Rhufeiniaid "
        "ef am yr union reswm hwnnw.",
        "## Diwedd y Gaer, a Rhai Cwestiynau",
        "Ysgrifennodd Nash-Williams ddiweddglo dramatig. Yn ei nodyn cyntaf yn 1935 dywedodd i’r gwersyll aros yn llawn pobl "
        "hyd goncwest derfynol de Cymru, ac i’w phobl wedyn gael eu symud efallai i dref Rufeinig newydd Venta Silurum yng "
        "Nghaer-went, dwy filltir a hanner i’r gogledd-orllewin.[[cite:sbk-nw-1935]] Yn ei adroddiad llawn yn 1939 gosododd y "
        "diwedd ar ddechrau’r ail ganrif OC: daeth bywyd yn Sudbrook i ben yn sydyn, a’r bobl efallai’n mynd i Gaer-went, a "
        "gorweddodd y gwersyll yn wag drwy’r canrifoedd Rhufeinig ac eithrio ambell sgwatiwr.[[cite:sbk-nw-1939]] Daeth "
        "Caer-went yn dref y Silwriaid, gyda’i chyngor ei hun ac, tua 115 i 120 OC, ei fforwm ei hun.[[cite:b3a-guest-silures]]",
        "Mae archaeolegwyr diweddarach wedi edrych eto. Holwyd ei ffosydd mawr a’r diffyg cynlluniau manwl, a hefyd y darlleniad "
        "o ble y gorweddai ei ddarganfyddiadau; cofnoda’r Comisiwn Brenhinol i’r gaer gael ei defnyddio o bryd i’w gilydd yn y "
        "cyfnod Rhufeinig diweddarach hefyd.[[cite:sbk-cof-fort]] Barn Coflein yw y byddai Sudbrook yn talu am ymchwil newydd "
        "gyda dulliau modern, ac y gallai adrodd stori newydd am fasnach arfordirol cyn Rhufain ac am ymgyrchoedd Rhufain yn "
        "ne Cymru.[[cite:sbk-cof-fort]]",
        "## Y Drindod Sanctaidd a’r Pentref Canoloesol",
        "Deffrodd Sudbrook eto yn yr Oesoedd Canol. Cafodd Nash-Williams haen drwchus o fyw canoloesol dros yr amddiffynfeydd "
        "allanol a lefelwyd yn y gornel dde-ddwyreiniol, ger yr eglwys, o’r 1100au a’r 1200au, a chredai i’r eglwys gael ei "
        "sefydlu yn rhan o’r un twf.[[cite:sbk-nw-1939]] Mae gan eglwys adfeiliedig y Drindod Sanctaidd, o flociau mawr nadd o "
        "dywodfaen lleol Sudbrook, fwa cangell o tua 1200 a ffenestr lansed â phen tridalen o ddiwedd y 1200au neu’r 1300au. "
        "Gwasanaethai bentrefan Sudbrook, roedd yn dal i gael ei defnyddio yn 1560 ac yn adfeiliedig erbyn 1755.[[cite:psk-cadw-sudbrook]] "
        "Cyfarfu Coxe â llafurwr wrth yr adfail a fu’n cludo arch i gladdedigaeth yno ddeugain mlynedd ynghynt.[[cite:sbk-coxe]]",
        "Yn 1065 cododd Harold Godwinson neuadd hela ym Mhorth Ysgewin, gerllaw, i’r Brenin Edward, a daeth Caradog ap Gruffudd "
        "o Went a’i chwalu.[[cite:psk-asc-1065]] Cofnododd Coxe y traddodiad i Harold ddal yr hen wersyll yn Sudbrook hefyd, "
        "wrth ymosod ar Went.[[cite:sbk-coxe]] I dudalen Porth Ysgewin y perthyn y stori honno, ond mae’n dangos eto mai ar hyd "
        "y lan hon y deuai pwy bynnag a chwenychai Went.",
        "## Pentref Twnnel Hafren",
        "Ganwyd pentref modern Sudbrook gyda Thwnnel Hafren. Dechreuodd y gwaith yn 1873, a phan agorodd y twnnel yn 1886 hwn "
        "oedd y twnnel rheilffordd prif lein hiraf ym Mhrydain, yn rhedeg dros bedair milltir dan yr aber o lan Cymru i "
        "Pilning.[[cite:sbk-cof-village]] Cododd ei gontractwr, Thomas Walker, Sudbrook yn bentref model i’w weithwyr: "
        "bythynnod y Graig Ddu yn gyntaf, yn 1877, yna’r Teras yn 1882 a Marine Terrace yn 1884, gydag ysgol, swyddfa bost ac "
        "ysbyty bach.[[cite:sbk-cof-village]] Mae cynllun y pentref a luniwyd yn 1884 yn nodi’r gaer fel ‘Remains of Roman "
        "Camp’.[[cite:sbk-bevan]]",
        "Rhaid oedd pwmpio’r twnnel yn sych am byth, oherwydd roedd wedi taro’r Ffynnon Fawr. Daliai’r tŷ pwmp wrth y gaer "
        "chwe pheiriant trawst Cernywaidd a godai 20 miliwn galwyn o ddŵr y dydd, nes i’r ager ymddeol yn 1964.[[cite:sbk-cof-village]] "
        "Gollyngwyd rwbel o’r twnnel yng nghornel dde-ddwyreiniol y gaer, ac felly, drwy hap, cynhaliodd adeiladwyr y "
        "rheilffordd y clogwyn erydog ac achub adfeilion y Drindod rhag syrthio i’r môr.[[cite:sbk-cof-fort]]",
        "Bu’r gaer yn amddiffynfa eto yn y ddau ryfel byd. Yn 1914 i 1918 torrwyd ffosydd ar hyd pen y rhagfur mawr i "
        "amddiffyn gorsaf bwmpio’r twnnel, ac yn yr Ail Ryfel Byd gosodwyd blwch pils concrit bach ar y rhagfur gorllewinol "
        "mewnol.[[cite:sbk-nw-1939,sbk-cof-fort]] Dwy fil o flynyddoedd ar ôl y Silwriaid, safodd milwyr unwaith eto ar y "
        "cloddiau hyn i warchod croesfan Hafren.",
        "## Ymweld â Sudbrook",
        "Saif y gaer ym mhen deheuol pentref Sudbrook, ac mae Llwybr Arfordir Cymru’n rhedeg ar hyd y lan wrth ei hymyl, gyda "
        "golygfeydd eang dros yr aber at lan Swydd Gaerloyw ac ar hyd at y pontydd mawr. Mae’r rhagfur mewnol yn crymu o "
        "gwmpas y cae chwarae, a saif yr eglwys adfeiliedig yn y gornel dde-ddwyreiniol. Mae’r gaer a’r eglwys yn heneb "
        "gofrestredig, felly trinwch y cloddiau’n ofalus.[[cite:psk-cadw-sudbrook]]",
        "Mae Sudbrook yn dal croesfan Hafren, a bu felly erioed. Cododd y Silwriaid eu bwa mawr o ragfuriau yma yn y ganrif "
        "gyntaf CC, masnachu dros y dŵr â Gwlad yr Haf, gwneud gwydr a gweithio haearn yn eu tai o gerrig crynion, a wynebu’r "
        "llengoedd wrth borth eu gwlad. Cymerodd Rhufain y pentir am yr un rheswm ag y’i dewisasant hwy; cododd yr Oesoedd "
        "Canol eglwys y tu mewn iddo; gyrrodd y Fictoriaid y rheilffordd oddi tano; a chloddiodd milwyr dau ryfel byd i’w "
        "ragfur. Mae’r clawdd mawr yn dal i sefyll bron ugain troedfedd uwchben y cae chwarae, caer gyntaf Cymru i bwy bynnag "
        "a groesa o’r dwyrain.",
        "-> place-portskewett.html | Porth Ysgewin: neuadd Harold a’r Brenin Caradog ap Gruffudd",
        "-> place-caerwent.html | Caer-went: Venta Silurum, tref y Silwriaid",
        "-> place-llanmelin.html | Coed Llanmelin: y gaer uwchben Caer-went",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> place-chepstow.html | Cas-gwent: y castell ar Wy",
    ],
)
