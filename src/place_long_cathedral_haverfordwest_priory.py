"""Haverfordwest Priory, the Augustinian priory of St Mary and St Thomas the Martyr at Haverfordwest, Priordy Hwlffordd:
the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in
Wales"). Same format as src/place_long.py; the place id is "haverfordwest-priory" (a new place: its line in
src/places2.py, its card and its picture are added by the coordinator). The town has its own page, town-haverfordwest.html,
and the castle place-haverfordwest-castle.html; this page tells the canons' priory by the Western Cleddau.

New sources, prefix hwp- (read 1 Jan 2027): Monastic Wales, site 44 (Haverfordwest, Augustinian) with its event records
202, 203, 204, 278, 521, 522, 688, 689 and 703; Cadw's scheduled-monument report PE017 (record 2655) and listed-building
report 12240; Richard Fenton, A Historical Tour through Pembrokeshire (1811), pp. 207–208 and 219–220; the Dictionary of
Welsh Biography on William Barlow and his brothers. Earlier keys reused: cf-rdyf-lloyd-v2, cf-rdyf-gerald,
cf-rdyf-lewis-hav, cf-rdyf-cadw-priory, b3g-brut-1220, b3g-lloyd-1220, g20-ogs-pembs, g03-ogs-1405, cb27-cadw-cresswell.
Middle way: the founding is given as Cadw gives it (about 1200, by Robert fitz Richard) with Monastic Wales's 1203–1210
beside it. The closing is dated as Monastic Wales dates it from Sybil Jack's study of the dissolution dates: surveyed at the
beginning of October 1536, dissolved on 19 February 1537 (Cadw's short reports say 1536, the year of the Act). The number
of canons at the end follows Monastic Wales (the prior and four canons; Cadw's listed-building report says two). Robert's
death year is left out: Lloyd and Cadw's listed-building report give 1211, the scheduled-monument report 1213."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_CADW_BY = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_CADW_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_CADW_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_FEN_BY = ("Richard Fenton, A Historical Tour through Pembrokeshire (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
           "Richard Fenton, A Historical Tour through Pembrokeshire (Llundain: Longman, Hurst, Rees and Orme, 1811); Internet Archive")
_FEN = "https://archive.org/stream/b22013179/b22013179_djvu.txt"

CITES["hwp-mw-site"] = src(
    "Monastic Wales: Haverfordwest Priory", "Monastic Wales: Priordy Hwlffordd",
    "Site details: Haverfordwest (Priory), Augustinian Canons",
    _MW_BY[0], _MW_BY[1],
    "Haverfordwest Priory was seemingly founded by Robert fitz Richard, the grandson of Thancard of Haverford; the house "
    "was situated just outside the town of Haverfordwest, which had been established some seventy years before; the priory "
    "evidently had an uneventful history and escaped the ravages of warfare and rebellion. Substantial remains of the church "
    "and claustral buildings date from the thirteenth century; excavations uncovered the only surviving medieval garden in "
    "Britain. Dedicated to St Thomas and St Mary; medieval diocese of St David’s; lordship at foundation Pembroke; owned by "
    "Cadw.",
    "Ymddengys mai Robert fab Richard, ŵyr Tancard o Hwlffordd, a sefydlodd Briordy Hwlffordd; safai’r tŷ ychydig y tu "
    "allan i dref Hwlffordd, a sefydlwyd tua saith deg mlynedd ynghynt; cafodd y priordy hanes tawel a dihangodd rhag "
    "difrod rhyfel a gwrthryfel. Mae olion sylweddol yr eglwys a’r adeiladau o amgylch y clas o’r drydedd ganrif ar ddeg; "
    "datgelodd y cloddio yr unig ardd ganoloesol sydd wedi goroesi ym Mhrydain. Cysegrwyd i Sant Thomas a’r Santes Fair; "
    "esgobaeth ganoloesol Tyddewi; arglwyddiaeth adeg y sefydlu: Penfro; yn eiddo i Cadw.",
    url=_MW + "site/44")

CITES["hwp-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu",
    "Event detail for site: Haverfordwest, pre 1210: Foundation; 1210x1230: Building work",
    _MW_BY[0], _MW_BY[1],
    "The priory may have been founded as early as 1180 but was likely established 1203x1210; the only document on its "
    "foundation is a royal charter of 1331 confirming Robert fitz Richard’s gifts; Gerald of Wales (1188) mentions the "
    "castle but not the priory. Cowley links the foundation with the memory of the hermit Caradog, whose hermitage was near "
    "the priory: Robert’s grandfather Thancard persecuted Caradog, his father supported him. The house stood on the west "
    "bank of the Cleddau in low-lying marshland, vulnerable to flooding, so the site was drained and raised before building "
    "began (event 202). The church and main claustral buildings were built in the early thirteenth century (event 521).",
    "Efallai i’r priordy gael ei sefydlu mor gynnar â 1180 ond fe’i sefydlwyd yn fwyaf tebygol rhwng 1203 a 1210; yr unig "
    "ddogfen am ei sefydlu yw siarter frenhinol 1331 yn cadarnhau rhoddion Robert fab Richard; mae Gerallt Gymro (1188) yn "
    "sôn am y castell ond nid am y priordy. Mae Cowley yn cysylltu’r sefydlu â chof y meudwy Caradog, yr oedd ei feudwyfa "
    "ger y priordy: erlidiodd Tancard, taid Robert, Garadog, ond cefnogodd ei dad ef. Safai’r tŷ ar lan orllewinol y "
    "Gleddau mewn tir corsiog isel, agored i lifogydd, felly draeniwyd y safle a’i godi cyn dechrau adeiladu (digwyddiad "
    "202). Codwyd yr eglwys a’r prif adeiladau o amgylch y clas ar ddechrau’r drydedd ganrif ar ddeg (digwyddiad 521).",
    url=_MW + "event/202")

CITES["hwp-mw-pecham"] = src(
    "Monastic Wales: Pecham’s visitation", "Monastic Wales: ymweliad Pecham",
    "Event detail for site: Haverfordwest, 1284: Visitation",
    _MW_BY[0], _MW_BY[1],
    "Archbishop Pecham instructed that all the canons, including the prior, should eat together in the refectory and give "
    "their leftovers as alms to the poor; meat-eating was to be restricted, swearing punished and the admission of outsiders "
    "controlled; the prior was to attend Compline with the brethren and take a full part in the common life, absent only "
    "when entertaining an important guest who could benefit the house; two of the brethren were appointed treasurers.",
    "Gorchmynnodd yr Archesgob Pecham fod yr holl ganoniaid, y prior yn eu plith, i fwyta gyda’i gilydd yn y ffreutur a "
    "rhoi’r bwyd dros ben yn elusen i’r tlodion; roedd bwyta cig i’w gyfyngu, rhegi i’w gosbi a mynediad dieithriaid i’w "
    "reoli; roedd y prior i fynychu’r Cwmplin gyda’r brodyr a chymryd rhan lawn yn y bywyd cyffredin, gan fod yn absennol "
    "dim ond wrth groesawu gwestai pwysig a allai fod o les i’r tŷ; penodwyd dau o’r brodyr yn drysoryddion.",
    url=_MW + "event/204")

CITES["hwp-mw-wealth"] = src(
    "Monastic Wales: wealth", "Monastic Wales: cyfoeth",
    "Event detail for site: Haverfordwest, c. 1291: Wealth; c. 1535: Wealth",
    _MW_BY[0], _MW_BY[1],
    "The Taxatio Ecclesiastica of about 1291 assessed the priory’s net income as £17 6s 8d, all of it from temporalities "
    "(event 703). According to the Valor Ecclesiasticus of about 1535 its wealth was £133 11s 1d, of which £103 18s 1d came "
    "from spiritualities and £29 13s 0d from temporalities (event 689).",
    "Rhoddodd y Taxatio Ecclesiastica tua 1291 incwm clir y priordy yn £17 6s 8c, y cyfan o eiddo tymhorol (digwyddiad "
    "703). Yn ôl y Valor Ecclesiasticus tua 1535 roedd ei gyfoeth yn £133 11s 1c, gyda £103 18s 1c o eiddo ysbrydol a "
    "£29 13s 0c o eiddo tymhorol (digwyddiad 689).",
    url=_MW + "event/689")

CITES["hwp-mw-1381"] = src(
    "Monastic Wales: the clerical poll tax", "Monastic Wales: treth y pen ar y clerigwyr",
    "Event detail for site: Haverfordwest, 1381: Clerical poll tax",
    _MW_BY[0], _MW_BY[1],
    "The prior, John Fewir, and five canons, John Crappol, Richard Deke, John Cornoke, Philip Cader and John Andrews, were "
    "each to pay a tax of 6s 8d (The National Archives, Exchequer, King’s Remembrancer, Clerical Subsidies).",
    "Roedd y prior, John Fewir, a phum canon, John Crappol, Richard Deke, John Cornoke, Philip Cader a John Andrews, i dalu "
    "treth o 6s 8c yr un (Yr Archifau Gwladol, y Trysorlys, Clerical Subsidies).",
    url=_MW + "event/278")

CITES["hwp-mw-1450"] = src(
    "Monastic Wales: the fifteenth century", "Monastic Wales: y bymthegfed ganrif",
    "Event detail for site: Haverfordwest, c. 1450: Prosperity",
    _MW_BY[0], _MW_BY[1],
    "At this time the house was flourishing. Extensive building work was undertaken: the cloister was remodelled and an "
    "elaborate vault inserted in the chapter house; ornate gardens were created on the riverside and a tower added at the "
    "east end of the nave.",
    "Roedd y tŷ’n ffynnu bryd hynny. Gwnaed gwaith adeiladu helaeth: ailwampiwyd y clas a gosodwyd cromen gywrain yn y "
    "cabidyldy; crëwyd gerddi addurnol ar lan yr afon ac ychwanegwyd tŵr ym mhen dwyreiniol corff yr eglwys.",
    url=_MW + "event/522")

CITES["hwp-mw-barlow"] = src(
    "Monastic Wales: William Barlow", "Monastic Wales: William Barlow",
    "Event detail for site: Haverfordwest, 1534: Act of Supremacy",
    _MW_BY[0], _MW_BY[1],
    "William Barlow was prior in 1534 and signed the Act of Supremacy, acknowledging Henry VIII’s authority over the pope "
    "(Letters and Papers of Henry VIII, vol. 7, no. 124 (19)).",
    "Roedd William Barlow yn brior yn 1534 a llofnododd y Ddeddf Goruchafiaeth, gan gydnabod awdurdod Harri VIII uwchlaw’r "
    "pab (Letters and Papers of Henry VIII, cyf. 7, rhif 124 (19)).",
    url=_MW + "event/688")

CITES["hwp-mw-dissol"] = src(
    "Monastic Wales: the dissolution", "Monastic Wales: y diddymu",
    "Event detail for site: Haverfordwest, 1537: Dissolution",
    _MW_BY[0], _MW_BY[1],
    "The priory was surveyed at the beginning of October 1536 and dissolved under the Act of Suppression on 19 February "
    "1537 (Sybil Jack, Bulletin of the Institute of Historical Research, 1970). Only four canons were then living at "
    "Haverfordwest with Prior Bathowe (Batho, Bathoo). The site was acquired by Richard and Thomas Barlow, brothers of "
    "Bishop William of St David’s, and later came to Sir John Perrot (died 1592), who seemingly used stone from it to repair "
    "his house at Haroldston. In State Care since 1982, managed by Cadw. Excavations recovered moulds used at the "
    "Dissolution, when lead was melted and made into ingots.",
    "Arolygwyd y priordy ddechrau Hydref 1536 a’i ddiddymu dan y Ddeddf Ddiddymu ar 19 Chwefror 1537 (Sybil Jack, Bulletin "
    "of the Institute of Historical Research, 1970). Pedwar canon yn unig oedd yn byw yn Hwlffordd bryd hynny gyda’r Prior "
    "Bathowe (Batho, Bathoo). Prynwyd y safle gan Richard a Thomas Barlow, brodyr yr Esgob William o Dyddewi, a daeth wedyn "
    "i Syr John Perrot (m. 1592), a ddefnyddiodd ei gerrig, mae’n debyg, i drwsio ei dŷ yn Haroldston. Yng ngofal y "
    "wladwriaeth ers 1982, dan reolaeth Cadw. Cafwyd yn y cloddio fowldiau a ddefnyddiwyd adeg y Diddymu, pan doddwyd y "
    "plwm a’i wneud yn ingotau.",
    url=_MW + "event/203")

CITES["hwp-cadw-sam"] = src(
    "Cadw, scheduled monument PE017", "Cadw, heneb gofrestredig PE017",
    "Haverfordwest Priory (scheduled monument PE017): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Founded c 1200 by Robert fitz Richard of Haverford, a knight in the train of William Marshal, earl of Pembroke, on the "
    "banks of the Cleddau about half a mile south of the medieval town; claustral buildings of the early thirteenth century "
    "built up on made ground from quarrying the slope to the west; little changed except for embellishment in the "
    "mid-fifteenth century at the height of its prosperity; suppressed at the dissolution; then the Barlows, then by "
    "exchange Sir John Perrot, who is believed to have used its stone at Haroldston; industrial premises in the eighteenth "
    "century; thoroughly excavated and conserved in the 1980s. Cruciform church of local gritstone and limestone with "
    "imported Bath stone for decorative work; main entrance unusually in the north wall of the nave; great west window; a "
    "square tower inserted in the fifteenth century at the east end of the nave, fallen by the early eighteenth century; "
    "chapels in both transepts, the south keeping its altar, a sedile, a piscina and the door to the night stair; three "
    "steps to the high altar; a spiral stair in the north-west buttress. Chapter house with wall benches and a floor of "
    "buff and green tiles; a central plinth marks the grave of an important benefactor, where pieces of a broken "
    "thirteenth-century effigy of a knight in armour were found; vaulted in the fifteenth century on finely carved "
    "corbels. Between the priory and the river a garden laid out in a strict grid, now shown by modern raised beds.",
    "Sefydlwyd tua 1200 gan Robert fab Richard o Hwlffordd, marchog yng ngosgordd William Marshal, iarll Penfro, ar lan y "
    "Gleddau tua hanner milltir i’r de o’r dref ganoloesol; adeiladau’r clas o ddechrau’r drydedd ganrif ar ddeg wedi’u "
    "codi ar dir a wnaed o gloddio’r llethr i’r gorllewin; ychydig o newid ar wahân i addurno yng nghanol y bymthegfed "
    "ganrif ar anterth ei lwyddiant; ei ddiddymu; yna’r Barlowiaid, yna drwy gyfnewid Syr John Perrot, y credir iddo "
    "ddefnyddio ei gerrig yn Haroldston; safleoedd diwydiannol yn y ddeunawfed ganrif; ei gloddio a’i warchod yn drylwyr yn "
    "yr 1980au. Eglwys ar ffurf croes o gritfaen a chalchfaen lleol gyda charreg Caerfaddon wedi’i mewnforio ar gyfer "
    "addurn; y brif fynedfa, yn anarferol, ym mur gogleddol corff yr eglwys; ffenestr orllewinol fawr; tŵr sgwâr a osodwyd "
    "yn y bymthegfed ganrif ym mhen dwyreiniol corff yr eglwys, wedi syrthio erbyn dechrau’r ddeunawfed ganrif; capeli yn "
    "y ddwy groesfa, a’r un ddeheuol yn cadw ei hallor, sedile, piscina a’r drws i risiau’r nos; tri gris at yr uchel "
    "allor; grisiau tro yn y bwtres gogledd-orllewinol. Cabidyldy â meinciau ar hyd y muriau a llawr o deils llwydfelyn a "
    "gwyrdd; mae plinth canolog yn nodi bedd noddwr pwysig, lle cafwyd darnau o ddelw doredig o farchog mewn arfwisg o’r "
    "drydedd ganrif ar ddeg; cromen y bymthegfed ganrif ar gorbelau wedi’u cerfio’n gain. Rhwng y priordy a’r afon, gardd "
    "wedi’i gosod mewn grid caeth, a ddangosir heddiw gan welyau uchel modern.",
    url=_CADW_SAM + "2655")

CITES["hwp-cadw-lb"] = src(
    "Cadw, listed building 12240", "Cadw, adeilad rhestredig 12240",
    "Remains of Priory of Saint Mary and Saint Thomas the Martyr, Haverfordwest (listed building 12240, Grade I): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Ruins of an Augustinian priory founded c1200–10 by Robert fitz Richard, grandson of Tancred, the founder of "
    "Haverfordwest castle; later deeds give Robert fitz Tancred as founder but Robert fitz Richard is meant; he is mentioned "
    "in 1204, confirmed in his rights by King John in 1207 and ejected in 1210. The site was robbed for building stone and "
    "used as a smithy and tannery at various times; bought by the Gild of Freemen of Haverfordwest in 1981 and given to the "
    "state for conservation; consolidated about 2000, with restored medieval gardens. Aisleless nave, transepts and chancel, "
    "cloister to the south of the nave and chapter house to the south of the south transept; the principal standing parts "
    "are the two transepts and the south-west corner of the nave.",
    "Adfeilion priordy Awstinaidd a sefydlwyd tua 1200–10 gan Robert fab Richard, ŵyr Tancard, sylfaenydd castell "
    "Hwlffordd; mae gweithredoedd diweddarach yn enwi Robert fab Tancard yn sylfaenydd ond Robert fab Richard a olygir; "
    "sonnir amdano yn 1204, cadarnhawyd ei hawliau gan y Brenin John yn 1207 a’i droi allan yn 1210. Ysbeiliwyd y safle am "
    "gerrig adeiladu a’i ddefnyddio’n efail ac yn danerdy ar wahanol adegau; fe’i prynwyd gan Urdd Rhyddfreinwyr Hwlffordd "
    "yn 1981 a’i roi i’r wladwriaeth i’w warchod; cadarnhawyd y muriau tua 2000, gyda gerddi canoloesol wedi’u hadfer. Corff "
    "heb eiliau, croesfeydd a changell, y clas i’r de o gorff yr eglwys a’r cabidyldy i’r de o’r groesfa ddeheuol; y prif "
    "rannau sy’n sefyll yw’r ddwy groesfa a chornel dde-orllewinol corff yr eglwys.",
    url=_CADW_LB + "12240")

CITES["hwp-fenton"] = src(
    "Fenton, Pembrokeshire, 1811", "Fenton, Sir Benfro, 1811",
    "A Historical Tour through Pembrokeshire, pp. 207–208 and 219–220: Haverfordwest",
    _FEN_BY[0], _FEN_BY[1],
    "Without the town, on the banks of the river in a meadow below the quays, a priory of black canons dedicated to St Mary "
    "and St Thomas the Martyr, founded and liberally endowed by Robert de Hwlfordd, first lord of Haverfordwest, son of "
    "Richard fitz Tancred; the endowment was several advowsons and tithes within his barony, confirmed by Edward III; valued "
    "at £133 11s 1d in the 26th year of Henry VIII, granted at the dissolution to Roger and Thomas Barlow. The whole "
    "establishment ‘must have been very extensive, and inferior to none in Wales, but Strata Florida, and Neath’; the church "
    "a large cruciform pile with a tower in the centre, about 160 feet from east to west, transepts 88 feet, nave and "
    "chancel 26 feet broad, walls 5 feet thick; the chancel had three lancet windows like those of Salisbury on each side. "
    "Outside the north transept there was a vessel on the stocks, and a grove of masts in the river by the quays. "
    "(p. 220) The Annals of St Davids record about 1225 the ‘novum opus majoris ecclesiae S. Thomae Haverfordiae’, which "
    "some of the best antiquaries take to be the priory church, dedicated to St Thomas the Martyr.",
    "Y tu allan i’r dref, ar lan yr afon mewn dôl islaw’r ceiau, priordy o ganoniaid duon wedi’i gysegru i’r Santes Fair a "
    "Sant Thomas y Merthyr, a sefydlwyd ac a waddolwyd yn hael gan Robert o Hwlffordd, arglwydd cyntaf Hwlffordd, mab "
    "Richard fab Tancard; y gwaddol oedd sawl hawl i benodi offeiriad a degymau o fewn ei farwniaeth, a gadarnhawyd gan "
    "Edward III; fe’i prisiwyd yn £133 11s 1c ym mlwyddyn 26 Harri VIII, a’i roi adeg y diddymu i Roger a Thomas Barlow. "
    "Rhaid bod y sefydliad cyfan yn helaeth iawn, heb ei ail yng Nghymru ond Ystrad Fflur a Nedd; yr eglwys yn adeilad "
    "mawr ar ffurf croes gyda thŵr yn y canol, tua 160 troedfedd o’r dwyrain i’r gorllewin, y croesfeydd yn 88 troedfedd, "
    "corff yr eglwys a’r gangell yn 26 troedfedd o led, y muriau’n 5 troedfedd o drwch; roedd gan y gangell dair ffenestr "
    "fain fel rhai Caersallog ar bob ochr. Y tu allan i’r groesfa ogleddol roedd llong ar y stociau, a choedwig o hwylbrennau "
    "yn yr afon wrth y ceiau. (t. 220) Cofnoda Annales Menevenses tua 1225 y ‘novum opus majoris ecclesiae S. Thomae "
    "Haverfordiae’, a gymerir gan rai o’r hynafiaethwyr gorau’n eglwys y priordy, a gysegrwyd i Sant Thomas y Merthyr.",
    url=_FEN)

CITES["hwp-dwb-barlow"] = src(
    "Dictionary of Welsh Biography: William Barlow", "Y Bywgraffiadur: William Barlow",
    "BARLOW, WILLIAM (1499?–1568), bishop; with his brothers Roger and Thomas Barlow",
    "Glanmor Williams, Dictionary of Welsh Biography, National Library of Wales",
    "Glanmor Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "An Austin canon; through Anne Boleyn’s patronage he became prior of Haverfordwest in 1534, moved to Bisham in 1535, "
    "was elected bishop of St Asaph in January 1536 and translated to St Davids forthwith; founded Christ College, Brecon, "
    "in 1542. In 1546 his brothers Roger Barlow, merchant and discoverer, founder of the family of Slebech, and Thomas "
    "Barlow, rector of Catfield, bought the lands of the preceptory of Slebech and the priory of Haverfordwest, and the "
    "house of the Black Friars there.",
    "Canon Awstinaidd; drwy nawdd Anne Boleyn daeth yn brior Hwlffordd yn 1534, symudodd i Bisham yn 1535, fe’i etholwyd "
    "yn esgob Llanelwy yn Ionawr 1536 a’i drosglwyddo i Dyddewi ar unwaith; sefydlodd Goleg Crist, Aberhonddu, yn 1542. Yn "
    "1546 prynodd ei frodyr Roger Barlow, masnachwr a darganfyddwr, sylfaenydd teulu Slebets, a Thomas Barlow, rheithor "
    "Catfield, diroedd preseptori Slebets a phriordy Hwlffordd, a thŷ’r Brodyr Duon yno.",
    url="https://biography.wales/article/s-BARL-WIL-1499")

CITES["hwp-cadw-visit"] = src(
    "Cadw, Haverfordwest Priory: visiting", "Cadw, Priordy Hwlffordd: ymweld",
    "Haverfordwest Priory, visitor page",
    _CADW_BY[0], _CADW_BY[1],
    "Excavations begun in the 1980s revealed many long-hidden secrets of this ruined priory on the banks of the River "
    "Cleddau just outside Haverfordwest’s town walls; parts of the church (including the site of the high altar), chapter "
    "house and cloister can be seen. The priory’s star feature is its restored garden, the only surviving ecclesiastical "
    "medieval garden in Britain, replanted to resemble its look and fragrance in medieval times; this prized ‘pleasure "
    "garden’, a place of enjoyment as well as contemplation, was a rarity in monastic circles, a reflection of the priory’s "
    "notable wealth. Artefacts from the excavations are on display at the Haverfordwest Town Museum, situated within the "
    "castle wall in the old prison governor’s house.",
    "Datgelodd cloddio a ddechreuodd yn yr 1980au lawer o gyfrinachau cudd y priordy adfeiliedig hwn ar lan afon Cleddau "
    "ychydig y tu allan i furiau tref Hwlffordd; gellir gweld rhannau o’r eglwys (gan gynnwys safle’r uchel allor), y "
    "cabidyldy a’r clas. Prif nodwedd y priordy yw ei ardd wedi’i hadfer, yr unig ardd eglwysig ganoloesol sydd wedi "
    "goroesi ym Mhrydain, a ailblannwyd i ymdebygu i’w golwg a’i haroglau yn yr Oesoedd Canol; roedd yr ‘ardd bleser’ "
    "werthfawr hon, lle i fwynhad yn ogystal â myfyrdod, yn brin ymysg y mynachlogydd, yn adlewyrchu cyfoeth nodedig y "
    "priordy. Dangosir arteffactau’r cloddio yn Amgueddfa Tref Hwlffordd, o fewn mur y castell yn hen dŷ llywodraethwr y "
    "carchar.",
    url="https://cadw.gov.wales/visit/places-to-visit/haverfordwest-priory")


LONG["haverfordwest-priory"] = dict(
    en=[
        "On the bank of the Western Cleddau, below the castle rock of Haverfordwest and just outside the old town walls, "
        "stand the stone walls of the priory of St Mary and St Thomas the Martyr. For more than three hundred years "
        "it was the house of the Augustinian canons, the black canons of Rhos, founded about 1200 by Robert fitz Richard, "
        "lord of Haverford. Its church still rises to the height of its roof in places, its chapter house keeps the grave "
        "of a knight, and between the ruins and the river lies the only church garden of the Middle Ages that survives "
        "anywhere in Britain, dug out of the marsh by the canons and laid out again by Cadw.[[cite:hwp-cadw-sam,hwp-mw-site,cf-rdyf-cadw-priory]]",
        "|| Cymraeg name | Priordy’r Santes Fair a Sant Thomas y Merthyr, Hwlffordd[[cite:hwp-fenton]]",
        "|| Founded | About 1200, by Robert fitz Richard, lord of Haverford[[cite:hwp-cadw-sam,hwp-mw-found]]",
        "|| Order | Augustinian canons, the black canons[[cite:hwp-mw-site,hwp-fenton]]",
        "|| Dedicated to | St Mary and St Thomas the Martyr[[cite:hwp-fenton,hwp-mw-site]]",
        "|| Closed | Surveyed October 1536; dissolved 19 February 1537[[cite:hwp-mw-dissol]]",
        "|| Today | Cadw: scheduled monument PE017 and listed Grade I, with its restored medieval garden[[cite:hwp-cadw-sam,hwp-cadw-lb]]",
        "## Haverford on the Cleddau",
        "Haverfordwest grew up at the head of the tide on the Western Cleddau, where the river could last be forded before "
        "it opens into the long reaches that run down to Milford Haven. On Welsh lips the name Haverford became Hawrffordd, "
        "Hawlffordd and at last Hwlffordd, the name the town still has in Cymraeg (Welsh). It lay in Rhos, one of the seven "
        "cantrefi of Dyfed, in the old kingdom of Deheubarth. After the fall of Rhys ap Tewdwr in 1093 the Normans poured "
        "into Dyfed, and about 1108 Henry I planted a colony of Flemings in Rhos, farmers, traders and weavers of wool, so "
        "that the cantref became, in a later phrase, ‘Little England beyond Wales’.[[cite:cf-rdyf-lloyd-v2,cf-rdyf-lewis-hav]]",
        "The chief castle of Rhos was Haverford, held for most of Henry I’s reign by Tancard, whose power ran through the "
        "whole cantref. His youngest son Richard long outlived his brothers and held the castle after him.[[cite:cf-rdyf-lloyd-v2]] "
        "The Cymry (the Welsh) never accepted the new order quietly. In 1137 Gruffudd ap Rhys swept across Rhos, and in "
        "1189 the Lord Rhys overran Rhos, Penfro and Gower in one great raid on the foreign settlements of the south.[[cite:cf-rdyf-lloyd-v2]] "
        "The priory was born into this borderland, a house of prayer built by the lords of the castle in a land the Welsh "
        "princes still counted their own.",
        "-> town-haverfordwest.html | Haverfordwest, the town",
        "-> place-cantref-rhos-dyfed.html | Rhos, the cantref of Dyfed around Haverfordwest",
        "## Caradog the Hermit and the House of Tancard",
        "Before there were canons by the river there was a holy man in Rhos. Caradog, a noble youth of Brycheiniog and a "
        "harper at the court of Rhys ap Tewdwr, king of Deheubarth, gave up the court for the religious life. He lived first "
        "as a hermit at the church of Saint Cenydd in Gower, was made priest at St Davids, and about 1105 settled in Rhos, at "
        "Haroldston near Haverfordwest. The Flemings tried to move him and failed, and he held his ground against Tancard "
        "himself until his death on 13 April 1124.[[cite:cf-rdyf-lloyd-v2]] Gerald of Wales tells that the boy Richard, "
        "Tancard’s son, was often sent to the hermit with food, and that Caradog promised him the inheritance of all his "
        "brothers, as indeed came to pass.[[cite:cf-rdyf-gerald]]",
        "Monastic Wales records F. G. Cowley’s view that the priory was founded in memory of that same hermit, whose cell "
        "lay close to the site: Tancard had persecuted Caradog, but Richard his son had stood by him, and Richard’s son Robert "
        "gave the canons their house.[[cite:hwp-mw-found]] So the priory of Haverford grew from the same root as the old "
        "Welsh church of the hermits. Caradog was laid in St Davids Cathedral, and Gerald later put forward the hermit of Rhos "
        "to the pope as a saint.[[cite:cf-rdyf-lloyd-v2]]",
        "-> place-llangennith-priory.html | Llangennith Priory, the church of Saint Cenydd where Caradog first lived",
        "## Robert fitz Richard Founds the Priory",
        "Robert fitz Richard, called Robert of Haverford, grandson of Tancard, was the chief magnate of Rhos in the days of "
        "King John. Cadw names him a knight in the train of William Marshal, earl of Pembroke. He is recorded in 1204, and on "
        "17 November 1207 the king confirmed him in his rights and granted him his port of Milford at Haverford, with a "
        "Sunday market and a fair at the beginning of May.[[cite:hwp-cadw-sam,hwp-cadw-lb,cf-rdyf-lloyd-v2]] Under the "
        "shadow of his castle he founded a priory of Augustinian canons. Cadw dates the founding to about 1200, and Monastic "
        "Wales to between 1203 and 1210; Gerald of Wales, who came to Haverford in 1188 to preach the crusade, speaks of the "
        "castle but not of any priory.[[cite:hwp-cadw-sam,hwp-mw-found,cf-rdyf-gerald]] Robert’s fortune turned in 1210, "
        "when King John came to Haverford on his way to Ireland; he was stripped of everything he held and died in "
        "exile.[[cite:cf-rdyf-lloyd-v2,hwp-cadw-lb]]",
        "His gift outlived him. Richard Fenton, the Pembrokeshire historian, wrote in 1811 that Robert ‘founded and liberally "
        "endowed’ the priory, and that its endowment was the right to name the priests of several churches in his barony, "
        "with their tithes. The only document of the founding that survives is a royal charter of 1331, in which Edward III "
        "confirmed Robert’s gifts.[[cite:hwp-fenton,hwp-mw-found]] The house was given to two saints, Mary the mother of "
        "Christ and Thomas the Martyr, the archbishop of Canterbury slain in his own cathedral, whose fame had spread "
        "through all the lands of the west.[[cite:hwp-fenton,hwp-mw-site]]",
        "## Building on the Marsh",
        "The canons chose the low meadow on the west bank of the river, below the town quays. It was marshy ground and open "
        "to floods, and before a stone could be laid the site had to be drained and raised. Cadw found that the builders "
        "quarried the slope to the west and spread the rock over the marsh, making new ground for the cloister and "
        "church.[[cite:hwp-mw-found,hwp-cadw-sam]] The church and the main buildings around the cloister went up in the early "
        "thirteenth century, between about 1210 and 1230.[[cite:hwp-mw-found]] Fenton noted that the Annals of St Davids "
        "record about 1225 the ‘new work of the greater church of St Thomas of Haverford’, and that the best antiquaries of "
        "his day took it to be the priory church itself.[[cite:hwp-fenton]]",
        "The church was built in the form of a cross, of local gritstone and limestone, with Bath stone brought by sea for "
        "the carved work. Its main door was, unusually, in the north wall of the nave, facing the town, and a great window "
        "lit the west end. Chapels stood in both transepts, and three steps rose from the crossing to the high altar against "
        "the east wall. Massive buttresses held every corner, and in the north-western one a spiral stair climbed to the "
        "roof.[[cite:hwp-cadw-sam]] When Fenton measured the ruins, the church was about 160 feet long inside, the transepts "
        "88 feet across, the nave and chancel 26 feet wide and the walls 5 feet thick, and the chancel had three tall lancet "
        "windows on each side ‘like those of Salisbury’. He judged the whole house inferior to none in Wales but Strata "
        "Florida and Neath.[[cite:hwp-fenton]]",
        "## The Canons of St Thomas",
        "The Augustinian canons were priests who lived together under the Rule of St Augustine, sharing a dormitory, a "
        "refectory and the round of services in their church, while serving the parish churches their house held. In 1284 "
        "Archbishop John Pecham of Canterbury came through Wales on his great visitation and called at Haverford. He ordered "
        "that every canon, the prior included, should eat in the refectory and that what was left should go as alms to the "
        "poor; the prior was to be at Compline with his brethren and take his full part in the common life, and two of the "
        "canons were named treasurers to keep the accounts of the house.[[cite:hwp-mw-pecham]]",
        "The priory lived on its churches and its lands. The Taxatio of about 1291, made on the orders of Pope Nicholas IV, set its net income at £17 6s 8d, "
        "all of it then from its estates.[[cite:hwp-mw-wealth]] The canons held a manor at Cresswell, at the head of the "
        "tidal Cresswell river in the south of the county, where Cadw finds that they raised a fortified centre for it in the "
        "thirteenth century, at the highest point the boats could reach.[[cite:cb27-cadw-cresswell]] A century later the "
        "community is known by name. In 1381 the prior, John Fewir, and five canons, John Crappol, Richard Deke, John Cornoke, "
        "Philip Cader and John Andrews, were each taxed 6s 8d by the king.[[cite:hwp-mw-1381]]",
        "-> place-cresswell-castle.html | Cresswell Castle, the canons’ manor on the Cresswell river",
        "## Welsh Armies at the Walls",
        "More than once in the priory’s life the armies of Wales came to Haverford. In 1220 Llywelyn ab Iorwerth called most of the "
        "princes of Wales to him and marched against the Flemings of Rhos and Pembroke for breaking the peace and raiding the "
        "Cymry. On the first day he threw down Narberth, on the second he destroyed the castle of Wiston and burned the town, "
        "and on the third he burned Haverford up to the castle gate. In five days he went round Rhos and Daugleddau, and he "
        "made the Flemings take a truce on his terms.[[cite:b3g-brut-1220,b3g-lloyd-1220]] From the priory of Pill on "
        "Milford Haven he threatened Pembroke itself, and its men bought him off with a promise of £100.[[cite:b3g-lloyd-1220]]",
        "In August 1405 a great French army landed in Milford Haven to join Owain Glyndŵr, and the Franco-Welsh host marched "
        "on Haverfordwest. They burned the town and the suburbs below the castle, though the garrison under the earl of "
        "Arundel held the castle, and then the army moved on to Tenby.[[cite:g03-ogs-1405,g20-ogs-pembs]] The princes of "
        "Wales made war on the castles and the colonists of Rhos, and through all of it the canons by the river were left in "
        "peace: Monastic Wales writes that the priory escaped the ravages of warfare and rebellion.[[cite:hwp-mw-site]]",
        "-> battle-narberth-and-wiston.html | Llywelyn’s march of 1220 through Narberth and Wiston",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## The Flourishing Fifteenth Century",
        "Peace brought prosperity. About 1450 the house was flourishing, and the canons rebuilt on a grand scale. They "
        "remodelled the cloister, set an elaborate vault over the chapter house and raised a tower at the east end of the "
        "nave.[[cite:hwp-mw-1450]] Cadw traced the tower in the floor: four triangular settings of stone at the east end of "
        "the nave, between the rood screen and the stone screen of the choir, are the footings of the piers that carried it. "
        "The tower stood long after the canons had gone and is known from early drawings, but it had fallen by the early "
        "eighteenth century.[[cite:hwp-cadw-sam]] The new vault of the chapter house rested on massive corbels, finely carved, "
        "and pieces of them were found in the excavations.[[cite:hwp-cadw-sam]]",
        "The house was rich by the standards of Wales. The Valor Ecclesiasticus, the king’s great valuation of the Church "
        "made about 1535, set its wealth at £133 11s 1d, of which £103 18s 1d came from its churches and tithes and £29 13s "
        "0d from its lands.[[cite:hwp-mw-wealth,hwp-fenton]] In the chapter house, where the canons met each day to hear a "
        "chapter of their Rule, a central plinth marks the grave of an important benefactor, and beside it lay the broken "
        "pieces of a thirteenth-century effigy of a knight in armour. The room kept its stone benches along the walls and a "
        "floor of buff and green tiles.[[cite:hwp-cadw-sam]]",
        "## The Garden by the River",
        "The greatest treasure of Haverfordwest Priory lay not in the church but beside it. Between the priory buildings and "
        "the river the canons laid out a garden in a strict grid of beds, and the excavations found its lines in the "
        "ground.[[cite:hwp-cadw-sam,hwp-cadw-lb]] Monastic Wales dates the ornate riverside gardens to the same "
        "years of prosperity about 1450.[[cite:hwp-mw-1450]] Cadw calls it the only surviving ecclesiastical medieval garden "
        "in Britain, and it has been replanted to bring back its look and its scent as the canons knew them.[[cite:cf-rdyf-cadw-priory,hwp-mw-site]]",
        "It was a pleasure garden, a place of enjoyment as well as of quiet thought, and Cadw notes that such gardens were "
        "rare in the religious houses, a sign of the priory’s wealth. Today the grid is marked again by a series of raised "
        "beds, so that the visitor walks the same paths between the plots that the canons walked between their "
        "services.[[cite:hwp-cadw-visit,hwp-cadw-sam]] The town’s Gild of Freemen, which bought the site in 1981 and "
        "gave it to the state, made the whole work possible; the walls were made safe and the medieval gardens restored "
        "about 2000.[[cite:hwp-cadw-lb]]",
        "## The Closing of the Priory",
        "The last years came quickly. In 1534 William Barlow, an Augustinian canon from Essex, became prior of Haverfordwest "
        "through the favour of Anne Boleyn, and that year he signed the oath acknowledging Henry VIII as head of the Church "
        "in place of the pope.[[cite:hwp-dwb-barlow,hwp-mw-barlow]] He stayed only a year before he moved on to Bisham, and "
        "in 1536 he became bishop of St Davids. Barlow founded Christ College at Brecon in 1542.[[cite:hwp-dwb-barlow]]",
        "The king’s men surveyed the priory at the beginning of October 1536, and on 19 February 1537 it was dissolved under "
        "the king’s Act for the suppression of the smaller houses. Only the prior, Bathowe, and four canons were then living "
        "there.[[cite:hwp-mw-dissol]] Excavation found the moulds in which the lead of the roofs was melted down and cast into "
        "ingots for the Crown.[[cite:hwp-mw-dissol]] In 1546 the bishop’s brothers, Roger Barlow, the merchant and "
        "discoverer who founded the family of Slebech, and Thomas Barlow, bought the lands of the priory together with those "
        "of Slebech and the Black Friars of the town.[[cite:hwp-dwb-barlow,hwp-fenton]] Later the site passed by exchange to "
        "Sir John Perrot, and Cadw records that he carried its stone away to build his house at "
        "Haroldston.[[cite:hwp-cadw-sam,hwp-mw-dissol]]",
        "-> story-elizabethan-pembrokeshire.html | The priory fields and the Elizabethan inquiry at Haverfordwest",
        "## Ruin, Dockyard and Rescue",
        "For two centuries and more the priory was a quarry. Its walls were robbed for building stone, and at different "
        "times the site held a smithy and a tannery; in the eighteenth century it was used as an industrial yard.[[cite:hwp-cadw-lb,hwp-cadw-sam]] "
        "When Fenton came in 1811 he found a ship being built on the stocks a few yards outside the north transept, and a "
        "grove of masts in the river by the quays above. The ruins lay scattered over a great space of ground, hardly seen "
        "from any road, and he urged his readers to walk into the meadow to judge their size.[[cite:hwp-fenton]] Samuel "
        "Lewis, a generation later, wrote of a public walk along the castle hill that looked over the river and the priory "
        "ruins.[[cite:cb16-lewis-hwest]]",
        "The rescue began in the twentieth century. The Gild of Freemen of Haverfordwest bought the site in 1981 and gave it "
        "to the nation, and since 1982 it has been in the care of the state, looked after by Cadw.[[cite:hwp-cadw-lb,hwp-mw-dissol]] "
        "Excavations begun in the 1980s uncovered long-hidden parts of the priory, the site of the high altar, the chapter "
        "house and the cloister among them, and the whole site was thoroughly dug and conserved.[[cite:cf-rdyf-cadw-priory,hwp-cadw-sam]] "
        "The finds from the digging are shown today in the Haverfordwest Town Museum, in the old prison governor’s house within the "
        "castle walls.[[cite:hwp-cadw-visit]]",
        "## What to See Today",
        "The priory stands on flat grass beside the river, a short walk south of the town centre. The two transepts and the "
        "south-west corner of the nave are the tallest parts, and much of the church still stands to the height of its roof. "
        "In the south transept chapel the altar, the stepped floor, a seat for the priest and a stone basin for washing the "
        "vessels of the Mass survive, and in its west wall is the door by which the canons came down the night stair from "
        "their dormitory to sing the night offices.[[cite:hwp-cadw-sam,hwp-cadw-lb]] In the north transept an altar niche "
        "in the corner is older than the chapel built around it.[[cite:hwp-cadw-sam]]",
        "South of the nave lies the cloister, its covered walk now shown by modern paving, with the channel that took the "
        "rain from its roof. Off its east side are the narrow sacristy, once a vaulted passage to the river, and the chapter "
        "house with its benches and the benefactor’s grave. Above the whole east range the canons slept in their dormitory, "
        "and at its southern end a fragment of the latrine block still stands.[[cite:hwp-cadw-sam]] The refectory on the "
        "south side, with its long stone basin by the door, and the prior’s lodging on the west still lie mostly unexcavated "
        "beneath the grass, and beyond them, towards the water, the raised beds of the garden bloom again.[[cite:hwp-cadw-sam,cf-rdyf-cadw-priory]]",
        "-> place-haverfordwest-castle.html | Haverfordwest Castle, on the rock above the priory",
        "The priory of St Mary and St Thomas began as the gift of a lord of Haverford, grandson of the man who had troubled "
        "Caradog and son of the man who had fed him, and it grew beside the Cleddau into one of the great houses of Wales. "
        "Llywelyn ab Iorwerth and Owain Glyndŵr burned the town on the hill above it and left the canons to their prayers. "
        "The king’s men closed it in 1537 and the Barlows and Sir John Perrot carried off its lands and its stone, yet its walls "
        "still stand to their roof line in places, and in the meadow below the quays the only monastic garden of medieval "
        "Britain is green once more, laid out on the grid that the black canons of Rhos drew in the marsh nearly six hundred "
        "years ago.[[cite:hwp-mw-found,hwp-mw-site,hwp-mw-dissol,cf-rdyf-cadw-priory]]",
        "-> town-haverfordwest.html | Haverfordwest, the town",
        "-> place-haverfordwest-castle.html | Haverfordwest Castle",
        "-> place-cantref-rhos-dyfed.html | Rhos, the cantref of Dyfed",
        "-> battle-narberth-and-wiston.html | Llywelyn ab Iorwerth’s march of 1220",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, who overran Rhos in 1189",
        "-> place-cresswell-castle.html | Cresswell Castle, the canons’ manor",
        "-> story-elizabethan-pembrokeshire.html | Elizabethan Pembrokeshire",
        "-> place-llangennith-priory.html | Llangennith Priory, Gower",
        "-> place-usk-priory.html | Usk Priory",
        "-> place-st-dogmaels-abbey.html | St Dogmaels Abbey",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Ar lan Cleddau Wen, islaw craig castell Hwlffordd ac ychydig y tu allan i hen furiau’r dref, saif muriau cerrig "
        "priordy’r Santes Fair a Sant Thomas y Merthyr. Am fwy na thri chan mlynedd hwn oedd tŷ’r canoniaid Awstinaidd, "
        "canoniaid duon Rhos, a sefydlwyd tua 1200 gan Robert fab Richard, arglwydd Hwlffordd. Mae ei eglwys yn dal i godi at "
        "uchder ei tho mewn mannau, mae ei gabidyldy’n cadw bedd marchog, a rhwng yr adfeilion a’r afon gorwedd yr unig ardd "
        "eglwysig o’r Oesoedd Canol sydd wedi goroesi yn unman ym Mhrydain, a gloddiwyd o’r gors gan y canoniaid ac a osodwyd "
        "o’r newydd gan Cadw.[[cite:hwp-cadw-sam,hwp-mw-site,cf-rdyf-cadw-priory]]",
        "|| Enw Saesneg | Haverfordwest Priory[[cite:hwp-mw-site]]",
        "|| Sefydlwyd | Tua 1200, gan Robert fab Richard, arglwydd Hwlffordd[[cite:hwp-cadw-sam,hwp-mw-found]]",
        "|| Urdd | Canoniaid Awstinaidd, y canoniaid duon[[cite:hwp-mw-site,hwp-fenton]]",
        "|| Cysegriad | Y Santes Fair a Sant Thomas y Merthyr[[cite:hwp-fenton,hwp-mw-site]]",
        "|| Caewyd | Arolwg Hydref 1536; ei ddiddymu 19 Chwefror 1537[[cite:hwp-mw-dissol]]",
        "|| Heddiw | Cadw: heneb gofrestredig PE017 ac adeilad rhestredig Gradd I, gyda’i ardd ganoloesol wedi’i hadfer[[cite:hwp-cadw-sam,hwp-cadw-lb]]",
        "## Hwlffordd ar y Gleddau",
        "Tyfodd Hwlffordd ym mhen y llanw ar Gleddau Wen, lle gellid rhydio’r afon am y tro olaf cyn iddi agor yn y "
        "cyrhaeddau hir sy’n rhedeg i lawr i Aberdaugleddau. Ar wefusau Cymry daeth Haverford yn Hawrffordd, Hawlffordd ac yn "
        "y diwedd Hwlffordd, yr enw sydd gan y dref yn Gymraeg o hyd. Safai yn Rhos, un o saith cantref Dyfed, yn hen deyrnas "
        "Deheubarth. Wedi cwymp Rhys ap Tewdwr yn 1093 llifodd y Normaniaid i Ddyfed, a thua 1108 gosododd Harri I wladfa o "
        "Ffleminiaid yn Rhos, ffermwyr, masnachwyr a gweithwyr gwlân, fel y daeth y cantref, mewn ymadrodd diweddarach, yn "
        "‘Little England beyond Wales’.[[cite:cf-rdyf-lloyd-v2,cf-rdyf-lewis-hav]]",
        "Prif gastell Rhos oedd Hwlffordd, a ddaliwyd am y rhan fwyaf o deyrnasiad Harri I gan Dancard, yr oedd ei rym yn "
        "ymestyn drwy’r cantref cyfan. Goroesodd ei fab ieuengaf Richard ei frodyr o bell a dal y castell ar ei ôl.[[cite:cf-rdyf-lloyd-v2]] "
        "Ni dderbyniodd y Cymry’r drefn newydd yn dawel erioed. Yn 1137 ysgubodd Gruffudd ap Rhys ar draws Rhos, ac yn 1189 "
        "goresgynnodd yr Arglwydd Rhys Rhos, Penfro a Gŵyr mewn un cyrch mawr ar wladfeydd estron y de.[[cite:cf-rdyf-lloyd-v2]] "
        "I’r gororau hyn y ganed y priordy, tŷ gweddi a godwyd gan arglwyddi’r castell mewn gwlad yr oedd tywysogion Cymru’n "
        "dal i’w chyfrif yn eiddo iddynt.",
        "-> town-haverfordwest.html | Hwlffordd, y dref",
        "-> place-cantref-rhos-dyfed.html | Rhos, y cantref yn Nyfed o amgylch Hwlffordd",
        "## Caradog y Meudwy a Thylwyth Tancard",
        "Cyn bod canoniaid ger yr afon roedd gŵr sanctaidd yn Rhos. Rhoddodd Caradog, llanc bonheddig o Frycheiniog a thelynor "
        "yn llys Rhys ap Tewdwr, brenin Deheubarth, y gorau i’r llys er mwyn y bywyd crefyddol. Bu’n byw gyntaf yn feudwy yn "
        "eglwys Sant Cenydd yng Ngŵyr, fe’i hordeiniwyd yn offeiriad yn Nhyddewi, a thua 1105 ymsefydlodd yn Rhos, yn "
        "Haroldston ger Hwlffordd. Ceisiodd y Ffleminiaid ei symud a methu, a safodd yn gadarn yn erbyn Tancard ei hun hyd ei "
        "farw ar 13 Ebrill 1124.[[cite:cf-rdyf-lloyd-v2]] Dywed Gerallt Gymro i’r bachgen Richard, mab Tancard, gael ei anfon "
        "yn aml at y meudwy â bwyd, ac i Garadog addo iddo etifeddiaeth ei holl frodyr, fel y digwyddodd yn wir.[[cite:cf-rdyf-gerald]]",
        "Mae Monastic Wales yn cofnodi barn F. G. Cowley mai er cof am yr un meudwy y sefydlwyd y priordy, gan fod ei gell "
        "yn agos at y safle: erlidiasai Tancard Garadog, ond safodd Richard ei fab gydag ef, a rhoddodd Robert, mab Richard, "
        "eu tŷ i’r canoniaid.[[cite:hwp-mw-found]] Felly tyfodd priordy Hwlffordd o’r un gwreiddyn â hen eglwys Gymreig y "
        "meudwyaid. Claddwyd Caradog yn Eglwys Gadeiriol Tyddewi, a chynigiodd Gerallt yn ddiweddarach feudwy Rhos i’r pab yn "
        "sant.[[cite:cf-rdyf-lloyd-v2]]",
        "-> place-llangennith-priory.html | Priordy Llangynydd, eglwys Sant Cenydd lle bu Caradog yn byw gyntaf",
        "## Robert fab Richard yn Sefydlu’r Priordy",
        "Robert fab Richard, a elwid Robert o Hwlffordd, ŵyr Tancard, oedd prif ŵr Rhos yn nyddiau’r Brenin John. Mae Cadw "
        "yn ei alw’n farchog yng ngosgordd William Marshal, iarll Penfro. Fe’i cofnodir yn 1204, ac ar 17 Tachwedd 1207 "
        "cadarnhaodd y brenin ei hawliau a rhoi iddo ei borthladd Milford yn Hwlffordd, gyda marchnad ar y Sul a ffair ddechrau "
        "Mai.[[cite:hwp-cadw-sam,hwp-cadw-lb,cf-rdyf-lloyd-v2]] Yng nghysgod ei gastell sefydlodd briordy o ganoniaid "
        "Awstinaidd. Mae Cadw yn dyddio’r sefydlu i tua 1200, a Monastic Wales i rhwng 1203 a 1210; mae Gerallt Gymro, a ddaeth "
        "i Hwlffordd yn 1188 i bregethu’r groesgad, yn sôn am y castell ond nid am unrhyw briordy.[[cite:hwp-cadw-sam,hwp-mw-found,cf-rdyf-gerald]] "
        "Trodd ffawd Robert yn 1210, pan ddaeth y Brenin John i Hwlffordd ar ei ffordd i Iwerddon; dygwyd oddi arno bopeth a "
        "oedd ganddo a bu farw’n alltud.[[cite:cf-rdyf-lloyd-v2,hwp-cadw-lb]]",
        "Goroesodd ei rodd ef. Ysgrifennodd Richard Fenton, hanesydd Sir Benfro, yn 1811 i Robert sefydlu’r priordy a’i "
        "waddoli’n hael, ac mai’r gwaddol oedd yr hawl i enwi offeiriaid sawl eglwys yn ei farwniaeth, gyda’u degymau. Yr unig "
        "ddogfen o’r sefydlu sydd wedi goroesi yw siarter frenhinol 1331, lle cadarnhaodd Edward III roddion Robert.[[cite:hwp-fenton,hwp-mw-found]] "
        "Rhoddwyd y tŷ i ddau sant, Mair mam Crist a Thomas y Merthyr, archesgob Caergaint a laddwyd yn ei eglwys gadeiriol ei "
        "hun, yr oedd ei glod wedi lledu drwy holl wledydd y gorllewin.[[cite:hwp-fenton,hwp-mw-site]]",
        "## Adeiladu ar y Gors",
        "Dewisodd y canoniaid y ddôl isel ar lan orllewinol yr afon, islaw ceiau’r dref. Tir corsiog oedd, yn agored i "
        "lifogydd, a chyn gosod yr un garreg bu’n rhaid draenio’r safle a’i godi. Canfu Cadw i’r adeiladwyr gloddio’r llethr i’r "
        "gorllewin a thaenu’r graig dros y gors, gan wneud tir newydd i’r clas a’r eglwys.[[cite:hwp-mw-found,hwp-cadw-sam]] "
        "Codwyd yr eglwys a’r prif adeiladau o amgylch y clas ar ddechrau’r drydedd ganrif ar ddeg, rhwng tua 1210 a 1230.[[cite:hwp-mw-found]] "
        "Nododd Fenton fod Annales Menevenses yn cofnodi tua 1225 ‘waith newydd eglwys fwyaf Sant Thomas o Hwlffordd’, ac mai "
        "eglwys y priordy ei hun oedd hi ym marn hynafiaethwyr gorau ei ddydd.[[cite:hwp-fenton]]",
        "Codwyd yr eglwys ar ffurf croes, o gritfaen a chalchfaen lleol, gyda charreg Caerfaddon wedi’i dwyn dros y môr ar "
        "gyfer y gwaith cerfiedig. Roedd ei phrif ddrws, yn anarferol, ym mur gogleddol corff yr eglwys, yn wynebu’r dref, a "
        "ffenestr fawr yn goleuo’r pen gorllewinol. Safai capeli yn y ddwy groesfa, a chodai tri gris o’r groesfa at yr uchel "
        "allor wrth y mur dwyreiniol. Daliai bwtresi anferth bob cornel, ac yn yr un gogledd-orllewinol dringai grisiau tro at "
        "y to.[[cite:hwp-cadw-sam]] Pan fesurodd Fenton yr adfeilion, roedd yr eglwys tua 160 troedfedd o hyd y tu mewn, y "
        "croesfeydd yn 88 troedfedd ar draws, corff yr eglwys a’r gangell yn 26 troedfedd o led a’r muriau’n 5 troedfedd o "
        "drwch, a chan y gangell dair ffenestr fain uchel ar bob ochr ‘fel rhai Caersallog’. Barnodd nad oedd y tŷ cyfan yn "
        "israddol i’r un yng Nghymru ond Ystrad Fflur a Nedd.[[cite:hwp-fenton]]",
        "## Canoniaid Sant Thomas",
        "Offeiriaid oedd y canoniaid Awstinaidd a oedd yn byw gyda’i gilydd dan Reol Sant Awstin, gan rannu hundy, ffreutur "
        "a chylch y gwasanaethau yn eu heglwys, tra’n gwasanaethu’r eglwysi plwyf a oedd yn eiddo i’w tŷ. Yn 1284 daeth yr "
        "Archesgob John Pecham o Gaergaint drwy Gymru ar ei ymweliad mawr a galw yn Hwlffordd. Gorchmynnodd fod pob canon, y "
        "prior yn eu plith, i fwyta yn y ffreutur ac i’r hyn a adawyd fynd yn elusen i’r tlodion; roedd y prior i fod yn y "
        "Cwmplin gyda’i frodyr a chymryd ei ran lawn yn y bywyd cyffredin, ac enwyd dau o’r canoniaid yn drysoryddion i gadw "
        "cyfrifon y tŷ.[[cite:hwp-mw-pecham]]",
        "Roedd y priordy’n byw ar ei eglwysi a’i diroedd. Rhoddodd y Taxatio tua 1291, a wnaed ar orchymyn y Pab Nicholas IV, ei incwm clir yn £17 6s 8c, y "
        "cyfan bryd hynny o’i ystadau.[[cite:hwp-mw-wealth]] Daliai’r canoniaid faenor yn Cresswell, ym mhen afon lanw "
        "Cresswell yn ne’r sir, lle mae Cadw yn canfod iddynt godi canolfan gaerog iddi yn y drydedd ganrif ar ddeg, yn y man "
        "uchaf y gallai’r cychod ei gyrraedd.[[cite:cb27-cadw-cresswell]] Ganrif yn ddiweddarach mae’r gymuned yn hysbys wrth "
        "ei henw. Yn 1381 trethwyd y prior, John Fewir, a phum canon, John Crappol, Richard Deke, John Cornoke, Philip Cader a "
        "John Andrews, 6s 8c yr un gan y brenin.[[cite:hwp-mw-1381]]",
        "-> place-cresswell-castle.html | Castell Cresswell, maenor y canoniaid ar afon Cresswell",
        "## Byddinoedd Cymru wrth y Muriau",
        "Fwy nag unwaith yn oes y priordy daeth byddinoedd Cymru i Hwlffordd. Yn 1220 galwodd Llywelyn ab Iorwerth y rhan fwyaf o "
        "dywysogion Cymru ato a gorymdeithio yn erbyn Ffleminiaid Rhos a Phenfro am iddynt dorri’r heddwch ac ymosod ar y "
        "Cymry. Y diwrnod cyntaf bwriodd Arberth i’r llawr, yr ail distrywiodd gastell Cas-wis a llosgi’r dref, a’r trydydd "
        "llosgodd Hwlffordd hyd borth y castell. Mewn pum niwrnod aeth o amgylch Rhos a Daugleddau, a gwnaeth i’r Ffleminiaid "
        "dderbyn cadoediad ar ei delerau ef.[[cite:b3g-brut-1220,b3g-lloyd-1220]] O briordy Pill ar Aberdaugleddau bygythiodd "
        "Benfro ei hun, a phrynodd ei gwŷr ef ymaith ag addewid o £100.[[cite:b3g-lloyd-1220]]",
        "Ym mis Awst 1405 glaniodd byddin Ffrengig fawr yn Aberdaugleddau i ymuno ag Owain Glyndŵr, a gorymdeithiodd y llu "
        "Ffrengig a Chymreig ar Hwlffordd. Llosgasant y dref a’r maestrefi islaw’r castell, er i’r garsiwn dan iarll Arundel "
        "ddal y castell, ac yna symudodd y fyddin ymlaen i Ddinbych-y-pysgod.[[cite:g03-ogs-1405,g20-ogs-pembs]] "
        "Ar gestyll a gwladfawyr Rhos y rhyfelai tywysogion Cymru, a drwy’r cyfan gadawyd y canoniaid ger yr afon mewn "
        "heddwch: mae Monastic Wales yn ysgrifennu i’r priordy ddianc rhag difrod rhyfel a gwrthryfel.[[cite:hwp-mw-site]]",
        "-> battle-narberth-and-wiston.html | Ymgyrch Llywelyn yn 1220 drwy Arberth a Chas-wis",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Y Bymthegfed Ganrif Lwyddiannus",
        "Daeth heddwch â llwyddiant. Tua 1450 roedd y tŷ’n ffynnu, ac ailadeiladodd y canoniaid ar raddfa fawr. Ailwampiwyd "
        "y clas, gosodwyd cromen gywrain dros y cabidyldy a chodwyd tŵr ym mhen dwyreiniol corff yr eglwys.[[cite:hwp-mw-1450]] "
        "Olrheiniodd Cadw y tŵr yn y llawr: mae pedwar gosodiad trionglog o gerrig ym mhen dwyreiniol corff yr eglwys, rhwng "
        "y sgrîn grog a sgrîn garreg y côr, yn sylfeini’r pileri a’i daliai. Safodd y tŵr am amser hir wedi i’r canoniaid "
        "fynd ac mae’n hysbys o hen luniau, ond roedd wedi syrthio erbyn dechrau’r ddeunawfed ganrif.[[cite:hwp-cadw-sam]] "
        "Gorffwysai cromen newydd y cabidyldy ar gorbelau anferth wedi’u cerfio’n gain, a chafwyd darnau ohonynt yn y "
        "cloddio.[[cite:hwp-cadw-sam]]",
        "Roedd y tŷ’n gyfoethog yn ôl safonau Cymru. Rhoddodd y Valor Ecclesiasticus, prisiad mawr y brenin o’r Eglwys a "
        "wnaed tua 1535, ei gyfoeth yn £133 11s 1c, gyda £103 18s 1c o’i eglwysi a’i ddegymau a £29 13s 0c o’i diroedd.[[cite:hwp-mw-wealth,hwp-fenton]] "
        "Yn y cabidyldy, lle cyfarfyddai’r canoniaid bob dydd i glywed pennod o’u Rheol, mae plinth canolog yn nodi bedd "
        "noddwr pwysig, a gerllaw iddo gorweddai darnau toredig delw o farchog mewn arfwisg o’r drydedd ganrif ar ddeg. "
        "Cadwodd yr ystafell ei meinciau cerrig ar hyd y muriau a llawr o deils llwydfelyn a gwyrdd.[[cite:hwp-cadw-sam]]",
        "## Yr Ardd ger yr Afon",
        "Nid yn yr eglwys yr oedd trysor mwyaf Priordy Hwlffordd ond wrth ei hochr. Rhwng adeiladau’r priordy a’r afon "
        "gosododd y canoniaid ardd mewn grid caeth o welyau, a chafodd y cloddio ei llinellau yn y "
        "ddaear.[[cite:hwp-cadw-sam,hwp-cadw-lb]] Mae Monastic Wales yn dyddio’r gerddi addurnol ar lan yr afon i’r un "
        "blynyddoedd llewyrchus tua 1450.[[cite:hwp-mw-1450]] Mae Cadw yn ei galw’r unig ardd eglwysig ganoloesol sydd wedi "
        "goroesi ym Mhrydain, ac fe’i hailblannwyd i ddod â’i golwg a’i haroglau yn ôl fel yr adwaenai’r canoniaid hwy.[[cite:cf-rdyf-cadw-priory,hwp-mw-site]]",
        "Gardd bleser oedd hi, lle i fwynhad yn ogystal â myfyrdod tawel, ac mae Cadw yn nodi mai prin oedd gerddi felly yn y "
        "tai crefydd, arwydd o gyfoeth y priordy. Heddiw mae’r grid wedi’i nodi eto gan gyfres o welyau uchel, fel bod yr "
        "ymwelydd yn cerdded yr un llwybrau rhwng y lleiniau ag a gerddai’r canoniaid rhwng eu gwasanaethau.[[cite:hwp-cadw-visit,hwp-cadw-sam]] "
        "Urdd Rhyddfreinwyr y dref, a brynodd y safle yn 1981 a’i roi i’r wladwriaeth, a wnaeth y gwaith cyfan yn bosibl; "
        "diogelwyd y muriau ac adferwyd y gerddi canoloesol tua 2000.[[cite:hwp-cadw-lb]]",
        "## Cau’r Priordy",
        "Daeth y blynyddoedd olaf yn gyflym. Yn 1534 daeth William Barlow, canon Awstinaidd o Essex, yn brior Hwlffordd drwy "
        "ffafr Anne Boleyn, a’r flwyddyn honno llofnododd y llw yn cydnabod Harri VIII yn ben ar yr Eglwys yn lle’r "
        "pab.[[cite:hwp-dwb-barlow,hwp-mw-barlow]] Arhosodd flwyddyn yn unig cyn symud ymlaen i Bisham, ac yn 1536 daeth yn "
        "esgob Tyddewi. Sefydlodd Barlow Goleg Crist yn Aberhonddu yn 1542.[[cite:hwp-dwb-barlow]]",
        "Arolygodd gwŷr y brenin y priordy ddechrau Hydref 1536, ac ar 19 Chwefror 1537 fe’i diddymwyd dan Ddeddf y brenin i "
        "ddiddymu’r tai lleiaf. Dim ond y prior, Bathowe, a phedwar canon oedd yn byw yno bryd hynny.[[cite:hwp-mw-dissol]] "
        "Cafodd y cloddio’r mowldiau y toddwyd plwm y toeau ynddynt a’i fwrw’n ingotau i’r Goron.[[cite:hwp-mw-dissol]] Yn "
        "1546 prynodd brodyr yr esgob, Roger Barlow, y masnachwr a’r darganfyddwr a sefydlodd deulu Slebets, a Thomas Barlow, "
        "diroedd y priordy ynghyd â rhai Slebets a’r Brodyr Duon yn y dref.[[cite:hwp-dwb-barlow,hwp-fenton]] Yn ddiweddarach "
        "aeth y safle drwy gyfnewid i Syr John Perrot, ac mae Cadw yn cofnodi iddo gludo ei gerrig ymaith i godi ei "
        "dŷ yn Haroldston.[[cite:hwp-cadw-sam,hwp-mw-dissol]]",
        "-> story-elizabethan-pembrokeshire.html | Caeau’r priordy ac ymchwiliad oes Elisabeth yn Hwlffordd",
        "## Adfail, Iard Longau ac Achub",
        "Am dros ddwy ganrif chwarel oedd y priordy. Ysbeiliwyd ei furiau am gerrig adeiladu, ac ar wahanol adegau bu efail "
        "a thanerdy ar y safle; yn y ddeunawfed ganrif fe’i defnyddiwyd yn iard ddiwydiannol.[[cite:hwp-cadw-lb,hwp-cadw-sam]] "
        "Pan ddaeth Fenton yn 1811 cafodd long yn cael ei hadeiladu ar y stociau ychydig lathenni y tu allan i’r groesfa "
        "ogleddol, a choedwig o hwylbrennau yn yr afon wrth y ceiau uwchlaw. Gorweddai’r adfeilion ar wasgar dros dir "
        "eang, prin i’w gweld o unrhyw ffordd, ac anogodd ei ddarllenwyr i gerdded i mewn i’r ddôl i farnu eu maint.[[cite:hwp-fenton]] "
        "Ysgrifennodd Samuel Lewis, genhedlaeth yn ddiweddarach, am rodfa gyhoeddus ar hyd bryn y castell a edrychai dros yr "
        "afon ac adfeilion y priordy.[[cite:cb16-lewis-hwest]]",
        "Dechreuodd yr achub yn yr ugeinfed ganrif. Prynodd Urdd Rhyddfreinwyr Hwlffordd y safle yn 1981 a’i roi i’r genedl, "
        "ac ers 1982 bu yng ngofal y wladwriaeth, dan ofal Cadw.[[cite:hwp-cadw-lb,hwp-mw-dissol]] Datgelodd cloddio a "
        "ddechreuodd yn yr 1980au rannau o’r priordy a fu’n guddiedig ers canrifoedd, safle’r uchel allor, y cabidyldy a’r "
        "clas yn eu plith, a chloddiwyd a gwarchodwyd y safle cyfan yn drylwyr.[[cite:cf-rdyf-cadw-priory,hwp-cadw-sam]] "
        "Dangosir darganfyddiadau’r cloddio heddiw yn Amgueddfa Tref Hwlffordd, yn hen dŷ llywodraethwr y carchar o fewn muriau’r "
        "castell.[[cite:hwp-cadw-visit]]",
        "## Beth i’w Weld Heddiw",
        "Saif y priordy ar wastad o laswellt ger yr afon, taith gerdded fer i’r de o ganol y dref. Y ddwy groesfa a chornel "
        "dde-orllewinol corff yr eglwys yw’r rhannau talaf, ac mae llawer o’r eglwys yn dal i sefyll at uchder ei tho. Yng "
        "nghapel y groesfa ddeheuol mae’r allor, y llawr grisiog, sedd i’r offeiriad a basn carreg i olchi llestri’r Offeren "
        "wedi goroesi, ac yn ei mur gorllewinol mae’r drws y deuai’r canoniaid drwyddo i lawr grisiau’r nos o’u hundy i ganu "
        "gwasanaethau’r nos.[[cite:hwp-cadw-sam,hwp-cadw-lb]] Yn y groesfa ogleddol mae cilfach allor yn y gornel yn hŷn na’r "
        "capel a godwyd o’i chwmpas.[[cite:hwp-cadw-sam]]",
        "I’r de o gorff yr eglwys gorwedd y clas, a’i rodfa dan do wedi’i dangos heddiw gan balmant modern, gyda’r sianel a "
        "gludai’r glaw o’i do. Oddi ar ei ochr ddwyreiniol mae’r festri gul, a fu unwaith yn dramwyfa gromennog at yr afon, a’r "
        "cabidyldy gyda’i feinciau a bedd y noddwr. Uwchben yr holl res ddwyreiniol cysgai’r canoniaid yn eu hundy, ac yn ei "
        "phen deheuol mae darn o’r bloc tai bach yn sefyll o hyd.[[cite:hwp-cadw-sam]] Mae’r ffreutur ar yr ochr ddeheuol, gyda’i "
        "basn carreg hir wrth y drws, a llety’r prior ar y gorllewin yn dal heb eu cloddio gan mwyaf dan y glaswellt, a "
        "thu hwnt iddynt, tua’r dŵr, mae gwelyau uchel yr ardd yn blodeuo eto.[[cite:hwp-cadw-sam,cf-rdyf-cadw-priory]]",
        "-> place-haverfordwest-castle.html | Castell Hwlffordd, ar y graig uwchben y priordy",
        "Dechreuodd priordy’r Santes Fair a Sant Thomas fel rhodd arglwydd Hwlffordd, ŵyr y gŵr a flinodd Garadog a mab y gŵr "
        "a’i bwydodd, a thyfodd ger y Gleddau yn un o dai mawr Cymru. Llosgodd Llywelyn ab Iorwerth ac Owain Glyndŵr y dref ar "
        "y bryn uwch ei ben a gadael y canoniaid i’w gweddïau. Caeodd gwŷr y brenin ef yn 1537 a dygodd y Barlowiaid a Syr "
        "John Perrot ei diroedd a’i gerrig, ond mae ei furiau’n dal i sefyll at linell eu to mewn mannau, ac yn y ddôl islaw’r "
        "ceiau mae unig ardd fynachaidd Prydain yr Oesoedd Canol yn wyrdd unwaith eto, wedi’i gosod ar y grid a dynnodd "
        "canoniaid duon Rhos yn y gors bron chwe chan mlynedd yn ôl.[[cite:hwp-mw-found,hwp-mw-site,hwp-mw-dissol,cf-rdyf-cadw-priory]]",
        "-> town-haverfordwest.html | Hwlffordd, y dref",
        "-> place-haverfordwest-castle.html | Castell Hwlffordd",
        "-> place-cantref-rhos-dyfed.html | Rhos, cantref yn Nyfed",
        "-> battle-narberth-and-wiston.html | Ymgyrch Llywelyn ab Iorwerth yn 1220",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, a oresgynnodd Rhos yn 1189",
        "-> place-cresswell-castle.html | Castell Cresswell, maenor y canoniaid",
        "-> story-elizabethan-pembrokeshire.html | Sir Benfro oes Elisabeth",
        "-> place-llangennith-priory.html | Priordy Llangynydd, Gŵyr",
        "-> place-usk-priory.html | Priordy Brynbuga",
        "-> place-st-dogmaels-abbey.html | Abaty Llandudoch",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
