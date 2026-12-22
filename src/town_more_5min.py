"""Five-minute reads for the town pages people find on Google (Ifan, 20 November 2026: "Make all the searched for
queries and these sites - 5 plus minutes reads"). Loaded by src/town_long.py, after the three-minute top-ups."""
CITES = {}
ADD = {}

COFLEIN = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
           "Comisiwn Brenhinol Henebion Cymru, Coflein")
LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
         "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
PC = ("People’s Collection Wales", "Casgliad y Werin Cymru")
RNLI = ("Royal National Lifeboat Institution", "Sefydliad Brenhinol y Badau Achub")
GGAT = ("Glamorgan-Gwent Archaeological Trust, Historic Landscape Characterisation: Gower",
        "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, Nodweddu’r Dirwedd Hanesyddol: Gŵyr")


def _c(key, short, t, by, en, cy, url):
    CITES[key] = dict(short=short, t=t, by=by, note=(en, cy), url=url, lang="en")


# ---------------------------------------------------------------- Port Eynon
_c("t5-nt-salthouse", ("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), "The Salt House, Port Eynon Point",
   ("National Trust, Historic Buildings, Sites and Monuments Record", "Yr Ymddiriedolaeth Genedlaethol, Cofnod Adeiladau, Safleoedd a Henebion Hanesyddol"),
   "A salt works of the 16th century; excavated by GGAT in 1986–8 and 1990–3, which found three stone-lined chambers with walls about a metre thick and flagged floors set into the beach; sea water was pumped to a pan house above and boiled; demolished and filled in about 1650.",
   "Gwaith halen o’r 16eg ganrif; fe’i cloddiwyd gan YAMG yn 1986–8 ac 1990–3, a gafodd hyd i dair siambr â leinin o gerrig, waliau tua metr o drwch a lloriau o lechfeini wedi’u gosod yn y traeth; pwmpiwyd dŵr y môr i dŷ padell uwchben a’i ferwi; fe’i dymchwelwyd a’i lenwi tua 1650.",
   None)   # the National Trust record MNA135108 and its printer page are gone (404, audit 21 Dec 2026): kept as a plain reference
_c("t5-her-salthouse", ("Archwilio: Port Eynon Salthouse", "Archwilio: Tŷ Halen Porth Einon"), "Port Eynon Salthouse (PRN 00192w)",
   ("Historic Environment Record, Archwilio (Heneb, formerly the Glamorgan-Gwent Archaeological Trust)", "Cofnod Amgylchedd Hanesyddol, Archwilio (Heneb, Ymddiriedolaeth Archaeolegol Morgannwg-Gwent gynt)"),
   "A scheduled monument: built in the mid 16th century for salt production; excavated by GGAT in 1986–8 and 1990–3 as the sea wore the site away; three stone-lined chambers on the beach with walls over a metre thick, the largest 20 by 3 metres; sea water entered at high tide, was pumped into large iron pans and heated, and the salt was dried in the main building; a ‘Saullt House’ at Port Eynon is named in 1598; salt-making ceased about the mid 17th century and some structures were then demolished.",
   "Heneb gofrestredig: fe’i codwyd yng nghanol yr 16eg ganrif i wneud halen; fe’i cloddiwyd gan YAMG yn 1986–8 ac 1990–3 wrth i’r môr dreulio’r safle; tair siambr â leinin o gerrig ar y traeth, eu waliau dros fetr o drwch, a’r fwyaf yn 20 wrth 3 metr; deuai dŵr y môr i mewn gyda’r llanw, fe’i pwmpid i badellau haearn mawr a’i dwymo, a sychid yr halen yn y prif adeilad; enwir ‘Saullt House’ ym Mhorth Einon yn 1598; daeth y gwaith halen i ben tua chanol yr 17eg ganrif a thynnwyd rhai adeiladau i lawr wedyn.",
   "https://archwilio.org.uk/her/chi3/report/page.php?watprn=GGAT00192w")
_c("t5-ggat-pebay", ("GGAT: Gower", "YAMG: Gŵyr"), "Port Eynon Bay Sands (historic landscape area 050)", GGAT,
   "Oyster dredging was a large industry in the nineteenth century, many oyster skiffs crowding the bay, its heyday being the 1830s to the 1850s.",
   "Roedd dragio wystrys yn ddiwydiant mawr yn y bedwaredd ganrif ar bymtheg, a llawer o sgiffiau wystrys yn llenwi’r bae, a’i oes aur rhwng y 1830au a’r 1850au.",
   "http://www.ggat.org.uk/cadw/historic_landscape/gower/english/Gower_050.htm")
_c("t5-ggat-themes", ("GGAT: Gower", "YAMG: Gŵyr"), "Gower: historical processes, themes and background", GGAT,
   "Limestone was quarried, burnt in kilns and shipped to the ports of Devon; the trade died off at the end of the nineteenth century as better fertilisers came in and the railways took over from shipping.",
   "Câi calchfaen ei gloddio, ei losgi mewn odynau a’i gludo i borthladdoedd Dyfnaint; daeth y fasnach i ben ar ddiwedd y bedwaredd ganrif ar bymtheg wrth i wrteithiau gwell ddod a’r rheilffyrdd gymryd lle’r llongau.",
   "https://ggat.org.uk/cadw/historic_landscape/gower/english/Gower_Features.htm")
_c("t5-lewis-porteynon", ("Lewis, 1849", "Lewis, 1849"), "Port-Eynon (Pentraeth – Prendergast)", LEWIS,
   "From fifteen to twenty vessels of thirty to sixty tons were engaged in the oyster and limestone trade, the oysters, when gathered in enough quantity, being shipped off to Bristol.",
   "Roedd rhwng pymtheg ac ugain o longau o ddeg ar hugain i drigain tunnell yn y fasnach wystrys a chalchfaen, a’r wystrys, pan gesglid digon ohonynt, yn cael eu cludo i Fryste.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp318-324")
_c("t5-rnli-porteynon", RNLI, "Horton and Port Eynon’s station history", RNLI,
   "Station established at Port Eynon in 1884, boathouse £330; on 1 January 1916 the lifeboat capsized twice going to the ss Dunvegan of Glasgow and three of the crew drowned; station closed in 1919; inshore station with a D class lifeboat set up in 1968 as Horton and Port Eynon, its first service at the opening ceremony on 15 August.",
   "Sefydlwyd yr orsaf ym Mhorth Einon yn 1884, y cwt bad am £330; ar 1 Ionawr 1916 trodd y bad achub drosodd ddwywaith wrth fynd at yr ss Dunvegan o Glasgow a boddodd tri o’r criw; caeodd yr orsaf yn 1919; sefydlwyd gorsaf glannau â bad dosbarth D yn 1968 dan yr enw Horton a Phorth Einon, a’i gwasanaeth cyntaf yn y seremoni agor ar 15 Awst.",
   "https://rnli.org/find-my-nearest/lifeboat-stations/horton-and-port-eynon-lifeboat-station/station-history-horton-and-port-eynon")
_c("t5-coflein-stcadoc", ("Coflein", "Coflein"), "St Cadoc’s Church, Port Eynon", COFLEIN,
   "The pulpit is in memory of three lifeboatmen drowned on 1 January 1916; by the churchyard gate a life-sized marble figure on a granite base, by the Swansea masons William Brown to designs by Charles Edward Schenk of Swansea; its unveiling was reported in August 1918.",
   "Mae’r pulpud er cof am dri dyn bad achub a foddodd ar 1 Ionawr 1916; wrth borth y fynwent mae ffigwr marmor maint llawn ar sylfaen gwenithfaen, gan seiri meini William Brown o Abertawe i gynllun Charles Edward Schenk o Abertawe; adroddwyd am ei ddadorchuddio ym mis Awst 1918.",
   "https://coflein.gov.uk/en/site/408816/")


# ---------------------------------------------------------------- Talley
_c("t5-vch-welbeck", ("Victoria County History", "Victoria County History"), "House of Premonstratensian canons: the abbey of Welbeck (Nottinghamshire, vol. 2)",
   ("Victoria County History, British History Online", "Victoria County History, British History Online"),
   "Talley, founded by the Lord Rhys with canons from St John’s, Amiens, was later made subject to Halesowen because of the distance from its mother house, and afterwards placed in the care of Welbeck.",
   "Gwnaed Talyllychau, a sefydlwyd gan yr Arglwydd Rhys gyda chanoniaid o Sant Ioan, Amiens, yn ddiweddarach yn ddarostyngedig i Halesowen am fod ei mam-dŷ mor bell, ac wedi hynny fe’i rhoddwyd yng ngofal Welbeck.",
   "https://www.british-history.ac.uk/vch/notts/vol2/pp129-138")
_c("t5-cadw-talley", ("Cadw", "Cadw"), "Talley Abbey", ("Cadw, places to visit", "Cadw, lleoedd i ymweld â nhw"),
   "A long and costly dispute with Whitland Abbey meant the first plans for the church at Talley had to be scaled down; the ruins are cared for by Cadw and open to visitors.",
   "Golygodd anghydfod hir a chostus ag Abaty Hendy-gwyn fod rhaid lleihau’r cynlluniau cyntaf ar gyfer yr eglwys yn Nhalyllychau; mae’r adfeilion yng ngofal Cadw ac ar agor i ymwelwyr.",
   "https://cadw.gov.wales/visit/places-to-visit/talley-abbey")
_c("t5-coflein-talley", ("Coflein", "Coflein"), "Talley Abbey (Abbey of the Blessed Virgin and St John the Baptist)", COFLEIN,
   "Premonstratensian house founded 1184–9 and dissolved in 1536; endowed with much of the wealth of the old monastery of Llandeilo Fawr; the choir and presbytery served as the parish church until the present St Michael’s was built in 1772–3.",
   "Tŷ Premonstratensaidd a sefydlwyd 1184–9 ac a ddiddymwyd yn 1536; cafodd lawer o gyfoeth hen fynachlog Llandeilo Fawr; bu’r côr a’r presbyteri’n eglwys y plwyf nes codi eglwys bresennol San Mihangel yn 1772–3.",
   "https://coflein.gov.uk/en/site/92750/")
_c("t5-dat-llansadwrn", ("Heneb", "Heneb"), "St Sadwrn, Llansadwrn, Carmarthenshire (PRN 1903)",
   ("Heneb (formerly Dyfed Archaeological Trust), Historic Churches record", "Heneb (Ymddiriedolaeth Archaeolegol Dyfed gynt), cofnod yr Eglwysi Hanesyddol"),
   "St Sadwrn, Llansadwrn, was a chapelry of the medieval Deanery of Stradtowy; with the neighbouring chapelry of Llanwrda it was conferred upon the Premonstratensian Abbey at Talley by Rhys ap Gruffydd (the Lord Rhys) in 1176; at the dissolution the possessions of the abbey, including Llansadwrn and Llanwrda, fell to the crown.",
   "Capelyddiaeth yn Neoniaeth ganoloesol Ystrad Tywi oedd Sant Sadwrn, Llansadwrn; gyda chapelyddiaeth gyfagos Llanwrda fe’i rhoddwyd i Abaty Premonstratensaidd Talyllychau gan Rys ap Gruffudd (yr Arglwydd Rhys) yn 1176; adeg y diddymu aeth eiddo’r abaty, gan gynnwys Llansadwrn a Llanwrda, i’r goron.",
   "https://heneb.org.uk/church/st-sadwrn-llansadwrn-carmarthenshire-prn-1903/")
_c("t5-heneb-llandeilo", ("Heneb", "Heneb"), "St Teilo, Llandeilo Fawr, Carmarthenshire (PRN 888)",
   ("Heneb (formerly Dyfed Archaeological Trust), Historic Churches record", "Heneb (Ymddiriedolaeth Archaeolegol Dyfed gynt), cofnod yr Eglwysi Hanesyddol"),
   "St Teilo, Llandeilo Fawr, was appropriated to the Premonstratensian Abbey at Talley by Rhys Grug, approved by Bishop Gervase of St Davids, previously Abbot of Talley, in about 1215; the grant was disputed, and in 1239 the abbot and convent were ordered to pay 10 marks a year for Llandeilo Fawr and Llanegwad churches.",
   "Cyfeddiannwyd Sant Teilo, Llandeilo Fawr, i Abaty Premonstratensaidd Talyllychau gan Rys Gryg, gyda chymeradwyaeth yr Esgob Gervase o Dyddewi, cyn-abad Talyllychau, tua 1215; bu dadlau am y rhodd, ac yn 1239 gorchmynnwyd yr abad a’r confent i dalu 10 marc y flwyddyn am eglwysi Llandeilo Fawr a Llanegwad.",
   "https://heneb.org.uk/church/st-teilo-llandeilo-fawr-carmarthenshire-prn-888/")
_c("t5-coflein-talleychurch", ("Coflein", "Coflein"), "St Michael’s Church, Talley", COFLEIN,
   "Rebuilt in 1772 within the northern part of the abbey precinct with stone recovered from the demolished abbey church; box pews of 1773.",
   "Fe’i hailgodwyd yn 1772 yn rhan ogleddol clos yr abaty â cherrig o eglwys yr abaty a ddymchwelwyd; seddau bocs o 1773.",
   "https://coflein.gov.uk/en/site/101870/")
_c("t5-lewis-talley", ("Lewis, 1849", "Lewis, 1849"), "Talley (Tach – Lleuan)", LEWIS,
   "The church was rebuilt in 1773 at the expense of the inhabitants, principally from the ruins of the ancient abbey of Talley.",
   "Ailgodwyd yr eglwys yn 1773 ar draul y trigolion, yn bennaf o adfeilion hen abaty Talyllychau.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp384-396")
_c("t5-cadw-map-talley", ("Cadw", "Cadw"), "Wales history map: Talley Abbey", ("Cadw", "Cadw"),
   "The site is said to be the final resting place of the poet Dafydd ap Gwilym, who lies beneath the yew tree in the churchyard.",
   "Dywedir mai yma y gorwedd y bardd Dafydd ap Gwilym, dan yr ywen ym mynwent yr eglwys.",
   "https://cadw.gov.wales/visit/best-history/wales-history-map")

# ---------------------------------------------------------------- Milford Haven
_c("t5-dwb-greville", ("DWB", "Y Bywgraffiadur"), "Greville, Charles Francis (1749–1809), founder of Milford Haven town", DWB,
   "Agent and heir of his uncle Sir William Hamilton, who had a private Act in 1790 to develop his property in the manors of Hubberston and Pill; Hamilton invited several families of American Quakers to settle at Milford.",
   "Asiant ac etifedd ei ewythr Syr William Hamilton, a gafodd Ddeddf breifat yn 1790 i ddatblygu ei eiddo ym maenorau Hubberston a Pill; gwahoddodd Hamilton sawl teulu o Grynwyr Americanaidd i ymgartrefu yn Aberdaugleddau.",
   "https://biography.wales/article/s-GREV-FRA-1749.html")
_c("t5-coflein-priorylodge", ("Coflein", "Coflein"), "Priory Lodge, Milford Haven", COFLEIN,
   "Built about 1800 for Samuel Starbuck senior, one of the leaders of the Nantucket Quaker whalers; the Starbucks came first and the Rotch family after them, to establish the South Sea whale fishery here.",
   "Codwyd tua 1800 i Samuel Starbuck yr hynaf, un o arweinwyr morfilwyr Crynwyr Nantucket; daeth y Starbuckiaid yn gyntaf a theulu Rotch ar eu hôl, i sefydlu pysgodfa forfilod Môr y De yma.",
   "https://coflein.gov.uk/en/site/30097/")
_c("t5-coflein-meeting", ("Coflein", "Coflein"), "Religious Society of Friends (Quakers), Priory Road, Milford Haven", COFLEIN,
   "The Friends’ Meeting House was built in 1811 to the design of Griffith Watkins of Haverfordwest.",
   "Codwyd Tŷ Cwrdd y Cyfeillion yn 1811 i gynllun Griffith Watkins o Hwlffordd.",
   "https://coflein.gov.uk/en/site/11135/")
_c("t5-coflein-dockyard", ("Coflein", "Coflein"), "Milford Haven Dockyard", COFLEIN,
   "In 1802 Lord Nelson proclaimed Milford Haven one of the finest harbours he had ever seen; in 1810 the Quaker whalers went back to America, and in 1814 the Navy Board moved the dockyard to Pembroke Dock.",
   "Yn 1802 cyhoeddodd yr Arglwydd Nelson fod Aberdaugleddau yn un o’r harbwrs gorau a welodd erioed; yn 1810 aeth morfilwyr y Crynwyr yn ôl i America, ac yn 1814 symudodd Bwrdd y Llynges yr iard longau i Ddoc Penfro.",
   "https://coflein.gov.uk/en/site/34609/")
_c("t5-cymbeline", ("Shakespeare, Cymbeline", "Shakespeare, Cymbeline"), "Cymbeline, Act 3, scene 2 and Act 4, scene 2",
   ("William Shakespeare, The Complete Works, MIT Shakespeare text", "William Shakespeare, The Complete Works, testun Shakespeare MIT"),
   "Imogen: ‘O, for a horse with wings! … how far it is to this same blessed Milford’; later the Roman legions from Gaul come to land at Milford-Haven.",
   "Imogen: ‘O, for a horse with wings! … how far it is to this same blessed Milford’; yn ddiweddarach daw llengoedd Rhufain o Âl i lanio yn Aberdaugleddau.",
   "https://shakespeare.mit.edu/cymbeline/full.html")


# ---------------------------------------------------------------- Bridgend
_c("t5-bcbc-conservation", ("Bridgend County Borough Council", "Cyngor Bwrdeistref Sirol Pen-y-bont ar Ogwr"), "Conservation Area Management Plan for Bridgend Town Centre (July 2011)",
   ("Bridgend County Borough Council", "Cyngor Bwrdeistref Sirol Pen-y-bont ar Ogwr"),
   "Bridgend grew in the fifteenth century at an early ford over the Ogmore, between the ancient hamlets of Newcastle and Oldcastle; Oldcastle takes in Nolton, the ‘old village’; the Old Bridge is the only Grade II* listed building in the conservation area and a scheduled ancient monument.",
   "Tyfodd Pen-y-bont yn y bymthegfed ganrif wrth hen ryd dros Ogwr, rhwng hen bentrefannau’r Castell Newydd a’r Hen Gastell; mae’r Hen Gastell yn cynnwys Nolton, yr ‘hen bentref’; yr Hen Bont yw’r unig adeilad rhestredig Gradd II* yn yr ardal gadwraeth, ac mae’n heneb gofrestredig.",
   "https://democratic.bridgend.gov.uk/Data/Cabinet/201109201430/Agenda/$093777.doc.pdf")
_c("t5-coflein-islandfarm", ("Coflein", "Coflein"), "Island Farm Prisoner of War Camp (Camp 198), Bridgend", COFLEIN,
   "Built in 1938 for the women of the nearby Royal Ordnance Factory, who preferred to go home each evening, so it stood empty; later made Camp 198; from November 1944 most of its prisoners were German officers; on the night of 10–11 March 1945 sixty-six men escaped through a tunnel from Hut 9, and all were recaptured.",
   "Fe’i codwyd yn 1938 i fenywod y Ffatri Arfau Brenhinol gerllaw, a ddewisai fynd adref bob nos, felly safai’n wag; yn ddiweddarach fe’i gwnaed yn Wersyll 198; o fis Tachwedd 1944 swyddogion o’r Almaen oedd y rhan fwyaf o’i garcharorion; ar noson 10–11 Mawrth 1945 dihangodd chwe dyn a thrigain drwy dwnnel o Gwt 9, a daliwyd pob un eto.",
   "https://coflein.gov.uk/en/site/31802/")
_c("t5-pc-islandfarm", PC, "The German Great Escape", PC,
   "The escape of March 1945 from Hut 9, the largest mass escape by German prisoners of war in Britain; after the war the camp became Special Camp 11 and held senior German officers, among them three field marshals, until it closed in 1948.",
   "Dianc Mawrth 1945 o Gwt 9, y dianc torfol mwyaf gan garcharorion rhyfel o’r Almaen ym Mhrydain; wedi’r rhyfel daeth y gwersyll yn Wersyll Arbennig 11 a chadw uwch swyddogion o’r Almaen, yn eu plith dri maeslywydd, nes iddo gau yn 1948.",
   "https://www.peoplescollection.wales/learn/island-farm-prisoner-war-camp")
_c("t5-pc-camp11", PC, "Island Farm Special Camp 11, Bridgend, 1974", PC,
   "A picture of the camp under its later name, Special Camp 11.",
   "Llun o’r gwersyll dan ei enw diweddarach, Gwersyll Arbennig 11.",
   "https://www.peoplescollection.wales/items/25003")


# ---------------------------------------------------------------- Aberdare
_c("t5-rct-hirwaun", ("Rhondda Cynon Taf heritage trail", "Llwybr treftadaeth Rhondda Cynon Taf"), "Hirwaun",
   ("Rhondda Cynon Taf County Borough Council, Cynon Valley heritage trail", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf, llwybr treftadaeth Cwm Cynon"),
   "The ironworks were founded in 1757 by John Mayberry and bought in 1819 by William Crawshay of Cyfarthfa; in the rising of 1831 the red flag was raised at Hirwaun, apparently the first time this banner was raised in Britain; Nebo, Bethel and Soar chapels opened in the 1820s.",
   "Sefydlwyd y gwaith haearn yn 1757 gan John Mayberry a’i brynu yn 1819 gan William Crawshay o Gyfarthfa; yng ngwrthryfel 1831 codwyd y faner goch yn Hirwaun, y tro cyntaf, mae’n debyg, i’r faner hon gael ei chodi ym Mhrydain; agorodd capeli Nebo, Bethel a Soar yn y 1820au.",
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/hirwaun.html")
_c("t5-coflein-hirwaun", ("Coflein", "Coflein"), "Hirwaun", COFLEIN,
   "The ironworks passed through a succession of owners before William Crawshay bought them in 1819, and they stayed in his family until they closed in 1859; on Hirwaun Common workers first united under the red flag in 1831.",
   "Bu’r gwaith haearn yn nwylo sawl perchennog cyn i William Crawshay ei brynu yn 1819, ac arhosodd yn ei deulu nes iddo gau yn 1859; ar Gomin Hirwaun yr unodd gweithwyr gyntaf dan y faner goch yn 1831.",
   "https://coflein.gov.uk/en/site/33130/")
_c("t5-pc-frankcrawshay", PC, "The industrialist Francis Crawshay, c. 1870", PC,
   "Francis Crawshay ran the Hirwaun works in the 1830s and 1840s; the workers called him ‘Mr Frank’, and he learned Welsh to speak with them; he built a round tower in 1848.",
   "Francis Crawshay oedd yn rhedeg gwaith Hirwaun yn y 1830au a’r 1840au; ‘Mr Frank’ oedd y gweithwyr yn ei alw, a dysgodd Gymraeg i siarad â hwy; cododd dŵr crwn yn 1848.",
   "https://www.peoplescollection.wales/items/7010")
_c("t5-dwb-dicpenderyn", ("DWB", "Y Bywgraffiadur"), "Lewis, Richard (‘Dic Penderyn’; 1807/8–1831), miner and revolutionary martyr", DWB,
   "Dic Penderyn, of the Aberdare district, was hanged at Cardiff in 1831 after the Merthyr rising for a wounding he did not do; he is remembered as the first martyr of the Welsh working class.",
   "Crogwyd Dic Penderyn, o ardal Aberdâr, yng Nghaerdydd yn 1831 wedi gwrthryfel Merthyr am glwyfo na wnaeth mohono; fe’i cofir fel merthyr cyntaf dosbarth gweithiol Cymru.",
   "https://biography.wales/article/s-LEWI-RIC-1807.html")
_c("t5-rct-aberdare-ca", ("Rhondda Cynon Taf Council", "Cyngor Rhondda Cynon Taf"), "Aberdare Conservation Area Appraisal and Management Plan",
   ("Rhondda Cynon Taf County Borough Council", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf"),
   "By early 1875 all five ironworks of the valley had closed; Calfaria Chapel on Monk Street is a listed building.",
   "Erbyn dechrau 1875 roedd pob un o bum gwaith haearn y cwm wedi cau; mae Capel Calfaria ar Stryd Fynach yn adeilad rhestredig.",
   "https://www.rctcbc.gov.uk/EN/Resident/PlanningandBuildingControl/Conservation/relateddocsconservationappraisals/AberdareConservationAreaAppraisalandManagementPlan.pdf")


# ---------------------------------------------------------------- Overton-on-Dee
_c("t5-cadw-overton-yews", ("Cadw, Register of Parks and Gardens", "Cadw, Cofrestr Parciau a Gerddi"), "Overton, St Mary’s Churchyard (PGW (C) 8)",
   ("Cadw/ICOMOS Register of Parks and Gardens of Special Historic Interest in Wales, via Coflein", "Cofrestr Cadw/ICOMOS o Barciau a Gerddi o Ddiddordeb Hanesyddol Arbennig yng Nghymru, drwy Coflein"),
   "There are 21 yews planted around the edge of the churchyard, very ancient yews described as one of the Seven Wonders of Wales; the oldest, probably by the north entrance and heavily propped, could date from the twelfth century when the first church was built.",
   "Mae 21 o ywennod wedi’u plannu o amgylch ymyl y fynwent, ywennod hynafol iawn a ddisgrifir fel un o Saith Rhyfeddod Cymru; gallai’r hynaf, wrth y fynedfa ogleddol mae’n debyg ac wedi’i phropio’n drwm, ddyddio o’r ddeuddegfed ganrif pan godwyd yr eglwys gyntaf.",
   "https://coflein.gov.uk/media/17/161/cpg098.pdf")
_c("t5-visitwales-wonders", ("Visit Wales", "Croeso Cymru"), "Churches, chapels and places of faith in North Wales", ("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
   "The Seven Wonders of Wales is a celebratory rhyme by an anonymous English writer, well known in the eighteenth century.",
   "Rhigwm i ddathlu yw Saith Rhyfeddod Cymru, gan awdur dienw o Sais, a oedd yn adnabyddus yn y ddeunawfed ganrif.",
   "https://www.visitwales.com/inspire-me/holidays/faith-tourism/churches-chapels-and-places-faith-north-wales")
_c("t5-wrexham-overton-ca", ("Wrexham County Borough Council", "Cyngor Bwrdeistref Sirol Wrecsam"), "Overton Conservation Area Assessment and Management Plan (December 2010)",
   ("Wrexham County Borough Council", "Cyngor Bwrdeistref Sirol Wrecsam"),
   "First made a conservation area in 1971; the village stands about seven miles south-east of Wrexham on a steep wooded bank high above the Dee; early burgage plots lay on Wrexham Road and Salop Road; the Memorial Home on Wrexham Road was built in 1905 in memory of Edmund Peel of Bryn-y-pys; the Georgian estate gateway is listed Grade II; listed houses on High Street date from about 1800.",
   "Fe’i gwnaed yn ardal gadwraeth gyntaf yn 1971; saif y pentref tua saith milltir i’r de-ddwyrain o Wrecsam ar lan goediog serth uwchben afon Dyfrdwy; roedd y lleiniau bwrdais cynnar ar Ffordd Wrecsam a Ffordd yr Amwythig; codwyd y Cartref Coffa ar Ffordd Wrecsam yn 1905 er cof am Edmund Peel o Fryn-y-pys; mae porth Sioraidd yr ystad wedi’i restru’n Radd II; mae tai rhestredig y Stryd Fawr o tua 1800.",
   "https://www.wrexham.gov.uk/sites/default/files/2023-04/overton-cons-area-assessment.pdf")
_c("t5-coflein-brynypys", ("Coflein", "Coflein"), "Bryn y Pys Hall, Overton", COFLEIN,
   "A country mansion built about 1739, remodelled many times and demolished in 1956; the estate was greatly developed from about 1850, when it was bought by Edmund Peel.",
   "Plasty a godwyd tua 1739, a ailfodelwyd sawl gwaith ac a ddymchwelwyd yn 1956; datblygwyd yr ystad yn fawr o tua 1850, pan brynwyd hi gan Edmund Peel.",
   "https://coflein.gov.uk/en/site/35721/")

# ---------------------------------------------------------------- Y Felinheli
_c("t5-coflein-moelydon-ferry", ("Coflein", "Coflein"), "Moel-y-Don Ferry Crossing, Menai Straits", COFLEIN,
   "The straits narrow here and the point was a crossing through the Middle Ages; the ferry between Moel-y-don and Y Felinheli began in the sixteenth century when the Llanidan ferry moved here; in the eighteenth century its boat carried fifteen men and ten horses; it ran until October 1935.",
   "Mae’r culfor yn culhau yma a bu’r trwyn yn groesfan drwy’r Oesoedd Canol; dechreuodd y fferi rhwng Moel-y-don a’r Felinheli yn yr unfed ganrif ar bymtheg pan symudodd fferi Llanidan yma; yn y ddeunawfed ganrif cludai ei chwch bymtheg dyn a deg ceffyl; bu’n rhedeg hyd fis Hydref 1935.",
   "https://coflein.gov.uk/en/site/240470/")
_c("t5-coflein-moelydon-battle", ("Coflein", "Coflein"), "Moel-y-Don, site of battle, Menai Straits near Llanedwen", COFLEIN,
   "The ‘Battle of Moel y Don’, 1282: Edward’s forces under Luke de Tany crossed a bridge of boats from Anglesey and were stranded on the mainland shore when the tide turned; some drowned trying to escape and others were killed by the Welsh; the greatest reversal the English suffered in the war of 1282; later study suggests the bridge may have stood further north.",
   "‘Brwydr Moel-y-don’, 1282: croesodd lluoedd Edward dan Luke de Tany bont o gychod o Fôn a chael eu dal ar lan y tir mawr pan drodd y llanw; boddodd rhai wrth geisio dianc a lladdwyd eraill gan y Cymry; y gwrthdro mwyaf a gafodd y Saeson yn rhyfel 1282; mae astudiaeth ddiweddarach yn awgrymu y gallai’r bont fod ymhellach i’r gogledd.",
   "https://coflein.gov.uk/en/site/404319/")
_c("t5-coflein-padarn", ("Coflein", "Coflein"), "Carriage Shed, Padarn Railway", COFLEIN,
   "The Padarn Railway, built to a gauge of 4 ft (1.22 metres), opened in 1843 to carry slate from the Dinorwic quarries to Port Dinorwic.",
   "Agorodd Rheilffordd Padarn, ar led o 4 troedfedd (1.22 metr), yn 1843 i gludo llechi o chwareli Dinorwig i’r Felinheli.",
   "https://coflein.gov.uk/en/site/409788/")
_c("t5-coflein-penscoins", ("Coflein", "Coflein"), "Site of Penscoins Incline Winding House, Padarn Railway", COFLEIN,
   "At Penscoins the loaded slate wagons were lowered by gravity down the incline to the wharves at Port Dinorwic.",
   "Yn Penscoins gollyngid y wagenni llechi llawn i lawr yr inclein gan rym disgyrchiant i’r ceiau yn y Felinheli.",
   "https://www.coflein.gov.uk/en/site/409700/")
_c("t5-mw-padarn", ("Museum Wales", "Amgueddfa Cymru"), "Padarn railway, photograph", ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   "The Padarn Railway closed on 3 November 1961.",
   "Caeodd Rheilffordd Padarn ar 3 Tachwedd 1961.",
   "https://museum.wales/collections/online/object/75193b1b-328c-3171-a982-1a8f2707894c/Padarn-railway-photograph/")


# ---------------------------------------------------------------- second helpings, to pass five minutes
_c("t5-coflein-culver", ("Coflein", "Coflein"), "Culver Hole dovecote, Port Eynon (NPRN 37514)", COFLEIN,
   "The high narrow mouth of a cave in a tide-flooded cleft is closed by a massive wall of mortared limestone rubble about 19 m high; a doorway about 4 m above the beach leads to the lowest of four inner platforms, and the inner face at every stage is honeycombed with tiers of square nesting boxes; certainly used as a pigeon-house, medieval in date.",
   "Caeir ceg uchel gul ogof mewn hollt y mae’r llanw’n ei llenwi gan wal enfawr o rwbel calchfaen wedi’i forteru, tua 19 m o uchder; mae drws tua 4 m uwchben y traeth yn arwain i’r isaf o bedwar llwyfan mewnol, ac mae wyneb mewnol y wal ar bob lefel yn llawn rhesi o flychau nythu sgwâr; fe’i defnyddiwyd yn sicr yn golomendy, ac mae’n ganoloesol.",
   "https://coflein.gov.uk/en/site/37514/")

_c("t5-coflein-stkatherine", ("Coflein", "Coflein"), "St Katherine’s Church, Milford Haven", COFLEIN,
   "Built 1803–8 as the centrepiece of Greville’s new town, perhaps to the design of Jean-Louis Barrallier or his son; in the porch an Egyptian urn of porphyry, meant by Greville as its font, and a piece of the mainmast of L’Orient, the French flagship at the Battle of the Nile; nave extended in 1906–7.",
   "Codwyd 1803–8 yn ganolbwynt tref newydd Greville, efallai i gynllun Jean-Louis Barrallier neu ei fab; yn y porth mae wrn Eifftaidd o borffyri, a fwriadodd Greville yn fedyddfaen, a darn o brif hwylbren L’Orient, llong flaen Ffrainc ym Mrwydr y Nîl; estynnwyd corff yr eglwys yn 1906–7.",
   "https://coflein.gov.uk/en/site/403989/")

_c("t5-coflein-coity", ("Coflein", "Coflein"), "Coity Castle (NPRN 94504)", COFLEIN,
   "Founded in the early twelfth century and granted to the Turberville family; its timber defences were largely replaced in stone by the end of that century; after damage in the Welsh rising of 1404–1405 a new west gate and gatehouse were built.",
   "Fe’i sefydlwyd yn gynnar yn y ddeuddegfed ganrif a’i roi i deulu Turberville; disodlwyd ei amddiffynfeydd pren gan rai cerrig erbyn diwedd y ganrif honno; wedi difrod yng ngwrthryfel Cymreig 1404–1405 codwyd porth gorllewinol a phorthdy newydd.",
   "https://coflein.gov.uk/en/sites/94504")
_c("t5-cadw-coity", ("Cadw", "Cadw"), "Another new era for Coity Castle as conservation starts this spring", ("Cadw news", "Newyddion Cadw"),
   "Coity Castle is in the care of Cadw, and a three-year programme of conservation using traditional methods began in 2020.",
   "Mae Castell Coety yng ngofal Cadw, a dechreuodd rhaglen gadwraeth dair blynedd gan ddefnyddio dulliau traddodiadol yn 2020.",
   "https://cadw.gov.wales/about-us/news/another-new-era-coity-castle-conservation-starts-spring")
_c("t5-coflein-rof", ("Coflein", "Coflein"), "Bridgend Royal Ordnance Factory, Waterton (NPRN 91719)", COFLEIN,
   "An overspill branch of Woolwich Arsenal, opened in 1938; some 40,000 people worked in the two factories at Bridgend.",
   "Cangen ychwanegol o Arsenal Woolwich, a agorodd yn 1938; bu tua 40,000 o bobl yn gweithio yn y ddwy ffatri ym Mhen-y-bont.",
   "https://coflein.gov.uk/en/site/91719/")
_c("t5-mw-homefront", ("Museum Wales", "Amgueddfa Cymru"), "Homefront: Wales in World War Two", ("Amgueddfa Cymru – Museum Wales, learning resource", "Amgueddfa Cymru, adnodd dysgu"),
   "The Royal Ordnance Factories at Hirwaun, Glascoed and Bridgend employed over 60,000 people between them, most of them women.",
   "Roedd Ffatrïoedd Arfau Brenhinol Hirwaun, Glascoed a Phen-y-bont yn cyflogi dros 60,000 o bobl rhyngddynt, y rhan fwyaf ohonynt yn fenywod.",
   "https://museum.wales/media/60025/Homefront-Wales-in-World-War-Two-1-compressed_compressed_compressed.pdf")

_c("t5-nlw-tarian", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "Some prominent south Wales weeklies", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
   "Josiah Thomas Jones came to Aberdare from Carmarthen in 1854 and founded, edited and printed Y Gweithiwr there in 1858; Tarian y Gweithiwr, a Liberal-Labour weekly for the miners and tinplate workers of south Wales, was published at Aberdare from 1875, probably the most important of all these papers, and ran, as Y Darian from 1914, until 1934.",
   "Daeth Josiah Thomas Jones i Aberdâr o Gaerfyrddin yn 1854 a sefydlu, golygu ac argraffu Y Gweithiwr yno yn 1858; cyhoeddwyd Tarian y Gweithiwr, wythnosolyn Rhyddfrydol-Llafur i lowyr a gweithwyr tunplat y de, yn Aberdâr o 1875, y pwysicaf o’r papurau hyn mae’n debyg, a bu’n rhedeg, fel Y Darian o 1914, hyd 1934.",
   "https://www.library.wales/catalogues-searching/about-our-collections/printed-materials/newspapers/some-prominent-south-wales-weeklies")

_c("t5-cpat-overton-church", ("CPAT, Wrexham Churches Survey", "CPAT, Arolwg Eglwysi Wrecsam"), "Overton, St Mary’s Church",
   ("Clwyd-Powys Archaeological Trust, Historic Churches", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Eglwysi Hanesyddol"),
   "The earliest record of the church is from 1402, when Overton was a chapelry of Bangor Is-y-coed; it is thought to have been founded when the planned town grew in the late thirteenth century.",
   "Daw’r cofnod cynharaf o’r eglwys o 1402, pan oedd Owrtyn yn gapelyddiaeth i Fangor Is-y-coed; credir iddi gael ei sefydlu pan dyfodd y dref gynlluniedig yn niwedd y drydedd ganrif ar ddeg.",
   "https://cpat.org.uk/Archive/churches/wrexham/100152.htm")
_c("t5-coflein-overton-church", ("Coflein", "Coflein"), "St Mary’s Church, Overton", COFLEIN,
   "A first stone church at the end of the twelfth century, a larger church at the end of the fourteenth, the chancel of 1710, and the north aisle widened in 1819; the churchwardens’ accounts of 1814 pay for the Royal Arms.",
   "Eglwys garreg gyntaf ar ddiwedd y ddeuddegfed ganrif, eglwys fwy ar ddiwedd y bedwaredd ganrif ar ddeg, cangell 1710, a’r eil ogleddol wedi’i lledu yn 1819; mae cyfrifon wardeiniaid 1814 yn talu am Arfau’r Brenin.",
   "https://coflein.gov.uk/en/site/310517/")

_c("t5-coflein-vaynol", ("Coflein", "Coflein"), "Vaynol Hall, Vaynol Park", COFLEIN,
   "The estate passed to the Crown when the Williams line ended in 1696, was granted before 1723 to John Smith MP, Chancellor of the Exchequer and Speaker of the House of Commons, and in 1764 was let to Thomas Assheton of Cheshire, who took the name Smith; it grew enormously on the wealth of the Dinorwic slate quarries; much was sold by Sir Michael Duff in 1967 and the rest after his death in 1980.",
   "Aeth yr ystad i’r Goron pan ddaeth llinach Williams i ben yn 1696, fe’i rhoddwyd cyn 1723 i John Smith AS, Canghellor y Trysorlys a Llefarydd Tŷ’r Cyffredin, ac yn 1764 fe’i gosodwyd i Thomas Assheton o Swydd Gaer, a gymerodd yr enw Smith; tyfodd yn aruthrol ar gyfoeth chwareli llechi Dinorwig; gwerthwyd llawer gan Syr Michael Duff yn 1967 a’r gweddill wedi ei farw yn 1980.",
   "https://coflein.gov.uk/en/site/96228/")

# ---------------------------------------------------------------- last top-ups
_c("t5-cpat-maelor-transport", ("CPAT, Maelor Saesneg", "CPAT, Maelor Saesneg"), "Maelor Saesneg: transport and communication",
   ("Clwyd-Powys Archaeological Trust, Historic Landscapes", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Tirweddau Hanesyddol"),
   "Overton Bridge is a two-arched road bridge of red sandstone over the Dee, built in 1813, replacing an earlier ferry; a ferry also joined Erbistock to the eastern bank near a ford by the church, in use into the early twentieth century.",
   "Pont ffordd ddau fwa o dywodfaen coch dros afon Dyfrdwy yw Pont Owrtyn, a godwyd yn 1813 yn lle fferi gynharach; roedd fferi hefyd yn cysylltu Erbistog â’r lan ddwyreiniol ger rhyd wrth yr eglwys, a fu’n cael ei defnyddio hyd ddechrau’r ugeinfed ganrif.",
   "https://cpat.org.uk/projects/longer/histland/maelor/mstransp.htm")

_c("t5-dwb-llywelyn2", ("DWB", "Y Bywgraffiadur"), "Llywelyn ap Gruffudd (‘Llywelyn the Last’), Prince of Wales (died 1282)", DWB,
   "While campaigning in the Builth region Llywelyn was killed on 11 December 1282.",
   "Wrth ymgyrchu yn ardal Llanfair-ym-Muallt lladdwyd Llywelyn ar 11 Rhagfyr 1282.",
   "https://biography.wales/article/s-LLYW-APG-1200.html")
_c("t5-pc-felinheli-drydock", PC, "Dry dock, Port Dinorwic (Felinheli)", PC,
   "The dry dock at Port Dinorwic, where ships were repaired; before the railway the slates came to the quayside by horse and horse-drawn tram.",
   "Y doc sych yn y Felinheli, lle trwsid llongau; cyn y rheilffordd deuai’r llechi i’r cei gyda cheffyl a thram ceffyl.",
   "https://www.peoplescollection.wales/items/29125")

