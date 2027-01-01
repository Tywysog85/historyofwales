"""The friaries of Wales, Brodordai Cymru: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add
all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "friaries-of-wales"
(a new place: it still needs its line in src/places2.py, its card in src/churches.py and a picture in src/pictures.py).
One page for the ten houses of friars in medieval Wales: the Franciscans of Llanfaes, Cardiff and Carmarthen; the
Dominicans of Bangor, Rhuddlan, Haverfordwest, Cardiff and Brecon; the Carmelites of Denbigh; the Austin friars of
Newport. Cardiff's Black Friars have their own long read, story-black-friars-of-cardiff.html, and Llanfaes its own page,
place-llan-faes.html; this page links to both.

New sources, prefix frw- (read 1 January 2027): Monastic Wales, sites 53, 54, 55, 56, 57, 58, 59, 60, 61 and 62 with
their event records (listed in each CITES entry); J. E. Lloyd, A History of Wales, vol. II (1911), pp. 686, 689–690,
745–747 and 763; the Dictionary of Welsh Biography on Madog ap Gwallter, Anian II of St Asaph and Tudur Aled. Earlier keys
reused: b3h-brad-friars, b3h-usk-will, cf-wylie-1404, cf-cc-despensers, lfs-lewis-llanvaes, lfs-luau-friary,
g19-cadw-penmynydd, f30c-pen3-penmynydd, g20-dwb-edmund, bfc-conway1.
Middle way: Haverfordwest's friary was Dominican (St Saviour's); Wales had no Carmelite house but Denbigh, and no Austin
house but Newport. The closing of the friaries is dated 1538, with Denbigh's four friars in 1537 as Monastic Wales has
it. Anian II is told only as prior of Rhuddlan, Llywelyn ap Gruffudd's envoy and bishop; Bishop Anian of Bangor, who was
not a friar, is left out. Llywelyn Bren's burial is told without a year (the site's pages differ on 1317 and 1318)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"


def _mw(key, short_en, short_cy, t, en, cy, path):
    CITES[key] = src(short_en, short_cy, t, _MW_BY[0], _MW_BY[1], en, cy, url=_MW + path)


_mw("frw-mw-llanfaes", "Monastic Wales: Llanfaes", "Monastic Wales: Llan-faes",
    "Site details: Llanfaes (Friary), Franciscans; events 841 (c. 1237), 842 (c. 1401), 843 (1414), 845 (1538)",
    "Founded by Llywelyn ap Iorwerth as a memorial to his wife Joan (Siwan), who died in 1237, the daughter of King John, "
    "and who was buried in the friary church; what is thought to be her tomb stone now lies in the church of St Mary and "
    "St Nicholas, Beaumaris. No remains are visible; fourteenth-century tiles with oak-leaf and acorn designs were found; "
    "the friary church survived until the mid-nineteenth century as a granary and stable, about 35 by 10 metres. The "
    "friary suffered in the troubles at the start of the fifteenth century and was said to have been deserted from 1401 "
    "as a consequence of its involvement; it was reconstituted in 1414, when Henry V instructed that there should always "
    "be eight friars there. It was dissolved in 1538, when there were four friars; John Speed’s plan of Beaumaris (about "
    "1611) shows it as a mansion in an embattled precinct.",
    "Sefydlwyd gan Lywelyn ab Iorwerth er cof am ei wraig Siwan, merch y Brenin John, a fu farw yn 1237 ac a gladdwyd yn "
    "eglwys y brodordy; mae’r hyn y credir yw carreg ei bedd bellach yn eglwys y Santes Fair a Sant Nicolas, Biwmares. Nid "
    "oes olion i’w gweld; cafwyd teils o’r bedwaredd ganrif ar ddeg â dail derw a mes arnynt; goroesodd eglwys y brodordy "
    "hyd ganol y bedwaredd ganrif ar bymtheg fel ysgubor a stabl, tua 35 wrth 10 metr. Dioddefodd y brodordy yn helyntion "
    "dechrau’r bymthegfed ganrif a dywedwyd iddo fod yn wag o 1401 o ganlyniad i’w ran ynddynt; fe’i hailsefydlwyd yn "
    "1414, pan orchmynnodd Harri V y dylai fod wyth brawd yno bob amser. Fe’i diddymwyd yn 1538, pan oedd pedwar brawd.",
    "site/55")

_mw("frw-mw-llanfaes-iolo", "Monastic Wales: Iolo Goch at Llanfaes", "Monastic Wales: Iolo Goch yn Llan-faes",
    "Event detail for site: Llanfaes, 1382: Burial (event 856)",
    "Iolo Goch mentions the burial of Goronwy ap Tudor of Penmynydd at Llanfaes, ‘the half-naked friar’ (after Dafydd "
    "Johnston, ‘Monastic patronage of Welsh poetry’, 2013).",
    "Mae Iolo Goch yn sôn am gladdu Goronwy ap Tudur o Benmynydd yn Llan-faes (yn ôl Dafydd Johnston, ‘Monastic "
    "patronage of Welsh poetry’, 2013).",
    "event/856")

_mw("frw-mw-bangor", "Monastic Wales: Bangor friary", "Monastic Wales: brodordy Bangor",
    "Site details: Bangor (Friary), Dominicans; events 782 (c. 1251), 783 (1284), 785 and 787 (1538), 795 (1291)",
    "The small friary at Bangor was founded by Llywelyn ap Gruffudd and is first mentioned in 1251; its rood screen drew "
    "pilgrims and was considered the holiest relic in north Wales. In 1284, for damage suffered in the Edwardian wars, the "
    "Dominicans of Bangor received £100 compensation from the king, a significant sum for a friary. In 1291 Eleanor of "
    "Castile gave 100s to Bangor and to each of the other four Dominican houses in Wales. A will of October 1538 left 6s 8d "
    "to the friars; over forty wills include gifts to the Welsh friars. The friary was suppressed in 1538, when many of its "
    "buildings were ruinous, and Edward Griffith of the local gentry sought it as a town house; a school was later built "
    "in part of the former friary.",
    "Sefydlwyd y brodordy bach ym Mangor gan Lywelyn ap Gruffudd a chaiff ei grybwyll gyntaf yn 1251; denai ei grog "
    "bererinion a chyfrifid hi’n grair sancteiddiaf gogledd Cymru. Yn 1284, am ddifrod yn rhyfeloedd Edward, cafodd "
    "Dominiciaid Bangor £100 o iawndal gan y brenin, swm mawr i frodordy. Yn 1291 rhoddodd Eleanor o Castile 100s i "
    "Fangor ac i bob un o’r pedwar tŷ Dominicaidd arall yng Nghymru. Gadawodd ewyllys Hydref 1538 6s 8c i’r brodyr; mae "
    "dros ddeugain o ewyllysiau’n cynnwys rhoddion i frodyr Cymru. Diddymwyd y brodordy yn 1538, pan oedd llawer o’i "
    "adeiladau’n adfail, a cheisiodd Edward Griffith o’r bonedd lleol ei gael yn dŷ tref.",
    "site/57")

_mw("frw-mw-rhuddlan", "Monastic Wales: Rhuddlan friary", "Monastic Wales: brodordy Rhuddlan",
    "Site details: Rhuddlan (Friary), Dominicans; events 813 (c. 1258), 815 (1283), 864 (1268), 868 (c. 1290), 814 (1538)",
    "Founded by Llywelyn ap Gruffudd in or before 1258; Edward I and Queen Eleanor were later its patrons. Pilgrims flocked "
    "to the rood at Rhuddlan. In 1268 Anian (Einion) of Nannau, prior of Rhuddlan, was raised to the see of St Asaph. In "
    "1283 there were twenty-three friars. William Freney, archbishop of Edessa, was buried there about 1290; his tomb, "
    "inscribed in Norman French ‘Pray for the soul of Friar William Freney, archbishop of Rages’, is now in St Mary’s "
    "parish church, Rhuddlan. The friary was dissolved in 1538; it is now a farm, with medieval stones reused in the "
    "farm buildings.",
    "Sefydlwyd gan Lywelyn ap Gruffudd yn 1258 neu cyn hynny; yn ddiweddarach Edward I a’r Frenhines Eleanor oedd ei "
    "noddwyr. Tyrrai pererinion at grog Rhuddlan. Yn 1268 dyrchafwyd Anian (Einion) o Nannau, prior Rhuddlan, yn esgob "
    "Llanelwy. Yn 1283 roedd tri brawd ar hugain. Claddwyd William Freney, archesgob Edessa, yno tua 1290; mae ei feddfaen, "
    "ag arysgrif mewn Ffrangeg Normanaidd, bellach yn eglwys blwyf y Santes Fair, Rhuddlan. Diddymwyd y brodordy yn 1538; "
    "fferm ydyw heddiw, a cherrig canoloesol wedi’u hailddefnyddio yn ei hadeiladau.",
    "site/61")

_mw("frw-mw-haverfordwest", "Monastic Wales: Haverfordwest friary", "Monastic Wales: brodordy Hwlffordd",
    "Site details: Haverfordwest (Friary), St Saviour’s, Dominicans; events 799 (c. 1246), 812 (1538)",
    "A popular pilgrim site, with an image of the Virgin with a miraculous taper. Founded by 1246, when Henry III granted "
    "10 marks for the fabric of its church; in 1256 the friars were granted 15 marks to move to a more convenient site. In "
    "1291 there were thirty-nine friars. Sir Rhys ap Thomas (died 1525) left £2 13s 4d for new vestments at the Dominican "
    "friaries of Brecon and Haverfordwest. On 2 September 1538 the prior and his seven friars surrendered the house; the "
    "name of the last friar to sign was smeared over. Nothing remains; the friary lay on Bridge Street.",
    "Cyrchfan boblogaidd i bererinion, gyda delw o’r Forwyn a chanwyll wyrthiol. Sefydlwyd erbyn 1246, pan roddodd Harri "
    "III 10 marc at adeiladwaith ei eglwys; yn 1256 cafodd y brodyr 15 marc i symud i safle mwy cyfleus. Yn 1291 roedd "
    "pedwar brawd ar bymtheg ar hugain. Ar 2 Medi 1538 ildiodd y prior a’i saith brawd y tŷ; rhwbiwyd enw’r brawd olaf i "
    "arwyddo. Nid oes dim ar ôl; safai’r brodordy ar Bridge Street.",
    "site/60")

_mw("frw-mw-brecon", "Monastic Wales: Brecon friary", "Monastic Wales: brodordy Aberhonddu",
    "Site details: Brecon (Friary), Dominicans; events 788 (1269), 789 (1538)",
    "Founded in 1269, dedicated to St Nicholas, and surrendered in 1538; a small friary, yet the largest of the Welsh "
    "friaries at its suppression, with ten friars and about six acres of land. Henry VIII established a school there in "
    "1541, which is now Christ College, Brecon; the school uses as its chapel the choir and chancel of the friary church, "
    "a thirteenth-century building with six restored fourteenth-century choir stalls and carved misericords of an angel, "
    "a skeleton, lions and a horse; the chapel is listed Grade I.",
    "Sefydlwyd yn 1269, wedi’i gysegru i Sant Nicolas, ac fe’i ildiwyd yn 1538; brodordy bach, ond y mwyaf o frodordai "
    "Cymru adeg y diddymu, gyda deg brawd a thua chwe erw o dir. Sefydlodd Harri VIII ysgol yno yn 1541, sef Coleg Crist, "
    "Aberhonddu, heddiw; mae’r ysgol yn defnyddio côr a changell eglwys y brodordy yn gapel, adeilad o’r drydedd ganrif ar "
    "ddeg gyda chwe sedd gôr o’r bedwaredd ganrif ar ddeg a misericordiau cerfiedig o angel, sgerbwd, llewod a cheffyl; "
    "mae’r capel yn Radd I.",
    "site/58")

_mw("frw-mw-cardiff-black", "Monastic Wales: Cardiff Black Friars", "Monastic Wales: Brodyr Duon Caerdydd",
    "Site details: Cardiff (Friary), Dominicans; events 790 (c. 1242), 791 (1538)",
    "The Dominicans had settled in Cardiff by 1243, on the banks of the Taff near the West Gate. The friary was dissolved "
    "in 1538, when there were seven friars and the house was in debt; Dr Richard Ingworth visited on 6 September to secure "
    "its surrender. The ground plan was laid out in dwarf brick walls in Bute Park after the excavations of 1887–1897.",
    "Roedd y Dominiciaid wedi ymsefydlu yng Nghaerdydd erbyn 1243, ar lan Taf ger y Porth Gorllewinol. Diddymwyd y "
    "brodordy yn 1538, pan oedd saith brawd a’r tŷ mewn dyled; daeth Dr Richard Ingworth yno ar 6 Medi i sicrhau’r "
    "ildio. Gosodwyd y cynllun mewn muriau brics isel ym Mharc Bute wedi cloddio 1887–1897.",
    "site/59")

_mw("frw-mw-cardiff-grey", "Monastic Wales: Cardiff Grey Friars", "Monastic Wales: Brodyr Llwydion Caerdydd",
    "Site details: Cardiff (Friary), Franciscans; events 839 (pre 1284), 861 (1318), 840 (1531), 834 (1538)",
    "The Franciscan friary had been established in Cardiff by 1284, outside the town walls just outside the north gate, in "
    "the area later known as Crockherbtown. Llywelyn Bren, condemned for leading the rising of the Glamorgan Welsh in "
    "1315–1316, was buried in the church of the Grey Friars. In 1531 Sir Matthew Cradock left the friars twelve cows, "
    "not to be sold but kept for their own use. On 6 September 1538 Dr Richard Ingworth came to secure the surrender; the "
    "warden, Thomas Gwyn, and his eight brethren signed the deed in the hall. Owain Glyndŵr is said to have spared the "
    "house in 1404 when he burned the town. Capital Tower now occupies the site.",
    "Roedd brodordy’r Ffransisgiaid wedi’i sefydlu yng Nghaerdydd erbyn 1284, y tu allan i furiau’r dref ger y porth "
    "gogleddol, yn yr ardal a elwid wedyn yn Crockherbtown. Claddwyd Llywelyn Bren, a gondemniwyd am arwain gwrthryfel "
    "Cymry Morgannwg yn 1315–1316, yn eglwys y Brodyr Llwydion. Yn 1531 gadawodd Syr Matthew Cradock ddeuddeg buwch i’r "
    "brodyr, i’w cadw ac nid i’w gwerthu. Ar 6 Medi 1538 daeth Dr Richard Ingworth i sicrhau’r ildio; arwyddodd y "
    "gwarden, Thomas Gwyn, a’i wyth brawd y weithred yn y neuadd.",
    "site/53")

_mw("frw-mw-carmarthen", "Monastic Wales: Carmarthen Grey Friars", "Monastic Wales: Brodyr Llwydion Caerfyrddin",
    "Site details: Carmarthen (Friary), Franciscans; events 826, 827, 830, 833, 836 and 825",
    "Founded by 1282; it soon became one of the wealthiest Franciscan houses in Britain and an extremely popular burial "
    "place, among the aristocracy of south-west Wales as well as the townspeople. Edmund Tudor, father of Henry VII, died "
    "at Carmarthen in November 1456 and was buried there; his body remained in the friary until the Reformation, when his "
    "tomb was moved to the choir of St Davids Cathedral. Sir Rhys ap Thomas was buried there in 1525, leaving £20 to the "
    "friars and a chantry of £5 a year, and likely paid for a pair of organs. The poet Tudur Aled was buried there about "
    "1526. In 1536 Bishop Barlow proposed moving his cathedral to the friary. It was surrendered in 1538, when there were "
    "fourteen friars. The site, in Friars’ Park south of Lammas Street, was excavated in the 1980s and 1990s and is now a "
    "supermarket.",
    "Sefydlwyd erbyn 1282; daeth yn fuan yn un o dai Ffransisgaidd cyfoethocaf Prydain ac yn fan claddu poblogaidd "
    "dros ben, i uchelwyr de-orllewin Cymru yn ogystal â phobl y dref. Bu farw Edmwnd Tudur, tad Harri VII, yng "
    "Nghaerfyrddin ym mis Tachwedd 1456 a’i gladdu yno; arhosodd ei gorff yn y brodordy hyd y Diwygiad, pan symudwyd ei "
    "feddrod i gôr Eglwys Gadeiriol Tyddewi. Claddwyd Syr Rhys ap Thomas yno yn 1525, gan adael £20 i’r brodyr a "
    "siantri o £5 y flwyddyn. Claddwyd y bardd Tudur Aled yno tua 1526. Yn 1536 cynigiodd yr Esgob Barlow symud ei eglwys "
    "gadeiriol i’r brodordy. Fe’i hildiwyd yn 1538, pan oedd pedwar brawd ar ddeg.",
    "site/54")

_mw("frw-mw-denbigh", "Monastic Wales: Denbigh friary", "Monastic Wales: brodordy Dinbych",
    "Site details: Denbigh (Friary), Carmelites; events 780 (1270s–1280s), 869 (1489), 781 (1537)",
    "Founded in the 1270s or 1280s just outside Denbigh, more likely by John de Swynmore (so John Speed) than by the "
    "Salusburys, who were later its patrons; John of Salusbury, son of Thomas, died on 9 March 1489 and was buried there. "
    "It was suppressed in 1537, when there were four friars. The church of the late thirteenth century survived intact "
    "until a fire in the late nineteenth century; its blocked Perpendicular east window remains. In the sixteenth century "
    "the bishops of St Asaph lived in the Bishop’s Chamber on the east side of the cloister; the south range survives as "
    "Abbey Cottage, largely rebuilt in 1947. Speed’s plan of 1610 labels it ‘The Abbey’. Dedicated to Mary; owned by Cadw "
    "and open to the public.",
    "Sefydlwyd yn y 1270au neu’r 1280au ychydig y tu allan i Ddinbych, gan John de Swynmore yn fwy na thebyg (felly John "
    "Speed) yn hytrach na’r Salbriaid, a fu’n noddwyr iddo wedyn; bu farw John Salbri, mab Thomas, ar 9 Mawrth 1489 a’i "
    "gladdu yno. Diddymwyd yn 1537, pan oedd pedwar brawd. Goroesodd eglwys diwedd y drydedd ganrif ar ddeg yn gyfan hyd "
    "dân ddiwedd y bedwaredd ganrif ar bymtheg; erys ei ffenestr ddwyreiniol Berpendicwlar gaeedig. Yn yr unfed ganrif ar "
    "bymtheg bu esgobion Llanelwy yn byw yn Siambr yr Esgob; erys y rhes ddeheuol fel Abbey Cottage. Cysegrwyd i Fair; "
    "yng ngofal Cadw ac yn agored i’r cyhoedd.",
    "site/62")

_mw("frw-mw-newport", "Monastic Wales: Newport friary", "Monastic Wales: brodordy Casnewydd",
    "Site details: Newport (Friary), Austin Friars; events 820 (c. 1377), 822 (c. 1402), 824 (1495), 823 (1538)",
    "The only house of the Austin Friars in Wales, founded shortly before 1377 by Hugh, earl of Stafford, on the site of a "
    "chapel of St Nicholas; Pope Urban V had authorised it in 1364 for twelve friars. It was destroyed in the Welsh revolt "
    "about 1402 and rebuilt soon after by the duke of Buckingham. Jasper Tudor, duke of Bedford and uncle of Henry VII, "
    "left twenty shillings to the friars in 1495. On 8 September 1538 the last prior, Richard Batte, surrendered the house "
    "to the king’s agent. The bus station now occupies the site.",
    "Yr unig dŷ o Frodyr Awstin yng Nghymru, a sefydlwyd ychydig cyn 1377 gan Hugh, iarll Stafford, ar safle capel Sant "
    "Nicolas; roedd y Pab Urban V wedi’i ganiatáu yn 1364 i ddeuddeg brawd. Fe’i dinistriwyd yn y gwrthryfel Cymreig tua "
    "1402 a’i ailgodi’n fuan wedyn gan ddug Buckingham. Gadawodd Siasbar Tudur, dug Bedford ac ewythr Harri VII, ugain "
    "swllt i’r brodyr yn 1495. Ar 8 Medi 1538 ildiodd y prior olaf, Richard Batte, y tŷ i asiant y brenin. Saif yr orsaf "
    "fysiau ar y safle heddiw.",
    "site/56")

CITES["frw-cadw-denbigh"] = src(
    "Cadw, Denbigh Friary Church", "Cadw, Eglwys y Brodyr, Dinbych", "Denbigh Friary Church, visitor page",
    "Cadw", "Cadw",
    "The church is currently closed while Cadw works to reopen it (read 1 January 2027).",
    "Mae’r eglwys ar gau ar hyn o bryd tra bo Cadw’n gweithio i’w hailagor (darllenwyd 1 Ionawr 2027).",
    url="https://cadw.gov.wales/visit/places-to-visit/denbigh-friary-church")

CITES["frw-lloyd"] = src(
    "Lloyd, History of Wales, vol. II", "Lloyd, History of Wales, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 686, 689–690, 745–747 and 763",
    "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    "Joan died at Aber on 2 February 1237; her body was borne across the sands of Lafan and ferried to the Anglesey shore, "
    "where near the prince’s manor of Llanfaes a new burying-ground had been consecrated by Bishop Hugh of St Asaph; there "
    "Llywelyn built a house for Franciscan friars, ‘the most saintly of the religious, as they were then accounted’, to pray "
    "for her soul (p. 686). Hugh, bishop of St Asaph, was a Dominican friar, consecrated on 17 June 1235 (p. 689, note). "
    "The Franciscans at the time of their settlement at Llanfaes had been only some thirteen years in these islands (p. 690). "
    "Under Llywelyn ap Gruffudd the new orders of friars flourished under his protection; Dominican priories came into "
    "existence at Bangor, before 1251, and at Rhuddlan, before 1268; in his train appeared friars ‘so unmistakably Welsh’ "
    "as Jonas of Bangor, Ieuan Goch and Iorwerth ap Cadwgan of Llanfaes; on 16 January 1251 the friars preachers of Bangor "
    "were allowed to carry victuals by water from Degannwy; the prior of the preachers of Bangor was concerned in "
    "Llywelyn’s agreements with Bishop Richard and with Gruffudd ap Gwenwynwyn (pp. 746–747). Llywelyn’s wife Eleanor died "
    "in childbirth in June 1282 and was buried in the friary at Llanfaes (p. 763).",
    "Bu farw Siwan yn Aber ar 2 Chwefror 1237; cludwyd ei chorff dros draeth Lafan a’i rwyfo i lan Môn, lle cysegrwyd "
    "mynwent newydd ger maenor y tywysog yn Llan-faes gan yr Esgob Hywel o Lanelwy; yno cododd Llywelyn dŷ i frodyr "
    "Ffransisgaidd, ‘y sancteiddiaf o’r crefyddwyr, fel y cyfrifid hwy bryd hynny’, i weddïo dros ei henaid (t. 686). Brawd "
    "Dominicaidd oedd Hywel, esgob Llanelwy, a gysegrwyd ar 17 Mehefin 1235 (t. 689, nodyn). Dim ond tua thair blynedd ar "
    "ddeg y buasai’r Ffransisgiaid yn yr ynysoedd hyn pan ymsefydlasant yn Llan-faes (t. 690). Dan Lywelyn ap Gruffudd "
    "ffynnai urddau newydd y brodyr dan ei nawdd; daeth priordai Dominicaidd i fod ym Mangor, cyn 1251, ac yn Rhuddlan, "
    "cyn 1268; yn ei osgordd ceid brodyr ‘mor ddiamheuol Gymreig’ â Jonas o Fangor, Ieuan Goch ac Iorwerth ap Cadwgan o "
    "Lan-faes; ar 16 Ionawr 1251 cafodd brodyr pregethwyr Bangor gludo bwyd ar ddŵr o Ddegannwy; roedd prior "
    "pregethwyr Bangor yn rhan o gytundebau Llywelyn â’r Esgob Richard ac â Gruffudd ap Gwenwynwyn (tt. 746–747). Bu farw "
    "Elinor, gwraig Llywelyn, wrth esgor ym Mehefin 1282 a’i chladdu yn y brodordy yn Llan-faes (t. 763).",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["frw-dwb-madog"] = src(
    "Dictionary of Welsh Biography: Madog ap Gwallter", "Y Bywgraffiadur Cymreig: Madog ap Gwallter",
    "MADOG ap GWALLTER, friar, a religious poet",
    "David Myrddin Lloyd, Dictionary of Welsh Biography", "David Myrddin Lloyd, Y Bywgraffiadur Cymreig",
    "Probably of the second half of the thirteenth century; author of a poem to the Nativity which can be considered the "
    "earliest extant Christmas carol in Welsh, of an ode to God and of englynion to Michael the Archangel; his style is "
    "simpler and his figures more homely than was usual among the Gogynfeirdd; his verse reveals the freshness of the early "
    "Franciscan world, and it is probable that he was himself a Franciscan; the Franciscans are known to have reached Wales "
    "by 1237, when Llywelyn the Great built them a house at Llan-faes; he was a native of a Llanfihangel; Sir Ifor Williams "
    "held it very probable that he was the ‘Frater Walensis madocus edeirnianensis’ who wrote Latin verses stating that "
    "Geoffrey had translated Welsh poems in praise of the ancient valour of the kings of Britain.",
    "Yn perthyn, yn ôl pob tebyg, i ail hanner y drydedd ganrif ar ddeg; awdur cerdd i’r Geni y gellir ei chyfrif y garol "
    "Nadolig hynaf sydd ar gael yn Gymraeg, awdl i Dduw ac englynion i Fihangel Archangel; mae ei arddull yn symlach a’i "
    "ddelweddau’n fwy cartrefol nag arfer ymysg y Gogynfeirdd; dengys ei ganu ffresni’r byd Ffransisgaidd cynnar, ac mae’n "
    "debygol mai Ffransisgiad ydoedd; brodor o Lanfihangel; daliai Syr Ifor Williams mai ef, yn ôl pob tebyg, oedd y "
    "‘Frater Walensis madocus edeirnianensis’ a ysgrifennodd benillion Lladin yn dweud i Sieffre gyfieithu cerddi Cymraeg "
    "i glod dewrder hen frenhinoedd Prydain.",
    url="https://biography.wales/article/s-MADO-APG-1250")

CITES["frw-dwb-anian"] = src(
    "Dictionary of Welsh Biography: Anian II", "Y Bywgraffiadur Cymreig: Anian II",
    "ANIAN II (died 1293), bishop of St Asaph",
    "John Edward Lloyd, Dictionary of Welsh Biography", "John Edward Lloyd, Y Bywgraffiadur Cymreig",
    "On 24 September 1268 the royal assent was announced to the election of Anian, prior of the Dominican convent of "
    "Rhuddlan, as bishop of St Asaph, and he was consecrated on 21 October; the Welsh chronicle in Peniarth MS 20 says "
    "‘Eynnon’ was known as ‘the black friar of Nannau’; he was a party to the settlement between Llywelyn and Dafydd at "
    "Berriew in 1269 and to the compact between Llywelyn and Rhodri at Caernarfon on 12 April 1272; on 30 October 1272 he "
    "appears as the prince’s envoy to Henry III, and is praised by the king as having well performed his task.",
    "Ar 24 Medi 1268 cyhoeddwyd cydsyniad y brenin i ethol Anian, prior cwfaint Dominicaidd Rhuddlan, yn esgob Llanelwy, "
    "a’i gysegru ar 21 Hydref; dywed y cronicl Cymraeg yn llawysgrif Peniarth 20 mai ‘y brawd du o Nannau’ y gelwid "
    "‘Eynnon’; roedd yn rhan o’r cytundeb rhwng Llywelyn a Dafydd yn Aberriw yn 1269 a’r cytundeb rhwng Llywelyn a Rhodri "
    "yng Nghaernarfon ar 12 Ebrill 1272; ar 30 Hydref 1272 mae’n ymddangos fel cennad y tywysog at Harri III, a chanmolir ef "
    "gan y brenin am gyflawni ei orchwyl yn dda.",
    url="https://biography.wales/article/s-ANIA-NII-1293")

CITES["frw-dwb-tudur-aled"] = src(
    "Dictionary of Welsh Biography: Tudur Aled", "Y Bywgraffiadur Cymreig: Tudur Aled",
    "TUDUR ALED (fl. 1480–1526), poet",
    "John Ellis Caerwyn Williams, Dictionary of Welsh Biography", "John Ellis Caerwyn Williams, Y Bywgraffiadur Cymreig",
    "Born in the parish of Llansannan; one of the two bards responsible for the Caerwys eisteddfod of 1524, where he was "
    "made a chaired teacher; Sir Rhys ap Thomas was one of his patrons; it is presumed that he died suddenly at Carmarthen, "
    "and the laments written for him make clear that he was buried in the friars’ graveyard there in the habit of a Grey "
    "Friar, a habit assumed by him on his death-bed in the customary manner of those days.",
    "Ganed ym mhlwyf Llansannan; un o’r ddau fardd a oedd yn gyfrifol am eisteddfod Caerwys 1524, lle gwnaed ef yn "
    "athro cadeiriog; roedd Syr Rhys ap Thomas yn un o’i noddwyr; tybir iddo farw’n sydyn yng Nghaerfyrddin, ac mae’r "
    "marwnadau iddo’n dangos iddo gael ei gladdu ym mynwent y brodyr yno yng ngwisg Brawd Llwyd, gwisg a gymerodd ar "
    "wely angau yn ôl arfer y dyddiau hynny.",
    url="https://biography.wales/article/s-TUDU-ALE-1480")


LONG["friaries-of-wales"] = dict(
    en=[
        "In the thirteenth century a new kind of religious came to Wales. The friars were not monks shut away in a valley "
        "but brothers of the road, who lived on gifts and settled in the towns, at Llanfaes and Bangor, Rhuddlan and "
        "Denbigh, Cardiff, Carmarthen, Haverfordwest, Brecon and Newport. The first of their houses in Wales was raised by "
        "Llywelyn the Great over the grave of his wife Siwan, and the princes of Gwynedd kept friars in their own train. "
        "The friars wrote verse in Cymraeg, buried poets and princes in their churches, and stood by Owain Glyndŵr, until "
        "all ten houses were closed in the years 1537 and 1538.[[cite:frw-mw-llanfaes,frw-lloyd,b3h-brad-friars]]",
        "|| Cymraeg name | Brodordai Cymru, the houses of the brodyr[[cite:frw-mw-llanfaes]]",
        "|| Orders | Franciscans (Grey Friars), Dominicans (Black Friars), Carmelites (White Friars) and Austin Friars[[cite:frw-mw-carmarthen,frw-mw-bangor,frw-mw-denbigh,frw-mw-newport]]",
        "|| Houses | Ten: three Franciscan, five Dominican, one Carmelite, one Austin[[cite:frw-mw-bangor,frw-mw-newport]]",
        "|| First | Llanfaes, founded by Llywelyn the Great for Siwan, 1237[[cite:frw-mw-llanfaes,frw-lloyd]]",
        "|| Closed | Denbigh in 1537; all the rest in 1538[[cite:frw-mw-denbigh,frw-mw-cardiff-grey]]",
        "|| To see | The friary chapel at Christ College, Brecon; the church walls at Denbigh; the Black Friars’ plan in Bute Park, Cardiff[[cite:frw-mw-brecon,frw-mw-denbigh,frw-mw-cardiff-black]]",
        "## Brothers of the Road",
        "The friars were the newest religious of the Middle Ages. St Francis of Assisi and St Dominic founded their orders "
        "early in the thirteenth century, and the Franciscans had been in Britain only some thirteen years when they came "
        "to Llanfaes in 1237.[[cite:frw-lloyd]] Unlike the monks of Strata Florida or Aberconwy, who lived on great estates "
        "of land and sheep, the friars held little land of their own and lived on the gifts of the people around them. "
        "That is why their houses stood in and beside the towns: outside Cardiff’s west and north gates, south of Lammas "
        "Street in Carmarthen, on Bridge Street in Haverfordwest, on the edge of Denbigh and beside the river at "
        "Newport.[[cite:frw-mw-cardiff-black,frw-mw-cardiff-grey,frw-mw-carmarthen,frw-mw-haverfordwest,frw-mw-denbigh,frw-mw-newport]]",
        "Wales had ten friaries in all. The Franciscans, the Grey Friars or Friars Minor, had houses at Llanfaes, Cardiff "
        "and Carmarthen. The Dominicans, the Black Friars or Friars Preachers, had five houses, at Bangor, Rhuddlan, "
        "Haverfordwest, Cardiff and Brecon, and a record of 1291, the year after her death, credits Queen Eleanor of Castile with a gift of a hundred shillings to each of them. The Carmelites, the White Friars, had one house, at Denbigh, and the Austin Friars one, at Newport. Over forty "
        "wills that survive from Wales leave gifts to the friars, from lords and bishops to the townspeople, and "
        "cattle were among the gifts most often given.[[cite:frw-mw-bangor,frw-mw-denbigh,frw-mw-newport,frw-mw-cardiff-grey]]",
        "## Llanfaes: Llywelyn’s Gift for Siwan",
        "Siwan, the wife of Llywelyn the Great and the daughter of King John, died at Aber on 2 February 1237. Her body was "
        "carried across the sands of Lafan and ferried over to Anglesey, where, near the prince’s manor of Llanfaes, a new "
        "burying-ground had been consecrated by Hugh, bishop of St Asaph, himself a Dominican friar. There she was laid to "
        "rest, and over her grave Llywelyn built a house for the Franciscans, ‘the most saintly of the religious, as they "
        "were then accounted’, so that they might pray for her soul.[[cite:frw-lloyd]] Samuel Lewis wrote that she was "
        "buried there as she herself had wished, and that the friary chapel was built over her tomb.[[cite:lfs-lewis-llanvaes]]",
        "Llanfaes became the burial church of Gwynedd. Forty-five years later Eleanor de Montfort, wife of Llywelyn ap "
        "Gruffudd, Prince of Wales, died in childbirth in June 1282 and was buried in the same friary as Siwan.[[cite:frw-lloyd]] "
        "Lewis wrote that many lords slain in the Welsh wars were buried there too.[[cite:lfs-lewis-llanvaes]] Iolo Goch, "
        "the great poet of the fourteenth century, told of the burial of Goronwy ap Tudur of Penmynydd at Llanfaes in "
        "1382, and the fine alabaster tomb of Gronw Fychan and his wife, now in the Tudor chapel of Penmynydd church, came "
        "from the friars’ church at Llanfaes.[[cite:frw-mw-llanfaes-iolo,g19-cadw-penmynydd]] "
        "Siwan’s stone coffin, with its graceful carving and the crowned head of a lady on its lid, was torn from its place "
        "when the friary was closed. For more than two and a half centuries it lay by a brook as a horse trough, until Lord "
        "Bulkeley had it set under an arch at Baron Hill, and today it lies in the church of St Mary and St Nicholas at "
        "Beaumaris.[[cite:lfs-lewis-llanvaes,frw-lloyd,frw-mw-llanfaes]]",
        "-> place-llan-faes.html | Llanfaes, the princes’ town and the friars’ first home",
        "-> person-siwan.html | Siwan, Lady of Wales",
        "## The Dominicans and the Princes",
        "The Dominicans, the Friars Preachers, came to Gwynedd under Llywelyn ap Gruffudd, and they found in him a true "
        "patron. The friary at Bangor, founded by the prince, is first named in 1251, when the king’s justiciar at Chester "
        "was told to let the friars preachers of Bangor carry their food by water from Deganwy. Rhuddlan followed in or "
        "before 1258, again of Llywelyn’s founding, and by 1283 twenty-three friars lived there.[[cite:frw-mw-bangor,frw-mw-rhuddlan,frw-lloyd]] "
        "J. E. Lloyd wrote that ‘the new orders of friars flourished under his protection’, and that in the prince’s own "
        "train were friars ‘so unmistakably Welsh as Jonas of Bangor and Ieuan Goch and Iorwerth ap Cadwgan of "
        "Llanfaes’.[[cite:frw-lloyd]]",
        "The friars served the prince in the business of his state. The prior of the preachers of Bangor took part in "
        "Llywelyn’s agreements with Bishop Richard of Bangor and with Gruffudd ap Gwenwynwyn of Powys.[[cite:frw-lloyd]] "
        "Anian of Nannau, prior of the Dominicans of Rhuddlan, whom a Welsh chronicle calls ‘the black friar of Nannau’, "
        "was made bishop of St Asaph in 1268. He took part in the settlements between Llywelyn and his brothers Dafydd "
        "and Rhodri, and on 30 October 1272 he went as the prince’s envoy to Henry III, who praised him for doing his "
        "errand well.[[cite:frw-dwb-anian,frw-mw-rhuddlan]]",
        "Both houses drew pilgrims from all over the north. The rood of Bangor, the great cross over the screen of the "
        "friars’ church, was counted the holiest relic in north Wales, and pilgrims flocked to the rood at Rhuddlan too. "
        "The wars of 1277 to 1283 fell hard on them, and in 1284 the king paid the Dominicans of Bangor £100 for the damage "
        "done, a great sum for a house of friars.[[cite:frw-mw-bangor,frw-mw-rhuddlan]] The friars of Bangor kept the "
        "friendship of the great families of Gwynedd long after: Tudur ap Goronwy of Penmynydd, of the line from which the "
        "Tudors came, was knighted and was buried in the friary at Bangor on 19 September 1367.[[cite:f30c-pen3-penmynydd]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, founder of the friaries at Bangor and Rhuddlan",
        "-> person-eleanor-de-montfort.html | Eleanor de Montfort, buried at Llanfaes",
        "## Poets in Grey",
        "The friars spoke to the people in their own words, and in Wales that meant Cymraeg. Brother Madog ap Gwallter, a "
        "poet of the later thirteenth century and a friar, wrote a poem to the Nativity that is counted "
        "the earliest Christmas carol in Cymraeg, with an ode to God and verses to Michael the Archangel. His style, the "
        "Dictionary of Welsh Biography says, was simpler and his pictures more homely than those of the court poets of his "
        "day, and his verse carries the freshness of the early Franciscan world. He was a native of a Llanfihangel, and "
        "Sir Ifor Williams held that he was the ‘Welsh brother Madog of Edeirnion’ who wrote Latin lines in praise of the "
        "old valour of the kings of Britain.[[cite:frw-dwb-madog]]",
        "The poets, in turn, loved the friars. Tudur Aled, the master poet of the early sixteenth century and one of the "
        "two bards behind the eisteddfod of Caerwys in 1524, died at Carmarthen about 1526. The laments written for him "
        "tell that he took the habit of a Grey Friar on his deathbed, as was the custom of the day, and that he was buried "
        "in the friars’ graveyard there.[[cite:frw-dwb-tudur-aled,frw-mw-carmarthen]] Iolo Goch sang of burials at Llanfaes, "
        "and Lewys Glyn Cothi and Dafydd Nanmor sang elegies for Edmund Tudor, who lay with the Grey Friars of Carmarthen, so "
        "that the friars’ churches live on in the poetry of Wales.[[cite:frw-mw-llanfaes-iolo,g20-dwb-edmund]]",
        "-> text-geni-crist.html | Geni Crist, the Christmas carol of Madog ap Gwallter",
        "-> person-tudur-aled.html | Tudur Aled, buried in the habit of a Grey Friar",
        "## The Friars and Owain Glyndŵr",
        "When Owain Glyndŵr rose in 1400, the friars of Llanfaes stood with him. A. G. Bradley wrote that the Franciscans "
        "were ‘without doubt the one order of the clergy that favoured Welsh independence’. In the autumn of 1400 Henry IV "
        "marched through north Wales to Anglesey and drove the Franciscans out of Llanfaes as friends of Owain, and the "
        "house lay empty from 1401.[[cite:b3h-brad-friars,frw-mw-llanfaes]] It was only in 1414 that Henry V brought friars "
        "back to Llanfaes, ordering that eight friars should always live there. The Grey Friars of Anglesey had paid for "
        "their loyalty to the Prince of Wales with the loss of their house for fourteen years.[[cite:frw-mw-llanfaes]]",
        "Owain remembered his friends. When he took Cardiff in 1404 and set the town on fire, he spared one house, that of "
        "the Grey Friars in Crockherbtown. The castle’s own history gives the reason: it was the Grey Friars who had given "
        "Christian burial to Llywelyn Bren, the lord of Senghenydd who had led the rising of the Welsh of Glamorgan in "
        "1316 and was put to death at Cardiff.[[cite:cf-wylie-1404,cf-cc-despensers,frw-mw-cardiff-grey]] Elsewhere the war "
        "touched the friars as it touched every town. The Black Friars outside Cardiff’s west gate were burned with the "
        "town, and the Austin friary at Newport was destroyed about 1402 and rebuilt after the war by the duke of "
        "Buckingham.[[cite:bfc-conway1,frw-mw-newport]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-llywelyn-bren.html | Llywelyn Bren, buried by the Grey Friars of Cardiff",
        "## The Houses of the South",
        "The friars of south Wales lived in the busy towns of the March. At Cardiff the Dominicans had settled by 1243 on "
        "the bank of the Taff near the West Gate, and the Franciscans by 1284 outside the north gate. Adam of Usk, the "
        "chronicler of Owain’s war, left money in his will for thirty masses from each of the friars of Cardiff and from "
        "the Austin friars of Newport.[[cite:frw-mw-cardiff-black,frw-mw-cardiff-grey,b3h-usk-will]] The Newport house, "
        "the only one of its order in Wales, was founded shortly before 1377 by Hugh, earl of Stafford, with leave from the "
        "pope for twelve friars, and Jasper Tudor, uncle of Henry VII, left its friars twenty shillings in 1495.[[cite:frw-mw-newport]]",
        "The Grey Friars of Carmarthen, founded by 1282, became one of the wealthiest Franciscan houses in Britain and the "
        "favourite burial church of the lords of the south-west. Edmund Tudor, father of Henry VII, died at Carmarthen in "
        "November 1456 and was buried there, and his body lay in the friars’ church until the friary was closed, when his tomb was "
        "carried to the choir of St Davids Cathedral. Sir Rhys ap Thomas, a benefactor of many Welsh religious houses, was buried "
        "there in 1525, leaving the friars £20, and in 1536 Bishop Barlow even proposed moving the cathedral of St Davids "
        "into the friary.[[cite:frw-mw-carmarthen,g20-dwb-edmund]]",
        "In the far west the Dominicans of St Saviour’s at Haverfordwest were founded by 1246, when Henry III gave ten "
        "marks towards their church. By 1291 thirty-nine friars lived there, and pilgrims came to their image of the Virgin "
        "with its miraculous taper. At Brecon the Dominican friary of St Nicholas was founded in 1269, a small house "
        "that held about six acres of land when it closed. Sir Rhys ap Thomas left £2 13s 4d for new "
        "vestments for both houses.[[cite:frw-mw-haverfordwest,frw-mw-brecon]]",
        "-> story-black-friars-of-cardiff.html | The Black Friars of Cardiff",
        "-> person-edmund-tudor.html | Edmund Tudor, first buried by the Grey Friars of Carmarthen",
        "-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas, buried at Carmarthen",
        "## The White Friars of Denbigh",
        "Wales had one house of Carmelites, the White Friars, just outside the walls of Denbigh. It was founded in the 1270s "
        "or 1280s, and John Speed named John de Swynmore as its founder, though the Salusburys were its great "
        "patrons later: John Salusbury, son of Thomas, died on 9 March 1489 and was buried there. The church, with the "
        "friars’ choir to the east and a nave for the people to the west, stood whole until a fire in the late nineteenth "
        "century, and its blocked east window still stands.[[cite:frw-mw-denbigh]] "
        "In the sixteenth century the bishops of St Asaph made their home in the Bishop’s Chamber on the east side of the "
        "friars’ cloister, and the range to the south, where the friars had their hall and dormitory, lives on as Abbey "
        "Cottage. Speed’s plan of Denbigh in 1610 marks the place as ‘The Abbey’. The ruins are in the care of Cadw. The church is closed for now, so check Cadw’s visitor page before travelling.[[cite:frw-mw-denbigh,frw-cadw-denbigh]]",
        "-> town-denbigh.html | Denbigh, the town",
        "## The Closing of 1538",
        "The friaries were closed in the same years as the abbeys and priories of Wales. Denbigh went first, in 1537, when only four friars "
        "were left. The rest were surrendered in 1538 to Richard Ingworth, suffragan bishop of Dover, whom Henry VIII sent "
        "round the friaries of England and Wales.[[cite:frw-mw-denbigh,frw-mw-haverfordwest]] On 2 September the prior of "
        "Haverfordwest and his seven friars signed away their house, and the name of the last friar to sign was smeared "
        "over, as if he had taken back his consent at the last moment. On 6 September Ingworth came to Cardiff, where the "
        "warden of the Grey Friars, Thomas Gwyn, and his eight brothers signed the deed in their hall, and the seven Black "
        "Friars across the town did the same.[[cite:frw-mw-haverfordwest,frw-mw-cardiff-grey,frw-mw-cardiff-black]]",
        "Two days later, on 8 September, Richard Batte, the last prior of the Austin friars, gave up the house at "
        "Newport.[[cite:frw-mw-newport]] At Carmarthen there were fourteen friars, at Brecon ten, and at Llanfaes, once "
        "Siwan’s church, only four. At Bangor many of the buildings were already in ruins, and Edward Griffith of the "
        "local gentry wanted the place for a town house. Rhuddlan closed the same year.[[cite:frw-mw-carmarthen,frw-mw-brecon,frw-mw-llanfaes,frw-mw-bangor,frw-mw-rhuddlan]] "
        "Even so, a will of October 1538 still left six shillings and eightpence to the friars of Bangor, the people’s "
        "last gift to the brothers who had served them for nearly three hundred years.[[cite:frw-mw-bangor]]",
        "## What Can Be Seen Today",
        "At Brecon the friary lives on as a school. Henry VIII founded a school there in 1541, and Christ College, Brecon, "
        "still uses the choir of the friars’ thirteenth-century church as its chapel, with six old choir stalls whose "
        "carved misericords show an angel, a skeleton, lions and a horse.[[cite:frw-mw-brecon]] At Denbigh the friary "
        "church stands roofless in Cadw’s care. In Bute Park in Cardiff the plan of the Black Friars’ church and cloister, "
        "uncovered between 1887 and 1897, is laid out in low walls in the grass.[[cite:frw-mw-denbigh,frw-mw-cardiff-black]] "
        "At Rhuddlan a farm stands on the friary, with old stones built into its walls, and the tomb of William Freney, "
        "the Dominican archbishop of Edessa, was carried to St Mary’s parish church.[[cite:frw-mw-rhuddlan]]",
        "Elsewhere the friaries lie under the modern towns: a bus station at Newport, Capital Tower in Cardiff, a "
        "supermarket at Carmarthen, where the ground was dug with care in the 1980s and 1990s before it was built on, and "
        "Bridge Street in Haverfordwest.[[cite:frw-mw-newport,frw-mw-cardiff-grey,frw-mw-carmarthen,frw-mw-haverfordwest]] "
        "At Llanfaes the friary was pulled down soon after its closing, all but its church, which stood as a granary and "
        "stable until the middle of the nineteenth century; tiles marked with oak leaves and acorns have been found on the "
        "site.[[cite:frw-mw-llanfaes,lfs-luau-friary]] Siwan’s coffin at Beaumaris and the Tudor tomb at Penmynydd keep "
        "its memory.[[cite:frw-mw-llanfaes,g19-cadw-penmynydd]]",
        "-> town-beaumaris.html | Beaumaris, where Siwan’s coffin lies",
        "-> place-penmynydd.html | Penmynydd, home of the Tudor tomb from Llanfaes",
        "The friars of Wales were few in number, ten houses and a few score brothers, but they stood close to the heart "
        "of the nation. Their first house was a prince’s gift of love, raised over Siwan’s grave at Llanfaes; their "
        "Dominicans served Llywelyn ap Gruffudd as envoys and counsellors; their brother Madog ap Gwallter gave Cymraeg its "
        "first Christmas carol; their Grey Friars of Anglesey lost their house for standing by Owain Glyndŵr, and Owain "
        "spared the Grey Friars of Cardiff in return. In their churches lay a Lady of Wales and a Princess of Wales, the "
        "forefathers of the Tudors and the master poet Tudur Aled, and in the Welsh poems and Welsh graves they left "
        "behind, the brothers of the road are remembered still.[[cite:frw-lloyd,frw-dwb-madog,b3h-brad-friars,cf-wylie-1404,frw-dwb-tudur-aled]]",
        "-> place-llan-faes.html | Llanfaes",
        "-> person-siwan.html | Siwan",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, founder of Llanfaes friary",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> story-black-friars-of-cardiff.html | The Black Friars of Cardiff",
        "-> place-carmarthen-priory.html | Carmarthen Priory, the canons’ house in the same town",
        "-> person-edmund-tudor.html | Edmund Tudor",
        "-> person-iolo-goch.html | Iolo Goch",
        "-> event-glyndwrs-rising.html | Owain Glyndŵr’s rising",
        "-> place-brecon-cathedral.html | Brecon Cathedral",
        "-> place-rhuddlan.html | Rhuddlan",
        "-> town-haverfordwest.html | Haverfordwest",
        "-> town-newport.html | Newport",
        "-> town-bangor.html | Bangor",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yn y drydedd ganrif ar ddeg daeth math newydd o grefyddwyr i Gymru. Nid mynaich wedi’u cau mewn dyffryn oedd y "
        "brodyr, ond brodyr y ffordd, a oedd yn byw ar roddion ac yn ymsefydlu yn y trefi, yn Llan-faes a Bangor, Rhuddlan "
        "a Dinbych, Caerdydd, Caerfyrddin, Hwlffordd, Aberhonddu a Chasnewydd. Cododd Llywelyn Fawr y cyntaf o’u tai yng "
        "Nghymru dros fedd ei wraig Siwan, a chadwai tywysogion Gwynedd frodyr yn eu gosgordd eu hunain. Canodd y brodyr "
        "yn Gymraeg, claddasant feirdd a thywysogion yn eu heglwysi, a safasant gydag Owain Glyndŵr, nes cau’r deg tŷ i "
        "gyd yn y blynyddoedd 1537 a 1538.[[cite:frw-mw-llanfaes,frw-lloyd,b3h-brad-friars]]",
        "|| Enw Saesneg | The friaries of Wales[[cite:frw-mw-llanfaes]]",
        "|| Urddau | Ffransisgiaid (Brodyr Llwydion), Dominiciaid (Brodyr Duon), Carmeliaid (Brodyr Gwynion) a Brodyr Awstin[[cite:frw-mw-carmarthen,frw-mw-bangor,frw-mw-denbigh,frw-mw-newport]]",
        "|| Tai | Deg: tri Ffransisgaidd, pump Dominicaidd, un Carmelaidd, un Awstinaidd[[cite:frw-mw-bangor,frw-mw-newport]]",
        "|| Y cyntaf | Llan-faes, a sefydlwyd gan Lywelyn Fawr er cof am Siwan, 1237[[cite:frw-mw-llanfaes,frw-lloyd]]",
        "|| Caewyd | Dinbych yn 1537; y lleill i gyd yn 1538[[cite:frw-mw-denbigh,frw-mw-cardiff-grey]]",
        "|| I’w gweld | Capel y brodordy yng Ngholeg Crist, Aberhonddu; muriau’r eglwys yn Ninbych; cynllun y Brodyr Duon ym Mharc Bute, Caerdydd[[cite:frw-mw-brecon,frw-mw-denbigh,frw-mw-cardiff-black]]",
        "## Brodyr y Ffordd",
        "Y brodyr oedd crefyddwyr mwyaf newydd yr Oesoedd Canol. Sefydlodd Sant Ffransis o Assisi a Sant Dominic eu "
        "hurddau yn gynnar yn y drydedd ganrif ar ddeg, a dim ond tua thair blynedd ar ddeg y buasai’r Ffransisgiaid ym "
        "Mhrydain pan ddaethant i Lan-faes yn 1237.[[cite:frw-lloyd]] Yn wahanol i fynaich Ystrad Fflur neu Aberconwy, a "
        "oedd yn byw ar stadau mawr o dir a defaid, ychydig o dir oedd gan y brodyr o’u heiddo eu hunain, ac roeddent yn "
        "byw ar roddion y bobl o’u cwmpas. Dyna pam y safai eu tai yn y trefi ac wrth eu hymyl: y tu allan i byrth "
        "gorllewinol a gogleddol Caerdydd, i’r de o Lammas Street yng Nghaerfyrddin, ar Bridge Street yn Hwlffordd, ar gyrion "
        "Dinbych ac wrth yr afon yng Nghasnewydd.[[cite:frw-mw-cardiff-black,frw-mw-cardiff-grey,frw-mw-carmarthen,frw-mw-haverfordwest,frw-mw-denbigh,frw-mw-newport]]",
        "Roedd deg brodordy yng Nghymru i gyd. Roedd gan y Ffransisgiaid, y Brodyr Llwydion neu’r Brodyr Lleiaf, dai yn "
        "Llan-faes, Caerdydd a Chaerfyrddin. Roedd gan y Dominiciaid, y Brodyr Duon neu’r Brodyr Pregethwyr, bum tŷ, ym "
        "Mangor, Rhuddlan, Hwlffordd, Caerdydd ac Aberhonddu, ac mae cofnod o 1291, y flwyddyn ar ôl ei marw, yn nodi rhodd o gan swllt gan y Frenhines Eleanor o Castile i bob un ohonynt. Roedd gan y Carmeliaid, y Brodyr Gwynion, un tŷ, yn Ninbych, a Brodyr Awstin un, yng "
        "Nghasnewydd. Mae dros ddeugain o ewyllysiau sydd wedi goroesi o Gymru yn gadael rhoddion i’r brodyr, gan "
        "arglwyddi, esgobion a phobl y trefi, a gwartheg ymysg y rhoddion amlaf.[[cite:frw-mw-bangor,frw-mw-denbigh,frw-mw-newport,frw-mw-cardiff-grey]]",
        "## Llan-faes: Rhodd Llywelyn i Siwan",
        "Bu farw Siwan, gwraig Llywelyn Fawr a merch y Brenin John, yn Aber ar 2 Chwefror 1237. Cludwyd ei chorff dros "
        "draeth Lafan a’i rwyfo drosodd i Fôn, lle roedd mynwent newydd ger maenor y tywysog yn Llan-faes wedi’i chysegru "
        "gan Hugh, esgob Llanelwy, a oedd ei hun yn frawd Dominicaidd. Yno y rhoddwyd hi i orffwys, a thros ei bedd "
        "cododd Llywelyn dŷ i’r Ffransisgiaid, ‘y sancteiddiaf o’r crefyddwyr, fel y cyfrifid hwy bryd hynny’, er mwyn "
        "iddynt weddïo dros ei henaid.[[cite:frw-lloyd]] Ysgrifennodd Samuel Lewis iddi gael ei chladdu yno yn ôl ei "
        "dymuniad ei hun, ac i gapel y brodordy gael ei godi dros ei bedd.[[cite:lfs-lewis-llanvaes]]",
        "Daeth Llan-faes yn eglwys gladdu Gwynedd. Bum mlynedd a deugain yn ddiweddarach bu farw Elinor de Montfort, "
        "gwraig Llywelyn ap Gruffudd, Tywysog Cymru, wrth esgor ym Mehefin 1282, a chladdwyd hi yn yr un brodordy â "
        "Siwan.[[cite:frw-lloyd]] Ysgrifennodd Lewis fod llawer o arglwyddi a laddwyd yn rhyfeloedd Cymru wedi’u claddu "
        "yno hefyd.[[cite:lfs-lewis-llanvaes]] Canodd Iolo Goch, bardd mawr y bedwaredd ganrif ar ddeg, am gladdu Goronwy ap "
        "Tudur o Benmynydd yn Llan-faes yn 1382, a daeth beddrod alabastr cain Gronw Fychan a’i wraig, sydd bellach yng "
        "nghapel y Tuduriaid yn eglwys Penmynydd, o eglwys y brodyr yn Llan-faes.[[cite:frw-mw-llanfaes-iolo,g19-cadw-penmynydd]] "
        "Rhwygwyd arch garreg Siwan, gyda’i cherfio cain a phen arglwyddes goronog ar ei chaead, o’i lle pan gaewyd y "
        "brodordy. Am dros ddwy ganrif a hanner gorweddai wrth nant fel cafn i geffylau, nes i’r Arglwydd Bulkeley ei "
        "gosod dan fwa yn y Baron Hill, a heddiw mae’n gorwedd yn eglwys y Santes Fair a Sant Nicolas ym "
        "Miwmares.[[cite:lfs-lewis-llanvaes,frw-lloyd,frw-mw-llanfaes]]",
        "-> place-llan-faes.html | Llan-faes, tref y tywysogion a chartref cyntaf y brodyr",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru",
        "## Y Dominiciaid a’r Tywysogion",
        "Daeth y Dominiciaid, y Brodyr Pregethwyr, i Wynedd dan Lywelyn ap Gruffudd, a chawsant ynddo noddwr gwir. Enwir "
        "y brodordy ym Mangor, a sefydlwyd gan y tywysog, gyntaf yn 1251, pan ddywedwyd wrth ustus y brenin yng Nghaer am "
        "adael i frodyr pregethwyr Bangor gludo’u bwyd ar ddŵr o Ddegannwy. Dilynodd Rhuddlan yn 1258 neu cyn hynny, eto "
        "o sefydliad Llywelyn, ac erbyn 1283 roedd tri brawd ar hugain yn byw yno.[[cite:frw-mw-bangor,frw-mw-rhuddlan,frw-lloyd]] "
        "Ysgrifennodd J. E. Lloyd fod ‘urddau newydd y brodyr wedi ffynnu dan ei nawdd’, a bod brodyr ‘mor ddiamheuol "
        "Gymreig’ â Jonas o Fangor, Ieuan Goch ac Iorwerth ap Cadwgan o Lan-faes yng ngosgordd y tywysog ei hun.[[cite:frw-lloyd]]",
        "Gwasanaethai’r brodyr y tywysog ym musnes ei wladwriaeth. Cymerodd prior pregethwyr Bangor ran yng nghytundebau "
        "Llywelyn â’r Esgob Richard o Fangor ac â Gruffudd ap Gwenwynwyn o Bowys.[[cite:frw-lloyd]] Gwnaed Anian o Nannau, "
        "prior Dominiciaid Rhuddlan, a elwir gan gronicl Cymraeg yn ‘y brawd du o Nannau’, yn esgob Llanelwy yn 1268. "
        "Cymerodd ran yn y cytundebau rhwng Llywelyn a’i frodyr Dafydd a Rhodri, ac ar 30 Hydref 1272 aeth yn gennad y "
        "tywysog at Harri III, a’i canmolodd am gyflawni ei neges yn dda.[[cite:frw-dwb-anian,frw-mw-rhuddlan]]",
        "Denai’r ddau dŷ bererinion o bob rhan o’r gogledd. Cyfrifid crog Bangor, y groes fawr uwchben sgrîn eglwys y "
        "brodyr, yn grair sancteiddiaf gogledd Cymru, a thyrrai pererinion at grog Rhuddlan hefyd. Syrthiodd rhyfeloedd "
        "1277 i 1283 yn drwm arnynt, ac yn 1284 talodd y brenin £100 i Ddominiciaid Bangor am y difrod, swm mawr i dŷ o "
        "frodyr.[[cite:frw-mw-bangor,frw-mw-rhuddlan]] Cadwodd brodyr Bangor gyfeillgarwch teuluoedd mawr Gwynedd am "
        "amser hir wedyn: urddwyd Tudur ap Goronwy o Benmynydd, o’r llinach y daeth y Tuduriaid ohoni, yn farchog, a "
        "chladdwyd ef yn y brodordy ym Mangor ar 19 Medi 1367.[[cite:f30c-pen3-penmynydd]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, sefydlydd brodordai Bangor a Rhuddlan",
        "-> person-eleanor-de-montfort.html | Elinor de Montfort, a gladdwyd yn Llan-faes",
        "## Beirdd mewn Llwyd",
        "Siaradai’r brodyr â’r bobl yn eu geiriau eu hunain, ac yng Nghymru golygai hynny’r Gymraeg. Lluniodd y Brawd "
        "Madog ap Gwallter, bardd o ddiwedd y drydedd ganrif ar ddeg a brawd o urdd y brodyr, gerdd i’r Geni a "
        "gyfrifir y garol Nadolig gynharaf yn Gymraeg, gydag awdl i Dduw a phenillion i Fihangel Archangel. Roedd ei "
        "arddull, medd y Bywgraffiadur Cymreig, yn symlach a’i ddelweddau’n fwy cartrefol na rhai beirdd y llys yn ei "
        "ddydd, ac mae ei ganu’n cario ffresni’r byd Ffransisgaidd cynnar. Brodor o Lanfihangel ydoedd, a daliai Syr Ifor "
        "Williams mai ef oedd ‘y brawd Cymreig Madog o Edeirnion’ a ysgrifennodd linellau Lladin i glod hen ddewrder "
        "brenhinoedd Prydain.[[cite:frw-dwb-madog]]",
        "Roedd y beirdd, yn eu tro, yn caru’r brodyr. Bu farw Tudur Aled, pencerdd dechrau’r unfed ganrif ar bymtheg ac un "
        "o’r ddau fardd y tu ôl i eisteddfod Caerwys yn 1524, yng Nghaerfyrddin tua 1526. Mae’r marwnadau iddo’n adrodd "
        "iddo gymryd gwisg Brawd Llwyd ar wely angau, yn ôl arfer y dydd, a’i gladdu ym mynwent y brodyr yno.[[cite:frw-dwb-tudur-aled,frw-mw-carmarthen]] "
        "Canodd Iolo Goch am gladdedigaethau yn Llan-faes, a chanodd Lewys Glyn Cothi a Dafydd Nanmor farwnadau i Edmwnd Tudur, a orweddai gyda Brodyr "
        "Llwydion Caerfyrddin, fel bod eglwysi’r brodyr yn fyw o hyd ym marddoniaeth Cymru.[[cite:frw-mw-llanfaes-iolo,g20-dwb-edmund]]",
        "-> text-geni-crist.html | Geni Crist, carol Nadolig Madog ap Gwallter",
        "-> person-tudur-aled.html | Tudur Aled, a gladdwyd yng ngwisg Brawd Llwyd",
        "## Y Brodyr ac Owain Glyndŵr",
        "Pan gododd Owain Glyndŵr yn 1400, safodd brodyr Llan-faes gydag ef. Ysgrifennodd A. G. Bradley mai’r "
        "Ffransisgiaid, yn ddiau, oedd yr unig urdd o’r clerigwyr a ffafriai annibyniaeth Cymru. Yn hydref 1400 gorymdeithiodd "
        "Harri IV drwy ogledd Cymru i Fôn a gyrru’r Ffransisgiaid o Lan-faes fel cyfeillion i Owain, a bu’r tŷ’n wag o "
        "1401.[[cite:b3h-brad-friars,frw-mw-llanfaes]] Dim ond yn 1414 y daeth Harri V â brodyr yn ôl i Lan-faes, gan "
        "orchymyn bod wyth brawd i fyw yno bob amser. Roedd Brodyr Llwydion Môn wedi talu am eu teyrngarwch i Dywysog "
        "Cymru â cholli eu tŷ am bedair blynedd ar ddeg.[[cite:frw-mw-llanfaes]]",
        "Cofiodd Owain ei gyfeillion. Pan gipiodd Gaerdydd yn 1404 a rhoi’r dref ar dân, arbedodd un tŷ, tŷ’r Brodyr "
        "Llwydion yn Crockherbtown. Mae hanes y castell ei hun yn rhoi’r rheswm: y Brodyr Llwydion a roddodd gladdedigaeth "
        "Gristnogol i Lywelyn Bren, arglwydd Senghennydd a arweiniodd wrthryfel Cymry Morgannwg yn 1316 ac a roddwyd i "
        "farwolaeth yng Nghaerdydd.[[cite:cf-wylie-1404,cf-cc-despensers,frw-mw-cardiff-grey]] Mewn mannau eraill cyffyrddodd "
        "y rhyfel â’r brodyr fel â phob tref. Llosgwyd y Brodyr Duon y tu allan i borth gorllewinol Caerdydd gyda’r dref, "
        "a dinistriwyd brodordy Awstin yng Nghasnewydd tua 1402 a’i ailgodi wedi’r rhyfel gan ddug Buckingham.[[cite:bfc-conway1,frw-mw-newport]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> person-llywelyn-bren.html | Llywelyn Bren, a gladdwyd gan Frodyr Llwydion Caerdydd",
        "## Tai’r De",
        "Roedd brodyr de Cymru’n byw yn nhrefi prysur y Mers. Yng Nghaerdydd roedd y Dominiciaid wedi ymsefydlu erbyn 1243 "
        "ar lan Taf ger y Porth Gorllewinol, a’r Ffransisgiaid erbyn 1284 y tu allan i’r porth gogleddol. Gadawodd Adda o "
        "Frynbuga, croniclydd rhyfel Owain, arian yn ei ewyllys am ddeg ar hugain o offerennau gan bob un o frodyr "
        "Caerdydd a chan frodyr Awstin Casnewydd.[[cite:frw-mw-cardiff-black,frw-mw-cardiff-grey,b3h-usk-will]] Sefydlwyd tŷ "
        "Casnewydd, yr unig un o’i urdd yng Nghymru, ychydig cyn 1377 gan Hugh, iarll Stafford, gyda chaniatâd y pab i "
        "ddeuddeg brawd, a gadawodd Siasbar Tudur, ewythr Harri VII, ugain swllt i’w frodyr yn 1495.[[cite:frw-mw-newport]]",
        "Daeth Brodyr Llwydion Caerfyrddin, a sefydlwyd erbyn 1282, yn un o dai Ffransisgaidd cyfoethocaf Prydain ac yn "
        "hoff eglwys gladdu arglwyddi’r de-orllewin. Bu farw Edmwnd Tudur, tad Harri VII, yng Nghaerfyrddin ym mis "
        "Tachwedd 1456 a chladdwyd ef yno, a gorweddodd ei gorff yn eglwys y brodyr hyd y cau, pan gludwyd ei feddrod i "
        "gôr Eglwys Gadeiriol Tyddewi. Claddwyd Syr Rhys ap Thomas, noddwr llawer o dai crefydd Cymru, yno yn 1525, gan "
        "adael £20 i’r brodyr, ac yn 1536 cynigiodd yr Esgob Barlow hyd yn oed symud eglwys gadeiriol Tyddewi i’r "
        "brodordy.[[cite:frw-mw-carmarthen,g20-dwb-edmund]]",
        "Yn y gorllewin pell sefydlwyd Dominiciaid Sant Saviour yn Hwlffordd erbyn 1246, pan roddodd Harri III ddeg marc at "
        "eu heglwys. Erbyn 1291 roedd pedwar brawd ar bymtheg ar hugain yn byw yno, a deuai pererinion at eu delw o’r Forwyn "
        "a’i channwyll wyrthiol. Yn Aberhonddu sefydlwyd brodordy Dominicaidd Sant Nicolas yn 1269, tŷ bychan "
        "a ddaliai tua chwe erw o dir pan gaewyd ef. Gadawodd Syr Rhys ap Thomas £2 13s 4c am wisgoedd "
        "newydd i’r ddau dŷ.[[cite:frw-mw-haverfordwest,frw-mw-brecon]]",
        "-> story-black-friars-of-cardiff.html | Brodyr Duon Caerdydd",
        "-> person-edmund-tudor.html | Edmwnd Tudur, a gladdwyd gyntaf gan Frodyr Llwydion Caerfyrddin",
        "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas, a gladdwyd yng Nghaerfyrddin",
        "## Brodyr Gwynion Dinbych",
        "Un tŷ o Garmeliaid, y Brodyr Gwynion, oedd yng Nghymru, ychydig y tu allan i furiau Dinbych. Fe’i sefydlwyd yn y "
        "1270au neu’r 1280au, ac enwodd John Speed John de Swynmore yn sefydlydd iddo, er mai’r Salbriaid oedd ei "
        "noddwyr mawr wedyn: bu farw John Salbri, mab Thomas, ar 9 Mawrth 1489 a chladdwyd ef yno. Safodd yr eglwys, gyda "
        "chôr y brodyr i’r dwyrain a chorff i’r bobl i’r gorllewin, yn gyfan hyd dân ddiwedd y bedwaredd ganrif ar bymtheg, "
        "ac mae ei ffenestr ddwyreiniol gaeedig yn sefyll o hyd.[[cite:frw-mw-denbigh]] "
        "Yn yr unfed ganrif ar bymtheg gwnaeth esgobion Llanelwy eu cartref yn Siambr yr Esgob ar ochr ddwyreiniol clas y "
        "brodyr, ac mae’r rhes i’r de, lle roedd neuadd a hundy’r brodyr, yn fyw o hyd fel Abbey Cottage. Mae cynllun Speed "
        "o Ddinbych yn 1610 yn nodi’r lle fel ‘The Abbey’. Mae’r adfeilion yng ngofal Cadw. Mae’r eglwys ar gau am y tro, felly edrychwch ar dudalen ymwelwyr Cadw cyn teithio.[[cite:frw-mw-denbigh,frw-cadw-denbigh]]",
        "-> town-denbigh.html | Dinbych, y dref",
        "## Y Cau yn 1538",
        "Caewyd y brodordai yn yr un blynyddoedd ag abatai a phriordai Cymru. Aeth Dinbych yn gyntaf, yn 1537, pan nad oedd ond pedwar "
        "brawd ar ôl. Ildiwyd y lleill yn 1538 i Richard Ingworth, esgob cynorthwyol Dover, a anfonwyd gan Harri VIII o "
        "amgylch brodordai Lloegr a Chymru.[[cite:frw-mw-denbigh,frw-mw-haverfordwest]] Ar 2 Medi arwyddodd prior Hwlffordd "
        "a’i saith brawd eu tŷ ymaith, a rhwbiwyd enw’r brawd olaf i arwyddo, fel pe bai wedi tynnu’i gydsyniad yn ôl ar y "
        "funud olaf. Ar 6 Medi daeth Ingworth i Gaerdydd, lle arwyddodd gwarden y Brodyr Llwydion, Thomas Gwyn, a’i wyth "
        "brawd y weithred yn eu neuadd, a gwnaeth saith Brawd Du yr ochr arall i’r dref yr un peth.[[cite:frw-mw-haverfordwest,frw-mw-cardiff-grey,frw-mw-cardiff-black]]",
        "Ddeuddydd yn ddiweddarach, ar 8 Medi, ildiodd Richard Batte, prior olaf Brodyr Awstin, y tŷ yng "
        "Nghasnewydd.[[cite:frw-mw-newport]] Yng Nghaerfyrddin roedd pedwar brawd ar ddeg, yn Aberhonddu ddeg, ac yn "
        "Llan-faes, eglwys Siwan gynt, dim ond pedwar. Ym Mangor roedd llawer o’r adeiladau eisoes yn adfail, ac roedd "
        "Edward Griffith o’r bonedd lleol am gael y lle yn dŷ tref. Caeodd Rhuddlan yr un flwyddyn.[[cite:frw-mw-carmarthen,frw-mw-brecon,frw-mw-llanfaes,frw-mw-bangor,frw-mw-rhuddlan]] "
        "Er hynny, gadawodd ewyllys o Hydref 1538 chwe swllt ac wyth geiniog i frodyr Bangor o hyd, rhodd olaf y bobl i’r "
        "brodyr a fu’n eu gwasanaethu am bron i dri chan mlynedd.[[cite:frw-mw-bangor]]",
        "## Yr Hyn Sydd i’w Weld Heddiw",
        "Yn Aberhonddu mae’r brodordy’n fyw o hyd fel ysgol. Sefydlodd Harri VIII ysgol yno yn 1541, ac mae Coleg Crist, "
        "Aberhonddu, yn dal i ddefnyddio côr eglwys y brodyr o’r drydedd ganrif ar ddeg yn gapel, gyda chwe hen sedd gôr "
        "y mae eu misericordiau cerfiedig yn dangos angel, sgerbwd, llewod a cheffyl.[[cite:frw-mw-brecon]] Yn Ninbych saif "
        "eglwys y brodordy heb do yng ngofal Cadw. Ym Mharc Bute yng Nghaerdydd mae cynllun eglwys a chlas y Brodyr Duon, "
        "a ddatgelwyd rhwng 1887 a 1897, wedi’i osod mewn muriau isel yn y glaswellt.[[cite:frw-mw-denbigh,frw-mw-cardiff-black]] "
        "Yn Rhuddlan saif fferm ar y brodordy, gyda hen gerrig yn ei muriau, a chludwyd beddfaen William Freney, archesgob "
        "Dominicaidd Edessa, i eglwys blwyf y Santes Fair.[[cite:frw-mw-rhuddlan]]",
        "Mewn mannau eraill mae’r brodordai’n gorwedd dan y trefi modern: gorsaf fysiau yng Nghasnewydd, Capital Tower yng "
        "Nghaerdydd, archfarchnad yng Nghaerfyrddin, lle cloddiwyd y tir yn ofalus yn yr 1980au a’r 1990au cyn codi arno, "
        "a Bridge Street yn Hwlffordd.[[cite:frw-mw-newport,frw-mw-cardiff-grey,frw-mw-carmarthen,frw-mw-haverfordwest]] "
        "Yn Llan-faes tynnwyd y brodordy i lawr yn fuan wedi’i gau, ar wahân i’w eglwys, a safodd fel ysgubor a stabl "
        "hyd ganol y bedwaredd ganrif ar bymtheg; cafwyd teils â dail derw a mes arnynt ar y safle.[[cite:frw-mw-llanfaes,lfs-luau-friary]] "
        "Mae arch Siwan ym Miwmares a beddrod y Tuduriaid ym Mhenmynydd yn cadw’i gof.[[cite:frw-mw-llanfaes,g19-cadw-penmynydd]]",
        "-> town-beaumaris.html | Biwmares, lle gorwedd arch Siwan",
        "-> place-penmynydd.html | Penmynydd, cartref beddrod y Tuduriaid o Lan-faes",
        "Ychydig oedd brodyr Cymru o ran nifer, deg tŷ ac ychydig ugeiniau o frodyr, ond safent yn agos at galon y genedl. "
        "Rhodd cariad tywysog oedd eu tŷ cyntaf, a godwyd dros fedd Siwan yn Llan-faes; gwasanaethodd eu Dominiciaid "
        "Lywelyn ap Gruffudd fel cenhadon a chynghorwyr; rhoddodd eu brawd Madog ap Gwallter ei charol Nadolig gyntaf i’r "
        "Gymraeg; collodd eu Brodyr Llwydion ym Môn eu tŷ am sefyll gydag Owain Glyndŵr, ac arbedodd Owain Frodyr Llwydion "
        "Caerdydd yn gyfnewid. Yn eu heglwysi gorweddai Arglwyddes Cymru a Thywysoges Cymru, hynafiaid y Tuduriaid a’r "
        "pencerdd Tudur Aled, ac yn y cerddi Cymraeg a’r beddau Cymreig a adawsant ar eu hôl, cofir brodyr y ffordd o "
        "hyd.[[cite:frw-lloyd,frw-dwb-madog,b3h-brad-friars,cf-wylie-1404,frw-dwb-tudur-aled]]",
        "-> place-llan-faes.html | Llan-faes",
        "-> person-siwan.html | Siwan",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, sefydlydd brodordy Llan-faes",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> story-black-friars-of-cardiff.html | Brodyr Duon Caerdydd",
        "-> place-carmarthen-priory.html | Priordy Caerfyrddin, tŷ’r canoniaid yn yr un dref",
        "-> person-edmund-tudor.html | Edmwnd Tudur",
        "-> person-iolo-goch.html | Iolo Goch",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> place-brecon-cathedral.html | Eglwys Gadeiriol Aberhonddu",
        "-> place-rhuddlan.html | Rhuddlan",
        "-> town-haverfordwest.html | Hwlffordd",
        "-> town-newport.html | Casnewydd",
        "-> town-bangor.html | Bangor",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
