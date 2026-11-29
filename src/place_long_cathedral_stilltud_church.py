"""Eglwys Sant Illtud, Llanilltud Fawr, St Illtud's Church, Llantwit Major: the ten-minute page (Ifan, 29 November 2026:
"Do we already have a page on St Illtyd and St Illtyd's Church?" ... "Yes add it now"). Same format as src/place_long.py;
the place id is "stilltud-church" (src/places2.py), so the page is place-stilltud-church.html. The place page of the
monastery and town, place-llanilltud.html, the person page of Illtud and the event "The school of Illtud" link here.

New source, prefix sic-: Samuel Lewis, A Topographical Dictionary of Wales (1849), the Lantwit-Major entry on British
History Online (read 29 Nov 2026), for the church, the bell, the stones and Edward Williams (Iolo Morganwg) raising the
pillar of Samson in 1789-93. Older keys (g08-, g38-, g83-, g79-, g1b-, g45-, s3-, st-, f10a-, fin2-, g28-, g30-) reused.
House rules (EDITORIAL.md): Illtud and Iolo told proudly; the old accounts in their own words, never "myth"; never
"Celts" (the NCT's "Celtic monastery" is given as the monastery of the Britons)."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["sil-cadw-listing"] = src(
    "Cadw listed building 13259", "Adeilad rhestredig Cadw 13259", "Church of St Illtud, Llantwit Major (listed building 13259)",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "The church consists of two sections, the eastern church with nave, aisles, chancel and west tower, and the west "
    "parochial nave; a large chapel, the Galilee, now partly ruinous, is built against the west end; the most important "
    "stones are the Samson Cross, rescued from the churchyard, and the Houelt stone.",
    "Mae’r eglwys yn ddwy ran, yr eglwys ddwyreiniol â chorff, eiliau, cangell a thŵr gorllewinol, a chorff plwyf y gorllewin; "
    "mae capel mawr, y Galilea, yn rhannol adfeiliedig, wedi’i godi yn erbyn y pen gorllewinol; y meini pwysicaf yw Croes "
    "Samson, a achubwyd o’r fynwent, a maen Houelt.",
    url="https://britishlistedbuildings.co.uk/300013259-church-of-st-illtud-llantwit-major")

CITES["sic-lewis-church"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Lantwit-Major, or Llanilltydvawr: the college, the church and its stones, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online",
    "The place was first called Caer-Wrgan; in the fifth century a college was set up, or revived on the ruins of an older "
    "one called Bangor Tewdws, from which, it was said, Irish raiders carried off Maenwyn, better known as St Patrick; "
    "Germanus founded the new seminary and placed it under Illtyd; it was endowed by Meurig, Arthur and Morgan, successive "
    "kings, and had at one time more than 2,000 scholars, 400 lodgings and seven halls; Illtyd taught husbandry too, and "
    "the common plough of parts of Wales was still called St Illtyd’s plough; it was ‘for many generations the university "
    "of Britain’; its revenue went to Tewkesbury after the Norman Conquest, and the last of its tithes and the ‘abbot’s "
    "rent’ went under Henry VIII to the Dean and Chapter of Gloucester; the town-hall bell, said to have been given to "
    "Illtyd, was found in 1815 to read ‘Ora pro nobis, Sancte Iltute’; the present church, ‘a spacious and venerable pile’, "
    "was said by an old manuscript to have been built by Richard Neville, Earl of Warwick, lord of Glamorgan, under Henry "
    "VI, with an older church to the west of the tower, 64½ feet long, and beyond it the ruined Lady Chapel, 40½ feet "
    "long; the newer church is 98 feet long and 53 broad, with nave, aisles and chancel; St Illtyd’s Cross in the "
    "churchyard, raised by Samson, reads ‘Crux Iltuti’, ‘Samson regis’ and ‘Samuel egisar’ (the carver), and ‘Samson "
    "posuit hanc crucem pro anima ejus’; a nine-foot pillar that had fallen into a grave by the porch was found in 1789 by "
    "Edward Williams, led by a story told in the neighbourhood, and set upright against the porch in 1793; it reads that "
    "Samson the abbot prepared the cross of the Saviour for his soul and for the souls of Juthahel the king and Artmal; "
    "the old register of Llandaf shows that Juthahel, king of Glamorgan, and Artmael gave lands and privileges to the "
    "churches of St Illtyd.",
    "Caer-Wrgan oedd enw cyntaf y lle; yn y bumed ganrif sefydlwyd coleg, neu ei adfywio ar adfeilion un hŷn o’r enw Bangor "
    "Tewdws, ac ohono, meddid, y cipiodd herwyr o Iwerddon Faenwyn, sef Padrig Sant; sefydlodd Garmon y coleg newydd a’i "
    "osod dan ofal Illtud; fe’i gwaddolwyd gan Feurig, Arthur a Morgan, brenhinoedd y naill ar ôl y llall, ac ar un adeg "
    "roedd ynddo fwy na 2,000 o ysgolheigion, 400 o letyau a saith neuadd; dysgai Illtud amaethu hefyd, a gelwid aradr "
    "gyffredin rhannau o Gymru yn aradr Illtud; bu ‘am genedlaethau lawer yn brifysgol Prydain’; aeth ei refeniw i "
    "Tewkesbury wedi’r Goresgyniad Normanaidd, ac aeth olaf ei ddegymau a ‘rhent yr abad’ dan Harri VIII i Ddeon a Chabidwl "
    "Caerloyw; cafwyd yn 1815 fod cloch neuadd y dref, y dywedid iddi gael ei rhoi i Illtud, yn darllen ‘Ora pro nobis, "
    "Sancte Iltute’; dywedai hen lawysgrif mai Richard Neville, Iarll Warwick, arglwydd Morgannwg, a gododd yr eglwys "
    "bresennol dan Harri VI, gydag eglwys hŷn i’r gorllewin o’r tŵr, 64½ troedfedd o hyd, a thu hwnt iddi Gapel Mair yn "
    "adfail, 40½ troedfedd o hyd; mae’r eglwys newydd yn 98 troedfedd o hyd a 53 o led, gyda chorff, eiliau a changell; "
    "mae Croes Illtud yn y fynwent, a gododd Samson, yn darllen ‘Crux Iltuti’, ‘Samson regis’ a ‘Samuel egisar’ (y "
    "cerfiwr), a ‘Samson posuit hanc crucem pro anima ejus’; cafwyd piler naw troedfedd a syrthiasai i fedd ger y porth yn "
    "1789 gan Edward Williams, a arweiniwyd gan stori a adroddid yn y gymdogaeth, a’i osod ar ei draed yn erbyn y porth yn "
    "1793; mae’n darllen i Samson yr abad baratoi croes y Gwaredwr er mwyn ei enaid ac eneidiau Juthahel y brenin ac "
    "Artmal; dengys hen gofrestr Llandaf i Juthahel, brenin Morgannwg, ac Artmael roi tiroedd a breintiau i eglwysi Illtud.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

LONG["stilltud-church"] = dict(
    en=[
        "St Illtud’s Church, Eglwys Sant Illtud, stands in a hollow below the old town of Llanilltud Fawr, Llantwit Major, "
        "in the Vale of Glamorgan. It stands in Llantwit Major, home of Illtud’s community, where he founded his monastery and school about AD 500, "
        "believed to be the earliest centre of learning in Britain, and in its Galilee Chapel it keeps the finest "
        "collection of early Christian crosses and carved stones in Wales outside the National Museum.[[cite:g08-vale-stilltud,g83-nct-llanilltud]]",
        "|| Founded | By Illtud, about AD 500[[cite:g08-vale-stilltud,g08-dwb-illtud]]",
        "|| The church | Built from the 1200s, near where the college stood[[cite:g08-vale-stilltud]]",
        "|| Old stones | The Houelt Cross, the Samson Cross and the Samson Pillar[[cite:g08-vale-stilltud]]",
        "|| Feast of Illtud | 6 November[[cite:g38-bg-illtud]]",
        "## Illtud the Knight",
        "The church is Illtud’s, and his story comes first. The Life of Illtud, written in the twelfth century, makes him a "
        "soldier before he was a monk, and the cousin of King Arthur; in Cymraeg (Welsh) he is often called Illtud Farchog, "
        "Illtud the Knight.[[cite:g38-bg-illtud]] The oldest account of him is older still. The Life of Samson, written at "
        "Dol in Brittany about 610, tells how the young Samson was taken to the school of ‘an illustrious master of the "
        "Britons named Eltut’, a disciple of Germanus of Auxerre and ‘the most learned of all the Britons’ in the Scriptures "
        "and in every branch of philosophy, poetry and rhetoric, grammar and arithmetic.[[cite:g08-dwb-illtud]]",
        "-> person-illtud.html | Illtud, the teacher of the saints",
        "## The University of Britain",
        "Samuel Lewis, who described every parish in Wales in 1849, gathered the old accounts of the school. Germanus, he "
        "wrote, chose the place, then called Caer-Wrgan, and set Illtud over it, and successive kings of this part of Wales, "
        "Meurig, Arthur and Morgan, endowed it. Scholars came from all over Christendom, sons of British nobles and of "
        "foreign princes, at one time more than two thousand, with four hundred lodgings and seven halls.[[cite:sic-lewis-church]] "
        "Illtud taught husbandry as well as letters, and the common plough of parts of Wales was still called St Illtud’s "
        "plough in Lewis’s day. ‘For many generations,’ he wrote, ‘this seminary continued to be the university of Britain.’[[cite:sic-lewis-church]]",
        "Papers from the collections of Iolo Morganwg tell of an older school on the same ground, Côr Tewdws, and say that "
        "at one time Illtud’s community numbered three thousand monks, who kept up the praise of God night and day without "
        "ceasing.[[cite:g79-lbs-illtud-cortewdws]] Lewis records the old account that from that earlier college Irish raiders "
        "carried away a young man named Maenwyn, better known as Patrick, the apostle of Ireland.[[cite:sic-lewis-church]]",
        "## The Saints Who Learnt Here",
        "Whatever the numbers, the names are enough. The Lives of the saints show that Samson, Gildas, Paul Aurelian and Dewi "
        "were all pupils of Illtud.[[cite:g08-dwb-illtud,g38-bg-illtud]] Samson, taught by him from the year 490, was "
        "ordained by Dyfrig and went on to found Dol in Brittany, and Dewi became the patron saint of Wales.[[cite:g30-dwb-samson,g08-dwb-illtud]] "
        "Lewis adds Talhaearn and Taliesin, the bards.[[cite:sic-lewis-church]] From this one valley near the sea the faith and "
        "learning of the Britons went out to Wales, Cornwall and Brittany.[[cite:g38-bg-illtud,g30-dwb-samson]]",
        "## Samson, Lifted at the Font by Illtud",
        "The bond between Illtud and his pupils began early. The Book of Llandaf tells that Amon, of a royal family, and his "
        "wife Anna asked Dyfrig and Illtud to pray for a child, and an angel told Anna she would bear a son worthy of the "
        "office of a bishop. When the boy was born, Illtud lifted him at the font, baptised him and gave him his name, "
        "Samson.[[cite:g28-llandaf-samson]] Taught by Illtud from 490, Samson became abbot, was made a bishop in 521, sailed to "
        "Cornwall, where he lived some years at Padstow and Fowey, and then went on to Brittany. There he won the freedom of the "
        "young prince Iudual from King Childebert in Paris, signed the decrees of the Frankish bishops in 556, and died on 28 "
        "July 565.[[cite:g30-dwb-samson]]",
        "## Gildas, Paul and Patrick",
        "Gildas, son of Caw, born in the country on the Clyde, was a pupil of Illtud with Samson and Paul, and he ended his "
        "days as abbot of Rhuys in Brittany.[[cite:g38-bg-gildas]] Paul Aurelian, of a family from Gwent, carried what Illtud "
        "had taught him all the way to the islands of Brittany. On his way he stayed with his sister on Penzance Bay in "
        "Cornwall, where, the old writers believed, he banked out the tide from her settlement as Illtud had taught him; on "
        "Ouessant he built a chapel and thirteen huts of turf and stone, and in the end he came back from Paris a bishop.[[cite:f8a-lbs-paul]] "
        "Some say that Patrick himself, the apostle of Ireland, trained at Llanilltud Fawr, and that he came from Banwen in "
        "the hills above Neath, where a service is held in his honour every year.[[cite:g38-bbc-banwen]] So Illtud’s pupils "
        "carried his lessons to Cornwall, Brittany, Ireland and the courts of the Franks.",
        "-> event-the-school-of-illtud.html | The school of Illtud",
        "## Abbots and Kings",
        "For centuries after Illtud the monastery was ruled by its abbots. The Book of Llandaf, written in the twelfth "
        "century from older charters, names an ‘abbas Sancti Ilduti’, the abbot of Saint Illtud, at Llantwit Major, as it "
        "names the abbots of Llancarfan and Llandough.[[cite:g1b-lc-lloyd206]] The kings of the land were its friends. Lewis "
        "found in the old register of Llandaf that Juthahel, king of Glamorgan, and Artmael gave lands and privileges to the "
        "churches of St Illtud. The kings lived close at hand: the native kings of this part of Wales had a home at Boverton, in the same parish, and lived there at times until Robert fitz Hamon came, and the manor was still called the Lordship of Boverton and Llantwit in Lewis’s day. Some writers held Boverton to be the Roman station of Bovium, on the road along the coast between Caerleon and Neath.[[cite:sic-lewis-church,f10a-lewis-llantwit]]",
        "Their crosses still stand inside the church. Hywel ap Rhys, king of "
        "Glywysing, named by Asser and in the charters of the Book of Llandaf, died about 886.[[cite:s3-wcd-hywel]] He raised "
        "a great wheel-cross here, and its words say that he made it for the soul of Res, his father.[[cite:st-houelt,g08-vale-stilltud]] "
        "Over thirty carved stones of these centuries have been found in Glamorgan, and twelve of the crosses come from "
        "Margam and Llantwit Major alone.[[cite:s3-lloyd1-crosses]]",
        "## The Crosses of Samson",
        "Two of the stones carry the name of an abbot Samson, a later abbot than the saint of Dol, who held his name in "
        "honour. One, called St Illtud’s Cross, once stood on the north side of the church. On its western face it reads "
        "‘Crux Iltuti’, the cross of Illtud, with ‘Samson regis’ and ‘Samuel egisar’, Samuel the carver; on its eastern face, "
        "‘Samson posuit hanc crucem pro anima ejus’, Samson set up this cross for his soul.[[cite:sic-lewis-church,g38-bg-illtud]] This is the Samson Cross, also called the Illtyd Stone, and it was carved in the early tenth century, some four hundred years after Illtud himself.[[cite:g08-vale-stilltud]] It is a separate stone from the pillar that names Abbot Samson with Ithel the king, and the two are recorded apart.[[cite:sil-cadw-listing]]",
        "The other is the pillar of Samson, a stone nine feet tall. Its words say that in the name of God most high Samson "
        "the abbot prepared this cross of the Saviour for his own soul, and for the souls of Ithel the king, Artmail and "
        "Tecan.[[cite:st-samson-pillar,g08-vale-stilltud]] Together with the cross of Hywel, they are some 1,100 to 1,200 years "
        "old.[[cite:g08-vale-stilltud]]",
        "## Iolo Finds the Pillar",
        "The pillar of Samson was very nearly lost. It had stood near the porch, but when a grave was dug for a man of "
        "extraordinary size it was undermined, fell down upon the coffin, and was buried with it. In 1789 Edward Williams, "
        "Iolo Morganwg, the great scholar of Glamorgan, went looking for it, led by a story still told in the neighbourhood, "
        "and found it.[[cite:sic-lewis-church]] It lay on the ground until 1793, when Iolo found men to help him and set it "
        "upright against the east side of the church porch.[[cite:sic-lewis-church]] So the stone of an abbot of the ninth "
        "century was saved by the man who did more than any other to save the old learning of Glamorgan.",
        "## The Norman Years",
        "When the Normans came, the old order of the Welsh church was broken up. Robert fitz Hamon, the conqueror of "
        "Morgannwg, kept the rich coast from the Rhymni to the Afan in his own hands, with the lands of Llandaf, Llanilltud "
        "and Llancarfan, and set out to enrich the English abbeys of Tewkesbury and Gloucester with the wealth of the older "
        "Welsh churches.[[cite:g45-lloyd2-fitzhamon]] The revenues of Llanilltud Fawr were given to Tewkesbury, and the great "
        "clas of Illtud became an ordinary parish church.[[cite:g1b-lc-lloyd456]]",
        "Yet the school did not die all at once. Lewis says it lingered on for centuries and was not finally closed until "
        "the reign of Henry VIII, when the last of its tithes and a payment still called the abbot’s rent were given to the "
        "Dean and Chapter of Gloucester.[[cite:sic-lewis-church]] The church itself was rebuilt in stone from the 1200s, close "
        "to where the college once stood.[[cite:g08-vale-stilltud]]",
        "## Two Churches in One",
        "What makes St Illtud’s so unusual is that it is really two churches joined end to end, with the tower between them. "
        "Lewis called it ‘a spacious and venerable pile of building’. To the west of the tower stands the older church, "
        "sixty-four and a half feet long, and beyond it the ruined Lady Chapel, forty and a half feet long, whose walls were "
        "once decorated with busts and figures of saints.[[cite:sic-lewis-church]] To the east is the newer church, where the "
        "services are held, ninety-eight feet long and fifty-three wide, with a nave, two aisles and a chancel. An old "
        "manuscript, Lewis wrote, said it was built by Richard Neville, Earl of Warwick and lord of Glamorgan, in the reign "
        "of Henry VI.[[cite:sic-lewis-church]]",
        "In Lewis’s day the old west church held two carved grave-stones, one of them asking the passer-by not to tread on "
        "the stone that guarded the one who lay beneath. Behind the altar was a great figure carved in freestone, in the dress "
        "of the time of Henry VIII, said to be ‘Prince Richard Hopkins’.[[cite:sic-lewis-church]]",
        "## The Galilee Chapel",
        "The Galilee Chapel, built against the west end of the West Church, now houses the early medieval stones.[[cite:sil-cadw-listing]] Here, out of the "
        "weather, stand the Houelt Cross, the Samson Cross and the Samson Pillar, with the other carved stones of the old "
        "monastery.[[cite:g08-vale-stilltud]] The National Churches Trust calls it the finest collection of early Christian "
        "crosses and stones in Wales outside the National Museum, among them crosses to Welsh kings and to Saints Illtud and "
        "Samson.[[cite:g83-nct-llanilltud]] Standing among them, I feel closer to the age of the saints than almost anywhere "
        "else in Wales: these are the stones the monks of Illtud’s house carved and read.",
        "## The Bell of Illtud",
        "The town of Llanilltud Fawr kept its own memory of the saint. Over the old town hall hung a bell said to have been "
        "given to Illtud, and when it was taken down in 1815 it was found to bear the words ‘Ora pro nobis, Sancte Iltute’, "
        "pray for us, Saint Illtud.[[cite:sic-lewis-church,f10a-lewis-llantwit]] Lewis thought it was cast later than the "
        "saint’s own day, when his name had become honoured, but it shows how long the people of the town held him dear.[[cite:sic-lewis-church]]",
        "## Through the Storms",
        "Like every great church on the coast of Wales, Llanilltud suffered from raiders. In 988 the Danes sacked it, along "
        "with Llanbadarn Fawr, Llandudoch and Llancarfan.[[cite:g79-lloyd1-988]] It rose again, and the community lived on "
        "through the coming of the Normans until the Reformation.[[cite:fin2-medievalists-llanilltud]] In the late fifth and "
        "early sixth centuries, writers on its history agree, Llanilltud Fawr was probably host to one of the earliest "
        "centres of learning in Britain.[[cite:fin2-medievalists-llanilltud]]",
        "## Illtud’s Name Across Wales",
        "Churches named for Illtud are found mostly in Gwent and Morgannwg, with others at Llanelltyd in Meirionnydd and "
        "across the sea in Brittany, where he is honoured as one of the saints who came from Wales.[[cite:g08-dwb-illtud]] "
        "His day is 6 November.[[cite:g38-bg-illtud]] But this is his own church, the mother of them all.",
        "## Visiting St Illtud’s",
        "The church stands in its hollow below the town, in Llantwit Major, home of Illtud’s community, where his scholars gathered fifteen centuries ago. Nearby, on the edge of the town, are the remains of the Caermead Roman "
        "villa, the largest in Glamorgan, found in 1887–88. It was a house built round two courtyards, about 78 metres by 73, with painted walls and a patterned mosaic floor in its north range and a suite of baths in its west, and its coins and pottery run from the second century to the fourth: the Britons of this coast were living in comfort here long before Illtud came.[[cite:g08-coflein-caermead]] Go inside, find the Galilee Chapel, and "
        "read the names cut in the stones: Illtud, Samson, Hywel, Ithel. They are some of the oldest written words in Wales, still standing in the church of the saint they name.",
        "Fifteen centuries after Illtud gathered his scholars here, his church still stands in their town. Kings and "
        "abbots raised their crosses in it, raiders burned it, the Normans gave its wealth away and Iolo dug its buried pillar "
        "out of the earth, and still it keeps the name of the knight who became the teacher of the saints. Llanilltud Fawr, "
        "the great church of Illtud, is rightly called the first school of Britain.[[cite:g08-vale-stilltud,g83-nct-llanilltud]]",
        "-> place-llanilltud.html | Llantwit Major, Illtud’s monastery and town",
    ],
    cy=[
        "Saif Eglwys Sant Illtud mewn pant islaw hen dref Llanilltud Fawr, ym Mro Morgannwg. Saif yn Llanilltud Fawr, cartref cymuned Illtud, lle sefydlodd "
        "ef ei fynachlog a’i ysgol tua 500 OC, y credir mai hi oedd canolfan ddysg gynharaf Prydain, ac yn ei Chapel "
        "Galilea mae’n cadw’r casgliad gorau o groesau a meini cerfiedig Cristnogol cynnar yng Nghymru y tu allan i’r "
        "Amgueddfa Genedlaethol.[[cite:g08-vale-stilltud,g83-nct-llanilltud]]",
        "|| Sefydlwyd | Gan Illtud, tua 500 OC[[cite:g08-vale-stilltud,g08-dwb-illtud]]",
        "|| Yr eglwys | Codwyd o’r 1200au, ger lle safai’r coleg[[cite:g08-vale-stilltud]]",
        "|| Hen feini | Croes Houelt, Croes Samson a Philer Samson[[cite:g08-vale-stilltud]]",
        "|| Gŵyl Illtud | 6 Tachwedd[[cite:g38-bg-illtud]]",
        "## Illtud Farchog",
        "Eglwys Illtud yw hon, a’i stori ef sy’n dod gyntaf. Mae Buchedd Illtud, a ysgrifennwyd yn y ddeuddegfed ganrif, yn "
        "ei wneud yn filwr cyn iddo ddod yn fynach, ac yn gefnder i’r Brenin Arthur; yn Gymraeg fe’i gelwir yn aml yn Illtud "
        "Farchog.[[cite:g38-bg-illtud]] Mae’r hanes hynaf amdano’n hŷn eto. Mae Buchedd Samson, a ysgrifennwyd yn Dol yn "
        "Llydaw tua 610, yn adrodd sut yr aed â’r Samson ifanc i ysgol ‘meistr enwog o blith y Brythoniaid o’r enw Eltut’, "
        "disgybl i Garmon o Auxerre a ‘dysgedicaf o’r holl Frythoniaid’ yn yr Ysgrythurau ac ym mhob cangen o athroniaeth, "
        "barddoniaeth a rhethreg, gramadeg a rhifyddeg.[[cite:g08-dwb-illtud]]",
        "-> person-illtud.html | Illtud, athro’r saint",
        "## Prifysgol Prydain",
        "Casglodd Samuel Lewis, a ddisgrifiodd bob plwyf yng Nghymru yn 1849, hen hanesion yr ysgol. Garmon, meddai, a "
        "ddewisodd y lle, a elwid bryd hynny’n Gaer-Wrgan, a gosod Illtud drosto, a gwaddolwyd ef gan frenhinoedd y rhan hon "
        "o Gymru y naill ar ôl y llall, Meurig, Arthur a Morgan. Daeth ysgolheigion o bob rhan o’r byd Cristnogol, meibion "
        "pendefigion Prydain a thywysogion tramor, ar un adeg fwy na dwy fil, gyda phedwar can llety a saith neuadd.[[cite:sic-lewis-church]] "
        "Dysgai Illtud amaethu yn ogystal â llên, a gelwid aradr gyffredin rhannau o Gymru yn aradr Illtud o hyd yn nyddiau "
        "Lewis. ‘Am genedlaethau lawer,’ ysgrifennodd, ‘parhaodd y coleg hwn yn brifysgol Prydain.’[[cite:sic-lewis-church]]",
        "Mae papurau o gasgliadau Iolo Morganwg yn sôn am ysgol hŷn ar yr un tir, Côr Tewdws, ac yn dweud bod cymuned Illtud "
        "ar un adeg yn dair mil o fynachod, a gadwai fawl Duw nos a dydd yn ddi-baid.[[cite:g79-lbs-illtud-cortewdws]] Cofnoda "
        "Lewis yr hen hanes i herwyr o Iwerddon gipio o’r coleg cynharach hwnnw ŵr ifanc o’r enw Maenwyn, sef Padrig, apostol "
        "Iwerddon.[[cite:sic-lewis-church]]",
        "## Y Saint a Ddysgodd Yma",
        "Beth bynnag am y niferoedd, mae’r enwau’n ddigon. Dengys Bucheddau’r saint fod Samson, Gildas, Pawl Aurelian a Dewi i "
        "gyd yn ddisgyblion i Illtud.[[cite:g08-dwb-illtud,g38-bg-illtud]] Ordeiniwyd Samson, a ddysgwyd ganddo o’r flwyddyn "
        "490, gan Ddyfrig, ac aeth ymlaen i sefydlu Dol yn Llydaw, a daeth Dewi’n nawddsant Cymru.[[cite:g30-dwb-samson,g08-dwb-illtud]] Ychwanega "
        "Lewis Dalhaearn a Thaliesin, y beirdd.[[cite:sic-lewis-church]] O’r un cwm hwn ger y môr aeth ffydd a dysg y "
        "Brythoniaid allan i Gymru, Cernyw a Llydaw.[[cite:g38-bg-illtud,g30-dwb-samson]]",
        "## Samson, a Godwyd o’r Bedyddfaen gan Illtud",
        "Dechreuodd y cwlwm rhwng Illtud a’i ddisgyblion yn gynnar. Dywed Llyfr Llandaf i Amon, o deulu brenhinol, a’i wraig "
        "Anna ofyn i Ddyfrig ac Illtud weddïo am blentyn, a dywedodd angel wrth Anna y byddai’n esgor ar fab teilwng o swydd "
        "esgob. Pan anwyd y bachgen, cododd Illtud ef o’r bedyddfaen, ei fedyddio a rhoi iddo’i enw, Samson.[[cite:g28-llandaf-samson]] "
        "Wedi’i ddysgu gan Illtud o 490, daeth Samson yn abad, fe’i gwnaed yn esgob yn 521, hwyliodd i Gernyw, lle bu’n byw "
        "rai blynyddoedd yn Padstow a Fowey, ac yna aeth ymlaen i Lydaw. Yno enillodd ryddid y tywysog ifanc Iudual gan y "
        "Brenin Childebert ym Mharis, llofnododd ddeddfau esgobion y Ffranciaid yn 556, a bu farw ar 28 Gorffennaf 565.[[cite:g30-dwb-samson]]",
        "## Gildas, Pawl a Phadrig",
        "Roedd Gildas fab Caw, a aned yn y wlad ar lan Clud, yn ddisgybl i Illtud gyda Samson a Phawl, a gorffennodd ei "
        "ddyddiau’n abad Rhuys yn Llydaw.[[cite:g38-bg-gildas]] Aeth Pawl Aurelian, o deulu o Went, â’r hyn a ddysgodd Illtud "
        "iddo yr holl ffordd i ynysoedd Llydaw. Ar ei ffordd arhosodd gyda’i chwaer ar Fae Penzance yng Nghernyw, lle, credai’r "
        "hen awduron, y cododd glawdd rhag y llanw o’i hanheddiad fel y dysgodd Illtud iddo; ar Ouessant cododd gapel a thair "
        "cell ar ddeg o dywarch a charreg, ac yn y diwedd daeth yn ôl o Baris yn esgob.[[cite:f8a-lbs-paul]] Dywed rhai i "
        "Badrig ei hun, apostol Iwerddon, gael ei hyfforddi yn Llanilltud Fawr, ac iddo ddod o Fanwen yn y bryniau uwchben "
        "Castell-nedd, lle cynhelir gwasanaeth er anrhydedd iddo bob blwyddyn.[[cite:g38-bbc-banwen]] Felly aeth disgyblion "
        "Illtud â’i wersi i Gernyw, Llydaw, Iwerddon a llysoedd y Ffranciaid.",
        "-> event-the-school-of-illtud.html | Ysgol Illtud",
        "## Abadau a Brenhinoedd",
        "Am ganrifoedd wedi Illtud llywodraethwyd y fynachlog gan ei habadau. Mae Llyfr Llandaf, a ysgrifennwyd yn y "
        "ddeuddegfed ganrif o siarteri hŷn, yn enwi ‘abbas Sancti Ilduti’, abad Sant Illtud, yn Llanilltud Fawr, fel y mae’n "
        "enwi abadau Llancarfan a Llandochau.[[cite:g1b-lc-lloyd206]] Cyfeillion iddi oedd brenhinoedd y wlad. Cafodd Lewis "
        "yn hen gofrestr Llandaf i Juthahel, brenin Morgannwg, ac Artmael roi tiroedd a breintiau i eglwysi Illtud. Roedd y brenhinoedd gerllaw: roedd gan frenhinoedd brodorol y rhan hon o Gymru gartref yn Nhrebefered, yn yr un plwyf, a buont yn byw yno o bryd i’w gilydd hyd nes y daeth Robert fitz Hamon, a gelwid y faenor o hyd yn Arglwyddiaeth Trebefered a Llanilltud yn nyddiau Lewis. Daliai rhai awduron mai Trebefered oedd gorsaf Rufeinig Bovium, ar y ffordd ar hyd yr arfordir rhwng Caerllion a Chastell-nedd.[[cite:sic-lewis-church,f10a-lewis-llantwit]]",
        "Mae eu croesau’n sefyll y tu mewn i’r eglwys o hyd. Bu farw Hywel ap "
        "Rhys, brenin Glywysing, a enwir gan Asser ac yn siarteri Llyfr Llandaf, tua 886.[[cite:s3-wcd-hywel]] Cododd groes "
        "olwyn fawr yma, ac mae ei geiriau’n dweud iddo’i gwneud er mwyn enaid Res, ei dad.[[cite:st-houelt,g08-vale-stilltud]] "
        "Cafwyd dros ddeg ar hugain o feini cerfiedig o’r canrifoedd hyn ym Morgannwg, a daw deuddeg o’r croesau o Fargam a "
        "Llanilltud Fawr yn unig.[[cite:s3-lloyd1-crosses]]",
        "## Croesau Samson",
        "Mae dau o’r meini’n dwyn enw abad o’r enw Samson, abad diweddarach na sant Dol, a anrhydeddai ei enw. Safai un, a "
        "elwir yn Groes Illtud, gynt ar ochr ogleddol yr eglwys. Ar ei hwyneb gorllewinol mae’n darllen ‘Crux Iltuti’, croes "
        "Illtud, gyda ‘Samson regis’ a ‘Samuel egisar’, Samuel y cerfiwr; ar ei hwyneb dwyreiniol, ‘Samson posuit hanc crucem "
        "pro anima ejus’, gosododd Samson y groes hon er mwyn ei enaid.[[cite:sic-lewis-church,g38-bg-illtud]] Dyma Groes Samson, a elwir hefyd yn Garreg Illtud, ac fe’i cerfiwyd yn gynnar yn y ddegfed ganrif, ryw bedwar can mlynedd ar ôl Illtud ei hun.[[cite:g08-vale-stilltud]] Maen gwahanol yw hi i’r piler sy’n enwi’r Abad Samson gydag Ithel y brenin, a chofnodir y ddau ar wahân.[[cite:sil-cadw-listing]]",
        "Y llall yw piler Samson, maen naw troedfedd o uchder. Dywed ei eiriau i Samson yr abad, yn enw’r Duw goruchaf, "
        "baratoi’r groes hon i’r Gwaredwr er mwyn ei enaid ei hun, ac eneidiau Ithel y brenin, Artmail a Thecan.[[cite:st-samson-pillar,g08-vale-stilltud]] "
        "Ynghyd â chroes Hywel, maent rhwng 1,100 a 1,200 o flynyddoedd oed.[[cite:g08-vale-stilltud]]",
        "## Iolo’n Cael y Piler",
        "Bu bron i biler Samson fynd ar goll. Safai ger y porth, ond pan gloddiwyd bedd i ŵr anarferol o fawr fe’i tanseiliwyd, "
        "syrthiodd ar yr arch, a’i gladdu gyda hi. Yn 1789 aeth Edward Williams, Iolo Morganwg, ysgolhaig mawr Morgannwg, i "
        "chwilio amdano, wedi’i arwain gan stori a adroddid o hyd yn y gymdogaeth, a’i gael.[[cite:sic-lewis-church]] Gorweddodd "
        "ar y llawr tan 1793, pan gafodd Iolo ddynion i’w helpu a’i osod ar ei draed yn erbyn ochr ddwyreiniol porth yr "
        "eglwys.[[cite:sic-lewis-church]] Felly achubwyd maen abad o’r nawfed ganrif gan y gŵr a wnaeth fwy na neb arall i "
        "achub hen ddysg Morgannwg.",
        "## Blynyddoedd y Normaniaid",
        "Pan ddaeth y Normaniaid, chwalwyd hen drefn eglwys Cymru. Cadwodd Robert fitz Hamon, gorchfygwr Morgannwg, arfordir "
        "cyfoethog o Rymni i Afan yn ei ddwylo’i hun, gyda thiroedd Llandaf, Llanilltud a Llancarfan, a mynd ati i gyfoethogi "
        "abatai Seisnig Tewkesbury a Chaerloyw â chyfoeth yr hen eglwysi Cymreig.[[cite:g45-lloyd2-fitzhamon]] Rhoddwyd "
        "refeniw Llanilltud Fawr i Tewkesbury, a daeth clas mawr Illtud yn eglwys blwyf gyffredin.[[cite:g1b-lc-lloyd456]]",
        "Ac eto ni bu farw’r ysgol ar unwaith. Dywed Lewis iddi lusgo byw am ganrifoedd ac na chaewyd hi’n derfynol tan "
        "deyrnasiad Harri VIII, pan roddwyd olaf ei degymau a thâl a elwid o hyd yn rhent yr abad i Ddeon a Chabidwl "
        "Caerloyw.[[cite:sic-lewis-church]] Ailgodwyd yr eglwys ei hun mewn carreg o’r 1200au, yn agos at lle safai’r coleg "
        "gynt.[[cite:g08-vale-stilltud]]",
        "## Dwy Eglwys yn Un",
        "Yr hyn sy’n gwneud Eglwys Illtud mor anarferol yw ei bod mewn gwirionedd yn ddwy eglwys wedi’u huno ben wrth ben, "
        "gyda’r tŵr rhyngddynt. Galwodd Lewis hi’n ‘adeilad helaeth a hybarch’. I’r gorllewin o’r tŵr saif yr eglwys hŷn, "
        "chwe throedfedd a thrigain a hanner o hyd, a thu hwnt iddi Gapel Mair yn adfail, deugain troedfedd a hanner o hyd, a "
        "addurnwyd ei furiau gynt â phenddelwau a delwau o saint.[[cite:sic-lewis-church]] I’r dwyrain mae’r eglwys newydd, "
        "lle cynhelir y gwasanaethau, deunaw troedfedd a phedwar ugain o hyd a thair troedfedd a hanner cant o led, gyda "
        "chorff, dwy eil a changell. Dywedai hen lawysgrif, ysgrifennodd Lewis, mai Richard Neville, Iarll Warwick ac "
        "arglwydd Morgannwg, a’i cododd yn nheyrnasiad Harri VI.[[cite:sic-lewis-church]]",
        "Yn nyddiau Lewis roedd yn yr hen eglwys orllewinol ddau faen bedd cerfiedig, ac un ohonynt yn gofyn i’r sawl a âi "
        "heibio beidio â sathru’r maen a warchodai’r un a orweddai dano. Y tu ôl i’r allor roedd delw fawr wedi’i cherfio "
        "mewn carreg rydd, yng ngwisg oes Harri VIII, y dywedid mai ‘y Tywysog Richard Hopkins’ ydoedd.[[cite:sic-lewis-church]]",
        "## Capel Galilea",
        "Capel Galilea, a godwyd yn erbyn pen gorllewinol yr Eglwys Orllewinol, sy’n gartref heddiw i’r meini canoloesol cynnar.[[cite:sil-cadw-listing]] Yma, allan o’r "
        "tywydd, saif Croes Houelt, Croes Samson a Philer Samson, gyda meini cerfiedig eraill yr hen fynachlog.[[cite:g08-vale-stilltud]] "
        "Dywed yr Ymddiriedolaeth Eglwysi Genedlaethol mai hwn yw’r casgliad gorau o groesau a meini Cristnogol cynnar yng "
        "Nghymru y tu allan i’r Amgueddfa Genedlaethol, ac yn eu plith groesau i frenhinoedd Cymru ac i Illtud a Samson.[[cite:g83-nct-llanilltud]] "
        "Wrth sefyll yn eu canol, teimlaf yn nes at oes y saint nag yn unman bron yng Nghymru: dyma’r meini a gerfiodd ac a "
        "ddarllenodd mynachod tŷ Illtud.",
        "## Cloch Illtud",
        "Cadwodd tref Llanilltud Fawr ei chof ei hun am y sant. Dros yr hen neuadd dref hongiai cloch y dywedid iddi gael ei "
        "rhoi i Illtud, a phan dynnwyd hi i lawr yn 1815 cafwyd arni’r geiriau ‘Ora pro nobis, Sancte Iltute’, gweddïa drosom, "
        "Sant Illtud.[[cite:sic-lewis-church,f10a-lewis-llantwit]] Credai Lewis iddi gael ei bwrw’n ddiweddarach na dyddiau’r "
        "sant ei hun, pan oedd ei enw wedi dod yn anrhydeddus, ond mae’n dangos pa mor hir y bu pobl y dref yn ei drysori.[[cite:sic-lewis-church]]",
        "## Drwy’r Stormydd",
        "Fel pob eglwys fawr ar arfordir Cymru, dioddefodd Llanilltud gan herwyr. Yn 988 anrheithiodd y Daniaid hi, ynghyd â "
        "Llanbadarn Fawr, Llandudoch a Llancarfan.[[cite:g79-lloyd1-988]] Cododd eto, a bu’r gymuned fyw drwy ddyfodiad y "
        "Normaniaid hyd y Diwygiad.[[cite:fin2-medievalists-llanilltud]] Yn niwedd y bumed ganrif a dechrau’r chweched, cytuna "
        "awduron ar ei hanes, roedd Llanilltud Fawr yn ôl pob tebyg yn gartref i un o ganolfannau dysg cynharaf Prydain.[[cite:fin2-medievalists-llanilltud]]",
        "## Enw Illtud ar Draws Cymru",
        "Ceir eglwysi a enwyd ar ôl Illtud yn bennaf yng Ngwent a Morgannwg, gydag eraill yn Llanelltyd ym Meirionnydd a thros "
        "y môr yn Llydaw, lle caiff ei anrhydeddu’n un o’r saint a ddaeth o Gymru.[[cite:g08-dwb-illtud]] Ei ddydd yw 6 "
        "Tachwedd.[[cite:g38-bg-illtud]] Ond hon yw ei eglwys ei hun, mam y cyfan.",
        "## Ymweld ag Eglwys Illtud",
        "Saif yr eglwys yn ei phant islaw’r dref, yn Llanilltud Fawr, cartref cymuned Illtud, lle ymgasglai ei ysgolheigion bymtheg canrif yn ôl. Gerllaw, ar gyrion y dref, mae olion fila Rufeinig Caermead, y fwyaf ym "
        "Morgannwg, a gafwyd yn 1887–88. Tŷ wedi’i godi o gwmpas dau gwrt ydoedd, tua 78 metr wrth 73, gyda muriau peintiedig a llawr mosaig patrymog yn ei res ogleddol a chyfres o faddonau yn ei res orllewinol, ac mae ei ddarnau arian a’i grochenwaith yn rhedeg o’r ail ganrif i’r bedwaredd: roedd Brythoniaid yr arfordir hwn yn byw’n gysurus yma ymhell cyn i Illtud ddod.[[cite:g08-coflein-caermead]] Ewch i mewn, chwiliwch am Gapel Galilea, a darllenwch yr "
        "enwau a dorrwyd yn y meini: Illtud, Samson, Hywel, Ithel. Maent ymhlith y geiriau ysgrifenedig hynaf yng Nghymru, yn dal i sefyll yn eglwys y sant a enwant.",
        "Bymtheg canrif wedi i Illtud gasglu ei ysgolheigion yma, mae ei eglwys yn dal i sefyll yn eu tref. Cododd brenhinoedd "
        "ac abadau eu croesau ynddi, llosgodd herwyr hi, rhoddodd y Normaniaid ei chyfoeth i ffwrdd a chloddiodd Iolo ei "
        "philer claddedig o’r ddaear, ac mae’n dal i gadw enw’r marchog a ddaeth yn athro’r saint. Gelwir Llanilltud Fawr, "
        "llan fawr Illtud, yn gywir yn ysgol gyntaf Prydain.[[cite:g08-vale-stilltud,g83-nct-llanilltud]]",
        "-> place-llanilltud.html | Llanilltud Fawr, mynachlog a thref Illtud",
    ],
)
