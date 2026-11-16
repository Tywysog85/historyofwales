"""More for the Roman Wales timeline pages (3-minute pages, Ifan, 16 November 2026). Loaded by src/event_long.py."""
from person_long_common import wp, src

CITES = {
    "e3-penycloddiau": src("University of Liverpool", "Prifysgol Lerpwl", "Penycloddiau Hillfort excavations", "University of Liverpool, Archaeology",
        "Prifysgol Lerpwl, Archaeoleg",
        "Penycloddiau on the Clwydian Range, at 440 metres, enclosing 19 hectares, the largest hillfort in Wales; dug by the Liverpool field school from 2012 to 2018; an oak palisade of the 12th to 10th centuries BC, a timber and stone box rampart burned about 820 BC, later stone ramparts, and a house platform dated to the second century BC; worked with the Oxford dig at Bodfari to understand the hillforts along the Clwydian Range.",
        "Pen-y-cloddiau ar Fryniau Clwyd, ar 440 metr, yn amgáu 19 hectar, y fryngaer fwyaf yng Nghymru; cloddiwyd gan ysgol faes Lerpwl o 2012 i 2018; palis derw o’r 12fed i’r 10fed ganrif CC, rhagfur bocs o bren a cherrig a losgwyd tua 820 CC, rhagfuriau cerrig diweddarach, a llwyfan tŷ a ddyddiwyd i’r ail ganrif CC; gweithiodd gyda chloddiad Rhydychen ym Modfari i ddeall bryngaerau Bryniau Clwyd.",
        url="https://liverpool.ac.uk/archaeology-classics-and-egyptology/research/projects/penycloddiau-hillfort-excavations"),
    "e3-paulinus-wiki": wp("Gaius Suetonius Paulinus", "Gaius_Suetonius_Paulinus",
        "Governor of Mauretania in AD 41, when he was the first Roman commander to lead troops across the Atlas Mountains, as Pliny the Elder records; governor of Britain from 58; the future governors Petillius Cerialis and Agricola served under him, Agricola on his staff as a military tribune.",
        "Llywodraethwr Mauretania yn 41 OC, pan fu’r cadlywydd Rhufeinig cyntaf i arwain milwyr dros fynyddoedd yr Atlas, fel y cofnoda Pliny yr Hynaf; llywodraethwr Prydain o 58; gwasanaethodd y darpar lywodraethwyr Petillius Cerialis ac Agricola oddi tano, Agricola ar ei staff yn dribiwn milwrol."),
    "e3-anglesey-wiki": wp("Anglesey", "Anglesey",
        "In AD 60 Suetonius Paulinus attacked Môn with his Batavian troops as a surprise vanguard and destroyed the shrine and the sacred groves; Agricola brought the island under Rome in 78; Castell Bryn Gwyn near Llanidan was a Neolithic site that became a hillfort, used until the Roman period; poetic names of the island include Ynys Dywyll for its groves, Ynys y Cedairn for its royal courts, and Gerald of Wales’s Môn Mam Cymru.",
        "Yn 60 OC ymosododd Suetonius Paulinus ar Fôn gyda’i filwyr Batafaidd yn flaenfyddin annisgwyl, a dinistrio’r gysegrfa a’r llwyni sanctaidd; daeth Agricola â’r ynys dan Rufain yn 78; safle Neolithig oedd Castell Bryn Gwyn ger Llanidan a ddaeth yn fryngaer, a ddefnyddiwyd hyd at gyfnod y Rhufeiniaid; ymhlith enwau barddol yr ynys mae Ynys Dywyll am ei llwyni, Ynys y Cedairn am ei llysoedd brenhinol, a Môn Mam Cymru Gerallt Gymro."),
}

ADD = {}

ADD["Caradog fights the invasion"] = dict(en=[
    "## A prince of a growing kingdom",
    "Before the Romans came, Caradog was already a leader. The coins of the time suggest that he learned his trade under his uncle Epaticcus, who carried the power of the family westwards into the lands of the Atrebates. When Epaticcus died, in about AD 35, Caradog seems to have finished the work and taken the whole of that kingdom. Its king, Verica, fled to Rome and begged the emperor Claudius for help, and that gave Rome its reason to invade.[[cite:ro-caratacus-wiki]]",
    "## Against forty thousand",
    "The four legions of Aulus Plautius are thought to have numbered around forty thousand men. Against them Caradog and Togodumnus fought as the Britons knew best, striking and drawing back rather than meeting the whole army in one place.[[cite:ro-caratacus-wiki]]",
    "The first great prize of the invaders was Camulodunon, the seat of Cynfelyn and of his sons. Rome made it the first Roman colony in Britain, Colonia Victricensis, the City of Victory.[[cite:ro-caratacus-wiki]] Caradog had lost his father’s capital, but he still had the west, and the peoples of the west, the Silures and the Ordovices, would stand by him.",
], cy=[
    "## Tywysog teyrnas a dyfai",
    "Cyn i’r Rhufeiniaid ddod, roedd Caradog eisoes yn arweinydd. Mae darnau arian y cyfnod yn awgrymu iddo ddysgu ei grefft dan ei ewythr Epaticcus, a gariodd rym y teulu tua’r gorllewin i diroedd yr Atrebates. Pan fu farw Epaticcus, tua 35 OC, mae’n debyg i Garadog orffen y gwaith a chymryd y deyrnas honno i gyd. Ffodd ei brenin, Verica, i Rufain ac erfyn ar yr ymerawdwr Claudius am help, a rhoddodd hynny reswm i Rufain ymosod.[[cite:ro-caratacus-wiki]]",
    "## Yn erbyn deugain mil",
    "Credir bod pedair lleng Aulus Plautius yn tua deugain mil o ddynion. Yn eu herbyn ymladdodd Caradog a Togodumnus yn y ffordd orau a wyddai’r Brythoniaid, gan daro a chilio yn hytrach na chyfarfod â’r fyddin gyfan mewn un man.[[cite:ro-caratacus-wiki]]",
    "Gwobr fawr gyntaf y goresgynwyr oedd Camulodunon, llys Cynfelyn a’i feibion. Gwnaeth Rhufain hi’n wladfa Rufeinig gyntaf Prydain, Colonia Victricensis, Dinas y Fuddugoliaeth.[[cite:ro-caratacus-wiki]] Roedd Caradog wedi colli prifddinas ei dad, ond roedd y gorllewin ganddo o hyd, a byddai pobloedd y gorllewin, y Silwriaid a’r Ordoficiaid, yn sefyll gydag ef.",
])

ADD["Rome meets the Deceangli"] = dict(en=[
    "## The greatest hillfort in Wales",
    "The largest of the hillforts of the Clwydian Range, and the largest in Wales, is Penycloddiau, 440 metres up, closing in 19 hectares of the hilltop. The University of Liverpool dug there from 2012 to 2018.[[cite:e3-penycloddiau]] They found that people had first fenced the hill with an oak palisade in the twelfth to tenth centuries BC, and that a rampart of timber and stone was built there later and burned in about 820 BC. Stone ramparts followed, and a house platform inside was dated to the second century BC, not long before the Romans came.[[cite:e3-penycloddiau]]",
    "## Canovium",
    "The capital of the Deceangli is named as Canovium. Rome later built an auxiliary fort there, at Caerhun in the Conwy valley, which may have had a civilian settlement around it.[[cite:ro-deceangli-wiki]] From Canovium ran the long road later called Sarn Helen, about 160 miles south through the mountains of Wales.[[cite:ro-sarnhelen-wiki]]",
    "## Stamped with their name",
    "Roman workings for lead and silver can still be seen in the land of the Deceangli. Two of the great sows of lead found at Chester are stamped with the name of the people. One weighs 192 pounds; the other, from near Tarvin Bridge, weighs 179 pounds and is dated to AD 74. Both can be seen in the Grosvenor Museum.[[cite:ro-deceangli-wiki]]",
    "Rome stayed. At Prestatyn, on the coast of the Deceangli, a Roman bath house was built in about 120, probably by the Twentieth Legion. It was made larger in about 150, found in 1934 and kept for people to see in 1984.[[cite:tw-prestatyn-wiki]] The hills of the Deceangli had been the first in Wales to see the legions, and their lead and their name had travelled with them into the Roman world.",
], cy=[
    "## Bryngaer fwyaf Cymru",
    "Y fwyaf o fryngaerau Bryniau Clwyd, a’r fwyaf yng Nghymru, yw Pen-y-cloddiau, 440 metr i fyny, yn cau 19 hectar o ben y bryn. Bu Prifysgol Lerpwl yn cloddio yno o 2012 i 2018.[[cite:e3-penycloddiau]] Cawsant fod pobl wedi amgylchynu’r bryn gyntaf â phalis derw yn y ddeuddegfed i’r ddegfed ganrif CC, a bod rhagfur o bren a cherrig wedi’i godi yno’n ddiweddarach a’i losgi tua 820 CC. Dilynodd rhagfuriau cerrig, a dyddiwyd llwyfan tŷ y tu mewn i’r ail ganrif CC, heb fod yn hir cyn i’r Rhufeiniaid ddod.[[cite:e3-penycloddiau]]",
    "## Canovium",
    "Enwir Canovium yn brifddinas y Deceangli. Cododd Rhufain gaer ategol yno’n ddiweddarach, yng Nghaerhun yn nyffryn Conwy, ac efallai fod pentref sifil o’i chwmpas.[[cite:ro-deceangli-wiki]] O Ganovium y rhedai’r ffordd hir a elwir yn ddiweddarach yn Sarn Helen, tua 160 milltir tua’r de trwy fynyddoedd Cymru.[[cite:ro-sarnhelen-wiki]]",
    "## Wedi’u stampio â’u henw",
    "Gellir gweld gweithfeydd Rhufeinig am blwm ac arian yn nhir y Deceangli o hyd. Mae dau o’r moch plwm mawr a gafwyd yng Nghaer wedi’u stampio ag enw’r bobl. Mae un yn pwyso 192 pwys; mae’r llall, o ymyl Pont Tarvin, yn pwyso 179 pwys ac wedi’i ddyddio i 74 OC. Gellir gweld y ddau yn Amgueddfa Grosvenor.[[cite:ro-deceangli-wiki]]",
    "Arhosodd Rhufain. Ym Mhrestatyn, ar arfordir y Deceangli, codwyd baddondy Rhufeinig tua 120, gan yr Ugeinfed Lleng yn ôl pob tebyg. Fe’i helaethwyd tua 150, ei ddarganfod yn 1934 a’i gadw i bobl ei weld yn 1984.[[cite:tw-prestatyn-wiki]] Bryniau’r Deceangli oedd y cyntaf yng Nghymru i weld y llengoedd, ac roedd eu plwm a’u henw wedi teithio gyda hwy i’r byd Rhufeinig.",
])

ADD["Caratacus’s last stand"] = dict(en=[
    "## The forts of Caradog",
    "Two hills in Shropshire, on the old border of the Welsh, carry his name: Caer Caradoc, in Welsh Caer Caradog, the fort of Caradog. One is an Iron Age hillfort near Clun, now a scheduled monument. The other is a high hill with a hillfort on its top near Church Stretton, sixteen miles to the north-east.[[cite:ro-caratacus-wiki]] People have long believed that one of them saw the last battle.",
    "## Blodwel Rocks",
    "Others look further west, into Powys. In 1998 Bari Jones, writing in Archaeology Today, showed that Blodwel Rocks at Llanymynech make a close fit with the ground that Tacitus describes: the steep hills, the river in front, and the slopes where stones could be piled.[[cite:ro-caratacus-wiki]]",
    "## Gweirydd son of Cynfelyn",
    "The Welsh histories that followed Geoffrey of Monmouth tell of a son of Cynfelyn who went on fighting Rome after his elder brother fell. In the Welsh versions his name is Gweirydd son of Cynfelyn, and his brother is Gwydyr.[[cite:ro-caratacus-wiki]] The story of a son of the great king who would not give in had never been forgotten.",
], cy=[
    "## Caerau Caradog",
    "Mae dau fryn yn Swydd Amwythig, ar hen ffin y Cymry, yn cario ei enw: Caer Caradoc, yn Gymraeg Caer Caradog. Bryngaer o Oes yr Haearn ger Clun yw un, sydd bellach yn heneb gofrestredig. Bryn uchel gyda bryngaer ar ei gopa ger Church Stretton yw’r llall, un filltir ar bymtheg i’r gogledd-ddwyrain.[[cite:ro-caratacus-wiki]] Mae pobl wedi credu ers tro mai ar un ohonynt y bu’r frwydr olaf.",
    "## Creigiau Blodwel",
    "Mae eraill yn edrych ymhellach i’r gorllewin, i Bowys. Yn 1998 dangosodd Bari Jones, yn ysgrifennu yn Archaeology Today, fod Creigiau Blodwel yn Llanymynech yn cyfateb yn agos i’r tir a ddisgrifia Tacitus: y bryniau serth, yr afon o’u blaen, a’r llethrau lle gellid pentyrru cerrig.[[cite:ro-caratacus-wiki]]",
    "## Gweirydd fab Cynfelyn",
    "Mae’r hanesion Cymraeg a ddilynodd Sieffre o Fynwy yn sôn am fab i Gynfelyn a ddaliodd i ymladd yn erbyn Rhufain wedi i’w frawd hŷn syrthio. Yn y fersiynau Cymraeg ei enw yw Gweirydd fab Cynfelyn, a’i frawd yw Gwydyr.[[cite:ro-caratacus-wiki]] Nid oedd hanes mab y brenin mawr na fyddai’n ildio erioed wedi’i anghofio.",
])

ADD["Caratacus speaks in Rome"] = dict(en=[
    "## One name in many tongues",
    "The old writers could not agree how to spell him. The manuscripts of Tacitus have both Caratacus and Caractacus, and those of Cassius Dio write him in Greek as Karatakos and Kartakes. Scholars now take the British form to have been Karatakos, the same name as Welsh Caradog, Breton Karadeg and Irish Carthach.[[cite:ro-caratacus-wiki]] Whatever the spelling, the man who spoke before Claudius has a name that is still given to children in Wales today.",
], cy=[
    "## Un enw mewn sawl iaith",
    "Ni allai’r hen awduron gytuno sut i sillafu ei enw. Mae llawysgrifau Tacitus yn rhoi Caratacus a Caractacus, a rhai Cassius Dio yn ei ysgrifennu mewn Groeg fel Karatakos a Kartakes. Mae ysgolheigion bellach yn credu mai Karatakos oedd y ffurf Frythoneg, yr un enw â Caradog yn Gymraeg, Karadeg yn Llydaweg a Carthach yn Wyddeleg.[[cite:ro-caratacus-wiki]] Beth bynnag y sillafiad, mae gan y gŵr a lefarodd gerbron Claudius enw a roddir i blant yng Nghymru heddiw.",
])

ADD["The Silures defeat a legion"] = dict(en=[
    "## The strongholds of the Silures",
    "The Silures left their mark on the hills of Gwent and Morgannwg. Their best-known strongholds are the hillforts of Llanmelin and Sudbrook, and Llanmelin, near Caerwent, has sometimes been taken for their chief centre before the Romans came.[[cite:silures-wiki]] They did not live only on the hilltops: their roundhouses have been found at Gwehelog and at Thornwell by Chepstow, and they farmed the low ground by the Severn at Goldcliff.[[cite:silures-wiki]]",
    "Above Caerleon itself, the ground climbs steeply to Lodge Wood and its hillfort, defended by three lines of massive ramparts and ditches. It is the largest fortified enclosure in the south of Wales.[[cite:ro-caerleon-wiki]] When Rome at last came to build its fortress on the Usk below, it built under the eyes of the old stronghold of the Silures.",
    "## A people Rome respected",
    "Tacitus never hid his respect for them. In his life of Agricola, written a generation later, he still called the Silures ‘powerful and warlike’, and said that the general who finally brought them under Roman rule had to overcome the difficulties of their country as well as their courage.[[cite:ro-agricola]] From the Roman side, there could be no finer tribute to the people of the south-east of Wales, who had fought for their freedom for a whole generation.",
], cy=[
    "## Cadarnleoedd y Silwriaid",
    "Gadawodd y Silwriaid eu hôl ar fryniau Gwent a Morgannwg. Eu cadarnleoedd mwyaf adnabyddus yw bryngaerau Llanmelin a Sudbrook, a thybiwyd weithiau mai Llanmelin, ger Caer-went, oedd eu prif ganolfan cyn i’r Rhufeiniaid ddod.[[cite:silures-wiki]] Nid ar bennau’r bryniau yn unig yr oeddent yn byw: cafwyd eu tai crwn yn Gwehelog ac yn Thornwell ger Cas-gwent, ac roeddent yn ffermio’r tir isel wrth Hafren yn Goldcliff.[[cite:silures-wiki]]",
    "Uwchben Caerllion ei hun, mae’r tir yn dringo’n serth i Goed y Lodge a’i bryngaer, a amddiffynnir gan dair rhes o ragfuriau a ffosydd enfawr. Dyma’r lloc caerog mwyaf yn ne Cymru.[[cite:ro-caerleon-wiki]] Pan ddaeth Rhufain o’r diwedd i godi ei chaer ar yr Wysg islaw, fe’i cododd dan lygaid hen gadarnle’r Silwriaid.",
    "## Pobl a barchai Rhufain",
    "Ni chuddiodd Tacitus erioed ei barch atynt. Yn ei fywgraffiad o Agricola, a ysgrifennwyd genhedlaeth yn ddiweddarach, galwodd y Silwriaid yn ‘bwerus a rhyfelgar’ o hyd, a dywedodd fod rhaid i’r cadfridog a’u dygodd o’r diwedd dan reolaeth Rufeinig orchfygu anawsterau eu gwlad yn ogystal â’u dewrder.[[cite:ro-agricola]] O ochr Rhufain, ni allai fod teyrnged well i bobl de-ddwyrain Cymru, a fu’n ymladd am eu rhyddid am genhedlaeth gyfan.",
])

ADD["A fortress at Usk"] = dict(en=[
    "## The first fortress in Wales",
    "The fortress was founded by the governor Aulus Didius Gallus, and it was the earliest legionary fortress in Wales.[[cite:tw-usk-wiki]] Even after the legion left for Wroxeter in 66, Rome did not give the place up. A smaller garrison stayed on until 74 or 75, when the new fortress at Caerleon was ready.[[cite:ro-burrium-wiki]] A village grew up outside the walls, though it never became a town; it may have had an official inn, a mansio, where travellers on the business of the state could rest and change horses.[[cite:ro-burrium-wiki]]",
    "## Gerald at Usk",
    "More than a thousand years later, the place was busy again. In 1188 Archbishop Baldwin and Gerald of Wales came through Gwent preaching the crusade, and when they reached the castle of Usk, Gerald wrote, ‘a multitude of persons’ took the cross.[[cite:me-gerald-itin]] The men of Gwent, he added, were more expert in archery than those of any other part of Wales, and their bows were made not of horn or yew but of wild elm.[[cite:me-gerald-itin]]",
    "## A small town with a long story",
    "The castle of Usk, on the hill above the little market town, was built by the de Clares, and it is one of the few castles still lived in by private owners. The parish church of St Mary began as a Benedictine priory founded by Richard de Clare in the twelfth century.[[cite:tw-usk-wiki]] Adam of Usk, the lawyer and chronicler who copied Owain Glyndŵr’s letter to the king of Scots into his chronicle, was born here in about 1352 and buried in the priory church in 1430, where his epitaph in the Welsh cywydd metre can still be seen.[[cite:pg-adam-wiki,otd-adam-usk]] Across the river at Llanbadoc, the naturalist Alfred Russel Wallace was born in 1823, and a bust of him stands in Twyn Square.[[cite:tw-usk-wiki]] From 1763 to 1860 the town made japanned ware, and in modern times it won Wales in Bloom thirty-five times in a row, from 1982 to 2016.[[cite:tw-usk-wiki]]",
], cy=[
    "## Y gaer gyntaf yng Nghymru",
    "Sefydlwyd y gaer gan y llywodraethwr Aulus Didius Gallus, a hi oedd caer lengol gynharaf Cymru.[[cite:tw-usk-wiki]] Hyd yn oed wedi i’r lleng adael am Wroxeter yn 66, ni roddodd Rhufain y lle i fyny. Arhosodd garsiwn llai hyd 74 neu 75, pan oedd y gaer newydd yng Nghaerllion yn barod.[[cite:ro-burrium-wiki]] Tyfodd pentref y tu allan i’r muriau, er na ddaeth erioed yn dref; efallai fod ganddo dafarn swyddogol, mansio, lle gallai teithwyr ar fusnes y wladwriaeth orffwys a newid ceffylau.[[cite:ro-burrium-wiki]]",
    "## Gerallt ym Mrynbuga",
    "Fwy na mil o flynyddoedd yn ddiweddarach, roedd y lle’n brysur eto. Yn 1188 daeth yr Archesgob Baldwin a Gerallt Gymro trwy Went yn pregethu’r groesgad, a phan gyraeddasant gastell Brynbuga, ysgrifennodd Gerallt, cymerodd ‘tyrfa o bobl’ y groes.[[cite:me-gerald-itin]] Roedd gwŷr Gwent, ychwanegodd, yn fwy medrus mewn saethyddiaeth na rhai unrhyw ran arall o Gymru, ac nid o gorn nac ywen y gwnaed eu bwâu ond o lwyfen wyllt.[[cite:me-gerald-itin]]",
    "## Tref fach a hanes hir",
    "Codwyd castell Brynbuga, ar y bryn uwchben y dref farchnad fach, gan y de Clares, ac mae’n un o’r ychydig gestyll y mae perchnogion preifat yn byw ynddynt o hyd. Dechreuodd eglwys blwyf y Santes Fair fel priordy Benedictaidd a sefydlwyd gan Richard de Clare yn y ddeuddegfed ganrif.[[cite:tw-usk-wiki]] Ganwyd Adda o Frynbuga, y cyfreithiwr a’r croniclwr a gopïodd lythyr Owain Glyndŵr at frenin yr Alban i’w gronicl, yma tua 1352 a’i gladdu yn eglwys y priordy yn 1430, lle gellir gweld ei feddargraff ar fesur y cywydd o hyd.[[cite:pg-adam-wiki,otd-adam-usk]] Dros yr afon yn Llanbadog, ganwyd y naturiaethwr Alfred Russel Wallace yn 1823, ac mae penddelw ohono yn Sgwâr y Twyn.[[cite:tw-usk-wiki]] O 1763 hyd 1860 gwnâi’r dref nwyddau japan, ac yn yr oes fodern enillodd Gymru yn ei Blodau bymtheg ar hugain o weithiau yn olynol, o 1982 hyd 2016.[[cite:tw-usk-wiki]]",
])

ADD["Brân Fendigaid brings the faith from Rome"] = dict(en=[
    "## The son of Llŷr",
    "Brân was the son of Llŷr and Penarddun, and the brother of Branwen and Manawydan. His name is the Welsh word for a crow.[[cite:ro-bran-wiki]] The poets of the princes knew him well: he appears in an old poem in the Book of Taliesin, and Cynddelw Brydydd Mawr and Prydydd y Moch both name Brân son of Llŷr in their verse.[[cite:ro-bran-wiki]]",
    "## A bridge for his people",
    "In the Mabinogi, Brân crossed to Ireland with a host gathered from the 154 cantrefi of Britain. When the Irish broke the bridge over a river to stop him, he lay down across the water so that his army could march over him, and said that he who would be a leader must be a bridge: ‘A fo ben, bid bont.’[[cite:ro-bran-wiki]] The saying is still used in Wales today.",
    "After his death his followers kept his head with them, and it spoke to them still. They spent seven years feasting at Harlech and eighty years on Gwales, the island usually taken to be Grassholm off Dyfed, without feeling the time pass.[[cite:ro-bran-wiki]]",
], cy=[
    "## Mab Llŷr",
    "Roedd Brân yn fab i Lŷr a Phenarddun, ac yn frawd i Franwen a Manawydan. Ystyr ei enw yw’r aderyn, y frân.[[cite:ro-bran-wiki]] Roedd beirdd y tywysogion yn ei adnabod yn dda: mae’n ymddangos mewn hen gerdd yn Llyfr Taliesin, ac mae Cynddelw Brydydd Mawr a Phrydydd y Moch ill dau’n enwi Brân fab Llŷr yn eu cerddi.[[cite:ro-bran-wiki]]",
    "## Pont i’w bobl",
    "Yn y Mabinogi, croesodd Brân i Iwerddon gyda llu wedi’i gasglu o 154 cantref Prydain. Pan dorrodd y Gwyddyl y bont dros afon i’w rwystro, gorweddodd ar draws y dŵr fel y gallai ei fyddin gerdded drosto, a dywedodd fod rhaid i’r sawl a fyddai’n arweinydd fod yn bont: ‘A fo ben, bid bont.’[[cite:ro-bran-wiki]] Defnyddir y dywediad yng Nghymru heddiw.",
    "Wedi ei farw cadwodd ei ddilynwyr ei ben gyda hwy, ac roedd yn dal i siarad â hwy. Treuliasant saith mlynedd yn gwledda yn Harlech a phedwar ugain mlynedd ar Wales, yr ynys a elwir yn Saesneg yn Grassholm, oddi ar Ddyfed, heb deimlo’r amser yn mynd heibio.[[cite:ro-bran-wiki]]",
])

ADD["Rome attacks Ynys Môn"] = dict(en=[
    "## The general",
    "Suetonius Paulinus was one of the most famous soldiers of his day. Nineteen years before, as governor of Mauretania in north Africa, he had been the first Roman commander to lead an army across the Atlas Mountains. He came to Britain as governor in 58, and among the young officers on his staff was Agricola, who would one day finish the conquest of Wales.[[cite:e3-paulinus-wiki]]",
    "For the crossing he used his Batavian troops, men from the mouth of the Rhine, sending them over first as a surprise vanguard. Once ashore, the Romans destroyed the shrine of the island and its sacred groves.[[cite:e3-anglesey-wiki]]",
    "## The island of many names",
    "The Welsh have given Môn many names. Old Welsh called it Ynys Dywyll, the Dark Isle, for the groves that once covered it, and it was Ynys y Cedairn, the Isle of the Brave, for its royal courts. Gerald of Wales called it Môn Mam Cymru, Môn the Mother of Wales, for the corn it grew.[[cite:e3-anglesey-wiki]] Near Llanidan stands Castell Bryn Gwyn, a place first used in the New Stone Age that became a hillfort and was still in use when the Romans came.[[cite:e3-anglesey-wiki]]",
    "Seventeen centuries later the vicar of Llanidan, the antiquary Henry Rowlands, wrote Mona Antiqua Restaurata, printed in 1723, to show that Môn had been the chief seat of the Druids.[[cite:dr-rowlands]]",
], cy=[
    "## Y cadfridog",
    "Roedd Suetonius Paulinus yn un o filwyr enwocaf ei oes. Bedair blynedd ar bymtheg ynghynt, yn llywodraethwr Mauretania yng ngogledd Affrica, ef oedd y cadlywydd Rhufeinig cyntaf i arwain byddin dros fynyddoedd yr Atlas. Daeth i Brydain yn llywodraethwr yn 58, ac ymhlith y swyddogion ifanc ar ei staff roedd Agricola, a fyddai un diwrnod yn gorffen concwest Cymru.[[cite:e3-paulinus-wiki]]",
    "Ar gyfer y croesi defnyddiodd ei filwyr Batafaidd, gwŷr o geg y Rhein, gan eu hanfon drosodd yn gyntaf yn flaenfyddin annisgwyl. Wedi glanio, dinistriodd y Rhufeiniaid gysegrfa’r ynys a’i llwyni sanctaidd.[[cite:e3-anglesey-wiki]]",
    "## Ynys yr enwau lawer",
    "Mae’r Cymry wedi rhoi llawer o enwau i Fôn. Galwai’r Hen Gymraeg hi’n Ynys Dywyll, am y llwyni a fu unwaith drosti, ac Ynys y Cedairn oedd hi am ei llysoedd brenhinol. Galwodd Gerallt Gymro hi’n Fôn Mam Cymru, am yr ŷd a dyfai.[[cite:e3-anglesey-wiki]] Ger Llanidan saif Castell Bryn Gwyn, lle a ddefnyddiwyd gyntaf yn Oes Newydd y Cerrig ac a ddaeth yn fryngaer, ac a oedd yn dal i gael ei ddefnyddio pan ddaeth y Rhufeiniaid.[[cite:e3-anglesey-wiki]]",
    "Ddwy ganrif ar bymtheg yn ddiweddarach ysgrifennodd ficer Llanidan, yr hynafiaethydd Henry Rowlands, Mona Antiqua Restaurata, a argraffwyd yn 1723, i ddangos mai Môn oedd prif gartref y Derwyddon.[[cite:dr-rowlands]]",
])

ADD["Môn is saved by Boudica"] = dict(en=[
    "## The Victorious",
    "Her name means what she was. The scholar Kenneth Jackson showed that Boudica comes from an old British word for victory, and that the same name lived on in Welsh as Buddug.[[cite:ro-boudica-wiki]] Her people, the Iceni, were among the first in Britain to make their own coins.[[cite:ro-boudica-wiki]] Cassius Dio says that before the fighting she called on Andraste, the goddess of victory of the Britons.[[cite:ro-boudica-wiki]]",
    "## A legion beaten",
    "Paulinus was not the only Roman commander caught out. Petillius Cerialis, commanding the Ninth Legion, marched to save Camulodunum, with a detachment of the Ninth Legion, the Legio IX Hispana, and Buddug’s army gave it an overwhelming defeat.[[cite:ro-boudica-wiki]]",
    "## A heroine of Britain",
    "In later centuries she became one of the great heroines of the island. Interest in her story came alive again in the time of the Tudors, and by the reign of Victoria she was famous across Britain, the subject of paintings, poems and children’s books such as Beric the Briton of 1893.[[cite:ro-boudica-wiki]] Henry Purcell wrote music for a play about her, Bonduca, or the British Heroine, in 1695.[[cite:ro-boudica-wiki]] Thomas Thornycroft worked from 1856 to 1871 on a great statue of the queen in her chariot with her daughters, his most ambitious work; it was cast in 1896 and set up beside Westminster Bridge in 1902, and she is remembered as a symbol of the struggle for justice and independence.[[cite:ro-boudica-wiki]]",
    "Her rising drew the legions away from the Menai at the very moment the island seemed lost, and Môn had seventeen more years of freedom because of her.",
], cy=[
    "## Y Fuddugol",
    "Mae ei henw’n dweud beth oedd hi. Dangosodd yr ysgolhaig Kenneth Jackson fod Boudica’n dod o hen air Brythoneg am fuddugoliaeth, a bod yr un enw wedi byw ymlaen yn Gymraeg fel Buddug.[[cite:ro-boudica-wiki]] Roedd ei phobl, yr Iceni, ymhlith y cyntaf ym Mhrydain i wneud eu darnau arian eu hunain.[[cite:ro-boudica-wiki]] Dywed Cassius Dio iddi, cyn yr ymladd, alw ar Andraste, duwies buddugoliaeth y Brythoniaid.[[cite:ro-boudica-wiki]]",
    "## Lleng wedi’i threchu",
    "Nid Paulinus oedd yr unig gadlywydd Rhufeinig a gafodd ei ddal. Gorymdeithiodd Petillius Cerialis, pennaeth y Nawfed Lleng, i achub Camulodunum, gyda rhan o’r Nawfed Lleng, y Legio IX Hispana, a rhoddodd byddin Buddug grasfa lwyr iddi.[[cite:ro-boudica-wiki]]",
    "## Arwres Prydain",
    "Yn y canrifoedd wedyn daeth yn un o arwresau mawr yr ynys. Deffrodd diddordeb yn ei hanes eto yn oes y Tuduriaid, ac erbyn teyrnasiad Victoria roedd yn enwog drwy Brydain, yn destun lluniau, cerddi a llyfrau plant fel Beric the Briton yn 1893.[[cite:ro-boudica-wiki]] Ysgrifennodd Henry Purcell gerddoriaeth i ddrama amdani, Bonduca, or the British Heroine, yn 1695.[[cite:ro-boudica-wiki]] Gweithiodd Thomas Thornycroft o 1856 hyd 1871 ar gerflun mawr o’r frenhines yn ei cherbyd gyda’i merched, ei waith mwyaf uchelgeisiol; fe’i castiwyd yn 1896 a’i godi wrth Bont Westminster yn 1902, a chofir amdani fel symbol o’r frwydr dros gyfiawnder ac annibyniaeth.[[cite:ro-boudica-wiki]]",
    "Tynnodd ei gwrthryfel y llengoedd oddi wrth y Fenai ar yr union adeg yr oedd yr ynys fel petai ar goll, a chafodd Môn ddwy flynedd ar bymtheg yn rhagor o ryddid o’i herwydd.",
])

ADD["Joseph of Arimathea comes to Ynys Wydrin"] = dict(en=[
    "## The early writers",
    "The idea that the faith reached Britain in the time of the apostles is far older than the abbey’s books. Eusebius of Caesarea, the first great historian of the Church, wrote in the fourth century that some of Christ’s disciples ‘have crossed the Ocean and reached the Isles of Britain’. Hilary of Poitiers wrote too that the apostles had built churches and that the Gospel had passed into Britain.[[cite:ro-joseph-wiki]]",
    "## A British abbey",
    "Glastonbury stayed in the hands of the Britons long after the Saxons came. When Cenwalh of Wessex conquered that country in the seventh century, he let its British abbot, Bregored, keep his place, and after Bregored died in 669, British monks remained there for many years.[[cite:ro-glastonbury-wiki]] The old church itself was honoured for centuries: in 1032 King Cnut’s charter was ‘written and promulgated in the wooden church at Glastonbury, in the king’s presence’.[[cite:ro-glastonbury-wiki]]",
], cy=[
    "## Yr awduron cynnar",
    "Mae’r syniad i’r ffydd gyrraedd Prydain yn oes yr apostolion yn llawer hŷn na llyfrau’r abaty. Ysgrifennodd Eusebius o Gesarea, hanesydd mawr cyntaf yr Eglwys, yn y bedwaredd ganrif fod rhai o ddisgyblion Crist ‘wedi croesi’r Cefnfor a chyrraedd Ynysoedd Prydain’. Ysgrifennodd Hilari o Poitiers hefyd fod yr apostolion wedi codi eglwysi a bod yr Efengyl wedi mynd i Brydain.[[cite:ro-joseph-wiki]]",
    "## Abaty Brythonig",
    "Arhosodd Ynys Wydrin yn nwylo’r Brythoniaid ymhell wedi i’r Saeson ddod. Pan orchfygodd Cenwalh o Wessex y wlad honno yn y seithfed ganrif, gadawodd i’w habad Brythonig, Bregored, gadw ei le, ac wedi i Bregored farw yn 669, arhosodd mynachod Brythonig yno am flynyddoedd lawer.[[cite:ro-glastonbury-wiki]] Cafodd yr hen eglwys ei hun ei pharchu am ganrifoedd: yn 1032 ‘ysgrifennwyd a chyhoeddwyd’ siarter y Brenin Cnut ‘yn yr eglwys bren yn Ynys Wydrin, yng ngŵydd y brenin’.[[cite:ro-glastonbury-wiki]]",
])

ADD["Frontinus and the Silures"] = dict(en=[
    "## A soldier and a builder",
    "Frontinus was born in about AD 40 and lived until 103 or 104. He was a new man, the first of his family to sit in the senate, and he rose to be consul three times.[[cite:ro-frontinus-wiki]] Before he came to Britain he had already fought in the great revolt on the Rhine in AD 70, and he later wrote that he received the surrender of seventy thousand men of the Lingones.[[cite:ro-frontinus-wiki]]",
    "## Keeper of the waters",
    "His book on the aqueducts of Rome is still read. It gives the history, size and flow of all nine aqueducts that fed the city at the turn of the first century, from the Aqua Appia and the Aqua Marcia to the Aqua Virgo and the Aqua Claudia. He worried most about leaks in the underground channels, which were hard to find and mend, a problem still faced by water engineers today.[[cite:ro-frontinus-wiki]] When he died, the writer Pliny the Younger was chosen to take his place among the augurs, the priests of Rome, as Pliny himself told his friends in a letter.[[cite:ro-frontinus-wiki]]",
    "The man Rome chose to face the Silures was one of the cleverest of his age. It took such a man, and the strength of a whole legion in a new fortress, to bring them under its rule.",
], cy=[
    "## Milwr ac adeiladwr",
    "Ganwyd Frontinus tua 40 OC a bu fyw hyd 103 neu 104. Roedd yn ddyn newydd, y cyntaf o’i deulu i eistedd yn y senedd, a chododd i fod yn gonswl dair gwaith.[[cite:ro-frontinus-wiki]] Cyn iddo ddod i Brydain roedd eisoes wedi ymladd yn y gwrthryfel mawr ar y Rhein yn 70 OC, ac ysgrifennodd yn ddiweddarach iddo dderbyn ildiad saith deg mil o wŷr y Lingones.[[cite:ro-frontinus-wiki]]",
    "## Ceidwad y dyfroedd",
    "Darllenir ei lyfr ar draphontydd dŵr Rhufain o hyd. Mae’n rhoi hanes, maint a llif pob un o’r naw traphont a fwydai’r ddinas ar droad y ganrif gyntaf, o’r Aqua Appia a’r Aqua Marcia i’r Aqua Virgo a’r Aqua Claudia. Poenai fwyaf am ollyngiadau yn y sianeli tanddaearol, a oedd yn anodd eu canfod a’u trwsio, problem sy’n wynebu peirianwyr dŵr hyd heddiw.[[cite:ro-frontinus-wiki]] Pan fu farw, dewiswyd yr awdur Pliny yr Ieuengaf i gymryd ei le ymhlith yr awguriaid, offeiriaid Rhufain, fel y dywedodd Pliny ei hun wrth ei gyfeillion mewn llythyr.[[cite:ro-frontinus-wiki]]",
    "Roedd y gŵr a ddewisodd Rhufain i wynebu’r Silwriaid yn un o ddynion mwyaf deallus ei oes. Roedd angen gŵr o’r fath, a nerth lleng gyfan mewn caer newydd, i’w dwyn dan ei rheolaeth.",
])

ADD["The fortress at Caerleon"] = dict(en=[
    "## The fortress of the legion on the Usk",
    "The Welsh name keeps the memory of the soldiers. Caerleon may come from the Welsh for ‘fortress of the legion’, and in about 800 the place was written down as Cair Legeion guar Uisc, the fortress of the legion on the Usk.[[cite:ro-caerleon-wiki]] The Triads of the Island of Britain call it a city ‘superior to all the towns and fortifications in Cambria’.[[cite:ro-caerleon-wiki]]",
    "## A city of saints",
    "Christian Caerleon remembered its saints. Medieval writers said that Dubricius, Dyfrig, gave the see of Caerleon to Saint David at the Synod of Brefi, and that David later moved it to Mynyw.[[cite:ro-caerleon-wiki]] The church of Saint Cadoc, Cadog, was built over the principia, the headquarters building of the legion, so that the heart of the Roman fortress became the heart of the Welsh parish.[[cite:ro-caerleon-wiki]]",
    "## Welsh lords of Caerleon",
    "Long after the legion had gone, Caerleon was ruled by Welsh lords. In 1155 Morgan ab Owain, grandson of King Caradog ap Gruffudd, was recognised by Henry II as lord of Caerleon.[[cite:ro-caerleon-wiki]] In 1171 Iorwerth ab Owain and his two sons fell on the town and burned the castle, and Caerleon stayed in Welsh hands until William Marshal took it from Morgan ap Hywel in 1217.[[cite:ro-caerleon-wiki]]",
    "## Tennyson at the Hanbury Arms",
    "Caerleon’s fame as the court of Arthur drew Alfred Tennyson there. He stayed at the Hanbury Arms while he wrote his Morte d’Arthur, which became part of his Idylls of the King.[[cite:ro-caerleon-wiki]] Long before him, Geoffrey of Monmouth had told how the old king Belinus founded the city and named it Caerosc, the fortress on the Usk, the most important of all the cities he built.[[cite:ro-caerleon-wiki]]",
], cy=[
    "## Caer y lleng ar Wysg",
    "Mae’r enw Cymraeg yn cadw’r cof am y milwyr. Efallai fod Caerllion yn dod o’r Gymraeg am ‘gaer y lleng’, a thua 800 cofnodwyd y lle fel Cair Legeion guar Uisc, caer y lleng ar Wysg.[[cite:ro-caerleon-wiki]] Mae Trioedd Ynys Prydain yn ei galw’n ddinas ‘ragorach na holl drefi a chaerau Cymru’.[[cite:ro-caerleon-wiki]]",
    "## Dinas y saint",
    "Cofiai Caerllion Gristnogol ei seintiau. Dywedai awduron yr Oesoedd Canol i Ddyfrig roi esgobaeth Caerllion i Ddewi Sant yn Synod Brefi, ac i Ddewi ei symud yn ddiweddarach i Fynyw.[[cite:ro-caerleon-wiki]] Codwyd eglwys Sant Cadog dros y principia, adeilad pencadlys y lleng, fel y daeth calon y gaer Rufeinig yn galon y plwyf Cymreig.[[cite:ro-caerleon-wiki]]",
    "## Arglwyddi Cymreig Caerllion",
    "Ymhell wedi i’r lleng fynd, roedd Caerllion dan arglwyddi Cymreig. Yn 1155 cydnabuwyd Morgan ab Owain, ŵyr y Brenin Caradog ap Gruffudd, gan Harri II yn arglwydd Caerllion.[[cite:ro-caerleon-wiki]] Yn 1171 ymosododd Iorwerth ab Owain a’i ddau fab ar y dref a llosgi’r castell, ac arhosodd Caerllion yn nwylo’r Cymry nes i William Marshal ei chipio oddi ar Forgan ap Hywel yn 1217.[[cite:ro-caerleon-wiki]]",
    "## Tennyson yn yr Hanbury Arms",
    "Denodd enw Caerllion fel llys Arthur Alfred Tennyson yno. Arhosodd yn yr Hanbury Arms tra ysgrifennai ei Morte d’Arthur, a ddaeth yn rhan o’i Idylls of the King.[[cite:ro-caerleon-wiki]] Ymhell cyn hynny, roedd Sieffre o Fynwy wedi adrodd sut y sefydlodd yr hen frenin Beli y ddinas a’i henwi’n Gaerosg, y gaer ar Wysg, y bwysicaf o’r holl ddinasoedd a gododd.[[cite:ro-caerleon-wiki]]",
])
