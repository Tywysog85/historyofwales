"""Ten-minute top-ups, batch g3011b (30 November 2026): the person pages Tom Parry Jones, Sir Thomas Button,
Evan Roberts and Sir Robert Jones. Lines go after the earlier write-ups (five_b3a.py, five_b14b.py, five_b9b.py and
five_b4b.py). Read from the 1972 breathalyser patent, Hansard (1967 to 1969), Amgueddfa Cymru, the Welsh Centre for
International Affairs and Bangor University; Miller Christy's Voyages of Foxe and James (Hakluyt Society, 1894);
The Story of the Welsh Revival as Told by Eyewitnesses (1905); and Frederick Watson's Life of Sir Robert Jones (1934)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ---------------------------------------------------------------- Tom Parry Jones
_c("tg3011b-patent", ("US patent 3,940,251", "Patent UDA 3,940,251"),
   "Apparatus for detecting or measuring a constituent of a gas (US patent 3,940,251)",
   ("Thomas Parry Jones and Basil Martin Wright, inventors; Google Patents",
    "Thomas Parry Jones a Basil Martin Wright, dyfeiswyr; Google Patents"),
   ("Inventors Thomas Parry Jones and Basil Martin Wright; priority from British application 44506/72 of 26 September 1972, "
    "filed in the United States 24 September 1973, granted 24 February 1976. The breath goes into a detachable plastic tube "
    "with a hole in its side that makes it whistle while the subject is still blowing; the sensor is a fuel cell, a thin "
    "porous sheet of glass, ceramic or plastic coated on both sides with a noble metal (gold, silver, platinum or palladium), "
    "holding an electrolyte of phosphoric acid and/or sodium hydroxide, the outer side open to the air as an oxygen "
    "electrode; a spring-loaded piston, held cocked by a latch, draws a fixed volume of breath into the cell when a switch "
    "is pressed as the whistle dies away; the alcohol is oxidised at one electrode while oxygen is reduced at the other, and "
    "the oxidation ‘does not proceed beyond acetic acid’, so the cell is fairly specific to alcohol and not sensitive to "
    "acetone or petrol; a battery and amplifier feed a microammeter, whose reading rises to a peak in a few seconds and "
    "takes about three minutes to fall away before the next test.",
    "Dyfeiswyr Thomas Parry Jones a Basil Martin Wright; blaenoriaeth o gais Prydeinig 44506/72 ar 26 Medi 1972, a "
    "gyflwynwyd yn yr Unol Daleithiau ar 24 Medi 1973 ac a ganiatawyd ar 24 Chwefror 1976. Â’r anadl i diwb plastig y gellir "
    "ei dynnu, â thwll yn ei ochr sy’n gwneud iddo chwibanu tra bo’r person yn dal i chwythu; cell danwydd yw’r synhwyrydd, "
    "dalen fandyllog denau o wydr, cerameg neu blastig wedi’i gorchuddio bob ochr â metel nobl (aur, arian, platinwm neu "
    "baladiwm), yn dal electrolyt o asid ffosfforig a/neu sodiwm hydrocsid, a’r ochr allanol yn agored i’r awyr yn electrod "
    "ocsigen; mae piston ar sbring, a ddelir yn barod gan glicied, yn tynnu swm penodol o anadl i’r gell pan bwysir switsh "
    "wrth i’r chwiban ddistewi; ocsidir yr alcohol ar un electrod a rhydwythir ocsigen ar y llall, ac nid â’r ocsidio "
    "ymhellach nag asid asetig, felly mae’r gell yn weddol benodol i alcohol ac nid yw’n sensitif i aseton na phetrol; mae "
    "batri a mwyhadur yn bwydo microamedr, a’i ddarlleniad yn codi i’w uchaf mewn ychydig eiliadau ac yn cymryd tua thri "
    "munud i ddisgyn cyn y prawf nesaf."),
   "https://patents.google.com/patent/US3940251A/en")

_c("tg3011b-hansard-1967", ("Hansard, 20 December 1967", "Hansard, 20 Rhagfyr 1967"),
   "Road Casualties (Drink and Driving), HC Deb 20 December 1967 vol 756 cc1249–50",
   ("House of Commons, Historic Hansard (UK Parliament)", "Tŷ’r Cyffredin, Historic Hansard (Senedd y DU)"),
   ("Asked by Albert Murray for figures since the new drink-and-driving provisions came in, John Morris, for the Ministry "
    "of Transport, answered that road casualties in Great Britain from 9 to 31 October 1967 were 12 per cent lower than in "
    "the same period of 1966, though traffic was up 4.4 per cent; the fall was greatest in the evening and late at night, "
    "fatal and serious casualties between 8 p.m. and 4 a.m. in October being 36 per cent lower; he warned against relying on "
    "one month’s figures, spoke of ‘cautious optimism’ and said ‘the law is working’; the Act was aimed at the combination "
    "of drinking and driving, not at brewers, drinkers or motorists.",
    "Wedi i Albert Murray ofyn am ffigurau ers i’r darpariaethau newydd ar yfed a gyrru ddod i rym, atebodd John Morris, "
    "dros y Weinyddiaeth Drafnidiaeth, fod anafiadau ar ffyrdd Prydain rhwng 9 a 31 Hydref 1967 12 y cant yn is nag yn yr un "
    "cyfnod yn 1966, er bod y traffig 4.4 y cant yn uwch; roedd y cwymp fwyaf gyda’r nos ac yn hwyr y nos, a’r anafiadau "
    "angheuol a difrifol rhwng 8 yr hwyr a 4 y bore ym mis Hydref 36 y cant yn is; rhybuddiodd rhag dibynnu ar ffigurau un "
    "mis, soniodd am ‘optimistiaeth ofalus’ a dywedodd fod y gyfraith yn gweithio; anelai’r Ddeddf at gyfuno yfed a gyrru, "
    "nid at fragwyr, yfwyr na modurwyr."),
   "https://api.parliament.uk/historic-hansard/commons/1967/dec/20/road-casualties-drink-and-driving")

_c("tg3011b-hansard-1968", ("Hansard, 21 February 1968", "Hansard, 21 Chwefror 1968"),
   "Breathalysers, HC Deb 21 February 1968 vol 759 cc426–7",
   ("House of Commons, Historic Hansard (UK Parliament)", "Tŷ’r Cyffredin, Historic Hansard (Senedd y DU)"),
   ("Barbara Castle, Minister of Transport, gave the results of the first months of the breath test against the same months "
    "of 1966: in October deaths and serious injuries each 14 per cent lower; in November deaths 20 per cent and serious "
    "injuries 15 per cent lower; in December, provisionally, deaths 33 per cent and serious injuries 22 per cent lower; "
    "between 10 p.m. and midnight in November car traffic was up 1 per cent and casualties down 49 per cent; she was "
    "satisfied that the new law was ‘the principal reason’; the law had first been expected to save 200 lives a year, but if "
    "the November figures held the saving would be 1,600 lives a year.",
    "Rhoes Barbara Castle, y Gweinidog Trafnidiaeth, ganlyniadau misoedd cyntaf y prawf anadl o’u cymharu â’r un misoedd yn "
    "1966: ym mis Hydref marwolaethau ac anafiadau difrifol 14 y cant yn is yr un; ym mis Tachwedd marwolaethau 20 y cant ac "
    "anafiadau difrifol 15 y cant yn is; ym mis Rhagfyr, dros dro, marwolaethau 33 y cant ac anafiadau difrifol 22 y cant yn "
    "is; rhwng 10 y nos a hanner nos ym mis Tachwedd roedd traffig ceir 1 y cant yn uwch a’r anafiadau 49 y cant yn is; "
    "roedd hi’n fodlon mai’r gyfraith newydd oedd y prif reswm; disgwylid i ddechrau i’r gyfraith arbed 200 o fywydau’r "
    "flwyddyn, ond pe deliai ffigurau Tachwedd byddai’n arbed 1,600 y flwyddyn."),
   "https://api.parliament.uk/historic-hansard/commons/1968/feb/21/breathalysers")

_c("tg3011b-hansard-1969", ("Hansard, 11 November 1969", "Hansard, 11 Tachwedd 1969"),
   "Breathalyser Law, HC Deb 11 November 1969 vol 791 cc156–8",
   ("House of Commons, Historic Hansard (UK Parliament)", "Tŷ’r Cyffredin, Historic Hansard (Senedd y DU)"),
   ("Fred Mulley, Minister of Transport: in the twelve months before the Road Safety Act came into force there were 7,870 "
    "deaths in road accidents, in the following twelve months 6,727, and in the six months to August 1969, 3,413; ‘The Act "
    "still appears, therefore, to be having a very substantial effect on accidents.’",
    "Fred Mulley, y Gweinidog Trafnidiaeth: yn y deuddeng mis cyn i Ddeddf Diogelwch y Ffyrdd ddod i rym bu 7,870 o "
    "farwolaethau mewn damweiniau ffordd, yn y deuddeng mis wedyn 6,727, ac yn y chwe mis hyd Awst 1969, 3,413; mae’n "
    "ymddangos felly fod y Ddeddf yn dal i gael effaith sylweddol iawn ar ddamweiniau."),
   "https://api.parliament.uk/historic-hansard/commons/1969/nov/11/breathalyser-law")

_c("tg3011b-museum", ("Amgueddfa Cymru", "Amgueddfa Cymru"),
   "Breathalyser unit, Collections Online (accession 2011.25/1)",
   ("Amgueddfa Cymru – Museum Wales, Industry collection", "Amgueddfa Cymru, casgliad Diwydiant"),
   ("A breathalyser unit of about the 1980s made by Lion Laboratories Limited: a black plastic breath-testing unit with a "
    "blood alcohol gauge on the front, kept in its original box with a screwdriver and instructions; invented by Dr T. P. "
    "Jones, a lecturer in the School of Chemistry at Cardiff, and made in the ‘Lion Alcolmeters’ range; 119 by 65 by 30 "
    "millimetres; plastic and metal; given to the museum on 4 May 2011.",
    "Uned anadl o tua’r 1980au a wnaed gan Lion Laboratories Limited: uned profi anadl o blastig du â mesurydd alcohol gwaed ar "
    "ei blaen, yn ei bocs gwreiddiol gyda thyrnsgriw a chyfarwyddiadau; a ddyfeisiwyd gan Dr T. P. Jones, darlithydd yn Ysgol "
    "Cemeg Caerdydd, ac a wnaed yn y gyfres ‘Lion Alcolmeters’; 119 wrth 65 wrth 30 milimetr; plastig a metel; rhodd i’r "
    "amgueddfa ar 4 Mai 2011."),
   "https://museum.wales/collections/online/object/a88c8d64-5a42-38f1-bf1f-b5c433e03cdd/Breathalyser-unit/?page=579")

_c("tg3011b-wcia", ("WCIA obituary", "Teyrnged WCIA"),
   "Obituary: Dr Tom Parry Jones OBE (1935–2013)",
   ("W. R. Davies, Director 1973–1997, Welsh Centre for International Affairs (cymru.global)",
    "W. R. Davies, Cyfarwyddwr 1973–1997, Canolfan Materion Rhyngwladol Cymru (cymru.global)"),
   ("He came to Cardiff in 1964 to lecture in chemistry at UWIST; served on the Welsh National Council of the United Nations "
    "Association and helped to start its Rumney branch; when the Welsh Centre for International Affairs opened at the Temple "
    "of Peace in 1973 he served it as Trust Chairman 1975–81, Treasurer 1989–91 and President 1991–95; an early backer of "
    "the International Youth Service, which began modestly in 1964 and had more than 300 volunteers in 33 countries by 1994; "
    "a strong supporter of UNICEF, whose official Welsh agency the Centre was from 1974 to 1996; in 1992 he flew in the first "
    "World Air Race for small aircraft and raised £20,000 for projects in Bangladesh and Mali; a Trustee from 1978 to 1997 "
    "of the UK Freedom From Hunger Campaign, based at the Centre, which gave over £1 million to 57 development projects; on "
    "returning to north Wales in the 1990s he helped to form a UNA branch in Bangor; ‘He will be very sadly missed.’",
    "Daeth i Gaerdydd yn 1964 i ddarlithio mewn cemeg yn UWIST; bu ar Gyngor Cenedlaethol Cymru Cymdeithas y Cenhedloedd "
    "Unedig a helpodd i gychwyn ei changen yn Nhredelerch; pan agorodd Canolfan Materion Rhyngwladol Cymru yn y Deml Heddwch "
    "yn 1973 bu’n Gadeirydd yr Ymddiriedolaeth 1975–81, yn Drysorydd 1989–91 ac yn Llywydd 1991–95; cefnogwr cynnar i’r "
    "International Youth Service, a ddechreuodd yn fach yn 1964 ac a oedd â mwy na 300 o wirfoddolwyr mewn 33 o wledydd erbyn "
    "1994; cefnogwr cryf i UNICEF, a’r Ganolfan yn asiantaeth swyddogol iddi yng Nghymru o 1974 hyd 1996; yn 1992 hedfanodd "
    "yn y Ras Awyr gyntaf o amgylch y Byd i awyrennau bach a chododd £20,000 at brosiectau ym Mangladesh a Mali; Ymddiriedolwr "
    "o 1978 hyd 1997 i Ymgyrch Rhyddid rhag Newyn y DU, a oedd â’i chartref yn y Ganolfan ac a roddodd dros £1 filiwn i 57 o "
    "brosiectau datblygu; wedi dychwelyd i’r gogledd yn y 1990au helpodd i ffurfio cangen o’r Gymdeithas ym Mangor; bydd "
    "colled fawr ar ei ôl."),
   "https://cymru.global/?p=395")

_c("tg3011b-bangor", ("Bangor University, 2014", "Prifysgol Bangor, 2014"),
   "Welsh inventor of the breathalyser remembered by University",
   ("Bangor University news", "Newyddion Prifysgol Bangor"),
   ("On 18 March 2014 the First Minister of Wales, Carwyn Jones, gave the first Dr Tom Parry Jones Memorial Lecture at "
    "Bangor, under the title ‘A Breathtaking Legacy of an Inventor, Entrepreneur & Philanthropist’; brought up on Anglesey, "
    "a Bangor chemistry graduate, he developed the Alcolyser and then the hand-held Alcolmeter while teaching in Cardiff in "
    "the late 1960s and after, made by his company Lion Laboratories, which sold worldwide, won awards and changed the way "
    "police enforced the drink-driving laws; the Registrar, Dr David Roberts, recalled the endowment fund he set up at the "
    "University to encourage students in science and enterprise, which supports the Bangor Science Festival.",
    "Ar 18 Mawrth 2014 traddododd Prif Weinidog Cymru, Carwyn Jones, Ddarlith Goffa gyntaf Dr Tom Parry Jones ym Mangor, dan "
    "y teitl ‘A Breathtaking Legacy of an Inventor, Entrepreneur & Philanthropist’; wedi’i fagu ym Môn ac yn raddedig mewn "
    "cemeg o Fangor, datblygodd yr Alcolyser ac yna’r Alcolmeter llaw tra’n dysgu yng Nghaerdydd o ddiwedd y 1960au ymlaen, "
    "a’u gwneud gan ei gwmni Lion Laboratories, a werthai ledled y byd, a enillodd wobrau ac a newidiodd y ffordd yr oedd yr "
    "heddlu’n gorfodi’r deddfau yfed a gyrru; cofiodd y Cofrestrydd, Dr David Roberts, y gronfa waddol a sefydlodd yn y "
    "Brifysgol i annog myfyrwyr mewn gwyddoniaeth a menter, sy’n cynnal Gŵyl Wyddoniaeth Bangor."),
   "https://bangor.ac.uk/news/latest/welsh-inventor-of-the-breathalyser-remembered-by-university-18121")

ADD["person:tom-parry-jones"] = dict(
    en=[
        "## The First Months of the Breath Test",
        "When the roadside breath test came in, in October 1967, people waited to see whether it would make any difference. "
        "The first answer was given in the House of Commons on 20 December 1967, and it was given by a Welshman, John Morris, "
        "the member for Aberavon, speaking for the Ministry of Transport. In the three weeks from 9 October to the end of the "
        "month, he said, casualties on the roads of Great Britain had been 12 per cent lower than in the same weeks a year "
        "before, even though there was more traffic.[[cite:tg3011b-hansard-1967]]",
        "The fall was greatest at the very hours when drink was most to blame. Between eight in the evening and four in the "
        "morning, deaths and serious injuries in October were down by more than a third. Morris warned the House not to build "
        "too much on a single month, but he allowed himself ‘cautious optimism’, and he put it plainly: ‘the law is "
        "working’.[[cite:tg3011b-hansard-1967]]",
        "Two months later Barbara Castle brought fuller figures. Deaths had fallen by 14 per cent in October, 20 per cent in "
        "November and, on the first count, 33 per cent in December. In the two hours before midnight in November, car "
        "traffic was slightly up, yet casualties were down by almost a half. The law, she told the House, was ‘the principal "
        "reason’. It had been hoped at first that it might save 200 lives a year; if the November figures held, it would save "
        "1,600.[[cite:tg3011b-hansard-1968]]",
        "By November 1969 the Minister of Transport, Fred Mulley, could give the House a whole year on each side. In the "
        "twelve months before the Road Safety Act came into force, 7,870 people had died on the roads; in the twelve months "
        "after it, 6,727. More than a thousand people were alive who would otherwise have been killed.[[cite:tg3011b-hansard-1969]]",
        "Those were the years of the crystal tubes, the Alcolysers that Tom and Bill Ducie were making in Splott. The figures "
        "showed what a breath test could do. The question that remained was how to make the test more exact, and that was "
        "the question Tom set out to answer.[[cite:tg3011b-hansard-1969]]",
        "## The Patent of 1972",
        "The answer can still be read in his own words, in the patent he took out for it. The application was made in Britain "
        "on 26 September 1972, the year his biographer gives for the start of the research, and the American patent was "
        "granted on 24 February 1976. It names two inventors, Thomas Parry Jones and Basil Martin Wright.[[cite:tg3011b-patent]]",
        "The person being tested blew into a small plastic tube, which could be taken off and thrown away. A hole in the side "
        "of the tube made it whistle as long as the breath kept coming, so that the policeman could hear that the driver was "
        "still blowing. As the whistle died away, he pressed a switch. A piston, held back against a spring by a little catch, "
        "was set free, and it drew a fixed amount of the last of the breath into the sensor.[[cite:tg3011b-patent]]",
        "That last breath matters, because it comes from deep in the lungs, where the alcohol in the blood passes into the air. "
        "The sensor itself was a fuel cell: a thin porous sheet, of glass, ceramic or plastic, coated on both faces with a "
        "noble metal such as platinum, and soaked in an acid or alkaline electrolyte. One face was open to the air.[[cite:tg3011b-patent]]",
        "## Why the Fuel Cell Was Better",
        "On one face of the sheet the alcohol in the breath was oxidised, and on the other the oxygen of the air was taken up, "
        "and between them a small electric current flowed, just as in the gas battery that William Grove of Swansea had made "
        "more than a century before. The current was passed to an amplifier and a meter, and the needle rose to its highest "
        "point within a few seconds. The more alcohol there was, the further the needle went.[[cite:tg3011b-patent]]",
        "The great advantage of the cell was that it answered to alcohol and very little else. The patent explains that the "
        "oxidation ‘does not proceed beyond acetic acid’, and that the cell was not fooled by acetone, which can be on the "
        "breath of a diabetic, or by the fumes of petrol. A fair test had to be a test of drink and of nothing else, and this "
        "one was. After each reading the cell needed about three minutes to settle before it was ready for the next driver.[[cite:tg3011b-patent]]",
        "The meter could be set to show the amount of alcohol, or simply whether a driver was over the legal limit. That was "
        "the Alcolmeter that went out to the police forces of the world in 1974.[[cite:tg3011b-patent]]",
        "## A Breathalyser in the National Museum",
        "One of those machines is now kept in the collections of Amgueddfa Cymru, the National Museum of Wales. It was made by "
        "Lion Laboratories in about the 1980s, in the range sold as Lion Alcolmeters, and it was given to the museum in May "
        "2011, while Tom was still alive.[[cite:tg3011b-museum]]",
        "It is a small black plastic box with a gauge for the alcohol on its front, a little under five inches long and not "
        "much more than an inch deep, and it still sits in its own box with its screwdriver and its instructions. The museum "
        "records it simply as the invention of Dr T. P. Jones, a lecturer in the School of Chemistry at Cardiff. It is kept "
        "among the museum’s industrial collections, beside the things that Wales has made for the world.[[cite:tg3011b-museum]]",
        "## The Temple of Peace",
        "!! buil-temple-peace",
        "Tom’s work for people far away had a home in Cardiff, in the white stone Temple of Peace in Cathays Park. He had come "
        "to the city in 1963 to lecture in chemistry, and he soon joined the United Nations Association, serving on its Welsh "
        "National Council and helping to found its branch in Rumney.[[cite:dwb-parryjones,tg3011b-wcia]]",
        "When the Welsh Centre for International Affairs opened at the Temple of Peace in 1973, he became one of its pillars. "
        "He chaired its trust from 1975 to 1981, was its treasurer from 1989 to 1991, and its president from 1991 to 1995. He "
        "backed the International Youth Service from its early days; it had begun in a small way in 1964, and by 1994 it had "
        "sent more than three hundred young volunteers to thirty-three countries.[[cite:tg3011b-wcia]]",
        "He was a strong supporter of UNICEF, the children’s agency of the United Nations, for which the Centre was the "
        "official agency in Wales from 1974 to 1996. For almost twenty years, from 1978 to 1997, he was a trustee of the "
        "Freedom From Hunger Campaign, which was run from the same building and gave more than a million pounds to fifty-seven "
        "projects overseas. The £20,000 that his round-the-world flight raised for Mali and Bangladesh went to the same "
        "cause.[[cite:tg3011b-wcia]]",
        "When he went home to the north in the 1990s he did not leave that work behind: he helped to form a branch of the "
        "United Nations Association in Bangor. The Centre’s director for a quarter of a century, W. R. Davies, ended his "
        "tribute simply: ‘He will be very sadly missed.’[[cite:tg3011b-wcia]]",
        "## A Breathtaking Legacy",
        "!! buil-bangor-uni",
        "A year after his death, on 18 March 2014, Bangor University held the first Dr Tom Parry Jones Memorial Lecture. It was "
        "given by the First Minister of Wales, Carwyn Jones, under the title ‘A Breathtaking Legacy of an Inventor, Entrepreneur "
        "and Philanthropist’.[[cite:tg3011b-bangor]]",
        "The University’s Registrar, Dr David Roberts, reminded the audience that the inventor whose machines had changed the "
        "way the police enforced the law all over the world was also one of Bangor’s own graduates, brought up on Anglesey, "
        "and that his gift to the University still brings young people to the Bangor Science Festival every year.[[cite:tg3011b-bangor]]",
        "It is a fitting picture to end on: a farmer’s son from Carreglefn, who learned his chemistry at Bangor, gave the world "
        "a fairer test and safer roads, and then gave back what he had earned to the young people of Wales and to the poorest "
        "people of the world.[[cite:tg3011b-bangor,tg3011b-wcia]]",
    ],
    cy=[
        "## Misoedd cyntaf y prawf anadl",
        "Pan ddaeth y prawf anadl ar ochr y ffordd i rym, ym mis Hydref 1967, arhosai pobl i weld a wnâi unrhyw wahaniaeth. "
        "Rhoddwyd yr ateb cyntaf yn Nhŷ’r Cyffredin ar 20 Rhagfyr 1967, a Chymro a’i rhoddodd, John Morris, yr aelod dros "
        "Aberafan, yn siarad dros y Weinyddiaeth Drafnidiaeth. Yn y tair wythnos rhwng 9 Hydref a diwedd y mis, meddai, roedd yr "
        "anafiadau ar ffyrdd Prydain 12 y cant yn is nag yn yr un wythnosau flwyddyn ynghynt, er bod mwy o draffig.[[cite:tg3011b-hansard-1967]]",
        "Roedd y cwymp fwyaf yn union yn yr oriau pan oedd y ddiod fwyaf ar fai. Rhwng wyth yr hwyr a phedwar y bore, roedd y "
        "marwolaethau a’r anafiadau difrifol ym mis Hydref i lawr fwy na thraean. Rhybuddiodd Morris y Tŷ rhag codi gormod ar "
        "un mis, ond caniataodd iddo’i hun ‘optimistiaeth ofalus’, a dywedodd yn blaen fod y gyfraith yn gweithio.[[cite:tg3011b-hansard-1967]]",
        "Ddeufis yn ddiweddarach daeth Barbara Castle â ffigurau llawnach. Roedd y marwolaethau wedi gostwng 14 y cant ym mis "
        "Hydref, 20 y cant ym mis Tachwedd ac, ar y cyfrif cyntaf, 33 y cant ym mis Rhagfyr. Yn y ddwy awr cyn hanner nos ym "
        "mis Tachwedd, roedd traffig ceir ychydig yn uwch, ac eto roedd yr anafiadau i lawr bron hanner. Y gyfraith, meddai "
        "wrth y Tŷ, oedd y prif reswm. Y gobaith ar y dechrau oedd y gallai arbed 200 o fywydau’r flwyddyn; pe deliai ffigurau "
        "Tachwedd, byddai’n arbed 1,600.[[cite:tg3011b-hansard-1968]]",
        "Erbyn Tachwedd 1969 gallai’r Gweinidog Trafnidiaeth, Fred Mulley, roi blwyddyn gyfan bob ochr i’r Tŷ. Yn y deuddeng "
        "mis cyn i Ddeddf Diogelwch y Ffyrdd ddod i rym, roedd 7,870 o bobl wedi marw ar y ffyrdd; yn y deuddeng mis wedyn, "
        "6,727. Roedd mwy na mil o bobl yn fyw a fyddai fel arall wedi’u lladd.[[cite:tg3011b-hansard-1969]]",
        "Dyna flynyddoedd y tiwbiau crisial, yr Alcolysers yr oedd Tom a Bill Ducie yn eu gwneud yn y Sblot. Dangosai’r "
        "ffigurau beth y gallai prawf anadl ei wneud. Y cwestiwn a arhosai oedd sut i wneud y prawf yn fwy manwl, a dyna’r "
        "cwestiwn y mynnodd Tom ei ateb.[[cite:tg3011b-hansard-1969]]",
        "## Patent 1972",
        "Gellir darllen yr ateb o hyd yn ei eiriau ef ei hun, yn y patent a gymerodd allan arno. Gwnaed y cais ym Mhrydain ar "
        "26 Medi 1972, y flwyddyn y mae ei gofiannydd yn ei rhoi i ddechrau’r ymchwil, a chaniatawyd y patent Americanaidd ar "
        "24 Chwefror 1976. Mae’n enwi dau ddyfeisiwr, Thomas Parry Jones a Basil Martin Wright.[[cite:tg3011b-patent]]",
        "Chwythai’r sawl a brofid i diwb plastig bach, y gellid ei dynnu a’i daflu. Gwnâi twll yn ochr y tiwb iddo chwibanu "
        "cyhyd ag y deuai’r anadl, fel y gallai’r plismon glywed fod y gyrrwr yn dal i chwythu. Wrth i’r chwiban ddistewi, "
        "pwysai ef switsh. Rhyddheid piston, a ddelid yn ôl yn erbyn sbring gan glicied fach, a thynnai swm penodol o "
        "weddill yr anadl i’r synhwyrydd.[[cite:tg3011b-patent]]",
        "Mae’r anadl olaf honno’n bwysig, am ei bod yn dod o ddyfnder yr ysgyfaint, lle mae’r alcohol yn y gwaed yn mynd i’r "
        "awyr. Cell danwydd oedd y synhwyrydd ei hun: dalen fandyllog denau, o wydr, cerameg neu blastig, wedi’i gorchuddio ar y "
        "ddau wyneb â metel nobl fel platinwm, a’i mwydo mewn electrolyt asid neu alcalïaidd. Roedd un wyneb yn agored i’r awyr.[[cite:tg3011b-patent]]",
        "## Pam roedd y gell danwydd yn well",
        "Ar un wyneb i’r ddalen ocsidid yr alcohol yn yr anadl, ac ar y llall cymerid ocsigen yr awyr, a rhyngddynt llifai "
        "cerrynt trydan bach, yn union fel yn y batri nwy a wnaethai William Grove o Abertawe fwy na chanrif ynghynt. Anfonid y "
        "cerrynt i fwyhadur a mesurydd, a chodai’r nodwydd i’w phwynt uchaf o fewn ychydig eiliadau. Po fwyaf o alcohol oedd "
        "yno, pellaf yr âi’r nodwydd.[[cite:tg3011b-patent]]",
        "Mantais fawr y gell oedd ei bod yn ymateb i alcohol a nemor ddim arall. Esbonia’r patent nad â’r ocsidio ymhellach "
        "nag asid asetig, ac na thwyllid y gell gan aseton, a all fod ar anadl rhywun â chlefyd siwgr, na chan fygdarth petrol. "
        "Rhaid i brawf teg fod yn brawf ar ddiod a dim byd arall, a dyna oedd hwn. Ar ôl pob darlleniad roedd angen tua thri "
        "munud ar y gell i setlo cyn ei bod yn barod i’r gyrrwr nesaf.[[cite:tg3011b-patent]]",
        "Gellid gosod y mesurydd i ddangos faint o alcohol oedd, neu’n syml a oedd gyrrwr dros y terfyn cyfreithiol. Dyna’r "
        "Alcolmeter a aeth allan i heddluoedd y byd yn 1974.[[cite:tg3011b-patent]]",
        "## Anadlydd yn yr Amgueddfa Genedlaethol",
        "Cedwir un o’r peiriannau hynny bellach yng nghasgliadau Amgueddfa Cymru. Fe’i gwnaed gan Lion Laboratories tua’r "
        "1980au, yn y gyfres a werthid fel Lion Alcolmeters, a’i roi i’r amgueddfa ym mis Mai 2011, tra oedd Tom yn dal yn "
        "fyw.[[cite:tg3011b-museum]]",
        "Bocs bach o blastig du ydyw â mesurydd alcohol ar ei flaen, ychydig dan bum modfedd o hyd a dim llawer mwy na modfedd o "
        "ddyfnder, ac mae’n dal yn ei focs ei hun gyda’i dyrnsgriw a’i gyfarwyddiadau. Mae’r amgueddfa’n ei gofnodi’n syml fel "
        "dyfais Dr T. P. Jones, darlithydd yn Ysgol Cemeg Caerdydd. Fe’i cedwir ymhlith casgliadau diwydiannol yr amgueddfa, "
        "gyda’r pethau y mae Cymru wedi’u gwneud i’r byd.[[cite:tg3011b-museum]]",
        "## Y Deml Heddwch",
        "!! buil-temple-peace",
        "Roedd cartref yng Nghaerdydd i waith Tom dros bobl ymhell i ffwrdd, yn y Deml Heddwch o garreg wen ym Mharc Cathays. "
        "Daethai i’r ddinas yn 1963 i ddarlithio mewn cemeg, a chyn hir ymunodd â Chymdeithas y Cenhedloedd Unedig, gan "
        "wasanaethu ar ei Chyngor Cenedlaethol Cymreig a helpu i sefydlu ei changen yn Nhredelerch.[[cite:dwb-parryjones,tg3011b-wcia]]",
        "Pan agorodd Canolfan Materion Rhyngwladol Cymru yn y Deml Heddwch yn 1973, daeth yn un o’i phileri. Bu’n gadeirydd ei "
        "hymddiriedolaeth o 1975 hyd 1981, yn drysorydd o 1989 hyd 1991, ac yn llywydd o 1991 hyd 1995. Cefnogodd yr "
        "International Youth Service o’r dyddiau cynnar; roedd wedi dechrau’n fach yn 1964, ac erbyn 1994 roedd wedi anfon mwy "
        "na thri chant o wirfoddolwyr ifanc i dair ar ddeg ar hugain o wledydd.[[cite:tg3011b-wcia]]",
        "Roedd yn gefnogwr cryf i UNICEF, asiantaeth plant y Cenhedloedd Unedig, a’r Ganolfan yn asiantaeth swyddogol iddi yng "
        "Nghymru o 1974 hyd 1996. Am bron i ugain mlynedd, o 1978 hyd 1997, bu’n ymddiriedolwr i Ymgyrch Rhyddid rhag Newyn, a "
        "redid o’r un adeilad ac a roddodd fwy na miliwn o bunnoedd i saith ar hugain a deugain o brosiectau dramor. Aeth yr "
        "£20,000 a gododd ei hediad o amgylch y byd i Mali a Bangladesh at yr un achos.[[cite:tg3011b-wcia]]",
        "Pan aeth adref i’r gogledd yn y 1990au ni adawodd y gwaith hwnnw ar ôl: helpodd i ffurfio cangen o Gymdeithas y "
        "Cenhedloedd Unedig ym Mangor. Gorffennodd cyfarwyddwr y Ganolfan am chwarter canrif, W. R. Davies, ei deyrnged yn syml: "
        "bydd colled fawr ar ei ôl.[[cite:tg3011b-wcia]]",
        "## Etifeddiaeth syfrdanol",
        "!! buil-bangor-uni",
        "Flwyddyn wedi ei farw, ar 18 Mawrth 2014, cynhaliodd Prifysgol Bangor Ddarlith Goffa gyntaf Dr Tom Parry Jones. Fe’i "
        "traddodwyd gan Brif Weinidog Cymru, Carwyn Jones, dan y teitl ‘A Breathtaking Legacy of an Inventor, Entrepreneur and "
        "Philanthropist’, etifeddiaeth syfrdanol dyfeisiwr, entrepreneur a dyngarwr.[[cite:tg3011b-bangor]]",
        "Atgoffodd Cofrestrydd y Brifysgol, Dr David Roberts, y gynulleidfa fod y dyfeisiwr y newidiodd ei beiriannau’r ffordd yr "
        "oedd yr heddlu’n gorfodi’r gyfraith ar draws y byd hefyd yn un o raddedigion Bangor ei hun, wedi’i fagu ym Môn, a bod "
        "ei rodd i’r Brifysgol yn dal i ddod â phobl ifanc i Ŵyl Wyddoniaeth Bangor bob blwyddyn.[[cite:tg3011b-bangor]]",
        "Mae’n ddarlun addas i orffen arno: mab fferm o Garreglefn, a ddysgodd ei gemeg ym Mangor, a roddodd brawf tecach a "
        "ffyrdd mwy diogel i’r byd, ac yna a roddodd yn ôl yr hyn a enillodd i bobl ifanc Cymru ac i bobl dlotaf y byd.[[cite:tg3011b-bangor,tg3011b-wcia]]",
    ],
)

# ---------------------------------------------------------------- Sir Thomas Button
_c("tg3011b-wabbey-henry", ("Westminster Abbey", "Abaty Westminster"), "Henry Frederick, Prince of Wales",
   ("Westminster Abbey", "Abaty Westminster"),
   ("Born 19 February 1594; died suddenly, probably of typhoid fever, on 6 November 1612; his body lay in state for a "
    "month at St James’s Palace and he was buried in the Lady Chapel of the Abbey on 7 December 1612.",
    "Ganed 19 Chwefror 1594; bu farw’n sydyn, o’r dwymyn deiffoid mae’n debyg, ar 6 Tachwedd 1612; gorweddodd ei gorff "
    "am fis ym Mhalas St James a chladdwyd ef yng Nghapel y Forwyn yn yr Abaty ar 7 Rhagfyr 1612."),
   "https://www.westminster-abbey.org/abbey-commemorations/royals/henry-frederick-prince-of-wales")

_CHR = "https://archive.org/download/voyagescaptainl01chrigoog/voyagescaptainl01chrigoog_djvu.txt"
_CHRT = "The Voyages of Captain Luke Foxe of Hull, and Captain Thomas James of Bristol, vol. I"
_CHRBY = ("Miller Christy (ed.), Hakluyt Society, London, 1894", "Miller Christy (gol.), Cymdeithas Hakluyt, Llundain, 1894")

_c("tg3011b-christy-intro", ("Christy, 1894", "Christy, 1894"), _CHRT + ", Introduction, pp. xvii–xxxiv", _CHRBY,
   ("Purchas: the Adventurers pursued the action ‘in more royall fashion … under the command of a worthy sea-man, seruant "
    "to Prince Henry, Captaine Thomas Button’; Henry Prince of Wales died before Button came home; "
    " Phineas Pett’s manuscript autobiography, January 1612: ‘I did accompany Capt. Thomas Button "
    "to make choice of a Shipp for ye nor west passage’; the Prince’s instructions: ‘We assure ourself by God’s Grace you "
    "will not returne, without either the good newes of a passage, or sufficient assurance of an impossibility’; Foxe: ‘in "
    "the Voyage of Sir Thomas Button were about 160 adventurers’; the charter of July 1612 incorporated 288 persons; Hessel "
    "Gerritsz’s editions grew more hopeful while Button was away, the last hoping to hear of him only when he came home "
    "‘from East India or China and Japan’; the Buttons, though not originally Welsh, had long been seated in Wales and "
    "intermarried with many good Welsh families; G. Garrard to Strafford, 1 May 1634: ‘Sir Thomas Button died of a burning "
    "Fever quickly, much discontented that he lost his Imployment in the Irish Seas’; Christy calls Button Gwinnett, signer of "
    "the Declaration of Independence, a lineal descendant through the Buttons of Cotterell; Worlton now known as Duffryn "
    "House, in a richly timbered sheltered valley with a stream that once worked a mill, and a local story that the ghost of "
    "Sir Thomas in full uniform sits astride a cask in the wine cellar; a portrait in Cardiff Town Hall said by G. T. Clark to "
    "have been painted over as Mr Justice Hardinge; the portrait at Coedriglan Park, St Nicholas, owned by Mr G. M. Traherne, "
    "34 by 39 inches, chestnut-brown hair, white ruff, dark gorget, embroidered doublet, green velvet breeches, left hand on a "
    "globe, a ship in full sail in one corner, with the motto ‘Non mihi sed Patriae’, judged by George Scharf of the National "
    "Portrait Gallery to be admirably painted and of Button’s date; sailed about mid-April 1612 victualled for eighteen "
    "months, with Gibbons, a relative, and Hawkridge, a friend; Captain John Ingram commanded Hudson’s old ship the "
    "Discovery; at Digges Island he set up a pinnace and lost five men; Cary’s Swans Nest; reached the western shore at about "
    "60° 40′ and named it Hopes Checked; the bay was long called Button’s Bay; Purchas noticed that he found the variation "
    "of the compass to rise and fall ‘in admirable proportion, as if the true Magneticall Pole might be discovered’; the "
    "voyage practically completed the discovery of the coast of Hudson Bay; the journals were kept back, Purchas solicited "
    "his notes and received ‘gentle entertainment and kind promises’.",
    "Purchas: aeth yr Anturwyr ymlaen â’r gwaith mewn modd mwy brenhinol dan arweiniad morwr teilwng, gwas i’r Tywysog Harri, "
    "y Capten Thomas Button; bu farw Harri Tywysog Cymru cyn i Button ddod "
    "adref; hunangofiant Phineas Pett mewn llawysgrif, Ionawr 1612: aeth gyda’r Capten Thomas Button i ddewis llong i’r "
    "fordaith i’r gogledd-orllewin; cyfarwyddiadau’r Tywysog: hyderai na ddychwelai heb naill ai newyddion da am dramwyfa neu "
    "sicrwydd digonol nad oedd modd; Foxe: tua 160 o anturwyr ym mordaith Syr Thomas Button; corfforodd siarter Gorffennaf "
    "1612 288 o bobl; aeth argraffiadau Hessel Gerritsz yn fwy gobeithiol tra oedd Button i ffwrdd, a’r olaf yn disgwyl clywed "
    "amdano dim ond pan ddôi adref o India’r Dwyrain neu o Tsieina a Japan; roedd y Buttoniaid, er nad Cymry o’r dechrau, "
    "wedi hen ymsefydlu yng Nghymru ac wedi priodi i lawer o deuluoedd da Cymreig; G. Garrard at Strafford, 1 Mai 1634: bu "
    "farw Syr Thomas Button o dwymyn losg yn sydyn, yn anfodlon iawn iddo golli ei swydd ym moroedd Iwerddon; geilw Christy "
    "Button Gwinnett, un o lofnodwyr y Datganiad Annibyniaeth, yn ddisgynnydd uniongyrchol drwy Buttoniaid Cotrel; gelwir "
    "Worlton yn awr yn Dduffryn, mewn cwm cysgodol coediog â nant a weithiai felin gynt, a chwedl leol fod ysbryd Syr Thomas "
    "mewn lifrai llawn yn eistedd ar gasgen yn y seler win; portread yn Neuadd y Dref Caerdydd y dywedodd G. T. Clark iddo "
    "gael ei ail-baentio fel y Barnwr Hardinge; y portread ym Mharc Coedriglan, Sain Nicolas, eiddo Mr G. M. Traherne, 34 wrth "
    "39 modfedd, gwallt castan, coler grych wen, gorget tywyll, dwbled wedi’i frodio, llodrau melfed gwyrdd, ei law chwith ar "
    "glôb, llong dan hwyliau mewn un gornel, a’r arwyddair ‘Non mihi sed Patriae’, a farnwyd gan George Scharf o’r Oriel "
    "Portreadau Genedlaethol yn waith da iawn ac o oes Button; hwyliodd tua chanol Ebrill 1612 â bwyd am ddeunaw mis, gyda "
    "Gibbons, perthynas, a Hawkridge, cyfaill; y Capten John Ingram yn llywio hen long Hudson, y Discovery; yn Ynys Digges "
    "cododd binas a cholli pump o ddynion; Cary’s Swans Nest; cyrhaeddodd y lan orllewinol tua 60° 40′ a’i henwi’n Hopes "
    "Checked; gelwid y bae am amser hir yn Fae Button; sylwodd Purchas iddo gael amrywiad y cwmpawd yn codi ac yn disgyn mewn "
    "cyfartaledd rhyfeddol, fel pe gellid darganfod y gwir Begwn Magnetig; i bob pwrpas cwblhaodd y fordaith ddarganfod "
    "arfordir Bae Hudson; cadwyd y dyddlyfrau’n ôl, gofynnodd Purchas am ei nodiadau a chael croeso caredig ac addewidion "
    "caredig."),
   _CHR)

_c("tg3011b-christy-board", ("Christy, 1894", "Christy, 1894"), _CHRT + ", Introduction, pp. c–ci", _CHRBY,
   ("At Port Nelson, 8 to 20 August 1631, Luke Foxe found extensive relics of Button’s wintering twenty years before, "
    "including an inscribed cross, and as he was leaving half of an inscribed board, headed with the royal arms and ‘I.R.’ "
    "and the Prince of Wales’s feathers and ‘H.P.’, recording that this coast of New Wales was discovered and possession taken, "
    "with the words ‘Button . Gentleman’ and ‘erected on the S[…] of July … 1613’; on the other side: ‘[To this P]orte, I "
    "came the 27th of August, 1612 … where I wintered the [before] written time, and then, by reason o[f wants] and sickness "
    "amongst my Company, [I was] forst to leave my owen Ship, [and with the Pinnas to] procecute my discovery … Per me Thomas "
    "Button, Gentleman.’ Christy fills the gaps in square brackets.",
    "Ym Mhorth Nelson, 8 i 20 Awst 1631, cafodd Luke Foxe olion helaeth o aeafu Button ugain mlynedd ynghynt, gan gynnwys croes "
    "ag arysgrif, ac wrth ymadael hanner bwrdd ag arysgrif, a’r arfau brenhinol ac ‘I.R.’ a phlu Tywysog Cymru ac ‘H.P.’ ar ei "
    "ben, yn cofnodi i’r arfordir hwn o New Wales gael ei ddarganfod a’i feddiannu, gyda’r geiriau ‘Button . Gentleman’ a’i "
    "godi ym mis Gorffennaf 1613; ar yr ochr arall: daeth i’r porthladd hwn ar 27 Awst 1612, gaeafodd yno, ac oherwydd prinder "
    "a salwch ymhlith ei gwmni fe’i gorfodwyd i adael ei long ei hun a dilyn ei ddarganfod â’r pinas; ‘Per me Thomas Button, "
    "Gentleman.’ Mae Christy’n llenwi’r bylchau mewn bachau sgwâr."),
   _CHR)

_c("tg3011b-christy-letter", ("Christy, 1894", "Christy, 1894"), _CHRT + ", Introduction, pp. lxiv–lxviii", _CHRBY,
   ("Button to Lord Dorchester, ‘From my house att Cardiffe, this 16th of Februarye 1629[-30]’ (State Papers Domestic, "
    "Charles I, vol. clxi, no. 10): the Secretary’s letter of 14 January with a copy of Luke Foxe’s petition came ‘by the way "
    "of Bristoll’ and reached him only on 14 February at six in the evening; next day he looked over ‘my Journall and those "
    "notes and papers that long have laine by me, wch I thought would never have bin made use on’; he gives ‘not only my "
    "opinion, but under corection my knowledge, gotten by the sharpest experience’; whoever leads it ‘must not looke backe for "
    "feare of the dainger of either unknowne coastes, hideouse storms, dark and long continewed mistes, to lye amonge and all "
    "ways to see more landes and Hands of Ice than he can see of sea’; ‘wee live not in the adge to fynde that they are the "
    "most pfitt wch makes the most gloriose shewe’; he would be loath any man living should undertake it sooner than "
    "himself, ‘weare my yeares sutable to such an undertaking’; the course is to go straight to the cape of Nottingham Island "
    "and follow the set of the tide there; he will bring up his journal himself ‘but to noe other hands’.",
    "Button at yr Arglwydd Dorchester, o’i dŷ yng Nghaerdydd, 16 Chwefror 1629[-30] (State Papers Domestic, Siarl I, cyf. clxi, "
    "rhif 10): daeth llythyr yr Ysgrifennydd ar 14 Ionawr, gyda chopi o ddeiseb Luke Foxe, drwy Fryste a’i gyrraedd dim ond ar "
    "14 Chwefror am chwech yr hwyr; drannoeth edrychodd dros ei ddyddlyfr a’r nodiadau a’r papurau a fu’n gorwedd ganddo ers "
    "tro, na feddyliodd y byddai neb byth yn eu defnyddio; rhydd nid yn unig ei farn ond ei wybodaeth, a enillwyd drwy’r "
    "profiad llymaf; rhaid i bwy bynnag a’i harweinia beidio ag edrych yn ôl rhag ofn peryglon arfordiroedd anhysbys, stormydd "
    "erchyll, niwloedd tywyll a hir, a gweld mwy o diroedd ac ynysoedd o iâ nag o fôr; nid ydym yn byw mewn oes lle mai’r "
    "rhai sy’n gwneud y sioe fwyaf gogoneddus yw’r rhai mwyaf cymwys; byddai’n gas ganddo i neb byw ymgymryd â’r gwaith o’i "
    "flaen, pe bai ei flynyddoedd yn gweddu; y cwrs yw mynd yn syth i benrhyn Ynys Nottingham a dilyn cyfeiriad y llanw yno; "
    "deuai â’i ddyddlyfr i fyny ei hun, ond i ddim dwylo eraill."),
   _CHR)

ADD["person:thomas-button"] = dict(
    en=[
        "## A Servant of Prince Henry",
        "Behind the voyage of 1612 stood a young prince. Henry, Prince of Wales, the eldest son of King James, took a real "
        "interest in the search for a way round the north of America, and the writer Samuel Purchas, who collected the "
        "voyages of his day, said that the adventurers now pursued the search ‘in more royall fashion’, under ‘a worthy "
        "sea-man, seruant to Prince Henry, Captaine Thomas Button’.[[cite:tg3011b-christy-intro]]",
        "The preparations had begun by January 1612. In that month, as the shipwright Phineas Pett wrote in his own life, "
        "he went with Captain Thomas Button ‘to make choice of a Shipp for ye nor west passage’, a journey on which Button "
        "was to be employed by the appointment of the Prince. The letter of instructions that Henry signed for him in April "
        "showed how high the hopes were: ‘We assure ourself by God’s Grace you will not returne, without either the good "
        "newes of a passage, or sufficient assurance of an impossibility.’[[cite:tg3011b-christy-intro]]",
        "The prince never heard the news. Henry died on 6 November 1612, at the age of eighteen, while Button was "
        "wintering on the far side of Hudson Bay. Many in Britain grieved for him, and none had more reason than the captain "
        "who had sailed in his name.[[cite:tg3011b-wabbey-henry]][[cite:tg3011b-christy-intro]]",
        "## The Hopes of the Adventurers",
        "Money as well as royal favour went with him. Luke Foxe, who wrote the history of these voyages, counted about a "
        "hundred and sixty adventurers who had put money into Button’s expedition, and when the company of the merchants "
        "discoverers of the North-West Passage was given its charter, three months after he sailed, it named 288 members. "
        "Many of them believed that Hudson had already found the way, and that Button had only to sail through it.[[cite:tg3011b-christy-intro]]",
        "In Amsterdam the geographer Hessel Gerritsz printed the news of the voyage again and again while Button was away, "
        "and each edition was more hopeful than the last. In the final one he wrote that, since nothing had been heard of the "
        "ships, they had perhaps passed right through, and that no word would come until they reached home from the East "
        "Indies, or from China and Japan.[[cite:tg3011b-christy-intro]]",
        "## Across the Bay",
        "Button sailed from London in the middle of April 1612, with two ships stocked with food for eighteen months. He "
        "commanded the Resolution himself; Captain John Ingram had Hudson’s old ship, the Discovery. With him went his "
        "relative William Gibbons and his friend William Hawkridge, both of whom later led voyages of their own, Abacuk "
        "Pricket, and Robert Bylot, who had sailed with Hudson.[[cite:tg3011b-christy-intro]]",
        "At Digges Island, at the western end of the strait, he put together a pinnace that he had carried out in pieces, and "
        "there five of his men were killed. Then he struck out westward, across waters no European ship had crossed, and "
        "came to land at about sixty degrees and forty minutes north. He named the spot Hopes Checked, because there his hope "
        "of sailing straight on into the western ocean was stopped. He was the first to cross the bay from east to west and "
        "to find its western shore, and for many years after the great bay was known on the maps as Button’s Bay.[[cite:tg3011b-christy-intro]]",
        "His voyage did something else, which the scholars of the time noticed. As he sailed east and west, he found that the "
        "variation of the compass, the angle between magnetic north and true north, rose and fell ‘in admirable proportion, "
        "as if the true Magneticall Pole might be discovered’, as Purchas put it. It was one of the first clear signs that the "
        "compass followed a pattern that could one day lead to the magnetic pole itself.[[cite:tg3011b-christy-intro]]",
        "## The Board at Port Nelson",
        "Before he left the Nelson in 1613 Button set up a cross and a wooden board, and nearly twenty years later, in August "
        "1631, Luke Foxe sailed into the same river and found them. He found the remains of Button’s winter camp, an inscribed "
        "cross, and, just as he was leaving, half of the board itself, which he carried away on his ship.[[cite:tg3011b-christy-board]]",
        "The board was headed with the royal arms and the letters I.R., for King James, and with the Prince of Wales’s "
        "feathers and the letters H.P., for Prince Henry. Its front recorded that this coast of New Wales had been discovered "
        "and possession taken, with Button’s name and the year 1613. On the back he had written his own short account, which "
        "the editor of 1894 completed where the board was broken:[[cite:tg3011b-christy-board]]",
        "‘To this Porte, I came the 27th of August, 1612, by foul weather, where I wintered the before written time, and "
        "then, by reason of wants and sickness amongst my Company, I was forst to leave my owen Ship, and with the Pinnas to "
        "procecute my discovery for the North West the day and yeare aforesaid. Per me Thomas Button, Gentleman.’[[cite:tg3011b-christy-board]]",
        "No other words of his from the voyage itself have come down to us. His journals were taken from his captains when "
        "they came home and kept back, and Purchas, who begged him for his notes, received only ‘gentle entertainment and "
        "kind promises’ before Button was called away to his duties at sea.[[cite:tg3011b-christy-intro]]",
        "## A Letter from Cardiff",
        "!! cast-cardiff-castle",
        "In the winter of 1629 a new voyage was being planned, and the king wanted the opinion of the man who had been there. "
        "The Secretary of State, Lord Dorchester, wrote to Button on 14 January, but the letter came round by way of Bristol, "
        "and reached him only on 14 February at six in the evening. He answered two days later, ‘From my house att Cardiffe’.[[cite:tg3011b-christy-letter]]",
        "The next morning, he wrote, he had taken out ‘my Journall and those notes and papers that long have laine by me, "
        "which I thought would never have bin made use on’. He offered not only his opinion but his knowledge, ‘gotten by the "
        "sharpest experience’, and he warned what the leader of such a voyage must face: unknown coasts, hideous storms, "
        "‘dark and long continewed mistes’, and the sight of ‘more landes and Ilands of Ice than he can see of sea’.[[cite:tg3011b-christy-letter]]",
        "He was no longer young, and he knew it. Were his years suited to such an undertaking, he wrote, he would be loath for "
        "any man living to go before him. He set out the course to follow, straight to Nottingham Island and then by the set "
        "of the tide, and he promised to bring his journal to London himself, ‘but to noe other hands’.[[cite:tg3011b-christy-letter]]",
        "## His Last Years and His Portrait",
        "In his last years Button was drawn into quarrels with the Admiralty. He cleared himself easily of the charges brought "
        "against him, but he died a poorer man than his service deserved, in April 1634. A letter of the following month says "
        "that he died quickly of a ‘burning Fever’, sorry to the end to have lost his command in the Irish seas.[[cite:tg3011b-christy-intro]]",
        "!! anci-tinkinswood",
        "The family’s old house at Worleton was known by the 1890s as Duffryn, in a sheltered, wooded valley in the parish of "
        "St Nicholas, with a stream that once turned a mill. The people of the neighbourhood said that the ghost of Sir "
        "Thomas, armed and in full uniform, sat astride a cask in the wine cellar, and that no thief dared go near it.[[cite:tg3011b-christy-intro]]",
        "Not far away, at Coedriglan Park in the same parish, hung the portrait that the Hakluyt Society chose for its book. "
        "It shows a man with chestnut-brown hair and a pleasant face, in a white ruff and an embroidered doublet, his left hand "
        "on a globe, with a ship in full sail painted in the corner. The keeper of the National Portrait Gallery judged it "
        "admirably painted and of Button’s own day. Beneath it runs the motto Non mihi sed Patriae, ‘Not for myself, but for "
        "my country’, a fitting word for the seaman of the Vale of Glamorgan who gave the name of Wales to the far shore of "
        "Hudson Bay.[[cite:tg3011b-christy-intro]]",
    ],
    cy=[
        "## Gwas i’r Tywysog Harri",
        "Y tu ôl i fordaith 1612 safai tywysog ifanc. Roedd gan Harri, Tywysog Cymru, mab hynaf y Brenin Iago, wir ddiddordeb "
        "yn y chwilio am ffordd o amgylch gogledd America, a dywedodd yr awdur Samuel Purchas, a gasglai fordeithiau ei oes, "
        "fod yr anturwyr yn awr yn dilyn y chwilio mewn modd mwy brenhinol, dan ‘a worthy sea-man, seruant to Prince Henry, "
        "Captaine Thomas Button’.[[cite:tg3011b-christy-intro]]",
        "Roedd y paratoadau wedi dechrau erbyn Ionawr 1612. Y mis hwnnw, fel yr ysgrifennodd y saer llongau Phineas Pett yn "
        "hanes ei fywyd, aeth gyda’r Capten Thomas Button i ddewis llong i’r dramwyfa i’r gogledd-orllewin, taith y câi Button "
        "ei gyflogi arni drwy benodiad y Tywysog. Dangosai’r llythyr cyfarwyddiadau a lofnododd Harri iddo ym mis Ebrill mor "
        "uchel oedd y gobeithion: hyderai, drwy ras Duw, na ddychwelai heb naill ai newyddion da am dramwyfa neu sicrwydd "
        "digonol nad oedd yn bosibl.[[cite:tg3011b-christy-intro]]",
        "Ni chlywodd y tywysog y newyddion. Bu farw Harri ar 6 Tachwedd 1612, yn ddeunaw oed, tra oedd Button yn "
        "gaeafu ar ochr bellaf Bae Hudson. Galarodd llawer ym Mhrydain amdano, ac nid oedd gan neb fwy o reswm na’r capten a "
        "hwyliodd yn ei enw.[[cite:tg3011b-wabbey-henry]][[cite:tg3011b-christy-intro]]",
        "## Gobeithion yr anturwyr",
        "Aeth arian yn ogystal â ffafr frenhinol gydag ef. Cyfrifodd Luke Foxe, a ysgrifennodd hanes y mordeithiau hyn, tua "
        "chant a thrigain o anturwyr a roesai arian yn ymgyrch Button, a phan gafodd cwmni marsiandwyr darganfyddwyr y "
        "Dramwyfa i’r Gogledd-orllewin ei siarter, dri mis wedi iddo hwylio, enwai 288 o aelodau. Credai llawer ohonynt fod "
        "Hudson eisoes wedi cael y ffordd, ac nad oedd ond angen i Button hwylio drwyddi.[[cite:tg3011b-christy-intro]]",
        "Yn Amsterdam argraffodd y daearyddwr Hessel Gerritsz hanes y fordaith dro ar ôl tro tra oedd Button i ffwrdd, a phob "
        "argraffiad yn fwy gobeithiol na’r un o’i flaen. Yn yr olaf ysgrifennodd, gan na chlywyd dim am y llongau, eu bod "
        "efallai wedi mynd drwodd, ac na ddôi gair nes iddynt gyrraedd adref o India’r Dwyrain, neu o Tsieina a Japan.[[cite:tg3011b-christy-intro]]",
        "## Ar draws y bae",
        "Hwyliodd Button o Lundain ganol Ebrill 1612, gyda dwy long â bwyd am ddeunaw mis. Ef ei hun oedd yn llywio’r "
        "Resolution; roedd gan y Capten John Ingram hen long Hudson, y Discovery. Gydag ef aeth ei berthynas William Gibbons "
        "a’i gyfaill William Hawkridge, a arweiniodd ill dau fordeithiau eu hunain wedyn, Abacuk Pricket, a Robert Bylot, a "
        "hwyliasai gyda Hudson.[[cite:tg3011b-christy-intro]]",
        "Yn Ynys Digges, ym mhen gorllewinol y culfor, cododd binas a gariasai allan yn ddarnau, ac yno lladdwyd pump o’i "
        "ddynion. Yna trodd tua’r gorllewin, ar draws dyfroedd na chroesasai yr un llong Ewropeaidd, a daeth i dir tua thrigain "
        "gradd a deugain munud i’r gogledd. Enwodd y man yn Hopes Checked, am mai yno y rhwystrwyd ei obaith o hwylio’n syth "
        "ymlaen i’r cefnfor gorllewinol. Ef oedd y cyntaf i groesi’r bae o’r dwyrain i’r gorllewin ac i gael ei lan orllewinol, "
        "ac am flynyddoedd lawer wedyn adwaenid y bae mawr ar y mapiau fel Bae Button.[[cite:tg3011b-christy-intro]]",
        "Gwnaeth ei fordaith rywbeth arall hefyd, a sylwodd ysgolheigion yr oes arno. Wrth iddo hwylio i’r dwyrain a’r "
        "gorllewin, cafodd fod amrywiad y cwmpawd, yr ongl rhwng y gogledd magnetig a’r gwir ogledd, yn codi ac yn disgyn mewn "
        "cyfartaledd rhyfeddol, fel pe gellid darganfod y gwir Begwn Magnetig, chwedl Purchas. Roedd yn un o’r arwyddion clir "
        "cyntaf fod y cwmpawd yn dilyn patrwm a allai ryw ddydd arwain at y pegwn magnetig ei hun.[[cite:tg3011b-christy-intro]]",
        "## Y bwrdd ym Mhorth Nelson",
        "Cyn gadael afon Nelson yn 1613 cododd Button groes a bwrdd pren, a bron ugain mlynedd yn ddiweddarach, ym mis Awst "
        "1631, hwyliodd Luke Foxe i’r un afon a’u cael. Cafodd olion gwersyll gaeaf Button, croes ag arysgrif arni, ac, ar yr "
        "union adeg yr oedd yn ymadael, hanner y bwrdd ei hun, a gariodd ymaith ar ei long.[[cite:tg3011b-christy-board]]",
        "Ar ben y bwrdd roedd yr arfau brenhinol a’r llythrennau I.R., dros y Brenin Iago, a phlu Tywysog Cymru a’r llythrennau "
        "H.P., dros y Tywysog Harri. Cofnodai ei flaen fod yr arfordir hwn o New Wales, Cymru Newydd, wedi’i ddarganfod a’i "
        "feddiannu, gydag enw Button a’r flwyddyn 1613. Ar y cefn ysgrifenasai ei hanes byr ei hun, a gwblhawyd gan olygydd 1894 "
        "lle’r oedd y bwrdd wedi torri:[[cite:tg3011b-christy-board]]",
        "‘I’r porthladd hwn y deuthum ar 27 Awst 1612, gan dywydd garw, lle y gaeafais yr amser a ysgrifennwyd uchod, ac yna, "
        "oherwydd prinder a salwch ymhlith fy nghwmni, fe’m gorfodwyd i adael fy llong fy hun, a dilyn fy narganfod â’r pinas "
        "tua’r Gogledd-orllewin ar y dydd a’r flwyddyn uchod. Per me Thomas Button, Gentleman.’[[cite:tg3011b-christy-board]]",
        "Ni ddaeth yr un gair arall o’i eiddo o’r fordaith ei hun i lawr atom. Cymerwyd y dyddlyfrau oddi ar ei gapteiniaid pan "
        "ddaethant adref a’u cadw’n ôl, a chafodd Purchas, a erfyniodd arno am ei nodiadau, ddim ond croeso caredig ac "
        "addewidion caredig cyn i Button gael ei alw ymaith at ei ddyletswyddau ar y môr.[[cite:tg3011b-christy-intro]]",
        "## Llythyr o Gaerdydd",
        "!! cast-cardiff-castle",
        "Yng ngaeaf 1629 roedd mordaith newydd yn cael ei chynllunio, ac roedd y brenin am gael barn y gŵr a fuasai yno. "
        "Ysgrifennodd yr Ysgrifennydd Gwladol, yr Arglwydd Dorchester, at Button ar 14 Ionawr, ond daeth y llythyr y ffordd "
        "hir drwy Fryste, a’i gyrraedd dim ond ar 14 Chwefror am chwech yr hwyr. Atebodd ddeuddydd yn ddiweddarach, o’i dŷ yng "
        "Nghaerdydd.[[cite:tg3011b-christy-letter]]",
        "Fore trannoeth, ysgrifennodd, roedd wedi tynnu allan ei ddyddlyfr a’r nodiadau a’r papurau a fu’n gorwedd ganddo ers "
        "tro, na feddyliodd y câi neb byth ddefnydd ohonynt. Cynigiodd nid yn unig ei farn ond ei wybodaeth, a enillwyd drwy’r "
        "profiad llymaf, a rhybuddiodd beth a wynebai arweinydd mordaith o’r fath: arfordiroedd anhysbys, stormydd erchyll, "
        "niwloedd tywyll a hir, a gweld mwy o diroedd ac ynysoedd o iâ nag o fôr.[[cite:tg3011b-christy-letter]]",
        "Nid oedd yn ifanc mwyach, a gwyddai hynny. Pe bai ei flynyddoedd yn gweddu i’r fath fenter, ysgrifennodd, byddai’n gas "
        "ganddo i neb byw fynd o’i flaen. Gosododd y cwrs i’w ddilyn, yn syth i Ynys Nottingham ac yna yn ôl cyfeiriad y llanw, "
        "ac addawodd ddod â’i ddyddlyfr i Lundain ei hun, ond i ddim dwylo eraill.[[cite:tg3011b-christy-letter]]",
        "## Ei flynyddoedd olaf a’i bortread",
        "Yn ei flynyddoedd olaf tynnwyd Button i gwerylon â’r Morlys. Cliriodd ei enw’n rhwydd o’r cyhuddiadau a ddygwyd yn ei "
        "erbyn, ond bu farw’n dlotach nag a haeddai ei wasanaeth, ym mis Ebrill 1634. Dywed llythyr o’r mis wedyn iddo farw’n "
        "sydyn o dwymyn losg, yn drist hyd y diwedd iddo golli ei arweiniad ym moroedd Iwerddon.[[cite:tg3011b-christy-intro]]",
        "!! anci-tinkinswood",
        "Erbyn y 1890au adwaenid hen dŷ’r teulu yn Worleton fel y Dyffryn, mewn cwm cysgodol, coediog ym mhlwyf Sain Nicolas, "
        "gyda nant a fu unwaith yn troi melin. Dywedai pobl yr ardal fod ysbryd Syr Thomas, yn arfog ac yn ei lifrai llawn, yn "
        "eistedd ar gasgen yn y seler win, ac na feiddiai yr un lleidr fynd yn agos ati.[[cite:tg3011b-christy-intro]]",
        "Heb fod ymhell, ym Mharc Coedriglan yn yr un plwyf, crogai’r portread a ddewisodd Cymdeithas Hakluyt i’w llyfr. Dengys "
        "ŵr â gwallt castan a wyneb dymunol, mewn coler grych wen a dwbled wedi’i frodio, ei law chwith ar glôb, a llong dan "
        "hwyliau llawn wedi’i phaentio yn y gornel. Barnodd ceidwad yr Oriel Portreadau Genedlaethol ei fod wedi’i baentio’n "
        "rhagorol ac o oes Button ei hun. Oddi tano mae’r arwyddair Non mihi sed Patriae, ‘Nid i mi ond i’m gwlad’, gair addas "
        "i forwr Bro Morgannwg a roddodd enw Cymru ar lan bellaf Bae Hudson.[[cite:tg3011b-christy-intro]]",
    ],
)

# ---------------------------------------------------------------- Evan Roberts
_SWR = "https://archive.org/download/storyofwelshrevi0000unse/storyofwelshrevi0000unse_djvu.txt"
_SWRT = "The Story of the Welsh Revival as Told by Eyewitnesses, together with a Sketch of Evan Roberts and His Message to the World"
_SWRBY = ("Arthur Goodrich, G. Campbell Morgan, W. T. Stead and others; Fleming H. Revell, New York, 1905",
          "Arthur Goodrich, G. Campbell Morgan, W. T. Stead ac eraill; Fleming H. Revell, Efrog Newydd, 1905")

_c("tg3011b-swr-message", ("Evan Roberts, 1905", "Evan Roberts, 1905"), _SWRT + ", pp. 5–6: ‘A Message to the World’, by Evan Roberts", _SWRBY,
   ("‘The Power of the revival in South Wales is not of men, but of God’; ‘There is no question of creed or of dogma in this "
    "movement’; ‘I have been asked concerning my methods. I have none. I never prepare the words I shall speak. I leave all "
    "that to Him. I am not the source of this revival. I am only one agent in what is growing to be a multitude’; ‘I wish no "
    "personal following, only the world for Christ’; some things said about the meetings and about him were untrue, but "
    "‘God’s truth has not been hurt by these misstatements’; the churches must learn ‘the great lesson of obedience to the "
    "voice of the Holy Spirit. Obedience! Obedience!! Obedience!!!’",
    "Nid o ddynion y mae nerth y diwygiad yn ne Cymru, ond o Dduw; nid oes dim cwestiwn o gredo nac athrawiaeth yn y mudiad; "
    "gofynnwyd iddo am ei ddulliau, ond nid oedd ganddo ddim; ni pharatoai byth y geiriau a lefarai, gan adael hynny i Dduw; "
    "nid ef oedd ffynhonnell y diwygiad, dim ond un cyfrwng yn yr hyn a oedd yn tyfu’n dyrfa; ni ddymunai ddim dilynwyr "
    "personol, dim ond y byd i Grist; dywedwyd pethau anwir am y cyfarfodydd ac amdano, ond ni niweidiwyd gwirionedd Duw "
    "ganddynt; rhaid i’r eglwysi ddysgu gwers fawr ufudd-dod i lais yr Ysbryd Glân: ufudd-dod, ufudd-dod, ufudd-dod."),
   _SWR)

_c("tg3011b-swr-goodrich", ("Goodrich, 1905", "Goodrich, 1905"), _SWRT + ", pp. 7–24: ‘The Story of the Welsh Revival’, by Arthur Goodrich", _SWRBY,
   ("The fire had run up and down the Garw Valley and the Rhondda; drinking places were emptying, as at Pontycymer; ‘Evan "
    "Roberts, the young Lougher lad of 26 years’; the home a fifteen minutes’ walk from Loughor station, in Gorseinon, a stone "
    "house with a garden, the melodeon beside which Evan and his brother Dan, now helping him, sang Welsh hymns from boyhood; "
    "his mother’s great faith; one of seven sons, three living; a woman in Loughor: ‘Evan Roberts, God bless him’; at about "
    "twelve he first went into the Mountain Colliery to help his injured father, paid a few shillings a week; then opened and "
    "shut the doors, then became a ‘knocker’; he learned shorthand and had a shorthand Bible; a union man, put out of work by "
    "a strike; apprenticed to his uncle’s smithy at Pontarddulais; on his knees a great light seemed to come to him; the "
    "Loughor minister: ‘you’re a preacher now’; he wrote religious verses in Welsh, some published and praised; prayer ‘means "
    "more to me than food’; asked where the money would come from: ‘Never mind about the money. Look above for the money. "
    "It’ll come’; within days Loughor shops closed early and the road was lined with people; in the meetings he slips in "
    "during a hymn and sits on the floor below the pulpit, paces up and down, laughs aloud, kneels at the rail; he speaks "
    "less than half an hour, entirely in Welsh; after a conversion ‘that greatest of Welsh hymns, Diolch Iddo’ is sung; ‘I "
    "have found what I believe to be the highest kind of Christianity’; ‘He is a Welshman, and proud of it. He loves his "
    "own language’; ministers of all denominations work with him; ‘We’ll change the world’; asked about London: ‘I shall go "
    "whenever the Spirit guides me, but I should rather work here now’; he leaves young converts and singers behind him so "
    "the work continues.",
    "Roedd y tân wedi rhedeg i fyny ac i lawr Cwm Garw a’r Rhondda; roedd tafarnau’n gwagio, fel ym Mhont-y-cymer; Evan Roberts, "
    "llanc 26 oed o Gasllwchwr; y cartref chwarter awr o gerdded o orsaf Casllwchwr, yng Ngorseinon, tŷ carreg â gardd, a’r "
    "melodiwm y canai Evan a’i frawd Dan, sydd yn awr yn ei helpu, emynau Cymraeg wrtho ers yn blant; ffydd fawr ei fam; un o "
    "saith mab, tri’n fyw; gwraig yng Nghasllwchwr: ‘Evan Roberts, Duw a’i bendithio’; tua deuddeg oed aeth gyntaf i Lofa’r "
    "Mountain i helpu ei dad a anafwyd, am ychydig sylltau’r wythnos; yna agor a chau’r drysau, yna’n ‘gnociwr’; dysgodd "
    "law-fer ac roedd ganddo Feibl llaw-fer; aelod o’r undeb, a daflwyd allan o waith gan streic; prentis yn efail ei ewythr ym "
    "Mhontarddulais; ar ei liniau daeth goleuni mawr iddo; gweinidog Casllwchwr: ‘rwyt ti’n bregethwr yn awr’; ysgrifennodd "
    "benillion crefyddol yn Gymraeg, a chyhoeddwyd a chanmolwyd rhai; golygai gweddi fwy iddo na bwyd; o ofyn o ble y dôi’r "
    "arian: ‘Peidiwch â phoeni am yr arian. Edrychwch i fyny am yr arian. Fe ddaw’; o fewn dyddiau caeai siopau Casllwchwr yn "
    "gynnar a’r ffordd yn llawn pobl; yn y cyfarfodydd llithrai i mewn yn ystod emyn ac eistedd ar y llawr islaw’r pulpud, "
    "cerdded yn ôl ac ymlaen, chwerthin yn uchel, penlinio wrth y rheiliau; siaradai lai na hanner awr, yn gyfan gwbl yn "
    "Gymraeg; wedi tröedigaeth cenid ‘Diolch Iddo’, y fwyaf o emynau Cymru; roedd wedi cael yr hyn a gredai oedd y math uchaf "
    "o Gristnogaeth; roedd yn Gymro ac yn falch o hynny, ac yn caru ei iaith ei hun; gweinidogion o bob enwad yn gweithio "
    "gydag ef; ‘Fe newidiwn ni’r byd’; am Lundain: âi pan arweiniai’r Ysbryd ef, ond gwell ganddo weithio yma yn awr; gadawai "
    "ddychweledigion ifanc a chantorion ar ei ôl fel y parhâi’r gwaith."),
   _SWR)

_c("tg3011b-swr-stead", ("Stead, 1905", "Stead, 1905"), _SWRT + ", pp. 54–66: ‘Mr. Evan Roberts’ and ‘The Story of the Awakening’, by W. T. Stead", _SWRBY,
   ("Stead, editor of the Review of Reviews, attended three meetings at Mardy in the Rhondda on a Sunday, sat beside Evan "
    "Roberts on the platform and had tea with him; ‘simple and unaffected; absolutely free from any vanity or spiritual "
    "pride’; he spoke English with ease, but his hearers said only in Welsh did they hear the melody of his voice; ‘The "
    "movement is not of me … it is of God’; the Singing Sisters ‘go with me wherever I go’; asked if he would go to England: "
    "‘No. To North Wales next. They say North Wales is stony cold, but I believe the Holy Spirit will work there also’; the "
    "Revival began in Cardiganshire, with a girl at a meeting in a Cardigan village: ‘If no one else will, then I must say "
    "that I love the Lord Jesus Christ with all my heart’; the British Navy steams on Welsh coal, and Welsh religious "  # feelings-ok (quotation)
    "enthusiasm may give as compelling an impulse to the churches of the world; ‘the flame of Welsh religious enthusiasm as "
    "smokeless as its coal’, with no advertisements, brass bands, posters or tents; on Sunday night no note from the organ "
    "pipes; Mardy, a village of 5,000, where the miners taxed themselves to build an institute, hall, library and reading "
    "room, with a library of 2,000 books; three meetings of two and a half, two and a half and two hours; two-thirds of the "
    "congregation men and at least half young men; the fortnight’s services in Mardy had brought 500 conversions before Evan "
    "Roberts arrived; ‘a tall, graceful, good-looking young man of twenty-six, with a pleading eye and a most winsome smile’; "
    "‘a six-foot boy’; three-fourths of the meeting singing, no hymn-book used, no one gives out a hymn.",
    "Mynychodd Stead, golygydd y Review of Reviews, dri chyfarfod yn y Maerdy yn y Rhondda ar y Sul, eisteddodd wrth ochr Evan "
    "Roberts ar y llwyfan a chael te gydag ef; syml a diymhongar, yn gwbl rydd o falchder ysbrydol; siaradai Saesneg yn rhwydd, "
    "ond dywedai ei wrandawyr mai dim ond yn Gymraeg y clywent felodi ei lais; nid ohono ef y mudiad ond o Dduw; âi’r "
    "Chwiorydd Canu gydag ef i bobman; o ofyn a âi i Loegr: na, i’r Gogledd nesaf, er y dywedent fod y Gogledd yn oer fel "
    "carreg, credai y gweithiai’r Ysbryd Glân yno hefyd; dechreuodd y Diwygiad yng Ngheredigion, gyda merch mewn cyfarfod "
    "mewn pentref yn sir Aberteifi: os na wnâi neb arall, rhaid iddi hi ddweud ei bod yn caru’r Arglwydd Iesu Grist â’i holl "
    "galon; mae llynges Prydain yn rhedeg ar lo Cymru, a gallai brwdfrydedd crefyddol Cymru roi’r un ysgogiad i eglwysi’r "
    "byd; fflam brwdfrydedd crefyddol Cymru mor ddi-fwg â’i glo, heb hysbysebion, bandiau pres, posteri na phebyll; nos Sul "
    "dim nodyn o bibau’r organ; y Maerdy, pentref o 5,000, lle trethai’r glowyr eu hunain i godi sefydliad, neuadd, "
    "llyfrgell ac ystafell ddarllen, â llyfrgell o 2,000 o lyfrau; tri chyfarfod o ddwy awr a hanner, dwy awr a hanner a dwy "
    "awr; dwy ran o dair o’r gynulleidfa’n ddynion a hanner o leiaf yn ddynion ifanc; roedd pythefnos o oedfaon yn y Maerdy "
    "wedi dod â 500 o dröedigaethau cyn i Evan Roberts gyrraedd; gŵr ifanc tal, gosgeiddig, golygus chwech ar hugain oed, â "
    "llygad ymbilgar a gwên hyfryd; bachgen chwe throedfedd; tri chwarter y cyfarfod yn ganu, neb yn defnyddio llyfr emynau, "
    "neb yn cyhoeddi emyn."),
   _SWR)

ADD["person:evan-roberts"] = dict(
    en=[
        "## The House at Gorseinon",
        "An American writer, Arthur Goodrich, went to Loughor in the winter of the revival to find out where the young "
        "revivalist had come from. He found the family home a quarter of an hour’s walk from Loughor station, in the "
        "district called Gorseinon: a stone house on a side road, plastered and hidden by hedges, with a large garden behind "
        "and a view across the marsh to a colliery and the hills beyond.[[cite:tg3011b-swr-goodrich]]",
        "In the spotless living room stood the melodeon, beside which Evan and his brother Dan, who was now helping him in "
        "the work, had sung the stirring hymns of Wales since they were boys. Goodrich met their mother too, and came away "
        "convinced that Evan, and all south Wales with him, owed much to the light of her great faith.[[cite:tg3011b-swr-goodrich]]",
        "In Loughor, he wrote, no one could say a word against him, and no one remembered anything but good of him. A woman "
        "who showed Goodrich the way to the house summed it up in four words, ‘Evan Roberts, God bless him’, and by then, he "
        "said, the whole of south Wales was catching the phrase.[[cite:tg3011b-swr-goodrich]]",
        "## From the Door to the Smithy",
        "Goodrich heard the story of his early years from those who knew him. When the boy was about twelve, his father hurt "
        "his foot so badly that he could not work for four months, and the colliery asked whether he could come with one of "
        "his sons to run about for him. So Evan first went down the Mountain Colliery to help his father, paid a few "
        "shillings a week from his father’s pocket. Later he opened and shut the ventilation doors for the trams underground, "
        "and in time became a ‘knocker’.[[cite:tg3011b-swr-goodrich]]",
        "At night, unless there was a meeting at the chapel, he settled down to his books, and he spent his savings on more "
        "of them. He taught himself shorthand, and he owned what Goodrich had never seen before, a Bible written in shorthand. "
        "He was a union man in the colliery, and when a strike put him out of work he paid his uncle at Pontarddulais to take "
        "him on as an apprentice blacksmith, half thinking that he might one day work as a smith overseas and preach as a "
        "missionary.[[cite:tg3011b-swr-goodrich]]",
        "It was there, on his knees one night, that a great light seemed to come to him, with a new peace, and the decision "
        "was made. The minister at Loughor arranged for him to preach his first sermon on a Sunday evening, and afterwards "
        "told him: ‘You’re planning to go to school, and that is right. But you’re a preacher now.’ In those months he also "
        "wrote religious verses in Cymraeg, and some of them were published and praised. Prayer, he said one night as he rose "
        "from his knees for supper, ‘means more to me than food’.[[cite:tg3011b-swr-goodrich]]",
        "## Look Above for the Money",
        "When he left the school at Newcastle Emlyn to hold meetings at home, people in Loughor asked him where the money "
        "would come from. ‘Money!’ he cried, with the merry, boyish confidence that was part of his charm. ‘Never mind about "
        "the money. Look above for the money. It’ll come.’[[cite:tg3011b-swr-goodrich]]",
        "At first people came out of friendship or curiosity. He told them frankly that he had prepared nothing to say. But "
        "within a few days the shops of Loughor were closing early for the meetings, workmen hurried in late in their working "
        "clothes, the chapel was full, and the road outside was lined with people waiting to get in. Neighbouring churches "
        "asked him to come to them, and ministers who came to hear him went home with a new impulse in their hearts.[[cite:tg3011b-swr-goodrich]]",
        "## Inside a Meeting",
        "Goodrich described what he saw. Every seat was taken and the aisles were full, and the people were singing a "
        "swinging Welsh hymn. In the middle of a verse a tall, boyish young man slipped in almost unnoticed and sat down at "
        "the front, never in the high pulpit but on the floor below it, and joined the singing. Few realised that this was "
        "Evan Roberts.[[cite:tg3011b-swr-goodrich]]",
        "When the singing stopped he stepped out, his hands in his pockets and his eyes bright, and began to speak in short, "
        "quiet sentences, pacing up and down. Sometimes he laughed aloud, a joyous, confident laugh; a moment later he was on "
        "his knees at the rail, talking to the whole congregation as if it were one friend. He spoke for less than half an "
        "hour, all in Cymraeg, and those who knew the language said he had said nothing extraordinary. Yet even a stranger "
        "who understood not one word could feel the spirit of it.[[cite:tg3011b-swr-goodrich]]",
        "When someone in the gallery gave himself to Christ, Evan Roberts would stand up with his eyes shining, and the whole "
        "chapel would break into ‘Diolch Iddo’, the hymn of thanksgiving that, Goodrich wrote, was always sung after a "
        "conversion. Ministers of every denomination in Wales worked beside him, and he never asked which chapel anyone "
        "belonged to.[[cite:tg3011b-swr-goodrich]]",
        "‘I have found what I believe to be the highest kind of Christianity,’ he told Goodrich, arm in arm on the way to "
        "Sunday dinner. ‘I want to give my life, God helping me, to lead others, many others, to find it.’ Goodrich noticed "
        "something else about him: he was a Welshman and proud of it, and he loved his own language, laughing his boyish laugh "
        "at the American’s clumsy attempts to say the words he taught him. When Goodrich asked what he would do with a "
        "lifetime, if he could do so much in a few weeks, the answer came at once: ‘We’ll change the world.’[[cite:tg3011b-swr-goodrich]]",
        "## Mardy, and North Wales Next",
        "!! indu-rhondda",
        "The journalist W. T. Stead, editor of the Review of Reviews, went down to the Rhondda to see for himself. He spent "
        "a Sunday at Mardy, a mining village of five thousand people, where the miners had taxed themselves out of their own "
        "wages to build an institute and a library of two thousand books. He sat in three meetings, of two and a half hours, "
        "two and a half hours and two hours, and found that two-thirds of the congregation were men, and at least half of them "
        "young men.[[cite:tg3011b-swr-stead]]",
        "Before Evan Roberts arrived, the chapels of Mardy had already seen five hundred conversions in a fortnight, each "
        "chapel holding its own meetings. Stead noticed that no one used a hymn-book, no one gave out a hymn, and on the "
        "Sunday night the organ never sounded. The British Navy, he wrote, steamed on Welsh coal, and he found the flame of "
        "the revival ‘as smokeless as its coal’: no posters, no brass bands, no tents, and nothing put on for show.[[cite:tg3011b-swr-stead]]",
        "Stead sat beside Evan Roberts on the platform and had tea with him afterwards. He found him ‘simple and unaffected; "
        "absolutely free from any vanity or spiritual pride’, a tall, good-looking young man of twenty-six ‘with a pleading eye "
        "and a most winsome smile’. He spoke English easily, but his hearers told Stead that it was only in Cymraeg that they "
        "heard the music of his voice.[[cite:tg3011b-swr-stead]]",
        "Would he go to England? ‘No,’ he said. ‘To North Wales next. They say North Wales is stony cold, but I believe the "
        "Holy Spirit will work there also.’ The great open-air meeting at Rhosneigr the following summer showed how right he "
        "had been.[[cite:tg3011b-swr-stead]]",
        "## His Message to the World",
        "In the book in which these eyewitnesses told their story, Evan Roberts set down a message of his own. ‘The power of "
        "the revival in South Wales is not of men, but of God,’ he wrote. ‘There is no question of creed or of dogma in this "
        "movement.’[[cite:tg3011b-swr-message]]",
        "‘I have been asked concerning my methods. I have none. I never prepare the words I shall speak. I leave all that to "
        "Him. I am not the source of this revival. I am only one agent in what is growing to be a multitude.’ He wished, he "
        "said, for no personal following, ‘only the world for Christ’.[[cite:tg3011b-swr-message]]",
        "He knew that things had been written about him that were not true, but he did not complain: God’s truth, he said, "
        "had not been hurt by them. And he ended with the one word that had been his watchword from the first night at "
        "Loughor, repeated three times: ‘Obedience! Obedience!! Obedience!!!’[[cite:tg3011b-swr-message]]",
    ],
    cy=[
        "## Y tŷ yng Ngorseinon",
        "Aeth awdur o America, Arthur Goodrich, i Gasllwchwr yng ngaeaf y diwygiad i gael gwybod o ble y daethai’r diwygiwr "
        "ifanc. Cafodd gartref y teulu chwarter awr o gerdded o orsaf Casllwchwr, yn yr ardal a elwir Gorseinon: tŷ carreg ar "
        "ffordd fach, wedi’i blastro a’i guddio gan gloddiau, gyda gardd fawr y tu ôl a golwg dros y gors at lofa a’r bryniau "
        "y tu hwnt.[[cite:tg3011b-swr-goodrich]]",
        "Yn yr ystafell fyw ddi-fefl safai’r melodiwm, y canasai Evan a’i frawd Dan, a oedd yn awr yn ei helpu yn y gwaith, "
        "emynau cyffrous Cymru wrtho ers pan oeddynt yn fechgyn. Cyfarfu Goodrich â’u mam hefyd, a daeth oddi yno’n sicr fod "
        "Evan, a de Cymru i gyd gydag ef, yn ddyledus iawn i oleuni ei ffydd fawr hi.[[cite:tg3011b-swr-goodrich]]",
        "Yng Nghasllwchwr, ysgrifennodd, ni allai neb ddweud gair yn ei erbyn, ac ni chofiai neb ddim ond da amdano. Crynhodd "
        "gwraig a ddangosodd y ffordd i’r tŷ i Goodrich y cyfan mewn pedwar gair, ‘Evan Roberts, Duw a’i bendithio’, ac erbyn "
        "hynny, meddai, roedd de Cymru i gyd yn dal y dywediad.[[cite:tg3011b-swr-goodrich]]",
        "## O’r drws i’r efail",
        "Clywodd Goodrich hanes ei flynyddoedd cynnar gan y rhai a’i hadwaenai. Pan oedd y bachgen tua deuddeg oed, anafodd ei "
        "dad ei droed mor ddrwg fel na allai weithio am bedwar mis, a gofynnodd y lofa a allai ddod gydag un o’i feibion i redeg "
        "o gwmpas drosto. Felly yr aeth Evan gyntaf i lawr Glofa’r Mountain i helpu ei dad, am ychydig sylltau’r wythnos o boced "
        "ei dad. Wedyn bu’n agor a chau’r drysau awyr i’r dramiau dan ddaear, ac ymhen amser daeth yn ‘gnociwr’.[[cite:tg3011b-swr-goodrich]]",
        "Gyda’r nos, oni bai fod cyfarfod yn y capel, ymroddai i’w lyfrau, a gwariai ei gynilion ar ragor ohonynt. Dysgodd "
        "law-fer iddo’i hun, ac roedd ganddo’r hyn na welsai Goodrich erioed o’r blaen, Beibl mewn llaw-fer. Roedd yn aelod o’r "
        "undeb yn y lofa, a phan daflodd streic ef allan o waith talodd i’w ewythr ym Mhontarddulais i’w gymryd yn brentis gof, "
        "gan hanner feddwl y gallai ryw ddydd weithio’n of dramor a phregethu’n genhadwr.[[cite:tg3011b-swr-goodrich]]",
        "Yno, ar ei liniau un noson, y daeth goleuni mawr iddo, gyda thangnefedd newydd, a gwnaed y penderfyniad. Trefnodd "
        "gweinidog Casllwchwr iddo bregethu ei bregeth gyntaf ar nos Sul, ac wedyn dywedodd wrtho: ‘Rwyt ti’n bwriadu mynd i’r "
        "ysgol, ac mae hynny’n iawn. Ond rwyt ti’n bregethwr yn awr.’ Yn y misoedd hynny ysgrifennodd hefyd benillion crefyddol "
        "yn Gymraeg, a chyhoeddwyd a chanmolwyd rhai ohonynt. Golygai gweddi, meddai un noson wrth godi oddi ar ei liniau i "
        "gael swper, fwy iddo na bwyd.[[cite:tg3011b-swr-goodrich]]",
        "## Edrychwch i fyny am yr arian",
        "Pan adawodd yr ysgol yng Nghastellnewydd Emlyn i gynnal cyfarfodydd gartref, gofynnodd pobl Casllwchwr iddo o ble y "
        "dôi’r arian. ‘Arian!’ meddai, gyda’r hyder llon, bachgennaidd a oedd yn rhan o’i swyn. ‘Peidiwch â phoeni am yr arian. "
        "Edrychwch i fyny am yr arian. Fe ddaw.’[[cite:tg3011b-swr-goodrich]]",
        "Ar y dechrau deuai pobl o gyfeillgarwch neu chwilfrydedd. Dywedodd wrthynt yn blaen nad oedd wedi paratoi dim i’w "
        "ddweud. Ond o fewn ychydig ddyddiau roedd siopau Casllwchwr yn cau’n gynnar ar gyfer y cyfarfodydd, gweithwyr yn "
        "brysio i mewn yn hwyr yn eu dillad gwaith, y capel yn llawn, a’r ffordd y tu allan yn llawn pobl yn aros i fynd i mewn. "
        "Gofynnodd eglwysi cyfagos iddo ddod atynt, ac âi gweinidogion a ddaeth i’w wrando adref ag ysgogiad newydd yn eu "
        "calonnau.[[cite:tg3011b-swr-goodrich]]",
        "## Mewn cyfarfod",
        "Disgrifiodd Goodrich yr hyn a welodd. Roedd pob sedd yn llawn a’r eiliau’n orlawn, a’r bobl yn canu emyn Cymraeg "
        "cyffrous. Ar ganol pennill llithrodd gŵr ifanc tal, bachgennaidd i mewn bron heb i neb sylwi, ac eistedd yn y blaen, "
        "byth yn y pulpud uchel ond ar y llawr islaw iddo, ac ymuno yn y canu. Ychydig a sylweddolai mai Evan Roberts oedd "
        "hwn.[[cite:tg3011b-swr-goodrich]]",
        "Pan dawai’r canu camai allan, ei ddwylo yn ei bocedi a’i lygaid yn loyw, a dechrau siarad mewn brawddegau byr, tawel, "
        "gan gerdded yn ôl ac ymlaen. Weithiau chwarddai’n uchel, chwerthiniad llawen, hyderus; eiliad wedyn roedd ar ei liniau "
        "wrth y rheiliau, yn siarad â’r holl gynulleidfa fel pe bai’n un cyfaill. Siaradai am lai na hanner awr, i gyd yn "
        "Gymraeg, a dywedai’r rhai a wyddai’r iaith na ddywedasai ddim byd anghyffredin. Eto gallai hyd yn oed dieithryn na "
        "ddeallai’r un gair deimlo’i ysbryd.[[cite:tg3011b-swr-goodrich]]",
        "Pan roddai rhywun yn yr oriel ei hun i Grist, safai Evan Roberts â’i lygaid yn disgleirio, a thorrai’r capel i gyd i "
        "ganu ‘Diolch Iddo’, yr emyn diolch a genid bob amser, meddai Goodrich, ar ôl tröedigaeth. Gweithiai gweinidogion o "
        "bob enwad yng Nghymru wrth ei ochr, ac ni ofynnai byth i ba gapel y perthynai neb.[[cite:tg3011b-swr-goodrich]]",
        "‘Rwyf wedi cael yr hyn a gredaf yw’r math uchaf o Gristnogaeth,’ meddai wrth Goodrich, fraich ym mraich ar y ffordd i "
        "ginio dydd Sul. ‘Rwyf am roi fy mywyd, gyda help Duw, i arwain eraill, llawer o rai eraill, i’w gael.’ Sylwodd Goodrich "
        "ar rywbeth arall amdano: roedd yn Gymro ac yn falch o hynny, ac yn caru ei iaith ei hun, gan chwerthin ei chwerthiniad "
        "bachgennaidd am ymdrechion trwsgl yr Americanwr i ddweud y geiriau a ddysgai iddo. Pan ofynnodd Goodrich beth a wnâi "
        "mewn oes, os gallai wneud cymaint mewn ychydig wythnosau, daeth yr ateb ar unwaith: ‘Fe newidiwn ni’r byd.’[[cite:tg3011b-swr-goodrich]]",
        "## Y Maerdy, a’r Gogledd nesaf",
        "!! indu-rhondda",
        "Aeth y newyddiadurwr W. T. Stead, golygydd y Review of Reviews, i lawr i’r Rhondda i weld drosto’i hun. Treuliodd Sul "
        "yn y Maerdy, pentref glofaol o bum mil o bobl, lle’r oedd y glowyr wedi trethu eu hunain o’u cyflogau i godi sefydliad "
        "a llyfrgell o ddwy fil o lyfrau. Eisteddodd mewn tri chyfarfod, o ddwy awr a hanner, dwy awr a hanner a dwy awr, a "
        "chael bod dwy ran o dair o’r gynulleidfa’n ddynion, a hanner o leiaf ohonynt yn ddynion ifanc.[[cite:tg3011b-swr-stead]]",
        "Cyn i Evan Roberts gyrraedd, roedd capeli’r Maerdy eisoes wedi gweld pum cant o dröedigaethau mewn pythefnos, a phob "
        "capel yn cynnal ei gyfarfodydd ei hun. Sylwodd Stead nad oedd neb yn defnyddio llyfr emynau, nad oedd neb yn cyhoeddi "
        "emyn, ac na chanodd yr organ o gwbl nos Sul. Rhedai llynges Prydain ar lo Cymru, ysgrifennodd, a chafodd fflam y "
        "diwygiad mor ddi-fwg â’i glo: dim posteri, dim bandiau pres, dim pebyll, a dim wedi’i drefnu i’w ddangos.[[cite:tg3011b-swr-stead]]",
        "Eisteddodd Stead wrth ochr Evan Roberts ar y llwyfan a chael te gydag ef wedyn. Cafodd ef yn syml a diymhongar, yn "
        "gwbl rydd o bob balchder ysbrydol, gŵr ifanc tal, golygus chwech ar hugain oed, â llygad ymbilgar a gwên hyfryd. "
        "Siaradai Saesneg yn rhwydd, ond dywedodd ei wrandawyr wrth Stead mai dim ond yn Gymraeg y clywent gerddoriaeth ei "
        "lais.[[cite:tg3011b-swr-stead]]",
        "A âi i Loegr? ‘Na,’ meddai. ‘I’r Gogledd nesaf. Maen nhw’n dweud bod y Gogledd yn oer fel carreg, ond rwy’n credu y "
        "bydd yr Ysbryd Glân yn gweithio yno hefyd.’ Dangosodd y cyfarfod mawr yn yr awyr agored yn Rhosneigr yr haf wedyn mor "
        "iawn oedd ef.[[cite:tg3011b-swr-stead]]",
        "## Ei neges i’r byd",
        "Yn y llyfr lle’r adroddodd y llygad-dystion hyn eu stori, gosododd Evan Roberts neges o’i eiddo ei hun. ‘Nid o ddynion "
        "y mae nerth y diwygiad yn ne Cymru, ond o Dduw,’ ysgrifennodd. ‘Nid oes dim cwestiwn o gredo nac athrawiaeth yn y "
        "mudiad hwn.’[[cite:tg3011b-swr-message]]",
        "‘Gofynnwyd i mi am fy nulliau. Nid oes gennyf ddim. Ni fyddaf byth yn paratoi’r geiriau a lefaraf. Rwy’n gadael hynny i "
        "gyd iddo Ef. Nid fi yw ffynhonnell y diwygiad hwn. Dim ond un cyfrwng ydwyf yn yr hyn sy’n tyfu’n dyrfa.’ Ni ddymunai, "
        "meddai, ddim dilynwyr personol, ‘dim ond y byd i Grist’.[[cite:tg3011b-swr-message]]",
        "Gwyddai fod pethau wedi’u hysgrifennu amdano nad oeddynt yn wir, ond ni chwynodd: ni niweidiwyd gwirionedd Duw "
        "ganddynt, meddai. A gorffennodd â’r un gair a fu’n arwyddair iddo o’r noson gyntaf yng Nghasllwchwr, wedi’i ailadrodd "
        "deirgwaith: ‘Ufudd-dod! Ufudd-dod!! Ufudd-dod!!!’[[cite:tg3011b-swr-message]]",
    ],
)

# ---------------------------------------------------------------- Sir Robert Jones
_WAT = "https://archive.org/download/b29976947/b29976947_djvu.txt"
_WATT = "The Life of Sir Robert Jones"
_WATBY = ("Frederick Watson, Hodder and Stoughton, London, 1934 (Wellcome Library copy, Internet Archive)",
          "Frederick Watson, Hodder and Stoughton, Llundain, 1934 (copi Llyfrgell Wellcome, Internet Archive)")

_c("tg3011b-watson-family", ("Watson, 1934", "Watson, 1934"), _WATT + ", chapters 1–2 (pp. 15–44)", _WATBY,
   ("Sketches of a Tour in Wales (1839) praised ‘the enterprising Mr. Robert Jones’, architect and builder at Rhyl, the "
    "surgeon’s grandfather; Rhyl then a charming fishing village; the grandfather a leading man of the district and an elder "
    "in the Welsh Calvinistic Methodist Church, married in 1824 to Eleanor Humphreys of Rhuddlan; he sent his only son to "
    "Fairfield College, Manchester, to become an architect, but at nineteen the son fell in love with Mary Hughes of "
    "Rhuddlan and married her in Liverpool on 26 September 1856, and would not go into the business; their son Robert born "
    "28 June 1857; the family went to London when he was five and lived in Nelson Square on the Surrey side, a place for "
    "journalists near Fleet Street, the father working for a publishing house; at Nelson Street Hugh Owen Thomas would quote "
    "an old Welsh hymn, freely translated ‘Not for fear of any pain / Nor yet for any prize’; on Sunday mornings a long "
    "queue of the very poor, cripples on crutches, sick babies under their mothers’ shawls, waited for free advice and "
    "treatment, Thomas’s Sunday observance; the young Robert Jones visited John Bright, who was pleased the Welsh people were "
    "starting a National Society in Liverpool, spoke feelingly of the hardship of the quarrymen of Llanddulas and Llanberis, "
    "‘the Welsh are an enduring — a too enduring people’, and was reading a work on eminent Welsh preachers.",
    "Canmolai Sketches of a Tour in Wales (1839) ‘the enterprising Mr. Robert Jones’, pensaer ac adeiladydd yn y Rhyl, taid y "
    "llawfeddyg; y Rhyl yn bentref pysgota hyfryd bryd hynny; y taid yn un o wŷr blaenllaw’r ardal ac yn flaenor gyda’r "
    "Methodistiaid Calfinaidd, wedi priodi yn 1824 ag Eleanor Humphreys o Ruddlan; anfonodd ei unig fab i Goleg Fairfield, "
    "Manceinion, i fod yn bensaer, ond yn bedair ar bymtheg syrthiodd y mab mewn cariad â Mary Hughes o Ruddlan a’i phriodi yn "
    "Lerpwl ar 26 Medi 1856, ac ni âi i’r busnes; eu mab Robert, ganed 28 Mehefin 1857; aeth y teulu i Lundain pan oedd yn bump "
    "a byw yn Nelson Square ar ochr Surrey, lle i newyddiadurwyr ger Fleet Street, a’r tad yn gweithio i dŷ cyhoeddi; yn "
    "Nelson Street dyfynnai Hugh Owen Thomas hen emyn Cymraeg, a gyfieithwyd yn rhydd ‘Not for fear of any pain / Nor yet for "
    "any prize’; ar fore Sul arhosai rhes hir o’r tlodion, cloffion ar faglau, babanod sâl dan siolau eu mamau, am gyngor a "
    "thriniaeth am ddim, sef cadw’r Sul yn null Thomas; ymwelodd y Robert Jones ifanc â John Bright, a oedd yn falch fod y "
    "Cymry’n cychwyn Cymdeithas Genedlaethol yn Lerpwl, a soniodd yn deimladwy am galedi chwarelwyr Llanddulas a Llanberis, "
    "fod y Cymry’n bobl ddioddefus, rhy ddioddefus, ac a oedd yn darllen llyfr ar bregethwyr enwog Cymru."),
   _WAT)

_c("tg3011b-watson-wales", ("Watson, 1934", "Watson, 1934"), _WATT + ", chapters on Baschurch, the war, the national scheme and the last years", _WATBY,
   ("The free Sunday morning clinics at Nelson Street, where nearly 7,000 poor cases were seen by Robert Jones every year; to "
    "Welsh students in 1928: ‘I worked for many years in my younger days amongst the children of the poor … the children "
    "could be found dotted about Liverpool in courts and alleys lying outside their houses on improvised couches made of "
    "soap boxes’; as a Welshman and adopted son of Liverpool: ‘we in Wales have also done our share … we have handed to her "
    "the best that is in us, and that is the gift of music’; ‘a citizen of Liverpool by extraction … a kind of spiritual "
    "wisdom tooth’; on his knighthood Professor Phillips presented him for the D.Sc. at the University College of North "
    "Wales: ‘What worthier cause could any knight … have inscribed on his banner than that of the paralysed child and the "
    "crippled soldier?’; the University of Wales gave its honorary degree ‘as an evidence that your untiring efforts … are "
    "recognised by your fellow-countrymen’; the North Wales branch of the B.M.A.: ‘We admire his skill, industry, experience "
    "and charity, and love him for his personal goodness’; his mother, then eighty-seven: ‘My Darling Bob … Dear boy, how "
    "proud I am of you’; the national scheme: clinics in local centres, farmers’ carts and motors arriving on market days "
    "with children, an experiment that took place in the Welsh hills and Shropshire valleys; England and Wales to be mapped "
    "into districts a hundred miles or less across, each with an open-air orthopaedic hospital in the country, huts rather "
    "than elaborate buildings, and the hospitals ‘centres of play, of handicrafts’; Bodynfoel near Llanfechain, "
    "Montgomeryshire, his rest in the last ten years of his life, about fifteen miles from the Oswestry hospital, with rough "
    "shooting, riding, local agricultural shows and eisteddfods, where the Cripples’ Journal was planned and published "
    "between 1924 and 1930; for fifty years he crossed the Mersey for the mountains of Wales; Agnes Hunt recalled him leaving "
    "his patients if a crippled Welsh village boy took a turn for the worse; his car so well known it had precedence on the "
    "cargo boats; no hamlet in North Wales that did not reverence his name; he had driven by dog-cart to operate in barns, on "
    "kitchen tables and in low-ceilinged cottages; ‘it was from Wales he set out at the end of the journey’.",
    "Y clinigau rhad ar fore Sul yn Nelson Street, lle gwelai Robert Jones bron 7,000 o achosion tlawd bob blwyddyn; wrth "
    "fyfyrwyr o Gymru yn 1928: bu’n gweithio am flynyddoedd yn ei ieuenctid ymhlith plant y tlodion, a cheid y plant ar "
    "wasgar am Lerpwl mewn cyrtiau a lonydd yn gorwedd y tu allan i’w tai ar welyau dros dro o focsys sebon; fel Cymro a mab "
    "mabwysiedig i Lerpwl: gwnaethom ninnau yng Nghymru ein rhan hefyd, gan roi iddi’r gorau sydd ynom, sef dawn cerddoriaeth; "
    "yn ddinesydd Lerpwl drwy echdyniad, rhyw fath o ddant doethineb ysbrydol; wedi ei urddo’n farchog cyflwynodd yr Athro "
    "Phillips ef am radd D.Sc. yng Ngholeg Prifysgol Gogledd Cymru: pa achos teilyngach a allai unrhyw farchog fod wedi’i "
    "ysgrifennu ar ei faner na’r plentyn wedi’i barlysu a’r milwr cloff?; rhoes Prifysgol Cymru ei gradd er anrhydedd yn "
    "arwydd fod ei gyd-wladwyr yn cydnabod ei ymdrechion diflino; cangen Gogledd Cymru’r B.M.A.: edmygwn ei fedr, ei "
    "ddiwydrwydd, ei brofiad a’i elusen, a’i garu am ei ddaioni; ei fam, wyth deg saith oed: ‘My Darling Bob … Dear boy, how "
    "proud I am of you’; y cynllun cenedlaethol: clinigau mewn canolfannau lleol, troliau ffermwyr a moduron yn cyrraedd ar "
    "ddiwrnod marchnad gyda phlant, arbrawf a ddigwyddodd ym mryniau Cymru a dyffrynnoedd Swydd Amwythig; rhannu Cymru a "
    "Lloegr yn ddosbarthiadau can milltir neu lai ar eu traws, pob un ag ysbyty orthopedig awyr agored yn y wlad, cytiau "
    "yn hytrach nag adeiladau crand, a’r ysbytai’n ganolfannau chwarae a chrefftau; Bodynfoel ger Llanfechain, Sir Drefaldwyn, "
    "ei orffwys yn neng mlynedd olaf ei fywyd, tua phymtheg milltir o ysbyty Croesoswallt, gyda saethu, marchogaeth, sioeau "
    "amaethyddol lleol ac eisteddfodau, lle cynlluniwyd a chyhoeddwyd y Cripples’ Journal rhwng 1924 a 1930; am hanner "
    "canrif croesai’r Merswy am fynyddoedd Cymru; cofiai Agnes Hunt ef yn gadael ei gleifion pe trôi bachgen cloff o bentref "
    "yng Nghymru er gwaeth; ei gar mor adnabyddus fel y câi flaenoriaeth ar y llongau cargo; nid oedd pentref yng Ngogledd "
    "Cymru nad oedd yn parchu ei enw; gyrrasai mewn trap i lawfeddygu mewn ysguboriau, ar fyrddau cegin ac mewn bythynnod "
    "isel; ac o Gymru y cychwynnodd ar ddiwedd y daith."),
   _WAT)

ADD["person:robert-jones-surgeon"] = dict(
    en=[
        "## The Builder of Rhyl",
        "The surgeon’s own family had made its mark on the town where he was born. In 1839 a book called Sketches of a Tour "
        "in Wales praised ‘the enterprising Mr. Robert Jones’, an architect and builder whose work on the seafront at Rhyl "
        "stood as a landmark to sailors out at sea. He was the surgeon’s grandfather.[[cite:tg3011b-watson-family]]",
        "In those days, his biographer Frederick Watson wrote, Rhyl was still a charming fishing village, reached by mail "
        "coach or by the steam packet, with its face to the open sea and its back to the green hills of Flintshire. The elder "
        "Robert Jones was one of the leading men of the district and an elder of the Welsh Calvinistic Methodists. In 1824 he "
        "married Eleanor Humphreys of Rhuddlan.[[cite:tg3011b-watson-family]]",
        "!! place-rhuddlan",
        "He meant his only son to become an architect too, and sent him to Fairfield College in Manchester. But at nineteen "
        "the young man fell in love with Mary Hughes, also of Rhuddlan, married her in Liverpool on 26 September 1856, and "
        "chose his own road instead of the family business. Their son Robert was born the following June, and when the boy "
        "was five the young family took the train to London to seek their fortune.[[cite:tg3011b-watson-family]]",
        "They settled in Nelson Square, a quiet Georgian backwater on the Surrey side of the Thames, close to Fleet Street "
        "and much loved by journalists, and the father found work with a publishing house. So the boy from Rhyl spent ten "
        "years as a Londoner before he went north again, to his uncle in Liverpool.[[cite:tg3011b-watson-family]]",
        "## Sunday Mornings at Nelson Street",
        "The house at 11 Nelson Street, where he went at sixteen, kept its own kind of Sunday. If a stranger had walked down "
        "the street on a Sunday morning, Watson wrote, he would have seen a long queue of the very poor, people on crutches "
        "and sick babies wrapped in their mothers’ shawls, waiting patiently for free advice and treatment. It was Hugh Owen "
        "Thomas’s way of keeping the Sabbath, and not even the strictest minister could find fault with it.[[cite:tg3011b-watson-family]]",
        "Thomas worked through the nights writing his books by hand, and when his wife grieved that his work was not "
        "appreciated, he would answer that they must do their duty while they had time, and quote an old Welsh hymn, which "
        "she rendered: ‘Not for fear of any pain / Nor yet for any prize.’[[cite:tg3011b-watson-family]]",
        "Robert Jones carried that Sunday work on. In the years that followed, nearly seven thousand poor patients a year were "
        "seen at the free Sunday morning clinics in Nelson Street. Long afterwards, in 1928, he told a gathering of Welsh "
        "students what he remembered of those days: ‘the children could be found dotted about Liverpool in courts and alleys "
        "lying outside their houses on improvised couches made of soap boxes’. The soap boxes, Watson noted, were the first "
        "chapter in the open-air cure.[[cite:tg3011b-watson-wales]]",
        "## A Visit to John Bright",
        "As a young man in his twenties Robert Jones went to see the great Liberal statesman John Bright, whom he admired all "
        "his life, and he wrote down what passed. He had sent Bright an old book, the travels of a Welsh Quaker named Richard "
        "Davies, and Bright thanked him warmly for it.[[cite:tg3011b-watson-family]]",
        "The talk turned to Wales. Bright was pleased that the Welsh people were starting a National Society in Liverpool, and "
        "he spoke with feeling of the hardships of the quarrymen of Llanddulas and Llanberis. ‘The Welsh,’ he said, ‘are an "
        "enduring, a too enduring people.’ He told his young visitor that he was then reading a book on the great Welsh "
        "preachers.[[cite:tg3011b-watson-family]]",
        "Robert Jones never lost his own love of those preachers. Watson tells how, at an American university years later, he "
        "slipped away from the solemn company, took off his gown, and entertained the porter by talking of the great Welsh "
        "orators and imitating their hwyl.[[cite:tg3011b-watson-wales]]",
        "## Hospitals for the Hills",
        "The work he did with Agnes Hunt grew into a plan for the whole country. If crippled children could not come to the "
        "hospital soon enough, the hospital must go to them. Clinics were held in local centres, and on market days farmers’ "
        "carts and motors arrived with children to be examined.[[cite:tg3011b-watson-wales]]",
        "Watson thought it no accident that this new idea was first tried in the Welsh hills and the valleys of Shropshire "
        "rather than the slums of Liverpool. Robert Jones knew in what strange corners of the hills crippled children grew up, "
        "and he knew that the prettiest cottage could hide tuberculosis. All through his early years he had crossed the "
        "Mersey and set out for the mountains of Wales, and it had always been his dream to bring those children down from "
        "the hills to the hospital wards.[[cite:tg3011b-watson-wales]]",
        "The plan that grew from it was simple. England and Wales were to be mapped out into districts a hundred miles or less "
        "across, each with a fully equipped open-air orthopaedic hospital in the country at its centre and clinics scattered "
        "around it. The buildings need be no more than huts. What mattered was that the hospitals should be happy places, "
        "‘centres of play, of handicrafts’, where the children could grow in confidence as well as in strength.[[cite:tg3011b-watson-wales]]",
        "## Honoured in His Own Country",
        "When he was knighted, his own country honoured him too. Presenting him for the degree of Doctor of Science at the "
        "University College of North Wales, Professor Phillips recalled that the knights of old were sworn never to draw the "
        "sword except in a good cause, and asked: ‘What worthier cause could any knight of the most glorious days of chivalry "
        "have inscribed on his banner than that of the paralysed child and the crippled soldier?’[[cite:tg3011b-watson-wales]]",
        "The University of Wales offered its honorary degree as a sign that his efforts were ‘recognised by your "
        "fellow-countrymen’. His colleagues of the North Wales branch of the British Medical Association sent the warmest "
        "greeting of all: ‘We admire his skill, industry, experience and charity, and love him for his personal goodness.’[[cite:tg3011b-watson-wales]]",
        "And from his mother, Mary Hughes of Rhuddlan, then eighty-seven years old, came a letter that he kept: ‘My Darling "
        "Bob, Just a few lines to congratulate you on your great honour. My heart is too full to say much. Dear boy, how "
        "proud I am of you.’[[cite:tg3011b-watson-wales]]",
        "## A Welshman in Liverpool",
        "He loved Liverpool, and called himself a citizen of it ‘by extraction’, adding that it would take a very severe "
        "extraction to get him out again. Yet he never forgot where he came from. Speaking of all that the peoples of the "
        "world had given the city, he said: ‘And we in Wales have also done our share. In the rush and turmoil of modern "
        "life we have handed to her the best that is in us, and that is the gift of music. As a Welshman I rejoice that we "
        "have not come empty-handed.’[[cite:tg3011b-watson-wales]]",
        "## Bodynfoel",
        "For the last ten years of his life his place of rest was Bodynfoel, near Llanfechain in Montgomeryshire, the home of "
        "his daughter, in the heart of the Welsh hills and only about fifteen miles from the hospital at Oswestry. There he "
        "enjoyed rough shooting and riding, the local agricultural shows and the eisteddfodau. There too, between 1924 and "
        "1930, the Cripples’ Journal was planned and published, to carry his cause to the public.[[cite:tg3011b-watson-wales]]",
        "For fifty years, in fair weather and foul, he had crossed the Mersey for the mountains of Wales. Agnes Hunt remembered "
        "how he would leave his patients at a telephone call if a crippled Welsh village boy in his care had taken a turn for "
        "the worse. His car was so well known that it was given first place on the crowded cargo boats, and on many a winter "
        "night he sat warming his hands in the captain’s cabin.[[cite:tg3011b-watson-wales]]",
        "He had driven by dog-cart to operate in barns, on kitchen tables and in low-ceilinged cottages, and there was no "
        "hamlet in north Wales, his biographer wrote, that did not honour his name. It was to Wales that he had given so much "
        "of his life, and it was from Wales, from the house at Bodynfoel, that he set out at the end of the journey.[[cite:tg3011b-watson-wales]]",
    ],
    cy=[
        "## Adeiladydd y Rhyl",
        "Roedd teulu’r llawfeddyg ei hun wedi gadael ei ôl ar y dref lle’i ganed. Yn 1839 canmolai llyfr o’r enw Sketches of a "
        "Tour in Wales ‘the enterprising Mr. Robert Jones’, pensaer ac adeiladydd y safai ei waith ar lan y môr yn y Rhyl yn "
        "nod tir i forwyr allan ar y môr. Ef oedd taid y llawfeddyg.[[cite:tg3011b-watson-family]]",
        "Yn y dyddiau hynny, ysgrifennodd ei gofiannydd Frederick Watson, roedd y Rhyl yn dal yn bentref pysgota hyfryd, y "
        "cyrhaeddid ef gyda’r goets fawr neu’r llong stêm, a’i wyneb at y môr agored a’i gefn at fryniau gwyrdd Sir y Fflint. "
        "Roedd yr hynaf Robert Jones yn un o wŷr blaenllaw’r ardal ac yn flaenor gyda’r Methodistiaid Calfinaidd. Yn 1824 "
        "priododd Eleanor Humphreys o Ruddlan.[[cite:tg3011b-watson-family]]",
        "!! place-rhuddlan",
        "Bwriadai i’w unig fab fod yn bensaer hefyd, ac anfonodd ef i Goleg Fairfield ym Manceinion. Ond yn bedair ar bymtheg "
        "syrthiodd y llanc mewn cariad â Mary Hughes, hithau o Ruddlan, a’i phriodi yn Lerpwl ar 26 Medi 1856, a dewis ei "
        "ffordd ei hun yn lle busnes y teulu. Ganed eu mab Robert y Mehefin canlynol, a phan oedd y bachgen yn bump oed aeth y "
        "teulu ifanc ar y trên i Lundain i geisio’u ffortiwn.[[cite:tg3011b-watson-family]]",
        "Ymgartrefasant yn Nelson Square, cilfach Sioraidd dawel ar ochr Surrey i afon Tafwys, yn agos at Fleet Street ac yn "
        "hoff gan newyddiadurwyr, a chafodd y tad waith gyda thŷ cyhoeddi. Felly treuliodd y bachgen o’r Rhyl ddeng mlynedd yn "
        "Llundeiniwr cyn mynd i’r gogledd eto, at ei ewythr yn Lerpwl.[[cite:tg3011b-watson-family]]",
        "## Boreau Sul yn Nelson Street",
        "Cadwai’r tŷ yn 11 Nelson Street, lle’r aeth yn un ar bymtheg, ei fath ei hun o Sul. Pe bai dieithryn wedi cerdded i "
        "lawr y stryd ar fore Sul, ysgrifennodd Watson, byddai wedi gweld rhes hir o’r tlodion, pobl ar faglau a babanod sâl "
        "wedi’u lapio yn siolau eu mamau, yn aros yn amyneddgar am gyngor a thriniaeth am ddim. Dyna ffordd Hugh Owen Thomas o "
        "gadw’r Saboth, ac ni allai hyd yn oed y gweinidog mwyaf caeth weld bai arni.[[cite:tg3011b-watson-family]]",
        "Gweithiai Thomas drwy’r nosweithiau yn ysgrifennu ei lyfrau â llaw, a phan ofidiai ei wraig na werthfawrogid ei waith, "
        "atebai fod yn rhaid iddynt wneud eu dyletswydd tra bo amser, a dyfynnu hen emyn Cymraeg, a gyfieithodd hi: ‘Not for "
        "fear of any pain / Nor yet for any prize’, nid rhag ofn unrhyw boen, nac ychwaith am unrhyw wobr.[[cite:tg3011b-watson-family]]",
        "Parhaodd Robert Jones y gwaith Sul hwnnw. Yn y blynyddoedd a ddilynodd, gwelid bron saith mil o gleifion tlawd y "
        "flwyddyn yn y clinigau rhad ar fore Sul yn Nelson Street. Ymhell wedyn, yn 1928, dywedodd wrth gynulliad o fyfyrwyr o "
        "Gymru beth a gofiai am y dyddiau hynny: ceid y plant ar wasgar am Lerpwl mewn cyrtiau a lonydd, yn gorwedd y tu allan "
        "i’w tai ar welyau dros dro wedi’u gwneud o focsys sebon. Y bocsys sebon, nododd Watson, oedd pennod gyntaf y "
        "driniaeth awyr agored.[[cite:tg3011b-watson-wales]]",
        "## Ymweliad â John Bright",
        "Yn ŵr ifanc yn ei ugeiniau aeth Robert Jones i weld y gwladweinydd Rhyddfrydol mawr John Bright, a edmygai ar hyd ei "
        "oes, ac ysgrifennodd yr hyn a ddigwyddodd. Roedd wedi anfon hen lyfr at Bright, teithiau Crynwr o Gymro o’r enw "
        "Richard Davies, a diolchodd Bright yn gynnes iddo amdano.[[cite:tg3011b-watson-family]]",
        "Trodd y sgwrs at Gymru. Roedd Bright yn falch fod y Cymry’n cychwyn Cymdeithas Genedlaethol yn Lerpwl, a soniodd yn "
        "deimladwy am galedi chwarelwyr Llanddulas a Llanberis. ‘Mae’r Cymry,’ meddai, ‘yn bobl ddioddefus, yn rhy "
        "ddioddefus.’ Dywedodd wrth ei ymwelydd ifanc ei fod ar y pryd yn darllen llyfr ar bregethwyr mawr Cymru.[[cite:tg3011b-watson-family]]",
        "Ni chollodd Robert Jones erioed ei gariad ef ei hun at y pregethwyr hynny. Adrodda Watson sut, mewn prifysgol yn "
        "America flynyddoedd wedyn, y sleifiodd ymaith o’r cwmni difrifol, tynnu ei ŵn, a difyrru’r porthor drwy sôn am "
        "areithwyr mawr Cymru a dynwared eu hwyl.[[cite:tg3011b-watson-wales]]",
        "## Ysbytai i’r bryniau",
        "Tyfodd y gwaith a wnaeth gydag Agnes Hunt yn gynllun i’r wlad gyfan. Os na allai plant cloff ddod i’r ysbyty’n ddigon "
        "buan, rhaid i’r ysbyty fynd atynt hwy. Cynhelid clinigau mewn canolfannau lleol, ac ar ddiwrnod marchnad cyrhaeddai "
        "troliau ffermwyr a moduron gyda phlant i’w harchwilio.[[cite:tg3011b-watson-wales]]",
        "Credai Watson nad damwain oedd i’r syniad newydd hwn gael ei brofi gyntaf ym mryniau Cymru a dyffrynnoedd Swydd "
        "Amwythig yn hytrach nag yn slymiau Lerpwl. Gwyddai Robert Jones ym mha gorneli rhyfedd o’r bryniau y tyfai plant "
        "cloff, a gwyddai y gallai’r bwthyn tlysaf guddio’r diciâu. Drwy gydol ei flynyddoedd cynnar roedd wedi croesi’r "
        "Merswy a chychwyn am fynyddoedd Cymru, a’i freuddwyd erioed fu dod â’r plant hynny i lawr o’r bryniau i wardiau’r "
        "ysbyty.[[cite:tg3011b-watson-wales]]",
        "Roedd y cynllun a dyfodd ohono’n syml. Roedd Cymru a Lloegr i’w rhannu’n ddosbarthiadau can milltir neu lai ar eu "
        "traws, pob un ag ysbyty orthopedig awyr agored llawn offer yn y wlad yn ei ganol a chlinigau ar wasgar o’i amgylch. Nid "
        "oedd angen i’r adeiladau fod yn fwy na chytiau. Yr hyn oedd yn bwysig oedd bod yr ysbytai’n lleoedd hapus, yn "
        "ganolfannau chwarae a chrefftau, lle gallai’r plant dyfu mewn hyder yn ogystal â mewn nerth.[[cite:tg3011b-watson-wales]]",
        "## Anrhydedd yn ei wlad ei hun",
        "Pan urddwyd ef yn farchog, anrhydeddodd ei wlad ei hun ef hefyd. Wrth ei gyflwyno am radd Doethur mewn Gwyddoniaeth "
        "yng Ngholeg Prifysgol Gogledd Cymru, cofiodd yr Athro Phillips fod marchogion gynt wedi tyngu na thynnent gleddyf ond "
        "mewn achos da, a gofynnodd: pa achos teilyngach a allai unrhyw farchog yn nyddiau mwyaf gogoneddus sifalri fod wedi’i "
        "ysgrifennu ar ei faner na’r plentyn wedi’i barlysu a’r milwr cloff?[[cite:tg3011b-watson-wales]]",
        "Cynigiodd Prifysgol Cymru ei gradd er anrhydedd yn arwydd fod ei ymdrechion yn cael eu cydnabod gan ei gyd-wladwyr. "
        "Anfonodd ei gydweithwyr yng nghangen Gogledd Cymru Cymdeithas Feddygol Prydain y cyfarchiad cynhesaf oll: edmygwn ei "
        "fedr, ei ddiwydrwydd, ei brofiad a’i elusen, a’i garu am ei ddaioni personol.[[cite:tg3011b-watson-wales]]",
        "Ac oddi wrth Mary Hughes, ei fam, a oedd yn wyth deg saith oed erbyn hynny, daeth llythyr a gadwodd: ‘Fy annwyl Bob, "
        "Dim ond ychydig linellau i’th longyfarch ar dy anrhydedd fawr. Mae fy nghalon yn rhy lawn i ddweud llawer. Fachgen "
        "annwyl, mor falch ydw i ohonot.’[[cite:tg3011b-watson-wales]]",
        "## Cymro yn Lerpwl",
        "Carai Lerpwl, a galwai ei hun yn ddinesydd ohoni ‘drwy echdyniad’, gan ychwanegu y byddai’n cymryd echdyniad caled "
        "iawn i’w gael allan eto. Eto nid anghofiodd erioed o ble y daeth. Wrth sôn am yr hyn a roesai pobloedd y byd i’r "
        "ddinas, meddai: ‘A ninnau yng Nghymru, gwnaethom ein rhan hefyd. Yng nghanol rhuthr a chynnwrf bywyd heddiw rhoesom "
        "iddi’r gorau sydd ynom, sef dawn cerddoriaeth. Fel Cymro rwy’n llawenhau na ddaethom yn waglaw.’[[cite:tg3011b-watson-wales]]",
        "## Bodynfoel",
        "Am ddeng mlynedd olaf ei fywyd ei fan gorffwys oedd Bodynfoel, ger Llanfechain yn Sir Drefaldwyn, cartref ei ferch, yng "
        "nghanol bryniau Cymru a dim ond tua phymtheg milltir o’r ysbyty yng Nghroesoswallt. Yno mwynhâi saethu a marchogaeth, "
        "y sioeau amaethyddol lleol a’r eisteddfodau. Yno hefyd, rhwng 1924 a 1930, y cynlluniwyd ac y cyhoeddwyd y Cripples’ "
        "Journal, i ddwyn ei achos gerbron y cyhoedd.[[cite:tg3011b-watson-wales]]",
        "Am hanner canrif, ym mhob tywydd, roedd wedi croesi’r Merswy am fynyddoedd Cymru. Cofiai Agnes Hunt sut y gadawai ei "
        "gleifion ar alwad ffôn pe bai bachgen cloff o bentref yng Nghymru dan ei ofal wedi troi er gwaeth. Roedd ei gar mor "
        "adnabyddus fel y câi’r lle cyntaf ar y llongau cargo prysur, ac ar lawer noson aeaf eisteddai’n cynhesu ei ddwylo "
        "yng nghaban y capten.[[cite:tg3011b-watson-wales]]",
        "Roedd wedi gyrru mewn trap i lawfeddygu mewn ysguboriau, ar fyrddau cegin ac mewn bythynnod isel eu nenfwd, ac nid "
        "oedd pentref yng ngogledd Cymru, ysgrifennodd ei gofiannydd, nad oedd yn anrhydeddu ei enw. I Gymru y rhoesai gymaint "
        "o’i fywyd, ac o Gymru, o’r tŷ ym Modynfoel, y cychwynnodd ar ddiwedd y daith.[[cite:tg3011b-watson-wales]]",
    ],
)
