"""Ten-minute long reads, batch c (2 December 2026): new sections for eight long reads, paired EN/CY.

Lines go just before each page's "## Reading More" section (or at the end). Sources were opened and read.
"""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)   # short/by/note are (en, cy) pairs


# ---------------------------------------------------------------- iron-and-tinplate
_c("stenc-iron-and-tinplate-a", ("DWB, John Hughes", "Y Bywgraffiadur, John Hughes"),
   "HUGHES, JOHN (1814 - 1889), engineer and pioneer of iron-works in Russia",
   ("Annie Gwenllian Jones, Dictionary of Welsh Biography (1959)", "Annie Gwenllian Jones, Y Bywgraffiadur Cymreig (1959)"),
   ("Born at Merthyr, trained at Cyfarthfa, then Ebbw Vale, Newport and Millwall; formed the New Russia Company in 1869; "
    "took ironworkers from Merthyr, Dowlais and Rhymney; the town was named Hughesoffka after him; died 1889, his sons carried on; later renamed Stalino",
    "Ganed ym Merthyr, hyfforddwyd yng Nghyfarthfa, yna Glynebwy, Casnewydd a Millwall; ffurfiodd y New Russia Company yn 1869; "
    "aeth â gweithwyr haearn o Ferthyr, Dowlais a Rhymni; enwyd y dref yn Hughesoffka ar ei ôl; bu farw 1889 a pharhaodd ei feibion; ailenwyd hi’n Stalino"),
   "https://biography.wales/article/s-HUGH-JOH-1814")
_c("stenc-iron-and-tinplate-b", ("Glamorgan Archives", "Archifau Morgannwg"),
   "Founding the New Russia Company (1868–1871), in Hughesovka: An Industrial City with Welsh Roots",
   ("Glamorgan Archives online exhibition", "Arddangosfa ar-lein Archifau Morgannwg"),
   ("Hughes surveyed the steppe himself and chose a site on the Kalmius River; the company was registered in London on 3 July 1869; "
    "in 1870 he sailed with eight shiploads of equipment and about a hundred ironworkers and miners, mostly from South Wales; the first blast furnace was lit on 24 April 1871",
    "Aeth Hughes i weld y paith ei hun a dewis safle ar afon Kalmius; cofrestrwyd y cwmni yn Llundain ar 3 Gorffennaf 1869; "
    "yn 1870 hwyliodd gydag wyth llwyth llong o offer a thua chant o weithwyr haearn a glowyr, y rhan fwyaf o Dde Cymru; taniwyd y ffwrnais chwyth gyntaf ar 24 Ebrill 1871"),
   "https://glamarchives.gov.uk/hughesovka-an-industrial-city-with-welsh-roots/founding-the-new-russia-company-1868-1871")

ADD["iron-and-tinplate"] = dict(
    en=[
        "## Hughesovka: A Merthyr Ironmaster on the Steppe",
        "The skill of the Welsh ironworks did not stay in Wales. The finest example is John Hughes, born at Merthyr Tydfil in 1814, who learnt his trade at the Cyfarthfa ironworks, one of the four great works of Merthyr. "
        "He went on to the works at Ebbw Vale and Newport, and then became general manager of the Millwall iron works on the Thames in London. "
        "There he made his name for better ways of making steel, and the fame of it reached as far as Russia.[[cite:stenc-iron-and-tinplate-a]]",
        "Russia had few railways, and it bought its rails and iron at great cost from Merthyr and Dowlais. Its government wanted works of its own, and it asked the man from Merthyr to build them. "
        "Hughes would not agree to anything until he had seen the ground with his own eyes. He travelled the open steppe and chose a lonely spot on the Kalmius River, in the Donets basin, where coal lay close and water was plentiful. "
        "The New Russia Company was registered in London on 3 July 1869.[[cite:stenc-iron-and-tinplate-b,stenc-iron-and-tinplate-a]]",
        "In the summer of 1870 Hughes sailed for Russia with eight shiploads of equipment and about a hundred skilled ironworkers and miners, most of them from South Wales. "
        "From Taganrog on the Sea of Azov they went on by ox-drawn wagon across open country. The first winter was hard, but the Welsh crews built the works, and on 24 April 1871 the first blast furnace was lit.[[cite:stenc-iron-and-tinplate-b]]",
        "A whole town grew up around the furnaces, and it was named Hughesovka after him. Men and families came from Merthyr, Dowlais and Rhymney, and the works became the heart of the great industrial region of the Don basin. "
        "When John Hughes died in 1889 his four sons carried on the business, and his son Arthur ran the works. Arthur married Augusta James of Llanover, and the poet-preacher Islwyn married them. "
        "After 1917 the company was taken over, and the town was later named Stalino; today it is the city of Donetsk.[[cite:stenc-iron-and-tinplate-a]]",
        "The story is kept in Wales. Glamorgan Archives holds the papers of the families who went to Hughesovka, and tells the rise of the town from a windswept site on the steppe to a great industrial city with Welsh roots. "
        "It is a proud thought: the furnace craft of Merthyr, learnt in the valleys of Morgannwg, lit up a city a whole continent away.[[cite:stenc-iron-and-tinplate-b]]",
    ],
    cy=[
        "## Hughesovka: Meistr Haearn o Ferthyr ar y Paith",
        "Nid arhosodd crefft gweithfeydd haearn Cymru yng Nghymru. Yr enghraifft orau yw John Hughes, a aned ym Merthyr Tudful yn 1814, ac a ddysgodd ei grefft yng ngwaith haearn Cyfarthfa, un o bedwar gwaith mawr Merthyr. "
        "Aeth ymlaen i weithfeydd Glynebwy a Chasnewydd, ac yna’n rheolwr cyffredinol gwaith haearn Millwall ar afon Tafwys yn Llundain. "
        "Yno gwnaeth ei enw am ffyrdd gwell o wneud dur, ac aeth y sôn amdano cyn belled â Rwsia.[[cite:stenc-iron-and-tinplate-a]]",
        "Ychydig o reilffyrdd oedd gan Rwsia, a phrynai ei chledrau a’i haearn am bris mawr o Ferthyr a Dowlais. Roedd ei llywodraeth am gael gweithfeydd ei hun, a gofynnodd i’r gŵr o Ferthyr eu codi. "
        "Ni fynnai Hughes gytuno i ddim nes iddo weld y tir â’i lygaid ei hun. Teithiodd y paith agored a dewis lle unig ar afon Kalmius, ym masn y Donets, lle’r oedd glo gerllaw a digon o ddŵr. "
        "Cofrestrwyd y New Russia Company yn Llundain ar 3 Gorffennaf 1869.[[cite:stenc-iron-and-tinplate-b,stenc-iron-and-tinplate-a]]",
        "Yn haf 1870 hwyliodd Hughes i Rwsia gydag wyth llwyth llong o offer a thua chant o weithwyr haearn a glowyr medrus, y rhan fwyaf ohonynt o Dde Cymru. "
        "O Taganrog ar Fôr Azov aethant ymlaen mewn wagenni ychen ar draws gwlad agored. Bu’r gaeaf cyntaf yn galed, ond cododd y criwiau Cymreig y gwaith, ac ar 24 Ebrill 1871 taniwyd y ffwrnais chwyth gyntaf.[[cite:stenc-iron-and-tinplate-b]]",
        "Tyfodd tref gyfan o amgylch y ffwrneisi, a’i henwi’n Hughesovka ar ei ôl. Daeth dynion a theuluoedd o Ferthyr, Dowlais a Rhymni, a daeth y gwaith yn galon i ardal ddiwydiannol fawr basn y Don. "
        "Pan fu farw John Hughes yn 1889 cariodd ei bedwar mab y busnes ymlaen, a’i fab Arthur oedd yn rheoli’r gwaith. Priododd Arthur ag Augusta James o Lanofer, a’r bardd-bregethwr Islwyn a’u priododd. "
        "Ar ôl 1917 cymerwyd y cwmni oddi arnynt, ac yn ddiweddarach galwyd y dref yn Stalino; heddiw dinas Donetsk yw hi.[[cite:stenc-iron-and-tinplate-a]]",
        "Cedwir yr hanes yng Nghymru. Mae Archifau Morgannwg yn cadw papurau’r teuluoedd a aeth i Hughesovka, ac yn adrodd twf y dref o safle gwyntog ar y paith i ddinas ddiwydiannol fawr â gwreiddiau Cymreig. "
        "Mae’n destun balchder: crefft ffwrnais Merthyr, a ddysgwyd yng nghymoedd Morgannwg, a oleuodd ddinas gyfandir cyfan i ffwrdd.[[cite:stenc-iron-and-tinplate-b]]",
    ],
)

# ---------------------------------------------------------------- blitz-on-wales
_c("stenc-blitz-on-wales-a", ("National Gallery, Manod", "Yr Oriel Genedlaethol, Manod"),
   "Manod: The Nation’s Treasure Caves (press release, 2018)",
   ("The National Gallery, London", "Yr Oriel Genedlaethol, Llundain"),
   ("In 1940 Churchill vetoed sending the paintings to Canada; the disused Manod slate mine near Blaenau Ffestiniog was chosen; the entrance was enlarged with explosives, "
    "brick ‘bungalows’ built inside, ‘elephant’ cases made for the lorries; by summer 1941 the whole collection was there, for four years; the lessons led to air conditioning and a Conservation Department",
    "Yn 1940 gwrthododd Churchill anfon y lluniau i Ganada; dewiswyd hen chwarel lechi Manod ger Blaenau Ffestiniog; lledwyd y fynedfa â ffrwydron, "
    "codwyd ‘byngalos’ brics y tu mewn a gwnaed cistiau ‘eliffant’ i’r lorïau; erbyn haf 1941 roedd yr holl gasgliad yno, am bedair blynedd; arweiniodd y gwersi at aerdymheru ac Adran Gadwraeth"),
   "https://www.nationalgallery.org.uk/about-us/press-and-media/press-releases/manod-the-nation-s-treasure-caves")
_c("stenc-blitz-on-wales-b", ("National Gallery, Canaletto", "Yr Oriel Genedlaethol, Canaletto"),
   "How a Canaletto painting found refuge in Wales",
   ("The National Gallery, London", "Yr Oriel Genedlaethol, Llundain"),
   ("All the paintings left London in the ten days before war was declared on 3 September 1939; Churchill told Kenneth Clark to ‘hide them in caves and cellars’; "
    "Canaletto’s The Stonemason’s Yard sheltered at the National Library of Wales and then at Manod, and came back to the Library on loan in 2024",
    "Gadawodd yr holl luniau Lundain yn y deg diwrnod cyn cyhoeddi rhyfel ar 3 Medi 1939; dywedodd Churchill wrth Kenneth Clark am eu ‘cuddio mewn ogofâu a seleri’; "
    "bu The Stonemason’s Yard gan Canaletto yn Llyfrgell Genedlaethol Cymru ac yna ym Manod, a daeth yn ôl i’r Llyfrgell ar fenthyg yn 2024"),
   "https://www.nationalgallery.org.uk/stories/how-a-canaletto-painting-found-refuge-in-wales")

ADD["blitz-on-wales"] = dict(
    en=[
        "## The Treasures Wales Kept Safe",
        "While the bombs fell on the ports, Wales was also keeping safe something that belonged to everyone. In the ten days before war was declared on 3 September 1939, the National Gallery in London took every one of its paintings off its walls and sent them away from a city that expected to be bombed.[[cite:stenc-blitz-on-wales-b]]",
        "They came to Wales. The National Library of Wales at Aberystwyth gave shelter to some of them, among them Canaletto’s great Venice scene, The Stonemason’s Yard.[[cite:stenc-blitz-on-wales-b]] "
        "In the dark summer of 1940, when France had fallen and invasion seemed near, some thought the whole collection should be shipped to Canada. The Prime Minister would not have it. "
        "He told the Gallery’s director, Kenneth Clark: “Hide them in caves and cellars, but not one picture shall leave this island.”[[cite:stenc-blitz-on-wales-a,stenc-blitz-on-wales-b]]",
        "The cave they chose was in the slate mountains of Meirionnydd: the disused Manod slate mine above Blaenau Ffestiniog, hundreds of feet under the rock. "
        "Its entrance was blasted wider with explosives so that the largest canvases could pass, and small brick “bungalows” were built inside the caverns to keep the paintings at an even warmth and dampness. "
        "Special cases, nicknamed “elephant” cases, were made to carry the pictures on lorries along the winding roads and over the little bridges of north Wales.[[cite:stenc-blitz-on-wales-a,stenc-blitz-on-wales-b]]",
        "By the summer of 1941 the whole collection was together again in its new home under the mountain, and there it stayed for four years, while the Gallery’s own building in London was badly damaged by the bombing. "
        "The slate caverns taught the keepers a lesson. Never before had a whole collection been watched in such steady conditions, and the paintings thrived. "
        "When they went home after the war, the Gallery planned air conditioning for its rebuilt rooms and set up a new Conservation Department.[[cite:stenc-blitz-on-wales-a]]",
        "The bond did not end in 1945. In 2024, for the Gallery’s two hundredth year, The Stonemason’s Yard came back on loan to the National Library of Wales, more than eighty years after it first found refuge there.[[cite:stenc-blitz-on-wales-b]] "
        "In the years when Swansea, Cardiff and Pembroke Dock burned, the rock of Wales kept the great paintings of Europe safe for everyone.",
    ],
    cy=[
        "## Y Trysorau a Gadwodd Cymru’n Ddiogel",
        "Tra syrthiai’r bomiau ar y porthladdoedd, roedd Cymru hefyd yn cadw’n ddiogel rywbeth a berthynai i bawb. Yn y deg diwrnod cyn cyhoeddi rhyfel ar 3 Medi 1939, tynnodd yr Oriel Genedlaethol yn Llundain bob un o’i lluniau oddi ar y waliau a’u hanfon i ffwrdd o ddinas a ddisgwyliai gael ei bomio.[[cite:stenc-blitz-on-wales-b]]",
        "Daethant i Gymru. Rhoddodd Llyfrgell Genedlaethol Cymru yn Aberystwyth loches i rai ohonynt, yn eu plith olygfa fawr Canaletto o Fenis, The Stonemason’s Yard.[[cite:stenc-blitz-on-wales-b]] "
        "Yn haf tywyll 1940, wedi i Ffrainc syrthio a goresgyniad i’w weld yn agos, credai rhai y dylid anfon yr holl gasgliad i Ganada. Ni fynnai’r Prif Weinidog hynny. "
        "Dywedodd wrth gyfarwyddwr yr Oriel, Kenneth Clark: “Cuddiwch hwy mewn ogofâu a seleri, ond ni chaiff yr un llun adael yr ynys hon.”[[cite:stenc-blitz-on-wales-a,stenc-blitz-on-wales-b]]",
        "Roedd yr ogof a ddewiswyd ym mynyddoedd llechi Meirionnydd: hen chwarel lechi Manod uwchben Blaenau Ffestiniog, gannoedd o droedfeddi dan y graig. "
        "Lledwyd ei mynedfa â ffrwydron er mwyn i’r cynfasau mwyaf fynd drwodd, a chodwyd “byngalos” bach o frics y tu mewn i’r ceudyllau i gadw’r lluniau mewn gwres a lleithder cyson. "
        "Gwnaed cistiau arbennig, a elwid yn gistiau “eliffant”, i gludo’r lluniau ar lorïau ar hyd ffyrdd troellog a thros bontydd bach gogledd Cymru.[[cite:stenc-blitz-on-wales-a,stenc-blitz-on-wales-b]]",
        "Erbyn haf 1941 roedd yr holl gasgliad ynghyd eto yn ei gartref newydd dan y mynydd, ac yno y bu am bedair blynedd, tra difrodwyd adeilad yr Oriel ei hun yn Llundain yn ddrwg gan y bomio. "
        "Dysgodd y ceudyllau llechi wers i’r ceidwaid. Ni fu casgliad cyfan erioed o’r blaen dan wyliadwriaeth mewn amodau mor sefydlog, a ffynnodd y lluniau. "
        "Pan aethant adref wedi’r rhyfel, cynlluniodd yr Oriel aerdymheru i’w hystafelloedd newydd a sefydlu Adran Gadwraeth newydd.[[cite:stenc-blitz-on-wales-a]]",
        "Ni ddaeth y cwlwm i ben yn 1945. Yn 2024, yn ddeucanmlwyddiant yr Oriel, daeth The Stonemason’s Yard yn ôl ar fenthyg i Lyfrgell Genedlaethol Cymru, dros bedwar ugain mlynedd wedi iddo gael lloches yno gyntaf.[[cite:stenc-blitz-on-wales-b]] "
        "Yn y blynyddoedd pan losgai Abertawe, Caerdydd a Doc Penfro, cadwodd craig Cymru luniau mawr Ewrop yn ddiogel i bawb.",
    ],
)

# ---------------------------------------------------------------- copperopolis
_c("stenc-copperopolis-a", ("Museum Wales, La Serena", "Amgueddfa Cymru, La Serena"),
   "LA SERENA, full hull ship model (2010.44)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("Full hull model of the copper ore barque La Serena of Swansea, linked with the shipping company Bath & Co.",
    "Model llawn o’r barc mwyn copr La Serena o Abertawe, a gysylltir â’r cwmni llongau Bath & Co."),
   "https://museum.wales/collections/online/object/d4ad4774-1477-3179-a401-b52ee58bdd51")
_c("stenc-copperopolis-b", ("Visit Swansea Bay, Cape Horners", "Croeso Bae Abertawe, Morwyr yr Horn"),
   "Discover with Jo: a Cape Horner’s life at sea",
   ("Visit Swansea Bay, with Swansea Museum (2020)", "Croeso Bae Abertawe, gydag Amgueddfa Abertawe (2020)"),
   ("Cape Horners sailed round Cape Horn in copper ore barques such as the Zeta, coal out and copper ore home; crews mainly Welsh, many from Gower; barques built for strength not speed; "
    "dangers of fire in the coal cargo; to be a Swansea Cape Horner was a character reference; Swansea Museum keeps Thomas Webborn’s piccolo and Polly the parrot",
    "Hwyliai Morwyr yr Horn o amgylch yr Horn mewn barciau mwyn copr fel y Zeta, glo allan a mwyn copr adref; criwiau Cymreig gan mwyaf, llawer o Benrhyn Gŵyr; barciau a wnaed i fod yn gryf nid yn gyflym; "
    "perygl tân yn y llwyth glo; roedd bod yn un o Forwyr yr Horn o Abertawe yn eirda; mae Amgueddfa Abertawe yn cadw pib Thomas Webborn a Polly’r parot"),
   "https://www.visitswanseabay.com/blog/post/discover-with-jo-a-cape-horners-life-at-sea/")

ADD["copperopolis"] = dict(
    en=[
        "## The Cape Horners",
        "As the furnaces of the Tawe grew hungrier for ore, Swansea sent its own ships to the far side of the world to fetch it. "
        "The men who sailed them were the Cape Horners, and they are among the bravest seafarers Wales has known. "
        "To reach the mines of Chile they had to round Cape Horn, the southern tip of South America, one of the most dangerous seaways on earth.[[cite:stenc-copperopolis-b]]",
        "Their ships were the copper ore barques, heavy sailing ships built for strength and not for speed. They went out loaded with Welsh coal and came home loaded with copper ore for the smelting works. "
        "They used sail, not steam, because a steamer would have needed to stop for coal again and again on so long a voyage. "
        "Some of the best known belonged to the Swansea firm of Bath, and Amgueddfa Cymru – Museum Wales holds a fine model of one of them, the barque La Serena of Swansea.[[cite:stenc-copperopolis-a,stenc-copperopolis-b]]",
        "The crews were mostly Welsh, and many were country lads from Gower and the farms around the town, where land and work were scarce. "
        "Life on board was hard. The crew’s quarters were dark and cold, and the dangers were many: a coal cargo could catch fire far out at sea, and a badly stowed cargo of ore could shift in a storm. "
        "Yet the Swansea men were known and respected among the sailing world. To have sailed as a Swansea Cape Horner was itself a character reference, and a captain who saw it on a man’s papers knew he had a seaman worth his place.[[cite:stenc-copperopolis-b]]",
        "Small things they carried home are still kept in Swansea Museum. There is the piccolo that Thomas Webborn (1850 to 1936) played on his voyages to South America, sharks’ teeth from the southern seas, "
        "and a green parrot called Polly, brought home from Brazil by the Swansea sailor Tom Eynon in about 1912 for his sister Freda.[[cite:stenc-copperopolis-b]]",
        "Every copper sheet that left the Hafod and Morfa works, every bolt for the Navy’s ships and every copper pot sold across the world, began with the courage of these men. "
        "Copperopolis was built by the furnacemen of the Tawe, and by the Cape Horners who brought the ore round the end of the world.",
    ],
    cy=[
        "## Morwyr yr Horn",
        "Wrth i ffwrneisi’r Tawe newynu fwyfwy am fwyn, anfonodd Abertawe ei llongau ei hun i ben draw’r byd i’w gyrchu. "
        "Morwyr yr Horn oedd y dynion a’u hwyliai, ac maent ymhlith y morwyr dewraf a fu gan Gymru erioed. "
        "I gyrraedd mwyngloddiau Chile roedd yn rhaid iddynt rowndio Penrhyn yr Horn, blaen deheuol De America, un o’r moroedd peryclaf ar y ddaear.[[cite:stenc-copperopolis-b]]",
        "Eu llongau oedd y barciau mwyn copr, llongau hwylio trwm a wnaed i fod yn gryf ac nid yn gyflym. Aent allan yn llawn glo Cymru a dod adref yn llawn mwyn copr i’r gweithfeydd toddi. "
        "Defnyddient hwyliau, nid ager, gan y byddai llong ager wedi gorfod aros am lo dro ar ôl tro ar fordaith mor hir. "
        "Perthynai rhai o’r rhai enwocaf i gwmni Bath o Abertawe, ac mae Amgueddfa Cymru yn cadw model hardd o un ohonynt, y barc La Serena o Abertawe.[[cite:stenc-copperopolis-a,stenc-copperopolis-b]]",
        "Cymry oedd y criwiau gan mwyaf, a llawer yn llanciau gwlad o Benrhyn Gŵyr a’r ffermydd o amgylch y dref, lle’r oedd tir a gwaith yn brin. "
        "Roedd bywyd ar fwrdd yn galed. Roedd llety’r criw yn dywyll ac oer, a’r peryglon yn niferus: gallai llwyth glo fynd ar dân ymhell allan ar y môr, a gallai llwyth mwyn a stwiwyd yn wael symud mewn storm. "
        "Er hynny, roedd dynion Abertawe yn adnabyddus ac yn uchel eu parch ym myd y llongau hwylio. Roedd bod wedi hwylio fel un o Forwyr yr Horn o Abertawe ynddo’i hun yn eirda, a gwyddai capten a’i gwelai ar bapurau dyn fod ganddo forwr gwerth ei le.[[cite:stenc-copperopolis-b]]",
        "Cedwir pethau bach a gariwyd adref ganddynt yn Amgueddfa Abertawe o hyd. Dyna’r bib a chwaraeai Thomas Webborn (1850 i 1936) ar ei fordeithiau i Dde America, dannedd siarc o’r moroedd deheuol, "
        "a pharot gwyrdd o’r enw Polly, a ddygwyd adref o Frasil gan y morwr o Abertawe Tom Eynon tua 1912 i’w chwaer Freda.[[cite:stenc-copperopolis-b]]",
        "Dechreuodd pob llen gopr a adawodd weithfeydd yr Hafod a Morfa, pob bollt i longau’r Llynges a phob crochan copr a werthwyd ar draws y byd, gyda dewrder y dynion hyn. "
        "Codwyd Copperopolis gan ffwrneiswyr y Tawe, a chan Forwyr yr Horn a ddaeth â’r mwyn o amgylch pen draw’r byd.",
    ],
)

# ---------------------------------------------------------------- kingdom-divided
_c("stenc-kingdom-divided-a", ("DWB, Rowland Heylin", "Y Bywgraffiadur, Rowland Heylin"),
   "HEYLIN, ROWLAND (1562? - 1631), alderman of London and publisher of Welsh books",
   ("Arthur Herbert Dodd, Dictionary of Welsh Biography (1959)", "Arthur Herbert Dodd, Y Bywgraffiadur Cymreig (1959)"),
   ("Of the Powys family of Heylin of Pentreheylin; an ancestor was Llywelyn ap Gruffudd’s envoy in 1277; London ironmonger and sheriff in 1624; with Sir Thomas Myddelton paid for Welsh books, 1630–32, "
    "among them John Davies’s dictionary, Rowland Vaughan’s Practice of Piety and the Welsh quarto Bible of 1630 bound with the Prayer Book and Edmund Prys’s psalter",
    "O deulu Heylin, Pentreheylin, Powys; bu un o’i hynafiaid yn llysgennad i Lywelyn ap Gruffudd yn 1277; haearnwerthwr yn Llundain a siryf yn 1624; gyda Syr Thomas Myddelton talodd am lyfrau Cymraeg, 1630–32, "
    "yn eu plith geiriadur John Davies, Ymarfer o Dduwioldeb Rowland Vaughan a Beibl Cymraeg pedwarplyg 1630 wedi’i rwymo gyda’r Llyfr Gweddi a salmau Edmwnd Prys"),
   "https://biography.wales/article/s-HEYL-ROW-1562")
_c("stenc-kingdom-divided-b", ("DWB, Rhys Prichard", "Y Bywgraffiadur, Rhys Prichard"),
   "PRICHARD, RHYS (‘Yr Hen Ficer’; 1579? - 1644), cleric and poet",
   ("David Gwenallt Jones, Dictionary of Welsh Biography (1959)", "David Gwenallt Jones, Y Bywgraffiadur Cymreig (1959)"),
   ("Probably born at Llandovery; Jesus College, Oxford; vicar of Llandovery from 1602; chancellor of St Davids in 1626; died about December 1644; "
    "his verses printed by Stephen Hughes from 1658, gathered in 1681 as Canwyll y Cymry",
    "Ganed yn Llanymddyfri yn ôl pob tebyg; Coleg Iesu, Rhydychen; ficer Llanymddyfri o 1602; canghellor Tyddewi yn 1626; bu farw tua Rhagfyr 1644; "
    "argraffwyd ei benillion gan Stephen Hughes o 1658, a’u casglu yn 1681 fel Canwyll y Cymry"),
   "https://biography.wales/article/s-PRIC-RHY-1579")

ADD["kingdom-divided"] = dict(
    en=[
        "## A Bible for Every Home and the Old Vicar’s Candle",
        "The Wales that went to war in 1642 was a Wales that read and sang its faith in Cymraeg. Two gifts of the years just before the war did much to make it so.",
        "The first was a Bible small enough for a family to own. William Morgan’s great Bible of 1588 was a large book for the pulpit. "
        "In 1630 a smaller quarto Bible in Cymraeg came from the London press, bound together with the Book of Common Prayer and the metrical psalms of Edmund Prys, so that a household could have the Scriptures, the service and the hymns in one volume. "
        "It was remembered as y Beibl Bach, the Little Bible.[[cite:stenc-kingdom-divided-a]]",
        "It was paid for by two Welshmen who had done well in London. One was Sir Thomas Myddelton. The other was Rowland Heylin, of the old Powys family of Heylin of Pentreheylin on the Vyrnwy, whose ancestor Grono ab Heilyn had been the envoy of Llywelyn ap Gruffudd to Edward I in 1277. "
        "Heylin rose to be master of the Ironmongers’ Company and sheriff of London in 1624, and he spent his fortune on Welsh books. Between 1630 and 1632 the two men also paid for John Davies of Mallwyd’s great Welsh and Latin dictionary and for Rowland Vaughan’s Cymraeg translation of The Practice of Piety. "
        "People who knew Heylin called him “a man of singular goodness”.[[cite:stenc-kingdom-divided-a]]",
        "The second gift was the verse of Rhys Prichard, the Old Vicar (yr Hen Ficer) of Llandovery. Most likely born in the town, he studied at Jesus College, Oxford, became vicar of Llandovery in 1602, and in 1626 was made chancellor of St Davids. "
        "He taught his people in simple, homely verses in their own Cymraeg, easy to learn and to remember. He died about December 1644, in the middle of the war, and was laid to rest at St Davids.[[cite:stenc-kingdom-divided-b]]",
        "After his death the preacher Stephen Hughes gathered the vicar’s verses and printed them, in parts from about 1658 and as one book in 1681, under the title Canwyll y Cymry, “the Candle of the Cymry”. "
        "For generations it was read beside the Little Bible in homes across Wales.[[cite:stenc-kingdom-divided-b]] "
        "When the king’s men and Parliament’s men argued over church and crown, the farmers of Wales already had the Word in their own tongue on their own shelves.",
    ],
    cy=[
        "## Beibl i Bob Cartref a Channwyll yr Hen Ficer",
        "Roedd y Gymru a aeth i ryfel yn 1642 yn Gymru a ddarllenai ac a ganai ei ffydd yn Gymraeg. Gwnaeth dwy rodd o’r blynyddoedd yn union cyn y rhyfel lawer i sicrhau hynny.",
        "Y gyntaf oedd Beibl digon bach i deulu fod yn berchen arno. Llyfr mawr i’r pulpud oedd Beibl mawr William Morgan yn 1588. "
        "Yn 1630 daeth Beibl Cymraeg pedwarplyg llai o’r wasg yn Llundain, wedi’i rwymo ynghyd â’r Llyfr Gweddi Gyffredin a salmau cân Edmwnd Prys, fel y gallai aelwyd gael yr Ysgrythur, y gwasanaeth a’r emynau mewn un gyfrol. "
        "Fe’i cofiwyd fel y Beibl Bach.[[cite:stenc-kingdom-divided-a]]",
        "Talwyd amdano gan ddau Gymro a lwyddodd yn Llundain. Un oedd Syr Thomas Myddelton. Y llall oedd Rowland Heylin, o hen deulu Heylin, Pentreheylin ar afon Efyrnwy ym Mhowys, y bu ei hynafiad Grono ab Heilyn yn llysgennad Llywelyn ap Gruffudd at Edward I yn 1277. "
        "Codwyd Heylin yn feistr Cwmni’r Haearnwerthwyr ac yn siryf Llundain yn 1624, a gwariodd ei ffortiwn ar lyfrau Cymraeg. Rhwng 1630 a 1632 talodd y ddau hefyd am eiriadur mawr Cymraeg a Lladin John Davies o Fallwyd ac am gyfieithiad Rowland Vaughan o’r Practice of Piety, Yr Ymarfer o Dduwioldeb. "
        "Galwai’r rhai a adwaenai Heylin ef yn “ŵr o ddaioni neilltuol”.[[cite:stenc-kingdom-divided-a]]",
        "Yr ail rodd oedd penillion Rhys Prichard, yr Hen Ficer o Lanymddyfri. Fe’i ganed yn y dref yn ôl pob tebyg, astudiodd yng Ngholeg Iesu, Rhydychen, daeth yn ficer Llanymddyfri yn 1602, ac yn 1626 fe’i gwnaed yn ganghellor Tyddewi. "
        "Dysgai ei bobl mewn penillion syml, cartrefol yn eu Cymraeg eu hunain, yn hawdd eu dysgu a’u cofio. Bu farw tua Rhagfyr 1644, yng nghanol y rhyfel, a’i gladdu yn Nhyddewi.[[cite:stenc-kingdom-divided-b]]",
        "Wedi ei farw casglodd y pregethwr Stephen Hughes benillion y ficer a’u hargraffu, yn rhannau o tua 1658 ac fel un llyfr yn 1681, dan y teitl Canwyll y Cymry. "
        "Am genedlaethau fe’i darllenwyd wrth ochr y Beibl Bach mewn cartrefi ledled Cymru.[[cite:stenc-kingdom-divided-b]] "
        "Pan ddadleuai gwŷr y brenin a gwŷr y Senedd dros eglwys a choron, roedd gan ffermwyr Cymru eisoes y Gair yn eu hiaith eu hunain ar eu silffoedd eu hunain.",
    ],
)

# ---------------------------------------------------------------- glyndwr
_c("stenc-glyndwr-a", ("DWB, Henry Dwn", "Y Bywgraffiadur, Henry Dwn"),
   "DWN or DON, HENRY (before c. 1354 - November 1416), landowner and rebel",
   ("John K. Bollard, Dictionary of Welsh Biography (2019)", "John K. Bollard, Y Bywgraffiadur Cymreig (2019)"),
   ("Of Croesasgwrn, Llangyndeyrn, descended from Llywelyn ap Gwrgan, lord of Kidwelly; served in France in 1369 and in Ireland in 1394–95; with Owain by 1403; Owain’s Latin letter to ‘our very dear and entirely well beloved Henri Don’; "
    "with Owain at the taking of Carmarthen in July 1403; took a ship in Carmarthen port on 28 September; attacked Kidwelly three times, with French and Breton help on 3 October; pardoned in 1413; died November 1416",
    "O Groesasgwrn, Llangyndeyrn, o linach Llywelyn ap Gwrgan, arglwydd Cydweli; ymladdodd yn Ffrainc yn 1369 ac yn Iwerddon yn 1394–95; gydag Owain erbyn 1403; llythyr Lladin Owain at ‘ein hannwyl a’n holl-annwyl Henri Don’; "
    "gydag Owain pan gipiwyd Caerfyrddin ym mis Gorffennaf 1403; cipiodd long ym mhorthladd Caerfyrddin ar 28 Medi; ymosododd ar Gydweli deirgwaith, gyda chymorth Ffrainc a Llydaw ar 3 Hydref; pardwn yn 1413; bu farw Tachwedd 1416"),
   "https://biography.wales/article/s12-DWN0-HEN-1354")
_c("stenc-glyndwr-b", ("DWB, Hopcyn ap Tomas", "Y Bywgraffiadur, Hopcyn ap Tomas"),
   "HOPCYN ap TOMAS (c. 1330 - after 1403), gentleman",
   ("Griffith John Williams, Dictionary of Welsh Biography (1959)", "Griffith John Williams, Y Bywgraffiadur Cymreig (1959)"),
   ("Of Ynysdawy, Llangyfelach; a chief patron of the bards of South Wales and a collector of Welsh manuscripts, with five awdlau to him in the Red Book of Hergest; "
    "in 1403 Owain, at Carmarthen, sent for him to explain what the old prophecies foretold; he was called ‘Maister of Brut’",
    "O Ynysdawy, Llangyfelach; un o brif noddwyr beirdd y De a chasglwr llawysgrifau Cymraeg, gyda phum awdl iddo yn Llyfr Coch Hergest; "
    "yn 1403 anfonodd Owain, yng Nghaerfyrddin, amdano i egluro’r hyn a ddywedai’r hen broffwydoliaethau; fe’i gelwid yn ‘Maister of Brut’"),
   "https://biography.wales/article/s-HOPC-APT-1330")

ADD["glyndwr"] = dict(
    en=[
        "## To Henry Dwnn, and the Master of the Brut, 1403",
        "Owain did not only write to kings. Some of his letters went to the gentlemen of Wales, calling them to his banner, and one of them shows how he spoke to his own people. "
        "It was written in Latin “to our very dear and entirely well beloved Henri Don”, and in it the prince of Wales commands, requires and entreats Henry Dwnn to come to him “with the greatest force possible”.[[cite:stenc-glyndwr-a]]",
        "Henry Dwnn was a soldier of long experience. He lived at Croesasgwrn in the parish of Llangyndeyrn in Carmarthenshire, and he came in a direct line from Llywelyn ap Gwrgan, the old lord of Kidwelly. "
        "He had fought in Picardy and Normandy in 1369 and in Ireland in 1394 and 1395, and he had been steward of the lordship of Kidwelly. The poet Iolo Goch, Owain’s own bard, praised the men of Kidwelly as “princes of battle”, almost certainly meaning Henry and his family.[[cite:stenc-glyndwr-a]]",
        "Whether or not the letter reached him, its message did. Henry and his son Maredudd became leaders of Owain’s campaign in the south. "
        "In July 1403 Henry was at Owain’s side when Carmarthen was taken. On 28 September he seized a ship in the port of Carmarthen, and that autumn he three times attacked Kidwelly with his son and grandson, the third time with help from France and Brittany, on 3 October.[[cite:stenc-glyndwr-a]] "
        "He lived to see peace. In 1413 the young Henry V pardoned him and gave him back his lands, and he died in November 1416, still honoured by the poets; Lewys Glyn Cothi named him in a poem generations later.[[cite:stenc-glyndwr-a]]",
        "At Carmarthen that same summer Owain sent for another man of the south: Hopcyn ap Tomas of Ynysdawy, near Swansea. Hopcyn was one of the chief patrons of the bards of South Wales and a collector of Welsh manuscripts, and the Red Book of Hergest holds five awdlau sung to him. "
        "He was known as the “Maister of Brut”, the master of the old history and prophecy of the Britons. Owain called him so that he might explain what light the old prophecies shed on what was to come.[[cite:stenc-glyndwr-b]]",
        "It is a picture of the man: a prince who ruled by letters and seals, who led soldiers like Henry Dwnn, and who also asked the learned men of Wales to read him the long story of his people.",
    ],
    cy=[
        "## At Henry Dwnn, a Meistr y Brut, 1403",
        "Nid at frenhinoedd yn unig yr ysgrifennai Owain. Âi rhai o’i lythyrau at uchelwyr Cymru, yn eu galw at ei faner, ac mae un ohonynt yn dangos sut y siaradai â’i bobl ei hun. "
        "Fe’i hysgrifennwyd yn Lladin “at ein hannwyl a’n holl-annwyl Henri Don”, ac ynddo mae tywysog Cymru yn gorchymyn, yn mynnu ac yn erfyn ar Henry Dwnn i ddod ato “gyda’r llu mwyaf posibl”.[[cite:stenc-glyndwr-a]]",
        "Milwr profiadol oedd Henry Dwnn. Trigai yng Nghroesasgwrn ym mhlwyf Llangyndeyrn yn sir Gaerfyrddin, a deuai mewn llinach union o Lywelyn ap Gwrgan, hen arglwydd Cydweli. "
        "Roedd wedi ymladd yn Picardi a Normandi yn 1369 ac yn Iwerddon yn 1394 a 1395, a bu’n stiward arglwyddiaeth Cydweli. Canmolodd y bardd Iolo Goch, bardd Owain ei hun, wŷr Cydweli fel “tywysogion cad”, gan olygu Henry a’i deulu bron yn sicr.[[cite:stenc-glyndwr-a]]",
        "P’un a gyrhaeddodd y llythyr ef ai peidio, fe gyrhaeddodd ei neges. Daeth Henry a’i fab Maredudd yn arweinwyr ymgyrch Owain yn y De. "
        "Ym mis Gorffennaf 1403 roedd Henry wrth ochr Owain pan gipiwyd Caerfyrddin. Ar 28 Medi cipiodd long ym mhorthladd Caerfyrddin, a’r hydref hwnnw ymosododd deirgwaith ar Gydweli gyda’i fab a’i ŵyr, y drydedd waith gyda chymorth o Ffrainc a Llydaw, ar 3 Hydref.[[cite:stenc-glyndwr-a]] "
        "Bu fyw i weld heddwch. Yn 1413 rhoddodd y Harri V ifanc bardwn iddo a rhoi ei diroedd yn ôl, a bu farw yn Nhachwedd 1416, yn uchel ei barch gan y beirdd o hyd; enwodd Lewys Glyn Cothi ef mewn cerdd genedlaethau’n ddiweddarach.[[cite:stenc-glyndwr-a]]",
        "Yng Nghaerfyrddin yr un haf anfonodd Owain am ŵr arall o’r De: Hopcyn ap Tomas o Ynysdawy, ger Abertawe. Roedd Hopcyn yn un o brif noddwyr beirdd y De ac yn gasglwr llawysgrifau Cymraeg, ac mae Llyfr Coch Hergest yn cadw pum awdl a ganwyd iddo. "
        "Fe’i gelwid yn “Maister of Brut”, meistr hen hanes a phroffwydoliaeth y Brythoniaid. Galwodd Owain ef er mwyn iddo egluro pa oleuni a daflai’r hen broffwydoliaethau ar yr hyn oedd i ddod.[[cite:stenc-glyndwr-b]]",
        "Dyma ddarlun o’r dyn: tywysog a lywodraethai trwy lythyrau a seliau, a arweiniai filwyr fel Henry Dwnn, ac a ofynnai hefyd i wŷr dysgedig Cymru ddarllen iddo hanes hir ei bobl.",
    ],
)

# ---------------------------------------------------------------- bran
_c("stenc-bran-a", ("Evans, White Book Mabinogion", "Evans, White Book Mabinogion"),
   "The White Book Mabinogion: Welsh stories & romances reproduced from the Peniarth manuscripts (Pwllheli, 1907)",
   ("J. Gwenogvryn Evans (ed.), on archive.org", "J. Gwenogvryn Evans (gol.), ar archive.org"),
   ("The text of Llyfr Gwyn Rhydderch, Peniarth MS 4, with notes: leaves now lost or misplaced, some holding the Historical Triads, now in Peniarth MS 12; "
    "Richard Langford copied lost leaves in February 1573 ‘in a good light where the sun shone’, straining his eyes ‘because the writing was both so dark and old’",
    "Testun Llyfr Gwyn Rhydderch, Peniarth MS 4, gyda nodiadau: dail a gollwyd neu a symudwyd, rhai yn cynnwys y Trioedd Hanes, bellach yn Peniarth MS 12; "
    "copïodd Richard Langford ddail coll yn Chwefror 1573 ‘mewn golau da lle tywynnai’r haul’, gan straenio’i lygaid ‘am fod yr ysgrifen mor dywyll a hen’"),
   "https://archive.org/details/whitebookofmabin00evan")
_c("stenc-bran-b", ("DWB, Hopcyn ap Tomas", "Y Bywgraffiadur, Hopcyn ap Tomas"),
   "HOPCYN ap TOMAS (c. 1330 - after 1403), gentleman",
   ("Griffith John Williams, Dictionary of Welsh Biography (1959)", "Griffith John Williams, Y Bywgraffiadur Cymreig (1959)"),
   ("Of Ynysdawy, Llangyfelach; a chief patron of the bards and a collector of Welsh manuscripts; the Red Book of Hergest has five awdlau to him; Owain Glyndŵr consulted him in 1403",
    "O Ynysdawy, Llangyfelach; un o brif noddwyr y beirdd a chasglwr llawysgrifau Cymraeg; mae pum awdl iddo yn Llyfr Coch Hergest; ymgynghorodd Owain Glyndŵr ag ef yn 1403"),
   "https://biography.wales/article/s-HOPC-APT-1330")

ADD["bran"] = dict(
    en=[
        "## The Two Books That Kept Brân’s Story",
        "Everything we know of Brân, the bridge and the wondrous head comes down to us through two great books written in Wales in the 1300s and around 1400. Without them the Second Branch, the tale of Branwen daughter of Llŷr, would be lost.",
        "The older is Llyfr Gwyn Rhydderch, the White Book of Rhydderch, now kept in the National Library of Wales at Aberystwyth as Peniarth Manuscript 4. "
        "It is a book that has suffered with the years. Many of its leaves are missing. Some of them were not lost at all but strayed into another volume, and they now form part of Peniarth Manuscript 12: they hold the Historical Triads, the old triads of the Island of Britain, along with poetry.[[cite:stenc-bran-a]]",
        "Other leaves of the White Book were still there in February 1573, when a Welsh copyist named Richard Langford sat down to save them. He wrote that he copied them “in a good light where the sun shone”, and that even so he had to strain his eyes, “because the writing was both so dark and old”. "
        "His own copy was lost in its turn, but John Jones of Gellilyfdy copied Langford’s pages again, and that copy survives. It is a chain of Welsh scholars, each handing the old stories on to the next.[[cite:stenc-bran-a]]",
        "The second book is Llyfr Coch Hergest, the Red Book of Hergest, written around the year 1400, which holds the Four Branches too. It is bound up with the life of a great man of Glamorgan, Hopcyn ap Tomas of Ynysdawy near Swansea. "
        "Hopcyn was one of the chief patrons of the bards of the south and a collector of Welsh manuscripts, and the Red Book contains five awdlau that poets sang in his praise. "
        "He was so famous for his knowledge of the old history of the Britons that in 1403 Owain Glyndŵr himself sent for him.[[cite:stenc-bran-b]]",
        "In 1907 the scholar J. Gwenogvryn Evans printed the whole text of the White Book, letter by letter, so that anyone could read Branwen as the scribes of the 1300s wrote it.[[cite:stenc-bran-a]] "
        "When I read of Brân lying down across the river so that his host could cross over him, I think of these men too: the scribes, the patrons and the copyists, who made themselves a bridge across six hundred years so that his story could reach us.",
    ],
    cy=[
        "## Y Ddau Lyfr a Gadwodd Hanes Brân",
        "Daw popeth a wyddom am Frân, y bont a’r pen rhyfeddol, atom trwy ddau lyfr mawr a ysgrifennwyd yng Nghymru yn y 1300au a thua 1400. Hebddynt byddai’r Ail Gainc, chwedl Branwen ferch Llŷr, ar goll.",
        "Yr hynaf yw Llyfr Gwyn Rhydderch, a gedwir bellach yn Llyfrgell Genedlaethol Cymru yn Aberystwyth fel Llawysgrif Peniarth 4. "
        "Mae’n llyfr a ddioddefodd gyda’r blynyddoedd. Mae llawer o’i ddail ar goll. Nid aeth rhai ohonynt ar goll o gwbl ond crwydro i gyfrol arall, ac maent bellach yn rhan o Lawysgrif Peniarth 12: ynddynt mae’r Trioedd Hanes, hen drioedd Ynys Prydain, ynghyd â barddoniaeth.[[cite:stenc-bran-a]]",
        "Roedd dail eraill o’r Llyfr Gwyn yno o hyd yn Chwefror 1573, pan eisteddodd copïwr o Gymro o’r enw Richard Langford i’w hachub. Ysgrifennodd iddo eu copïo “mewn golau da lle tywynnai’r haul”, ac iddo er hynny orfod straenio’i lygaid, “am fod yr ysgrifen mor dywyll a hen”. "
        "Collwyd ei gopi yntau yn ei dro, ond copïodd John Jones o Gellilyfdy dudalennau Langford eto, ac mae’r copi hwnnw ar gael. Mae’n gadwyn o ysgolheigion Cymreig, pob un yn trosglwyddo’r hen chwedlau i’r nesaf.[[cite:stenc-bran-a]]",
        "Yr ail lyfr yw Llyfr Coch Hergest, a ysgrifennwyd tua’r flwyddyn 1400, sy’n cadw’r Pedair Cainc hefyd. Mae ynghlwm wrth fywyd un o wŷr mawr Morgannwg, Hopcyn ap Tomas o Ynysdawy ger Abertawe. "
        "Roedd Hopcyn yn un o brif noddwyr beirdd y De ac yn gasglwr llawysgrifau Cymraeg, ac mae’r Llyfr Coch yn cynnwys pum awdl a ganodd beirdd i’w glod. "
        "Roedd mor enwog am ei wybodaeth o hen hanes y Brythoniaid nes i Owain Glyndŵr ei hun anfon amdano yn 1403.[[cite:stenc-bran-b]]",
        "Yn 1907 argraffodd yr ysgolhaig J. Gwenogvryn Evans destun cyfan y Llyfr Gwyn, lythyren wrth lythyren, fel y gallai unrhyw un ddarllen Branwen fel yr ysgrifennodd copïwyr y 1300au hi.[[cite:stenc-bran-a]] "
        "Pan ddarllenaf am Frân yn gorwedd ar draws yr afon er mwyn i’w lu groesi drosto, rwy’n meddwl am y dynion hyn hefyd: y copïwyr, y noddwyr a’r ysgrifwyr, a wnaeth eu hunain yn bont ar draws chwe chan mlynedd er mwyn i’w hanes ein cyrraedd ni.",
    ],
)

# ---------------------------------------------------------------- copper-kingdom
_c("stenc-copper-kingdom-a", ("Parys Underground Group", "Grŵp Parys Underground"),
   "Ore preparation and the Copper ladies",
   ("Parys Underground Group, Mynydd Parys", "Grŵp Parys Underground, Mynydd Parys"),
   ("The Copper Ladies broke and sorted the ore at the surface; Faraday described them in 1819 and Griffith Owen in Mynydd Parys (1897); no women or children worked underground; "
    "dozens if not hundreds of women, until about 1870–72, seated in long timber sheds with an iron ‘knockstone’ of about a hundredweight, an iron-banded gauntlet on the left hand; twelve pence for a twelve-hour day; a ‘Jim Crow’ hat over a spotted scarf",
    "Torrai a didolai’r Copar Ledis y mwyn ar yr wyneb; disgrifiodd Faraday hwy yn 1819 a Griffith Owen yn Mynydd Parys (1897); nid oedd merched na phlant yn gweithio dan y ddaear; "
    "dwsinau os nad cannoedd o ferched, hyd tua 1870–72, yn eistedd mewn siediau pren hir gyda ‘knockstone’ haearn tua chanpwys, maneg â bandiau haearn ar y llaw chwith; deuddeg ceiniog am ddiwrnod deuddeg awr; het ‘Jim Crow’ dros sgarff smotiog"),
   "https://parysmountain.co.uk/ore-preparation/")

ADD["copper-kingdom"] = dict(
    en=[
        "## The Copper Ladies of Parys Mountain",
        "The men of Parys Mountain dug the ore and fired the kilns, but it was the women who made it fit to sell. They were the copar ledis, the Copper Ladies of Amlwch, and they were famous in their own day.[[cite:stenc-copper-kingdom-a]]",
        "Parys Mountain was better than many mines of its time in one way: no woman or child was sent to work underground. The women worked at the surface, and their task was one the whole trade depended on. "
        "The lumps of rock brought up from the workings had to be broken, and the good copper ore picked out from the waste, before anything could go to the smelters. Between the Parys and Mona mines dozens, perhaps hundreds, of women did this work, and they did it until about 1870.[[cite:stenc-copper-kingdom-a]]",
        "They worked in long timber sheds close to where the ore came up, seated in rows. Beside each woman stood a block of iron weighing about a hundredweight, called the knockstone, which served as her anvil. "
        "On her left hand she wore a heavy gauntlet with iron bands around the fingers. She held a lump of ore in that hand and struck it with a hammer in her right, knocking away the waste and breaking the ore down to a size the furnaces could take. "
        "They worked all year round, a twelve-hour day, for twelve pence. They were easy to know: each wore a tall “Jim Crow” hat over a spotted scarf that covered her head, her neck and most of her face against the dust.[[cite:stenc-copper-kingdom-a]]",
        "The great scientist Michael Faraday came to the mountain in 1819 and watched them. He found eight or nine women sitting on the ground among heaps of ore, their mouths covered with cloth to keep out the dust of the ore, the fingers and thumb of the left hand cased in strong iron tubes, a large hammer in the right. "
        "Boys fetched them lumps of rock, and the good ore slowly grew into a heap before each woman as the waste was carted away. All were paid by the piece, for the quantity and quality of what they produced.[[cite:stenc-copper-kingdom-a]]",
        "In 1897 Griffith Owen described them again in his book Mynydd Parys, so that Amlwch would not forget them.[[cite:stenc-copper-kingdom-a]] "
        "The copper that sheathed the ships of Trafalgar passed first through the hands of these women. They were as much the makers of the Copper Kingdom as any mine captain.",
    ],
    cy=[
        "## Copar Ledis Mynydd Parys",
        "Dynion Mynydd Parys a gloddiai’r mwyn ac a daniai’r odynau, ond y merched a’i gwnâi’n barod i’w werthu. Hwy oedd y copar ledis, Merched Copr Amlwch, ac roeddent yn enwog yn eu dydd.[[cite:stenc-copper-kingdom-a]]",
        "Roedd Mynydd Parys yn well na llawer o fwyngloddiau ei oes mewn un ffordd: nid anfonwyd yr un ferch na phlentyn i weithio dan y ddaear. Gweithiai’r merched ar yr wyneb, ac roedd eu tasg yn un yr oedd yr holl fasnach yn dibynnu arni. "
        "Rhaid oedd torri’r talpiau o graig a godwyd o’r gweithfeydd, a dewis y mwyn copr da o’r gwastraff, cyn y gallai dim fynd i’r gweithfeydd toddi. Rhwng gweithfeydd Parys a Mona gwnâi dwsinau, cannoedd efallai, o ferched y gwaith hwn, a buont wrthi hyd tua 1870.[[cite:stenc-copper-kingdom-a]]",
        "Gweithient mewn siediau pren hir yn agos i’r man lle deuai’r mwyn i fyny, yn eistedd mewn rhesi. Wrth ochr pob merch safai bloc o haearn yn pwyso tua chanpwys, y knockstone, a wasanaethai fel ei heinion. "
        "Ar ei llaw chwith gwisgai faneg drom â bandiau haearn am y bysedd. Daliai dalp o fwyn yn y llaw honno a’i daro â morthwyl yn ei llaw dde, gan guro’r gwastraff i ffwrdd a thorri’r mwyn i faint y gallai’r ffwrneisi ei gymryd. "
        "Gweithient drwy’r flwyddyn, diwrnod deuddeg awr, am ddeuddeg ceiniog. Roeddent yn hawdd eu hadnabod: gwisgai pob un het “Jim Crow” uchel dros sgarff smotiog a guddiai ei phen, ei gwddf a’r rhan fwyaf o’i hwyneb rhag y llwch.[[cite:stenc-copper-kingdom-a]]",
        "Daeth y gwyddonydd mawr Michael Faraday i’r mynydd yn 1819 a’u gwylio. Gwelodd wyth neu naw o ferched yn eistedd ar y ddaear ymysg pentyrrau o fwyn, eu cegau dan gadach i gadw llwch y mwyn allan, bysedd a bawd y llaw chwith mewn tiwbiau haearn cryf, a morthwyl mawr yn y dde. "
        "Cludai bechgyn dalpiau o graig iddynt, a thyfai’r mwyn da yn araf yn bentwr o flaen pob merch wrth i’r gwastraff gael ei gario ymaith. Telid pawb wrth y darn, am faint ac ansawdd yr hyn a gynhyrchent.[[cite:stenc-copper-kingdom-a]]",
        "Yn 1897 disgrifiodd Griffith Owen hwy eto yn ei lyfr Mynydd Parys, fel na fyddai Amlwch yn eu hanghofio.[[cite:stenc-copper-kingdom-a]] "
        "Aeth y copr a orchuddiodd longau Trafalgar yn gyntaf trwy ddwylo’r merched hyn. Roeddent hwythau’n wneuthurwyr Teyrnas y Copr gymaint ag unrhyw gapten mwynglawdd.",
    ],
)

# ---------------------------------------------------------------- patrick
_c("stenc-patrick-a", ("Armagh Robinson Library", "Llyfrgell Robinson Armagh"),
   "The Book of Armagh (exhibition)",
   ("Armagh Robinson Library & No. 5", "Llyfrgell Robinson Armagh a Rhif 5"),
   ("Written by the scribe Ferdomnach at Armagh about 807, most likely at the Abbey of St Peter and St Paul; kept by the MacMoyer family until 1707, then the Brownlows; "
    "bought by William Reeves in 1853 with £300 of his own money, then sold to Primate Beresford, who gave it to Trinity College Dublin; John Gwynn’s edition of 1913 in 400 copies",
    "Ysgrifennwyd gan y copïwr Ferdomnach yn Armagh tua 807, yn abaty Sant Pedr a Sant Paul yn ôl pob tebyg; cadwyd gan deulu MacMoyer hyd 1707, yna’r Brownlowiaid; "
    "prynwyd gan William Reeves yn 1853 â £300 o’i arian ei hun, yna’i werthu i’r Archesgob Beresford, a’i rhoddodd i Goleg y Drindod Dulyn; argraffiad John Gwynn yn 1913 mewn 400 copi"),
   "https://armaghrobinsonlibrary.co.uk/collections/exhibitions-past-present/the-book-of-armagh/")
_c("stenc-patrick-b", ("Confessio.ie, Book of Armagh", "Confessio.ie, Llyfr Armagh"),
   "The Book of Armagh: Dublin, Trinity College, MS 52",
   ("Saint Patrick’s Confessio HyperStack, Royal Irish Academy", "Saint Patrick’s Confessio HyperStack, Academi Frenhinol Iwerddon"),
   ("Holds the earliest known copy of the Confessio (folios 22r–24v), with some passages left out and the Letter to Coroticus not included; also the Lives by Muirchú and Tírechán; "
    "an added entry of AD 1004 in which Brian Bóruma confirms the rights of Armagh",
    "Yn cadw’r copi cynharaf hysbys o’r Confessio (ffolios 22r–24v), gyda rhai darnau wedi’u gadael allan a’r Llythyr at Coroticus heb ei gynnwys; hefyd Bucheddau Muirchú a Tírechán; "
    "cofnod ychwanegol o 1004 OC lle mae Brian Bóruma yn cadarnhau hawliau Armagh"),
   "https://confessio.ie/manuscripts/dublin")

ADD["patrick"] = dict(
    en=[
        "## How His Words Came Down to Us",
        "Patrick wrote his Confession in Latin in the 400s, but no page in his own hand survives. His words have come down to us because, generation after generation, scribes copied them. "
        "The oldest copy known is in a small, precious book made in Ireland: the Book of Armagh.[[cite:stenc-patrick-b]]",
        "It was written about the year 807 by a scribe named Ferdomnach at Armagh, the church that held itself to be Patrick’s own, most likely in the old Abbey of St Peter and St Paul that stood near the top of Abbey Street in the city.[[cite:stenc-patrick-a]] "
        "Its first part is all about Patrick. Beside the Confession, on leaves 22 to 24, it gives the two Lives of him written in Ireland in the 600s by Muirchú and by Tírechán. "
        "The Armagh scribe left some passages of the Confession out, and the Letter to Coroticus is not in the book at all; those come to us in other old copies.[[cite:stenc-patrick-b]]",
        "The book was treasured as a relic of the saint. In 1004 a later hand wrote into it a note in which Brian Bóruma, the great high king of Ireland, confirmed the rights of the church of Armagh.[[cite:stenc-patrick-b]] "
        "For centuries the MacMoyer family were its keepers. In 1707 it passed to the Brownlow family, who held it for six generations.[[cite:stenc-patrick-a]]",
        "In 1853 William Reeves, the keeper of the public library at Armagh, bought the book with £300 of his own money so that it would be safe. He could not afford to keep it, and sold it on to Lord John George Beresford, Archbishop of Armagh, who gave it to Trinity College Dublin, where it is kept to this day. "
        "Reeves spent years preparing an edition. After his death Professor John Gwynn of Trinity College took up the work, gave more than twenty years to it, and in 1913 printed the whole book, line by line and letter by letter, in 400 copies.[[cite:stenc-patrick-a]]",
        "So the voice of a Briton, a young man taken from his father’s farm and carried over the sea, reaches us through the care of an Irish scribe twelve hundred years ago, and of the librarians and scholars who saved his book. "
        "When we read Patrick’s words today, “I, Patrick, a sinner”, we read them because many hands, in Ireland and in Britain, would not let them be lost.",
    ],
    cy=[
        "## Sut y Daeth Ei Eiriau Atom",
        "Ysgrifennodd Padrig ei Gyffes yn Lladin yn y 400au, ond nid oes yr un dudalen yn ei law ei hun wedi goroesi. Daeth ei eiriau atom am i gopïwyr, genhedlaeth ar ôl cenhedlaeth, eu copïo. "
        "Mae’r copi hynaf a wyddys amdano mewn llyfr bach gwerthfawr a wnaed yn Iwerddon: Llyfr Armagh.[[cite:stenc-patrick-b]]",
        "Fe’i hysgrifennwyd tua’r flwyddyn 807 gan gopïwr o’r enw Ferdomnach yn Armagh, yr eglwys a gyfrifai ei hun yn eglwys Padrig ei hun, yn hen abaty Sant Pedr a Sant Paul ger pen uchaf Abbey Street yn y ddinas yn ôl pob tebyg.[[cite:stenc-patrick-a]] "
        "Mae ei ran gyntaf i gyd am Badrig. Wrth ochr y Gyffes, ar ddail 22 i 24, mae’n rhoi’r ddwy Fuchedd ohono a ysgrifennwyd yn Iwerddon yn y 600au gan Muirchú a chan Tírechán. "
        "Gadawodd copïwr Armagh rai darnau o’r Gyffes allan, ac nid yw’r Llythyr at Coroticus yn y llyfr o gwbl; daw’r rheini atom mewn hen gopïau eraill.[[cite:stenc-patrick-b]]",
        "Trysorid y llyfr fel crair y sant. Yn 1004 ysgrifennodd llaw ddiweddarach nodyn ynddo lle cadarnhaodd Brian Bóruma, uchel frenin mawr Iwerddon, hawliau eglwys Armagh.[[cite:stenc-patrick-b]] "
        "Am ganrifoedd teulu MacMoyer oedd ei geidwaid. Yn 1707 aeth i deulu Brownlow, a’i daliodd am chwe chenhedlaeth.[[cite:stenc-patrick-a]]",
        "Yn 1853 prynodd William Reeves, ceidwad y llyfrgell gyhoeddus yn Armagh, y llyfr â £300 o’i arian ei hun er mwyn iddo fod yn ddiogel. Ni allai fforddio’i gadw, a’i werthu i’r Arglwydd John George Beresford, Archesgob Armagh, a’i rhoddodd i Goleg y Drindod Dulyn, lle y’i cedwir hyd heddiw. "
        "Treuliodd Reeves flynyddoedd yn paratoi argraffiad. Wedi ei farw cymerodd yr Athro John Gwynn o Goleg y Drindod y gwaith, rhoi dros ugain mlynedd iddo, ac yn 1913 argraffu’r llyfr cyfan, linell wrth linell a llythyren wrth lythyren, mewn 400 copi.[[cite:stenc-patrick-a]]",
        "Felly mae llais Brython, gŵr ifanc a gipiwyd o fferm ei dad a’i gario dros y môr, yn ein cyrraedd trwy ofal copïwr o Wyddel ddeuddeg can mlynedd yn ôl, a’r llyfrgellwyr a’r ysgolheigion a achubodd ei lyfr. "
        "Pan ddarllenwn eiriau Padrig heddiw, “Myfi, Padrig, pechadur”, fe’u darllenwn am na fynnai llawer o ddwylo, yn Iwerddon ac ym Mhrydain, eu colli.",
    ],
)
