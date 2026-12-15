"""Five-minute top-ups, batch b13b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DWBS = ("DWB", "Y Bywgraffiadur")
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_SL = ("Lewis (1849)", "Lewis (1849)")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"

# ---------- Trellech ----------
_c("f13b-conv-trellech", ("The Conversation, 2017", "The Conversation, 2017"),
   "The discovery of medieval Trellech and the plucky amateurs of archaeology (6 January 2017)",
   ("The Conversation (UK edition)", "The Conversation (argraffiad y DU)"),
   ("The search began in 2004, when the archaeology graduate Stuart Wilson set out to find the lost medieval town; in "
    "the face of scepticism from academic archaeologists he spent £32,000 of his own money to buy the land; his work "
    "has been vindicated by the discovery of a moated manor house, a round stone tower, ancillary buildings and a "
    "wealth of smaller finds including pottery of the 1200s; a town can be lost from the record because medieval Britain "
    "kept poor records outside the great centres, stonework is taken to build elsewhere, wooden buildings decay within "
    "decades, and modern ploughing destroys what lies beneath; metalwork, cooking vessels and decorated pottery point to "
    "a large settlement with a short but intensive occupation between the 12th and early 15th centuries, founded by "
    "the de Clare family as an industrial centre; most large medieval settlements are still towns, so they can be dug "
    "only piecemeal; if Trellech proves an extensive town it will be a unique site, and archaeology is key to the lives "
    "of everyday people ignored by the histories of the great.",
    "Dechreuodd y chwilio yn 2004, pan aeth Stuart Wilson, graddedig mewn archaeoleg, ati i ddod o hyd i’r dref "
    "ganoloesol goll; er gwaethaf amheuon archaeolegwyr academaidd gwariodd £32,000 o’i arian ei hun i brynu’r tir; "
    "profwyd ei waith yn gywir gan ddarganfod maenordy â ffos o’i amgylch, tŵr crwn o gerrig, adeiladau ategol a "
    "chyfoeth o ddarganfyddiadau llai gan gynnwys crochenwaith o’r 1200au; gall tref fynd ar goll o’r cofnod am mai prin "
    "oedd cofnodion yr Oesoedd Canol y tu allan i’r canolfannau mawr, am i’r meini gael eu cludo i godi mewn mannau eraill, "
    "am fod adeiladau pren yn pydru o fewn degawdau, ac am fod aredig modern yn dinistrio’r hyn sydd oddi tano; mae gwaith metel, llestri coginio a "
    "chrochenwaith addurnedig yn dangos anheddiad mawr a fu’n brysur am gyfnod byr ond dwys rhwng y 12fed ganrif a "
    "dechrau’r 15fed, a sefydlwyd gan deulu de Clare yn ganolfan diwydiant; mae’r rhan fwyaf o drefi mawr yr Oesoedd "
    "Canol yn drefi o hyd, felly dim ond fesul tipyn y gellir cloddio ynddynt; os profir bod Trellech yn dref eang bydd "
    "yn safle unigryw, ac archaeoleg yw’r allwedd i fywydau pobl gyffredin a anwybyddir gan hanesion y mawrion."),
   "https://theconversation.com/the-discovery-of-medieval-trellech-and-the-plucky-amateurs-of-archaeology-70915")
_c("f13b-lct-project", ("Lost City of Trellech", "Lost City of Trellech"), "Excavation Project",
   ("The Lost City of Trellech excavation project", "Prosiect cloddio Lost City of Trellech"),
   ("The excavation, by people of all ages, backgrounds and skills, lies along the Catbrook road south of the present "
    "village; this part of Trellech began around 1250 and lasted in part until the mid 1600s; a manor house with two "
    "halls and a courtyard enclosed by curtain walls and a massive round tower six metres across; rooms with a "
    "fireplace and chimney stack and one with a central fireplace; a well in the courtyard held a nearly complete "
    "medieval pot, metalwork, wooden objects and parts of leather shoes; parts of at least five other buildings and a "
    "possible horse pond; the buildings seem to date from about 1300, when the town was reorganised and built in stone "
    "after attacks by English and Welsh forces in the previous decade; evidence of the earlier town below, and "
    "occupation may have begun 100 years before; by 1400 some buildings were in ruin and by 1650 the last were "
    "abandoned; digging on a nearby field began in 2002 and on this site in 2005.",
    "Mae’r cloddio, gan bobl o bob oed, cefndir a dawn, ar hyd ffordd Catbrook i’r de o’r pentref presennol; dechreuodd "
    "y rhan hon o Drellech tua 1250 a pharhaodd yn rhannol hyd ganol y 1600au; maenordy â dwy neuadd a chwrt wedi’i "
    "gau gan furiau llen, a thŵr crwn anferth chwe metr ar draws; ystafelloedd ag aelwyd a simnai ac un ag aelwyd yn y "
    "canol; daliai ffynnon yn y cwrt grochan canoloesol bron yn gyfan, gwaith metel, gwrthrychau pren a darnau o "
    "esgidiau lledr; rhannau o o leiaf bum adeilad arall a phwll ceffylau posibl; ymddengys fod yr adeiladau’n dyddio o "
    "tua 1300, pan ad-drefnwyd y dref a’i chodi mewn carreg wedi ymosodiadau gan luoedd Seisnig a Chymreig yn y degawd "
    "cynt; olion y dref gynharach oddi tanynt, a gall yr anheddu fod wedi dechrau gan mlynedd ynghynt; erbyn 1400 roedd "
    "rhai adeiladau’n adfeilion ac erbyn 1650 roedd yr olaf wedi’u gadael; dechreuodd y cloddio ar gae cyfagos yn 2002 "
    "ac ar y safle hwn yn 2005."),
   "https://www.lostcityoftrellech.org/excavation-project.html")

# ---------- Blackwood ----------
_c("f13b-bom-moggridge", ("Bradford on Avon Museum", "Amgueddfa Bradford on Avon"),
   "Bradford People: John Hodder Moggridge (9 August 2012)",
   ("Bradford on Avon Museum", "Amgueddfa Bradford on Avon"),
   ("John Hodder Moggridge (1771–1834), born in Bradford on Avon, son of a clothier; with Thomas Joyce at Avoncliff "
    "Mill in the early 1790s he built what is now Ancliff Square, probably to house their workers; Sheriff of "
    "Gloucestershire in 1809; he sold up in 1812 and moved to South Wales, where he lived for the rest of his life; he "
    "is mainly known for his work to improve the lot of the working class in the South Wales Coalfield by his "
    "campaigning, by founding the towns of Blackwood and Ynysddu in Monmouthshire to provide better living conditions "
    "for poor workers, and by standing for Parliament; he loved natural history and geology, an interest his children "
    "and grandchildren shared.",
    "John Hodder Moggridge (1771–1834), a anwyd yn Bradford on Avon, mab i ddilledydd; gyda Thomas Joyce ym Melin "
    "Avoncliff ar ddechrau’r 1790au cododd yr hyn a elwir heddiw yn Ancliff Square, i gartrefu eu gweithwyr yn ôl pob "
    "tebyg; Siryf Swydd Gaerloyw yn 1809; gwerthodd ei ystad yn 1812 a symud i’r De, lle bu fyw weddill ei oes; fe’i "
    "cofir yn bennaf am ei waith i wella byd y dosbarth gweithiol ym maes glo’r De drwy ymgyrchu, drwy sefydlu trefi "
    "Coed-duon ac Ynys-ddu yn Sir Fynwy i roi gwell amodau byw i weithwyr tlawd, a thrwy sefyll am y Senedd; carai "
    "fyd natur a daeareg, diddordeb a rannai ei blant a’i wyrion."),
   "https://www.bradfordonavonmuseum.co.uk/?p=5258")
_c("f13b-dwb-frost", _DWBS, "FROST, JOHN (1784–1877), Chartist", _DWB,
   ("The arrest of the Chartist Henry Vincent on 7 May 1839 and his confinement in Monmouth gaol stirred the miners and "
    "ironworkers of Monmouthshire, and despite Frost’s counsels of moderation the movement there got out of hand; "
    "at a secret meeting at the Coach and Horses Inn in Blackwood in early November 1839 it was decided to hold a "
    "great demonstration at Newport in the early hours of Monday morning, by three contingents, one led by Frost from "
    "Blackwood, one under Zephaniah Williams from Ebbw Vale and one from Pontypool under William Jones; the tempestuous "
    "night caused their plans to miscarry, and in front of the Westgate Hotel they were fired on by troops placed there "
    "half an hour before; the sentence passed on Frost, Williams and Jones in January 1840 was changed to "
    "transportation for life; Frost earned his living in Van Diemen’s Land as a schoolmaster, was conditionally pardoned "
    "in July 1854, given an unconditional pardon in May 1856, came home in July, and lived at Stapleton near Bristol "
    "until his death on 27 July 1877, in his ninety-third year.",
    "Cynhyrfodd arestio’r Siartydd Henry Vincent ar 7 Mai 1839 a’i garcharu yn Nhrefynwy lowyr a gweithwyr haearn Sir "
    "Fynwy, ac er gwaethaf cyngor Frost i gymedroli aeth y mudiad yno y tu hwnt i reolaeth; "
    "mewn cyfarfod cudd yn nhafarn y Coach and Horses yng Nghoed-duon ddechrau Tachwedd 1839 penderfynwyd cynnal "
    "gwrthdystiad mawr yng Nghasnewydd yn oriau mân fore Llun, gan dair mintai, un dan Frost o Goed-duon, un dan "
    "Zephaniah Williams o Lynebwy ac un o Bont-y-pŵl dan William Jones; aeth eu cynlluniau ar chwâl oherwydd y noson "
    "dymhestlog, ac o flaen Gwesty’r Westgate taniodd milwyr a osodwyd yno hanner awr ynghynt arnynt; newidiwyd y "
    "ddedfryd ar Frost, Williams a Jones yn Ionawr 1840 i alltudiaeth am oes; enillodd Frost ei fywoliaeth yn Van "
    "Diemen’s Land fel ysgolfeistr, cafodd bardwn amodol yng Ngorffennaf 1854 a phardwn llawn ym Mai 1856, daeth adref "
    "yng Ngorffennaf, a bu fyw yn Stapleton ger Bryste hyd ei farw ar 27 Gorffennaf 1877, yn ei drydedd "
    "flwyddyn a naw deg."),
   "https://biography.wales/article/s-FROS-JOH-1784")
_c("f13b-dwb-zephaniah", _DWBS, "WILLIAMS, ZEPHANIAH (1795–1874), Chartist", _DWB,
   ("A native of Argoed, Bedwellty; he became a master-collier at Blaina and kept the Royal Oak Inn there; the local "
    "Working Men’s Association met at his house, and he became an active Chartist leader; for the march on Newport on "
    "the night of 3 November 1839 he led the contingent which met near Nant-y-glo; his sentence was changed to "
    "transportation for life; in Tasmania he obtained a ticket of leave, discovered coal on the island and in time "
    "made a considerable fortune; his wife Joan and daughter Rhoda joined him in 1854; he died at Launceston on "
    "8 May 1874; his son Llewellyn Williams (1822–1872), who stayed in Wales, won fame as a harpist, known as "
    "‘Pencerdd y De’.",
    "Brodor o Argoed, Bedwellte; daeth yn feistr-löwr ym Mlaenau Gwent a chadw tafarn y Royal Oak yno; cyfarfu "
    "Cymdeithas y Gweithwyr leol yn ei dŷ, a daeth yn arweinydd Siartaidd blaenllaw; ar gyfer yr orymdaith ar "
    "Gasnewydd nos 3 Tachwedd 1839 arweiniodd y fintai a gyfarfu ger Nant-y-glo; newidiwyd ei ddedfryd i alltudiaeth am "
    "oes; yn Nhasmania cafodd drwydded i fyw’n rhydd, darganfu lo ar yr ynys a gwneud ffortiwn sylweddol ymhen amser; "
    "ymunodd ei wraig Joan a’i ferch Rhoda ag ef yn 1854; bu farw yn Launceston ar 8 Mai 1874; enillodd ei fab "
    "Llewellyn Williams (1822–1872), a arhosodd yng Nghymru, glod fel telynor, a’i alw’n ‘Pencerdd y De’."),
   "https://biography.wales/article/s-WILL-ZEP-1795")

# ---------- Neil Kinnock ----------
_c("f13b-hansard-kinnock", ("Hansard", "Hansard"), "Mr Neil Kinnock (Hansard 1803–2005, People)",
   ("UK Parliament, Historic Hansard", "Senedd y DU, Hansard Hanesyddol"),
   ("Born 28 March 1942; Member for Bedwellty from 18 June 1970 to 9 June 1983 and for Islwyn from 9 June 1983 to "
    "20 January 1995; a parliamentary private secretary 1974–1975; Leader of the Opposition 1983–1992; in the Lords as Baron Kinnock of Bedwellty; 4,771 recorded "
    "contributions in the Commons, the first on 9 July 1970 (Regional Planning) and the last on 12 May 1994, the "
    "tributes to Mr John Smith.",
    "Ganed 28 Mawrth 1942; Aelod dros Fedwellte o 18 Mehefin 1970 hyd 9 Mehefin 1983 a thros Islwyn o 9 Mehefin 1983 "
    "hyd 20 Ionawr 1995; ysgrifennydd seneddol preifat 1974–1975; Arweinydd yr Wrthblaid 1983–1992; yn Nhŷ’r Arglwyddi yn Farwn Kinnock o Fedwellte; 4,771 o "
    "gyfraniadau cofnodedig yn Nhŷ’r Cyffredin, y cyntaf ar 9 Gorffennaf 1970 (Cynllunio Rhanbarthol) a’r olaf ar "
    "12 Mai 1994, y teyrngedau i Mr John Smith."),
   "https://api.parliament.uk/historic-hansard/people/mr-neil-kinnock")
_c("f13b-hansard-smith", ("Hansard, 1994", "Hansard, 1994"), "Mr. John Smith (Tributes), House of Commons, 12 May 1994",
   ("UK Parliament, Historic Hansard", "Senedd y DU, Hansard Hanesyddol"),
   ("Mr Neil Kinnock (Islwyn): that morning he had been grieving for his mother-in-law, who had died suddenly the night "
    "before, when he heard that John was dead, and he was desolated; John Smith would be mourned across the movement he "
    "led ‘with distinction for all too short a time’; the nation knew that his abilities and fierce sense of social justice carried the force of integrity; ‘He held conviction without obsession; his principles were for "
    "application, not for decoration; and his superb intelligence was for practical use, not for adornment’; the "
    "attribute that glowed most was his humour; he ended with lines of Shelley and ‘We will long remember him; we will "
    "always be grateful for the joyful privilege of knowing John Smith.’",
    "Mr Neil Kinnock (Islwyn): y bore hwnnw roedd yn galaru am ei fam-yng-nghyfraith, a fuasai farw’n sydyn y noson "
    "cynt, pan glywodd fod John wedi marw, ac roedd yn drallodus; byddai galar am John Smith drwy’r mudiad a arweiniodd "
    "‘with distinction for all too short a time’; gwyddai’r genedl fod ei alluoedd a’i ymdeimlad ffyrnig o gyfiawnder "
    "cymdeithasol yn dwyn grym uniondeb; ‘He held conviction without obsession; his principles were for application, "
    "not for decoration; and his superb intelligence was for practical use, not for adornment’; ei hiwmor "
    "oedd y rhinwedd a ddisgleiriai fwyaf; gorffennodd â llinellau Shelley ac ‘We will long remember him; we will "
    "always be grateful for the joyful privilege of knowing John Smith.’"),
   "https://api.parliament.uk/historic-hansard/commons/1994/may/12/mr-john-smith-tributes")
_c("f13b-uea-kinnock", ("Kassim, UEA", "Kassim, UEA"),
   "The Kinnock reforms in perspective: why reforming the Commission is an heroic, but thankless task",
   ("Hussein Kassim, University of East Anglia repository (UEA ePrints)", "Hussein Kassim, storfa Prifysgol East Anglia (UEA ePrints)"),
   ("The European Commission was a latecomer to administrative reform, untouched by the management reforms of the 1980s "
    "and early 1990s; since 1999 it has adopted a far-reaching reform programme which, for its size, tasks and "
    "responsibilities, is more comprehensive and radical than that of any other administration; though externally "
    "imposed, the reform is a significant achievement of the Commission and in particular of the reform "
    "Vice-President, Neil Kinnock, all the more remarkable given the complexity of the EU and the short time in which "
    "the package was drawn up and adopted.",
    "Hwyr y daeth y Comisiwn Ewropeaidd at ddiwygio’i weinyddiaeth, heb ei gyffwrdd gan ddiwygiadau rheoli’r 1980au a "
    "dechrau’r 1990au; ers 1999 mabwysiadodd raglen ddiwygio eang sydd, o ystyried ei faint, ei dasgau a’i "
    "gyfrifoldebau, yn fwy cyflawn a radical nag un unrhyw weinyddiaeth arall; er iddo gael ei osod o’r tu allan, mae’r "
    "diwygio’n gamp sylweddol i’r Comisiwn ac yn arbennig i’r Is-lywydd dros ddiwygio, Neil Kinnock, yn fwy nodedig "
    "fyth o gofio cymhlethdod yr UE a’r amser byr y lluniwyd ac y mabwysiadwyd y pecyn ynddo."),
   "https://ueaeprints.uea.ac.uk/id/eprint/8841/")
_c("f13b-hum-kinnock", ("Humanists UK", "Humanists UK"), "The Rt. Hon. The Lord Kinnock PC (Patrons)",
   ("Humanists UK", "Humanists UK"),
   ("Born in Wales in 1942; a tutor for the Workers’ Educational Association before Parliament; an MP from 1970 to 1995 "
    "and leader of the Labour Party from 1983 to 1992; Vice-President of the European Commission 1999–2004; chair of "
    "the British Council from 2004 to 2009 and President of Cardiff University until 2009; married to Glenys Kinnock, "
    "also a Patron of Humanists UK; known for his work on human rights, equality and justice.",
    "Ganed yng Nghymru yn 1942; tiwtor i Gymdeithas Addysg y Gweithwyr cyn mynd i’r Senedd; AS o 1970 hyd 1995 ac "
    "arweinydd y Blaid Lafur o 1983 hyd 1992; Is-lywydd y Comisiwn Ewropeaidd 1999–2004; cadeirydd y Cyngor Prydeinig o "
    "2004 hyd 2009 a Llywydd Prifysgol Caerdydd hyd 2009; yn briod â Glenys Kinnock, hithau’n Noddwr Humanists UK; "
    "fe’i cofir am ei waith dros hawliau dynol, cydraddoldeb a chyfiawnder."),
   "https://humanists.uk/about/our-people/patrons/rt-hon-lord-kinnock-pc")

# ---------- Talgarth ----------
_c("f13b-cpat-talgarth", ("CPAT", "CPAT"), "Historic Settlement Survey, Brecon Beacons National Park: Talgarth",
   ("Clwyd-Powys Archaeological Trust (now Heneb)", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb erbyn hyn)"),
   ("The name, ‘the end of a ridge or hill’, appears as Talgart in 1121, Talgard after 1130 and in its present form in "
    "1203–08; a mother church, probably of a clas, and the centre of a commote and then a hundred of the same name; in "
    "the early 13th century the lordship of Blaenllynfi was carved out of the lordship of Brecon, with its caput at "
    "Castell Blaenllynfi below Bwlch, and Talgarth became its premier town; a borough first mentioned in 1286, granted "
    "a market and fair in 1291/2; in 1309 73 burgage plots, 60 occupied, and the hamlet of Niweton; the church, perhaps "
    "cruciform in the 13th century, with nave and chancel of about 1400, a 15th-century west tower and porch, a late "
    "13th-century cross-slab and fragments of the rood screen; a planned town of three streets, The Bank, Chapel Street "
    "(Back Lane) and Tower Lane, and a market place outside the west gate of the churchyard; the Tower House by the "
    "Ennig, perhaps of the 14th century, guarding the crossing, later the borough prison, perhaps built by a rising "
    "Welsh family such as Rhys ap Hywel; the bridge perhaps late medieval; The Elms of the late 16th or early 17th "
    "century, Great House of about 1750, the Radnor Arms a late medieval house; the mill of the mid-18th century; "
    "excavations of 1997–98 east of the churchyard found three phases of occupation from the late 12th to the early "
    "15th century, with crop-processing and metalworking; the open fields were Brier Common Field, Lowest Common Field "
    "and Red Common Field.",
    "Mae’r enw, ‘pen y grib neu’r bryn’, i’w weld fel Talgart yn 1121, Talgard wedi 1130 ac ar ei ffurf bresennol yn "
    "1203–08; mam-eglwys, clas yn ôl pob tebyg, a chanolfan cwmwd ac yna cantref (hundred) o’r un enw; ar ddechrau’r "
    "13eg ganrif torrwyd arglwyddiaeth Blaenllynfi o arglwyddiaeth Brycheiniog, a’i chanolfan yng Nghastell Blaenllynfi "
    "islaw’r Bwlch, a daeth Talgarth yn brif dref iddi; sonnir am fwrdeistref gyntaf yn 1286, a rhoddwyd hawl i farchnad "
    "a ffair yn 1291/2; yn 1309 73 o leiniau bwrdais, 60 ohonynt â thrigolion, a phentrefan Niweton; yr eglwys, "
    "groesffurf efallai yn y 13eg ganrif, â chorff a changell o tua 1400, tŵr gorllewinol a chyntedd o’r 15fed ganrif, "
    "slab croes o ddiwedd y 13eg ganrif a darnau o’r groglen; tref gynlluniedig o dair stryd, The Bank, Chapel Street "
    "(Back Lane) a Tower Lane, a marchnadfa y tu allan i borth gorllewinol y fynwent; y Tŵr ger yr Ennig, o’r 14eg ganrif "
    "efallai, yn gwarchod y groesfan, wedyn carchar y fwrdeistref, a godwyd efallai gan deulu Cymreig ar i fyny fel Rhys "
    "ap Hywel; y bont yn ddiweddar-ganoloesol efallai; The Elms o ddiwedd yr 16eg ganrif neu ddechrau’r 17eg, Great "
    "House o tua 1750, y Radnor Arms yn dŷ ddiwedd yr Oesoedd Canol; y felin o ganol y 18fed ganrif; cafodd cloddio "
    "1997–98 i’r dwyrain o’r fynwent dri chyfnod o anheddu o ddiwedd y 12fed ganrif hyd ddechrau’r 15fed, gyda thrin "
    "cnydau a gwaith metel; y caeau agored oedd Brier Common Field, Lowest Common Field a Red Common Field."),
   "https://heneb.org.uk/archive/cpat/ycom/bbnp/talgarth.pdf")

# ---------- Gareth Bale ----------
_c("f13b-lafc-bale", ("LAFC", "LAFC"), "Gareth Bale Announces Retirement From Professional Football (9 January 2023)",
   ("Los Angeles Football Club, LAFC Communications", "Los Angeles Football Club, Cyfathrebu LAFC"),
   ("Bale, 33, joined LAFC on 27 June 2022 after nine years with Real Madrid; a five-time UEFA Champions League "
    "winner, he won 21 trophies from 2013; with LAFC he scored the equaliser, with LAFC down a man, in the 128th minute "
    "of the 2022 MLS Cup Final against Philadelphia, sending the match to penalties, which LAFC won for the club’s first "
    "MLS Cup; for Wales he made 111 appearances from 2006; he made his professional debut at 16 with Southampton in 2006 "
    "and moved to Tottenham Hotspur in 2007, scoring 42 goals in 146 Premier League appearances from 2007 to 2013 and being named in the "
    "2011 UEFA Team of the Year; he helped lead Wales to the 2022 World Cup, their first in 64 "
    "years, and into the round of 16 of the 2020 European Championship; he captained Wales in Qatar and scored the "
    "equaliser in the 1–1 draw with the United States on 21 November; his last international match was against England "
    "on 29 November; he joined Cristiano Ronaldo as only the second player to win the PFA Player of the Year, Young "
    "Player of the Year and FWA Footballer of the Year in the same year; ‘we wish Gareth, his wife Emma, and their "
    "family nothing but the best’.",
    "Ymunodd Bale, 33, â LAFC ar 27 Mehefin 2022 wedi naw mlynedd gyda Real Madrid; enillodd Gynghrair y Pencampwyr "
    "UEFA bum gwaith, ac 21 o dlysau o 2013 ymlaen; gyda LAFC sgoriodd y gôl i unioni’r sgôr, a LAFC ddyn yn brin, yn "
    "y 128fed munud o Rownd Derfynol Cwpan MLS 2022 yn erbyn Philadelphia, gan anfon y gêm i giciau o’r smotyn, a "
    "enillodd LAFC am Gwpan MLS cyntaf y clwb; i Gymru chwaraeodd 111 o weithiau o 2006 ymlaen; chwaraeodd yn broffesiynol gyntaf yn 16 oed gyda Southampton yn "
    "2006 a symud i Tottenham Hotspur yn 2007, gan sgorio 42 gôl mewn 146 o gemau’r Uwch Gynghrair o 2007 hyd 2013 a’i enwi yn Nhîm y "
    "Flwyddyn UEFA 2011; helpodd i arwain Cymru i "
    "Gwpan y Byd 2022, y cyntaf ers 64 mlynedd, ac i rownd yr 16 olaf ym Mhencampwriaeth Ewrop 2020; bu’n gapten ar "
    "Gymru yn Qatar a sgoriodd y gôl i unioni yn y gêm gyfartal 1–1 â’r Unol Daleithiau ar 21 Tachwedd; ei gêm "
    "ryngwladol olaf oedd yn erbyn Lloegr ar 29 Tachwedd; ymunodd â Cristiano Ronaldo yn ddim ond yr ail chwaraewr i "
    "ennill Chwaraewr y Flwyddyn y PFA, Chwaraewr Ifanc y Flwyddyn a Phêl-droediwr y Flwyddyn yr FWA yn yr un flwyddyn; "
    "‘dymunwn y gorau i Gareth, ei wraig Emma a’u teulu’."),
   "https://lafc.com/news/gareth-bale-announces-retirement-from-professional-football")
_c("f13b-mls-bale", ("MLSsoccer.com", "MLSsoccer.com"), "Gareth Bale: Relive his legendary final club goal at MLS Cup 2022",
   ("MLSsoccer staff, Major League Soccer", "Staff MLSsoccer, Major League Soccer"),
   ("He announced his retirement on a Monday after an 18-year career; he scored 186 club goals in 554 games, mostly "
    "with Tottenham Hotspur and Real Madrid; he had a knack for stepping up in the biggest moments, including the "
    "128th-minute header in extra time of MLS Cup 2022 against the Philadelphia Union, which sent arguably the league’s "
    "greatest game to a shootout won by LAFC for their first league title; his last games were with Wales at the 2022 "
    "World Cup, where he scored against the United States in the 1–1 opening draw; Bale got the Hollywood ending to his club career that most athletes "
    "can only dream of.",
    "Cyhoeddodd ei ymddeoliad ar ddydd Llun wedi gyrfa o 18 mlynedd; sgoriodd 186 o goliau i’w glybiau mewn 554 o "
    "gemau, gyda Tottenham Hotspur a Real Madrid gan mwyaf; roedd ganddo’r ddawn i godi i’r achlysur yn y munudau "
    "mwyaf, gan gynnwys y peniad yn y 128fed munud yn amser ychwanegol Cwpan MLS 2022 yn erbyn y Philadelphia Union, a "
    "anfonodd yr hyn a all fod yn gêm orau’r gynghrair i giciau o’r smotyn a enillwyd gan LAFC am eu teitl cyntaf; ei "
    "gemau olaf oedd gyda Chymru yng Nghwpan y Byd 2022, lle sgoriodd yn erbyn yr Unol Daleithiau yn y gêm agoriadol "
    "gyfartal 1–1; cafodd Bale ddiweddglo Hollywood i’w yrfa clwb na all y rhan fwyaf o athletwyr ond breuddwydio "
    "amdano."),
   "https://www.mlssoccer.com/news/gareth-bale-re-live-his-legendary-final-club-goal-at-mls-cup-2022")

# ---------- Meurig ----------
_ASSER = ("Asser, Life of King Alfred", "Asser, Buchedd y Brenin Alfred")
_ASSER_BY = ("translated by Albert S. Cook (Boston: Ginn, 1906); Internet Archive",
             "cyfieithiad Albert S. Cook (Boston: Ginn, 1906); Internet Archive")
_c("f13b-asser-14", _ASSER, "Asser’s Life of King Alfred, chapter 14, ‘Offa and Eadburh’", _ASSER_BY,
   ("‘There was in Mercia in recent times a certain valiant king, who was dreaded by all the neighboring kings and "
    "states. His name was Offa, and it was he who had the great dike made from sea to sea between Wales and Mercia.’ "
    "Cook’s note: Offa’s Dike, which extended from the mouth of the Dee to that of the Severn.",
    "‘Bu ym Mersia yn ddiweddar frenin dewr a ofnid gan yr holl frenhinoedd a’r gwladwriaethau cyfagos. Offa oedd ei "
    "enw, ac ef a barodd wneud y clawdd mawr o fôr i fôr rhwng Cymru a Mersia.’ Nodyn Cook: Clawdd Offa, a ymestynnai "
    "o aber Dyfrdwy i aber Hafren."),
   "https://archive.org/details/asserslifeofking00asseiala")
_c("f13b-asser-79", _ASSER, "Asser’s Life of King Alfred, chapters 79–80", _ASSER_BY,
   ("Asser came to Wessex ‘out of the furthest coasts of Western Wales’ and first met Alfred at the royal vill of Dene "
    "in Sussex; Alfred asked him to leave all he had on the northern and western side of the Severn and promised him "
    "more than its worth; Asser names ‘Archbishop Nobis, my relative’ of St Davids; in chapter 80 ‘all the countries "
    "in South Wales belonged to King Alfred’, and the kings of Dyfed, Glywysing, Gwent and Brycheiniog sought his "
    "lordship.",
    "Daeth Asser i Wessex ‘o eithaf glannau Gorllewin Cymru’ a chyfarfod ag Alffred gyntaf yn llys brenhinol Dene yn "
    "Sussex; gofynnodd Alffred iddo adael y cyfan a feddai ar ochr ogleddol a gorllewinol Hafren gan addo mwy na’i werth "
    "iddo; enwa Asser ‘yr Archesgob Nobis, fy ngherant’ o Dyddewi; ym mhennod 80 ‘perthynai holl wledydd y De i’r Brenin "
    "Alffred’, a cheisiodd brenhinoedd Dyfed, Glywysing, Gwent a Brycheiniog ei arglwyddiaeth."),
   "https://archive.org/details/asserslifeofking00asseiala")

# ---------- Penrhyndeudraeth ----------
_c("f13b-lewis-traethau", _SL, "Llanvihangel-y-Traethau (Llanvihangel – Llanvillo)", _LEWIS,
   ("The parish, on the Traeth Bach, the estuary of the Dwyryd, includes on the north side a tract called "
    "Penrhyn-Deudraeth, ‘very thickly inhabited’; in 1073 at Bron-yr-Erw, on the point of land between the estuaries of "
    "the Traeth Bach and Traeth Mawr, a battle was fought between Trahaearn ap Caradog, prince of North Wales, and "
    "Gruffudd ap Cynan, who had come from Anglesey and was forced to return there; the road from Harlech over the sands "
    "to Tremadog passes near the village; an act of 1806 inclosed the common and waste, 1,365 acres being allotted to "
    "the parish, of 6,000 to 7,000 acres in all; small lakes, the largest Llyn y Fedw and Llyn Eiddaw; in the "
    "churchyard a stone, six feet high, inscribed ‘Hic est sepulcrum Wleder matris Odelev, qui primum edificavit hanc "
    "ecclesiam, in tempore Wini regis’; in Penrhyn-Deudraeth is said to have stood a castle of one of the sons of Owain "
    "Gwynedd; Humphrey Humphreys, bishop of Bangor 1689–1701 and then of Hereford, was born at Hendre Isaf in the parish.",
    "Mae’r plwyf, ar y Traeth Bach, aber y Ddwyryd, yn cynnwys ar yr ochr ogleddol dir a elwir Penrhyndeudraeth, ‘very "
    "thickly inhabited’; yn 1073 ym Mron-yr-Erw, ar y penrhyn rhwng aberoedd y Traeth Bach a’r Traeth Mawr, ymladdwyd "
    "brwydr rhwng Trahaearn ap Caradog, tywysog Gwynedd, a Gruffudd ap Cynan, a ddaethai o Fôn ac a orfodwyd i "
    "ddychwelyd yno; mae’r ffordd o Harlech dros y traethau i Dremadog yn mynd heibio i’r pentref; caeodd deddf 1806 y "
    "comin a’r tir diffaith, a rhoi 1,365 erw i’r plwyf, sydd rhwng 6,000 a 7,000 erw i gyd; llynnoedd bychain, y mwyaf "
    "Llyn y Fedw a Llyn Eiddaw; yn y fynwent mae carreg chwe throedfedd o uchder ac arni ‘Hic est sepulcrum Wleder "
    "matris Odelev, qui primum edificavit hanc ecclesiam, in tempore Wini regis’; dywedir i gastell un o feibion Owain "
    "Gwynedd sefyll ym Mhenrhyndeudraeth; ganed Humphrey Humphreys, esgob Bangor 1689–1701 ac wedyn Henffordd, yn Hendre "
    "Isaf yn y plwyf."),
   _BHO + "pp129-147")
_c("f13b-dwb-humphreys", _DWBS, "HUMPHREYS, HUMPHREY (1648–1712), bishop", _DWB,
   ("Born 24 November 1648, eldest son of Richard Humphreys of Hendre, Penrhyndeudraeth; educated at Oswestry and "
    "Bangor and at Jesus College, Oxford; on the day of his ordination in 1670 he was made rector of Llanfrothen; dean "
    "of Bangor 1680, bishop of Bangor 1689, translated against his will to Hereford in 1701, where he died on "
    "20 November 1712; as dean he improved the organisation of the diocese and rebuilt the deanery; in 1690 he issued "
    "visitation queries in Welsh; the leading supporter of the S.P.C.K. in North Wales, and in a letter he urged the clergy to hold monthly meetings and be ‘wholesome examples and patterns to the flock of Christ’; Thomas Hearne said he was "
    "reckoned next to Edward Lhuyd for knowledge of the British language, and Lhuyd called him ‘incomparably the best "
    "skill’d in our Antiquities of any person in Wales’; Edward Morris and Owen Gruffydd wrote cywyddau in his honour, "
    "and Ellis Wynne and Samuel Williams dedicated their works to him.",
    "Ganed 24 Tachwedd 1648, mab hynaf Richard Humphreys o’r Hendre, Penrhyndeudraeth; fe’i haddysgwyd yng Nghroesoswallt "
    "a Bangor ac yng Ngholeg Iesu, Rhydychen; ar ddiwrnod ei ordeinio yn 1670 fe’i gwnaed yn rheithor Llanfrothen; "
    "deon Bangor 1680, esgob Bangor 1689, a’i symud yn groes i’w ewyllys i Henffordd yn 1701, lle bu farw ar 20 Tachwedd "
    "1712; fel deon gwellodd drefn yr esgobaeth ac ailgodi’r ddeoniaeth; yn 1690 anfonodd ymholiadau ymweliad yn "
    "Gymraeg; prif gefnogwr yr S.P.C.K. yn y Gogledd, ac mewn llythyr anogodd y clerigwyr i gyfarfod bob mis a bod yn esiamplau iachus i braidd Crist; dywedodd Thomas Hearne y’i cyfrifid yn nesaf at Edward Lhuyd am "
    "wybodaeth o’r iaith Frythoneg, a galwodd Lhuyd ef y mwyaf hyddysg o neb yng Nghymru yn ein hynafiaethau; canodd "
    "Edward Morris ac Owen Gruffydd gywyddau iddo, a chyflwynodd Ellis Wynne a Samuel Williams eu gweithiau iddo."),
   "https://biography.wales/article/s-HUMP-HUM-1648")

# ---------- The world trail ----------
_c("f13b-dwb-mjrhys", _DWBS, "RHYS, MORGAN JOHN (1760–1804), Baptist minister and champion of liberty", _DWB,
   ("Born 8 December 1760 at Graddfa near Llanbradach; minister at Pen-y-garn near Pontypool 1787–1791; in February "
    "1793 he began Y Cylchgrawn Cymraeg, a platform against the slave trade and for Sunday schools and day schools; "
    "he was the first to advocate a system of Sunday schools in Wales, and the teaching of English in day schools through the mother tongue; he landed at New York on 12 October 1794 and "
    "preached across the states on peace, the abolition of slavery and religious and political freedom; he founded a "
    "Welsh Emigration Society and in 1798 bought a large tract in the Alleghany mountains which he named Cambria, and "
    "on it founded a town called Beulah, bringing many Welsh immigrants there, building houses, preaching, publishing "
    "a newspaper, The Western Sky, and establishing a library; he died at Somerset, Pennsylvania, on 7 September 1804; "
    "his writings show a consuming love of liberty and of the weak and oppressed.",
    "Ganed 8 Rhagfyr 1760 yn y Graddfa ger Llanbradach; gweinidog ym Mhen-y-garn ger Pont-y-pŵl 1787–1791; ym Mawrth "
    "1793 dechreuodd Y Cylchgrawn Cymraeg, llwyfan yn erbyn y fasnach gaethweision a thros ysgolion Sul ac ysgolion "
    "dyddiol; ef oedd y cyntaf i alw am gyfundrefn o ysgolion Sul yng Nghymru, a dysgu Saesneg yn yr ysgolion dyddiol drwy’r famiaith; glaniodd yn Efrog Newydd ar 12 Hydref "
    "1794 a phregethu ar draws y taleithiau ar heddwch, diddymu caethwasiaeth a rhyddid crefyddol a gwleidyddol; "
    "sefydlodd Gymdeithas Ymfudo Gymreig ac yn 1798 prynodd ddarn mawr o dir ym mynyddoedd Alleghany a’i alw’n Cambria, "
    "a sefydlu arno dref o’r enw Beulah, gan ddod â llawer o ymfudwyr o Gymru yno, codi tai, pregethu, cyhoeddi "
    "newyddiadur, The Western Sky, a sefydlu llyfrgell; bu farw yn Somerset, Pennsylvania, ar 7 Medi 1804; mae ei "
    "ysgrifau’n dangos cariad angerddol at ryddid ac at y gwan a’r gorthrymedig."),
   "https://biography.wales/article/s-RHYS-JOH-1760")
_c("f13b-dwb-jhughes", _DWBS, "HUGHES, JOHN (1814–1889), industrialist, founder of Hughesovka", _DWB,
   ("Born at Merthyr Tydfil and trained at the Cyfarthfa ironworks; after Ebbw Vale and Newport he managed the Millwall "
    "iron works in London, and won a name as far as Russia for improved methods of making steel; Russia lacked railways and "
    "had to import iron and steel from Merthyr and Dowlais at great expense; invited to set up works there, he journeyed "
    "through the land and chose a lonely spot on the steppes of the Donetz basin, some distance from the iron-ore mines of Krivoi Rog and the port of Taganrog, formed the New Russia Company in 1869, "
    "and within a few years a large town was built for the workmen, called Hughesoffka after him; he brought many "
    "ironworkers from Merthyr, Dowlais and Rhymney; the works became the centre of the great industrial district of "
    "the Don basin; after his death in 1889 his four sons carried on the work; the company ended in 1917 and the town "
    "was later renamed Stalino.",
    "Ganed ym Merthyr Tudful a’i hyfforddi yng ngwaith haearn Cyfarthfa; wedi Glynebwy a Chasnewydd bu’n rheoli gwaith "
    "haearn Millwall yn Llundain, ac ennill enw hyd Rwsia am ddulliau gwell o wneud dur; nid oedd gan Rwsia reilffyrdd, a rhaid oedd mewnforio haearn a dur o Ferthyr a Dowlais am bris mawr; fe’i gwahoddwyd i sefydlu "
    "gwaith yno, teithiodd drwy’r wlad a dewisodd fan unig ar baith basn y Donets, beth pellter o fwyngloddiau haearn Krivoi Rog a phorthladd Taganrog, ffurfiodd y New Russia Company yn 1869, ac ymhen ychydig "
    "flynyddoedd codwyd tref fawr i’r gweithwyr, a’i galw’n Hughesoffka ar ei ôl; daeth â llawer o weithwyr haearn o "
    "Ferthyr, Dowlais a Rhymni; daeth y gwaith yn ganolfan i ardal ddiwydiannol fawr basn y Don; wedi ei farw yn 1889 "
    "parhaodd ei bedwar mab â’r gwaith; daeth y cwmni i ben yn 1917 ac ailenwyd y dref yn ddiweddarach yn Stalino."),
   "https://biography.wales/article/s-HUGH-JOH-1814")
_c("f13b-dwb-gwilymdavies", _DWBS, "DAVIES, GWILYM (1879–1955), Baptist minister and pioneer of international understanding", _DWB,
   ("Born 24 March 1879 at Cwmfelin, Bedlinog; minister at Broad Haven, Carmarthen, Abergavenny and Llandrindod; in "
    "1922 he left the ministry for the cause of international peace and with David Davies created the Welsh council of "
    "the League of Nations Union at Aberystwyth, its director 1922–45; conferences on international education were "
    "held each year at Gregynog from 1922 to 1939; during the Second World War his draft of a model constitution for an "
    "international education organisation greatly influenced the creation of UNESCO; he is best remembered for "
    "beginning in 1922 the peace message of the youth of Wales to the youth of the world, now broadcast every year on "
    "18 May; by chance he became the first person to broadcast in Welsh, on St David’s Day 1923; CBE 1948.",
    "Ganed 24 Mawrth 1879 yng Nghwmfelin, Bedlinog; gweinidog yn Broad Haven, Caerfyrddin, y Fenni a Llandrindod; yn "
    "1922 gadawodd y weinidogaeth er mwyn heddwch rhyngwladol a chyda David Davies creodd Gyngor Cymreig Undeb Cynghrair "
    "y Cenhedloedd yn Aberystwyth, a bu’n gyfarwyddwr arno 1922–45; cynhaliwyd cynadleddau ar addysg ryngwladol bob "
    "blwyddyn yng Ngregynog o 1922 hyd 1939; yn yr Ail Ryfel Byd dylanwadodd ei ddrafft o gyfansoddiad i fudiad addysg "
    "rhyngwladol yn fawr ar greu UNESCO; fe’i cofir orau am ddechrau yn 1922 neges heddwch ieuenctid Cymru i ieuenctid y "
    "byd, a ddarlledir bob blwyddyn ar 18 Mai; ar ddamwain ef oedd y cyntaf i ddarlledu yn Gymraeg, ar Ddydd Gŵyl Dewi "
    "1923; CBE 1948."),
   "https://biography.wales/article/s2-DAVI-GWI-1879")

# ---------- Ystrad Clud ----------
_c("f13b-au-strat", ("Annals of Ulster", "Blwyddnodion Ulster"), "The Annals of Ulster, years 870, 871, 872 and 975",
   ("Corpus of Electronic Texts (CELT), University College Cork", "Corpus of Electronic Texts (CELT), Coleg Prifysgol Corc"),
   ("U870.6: ‘The siege of Ail Cluaithe by the Norsemen: Amlaíb and Ímar, two kings of the Norsemen, laid siege to the "
    "fortress and at the end of four months they destroyed and plundered it.’ U871.2: ‘Amlaíb and Ímar returned to Áth "
    "Cliath from Alba with two hundred ships, bringing away with them in captivity to Ireland a great prey of Angles and "
    "Britons and Picts.’ U872.5: ‘Artgal, king of the Britons of Strathclyde, was killed at the instigation of "
    "Constantine son of Cinaed.’ U975.2: ‘Domnall son of Eógan, king of the Britons, died on pilgrimage.’",
    "U870.6: ‘Gwarchae Ail Cluaithe gan y Llychlynwyr: gwarchaeodd Amlaíb ac Ímar, dau frenin y Llychlynwyr, ar y gaer "
    "ac ymhen pedwar mis ei dinistrio a’i hysbeilio.’ U871.2: ‘Dychwelodd Amlaíb ac Ímar i Áth Cliath o Alba gyda dau "
    "gant o longau, gan ddwyn i Iwerddon yn gaethion ysbail fawr o Eingl a Brythoniaid a Phictiaid.’ U872.5: ‘Lladdwyd "
    "Artgal, brenin Brythoniaid Ystrad Clud, ar anogaeth Custennin fab Cinaed.’ U975.2: ‘Bu farw Domnall fab Eógan, "
    "brenin y Brythoniaid, ar bererindod.’"),
   "https://celt.ucc.ie/published/T100001A/text440.html")
_c("f13b-ac-strat", ("Annales Cambriae", "Annales Cambriae"),
   "Annales Cambriae (Annals of Wales), the years 750, 760, 870, 928 and 946",
   ("The Harleian manuscript text with the later versions’ additions; Internet Medieval Sourcebook, Fordham University (Paul Halsall, 1998)",
    "Testun llawysgrif Harley gydag ychwanegiadau’r fersiynau diweddarach; Internet Medieval Sourcebook, Prifysgol Fordham (Paul Halsall, 1998)"),
   ("750: ‘Battle between the Picts and the Britons, that is the battle of Mocetauc. And their king Talorgan is killed "
    "by the Britons.’ 760: ‘A battle between the Britons and the Saxons, that is the battle of Hereford, and Dyfnwal son "
    "of Tewdwr dies.’ 870: ‘The fortress of Alt Clud was broken by the gentiles.’ 928: ‘Hywel journeyed to Rome.’ 946: "
    "‘Strathclyde was laid waste by the Saxons.’",
    "750: ‘Brwydr rhwng y Pictiaid a’r Brythoniaid, sef brwydr Mocetauc. A lladdwyd eu brenin Talorgan gan y "
    "Brythoniaid.’ 760: ‘Brwydr rhwng y Brythoniaid a’r Saeson, sef brwydr Henffordd, a bu farw Dyfnwal fab Tewdwr.’ "
    "870: ‘Torrwyd caer Alclud gan y cenhedloedd.’ 928: ‘Aeth Hywel i Rufain.’ 946: ‘Anrheithiwyd Ystrad Clud gan y "
    "Saeson.’"),
   "https://sourcebooks.web.fordham.edu/source/annalescambriae.asp")

# ---------- Jesus College 20 ----------
_c("f13b-mj-j20", ("Jesus College MS 20, the Welsh text", "Llawysgrif Coleg Iesu 20, y testun Cymraeg"),
   "Welsh Genealogies from Jesus College MS 20",
   ("The Middle Welsh text, transcribed on the Celtic Literature Collective (Mary Jones)",
    "Y testun Cymraeg Canol, a drawsgrifiwyd ar y Celtic Literature Collective (Mary Jones)"),
   ("‘Llyma r mod y treythir o ach kynawc sant’: the descent of Cynog son of Brychan, whose mother Marchell was "
    "daughter of Tewdrig; then the sons and daughters of Brychan, among them Gwladus, mother of Saint Cadog; Meleri, "
    "wife of Ceredig and mother of Sant, father of Dewi; ‘Gwen verch vrachan yn talgard’; Tudful ‘ym merthyr’; Tybie in Ystrad Tywi; Cledai in Emlyn; and among the sons Dingad at Llanymddyfri, Berwin in Cornwall, Rhun in Manaw, and Rheidiog in France, at a place called Tymbreidiog after his name; Drynwin daughter of Brychan was mother of Urien, father of Owain and Morfudd; the descent of Cadog from "
    "Gwynllyw, carried back to Macsen Wledig, ‘brenhin y brytanyeit’ and then emperor in Rome, whose wife Elen won the "
    "Cross in Jerusalem and brought part of it to Constantinople and sent another part to the Britons; the descent of "
    "Cunedda and his family, with Meirion in Meirionnydd, Dunod in Dunoding, Ceredig in Ceredigion and Edern in Edeirnion, their "
    "mother Gwawl daughter of Coel Hen; the line of Brycheiniog; and the descent of Morgan ab Owain, with ‘O enw "
    "Morgant vchot y gelwir Morganwc’, from the name of Morgan above is Morgannwg called, while others say it is from "
    "the name of Mochteyrn.",
    "‘Llyma r mod y treythir o ach kynawc sant’: ach Cynog fab Brychan, yr oedd ei fam Marchell yn ferch i Dewdrig; yna "
    "meibion a merched Brychan, yn eu plith Gwladus, mam Cadog Sant; Meleri, gwraig Ceredig a mam Sant, tad Dewi; "
    "‘Gwen verch vrachan yn talgard’; Tudful ‘ym merthyr’; Tybie yn Ystrad Tywi; Cledai yn Emlyn; ac ymhlith y meibion Dingad yn Llanymddyfri, Berwin yng Nghernyw, Rhun ym Manaw, a Rheidiog yn Ffrainc, mewn lle a elwir Tymbreidiog o’i enw; Drynwin ferch Brychan oedd mam Urien, tad Owain a Morfudd; ach Cadog o Wynllyw, yn ôl hyd Facsen Wledig, ‘brenhin y brytanyeit’ ac wedyn "
    "ymerawdwr yn Rhufain, y bu i’w wraig Elen ennill y Groes yng Nghaersalem a dwyn rhan ohoni i Gaergystennin ac "
    "anfon rhan arall i’r Brytaniaid; ach Cunedda a’i feibion, gyda Meirion ym Meirionnydd, Dunod yn Nunoding, Ceredig yng "
    "Ngheredigion ac Edern yn Edeirnion, a’u mam Gwawl ferch Coel Hen; llinach Brycheiniog; ac ach Morgan ab Owain, gyda "
    "‘O enw Morgant vchot y gelwir Morganwc’, tra dywed eraill mai o enw Mochteyrn y daw."),
   "https://www.maryjones.us/ctexts/jesus20gen.html", lang="cy")

# ---------- Holyhead ----------
_c("f13b-lewis-holyhead2", _SL, "Holyhead (Heyop – Holyhead): the road, the arch and the railway", _LEWIS,
   ("Holy Island is parted from Anglesey by a narrow strait, in some parts fordable at low water; a new road under the "
    "walls of the town runs more than a mile along a lofty embankment to the pier, and beyond the swivel bridge are the "
    "engineer’s house, the custom house, the harbour master’s offices and the post office stores; the island is joined by an embankment about three-quarters of a mile long with an arch of nineteen "
    "feet in the centre; a swivel bridge over the Sound joins the pier to the land; the triumphal arch of Mona marble "
    "from the Red Wharf quarry, built by subscription of the gentry of Anglesey and opened in August 1824, carries inscriptions in Welsh and Latin; George IV’s squadron "
    "anchored in the bay on the night of 6 August 1821, and he landed the next day because of the welcome of the "
    "people, and slept at Plas Newydd, the seat of the Marquess of Anglesey; he sailed for Dublin on the 12th after a gale; in 1838 and 1839 George Stephenson surveyed a line from "
    "Chester to Holyhead, against the rival scheme for Porth Dinllaen; Admiralty surveyors in 1840 and 1843 found "
    "Holyhead the fittest port for the Dublin packets, Back and Fair writing that ‘the bay of Holyhead seems formed by nature as a place for shelter’ and that it was ‘unquestionably the most eligible harbour on the coast’; the Chester and Holyhead bill passed in 1844, the first sod was "
    "cut at Conwy on 1 March 1845, under Robert Stephenson as engineer-in-chief; the line, about 84 miles long, with "
    "nine tunnels and two tube-bridges, opened from Chester to Bangor on 1 May 1848; London to Dublin took eleven and a "
    "half hours; the plan of Mr Rendel, engineer of the Birkenhead docks, for a harbour of 316 acres, with a breakwater of 5,000 feet from Soldier’s Point and a pier of 7,500 feet, at an estimated £700,000, "
    "was adopted in April 1846, the government giving £500,000 and the company £200,000; it was to form ‘one of the most splendid refuge-harbours and packet-stations in the world’.",
    "Gwahenir Ynys Gybi oddi wrth Fôn gan gulfor, y gellir ei rydio mewn mannau ar drai; rhed ffordd newydd dan furiau’r "
    "dref am fwy na milltir ar arglawdd uchel at y pier, a thu hwnt i’r bont droi mae tŷ’r peiriannydd, y tollty, "
    "swyddfeydd meistr yr harbwr a stordai’r swyddfa bost; unir yr ynys gan arglawdd tua thri chwarter milltir o hyd a bwa pedair troedfedd ar bymtheg yn ei ganol; "
    "mae pont droi dros y Swnt yn cysylltu’r pier â’r tir; mae’r bwa buddugoliaeth o farmor Môn o chwarel Traeth Coch, a "
    "godwyd drwy danysgrifiad boneddigion Môn ac a agorwyd yn Awst 1824, yn dwyn arysgrifau yn Gymraeg a Lladin; angorodd llynges Siôr IV yn y bae nos 6 Awst 1821, "
    "a glaniodd drannoeth oherwydd croeso’r bobl, a chysgu ym Mhlas Newydd, cartref Marcwis Môn; hwyliodd am Ddulyn ar y 12fed wedi storm; yn 1838 ac 1839 arolygodd "
    "George Stephenson lein o Gaer i Gaergybi, yn erbyn y cynllun cystadleuol i Borth Dinllaen; cafodd arolygwyr y "
    "Morlys yn 1840 ac 1843 mai Caergybi oedd y porthladd gorau i longau post Dulyn, gyda Back a Fair yn ysgrifennu fod y bae fel pe bai wedi’i lunio gan natur yn lloches ac mai hwn yn ddiamau oedd yr harbwr mwyaf cymwys ar yr arfordir; pasiwyd mesur Caer a Chaergybi yn "
    "1844, torrwyd y dywarchen gyntaf yng Nghonwy ar 1 Mawrth 1845, a Robert Stephenson yn brif beiriannydd; agorwyd y "
    "lein, tua 84 milltir o hyd, â naw twnnel a dwy bont diwb, o Gaer i Fangor ar 1 Mai 1848; cymerai’r daith o Lundain "
    "i Ddulyn un awr ar ddeg a hanner; mabwysiadwyd cynllun Mr Rendel, peiriannydd dociau Birkenhead, i harbwr o 316 erw, â morglawdd o 5,000 troedfedd o Soldier’s Point a phier o 7,500 troedfedd, "
    "am tua £700,000, yn Ebrill 1846, y llywodraeth yn rhoi £500,000 a’r cwmni £200,000; byddai’n un o harbwrs lloches a gorsafoedd llongau post gwychaf y byd."),
   _BHO + "pp418-430")

# ---------- Bodelwyddan ----------
_c("f13b-dwb-wwilliams", _DWBS, "WILLIAMS, Sir WILLIAM (1634–1700), lawyer and politician", _DWB,
   ("Eldest son of Hugh Williams, rector of Llantrisant and Llanrhuddlad, Anglesey; educated at Jesus College and "
    "Gray’s Inn; Recorder of Chester 1667–1684 and its Member of Parliament from 1675; elected Speaker of the House of "
    "Commons in 1680 and again in the Oxford Parliament of 1681; after the Revolution of 1688 he was elected for Beaumaris to the Convention Parliament and helped to draft the Bill of Rights; with Robert "
    "Price of Giler and other Welsh members he successfully opposed the grant by William III of the lordships of "
    "Denbigh, Bromfield and Yale to the earl of Portland; Member for Beaumaris; he died 11 July 1700; on the marriage "
    "of his younger son John Williams (died 1738), a lawyer of Gray’s Inn, attorney-general of Denbighshire and Montgomery from 1702 and of Chester and Flint from 1727, to Catherine, daughter of Sir Hugh Owen of Orielton, his father’s "
    "possessions in Anglesey and Bodelwyddan were settled on him; John’s eldest son Hugh Williams (1695–1742) was "
    "Member of Parliament for Anglesey 1725–34.",
    "Mab hynaf Hugh Williams, rheithor Llantrisant a Llanrhuddlad, Môn; addysgwyd yng Ngholeg Iesu a Gray’s Inn; "
    "Cofiadur Caer 1667–1684 a’i Aelod Seneddol o 1675; etholwyd yn Llefarydd Tŷ’r Cyffredin yn 1680 ac eto yn Senedd "
    "Rhydychen 1681; wedi Chwyldro 1688 fe’i hetholwyd dros Fiwmares i’r Senedd Gynulliad a helpodd i lunio’r Mesur Hawliau; gyda Robert Price o’r Giler ac aelodau Cymreig eraill llwyddodd "
    "i rwystro rhodd William III o arglwyddiaethau Dinbych, Bromfield ac Iâl i iarll Portland; Aelod dros Fiwmares; bu "
    "farw 11 Gorffennaf 1700; ar briodas ei fab iau John Williams (bu farw 1738), cyfreithiwr o Gray’s Inn, twrnai cyffredinol Sir Ddinbych a Threfaldwyn o 1702 a Chaer a’r Fflint o 1727, â Catherine, merch Syr Hugh Owen o "
    "Orielton, rhoddwyd eiddo ei dad ym Môn a Bodelwyddan iddo; bu mab hynaf John, Hugh Williams (1695–1742), yn Aelod "
    "Seneddol dros Fôn 1725–34."),
   "https://biography.wales/article/s-WILL-WIL-1634")
_c("f13b-lewis-stasaph", _SL, "St Asaph (Amlwch – Atpar)", _LEWIS,
   ("Among the mansions of the parish of St Asaph: Bodelwyddan, the seat of Sir John Williams, Bart., lately enlarged "
    "or rebuilt in the English castellated style; Pengwern, the seat of Lord Mostyn, of about the beginning of the "
    "18th century; Cefn, rebuilt in the Elizabethan style; and Bronwylfa, the home of Colonel Sir Thomas Henry Browne, "
    "built in 1660 and enlarged in 1816, which held Napoleon’s travelling map and books of roads of the French empire, "
    "in Morocco cases with the imperial arms, taken from his library at Fontainebleau in 1815, and a French "
    "field-marshal’s baton of purple velvet with golden bees, taken in Silesia in 1812 by Blücher’s men; Mrs Hemans "
    "the poet lived for some time at Bronwylfa; at Ffynnon Fair, in Wigfair, a well in a polygonal basin of hewn stone "
    "with the ruined walls of a cruciform chapel, before the Reformation a chapel of ease to St Asaph.",
    "Ymhlith plastai plwyf Llanelwy: Bodelwyddan, cartref Syr John Williams, Barwnig, a helaethwyd neu a ailgodwyd yn "
    "ddiweddar ar ddull castell Seisnig; Pengwern, cartref yr Arglwydd Mostyn, o tua dechrau’r 18fed ganrif; y Cefn, a "
    "ailgodwyd ar ddull oes Elisabeth; a Bronwylfa, cartref y Cyrnol Syr Thomas Henry Browne, a godwyd yn 1660 ac a "
    "helaethwyd yn 1816, lle cedwid map teithio Napoleon a’i lyfrau ffyrdd ymerodraeth Ffrainc, mewn cesys Morocco ag "
    "arfau’r ymerodraeth, a gymerwyd o’i lyfrgell yn Fontainebleau yn 1815, a baton maeslywydd Ffrengig o felfed porffor "
    "â gwenyn aur, a gymerwyd yn Silesia yn 1812 gan wŷr Blücher; bu Mrs Hemans y fardd yn byw am gyfnod ym Mronwylfa; "
    "yn Ffynnon Fair, yn Wigfair, mae ffynnon mewn basn amlochrog o gerrig nadd gyda muriau adfeiliedig capel croesffurf, "
    "a fu cyn y Diwygiad yn gapel anwes i Lanelwy."),
   _BHO + "pp25-52")
_c("f13b-dwb-hemans", _DWBS, "HEMANS (née BROWNE), FELICIA DOROTHEA (1793–1835), poet", _DWB,
   ("Born in Liverpool on 25 September 1793, daughter of George Browne, merchant; when she was seven the family moved "
    "to Gwrych near Abergele; she read avidly and published her Juvenile Poems in 1808, shortly after her fourteenth "
    "birthday, and from then on wrote and published almost continuously; she lived at Bronwylfa in her mother’s house, "
    "where she wrote The Domestic Affections (1812), translations of Camoens (1818), The Sceptic (1820), The Siege of "
    "Valencia (1823), and The Forest Sanctuary and Lays of Many Lands (1825); her play The Vespers of Palermo was "
    "performed at Covent Garden in December 1823 and in Edinburgh the next year; in 1825 she crossed the Clwyd to "
    "Rhyllon and there wrote Dramatic Scene between Bronwylfa and Rhyllon; she died in Dublin on 16 May 1835; she was of "
    "a loving and gentle disposition and her poetry tender and graceful; her collected works were edited in 1839 and "
    "by W. M. Rossetti in 1873.",
    "Ganed yn Lerpwl ar 25 Medi 1793, merch George Browne, masnachwr; pan oedd yn saith oed symudodd y teulu i Wrych ger "
    "Abergele; darllenai’n awchus a chyhoeddodd ei Juvenile Poems yn 1808, yn fuan wedi ei phen-blwydd yn bedair ar "
    "ddeg, ac o hynny ymlaen ysgrifennai a chyhoeddai bron yn ddi-baid; bu’n byw ym Mronwylfa yn nhŷ ei mam, lle "
    "ysgrifennodd The Domestic Affections (1812), cyfieithiadau o Camoens (1818), The Sceptic (1820), The Siege of "
    "Valencia (1823), a The Forest Sanctuary a Lays of Many Lands (1825); perfformiwyd ei drama The Vespers of Palermo yn "
    "Covent Garden yn Rhagfyr 1823 ac yng Nghaeredin y flwyddyn wedyn; yn 1825 croesodd afon Clwyd i Ryllon ac yno "
    "ysgrifennodd Dramatic Scene between Bronwylfa and Rhyllon; bu farw yn Nulyn ar 16 Mai 1835; roedd o anian gariadus "
    "a thyner a’i barddoniaeth yn dyner a gosgeiddig; golygwyd ei gweithiau yn 1839 a chan W. M. Rossetti yn 1873."),
   "https://biography.wales/article/s3-HEMA-DOR-1793")

# ---------- Betws-y-Coed ----------
_c("f13b-cadw-waterloo", ("Cadw listing", "Rhestru Cadw"), "Waterloo Bridge, Betws-y-Coed (listed building 17827, Grade I)",
   ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn Adeiladau Rhestredig"),
   ("A cast iron road bridge built 1815–16 by Thomas Telford as an important part of the new Shrewsbury to Holyhead "
    "road (A5); originally known as Llynnon Bridge; thought to be the seventh major iron bridge in the world, with a "
    "span of over 30 metres; founded by W. Hazeldine, with W. Stuttle as construction foreman; the arch bears the cast "
    "lettering ‘This arch was constructed in the same year the battle of Waterloo was fought’; the spandrels hold bold "
    "foliage of the national emblems, the rose, thistle, shamrock and leek, partly coloured; its patriotic decoration and dating inscription reveal a spirit of pioneering confidence and optimism; listed Grade I as a highly important and imaginatively designed iron road bridge; ‘Thomas Telford Engineer’ "
    "at the Betws end, the founder and foreman at the east end, and the date 1815 in the centre.",
    "Pont ffordd haearn bwrw a godwyd 1815–16 gan Thomas Telford yn rhan bwysig o’r ffordd newydd o Amwythig i Gaergybi "
    "(yr A5); Pont Llynnon oedd ei henw gwreiddiol; credir mai hi yw’r seithfed bont haearn fawr yn y byd, â rhychwant "
    "o dros 30 metr; fe’i bwriwyd gan W. Hazeldine, a W. Stuttle yn fforman; mae’r bwa’n dwyn y llythrennau bwrw ‘This "
    "arch was constructed in the same year the battle of Waterloo was fought’; yn y sbandrelau mae dail beiddgar yr "
    "arwyddluniau cenedlaethol, y rhosyn, yr ysgallen, y feillionen a’r genhinen, wedi’u lliwio’n rhannol; mae ei haddurn gwladgarol a’i harysgrif ddyddio’n dangos ysbryd o hyder ac optimistiaeth arloesol; fe’i rhestrwyd yn Radd I yn bont ffordd haearn bwysig iawn a dyfeisgar ei chynllun; ‘Thomas "
    "Telford Engineer’ ym mhen Betws, enwau’r ffowndrwr a’r fforman yn y pen dwyreiniol, a’r dyddiad 1815 yn y canol."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=17827")
_c("f13b-mw-cox", ("Museum Wales", "Amgueddfa Cymru"), "David Cox, ‘Near Bettws-y-Coed’ (NMW A 412)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Cox made annual trips to Betws-y-Coed between 1844 and 1856. He wrote: ‘I wish so much to go into North Wales, it "
    "being a country that suits my feeling as to subjects and scenery … one of the principal stations I think is of "
    "Betws-y-Coed. There the three rivers unite very near the village, all fine, rocky, and some good timber on the "
    "banks besides other scenery which will turn to good account’. Oil on board, 1844–1856.",
    "Teithiai Cox i Fetws-y-Coed bob blwyddyn rhwng 1844 ac 1856. Ysgrifennodd: ‘I wish so much to go into North Wales, "
    "it being a country that suits my feeling as to subjects and scenery … one of the principal stations I think is of "
    "Betws-y-Coed. There the three rivers unite very near the village, all fine, rocky, and some good timber on the "
    "banks besides other scenery which will turn to good account’. Olew ar fwrdd, 1844–1856."),
   "https://museum.wales/collections/online/object/c93dad71-9686-38f2-9ee1-29d1b0054652")
_c("f13b-vw-cox", ("The Victorian Web", "The Victorian Web"), "David Cox, A Welsh Funeral, Betws-y-Coed",
   ("The Victorian Web", "The Victorian Web"),
   ("Cox had been visiting the mountain scenery of this area since as early as 1805; the little village was already "
    "becoming what is now seen as the first artists’ colony in Britain; when Clarence Whaite arrived in 1851 he noted "
    "ten artists living there, including Cox himself; the painting shows a funeral, a focus of community life, and "
    "Cox is thought to be one of the mourners, the man in the cloak towards the right; it achieved great celebrity "
    "after its reproduction as an engraving in 1862 (Peter Lord).",
    "Bu Cox yn ymweld â golygfeydd mynyddig yr ardal hon mor gynnar ag 1805; roedd y pentref bach eisoes yn troi’n "
    "yr hyn a ystyrir heddiw yn wladfa artistiaid gyntaf Prydain; pan gyrhaeddodd Clarence Whaite yn 1851 nododd fod "
    "deg artist yn byw yno, Cox yn eu plith; mae’r llun yn dangos angladd, un o ganolbwyntiau bywyd y gymdeithas, a "
    "chredir mai Cox yw un o’r galarwyr, y gŵr yn y clogyn tua’r dde; daeth yn enwog iawn wedi ei atgynhyrchu’n "
    "engrafiad yn 1862 (Peter Lord)."),
   "https://victorianweb.org/painting/cox/paintings/8.html")
_c("f13b-lewis-betws2", _SL, "Bettws-y-Coed (Bettws – Blaenau): church and schools", _LEWIS,
   ("The church of St Michael, small but interesting, near the meeting of the Conwy and Llugwy, holds the altar-tomb of "
    "Gruffudd ap Dafydd Goch with his effigy; there were places of worship for Calvinistic Methodists and others; a "
    "Church school, open to all the poor children of the parish, was founded in 1821 by Lord Willoughby de Eresby, who "
    "gave £10 a year, the master having a house and garden rent-free; there were also two Sunday schools, both of the "
    "dissenters, one of them with as many as 280 adults and children; the interest of a bequest of £10 by Evan Evans "
    "in 1780 was given to the poor at Christmas; the living was a perpetual curacy in the gift of the Bishop of Bangor.",
    "Mae eglwys Sant Mihangel, fechan ond diddorol, ger cymer Conwy a Llugwy, yn cadw beddrod allor Gruffudd ap Dafydd "
    "Goch a’i ddelw; roedd addoldai i’r Methodistiaid Calfinaidd ac eraill; sefydlwyd ysgol Eglwys, yn agored i holl "
    "blant tlawd y plwyf, yn 1821 gan yr Arglwydd Willoughby de Eresby, a roddai £10 y flwyddyn, a chai’r athro dŷ a "
    "gardd yn ddi-rent; roedd hefyd ddwy ysgol Sul, y ddwy gan yr anghydffurfwyr, ac yn un ohonynt gymaint â 280 o "
    "oedolion a phlant; rhennid llog cymynrodd o £10 gan Evan Evans yn 1780 i’r tlodion adeg y Nadolig; curadiaeth "
    "barhaol yn rhodd Esgob Bangor oedd y fywoliaeth."),
   _BHO + "pp81-88")

# ---------- Llanystumdwy ----------
_c("f13b-lewis-llanyst", _SL, "Llanystyndwy (Llanycywys – Llewesog)", _LEWIS,
   ("‘The church on the windings of the river Dwy’, on the northern shore of Cardigan Bay on the road from Pwllheli to "
    "Tremadog; 1,241 people; about 6,200 acres, 2,500 arable, as much pasture, 1,000 woodland; Plas Hen, an ancient "
    "family mansion, the home of Sir Hywel y Fwyall, who went with the Black Prince to Poitiers and is said to have "
    "taken the French king prisoner there; Abercain, once home of the Vaughans, descended from Collwyn ap Tangno, "
    "founder of one of the fifteen tribes of Wales; Gwynfryn and Trefan, both handsome houses; the village small but "
    "very pretty, in a fine vale watered by the Dwy, the largest river in this part of the county, with a bridge of "
    "three arches; a fair on 17 April; the church of St John the Baptist, nearly rebuilt in 1819, ninety feet long and "
    "thirty broad, its north aisle built by Mrs Priestly and Ellis Nanney of Gwynfryn; x places of worship for Independents, Calvinistic Methodists and Baptists; a National school, the "
    "school-house built from funds of the rectory in the time of Dr Hughes, on land given by Sir Thomas Mostyn; four "
    "Sunday schools; William Ellis, collector at Conwy, who was born in Llanystumdwy, left the interest of £1,000 to "
    "clothe twelve of its poorest people.",
    "‘Yr eglwys ar ystumiau afon Dwy’, ar lan ogleddol Bae Ceredigion ar y ffordd o Bwllheli i Dremadog; 1,241 o bobl; "
    "tua 6,200 erw, 2,500 yn dir âr, yr un faint yn borfa, 1,000 yn goed; Plas Hen, hen blasty teuluol, cartref Syr "
    "Hywel y Fwyall, a aeth gyda’r Tywysog Du i Poitiers ac y dywedir iddo gymryd brenin Ffrainc yn garcharor yno; "
    "Abercain, gynt cartref y Fychaniaid, disgynyddion Collwyn ap Tangno, sylfaenydd un o bymtheg llwyth Gwynedd; "
    "Gwynfryn a Threfan, dau dŷ hardd; y pentref yn fach ond yn dlws iawn, mewn dyffryn teg a ddyfrheir gan y Ddwy, afon "
    "fwyaf y rhan hon o’r sir, a phont o dri bwa drosti; ffair ar 17 Ebrill; eglwys Ioan Fedyddiwr, a ailgodwyd bron yn "
    "llwyr yn 1819, naw deg troedfedd o hyd a deg ar hugain o led, a’i hystlys ogleddol wedi’i chodi gan Mrs Priestly ac "
    "Ellis Nanney o’r Gwynfryn; cododd y rheithor Ellis Anwyl Owen bersondy; addoldai i’r Annibynwyr, y Methodistiaid "
    "Calfinaidd a’r Bedyddwyr; ysgol Genedlaethol, a’i thŷ ysgol wedi’i godi o arian y rheithoriaeth yn nyddiau Dr "
    "Hughes, ar dir a roddodd Syr Thomas Mostyn; pedair ysgol Sul; gadawodd William Ellis, casglwr tollau yng Nghonwy, "
    "a aned yn Llanystumdwy, log £1,000 i ddilladu deuddeg o’i thlodion."),
   _BHO + "pp165-172")
_c("f13b-dwb-hywel", _DWBS, "HYWEL ap GRUFFYDD (Syr Hywel y Fwyall) (died c. 1381), soldier", _DWB,
   ("Son of Gruffydd ap Hywel of Bron-y-foel in Ystumllyn, Eifionydd, descended from Collwyn; a younger son, he won "
    "fame in the French wars of Edward III; there is truth in the tradition that he commanded a corps of Welshmen at "
    "Crécy (1346), where he made a substantial contribution to victory and was made a knight-banneret on the field; "
    "he was certainly at Poitiers, and his famous axe made a great impression there; it is said the Black Prince gave "
    "the axe a place of honour in the royal hall and ordered food to be served before it daily, later given as alms, "
    "a custom which, according to Sir John Wynn of Gwydir, went on until the time of Elizabeth; about 1359 he became "
    "constable of Criccieth castle, where he lived in his later years, life there being vividly described in a poem "
    "by Iolo Goch.",
    "Mab Gruffydd ap Hywel o Fron-y-foel yn Ystumllyn, Eifionydd, o linach Collwyn; mab iau, enillodd glod yn rhyfeloedd "
    "Ffrainc Edward III; mae gwir yn y traddodiad iddo arwain mintai o Gymry yn Crécy (1346), lle gwnaeth gyfraniad "
    "sylweddol i’r fuddugoliaeth a’i wneud yn farchog baneredig ar faes y frwydr; roedd yn bendant yn Poitiers, a "
    "gwnaeth ei fwyell enwog argraff fawr yno; dywedir i’r Tywysog Du roi lle anrhydeddus i’r fwyell yn y neuadd "
    "frenhinol a gorchymyn gweini bwyd o’i blaen bob dydd, a rennid wedyn yn elusen, arfer a barhaodd, yn ôl Syr John "
    "Wynn o Wydir, hyd oes Elisabeth; tua 1359 daeth yn gwnstabl castell Cricieth, lle bu’n byw yn ei flynyddoedd "
    "olaf, a disgrifir y bywyd yno’n fyw mewn cerdd gan Iolo Goch."),
   "https://biography.wales/article/s-HYWE-APG-1381")

# ---------- Greenfield ----------
_c("f13b-lewis-holywell", _SL, "Holywell (Holywell – Hyssington): Basingwerk", _LEWIS,
   ("It was probably Earl Richard of Chester who first built a castle at Basingwerk to defend the abbey; Basingwerk abbey is said to have been founded in 1131 by Ranulph, Earl of Chester, for Cistercian monks, probably "
    "the first house of that order in Wales; in 1150 Owain Gwynedd met Ranulph and Madog ap Maredudd at Coleshill and, contrary to the usual custom of the Welsh of scarcely ever risking a general engagement, "
    "gave battle and won a brilliant victory over a greater number; in 1157 he took post at Basingwerk to await Henry II, and the "
    "English, passing through the defile at Coleshill, were thrown into disorder; Henry had to flee, but rallied his troops and passed the defile; he restored the castle of "
    "Basingwerk and left it well garrisoned; the Welsh twice assaulted it, the second time in 1158; in 1165, when it was "
    "held by Hugh de Beauchamp, the Welsh under Owain Gwynedd took it and so entirely destroyed it that not a vestige "
    "remains, which helped the reconquest of the coast of Flintshire; Giraldus calls the house ‘Cellula de Basingwerk’; "
    "under Edward I it was raised to a mitred abbey and the abbot was summoned to five parliaments; it flourished until "
    "the Dissolution, when its revenue, estimated at £157 15s 2d, was granted to Henry ab Harry; Henry II had confirmed the abbey’s grants and added immunities, and is said to have founded a house of Knights Templars near by; coal was found in great abundance in Greenfield and worked to a considerable extent, and the collieries of Bagillt sent their coal coastwise to Ireland, the Isle of Man and Liverpool; vessels of 200 tons could come within two miles "
    "of Holywell at all states of the tide.",
    "Iarll Richard o Gaer, yn ôl pob tebyg, a gododd gastell gyntaf yn Ninas Basing i amddiffyn yr abaty; dywedir i abaty Dinas Basing gael ei sefydlu yn 1131 gan Ranulph, iarll Caer, i fynachod Sistersaidd, y tŷ cyntaf o’r "
    "urdd honno yng Nghymru yn ôl pob tebyg; yn 1150 cyfarfu Owain Gwynedd â Ranulph a Madog ap Maredudd yng Nghennadlog "
    "(Coleshill) ac, yn groes i arfer y Cymry o brin fentro brwydr agored, rhoi brwydr ac ennill buddugoliaeth ddisglair ar lu mwy; yn 1157 gwersyllodd yn Ninas Basing i ddisgwyl Harri II, "
    "a thaflwyd y Saeson, wrth fynd trwy’r culffordd yng Nghennadlog, i anhrefn; bu’n rhaid i Harri ffoi, ond ailgynullodd ei wŷr a mynd trwy’r bwlch; adferodd Harri gastell Dinas Basing a’i "
    "adael â gwarchodlu cryf; ymosododd y Cymry arno ddwywaith, yr ail dro yn 1158; yn 1165, pan oedd yn nwylo Hugh de "
    "Beauchamp, cipiodd y Cymry dan Owain Gwynedd ef a’i ddinistrio mor llwyr fel nad oes olion ohono’n aros, a helpodd "
    "hynny i adennill arfordir Sir y Fflint; geilw Gerallt y tŷ yn ‘Cellula de Basingwerk’; dan Edward I fe’i codwyd yn "
    "abaty meitrog a gwysiwyd yr abad i bum senedd; ffynnodd hyd y Diddymiad, pan roddwyd ei incwm, a amcangyfrifwyd yn £157 15s "
    "2c, i Henry ab Harry; cadarnhaodd Harri II roddion yr abaty ac ychwanegu breintiau, a dywedir iddo sefydlu tŷ i Farchogion y Deml gerllaw; cafwyd glo’n helaeth ym Maes-glas a’i weithio’n sylweddol, ac anfonai glofeydd Bagillt eu glo ar hyd y glannau i Iwerddon, Ynys Manaw a Lerpwl; gallai llongau 200 tunnell ddod o fewn dwy filltir i Dreffynnon ar bob llanw."),
   _BHO + "pp430-440")


# =====================================================================
ADD["town:town-trellech"] = dict(
    en=[
        "## The Field by the Catbrook Road",
        "The raid of 1291, the Black Death and the wars of Glyndŵr’s time left the great town of Trellech so small that "
        "for more than five hundred years its streets lay lost beneath the fields. The search for them began again in "
        "2004, when Stuart Wilson, a graduate in archaeology, set out to find the lost medieval town.[[cite:f13b-conv-trellech]]",
        "Many academic archaeologists doubted him, but he was sure of his ground, and he spent £32,000 of his own money "
        "to buy the land where he believed the town lay. His years of work were proved right. Beneath the grass the "
        "diggers found a moated manor house, a round stone tower, the buildings around them, and a wealth of smaller "
        "finds, among them pottery of the 1200s.[[cite:f13b-conv-trellech]]",
        "The site lies along the Catbrook road, to the south of the present village. Digging began on a nearby field in "
        "2002 and on this site in 2005, and the team holds that this was the heart of the old town, once the largest in "
        "Wales.[[cite:f13b-lct-project]]",
        "## A Manor House of Stone",
        "What the field has given back is a great house. The manor had two halls and a courtyard, closed in by curtain "
        "walls, and a massive round tower six metres across. Inside were several rooms, one with a fireplace and a "
        "chimney stack and another with its hearth in the middle of the floor.[[cite:f13b-lct-project]]",
        "In the middle of the courtyard was a well, and in it lay a nearly complete medieval pot, metalwork, wooden "
        "objects and parts of leather shoes, the everyday things of the people who lived here. Around the manor stand "
        "parts of at least five other buildings, and behind it what may have been a pond for the horses.[[cite:f13b-lct-project]]",
        "The buildings seem to date from about 1300, when the town was laid out afresh and built in stone after the "
        "attacks of the decade before. Beneath some of them lie traces of the earlier town, and people may have lived "
        "on the spot a hundred years before that. By 1400 some of the buildings had fallen into ruin, but the last were "
        "not left empty until about 1650, after the Civil War.[[cite:f13b-lct-project]]",
        "## A Town Made for Iron",
        "The finds fit what is known of Trellech’s beginnings. Metalwork, cooking pots and decorated pottery point to a "
        "large settlement, busy for a short time but busy indeed, between the twelfth and the early fifteenth "
        "centuries. It was founded by the de Clare family as a centre of industry, to work the iron and charcoal of the "
        "hills, and it was brought low in the troubled years that ended with the rising of Owain Glyndŵr.[[cite:f13b-conv-trellech]]",
        "## Why a Lost Town Matters",
        "Most of the large towns of the Middle Ages are still towns today, so that digging beneath them is slow and "
        "costly and can only be done a little at a time, when old buildings are replaced. A town that was lost under "
        "fields can be studied whole. If Trellech proves to be as large as its finds suggest, it will be a site without "
        "equal, and it can tell of the lives of ordinary people, whom the histories of the great leave out.[[cite:f13b-conv-trellech]]",
        "It is less strange than it sounds that a whole town could be lost. Outside the great centres the Middle Ages kept few records; stone was carried off to build elsewhere, wooden houses rotted within a few decades, and in modern times the plough has done more harm than all the rest. That Trellech survived beneath its fields is a gift.[[cite:f13b-conv-trellech]]",
        "So the village of Harold’s Stones and the Virtuous Well keeps two stories: the one written in its twenty "
        "spellings, and the one that lies beneath its fields, still being uncovered year by year by people of all "
        "ages, backgrounds and skills.[[cite:f13b-lct-project]]",
    ],
    cy=[
        "## Y cae ar ffordd Catbrook",
        "Gadawodd cyrch 1291, y Pla Du a rhyfeloedd oes Glyndŵr dref fawr Trellech mor fach nes i’w strydoedd fod ar goll "
        "dan y caeau am fwy na phum can mlynedd. Ailddechreuodd y chwilio amdanynt yn 2004, pan aeth Stuart Wilson, "
        "graddedig mewn archaeoleg, ati i ddod o hyd i’r dref ganoloesol goll.[[cite:f13b-conv-trellech]]",
        "Roedd llawer o archaeolegwyr academaidd yn ei amau, ond roedd ef yn sicr o’i dir, a gwariodd £32,000 o’i arian "
        "ei hun i brynu’r tir lle credai fod y dref. Profwyd ei flynyddoedd o waith yn gywir. Dan y glaswellt cafodd y "
        "cloddwyr faenordy â ffos o’i amgylch, tŵr crwn o gerrig, yr adeiladau o’u cwmpas, a chyfoeth o ddarganfyddiadau "
        "llai, yn eu plith grochenwaith o’r 1200au.[[cite:f13b-conv-trellech]]",
        "Mae’r safle ar hyd ffordd Catbrook, i’r de o’r pentref presennol. Dechreuodd y cloddio ar gae cyfagos yn 2002 ac "
        "ar y safle hwn yn 2005, a daliai’r tîm mai dyma galon yr hen dref, y fwyaf yng Nghymru ar un adeg.[[cite:f13b-lct-project]]",
        "## Maenordy o gerrig",
        "Tŷ mawr yw’r hyn a roddodd y cae yn ôl. Roedd gan y maenordy ddwy neuadd a chwrt, wedi’i gau gan furiau llen, a "
        "thŵr crwn anferth chwe metr ar draws. Y tu mewn roedd sawl ystafell, un ag aelwyd a simnai ac un arall â’i "
        "haelwyd yng nghanol y llawr.[[cite:f13b-lct-project]]",
        "Yng nghanol y cwrt roedd ffynnon, ac ynddi gorweddai crochan canoloesol bron yn gyfan, gwaith metel, gwrthrychau "
        "pren a darnau o esgidiau lledr, pethau bob dydd y bobl a fu’n byw yma. O gwmpas y maenordy mae rhannau o o leiaf "
        "bum adeilad arall, a’r tu ôl iddo yr hyn a all fod yn bwll i’r ceffylau.[[cite:f13b-lct-project]]",
        "Ymddengys fod yr adeiladau’n dyddio o tua 1300, pan ad-drefnwyd y dref a’i chodi mewn carreg wedi ymosodiadau’r "
        "degawd cynt. Dan rai ohonynt mae olion y dref gynharach, ac efallai fod pobl yn byw ar y fan gan mlynedd cyn "
        "hynny. Erbyn 1400 roedd rhai o’r adeiladau’n adfeilion, ond ni adawyd yr olaf yn wag tan tua 1650, wedi’r "
        "Rhyfel Cartref.[[cite:f13b-lct-project]]",
        "## Tref a wnaed i’r haearn",
        "Mae’r darganfyddiadau’n cyd-fynd â’r hyn sy’n hysbys am ddechreuadau Trellech. Mae gwaith metel, llestri coginio "
        "a chrochenwaith addurnedig yn dangos anheddiad mawr, prysur am gyfnod byr ond prysur iawn, rhwng y ddeuddegfed "
        "ganrif a dechrau’r bymthegfed. Fe’i sefydlwyd gan deulu de Clare yn ganolfan diwydiant, i weithio haearn a "
        "golosg y bryniau, ac fe’i darostyngwyd yn y blynyddoedd cythryblus a ddaeth i ben â gwrthryfel Owain Glyndŵr.[[cite:f13b-conv-trellech]]",
        "## Pam mae tref goll yn bwysig",
        "Mae’r rhan fwyaf o drefi mawr yr Oesoedd Canol yn drefi o hyd, felly mae cloddio oddi tanynt yn araf ac yn "
        "gostus ac yn bosibl dim ond fesul tipyn, pan ddaw hen adeiladau i lawr. Gellir astudio tref a gollwyd dan gaeau "
        "yn gyfan. Os profir bod Trellech mor fawr ag yr awgryma’r darganfyddiadau, bydd yn safle heb ei ail, a gall "
        "adrodd am fywydau pobl gyffredin, a adewir allan o hanesion y mawrion.[[cite:f13b-conv-trellech]]",
        "Nid yw mor rhyfedd ag y swnia y gallai tref gyfan fynd ar goll. Y tu allan i’r canolfannau mawr ychydig o gofnodion a gadwai’r Oesoedd Canol; cludwyd y meini i godi mewn mannau eraill, pydrai tai pren o fewn ychydig ddegawdau, ac yn yr oes fodern gwnaeth yr aradr fwy o niwed na’r cyfan. Rhodd yw i Drellech oroesi dan ei chaeau.[[cite:f13b-conv-trellech]]",
        "Felly mae pentref Cerrig Harold a’r Ffynnon Rinweddol yn cadw dwy stori: yr un a ysgrifennwyd yn ei ugain "
        "sillafiad, a’r un sy’n gorwedd dan ei gaeau, a ddatguddir o hyd flwyddyn ar ôl blwyddyn gan bobl o bob oed, "
        "cefndir a dawn.[[cite:f13b-lct-project]]",
    ],
)

ADD["town:town-blackwood"] = dict(
    en=[
        "## The Man Who Founded the Town",
        "Blackwood kept its old name against the gentleman who wished to call it Moggridgeton, but it owes its streets to "
        "him all the same. John Hodder Moggridge was born in Bradford on Avon in Wiltshire in 1771, the son of a clothier, "
        "and as a young man he had already built houses there for the workers of his mill.[[cite:f13b-bom-moggridge]]",
        "In 1812 he sold his estate in Gloucestershire and moved to South Wales, where he lived for the rest of his life. "
        "He gave himself to improving the lot of the working people of the coalfield, by his campaigning, by standing "
        "for Parliament, and above all by founding two new towns in Monmouthshire, Blackwood and Ynysddu, to give poor "
        "workers better homes than the valleys then offered.[[cite:f13b-bom-moggridge]]",
        "He loved natural history and geology, and he passed that love to his children and grandchildren. He died in "
        "1834, and the town he planned in the black wood beside the Sirhowy grew into the busy place that would soon "
        "see one of the great nights of Welsh history.[[cite:f13b-bom-moggridge]]",
        "## The Night of the March",
        "The spring and summer of 1839 had stirred the valleys. The arrest of the Chartist speaker Henry Vincent on 7 May and his imprisonment at Monmouth roused the miners and ironworkers of Monmouthshire, and though John Frost counselled them to be patient, the movement grew beyond holding back.[[cite:f13b-dwb-frost]]",
        "Five years after Moggridge died, his town gave its name to that night. At the secret meeting at the Coach and "
        "Horses in Blackwood in early November 1839, the Chartists agreed to march on Newport in the early hours of "
        "Monday, in three contingents: one led by John Frost from Blackwood, one under Zephaniah Williams from Ebbw "
        "Vale, and one from Pontypool under William Jones.[[cite:f13b-dwb-frost]]",
        "The night was wild with storm, and their plans went astray in the rain and the cold November dark. When the marchers reached "
        "the Westgate Hotel, soldiers who had been placed there half an hour before opened fire on them. The leaders "
        "were sent across the world to Van Diemen’s Land.[[cite:f13b-dwb-frost]]",
        "Frost earned his living there as a schoolmaster. He was pardoned on condition in 1854 and in full in May 1856, "
        "came home that July, and lived at Stapleton near Bristol until his death in 1877, in his ninety-third year. "
        "The men who marched from these valleys for the vote had outlived their sentence and been proved right by "
        "time.[[cite:f13b-dwb-frost]]",
        "## The Man from Argoed",
        "Zephaniah Williams, who led the men who gathered near Nant-y-glo, was a man of this parish, born at Argoed in "
        "Bedwellty, just up the valley from Blackwood. He became a master collier at Blaina and kept the Royal Oak inn "
        "there, and the local Working Men’s Association met in his house.[[cite:f13b-dwb-zephaniah]]",
        "In Tasmania he made a new life. He found coal on the island, and in time he made a considerable fortune from "
        "it. His wife Joan and his daughter Rhoda joined him there in 1854, and he died at Launceston on 8 May 1874, a "
        "man of Gwent who had opened the coal of the far side of the world.[[cite:f13b-dwb-zephaniah]]",
        "His son Llewellyn stayed in Wales and won fame as a harpist, so great that he was known as ‘Pencerdd y De’, "
        "the chief musician of the South. From the town of the Chartists and of the Manic Street Preachers to the "
        "harp of Pencerdd y De, the music of Blackwood runs back a long and proud way.[[cite:f13b-dwb-zephaniah]]",
    ],
    cy=[
        "## Y gŵr a sefydlodd y dref",
        "Cadwodd Coed-duon ei hen enw yn erbyn y bonheddwr a fynnai ei alw’n Moggridgeton, ond iddo ef y mae’n ddyledus "
        "am ei strydoedd er hynny. Ganed John Hodder Moggridge yn Bradford on Avon yn Wiltshire yn 1771, yn fab i "
        "ddilledydd, ac yn ŵr ifanc roedd eisoes wedi codi tai yno i weithwyr ei felin.[[cite:f13b-bom-moggridge]]",
        "Yn 1812 gwerthodd ei ystad yn Swydd Gaerloyw a symud i’r De, lle bu fyw weddill ei oes. Rhoddodd ei hun i wella "
        "byd gweithwyr maes y glo, drwy ymgyrchu, drwy sefyll am y Senedd, ac yn bennaf drwy sefydlu dwy dref newydd yn "
        "Sir Fynwy, Coed-duon ac Ynys-ddu, i roi gwell cartrefi i weithwyr tlawd nag a gynigiai’r cymoedd bryd hynny.[[cite:f13b-bom-moggridge]]",
        "Carai fyd natur a daeareg, a throsglwyddodd y cariad hwnnw i’w blant a’i wyrion. Bu farw yn 1834, a thyfodd y "
        "dref a gynlluniodd yn y coed duon ger afon Sirhywi yn lle prysur a fyddai cyn bo hir yn gweld un o nosweithiau "
        "mawr hanes Cymru.[[cite:f13b-bom-moggridge]]",
        "## Noson yr orymdaith",
        "Roedd gwanwyn a haf 1839 wedi cynhyrfu’r cymoedd. Cododd arestio’r areithydd Siartaidd Henry Vincent ar 7 Mai a’i garcharu yn Nhrefynwy lowyr a gweithwyr haearn Sir Fynwy, ac er i John Frost eu cynghori i fod yn amyneddgar, tyfodd y mudiad y tu hwnt i’w ddal yn ôl.[[cite:f13b-dwb-frost]]",
        "Bum mlynedd wedi marw Moggridge, rhoddodd ei dref ei henw i’r noson honno. Yn y cyfarfod cudd yn y Coach and "
        "Horses yng Nghoed-duon ddechrau Tachwedd 1839, cytunodd y Siartwyr i orymdeithio ar Gasnewydd yn oriau "
        "mân fore Llun, mewn tair mintai: un dan John Frost o Goed-duon, un dan Zephaniah Williams o Lynebwy, ac un o "
        "Bont-y-pŵl dan William Jones.[[cite:f13b-dwb-frost]]",
        "Roedd y noson yn wyllt gan storm, ac aeth eu cynlluniau ar chwâl yn y glaw a thywyllwch oer mis Tachwedd. Pan gyrhaeddodd y "
        "gorymdeithwyr Westy’r Westgate, taniodd milwyr a osodwyd yno hanner awr ynghynt arnynt. Anfonwyd yr arweinwyr "
        "ar draws y byd i Van Diemen’s Land.[[cite:f13b-dwb-frost]]",
        "Enillodd Frost ei fywoliaeth yno fel ysgolfeistr. Cafodd bardwn amodol yn 1854 a phardwn llawn ym Mai 1856, daeth "
        "adref y Gorffennaf hwnnw, a bu fyw yn Stapleton ger Bryste hyd ei farw yn 1877, yn ei drydedd flwyddyn a naw "
        "deg. Roedd y gwŷr a orymdeithiodd o’r cymoedd hyn dros y bleidlais wedi goroesi eu dedfryd a’u profi’n iawn gan "
        "amser.[[cite:f13b-dwb-frost]]",
        "## Y gŵr o Argoed",
        "Roedd Zephaniah Williams, a arweiniodd y gwŷr a ymgasglodd ger Nant-y-glo, yn ŵr o’r plwyf hwn, a aned yn Argoed "
        "ym Medwellte, ychydig i fyny’r cwm o Goed-duon. Daeth yn feistr-löwr ym Mlaenau a chadw tafarn y Royal Oak yno, "
        "a chyfarfu Cymdeithas y Gweithwyr leol yn ei dŷ.[[cite:f13b-dwb-zephaniah]]",
        "Yn Nhasmania gwnaeth fywyd newydd. Daeth o hyd i lo ar yr ynys, ac ymhen amser gwnaeth ffortiwn sylweddol ohono. "
        "Ymunodd ei wraig Joan a’i ferch Rhoda ag ef yno yn 1854, a bu farw yn Launceston ar 8 Mai 1874, gŵr o Went a "
        "agorodd lo ochr draw’r byd.[[cite:f13b-dwb-zephaniah]]",
        "Arhosodd ei fab Llewellyn yng Nghymru ac ennill clod fel telynor, cymaint nes ei alw’n ‘Pencerdd y De’. O dref y "
        "Siartwyr a’r Manic Street Preachers i delyn Pencerdd y De, mae cerddoriaeth Coed-duon yn ymestyn yn ôl yn bell ac yn falch.[[cite:f13b-dwb-zephaniah]]",
    ],
)

ADD["person:neil-kinnock"] = dict(
    en=[
        "## Twenty-Five Years in the Commons",
        "Neil Kinnock’s voice was heard in the Commons for nearly a quarter of a century. Hansard records him as Member "
        "for Bedwellty from 18 June 1970 until 9 June 1983, and then for Islwyn, the same valleys under a new name, "
        "until 20 January 1995.[[cite:f13b-hansard-kinnock]]",
        "In those years he spoke 4,771 times. The first, on 9 July 1970, was on regional planning and the training of "
        "workers in Wales; the last, on 12 May 1994, was a farewell to a friend.[[cite:f13b-hansard-kinnock]]",
        "In 1974 and 1975 he served as a parliamentary private secretary, his first step into office, and from 1983 to 1992 he was Leader of the Opposition, facing the government across the dispatch box week after week on behalf of the valleys and of millions beyond them.[[cite:f13b-hansard-kinnock]]",
        "## A Farewell to John Smith",
        "John Smith, who had followed him as leader of the Labour Party, died suddenly on the morning of 12 May 1994, and "
        "that afternoon the House met to pay tribute to him. Kinnock told the House that he had been grieving for his "
        "beloved mother-in-law, who had died suddenly the night before, when he heard the news, and that he was "
        "desolated.[[cite:f13b-hansard-smith]]",
        "His words that day are among the finest ever spoken in the House about a colleague. John Smith, he said, had "
        "led the movement ‘with distinction for all too short a time’, and the nation knew that his abilities and his fierce "
        "sense of social justice carried the force of integrity. ‘He held conviction without obsession; his "
        "principles were for application, not for decoration; and his superb intelligence was for practical use, not "
        "for adornment.’[[cite:f13b-hansard-smith]]",
        "Above all he remembered his friend’s humour, which showed resilience under pressure and the ability to put life "
        "into perspective. He ended with lines of Shelley and a last farewell: ‘We will long remember him; we will "
        "always be grateful for the joyful privilege of knowing John Smith.’ It was his last recorded speech in the "
        "Commons.[[cite:f13b-hansard-smith,f13b-hansard-kinnock]]",
        "## Reforming the Commission",
        "Within a year he was in Brussels, and from 1999 he took on one of the hardest tasks in Europe: as the "
        "Vice-President for reform, he was charged with renewing the way the European Commission itself was run. The "
        "Commission had been a latecomer to such change, untouched by the reforms that swept public services in the "
        "1980s and early 1990s.[[cite:f13b-uea-kinnock]]",
        "The programme he led was, in the judgement of the political scientist Hussein Kassim, more comprehensive and "
        "radical, for the Commission’s size and its tasks, than the reform of any other administration. Kassim counted "
        "it a significant achievement of the Commission, and in particular of Neil Kinnock, all the more remarkable "
        "for the complexity of the European Union and the short time in which the whole package was drawn up and "
        "agreed.[[cite:f13b-uea-kinnock]]",
        "## Cardiff and the British Council",
        "After Europe he gave his time to learning and to the world. He chaired the British Council, which carries the "
        "language, arts and education of Britain abroad, from 2004 to 2009, and until 2009 he was President of Cardiff "
        "University, where he had studied as a young man.[[cite:f13b-hum-kinnock]]",
        "He sat in the Lords as Baron Kinnock of Bedwellty, taking his title from the seat that first sent him to "
        "Westminster. His wife Glenys shared his life in politics and in public service. The "
        "teacher of trade union studies from Tredegar, the town that showed Britain the way to the health service, had "
        "carried the values of his valleys to the highest offices of Britain and of Europe.[[cite:f13b-hansard-kinnock,f13b-hum-kinnock]]",
    ],
    cy=[
        "## Pum mlynedd ar hugain yn Nhŷ’r Cyffredin",
        "Clywyd llais Neil Kinnock yn Nhŷ’r Cyffredin am bron i chwarter canrif. Mae Hansard yn ei gofnodi’n Aelod dros "
        "Fedwellte o 18 Mehefin 1970 hyd 9 Mehefin 1983, ac yna dros Islwyn, yr un cymoedd dan enw newydd, hyd 20 Ionawr "
        "1995.[[cite:f13b-hansard-kinnock]]",
        "Yn y blynyddoedd hynny siaradodd 4,771 o weithiau. Roedd y cyntaf, ar 9 Gorffennaf 1970, ar gynllunio rhanbarthol "
        "a hyfforddi gweithwyr yng Nghymru; yr olaf, ar 12 Mai 1994, oedd ffarwél i gyfaill.[[cite:f13b-hansard-kinnock]]",
        "Yn 1974 ac 1975 bu’n ysgrifennydd seneddol preifat, ei gam cyntaf i swydd, ac o 1983 hyd 1992 bu’n Arweinydd yr Wrthblaid, yn wynebu’r llywodraeth ar draws y blwch dogfennau wythnos ar ôl wythnos ar ran y cymoedd a miliynau y tu hwnt iddynt.[[cite:f13b-hansard-kinnock]]",
        "## Ffarwél i John Smith",
        "Bu farw John Smith, a’i dilynodd yn arweinydd y Blaid Lafur, yn sydyn fore 12 Mai 1994, a’r prynhawn hwnnw "
        "cyfarfu’r Tŷ i dalu teyrnged iddo. Dywedodd Kinnock wrth y Tŷ ei fod yn galaru am ei annwyl fam-yng-nghyfraith, "
        "a fuasai farw’n sydyn y noson cynt, pan glywodd y newydd, a’i fod yn drallodus.[[cite:f13b-hansard-smith]]",
        "Mae ei eiriau’r diwrnod hwnnw ymhlith y gorau a lefarwyd erioed yn y Tŷ am gydweithiwr. Roedd John Smith, meddai, "
        "wedi arwain y mudiad ‘with distinction for all too short a time’, a gwyddai’r genedl fod ei alluoedd a’i ymdeimlad "
        "ffyrnig o gyfiawnder cymdeithasol yn dwyn grym uniondeb. Daliai argyhoeddiad heb obsesiwn; roedd ei "
        "egwyddorion i’w gweithredu, nid i addurno; a’i ddeallusrwydd gwych at ddefnydd ymarferol, nid yn addurn.[[cite:f13b-hansard-smith]]",
        "Yn fwy na dim cofiai hiwmor ei gyfaill, a ddangosai wydnwch dan bwysau a’r ddawn i weld bywyd yn ei gyd-destun. "
        "Gorffennodd â llinellau Shelley a ffarwél olaf: ‘We will long remember him; we will always be grateful for the "
        "joyful privilege of knowing John Smith.’ Dyna ei araith gofnodedig olaf yn Nhŷ’r Cyffredin.[[cite:f13b-hansard-smith,f13b-hansard-kinnock]]",
        "## Diwygio’r Comisiwn",
        "O fewn blwyddyn roedd ym Mrwsel, ac o 1999 ymgymerodd ag un o dasgau anoddaf Ewrop: fel yr Is-lywydd dros "
        "ddiwygio, fe’i gosodwyd i adnewyddu’r ffordd y rhedid y Comisiwn Ewropeaidd ei hun. Hwyr y daethai’r Comisiwn at "
        "newid o’r fath, heb ei gyffwrdd gan y diwygiadau a ysgubodd drwy’r gwasanaethau cyhoeddus yn yr 1980au a dechrau’r "
        "1990au.[[cite:f13b-uea-kinnock]]",
        "Roedd y rhaglen a arweiniodd, ym marn y gwyddonydd gwleidyddol Hussein Kassim, yn fwy cyflawn a radical, o "
        "ystyried maint a thasgau’r Comisiwn, na diwygio unrhyw weinyddiaeth arall. Cyfrifai Kassim hi’n gamp sylweddol i’r "
        "Comisiwn, ac yn arbennig i Neil Kinnock, yn fwy nodedig fyth o gofio cymhlethdod yr Undeb Ewropeaidd a’r amser byr "
        "y lluniwyd ac y cytunwyd y pecyn cyfan ynddo.[[cite:f13b-uea-kinnock]]",
        "## Caerdydd a’r Cyngor Prydeinig",
        "Wedi Ewrop rhoddodd ei amser i ddysg ac i’r byd. Bu’n cadeirio’r Cyngor Prydeinig, sy’n cludo iaith, celfyddydau ac "
        "addysg Prydain dramor, o 2004 hyd 2009, a hyd 2009 bu’n Llywydd Prifysgol Caerdydd, lle bu’n astudio’n ŵr ifanc.[[cite:f13b-hum-kinnock]]",
        "Eisteddai yn Nhŷ’r Arglwyddi yn Farwn Kinnock o Fedwellte, gan gymryd ei deitl o’r sedd a’i hanfonodd gyntaf i "
        "San Steffan. Rhannodd ei wraig Glenys ei fywyd ym myd gwleidyddiaeth a gwasanaeth cyhoeddus. "
        "Roedd athro astudiaethau undebau llafur o Dredegar, y dref a ddangosodd y ffordd i Brydain at y gwasanaeth iechyd, "
        "wedi cludo gwerthoedd ei gymoedd i swyddi uchaf Prydain ac Ewrop.[[cite:f13b-hansard-kinnock,f13b-hum-kinnock]]",
    ],
)

ADD["town:town-talgarth"] = dict(
    en=[
        "## The Borough of Blaenllynfi",
        "From the court of Brychan’s line and the church of Gwen, Talgarth went on to become a town. Its name, the end "
        "of the ridge or hill, is written Talgart in 1121, Talgard after 1130, and in its present form by 1203–08. It was "
        "the centre of a commote of the same name and then of a hundred, and the old church was most likely a mother "
        "church, served by a clas.[[cite:f13b-cpat-talgarth]]",
        "Early in the thirteenth century a new lordship, Blaenllynfi, was carved out of the great lordship of Brecon. "
        "Its castle stood at Castell Blaenllynfi below Bwlch, but Talgarth became its chief town, and sometimes the whole "
        "lordship was called by its name.[[cite:f13b-cpat-talgarth]]",
        "A borough at Talgarth is first named in 1286, and in 1291 or 1292 it was granted a market and a fair. In a survey "
        "of 1309 the town had 73 burgage plots, 60 of them with people living on them, and beside it lay the hamlet of "
        "Niweton, the new town. Its market was still held into the twentieth century.[[cite:f13b-cpat-talgarth]]",
        "## The Tower by the Bridge",
        "The most striking old building of the town stands on the east bank of the River Ennig, beside the bridge. The "
        "Tower House may go back to the fourteenth century, and it has long been seen as a strong tower guarding the "
        "crossing of the river. In later years it served as the prison of the borough.[[cite:f13b-cpat-talgarth]]",
        "One authority sees it rather as a mark of standing, raised by a Welsh family on the rise, perhaps Rhys ap Hywel "
        "or one of his descendants. Either way it tells of the Cymry of the vale holding their own in the borough. The "
        "bridge beside it may first have been built late in the Middle Ages, though it has been rebuilt since.[[cite:f13b-cpat-talgarth]]",
        "The church, too, was rebuilt in those centuries. Its nave and chancel are thought to date from about 1400, with "
        "older fabric still in them, and the west tower and the porch are of the fifteenth century. Inside are a "
        "cross-slab of the late thirteenth century and fragments of the old rood screen.[[cite:f13b-cpat-talgarth]]",
        "## Streets, Fields and the Mill",
        "Part of Talgarth was laid out as a planned town, with three parallel streets, The Bank, Chapel Street, now Back "
        "Lane, and Tower Lane, running east and downhill from the church. Its market place, now built over, lay just "
        "outside the west gate of the churchyard.[[cite:f13b-cpat-talgarth]]",
        "Digging in 1997 and 1998 in the field east of the churchyard found three phases of life there between the late "
        "twelfth and the early fifteenth centuries, with crops being processed on the spot and metal worked close by. "
        "Around the town lay its open fields, Brier Common Field and Lowest Common Field west of the Ennig and Red "
        "Common Field north of the church, and some of their strips survived into the eighteenth century.[[cite:f13b-cpat-talgarth]]",
        "At the bottom of The Bank stands the town mill, where corn may have been ground since the Middle Ages; the "
        "present mill is of the mid-eighteenth century. Near it are the Radnor Arms, a house of the late Middle Ages that "
        "became an inn, and Great House by the river, built about 1750. The Elms, on the north side of the town, a "
        "house of the late sixteenth or early seventeenth century on the plan of a long house, is the only dwelling recorded "
        "from before the middle of the eighteenth century. So the town where Howell Harris heard the call "
        "keeps, in its streets and stones, the long story of the borough that grew around Gwen’s church.[[cite:f13b-cpat-talgarth]]",
    ],
    cy=[
        "## Bwrdeistref Blaenllynfi",
        "O lys llinach Brychan ac eglwys Gwen, aeth Talgarth ymlaen i fod yn dref. Ysgrifennir ei henw, pen y grib neu’r "
        "bryn, yn Talgart yn 1121, Talgard wedi 1130, ac ar ei ffurf bresennol erbyn 1203–08. Roedd yn ganolfan cwmwd o’r "
        "un enw ac yna cantref, a mam-eglwys oedd yr hen eglwys yn ôl pob tebyg, a gwasanaethid hi gan glas.[[cite:f13b-cpat-talgarth]]",
        "Ar ddechrau’r drydedd ganrif ar ddeg torrwyd arglwyddiaeth newydd, Blaenllynfi, o arglwyddiaeth fawr Brycheiniog. "
        "Safai ei chastell yng Nghastell Blaenllynfi islaw’r Bwlch, ond Talgarth a ddaeth yn brif dref iddi, a gelwid yr "
        "arglwyddiaeth gyfan weithiau ar ei henw.[[cite:f13b-cpat-talgarth]]",
        "Enwir bwrdeistref yn Nhalgarth gyntaf yn 1286, ac yn 1291 neu 1292 rhoddwyd iddi hawl i farchnad a ffair. Mewn "
        "arolwg o 1309 roedd gan y dref 73 o leiniau bwrdais, 60 ohonynt â phobl yn byw arnynt, a gerllaw roedd pentrefan "
        "Niweton, y dref newydd. Cynhelid ei marchnad o hyd hyd yr ugeinfed ganrif.[[cite:f13b-cpat-talgarth]]",
        "## Y tŵr ger y bont",
        "Mae hen adeilad mwyaf trawiadol y dref ar lan ddwyreiniol afon Ennig, ger y bont. Gall y Tŵr fynd yn ôl i’r "
        "bedwaredd ganrif ar ddeg, ac ers tro fe’i gwelir yn dŵr cadarn yn gwarchod croesfan yr afon. Yn ddiweddarach bu’n "
        "garchar i’r fwrdeistref.[[cite:f13b-cpat-talgarth]]",
        "Mae un awdurdod yn ei weld yn hytrach yn arwydd o statws, a godwyd gan deulu Cymreig ar i fyny, Rhys ap Hywel neu "
        "un o’i ddisgynyddion efallai. Y naill ffordd neu’r llall mae’n sôn am Gymry’r dyffryn yn dal eu tir yn y "
        "fwrdeistref. Efallai i’r bont wrth ei ochr gael ei chodi gyntaf ddiwedd yr Oesoedd Canol, er iddi gael ei hailgodi "
        "wedyn.[[cite:f13b-cpat-talgarth]]",
        "Ailgodwyd yr eglwys hefyd yn y canrifoedd hynny. Credir bod ei chorff a’i changell yn dyddio o tua 1400, gyda "
        "gwaith hŷn ynddynt o hyd, ac mae’r tŵr gorllewinol a’r cyntedd o’r bymthegfed ganrif. Y tu mewn mae slab croes o "
        "ddiwedd y drydedd ganrif ar ddeg a darnau o’r hen groglen.[[cite:f13b-cpat-talgarth]]",
        "## Strydoedd, caeau a’r felin",
        "Gosodwyd rhan o Dalgarth yn dref gynlluniedig, â thair stryd gyfochrog, The Bank, Chapel Street, Back Lane erbyn "
        "hyn, a Tower Lane, yn rhedeg tua’r dwyrain ac i lawr o’r eglwys. Safai ei marchnadfa, sydd wedi’i chodi drosti "
        "bellach, y tu allan i borth gorllewinol y fynwent.[[cite:f13b-cpat-talgarth]]",
        "Cafodd cloddio yn 1997 ac 1998 yn y cae i’r dwyrain o’r fynwent dri chyfnod o fywyd yno rhwng diwedd y ddeuddegfed "
        "ganrif a dechrau’r bymthegfed, gyda chnydau’n cael eu trin yn y fan a metel yn cael ei weithio gerllaw. O gwmpas y "
        "dref roedd ei chaeau agored, Brier Common Field a Lowest Common Field i’r gorllewin o’r Ennig a Red Common Field "
        "i’r gogledd o’r eglwys, a goroesodd rhai o’u lleiniau hyd y ddeunawfed ganrif.[[cite:f13b-cpat-talgarth]]",
        "Ar waelod The Bank saif melin y dref, lle bu malu ŷd efallai ers yr Oesoedd Canol; o ganol y ddeunawfed ganrif y "
        "mae’r felin bresennol. Gerllaw mae’r Radnor Arms, tŷ o ddiwedd yr Oesoedd Canol a drodd yn dafarn, a Great House "
        "ger yr afon, a godwyd tua 1750. Y mae The Elms, ar ochr ogleddol y dref, tŷ o ddiwedd yr unfed ganrif ar bymtheg "
        "neu ddechrau’r ail ganrif ar bymtheg ar gynllun tŷ hir, yn unig annedd a gofnodwyd o’r cyfnod cyn canol y "
        "ddeunawfed ganrif. Felly mae’r dref lle clywodd Howell Harris yr alwad yn cadw, yn ei strydoedd a’i "
        "meini, stori hir y fwrdeistref a dyfodd o gwmpas eglwys Gwen.[[cite:f13b-cpat-talgarth]]",
    ],
)

ADD["person:gareth-bale"] = dict(
    en=[
        "## Captain in Qatar",
        "The free kick against Ukraine that took Wales back to the World Cup was only the start. In Qatar Gareth Bale led "
        "his country out as captain, and on 21 November 2022, in the first match, against the United States, it was he "
        "who scored the goal that earned Wales a 1–1 draw, their first World Cup goal since 1958.[[cite:f13b-lafc-bale,f13b-mls-bale]]",
        "His last match for Wales came eight days later, against England on 29 November, when he played the first half. "
        "He had first pulled on the red shirt in 2006, and across those years he played 111 times for his country, and "
        "helped to take Wales to the 2022 World Cup and to the last sixteen of the European Championship of 2020.[[cite:f13b-lafc-bale]]",
        "## The Road from Southampton",
        "Long before those last games, the boy from Cardiff had made his way through the English game. He made his professional debut for Southampton in 2006, at sixteen, and moved to Tottenham Hotspur the next year. In six seasons at Spurs, from 2007 to 2013, he scored 42 goals in 146 Premier League games, and in 2011 he was named in the UEFA Team of the Year, among the finest players in Europe.[[cite:f13b-lafc-bale]]",
        "From there he went to Madrid, and in nine years in Spain he won trophy after trophy, five Champions Leagues among them. It was one of the great careers in the history of the game, and he played every part of it as a proud son of Wales.[[cite:f13b-lafc-bale]]",
        "## The Header in Los Angeles",
        "In June 2022, after nine years with Real Madrid, Bale joined Los Angeles FC in Major League Soccer. He played 13 "
        "times for the club and scored three goals, and one of them will be remembered there for ever.[[cite:f13b-lafc-bale]]",
        "In the MLS Cup Final of 2022 against the Philadelphia Union, Los Angeles were a goal down and a man short deep "
        "into extra time. In the 128th minute Bale rose to head the equaliser and send the match to penalties, and Los "
        "Angeles won the shootout to take the club’s first MLS Cup. Many called it the greatest game the league had "
        "seen, and for Bale it was the Hollywood ending to his club career that most players can only dream of.[[cite:f13b-lafc-bale,f13b-mls-bale]]",
        "The club’s general manager, John Thorrington, said that Bale had come to Los Angeles to win championships, and "
        "that, as he had done everywhere else in his career, he had succeeded. He called him one of the most talented, "
        "dynamic and exciting players of his generation.[[cite:f13b-lafc-bale]]",
        "## Time for the Next Stage",
        "On 9 January 2023, at the age of 33, Bale announced that he was retiring from football, after a career of "
        "eighteen years. He left the game as one of the most decorated players of his age: five times a winner of the "
        "Champions League, and the winner of 21 trophies from 2013 alone.[[cite:f13b-lafc-bale]]",
        "In all he scored 186 goals for his clubs in 554 games, most of them for Tottenham and Real Madrid, and he had a "
        "gift for the biggest moments. In 2012 he had joined Cristiano Ronaldo as only the second player ever to be named "
        "the PFA Player of the Year, the PFA Young Player of the Year and the Football Writers’ Footballer of the Year in "
        "the same season.[[cite:f13b-mls-bale,f13b-lafc-bale]]",
        "Los Angeles sent its best wishes to Gareth, his wife Emma and their family. And in Wales the boy from "
        "Whitchurch, who began with a rule that he could use only his right foot in school games, is remembered as the "
        "captain who carried his country back to the world stage.[[cite:f13b-lafc-bale]]",
    ],
    cy=[
        "## Capten yn Qatar",
        "Dim ond y dechrau oedd y gic rydd yn erbyn Wcráin a aeth â Chymru’n ôl i Gwpan y Byd. Yn Qatar arweiniodd Gareth "
        "Bale ei wlad i’r maes yn gapten, ac ar 21 Tachwedd 2022, yn y gêm gyntaf, yn erbyn yr Unol Daleithiau, ef a "
        "sgoriodd y gôl a enillodd gêm gyfartal 1–1 i Gymru, eu gôl gyntaf yng Nghwpan y Byd ers 1958.[[cite:f13b-lafc-bale,f13b-mls-bale]]",
        "Daeth ei gêm olaf i Gymru wyth diwrnod yn ddiweddarach, yn erbyn Lloegr ar 29 Tachwedd, pan chwaraeodd yr hanner "
        "cyntaf. Gwisgodd y crys coch gyntaf yn 2006, a thros y blynyddoedd hynny chwaraeodd 111 o weithiau dros ei wlad, a "
        "helpu i fynd â Chymru i Gwpan y Byd 2022 ac i’r un ar bymtheg olaf ym Mhencampwriaeth Ewrop 2020.[[cite:f13b-lafc-bale]]",
        "## Y ffordd o Southampton",
        "Ymhell cyn y gemau olaf hynny, roedd y bachgen o Gaerdydd wedi gwneud ei ffordd drwy’r gêm yn Lloegr. Chwaraeodd yn broffesiynol gyntaf i Southampton yn 2006, yn un ar bymtheg oed, a symud i Tottenham Hotspur y flwyddyn wedyn. Mewn chwe thymor gyda Spurs, o 2007 hyd 2013, sgoriodd 42 gôl mewn 146 o gemau’r Uwch Gynghrair, ac yn 2011 fe’i henwyd yn Nhîm y Flwyddyn UEFA, ymhlith chwaraewyr gorau Ewrop.[[cite:f13b-lafc-bale]]",
        "Oddi yno aeth i Madrid, ac mewn naw mlynedd yn Sbaen enillodd dlws ar ôl tlws, pum Cynghrair y Pencampwyr yn eu plith. Roedd yn un o yrfaoedd mawr hanes y gêm, a chwaraeodd bob rhan ohoni’n fab balch i Gymru.[[cite:f13b-lafc-bale]]",
        "## Y peniad yn Los Angeles",
        "Ym Mehefin 2022, wedi naw mlynedd gyda Real Madrid, ymunodd Bale â Los Angeles FC yn Major League Soccer. "
        "Chwaraeodd 13 o weithiau i’r clwb a sgorio tair gôl, a chofir un ohonynt yno am byth.[[cite:f13b-lafc-bale]]",
        "Yn Rownd Derfynol Cwpan MLS 2022 yn erbyn y Philadelphia Union, roedd Los Angeles gôl ar ei hôl hi a dyn yn brin "
        "yn ddwfn yn yr amser ychwanegol. Yn y 128fed munud cododd Bale i benio’r gôl i unioni’r sgôr ac anfon y gêm i "
        "giciau o’r smotyn, ac enillodd Los Angeles y ciciau i gipio Cwpan MLS cyntaf y clwb. Galwodd llawer hi’r gêm orau "
        "a welsai’r gynghrair, ac i Bale dyna ddiweddglo Hollywood i’w yrfa clwb na all y rhan fwyaf o chwaraewyr ond breuddwydio amdano.[[cite:f13b-lafc-bale,f13b-mls-bale]]",
        "Dywedodd rheolwr cyffredinol y clwb, John Thorrington, fod Bale wedi dod i Los Angeles i ennill pencampwriaethau, "
        "ac iddo, fel ym mhob man arall yn ei yrfa, lwyddo. Galwodd ef yn un o chwaraewyr mwyaf dawnus, egnïol a chyffrous "
        "ei genhedlaeth.[[cite:f13b-lafc-bale]]",
        "## Amser i’r cam nesaf",
        "Ar 9 Ionawr 2023, yn 33 oed, cyhoeddodd Bale ei fod yn ymddeol o bêl-droed, wedi gyrfa o ddeunaw mlynedd. Gadawodd "
        "y gêm yn un o chwaraewyr mwyaf llwyddiannus ei oes: enillydd Cynghrair y Pencampwyr bum gwaith, ac enillydd 21 o "
        "dlysau o 2013 ymlaen yn unig.[[cite:f13b-lafc-bale]]",
        "I gyd sgoriodd 186 o goliau i’w glybiau mewn 554 o gemau, y rhan fwyaf i Tottenham a Real Madrid, ac roedd ganddo "
        "ddawn at y munudau mwyaf. Yn 2012 ymunodd â Cristiano Ronaldo yn ddim ond yr ail chwaraewr erioed i’w enwi’n "
        "Chwaraewr y Flwyddyn y PFA, Chwaraewr Ifanc y Flwyddyn y PFA a Phêl-droediwr y Flwyddyn y Gohebwyr Pêl-droed yn yr "
        "un tymor.[[cite:f13b-mls-bale,f13b-lafc-bale]]",
        "Anfonodd Los Angeles ei dymuniadau gorau i Gareth, ei wraig Emma a’u teulu. Ac yng Nghymru cofir y bachgen o’r "
        "Eglwys Newydd, a ddechreuodd â rheol na châi ddefnyddio ond ei droed dde mewn gemau ysgol, fel y capten a gludodd "
        "ei wlad yn ôl i lwyfan y byd.[[cite:f13b-lafc-bale]]",
    ],
)

ADD["battle:meurig849"] = dict(
    en=[
        "## The Great Dyke",
        "Meurig fell on a frontier that had been marked out long before his day. Asser, the scholar of St Davids, wrote "
        "of Offa, king of Mercia, as ‘a certain valiant king, who was dreaded by all the neighboring kings and states’, "
        "and he said that ‘it was he who had the great dike made from sea to sea between Wales and Mercia’.[[cite:f13b-asser-14]]",
        "His translator, Albert Cook, added that the dyke ran from the mouth of the Dee to the mouth of the Severn. Along "
        "all that length the kingdoms of the Cymry faced the Mercians, and in the generations after Offa it was against "
        "Mercia, and against the West Saxons whom the Mercians called to their aid, that the border kingdoms kept up "
        "the long struggle which the annals record year by year.[[cite:f13b-asser-14,b3b-lloyd-sea]]",
        "## Gwent in Meurig’s Day",
        "The annal gives Meurig no kingdom, but this page ties him to Gwent, and Gwent in these years had a strong line "
        "of kings. In 848, the year before Meurig fell, Ithel, king of Gwent, was killed by the men of Brycheiniog, and "
        "he seems to have been the last of his line.[[cite:b3b-wcd-ithel,b3b-ac-meurig]]",
        "After him, it seems, came Meurig ab Arthfael, whom the historian Wendy Davies counts king of Gwent from 848 to "
        "874. In the Book of Llandaf he stands as witness to charters together with his sons, and his death is recorded "
        "under 873, which is to say 874.[[cite:b3b-wcd-ithel]]",
        "So the fall of one Meurig in 849 came in the first years of the reign of another, and Gwent kept its king. "
        "Meurig ab Arthfael ruled on for a quarter of a century, through all the troubles that pressed on Wales from "
        "the east and from the sea.[[cite:b3b-wcd-ithel,b3b-ac-meurig]]",
        "## The Sons of Meurig and King Alfred",
        "Asser names the sons of Meurig ab Arthfael. When he wrote, he said, ‘all the countries in South Wales belonged "
        "to King Alfred’, and among the kings who had sought his lordship were ‘Brochmail and Fernmail, sons of Mouric, "
        "kings of Gwent’: Brochwel and Ffernfael, who ruled Gwent after their father.[[cite:f13b-asser-79,b3b-asser-80,b3b-wcd-ithel]]",
        "They came, Asser says, ‘compelled by the violence and tyranny of Ealdorman Æthelred and of the Mercians’, and "
        "of their own accord they sought out Alfred, ‘that they might enjoy rule and protection from him against their "
        "enemies’. Beside them came Hywel ap Rhys, king of Glywysing, for the same cause.[[cite:b3b-asser-80]]",
        "So the old quarrel with Mercia ran on into a second generation. Meurig fell to the Saxons in 849; a generation "
        "later the kings of Gwent were still facing the Mercians, and they turned to Wessex so that they might go on "
        "ruling their own land.[[cite:b3b-asser-80,b3b-ac-meurig]]",
        "## The Book That Kept His Name",
        "Meurig’s name has come down to us in the oldest copy of the Welsh Annals, in the Harleian manuscript 3859. In "
        "it the Latin annals follow a copy of the History of the Britons, and after them come the genealogies of the "
        "princes of Wales and of the Old North, a list of the cities of Britain and the Wonders of Britain.[[cite:g34-lloyd-harl]]",
        "Scholars have dated the manuscript itself to the tenth, the eleventh or the early twelfth century, but it was "
        "copied from an older book of the end of the tenth century: its chief pedigree is that of Owain ap Hywel Dda, "
        "and the annals end in his reign.[[cite:g34-lloyd-harl]]",
        "Asser, who came to Alfred ‘out of the furthest coasts of Western Wales’, called the archbishop of St Davids, "
        "Nobis, ‘my relative’. Under 873 the same annals that tell of Meurig’s fall record that ‘Nobis the bishop and "
        "Meurig die’. Through the care of the learned men of Wales, who set down the deaths of their own people year "
        "after year, the Meurig who fell to the Saxons in 849 is remembered still.[[cite:f13b-asser-79,b3b-ac-meurig]]",
    ],
    cy=[
        "## Y clawdd mawr",
        "Syrthiodd Meurig ar ffin a farciwyd ymhell cyn ei ddydd. Ysgrifennodd Asser, ysgolhaig Tyddewi, am Offa, brenin "
        "Mersia, fel ‘brenin dewr a ofnid gan yr holl frenhinoedd a’r gwladwriaethau cyfagos’, a dywedodd mai ‘ef a barodd "
        "wneud y clawdd mawr o fôr i fôr rhwng Cymru a Mersia’.[[cite:f13b-asser-14]]",
        "Ychwanegodd ei gyfieithydd, Albert Cook, fod y clawdd yn rhedeg o aber Dyfrdwy i aber Hafren. Ar hyd yr holl "
        "ffin honno wynebai teyrnasoedd y Cymry y Mersiaid, ac yn y cenedlaethau wedi Offa yn erbyn Mersia, ac yn erbyn "
        "Gwŷr Wessex y galwai’r Mersiaid arnynt am help, y cynhaliodd teyrnasoedd y gororau’r frwydr hir a gofnodir gan "
        "yr annalau flwyddyn ar ôl blwyddyn.[[cite:f13b-asser-14,b3b-lloyd-sea]]",
        "## Gwent yn nyddiau Meurig",
        "Nid yw’r annal yn rhoi teyrnas i Feurig, ond mae’r dudalen hon yn ei gysylltu â Gwent, ac roedd gan Went yn y "
        "blynyddoedd hyn linach gref o frenhinoedd. Yn 848, y flwyddyn cyn i Feurig syrthio, lladdwyd Ithel, brenin Gwent, "
        "gan wŷr Brycheiniog, ac ymddengys mai ef oedd olaf ei linach.[[cite:b3b-wcd-ithel,b3b-ac-meurig]]",
        "Ar ei ôl, mae’n debyg, daeth Meurig ab Arthfael, y mae’r hanesydd Wendy Davies yn ei gyfrif yn frenin Gwent o 848 "
        "hyd 874. Yn Llyfr Llandaf mae’n dyst i siarteri ynghyd â’i feibion, a chofnodir ei farw dan 873, sef 874.[[cite:b3b-wcd-ithel]]",
        "Felly daeth cwymp un Meurig yn 849 ym mlynyddoedd cyntaf teyrnasiad un arall, a chadwodd Gwent ei brenin. "
        "Teyrnasodd Meurig ab Arthfael am chwarter canrif wedyn, drwy’r holl helbulon a bwysai ar Gymru o’r dwyrain ac "
        "o’r môr.[[cite:b3b-wcd-ithel,b3b-ac-meurig]]",
        "## Meibion Meurig a’r Brenin Alffred",
        "Mae Asser yn enwi meibion Meurig ab Arthfael. Pan ysgrifennai, meddai, ‘perthynai holl wledydd y De i’r Brenin "
        "Alffred’, ac ymhlith y brenhinoedd a geisiodd ei arglwyddiaeth roedd ‘Brochmail a Fernmail, meibion Mouric, "
        "brenhinoedd Gwent’: Brochwel a Ffernfael, a deyrnasodd ar Went ar ôl eu tad.[[cite:f13b-asser-79,b3b-asser-80,b3b-wcd-ithel]]",
        "Daethant, medd Asser, ‘dan orfodaeth trais a gormes yr Ealdorman Æthelred a’r Mersiaid’, ac o’u gwirfodd ceisiasant "
        "Alffred, ‘er mwyn cael teyrnasu a chael nawdd ganddo rhag eu gelynion’. Gyda hwy daeth Hywel ap Rhys, brenin "
        "Glywysing, am yr un rheswm.[[cite:b3b-asser-80]]",
        "Felly parhaodd yr hen gweryl â Mersia i ail genhedlaeth. Syrthiodd Meurig i’r Saeson yn 849; genhedlaeth yn "
        "ddiweddarach roedd brenhinoedd Gwent yn dal i wynebu’r Mersiaid, a throesant at Wessex er mwyn dal i deyrnasu ar "
        "eu tir eu hunain.[[cite:b3b-asser-80,b3b-ac-meurig]]",
        "## Y llyfr a gadwodd ei enw",
        "Daeth enw Meurig i lawr atom yn y copi hynaf o Annales Cambriae, yn llawysgrif Harley 3859. Ynddi daw’r annalau "
        "Lladin ar ôl copi o’r Historia Brittonum, ac ar eu hôl hwy achau tywysogion Cymru a’r Hen Ogledd, rhestr o "
        "ddinasoedd Prydain a Rhyfeddodau Prydain.[[cite:g34-lloyd-harl]]",
        "Mae ysgolheigion wedi dyddio’r llawysgrif ei hun i’r ddegfed, yr unfed ar ddeg neu ddechrau’r ddeuddegfed ganrif, "
        "ond fe’i copïwyd o lyfr hŷn o ddiwedd y ddegfed ganrif: ach Owain ap Hywel Dda yw ei phrif ach, ac mae’r annalau’n "
        "dod i ben yn ei deyrnasiad ef.[[cite:g34-lloyd-harl]]",
        "Galwodd Asser, a ddaeth at Alffred ‘o eithaf glannau Gorllewin Cymru’, archesgob Tyddewi, Nobis, yn ‘fy "
        "ngherant’. Dan 873 mae’r un annalau sy’n sôn am gwymp Meurig yn cofnodi ‘Bu farw Nobis yr esgob a Meurig’. "
        "Trwy ofal gwŷr dysgedig Cymru, a gofnododd farwolaethau eu pobl eu hunain flwyddyn ar ôl blwyddyn, cofir o hyd "
        "am y Meurig a syrthiodd i’r Saeson yn 849.[[cite:f13b-asser-79,b3b-ac-meurig]]",
    ],
)

ADD["town:town-penrhyndeudraeth"] = dict(
    en=[
        "## The Battle of Bron-yr-Erw",
        "The headland between the two beaches has seen more than travellers crossing the sands. In 1073, Samuel Lewis "
        "tells, at a place called Bron-yr-Erw, on the point of land that divides the estuaries of the Traeth Bach and "
        "the Traeth Mawr, a battle was fought for the crown of Gwynedd.[[cite:f13b-lewis-traethau]]",
        "On one side stood Trahaearn ap Caradog, who then ruled North Wales; on the other Gruffudd ap Cynan, who had come "
        "over from Môn to claim the kingdom of his fathers and had pushed into the heart of Trahaearn’s land. That day "
        "the fight went against Gruffudd, and he was forced to go back to Anglesey.[[cite:f13b-lewis-traethau]]",
        "The headland was remembered, too, for the house of Gruffudd’s line. In that part of the parish called "
        "Penrhyndeudraeth, Lewis records, there was said to have stood a castle belonging to one of the sons of Owain "
        "Gwynedd, Gruffudd’s son, and in 1188 Gerald of Wales, as told above, found a new stone castle here in the hands "
        "of the sons of Cynan.[[cite:f13b-lewis-traethau,g04-dwb-owaingwynedd]]",
        "## A Parish of Sands and Lakes",
        "In Lewis’s day Penrhyndeudraeth was not a parish of its own. It was the part, north of the Traeth Bach, of the "
        "parish of Llanfihangel-y-traethau, St Michael of the sands, which took its name from the estuary of the Dwyryd, "
        "and the headland was ‘very thickly inhabited’.[[cite:f13b-lewis-traethau]]",
        "The road from Harlech crossed the sands to Tremadog close by. The parish ran to six or seven thousand acres of "
        "hill and flat land, with small lakes in it, the largest of them Llyn y Fedw and Llyn Eiddaw. By an act of 1806 "
        "its common and waste were enclosed, and 1,365 acres were shared out; marshes that the tides of the Traeth Bach "
        "had flooded were taken in as well.[[cite:f13b-lewis-traethau]]",
        "In the churchyard of the parish stands a stone six feet high, of the Norman period, with an inscription in "
        "Latin: ‘Hic est sepulcrum Wleder matris Odelev, qui primum edificavit hanc ecclesiam, in tempore Wini regis’, "
        "here is the grave of Wleder, mother of Odelev, who first built this church, in the time of King Wini. It "
        "keeps the name of a woman who built a church on these shores long before the parish records began.[[cite:f13b-lewis-traethau]]",
        "## The Bishop from the Hendre",
        "Out of this parish came one of the most learned Welshmen of his age. Humphrey Humphreys was born on 24 November "
        "1648, the eldest son of Richard Humphreys of the Hendre, Penrhyndeudraeth. He went to school at Oswestry and "
        "Bangor and then to Jesus College, Oxford, and on the day he was ordained, in 1670, he was made rector of "
        "Llanfrothen, close to home.[[cite:f13b-dwb-humphreys,f13b-lewis-traethau]]",
        "He became dean of Bangor in 1680 and bishop of Bangor in 1689, and much against his will he was moved to "
        "Hereford in 1701, where he died in 1712. As dean he set the diocese in order and rebuilt the deanery; as bishop "
        "he sent out his questions to the parishes in Cymraeg, in 1690, and he was the leading supporter in North Wales of "
        "the Society for Promoting Christian Knowledge, urging his clergy to meet every month and to be wholesome examples to their flocks.[[cite:f13b-dwb-humphreys]]",
        "Above all he loved the language and the past of his country. Edward Lhuyd called him ‘incomparably the best "
        "skill’d in our Antiquities of any person in Wales’, the poets Edward Morris and Owen Gruffydd sang cywyddau in "
        "his honour, and the prose writers Ellis Wynne and Samuel Williams dedicated their books to him. So the headland of the "
        "two beaches, the land of Gwilym Deudraeth and of Stephen Shôn Jones the harpist, gave Wales a bishop who was "
        "its finest scholar of his day.[[cite:f13b-dwb-humphreys]]",
    ],
    cy=[
        "## Brwydr Bron-yr-Erw",
        "Gwelodd y penrhyn rhwng y ddau draeth fwy na theithwyr yn croesi’r tywod. Yn 1073, medd Samuel Lewis, mewn lle o’r "
        "enw Bron-yr-Erw, ar y trwyn o dir sy’n gwahanu aberoedd y Traeth Bach a’r Traeth Mawr, ymladdwyd brwydr am goron "
        "Gwynedd.[[cite:f13b-lewis-traethau]]",
        "Ar un ochr safai Trahaearn ap Caradog, a deyrnasai ar Wynedd ar y pryd; ar y llall Gruffudd ap Cynan, a ddaethai "
        "drosodd o Fôn i hawlio teyrnas ei dadau ac a wthiodd i berfedd tir Trahaearn. Y diwrnod hwnnw aeth y frwydr yn "
        "erbyn Gruffudd, a bu’n rhaid iddo ddychwelyd i Fôn.[[cite:f13b-lewis-traethau]]",
        "Cofid y penrhyn hefyd am dylwyth Gruffudd. Yn y rhan honno o’r plwyf a elwir Penrhyndeudraeth, medd Lewis, "
        "dywedid i gastell sefyll a berthynai i un o feibion Owain Gwynedd, mab Gruffudd, ac yn 1188 cafodd Gerallt "
        "Gymro, fel y dywedwyd uchod, gastell carreg newydd yma yn nwylo meibion Cynan.[[cite:f13b-lewis-traethau,g04-dwb-owaingwynedd]]",
        "## Plwyf o draethau a llynnoedd",
        "Yn nyddiau Lewis nid oedd Penrhyndeudraeth yn blwyf ar ei ben ei hun. Hon oedd y rhan, i’r gogledd o’r Traeth Bach, "
        "o blwyf Llanfihangel-y-traethau, a gymerai ei enw o aber y Ddwyryd, ac roedd y penrhyn ‘very thickly "
        "inhabited’, yn llawn pobl.[[cite:f13b-lewis-traethau]]",
        "Croesai’r ffordd o Harlech y traethau i Dremadog gerllaw. Ymestynnai’r plwyf i chwech neu saith mil o erwau o fryn "
        "a thir gwastad, a llynnoedd bychain ynddo, y mwyaf ohonynt Llyn y Fedw a Llyn Eiddaw. Trwy ddeddf 1806 caewyd ei "
        "gomin a’i dir diffaith, a rhannwyd 1,365 erw; cymerwyd i mewn hefyd gorsydd a orlifid gan lanw’r Traeth Bach.[[cite:f13b-lewis-traethau]]",
        "Ym mynwent y plwyf saif carreg chwe throedfedd o uchder, o’r cyfnod Normanaidd, ac arni arysgrif yn Lladin: ‘Hic "
        "est sepulcrum Wleder matris Odelev, qui primum edificavit hanc ecclesiam, in tempore Wini regis’, dyma fedd "
        "Wleder, mam Odelev, a gododd yr eglwys hon gyntaf, yn amser y Brenin Wini. Mae’n "
        "cadw enw gwraig a gododd eglwys ar y glannau hyn ymhell cyn dechrau cofnodion y plwyf.[[cite:f13b-lewis-traethau]]",
        "## Yr esgob o’r Hendre",
        "O’r plwyf hwn daeth un o Gymry mwyaf dysgedig ei oes. Ganed Humphrey Humphreys ar 24 Tachwedd 1648, mab hynaf "
        "Richard Humphreys o’r Hendre, Penrhyndeudraeth. Aeth i’r ysgol yng Nghroesoswallt a Bangor ac yna i Goleg Iesu, "
        "Rhydychen, ac ar ddiwrnod ei ordeinio, yn 1670, fe’i gwnaed yn rheithor Llanfrothen, yn agos i’w gartref.[[cite:f13b-dwb-humphreys,f13b-lewis-traethau]]",
        "Daeth yn ddeon Bangor yn 1680 ac yn esgob Bangor yn 1689, ac yn groes iawn i’w ewyllys fe’i symudwyd i Henffordd "
        "yn 1701, lle bu farw yn 1712. Fel deon rhoddodd drefn ar yr esgobaeth ac ailgodi’r ddeoniaeth; fel esgob anfonodd "
        "ei holiadau i’r plwyfi yn Gymraeg, yn 1690, a bu’n brif gefnogwr yn y Gogledd i’r Gymdeithas er Taenu Gwybodaeth Gristnogol, gan annog ei glerigwyr i gyfarfod bob mis a bod yn "
        "esiamplau iachus i’w praidd.[[cite:f13b-dwb-humphreys]]",
        "Yn fwy na dim carai iaith a gorffennol ei wlad. Galwodd Edward Lhuyd ef y mwyaf hyddysg o neb yng Nghymru yn "
        "hynafiaethau’r wlad, canodd y beirdd Edward Morris ac Owen Gruffydd gywyddau iddo, a chyflwynodd yr awduron rhyddiaith Ellis Wynne a "
        "Samuel Williams eu llyfrau iddo. Felly rhoddodd penrhyn y ddau draeth, bro Gwilym Deudraeth a Stephen "
        "Shôn Jones y telynor, esgob i Gymru a oedd yn ysgolhaig gorau ei ddydd.[[cite:f13b-dwb-humphreys]]",
    ],
)

ADD["trail:world"] = dict(
    en=[
        "## Beulah in the Alleghenies",
        "The Welsh Tract and Y Wladfa were not the only lands the Cymry tried to make their own. A century after the "
        "Quakers sailed, Morgan John Rhys, born in 1760 at Graddfa near Llanbradach, set out to found a Welsh home in "
        "the new United States.[[cite:f13b-dwb-mjrhys]]",
        "He had been a Baptist minister at Pen-y-garn near Pontypool, and in 1793 he began a magazine in Cymraeg, Y "
        "Cylchgrawn Cymraeg, in which he spoke out against the slave trade and for schools. He was the first to call for "
        "a system of Sunday schools in Wales, and he wanted children taught English through their mother tongue.[[cite:f13b-dwb-mjrhys]]",
        "He landed at New York on 12 October 1794 and travelled through the southern and north-western states, preaching on "
        "peace, the ending of slavery, and freedom of religion and of politics. He founded a Welsh emigration society, "
        "and in 1798 he bought a great tract of land in the Alleghany mountains of Pennsylvania. He named it Cambria, "
        "and on it he founded a town called Beulah.[[cite:f13b-dwb-mjrhys]]",
        "He brought many settlers from Wales there and worked among them without rest, building houses, preaching, "
        "publishing a newspaper, The Western Sky, and opening a library. He died at Somerset, Pennsylvania, on 7 September "
        "1804, and his writings show a consuming love of liberty and of the weak and the oppressed.[[cite:f13b-dwb-mjrhys]]",
        "## The Town on the Steppe",
        "If Morgan John Rhys carried Welsh faith to America, John Hughes carried Welsh iron to the far east of Europe. "
        "He was born at Merthyr Tydfil and learned his trade at the Cyfarthfa ironworks, and after Ebbw Vale and Newport "
        "he became manager of the Millwall iron works in London, where his new ways of making steel won him a name as far "
        "away as Russia.[[cite:f13b-dwb-jhughes]]",
        "Russia then had few railways and had to buy its iron and steel from Merthyr and Dowlais at great cost. It invited "
        "Hughes to build works of its own. He travelled the length and breadth of the land, and chose a lonely spot on "
        "the steppe of the Donets basin, with the iron ore of Krivoi Rog and the port of Taganrog within reach.[[cite:f13b-dwb-jhughes]]",
        "In 1869 he formed the New Russia Company, and within a few years a large town had grown up for the workmen, "
        "called Hughesovka after him. Many ironworkers came out with him from Merthyr, Dowlais and Rhymney, and the works "
        "became the heart of the great industrial district of the Don basin. After his death in 1889 his four sons carried "
        "on the work.[[cite:f13b-dwb-jhughes]]",
        "## The Man Behind the Message",
        "The trail’s message of peace has a founder too. Gwilym Davies was born on 24 March 1879 at Cwmfelin, Bedlinog, "
        "and served as a Baptist minister in Pembrokeshire, Carmarthen, Abergavenny and Llandrindod, before in 1922 he gave "
        "up the ministry to give his life to the cause of peace between nations.[[cite:f13b-dwb-gwilymdavies]]",
        "With David Davies he created the Welsh council of the League of Nations Union, with its home at Aberystwyth, "
        "and he was its director from 1922 to 1945. Every year from 1922 to 1939 conferences on international education "
        "met at Gregynog. In the Second World War the draft he wrote for an international organisation for education did "
        "much to shape the founding of UNESCO.[[cite:f13b-dwb-gwilymdavies]]",
        "He is best remembered for the message he began in 1922, the message of peace and goodwill from the young people "
        "of Wales to the young people of the world, sent out every year on 18 May. And by chance he was also the first "
        "person ever to broadcast in Cymraeg, on St David’s Day 1923. From Beulah to Hughesovka to every land that hears "
        "the message, the Cymry have carried Wales out into the world.[[cite:f13b-dwb-gwilymdavies]]",
    ],
    cy=[
        "## Beulah ym mynyddoedd Alleghany",
        "Nid y Welsh Tract a’r Wladfa oedd yr unig diroedd y ceisiodd y Cymry eu gwneud yn eiddo iddynt. Ganrif wedi i’r "
        "Crynwyr hwylio, aeth Morgan John Rhys, a aned yn 1760 yn y Graddfa ger Llanbradach, ati i sefydlu cartref Cymreig "
        "yn yr Unol Daleithiau newydd.[[cite:f13b-dwb-mjrhys]]",
        "Bu’n weinidog gyda’r Bedyddwyr ym Mhen-y-garn ger Pont-y-pŵl, ac yn 1793 dechreuodd gylchgrawn Cymraeg, Y "
        "Cylchgrawn Cymraeg, lle siaradai yn erbyn y fasnach gaethweision a thros ysgolion. Ef oedd y cyntaf i alw am "
        "gyfundrefn o ysgolion Sul yng Nghymru, a mynnai ddysgu Saesneg i blant drwy eu mamiaith.[[cite:f13b-dwb-mjrhys]]",
        "Glaniodd yn Efrog Newydd ar 12 Hydref 1794 a theithio drwy’r taleithiau deheuol a gogledd-orllewinol, gan "
        "bregethu ar heddwch, diddymu caethwasiaeth, a rhyddid crefydd a gwleidyddiaeth. Sefydlodd gymdeithas ymfudo "
        "Gymreig, ac yn 1798 prynodd ddarn mawr o dir ym mynyddoedd Alleghany yn Pennsylvania. Galwodd ef yn Cambria, ac "
        "arno sefydlodd dref o’r enw Beulah.[[cite:f13b-dwb-mjrhys]]",
        "Daeth â llawer o ymsefydlwyr o Gymru yno a gweithio’n ddiflino yn eu plith, yn codi tai, yn pregethu, yn cyhoeddi "
        "newyddiadur, The Western Sky, ac yn agor llyfrgell. Bu farw yn Somerset, Pennsylvania, ar 7 Medi 1804, ac mae ei "
        "ysgrifau’n dangos cariad angerddol at ryddid ac at y gwan a’r gorthrymedig.[[cite:f13b-dwb-mjrhys]]",
        "## Y dref ar y paith",
        "Os cludodd Morgan John Rhys ffydd Gymreig i America, cludodd John Hughes haearn Cymreig i bellafoedd dwyrain "
        "Ewrop. Fe’i ganed ym Merthyr Tudful a dysgodd ei grefft yng ngwaith haearn Cyfarthfa, ac wedi Glynebwy a "
        "Chasnewydd daeth yn rheolwr gwaith haearn Millwall yn Llundain, lle enillodd ei ddulliau newydd o wneud dur enw "
        "iddo mor bell â Rwsia.[[cite:f13b-dwb-jhughes]]",
        "Ychydig o reilffyrdd oedd gan Rwsia bryd hynny, a rhaid oedd prynu ei haearn a’i dur o Ferthyr a Dowlais am bris "
        "mawr. Gwahoddodd Hughes i godi gweithfeydd iddi hi ei hun. Teithiodd ar hyd a lled y wlad, a dewisodd fan unig ar "
        "baith basn y Donets, a mwyn haearn Krivoi Rog a phorthladd Taganrog o fewn cyrraedd.[[cite:f13b-dwb-jhughes]]",
        "Yn 1869 ffurfiodd y New Russia Company, ac ymhen ychydig flynyddoedd roedd tref fawr wedi tyfu i’r gweithwyr, a’i "
        "galw’n Hughesovka ar ei ôl. Daeth llawer o weithwyr haearn allan gydag ef o Ferthyr, Dowlais a Rhymni, a daeth y "
        "gwaith yn galon i ardal ddiwydiannol fawr basn y Don. Wedi ei farw yn 1889 parhaodd ei bedwar mab â’r gwaith.[[cite:f13b-dwb-jhughes]]",
        "## Y gŵr y tu ôl i’r neges",
        "Mae gan neges heddwch y llwybr hwn sylfaenydd hefyd. Ganed Gwilym Davies ar 24 Mawrth 1879 yng Nghwmfelin, "
        "Bedlinog, a bu’n weinidog gyda’r Bedyddwyr yn Sir Benfro, Caerfyrddin, y Fenni a Llandrindod, cyn iddo yn 1922 "
        "roi’r gorau i’r weinidogaeth i roi ei fywyd i achos heddwch rhwng y cenhedloedd.[[cite:f13b-dwb-gwilymdavies]]",
        "Gyda David Davies creodd Gyngor Cymreig Undeb Cynghrair y Cenhedloedd, a’i gartref yn Aberystwyth, a bu’n "
        "gyfarwyddwr arno o 1922 hyd 1945. Bob blwyddyn o 1922 hyd 1939 cyfarfu cynadleddau ar addysg ryngwladol yng "
        "Ngregynog. Yn yr Ail Ryfel Byd gwnaeth y drafft a ysgrifennodd ar gyfer mudiad rhyngwladol i addysg lawer i "
        "lunio sefydlu UNESCO.[[cite:f13b-dwb-gwilymdavies]]",
        "Fe’i cofir orau am y neges a ddechreuodd yn 1922, neges heddwch ac ewyllys da ieuenctid Cymru i ieuenctid y byd, "
        "a anfonir bob blwyddyn ar 18 Mai. Ac ar ddamwain ef hefyd oedd y cyntaf erioed i ddarlledu yn Gymraeg, ar Ddydd "
        "Gŵyl Dewi 1923. O Beulah i Hughesovka i bob gwlad sy’n clywed y neges, mae’r Cymry wedi cludo Cymru allan i’r byd.[[cite:f13b-dwb-gwilymdavies]]",
    ],
)

ADD["realm:ystrad-clud"] = dict(
    en=[
        "## The Siege of the Rock",
        "The move from Dumbarton Rock to Govan came out of the hardest year in the kingdom’s long life. In 870, the "
        "Annals of Ulster record, two kings of the Norsemen, Amlaíb and Ímar, laid siege to Ail Cluaithe, the Rock of "
        "the Clyde. For four months the Britons held out on their rock above the river, and only at the end of four "
        "months did the Norsemen take the fortress and plunder it.[[cite:f13b-au-strat]]",
        "The Welsh Annals, kept far to the south, set the same news down in a single line: ‘The fortress of Alt Clud "
        "was broken by the gentiles.’ Even the annalist in Wales, at the other end of the lands of the Britons, thought "
        "the fall of the old seat of the north worth recording.[[cite:f13b-ac-strat]]",
        "The next year the two kings went back to Dublin from Alba with two hundred ships, the Irish annalist wrote, "
        "bringing with them into captivity ‘a great prey of Angles and Britons and Picts’. The siege had been one "
        "blow in a war that the Norsemen carried against every people of the north.[[cite:f13b-au-strat]]",
        "## Arthgal and the Kings of Alba",
        "The king who had held the Rock was Arthgal ap Dyfnwal. He did not live long after it. Under 872 the Annals of "
        "Ulster record that ‘Artgal, king of the Britons of Strathclyde’, was killed at the instigation of Constantine "
        "son of Cinaed, king of the Scots.[[cite:f13b-au-strat]]",
        "Here the annalist names the kingdom not by its rock but by its valley: the Britons of Strathclyde, Ystrad Clud, "
        "the vale of the Clyde. In the years after the siege the kings ruled from the valley, at Govan, and they had to "
        "hold their own against the kings of Alba as well as against the Norsemen, who had shown at the Rock what they "
        "could do.[[cite:f13b-au-strat]]",
        "## The North in the Welsh Annals",
        "The chroniclers of Wales watched the fortunes of the northern kingdom across all its centuries, for its people "
        "were their own. Under 750 the Welsh Annals tell of a battle between the Picts and the Britons, the battle of "
        "Mocetauc, and record that the Picts’ king Talorgan was killed by the Britons, a victory for the men of the Clyde, "
        "whose king Tewdwr ap Beli beat the Picts in that year.[[cite:f13b-ac-strat]]",
        "Under 760 they note that Dyfnwal son of Tewdwr died, in the same year that the Britons of the south fought the "
        "Saxons at Hereford, and under 946 they record that ‘Strathclyde was laid waste by the Saxons’. In the annals "
        "the battles of the north and of Wales stand side by side, as the deeds of one nation.[[cite:f13b-ac-strat]]",
        "## A King on Pilgrimage",
        "One of the last kings of Ystrad Clud ended his days far from the Clyde. Under 975 the Annals of Ulster "
        "record that ‘Domnall son of Eógan, king of the Britons, died on pilgrimage’: this was Dyfnwal ab Owain, who had "
        "ruled the kingdom for many years.[[cite:f13b-au-strat]]",
        "He walked the same road as Hywel Dda of Wales, who, the Welsh Annals tell, ‘journeyed to Rome’ in 928. Two kings "
        "of the Britons, one of the north and one of the south, both left their lands to make the journey to the city of "
        "the apostles.[[cite:f13b-ac-strat,f13b-au-strat]]",
        "After Dyfnwal the line of the kings went on, until Owain Foel, the last known king of Strathclyde, who fought "
        "beside Malcolm of the Scots at Carham on the Tweed in 1018. For six hundred years, from the Rock of the Clyde to the stones of Govan, the kings of Ystrad Clud had "
        "kept a kingdom where the Britons spoke the language that became Cymraeg.[[cite:f13b-au-strat,f13b-ac-strat]]",
    ],
    cy=[
        "## Gwarchae’r graig",
        "Daeth y symud o Graig Dumbarton i Govan o flwyddyn galetaf oes hir y deyrnas. Yn 870, medd Blwyddnodion Ulster, "
        "gwarchaeodd dau frenin y Llychlynwyr, Amlaíb ac Ímar, ar Ail Cluaithe, Craig Clud. Am bedwar mis daliodd y "
        "Brythoniaid eu tir ar eu craig uwchben yr afon, a dim ond ymhen pedwar mis y cipiodd y Llychlynwyr y gaer a’i "
        "hysbeilio.[[cite:f13b-au-strat]]",
        "Cofnododd Annales Cambriae, a gedwid ymhell i’r de, yr un newydd mewn un llinell: ‘Torrwyd caer Alclud gan y "
        "cenhedloedd.’ Tybiai hyd yn oed yr annalydd yng Nghymru, ym mhen arall tiroedd y Brythoniaid, fod "
        "cwymp hen gadarnle’r gogledd yn werth ei gofnodi.[[cite:f13b-ac-strat]]",
        "Y flwyddyn wedyn aeth y ddau frenin yn ôl i Ddulyn o Alba gyda dau gant o longau, medd yr annalydd Gwyddelig, gan "
        "ddwyn gyda hwy yn gaethion ‘ysbail fawr o Eingl a Brythoniaid a Phictiaid’. Un ergyd oedd y gwarchae mewn rhyfel "
        "a ddygai’r Llychlynwyr yn erbyn holl bobloedd y gogledd.[[cite:f13b-au-strat]]",
        "## Arthgal a brenhinoedd Alba",
        "Arthgal ap Dyfnwal oedd y brenin a ddaliodd y graig. Ni fu fyw yn hir wedyn. Dan 872 mae Blwyddnodion Ulster yn "
        "cofnodi i ‘Artgal, brenin Brythoniaid Ystrad Clud’, gael ei ladd ar anogaeth Custennin fab Cinaed, brenin yr "
        "Albanwyr.[[cite:f13b-au-strat]]",
        "Yma mae’r annalydd yn enwi’r deyrnas nid wrth ei chraig ond wrth ei dyffryn: Brythoniaid Ystrad Clud, dyffryn "
        "Clud. Yn y blynyddoedd wedi’r gwarchae teyrnasai’r brenhinoedd o’r dyffryn, yn Govan, a bu’n rhaid iddynt ddal eu "
        "tir yn erbyn brenhinoedd Alba yn ogystal ag yn erbyn y Llychlynwyr, a ddangosodd wrth y Graig beth a allent ei wneud.[[cite:f13b-au-strat]]",
        "## Y Gogledd yn Annales Cambriae",
        "Gwyliai croniclwyr Cymru hynt y deyrnas ogleddol drwy ei holl ganrifoedd, oherwydd eu pobl hwy eu hunain oedd ei "
        "phobl. Dan 750 mae Annales Cambriae yn sôn am frwydr rhwng y Pictiaid a’r Brythoniaid, brwydr Mocetauc, ac yn "
        "cofnodi i Dalorgan, brenin y Pictiaid, gael ei ladd gan y Brythoniaid, buddugoliaeth i wŷr Clud, y trechodd eu "
        "brenin Tewdwr ap Beli y Pictiaid y flwyddyn honno.[[cite:f13b-ac-strat]]",
        "Dan 760 nodant i Ddyfnwal fab Tewdwr farw, yn yr un flwyddyn ag yr ymladdodd Brythoniaid y de â’r Saeson yn "
        "Henffordd, a than 946 cofnodant i ‘Ystrad Clud gael ei anrheithio gan y Saeson’. Yn yr annalau saif brwydrau’r "
        "gogledd a rhai Cymru ochr yn ochr, fel gweithredoedd un genedl.[[cite:f13b-ac-strat]]",
        "## Brenin ar bererindod",
        "Gorffennodd un o frenhinoedd olaf Ystrad Clud ei ddyddiau ymhell o afon Clud. Dan 975 mae Blwyddnodion Ulster "
        "yn cofnodi i ‘Domnall fab Eógan, brenin y Brythoniaid, farw ar bererindod’: Dyfnwal ab Owain oedd hwn, a fuasai’n "
        "teyrnasu ar y deyrnas am flynyddoedd lawer.[[cite:f13b-au-strat]]",
        "Cerddodd yr un ffordd â Hywel Dda o Gymru, a ‘aeth i Rufain’, medd Annales Cambriae, yn 928. Gadawodd dau frenin y "
        "Brythoniaid, un o’r gogledd ac un o’r de, eu tiroedd i deithio i ddinas yr apostolion.[[cite:f13b-ac-strat,f13b-au-strat]]",
        "Wedi Dyfnwal parhaodd llinach y brenhinoedd, hyd Owain Foel, brenin olaf hysbys Ystrad Clud, a ymladdodd gyda "
        "Malcolm brenin yr Albanwyr yn Carham ar afon Tweed yn 1018. Am chwe chan mlynedd, o Graig Clud i feini Govan, cadwodd brenhinoedd Ystrad Clud deyrnas lle siaradai’r Brythoniaid "
        "y Frythoneg, iaith yr hen Frythoniaid, a ddaeth yn Gymraeg.[[cite:f13b-au-strat,f13b-ac-strat]]",
    ],
)

ADD["book:jesus-20"] = dict(
    en=[
        "## The Daughters of Brychan",
        "The genealogies begin with a single line of Middle Welsh: ‘Llyma r mod y treythir o ach kynawc sant’, here is "
        "how the descent of Saint Cynog is told. Cynog was a son of Brychan, and the book gives Brychan’s own mother as "
        "Marchell, daughter of Tewdrig.[[cite:f13b-mj-j20]]",
        "Then it names the sons and the daughters of Brychan, and very often it ties each one to a place. Dingad is at "
        "Llanymddyfri, Berwin in Cornwall, Rhun in Manaw. Of the daughters, Gwladus is the mother of Saint Cadog, and "
        "Meleri is the wife of Ceredig and the mother of Sant, the father of Dewi, so that the patron saint of Wales "
        "himself comes of Brychan’s line.[[cite:f13b-mj-j20]]",
        "The family reaches far beyond Wales. Rheidiog son of Brychan is placed in France, at a spot called Tymbreidiog after his name, and Drynwin daughter of Brychan is named as the mother of Urien, and the book goes on at once to Urien’s own children, Owain and Morfudd. In these few lines the saints of Brycheiniog and the great names of the north become one kindred, joined by a mother.[[cite:f13b-mj-j20]]",
        "Others are set in the churches that still bear their names: Tudful ‘ym merthyr’, at Merthyr; Tybie in Ystrad "
        "Tywi; Cledai in Emlyn; and Gwen ‘yn talgard’, at Talgarth, whose church is hers to this day. Read in this way, the list "
        "is a map of the holy places of south Wales, drawn in the names of one family.[[cite:f13b-mj-j20]]",
        "## From Macsen to Cadog",
        "From Brychan the book turns to the descent of Cadog himself, son of Gwynllyw, and it carries his line back "
        "generation by generation to Macsen Wledig, whom it calls ‘brenhin y brytanyeit’, king of the Britons, who "
        "afterwards became emperor in Rome, with Cynan ruling in his place.[[cite:f13b-mj-j20]]",
        "Here the genealogist pauses to tell of Elen, mother of the emperor Constantine, who won the Cross in Jerusalem. "
        "She took part of it with her to Constantinople, the book says, and sent another part to the Britons. In a few "
        "lines the family tree of a saint of Gwent reaches out to Rome, Jerusalem and the founding of Christian "
        "Britain.[[cite:f13b-mj-j20]]",
        "## Cunedda and the Names of the Land",
        "Next comes the descent of Cunedda, and with it some of the oldest names on the map of Wales. The book lists his "
        "family with the lands that bear their names: Meirion in Meirionnydd, Dunod in Dunoding, Ceredig in Ceredigion "
        "and Edern in Edeirnion. The mother of Cunedda’s sons, it says, was Gwawl, daughter of Coel Hen. So the kingdoms "
        "of the west, from Meirionnydd down to Ceredigion, were each given a founder in the family of one great man.[[cite:f13b-mj-j20]]",
        "The same habit of mind explains the name of Morgannwg. After the long pedigree of Morgan ab Owain the scribe "
        "writes: ‘O enw Morgant vchot y gelwir Morganwc’, from the name of the Morgan above is Morgannwg called. But he "
        "is honest enough to add that others say it is named from Mochteyrn, and to set both views down side by side.[[cite:f13b-mj-j20]]",
        "Then come the lines of Brycheiniog and of the other kingdoms, king after king, each name linked to the next by "
        "the little word ‘m’, mab, son. To the learned Cymry of the age of Glyndŵr who made and used this small book, "
        "these were not lists of dry names but the story of their nation, its saints and its kings, its lands and the "
        "families that had held them from the beginning.[[cite:f13b-mj-j20]]",
    ],
    cy=[
        "## Merched Brychan",
        "Mae’r achau’n dechrau ag un llinell o Gymraeg Canol: ‘Llyma r mod y treythir o ach kynawc sant’, dyma’r modd yr "
        "adroddir ach Cynog Sant. Mab i Frychan oedd Cynog, ac mae’r llyfr yn rhoi Marchell, merch Tewdrig, yn fam i "
        "Frychan ei hun.[[cite:f13b-mj-j20]]",
        "Yna mae’n enwi meibion a merched Brychan, ac yn aml iawn mae’n clymu pob un wrth le. Mae Dingad yn Llanymddyfri, "
        "Berwin yng Nghernyw, Rhun ym Manaw. O’r merched, Gwladus yw mam Cadog Sant, a Meleri yw gwraig Ceredig a mam Sant, "
        "tad Dewi, fel bod nawddsant Cymru ei hun o linach Brychan.[[cite:f13b-mj-j20]]",
        "Mae’r teulu’n ymestyn ymhell y tu hwnt i Gymru. Gosodir Rheidiog fab Brychan yn Ffrainc, mewn lle a elwir Tymbreidiog o’i enw, ac enwir Drynwin ferch Brychan yn fam i Urien, ac mae’r llyfr yn mynd ymlaen ar unwaith at blant Urien ei hun, Owain a Morfudd. Yn yr ychydig linellau hyn daw seintiau Brycheiniog ac enwau mawr y gogledd yn un tylwyth, wedi’u huno gan fam.[[cite:f13b-mj-j20]]",
        "Gosodir eraill yn yr eglwysi sy’n dwyn eu henwau o hyd: Tudful ‘ym merthyr’, ym Merthyr; Tybie yn Ystrad Tywi; "
        "Cledai yn Emlyn; a Gwen ‘yn talgard’, yn Nhalgarth, y mae ei heglwys yn eiddo iddi hyd heddiw. O’i darllen fel hyn, mae’r rhestr yn fap o "
        "leoedd sanctaidd y De, wedi’i dynnu yn enwau un teulu.[[cite:f13b-mj-j20]]",
        "## O Facsen i Gadog",
        "O Frychan mae’r llyfr yn troi at ach Cadog ei hun, mab Gwynllyw, ac yn dwyn ei linach yn ôl genhedlaeth wrth "
        "genhedlaeth at Facsen Wledig, a eilw’n ‘brenhin y brytanyeit’, brenin y Brytaniaid, a ddaeth wedyn yn ymerawdwr yn "
        "Rhufain, a Chynan yn teyrnasu yn ei le.[[cite:f13b-mj-j20]]",
        "Yma mae’r achydd yn oedi i sôn am Elen, mam yr ymerawdwr Cystennin, a enillodd y Groes yng Nghaersalem. Aeth â "
        "rhan ohoni gyda hi i Gaergystennin, medd y llyfr, ac anfon rhan arall i’r Brytaniaid. Mewn ychydig linellau mae "
        "ach un o seintiau Gwent yn ymestyn at Rufain, Caersalem a sefydlu Prydain Gristnogol.[[cite:f13b-mj-j20]]",
        "## Cunedda ac enwau’r tir",
        "Nesaf daw ach Cunedda, a chyda hi rai o’r enwau hynaf ar fap Cymru. Mae’r llyfr yn rhestru ei deulu gyda’r "
        "tiroedd sy’n dwyn eu henwau: Meirion ym Meirionnydd, Dunod yn Nunoding, Ceredig yng Ngheredigion ac Edern yn "
        "Edeirnion. Mam meibion Cunedda, medd ef, oedd Gwawl ferch Coel Hen. Felly rhoddwyd sylfaenydd i bob un o "
        "deyrnasoedd y gorllewin, o Feirionnydd i lawr i Geredigion, yn nheulu un gŵr mawr.[[cite:f13b-mj-j20]]",
        "Mae’r un meddylfryd yn esbonio enw Morgannwg. Wedi ach hir Morgan ab Owain mae’r ysgrifydd yn ysgrifennu: ‘O enw "
        "Morgant vchot y gelwir Morganwc’, o enw’r Morgan uchod y gelwir Morgannwg. Ond mae’n ddigon gonest i ychwanegu fod "
        "eraill yn dweud mai o enw Mochteyrn y daw, a gosod y ddwy farn ochr yn ochr.[[cite:f13b-mj-j20]]",
        "Yna daw llinachau Brycheiniog a’r teyrnasoedd eraill, brenin ar ôl brenin, pob enw wedi’i gysylltu â’r nesaf gan y "
        "gair bach ‘m’, mab. I Gymry dysgedig oes Glyndŵr a wnaeth ac a ddefnyddiodd y llyfr bach hwn, nid rhestrau o enwau "
        "sychion oedd y rhain ond stori eu cenedl, ei seintiau a’i brenhinoedd, ei thiroedd a’r teuluoedd a’u daliodd o’r "
        "dechrau.[[cite:f13b-mj-j20]]",
    ],
)

ADD["town:town-holyhead"] = dict(
    en=[
        "## The Island Road",
        "From the pier and its lighthouse the story of Holyhead runs back along the road that fed it. Holy Island is "
        "parted from the rest of Môn by a narrow strait, in places fordable at low water, and the great Holyhead road "
        "was carried over it on an embankment about three-quarters of a mile long, with an arch of nineteen feet in the "
        "middle to let the tide through.[[cite:f13b-lewis-holyhead2]]",
        "Beneath the walls of the town a new road ran for more than a mile along a lofty embankment above the sands of the "
        "harbour, from the entrance of the town to the pier. At its end a handsome swivel bridge over the Sound joined "
        "the pier to the land, and beyond it stood the custom house, the harbour master’s offices and the stores of the "
        "post office.[[cite:f13b-lewis-holyhead2]]",
        "## The King Who Stayed",
        "The arch at the head of the pier has a story of its own. On the night of 6 August 1821 the royal squadron of "
        "George IV anchored in Holyhead bay. The king had not meant to land, but the people had made great preparations "
        "on the pier to welcome him, and so warm was their greeting that at noon the next day he announced that he would "
        "come ashore.[[cite:f13b-lewis-holyhead2]]",
        "He stayed that night with the Marquess of Anglesey at Plas Newydd, and then went back on board to sail for "
        "Dublin. But a gale blew up, and it was not until the morning of the 12th that he crossed, on one of the post "
        "office steam packets. The gentry of Anglesey raised the arch of Mona marble, from the quarry at Red Wharf, to "
        "remember the visit; it was opened in August 1824, and it bears its inscriptions in Cymraeg and in Latin.[[cite:f13b-lewis-holyhead2]]",
        "## The Railway Race",
        "In the 1830s a new question arose: which port in north Wales should carry the railway to Ireland? In 1838 and "
        "again in 1839 George Stephenson was asked to survey a line from Chester to Holyhead, and to weigh it against "
        "a rival plan to run a line from Shrewsbury to Porth Dinllaen in Llŷn.[[cite:f13b-lewis-holyhead2]]",
        "His report favoured Holyhead, and naval officers sent by the Admiralty in 1840 and 1843 agreed. ‘The bay of "
        "Holyhead seems formed by nature as a place for shelter,’ wrote Captain Sir George Back and Captain Fair, and "
        "they judged it ‘unquestionably the most eligible harbour on the coast’ for the crossing to Dublin.[[cite:f13b-lewis-holyhead2]]",
        "The bill for the Chester and Holyhead Railway passed in 1844, the first sod was cut at Conwy on 1 March 1845, "
        "and Robert Stephenson was made engineer-in-chief. The line, about 84 miles long, ran along the coast and under "
        "the mountains, with nine tunnels and two great tube-bridges, and it opened from Chester to Bangor on 1 May 1848. "
        "With it a traveller could go from London to Dublin in eleven and a half hours.[[cite:f13b-lewis-holyhead2]]",
        "## A Harbour of Refuge",
        "The railway needed a harbour to match it. Several engineers drew plans, and in April 1846 the government and the "
        "railway company adopted the largest of them, by Mr Rendel, the engineer of the Birkenhead docks: a breakwater of 5,000 feet from Soldier’s Point "
        "and a pier of 7,500 feet, closing in a harbour of 316 acres.[[cite:f13b-lewis-holyhead2]]",
        "Its cost was put at £700,000, of which the government was to give £500,000 and the company £200,000, and Lewis "
        "foresaw that it would form one of the finest harbours of refuge and packet stations in the world. It was the "
        "beginning of the great breakwater, finished in 1873, that still shelters Holyhead, and the town of Saint Cybi "
        "became the gateway between Wales and Ireland that it remains today.[[cite:f13b-lewis-holyhead2]]",
        "At twenty minutes to eleven on 2 December 1966 the lifeboat St Cybi passed the breakwater on her way to find a Greek ship in a hurricane.[[cite:lr-naf-lb67a,lr-naf-lb67j]]",
        "-> story-anglesey-lifeboats-nafsiporos.html#the-way-out-of-holyhead | The Lifeboats of Anglesey and the Nafsiporos",
    ],
    cy=[
        "## Ffordd yr ynys",
        "O’r pier a’i oleudy mae stori Caergybi’n rhedeg yn ôl ar hyd y ffordd a’i bwydai. Gwahenir Ynys Gybi oddi wrth "
        "weddill Môn gan gulfor, y gellir ei rydio mewn mannau ar drai, a chludwyd ffordd fawr Caergybi drosto ar arglawdd "
        "tua thri chwarter milltir o hyd, â bwa pedair troedfedd ar bymtheg yn y canol i adael i’r llanw fynd trwodd.[[cite:f13b-lewis-holyhead2]]",
        "Dan furiau’r dref rhedai ffordd newydd am fwy na milltir ar hyd arglawdd uchel uwchben traethau’r harbwr, o fynedfa’r "
        "dref at y pier. Ar ei phen roedd pont droi hardd dros y Swnt yn cysylltu’r pier â’r tir, a thu hwnt iddi safai’r "
        "tollty, swyddfeydd meistr yr harbwr a stordai’r swyddfa bost.[[cite:f13b-lewis-holyhead2]]",
        "## Y brenin a arhosodd",
        "Mae gan y bwa ar ben y pier ei stori ei hun. Nos 6 Awst 1821 angorodd llynges frenhinol Siôr IV ym mae Caergybi. Nid "
        "oedd y brenin wedi bwriadu glanio, ond roedd y bobl wedi paratoi’n helaeth ar y pier i’w groesawu, a chymaint oedd "
        "eu croeso nes iddo gyhoeddi ganol dydd drannoeth y deuai i’r lan.[[cite:f13b-lewis-holyhead2]]",
        "Arhosodd y noson honno gyda Marcwis Môn ym Mhlas Newydd, ac yna aeth yn ôl ar fwrdd y llong i hwylio am Ddulyn. Ond "
        "cododd storm, ac nid tan fore’r 12fed y croesodd, ar un o longau ager y swyddfa bost. Cododd boneddigion Môn y bwa o "
        "farmor Môn, o’r chwarel yn Nhraeth Coch, i gofio’r ymweliad; fe’i hagorwyd yn Awst 1824, ac mae’n dwyn ei "
        "arysgrifau yn Gymraeg ac yn Lladin.[[cite:f13b-lewis-holyhead2]]",
        "## Ras y rheilffordd",
        "Yn yr 1830au cododd cwestiwn newydd: pa borthladd yn y Gogledd a ddylai gludo’r rheilffordd i Iwerddon? Yn 1838 ac "
        "eto yn 1839 gofynnwyd i George Stephenson arolygu lein o Gaer i Gaergybi, a’i phwyso yn erbyn cynllun cystadleuol i "
        "redeg lein o Amwythig i Borth Dinllaen yn Llŷn.[[cite:f13b-lewis-holyhead2]]",
        "Ffafriai ei adroddiad Gaergybi, a chytunodd swyddogion llynges a anfonwyd gan y Morlys yn 1840 ac 1843. Ymddengys bae "
        "Caergybi wedi’i lunio gan natur yn lloches, ysgrifennodd y Capten Syr George Back a’r Capten Fair, a barnasant mai "
        "hwn yn ddiamau oedd yr harbwr mwyaf cymwys ar yr arfordir ar gyfer y daith i Ddulyn.[[cite:f13b-lewis-holyhead2]]",
        "Pasiwyd mesur Rheilffordd Caer a Chaergybi yn 1844, torrwyd y dywarchen gyntaf yng Nghonwy ar 1 Mawrth 1845, a "
        "gwnaed Robert Stephenson yn brif beiriannydd. Rhedai’r lein, tua 84 milltir o hyd, ar hyd yr arfordir a than y "
        "mynyddoedd, â naw twnnel a dwy bont diwb fawr, ac fe’i hagorwyd o Gaer i Fangor ar 1 Mai 1848. Gyda hi gallai "
        "teithiwr fynd o Lundain i Ddulyn mewn un awr ar ddeg a hanner.[[cite:f13b-lewis-holyhead2]]",
        "## Harbwr lloches",
        "Roedd ar y rheilffordd angen harbwr i gyfateb iddi. Lluniodd sawl peiriannydd gynlluniau, ac yn Ebrill 1846 "
        "mabwysiadodd y llywodraeth a chwmni’r rheilffordd y mwyaf ohonynt, gan Mr Rendel, peiriannydd dociau Birkenhead: morglawdd o 5,000 troedfedd o "
        "Soldier’s Point a phier o 7,500 troedfedd, yn cau harbwr o 316 erw.[[cite:f13b-lewis-holyhead2]]",
        "Amcangyfrifwyd ei gost yn £700,000, a’r llywodraeth i roi £500,000 a’r cwmni £200,000, a rhagwelai Lewis y byddai’n "
        "un o harbwrs lloches a gorsafoedd llongau post gorau’r byd. Dyna ddechrau’r morglawdd mawr, a orffennwyd yn 1873, "
        "sy’n cysgodi Caergybi o hyd, a daeth tref Cybi Sant yn borth rhwng Cymru ac Iwerddon fel y mae heddiw.[[cite:f13b-lewis-holyhead2]]",
        "Am ugain munud i un ar ddeg ar 2 Rhagfyr 1966 pasiodd y bad achub St Cybi y morglawdd ar ei ffordd i chwilio am long o Wlad Groeg mewn corwynt.[[cite:lr-naf-lb67a,lr-naf-lb67j]]",
        "-> story-anglesey-lifeboats-nafsiporos.html#the-way-out-of-holyhead | Badau Achub Môn a’r Nafsiporos",
    ],
)

ADD["town:town-bodelwyddan"] = dict(
    en=[
        "## The Speaker’s Family",
        "The Williams family who built the castle came to Bodelwyddan through one of the most remarkable Welsh lawyers "
        "of his age. Sir William Williams was born in 1634, the eldest son of Hugh Williams, rector of Llantrisant and "
        "Llanrhuddlad in Anglesey, and was educated at Jesus College, Oxford, and Gray’s Inn.[[cite:f13b-dwb-wwilliams]]",
        "He became Recorder of Chester and its Member of Parliament, and in 1680, and again in the Oxford Parliament of "
        "1681, he was elected Speaker of the House of Commons. After the Revolution of 1688 he helped to draft the Bill "
        "of Rights, the great statement of the liberties of Parliament.[[cite:f13b-dwb-wwilliams]]",
        "He stood up for Wales too. When William III proposed to give the lordships of Denbigh, Bromfield and Yale to the "
        "earl of Portland, Williams joined Robert Price of Giler and other Welsh members to oppose the "
        "grant, and they won. He sat for Beaumaris in his last years and died on 11 July 1700.[[cite:f13b-dwb-wwilliams]]",
        "His younger son John was a lawyer like his father, attorney-general for Denbighshire and Montgomery and later "
        "for Chester and Flint. When John married Catherine, daughter of Sir Hugh Owen of Orielton, his father’s lands in "
        "Anglesey and at Bodelwyddan were settled on him, and from him came the Williamses of Bodelwyddan. His eldest son, "
        "Hugh, was Member of Parliament for Anglesey from 1725 to 1734.[[cite:f13b-dwb-wwilliams]]",
        "## The Mansions of the Parish",
        "When Samuel Lewis described the parish of St Asaph in the 1840s, before Bodelwyddan had a parish of its own, he "
        "counted it among the most handsome mansions of the district: ‘Bôdlewyddan, the seat of Sir John Williams, Bart., "
        "lately enlarged or rebuilt in the English castellated style’. That was the work of Sir John Hay Williams, whose "
        "castle still stands.[[cite:f13b-lewis-stasaph]]",
        "Near by stood Pengwern, ‘the hospitable seat of Lord Mostyn’, built about the beginning of the eighteenth "
        "century, and Bronwylfa, the home of Colonel Sir Thomas Henry Browne, built in 1660 and enlarged in 1816. "
        "Bronwylfa held trophies of the wars against Napoleon: the emperor’s own travelling map and books of the roads of "
        "France, in Morocco cases with his arms, taken from his library at Fontainebleau in 1815, and a marshal’s baton of "
        "purple velvet sewn with golden bees.[[cite:f13b-lewis-stasaph]]",
        "In a wooded dell by the Elwy, in Wigfair, lies Ffynnon Fair, the well of Our Lady, in a many-sided basin of "
        "hewn stone. Beside it stand the ivy-grown walls of a cross-shaped chapel, a chapel of ease to St Asaph before "
        "the Reformation, a ruin that Lewis found both elegant in itself and beautiful in its setting.[[cite:f13b-lewis-stasaph]]",
        "## Mrs Hemans at Bronwylfa",
        "Lewis added one more name to Bronwylfa: ‘Mrs. Hemans, the poetess, resided for some time’ there. Felicia Browne "
        "was born in Liverpool in 1793, and when she was seven her family moved to Gwrych near Abergele. She read "
        "avidly, and her first book, Juvenile Poems, came out in 1808, just after her fourteenth "
        "birthday.[[cite:f13b-lewis-stasaph,f13b-dwb-hemans]]",
        "At Bronwylfa, in her mother’s house, she wrote much of her best-loved work: The Domestic Affections, The Siege "
        "of Valencia, The Forest Sanctuary and Lays of Many Lands, and her play The Vespers of Palermo, staged at Covent "
        "Garden in 1823 and in Edinburgh the next year. In 1825 she crossed the Clwyd to Rhyllon, and there she wrote "
        "Dramatic Scene between Bronwylfa and Rhyllon.[[cite:f13b-dwb-hemans]]",
        "The Dictionary of Welsh Biography remembers her loving and gentle nature and the tender grace of her verse, and "
        "her collected works were edited twice in the nineteenth century, the second time by W. M. Rossetti. So the "
        "parish of the Marble Church, of the castle and of the Canadian graves, was also, for a time, the home of a poet "
        "whose work was still being gathered and edited almost forty years after her death.[[cite:f13b-dwb-hemans]]",
    ],
    cy=[
        "## Teulu’r Llefarydd",
        "Daeth teulu Williams, a gododd y castell, i Fodelwyddan trwy un o gyfreithwyr Cymreig mwyaf nodedig ei oes. Ganed "
        "Syr William Williams yn 1634, mab hynaf Hugh Williams, rheithor Llantrisant a Llanrhuddlad ym Môn, a’i addysgu yng "
        "Ngholeg Iesu, Rhydychen, a Gray’s Inn.[[cite:f13b-dwb-wwilliams]]",
        "Daeth yn Gofiadur Caer a’i Aelod Seneddol, ac yn 1680, ac eto yn Senedd Rhydychen yn 1681, fe’i hetholwyd yn "
        "Llefarydd Tŷ’r Cyffredin. Wedi Chwyldro 1688 helpodd i lunio’r Mesur Hawliau, datganiad mawr rhyddidau’r Senedd.[[cite:f13b-dwb-wwilliams]]",
        "Safodd dros Gymru hefyd. Pan gynigiodd William III roi arglwyddiaethau Dinbych, Bromfield ac Iâl i iarll "
        "Portland, ymunodd Williams â Robert Price o’r Giler ac aelodau Cymreig eraill i wrthwynebu’r rhodd, a llwyddo. "
        "Eisteddodd dros Fiwmares yn ei flynyddoedd olaf a bu farw ar 11 Gorffennaf 1700.[[cite:f13b-dwb-wwilliams]]",
        "Roedd ei fab iau John yn gyfreithiwr fel ei dad, twrnai cyffredinol Sir Ddinbych a Threfaldwyn ac wedyn Caer a’r "
        "Fflint. Pan briododd John â Catherine, merch Syr Hugh Owen o Orielton, rhoddwyd tiroedd ei dad ym Môn ac ym "
        "Modelwyddan iddo, ac ohono ef y daeth teulu Williams Bodelwyddan. Bu ei fab hynaf, Hugh, yn Aelod Seneddol dros "
        "Fôn o 1725 hyd 1734.[[cite:f13b-dwb-wwilliams]]",
        "## Plastai’r plwyf",
        "Pan ddisgrifiodd Samuel Lewis blwyf Llanelwy yn yr 1840au, cyn bod gan Fodelwyddan blwyf ei hun, cyfrifai ef ymhlith "
        "plastai harddaf yr ardal: Bodelwyddan, cartref Syr John Williams, Barwnig, ‘lately enlarged or rebuilt in the "
        "English castellated style’. Gwaith Syr John Hay Williams oedd hynny, y mae ei gastell yn sefyll o hyd.[[cite:f13b-lewis-stasaph]]",
        "Gerllaw safai Pengwern, cartref croesawgar yr Arglwydd Mostyn, a godwyd tua dechrau’r ddeunawfed ganrif, a "
        "Bronwylfa, cartref y Cyrnol Syr Thomas Henry Browne, a godwyd yn 1660 ac a helaethwyd yn 1816. Cedwid ym Mronwylfa "
        "dlysau o’r rhyfeloedd yn erbyn Napoleon: map teithio’r ymerawdwr ei hun a’i lyfrau o ffyrdd Ffrainc, mewn cesys "
        "Morocco â’i arfau, a gymerwyd o’i lyfrgell yn Fontainebleau yn 1815, a baton maeslywydd o felfed porffor wedi’i "
        "frodio â gwenyn aur.[[cite:f13b-lewis-stasaph]]",
        "Mewn pant coediog ger afon Elwy, yn Wigfair, mae Ffynnon Fair, mewn basn amlochrog o gerrig nadd. Wrth ei hochr saif "
        "muriau eiddew capel croesffurf, a fu’n gapel anwes i Lanelwy cyn y Diwygiad, adfail a gafodd Lewis yn gain ynddo’i "
        "hun ac yn hardd yn ei leoliad.[[cite:f13b-lewis-stasaph]]",
        "## Mrs Hemans ym Mronwylfa",
        "Ychwanegodd Lewis un enw arall at Fronwylfa: bu ‘Mrs. Hemans, the poetess’ yn byw yno am gyfnod. Ganed Felicia Browne "
        "yn Lerpwl yn 1793, a phan oedd yn saith oed symudodd ei theulu i Wrych ger Abergele. Darllenai’n awchus, a daeth "
        "ei llyfr cyntaf, Juvenile Poems, allan yn 1808, yn fuan wedi ei phen-blwydd yn bedair ar ddeg.[[cite:f13b-lewis-stasaph,f13b-dwb-hemans]]",
        "Ym Mronwylfa, yn nhŷ ei mam, ysgrifennodd lawer o’i gwaith mwyaf annwyl: The Domestic Affections, The Siege of "
        "Valencia, The Forest Sanctuary a Lays of Many Lands, a’i drama The Vespers of Palermo, a lwyfannwyd yn Covent Garden "
        "yn 1823 ac yng Nghaeredin y flwyddyn wedyn. Yn 1825 croesodd afon Clwyd i Ryllon, ac yno ysgrifennodd Dramatic "
        "Scene between Bronwylfa and Rhyllon.[[cite:f13b-dwb-hemans]]",
        "Mae’r Bywgraffiadur yn cofio ei natur gariadus a thyner a gras tyner ei cherddi, a golygwyd ei gweithiau ddwywaith "
        "yn y bedwaredd ganrif ar bymtheg, yr eildro gan W. M. Rossetti. Felly roedd plwyf yr Eglwys Farmor, y castell a’r "
        "beddau Canadaidd hefyd, am gyfnod, yn gartref i fardd yr oedd ei gwaith yn dal i gael ei gasglu a’i olygu bron ddeugain mlynedd wedi ei marw.[[cite:f13b-dwb-hemans]]",
    ],
)

ADD["town:town-betws-y-coed"] = dict(
    en=[
        "## The Bridge of Four Emblems",
        "Telford’s bridge is the proudest work in the village, and Cadw lists it at Grade I as a highly important and "
        "imaginatively designed iron road bridge. It was built in 1815 and 1816 as a key part of the new road from Shrewsbury to Holyhead, the "
        "A5, itself a heroic achievement of the engineering of its day. Its first name was Pont Llynnon.[[cite:f13b-cadw-waterloo]]",
        "With a single span of more than thirty metres, it is thought to be the seventh great iron bridge in the world. "
        "The iron was cast by W. Hazeldine and the work was led by the foreman W. Stuttle, and their names are cast on the "
        "eastern end, with ‘Thomas Telford Engineer’ at the end facing the village and the date 1815 in the middle.[[cite:f13b-cadw-waterloo]]",
        "Along the arch runs the cast inscription, ‘This arch was constructed in the same year the battle of Waterloo was "
        "fought’. And in the spandrels, picked out in colour, are the emblems of the four nations: not only the rose, the "
        "thistle and the shamrock that the old guidebooks noticed, but the leek of Wales as well. Cadw reads in that patriotic decoration and its proud date a spirit of pioneering "
        "confidence and hope, in an age when new roads and new iron were changing the land.[[cite:f13b-cadw-waterloo,t3a-lewis-betws]]",
        "## The First Artists’ Colony",
        "The road brought travellers, and among them came painters. David Cox had been coming to the mountains around "
        "Betws since as early as 1805, and between 1844 and 1856 he came back every year.[[cite:f13b-vw-cox,f13b-mw-cox]]",
        "He wrote of his longing for the place: ‘I wish so much to go into North Wales, it being a country that suits my "
        "feeling as to subjects and scenery … one of the principal stations I think is of Betws-y-Coed. There the three "
        "rivers unite very near the village, all fine, rocky, and some good timber on the banks besides other scenery "
        "which will turn to good account’.[[cite:f13b-mw-cox]]",
        "Others followed him, and the little village became what is now seen as the first artists’ colony in Britain. "
        "When the painter Clarence Whaite arrived in 1851, he counted ten artists living there, Cox among them.[[cite:f13b-vw-cox]]",
        "One of Cox’s best-known pictures shows a funeral at Betws-y-Coed, with the whole community gathered, and Cox "
        "himself is thought to be one of the mourners, the man in the cloak towards the right. Once it was engraved, in "
        "1862, it won great fame, and with it the village in the wood, where the painters had found their subjects in "
        "the everyday life of its people.[[cite:f13b-vw-cox]]",
        "## Church, Chapel and School",
        "The life of the village that the painters drew went on around its church and its chapels. The small old church "
        "of St Michael stood by the meeting of the Conwy and the Llugwy, and the Calvinistic Methodists and others had "
        "their own places of worship.[[cite:f13b-lewis-betws2]]",
        "In 1821 Lord Willoughby de Eresby founded a Church school, open to all the poor children of the parish, giving "
        "£10 a year towards it, and the master had a house and garden free of rent. There were also two Sunday schools, "
        "both kept by the chapels, and one of them taught as many as 280 grown people and children together.[[cite:f13b-lewis-betws2]]",
        "Each Christmas the interest of £10, left by Evan Evans in 1780, was shared among the poor. So the prayer-house of "
        "Iddon’s grandchildren, which gave the village its name, still stood at the heart of the parish that the road "
        "and the painters made famous.[[cite:f13b-lewis-betws2]]",
    ],
    cy=[
        "## Pont y pedwar arwyddlun",
        "Pont Telford yw gwaith balchaf y pentref, ac mae Cadw wedi’i rhestru’n Radd I yn bont ffordd haearn bwysig iawn a dyfeisgar ei chynllun. "
        "Fe’i codwyd yn 1815 ac 1816 yn rhan allweddol o’r ffordd newydd o Amwythig i Gaergybi, yr A5, a oedd ei hun yn gamp "
        "arwrol ym mheirianneg ei dydd. Pont Llynnon oedd ei henw cyntaf.[[cite:f13b-cadw-waterloo]]",
        "Ag un rhychwant o dros ddeg metr ar hugain, credir mai hi yw’r seithfed bont haearn fawr yn y byd. Bwriwyd yr haearn "
        "gan W. Hazeldine ac arweiniwyd y gwaith gan y fforman W. Stuttle, ac mae eu henwau wedi’u bwrw ar y pen dwyreiniol, "
        "gyda ‘Thomas Telford Engineer’ ar y pen sy’n wynebu’r pentref a’r dyddiad 1815 yn y canol.[[cite:f13b-cadw-waterloo]]",
        "Ar hyd y bwa rhed yr arysgrif fwrw, ‘This arch was constructed in the same year the battle of Waterloo was fought’. "
        "Ac yn y sbandrelau, wedi’u lliwio, mae arwyddluniau’r pedair cenedl: nid yn unig y rhosyn, yr ysgallen a’r "
        "feillionen a nododd yr hen arweinlyfrau, ond cenhinen Cymru hefyd. Yn yr addurn gwladgarol hwnnw a’i ddyddiad balch gwêl Cadw ysbryd o hyder a gobaith "
        "arloesol, mewn oes pan oedd ffyrdd newydd a haearn newydd yn newid y wlad.[[cite:f13b-cadw-waterloo,t3a-lewis-betws]]",
        "## Gwladfa gyntaf yr artistiaid",
        "Daeth y ffordd â theithwyr, ac yn eu plith daeth arlunwyr. Bu David Cox yn dod i’r mynyddoedd o gwmpas Betws mor "
        "gynnar ag 1805, a rhwng 1844 ac 1856 dychwelai bob blwyddyn.[[cite:f13b-vw-cox,f13b-mw-cox]]",
        "Ysgrifennodd am ei hiraeth am y lle: ‘I wish so much to go into North Wales, it being a country that suits my feeling "
        "as to subjects and scenery … one of the principal stations I think is of Betws-y-Coed. There the three rivers unite "
        "very near the village, all fine, rocky, and some good timber on the banks besides other scenery which will turn to "
        "good account’.[[cite:f13b-mw-cox]]",
        "Dilynodd eraill ef, a daeth y pentref bach yn yr hyn a ystyrir heddiw yn wladfa artistiaid gyntaf Prydain. Pan "
        "gyrhaeddodd yr arlunydd Clarence Whaite yn 1851, cyfrifodd ddeg artist yn byw yno, Cox yn eu plith.[[cite:f13b-vw-cox]]",
        "Mae un o luniau enwocaf Cox yn dangos angladd ym Metws-y-Coed, a’r holl gymdeithas wedi ymgynnull, a chredir mai Cox "
        "ei hun yw un o’r galarwyr, y gŵr yn y clogyn tua’r dde. Wedi ei engrafu, yn 1862, daeth yn enwog iawn, "
        "a’r pentref yn y coed gydag ef, lle cafodd yr arlunwyr eu testunau ym mywyd bob dydd ei bobl.[[cite:f13b-vw-cox]]",
        "## Eglwys, capel ac ysgol",
        "Âi bywyd y pentref a dynnai’r arlunwyr ymlaen o gwmpas ei eglwys a’i gapeli. Safai hen eglwys fechan Sant Mihangel "
        "ger cymer Conwy a Llugwy, ac roedd gan y Methodistiaid Calfinaidd ac eraill eu haddoldai eu hunain.[[cite:f13b-lewis-betws2]]",
        "Yn 1821 sefydlodd yr Arglwydd Willoughby de Eresby ysgol Eglwys, yn agored i holl blant tlawd y plwyf, gan roi £10 y "
        "flwyddyn tuag ati, a châi’r athro dŷ a gardd yn ddi-rent. Roedd hefyd ddwy ysgol Sul, y ddwy gan y capeli, a dysgai "
        "un ohonynt gymaint â 280 o oedolion a phlant gyda’i gilydd.[[cite:f13b-lewis-betws2]]",
        "Bob Nadolig rhennid llog £10, a adawyd gan Evan Evans yn 1780, ymhlith y tlodion. Felly safai betws wyrion Iddon, a "
        "roddodd ei enw i’r pentref, o hyd yng nghalon y plwyf a wnaed yn enwog gan y ffordd a’r arlunwyr.[[cite:f13b-lewis-betws2]]",
    ],
)

ADD["town:town-llanystumdwy"] = dict(
    en=[
        "## The Village by the Dwy",
        "Long before Lloyd George was born, Samuel Lewis found Llanystumdwy a small village of very pretty appearance, "
        "in a fine vale watered by the Dwy, the largest river in that part of the county, with a bridge of three arches "
        "across it near by. A fair was held there every year on 17 April.[[cite:f13b-lewis-llanyst]]",
        "The parish ran along the northern shore of Cardigan Bay, on the road from Pwllheli to Tremadog, and its 1,241 "
        "people farmed some 6,200 acres, as much of it in pasture as under the plough, with a thousand acres of woodland. "
        "The land rose gently from the bay, well wooded, with fine views of the sea.[[cite:f13b-lewis-llanyst]]",
        "The church of St John the Baptist had been almost rebuilt in 1819, a handsome building ninety feet long and "
        "thirty wide, with a north aisle built by Mrs Priestly and by Ellis Nanney of Gwynfryn. Independents, Calvinistic "
        "Methodists and Baptists had their own places of worship, and there were four Sunday schools. The late rector, "
        "Ellis Anwyl Owen, had given the living five acres of good land and built an excellent parsonage on it.[[cite:f13b-lewis-llanyst]]",
        "## Sir Hywel of the Axe",
        "The oldest house of the parish, Plas Hen, was remembered as the home of Sir Hywel y Fwyall, Hywel of the Axe, one "
        "of the most famous Welsh soldiers of his age. Hywel ap Gruffudd came of an Eifionydd family descended from "
        "Collwyn, and as a younger son he made his name in the French wars of Edward III.[[cite:f13b-lewis-llanyst,f13b-dwb-hywel]]",
        "There is truth, the Dictionary of Welsh Biography says, in the tradition that he led a company of Welshmen at "
        "Crécy in 1346, where he did much to win the day and was made a knight-banneret on the field. He was certainly "
        "at Poitiers, where his famous axe made a great impression.[[cite:f13b-dwb-hywel]]",
        "It is said that the Black Prince gave the axe a place of honour in the royal hall and ordered food to be served "
        "before it every day, which was then given to the poor as alms, a custom that, Sir John Wynn of Gwydir wrote, "
        "lasted until the time of Elizabeth. In his later years Hywel was constable of Criccieth castle, just along the "
        "coast, and Iolo Goch sang of the life of his household there.[[cite:f13b-dwb-hywel]]",
        "## The Old Houses of the Parish",
        "Other old houses stood about the parish. Abercain was the home of the Vaughans, descended from Collwyn ap Tangno, "
        "founder of one of the fifteen tribes of Gwynedd, and Gwynfryn and Trefan were both fine houses in Lewis’s day.[[cite:f13b-lewis-llanyst]]",
        "The parish looked after its own. Its school-house was built from funds of the rectory, on land given by Sir "
        "Thomas Mostyn, and William Ellis, a collector of customs at Conwy who had been born in Llanystumdwy, left the "
        "interest of £1,000 to clothe twelve of the poorest people of his home parish.[[cite:f13b-lewis-llanyst]]",
        "Trefan would one day be the home of another famous name. The writer Jan Morris lived at Plas Trefan, Llanystumdwy, "
        "and when she joined the Gorsedd at the National Eisteddfod of 1993 she took the bardic name Jan Trefan. Her ashes "
        "lie on a small island in the Dwyfor, under a stone that reads ‘Dyma mae dwy ffrind, ar derfyn un bywyd’, here "
        "are two friends, at the end of one life. So the river of Hywel of the Axe and of Lloyd George keeps one more "
        "lover of Wales beside it.[[cite:pm-jmor-dwb]]",
    ],
    cy=[
        "## Y pentref ar y Ddwy",
        "Ymhell cyn geni Lloyd George, cafodd Samuel Lewis Lanystumdwy yn bentref bach tlws iawn, mewn dyffryn teg a "
        "ddyfrheid gan y Ddwy, afon fwyaf y rhan honno o’r sir, a phont o dri bwa drosti gerllaw. Cynhelid ffair yno bob "
        "blwyddyn ar 17 Ebrill.[[cite:f13b-lewis-llanyst]]",
        "Rhedai’r plwyf ar hyd glan ogleddol Bae Ceredigion, ar y ffordd o Bwllheli i Dremadog, a ffermiai ei 1,241 o bobl "
        "tua 6,200 erw, cymaint ohono’n borfa ag o dan yr aradr, gyda mil o erwau o goed. Codai’r tir yn raddol o’r bae, yn "
        "goediog, a golygfeydd teg o’r môr.[[cite:f13b-lewis-llanyst]]",
        "Roedd eglwys Ioan Fedyddiwr wedi’i hailgodi bron yn llwyr yn 1819, adeilad hardd naw deg troedfedd o hyd a deg ar "
        "hugain o led, ag ystlys ogleddol a godwyd gan Mrs Priestly a chan Ellis Nanney o’r Gwynfryn. Roedd gan yr "
        "Annibynwyr, y Methodistiaid Calfinaidd a’r Bedyddwyr eu haddoldai eu hunain, ac roedd pedair ysgol Sul. Roedd y diweddar reithor, "
        "Ellis Anwyl Owen, wedi rhoi pum erw o dir da i’r fywoliaeth a chodi persondy rhagorol arno.[[cite:f13b-lewis-llanyst]]",
        "## Syr Hywel y Fwyall",
        "Cofid hen dŷ’r plwyf, Plas Hen, fel cartref Syr Hywel y Fwyall, un o filwyr Cymreig enwocaf ei oes. Deuai "
        "Hywel ap Gruffudd o deulu yn Eifionydd o linach Collwyn, ac fel mab iau gwnaeth ei enw yn rhyfeloedd Ffrainc "
        "Edward III.[[cite:f13b-lewis-llanyst,f13b-dwb-hywel]]",
        "Mae gwir, medd y Bywgraffiadur, yn y traddodiad iddo arwain mintai o Gymry yn Crécy yn 1346, lle gwnaeth lawer i "
        "ennill y dydd a’i wneud yn farchog baneredig ar y maes. Roedd yn bendant yn Poitiers, lle gwnaeth ei fwyell enwog "
        "argraff fawr.[[cite:f13b-dwb-hywel]]",
        "Dywedir i’r Tywysog Du roi lle anrhydeddus i’r fwyell yn y neuadd frenhinol a gorchymyn gweini bwyd o’i blaen bob "
        "dydd, a roddid wedyn i’r tlodion yn elusen, arfer a barhaodd, ysgrifennodd Syr John Wynn o Wydir, hyd oes Elisabeth. "
        "Yn ei flynyddoedd olaf bu Hywel yn gwnstabl castell Cricieth, ychydig ar hyd yr arfordir, a chanodd Iolo Goch am "
        "fywyd ei aelwyd yno.[[cite:f13b-dwb-hywel]]",
        "## Hen dai’r plwyf",
        "Safai hen dai eraill o gwmpas y plwyf. Abercain oedd cartref y Fychaniaid, disgynyddion Collwyn ap Tangno, "
        "sylfaenydd un o bymtheg llwyth Gwynedd, ac roedd Gwynfryn a Threfan ill dau’n dai hardd yn nyddiau Lewis.[[cite:f13b-lewis-llanyst]]",
        "Gofalai’r plwyf am ei bobl. Codwyd ei dŷ ysgol o arian y rheithoriaeth, ar dir a roddodd Syr Thomas Mostyn, a "
        "gadawodd William Ellis, casglwr tollau yng Nghonwy a aned yn Llanystumdwy, log £1,000 i ddilladu deuddeg o dlodion "
        "mwyaf ei blwyf genedigol.[[cite:f13b-lewis-llanyst]]",
        "Un dydd byddai Trefan yn gartref i enw enwog arall. Bu’r awdur Jan Morris yn byw ym Mhlas Trefan, Llanystumdwy, a "
        "phan ymunodd â’r Orsedd yn Eisteddfod Genedlaethol 1993 cymerodd yr enw barddol Jan Trefan. Gorwedd ei llwch ar ynys "
        "fechan yn afon Dwyfor, dan garreg sy’n dweud ‘Dyma mae dwy ffrind, ar derfyn un bywyd’. Felly mae afon Hywel y Fwyall "
        "a Lloyd George yn cadw un carwr arall i Gymru wrth ei glan.[[cite:pm-jmor-dwb]]",
    ],
)

ADD["town:town-greenfield"] = dict(
    en=[
        "## The Castle of Basingwerk",
        "Long before the mills, the mouth of the Greenfield valley was a place of war as well as of prayer. Beside the "
        "abbey there stood a castle, probably first raised by the Earls of Chester, and around it the princes of Gwynedd "
        "fought to win back the coast of Flintshire.[[cite:f13b-lewis-holywell]]",
        "In 1150 Ranulph, Earl of Chester, and Madog ap Maredudd of Powys came against Owain Gwynedd, and he met them at "
        "Coleshill, Cennadlog, close by. Against the usual custom of the Welsh, who rarely risked a pitched battle, he "
        "trusted the spirit of his men and gave battle, and he won a brilliant victory over a greater army.[[cite:f13b-lewis-holywell]]",
        "In 1157 Owain took post again at Basingwerk to await Henry II. When the king’s men pushed through the narrow "
        "pass at Coleshill, the Welsh fell on them from the woods and threw them into disorder, and Henry himself was "
        "forced to flee before he rallied his army. Afterwards he restored the castle of Basingwerk and left it strongly "
        "held. He also confirmed the gifts made to the abbey and added new freedoms, and he is said to have founded a "
        "house of the Knights Templar near by.[[cite:f13b-lewis-holywell]]",
        "The Welsh attacked it twice, the second time in 1158. Then in 1165, when it was held by Hugh de Beauchamp, the "
        "men of Owain Gwynedd took it and destroyed it so completely that not a trace of it is left. With it fell the "
        "English hold on the coast, and the shores of Flintshire came back to Gwynedd.[[cite:f13b-lewis-holywell]]",
        "## A Mitred Abbey",
        "Through all these wars the monks of Basingwerk kept their house, which Ranulph, Earl of Chester, is said to have founded in 1131 for Cistercian monks. Gerald of Wales, who lodged there in 1188, "
        "called it ‘Cellula de Basingwerk’, the little cell of Basingwerk, and it was probably the first house of the "
        "Cistercians in Wales.[[cite:f13b-lewis-holywell]]",
        "Under Edward I the house was raised to the rank of a mitred abbey, and its abbot was summoned to five "
        "parliaments of his reign. It flourished until the Dissolution, when its revenue was reckoned at £157 15s 2d, and "
        "its revenues were granted to Henry ab Harry.[[cite:f13b-lewis-holywell]]",
        "## Words Written at Basingwerk",
        "Its greatest treasure has outlived its walls. The book now called the Black Book of Basingwerk, in the National "
        "Library of Wales, holds the History of Dares, Brut y Brenhinedd, Brenhinedd y Saesson and Brut y Tywysogion, the "
        "chronicles of the Britons and of the princes, in Cymraeg.[[cite:nlw-basingwerk]]",
        "It was copied at Valle Crucis, and a large part of it, from page 89 to page 308, is in the hand of the poet "
        "Gutun Owain, whose own continuation of the chronicle runs to 1461. Its medieval wooden boards still bind it. "
        "So the house by the Greenfield shore, which Owain Gwynedd’s men fought for and the Copper King later built "
        "beside, also helped to keep the written history of Wales.[[cite:nlw-basingwerk]]",
        "## A Shore for Ships",
        "The valley’s place by the Dee made its later trade. Coal was found in great abundance in the township of Greenfield and worked on a large scale. Vessels of two hundred tons could come within two miles of "
        "Holywell at every state of the tide, and in the collieries of the parish and of Bagillt near by men dug coal "
        "that went by sea to Ireland, the Isle of Man and Liverpool. From abbey to mill to quay, Greenfield has always "
        "faced the water.[[cite:f13b-lewis-holywell]]",
    ],
    cy=[
        "## Castell Dinas Basing",
        "Ymhell cyn y melinau, roedd ceg dyffryn Maes-glas yn lle rhyfel yn ogystal â gweddi. Ger yr abaty safai castell, a "
        "godwyd gyntaf gan ieirll Caer yn ôl pob tebyg, ac o’i gwmpas ymladdodd tywysogion Gwynedd i adennill arfordir "
        "Sir y Fflint.[[cite:f13b-lewis-holywell]]",
        "Yn 1150 daeth Ranulph, iarll Caer, a Madog ap Maredudd o Bowys yn erbyn Owain Gwynedd, a chyfarfu ag hwy yng "
        "Nghennadlog gerllaw. Yn groes i arfer y Cymry, nad oeddynt yn aml yn mentro brwydr agored, ymddiriedodd yn ysbryd ei "
        "wŷr a rhoi brwydr, ac enillodd fuddugoliaeth ddisglair ar fyddin fwy.[[cite:f13b-lewis-holywell]]",
        "Yn 1157 gwersyllodd Owain eto yn Ninas Basing i ddisgwyl Harri II. Pan wthiodd gwŷr y brenin drwy’r bwlch cul yng "
        "Nghennadlog, rhuthrodd y Cymry arnynt o’r coed a’u taflu i anhrefn, a bu’n rhaid i Harri ei hun ffoi cyn iddo "
        "ailgynnull ei fyddin. Wedyn adferodd gastell Dinas Basing a’i adael â gwarchodlu cryf. "
        "Cadarnhaodd hefyd y rhoddion i’r abaty ac ychwanegu breintiau newydd, a dywedir iddo sefydlu tŷ i Farchogion y "
        "Deml gerllaw.[[cite:f13b-lewis-holywell]]",
        "Ymosododd y Cymry arno ddwywaith, yr ail dro yn 1158. Yna yn 1165, pan oedd yn nwylo Hugh de Beauchamp, cipiodd gwŷr "
        "Owain Gwynedd ef a’i ddinistrio mor llwyr fel nad oes olion ohono ar ôl. Gydag ef syrthiodd gafael y Saeson ar yr "
        "arfordir, a daeth glannau Sir y Fflint yn ôl i Wynedd.[[cite:f13b-lewis-holywell]]",
        "## Abaty meitrog",
        "Drwy’r holl ryfeloedd hyn cadwodd mynachod Dinas Basing eu tŷ, a sefydlwyd, meddir, yn 1131 gan Ranulph, iarll Caer, i fynachod Sistersaidd. Galwodd Gerallt Gymro, a letyodd yno yn 1188, ef yn "
        "‘Cellula de Basingwerk’, cell fechan Dinas Basing, a dyma dŷ cyntaf y Sistersiaid yng Nghymru yn ôl pob tebyg.[[cite:f13b-lewis-holywell]]",
        "Dan Edward I codwyd y tŷ yn abaty meitrog, a gwysiwyd ei abad i bum senedd yn ei deyrnasiad. Ffynnodd hyd y "
        "Diddymiad, pan gyfrifwyd ei incwm yn £157 15s 2c, a rhoddwyd ei incwm i Henry ab Harry.[[cite:f13b-lewis-holywell]]",
        "## Geiriau a ysgrifennwyd yn Ninas Basing",
        "Mae ei drysor mwyaf wedi goroesi ei furiau. Mae’r llyfr a elwir heddiw yn Llyfr Du Basing, yn Llyfrgell Genedlaethol "
        "Cymru, yn cynnwys Ystoria Dared, Brut y Brenhinedd, Brenhinedd y Saesson a Brut y Tywysogion, croniclau’r "
        "Brytaniaid a’r tywysogion, yn Gymraeg.[[cite:nlw-basingwerk]]",
        "Fe’i copïwyd yng Nglyn y Groes, ac mae rhan fawr ohono, o dudalen 89 i dudalen 308, yn llaw’r bardd Gutun Owain, y "
        "mae ei barhad ei hun o’r cronicl yn rhedeg hyd 1461. Mae ei gloriau pren canoloesol yn ei rwymo o hyd. Felly "
        "helpodd y tŷ ar lan Maes-glas, yr ymladdodd gwŷr Owain Gwynedd drosto ac yr adeiladodd Brenin y Copr wrth ei ymyl "
        "wedyn, i gadw hanes ysgrifenedig Cymru hefyd.[[cite:nlw-basingwerk]]",
        "## Glan i longau",
        "Lle’r dyffryn ger Dyfrdwy a wnaeth ei fasnach ddiweddarach. Cafwyd glo’n helaeth iawn yn nhrefgordd Maes-glas a’i weithio ar raddfa fawr. Gallai llongau dau gan tunnell ddod o fewn dwy filltir i "
        "Dreffynnon ar bob llanw, ac yng nglofeydd y plwyf a Bagillt gerllaw cloddiai dynion lo a âi ar y môr i Iwerddon, "
        "Ynys Manaw a Lerpwl. O abaty i felin i gei, mae Maes-glas wedi wynebu’r dŵr erioed.[[cite:f13b-lewis-holywell]]",
    ],
)
