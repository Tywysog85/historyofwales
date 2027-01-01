"""Llangennith Priory and St Cenydd's church, Llangennith (Llangynydd) in Gower: the ten-minute page, one of the abbeys
(Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as
src/place_long.py; the place id is "llangennith-priory" (a new place: its line in src/places2.py, its card and its
picture are added by the coordinator). The saint has his own page, person-cennydd.html, and the carved stones of the
parish are told on place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html; this page tells the clas of
Cenydd, the alien priory of St Taurin and the church that stands today.

New sources, prefix lgp- (read 1 Jan 2027): Monastic Wales, site 7 (Llangennith) with its event records 39, 40, 44,
302, 303, 304, 305, 463, 577 and 678; Cadw's listed-building report 11527 (Church of St Cenydd, Grade II*); Brut y
Tywysogion, the years 986–988 (trans. John Williams ab Ithel, 1860, on Mary Jones's Celtic Literature Collective).
Earlier keys reused: g62-lbs-cenydd, g62-gowerma-llangennith, m123-cadw-gm621, m123-lewis-llangennith, cf-rdyf-lloyd-v2,
cb05-lloyd-gower, b3f-lloyd-1136, cb05-brut-1215, cb05-brut-1217, cb05-cartae-1322,
sp-saints-of-gower-and-glamorgan-add-rhidian, f21b-lbs-gildas.
Middle way: the burning of the church in AD 986 is told as Cadw, the Gower Ministry Area and the Iolo Manuscripts (by way
of the Lives of the British Saints) tell it; the Brut of the princes itself names Anglesey for 986 and the great churches
of the south for 987, and is given beside it as the record of those years. The founding gift to St Taurin is credited to
Earl Henry of Warwick as Cadw and Monastic Wales credit it (Lewis, after Tanner, named Roger). The end of the priory
follows Monastic Wales (surrendered 16 March 1441, granted to All Souls in 1442), with Cadw's note that the cell was
suppressed in 1414 (Henry V's seizure of the alien priories) beside it."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_CADW_BY = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_CADW_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="

CITES["lgp-mw-site"] = src(
    "Monastic Wales: Llangennith", "Monastic Wales: Llangynydd",
    "Site details: Llangennith (Priory), also known as Llangenydd, Benedictine",
    _MW_BY[0], _MW_BY[1],
    "Llangennith was an alien priory dependent on the Norman abbey of St Taurinus, Evreux; it was never raised to conventual "
    "status and remained a small cell manned by a few monks. The parish church of St Cenydd now occupies the former priory "
    "site and was probably the monks’ chapel; the earliest surviving fabric is of the twelfth century and includes the east "
    "wall of the tower, most of the rest of the thirteenth and fourteenth centuries. Dedicated to St Cenydd; medieval diocese "
    "of St David’s; mother-house St Taurinus, Evreux, Normandy; lordship at foundation Glamorgan; owned by the "
    "Representative Body of the Church in Wales.",
    "Priordy estron oedd Llangynydd, yn dibynnu ar abaty Normanaidd Sant Taurin, Évreux; ni chafodd erioed statws "
    "cwfaint llawn a pharhaodd yn gell fechan gydag ychydig fynaich. Saif eglwys blwyf Sant Cenydd ar hen safle’r priordy ac "
    "roedd yn gapel i’r mynaich yn ôl pob tebyg; mae’r gwaith cynharaf sydd wedi goroesi o’r ddeuddegfed ganrif ac yn "
    "cynnwys mur dwyreiniol y tŵr, a’r rhan fwyaf o’r gweddill o’r drydedd a’r bedwaredd ganrif ar ddeg. Cysegrwyd i Sant "
    "Cenydd; esgobaeth ganoloesol Tyddewi; mam-dŷ Sant Taurin, Évreux, Normandi; yn eiddo i Gorff Cynrychiadol yr Eglwys yng "
    "Nghymru.",
    url=_MW + "site/7")

CITES["lgp-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu",
    "Event detail for site: Llangennith, pre 1123: Foundation; 1195: Confirmation",
    _MW_BY[0], _MW_BY[1],
    "Llangennith was an alien priory established before 1123, when the church of St Cenydd was granted to the monks of St "
    "Taurinus, Normandy. The foundation is traditionally attributed to Earl Henry (Beaumont) of Warwick (died 1119); if he "
    "was the founder, the date lies between 1107, when Henry obtained the lordship of Gower from Henry I, and 1118, when he "
    "left England for the last time (event 39). Richard I (1189–99) confirmed all the priory’s previous grants, 1195 "
    "(event 577).",
    "Sefydlwyd Llangynydd yn briordy estron cyn 1123, pan roddwyd eglwys Sant Cenydd i fynaich Sant Taurin, Normandi. "
    "Priodolir y sefydlu yn draddodiadol i’r Iarll Henry (Beaumont) o Warwick (m. 1119); os ef oedd y sylfaenydd, mae’r "
    "dyddiad rhwng 1107, pan gafodd Henry arglwyddiaeth Gŵyr gan Harri I, a 1118, pan adawodd Loegr am y tro olaf "
    "(digwyddiad 39). Cadarnhaodd Rhisiart I (1189–99) holl roddion blaenorol y priordy, 1195 (digwyddiad 577).",
    url=_MW + "event/39")

CITES["lgp-mw-monks"] = src(
    "Monastic Wales: the monks and their lands", "Monastic Wales: y mynaich a’u tiroedd",
    "Event detail for site: Llangennith, 1218: Size of community; 1291: Wealth",
    _MW_BY[0], _MW_BY[1],
    "About 1218 there were two or three monks at Llangennith; according to Gerald of Wales this was a flagrant breach of "
    "the rules of the Third Lateran Council of 1179 (event 303). According to Pope Nicholas IV’s Taxatio Ecclesiastica of "
    "1291, Llangennith’s temporalities were assessed at £4 16s and the community had 120 acres of arable land and six cows "
    "(event 304).",
    "Tua 1218 roedd dau neu dri mynach yn Llangynydd; yn ôl Gerallt Gymro roedd hyn yn torri rheolau Trydydd Cyngor "
    "Lateran 1179 yn amlwg (digwyddiad 303). Yn ôl Taxatio Ecclesiastica y Pab Nicholas IV yn 1291, prisiwyd eiddo "
    "tymhorol Llangynydd yn £4 16s, ac roedd gan y gymuned 120 erw o dir âr a chwe buwch (digwyddiad 304).",
    url=_MW + "event/304")

CITES["lgp-mw-custody"] = src(
    "Monastic Wales: an alien priory in time of war", "Monastic Wales: priordy estron adeg rhyfel",
    "Event detail for site: Llangennith, 1295x1360: Custody; 1377: Poll tax; 1413x1421: Custody; c. 1434: Custody",
    _MW_BY[0], _MW_BY[1],
    "Following the outbreak of war with France, Llangennith was periodically taken into royal custody, with severe "
    "consequences, financial pressure and reduced numbers (event 302). In 1377 only the prior is listed on the poll tax "
    "return (event 463). The house was seized again during Henry V’s reign and taken into royal custody (event 305). By "
    "1434 its links with St Taurinus had been severed and its property was in the hands of lay farmers (event 678).",
    "Wedi dechrau’r rhyfel â Ffrainc, cymerwyd Llangynydd i ddwylo’r brenin o dro i dro, gyda chanlyniadau difrifol, "
    "pwysau ariannol a llai o fynaich (digwyddiad 302). Yn 1377 dim ond y prior a restrir ar gofrestr treth y pen "
    "(digwyddiad 463). Cipiwyd y tŷ eto yn nheyrnasiad Harri V a’i gymryd i ofal y brenin (digwyddiad 305). Erbyn 1434 "
    "roedd ei gysylltiad â Sant Taurin wedi’i dorri ac roedd ei eiddo yn nwylo ffermwyr lleyg (digwyddiad 678).",
    url=_MW + "event/302")

CITES["lgp-mw-allsouls"] = src(
    "Monastic Wales: All Souls College", "Monastic Wales: Coleg All Souls",
    "Event detail for site: Llangennith, 1441: Dissolution; 1442: Post monastic ownership",
    _MW_BY[0], _MW_BY[1],
    "On 16 March 1441 Archbishop Chichele and his colleagues surrendered the house to Henry VI; two days later the king "
    "granted Llangennith and St Clears to Chichele, who later returned them to the king (event 40). On 5 February 1442 "
    "Chichele and his colleagues granted Llangennith and St Clears to the king, who granted them in April to the warden "
    "and college of All Souls, Oxford (event 44).",
    "Ar 16 Mawrth 1441 ildiodd yr Archesgob Chichele a’i gydweithwyr y tŷ i Harri VI; ddeuddydd yn ddiweddarach rhoddodd y "
    "brenin Langynydd a Sanclêr i Chichele, a’u rhoddodd yn ôl i’r brenin wedyn (digwyddiad 40). Ar 5 Chwefror 1442 "
    "rhoddodd Chichele a’i gydweithwyr Langynydd a Sanclêr i’r brenin, a’u rhoddodd ym mis Ebrill i warden a choleg All "
    "Souls, Rhydychen (digwyddiad 44).",
    url=_MW + "event/44")

CITES["lgp-cadw-church"] = src(
    "Cadw, listed building 11527", "Cadw, adeilad rhestredig 11527",
    "Church of St Cenydd, Llangennith (listed building 11527, Grade II*): full report",
    _CADW_BY[0], _CADW_BY[1],
    "A twelfth-century church dedicated to St Cenydd, reputedly at his burial place; the circular form of the churchyard "
    "implies a church site of very early origins; an early church here is thought to have been destroyed by Danes in AD 986. "
    "Early in the twelfth century the church with some land was granted by Henry de Beaumont, earl of Warwick, to the "
    "Benedictine abbey of St Taurin, Evreux, to establish a cell of the abbey at Llangennith; this part of the village is "
    "known as ‘Priorstown’; the abbey probably rebuilt the church. Church and cell, since called a college, were distinct, "
    "with both a prior and an incumbent; the college was suppressed in 1414; the church was later granted to All Souls "
    "College, Oxford, and remained so until bought by Major Penrice in 1838, whose nephew gave it to the parish in 1883. The "
    "north tower was added to the twelfth-century church, with a round-headed archway facing east, original thirteenth-"
    "century lancets and a pointed doorway to the nave; the chancel east window is fourteenth-century Decorated. Restored "
    "to the design of John B. Fowler in 1881–4 (contractors Rosser of Reynoldston): tower repaired, nave floor raised about "
    "1.2 metres, monuments repositioned, roofs rebuilt. ‘A large church by Gower standards’, the dominant feature the tower "
    "to the north with a saddleback roof, battlemented parapets on billet corbels and a loophole-like window reopened in "
    "1882. Square scalloped font with recorded medieval stencilling; the relocated effigy of a knight of the de la Mare "
    "family near the north door; a monument to Richard Portney (1714), rector, and Catherine his wife, erected by their "
    "daughter in 1725. To the south is the site of the ancient College of Llangennith. Listed II* as an important collegiate "
    "church with an exceptionally fine tower.",
    "Eglwys o’r ddeuddegfed ganrif wedi’i chysegru i Sant Cenydd, yn ôl traddodiad ar fan ei gladdu; mae ffurf gron y "
    "fynwent yn awgrymu safle eglwys o darddiad cynnar iawn; credir i eglwys gynnar yma gael ei dinistrio gan y Daniaid yn "
    "986 OC. Ar ddechrau’r ddeuddegfed ganrif rhoddwyd yr eglwys a pheth tir gan Henry de Beaumont, iarll Warwick, i abaty "
    "Benedictaidd Sant Taurin, Évreux, i sefydlu cell o’r abaty yn Llangynydd; gelwir y rhan hon o’r pentref yn "
    "‘Priorstown’; ailgododd yr abaty’r eglwys yn ôl pob tebyg. Roedd yr eglwys a’r gell, a elwid wedyn yn goleg, ar "
    "wahân, gyda phrior a pherson; diddymwyd y coleg yn 1414; rhoddwyd yr eglwys wedyn i Goleg All Souls, Rhydychen, a "
    "bu felly hyd nes i’r Uwchgapten Penrice ei phrynu yn 1838, a rhoddodd ei nai hi i’r plwyf yn 1883. Ychwanegwyd y tŵr "
    "gogleddol at eglwys y ddeuddegfed ganrif, gyda bwa crwn yn wynebu’r dwyrain, ffenestri meinion gwreiddiol o’r drydedd "
    "ganrif ar ddeg a drws pigfain i gorff yr eglwys; mae ffenestr ddwyreiniol y gangell yn Addurnedig o’r bedwaredd ganrif "
    "ar ddeg. Adferwyd i gynllun John B. Fowler yn 1881–4: trwsio’r tŵr, codi llawr corff yr eglwys tua 1.2 metr, symud y "
    "cofebion, ailgodi’r toeau. ‘Eglwys fawr yn ôl safonau Gŵyr’, a’r tŵr i’r gogledd â tho talcen, canllawiau "
    "bylchog ar gorbelau biled a ffenestr fel saethdwll a ailagorwyd yn 1882. Bedyddfaen sgwâr â rhychau oddi tano, gydag "
    "olion stensil canoloesol; delw marchog o deulu de la Mare ger y drws gogleddol; cofeb i Richard Portney (1714), "
    "rheithor, a Catherine ei wraig, a godwyd gan eu merch yn 1725. I’r de mae safle hen Goleg Llangynydd. Rhestrwyd yn "
    "II* fel eglwys golegol bwysig â thŵr eithriadol o gain.",
    url=_CADW_LB + "11527")

CITES["lgp-brut-986"] = src(
    "Brut y Tywysogion, 986–988", "Brut y Tywysogion, 986–988",
    "Brut y Tywysogion, or The Chronicle of the Princes, the years 986 to 988",
    "trans. John Williams ab Ithel, Rolls Series, 1860; text on Mary Jones’s Celtic Literature Collective",
    "cyf. John Williams ab Ithel, Rolls Series, 1860; testun ar Celtic Literature Collective Mary Jones",
    "986: Godfrey, son of Harold, with the black host, devastated the isle of Mona; two thousand men were blinded, and the "
    "remainder Maredudd son of Owain took with him to Ceredigion and Dyfed. 987: ‘the Pagans devastated Llanbadarn, and "
    "Menevia, and Llanilltud, and Llangarvan, and Llandydoch.’ 988: Maredudd son of Owain paid to the black Pagans a "
    "tribute of a penny for each person.",
    "986: anrheithiodd Godfrey fab Harald, gyda’r llu du, ynys Môn; dallwyd dwy fil o wŷr, ac aeth Maredudd fab Owain â’r "
    "gweddill gydag ef i Geredigion a Dyfed. 987: anrheithiodd y Paganiaid Lanbadarn, Mynyw, Llanilltud, Llancarfan a "
    "Llandudoch. 988: talodd Maredudd fab Owain i’r Paganiaid duon deyrnged o geiniog am bob person.",
    url="https://maryjones.us/ctexts/brut_y_tywysogion.html")


LONG["llangennith-priory"] = dict(
    en=[
        "At the western end of Gower, at the south-western foot of Llanmadoc Hill and a short walk from the sands of Rhossili "
        "Bay, the village of Llangennith gathers round the church of Saint Cenydd, the largest church in Gower. Here, in the sixth "
        "century, the hermit saint Cenydd made his llan, and the round line of his first enclosure can still be traced in the "
        "churchyard. Raiders from the sea burned it in AD 986. In the twelfth century the lord of Gower gave the church to "
        "the monks of St Taurin at Évreux in Normandy, who kept a little priory here for three hundred years, until the "
        "king took it and gave it to All Souls College at Oxford in 1442.[[cite:m123-lewis-llangennith,g62-gowerma-llangennith,lgp-cadw-church,lgp-mw-site,lgp-mw-allsouls]]",
        "|| Cymraeg name | Llangynydd; the church of Sant Cenydd[[cite:lgp-mw-site,m123-lewis-llangennith]]",
        "|| Founded | The llan of Saint Cenydd, sixth century; the priory before 1123[[cite:g62-gowerma-llangennith,lgp-mw-found]]",
        "|| Order | Benedictine monks of the abbey of St Taurin, Évreux[[cite:lgp-mw-site,lgp-cadw-church]]",
        "|| Closed | Surrendered 16 March 1441; given to All Souls College, Oxford, in 1442[[cite:lgp-mw-allsouls]]",
        "|| Today | St Cenydd’s parish church, Grade II*, the largest church in Gower[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "## Cenydd, the Saint of Gower",
        "Cenydd, Cennydd in many books, is the saint of Gower. His Life was found in Wales about 1320 by John of Tynemouth, "
        "in a single worn copy, and it passed into John Capgrave’s great collection of the lives of the saints. It tells "
        "that he was the son of Dihoc, a prince of Brittany, born at Aber Llychwr, Loughor, while his father was a guest at "
        "King Arthur’s Christmas court in Gower. The child was born lame. Laid in a cradle of woven willow on the stream, he "
        "was carried by the Llwchwr out to sea and cast up on Worm’s Head, at the tip of the peninsula, where seagulls made "
        "him a bed of their feathers and sheltered him with their wings, and an angel fed him from a bell shaped like a "
        "breast.[[cite:g62-lbs-cenydd]]",
        "He grew up to live as a hermit in a hut of woven osiers, and Morgan, prince of Glamorgan, granted him land for ever. "
        "David, Teilo and Padarn came to him as his guests on their way to the synod at Llanddewi Brefi, and David healed his "
        "leg, but Cenydd asked God to leave him as he had been born, and it was drawn up again as before. The Life gives 1 "
        "August as the day of his death.[[cite:g62-lbs-cenydd]] At Llangennith his Mabsant falls on 5 July, and the village "
        "still marks it by flying the figure of a gull from the church tower, for the birds that cared for him.[[cite:g62-gowerma-llangennith]]",
        "-> person-cennydd.html | Saint Cennydd",
        "## Côr Cennydd, the Clas of Gower",
        "The Welsh genealogies give another line to the saint. They make Cenydd one of the five children of Gildas, with "
        "Gwynog, Nwython, Maidoc and Dolgan.[[cite:f21b-lbs-gildas]] The Iolo Manuscripts say that he was married and the "
        "father of Saint Ffili, who gave his name to Caerphilly; that he was a member of the colleges of Illtud and Cadog; "
        "and that David set him over his foundation in Gower, where he founded Llangenydd, and a choir, a côr, of holy men at "
        "Senghenydd.[[cite:g62-lbs-cenydd]] The same tradition names Rhidian, held to be the patron of Llanrhidian on the "
        "northern shore of Gower, as a member of Côr Cenydd at Llangenydd.[[cite:sp-saints-of-gower-and-glamorgan-add-rhidian]] Such a community of clergy round the "
        "grave of its founder was what the Cymry (the Welsh) called a clas, and Cadw counts the church as standing, by tradition, on the "
        "saint’s own burial place.[[cite:lgp-cadw-church]]",
        "The ground itself keeps the memory of that first llan. Cadw writes that the round form of the churchyard points to a "
        "church site of very early origins, and the Gower Ministry Area notes that the circle of the first enclosure can still "
        "be traced around the churchyard of today.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] Samuel Lewis wrote in "
        "1834 that the glebe house stood on the site of the ancient residence of Saint Cenydd and was still called the "
        "College, and that on Burry Holms, the tidal island off this coast, stood the remains of an ancient chapel that had "
        "belonged to the church.[[cite:m123-lewis-llangennith]] The saint’s church was still a place of prayer when "
        "Caradog, the harper of Rhys ap Tewdwr, who gave up the court for the religious life, came to live as a hermit at the "
        "church of Saint Cenydd in Gower before he went on to St Davids and Rhos.[[cite:cf-rdyf-lloyd-v2]]",
        "-> place-haverfordwest-priory.html | Haverfordwest Priory, founded in the land where Caradog ended his days",
        "## The Raiders of AD 986",
        "The tenth century was an age of fire along the coasts of Wales. Brut y Tywysogion, the chronicle of the princes, "
        "records that in 986 Godfrey son of Harold came with the black host and laid waste Anglesey, and that in the next "
        "year the Pagans destroyed Llanbadarn, St Davids, Llanilltud, Llancarfan and Llandudoch, five of the great churches "
        "of the south. In 988 Maredudd ab Owain, king of Deheubarth, paid the black "
        "Pagans a tribute of a penny for every person.[[cite:lgp-brut-986]]",
        "Gower’s own memory places the blow on Llangennith. The Iolo Manuscripts record that in 986 the Black Danes burned "
        "Côr Cennydd, and Cadw gives the same year for the destruction of the early church by the Danes.[[cite:g62-lbs-cenydd,lgp-cadw-church]] "
        "The hermitage on Burry Holms, linked with the saint, fell in the same raid.[[cite:g62-gowerma-llangennith]] Yet the "
        "clas rose again. A carved slab of the early church, of sandstone covered from edge to edge with "
        "knotwork, was cut late in the ninth century or early in the tenth, and it survived to be found in the "
        "church during its restoration in the 1880s.[[cite:m123-cadw-gm621]]",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain, king of Deheubarth",
        "## Gower Comes to the Earls of Warwick",
        "Gower, Gŵyr in Cymraeg (Welsh), the land between the rivers Llwchwr and Tawe, was a Welsh commote. In the first years of the twelfth century it was held by Hywel ap Goronwy, and on his death Henry I gave "
        "it to his friend Earl Henry of Warwick, who made the centre of his lordship at the mouth of the Tawe and so founded "
        "Swansea. English settlers followed, and the southern, peninsular half of the commote soon lost its Welsh character, "
        "while the hill country to the north kept it; so there grew up the line between Welsh Gower and English Gower that "
        "lasted into modern times.[[cite:cb05-lloyd-gower]] Monastic Wales dates the earl’s lordship of Gower from "
        "1107.[[cite:lgp-mw-found]]",
        "The new lords brought their own monks. Early in the twelfth century, Cadw records, Henry de Beaumont, earl of "
        "Warwick, gave the church of Llangennith with some land to the Benedictine abbey of St Taurin at Évreux, to set up a "
        "cell of the abbey here.[[cite:lgp-cadw-church]] Monastic Wales records the grant as made before 1123, and the gift "
        "as Earl Henry’s, between 1107, when he received Gower, and 1118, when he left England for the last time; he died in "
        "1119.[[cite:lgp-mw-found]] Samuel Lewis, following Bishop Tanner, gave the founder as Roger de Beaumont, earl of "
        "Warwick, Henry’s son.[[cite:m123-lewis-llangennith,cb05-lloyd-gower]]",
        "## The Monks of St Taurin",
        "So the old clas became an alien priory, a small dependent cell of a French abbey, never raised to the full status of "
        "a convent. Cadw records that the part of the village by the church is still known as Priorstown, and that the monks "
        "of Évreux rebuilt the church. Church and cell stayed distinct, with a prior for the monks and a parish "
        "priest for the people.[[cite:lgp-mw-site,lgp-cadw-church]] In 1195 Richard I confirmed all the grants the priory had "
        "received.[[cite:lgp-mw-found]] It was always a tiny house. About 1218 there were only two or three monks, and Gerald "
        "of Wales, archdeacon of Brecon, complained that so small a cell broke the rules laid down by the Third Lateran Council "
        "of 1179.[[cite:lgp-mw-monks]]",
        "The pope’s Taxatio of 1291 shows the priory’s farm. Its estates were valued at £4 16s a year, and the monks held 120 "
        "acres of arable land and six cows.[[cite:lgp-mw-monks]] Their church was built of the stones of the country and of "
        "far places: local Old Red Sandstone, Pennant sandstone from Carmarthenshire and oolitic limestone from Dundry, south "
        "of Bristol, for the carved work of the windows. A cloister ran along the south wall of the church, and it could "
        "still be seen in the garden of College House as late as the 1920s.[[cite:g62-gowerma-llangennith]]",
        "## The Welsh Take Back Gower",
        "The Cymry never gave Gower up for lost. On New Year’s Day 1136, soon after the death of Henry I, Hywel ap Maredudd "
        "led the men of Brycheiniog down on the plains of Gower and beat the Norman and English settlers somewhere between "
        "Loughor and Swansea, and some five hundred of the enemy fell. It was the Welsh people’s first taste of victory "
        "in those years, and the signal for a rising throughout the south.[[cite:b3f-lloyd-1136]] In 1189 the Lord Rhys overran "
        "Rhos, Penfro, Gower and Carnwyllion in one great raid on the foreign settlements of the south.[[cite:cf-rdyf-lloyd-v2]]",
        "In 1215 the young Rhys, grandson of the Lord Rhys, took Loughor and Oystermouth, and by the end of three days, the "
        "Brut says, he had reduced all the castles of Gower and returned home ‘happy and victorious’.[[cite:cb05-brut-1215]] "
        "Two years later his uncle Rhys Gryg destroyed all the castles of Gower and their strength, drove out the English "
        "settlers and placed Welshmen to dwell in the lands.[[cite:cb05-brut-1217]] For a few years the whole of Gower, "
        "Llangennith with it, was Welsh again, and the Welsh name of the village, Llangynydd, the church of Cenydd, has never "
        "been lost.",
        "-> battle-llwchwr.html | The battle of Gower, 1136",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## An Alien Priory and All Souls College",
        "When the kings of England went to war with France, the little French cell on the edge of Gower paid the price. From "
        "the 1290s Llangennith was taken into the king’s hands again and again, and Monastic Wales records that these seizures "
        "brought financial pressure and fewer monks.[[cite:lgp-mw-custody]] In 1322 Edward II licensed Hugh Despenser the "
        "younger to hand over the castles and manors of Swansea, Oystermouth, Pennard, Loughor and Kilvey, with the priory of "
        "Llangenydd in Gower, to the king’s niece Elizabeth de Burgh, in exchange for Usk and other manors.[[cite:cb05-cartae-1322]]",
        "By 1377 only the prior himself appears on the king’s poll-tax roll.[[cite:lgp-mw-custody]] Under Henry V the house "
        "was seized once more, and Cadw gives 1414 as the year the college was suppressed; by 1434 its link with St Taurin "
        "had been cut, and its lands were let to lay farmers.[[cite:lgp-mw-custody,lgp-cadw-church]]",
        "-> place-usk-priory.html | Usk Priory, whose lordship was exchanged for Gower in 1322",
        "The end came by way of a college at Oxford. On 16 March 1441 Henry Chichele, archbishop of Canterbury, and his colleagues surrendered Llangennith to Henry VI, and two days "
        "later the king granted it, with St Clears in Carmarthenshire, to the archbishop. On 5 February 1442 Chichele gave "
        "both back to the king, who in April granted them to the warden and college of All Souls.[[cite:lgp-mw-allsouls]]",
        "The college held the living of Llangennith for almost four hundred years. Cadw records that it remained with All "
        "Souls until it was bought by Major Penrice in 1838, and that his nephew gave it to the parish in 1883.[[cite:lgp-cadw-church]] "
        "The name of the monks’ house lived on in the village: Cadw marks the site of the ancient College of Llangennith to "
        "the south of the church, and College House stands there still.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "-> town-st-clears.html | St Clears, the other alien priory given to All Souls",
        "## The Church of St Cenydd",
        "Cadw calls St Cenydd’s a large church by Gower standards, and the Gower Ministry Area the largest church in the "
        "peninsula. It is a church of the twelfth century, with a long nave and chancel and a porch on the north, and its "
        "great feature is the tower set against the north side of the nave: three storeys under a saddleback roof, with "
        "battlemented parapets on billet corbels. The tower keeps its thirteenth-century lancet windows and, on its east "
        "face, a round-headed Norman archway, now blocked, that served either as the main door of the church "
        "or as the way into the priory.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "The east window of the chancel, of three cusped lights, is of the fourteenth century. The whole church was "
        "restored in 1881–4 to the design of John Bacon Fowler, with Rosser of Reynoldston as builders, and it was consecrated "
        "again in 1884. To beat the damp the floor of the nave was raised about four feet, so that the tops of the old "
        "doorways that led out to the cloister now show as low niches in the south wall.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] "
        "The square font by the north door is scalloped beneath and carved of Dundry stone, and medieval stencilling has been "
        "recorded on it. Cadw listed the church at Grade II* as an important collegiate church with an exceptionally fine "
        "tower.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "## The Stone of Cenydd and the Knight",
        "The great treasure of the church is the stone that Llangennith called for centuries the tombstone of Saint Cenydd. It "
        "is a slab of Pennant sandstone about four feet high, its face covered with a continuous knotwork of twenty-two "
        "strands, and Cadw dates it to the late ninth or early tenth century, a piece of a disc-headed cross. Found when the "
        "church was restored in the 1880s, it stood in the vestry until 2008, when it was set in a restored niche of the "
        "medieval church at the south end of the chancel arch, facing down the nave.[[cite:m123-cadw-gm621,g62-gowerma-llangennith]]",
        "Inside the north door lies the battered effigy of a knight in armour, of the fourteenth century and carved of Dundry "
        "stone. Cadw gives it to the de la Mare family, landholders in Gower, and the village knows it as the ‘Dolly Mare’.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] "
        "The east window, glazed in 1945, shows the risen Christ with Saint Cenydd and Saint David on either side, the two "
        "saints whom the Life brings together as host and guest. The lychgate, given in 1903, is the only one in Gower, and its "
        "carvings of the saint’s life were made by William Melling, who lived in the village.[[cite:g62-gowerma-llangennith]] "
        "In the churchyard lies Phil Tanner, the Gower folk singer, who died in 1950.[[cite:g62-gowerma-llangennith]]",
        "-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | The early crosses of Llangennith, Llanmadoc and Llangyfelach",
        "The church of Llangennith has lived four lives. It began as the llan of Cenydd, the saint carried by the tide to "
        "Worm’s Head, and grew into a clas of Welsh clergy round his grave. It was burned by the raiders of AD 986 and rose "
        "again, and it passed to the French monks of Évreux and then to the scholars of All Souls. Through all of them it "
        "kept the name of its founder. Today it is the largest church in Gower, with a Norman tower, a knight of the de la "
        "Mares and the carved stone long called the grave of Cenydd, and every July the village raises a gull above it in "
        "honour of the saint.[[cite:g62-gowerma-llangennith,lgp-cadw-church,lgp-mw-allsouls,g62-lbs-cenydd]]",
        "-> person-cennydd.html | Saint Cennydd",
        "-> person-saints-of-gower-and-glamorgan.html | The saints of Gower and Glamorgan",
        "-> person-gildas.html | Gildas",
        "-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | Early crosses of Llangennith",
        "-> town-rhossili.html | Rhossili",
        "-> town-loughor.html | Loughor, where Cenydd was born",
        "-> town-swansea.html | Swansea",
        "-> battle-llwchwr.html | The battle of Gower, 1136",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain",
        "-> place-haverfordwest-priory.html | Haverfordwest Priory",
        "-> place-usk-priory.html | Usk Priory",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Ym mhen gorllewinol Gŵyr, wrth droed de-orllewinol Bryn Llanmadog a thaith gerdded fer o draethau Bae Rhosili, mae "
        "pentref Llangynydd yn ymgasglu o amgylch eglwys Sant Cenydd, yr eglwys fwyaf yng Ngŵyr. Yma, yn y chweched ganrif, y "
        "gwnaeth y sant meudwy Cenydd ei lan, a gellir olrhain llinell gron ei gae cyntaf yn y fynwent o hyd. Llosgwyd hi "
        "gan ysbeilwyr o’r môr yn 986 OC. Yn y ddeuddegfed ganrif rhoddodd arglwydd Gŵyr yr eglwys i fynaich Sant Taurin yn "
        "Évreux yn Normandi, a gadwodd briordy bychan yma am dri chan mlynedd, hyd nes i’r brenin ei gymryd a’i roi i Goleg "
        "All Souls yn Rhydychen yn 1442.[[cite:m123-lewis-llangennith,g62-gowerma-llangennith,lgp-cadw-church,lgp-mw-site,lgp-mw-allsouls]]",
        "|| Enw Saesneg | Llangennith Priory; St Cenydd’s Church[[cite:lgp-mw-site,lgp-cadw-church]]",
        "|| Sefydlwyd | Llan Sant Cenydd, y chweched ganrif; y priordy cyn 1123[[cite:g62-gowerma-llangennith,lgp-mw-found]]",
        "|| Urdd | Mynaich Benedictaidd abaty Sant Taurin, Évreux[[cite:lgp-mw-site,lgp-cadw-church]]",
        "|| Caewyd | Ei ildio 16 Mawrth 1441; ei roi i Goleg All Souls, Rhydychen, yn 1442[[cite:lgp-mw-allsouls]]",
        "|| Heddiw | Eglwys blwyf Sant Cenydd, Gradd II*, yr eglwys fwyaf yng Ngŵyr[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "## Cenydd, Sant Gŵyr",
        "Cenydd, Cennydd mewn llawer llyfr, yw sant Gŵyr. Cafwyd ei Fuchedd yng Nghymru tua 1320 gan John o Tynemouth, mewn "
        "un copi treuliedig, ac aeth i gasgliad mawr John Capgrave o fucheddau’r saint. Dywed mai mab Dihoc, tywysog o "
        "Lydaw, ydoedd, a aned yn Aber Llychwr, Casllwchwr, tra oedd ei dad yn westai yn llys Nadolig y Brenin Arthur yng "
        "Ngŵyr. Ganed y plentyn yn gloff. Wedi’i osod mewn crud o helyg wedi’u plethu ar y nant, cariwyd ef gan Lwchwr allan i’r "
        "môr a’i fwrw i’r lan ar Ben Pyrod, ar flaen y penrhyn, lle gwnaeth gwylanod wely iddo o’u plu a’i gysgodi â’u "
        "hadenydd, a bwydodd angel ef o gloch ar lun bron.[[cite:g62-lbs-cenydd]]",
        "Tyfodd i fyw’n feudwy mewn cwt o wiail wedi’u plethu, a rhoddodd Morgan, tywysog Morgannwg, dir iddo am byth. Daeth "
        "Dewi, Teilo a Phadarn ato’n westeion ar eu ffordd i’r senedd yn Llanddewi Brefi, ac iachaodd Dewi ei goes, ond "
        "gofynnodd Cenydd i Dduw ei adael fel y’i ganed, a thynnwyd hi i fyny eto fel cynt. Mae’r Fuchedd yn rhoi 1 Awst fel "
        "dydd ei farw.[[cite:g62-lbs-cenydd]] Yn Llangynydd mae ei Fabsant ar 5 Gorffennaf, ac mae’r pentref yn dal i’w nodi "
        "drwy godi ffigur gwylan ar dŵr yr eglwys, er cof am yr adar a ofalodd amdano.[[cite:g62-gowerma-llangennith]]",
        "-> person-cennydd.html | Sant Cennydd",
        "## Côr Cennydd, Clas Gŵyr",
        "Mae achau Cymru’n rhoi llinach arall i’r sant. Gwnânt Genydd yn un o bump o blant Gildas, gyda Gwynog, Nwython, "
        "Maidoc a Dolgan.[[cite:f21b-lbs-gildas]] Dywed Llawysgrifau Iolo ei fod yn ŵr priod ac yn dad i Sant Ffili, a roddodd "
        "ei enw i Gaerffili; ei fod yn aelod o golegau Illtud a Chadog; ac i Ddewi ei osod yn ben ar ei sefydliad yng "
        "Ngŵyr, lle sefydlodd Langenydd, a chôr o wŷr sanctaidd yn Senghennydd.[[cite:g62-lbs-cenydd]] Mae’r un traddodiad yn "
        "enwi Rhidian, a gyfrifir yn nawddsant Llanrhidian ar lan ogleddol Gŵyr, yn aelod o Gôr Cenydd yn Llangenydd.[[cite:sp-saints-of-gower-and-glamorgan-add-rhidian]] "
        "Cymuned o glerigwyr o amgylch bedd ei sylfaenydd oedd yr hyn a alwai’r Cymry’n glas, ac mae Cadw yn cyfrif bod yr "
        "eglwys, yn ôl traddodiad, yn sefyll ar fan claddu’r sant ei hun.[[cite:lgp-cadw-church]]",
        "Mae’r tir ei hun yn cadw cof y llan gyntaf honno. Ysgrifenna Cadw fod ffurf gron y fynwent yn dangos safle eglwys o "
        "darddiad cynnar iawn, a noda Ardal Weinidogaeth Gŵyr fod cylch y cae cyntaf i’w olrhain o amgylch mynwent heddiw o "
        "hyd.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] Ysgrifennodd Samuel Lewis yn 1834 fod tŷ’r llan yn sefyll ar "
        "safle hen gartref Sant Cenydd ac y gelwid ef y Coleg o hyd, ac ar Burry Holms, yr ynys lanw oddi ar yr arfordir hwn, "
        "fod olion hen gapel a fu’n perthyn i’r eglwys.[[cite:m123-lewis-llangennith]] Roedd eglwys y sant yn lle gweddi o hyd pan "
        "ddaeth Caradog, telynor Rhys ap Tewdwr a roddodd y gorau i’r llys er mwyn y bywyd crefyddol, i fyw’n feudwy yn "
        "eglwys Sant Cenydd yng Ngŵyr cyn mynd ymlaen i Dyddewi ac i Ros.[[cite:cf-rdyf-lloyd-v2]]",
        "-> place-haverfordwest-priory.html | Priordy Hwlffordd, a sefydlwyd yn y wlad lle treuliodd Caradog ei ddyddiau olaf",
        "## Ysbeilwyr 986 OC",
        "Oes o dân ar hyd arfordiroedd Cymru oedd y ddegfed ganrif. Cofnoda Brut y Tywysogion i Godfrey fab Harald ddod yn "
        "986 gyda’r llu du ac anrheithio Môn, ac i’r Paganiaid y flwyddyn ganlynol ddinistrio Llanbadarn, Tyddewi, "
        "Llanilltud, Llancarfan a Llandudoch, pump o eglwysi mawr y de. Yn 988 talodd Maredudd ab Owain, brenin "
        "Deheubarth, deyrnged o geiniog am bob person i’r Paganiaid duon.[[cite:lgp-brut-986]]",
        "Mae cof Gŵyr ei hun yn rhoi’r ergyd ar Langynydd. Cofnoda Llawysgrifau Iolo i’r Daniaid Duon losgi Côr Cennydd yn "
        "986, ac mae Cadw yn rhoi’r un flwyddyn i ddinistr yr eglwys gynnar gan y Daniaid.[[cite:g62-lbs-cenydd,lgp-cadw-church]] "
        "Syrthiodd y feudwyfa ar Burry Holms, a gysylltir â’r sant, yn yr un cyrch.[[cite:g62-gowerma-llangennith]] Eto "
        "cododd y clas drachefn. Cerfiwyd llech o’r eglwys gynnar, o dywodfaen wedi’i gorchuddio o ymyl i "
        "ymyl â chlymwaith, ar ddiwedd y nawfed ganrif neu ddechrau’r ddegfed, a goroesodd i’w chael yn yr "
        "eglwys wrth ei hadfer yn yr 1880au.[[cite:m123-cadw-gm621]]",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain, brenin Deheubarth",
        "## Gŵyr yn Dod i Ieirll Warwick",
        "Cwmwd Cymreig oedd Gŵyr, y tir rhwng afonydd Llwchwr a Thawe. Ym mlynyddoedd cyntaf y "
        "ddeuddegfed ganrif fe’i daliwyd gan Hywel ap Goronwy, ac wedi ei farw rhoddodd Harri I hi i’w gyfaill yr Iarll "
        "Henry o Warwick, a osododd ganol ei arglwyddiaeth wrth aber Tawe a sefydlu Abertawe felly. Dilynodd gwladfawyr "
        "Seisnig, a chollodd hanner deheuol y cwmwd, sef y penrhyn, ei gymeriad Cymreig cyn hir, tra cadwodd y bryndir i’r gogledd "
        "ef; felly tyfodd y ffin rhwng Gŵyr Gymreig a Gŵyr Seisnig a barhaodd i’r oes fodern.[[cite:cb05-lloyd-gower]] Mae "
        "Monastic Wales yn dyddio arglwyddiaeth yr iarll ar Ŵyr o 1107.[[cite:lgp-mw-found]]",
        "Daeth yr arglwyddi newydd â’u mynaich eu hunain. Ar ddechrau’r ddeuddegfed ganrif, cofnoda Cadw, rhoddodd Henry de "
        "Beaumont, iarll Warwick, eglwys Llangynydd a pheth tir i abaty Benedictaidd Sant Taurin yn Évreux, i sefydlu cell o’r "
        "abaty yma.[[cite:lgp-cadw-church]] Mae Monastic Wales yn cofnodi i’r rhodd gael ei gwneud cyn 1123, a’i bod yn rhodd "
        "yr Iarll Henry, rhwng 1107, pan gafodd Ŵyr, a 1118, pan adawodd Loegr am y tro olaf; bu farw yn 1119.[[cite:lgp-mw-found]] "
        "Rhoddodd Samuel Lewis, gan ddilyn yr Esgob Tanner, y sylfaenydd fel Roger de Beaumont, iarll Warwick, mab "
        "Henry.[[cite:m123-lewis-llangennith,cb05-lloyd-gower]]",
        "## Mynaich Sant Taurin",
        "Felly daeth yr hen glas yn briordy estron, cell fechan yn dibynnu ar abaty Ffrengig, na chododd erioed i statws llawn "
        "cwfaint. Cofnoda Cadw fod y rhan o’r pentref wrth yr eglwys yn cael ei galw’n Priorstown o hyd, ac mai mynaich "
        "Évreux a ailgododd yr eglwys. Arhosodd yr eglwys a’r gell ar wahân, gyda phrior i’r mynaich ac "
        "offeiriad plwyf i’r bobl.[[cite:lgp-mw-site,lgp-cadw-church]] Yn 1195 cadarnhaodd Rhisiart I yr holl roddion a gawsai’r "
        "priordy.[[cite:lgp-mw-found]] Tŷ bychan iawn fu erioed. Tua 1218 dim ond dau neu dri mynach oedd yno, a chwynodd "
        "Gerallt Gymro, archddiacon Aberhonddu, fod cell mor fach yn torri’r rheolau a osodwyd gan Drydydd Cyngor Lateran yn "
        "1179.[[cite:lgp-mw-monks]]",
        "Mae Taxatio’r pab yn 1291 yn dangos fferm y priordy. Prisiwyd ei ystadau’n £4 16s y flwyddyn, a daliai’r mynaich 120 "
        "erw o dir âr a chwe buwch.[[cite:lgp-mw-monks]] Codwyd eu heglwys o gerrig y wlad ac o fannau pell: hen dywodfaen "
        "coch lleol, tywodfaen Pennant o Sir Gaerfyrddin a chalchfaen oolitig o Dundry, i’r de o Fryste, ar gyfer gwaith "
        "cerfiedig y ffenestri. Rhedai clas ar hyd mur deheuol yr eglwys, a gellid ei weld o hyd yng ngardd College House mor "
        "ddiweddar â’r 1920au.[[cite:g62-gowerma-llangennith]]",
        "## Y Cymry’n Adennill Gŵyr",
        "Ni roddodd y Cymry Ŵyr i fyny erioed. Ar Ddydd Calan 1136, yn fuan wedi marw Harri I, arweiniodd Hywel ap Maredudd "
        "wŷr Brycheiniog i lawr ar wastadeddau Gŵyr a threchu’r gwladfawyr Normanaidd a Seisnig rywle rhwng Casllwchwr ac "
        "Abertawe, a syrthiodd tua phum cant o’r gelyn. Dyma flas cyntaf y Cymry o fuddugoliaeth yn y "
        "blynyddoedd hynny, a’r arwydd i wrthryfel drwy’r de.[[cite:b3f-lloyd-1136]] Yn 1189 goresgynnodd yr Arglwydd Rhys Rhos, "
        "Penfro, Gŵyr a Charnwyllion mewn un cyrch mawr ar wladfeydd estron y de.[[cite:cf-rdyf-lloyd-v2]]",
        "Yn 1215 cipiodd Rhys Ieuanc, ŵyr yr Arglwydd Rhys, Gasllwchwr ac Ystumllwynarth, ac erbyn diwedd tridiau, medd y Brut, "
        "roedd wedi darostwng holl gestyll Gŵyr a dychwelyd adref ‘yn llawen a buddugol’.[[cite:cb05-brut-1215]] Ddwy "
        "flynedd yn ddiweddarach distrywiodd ei ewythr Rhys Gryg holl gestyll Gŵyr a’u cadernid, gyrru’r gwladfawyr Seisnig "
        "allan a gosod Cymry i drigo yn y tiroedd.[[cite:cb05-brut-1217]] Am rai blynyddoedd roedd Gŵyr gyfan, a Llangynydd "
        "gyda hi, yn Gymreig eto, ac ni chollwyd enw Cymraeg y pentref, Llangynydd, llan Cenydd, erioed.",
        "-> battle-llwchwr.html | Brwydr Gŵyr, 1136",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## Priordy Estron a Choleg All Souls",
        "Pan aeth brenhinoedd Lloegr i ryfel â Ffrainc, talodd y gell Ffrengig fechan ar ymyl Gŵyr y pris. O’r 1290au "
        "cymerwyd Llangynydd i ddwylo’r brenin dro ar ôl tro, a chofnoda Monastic Wales i’r cipio hwn ddod â phwysau ariannol "
        "a llai o fynaich.[[cite:lgp-mw-custody]] Yn 1322 rhoddodd Edward II drwydded i Hugh Despenser yr ieuengaf roi cestyll "
        "a maenorau Abertawe, Ystumllwynarth, Pennard, Casllwchwr a Chilfái, gyda phriordy Llangynydd yng Ngŵyr, i nith y "
        "brenin Elizabeth de Burgh, yn gyfnewid am Frynbuga a maenorau eraill.[[cite:cb05-cartae-1322]]",
        "Erbyn 1377 dim ond y prior ei hun sy’n ymddangos ar gofrestr treth y pen y brenin.[[cite:lgp-mw-custody]] Dan Harri V "
        "cipiwyd y tŷ unwaith eto, ac mae Cadw yn rhoi 1414 fel blwyddyn diddymu’r coleg; erbyn 1434 roedd ei gysylltiad â "
        "Sant Taurin wedi’i dorri, a’i diroedd ar osod i ffermwyr lleyg.[[cite:lgp-mw-custody,lgp-cadw-church]]",
        "-> place-usk-priory.html | Priordy Brynbuga, y cyfnewidiwyd ei arglwyddiaeth am Ŵyr yn 1322",
        "Daeth y diwedd drwy goleg yn Rhydychen. Ar 16 Mawrth 1441 ildiodd Henry Chichele, archesgob Caergaint, a’i gydweithwyr Langynydd i Harri VI, a deuddydd yn ddiweddarach "
        "rhoddodd y brenin hi, gyda Sanclêr yn Sir Gaerfyrddin, i’r archesgob. Ar 5 Chwefror 1442 rhoddodd Chichele y ddwy yn "
        "ôl i’r brenin, a’u rhoddodd ym mis Ebrill i warden a choleg All Souls.[[cite:lgp-mw-allsouls]]",
        "Daliodd y coleg fywoliaeth Llangynydd am bron i bedwar can mlynedd. Cofnoda Cadw iddi aros gydag All Souls hyd nes i’r "
        "Uwchgapten Penrice ei phrynu yn 1838, ac i’w nai ei rhoi i’r plwyf yn 1883.[[cite:lgp-cadw-church]] Bu enw tŷ’r "
        "mynaich fyw yn y pentref: mae Cadw yn nodi safle hen Goleg Llangynydd i’r de o’r eglwys, ac mae College House yn sefyll "
        "yno o hyd.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "-> town-st-clears.html | Sanclêr, y priordy estron arall a roddwyd i All Souls",
        "## Eglwys Sant Cenydd",
        "Mae Cadw yn galw eglwys Sant Cenydd yn eglwys fawr yn ôl safonau Gŵyr, ac Ardal Weinidogaeth Gŵyr yn eglwys fwyaf y "
        "penrhyn. Eglwys o’r ddeuddegfed ganrif yw hi, gyda chorff a changell hir a chyntedd ar y gogledd, a’i phrif nodwedd "
        "yw’r tŵr a osodwyd yn erbyn ochr ogleddol corff yr eglwys: tri llawr dan do talcen, gyda chanllawiau bylchog ar "
        "gorbelau biled. Cadwodd y tŵr ei ffenestri meinion o’r drydedd ganrif ar ddeg ac, ar ei wyneb dwyreiniol, fwa "
        "Normanaidd crwn, wedi’i gau bellach, a fu naill ai’n brif ddrws yr eglwys neu’n "
        "ffordd i mewn i’r priordy.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "Mae ffenestr ddwyreiniol y gangell, o dair adran gysbiog, o’r bedwaredd ganrif ar ddeg. Adferwyd yr eglwys gyfan yn "
        "1881–4 i gynllun John Bacon Fowler, gyda Rosser o Reynoldston yn adeiladwyr, a’i chysegru eto yn 1884. I guro’r "
        "lleithder codwyd llawr corff yr eglwys tua phedair troedfedd, fel bod pennau’r hen ddrysau a arweiniai allan i’r "
        "clas yn dangos heddiw fel cilfachau isel yn y mur deheuol.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] Mae’r "
        "bedyddfaen sgwâr wrth y drws gogleddol wedi’i rychu oddi tano a’i gerfio o garreg Dundry, a chofnodwyd olion stensil "
        "canoloesol arno. Rhestrodd Cadw yr eglwys yn Radd II* fel eglwys golegol bwysig â thŵr eithriadol o gain.[[cite:lgp-cadw-church,g62-gowerma-llangennith]]",
        "## Carreg Cenydd a’r Marchog",
        "Trysor mwyaf yr eglwys yw’r garreg a alwodd Llangynydd am ganrifoedd yn garreg fedd Sant Cenydd. Llech o dywodfaen "
        "Pennant ydyw, tua phedair troedfedd o uchder, a’i hwyneb wedi’i orchuddio â chlymwaith di-dor o ddau linyn ar hugain, "
        "ac mae Cadw yn ei dyddio i ddiwedd y nawfed ganrif neu ddechrau’r ddegfed, yn ddarn o groes â phen disg. Fe’i cafwyd "
        "pan adferwyd yr eglwys yn yr 1880au, a bu yn y festri hyd 2008, pan osodwyd hi mewn cilfach wedi’i hadfer o’r "
        "eglwys ganoloesol ym mhen deheuol bwa’r gangell, yn wynebu i lawr corff yr eglwys.[[cite:m123-cadw-gm621,g62-gowerma-llangennith]]",
        "Y tu mewn i’r drws gogleddol gorwedd delw dreuliedig marchog mewn arfwisg, o’r bedwaredd ganrif ar ddeg ac wedi’i "
        "cherfio o garreg Dundry. Mae Cadw yn ei rhoi i deulu de la Mare, tirfeddianwyr yng Ngŵyr, ac mae’r pentref yn ei hadnabod "
        "fel y ‘Dolly Mare’.[[cite:lgp-cadw-church,g62-gowerma-llangennith]] Mae’r ffenestr ddwyreiniol, a wydrwyd yn 1945, "
        "yn dangos y Crist atgyfodedig gyda Sant Cenydd a Dewi Sant o boptu iddo, y ddau sant a ddaw ynghyd yn y Fuchedd pan ddaw Dewi’n westai at Genydd. Y porth mynwent, a roddwyd yn 1903, yw’r unig un yng Ngŵyr, a gwnaed ei gerfiadau o fywyd y sant gan "
        "William Melling, a oedd yn byw yn y pentref.[[cite:g62-gowerma-llangennith]] Yn y fynwent gorwedd Phil Tanner, canwr "
        "gwerin Gŵyr, a fu farw yn 1950.[[cite:g62-gowerma-llangennith]]",
        "-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | Croesau cynnar Llangynydd, Llanmadog a Llangyfelach",
        "Bu pedwar bywyd i eglwys Llangynydd. Dechreuodd fel llan Cenydd, y sant a gariwyd gan y llanw i Ben Pyrod, a thyfodd "
        "yn glas o glerigwyr Cymreig o amgylch ei fedd. Llosgwyd hi gan ysbeilwyr 986 OC a chododd eto, ac aeth i fynaich "
        "Ffrengig Évreux ac yna i ysgolheigion All Souls. Drwyddynt oll cadwodd enw ei sylfaenydd. Heddiw hi yw’r eglwys fwyaf "
        "yng Ngŵyr, gyda thŵr Normanaidd, marchog o deulu de la Mare a’r garreg gerfiedig a elwid ers tro’n fedd Cenydd, a "
        "bob mis Gorffennaf mae’r pentref yn codi gwylan uwch ei phen er anrhydedd i’r sant.[[cite:g62-gowerma-llangennith,lgp-cadw-church,lgp-mw-allsouls,g62-lbs-cenydd]]",
        "-> person-cennydd.html | Sant Cennydd",
        "-> person-saints-of-gower-and-glamorgan.html | Saint Gŵyr a Morgannwg",
        "-> person-gildas.html | Gildas",
        "-> place-early-crosses-of-llangennith-llanmadoc-and-llangyfelach.html | Croesau cynnar Llangynydd",
        "-> town-rhossili.html | Rhosili",
        "-> town-loughor.html | Casllwchwr, lle ganed Cenydd",
        "-> town-swansea.html | Abertawe",
        "-> battle-llwchwr.html | Brwydr Gŵyr, 1136",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "-> person-maredudd-ab-owain.html | Maredudd ab Owain",
        "-> place-haverfordwest-priory.html | Priordy Hwlffordd",
        "-> place-usk-priory.html | Priordy Brynbuga",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
