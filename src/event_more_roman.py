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
    "e3-amph-net": src("Caerleon Net", "Caerleon Net", "Excavation of the Amphitheatre", "Caerleon Net, local history", "Caerleon Net, hanes lleol",
        "Remains of some 75 amphitheatres are known across the Roman Empire, and Caerleon’s is the best preserved in Britain; known from the Middle Ages as King Arthur’s Round Table, a circular earthwork round a deep hollow until 1926; villagers dug into it for building stone; first dug in 1909–10 by the Liverpool Committee for Excavation and Research in Wales and the Marches; in 1926 about 30,000 tons of soil were moved.",
        "Mae olion tua 75 o amffitheatrau yn hysbys drwy’r Ymerodraeth Rufeinig, ac un Caerllion yw’r gorau ei gyflwr ym Mhrydain; fe’i gelwid ers yr Oesoedd Canol yn Fwrdd Crwn Arthur, gwrthglawdd crwn o gylch pant dwfn hyd 1926; cloddiai’r pentrefwyr iddo am gerrig adeiladu; cloddiwyd gyntaf yn 1909–10 gan Bwyllgor Lerpwl dros Gloddio ac Ymchwil yng Nghymru a’r Gororau; yn 1926 symudwyd tua 30,000 tunnell o bridd.",
        url="https://www.caerleon.net/history/amphexcav"),
    "e3-amph-curse": src("Caerleon Net", "Caerleon Net", "The Caerleon Curse", "Caerleon Net, local history", "Caerleon Net, hanes lleol",
        "A lead tablet about 10 cm square, with two nail holes, found in 1926 in the debris of the northern half of the arena; addressed to Nemesis: “Lady Nemesis, I give thee a cloak and a pair of boots; let him who took them not redeem them (unless) with his own blood”; perhaps left at the shrine of Nemesis by the main entrance.",
        "Llechen blwm tua 10 cm sgwâr, gyda dau dwll hoelen, a gafwyd yn 1926 yn rwbel hanner gogleddol yr arena; wedi’i chyfeirio at Nemesis: “Arglwyddes Nemesis, rhoddaf iti glogyn a phâr o esgidiau; na foed i’r sawl a’u cymerodd eu hadbrynu (oni bai) â’i waed ei hun”; efallai iddi gael ei gadael yng nghysegrfa Nemesis wrth y brif fynedfa.",
        url="https://caerleon.net/history/amphexcav/page10.html"),
    "e3-tcpaulinus-wiki": wp("Tiberius Claudius Paulinus", "Tiberius_Claudius_Paulinus",
        "His first known post was legate of the Second Augustan Legion at Caerleon; proconsul of Gallia Narbonensis in 216/217; imperial legate of Gallia Lugdunensis about 218; governor of Britannia Inferior in 220, succeeded by Marius Valerianus by October 221; the Marble of Thorigny in Normandy keeps a letter he wrote to his client Titus Sennius Sollemnis.",
        "Ei swydd gyntaf hysbys oedd lleng-gadfridog yr Ail Leng Awgwstaidd yng Nghaerllion; proconswl Gallia Narbonensis yn 216/217; lleng-gadfridog ymerodrol Gallia Lugdunensis tua 218; llywodraethwr Britannia Inferior yn 220, a Marius Valerianus wedi’i olynu erbyn Hydref 221; mae Marmor Thorigny yn Normandi’n cadw llythyr a ysgrifennodd at ei gleient Titus Sennius Sollemnis."),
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
    "More than a thousand years later, the place was busy again. In 1188 Archbishop Baldwin and Gerald of Wales came through Gwent preaching the crusade, and when they reached the castle of Usk, Gerald wrote, ‘a multitude of persons’ took the cross.[[cite:me-gerald-itin]] The men of Gwent, he added, were more expert in archery than those of any other part of Wales, and their longbows were made not of horn or yew but of wild elm.[[cite:me-gerald-itin]]",
    "## A small town with a long story",
    "The castle of Usk, on the hill above the little market town, was built by the de Clares, and it is one of the few castles still lived in by private owners. The parish church of St Mary began as a Benedictine priory founded by Richard de Clare in the twelfth century.[[cite:tw-usk-wiki]] Adam of Usk, the lawyer and chronicler who copied Owain Glyndŵr’s letter to the king of Scots into his chronicle, was born here in about 1352 and buried in the priory church in 1430, where his epitaph in the Welsh cywydd metre can still be seen.[[cite:pg-adam-wiki,otd-adam-usk]] Across the river at Llanbadoc, the naturalist Alfred Russel Wallace was born in 1823, and a bust of him stands in Twyn Square.[[cite:tw-usk-wiki]] From 1763 to 1860 the town made japanned ware, and in modern times it won Wales in Bloom thirty-five times in a row, from 1982 to 2016.[[cite:tw-usk-wiki]]",
], cy=[
    "## Y gaer gyntaf yng Nghymru",
    "Sefydlwyd y gaer gan y llywodraethwr Aulus Didius Gallus, a hi oedd caer lengol gynharaf Cymru.[[cite:tw-usk-wiki]] Hyd yn oed wedi i’r lleng adael am Wroxeter yn 66, ni roddodd Rhufain y lle i fyny. Arhosodd garsiwn llai hyd 74 neu 75, pan oedd y gaer newydd yng Nghaerllion yn barod.[[cite:ro-burrium-wiki]] Tyfodd pentref y tu allan i’r muriau, er na ddaeth erioed yn dref; efallai fod ganddo dafarn swyddogol, mansio, lle gallai teithwyr ar fusnes y wladwriaeth orffwys a newid ceffylau.[[cite:ro-burrium-wiki]]",
    "## Gerallt ym Mrynbuga",
    "Fwy na mil o flynyddoedd yn ddiweddarach, roedd y lle’n brysur eto. Yn 1188 daeth yr Archesgob Baldwin a Gerallt Gymro trwy Went yn pregethu’r groesgad, a phan gyraeddasant gastell Brynbuga, ysgrifennodd Gerallt, cymerodd ‘tyrfa o bobl’ y groes.[[cite:me-gerald-itin]] Roedd gwŷr Gwent, ychwanegodd, yn fwy medrus mewn saethyddiaeth na rhai unrhyw ran arall o Gymru, ac nid o gorn nac ywen y gwnaed eu bwâu hir ond o lwyfen wyllt.[[cite:me-gerald-itin]]",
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

ADD["Agricola completes the conquest"] = dict(en=[
    "## The hammer fighters",
    "The name of the Ordovices is thought to mean ‘hammer fighters’. It comes from old words for a hammer and for fighting, the same words that gave Welsh gordd, a sledgehammer, and Middle Welsh gwyth.[[cite:ordovices-wiki]] Their lands lay in the north of Wales, between the Silures to the south and the Deceangli to the north-east. The geographer Ptolemy named two of their towns, Branogenium, most likely at Leintwardine, and Mediolanum, though neither has been surely found.[[cite:ordovices-wiki]]",
    "## A general who knew the island",
    "Agricola had seen Môn before. Seventeen years earlier, as a young officer, he had served on the staff of Suetonius Paulinus, the governor who first led the legions to the Menai.[[cite:e3-paulinus-wiki]] Now he came back as governor himself to finish what Paulinus had begun.",
    "## Dinas Dinorwig",
    "No one knows where Agricola fought the Ordovices. The historian J. E. Lloyd suggested that their name lives on in Dinas Dinorwig, ‘the fort of the Ordovices’, a hillfort that closes in a hectare of land about three kilometres from the Menai Strait.[[cite:ordovices-wiki]] If he was right, the hammer fighters are still remembered on the map of Arfon.",
], cy=[
    "## Ymladdwyr y morthwyl",
    "Credir mai ystyr enw’r Ordoficiaid yw ‘ymladdwyr y morthwyl’. Daw o hen eiriau am forthwyl ac am ymladd, yr un geiriau a roddodd i’r Gymraeg gordd a’r gair Cymraeg Canol gwyth.[[cite:ordovices-wiki]] Roedd eu tiroedd yng ngogledd Cymru, rhwng y Silwriaid i’r de a’r Deceangli i’r gogledd-ddwyrain. Enwodd y daearyddwr Ptolemi ddwy o’u trefi, Branogenium, yn Leintwardine yn fwyaf tebygol, a Mediolanum, er na chafwyd yr un ohonynt i sicrwydd.[[cite:ordovices-wiki]]",
    "## Cadfridog a adwaenai’r ynys",
    "Roedd Agricola wedi gweld Môn o’r blaen. Ddwy flynedd ar bymtheg ynghynt, yn swyddog ifanc, bu’n gwasanaethu ar staff Suetonius Paulinus, y llywodraethwr a arweiniodd y llengoedd gyntaf at y Fenai.[[cite:e3-paulinus-wiki]] Yn awr daeth yn ôl yn llywodraethwr ei hun i orffen yr hyn a ddechreuodd Paulinus.",
    "## Dinas Dinorwig",
    "Nid oes neb yn gwybod ble ymladdodd Agricola â’r Ordoficiaid. Awgrymodd yr hanesydd J. E. Lloyd fod eu henw’n byw yn Ninas Dinorwig, ‘caer yr Ordoficiaid’, bryngaer sy’n cau hectar o dir tua thri chilometr o’r Fenai.[[cite:ordovices-wiki]] Os oedd yn iawn, cofir ymladdwyr y morthwyl ar fap Arfon o hyd.",
])

ADD["The fort of Segontium"] = dict(en=[
    "## The strong place",
    "The name Segontium comes from the river Seiont, or from a British settlement named after it, and may be translated ‘strong place’. In Old Welsh it was Cair Segeint.[[cite:ro-segontium-wiki]] A Roman road joined it to the legionary fortress at Chester, and from its hill above the estuary it had a fine view of the Menai Strait.[[cite:ro-segontium-wiki]]",
    "## A fort of stone",
    "In the first half of the second century its timber defences were rebuilt in stone, and a large courtyard house with its own small bath house was built inside. It may have been the home of an important official, perhaps the man in charge of the mines of the region.[[cite:ro-segontium-wiki]] An inscription on an aqueduct of the time of the emperor Septimius Severus names the First Cohort of the Sunici, first raised among the Sunici of what is now Belgium. In its last centuries the fort’s chief task was to guard the coast of north Wales against raiders from Ireland.[[cite:ro-segontium-wiki]]",
    "## Remembered by the Britons",
    "The Historia Brittonum counted Cair Segeint among the 28 cities of Britain. In the eleventh century the Normans raised a motte nearby, and the settlement around it became the beginning of the town of Caernarfon.[[cite:ro-segontium-wiki]] Around the fort a civilian settlement, the temple of Mithras and a cemetery have been found, and the fort has a place in modern novels too, in Mary Stewart’s The Crystal Cave and The Hollow Hills.[[cite:ro-segontium-wiki]]",
], cy=[
    "## Y lle cadarn",
    "Daw’r enw Segontium o afon Seiont, neu o anheddiad Brythonig a enwyd ar ei hôl, a gellir ei gyfieithu’n ‘lle cadarn’. Yn yr Hen Gymraeg Cair Segeint ydoedd.[[cite:ro-segontium-wiki]] Roedd ffordd Rufeinig yn ei chysylltu â’r gaer lengol yng Nghaer, ac o’i bryn uwchben yr aber roedd golwg wych ar y Fenai.[[cite:ro-segontium-wiki]]",
    "## Caer o gerrig",
    "Yn hanner cyntaf yr ail ganrif ailgodwyd ei hamddiffynfeydd pren mewn carreg, a chodwyd tŷ cwrt mawr gyda’i faddondy bach ei hun y tu mewn. Efallai mai cartref swyddog pwysig ydoedd, y gŵr a ofalai am fwyngloddiau’r ardal efallai.[[cite:ro-segontium-wiki]] Mae arysgrif ar draphont ddŵr o oes yr ymerawdwr Septimius Severus yn enwi Cohort Cyntaf y Sunici, a godwyd gyntaf ymhlith y Sunici yn yr hyn sydd heddiw’n Wlad Belg. Yn ei chanrifoedd olaf prif waith y gaer oedd gwarchod arfordir gogledd Cymru rhag ysbeilwyr o Iwerddon.[[cite:ro-segontium-wiki]]",
    "## Yng nghof y Brythoniaid",
    "Cyfrifodd yr Historia Brittonum Gair Segeint ymhlith 28 dinas Prydain. Yn yr unfed ganrif ar ddeg cododd y Normaniaid domen gerllaw, a daeth y pentref o’i chwmpas yn ddechrau tref Caernarfon.[[cite:ro-segontium-wiki]] O gwmpas y gaer cafwyd pentref sifil, teml Mithras a mynwent, ac mae lle i’r gaer mewn nofelau modern hefyd, yn The Crystal Cave a The Hollow Hills gan Mary Stewart.[[cite:ro-segontium-wiki]]",
])

ADD["Roman gold at Dolaucothi"] = dict(en=[
    "## Gold before Rome",
    "The gold of the Cothi may have been won long before the Romans came. Archaeology suggests that work here may have begun in the Bronze Age, perhaps by washing the gold-bearing gravels of the river.[[cite:ro-dolau-wiki]] Apart from the gold-belt of Dolgellau, these are the only mines for Welsh gold.[[cite:ro-dolau-wiki]]",
    "The governor Frontinus, who brought the Silures and the Demetae under Rome, set up a web of small forts nine to twelve miles apart, and he probably built the fort at Pumsaint largely to work the gold. Ptolemy’s map names it Luentinum.[[cite:ro-dolau-wiki]]",
    "## Snake bracelets",
    "The hoard found here in the eighteenth century included a wheel brooch and snake bracelets, so called because the gold was soft enough to be coiled round the arm. In 1844 the geologist Henry De la Beche found a piece of gold ore on the site, proving that gold was there.[[cite:ro-dolau-wiki]]",
    "## The soldiers’ mill",
    "Above the road from Pumsaint to Caeo lies a pool called Melin-y-Milwyr, the soldiers’ mill. It was thought to be modern, until the water fell low in 1970 and pieces of more than a hundred Roman pots were found in it, from the late first century to the end of the fourth. Its name suggests that the Romans may have used water mills here, perhaps to crush the ore.[[cite:ro-dolau-wiki]] The Roman way of washing away the hillside with water, described by Pliny the Elder, was still used in Britain in the nineteenth century.[[cite:ro-dolau-wiki]]",
], cy=[
    "## Aur cyn Rhufain",
    "Efallai fod aur y Cothi wedi’i ennill ymhell cyn i’r Rhufeiniaid ddod. Mae archaeoleg yn awgrymu y gall gwaith yma fod wedi dechrau yn Oes yr Efydd, drwy olchi graean aur yr afon efallai.[[cite:ro-dolau-wiki]] Ar wahân i wregys aur Dolgellau, dyma’r unig fwyngloddiau aur Cymreig.[[cite:ro-dolau-wiki]]",
    "Cododd y llywodraethwr Frontinus, a ddaeth â’r Silwriaid a’r Demetae dan Rufain, rwydwaith o gaerau bach naw i ddeuddeg milltir oddi wrth ei gilydd, ac mae’n debyg iddo godi’r gaer ym Mhumsaint yn bennaf i weithio’r aur. Mae map Ptolemi’n ei henwi’n Luentinum.[[cite:ro-dolau-wiki]]",
    "## Breichledau neidr",
    "Roedd y celc a gafwyd yma yn y ddeunawfed ganrif yn cynnwys tlws olwyn a breichledau neidr, a elwir felly am fod yr aur yn ddigon meddal i’w dorchi am y fraich. Yn 1844 cafodd y daearegwr Henry De la Beche ddarn o fwyn aur ar y safle, gan brofi bod aur yno.[[cite:ro-dolau-wiki]]",
    "## Melin y milwyr",
    "Uwchben y ffordd o Bumsaint i Gaeo mae pwll o’r enw Melin-y-Milwyr. Credid ei fod yn fodern, nes i’r dŵr ostwng yn 1970 a chafwyd ynddo ddarnau o fwy na chant o lestri Rhufeinig, o ddiwedd y ganrif gyntaf hyd ddiwedd y bedwaredd. Mae’r enw’n awgrymu efallai i’r Rhufeiniaid ddefnyddio melinau dŵr yma, i falu’r mwyn efallai.[[cite:ro-dolau-wiki]] Roedd y dull Rhufeinig o olchi llethr y bryn ymaith â dŵr, a ddisgrifiwyd gan Pliny yr Hynaf, yn dal i gael ei ddefnyddio ym Mhrydain yn y bedwaredd ganrif ar bymtheg.[[cite:ro-dolau-wiki]]",
])

ADD["The amphitheatre at Caerleon"] = dict(en=[
    "## The best in Britain",
    "Remains of some seventy-five amphitheatres are known across the Roman Empire, and Caerleon’s is the best preserved in Britain.[[cite:e3-amph-net]] It stood outside the west wall of the fortress, where a civilian settlement and a bath house already stood. Its inner walls were plastered white, with red lines painted on to look like fine cut stone.[[cite:ro-amph-cadw]]",
    "## Boxes and cells",
    "The central entrances on each side led to private boxes for the officers. In the rooms beneath, gladiators, prisoners or wild animals waited before they were let into the arena.[[cite:ro-amph-cadw]] Over the years it was repaired and changed: new buttresses were added to the outer wall, some entrances were blocked, and the shrine to Nemesis was made in the room under the east box.[[cite:ro-amph-cadw]]",
    "## A curse for a thief",
    "In 1926 the diggers found a small tablet of lead, about ten centimetres square, in the debris of the arena. Someone had scratched on it a prayer to the goddess Nemesis: ‘Lady Nemesis, I give thee a cloak and a pair of boots; let him who took them not redeem them unless with his own blood.’[[cite:e3-amph-curse]] Whoever lost his cloak and boots, a soldier or perhaps a gladiator, left the punishment of the thief to the goddess.",
    "## Stone for the village",
    "Before the Wheelers came, the people of Caerleon had long dug into the great bank for building stone. The first proper dig was in 1909 and 1910, by the Liverpool Committee for Excavation and Research in Wales and the Marches.[[cite:e3-amph-net]]",
], cy=[
    "## Y gorau ym Mhrydain",
    "Mae olion tua phymtheg a thrigain o amffitheatrau yn hysbys drwy’r Ymerodraeth Rufeinig, ac un Caerllion yw’r gorau ei gyflwr ym Mhrydain.[[cite:e3-amph-net]] Safai y tu allan i fur gorllewinol y gaer, lle’r oedd pentref sifil a baddondy eisoes. Plastrwyd ei muriau mewnol yn wyn, gyda llinellau coch wedi’u paentio arnynt i edrych fel cerrig nadd cain.[[cite:ro-amph-cadw]]",
    "## Blychau a chelloedd",
    "Arweiniai’r mynedfeydd canol ar bob ochr at flychau preifat i’r swyddogion. Yn yr ystafelloedd oddi tanynt, arhosai gladiatoriaid, carcharorion neu anifeiliaid gwyllt cyn eu gollwng i’r arena.[[cite:ro-amph-cadw]] Dros y blynyddoedd fe’i hatgyweiriwyd a’i newid: ychwanegwyd bwtresi newydd at y mur allanol, caewyd rhai mynedfeydd, a gwnaed cysegrfa Nemesis yn yr ystafell o dan y blwch dwyreiniol.[[cite:ro-amph-cadw]]",
    "## Melltith ar leidr",
    "Yn 1926 cafodd y cloddwyr lechen fach o blwm, tua deg centimetr sgwâr, yn rwbel yr arena. Roedd rhywun wedi crafu arni weddi i’r dduwies Nemesis: ‘Arglwyddes Nemesis, rhoddaf iti glogyn a phâr o esgidiau; na foed i’r sawl a’u cymerodd eu hadbrynu oni bai â’i waed ei hun.’[[cite:e3-amph-curse]] Pwy bynnag a gollodd ei glogyn a’i esgidiau, milwr neu efallai gladiator, gadawodd gosbi’r lleidr i’r dduwies.",
    "## Cerrig i’r pentref",
    "Cyn i’r Wheeleriaid ddod, roedd pobl Caerllion wedi hen arfer cloddio i’r clawdd mawr am gerrig adeiladu. Bu’r cloddio iawn cyntaf yn 1909 a 1910, gan Bwyllgor Lerpwl dros Gloddio ac Ymchwil yng Nghymru a’r Gororau.[[cite:e3-amph-net]]",
])

ADD["Sarn Helen"] = dict(en=[
    "## Through the heart of Eryri",
    "In the north the road is thought to have kept to the west bank of the Conwy from Canovium, through Trefriw to Betws-y-Coed, with a branch to the fort of Caer Llugwy near Capel Curig. From there it ran by Dolwyddelan, through Cwm Penamnen and past the high ground of Cwm Penmachno, and on by Llan Ffestiniog to Tomen y Mur.[[cite:ro-sarnhelen-wiki]] Further south it crossed the hills to Aberllefenni, and part of the little Corris Railway may follow its line. In Ceredigion part of the road at Bronant is Roman, and six miles south a long stretch runs through the hamlet of Stag’s Head.[[cite:ro-sarnhelen-wiki]] Scholars still debate its exact course, for some long stretches have been lost.[[cite:ro-sarnhelen-wiki]]",
    "Its southern end was at Alabum, Llandovery, where the Roman camp stood on Llanfair Hill. In the twelfth century the church of St Mary, Llanfair-ar-y-bryn, was built inside its earthworks.[[cite:ro-sarnhelen-wiki]]",
    "## The other Sarn Helen",
    "Another Roman road in the south also carries the name: the road that ran north-east from Nidum, Neath, by Banwen and Ystradfellte, beneath Fan Frynych and over Mynydd Illtud to the fort of Y Gaer near Brecon.[[cite:ro-sarnhelen-wiki]]",
    "## A road for today",
    "Sarn Helen is still travelled. The Sarn Helen mountain bike trail, devised in 1996, runs 270 miles from Conwy to Worms Head on Gŵyr. Every May since 1980 runners have raced the Sarn Helen Hill Race from Lampeter.[[cite:ro-sarnhelen-wiki]] The Super Furry Animals named a song after it on their Welsh-language album Mwng, and in 2020 the writer Tom Bullough walked the whole road for his book Sarn Helen.[[cite:ro-sarnhelen-wiki]]",
], cy=[
    "## Trwy galon Eryri",
    "Yn y gogledd credir i’r ffordd gadw at lan orllewinol Conwy o Ganovium, trwy Drefriw i Fetws-y-Coed, gyda changen i gaer Caer Llugwy ger Capel Curig. Oddi yno rhedai heibio Dolwyddelan, trwy Gwm Penamnen a heibio tir uchel Cwm Penmachno, ac ymlaen heibio Llan Ffestiniog i Domen y Mur.[[cite:ro-sarnhelen-wiki]] Ymhellach i’r de croesai’r bryniau i Aberllefenni, ac efallai fod rhan o Reilffordd fach Corris yn dilyn ei llinell. Yng Ngheredigion mae rhan o’r ffordd ym Mronant yn Rufeinig, a chwe milltir i’r de mae darn hir yn rhedeg trwy bentrefan Stag’s Head.[[cite:ro-sarnhelen-wiki]] Mae ysgolheigion yn dal i drafod ei hunion gwrs, gan fod rhai darnau hir wedi’u colli.[[cite:ro-sarnhelen-wiki]]",
    "Roedd ei phen deheuol yn Alabum, Llanymddyfri, lle safai’r gwersyll Rhufeinig ar Fryn Llanfair. Yn y ddeuddegfed ganrif codwyd eglwys y Santes Fair, Llanfair-ar-y-bryn, y tu mewn i’w gwrthgloddiau.[[cite:ro-sarnhelen-wiki]]",
    "## Y Sarn Helen arall",
    "Mae ffordd Rufeinig arall yn y de’n cario’r enw hefyd: y ffordd a redai tua’r gogledd-ddwyrain o Nidum, Castell-nedd, heibio Banwen ac Ystradfellte, o dan Fan Frynych a thros Fynydd Illtud i gaer Y Gaer ger Aberhonddu.[[cite:ro-sarnhelen-wiki]]",
    "## Ffordd at heddiw",
    "Teithir Sarn Helen o hyd. Mae llwybr beicio mynydd Sarn Helen, a luniwyd yn 1996, yn rhedeg 270 milltir o Gonwy i Ben Pyrod ar Benrhyn Gŵyr. Bob mis Mai ers 1980 mae rhedwyr wedi rasio Ras Fynydd Sarn Helen o Lambed.[[cite:ro-sarnhelen-wiki]] Enwodd y Super Furry Animals gân ar ei hôl ar eu halbwm Cymraeg Mwng, ac yn 2020 cerddodd yr awdur Tom Bullough y ffordd gyfan ar gyfer ei lyfr Sarn Helen.[[cite:ro-sarnhelen-wiki]]",
])

ADD["Caerwent, town of the Silures"] = dict(en=[
    "## One of the markets of Britain",
    "There was more than one Venta in Roman Britain. The Roman writers called this one Venta Silurum to tell it apart from Venta Belgarum, Winchester, and Venta Icenorum, by Norwich.[[cite:ro-caerwent-wiki]] John Newman went on to say that its walls, in their freedom from later rebuilding, are one of the most perfectly preserved in northern Europe. A dig of 1971 dated one of the many-sided towers on the north-west corner to the middle of the fourth century.[[cite:ro-caerwent-wiki]]",
    "## After Rome",
    "Caerwent stood where the road between Gloucester and Caerleon met the road from Shrewsbury, by Monmouth and Trellech, to the sea at Portskewett, and it did not die when Rome left. Brooches and pins of the fifth to the seventh centuries have been found there, and many Christian graves, some lined with stone, from the fourth century to the ninth, around the East Gate and near the church.[[cite:ro-caerwent-wiki]] The Life of Saint Tathan tells that he came up the Severn from Ireland and was welcomed by Caradog, king of Gwent, who let him found a school at Caerwent, where scholars came from every part.[[cite:ps-tathan-wiki]] Some have even suggested that Caerwent may have been the birthplace of Saint Patrick.[[cite:ro-caerwent-wiki]]",
    "A monastery stood here before the tenth century, and the head of a cross older than the Normans was found in 1992. The church today is dedicated to Saint Stephen and Saint Tathan.[[cite:ro-caerwent-wiki]] On Humphrey Llwyd’s map of Wales of 1573, Cambriae Typus, the village appears as ‘Venta Siluru’ and ‘Caer went’.[[cite:ro-caerwent-wiki,pt-hllwyd-dwb]] The digging goes on: in 2008 Wessex Archaeology worked here for the television programme Time Team, among the homes of the 1,200 people who live in Caerwent today.[[cite:ro-caerwent-wiki]]",
], cy=[
    "## Un o farchnadoedd Prydain",
    "Roedd mwy nag un Venta ym Mhrydain Rufeinig. Galwodd yr awduron Rhufeinig hon yn Venta Silurum i’w gwahaniaethu oddi wrth Venta Belgarum, Caerwynt, a Venta Icenorum, ger Norwich.[[cite:ro-caerwent-wiki]] Aeth John Newman ymlaen i ddweud bod ei muriau, heb eu hailgodi’n ddiweddarach, ymhlith y rhai gorau eu cyflwr yng ngogledd Ewrop. Dyddiodd cloddiad 1971 un o’r tyrau amlochrog ar y gornel ogledd-orllewinol i ganol y bedwaredd ganrif.[[cite:ro-caerwent-wiki]]",
    "## Wedi Rhufain",
    "Safai Caer-went lle cyfarfyddai’r ffordd rhwng Caerloyw a Chaerllion â’r ffordd o’r Amwythig, heibio Trefynwy a Thryleg, i’r môr ym Mhorth Sgiwed, ac ni fu farw pan adawodd Rhufain. Cafwyd tlysau a phinnau o’r bumed i’r seithfed ganrif yno, a llawer o feddau Cristnogol, rhai wedi’u leinio â cherrig, o’r bedwaredd ganrif i’r nawfed, o gwmpas y Porth Dwyreiniol ac yn ymyl yr eglwys.[[cite:ro-caerwent-wiki]] Mae Buchedd Sant Tathan yn adrodd iddo ddod i fyny Hafren o Iwerddon a chael croeso gan Garadog, brenin Gwent, a adawodd iddo sefydlu ysgol yng Nghaer-went, lle deuai ysgolheigion o bob rhan.[[cite:ps-tathan-wiki]] Mae rhai hyd yn oed wedi awgrymu mai yng Nghaer-went y ganwyd Sant Padrig.[[cite:ro-caerwent-wiki]]",
    "Safai mynachlog yma cyn y ddegfed ganrif, a chafwyd pen croes hŷn na’r Normaniaid yn 1992. Mae’r eglwys heddiw wedi’i chysegru i Sant Steffan a Sant Tathan.[[cite:ro-caerwent-wiki]] Ar fap Humphrey Llwyd o Gymru yn 1573, Cambriae Typus, mae’r pentref yn ymddangos fel ‘Venta Siluru’ a ‘Caer went’.[[cite:ro-caerwent-wiki,pt-hllwyd-dwb]] Mae’r cloddio’n parhau: yn 2008 bu Wessex Archaeology yn gweithio yma ar gyfer y rhaglen deledu Time Team, ymhlith cartrefi’r 1,200 o bobl sy’n byw yng Nghaer-went heddiw.[[cite:ro-caerwent-wiki]]",
])

ADD["King Lleurwg sends to Rome"] = dict(en=[
    "## Known in Rome",
    "Lleurwg is unusual among the early kings of the Britons: the oldest record of him comes not from Britain but from Rome itself, in the Book of the Popes, written in 532.[[cite:ro-lucius-wiki]] The British archaeologist David J. Knight, in his book King Lucius of Britain, has argued for accepting him as a ruler of the Britons, as he was long understood to be.[[cite:ro-lucius-wiki]]",
    "## The first church in London",
    "London too remembered him. An old tradition holds that King Lucius founded the church of St Peter upon Cornhill, and in 1417 the Mayor of London confirmed that St Peter’s was the first church founded in the city. A tablet in the church, recorded before the Great Fire, began: ‘Lucius the fyrst christen kyng of this lond, then callyd Brytayne, fowndyd the fyrst chyrch in London.’[[cite:ro-lucius-wiki]] A brass plate with the same words still hangs in its vestry.[[cite:ro-lucius-wiki]] Near Cardiff, the holy well of Saint Ffagan, one of the teachers sent to the king, was long thought to heal the falling sickness.[[cite:ro-fagan-wiki]]",
], cy=[
    "## Adnabyddus yn Rhufain",
    "Mae Lleurwg yn anarferol ymhlith brenhinoedd cynnar y Brythoniaid: daw’r cofnod hynaf amdano nid o Brydain ond o Rufain ei hun, yn Llyfr y Pabau, a ysgrifennwyd yn 532.[[cite:ro-lucius-wiki]] Mae’r archaeolegydd Prydeinig David J. Knight, yn ei lyfr King Lucius of Britain, wedi dadlau dros ei dderbyn yn un o reolwyr y Brythoniaid, fel y deellid ers amser maith.[[cite:ro-lucius-wiki]]",
    "## Yr eglwys gyntaf yn Llundain",
    "Cofiai Llundain hefyd amdano. Mae hen draddodiad mai’r Brenin Lles a sefydlodd eglwys Sant Pedr ar Cornhill, ac yn 1417 cadarnhaodd Maer Llundain mai eglwys Sant Pedr oedd yr eglwys gyntaf a sefydlwyd yn y ddinas. Roedd llechen yn yr eglwys, a gofnodwyd cyn y Tân Mawr, yn dechrau: ‘Lucius the fyrst christen kyng of this lond, then callyd Brytayne, fowndyd the fyrst chyrch in London.’[[cite:ro-lucius-wiki]] Mae plât pres gyda’r un geiriau yn hongian yn ei festri o hyd.[[cite:ro-lucius-wiki]] Ger Caerdydd, credid ers tro fod ffynnon sanctaidd Sant Ffagan, un o’r athrawon a anfonwyd at y brenin, yn gwella’r clefyd digwydd.[[cite:ro-fagan-wiki]]",
])

ADD["Tertullian: Britons subject to Christ"] = dict(en=[
    "## Origen agrees",
    "Tertullian was not alone. His contemporary Origen, the great Greek scholar of Alexandria, also wrote that the faith had reached Britain.[[cite:e3-crb-wiki]] Two old writers, Pseudo-Hippolytus and Saint Dorotheus of Tyre, named the first bishop in Britain as Aristobulus, and the historian Dorothy Watts has suggested that Christianity came to the island in the later part of the second century, in the very years of Lleurwg and Tertullian.[[cite:e3-crb-wiki]]",
    "## Through the persecutions",
    "The third century brought hard times. The emperors Decius and Valerian hunted the Christians, and it may have been then that Alban, Julius and Aaron died. In 260 the emperor Gallienus made the faith lawful again and let the Church hold property.[[cite:e3-crb-wiki]] When the worst persecution of all began under Diocletian in 303, the Christians of Britain seem to have suffered less than those elsewhere.[[cite:e3-crb-wiki]] In 313 the emperors Constantine and Licinius ended the persecution with the Edict of Milan. The three British bishops who went to Arles the next year came from the chief cities of the provinces of Britain, a sign that the Church of the Britons was already organised region by region, with bishops of its own.[[cite:e3-crb-wiki]]",
    "## A Church that never ended",
    "Bishops of Roman Britain have left their names on silver and lead: a great silver dish found at Risley Park was given by ‘Bishop Exuperius’, and a lead salt-pan from Shavington in Cheshire names ‘Viventius, the bishop’.[[cite:e3-crb-wiki]] In the east of Britain the Church was swept away for a time by the coming of the Saxons, but in Wales the Church of the Britons lived on without a break.[[cite:e3-crb-wiki]]",
], cy=[
    "## Origen yn cytuno",
    "Nid oedd Tertullian ar ei ben ei hun. Ysgrifennodd ei gyfoeswr Origen, ysgolhaig Groeg mawr Alecsandria, hefyd fod y ffydd wedi cyrraedd Prydain.[[cite:e3-crb-wiki]] Enwodd dau hen awdur, Pseudo-Hippolytus a Sant Dorotheus o Tyrus, yr esgob cyntaf ym Mhrydain yn Aristobwlws, ac mae’r hanesydd Dorothy Watts wedi awgrymu i Gristnogaeth ddod i’r ynys yn rhan olaf yr ail ganrif, yn union yn nyddiau Lleurwg a Tertullian.[[cite:e3-crb-wiki]]",
    "## Trwy’r erlidiau",
    "Daeth y drydedd ganrif ag amserau caled. Erlidiodd yr ymerawdwyr Decius a Valerian y Cristnogion, ac efallai mai bryd hynny y bu farw Alban, Julius ac Aaron. Yn 260 gwnaeth yr ymerawdwr Gallienus y ffydd yn gyfreithlon eto a gadael i’r Eglwys ddal eiddo.[[cite:e3-crb-wiki]] Pan ddechreuodd yr erledigaeth waethaf oll dan Diocletian yn 303, ymddengys i Gristnogion Prydain ddioddef llai na’r rhai mewn mannau eraill.[[cite:e3-crb-wiki]] Yn 313 rhoddodd yr ymerawdwyr Cystennin a Licinius ben ar yr erlid ag Edict Milan. Daeth y tri esgob o Brydain a aeth i Arles y flwyddyn wedyn o brif ddinasoedd taleithiau Prydain, arwydd bod Eglwys y Brythoniaid eisoes wedi’i threfnu fesul rhanbarth, gyda’i hesgobion ei hun.[[cite:e3-crb-wiki]]",
    "## Eglwys na ddaeth i ben",
    "Mae esgobion Prydain Rufeinig wedi gadael eu henwau ar arian a phlwm: rhoddwyd dysgl arian fawr a gafwyd ym Mharc Risley gan ‘yr Esgob Exuperius’, ac mae padell halen o blwm o Shavington yn Swydd Gaer yn enwi ‘Viventius, yr esgob’.[[cite:e3-crb-wiki]] Yn nwyrain Prydain ysgubwyd yr Eglwys ymaith am gyfnod gan ddyfodiad y Saeson, ond yng Nghymru parhaodd Eglwys y Brythoniaid yn ddi-dor.[[cite:e3-crb-wiki]]",
])

ADD["The council of the Silures"] = dict(en=[
    "## The man they honoured",
    "Tiberius Claudius Paulinus had a long career. His first known post was command of the Second Augustan Legion at Caerleon. He then governed Gallia Narbonensis, in the south of Gaul, in 216 or 217, and Gallia Lugdunensis, around Lyon, in about 218.[[cite:e3-tcpaulinus-wiki]] In 220 he came back to Britain as governor of Lower Britain, the northern province, and that is why the stone is dated to just before that year.[[cite:e3-tcpaulinus-wiki,ro-rib311]]",
    "The historian Anthony Birley notes that he is the only governor of Lower Britain recorded outside that province.[[cite:e3-tcpaulinus-wiki]] Another stone, the Marble of Thorigny in Normandy, keeps a letter that he wrote to a friend in Gaul, Titus Sennius Sollemnis.[[cite:e3-tcpaulinus-wiki]] So the man the Silures honoured is remembered on stones on both sides of the sea.",
    "## The stone itself",
    "The stone is a pedestal of Bath stone, with panelled sides, made to carry a statue of the man it honoured. When it was dug up on the village green at Caerwent in 1903, it was standing upright on its upturned base, reused in a later Roman platform.[[cite:ro-rib311]] Casts of it can be seen in the National Museum in Cardiff and in Newport Museum.[[cite:ro-rib311]]",
    "## A canton of their own",
    "The scholars who publish the Roman inscriptions of Britain translate the last words as ‘by decree of the council, the Canton of the Silurians’.[[cite:ro-rib311]] The Silures had become one of the self-governing cantons of Roman Britain, with their own council meeting in their own town.",
], cy=[
    "## Y gŵr a anrhydeddwyd ganddynt",
    "Bu gyrfa hir gan Tiberius Claudius Paulinus. Ei swydd gyntaf hysbys oedd arwain yr Ail Leng Awgwstaidd yng Nghaerllion. Wedyn bu’n llywodraethu Gallia Narbonensis, yn ne Gâl, yn 216 neu 217, a Gallia Lugdunensis, o gwmpas Lyon, tua 218.[[cite:e3-tcpaulinus-wiki]] Yn 220 daeth yn ôl i Brydain yn llywodraethwr Prydain Isaf, y dalaith ogleddol, a dyna pam y dyddir y garreg i ychydig cyn y flwyddyn honno.[[cite:e3-tcpaulinus-wiki,ro-rib311]]",
    "Mae’r hanesydd Anthony Birley yn nodi mai ef yw’r unig lywodraethwr Prydain Isaf a gofnodwyd y tu allan i’r dalaith honno.[[cite:e3-tcpaulinus-wiki]] Mae carreg arall, Marmor Thorigny yn Normandi, yn cadw llythyr a ysgrifennodd at gyfaill yng Ngâl, Titus Sennius Sollemnis.[[cite:e3-tcpaulinus-wiki]] Felly cofir y gŵr a anrhydeddodd y Silwriaid ar gerrig ar ddwy ochr y môr.",
    "## Y garreg ei hun",
    "Pedestal o garreg Caerfaddon yw’r garreg, gydag ochrau paneli, wedi’i gwneud i gario cerflun o’r gŵr a anrhydeddai. Pan gloddiwyd hi ar lawnt y pentref yng Nghaer-went yn 1903, roedd yn sefyll yn unionsyth ar ei gwaelod a droiwyd wyneb i waered, wedi’i hailddefnyddio mewn llwyfan Rhufeinig diweddarach.[[cite:ro-rib311]] Gellir gweld castiau ohoni yn yr Amgueddfa Genedlaethol yng Nghaerdydd ac yn Amgueddfa Casnewydd.[[cite:ro-rib311]]",
    "## Canton iddynt eu hunain",
    "Mae’r ysgolheigion sy’n cyhoeddi arysgrifau Rhufeinig Prydain yn cyfieithu’r geiriau olaf fel ‘trwy ddyfarniad y cyngor, Canton y Silwriaid’.[[cite:ro-rib311]] Roedd y Silwriaid wedi dod yn un o gantonau hunanlywodraethol Prydain Rufeinig, gyda’u cyngor eu hunain yn cyfarfod yn eu tref eu hunain.",
])

ADD["A fort at Cardiff"] = dict(en=[
    "## Four forts on one spot",
    "There was not one Roman fort at Cardiff but four. The first, of about AD 55 to 80, was a large rectangle, much bigger than the castle grounds today, part of the southern border of Roman power during the war against the Silures. When the border moved on, it was replaced in turn by two much smaller forts on the north side of the site.[[cite:ro-cardiff-wiki]]",
    "The fourth was the great stone fort of the third century. Its odd shape followed the river Taf, which ran along its west side, and in those days the sea came much closer, so that the fort looked straight out over the harbour. It was probably held until at least the end of the fourth century, though no one knows when it was finally left, and there is no sign of anyone living on the site again until the eleventh century.[[cite:ro-cardiff-wiki]]",
    "## Built on Roman walls",
    "When the Normans pushed into south Wales, they often built their castles on old Roman sites, which saved a great deal of labour. The castle at Cardiff was raised inside the Roman walls, either by William the Conqueror in about 1081, on his way back from St Davids, or by Robert Fitzhamon in about 1091.[[cite:ro-cardiff-wiki]] Behind those old walls the castle was attacked by the Welsh several times in the twelfth century, and in 1404 it was stormed by the men of Owain Glyndŵr.[[cite:ro-cardiff-wiki]]",
    "## Shelter in the walls",
    "The Roman line served the people of Cardiff once more in the Second World War. Air-raid shelters were built inside the castle walls, with room for up to 1,800 people.[[cite:ro-cardiff-wiki]] In 1947 the castle, Roman walls and all, was given to the city of Cardiff.[[cite:ro-cardiff-wiki]]",
], cy=[
    "## Pedair caer ar un llecyn",
    "Nid un gaer Rufeinig oedd yng Nghaerdydd ond pedair. Petryal mawr oedd y gyntaf, o tua 55 i 80 OC, llawer mwy na thir y castell heddiw, yn rhan o ffin ddeheuol grym Rhufain yn ystod y rhyfel yn erbyn y Silwriaid. Pan symudodd y ffin ymlaen, daeth dwy gaer lawer llai ar ochr ogleddol y safle yn ei lle, y naill ar ôl y llall.[[cite:ro-cardiff-wiki]]",
    "Y bedwaredd oedd y gaer gerrig fawr o’r drydedd ganrif. Dilynai ei ffurf od afon Taf, a redai ar hyd ei hochr orllewinol, a’r adeg honno deuai’r môr yn llawer agosach, fel bod y gaer yn edrych yn syth allan dros yr harbwr. Mae’n debyg iddi gael ei dal hyd ddiwedd y bedwaredd ganrif o leiaf, er na ŵyr neb pryd y’i gadawyd o’r diwedd, ac nid oes arwydd bod neb yn byw ar y safle eto tan yr unfed ganrif ar ddeg.[[cite:ro-cardiff-wiki]]",
    "## Wedi’i godi ar furiau Rhufeinig",
    "Pan wthiodd y Normaniaid i dde Cymru, codent eu cestyll yn aml ar hen safleoedd Rhufeinig, a arbedai lawer iawn o lafur. Codwyd y castell yng Nghaerdydd y tu mewn i’r muriau Rhufeinig, naill ai gan Wiliam Goncwerwr tua 1081, ar ei ffordd yn ôl o Dyddewi, neu gan Robert Fitzhamon tua 1091.[[cite:ro-cardiff-wiki]] Y tu ôl i’r hen furiau hynny ymosododd y Cymry ar y castell sawl gwaith yn y ddeuddegfed ganrif, ac yn 1404 fe’i cipiwyd gan wŷr Owain Glyndŵr.[[cite:ro-cardiff-wiki]]",
    "## Lloches yn y muriau",
    "Gwasanaethodd y llinell Rufeinig bobl Caerdydd unwaith eto yn yr Ail Ryfel Byd. Codwyd llochesi rhag cyrchoedd awyr y tu mewn i furiau’r castell, gyda lle i hyd at 1,800 o bobl.[[cite:ro-cardiff-wiki]] Yn 1947 rhoddwyd y castell, gyda’i furiau Rhufeinig, i ddinas Caerdydd.[[cite:ro-cardiff-wiki]]",
])

ADD["Julius and Aaron"] = dict(en=[
    "## Two names",
    "Nothing is known of the two men but their deaths for the faith, yet their names say something. Aaron is a Hebrew name, very rare at that time among Jews and Christians alike, and may point to a family of Jewish descent. Julius was one of the commonest names among the soldiers at Caerleon.[[cite:ro-julius-wiki]] The fortress itself was busy in their century, though it fell out of use between about 287 and 296, when the core of the legion was moved to Richborough in Kent.[[cite:ro-julius-wiki]] Bede wrote that with them suffered ‘many others of both sexes throughout the land’.[[cite:ro-julius-wiki]]",
    "## A church of the martyrs",
    "Gildas seems to show that the martyrs were already honoured in his own day, and by the ninth century a chapel to them certainly stood near Caerleon.[[cite:ro-julius-wiki]] In the early twelfth century it passed to the new priory at Goldcliff, and by 1142 it was dedicated to Alban as well as to Julius and Aaron. Geoffrey of Monmouth and Gerald of Wales both wrote of the two martyrs too.[[cite:ro-julius-wiki]]",
    "The historian Jeremy K. Knight judged that what Gildas tells of Julius and Aaron should be taken seriously, as the honest record of what he had received.[[cite:ro-julius-wiki]] Through Gildas, two citizens of Caerleon became the first named martyrs of Wales.",
], cy=[
    "## Dau enw",
    "Ni wyddys dim am y ddau ŵr ond eu marw dros y ffydd, ac eto mae eu henwau’n dweud rhywbeth. Enw Hebraeg yw Aaron, prin iawn yr adeg honno ymhlith Iddewon a Christnogion fel ei gilydd, a gall gyfeirio at deulu o dras Iddewig. Julius oedd un o’r enwau mwyaf cyffredin ymhlith y milwyr yng Nghaerllion.[[cite:ro-julius-wiki]] Roedd y gaer ei hun yn brysur yn eu canrif hwy, er iddi fynd yn segur rhwng tua 287 a 296, pan symudwyd craidd y lleng i Richborough yng Nghaint.[[cite:ro-julius-wiki]] Ysgrifennodd Beda fod ‘llawer eraill o’r ddau ryw drwy’r wlad’ wedi dioddef gyda hwy.[[cite:ro-julius-wiki]]",
    "## Eglwys y merthyron",
    "Ymddengys fod Gildas yn dangos bod y merthyron eisoes yn cael eu hanrhydeddu yn ei oes ef, ac erbyn y nawfed ganrif yn sicr safai capel iddynt ger Caerllion.[[cite:ro-julius-wiki]] Yn gynnar yn y ddeuddegfed ganrif aeth i’r priordy newydd yn Goldcliff, ac erbyn 1142 roedd wedi’i gysegru i Alban yn ogystal ag i Julius ac Aaron. Ysgrifennodd Sieffre o Fynwy a Gerallt Gymro ill dau am y ddau ferthyr hefyd.[[cite:ro-julius-wiki]]",
    "Barnai’r hanesydd Jeremy K. Knight y dylid cymryd yr hyn a ddywed Gildas am Julius ac Aaron o ddifrif, fel cofnod gonest o’r hyn a gafodd.[[cite:ro-julius-wiki]] Trwy Gildas, daeth dau ddinesydd o Gaerllion yn ferthyron enwog cyntaf Cymru.",
])

ADD["British bishops at Arles"] = dict(en=[
    "## The council",
    "The council met a year after the Edict of Milan had made the faith lawful. It was opened by Bishop Marinus of Arles on 1 August 314, while Bishop Chrestus of Syracuse had the emperor’s authority to set its business. It was the forerunner of the great Council of Nicaea, and Saint Augustine of Hippo called it a council of the whole Church.[[cite:ro-arles-wiki]]",
    "Its decisions shaped the Church that the British bishops took home. Easter was to be kept on the same day throughout the world, rather than each church setting its own. At least three bishops were to take part in making a new bishop. And the teaching of the Donatists, who had split the Church in Africa, was condemned.[[cite:ro-arles-wiki]] Other canons told the clergy to live in the places they served, forbade the baptising again of those who had been baptised outside the Church, and removed any clergy proved to have handed over the holy books in the time of persecution. Christians were also to keep away from the races and the gladiator fights.[[cite:ro-arles-wiki]] For the three Britons it meant a long journey over the sea and down through Gaul to sit among the bishops of the West.",
    "## The senior bishop",
    "The list survives only in later copies, the oldest and best of them the Corbie Codex of the sixth or seventh century; another, the Toulouse codex, names his city simply as ‘Colonia’. The historian W. H. C. Frend noted that the priest and deacon came with Adelfius, which suggests that his was the senior see among the three.[[cite:ro-adelfius-wiki]] Adelfius’s name also appears among those who signed the council’s letter to Pope Sylvester.[[cite:ro-adelfius-wiki]]",
    "In our own time Adelfius has come to life again on the stage, as a character in Oliver Myers’s play Aaron and Julia, set in Roman Caerleon.[[cite:ro-adelfius-wiki]]",
], cy=[
    "## Y cyngor",
    "Cyfarfu’r cyngor flwyddyn wedi i Edict Milan wneud y ffydd yn gyfreithlon. Fe’i hagorwyd gan yr Esgob Marinus o Arles ar 1 Awst 314, tra oedd gan yr Esgob Chrestus o Syracuse awdurdod yr ymerawdwr i osod ei fusnes. Rhagflaenydd Cyngor mawr Nicaea ydoedd, a galwodd Awstin Sant o Hippo ef yn gyngor yr Eglwys gyfan.[[cite:ro-arles-wiki]]",
    "Lluniodd ei benderfyniadau’r Eglwys a gludodd yr esgobion Prydeinig adref. Roedd y Pasg i’w gadw ar yr un diwrnod drwy’r byd, yn hytrach na bod pob eglwys yn gosod ei dyddiad ei hun. Roedd o leiaf dri esgob i gymryd rhan wrth wneud esgob newydd. A chondemniwyd dysgeidiaeth y Donatiaid, a oedd wedi hollti’r Eglwys yn Affrica.[[cite:ro-arles-wiki]] Dywedai canonau eraill wrth y clerigwyr am fyw yn y lleoedd a wasanaethent, gwaharddent ail-fedyddio’r rhai a fedyddiwyd y tu allan i’r Eglwys, a diswyddent unrhyw glerigwr y profwyd iddo drosglwyddo’r llyfrau sanctaidd yn amser yr erlid. Roedd Cristnogion hefyd i gadw draw o’r rasys ac o ymladdfeydd y gladiatoriaid.[[cite:ro-arles-wiki]] I’r tri Brython golygai daith hir dros y môr ac i lawr trwy Âl i eistedd ymhlith esgobion y Gorllewin.",
    "## Yr esgob hynaf",
    "Mae’r rhestr wedi goroesi mewn copïau diweddarach yn unig, a’r hynaf a’r gorau ohonynt yw Codecs Corbie o’r chweched neu’r seithfed ganrif; mae un arall, codecs Toulouse, yn enwi ei ddinas yn syml fel ‘Colonia’. Nododd yr hanesydd W. H. C. Frend fod yr offeiriad a’r diacon wedi dod gydag Adelfius, sy’n awgrymu mai ei esgobaeth ef oedd yr uchaf o’r tair.[[cite:ro-adelfius-wiki]] Mae enw Adelfius hefyd ymhlith y rhai a lofnododd lythyr y cyngor at y Pab Sylfester.[[cite:ro-adelfius-wiki]]",
    "Yn ein hoes ni mae Adelfius wedi dod yn fyw eto ar y llwyfan, yn gymeriad yn nrama Oliver Myers, Aaron and Julia, a leolir yng Nghaerllion Rufeinig.[[cite:ro-adelfius-wiki]]",
])

ADD["Caer Gybi"] = dict(en=[
    "## Herringbone walls",
    "The walls of the fort are laid in a herringbone pattern, the stones set slanting in rows. The top of the great north-east tower may have been rebuilt in the Middle Ages, and a dig outside the north wall found a building joined to the north-west tower, built in the same way and probably Roman too.[[cite:ro-caergybi-wiki]]",
    "Rome did not hold the fort for long. Both Caer Gybi and the watch tower on Holyhead Mountain were probably left in about 393, when their soldiers were sent away to face the revolt of Eugenius in Gaul.[[cite:ro-caergybi-wiki]] From then on, the coast of Môn was left to its own people to guard.",
    "## The saint who would not be king",
    "Cybi, the saint who made the fort his own, was born of a royal family in Cornwall. His father was Selyf, a warrior prince, and his mother was Saint Gwen, the sister of Saint Non, mother of Dewi.[[cite:ps-cybi-wiki]] He went on pilgrimage to Jerusalem, and when he came home to find his father dead and himself the king, he gently turned the throne down and travelled his land preaching instead, building churches at Duloe and Tregony.[[cite:ps-cybi-wiki]]",
    "He crossed the Severn Sea to Wales with ten followers. There he founded Llangybi between Usk and Caerleon, and Llangybi in Llŷn beside the healing spring of Ffynnon Gybi, before Maelgwn Gwynedd gave him the fort at Holyhead.[[cite:ps-cybi-wiki]] He was a great friend of Saint Seiriol of Penmon, and he is said to have been at the synod of Llanddewi Brefi. He died on 8 November 555, and the monastery he founded inside the Roman walls made Holyhead one of the holy places of Môn.[[cite:ps-cybi-wiki,ps-seiriol]]",
], cy=[
    "## Muriau asgwrn pysgodyn",
    "Gosodwyd muriau’r gaer ar batrwm asgwrn pysgodyn, y cerrig ar oledd mewn rhesi. Efallai i ben y tŵr gogledd-ddwyreiniol mawr gael ei ailgodi yn yr Oesoedd Canol, a chafodd cloddiad y tu allan i’r mur gogleddol adeilad wedi’i gysylltu â’r tŵr gogledd-orllewinol, wedi’i godi yn yr un modd ac yn Rufeinig hefyd yn ôl pob tebyg.[[cite:ro-caergybi-wiki]]",
    "Ni ddaliodd Rhufain y gaer yn hir. Mae’n debyg i Gaer Gybi a’r tŵr gwylio ar Fynydd Twr gael eu gadael tua 393, pan anfonwyd eu milwyr i ffwrdd i wynebu gwrthryfel Eugenius yng Ngâl.[[cite:ro-caergybi-wiki]] O hynny ymlaen, gadawyd arfordir Môn i’w phobl ei hun ei warchod.",
    "## Y sant na fynnai fod yn frenin",
    "Ganwyd Cybi, y sant a wnaeth y gaer yn eiddo iddo, i deulu brenhinol yng Nghernyw. Ei dad oedd Selyf, tywysog rhyfelgar, a’i fam oedd Santes Gwen, chwaer Santes Non, mam Dewi.[[cite:ps-cybi-wiki]] Aeth ar bererindod i Jerwsalem, a phan ddaeth adref a chael bod ei dad wedi marw ac mai ef oedd y brenin, gwrthododd yr orsedd yn dyner a theithio’i wlad yn pregethu yn hytrach, gan godi eglwysi yn Duloe a Tregony.[[cite:ps-cybi-wiki]]",
    "Croesodd Fôr Hafren i Gymru gyda deg o ddilynwyr. Yno sefydlodd Langybi rhwng Brynbuga a Chaerllion, a Llangybi yn Llŷn wrth ffynnon iachusol Ffynnon Gybi, cyn i Faelgwn Gwynedd roi’r gaer yng Nghaergybi iddo.[[cite:ps-cybi-wiki]] Roedd yn gyfaill mawr i Sant Seiriol o Benmon, a dywedir iddo fod yn synod Llanddewi Brefi. Bu farw ar 8 Tachwedd 555, a gwnaeth y fynachlog a sefydlodd y tu mewn i’r muriau Rhufeinig Gaergybi yn un o leoedd sanctaidd Môn.[[cite:ps-cybi-wiki,ps-seiriol]]",
])

ADD["The Déisi in Dyfed"] = dict(en=[
    "## A people of Munster",
    "In Ireland the Déisi were a people of the south. One branch of them, the Déisi Muman, ruled a kingdom covering what is now County Waterford and South Tipperary.[[cite:ro-deisi-wiki]] The Irish tale begins with their wanderings: it tells of a sept called the Dál Fiachach Suighe, driven from Tara by their own kinsman, the high king Cormac mac Airt.[[cite:ro-deisi-wiki]]",
    "In Roman times, many of the Déisi are recorded as settling along the western coasts of Britain, in the lands later called Wales, Cornwall and Devon.[[cite:ro-deisi-wiki]] The scholar Eoin MacNeill noticed that some early names in the family trees of the kings of Munster are carved in ogham in the Déisi country of Waterford, among them Nia Segamain.[[cite:ro-deisi-wiki]]",
    "## The Protector",
    "The word Protector on the stone at Castell Dwyran may be a Roman title of honour, given to an ancestor of the king and handed down in his family into the sixth century.[[cite:ro-vortipor-wiki]] Vortiporius ruled a land much like the modern counties of Pembrokeshire and Carmarthenshire, and his stone stood by the church next to a meadow still known as Parc yr Eglwys.[[cite:ro-vortipor-wiki]]",
], cy=[
    "## Pobl o Fumu",
    "Yn Iwerddon pobl o’r de oedd y Déisi. Roedd un gangen ohonynt, y Déisi Muman, yn rheoli teyrnas a gwmpasai’r hyn sydd heddiw’n Swydd Waterford a De Tipperary.[[cite:ro-deisi-wiki]] Mae’r hanes Gwyddelig yn dechrau â’u crwydro: mae’n sôn am lwyth o’r enw’r Dál Fiachach Suighe, a yrrwyd o Tara gan eu perthynas eu hunain, yr uchel frenin Cormac mac Airt.[[cite:ro-deisi-wiki]]",
    "Yn oes y Rhufeiniaid, cofnodir i lawer o’r Déisi ymsefydlu ar hyd arfordiroedd gorllewinol Prydain, yn y tiroedd a elwid yn ddiweddarach yn Gymru, Cernyw a Dyfnaint.[[cite:ro-deisi-wiki]] Sylwodd yr ysgolhaig Eoin MacNeill fod rhai enwau cynnar yn achau brenhinoedd Mumu wedi’u cerfio mewn ogam yng ngwlad y Déisi yn Waterford, yn eu plith Nia Segamain.[[cite:ro-deisi-wiki]]",
    "## Yr Amddiffynnydd",
    "Efallai fod y gair Protector ar y garreg yng Nghastell Dwyran yn deitl anrhydedd Rhufeinig, a roddwyd i un o hynafiaid y brenin ac a drosglwyddwyd yn ei deulu hyd y chweched ganrif.[[cite:ro-vortipor-wiki]] Rheolai Gwerthefyr wlad debyg iawn i siroedd modern Penfro a Chaerfyrddin, a safai ei garreg wrth yr eglwys ger dôl a elwir hyd heddiw yn Barc yr Eglwys.[[cite:ro-vortipor-wiki]]",
])

ADD["Macsen Wledig"] = dict(en=[
    "## Soldier of Britain",
    "Britain was not new to Maximus. In his youth he served in Britain in the army of Theodosius the Elder, alongside the future emperor Theodosius, and in 373 he served under Count Theodosius in Africa.[[cite:ro-maximus-wiki]] The Pillar of Eliseg even names a daughter of his, Sevira, and he appears in the lists of the Fifteen Tribes of Wales.[[cite:ro-maximus-wiki]]",
    "In recent years archaeologists have found a Roman fort, never recorded before, near Frenni Fawr in the west of Wales, with pottery, roof tiles and coins of the late fourth century. The country around it appears in the medieval stories of Macsen.[[cite:ro-maximus-wiki]]",
], cy=[
    "## Milwr Prydain",
    "Nid oedd Prydain yn newydd i Facsen. Yn ei ieuenctid gwasanaethodd ym Mhrydain ym myddin Theodosius yr Hynaf, ochr yn ochr â’r darpar ymerawdwr Theodosius, ac yn 373 gwasanaethodd dan y Cownt Theodosius yn Affrica.[[cite:ro-maximus-wiki]] Mae Colofn Eliseg hyd yn oed yn enwi merch iddo, Sevira, ac mae’n ymddangos yn rhestrau Pymtheg Llwyth Cymru.[[cite:ro-maximus-wiki]]",
    "Yn y blynyddoedd diwethaf mae archaeolegwyr wedi dod o hyd i gaer Rufeinig, na chofnodwyd erioed o’r blaen, ger Frenni Fawr yng ngorllewin Cymru, gyda chrochenwaith, teils to a darnau arian o ddiwedd y bedwaredd ganrif. Mae’r wlad o’i chwmpas yn ymddangos yn straeon canoloesol Macsen.[[cite:ro-maximus-wiki]]",
])

ADD["Patrick taken by Irish raiders"] = dict(en=[
    "## The fort of Coelbren",
    "The Roman fort beside Banwen was dug in 1904 and 1905 by Colonel W. Ll. Morgan, who named it Coelbren Fort after the nearby village. The marching camp, the fort and a stretch of the Roman road are all scheduled monuments today.[[cite:ro-banwen-wiki]] The historian J. B. Bury, in his life of Saint Patrick, also named Banwen as Patrick’s probable birthplace.[[cite:ro-banwen-wiki]]",
], cy=[
    "## Caer y Coelbren",
    "Cloddiwyd y gaer Rufeinig ger Banwen yn 1904 a 1905 gan y Cyrnol W. Ll. Morgan, a’i henwodd yn Gaer Coelbren ar ôl y pentref cyfagos. Mae’r gwersyll ymdeithio, y gaer a darn o’r ffordd Rufeinig i gyd yn henebion cofrestredig heddiw.[[cite:ro-banwen-wiki]] Enwodd yr hanesydd J. B. Bury hefyd, yn ei fywgraffiad o Sant Padrig, Fanwen fel man geni tebygol Padrig.[[cite:ro-banwen-wiki]]",
])
