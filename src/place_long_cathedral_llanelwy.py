"""Eglwys Gadeiriol Llanelwy, St Asaph Cathedral: the ten-minute page, the next of the cathedrals (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"; 28 Nov "Do them all"). Same format as
src/place_long.py; the place id is "llanelwy". This text takes the place of the older LONG["llanelwy"]
(place_long_saints_b.py), GROW["llanelwy"] (place_grow_saints_b.py) and ADD["place:llanelwy"] (five_b24b.py), which are
folded in here; their CITES stay where they were.

New source, prefix sac-: Cadw's full listed-building report 1460 (read 30 Nov 2026). Samuel Lewis's St Asaph entry
(f24b-lewis-asaph, t3a-lewis-stasaph) was read again for the bishops, Anian's plan to move to Rhuddlan, the war of 1402,
the Civil War and Bishop John Owen. House rules (EDITORIAL.md): Cyndeyrn and Asaph told proudly; Owain Glyndŵr's war
told as Lewis and Cadw give it, with Bishop Trefor coming over to Owain; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["sac-cadw-full"] = src(
    "Cadw listed building 1460", "Adeilad rhestredig Cadw 1460", "Cathedral Church of St Asaph (listed building 1460), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "The monastery was founded by St Kentigern of Glasgow about 560 and continued under St Asaph; the see was "
    "re-established in 1143 and a Norman cathedral built; the Early English choir was probably built about 1239; attacks by "
    "royal troops in 1245 and 1282 led to a rebuilding thought to have begun in 1284 under Bishop Anian and to have gone on "
    "until 1381; the main part of this work is dated about 1310–20 and given to Master Henry of Ellerton, from likenesses "
    "with Caernarfon Castle; the central tower was added in 1391–2 by Robert Fagan and the cathedral was burnt ten years "
    "later in the war of Owain Glyndŵr; restoration was completed under Bishop Redman in 1482; the top of the tower was "
    "blown down on 2 February 1714; the chapter house was pulled down in 1778–9; Lewis Wyatt lowered the nave ceiling about "
    "1822; Sir George Gilbert Scott’s full restoration of 1867–75 removed many later changes; C. M. Oldrid Scott restored "
    "the tower in 1929–32; the vestry wing came in the restoration of 1956–70; inside are the late fifteenth-century choir "
    "stalls, the only surviving canopied stalls in Wales, possibly by William Frankelin, a reredos of 1871, an iron chest of "
    "1738, glass of about 1800 by Francis Eginton and the effigy probably of Bishop Anian II (died 1293); a round-arched "
    "Norman door on the north side once led to the chapter house; St Asaph is the smallest cathedral in England and Wales.",
    "Sefydlwyd y fynachlog gan Gyndeyrn Sant o Glasgow tua 560 a pharhaodd dan Asaff Sant; ailsefydlwyd yr esgobaeth yn "
    "1143 a chodwyd eglwys gadeiriol Normanaidd; codwyd y côr Seisnig Cynnar tua 1239 mae’n debyg; arweiniodd ymosodiadau "
    "gan filwyr y brenin yn 1245 a 1282 at ailgodi y tybir iddo ddechrau yn 1284 dan yr Esgob Anian a pharhau hyd 1381; "
    "dyddir prif ran y gwaith hwn tua 1310–20 a’i roi i’r Meistr Henry o Ellerton, ar sail tebygrwydd i Gastell Caernarfon; "
    "ychwanegwyd y tŵr canol yn 1391–2 gan Robert Fagan a llosgwyd yr eglwys gadeiriol ddeng mlynedd wedyn yn rhyfel Owain "
    "Glyndŵr; cwblhawyd yr adfer dan yr Esgob Redman yn 1482; chwythwyd pen y tŵr i lawr ar 2 Chwefror 1714; tynnwyd y "
    "cabidyldy i lawr yn 1778–9; gostyngodd Lewis Wyatt nenfwd corff yr eglwys tua 1822; dileodd adferiad llawn Syr George "
    "Gilbert Scott yn 1867–75 lawer o’r newidiadau diweddarach; adferodd C. M. Oldrid Scott y tŵr yn 1929–32; daeth adain y "
    "festri yn adferiad 1956–70; y tu mewn mae seddau’r côr o ddiwedd y bymthegfed ganrif, yr unig seddau canopïog sydd wedi "
    "goroesi yng Nghymru, efallai gan William Frankelin, reredos o 1871, cist haearn o 1738, gwydr o tua 1800 gan Francis "
    "Eginton a delw’r Esgob Anian II, mae’n debyg (bu farw 1293); arweiniai drws Normanaidd bwa crwn ar yr ochr ogleddol "
    "unwaith i’r cabidyldy; Llanelwy yw’r eglwys gadeiriol leiaf yng Nghymru a Lloegr.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1460")

LONG["llanelwy"] = dict(
    en=[
        "Llanelwy, St Asaph, stands on a low hill between the rivers Elwy and Clwyd, in the green Vale of Clwyd. Its cathedral "
        "is the church of Cyndeyrn and Asaph, and it is the smallest cathedral in England and Wales, yet few buildings in the "
        "land hold more of the story of the Cymry (the Welsh). Here Geoffrey of Monmouth was bishop, here Bishop Anian stood "
        "with his own people against a king, and here is kept the Bible of William Morgan, who gave the Welsh people the whole "
        "Bible in their own tongue.[[cite:sac-cadw-full,lp-llanelwy-coflein,g24-itb-stasaph,g27-ciw-stasaph,g80-bbc-bible1588]]",
        "|| Founded | By Cyndeyrn, about AD 560, then Asaph[[cite:sac-cadw-full,g24-stasaph-history]]",
        "|| Rebuilt | From 1284 under Bishop Anian, finished 1381[[cite:sac-cadw-full]]",
        "|| Famous bishops | Geoffrey of Monmouth, William Morgan[[cite:g07-dwb-geoffrey,g80-dwb-morgan]]",
        "|| Treasure | William Morgan’s Welsh Bible of 1588[[cite:g27-ciw-stasaph]]",
        "|| Size | The smallest cathedral in England and Wales[[cite:sac-cadw-full]]",
        "## The Hill of Bryn Paulin",
        "The story of the place begins even before the saints. The hill on which the upper city stands, and the township of the "
        "cathedral, were called Bryn Paulin, and Samuel Lewis recorded that, from that name, from Roman coins found here and "
        "from a lookout on the hill called Bron y Wylfa, ‘the watch hill’, some writers thought that Suetonius Paulinus had "
        "camped here on his march to Môn.[[cite:f24b-lewis-asaph]] It is a strong place between two rivers, and from it the "
        "eye runs down the whole Vale of Clwyd to Denbigh and Rhuddlan and the sea.",
        "## Cyndeyrn Comes from the North",
        "Cyndeyrn, Kentigern, is the founder of Glasgow, where he lived in a cell where the Molendinar Burn meets the Clyde. "
        "Driven from the north by a heathen king, he came south by Carlisle, stayed with Dewi, and came at last into Gwynedd.[[cite:ps-cyndeyrn,g29-lbs-cyndeyrn,g63-ce-kentigern]] "
        "Lewis tells how he was welcomed by Caswallon, uncle of Maelgwn Gwynedd, and given the pleasant land between the Elwy "
        "and the Clwyd. There he built a church of wood and a monastery said to have held 965 brethren, some given to teaching "
        "and the services of the church and the rest to labour in the fields.[[cite:t3a-lewis-stasaph]]",
        "Maelgwn, whose court was at Deganwy on the Conwy, came to favour the house, endowed the see with lands and gave it "
        "many freedoms.[[cite:t3a-lewis-stasaph]] When Rhydderch Hael, king of the Britons of the north, called Cyndeyrn home, "
        "he left Asaph in his place. Glasgow Cathedral stands over Cyndeyrn’s grave, the story of the queen’s ring found in a "
        "salmon is on that city’s arms, and his feast is on 13 January.[[cite:ps-cyndeyrn,g29-lbs-cyndeyrn,g64-lbs-kentigern-ring]] "
        "So the two great churches of the Britons, on the Clyde and on the Elwy, share one founder.",
        "## Asaph and the Burning Coals",
        "Asaph was a son of Sawyl Penuchel and a grandson of Pabo Post Prydain, of the royal line of the north. As a boy, it is "
        "told, he carried burning coals in his apron to his master without harm, and Cyndeyrn knew from that sign that God was "
        "with him. He was made bishop in 573, after the battle of Arfderydd, and Llanasa, near the sea, keeps his name.[[cite:g63-lbs-asaph,g63-ce-asaph,g24-stasaph-history]] "
        "He died in 596, by tradition on 1 May, and was buried in his own church. His grave there, Lewis wrote, did more than "
        "anything to give the cathedral its fame for holiness, and the city has carried his name in English ever since.[[cite:f24b-lewis-asaph]]",
        "## Five Hundred Hidden Years",
        "Lying near the border, and between the kingdoms of Gwynedd and Powys, the church was often in the path of armies, and "
        "the records of the bishops after Asaph for nearly five hundred years are lost.[[cite:t3a-lewis-stasaph]] Yet "
        "something of them survives. A bishop of Llanelwy, Lewis says, was among the British bishops who met Augustine in AD "
        "601, and Chebur is said to have gone with the learned men who took the laws of Hywel Dda to "
        "Rome in AD 940.[[cite:f24b-lewis-asaph]]",
        "Lewis also tells that a church of stone was begun here in 1016 with English gifts, and finished under Cnut. The gifts "
        "were meant to win the Cymry over, but they would not be won: they sent the Saxon clergy away and kept their church "
        "their own.[[cite:t3a-lewis-stasaph]] I find that one of the proudest moments in the long story of the place.",
        "## The Normans and Geoffrey of Monmouth",
        "After the Norman Conquest the city was laid waste and almost emptied, the bishops were plundered and the see stood "
        "empty for years.[[cite:t3a-lewis-stasaph]] It was set up again in 1143, and a Norman cathedral was raised, of which a "
        "round-arched doorway still survives on the north side, where it once led into the chapter house.[[cite:sac-cadw-full]] "
        "In 1152 the bishop’s chair passed to Galfrid ab Arthur, Geoffrey of Monmouth, the author of the History of the Kings "
        "of Britain, the book that carried the story of Brutus and Arthur across the whole of Europe. He held the see until his "
        "death in 1155.[[cite:t3a-lewis-stasaph,g07-dwb-geoffrey]]",
        "## Owain Gwynedd at Cil Owain",
        "When Henry II invaded north Wales in 1157, Owain Gwynedd camped for a time at a hamlet in this parish, afterwards called "
        "Cil Owain, ‘Owain’s retreat’. As the enemy drew near he moved to a stronger place at Bryn y Pin, five miles west of the "
        "city, and came down from there again and again to skirmish with the English.[[cite:t3a-lewis-stasaph]] The fields "
        "around the cathedral saw the prince of Gwynedd hold his own against the king of England himself.",
        "## Bishops Who Stood with Their People",
        "In 1241 a peace between Henry III and Dafydd ap Llywelyn was signed for Dafydd by the bishops of Bangor and Llanelwy at "
        "Alnet, on the Elwy near the city. When war came again in 1247 both bishops stood with their own people. Their "
        "churches were destroyed and their lands laid waste, so that they had to leave their sees and live on alms.[[cite:f24b-lewis-asaph]] "
        "Few things show better that the church of Llanelwy was a Welsh church, standing with Gwynedd in its hardest years.",
        "The next bishop, Anian, was consecrated in 1249, and his second successor, also named Anian, was a Dominican friar of "
        "Nannau, whom the Welsh called y Brawd Du o Nannau, ‘the black brother of Nannau’.[[cite:t3a-lewis-stasaph]] Royal "
        "troops attacked the cathedral in 1245 and again in 1282, when it was burnt with the houses of the clergy.[[cite:sac-cadw-full,t3a-lewis-stasaph]]",
        "## Anian Rebuilds on the Old Ground",
        "After the burning of 1282 Anian thought of moving his cathedral to Rhuddlan, about three miles away, where a walled town "
        "could shelter it. Edward I offered a site and a thousand marks towards the building. But the move never happened. "
        "Lewis gives three reasons that have been put forward: the love of the people for the ancient place where Asaph lay, "
        "the death of the Pope whose leave was needed, and letters from the archbishop urging the bishop and canons to build "
        "again where they were.[[cite:t3a-lewis-stasaph]]",
        "So in 1284 the rebuilding began on the old ground, and it went on until 1381. Much of the stone church we see today "
        "is the work of about 1310 to 1320, given to Master Henry of Ellerton, because its details are so like those of "
        "Caernarfon Castle. The crossing arches, Cadw says, are a fine example of early fourteenth-century work, and Anian’s "
        "carved effigy, with a lion at his feet, lies in the south aisle.[[cite:sac-cadw-full,lp-llanelwy-coflein]]",
        "## The Tower and the War of Owain Glyndŵr",
        "The central tower was added in 1391 and 1392 by Robert Fagan.[[cite:sac-cadw-full]] Within ten years all Wales was at "
        "war. Bishop John Trefor had taken the side of Henry IV, and in the war of Owain Glyndŵr the cathedral was burnt, with "
        "only its outer walls left standing, and the canons’ houses and the bishop’s palace with it.[[cite:sac-cadw-full,t3a-lewis-stasaph]] "
        "Yet the story has a turn that I always like to tell. As the rising grew, Trefor himself came over to Owain, was put "
        "out of his see for it by the English, and served Owain as his envoy abroad until he died in 1410.[[cite:t3a-lewis-stasaph]]",
        "The church lay in ruin for many years. Bishop Richard Redman rebuilt it with the help of the gentry of the country "
        "around, and the work was completed in 1482.[[cite:sac-cadw-full,t3a-lewis-stasaph]] Nearly a century after the "
        "war, Bishop Dafydd ab Owain rebuilt the palace and built a wooden bridge over the Clwyd, later rebuilt in stone and "
        "still called Pont Dafydd Esgob. He was buried in the cathedral in 1512.[[cite:t3a-lewis-stasaph]]",
        "## The Stalls of the Choir",
        "From those years of rebuilding comes the greatest treasure of the choir. Its stalls of the late fifteenth century, "
        "with tall vaulted canopies, pinnacles, carved leaves and misericords beneath the seats, are the only canopied stalls "
        "of their kind to survive anywhere in Wales.[[cite:sac-cadw-full,g24-cadw-stasaph-cathedral]] They may be the work "
        "of William Frankelin. Scott renewed their carved backs and added a stall at either end and the bishop’s throne, but "
        "the canopies themselves are medieval.[[cite:sac-cadw-full]]",
        "## William Morgan and the Bible in Cymraeg",
        "In 1588 William Morgan, vicar of Llanrhaeadr-ym-Mochnant, gave the Cymry the whole Bible in their own language, the "
        "first complete translation of the Bible into Cymraeg (Welsh). It is the book that, more than any other, kept the "
        "language strong and fixed its standard for the centuries to come.[[cite:g80-dwb-morgan,g80-bbc-bible1588]] After "
        "his Bible he gave the Welsh their Book of Common Prayer of 1599, with the help of John Davies.[[cite:g27-gtj-rudimenta]]",
        "Morgan came here from Llandaf as bishop in 1601, and died on 10 September 1604.[[cite:t3a-lewis-stasaph,g74-dwb-wmorgan]] "
        "A copy of his Bible is on show in the cathedral, and in 2019 the UK Government’s new building in Cardiff was named "
        "Tŷ William Morgan in his honour.[[cite:g27-ciw-stasaph,g27-govuk-tywm2019]]",
        "## Richard Parry and John Davies",
        "His successor, Richard Parry, was consecrated bishop of Llanelwy on 30 December 1604. He is remembered for the revised "
        "Welsh Bible of 1620 and Prayer Book of 1621, though his brother-in-law, Dr John Davies of Mallwyd, did most of the "
        "work.[[cite:k6-parry-dwb]] The Bible of 1620 is the one the Cymry read for centuries after, so that two "
        "bishops of this one small cathedral gave Wales the Bible it lived by. Parry died at Dyserth in 1623.[[cite:k6-parry-dwb]]",
        "## Preaching in Cymraeg",
        "The next bishop, John Owen, began the custom of preaching in Cymraeg in the parish church of the city. He repaired the "
        "cathedral, set a great organ in it, paved the road between the cathedral and the parish church and enlarged the "
        "palace. He lived to see the parliament take the income of the see, died near the city in 1651, and was buried quietly "
        "beneath the bishop’s throne.[[cite:t3a-lewis-stasaph]]",
        "## The Civil War and the Storm",
        "The Civil War brought hard times. The income of the see was taken, the cathedral was used as a stable for horses and "
        "oxen, and the palace became a tavern.[[cite:t3a-lewis-stasaph]] After the Restoration Bishop George Griffith set the "
        "cathedral right, and Bishop Isaac Barrow rebuilt the palace and founded almshouses for eight poor widows. Barrow lies "
        "in a plain tomb by the west door.[[cite:t3a-lewis-stasaph]]",
        "On 2 February 1714 a great storm blew down the top of the tower, which fell into the choir. The bishop and clergy, "
        "with the gentry and clergy of the country around, repaired it at once.[[cite:sac-cadw-full,t3a-lewis-stasaph]] The "
        "choir was remodelled in 1778 and 1779, when the chapter house was pulled down, and about 1822 Lewis Wyatt lowered the "
        "nave ceiling and hid the clerestory windows.[[cite:sac-cadw-full]]",
        "## The Translators’ Memorial",
        "Outside the cathedral stands the Translators’ Memorial, raised by national subscription and unveiled in 1892. Around "
        "the tall cross stand the statues of William Morgan and of those who helped give Wales its Bible: William Salesbury, "
        "who made the first Welsh dictionary in 1547 and the New Testament of 1567, Bishop Richard Davies, and Dr John Davies "
        "of Mallwyd, whose Dictionarium Duplex of 1632 was the foundation of Welsh scholarship for two hundred years, among "
        "them.[[cite:g80-dwb-morgan,g27-ciw-stasaph,g24-cadw-translators,k6-parry-dwb]] It stands where it should, beside "
        "Morgan’s church, in sight of the stalls where he sat as bishop.",
        "## Scott’s Restoration",
        "Sir George Gilbert Scott, with H. J. Fairclough, gave the cathedral a full restoration between 1867 and 1875. He took "
        "away many of the eighteenth and early nineteenth-century changes, opened the clerestory windows again, put in the great "
        "seven-light east window and the ribbed timber ceiling of the nave, and lined the choir in red and buff stone.[[cite:sac-cadw-full,lp-llanelwy-coflein]] "
        "The reredos of 1871, with its alabaster centre, is by Earp of London, the choir glass by Ward and Hughes is of 1864, "
        "and some older glass of about 1800, by Francis Eginton, was moved to the south transept.[[cite:sac-cadw-full]] "
        "C. M. Oldrid Scott restored the tower and opened up the transepts in 1929 to 1932, and the vestry wing came in the "
        "restoration of 1956 to 1970.[[cite:sac-cadw-full]]",
        "## The First Archbishop of Wales",
        "In 1920 the Church in Wales became a church of its own, no longer part of the Church of England. Its first archbishop "
        "was Alfred George Edwards, bishop of St Asaph since 1889, and he was enthroned as first Archbishop of Wales in this "
        "cathedral on 1 June 1920. He died in 1937 and is buried at St Asaph.[[cite:td2611l-dwb-edwards]] So the little "
        "cathedral that had sent its bishop to meet Augustine thirteen centuries before saw the Welsh church stand on its "
        "own once more.",
        "## Music in the Cathedral",
        "In modern times the cathedral has become a home of music too. In 1972 the composer William Mathias, one of the "
        "foremost Welsh composers of the twentieth century, founded the North Wales Music Festival at St Asaph, and he was its "
        "musical director until his death.[[cite:pm-wmat-dwb]]",
        "## Visiting Llanelwy",
        "The cathedral stands at the top of the hill and looks down over the city from the west.[[cite:sac-cadw-full]] It is a "
        "plain cross-shaped church with a low battlemented tower over the crossing. Lewis measured it at 179 feet from east to "
        "west, with a nave of 119 feet and a tower 93 feet high.[[cite:t3a-lewis-stasaph]] Come in by the north door. Look up at "
        "the great west window of six lights with its flowing tracery, walk down the nave to the crossing arches, and then "
        "into the choir to see the canopied stalls and the bishop’s throne.[[cite:sac-cadw-full]]",
        "In the north transept are the organ and the Translators’ Chapel, and in the south transept, once the bishop’s court, "
        "is the Lady Chapel. A course of stones set on end at about the height of the arches may show how tall the Norman "
        "church once stood.[[cite:sac-cadw-full]] In the south aisle lies Bishop Anian beneath his low canopy, and near him are "
        "the monuments of Dean Shipley and of Sir John and Lady Williams, with their tall angels by Westmacott.[[cite:sac-cadw-full]] "
        "Then go outside to the Translators’ Memorial and look back at the church.",
        "From Cyndeyrn’s church of wood to William Morgan’s Bible and Mathias’s festival, the little cathedral on the Elwy has "
        "served the Cymry since the age of the saints. Burnt in the wars of three kings and a prince, it has been raised again "
        "each time on the ground where Asaph lies, and it keeps, in a building no bigger than many parish churches, the "
        "story of the whole Welsh church.",
        "-> person-cyndeyrn.html | Cyndeyrn, founder of Llanelwy and Glasgow",
        "-> person-william-morgan.html | William Morgan, translator of the Welsh Bible",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Llanelwy ar fryn isel rhwng afonydd Elwy a Chlwyd, yn Nyffryn Clwyd gwyrdd. Ei heglwys gadeiriol yw eglwys "
        "Cyndeyrn ac Asaff, a hi yw’r eglwys gadeiriol leiaf yng Nghymru a Lloegr, ond prin fod adeilad yn y wlad sy’n dal mwy "
        "o hanes y Cymry. Yma bu Sieffre o Fynwy yn esgob, yma safodd yr Esgob Anian gyda’i bobl ei hun yn erbyn brenin, ac yma "
        "cedwir Beibl William Morgan, a roddodd y Beibl cyfan i bobl Cymru yn eu hiaith eu hunain.[[cite:sac-cadw-full,lp-llanelwy-coflein,g24-itb-stasaph,g27-ciw-stasaph,g80-bbc-bible1588]]",
        "|| Sefydlwyd | Gan Gyndeyrn, tua 560 OC, yna Asaff[[cite:sac-cadw-full,g24-stasaph-history]]",
        "|| Ailgodwyd | O 1284 dan yr Esgob Anian, gorffennwyd 1381[[cite:sac-cadw-full]]",
        "|| Esgobion enwog | Sieffre o Fynwy, William Morgan[[cite:g07-dwb-geoffrey,g80-dwb-morgan]]",
        "|| Trysor | Beibl Cymraeg William Morgan, 1588[[cite:g27-ciw-stasaph]]",
        "|| Maint | Yr eglwys gadeiriol leiaf yng Nghymru a Lloegr[[cite:sac-cadw-full]]",
        "## Bryn Paulin",
        "Mae hanes y lle’n dechrau hyd yn oed cyn y saint. Gelwid y bryn y saif y ddinas uchaf arno, a threfgordd yr eglwys "
        "gadeiriol, yn Bryn Paulin, a chofnododd Samuel Lewis fod rhai awduron, o’r enw hwnnw, o ddarnau arian Rhufeinig a "
        "gafwyd yma ac o wylfa ar y bryn a elwir Bron y Wylfa, yn tybio i Suetonius Paulinus wersylla yma ar ei daith i Fôn.[[cite:f24b-lewis-asaph]] "
        "Mae’n lle cadarn rhwng dwy afon, ac ohono mae’r llygad yn rhedeg i lawr Dyffryn Clwyd i gyd hyd Ddinbych a Rhuddlan a’r môr.",
        "## Cyndeyrn yn Dod o’r Gogledd",
        "Cyndeyrn yw sylfaenydd Glasgow, lle bu’n byw mewn cell lle mae nant Molendinar yn cyfarfod â’r Clud. Wedi’i yrru o’r "
        "gogledd gan frenin paganaidd, daeth i’r de heibio Caerliwelydd, arhosodd gyda Dewi, a daeth o’r diwedd i "
        "Wynedd.[[cite:ps-cyndeyrn,g29-lbs-cyndeyrn,g63-ce-kentigern]] Mae Lewis yn adrodd sut y croesawyd ef gan Gaswallon, "
        "ewythr Maelgwn Gwynedd, a chael y tir hyfryd rhwng Elwy a Chlwyd. Yno cododd eglwys o bren a mynachlog y dywedir iddi "
        "ddal 965 o frodyr, rhai’n ymroi i ddysgu ac i wasanaethau’r eglwys a’r gweddill i lafur yn y caeau.[[cite:t3a-lewis-stasaph]]",
        "Daeth Maelgwn, yr oedd ei lys yn Neganwy ar lan Conwy, i ffafrio’r tŷ, gwaddolodd yr esgobaeth â thiroedd a rhoi iddi "
        "lawer o ryddfreintiau.[[cite:t3a-lewis-stasaph]] Pan alwodd Rhydderch Hael, brenin Brythoniaid y gogledd, Gyndeyrn "
        "adref, gadawodd Asaff yn ei le. Saif Eglwys Gadeiriol Glasgow dros fedd Cyndeyrn, mae hanes modrwy’r frenhines a gafwyd "
        "mewn eog ar arfbais y ddinas honno, ac mae ei ŵyl ar 13 Ionawr.[[cite:ps-cyndeyrn,g29-lbs-cyndeyrn,g64-lbs-kentigern-ring]] "
        "Felly mae dwy eglwys fawr y Brythoniaid, ar lan Clud ac ar lan Elwy, yn rhannu un sylfaenydd.",
        "## Asaff a’r Marwor",
        "Roedd Asaff yn fab i Sawyl Penuchel ac yn ŵyr i Pabo Post Prydain, o linach frenhinol y gogledd. Yn fachgen, meddir, "
        "cariodd farwor llosg yn ei ffedog at ei athro heb niwed, a gwyddai Cyndeyrn o’r arwydd hwnnw fod Duw gydag ef. Fe’i "
        "gwnaed yn esgob yn 573, wedi brwydr Arfderydd, ac mae Llanasa, ger y môr, yn cadw ei enw.[[cite:g63-lbs-asaph,g63-ce-asaph,g24-stasaph-history]] "
        "Bu farw yn 596, yn ôl traddodiad ar 1 Mai, a chladdwyd ef yn ei eglwys ei hun. Ei fedd yno, ysgrifennodd Lewis, a wnaeth "
        "fwy na dim i roi i’r eglwys gadeiriol ei henw am sancteiddrwydd, ac mae’r ddinas wedi dwyn ei enw yn Saesneg byth ers hynny.[[cite:f24b-lewis-asaph]]",
        "## Pum Can Mlynedd Cudd",
        "Gan ei bod ger y ffin, a rhwng teyrnasoedd Gwynedd a Phowys, roedd yr eglwys yn aml yn llwybr byddinoedd, a chollwyd "
        "cofnodion yr esgobion wedi Asaff am bron i bum can mlynedd.[[cite:t3a-lewis-stasaph]] Eto mae rhywbeth ohonynt yn "
        "goroesi. Roedd esgob Llanelwy, medd Lewis, ymhlith esgobion y Brythoniaid a gyfarfu ag Awstin yn 601 OC, a "
        "dywedir i Chebur fynd gyda’r gwŷr dysgedig a aeth â chyfreithiau Hywel Dda i Rufain yn 940 OC.[[cite:f24b-lewis-asaph]]",
        "Dywed Lewis hefyd i eglwys o garreg gael ei dechrau yma yn 1016 â rhoddion o Loegr, a’i gorffen dan Cnut. Bwriad y "
        "rhoddion oedd ennill y Cymry, ond nid oedd modd eu hennill: anfonasant y clerigwyr Seisnig ymaith a chadw eu heglwys "
        "yn eiddo iddynt eu hunain.[[cite:t3a-lewis-stasaph]] I mi dyna un o eiliadau balchaf hanes hir y lle.",
        "## Y Normaniaid a Sieffre o Fynwy",
        "Wedi’r Goresgyniad Normanaidd anrheithiwyd y ddinas a’i gwagio bron, ysbeiliwyd yr esgobion a bu’r esgobaeth yn wag am "
        "flynyddoedd.[[cite:t3a-lewis-stasaph]] Fe’i hailsefydlwyd yn 1143, a chodwyd eglwys gadeiriol Normanaidd, ac mae drws "
        "bwa crwn ohoni’n goroesi ar yr ochr ogleddol, lle’r arweiniai unwaith i’r cabidyldy.[[cite:sac-cadw-full]] Yn 1152 "
        "aeth cadair yr esgob i Galfrid ab Arthur, Sieffre o Fynwy, awdur Hanes Brenhinoedd Prydain, y llyfr a gariodd hanes "
        "Brutus ac Arthur drwy Ewrop gyfan. Daliodd yr esgobaeth hyd ei farw yn 1155.[[cite:t3a-lewis-stasaph,g07-dwb-geoffrey]]",
        "## Owain Gwynedd yng Nghil Owain",
        "Pan ymosododd Harri II ar ogledd Cymru yn 1157, gwersyllodd Owain Gwynedd am gyfnod mewn pentrefan yn y plwyf a elwid "
        "wedyn yn Gil Owain. Wrth i’r gelyn nesáu symudodd i le cadarnach ym Mryn y Pin, bum milltir i’r gorllewin o’r ddinas, "
        "a disgyn oddi yno dro ar ôl tro i ymladd â’r Saeson.[[cite:t3a-lewis-stasaph]] Gwelodd y caeau o gwmpas yr eglwys "
        "gadeiriol dywysog Gwynedd yn dal ei dir yn erbyn brenin Lloegr ei hun.",
        "## Esgobion a Safodd gyda’u Pobl",
        "Yn 1241 llofnodwyd heddwch rhwng Harri III a Dafydd ap Llywelyn ar ran Dafydd gan esgobion Bangor a Llanelwy yn Alnet, "
        "ar lan Elwy ger y ddinas. Pan ddaeth rhyfel eto yn 1247 safodd y ddau esgob gyda’u pobl eu hunain. Dinistriwyd eu "
        "heglwysi ac anrheithiwyd eu tiroedd, fel y bu raid iddynt adael eu hesgobaethau a byw ar elusen.[[cite:f24b-lewis-asaph]] "
        "Prin fod dim yn dangos yn well mai eglwys Gymreig oedd eglwys Llanelwy, yn sefyll gyda Gwynedd yn ei blynyddoedd caletaf.",
        "Cysegrwyd yr esgob nesaf, Anian, yn 1249, ac roedd ei ail olynydd, a elwid hefyd yn Anian, yn frawd Dominicaidd o "
        "Nannau, a alwai’r Cymry y Brawd Du o Nannau.[[cite:t3a-lewis-stasaph]] Ymosododd milwyr y brenin ar yr eglwys "
        "gadeiriol yn 1245 ac eto yn 1282, pan losgwyd hi gyda thai’r clerigwyr.[[cite:sac-cadw-full,t3a-lewis-stasaph]]",
        "## Anian yn Ailgodi ar yr Hen Dir",
        "Wedi llosgi 1282 meddyliodd Anian am symud ei eglwys gadeiriol i Ruddlan, tua thair milltir i ffwrdd, lle gallai tref "
        "gaerog ei chysgodi. Cynigiodd Edward I safle a mil o farciau tuag at yr adeiladu. Ond ni ddigwyddodd y symud erioed. "
        "Mae Lewis yn rhoi tri rheswm a gynigiwyd: cariad y bobl at yr hen le lle gorwedd Asaff, marw’r Pab yr oedd angen ei "
        "ganiatâd, a llythyrau gan yr archesgob yn annog yr esgob a’r canoniaid i adeiladu eto lle’r oeddent.[[cite:t3a-lewis-stasaph]]",
        "Felly yn 1284 dechreuodd yr ailgodi ar yr hen dir, a pharhaodd hyd 1381. Gwaith tua 1310 i 1320 yw llawer o’r eglwys "
        "garreg a welwn heddiw, a roddir i’r Meistr Henry o Ellerton, am fod ei manylion mor debyg i rai Castell Caernarfon. Mae "
        "bwâu’r groesfa, medd Cadw, yn enghraifft gain o waith dechrau’r bedwaredd ganrif ar ddeg, a gorwedd delw gerfiedig "
        "Anian, gyda llew wrth ei draed, yn yr eil ddeheuol.[[cite:sac-cadw-full,lp-llanelwy-coflein]]",
        "## Y Tŵr a Rhyfel Owain Glyndŵr",
        "Ychwanegwyd y tŵr canol yn 1391 a 1392 gan Robert Fagan.[[cite:sac-cadw-full]] O fewn deng mlynedd roedd Cymru gyfan "
        "mewn rhyfel. Roedd yr Esgob John Trefor wedi ochri â Harri IV, ac yn rhyfel Owain Glyndŵr llosgwyd yr eglwys "
        "gadeiriol, gan adael dim ond ei muriau allanol yn sefyll, a thai’r canoniaid a phlas yr esgob gyda hi.[[cite:sac-cadw-full,t3a-lewis-stasaph]] "
        "Eto mae tro yn yr hanes y byddaf bob amser yn hoffi ei adrodd. Wrth i’r gwrthryfel dyfu, daeth Trefor ei hun drosodd at "
        "Owain, fe’i diswyddwyd o’i esgobaeth am hynny gan y Saeson, a gwasanaethodd Owain yn llysgennad iddo dramor hyd ei farw yn 1410.[[cite:t3a-lewis-stasaph]]",
        "Bu’r eglwys yn adfail am flynyddoedd lawer. Ailgododd yr Esgob Richard Redman hi gyda help bonedd y wlad o gwmpas, a "
        "chwblhawyd y gwaith yn 1482.[[cite:sac-cadw-full,t3a-lewis-stasaph]] Bron i ganrif wedi’r rhyfel, ailgododd yr Esgob "
        "Dafydd ab Owain y plas ac adeiladu pont bren dros afon Clwyd, a ailgodwyd wedyn mewn carreg ac a elwir o hyd yn Bont "
        "Dafydd Esgob. Fe’i claddwyd yn yr eglwys gadeiriol yn 1512.[[cite:t3a-lewis-stasaph]]",
        "## Seddau’r Côr",
        "O’r blynyddoedd ailgodi hynny y daw trysor mwyaf y côr. Ei seddau o ddiwedd y bymthegfed ganrif, gyda chanopïau uchel "
        "bwaog, pinaclau, dail cerfiedig a misericordiau dan y seddau, yw’r unig seddau canopïog o’u bath i oroesi yn unman yng "
        "Nghymru.[[cite:sac-cadw-full,g24-cadw-stasaph-cathedral]] Efallai mai gwaith William Frankelin ydynt. Adnewyddodd "
        "Scott eu cefnau cerfiedig ac ychwanegu sedd ym mhob pen a gorsedd yr esgob, ond canoloesol yw’r canopïau eu hunain.[[cite:sac-cadw-full]]",
        "## William Morgan a’r Beibl Cymraeg",
        "Yn 1588 rhoddodd William Morgan, ficer Llanrhaeadr-ym-Mochnant, y Beibl cyfan i’r Cymry yn eu hiaith eu hunain, y "
        "cyfieithiad cyflawn cyntaf o’r Beibl i’r Gymraeg. Dyma’r llyfr a gadwodd yr iaith yn gryf, yn fwy nag unrhyw un arall, "
        "a gosod ei safon am y canrifoedd i ddod.[[cite:g80-dwb-morgan,g80-bbc-bible1588]] Wedi ei Feibl, rhoddodd Lyfr Gweddi "
        "Gyffredin 1599 i’r Cymry, gyda help John Davies.[[cite:g27-gtj-rudimenta]]",
        "Daeth Morgan yma o Landaf yn esgob yn 1601, a bu farw ar 10 Medi 1604.[[cite:t3a-lewis-stasaph,g74-dwb-wmorgan]] Mae "
        "copi o’i Feibl i’w weld yn yr eglwys gadeiriol, ac yn 2019 enwyd adeilad newydd Llywodraeth y DU yng Nghaerdydd yn Dŷ "
        "William Morgan er anrhydedd iddo.[[cite:g27-ciw-stasaph,g27-govuk-tywm2019]]",
        "## Richard Parry a John Davies",
        "Cysegrwyd ei olynydd, Richard Parry, yn esgob Llanelwy ar 30 Rhagfyr 1604. Fe’i cofir am Feibl Cymraeg diwygiedig 1620 "
        "a Llyfr Gweddi 1621, er mai ei frawd-yng-nghyfraith, Dr John Davies o Fallwyd, a wnaeth y rhan fwyaf o’r gwaith.[[cite:k6-parry-dwb]] "
        "Beibl 1620 yw’r un a ddarllenodd y Cymry am ganrifoedd wedyn, fel y rhoddodd dau esgob o’r un eglwys gadeiriol "
        "fach hon i Gymru’r Beibl y bu’n byw wrtho. Bu farw Parry yn Nyserth yn 1623.[[cite:k6-parry-dwb]]",
        "## Pregethu yn Gymraeg",
        "Dechreuodd yr esgob nesaf, John Owen, yr arfer o bregethu yn Gymraeg yn eglwys blwyf y ddinas. Atgyweiriodd yr eglwys "
        "gadeiriol, gosod organ fawr ynddi, palmantu’r ffordd rhwng yr eglwys gadeiriol a’r eglwys blwyf ac ehangu’r plas. Bu "
        "fyw i weld y senedd yn cymryd incwm yr esgobaeth, bu farw ger y ddinas yn 1651, a chladdwyd ef yn dawel dan orsedd yr esgob.[[cite:t3a-lewis-stasaph]]",
        "## Y Rhyfel Cartref a’r Storm",
        "Daeth y Rhyfel Cartref ag amserau caled. Cymerwyd incwm yr esgobaeth, defnyddiwyd yr eglwys gadeiriol yn stabl i geffylau "
        "ac ychen, a daeth y plas yn dafarn.[[cite:t3a-lewis-stasaph]] Wedi’r Adferiad rhoddodd yr Esgob George Griffith yr "
        "eglwys gadeiriol yn ei threfn, ac ailgododd yr Esgob Isaac Barrow y plas a sefydlu elusendai i wyth o weddwon tlawd. "
        "Gorwedd Barrow mewn bedd plaen ger y drws gorllewinol.[[cite:t3a-lewis-stasaph]]",
        "Ar 2 Chwefror 1714 chwythodd storm fawr ben y tŵr i lawr, a syrthiodd i’r côr. Atgyweiriodd yr esgob a’r clerigwyr ef ar "
        "unwaith, gyda bonedd a chlerigwyr y wlad o gwmpas.[[cite:sac-cadw-full,t3a-lewis-stasaph]] Ailwampiwyd y côr yn 1778 a "
        "1779, pan dynnwyd y cabidyldy i lawr, a thua 1822 gostyngodd Lewis Wyatt nenfwd corff yr eglwys a chuddio ffenestri’r "
        "llofft olau.[[cite:sac-cadw-full]]",
        "## Cofeb y Cyfieithwyr",
        "Y tu allan i’r eglwys gadeiriol saif Cofeb y Cyfieithwyr, a godwyd drwy danysgrifiad cenedlaethol ac a ddadorchuddiwyd "
        "yn 1892. O gwmpas y groes uchel saif cerfluniau William Morgan a’r rhai a helpodd i roi ei Beibl i Gymru: William "
        "Salesbury, a wnaeth y geiriadur Cymraeg cyntaf yn 1547 a Thestament Newydd 1567, yr Esgob Richard Davies, a Dr John "
        "Davies o Fallwyd, y bu ei Dictionarium Duplex o 1632 yn sylfaen ysgolheictod Cymraeg am ddau gan mlynedd, yn eu "
        "plith.[[cite:g80-dwb-morgan,g27-ciw-stasaph,g24-cadw-translators,k6-parry-dwb]] Mae’n sefyll lle dylai, wrth ymyl "
        "eglwys Morgan, o fewn golwg i’r seddau lle eisteddai’n esgob.",
        "## Adferiad Scott",
        "Rhoddodd Syr George Gilbert Scott, gyda H. J. Fairclough, adferiad llawn i’r eglwys gadeiriol rhwng 1867 a 1875. "
        "Dileodd lawer o newidiadau’r ddeunawfed ganrif a dechrau’r bedwaredd ganrif ar bymtheg, agor ffenestri’r llofft olau "
        "eto, gosod y ffenestr ddwyreiniol fawr o saith cwarel a nenfwd pren asennog corff yr eglwys, a leinio’r côr â "
        "charreg goch a llwydfelyn.[[cite:sac-cadw-full,lp-llanelwy-coflein]] Gwaith Earp o Lundain yw reredos 1871, gyda’i "
        "chanol alabastr, mae gwydr y côr gan Ward a Hughes o 1864, a symudwyd peth gwydr hŷn o tua 1800, gan Francis "
        "Eginton, i’r transept deheuol.[[cite:sac-cadw-full]] Adferodd C. M. Oldrid Scott y tŵr ac agor y transeptau yn 1929 "
        "i 1932, a daeth adain y festri yn adferiad 1956 i 1970.[[cite:sac-cadw-full]]",
        "## Archesgob Cyntaf Cymru",
        "Yn 1920 daeth yr Eglwys yng Nghymru yn eglwys ar ei phen ei hun, nid yn rhan o Eglwys Loegr mwyach. Ei harchesgob cyntaf "
        "oedd Alfred George Edwards, esgob Llanelwy ers 1889, ac fe’i gorseddwyd yn Archesgob cyntaf Cymru yn yr eglwys "
        "gadeiriol hon ar 1 Mehefin 1920. Bu farw yn 1937 ac mae wedi’i gladdu yn Llanelwy.[[cite:td2611l-dwb-edwards]] Felly "
        "gwelodd yr eglwys gadeiriol fach a anfonodd ei hesgob i gyfarfod ag Awstin dair canrif ar ddeg ynghynt yr eglwys "
        "Gymreig yn sefyll ar ei thraed ei hun unwaith eto.",
        "## Cerddoriaeth yn yr Eglwys Gadeiriol",
        "Yn yr oes fodern daeth yr eglwys gadeiriol yn gartref i gerddoriaeth hefyd. Yn 1972 sefydlodd y cyfansoddwr William "
        "Mathias, un o brif gyfansoddwyr Cymru yn yr ugeinfed ganrif, Ŵyl Gerdd Gogledd Cymru yn Llanelwy, a bu’n gyfarwyddwr "
        "cerdd arni hyd ei farw.[[cite:pm-wmat-dwb]]",
        "## Ymweld â Llanelwy",
        "Saif yr eglwys gadeiriol ar ben y bryn ac edrych i lawr dros y ddinas o’r gorllewin.[[cite:sac-cadw-full]] Eglwys blaen "
        "ar ffurf croes yw hi gyda thŵr isel bylchog dros y groesfa. Mesurodd Lewis hi’n 179 troedfedd o’r dwyrain i’r gorllewin, "
        "gyda chorff 119 troedfedd a thŵr 93 troedfedd o uchder.[[cite:t3a-lewis-stasaph]] Dewch i mewn drwy’r drws gogleddol. "
        "Edrychwch i fyny ar y ffenestr orllewinol fawr o chwe chwarel gyda’i thresi llifeiriol, cerddwch i lawr corff yr eglwys "
        "at fwâu’r groesfa, ac yna i’r côr i weld y seddau canopïog a gorsedd yr esgob.[[cite:sac-cadw-full]]",
        "Yn y transept gogleddol mae’r organ a Chapel y Cyfieithwyr, ac yn y transept deheuol, llys yr esgob gynt, mae Capel Mair. "
        "Efallai fod rhes o gerrig wedi’u gosod ar eu pen tua uchder y bwâu yn dangos pa mor uchel y safai’r eglwys Normanaidd "
        "unwaith.[[cite:sac-cadw-full]] Yn yr eil ddeheuol gorwedd yr Esgob Anian dan ei ganopi isel, a gerllaw mae cofebau’r Deon "
        "Shipley a Syr John a’r Fonesig Williams, gyda’u hangylion tal gan Westmacott.[[cite:sac-cadw-full]] Yna ewch allan at "
        "Gofeb y Cyfieithwyr ac edrych yn ôl ar yr eglwys.",
        "O eglwys bren Cyndeyrn i Feibl William Morgan a gŵyl Mathias, mae’r eglwys gadeiriol fach ar lan Elwy wedi gwasanaethu’r "
        "Cymry ers oes y saint. Fe’i llosgwyd yn rhyfeloedd tri brenin a thywysog, ac fe’i codwyd eto bob tro ar y tir lle gorwedd "
        "Asaff, ac mae’n cadw, mewn adeilad nad yw’n fwy na llawer eglwys blwyf, hanes yr eglwys Gymreig gyfan.",
        "-> person-cyndeyrn.html | Cyndeyrn, sylfaenydd Llanelwy a Glasgow",
        "-> person-william-morgan.html | William Morgan, cyfieithydd y Beibl Cymraeg",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
