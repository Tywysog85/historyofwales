"""Eglwys Gadeiriol Llandaf, Llandaff Cathedral: the ten-minute page, the second of the cathedrals (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"; 28 Nov "Do them all"). Same format as
src/place_long.py; the place id is "llandaf". This text takes the place of the older LONG["llandaf"]
(place_long_saints_b.py), GROW["llandaf"] (place_grow_saints_b.py) and ADD["place:llandaf"] (five_gsd4c.py), which are
folded in here; their CITES stay where they were.

New source, prefix lld-: Cadw's full listed-building report 13710 (read 28 Nov 2026). House rules (EDITORIAL.md):
Lleurwg's church told as the Welsh tradition holds it, never as myth; Dyfrig and Teilo told proudly; never "Celts";
Cadw's quoted hard words on John Wood's temple are left out."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["lld-cadw-full"] = src(
    "Cadw listed building 13710", "Adeilad rhestredig Cadw 13710", "Llandaff Cathedral (listed building 13710), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "The site first held a pre-Norman monastic church; Urban, the second Norman bishop, rebuilt on a greater scale from 1120, "
    "and the sanctuary arch, two doorways and fragments survive from that church, finished about 1170; Bishop Henry of "
    "Abergavenny largely replaced it in the thirteenth century, and the choir, nave and west front survive from his time; the "
    "Lady Chapel is late thirteenth century and the nave aisles were remodelled in the fourteenth; the north-west or Jasper "
    "Tower dates from the late fifteenth century; after the Great Storm of 1703 the south-west tower fell through the nave roof "
    "in 1722; in 1734 John Wood the elder of Bath made a new church out of the choir and the east end of the nave, after his "
    "ideas of the Temple of Solomon, in use for a century amid the ruins; T. H. Wyatt began restoring in 1841, but the "
    "cathedral today is almost wholly the work of John Prichard, son of a vicar choral, who began with the Lady Chapel east "
    "window in 1843, was in sole charge from 1845 and from 1852 completed the nave and west front with J. P. Seddon as partner; "
    "the restoration was finished about 1870; in January 1941 a land-mine exploding outside the south front wrecked the roofs "
    "and many fittings; Sir Charles Nicholson began the restoration, and after his death in 1949 George Pace finished it by "
    "1960, lowering the choir arch and placing a division between nave and choir; the spire was restored in 1956; the medieval "
    "work is mostly in Dundry stone from Somerset, with local blue lias, Sutton stone and Purbeck marble; the post-war work is "
    "in concrete faced with glacial pebbles and Pennant sandstone; the roofs are of Welsh slate and lead; the west front is "
    "Early English, with a carved bishop in the doorway, flanked by the Perpendicular Jasper Tower and the Victorian "
    "south-west tower.",
    "Eglwys fynachaidd o’r cyfnod cyn y Normaniaid oedd ar y safle gyntaf; ailgododd Urban, yr ail esgob Normanaidd, ar raddfa "
    "fwy o 1120, ac mae bwa’r cysegr, dau ddrws a darnau’n goroesi o’r eglwys honno, a orffennwyd tua 1170; disodlodd yr Esgob "
    "Henry o’r Fenni hi gan mwyaf yn y drydedd ganrif ar ddeg, ac o’i amser ef y mae’r côr, corff yr eglwys a’r ffrynt "
    "gorllewinol; mae Capel Mair o ddiwedd y drydedd ganrif ar ddeg ac ailwampiwyd eiliau corff yr eglwys yn y bedwaredd; mae’r "
    "tŵr gogledd-orllewinol, Tŵr Siasbar, o ddiwedd y bymthegfed ganrif; wedi’r Storm Fawr yn 1703 syrthiodd y tŵr "
    "de-orllewinol drwy do corff yr eglwys yn 1722; yn 1734 gwnaeth John Wood yr hynaf o Gaerfaddon eglwys newydd o’r côr a "
    "phen dwyreiniol corff yr eglwys, ar sail ei syniadau am Deml Solomon, a fu mewn defnydd am ganrif ynghanol yr adfeilion; "
    "dechreuodd T. H. Wyatt adfer yn 1841, ond gwaith John Prichard, mab ficer corawl, yw’r eglwys gadeiriol heddiw bron yn "
    "llwyr: dechreuodd â ffenestr ddwyreiniol Capel Mair yn 1843, roedd yn unig ofal o 1845 ac o 1852 cwblhaodd gorff yr eglwys "
    "a’r ffrynt gorllewinol gyda J. P. Seddon yn bartner; gorffennwyd yr adfer tua 1870; ym mis Ionawr 1941 drylliodd ffrwydryn "
    "tir y tu allan i’r ffrynt deheuol y toeau a llawer o’r celfi; dechreuodd Syr Charles Nicholson yr adfer, ac wedi ei farw "
    "yn 1949 gorffennodd George Pace y gwaith erbyn 1960, gan ostwng bwa’r côr a gosod rhaniad rhwng corff yr eglwys a’r côr; "
    "adferwyd y meindwr yn 1956; mae’r gwaith canoloesol gan mwyaf o garreg Dundry o Wlad yr Haf, gyda lias glas lleol, carreg "
    "Sutton a marmor Purbeck; mae’r gwaith wedi’r rhyfel mewn concrit wedi’i wynebu â cherrig mân rhewlifol a thywodfaen "
    "Pennant; mae’r toeau o lechi Cymru a phlwm; mae’r ffrynt gorllewinol yn Seisnig Gynnar, gydag esgob cerfiedig yn y drws, "
    "rhwng Tŵr Siasbar Perpendicwlar a’r tŵr de-orllewinol Fictoraidd.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13710")

LONG["llandaf"] = dict(
    en=[
        "Llandaf Cathedral, Eglwys Gadeiriol Llandaf, stands in a hollow beside the river Taf, in what is now the north-west "
        "of Cardiff. It is the church of Dyfrig, Teilo and Euddogwy, and Welsh tradition holds that the first church of the "
        "Cymry (the Welsh) was raised here, by King Lleurwg himself. Its very name tells its story: Llan ar Dâf, the church "
        "on the Taf.[[cite:g80-lbs-lucius,g80-liber-lucius,g28-bg-dyfrig,g80-llandaff-history,f16b-lewis-llandaf]]",
        "|| Patron saints | Dyfrig, Teilo, Euddogwy and Peter[[cite:g28-bg-dyfrig]]",
        "|| Cathedral begun | 1120, by Bishop Urban[[cite:g04-cadw-llandaf,g07-lloyd-urban,lp-llandaf-coflein]]",
        "|| King buried | Meurig ap Tewdrig, king of Gwent[[cite:fin2-ebk-meurig]]",
        "|| Restored | By John Prichard about 1843–1870, and by George Pace after 1941[[cite:lld-cadw-full]]",
        "## The First Church of Britain",
        "The story of Llandaf begins, in the Welsh tradition, with Lleurwg, king of the Britons in the second century. He "
        "asked Pope Eleutherius to send teachers of the faith, and Elfan, Medwy, Dyfan and Ffagan came to Britain, and the king "
        "and the nobles of all Britain received baptism. An old Welsh chronicle says that Lleurwg first raised a church at "
        "Llandaf, the first of the churches of the Cymry, and the Welsh Triads that he first gave lands to those of the "
        "faith. Iolo Morganwg’s manuscripts tell at length of this early foundation.[[cite:g80-lbs-lucius,g80-liber-lucius,g37-llandaf-lucius]]",
        "The names of those first teachers are still written across the land around the cathedral. Old churches of three of the four, among them Dyfan and Ffagan, still stand near Llandaf. So the faith of the Britons was planted here, "
        "in the lowlands of Morgannwg, long before the Saxons ever came to these islands.[[cite:g80-lbs-lucius]]",
        "## Dyfrig, the First Bishop",
        "The cathedral counts Dyfrig as its first bishop. He was the grandson of Pebiau, king of Ergyng, the land between the "
        "Wye and the Monnow, and he spread the faith through Ergyng and Gwent. The sick, his Life says, ‘were healed, and cured "
        "of various disorders by the laying on of his hands’.[[cite:g28-dyfrig-life,g62-lbs-dyfrig]] Samuel Lewis recorded that "
        "he was consecrated by Garmon and Lupus, the bishops who came from Gaul to strengthen the Church of the Britons.[[cite:f16b-lewis-llandaf]]",
        "Dyfrig was a teacher of teachers. In Lent he visited the house of Illtud, and there he ordained Samson, son of Amon, "
        "deacon, priest and bishop, the Samson who later founded Dol in Brittany. Worn by age, Dyfrig gave up his office and "
        "lived as a hermit on Ynys Enlli, the island of the saints, and he died there on a Sunday, 14 November.[[cite:g28-dyfrig-life]]",
        "## Teilo of Penally",
        "Teilo, who followed Dyfrig as bishop, was born at Penally near Tenby. He was also called Eliud, and as a pupil of "
        "Paulinus he became a close friend of Dewi. When the yellow plague came, about AD 547, he led his monks away through "
        "Cornwall, where King Geraint made him his confessor, to Samson at Dol in Brittany. The great orchard they planted "
        "there, some three miles long, is still called the orchards of Teilo and Samson.[[cite:ps-teilo,g63-lbs-teilo,g28-teilo-life]]",
        "Lewis says that Teilo set up a college at Llandaf called Bangor Teilo, and that the church itself was long called "
        "Llan Deilaw after him.[[cite:f16b-lewis-llandaf]] Teilo died at Llandeilo Fawr, and his day is 9 February. On the "
        "night of his burial, the Life says, his body became three, so that Penally, Llandeilo Fawr and Llandaf could each keep "
        "him. Old glass in the cathedral shows him riding a stag.[[cite:g63-lbs-teilo,g38-teilo-ll,g28-bg-teilo]]",
        "## The Tomb of a King",
        "The kings of Gwent were the friends of this church. Meurig ap Tewdrig, king of Gwent, gave Llandaf its first lands, "
        "Lewis wrote, and he is said to have been a great patron of the church that became the cathedral, and to have been "
        "buried here.[[cite:f16b-lewis-llandaf,fin2-ebk-meurig]] His father Tewdrig was a hero too. He left his hermitage to "
        "lead his people against the Saxons, won the victory at the ford of Tintern but was wounded there, and died at "
        "Mathern, Merthyr Tewdrig, which became one of the manors of the bishops of Llandaf.[[cite:g29-liber-tewdrig,g29-lloyd-tewdrig]]",
        "## Bishops of Learning",
        "Through the age of the Welsh kings, the bishops of Llandaf were men of learning and law. Lewis writes that Bishop "
        "Marchlwys was chosen by Hywel Dda among those who drew up his laws. The church was burned by the Danes in AD 987, but "
        "it rose again, and Bishop Bledri, who held the see from 993 to 1022, was called Bledri the Wise, the most eminent "
        "scholar of his time, who set up schools in every church of his diocese. His successor Joseph bade the clergy teach "
        "the people to read the scriptures without payment.[[cite:f16b-lewis-llandaf]]",
        "The oldest work of human hands inside the cathedral comes from those years. In the south aisle stands a stone cross of "
        "the late tenth or early eleventh century, from the time when Llandaf was still the church of the bishops of Morgannwg "
        "before the Normans came.[[cite:g4c-ll-history]] It is a link back to the Christian presence that the cathedral traces "
        "on this site to the sixth century, to Dyfrig and Teilo, its first two bishops.",
        "## Urban Brings Dyfrig Home",
        "When the Normans came, the old church was small. Bishop Urban found it only 28 feet long, and in 1119 he went to Pope "
        "Calixtus II at Rheims to win the rights of his see.[[cite:f16b-lewis-llandaf,g07-lloyd-urban]] In 1120 he began to "
        "rebuild on a far greater scale, and on 7 May that year the body of Dyfrig was brought from Ynys Enlli to lie in the "
        "new church. From then on Dyfrig, Teilo and Euddogwy were its patron saints, with St Peter.[[cite:g28-dyfrig-life,g04-cadw-llandaf,g28-bg-dyfrig]]",
        "Urban’s church was finished about 1170. Its sanctuary arch still stands behind "
        "the high altar, with two of its doorways.[[cite:lld-cadw-full]]",
        "## The Book of Llandaf",
        "In Urban’s day the great Book of Llandaf, Liber Landavensis, was written here, between about 1120 and 1140. Its "
        "compiler is said to have been Galfrid, Urban’s brother. It holds the Lives of Dyfrig, Teilo and Euddogwy, with the "
        "charters of the kings and lords who gave land to their church, among them the old grants of the kings of Gwent and "
        "Ergyng.[[cite:llandav-nlw,g74-rees-liber,g38-life-dubricius,g38-teilo-ll,ps-euddogwy]] It is one of the treasures of "
        "the National Library of Wales today, and without it much of the early history of south-east Wales would be lost.",
        "## The Builders of the Middle Ages",
        "Other bishops carried the work on. Henry of Abergavenny rebuilt the church in the thirteenth century, and the choir, "
        "the nave and the west front are his.[[cite:lld-cadw-full]] His west front, in the early Gothic style, still greets "
        "those who come down the hill from the green, with a carved figure of a bishop over its doorway.[[cite:g4c-ll-history,lld-cadw-full]] "
        "By the middle of the thirteenth century the Chapter House had been added, and then William de Braose, who died in "
        "1287, built the Lady Chapel at the east end.[[cite:g4c-ll-history,g80-llandaff-history]]",
        "The masons brought fine Dundry stone across the Severn from Somerset, and used local blue lias and Sutton stone, with "
        "dark Purbeck marble inside.[[cite:lld-cadw-full]] In the late fifteenth century the north-west tower was raised. It "
        "bears the name of Jasper Tudor, Siasbar Tudur, uncle of Henry VII, lord of Glamorgan in the years after Bosworth.[[cite:lld-cadw-full,g08-dwb-jasper]] "
        "Gerald of Wales was chosen for this see in 1191 and refused it, and William Morgan, who gave the Cymry their Bible, "
        "was bishop of Llandaf from 1595 until he moved to St Asaph in 1601.[[cite:f16b-lewis-llandaf]]",
        "## A Temple Inside the Ruins",
        "After the Reformation the great church fell into decay. The Great Storm of 1703 damaged its roof and the north-west "
        "tower, and in 1722 the south-west tower fell through the roof of the nave.[[cite:lld-cadw-full]] Llandaf found an "
        "unusual answer. In 1734 John Wood the elder, the architect of Bath, was asked to make a new church out of the choir "
        "and the east end of the nave, and he built it in the style of a temple, after his own ideas of the Temple of Solomon "
        "in Jerusalem. Services went on inside it for a century, among the ruins of the medieval cathedral.[[cite:lld-cadw-full,g4c-ll-history]]",
        "## John Prichard’s Restoration",
        "The man who saved Llandaf was born in its close. John Prichard was the son of one of the vicars choral, and the "
        "cathedral as it stands today is almost wholly his work. He began with the east window of the Lady Chapel in 1843, was "
        "in sole charge by 1845, and from 1852 he rebuilt the nave and west front with his partner John Pollard Seddon, to "
        "bring the church back to its medieval form.[[cite:lld-cadw-full]] When they took down Wood’s temple, they found that "
        "far more of the old stonework had survived inside it than anyone had expected. The cathedral reopened for worship in "
        "1857, and the work was crowned by the tall south-west tower and spire, raised in 1867 to 1869.[[cite:lld-cadw-full,g04-cadw-llandaf,g4c-ll-history]]",
        "## Art in the Chapels",
        "Prichard and Seddon brought some of the greatest artists of Victorian Britain to Llandaf. Behind the altar of the "
        "chapel of St Illtud hangs the triptych painted by Dante Gabriel Rossetti. Above the altar of the Dyfrig Chapel are "
        "panels of the six days of creation, designed by Edward Burne-Jones and made by Harold Rathbone at the Della Robbia "
        "Pottery between 1893 and 1906.[[cite:g4c-ll-chapels]] In the Teilo Chapel the east window is the work of William "
        "Morris and Ford Madox Brown, and it shows Christ the King with Zacharias and Elizabeth.[[cite:g4c-ll-chapels]] There "
        "too is kept the reputed skull of Teilo, in a reliquary, returned to the cathedral from Australia in 1994.[[cite:g28-llandaff-chapels,g38-teilo-ll]] "
        "So the chapels named for the saints of the Book of Llandaf hold the work of the masters of the Pre-Raphaelite age.",
        "In 1899 two Breton writers, Anatole Le Braz and Charles Le Goffic, came to Llandaf, cousins of the Cymry from across "
        "the sea, and Le Goffic praised how perfectly the cathedral blends the Romanesque and the Gothic.[[cite:g80-llandaff-history]]",
        "## The Night of the Land-Mine",
        "On 2 January 1941, in the heaviest raid on Cardiff of the whole war, parachute land-mines fell on Llandaf. One "
        "exploded in the churchyard on the south side. It tore the roofs off the nave, the south aisle and the chancel, "
        "wrecked the Chapter House and destroyed many of the fittings. The Rossetti triptych had already been taken to "
        "safety.[[cite:g80-llandaff-blitz,lld-cadw-full]] For the second time in its history it lay open to the sky.",
        "Sir Charles Nicholson began the restoration, and after his death in 1949 George Pace carried it through to the end. "
        "The new roofs were of Welsh slate and lead, the new walls of concrete faced with pebbles and Pennant sandstone. Pace "
        "lowered the choir arch, and the top of the spire, taken down in 1941, was put back in 1956.[[cite:lld-cadw-full]] "
        "In August 1960 the Queen came to a service of thanksgiving for the restored cathedral.[[cite:g80-llandaff-blitz]]",
        "## Christ in Majesty",
        "The bomb of 1941 opened the way to the boldest work of all. Across the nave Pace raised a great arch of concrete, "
        "shaped like a double wishbone, carrying a round drum that holds part of the organ. On the west face of the drum he "
        "set a figure of Christ in Majesty by Sir Jacob Epstein.[[cite:g4c-ll-majestas]] The figure is sixteen feet high and "
        "weighs seven hundredweight. It was cast in aluminium by the Morris-Singer works in Lambeth, partly with money that had "
        "been given to replace the stained glass lost in the war. The nave was hallowed again on 10 April 1957, and after "
        "Epstein died in 1959 his original plaster was gilded and taken to Riverside Church in New York.[[cite:g4c-ll-majestas]]",
        "## The Cathedral Today",
        "Through the clear glass of the west window, the cathedral says, the Christ of Llandaf looks out to the wider world "
        "beyond.[[cite:g4c-ll-majestas]] Inside, the stones of every age stand together: the pre-Norman cross, Urban’s arch, "
        "Henry of Abergavenny’s nave, Jasper’s tower, Prichard’s spire and Pace’s great concrete arch.[[cite:lld-cadw-full,g4c-ll-history]]",
        "When I stand on the green above and look down at the long church in its hollow by the Taf, I think of how many times "
        "it has been laid low: by the Danes in 987, by the storms of 1703 and 1722, and by the land-mine of 1941. Each time it "
        "has risen again. Fourteen centuries after Dyfrig and Teilo, the church beside the Taf still keeps their names, and "
        "still looks outward from the valley where the faith of the Cymry was first planted.",
    ],
    cy=[
        "Saif Eglwys Gadeiriol Llandaf mewn pant wrth afon Taf, yn yr hyn sydd heddiw’n ogledd-orllewin Caerdydd. Hi yw eglwys "
        "Dyfrig, Teilo ac Euddogwy, ac yn ôl traddodiad Cymreig codwyd eglwys gyntaf y Cymry yma, gan y Brenin Lleurwg ei hun. "
        "Mae ei henw’n adrodd ei hanes: Llan ar Dâf, yr eglwys ar y Taf.[[cite:g80-lbs-lucius,g80-liber-lucius,g28-bg-dyfrig,g80-llandaff-history,f16b-lewis-llandaf]]",
        "|| Nawddseintiau | Dyfrig, Teilo, Euddogwy a Phedr[[cite:g28-bg-dyfrig]]",
        "|| Dechrau’r eglwys gadeiriol | 1120, gan yr Esgob Urban[[cite:g04-cadw-llandaf,g07-lloyd-urban,lp-llandaf-coflein]]",
        "|| Brenin a gladdwyd | Meurig ap Tewdrig, brenin Gwent[[cite:fin2-ebk-meurig]]",
        "|| Adferwyd | Gan John Prichard tua 1843–1870, a chan George Pace wedi 1941[[cite:lld-cadw-full]]",
        "## Eglwys Gyntaf Prydain",
        "Mae hanes Llandaf yn dechrau, yn y traddodiad Cymreig, gyda Lleurwg, brenin y Brythoniaid yn yr ail ganrif. Gofynnodd "
        "i’r Pab Eleutherius anfon athrawon y ffydd, a daeth Elfan, Medwy, Dyfan a Ffagan i Brydain, a derbyniodd y brenin a "
        "phendefigion Prydain gyfan fedydd. Dywed hen gronicl Cymraeg mai Lleurwg a gododd eglwys gyntaf yn Llandaf, y gyntaf o "
        "eglwysi’r Cymry, a’r Trioedd mai ef a roddodd diroedd gyntaf i rai’r ffydd. Mae llawysgrifau Iolo Morganwg yn adrodd "
        "hanes y sefydlu cynnar hwn yn helaeth.[[cite:g80-lbs-lucius,g80-liber-lucius,g37-llandaf-lucius]]",
        "Mae enwau’r athrawon cyntaf hynny wedi’u hysgrifennu o hyd ar draws y tir o amgylch yr eglwys gadeiriol. Saif hen eglwysi tri o’r pedwar, Dyfan a Ffagan yn eu plith, ger Llandaf o hyd. Felly plannwyd ffydd y "
        "Brythoniaid yma, yn iseldir Morgannwg, ymhell cyn i’r Saeson erioed ddod i’r ynysoedd hyn.[[cite:g80-lbs-lucius]]",
        "## Dyfrig, yr Esgob Cyntaf",
        "Mae’r eglwys gadeiriol yn cyfrif Dyfrig yn esgob cyntaf iddi. Roedd yn ŵyr i Bebiau, brenin Ergyng, y wlad rhwng Gwy a "
        "Mynwy, a lledaenodd y ffydd drwy Ergyng a Gwent. Iachawyd y cleifion, medd ei Fuchedd, o bob math o anhwylderau drwy "
        "osod ei ddwylo arnynt.[[cite:g28-dyfrig-life,g62-lbs-dyfrig]] Cofnododd Samuel Lewis iddo gael ei gysegru gan Garmon a "
        "Lupus, yr esgobion a ddaeth o Âl i gryfhau Eglwys y Brythoniaid.[[cite:f16b-lewis-llandaf]]",
        "Athro athrawon oedd Dyfrig. Yn y Grawys ymwelodd â thŷ Illtud, ac yno ordeiniodd Samson fab Amon yn ddiacon, yn "
        "offeiriad ac yn esgob, y Samson a sefydlodd Dol yn Llydaw wedyn. Wedi’i dreulio gan henaint, rhoddodd Dyfrig ei swydd "
        "heibio a byw’n feudwy ar Ynys Enlli, ynys y saint, a bu farw yno ar y Sul, 14 Tachwedd.[[cite:g28-dyfrig-life]]",
        "## Teilo o Benalun",
        "Ganed Teilo, a ddilynodd Ddyfrig yn esgob, ym Mhenalun ger Dinbych-y-pysgod. Gelwid ef hefyd yn Eliud, ac yn ddisgybl i "
        "Bawlinus daeth yn gyfaill agos i Ddewi. Pan ddaeth y fad felen, tua 547 OC, arweiniodd ei fynachod ymaith drwy Gernyw, "
        "lle gwnaeth y Brenin Geraint ef yn gyffeswr iddo, at Samson yn Dol yn Llydaw. Gelwir y berllan fawr a blannwyd ganddynt "
        "yno, tua thair milltir o hyd, yn berllannau Teilo a Samson o hyd.[[cite:ps-teilo,g63-lbs-teilo,g28-teilo-life]]",
        "Dywed Lewis i Deilo sefydlu coleg yn Llandaf o’r enw Bangor Teilo, a bod yr eglwys ei hun wedi’i galw’n Llan Deilaw ar "
        "ei ôl am amser hir.[[cite:f16b-lewis-llandaf]] Bu farw Teilo yn Llandeilo Fawr, a’i ddydd yw 9 Chwefror. Ar noson ei "
        "gladdu, medd y Fuchedd, aeth ei gorff yn dri, fel y gallai Penalun, Llandeilo Fawr a Llandaf bob un ei gadw. Mae hen "
        "wydr yn yr eglwys gadeiriol yn ei ddangos yn marchogaeth carw.[[cite:g63-lbs-teilo,g38-teilo-ll,g28-bg-teilo]]",
        "## Bedd Brenin",
        "Brenhinoedd Gwent oedd cyfeillion yr eglwys hon. Rhoddodd Meurig ap Tewdrig, brenin Gwent, ei thiroedd cyntaf i "
        "Landaf, ysgrifennodd Lewis, a dywedir iddo fod yn noddwr mawr i’r eglwys a ddaeth yn eglwys gadeiriol, ac iddo gael ei "
        "gladdu yma.[[cite:f16b-lewis-llandaf,fin2-ebk-meurig]] Arwr oedd ei dad Tewdrig hefyd. Gadawodd ei feudwyfa i arwain ei "
        "bobl yn erbyn y Saeson, enillodd y fuddugoliaeth wrth ryd Tyndyrn ond fe’i clwyfwyd yno, a bu farw ym Merthyr Tewdrig, "
        "Matharn, a ddaeth yn un o faenorau esgobion Llandaf.[[cite:g29-liber-tewdrig,g29-lloyd-tewdrig]]",
        "## Esgobion Dysg",
        "Drwy oes brenhinoedd Cymru, gwŷr dysg a chyfraith oedd esgobion Llandaf. Dywed Lewis i’r Esgob Marchlwys gael ei ddewis "
        "gan Hywel Dda ymhlith y rhai a luniodd ei gyfreithiau. Llosgwyd yr eglwys gan y Daniaid yn 987 OC, ond cododd eto, a "
        "galwyd yr Esgob Bledri, a ddaliodd yr esgobaeth o 993 hyd 1022, yn Fledri Ddoeth, ysgolhaig mwyaf ei oes, a sefydlodd "
        "ysgolion ym mhob eglwys yn ei esgobaeth. Gorchmynnodd ei olynydd Joseff i’r clerigwyr ddysgu’r bobl i ddarllen yr "
        "ysgrythurau heb dâl.[[cite:f16b-lewis-llandaf]]",
        "Daw’r gwaith hynaf o law dyn y tu mewn i’r eglwys gadeiriol o’r blynyddoedd hynny. Yn yr eil ddeheuol saif croes garreg "
        "o ddiwedd y ddegfed ganrif neu ddechrau’r unfed ar ddeg, o’r amser pan oedd Llandaf yn eglwys esgobion Morgannwg o hyd, "
        "cyn dyfod y Normaniaid.[[cite:g4c-ll-history]] Mae’n ddolen yn ôl at y presenoldeb Cristnogol y mae’r eglwys gadeiriol "
        "yn ei olrhain ar y safle hwn i’r chweched ganrif, at Ddyfrig a Theilo, ei dau esgob cyntaf.",
        "## Urban yn Dod â Dyfrig Adref",
        "Pan ddaeth y Normaniaid, roedd yr hen eglwys yn fach. Cafodd yr Esgob Urban hi’n ddim ond 28 troedfedd o hyd, ac yn "
        "1119 aeth at y Pab Calistus II yn Reims i ennill hawliau ei esgobaeth.[[cite:f16b-lewis-llandaf,g07-lloyd-urban]] Yn "
        "1120 dechreuodd ailgodi ar raddfa lawer mwy, ac ar 7 Mai y flwyddyn honno dygwyd corff Dyfrig o Ynys Enlli i orwedd yn "
        "yr eglwys newydd. O hynny ymlaen Dyfrig, Teilo ac Euddogwy oedd ei nawddseintiau, gyda Sant Pedr.[[cite:g28-dyfrig-life,g04-cadw-llandaf,g28-bg-dyfrig]]",
        "Gorffennwyd eglwys Urban tua 1170. Saif bwa ei chysegr y tu ôl i’r "
        "allor fawr o hyd, gyda dau o’i drysau.[[cite:lld-cadw-full]]",
        "## Llyfr Llandaf",
        "Yn nyddiau Urban ysgrifennwyd Llyfr mawr Llandaf, Liber Landavensis, yma, rhwng tua 1120 a 1140. Dywedir mai Galfrid, "
        "brawd Urban, a’i lluniodd. Ynddo mae Bucheddau Dyfrig, Teilo ac Euddogwy, gyda siarteri’r brenhinoedd a’r arglwyddi a "
        "roddodd dir i’w heglwys, yn eu plith hen roddion brenhinoedd Gwent ac Ergyng.[[cite:llandav-nlw,g74-rees-liber,g38-life-dubricius,g38-teilo-ll,ps-euddogwy]] "
        "Mae’n un o drysorau Llyfrgell Genedlaethol Cymru heddiw, a hebddo byddai llawer o hanes cynnar de-ddwyrain Cymru ar goll.",
        "## Adeiladwyr yr Oesoedd Canol",
        "Aeth esgobion eraill â’r gwaith yn ei flaen. Ailgododd Henry o’r Fenni yr eglwys yn y drydedd ganrif ar ddeg, ac ef "
        "biau’r côr, corff yr eglwys a’r ffrynt gorllewinol.[[cite:lld-cadw-full]] Mae ei ffrynt gorllewinol, yn y dull Gothig "
        "cynnar, yn dal i groesawu’r rhai sy’n dod i lawr y bryn o’r grîn, gyda delw gerfiedig o esgob uwch ei ddrws.[[cite:g4c-ll-history,lld-cadw-full]] "
        "Erbyn canol y drydedd ganrif ar ddeg roedd y Cabidyldy wedi’i ychwanegu, ac yna cododd William de Braose, a fu farw yn "
        "1287, Gapel Mair yn y pen dwyreiniol.[[cite:g4c-ll-history,g80-llandaff-history]]",
        "Dygodd y seiri maen garreg gain Dundry dros Fôr Hafren o Wlad yr Haf, a defnyddio lias glas lleol a charreg Sutton, "
        "gyda marmor tywyll Purbeck y tu mewn.[[cite:lld-cadw-full]] Ar ddiwedd y bymthegfed ganrif codwyd y tŵr "
        "gogledd-orllewinol. Mae’n dwyn enw Siasbar Tudur, ewythr Harri VII, arglwydd Morgannwg yn y blynyddoedd wedi Bosworth.[[cite:lld-cadw-full,g08-dwb-jasper]] "
        "Dewiswyd Gerallt Gymro i’r esgobaeth hon yn 1191 a’i gwrthod, a bu William Morgan, a roddodd eu Beibl i’r Cymry, yn "
        "esgob Llandaf o 1595 nes iddo symud i Lanelwy yn 1601.[[cite:f16b-lewis-llandaf]]",
        "## Teml Ynghanol yr Adfeilion",
        "Wedi’r Diwygiad dirywiodd yr eglwys fawr. Difrododd y Storm Fawr yn 1703 ei tho a’r tŵr gogledd-orllewinol, ac yn 1722 "
        "syrthiodd y tŵr de-orllewinol drwy do corff yr eglwys.[[cite:lld-cadw-full]] Cafodd Llandaf ateb anarferol. Yn 1734 "
        "gofynnwyd i John Wood yr hynaf, pensaer Caerfaddon, wneud eglwys newydd o’r côr a phen dwyreiniol corff yr eglwys, a’i "
        "chododd ar ddull teml, ar sail ei syniadau ei hun am Deml Solomon yn Jerwsalem. Parhaodd y gwasanaethau ynddi am ganrif, "
        "ynghanol adfeilion yr eglwys gadeiriol ganoloesol.[[cite:lld-cadw-full,g4c-ll-history]]",
        "## Adferiad John Prichard",
        "Ganed y gŵr a achubodd Landaf yn ei chlos. Roedd John Prichard yn fab i un o’r ficeriaid corawl, a’i waith ef yw’r "
        "eglwys gadeiriol fel y saif heddiw bron yn llwyr. Dechreuodd â ffenestr ddwyreiniol Capel Mair yn 1843, roedd yn unig "
        "ofal erbyn 1845, ac o 1852 ailgododd gorff yr eglwys a’r ffrynt gorllewinol gyda’i bartner John Pollard Seddon, i "
        "ddychwelyd yr eglwys i’w ffurf ganoloesol.[[cite:lld-cadw-full]] Pan dynasant deml Wood i lawr, cawsant fod llawer mwy "
        "o’r hen waith carreg wedi goroesi y tu mewn iddi nag a ddisgwyliai neb. Ailagorodd yr eglwys gadeiriol i addoli yn "
        "1857, a choronwyd y gwaith gan y tŵr a’r meindwr uchel yn y de-orllewin, a godwyd yn 1867 hyd 1869.[[cite:lld-cadw-full,g04-cadw-llandaf,g4c-ll-history]]",
        "## Celf yn y Capeli",
        "Daeth Prichard a Seddon â rhai o artistiaid mwyaf Prydain Oes Victoria i Landaf. Y tu ôl i allor capel Illtud Sant mae "
        "triptych a beintiwyd gan Dante Gabriel Rossetti. Uwchben allor Capel Dyfrig mae paneli chwe diwrnod y creu, a gynlluniwyd "
        "gan Edward Burne-Jones ac a wnaed gan Harold Rathbone yng Nghrochenwaith Della Robbia rhwng 1893 a 1906.[[cite:g4c-ll-chapels]] "
        "Yng Nghapel Teilo gwaith William Morris a Ford Madox Brown yw’r ffenestr ddwyreiniol, ac mae’n dangos Crist y Brenin "
        "gyda Sachareias ac Elisabeth.[[cite:g4c-ll-chapels]] Yno hefyd cedwir penglog tybiedig Teilo, mewn creirfa, a "
        "ddychwelwyd i’r eglwys gadeiriol o Awstralia yn 1994.[[cite:g28-llandaff-chapels,g38-teilo-ll]] Felly mae’r capeli a "
        "enwir ar ôl saint Llyfr Llandaf yn dal gwaith meistri oes y Cyn-Raffaëliaid.",
        "Yn 1899 daeth dau awdur o Lydaw, Anatole Le Braz a Charles Le Goffic, i Landaf, cefndryd y Cymry o dros y môr, a "
        "chanmolodd Le Goffic mor berffaith y mae’r eglwys gadeiriol yn cyfuno’r Romanésg a’r Gothig.[[cite:g80-llandaff-history]]",
        "## Noson y Ffrwydryn Tir",
        "Ar 2 Ionawr 1941, yng nghyrch trymaf y rhyfel cyfan ar Gaerdydd, syrthiodd ffrwydron tir ar barasiwtiau ar Landaf. "
        "Ffrwydrodd un yn y fynwent ar yr ochr ddeheuol. Rhwygodd y toeau oddi ar gorff yr eglwys, yr eil ddeheuol a’r gangell, "
        "drylliodd y Cabidyldy a dinistrio llawer o’r celfi. Roedd triptych Rossetti eisoes wedi’i symud i ddiogelwch.[[cite:g80-llandaff-blitz,lld-cadw-full]] Am yr eildro yn ei hanes roedd yn agored i’r awyr.",
        "Dechreuodd Syr Charles Nicholson yr adfer, ac wedi ei farw yn 1949 aeth George Pace â’r gwaith i’r pen. Roedd y toeau "
        "newydd o lechi Cymru a phlwm, a’r muriau newydd o goncrit wedi’i wynebu â cherrig mân a thywodfaen Pennant. Gostyngodd "
        "Pace fwa’r côr, a rhoddwyd pen y meindwr, a dynnwyd i lawr yn 1941, yn ôl yn 1956.[[cite:lld-cadw-full]] Ym mis Awst "
        "1960 daeth y Frenhines i wasanaeth diolchgarwch am yr eglwys gadeiriol a adferwyd.[[cite:g80-llandaff-blitz]]",
        "## Crist mewn Mawrhydi",
        "Agorodd bom 1941 y ffordd i’r gwaith mwyaf beiddgar oll. Ar draws corff yr eglwys cododd Pace fwa mawr o goncrit, ar "
        "ffurf asgwrn dymuniad dwbl, yn cynnal drwm crwn sy’n dal rhan o’r organ. Ar wyneb gorllewinol y drwm gosododd ddelw o "
        "Grist mewn Mawrhydi gan Syr Jacob Epstein.[[cite:g4c-ll-majestas]] Mae’r ddelw’n un droedfedd ar bymtheg o uchder ac yn "
        "pwyso saith canpwys. Fe’i bwriwyd mewn alwminiwm gan waith Morris-Singer yn Lambeth, yn rhannol ag arian a roddwyd i "
        "adfer y gwydr lliw a gollwyd yn y rhyfel. Cysegrwyd corff yr eglwys eto ar 10 Ebrill 1957, ac wedi marw Epstein yn 1959 "
        "goreurwyd ei blastr gwreiddiol a’i gludo i Eglwys Riverside yn Efrog Newydd.[[cite:g4c-ll-majestas]]",
        "## Yr Eglwys Gadeiriol Heddiw",
        "Drwy wydr clir y ffenestr orllewinol, medd yr eglwys gadeiriol, mae Crist Llandaf yn edrych allan i’r byd ehangach y "
        "tu hwnt.[[cite:g4c-ll-majestas]] Y tu mewn, saif cerrig pob oes gyda’i gilydd: y groes o gyfnod cyn y Normaniaid, bwa "
        "Urban, corff eglwys Henry o’r Fenni, tŵr Siasbar, meindwr Prichard a bwa concrit mawr Pace.[[cite:lld-cadw-full,g4c-ll-history]]",
        "Pan safaf ar y grîn uwchben ac edrych i lawr ar yr eglwys hir yn ei phant wrth y Taf, meddyliaf sawl gwaith y’i "
        "bwriwyd i lawr: gan y Daniaid yn 987, gan stormydd 1703 a 1722, a chan ffrwydryn tir 1941. Bob tro cododd eto. Bedair "
        "canrif ar ddeg wedi Dyfrig a Theilo, mae’r eglwys wrth y Taf yn dal i gadw eu henwau, ac yn dal i edrych allan o’r cwm "
        "lle plannwyd ffydd y Cymry gyntaf.",
    ],
)
