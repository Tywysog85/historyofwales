"""Eglwys Gadeiriol Bangor, Bangor Cathedral: the ten-minute page, the next of the cathedrals (Ifan, 27 and 28 November
2026: "add all the cathedrals, abbeys, and churches in Wales"; 28 Nov "Do them all"). Same format as src/place_long.py;
the place id is "bangor". This text takes the place of the older LONG["bangor"] (place_long_saints_b.py),
GROW["bangor"] (place_grow_saints_b.py) and ADD["place:bangor"] (five_b27c.py), which are folded in here; their CITES
stay where they were.

New sources, prefix bgc-: Cadw's full listed-building report 4027 (read 30 Nov 2026) and Samuel Lewis's Bangor entry
(British History Online pp52-68, read again 30 Nov 2026) for Deiniol's college, King John's burning, the battle on the
Menai in 1282, Dean Dafydd Daron and Owain Glyndŵr, and the Civil War. House rules (EDITORIAL.md): Deiniol, Maelgwn,
the kings of Gwynedd and Owain Glyndŵr told proudly; Cadw's "Celtic clas" is given as "a clas", never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["bgc-cadw-full"] = src(
    "Cadw listed building 4027", "Adeilad rhestredig Cadw 4027", "Cathedral Church of St Deiniol, Bangor (listed building 4027), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "The oldest cathedral foundation in Britain, founded about 525 on the site of a clas and dedicated to St Deiniol about "
    "546; the present building goes back to the early twelfth century, when the church had an eastern apse; early in the "
    "thirteenth century it was given a square-ended chancel; Bishop Anian (1267–1305) began rebuilding the crossing, central "
    "tower and Lady Chapel, and the tower was burnt down in 1309; after work by Bishop Dean and Dean Kyffin in the "
    "fourteenth and fifteenth centuries, Bishop Skevington (1509–34) built the present nave and western bell tower, with "
    "the inscription below the west window dated 1532; John Hall of Bangor began a full restoration in 1824; Gilbert Scott "
    "restored the cathedral from 1868 to 1880, especially the eastern half; the foundations could not carry the tall "
    "central tower Scott designed, and A. D. R. Caroe built the present one in 1966–7; inside are a fifteenth-century "
    "octagonal font, a choir screen of 1908 by Oldrid Scott and a rood of 1950 by Alban Caroe, a reredos of 1881, a tomb "
    "recess in the south transept said by tradition to hold the body of Owain Gwynedd, a fourteenth-century monument to "
    "Eva, the Mostyn Christ, a bound rood said to be dated 1518 and possibly from Rhuddlan Priory, glass of 1838 by David "
    "Evans and an east window of 1873 by Clayton and Bell.",
    "Sylfaen eglwys gadeiriol hynaf Prydain, a sefydlwyd tua 525 ar safle clas ac a gysegrwyd i Ddeiniol Sant tua 546; mae’r "
    "adeilad presennol yn mynd yn ôl i ddechrau’r ddeuddegfed ganrif, pan oedd gan yr eglwys gromen ddwyreiniol; yn gynnar "
    "yn y drydedd ganrif ar ddeg cafodd gangell â phen sgwâr; dechreuodd yr Esgob Anian (1267–1305) ailgodi’r groesfa, y tŵr "
    "canol a Chapel Mair, a llosgwyd y tŵr yn 1309; wedi gwaith gan yr Esgob Dean a’r Deon Kyffin yn y bedwaredd a’r "
    "bymthegfed ganrif, cododd yr Esgob Skevington (1509–34) gorff presennol yr eglwys a’r tŵr clychau gorllewinol, gyda’r "
    "arysgrif dan y ffenestr orllewinol yn dwyn y dyddiad 1532; dechreuodd John Hall o Fangor adferiad llawn yn 1824; "
    "adferodd Gilbert Scott yr eglwys gadeiriol o 1868 hyd 1880, yn enwedig y rhan ddwyreiniol; ni allai’r sylfeini ddal y "
    "tŵr canol uchel a gynlluniodd Scott, a chododd A. D. R. Caroe yr un presennol yn 1966–7; y tu mewn mae bedyddfaen "
    "wythochrog o’r bymthegfed ganrif, sgrin côr o 1908 gan Oldrid Scott a chroes grog o 1950 gan Alban Caroe, reredos o "
    "1881, cilfach fedd yn y transept deheuol y dywed traddodiad ei bod yn dal corff Owain Gwynedd, cofeb o’r bedwaredd "
    "ganrif ar ddeg i Efa, Crist Mostyn, croes grog rwym y dywedir ei bod wedi’i dyddio 1518 ac efallai o Briordy Rhuddlan, "
    "gwydr o 1838 gan David Evans a ffenestr ddwyreiniol o 1873 gan Clayton a Bell.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4027")

CITES["bgc-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "Bangor, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online",
    "Deiniol, son of Dunawd, abbot of Bangor Is-coed, is said to have built a college here about 525 for teaching the "
    "young; about 550 Maelgwn Gwynedd endowed it with lands and privileges and made it a see, with Deiniol consecrated "
    "first bishop by Dyfrig; another account says survivors of the slaughter of the monks of Bangor Is-coed came here; in "
    "1188 Gerald and Archbishop Baldwin were received by the bishop, and after mass Bishop Gwion was pressed to take the "
    "cross, ‘to the infinite regret of all the people’; in 1211 King John sent part of his army to burn the city, and they "
    "took Bishop Robert from before the high altar and freed him for a heavy ransom; in Edward I’s last invasion the Welsh "
    "slew fifteen knights, thirty-two esquires and a thousand soldiers who had crossed the Menai by a bridge of boats; Owain "
    "Glyndŵr made Llywelyn Byford bishop, and the rising is said to have been planned chiefly in the house of Dafydd Daron, "
    "dean of Bangor; in those wars the cathedral lay in ruin for nearly ninety years, until Bishop Dean rebuilt the choir; "
    "Dean Kyffin helped Henry Tudor to the throne and was buried at the entrance of his chantry in the south transept; in "
    "the Civil War the cathedral was used as a stable for the parliament’s horses.",
    "Dywedir i Ddeiniol, mab Dunawd, abad Bangor Is-coed, godi coleg yma tua 525 i ddysgu’r ifanc; tua 550 gwaddolodd "
    "Maelgwn Gwynedd ef â thiroedd a breintiau a’i wneud yn esgobaeth, gyda Deiniol wedi’i gysegru’n esgob cyntaf gan "
    "Ddyfrig; dywed hanes arall i weddill mynaich Bangor Is-coed ddod yma wedi’r lladdfa; yn 1188 croesawyd Gerallt a’r "
    "Archesgob Baldwin gan yr esgob, ac wedi’r offeren pwyswyd ar yr Esgob Gwion i gymryd y groes, ‘er gofid mawr i’r holl "
    "bobl’; yn 1211 anfonodd y Brenin John ran o’i fyddin i losgi’r ddinas, a chymerasant yr Esgob Robert o flaen yr allor "
    "fawr a’i ryddhau am bridwerth trwm; yng ngoresgyniad olaf Edward I lladdodd y Cymry bymtheg marchog, deuddeg ar hugain "
    "o yswain a mil o filwyr a groesodd y Fenai ar bont o gychod; gwnaeth Owain Glyndŵr Lywelyn Byford yn esgob, a dywedir i’r "
    "gwrthryfel gael ei gynllunio’n bennaf yn nhŷ Dafydd Daron, deon Bangor; yn y rhyfeloedd hynny bu’r eglwys gadeiriol yn "
    "adfail am bron i naw deg mlynedd, nes i’r Esgob Dean ailgodi’r côr; helpodd y Deon Kyffin Harri Tudur i’r orsedd a "
    "chladdwyd ef wrth fynedfa ei siantri yn y transept deheuol; yn y Rhyfel Cartref defnyddiwyd yr eglwys gadeiriol yn "
    "stabl i geffylau’r senedd.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp52-68")

LONG["bangor"] = dict(
    en=[
        "Bangor Cathedral, the church of Saint Deiniol, stands low in the heart of the city, in a hollow between the hills and "
        "the Menai Strait. It is counted the oldest cathedral foundation in Britain, and in it lie the "
        "great kings of Gwynedd, Gruffudd ap Cynan and his son Owain Gwynedd. For nearly fifteen hundred years it has been the "
        "mother church of the north of Wales and of the Cymry (the Welsh) of Gwynedd and Môn.[[cite:bgc-cadw-full,lp-bangor-coflein,g23-cadw-bangorcath,k3-gcynan-dwb,g07-dwb-owain]]",
        "|| Founded | By Deiniol, about AD 525; a see about AD 550[[cite:bgc-cadw-full,bgc-lewis,ps-deiniol]]",
        "|| Kings buried | Gruffudd ap Cynan, Owain Gwynedd[[cite:k3-gcynan-dwb,g07-dwb-owain]]",
        "|| Nave and west tower | Bishop Skevington, 1532[[cite:bgc-cadw-full]]",
        "|| Restored | By George Gilbert Scott, 1868–1880[[cite:bgc-cadw-full]]",
        "## Deiniol’s Wattled Fence",
        "Deiniol was the son of Dunawd, abbot of the great monastery of Bangor Is-coed on the Dee. About AD 525, Samuel Lewis "
        "tells, he built a college here for teaching the young and for keeping the clergy of the north.[[cite:bgc-lewis]] The "
        "city takes its name from the bangor, the wattled fence of woven branches that ringed his settlement, and the "
        "name has never left it.[[cite:g28-bg-deiniol,ps-deiniol,g04-coflein-bangor]]",
        "About AD 550 Maelgwn Gwynedd, king of Gwynedd, gave the college lands and freedoms and made it the seat of a bishop. "
        "Deiniol was consecrated its first bishop, by the Book of Llandaf by Dyfrig himself.[[cite:bgc-lewis,g63-lbs-deiniol]] "
        "He died in 584 and was laid to rest on Ynys Enlli, the island of the saints, where so many holy men of Wales were "
        "buried.[[cite:ps-deiniol,g28-gerald-bangor,bgc-lewis]]",
        "## Deiniol’s Family",
        "Deiniol’s Latin Life, copied in 1602 by Sir Thomas Williams of Trefriw, makes him a son of Abbot Dunawd, son of Pabo "
        "Post Prydyn, a family of the north given land in Wales by Cyngen, king of Powys. He is said to have studied under "
        "Cadog, and Sir David Trevor counted him one of the seven blessed cousins. His feast is on 11 September.[[cite:g63-lbs-deiniol,ps-deiniol]]",
        "Churches bear his name at Worthenbury, Hawarden, Llangarron, Llanfor, Llanuwchllyn, Marchwiel and Itton, and at "
        "Llanddeiniol by Cardigan Bay. In Brittany he is honoured as Saint Denoual. At Hawarden, William Gladstone set up St "
        "Deiniol’s Library in 1889, today the only residential library in the United Kingdom.[[cite:g63-lbs-deiniol,g28-bg-deiniol,g24-gl-history]]",
        "## The Monks from the Dee",
        "Lewis gives a second account of the founding too. In AD 597 Deiniol’s father Dunawd led seven bishops and many learned "
        "men to meet Augustine. Some years later the king of Northumbria "
        "fell on the monks of Bangor Is-coed who had come to pray for their people before the battle of Chester, and only about "
        "fifty escaped into the mountains. Those who survived, the story goes, joined the brethren here and brought the name of "
        "their old monastery with them.[[cite:bgc-lewis]] Either way, the two Bangors, on the Dee and on the Menai, are bound "
        "together in the story of the church of the Britons.",
        "## Bishops of Gwynedd",
        "The first of Deiniol’s successors on record is Elfodd, and the see is said to have been given new lands by Rhodri Mawr "
        "and his son Anarawd, after a victory over the Saxons on the banks of the Conwy.[[cite:f27c-lewis-bangor,bgc-lewis]] The "
        "Dictionary of Welsh Biography remembers Elfodd for bringing the Welsh church to the Roman reckoning of Easter in 768, "
        "and the record of his death in 809 calls him ‘archiepiscopus Guenedote regione’, chief bishop in the land of Gwynedd. "
        "Nennius, who wrote the History of the Britons, called himself his pupil.[[cite:pk-elfoddw-dwb]]",
        "In AD 940, Lewis tells, Mordaf, bishop of Bangor, went to Rome with Hywel Dda and with Chebur of St Asaph to seek the "
        "pope’s blessing on Hywel’s laws.[[cite:f27c-lewis-bangor]] Later the church lay in ruins, until a synod at Westminster "
        "in 1102, attended by Hervé, bishop of Bangor, gave large sums for its restoration, in the years when Gruffudd ap Cynan "
        "was building up Gwynedd once more.[[cite:f27c-lewis-bangor]]",
        "## The Church of the Kings",
        "The cathedral we see today goes back to the early twelfth century, when the Norman church ended in a rounded apse at "
        "its east end. Part of a blocked window of that Romanesque church can still be seen in the south wall.[[cite:bgc-cadw-full]] "
        "These were the days of Gruffudd ap Cynan, king of Gwynedd, who left money to Bangor and, when he died in 1137, was "
        "buried in the presbytery to the left of the high altar.[[cite:g23-cadw-bangorcath,g11-lloyd-recovery,k3-gcynan-dwb]]",
        "His sons Owain Gwynedd and Cadwaladr were laid to rest here too, in a double vault before the high altar.[[cite:g04-dwb-cadwaladr,g23-gerald-gwynedd]] "
        "Owain was the greatest Welsh ruler of his age, who stood against Henry II and called himself prince of the Welsh, and "
        "a tomb recess in the south transept is held by tradition to keep his body still.[[cite:g07-dwb-owain,bgc-cadw-full]]",
        "## Gerald Comes to Bangor",
        "In 1188 Gerald of Wales came here with Archbishop Baldwin, who was preaching the crusade through Wales. They were "
        "received by the bishop and stayed the night, and Gerald was shown the tombs of the brothers.[[cite:g28-gerald-bangor,g23-gerald-gwynedd]] "
        "The next morning, after the archbishop had said mass, Bishop Gwion was pressed to take the cross, and Lewis notes "
        "it was ‘to the infinite regret of all the people’, who did not want to lose their bishop.[[cite:bgc-lewis]]",
        "## Burnt by King John",
        "In 1211 King John marched on Llywelyn Fawr’s Gwynedd. He camped on the Conwy and sent part of his army to burn Bangor. "
        "They broke into the cathedral, took Bishop Robert from before the high altar and carried him off, and freed him only "
        "for a heavy ransom, said to be two hundred hawks.[[cite:bgc-lewis,g80-brut-1210]] In the wars that followed the "
        "church was laid waste more than once.[[cite:bgc-lewis]]",
        "## Victory on the Menai",
        "In the last war of Llywelyn ap Gruffudd, in 1282, the land around Bangor saw one of the great Welsh victories. Edward I’s "
        "men built a bridge of boats across the Menai from Môn and crossed at low water, but the Welsh were waiting for them. "
        "Lewis records that fifteen knights, thirty-two esquires and a thousand soldiers fell.[[cite:bgc-lewis]] For a few "
        "weeks more Gwynedd stood free.",
        "## Bishop Anian Builds",
        "Bishop Anian, who held the see from 1267 to 1305, began rebuilding the crossing, the central tower and the Lady Chapel, "
        "though his tower was burnt down in 1309.[[cite:bgc-cadw-full]] He drew up his Liber Pontificalis about 1291, a "
        "missal which, as well as its rubrics, holds thirty-two offices and many anthems set to music for the use of the "
        "cathedral of Bangor. It had a dangerous life. It was lost in the troubles of the early fifteenth century and given "
        "back to the church in 1485, carried away again in the Civil War, and recovered once more by Bishop Humphreys.[[cite:f27c-lewis-bangor]] "
        "It is the greatest treasure of the cathedral.",
        "-> person-anian-bishop-of-bangor.html | Anian, bishop of Bangor 1267–1305",
        "## Owain Glyndŵr and Dean Dafydd Daron",
        "In the rising of Owain Glyndŵr, Bangor stood at the very heart of the cause. The plans of the rising, Lewis wrote, are "
        "said to have been made chiefly in the house of Dafydd Daron, dean of Bangor, and Owain set his own bishop, Llywelyn "
        "Byford, in the see. Both were outlawed by Henry IV for standing with their prince.[[cite:bgc-lewis]] In the wars of "
        "those years the city was laid waste and the cathedral left in ruin, and it lay so for nearly ninety years.[[cite:bgc-lewis]]",
        "## Rebuilt Again",
        "Bishop Dean rebuilt the choir at last, and when he left for Salisbury he gave his rich mitre and crozier to the next "
        "bishop of Bangor, on condition that he finished the work.[[cite:bgc-lewis,bgc-cadw-full]] Dean Richard Kyffin, "
        "who came about 1480, worked for Henry Tudor, the Welsh claimant, before Bosworth, and when Henry was king he was "
        "given leave to found a chantry in the south transept, at whose entrance he lies.[[cite:bgc-lewis]]",
        "Then Bishop Thomas Skevington built the present nave, with its arcade of six bays on eight-sided pillars, and the great "
        "western bell tower. Below the west window a Latin inscription still says that he had the tower and church made in "
        "1532.[[cite:bgc-cadw-full,g80-cadw-bangor-lb]] He asked for his heart to be buried near the image of Deiniol.[[cite:lp-bangor-coflein]]",
        "## The School by the Friary",
        "Learning grew up beside the cathedral too. The friary of Bangor was rebuilt about 1299 by Tudur ap Goronwy, lord of "
        "Penmynydd in Môn, and he was buried in its chapel in 1311. In 1557 Dr Geoffrey Glynn, brother of Bishop William "
        "Glynn, left the friary house and his lands in north Wales to found a free grammar school.[[cite:f27c-lewis-bangor]] "
        "It became known as Friars School, and in 1737 the young Goronwy Owen of Môn came to it, and there became a classical "
        "scholar before going on to Jesus College, Oxford.[[cite:pv-goronwy-dwb]]",
        "## The Civil War",
        "In the Civil War the services stopped, and the cathedral was used as a stable for the horses of the parliament’s "
        "troops. Its monuments and shrines were broken and its income taken.[[cite:bgc-lewis]] It was given back to the see "
        "after the Restoration, and its bishops set about mending it once more.[[cite:bgc-lewis]]",
        "## Scott and the Tower",
        "A chapter house and library were raised before 1721, and in 1824 John Hall of Bangor began a full restoration.[[cite:bgc-cadw-full]] "
        "Then George Gilbert Scott restored the cathedral from 1868 to 1880, above all its eastern half, and rebuilt the "
        "crossing. He designed a tall central tower, but the foundations could not carry it and there was no money to build "
        "it, and only in 1966 and 1967 did A. D. R. Caroe make the low tower we see today.[[cite:bgc-cadw-full,lp-bangor-coflein]] "
        "Lewis had measured the church in his day at 214 feet long and 96 feet across the transepts.[[cite:f27c-lewis-bangor]]",
        "## Glass, Paint and Carved Stone",
        "Look closely and the church is full of smaller treasures from every age. In the chancel, by a low blocked doorway, "
        "stands a carved wooden statue from the Netherlands of the seventeenth century, set in an old window opening, and two "
        "broken medieval stone crucifixes have been saved, one at the tomb recess and one at the reredos.[[cite:bgc-cadw-full]] "
        "In the Lady Chapel a painting of 1934 by Brian Thomas fills the arch that once opened into the medieval Lady Chapel.[[cite:bgc-cadw-full]]",
        "The east window is by Clayton and Bell, of 1873, and the south transept window was made in 1885 by Mayer of Munich. "
        "Outside, the end walls of the transepts have plate-traceried windows, with dog-tooth carving on the north, the central "
        "tower has two carved roundels on each face, and the lead rainwater heads still bear the date 1791.[[cite:bgc-cadw-full]] "
        "Each of them is a small mark left by one of the many hands that have cared for Deiniol’s church.",
        "## The Great Organ",
        "The cathedral’s organ is the largest pipe organ in Wales, a four-manual instrument, and most of its 4,210 pipes were "
        "made in 1873 by the famous organ builders William Hill, who added more in 1897.[[cite:fin2-oc-bangororgan]] In "
        "1849 Lewis noted a service in Cymraeg (Welsh) every Sunday, and the cathedral has kept the two languages of Wales "
        "side by side ever since.[[cite:f27c-lewis-bangor]]",
        "## Visiting Bangor Cathedral",
        "Come in by the south-west door beneath its old carved niche. The nave runs ahead under an oak roof with carved bosses "
        "and battlemented beams, and by the door stands a fifteenth-century eight-sided font.[[cite:bgc-cadw-full]] At the "
        "west end of the north arcade hangs the Mostyn Christ, a carved wooden figure of Christ bound, said to be dated 1518 "
        "and perhaps brought from Rhuddlan Priory.[[cite:bgc-cadw-full,g04-coflein-bangorcath]]",
        "Walk on to the crossing and through Oldrid Scott’s choir screen of 1908 into the choir, with its tiled floor, "
        "canopied stalls and Scott’s timber roof. In the south transept, now the Lady Chapel, is the tomb recess of Owain "
        "Gwynedd, and at the north-west end a group of carved medieval stones, among them the fine fourteenth-century "
        "memorial of a lady named Eva.[[cite:bgc-cadw-full]] Three windows hold glass by David Evans of Shrewsbury, first made "
        "in 1838 for the east window.[[cite:bgc-cadw-full]]",
        "From Deiniol’s wattled fence to Skevington’s tower, the church in the hollow has been burnt by kings, left in ruin in "
        "the wars of Owain Glyndŵr and stabled by soldiers, and raised up again every time. It still keeps the graves of the princes of "
        "Gwynedd and the name of its founder, and it is still the oldest seat of a bishop in all of Britain.",
        "-> person-deiniol.html | Deiniol, founder of Bangor",
        "-> person-owain-gwynedd.html | Owain Gwynedd, buried in the cathedral",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Eglwys Gadeiriol Bangor, eglwys Deiniol Sant, yn isel yng nghanol y ddinas, mewn pant rhwng y bryniau ac Afon "
        "Menai. Fe’i cyfrifir yn sylfaen eglwys gadeiriol hynaf Prydain, ac ynddi gorwedd brenhinoedd "
        "mawr Gwynedd, Gruffudd ap Cynan a’i fab Owain Gwynedd. Ers bron i bymtheg can mlynedd bu’n fam eglwys gogledd Cymru a "
        "Chymry Gwynedd a Môn.[[cite:bgc-cadw-full,lp-bangor-coflein,g23-cadw-bangorcath,k3-gcynan-dwb,g07-dwb-owain]]",
        "|| Sefydlwyd | Gan Ddeiniol, tua 525 OC; yn esgobaeth tua 550 OC[[cite:bgc-cadw-full,bgc-lewis,ps-deiniol]]",
        "|| Brenhinoedd a gladdwyd | Gruffudd ap Cynan, Owain Gwynedd[[cite:k3-gcynan-dwb,g07-dwb-owain]]",
        "|| Corff a thŵr gorllewinol | Yr Esgob Skevington, 1532[[cite:bgc-cadw-full]]",
        "|| Adferwyd | Gan George Gilbert Scott, 1868–1880[[cite:bgc-cadw-full]]",
        "## Clawdd Plethedig Deiniol",
        "Roedd Deiniol yn fab i Ddunawd, abad mynachlog fawr Bangor Is-coed ar lan Dyfrdwy. Tua 525 OC, medd Samuel Lewis, "
        "cododd goleg yma i ddysgu’r ifanc ac i gynnal clerigwyr y gogledd.[[cite:bgc-lewis]] Mae’r ddinas yn cael ei henw o’r "
        "bangor, y ffens o ganghennau plethedig a amgylchynai ei sefydliad, ac nid yw’r enw erioed wedi ei gadael.[[cite:g28-bg-deiniol,ps-deiniol,g04-coflein-bangor]]",
        "Tua 550 OC rhoddodd Maelgwn Gwynedd, brenin Gwynedd, diroedd a rhyddfreiniau i’r coleg a’i wneud yn sedd esgob. "
        "Cysegrwyd Deiniol yn esgob cyntaf, yn ôl Llyfr Llandaf gan Ddyfrig ei hun.[[cite:bgc-lewis,g63-lbs-deiniol]] Bu farw "
        "yn 584 a’i gladdu ar Ynys Enlli, ynys y saint, lle claddwyd cynifer o wŷr sanctaidd Cymru.[[cite:ps-deiniol,g28-gerald-bangor,bgc-lewis]]",
        "## Teulu Deiniol",
        "Mae Buchedd Ladin Deiniol, a gopïwyd yn 1602 gan Syr Thomas Williams o Drefriw, yn ei wneud yn fab i’r Abad Dunawd, mab "
        "Pabo Post Prydyn, teulu o’r gogledd a gafodd dir yng Nghymru gan Gyngen, brenin Powys. Dywedir iddo astudio dan Gadog, "
        "a chyfrifodd Syr David Trevor ef yn un o’r saith cefnder gwynfydedig. Mae ei ŵyl ar 11 Medi.[[cite:g63-lbs-deiniol,ps-deiniol]]",
        "Mae eglwysi’n dwyn ei enw yn Worthenbury, Penarlâg, Llangarron, Llanfor, Llanuwchllyn, Marchwiail ac Itton, ac yn "
        "Llanddeiniol ger Bae Ceredigion. Yn Llydaw fe’i hanrhydeddir fel Sant Denoual. Ym Mhenarlâg sefydlodd William Gladstone "
        "Lyfrgell Deiniol Sant yn 1889, heddiw’r unig lyfrgell breswyl yn y Deyrnas Unedig.[[cite:g63-lbs-deiniol,g28-bg-deiniol,g24-gl-history]]",
        "## Y Mynaich o Ddyfrdwy",
        "Mae Lewis yn rhoi ail hanes am y sefydlu hefyd. Yn 597 OC arweiniodd Dunawd, tad Deiniol, saith esgob a llawer o wŷr "
        "dysgedig i gyfarfod ag Awstin. Rai blynyddoedd wedyn ymosododd brenin "
        "Northumbria ar fynaich Bangor Is-coed a ddaeth i weddïo dros eu pobl cyn brwydr Caer, a dim ond tua hanner cant a "
        "ddihangodd i’r mynyddoedd. Ymunodd y rhai a oroesodd, medd yr hanes, â’r brodyr yma a dod ag enw eu hen fynachlog "
        "gyda hwy.[[cite:bgc-lewis]] Y naill ffordd neu’r llall, mae’r ddau Fangor, ar Ddyfrdwy ac ar Fenai, ynghlwm wrth ei "
        "gilydd yn hanes eglwys y Brythoniaid.",
        "## Esgobion Gwynedd",
        "Y cyntaf o olynwyr Deiniol a gofnodir yw Elfodd, a dywedir i Rodri Mawr a’i fab Anarawd roi tiroedd newydd i’r "
        "esgobaeth, wedi buddugoliaeth dros y Saeson ar lannau Conwy.[[cite:f27c-lewis-bangor,bgc-lewis]] Mae’r Bywgraffiadur "
        "yn cofio Elfodd am ddod â’r eglwys Gymreig at gyfrif Rhufain o’r Pasg yn 768, ac mae cofnod ei farw yn 809 yn ei alw’n "
        "‘archiepiscopus Guenedote regione’, prif esgob gwlad Gwynedd. Galwodd Nennius, a ysgrifennodd Hanes y Brythoniaid, ei "
        "hun yn ddisgybl iddo.[[cite:pk-elfoddw-dwb]]",
        "Yn 940 OC, medd Lewis, aeth Mordaf, esgob Bangor, i Rufain gyda Hywel Dda a Chebur o Lanelwy i geisio bendith y pab ar "
        "gyfreithiau Hywel.[[cite:f27c-lewis-bangor]] Yn ddiweddarach bu’r eglwys yn adfail, nes i synod yn Westminster yn 1102, "
        "a fynychwyd gan Hervé, esgob Bangor, roi symiau mawr at ei hadfer, yn y blynyddoedd pan oedd Gruffudd ap Cynan yn "
        "adeiladu Gwynedd unwaith eto.[[cite:f27c-lewis-bangor]]",
        "## Eglwys y Brenhinoedd",
        "Mae’r eglwys gadeiriol a welwn heddiw yn mynd yn ôl i ddechrau’r ddeuddegfed ganrif, pan oedd yr eglwys Normanaidd yn "
        "gorffen mewn cromen gron yn ei phen dwyreiniol. Gellir gweld rhan o ffenestr gaeedig o’r eglwys Romanésg honno yn y mur "
        "deheuol o hyd.[[cite:bgc-cadw-full]] Dyma ddyddiau Gruffudd ap Cynan, brenin Gwynedd, a adawodd arian i Fangor a, pan fu "
        "farw yn 1137, a gladdwyd yn y presbyteri i’r chwith o’r allor fawr.[[cite:g23-cadw-bangorcath,g11-lloyd-recovery,k3-gcynan-dwb]]",
        "Claddwyd ei feibion Owain Gwynedd a Chadwaladr yma hefyd, mewn claddgell ddwbl o flaen yr allor fawr.[[cite:g04-dwb-cadwaladr,g23-gerald-gwynedd]] "
        "Owain oedd rheolwr Cymreig mwyaf ei oes, a safodd yn erbyn Harri II a’i alw ei hun yn dywysog y Cymry, ac mae "
        "traddodiad yn dweud bod cilfach fedd yn y transept deheuol yn dal ei gorff o hyd.[[cite:g07-dwb-owain,bgc-cadw-full]]",
        "## Gerallt yn Dod i Fangor",
        "Yn 1188 daeth Gerallt Gymro yma gyda’r Archesgob Baldwin, a oedd yn pregethu’r groesgad drwy Gymru. Croesawyd hwy gan "
        "yr esgob ac arhosasant y nos, a dangoswyd beddau’r brodyr i Gerallt.[[cite:g28-gerald-bangor,g23-gerald-gwynedd]] Fore "
        "trannoeth, wedi i’r archesgob ddweud yr offeren, pwyswyd ar yr Esgob Gwion i gymryd y groes, a noda Lewis mai ‘er gofid "
        "mawr i’r holl bobl’ y bu hynny, gan nad oeddent am golli eu hesgob.[[cite:bgc-lewis]]",
        "## Llosgi gan y Brenin John",
        "Yn 1211 ymdeithiodd y Brenin John ar Wynedd Llywelyn Fawr. Gwersyllodd ar lan Conwy ac anfon rhan o’i fyddin i losgi "
        "Bangor. Torasant i mewn i’r eglwys gadeiriol, cymryd yr Esgob Robert o flaen yr allor fawr a’i gludo ymaith, a’i "
        "ryddhau dim ond am bridwerth trwm, dau gant o hebogiaid meddir.[[cite:bgc-lewis,g80-brut-1210]] Yn y rhyfeloedd a "
        "ddilynodd anrheithiwyd yr eglwys fwy nag unwaith.[[cite:bgc-lewis]]",
        "## Buddugoliaeth ar y Fenai",
        "Yn rhyfel olaf Llywelyn ap Gruffudd, yn 1282, gwelodd y tir o gwmpas Bangor un o fuddugoliaethau mawr y Cymry. Cododd "
        "gwŷr Edward I bont o gychod ar draws y Fenai o Fôn a chroesi ar drai, ond roedd y Cymry’n aros amdanynt. Cofnoda Lewis i "
        "bymtheg marchog, deuddeg ar hugain o yswain a mil o filwyr syrthio.[[cite:bgc-lewis]] Am rai wythnosau eto safodd "
        "Gwynedd yn rhydd.",
        "## Yr Esgob Anian yn Adeiladu",
        "Dechreuodd yr Esgob Anian, a ddaliodd yr esgobaeth o 1267 hyd 1305, ailgodi’r groesfa, y tŵr canol a Chapel Mair, er i’w "
        "dŵr gael ei losgi yn 1309.[[cite:bgc-cadw-full]] Lluniodd ei Liber Pontificalis tua 1291, llyfr offeren sydd, yn ogystal "
        "â’i gyfarwyddiadau, yn dal deuddeg gwasanaeth ar hugain a llawer o anthemau ar gerddoriaeth at ddefnydd eglwys "
        "gadeiriol Bangor. Cafodd fywyd peryglus. Fe’i collwyd yn helyntion dechrau’r bymthegfed ganrif a’i roi’n ôl i’r eglwys "
        "yn 1485, ei gludo ymaith eto yn y Rhyfel Cartref, a’i adfer unwaith eto gan yr Esgob Humphreys.[[cite:f27c-lewis-bangor]] "
        "Dyma drysor mwyaf yr eglwys gadeiriol.",
        "-> person-anian-bishop-of-bangor.html | Anian, esgob Bangor 1267–1305",
        "## Owain Glyndŵr a’r Deon Dafydd Daron",
        "Yng ngwrthryfel Owain Glyndŵr safai Bangor yng nghalon yr achos. Dywedir, ysgrifennodd Lewis, i gynlluniau’r gwrthryfel "
        "gael eu gwneud yn bennaf yn nhŷ Dafydd Daron, deon Bangor, a gosododd Owain ei esgob ei hun, Llywelyn Byford, yn yr "
        "esgobaeth. Gwnaeth Harri IV y ddau yn herwyr am sefyll gyda’u tywysog.[[cite:bgc-lewis]] Yn rhyfeloedd y blynyddoedd "
        "hynny anrheithiwyd y ddinas a gadawyd yr eglwys gadeiriol yn adfail, a bu felly am bron i naw deg mlynedd.[[cite:bgc-lewis]]",
        "## Ei Hailgodi Eto",
        "Ailgododd yr Esgob Dean y côr o’r diwedd, a phan aeth i Salisbury rhoddodd ei feitr a’i fagl gyfoethog i esgob nesaf "
        "Bangor, ar yr amod ei fod yn gorffen y gwaith.[[cite:bgc-lewis,bgc-cadw-full]] Gweithiodd y Deon Richard Kyffin, a "
        "ddaeth tua 1480, dros Harri Tudur, yr hawliwr Cymreig, cyn Bosworth, a phan ddaeth Harri’n frenin cafodd ganiatâd i "
        "sefydlu siantri yn y transept deheuol, ac wrth ei fynedfa y gorwedd.[[cite:bgc-lewis]]",
        "Yna cododd yr Esgob Thomas Skevington gorff presennol yr eglwys, gyda’i arcêd o chwe chilfach ar golofnau wythochrog, "
        "a’r tŵr clychau gorllewinol mawr. Dan y ffenestr orllewinol mae arysgrif Ladin yn dal i ddweud iddo beri gwneud y tŵr "
        "a’r eglwys yn 1532.[[cite:bgc-cadw-full,g80-cadw-bangor-lb]] Gofynnodd am gladdu ei galon ger delw Deiniol.[[cite:lp-bangor-coflein]]",
        "## Yr Ysgol wrth y Brodordy",
        "Tyfodd dysg wrth ymyl yr eglwys gadeiriol hefyd. Ailgodwyd brodordy Bangor tua 1299 gan Dudur ap Goronwy, arglwydd "
        "Penmynydd ym Môn, a chladdwyd ef yn ei gapel yn 1311. Yn 1557 gadawodd Dr Geoffrey Glynn, brawd yr Esgob William Glynn, "
        "dŷ’r brodordy a’i diroedd yng ngogledd Cymru i sefydlu ysgol ramadeg rydd.[[cite:f27c-lewis-bangor]] Daeth yn adnabyddus "
        "fel Ysgol Friars, ac yn 1737 daeth y Goronwy Owen ifanc o Fôn iddi, a dod yno’n ysgolhaig clasurol cyn mynd ymlaen i "
        "Goleg Iesu, Rhydychen.[[cite:pv-goronwy-dwb]]",
        "## Y Rhyfel Cartref",
        "Yn y Rhyfel Cartref peidiodd y gwasanaethau, a defnyddiwyd yr eglwys gadeiriol yn stabl i geffylau milwyr y senedd. "
        "Torrwyd ei chofebau a’i chysegrfeydd a chymerwyd ei hincwm.[[cite:bgc-lewis]] Fe’i rhoddwyd yn ôl i’r esgobaeth wedi’r "
        "Adferiad, ac aeth ei hesgobion ati i’w thrwsio unwaith eto.[[cite:bgc-lewis]]",
        "## Scott a’r Tŵr",
        "Codwyd cabidyldy a llyfrgell cyn 1721, ac yn 1824 dechreuodd John Hall o Fangor adferiad llawn.[[cite:bgc-cadw-full]] "
        "Yna adferodd George Gilbert Scott yr eglwys gadeiriol o 1868 hyd 1880, yn bennaf ei rhan ddwyreiniol, ac ailgodi’r "
        "groesfa. Cynlluniodd dŵr canol uchel, ond ni allai’r sylfeini ei ddal ac nid oedd arian i’w godi, a dim ond yn 1966 a "
        "1967 y gwnaeth A. D. R. Caroe y tŵr isel a welwn heddiw.[[cite:bgc-cadw-full,lp-bangor-coflein]] Roedd Lewis wedi mesur "
        "yr eglwys yn ei ddydd yn 214 troedfedd o hyd a 96 troedfedd ar draws y transeptau.[[cite:f27c-lewis-bangor]]",
        "## Gwydr, Paent a Charreg Gerfiedig",
        "Edrychwch yn fanwl ac mae’r eglwys yn llawn o drysorau llai o bob oes. Yn y gangell, wrth ddrws isel caeedig, saif "
        "cerflun pren o’r Iseldiroedd o’r ail ganrif ar bymtheg, mewn hen agoriad ffenestr, ac achubwyd dwy groes garreg "
        "ganoloesol doredig, un wrth y gilfach fedd ac un wrth y reredos.[[cite:bgc-cadw-full]] Yng Nghapel Mair mae paentiad o "
        "1934 gan Brian Thomas yn llenwi’r bwa a agorai unwaith i Gapel Mair canoloesol.[[cite:bgc-cadw-full]]",
        "Gwaith Clayton a Bell o 1873 yw’r ffenestr ddwyreiniol, a gwnaed ffenestr y transept deheuol yn 1885 gan Mayer o "
        "München. Y tu allan, mae gan furiau pen y transeptau ffenestri tresi plât, gyda cherfiadau dant ci ar y gogledd, mae gan "
        "y tŵr canol ddau gylch cerfiedig ar bob wyneb, ac mae’r pennau landeri plwm yn dal i ddwyn y dyddiad 1791.[[cite:bgc-cadw-full]] "
        "Mae pob un ohonynt yn ôl bach a adawyd gan un o’r dwylo niferus a fu’n gofalu am eglwys Deiniol.",
        "## Yr Organ Fawr",
        "Organ yr eglwys gadeiriol yw’r organ bibau fwyaf yng Nghymru, offeryn pedwar llawfwrdd, a gwnaed y rhan fwyaf o’i "
        "4,210 o bibau yn 1873 gan yr adeiladwyr organau enwog William Hill, a ychwanegodd fwy yn 1897.[[cite:fin2-oc-bangororgan]] "
        "Yn 1849 nododd Lewis wasanaeth yn Gymraeg bob Sul, ac mae’r eglwys gadeiriol wedi cadw dwy iaith Cymru ochr yn ochr byth ers hynny.[[cite:f27c-lewis-bangor]]",
        "## Ymweld ag Eglwys Gadeiriol Bangor",
        "Dewch i mewn drwy’r drws de-orllewinol dan ei hen gilfach gerfiedig. Mae corff yr eglwys yn rhedeg o’ch blaen dan do "
        "derw gyda bosau cerfiedig a thrawstiau bylchog, ac wrth y drws saif bedyddfaen wythochrog o’r bymthegfed ganrif.[[cite:bgc-cadw-full]] "
        "Ym mhen gorllewinol yr arcêd ogleddol crog Crist Mostyn, ffigwr pren cerfiedig o Grist wedi’i rwymo, y dywedir ei fod "
        "wedi’i ddyddio 1518 ac efallai wedi dod o Briordy Rhuddlan.[[cite:bgc-cadw-full,g04-coflein-bangorcath]]",
        "Cerddwch ymlaen at y groesfa a thrwy sgrin côr Oldrid Scott o 1908 i’r côr, gyda’i lawr teils, ei seddau canopïog a "
        "tho pren Scott. Yn y transept deheuol, Capel Mair erbyn hyn, mae cilfach fedd Owain Gwynedd, ac yn y pen "
        "gogledd-orllewinol mae casgliad o gerrig cerfiedig canoloesol, yn eu plith gofeb gain o’r bedwaredd ganrif ar ddeg i "
        "wraig o’r enw Efa.[[cite:bgc-cadw-full]] Mae tair ffenestr yn dal gwydr gan David Evans o Amwythig, a wnaed gyntaf yn "
        "1838 i’r ffenestr ddwyreiniol.[[cite:bgc-cadw-full]]",
        "O glawdd plethedig Deiniol i dŵr Skevington, llosgwyd yr eglwys yn y pant gan frenhinoedd, fe’i gadawyd yn adfail yn rhyfeloedd Owain "
        "Glyndŵr ac fe’i gwnaed yn stabl gan filwyr, ac fe’i codwyd eto bob tro. Mae’n dal i gadw beddau tywysogion Gwynedd ac "
        "enw ei sylfaenydd, a hi o hyd yw sedd esgob hynaf Prydain gyfan.",
        "-> person-deiniol.html | Deiniol, sylfaenydd Bangor",
        "-> person-owain-gwynedd.html | Owain Gwynedd, a gladdwyd yn yr eglwys gadeiriol",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
