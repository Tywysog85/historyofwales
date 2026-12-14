"""The Two King Arthurs: Arthur I and Arthur II, a ten-minute long read (story-two-king-arthurs.html,
/en/long-reads/two-king-arthurs, /cy/erthyglau/y-ddau-frenin-arthur). Asked for by Ifan, 29 November 2026: "there were
possibly 2 king arthurs. it would make sense because of how long arthur is meant to have lived in lives of the saints
... and then a page on the two king arthurs". Arthur I is told in full in src/andragathius.py; Arthur II, Athrwys son
of Meurig, in src/arthur.py (person-arthur.html), and the authors in src/wilson_blackett.py: this page sets them side by
side and does not repeat them.

Read for this page on 30 November 2026: W. J. Rees, Lives of the Cambro-British Saints (1853), the Lives of Cadog,
Illtud, Carannog and Padarn in Rees's English; Caradog of Llancarfan's Life of Gildas (the Library copy, J. A. Giles
1847); Annales Cambriae, the Harleian text; Historia Brittonum ch. 50 (Giles); the Wilson and Blackett official website; with the
sources of src/andragathius.py for Arthur I.
House rules (EDITORIAL.md): Arthur is a king, never myth or legend; nothing negative about the people of Welsh history
(Arthur's quarrels with the saints are told as the saints' Lives tell them, ending in peace); no Wikipedia; the two
languages pair up line by line; "!! key" is a picture.
"""
from refs import P as _O, B as _B, W as _W

_IA = "https://archive.org/details/"
_REES = _IA + "livesofthecambro00reesuoft"
_HW = "https://historyofwales.cymru/en/library/"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_REES_BY = ("W. J. Rees, Llandovery, 1853, in Rees’s English", "W. J. Rees, Llanymddyfri, 1853, yn Saesneg Rees")

CITES = dict([
    _src("ta-cadog", "Life of Cadog", "Buchedd Cadog", "Lives of the Cambro-British Saints: the Life of Saint Cadoc", *_REES_BY,
         "Arthur, ‘with his two knights, namely, Kai and Bedwir’, helps Gwynllyw bring home Gwladys daughter of Brychan, and Cadog is their son; ‘Ligessawc the son of Eliman, who had also the surname of Lawhir … slew three soldiers of Arthur, the most illustrious king of Britain’ and takes refuge with Cadog for seven years; judges settle the price in cattle and Arthur accepts; the refuge is called ‘the refuge which Arthur, the bravest of heroes’ ratified; Cadog confirms ‘the refuge, which pious Maelgon and Arthur had granted and ratified to him’.",
         "Mae Arthur, gyda’i ddau farchog Cai a Bedwyr, yn helpu Gwynllyw i ddod â Gwladys ferch Brychan adref, a Chadog yw eu mab; lladdodd Ligessog Lawhir fab Eliman dri o filwyr Arthur, ‘brenin enwocaf Prydain’, a llochesu gyda Chadog am saith mlynedd; mae barnwyr yn gosod y pris mewn gwartheg ac Arthur yn ei dderbyn; gelwir y nawdd ‘y nawdd a gadarnhaodd Arthur, dewraf yr arwyr’; mae Cadog yn cadarnhau’r nawdd ‘a roddodd ac a gadarnhaodd Maelgwn ac Arthur dduwiol iddo’.",
         _REES),
    _src("ta-illtud", "Life of Illtud", "Buchedd Illtud", "Lives of the Cambro-British Saints: the Life of Saint Illtyd", *_REES_BY,
         "‘Of his visit at the court of king Arthur and Paulinus’: the soldier Illtud, ‘hearing of the magnificence of his cousin, king Arthur, and being desirous to visit the court of so great a conqueror, left what we call the Farther Britain’ (Llydaw), was ‘honourably and munificently received’, and then served Paulinus king of Glamorgan; later Saint Cadog persuades him to renounce the world.",
         "‘Am ei ymweliad â llys y brenin Arthur a Phawl’: clywodd y milwr Illtud am fawredd ei gefnder, y brenin Arthur, ac yn dymuno ymweld â llys gorchfygwr mor fawr gadawodd y Brydain Bellaf (Llydaw), a’i dderbyn yn anrhydeddus a hael; yna gwasanaethodd Bawl, brenin Morgannwg; wedyn mae Sant Cadog yn ei berswadio i ymwrthod â’r byd.",
         _REES),
    _src("ta-carannog", "Life of Carannog", "Buchedd Carannog", "Lives of the Cambro-British Saints: the Life of Saint Carantoc", *_REES_BY,
         "‘In those times, Cato and Arthur lived in that country, dwelling in Dindrarthou; and Arthur went’ in search of a great serpent; Carannog came and greeted him and Arthur received his blessing; the saint tamed the serpent, Arthur returned the altar the sea had carried away, and Carrum was given to the saint ‘at the desire of Arthur’.",
         "Yn yr amseroedd hynny roedd Cadwy ac Arthur yn byw yn y wlad honno, yn Nindraethwy; aeth Arthur i chwilio am sarff fawr; daeth Carannog a’i gyfarch a derbyniodd Arthur ei fendith; dofodd y sant y sarff, dychwelodd Arthur yr allor a gariwyd gan y môr, a rhoddwyd Carrum i’r sant ar ddymuniad Arthur.",
         _REES),
    _src("ta-padarn", "Life of Padarn", "Buchedd Padarn", "Lives of the Cambro-British Saints: the Life of Saint Paternus", *_REES_BY,
         "Arthur came to the cell of Saint Padarn and asked for the coat given to the saint at Jerusalem; the earth held him to the chin until he asked pardon; ‘in that place with bended knees, he begged the favour of the saint, and obtained it; and he accepted Padarn for his perpetual patron, and so departed’.",
         "Daeth Arthur i gell Sant Padarn a gofyn am y wisg a roddwyd i’r sant yn Jerwsalem; daliodd y ddaear ef hyd at ei ên nes iddo ofyn maddeuant; yno ar ei liniau gofynnodd ffafr y sant a’i chael, a derbyn Padarn yn noddwr iddo am byth, ac felly ymadael.",
         _REES),
    _src("ta-gildas", "Caradog, Life of Gildas", "Caradog, Buchedd Gildas", "The Life of Gildas by Caradog of Llancarfan",
         "Caradog of Llancarfan, in J. A. Giles (ed.), 1847; the Library copy on this site", "Caradog o Lancarfan, yn J. A. Giles (gol.), 1847; copi’r Llyfrgell ar y wefan hon",
         "Gildas, son of Caw of Prydyn, was a contemporary of Arthur, king of the whole of Greater Britain; his brother Hueil would not submit to Arthur and was slain; Gildas grieved, prayed for Arthur and forgave him, and Arthur did penance; later Melwas, king of the Summer Country, carried Gwenhwyfar to Glastonbury, Arthur besieged it with the armies of Cornwall and Devon, and Gildas and the abbot made peace and she was restored.",
         "Roedd Gildas fab Caw o Brydyn yn gyfoeswr ag Arthur, brenin holl Brydain Fawr; ni phlygai ei frawd Huail i Arthur a lladdwyd ef; galarodd Gildas, gweddïo dros Arthur a maddau iddo, a gwnaeth Arthur benyd; yn ddiweddarach cipiodd Melwas, brenin Gwlad yr Haf, Wenhwyfar i Ynys Wydrin, gwarchaeodd Arthur arni gyda byddinoedd Cernyw a Dyfnaint, a gwnaeth Gildas a’r abad heddwch a dychwelwyd hi.",
         _HW + "giles-documents-lives-of-gildas"),
    _src("ta-annals", "Annales Cambriae", "Annales Cambriae", "Annales Cambriae (The Annals of Wales), the Harleian text",
         "Harley MS 3859, Internet Medieval Sourcebook", "Llawysgrif Harley 3859, Internet Medieval Sourcebook",
         "Year 72 (516): ‘The Battle of Badon, in which Arthur carried the Cross of our Lord Jesus Christ for three days and three nights on his shoulders and the Britons were the victors’; year 93 (537): ‘The battle of Camlann, in which Arthur and Medraut fell’; year 103 (547): ‘A great death in which Maelgwn, king of Gwynedd, died’; year 127 (570): ‘Gildas died’.",
         "Blwyddyn 72 (516): Gwaith Baddon, lle y cariodd Arthur groes ein Harglwydd Iesu Grist am dri diwrnod a thair noson ar ei ysgwyddau, a’r Brythoniaid a orfu; blwyddyn 93 (537): Gwaith Camlan, lle y syrthiodd Arthur a Medrawd; blwyddyn 103 (547): marwolaeth fawr y bu farw Maelgwn brenin Gwynedd ynddi; blwyddyn 127 (570): bu farw Gildas.",
         "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"),
    _src("ta-hb56", "Historia Brittonum 50", "Historia Brittonum 50", "History of the Britons (Historia Brittonum), chapter 50 in Giles’s numbering",
         "Nennius, translated by J. A. Giles, 1848", "Nennius, cyfieithiad J. A. Giles, 1848",
         "After the death of Hengist, Octha came down to Kent; ‘then it was, that the magnanimous Arthur, with all the kings and military force of Britain, fought against the Saxons’; the twelve battles, the last on Mount Badon.",
         "Wedi marw Hengist daeth Octa i lawr i Gaint; ‘yna yr ymladdodd Arthur fawrfrydig, gyda holl frenhinoedd a llu milwrol Prydain, yn erbyn y Sacsoniaid’; y deuddeg brwydr, a’r olaf ar Fynydd Baddon.",
         "https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"),
])

_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_BY2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/")
_SA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/")

FIGS = {
    "llandaf": ("Book of Llandaff page.jpg", "Unknown medieval scribe", *_PD,
                "A page of the Book of Llandaf, the twelfth-century book of the church of Teilo, whose charters name Athrwys son of Meurig, Arthur II",
                "Tudalen o Lyfr Llandaf, llyfr eglwys Teilo o’r ddeuddegfed ganrif, y mae ei siarteri’n enwi Athrwys fab Meurig, Arthur II", 2058, 3118),
    "solidus": ("Gold Solidus of Magnus Maximus.jpg", "American Numismatic Society", *_CC0,
                "A gold solidus of Magnus Maximus, Macsen Wledig, father of Arthur I in the reading of Wilson and Blackett",
                "Solidus aur Magnus Maximus, Macsen Wledig, tad Arthur I yn narlleniad Wilson a Blackett", 2681, 2574),
    "llancarfan": ("Llancarfan, St Cadoc (35873785235).jpg", "The National Churches Trust", *_BY2,
                   "St Cadoc’s Church, Llancarfan, on the site of the monastery where the Life of Cadog, with its Arthur, was written",
                   "Eglwys Cadog, Llancarfan, ar safle’r fynachlog lle’r ysgrifennwyd Buchedd Cadog a’i Harthur", 2048, 1360),
    "llanilltud": ("Llantwit Major - St Illtud's Church - geograph.org.uk - 6660878.jpg", "Colin Smith", *_SA2,
                   "St Illtud’s Church, Llantwit Major: the Life of Illtud makes the saint a cousin of King Arthur",
                   "Eglwys Sant Illtud, Llanilltud Fawr: mae Buchedd Illtud yn gwneud y sant yn gefnder i’r Brenin Arthur", 1400, 1050),
    "cathedral": ("Llandaff Cathedral (8061939916).jpg", "Peter Broster", *_BY2,
                  "Llandaff Cathedral, Cardiff, where the Book of Llandaf was written in the 1120s",
                  "Eglwys Gadeiriol Llandaf, Caerdydd, lle’r ysgrifennwyd Llyfr Llandaf yn y 1120au", 1600, 1067),
}

TOP = FIGS["llandaf"][0]

P_EN = [
    "Anyone who reads the old Welsh books from beginning to end meets a puzzle. King Arthur is everywhere in them, and he lives an astonishingly long time. He leads the host of Britain into Gaul against the Romans. He is already a great king when the parents of Saint Cadog marry, and he is still ruling, beside Maelgwn of Gwynedd, when Cadog is an abbot with a monastery of his own. He is the cousin of Illtud, who taught the saints of the sixth century, and he is the king with whom Gildas makes peace in Gildas’s later years. Set all of that in one life, and the life will not hold it.",
    "There is a simple answer, and the oldest records point to it. There were two kings called Arthur. The first was the son of Macsen Wledig who rode at his father’s side in the 380s, the man the Romans called Andragathius. The second was Athrwys son of Meurig, king of Gwent and Glamorgan in the sixth century, the Arthur of the saints and of Badon. This page sets the two side by side, and shows how the long life of Arthur falls into two ordinary lives as soon as we let them part.",
    "|| Arthur I | Son of Macsen Wledig; Anthun or Dunod in the Welsh genealogies; Andragathius to the Romans; flourished AD 383 to 388",
    "|| Arthur II | Athrwys son of Meurig son of Tewdrig, king of Gwent and Glywysing; the Arthur of the saints’ Lives, Badon and Camlann",
    "|| The idea | Set out by Alan Wilson and Baram Blackett in Artorius Rex Discovered (1986) and later books",
    "|| Why it matters | It explains why Arthur’s life seems to run across two centuries",
    "|| Where to read more | Andragathius: Arthur I; King Arthur (Athrwys ap Meurig); Alan Wilson and Baram Blackett",
    "## The Puzzle of the Long Life",
    "The Lives of the Welsh saints were written down in the eleventh and twelfth centuries, at Llancarfan, Llandaf and the other old churches of the south, from the traditions those churches had kept since the saints’ own day. W. J. Rees printed them in Latin with English translations in 1853, in his Lives of the Cambro-British Saints, and they bring Arthur to the door of saint after saint.[[cite:ta-cadog]] Read them one after another, in the order of the saints’ own lives, and the puzzle appears.",
    "!! llancarfan",
    "In the Life of Cadog, Arthur is a grown king before Cadog is born. Gwynllyw, king of Gwynllŵg, is carrying home his bride Gwladys, daughter of Brychan of Brycheiniog, with her father’s men in pursuit, when he meets Arthur on a hill with his two knights, Cai and Bedwyr. Arthur and his companions ride to the young couple’s help and drive the pursuers back, and the child of that marriage is Cadog himself.[[cite:ta-cadog]]",
    "In the same Life, many years later, Cadog is the head of his own monastery at Llancarfan, a teacher and a judge of kings. A great soldier, Ligessog Lawhir, Long Hand, kills three of Arthur’s men and takes refuge with Cadog, and Arthur, ‘the most illustrious king of Britain’, comes to the banks of the Usk to have justice. Judges settle the price in cattle, and Arthur accepts it. The Life ends the story by calling the refuge of Llancarfan the one that ‘pious Maelgon and Arthur had granted and ratified’.[[cite:ta-cadog]] Maelgwn Gwynedd died, the Welsh Annals say, in 547.[[cite:ta-annals]]",
    "> Therefore the blessed Cadoc came … and he received from him a confession of his crimes, and a confirmation of the refuge, which pious Maelgon and Arthur had granted and ratified to him. | Life of Saint Cadoc, in W. J. Rees, Lives of the Cambro-British Saints, 1853",
    "So in one book Arthur is a king in his prime before the saint is born, and a king still, beside Maelgwn, when the saint is an old man. That alone stretches a reign over much of a lifetime. And the other Lives stretch it further.",
    "## Illtud, Padarn, Carannog and Gildas",
    "!! llanilltud",
    "The Life of Illtud says that Illtud was Arthur’s cousin. As a young soldier, ‘hearing of the magnificence of his cousin, king Arthur, and being desirous to visit the court of so great a conqueror’, he sailed from Llydaw, the ‘Farther Britain’ across the sea, and was ‘honourably and munificently received’ at Arthur’s court, before he went to serve Paulinus, king of Glamorgan.[[cite:ta-illtud]] Illtud then became the great teacher of the age, and at his school at Llanilltud Fawr studied Samson, Paul Aurelian and, in Welsh tradition, Gildas and Dewi. Arthur was already ‘so great a conqueror’ when the teacher of the sixth-century saints was a young man.",
    "In the Life of Carannog, ‘Cato and Arthur lived in that country, dwelling in Dindrarthou’, and Arthur goes in search of a great serpent that the saint tames; Arthur returns the saint’s altar, which the sea had carried away, and land is given to the church ‘at the desire of Arthur’.[[cite:ta-carannog]] In the Life of Padarn, Arthur comes to the saint’s cell at Llanbadarn and asks for the coat that Padarn was given at Jerusalem; when the earth holds him fast he kneels, asks the saint’s favour and receives it, ‘and he accepted Padarn for his perpetual patron, and so departed’.[[cite:ta-padarn]]",
    "In the Life of Gildas written by Caradog of Llancarfan, Gildas is the contemporary of Arthur, king of the whole of Greater Britain. Arthur fights Gildas’s brother Hueil, and Gildas, grieving, prays for Arthur and forgives him. Later, when Melwas, king of the Summer Country, carries Gwenhwyfar away to Glastonbury, Arthur besieges the place with the armies of Cornwall and Devon, and it is Gildas, with the abbot, who makes the peace in which the queen is restored.[[cite:ta-gildas]] The Welsh Annals record the death of Gildas in 570.[[cite:ta-annals]]",
    "## A Life Too Long for One Man",
    "Now add the chronicles. The Historia Brittonum, written in 829, sets Arthur’s twelve battles in the years after the death of Hengist, when ‘the magnanimous Arthur, with all the kings and military force of Britain, fought against the Saxons’.[[cite:ta-hb56]] The Welsh Annals put his victory at Badon in 516 and the battle of Camlann, ‘in which Arthur and Medraut fell’, in 537.[[cite:ta-annals]] And Geoffrey of Monmouth, gathering the old books of Britain in the 1130s, gives Arthur a great war with Rome itself, in which he crosses to Gaul with the host of Britain, defeats the Roman armies and marches towards the Alps.",
    "Put every one of these in a single life, and Arthur becomes a commander in Gaul against Rome, a king in his prime at the wedding of Cadog’s parents, a king still in the days of Maelgwn and Gildas, and a warrior who falls at Camlann. Alan Wilson and Baram Blackett put it bluntly: the mistake of the later writers was to ‘weld these two powerful kings into one 250 years old impossible King Arthur’, who fought the Romans and killed their emperor Gratian in 383 and then fought the Angles and Saxons in the middle of the sixth century.[[cite:an-wb]]",
    "> There was not one mighty King Arthur of Britain, but two very powerful, and remarkably successful Kings both known as Arthur. | Alan Wilson and Baram Blackett, King Arthur’s Official Website",
    "## Arthur I: The Son of Macsen",
    "!! solidus",
    "The first Arthur belongs to the last age of Roman Britain. In 383 the army of Britain made its general, Magnus Maximus, emperor, and he crossed into Gaul with the fighting men of the island. The Roman historians Zosimus, Socrates and Sozomen tell how the commander of his horse, Andragathius, rode after the fleeing emperor Gratian and killed him at Lyon, and Orosius says that in 387 and 388 Andragathius commanded the whole of Macsen’s war.[[cite:an-zosimus,an-socrates,an-orosius]]",
    "The Welsh genealogies remember a son of Macsen in that very place. Harley MS 3859, the oldest book of Welsh genealogies, ends one royal line ‘map Anthun map Maxim guletic qui occidit Gratianum regem Romanorum’: son of Anthun, son of Maxim Guletic, who killed Gratian, king of the Romans. Jesus College MS 20 writes the same son as Dunawd, Dunod.[[cite:an-harleian,an-jesus20]] Wilson and Blackett saw in him Arthur I, son of Macsen and Ceindrech daughter of Rheiden, born in about 344, who ‘conquered all of Western Europe between AD 383-388’ and was known to the Latin writers as Andragathius.[[cite:an-wb]] His full story is told on this site in Andragathius: Arthur I, the General of Macsen Wledig.",
    "-> story-andragathius.html | Andragathius: Arthur I, the General of Macsen Wledig",
    "It is Arthur I who explains the strangest part of the later story, Arthur’s war with Rome. When Geoffrey’s Arthur leads the host of Britain over the sea, beats the Roman armies in Gaul and marches on the Alps, he is doing what the army of Macsen and Andragathius did in 383 and 387. That war was real, it was won by Britons, and it ended with an emperor of Rome dead at the hand of a British commander. No wonder the Welsh never forgot it.",
    "## Arthur II: Athrwys Son of Meurig",
    "!! llandaf",
    "The second Arthur belongs to the age of the saints. He was Athrwys son of Meurig son of Tewdrig, of the royal house of Gwent and Glywysing, the kingdoms that later became Glamorgan and Monmouthshire. His grandfather Tewdrig was the king who left his hermitage at Tintern to drive the Saxons back across the Wye and died a martyr at Mathern; his father Meurig and his mother Onbrawst, daughter of Gwrgan Fawr of Ergyng, gave him a kingdom from the Wye to the Tawe. In the charters of the Book of Llandaf he stands beside his father as a witness to gifts of land to the church, and his son Morgan Mwynfawr gave his name, Welsh tradition holds, to Morgannwg.",
    "This is the Arthur of the Lives. His country is the country of the saints who knew him: Cadog’s Llancarfan, Illtud’s Llanilltud Fawr, Gwynllyw’s Newport, the shores of the Severn where Carannog landed. His court at Caerleon on the Usk lay in the heart of Meurig’s kingdom. Wilson and Blackett made him ‘the direct sixth generation descendant’ of Arthur I, ‘son of King Meurig (Maurice) and Queen Onbrawst, born c AD 503 and died AD 579’, the king who fought the Angles and Saxons.[[cite:an-wb]] His whole story is told on this site on the page King Arthur.",
    "-> story-arthur-ii.html | Arthur II: Athrwys Son of Meurig, King of Gwent and Glamorgan",
    "## How the Two Lives Became One",
    "!! cathedral",
    "Why would two kings be remembered as one? The answer lies in how the old stories were kept. For centuries the deeds of the kings were carried by the poets and the genealogists, by word of mouth and in short notes, and a name was a strong thread to hang a story on. A son of Macsen who won the empire for his father and a king of Gwent who fought the Saxons both carried the name of the greatest war leader of the Britons, and both stood at the head of royal lines that the later kings were proud to claim.",
    "When the clergy of Llancarfan and Llandaf wrote down the Lives of their saints, they wrote of the Arthur they knew, the king of their own country. When Geoffrey of Monmouth gathered the histories of Britain, he found an Arthur who fought Rome and an Arthur who fought the Saxons, and he made one great reign of them. Once that book had spread across Europe, the single Arthur was fixed, and the two kings who stood behind him were forgotten by all but the genealogists.",
    "There is a pattern here that the Welsh records show more than once. The same house remembered its founders and its heroes together: Macsen and his sons stand at the root of the lines of Dyfed and of Rhodri Mawr, and in Jesus College 20 the line of Saint Cadog himself runs back to Owain son of Macsen.[[cite:an-jesus20]] To a family that counted Macsen as its father and Athrwys as its king, an earlier Arthur and a later Arthur were not two puzzles but two glories of one house.",
    "## What the Two Arthurs Explain",
    "Once the two lives are allowed to part, the puzzles of the old books fall away. The war in Gaul and the death of a Roman emperor belong to Arthur I in the 380s. The wedding of Gwynllyw and Gwladys, the court that Illtud came to as a young soldier, the refuge of Llancarfan granted with Maelgwn, the peace made by Gildas, Badon and Camlann belong to Arthur II and the saints of the sixth century. Neither king has to live two hundred years.",
    "The two Arthurs explain, too, why Arthur is claimed by so many places. Brittany, founded in Welsh tradition by the soldiers who went with Macsen, remembers an Arthur, and Illtud came to Arthur’s court from there. The Isle of Man and the North, where the line of Anthun ruled, kept the memory of Macsen’s son. Gwent and Glamorgan kept the memory of Athrwys, and the saints of the south-east wrote him into their books. Each place remembered its own Arthur truly.",
    "## Reading the Case for Yourself",
    "The best way to weigh the two Arthurs is to read the records yourself, and most of them can be read free online. Rees’s Lives of the Cambro-British Saints gives the Lives of Cadog, Illtud, Carannog and Padarn in Latin and English; the Library on this site holds Caradog’s Life of Gildas, the Historia Brittonum and the Welsh Annals; Phillimore’s editions of the Harleian and Jesus College genealogies print the lines of Macsen’s sons exactly as the scribes wrote them; and Zosimus, Socrates, Sozomen and Orosius tell the story of Andragathius.",
    "Two modern writers have carried the two kings to readers far beyond Wales. Alan Wilson and Baram Blackett set out both Arthurs in Artorius Rex Discovered (1986) and the books that followed. The historian Caleb Howells came by his own road to Andragathius in King Arthur: The Man Who Conquered Europe (2019), and in 2025 he weighed Athrwys son of Meurig and found that he lived in the age of Arthur and ruled the very land of Arthur’s court.",
    "-> person-caleb-howells.html | Caleb Howells, the historian of Arthur and Brutus",
    "For the people behind the idea, the long read on Alan Wilson and Baram Blackett tells how two researchers from Wales and Kent spent a lifetime reading the old manuscripts, and how they came to see two kings where everyone else saw one. Their books, from Artorius Rex Discovered in 1986 onwards, set out the case at length.",
    "The two Arthurs are the best answer to the oldest question in British history. They let every record say what it says: the Romans about Andragathius, the genealogists about the sons of Macsen, the saints about the king of Gwent, and the chroniclers about Badon and Camlann. Two kings, two centuries, one name, and a nation that never forgot either of them. Other historians may see it differently.",
]

P_CY = [
    "Mae unrhyw un sy’n darllen yr hen lyfrau Cymraeg o’r dechrau i’r diwedd yn cyfarfod â dirgelwch. Mae’r Brenin Arthur ym mhobman ynddynt, ac mae’n byw am amser rhyfeddol o hir. Mae’n arwain llu Prydain i Âl yn erbyn y Rhufeiniaid. Mae eisoes yn frenin mawr pan briodir rhieni Sant Cadog, ac mae’n dal i deyrnasu, wrth ymyl Maelgwn Gwynedd, pan yw Cadog yn abad â mynachlog ei hun. Mae’n gefnder i Illtud, a ddysgodd saint y chweched ganrif, ac ef yw’r brenin y mae Gildas yn gwneud heddwch ag ef ym mlynyddoedd diweddarach Gildas. Rhowch hynny i gyd mewn un bywyd, ac ni ddeil y bywyd mohono.",
    "Mae ateb syml, ac mae’r cofnodion hynaf yn pwyntio ato. Roedd dau frenin o’r enw Arthur. Y cyntaf oedd mab Macsen Wledig a farchogai wrth ochr ei dad yn y 380au, y gŵr a alwai’r Rhufeiniaid yn Andragathius. Yr ail oedd Athrwys fab Meurig, brenin Gwent a Morgannwg yn y chweched ganrif, Arthur y saint a Baddon. Mae’r dudalen hon yn gosod y ddau ochr yn ochr, ac yn dangos sut y mae bywyd hir Arthur yn syrthio’n ddau fywyd cyffredin cyn gynted ag y gadawn iddynt wahanu.",
    "|| Arthur I | Mab Macsen Wledig; Anthun neu Dunod yn yr achau Cymreig; Andragathius i’r Rhufeiniaid; yn ei anterth 383 i 388 OC",
    "|| Arthur II | Athrwys fab Meurig fab Tewdrig, brenin Gwent a Glywysing; Arthur bucheddau’r saint, Baddon a Chamlan",
    "|| Y syniad | A osodwyd allan gan Alan Wilson a Baram Blackett yn Artorius Rex Discovered (1986) a llyfrau diweddarach",
    "|| Pam y mae’n bwysig | Mae’n egluro pam y mae bywyd Arthur fel petai’n rhedeg dros ddwy ganrif",
    "|| Ble i ddarllen rhagor | Andragathius: Arthur I; Y Brenin Arthur (Athrwys ap Meurig); Alan Wilson a Baram Blackett",
    "## Dirgelwch y Bywyd Hir",
    "Ysgrifennwyd bucheddau saint Cymru yn yr unfed a’r ddeuddegfed ganrif, yn Llancarfan, Llandaf a hen eglwysi eraill y de, o’r traddodiadau a gadwodd yr eglwysi hynny ers dyddiau’r saint eu hunain. Argraffodd W. J. Rees hwy yn Lladin gyda chyfieithiadau Saesneg yn 1853, yn ei Lives of the Cambro-British Saints, ac maent yn dod ag Arthur at ddrws sant ar ôl sant.[[cite:ta-cadog]] Darllenwch hwy y naill ar ôl y llall, yn nhrefn bywydau’r saint eu hunain, ac mae’r dirgelwch yn ymddangos.",
    "!! llancarfan",
    "Ym Muchedd Cadog, mae Arthur yn frenin yn ei oed llawn cyn geni Cadog. Mae Gwynllyw, brenin Gwynllŵg, yn cludo ei briodferch Gwladys, merch Brychan Brycheiniog, adref, a gwŷr ei thad ar eu holau, pan gyfarfydd ag Arthur ar fryn gyda’i ddau farchog, Cai a Bedwyr. Mae Arthur a’i gymdeithion yn marchogaeth i helpu’r pâr ifanc ac yn gyrru’r erlidwyr yn ôl, a phlentyn y briodas honno yw Cadog ei hun.[[cite:ta-cadog]]",
    "Yn yr un fuchedd, flynyddoedd lawer yn ddiweddarach, mae Cadog yn bennaeth ei fynachlog ei hun yn Llancarfan, yn athro ac yn farnwr brenhinoedd. Mae milwr mawr, Ligessog Lawhir, yn lladd tri o wŷr Arthur ac yn llochesu gyda Chadog, ac mae Arthur, ‘brenin enwocaf Prydain’, yn dod i lannau Wysg i gael cyfiawnder. Mae barnwyr yn gosod y pris mewn gwartheg, ac Arthur yn ei dderbyn. Mae’r fuchedd yn gorffen y stori drwy alw nawdd Llancarfan yr un ‘a roddodd ac a gadarnhaodd Maelgwn ac Arthur dduwiol’.[[cite:ta-cadog]] Bu farw Maelgwn Gwynedd, medd Blwyddnodion Cymru, yn 547.[[cite:ta-annals]]",
    "> Felly daeth Cadog fendigaid … a derbyn ganddo gyffes o’i droseddau, a chadarnhad o’r nawdd a roddodd ac a gadarnhaodd Maelgwn ac Arthur dduwiol iddo. | Buchedd Sant Cadog, o Saesneg W. J. Rees, Lives of the Cambro-British Saints, 1853",
    "Felly mewn un llyfr mae Arthur yn frenin yn ei anterth cyn geni’r sant, ac yn frenin o hyd, wrth ymyl Maelgwn, pan yw’r sant yn hen ŵr. Mae hynny ynddo’i hun yn ymestyn teyrnasiad dros ran helaeth o oes. Ac mae’r bucheddau eraill yn ei ymestyn ymhellach.",
    "## Illtud, Padarn, Carannog a Gildas",
    "!! llanilltud",
    "Dywed Buchedd Illtud mai cefnder Arthur oedd Illtud. Yn filwr ifanc, wedi clywed am fawredd ei gefnder, y brenin Arthur, ac yn dymuno ymweld â llys ‘gorchfygwr mor fawr’, hwyliodd o Lydaw, y ‘Brydain Bellaf’ dros y môr, a’i dderbyn ‘yn anrhydeddus ac yn hael’ yn llys Arthur, cyn mynd i wasanaethu Pawl, brenin Morgannwg.[[cite:ta-illtud]] Yna daeth Illtud yn athro mawr yr oes, ac yn ei ysgol yn Llanilltud Fawr astudiodd Samson, Pawl Aurelian ac, yn ôl traddodiad Cymru, Gildas a Dewi. Roedd Arthur eisoes yn ‘orchfygwr mor fawr’ pan oedd athro saint y chweched ganrif yn ŵr ifanc.",
    "Ym Muchedd Carannog, ‘roedd Cadwy ac Arthur yn byw yn y wlad honno, yn Nindraethwy’, ac mae Arthur yn mynd i chwilio am sarff fawr y mae’r sant yn ei dofi; mae Arthur yn dychwelyd allor y sant, a gariwyd gan y môr, a rhoddir tir i’r eglwys ‘ar ddymuniad Arthur’.[[cite:ta-carannog]] Ym Muchedd Padarn, daw Arthur i gell y sant yn Llanbadarn a gofyn am y wisg a roddwyd i Badarn yn Jerwsalem; pan ddeil y ddaear ef yn dynn mae’n penlinio, yn gofyn ffafr y sant ac yn ei chael, ‘a derbyn Padarn yn noddwr iddo am byth, ac felly ymadael’.[[cite:ta-padarn]]",
    "Ym Muchedd Gildas a ysgrifennodd Caradog o Lancarfan, mae Gildas yn gyfoeswr ag Arthur, brenin holl Brydain Fawr. Mae Arthur yn ymladd â Huail, brawd Gildas, ac mae Gildas, yn ei alar, yn gweddïo dros Arthur ac yn maddau iddo. Yn ddiweddarach, pan gipia Melwas, brenin Gwlad yr Haf, Wenhwyfar i Ynys Wydrin, mae Arthur yn gwarchae ar y lle gyda byddinoedd Cernyw a Dyfnaint, a Gildas, gyda’r abad, sy’n gwneud yr heddwch y dychwelir y frenhines ynddo.[[cite:ta-gildas]] Mae Blwyddnodion Cymru’n cofnodi marwolaeth Gildas yn 570.[[cite:ta-annals]]",
    "## Bywyd Rhy Hir i Un Gŵr",
    "Ychwanegwch y croniclau yn awr. Mae’r Historia Brittonum, a ysgrifennwyd yn 829, yn gosod deuddeg brwydr Arthur yn y blynyddoedd wedi marw Hengist, pan ‘ymladdodd Arthur fawrfrydig, gyda holl frenhinoedd a llu milwrol Prydain, yn erbyn y Sacsoniaid’.[[cite:ta-hb56]] Mae Blwyddnodion Cymru’n rhoi ei fuddugoliaeth ym Maddon yn 516 a Gwaith Camlan, ‘lle y syrthiodd Arthur a Medrawd’, yn 537.[[cite:ta-annals]] Ac mae Sieffre o Fynwy, wrth gasglu hen lyfrau Prydain yn y 1130au, yn rhoi i Arthur ryfel mawr â Rhufain ei hun, lle y mae’n croesi i Âl gyda llu Prydain, yn trechu byddinoedd Rhufain ac yn martsio tua’r Alpau.",
    "Rhowch bob un o’r rhain mewn un bywyd, ac mae Arthur yn dod yn gadlywydd yng Ngâl yn erbyn Rhufain, yn frenin yn ei anterth ym mhriodas rhieni Cadog, yn frenin o hyd yn nyddiau Maelgwn a Gildas, ac yn rhyfelwr sy’n syrthio yng Nghamlan. Mae Alan Wilson a Baram Blackett yn ei ddweud yn blaen: camgymeriad yr awduron diweddarach oedd ‘asio’r ddau frenin grymus hyn yn un Brenin Arthur amhosibl 250 oed’, a ymladdodd â’r Rhufeiniaid a lladd eu hymerawdwr Gratian yn 383 ac yna ymladd â’r Eingl a’r Sacsoniaid yng nghanol y chweched ganrif.[[cite:an-wb]]",
    "> Nid un Brenin Arthur nerthol oedd ym Mhrydain, ond dau frenin grymus a llwyddiannus iawn, y ddau’n cael eu galw’n Arthur. | Alan Wilson a Baram Blackett, gwefan swyddogol y Brenin Arthur",
    "## Arthur I: Mab Macsen",
    "!! solidus",
    "Mae’r Arthur cyntaf yn perthyn i oes olaf Prydain Rufeinig. Yn 383 gwnaeth byddin Prydain ei chadfridog, Magnus Maximus, yn ymerawdwr, a chroesodd i Âl gyda gwŷr ymladd yr ynys. Mae’r haneswyr Rhufeinig Zosimus, Socrates a Sozomen yn adrodd sut y marchogodd pennaeth ei farchoglu, Andragathius, ar ôl yr ymerawdwr Gratian ar ffo a’i ladd yn Lyon, a dywed Orosius mai Andragathius a arweiniodd holl ryfel Macsen yn 387 a 388.[[cite:an-zosimus,an-socrates,an-orosius]]",
    "Mae’r achau Cymreig yn cofio mab i Facsen yn yr union le hwnnw. Mae llawysgrif Harley 3859, y llyfr hynaf o achau Cymreig, yn gorffen un llinach frenhinol ‘map Anthun map Maxim guletic qui occidit Gratianum regem Romanorum’: mab Anthun, mab Maxim Guletic, a laddodd Gratian, brenin y Rhufeiniaid. Mae llawysgrif Coleg Iesu 20 yn ysgrifennu’r un mab fel Dunawd, Dunod.[[cite:an-harleian,an-jesus20]] Gwelodd Wilson a Blackett ynddo Arthur I, mab Macsen a Cheindrech ferch Rheiden, a aned tua 344, a ‘orchfygodd holl Orllewin Ewrop rhwng 383 a 388’ ac a adwaenid gan yr awduron Lladin fel Andragathius.[[cite:an-wb]] Adroddir ei hanes llawn ar y wefan hon yn Andragathius: Arthur I, Cadfridog Macsen Wledig.",
    "-> story-andragathius.html | Andragathius: Arthur I, Cadfridog Macsen Wledig",
    "Arthur I sy’n egluro’r rhan ryfeddaf o’r stori ddiweddarach, rhyfel Arthur â Rhufain. Pan arweinia Arthur Sieffre lu Prydain dros y môr, curo byddinoedd Rhufain yng Ngâl a martsio ymlaen at yr Alpau, mae’n gwneud yr hyn a wnaeth byddin Macsen ac Andragathius yn 383 a 387. Roedd y rhyfel hwnnw’n real, Brythoniaid a’i henillodd, a daeth i ben ag ymerawdwr Rhufain yn farw drwy law cadlywydd o Brydain. Nid rhyfedd na anghofiodd y Cymry ef erioed.",
    "## Arthur II: Athrwys Fab Meurig",
    "!! llandaf",
    "Mae’r ail Arthur yn perthyn i oes y saint. Ef oedd Athrwys fab Meurig fab Tewdrig, o dŷ brenhinol Gwent a Glywysing, y teyrnasoedd a ddaeth wedyn yn Forgannwg a Sir Fynwy. Ei daid Tewdrig oedd y brenin a adawodd ei feudwyfa yn Nhyndyrn i yrru’r Sacsoniaid yn ôl dros afon Gwy a marw’n ferthyr ym Merthyr Tewdrig; rhoddodd ei dad Meurig a’i fam Onbrawst, merch Gwrgan Fawr o Erging, deyrnas iddo o afon Gwy hyd afon Tawe. Yn siarteri Llyfr Llandaf saif wrth ochr ei dad fel tyst i roddion tir i’r eglwys, a rhoddodd ei fab Morgan Mwynfawr ei enw, yn ôl traddodiad Cymru, i Forgannwg.",
    "Hwn yw Arthur y bucheddau. Ei wlad yw gwlad y saint a’i hadwaenai: Llancarfan Cadog, Llanilltud Fawr Illtud, Casnewydd Gwynllyw, glannau Hafren lle glaniodd Carannog. Roedd ei lys yng Nghaerllion ar Wysg yng nghanol teyrnas Meurig. Gwnaeth Wilson a Blackett ef yn ‘ddisgynnydd uniongyrchol yn y chweched genhedlaeth’ i Arthur I, ‘mab y Brenin Meurig a’r Frenhines Onbrawst, a aned tua 503 OC ac a fu farw yn 579 OC’, y brenin a ymladdodd â’r Eingl a’r Sacsoniaid.[[cite:an-wb]] Adroddir ei hanes cyfan ar y wefan hon ar y dudalen Y Brenin Arthur.",
    "-> story-arthur-ii.html | Arthur II: Athrwys Fab Meurig, Brenin Gwent a Morgannwg",
    "## Sut y Daeth y Ddau Fywyd yn Un",
    "!! cathedral",
    "Pam y cofid dau frenin fel un? Mae’r ateb yn y modd y cadwyd yr hen straeon. Am ganrifoedd cludid campau’r brenhinoedd gan y beirdd a’r achyddion, ar lafar ac mewn nodiadau byr, ac roedd enw’n edau gref i grogi stori arni. Roedd mab i Facsen a enillodd yr ymerodraeth i’w dad a brenin Gwent a ymladdodd â’r Sacsoniaid ill dau’n dwyn enw arweinydd rhyfel mwyaf y Brythoniaid, ac roedd y ddau’n sefyll ar ben llinachau brenhinol yr oedd y brenhinoedd diweddarach yn falch o’u hawlio.",
    "Pan ysgrifennodd clerigwyr Llancarfan a Llandaf fucheddau eu saint, ysgrifennent am yr Arthur a adwaenent, brenin eu gwlad eu hunain. Pan gasglodd Sieffre o Fynwy hanesion Prydain, cafodd Arthur a ymladdodd â Rhufain ac Arthur a ymladdodd â’r Sacsoniaid, a gwnaeth un teyrnasiad mawr ohonynt. Unwaith y lledodd y llyfr hwnnw ar draws Ewrop, roedd yr Arthur unigol wedi’i sefydlu, ac anghofiwyd y ddau frenin a safai y tu ôl iddo gan bawb ond yr achyddion.",
    "Mae patrwm yma y mae cofnodion Cymru’n ei ddangos fwy nag unwaith. Cofiai’r un tŷ ei sylfaenwyr a’i arwyr gyda’i gilydd: saif Macsen a’i feibion wrth wraidd llinachau Dyfed a Rhodri Mawr, ac yng Ngholeg Iesu 20 mae llinach Sant Cadog ei hun yn rhedeg yn ôl at Owain fab Macsen.[[cite:an-jesus20]] I deulu a gyfrifai Facsen yn dad iddo ac Athrwys yn frenin iddo, nid dau ddirgelwch oedd Arthur cynharach ac Arthur diweddarach ond dau ogoniant un tŷ.",
    "## Yr Hyn a Egluria’r Ddau Arthur",
    "Unwaith y gadewir i’r ddau fywyd wahanu, mae dirgelion yr hen lyfrau’n syrthio ymaith. Mae’r rhyfel yng Ngâl a marwolaeth ymerawdwr Rhufeinig yn perthyn i Arthur I yn y 380au. Mae priodas Gwynllyw a Gwladys, y llys y daeth Illtud iddo’n filwr ifanc, nawdd Llancarfan a roddwyd gyda Maelgwn, yr heddwch a wnaeth Gildas, Baddon a Chamlan yn perthyn i Arthur II a saint y chweched ganrif. Nid oes rhaid i’r naill frenin na’r llall fyw dau gan mlynedd.",
    "Mae’r ddau Arthur yn egluro, hefyd, pam y mae cynifer o leoedd yn hawlio Arthur. Mae Llydaw, a sefydlwyd yn ôl traddodiad Cymru gan y milwyr a aeth gyda Macsen, yn cofio Arthur, ac oddi yno y daeth Illtud i lys Arthur. Cadwodd Ynys Manaw a’r Gogledd, lle teyrnasai llinach Anthun, gof am fab Macsen. Cadwodd Gwent a Morgannwg gof am Athrwys, ac ysgrifennodd saint y de-ddwyrain ef i’w llyfrau. Cofiodd pob lle ei Arthur ei hun yn gywir.",
    "## Darllen yr Achos Drosoch eich Hun",
    "Y ffordd orau o bwyso a mesur y ddau Arthur yw darllen y cofnodion eich hun, a gellir darllen y rhan fwyaf ohonynt am ddim ar-lein. Mae Lives of the Cambro-British Saints Rees yn rhoi bucheddau Cadog, Illtud, Carannog a Phadarn yn Lladin a Saesneg; mae Llyfrgell y wefan hon yn cadw Buchedd Gildas gan Garadog, yr Historia Brittonum a Blwyddnodion Cymru; mae argraffiadau Phillimore o achau Harley a Choleg Iesu yn argraffu llinachau meibion Macsen yn union fel yr ysgrifennodd y copïwyr hwy; ac mae Zosimus, Socrates, Sozomen ac Orosius yn adrodd hanes Andragathius.",
    "Mae dau awdur modern wedi cludo’r ddau frenin at ddarllenwyr ymhell y tu hwnt i Gymru. Gosododd Alan Wilson a Baram Blackett y ddau Arthur allan yn Artorius Rex Discovered (1986) a’r llyfrau a’i dilynodd. Daeth yr hanesydd Caleb Howells ar hyd ei ffordd ei hun at Andragathius yn King Arthur: The Man Who Conquered Europe (2019), ac yn 2025 pwysodd Athrwys fab Meurig a chanfod iddo fyw yn oes Arthur a rheoli union wlad llys Arthur.",
    "-> person-caleb-howells.html | Caleb Howells, hanesydd Arthur a Brutus",
    "I gael y bobl y tu ôl i’r syniad, mae’r erthygl ar Alan Wilson a Baram Blackett yn adrodd sut y treuliodd dau ymchwilydd o Gymru a Chaint oes yn darllen yr hen lawysgrifau, a sut y daethant i weld dau frenin lle gwelai pawb arall un. Mae eu llyfrau, o Artorius Rex Discovered yn 1986 ymlaen, yn gosod yr achos allan yn llawn.",
    "Y ddau Arthur yw’r ateb gorau i’r cwestiwn hynaf yn hanes Prydain. Maent yn gadael i bob cofnod ddweud yr hyn a ddywed: y Rhufeiniaid am Andragathius, yr achyddion am feibion Macsen, y saint am frenin Gwent, a’r croniclwyr am Faddon a Chamlan. Dau frenin, dwy ganrif, un enw, a chenedl na anghofiodd y naill na’r llall ohonynt. Gall haneswyr eraill weld pethau’n wahanol.",
]

assert len(P_EN) == len(P_CY), (len(P_EN), len(P_CY))

STORY = dict(id="two-king-arthurs", era="saints", art="book", mins=11, figs=FIGS,
  people=["arthur", "macsen-wledig", "cadog", "illtud", "gildas", "padarn", "carannog", "maelgwn-gwynedd", "meurig-ap-tewdrig", "tewdrig", "gwynllyw", "gwladys"],
  places=["llancarfan", "llanilltud", "caerleon"],
  links=[("story-andragathius.html", "Andragathius: Arthur I, the general of Macsen Wledig", "Andragathius: Arthur I, cadfridog Macsen Wledig"),
         ("person-arthur.html", "King Arthur, Athrwys son of Meurig", "Y Brenin Arthur, Athrwys fab Meurig"),
         ("story-arthur.html", "King Arthur: the long read", "Y Brenin Arthur: yr erthygl"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("story-macsen.html", "Macsen Wledig: the emperor from Britain", "Macsen Wledig: yr ymerawdwr o Brydain"),
         ("person-cadog.html", "Saint Cadog of Llancarfan", "Sant Cadog o Lancarfan"),
         ("person-illtud.html", "Saint Illtud", "Sant Illtud"),
         ("person-gildas.html", "Gildas", "Gildas"),
         ("library-giles-documents-lives-of-gildas.html", "The Lives of Gildas, in the Library", "Bucheddau Gildas, yn y Llyfrgell")],
  en="The Two King Arthurs: Arthur I and Arthur II",
  cy="Y Ddau Frenin Arthur: Arthur I ac Arthur II",
  sumEn="Why Arthur seems to live for two centuries in the Lives of the saints and the chronicles, and how two kings explain it: Arthur I, son of Macsen Wledig, and Arthur II, Athrwys son of Meurig of Gwent and Glamorgan.",
  sumCy="Pam y mae Arthur fel petai’n byw am ddwy ganrif ym mucheddau’r saint a’r croniclau, a sut y mae dau frenin yn egluro hynny: Arthur I, mab Macsen Wledig, ac Arthur II, Athrwys fab Meurig o Went a Morgannwg.",
  pEn=P_EN, pCy=P_CY)

REFS = {
 "two-king-arthurs": dict(dwb=["arthur"], items=[
   (_O, "W. J. Rees (ed. and trans.)", "Lives of the Cambro-British Saints", "Llandovery, 1853",
    "The Lives of Cadog, Illtud, Carannog and Padarn, in Latin and English, each with its Arthur. Free to read.",
    "Bucheddau Cadog, Illtud, Carannog a Phadarn, yn Lladin a Saesneg, pob un â’i Arthur. I’w darllen am ddim.", _REES),
   (_O, "Caradog of Llancarfan, in J. A. Giles (ed.)", "The Life of Gildas", "1847; in the Library on this site",
    "Gildas, his brother Hueil, and the peace of Glastonbury.", "Gildas, ei frawd Huail, a heddwch Ynys Wydrin.",
    _HW + "giles-documents-lives-of-gildas"),
   (_O, "Annales Cambriae", "The Annals of Wales", "Harley MS 3859, about 1100",
    "Badon in 516, Camlann in 537, Maelgwn in 547 and Gildas in 570.", "Baddon yn 516, Camlan yn 537, Maelgwn yn 547 a Gildas yn 570.",
    "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp"),
   (_O, "Nennius, translated by J. A. Giles", "History of the Britons (Historia Brittonum)", "1848",
    "Chapter 50, the twelve battles of Arthur.", "Pennod 50, deuddeg brwydr Arthur.", "https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"),
   (_O, "W. J. Rees (ed. and trans.)", "The Liber Landavensis, Llyfr Teilo", "Llandovery, 1840",
    "The charters of the Book of Llandaf, with Athrwys son of Meurig.", "Siarteri Llyfr Llandaf, gydag Athrwys fab Meurig.",
    _IA + "liberlandavensi00reesgoog"),
   (_B, "Alan Wilson and Baram Blackett", "Artorius Rex Discovered", "King Arthur Research, Cardiff, 1986",
    "The first full statement of Arthur I and Arthur II.", "Y datganiad llawn cyntaf o Arthur I ac Arthur II."),
   (_W, "Alan Wilson and Baram Blackett", "King Arthur’s Official Website", "online",
    "The authors’ own summary of the two Arthurs.", "Crynodeb yr awduron eu hunain o’r ddau Arthur.",
    "https://www.black-shuck.co.uk/arthur/index.html"),
 ]),
}
