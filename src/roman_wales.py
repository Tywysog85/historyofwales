# Roman Wales, the age page (era-roman.html, /en/ages/roman, /cy/oesoedd/roman) grown to a full story, 30 November 2026.
# Ifan sent a draft "Roman Wales: Conquest, Frontier Fortresses, and Romano-British Society" and asked for it to be
# "pro Wales"; he chose to grow this page rather than make a second one. Told from the Britons' side: Caradog and the
# Silures defend their land, the druids only as teachers, Macsen Wledig never "legend", no debate table, "AD"/"OC".
# The 26 Nov top-up (src/ages_gsd.py ROMAN_EN/CY) is kept and woven in; its Silures paragraph is split in two so the
# story runs in order. Sources: src/cites.py keys already on the site, and rw-* in src/five_ten_roman3011.py.
# Pictures: "!! key" from FIGS (Commons tuples, as src/againstrome.py) or a gallery id; "!! map-forts" is the map
# drawn by build.py (roman_map) from SITES and ROADS below.
import ages9 as _A9
import ages_gsd as _AG
import againstrome as _AR

_C = "https://creativecommons.org/"
FIGS = {k: _AR.FIGS[k] for k in ("map", "menai", "segontium", "silurum", "moridunum", "sarnhelen", "caerleon", "caergybi")}

# The map: (number key, English, Welsh, kind, lat, lon). kind: legion, fort, town, mine.
SITES = [
    ("isca", "Isca (Caerleon), fortress of the Second Legion", "Isca (Caerllion), caer yr Ail Leng", "legion", 51.610, -2.957),
    ("deva", "Deva (Chester), fortress of the Twentieth Legion", "Deva (Caer), caer yr Ugeinfed Leng", "legion", 53.190, -2.890),
    ("venta", "Venta Silurum (Caerwent), town of the Silures", "Venta Silurum (Caer-went), tref y Silwriaid", "town", 51.612, -2.769),
    ("moridunum", "Moridunum (Carmarthen), town of the Demetae", "Moridunum (Caerfyrddin), tref y Demetae", "town", 51.857, -4.305),
    ("segontium", "Segontium (Caernarfon)", "Segontium (Caernarfon)", "fort", 53.137, -4.265),
    ("caergybi", "Caer Gybi (Holyhead), late fort on the sea", "Caer Gybi (Caergybi), caer hwyr ar y môr", "fort", 53.311, -4.633),
    ("canovium", "Canovium (Caerhun), on the Conwy", "Canovium (Caerhun), ar Afon Conwy", "fort", 53.222, -3.830),
    ("tomen", "Tomen y Mur, above Trawsfynydd", "Tomen y Mur, uwchben Trawsfynydd", "fort", 52.928, -3.927),
    ("pennal", "Pennal, on the Dyfi", "Pennal, ar Afon Dyfi", "fort", 52.585, -3.920),
    ("caersws", "Caersws, on the Severn", "Caersws, ar Afon Hafren", "fort", 52.516, -3.432),
    ("collen", "Castell Collen, near Llandrindod", "Castell Collen, ger Llandrindod", "fort", 52.255, -3.391),
    ("llanio", "Bremia (Llanio), on the Teifi", "Bremia (Llanio), ar Afon Teifi", "fort", 52.180, -4.030),
    ("dolau", "Dolaucothi, the gold mines at Pumsaint", "Dolau Cothi, y mwyngloddiau aur ym Mhumsaint", "mine", 52.044, -3.950),
    ("alabum", "Alabum (Llandovery)", "Alabum (Llanymddyfri)", "fort", 51.995, -3.795),
    ("ygaer", "Y Gaer, near Brecon", "Y Gaer, ger Aberhonddu", "fort", 51.958, -3.448),
    ("gobannium", "Gobannium (Abergavenny)", "Gobannium (Y Fenni)", "fort", 51.822, -3.017),
    ("nidum", "Nidum (Neath)", "Nidum (Castell-nedd)", "fort", 51.663, -3.799),
    ("cardiff", "Cardiff, fort under the castle", "Caerdydd, caer dan y castell", "fort", 51.482, -3.181),
]
# Main roads, simplified: chains of the sites above. Sarn Helen is the western road from Carmarthen to Caerhun.
ROADS = [
    ["deva", "canovium", "segontium"],
    ["moridunum", "dolau", "llanio", "pennal", "tomen", "canovium"],
    ["isca", "gobannium", "ygaer", "alabum", "moridunum"],
    ["venta", "isca", "cardiff", "nidum", "moridunum"],
    ["alabum", "collen", "caersws"],
    ["deva", "caersws"],
    ["segontium", "caergybi"],
]

INTRO_EN = [
    "In AD 48 the Roman army reached the borders of Wales, and the Britons who lived here met it with the longest and hardest fight of the whole conquest of Britain. Caradog led the Silures and the Ordovices until AD 51; the Silures wore out a governor and beat a legion in the field; the people of Ynys Môn stood on their own shore to face the legions in AD 60; and only about AD 78 did the Ordovices of the north lay down their arms, after about thirty years.[[cite:g37-lloyd-conquest]] Even then Rome held most of Wales with soldiers in forts, two great fortresses on its edges at Caerleon and Chester, and roads between them, while the Britons went on farming their own land and speaking their own language.",
    "For more than three centuries after that, the Britons of Wales lived beside Rome and took from it what they chose. The Silures ran their own town at Caerwent under their own council, and the Demetae had theirs at Carmarthen, the only two Roman towns in Wales.[[cite:rr-mw-twotowns]] Gold was dug at Dolaucothi, roads such as Sarn Helen crossed the hills, and the speech of the Britons took in Latin words that are still everyday Cymraeg: pont, ffenestr, pobl and corff among them.[[cite:rw-trudgill-latin]] Christianity came, and Julius and Aaron of Caerleon died for it. In AD 383 Macsen Wledig, Magnus Maximus, was made emperor in Britain and led its soldiers to rule the West, and the kings of Wales would count him as their forefather. By AD 410 the Britons were governing themselves again, and from them rose the kingdoms of Gwynedd, Powys and Dyfed.[[cite:g28-lloyd-rome]] This is their story, and I tell it from the Britons’ side.",
    "!! map-forts",
]
INTRO_CY = [
    "Yn 48 OC cyrhaeddodd byddin Rhufain ffiniau Cymru, a chyfarfu’r Brythoniaid a drigai yma â hi gyda brwydr hwyaf a chaletaf holl goncwest Prydain. Arweiniodd Caradog y Silwriaid a’r Ordofigiaid hyd 51 OC; llethodd y Silwriaid lywodraethwr a threchu lleng yn y maes; safodd pobl Ynys Môn ar eu glan eu hunain i wynebu’r llengoedd yn 60 OC; a dim ond tua 78 OC y rhoes Ordofigiaid y gogledd eu harfau i lawr, wedi mwy na deng mlynedd ar hugain.[[cite:g37-lloyd-conquest]] Hyd yn oed wedyn daliodd Rhufain y rhan fwyaf o Gymru â milwyr mewn caerau, dwy gaer fawr ar ei hymylon yng Nghaerllion a Chaer, a ffyrdd rhyngddynt, tra daliai’r Brythoniaid i ffermio eu tir eu hunain a siarad eu hiaith eu hunain.",
    "Am fwy na thair canrif wedi hynny bu Brythoniaid Cymru’n byw ochr yn ochr â Rhufain gan gymryd ohoni yr hyn a fynnent. Rhedai’r Silwriaid eu tref eu hunain yng Nghaer-went dan eu cyngor eu hunain, ac roedd gan y Demetae eu tref hwythau yng Nghaerfyrddin, yr unig ddwy dref Rufeinig yng Nghymru.[[cite:rr-mw-twotowns]] Cloddiwyd aur yn Nolau Cothi, croesai ffyrdd fel Sarn Helen y bryniau, a derbyniodd iaith y Brythoniaid eiriau Lladin sy’n Gymraeg bob dydd o hyd: pont, ffenestr, pobl a corff yn eu plith.[[cite:rw-trudgill-latin]] Daeth Cristnogaeth, a bu farw Iŵl ac Aaron o Gaerllion drosti. Yn 383 OC gwnaed Macsen Wledig, Magnus Maximus, yn ymerawdwr ym Mhrydain, ac arweiniodd ei milwyr i lywodraethu’r Gorllewin, a byddai brenhinoedd Cymru’n ei gyfrif yn gyndad iddynt. Erbyn 410 OC roedd y Brythoniaid yn eu llywodraethu eu hunain eto, ac ohonynt hwy y cododd teyrnasoedd Gwynedd, Powys a Dyfed.[[cite:g28-lloyd-rome]] Dyma eu hanes, ac rwy’n ei adrodd o ochr y Brythoniaid.",
    "!! map-forts",
]

PEOPLES_EN = [
    "## The Peoples Who Met Rome",
    "Wales was not one kingdom when the legions came, but the home of several peoples whose names the Roman writers kept for us. The Silures held the south-east, the land that became Gwent and Morgannwg. The Demetae held the south-west, the later Dyfed. The Ordovices held the wide country of the middle and the north, the land that became the Powys of a later age, and old names such as Rhyd Orddwy near Rhyl and Dinorwig in Arfon still seem to carry theirs.[[cite:g43-lloyd-ordovices]] The Deceangli held the north-east, the later Tegeingl in Flintshire, a country rich in lead: within a few years of the conquest pigs of lead were being cast there and stamped with the people’s own name.[[cite:g43-lloyd-decangi]] They lived on farms of round houses and in hill forts on the high ground, and on Ynys Môn stood the great home of the druids, the teachers of the Britons.",
    "-> story-druids.html | The Druids, teachers of the Britons",
]
PEOPLES_CY = [
    "## Y Bobloedd a Gyfarfu â Rhufain",
    "Nid un deyrnas oedd Cymru pan ddaeth y llengoedd, ond cartref sawl pobl y cadwodd yr awduron Rhufeinig eu henwau i ni. Daliai’r Silwriaid y de-ddwyrain, y tir a ddaeth yn Went a Morgannwg. Daliai’r Demetae y de-orllewin, Dyfed yn ddiweddarach. Daliai’r Ordofigiaid wlad eang y canolbarth a’r gogledd, y tir a ddaeth yn Bowys oes ddiweddarach, ac mae hen enwau fel Rhyd Orddwy ger y Rhyl a Dinorwig yn Arfon fel petaent yn dal i gario eu henw hwy.[[cite:g43-lloyd-ordovices]] Daliai’r Deceangli y gogledd-ddwyrain, Tegeingl yn Sir y Fflint yn ddiweddarach, gwlad gyfoethog mewn plwm: o fewn ychydig flynyddoedd i’r goncwest roedd moch plwm yn cael eu bwrw yno a’u stampio ag enw’r bobl eu hunain.[[cite:g43-lloyd-decangi]] Roeddynt yn byw ar ffermydd o dai crwn ac mewn bryngaerau ar y tir uchel, ac ar Ynys Môn safai cartref mawr y derwyddon, athrawon y Brythoniaid.",
    "-> story-druids.html | Y Derwyddon, athrawon y Brythoniaid",
]

CARADOG_EN = [
    "## Caradog Leads the Britons",
    "The first leader of that long war was Caradog, Caratacus to the Romans, son of Cunobelinus, who had fought the invaders in the south-east since AD 43 alongside his brother Togodumnus.[[cite:g37-lloyd-conquest]] When the south-east fell he came west, and for some three years he gathered the Silures and the Ordovices into one resistance; hill forts called Caer Caradog on the border may still keep a memory of his war.[[cite:g43-lloyd-caratacus]] The Silures, Tacitus says, were full of confidence in his might. He chose his ground in the land of the Ordovices, high hills with a river of uncertain depth before them, and piled up stones as a rampart where the slopes were gentle; then he went from rank to rank and called on the names of their forefathers, who had driven back the dictator Julius Caesar.[[cite:ro-annals12]]",
    "In AD 51 the legions of Ostorius Scapula broke that line, and Caradog’s wife, daughter and brothers were taken. He escaped to the Brigantes of the north, whose queen, Cartimandua, handed him over to Rome. He was led through the city in chains before the Emperor Claudius, but he did not beg. He spoke as a king to a king: he had had men and horses, arms and wealth, and what wonder was it if he was unwilling to lose them?[[cite:ro-speech,g43-lloyd-caratacus]] Claudius set him and his family free, and his name has lived in Wales ever since.",
    "> If you Romans choose to lord it over the world, does it follow that the world is to accept slavery? | Caradog before the Emperor Claudius, AD 51, as Tacitus tells it (Annals XII.37)",
    "!! person-caratacus",
    "-> story-caradog.html | King Caradog: the Briton who stood against Rome",
]
CARADOG_CY = [
    "## Caradog yn Arwain y Brythoniaid",
    "Arweinydd cyntaf y rhyfel hir hwnnw oedd Caradog, Caratacus i’r Rhufeiniaid, mab Cunobelinus, a fu’n ymladd y goresgynwyr yn y de-ddwyrain ers 43 OC ochr yn ochr â’i frawd Togodumnus.[[cite:g37-lloyd-conquest]] Pan syrthiodd y de-ddwyrain daeth i’r gorllewin, ac am ryw dair blynedd casglodd y Silwriaid a’r Ordofigiaid yn un gwrthsafiad; efallai fod bryngaerau o’r enw Caer Caradog ar y ffin yn dal i gadw cof am ei ryfel.[[cite:g43-lloyd-caratacus]] Roedd y Silwriaid, medd Tacitus, yn llawn hyder yn ei nerth. Dewisodd ei dir yng ngwlad yr Ordofigiaid, bryniau uchel ac afon o ddyfnder ansicr o’u blaen, a phentyrru cerrig yn rhagfur lle’r oedd y llethrau’n esmwyth; yna aeth o reng i reng a galw ar enwau eu cyndadau, a yrrodd yr unben Iwl Cesar yn ei ôl.[[cite:ro-annals12]]",
    "Yn 51 OC torrodd llengoedd Ostorius Scapula y llinell honno, a daliwyd gwraig, merch a brodyr Caradog. Dihangodd at Frigantes y gogledd, a’u brenhines Cartimandua a’i trosglwyddodd i Rufain. Arweiniwyd ef drwy’r ddinas mewn cadwynau gerbron yr Ymerawdwr Clawdiws, ond nid ymbiliodd. Siaradodd fel brenin wrth frenin: bu ganddo wŷr a meirch, arfau a chyfoeth, a pha ryfedd os oedd yn amharod i’w colli?[[cite:ro-speech,g43-lloyd-caratacus]] Rhyddhaodd Clawdiws ef a’i deulu, ac mae ei enw wedi byw yng Nghymru byth er hynny.",
    "> Os dewiswch chi’r Rhufeiniaid arglwyddiaethu ar y byd, a ddilyn hynny fod rhaid i’r byd dderbyn caethwasiaeth? | Caradog gerbron yr Ymerawdwr Clawdiws, 51 OC, fel yr adrodd Tacitus (Annales XII.37)",
    "!! person-caratacus",
    "-> story-caradog.html | Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain",
]

SILURES_MORE_EN = (
    "The loss of their king made the Silures fight harder, not less. Moved, Tacitus says, by pity for so great a king, they fell on the camp-prefect and the legionary cohorts left to build forts in their country, and killed the prefect, eight centurions and the bravest of his men; they routed a foraging party and the cavalry sent to save it.[[cite:b3a-tac12-silures]] By the time a new governor, Aulus Didius, arrived, the Silures had beaten a whole legion in the field under Manlius Valens and were ranging far and wide across the country.[[cite:b3a-tac12-silures]] It took more than twenty years, and a governor who wrote books on the art of war, to bring them to terms. Julius Frontinus, who came in AD 74, subdued them at last, and Tacitus admits that he had to overcome not only the courage of the Silures but the hard country they defended.[[cite:ro-agricola,g37-lloyd-conquest]]")
SILURES_MORE_CY = (
    "Gwnaeth colli eu brenin i’r Silwriaid ymladd yn galetach, nid yn llai. Wedi’u cyffroi, medd Tacitus, gan dosturi dros frenin mor fawr, ymosodasant ar raglaw’r gwersyll a’r minteioedd lleng a adawyd i godi caerau yn eu gwlad, a lladd y rhaglaw, wyth canwriad a dewraf ei wŷr; gyrasant ar ffo fintai a chwiliai am fwyd a’r marchogion a anfonwyd i’w hachub.[[cite:b3a-tac12-silures]] Erbyn i lywodraethwr newydd, Aulus Didius, gyrraedd, roedd y Silwriaid wedi trechu lleng gyfan yn y maes dan Manlius Valens ac yn crwydro’n bell ac yn eang ar draws y wlad.[[cite:b3a-tac12-silures]] Cymerodd fwy nag ugain mlynedd, a llywodraethwr a ysgrifennodd lyfrau ar gelfyddyd rhyfel, i ddod â hwy i delerau. Julius Frontinus, a ddaeth yn 74 OC, a’u darostyngodd o’r diwedd, ac mae Tacitus yn cyfaddef bod rhaid iddo drechu nid yn unig ddewrder y Silwriaid ond y wlad galed a amddiffynnent.[[cite:ro-agricola,g37-lloyd-conquest]]")

MON_EN = [
    "## Môn, Island of the Druids",
    "In the north the war turned on Ynys Môn, the island that fed the resistance and sheltered those who fled from the legions. In AD 60 or 61 the governor Suetonius Paulinus built flat-bottomed boats for his foot soldiers, while his cavalry forded or swam the Menai Strait beside their horses.[[cite:g43-lloyd-mona,ro-agricola]] The people of Môn stood on the shore to meet them: the warriors in their ranks, women in black running among them with torches, and a circle of druids lifting their hands to heaven. Tacitus, a Roman, admits that the sight stopped the legionaries where they stood, as though their limbs were paralysed.[[cite:dr-tacitus]]",
    "Rome took the shore that year, but not the island for long. In the very hour of that attack news came of the great rising of Buddug, Boudica, queen of the Iceni, in the east, and Suetonius had to march his army away across Britain to meet her.[[cite:g37-lloyd-conquest,dr-tacitus]] Môn was left to its own people for almost twenty more years.",
    "!! menai",
]
MON_CY = [
    "## Môn, Ynys y Derwyddon",
    "Yn y gogledd trodd y rhyfel ar Ynys Môn, yr ynys a fwydai’r gwrthsafiad ac a gysgodai’r rhai a ffoai rhag y llengoedd. Yn 60 neu 61 OC adeiladodd y llywodraethwr Suetonius Paulinus gychod gwaelod-gwastad i’w wŷr traed, tra rhydiai neu nofiai ei farchogion y Fenai wrth ochr eu ceffylau.[[cite:g43-lloyd-mona,ro-agricola]] Safodd pobl Môn ar y lan i’w cyfarfod: y rhyfelwyr yn eu rhengoedd, gwragedd mewn du yn rhedeg yn eu plith â ffaglau, a chylch o dderwyddon yn codi eu dwylo i’r nefoedd. Mae Tacitus, Rhufeiniwr, yn cyfaddef i’r olygfa atal y llengfilwyr yn eu hunfan, fel petai eu cyrff wedi’u parlysu.[[cite:dr-tacitus]]",
    "Cipiodd Rhufain y lan y flwyddyn honno, ond nid yr ynys am hir. Yn awr yr ymosodiad hwnnw daeth newydd am wrthryfel mawr Buddug, brenhines yr Iceni, yn y dwyrain, a bu rhaid i Suetonius arwain ei fyddin i ffwrdd ar draws Prydain i’w chyfarfod.[[cite:g37-lloyd-conquest,dr-tacitus]] Gadawyd Môn i’w phobl ei hun am bron i ugain mlynedd arall.",
    "!! menai",
]

ORDOVICES_HEAD = ("## The Ordovices Strike Back", "## Yr Ordofigiaid yn Taro’n Ôl")
ORDOVICES_AFTER_EN = [
    "To hold the north-west Agricola built the fort of Segontium on the hill above the Seiont at Caernarfon, and the Roman army stayed there longer than anywhere else in Wales.[[cite:g37-museum-segontium]] The people of Môn and Arfon lived on under its walls, and their descendants would make Arfon the heart of Gwynedd.",
    "-> visit-mon.html | Visit Ynys Môn: its sites and stories",
    "!! segontium",
]
ORDOVICES_AFTER_CY = [
    "I ddal y gogledd-orllewin cododd Agricola gaer Segontium ar y bryn uwchben Afon Seiont yng Nghaernarfon, ac arhosodd y fyddin Rufeinig yno’n hwy nag yn unman arall yng Nghymru.[[cite:g37-museum-segontium]] Daliodd pobl Môn ac Arfon i fyw dan ei muriau, a byddai eu disgynyddion yn gwneud Arfon yn galon Gwynedd.",
    "-> visit-mon.html | Ymweld ag Ynys Môn: ei safleoedd a’i hanesion",
    "!! segontium",
]

ROADS_EN = [
    "## Roads Across the Hills",
    "The fortresses and forts were tied together by roads, and some of them are still walked today. From Carmarthen a road ran north through the hills of Ceredigion, and from the Wyre onwards it bears the name Sarn Helen; at the crossing of the Teifi the fort of Llanio guarded it, where an inscription names a cohort of Spanish auxiliaries, the Astures.[[cite:f28a-lloyd-roads]] Another road followed the Tywi past Llandeilo, where a milestone of the emperor Tacitus was found, to the fort at Llandovery, then crossed the watershed, where another milestone, of the emperor Postumus, has been found, and ran down the Usk valley to Y Gaer near Brecon.[[cite:f28a-lloyd-roads]]",
    "High on the moors above Trawsfynydd, where four Roman roads met, stood the fort of Tomen y Mur, built in Agricola’s campaign about AD 77 or 78, rebuilt in stone under Hadrian, and left empty by about the middle of the second century.[[cite:g01-heneb-tomen]] Welsh tradition gives the roads to a Welsh woman. In the Dream of Macsen Wledig, Elen of Arfon, wife of Macsen, had roads made from one stronghold to another across the island, and old roads in Wales are still called Sarn Elen, Ffordd Elen and Llwybr Elen.[[cite:bk3-wcd-elen]]",
    "!! sarnhelen",
    "!! anci-tomen-y-mur",
]
ROADS_CY = [
    "## Ffyrdd Dros y Bryniau",
    "Clymwyd y caerau mawr a bach ynghyd gan ffyrdd, ac mae pobl yn cerdded rhai ohonynt o hyd. O Gaerfyrddin rhedai ffordd tua’r gogledd drwy fryniau Ceredigion, ac o Afon Wyre ymlaen mae’n dwyn yr enw Sarn Helen; wrth groesfan Teifi fe’i gwarchodid gan gaer Llanio, lle mae arysgrif yn enwi mintai o filwyr cynorthwyol o Sbaen, yr Astures.[[cite:f28a-lloyd-roads]] Dilynai ffordd arall Afon Tywi heibio i Landeilo, lle cafwyd carreg filltir yr ymerawdwr Tacitus, at y gaer yn Llanymddyfri, yna croesi’r gwahanfa, lle cafwyd carreg filltir arall, un yr ymerawdwr Postumus, a rhedeg i lawr dyffryn Wysg at Y Gaer ger Aberhonddu.[[cite:f28a-lloyd-roads]]",
    "Yn uchel ar y rhostir uwchben Trawsfynydd, lle cyfarfyddai pedair ffordd Rufeinig, safai caer Tomen y Mur, a godwyd yn ymgyrch Agricola tua 77 neu 78 OC, a ailgodwyd mewn carreg dan Hadrian, ac a adawyd yn wag erbyn tua chanol yr ail ganrif.[[cite:g01-heneb-tomen]] Mae traddodiad Cymru’n rhoi’r ffyrdd i Gymraes. Ym Mreuddwyd Macsen Wledig, Elen o Arfon, gwraig Macsen, a barodd wneud ffyrdd o un gaer i’r llall ar draws yr ynys, a gelwir hen ffyrdd yng Nghymru o hyd yn Sarn Elen, Ffordd Elen a Llwybr Elen.[[cite:bk3-wcd-elen]]",
    "!! sarnhelen",
    "!! anci-tomen-y-mur",
]

CAERLEON_PICS = ["!! caerleon", "-> place-caerleon.html | Caerleon: the fortress, the baths and the amphitheatre"]
CAERLEON_PICS_CY = ["!! caerleon", "-> place-caerleon.html | Caerllion: y gaer, y baddonau a’r amffitheatr"]

CAERWENT_PICS = ["!! place-caerwent", "!! silurum"]

MORIDUNUM_EN = [
    "## Moridunum, Town of the Demetae",
    "In the west the Demetae had a town of their own too. Moridunum, Carmarthen, grew from a Roman fort built on the Tywi in AD 75, and digging has found its public buildings and an amphitheatre, half of which can be seen today, cut into the hillside.[[cite:g03-coflein-carmarthen,g03-coflein-carm-amph]] Carmarthen still claims to be the oldest town in Wales, and Welsh tradition gives it another name, Caerfyrddin, the fort of Myrddin the prophet-poet.[[cite:g03-coflein-carmarthen]]",
    "!! moridunum",
]
MORIDUNUM_CY = [
    "## Moridunum, Tref y Demetae",
    "Yn y gorllewin roedd gan y Demetae hwythau dref eu hunain. Tyfodd Moridunum, Caerfyrddin, o gaer Rufeinig a godwyd ar Afon Tywi yn 75 OC, a chafodd cloddio hyd i’w hadeiladau cyhoeddus ac amffitheatr, y gellir gweld ei hanner heddiw, wedi’i thorri i lethr y bryn.[[cite:g03-coflein-carmarthen,g03-coflein-carm-amph]] Mae Caerfyrddin yn dal i hawlio mai hi yw tref hynaf Cymru, ac mae traddodiad Cymru’n rhoi ei henw iddi, caer Myrddin y bardd-broffwyd.[[cite:g03-coflein-carmarthen]]",
    "!! moridunum",
]

GOLD_EN = [
    "## The Gold of Dolaucothi",
    "The hills of Wales held riches, and Rome came for them. At Dolaucothi, near Pumsaint in the Cothi valley, gold had been mined long before the legions came. The Romans set up a fort where Pumsaint stands soon after they reached Carmarthenshire about AD 70, and between AD 70 and 80 began mining on a great scale: open-cast workings and tunnels cut into the rock with picks and hammers, and water brought along leats into tanks to scour the hillside and wash the crushed ore. Their pick-marks can still be seen. Dolaucothi is the only Roman gold mine known in Britain.[[cite:g43-nt-dolaucothi]] The mines were worked from the first century into the third.[[cite:g03-oxrep-dolau]]",
    "In 1797 a farmer ploughing near the mines turned up a hoard of gold ornaments, among them part of a Roman bracelet with serpents’ heads, now in the British Museum.[[cite:g43-nt-dolaucothi]] The gold of Wales was still being dug at Dolaucothi until October 1938.[[cite:g43-nt-dolaucothi]]",
    "!! place-dolaucothi",
]
GOLD_CY = [
    "## Aur Dolau Cothi",
    "Roedd cyfoeth ym mryniau Cymru, a daeth Rhufain i’w gael. Yn Nolau Cothi, ger Pumsaint yn nyffryn Cothi, cloddiwyd aur ymhell cyn i’r llengoedd ddod. Cododd y Rhufeiniaid gaer lle saif Pumsaint yn fuan wedi iddynt gyrraedd Sir Gâr tua 70 OC, a rhwng 70 ac 80 OC dechreuwyd cloddio ar raddfa fawr: gweithfeydd agored a thwneli wedi’u torri i’r graig â cheibiau a morthwylion, a dŵr wedi’i ddwyn ar hyd ffosydd i danciau i sgwrio llethr y bryn a golchi’r mwyn mâl. Gellir gweld olion eu ceibiau o hyd. Dolau Cothi yw’r unig fwynglawdd aur Rhufeinig a wyddys ym Mhrydain.[[cite:g43-nt-dolaucothi]] Gweithiwyd y mwyngloddiau o’r ganrif gyntaf hyd y drydedd.[[cite:g03-oxrep-dolau]]",
    "Yn 1797 trodd ffermwr a arddai ger y mwyngloddiau gelc o dlysau aur, yn eu plith ran o freichled Rufeinig â phennau seirff, sydd heddiw yn yr Amgueddfa Brydeinig.[[cite:g43-nt-dolaucothi]] Roedd aur Cymru’n dal i gael ei gloddio yn Nolau Cothi hyd fis Hydref 1938.[[cite:g43-nt-dolaucothi]]",
    "!! place-dolaucothi",
]

SEA_EN = [
    "## Walls Against the Sea Raiders",
    "In the third century the danger to Wales came from the sea, and the forts that rose then were built to guard the Britons’ coast. At Cardiff, where Roman forts had stood beside the Taff since the late 50s AD, a new fort was raised from the middle of the third century with a stout wall, fourteen towers and two gateways with twin towers. The great outer walls of Cardiff Castle that people walk past today are a rebuilding of that late Roman fort on its own lines.[[cite:g08-coflein-cdfroman]]",
    "At Holyhead, on low cliffs above the harbour of Ynys Môn, the fort of Caer Gybi was built in the same century as part of a chain of coastal defences, perhaps with a watchtower on the top of Holyhead Mountain. Its walls still stand up to 4 metres high and 1.5 metres thick, with towers at the corners.[[cite:g37-cadw-caergybi]] The town still carries the name of the fort, Caer Gybi.",
    "!! caergybi",
    "-> visit-eryri.html | Visit Eryri: Caernarfon, Segontium and the north-west",
]
SEA_CY = [
    "## Muriau Rhag Ysbeilwyr y Môr",
    "Yn y drydedd ganrif o’r môr y deuai’r perygl i Gymru, a chodwyd y caerau a gododd bryd hynny i warchod arfordir y Brythoniaid. Yng Nghaerdydd, lle safai caerau Rhufeinig ger Afon Taf ers diwedd y 50au OC, codwyd caer newydd o ganol y drydedd ganrif gyda mur cadarn, pedwar tŵr ar ddeg a dau borth â thyrau deuol. Mae muriau allanol mawr Castell Caerdydd y mae pobl yn cerdded heibio iddynt heddiw yn ailgodiad o’r gaer Rufeinig hwyr honno ar ei llinellau ei hun.[[cite:g08-coflein-cdfroman]]",
    "Yng Nghaergybi, ar glogwyni isel uwchben harbwr Ynys Môn, codwyd caer Caer Gybi yn yr un ganrif yn rhan o gadwyn o amddiffynfeydd ar yr arfordir, efallai gyda thŵr gwylio ar gopa Mynydd Twr. Mae ei muriau’n sefyll hyd at 4 metr o uchder ac 1.5 metr o drwch o hyd, gyda thyrau ar y corneli.[[cite:g37-cadw-caergybi]] Mae’r dref yn dal i ddwyn enw’r gaer, Caergybi.",
    "!! caergybi",
    "-> visit-eryri.html | Ymweld ag Eryri: Caernarfon, Segontium a’r gogledd-orllewin",
]

FAITH_EN = [
    "## Julius and Aaron, the First Martyrs of Wales",
    "Christianity reached the Britons while Rome still ruled, and Wales gave it its first martyrs. Gildas, the earliest writer of the Britons whose book survives, tells how in the days of persecution God lit for the Britons the bright lamps of holy martyrs, and among them he names Aaron and Julius, citizens of the City of the Legions, Caerleon.[[cite:ro-gildas-10]] The faith they died for grew into the church of the saints, of Dyfrig, Illtud, Teilo and Dewi, in the age that followed.",
    "-> story-christianity.html | How Christianity came to the Britons",
]
FAITH_CY = [
    "## Iŵl ac Aaron, Merthyron Cyntaf Cymru",
    "Cyrhaeddodd Cristnogaeth y Brythoniaid tra oedd Rhufain yn dal i reoli, a rhoes Cymru iddi ei merthyron cyntaf. Mae Gildas, yr awdur cynharaf o blith y Brythoniaid y mae ei lyfr wedi goroesi, yn adrodd sut y goleuodd Duw i’r Brythoniaid, yn nyddiau’r erlid, lampau disglair merthyron sanctaidd, ac yn eu plith mae’n enwi Aaron ac Iŵl, dinasyddion Dinas y Llengoedd, Caerllion.[[cite:ro-gildas-10]] Tyfodd y ffydd y buont farw drosti yn eglwys y saint, Dyfrig, Illtud, Teilo a Dewi, yn yr oes a ddilynodd.",
    "-> story-christianity.html | Sut y daeth Cristnogaeth at y Brythoniaid",
]

WORDS_EN = [
    "## Words Cymraeg Kept From Latin",
    "The Britons did not give up their language under Rome. They kept it, and they enriched it. About 800 Latin words found their way into Brittonic, the language from which Cymraeg grew, and they came not from books but from Britons and ordinary Romans meeting face to face, in the market, at the fort gate and on the road.[[cite:rw-trudgill-latin]] That is why they are everyday words. Porth, a gate or door, comes from porta; pont, a bridge, from pons; ffenestr, a window, from fenestra, the ordinary Welsh word for a window for more than 1,500 years. Barf, a beard, comes from barba; nifer, a number, from numerus; pobl, people, from populus; corff, a body, from corpus; ysgrifennu, to write, from scribere; and parod, ready, from paratus.[[cite:rw-trudgill-latin]]",
    "Many of the same words live on in Cornish and Breton, the sister languages of Cymraeg, because the Britons of all three lands took them in together while Rome was here.[[cite:rw-trudgill-latin]] Rome’s own tongue faded from these islands when its soldiers left; the language of the Britons outlived it, and carries a little of it still, every time someone in Wales crosses a pont or opens a ffenestr.",
]
WORDS_CY = [
    "## Geiriau a Gadwodd y Gymraeg o’r Lladin",
    "Nid ildiodd y Brythoniaid eu hiaith dan Rufain. Fe’i cadwasant, a’i chyfoethogi. Daeth tua 800 o eiriau Lladin i’r Frythoneg, yr iaith y tyfodd y Gymraeg ohoni, ac nid o lyfrau y daethant ond o Frythoniaid a Rhufeiniaid cyffredin yn cyfarfod wyneb yn wyneb, yn y farchnad, wrth borth y gaer ac ar y ffordd.[[cite:rw-trudgill-latin]] Dyna pam mai geiriau bob dydd ydynt. Daw porth o porta; pont o pons; ffenestr o fenestra, y gair cyffredin Cymraeg am ffenestr ers dros 1,500 o flynyddoedd. Daw barf o barba; nifer o numerus; pobl o populus; corff o corpus; ysgrifennu o scribere; a parod o paratus.[[cite:rw-trudgill-latin]]",
    "Mae llawer o’r un geiriau’n fyw yn y Gernyweg a’r Llydaweg, chwaer-ieithoedd y Gymraeg, am i Frythoniaid y tair gwlad eu derbyn gyda’i gilydd tra oedd Rhufain yma.[[cite:rw-trudgill-latin]] Diflannodd iaith Rhufain ei hun o’r ynysoedd hyn pan aeth ei milwyr; goroesodd iaith y Brythoniaid hi, ac mae’n cario ychydig ohoni o hyd, bob tro y bydd rhywun yng Nghymru’n croesi pont neu’n agor ffenestr.",
]

MACSEN_EN = [
    "## Macsen Wledig, Emperor From Britain",
    "In AD 383 the army in Britain made its commander emperor. He was Magnus Maximus, Macsen Wledig to the Cymry, and the Roman writer Orosius, no friend of his cause, still called him an energetic and upright man, worthy of being Augustus, made emperor in Britain by the army almost against his will.[[cite:an-orosius]] He crossed to Gaul with the soldiers of Britain, defeated the emperor Gratian, who was killed on 25 August 383, and ruled the West for five years.[[cite:g28-lloyd-rome,an-orosius]] The History of the Britons says that he gave his soldiers lands across the sea, and that they were the Britons of Armorica, Brittany, who remain there to this day.[[cite:an-hb27]]",
    "Wales never forgot him. In Breuddwyd Macsen Wledig, the Dream of Macsen, the emperor sees in a dream a maiden whose beauty was harder to look at than the sun at its brightest; his messengers find her at Caer Aber Seint, Segontium, and he comes to Arfon and makes Elen his wife.[[cite:bk3-wcd-elen,td2611e-cadw-segontium]] Welsh tradition makes her the daughter of Eudaf, a prince of Arfon, and the mother of Saint Peblig, whose church at Llanbeblig stands beside the fort.[[cite:bk3-wcd-elen,g37-lloyd-occupation]] The kings of Wales counted Macsen as their forefather: on the Pillar of Eliseg near Llangollen, set up in the ninth century, the royal house of Powys traced its line from the emperor Maximus.[[cite:lp-eliseg-coflein]]",
    "-> story-macsen.html | Macsen Wledig: the emperor from Britain",
]
MACSEN_CY = [
    "## Macsen Wledig, Ymerawdwr o Brydain",
    "Yn 383 OC gwnaeth y fyddin ym Mhrydain ei chadlywydd yn ymerawdwr. Magnus Maximus oedd ef, Macsen Wledig i’r Cymry, ac roedd yr awdur Rhufeinig Orosius, nad oedd yn gyfaill i’w achos, yn dal i’w alw’n ŵr egnïol a chywir, yn deilwng o fod yn Awgwstws, a wnaed yn ymerawdwr ym Mhrydain gan y fyddin bron yn erbyn ei ewyllys.[[cite:an-orosius]] Croesodd i Âl gyda milwyr Prydain, trechodd yr ymerawdwr Gratian, a laddwyd ar 25 Awst 383, a llywodraethodd y Gorllewin am bum mlynedd.[[cite:g28-lloyd-rome,an-orosius]] Mae Hanes y Brytaniaid yn dweud iddo roi tiroedd dros y môr i’w filwyr, ac mai hwy oedd Brythoniaid Armorica, Llydaw, sy’n aros yno hyd heddiw.[[cite:an-hb27]]",
    "Nid anghofiodd Cymru ef byth. Ym Mreuddwyd Macsen Wledig mae’r ymerawdwr yn gweld mewn breuddwyd forwyn yr oedd yn anos edrych ar ei harddwch nag ar yr haul ar ei ddisgleiriaf; mae ei negeswyr yn ei chael yng Nghaer Aber Seint, Segontium, a daw yntau i Arfon a gwneud Elen yn wraig iddo.[[cite:bk3-wcd-elen,td2611e-cadw-segontium]] Mae traddodiad Cymru’n ei gwneud yn ferch i Eudaf, tywysog yn Arfon, ac yn fam i Sant Peblig, y saif ei eglwys yn Llanbeblig wrth ymyl y gaer.[[cite:bk3-wcd-elen,g37-lloyd-occupation]] Cyfrifai brenhinoedd Cymru Facsen yn gyndad iddynt: ar Golofn Eliseg ger Llangollen, a godwyd yn y nawfed ganrif, olrheiniodd tŷ brenhinol Powys ei linach o’r ymerawdwr Maximus.[[cite:lp-eliseg-coflein]]",
    "-> story-macsen.html | Macsen Wledig: yr ymerawdwr o Brydain",
]

END_EN = [
    "## The Britons Rule Themselves Again",
    "After Macsen the soldiers of Rome grew fewer in Britain. Stilicho, the great general of the emperor Honorius, took troops away to fight Alaric about AD 402, and from about AD 360 raiders from Ireland crossed the sea to the coasts of Wales.[[cite:g28-lloyd-rome]] In AD 406 the army in Britain, cut off from Rome, raised three emperors in a few months, and the last of them, Constantine, led his troops across the Channel to Gaul. When the Britons saw that he would not defend them, they took their defence into their own hands. By AD 409, as the Greek historian Zosimus tells it, they had thrown out the officers of Rome, taken up arms and freed their own cities, living no longer under Roman law but as they themselves chose. The Britons had freed themselves from Rome. The letter of AD 410 in which the emperor Honorius told certain cities to look to their own defence is often said to have been sent to Britain, but it may well have been meant for Bruttium in the south of Italy, whose name is written almost the same way in Greek.[[cite:g38-lloyd-410,g28-lloyd-rome]]",
    "The Britons of Wales had never stopped being themselves. They had kept their land, their farms and their language through three and a half centuries beside Rome, and now they ruled it again. From them rose the kingdoms of Gwynedd, Powys and Dyfed, Gwent and Glywysing, and with them came the age of the saints, when Wales filled with llannau and its own church.",
    "-> kings-gwynedd.html | The kingdom of Gwynedd",
    "-> kings-powys.html | The kingdom of Powys",
    "-> kings-dyfed.html | The kingdom of Dyfed",
    "-> era-saints.html | The next age: the Age of the Saints",
    "## The Years of Roman Wales",
    "|| AD 43 | The Roman army lands in Britain; Caradog and his brother Togodumnus lead the fight in south-east Britain",
    "|| AD 47–48 | Ostorius Scapula marches against the Deceangli; the war in Wales begins",
    "|| AD 48–51 | Caradog leads the Silures and Ordovices; taken to Rome, he speaks before Claudius and is set free",
    "|| AD 52 | The Silures defeat a Roman legion under Manlius Valens",
    "|| AD 60 or 61 | Suetonius Paulinus attacks Ynys Môn; Buddug’s rising calls him away",
    "|| AD 70–80 | Gold mining begins on a great scale at Dolaucothi",
    "|| AD 74–78 | Frontinus wars on the Silures; Caerleon and Carmarthen are founded; Agricola fights the Ordovices and takes Môn; Segontium built in AD 77",
    "|| About AD 220 | The council of the Silures at Caerwent sets up its stone for Tiberius Claudius Paulinus",
    "|| 200s | New forts at Cardiff and Caer Gybi guard the coast against raiders from the sea",
    "|| About AD 300 | The Second Legion leaves Caerleon",
    "|| AD 383 | Macsen Wledig made emperor in Britain; he rules the West until AD 388",
    "|| About AD 394 | The last soldiers leave Segontium",
    "|| AD 406–410 | The Britons send away Rome’s officers and govern themselves",
]
END_CY = [
    "## Y Brythoniaid yn eu Llywodraethu eu Hunain Eto",
    "Wedi Macsen aeth milwyr Rhufain yn llai ym Mhrydain. Aeth Stilicho, cadfridog mawr yr ymerawdwr Honorius, â milwyr i ffwrdd i ymladd Alaric tua 402 OC, ac o tua 360 OC croesai ysbeilwyr o Iwerddon y môr i arfordiroedd Cymru.[[cite:g28-lloyd-rome]] Yn 406 OC cododd y fyddin ym Mhrydain, wedi’i thorri i ffwrdd o Rufain, dri ymerawdwr mewn ychydig fisoedd, ac arweiniodd yr olaf ohonynt, Cystennin, ei filwyr dros y Sianel i Âl. Pan welodd y Brythoniaid na fyddai’n eu hamddiffyn, cymerasant eu hamddiffyn i’w dwylo eu hunain. Erbyn 409 OC, fel y dywed yr hanesydd Groegaidd Zosimus, roeddent wedi bwrw swyddogion Rhufain allan, codi arfau a rhyddhau eu dinasoedd eu hunain, gan fyw nid mwyach dan gyfraith Rhufain ond fel y mynnent eu hunain. Roedd y Brythoniaid wedi’u rhyddhau eu hunain o afael Rhufain. Dywedir yn aml mai at Brydain yr anfonwyd llythyr 410 OC, pan ddywedodd yr ymerawdwr Honorius wrth rai dinasoedd am ofalu am eu hamddiffyn eu hunain, ond efallai mai at Bruttium yn ne’r Eidal y bwriadwyd ef, gan fod yr enw wedi’i ysgrifennu bron yr un fath mewn Groeg.[[cite:g38-lloyd-410,g28-lloyd-rome]]",
    "Ni pheidiodd Brythoniaid Cymru erioed â bod yn hwy eu hunain. Roeddynt wedi cadw eu tir, eu ffermydd a’u hiaith drwy dair canrif a hanner ochr yn ochr â Rhufain, ac yn awr roeddynt yn ei lywodraethu eto. Ohonynt hwy y cododd teyrnasoedd Gwynedd, Powys a Dyfed, Gwent a Glywysing, a gyda hwy daeth oes y saint, pan lanwodd Cymru â llannau a’i heglwys ei hun.",
    "-> kings-gwynedd.html | Teyrnas Gwynedd",
    "-> kings-powys.html | Teyrnas Powys",
    "-> kings-dyfed.html | Teyrnas Dyfed",
    "-> era-saints.html | Yr oes nesaf: Oes y Saint",
    "## Blynyddoedd Cymru Rufeinig",
    "|| 43 OC | Byddin Rhufain yn glanio ym Mhrydain; Caradog a’i frawd Togodumnus yn arwain yr ymladd yn y de-ddwyrain",
    "|| 47–48 OC | Ostorius Scapula yn gorymdeithio yn erbyn y Deceangli; y rhyfel yng Nghymru’n dechrau",
    "|| 48–51 OC | Caradog yn arwain y Silwriaid a’r Ordofigiaid; wedi’i ddwyn i Rufain, mae’n siarad gerbron Clawdiws ac yn cael ei ryddhau",
    "|| 52 OC | Y Silwriaid yn trechu lleng Rufeinig dan Manlius Valens",
    "|| 60 neu 61 OC | Suetonius Paulinus yn ymosod ar Ynys Môn; gwrthryfel Buddug yn ei alw ymaith",
    "|| 70–80 OC | Dechrau cloddio aur ar raddfa fawr yn Nolau Cothi",
    "|| 74–78 OC | Frontinus yn rhyfela ar y Silwriaid; sefydlu Caerllion a Chaerfyrddin; Agricola’n ymladd yr Ordofigiaid ac yn cipio Môn; codi Segontium yn 77 OC",
    "|| Tua 220 OC | Cyngor y Silwriaid yng Nghaer-went yn codi ei garreg i Tiberius Claudius Paulinus",
    "|| 200au | Caerau newydd yng Nghaerdydd a Chaer Gybi yn gwarchod yr arfordir rhag ysbeilwyr o’r môr",
    "|| Tua 300 OC | Yr Ail Leng yn gadael Caerllion",
    "|| 383 OC | Gwneud Macsen Wledig yn ymerawdwr ym Mhrydain; mae’n llywodraethu’r Gorllewin hyd 388 OC",
    "|| Tua 394 OC | Y milwyr olaf yn gadael Segontium",
    "|| 406–410 OC | Y Brythoniaid yn anfon swyddogion Rhufain ymaith ac yn eu llywodraethu eu hunain",
]

# New finds of 2026 (the weekly discoveries check, 7 Dec 2026; sources dz-* in src/five_ten_disc1207.py)
FINDS_EN = [
    "## New Finds of 2026",
    "The story of Roman Wales is still being written, and 2026 added new chapters. At Margam, scans beneath the country park found the largest Roman villa yet known in Wales, inside a defended enclosure that may be older still.[[cite:dz-margam]] At Rossett near Wrexham, the first Roman villa confirmed in north Wales was dug again, and beneath its stone floors lay a quern stone from the Briton farm that came before it.[[cite:dz-rossett]] At Mancot near Hawarden, Heneb found a settlement with a workshop where brooches were cast in lead moulds, some of them bright with enamel, perhaps for sale to the soldiers of Chester across the river.[[cite:dz-mancot]] And at Llangynfelyn near Borth two Roman pigs of lead, stamped with the name of the emperor Domitian in AD 87, were declared treasure: the first from west Wales.[[cite:dz-pigs]]",
    "Together they show the Britons of Wales as they were: farmers who built fine houses, craftsmen who made beautiful things, and traders who sold to the Romans as well as fought them, on land their families had held since the Iron Age.",
    "-> town-margam.html | Margam: the Roman villa in the park",
    "-> story-rossett-roman-villa.html | The Rossett villa and the emperor’s lead",
    "-> story-mancot-roman-settlement.html | Mancot, the village of the brooch makers",
    "-> story-ceredigion-lead-ingots.html | The emperor’s lead in Ceredigion",
]
FINDS_CY = [
    "## Darganfyddiadau Newydd 2026",
    "Mae hanes Cymru Rufeinig yn dal i gael ei ysgrifennu, ac ychwanegodd 2026 benodau newydd. Ym Margam, cafodd sganiau dan y parc gwledig y fila Rufeinig fwyaf a wyddys yng Nghymru, y tu mewn i loc amddiffynnol a all fod yn hŷn eto.[[cite:dz-margam]] Yn yr Orsedd ger Wrecsam, cloddiwyd eto’r fila Rufeinig gyntaf a gadarnhawyd yng ngogledd Cymru, a than ei lloriau carreg gorweddai breuan o’r fferm Frythonig a ddaeth o’i blaen.[[cite:dz-rossett]] Ym Mancot ger Penarlâg, cafodd Heneb anheddiad â gweithdy lle bwrid tlysau mewn mowldiau plwm, rhai ohonynt yn llachar ag enamel, i’w gwerthu efallai i filwyr Caer dros yr afon.[[cite:dz-mancot]] Ac yn Llangynfelyn ger y Borth cyhoeddwyd yn drysor ddau fochyn plwm Rhufeinig, wedi’u stampio ag enw’r ymerawdwr Domitian yn 87 OC: y cyntaf o orllewin Cymru.[[cite:dz-pigs]]",
    "Gyda’i gilydd dangosant Frythoniaid Cymru fel yr oeddent: ffermwyr a gododd dai cain, crefftwyr a wnâi bethau hardd, a masnachwyr a werthai i’r Rhufeiniaid yn ogystal ag ymladd â hwy, ar dir a ddaliasai eu teuluoedd ers Oes yr Haearn.",
    "-> town-margam.html | Margam: y fila Rufeinig yn y parc",
    "-> story-rossett-roman-villa.html | Fila’r Orsedd a phlwm yr ymerawdwr",
    "-> story-mancot-roman-settlement.html | Mancot, pentref y gwneuthurwyr tlysau",
    "-> story-ceredigion-lead-ingots.html | Plwm yr ymerawdwr yng Ngheredigion",
]


def _split(par, marker):
    i = par.find(marker)
    if i < 0:
        raise SystemExit(f"src/roman_wales.py: cannot find '{marker}' to split the Silures paragraph")
    return par[:i], par[i + 1:]


def build():
    en, cy = _AG.ROMAN_EN, _AG.ROMAN_CY
    sil_en, ordo_en = _split(en[1], " In the north the Ordovices")
    sil_cy, ordo_cy = _split(cy[1], " Yn y gogledd cadwodd")
    E = (INTRO_EN + PEOPLES_EN + CARADOG_EN
         + [en[0], sil_en, SILURES_MORE_EN] + MON_EN + [ORDOVICES_HEAD[0], ordo_en] + ORDOVICES_AFTER_EN
         + [en[2], en[3]] + CAERLEON_PICS + ROADS_EN
         + [en[4], en[5]] + CAERWENT_PICS + MORIDUNUM_EN + GOLD_EN + FINDS_EN
         + [en[6], en[7]] + SEA_EN + FAITH_EN + WORDS_EN + MACSEN_EN + END_EN)
    C = (INTRO_CY + PEOPLES_CY + CARADOG_CY
         + [cy[0], sil_cy, SILURES_MORE_CY] + MON_CY + [ORDOVICES_HEAD[1], ordo_cy] + ORDOVICES_AFTER_CY
         + [cy[2], cy[3]] + CAERLEON_PICS_CY + ROADS_CY
         + [cy[4], cy[5]] + CAERWENT_PICS + MORIDUNUM_CY + GOLD_CY + FINDS_CY
         + [cy[6], cy[7]] + SEA_CY + FAITH_CY + WORDS_CY + MACSEN_CY + END_CY)
    if len(E) != len(C):
        raise SystemExit(f"src/roman_wales.py: {len(E)} English lines and {len(C)} Welsh")
    def kind(x):
        return next((m for m in ("## ", "!! ", "-> ", "|| ", "> ") if x.startswith(m)), "")
    for a, b in zip(E, C):
        if kind(a) != kind(b) or (kind(a) == "!! " and a != b):
            raise SystemExit(f"src/roman_wales.py: English and Welsh out of step at {a[:40]!r} / {b[:40]!r}")
    return E, C


_A9.ROMAN["storyEn"], _A9.ROMAN["storyCy"] = build()
_A9.ROMAN["figs"] = FIGS
_A9.ROMAN["blurbEn"] = "Caradog, the Silures and Môn against the legions, then three and a half centuries of forts, roads, gold and towns, and the Britons who outlasted Rome."
_A9.ROMAN["blurbCy"] = "Caradog, y Silwriaid a Môn yn erbyn y llengoedd, yna tair canrif a hanner o gaerau, ffyrdd, aur a threfi, a’r Brythoniaid a barhaodd yn hwy na Rhufain."
_A9.ROMAN["about"] = ["Roman Britain", "Roman Wales", "Caerleon", "Caerwent", "Caratacus", "Magnus Maximus", "Silures", "Ordovices", "Dolaucothi", "Segontium"]
