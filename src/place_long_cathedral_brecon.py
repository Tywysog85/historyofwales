"""Eglwys Gadeiriol Aberhonddu, Brecon Cathedral: the ten-minute page, the next of the cathedrals (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"; 28 Nov "Do them all"). Same format as
src/place_long.py; the place id is "brecon-cathedral". The older LONG["brecon-cathedral"] was moved here word for word
from place_long_medieval_d.py (its CITES stay there), and new sections were added before "The Close".

New source, prefix brc-: Cadw's full listed-building report 6998 (read 30 Nov 2026), for the building, the Golden Rood
screen, the font, the guild chapels, the monuments and the restorations. House rules (EDITORIAL.md) kept."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["brc-cadw-full"] = src(
    "Cadw listed building 6998", "Adeilad rhestredig Cadw 6998",
    "Cathedral Church of St John the Evangelist, Brecon (listed building 6998), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "In 1093 Bernard de Neufmarché, founder of Brecon castle, gave the church of St John the Evangelist outside the walls to "
    "Roger, a monk of Battle Abbey, and it became a priory of Battle; the church was rebuilt from about 1230, and only a few "
    "pieces of masonry and the font remain from the eleventh-century church; the nave was also the parish church, until the "
    "diocese of Swansea and Brecon was formed in 1923; the church has many links with Herefordshire churches (an account of "
    "1312 names a mason from Kilpeck), and the earls of Hereford were lords of Brecon until 1373; the east end is of about "
    "1230, the nave late thirteenth century, the aisles early fourteenth, the Havard Chapel fourteenth; the three- or "
    "four-storey Golden Rood screen of the fifteenth century was taken down at the Reformation; the upper stage of the tower "
    "is sixteenth century; Lord Camden paid for repairs in 1836; Sir G. G. Scott restored the church in 1860 and 1872; W. D. "
    "Caröe strengthened the tower about 1914, rebuilt the south-east chapels in 1929 and designed the reredos, and Alban "
    "Caröe altered the Havard Chapel in 1959; inside are wall paintings of an eagle and an ermine-lined mantle on the "
    "crossing piers, the former guild chapel of the Corvizors now dedicated to St Keyne, with a screen by Robert Thompson "
    "bearing his mouse, a mid fourteenth-century tomb recess, a sixteenth-century wooden effigy from the Games tomb, the "
    "alabaster effigies of Sir David Williams of Gwernyfed and his wife, monuments by Flaxman and Thomas Paty, the bronze "
    "effigy of Bishop Edward Bevan (died 1934) by W. Goscombe John, a Romanesque font of about 1130–50 of the Hereford "
    "school with a Latin inscription and carved beasts, and a pulpit made with parts of the fifteenth-century screen.",
    "Yn 1093 rhoddodd Bernard de Neufmarché, sylfaenydd castell Aberhonddu, eglwys Sant Ioan yr Efengylydd y tu allan i’r "
    "muriau i Roger, mynach o Abaty Battle, a daeth yn briordy i Battle; ailgodwyd yr eglwys o tua 1230, a dim ond ychydig o "
    "ddarnau o waith maen a’r bedyddfaen sy’n aros o eglwys yr unfed ganrif ar ddeg; roedd corff yr eglwys hefyd yn eglwys "
    "blwyf, hyd ffurfio esgobaeth Abertawe ac Aberhonddu yn 1923; mae gan yr eglwys lawer o gysylltiadau ag eglwysi Swydd "
    "Henffordd (mae cyfrif o 1312 yn enwi saer maen o Kilpeck), a bu ieirll Henffordd yn arglwyddi Aberhonddu hyd 1373; mae’r "
    "pen dwyreiniol o tua 1230, corff yr eglwys o ddiwedd y drydedd ganrif ar ddeg, yr eiliau o ddechrau’r bedwaredd, Capel "
    "Havard o’r bedwaredd; tynnwyd sgrin y Grog Aur, o’r bymthegfed ganrif ac yn dri neu bedwar llawr, i lawr adeg y "
    "Diwygiad; mae llawr uchaf y tŵr o’r unfed ganrif ar bymtheg; talodd yr Arglwydd Camden am atgyweirio yn 1836; adferodd "
    "Syr G. G. Scott yr eglwys yn 1860 a 1872; cryfhaodd W. D. Caröe y tŵr tua 1914, ailgododd y capeli de-ddwyreiniol yn "
    "1929 a chynllunio’r reredos, a newidiodd Alban Caröe Gapel Havard yn 1959; y tu mewn mae murluniau o eryr a mantell "
    "wedi’i leinio ag ermin ar bileri’r groesfa, hen gapel urdd y Corvizors a gysegrwyd bellach i Sant Keyne, gyda sgrin gan "
    "Robert Thompson yn dwyn ei lygoden, cilfach fedd o ganol y bedwaredd ganrif ar ddeg, delw bren o’r unfed ganrif ar "
    "bymtheg o feddrod Games, delwau alabastr Syr David Williams o Wernyfed a’i wraig, cofebau gan Flaxman a Thomas Paty, "
    "delw efydd yr Esgob Edward Bevan (bu farw 1934) gan W. Goscombe John, bedyddfaen Romanésg o tua 1130–50 o ysgol "
    "Henffordd gydag arysgrif Ladin a bwystfilod cerfiedig, a phulpud wedi’i wneud o rannau o sgrin y bymthegfed ganrif.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6998")

# ---------------------------------------------------------------- Brecon Cathedral
LONG["brecon-cathedral"] = dict(
    en=[
        "Eglwys Gadeiriol Aberhonddu, Brecon Cathedral, stands in Brecon, the town where the Honddu meets the Usk. It began as the church of a Benedictine priory, and with the buildings around it, Coflein counts it one of the most complete groups of church buildings in Wales.[[cite:d1s-coflein-brecon,d1s-brecon-official]]",
        "|| Founded | 1093, as the Priory of St John the Evangelist[[cite:d1s-brecon-official,g02-cadw-breconcathedral]]",
        "|| Mother house | Battle Abbey[[cite:g02-cadw-breconcathedral,g11-powys-stjohns]]",
        "|| Church rebuilt | from about 1230[[cite:g02-cadw-breconcathedral]]",
        "|| Parish church | from 1537[[cite:d1s-brecon-official]]",
        "|| Cathedral | from 1923, of the Diocese of Swansea and Brecon[[cite:d1s-brecon-official,g35-sb-diocese]]",
        "|| National record | Coflein NPRN 96574[[cite:d1s-coflein-brecon]]",
        "## The kingdom of Brychan",
        "Long before there was a cathedral, this was the kingdom of Brycheiniog. Welsh tradition holds that it was founded by Brychan, who was Irish on his father’s side, and the later kings traced their line to him through his son Rhain.[[cite:s3-lloyd1-brycheiniog,b3b-lloyd-south]] Talgarth was the chief royal seat, where Brychan was said to have held court.[[cite:s3-lloyd1-brycheiniog]]",
        "-> person-brychan.html | Brychan Brycheiniog",
        "The land was full of the churches of his family and of the saints. Cynog was buried at Merthyr Cynog, Cynidr held Glasbury, Llangors kept the memory of Paulinus, and Dewi had churches at Garth Brengi, Trallwng, Llanfaes and Llywel.[[cite:s3-lloyd1-brycheiniog]] The kings of Brycheiniog also had a royal island on Llyn Syfaddan, built in the 890s.[[cite:d1s-mw-palace]]",
        "-> place-llangorse-crannog.html | Llangorse crannog, the royal island",
        "## The year 1093",
        "Bernard de Neufmarché, a Norman lord on the border, married Nest, a granddaughter of Gruffudd ap Llywelyn, king of all Wales. From there he pushed in between the Black Mountains and the Wye and probably took Talgarth, the Welsh capital of the district.[[cite:bt5-lloyd-brecon]]",
        "In Easter week 1093 Rhys ap Tewdwr, king of Deheubarth, was killed by the Norman invaders of Brycheiniog, it seems not far from the new castle they were trying to build at Aberhonddu.[[cite:bt5-lloyd-brecon]] Brut y Tywysogion wrote, ‘and then fell the kingdom of the Britons’.[[cite:bt5-brut-1093]] J. E. Lloyd answered that the Welsh were now fully awake to the danger, and that their resistance was as wide and as resolute as the hour demanded.[[cite:bt5-lloyd-brecon]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, king of Deheubarth",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, king of all Wales",
        "## The priory of St John",
        "In the same year Bernard founded the castle of Brecon. He gave the church of St John the Evangelist, outside the walls, to Roger, a monk of Battle Abbey, and it became a priory of Battle.[[cite:g02-cadw-breconcathedral]] Roger began to rebuild the church from its foundations.[[cite:g11-powys-stjohns]] The cathedral’s own history says the Normans built the priory on the site of an earlier church.[[cite:d1s-brecon-official]]",
        "Bernard also gave the priory the old churches of the kingdom. The churches of Talgarth and Llangors were granted to Brecon priory in 1093–5. Talgarth was the burial place, in tradition, of Gwen, a daughter of Brychan.[[cite:g02-cadw-talgarthchurch]] So the new priory took into its keeping the holy places of the old royal house.",
        "The priory stayed a cell of Battle until the monasteries were closed, and its church also served the people of Brecon as their parish church.[[cite:g11-powys-stjohns]]",
        "## Gerald, archdeacon of Brecon",
        "In 1175, at only twenty-eight, Gerald of Wales became archdeacon of Brecon and he lived at Llanddew, where he praised the vales, rivers and pastures of Brycheiniog.[[cite:g04-gerald-intro,s3-lloyd1-brycheiniog]] In 1188 he came back with Archbishop Baldwin, preaching the Crusade at Llanddew.[[cite:g02-gerald-hay-brecon]]",
        "Gerald explained the name of the town himself. The castle and chief town of the province, he wrote, where the Hodni joins the Usk, is called Aberhodni, for every place where one river falls into another is called Aber in the British tongue.[[cite:g02-gerald-hay-brecon]] In his long fight for St Davids he wrote to the Pope, ‘Because I am a Welshman, am I to be debarred from all preferment in Wales?’[[cite:g04-gerald-intro]] Gerald was himself a great-grandson of Rhys ap Tewdwr, through his grandmother Nest, Rhys’s daughter.[[cite:g06-dwb-gerald]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## The church",
        "Some 12th-century work survives, but most of the church is later. The chancel, the crossing tower and the transepts are of the early 13th century, and the aisled nave of the later 13th and 14th centuries.[[cite:d1s-coflein-brecon]]",
        "In the chancel are a triple sedilia, the stone seats for the clergy, and a piscina for washing the holy vessels, and the side chapels open through richly carved arches. The Havard Chapel, to the north, has a fine doorway with ball-flower carving and pinnacles. There is also a 14th-century tomb of Walter and Christine Aubrey.[[cite:d1s-coflein-brecon]]",
        "## Painted roofs and the Golden Rood",
        "Inside, the church was once full of colour. Coflein records a painted chancel roof of the mid-15th century with gilt stars and an inscription, a screen with carved and painted emblems of the town’s trades, a 17th-century eagle and mantle, and an 18th-century nave roof painted in panels and later whitewashed.[[cite:d1s-coflein-brecon]]",
        "Above all there was the Golden Rood, a great figure of Christ on the cross. From at least 1408 the church was called the church of the Holy Rood after it, and it drew pilgrims until it was destroyed when the monasteries were closed.[[cite:g11-powys-stjohns,d1s-coflein-brecon]]",
        "## Sir John Price and the priory",
        "When the priory was closed, the church became Brecon’s parish church in 1537.[[cite:d1s-brecon-official]] In the same year Sir John Price of Brecon leased the priory, and the prior’s house was long known by his name.[[cite:t10e5-gwerddon-prys]]",
        "Price was a scholar of the new learning. He gave Wales its first printed book in Welsh, Yny lhyvyr hwnn, of 1546, and he lived at the priory, enjoying its library.[[cite:t10e5-powys-price]] Of all the men sent to close the monasteries, he alone cared for their manuscripts. He saved the Black Book of Carmarthen, and a copy of Bede’s history from Brecon Priory itself survives today. He also wrote a defence of the history of the Britons, standing up for Arthur as a truly renowned king.[[cite:t10e5-gwerddon-prys]] He also wrote notes in the great book of the Lives of the Welsh saints, Cotton Vespasian A. xiv.[[cite:saints-vesp]]",
        "-> person-john-price.html | Sir John Price of Brecon",
        "Another son of Brecon, Hugh Price, founded Jesus College, Oxford, in 1571, the first Oxford college founded after the Reformation. When he died in 1574 he was buried in Brecon priory.[[cite:g02-dwb-hughprice]] A later child of the town, Frances Hoggan, the first British woman to gain a medical degree in Europe, in 1870, was the daughter of a curate at what is now the cathedral.[[cite:g33-bbc-hoggan]]",
        "## From parish church to cathedral",
        "On 31 March 1920 the Church in Wales became independent of the Church of England. Two new dioceses were made from the old ones, Monmouth in 1921 and Swansea and Brecon in 1923, carved from St Davids, with Brecon Priory as its cathedral.[[cite:g35-sb-diocese]] Today the diocese stretches from Beguildy in the north to Gower in the south, taking in Swansea and most of the Brecon Beacons.[[cite:d1s-brecon-official]] The bishops of the Church in Wales meet here too: the choice of June Osborne as Bishop of Llandaff went to their Sacred Synod in Brecon Cathedral to be confirmed.[[cite:g14-bbc-osborne2017]]",
        '## The Stone of the Herefordshire Masters',
        'The church we see is built of brown and pink sandstone, cross-shaped, with a battlemented tower over the crossing. Its east end dates from about 1230, the nave from the late thirteenth century, and the aisles from the early fourteenth.[[cite:brc-cadw-full]] Cadw notes how closely its carving follows the churches of Herefordshire. An account of 1312 names a mason from Kilpeck, and the earls of Hereford were lords of Brecon until 1373, so the same masters worked on both sides of the border.[[cite:brc-cadw-full]]',
        'Of the first church of Roger and the monks of Battle, only a few pieces of walling survive, and the font.[[cite:brc-cadw-full]] That font is one of the treasures of the cathedral. It was carved about 1130 to 1150 by sculptors of the Hereford school, and its great bowl has a Latin inscription round the rim and reliefs of strange birds and beasts.[[cite:brc-cadw-full]] Children of Brecon have been christened in it for nearly nine hundred years.',
        '## The Golden Rood Screen',
        'In the fifteenth century the roofs of the east end were rebuilt at a lower pitch, and across the church, just west of the crossing, rose the great screen that carried the Golden Rood. It stood three or four storeys high.[[cite:brc-cadw-full]] The stairs that led up to it and the doorways to its upper floors can still be seen on either side, and on the piers of the western crossing arch the old wall paintings of an eagle and an ermine-lined mantle survive.[[cite:brc-cadw-full]] When the screen was taken down at the Reformation, parts of it were saved, and the eight-sided wooden pulpit is made from pieces of it.[[cite:brc-cadw-full]]',
        '## The Chapels of the Guilds and Families',
        'Brecon was a town of craftsmen, and its guilds kept chapels of their own in the church. At the east end of the north aisle is the old chapel of the Corvizors, the shoemakers’ guild, now dedicated to St Keyne.[[cite:brc-cadw-full]] It is closed in by wooden screens. The one to the south is a late medieval screen moved here; the one to the west is a copy by Robert Thompson, whose carved mouse sits on one of its uprights. Inside is a fine fourteenth-century tomb recess with ball-flower carving and an effigy.[[cite:brc-cadw-full]]',
        'The Havard Chapel, along three bays of the north side of the chancel, is of the fourteenth century, and to the south the St Lawrence’s Chapel was rebuilt early in the twentieth century with an east window of the thirteenth.[[cite:brc-cadw-full]] The upper stage of the tower is of the sixteenth century, and the nave roof, restored in the nineteenth, is still at heart a roof of the sixteenth or seventeenth.[[cite:brc-cadw-full]]',
        '## The Monuments of Brycheiniog',
        'The families of Brycheiniog lie all around the church. Near the chapel of St Keyne is a rare wooden effigy of a woman, of the mid-sixteenth century, from the tomb of the Games family.[[cite:brc-cadw-full]] In the north aisle Sir David Williams of Gwernyfed lies with his wife in alabaster, on a stone monument of the early seventeenth century. In the south transept are monuments by John Flaxman to William Morgan James and the Reverend Thomas James, and others by Thomas Paty.[[cite:brc-cadw-full]]',
        'In the south transept too lies the bronze effigy of Edward Bevan, the first bishop of Swansea and Brecon, who died in 1934. It is the work of Sir William Goscombe John, the Welsh sculptor.[[cite:brc-cadw-full,g35-sb-diocese]] So the church that began with a Norman lord ends its long line of memorials with the work of a son of Wales.',
        '## Scott and the Caröes',
        'In the late eighteenth and early nineteenth centuries the church was mended many times, and in 1836 Lord Camden paid to repair and re-roof the chancel.[[cite:brc-cadw-full]] Then Sir George Gilbert Scott came, in two campaigns of 1860 and 1872. In the first he vaulted the chancel in stone and gave back the steep roofs, though the fifteenth-century roof beams stayed in place. In the second he rebuilt the south aisle and the porch and put in a new west window.[[cite:brc-cadw-full]]',
        'About 1914 the tower began to give trouble, and W. D. Caröe strengthened it. In 1929 he went on to rebuild the chapels at the south-east and designed the reredos behind the high altar, and in 1959 his son Alban Caröe altered the Havard Chapel.[[cite:brc-cadw-full]] The five tall lancets of the east end, with their clusters of slim shafts, look down over Scott’s vault and Caröe’s altar today.[[cite:brc-cadw-full]]',
        '## Visiting Brecon Cathedral',
        'Come up to the cathedral from the town, into its wide walled precinct north of the old streets.[[cite:brc-cadw-full]] Go in by the north porch, with its three empty statue niches, and stand by the Norman font. Then walk up the nave between the eight-sided pillars to the crossing, where the Golden Rood once stood, and look for the eagle painted on the pier. Beyond is the chancel with its triple stone seats for the clergy, and to the north the Havard Chapel with its carved doorway.[[cite:brc-cadw-full,d1s-coflein-brecon]] Do not leave without finding Robert Thompson’s little mouse on the screen of St Keyne’s chapel. Then step outside and walk round the close, where medieval walls of the priory still stand inside the houses of the canons and the dean.[[cite:brc-cadw-full]]',
        "## The Close",
        "The cathedral stands in a walled close, which its own history calls unique in Wales. The old monastic buildings around it now hold the offices of the diocese, homes for the clergy and the Pilgrims Café in the old Tithe Barn, a group the cathedral calls the finest of its kind in Wales.[[cite:d1s-brecon-official]]",
        "-> town-brecon.html | Brecon, Aberhonddu",
        "-> place-ygaer.html | Y Gaer, the Roman fort west of Brecon",
    ],
    cy=[
        "Saif Eglwys Gadeiriol Aberhonddu yn Aberhonddu, y dref lle mae’r Honddu’n cwrdd â’r Wysg. Dechreuodd yn eglwys priordy Benedictaidd, a chyda’r adeiladau o’i chwmpas mae Coflein yn ei chyfrif yn un o’r grwpiau mwyaf cyflawn o adeiladau eglwysig yng Nghymru.[[cite:d1s-coflein-brecon,d1s-brecon-official]]",
        "|| Sefydlu | 1093, yn Briordy Sant Ioan yr Efengylydd[[cite:d1s-brecon-official,g02-cadw-breconcathedral]]",
        "|| Mam-dŷ | Abaty Battle[[cite:g02-cadw-breconcathedral,g11-powys-stjohns]]",
        "|| Ailgodi’r eglwys | o tua 1230[[cite:g02-cadw-breconcathedral]]",
        "|| Eglwys plwyf | o 1537[[cite:d1s-brecon-official]]",
        "|| Eglwys gadeiriol | o 1923, i Esgobaeth Abertawe ac Aberhonddu[[cite:d1s-brecon-official,g35-sb-diocese]]",
        "|| Cofnod cenedlaethol | Coflein NPRN 96574[[cite:d1s-coflein-brecon]]",
        "## Teyrnas Brychan",
        "Ymhell cyn bod eglwys gadeiriol, dyma deyrnas Brycheiniog. Yn ôl traddodiad Cymru fe’i sefydlwyd gan Frychan, a oedd yn Wyddel o ochr ei dad, ac olrheiniai’r brenhinoedd diweddarach eu llinach iddo drwy ei fab Rhain.[[cite:s3-lloyd1-brycheiniog,b3b-lloyd-south]] Talgarth oedd prif sedd y brenin, lle dywedid i Frychan gynnal ei lys.[[cite:s3-lloyd1-brycheiniog]]",
        "-> person-brychan.html | Brychan Brycheiniog",
        "Roedd y wlad yn llawn o eglwysi ei deulu ac o’r saint. Claddwyd Cynog ym Merthyr Cynog, roedd y Clas-ar-Wy gan Gynidr, cadwai Llan-gors gof Peulin, ac roedd gan Ddewi eglwysi yng Ngarthbrengi, y Trallwng, Llan-faes a Llywel.[[cite:s3-lloyd1-brycheiniog]] Roedd gan frenhinoedd Brycheiniog hefyd ynys frenhinol ar Lyn Syfaddan, a godwyd yn yr 890au.[[cite:d1s-mw-palace]]",
        "-> place-llangorse-crannog.html | Crannog Llan-gors, yr ynys frenhinol",
        "## Y flwyddyn 1093",
        "Priododd Bernard de Neufmarché, arglwydd Normanaidd ar y ffin, â Nest, wyres i Ruffudd ap Llywelyn, brenin Cymru gyfan. Oddi yno gwthiodd i mewn rhwng y Mynydd Du a’r Wy, ac mae’n debyg iddo gipio Talgarth, prifddinas Gymreig y fro.[[cite:bt5-lloyd-brecon]]",
        "Yn wythnos y Pasg 1093 lladdwyd Rhys ap Tewdwr, brenin y Deheubarth, gan oresgynwyr Normanaidd Brycheiniog, heb fod ymhell, mae’n ymddangos, o’r castell newydd yr oeddent yn ceisio’i godi yn Aberhonddu.[[cite:bt5-lloyd-brecon]] Ysgrifennodd Brut y Tywysogion, ‘ac yna y syrthiodd teyrnas y Brytaniaid’.[[cite:bt5-brut-1093]] Atebodd J. E. Lloyd fod y Cymry bellach yn gwbl effro i’r perygl, a bod eu gwrthsafiad mor eang ac mor benderfynol ag yr oedd yr awr yn ei fynnu.[[cite:bt5-lloyd-brecon]]",
        "-> person-rhys-ap-tewdwr.html | Rhys ap Tewdwr, brenin y Deheubarth",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brenin Cymru gyfan",
        "## Priordy Sant Ioan",
        "Yr un flwyddyn sefydlodd Bernard gastell Aberhonddu. Rhoddodd eglwys Sant Ioan yr Efengylydd, y tu allan i’r muriau, i Roger, mynach o Abaty Battle, a daeth yn briordy i Battle.[[cite:g02-cadw-breconcathedral]] Dechreuodd Roger ailgodi’r eglwys o’i sylfeini.[[cite:g11-powys-stjohns]] Medd hanes yr eglwys gadeiriol ei hun i’r Normaniaid godi’r priordy ar safle eglwys gynharach.[[cite:d1s-brecon-official]]",
        "Rhoddodd Bernard hen eglwysi’r deyrnas i’r priordy hefyd. Rhoddwyd eglwysi Talgarth a Llan-gors i briordy Aberhonddu yn 1093–5. Yn Nhalgarth, yn ôl traddodiad, y claddwyd Gwen, un o ferched Brychan.[[cite:g02-cadw-talgarthchurch]] Felly cymerodd y priordy newydd leoedd sanctaidd yr hen dŷ brenhinol i’w ofal.",
        "Arhosodd y priordy yn gell i Battle nes cau’r mynachlogydd, a gwasanaethai ei eglwys bobl Aberhonddu hefyd fel eglwys eu plwyf.[[cite:g11-powys-stjohns]]",
        "## Gerallt, archddiacon Aberhonddu",
        "Yn 1175, yn ddim ond wyth ar hugain oed, daeth Gerallt Gymro yn archddiacon Aberhonddu, a bu’n byw yn Llan-ddew, lle canmolodd gymoedd, afonydd a phorfeydd Brycheiniog.[[cite:g04-gerald-intro,s3-lloyd1-brycheiniog]] Yn 1188 daeth yn ôl gyda’r Archesgob Baldwin, yn pregethu’r Groesgad yn Llan-ddew.[[cite:g02-gerald-hay-brecon]]",
        "Esboniodd Gerallt enw’r dref ei hun. Gelwir castell a phrif dref y dalaith, lle mae’r Hodni’n ymuno â’r Wysg, yn Aberhodni, meddai, oherwydd gelwir pob man lle mae un afon yn llifo i un arall yn Aber yn iaith y Brythoniaid.[[cite:g02-gerald-hay-brecon]] Yn ei frwydr hir dros Dyddewi ysgrifennodd at y Pab, ‘Am fy mod yn Gymro, a gaf fy nghau allan o bob dyrchafiad yng Nghymru?’[[cite:g04-gerald-intro]] Roedd Gerallt ei hun yn or-ŵyr i Rys ap Tewdwr, drwy ei nain Nest, merch Rhys.[[cite:g06-dwb-gerald]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Yr eglwys",
        "Mae peth gwaith o’r 12fed ganrif wedi goroesi, ond mae’r rhan fwyaf o’r eglwys yn ddiweddarach. Mae’r gangell, tŵr y groesfa a’r transeptau o ddechrau’r 13eg ganrif, a’r corff ag eiliau o ddiwedd y 13eg a’r 14eg ganrif.[[cite:d1s-coflein-brecon]]",
        "Yn y gangell mae sedilia driphlyg, seddau carreg i’r clerigwyr, a phiscina i olchi’r llestri sanctaidd, ac mae’r capeli ochr yn agor drwy fwâu wedi’u cerfio’n gyfoethog. Mae gan Gapel Havard, i’r gogledd, ddrws cain â cherfiadau pelen-flodau a phinaclau. Mae yno hefyd feddrod o’r 14eg ganrif i Walter a Christine Aubrey.[[cite:d1s-coflein-brecon]]",
        "## Toeau wedi’u paentio a’r Grog Euraid",
        "Y tu mewn, bu’r eglwys unwaith yn llawn lliw. Mae Coflein yn cofnodi to cangell wedi’i baentio o ganol y 15fed ganrif â sêr euraid ac arysgrif, sgrin ag arwyddion crefftau’r dref wedi’u cerfio a’u paentio, eryr a mantell o’r 17eg ganrif, a tho corff o’r 18fed ganrif wedi’i baentio’n baneli ac yna’i wyngalchu.[[cite:d1s-coflein-brecon]]",
        "Yn fwy na dim roedd yno’r Grog Euraid, delw fawr o Grist ar y groes. O 1408 o leiaf gelwid yr eglwys yn eglwys y Grog Sanctaidd ar ei hôl, a denai bererinion, nes ei dinistrio pan gaewyd y mynachlogydd.[[cite:g11-powys-stjohns,d1s-coflein-brecon]]",
        "## Syr John Prys a’r priordy",
        "Pan gaewyd y priordy, daeth yr eglwys yn eglwys blwyf Aberhonddu yn 1537.[[cite:d1s-brecon-official]] Yr un flwyddyn cymerodd Syr John Prys o Aberhonddu brydles ar y priordy, a bu tŷ’r prior yn dwyn ei enw am amser hir.[[cite:t10e5-gwerddon-prys]]",
        "Ysgolhaig y ddysg newydd oedd Prys. Rhoddodd i Gymru ei llyfr printiedig cyntaf yn Gymraeg, Yny lhyvyr hwnn, yn 1546, a bu’n byw yn y priordy, yn mwynhau ei lyfrgell.[[cite:t10e5-powys-price]] O’r holl ddynion a anfonwyd i gau’r mynachlogydd, ef yn unig a ofalodd am eu llawysgrifau. Achubodd Lyfr Du Caerfyrddin, ac mae copi o hanes Beda o Briordy Aberhonddu ei hun wedi goroesi heddiw. Ysgrifennodd hefyd amddiffyniad o hanes y Brythoniaid, gan sefyll dros Arthur fel brenin gwir enwog.[[cite:t10e5-gwerddon-prys]] Ysgrifennodd nodiadau hefyd yn llyfr mawr Bucheddau saint Cymru, Cotton Vespasian A. xiv.[[cite:saints-vesp]]",
        "-> person-john-price.html | Syr John Prys o Aberhonddu",
        "Sefydlodd mab arall i Aberhonddu, Hugh Price, Goleg yr Iesu, Rhydychen, yn 1571, y coleg cyntaf yn Rhydychen wedi’r Diwygiad. Pan fu farw yn 1574 fe’i claddwyd ym mhriordy Aberhonddu.[[cite:g02-dwb-hughprice]] Roedd plentyn diweddarach i’r dref, Frances Hoggan, y fenyw gyntaf o Brydain i ennill gradd feddygol yn Ewrop, yn 1870, yn ferch i gurad yn yr eglwys sydd bellach yn eglwys gadeiriol.[[cite:g33-bbc-hoggan]]",
        "## O eglwys blwyf i eglwys gadeiriol",
        "Ar 31 Mawrth 1920 daeth yr Eglwys yng Nghymru yn annibynnol ar Eglwys Loegr. Lluniwyd dwy esgobaeth newydd o’r hen rai, Mynwy yn 1921 ac Abertawe ac Aberhonddu yn 1923, wedi’i thorri o Dyddewi, gyda Phriordy Aberhonddu yn eglwys gadeiriol iddi.[[cite:g35-sb-diocese]] Heddiw mae’r esgobaeth yn ymestyn o Fugeildy yn y gogledd i Benrhyn Gŵyr yn y de, gan gynnwys Abertawe a’r rhan fwyaf o Fannau Brycheiniog.[[cite:d1s-brecon-official]] Mae esgobion yr Eglwys yng Nghymru yn cwrdd yma hefyd: aeth y dewis o June Osborne yn Esgob Llandaf i’w Synod Sanctaidd yn Eglwys Gadeiriol Aberhonddu i’w gadarnhau.[[cite:g14-bbc-osborne2017]]",
        '## Carreg Meistri Swydd Henffordd',
        'Mae’r eglwys a welwn wedi’i chodi o dywodfaen brown a phinc, ar ffurf croes, gyda thŵr bylchog dros y groesfa. Mae’r pen dwyreiniol o tua 1230, corff yr eglwys o ddiwedd y drydedd ganrif ar ddeg, a’r eiliau o ddechrau’r bedwaredd ganrif ar ddeg.[[cite:brc-cadw-full]] Mae Cadw’n nodi mor agos y mae ei cherfiadau’n dilyn eglwysi Swydd Henffordd. Mae cyfrif o 1312 yn enwi saer maen o Kilpeck, a bu ieirll Henffordd yn arglwyddi Aberhonddu hyd 1373, felly gweithiodd yr un meistri ar ddwy ochr y ffin.[[cite:brc-cadw-full]]',
        'O eglwys gyntaf Roger a mynaich Battle, dim ond ychydig o ddarnau o fur sy’n goroesi, a’r bedyddfaen.[[cite:brc-cadw-full]] Mae’r bedyddfaen hwnnw’n un o drysorau’r eglwys gadeiriol. Fe’i cerfiwyd tua 1130 i 1150 gan gerflunwyr ysgol Henffordd, ac mae gan ei fowlen fawr arysgrif Ladin o gwmpas yr ymyl a cherfwedd o adar a bwystfilod rhyfedd.[[cite:brc-cadw-full]] Bedyddiwyd plant Aberhonddu ynddo ers bron i naw can mlynedd.',
        '## Sgrin y Grog Aur',
        'Yn y bymthegfed ganrif ailgodwyd toeau’r pen dwyreiniol ar oledd is, ac ar draws yr eglwys, ychydig i’r gorllewin o’r groesfa, cododd y sgrin fawr a gariai’r Grog Aur. Safai’n dri neu bedwar llawr o uchder.[[cite:brc-cadw-full]] Gellir gweld o hyd y grisiau a arweiniai i fyny ati a’r drysau i’w lloriau uchaf ar y naill ochr a’r llall, ac ar bileri bwa gorllewinol y groesfa mae’r hen furluniau o eryr a mantell wedi’i leinio ag ermin yn goroesi.[[cite:brc-cadw-full]] Pan dynnwyd y sgrin i lawr adeg y Diwygiad, achubwyd rhannau ohoni, ac mae’r pulpud pren wythochrog wedi’i wneud o ddarnau ohoni.[[cite:brc-cadw-full]]',
        '## Capeli’r Urddau a’r Teuluoedd',
        'Tref crefftwyr oedd Aberhonddu, a chadwai ei hurddau gapeli eu hunain yn yr eglwys. Ym mhen dwyreiniol yr eil ogleddol mae hen gapel y Corvizors, urdd y cryddion, a gysegrwyd bellach i Sant Keyne.[[cite:brc-cadw-full]] Mae sgriniau pren yn ei gau i mewn. Sgrin ddiweddar ganoloesol a symudwyd yma yw’r un i’r de; copi gan Robert Thompson yw’r un i’r gorllewin, ac mae ei lygoden gerfiedig yn eistedd ar un o’i physt. Y tu mewn mae cilfach fedd gain o’r bedwaredd ganrif ar ddeg gyda cherfiadau pelen-flodyn a delw.[[cite:brc-cadw-full]]',
        'Mae Capel Havard, ar hyd tair cilfach ar ochr ogleddol y gangell, o’r bedwaredd ganrif ar ddeg, ac i’r de ailgodwyd Capel Sant Lawrens yn gynnar yn yr ugeinfed ganrif gyda ffenestr ddwyreiniol o’r drydedd ganrif ar ddeg.[[cite:brc-cadw-full]] Mae llawr uchaf y tŵr o’r unfed ganrif ar bymtheg, ac mae to corff yr eglwys, a adferwyd yn y bedwaredd ganrif ar bymtheg, yn dal yn ei hanfod yn do o’r unfed neu’r ail ganrif ar bymtheg.[[cite:brc-cadw-full]]',
        '## Cofebau Brycheiniog',
        'Gorwedd teuluoedd Brycheiniog o gwmpas yr eglwys i gyd. Ger capel Keyne mae delw bren brin o wraig, o ganol yr unfed ganrif ar bymtheg, o feddrod teulu Games.[[cite:brc-cadw-full]] Yn yr eil ogleddol gorwedd Syr David Williams o Wernyfed gyda’i wraig mewn alabastr, ar gofeb garreg o ddechrau’r ail ganrif ar bymtheg. Yn y transept deheuol mae cofebau gan John Flaxman i William Morgan James a’r Parchedig Thomas James, ac eraill gan Thomas Paty.[[cite:brc-cadw-full]]',
        'Yn y transept deheuol hefyd gorwedd delw efydd Edward Bevan, esgob cyntaf Abertawe ac Aberhonddu, a fu farw yn 1934. Gwaith Syr William Goscombe John, y cerflunydd o Gymro, yw hi.[[cite:brc-cadw-full,g35-sb-diocese]] Felly mae’r eglwys a ddechreuodd gydag arglwydd Normanaidd yn gorffen ei rhes hir o gofebau â gwaith un o feibion Cymru.',
        '## Scott a’r Caröeaid',
        'Ar ddiwedd y ddeunawfed ganrif a dechrau’r bedwaredd ganrif ar bymtheg trwsiwyd yr eglwys droeon, ac yn 1836 talodd yr Arglwydd Camden i atgyweirio’r gangell a rhoi to newydd arni.[[cite:brc-cadw-full]] Yna daeth Syr George Gilbert Scott, mewn dwy ymgyrch yn 1860 a 1872. Yn y gyntaf rhoddodd gromen garreg i’r gangell ac adfer y toeau serth, er i drawstiau to’r bymthegfed ganrif aros yn eu lle. Yn yr ail ailgododd yr eil ddeheuol a’r porth a gosod ffenestr orllewinol newydd.[[cite:brc-cadw-full]]',
        'Tua 1914 dechreuodd y tŵr roi trafferth, a chryfhaodd W. D. Caröe ef. Yn 1929 aeth ymlaen i ailgodi’r capeli yn y de-ddwyrain a chynllunio’r reredos y tu ôl i’r allor fawr, ac yn 1959 newidiodd ei fab Alban Caröe Gapel Havard.[[cite:brc-cadw-full]] Mae pum ffenestr fain uchel y pen dwyreiniol, gyda’u clystyrau o siafftiau main, yn edrych i lawr dros gromen Scott ac allor Caröe heddiw.[[cite:brc-cadw-full]]',
        '## Ymweld ag Eglwys Gadeiriol Aberhonddu',
        'Dewch i fyny at yr eglwys gadeiriol o’r dref, i’w chlos eang caerog i’r gogledd o’r hen strydoedd.[[cite:brc-cadw-full]] Ewch i mewn drwy’r porth gogleddol, gyda’i dair cilfach wag i gerfluniau, a sefyll wrth y bedyddfaen Normanaidd. Yna cerddwch i fyny corff yr eglwys rhwng y pileri wythochrog at y groesfa, lle safai’r Grog Aur unwaith, a chwiliwch am yr eryr wedi’i baentio ar y piler. Y tu hwnt mae’r gangell gyda’i thair sedd garreg i’r clerigwyr, ac i’r gogledd Gapel Havard gyda’i ddrws cerfiedig.[[cite:brc-cadw-full,d1s-coflein-brecon]] Peidiwch â gadael heb ddod o hyd i lygoden fach Robert Thompson ar sgrin capel Keyne. Yna camwch allan a cherdded o gwmpas y clos, lle mae muriau canoloesol y priordy’n dal i sefyll y tu mewn i dai’r canoniaid a’r deon.[[cite:brc-cadw-full]]',
        "## Y Clos",
        "Saif yr eglwys gadeiriol mewn clos muriog, y mae ei hanes ei hun yn ei alw’n unigryw yng Nghymru. Mae’r hen adeiladau mynachaidd o’i chwmpas bellach yn dal swyddfeydd yr esgobaeth, cartrefi i’r clerigwyr a Chaffi’r Pererinion yn yr hen Ysgubor Ddegwm, grŵp y mae’r eglwys gadeiriol yn ei alw’r gorau o’i fath yng Nghymru.[[cite:d1s-brecon-official]]",
        "-> town-brecon.html | Aberhonddu",
        "-> place-ygaer.html | Y Gaer, y gaer Rufeinig i’r gorllewin o Aberhonddu",
    ])
