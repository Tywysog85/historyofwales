"""The fuller place pages of the Age of the Princes, part four (src/place_long.py explains the format): Ewenny Priory,
St Dogmaels Abbey and Brecon Cathedral, three five-minute pages from the Coflein, Cadw and official records fetched on
23 November 2026 (_research/day1/). New sources here have the prefix d1s-; the older keys (kw-, g02-, g04-, g06-,
g08-, g11-, t3e-, bt5- ...) were checked by earlier threads and are reused. No Wikipedia.
House rules (EDITORIAL.md): kings are kings; nothing negative about the figures of Welsh history; Britons and Cymry,
never "Celts" (the cathedral's own page says "Celtic church": this page says "an earlier church").
"""
from person_long_common import src

LONG, CITES = {}, {}

CITES["d1s-coflein-ewenny"] = src(
    "Coflein", "Coflein", "Ewenny Priory (NPRN 143)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein, February 2011",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), Coflein, Chwefror 2011",
    "The national record: a Welsh church probably stood here before the Norman conquest of Glamorgan; in the time of Bishop Urban of Llandaff (1107–34) William de Londres, at Ogmore as early as 1116, built a church here and gave it to the Abbey of Gloucester; church and monastic buildings lay inside a walled enclosure of 173 by 118 metres; the presbytery, central tower, south transept, nave and rebuilt north aisle remain, the north transept and the chapels beside the presbytery are gone; the modern house on the site of the monastic buildings keeps some medieval walling; parts of the enclosure wall are ruined.",
    "Y cofnod cenedlaethol: mae’n debyg bod eglwys Gymreig yma cyn i’r Normaniaid oresgyn Morgannwg; yn amser yr Esgob Urban o Landaf (1107–34) cododd William de Londres, a oedd yn Ogwr mor gynnar â 1116, eglwys yma a’i rhoi i Abaty Caerloyw; roedd yr eglwys a’r adeiladau mynachaidd o fewn clostir muriog 173 wrth 118 metr; erys y presbyteri, y tŵr canol, y transept deheuol, corff yr eglwys a’r eil ogleddol a ailgodwyd, ond mae’r transept gogleddol a’r capeli bob ochr i’r presbyteri wedi mynd; mae’r tŷ modern ar safle’r adeiladau mynachaidd yn cadw peth o’r muriau canoloesol; mae rhannau o fur y clostir yn adfeiliedig.",
    url="https://coflein.gov.uk/en/sites/143")
CITES["d1s-cadw-ewenny"] = src(
    "Cadw", "Cadw", "Ewenni Priory",
    "Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru",
    "Cadw’s page: ‘an unusually warlike religious settlement’, founded in 1141 by Maurice de Londres as an offshoot of Gloucester’s Benedictine abbey; its austere church, presbytery and transepts are the finest surviving examples of Norman Romanesque architecture in this part of Wales; its strong walls and gates can still be seen, and it is not clear why so small a place needed them, perhaps for show; the Norman nave still serves as the parish church; Ewenny Priory house is private and not in Cadw’s care, and visitors are asked to respect the residents’ privacy.",
    "Tudalen Cadw: ‘anheddiad crefyddol anarferol o ryfelgar’, a sefydlwyd yn 1141 gan Maurice de Londres yn gangen o abaty Benedictaidd Caerloyw; ei eglwys lom, ei bresbyteri a’i dranseptau yw’r enghreifftiau gorau sydd wedi goroesi o bensaernïaeth Romanésg Normanaidd yn y rhan hon o Gymru; gellir gweld ei furiau a’i byrth cryfion o hyd, ac nid yw’n glir pam yr oedd ar le mor fach eu hangen, efallai er mwyn eu dangos; mae corff Normanaidd yr eglwys yn dal yn eglwys y plwyf; tŷ preifat yw Ewenny Priory, nid yng ngofal Cadw, a gofynnir i ymwelwyr barchu preifatrwydd y trigolion.",
    url="https://cadw.gov.wales/visit/places-to-visit/ewenni-priory")
CITES["d1s-coflein-stdog"] = src(
    "Coflein", "Coflein", "St Dogmaels Abbey, St Dogmaels (NPRN 94164)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein, 1 November 2018, from Cambria Archaeology’s Early Medieval Ecclesiastical Sites Project (2003)",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), Coflein, 1 Tachwedd 2018, o Brosiect Safleoedd Eglwysig Cynnar Archaeoleg Cambria (2003)",
    "The national record: the abbey stands just south of the last bend of the Teifi, 1 mile from Poppit Sands, and is thought to lie within the early medieval monastery of Llandudoch, documented in the 10th century, which the 12th-century foundation charter called the ‘old church’; the older precinct may be shown by the curving road and boundaries to the north and a curving bank found to the south by geophysical survey; five early medieval carved stones from the abbey grounds and two from Bryngwyn Farm suggest a church here from the 6th century, though it may have moved from Caerau Gaer; a Viking attack in 988 suggests a wealthy community; the abbey of St Mary was founded in 1115 by the FitzMartin family of Cemais, of the Order of Tiron, with Caldey Priory as a daughter house; remodelled in the 13th and 14th centuries, the north transept given a fan-vaulted roof in the 16th; the west end, north wall, north transept and east end walls of the crypt survive, with monastic buildings to the south and a detached late 13th-century building, perhaps the infirmary or its chapel; the abbey had dependent churches, chapelries and grange chapels, two of them pilgrimage chapels.",
    "Y cofnod cenedlaethol: saif yr abaty ychydig i’r de o dro olaf afon Teifi, 1 filltir o Draeth Poppit, a chredir ei fod o fewn mynachlog Llandudoch o’r oesoedd canol cynnar, a gofnodwyd yn y 10fed ganrif, ac a alwyd yn ‘hen eglwys’ yn siarter sefydlu’r 12fed ganrif; efallai fod y ffordd grom a’r ffiniau i’r gogledd, a chlawdd crwm a gafwyd i’r de drwy arolwg geoffisegol, yn dangos yr hen glostir; mae pum carreg gerfiedig gynnar o dir yr abaty a dwy o Fferm Bryngwyn yn awgrymu eglwys yma o’r 6ed ganrif, er efallai iddi symud o Gaerau Gaer; mae ymosodiad gan y Llychlynwyr yn 988 yn awgrymu cymuned gyfoethog; sefydlwyd abaty Mair yn 1115 gan deulu FitzMartin o Gemais, o Urdd Tiron, gyda Phriordy Ynys Bŷr yn ferch-dŷ iddo; ailwampiwyd ef yn y 13eg a’r 14eg ganrif, a rhoddwyd to bwa gwyntyll i’r transept gogleddol yn yr 16eg; erys y talcen gorllewinol, y mur gogleddol, y transept gogleddol a muriau dwyreiniol y crypt, gydag adeiladau mynachaidd i’r de ac adeilad ar wahân o ddiwedd y 13eg ganrif, efallai’r clafdy neu ei gapel; roedd gan yr abaty eglwysi, capeliaethau a chapeli maenor yn ddibynnol arno, dau ohonynt yn gapeli pererindod.",
    url="https://coflein.gov.uk/en/sites/94164")
CITES["d1s-cadw-stdog"] = src(
    "Cadw", "Cadw", "St Dogmaels Abbey and Coach House",
    "Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru",
    "Cadw’s page: founded in 1120 on the site of an earlier pre-Norman church, with ruins spanning four centuries of monastic life; parts of the church and cloister are 12th-century, the tall west and north walls of the nave 13th-century, with a fine north doorway of 14th-century decoration and a north transept of the Tudor period; the restored Coach House is a museum and visitor centre, independently managed, with a computer reconstruction of the abbey at its 15th-century peak.",
    "Tudalen Cadw: sefydlwyd yn 1120 ar safle eglwys gynharach cyn y Normaniaid, a’r adfeilion yn rhychwantu pedair canrif o fywyd mynachaidd; mae rhannau o’r eglwys a’r clwysty o’r 12fed ganrif, muriau uchel gorllewinol a gogleddol corff yr eglwys o’r 13eg, gyda drws gogleddol cain ag addurn o’r 14eg ganrif a thransept gogleddol o gyfnod y Tuduriaid; mae’r Tŷ Coets wedi’i adfer yn amgueddfa a chanolfan ymwelwyr, dan reolaeth annibynnol, gydag ail-greu cyfrifiadurol o’r abaty ar ei anterth yn y 15fed ganrif.",
    url="https://cadw.gov.wales/visit/places-to-visit/st-dogmaels-abbey-and-coach-house")
CITES["d1s-coflein-brecon"] = src(
    "Coflein", "Coflein", "St John’s Cathedral; Brecon Cathedral, Brecon (NPRN 96574)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein, 2021, from RCAHMW, Brecon Cathedral Church: an architectural study (1994), and Richard Suggett, Painted Temples (RCAHMW, 2021)",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), Coflein, 2021, o CBHC, Brecon Cathedral Church: an architectural study (1994), a Richard Suggett, Painted Temples (CBHC, 2021)",
    "The national record: the cathedral was the church of the medieval Priory of Brecon, and with its buildings is one of the most complete groups of church buildings in Wales; some 12th-century fabric, but mostly an early 13th-century chancel, crossing tower and transepts, with the aisled nave of the later 13th and 14th centuries; a triple sedilia and piscina, elaborate arches to the side chapels, and the Havard Chapel with a fine doorway of ball-flower work; a 14th-century tomb of Walter and Christine Aubrey; paintings include a mid-15th-century chancel roof with gilt stars and an inscription, a ‘golden rood’ and former screen with carved and painted trade emblems, a 17th-century eagle and mantle, and an 18th-century painted nave roof, later whitewashed.",
    "Y cofnod cenedlaethol: eglwys Priordy Aberhonddu yn yr oesoedd canol oedd yr eglwys gadeiriol, a chyda’i hadeiladau mae’n un o’r grwpiau mwyaf cyflawn o adeiladau eglwysig yng Nghymru; peth gwaith o’r 12fed ganrif, ond yn bennaf gangell, tŵr croesfa a thranseptau o ddechrau’r 13eg ganrif, a chorff ag eiliau o ddiwedd y 13eg a’r 14eg ganrif; sedilia driphlyg a phiscina, bwâu addurnedig i’r capeli ochr, a Chapel Havard â drws cain o waith pelen-flodau; beddrod o’r 14eg ganrif i Walter a Christine Aubrey; ymysg y paentiadau mae to cangell o ganol y 15fed ganrif â sêr euraid ac arysgrif, ‘crog euraid’ a hen sgrin ag arwyddion crefftau wedi’u cerfio a’u paentio, eryr a mantell o’r 17eg ganrif, a tho corff o’r 18fed ganrif wedi’i baentio ac yna’i wyngalchu.",
    url="https://coflein.gov.uk/en/sites/96574")
CITES["d1s-brecon-official"] = src(
    "Brecon Cathedral", "Eglwys Gadeiriol Aberhonddu", "Our history",
    "Brecon Cathedral’s own website", "Gwefan Eglwys Gadeiriol Aberhonddu",
    "The cathedral’s own history: a site of worship since 1093, when the Normans built the Benedictine Priory of St John the Evangelist on the site of an earlier church; at the dissolution of the monasteries in 1537 it became Brecon’s parish church, and a cathedral only in 1923, when the Diocese of Swansea and Brecon was formed; the diocese runs from Beguildy in the north to Gower in the south, with Swansea and most of the Brecon Beacons National Park; the cathedral stands in a walled close, unique in Wales, and the old monastic buildings hold the diocese’s offices, homes for the clergy and the Pilgrims Café in the Tithebarn, a group of buildings it calls the finest of its kind in Wales.",
    "Hanes yr eglwys gadeiriol ei hun: lle i addoli ers 1093, pan gododd y Normaniaid Briordy Benedictaidd Sant Ioan yr Efengylydd ar safle eglwys gynharach; wedi diddymu’r mynachlogydd yn 1537 daeth yn eglwys blwyf Aberhonddu, ac yn eglwys gadeiriol yn 1923 yn unig, pan ffurfiwyd Esgobaeth Abertawe ac Aberhonddu; mae’r esgobaeth yn ymestyn o Fugeildy yn y gogledd i Benrhyn Gŵyr yn y de, gydag Abertawe a’r rhan fwyaf o Barc Cenedlaethol Bannau Brycheiniog; saif yr eglwys gadeiriol mewn clos muriog, unigryw yng Nghymru, ac mae’r hen adeiladau mynachaidd yn dal swyddfeydd yr esgobaeth, cartrefi’r clerigwyr a Chaffi’r Pererinion yn yr Ysgubor Ddegwm, grŵp o adeiladau y mae’n ei alw’r gorau o’i fath yng Nghymru.",
    url="https://www.breconcathedral.org.uk/our-history")


# ---------------------------------------------------------------- Ewenny Priory
LONG["ewenny-priory"] = dict(
    en=[
        "Ewenny Priory stands on the southern bank of the river Ewenny, a short way south of Bridgend in the Vale of Glamorgan. It is a church built like a fortress: a Norman priory whose round arches and massive walls still stand, and whose nave is still the parish church of the people who live around it.[[cite:d1s-coflein-ewenny,d1s-cadw-ewenny]]",
        "|| Founded | 1141, as a priory of St Peter’s Abbey, Gloucester[[cite:d1s-cadw-ewenny,kw-lloyd-1141]]",
        "|| Order | Benedictine[[cite:d1s-cadw-ewenny]]",
        "|| Founders | William de Londres and his son Maurice, lords of Ogmore[[cite:d1s-coflein-ewenny,kw-lloyd-1141]]",
        "|| Walled enclosure | about 173 by 118 metres[[cite:d1s-coflein-ewenny]]",
        "|| National record | Coflein NPRN 143[[cite:d1s-coflein-ewenny]]",
        "## A Welsh church first",
        "Coflein, the national record of the historic environment of Wales, says that a Welsh church probably stood on this spot before the Normans came to Glamorgan.[[cite:d1s-coflein-ewenny]] Glamorgan, Morgannwg, was then a Welsh kingdom. Its last king was Iestyn ap Gwrgant, who seems to have ruled from Cardiff, and most of the noble families of Glamorgan were proud to trace their line to him.[[cite:pk-iestyn-dwb]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "When the Normans came, Robert fitz Hamon kept the rich coast lands from the Rhymney to the Afan in his own hands and shared out other lordships among his followers. Between the Ogmore and the Ewenny lay the lordship of Coity, where Payn de Turberville made his home.[[cite:b3h-lloyd-glam]]",
        "## The lords of Ogmore",
        "A little to the west, where the Ewenny runs into the Ogmore, William de Londres raised a castle of earth and timber as early as 1116, beside the stepping stones that still cross the river.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Its stone keep, one of the earliest of its kind in Wales, was built in the early 12th century, possibly by William’s son Maurice.[[cite:g08-coflein-ogmorecastle]]",
        "-> town-ogmore-by-sea.html | Ogmore and its castle",
        "In the days of Urban, bishop of Llandaff, William de Londres built a church at Ewenny and gave it to the abbey of Gloucester.[[cite:d1s-coflein-ewenny]] Urban was a Welshman, archdeacon of Llandaff before he was made bishop in 1107. He began to rebuild his cathedral in 1120, brought the remains of Saint Dyfrig there from Bardsey, and stood up for the rights of his church all his life, going to Rome in person to plead its case.[[cite:g07-lloyd-urban,t3c-llandaff-history]]",
        "-> place-llandaf.html | Llandaff Cathedral",
        "## Maurice de Londres and the year 1141",
        "Maurice, William’s son, was lord both of Ogmore and of Kidwelly, far to the west.[[cite:kw-lloyd-1141]] In 1141 he gave churches near the river Ewenny to St Peter’s Abbey in Gloucester, and so the priory was founded as a daughter house of that great Benedictine abbey of the west.[[cite:kw-lloyd-1141,d1s-cadw-ewenny]] J. E. Lloyd, the historian of medieval Wales, wrote that the noble church built here still stands in all its massive Norman strength.[[cite:kw-lloyd-1141]]",
        "Gloucester was an abbey that Wales knew well. In 1088 Bernard de Neufmarché had given Glasbury on the Wye to St Peter’s, and Gerald of Wales had part of his schooling in the same abbey before he went on to Paris.[[cite:bt5-lloyd-brecon,g04-dwb-gerald]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "Maurice’s name is also bound up with one of the proudest stories in the history of Wales. In 1136, while her husband Gruffudd ap Rhys went north to rally support, Gwenllian, daughter of Gruffudd ap Cynan, raised an army of her own and led it against Maurice de Londres, lord of Kidwelly. She fell near Kidwelly, at the place since called Maes Gwenllian, and her son the Lord Rhys carried on the struggle.[[cite:g04-cadw-gwenllian]] She is remembered as a symbol of courage and leadership, and her memorial stone can be seen at Kidwelly Castle.[[cite:g04-cadw-gwenllian]]",
        "-> person-gwenllian.html | Gwenllian ferch Gruffydd",
        "-> place-kidwelly.html | Kidwelly Castle",
        "Her son won back much of what she fought for. Maurice’s son William succeeded to Ogmore and Kidwelly about 1160, but the Lord Rhys took the district of Kidwelly from him, and in 1190 Rhys rebuilt its ruined fortress to strengthen his hold.[[cite:kw-lloyd-1190]]",
        "## The Benedictines in south Wales",
        "Ewenny was one of several Benedictine houses that the new lords set up beside their castles. At Kidwelly, between 1107 and 1115, the lord, Bishop Roger of Salisbury, gave the church to the monks of Sherborne Abbey as a priory, and its charter was issued from Kidwelly Castle.[[cite:g03-coflein-kidwelly-church]] At Brecon, in 1093, Bernard de Neufmarché gave the church of St John to a monk of Battle Abbey, and it became a priory of Battle.[[cite:g02-cadw-breconcathedral]]",
        "-> place-brecon-cathedral.html | Brecon Cathedral, once Brecon Priory",
        "These houses did not only pray. The great book of the Lives of the Welsh saints in Cotton Vespasian A. xiv, written by at least nine scribes in the later 12th century, is generally agreed to have been made in the Benedictine priory of Monmouth.[[cite:saints-vesp]] So the Benedictine houses helped to keep the memory of the saints of Wales.",
        "## The church",
        "Cadw calls the church austere, and its presbytery and transepts the finest surviving examples of Norman Romanesque building in this part of Wales.[[cite:d1s-cadw-ewenny]] Romanesque is the style of the round arch, the thick wall and the small, deep window, and here it is seen at its plainest and most solemn.",
        "The presbytery, where the monks sang their services, still stands, with the central tower and the south transept. So do the nave and its north aisle, which was rebuilt. The north transept and the chapels that once stood beside the presbytery are gone.[[cite:d1s-coflein-ewenny]]",
        "## Walls and gates",
        "What makes Ewenny stand out is its defences. Cadw calls it an unusually warlike religious settlement, with strong walls and gates that can still be seen today.[[cite:d1s-cadw-ewenny]] The church and the monks’ buildings lay inside a walled enclosure about 173 metres long and 118 metres wide.[[cite:d1s-coflein-ewenny]]",
        "Nobody knows for certain why so small a house needed such walls. Cadw asks whether they were built more for show than for defence.[[cite:d1s-cadw-ewenny]] Parts of the enclosure wall are now ruined, but enough stands to show how the priory once looked out over the river.[[cite:d1s-coflein-ewenny]]",
        "## The chapels of the priory",
        "The priory looked after chapels in the villages around it. At Wick, in the Vale, a small church with early 12th-century beginnings was given to Ewenny Priory in the late 12th century, on condition that services were held there three times a week.[[cite:g71-cadw-wick-church]] It still has a Norman south doorway, a round Norman chancel arch and a Norman tub font with rope moulding.[[cite:g71-cadw-wick-church]]",
        "## After the monks",
        "The lordship of Ogmore stayed with the Londres family and their heirs until 1298, when Maud de Chaworth married Henry of Lancaster. It went with the Duchy of Lancaster until the crown took it in 1399.[[cite:g08-coflein-ogmorecastle]] The castle itself was given up between the 1530s and 1631, but its Court House stayed in use until 1803.[[cite:g08-coflein-ogmorecastle]]",
        "The house beside the church stands on part of the site of the monks’ buildings, and some medieval walling is built into it.[[cite:d1s-coflein-ewenny]] It is a private home, not in Cadw’s care, and visitors are asked to respect the privacy of the people who live there.[[cite:d1s-cadw-ewenny]]",
        "Ewenny has had a long and active life. The Norman nave still serves as the parish church, so people still come here to worship nearly nine hundred years after the priory was founded.[[cite:d1s-cadw-ewenny]]",
        "## Visiting",
        "The priory church is one of Cadw’s places to visit, and its page gives the details. Ogmore Castle, the castle of the same lords, stands a short way to the west, on the Ewenny just before it joins the Ogmore.[[cite:d1s-cadw-ewenny,g08-blb-ogmore]]",
        "-> town-bridgend.html | Bridgend, Pen-y-bont ar Ogwr",
    ],
    cy=[
        "Saif Priordy Ewenni ar lan ddeheuol afon Ewenni, ychydig i’r de o Ben-y-bont ar Ogwr ym Mro Morgannwg. Eglwys wedi’i chodi fel caer ydyw: priordy Normanaidd y mae ei fwâu crwn a’i furiau trwchus yn dal i sefyll, a chorff ei eglwys yn dal yn eglwys y plwyf i’r bobl sy’n byw o’i chwmpas.[[cite:d1s-coflein-ewenny,d1s-cadw-ewenny]]",
        "|| Sefydlu | 1141, yn briordy i Abaty Sant Pedr, Caerloyw[[cite:d1s-cadw-ewenny,kw-lloyd-1141]]",
        "|| Urdd | Benedictaidd[[cite:d1s-cadw-ewenny]]",
        "|| Sefydlwyr | William de Londres a’i fab Maurice, arglwyddi Ogwr[[cite:d1s-coflein-ewenny,kw-lloyd-1141]]",
        "|| Clostir muriog | tua 173 wrth 118 metr[[cite:d1s-coflein-ewenny]]",
        "|| Cofnod cenedlaethol | Coflein NPRN 143[[cite:d1s-coflein-ewenny]]",
        "## Eglwys Gymreig yn gyntaf",
        "Yn ôl Coflein, cofnod cenedlaethol amgylchedd hanesyddol Cymru, mae’n debyg bod eglwys Gymreig yn sefyll yma cyn i’r Normaniaid ddod i Forgannwg.[[cite:d1s-coflein-ewenny]] Teyrnas Gymreig oedd Morgannwg bryd hynny. Ei brenin olaf oedd Iestyn ap Gwrgant, a oedd fel petai’n teyrnasu o Gaerdydd, ac roedd y rhan fwyaf o deuluoedd bonedd Morgannwg yn falch o olrhain eu llinach iddo.[[cite:pk-iestyn-dwb]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "Pan ddaeth y Normaniaid, cadwodd Robert fitz Hamon diroedd cyfoethog yr arfordir o’r Rhymni i’r Afan yn ei ddwylo ei hun a rhannu arglwyddiaethau eraill rhwng ei ddilynwyr. Rhwng yr Ogwr a’r Ewenni roedd arglwyddiaeth Coety, lle gwnaeth Payn de Turberville ei gartref.[[cite:b3h-lloyd-glam]]",
        "## Arglwyddi Ogwr",
        "Ychydig i’r gorllewin, lle mae’r Ewenni’n llifo i’r Ogwr, cododd William de Londres gastell o bridd a phren mor gynnar â 1116, wrth y cerrig camu sy’n dal i groesi’r afon.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Codwyd ei orthwr carreg, un o’r cynharaf o’i fath yng Nghymru, ddechrau’r 12fed ganrif, efallai gan Maurice, mab William.[[cite:g08-coflein-ogmorecastle]]",
        "-> town-ogmore-by-sea.html | Aberogwr a’i gastell",
        "Yn nyddiau Urban, esgob Llandaf, cododd William de Londres eglwys yn Ewenni a’i rhoi i abaty Caerloyw.[[cite:d1s-coflein-ewenny]] Cymro oedd Urban, archddiacon Llandaf cyn ei wneud yn esgob yn 1107. Dechreuodd ailgodi ei eglwys gadeiriol yn 1120, daeth â gweddillion Dyfrig Sant yno o Ynys Enlli, a safodd dros hawliau ei eglwys ar hyd ei oes, gan fynd i Rufain ei hun i bledio’i hachos.[[cite:g07-lloyd-urban,t3c-llandaff-history]]",
        "-> place-llandaf.html | Eglwys Gadeiriol Llandaf",
        "## Maurice de Londres a’r flwyddyn 1141",
        "Roedd Maurice, mab William, yn arglwydd Ogwr a Chydweli ymhell i’r gorllewin.[[cite:kw-lloyd-1141]] Yn 1141 rhoddodd eglwysi ger afon Ewenni i Abaty Sant Pedr yng Nghaerloyw, ac felly y sefydlwyd y priordy yn ferch-dŷ i’r abaty Benedictaidd mawr hwnnw yn y gorllewin.[[cite:kw-lloyd-1141,d1s-cadw-ewenny]] Ysgrifennodd J. E. Lloyd, hanesydd Cymru’r oesoedd canol, fod yr eglwys urddasol a godwyd yma yn dal i sefyll yn holl gadernid trwm y Normaniaid.[[cite:kw-lloyd-1141]]",
        "Roedd Cymru’n adnabod abaty Caerloyw yn dda. Yn 1088 roedd Bernard de Neufmarché wedi rhoi’r Clas-ar-Wy i Abaty Sant Pedr, a chafodd Gerallt Gymro ran o’i addysg yn yr un abaty cyn mynd ymlaen i Baris.[[cite:bt5-lloyd-brecon,g04-dwb-gerald]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "Mae enw Maurice hefyd ynghlwm wrth un o’r hanesion balchaf yn hanes Cymru. Yn 1136, tra aeth ei gŵr Gruffudd ap Rhys i’r gogledd i gasglu cymorth, cododd Gwenllian, merch Gruffudd ap Cynan, fyddin ei hun a’i harwain yn erbyn Maurice de Londres, arglwydd Cydweli. Syrthiodd ger Cydweli, yn y lle a elwir byth ers hynny yn Faes Gwenllian, a chariodd ei mab, yr Arglwydd Rhys, y frwydr ymlaen.[[cite:g04-cadw-gwenllian]] Fe’i cofir yn symbol o ddewrder ac arweiniad, a gellir gweld ei charreg goffa yng Nghastell Cydweli.[[cite:g04-cadw-gwenllian]]",
        "-> person-gwenllian.html | Gwenllian ferch Gruffydd",
        "-> place-kidwelly.html | Castell Cydweli",
        "Enillodd ei mab yn ôl lawer o’r hyn yr ymladdodd hi drosto. Daeth William, mab Maurice, i Ogwr a Chydweli tua 1160, ond cipiodd yr Arglwydd Rhys fro Cydweli oddi arno, ac yn 1190 ailgododd Rhys ei chaer adfeiliedig i gryfhau ei afael arni.[[cite:kw-lloyd-1190]]",
        "## Y Benedictiaid yn ne Cymru",
        "Roedd Ewenni yn un o sawl tŷ Benedictaidd a sefydlodd yr arglwyddi newydd wrth ymyl eu cestyll. Yng Nghydweli, rhwng 1107 a 1115, rhoddodd yr arglwydd, yr Esgob Roger o Salisbury, yr eglwys i fynaich Abaty Sherborne yn briordy, a rhoddwyd ei siarter o Gastell Cydweli.[[cite:g03-coflein-kidwelly-church]] Yn Aberhonddu, yn 1093, rhoddodd Bernard de Neufmarché eglwys Sant Ioan i fynach o Abaty Battle, a daeth yn briordy i Battle.[[cite:g02-cadw-breconcathedral]]",
        "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu, Priordy Aberhonddu gynt",
        "Nid gweddïo yn unig a wnâi’r tai hyn. Cytunir yn gyffredinol mai ym mhriordy Benedictaidd Trefynwy y gwnaed llyfr mawr Bucheddau saint Cymru yn Cotton Vespasian A. xiv, a ysgrifennwyd gan o leiaf naw copïydd yn niwedd y 12fed ganrif.[[cite:saints-vesp]] Felly helpodd y tai Benedictaidd i gadw cof saint Cymru.",
        "## Yr eglwys",
        "Mae Cadw yn galw’r eglwys yn llom, a’i phresbyteri a’i thranseptau yr enghreifftiau gorau sydd wedi goroesi o adeiladu Romanésg Normanaidd yn y rhan hon o Gymru.[[cite:d1s-cadw-ewenny]] Romanésg yw arddull y bwa crwn, y mur trwchus a’r ffenestr fach ddofn, ac yma fe’i gwelir ar ei symlaf a’i mwyaf difrifol.",
        "Mae’r presbyteri, lle canai’r mynaich eu gwasanaethau, yn dal i sefyll, gyda’r tŵr canol a’r transept deheuol. Felly hefyd gorff yr eglwys a’i eil ogleddol, a ailgodwyd. Mae’r transept gogleddol a’r capeli a fu unwaith bob ochr i’r presbyteri wedi mynd.[[cite:d1s-coflein-ewenny]]",
        "## Muriau a phyrth",
        "Yr hyn sy’n gwneud i Ewenni sefyll allan yw ei amddiffynfeydd. Mae Cadw yn ei alw’n anheddiad crefyddol anarferol o ryfelgar, gyda muriau a phyrth cryfion y gellir eu gweld heddiw.[[cite:d1s-cadw-ewenny]] Roedd yr eglwys ac adeiladau’r mynaich o fewn clostir muriog tua 173 metr o hyd a 118 metr o led.[[cite:d1s-coflein-ewenny]]",
        "Does neb yn gwybod i sicrwydd pam roedd angen y fath furiau ar dŷ mor fach. Mae Cadw yn gofyn ai er mwyn eu dangos yn fwy nag i amddiffyn y codwyd hwy.[[cite:d1s-cadw-ewenny]] Mae rhannau o fur y clostir yn adfeilion erbyn hyn, ond mae digon yn sefyll i ddangos sut yr edrychai’r priordy dros yr afon gynt.[[cite:d1s-coflein-ewenny]]",
        "## Capeli’r priordy",
        "Roedd y priordy’n gofalu am gapeli yn y pentrefi o’i gwmpas. Yn Wig, yn y Fro, rhoddwyd eglwys fach a ddechreuodd ddechrau’r 12fed ganrif i Briordy Ewenni ddiwedd y 12fed ganrif, ar yr amod y cynhelid gwasanaethau yno deirgwaith yr wythnos.[[cite:g71-cadw-wick-church]] Mae ganddi o hyd ddrws deheuol Normanaidd, bwa cangell crwn Normanaidd a bedyddfaen twba Normanaidd ag addurn rhaff.[[cite:g71-cadw-wick-church]]",
        "## Wedi’r mynaich",
        "Arhosodd arglwyddiaeth Ogwr gyda theulu Londres a’u hetifeddion tan 1298, pan briododd Maud de Chaworth â Harri o Lancaster. Aeth gyda Dugiaeth Lancaster nes i’r goron ei chymryd yn 1399.[[cite:g08-coflein-ogmorecastle]] Gadawyd y castell ei hun rhwng y 1530au a 1631, ond bu ei Lys yn cael ei ddefnyddio tan 1803.[[cite:g08-coflein-ogmorecastle]]",
        "Saif y tŷ wrth ymyl yr eglwys ar ran o safle adeiladau’r mynaich, ac mae peth o’r muriau canoloesol wedi’u cynnwys ynddo.[[cite:d1s-coflein-ewenny]] Cartref preifat ydyw, nid yng ngofal Cadw, a gofynnir i ymwelwyr barchu preifatrwydd y bobl sy’n byw yno.[[cite:d1s-cadw-ewenny]]",
        "Cafodd Ewenni fywyd hir a phrysur. Mae corff Normanaidd yr eglwys yn dal yn eglwys y plwyf, felly mae pobl yn dal i ddod yma i addoli bron naw can mlynedd ar ôl sefydlu’r priordy.[[cite:d1s-cadw-ewenny]]",
        "## Ymweld",
        "Mae eglwys y priordy yn un o leoedd Cadw i ymweld â hwy, ac mae ei thudalen yn rhoi’r manylion. Saif Castell Ogwr, castell yr un arglwyddi, ychydig i’r gorllewin, ar yr Ewenni ychydig cyn iddi ymuno â’r Ogwr.[[cite:d1s-cadw-ewenny,g08-blb-ogmore]]",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
    ])


# ---------------------------------------------------------------- St Dogmaels Abbey
