# Major figures with Welsh links who had no page yet (Ifan, 18 November 2026: "We really need to mention people like
# Constantine the Great on the site. Make sure these people are mentioned."). Constantine, Helena and the Croes Naid
# are written by their own thread; this file adds the others found missing in the audit of the People section.
# Same P(...) format as src/people2a.py; people2.py adds them to the site. Their fuller pages, with sources beside the
# claims, are in src/person_long_figures.py, and the sources themselves in src/proper_mf.py.
from people2a import P

PEOPLE = [
 P("camber", "ancient", "c. 1100 BC", "Camber", "Camber", "Son of Brutus; Cambria takes its name from him", "Mab Brutus; o’i enw ef y daw Cambria", "", "rulers",
   "The third son of Brutus. When the island was shared between the brothers, Camber took the land beyond the Severn, and Geoffrey of Monmouth tells that it was called Cambria after him.",
   "Trydydd mab Brutus. Pan rannwyd yr ynys rhwng y brodyr, cymerodd Camber y wlad y tu hwnt i Hafren, ac adrodda Sieffre o Fynwy iddi gael ei galw’n Cambria ar ei ôl.",
   ["Camber was the third son of Brutus and Ignoge. When Brutus died, his sons shared the island: Locrinus took Lloegr, Albanactus took Alban, and Camber took the land beyond the river Severn, which Geoffrey of Monmouth says was called Cambria after him."],
   ["Camber oedd trydydd mab Brutus ac Ignoge. Pan fu farw Brutus, rhannodd ei feibion yr ynys: cymerodd Locrinus Loegr, Albanactus yr Alban, a Chamber y wlad y tu hwnt i afon Hafren, a elwid yn Cambria ar ei ôl, medd Sieffre o Fynwy."]),
 P("dyfnwal-moelmud", "ancient", "c. 440 BC", "Dyfnwal Moelmud", "Dyfnwal Moelmud", "The first lawgiver of the Britons", "Deddfwr cyntaf y Brythoniaid", "", "rulers",
   "The king who, Welsh tradition holds, first made good laws for the island of Britain and measured its length and breadth. The Welsh lawbooks say his laws stood until the time of Hywel Dda.",
   "Y brenin a wnaeth, yn ôl traddodiad Cymru, gyfreithiau da gyntaf i ynys Prydain ac a fesurodd ei hyd a’i lled. Dywed llyfrau cyfraith Cymru i’w gyfreithiau sefyll hyd amser Hywel Dda.",
   ["Dyfnwal Moelmud brought the whole island of Britain under one crown and gave the Britons their first laws, the Molmutine laws. The Welsh lawbooks remember him as the king whose laws stood until Hywel Dda, and whose measurements of the island Hywel kept."],
   ["Dygodd Dyfnwal Moelmud ynys Prydain gyfan dan un goron a rhoi i’r Brythoniaid eu cyfreithiau cyntaf, cyfreithiau Moelmud. Mae llyfrau cyfraith Cymru yn ei gofio fel y brenin y safodd ei gyfreithiau hyd Hywel Dda, ac y cadwodd Hywel ei fesurau o’r ynys."]),
 P("gwrtheyrn", "saints", "fl. c. 425", "Gwrtheyrn", "Gwrtheyrn", "The supreme king, forefather of the kings of Powys", "Y goruchaf frenin, cyndad brenhinoedd Powys", "", "rulers",
   "King of the Britons in the years after Rome, known in English as Vortigern. The Pillar of Eliseg names him as forefather of the kings of Powys, and Nant Gwrtheyrn and Gwrtheyrnion still carry his name.",
   "Brenin y Brythoniaid yn y blynyddoedd wedi Rhufain, a adwaenir yn Saesneg fel Vortigern. Mae Colofn Eliseg yn ei enwi’n gyndad brenhinoedd Powys, ac mae Nant Gwrtheyrn a Gwrtheyrnion yn dwyn ei enw o hyd.",
   ["Gwrtheyrn, Vortigern in English, ruled the Britons in the years after the Roman legions left. His name means the supreme king. The Pillar of Eliseg, near Llangollen, names him as forefather of the kings of Powys and husband of a daughter of Macsen Wledig, and the Historia Brittonum tells how the red dragon and the white were found under his fortress at Dinas Emrys."],
   ["Gwrtheyrn, Vortigern yn Saesneg, oedd yn rheoli’r Brythoniaid yn y blynyddoedd wedi i’r llengoedd Rhufeinig adael. Ystyr ei enw yw’r goruchaf frenin. Mae Colofn Eliseg, ger Llangollen, yn ei enwi’n gyndad brenhinoedd Powys ac yn ŵr i ferch Macsen Wledig, ac mae’r Historia Brittonum yn adrodd sut y cafwyd y ddraig goch a’r wen dan ei gaer yn Ninas Emrys."]),
 P("gwerthefyr-fendigaid", "saints", "fl. c. 450", "Gwerthefyr Fendigaid", "Gwerthefyr Fendigaid", "Vortimer the Blessed, who drove the Saxons to their ships", "Gwerthefyr Fendigaid, a yrrodd y Saeson i’w llongau", "", "heroes",
   "The eldest son of Gwrtheyrn, known in English as Vortimer. He fought the Saxons four times and drove them to their ships, and the Triads tell that his bones were buried in the chief ports of the island to guard it.",
   "Mab hynaf Gwrtheyrn, a adwaenir yn Saesneg fel Vortimer. Ymladdodd â’r Saeson bedair gwaith a’u gyrru i’w llongau, ac adrodda’r Trioedd i’w esgyrn gael eu claddu ym mhrif borthladdoedd yr ynys i’w gwarchod.",
   ["Gwerthefyr, Vortimer in English, was the eldest son of Gwrtheyrn. The Historia Brittonum tells how he fought the Saxons of Hengist and Horsa four times and drove them to their ships, and asked as he died to be buried in the harbour where they had landed, so that they would never stay in the island."],
   ["Gwerthefyr, Vortimer yn Saesneg, oedd mab hynaf Gwrtheyrn. Mae’r Historia Brittonum yn adrodd sut yr ymladdodd â Saeson Hengist a Horsa bedair gwaith a’u gyrru i’w llongau, a gofyn wrth farw am gael ei gladdu yn yr harbwr lle glaniasant, fel na fyddent byth yn aros yn yr ynys."]),
 P("garmon", "saints", "died 448", "Saint Garmon", "Sant Garmon", "Germanus of Auxerre, the bishop of the Alleluia victory", "Garmon o Auxerre, esgob buddugoliaeth Alelwia", "", "faith",
   "Bishop of Auxerre in Gaul, who came to Britain in 429 and led the Britons to the Alleluia victory. Welsh tradition holds that he blessed Cadell Ddyrnllug, forefather of the kings of Powys, and many Llanarmon churches carry his name.",
   "Esgob Auxerre yng Ngâl, a ddaeth i Brydain yn 429 ac a arweiniodd y Brythoniaid i fuddugoliaeth Alelwia. Yn ôl traddodiad Cymru bendithiodd Gadell Ddyrnllug, cyndad brenhinoedd Powys, ac mae llawer o eglwysi Llanarmon yn dwyn ei enw.",
   ["Garmon, Germanus of Auxerre, came to Britain from Gaul in 429 to strengthen the church of the Britons. When raiders threatened, he led the Britons into ambush among the hills, and they won the day with a great shout of Alleluia. The Historia Brittonum tells how he blessed Cadell Ddyrnllug, from whom the kings of Powys came."],
   ["Daeth Garmon, Germanus o Auxerre, i Brydain o Âl yn 429 i gryfhau eglwys y Brythoniaid. Pan fygythiai ysbeilwyr, arweiniodd y Brythoniaid i gudd-ymosod o blith y bryniau, ac enillasant y dydd â bloedd fawr o Alelwia. Mae’r Historia Brittonum yn adrodd sut y bendithiodd Gadell Ddyrnllug, y daeth brenhinoedd Powys ohono."]),
 P("tudful", "saints", "fl. c. 480", "Saint Tudful", "Santes Tudful", "The daughter of Brychan who gave her name to Merthyr Tydfil", "Merch Brychan a roddodd ei henw i Ferthyr Tudful", "", "faith",
   "A daughter of King Brychan of Brycheiniog. Welsh tradition holds that she was martyred about 480 on a visit to her father, and the town of Merthyr Tudful grew up around her church.",
   "Merch i’r Brenin Brychan Brycheiniog. Yn ôl traddodiad Cymru fe’i merthyrwyd tua 480 ar ymweliad â’i thad, a thyfodd tref Merthyr Tudful o gwmpas ei heglwys.",
   ["Tudful was one of the daughters of Brychan, the king of Brycheiniog remembered as a father of saints. Welsh tradition holds that she was martyred about 480, and her church gave its name to Merthyr Tudful, the great iron town of Wales."],
   ["Roedd Tudful yn un o ferched Brychan, brenin Brycheiniog a gofir fel tad y saint. Yn ôl traddodiad Cymru fe’i merthyrwyd tua 480, a rhoddodd ei heglwys ei henw i Ferthyr Tudful, tref haearn fawr Cymru."]),
 P("tysilio", "saints", "died c. 640", "Saint Tysilio", "Sant Tysilio", "The prince of Powys who chose the church over the crown", "Tywysog Powys a ddewisodd yr eglwys yn hytrach na’r goron", "", "faith",
   "Son of Brochwel Ysgithrog, king of Powys. He became abbot of Meifod, the mother church of Powys, refused the crown when it was offered to him, and is honoured in Brittany as Saint Suliau.",
   "Mab Brochwel Ysgithrog, brenin Powys. Daeth yn abad Meifod, mam-eglwys Powys, gwrthododd y goron pan gynigiwyd hi iddo, ac fe’i hanrhydeddir yn Llydaw fel Sant Suliau.",
   ["Tysilio was a son of Brochwel Ysgithrog, king of Powys. He left the court for the monastery of Meifod, kept a cell on an island in the Menai Strait, and became abbot of Meifod. Offered the crown of Powys, he chose the church instead, and crossed to Brittany, where he founded Saint-Suliac."],
   ["Roedd Tysilio yn fab i Frochwel Ysgithrog, brenin Powys. Gadawodd y llys am fynachlog Meifod, cadwodd gell ar ynys yn afon Menai, a daeth yn abad Meifod. Pan gynigiwyd coron Powys iddo, dewisodd yr eglwys, a chroesodd i Lydaw, lle sefydlodd Saint-Suliac."]),
 P("edmund-tudor", "medieval", "c. 1430–1456", "Edmund Tudor", "Edmwnd Tudur", "Father of Henry VII", "Tad Harri VII", "", "rulers",
   "Eldest son of Owain Tudur and Catherine of Valois, earl of Richmond and father of Henry VII. He came to West Wales in 1456 to win the country for his house, died at Carmarthen, and lies in St Davids Cathedral.",
   "Mab hynaf Owain Tudur a Chatrin o Valois, iarll Richmond a thad Harri VII. Daeth i Orllewin Cymru yn 1456 i ennill y wlad i’w deulu, bu farw yng Nghaerfyrddin, ac mae’n gorwedd yn Eglwys Gadeiriol Tyddewi.",
   ["Edmund Tudor was the eldest son of Owain Tudur of Penmynydd and Catherine of Valois, widow of Henry V. Made earl of Richmond by his half-brother Henry VI, he married Margaret Beaufort in 1455 and came to West Wales in 1456. He died at Carmarthen that November, and his son Henry, the future Henry VII, was born after his death."],
   ["Edmwnd Tudur oedd mab hynaf Owain Tudur o Benmynydd a Chatrin o Valois, gweddw Harri V. Fe’i gwnaed yn iarll Richmond gan ei hanner brawd Harri VI, priododd Margaret Beaufort yn 1455 a daeth i Orllewin Cymru yn 1456. Bu farw yng Nghaerfyrddin y mis Tachwedd hwnnw, a ganed ei fab Harri, Harri VII wedyn, ar ôl ei farw."]),
 P("keir-hardie", "industrial", "1856–1915", "Keir Hardie", "Keir Hardie", "Founder of the Labour Party and member for Merthyr", "Sylfaenydd y Blaid Lafur ac aelod dros Ferthyr", "", "politics",
   "The miner from Lanarkshire who founded the Labour Party and in 1900 became the first Labour member of parliament from Wales, for Merthyr Tydfil, which he served until his death in 1915.",
   "Y glöwr o Swydd Lanark a sefydlodd y Blaid Lafur ac a ddaeth yn 1900 yn aelod seneddol Llafur cyntaf Cymru, dros Ferthyr Tudful, a’i gwasanaethu hyd ei farw yn 1915.",
   ["Keir Hardie went down the pit at ten, taught himself to read and write, and organised the miners of Scotland. In 1900 he helped found the Labour Party, and that year Merthyr Tydfil and Aberdare elected him, the first Labour member of parliament from Wales. He sat for Merthyr until his death in 1915."],
   ["Aeth Keir Hardie i lawr y pwll yn ddeg oed, dysgodd ei hun i ddarllen ac ysgrifennu, a threfnodd lowyr yr Alban. Yn 1900 helpodd i sefydlu’r Blaid Lafur, a’r flwyddyn honno etholodd Merthyr Tudful ac Aberdâr ef, yr aelod seneddol Llafur cyntaf o Gymru. Bu’n aelod dros Ferthyr hyd ei farw yn 1915."]),
 P("llywelyn-sion", "tudor", "1540–c. 1615", "Llywelyn Siôn", "Llywelyn Siôn", "The great copyist of Glamorgan", "Copïwr mawr Morgannwg", "", "words",
   "Poet, farmer and crier of the court from Llangewydd near Laleston, and the greatest professional copyist of his age. Thirteen of his manuscripts survive, and Iolo Morganwg named him as the bard who set in order the lore of the bards of Glamorgan.",
   "Bardd, amaethwr a chrïwr llys o Langewydd ger Trelales, a chopïwr proffesiynol mwyaf ei oes. Erys tair ar ddeg o’i lawysgrifau, ac enwodd Iolo Morganwg ef fel y bardd a roddodd drefn ar ddysg beirdd Morgannwg.",
   ["Llywelyn Siôn was born in 1540 at Llangewydd, in the parish of Laleston near Bridgend. He was a poet and a farmer, for a time a crier in the courts, and by trade a copyist of manuscripts, the greatest of his age. Thanks to him much of the poetry of sixteenth-century Glamorgan survives."],
   ["Ganed Llywelyn Siôn yn 1540 yn Llangewydd, ym mhlwyf Trelales ger Pen-y-bont ar Ogwr. Roedd yn fardd ac yn amaethwr, am gyfnod yn grïwr mewn llys barn, ac wrth ei grefft yn gopïwr llawysgrifau, y mwyaf yn ei oes. Diolch iddo ef y goroesodd llawer o farddoniaeth Morgannwg yr unfed ganrif ar bymtheg."]),
]

# Person pages that point to one another (src/constantine.py SEE, shown by build.py under the dates)
SEE = {
    "gwrtheyrn": ["gwerthefyr-fendigaid", "emrys-wledig", "macsen-wledig", "garmon"],
    "gwerthefyr-fendigaid": ["gwrtheyrn", "garmon", "emrys-wledig"],
    "garmon": ["gwrtheyrn", "gwerthefyr-fendigaid", "illtud"],
    "tudful": ["brychan", "dwynwen", "gwladys"],
    "tysilio": ["brochwel-ysgithrog", "cynan-garwyn", "asa", "deiniol"],
    "camber": ["dyfnwal-moelmud", "geoffrey-of-monmouth", "owain-glyndwr"],
    "dyfnwal-moelmud": ["camber", "hywel-dda", "geoffrey-of-monmouth"],
    "edmund-tudor": ["owain-tudur", "jasper-tudor", "harri-tudur"],
    "keir-hardie": ["aneurin-bevan", "jim-griffiths"],
    # and back from the pages already on the site
    "brychan": ["tudful"], "brochwel-ysgithrog": ["tysilio"], "owain-tudur": ["edmund-tudor"], "jasper-tudor": ["edmund-tudor"],
    "harri-tudur": ["edmund-tudor"], "macsen-wledig": ["gwrtheyrn"], "emrys-wledig": ["gwrtheyrn"], "hywel-dda": ["dyfnwal-moelmud"],
    "illtud": ["garmon"],
    "llywelyn-sion": ["iolo-morganwg", "gruffydd-robert"],
    "iolo-morganwg": ["llywelyn-sion"], "gruffydd-robert": ["llywelyn-sion"],
}
import constantine as _CON  # noqa: E402
for _k, _v in SEE.items():
    _CON.SEE.setdefault(_k, [])
    _CON.SEE[_k] += [x for x in _v if x not in _CON.SEE[_k]]
_CON.SEE_STORY.setdefault("llywelyn-sion", "coelbren")  # his page points to the Coelbren long read
