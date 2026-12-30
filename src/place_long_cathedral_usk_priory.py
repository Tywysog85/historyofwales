"""Usk Priory, the Benedictine nunnery of St Mary at Usk, Priordy Brynbuga: the ten-minute page, one of the abbeys (Ifan,
27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the
place id is "usk-priory" (a new place: it still needs its line in src/places2.py, its card in src/churches.py and a
picture in src/pictures.py). The town has its own page, town-usk.html, and the castle place-usk-castle.html; this page
tells the nuns' priory and its church, now the parish church of St Mary.

New sources, prefix usp- (read 30 Dec 2026): Monastic Wales, site 40 (Usk) with its event records 186, 187, 188, 189,
345, 346, 382, 383, 384, 385, 386, 387, 388 and 499; Cadw's listed-building reports 2123 (the priory church), 2125 (The
Priory) and 2126 (the gatehouse); William Coxe, An Historical Tour in Monmouthshire (1801), chapter 14, pp. 132–133;
Samuel Lewis, A Topographical Dictionary of England (1848), "Usk" (Monmouthshire stands in his England volumes); the
Chronicle of Adam of Usk, ed. E. Maunde Thompson (1904): the petition for St Radegund's chapel (pp. 93, 268–269) and the
introduction on his will and brass (pp. xxix–xxxv). Earlier keys reused: lln-mw-usk, pg-adam-dwb, t3c-adam-usk,
bt-pwll-usk, bt-wylie2-usk, cb17-coxe-usk, sp-elined-lbs-more.
Middle way: the founding is given as Monastic Wales gives it (Richard de Clare, before 1135) with Strongbow's charter
beside it, and Cadw's date for the house as Strongbow founded it (1154–1170) told as Cadw's. Adam of Usk's death is given
as early 1430 with the Dictionary of Welsh Biography and his will (Monastic Wales files his burial under 1440). The
battle of Pwll Melyn is dated 5 May 1405, as the site's other pages have it. Prior disputes over the prioress's office in
1516 are told plainly, without blame."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_CADW_BY = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_ADAM_BY = ("Adam of Usk, Chronicon Adae de Usk, A.D. 1377–1421, ed. and trans. E. Maunde Thompson (London, 1904), Internet Archive",
            "Adda o Frynbuga, Chronicon Adae de Usk, 1377–1421, gol. a chyf. E. Maunde Thompson (Llundain, 1904), Internet Archive")
_ADAM = "https://archive.org/stream/chroniconadaedeu00adamuoft/chroniconadaedeu00adamuoft_djvu.txt"

CITES["usp-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu",
    "Event detail for site: Usk, pre 1135: Foundation; pre 1176: Concessions; 1246: Election",
    _MW_BY[0], _MW_BY[1],
    "Richard de Clare, lord of Clare, Tonbridge and Ceredigion, settled Benedictine nuns at Usk before 1135 (event 187); "
    "Richard Strongbow, second earl of Pembroke (died 1176), granted an important charter to the priory (event 382); in "
    "1246 the community received licence to elect a new prioress, and the following year the prioress obtained letters of "
    "protection, the earliest documented reference to the community (event 386). Site page: lordship at foundation "
    "Striguil; dedicated to Mary; medieval diocese of Llandaff; owned by the Representative Body of the Church in Wales.",
    "Gosododd Richard de Clare, arglwydd Clare, Tonbridge a Cheredigion, leianod Benedictaidd ym Mrynbuga cyn 1135 "
    "(digwyddiad 187); rhoddodd Richard Strongbow, ail iarll Penfro (m. 1176), siarter bwysig i’r priordy (digwyddiad 382); "
    "yn 1246 cafodd y gymuned drwydded i ethol priores newydd, a’r flwyddyn wedyn cafodd y briores lythyrau nawdd, y "
    "cyfeiriad cynharaf mewn dogfen at y gymuned (digwyddiad 386). Arglwyddiaeth adeg y sefydlu: Striguil; cysegrwyd i Fair; "
    "esgobaeth ganoloesol Llandaf.",
    url=_MW + "event/187")

CITES["usp-mw-pecham"] = src(
    "Monastic Wales: Pecham’s visitation", "Monastic Wales: ymweliad Pecham",
    "Event detail for site: Usk, 1284: Visitation",
    _MW_BY[0], _MW_BY[1],
    "Visitation conducted by Archbishop Pecham, who was concerned about the management of the house and the enclosure of "
    "the nuns; at Usk, as elsewhere in Wales, he sought to establish a central treasury and a regular system of audit; the "
    "nuns were to appoint an experienced priest in charge of their spiritualities and temporalities, who would ensure that "
    "the nuns left the priory only with a suitable companion, and that none stayed in the houses of lay people for more "
    "than three or four days.",
    "Ymweliad gan yr Archesgob Pecham, a oedd yn pryderu am reolaeth y tŷ a chaethiwed y lleianod; ym Mrynbuga, fel mewn "
    "mannau eraill yng Nghymru, ceisiodd sefydlu trysorfa ganolog a threfn reolaidd o archwilio cyfrifon; roedd y lleianod "
    "i benodi offeiriad profiadol i ofalu am eu heiddo ysbrydol a thymhorol, a fyddai’n sicrhau mai dim ond gyda "
    "chydymaith addas y gadawai’r lleianod y priordy, ac nad arhosai’r un ohonynt yn nhai lleygwyr am fwy na thri neu "
    "bedwar diwrnod.",
    url=_MW + "event/188")

CITES["usp-mw-wealth"] = src(
    "Monastic Wales: wealth", "Monastic Wales: cyfoeth",
    "Event detail for site: Usk, c. 1291: Wealth; c. 1535: Wealth",
    _MW_BY[0], _MW_BY[1],
    "According to the Taxatio of 1291 the priory had twenty-four acres of arable land, and its temporalities and "
    "spiritualities totalled £42 6s, of which only £1 12s 8d came from temporalities; it then had appropriated churches in "
    "the diocese of Llandaff, among them Raglan, Usk and Llanbadoc (event 383). On the eve of the Dissolution its net "
    "income in the Valor Ecclesiasticus was £55 (event 346).",
    "Yn ôl Taxatio 1291 roedd gan y priordy bedair erw ar hugain o dir âr, a chyfanswm ei eiddo tymhorol ac ysbrydol oedd "
    "£42 6s, gyda dim ond £1 12s 8c o’r eiddo tymhorol; roedd ganddo eglwysi yn esgobaeth Llandaf, yn eu plith Rhaglan, "
    "Brynbuga a Llanbadog (digwyddiad 383). Ar drothwy’r Diddymu rhoddodd y Valor Ecclesiasticus ei incwm clir yn £55 "
    "(digwyddiad 346).",
    url=_MW + "event/383")

CITES["usp-mw-patrons"] = src(
    "Monastic Wales: patrons", "Monastic Wales: noddwyr",
    "Event detail for site: Usk, 1322: Patronage; 1330: Confirmation; c. 1360: Bequest",
    _MW_BY[0], _MW_BY[1],
    "In 1322 Edward II granted the patronage of the house to Hugh Despenser the Younger (died 1326), together with the "
    "advowson of Caerleon (Llantarnam) Abbey (event 387); in 1330 Elizabeth de Burgh confirmed the important charter "
    "granted to the house by Richard Strongbow (event 345); about 1360 Elizabeth de Burgh, lady of Clare, left the nuns "
    "£6 13s 4d and two cloths of gold (event 388). People of the site: Edmund Mortimer, earl of March, and Richard, "
    "third duke of York, patrons.",
    "Yn 1322 rhoddodd Edward II nawdd y tŷ i Hugh Despenser yr Ieuengaf (m. 1326), ynghyd â nawdd Abaty Caerllion "
    "(Llantarnam) (digwyddiad 387); yn 1330 cadarnhaodd Elizabeth de Burgh y siarter bwysig a roddodd Richard Strongbow "
    "i’r tŷ (digwyddiad 345); tua 1360 gadawodd Elizabeth de Burgh, arglwyddes Clare, £6 13s 4c a dau frethyn aur i’r "
    "lleianod (digwyddiad 388). Noddwyr eraill: Edmund Mortimer, iarll y Mers, a Rhisiart, trydydd dug Efrog.",
    url=_MW + "event/345")

CITES["usp-mw-radegund"] = src(
    "Monastic Wales: St Radegund’s chapel", "Monastic Wales: capel Santes Radegund",
    "Event detail for site: Usk, 1404: Papal indulgences; 1440: Burial",
    _MW_BY[0], _MW_BY[1],
    "Adam of Usk asked the pope that indulgences be granted to attract alms to St Radegund’s chapel at Usk Priory, which "
    "had been devastated by warfare; Adam said that otherwise the nuns would be forced to beg and wander through the "
    "country seeking help (event 385). Adam of Usk, writer and lawyer, was buried at the house; he asked to be buried "
    "before the statue of Our Lady in Usk church, and a memorial brass to him may still be seen there (event 189).",
    "Gofynnodd Adda o Frynbuga i’r pab roi maddeuebau i ddenu elusen i gapel Santes Radegund ym Mhriordy Brynbuga, a "
    "ddifrodwyd gan ryfel; dywedodd y byddai’r lleianod fel arall yn gorfod cardota a chrwydro’r wlad i chwilio am gymorth "
    "(digwyddiad 385). Claddwyd Adda o Frynbuga, awdur a chyfreithiwr, yn y tŷ; gofynnodd am gael ei gladdu o flaen delw "
    "Ein Harglwyddes yn eglwys Brynbuga, ac mae pres coffa iddo i’w weld yno o hyd (digwyddiad 189).",
    url=_MW + "event/385")

CITES["usp-mw-late"] = src(
    "Monastic Wales: the last years", "Monastic Wales: y blynyddoedd olaf",
    "Event detail for site: Usk, 1514: Burial; 1516: Disputed election",
    _MW_BY[0], _MW_BY[1],
    "In 1514 William Bakere willed to be buried before an image of ‘Blessed Mary of the Priory’ (event 384). In 1516 "
    "there was a contest between Joan Harryman and Catherine Kemmys over the office of prioress; on 12 June 1516 a papal "
    "commission was appointed to look into the matter, and Catherine Kemmys was forbidden to take the office from Joan "
    "Harryman, who occurs as prioress on 6 October 1518 (event 499).",
    "Yn 1514 gofynnodd William Bakere yn ei ewyllys am gael ei gladdu o flaen delw ‘Mair Fendigaid y Priordy’ "
    "(digwyddiad 384). Yn 1516 bu ymryson rhwng Joan Harryman a Catherine Kemmys am swydd y briores; ar 12 Mehefin 1516 "
    "penodwyd comisiwn gan y pab i edrych ar y mater, a gwaharddwyd Catherine Kemmys rhag cymryd y swydd oddi ar Joan "
    "Harryman, sy’n ymddangos yn briores ar 6 Hydref 1518 (digwyddiad 499).",
    url=_MW + "event/499")

CITES["usp-mw-dissol"] = src(
    "Monastic Wales: the Dissolution", "Monastic Wales: y Diddymu",
    "Event detail for site: Usk, 1536: Dissolution",
    _MW_BY[0], _MW_BY[1],
    "In June 1536 the priory was surveyed and on 29 August it was dissolved; the prioress, Ellen Williams, then lived "
    "there with five other nuns, and she was granted a pension on 28 June; in December 1536 Ellen was given permission to "
    "leave the religious life; the lead on the roofs was valued at only a little over £52; after the suppression the nave "
    "and north aisle of the priory church served as the parish church, as they still do.",
    "Ym Mehefin 1536 arolygwyd y priordy ac ar 29 Awst fe’i diddymwyd; roedd y briores, Ellen Williams, yn byw yno gyda "
    "phump o leianod eraill, a chafodd bensiwn ar 28 Mehefin; ym mis Rhagfyr 1536 cafodd Ellen ganiatâd i adael y bywyd "
    "crefyddol; prisiwyd y plwm ar y toeau ar ychydig dros £52 yn unig; wedi’r diddymu daeth corff ac eil ogleddol eglwys "
    "y priordy yn eglwys y plwyf, fel y maent hyd heddiw.",
    url=_MW + "event/186")

CITES["usp-cadw-church"] = src(
    "Cadw, listed building 2123", "Cadw, adeilad rhestredig 2123",
    "Priory Church of St Mary, Usk (listed building 2123, Grade I): full report",
    _CADW_BY[0], _CADW_BY[1],
    "No evidence of a church here before the Norman Conquest; the first church was possibly linked with the castle; the "
    "priory was a Benedictine nunnery founded by Richard Strongbow de Clare between 1154 and 1170, and its charter was an "
    "important element in the planning of the town; the nave and crossing tower date from this early period; the north "
    "aisle was added in the thirteenth century for the use of the local people and widened in the fifteenth; a screen "
    "formerly separated the nave from the north aisle; the fine porches may have been built by Sir William Herbert (died "
    "1469); at the Dissolution in 1536 the chancel was destroyed; in the early nineteenth century the north vestry housed "
    "the Grammar School and the Writing School; T. H. Wyatt in 1844 vaulted the crossing as the sanctuary and added a west "
    "bay to the nave; gallery removed 1875; restoration by G. E. Halliday about 1900; the organ was designed in 1862 for "
    "Llandaff Cathedral by Prichard and Seddon; the tower forms the east end, with the roof lines of the former transepts "
    "and chancel visible; across chancel and aisle a Perpendicular screen of nineteen bays with a rood beam; a "
    "fifteenth-century brass on the screen commemorates Adam of Usk, died 1430, chronicler of the town and benefactor of "
    "the priory; twelfth-century font; Laudian altar rails; glass by Joseph Bell (1886, marking the end of the town "
    "corporation, and 1889), attributed to Percy Bacon (1913) and by R. J. Newbery (1925); a board recording the seating of "
    "1726; Grade I as an important church with Norman origins and notable medieval porches and rood screen.",
    "Dim tystiolaeth o eglwys yma cyn y Goncwest; sefydlwyd y lleiandy Benedictaidd gan Richard Strongbow de Clare rhwng "
    "1154 a 1170, ac roedd ei siarter yn elfen bwysig yng nghynllun y dref; corff yr eglwys a’r tŵr canol o’r cyfnod "
    "cynnar hwn; ychwanegwyd yr eil ogleddol yn y 13eg ganrif at ddefnydd pobl y dref a’i lledu yn y 15fed; roedd sgrîn "
    "rhwng corff yr eglwys a’r eil; efallai mai Syr William Herbert (m. 1469) a gododd y cynteddau; dinistriwyd y gangell "
    "yn y Diddymu yn 1536; gwaith T. H. Wyatt 1844 a G. E. Halliday tua 1900; organ a gynlluniwyd yn 1862 i Eglwys "
    "Gadeiriol Llandaf; sgrîn Berpendicwlar o bedair adran ar bymtheg; pres o’r 15fed ganrif i Adda o Frynbuga (m. 1430); "
    "bedyddfaen o’r 12fed ganrif; gwydr gan Joseph Bell (1886, 1889); Gradd I.",
    url=_CADW + "2123")

CITES["usp-cadw-gate"] = src(
    "Cadw, listed building 2126", "Cadw, adeilad rhestredig 2126",
    "The Priory Gatehouse, Usk (listed building 2126, Grade I): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Sixteenth-century gatehouse to the priory, at right angles to the churchyard entrance, facing up Priory Street to "
    "Twyn Square; the northern ditch of the Roman legionary fortress lies under the building; late medieval Gothic, of "
    "stone rubble with a stone-tiled roof; a nearly round-arched gateway with double wooden gates pierced with Gothic "
    "tracery, and above it a window of four pointed lights; the room above the arch was used as a snooker room in the "
    "nineteenth century; listed Grade I in 1953 as a rare and almost complete surviving monastic gatehouse; also a "
    "scheduled monument (MM090).",
    "Porthdy’r priordy o’r 16eg ganrif, ar ongl sgwâr i fynedfa’r fynwent, yn wynebu i fyny Priory Street at Sgwâr y "
    "Twyn; mae ffos ogleddol y gaer lengol Rufeinig dan yr adeilad; Gothig diweddar, o rwbel carreg gyda tho teils carreg; "
    "porth bron yn gron â dwy gât bren â rhwyllwaith Gothig, a ffenestr o bedair chwarel bigfain uwch ei ben; defnyddid yr "
    "ystafell uwchben y porth yn ystafell snwcer yn y 19eg ganrif; Gradd I ers 1953 fel porthdy mynachaidd prin a bron yn "
    "gyflawn; heneb gofrestredig hefyd (MM090).",
    url=_CADW + "2126")

CITES["usp-cadw-house"] = src(
    "Cadw, listed building 2125", "Cadw, adeilad rhestredig 2125",
    "The Priory, Usk (listed building 2125, Grade II): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Site of the priory building of the Benedictine nuns; for two and a half centuries after the Suppression the home of "
    "the Jones family; remodelled in the nineteenth century, probably reusing much earlier masonry, a contemporary account "
    "saying it ‘partly preserved its former style of architecture’; built 1868 by J. Nevill of Abergavenny and enlarged in "
    "1894; in the nineteenth century the home of the botanist Rickard, who brought in exotic trees; American soldiers were "
    "billeted here in the Second World War; it later suffered severe fire damage and the west wing is roofless; listed as "
    "an important part of the priory group.",
    "Safle adeilad priordy’r lleianod Benedictaidd; cartref teulu Jones am ddwy ganrif a hanner wedi’r Diddymu; ei ailwampio "
    "yn y 19eg ganrif gan ailddefnyddio llawer o’r hen waith maen; codwyd 1868 gan J. Nevill o’r Fenni a’i helaethu yn "
    "1894; cartref y botanegydd Rickard; milwyr Americanaidd yno yn yr Ail Ryfel Byd; difrod tân wedyn; Gradd II.",
    url=_CADW + "2125")

CITES["usp-coxe"] = src(
    "Coxe, 1801", "Coxe, 1801",
    "An Historical Tour in Monmouthshire, chapter 14, pp. 132–133: the church and priory of Usk",
    "William Coxe, An Historical Tour in Monmouthshire (London, 1801), Internet Archive",
    "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801), Internet Archive",
    "The church is ancient and seems Anglo-Norman; it was originally much larger and built in the shape of a cathedral; the "
    "square embattled tower now at the east end once stood in the centre and opened into a transept and choir which no "
    "longer exist, though traces are visible outside; four pointed arches divide the nave from a north aisle; in the church "
    "a long, narrow brass plate, once chained to the wall, now nailed on the partition between two pews near the chancel; "
    "Dr Wotton had read it as the epitaph of a professor of astronomy at Caerleon, but the best judges of the Welsh "
    "language held it to be wholly Welsh, in the dialect of Gwent of the Middle Ages; the church belonged to the priory, "
    "whose remains stand south-east of the tower, reached by a round-arched portal from the churchyard, now a farm house; "
    "it was a priory of five Benedictine nuns founded by the earls of Clare; Tanner says it was established before 1236 "
    "and that the nuns prayed for Sir Richard de Clare and Gilbert his son, earls of the Marches, as their founders; "
    "Dugdale gives its endowment as £55 4s 5d a year; at the Dissolution the site was granted to Roger Williams of "
    "Llangibby, grandfather of Sir Trevor Williams; a room on the first floor has a frieze of thirty devices and "
    "emblazoned coats of arms.",
    "Mae’r eglwys yn hen ac yn ymddangos yn Eingl-Normanaidd; roedd gynt yn llawer mwy ac ar ffurf eglwys gadeiriol; safai’r "
    "tŵr sydd bellach ar y pen dwyreiniol yn y canol, gyda chroes a chôr nad ydynt yn bod mwyach; pedwar bwa pigfain rhwng "
    "corff yr eglwys a’r eil ogleddol; plât pres hir a chul ger y gangell; darllenodd Dr Wotton ef fel beddargraff "
    "athro seryddiaeth yng Nghaerllion, ond barn y beirniaid gorau oedd ei fod yn gwbl Gymraeg, yn nhafodiaith Gwent yr "
    "Oesoedd Canol; priordy o bum lleian Benedictaidd a sefydlwyd gan ieirll Clare; yn ôl Tanner fe’i sefydlwyd cyn 1236 "
    "a gweddïai’r lleianod dros Syr Richard de Clare a Gilbert ei fab fel eu sylfaenwyr; gwaddol o £55 4s 5c y flwyddyn; "
    "rhoddwyd y safle wedi’r Diddymu i Roger Williams o Langybi; ystafell â ffris o ddeg ar hugain o arwyddion ac arfbeisiau.",
    url="https://archive.org/stream/historicaltourin00coxe/historicaltourin00coxe_djvu.txt")

CITES["usp-lewis"] = src(
    "Lewis, 1848", "Lewis, 1848",
    "A Topographical Dictionary of England, ‘Usk (St. Mary)’",
    "Samuel Lewis, A Topographical Dictionary of England (London, 1848), British History Online",
    "Samuel Lewis, A Topographical Dictionary of England (Llundain, 1848), British History Online",
    "The church, at one time conventual, appears to be of Anglo-Norman origin and was originally cruciform, but has "
    "undergone numerous alterations; it holds several ancient monuments; Roger Edwards in 1621 left property to found a "
    "free grammar school, and two schools were held in premises adjoining the church; almshouses for 24 people were built "
    "in 1826 south-east of the church; near the almshouses are a few remains of a priory founded by one of the earls of "
    "Clare.",
    "Mae’r eglwys, a fu unwaith yn eglwys gwfaint, yn ymddangos o darddiad Eingl-Normanaidd ac yn wreiddiol ar ffurf croes, "
    "ond fe’i newidiwyd lawer; gadawodd Roger Edwards eiddo yn 1621 i sefydlu ysgol ramadeg rad, a chynhelid dwy ysgol "
    "wrth ymyl yr eglwys; codwyd elusendai i 24 yn 1826; ger yr elusendai mae ychydig olion priordy a sefydlwyd gan un o "
    "ieirll Clare.",
    url="https://www.british-history.ac.uk/topographical-dict/england/pp424-428a")

CITES["usp-adam-petition"] = src(
    "Adam of Usk, Chronicle", "Adda o Frynbuga, Cronicl",
    "Chronicon Adae de Usk, pp. 93 and 268–269: the petition for the nuns of Usk and St Radegund’s chapel",
    _ADAM_BY[0], _ADAM_BY[1],
    "‘Holy father, in the town or borough of Usk, in the diocese of Llandaff, is a certain most honourable monastery of a "
    "prioress and convent of nuns, under the profession of the order of Saint Benedict, who serve God with the greatest "
    "devoutness … and in this monastery none but virgins of noble birth were and are wont to be received. But now, owing "
    "to the burnings, spoilings, and other misfortunes which have been caused by the wars which raged in those parts … this "
    "same monastery hath come to such want that … the sisterhood will be forced to beg for food and clothing …’; within "
    "the walls stood ‘a certain chapel in honour of Saint Radegund, virgin nun, once queen of France, whereunto the men of "
    "that country bear great reverence, and which they ofttimes, and specially at the feasts of Easter and Whitsuntide, are "
    "wont to visit’; Adam, ‘who first drew breath in the same town or borough, and of whose blood are some of the same "
    "sisterhood’, asked an indulgence for all who visited the chapel on the second days of those feasts and gave help; "
    "the pope granted it ‘for five years and as many periods of forty days’.",
    "‘Y Tad Sanctaidd, yn nhref neu fwrdeistref Brynbuga, yn esgobaeth Llandaf, mae mynachlog anrhydeddus iawn o briores a "
    "chwfaint o leianod, dan urdd Sant Bened, sy’n gwasanaethu Duw yn ddefosiynol iawn … ac yn y fynachlog hon ni "
    "dderbynnid ac ni dderbynnir neb ond gwyryfon o waed bonheddig’; oherwydd llosgi, ysbeilio a rhyfeloedd y wlad aeth "
    "y tŷ mor dlawd fel y byddai’r chwiorydd yn gorfod cardota; o fewn y muriau roedd capel i Santes Radegund, lleian "
    "wyryf a fu’n frenhines Ffrainc, a gâi barch mawr gan wŷr y wlad, a ymwelai ag ef yn enwedig adeg y Pasg a’r Sulgwyn; "
    "gofynnodd Adda, a anwyd yn y dref ac yr oedd rhai o’r chwiorydd o’i waed, am faddeueb i bawb a ymwelai â’r capel ar "
    "ail ddydd y gwyliau hynny; caniataodd y pab hi am bum mlynedd a phum cyfnod o ddeugain diwrnod.",
    url=_ADAM)

CITES["usp-adam-will"] = src(
    "Thompson, Adam of Usk: the will and the brass", "Thompson, Adda o Frynbuga: yr ewyllys a’r pres",
    "Chronicon Adae de Usk, introduction, pp. xxix–xxxv: Adam’s will and his epitaph",
    _ADAM_BY[0], _ADAM_BY[1],
    "His will was dated 20 January 1429–30 and proved on 26 March 1430; he asked to be buried ‘in ecclesia parochiali de "
    "Usk, coram ymagine beate Marie virginis’, in the parish church of Usk before the image of the Blessed Virgin Mary; he "
    "left the church a copy of the Rationale divinorum officiorum of Durandus, the vicar 3s 4d, and each nun of Usk priory "
    "20d (1s 8d), the priory ‘among whose inmates were some of his kinswomen’; in Usk church there still exists ‘a brass, "
    "consisting of a long strip of metal engraved with an inscription in two lines’, a part of his epitaph in Welsh; "
    "Harris (Archaeologia, 1773) printed an interpretation by Dr Wotton as the epitaph of ‘Solomon the Astrologer’ of "
    "Caerleon; Coxe (1801) gave a better facsimile; the Cambrian Archaeological Association discussed it in 1847 and in "
    "1885, when Canon D. R. Thomas claimed it as the epitaph of the chronicler; C. H. Middleton-Wake read in it the name "
    "‘Adam Yske’. Professor John Rhŷs read the brass as eight short lines, among them ‘Seliff sunnoeir suniase / adam yske "
    "ev al kuske’, and rendered the epitaph into modern Welsh, ‘Selyf synnwyr syniasai / Adam Ysk ef a wiscai / Dug gymod, "
    "doctor cymen / Llen a ’leuai llawn olau’, translated ‘The wisdom by Solomon cogitated, with it Adam of Usk was "
    "invested; with him he brought concord, discreet doctor; a torch full bright he lit in the world of letters’; Rhŷs "
    "called it ‘the oldest epitaph I have heard of, as written in Welsh’ and a specimen of the Gwentian dialect of the "
    "Middle Ages.",
    "Dyddiwyd ei ewyllys 20 Ionawr 1429–30 a’i phrofi ar 26 Mawrth 1430; gofynnodd am gael ei gladdu yn eglwys blwyf "
    "Brynbuga o flaen delw’r Forwyn Fair Fendigaid; gadawodd i’r eglwys gopi o Rationale Durandus, i’r ficer 3s 4c, ac i "
    "bob lleian ym mhriordy Brynbuga 20c, gan fod rhai o’i berthnasau yn eu plith; mae yn eglwys Brynbuga hyd heddiw bres "
    "hir a chul ac arno arysgrif mewn dwy linell, rhan o’i feddargraff yn Gymraeg; darllenodd Dr Wotton ef fel beddargraff "
    "‘Selyf y Seryddwr’ o Gaerllion; yn 1885 hawliodd y Canon D. R. Thomas mai beddargraff y croniclydd ydoedd; darllenodd "
    "yr Athro John Rhŷs y pres yn wyth llinell fer, yn eu plith ‘Seliff sunnoeir suniase / adam yske ev al kuske’, a’u troi "
    "i Gymraeg diweddar: ‘Selyf synnwyr syniasai / Adam Ysk ef a wiscai / Dug gymod, doctor cymen / Llen a ’leuai llawn "
    "olau’; galwodd ef ‘y beddargraff hynaf y clywais amdano wedi’i ysgrifennu yn Gymraeg’, ac enghraifft o dafodiaith "
    "Gwent yr Oesoedd Canol.",
    url=_ADAM)


LONG["usk-priory"] = dict(
    en=[
        "In the heart of Usk, beside the Twyn and below the castle hill, stands the priory church of St Mary. For four "
        "hundred years it was the church of a house of Benedictine nuns, famed "
        "for its chapel of St Radegund and for the noble daughters of Gwent who took the veil there. Its nave and north "
        "aisle have been the parish church of the town since the nuns were sent away in 1536, its gatehouse still stands "
        "on Priory Street, and on its great screen is fixed the Welsh brass of Adam of Usk, the chronicler of Owain "
        "Glyndŵr’s rising.[[cite:lln-mw-usk,usp-cadw-church,usp-cadw-gate]]",
        "|| Cymraeg name | Priordy’r Santes Fair, Brynbuga[[cite:lln-mw-usk]]",
        "|| Founded | Before 1135, by Richard de Clare; Strongbow’s charter before 1176[[cite:usp-mw-found]]",
        "|| Order | Benedictine nuns, five at first, later thirteen[[cite:lln-mw-usk]]",
        "|| Shrine | The chapel of St Radegund, queen of France[[cite:usp-adam-petition,usp-mw-radegund]]",
        "|| Closed | 29 August 1536, under the prioress Ellen Williams[[cite:usp-mw-dissol]]",
        "|| Today | St Mary’s parish church and the gatehouse, both Grade I[[cite:usp-cadw-church,usp-cadw-gate]]",
        "## A Fortress Town on the River",
        "Usk, Brynbuga in Cymraeg (Welsh), stands where the river Usk comes out of the hills into its broad vale. The Romans had a "
        "legionary fortress here, Burrium, and the northern ditch of that fortress still "
        "lies under the priory gatehouse.[[cite:usp-cadw-gate,cb17-coxe-usk]] Cadw finds no sign of a church on the site "
        "before the Normans came, and it links the first church, on the site of the nave, with the new castle on the "
        "hill.[[cite:usp-cadw-church]]",
        "The castle and the lordship belonged to the great family of Clare, lords of Striguil, Chepstow, who held the "
        "land between the Usk and the Wye.[[cite:usp-mw-found,cb17-coxe-usk]] It was a land the Cymry (the Welsh) never "
        "gave up. In the years after 1136 Morgan ab Owain, the Welsh lord of Caerleon, took Usk Castle, and for a time the "
        "town was in Welsh hands again.[[cite:cb17-lloyd-usk]]",
        "-> place-usk-castle.html | Usk Castle, on the hill above the priory",
        "## The Clares and Their Nuns",
        "Monastic Wales records that Richard de Clare, lord of Clare, Tonbridge and Ceredigion, settled Benedictine nuns at "
        "Usk before 1135. A later Richard de Clare, Strongbow, earl of Pembroke, who died in 1176, gave the priory an "
        "important charter, which the lady of Clare confirmed again in 1330.[[cite:usp-mw-found]] Cadw dates the founding of the "
        "nunnery by Strongbow to between 1154 and 1170, and adds that the priory’s charter was an important part of the "
        "planning of the town of Usk itself.[[cite:usp-cadw-church]]",
        "The nuns never forgot their founders. William Coxe found in Tanner that they prayed for ‘Sir Richard de Clare, "
        "and Gilbert his son, earls of the Marches’, as the men who had founded their house.[[cite:usp-coxe]] There were "
        "five nuns at first, and later thirteen, and the house was dedicated to St Mary.[[cite:lln-mw-usk]] The earliest "
        "record of the community is of 1246, when it received licence to elect a new prioress, and in the next year the "
        "prioress obtained letters of protection.[[cite:usp-mw-found]]",
        "## A Church Shaped Like a Cathedral",
        "The church the nuns built was a great one for a small town. Coxe wrote that it was ‘originally much larger, and "
        "built in the shape of a cathedral’: the square embattled tower that now stands at the east end once stood in the "
        "middle, opening into a transept and a choir.[[cite:usp-coxe]] Samuel Lewis described it in 1848 as a church of "
        "Anglo-Norman origin, ‘originally cruciform’.[[cite:usp-lewis]] The nave and the crossing tower belong to that "
        "first age, and the round arches and scalloped capitals of the old crossing still stand at the east end.[[cite:usp-cadw-church]]",
        "From the start the church served two peoples. The nuns had their choir in the east, beyond the crossing, and in "
        "the thirteenth century a north aisle was added for the people of the town. It was widened in the fifteenth century, "
        "and the holes left in the pillars show where a screen once divided the nave from the aisle. Cadw reads a moulded pier at the "
        "north-east as the line between the nuns’ bay and the people’s three bays to the west.[[cite:usp-cadw-church]]",
        "## Visitors, Lands and Patrons",
        "In 1284 Archbishop John Pecham of Canterbury came to Usk on his visitation of Wales. He wished every house to "
        "keep a common treasury and a regular audit, and he told the nuns to choose an experienced priest to look after "
        "their affairs, so that no nun went out without a fit companion or stayed more than three or four days in the "
        "houses of lay people.[[cite:usp-mw-pecham]]",
        "The priory was never rich in land. The king’s Taxatio of 1291 gave it only twenty-four acres of arable land, and "
        "of its income of £42 6s only £1 12s 8d came from its estates; the rest came from churches it held in the diocese "
        "of Llandaff, among them Raglan, Usk and Llanbadoc.[[cite:usp-mw-wealth]] In 1322 Edward II gave the patronage "
        "of the house to Hugh Despenser the Younger, with that of Llantarnam Abbey.[[cite:usp-mw-patrons]]",
        "Its best friend was a woman. Elizabeth de Burgh, lady of Clare, heiress of the last Clare earl and founder of "
        "Clare College at Cambridge, held the lordship of Usk and gave the town its first charter.[[cite:cb17-coxe-usk,lln-mw-usk]] "
        "In 1330 she confirmed Strongbow’s great charter to the nuns, and about 1360 she left them £6 13s 4d and two "
        "cloths of gold.[[cite:usp-mw-patrons]]",
        "Her heirs, the Mortimer earls of March, made Usk one of their homes. Roger Mortimer was born at Usk in 1374, and "
        "the prioress of Usk was his godmother.[[cite:cb17-coxe-usk]] Edmund Mortimer, earl of March, and later Richard, "
        "duke of York, were patrons of the priory in their turn.[[cite:usp-mw-patrons,lln-mw-usk]]",
        "-> story-elizabeth-mortimer-usk.html | Elizabeth Mortimer, born at Usk",
        "## The Chapel of St Radegund",
        "Within the priory walls stood a chapel of St Radegund, ‘virgin nun, once queen of France’, as Adam "
        "of Usk called her. It drew pilgrims from all over Gwent. In Adam of Usk’s words, the men of the country held the chapel in "
        "great reverence and came to it often, ‘and specially at the feasts of Easter and Whitsuntide’.[[cite:usp-adam-petition,lln-mw-usk]]",
        "The nuns kept a second saint as well. A calendar copied by William of Worcester in the fifteenth century says that "
        "St Elaveta, the virgin of Brycheiniog, lay in the church of the nuns at Usk: ‘Sta Elaveta virgo jacet in "
        "ecclesia apud Usque’.[[cite:sp-elined-lbs-more]] So the women of Usk kept the memory of a Welsh maiden saint of "
        "the line of Brychan beside the queen of France.",
        "## The Rising of Owain Glyndŵr",
        "The great rising came to Usk early. Adam of Usk heard in Rome that Owain’s host had overthrown castles in Wales "
        "and the March, Usk, Caerleon and Newport among them.[[cite:t3c-adam-usk]] The town was burned in those years, "
        "and Coxe found that its old charter had been destroyed when Owain’s men burned it; in his day the people still "
        "pointed to ruined houses of hewn stone and said that Glyndŵr had laid them waste.[[cite:cb17-coxe-usk]]",
        "In the spring of 1405 the king’s men held the castle, with Lord Grey of Codnor and Sir John Greyndour inside, and "
        "Owain’s eldest son, Gruffudd ab Owain, led a great army against it.[[cite:bt-pwll-usk]] On 5 May the battle of "
        "Pwll Melyn was fought below the castle. The men of Gwent fought with courage and with real skill with the pike "
        "and the bow; Owain’s brother Tudur fell on the field, so like Owain that the English at first believed they had "
        "killed the prince himself; the abbot of Llantarnam, who had heard the confessions of Owain’s men, was killed; and "
        "Gruffudd was taken in the Monkswood, a mile and a half from Usk, and died a prisoner in the Tower of London.[[cite:bt-wylie2-usk,bt-pwll-usk,ltm-mw-glyndwr]]",
        "The cost was very heavy: Adam wrote that three hundred prisoners were beheaded in front of the castle. Yet within "
        "months a French army landed at Milford Haven to fight beside the Cymry, and Owain met it with a large force amid "
        "great rejoicing.[[cite:bt-pwll-usk,bt-wylie2-usk]]",
        "-> battle-pwll-melyn.html | The battle of Pwll Melyn, 1405",
        "The nuns suffered with their town. Adam of Usk, then at the papal court, put a petition to the pope that told how "
        "the wars had brought the house to want:",
        "> ‘owing to the burnings, spoilings, and other misfortunes which have been caused by the wars which raged in "
        "those parts, or otherwise, this same monastery hath come to such want that, unless ready help be forthwith found "
        "by your holiness, the sisterhood will be forced to beg for food and clothing.’ | Adam of Usk, petition to the pope",
        "He asked for an indulgence for all who visited St Radegund’s chapel on the second days of Easter and Whitsun and "
        "gave help to it, and the pope granted it ‘for five years and as many periods of forty days’, as Adam noted, ‘as "
        "appeareth in the same chapel’.[[cite:usp-adam-petition,usp-mw-radegund]]",
        "## Adam of Usk",
        "Adam was a son of the town. In his petition he called himself the pope’s chaplain, ‘who first drew breath in the "
        "same town or borough, and of whose blood are some of the same sisterhood’, and he wrote that in this house ‘none "
        "but virgins of noble birth were and are wont to be received’.[[cite:usp-adam-petition]] Edmund Mortimer, lord "
        "of Usk, gave him the means to study law at Oxford, where he became a doctor of laws, and his Latin chronicle, "
        "running to 1421, is one of the richest sources for the rising of Owain Glyndŵr.[[cite:pg-adam-dwb,t3c-adam-usk]]",
        "He never forgot his church. He gave it service books and vestments embroidered with his arms, ‘on a field sable, "
        "a naked man delving’.[[cite:t3c-adam-usk]] His will, dated 20 January 1430 and proved on 26 March 1430, asked "
        "that he be buried in the parish church of Usk ‘before the image of the Blessed Virgin Mary’; he left the church "
        "a book on the meaning of the services, the vicar 3s 4d, and every nun of the priory 20d.[[cite:usp-adam-will,usp-mw-radegund]] "
        "He died early in 1430 and was buried in the priory church.[[cite:pg-adam-dwb]]",
        "## The Welsh Brass",
        "His epitaph is still there: a long, narrow strip of brass, engraved in two lines and fixed today to the great "
        "screen.[[cite:usp-adam-will,usp-cadw-church]] For generations it puzzled the scholars. In 1773 William Harris "
        "printed Dr Wotton’s reading of it as the epitaph of ‘Solomon the Astrologer’, head of a school of two hundred philosophers at Caerleon, and Coxe, "
        "who saw it nailed to a pew near the chancel, reported that the best judges of Cymraeg held it to be wholly Welsh, "
        "written in the speech of medieval Gwent.[[cite:usp-coxe,usp-adam-will]]",
        "In 1885 Canon D. R. Thomas named it as the epitaph of the chronicler, and the name ‘adam yske’ can be read "
        "on it plainly. Professor John Rhŷs set it into modern Cymraeg in the metre of the cywydd:[[cite:usp-adam-will,pg-adam-dwb]]",
        "> Selyf synnwyr syniasai / Adam Ysk ef a wiscai / Dug gymod, doctor cymen / Llen a ’leuai llawn olau. | Adam of "
        "Usk’s brass, as John Rhŷs read it",
        "Rhŷs gave it in English as ‘The wisdom by Solomon cogitated, with it Adam of Usk was invested; with him he "
        "brought concord, discreet doctor; a torch full bright he lit in the world of letters’, and he called it ‘the "
        "oldest epitaph I have heard of, as written in Welsh’, a precious record of the Cymraeg of Gwent in the Middle "
        "Ages.[[cite:usp-adam-will]]",
        "-> person-adam-of-usk.html | Adam of Usk, chronicler",
        "## The Last Prioresses",
        "Pilgrims and townsfolk still loved the nuns’ church in its last years. In 1514 William Bakere asked in his will "
        "to be buried before the image of ‘Blessed Mary of the Priory’.[[cite:usp-mw-late]] Two years later the office "
        "of prioress was contested between Joan Harryman and Catherine Kemmys, and on 12 June 1516 a papal commission "
        "upheld Joan Harryman, who is found as prioress in October 1518.[[cite:usp-mw-late]]",
        "The king’s Valor Ecclesiasticus of about 1535 put the priory’s net income at £55, so it fell among the smaller "
        "houses that the king closed.[[cite:usp-mw-wealth]] It was surveyed in June 1536. The prioress, Ellen Williams, "
        "was granted a pension on 28 June, and on 29 August 1536 the priory was closed by the king, with Ellen and five "
        "other nuns still living there. In December she was given leave to depart from the religious life, and the lead on "
        "the roofs was valued at a little over £52.[[cite:usp-mw-dissol]]",
        "## The Parish Keeps Its Church",
        "The people of Usk kept their part of the church. The nave and north aisle, which had always been theirs, became "
        "the parish church of the town, as they still are, while the nuns’ chancel was pulled down.[[cite:usp-mw-dissol,usp-cadw-church]] "
        "That is why the tower now stands at the east end, and why the steep roof lines of the lost transepts and chancel "
        "can still be traced on its walls.[[cite:usp-cadw-church,usp-coxe]]",
        "The site of the priory was granted to Roger Williams of Llangibby, grandfather of Sir Trevor Williams.[[cite:usp-coxe]] "
        "In Coxe’s day the nuns’ old buildings south-east of the tower were a farm house, reached through a round-arched "
        "gate from the churchyard, and a room on the first floor kept a frieze of thirty devices and coats of arms, which "
        "Coxe took for the arms of founders and benefactors of the priory and lords of the castle.[[cite:usp-coxe]] Cadw records that the house was "
        "the home of the Jones family for two and a half centuries after the nuns had gone.[[cite:usp-cadw-house]]",
        "The house that now stands south of the church, called The Priory, was rebuilt in 1868 by J. Nevill of "
        "Abergavenny and enlarged in 1894, reusing much old stone; an account of the time said that it ‘partly preserved "
        "its former style of architecture’. A botanist named Rickard lived there in the nineteenth century and planted "
        "exotic trees, American soldiers were billeted there in the Second World War, and its west wing has stood roofless "
        "since a fire.[[cite:usp-cadw-house]]",
        "## The Priory Gatehouse",
        "The priory gatehouse stands at the churchyard entrance, facing up Priory Street towards Twyn Square. It is late "
        "medieval, of the sixteenth century, built of stone rubble under a roof of stone tiles, with a nearly round-arched "
        "gateway closed by double wooden gates pierced with Gothic tracery, and above it a window of four pointed lights. "
        "In the nineteenth century the room over the arch was used for snooker.[[cite:usp-cadw-gate]]",
        "It was listed Grade I in 1953 as a rare and almost complete monastic gatehouse, and it is a scheduled monument "
        "too.[[cite:usp-cadw-gate]] At Usk the gate through which the nuns and their visitors passed still opens onto the street.[[cite:usp-cadw-gate,lln-mw-usk]]",
        "## Inside St Mary’s Today",
        "The church is entered from the north-west through one of two splendid late medieval porches, with crocketed "
        "arches, little turrets, gargoyles and a vault of lierne ribs inside; Cadw links them with Sir William Herbert of "
        "Raglan, who died in 1469.[[cite:usp-cadw-church]] Within, round pillars carry the north arcade, and the font is "
        "the square, deep bowl of the twelfth century.[[cite:usp-cadw-church]]",
        "Across the whole church runs the great Perpendicular screen, nineteen bays in all, with deep traceried openings "
        "and a rood beam carved with four bands of ornament that once carried the rood loft. The fifteenth-century brass "
        "of Adam of Usk is fixed to it.[[cite:usp-cadw-church]] The old chancel is now the eastern bay of the nave, and the "
        "space under the former crossing tower, vaulted by T. H. Wyatt in 1844, is the sanctuary.[[cite:usp-cadw-church]]",
        "Later centuries added their own riches. In the early nineteenth century the north vestry held the town’s grammar "
        "school and writing school, founded from the bequest of Roger Edwards in 1621.[[cite:usp-cadw-church,usp-lewis]] "
        "G. E. Halliday, architect to the diocese of Llandaff, restored the church about 1900, and with that work came the "
        "fine organ designed in 1862 for Llandaff Cathedral by Prichard and Seddon, its pipes painted in colours.[[cite:usp-cadw-church]] "
        "A window of the Ascension by Joseph Bell, of 1886, marks the end of the old town corporation of Usk.[[cite:usp-cadw-church]]",
        "-> town-usk.html | Usk, the town",
        "## A House of Women in Gwent",
        "Usk was a house of religious women in medieval Wales, like the Cistercian nunneries of Llanllugan "
        "and Llanllŷr, and its church is still in use.[[cite:lln-mw-usk,usp-mw-dissol]] Its nuns came from the "
        "families of Gwent, as Adam of Usk’s own kinswomen did, and its prioress stood godmother to an heir of the "
        "Mortimers.[[cite:usp-adam-petition,cb17-coxe-usk]]",
        "-> place-llanllugan-llanllyr.html | Llanllugan and Llanllyr, the Cistercian nuns of Wales",
        "The priory of St Mary at Usk began as a gift of the Clares and ended by the king’s order in 1536, but its church "
        "never stopped being used. The nuns prayed in it for four centuries, the people of Gwent came to its chapel of St "
        "Radegund at Easter and Whitsun, and the town that grew up around its charter worships in its nave still. On the "
        "great screen the brass of Adam of Usk keeps, in the Cymraeg of medieval Gwent, the oldest epitaph in Cymraeg that John Rhŷs knew, "
        "the last word of the chronicler of Owain Glyndŵr’s rising, laid in the church of the town where he first drew "
        "breath.[[cite:lln-mw-usk,usp-adam-will,usp-cadw-church]]",
        "-> place-usk-castle.html | Usk Castle, home of the Clares and the Mortimers",
        "-> town-usk.html | Usk, the town",
        "-> person-adam-of-usk.html | Adam of Usk, buried in the priory church",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405, fought below the castle",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> story-elizabeth-mortimer-usk.html | Elizabeth Mortimer of Usk",
        "-> place-llanllugan-llanllyr.html | Llanllugan and Llanllyr nunneries",
        "-> place-llantarnam-abbey.html | Llantarnam Abbey, whose abbot fell at Pwll Melyn",
        "-> place-abergavenny-priory.html | St Mary’s Priory, Abergavenny",
        "-> place-caerleon.html | Caerleon, down the river",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yng nghanol Brynbuga, wrth y Twyn ac islaw bryn y castell, saif eglwys priordy’r Santes Fair. Am bedwar can "
        "mlynedd hi oedd eglwys tŷ o leianod Benedictaidd, yn enwog am ei gapel "
        "i Santes Radegund ac am ferched bonheddig Gwent a gymerodd y wisg yno. Mae corff yr eglwys a’i heil ogleddol wedi "
        "bod yn eglwys plwyf y dref byth er pan anfonwyd y lleianod ymaith yn 1536, mae ei phorthdy’n dal i sefyll yn Priory "
        "Street, ac ar ei sgrîn fawr mae pres Cymraeg Adda o Frynbuga, croniclydd gwrthryfel Owain Glyndŵr.[[cite:lln-mw-usk,usp-cadw-church,usp-cadw-gate]]",
        "|| Enw Saesneg | Usk Priory, St Mary’s Priory Church, Usk[[cite:lln-mw-usk]]",
        "|| Sefydlwyd | Cyn 1135, gan Richard de Clare; siarter Strongbow cyn 1176[[cite:usp-mw-found]]",
        "|| Urdd | Lleianod Benedictaidd, pump ar y dechrau, tair ar ddeg wedyn[[cite:lln-mw-usk]]",
        "|| Cysegrfa | Capel Santes Radegund, brenhines Ffrainc[[cite:usp-adam-petition,usp-mw-radegund]]",
        "|| Caewyd | 29 Awst 1536, dan y briores Ellen Williams[[cite:usp-mw-dissol]]",
        "|| Heddiw | Eglwys blwyf y Santes Fair a’r porthdy, y ddau’n Radd I[[cite:usp-cadw-church,usp-cadw-gate]]",
        "## Tref Gaerog ar Lan yr Afon",
        "Saif Brynbuga lle daw afon Wysg allan o’r bryniau i’w dyffryn llydan. Roedd gan y Rhufeiniaid gaer lengol yma, "
        "Burrium, ac mae ffos ogleddol y gaer honno’n dal i orwedd dan borthdy’r "
        "priordy.[[cite:usp-cadw-gate,cb17-coxe-usk]] Ni wêl Cadw unrhyw arwydd o eglwys ar y safle cyn dyfodiad y "
        "Normaniaid, ac mae’n cysylltu’r eglwys gyntaf, ar safle corff yr eglwys heddiw, â’r castell newydd ar y "
        "bryn.[[cite:usp-cadw-church]]",
        "Roedd y castell a’r arglwyddiaeth yn eiddo i deulu mawr Clare, arglwyddi Striguil, Cas-gwent, a ddaliai’r tir "
        "rhwng Wysg a Gwy.[[cite:usp-mw-found,cb17-coxe-usk]] Ni roddodd y Cymry’r tir hwn i fyny erioed. Yn y blynyddoedd "
        "wedi 1136 cipiodd Morgan ab Owain, arglwydd Cymreig Caerllion, Gastell Brynbuga, ac am gyfnod roedd y dref yn "
        "nwylo’r Cymry unwaith eto.[[cite:cb17-lloyd-usk]]",
        "-> place-usk-castle.html | Castell Brynbuga, ar y bryn uwchben y priordy",
        "## Teulu Clare a’u Lleianod",
        "Mae Monastic Wales yn cofnodi i Richard de Clare, arglwydd Clare, Tonbridge a Cheredigion, osod lleianod "
        "Benedictaidd ym Mrynbuga cyn 1135. Rhoddodd Richard de Clare diweddarach, Strongbow, iarll Penfro, a fu farw yn "
        "1176, siarter bwysig i’r priordy, a gadarnhawyd eto gan arglwyddes Clare yn 1330.[[cite:usp-mw-found]] Mae Cadw yn dyddio sefydlu’r "
        "lleiandy gan Strongbow rhwng 1154 a 1170, ac yn ychwanegu bod siarter y priordy’n rhan bwysig o gynllun tref "
        "Brynbuga ei hun.[[cite:usp-cadw-church]]",
        "Nid anghofiodd y lleianod eu sylfaenwyr. Cafodd William Coxe yn Tanner eu bod yn gweddïo dros ‘Syr Richard de "
        "Clare, a Gilbert ei fab, ieirll y Mers’, fel y gwŷr a sefydlodd eu tŷ.[[cite:usp-coxe]] Pump o leianod oedd yno ar "
        "y dechrau, a thair ar ddeg wedyn, a chysegrwyd y tŷ i’r Santes Fair.[[cite:lln-mw-usk]] Daw’r cofnod cynharaf "
        "o’r gymuned o 1246, pan gafodd drwydded i ethol priores newydd, a’r flwyddyn wedyn cafodd y briores "
        "lythyrau nawdd.[[cite:usp-mw-found]]",
        "## Eglwys ar Ffurf Eglwys Gadeiriol",
        "Roedd yr eglwys a gododd y lleianod yn un fawr i dref fechan. Ysgrifennodd Coxe ei bod ‘yn wreiddiol yn llawer "
        "mwy, ac wedi’i chodi ar ffurf eglwys gadeiriol’: safai’r tŵr sgwâr â’i fylchfur, sydd bellach ar y pen dwyreiniol, "
        "yn y canol unwaith, gan agor i groes a chôr.[[cite:usp-coxe]] Disgrifiodd Samuel Lewis hi yn 1848 fel eglwys o "
        "darddiad Eingl-Normanaidd, ‘yn wreiddiol ar ffurf croes’.[[cite:usp-lewis]] Mae corff yr eglwys a’r tŵr canol yn "
        "perthyn i’r oes gyntaf honno, ac mae bwâu crwn a phenigiau cregyn yr hen groesfa’n dal i sefyll yn y pen "
        "dwyreiniol.[[cite:usp-cadw-church]]",
        "O’r dechrau roedd yr eglwys yn gwasanaethu dwy gymuned. Roedd côr y lleianod yn y dwyrain, y tu hwnt i’r groesfa, "
        "ac yn y drydedd ganrif ar ddeg ychwanegwyd eil ogleddol i bobl y dref. Fe’i lledwyd yn y bymthegfed ganrif, ac mae’r "
        "tyllau yn y pileri’n dangos lle bu sgrîn unwaith rhwng corff yr eglwys a’r eil. Mae Cadw yn darllen piler mowldiog yn y "
        "gogledd-ddwyrain fel y ffin rhwng adran y lleianod a thair adran y bobl i’r gorllewin.[[cite:usp-cadw-church]]",
        "## Ymwelwyr, Tiroedd a Noddwyr",
        "Yn 1284 daeth yr Archesgob John Pecham o Gaergaint i Frynbuga ar ei daith drwy Gymru. Mynnai fod pob tŷ’n cadw "
        "trysorfa gyffredin ac yn archwilio’i gyfrifon yn rheolaidd, a gorchmynnodd i’r lleianod ddewis offeiriad profiadol "
        "i ofalu am eu materion, fel nad âi’r un lleian allan heb gydymaith addas nac aros mwy na thri neu bedwar diwrnod "
        "yn nhai lleygwyr.[[cite:usp-mw-pecham]]",
        "Ni fu’r priordy erioed yn gyfoethog mewn tir. Rhoddodd Taxatio’r brenin yn 1291 bedair erw ar hugain o dir âr "
        "iddo, ac o’i incwm o £42 6s dim ond £1 12s 8c a ddeuai o’i ystadau; deuai’r gweddill o eglwysi yn esgobaeth "
        "Llandaf, yn eu plith Rhaglan, Brynbuga a Llanbadog.[[cite:usp-mw-wealth]] Yn 1322 rhoddodd Edward II nawdd y tŷ "
        "i Hugh Despenser yr Ieuengaf, ynghyd â nawdd Abaty Llantarnam.[[cite:usp-mw-patrons]]",
        "Gwraig oedd ei gyfaill gorau. Daliai Elizabeth de Burgh, arglwyddes Clare, aeres iarll olaf teulu Clare a "
        "sylfaenydd Coleg Clare yng Nghaergrawnt, arglwyddiaeth Brynbuga, a hi a roddodd i’r dref ei siarter gyntaf.[[cite:cb17-coxe-usk,lln-mw-usk]] "
        "Yn 1330 cadarnhaodd siarter fawr Strongbow i’r lleianod, a thua 1360 gadawodd iddynt £6 13s 4c a dau frethyn "
        "aur.[[cite:usp-mw-patrons]]",
        "Gwnaeth ei hetifeddion, ieirll Mortimer y Mers, Frynbuga yn un o’u cartrefi. Ganed Roger Mortimer ym Mrynbuga yn "
        "1374, a phriores Brynbuga oedd ei fam fedydd.[[cite:cb17-coxe-usk]] Bu Edmund Mortimer, iarll y Mers, ac wedyn "
        "Rhisiart, dug Efrog, yn noddwyr y priordy yn eu tro.[[cite:usp-mw-patrons,lln-mw-usk]]",
        "-> story-elizabeth-mortimer-usk.html | Elizabeth Mortimer, a anwyd ym Mrynbuga",
        "## Capel Santes Radegund",
        "O fewn muriau’r priordy safai capel i Santes Radegund, ‘lleian wyryf, a fu unwaith yn frenhines Ffrainc’, fel y "
        "galwodd Adda o Frynbuga hi. Denai bererinion o bob rhan o Went. Yng ngeiriau Adda o Frynbuga, roedd gwŷr y wlad yn parchu’r capel "
        "yn fawr ac yn dod ato’n aml, ‘ac yn enwedig ar wyliau’r Pasg a’r Sulgwyn’.[[cite:usp-adam-petition,lln-mw-usk]]",
        "Cadwai’r lleianod ail santes hefyd. Dywed calendr a gopïwyd gan William Worcester yn y bymthegfed ganrif fod "
        "Santes Elaveta, gwyryf Brycheiniog, yn gorwedd yn eglwys y lleianod ym Mrynbuga: ‘Sta Elaveta virgo jacet in "
        "ecclesia apud Usque’.[[cite:sp-elined-lbs-more]] Felly cadwai gwragedd Brynbuga goffadwriaeth santes Gymreig o "
        "linach Brychan ochr yn ochr â brenhines Ffrainc.",
        "## Gwrthryfel Owain Glyndŵr",
        "Daeth y gwrthryfel mawr i Frynbuga’n gynnar. Clywodd Adda o Frynbuga yn Rhufain fod llu Owain wedi dymchwel "
        "cestyll yng Nghymru a’r Mers, Brynbuga, Caerllion a Chasnewydd yn eu plith.[[cite:t3c-adam-usk]] Llosgwyd y dref "
        "yn y blynyddoedd hynny, a chafodd Coxe fod ei hen siarter wedi’i dinistrio pan losgodd gwŷr Owain hi; yn ei "
        "amser ef roedd y bobl yn dal i ddangos tai adfeiliedig o gerrig nadd gan ddweud mai Glyndŵr a’u difrododd.[[cite:cb17-coxe-usk]]",
        "Yng ngwanwyn 1405 roedd gwŷr y brenin yn dal y castell, gyda’r Arglwydd Grey o Codnor a Syr John Greyndour y tu "
        "mewn, ac arweiniodd mab hynaf Owain, Gruffudd ab Owain, fyddin fawr yn ei erbyn.[[cite:bt-pwll-usk]] Ar 5 Mai "
        "ymladdwyd brwydr Pwll Melyn islaw’r castell. Ymladdodd gwŷr Gwent yn ddewr ac yn fedrus â’r waywffon a’r bwa; "
        "syrthiodd Tudur, brawd Owain, ar y maes, mor debyg i Owain nes i’r Saeson gredu ar y dechrau eu bod wedi lladd y "
        "tywysog ei hun; lladdwyd abad Llantarnam, a fu’n gwrando ar gyffes gwŷr Owain; a daliwyd Gruffudd yng Nghoed y "
        "Mynach, filltir a hanner o Frynbuga, a bu farw’n garcharor yn Nhŵr Llundain.[[cite:bt-wylie2-usk,bt-pwll-usk,ltm-mw-glyndwr]]",
        "Roedd y gost yn drwm iawn: ysgrifennodd Adda i dri chant o garcharorion gael eu dienyddio o flaen y castell. Eto o "
        "fewn misoedd glaniodd byddin o Ffrainc yn Aberdaugleddau i ymladd ochr yn ochr â’r Cymry, a daeth Owain i’w "
        "chyfarfod â llu mawr ac â llawenydd mawr.[[cite:bt-pwll-usk,bt-wylie2-usk]]",
        "-> battle-pwll-melyn.html | Brwydr Pwll Melyn, 1405",
        "Dioddefodd y lleianod gyda’u tref. Cyflwynodd Adda o Frynbuga, a oedd yn llys y pab ar y pryd, ddeiseb i’r pab yn "
        "dweud bod y rhyfeloedd wedi dwyn y tŷ i dlodi:",
        "> ‘owing to the burnings, spoilings, and other misfortunes which have been caused by the wars which raged in "
        "those parts, or otherwise, this same monastery hath come to such want that, unless ready help be forthwith found "
        "by your holiness, the sisterhood will be forced to beg for food and clothing.’ | Adda o Frynbuga, deiseb i’r pab "
        "(cyf. Thompson)",
        "Gofynnodd am faddeueb i bawb a ymwelai â chapel Santes Radegund ar ail ddydd y Pasg a’r Sulgwyn ac a roddai "
        "gymorth iddo, a chaniataodd y pab hi ‘am bum mlynedd a phum cyfnod o ddeugain diwrnod’, fel y nododd Adda, ‘fel y "
        "gwelir yn y capel hwnnw’.[[cite:usp-adam-petition,usp-mw-radegund]]",
        "## Adda o Frynbuga",
        "Mab y dref oedd Adda. Yn ei ddeiseb galwodd ei hun yn gaplan y pab ‘a anadlodd gyntaf yn yr un dref neu fwrdeistref, "
        "ac y mae rhai o’r un chwaeroliaeth o’i waed’, ac ysgrifennodd mai ‘dim ond gwyryfon o waed bonheddig’ a dderbynnid "
        "i’r tŷ hwn.[[cite:usp-adam-petition]] Rhoddodd Edmund Mortimer, arglwydd Brynbuga, fodd iddo astudio’r gyfraith "
        "yn Rhydychen, lle daeth yn ddoethur yn y gyfraith, ac mae ei gronicl Lladin, sy’n rhedeg hyd 1421, yn un o’r "
        "ffynonellau cyfoethocaf i wrthryfel Owain Glyndŵr.[[cite:pg-adam-dwb,t3c-adam-usk]]",
        "Nid anghofiodd ei eglwys erioed. Rhoddodd iddi lyfrau gwasanaeth a gwisgoedd wedi’u brodio â’i arfau, ‘ar faes "
        "du, dyn noeth yn palu’.[[cite:t3c-adam-usk]] Gofynnodd ei ewyllys, a ddyddiwyd 20 Ionawr 1430 ac a brofwyd ar 26 "
        "Mawrth 1430, am ei gladdu yn eglwys blwyf Brynbuga ‘o flaen delw’r Forwyn Fair Fendigaid’; gadawodd i’r eglwys "
        "lyfr ar ystyr y gwasanaethau, 3s 4c i’r ficer, ac 20c i bob lleian yn y priordy.[[cite:usp-adam-will,usp-mw-radegund]] "
        "Bu farw’n gynnar yn 1430 a’i gladdu yn eglwys y priordy.[[cite:pg-adam-dwb]]",
        "## Y Pres Cymraeg",
        "Mae ei feddargraff yno o hyd: stribed hir a chul o bres, wedi’i engrafu mewn dwy linell ac wedi’i osod heddiw ar y "
        "sgrîn fawr.[[cite:usp-adam-will,usp-cadw-church]] Am genedlaethau bu’n benbleth i’r ysgolheigion. Yn 1773 "
        "argraffodd William Harris ddarlleniad Dr Wotton ohono fel beddargraff ‘Selyf y Seryddwr’, pennaeth ysgol o ddau gant o athronwyr yng Nghaerllion, "
        "a nododd Coxe, a’i gwelodd wedi’i hoelio ar sedd ger y gangell, mai barn y beirniaid gorau ar y Gymraeg oedd ei "
        "fod yn gwbl Gymraeg, yn iaith Gwent yr Oesoedd Canol.[[cite:usp-coxe,usp-adam-will]]",
        "Yn 1885 enwodd y Canon D. R. Thomas ef yn feddargraff y croniclydd, a gellir darllen yr enw ‘adam yske’ "
        "arno’n eglur. Gosododd yr Athro John Rhŷs ef mewn Cymraeg diweddar ar fesur y cywydd:[[cite:usp-adam-will,pg-adam-dwb]]",
        "> Selyf synnwyr syniasai / Adam Ysk ef a wiscai / Dug gymod, doctor cymen / Llen a ’leuai llawn olau. | Pres Adda "
        "o Frynbuga, fel y’i darllenwyd gan John Rhŷs",
        "Rhoddodd Rhŷs ef yn Saesneg fel doethineb a fyfyriodd Selyf, a wisgwyd gan Adda o Frynbuga; daeth â chymod, "
        "doethur cymen; ffagl lawn olau a gyneuodd ym myd llên. Galwodd ef ‘y beddargraff hynaf y clywais amdano wedi’i "
        "ysgrifennu yn Gymraeg’, cofnod gwerthfawr o Gymraeg Gwent yn yr Oesoedd Canol.[[cite:usp-adam-will]]",
        "-> person-adam-of-usk.html | Adda o Frynbuga, croniclydd",
        "## Y Prioresau Olaf",
        "Roedd pererinion a phobl y dref yn dal i garu eglwys y lleianod yn ei blynyddoedd olaf. Yn 1514 gofynnodd William "
        "Bakere yn ei ewyllys am gael ei gladdu o flaen delw ‘Mair Fendigaid y Priordy’.[[cite:usp-mw-late]] Ddwy flynedd "
        "wedyn bu ymryson am swydd y briores rhwng Joan Harryman a Catherine Kemmys, ac ar 12 Mehefin 1516 cadarnhaodd "
        "comisiwn y pab Joan Harryman, a welir yn briores ym mis Hydref 1518.[[cite:usp-mw-late]]",
        "Rhoddodd Valor Ecclesiasticus y brenin, tua 1535, incwm clir y priordy yn £55, felly syrthiodd ymhlith y tai lleiaf "
        "a gaeodd y brenin.[[cite:usp-mw-wealth]] Fe’i harolygwyd ym Mehefin 1536. Cafodd y briores, Ellen Williams, "
        "bensiwn ar 28 Mehefin, ac ar 29 Awst 1536 caewyd y priordy gan y brenin, gydag Ellen a phump o leianod eraill yn "
        "dal i fyw yno. Ym mis Rhagfyr cafodd ganiatâd i adael y bywyd crefyddol, a phrisiwyd y plwm ar y toeau ar ychydig "
        "dros £52.[[cite:usp-mw-dissol]]",
        "## Y Plwyf yn Cadw’i Eglwys",
        "Cadwodd pobl Brynbuga eu rhan hwy o’r eglwys. Daeth corff yr eglwys a’r eil ogleddol, a fu’n eiddo iddynt erioed, "
        "yn eglwys plwyf y dref, fel y maent o hyd, a thynnwyd cangell y lleianod i lawr.[[cite:usp-mw-dissol,usp-cadw-church]] "
        "Dyna pam mae’r tŵr bellach ar y pen dwyreiniol, a pham y gellir olrhain llinellau serth toeau’r groes a’r gangell "
        "goll ar ei furiau.[[cite:usp-cadw-church,usp-coxe]]",
        "Rhoddwyd safle’r priordy i Roger Williams o Langybi, taid Syr Trevor Williams.[[cite:usp-coxe]] Yn amser Coxe roedd "
        "hen adeiladau’r lleianod i’r de-ddwyrain o’r tŵr yn ffermdy, a’r ffordd iddo drwy borth bwa crwn o’r fynwent, ac "
        "mewn ystafell ar y llawr cyntaf cadwyd ffris o ddeg ar hugain o arwyddion ac arfbeisiau, a gymerodd Coxe yn "
        "arfau sylfaenwyr a chymwynaswyr y priordy ac arglwyddi’r castell.[[cite:usp-coxe]] Mae Cadw yn cofnodi mai’r tŷ oedd cartref teulu "
        "Jones am ddwy ganrif a hanner wedi i’r lleianod fynd.[[cite:usp-cadw-house]]",
        "Ailgodwyd y tŷ sydd bellach i’r de o’r eglwys, The Priory, yn 1868 gan J. Nevill o’r Fenni a’i helaethu yn 1894, "
        "gan ailddefnyddio llawer o hen gerrig; dywedodd adroddiad o’r cyfnod ei fod ‘yn rhannol yn cadw ei hen arddull "
        "bensaernïol’. Bu botanegydd o’r enw Rickard yn byw yno yn y bedwaredd ganrif ar bymtheg gan blannu coed "
        "egsotig, lletywyd milwyr Americanaidd yno yn yr Ail Ryfel Byd, ac mae ei adain orllewinol heb do ers tân.[[cite:usp-cadw-house]]",
        "## Porthdy’r Priordy",
        "Saif porthdy’r priordy wrth fynedfa’r fynwent, yn wynebu i fyny Priory Street tuag at Sgwâr y Twyn. Mae’n perthyn "
        "i ddiwedd yr Oesoedd Canol, i’r unfed ganrif ar bymtheg, wedi’i godi o rwbel carreg dan do o deils carreg, gyda "
        "phorth bron yn gron wedi’i gau gan ddwy gât bren â rhwyllwaith Gothig drwyddynt, ac uwch ei ben ffenestr o bedair "
        "chwarel bigfain. Yn y bedwaredd ganrif ar bymtheg defnyddid yr ystafell uwchben y porth i chwarae snwcer.[[cite:usp-cadw-gate]]",
        "Fe’i rhestrwyd yn Radd I yn 1953 fel porthdy mynachaidd prin a bron yn gyflawn, ac mae’n heneb gofrestredig hefyd.[[cite:usp-cadw-gate]] "
        "Ym Mrynbuga mae’r "
        "porth y cerddai’r lleianod a’u hymwelwyr drwyddo’n dal i agor i’r stryd.[[cite:usp-cadw-gate,lln-mw-usk]]",
        "## Y Tu Mewn i’r Santes Fair Heddiw",
        "Eir i mewn i’r eglwys o’r gogledd-orllewin drwy un o ddau gyntedd ysblennydd o ddiwedd yr Oesoedd Canol, gyda "
        "bwâu crocedog, tyredau bychain, gargoiliau a chromen o asennau lierne y tu mewn; mae Cadw yn eu cysylltu â Syr "
        "William Herbert o Raglan, a fu farw yn 1469.[[cite:usp-cadw-church]] Y tu mewn, mae pileri crwn yn cario’r arcêd "
        "ogleddol, a’r bedyddfaen yw powlen sgwâr ddofn y ddeuddegfed ganrif.[[cite:usp-cadw-church]]",
        "Ar draws yr eglwys gyfan rhed y sgrîn Berpendicwlar fawr, pedair adran ar bymtheg i gyd, gydag agoriadau "
        "dyfnion o rwyllwaith a thrawst y grog wedi’i gerfio â phedwar band o addurn, a fu unwaith yn cario’r llofft grog. "
        "Mae pres Adda o Frynbuga o’r bymthegfed ganrif wedi’i osod arni.[[cite:usp-cadw-church]] Yr hen gangell yw adran "
        "ddwyreiniol corff yr eglwys bellach, a’r gofod dan yr hen dŵr canol, a gafodd ei gromen gan T. H. Wyatt yn 1844, "
        "yw’r cysegr.[[cite:usp-cadw-church]]",
        "Ychwanegodd y canrifoedd diweddarach eu cyfoeth eu hunain. Ar ddechrau’r bedwaredd ganrif ar bymtheg cadwai’r "
        "festri ogleddol ysgol ramadeg ac ysgol ysgrifennu’r dref, a sefydlwyd o gymynrodd Roger Edwards yn 1621.[[cite:usp-cadw-church,usp-lewis]] "
        "Adferodd G. E. Halliday, pensaer esgobaeth Llandaf, yr eglwys tua 1900, a chyda’r gwaith hwnnw daeth yr organ "
        "gain a gynlluniwyd yn 1862 i Eglwys Gadeiriol Llandaf gan Prichard a Seddon, a’i phibau wedi’u paentio’n "
        "lliwgar.[[cite:usp-cadw-church]] Mae ffenestr o’r Esgyniad gan Joseph Bell, o 1886, yn nodi diwedd hen gorfforaeth "
        "tref Brynbuga.[[cite:usp-cadw-church]]",
        "-> town-usk.html | Brynbuga, y dref",
        "## Tŷ o Wragedd yng Ngwent",
        "Roedd Brynbuga’n dŷ o wragedd crefyddol yng Nghymru’r Oesoedd Canol, fel lleiandai Sistersaidd Llanllugan a "
        "Llanllŷr, ac mae ei eglwys yn dal i gael ei defnyddio.[[cite:lln-mw-usk,usp-mw-dissol]] Deuai "
        "ei leianod o deuluoedd Gwent, fel perthnasau Adda o Frynbuga ei hun, a safodd ei briores yn fam fedydd i un o "
        "etifeddion y Mortimeriaid.[[cite:usp-adam-petition,cb17-coxe-usk]]",
        "-> place-llanllugan-llanllyr.html | Llanllugan a Llanllŷr, lleianod Sistersaidd Cymru",
        "Dechreuodd priordy’r Santes Fair ym Mrynbuga fel rhodd gan deulu Clare a daeth i ben trwy orchymyn y brenin yn "
        "1536, ond ni pheidiodd ei eglwys â chael ei defnyddio erioed. Bu’r lleianod yn gweddïo ynddi am bedair canrif, "
        "deuai pobl Gwent i’w chapel i Santes Radegund adeg y Pasg a’r Sulgwyn, ac mae’r dref a dyfodd o gwmpas ei siarter "
        "yn addoli yng nghorff yr eglwys o hyd. Ar y sgrîn fawr mae pres Adda o Frynbuga’n cadw, yng Nghymraeg Gwent yr "
        "Oesoedd Canol, y beddargraff Cymraeg hynaf a wyddai John Rhŷs, gair olaf croniclydd gwrthryfel Owain Glyndŵr, a osodwyd "
        "yn eglwys y dref lle tynnodd ei anadl gyntaf.[[cite:lln-mw-usk,usp-adam-will,usp-cadw-church]]",
        "-> place-usk-castle.html | Castell Brynbuga, cartref teulu Clare a’r Mortimeriaid",
        "-> town-usk.html | Brynbuga, y dref",
        "-> person-adam-of-usk.html | Adda o Frynbuga, a gladdwyd yn eglwys y priordy",
        "-> battle-pwll-melyn.html | Pwll Melyn, 1405, a ymladdwyd islaw’r castell",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> story-elizabeth-mortimer-usk.html | Elizabeth Mortimer o Frynbuga",
        "-> place-llanllugan-llanllyr.html | Lleiandai Llanllugan a Llanllŷr",
        "-> place-llantarnam-abbey.html | Abaty Llantarnam, y syrthiodd ei abad ym Mhwll Melyn",
        "-> place-abergavenny-priory.html | Priordy’r Santes Fair, y Fenni",
        "-> place-caerleon.html | Caerllion, i lawr yr afon",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
