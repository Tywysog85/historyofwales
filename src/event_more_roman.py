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
    "Before the Romans came, Caradog’s father Cynfelyn had long ruled the south-east of Britain from Camulodunon, and his coins show a powerful and wealthy king. He is last heard of in AD 40, when he drove out his own son Amminius, who fled to the emperor Gaius. When the old king died, his lands were thrown into confusion, and that was the moment Rome chose to invade.[[cite:g43-lloyd-claudius]]",
    "## Against fifty thousand",
    "The four legions of Aulus Plautius, the Second, the Ninth, the Fourteenth and the Twentieth, together with a great body of auxiliaries, made an army of not less than fifty thousand men. Against them stood two sons of Cynfelyn, Caradog and Togodumnus, and Togodumnus died in the course of the war.[[cite:g43-lloyd-claudius,ro-dio60]]",
    "The first great prize of the invaders was Camulodunon, the seat of Cynfelyn and of his sons. It became the centre of the Roman province, with a temple to the deified Claudius and a colony of veteran soldiers.[[cite:g43-lloyd-claudius,ro-dio60]] Caradog had lost his father’s capital, but he still had the west, and the peoples of the west, the Silures and the Ordovices, would stand by him.",
], cy=[
    "## Tywysog teyrnas a dyfai",
    "Cyn i’r Rhufeiniaid ddod, roedd Cynfelyn, tad Caradog, wedi llywodraethu de-ddwyrain Prydain ers amser hir o Gamulodunon, ac mae ei ddarnau arian yn dangos brenin nerthol a chyfoethog. Clywir amdano ddiwethaf yn 40 OC, pan yrrodd ei fab ei hun, Amminius, allan, a ffodd hwnnw at yr ymerawdwr Gaius. Pan fu farw’r hen frenin, taflwyd ei diroedd i ddryswch, a dyna’r adeg a ddewisodd Rhufain i ymosod.[[cite:g43-lloyd-claudius]]",
    "## Yn erbyn hanner can mil",
    "Roedd pedair lleng Aulus Plautius, yr Ail, y Nawfed, y Bedwaredd ar Ddeg a’r Ugeinfed, ynghyd â llu mawr o filwyr cynorthwyol, yn fyddin o ddim llai na hanner can mil o wŷr. Yn eu herbyn safai dau o feibion Cynfelyn, Caradog a Togodumnus, a bu farw Togodumnus yn ystod y rhyfel.[[cite:g43-lloyd-claudius,ro-dio60]]",
    "Gwobr fawr gyntaf y goresgynwyr oedd Camulodunon, llys Cynfelyn a’i feibion. Daeth yn ganolfan y dalaith Rufeinig, gyda theml i’r duw Claudius a gwladfa o gyn-filwyr.[[cite:g43-lloyd-claudius,ro-dio60]] Roedd Caradog wedi colli prifddinas ei dad, ond roedd y gorllewin ganddo o hyd, a byddai pobloedd y gorllewin, y Silwriaid a’r Ordoficiaid, yn sefyll gydag ef.",
])

ADD["Rome meets the Deceangli"] = dict(en=[
    "## The greatest hillfort in Wales",
    "The largest of the hillforts of the Clwydian Range, and the largest in Wales, is Penycloddiau, 440 metres up, closing in 19 hectares of the hilltop. The University of Liverpool dug there from 2012 to 2018.[[cite:e3-penycloddiau]] They found that people had first fenced the hill with an oak palisade in the twelfth to tenth centuries BC, and that a rampart of timber and stone was built there later and burned in about 820 BC. Stone ramparts followed, and a house platform inside was dated to the second century BC, not long before the Romans came.[[cite:e3-penycloddiau]]",
    "## Canovium",
    "To the west, at Caerhun in the Conwy valley, Rome built the auxiliary fort of Canovium on a ridge above the river. It was held, with some breaks, from Agricola’s campaign of 77 or 78 into the fourth century.[[cite:g28-coflein-canovium]] From Canovium, it seems, began the northern stretch of the road later called Sarn Helen, a well-marked track over the hills between Dolwyddelan and Ffestiniog.[[cite:g43-lloyd-roads]]",
    "## Stamped with their name",
    "The Romans soon set the land of the Deceangli to work. Great heaps of slag, half-melted lead and lead ore have been found along the coast near Flint, with Roman coins among them, for the lead of the hills was smelted here as a regular industry. The pigs of lead made here were stamped with the name of the people, and two of them, found near Chester, are kept in the Grosvenor Museum. All are of early date, showing that the mines were busy within a few years of the founding of Chester.[[cite:g43-lloyd-decangi]]",
    "Rome stayed. At Prestatyn, on the coast of the Deceangli, a Roman bath house was built in about 120 by the Twentieth Legion, and a cold room and plunge bath were added later. Digging began there in 1934, and the bath house in Melyd Avenue was uncovered in the excavations of 1984.[[cite:g24-coflein-prestatynroman,g24-ptc-bathhouse]] The hills of the Deceangli had been the first in Wales to see the legions, and their lead and their name had travelled with them into the Roman world.",
], cy=[
    "## Bryngaer fwyaf Cymru",
    "Y fwyaf o fryngaerau Bryniau Clwyd, a’r fwyaf yng Nghymru, yw Pen-y-cloddiau, 440 metr i fyny, yn cau 19 hectar o ben y bryn. Bu Prifysgol Lerpwl yn cloddio yno o 2012 i 2018.[[cite:e3-penycloddiau]] Cawsant fod pobl wedi amgylchynu’r bryn gyntaf â phalis derw yn y ddeuddegfed i’r ddegfed ganrif CC, a bod rhagfur o bren a cherrig wedi’i godi yno’n ddiweddarach a’i losgi tua 820 CC. Dilynodd rhagfuriau cerrig, a dyddiwyd llwyfan tŷ y tu mewn i’r ail ganrif CC, heb fod yn hir cyn i’r Rhufeiniaid ddod.[[cite:e3-penycloddiau]]",
    "## Canovium",
    "I’r gorllewin, yng Nghaerhun yn nyffryn Conwy, cododd Rhufain gaer ategol Canovium ar grib uwchben yr afon. Fe’i daliwyd, gyda rhai bylchau, o ymgyrch Agricola yn 77 neu 78 hyd y bedwaredd ganrif.[[cite:g28-coflein-canovium]] O Ganovium, mae’n debyg, y cychwynnai rhan ogleddol y ffordd a elwir yn ddiweddarach yn Sarn Helen, llwybr amlwg dros y bryniau rhwng Dolwyddelan a Ffestiniog.[[cite:g43-lloyd-roads]]",
    "## Wedi’u stampio â’u henw",
    "Buan y rhoddodd y Rhufeiniaid dir y Deceangli ar waith. Cafwyd tomenni mawr o sorod, plwm hanner-toddedig a mwyn plwm ar hyd yr arfordir ger y Fflint, a darnau arian Rhufeinig yn eu plith, oherwydd toddid plwm y bryniau yma fel diwydiant cyson. Stampiwyd y moch plwm a wnaed yma ag enw’r bobl, a chedwir dau ohonynt, a gafwyd ger Caer, yn Amgueddfa Grosvenor. Maent i gyd yn gynnar, gan ddangos bod y mwyngloddiau’n brysur o fewn ychydig flynyddoedd i sefydlu Caer.[[cite:g43-lloyd-decangi]]",
    "Arhosodd Rhufain. Ym Mhrestatyn, ar arfordir y Deceangli, codwyd baddondy Rhufeinig tua 120 gan yr Ugeinfed Lleng, ac ychwanegwyd ystafell oer a baddon trochi yn ddiweddarach. Dechreuwyd cloddio yno yn 1934, a datgelwyd y baddondy yn Rhodfa Melyd yng nghloddiadau 1984.[[cite:g24-coflein-prestatynroman,g24-ptc-bathhouse]] Bryniau’r Deceangli oedd y cyntaf yng Nghymru i weld y llengoedd, ac roedd eu plwm a’u henw wedi teithio gyda hwy i’r byd Rhufeinig.",
])

ADD["Caratacus’s last stand"] = dict(en=[
    "## The forts of Caradog",
    "Two hills in Shropshire, on the old border of the Welsh, carry his name: Caer Caradoc, in Welsh Caer Caradog, the fort of Caradog. One stands near Church Stretton; the other, near Clun, is also known as Gaer Ditches. The historian J. E. Lloyd thought the name might keep a faint memory of Caradog’s war.[[cite:g43-lloyd-caratacus]] People have long believed that one of them saw the last battle.",
    "## The hills of Powys",
    "Others look further west, into Powys, to Cefn Carnedd near Llanidloes or to the Breiddin near Welshpool. Tacitus tells only of lofty hills where stones were piled up as a rampart wherever the slopes were gentle, with a river of varying depth in front, in the country of the Ordovices.[[cite:g43-lloyd-caratacus,ro-annals12]]",
    "## The son who fought on",
    "Geoffrey of Monmouth tells of a son of Cynfelyn who went on fighting Rome after his elder brother fell. He calls the brothers Guiderius and Arviragus: when Guiderius was slain, Arviragus put on his brother’s armour and led the Britons on as though the king still lived.[[cite:g43-geoffrey-arviragus]] The story of a son of the great king who would not give in had never been forgotten.",
], cy=[
    "## Caerau Caradog",
    "Mae dau fryn yn Swydd Amwythig, ar hen ffin y Cymry, yn cario ei enw: Caer Caradoc, yn Gymraeg Caer Caradog. Saif un ger Church Stretton; gelwir y llall, ger Clun, hefyd yn Gaer Ditches. Credai’r hanesydd J. E. Lloyd y gallai’r enw gadw rhyw gof gwan am ryfel Caradog.[[cite:g43-lloyd-caratacus]] Mae pobl wedi credu ers tro mai ar un ohonynt y bu’r frwydr olaf.",
    "## Bryniau Powys",
    "Mae eraill yn edrych ymhellach i’r gorllewin, i Bowys, at Gefn Carnedd ger Llanidloes neu at y Breiddin ger y Trallwng. Ni ddywed Tacitus ond am fryniau uchel lle pentyrrwyd cerrig yn rhagfur lle bynnag yr oedd y llethrau’n esmwyth, ac afon o ddyfnder amrywiol o’u blaen, yng ngwlad yr Ordoficiaid.[[cite:g43-lloyd-caratacus,ro-annals12]]",
    "## Y mab a ymladdodd ymlaen",
    "Mae Sieffre o Fynwy yn sôn am fab i Gynfelyn a ddaliodd i ymladd yn erbyn Rhufain wedi i’w frawd hŷn syrthio. Guiderius ac Arviragus yw ei enwau ar y brodyr: pan laddwyd Guiderius, gwisgodd Arviragus arfwisg ei frawd ac arwain y Brythoniaid ymlaen fel petai’r brenin yn fyw o hyd.[[cite:g43-geoffrey-arviragus]] Nid oedd hanes mab y brenin mawr na fyddai’n ildio erioed wedi’i anghofio.",
])

ADD["Caratacus speaks in Rome"] = dict(en=[
    "## One name in many tongues",
    "The old writers could not agree how to spell him: in the English of the old translation of Tacitus he is Caractacus, and in Cassius Dio he is Caratacus.[[cite:ro-annals12,ro-dio60]] In Welsh the name is Caradog, and Welsh kings bore it after him, such as Caradog ap Gruffudd, who ruled in Gwent and Morgannwg in the eleventh century.[[cite:k3-caradog-dwb,pk-iestyn-dwb]] Whatever the spelling, the man who spoke before Claudius has a name that is still given to children in Wales today.",
], cy=[
    "## Un enw mewn sawl iaith",
    "Ni allai’r hen awduron gytuno sut i sillafu ei enw: yn Saesneg yr hen gyfieithiad o Tacitus Caractacus yw, ac yn Cassius Dio Caratacus.[[cite:ro-annals12,ro-dio60]] Yn Gymraeg Caradog yw’r enw, a bu brenhinoedd Cymreig yn ei ddwyn ar ei ôl, megis Caradog ap Gruffudd, a lywodraethai yng Ngwent a Morgannwg yn yr unfed ganrif ar ddeg.[[cite:k3-caradog-dwb,pk-iestyn-dwb]] Beth bynnag y sillafiad, mae gan y gŵr a lefarodd gerbron Claudius enw a roddir i blant yng Nghymru heddiw.",
])

ADD["The Silures defeat a legion"] = dict(en=[
    "## The strongholds of the Silures",
    "The Silures left their mark on the hills of Gwent and Morgannwg. The hillfort of Llanmelin, two kilometres north of Caerwent, was lived in through the first century, and it has been taken for their chief centre before the Romans came; its people may well have moved down to the new town of Caerwent, for Llanmelin seems to have been left about AD 75.[[cite:g43-cadw-llanmelin,g43-guest-caerwent]] They lived in round houses of timber and mud, kept cattle, sheep and pigs, used pottery, smelted copper and carved the antlers of red deer.[[cite:g43-cadw-llanmelin]]",
    "Above Caerleon itself, the ground climbs steeply to Lodge Wood and its hillfort, defended by three lines of massive ramparts and ditches. It closes in some 2.2 hectares, and it was built in the fifth century BC and still in use, with breaks and changes, in the fourth century AD.[[cite:g09-coflein-lodgewood]] When Rome at last came to build its fortress on the Usk below, it built under the eyes of the old stronghold of the Silures.",
    "## A people Rome respected",
    "Tacitus never hid his respect for them. In his life of Agricola, written a generation later, he still called the Silures ‘powerful and warlike’, and said that the general who finally brought them under Roman rule had to overcome the difficulties of their country as well as their courage.[[cite:ro-agricola]] From the Roman side, there could be no finer tribute to the people of the south-east of Wales, who had fought for their freedom for a whole generation.",
], cy=[
    "## Cadarnleoedd y Silwriaid",
    "Gadawodd y Silwriaid eu hôl ar fryniau Gwent a Morgannwg. Roedd pobl yn byw ym mryngaer Llanmelin, ddau gilometr i’r gogledd o Gaer-went, drwy’r ganrif gyntaf, a thybiwyd mai hi oedd eu prif ganolfan cyn i’r Rhufeiniaid ddod; mae’n ddigon posibl i’w phobl symud i lawr i dref newydd Caer-went, oherwydd ymddengys i Lanmelin gael ei gadael tua 75 OC.[[cite:g43-cadw-llanmelin,g43-guest-caerwent]] Roeddent yn byw mewn tai crwn o bren a mwd, yn cadw gwartheg, defaid a moch, yn defnyddio crochenwaith, yn toddi copr ac yn cerfio cyrn ceirw coch.[[cite:g43-cadw-llanmelin]]",
    "Uwchben Caerllion ei hun, mae’r tir yn dringo’n serth i Goed y Lodge a’i bryngaer, a amddiffynnir gan dair rhes o ragfuriau a ffosydd enfawr. Mae’n cau tua 2.2 hectar, a chodwyd hi yn y bumed ganrif CC ac roedd yn dal i gael ei defnyddio, gyda bylchau a newidiadau, yn y bedwaredd ganrif OC.[[cite:g09-coflein-lodgewood]] Pan ddaeth Rhufain o’r diwedd i godi ei chaer ar yr Wysg islaw, fe’i cododd dan lygaid hen gadarnle’r Silwriaid.",
    "## Pobl a barchai Rhufain",
    "Ni chuddiodd Tacitus erioed ei barch atynt. Yn ei fywgraffiad o Agricola, a ysgrifennwyd genhedlaeth yn ddiweddarach, galwodd y Silwriaid yn ‘bwerus a rhyfelgar’ o hyd, a dywedodd fod rhaid i’r cadfridog a’u dygodd o’r diwedd dan reolaeth Rufeinig orchfygu anawsterau eu gwlad yn ogystal â’u dewrder.[[cite:ro-agricola]] O ochr Rhufain, ni allai fod teyrnged well i bobl de-ddwyrain Cymru, a fu’n ymladd am eu rhyddid am genhedlaeth gyfan.",
])

ADD["A fortress at Usk"] = dict(en=[
    "## A base for the conquest",
    "The fortress was built in about AD 55, in the time of the governor Aulus Didius Gallus, probably by the Twentieth Legion, as the base for the conquest of south Wales. It covered 19.5 hectares, with a rampart of clay and turf faced with timber, wooden towers and a gate on each side.[[cite:g09-usk-civic,g37-mw-usk]] Even after the legion left for Wroxeter in 66 or 67, Rome did not give the place up. A small garrison stayed on until 74 or 75, when the new fortress at Caerleon, eight miles downstream, was ready.[[cite:g37-mw-usk]] A settlement grew up on the old streets of the fortress, and it lasted until the end of Roman rule.[[cite:g09-coflein-usk]]",
    "## Gerald at Usk",
    "More than a thousand years later, the place was busy again. In 1188 Archbishop Baldwin and Gerald of Wales came through Gwent preaching the crusade, and when they reached the castle of Usk, Gerald wrote, ‘a multitude of persons’ took the cross.[[cite:me-gerald-itin]] The men of Gwent, he added, were more expert in archery than those of any other part of Wales, and their longbows were made not of horn or yew but of wild elm.[[cite:me-gerald-itin]]",
    "## A small town with a long story",
    "The castle of Usk, on the hill above the little market town, was raised by the de Clares, and it is still a home: the family of its present owners has lived there since the 1920s.[[cite:g43-cadw-uskcastle]] The parish church of St Mary was once the church of a priory of Benedictine nuns, settled here by Richard de Clare before 1135.[[cite:g09-monwales-usk]] Adam of Usk, the lawyer and chronicler who copied Owain Glyndŵr’s letter to the king of Scots into his chronicle, came from the town; he died early in 1430 and was buried in the priory church, where his epitaph in the Welsh cywydd metre can still be seen.[[cite:pg-adam-dwb,otd-adam-usk]] The naturalist Alfred Russel Wallace, who reached the theory of evolution at the same time as Darwin, was born at Kensington Cottage, Usk, on 8 January 1823.[[cite:pi-arw-dwb]] In 2016 it won its thirty-fifth Wales in Bloom title in a row.[[cite:g09-beacon-bloom]]",
], cy=[
    "## Sylfaen i’r goresgyniad",
    "Codwyd y gaer tua OC 55, yn amser y llywodraethwr Aulus Didius Gallus, gan yr Ugeinfed Leng yn ôl pob tebyg, yn sylfaen i oresgyn de Cymru. Roedd yn cwmpasu 19.5 hectar, gyda rhagfur o glai a thywyrch wedi ei wynebu â phren, tyrau pren a phorth ar bob ochr.[[cite:g09-usk-civic,g37-mw-usk]] Hyd yn oed wedi i’r lleng adael am Wroxeter yn 66 neu 67, ni roddodd Rhufain y lle i fyny. Arhosodd garsiwn bach hyd 74 neu 75, pan oedd y gaer newydd yng Nghaerllion, wyth milltir i lawr yr afon, yn barod.[[cite:g37-mw-usk]] Tyfodd anheddiad ar hen strydoedd y gaer, a pharhaodd hyd ddiwedd y rheolaeth Rufeinig.[[cite:g09-coflein-usk]]",
    "## Gerallt ym Mrynbuga",
    "Fwy na mil o flynyddoedd yn ddiweddarach, roedd y lle’n brysur eto. Yn 1188 daeth yr Archesgob Baldwin a Gerallt Gymro trwy Went yn pregethu’r groesgad, a phan gyraeddasant gastell Brynbuga, ysgrifennodd Gerallt, cymerodd ‘tyrfa o bobl’ y groes.[[cite:me-gerald-itin]] Roedd gwŷr Gwent, ychwanegodd, yn fwy medrus mewn saethyddiaeth na rhai unrhyw ran arall o Gymru, ac nid o gorn nac ywen y gwnaed eu bwâu hir ond o lwyfen wyllt.[[cite:me-gerald-itin]]",
    "## Tref fach a hanes hir",
    "Codwyd castell Brynbuga, ar y bryn uwchben y dref farchnad fach, gan y de Clares, ac mae’n gartref o hyd: mae teulu’r perchnogion presennol wedi byw yno ers y 1920au.[[cite:g43-cadw-uskcastle]] Eglwys priordy o leianod Benedictaidd, a sefydlwyd yma gan Richard de Clare cyn 1135, oedd eglwys blwyf y Santes Fair gynt.[[cite:g09-monwales-usk]] Hanai Adda o Frynbuga, y cyfreithiwr a’r croniclwr a gopïodd lythyr Owain Glyndŵr at frenin yr Alban i’w gronicl, o’r dref; bu farw’n gynnar yn 1430 a’i gladdu yn eglwys y priordy, lle gellir gweld ei feddargraff ar fesur y cywydd o hyd.[[cite:pg-adam-dwb,otd-adam-usk]] Ganwyd y naturiaethwr Alfred Russel Wallace, a gyrhaeddodd ddamcaniaeth esblygiad yr un pryd â Darwin, yn Kensington Cottage, Brynbuga, ar 8 Ionawr 1823.[[cite:pi-arw-dwb]] Yn 2016 enillodd Gymru yn ei Blodau am y bymthegfed waith ar hugain yn olynol.[[cite:g09-beacon-bloom]]",
])

ADD["Brân Fendigaid brings the faith from Rome"] = dict(en=[
    "## The son of Llŷr",
    "Brân was the son of Llŷr and Penarddun, and the brother of Branwen and Manawydan.[[cite:g01-parker-branwen]] His name is the Welsh brân, the raven or crow.[[cite:g43-lbs-bran]] The old poets knew him well: in the Book of Taliesin, in the song sung before the sons of Llŷr, the poet says ‘Bum y gan vran yn Iwerdon’, I was with Brân in Ireland.[[cite:g43-taliesin-llyr]]",
    "## A bridge for his people",
    "In the Mabinogi, Brân crossed to Ireland with a host gathered from the seven score and fourteen districts of the Island. When the Irish broke the bridge over a river to stop him, he lay down across the water so that his army could march over him, and said that he who would be a leader must be a bridge: ‘A fo ben, bid bont.’[[cite:g01-parker-branwen]] The saying is still used in Wales today.",
    "After his death his followers kept his head with them, and it spoke to them still. They spent seven years feasting at Harlech and eighty years on Gwales, the island usually taken to be Grassholm off Dyfed, without feeling the time pass.[[cite:g01-parker-branwen]]",
], cy=[
    "## Mab Llŷr",
    "Roedd Brân yn fab i Lŷr a Phenarddun, ac yn frawd i Franwen a Manawydan.[[cite:g01-parker-branwen]] Ystyr ei enw yw’r aderyn, y frân.[[cite:g43-lbs-bran]] Roedd yr hen feirdd yn ei adnabod yn dda: yn Llyfr Taliesin, yn y gerdd a ganwyd gerbron meibion Llŷr, dywed y bardd ‘Bum y gan vran yn Iwerdon’, bûm gyda Brân yn Iwerddon.[[cite:g43-taliesin-llyr]]",
    "## Pont i’w bobl",
    "Yn y Mabinogi, croesodd Brân i Iwerddon gyda llu wedi’i gasglu o saith ugain a phedair ar ddeg o wledydd yr Ynys. Pan dorrodd y Gwyddyl y bont dros afon i’w rwystro, gorweddodd ar draws y dŵr fel y gallai ei fyddin gerdded drosto, a dywedodd fod rhaid i’r sawl a fyddai’n arweinydd fod yn bont: ‘A fo ben, bid bont.’[[cite:g01-parker-branwen]] Defnyddir y dywediad yng Nghymru heddiw.",
    "Wedi ei farw cadwodd ei ddilynwyr ei ben gyda hwy, ac roedd yn dal i siarad â hwy. Treuliasant saith mlynedd yn gwledda yn Harlech a phedwar ugain mlynedd ar Wales, yr ynys a elwir yn Saesneg yn Grassholm, oddi ar Ddyfed, heb deimlo’r amser yn mynd heibio.[[cite:g01-parker-branwen]]",
])

ADD["Rome attacks Ynys Môn"] = dict(en=[
    "## The general",
    "Suetonius Paulinus was one of the most famous soldiers of his day. Nineteen years before, putting down a revolt in Mauretania in north Africa, he had become the first Roman to cross the Atlas Mountains. He came to Britain as governor in 58, and among the young officers on his staff was Agricola, who would one day finish the conquest of Wales.[[cite:g43-bbc-suetonius,g43-lloyd-mona]]",
    "For the crossing he built flat-bottomed boats for the foot soldiers, while the cavalry forded the shallows or swam beside their horses. Once ashore, the Romans overwhelmed the defenders and cut down the sacred groves.[[cite:dr-tacitus,g43-lloyd-mona]]",
    "## The island of many names",
    "The Welsh have given Môn many names. Of old it was called Ynys Dywyll, the Shady Isle, and Ynys y Cedairn, the Isle of the Mighty, for its heroes. Gerald of Wales gave the old saying Môn Mam Cymru, Môn the Mother of Wales, for the corn it grew.[[cite:g10-lewis-anglesey,g10-gerald-mona]] Near Llanidan stands Castell Bryn Gwyn, a ritual henge of the New Stone Age that was later made into a defended enclosure, and was still in use, with Roman pottery, in the late first century AD.[[cite:g43-coflein-bryngwyn]]",
    "Seventeen centuries later the vicar of Llanidan, the antiquary Henry Rowlands, wrote Mona Antiqua Restaurata, printed in 1723, to show that Môn had been the chief seat of the Druids.[[cite:dr-rowlands]]",
], cy=[
    "## Y cadfridog",
    "Roedd Suetonius Paulinus yn un o filwyr enwocaf ei oes. Bedair blynedd ar bymtheg ynghynt, wrth roi terfyn ar wrthryfel ym Mauretania yng ngogledd Affrica, ef oedd y Rhufeiniwr cyntaf i groesi mynyddoedd yr Atlas. Daeth i Brydain yn llywodraethwr yn 58, ac ymhlith y swyddogion ifanc ar ei staff roedd Agricola, a fyddai un diwrnod yn gorffen concwest Cymru.[[cite:g43-bbc-suetonius,g43-lloyd-mona]]",
    "Ar gyfer y croesi adeiladodd gychod gwaelod-gwastad i’r milwyr traed, tra rhydiai’r marchogion y basddwr neu nofio wrth ochr eu ceffylau. Wedi glanio, trechodd y Rhufeiniaid yr amddiffynwyr a thorri’r llwyni sanctaidd i lawr.[[cite:dr-tacitus,g43-lloyd-mona]]",
    "## Ynys yr enwau lawer",
    "Mae’r Cymry wedi rhoi llawer o enwau i Fôn. Gynt fe’i gelwid yn Ynys Dywyll, yr ynys gysgodol, ac Ynys y Cedairn, am ei harwyr. Rhoddodd Gerallt Gymro’r hen ddihareb Môn Mam Cymru, am yr ŷd a dyfai.[[cite:g10-lewis-anglesey,g10-gerald-mona]] Ger Llanidan saif Castell Bryn Gwyn, henge ddefodol o Oes Newydd y Cerrig a drowyd wedyn yn glostir amddiffynnol, ac a oedd yn dal i gael ei ddefnyddio, gyda chrochenwaith Rhufeinig, ar ddiwedd y ganrif gyntaf OC.[[cite:g43-coflein-bryngwyn]]",
    "Ddwy ganrif ar bymtheg yn ddiweddarach ysgrifennodd ficer Llanidan, yr hynafiaethydd Henry Rowlands, Mona Antiqua Restaurata, a argraffwyd yn 1723, i ddangos mai Môn oedd prif gartref y Derwyddon.[[cite:dr-rowlands]]",
])

ADD["Môn is saved by Boudica"] = dict(en=[
    "## The Victorious",
    "Her name means what she was. Boudica comes from the old word ‘boudi’, victory, the root of Welsh budd and buddugol, and in 1716 Theophilus Evans called her Buddug in Drych y Prif Oesoedd.[[cite:g43-lloyd-mona]] Her people, the Iceni of what are now Norfolk and Suffolk, had come into the Roman province of their own will, never beaten in battle, and they learned only later that they were counted a subject people.[[cite:g43-lloyd-eceni]] Cassius Dio says that before the fighting she called on Andraste, the goddess of victory of the Britons.[[cite:g43-dio-62]]",
    "## A legion beaten",
    "Paulinus was not the only Roman commander caught out. Petillius Cerialis, commanding the Ninth Legion, the Legio IX Hispana, marched to the rescue of Camulodunum, and Buddug’s army routed the legion and cut down its foot soldiers to a man; Cerialis escaped with his cavalry to his camp.[[cite:g43-tacitus-a14]]",
    "## A heroine of Britain",
    "In later centuries she became one of the great heroines of the island. Thomas Thornycroft’s most famous work is the colossal bronze of the queen and her daughters at the northern end of Westminster Bridge: begun in 1856, it was cast after his death under the eye of his son Hamo and unveiled in 1902.[[cite:g43-pssa-thornycroft]]",
    "Her rising drew the legions away from the Menai at the very moment the island seemed lost, and Môn had seventeen more years of freedom because of her.",
], cy=[
    "## Y Fuddugol",
    "Mae ei henw’n dweud beth oedd hi. Daw Boudica o’r hen air ‘boudi’, buddugoliaeth, gwreiddyn y geiriau Cymraeg budd a buddugol, ac yn 1716 galwodd Theophilus Evans hi’n Buddug yn Drych y Prif Oesoedd.[[cite:g43-lloyd-mona]] Roedd ei phobl, Iceni yr hyn sydd heddiw’n Norfolk a Suffolk, wedi dod i’r dalaith Rufeinig o’u gwirfodd, heb eu trechu mewn brwydr, a dim ond yn ddiweddarach y dysgasant eu bod yn cael eu cyfrif yn bobl ddeiliad.[[cite:g43-lloyd-eceni]] Dywed Cassius Dio iddi, cyn yr ymladd, alw ar Andraste, duwies buddugoliaeth y Brythoniaid.[[cite:g43-dio-62]]",
    "## Lleng wedi’i threchu",
    "Nid Paulinus oedd yr unig gadlywydd Rhufeinig a gafodd ei ddal. Gorymdeithiodd Petillius Cerialis, pennaeth y Nawfed Lleng, y Legio IX Hispana, i achub Camulodunum, a chwalodd byddin Buddug y lleng a lladd ei gwŷr traed bob un; dihangodd Cerialis gyda’i farchoglu i’w wersyll.[[cite:g43-tacitus-a14]]",
    "## Arwres Prydain",
    "Yn y canrifoedd wedyn daeth yn un o arwresau mawr yr ynys. Gwaith enwocaf Thomas Thornycroft yw’r cerflun efydd anferth o’r frenhines a’i merched ym mhen gogleddol Pont Westminster: fe’i dechreuwyd yn 1856, ei gastio ar ôl ei farw dan ofal ei fab Hamo, a’i ddadorchuddio yn 1902.[[cite:g43-pssa-thornycroft]]",
    "Tynnodd ei gwrthryfel y llengoedd oddi wrth y Fenai ar yr union adeg yr oedd yr ynys fel petai ar goll, a chafodd Môn ddwy flynedd ar bymtheg yn rhagor o ryddid o’i herwydd.",
])

ADD["Joseph of Arimathea comes to Ynys Wydrin"] = dict(en=[
    "## The early writers",
    "The idea that the faith reached Britain in the time of the apostles is far older than the abbey’s books. Eusebius of Caesarea, the first great historian of the Church, wrote about 315 that some of Christ’s disciples had crossed the Ocean to the islands called British. Hilary of Poitiers wrote too that the apostles had built many churches and made many dwellings for God, even in the islands of the Ocean.[[cite:g43-hs-councils]]",
    "## A British abbey",
    "Glastonbury stayed in the hands of the Britons long after the Saxons came. William of Malmesbury saw there an ancient charter of 601, granted by a king of Dumnonia to Worgret, abbot of Ynys Wydrin, and he named two more British abbots, Lodemund and Bregored, before the first English abbot, Berthwald. Almost alone, the abbey carried the traditions of the British church unbroken into Saxon times, and it was counted with Llanilltud Fawr among the three perpetual choirs of the Island.[[cite:g43-vch-glastonbury]] The Old Church itself, by tradition built of wattles, was honoured for centuries: when the abbey was rebuilt in the twelfth century it was kept standing, until fire swept the monastery in 1184.[[cite:g43-vch-glastonbury9]]",
], cy=[
    "## Yr awduron cynnar",
    "Mae’r syniad i’r ffydd gyrraedd Prydain yn oes yr apostolion yn llawer hŷn na llyfrau’r abaty. Ysgrifennodd Eusebius o Gesarea, hanesydd mawr cyntaf yr Eglwys, tua 315 fod rhai o ddisgyblion Crist wedi croesi’r Cefnfor i’r ynysoedd a elwir yn Brydeinig. Ysgrifennodd Hilari o Poitiers hefyd fod yr apostolion wedi codi llawer o eglwysi a pharatoi llawer o drigfannau i Dduw, hyd yn oed yn ynysoedd y Cefnfor.[[cite:g43-hs-councils]]",
    "## Abaty Brythonig",
    "Arhosodd Ynys Wydrin yn nwylo’r Brythoniaid ymhell wedi i’r Saeson ddod. Gwelodd William o Malmesbury yno siarter hynafol o 601, a roddwyd gan frenin Dyfnaint i Worgret, abad Ynys Wydrin, ac enwodd ddau abad Brythonig arall, Lodemund a Bregored, cyn yr abad Seisnig cyntaf, Berthwald. Bron yn unig, cariodd yr abaty draddodiadau’r eglwys Frythonig yn ddi-dor hyd at oes y Saeson, ac fe’i cyfrifid gyda Llanilltud Fawr ymhlith tri chôr dyfal yr Ynys.[[cite:g43-vch-glastonbury]] Cafodd yr Hen Eglwys ei hun, a godwyd yn ôl traddodiad o blethwaith, ei pharchu am ganrifoedd: pan ailgodwyd yr abaty yn y ddeuddegfed ganrif fe’i cadwyd ar ei thraed, nes i dân ysgubo’r fynachlog yn 1184.[[cite:g43-vch-glastonbury9]]",
])

ADD["Frontinus and the Silures"] = dict(en=[
    "## A soldier and a builder",
    "Frontinus rose to be consul three times, and he was a man of noble simplicity. Refusing a monument to his memory, he said: ‘The expense is unnecessary; our memory will endure if we have deserved it by our life.’[[cite:g37-lacus-frontinus,g43-lloyd-frontinus]] He had already served in the war that Julius Civilis began in Gaul, and he later wrote that the city of the Lingones came back to its loyalty and handed over to him seventy thousand armed men.[[cite:g43-frontinus-strat]]",
    "## Keeper of the waters",
    "His book on the water supply of Rome, De Aquis, is still read: early in the second century he was called on to run the city’s water, put an end to the theft of it, and wrote down what he had learned.[[cite:g37-lacus-frontinus,g43-lloyd-frontinus]]",
    "The man Rome chose to face the Silures was one of the cleverest of his age. It took such a man, and the strength of a whole legion in a new fortress, to bring them under its rule.",
], cy=[
    "## Milwr ac adeiladwr",
    "Cododd Frontinus i fod yn gonswl dair gwaith, ac roedd yn ŵr syml ac urddasol. Gan wrthod cofeb iddo’i hun, dywedodd: ‘Mae’r gost yn ddiangen; fe bery ein cof os haeddasom hynny trwy ein buchedd.’[[cite:g37-lacus-frontinus,g43-lloyd-frontinus]] Roedd eisoes wedi gwasanaethu yn y rhyfel a ddechreuodd Julius Civilis yng Ngâl, ac ysgrifennodd yn ddiweddarach i ddinas y Lingones ddychwelyd at ei theyrngarwch a throsglwyddo iddo saith deg mil o wŷr arfog.[[cite:g43-frontinus-strat]]",
    "## Ceidwad y dyfroedd",
    "Darllenir ei lyfr ar gyflenwad dŵr Rhufain, De Aquis, o hyd: ar ddechrau’r ail ganrif galwyd arno i ofalu am ddŵr y ddinas, rhoddodd ben ar ei ddwyn, ac ysgrifennodd yr hyn a ddysgodd.[[cite:g37-lacus-frontinus,g43-lloyd-frontinus]]",
    "Roedd y gŵr a ddewisodd Rhufain i wynebu’r Silwriaid yn un o ddynion mwyaf deallus ei oes. Roedd angen gŵr o’r fath, a nerth lleng gyfan mewn caer newydd, i’w dwyn dan ei rheolaeth.",
])

ADD["The fortress at Caerleon"] = dict(en=[
    "## The fortress of the legion on the Usk",
    "The Welsh name keeps the memory of the soldiers. Rome named the fortress Isca after the river, and as the standing camp of the Second Augustan Legion it won its Welsh name, Caerllion, the fortress of the legion.[[cite:g43-lloyd-isca]] The Historia Brittonum counts Cair Lion among the ancient cities of the island of Britain, and it says that Arthur’s ninth battle was fought at the City of the Legion.[[cite:g43-hb]]",
    "## A city of saints",
    "Christian Caerleon remembered its saints. Geoffrey of Monmouth tells that Dubricius, Dyfrig, gave up the archbishopric of the City of the Legions to Saint David, and that David, ‘that most holy Archbishop of Caerleon’, died in his own abbey at Mynyw, which he loved above all the other monasteries of his diocese.[[cite:g43-geoffrey-caerleon]] The church of Saint Cadoc, Cadog, stands at the heart of Caerleon: a Norman foundation, rebuilt in the fifteenth century with the tower that still stands, it is the centrepiece of the village.[[cite:g43-cadw-stcadoc]]",
    "## Welsh lords of Caerleon",
    "Long after the legion had gone, Caerleon was ruled by Welsh lords. In 1154 Morgan ab Owain, grandson of King Caradog ap Gruffudd, was recognised by Henry II as lord of Caerleon.[[cite:g09-dwb-morgan-aph]] When the king took Caerleon from his brother Iorwerth ab Owain in 1171, Iorwerth fought on, and on 21 July 1173 he won back its keep. His family held their ancestral seat until the Earl Marshal took it from Morgan ap Hywel after the peace of 1217.[[cite:g43-lloyd2-caerleon]]",
    "## Tennyson at the Hanbury Arms",
    "Caerleon’s fame as the court of Arthur drew Alfred Tennyson there. He stayed at the Hanbury Arms on the quay in 1856, while he was writing part of his Idylls of the King.[[cite:g43-cadw-hanbury]] Long before him, Geoffrey of Monmouth had told how the old king Belinus founded the city on the Usk near the Severn sea, called for many ages Kaerusk, the mother city of Dyfed, and how after the Romans came it was called the City of the Legions, from the legions that wintered there.[[cite:g43-geoffrey-caerleon]]",
], cy=[
    "## Caer y lleng ar Wysg",
    "Mae’r enw Cymraeg yn cadw’r cof am y milwyr. Enwodd Rhufain y gaer yn Isca ar ôl yr afon, ac fel gwersyll sefydlog yr Ail Leng Awgwstaidd enillodd ei henw Cymraeg, Caerllion, caer y lleng.[[cite:g43-lloyd-isca]] Mae’r Historia Brittonum yn cyfrif Cair Lion ymhlith hen ddinasoedd ynys Prydain, a dywed mai yn Ninas y Lleng yr ymladdwyd nawfed frwydr Arthur.[[cite:g43-hb]]",
    "## Dinas y saint",
    "Cofiai Caerllion Gristnogol ei seintiau. Adrodda Sieffre o Fynwy i Ddyfrig roi archesgobaeth Dinas y Llengoedd i fyny i Ddewi Sant, ac i Ddewi, ‘Archesgob sanctaidd Caerllion’, farw yn ei abaty ei hun ym Mynyw, a garai’n fwy na holl fynachlogydd eraill ei esgobaeth.[[cite:g43-geoffrey-caerleon]] Saif eglwys Sant Cadog yng nghalon Caerllion: sefydliad Normanaidd a ailgodwyd yn y bymthegfed ganrif gyda’r tŵr sy’n sefyll o hyd, hi yw canolbwynt y pentref.[[cite:g43-cadw-stcadoc]]",
    "## Arglwyddi Cymreig Caerllion",
    "Ymhell wedi i’r lleng fynd, roedd Caerllion dan arglwyddi Cymreig. Yn 1154 cydnabuwyd Morgan ab Owain, ŵyr y Brenin Caradog ap Gruffudd, gan Harri II yn arglwydd Caerllion.[[cite:g09-dwb-morgan-aph]] Pan gymerodd y brenin Gaerllion oddi ar ei frawd Iorwerth ab Owain yn 1171, ymladdodd Iorwerth ymlaen, ac ar 21 Gorffennaf 1173 adenillodd ei gorthwr. Daliodd ei deulu eu hetifeddiaeth nes i’r Iarll Marshal ei chipio oddi ar Forgan ap Hywel wedi heddwch 1217.[[cite:g43-lloyd2-caerleon]]",
    "## Tennyson yn yr Hanbury Arms",
    "Denodd enw Caerllion fel llys Arthur Alfred Tennyson yno. Arhosodd yn yr Hanbury Arms ar y cei yn 1856, tra ysgrifennai ran o’i Idylls of the King.[[cite:g43-cadw-hanbury]] Ymhell cyn hynny, roedd Sieffre o Fynwy wedi adrodd sut y sefydlodd yr hen frenin Beli y ddinas ar Wysg ger môr Hafren, a elwid am oesoedd lawer yn Kaerusk, mam-ddinas Dyfed, a sut y’i gelwid wedi dyfod y Rhufeiniaid yn Ddinas y Llengoedd, o’r llengoedd a aeafai yno.[[cite:g43-geoffrey-caerleon]]",
])

ADD["Agricola completes the conquest"] = dict(en=[
    "## The people of Mid-Wales",
    "The Ordovices held Mid-Wales, the country that became the Powys of a later age, with the Silures to the south and the Deceangli of Tegeingl to the north-east.[[cite:g43-lloyd-ordovices,g43-lloyd-decangi]] The geographer Ptolemy named two of their towns, Mediolanum and Brannogenium, towards the border with England, though neither has been surely found.[[cite:g43-lloyd-ordovices]]",
    "## A general who knew the island",
    "Agricola had seen Môn before. Seventeen years earlier, as a young officer, he had served as a military tribune in the special confidence of Suetonius Paulinus, the governor who first led the legions to the Menai.[[cite:g43-lloyd-mona,ro-agricola]] Now he came back as governor himself to finish what Paulinus had begun.",
    "## Dinas Dinorwig",
    "No one knows where Agricola fought the Ordovices. Sir John Rhys, followed by the historian J. E. Lloyd, heard their name in Dinorwig, as in Rhyd Orddwy near Rhyl and Cantref Orddwyf in Meirionnydd.[[cite:g43-lloyd-ordovices]] The name is carried by Dinas Dinorwig, a hillfort whose inner wall closes in about a hectare of land within two massive ramparts.[[cite:g43-coflein-dinorwig]] If they were right, the Ordovices are still remembered on the map of Arfon.",
], cy=[
    "## Pobl y canolbarth",
    "Yr Ordoficiaid oedd biau canolbarth Cymru, y wlad a ddaeth yn Bowys oes ddiweddarach, gyda’r Silwriaid i’r de a Deceangli Tegeingl i’r gogledd-ddwyrain.[[cite:g43-lloyd-ordovices,g43-lloyd-decangi]] Enwodd y daearyddwr Ptolemi ddwy o’u trefi, Mediolanum a Brannogenium, tua’r ffin â Lloegr, er na chafwyd yr un ohonynt i sicrwydd.[[cite:g43-lloyd-ordovices]]",
    "## Cadfridog a adwaenai’r ynys",
    "Roedd Agricola wedi gweld Môn o’r blaen. Ddwy flynedd ar bymtheg ynghynt, yn swyddog ifanc, bu’n gwasanaethu’n dribiwn milwrol ac yn uchel yn ymddiriedaeth Suetonius Paulinus, y llywodraethwr a arweiniodd y llengoedd gyntaf at y Fenai.[[cite:g43-lloyd-mona,ro-agricola]] Yn awr daeth yn ôl yn llywodraethwr ei hun i orffen yr hyn a ddechreuodd Paulinus.",
    "## Dinas Dinorwig",
    "Nid oes neb yn gwybod ble ymladdodd Agricola â’r Ordoficiaid. Clywodd Syr John Rhŷs, a’r hanesydd J. E. Lloyd ar ei ôl, eu henw yn Dinorwig, fel yn Rhyd Orddwy ger y Rhyl a Chantref Orddwyf ym Meirionnydd.[[cite:g43-lloyd-ordovices]] Mae’r enw ar Ddinas Dinorwig, bryngaer y mae ei mur mewnol yn cau tua hectar o dir o fewn dwy ragfur anferth.[[cite:g43-coflein-dinorwig]] Os oeddynt yn iawn, cofir yr Ordoficiaid ar fap Arfon o hyd.",
])

ADD["The fort of Segontium"] = dict(en=[
    "## The vigorous river",
    "The name Segontium comes from the river Seiont, from the old word ‘sego-’, ‘vigorous’; in Old Welsh the river was Segeint.[[cite:g37-museum-segontium,g37-lloyd-occupation]] A Roman road joined it to the legionary fortress at Chester over the pass of Bwlch y Ddeufaen, and from its hill it looked out over the Menai Strait to Môn.[[cite:g43-lloyd-segontium,g37-museum-segontium]]",
    "## A fort of stone",
    "Many of its stone buildings, uncovered by Mortimer Wheeler in 1921–23, can still be seen. In the middle of the second century a large courtyard house with its own small bath house was built inside. It may have been the home of an important official, perhaps the man in charge of the mines of the region.[[cite:g43-museum-segontium]] An inscription of about AD 200 records the First Cohort of the Sunici repairing the conduit that brought the fort its water; the cohort was first raised among a people of the lower Meuse.[[cite:g43-lloyd-segontium,g37-museum-segontium]] In its last centuries the fort’s chief task was to guard the coast of north Wales against raiders from Ireland.[[cite:g43-museum-segontium]]",
    "## Remembered by the Britons",
    "The Historia Brittonum remembered it as Cair Segont, near which the tomb of Constantius, father of Constantine the Great, could still be seen.[[cite:g43-hb]] In the Middle Ages the Normans raised a motte at the mouth of the Seiont, followed in the late thirteenth century by Edward I’s castle and the walled town of Caernarfon.[[cite:g43-museum-segontium]] Around the fort grew a settlement, a vicus of camp followers, traders and in time soldiers’ families, with the garrison bathhouse, a guest house and a temple of Mithras.[[cite:g43-cadw-segontium]]",
], cy=[
    "## Yr afon egnïol",
    "Daw’r enw Segontium o afon Seiont, o’r hen air ‘sego-’, ‘egnïol’; yn yr Hen Gymraeg Segeint oedd yr afon.[[cite:g37-museum-segontium,g37-lloyd-occupation]] Roedd ffordd Rufeinig yn ei chysylltu â’r gaer lengol yng Nghaer dros Fwlch y Ddeufaen, ac o’i bryn edrychai dros y Fenai i Fôn.[[cite:g43-lloyd-segontium,g37-museum-segontium]]",
    "## Caer o gerrig",
    "Gellir gweld llawer o’i hadeiladau cerrig o hyd, a ddatgelwyd gan Mortimer Wheeler yn 1921–23. Yng nghanol yr ail ganrif codwyd tŷ cwrt mawr gyda’i faddondy bach ei hun y tu mewn. Efallai mai cartref swyddog pwysig ydoedd, y gŵr a ofalai am fwyngloddiau’r ardal efallai.[[cite:g43-museum-segontium]] Mae arysgrif o tua OC 200 yn cofnodi Cohort Cyntaf y Sunici yn trwsio’r sianel a ddygai ddŵr i’r gaer; codwyd y cohort gyntaf ymhlith pobl ar lannau isaf afon Meuse.[[cite:g43-lloyd-segontium,g37-museum-segontium]] Yn ei chanrifoedd olaf prif waith y gaer oedd gwarchod arfordir gogledd Cymru rhag ysbeilwyr o Iwerddon.[[cite:g43-museum-segontium]]",
    "## Yng nghof y Brythoniaid",
    "Cofiai’r Historia Brittonum hi fel Cair Segont, lle gellid gweld o hyd feddrod Constantius, tad Cystennin Fawr.[[cite:g43-hb]] Yn yr Oesoedd Canol cododd y Normaniaid domen wrth aber y Seiont, ac ar ei hôl, ar ddiwedd y drydedd ganrif ar ddeg, gastell Edward I a thref gaerog Caernarfon.[[cite:g43-museum-segontium]] O gwmpas y gaer tyfodd anheddiad, vicus o ddilynwyr y gwersyll, masnachwyr ac yn y man deuluoedd y milwyr, gyda baddondy’r garsiwn, tŷ llety a theml i Mithras.[[cite:g43-cadw-segontium]]",
])

ADD["Roman gold at Dolaucothi"] = dict(en=[
    "## Gold before Rome",
    "The gold of the Cothi may have been won before the Romans came. Many of the old workings here are thought to be Roman or earlier, and archaeologists from France and Britain have looked for signs of mining before Rome.[[cite:g03-coflein-ogofau-early,g43-nt-dolaucothi]] Welsh gold is found chiefly in two places, here at Pumsaint and in the gold-belt of Dolgellau, where most of the royal gold has come from.[[cite:g03-imperial-dolau,g43-nt-dolaucothi]]",
    "The Romans built a fort where the village of Pumsaint now stands soon after they reached Carmarthenshire, about AD 70, and between AD 70 and 80 they began the first great mining here.[[cite:g43-nt-dolaucothi]] The fort, of two hectares, probably oversaw the mines, a sign that the emperor kept the gold in his own hands. A branch of the Roman road ran from the fort at Llanio to the old mines of Gogofau on the Cothi.[[cite:g03-oxrep-dolau,g43-lloyd-roads]]",
    "## Snake bracelets",
    "In 1797 a farmer ploughing near the mines found a hoard of gold ornaments, among them part of a Roman bracelet with a serpent’s head; a gold necklace, a clasp and bracelets from Dolaucothi are now in the British Museum. In 1844 gold was found here again, the ‘rediscovery’ that led to the mining of modern times.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
    "## The soldiers’ mill",
    "The mines were the heart of a whole Roman complex around Pumsaint: a fort beneath the village, a settlement along a road running south towards Llandovery, and the workings themselves, all in use in the later first and earlier second centuries AD.[[cite:g43-coflein-pumsaint]] The Romans worked the gold with picks and hammers and with the power of water, brought by aqueducts, one of them more than eleven kilometres long, to great tanks, to scour away the topsoil and wash the crushed ore. Some of their pick-marks can still be seen in the tunnels.[[cite:g43-nt-dolaucothi,g03-oxrep-dolau]]",
], cy=[
    "## Aur cyn Rhufain",
    "Efallai fod aur y Cothi wedi’i ennill cyn i’r Rhufeiniaid ddod. Credir bod llawer o’r hen weithfeydd yma yn Rhufeinig neu’n gynharach, ac mae archaeolegwyr o Ffrainc a Phrydain wedi chwilio am olion cloddio cyn Rhufain.[[cite:g03-coflein-ogofau-early,g43-nt-dolaucothi]] Ceir aur Cymru yn bennaf mewn dau le, yma ym Mhumsaint ac yng ngwregys aur Dolgellau, o ble daeth y rhan fwyaf o’r aur brenhinol.[[cite:g03-imperial-dolau,g43-nt-dolaucothi]]",
    "Cododd y Rhufeiniaid gaer lle mae pentref Pumsaint heddiw yn fuan wedi iddynt gyrraedd Sir Gaerfyrddin, tua OC 70, a rhwng OC 70 ac 80 dechreuasant y cloddio mawr cyntaf yma.[[cite:g43-nt-dolaucothi]] Mae’n debyg mai’r gaer, dwy hectar o faint, a oruchwyliai’r mwyngloddiau, arwydd fod yr ymerawdwr yn cadw’r aur yn ei law ei hun. Rhedai cangen o’r ffordd Rufeinig o’r gaer yn Llanio hyd at hen fwyngloddiau Gogofau ar y Cothi.[[cite:g03-oxrep-dolau,g43-lloyd-roads]]",
    "## Breichledau neidr",
    "Yn 1797 cafodd ffermwr wrth aredig ger y mwyngloddiau gelc o addurniadau aur, yn eu plith ran o freichled Rufeinig â phen sarff; mae mwclis aur, clesbyn a breichledau o Ddolaucothi bellach yn yr Amgueddfa Brydeinig. Yn 1844 cafwyd aur yma eto, yr ‘ailddarganfod’ a arweiniodd at gloddio’r oes fodern.[[cite:g43-nt-dolaucothi,g03-imperial-dolau]]",
    "## Melin y milwyr",
    "Y gweithfeydd oedd calon cyfadail Rhufeinig cyfan o gwmpas Pumsaint: caer dan y pentref, anheddiad ar hyd ffordd tua’r de at Lanymddyfri, a’r gweithfeydd eu hunain, oll ar waith yn niwedd y ganrif gyntaf a dechrau’r ail ganrif OC.[[cite:g43-coflein-pumsaint]] Gweithiai’r Rhufeiniaid yr aur â cheibiau a morthwylion ac â grym dŵr, a ddygid gan draphontydd, un ohonynt dros un cilometr ar ddeg o hyd, i danciau mawr, i sgwrio’r uwchbridd ymaith a golchi’r mwyn mâl. Gellir gweld olion rhai o’u ceibiau yn y twneli o hyd.[[cite:g43-nt-dolaucothi,g03-oxrep-dolau]]",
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
    "In the north the road set out from Canovium, by Caerhun, and crossed the hills between Dolwyddelan and Ffestiniog, through Bwlch Carreg y Frân and past the ford of Rhyd yr Halen, to the fort of Tomen y Mur. Beyond it the road can still be seen at Pen y Stryd and for miles along the ridge between the Eden and the Gain.[[cite:g43-lloyd-roads,g43-ldwa-sarnhelen]] Further south it ran from the fort of Cefn Caer, near Pennal, into Ceredigion, where it is plain to see from the Wyre onwards, to the fort of Llanio on the Teifi, and on by Bronant and Lampeter.[[cite:g43-lloyd-roads,g43-ldwa-sarnhelen]] In places the old road is still clear on the ground, but elsewhere its line has to be guessed.[[cite:g43-ldwa-sarnhelen]]",
    "In the south a branch from Llanio, past the old gold mines on the Cothi, reached Alabum, Llandovery, where a Roman fort of the 70s AD stood on the hill of Llanfair.[[cite:g43-lloyd-roads,g03-coflein-llanfair-alabum]] The church of St Mary, Llanfair-ar-y-bryn, stands inside it, with pieces of Roman tile in its walls.[[cite:g03-coflein-llanfair-alabum]]",
    "## The other Sarn Helen",
    "Another Roman road in the south also carries the name: the road that struck north-east across the hills from the mouth of the Nedd, by Neath, past Ystradfellte, where an early Christian stone stands beside it, to the fort of Y Gaer in the Usk valley above Brecon.[[cite:g43-lloyd-roads,st-dervacus]]",
    "## A road for today",
    "Sarn Helen is still travelled. Walkers follow it as a long-distance path of 146 miles from Caerhun to Carmarthen, and it is ridden as a cycle route too.[[cite:g43-ldwa-sarnhelen]] Every May since 1980 runners have raced the sixteen-mile Sarn Helen Hill Race from Lampeter over the hills that the road crosses.[[cite:g43-sarnhelen-race]]",
], cy=[
    "## Trwy galon Eryri",
    "Yn y gogledd cychwynnai’r ffordd o Ganovium, ger Caerhun, a chroesai’r bryniau rhwng Dolwyddelan a Ffestiniog, trwy Fwlch Carreg y Frân a heibio i Ryd yr Halen, i gaer Tomen y Mur. Y tu hwnt iddi gellir gweld y ffordd o hyd ym Mhen y Stryd ac am filltiroedd ar hyd y grib rhwng yr Eden a’r Gain.[[cite:g43-lloyd-roads,g43-ldwa-sarnhelen]] Ymhellach i’r de rhedai o gaer Cefn Caer, ger Pennal, i Geredigion, lle mae’n amlwg o’r Wyre ymlaen, i gaer Llanio ar y Teifi, ac ymlaen heibio Bronant a Llanbedr Pont Steffan.[[cite:g43-lloyd-roads,g43-ldwa-sarnhelen]] Mewn mannau mae’r hen ffordd yn glir ar y tir o hyd, ond mewn mannau eraill rhaid dyfalu ei llinell.[[cite:g43-ldwa-sarnhelen]]",
    "Yn y de cyrhaeddai cangen o Lanio, heibio’r hen fwyngloddiau aur ar y Cothi, Alabum, Llanymddyfri, lle safai caer Rufeinig o’r 70au OC ar fryn Llanfair.[[cite:g43-lloyd-roads,g03-coflein-llanfair-alabum]] Saif eglwys y Santes Fair, Llanfair-ar-y-bryn, y tu mewn iddi, gyda darnau o deils Rhufeinig yn ei muriau.[[cite:g03-coflein-llanfair-alabum]]",
    "## Y Sarn Helen arall",
    "Mae ffordd Rufeinig arall yn y de’n cario’r enw hefyd: y ffordd a âi tua’r gogledd-ddwyrain dros y bryniau o aber Nedd, ger Castell-nedd, heibio Ystradfellte, lle saif carreg Gristnogol gynnar wrth ei hymyl, i gaer Y Gaer yn nyffryn Wysg uwchlaw Aberhonddu.[[cite:g43-lloyd-roads,st-dervacus]]",
    "## Ffordd at heddiw",
    "Teithir Sarn Helen o hyd. Mae cerddwyr yn ei dilyn yn llwybr pellter hir o 146 milltir o Gaerhun i Gaerfyrddin, a theithir hi ar gefn beic hefyd.[[cite:g43-ldwa-sarnhelen]] Bob mis Mai ers 1980 mae rhedwyr wedi rasio Ras Fynydd Sarn Helen, un filltir ar bymtheg, o Lambed dros y bryniau y mae’r ffordd yn eu croesi.[[cite:g43-sarnhelen-race]]",
])

ADD["Caerwent, town of the Silures"] = dict(en=[
    "## One of the markets of Britain",
    "The Roman road-book and the Ravenna geographer call it Venta Silurum, the Venta of the Silures, a name that shows it was already the chief place of the tribe before Rome came.[[cite:g43-lloyd-caerwent]] It became their market town, laid out on a Roman grid with public baths, a market-place and a temple, and its ruins show no garrison but a place of peaceful and comfortable living.[[cite:g09-cadw-caerwent,g43-lloyd-caerwent]] Its massive walls, closing in some forty acres, were raised late in the Roman age, when every town had to make itself a refuge, and they still stand up to five metres high.[[cite:g43-lloyd-caerwent,g09-cadw-caerwent]]",
    "## After Rome",
    "Caerwent did not die when Rome left. The whole land between the Usk and the Wye took its name, Gwent, from this old tribal centre of Venta.[[cite:g37-lloyd-gwent]] The Life of Saint Tathan tells that he was born in Ireland, the son of a king, and that Caradog, king of all Gwent, gave him land at Caerwent, where he founded a school and a monastery; Cadog son of King Gwynllyw was his pupil.[[cite:ps-tathan,g09-rees-tathan]]",
    "The digging goes on. Between 1987 and 1995 the National Museum of Wales spent nine seasons uncovering the forum and basilica, the civic heart of the town, where the council of the Civitas of the Silures met in its own chamber to govern much of south Wales.[[cite:g43-guest-caerwent]]",
], cy=[
    "## Un o farchnadoedd Prydain",
    "Mae llyfr ffyrdd y Rhufeiniaid a daearyddwr Ravenna yn ei galw’n Venta Silurum, Venta’r Silwriaid, enw sy’n dangos mai hi oedd prif le’r llwyth eisoes cyn i Rufain ddod.[[cite:g43-lloyd-caerwent]] Daeth yn dref farchnad iddynt, wedi ei gosod ar grid Rhufeinig gyda baddonau cyhoeddus, marchnadfa a theml, ac ni ddengys ei hadfeilion garsiwn ond lle i fyw’n heddychlon a chysurus.[[cite:g09-cadw-caerwent,g43-lloyd-caerwent]] Codwyd ei muriau cadarn, sy’n cau tua deugain erw, yn hwyr yn yr oes Rufeinig, pan fu raid i bob tref droi’n noddfa, ac maent yn sefyll hyd at bum metr o uchder o hyd.[[cite:g43-lloyd-caerwent,g09-cadw-caerwent]]",
    "## Wedi Rhufain",
    "Ni fu farw Caer-went pan adawodd Rhufain. Cymerodd yr holl wlad rhwng Wysg a Gwy ei henw, Gwent, oddi wrth yr hen ganolfan lwythol hon, Venta.[[cite:g37-lloyd-gwent]] Mae Buchedd Sant Tathan yn adrodd iddo gael ei eni yn Iwerddon, yn fab i frenin, ac i Garadog, brenin holl Went, roi tir iddo yng Nghaer-went, lle sefydlodd ysgol a mynachlog; bu Cadog fab y Brenin Gwynllyw yn ddisgybl iddo.[[cite:ps-tathan,g09-rees-tathan]]",
    "Mae’r cloddio’n parhau. Rhwng 1987 a 1995 treuliodd Amgueddfa Genedlaethol Cymru naw tymor yn dadorchuddio’r fforwm a’r basilica, calon ddinesig y dref, lle cyfarfyddai cyngor Civitas y Silwriaid yn ei siambr ei hun i lywodraethu llawer o dde Cymru.[[cite:g43-guest-caerwent]]",
])

ADD["King Lleurwg sends to Rome"] = dict(en=[
    "## Known in Rome",
    "Lleurwg is unusual among the early kings of the Britons: the oldest record of him comes not from Britain but from Rome itself, in the Book of the Popes, whose first form many scholars date to about 530. It says that Eleutherius, bishop of Rome until 185, ‘received a letter from Lucius, king of Britain, asking him to appoint a way by which Lucius might become a Christian’.[[cite:g43-lp-loomis]] The Book of Llandaf keeps the Welsh memory of the same embassy, naming the king’s messengers as Elfan and Medwy.[[cite:g37-llandaf-lucius]]",
    "## The teachers he sent for",
    "Near Cardiff, the parish of St Fagans takes its name from Ffagan, one of the teachers sent to the king, who by tradition came to Britain about 180 and founded the church there, long held to be one of the earliest Christian foundations in the island.[[cite:g43-lewis-stfagans,g37-geoffrey]]",
], cy=[
    "## Adnabyddus yn Rhufain",
    "Mae Lleurwg yn anarferol ymhlith brenhinoedd cynnar y Brythoniaid: daw’r cofnod hynaf amdano nid o Brydain ond o Rufain ei hun, yn Llyfr y Pabau, y mae llawer o ysgolheigion yn dyddio ei ffurf gyntaf i tua 530. Dywed i Eleutherius, esgob Rhufain hyd 185, ‘dderbyn llythyr gan Lucius, brenin Prydain, yn gofyn iddo bennu ffordd y gallai Lucius ddod yn Gristion’.[[cite:g43-lp-loomis]] Mae Llyfr Llandaf yn cadw’r cof Cymreig am yr un llysgenhadaeth, gan enwi negeswyr y brenin yn Elfan a Medwy.[[cite:g37-llandaf-lucius]]",
    "## Yr athrawon a geisiodd",
    "Ger Caerdydd, mae plwyf Sain Ffagan yn cymryd ei enw o Ffagan, un o’r athrawon a anfonwyd at y brenin, a ddaeth i Brydain yn ôl traddodiad tua 180 ac a sefydlodd yr eglwys yno, a ystyrid ers tro yn un o’r sefydliadau Cristnogol cynharaf yn yr ynys.[[cite:g43-lewis-stfagans,g37-geoffrey]]",
])

ADD["Tertullian: Britons subject to Christ"] = dict(en=[
    "## Origen agrees",
    "Tertullian was not alone. His younger contemporary Origen, the great Greek scholar of Alexandria, asked in 239 when the land of Britain had ever agreed in the worship of one God before the coming of Christ, and wrote that the power of the Saviour was with those in Britain, cut off from the rest of the world.[[cite:g40-hs-councils,g43-hs-councils]] About 315 Eusebius, the historian of the Church, wrote that some of the disciples had crossed the Ocean to the islands called British.[[cite:g43-hs-councils]]",
    "## Through the persecutions",
    "Hard times came. The British martyrs Alban of Verulamium and Julius and Aaron of Caerleon may well have died in the great persecution that came before Constantine.[[cite:g37-lloyd-church]] When that persecution began under Diocletian in 303, the Christians of Britain came through it more freely than most.[[cite:g43-hs-councils]] Then Constantine the Great gave the faith his protection, and by then it had already taken root in Britain. The three British bishops who went to the Council of Arles in 314 came from the chief cities of Britain, a sign that the Church of the Britons was already organised, with bishops of its own.[[cite:g43-lloyd-church2,g40-hs-councils]] At the Council of Ariminum in 359 the British bishops were there in strength, and all but three of them refused the emperor’s allowance and paid their own way.[[cite:g43-hs-councils,g43-lloyd-church2]]",
    "## A Church that never ended",
    "By the time Britain was parted from the Empire, the whole province, so far as it was truly Roman, may be counted Christian, and the Emperor Macsen himself stood forward as a champion of the true faith.[[cite:g43-lloyd-church2]]",
], cy=[
    "## Origen yn cytuno",
    "Nid oedd Tertullian ar ei ben ei hun. Gofynnodd ei gyfoeswr iau Origen, ysgolhaig Groeg mawr Alecsandria, yn 239 pa bryd erioed y cytunodd tir Prydain ar addoli un Duw cyn dyfodiad Crist, ac ysgrifennodd fod nerth y Gwaredwr gyda’r rhai ym Mhrydain, a wahanwyd oddi wrth weddill y byd.[[cite:g40-hs-councils,g43-hs-councils]] Tua 315 ysgrifennodd Eusebius, hanesydd yr Eglwys, fod rhai o’r disgyblion wedi croesi’r Cefnfor i’r ynysoedd a elwir yn Brydeinig.[[cite:g43-hs-councils]]",
    "## Trwy’r erlidiau",
    "Daeth amserau caled. Efallai mai yn yr erledigaeth fawr a ddaeth cyn Cystennin y bu farw merthyron Prydain, Alban o Ferulamium a Iŵl ac Aaron o Gaerllion.[[cite:g37-lloyd-church]] Pan ddechreuodd yr erledigaeth honno dan Diocletian yn 303, daeth Cristnogion Prydain trwyddi’n fwy rhydd na’r rhan fwyaf.[[cite:g43-hs-councils]] Yna rhoddodd Cystennin Fawr ei nawdd i’r ffydd, ac erbyn hynny roedd eisoes wedi gwreiddio ym Mhrydain. Daeth y tri esgob o Brydain a aeth i Gyngor Arles yn 314 o brif ddinasoedd Prydain, arwydd bod Eglwys y Brythoniaid eisoes wedi’i threfnu, gyda’i hesgobion ei hun.[[cite:g43-lloyd-church2,g40-hs-councils]] Yng Nghyngor Ariminum yn 359 roedd esgobion Prydain yno mewn nifer mawr, a gwrthododd pob un ond tri lwfans yr ymerawdwr a thalu eu ffordd eu hunain.[[cite:g43-hs-councils,g43-lloyd-church2]]",
    "## Eglwys na ddaeth i ben",
    "Erbyn i Brydain ymwahanu oddi wrth yr Ymerodraeth, gellir cyfrif yr holl dalaith, cyn belled ag yr oedd yn wir Rufeinig, yn Gristnogol, a safodd yr Ymerawdwr Macsen ei hun yn bencampwr y wir ffydd.[[cite:g43-lloyd-church2]]",
])

ADD["The council of the Silures"] = dict(en=[
    "## The man they honoured",
    "Tiberius Claudius Paulinus had a long career, and the stone lists it: he had commanded the Second Augustan Legion at Caerleon, governed Gallia Narbonensis in the south of Gaul as proconsul, and served as the emperor’s legate in Gallia Lugdunensis, around Lyon. The stone was set up shortly before AD 220.[[cite:ro-rib311]]",
    "The council of the Silures, which met in the council chamber of the basilica at Caerwent, set up his statue, and it almost certainly stood in the forum, where the gratitude of the Silures to their patron could be seen by all.[[cite:g43-guest-caerwent]]",
    "## The stone itself",
    "The stone is a pedestal of Bath stone, with panelled sides, made to carry a statue of the man it honoured. When it was dug up on the village green at Caerwent in 1903, it was standing upright on its upturned base, reused in a later Roman platform.[[cite:ro-rib311]] Casts of it can be seen in the National Museum in Cardiff and in Newport Museum.[[cite:ro-rib311]]",
    "## A canton of their own",
    "The scholars who publish the Roman inscriptions of Britain translate the last words as ‘by decree of the council, the Canton of the Silurians’.[[cite:ro-rib311]] The Silures had become one of the self-governing cantons of Roman Britain, with their own council meeting in their own town.",
], cy=[
    "## Y gŵr a anrhydeddwyd ganddynt",
    "Bu gyrfa hir gan Tiberius Claudius Paulinus, ac mae’r garreg yn ei rhestru: bu’n arwain yr Ail Leng Awgwstaidd yng Nghaerllion, yn llywodraethu Gallia Narbonensis yn ne Gâl yn broconswl, ac yn gadlywydd yr ymerawdwr yn Gallia Lugdunensis, o gwmpas Lyon. Codwyd y garreg ychydig cyn 220 OC.[[cite:ro-rib311]]",
    "Cyngor y Silwriaid, a gyfarfyddai yn siambr gyngor y basilica yng Nghaer-went, a gododd ei gerflun, a safai bron yn sicr yn y fforwm, lle gallai pawb weld diolch y Silwriaid i’w noddwr.[[cite:g43-guest-caerwent]]",
    "## Y garreg ei hun",
    "Pedestal o garreg Caerfaddon yw’r garreg, gydag ochrau paneli, wedi’i gwneud i gario cerflun o’r gŵr a anrhydeddai. Pan gloddiwyd hi ar lawnt y pentref yng Nghaer-went yn 1903, roedd yn sefyll yn unionsyth ar ei gwaelod a droiwyd wyneb i waered, wedi’i hailddefnyddio mewn llwyfan Rhufeinig diweddarach.[[cite:ro-rib311]] Gellir gweld castiau ohoni yn yr Amgueddfa Genedlaethol yng Nghaerdydd ac yn Amgueddfa Casnewydd.[[cite:ro-rib311]]",
    "## Canton iddynt eu hunain",
    "Mae’r ysgolheigion sy’n cyhoeddi arysgrifau Rhufeinig Prydain yn cyfieithu’r geiriau olaf fel ‘trwy ddyfarniad y cyngor, Canton y Silwriaid’.[[cite:ro-rib311]] Roedd y Silwriaid wedi dod yn un o gantonau hunanlywodraethol Prydain Rufeinig, gyda’u cyngor eu hunain yn cyfarfod yn eu tref eu hunain.",
])

ADD["A fort at Cardiff"] = dict(en=[
    "## Four forts on one spot",
    "There was not one Roman fort at Cardiff but a whole series of them, built one after another on much the same spot beside the Taf and held from the late 50s AD until the late fourth century.[[cite:g08-coflein-cdfroman]] The first was raised in about AD 55–60, in the years of the long war against the Silures.[[cite:g08-visitcardiff,g08-coflein-cdfroman]]",
    "The last was the great stone fort built from the middle of the third century. Its stout wall closed in about 3.4 hectares, with fourteen many-sided towers and two gateways each flanked by twin towers, and it was held until late in the fourth century. The outer walls of Cardiff Castle today are largely a rebuilding of that Roman wall, made between 1889 and the early twentieth century.[[cite:g08-coflein-cdfroman]]",
    "## Built on Roman walls",
    "When the Normans pushed into south Wales, they often built their castles on old Roman sites, which saved a great deal of labour. The castle at Cardiff was raised inside the Roman walls by William the Conqueror in about 1081, and in 1091 Robert Fitzhamon began work on its keep.[[cite:g08-coflein-cdfcastle,g08-visitcardiff]] The old walls did not keep out the Welsh. Ifor Bach, a man small in stature but great in courage, scaled them by night and carried off the earl of Gloucester, his countess and their son into the woods, and in June 1404 the men of Owain Glyndŵr attacked Cardiff Castle.[[cite:g08-gerald-cardiff,k5-ogs-1404]]",
    "## Shelter in the walls",
    "The Roman line still shapes the castle. The Clock Tower that William Burges built for the third Marquess of Bute, begun in 1869, stands on the site of a Roman bastion.[[cite:g43-cardiffcastle-timeline]] Today the castle is in the care of Cardiff City Council, and its Roman, medieval and later remains are open to all in the centre of the capital of Wales.[[cite:g43-ggat-cardiffcastle]]",
], cy=[
    "## Pedair caer ar un llecyn",
    "Nid un gaer Rufeinig oedd yng Nghaerdydd ond cyfres gyfan ohonynt, wedi eu codi y naill ar ôl y llall ar yr un llecyn, fwy neu lai, ar lan Taf, a’u dal o ddiwedd y 50au OC hyd ddiwedd y bedwaredd ganrif.[[cite:g08-coflein-cdfroman]] Codwyd y gyntaf tua 55–60 OC, ym mlynyddoedd y rhyfel hir yn erbyn y Silwriaid.[[cite:g08-visitcardiff,g08-coflein-cdfroman]]",
    "Yr olaf oedd y gaer gerrig fawr a godwyd o ganol y drydedd ganrif. Caeai ei mur cadarn tua 3.4 hectar, gyda phedwar tŵr ar ddeg amlochrog a dau borth â thyrau deuol, a daliwyd hi hyd ddiwedd y bedwaredd ganrif. Ailgodiad o’r mur Rhufeinig hwnnw yw muriau allanol Castell Caerdydd heddiw gan mwyaf, a wnaed rhwng 1889 a dechrau’r ugeinfed ganrif.[[cite:g08-coflein-cdfroman]]",
    "## Wedi’i godi ar furiau Rhufeinig",
    "Pan wthiodd y Normaniaid i dde Cymru, codent eu cestyll yn aml ar hen safleoedd Rhufeinig, a arbedai lawer iawn o lafur. Codwyd y castell yng Nghaerdydd y tu mewn i’r muriau Rhufeinig gan Wiliam Goncwerwr tua 1081, ac yn 1091 dechreuodd Robert Fitzhamon ar ei orthwr.[[cite:g08-coflein-cdfcastle,g08-visitcardiff]] Ni chadwodd yr hen furiau’r Cymry allan. Dringodd Ifor Bach, gŵr bychan o gorff ond mawr ei wroldeb, hwy liw nos a chludo iarll Caerloyw, ei iarlles a’u mab i’r coedydd, ac ym Mehefin 1404 ymosododd gwŷr Owain Glyndŵr ar Gastell Caerdydd.[[cite:g08-gerald-cardiff,k5-ogs-1404]]",
    "## Lloches yn y muriau",
    "Mae’r llinell Rufeinig yn dal i lunio’r castell. Saif y Tŵr Cloc a gododd William Burges i drydydd Ardalydd Bute, a ddechreuwyd yn 1869, ar safle cadarnfa Rufeinig.[[cite:g43-cardiffcastle-timeline]] Heddiw mae’r castell dan ofal Cyngor Dinas Caerdydd, a’i olion Rhufeinig, canoloesol a diweddarach yn agored i bawb yng nghanol prifddinas Cymru.[[cite:g43-ggat-cardiffcastle]]",
])

ADD["Julius and Aaron"] = dict(en=[
    "## Two names",
    "Nothing is known of the two men but their deaths for the faith. Gildas calls them citizens of the City of Legions, and the Book of Llandaf tells that in the persecution of Diocletian and Maximian ‘Julius and Aaron, with a multitude of martyrs, also suffered in the city of the Legions, which is situated on Usk’.[[cite:ro-gildas-10,g37-llandaf-lucius]] Bede too wrote that Aaron and Julius, citizens of the City of Legions, suffered in that time.[[cite:ro-bede]]",
    "## A church of the martyrs",
    "The Book of Llandaf knows a ‘territory of the holy martyrs Julius and Aaron’ by Caerleon, a sign of how long they were honoured there.[[cite:g37-lloyd-church]] Geoffrey of Monmouth wrote that the City of Legions had two churches, one in honour of the martyr Julius and the other founded in the name of Aaron his companion, and Gerald of Wales, passing through Caerleon, recorded that the two martyrs were buried there.[[cite:g37-geoffrey,g09-gerald-caerleon]]",
    "The historian J. E. Lloyd judged that they may reasonably be thought to have suffered in the great persecution before Constantine, and that the old tradition of the place gives weight to Caerleon as their home.[[cite:g37-lloyd-church]] Through Gildas, two citizens of Caerleon became the first named martyrs of Wales.",
], cy=[
    "## Dau enw",
    "Ni wyddys dim am y ddau ŵr ond eu marw dros y ffydd. Geilw Gildas hwy yn ddinasyddion Dinas y Llengoedd, a dywed Llyfr Llandaf i ‘Iŵl ac Aaron, gyda lliaws o ferthyron, ddioddef hefyd yn ninas y Llengoedd, sydd ar Wysg’ yn erledigaeth Diocletian a Maximian.[[cite:ro-gildas-10,g37-llandaf-lucius]] Ysgrifennodd Beda hefyd i Aaron a Iŵl, dinasyddion Dinas y Llengoedd, ddioddef yn yr amser hwnnw.[[cite:ro-bede]]",
    "## Eglwys y merthyron",
    "Mae Llyfr Llandaf yn gwybod am ‘diriogaeth y merthyron sanctaidd Iŵl ac Aaron’ ger Caerllion, arwydd o ba mor hir y cawsant eu hanrhydeddu yno.[[cite:g37-lloyd-church]] Ysgrifennodd Sieffre o Fynwy fod gan Ddinas y Llengoedd ddwy eglwys, un er anrhydedd i’r merthyr Iŵl a’r llall wedi’i sefydlu yn enw Aaron ei gydymaith, a chofnododd Gerallt Gymro, wrth fynd trwy Gaerllion, fod y ddau ferthyr wedi eu claddu yno.[[cite:g37-geoffrey,g09-gerald-caerleon]]",
    "Barnai’r hanesydd J. E. Lloyd y gellir tybio’n rhesymol iddynt ddioddef yn yr erledigaeth fawr cyn Cystennin, a bod hen draddodiad y lle yn rhoi pwys ar Gaerllion fel eu cartref.[[cite:g37-lloyd-church]] Trwy Gildas, daeth dau ddinesydd o Gaerllion yn ferthyron enwog cyntaf Cymru.",
])

ADD["British bishops at Arles"] = dict(en=[
    "## The council",
    "The council was summoned by the emperor Constantine himself, and it met under Bishop Marinus of Arles on 1 August 314, with bishops from a great many places. Constantine’s letter calling Bishop Chrestus of Syracuse still survives, giving him the imperial post to travel with two priests.[[cite:g37-fourthcentury-arles]]",
    "Its decisions shaped the Church that the British bishops took home. Easter was to be kept on the same day throughout the world, rather than each church setting its own. At least three bishops were to take part in making a new bishop. And the case of the Donatists, who had split the Church in Africa, was decided against them.[[cite:g43-fourthcentury-canons,g37-fourthcentury-arles]] Other canons told the clergy to go on serving in the places where they had been ordained, forbade the baptising again of those who had been baptised in the name of the Trinity outside the Church, and removed any clergy proved to have handed over the holy books in the time of persecution. Charioteers and actors were to be shut out of the fellowship while they kept to those trades.[[cite:g43-fourthcentury-canons]] For the three Britons it meant a long journey over the sea and down through Gaul to sit among the bishops of the West.",
    "## Adelfius and his city",
    "The list survives only in later copies, the best of them the Corbie manuscript, which names Adelfius as bishop of ‘Colonia Londinensium’, a slip of the pen that the editors Haddan and Stubbs would read as Legionensium, Caerleon-upon-Usk; another copy names his city simply as ‘Colonia’. After his name the list adds a priest, Sacerdos, and a deacon, Arminius, who came with the British bishops.[[cite:g43-hs-arles]] Adelfius also joined in the council’s letter to Pope Sylvester.[[cite:g43-hs-arles]]",
], cy=[
    "## Y cyngor",
    "Galwyd y cyngor gan yr ymerawdwr Cystennin ei hun, a chyfarfu dan yr Esgob Marinus o Arles ar 1 Awst 314, gydag esgobion o lu mawr o leoedd. Mae llythyr Cystennin yn galw’r Esgob Chrestus o Syracuse wedi goroesi, yn rhoi iddo bost yr ymerodraeth i deithio gyda dau offeiriad.[[cite:g37-fourthcentury-arles]]",
    "Lluniodd ei benderfyniadau’r Eglwys a gludodd yr esgobion Prydeinig adref. Roedd y Pasg i’w gadw ar yr un diwrnod drwy’r byd, yn hytrach na bod pob eglwys yn gosod ei dyddiad ei hun. Roedd o leiaf dri esgob i gymryd rhan wrth wneud esgob newydd. A barnwyd achos y Donatiaid, a oedd wedi hollti’r Eglwys yn Affrica, yn eu herbyn.[[cite:g43-fourthcentury-canons,g37-fourthcentury-arles]] Dywedai canonau eraill wrth y clerigwyr am barhau i wasanaethu yn y lleoedd lle’u hordeiniwyd, gwaharddent ail-fedyddio’r rhai a fedyddiwyd yn enw’r Drindod y tu allan i’r Eglwys, a diswyddent unrhyw glerigwr y profwyd iddo drosglwyddo’r llyfrau sanctaidd yn amser yr erlid. Roedd gyrwyr cerbydau rasio ac actorion i’w cau allan o’r gymdeithas tra dalient at y crefftau hynny.[[cite:g43-fourthcentury-canons]] I’r tri Brython golygai daith hir dros y môr ac i lawr trwy Âl i eistedd ymhlith esgobion y Gorllewin.",
    "## Adelfius a’i ddinas",
    "Mae’r rhestr wedi goroesi mewn copïau diweddarach yn unig, a’r gorau ohonynt yw llawysgrif Corbie, sy’n enwi Adelfius yn esgob ‘Colonia Londinensium’, llithriad pin y byddai’r golygyddion Haddan a Stubbs yn ei ddarllen yn Legionensium, Caerllion-ar-Wysg; mae copi arall yn enwi ei ddinas yn syml fel ‘Colonia’. Ar ôl ei enw ychwanega’r rhestr offeiriad, Sacerdos, a diacon, Arminius, a ddaeth gyda’r esgobion o Brydain.[[cite:g43-hs-arles]] Ymunodd Adelfius hefyd yn llythyr y cyngor at y Pab Sylfester.[[cite:g43-hs-arles]]",
])

ADD["Caer Gybi"] = dict(en=[
    "## Herringbone walls",
    "The walls of the fort, some four metres high, are built of rubble faced with dressed stone, in places set in a herringbone pattern, the stones slanting in rows, and along the north side they still stand to the height of the wall-walk. The top of the great north-east tower is a later rebuilding, perhaps of the Middle Ages.[[cite:g37-cadw-lb5415,g37-cadw-caergybi]] In 2024 a dig in the churchyard laid bare the base of the Roman wall and the stone threshold of the fort’s gate, worn by the feet of those who passed through it.[[cite:g43-bbc-caergybi]]",
    "The fort was built in the late third or early fourth century to guard the island against attack from the sea, most likely from Ireland, and it probably worked together with the watchtower on the top of Holyhead Mountain.[[cite:g43-bbc-caergybi,g37-cadw-caergybi]] When the Roman soldiers went, the coast of Môn was left to its own people to guard.",
    "## The saint who would not be king",
    "Cybi, the saint who made the fort his own, was born of a noble family in Cornwall, between the Tamar and the Lynher. His father was Selyf son of Erbin, captain of the guard at a Cornish court.[[cite:ps-cybi,g43-life-cybi]] He went on pilgrimage to Jerusalem and was made a bishop by Hilary of Poitiers, and when he came home and was asked to be king of the Cornish, he would not take the power of this world. Two churches in Cornwall, at Duloe and near Tregony, still bear his name.[[cite:g43-life-cybi,ps-cybi]]",
    "He set out with ten disciples. In Gwent King Edelig gave him the church of Llangybi, and in Llŷn his well, Ffynnon Gybi, was famous, before Maelgwn, king of all Gwynedd, gave his fortress at Holyhead to God and to Cybi for ever.[[cite:g43-life-cybi,ps-cybi]] By Anglesey tradition he was a great friend of Saint Seiriol of Penmon. He died there on 8 November, and the clas he founded inside the Roman walls lived on through the Middle Ages as a college of priests, making Holyhead one of the holy places of Môn.[[cite:ps-cybi,ps-seiriol,g43-life-cybi]]",
], cy=[
    "## Muriau asgwrn pysgodyn",
    "Codwyd muriau’r gaer, tua phedwar metr o uchder, o rwbel wedi ei wynebu â cherrig nadd, mewn mannau ar batrwm asgwrn pysgodyn, y cerrig ar oledd mewn rhesi, ac ar hyd yr ochr ogleddol maent yn sefyll hyd at uchder llwybr y mur o hyd. Ailgodwyd pen y tŵr gogledd-ddwyreiniol mawr yn ddiweddarach, yn yr Oesoedd Canol efallai.[[cite:g37-cadw-lb5415,g37-cadw-caergybi]] Yn 2024 datgelodd cloddiad yn y fynwent waelod y mur Rhufeinig a throthwy carreg porth y gaer, wedi ei dreulio gan draed y rhai a âi drwyddo.[[cite:g43-bbc-caergybi]]",
    "Codwyd y gaer ddiwedd y drydedd ganrif neu ddechrau’r bedwaredd i warchod yr ynys rhag ymosodiad o’r môr, o Iwerddon yn fwyaf tebygol, ac mae’n debyg iddi weithio ynghyd â’r tŵr gwylio ar gopa Mynydd Twr.[[cite:g43-bbc-caergybi,g37-cadw-caergybi]] Pan aeth y milwyr Rhufeinig, gadawyd arfordir Môn i’w phobl ei hun ei warchod.",
    "## Y sant na fynnai fod yn frenin",
    "Ganwyd Cybi, y sant a wnaeth y gaer yn eiddo iddo, i deulu bonheddig yng Nghernyw, rhwng afonydd Tamar a Lynher. Ei dad oedd Selyf fab Erbin, pennaeth y gosgordd mewn llys yng Nghernyw.[[cite:ps-cybi,g43-life-cybi]] Aeth ar bererindod i Jerwsalem a’i wneud yn esgob gan Hilari o Poitiers, a phan ddaeth adref a chael cais i fod yn frenin y Cernywiaid, ni fynnai gymryd grym y byd hwn. Mae dwy eglwys yng Nghernyw, yn Duloe a ger Tregony, yn dwyn ei enw o hyd.[[cite:g43-life-cybi,ps-cybi]]",
    "Aeth ymaith gyda deg disgybl. Yng Ngwent rhoddodd y Brenin Edelig eglwys Llangybi iddo, ac yn Llŷn roedd ei ffynnon, Ffynnon Gybi, yn enwog, cyn i Faelgwn, brenin holl Wynedd, roi ei gaer yng Nghaergybi i Dduw ac i Gybi am byth.[[cite:g43-life-cybi,ps-cybi]] Yn ôl traddodiad Môn roedd yn gyfaill mawr i Sant Seiriol o Benmon. Bu farw yno ar 8 Tachwedd, a pharhaodd y clas a sefydlodd y tu mewn i’r muriau Rhufeinig drwy’r Oesoedd Canol yn goleg o offeiriaid, gan wneud Caergybi yn un o leoedd sanctaidd Môn.[[cite:ps-cybi,ps-seiriol,g43-life-cybi]]",
])

ADD["The Déisi in Dyfed"] = dict(en=[
    "## A people of Munster",
    "In Ireland the Déisi were a people of the south. Their own tale, the Expulsion of the Déisi, begins with their wanderings: it tells how Oengus of the Dread Lance avenged the wrong done to his kinswoman by the son of Cormac, king of Tara, and how Cormac’s hosts drove the Déisi out, first into Leinster and then south into Munster, where they won land through Eithne the Dread, wife of the king of Cashel.[[cite:g43-expulsion-dessi]]",
    "Irish settlers came to the west of Britain too. Some of the Goidels of south Wales bore the same tribal name as the Uí Liatháin of Munster, and the Historia Brittonum tells that the sons of Liethan held land among the Demetae, in Gŵyr and Cydweli. In the eighth century the Déisi of Waterford claimed Tewdos ap Rhain, king of Dyfed, as a descendant of their chieftain Eochaid Allmuir, a man who had sought his fortune beyond the sea.[[cite:g43-lloyd-deisi]]",
    "## The Protector",
    "The word Protector on the stone of Voteporix was a title that the Romans gave, in the last years of their Empire, to notable leaders of the peoples beyond their rule, and the king no doubt bore it as an inheritance from his forefathers.[[cite:g43-lloyd-deisi,st-voteporix]] He ruled Dyfed, and his stone, carved with his name in Latin and in ogam, came from the churchyard of Castell Dwyran on the borders of Pembrokeshire and Carmarthenshire, perhaps the chapel of a manor of the kings of Dyfed.[[cite:g43-lloyd-deisi]]",
], cy=[
    "## Pobl o Fumu",
    "Yn Iwerddon pobl o’r de oedd y Déisi. Mae eu chwedl eu hunain, Alltudio’r Déisi, yn dechrau â’u crwydro: mae’n adrodd sut y dialodd Oengus y Waywffon Arswydus y cam a wnaeth mab Cormac, brenin Tara, â’i berthynas, a sut y gyrrodd lluoedd Cormac y Déisi allan, yn gyntaf i Laighin ac yna tua’r de i Munster, lle cawsant dir drwy Eithne Uathach, gwraig brenin Caisel.[[cite:g43-expulsion-dessi]]",
    "Daeth ymsefydlwyr o Iwerddon i orllewin Prydain hefyd. Roedd rhai o Wyddelod de Cymru yn dwyn yr un enw llwyth ag Uí Liatháin Mumu, a dywed yr Historia Brittonum fod meibion Liethan yn dal tir ymhlith y Demetae, yng Ngŵyr a Chydweli. Yn yr wythfed ganrif hawliai Déisi Waterford Tewdos ap Rhain, brenin Dyfed, yn ddisgynnydd i’w pennaeth Eochaid Allmuir, gŵr a geisiodd ei ffortiwn dros y môr.[[cite:g43-lloyd-deisi]]",
    "## Yr Amddiffynnydd",
    "Teitl oedd y gair Protector ar garreg Voteporix a roddai’r Rhufeiniaid, ym mlynyddoedd olaf eu Hymerodraeth, i arweinwyr nodedig y bobloedd y tu hwnt i’w rheolaeth, a’i ddwyn yn etifeddiaeth gan ei hynafiaid a wnâi’r brenin, yn ddiau.[[cite:g43-lloyd-deisi,st-voteporix]] Rheolai Ddyfed, a daeth ei garreg, wedi ei cherfio â’i enw mewn Lladin ac ogam, o fynwent Castell Dwyran ar y ffin rhwng Sir Benfro a Sir Gaerfyrddin, capel un o faenorau brenhinoedd Dyfed efallai.[[cite:g43-lloyd-deisi]]",
])

ADD["Macsen Wledig"] = dict(en=[
    "## Soldier of Britain",
    "Britain was not new to Maximus. He was a Spanish soldier who found the troops in Britain discontented with the rule of Gratian, and it was they who raised him as emperor; the youth of Britain followed him into his wars.[[cite:g37-lloyd-maximus]] The kings of Powys remembered him as an ancestor: the Pillar of Eliseg, set up in the ninth century, traced their descent from the emperor Magnus Maximus.[[cite:lp-eliseg-coflein]]",
    "In recent years a Roman fort, never recorded before, has been found near Crymych, a little over three kilometres from Frenni Fawr in the west of Wales, with Roman pottery, tile and coins of the third and late fourth centuries. The Dream of Macsen Wledig places the emperor on Frenni Fawr, and the archaeologist who found the fort believes it is linked with the camp of Macsen that the tale remembers.[[cite:g43-merrony-frenni]]",
], cy=[
    "## Milwr Prydain",
    "Nid oedd Prydain yn newydd i Facsen. Milwr o Sbaen ydoedd a gafodd y milwyr ym Mhrydain yn anfodlon ar deyrnasiad Gratian, a hwy a’i cododd yn ymerawdwr; dilynodd ieuenctid Prydain ef i’w ryfeloedd.[[cite:g37-lloyd-maximus]] Cofiai brenhinoedd Powys ef fel hynafiad: olrheiniai Colofn Eliseg, a godwyd yn y nawfed ganrif, eu llinach o’r ymerawdwr Magnus Maximus.[[cite:lp-eliseg-coflein]]",
    "Yn y blynyddoedd diwethaf cafwyd caer Rufeinig, na chofnodwyd erioed o’r blaen, ger Crymych, ychydig dros dri chilometr o Frenni Fawr yng ngorllewin Cymru, gyda chrochenwaith Rhufeinig, teils a darnau arian o’r drydedd ganrif ac o ddiwedd y bedwaredd. Mae Breuddwyd Macsen Wledig yn gosod yr ymerawdwr ar Frenni Fawr, a chred yr archaeolegydd a ddaeth o hyd i’r gaer fod cysylltiad rhyngddi a gwersyll Macsen y mae’r chwedl yn ei gofio.[[cite:g43-merrony-frenni]]",
])

ADD["Patrick taken by Irish raiders"] = dict(en=[
    "## The fort of Coelbren",
    "The Roman fort beside Banwen, at Coelbren, was dug by Colonel Llewelyn Morgan between 1904 and 1907; its pottery shows it was held from about AD 74–84 into the second century, and a marching camp lies across the Camnant, while Sarn Helen runs from the fort south to Neath and north to Brecon.[[cite:g43-coflein-coelbren]] Patrick’s birthplace, Bannavem Taburniae, may well be Banwen itself, and every year the people of the village gather for a service in his honour.[[cite:g37-bbc-banwen]]",
], cy=[
    "## Caer y Coelbren",
    "Cloddiwyd y gaer Rufeinig ger Banwen, yng Nghoelbren, gan y Cyrnol Llewelyn Morgan rhwng 1904 a 1907; dengys ei chrochenwaith iddi gael ei dal o tua 74–84 OC hyd i mewn i’r ail ganrif, a gorwedd gwersyll ymdeithio dros y Camnant, tra rhed Sarn Helen o’r gaer tua’r de i Gastell-nedd a’r gogledd i Aberhonddu.[[cite:g43-coflein-coelbren]] Gall mai Banwen ei hun yw man geni Padrig, Bannavem Taburniae, a bob blwyddyn daw pobl y pentref ynghyd i wasanaeth er anrhydedd iddo.[[cite:g37-bbc-banwen]]",
])
