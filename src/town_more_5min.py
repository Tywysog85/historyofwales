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
   "https://heritagerecords.nationaltrust.org.uk/HBSMR/MonRecord.aspx?uid=MNA135108")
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

ADD["town-port-eynon"] = dict(en=[
    "## The salt works on the point",
    "The Salt House on Port Eynon Point was a salt works of the sixteenth century. When the sea began to wear the site away, the Glamorgan-Gwent Archaeological Trust dug it in 1986–8 and again in 1990–3. They found three stone-lined chambers, with walls about a metre thick and floors of flagstones, set into the beach at the foot of a low cliff. Sea water was taken into the chambers and pumped up to a pan house above, where it was boiled until only the salt was left. The works seem to have been pulled down, and the chambers filled in, about 1650.[[cite:t5-nt-salthouse]]",
    "## Oysters and limestone",
    "In the nineteenth century the bay was full of oyster skiffs. The heyday of the dredging was the 1830s to the 1850s, when boat after boat crowded into Port-Eynon Bay.[[cite:t5-ggat-pebay]] Samuel Lewis counted fifteen to twenty vessels, of thirty to sixty tons, working in the oyster and limestone trade, and when the men had gathered enough oysters they were shipped off to Bristol.[[cite:t5-lewis-porteynon]]",
    "Limestone was the other great trade. The cliffs were quarried, and the stone was burnt in kilns, or shipped across the Bristol Channel to the ports of Devon to sweeten the fields there. The trade faded at the end of the century, as better fertilisers came in and the railways took the work of the ships.[[cite:t5-ggat-themes]]",
    "## The lifeboat Janet",
    "A lifeboat station opened at Port Eynon in 1884, and its boathouse cost £330. On 1 January 1916 the lifeboat Janet went out in a great storm to the steamer Dunvegan of Glasgow, which had run aground. The crew could not get near her, and they anchored to wait for the sea to ease, but the lifeboat capsized twice and threw every man into the water. Three were lost: the coxswain, Billy Gibbs, the second coxswain, William Eynon, and George Harry.[[cite:t5-rnli-porteynon]]",
    "The village has never forgotten them. The pulpit of the church was given in their memory, and beside the churchyard gate stands a life-size lifeboatman of marble on a granite base, made by the Swansea masons William Brown to the design of the Swansea artist Charles Edward Schenk, and unveiled in the summer of 1918.[[cite:t5-coflein-stcadoc]]",
    "## The lifeboat comes back",
    "The old station closed in 1919. Half a century later, in 1968, a new inshore lifeboat station opened with a small D class boat, under the name Horton and Port Eynon. It saved its first bather on its opening day, 15 August, during the ceremony itself, and its volunteers still launch to people in trouble along this coast today.[[cite:t5-rnli-porteynon]]",
], cy=[
    "## Y gwaith halen ar y trwyn",
    "Gwaith halen o’r unfed ganrif ar bymtheg oedd y Tŷ Halen ar Drwyn Porth Einon. Pan ddechreuodd y môr dreulio’r safle, fe’i cloddiwyd gan Ymddiriedolaeth Archaeolegol Morgannwg-Gwent yn 1986–8 ac eto yn 1990–3. Cawsant hyd i dair siambr â leinin o gerrig, eu waliau tua metr o drwch a’u lloriau o lechfeini, wedi’u gosod yn y traeth wrth droed clogwyn isel. Câi dŵr y môr ei gymryd i’r siambrau a’i bwmpio i fyny i dŷ padell uwchben, lle câi ei ferwi nes nad oedd dim ond yr halen ar ôl. Mae’n debyg i’r gwaith gael ei dynnu i lawr, a’r siambrau eu llenwi, tua 1650.[[cite:t5-nt-salthouse]]",
    "## Wystrys a chalchfaen",
    "Yn y bedwaredd ganrif ar bymtheg roedd y bae yn llawn sgiffiau wystrys. Oes aur y dragio oedd y 1830au hyd y 1850au, pan heidiai cwch ar ôl cwch i Fae Porth Einon.[[cite:t5-ggat-pebay]] Cyfrifodd Samuel Lewis rhwng pymtheg ac ugain o longau, o ddeg ar hugain i drigain tunnell, yn y fasnach wystrys a chalchfaen, a phan fyddai’r dynion wedi casglu digon o wystrys caent eu cludo i Fryste.[[cite:t5-lewis-porteynon]]",
    "Calchfaen oedd y fasnach fawr arall. Câi’r clogwyni eu cloddio, a’r garreg ei llosgi mewn odynau, neu ei chludo dros Fôr Hafren i borthladdoedd Dyfnaint i felysu’r caeau yno. Pylodd y fasnach ar ddiwedd y ganrif, wrth i wrteithiau gwell ddod a’r rheilffyrdd gymryd gwaith y llongau.[[cite:t5-ggat-themes]]",
    "## Y bad achub Janet",
    "Agorwyd gorsaf bad achub ym Mhorth Einon yn 1884, a chostiodd y cwt bad £330. Ar 1 Ionawr 1916 aeth y bad achub Janet allan mewn storm fawr at y stemar Dunvegan o Glasgow, a oedd wedi mynd ar y creigiau. Ni allai’r criw fynd yn agos ati, a bwriasant angor i aros i’r môr dawelu, ond trodd y bad drosodd ddwywaith a thaflu pob dyn i’r dŵr. Collwyd tri: y llywiwr, Billy Gibbs, yr ail lywiwr, William Eynon, a George Harry.[[cite:t5-rnli-porteynon]]",
    "Nid yw’r pentref erioed wedi’u hanghofio. Rhoddwyd pulpud yr eglwys er cof amdanynt, ac wrth borth y fynwent saif dyn bad achub maint llawn o farmor ar sylfaen gwenithfaen, a wnaed gan seiri meini William Brown o Abertawe i gynllun yr arlunydd Charles Edward Schenk o Abertawe, ac a ddadorchuddiwyd yn haf 1918.[[cite:t5-coflein-stcadoc]]",
    "## Y bad achub yn dod yn ôl",
    "Caeodd yr hen orsaf yn 1919. Hanner canrif yn ddiweddarach, yn 1968, agorodd gorsaf bad achub glannau newydd gyda chwch bach dosbarth D, dan yr enw Horton a Phorth Einon. Achubodd ei nofiwr cyntaf ar ddiwrnod ei hagor, 15 Awst, yn ystod y seremoni ei hun, ac mae ei gwirfoddolwyr yn dal i lansio at bobl mewn trafferth ar hyd yr arfordir hwn heddiw.[[cite:t5-rnli-porteynon]]",
])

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
_c("t5-dat-llansadwrn", ("Dyfed Archaeological Trust", "Ymddiriedolaeth Archaeolegol Dyfed"), "St Sadwrn, Llansadwrn, Carmarthenshire (PRN 1903)",
   ("Dyfed Archaeological Trust, Historic Churches project", "Ymddiriedolaeth Archaeolegol Dyfed, prosiect yr Eglwysi Hanesyddol"),
   "Rhys ap Gruffudd gave the chapelry of Llanwrda and the chapel of St Sadwrn at Llansadwrn to Talley; Llandeilo Fawr was appropriated to the abbey about 1215; at the dissolution its possessions passed to the crown.",
   "Rhoddodd Rhys ap Gruffudd gapelyddiaeth Llanwrda a chapel Sant Sadwrn yn Llansadwrn i Dalyllychau; cyfeddiannwyd Llandeilo Fawr i’r abaty tua 1215; adeg y diddymu aeth ei eiddo i’r goron.",
   "https://www.dyfedarchaeology.org.uk/wp/discovery/projects/churches/st-sadwrn-llansadwrn-carmarthenshire/")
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

ADD["town-talley"] = dict(en=[
    "## From Amiens to Talyllychau",
    "The first canons of Talley came from the abbey of St John at Amiens, in the north of France. Because Amiens was so far away, the care of the Welsh house was later given to the abbey of Halesowen in Worcestershire, and later again to Welbeck in Nottinghamshire, both houses of the same order.[[cite:t5-vch-welbeck]] The great church did not rise quite as first planned: Cadw tells that a long and costly dispute with the monks of Whitland meant the canons had to scale down their plans.[[cite:t5-cadw-talley]]",
    "## The canons’ churches",
    "The Lord Rhys gave his canons a living as well as a home. Much of the wealth of the ancient monastery of St Teilo at Llandeilo Fawr went to Talley,[[cite:t5-coflein-talley]] and Rhys gave them the chapelry of Llanwrda and the chapel of St Sadwrn at Llansadwrn. About 1215 the great church of Llandeilo Fawr itself was given to the abbey.[[cite:t5-dat-llansadwrn]] So the canons served the churches of the valleys of the Tywi and the Dulais as well as praying in their own choir.",
    "## Dissolved in 1536",
    "Talley Abbey was closed in 1536, and its lands, with the churches of Llansadwrn and Llanwrda, passed to the crown.[[cite:t5-dat-llansadwrn]] The choir and presbytery of the abbey church carried on as the church of the parish for more than two hundred years after that, until the people of Talley built a new church for themselves in 1772–3.[[cite:t5-coflein-talley]]",
    "## St Michael’s church",
    "The church of St Michael stands in the northern part of the old abbey precinct, and it was built with stone taken from the ruined abbey church.[[cite:t5-coflein-talleychurch]] Samuel Lewis wrote that it was raised at the cost of the parishioners, mostly from the ruins of the abbey.[[cite:t5-lewis-talley]] Inside, it keeps the box pews made for it in 1773, where each family of the parish had its own enclosed seat.[[cite:t5-coflein-talleychurch]]",
    "## Dafydd ap Gwilym",
    "Talley has a proud claim on the greatest poet of medieval Wales. It is said that Dafydd ap Gwilym, who sang of love, of the birds and of the summer woods, lies buried here, beneath the yew tree in the churchyard.[[cite:t5-cadw-map-talley]]",
    "## Visiting today",
    "The ruins are in the care of Cadw and open to visitors. The two tall walls of the crossing tower still stand above the lakes, in the quiet valley that the Lord Rhys chose for his canons.[[cite:t5-cadw-talley]]",
], cy=[
    "## O Amiens i Dalyllychau",
    "Daeth canoniaid cyntaf Talyllychau o abaty Sant Ioan yn Amiens, yng ngogledd Ffrainc. Am fod Amiens mor bell, rhoddwyd gofal y tŷ Cymreig yn ddiweddarach i abaty Halesowen yn swydd Gaerwrangon, ac wedyn i Welbeck yn swydd Nottingham, dau dŷ o’r un urdd.[[cite:t5-vch-welbeck]] Ni chododd yr eglwys fawr yn union fel y cynlluniwyd gyntaf: dywed Cadw fod anghydfod hir a chostus â mynaich Hendy-gwyn wedi golygu bod rhaid i’r canoniaid leihau eu cynlluniau.[[cite:t5-cadw-talley]]",
    "## Eglwysi’r canoniaid",
    "Rhoddodd yr Arglwydd Rhys fywoliaeth i’w ganoniaid yn ogystal â chartref. Aeth llawer o gyfoeth hen fynachlog Teilo Sant yn Llandeilo Fawr i Dalyllychau,[[cite:t5-coflein-talley]] a rhoddodd Rhys iddynt gapelyddiaeth Llanwrda a chapel Sant Sadwrn yn Llansadwrn. Tua 1215 rhoddwyd eglwys fawr Llandeilo Fawr ei hun i’r abaty.[[cite:t5-dat-llansadwrn]] Felly bu’r canoniaid yn gwasanaethu eglwysi dyffrynnoedd Tywi a Dulais yn ogystal â gweddïo yn eu côr eu hunain.",
    "## Ei ddiddymu yn 1536",
    "Caewyd Abaty Talyllychau yn 1536, ac aeth ei diroedd, gydag eglwysi Llansadwrn a Llanwrda, i’r goron.[[cite:t5-dat-llansadwrn]] Parhaodd côr a phresbyteri eglwys yr abaty yn eglwys y plwyf am fwy na dau gan mlynedd wedi hynny, nes i bobl Talyllychau godi eglwys newydd iddynt eu hunain yn 1772–3.[[cite:t5-coflein-talley]]",
    "## Eglwys San Mihangel",
    "Saif eglwys San Mihangel yn rhan ogleddol hen glos yr abaty, ac fe’i codwyd â cherrig a gymerwyd o eglwys adfeiliedig yr abaty.[[cite:t5-coflein-talleychurch]] Ysgrifennodd Samuel Lewis iddi gael ei chodi ar draul y plwyfolion, yn bennaf o adfeilion yr abaty.[[cite:t5-lewis-talley]] Y tu mewn, mae’n cadw’r seddau bocs a wnaed iddi yn 1773, lle roedd gan bob teulu yn y plwyf ei sedd gaeedig ei hun.[[cite:t5-coflein-talleychurch]]",
    "## Dafydd ap Gwilym",
    "Mae gan Dalyllychau hawl falch ar fardd mwyaf Cymru’r Oesoedd Canol. Dywedir bod Dafydd ap Gwilym, a ganodd am gariad, am yr adar ac am goed yr haf, wedi’i gladdu yma, dan yr ywen ym mynwent yr eglwys.[[cite:t5-cadw-map-talley]]",
    "## Ymweld heddiw",
    "Mae’r adfeilion yng ngofal Cadw ac ar agor i ymwelwyr. Mae dwy wal uchel tŵr y groesfa yn dal i sefyll uwchben y llynnoedd, yn y dyffryn tawel a ddewisodd yr Arglwydd Rhys i’w ganoniaid.[[cite:t5-cadw-talley]]",
])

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
   "http://shakespeare.mit.edu/cymbeline/full.html")

ADD["town-milford-haven"] = dict(en=[
    "## Greville’s town",
    "The man who built the new town was Charles Francis Greville, the nephew, agent and later heir of Sir William Hamilton. Hamilton’s Act of 1790 let him develop his lands in the old manors of Hubberston and Pill, and it was Greville who turned the plan into streets and quays and brought people to live in them. The Dictionary of Welsh Biography calls him, simply, the founder of Milford Haven town.[[cite:t5-dwb-greville]]",
    "## The Quakers of Nantucket",
    "The first settlers Greville found came from across the Atlantic. Quaker whaling families of Nantucket, an island off the coast of Massachusetts, had lost their old trade in the American War of Independence, and they were invited to bring the South Sea whale fishery to Wales. The Starbucks came first, and the Rotch family after them. A house now called Priory Lodge was built about 1800 for Samuel Starbuck senior, one of the leaders of the whalers.[[cite:t5-coflein-priorylodge]]",
    "The Friends built their own meeting house on Priory Road in 1811, to the design of Griffith Watkins of Haverfordwest.[[cite:t5-coflein-meeting]] The whalers themselves had gone back to America in 1810, but their houses and their meeting house stayed, part of the town they had helped to begin.[[cite:t5-coflein-dockyard]]",
    "## Nelson’s harbour",
    "In 1802 Horatio Nelson came to the haven, and he declared it one of the finest harbours he had ever seen. The Navy built ships here for some years, but in 1814 the Navy Board moved the dockyard up the waterway to Pembroke Dock, where a new town grew around it in turn.[[cite:t5-coflein-dockyard]]",
    "## Blessed Milford",
    "The haven was famous long before the town. In Shakespeare’s Cymbeline, a play set among the Britons in the days of Rome, the princess Imogen longs to reach it: ‘O, for a horse with wings! … how far it is to this same blessed Milford’. On the road to Milford, in the mountains of Wales, she finds her two lost brothers, the king’s sons, raised in a cave by the old lord Belarius, and later in the play the Roman legions from Gaul come ashore at Milford-Haven itself.[[cite:t5-cymbeline]] For Shakespeare’s audience, as for Henry Tudor in 1485, this was the great door into Wales from the sea.",
], cy=[
    "## Tref Greville",
    "Y dyn a gododd y dref newydd oedd Charles Francis Greville, nai, asiant ac yn ddiweddarach etifedd Syr William Hamilton. Caniataodd Deddf Hamilton yn 1790 iddo ddatblygu ei diroedd yn hen faenorau Hubberston a Pill, a Greville a drodd y cynllun yn strydoedd a chei a dod â phobl i fyw ynddynt. Mae’r Bywgraffiadur Cymreig yn ei alw, yn syml, yn sylfaenydd tref Aberdaugleddau.[[cite:t5-dwb-greville]]",
    "## Crynwyr Nantucket",
    "Daeth y gwladychwyr cyntaf a gafodd Greville o’r ochr draw i’r Iwerydd. Roedd teuluoedd morfila o Grynwyr Nantucket, ynys oddi ar arfordir Massachusetts, wedi colli eu hen fasnach yn Rhyfel Annibyniaeth America, a gwahoddwyd hwy i ddod â physgodfa forfilod Môr y De i Gymru. Daeth y Starbuckiaid yn gyntaf, a theulu Rotch ar eu hôl. Codwyd tŷ a elwir bellach yn Priory Lodge tua 1800 i Samuel Starbuck yr hynaf, un o arweinwyr y morfilwyr.[[cite:t5-coflein-priorylodge]]",
    "Cododd y Cyfeillion eu tŷ cwrdd eu hunain ar Heol y Priordy yn 1811, i gynllun Griffith Watkins o Hwlffordd.[[cite:t5-coflein-meeting]] Roedd y morfilwyr eu hunain wedi mynd yn ôl i America yn 1810, ond arhosodd eu tai a’u tŷ cwrdd, yn rhan o’r dref y buont yn helpu i’w chychwyn.[[cite:t5-coflein-dockyard]]",
    "## Harbwr Nelson",
    "Yn 1802 daeth Horatio Nelson i’r aber, a datgan ei bod yn un o’r harbwrs gorau a welodd erioed. Bu’r Llynges yn adeiladu llongau yma am rai blynyddoedd, ond yn 1814 symudodd Bwrdd y Llynges yr iard longau i fyny’r dyfrffordd i Ddoc Penfro, lle tyfodd tref newydd o’i chwmpas hithau.[[cite:t5-coflein-dockyard]]",
    "## Milford fendigaid",
    "Roedd yr aber yn enwog ymhell cyn y dref. Yn Cymbeline Shakespeare, drama a osodwyd ymhlith y Brythoniaid yn nyddiau Rhufain, mae’r dywysoges Imogen yn hiraethu am ei chyrraedd: ‘O, for a horse with wings! … how far it is to this same blessed Milford’. Ar y ffordd i Milford, ym mynyddoedd Cymru, mae’n cael hyd i’w dau frawd coll, meibion y brenin, a fagwyd mewn ogof gan yr hen arglwydd Belarius, ac yn nes ymlaen yn y ddrama daw llengoedd Rhufain o Âl i’r lan yn Aberdaugleddau ei hun.[[cite:t5-cymbeline]] I gynulleidfa Shakespeare, fel i Harri Tudur yn 1485, hwn oedd drws mawr Cymru o’r môr.",
])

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

ADD["town-bridgend"] = dict(en=[
    "## The town at the ford",
    "Bridgend is a town of the fifteenth century. It grew up at an old ford over the Ogmore, in the space between two older settlements: Newcastle, on its hill to the west, and Oldcastle to the east. Oldcastle takes in Nolton, whose name means the old village.[[cite:t5-bcbc-conservation]]",
    "## The Old Bridge",
    "The Old Bridge is still the heart of the town. It is the only building in the town’s conservation area listed at Grade II*, and it is also a scheduled ancient monument, protected by law as one of the treasures of Wales. With the stone bridge stand the streets that first grew along the river, and together they show where Bridgend began.[[cite:t5-bcbc-conservation]]",
    "## Island Farm",
    "On the western edge of the town stood Island Farm, a camp of huts built in the Second World War for the workers of the great munitions factory. It was later made a camp for prisoners of war, Camp 198, and from November 1944 most of the men held there were officers of the German army and air force.[[cite:t5-coflein-islandfarm]]",
    "On the night of 10–11 March 1945 the prisoners broke out through a tunnel dug from Hut 9, and more than sixty men slipped away into the Welsh countryside. It is remembered as the largest mass escape by German prisoners of war in Britain.[[cite:t5-pc-islandfarm]] Every one of them was caught again, some of them many miles away, and they were sent on to other camps.[[cite:t5-coflein-islandfarm]]",
    "After the war the camp was opened again under a new name, Special Camp 11, and some of the most senior German officers of the war were held there, among them three field marshals, until it closed in 1948.[[cite:t5-pc-islandfarm]][[cite:t5-pc-camp11]]",
], cy=[
    "## Y dref wrth y rhyd",
    "Tref o’r bymthegfed ganrif yw Pen-y-bont ar Ogwr. Tyfodd wrth hen ryd dros afon Ogwr, yn y gofod rhwng dau anheddiad hŷn: y Castell Newydd, ar ei fryn i’r gorllewin, a’r Hen Gastell i’r dwyrain. Mae’r Hen Gastell yn cynnwys Nolton, y mae ei enw’n golygu’r hen bentref.[[cite:t5-bcbc-conservation]]",
    "## Yr Hen Bont",
    "Yr Hen Bont yw calon y dref o hyd. Hi yw’r unig adeilad yn ardal gadwraeth y dref a restrwyd yn Radd II*, ac mae hefyd yn heneb gofrestredig, wedi’i diogelu gan y gyfraith fel un o drysorau Cymru. Gyda’r bont garreg saif y strydoedd a dyfodd gyntaf ar hyd yr afon, a gyda’i gilydd maent yn dangos ble y dechreuodd Pen-y-bont.[[cite:t5-bcbc-conservation]]",
    "## Island Farm",
    "Ar ymyl orllewinol y dref safai Island Farm, gwersyll o gytiau a godwyd yn yr Ail Ryfel Byd i weithwyr y ffatri arfau fawr. Yn ddiweddarach fe’i gwnaed yn wersyll i garcharorion rhyfel, Gwersyll 198, ac o fis Tachwedd 1944 swyddogion o fyddin a llu awyr yr Almaen oedd y rhan fwyaf o’r dynion a gedwid yno.[[cite:t5-coflein-islandfarm]]",
    "Ar noson 10–11 Mawrth 1945 torrodd y carcharorion allan drwy dwnnel a gloddiwyd o Gwt 9, a llithrodd mwy na thrigain o ddynion i ffwrdd i gefn gwlad Cymru. Fe’i cofir fel y dianc torfol mwyaf gan garcharorion rhyfel o’r Almaen ym Mhrydain.[[cite:t5-pc-islandfarm]] Daliwyd pob un ohonynt eto, rhai ohonynt filltiroedd lawer i ffwrdd, ac fe’u hanfonwyd ymlaen i wersylloedd eraill.[[cite:t5-coflein-islandfarm]]",
    "Wedi’r rhyfel agorwyd y gwersyll eto dan enw newydd, Gwersyll Arbennig 11, a chadwyd yno rai o swyddogion uchaf yr Almaen yn y rhyfel, yn eu plith dri maeslywydd, nes iddo gau yn 1948.[[cite:t5-pc-islandfarm]][[cite:t5-pc-camp11]]",
])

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

ADD["town-aberdare"] = dict(en=[
    "## The Hirwaun ironworks",
    "Iron came to the head of the Cynon valley before coal. The Hirwaun ironworks were founded in 1757 by John Mayberry, and in 1819 they were bought by William Crawshay of Cyfarthfa.[[cite:t5-rct-hirwaun]] They stayed in the Crawshay family until they closed in 1859.[[cite:t5-coflein-hirwaun]] Francis Crawshay, who ran the works in the 1830s and 1840s, was known to the men simply as ‘Mr Frank’, and he learned Welsh so that he could speak with them in their own language. In 1848 he built a round tower near the works, where he spent his summers.[[cite:t5-pc-frankcrawshay]]",
    "## The red flag at Hirwaun",
    "In the summer of 1831 the ironworkers of Merthyr and the valleys around rose against hunger, debt and the seizing of their goods for debt.[[cite:t5-dwb-dicpenderyn]] On Hirwaun Common the workers raised a red flag, and it is said to have been the first time that banner was raised in Britain.[[cite:t5-rct-hirwaun]] For four days the people of Merthyr held their town.[[cite:t5-coflein-hirwaun]] Afterwards Richard Lewis, Dic Penderyn, was hanged at Cardiff for a wounding he did not do, and Wales remembers him as the first martyr of its working people.[[cite:t5-dwb-dicpenderyn]]",
    "## Chapels at the valley head",
    "As the works grew, so did the chapels. At Hirwaun, Nebo, Bethel and Soar were all open by the 1820s,[[cite:t5-rct-hirwaun]] and in Aberdare itself the great chapels rose one after another, among them Calfaria on Monk Street, still standing and listed today.[[cite:t5-rct-aberdare-ca]] In them the people of the valley sang, preached and learned to read in Welsh, and from them came the choirs that made Aberdare famous.",
    "## From iron to coal",
    "Iron could not last. By early 1875 all five of the valley’s ironworks had closed,[[cite:t5-rct-aberdare-ca]] but by then the Aberdare steam coal was wanted by the navies and steamships of the world, and the pits carried the town into its greatest years. The Welsh language, the chapels and the eisteddfodau went with the people from the furnaces to the coal face.",
], cy=[
    "## Gwaith haearn Hirwaun",
    "Daeth haearn i flaen Cwm Cynon cyn y glo. Sefydlwyd gwaith haearn Hirwaun yn 1757 gan John Mayberry, ac yn 1819 fe’i prynwyd gan William Crawshay o Gyfarthfa.[[cite:t5-rct-hirwaun]] Arhosodd yn nheulu Crawshay nes iddo gau yn 1859.[[cite:t5-coflein-hirwaun]] Roedd Francis Crawshay, a fu’n rhedeg y gwaith yn y 1830au a’r 1840au, yn cael ei adnabod gan y dynion yn syml fel ‘Mr Frank’, a dysgodd Gymraeg er mwyn siarad â hwy yn eu hiaith eu hunain. Yn 1848 cododd dŵr crwn ger y gwaith, lle treuliai ei hafau.[[cite:t5-pc-frankcrawshay]]",
    "## Y faner goch yn Hirwaun",
    "Yn haf 1831 cododd gweithwyr haearn Merthyr a’r cymoedd o’i chwmpas yn erbyn newyn, dyled a chipio’u heiddo am ddyledion.[[cite:t5-dwb-dicpenderyn]] Ar Gomin Hirwaun cododd y gweithwyr faner goch, a dywedir mai dyna’r tro cyntaf i’r faner honno gael ei chodi ym Mhrydain.[[cite:t5-rct-hirwaun]] Am bedwar diwrnod daliodd pobl Merthyr eu tref.[[cite:t5-coflein-hirwaun]] Wedi hynny crogwyd Richard Lewis, Dic Penderyn, yng Nghaerdydd am glwyfo na wnaeth mohono, ac mae Cymru’n ei gofio fel merthyr cyntaf ei phobl sy’n gweithio.[[cite:t5-dwb-dicpenderyn]]",
    "## Capeli ym mlaen y cwm",
    "Wrth i’r gweithfeydd dyfu, tyfodd y capeli hefyd. Yn Hirwaun roedd Nebo, Bethel a Soar i gyd ar agor erbyn y 1820au,[[cite:t5-rct-hirwaun]] ac yn Aberdâr ei hun cododd y capeli mawr y naill ar ôl y llall, yn eu plith Calfaria ar Stryd Fynach, sy’n dal i sefyll ac yn rhestredig heddiw.[[cite:t5-rct-aberdare-ca]] Ynddynt y bu pobl y cwm yn canu, yn pregethu ac yn dysgu darllen Cymraeg, ac ohonynt y daeth y corau a wnaeth Aberdâr yn enwog.",
    "## O haearn i lo",
    "Ni allai’r haearn bara. Erbyn dechrau 1875 roedd pob un o bum gwaith haearn y cwm wedi cau,[[cite:t5-rct-aberdare-ca]] ond erbyn hynny roedd galw am lo ager Aberdâr gan lyngesau a llongau ager y byd, a chariodd y pyllau’r dref i’w blynyddoedd mwyaf. Aeth yr iaith Gymraeg, y capeli a’r eisteddfodau gyda’r bobl o’r ffwrneisi i’r talcen glo.",
])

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

ADD["town-overton-on-dee"] = dict(en=[
    "## One of the Seven Wonders of Wales",
    "Overton’s yews are famous across Wales. There are twenty-one of them, planted around the edge of the churchyard, and the oldest, probably the great tree by the north entrance, now heavily propped, may have been growing since the twelfth century, when the first church was built here. They are counted among the Seven Wonders of Wales.[[cite:t5-cadw-overton-yews]]",
    "The Seven Wonders come from an old rhyme, written by an English visitor whose name is lost and well known in the eighteenth century:[[cite:t5-visitwales-wonders]] ‘Pistyll Rhaeadr and Wrexham steeple, Snowdon’s mountain without its people, Overton yew trees, St Winefride’s wells, Llangollen bridge and Gresford bells.’ Four of the seven, Wrexham, Overton, Gresford and Llangollen, stand within a few miles of one another in the north-east.",
    "## A village above the Dee",
    "Overton stands about seven miles south-east of Wrexham, on top of a steep wooded bank high above the river. The burgesses of Edward’s borough had their long plots of land along the roads that now lead to Wrexham and to Shrewsbury. Several of the listed houses on the High Street were built about 1800, and the heart of the village has been a conservation area since 1971.[[cite:t5-wrexham-overton-ca]]",
    "## Bryn-y-pys and the Peels",
    "Just outside the village lay the estate of Bryn-y-pys, whose mansion was built about 1739 and remodelled many times. About 1850 the estate was bought by Edmund Peel, and under him it was greatly improved.[[cite:t5-coflein-brynypys]] The village remembered him well: the Memorial Home on Wrexham Road was built in 1905 in his memory, and the Georgian gateway of the estate, with its piers of dressed sandstone, still stands and is listed.[[cite:t5-wrexham-overton-ca]] The mansion itself was pulled down in 1956.[[cite:t5-coflein-brynypys]]",
], cy=[
    "## Un o Saith Rhyfeddod Cymru",
    "Mae ywennod Owrtyn yn enwog ledled Cymru. Mae un ar hugain ohonynt, wedi’u plannu o amgylch ymyl y fynwent, ac efallai fod yr hynaf, y goeden fawr wrth y fynedfa ogleddol mae’n debyg, sydd bellach wedi’i phropio’n drwm, yn tyfu ers y ddeuddegfed ganrif, pan godwyd yr eglwys gyntaf yma. Fe’u cyfrifir ymhlith Saith Rhyfeddod Cymru.[[cite:t5-cadw-overton-yews]]",
    "Daw’r Saith Rhyfeddod o hen rigwm, a ysgrifennwyd gan ymwelydd o Sais y collwyd ei enw ac a oedd yn adnabyddus yn y ddeunawfed ganrif:[[cite:t5-visitwales-wonders]] ‘Pistyll Rhaeadr and Wrexham steeple, Snowdon’s mountain without its people, Overton yew trees, St Winefride’s wells, Llangollen bridge and Gresford bells.’ Mae pedwar o’r saith, Wrecsam, Owrtyn, Gresffordd a Llangollen, o fewn ychydig filltiroedd i’w gilydd yn y gogledd-ddwyrain.",
    "## Pentref uwchben afon Dyfrdwy",
    "Saif Owrtyn tua saith milltir i’r de-ddwyrain o Wrecsam, ar ben glan goediog serth yn uchel uwchben yr afon. Roedd gan fwrdeisiaid bwrdeistref Edward eu lleiniau hir o dir ar hyd y ffyrdd sydd bellach yn arwain i Wrecsam ac i’r Amwythig. Codwyd nifer o dai rhestredig y Stryd Fawr tua 1800, ac mae calon y pentref yn ardal gadwraeth ers 1971.[[cite:t5-wrexham-overton-ca]]",
    "## Bryn-y-pys a’r teulu Peel",
    "Ychydig y tu allan i’r pentref roedd ystad Bryn-y-pys, a’i phlasty wedi’i godi tua 1739 a’i ailfodelu sawl gwaith. Tua 1850 prynwyd yr ystad gan Edmund Peel, a than ei ofal ef fe’i gwellwyd yn fawr.[[cite:t5-coflein-brynypys]] Cofiai’r pentref ef yn dda: codwyd y Cartref Coffa ar Ffordd Wrecsam yn 1905 er cof amdano, ac mae porth Sioraidd yr ystad, a’i bileri o dywodfaen nadd, yn dal i sefyll ac yn rhestredig.[[cite:t5-wrexham-overton-ca]] Tynnwyd y plasty ei hun i lawr yn 1956.[[cite:t5-coflein-brynypys]]",
])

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

ADD["town-y-felinheli"] = dict(en=[
    "## The Moel-y-don ferry",
    "The Menai narrows opposite Y Felinheli, and people have crossed the water here since the Middle Ages. In the sixteenth century the old Llanidan ferry moved to a crossing between Moel-y-don on the Anglesey shore and Y Felinheli. In the eighteenth century its boat could carry fifteen men and ten horses at a time, and the ferry kept running until October 1935.[[cite:t5-coflein-moelydon-ferry]]",
    "## The victory at Moel-y-don",
    "In the autumn of 1282 an English army that had taken Anglesey built a bridge of boats across the Menai, to strike at the heart of Gwynedd from behind. On 6 November Luke de Tany led his men across it onto the mainland shore, and there the tide turned behind them. The men of Llywelyn ap Gruffudd fell on them: some were killed where they stood, and many drowned trying to get back to the boats. It was the greatest blow the English suffered in the whole war of 1282, and it has always carried the name of Moel-y-don, though some now think the bridge stood a little further north.[[cite:t5-coflein-moelydon-battle]]",
    "## The Padarn Railway",
    "The slate that made Y Felinheli a port came down from the quarries by rail. The Padarn Railway, built to a gauge of four feet, opened in 1843, and ran from the Dinorwic quarries along the shore of Llyn Padarn.[[cite:t5-coflein-padarn]] At Penscoins, above the harbour, the loaded wagons were let down a steep incline by their own weight to the wharves at the water’s edge.[[cite:t5-coflein-penscoins]] For more than a century the trains carried slate and quarrymen, until the railway closed on 3 November 1961.[[cite:t5-mw-padarn]]",
], cy=[
    "## Fferi Moel-y-don",
    "Mae’r Fenai’n culhau gyferbyn â’r Felinheli, ac mae pobl wedi croesi’r dŵr yma ers yr Oesoedd Canol. Yn yr unfed ganrif ar bymtheg symudodd hen fferi Llanidan i groesfan rhwng Moel-y-don ar lan Môn a’r Felinheli. Yn y ddeunawfed ganrif gallai ei chwch gludo pymtheg dyn a deg ceffyl ar y tro, a bu’r fferi’n rhedeg hyd fis Hydref 1935.[[cite:t5-coflein-moelydon-ferry]]",
    "## Y fuddugoliaeth ym Moel-y-don",
    "Yn hydref 1282 cododd byddin Seisnig a oedd wedi cipio Môn bont o gychod ar draws y Fenai, i daro calon Gwynedd o’r tu ôl. Ar 6 Tachwedd arweiniodd Luke de Tany ei wŷr drosti i lan y tir mawr, ac yno trodd y llanw y tu ôl iddynt. Ymosododd gwŷr Llywelyn ap Gruffudd arnynt: lladdwyd rhai lle safent, a boddodd llawer wrth geisio mynd yn ôl at y cychod. Dyma’r ergyd fwyaf a gafodd y Saeson yn holl ryfel 1282, ac mae wedi dwyn enw Moel-y-don erioed, er bod rhai bellach yn credu bod y bont ychydig ymhellach i’r gogledd.[[cite:t5-coflein-moelydon-battle]]",
    "## Rheilffordd Padarn",
    "Daeth y llechi a wnaeth y Felinheli’n borthladd i lawr o’r chwareli ar y rheilffordd. Agorodd Rheilffordd Padarn, ar led o bedair troedfedd, yn 1843, a rhedai o chwareli Dinorwig ar hyd glan Llyn Padarn.[[cite:t5-coflein-padarn]] Yn Penscoins, uwchben yr harbwr, gollyngid y wagenni llawn i lawr inclein serth gan eu pwysau eu hunain i’r ceiau ar fin y dŵr.[[cite:t5-coflein-penscoins]] Am fwy na chanrif bu’r trenau’n cludo llechi a chwarelwyr, nes i’r rheilffordd gau ar 3 Tachwedd 1961.[[cite:t5-mw-padarn]]",
])


# ---------------------------------------------------------------- second helpings, to pass five minutes
_c("t5-coflein-culver", ("Coflein", "Coflein"), "Culver Hole dovecote, Port Eynon (NPRN 37514)", COFLEIN,
   "The high narrow mouth of a cave in a tide-flooded cleft is closed by a massive wall of mortared limestone rubble about 19 m high; a doorway about 4 m above the beach leads to the lowest of four inner platforms, and the inner face at every stage is honeycombed with tiers of square nesting boxes; certainly used as a pigeon-house, medieval in date.",
   "Caeir ceg uchel gul ogof mewn hollt y mae’r llanw’n ei llenwi gan wal enfawr o rwbel calchfaen wedi’i forteru, tua 19 m o uchder; mae drws tua 4 m uwchben y traeth yn arwain i’r isaf o bedwar llwyfan mewnol, ac mae wyneb mewnol y wal ar bob lefel yn llawn rhesi o flychau nythu sgwâr; fe’i defnyddiwyd yn sicr yn golomendy, ac mae’n ganoloesol.",
   "https://coflein.gov.uk/en/site/37514/")
ADD["town-port-eynon"]["en"] += [
    "## Inside Culver Hole",
    "Culver is an old word for a dove. The wall that closes the cave is of limestone rubble set in mortar, about nineteen metres high, and a doorway some four metres above the beach leads to the lowest of four platforms inside. At every level the inner face of the wall is honeycombed with tiers of square nesting boxes, so it was certainly a pigeon house, built in the Middle Ages.[[cite:t5-coflein-culver]]",
]
ADD["town-port-eynon"]["cy"] += [
    "## Y tu mewn i Culver Hole",
    "Hen air am golomen yw culver. Mae’r wal sy’n cau’r ogof o rwbel calchfaen wedi’i osod mewn morter, tua phedwar metr ar bymtheg o uchder, ac mae drws tua phedwar metr uwchben y traeth yn arwain i’r isaf o bedwar llwyfan y tu mewn. Ar bob lefel mae wyneb mewnol y wal yn llawn rhesi o flychau nythu sgwâr, felly colomendy ydoedd yn sicr, a godwyd yn yr Oesoedd Canol.[[cite:t5-coflein-culver]]",
]

ADD["town-talley"]["en"][2:2] = [
    "## Mary and John the Baptist",
    "The abbey was dedicated to the Blessed Virgin Mary and to St John the Baptist, and its full name in the records is the Abbey of the Blessed Virgin and St John the Baptist at Talley.[[cite:t5-coflein-talley]] The canons who lived here were priests, not monks, and they wore white habits, which is why the people of Wales and England alike called them the White Canons. They kept the hours of prayer in their choir and went out to serve the churches that belonged to them.[[cite:t5-vch-welbeck]]",
]
ADD["town-talley"]["cy"][2:2] = [
    "## Mair ac Ioan Fedyddiwr",
    "Cysegrwyd yr abaty i’r Forwyn Fair Fendigaid ac i Sant Ioan Fedyddiwr, a’i enw llawn yn y cofnodion yw Abaty’r Forwyn Fendigaid a Sant Ioan Fedyddiwr yn Nhalyllychau.[[cite:t5-coflein-talley]] Offeiriaid oedd y canoniaid a fu’n byw yma, nid mynaich, a gwisgent abidau gwyn, a dyna pam y galwai pobl Cymru a Lloegr fel ei gilydd hwy y Canoniaid Gwyn. Cadwent oriau gweddi yn eu côr ac aent allan i wasanaethu’r eglwysi a berthynai iddynt.[[cite:t5-vch-welbeck]]",
]

_c("t5-coflein-stkatherine", ("Coflein", "Coflein"), "St Katherine’s Church, Milford Haven", COFLEIN,
   "Built 1803–8 as the centrepiece of Greville’s new town, perhaps to the design of Jean-Louis Barrallier or his son; in the porch an Egyptian urn of porphyry, meant by Greville as its font, and a piece of the mainmast of L’Orient, the French flagship at the Battle of the Nile; nave extended in 1906–7.",
   "Codwyd 1803–8 yn ganolbwynt tref newydd Greville, efallai i gynllun Jean-Louis Barrallier neu ei fab; yn y porth mae wrn Eifftaidd o borffyri, a fwriadodd Greville yn fedyddfaen, a darn o brif hwylbren L’Orient, llong flaen Ffrainc ym Mrwydr y Nîl; estynnwyd corff yr eglwys yn 1906–7.",
   "https://coflein.gov.uk/en/site/403989/")
ADD["town-milford-haven"]["en"][6:6] = [
    "## St Katherine’s church",
    "At the heart of his town Greville built a church, St Katherine’s, between 1803 and 1808, perhaps to the design of the French shipbuilder Jean-Louis Barrallier or his son. In its porch are two treasures that tell of the haven’s link with Nelson’s navy: an urn of Egyptian porphyry, which Greville meant to use as its font, and a piece of the mainmast of L’Orient, the French flagship blown up at the Battle of the Nile in 1798.[[cite:t5-coflein-stkatherine]] Greville was consecrating his church, and dedicating it to St Katherine, in 1808, the year before he died.[[cite:t5-dwb-greville]]",
]
ADD["town-milford-haven"]["cy"][6:6] = [
    "## Eglwys Santes Catrin",
    "Yng nghalon ei dref cododd Greville eglwys, Santes Catrin, rhwng 1803 a 1808, efallai i gynllun yr adeiladwr llongau o Ffrancwr Jean-Louis Barrallier neu ei fab. Yn ei phorth mae dau drysor sy’n sôn am gyswllt yr aber â llynges Nelson: wrn o borffyri o’r Aifft, a fwriadodd Greville yn fedyddfaen, a darn o brif hwylbren L’Orient, llong flaen Ffrainc a chwythwyd i fyny ym Mrwydr y Nîl yn 1798.[[cite:t5-coflein-stkatherine]] Cysegrodd Greville ei eglwys, a’i chyflwyno i Santes Catrin, yn 1808, y flwyddyn cyn iddo farw.[[cite:t5-dwb-greville]]",
]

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
ADD["town-bridgend"]["en"][4:4] = [
    "## Coity Castle",
    "Two kilometres to the north-east stands Coity Castle, founded early in the twelfth century and given to the Turberville family. Its first walls of timber had mostly been rebuilt in stone by the end of that century.[[cite:t5-coflein-coity]] In 1404–5 the men of Owain Glyndŵr laid siege to it and left their mark, and afterwards a new west gate and gatehouse were built.[[cite:t5-coflein-coity]] Cadw cares for the castle today, and a three-year programme of repair using traditional methods began there in 2020.[[cite:t5-cadw-coity]]",
    "## The women of the factory",
    "The Royal Ordnance Factory at Waterton opened in 1938 as a branch of the Woolwich Arsenal in London, and at its height some 40,000 people worked in the two factories at Bridgend.[[cite:t5-coflein-rof]] Most of them were women, who came by train and bus from all over the south, from the valleys and from as far as Monmouthshire and Carmarthenshire, to fill shells and bombs in dangerous work that helped to win the war.[[cite:t5-mw-homefront]]",
]
ADD["town-bridgend"]["cy"][4:4] = [
    "## Castell Coety",
    "Ddau gilometr i’r gogledd-ddwyrain saif Castell Coety, a sefydlwyd yn gynnar yn y ddeuddegfed ganrif a’i roi i deulu Turberville. Erbyn diwedd y ganrif honno roedd y rhan fwyaf o’i waliau pren cyntaf wedi’u hailgodi mewn carreg.[[cite:t5-coflein-coity]] Yn 1404–5 bu gwŷr Owain Glyndŵr yn gwarchae arno a gadael eu hôl, ac wedi hynny codwyd porth gorllewinol a phorthdy newydd.[[cite:t5-coflein-coity]] Cadw sy’n gofalu am y castell heddiw, a dechreuodd rhaglen dair blynedd o atgyweirio â dulliau traddodiadol yno yn 2020.[[cite:t5-cadw-coity]]",
    "## Menywod y ffatri",
    "Agorodd y Ffatri Arfau Brenhinol yn Waterton yn 1938 yn gangen o Arsenal Woolwich yn Llundain, ac ar ei hanterth bu tua 40,000 o bobl yn gweithio yn y ddwy ffatri ym Mhen-y-bont.[[cite:t5-coflein-rof]] Menywod oedd y rhan fwyaf ohonynt, a ddeuai ar drên a bws o bob rhan o’r de, o’r cymoedd ac o mor bell â Sir Fynwy a Sir Gaerfyrddin, i lenwi sieliau a bomiau mewn gwaith peryglus a helpodd i ennill y rhyfel.[[cite:t5-mw-homefront]]",
]

_c("t5-nlw-tarian", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "Some prominent south Wales weeklies", ("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
   "Josiah Thomas Jones came to Aberdare from Carmarthen in 1854 and founded, edited and printed Y Gweithiwr there in 1858; Tarian y Gweithiwr, a Liberal-Labour weekly for the miners and tinplate workers of south Wales, was published at Aberdare from 1875, probably the most important of all these papers, and ran, as Y Darian from 1914, until 1934.",
   "Daeth Josiah Thomas Jones i Aberdâr o Gaerfyrddin yn 1854 a sefydlu, golygu ac argraffu Y Gweithiwr yno yn 1858; cyhoeddwyd Tarian y Gweithiwr, wythnosolyn Rhyddfrydol-Llafur i lowyr a gweithwyr tunplat y de, yn Aberdâr o 1875, y pwysicaf o’r papurau hyn mae’n debyg, a bu’n rhedeg, fel Y Darian o 1914, hyd 1934.",
   "https://www.library.wales/catalogues-searching/about-our-collections/printed-materials/newspapers/some-prominent-south-wales-weeklies")
ADD["town-aberdare"]["en"] += [
    "## The workers’ shield",
    "Aberdare gave the workers of the south their own Welsh newspapers. Josiah Thomas Jones came to the town from Carmarthen in 1854, and in 1858 he founded, edited and printed Y Gweithiwr, ‘the workman’. From 1875 Tarian y Gweithiwr, ‘the workman’s shield’, was published here every week for the miners and tinplate workers of the south, perhaps the most important of all the Welsh weeklies of its time. It spoke for the Liberal and Labour cause of the working men, in the Welsh they spoke at home, in chapel and underground. As Y Darian it ran until 1934.[[cite:t5-nlw-tarian]]",
]
ADD["town-aberdare"]["cy"] += [
    "## Tarian y gweithiwr",
    "Rhoddodd Aberdâr eu papurau newydd Cymraeg eu hunain i weithwyr y de. Daeth Josiah Thomas Jones i’r dref o Gaerfyrddin yn 1854, ac yn 1858 sefydlodd, golygodd ac argraffodd Y Gweithiwr. O 1875 cyhoeddwyd Tarian y Gweithiwr yma bob wythnos i lowyr a gweithwyr tunplat y de, y pwysicaf efallai o holl wythnosolion Cymraeg ei gyfnod. Siaradai dros achos Rhyddfrydol a Llafur y gweithwyr, yn y Gymraeg a siaradent gartref, yn y capel ac o dan y ddaear. Fel Y Darian bu’n rhedeg hyd 1934.[[cite:t5-nlw-tarian]]",
]

_c("t5-cpat-overton-church", ("CPAT, Wrexham Churches Survey", "CPAT, Arolwg Eglwysi Wrecsam"), "Overton, St Mary’s Church",
   ("Clwyd-Powys Archaeological Trust, Historic Churches", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Eglwysi Hanesyddol"),
   "The earliest record of the church is from 1402, when Overton was a chapelry of Bangor Is-y-coed; it is thought to have been founded when the planned town grew in the late thirteenth century.",
   "Daw’r cofnod cynharaf o’r eglwys o 1402, pan oedd Owrtyn yn gapelyddiaeth i Fangor Is-y-coed; credir iddi gael ei sefydlu pan dyfodd y dref gynlluniedig yn niwedd y drydedd ganrif ar ddeg.",
   "https://cpat.org.uk/Archive/churches/wrexham/100152.htm")
_c("t5-coflein-overton-church", ("Coflein", "Coflein"), "St Mary’s Church, Overton", COFLEIN,
   "A first stone church at the end of the twelfth century, a larger church at the end of the fourteenth, the chancel of 1710, and the north aisle widened in 1819; the churchwardens’ accounts of 1814 pay for the Royal Arms.",
   "Eglwys garreg gyntaf ar ddiwedd y ddeuddegfed ganrif, eglwys fwy ar ddiwedd y bedwaredd ganrif ar ddeg, cangell 1710, a’r eil ogleddol wedi’i lledu yn 1819; mae cyfrifon wardeiniaid 1814 yn talu am Arfau’r Brenin.",
   "https://coflein.gov.uk/en/site/310517/")
ADD["town-overton-on-dee"]["en"] += [
    "## The story of St Mary’s",
    "St Mary’s has grown with the town around it. The first stone church here was built at the end of the twelfth century, and a larger one rose on the same ground at the end of the fourteenth.[[cite:t5-coflein-overton-church]] The oldest written record of it comes from 1402, when Overton was still a chapelry of the old mother church of Bangor Is-y-coed, the church of the great monastery of the Britons that Bede wrote of.[[cite:t5-cpat-overton-church]] The chancel was added in 1710, and in 1819 the north aisle was widened to hold the growing village.[[cite:t5-coflein-overton-church]]",
]
ADD["town-overton-on-dee"]["cy"] += [
    "## Hanes eglwys y Santes Fair",
    "Mae eglwys y Santes Fair wedi tyfu gyda’r dref o’i chwmpas. Codwyd yr eglwys garreg gyntaf yma ar ddiwedd y ddeuddegfed ganrif, a chododd un fwy ar yr un tir ar ddiwedd y bedwaredd ganrif ar ddeg.[[cite:t5-coflein-overton-church]] Daw’r cofnod ysgrifenedig hynaf ohoni o 1402, pan oedd Owrtyn yn dal yn gapelyddiaeth i hen fam-eglwys Bangor Is-y-coed, eglwys mynachlog fawr y Brythoniaid yr ysgrifennodd Beda amdani.[[cite:t5-cpat-overton-church]] Ychwanegwyd y gangell yn 1710, ac yn 1819 lledwyd yr eil ogleddol i ddal y pentref a oedd yn tyfu.[[cite:t5-coflein-overton-church]]",
]

_c("t5-coflein-vaynol", ("Coflein", "Coflein"), "Vaynol Hall, Vaynol Park", COFLEIN,
   "The estate passed to the Crown when the Williams line ended in 1696, was granted before 1723 to John Smith MP, Chancellor of the Exchequer and Speaker of the House of Commons, and in 1764 was let to Thomas Assheton of Cheshire, who took the name Smith; it grew enormously on the wealth of the Dinorwic slate quarries; much was sold by Sir Michael Duff in 1967 and the rest after his death in 1980.",
   "Aeth yr ystad i’r Goron pan ddaeth llinach Williams i ben yn 1696, fe’i rhoddwyd cyn 1723 i John Smith AS, Canghellor y Trysorlys a Llefarydd Tŷ’r Cyffredin, ac yn 1764 fe’i gosodwyd i Thomas Assheton o Swydd Gaer, a gymerodd yr enw Smith; tyfodd yn aruthrol ar gyfoeth chwareli llechi Dinorwig; gwerthwyd llawer gan Syr Michael Duff yn 1967 a’r gweddill wedi ei farw yn 1980.",
   "https://coflein.gov.uk/en/site/96228/")
ADD["town-y-felinheli"]["en"][2:2] = [
    "## The Vaynol estate",
    "The port was the creation of the Vaynol estate, whose park lies just along the shore towards Bangor. When the old line of the Williams family of Vaynol ended in 1696 the estate passed to the Crown, and it was later granted to John Smith, Speaker of the House of Commons. In 1764 it was let to Thomas Assheton of Cheshire, who took the name Smith, and his family, the Assheton-Smiths, grew rich on the slate of Dinorwig.[[cite:t5-coflein-vaynol]]",
    "Quarry, railway and port worked as one great business, and the wealth of the slate enlarged the estate enormously. The family held it for two hundred years, until Sir Michael Duff sold much of it in 1967, and the rest was sold after his death in 1980.[[cite:t5-coflein-vaynol]] The quays they built are still the heart of the village.",
]
ADD["town-y-felinheli"]["cy"][2:2] = [
    "## Ystad y Faenol",
    "Creadigaeth ystad y Faenol oedd y porthladd, a’i pharc ar hyd y lan tua Bangor. Pan ddaeth hen linach teulu Williams o’r Faenol i ben yn 1696 aeth yr ystad i’r Goron, ac yn ddiweddarach fe’i rhoddwyd i John Smith, Llefarydd Tŷ’r Cyffredin. Yn 1764 fe’i gosodwyd i Thomas Assheton o Swydd Gaer, a gymerodd yr enw Smith, a daeth ei deulu, yr Assheton-Smithiaid, yn gyfoethog ar lechi Dinorwig.[[cite:t5-coflein-vaynol]]",
    "Gweithiai’r chwarel, y rheilffordd a’r porthladd fel un busnes mawr, a chwyddodd cyfoeth y llechi’r ystad yn aruthrol. Daliodd y teulu hi am ddau gan mlynedd, nes i Syr Michael Duff werthu llawer ohoni yn 1967, a gwerthwyd y gweddill wedi ei farw yn 1980.[[cite:t5-coflein-vaynol]] Y ceiau a godwyd ganddynt yw calon y pentref o hyd.",
]

# ---------------------------------------------------------------- last top-ups
_c("t5-cpat-maelor-transport", ("CPAT, Maelor Saesneg", "CPAT, Maelor Saesneg"), "Maelor Saesneg: transport and communication",
   ("Clwyd-Powys Archaeological Trust, Historic Landscapes", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Tirweddau Hanesyddol"),
   "Overton Bridge is a two-arched road bridge of red sandstone over the Dee, built in 1813, replacing an earlier ferry; a ferry also joined Erbistock to the eastern bank near a ford by the church, in use into the early twentieth century.",
   "Pont ffordd ddwy fwa o dywodfaen coch dros afon Dyfrdwy yw Pont Owrtyn, a godwyd yn 1813 yn lle fferi gynharach; roedd fferi hefyd yn cysylltu Erbistog â’r lan ddwyreiniol ger rhyd wrth yr eglwys, a fu’n cael ei defnyddio hyd ddechrau’r ugeinfed ganrif.",
   "https://cpat.org.uk/projects/longer/histland/maelor/mstransp.htm")
ADD["town-overton-on-dee"]["en"] += [
    "## Overton Bridge",
    "Before there was a bridge, travellers crossed the Dee below Overton by ferry. The bridge of two lofty arches that Samuel Lewis admired was built of red sandstone in 1813, and it replaced that ferry. Downstream, a ferry still joined Erbistock to the eastern bank near a ford by the church until the early twentieth century, so the river was crossed by boat here for hundreds of years.[[cite:t5-cpat-maelor-transport]]",
]
ADD["town-overton-on-dee"]["cy"] += [
    "## Pont Owrtyn",
    "Cyn bod pont, croesai teithwyr afon Dyfrdwy islaw Owrtyn ar fferi. Codwyd y bont o ddau fwa uchel a edmygodd Samuel Lewis o dywodfaen coch yn 1813, ac fe ddisodlodd y fferi honno. I lawr yr afon, roedd fferi’n dal i gysylltu Erbistog â’r lan ddwyreiniol ger rhyd wrth yr eglwys hyd ddechrau’r ugeinfed ganrif, felly croeswyd yr afon mewn cwch yma am gannoedd o flynyddoedd.[[cite:t5-cpat-maelor-transport]]",
]

_c("t5-dwb-llywelyn2", ("DWB", "Y Bywgraffiadur"), "Llywelyn ap Gruffudd (‘Llywelyn the Last’), Prince of Wales (died 1282)", DWB,
   "While campaigning in the Builth region Llywelyn was killed on 11 December 1282.",
   "Wrth ymgyrchu yn ardal Llanfair-ym-Muallt lladdwyd Llywelyn ar 11 Rhagfyr 1282.",
   "https://biography.wales/article/s-LLYW-APG-1200.html")
_c("t5-pc-felinheli-drydock", PC, "Dry dock, Port Dinorwic (Felinheli)", PC,
   "The dry dock at Port Dinorwic, where ships were repaired; before the railway the slates came to the quayside by horse and horse-drawn tram.",
   "Y doc sych yn y Felinheli, lle trwsid llongau; cyn y rheilffordd deuai’r llechi i’r cei gyda cheffyl a thram ceffyl.",
   "https://www.peoplescollection.wales/items/29125")
ADD["town-y-felinheli"]["en"] += [
    "## After Moel-y-don",
    "The victory on the Menai shore did not end the war of 1282. Five weeks later Llywelyn ap Gruffudd went south to rally the men of the middle march, and on 11 December he was killed near Builth.[[cite:t5-dwb-llywelyn2]] But the men who fought on this shore had won the greatest Welsh victory of that last war, and the name of Moel-y-don, across the water from Y Felinheli, is remembered for it still.[[cite:t5-coflein-moelydon-battle]]",
    "## The quarry’s own ships",
    "Before the railway came, the slates were brought down to the quay by horse and by horse-drawn tram. Later the ships that carried the slate away were mended in the dry dock of Port Dinorwic, so that the village had dockers and shipwrights as well as sailors and quarrymen.[[cite:t5-pc-felinheli-drydock]]",
]
ADD["town-y-felinheli"]["cy"] += [
    "## Wedi Moel-y-don",
    "Ni ddaeth y fuddugoliaeth ar lan y Fenai â rhyfel 1282 i ben. Bum wythnos yn ddiweddarach aeth Llywelyn ap Gruffudd tua’r de i gynnull gwŷr y canolbarth, ac ar 11 Rhagfyr fe’i lladdwyd ger Llanfair-ym-Muallt.[[cite:t5-dwb-llywelyn2]] Ond roedd y dynion a ymladdodd ar y lan hon wedi ennill buddugoliaeth Gymreig fwyaf y rhyfel olaf hwnnw, ac fe gofir enw Moel-y-don, dros y dŵr o’r Felinheli, amdani o hyd.[[cite:t5-coflein-moelydon-battle]]",
    "## Llongau’r chwarel ei hun",
    "Cyn i’r rheilffordd ddod, deuid â’r llechi i lawr i’r cei gyda cheffyl a thram ceffyl. Yn ddiweddarach trwsid y llongau a gludai’r llechi i ffwrdd yn noc sych y Felinheli, fel bod gan y pentref ddocwyr a seiri llongau yn ogystal â morwyr a chwarelwyr.[[cite:t5-pc-felinheli-drydock]]",
]

ADD["town-talley"]["en"] += [
    "From its founding in the 1180s to its closing in 1536, the canons of Talley served these valleys for some three hundred and fifty years, the only house of their order in all of Wales.[[cite:t5-coflein-talley]]",
]
ADD["town-talley"]["cy"] += [
    "O’i sefydlu yn y 1180au hyd ei gau yn 1536, bu canoniaid Talyllychau yn gwasanaethu’r dyffrynnoedd hyn am ryw dri chant a hanner o flynyddoedd, yr unig dŷ o’u hurdd yng Nghymru gyfan.[[cite:t5-coflein-talley]]",
]
ADD["town-bridgend"]["en"] += [
    "The camp had first been built in 1938 to house the women who worked at the munitions factory, but they would not live in its huts, preferring to go home to their families each evening, and so the empty camp was free to take prisoners.[[cite:t5-coflein-islandfarm]]",
]
ADD["town-bridgend"]["cy"] += [
    "Roedd y gwersyll wedi’i godi gyntaf yn 1938 i gartrefu’r menywod a weithiai yn y ffatri arfau, ond ni fynnent fyw yn ei gytiau, gan ddewis mynd adref at eu teuluoedd bob nos, ac felly roedd y gwersyll gwag yn rhydd i dderbyn carcharorion.[[cite:t5-coflein-islandfarm]]",
]
