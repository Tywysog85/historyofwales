"""Five-minute top-ups, batch b3a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f3a-hansard-1966", ("Hansard", "Hansard"),
   "Road Safety Bill, second reading, HC Deb 10 February 1966, vol. 724, cc. 655–756",
   ("Hansard, the official report of the House of Commons", "Hansard, adroddiad swyddogol Tŷ’r Cyffredin"),
   ("The Minister of Transport, Barbara Castle, moved the second reading: in 1964 7,820 people were killed on the roads "
    "of Great Britain; studies showed that at 80 milligrammes of alcohol in 100 millilitres of blood the risk of an "
    "accident was about twice as great, and at 160 milligrammes twenty times as great, and that at about 80 mg "
    "‘virtually all drivers are seriously affected’; the Bill made it an offence to drive with more than 80 mg.",
    "Cynigiodd y Gweinidog Trafnidiaeth, Barbara Castle, yr ail ddarlleniad: yn 1964 lladdwyd 7,820 o bobl ar ffyrdd "
    "Prydain Fawr; dangosai astudiaethau fod perygl damwain tua dwywaith yn fwy ar 80 miligram o alcohol mewn 100 "
    "mililitr o waed, ac ugain gwaith yn fwy ar 160 miligram, a bod bron pob gyrrwr wedi’i effeithio’n ddifrifol ar tua "
    "80 mg; gwnâi’r Mesur hi’n drosedd gyrru â mwy na 80 mg."),
   "https://api.parliament.uk/historic-hansard/commons/1966/feb/10/road-safety-bill")

_c("f3a-skene-heledd", ("Skene 1868", "Skene 1868"),
   "The Four Ancient Books of Wales, vol. I, pp. 448–457: Poems connected with Powys (from the Red Book of Hergest)",
   ("W. F. Skene (ed.), Edinburgh, 1868; translation by D. Silvan Evans", "W. F. Skene (gol.), Caeredin, 1868; cyfieithiad D. Silvan Evans"),
   ("The verses of Heledd in English: the Hall of Cynddylan dark tonight; the eagle of Eli, loud his cry, that has "
    "swallowed the heart-blood of Cynddylan; the eagle of Pengwern with the grey horn-beak; the churches of Bassa, "
    "the graveyard of Cynddylan; the White Town in the bosom of the wood, between Tren and Trodwyd, where the broken "
    "shield was more common than the evening ox; ‘By the mishap of my tongue were they slain’; ‘My brothers and my "
    "country I mourn’; ‘Before my covering was made of the hide of the hardy goat’; the rivers Tren, Trydonwy, "
    "Twrch, Marchnwy, Geirw and Alwen.",
    "Penillion Heledd yn Saesneg: Stafell Gynddylan yn dywyll heno; eryr Eli, uchel ei lef, a lyncodd waed calon "
    "Cynddylan; eryr Pengwern pengarn llwyd; eglwysau Basa, mynwent Cynddylan; y Dref Wen ym mron y coed, rhwng Tren a "
    "Throdwydd, lle’r oedd y darian doredig yn amlach na’r ych gyda’r hwyr; mai drwy anffawd ei thafod y lladdwyd hwy; "
    "ei bod yn galaru am ei brodyr a’i gwlad; ‘cyn bod fy ngorchudd o groen gafr galed’; afonydd Tren, Trydonwy, "
    "Twrch, Marchnwy, Geirw ac Alwen."),
   "https://archive.org/details/fourancientbooks01skenuoft")

_c("f3a-leg-rx2007", ("legislation.gov.uk", "legislation.gov.uk"),
   "The National Health Service (Free Prescriptions and Charges for Drugs and Appliances) (Wales) Regulations 2007 (2007 No. 121 (W. 11))",
   ("The National Archives, legislation.gov.uk", "Yr Archifau Gwladol, legislation.gov.uk"),
   ("The Welsh statutory instrument, made in English and in Welsh, under which prescriptions in Wales became free.",
    "Yr offeryn statudol Cymreig, a wnaed yn Saesneg ac yn Gymraeg, a wnaeth bresgripsiynau yng Nghymru yn rhad ac am ddim."),
   "https://www.legislation.gov.uk/wsi/2007/121/contents/made")

_c("f3a-cpe-charge", ("Community Pharmacy England", "Community Pharmacy England"),
   "NHS prescription charges remain at £9.90 (29 April 2026)",
   ("Community Pharmacy England", "Community Pharmacy England"),
   ("Pharmacy teams are reminded that the NHS prescription charge in England remains at £9.90 per prescription item for "
    "2026/27, as the Government confirmed in November 2025.",
    "Atgoffir timau fferyllfa fod tâl presgripsiwn y GIG yn Lloegr yn aros yn £9.90 am bob eitem ar gyfer 2026/27, fel y "
    "cadarnhaodd y Llywodraeth ym mis Tachwedd 2025."),
   "https://cpe.org.uk/our-news/nhs-prescription-charges-to-remain-at-9-90/")

_c("f3a-gw-rx2324", ("Welsh Government", "Llywodraeth Cymru"),
   "Primary care prescriptions: April 2023 to March 2024",
   ("Welsh Government statistical release", "Datganiad ystadegol Llywodraeth Cymru"),
   ("84.6 million items were prescribed through general practices in Wales in 2023-24, the highest on record, 25.7 per "
    "registered patient; almost 60% treated conditions of the cardiovascular, central nervous or endocrine systems; "
    "atorvastatin was the most prescribed item, over 3.6 million times; items prescribed by pharmacists in community "
    "pharmacies rose by 93.4% to 80,000, with 224,000 items by dental practitioners and 20,000 by optometrists; 7.8% more items were prescribed through general practices than ten years earlier, and 1.0 more per patient; the net ingredient cost per item dispensed ranged from £8.15 in Wales, the "
    "lowest of the four UK countries, to £11.20 in Scotland.",
    "Rhagnodwyd 84.6 miliwn o eitemau drwy feddygfeydd yng Nghymru yn 2023-24, y nifer uchaf erioed, 25.7 i bob claf "
    "cofrestredig; roedd bron 60% at gyflyrau’r galon a’r cylchrediad, y system nerfol ganolog neu’r system endocrin; "
    "atorvastatin oedd yr eitem fwyaf cyffredin, dros 3.6 miliwn o weithiau; cododd yr eitemau a ragnodwyd gan "
    "fferyllwyr mewn fferyllfeydd cymunedol 93.4% i 80,000, gyda 224,000 o eitemau gan ddeintyddion ac 20,000 gan optometryddion; rhagnodwyd 7.8% yn fwy o eitemau drwy feddygfeydd na deng mlynedd ynghynt, ac 1.0 yn fwy i bob claf; roedd cost net cynhwysion pob eitem yn amrywio o £8.15 yng "
    "Nghymru, yr isaf o bedair gwlad y DU, i £11.20 yn yr Alban."),
   "https://www.gov.wales/primary-care-prescriptions-april-2023-march-2024-html")

_c("f3a-brut-1240s", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, or The Chronicle of the Princes, the years 1240–1246, pp. 328–333",
   ("Ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "Gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860"),
   ("1240: Dafydd went with the barons of Wales to Gloucester to do homage to the king his uncle and receive his land; "
    "1241: the king came with an army, fortified the castle of Carreg near Diserth in Tegeingl, took hostages from "
    "Dafydd and cited him to London with his brother Gruffudd; 1244: after Gruffudd fell from the Tower, Dafydd "
    "summoned all his good men, drove his foes from all their borders except those in castles, and sent messengers "
    "with letters summoning all the princes of Wales, and all joined him except Gruffudd ap Madog, Gruffudd ap "
    "Gwenwynwyn and Morgan ap Hywel; Maredudd ap Robert, ‘the chief counsellor of Wales’, died at Strata Florida; "
    "1245: Henry assembled the power of England and Ireland, came to Dyganwy, fortified the castle and returned to "
    "England, leaving an immense number of his army dead and unburied, some slain and others drowned; 1246, ‘a rainy "
    "year’: Dafydd died at Aber in March and was buried with his father at Aberconwy, and his nephews Owain and "
    "Llywelyn divided the land between them.",
    "1240: aeth Dafydd gyda barwniaid Cymru i Gaerloyw i wneud gwrogaeth i’r brenin ei ewythr ac i dderbyn ei dir; "
    "1241: daeth y brenin â byddin, cadarnhau castell y Garreg ger Diserth yn Nhegeingl, cymryd gwystlon gan Ddafydd a’i "
    "wysio i Lundain gyda’i frawd Gruffudd; 1244: wedi i Ruffudd syrthio o’r Tŵr, galwodd Dafydd ei holl wyrda ato, "
    "gyrru ei elynion o’u holl derfynau ond y rhai mewn cestyll, ac anfon cenhadon a llythyrau i wysio holl dywysogion "
    "Cymru, ac unodd pawb ag ef ond Gruffudd ap Madog, Gruffudd ap Gwenwynwyn a Morgan ap Hywel; bu farw Maredudd ap "
    "Robert, ‘pen cynghorwr Cymru’, yn Ystrad Fflur; 1245: casglodd Harri nerth Lloegr ac Iwerddon, dod i Ddegannwy, "
    "cadarnhau’r castell a dychwelyd i Loegr gan adael aneirif o’i lu yn gelanedd heb eu claddu, rhai wedi’u lladd ac "
    "eraill wedi boddi; 1246, ‘blwyddyn lawog’: bu farw Dafydd yn Aber ym mis Mawrth a’i gladdu gyda’i dad yn "
    "Aberconwy, a rhannodd ei neiaint Owain a Llywelyn y tir rhyngddynt."),
   "https://archive.org/stream/brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt")

_c("f3a-evans-pen16", ("Evans 1899", "Evans 1899"),
   "Report on Manuscripts in the Welsh Language, vol. I, part II: Peniarth, pp. 337–339 (MS 16 = Hengwrt 54)",
   ("J. Gwenogvryn Evans, Historical Manuscripts Commission, 1899", "J. Gwenogvryn Evans, Comisiwn y Llawysgrifau Hanesyddol, 1899"),
   ("A composite vellum manuscript sewn in old vellum covers, in five parts: (i) a treatise on the Paternoster and the "
    "Creed, perhaps 13th century; (ii) fragments of the 15th century, among them a description of Britain, ‘best of "
    "islands, once called the White Island’, a list of perilous days of the year, a Prophecy of the Eagle and lines "
    "on the Passion, much stained with gall; (iii) the Prophecy of Merlin with a commentary and the Story of Maxen, "
    "middle of the 13th century; (iv) Triads and Bonhed y Seint, early 13th century, a fragment of the Geoffrey of "
    "Monmouth manuscript at Dingestow Court; (v) Triads in the hand of Simwnt Vychan. The triads on folio 50 begin "
    "with Arthur as chief of kings at Penrhyn Rhionydd in the North, with Cyndeyrn Garthwys chief of bishops and "
    "Gwrthmwl Wledig chief of elders, and Bytwini chief bishop and Caradog Freichfras chief elder in Cornwall, and "
    "end with the three prominent cows, among them Brech, the cow of Maelgwn Gwynedd; Bonhed y Seint begins with "
    "Dewi son of Sant son of Ceredig son of Cunedda Wledig and ends with the sons of Arwystl Gloff and their sister "
    "Marchell; Simwnt Vychan’s triads name the twenty-four knights of Arthur’s court.",
    "Llawysgrif femrwn gyfansawdd wedi’i gwnïo mewn hen gloriau memrwn, mewn pum rhan: (i) traethawd ar Weddi’r "
    "Arglwydd a’r Credo, efallai o’r 13eg ganrif; (ii) darnau o’r 15fed ganrif, yn eu plith ddisgrifiad o Brydain, "
    "‘gorau o’r ynysoedd, a elwid gynt y Wen Ynys’, rhestr o ddyddiau peryglus y flwyddyn, Proffwydoliaeth yr Eryr a "
    "llinellau am y Dioddefaint, wedi’u staenio’n ddrwg gan fustl; (iii) Proffwydoliaeth Myrddin gydag esboniad a "
    "Stori Macsen, canol y 13eg ganrif; (iv) Trioedd a Bonedd y Saint, dechrau’r 13eg ganrif, darn o lawysgrif "
    "Sieffre o Fynwy yn Llys Llanddingad; (v) Trioedd yn llaw Simwnt Fychan. Mae’r trioedd ar ffolio 50 yn dechrau ag "
    "Arthur yn ben teyrnedd ym Mhenrhyn Rhionydd yn y Gogledd, gyda Chyndeyrn Garthwys yn ben esgobion a Gwrthmwl "
    "Wledig yn ben henuriaid, a Bytwini yn ben esgob a Charadog Freichfras yn ben henuriaid yng Nghernyw, ac yn gorffen "
    "â’r tair prif fuwch, yn eu plith Brech, buwch Maelgwn Gwynedd; mae Bonedd y Saint yn dechrau â Dewi fab Sant fab "
    "Ceredig fab Cunedda Wledig ac yn gorffen â meibion Arwystl Gloff a’u chwaer Marchell; mae trioedd Simwnt Fychan "
    "yn enwi pedwar marchog ar hugain llys Arthur."),
   "https://archive.org/stream/repmanuscwelsh01greauoft/repmanuscwelsh01greauoft_djvu.txt")

_c("f3a-rnli-rhyl", ("RNLI", "RNLI"),
   "Rhyl Lifeboat Station: station history",
   ("Royal National Lifeboat Institution", "Sefydliad Brenhinol y Badau Achub"),
   ("A lifeboat was first placed at Rhyl in 1852; the RNLI took over the station in 1854; a tubular lifeboat, built "
    "by William Lees of Manchester, came in 1856, and tubular lifeboats served at Rhyl until 1939; at the RNLI’s 200th "
    "anniversary in 2024 the station counted more than 2,650 launches and 469 lives saved.",
    "Gosodwyd bad achub yn y Rhyl gyntaf yn 1852; cymerodd yr RNLI yr orsaf drosodd yn 1854; daeth bad achub tiwbaidd, "
    "a adeiladwyd gan William Lees o Fanceinion, yn 1856, a bu badau tiwbaidd yn gwasanaethu yn y Rhyl hyd 1939; adeg "
    "pen-blwydd yr RNLI yn 200 oed yn 2024 cyfrifai’r orsaf fwy na 2,650 o lansiadau a 469 o fywydau wedi’u hachub."),
   "https://rnli.org/find-my-nearest/lifeboat-stations/rhyl-lifeboat-station/station-history-rhyl")

_c("f3a-iwa-jenkins", ("IWA", "IWA"),
   "Book Review: John Jenkins: The Reluctant Revolutionary? (6 March 2020)",
   ("Joe Atkinson, the welsh agenda, Institute of Welsh Affairs", "Joe Atkinson, the welsh agenda, Sefydliad Materion Cymreig"),
   ("Wyn Thomas’s authorised biography (Y Lolfa, 2019), some 400 pages, rests on more than a decade of interviews "
    "with Jenkins, his family, friends and associates and those who do not regard him warmly; Thomas’s 2013 book "
    "Hands Off Wales told of the nationalist movement of the 1960s; Jenkins had shunned publicity for half a century since his arrest, and through Thomas he lays out his own account in minute detail; Jenkins was MAC’s director of operations; he "
    "speaks of a ‘hearts and minds’ campaign to win over the Welsh public and insists the group never set out to kill "
    "or injure anyone; he says he was moved by the failure to protect Wales by political means; the reviewer calls "
    "the attacks on the pipes carrying Welsh water to English cities symbolic.",
    "Mae cofiant awdurdodedig Wyn Thomas (Y Lolfa, 2019), tua 400 tudalen, yn seiliedig ar fwy na degawd o gyfweliadau "
    "â Jenkins, ei deulu, ei ffrindiau a’i gydweithwyr a rhai nad ydynt yn edrych arno’n gynnes; adroddodd llyfr Thomas "
    "yn 2013, Hands Off Wales, hanes y mudiad cenedlaethol yn y 1960au; roedd Jenkins wedi osgoi cyhoeddusrwydd am hanner canrif er ei arestio, a thrwy Thomas mae’n gosod ei hanes ei hun allan yn fanwl; Jenkins oedd cyfarwyddwr gweithrediadau MAC; "
    "mae’n sôn am ymgyrch ‘calonnau a meddyliau’ i ennill cyhoedd Cymru ac yn mynnu na fwriadodd y mudiad erioed ladd "
    "na niweidio neb; dywed iddo gael ei gymell gan fethiant y ffordd wleidyddol i amddiffyn Cymru; geilw’r adolygydd "
    "yr ymosodiadau ar y pibellau a gludai ddŵr Cymru i ddinasoedd Lloegr yn rhai symbolaidd."),
   "https://www.iwa.wales/agenda/2020/03/book-review-john-jenkins-the-reluctant-revolutionary/")

_c("f3a-dp-jenkins", ("Daily Post", "Daily Post"),
   "Prince Charles’ Investiture bomb campaign plotter remembered (18 December 2020)",
   ("Owen Evans, North Wales Daily Post", "Owen Evans, Daily Post"),
   ("John Barnard Jenkins died at Wrexham Maelor Hospital on the Thursday night, aged 87; on the evening before the "
    "investiture Alwyn Jones and George Taylor were killed when the bomb they had meant to place outside government "
    "offices in Abergele exploded; in his biography Jenkins says he was a sergeant in the Dental Corps and on duty in "
    "Caernarfon that day; his biographer Wyn Thomas said that the loss of life affected him deeply, and that Jenkins "
    "repeatedly placed the blame for MAC’s campaign at the door of the British state.",
    "Bu farw John Barnard Jenkins yn Ysbyty Maelor Wrecsam nos Iau, yn 87 oed; y noson cyn yr arwisgo lladdwyd Alwyn "
    "Jones a George Taylor pan ffrwydrodd y bom yr oeddent am ei osod y tu allan i swyddfeydd y llywodraeth yn Abergele; "
    "yn ei gofiant dywed Jenkins ei fod yn sarsiant yn y Corfflu Deintyddol ac ar ddyletswydd yng Nghaernarfon y diwrnod "
    "hwnnw; dywedodd ei gofiannydd Wyn Thomas fod colli bywydau wedi effeithio’n ddwfn arno, a bod Jenkins dro ar ôl tro "
    "wedi gosod y bai am ymgyrch MAC wrth ddrws y wladwriaeth Brydeinig."),
   "https://www.dailypost.co.uk/news/north-wales-news/prince-charles-investiture-bomb-campaign-19485643")


# ---------------------------------------------------------------- Tom Parry Jones
ADD["person:tom-parry-jones"] = dict(
    en=[
        "## The law that made the need",
        "The memorial garden and the plaques remember an invention, but the invention answered a need, and that need was set out in Parliament more than half a century earlier. On 10 February 1966 the Minister of Transport, Barbara Castle, rose in the House of Commons to move the Road Safety Bill. In 1964, she told the House, 7,820 people had been killed on the roads of Great Britain.[[cite:f3a-hansard-1966]]",
        "The studies she quoted showed that a driver with 80 milligrammes of alcohol in 100 millilitres of blood was about twice as likely to have an accident, and one with 160 milligrammes twenty times as likely. At about 80 milligrammes, she said, virtually all drivers are seriously affected, and the Bill made it an offence to drive above that limit.[[cite:f3a-hansard-1966]] It became the Road Safety Act of 1967, and the roadside breath test came with it.[[cite:pm-tpj-dwb]]",
        "A law is only as good as the test that enforces it. The first tubes, filled with crystals, were the answer of Tom and Bill Ducie in Splott; the Alcolmeter, small enough for a policeman’s pocket, gave a more reliable test at the kerbside.[[cite:g57-tel-tpj]]",
        "## A Swansea idea, a Cardiff machine",
        "The heart of the Alcolmeter was a fuel cell, and the fuel cell itself was a Welsh idea. William Robert Grove was born in Swansea on 11 July 1811, the son of John Grove and Anne Bevan, studied at Brasenose College, Oxford, and was called to the Bar in 1835, though his natural bent was towards science.[[cite:pi-grove-dwb]]",
        "In October 1842 Grove wrote to Michael Faraday describing a gas battery that made electricity from hydrogen and oxygen, and historians of science generally count it as the first true fuel cell.[[cite:grove-aps]] More than a hundred and thirty years later, a chemist from Anglesey working in Cardiff put the same principle to work: in Tom’s sensor the alcohol in a driver’s breath was turned into a small electric current, and the Alcolmeter of 1974 became the first breathalyser with an electrochemical sensor.[[cite:pm-tpj-dwb,g57-tel-tpj]]",
        "He never left the principle behind. When he went home to Anglesey, the firm he set up at Caernarfon in 1993, PPM Ltd, made gas monitors using the same fuel cell technology.[[cite:pm-tpj-dwb]]",
        "## A citizen of the world",
        "That flight round the world under the red dragon, and the money it raised for Mali and Bangladesh, came from a lifelong concern for people far beyond Wales. Tom was a founding member of the Rumney branch of the United Nations Association, and served the Welsh Centre for International Affairs as chairman, treasurer and president. He was also a trustee of the UK Freedom From Hunger Campaign.[[cite:pm-tpj-dwb]]",
        "## Opening doors for the young",
        "Closer to home, he gave his time to the young people of Wales. He sponsored work placements for sixth formers from Amlwch, the town of his own school, and for almost twenty years he was a trustee of the Engineering Education Scheme for Wales, which still remembers him in its Dr Tom Parry Jones Student of the Year Award.[[cite:pm-tpj-dwb]]",
        "Bangor, where he had studied chemistry, made him a Fellow in 2005. The fund he endowed there for young people in science and enterprise supports the Bangor Science Festivals and a lecture in his memory, and North Wales Police gives a Tom Parry Jones Annual Award for Innovation.[[cite:pm-tpj-dwb]]",
        "He died at Llandudno on 11 January 2013, and his funeral was held at Capel Mawr in Menai Bridge, on the island where his story began.[[cite:pm-tpj-dwb]] The farmer’s son from Carreglefn had answered a question asked in Parliament, with a Welsh idea and a Welsh firm, and the roads of the world were safer for it.",
    ],
    cy=[
        "## Y gyfraith a greodd yr angen",
        "Cofio dyfais y mae’r ardd goffa a’r placiau, ond atebodd y ddyfais angen, a gosodwyd yr angen hwnnw gerbron y Senedd fwy na hanner canrif ynghynt. Ar 10 Chwefror 1966 cododd y Gweinidog Trafnidiaeth, Barbara Castle, yn Nhŷ’r Cyffredin i gynnig Mesur Diogelwch y Ffyrdd. Yn 1964, meddai wrth y Tŷ, lladdwyd 7,820 o bobl ar ffyrdd Prydain Fawr.[[cite:f3a-hansard-1966]]",
        "Dangosai’r astudiaethau a ddyfynnodd fod gyrrwr ag 80 miligram o alcohol mewn 100 mililitr o waed tua dwywaith yn fwy tebygol o gael damwain, ac un â 160 miligram ugain gwaith yn fwy tebygol. Ar tua 80 miligram, meddai, mae bron pob gyrrwr wedi’i effeithio’n ddifrifol, a gwnâi’r Mesur hi’n drosedd gyrru dros y terfyn hwnnw.[[cite:f3a-hansard-1966]] Daeth yn Ddeddf Diogelwch y Ffyrdd 1967, a daeth y prawf anadl ar ochr y ffordd gyda hi.[[cite:pm-tpj-dwb]]",
        "Nid yw cyfraith yn well na’r prawf sy’n ei gorfodi. Y tiwbiau cyntaf, yn llawn crisialau, oedd ateb Tom a Bill Ducie yn y Sblot; rhoddodd yr Alcolmeter, digon bach i boced plismon, brawf mwy dibynadwy ar ochr y ffordd.[[cite:g57-tel-tpj]]",
        "## Syniad o Abertawe, peiriant o Gaerdydd",
        "Cell danwydd oedd calon yr Alcolmeter, a syniad Cymreig oedd y gell danwydd ei hun. Ganed William Robert Grove yn Abertawe ar 11 Gorffennaf 1811, mab John Grove ac Anne Bevan; astudiodd yng Ngholeg Brasenose, Rhydychen, a’i alw i’r Bar yn 1835, er mai at wyddoniaeth yr oedd ei duedd naturiol.[[cite:pi-grove-dwb]]",
        "Ym mis Hydref 1842 ysgrifennodd Grove at Michael Faraday i ddisgrifio batri nwy a wnâi drydan o hydrogen ac ocsigen, ac mae haneswyr gwyddoniaeth yn gyffredinol yn ei chyfrif yn gell danwydd wir gyntaf.[[cite:grove-aps]] Fwy na chant a deg ar hugain o flynyddoedd yn ddiweddarach rhoddodd cemegydd o Fôn a weithiai yng Nghaerdydd yr un egwyddor ar waith: yn synhwyrydd Tom troid yr alcohol yn anadl gyrrwr yn gerrynt trydan bach, a daeth Alcolmeter 1974 yn anadliedydd cyntaf â synhwyrydd electrocemegol.[[cite:pm-tpj-dwb,g57-tel-tpj]]",
        "Ni throdd ei gefn ar yr egwyddor. Wedi iddo ddychwelyd i Fôn, gwnâi’r cwmni a sefydlodd yng Nghaernarfon yn 1993, PPM Ltd, fonitorau nwy â’r un dechnoleg cell danwydd.[[cite:pm-tpj-dwb]]",
        "## Dinesydd y byd",
        "Deilliodd yr hedfan honno o amgylch y byd dan y ddraig goch, a’r arian a godwyd at Mali a Bangladesh, o ofal oes am bobl ymhell y tu hwnt i Gymru. Roedd Tom yn un o aelodau sefydlu cangen Rhymni o Gymdeithas y Cenhedloedd Unedig, a gwasanaethodd Ganolfan Materion Rhyngwladol Cymru yn gadeirydd, yn drysorydd ac yn llywydd. Bu hefyd yn ymddiriedolwr Ymgyrch Rhyddid rhag Newyn y DU.[[cite:pm-tpj-dwb]]",
        "## Agor drysau i’r ifanc",
        "Yn nes adref, rhoddodd ei amser i bobl ifanc Cymru. Noddodd leoliadau gwaith i ddisgyblion chweched dosbarth o Amlwch, tref ei ysgol ei hun, ac am bron ugain mlynedd bu’n ymddiriedolwr Cynllun Addysg Peirianneg Cymru, sy’n dal i’w gofio yng Ngwobr Myfyriwr y Flwyddyn Dr Tom Parry Jones.[[cite:pm-tpj-dwb]]",
        "Gwnaeth Bangor, lle bu’n astudio cemeg, ef yn Gymrawd yn 2005. Mae’r gronfa a waddolodd yno i bobl ifanc mewn gwyddoniaeth a menter yn cynnal Gwyliau Gwyddoniaeth Bangor a darlith er cof amdano, ac mae Heddlu Gogledd Cymru yn rhoi Gwobr Flynyddol Tom Parry Jones am Arloesi.[[cite:pm-tpj-dwb]]",
        "Bu farw yn Llandudno ar 11 Ionawr 2013, a chynhaliwyd ei angladd yng Nghapel Mawr, Porthaethwy, ar yr ynys lle dechreuodd ei hanes.[[cite:pm-tpj-dwb]] Roedd mab fferm Carreglefn wedi ateb cwestiwn a ofynnwyd yn y Senedd, â syniad Cymreig a chwmni Cymreig, a bu ffyrdd y byd yn fwy diogel o’r herwydd.",
    ],
)


# ---------------------------------------------------------------- The songs of Heledd
ADD["event:The songs of Heledd"] = dict(
    en=[
        "## The eagles of Eli and Pengwern",
        "Kate Roberts, Angharad Tomos and Tecwyn Ifan heard Heledd’s voice because the verses themselves are so strong, and the best way to know them is to follow Heledd from stanza to stanza. W. F. Skene printed them in English in 1868, from the Red Book of Hergest, among the poems connected with Powys.[[cite:f3a-skene-heledd]]",
        "After the hall comes the eagle. ‘The eagle of Eli, loud his cry,’ Heledd says; he has swallowed fresh drink, the heart-blood of fair Cynddylan. Stanza after stanza begins the same way: the eagle screams tonight, he is in the wood, a heavy grief to her, he crosses the wood at dawn to feast.[[cite:f3a-skene-heledd]]",
        "Then a second eagle, the eagle of Pengwern with the grey horn-beak, very loud his echoing voice, eager for the flesh of the one she loves. Truly, she says, Tren will be called the ruined town, and the town of flame.[[cite:f3a-skene-heledd]] The same opening repeated with a new last line is the poet’s method all through: each repetition turns the grief a little further, like a bell that keeps on ringing.",
        "## The churches of Bassa",
        "From the eagles Heledd turns to the dead, and to where they lie. ‘The churches of Bassa’ is the new refrain: there rests tonight the shelter in battle, the heart of the men of Argoed; the churches are close neighbours tonight to the heir of Cyndrwyn, the graveyard of fair Cynddylan.[[cite:f3a-skene-heledd]]",
        "The churches have lost their privilege, she says, since the destruction by the Lloegrians of Cynddylan and Elfan of Powys. They are lovely tonight, their clover has made them so, and they are red, overflowing her grief.[[cite:f3a-skene-heledd]] Christian churches stand at the heart of these verses: this is the Powys of a Christian people, mourning its lords beside its own graves.",
        "## The White Town",
        "The next stanzas give Tecwyn Ifan’s album its name. ‘The White Town in the bosom of the wood’, Y Dref Wen, stood between Tren and Trodwyd, and there, Heledd says, the broken shield coming from battle was more common than the evening ox, and the blood on the grass more common than the ploughed field.[[cite:f3a-skene-heledd]]",
        "The verses name the rivers of the old kingdom too, Tren and Trydonwy, Twrch and Marchnwy, Geirw and Alwen, so that the poem is a map of Powys as well as a lament.[[cite:f3a-skene-heledd]]",
        "## A princess in goatskin",
        "Last of all Heledd speaks of herself, and here the poems are at their most human. She mourns her sister Ffreuer, and wakes from nightfall to midnight and weeps at dawn. ‘By the mishap of my tongue were they slain,’ she says, taking the weight of it on herself, and then, plainly: ‘My brothers and my country I mourn.’[[cite:f3a-skene-heledd]]",
        "Once she wore fine garments of ruddy hue, with horses and yellow plumes; now her covering is the hide of the hardy goat.[[cite:f3a-skene-heledd]] The princess of the burning court has become a wanderer on the hills, and it is that fall, from the hall of Cynddylan to the bare mountain, that has kept her voice alive for more than a thousand years. The poems mourn a lost kingdom, but in mourning it so well they have kept Powys, its rivers, its churches and its people, in the memory of Wales.",
    ],
    cy=[
        "## Eryrod Eli a Phengwern",
        "Clywodd Kate Roberts, Angharad Tomos a Tecwyn Ifan lais Heledd am fod y penillion eu hunain mor gryf, a’r ffordd orau i’w hadnabod yw dilyn Heledd o bennill i bennill. Argraffodd W. F. Skene hwy yn Saesneg yn 1868, o Lyfr Coch Hergest, ymhlith y cerddi sy’n ymwneud â Phowys.[[cite:f3a-skene-heledd]]",
        "Ar ôl y stafell daw’r eryr. ‘Eryr Eli, uchel ei lef,’ medd Heledd; llyncodd ddiod ffres, gwaed calon Cynddylan deg. Mae pennill ar ôl pennill yn dechrau’r un fath: mae’r eryr yn sgrechian heno, mae yn y coed, yn alar trwm iddi, mae’n croesi’r coed gyda’r wawr i wledda.[[cite:f3a-skene-heledd]]",
        "Yna ail eryr, eryr Pengwern pengarn llwyd, uchel iawn ei lais atseiniol, yn awchus am gnawd yr un y mae’n ei garu. Yn wir, meddai, gelwir Tren yn dref ddiffaith, ac yn dref y fflam.[[cite:f3a-skene-heledd]] Yr un agoriad wedi’i ailadrodd gyda llinell olaf newydd yw dull y bardd drwyddo draw: mae pob ailadrodd yn troi’r galar ychydig ymhellach, fel cloch sy’n dal i ganu.",
        "## Eglwysau Basa",
        "O’r eryrod try Heledd at y meirw, ac at y fan lle maent yn gorwedd. ‘Eglwysau Basa’ yw’r byrdwn newydd: yno y gorffwys heno gysgod y frwydr, calon gwŷr Argoed; mae’r eglwysau’n gymdogion agos heno i etifedd Cyndrwyn, mynwent Cynddylan deg.[[cite:f3a-skene-heledd]]",
        "Collodd yr eglwysau eu braint, meddai, er pan ddinistriodd y Lloegrwys Gynddylan ac Elfan Powys. Maent yn hyfryd heno, eu meillion a’u gwnaeth felly, ac maent yn goch, yn gorlifo ei galar.[[cite:f3a-skene-heledd]] Saif eglwysi Cristnogol wrth galon y penillion hyn: Powys pobl Gristnogol yw hon, yn galaru am ei harglwyddi wrth ei beddau ei hun.",
        "## Y Dref Wen",
        "Mae’r penillion nesaf yn rhoi ei enw i albwm Tecwyn Ifan. Safai ‘Y Dref Wen ym mron y coed’ rhwng Tren a Throdwydd, ac yno, medd Heledd, roedd y darian doredig yn dod o’r frwydr yn amlach na’r ych gyda’r hwyr, a’r gwaed ar y glaswellt yn amlach na’r tir âr.[[cite:f3a-skene-heledd]]",
        "Mae’r penillion yn enwi afonydd yr hen deyrnas hefyd, Tren a Thrydonwy, Twrch a Marchnwy, Geirw ac Alwen, fel bod y gerdd yn fap o Bowys yn ogystal â galarnad.[[cite:f3a-skene-heledd]]",
        "## Tywysoges mewn croen gafr",
        "Yn olaf oll mae Heledd yn sôn amdani ei hun, ac yma y mae’r cerddi ar eu mwyaf dynol. Mae’n galaru am ei chwaer Ffreuer, ac yn effro o’r hwyr hyd hanner nos ac yn wylo gyda’r wawr. Drwy anffawd ei thafod y lladdwyd hwy, meddai, gan gymryd y pwysau arni ei hun, ac yna, yn blaen: am ei brodyr a’i gwlad y mae’n galaru.[[cite:f3a-skene-heledd]]",
        "Unwaith gwisgai ddillad coch cain, gyda meirch a phlu melyn; bellach croen gafr galed yw ei gorchudd.[[cite:f3a-skene-heledd]] Daeth tywysoges y llys a losgwyd yn grwydryn ar y bryniau, a’r cwymp hwnnw, o stafell Cynddylan i’r mynydd moel, a gadwodd ei llais yn fyw am fwy na mil o flynyddoedd. Galaru am deyrnas goll a wna’r cerddi, ond wrth alaru mor dda cadwasant Bowys, ei hafonydd, ei heglwysi a’i phobl, yng nghof Cymru.",
    ],
)


# ---------------------------------------------------------------- Free prescriptions
ADD["event:Free prescriptions"] = dict(
    en=[
        "## The law in two languages",
        "Gething’s promise that charges would not come back rests on a law that the Assembly made itself. The change of 1 April 2007 was made by the National Health Service (Free Prescriptions and Charges for Drugs and Appliances) (Wales) Regulations 2007, a Welsh statutory instrument, numbered 2007 No. 121 (W. 11).[[cite:f3a-leg-rx2007]]",
        "These regulations were made in English and in Welsh, and both versions are on legislation.gov.uk, the national record of legislation.[[cite:f3a-leg-rx2007]] Six years after the charge was frozen at £6, and three years after the first cut, the step-by-step plan had become the law of the land.[[cite:tx-rx-bbc07]]",
        "## Across the border",
        "The difference is plain to anyone who crosses Offa’s Dyke. In England the National Health Service still charges for most prescriptions, and for 2026/27 the charge stands at £9.90 for every item on the form.[[cite:f3a-cpe-charge]] A patient there with three long-term medicines can pay close to thirty pounds a time, unless the patient is exempt; in Wales the same three items cost nothing.",
        "Wales led and the others followed: the health services of Northern Ireland and Scotland later made prescriptions free as well, so that today England is the only one of the four home nations that still charges.[[cite:ta-rx-sochealth,f3a-cpe-charge]]",
        "## What Wales takes today",
        "Nearly twenty years on, the figures show how much of the nation’s health passes across the pharmacy counter. In 2023-24 doctors’ surgeries in Wales prescribed 84.6 million items, the highest number on record, or 25.7 for every patient registered with a doctor.[[cite:f3a-gw-rx2324]]",
        "Almost six in every ten of those items were for conditions of the heart and circulation, the nervous system or the glands, the very long-lasting illnesses that Jane Hutt had in mind in 2004. The medicine prescribed most often was atorvastatin, which lowers cholesterol, given more than 3.6 million times.[[cite:f3a-gw-rx2324,tx-rx-bbc04]]",
        "The work is spreading too. Prescriptions written by pharmacists in community pharmacies, free like all the rest, almost doubled in a single year, to 80,000 items.[[cite:f3a-gw-rx2324,tx-rx-gething]] Dentists wrote another 224,000 items and optometrists 20,000, and every one of them was free to the patient.[[cite:f3a-gw-rx2324]]",
        "The growth has been steady rather than sudden. Ten years earlier, family doctors in Wales prescribed 7.8 per cent fewer items, and the number for each patient has risen by just one item in a whole decade.[[cite:f3a-gw-rx2324]] Taking away the charge did not send people rushing to the surgery; it let them take the medicines they had always been given.",
        "## Free, and careful",
        "Free prescriptions did not mean careless spending. When the Welsh Government compared the four countries of the United Kingdom, the cost of the medicines in each prescription item dispensed was lowest of all in Wales, at £8.15, against £11.20 in Scotland.[[cite:f3a-gw-rx2324]]",
        "That is the long view that Gething called an investment: medicines taken in full keep people well and out of hospital.[[cite:tx-rx-gething]] More than half a century after Aneurin Bevan left the government over charges in the service he had founded, his own country made his health service free at the chemist’s counter as well as at the doctor’s door, and it was the first of the home nations to do so.[[cite:ta-rx-sochealth]]",
    ],
    cy=[
        "## Y gyfraith mewn dwy iaith",
        "Mae addewid Gething na ddeuai’r taliadau’n ôl yn sefyll ar gyfraith a wnaeth y Cynulliad ei hun. Gwnaed newid 1 Ebrill 2007 gan Reoliadau’r Gwasanaeth Iechyd Gwladol (Presgripsiynau am Ddim a Ffioedd am Gyffuriau a Chyfarpar) (Cymru) 2007, offeryn statudol Cymreig, rhif 2007 Rhif 121 (Cy. 11).[[cite:f3a-leg-rx2007]]",
        "Gwnaed y rheoliadau hyn yn Gymraeg ac yn Saesneg, ac mae’r ddwy fersiwn ar gael ar legislation.gov.uk, cofnod cenedlaethol y ddeddfwriaeth.[[cite:f3a-leg-rx2007]] Chwe blynedd wedi rhewi’r tâl ar £6, a thair blynedd wedi’r toriad cyntaf, roedd y cynllun cam wrth gam wedi dod yn gyfraith y wlad.[[cite:tx-rx-bbc07]]",
        "## Dros y ffin",
        "Mae’r gwahaniaeth yn amlwg i unrhyw un sy’n croesi Clawdd Offa. Yn Lloegr mae’r Gwasanaeth Iechyd Gwladol yn dal i godi tâl am y rhan fwyaf o bresgripsiynau, ac ar gyfer 2026/27 mae’r tâl yn £9.90 am bob eitem ar y ffurflen.[[cite:f3a-cpe-charge]] Gall claf yno â thair meddyginiaeth hirdymor dalu bron i ddeg punt ar hugain bob tro, oni bai ei fod wedi’i eithrio; yng Nghymru nid yw’r un tair eitem yn costio dim.",
        "Arweiniodd Cymru a dilynodd y lleill: yn ddiweddarach gwnaeth gwasanaethau iechyd Gogledd Iwerddon a’r Alban bresgripsiynau’n rhad ac am ddim hefyd, fel mai Lloegr heddiw yw’r unig un o’r pedair gwlad sy’n dal i godi tâl.[[cite:ta-rx-sochealth,f3a-cpe-charge]]",
        "## Yr hyn a gymer Cymru heddiw",
        "Bron ugain mlynedd yn ddiweddarach, mae’r ffigurau’n dangos faint o iechyd y genedl sy’n croesi cownter y fferyllfa. Yn 2023-24 rhagnododd meddygfeydd Cymru 84.6 miliwn o eitemau, y nifer uchaf erioed, neu 25.7 i bob claf sydd wedi’i gofrestru gyda meddyg.[[cite:f3a-gw-rx2324]]",
        "Roedd bron chwech o bob deg o’r eitemau hynny at gyflyrau’r galon a’r cylchrediad, y system nerfol neu’r chwarennau, yr union salwch hirhoedlog a oedd ym meddwl Jane Hutt yn 2004. Y feddyginiaeth a ragnodwyd amlaf oedd atorvastatin, sy’n gostwng colesterol, a roddwyd fwy na 3.6 miliwn o weithiau.[[cite:f3a-gw-rx2324,tx-rx-bbc04]]",
        "Mae’r gwaith yn ymledu hefyd. Bu bron i ddyblu mewn un flwyddyn ar y presgripsiynau a ysgrifennwyd gan fferyllwyr mewn fferyllfeydd cymunedol, yn rhad ac am ddim fel y lleill i gyd, i 80,000 o eitemau.[[cite:f3a-gw-rx2324,tx-rx-gething]] Ysgrifennodd deintyddion 224,000 o eitemau eraill ac optometryddion 20,000, a phob un ohonynt yn rhad ac am ddim i’r claf.[[cite:f3a-gw-rx2324]]",
        "Bu’r twf yn gyson yn hytrach na sydyn. Ddeng mlynedd ynghynt, rhagnodai meddygon teulu Cymru 7.8 y cant yn llai o eitemau, ac mae’r nifer i bob claf wedi codi o un eitem yn unig mewn degawd cyfan.[[cite:f3a-gw-rx2324]] Ni yrrodd dileu’r tâl bobl i ruthro i’r feddygfa; gadawodd iddynt gymryd y meddyginiaethau a roddwyd iddynt erioed.",
        "## Am ddim, ac yn ofalus",
        "Nid oedd presgripsiynau am ddim yn golygu gwario’n ddiofal. Pan gymharodd Llywodraeth Cymru bedair gwlad y Deyrnas Unedig, cost y meddyginiaethau ym mhob eitem a ddosbarthwyd oedd isaf oll yng Nghymru, sef £8.15, o’i chymharu ag £11.20 yn yr Alban.[[cite:f3a-gw-rx2324]]",
        "Dyna’r olwg hir a alwodd Gething yn fuddsoddiad: mae meddyginiaethau a gymerir yn llawn yn cadw pobl yn iach ac allan o’r ysbyty.[[cite:tx-rx-gething]] Fwy na hanner canrif wedi i Aneurin Bevan adael y llywodraeth oherwydd taliadau yn y gwasanaeth a sefydlodd, gwnaeth ei wlad ei hun ei wasanaeth iechyd yn rhad ac am ddim wrth gownter y fferyllydd yn ogystal ag wrth ddrws y meddyg, a hi oedd y gyntaf o’r pedair gwlad i wneud hynny.[[cite:ta-rx-sochealth]]",
    ],
)


# ---------------------------------------------------------------- John Jenkins sentenced
ADD["event:John Jenkins sentenced"] = dict(
    en=[
        "## Before the court at Mold",
        "His biographer’s judgement came half a century later; the court’s came in the spring of 1970. The trial at Mold began on 9 April 1970, and John Jenkins pleaded guilty to eight charges relating to explosives and conspiracy. He was sent to prison for ten years.[[cite:g44-bbc-abergele2010]]",
        "The terms were set to run together, and he served them until his release on 15 June 1976.[[cite:g36-slowj-jenkins]]",
        "## The campaign in his own words",
        "In the movement he had been MAC’s director of operations. Looking back, he spoke of a ‘hearts and minds’ campaign, meant to win over the Welsh public, and he insisted that the group never set out to kill or injure anyone.[[cite:f3a-iwa-jenkins]]",
        "He gave the same cause all his life: the failure of political means to protect Wales, and the deep effect on him, and on the whole nation, of Aberfan and of the flooding of the Clywedog and Tryweryn valleys.[[cite:f3a-iwa-jenkins]] The pipelines that carried Welsh water to English cities were the chief targets of the campaign.[[cite:f3a-iwa-jenkins]]",
        "## The eve of the investiture",
        "The campaign had cost two of its own members their lives. On the evening before the investiture of 1969, Alwyn Jones and George Taylor were killed at Abergele when the bomb they had meant to place outside government offices there went off.[[cite:f3a-dp-jenkins]] The inquest in October 1969 recorded accidental death, and Jenkins always said that the two men had not intended to bomb the royal train.[[cite:g44-bbc-abergele2010]]",
        "On the day of the ceremony itself, by his own account, Jenkins was a sergeant of the army’s Dental Corps on duty in Caernarfon.[[cite:f3a-dp-jenkins]] Forty years later, in 2010, Lord Roberts of Llandudno called for an inquiry into the deaths at Abergele, and about eighty people marched in the town on the anniversary.[[cite:g44-bbc-abergele2010]]",
        "## The biography",
        "His life was told in full by the historian Wyn Thomas, whose earlier book, Hands Off Wales, of 2013, had told the story of the movement of the 1960s. His authorised biography, John Jenkins: The Reluctant Revolutionary?, appeared from Y Lolfa in 2019, some four hundred pages resting on more than a decade of interviews with Jenkins himself, with his family, friends and associates, and with those who did not regard him warmly.[[cite:f3a-iwa-jenkins]] For half a century after his arrest Jenkins had shunned publicity, and the book was the first time he set out his own account in full.[[cite:f3a-iwa-jenkins]]",
        "Thomas said that the loss of life affected Jenkins deeply, and that Jenkins himself placed the blame for MAC’s campaign, again and again, at the door of the British state.[[cite:f3a-dp-jenkins]]",
        "John Jenkins died at Wrexham Maelor Hospital in December 2020, aged 87.[[cite:f3a-dp-jenkins]] The sentence passed at Mold in April 1970 closed the story of MAC in the courts, and his own words, from his letters in prison to his last interviews, are the record of why, as he saw it, he had walked that road.",
    ],
    cy=[
        "## Gerbron y llys yn yr Wyddgrug",
        "Daeth barn ei gofiannydd hanner canrif yn ddiweddarach; daeth barn y llys yng ngwanwyn 1970. Dechreuodd yr achos yn yr Wyddgrug ar 9 Ebrill 1970, a phlediodd John Jenkins yn euog i wyth cyhuddiad yn ymwneud â ffrwydron a chynllwynio. Fe’i hanfonwyd i garchar am ddeng mlynedd.[[cite:g44-bbc-abergele2010]]",
        "Gosodwyd y tymhorau i redeg gyda’i gilydd, a bu yn y carchar hyd ei ryddhau ar 15 Mehefin 1976.[[cite:g36-slowj-jenkins]]",
        "## Yr ymgyrch yn ei eiriau ei hun",
        "Yn y mudiad ef oedd cyfarwyddwr gweithrediadau MAC. Wrth edrych yn ôl, soniodd am ymgyrch ‘calonnau a meddyliau’, i ennill cyhoedd Cymru, a mynnodd na fwriadodd y mudiad erioed ladd na niweidio neb.[[cite:f3a-iwa-jenkins]]",
        "Rhoddodd yr un achos ar hyd ei oes: methiant y ffordd wleidyddol i amddiffyn Cymru, a’r effaith ddofn arno ef, ac ar y genedl gyfan, a gafodd Aberfan a boddi cymoedd Clywedog a Thryweryn.[[cite:f3a-iwa-jenkins]] Y pibellau a gludai ddŵr Cymru i ddinasoedd Lloegr oedd prif dargedau’r ymgyrch.[[cite:f3a-iwa-jenkins]]",
        "## Noswyl yr arwisgo",
        "Roedd yr ymgyrch wedi costio bywydau dau o’i haelodau ei hun. Y noson cyn arwisgo 1969, lladdwyd Alwyn Jones a George Taylor yn Abergele pan ffrwydrodd y bom yr oeddent am ei osod y tu allan i swyddfeydd y llywodraeth yno.[[cite:f3a-dp-jenkins]] Cofnododd y cwest ym mis Hydref 1969 farwolaeth ddamweiniol, a dywedodd Jenkins bob amser nad oedd y ddau ddyn wedi bwriadu bomio’r trên brenhinol.[[cite:g44-bbc-abergele2010]]",
        "Ar ddiwrnod y seremoni ei hun, yn ôl ei hanes ei hun, roedd Jenkins yn sarsiant yng Nghorfflu Deintyddol y fyddin ar ddyletswydd yng Nghaernarfon.[[cite:f3a-dp-jenkins]] Ddeugain mlynedd yn ddiweddarach, yn 2010, galwodd yr Arglwydd Roberts o Landudno am ymchwiliad i’r marwolaethau yn Abergele, a gorymdeithiodd tua phedwar ugain o bobl yn y dref ar y pen-blwydd.[[cite:g44-bbc-abergele2010]]",
        "## Y cofiant",
        "Adroddwyd ei fywyd yn llawn gan yr hanesydd Wyn Thomas, a oedd eisoes wedi adrodd hanes mudiad y 1960au yn ei lyfr Hands Off Wales yn 2013. Cyhoeddwyd ei gofiant awdurdodedig, John Jenkins: The Reluctant Revolutionary?, gan y Lolfa yn 2019, tua phedwar can tudalen yn seiliedig ar fwy na degawd o gyfweliadau â Jenkins ei hun, â’i deulu, ei ffrindiau a’i gydweithwyr, ac â rhai nad oeddent yn edrych arno’n gynnes.[[cite:f3a-iwa-jenkins]] Am hanner canrif wedi ei arestio roedd Jenkins wedi osgoi cyhoeddusrwydd, a’r llyfr oedd y tro cyntaf iddo osod ei hanes ei hun allan yn llawn.[[cite:f3a-iwa-jenkins]]",
        "Dywedodd Thomas fod colli bywydau wedi effeithio’n ddwfn ar Jenkins, a bod Jenkins ei hun, dro ar ôl tro, wedi gosod y bai am ymgyrch MAC wrth ddrws y wladwriaeth Brydeinig.[[cite:f3a-dp-jenkins]]",
        "Bu farw John Jenkins yn Ysbyty Maelor Wrecsam ym mis Rhagfyr 2020, yn 87 oed.[[cite:f3a-dp-jenkins]] Caeodd y ddedfryd a basiwyd yn yr Wyddgrug ym mis Ebrill 1970 hanes MAC yn y llysoedd, a’i eiriau ef ei hun, o’i lythyrau yn y carchar hyd ei gyfweliadau olaf, yw’r cofnod o pam, yn ei olwg ef, y cerddodd y ffordd honno.",
    ],
)


# ---------------------------------------------------------------- Dafydd, Prince of Wales
ADD["event:Dafydd, Prince of Wales"] = dict(
    en=[
        "## The oath at Strata Florida",
        "Llywelyn’s title in 1258 grew out of what his uncle Dafydd had built, and the chronicle of the princes lets us follow Dafydd’s reign year by year. It began before his father’s death. On the morrow of the feast of St Luke in 1238, all the princes of Wales swore fidelity to Dafydd at Strata Florida.[[cite:cr-brut-1239]]",
        "When Llywelyn the Great died in 1240, the Brut says, Dafydd his son by Joan reigned after him. That May he went to Gloucester with the barons of Wales, to do homage to the king his uncle and to receive his land lawfully, and there Henry III knighted him and gave him the diadem.[[cite:f3a-brut-1240s,me-dafydd-dwb]]",
        "## The king’s army of 1241",
        "The peace did not last. In 1241 Henry gathered an army to bring the princes of Wales under him. He fortified the castle of Carreg near Diserth in Tegeingl and took hostages from Dafydd, and he summoned him to London before the council, to bring with him his brother Gruffudd and the other prisoners he held.[[cite:f3a-brut-1240s]]",
        "The king also demanded that Dafydd yield Powys to Gruffudd ap Gwenwynwyn and Meirionnydd to the sons of Maredudd ap Cynan.[[cite:f3a-brut-1240s]] Gruffudd went to London, and it was from the Tower there that he fell to his death in 1244.[[cite:cr-brut-1241]]",
        "## The princes of Wales together",
        "What followed is the heart of Dafydd’s reign. The Brut says that he summoned all his good men to him and drove his foes from all their borders, except those who held out in castles. He sent messengers with letters to all the princes of Wales, and every one of them joined him except three: Gruffudd ap Madog, Gruffudd ap Gwenwynwyn and Morgan ap Hywel.[[cite:f3a-brut-1240s]]",
        "For the first time since his father’s great days, the princes of Wales stood under one leader. That same year died Maredudd ap Robert, whom the chronicle calls ‘the chief counsellor of Wales’, after taking the habit of a monk at Strata Florida.[[cite:f3a-brut-1240s]]",
        "## Deganwy, 1245",
        "Then Henry came again. In 1245 he gathered the power of England and Ireland, says the Brut, meaning to bring all Wales under him, and came to Deganwy. He fortified the castle and left knights in it, but he went back to England leaving an immense number of his army dead and unburied, some slain and others drowned.[[cite:f3a-brut-1240s]]",
        "The following year, which the chronicle remembers as ‘a rainy year’, Dafydd died at Aber in the month of March, and was buried with his father at Aberconwy. Because he left no child, his nephews Owain and Llywelyn, the sons of his brother Gruffudd, reigned after him and divided the land between them on the advice of good men.[[cite:f3a-brut-1240s]]",
        "His reign had lasted only six years, but in that time he had held the princes of Wales together and turned back the king’s army at Deganwy, and the nephew who would one day be recognised as Prince of Wales learned his craft in Dafydd’s Gwynedd.",
    ],
    cy=[
        "## Y llw yn Ystrad Fflur",
        "Tyfodd teitl Llywelyn yn 1258 o’r hyn a adeiladodd ei ewythr Dafydd, ac mae brut y tywysogion yn gadael i ni ddilyn teyrnasiad Dafydd flwyddyn wrth flwyddyn. Dechreuodd cyn marw ei dad. Drannoeth gŵyl Sant Luc yn 1238, tyngodd holl dywysogion Cymru ffyddlondeb i Ddafydd yn Ystrad Fflur.[[cite:cr-brut-1239]]",
        "Pan fu farw Llywelyn Fawr yn 1240, medd y Brut, teyrnasodd Dafydd, ei fab o Siwan, ar ei ôl. Y mis Mai hwnnw aeth i Gaerloyw gyda barwniaid Cymru, i wneud gwrogaeth i’r brenin ei ewythr ac i dderbyn ei dir yn gyfreithlon, ac yno urddodd Harri III ef yn farchog a rhoi’r taleithiog iddo.[[cite:f3a-brut-1240s,me-dafydd-dwb]]",
        "## Byddin y brenin yn 1241",
        "Ni pharhaodd yr heddwch. Yn 1241 casglodd Harri fyddin i ddwyn tywysogion Cymru dano. Cadarnhaodd gastell y Garreg ger Diserth yn Nhegeingl a chymryd gwystlon gan Ddafydd, a’i wysio i Lundain gerbron y cyngor, i ddod â’i frawd Gruffudd a’r carcharorion eraill gydag ef.[[cite:f3a-brut-1240s]]",
        "Mynnodd y brenin hefyd fod Dafydd yn ildio Powys i Ruffudd ap Gwenwynwyn a Meirionnydd i feibion Maredudd ap Cynan.[[cite:f3a-brut-1240s]] Aeth Gruffudd i Lundain, ac o’r Tŵr yno y syrthiodd i’w farwolaeth yn 1244.[[cite:cr-brut-1241]]",
        "## Tywysogion Cymru ynghyd",
        "Yr hyn a ddilynodd yw calon teyrnasiad Dafydd. Dywed y Brut iddo alw ei holl wyrda ato a gyrru ei elynion o’u holl derfynau, ond y rhai a ddaliai allan mewn cestyll. Anfonodd genhadon a llythyrau at holl dywysogion Cymru, ac unodd pob un ohonynt ag ef ond tri: Gruffudd ap Madog, Gruffudd ap Gwenwynwyn a Morgan ap Hywel.[[cite:f3a-brut-1240s]]",
        "Am y tro cyntaf er dyddiau mawr ei dad, safai tywysogion Cymru dan un arweinydd. Y flwyddyn honno bu farw Maredudd ap Robert, a eilw’r brut yn ‘ben cynghorwr Cymru’, wedi cymryd abid mynach yn Ystrad Fflur.[[cite:f3a-brut-1240s]]",
        "## Degannwy, 1245",
        "Yna daeth Harri eto. Yn 1245 casglodd nerth Lloegr ac Iwerddon, medd y Brut, gan fwriadu dwyn Cymru gyfan dano, a daeth i Ddegannwy. Cadarnhaodd y castell a gadael marchogion ynddo, ond aeth yn ôl i Loegr gan adael aneirif o’i lu yn gelanedd heb eu claddu, rhai wedi’u lladd ac eraill wedi boddi.[[cite:f3a-brut-1240s]]",
        "Y flwyddyn ganlynol, a gofia’r brut fel ‘blwyddyn lawog’, bu farw Dafydd yn Aber ym mis Mawrth, a’i gladdu gyda’i dad yn Aberconwy. Gan na adawodd blentyn, teyrnasodd ei neiaint Owain a Llywelyn, meibion ei frawd Gruffudd, ar ei ôl, a rhannu’r tir rhyngddynt ar gyngor gwyrda.[[cite:f3a-brut-1240s]]",
        "Chwe blynedd yn unig y parhaodd ei deyrnasiad, ond yn yr amser hwnnw daliodd dywysogion Cymru ynghyd a throi byddin y brenin yn ôl yn Negannwy, a dysgodd y nai a fyddai un dydd yn cael ei gydnabod yn Dywysog Cymru ei grefft yng Ngwynedd Dafydd.",
    ],
)


# ---------------------------------------------------------------- The fortress at Caerleon
ADD["event:The fortress at Caerleon"] = dict(
    en=[
        "## Julius and Aaron",
        "Tennyson came to Caerleon for Arthur, but the city of the legions had saints of its own long before Arthur’s court. Gildas, writing in the sixth century, tells how in the time of persecution God lit for the Britons ‘the brilliant lamps of holy martyrs’, among them Alban of Verulam and Aaron and Julius, citizens of the City of Legions.[[cite:ro-gildas-10]]",
        "With Alban they are the only Christian martyrs of Roman Britain known by name, and most historians place their death at Caerleon.[[cite:g37-takingstock]] When Gerald of Wales passed through, he recorded that Julius and Aaron were buried there.[[cite:g09-gerald-caerleon]] Two chapels were raised in their honour, one near the place still called St Julian’s, and the other at Penros.[[cite:g62-coxe-caerleon]] Their names live on in the Catholic church of St Julius, St Aaron and St David, built at Caerleon in 1884–5.[[cite:g37-takingstock]]",
        "## A harbour on the Usk",
        "The legion did not only march; it sailed. In 2011 archaeologists from Cardiff University found the well-preserved remains of a Roman port on the banks of the Usk at Caerleon, with a quay wall, landing stages and wharves where ships tied up and unloaded. It is only the second Roman port known in Britain, after London, and it could have linked the fortress directly with the rest of the Empire.[[cite:fin2-dp-caerleonport]]",
        "## Digging the round table",
        "The amphitheatre outside the walls was long known to the people of Caerleon as King Arthur’s Round Table. Between 1926 and 1927 Tessa Verney Wheeler directed its excavation, paid for by the Daily Mail, moving nearly 30,000 tons of soil, and the report came out in 1928.[[cite:ro-amph-museum]]",
        "The dig found a small shrine to Nemesis by its entrance, and drains that still work.[[cite:ro-amph-cadw]] Today Cadw cares for what the diggers uncovered: the barracks of Caerleon are the only Roman legionary barracks still on view in Europe, and the amphitheatre is the most complete in Britain.[[cite:g09-cadw-caerleon-baths]] Saints, sailors and soldiers all belong to the story of Isca, and the Welsh name Caerllion still keeps the memory of the legion that made it.",
    ],
    cy=[
        "## Iŵl ac Aaron",
        "Daeth Tennyson i Gaerllion er mwyn Arthur, ond roedd gan ddinas y llengoedd ei seintiau ei hun ymhell cyn llys Arthur. Mae Gildas, yn ysgrifennu yn y chweched ganrif, yn adrodd sut y goleuodd Duw i’r Brythoniaid yn amser yr erledigaeth ‘lampau disglair merthyron sanctaidd’, yn eu plith Alban o Verulam ac Aaron ac Iŵl, dinasyddion Dinas y Llengoedd.[[cite:ro-gildas-10]]",
        "Gydag Alban hwy yw’r unig ferthyron Cristnogol o Brydain Rufeinig sy’n hysbys wrth eu henwau, ac mae’r rhan fwyaf o haneswyr yn gosod eu marwolaeth yng Nghaerllion.[[cite:g37-takingstock]] Pan aeth Gerallt Gymro drwodd, cofnododd fod Iŵl ac Aaron wedi’u claddu yno.[[cite:g09-gerald-caerleon]] Codwyd dau gapel er anrhydedd iddynt, un ger y lle a elwir o hyd yn St Julian’s, a’r llall ym Mhenrhos.[[cite:g62-coxe-caerleon]] Mae eu henwau’n fyw yn eglwys Gatholig Sant Iŵl, Sant Aaron a Dewi Sant, a adeiladwyd yng Nghaerllion yn 1884–5.[[cite:g37-takingstock]]",
        "## Harbwr ar yr Wysg",
        "Nid gorymdeithio’n unig a wnâi’r lleng; hwyliai hefyd. Yn 2011 cafodd archaeolegwyr o Brifysgol Caerdydd olion porthladd Rhufeinig wedi’u cadw’n dda ar lannau’r Wysg yng Nghaerllion, gyda mur cei, llwyfannau glanio a glanfeydd lle câi llongau eu clymu a’u dadlwytho. Dim ond yr ail borthladd Rhufeinig a wyddys ym Mhrydain ydyw, ar ôl Llundain, a gallai fod wedi cysylltu’r gaer yn uniongyrchol â gweddill yr Ymerodraeth.[[cite:fin2-dp-caerleonport]]",
        "## Cloddio’r ford gron",
        "Am amser maith adwaenai pobl Caerllion yr amffitheatr y tu allan i’r muriau fel Bord Gron y Brenin Arthur. Rhwng 1926 a 1927 cyfarwyddodd Tessa Verney Wheeler y cloddio yno, ar draul y Daily Mail, gan symud bron 30,000 tunnell o bridd, a chyhoeddwyd yr adroddiad yn 1928.[[cite:ro-amph-museum]]",
        "Cafodd y cloddio gysegr bach i Nemesis wrth y fynedfa, a draeniau sy’n dal i weithio.[[cite:ro-amph-cadw]] Heddiw mae Cadw yn gofalu am yr hyn a ddatgelwyd: barics Caerllion yw’r unig farics llengol Rhufeinig sydd i’w gweld o hyd yn Ewrop, a’r amffitheatr yw’r gyflawnaf ym Mhrydain.[[cite:g09-cadw-caerleon-baths]] Mae seintiau, morwyr a milwyr i gyd yn perthyn i hanes Isca, ac mae’r enw Cymraeg Caerllion yn dal i gadw cof y lleng a’i gwnaeth.",
    ],
)


# ---------------------------------------------------------------- The Menai Bridge
ADD["event:The Menai Bridge"] = dict(
    en=[
        "## Its sister at Conwy",
        "The bridge that still serves the island was never meant to stand alone. When the government employed Telford to rebuild the road from London to Holyhead, he built on it ‘the two beautiful suspension bridges at Conway and the Menai’.[[cite:cw-clark-bridge]] Travellers bound for Ireland crossed the Conwy beneath the castle walls and then the Menai at Porthaethwy, on one road made by one engineer.",
        "## The end of the ferry",
        "The bridge also closed a long chapter in the life of the town. The ferry at Porthaethwy had been leased out in 1594, and the Williams family held it from 1630 until 1826, the year the bridge opened.[[cite:g23-menai-timeline]] The Cambria Inn, founded in 1688 as the ferry house, is the oldest building in the town and still remembers the days of the boats.[[cite:g23-menai-timeline]]",
        "## The railway follows",
        "Telford’s bridge changed coach travel between Holyhead and London, and within a generation the railway came after it.[[cite:g23-coflein-britannia]] The Admiralty asked the same of the railway as of the road, a clearance of a hundred feet above the water, so Robert Stephenson carried his line in wrought-iron tubes, a span far greater than any rigid span yet tried.[[cite:g41-clark-1849]]",
        "The Britannia Bridge was begun in 1846 and opened in 1850, a little way down the strait.[[cite:g23-coflein-britannia]] Four great lions in an Egyptian style, by the sculptor John Thomas, guard its approaches, each carved from eleven pieces of Penmon limestone, the same stone as Telford’s towers.[[cite:g32-cadw-lion-n,g13-drewry-menai]] After the fire of 1970 it was rebuilt, and since 1980 an upper deck has carried the A55.[[cite:g23-coflein-britannia]]",
        "Two bridges now cross the Menai side by side, but it was Telford’s, hung from its chains in 1826, that first joined Môn to the mainland, and it still carries the road to Holyhead two hundred years on.",
    ],
    cy=[
        "## Ei chwaer yng Nghonwy",
        "Ni fwriadwyd erioed i’r bont sy’n dal i wasanaethu’r ynys sefyll ar ei phen ei hun. Pan gyflogodd y llywodraeth Telford i ailadeiladu’r ffordd o Lundain i Gaergybi, adeiladodd arni ‘y ddwy bont grog hardd yng Nghonwy ac ar y Fenai’.[[cite:cw-clark-bridge]] Croesai teithwyr am Iwerddon afon Conwy dan furiau’r castell ac yna’r Fenai ym Mhorthaethwy, ar un ffordd a wnaed gan un peiriannydd.",
        "## Diwedd y fferi",
        "Caeodd y bont hefyd bennod hir ym mywyd y dref. Roedd fferi Porthaethwy wedi’i gosod ar les yn 1594, a daliodd teulu Williams hi o 1630 hyd 1826, y flwyddyn yr agorodd y bont.[[cite:g23-menai-timeline]] Tafarn y Cambria, a sefydlwyd yn 1688 yn dŷ fferi, yw adeilad hynaf y dref ac mae’n dal i gofio dyddiau’r cychod.[[cite:g23-menai-timeline]]",
        "## Daw’r rheilffordd ar ei hôl",
        "Newidiodd pont Telford deithio mewn coets rhwng Caergybi a Llundain, ac o fewn cenhedlaeth daeth y rheilffordd ar ei hôl.[[cite:g23-coflein-britannia]] Gofynnodd y Morlys yr un peth gan y rheilffordd ag a ofynnodd gan y ffordd, uchder o gan troedfedd uwchben y dŵr, felly cariodd Robert Stephenson ei lein mewn tiwbiau haearn gyr, rhychwant llawer mwy nag unrhyw rychwant anhyblyg a roddwyd ar brawf eto.[[cite:g41-clark-1849]]",
        "Dechreuwyd Pont Britannia yn 1846 a’i hagor yn 1850, ychydig i lawr y Fenai.[[cite:g23-coflein-britannia]] Mae pedwar llew mawr mewn dull Eifftaidd, gan y cerflunydd John Thomas, yn gwarchod ei mynedfeydd, pob un wedi’i gerfio o un darn ar ddeg o galchfaen Penmon, yr un garreg â thyrau Telford.[[cite:g32-cadw-lion-n,g13-drewry-menai]] Wedi tân 1970 fe’i hailadeiladwyd, ac er 1980 mae dec uchaf wedi cario’r A55.[[cite:g23-coflein-britannia]]",
        "Mae dwy bont bellach yn croesi’r Fenai ochr yn ochr, ond pont Telford, a grogwyd o’i chadwyni yn 1826, a gysylltodd Fôn â’r tir mawr gyntaf, ac mae’n dal i gario’r ffordd i Gaergybi ddau gan mlynedd yn ddiweddarach.",
    ],
)


# ---------------------------------------------------------------- Peniarth 16
ADD["book:peniarth-16"] = dict(
    en=[
        "## Leaf by leaf",
        "Robert Vaughan kept it at Hengwrt as manuscript 54, and when J. Gwenogvryn Evans came to describe the Peniarth manuscripts for the Historical Manuscripts Commission in 1899, he took it apart for his readers leaf by leaf. He found a composite vellum book, made up of several fragments and sewn in old vellum covers.[[cite:f3a-evans-pen16]]",
        "Its five parts are of different ages. First comes a treatise on the Lord’s Prayer and the Creed, perhaps of the thirteenth century. Then come fragments of the fifteenth century, then the Prophecy of Myrddin and the Dream of Macsen from the middle of the thirteenth, then the triads and Bonedd y Saint from the second half of that century (Evans himself put them early in it), and last a further set of triads in the hand of Simwnt Fychan.[[cite:f3a-evans-pen16]]",
        "Some of its pages had suffered badly. Evans found leaves so stained with gall, from old attempts to bring up the faded ink, that whole pages were nearly impossible to read.[[cite:f3a-evans-pen16]] That is why the photographs taken in raking light in 2014 mattered so much: they gave back letters that a century of readers could not see.",
        "## Britain, best of islands",
        "The fifteenth-century fragments hold some of the oldest Welsh learning about the island itself. One begins with a description of Britain, ‘best of islands, which was once called the White Island, in the western ocean’. Another is a list of the perilous days of the year, and another the Prophecy of the Eagle, which speaks of the red dragon and the white.[[cite:f3a-evans-pen16]]",
        "The Prophecy of Myrddin in the third part has its own commentary, which begins with Vortigern at the lake and the two dragons that rose from it.[[cite:f3a-evans-pen16]] Read together, these leaves show how the poets and scribes of medieval Wales kept the whole story of the island of Britain, from its first name to the prophecies of its future, in one small book.",
        "## Arthur, chief of kings",
        "The oldest triads in the book begin with Arthur. On folio 50, in a hand of the second half of the thirteenth century, Arthur is named chief of kings at Penrhyn Rhionydd in the North, with Cyndeyrn Garthwys as chief of bishops and Gwrthmwl Wledig as chief of elders; in Cornwall the chief bishop is Bytwini and the chief elder Caradog Freichfras.[[cite:f3a-evans-pen16]]",
        "This is the triad of the three tribal thrones of the Island of Britain, and it shows how naturally the old learning of Wales placed King Arthur at the head of the island, beside its bishops and its wise men. Its last triad, by contrast, is a homely one, the three prominent cows of the island, among them Brech, the cow of Maelgwn Gwynedd.[[cite:f3a-evans-pen16]]",
        "This part of the manuscript has a famous cousin. Evans recognised that it is a fragment of the same book as the copy of Geoffrey of Monmouth’s history kept at Dingestow Court, so that the triads were once bound beside the history of the kings of Britain.[[cite:f3a-evans-pen16]]",
        "## The descent of the saints",
        "Straight after the triads comes Bonedd y Saint. It opens with the patron of Wales: Dewi, son of Sant, son of Ceredig, son of Cunedda Wledig. It ends with the sons of Arwystl Gloff, saints of Môn, Tegeingl, the Vale of Clwyd and Cyfeiliog, and their sister Marchell.[[cite:f3a-evans-pen16]]",
        "Because this is the oldest copy of the descent of the saints, later scholars went back to it again and again. When Baring-Gould and Fisher wrote The Lives of the British Saints, they printed the text from Peniarth 16 in full, and it shows, for example, that Stephen and Tysilio were cousins, the sons of two sons of Cyngen.[[cite:sp-ystyffan-bonedd]]",
        "The last leaves, in Simwnt Fychan’s hand, return to Arthur, with the names of the twenty-four best knights of his court.[[cite:f3a-evans-pen16]] So the little book that begins with the Lord’s Prayer ends at Arthur’s court, and between the two lie the saints, the kings and the prophecies of the Island of Britain, the memory of the bards that Rachel Bromwich spent her life making known.",
    ],
    cy=[
        "## Dalen wrth ddalen",
        "Cadwodd Robert Vaughan hi yn yr Hengwrt yn llawysgrif 54, a phan ddaeth J. Gwenogvryn Evans i ddisgrifio llawysgrifau Peniarth i Gomisiwn y Llawysgrifau Hanesyddol yn 1899, datododd hi i’w ddarllenwyr ddalen wrth ddalen. Cafodd lyfr memrwn cyfansawdd, wedi’i wneud o sawl darn ac wedi’i wnïo mewn hen gloriau memrwn.[[cite:f3a-evans-pen16]]",
        "Mae ei bum rhan o oedrannau gwahanol. Yn gyntaf daw traethawd ar Weddi’r Arglwydd a’r Credo, efallai o’r drydedd ganrif ar ddeg. Yna daw darnau o’r bymthegfed ganrif, yna Proffwydoliaeth Myrddin a Breuddwyd Macsen o ganol y drydedd ganrif ar ddeg, yna’r trioedd a Bonedd y Saint o ail hanner y ganrif honno (rhoes Evans ei hun hwy yn ei dechrau), ac yn olaf gyfres arall o drioedd yn llaw Simwnt Fychan.[[cite:f3a-evans-pen16]]",
        "Roedd rhai o’i dudalennau wedi dioddef yn arw. Cafodd Evans ddail mor staenedig gan fustl, o hen ymdrechion i godi’r inc pŵl, fel bod tudalennau cyfan bron yn amhosibl eu darllen.[[cite:f3a-evans-pen16]] Dyna pam yr oedd y lluniau a dynnwyd mewn golau isel o’r ochr yn 2014 mor bwysig: rhoesant yn ôl lythrennau na allai canrif o ddarllenwyr eu gweld.",
        "## Prydain, gorau o’r ynysoedd",
        "Mae darnau’r bymthegfed ganrif yn cadw peth o’r ddysg Gymraeg hynaf am yr ynys ei hun. Mae un yn dechrau â disgrifiad o Brydain, ‘gorau o’r ynysoedd, yr hon a elwid gynt y Wen Ynys, yn y môr gorllewinol’. Rhestr o ddyddiau peryglus y flwyddyn yw un arall, ac un arall eto yw Proffwydoliaeth yr Eryr, sy’n sôn am y ddraig goch a’r ddraig wen.[[cite:f3a-evans-pen16]]",
        "Mae gan Broffwydoliaeth Myrddin yn y drydedd ran ei hesboniad ei hun, sy’n dechrau â Gwrtheyrn wrth y llyn a’r ddwy ddraig a gododd ohono.[[cite:f3a-evans-pen16]] O’u darllen gyda’i gilydd, mae’r dail hyn yn dangos sut y cadwodd beirdd a chopïwyr Cymru’r oesoedd canol holl hanes ynys Prydain, o’i henw cyntaf hyd y daroganau am ei dyfodol, mewn un llyfr bach.",
        "## Arthur, pen teyrnedd",
        "Mae’r trioedd hynaf yn y llyfr yn dechrau ag Arthur. Ar ffolio 50, mewn llaw o ail hanner y drydedd ganrif ar ddeg, enwir Arthur yn ben teyrnedd ym Mhenrhyn Rhionydd yn y Gogledd, gyda Chyndeyrn Garthwys yn ben esgobion a Gwrthmwl Wledig yn ben henuriaid; yng Nghernyw Bytwini yw’r pen esgob a Charadog Freichfras y pen henuriad.[[cite:f3a-evans-pen16]]",
        "Dyma driawd tair lleithig llwythau Ynys Prydain, ac mae’n dangos mor naturiol y gosododd hen ddysg Cymru y Brenin Arthur ar ben yr ynys, wrth ochr ei hesgobion a’i doethion. Mae ei driawd olaf, mewn cyferbyniad, yn un cartrefol, tair prif fuwch yr ynys, yn eu plith Brech, buwch Maelgwn Gwynedd.[[cite:f3a-evans-pen16]]",
        "Mae gan y rhan hon o’r llawysgrif gefnder enwog. Sylwodd Evans ei bod yn ddarn o’r un llyfr â’r copi o hanes Sieffre o Fynwy a gedwid yn Llys Llanddingad, fel bod y trioedd unwaith wedi’u rhwymo wrth ochr hanes brenhinoedd Prydain.[[cite:f3a-evans-pen16]]",
        "## Bonedd y Saint",
        "Yn syth ar ôl y trioedd daw Bonedd y Saint. Mae’n agor â nawddsant Cymru: Dewi fab Sant fab Ceredig fab Cunedda Wledig. Mae’n gorffen â meibion Arwystl Gloff, seintiau Môn, Tegeingl, Dyffryn Clwyd a Chyfeiliog, a’u chwaer Marchell.[[cite:f3a-evans-pen16]]",
        "Gan mai hwn yw’r copi hynaf o fonedd y saint, aeth ysgolheigion diweddarach yn ôl ato dro ar ôl tro. Pan ysgrifennodd Baring-Gould a Fisher The Lives of the British Saints, argraffwyd y testun o Peniarth 16 yn llawn, ac mae’n dangos, er enghraifft, fod Ystyffan a Thysilio yn gefndryd, meibion dau fab i Gyngen.[[cite:sp-ystyffan-bonedd]]",
        "Mae’r dail olaf, yn llaw Simwnt Fychan, yn dychwelyd at Arthur, gydag enwau pedwar marchog ar hugain gorau ei lys.[[cite:f3a-evans-pen16]] Felly mae’r llyfr bach sy’n dechrau â Gweddi’r Arglwydd yn gorffen yn llys Arthur, a rhwng y ddau mae seintiau, brenhinoedd a daroganau Ynys Prydain, cof y beirdd y treuliodd Rachel Bromwich ei hoes yn ei wneud yn hysbys.",
    ],
)


# ---------------------------------------------------------------- Rhyl
ADD["town:town-rhyl"] = dict(
    en=[
        "## The first Welsh-medium secondary school",
        "Merêd’s year at Clwyd College belongs to the same story as the town’s proudest first. When Ysgol Glan Clwyd opened in 1956, it was the first secondary school with a formal remit to teach through Welsh, and it began with just 94 pupils in a former primary school in Rhyl, under its first headmaster, Haydn Thomas.[[cite:g15-historypoints-glanclwyd]] Its second head was Desmond Healy.[[cite:mx-glanclwyd-heads]]",
        "The school moved to the old grammar school at St Asaph in 1969.[[cite:g15-historypoints-glanclwyd]] Seventy years on, its former pupils include writers, singers, broadcasters and sportsmen and women, among them Manon Rhys, Caryl Parry Jones, Arfon Haines Davies and Becky Brewerton.[[cite:g15-bbc-glanclwyd70]] When Estyn inspected it in May 2022 it had 926 pupils.[[cite:g35-mls-glanclwyd]] The idea that a whole secondary education could be given in Welsh, now taken for granted across Wales, was first made real by the sea at Rhyl.",
        "## A son of Rhyl",
        "Rhyl gave the world one of its great healers too. Robert Jones was born in Rhyl on 28 June 1857, the son of Robert Jones, a journalist, and Mary Hughes of Rhuddlan.[[cite:pi-rjs-dwb]] He trained in Liverpool under his uncle, the bonesetter Hugh Owen Thomas, and qualified in 1878.[[cite:g49-rjah-factsheet]]",
        "For the twenty thousand men who built the Manchester Ship Canal over seven years, he organised the world’s first large-scale casualty service, with field hospitals along the works.[[cite:g49-rcs-jones]] Within months of the discovery of X-rays he used one to find a bullet in a boy’s wrist, one of the first times an X-ray was used to treat a patient.[[cite:g49-pmc-jones]]",
        "In 1904 he turned Agnes Hunt’s convalescent home at Baschurch into a country orthopaedic hospital, the first of its kind and the model for others. In the First World War he was made Director of Military Orthopaedics with the rank of major-general, and the Thomas splint that he brought to the casualty clearing stations of France cut deaths from compound fractures from eighty in a hundred to twenty, saving thousands of limbs.[[cite:pi-rjs-dwb,g49-rcs-jones]] The hospital at Oswestry still carries his name, beside that of Agnes Hunt.[[cite:g49-rjah-factsheet]]",
        "## The pier and the funfair",
        "Meanwhile the resort lived through good years and bad. James Brunlees’s pier, with the Gaiety Theatre at its landward end, suffered fire in 1901 and storms in 1909 and was closed in 1913. The council bought it in the 1920s and partly rebuilt it, and it opened again from 1930 until 1966, before it was taken down from 1973.[[cite:g24-coflein-rhylpier]]",
        "By the 1890s the fairground by the Marine Lake was drawing thousands of visitors a year. After the Second World War the funfair moved to the seafront, where it opened for the last time in 2007.[[cite:fin1-bbc-rhylfunfair]] Of the old amusement park by the lake, only the miniature railway of 1911 still runs.[[cite:g24-coflein-marinelake]]",
        "## The lifeboat",
        "The same sands that brought the bathers could be dangerous to ships, and Rhyl has kept a lifeboat since 1852. The Royal National Lifeboat Institution took over the station in 1854, and from 1856 Rhyl used tubular lifeboats, built by William Lees of Manchester, until 1939.[[cite:f3a-rnli-rhyl]]",
        "When the Institution reached its two hundredth year in 2024, the crews of Rhyl had launched more than 2,650 times and saved 469 lives.[[cite:f3a-rnli-rhyl]] From a few scattered dwellings before 1826, Rhyl had become a town with its own lifeboat, its own surgeon of world fame and the first Welsh-medium secondary school, and all of it grew from the fine, smooth sands that stretch for miles at the mouth of the river Clwyd.[[cite:g24-lewis-rhyl]]",
    ],
    cy=[
        "## Yr ysgol uwchradd Gymraeg gyntaf",
        "Mae blwyddyn Merêd yng Ngholeg Clwyd yn perthyn i’r un hanes â’r peth cyntaf y mae’r dref falchaf ohono. Pan agorodd Ysgol Glan Clwyd yn 1956, hi oedd yr ysgol uwchradd gyntaf â chylch gorchwyl ffurfiol i ddysgu drwy’r Gymraeg, a dechreuodd gyda 94 o ddisgyblion yn unig mewn hen ysgol gynradd yn y Rhyl, dan ei phrifathro cyntaf, Haydn Thomas.[[cite:g15-historypoints-glanclwyd]] Ei hail bennaeth oedd Desmond Healy.[[cite:mx-glanclwyd-heads]]",
        "Symudodd yr ysgol i hen ysgol ramadeg Llanelwy yn 1969.[[cite:g15-historypoints-glanclwyd]] Saith deg mlynedd yn ddiweddarach, mae ei chyn-ddisgyblion yn cynnwys llenorion, cantorion, darlledwyr a mabolgampwyr, yn eu plith Manon Rhys, Caryl Parry Jones, Arfon Haines Davies a Becky Brewerton.[[cite:g15-bbc-glanclwyd70]] Pan arolygodd Estyn hi ym Mai 2022 roedd ganddi 926 o ddisgyblion.[[cite:g35-mls-glanclwyd]] Gwnaed y syniad y gellid rhoi addysg uwchradd gyfan yn Gymraeg, a gymerir yn ganiataol drwy Gymru bellach, yn wir gyntaf ar lan y môr yn y Rhyl.",
        "## Un o feibion y Rhyl",
        "Rhoddodd y Rhyl un o iachawyr mawr y byd hefyd. Ganed Robert Jones yn y Rhyl ar 28 Mehefin 1857, mab Robert Jones, newyddiadurwr, a Mary Hughes o Ruddlan.[[cite:pi-rjs-dwb]] Hyfforddodd yn Lerpwl dan ei ewythr, y meddyg esgyrn Hugh Owen Thomas, a chymhwyso yn 1878.[[cite:g49-rjah-factsheet]]",
        "I’r ugain mil o ddynion a adeiladodd Gamlas Longau Manceinion dros saith mlynedd, trefnodd wasanaeth anafiadau cyntaf y byd ar raddfa fawr, gydag ysbytai maes ar hyd y gwaith.[[cite:g49-rcs-jones]] O fewn misoedd i ddarganfod pelydrau X defnyddiodd un i ddod o hyd i fwled yn arddwrn bachgen, un o’r troeon cyntaf i belydr X gael ei ddefnyddio i drin claf.[[cite:g49-pmc-jones]]",
        "Yn 1904 trodd gartref ymadfer Agnes Hunt yn Baschurch yn ysbyty orthopedig yn y wlad, y cyntaf o’i fath a’r patrwm i eraill. Yn y Rhyfel Byd Cyntaf fe’i gwnaed yn Gyfarwyddwr Orthopedeg Filwrol â rheng uwch-gadfridog, a thorrodd sblint Thomas, a ddaeth ag ef i orsafoedd clirio clwyfedigion Ffrainc, y marwolaethau o doresgyrn agored o wyth deg ym mhob cant i ugain, gan achub miloedd o goesau a breichiau.[[cite:pi-rjs-dwb,g49-rcs-jones]] Mae’r ysbyty yng Nghroesoswallt yn dal i ddwyn ei enw, wrth ochr enw Agnes Hunt.[[cite:g49-rjah-factsheet]]",
        "## Y pier a’r ffair",
        "Yn y cyfamser bu’r dref wyliau drwy flynyddoedd da a drwg. Dioddefodd pier James Brunlees, gyda Theatr y Gaiety ar ei ben tua’r tir, dân yn 1901 a stormydd yn 1909, a chaewyd ef yn 1913. Prynodd y cyngor ef yn y 1920au a’i ailadeiladu’n rhannol, ac fe’i hagorwyd eto o 1930 hyd 1966, cyn ei dynnu i lawr o 1973.[[cite:g24-coflein-rhylpier]]",
        "Erbyn y 1890au roedd y ffair wrth y Llyn Morol yn denu miloedd o ymwelwyr bob blwyddyn. Wedi’r Ail Ryfel Byd symudodd y ffair i lan y môr, lle yr agorodd am y tro olaf yn 2007.[[cite:fin1-bbc-rhylfunfair]] O’r hen barc difyrion wrth y llyn, dim ond y rheilffordd fach o 1911 sy’n dal i redeg.[[cite:g24-coflein-marinelake]]",
        "## Y bad achub",
        "Gallai’r un tywod a ddenai’r ymdrochwyr fod yn beryglus i longau, ac mae’r Rhyl wedi cadw bad achub er 1852. Cymerodd Sefydliad Brenhinol y Badau Achub yr orsaf drosodd yn 1854, ac o 1856 defnyddiai’r Rhyl fadau achub tiwbaidd, a adeiladwyd gan William Lees o Fanceinion, hyd 1939.[[cite:f3a-rnli-rhyl]]",
        "Pan gyrhaeddodd y Sefydliad ei ddeucanfed flwyddyn yn 2024, roedd criwiau’r Rhyl wedi lansio fwy na 2,650 o weithiau ac wedi achub 469 o fywydau.[[cite:f3a-rnli-rhyl]] O ychydig anheddau gwasgaredig cyn 1826, daethai’r Rhyl yn dref â’i bad achub ei hun, ei llawfeddyg byd-enwog ei hun a’r ysgol uwchradd Gymraeg gyntaf, a thyfodd y cwbl o’r tywod mân, llyfn sy’n ymestyn am filltiroedd wrth aber afon Clwyd.[[cite:g24-lewis-rhyl]]",
    ],
)


# ---------------------------------------------------------------- Blodeuwedd
ADD["legend:blodeuwedd"] = dict(
    en=[
        "## The hunt on the Cynfael",
        "Gronw came to Mur y Castell from Penllyn by chance, and the Fourth Branch tells exactly how. On the day that Lleu set out for Caer Dathyl to visit Math, Blodeuwedd was walking in the court when she heard the sound of a horn. A tired stag went by, with dogs and huntsmen after it, and a crowd of men on foot behind them.[[cite:g44-guest-math]]",
        "‘Gronw Pebyr is this, the lord of Penllyn,’ the huntsmen told her messenger. Gronw overtook the stag by the river Cynfael and killed it, and what with flaying the stag and baiting his dogs he was there until night began to close in. It would be a discourtesy, Blodeuwedd said, to let a lord go on to another land at that hour without asking him in, and so Gronw came to the court.[[cite:g44-guest-math]] He stayed one night, then a second, then a third, and in those nights the two of them planned how they might always be together.[[cite:g44-guest-math]]",
        "## Bryn Cyfergyr",
        "Lleu’s own words gave the plan its shape. The spear that could kill him must be a year in the making, he told Blodeuwedd, and no work could be done on it except during the Mass on Sundays.[[cite:g44-guest-math]] Gronw toiled at the spear, and that day twelvemonth it was ready.",
        "Blodeuwedd had a roof built over a bath by the side of the Cynfael, and she had all the goats of the cantref gathered on the far side of the river. Gronw lay in wait on a hill on the bank of the Cynfael, which the Branch says is now called Bryn Cyfergyr, the hill of the meeting. From there he rose on one knee and threw the spear, and Lleu, struck in the side, flew up as an eagle with a fearful scream.[[cite:g44-guest-math]]",
        "The Branch places every step of the story in real country: the river Cynfael, the hill, the court of Mur y Castell, and the slab of Llech Ronw.[[cite:g44-guest-math]] It is a map of Ardudwy as well as a story.",
        "## The sow of Maenor Penardd",
        "With Lleu gone, Gronw took Ardudwy and ruled it with Penllyn, and grief came upon Math, and much more upon Gwydion. Gwydion went through Gwynedd and Powys looking for his nephew, and came at last to the house of a vassal at Maenor Penardd in Arfon.[[cite:g44-guest-math]]",
        "The swineherd there had a sow that left the sty every morning and was never seen again until night. Gwydion followed her at first light. She went up a river to a brook, now called Nant y Llew, and began feeding under an oak, and in the top of the oak sat an eagle, wasted and sick.[[cite:g44-guest-math]]",
        "To bring him down Gwydion sang three englynion, to the oak that grows between two banks, to the oak that grows in upland ground, drenched by nine score tempests, and to the oak that grows beneath the steep. With each verse the eagle came lower, until he settled on Gwydion’s knee and was struck back into his own form with the magic wand.[[cite:g44-guest-math]] Scholars hold these englynion to be among the oldest verse in the Four Branches, unlikely to be later than about 1100.[[cite:g01-parker-math]]",
        "## The owl’s name",
        "Lleu was nothing but skin and bone, but the good physicians of Gwynedd healed him at Caer Dathyl before the year was out.[[cite:g44-guest-math]] When Gronw sent to offer land or gold or silver, Lleu would take nothing but a blow for a blow on the bank of the Cynfael. Gronw asked his warriors, his household and his foster-brothers whether one of them would take the blow in his place, and not one would. For that refusal, the Branch says, they are called one of the three disloyal war bands to this day.[[cite:g44-guest-math]]",
        "Blodeuwedd’s maidens drowned in the lake as they fled, looking back over their shoulders, but Gwydion overtook Blodeuwedd herself. She would keep her name, he told her, and the Branch adds that in the language of its own day the owl was still called Blodeuwedd.[[cite:g44-guest-math]] So the woman made from the flowers of the oak, the broom and the meadowsweet became the bird of the night, and Lleu, the boy of light, ruled Gwynedd.",
    ],
    cy=[
        "## Yr hela ar y Cynfael",
        "Daeth Gronw i Fur y Castell o Benllyn ar ddamwain, ac mae’r Bedwaredd Gainc yn dweud yn union sut. Ar y diwrnod y cychwynnodd Lleu am Gaer Dathyl i ymweld â Math, roedd Blodeuwedd yn cerdded yn y llys pan glywodd sŵn corn. Aeth carw blinedig heibio, gyda chŵn a helwyr ar ei ôl, a thyrfa o wŷr ar droed y tu ôl iddynt.[[cite:g44-guest-math]]",
        "‘Gronw Pebyr yw hwn, arglwydd Penllyn,’ meddai’r helwyr wrth ei negesydd. Daliodd Gronw y carw ger afon Cynfael a’i ladd, a rhwng blingo’r carw a bwydo’i gŵn bu yno nes i’r nos ddechrau cau amdano. Anghwrteisi fyddai, meddai Blodeuwedd, adael i arglwydd fynd ymlaen i wlad arall yr adeg honno heb ei wahodd i mewn, ac felly daeth Gronw i’r llys.[[cite:g44-guest-math]] Arhosodd un noson, yna ail, yna drydedd, ac yn y nosweithiau hynny cynlluniodd y ddau sut y gallent fod gyda’i gilydd am byth.[[cite:g44-guest-math]]",
        "## Bryn Cyfergyr",
        "Geiriau Lleu ei hun a roddodd ei ffurf i’r cynllun. Rhaid i’r waywffon a allai ei ladd fod flwyddyn yn cael ei gwneud, meddai wrth Flodeuwedd, ac ni ellid gweithio arni ond adeg yr offeren ar y Suliau.[[cite:g44-guest-math]] Llafuriodd Gronw ar y waywffon, ac ymhen y flwyddyn roedd yn barod.",
        "Cafodd Blodeuwedd do wedi’i godi dros faddon ar lan y Cynfael, a chasglu holl eifr y cantref ar ochr draw’r afon. Llechodd Gronw ar fryn ar lan y Cynfael, a elwir bellach, medd y Gainc, yn Fryn Cyfergyr, bryn y cyfarfod. Oddi yno cododd ar un pen-glin a thaflu’r waywffon, a hedfanodd Lleu, wedi’i daro yn ei ystlys, i fyny’n eryr gan roi sgrech ofnadwy.[[cite:g44-guest-math]]",
        "Mae’r Gainc yn gosod pob cam o’r hanes mewn gwlad go iawn: afon Cynfael, y bryn, llys Mur y Castell, a llech Llech Ronw.[[cite:g44-guest-math]] Map o Ardudwy ydyw yn ogystal â stori.",
        "## Hwch Maenor Penardd",
        "A Lleu wedi mynd, cymerodd Gronw Ardudwy a’i rheoli gyda Phenllyn, a daeth galar ar Fath, a llawer mwy ar Wydion. Aeth Gwydion drwy Wynedd a Phowys i chwilio am ei nai, a daeth o’r diwedd i dŷ taeog ym Maenor Penardd yn Arfon.[[cite:g44-guest-math]]",
        "Roedd gan y meichiad yno hwch a adawai’r twlc bob bore ac na welid mohoni wedyn hyd y nos. Dilynodd Gwydion hi gyda’r wawr. Aeth i fyny afon at nant, a elwir bellach yn Nant y Llew, a dechrau pori dan dderwen, ac ym mrig y dderwen eisteddai eryr, wedi nychu ac yn glaf.[[cite:g44-guest-math]]",
        "I’w ddwyn i lawr canodd Gwydion dri englyn, i’r dderwen a dyf rhwng dwy lan, i’r dderwen a dyf ar dir uchel, wedi’i gwlychu gan naw ugain tymestl, ac i’r dderwen a dyf dan y llethr. Gyda phob pennill deuai’r eryr yn is, nes iddo setlo ar lin Gwydion a chael ei daro’n ôl i’w ffurf ei hun â’r hudlath.[[cite:g44-guest-math]] Mae ysgolheigion o’r farn fod yr englynion hyn ymhlith y penillion hynaf yn y Pedair Cainc, ac nad ydynt yn debyg o fod yn ddiweddarach na thua 1100.[[cite:g01-parker-math]]",
        "## Enw’r dylluan",
        "Nid oedd Lleu yn ddim ond croen ac asgwrn, ond iachaodd meddygon da Gwynedd ef yng Nghaer Dathyl cyn diwedd y flwyddyn.[[cite:g44-guest-math]] Pan anfonodd Gronw i gynnig tir neu aur neu arian, ni chymerai Lleu ddim ond ergyd am ergyd ar lan y Cynfael. Gofynnodd Gronw i’w filwyr, ei deulu a’i frodyr maeth a gymerai un ohonynt yr ergyd yn ei le, ac ni wnâi neb. Am y gwrthod hwnnw, medd y Gainc, fe’u gelwir yn un o dair anffyddlon osgordd hyd heddiw.[[cite:g44-guest-math]]",
        "Boddodd morynion Blodeuwedd yn y llyn wrth ffoi, gan edrych yn ôl dros eu hysgwyddau, ond daliodd Gwydion Flodeuwedd ei hun. Câi gadw ei henw, meddai wrthi, ac ychwanega’r Gainc mai Blodeuwedd y gelwid y dylluan o hyd yn iaith ei dydd hi.[[cite:g44-guest-math]] Felly daeth y wraig a wnaed o flodau’r dderwen, y banadl a’r erwain yn aderyn y nos, a rheolodd Lleu, bachgen y goleuni, Wynedd.",
    ],
)
