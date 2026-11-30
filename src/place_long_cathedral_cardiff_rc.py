"""Eglwys Gadeiriol Fetropolitan Dewi Sant, Caerdydd, the Metropolitan Cathedral of St David, Cardiff: a new ten-minute
page, the first of the Catholic cathedrals (Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches
in Wales"; 28 Nov "Do them all"). Same format as src/place_long.py; the place id is "cardiff-rc-cathedral"
(src/places2.py), so the page is place-cardiff-rc-cathedral.html.

New sources, prefix crc-: Cadw's full listed-building report 13671 and the Taking Stock report on the cathedral by the
Catholic Bishops' Conference and Historic England's Architectural History Practice (both read 30 Nov 2026). The Cardiff
martyrs come from cf-cc-herberts (Cardiff Castle). House rules (EDITORIAL.md): told proudly, the voice is "I", never
"Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["crc-cadw"] = src(
    "Cadw listed building 13671", "Adeilad rhestredig Cadw 13671", "St David’s Roman Catholic Cathedral, Cardiff (listed building 13671), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Built in 1884–1887 by Pugin and Pugin, architects, as a Roman Catholic parish church and raised to cathedral status in "
    "1920; gutted after an incendiary bomb attack in 1941; restored in the 1950s by F. R. Bates, Son and Price and reopened "
    "in 1959; a Gothic building of serious, severe Early English design, with the usual alignment reversed so that the "
    "entrance is in the east gable; coursed rock-faced Pennant stone with red sandstone dressings; an eight-bay nave, a "
    "tall five-light window with geometric tracery and a statue in a niche over the entrance, a four-stage tower with a "
    "low spire and a canopied statue of a saint; inside, an arch-braced and hammer-beam roof of timber and steel, a stone "
    "gallery of three arches over the entrance lobby, an aisleless nave of seven bays with side chapels and confessionals, "
    "a tall sanctuary arch and a round window with honeycomb tracery; late nineteenth-century glass, with the west window "
    "showing visions of the Immaculate Conception witnessed by popes; listed as a rare large-scale Roman Catholic church by "
    "an important nineteenth-century Catholic architect.",
    "Fe’i codwyd yn 1884–1887 gan Pugin a Pugin, penseiri, yn eglwys blwyf Gatholig a’i dyrchafu’n eglwys gadeiriol yn "
    "1920; fe’i diberfeddwyd wedi ymosodiad bom tân yn 1941; fe’i hadferwyd yn y 1950au gan F. R. Bates, Son a Price a’i "
    "hailagor yn 1959; adeilad Gothig o gynllun Seisnig Cynnar difrifol a llym, gyda’r cyfeiriad arferol wedi’i droi fel bod "
    "y fynedfa yn y talcen dwyreiniol; carreg Pennant wyneb-garw mewn cyrsiau gyda chonglfeini tywodfaen coch; corff o wyth "
    "cilfach, ffenestr uchel o bum cwarel gyda thresi geometrig a cherflun mewn cilfach dros y fynedfa, tŵr pedwar llawr gyda "
    "meindwr isel a cherflun sant dan ganopi; y tu mewn, to bwa-brês a thrawst-gordd o bren a dur, oriel garreg o dri bwa dros "
    "y cyntedd, corff heb eiliau o saith cilfach gyda chapeli ochr a chyffesgelloedd, bwa cysegr uchel a ffenestr gron â "
    "thresi diliau mêl; gwydr o ddiwedd y bedwaredd ganrif ar bymtheg, gyda’r ffenestr orllewinol yn dangos gweledigaethau "
    "o’r Beichiogi Difrycheulyd a welwyd gan babau; rhestrwyd fel eglwys Gatholig fawr brin gan bensaer Catholig pwysig o’r "
    "bedwaredd ganrif ar bymtheg.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13671")

CITES["crc-ts"] = src(
    "Taking Stock", "Taking Stock", "Cardiff: Metropolitan Cathedral of St David, Charles Street",
    "Taking Stock: Catholic Churches of England and Wales (Catholic Bishops’ Conference and Architectural History Practice)",
    "Taking Stock: Eglwysi Catholig Cymru a Lloegr (Cynhadledd yr Esgobion Catholig ac Architectural History Practice)",
    "In penal times Catholics in Glamorgan were served by priests from Llanarth Court and by travelling priests; Philip "
    "Evans and John Lloyd were executed at Gallows Field, Roath, in July 1679; by 1830 Cardiff had about 1,000 Catholics; "
    "Fr Patrick Mellua, the first resident priest, made a chapel of the ground floor of 38 Bute Street in 1839, and in 1841 "
    "Bishop Brown wrote of hundreds standing in the roofless backyard on Sundays; a church of St David on Bute Terrace "
    "opened on 19 October 1842, helped by £3,000 from Lady Catherine Eyre for churches in Swansea and Cardiff on condition "
    "they were dedicated to the patron saint of Wales; by 1860–1 Catholics were a third of the town; with the help of the "
    "Marquess of Bute, Mgr W. Williams built a new church in Charles Street to designs of Pugin & Pugin, opened by Bishop "
    "Hedley on 24 May 1887, without aisles or chancel arch, at a cost of just over £11,000; in 1897 R. J. Hopkins painted the "
    "walls with murals; in March 1920 St David’s became the cathedral of the Archdiocese of Cardiff, created in 1916; on 3 "
    "March 1941 incendiary bombs gutted it; in 1947 the fifth Marquess of Bute gave Cardiff Castle and Bute Park to the city, "
    "saying the Catholic community should be allowed to build a cathedral in the park, and in 1982 Pope John Paul II blessed "
    "a foundation stone for one, never built; Thomas Price of F. R. Bates, Son & Price rebuilt the cathedral in 1953–59, "
    "finishing the tower to the old design; it was reopened on 2 March 1959; inside are ceramic Stations of the Cross by "
    "Adam Kossowski, an altar of Our Lady of Penrhys with an oak statue of 1992, an altar of the Cardiff martyrs St John Lloyd "
    "and St Philip Evans, an oak statue of St David of 2015, a bronze St John the Baptist by Sir William Goscombe John, 1895, "
    "and a west window in memory of Patrick Carey, mayor in 1894–5; Ebeneser Chapel of 1855 opposite was restored for the "
    "cathedral and opened in December 2016.",
    "Yng nghyfnod y deddfau cosb gwasanaethid Catholigion Morgannwg gan offeiriaid o Lanarth ac offeiriaid teithiol; "
    "dienyddiwyd Philip Evans a John Lloyd yng Nghae’r Crogbren, y Rhath, ym mis Gorffennaf 1679; erbyn 1830 roedd tua 1,000 "
    "o Gatholigion yng Nghaerdydd; gwnaeth y Tad Patrick Mellua, yr offeiriad preswyl cyntaf, gapel o lawr isaf 38 Stryd Bute "
    "yn 1839, ac yn 1841 ysgrifennodd yr Esgob Brown am gannoedd yn sefyll yn yr iard gefn ddi-do ar y Sul; agorodd eglwys Dewi "
    "Sant ar Deras Bute ar 19 Hydref 1842, gyda help £3,000 gan y Fonesig Catherine Eyre at eglwysi yn Abertawe a Chaerdydd ar "
    "yr amod eu bod yn cael eu cysegru i nawddsant Cymru; erbyn 1860–1 roedd Catholigion yn draean o’r dref; gyda help Ardalydd "
    "Bute, cododd y Mgr W. Williams eglwys newydd yn Stryd Charles ar gynlluniau Pugin & Pugin, a agorwyd gan yr Esgob Hedley "
    "ar 24 Mai 1887, heb eiliau na bwa cangell, am ychydig dros £11,000; yn 1897 paentiodd R. J. Hopkins furluniau ar y "
    "muriau; ym mis Mawrth 1920 daeth Dewi Sant yn eglwys gadeiriol Archesgobaeth Caerdydd, a grëwyd yn 1916; ar 3 Mawrth 1941 "
    "diberfeddwyd hi gan fomiau tân; yn 1947 rhoddodd pumed Ardalydd Bute Gastell Caerdydd a Pharc Bute i’r ddinas, gan ddweud y "
    "dylid caniatáu i’r gymuned Gatholig godi eglwys gadeiriol yn y parc, ac yn 1982 bendithiodd y Pab Ioan Pawl II garreg sylfaen "
    "iddi, na chodwyd mohoni; ailgododd Thomas Price o F. R. Bates, Son & Price yr eglwys gadeiriol yn 1953–59, gan orffen y tŵr "
    "ar yr hen gynllun; fe’i hailagorwyd ar 2 Mawrth 1959; y tu mewn mae Gorsafoedd y Groes ceramig gan Adam Kossowski, allor "
    "Mair o Ben-rhys gyda cherflun derw o 1992, allor merthyron Caerdydd Sant John Lloyd a Sant Philip Evans, cerflun derw o Ddewi "
    "Sant o 2015, Ioan Fedyddiwr efydd gan Syr William Goscombe John, 1895, a ffenestr orllewinol er cof am Patrick Carey, maer yn "
    "1894–5; adferwyd Capel Ebeneser o 1855 gyferbyn ar gyfer yr eglwys gadeiriol a’i agor ym mis Rhagfyr 2016.",
    url="https://taking-stock.org.uk/?p=22447")

LONG["cardiff-rc-cathedral"] = dict(
    en=[
        "In Charles Street, in the heart of Cardiff, stands a tall church of dark Pennant stone with a bell tower over its door. "
        "It is the Metropolitan Cathedral of St David, Eglwys Gadeiriol Dewi Sant, the mother church of the Catholics of Wales "
        "and the seat of the Archbishop of Cardiff-Menevia. It was built for a crowded town of dockers and miners, burnt out by bombs "
        "in the war and raised again, and from the first day it was named for the patron saint of the Cymry (the Welsh).[[cite:crc-cadw,crc-ts,vat-cm]]",
        "|| Built | 1884–1887, by Pugin and Pugin[[cite:crc-cadw]]",
        "|| Opened | 24 May 1887, by Bishop Hedley[[cite:crc-ts]]",
        "|| Cathedral | From 1920, for the Archdiocese of Cardiff; of Cardiff-Menevia since 12 September 2024[[cite:crc-cadw,crc-ts,vat-cm]]",
        "|| Bombed | 3 March 1941; reopened 2 March 1959[[cite:crc-ts]]",
        "## The Martyrs of Cardiff",
        "The story of this church begins long before its first stone, in the years when to hold to the old faith in Wales could "
        "cost a man his life. In those hard times, Taking Stock records, the Catholics of Glamorgan who kept their faith were "
        "served by priests who lived at Llanarth Court in Gwent and by priests who travelled the country in secret, most of "
        "them Jesuits. Many were held in Cardiff gaol, and some died there.[[cite:crc-ts]]",
        "Two Welsh priests were held in the Black Tower of Cardiff Castle: Father John Lloyd and Father Philip Evans.[[cite:cf-cc-herberts]] "
        "In July 1679 they were put to death at Gallows Field in Roath for their faith.[[cite:crc-ts]] Today they are honoured "
        "as Saint John Lloyd and Saint Philip Evans, and one of the altars of the cathedral is theirs, with their statues "
        "standing under canopies on either side.[[cite:crc-ts]] So the city’s Catholic cathedral keeps the memory of two sons "
        "of Wales who died within a mile or two of it.",
        "## The Docks and the Town",
        "The Catholics of Cardiff grew with the port. In 1839 the second Marquess of Bute built the West Bute Dock and began the coal trade that made Cardiff one of the great ports of the world.[[cite:g08-visitcardiff,cf-cc-butes]] Ships came in from every coast, and the town filled with people who came to work on the docks and the coal. That same year, in a street named after the Marquess, Cardiff had its first resident Catholic priest.",
        "## A Chapel in Bute Street",
        "In the eighteenth century the few Catholics of Cardiff were served from Pyle, then from Bristol, and from 1804 from Usk.[[cite:crc-ts]] "
        "Then the town began to grow. The coal of the valleys poured down to the new docks, and with the work came people from "
        "every part of Wales and from Ireland. By 1830 there were about a thousand Catholics in Cardiff, many of them Irish.[[cite:crc-ts]]",
        "Their first resident priest, Father Patrick Mellua, came in 1839. He lived at 38 Bute Street and made a chapel of the "
        "ground floor of his cottage. In 1841 Bishop Brown, the Benedictine who had charge of all Wales, wrote of the ‘densely "
        "crowded ground floor of the cottage, from which the window frame must be removed on Sundays in order that hundreds "
        "exposed to the weather in the roofless backyard, may discharge their religious duties’.[[cite:crc-ts]] I find that "
        "picture very moving: hundreds of working people standing in the rain of a Cardiff yard to hear Mass through a window.",
        "## The First St David’s",
        "A site was found on Bute Terrace, and there a church dedicated to St David was opened on 19 October 1842, with a priest’s "
        "house beside it a year later.[[cite:crc-ts]] Much of the money came from Lady Catherine Eyre of Bath, who gave £3,000 "
        "for churches in Swansea and Cardiff, on one condition: that they should both be dedicated to the patron saint of Wales.[[cite:crc-ts]] "
        "It was a plain round-arched church by J. J. Scoles. From that gift the Catholic churches of both towns have borne the "
        "name of Dewi ever since.[[cite:crc-ts]]",
        "In 1853 the bishop gave Cardiff into the care of the Rosminian fathers, the Institute of Charity. The town kept on "
        "growing, and by 1860 and 1861 there were ten thousand Catholics in Cardiff, a third of all its people, so that a second "
        "church, St Peter’s, was built in Roath.[[cite:crc-ts]]",
        "## Pugin and Pugin in Charles Street",
        "In 1882 the Rosminians handed St David’s back to the diocese. With the help of the Marquess of Bute, Monsignor W. "
        "Williams set about building a far greater church in Charles Street.[[cite:crc-ts]] The Butes were the lords of "
        "Cardiff and its docks, and the third Marquess, a scholar of many languages and one of the greatest patrons of "
        "architecture of his age, was himself a Catholic.[[cite:cf-cc-butes]]",
        "The designs came from Pugin and Pugin, the London firm founded by the family of Augustus Welby Pugin, the great master "
        "of the Gothic revival, and the builder was John Devlin of Glasgow.[[cite:crc-ts,crc-cadw]] Cadw calls it a building "
        "of serious, severe Early English design. Its walls are of rock-faced Pennant stone, the stone of the coalfield, with "
        "dressings of red sandstone, and its usual line is turned round, so that you go in at the east end and the altar "
        "stands in the west.[[cite:crc-cadw]]",
        "The new church was built without aisles or a chancel arch, so that every one of its people could see the great high "
        "altar and its towering reredos, made by Boultons of Cheltenham for £1,000. On either side of the sanctuary arch stood "
        "side altars of Our Lady and the Sacred Heart, with tall Gothic canopies. In all it cost a little over £11,000.[[cite:crc-ts]] "
        "Bishop Hedley opened and consecrated it on 24 May 1887, and the old church on Bute Terrace became a parish hall.[[cite:crc-ts]]",
        "## Painted Walls and a Cathedral",
        "Ten years later, in 1897, the plain walls inside were painted with a whole cycle of murals by R. J. Hopkins, and new "
        "windows of saints were put into the chancel in memory of Monsignor Williams, the builder of the church, who had died "
        "in 1895.[[cite:crc-ts]] For forty years and more the inside of St David’s was one of the richest in Wales.",
        "In 1916 Cardiff was made the seat of an archbishop, and in March 1920 St David’s became the cathedral of the new "
        "Archdiocese of Cardiff.[[cite:crc-ts,crc-cadw]] So the mother church of the new archdiocese "
        "was a church named for Dewi.",
        "## The Night of the Bombs",
        "On 3 March 1941 German incendiary bombs fell on the cathedral. Its roof burnt, and its richly painted and furnished "
        "Victorian interior was lost. Cadw says it was gutted.[[cite:crc-ts,crc-cadw]] The old church and parish hall on Bute "
        "Terrace was taken over again and served as the pro-cathedral through the rest of the war.[[cite:crc-ts]]",
        "After the war there was talk of building an entirely new cathedral on another site. In 1947 the fifth Marquess of "
        "Bute gave Cardiff Castle and Bute Park to the people of Cardiff, saying that the Catholic community should be allowed "
        "to build a new cathedral in the park beside the castle.[[cite:crc-ts]] In the early 1980s designs were drawn for a "
        "round church there, and when Pope John Paul II came to Cardiff in June 1982 he blessed a foundation stone for it. "
        "That cathedral was never built, and the stone and plans remain in store.[[cite:crc-ts]]",
        "## Rebuilt in Charles Street",
        "Instead the old church was rebuilt. Building was still restricted after the war, and work could only begin in 1953, "
        "under Thomas Price of F. R. Bates, Son and Price of Newport. The roof was put back first, in 1953, and the rest of "
        "the work went on from February 1956 to January 1959.[[cite:crc-ts]] Timber was short, so steel went into the roof, "
        "with trusses of laminated mahogany, and Cadw describes its spidery arch-braced and hammer-beam frame rising on tall "
        "posts from stone corbels.[[cite:crc-ts,crc-cadw]]",
        "The rebuilding finished something that had waited seventy years. The tower had never been completed, and in the "
        "1950s Pugin and Pugin’s own design for its bell stage was built at last. The chancel was rebuilt with a new round "
        "window, and the walls were left plain and light.[[cite:crc-ts]] The cathedral was solemnly reopened on 2 March 1959, "
        "almost exactly eighteen years after the bombing.[[cite:crc-ts,crc-cadw]]",
        "## The Cathedral of 1959",
        "The new high altar, like the old one, was made by Boultons of Cheltenham, but it was far simpler, with a tall reredos of geometric patterns, and above it hung a vast corona shaped like an upturned cone. A carved oak bishop’s throne was brought from Belmont Abbey, and wrought-iron screens divided the sanctuary from the side altars, which were given statues by David John.[[cite:crc-ts]]",
        "In the nave stood a pulpit that looked like something from the future, an organ by the John Compton Organ Company was set up at the far end, and an electronic carillon rang from the new bell tower.[[cite:crc-ts]] Many of those furnishings were taken away in later changes, when a forward altar and a new sanctuary floor were put in, but the geometric reredos of the 1950s still stands against the east wall, with the tabernacle before it.[[cite:crc-ts]]",
        "In 1979 to 1981 a new clergy house was built on Charles Street by the same architects, joined to the cathedral by a cloistered walk.[[cite:crc-ts]] And when Pope John Paul II came to Cardiff in 1982, the apprentices of Wimpey Construction in south Wales made a statue of him, which now stands in one of the old confessional bays, and they made the ambo in the sanctuary too.[[cite:crc-ts]]",
        "## Our Lady of Penrhys",
        "Walk down the north side of the nave and you come to the altar of Our Lady of Penrhys. In 1992 an oak statue of Our Lady of Penrhys, carved by "
        "Mother Concordia of Minster Abbey in Kent, was set here under the raised canopy of an old stone altar from the first "
        "Pugin church.[[cite:crc-ts]] Its carved panels show the Flight into Egypt and the carpenter’s shop.[[cite:crc-ts]]",
        "Nearby stands an oak statue of St David by Beatrice Fannon, made in 2015, and across the nave is the altar of the "
        "Cardiff martyrs, Saint John Lloyd and Saint Philip Evans.[[cite:crc-ts]] So the saints of the land, Dewi, the "
        "Lady of Penrhys in the valleys and the martyrs of 1679, are all gathered in this one city church.",
        "## The Stations and the Glass",
        "On the square piers of the nave hang the Stations of the Cross, made of coloured ceramic by Adam Kossowski for the "
        "rebuilt cathedral. Taking Stock counts them among the finest of the furnishings of the 1950s that still survive.[[cite:crc-ts]] "
        "Much of the stained glass came through the bombing. The greatest window is the large one of five lights in two tiers "
        "at the west end, given in memory of Alderman Patrick Carey, mayor of Cardiff in 1894 and 1895. Its centre shows Our "
        "Lady of the Immaculate Conception, among figures of the Old Testament and of popes.[[cite:crc-ts,crc-cadw]]",
        "In the baptistery at the foot of the tower, on its old tiled floor, stands a large and powerful bronze of St John the "
        "Baptist by Sir William Goscombe John, signed and dated 1895.[[cite:crc-ts]] It is one of the treasures of the "
        "cathedral, and one of the finest works of the great Welsh sculptor.",
        "## Ebeneser Across the Street",
        "Opposite the cathedral stands Ebeneser, a chapel of 1855. In 2010 the cathedral bought it, and with £1.2 million from "
        "the Heritage Lottery Fund it was mended and made into a meeting place for the people of St David’s. It was opened in "
        "December 2016.[[cite:crc-ts]] So in Charles Street the old chapel and the cathedral, once worlds apart, now face each "
        "other as neighbours.",
        "## Visiting the Cathedral",
        "The cathedral stands opposite Ebeneser in Charles Street, a few minutes’ walk from Queen Street.[[cite:crc-cadw]] "
        "Look up at the east front before you go in: a low doorway with carved tracery above the doors, a tall window of five "
        "lights, and a statue in a niche over it, with the tower and its canopied saint to the left.[[cite:crc-cadw]] Inside, "
        "a stone gallery of three arches stands over the entrance, and the broad nave runs ahead between its chapels to the "
        "tall sanctuary arch and the round window with its honeycomb tracery.[[cite:crc-cadw]]",
        "Find the martyrs’ altar, the statue of Our Lady of Penrhys and Goscombe John’s Baptist, and walk round the Stations "
        "on the piers.[[cite:crc-ts]] Then stand under the west window and remember the hundreds who once stood in a backyard "
        "in Bute Street, in the rain, to hear Mass.",
        "From a cottage chapel to a cathedral, St David’s has grown with Cardiff itself. It was built by the people of the docks "
        "and the valleys, burnt in the war and rebuilt by their children, and it still bears, as Lady Eyre wished, the name of "
        "the patron saint of Wales.",
        "-> place-cardiff-castle.html | Cardiff Castle, where the martyrs were held",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yn Stryd Charles, yng nghalon Caerdydd, saif eglwys uchel o garreg Pennant dywyll gyda thŵr clychau dros ei drws. Dyma "
        "Eglwys Gadeiriol Fetropolitan Dewi Sant, mam eglwys Catholigion Cymru a sedd Archesgob Caerdydd-Mynyw. Fe’i codwyd i dref "
        "orlawn o weithwyr dociau a glowyr, fe’i llosgwyd gan fomiau yn y rhyfel a’i chodi eto, ac o’r dydd cyntaf fe’i henwyd ar ôl "
        "nawddsant y Cymry.[[cite:crc-cadw,crc-ts,vat-cm]]",
        "|| Codwyd | 1884–1887, gan Pugin a Pugin[[cite:crc-cadw]]",
        "|| Agorwyd | 24 Mai 1887, gan yr Esgob Hedley[[cite:crc-ts]]",
        "|| Eglwys gadeiriol | O 1920, i Archesgobaeth Caerdydd; i Gaerdydd-Mynyw ers 12 Medi 2024[[cite:crc-cadw,crc-ts,vat-cm]]",
        "|| Bomiwyd | 3 Mawrth 1941; ailagorwyd 2 Mawrth 1959[[cite:crc-ts]]",
        "## Merthyron Caerdydd",
        "Mae hanes yr eglwys hon yn dechrau ymhell cyn ei charreg gyntaf, yn y blynyddoedd pan allai dal at yr hen ffydd yng "
        "Nghymru gostio bywyd dyn. Yn yr amserau caled hynny, medd Taking Stock, gwasanaethid Catholigion Morgannwg a gadwai eu "
        "ffydd gan offeiriaid a oedd yn byw yn Llanarth yng Ngwent a chan offeiriaid a deithiai’r wlad yn ddirgel, Jeswitiaid gan "
        "mwyaf. Daliwyd llawer yng ngharchar Caerdydd, a bu rhai farw yno.[[cite:crc-ts]]",
        "Daliwyd dau offeiriad o Gymro yn y Tŵr Du yng Nghastell Caerdydd: y Tad John Lloyd a’r Tad Philip Evans.[[cite:cf-cc-herberts]] "
        "Ym mis Gorffennaf 1679 fe’u rhoddwyd i farwolaeth yng Nghae’r Crogbren yn y Rhath am eu ffydd.[[cite:crc-ts]] Heddiw fe’u "
        "hanrhydeddir fel Sant John Lloyd a Sant Philip Evans, ac mae un o allorau’r eglwys gadeiriol yn eiddo iddynt, gyda’u "
        "cerfluniau’n sefyll dan ganopïau o boptu.[[cite:crc-ts]] Felly mae eglwys gadeiriol Gatholig y ddinas yn cadw cof dau o "
        "feibion Cymru a fu farw o fewn milltir neu ddwy iddi.",
        "## Y Dociau a’r Dref",
        "Tyfodd Catholigion Caerdydd gyda’r porthladd. Yn 1839 adeiladodd ail Ardalydd Bute Ddoc Gorllewinol Bute a dechrau’r fasnach lo a wnaeth Gaerdydd yn un o borthladdoedd mawr y byd.[[cite:g08-visitcardiff,cf-cc-butes]] Daeth llongau o bob arfordir, a llanwodd y dref â phobl a ddaeth i weithio ar y dociau a’r glo. Yr un flwyddyn, mewn stryd a enwyd ar ôl yr Ardalydd, cafodd Caerdydd ei hoffeiriad Catholig preswyl cyntaf.",
        "## Capel yn Stryd Bute",
        "Yn y ddeunawfed ganrif gwasanaethid ychydig Gatholigion Caerdydd o’r Pîl, yna o Fryste, ac o 1804 o Frynbuga.[[cite:crc-ts]] "
        "Yna dechreuodd y dref dyfu. Llifodd glo’r cymoedd i lawr i’r dociau newydd, a chyda’r gwaith daeth pobl o bob rhan o "
        "Gymru ac o Iwerddon. Erbyn 1830 roedd tua mil o Gatholigion yng Nghaerdydd, llawer ohonynt yn Wyddelod.[[cite:crc-ts]]",
        "Daeth eu hoffeiriad preswyl cyntaf, y Tad Patrick Mellua, yn 1839. Roedd yn byw yn 38 Stryd Bute a gwnaeth gapel o lawr "
        "isaf ei fwthyn. Yn 1841 ysgrifennodd yr Esgob Brown, y Benedictiad a oedd â gofal Cymru gyfan, am ‘lawr isaf gorlawn y "
        "bwthyn, y mae’n rhaid tynnu ffrâm ei ffenestr ar y Sul er mwyn i gannoedd, yn agored i’r tywydd yn yr iard gefn ddi-do, "
        "gyflawni eu dyletswyddau crefyddol’.[[cite:crc-ts]] Mae’r darlun hwnnw’n fy nghyffwrdd yn fawr: cannoedd o bobl sy’n "
        "gweithio yn sefyll yng nglaw iard yng Nghaerdydd i glywed yr Offeren drwy ffenestr.",
        "## Y Dewi Sant Cyntaf",
        "Cafwyd safle ar Deras Bute, ac yno agorwyd eglwys wedi’i chysegru i Ddewi Sant ar 19 Hydref 1842, gyda thŷ offeiriad "
        "wrth ei hymyl flwyddyn wedyn.[[cite:crc-ts]] Daeth llawer o’r arian gan y Fonesig Catherine Eyre o Gaerfaddon, a roddodd "
        "£3,000 at eglwysi yn Abertawe a Chaerdydd, ar un amod: eu bod ill dwy yn cael eu cysegru i nawddsant Cymru.[[cite:crc-ts]] "
        "Eglwys blaen â bwâu crwn gan J. J. Scoles oedd hi. O’r rhodd honno mae eglwysi Catholig y ddwy dref wedi dwyn enw Dewi "
        "byth ers hynny.[[cite:crc-ts]]",
        "Yn 1853 rhoddodd yr esgob Gaerdydd yng ngofal y tadau Rosminaidd, Sefydliad Elusen. Daliodd y dref i dyfu, ac erbyn 1860 a "
        "1861 roedd deng mil o Gatholigion yng Nghaerdydd, traean o’i holl bobl, fel y codwyd ail eglwys, Sant Pedr, yn y Rhath.[[cite:crc-ts]]",
        "## Pugin a Pugin yn Stryd Charles",
        "Yn 1882 rhoddodd y Rosminiaid Ddewi Sant yn ôl i’r esgobaeth. Gyda help Ardalydd Bute, aeth y Monsignor W. Williams ati i "
        "godi eglwys lawer mwy yn Stryd Charles.[[cite:crc-ts]] Teulu Bute oedd arglwyddi Caerdydd a’i dociau, ac roedd y trydydd "
        "Ardalydd, ysgolhaig mewn llawer iaith ac un o noddwyr pensaernïaeth mwyaf ei oes, yn Gatholig ei hun.[[cite:cf-cc-butes]]",
        "Daeth y cynlluniau gan Pugin a Pugin, y cwmni o Lundain a sefydlwyd gan deulu Augustus Welby Pugin, meistr mawr yr "
        "adfywiad Gothig, a’r adeiladwr oedd John Devlin o Glasgow.[[cite:crc-ts,crc-cadw]] Mae Cadw yn ei galw’n adeilad o gynllun "
        "Seisnig Cynnar difrifol a llym. Mae ei muriau o garreg Pennant wyneb-garw, carreg y maes glo, gyda chonglfeini o dywodfaen "
        "coch, ac mae ei chyfeiriad arferol wedi’i droi, fel eich bod yn mynd i mewn yn y pen dwyreiniol a’r allor yn sefyll yn y "
        "gorllewin.[[cite:crc-cadw]]",
        "Codwyd yr eglwys newydd heb eiliau na bwa cangell, fel y gallai pob un o’i phobl weld yr allor fawr a’i reredos uchel, a "
        "wnaed gan Boultons o Cheltenham am £1,000. O boptu bwa’r cysegr safai allorau ochr i Fair a’r Galon Gysegredig, gyda "
        "chanopïau Gothig uchel. Costiodd y cyfan ychydig dros £11,000.[[cite:crc-ts]] Agorodd a chysegrodd yr Esgob Hedley hi ar 24 "
        "Mai 1887, a daeth yr hen eglwys ar Deras Bute yn neuadd blwyf.[[cite:crc-ts]]",
        "## Muriau Paentiedig ac Eglwys Gadeiriol",
        "Ddeng mlynedd wedyn, yn 1897, paentiwyd y muriau plaen y tu mewn â chyfres gyfan o furluniau gan R. J. Hopkins, a "
        "gosodwyd ffenestri newydd o saint yn y gangell er cof am y Monsignor Williams, adeiladydd yr eglwys, a fu farw yn 1895.[[cite:crc-ts]] "
        "Am ddeugain mlynedd a mwy roedd tu mewn Dewi Sant ymhlith y cyfoethocaf yng Nghymru.",
        "Yn 1916 gwnaed Caerdydd yn sedd archesgob, ac ym mis Mawrth 1920 daeth Dewi Sant yn eglwys gadeiriol Archesgobaeth newydd "
        "Caerdydd.[[cite:crc-ts,crc-cadw]] Felly eglwys a enwyd ar ôl Dewi oedd mam eglwys yr "
        "archesgobaeth newydd.",
        "## Noson y Bomiau",
        "Ar 3 Mawrth 1941 syrthiodd bomiau tân Almaenig ar yr eglwys gadeiriol. Llosgodd ei tho, a chollwyd ei thu mewn Fictoraidd "
        "cyfoethog ei baent a’i gelfi. Dywed Cadw iddi gael ei diberfeddu.[[cite:crc-ts,crc-cadw]] Cymerwyd yr hen eglwys a’r neuadd "
        "blwyf ar Deras Bute eto, a bu’n eglwys gadeiriol dros dro drwy weddill y rhyfel.[[cite:crc-ts]]",
        "Wedi’r rhyfel bu sôn am godi eglwys gadeiriol gwbl newydd ar safle arall. Yn 1947 rhoddodd pumed Ardalydd Bute Gastell "
        "Caerdydd a Pharc Bute i bobl Caerdydd, gan ddweud y dylid caniatáu i’r gymuned Gatholig godi eglwys gadeiriol newydd yn y "
        "parc wrth ymyl y castell.[[cite:crc-ts]] Ddechrau’r 1980au lluniwyd cynlluniau i eglwys gron yno, a phan ddaeth y Pab Ioan "
        "Pawl II i Gaerdydd ym mis Mehefin 1982 bendithiodd garreg sylfaen iddi. Ni chodwyd yr eglwys gadeiriol honno erioed, ac "
        "mae’r garreg a’r cynlluniau mewn storfa o hyd.[[cite:crc-ts]]",
        "## Ei Hailgodi yn Stryd Charles",
        "Yn hytrach ailgodwyd yr hen eglwys. Roedd adeiladu’n dal dan gyfyngiadau wedi’r rhyfel, a dim ond yn 1953 y gallai’r gwaith "
        "ddechrau, dan Thomas Price o F. R. Bates, Son a Price o Gasnewydd. Rhoddwyd y to yn ôl yn gyntaf, yn 1953, ac aeth gweddill "
        "y gwaith rhagddo o Chwefror 1956 hyd Ionawr 1959.[[cite:crc-ts]] Roedd pren yn brin, felly aeth dur i mewn i’r to, gyda "
        "chyplau o fahogani laminedig, ac mae Cadw yn disgrifio’i ffrâm fwa-brês a thrawst-gordd fain yn codi ar byst uchel o "
        "gorbelau carreg.[[cite:crc-ts,crc-cadw]]",
        "Gorffennodd yr ailgodi rywbeth a fu’n aros saith deg mlynedd. Ni chwblhawyd y tŵr erioed, ac yn y 1950au codwyd cynllun "
        "Pugin a Pugin eu hunain i’w lawr clychau o’r diwedd. Ailgodwyd y gangell gyda ffenestr gron newydd, a gadawyd y muriau’n "
        "blaen a golau.[[cite:crc-ts]] Ailagorwyd yr eglwys gadeiriol yn ddefodol ar 2 Mawrth 1959, bron union ddeunaw mlynedd wedi’r "
        "bomio.[[cite:crc-ts,crc-cadw]]",
        "## Eglwys Gadeiriol 1959",
        "Gwnaed yr allor fawr newydd, fel yr hen un, gan Boultons o Cheltenham, ond roedd yn llawer symlach, gyda reredos uchel o batrymau geometrig, ac uwch ei phen crogai corona enfawr ar ffurf côn wyneb i waered. Dygwyd gorsedd esgob o dderw cerfiedig o Abaty Belmont, a rhannai sgriniau haearn gyr y cysegr oddi wrth yr allorau ochr, a gafodd gerfluniau gan David John.[[cite:crc-ts]]",
        "Yng nghorff yr eglwys safai pulpud a edrychai fel rhywbeth o’r dyfodol, gosodwyd organ gan Gwmni Organau John Compton yn y pen pellaf, a chanai carilon trydan o’r tŵr clychau newydd.[[cite:crc-ts]] Symudwyd llawer o’r celfi hynny mewn newidiadau diweddarach, pan osodwyd allor flaen a llawr cysegr newydd, ond mae reredos geometrig y 1950au yn dal i sefyll yn erbyn y mur dwyreiniol, gyda’r tabernacl o’i flaen.[[cite:crc-ts]]",
        "Yn 1979 i 1981 codwyd tŷ clerigwyr newydd ar Stryd Charles gan yr un penseiri, wedi’i gysylltu â’r eglwys gadeiriol gan rodfa glwystrog.[[cite:crc-ts]] A phan ddaeth y Pab Ioan Pawl II i Gaerdydd yn 1982, gwnaeth prentisiaid Wimpey Construction yn ne Cymru gerflun ohono, sy’n sefyll yn awr yn un o’r hen gilfachau cyffes, a gwnaethant yr ambo yn y cysegr hefyd.[[cite:crc-ts]]",
        "## Mair o Ben-rhys",
        "Cerddwch i lawr ochr ogleddol corff yr eglwys a dewch at allor Mair o Ben-rhys. Yn 1992 gosodwyd cerflun derw o Fair o Ben-rhys, a gerfiwyd gan y Fam "
        "Concordia o Abaty Minster yng Nghaint, yma dan ganopi uchel hen allor garreg o eglwys gyntaf Pugin.[[cite:crc-ts]] Mae ei "
        "phaneli cerfiedig yn dangos y Ffoi i’r Aifft a gweithdy’r saer.[[cite:crc-ts]]",
        "Gerllaw saif cerflun derw o Ddewi Sant gan Beatrice Fannon, a wnaed yn 2015, ac ar draws corff yr eglwys mae allor "
        "merthyron Caerdydd, Sant John Lloyd a Sant Philip Evans.[[cite:crc-ts]] Felly mae saint y wlad, Dewi, Mair "
        "Pen-rhys yn y cymoedd a merthyron 1679, i gyd wedi’u casglu yn yr un eglwys ddinesig hon.",
        "## Y Gorsafoedd a’r Gwydr",
        "Ar bileri sgwâr corff yr eglwys crog Gorsafoedd y Groes, wedi’u gwneud o seramig lliw gan Adam Kossowski i’r eglwys "
        "gadeiriol a ailgodwyd. Mae Taking Stock yn eu cyfrif ymhlith y gorau o gelfi’r 1950au sydd wedi goroesi.[[cite:crc-ts]] "
        "Daeth llawer o’r gwydr lliw drwy’r bomio. Y ffenestr fwyaf yw’r un fawr o bum cwarel mewn dwy res yn y pen gorllewinol, "
        "a roddwyd er cof am yr Henadur Patrick Carey, maer Caerdydd yn 1894 a 1895. Mae ei chanol yn dangos Mair y Beichiogi "
        "Difrycheulyd, ymhlith ffigurau’r Hen Destament a phabau.[[cite:crc-ts,crc-cadw]]",
        "Yn y fedyddfa wrth droed y tŵr, ar ei hen lawr teils, saif delw efydd fawr a grymus o Ioan Fedyddiwr gan Syr William "
        "Goscombe John, wedi’i llofnodi a’i dyddio 1895.[[cite:crc-ts]] Mae’n un o drysorau’r eglwys gadeiriol, ac "
        "yn un o weithiau gorau’r cerflunydd mawr o Gymro.",
        "## Ebeneser Dros y Stryd",
        "Gyferbyn â’r eglwys gadeiriol saif Ebeneser, capel o 1855. Yn 2010 prynodd yr eglwys gadeiriol ef, a chyda £1.2 miliwn gan "
        "Gronfa Dreftadaeth y Loteri fe’i trwsiwyd a’i wneud yn fan cyfarfod i bobl Dewi Sant. Fe’i hagorwyd ym mis Rhagfyr 2016.[[cite:crc-ts]] "
        "Felly yn Stryd Charles mae’r hen gapel a’r eglwys gadeiriol, a fu unwaith fyd ar wahân, yn awr yn wynebu’i gilydd fel "
        "cymdogion.",
        "## Ymweld â’r Eglwys Gadeiriol",
        "Saif yr eglwys gadeiriol gyferbyn ag Ebeneser yn Stryd Charles, ychydig funudau ar droed o Heol y Frenhines.[[cite:crc-cadw]] "
        "Edrychwch i fyny ar y ffrynt dwyreiniol cyn mynd i mewn: drws isel gyda thresi cerfiedig uwchben y drysau, ffenestr uchel "
        "o bum cwarel, a cherflun mewn cilfach drosti, gyda’r tŵr a’i sant dan ganopi i’r chwith.[[cite:crc-cadw]] Y tu mewn, saif "
        "oriel garreg o dri bwa dros y fynedfa, ac mae corff llydan yr eglwys yn rhedeg ymlaen rhwng ei chapeli at fwa uchel y "
        "cysegr a’r ffenestr gron gyda’i thresi diliau mêl.[[cite:crc-cadw]]",
        "Chwiliwch am allor y merthyron, cerflun Mair o Ben-rhys a Bedyddiwr Goscombe John, a cherddwch o gwmpas y Gorsafoedd ar y "
        "pileri.[[cite:crc-ts]] Yna safwch dan y ffenestr orllewinol a chofio’r cannoedd a safai unwaith mewn iard gefn yn Stryd "
        "Bute, yn y glaw, i glywed yr Offeren.",
        "O gapel bwthyn i eglwys gadeiriol, mae Dewi Sant wedi tyfu gyda Chaerdydd ei hun. Fe’i codwyd gan bobl y dociau a’r "
        "cymoedd, fe’i llosgwyd yn y rhyfel a’i hailgodi gan eu plant, ac mae’n dal i ddwyn, fel y dymunai’r Fonesig Eyre, enw "
        "nawddsant Cymru.",
        "-> place-cardiff-castle.html | Castell Caerdydd, lle daliwyd y merthyron",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
