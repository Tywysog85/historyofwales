"""The Stone of Brutus, a ten-minute long read
(story-stone-of-brutus.html, /en/long-reads/stone-of-brutus, /cy/erthyglau/maen-brutus).
One of the long reads from Ifan's books (src/kings_before_rome.py reads bk_*.py), 7 December 2026: The Holy Kingdom, item 79b.

Read for this page: Adrian Gilbert, Alan Wilson and Baram Blackett, The Holy Kingdom (Bantam, 1998), appendix 1,
'The Stone of Brutus' (COPYRIGHT: facts only, in my own words, credited; it quotes Merrifield, The Roman City of
London, and the 1928 Royal Commission volume on London, which I give only as facts, through the book); John Stow, A Survey of
London (1598/1603), ed. C. L. Kingsford (Oxford, 1908), vol. I, pp. 25 and 224-5, quoted; Brut Tysilio, trans. Peter
Roberts (1811), p. 30, quoted; Shakespeare, Henry VI Part 2, act 4, scene 6, quoted; for Catrin Glyndwr at St Swithin's,
BBC News (2003) and Parks & Gardens UK.
Not repeated here (linked instead): Brutus (long-reads/brutus), the Totnes stone and New Troy in E. O. Gordon
(long-reads/eo-gordon-prehistoric-london), Lludd, Catrin Glyndwr, Gwladus Ddu.
House rules (EDITORIAL.md): Brutus told proudly as the Welsh Brut tells, never doubted; voice "I"; Brutus never called anything but a king.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_TYS = "https://archive.org/details/chronicleofkings00tysiuoft"
_STOW = "https://archive.org/details/surveylondon01stowuoft"
_FOLGER = "https://www.folger.edu/explore/shakespeares-works/henry-vi-part-2/read/4/6/"
_BBC = "https://news.bbc.co.uk/1/hi/wales/mid/3077859.stm"
_PG = "https://www.parksandgardens.org/places/st-swithins-church-garden"

_K = "bk-stone-of-brutus-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("hk", "Gilbert, Wilson and Blackett, The Holy Kingdom, app. 1", "Gilbert, Wilson a Blackett, The Holy Kingdom, atod. 1",
         "The Holy Kingdom, appendix 1: The Stone of Brutus",
         "Adrian Gilbert, Alan Wilson and Baram Blackett (Bantam, 1998), in my own words",
         "Adrian Gilbert, Alan Wilson a Baram Blackett (Bantam, 1998), yn fy ngeiriau fy hun",
         "Jack Cade’s rising of 1450, with at one time some 40,000 men, and his striking of the London or Brutus Stone with his sword; Gilbert’s visits to the stone in Cannon Street and to the Museum of London; the bronze plaque (moved in 1742 to the north side of the street, built into the wall of St Swithin’s in 1798, the church demolished in 1962; ‘Londenstane’ named in 1188); oaths sworn on stones, Jacob’s pillow, Welsh oaths on an ancestor’s grave, the Stone of Scone; Cade’s claim to the Mortimer line and the Mortimers’ descent from Llywelyn the Great; Sir Edmund Mortimer’s marriage to Glyndŵr’s daughter in 1402; Merrifield’s Roman City of London: the stone of Clipsham limestone, only its rounded top preserved, the rest perhaps still under the road; Camden’s Roman milestone; Grimes’s dig of 1960–1 at St Swithin’s, with a burnt layer and a Roman road; the Royal Commission’s London volume of 1928; a wall 20 to 22 feet thick found at Bush Lane in 1840–1, more than 15 feet deep; the authors’ reading of the stone as the covenant stone and centre-stone of Brutus’s New Troy, and their wish to see its buried base raised.",
         "Gwrthryfel Jack Cade yn 1450, gyda rhyw 40,000 o wŷr ar un adeg, a’i daro ar Garreg Llundain neu Faen Brutus â’i gleddyf; ymweliadau Gilbert â’r maen yn Cannon Street ac ag Amgueddfa Llundain; y plac efydd (symud y maen yn 1742 i ochr ogleddol y stryd, ei osod ym mur San Swithin yn 1798, dymchwel yr eglwys yn 1962; enwi ‘Londenstane’ yn 1188); llwon ar feini, gobennydd Jacob, llwon Cymreig ar fedd hynafiad, Maen Scone; hawl Cade i linach Mortimer a disgyniad y Mortimeriaid o Lywelyn Fawr; priodas Syr Edmwnd Mortimer â merch Glyndŵr yn 1402; Roman City of London Merrifield: maen o galchfaen Clipsham, dim ond ei ben crwn ar gadw, a’r gweddill efallai dan y ffordd o hyd; carreg filltir Rufeinig Camden; cloddiad Grimes yn 1960–1 yn San Swithin, gyda haen losg a ffordd Rufeinig; cyfrol y Comisiwn Brenhinol ar Lundain, 1928; mur 20 i 22 troedfedd o drwch a gafwyd yn Bush Lane yn 1840–1, dros 15 troedfedd o ddyfnder; darlleniad yr awduron o’r maen fel maen cyfamod a maen canol Troea Newydd Brutus, a’u dymuniad i weld codi ei fôn claddedig.",
         ""),
    _src("tys", "Brut Tysilio, p. 30", "Brut Tysilio, t. 30",
         "The Chronicle of the Kings of Britain: Brutus founds New Troy",
         "Peter Roberts (trans.), The Chronicle of the Kings of Britain (London, 1811)", "Peter Roberts (cyf.), The Chronicle of the Kings of Britain (Llundain, 1811)",
         "‘Brutus wished to build a city, and went along the coast in search of a proper situation, till he came to the Thames; and, having found one on this river, he built a city, and called it, Troia Newydd, (New Troy) a name it long retained; but which was afterwards corrupted into Troynovant, and afterwards changed into Caer-Ludd, (Lud’s Town) by Ludd the son of Beli the Great’, who ‘fortified it strongly’.",
         "Mynnai Brutus godi dinas, ac aeth ar hyd yr arfordir i chwilio am le cymwys nes dod at afon Tafwys; ac wedi cael un ar yr afon hon cododd ddinas a’i galw’n Droia Newydd, enw a gadwodd yn hir, ond a lygrwyd wedyn yn Troynovant, ac a newidiwyd wedyn yn Gaer Ludd gan Ludd fab Beli Mawr, a’i cadarnhaodd yn gryf.",
         _TYS),
    _src("tys2", "Brut Tysilio, pp. 66–72", "Brut Tysilio, tt. 66–72",
         "The Chronicle of the Kings of Britain: Lludd son of Beli",
         "Peter Roberts (trans.), The Chronicle of the Kings of Britain (London, 1811)", "Peter Roberts (cyf.), The Chronicle of the Kings of Britain (Llundain, 1811)",
         "Lludd, eldest son of Beli Mawr, ‘Making London his principal residence, he completely built up the walls, built magnificent houses in the city, and set out extensive grounds around it’, and called it Caer-Ludd; to end the second plague he ‘ordered the island to be measured in length and breadth, and the center was found to be in Oxford’; when he died ‘he was buried near the gate called in Welsh, Porth Lludd, and in English, Ludgate’.",
         "Gwnaeth Lludd, mab hynaf Beli Mawr, Lundain yn brif gartref iddo, cododd ei muriau’n llwyr, codi tai gwych yn y ddinas a gosod tiroedd eang o’i chwmpas, a’i galw’n Gaer Ludd; i roi terfyn ar yr ail ormes mesurodd yr ynys ar ei hyd a’i lled, a chafwyd ei chanol yn Rhydychen; pan fu farw fe’i claddwyd ger y porth a elwir yn Gymraeg Porth Lludd ac yn Saesneg Ludgate.",
         _TYS),
    _src("usk", "Adam of Usk, Chronicon", "Adam o Frynbuga, Chronicon",
         "Chronicon Adae de Usk, AD 1377–1421, under the year 1401",
         "Adam of Usk, ed. and trans. E. Maunde Thompson (London, 1904)", "Adam o Frynbuga, gol. a chyf. E. Maunde Thompson (Llundain, 1904)",
         "Adam copied the letters Owain Glyndŵr sent from north Wales in November 1401 by way of Ireland; to the King of Scotland Owain wrote that they were kinsmen, both descended from Brutus, the Scottish king from Albanact and he from Camber, and asked for soldiers.",
         "Copïodd Adam y llythyrau a anfonodd Owain Glyndŵr o ogledd Cymru yn Nhachwedd 1401 drwy Iwerddon; at Frenin yr Alban ysgrifennodd Owain eu bod yn geraint, ill dau’n ddisgynyddion Brutus, brenin yr Alban o Albanact ac yntau o Gamber, a gofynnodd am filwyr.",
         "https://archive.org/details/chroniconadaedeu00adamuoft"),
    _src("stow", "Stow, Survey of London", "Stow, Survey of London",
         "A Survey of London, reprinted from the text of 1603",
         "John Stow, ed. C. L. Kingsford (Oxford, 1908), vol. I, pp. 25 and 224–5", "John Stow, gol. C. L. Kingsford (Rhydychen, 1908), cyf. I, tt. 25 a 224–5",
         "In Walbrook ward: ‘On the south side of this high street, near unto the channel, is pitched upright a great stone called London stone, fixed in the ground very deep, fastened with bars of iron, and otherwise so strongly set, that if carts do run against it through negligence, the wheels be broken, and the stone itself unshaken. The cause why this stone was there set, the time when, or other memory hereof, is none’; it is named in a gospel book given to Christ Church, Canterbury, by King Athelstan; a fire of 1135 began in the house of Ailward near London stone; west of it is Walbrook corner; and of London Bridge: in 1450 Jack Cade and the rebels of Kent entered the city by the bridge, and ‘he strake his sword on London stone’. Spelling modernised.",
         "Yn ward Walbrook: ar ochr ddeheuol y stryd fawr, ger y sianel, safai maen mawr a elwid London stone, wedi’i osod yn ddwfn iawn yn y ddaear, wedi’i glymu â barrau haearn, mor gadarn fel y torrai olwynion trol a redai yn ei erbyn heb i’r maen ei hun symud; nid oedd cof pam na phryd y’i gosodwyd yno; fe’i henwir mewn llyfr efengylau a roes y Brenin Athelstan i Eglwys Crist, Caergaint; dechreuodd tân 1135 yn nhŷ Ailward ger y maen; i’r gorllewin mae cornel Walbrook; ac am Bont Llundain: yn 1450 daeth Jack Cade a gwrthryfelwyr Caint i’r ddinas dros y bont, ac fe drawodd ei gleddyf ar London stone.",
         _STOW),
    _src("shak", "Shakespeare, Henry VI Part 2, 4.6", "Shakespeare, Henry VI Part 2, 4.6",
         "The Second Part of Henry the Sixth, act 4, scene 6",
         "William Shakespeare (first printed 1594; Folger Shakespeare Library online)", "William Shakespeare (argraffwyd gyntaf 1594; Folger Shakespeare Library ar-lein)",
         "Cade enters London and strikes his staff on London Stone: ‘Now is Mortimer lord of this city! And here, sitting upon London Stone, I charge and command …’",
         "Daw Cade i Lundain a tharo ei ffon ar Garreg Llundain: ‘Now is Mortimer lord of this city! And here, sitting upon London Stone, I charge and command …’",
         _FOLGER),
    _src("bbc", "BBC News, 2003", "BBC News, 2003",
         "Glyndwr daughter’s expo opens",
         "BBC News, Wales, 18 July 2003", "BBC News, Cymru, 18 Gorffennaf 2003",
         "Catrin Glyndŵr was captured with her children at Harlech in 1409 and spent four years in the Tower of London; she was buried with her children at St Swithin’s church in London, the only known resting place of a member of Glyndŵr’s family; a ten-foot sculpture of Gelligaer bluestone to her was unveiled by Siân Phillips in 2001 where St Swithin’s churchyard had been.",
         "Daliwyd Catrin Glyndŵr gyda’i phlant yn Harlech yn 1409 a bu bedair blynedd yn Nhŵr Llundain; fe’i claddwyd gyda’i phlant yn eglwys San Swithin yn Llundain, yr unig fan claddu hysbys i un o deulu Glyndŵr; dadorchuddiwyd cerflun deg troedfedd o garreg las Gelligaer iddi gan Siân Phillips yn 2001 lle bu mynwent San Swithin.",
         _BBC),
    _src("pg", "Parks & Gardens UK", "Parks & Gardens UK",
         "St Swithin’s Church Garden, Greater London",
         "Parks & Gardens UK, contributed by the London Parks and Gardens Trust", "Parks & Gardens UK, cyfraniad Ymddiriedolaeth Parciau a Gerddi Llundain",
         "Catrin Glyndŵr was among those buried at St Swithin’s; a memorial to her, and to the suffering of all women and children in war, stands in the former churchyard, now a raised public garden; Wren’s church was pulled down after the bombing of the Second World War.",
         "Roedd Catrin Glyndŵr ymhlith y rhai a gladdwyd yn San Swithin; saif cofeb iddi, ac i ddioddefaint pob gwraig a phlentyn mewn rhyfel, yn yr hen fynwent, sydd heddiw’n ardd gyhoeddus uchel; tynnwyd eglwys Wren i lawr wedi bomio’r Ail Ryfel Byd.",
         _PG),
])


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


TITLE = "The Stone of Brutus"
TITLE_CY = "Maen Brutus"

P_EN = [
    "On Cannon Street in the City of London, across the road from the railway station, a block of pale limestone sits in a small niche behind a grille. Thousands walk past it every day without a glance. It is London Stone, and in the summer of 1450 a rebel captain named Jack Cade rode up to it at the head of an army and struck it with his sword, to tell the city that a new lord had come." + _c("stow", "hk"),
    "Adrian Gilbert, Alan Wilson and Baram Blackett tell the story of that stone in the first appendix of their book The Holy Kingdom (1998), and they give it another name: the Stone of Brutus. This page follows them in my own words, and sets beside them the old London historian John Stow and the Welsh Brut, which tells who first built a city on that ground." + _c("hk", "tys"),
    "|| What | London Stone, a block of limestone on Cannon Street, London",
    "|| The stone | Clipsham limestone shaped by masons; only its rounded top is kept, the base perhaps still under the road",
    "|| First named | ‘Londenstane’ by the twelfth century; Stow found it named in a gospel book of King Athelstan",
    "|| In 1450 | Jack Cade, calling himself Mortimer, struck it with his sword",
    "|| The city | Troia Newydd, New Troy, built by Brutus on the Thames, in the Welsh Brut",
    "|| Beside it | St Swithin’s churchyard, resting place of Catrin daughter of Owain Glyndŵr",
    "|| How we know | Recorded: John Stow (1598) and the London surveys; early chronicle: Brut Tysilio",
    "## New Troy on the Thames",
    "The Welsh Brut begins the story of London long before Rome. When Brutus had led the Trojans to Britain and shared out the island, it says, he wished to build a city, ‘and went along the coast in search of a proper situation, till he came to the Thames; and, having found one on this river, he built a city, and called it, Troia Newydd, (New Troy) a name it long retained’." + _c("tys"),
    "Later the name was worn down into Troynovant, and later still, the Brut says, it was changed to Caer Ludd by Lludd son of Beli the Great, who ‘fortified it strongly’ and whose name lives on in Ludgate. I tell the story of Brutus himself, and of King Lludd, on their own pages, and the Totnes stone where Brutus first stepped ashore on my page about E. O. Gordon’s Prehistoric London." + _c("tys"),
    "The Brut gives Lludd’s London a fine picture. ‘Making London his principal residence, he completely built up the walls, built magnificent houses in the city, and set out extensive grounds around it’, and made it, it says, finer than any city then known. When he died, ‘he was buried near the gate called in Welsh, Porth Lludd, and in English, Ludgate’." + _c("tys2"),
    "So when the Cymry and the old chroniclers looked at London, they saw a city of the Britons, founded by the first king of the island and rebuilt by one of his heirs. Gilbert, Wilson and Blackett asked a simple question. If Brutus founded a city on the Thames, would he not have set up a stone there to mark it?" + _c("hk"),
    "!! trea-red-book",
    "## A Great Stone in Candlewick Street",
    "John Stow, the tallow-chandler’s son who walked every street of London and wrote its history in 1598, saw London Stone standing in its first place, on the south side of the old Candlewick Street, which is now Cannon Street. He wrote that it was ‘pitched upright a great stone called London stone, fixed in the ground very deep, fastened with bars of iron, and otherwise so strongly set, that if carts do run against it through negligence, the wheels be broken, and the stone itself unshaken’." + _c("stow"),
    "Stow could find no beginning for it. ‘The cause why this stone was there set, the time when, or other memory hereof, is none,’ he wrote, but it had stood there since before the Conquest: a gospel book that King Athelstan gave to Christ Church in Canterbury, in the tenth century, named lands in London lying near London Stone. In 1135, he added, a great fire began in a house near the stone and burned half the city." + _c("stow"),
    "Some, Stow says, thought the stone marked the middle of the city, some that debts were paid at it, and some that a man named after it had set it up. He thought it more likely that the man took his name from the stone. By the twelfth century a family of the city were already called ‘de Londenstane’, of London Stone, and one of them was the first mayor of London." + _c("stow", "hk"),
    "## A City Older Than Rome",
    "Gilbert went to the Museum of London to learn more, and found the story told there as if London began with Rome. The Trinovantes, the Britons of this country, were shown as dwellers in huts of wattle and daub, though the same museum held their fine ironwork, and the Britons of the south-east struck their own coins. Of Trinovantum, New Troy and Brutus there was not a word, and of London Stone nothing at all." + _c("hk"),
    "Yet the old writers knew better, Gilbert, Wilson and Blackett point out. Nennius, the Welsh historian of the ninth century, says that Julius Caesar fought a great battle near the place called Trinovantum. And Tacitus, writing of the year AD 60, only seventeen years after Claudius landed, describes London not as a Roman foundation but as a busy town already crowded with merchants and their goods. A city does not grow so great in seventeen years from nothing." + _c("hk"),
    "The Londoners themselves remembered. Gilbert, Wilson and Blackett print a verse of the seventeenth century in which the city speaks in its own voice: ‘New Troy my name: when first my fame begun / By Trojan Brute’, who placed it on the Thames, until Lud, ‘my Lord, my King and Lover dear’, enlarged its bounds and gave it the name of London." + _c("hk"),
    "## Jack Cade Strikes the Stone",
    "In June 1450 the men of Kent rose against the misrule of King Henry VI’s ministers. Gilbert, Wilson and Blackett tell how their army grew at one time to some forty thousand men, under a captain called Jack Cade. In early July they crossed London Bridge into the city, and Stow records what their captain did there: ‘he strake his sword on London stone’." + _c("hk", "stow"),
    "Cade did not call himself Cade. He took the name John Mortimer, and claimed the blood of the Mortimers, earls of March, the family whose last earl, Edmund, had died in 1425 and whose right to the crown passed to Richard, Duke of York. Shakespeare, a century and a half later, gave Cade the words that every London playgoer came to know, as he struck the stone: ‘Now is Mortimer lord of this city!’" + _c("hk", "shak"),
    "Why strike a stone? Gilbert, Wilson and Blackett point to an old custom of swearing on stones. Jacob set up the stone he had slept on as a witness to his covenant with God; the kings of Britain were still crowned seated over the Stone of Scone; and in Wales, they write, a man would take his oath on the grave of a great forefather, or on his memorial stone. To strike London Stone was to call on the founder of the city as witness to Cade’s claim." + _c("hk"),
    "## The Blood of Llywelyn",
    "The claim Cade chose had a Welsh root. Gwladus Ddu, daughter of Llywelyn the Great, married Ralph Mortimer of Wigmore in 1230, and through her son Roger the blood of the princes of Gwynedd ran down the Mortimer line into the house of York. A Mortimer heir, Gilbert, Wilson and Blackett point out, carried the line of Llywelyn, and through him, in Welsh eyes, the line of the old kings of the Britons back to Brutus himself." + _c("hk"),
    "Their own surmise goes further. Sir Edmund Mortimer, taken prisoner in 1402, went over to Owain Glyndŵr and married his daughter Catrin that same year. They wonder whether Cade could have been a hidden Mortimer of that family, and whether the Welsh poet Siôn Cent, John of Kent, belongs to the same story. No record settles it, but it would explain why a captain of Kent should reach for the name of Mortimer, and for the stone of Brutus." + _c("hk"),
    "Wilson even offered a Welsh reading of the name Cade. In Cymraeg, caead means a lid or a covering, something closed over, and a captain who was really a Mortimer in hiding might well have been known by such a name. It is the kind of clue the three authors loved: a Welsh word lying quietly under an English story." + _c("hk"),
    "Half a century before Cade, a Welsh prince had already called on Brutus in his own cause. In November 1401 Owain Glyndŵr wrote to the King of Scotland that the two of them were kinsmen, both descended from the sons of Brutus, the Scottish king from Albanact and Owain himself from Camber, and asked him for soldiers. To the Cymry of Cade’s day, Brutus was not a name from an old book but the forefather of living princes." + _c("usk"),
    "Cade’s rising did not last. His men were driven from the bridge, he was hunted down, and he died of his wounds in July 1450. But the claim he struck into the stone did not die with him. Within eleven years the Mortimer heir, Edward of York, whose father’s mother was Anne Mortimer and who was so a descendant of Gwladus Ddu, was crowned Edward IV, and the Welsh poets hailed him as the heir of Llywelyn." + _c("hk"),
    "!! person-owain-glyndwr",
    "## What Lies Under Cannon Street",
    "Gilbert’s own first search for the stone took him an hour. He came up from the Underground at Cannon Street with an old map of medieval London in his hand, which knew nothing of the railway station, and walked up and down before he found it across the road: much smaller than he had expected, behind an iron grille and a pane of dirty glass, deep in the wall of a bank." + _c("hk"),
    "In the centuries after Stow the stone was moved, and made smaller. In 1742 it was taken from the south side of the street to the north, and in 1798 it was set into the south wall of St Swithin’s church, where Gilbert found a bronze plaque telling its story. The church was gutted by bombs in the Second World War and pulled down in 1962, and the stone was built into the front of the new office block on the site." + _c("hk", "pg"),
    "What survives above ground, the London archaeologist Ralph Merrifield wrote, is only the rounded top of the stone, of Clipsham limestone, shaped by masons and worn with two grooves. The great block that Stow saw fixed with iron bars was cut down when Cannon Street was widened, and its base may still lie buried under the middle of the road. William Camden, in the time of Elizabeth I, thought it the central milestone of Roman Britain, from which all distances were measured." + _c("hk"),
    "Gilbert noticed how easily the older accounts mislead. The Royal Commission’s London volume of 1928 says the stone was moved and set in the church wall, and a reader would think the small block was all there is. Merrifield’s account shows that it is only the cap, cut off in 1742 when the street was widened, and that the body of a stone which Stow saw fastened with iron is very likely still in the ground." + _c("hk"),
    "When Professor W. F. Grimes dug on the site of St Swithin’s in 1960 and 1961, he found a Roman road beside the stone and, beneath a later Roman building, a burnt layer. Gilbert asks whether that burning could be the great fire of London in the war of Boudica, about AD 60, and whether the timber building beneath it was older than Rome." + _c("hk"),
    "A few yards to the south, by what is now the station, the sewer diggers of 1840 and 1841 found a wall twenty to twenty-two feet thick, built of flint and ragstone, running across Bush Lane and going down more than fifteen feet without reaching its foot. Such a wall, Gilbert writes, could only belong to a citadel or a city wall, and he wonders whether it was part of New Troy, raised by Brutus and rebuilt by Lludd, waiting under the streets to be found." + _c("hk"),
    "## The Centre-Stone of New Troy",
    "Gilbert, Wilson and Blackett read the stone as the first monument of the city. Brutus and his people, the Welsh Brut tells, came through great dangers to a new land, and a people of deep faith, as they were, would have set up a stone to mark their covenant with God and their safe arrival, as the Irish kept the Lia Fáil, their stone of destiny." + _c("hk", "tys"),
    "Such a stone would stand at the centre of the new city, the navel of the kingdom, and all roads would be measured from it. In that sense, they say, Camden was right to call it the central milestone. Its first meaning would have faded after the English took London, but the Londoners of the Middle Ages still treated it with awe, which is why Cade chose it. The authors end with a plea: lift the base of the stone from under the road, join it to its top, and look for writing on it." + _c("hk"),
    "The kings of the Brut cared about centres. When Lludd had to find the middle of his kingdom to end one of the plagues that troubled it, the Welsh Brut says, he ‘ordered the island to be measured in length and breadth, and the center was found to be in Oxford’. A people who measured their island to find its heart would surely mark the heart of their chief city too." + _c("tys2", "hk"),
    "## Catrin by the Stone",
    "There is one more Welsh thread in this corner of the city. In the churchyard of St Swithin’s, a few steps from London Stone, lies Catrin, daughter of Owain Glyndŵr, wife of that same Sir Edmund Mortimer. She was taken at Harlech in 1409 and died in London with her children about four years later, and she is the only member of Glyndŵr’s family whose resting place is known." + _c("bbc", "pg"),
    "The old churchyard is a small raised garden now. In 2001 the actress Siân Phillips unveiled there a sculpture of Gelligaer bluestone, ten feet high, to Catrin’s memory, dedicated also to all women and children who suffer in war. A short walk to the west, by Stow’s account, was Walbrook corner, and the Walbrook is the stream the Welsh Brut calls Nant Gallgwn, where the men of Gwynedd won London back for the Britons in the days of Carausius." + _c("bbc", "stow"),
    "## Reading More",
    "Gilbert, Wilson and Blackett tell this story in appendix 1 of The Holy Kingdom (Bantam, 1998). John Stow’s Survey of London, in C. L. Kingsford’s edition of 1908, and Peter Roberts’s Brut Tysilio of 1811 are free to read online, and so is the scene of Cade at London Stone in Henry VI Part 2. My pages on Brutus, on Lludd, on Catrin Glyndŵr and on Gwladus Ddu carry the threads on." + _c("hk", "stow", "tys", "shak"),
    "London Stone is the most Welsh thing in the City of London. It stands in a city that the Welsh Brut says was founded by the first king of the Britons, rebuilt by Lludd and won back by the men of Gwynedd, within sight of Catrin Glyndŵr’s grave. Next time I am in Cannon Street I will stop at the grille, and think of Brutus coming up the Thames to build his New Troy.",
]

P_CY = [
    "Ar Cannon Street yn Ninas Llundain, ar draws y ffordd o’r orsaf, mae talp o galchfaen golau mewn cilfach fach y tu ôl i gratin. Mae miloedd yn cerdded heibio iddo bob dydd heb edrych. Carreg Llundain yw hi, ac yn haf 1450 marchogodd capten gwrthryfelwyr o’r enw Jack Cade ati ar ben byddin a’i tharo â’i gleddyf, i ddweud wrth y ddinas fod arglwydd newydd wedi dod." + _c("stow", "hk"),
    "Mae Adrian Gilbert, Alan Wilson a Baram Blackett yn adrodd hanes y maen hwnnw yn atodiad cyntaf eu llyfr The Holy Kingdom (1998), ac maent yn rhoi enw arall arno: Maen Brutus. Mae’r dudalen hon yn eu dilyn yn fy ngeiriau fy hun, ac yn gosod wrth eu hochr hen hanesydd Llundain John Stow a’r Brut Cymreig, sy’n dweud pwy a gododd ddinas gyntaf ar y tir hwnnw." + _c("hk", "tys"),
    "|| Beth | Carreg Llundain, talp o galchfaen ar Cannon Street, Llundain",
    "|| Y maen | Calchfaen Clipsham wedi’i naddu gan seiri; dim ond ei ben crwn sydd ar gadw, a’r bôn efallai dan y ffordd o hyd",
    "|| Enwyd gyntaf | ‘Londenstane’ erbyn y ddeuddegfed ganrif; cafodd Stow ei enw mewn llyfr efengylau’r Brenin Athelstan",
    "|| Yn 1450 | Trawodd Jack Cade, a alwai ei hun yn Mortimer, ef â’i gleddyf",
    "|| Y ddinas | Troia Newydd, a gododd Brutus ar afon Tafwys, yn y Brut Cymreig",
    "|| Wrth ei ymyl | Mynwent San Swithin, gorffwysfa Catrin ferch Owain Glyndŵr",
    "|| Sut y gwyddom | Wedi’i gofnodi: John Stow (1598) ac arolygon Llundain; cronicl cynnar: Brut Tysilio",
    "## Troia Newydd ar Afon Tafwys",
    "Mae’r Brut Cymreig yn dechrau hanes Llundain ymhell cyn Rhufain. Wedi i Frutus arwain y Troeaid i Brydain a rhannu’r ynys, medd, mynnai godi dinas, ac aeth ar hyd yr arfordir i chwilio am le cymwys nes dod at afon Tafwys; ac wedi cael un ar yr afon hon, cododd ddinas a’i galw’n Droia Newydd, enw a gadwodd yn hir." + _c("tys"),
    "Yn ddiweddarach treuliwyd yr enw yn Troynovant, ac yn ddiweddarach eto, medd y Brut, newidiwyd ef yn Gaer Ludd gan Ludd fab Beli Mawr, a’i cadarnhaodd yn gryf ac y mae ei enw’n fyw yn Ludgate. Rwy’n adrodd hanes Brutus ei hun, a’r Brenin Lludd, ar eu tudalennau eu hunain, a maen Totnes lle camodd Brutus i’r lan gyntaf ar fy nhudalen am Prehistoric London E. O. Gordon." + _c("tys"),
    "Mae’r Brut yn rhoi darlun hardd o Lundain Lludd. Gwnaeth hi’n brif gartref iddo, cododd ei muriau’n llwyr, cododd dai gwych yn y ddinas a gosod tiroedd eang o’i chwmpas, a’i gwneud, medd, yn harddach nag unrhyw ddinas a wyddid bryd hynny. Pan fu farw, fe’i claddwyd ger y porth a elwir yn Gymraeg Porth Lludd ac yn Saesneg Ludgate." + _c("tys2"),
    "Felly pan edrychai’r Cymry a’r hen groniclwyr ar Lundain, gwelent ddinas y Brythoniaid, a sefydlwyd gan frenin cyntaf yr ynys ac a ailgodwyd gan un o’i etifeddion. Gofynnodd Gilbert, Wilson a Blackett gwestiwn syml. Os sefydlodd Brutus ddinas ar afon Tafwys, oni fyddai wedi codi maen yno i’w nodi?" + _c("hk"),
    "!! trea-red-book",
    "## Maen Mawr yn Candlewick Street",
    "Gwelodd John Stow, mab y canhwyllwr gwêr a gerddodd bob stryd yn Llundain ac a ysgrifennodd ei hanes yn 1598, Garreg Llundain yn sefyll yn ei lle cyntaf, ar ochr ddeheuol hen Candlewick Street, sef Cannon Street heddiw. Ysgrifennodd ei fod yn faen mawr yn sefyll ar ei draed, wedi’i osod yn ddwfn iawn yn y ddaear a’i glymu â barrau haearn, mor gadarn fel y torrai olwynion trol a redai yn ei erbyn drwy esgeulustod, heb i’r maen ei hun symud." + _c("stow"),
    "Ni allai Stow gael hyd i’w ddechrau. Nid oedd cof, meddai, pam na phryd y’i gosodwyd yno, ond safai yno ers cyn y Goresgyniad: roedd llyfr efengylau a roes y Brenin Athelstan i Eglwys Crist yng Nghaergaint, yn y ddegfed ganrif, yn enwi tiroedd yn Llundain a orweddai ger Carreg Llundain. Yn 1135, ychwanegodd, dechreuodd tân mawr mewn tŷ ger y maen a llosgi hanner y ddinas." + _c("stow"),
    "Tybiai rhai, medd Stow, fod y maen yn nodi canol y ddinas, eraill mai yno y telid dyledion, ac eraill fod gŵr a enwyd ar ei ôl wedi’i godi. Credai ef ei bod yn fwy tebygol i’r gŵr gymryd ei enw oddi wrth y maen. Erbyn y ddeuddegfed ganrif roedd teulu yn y ddinas eisoes yn cael eu galw’n ‘de Londenstane’, o Garreg Llundain, ac un ohonynt oedd maer cyntaf Llundain." + _c("stow", "hk"),
    "## Dinas yn Hŷn na Rhufain",
    "Aeth Gilbert i Amgueddfa Llundain i ddysgu rhagor, a chael yr hanes yn cael ei adrodd yno fel petai Llundain wedi dechrau gyda Rhufain. Dangosid y Trinovantes, Brythoniaid y wlad hon, fel trigolion cytiau plethwaith a chlai, er bod yr un amgueddfa’n cadw eu gwaith haearn cain, ac er i Frythoniaid y de-ddwyrain daro eu darnau arian eu hunain. Am Trinovantum, Troia Newydd a Brutus nid oedd gair, ac am Garreg Llundain dim o gwbl." + _c("hk"),
    "Ac eto roedd yr hen awduron yn gwybod yn well, medd Gilbert, Wilson a Blackett. Dywed Nennius, hanesydd Cymreig y nawfed ganrif, i Iwl Cesar ymladd brwydr fawr ger y lle a elwir Trinovantum. A disgrifia Tacitus, wrth ysgrifennu am y flwyddyn 60 OC, dim ond dwy flynedd ar bymtheg wedi i Claudius lanio, Lundain nid fel sylfaen Rufeinig ond fel tref brysur a oedd eisoes yn llawn masnachwyr a’u nwyddau. Nid yw dinas yn tyfu mor fawr mewn dwy flynedd ar bymtheg o ddim." + _c("hk"),
    "Roedd y Llundeinwyr eu hunain yn cofio. Mae Gilbert, Wilson a Blackett yn argraffu pennill o’r ail ganrif ar bymtheg lle mae’r ddinas yn siarad â’i llais ei hun: ‘New Troy my name: when first my fame begun / By Trojan Brute’, a’i gosododd ar afon Tafwys, nes i Lud, ‘my Lord, my King and Lover dear’, helaethu ei therfynau a rhoi iddi enw Llundain." + _c("hk"),
    "## Jack Cade yn Taro’r Maen",
    "Ym Mehefin 1450 cododd gwŷr Caint yn erbyn camlywodraeth gweinidogion y Brenin Harri VI. Mae Gilbert, Wilson a Blackett yn adrodd sut y tyfodd eu byddin ar un adeg i ryw ddeugain mil o wŷr, dan gapten o’r enw Jack Cade. Ddechrau Gorffennaf croesasant Bont Llundain i’r ddinas, ac mae Stow yn cofnodi’r hyn a wnaeth eu capten yno: fe drawodd ei gleddyf ar Garreg Llundain." + _c("hk", "stow"),
    "Nid Cade a alwai ei hun. Cymerodd yr enw John Mortimer, a hawlio gwaed y Mortimeriaid, ieirll y Mers, y teulu y bu farw ei iarll olaf, Edmwnd, yn 1425 ac yr aeth ei hawl i’r goron i Risiart, Dug Iorc. Rhoes Shakespeare, ganrif a hanner yn ddiweddarach, i Cade y geiriau a ddaeth yn gyfarwydd i bob gwyliwr theatr yn Llundain, wrth iddo daro’r maen: ‘Now is Mortimer lord of this city!’" + _c("hk", "shak"),
    "Pam taro maen? Mae Gilbert, Wilson a Blackett yn cyfeirio at hen arfer o dyngu ar feini. Cododd Jacob y maen y bu’n cysgu arno yn dyst i’w gyfamod â Duw; coronid brenhinoedd Prydain o hyd yn eistedd uwchben Maen Scone; ac yng Nghymru, ysgrifennant, cymerai gŵr ei lw ar fedd hynafiad mawr, neu ar ei faen coffa. Taro Carreg Llundain oedd galw ar sylfaenydd y ddinas yn dyst i hawl Cade." + _c("hk"),
    "## Gwaed Llywelyn",
    "Roedd gwreiddyn Cymreig i’r hawl a ddewisodd Cade. Priododd Gwladus Ddu, merch Llywelyn Fawr, â Ralph Mortimer o Wigmore yn 1230, a thrwy ei mab Roger rhedodd gwaed tywysogion Gwynedd i lawr llinach Mortimer i dŷ Iorc. Roedd etifedd Mortimer, medd Gilbert, Wilson a Blackett, yn cario llinach Llywelyn, a thrwyddo ef, yng ngolwg y Cymry, linach hen frenhinoedd y Brythoniaid yn ôl at Frutus ei hun." + _c("hk"),
    "Mae eu tybiaeth hwy yn mynd ymhellach. Aeth Syr Edmwnd Mortimer, a ddaliwyd yn garcharor yn 1402, drosodd at Owain Glyndŵr a phriodi ei ferch Catrin yr un flwyddyn. Maent yn holi tybed a allai Cade fod yn Fortimer cudd o’r teulu hwnnw, ac a yw’r bardd Cymraeg Siôn Cent, John o Gaint, yn perthyn i’r un hanes. Nid oes cofnod sy’n penderfynu’r peth, ond byddai’n egluro pam yr estynnai capten o Gaint am enw Mortimer, ac am faen Brutus." + _c("hk"),
    "Cynigiodd Wilson hyd yn oed ddarlleniad Cymraeg o’r enw Cade. Yn Gymraeg mae caead yn golygu clawr neu orchudd, rhywbeth wedi’i gau drosto, a gallai capten a oedd mewn gwirionedd yn Fortimer cudd fod yn hysbys wrth enw felly. Dyma’r math o gliw a garai’r tri awdur: gair Cymraeg yn gorwedd yn dawel dan hanes Saesneg." + _c("hk"),
    "Hanner canrif cyn Cade, roedd tywysog o Gymro eisoes wedi galw ar Frutus yn ei achos ei hun. Yn Nhachwedd 1401 ysgrifennodd Owain Glyndŵr at Frenin yr Alban eu bod ill dau’n geraint, yn ddisgynyddion meibion Brutus, brenin yr Alban o Albanact ac Owain ei hun o Gamber, a gofynnodd iddo am filwyr. I Gymry oes Cade, nid enw o hen lyfr oedd Brutus ond cyndad tywysogion byw." + _c("usk"),
    "Ni pharhaodd gwrthryfel Cade. Gyrrwyd ei wŷr oddi ar y bont, fe’i hela, a bu farw o’i glwyfau yng Ngorffennaf 1450. Ond ni fu farw’r hawl a drawodd i’r maen gydag ef. O fewn un mlynedd ar ddeg coronwyd etifedd Mortimer, Edward o Iorc, yr oedd mam ei dad yn Anne Mortimer ac a oedd felly’n un o ddisgynyddion Gwladus Ddu, yn Edward IV, a chyfarchodd y beirdd Cymraeg ef fel etifedd Llywelyn." + _c("hk"),
    "!! person-owain-glyndwr",
    "## Beth Sydd Dan Cannon Street",
    "Cymerodd chwiliad cyntaf Gilbert am y maen awr iddo. Daeth i fyny o’r trên tanddaearol yn Cannon Street gyda hen fap o Lundain yr Oesoedd Canol yn ei law, nad oedd yn gwybod dim am yr orsaf, a cherddodd yn ôl ac ymlaen cyn ei gael ar draws y ffordd: yn llawer llai nag a ddisgwyliai, y tu ôl i gratin haearn a chwarel o wydr budr, yn ddwfn ym mur banc." + _c("hk"),
    "Yn y canrifoedd wedi Stow symudwyd y maen, a’i wneud yn llai. Yn 1742 aed ag ef o ochr ddeheuol y stryd i’r ochr ogleddol, ac yn 1798 gosodwyd ef ym mur deheuol eglwys San Swithin, lle cafodd Gilbert blac efydd yn adrodd ei hanes. Llosgwyd yr eglwys gan fomiau yn yr Ail Ryfel Byd a’i thynnu i lawr yn 1962, a gosodwyd y maen ym mlaen y swyddfeydd newydd ar y safle." + _c("hk", "pg"),
    "Yr hyn sy’n goroesi uwchben y ddaear, ysgrifennodd archaeolegydd Llundain Ralph Merrifield, yw pen crwn y maen yn unig, o galchfaen Clipsham, wedi’i naddu gan seiri ac â dwy rych wedi treulio ynddo. Torrwyd y talp mawr a welodd Stow wedi’i glymu â barrau haearn pan ledwyd Cannon Street, ac efallai fod ei fôn yn dal wedi’i gladdu dan ganol y ffordd. Credai William Camden, yn amser Elisabeth I, mai hwn oedd carreg filltir ganol Prydain Rufeinig, y mesurid pob pellter ohoni." + _c("hk"),
    "Sylwodd Gilbert mor hawdd y mae’r hen adroddiadau’n camarwain. Dywed cyfrol y Comisiwn Brenhinol ar Lundain yn 1928 i’r maen gael ei symud a’i osod ym mur yr eglwys, a byddai darllenydd yn meddwl mai’r talp bach yw’r cyfan sydd. Mae hanes Merrifield yn dangos mai’r cap yn unig ydyw, a dorrwyd yn 1742 pan ledwyd y stryd, a bod corff y maen a welodd Stow wedi’i glymu â haearn yn debyg iawn o fod yn y ddaear o hyd." + _c("hk"),
    "Pan gloddiodd yr Athro W. F. Grimes ar safle San Swithin yn 1960 a 1961, cafodd ffordd Rufeinig wrth ymyl y maen ac, o dan adeilad Rhufeinig diweddarach, haen losg. Mae Gilbert yn holi ai tân mawr Llundain yn rhyfel Buddug, tua 60 OC, oedd y llosgi hwnnw, ac a oedd yr adeilad pren odano’n hŷn na Rhufain." + _c("hk"),
    "Ychydig lathenni i’r de, ger yr hyn sy’n orsaf heddiw, cafodd cloddwyr carthffos 1840 a 1841 fur ugain i ddwy droedfedd ar hugain o drwch, o fflint a charreg Caint, yn croesi Bush Lane ac yn mynd i lawr dros bymtheg troedfedd heb gyrraedd ei waelod. Ni allai mur o’r fath, ysgrifenna Gilbert, berthyn i ddim ond caer neu fur dinas, ac mae’n holi tybed ai rhan o Droia Newydd ydoedd, a gododd Brutus ac a ailgododd Lludd, yn aros dan y strydoedd i’w ganfod." + _c("hk"),
    "## Maen Canol Troia Newydd",
    "Mae Gilbert, Wilson a Blackett yn darllen y maen fel cofadail cyntaf y ddinas. Daeth Brutus a’i bobl, medd y Brut Cymreig, drwy beryglon mawr i wlad newydd, a byddai pobl o ffydd ddofn, fel yr oeddent hwy, wedi codi maen i nodi eu cyfamod â Duw a’u cyrraedd yn ddiogel, fel y cadwai’r Gwyddelod y Lia Fáil, maen eu tynged." + _c("hk", "tys"),
    "Byddai maen o’r fath yn sefyll yng nghanol y ddinas newydd, bogail y deyrnas, a mesurid pob ffordd ohono. Yn yr ystyr honno, meddant, roedd Camden yn iawn i’w alw’n garreg filltir ganol. Byddai ei ystyr gyntaf wedi pylu wedi i’r Saeson gymryd Llundain, ond parchai Llundeinwyr yr Oesoedd Canol ef o hyd, a dyna pam y dewisodd Cade ef. Mae’r awduron yn gorffen ag ymbil: codwch fôn y maen o dan y ffordd, unwch ef â’i ben, a chwiliwch am ysgrifen arno." + _c("hk"),
    "Roedd brenhinoedd y Brut yn malio am ganol pethau. Pan fu raid i Ludd gael canol ei deyrnas i roi terfyn ar un o’r gormesoedd a’i blinai, medd y Brut Cymreig, gorchmynnodd fesur yr ynys ar ei hyd a’i lled, a chafwyd ei chanol yn Rhydychen. Byddai pobl a fesurai eu hynys i ganfod ei chalon yn siŵr o nodi calon eu prif ddinas hefyd." + _c("tys2", "hk"),
    "## Catrin wrth y Maen",
    "Mae un edefyn Cymreig arall yn y gornel hon o’r ddinas. Ym mynwent San Swithin, ychydig gamau o Garreg Llundain, gorwedd Catrin, merch Owain Glyndŵr, gwraig yr un Syr Edmwnd Mortimer. Fe’i daliwyd yn Harlech yn 1409 a bu farw yn Llundain gyda’i phlant ryw bedair blynedd yn ddiweddarach, a hi yw’r unig un o deulu Glyndŵr y gwyddys ble mae ei gorffwysfa." + _c("bbc", "pg"),
    "Gardd fach uchel yw’r hen fynwent heddiw. Yn 2001 dadorchuddiodd yr actores Siân Phillips yno gerflun o garreg las Gelligaer, deg troedfedd o uchder, er cof am Gatrin, wedi’i gyflwyno hefyd i bob gwraig a phlentyn sy’n dioddef mewn rhyfel. Ychydig i’r gorllewin, yn ôl Stow, roedd cornel Walbrook, a’r Walbrook yw’r nant a eilw’r Brut Cymreig yn Nant Gallgwn, lle enillodd gwŷr Gwynedd Lundain yn ôl i’r Brythoniaid yn nyddiau Carawn." + _c("bbc", "stow"),
    "## Darllen Rhagor",
    "Mae Gilbert, Wilson a Blackett yn adrodd yr hanes hwn yn atodiad 1 o The Holy Kingdom (Bantam, 1998). Mae Survey of London John Stow, yn argraffiad C. L. Kingsford o 1908, a Brut Tysilio Peter Roberts o 1811 i’w darllen am ddim ar-lein, ac felly hefyd olygfa Cade wrth Garreg Llundain yn Henry VI Part 2. Mae fy nhudalennau ar Frutus, ar Ludd, ar Gatrin Glyndŵr ac ar Wladus Ddu yn dilyn yr edafedd ymlaen." + _c("hk", "stow", "tys", "shak"),
    "Carreg Llundain yw’r peth mwyaf Cymreig yn Ninas Llundain. Saif mewn dinas a sefydlwyd, medd y Brut Cymreig, gan frenin cyntaf y Brythoniaid, a ailgodwyd gan Ludd ac a enillwyd yn ôl gan wŷr Gwynedd, o fewn golwg i fedd Catrin Glyndŵr. Y tro nesaf y byddaf yn Cannon Street arhosaf wrth y gratin, a meddwl am Frutus yn dod i fyny afon Tafwys i godi ei Droia Newydd.",
]

STORY = dict(id="stone-of-brutus", era="medieval", art="book", mins=11, figs={},
  people=["lludd", "catrin-glyndwr", "gwladus-ddu", "owain-glyndwr", "llywelyn-fawr", "sion-cent"],
  places=[],
  links=[("story-brutus.html", "Brutus, first king of the Britons", "Brutus, brenin cyntaf y Brythoniaid"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett"),
         ("story-the-holy-kingdom.html", "The Holy Kingdom, the book", "The Holy Kingdom, y llyfr"),
         ("story-eo-gordon-prehistoric-london.html", "E. O. Gordon’s Prehistoric London and the Totnes stone", "Prehistoric London E. O. Gordon a maen Totnes"),
         ("person-lludd.html", "King Lludd, who rebuilt London", "Y Brenin Lludd, a ailgododd Lundain"),
         ("person-catrin-glyndwr.html", "Catrin Glyndŵr", "Catrin Glyndŵr"),
         ("person-gwladus-ddu.html", "Gwladus Ddu, mother of the Mortimer line", "Gwladus Ddu, mam llinach Mortimer"),
         ("story-pirate-kingdom-carausius.html", "The Pirate Kingdom: Carausius and Nant Gallgwn", "Teyrnas y Môr-ladron: Carawn a Nant Gallgwn"),
         ("story-kings-of-the-britons.html", "The kings of the Britons", "Brenhinoedd y Brythoniaid"),
         ("library-brut-tysilio.html", "Brut Tysilio in the Library", "Brut Tysilio yn y Llyfrgell")],
  en=TITLE, cy=TITLE_CY,
  sumEn="London Stone on Cannon Street, which Jack Cade struck with his sword in 1450 when he took the name of Mortimer, is the Stone of Brutus to Gilbert, Wilson and Blackett: the covenant stone and centre-stone of New Troy, the city the Welsh Brut says Brutus founded on the Thames, a few steps from the grave of Catrin Glyndŵr.",
  sumCy="Carreg Llundain ar Cannon Street, a drawodd Jack Cade â’i gleddyf yn 1450 pan gymerodd enw Mortimer, yw Maen Brutus i Gilbert, Wilson a Blackett: maen cyfamod a maen canol Troia Newydd, y ddinas a sefydlodd Brutus ar afon Tafwys yn ôl y Brut Cymreig, ychydig gamau o fedd Catrin Glyndŵr.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "stone-of-brutus": dict(cy_slug="maen-brutus", picture="c:BrutusStoneTotnes.JPG",
        related=["brutus", "eo-gordon-prehistoric-london", "the-holy-kingdom", "pirate-kingdom-carausius"],
        subjects=["britons", "kings", "books"], dwb=[],
        refs=[(_B, "Adrian Gilbert, Alan Wilson and Baram Blackett", "The Holy Kingdom", "Bantam, 1998",
               "Appendix 1, The Stone of Brutus: Jack Cade, London Stone and New Troy.",
               "Atodiad 1, The Stone of Brutus: Jack Cade, Carreg Llundain a Throia Newydd.", ""),
              (_O, "John Stow, ed. C. L. Kingsford", "A Survey of London, vol. I", "Oxford, 1908 (text of 1603)",
               "London Stone in Walbrook ward, and Jack Cade at London Bridge. Free to read.",
               "Carreg Llundain yn ward Walbrook, a Jack Cade ar Bont Llundain. I’w ddarllen am ddim.", _STOW),
              (_O, "Peter Roberts (trans.)", "The Chronicle of the Kings of Britain (Brut Tysilio)", "London, 1811",
               "Brutus builds Troia Newydd, New Troy, on the Thames. Free to read.",
               "Brutus yn codi Troia Newydd ar afon Tafwys. I’w ddarllen am ddim.", _TYS),
              (_O, "William Shakespeare", "Henry VI, Part 2", "act 4, scene 6",
               "Cade at London Stone: ‘Now is Mortimer lord of this city!’ Free to read.",
               "Cade wrth Garreg Llundain: ‘Now is Mortimer lord of this city!’ I’w ddarllen am ddim.", _FOLGER),
              (_W, "Parks & Gardens UK", "St Swithin’s Church Garden", "London Parks and Gardens Trust",
               "The old churchyard by London Stone and the memorial to Catrin Glyndŵr.",
               "Yr hen fynwent ger Carreg Llundain a’r gofeb i Gatrin Glyndŵr.", _PG)]),
}
