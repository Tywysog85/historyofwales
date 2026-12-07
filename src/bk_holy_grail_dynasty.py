"""The Dynasty of the Holy Grail: Anna, Arviragus and the Royal Blood of Britain, a ten-minute long read
(story-dynasty-of-the-holy-grail.html, /en/long-reads/dynasty-of-the-holy-grail, /cy/erthyglau/llinach-y-greal-sanctaidd).
One of the Holy Kingdom pages (item 79b), 7 December 2026: chapter 18 of Adrian Gilbert, Alan Wilson and Baram
Blackett, The Holy Kingdom (Bantam, 1998). COPYRIGHT: facts only, in my own words, credited, never quoted.

Read for this page (public domain, quoted): the Life of Cadog's genealogies in W. J. Rees, Lives of the
Cambro-British Saints (1853), chapters 43-44 (the site's Library); the Harleian genealogies and the Jesus College
MS 20 note, as printed by Egerton Phillimore in Y Cymmrodor (1887-88); the Brut Tysilio in Peter Roberts's
English (1811), p. 86; Tertullian, Against the Jews 7 (Ante-Nicene Fathers, 1885); the Authorised Version
(Matthew 13:55, Acts 1:23, 4:36); Y Seint Greal, ed. and trans. Robert Williams (1876).
Not repeated: joseph (the Evalac story told in full there, the Nanteos Cup, Ilid), gweirydd (the wedding at
Gloucester), helen, beli-mawr (the Harleian pedigree in a line). Written with respect for the faith: the authors'
reading of the Gospels is given as theirs, in their own measured terms. House rules: Arthur a king; proud; "I".
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_TYS = "https://archive.org/details/chronicleofkings00tysiuoft"
_REES = "https://historyofwales.cymru/en/library/lives-of-the-saints-cadog"
_SG = "https://historyofwales.cymru/en/library/seint-greal"
_ANF = "https://www.newadvent.org/fathers/0308.htm"

_K = "bk-dynasty-of-the-holy-grail-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("hk18", "Gilbert, Wilson and Blackett, The Holy Kingdom, ch. 18", "Gilbert, Wilson a Blackett, The Holy Kingdom, pen. 18",
         "The Holy Kingdom, chapter 18: The Dynasty of the Holy Grail",
         "Adrian Gilbert, Alan Wilson and Baram Blackett, Bantam Press, 1998 (in my own words)",
         "Adrian Gilbert, Alan Wilson a Baram Blackett, Bantam Press, 1998 (yn fy ngeiriau fy hun)",
         "The Grail as greal, a gathering of stories, as a stone from heaven, a dish and the cup of the Last Supper; San Greal read as Sang Real, royal blood; the Merovingian theory set aside for the Welsh genealogies of Owain son of Hywel Dda and the Llandaff charters; Anna, kinswoman of the Virgin and daughter of an emperor, identified with Genuissa, the adopted daughter of Claudius who married Arviragus; the authors’ reading of the Gospel family (Alpheus as Joseph of Arimathea, Joseph Barsabas, Barnabas, Mary the wife of Clopas); Evalac of Sarras as Aballach and Salamis in Cyprus, Moradrins as ‘the one who comes home over the sea’; Anna’s line through Cadog, Owain, Helen, Constantine and both Arthurs, and a Frankish marriage of 129 linking the Merovingians to it.",
         "Y Greal fel casgliad o storïau, fel carreg o’r nef, dysgl a chwpan y Swper Olaf; San Greal wedi’i ddarllen fel Sang Real, gwaed brenhinol; rhoi damcaniaeth y Merofingiaid heibio er mwyn achau Cymraeg Owain fab Hywel Dda a siarteri Llandaf; Anna, perthynas i’r Forwyn a merch ymerawdwr, wedi’i huniaethu â Genuissa, merch fabwysiedig Clawdius a briododd Arviragus; darlleniad yr awduron o deulu’r Efengylau (Alffeus fel Joseff o Arimathea, Joseff Barsabas, Barnabas, Mair gwraig Cleopas); Efalac o Sarras fel Aballach a Salamis yng Nghyprus, Moradrins fel ‘yr un sy’n dod adref dros y môr’; llinach Anna drwy Gadog, Owain, Elen, Custennin a’r ddau Arthur, a phriodas Ffrancaidd yn 129 a gysylltai’r Merofingiaid â hi.",
         ""),
    _src("rees", "Life of Cadog, 43–44, ed. Rees", "Buchedd Cadog, 43–44, gol. Rees",
         "Vita Sancti Cadoci, chapters 43 and 44, in Lives of the Cambro-British Saints", "ed. and trans. W. J. Rees, Llandovery, 1853",
         "gol. a chyf. W. J. Rees, Llanymddyfri, 1853",
         "The genealogy of Gwladys, mother of Cadog, on the side of the kings of Morgannwg and Meurig’s land: ‘Anna quam dicunt periti consobrinam esse Marie virginis, matris Jesu Christi, genuit Beli; Beli autem genuit Abattach; Abattach genuit Baallad’, and on down; the line of Gwynllyw’s mother is given again from ‘Anna’, through Beli, Abellach and Baalad, to Cunedda and Ceredig, and so to Cadog.",
         "Ach Gwladys, mam Cadog, o ochr brenhinoedd Morgannwg a gwlad Meurig: ‘Anna quam dicunt periti consobrinam esse Marie virginis, matris Jesu Christi, genuit Beli; Beli autem genuit Abattach; Abattach genuit Baallad’, ac ymlaen i lawr; rhoddir llinach mam Gwynllyw eto o ‘Anna’, drwy Beli, Abellach a Baalad, at Gunedda a Cheredig, ac felly at Gadog.",
         _REES, "la"),
    _src("harl", "Harleian genealogies, I and X", "Achau Harley, I a X",
         "The Annales Cambriae and Old-Welsh Genealogies from Harleian MS. 3859", "ed. Egerton Phillimore, Y Cymmrodor 9, 1888",
         "gol. Egerton Phillimore, Y Cymmrodor 9, 1888",
         "The first pedigree, of Owain son of Hywel Dda, runs back to Amalech, son of Beli the Great, and Anna his mother, with the note that they say she was a cousin (consobrina) of the Virgin Mary, mother of our Lord Jesus Christ; the tenth reaches Aballac, son of Amalech, son of Beli and Anna.",
         "Mae’r ach gyntaf, eiddo Owain fab Hywel Dda, yn mynd yn ôl at Amalech, mab Beli Mawr, ac Anna ei fam, y dywedant ei bod yn gyfnither i Fair Forwyn, mam ein Harglwydd Iesu Grist; mae’r ddegfed yn cyrraedd Aballac fab Amalech fab Beli ac Anna.",
         ""),
    _src("jc20", "Jesus College MS 20", "Llawysgrif Coleg Iesu 20",
         "Pedigrees from Jesus College MS. 20", "ed. Egerton Phillimore, Y Cymmrodor 8, 1887",
         "gol. Egerton Phillimore, Y Cymmrodor 8, 1887",
         "Beside a line running back to Beli and Anna the scribe adds, in Welsh, that this Anna was daughter to the emperor of Rome, and that the men of Egypt used to say she was cousin to the Virgin Mary.",
         "Wrth ochr llinach sy’n mynd yn ôl at Feli ac Anna ychwanega’r copïwr, yn Gymraeg, mai merch ymerawdwr Rhufain oedd yr Anna hon, ac y dywedai gwŷr yr Aifft ei bod yn gyfnither i’r Forwyn Fair.",
         ""),
    _src("tys", "Brut Tysilio, p. 86", "Brut Tysilio, t. 86",
         "The Chronicle of the Kings of Britain (Brut Tysilio), the reign of Gweyrydd", "trans. Peter Roberts, London, 1811",
         "cyf. Peter Roberts, Llundain, 1811",
         "To confirm the peace, ‘Claudius promised to give his daughter to Gweyrydd in marriage’; when the winter was over ‘the young lady, who was of uncommon beauty, came from Rome, and was married to Gweyrydd’; ‘in these times Christ suffered at Jerusalem’.",
         "I gadarnhau’r heddwch addawodd Clawdius roi ei ferch yn wraig i Weirydd; wedi’r gaeaf daeth y ferch ieuanc, a oedd o brydferthwch anghyffredin, o Rufain a phriodi Gweirydd; yn yr amseroedd hyn y dioddefodd Crist yn Jerwsalem.",
         _TYS),
    _src("tert", "Tertullian, Against the Jews 7", "Tertullian, Yn Erbyn yr Iddewon 7",
         "An Answer to the Jews, chapter 7, in The Ante-Nicene Fathers, vol. 3", "Tertullian of Carthage, about AD 200; trans. S. Thelwall, 1885",
         "Tertullian o Garthago, tua 200 OC; cyf. S. Thelwall, 1885",
         "Among the peoples who already believed in Christ he names ‘the haunts of the Britons, inaccessible to the Romans, but subjugated to Christ’.",
         "Ymhlith y bobloedd a gredai eisoes yng Nghrist mae’n enwi cyrchfannau’r Brythoniaid, na allai’r Rhufeiniaid eu cyrraedd, ond a ddarostyngwyd i Grist.",
         _ANF),
    _src("kjv", "Matthew 13:55; Acts 1:23, 4:36", "Mathew 13:55; Actau 1:23, 4:36",
         "The Holy Bible, Authorised Version", "1611", "1611",
         "Matthew 13:55: ‘Is not this the carpenter’s son? is not his mother called Mary? and his brethren, James, and Joses, and Simon, and Judas?’ Acts 1:23: ‘Joseph called Barsabas, who was surnamed Justus’. Acts 4:36: ‘Joses, who by the apostles was surnamed Barnabas, (which is, being interpreted, The son of consolation,) a Levite, and of the country of Cyprus’.",
         "Mathew 13:55: ‘Onid hwn yw mab y saer? onid Mair y gelwir ei fam ef? a’i frodyr ef, Iago, a Joses, a Simon, a Jwdas?’ Actau 1:23: Joseff a elwid Barsabas, a gyfenwid Jwstus. Actau 4:36: Joses, a gyfenwid gan yr apostolion Barnabas, sef o’i gyfieithu, Mab diddanwch, Lefiad, a Chypriad o genedl.",
         ""),
    _src("sg", "Y Seint Greal, ed. Williams", "Y Seint Greal, gol. Williams",
         "Y Seint Greal: The Holy Grail, from the Hengwrt manuscripts", "ed. and trans. Robert Williams, London, 1876",
         "gol. a chyf. Robert Williams, Llundain, 1876",
         "Joseph of Arimathea set out from Jerusalem with his kindred and came to the island of Sarram, whose king Evalac was at war with Tolomeus; the younger Joseph taught Evalac the faith and made him a shield with a red cross, and after his victory Evalac was baptised: ‘The name given then to Evalac was Moradrins’; later Moradrins crossed to Great Britain to free the two Josephs from a cruel king, and stayed with them for the rest of his days.",
         "Cychwynnodd Joseff o Arimathea o Jerwsalem gyda’i dylwyth a dod i ynys Sarram, yr oedd ei brenin Efalac yn rhyfela yn erbyn Tolomeus; dysgodd y Joseff ieuengaf y ffydd i Efalac a gwneud iddo darian â chroes goch, ac wedi ei fuddugoliaeth bedyddiwyd Efalac a’i alw’n Moradrins; wedyn croesodd Moradrins i Ynys Prydain i ryddhau’r ddau Joseff rhag brenin creulon, ac arhosodd gyda hwy weddill ei ddyddiau.",
         _SG),
])

TITLE = "The Dynasty of the Holy Grail: Anna, Arviragus and the Royal Blood of Britain"
TITLE_CY = "Llinach y Greal Sanctaidd: Anna, Gweirydd a Gwaed Brenhinol Prydain"

P_EN = [
    "Every knight of Arthur’s court rode out after the Holy Grail, and only one or two of them ever found it. The old romances are clear about why. It was not enough to be brave, or even to be good. The knight who achieved the Grail had to be of the right blood, born without knowing it into the family that kept the holiest thing in Christendom. So who was that family, and why was its story told at the court of a king of the Britons?",
    "The last chapter of The Holy Kingdom is Gilbert, Wilson and Blackett’s answer. They took it not from France but from the Welsh family trees, the Life of St Cadog and the Brut, and it carries the Grail back through the kings and saints of Wales to a woman called Anna. It is the boldest chapter in the book, and they end it by leaving the reader to judge. I tell it here in my own words, beside the old records they used.",
    "|| What | Anna, ‘kinswoman of the Virgin Mary’, and the royal line of Britain that came from her",
    "|| When | The first century AD, the age of Joseph of Arimathea and King Gweirydd (Arviragus)",
    "|| Where | Jerusalem, Rome, Cyprus, and the kingdom of Essyllwg in south-east Wales",
    "|| The book | The Holy Kingdom (1998), chapter 18",
    "|| The old witnesses | The Harleian genealogies, the Life of Cadog, Jesus College MS 20, the Brut, Y Seint Greal",
    "## What Was the Grail?",
    "The Grail is many things in the old books. Gilbert, Wilson and Blackett noted that in Cymraeg a greal is a gathering of stories, a book of holy writings. In some of the medieval romances it is a stone, the lapsit exillis, a name long read as lapis ex caelis, the stone from heaven. In others it is a great covered dish. Most often it is the cup of the Last Supper, which Joseph of Arimathea kept and in which he caught the blood of Christ when he took the body down from the Cross.[[cite:" + _K + "hk18]]",
    "Whatever it was, the Grail fed the soul. To stand in its presence was to be given the food you most desired. Its keepers were not bishops or monks but knights, and in the romances the right to keep it came above all by birth. The authors pointed to the old play on the name: San Greal, the Holy Grail, can be written Sang Real, the royal blood. The quest for the Grail was also a search for a family, and the question the romances ask, whom does the Grail serve, is a question about a line of descent.[[cite:" + _K + "hk18]]",
    "In my long read on the King of Africa I told how Gilbert, Wilson and Blackett read the wasteland of the romances as the land of Arthur II struck from the sky, and the quest as a search for its healing. This chapter turns from the wasteland to the blood.",
    "## A French Answer and a Welsh One",
    "The best known answer of recent times came from France. In 1982 The Holy Blood and the Holy Grail argued that the Grail family was the Merovingian line of the Frankish kings, descended from a marriage of Jesus and Mary Magdalene. Gilbert, Wilson and Blackett set it aside. No such marriage is told in the Gospels, the papers from Rennes-le-Château on which the case rested have since been shown to be modern work, and the theory left out the one thing every medieval reader knew: the Grail belonged to the matter of Britain.[[cite:" + _K + "hk18]]",
    "So they went where the Grail had always pointed, to Britain, and to the oldest records of its royal families: the pedigrees of Owain son of Hywel Dda and the charters of Llandaff. They did not want to cause offence to Christians, they wrote, and would gladly have left the subject alone; but since they believed they held some of the answers, they felt bound to give them, humbly, knowing that the record is not complete.[[cite:" + _K + "hk18]]",
    "## Anna, Kinswoman of the Virgin",
    "The answer begins with a note in a Welsh pedigree. The oldest collection of Welsh genealogies, kept in the British Library as Harley 3859, opens with the line of Owain son of Hywel Dda. It runs back, king by king, to Amalech, son of Beli the Great, and to Anna his mother, and there the Latin adds a note: Anna, whom they say was a cousin, consobrina, of the Virgin Mary, mother of our Lord Jesus Christ. The tenth pedigree in the same collection reaches Aballac, son of Amalech, son of Beli and Anna.[[cite:" + _K + "harl]]",
    "The Life of St Cadog says the same, and more. Cadog’s mother was Gwladys, daughter of Brychan, and his father Gwynllyw, king of Gwynllwg, and the Life gives both their lines. One begins: ‘Anna quam dicunt periti consobrinam esse Marie virginis, matris Jesu Christi, genuit Beli’, Anna, whom the learned say was cousin to the Virgin Mary, mother of Jesus Christ, was the mother of Beli; Beli was the father of Abattach, Abattach of Baallad, and so on down to the kings of Morgannwg. The other runs again from Anna through Beli and Abellach to Cunedda and Ceredig, and so to the mother of Gwynllyw and to Cadog himself.[[cite:" + _K + "rees]]",
    "!! person-cadog",
    "A third witness is a manuscript at Jesus College, Oxford, number 20, which gives the pedigrees of the kings of Wales. Beside a line that runs back to Beli and Anna the scribe added two sentences in Cymraeg: this Anna was the daughter of the emperor of Rome, and the men of Egypt used to say that she was cousin to the Virgin Mary.[[cite:" + _K + "jc20]] The word for cousin, Gilbert, Wilson and Blackett pointed out, may once have meant something wider, a kinswoman or a descendant.[[cite:" + _K + "hk18]] My page on Beli Mawr tells how the kings of Gwynedd and of the Old North looked back to Beli and Anna.",
    "## The Emperor’s Daughter",
    "Who could Anna be? The Jesus College note gives the key, Gilbert, Wilson and Blackett argued: she was the daughter of an emperor of Rome who married into the royal house of Britain. In the Welsh Brut only one woman fits. When Claudius made peace with Gweirydd, Arviragus, ‘Claudius promised to give his daughter to Gweyrydd in marriage’, and when the winter was over ‘the young lady, who was of uncommon beauty, came from Rome, and was married to Gweyrydd’.[[cite:" + _K + "tys]] Geoffrey calls her Genuissa. She is not named among the children of Claudius, and the authors took her to be a daughter by adoption.[[cite:" + _K + "hk18]]",
    "That was a Roman habit, they explained. An emperor would adopt a foreign princess so that he could choose her husband, and through him claim a say in her country’s affairs. Claudius did it once already with the house of Caradog: Gwladys, Caradog’s daughter, was adopted, took the name Claudia, and married the Roman Pudens. A second girl of the British royal house, renamed in the same way, could be the Anna of the pedigrees. Her marriage to Gweirydd came, in the authors’ reckoning, in about AD 51 or 52, after the capture of Caradog.[[cite:" + _K + "hk18]]",
    "!! person-caratacus",
    "My long read on Gweirydd tells the story of the king who stood against Claudius and the city built for his wedding, and my long read on Caradog tells of the family that went to Rome. What Gilbert, Wilson and Blackett added was the bride’s own family, and it reached much further than Rome.",
    "## Joseph of Arimathea and the First Faith",
    "The marriage of Gweirydd and Anna, the authors wrote, is bound up with the coming of Joseph of Arimathea, the rich man who asked Pilate for the body of Jesus and laid it in his own new tomb. The old writers say the faith reached Britain very early. Tertullian of Carthage, writing in about AD 200, counted among the Christian peoples ‘the haunts of the Britons, inaccessible to the Romans, but subjugated to Christ’.[[cite:" + _K + "tert]] Gildas set the coming of the light of Christ to the island in the last years of Tiberius, who died in AD 37, while all Britain was still free of Rome.[[cite:" + _K + "hk18]]",
    "Joseph did not come alone. The old lists that Gilbert, Wilson and Blackett read give him a company of disciples, among them Mary the wife of Clopas, Mary Magdalene, Martha and Lazarus, the friends of Jesus. And on that list hangs the rest of the chapter.[[cite:" + _K + "hk18]] My long read on Joseph of Arimathea tells the Glastonbury story, the Welsh memory of Ilid, ‘a man of Israel’, and the Nanteos Cup.",
    "## The Family at the Cross",
    "The authors began from the Gospels, which they held to be a faithful record of real people with real families. Matthew asks of Jesus: ‘Is not this the carpenter’s son? is not his mother called Mary? and his brethren, James, and Joses, and Simon, and Judas?’[[cite:" + _K + "kjv]] Gilbert, Wilson and Blackett took the brothers and sisters as Mary’s own children. Joseph the carpenter, the old books say, was already an old man when he married her, and the authors believed that after his death Mary married again, to the man the Gospels call Alpheus, the father of James.[[cite:" + _K + "hk18]]",
    "Who was Alpheus? Only one man, they argued, had the standing to go to Pilate and ask for the body of Jesus, and to lay it in his own tomb: the head of the family. So they read Alpheus as Joseph of Arimathea, the guardian at Mary’s side. One of Mary’s sons by him, Joses or Joseph, is named as a brother of Jesus but is not among the twelve apostles, and the authors found him under other names: ‘Joseph called Barsabas, who was surnamed Justus’, put forward to take the place of Judas, and ‘Joses, who by the apostles was surnamed Barnabas, (which is, being interpreted, The son of consolation,) a Levite, and of the country of Cyprus’.[[cite:" + _K + "kjv," + _K + "hk18]]",
    "They went further still, reading the prisoner Barabbas, ‘son of the father’, as this same Joseph, released at the Passover, and Mary the wife of Clopas, who stood by the Cross, as his wife. These are deep waters, and Gilbert, Wilson and Blackett knew it; they set out their reasons from the Greek of the Gospels and asked only that they be weighed.[[cite:" + _K + "hk18]]",
    "## The Child Brought to Britain",
    "Here the two halves of the story meet. Mary the wife of Clopas came to Britain with Joseph of Arimathea’s company. If she came as a young wife, perhaps already with child, her daughter would have been the granddaughter of the Virgin Mary, and would have grown up among the Britons, in Essyllwg in the south-east of Wales, where Welsh tradition holds that the first côr of the faith was founded at Llanilltud. When Caradog was taken to Rome with his family, the authors argued, she was taken too, and Claudius adopted her and gave her in marriage to Gweirydd to seal the peace. That girl was Anna.[[cite:" + _K + "hk18]]",
    "!! place-llanilltud",
    "And so, Gilbert, Wilson and Blackett concluded, the Holy Grail that Joseph brought to Britain was not only a cup. It was the woman who had stood at the Cross, who had helped to bury the body of Jesus, and who carried in her the Holy Blood to a new country. The Sang Real, the royal blood, came to Wales in a mother and her child.[[cite:" + _K + "hk18]]",
    "## Evalac and the Island of Sarras",
    "The Welsh book of the Grail kept a memory of the same family, the authors believed. Y Seint Greal, turned into Cymraeg from the French about 1400, tells how Joseph of Arimathea set out from Jerusalem with his kindred and came to an island called Sarram, whose king Evalac was at war with Tolomeus; how Joseph’s son, the younger Joseph, taught the king the faith and made him a shield with a red cross; and how, after his victory, Evalac was baptised: ‘The name given then to Evalac was Moradrins’. Later, when a cruel king in Britain imprisoned the two Josephs, Moradrins crossed the sea to free them and stayed with them for the rest of his days.[[cite:" + _K + "sg]]",
    "Gilbert, Wilson and Blackett read the island as Cyprus, the home of Barnabas, and the city of Sarras as Salamis, its great port, where a large Jewish community lived and where Barnabas’s tomb is still shown. Joseph of Arimathea, the old books say, traded in metals, and the copper of Cyprus went with the tin of Britain to make bronze. Evalac they took to be Aballach, Anna’s grandson in the pedigrees, whose name is also the old name of Avalon, Afallach; and Moradrins they read as two Cymraeg words, môr and adref, the man who comes home over the sea.[[cite:" + _K + "hk18]] The whole story of the shield, and Peredur of Joseph’s line, is told in my long read on Joseph, and Y Seint Greal can be read in the Library.",
    "## The Children of Anna",
    "From Anna the line ran out through all the royal houses of the Britons. The Welsh records are plain, the authors wrote, that Cadog the saint, Owain son of Hywel Dda and many other saints and kings came from Beli and Anna. By the time of Empress Helen, a British princess, the descendants of Anna were many, and so Helen and her son Constantine the Great were of the Holy Blood themselves. That, Gilbert, Wilson and Blackett held, is why Helen sought the True Cross with such devotion: to her it was not only a holy relic but a family treasure.[[cite:" + _K + "hk18]]",
    "Anyone who could trace a line to Constantine shared the Sang Real, and that took in both King Arthurs: Arthur I, son of Macsen Wledig, and Arthur II, son of Meurig. The Grail knights who were of the blood without knowing it were, in this reading, the cousins of the king they served.[[cite:" + _K + "hk18]]",
    "Even the Franks, the authors argued, had their share through Britain and not through Mary Magdalene. The old royal genealogies record a marriage in AD 129 between the Frankish king Marcomir and Athildis, a daughter of the British king Coel, father of Lleurwg. From that marriage, in their reading, came the Merovingian kings and, through Charles Martel, the house of Charlemagne. Dagobert II, the last of the Merovingians, is said to have studied at a monastic school in Britain.[[cite:" + _K + "hk18]]",
    "## The Grail and the Wasteland",
    "The chapter ends where the book began, with Arthur II. In the romances the knights ride out after the Grail to heal the wasted land, and the quest takes so many of the best of them that Arthur is barely able to win his last battle at Camlan. For Gilbert, Wilson and Blackett that was the shape of real history: a stricken kingdom, a holy line that went back to the first Christians, and a king whose own blood tied him to the Grail his knights were seeking.[[cite:" + _K + "hk18]]",
    "In time, they wrote, the idea of a royal line with the gift of blessing and healing was joined to other things: to the philosopher’s stone of the alchemists, and to the stone from heaven and the comet, the signs of God’s power. But at its heart the Grail was a family, and its home was Britain.[[cite:" + _K + "hk18]]",
    "## Reading More",
    "The Holy Kingdom (Bantam, 1998) by Adrian Gilbert, Alan Wilson and Baram Blackett is the book; chapter 18 is the source of this page, and the opening page of this series, The Holy Kingdom, tells how the book was written. The Life of Cadog, with its two genealogies from Anna, is in this site’s Library in Rees’s Lives of the Cambro-British Saints of 1853, and Y Seint Greal is there too in Robert Williams’s edition of 1876. Egerton Phillimore printed the Harleian genealogies and the Jesus College pedigrees in Y Cymmrodor in 1887 and 1888. Peter Roberts’s Brut of 1811 is free to read on archive.org. My long reads on Joseph of Arimathea, on Gweirydd, on Empress Helen and on Alan Wilson and Baram Blackett tell the stories this chapter draws together.",
    "For me, the most moving thing in this chapter is not the argument but the note in the margin. Some scribe in medieval Wales, copying the pedigrees of his kings, stopped to write that Anna was the daughter of an emperor and kin to the Virgin Mary, and the Life of Cadog says that the learned said the same. The Cymry kept that memory for a thousand years, in their own books and their own language. Gilbert, Wilson and Blackett leave it to the reader to judge where it leads; I am glad that Wales kept it to be judged.",
]

P_CY = [
    "Marchogodd pob marchog o lys Arthur ar ôl y Greal Sanctaidd, ac un neu ddau yn unig a’i cafodd erioed. Mae’r hen ramantau’n eglur pam. Nid oedd yn ddigon bod yn ddewr, nac yn dda hyd yn oed. Rhaid oedd i’r marchog a gyflawnai’r Greal fod o’r gwaed iawn, wedi’i eni heb wybod hynny i’r teulu a gadwai’r peth sancteiddiaf yn y Gristnogaeth. Pwy, felly, oedd y teulu hwnnw, a pham yr adroddid ei hanes yn llys un o frenhinoedd y Brythoniaid?",
    "Pennod olaf The Holy Kingdom yw ateb Gilbert, Wilson a Blackett. Ni chawsant ef o Ffrainc ond o achau Cymru, o Fuchedd Sant Cadog ac o’r Brut, ac mae’n cario’r Greal yn ôl drwy frenhinoedd a saint Cymru at wraig o’r enw Anna. Hon yw pennod fwyaf beiddgar y llyfr, ac maent yn ei diweddu drwy adael i’r darllenydd farnu. Rwy’n ei hadrodd yma yn fy ngeiriau fy hun, wrth ochr yr hen gofnodion a ddefnyddiasant.",
    "|| Beth | Anna, ‘perthynas i’r Forwyn Fair’, a llinach frenhinol Prydain a ddaeth ohoni",
    "|| Pryd | Y ganrif gyntaf OC, oes Joseff o Arimathea a’r Brenin Gweirydd (Arviragus)",
    "|| Ble | Jerwsalem, Rhufain, Cyprus, a theyrnas Essyllwg yn ne-ddwyrain Cymru",
    "|| Y llyfr | The Holy Kingdom (1998), pennod 18",
    "|| Yr hen dystion | Achau Harley, Buchedd Cadog, Llawysgrif Coleg Iesu 20, y Brut, Y Seint Greal",
    "## Beth Oedd y Greal?",
    "Mae’r Greal yn llawer peth yn yr hen lyfrau. Nododd Gilbert, Wilson a Blackett mai casgliad o storïau yw greal yn Gymraeg, llyfr o ysgrythurau sanctaidd. Yn rhai o ramantau’r Oesoedd Canol carreg ydyw, y lapsit exillis, enw a ddarllenwyd ers tro fel lapis ex caelis, y garreg o’r nef. Mewn eraill dysgl fawr â chaead ydyw. Gan amlaf cwpan y Swper Olaf ydyw, a gadwodd Joseff o Arimathea ac y daliodd ynddo waed Crist pan dynnodd y corff i lawr o’r Groes.[[cite:" + _K + "hk18]]",
    "Beth bynnag ydoedd, porthai’r Greal yr enaid. Roedd sefyll yn ei ŵydd fel cael y bwyd a chwenychech fwyaf. Nid esgobion na mynaich oedd ei geidwaid ond marchogion, ac yn y rhamantau deuai’r hawl i’w gadw drwy enedigaeth yn anad dim. Cyfeiriodd yr awduron at yr hen chwarae ar yr enw: gellir ysgrifennu San Greal, y Greal Sanctaidd, fel Sang Real, y gwaed brenhinol. Chwilio am deulu hefyd oedd chwilio am y Greal, ac mae cwestiwn y rhamantau, pwy a wasanaetha’r Greal, yn gwestiwn am linach.[[cite:" + _K + "hk18]]",
    "Yn fy erthygl hir ar Frenin Affrica adroddais sut y darllenodd Gilbert, Wilson a Blackett ddiffeithwch y rhamantau fel tir Arthur II wedi’i daro o’r awyr, a’r ymchwil fel chwilio am ei iachâd. Mae’r bennod hon yn troi o’r diffeithwch at y gwaed.",
    "## Ateb o Ffrainc ac Ateb o Gymru",
    "Daeth ateb mwyaf adnabyddus ein hoes ni o Ffrainc. Yn 1982 dadleuodd The Holy Blood and the Holy Grail mai teulu’r Greal oedd llinach Ferofingaidd brenhinoedd y Ffranciaid, yn disgyn o briodas rhwng Iesu a Mair Magdalen. Rhoddodd Gilbert, Wilson a Blackett hi heibio. Ni sonnir am briodas felly yn yr Efengylau, dangoswyd wedyn mai gwaith modern oedd y papurau o Rennes-le-Château y gorffwysai’r achos arnynt, a gadawodd y ddamcaniaeth allan yr un peth a wyddai pob darllenydd yn yr Oesoedd Canol: perthynai’r Greal i Fater Prydain.[[cite:" + _K + "hk18]]",
    "Felly aethant i’r fan y pwyntiai’r Greal ato erioed, i Brydain, ac at gofnodion hynaf ei theuluoedd brenhinol: achau Owain fab Hywel Dda a siarteri Llandaf. Nid oeddent am beri tramgwydd i Gristnogion, meddent, a byddent wedi gadael y pwnc yn llonydd o’u bodd; ond gan y credent fod ganddynt rai o’r atebion, teimlent fod rhaid eu rhoi, yn ostyngedig, gan wybod nad yw’r cofnod yn gyflawn.[[cite:" + _K + "hk18]]",
    "## Anna, Perthynas i’r Forwyn",
    "Mae’r ateb yn dechrau gyda nodyn mewn ach Gymreig. Mae’r casgliad hynaf o achau Cymru, a gedwir yn y Llyfrgell Brydeinig fel Harley 3859, yn agor gyda llinach Owain fab Hywel Dda. Mae’n mynd yn ôl, brenin wrth frenin, at Amalech, mab Beli Mawr, ac at Anna ei fam, ac yno mae’r Lladin yn ychwanegu nodyn: Anna, y dywedant ei bod yn gyfnither, consobrina, i Fair Forwyn, mam ein Harglwydd Iesu Grist. Mae’r ddegfed ach yn yr un casgliad yn cyrraedd Aballac, mab Amalech, mab Beli ac Anna.[[cite:" + _K + "harl]]",
    "Mae Buchedd Sant Cadog yn dweud yr un peth, a mwy. Gwladys ferch Brychan oedd mam Cadog, a’i dad Gwynllyw, brenin Gwynllwg, ac mae’r Fuchedd yn rhoi llinach y ddau. Mae un yn dechrau: ‘Anna quam dicunt periti consobrinam esse Marie virginis, matris Jesu Christi, genuit Beli’, Anna, y dywed y dysgedigion ei bod yn gyfnither i Fair Forwyn, mam Iesu Grist, oedd mam Beli; Beli oedd tad Abattach, Abattach tad Baallad, ac felly i lawr at frenhinoedd Morgannwg. Mae’r llall yn rhedeg eto o Anna drwy Feli ac Abellach at Gunedda a Cheredig, ac felly at fam Gwynllyw ac at Gadog ei hun.[[cite:" + _K + "rees]]",
    "!! person-cadog",
    "Trydydd tyst yw llawysgrif yng Ngholeg Iesu, Rhydychen, rhif 20, sy’n rhoi achau brenhinoedd Cymru. Wrth ochr llinach sy’n mynd yn ôl at Feli ac Anna ychwanegodd y copïwr ddwy frawddeg yn Gymraeg: mai merch ymerawdwr Rhufain oedd yr Anna hon, ac y dywedai gwŷr yr Aifft ei bod yn gyfnither i’r Forwyn Fair.[[cite:" + _K + "jc20]] Gallai’r gair am gyfnither, nododd Gilbert, Wilson a Blackett, fod wedi golygu rhywbeth ehangach unwaith, perthynas neu ddisgynnydd.[[cite:" + _K + "hk18]] Mae fy nhudalen ar Feli Mawr yn adrodd sut yr edrychai brenhinoedd Gwynedd a’r Hen Ogledd yn ôl at Feli ac Anna.",
    "## Merch yr Ymerawdwr",
    "Pwy allai Anna fod? Nodyn Coleg Iesu sy’n rhoi’r allwedd, dadleuai Gilbert, Wilson a Blackett: merch i ymerawdwr Rhufain ydoedd a briododd i dŷ brenhinol Prydain. Yn y Brut Cymraeg un wraig yn unig sy’n ffitio. Pan wnaeth Clawdius heddwch â Gweirydd, Arviragus, addawodd Clawdius roi ei ferch yn wraig i Weirydd, ac wedi’r gaeaf daeth y ferch ieuanc, a oedd o brydferthwch anghyffredin, o Rufain a phriodi Gweirydd.[[cite:" + _K + "tys]] Genuissa y geilw Sieffre hi. Nid yw’n cael ei henwi ymhlith plant Clawdius, a chymerodd yr awduron mai merch drwy fabwysiad ydoedd.[[cite:" + _K + "hk18]]",
    "Arfer Rufeinig oedd hynny, eglurasant. Mabwysiadai ymerawdwr dywysoges o wlad arall er mwyn dewis ei gŵr, a thrwyddo hawlio llais ym materion ei gwlad. Roedd Clawdius wedi gwneud hynny unwaith eisoes gyda thŷ Caradog: mabwysiadwyd Gwladys, merch Caradog, cymerodd yr enw Claudia, a phriododd y Rhufeiniwr Pudens. Gallai ail ferch o’r tŷ brenhinol Brythonig, a ailenwyd yn yr un modd, fod yn Anna’r achau. Daeth ei phriodas â Gweirydd, yng nghyfrif yr awduron, tua 51 neu 52 OC, wedi dal Caradog.[[cite:" + _K + "hk18]]",
    "!! person-caratacus",
    "Mae fy erthygl hir ar Weirydd yn adrodd hanes y brenin a safodd yn erbyn Clawdius a’r ddinas a adeiladwyd ar gyfer ei briodas, ac mae fy erthygl hir ar Garadog yn adrodd am y teulu a aeth i Rufain. Yr hyn a ychwanegodd Gilbert, Wilson a Blackett oedd teulu’r briodferch ei hun, ac fe gyrhaeddai hwnnw ymhell y tu hwnt i Rufain.",
    "## Joseff o Arimathea a’r Ffydd Gyntaf",
    "Mae priodas Gweirydd ac Anna, ysgrifennodd yr awduron, ynghlwm wrth ddyfodiad Joseff o Arimathea, y gŵr cyfoethog a ofynnodd i Peilat am gorff Iesu a’i osod yn ei fedd newydd ei hun. Dywed yr hen awduron i’r ffydd gyrraedd Prydain yn gynnar iawn. Cyfrifodd Tertullian o Garthago, wrth ysgrifennu tua 200 OC, ymhlith y bobloedd Cristnogol gyrchfannau’r Brythoniaid, na allai’r Rhufeiniaid eu cyrraedd, ond a ddarostyngwyd i Grist.[[cite:" + _K + "tert]] Gosododd Gildas ddyfodiad goleuni Crist i’r ynys ym mlynyddoedd olaf Tiberius, a fu farw yn 37 OC, tra oedd Prydain gyfan yn rhydd o Rufain o hyd.[[cite:" + _K + "hk18]]",
    "Ni ddaeth Joseff ar ei ben ei hun. Mae’r hen restrau a ddarllenodd Gilbert, Wilson a Blackett yn rhoi iddo gwmni o ddisgyblion, yn eu plith Mair gwraig Cleopas, Mair Magdalen, Martha a Lasarus, cyfeillion Iesu. Ac ar y rhestr honno y mae gweddill y bennod yn hongian.[[cite:" + _K + "hk18]] Mae fy erthygl hir ar Joseff o Arimathea yn adrodd hanes Glastonbury, cof Cymru am Ilid, ‘gŵr o Israel’, a Chwpan Nanteos.",
    "## Y Teulu wrth y Groes",
    "Dechreuodd yr awduron o’r Efengylau, a ddaliasant yn gofnod ffyddlon o bobl go iawn â theuluoedd go iawn. Gofyn Mathew am Iesu: ‘Onid hwn yw mab y saer? onid Mair y gelwir ei fam ef? a’i frodyr ef, Iago, a Joses, a Simon, a Jwdas?’[[cite:" + _K + "kjv]] Cymerodd Gilbert, Wilson a Blackett y brodyr a’r chwiorydd fel plant Mair ei hun. Roedd Joseff y saer, medd yr hen lyfrau, eisoes yn hen ŵr pan briododd hi, a chredai’r awduron i Fair, wedi ei farw, briodi eto, â’r gŵr a eilw’r Efengylau yn Alffeus, tad Iago.[[cite:" + _K + "hk18]]",
    "Pwy oedd Alffeus? Un gŵr yn unig, dadleuent, a feddai’r statws i fynd at Peilat a gofyn am gorff Iesu, a’i osod yn ei fedd ei hun: pennaeth y teulu. Felly darllenasant Alffeus fel Joseff o Arimathea, y gwarcheidwad wrth ochr Mair. Enwir un o feibion Mair ganddo, Joses neu Joseff, yn frawd i Iesu ond nid yw ymhlith y deuddeg apostol, a chafodd yr awduron ef dan enwau eraill: Joseff a elwid Barsabas, a gyfenwid Jwstus, a gynigiwyd i gymryd lle Jwdas, a Joses, a gyfenwid gan yr apostolion Barnabas, sef o’i gyfieithu, Mab diddanwch, Lefiad, a Chypriad o genedl.[[cite:" + _K + "kjv," + _K + "hk18]]",
    "Aethant ymhellach eto, gan ddarllen y carcharor Barabbas, ‘mab y tad’, fel yr un Joseff hwn, a ryddhawyd adeg y Pasg, a Mair gwraig Cleopas, a safai wrth y Groes, fel ei wraig. Dyfroedd dyfnion yw’r rhain, a gwyddai Gilbert, Wilson a Blackett hynny; gosodasant eu rhesymau o Roeg yr Efengylau a gofyn yn unig iddynt gael eu pwyso.[[cite:" + _K + "hk18]]",
    "## Y Plentyn a Ddygwyd i Brydain",
    "Yma mae dau hanner yr hanes yn cyfarfod. Daeth Mair gwraig Cleopas i Brydain gyda chwmni Joseff o Arimathea. Os daeth hi’n wraig ifanc, gyda phlentyn eisoes efallai, byddai ei merch yn wyres i’r Forwyn Fair, a byddai wedi tyfu ymhlith y Brythoniaid, yn Essyllwg yn ne-ddwyrain Cymru, lle deil traddodiad Cymru y sefydlwyd côr cyntaf y ffydd yn Llanilltud. Pan ddygwyd Caradog i Rufain gyda’i deulu, dadleuai’r awduron, dygwyd hithau hefyd, a mabwysiadodd Clawdius hi a’i rhoi’n wraig i Weirydd i selio’r heddwch. Anna oedd y ferch honno.[[cite:" + _K + "hk18]]",
    "!! place-llanilltud",
    "Ac felly, casglodd Gilbert, Wilson a Blackett, nid cwpan yn unig oedd y Greal Sanctaidd a ddug Joseff i Brydain. Y wraig a safodd wrth y Groes ydoedd, a helpodd i gladdu corff Iesu, ac a gariodd ynddi’r Gwaed Sanctaidd i wlad newydd. Daeth y Sang Real, y gwaed brenhinol, i Gymru mewn mam a’i phlentyn.[[cite:" + _K + "hk18]]",
    "## Efalac ac Ynys Sarras",
    "Cadwodd llyfr Cymraeg y Greal gof am yr un teulu, credai’r awduron. Mae Y Seint Greal, a droswyd i’r Gymraeg o’r Ffrangeg tua 1400, yn adrodd sut y cychwynnodd Joseff o Arimathea o Jerwsalem gyda’i dylwyth a dod i ynys o’r enw Sarram, yr oedd ei brenin Efalac yn rhyfela yn erbyn Tolomeus; sut y dysgodd mab Joseff, y Joseff ieuengaf, y ffydd i’r brenin a gwneud iddo darian â chroes goch; a sut, wedi ei fuddugoliaeth, y bedyddiwyd Efalac a rhoi iddo’r enw Moradrins. Wedyn, pan garcharodd brenin creulon ym Mhrydain y ddau Joseff, croesodd Moradrins y môr i’w rhyddhau ac arhosodd gyda hwy weddill ei ddyddiau.[[cite:" + _K + "sg]]",
    "Darllenodd Gilbert, Wilson a Blackett yr ynys fel Cyprus, cartref Barnabas, a dinas Sarras fel Salamis, ei phorthladd mawr, lle trigai cymuned Iddewig fawr a lle dangosir bedd Barnabas hyd heddiw. Masnachai Joseff o Arimathea mewn metelau, medd yr hen lyfrau, ac âi copr Cyprus gyda thun Prydain i wneud efydd. Cymerasant Efalac i fod yn Aballach, ŵyr Anna yn yr achau, y mae ei enw hefyd yn hen enw Afallon, Afallach; a darllenasant Moradrins fel dau air Cymraeg, môr ac adref, y gŵr sy’n dod adref dros y môr.[[cite:" + _K + "hk18]] Adroddir holl hanes y darian, a Pheredur o linach Joseff, yn fy erthygl hir ar Joseff, a gellir darllen Y Seint Greal yn y Llyfrgell.",
    "## Plant Anna",
    "O Anna rhedodd y llinach drwy holl dai brenhinol y Brythoniaid. Mae’r cofnodion Cymraeg yn eglur, ysgrifennodd yr awduron, fod Cadog sant, Owain fab Hywel Dda a llawer o saint a brenhinoedd eraill yn disgyn o Feli ac Anna. Erbyn oes yr Ymerodres Elen, tywysoges Frythonig, roedd disgynyddion Anna’n niferus, ac felly roedd Elen a’i mab Custennin Fawr o’r Gwaed Sanctaidd eu hunain. Dyna, daliai Gilbert, Wilson a Blackett, pam y ceisiodd Elen y Wir Groes gyda’r fath ddefosiwn: iddi hi nid crair sanctaidd yn unig ydoedd ond trysor teuluol.[[cite:" + _K + "hk18]]",
    "Rhannai unrhyw un a allai olrhain llinach at Gustennin y Sang Real, ac roedd hynny’n cynnwys y ddau Frenin Arthur: Arthur I, mab Macsen Wledig, ac Arthur II, mab Meurig. Roedd marchogion y Greal a oedd o’r gwaed heb wybod hynny, yn y darlleniad hwn, yn gefndryd i’r brenin a wasanaethent.[[cite:" + _K + "hk18]]",
    "Cafodd hyd yn oed y Ffranciaid eu cyfran, dadleuai’r awduron, drwy Brydain ac nid drwy Fair Magdalen. Mae’r hen achau brenhinol yn cofnodi priodas yn 129 OC rhwng Marcomir brenin y Ffranciaid ac Athildis, merch y brenin Brythonig Coel, tad Lleurwg. O’r briodas honno, yn eu darlleniad hwy, y daeth brenhinoedd y Merofingiaid a, thrwy Siarl Martel, tŷ Siarlymaen. Dywedir i Dagobert II, yr olaf o’r Merofingiaid, astudio mewn ysgol fynachaidd ym Mhrydain.[[cite:" + _K + "hk18]]",
    "## Y Greal a’r Diffeithwch",
    "Mae’r bennod yn gorffen lle dechreuodd y llyfr, gydag Arthur II. Yn y rhamantau mae’r marchogion yn marchogaeth ar ôl y Greal i iacháu’r tir diffaith, ac mae’r ymchwil yn mynd â chymaint o’r goreuon fel mai prin y gall Arthur ennill ei frwydr olaf yng Nghamlan. I Gilbert, Wilson a Blackett dyna oedd siâp hanes go iawn: teyrnas wedi’i tharo, llinach sanctaidd a âi’n ôl at y Cristnogion cyntaf, a brenin y clymai ei waed ei hun ef wrth y Greal a geisiai ei farchogion.[[cite:" + _K + "hk18]]",
    "Ymhen amser, ysgrifenasant, unwyd y syniad o linach frenhinol â dawn bendith ac iachâd â phethau eraill: â maen yr athronydd yr alcemyddion, ac â’r garreg o’r nef a’r gomed, arwyddion nerth Duw. Ond yn ei chalon teulu oedd y Greal, a Phrydain oedd ei gartref.[[cite:" + _K + "hk18]]",
    "## Darllen Pellach",
    "The Holy Kingdom (Bantam, 1998) gan Adrian Gilbert, Alan Wilson a Baram Blackett yw’r llyfr; pennod 18 yw ffynhonnell y dudalen hon, ac mae tudalen agoriadol y gyfres hon, The Holy Kingdom, yn adrodd sut yr ysgrifennwyd y llyfr. Mae Buchedd Cadog, gyda’i dwy ach o Anna, yn Llyfrgell y wefan hon yn Lives of the Cambro-British Saints Rees o 1853, ac mae Y Seint Greal yno hefyd yn argraffiad Robert Williams o 1876. Argraffodd Egerton Phillimore achau Harley ac achau Coleg Iesu yn Y Cymmrodor yn 1887 a 1888. Mae Brut Peter Roberts o 1811 i’w ddarllen am ddim ar archive.org. Mae fy erthyglau hir ar Joseff o Arimathea, ar Weirydd, ar yr Ymerodres Elen ac ar Alan Wilson a Baram Blackett yn adrodd yr hanesion a dynn y bennod hon ynghyd.",
    "I mi, nid y ddadl yw’r peth mwyaf teimladwy yn y bennod hon ond y nodyn ar ymyl y ddalen. Arhosodd rhyw gopïwr yng Nghymru’r Oesoedd Canol, wrth gopïo achau ei frenhinoedd, i ysgrifennu mai merch ymerawdwr oedd Anna a pherthynas i’r Forwyn Fair, ac mae Buchedd Cadog yn dweud mai dyna a ddywedai’r dysgedigion. Cadwodd y Cymry’r cof hwnnw am fil o flynyddoedd, yn eu llyfrau eu hunain ac yn eu hiaith eu hunain. Mae Gilbert, Wilson a Blackett yn gadael i’r darllenydd farnu i ble mae’n arwain; rwy’n falch i Gymru ei gadw i’w farnu.",
]

STORY = dict(id="dynasty-of-the-holy-grail", era="britons", art="book", mins=12, figs={},
  people=["arthur", "beli-mawr", "cadog", "owain-ap-hywel", "caratacus", "gwladys", "helena", "lleurwg"],
  places=["llancarfan"],
  links=[("story-the-holy-kingdom.html", "The Holy Kingdom", "The Holy Kingdom"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("story-joseph.html", "Joseph of Arimathea comes to Britain", "Joseff o Arimathea yn dod i Brydain"),
         ("story-gweirydd.html", "Gweirydd (Arviragus)", "Gweirydd (Arviragus)"),
         ("story-caradog.html", "King Caradog", "Y Brenin Caradog"),
         ("story-empress-helen-true-cross.html", "Empress Helen and the True Cross", "Yr Ymerodres Elen a’r Wir Groes"),
         ("story-king-of-africa-lost-city.html", "The King of Africa and the Lost City", "Brenin Affrica a’r Ddinas Goll"),
         ("story-two-king-arthurs.html", "The Two King Arthurs", "Y Ddau Frenin Arthur"),
         ("person-beli-mawr.html", "Beli Mawr", "Beli Mawr"),
         ("library-lives-of-the-saints-cadog.html", "The Life of Cadog in the Library", "Buchedd Cadog yn y Llyfrgell"),
         ("library-seint-greal.html", "Y Seint Greal in the Library", "Y Seint Greal yn y Llyfrgell")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Gilbert, Wilson and Blackett on the family of the Grail: Anna, called kinswoman of the Virgin Mary in the Harleian pedigrees, the Life of Cadog and Jesus College MS 20, read as the emperor’s adopted daughter who married King Gweirydd, and the royal blood of Britain that ran from her through Cadog, Helen, Constantine and both King Arthurs.",
  sumCy="Gilbert, Wilson a Blackett ar deulu’r Greal: Anna, a elwir yn berthynas i’r Forwyn Fair yn achau Harley, Buchedd Cadog a Llawysgrif Coleg Iesu 20, wedi’i darllen fel merch fabwysiedig yr ymerawdwr a briododd y Brenin Gweirydd, a gwaed brenhinol Prydain a redai ohoni drwy Gadog, Elen, Custennin a’r ddau Frenin Arthur.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "dynasty-of-the-holy-grail": dict(cy_slug="llinach-y-greal-sanctaidd", picture="c:Glastonbury Thorn and Tor.jpg",
        related=["the-holy-kingdom", "joseph", "gweirydd", "king-of-africa-lost-city"],
        subjects=["arthur", "faith", "kings", "books"], dwb=[],
        refs=[(_B, "Adrian Gilbert, Alan Wilson and Baram Blackett", "The Holy Kingdom", "Bantam Press, 1998",
               "Chapter 18: the dynasty of the Holy Grail, from Anna to the kings of Britain.",
               "Pennod 18: llinach y Greal Sanctaidd, o Anna at frenhinoedd Prydain.", ""),
              (_O, "W. J. Rees (ed. and trans.)", "Lives of the Cambro-British Saints", "Llandovery, 1853",
               "The Life of Cadog, with the two genealogies that begin with Anna. Free to read in the Library.",
               "Buchedd Cadog, gyda’r ddwy ach sy’n dechrau gydag Anna. I’w darllen am ddim yn y Llyfrgell.", _REES),
              (_O, "Egerton Phillimore (ed.)", "The Annales Cambriae and Old-Welsh Genealogies from Harleian MS. 3859", "Y Cymmrodor 9, 1888",
               "The oldest Welsh pedigrees, with Anna ‘consobrina’ of the Virgin Mary.",
               "Yr achau Cymraeg hynaf, gydag Anna ‘consobrina’ y Forwyn Fair.", ""),
              (_O, "Egerton Phillimore (ed.)", "Pedigrees from Jesus College MS. 20", "Y Cymmrodor 8, 1887",
               "The note that Anna was the daughter of the emperor of Rome.",
               "Y nodyn mai merch ymerawdwr Rhufain oedd Anna.", ""),
              (_O, "Peter Roberts (trans.)", "The Chronicle of the Kings of Britain (Brut Tysilio)", "London, 1811",
               "The marriage of Gweirydd to the daughter of Claudius. Free to read.",
               "Priodas Gweirydd â merch Clawdius. I’w ddarllen am ddim.", _TYS),
              (_O, "Robert Williams (ed. and trans.)", "Y Seint Greal", "London, 1876",
               "The Welsh book of the Grail, with Evalac, Moradrins and the two Josephs. Free to read in the Library.",
               "Llyfr Cymraeg y Greal, gydag Efalac, Moradrins a’r ddau Joseff. I’w ddarllen am ddim yn y Llyfrgell.", _SG)]),
}
