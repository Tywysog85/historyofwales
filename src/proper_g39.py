"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g39: src/event_long_today_b.py, src/event_long_tudor.py, src/event_long_tudor_b.py."""
CITES = {}

_EVANS = "https://archive.org/stream/cu31924028052441/cu31924028052441_djvu.txt"
_EVANS_BY = ("H. T. Evans, Wales and the Wars of the Roses, Cambridge University Press, 1915 (Internet Archive)",
             "H. T. Evans, Wales and the Wars of the Roses, Gwasg Prifysgol Caergrawnt, 1915 (Internet Archive)")

# ---------- Harri Tudur and Bosworth ----------
CITES["g39-evans-bosworth"] = dict(short=("Evans, Wales and the Wars of the Roses", "Evans, Wales and the Wars of the Roses"),
    t="Wales and the Wars of the Roses, chapter X: Henry, Earl of Richmond, and the March to Bosworth (pp. 218–227)",
    by=_EVANS_BY,
    note=("Henry sailed from the mouth of the Seine on 1 August 1485 with a few ships and about 2,000 men and reached Milford Haven on 7 August, landing at Dale on the northern shore of the entrance to the haven; he marched to Haverfordwest unopposed; Richard Griffith, ‘a man of high parentage’, joined him with reinforcements from Carmarthen, and Sir John Morgan came in with a few followers; Henry knew that his descent from Cadwaladr and the kings of old would win him support and that a fiery red dragon would fire enthusiasm, and the standard was offered at St Paul’s after the victory; the poets had prepared the people, Robin Ddu singing ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’; two days from Shrewsbury, about 12 or 13 August, near Newtown or Welshpool, he came to terms with Rhys ap Thomas, promising him the lieutenantship of Wales; Rhys had crossed mid Wales with ‘a great bande of soldiers’ under the black raven; the Ballad of the Lady Bessy says ‘Eight thousand spears brought he; Sir Rhys ap Thomas shall break the array’; in the thick of the fight Richard was slain, Henry was crowned on the battlefield, and Rhys was knighted there.",
          "Hwyliodd Harri o aber afon Seine ar 1 Awst 1485 gydag ychydig longau a thua 2,000 o wŷr a chyrraedd Aberdaugleddau ar 7 Awst, gan lanio yn Dale ar lan ogleddol mynedfa’r hafan; aeth i Hwlffordd heb wrthwynebiad; ymunodd Richard Griffith, ‘gŵr o dras uchel’, ag ef gydag atgyfnerthion o Gaerfyrddin, a daeth Syr John Morgan ag ychydig ddilynwyr; gwyddai Harri y byddai ei dras o Gadwaladr a’r hen frenhinoedd yn ennill cefnogaeth iddo ac y byddai draig goch danllyd yn tanio brwdfrydedd, ac offrymwyd y faner yn eglwys Sant Paul wedi’r fuddugoliaeth; roedd y beirdd wedi paratoi’r bobl, a chanodd Robin Ddu ‘Y mae hiraeth am Harri, / Y mae gobaith i’n hiaith ni’; ddeuddydd o’r Amwythig, tua 12 neu 13 Awst, yng nghyffiniau’r Drenewydd neu’r Trallwng, daeth i gytundeb â Rhys ap Thomas gan addo iddo raglawiaeth Cymru; roedd Rhys wedi croesi canolbarth Cymru gyda ‘mintai fawr o filwyr’ dan y gigfran ddu; dywed baled y Lady Bessy iddo ddod ag wyth mil o waywffyn ac y byddai’n torri rhengoedd y gelyn; lladdwyd Richard yng nghanol yr ymladd, coronwyd Harri ar faes y gad, ac urddwyd Rhys yn farchog yno."),
    url=_EVANS, lang="en")
CITES["g39-vergil-25"] = dict(short=("Polydore Vergil, Anglica Historia", "Polydore Vergil, Anglica Historia"),
    t="Anglica Historia (1555 version), book XXV",
    by=("Polydore Vergil, translated by Dana F. Sutton, The Philological Museum, University of Birmingham (archived copy)",
        "Polydore Vergil, cyfieithiad Dana F. Sutton, The Philological Museum, Prifysgol Birmingham (copi wedi’i archifo)"),
    note=("The Tudor historian’s account: Henry sailed from the mouth of the Seine on 1 August with only 2,000 soldiers, reached Wales at Milford on the seventh day, first occupied Dale, and at first light went to Haverfordwest, where he was received with great enthusiasm; Gryfyn, a man of high degree who had sided with Walter Herbert and Richard, came over to him with his small band, and John Morgan came the same day; on the road to Shrewsbury he met Rhys ap Thomas (‘Richard Thomas’) with a goodly number of soldiers, having promised two days before to make him Lord Lieutenant of Wales; at Bosworth a marsh lay between the armies; Richard was killed fighting in the thick of the fray; after the victory Henry’s soldiers acclaimed him king on a nearby hill, and Thomas Stanley set Richard’s crown on his head.",
          "Hanes yr hanesydd Tuduraidd: hwyliodd Harri o aber afon Seine ar 1 Awst gyda dim ond 2,000 o filwyr, cyrraedd Cymru yn Aberdaugleddau ar y seithfed dydd, meddiannu Dale yn gyntaf, ac ar doriad gwawr mynd i Hwlffordd, lle cafodd groeso brwd; daeth Gryfyn, gŵr o dras uchel a fu o blaid Walter Herbert a Richard, drosodd ato gyda’i fintai fechan, a daeth John Morgan yr un dydd; ar y ffordd i’r Amwythig cyfarfu â Rhys ap Thomas (‘Richard Thomas’) gyda llu da o filwyr, wedi addo ddeuddydd ynghynt ei wneud yn Arglwydd Raglaw Cymru; ym Mosworth roedd cors rhwng y byddinoedd; lladdwyd Richard yn ymladd yng nghanol y frwydr; wedi’r fuddugoliaeth cyhoeddodd milwyr Harri ef yn frenin ar fryn gerllaw, a gosododd Thomas Stanley goron Richard ar ei ben."),
    url="https://web.archive.org/web/20161220064739/http://www.philological.bham.ac.uk/polverg/25eng.html", lang="en")
CITES["g39-bosworth-centre"] = dict(short=("Bosworth Battlefield Heritage Centre", "Canolfan Treftadaeth Maes Brwydr Bosworth"),
    t="Site History: The Battle of Bosworth 1485",
    by=("Bosworth Battlefield Heritage Centre, Leicestershire County Council (archived 2021)", "Canolfan Treftadaeth Maes Brwydr Bosworth, Cyngor Sir Caerlŷr (archifwyd 2021)"),
    note=("On 22 August 1485 Henry Tudor brought a small rebel army against the much larger royal army of Richard III; writers of the time mention a marsh between the armies; Richard led a mounted charge to try to kill Henry, was surrounded, lost his horse in the marsh and was cut down ‘in the thickest press of his foes’; his crown was picked up and given to the Stanleys, who crowned Henry at Stoke Golding straight after the battle; the Battlefields Trust survey found the battle was fought about a mile south-west of Ambion Hill.",
          "Ar 22 Awst 1485 daeth Harri Tudur â byddin wrthryfelgar fechan yn erbyn byddin frenhinol lawer mwy Richard III; mae ysgrifenwyr y cyfnod yn sôn am gors rhwng y byddinoedd; arweiniodd Richard ruthr ar gefn ceffyl i geisio lladd Harri, cafodd ei amgylchynu, collodd ei geffyl yn y gors a’i dorri i lawr yng nghanol ei elynion; codwyd ei goron a’i rhoi i’r Stanleys, a goronodd Harri yn Stoke Golding yn syth wedi’r frwydr; dangosodd arolwg y Battlefields Trust i’r frwydr gael ei hymladd tua milltir i’r de-orllewin o Ambion Hill."),
    url="https://web.archive.org/web/20210308130200/https://www.bosworthbattlefield.org.uk/site-history/", lang="en")
CITES["g39-guardian-bosworth"] = dict(short=("The Guardian", "The Guardian"),
    t="Battle of Bosworth: dig finally pins down long disputed site",
    by=("The Guardian, 28 October 2009", "The Guardian, 28 Hydref 2009"),
    note=("The Battlefields Trust survey, led by Glenn Foard, placed the battle between Dadlington, Shenton, Upton and Stoke Golding; Crown Hill was renamed from Garbrodys Hill some time after 1485, and Foard said the finds suggest that the Crown Hill story, that Henry VII placed the crown on his head there, is probably right.",
          "Gosododd arolwg y Battlefields Trust, dan arweiniad Glenn Foard, y frwydr rhwng Dadlington, Shenton, Upton a Stoke Golding; ailenwyd Garbrodys Hill yn Crown Hill rywbryd wedi 1485, a dywedodd Foard fod y darganfyddiadau’n awgrymu bod stori Crown Hill, i Harri VII osod y goron ar ei ben yno, yn debyg o fod yn wir."),
    url="https://www.theguardian.com/science/2009/oct/28/battle-bosworth-dig-leicestershire", lang="en")

# ---------- Prince Arthur ----------
CITES["g39-bacon-h7"] = dict(short=("Bacon, History of King Henry VII", "Bacon, History of King Henry VII"),
    t="Bacon’s History of the Reign of King Henry VII",
    by=("Francis Bacon (1622), edited with notes by J. Rawson Lumby, Cambridge University Press, 1885 (Internet Archive)",
        "Francis Bacon (1622), golygwyd gyda nodiadau gan J. Rawson Lumby, Gwasg Prifysgol Caergrawnt, 1885 (Internet Archive)"),
    note=("In September 1486 the queen bore her first son, ‘whom the King, in honour of the British race, of which himself was, named Arthur, according to the name of that ancient worthy King of the Britains’; Catherine of Aragon was married to Prince Arthur in St Paul’s on 14 November 1501, the prince being about fifteen; a few months later, in the beginning of April, he died at Ludlow Castle, ‘where he was sent to keep his resiance and court, as Prince of Wales’.",
          "Ym Medi 1486 ganwyd mab cyntaf y frenhines, ‘a alwodd y Brenin, er anrhydedd i hil y Brythoniaid, yr oedd ef ei hun ohoni, yn Arthur, ar ôl enw’r hen frenin teilwng hwnnw ar y Brythoniaid’; priodwyd Catrin o Aragon â’r Tywysog Arthur yn eglwys Sant Paul ar 14 Tachwedd 1501, a’r tywysog tua phymtheg oed; ychydig fisoedd wedyn, ddechrau Ebrill, bu farw yng nghastell Llwydlo, ‘lle’i hanfonwyd i gadw ei breswyl a’i lys, yn Dywysog Cymru’."),
    url="https://archive.org/stream/baconshistoryre00lumbgoog/baconshistoryre00lumbgoog_djvu.txt", lang="en")
CITES["g39-worcester-arthur"] = dict(short=("Worcester Cathedral", "Eglwys Gadeiriol Caerwrangon"),
    t="Prince Arthur Tudor, 1486–1502",
    by=("Worcester Cathedral", "Eglwys Gadeiriol Caerwrangon"),
    note=("Arthur was the eldest son of Henry VII and Elizabeth of York; his birth in 1486 was a sign of hope and unity for a country worn down by the Wars of the Roses; he and Catherine of Aragon began their married life at Ludlow Castle, and after a few months both fell dangerously ill with the ‘sweating sickness’; Catherine recovered, but Arthur died in 1502, aged only fifteen; he was buried in Worcester Cathedral, where his chantry, to the right of the high altar near the tomb of King John, still stands.",
          "Arthur oedd mab hynaf Harri VII ac Elisabeth o Efrog; roedd ei eni yn 1486 yn arwydd o obaith ac undod i wlad a ddrylliwyd gan Ryfeloedd y Rhosynnau; dechreuodd ef a Chatrin o Aragon eu bywyd priodasol yng nghastell Llwydlo, ac wedi ychydig fisoedd aeth y ddau’n ddifrifol wael o’r ‘chwyschwys’; gwellodd Catrin, ond bu farw Arthur yn 1502, yn ddim ond pymtheg oed; fe’i claddwyd yn Eglwys Gadeiriol Caerwrangon, lle mae ei siantri, i’r dde o’r allor fawr ger beddrod y Brenin John, yn dal i sefyll."),
    url="https://www.worcestercathedral.org.uk/heritage/people-of-interest/prince-arthur", lang="en")
CITES["g39-cms-griffith"] = dict(short=("Church Monuments Society", "Church Monuments Society"),
    t="Griffith ap Rhys – An important Welsh knight in early Tudor times",
    by=("Vanda Bartoszuk, Worcester Cathedral Library, Church Monuments Society, monument of the month, January 2020", "Vanda Bartoszuk, Llyfrgell Eglwys Gadeiriol Caerwrangon, Church Monuments Society, Ionawr 2020"),
    note=("When Prince Arthur was sent to live at Ludlow Castle in 1492, aged six, Sir Rhys ap Thomas was appointed his guardian; Rhys’s son Griffith became a close friend of the prince, served as his Master of the Horse, was made a Knight of the Bath at the wedding festivities and went back to Ludlow with Arthur and his bride; when Arthur’s body was taken to Worcester in 1502 Griffith rode at the head of the procession with the prince’s banner.",
          "Pan anfonwyd y Tywysog Arthur i fyw yng nghastell Llwydlo yn 1492, yn chwech oed, penodwyd Syr Rhys ap Thomas yn warcheidwad iddo; daeth Gruffudd, mab Rhys, yn gyfaill agos i’r tywysog, gwasanaethodd fel ei Feistr y Meirch, fe’i gwnaed yn Farchog y Baddon yn nathliadau’r briodas ac aeth yn ôl i Lwydlo gydag Arthur a’i briodferch; pan aed â chorff Arthur i Gaerwrangon yn 1502 marchogodd Gruffudd ar flaen yr orymdaith gyda baner y tywysog."),
    url="https://churchmonumentssociety.org/monument-of-the-month/griffith-ap-rhys-an-important-welsh-knight-in-early-tudor-times", lang="en")
CITES["g39-artnews-arthur"] = dict(short=("The Art Newspaper", "The Art Newspaper"),
    t="The re-enactment of Prince Arthur’s 1502 obsequies",
    by=("Donald Lee, The Art Newspaper, 31 May 2002", "Donald Lee, The Art Newspaper, 31 Mai 2002"),
    note=("Prince Arthur (1486–1502), first son of Henry VII and Elizabeth of York, was married in 1501 in St Paul’s Cathedral to Catherine of Aragon; the newly-weds took up residence in Ludlow Castle, but the prince fell ill with ‘the sweating sickness’ and died on 2 April 1502; the procession from Ludlow to Worcester took a week.",
          "Priodwyd y Tywysog Arthur (1486–1502), mab cyntaf Harri VII ac Elisabeth o Efrog, yn 1501 yn Eglwys Gadeiriol Sant Paul â Chatrin o Aragon; aeth y pâr i fyw i gastell Llwydlo, ond cafodd y tywysog ‘y chwyschwys’ a bu farw ar 2 Ebrill 1502; cymerodd yr orymdaith o Lwydlo i Gaerwrangon wythnos."),
    url="https://www.theartnewspaper.com/2002/06/01/the-re-enactment-of-prince-arthurs-1502-obsequies-directed-by-a-vanda-expert-and-the-gladiator-props-man", lang="en")

# ---------- Richard Amerike ----------
CITES["g39-bbc-namingamerica"] = dict(short=("BBC History", "BBC History"),
    t="The Naming of America",
    by=("Peter Macdonald, BBC History (archived), last updated 29 March 2011", "Peter Macdonald, BBC History (wedi’i archifo), diweddarwyd 29 Mawrth 2011"),
    note=("Richard ap Meryk, ‘in Welsh, Richard, son of Meryk’, descended from the earls of Gwent, was born in 1445; in 1495 Cabot came to Bristol and was introduced to a group of businessmen led by ‘an Anglicised Welshman by the name of Amerike’; Amerike became an important and wealthy man, and by 1497 was sheriff of Bristol and, for the third time, the King’s Customs Officer for the port, having held the office in 1486 and 1490; he gave more money than anyone else towards building Cabot’s ship, the Matthew, and oaks from his family estate were floated down the Wye to Chepstow and on to Bristol for it.",
          "Ganed Richard ap Meryk, ‘yn Gymraeg, Richard fab Meryk’, o dras ieirll Gwent, yn 1445; yn 1495 daeth Cabot i Fryste a’i gyflwyno i griw o fasnachwyr dan arweiniad ‘Cymro Seisnigedig o’r enw Amerike’; daeth Amerike yn ŵr pwysig a chyfoethog, ac erbyn 1497 roedd yn siryf Bryste ac, am y trydydd tro, yn Swyddog Tollau’r Brenin yn y porthladd, wedi dal y swydd yn 1486 ac 1490; rhoddodd fwy o arian na neb arall at adeiladu llong Cabot, y Matthew, a nofiwyd derw o stad ei deulu i lawr afon Gwy i Gas-gwent ac ymlaen i Fryste ar ei chyfer."),
    url="https://www.bbc.co.uk/history/british/tudors/americaname_01.shtml", lang="en")
CITES["g39-bbc-amerike2002"] = dict(short=("BBC Bristol", "BBC Bryste"),
    t="Was America named after Bristol Custom’s Officer Richard Amerike?",
    by=("BBC Bristol, 2002", "BBC Bryste, 2002"),
    note=("Rodney Broome’s book Amerike: The Briton Who Gave America its Name argues that the continent was named not after Amerigo Vespucci, ‘as previously thought’, but after Richard Amerike, the sponsor of John Cabot’s voyage, a wealthy Welsh landowner and merchant who was made King’s Customs Officer in 1486.",
          "Mae llyfr Rodney Broome, Amerike: The Briton Who Gave America its Name, yn dadlau i’r cyfandir gael ei enwi nid ar ôl Amerigo Vespucci, ‘fel y tybid o’r blaen’, ond ar ôl Richard Amerike, noddwr mordaith John Cabot, tirfeddiannwr a masnachwr Cymreig cyfoethog a wnaed yn Swyddog Tollau’r Brenin yn 1486."),
    url="https://www.bbc.co.uk/bristol/content/features/2002/04/29/amerike.shtml", lang="en")

# ---------- Carew ----------
CITES["g39-cadw-carew"] = dict(short=("Cadw: Carew Castle", "Cadw: Castell Caeriw"),
    t="Carew Castle (listed building 5937, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("About 1480 Sir Edmund Carew passed the castle to Sir Rhys ap Thomas, who, greatly enriched for his support of the future Henry VII, began to develop it on lines more palatial than military: he radically remodelled the Great Hall and built the Lesser Hall and the Dining Room in the east block, and there he staged the Great Tournament of 1507, ‘the most magnificent entertainment in the history of Wales’.",
          "Tua 1480 trosglwyddodd Syr Edmund Carew y castell i Syr Rhys ap Thomas, a ddechreuodd, wedi’i gyfoethogi’n fawr am gefnogi’r darpar Harri VII, ei ddatblygu’n fwy fel plas nag fel amddiffynfa: ail-luniodd y Neuadd Fawr yn llwyr ac adeiladu’r Neuadd Lai a’r Ystafell Fwyta yn y bloc dwyreiniol, ac yno y cynhaliodd Dwrnamaint Mawr 1507, ‘y wledd fwyaf godidog yn hanes Cymru’."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5937", lang="en")

CITES["g39-jesus-welsh"] = dict(short=("Jesus College, Oxford", "Coleg Iesu, Rhydychen"), t="Jesus College Oxford: The Welsh College",
    by=("Jesus College, Oxford, college history pages, 2000–2008 (Internet Archive copy)", "Coleg Iesu, Rhydychen, tudalennau hanes y coleg, 2000–2008 (copi’r Internet Archive)"),
    note=("The college’s own history page: Jesus is best called the ‘major Welsh college’ at Oxford; between 1571 and 1915 an almost unbroken line of 24 Principals came from Wales or were of Welsh descent, broken only by Francis Howell in 1657–1660; by 1600 the students were almost all Welsh; the Jesus Professorship of Celtic has been based in the college from its start, and its first Professor (1877–1915) was Sir John Rhys, Principal from 1895 to 1915.",
          "Tudalen hanes y coleg ei hun: Coleg Iesu yw ‘prif goleg Cymreig’ Rhydychen; rhwng 1571 a 1915 daeth olyniaeth bron yn ddi-dor o 24 o Brifathrawon o Gymru neu o dras Gymreig, ac eithrio Francis Howell yn 1657–1660; erbyn 1600 Cymry oedd bron y cyfan o’r myfyrwyr; bu Cadair Geltaidd Iesu yn y coleg o’r cychwyn, a’i Hathro cyntaf (1877–1915) oedd Syr John Rhys, Prifathro o 1895 hyd 1915."),
    url="https://web.archive.org/web/20080715163303/http://www.jesus.ox.ac.uk/history/welsh.php", lang="en")

CITES["g39-visitwales-pembs"] = dict(short=("Visit Wales", "Croeso Cymru"), t="Exploring the Pembrokeshire Coast National Park",
    by=("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
    note=("Calls Pembrokeshire Coast ‘Britain’s only coastal national park’; it became a national park in 1952, the first in the UK made up entirely of wild, maritime landscapes; the Pembrokeshire Coast Path, a National Trail of 186 miles, formally opened in 1970 and is now part of the 870-mile Wales Coast Path.",
          "Geilw Arfordir Penfro yn ‘unig barc cenedlaethol arfordirol Prydain’; daeth yn barc cenedlaethol yn 1952, y cyntaf yn y Deyrnas Unedig a oedd yn dirwedd forol wyllt i gyd; agorwyd Llwybr Arfordir Penfro, Llwybr Cenedlaethol 186 milltir o hyd, yn ffurfiol yn 1970, ac mae bellach yn rhan o Lwybr Arfordir Cymru, 870 milltir o hyd."),
    url="https://www.visitwales.com/things-do/nature-and-landscapes/national-parks/exploring-pembrokeshire-coast-national-park", lang="en")

CITES["g39-leg-offlang"] = dict(short=("legislation.gov.uk", "legislation.gov.uk"), t="National Assembly for Wales (Official Languages) Act 2012 (2012 anaw 1)",
    by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
    note=("An Act of 12 November 2012 ‘to make provision about the use of the English and Welsh languages in proceedings of the National Assembly for Wales’; it requires an Official Languages Scheme, with simultaneous interpretation from one official language into the other in all Assembly proceedings, documents published in both official languages, and public engagement in either language.",
          "Deddf 12 Tachwedd 2012 i ddarparu ar gyfer defnyddio’r Saesneg a’r Gymraeg yn nhrafodion Cynulliad Cenedlaethol Cymru; mae’n mynnu Cynllun Ieithoedd Swyddogol, gyda chyfieithu ar y pryd o’r naill iaith swyddogol i’r llall ym mhob un o drafodion y Cynulliad, dogfennau wedi’u cyhoeddi yn y ddwy iaith swyddogol, ac ymgysylltu â’r cyhoedd yn y naill iaith neu’r llall."),
    url="https://www.legislation.gov.uk/anaw/2012/1", url_cy="https://www.legislation.gov.uk/anaw/2012/1/welsh")

CITES["g39-bbc-ww-dublin"] = dict(short=("BBC Sport", "BBC Sport"), t="Euro 2025 play-off: Wales beat Republic of Ireland to reach first major women’s tournament",
    by=("Dafydd Pritchard, BBC Sport live report, December 2024", "Dafydd Pritchard, adroddiad byw BBC Sport, Rhagfyr 2024"),
    note=("The second leg of the Euro 2025 play-off final in Dublin, after a 1–1 draw in the first leg: Hannah Cain’s penalty and a goal from the substitute Carrie Jones won it; ‘Wales’ women have qualified for a first major tournament in their history’, the Euro 2025 in Switzerland.",
          "Ail gymal rownd derfynol ail gyfle Ewro 2025 yn Nulyn, wedi gêm gyfartal 1–1 yn y cymal cyntaf: enillwyd hi gan gic o’r smotyn Hannah Cain a gôl gan yr eilydd Carrie Jones; roedd menywod Cymru wedi cyrraedd y twrnamaint mawr cyntaf yn eu hanes, Ewro 2025 yn y Swistir."),
    url="https://www.bbc.co.uk/sport/football/live/cn010xx9527t", lang="en")

CITES["g39-nt-aberdulais"] = dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="History of Aberdulais",
    by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
    note=("The narrow gorge at the mouth of the Dulais outside Neath, with plentiful coal, timber and water, where the German engineer Ulrich Frosse smelted copper for Elizabeth I; copper gave way to ironworking, the milling of textiles and grain and nineteenth-century tinplate; the Trust took over the site in 1980, and the falls now drive ‘Europe’s largest generating waterwheel’, making green energy.",
          "Y ceunant cul wrth aber afon Dulais y tu allan i Gastell-nedd, gyda digon o lo, coed a dŵr, lle bu’r peiriannydd o’r Almaen Ulrich Frosse yn toddi copr i Elisabeth I; ildiodd y copr i waith haearn, melino tecstilau ac ŷd a thunplat y bedwaredd ganrif ar bymtheg; daeth y safle i ofal yr Ymddiriedolaeth yn 1980, ac mae’r rhaeadr bellach yn gyrru’r olwyn ddŵr gynhyrchu fwyaf yn Ewrop, gan greu ynni gwyrdd."),
    url="https://www.nationaltrust.org.uk/visit/wales/aberdulais/history-of-aberdulais", lang="en")

CITES["g39-dwb-heylyn"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="HEYLIN (HEILYN or HEYLYN), ROWLAND (1562? - 1631), publisher of Welsh books",
    by=("A. H. Dodd, Dictionary of Welsh Biography, National Library of Wales", "A. H. Dodd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Of the old Powys family of Heylin of Pentreheylin; apprenticed to a London merchant in 1567, free of the Ironmongers’ Company in 1584 and twice its master, alderman and sheriff of London in 1624; with Sir Thomas Myddelton he paid for the Welsh books that came from the London press in 1630–32: John Davies’s Welsh–Latin dictionary, Rowland Vaughan’s Welsh Practice of Piety, and the Welsh quarto Bible of 1630, bound with the Welsh Prayer Book and Edmwnd Prys’s psalter.",
          "O hen deulu Heylin o Bentreheylin ym Mhowys; prentis i fasnachwr yn Llundain yn 1567, rhyddfreiniwr Cwmni’r Haearnwerthwyr yn 1584 a’i feistr ddwywaith, henadur a siryf Llundain yn 1624; gyda Syr Thomas Myddelton talodd am y llyfrau Cymraeg a ddaeth o’r wasg yn Llundain yn 1630–32: geiriadur Cymraeg–Lladin John Davies, cyfieithiad Rowland Vaughan o’r Practice of Piety, a Beibl Cymraeg pedwarplyg 1630, wedi’i rwymo gyda’r Llyfr Gweddi Cymraeg a salmau Edmwnd Prys."),
    url="https://biography.wales/article/s-HEYL-ROW-1562", url_cy="https://bywgraffiadur.cymru/article/c-HEYL-ROW-1562")

CITES["g39-walescom-nlw"] = dict(short=("Wales.com", "Wales.com"), t="The National Library of Wales",
    by=("Wales.com, Welsh Government", "Wales.com, Llywodraeth Cymru"),
    note=("The Library at Aberystwyth was set up by royal charter in 1907 and opened on Penglais hill in 1916; among the items it counts as national treasures, many shown in the Hengwrt exhibition room, is Yny lhyvyr hwnn, from the sixteenth century, ‘thought to be the first book to be printed in Welsh’.",
          "Sefydlwyd y Llyfrgell yn Aberystwyth drwy siarter frenhinol yn 1907 ac agorodd ar riw Penglais yn 1916; ymhlith yr eitemau a gyfrifir yn drysorau cenedlaethol ganddi, llawer ohonynt i’w gweld yn ystafell arddangos Hengwrt, mae Yny lhyvyr hwnn, o’r unfed ganrif ar bymtheg, y credir mai dyma’r llyfr cyntaf i’w argraffu yn Gymraeg."),
    url="https://www.wales.com/about/culture/national-library-wales", lang="en")

CITES["g39-c4-swansea"] = dict(short=("Channel 4 News", "Channel 4 News"), t="Swansea City celebrates League Cup win",
    by=("Andy Davies, Wales Correspondent, Channel 4 News, 26 February 2013", "Andy Davies, Gohebydd Cymru, Channel 4 News, 26 Chwefror 2013"),
    note=("Thousands of people turned out to celebrate Swansea City’s triumph in the League Cup, ‘the first time a non-English club has won it’.",
          "Daeth miloedd o bobl allan i ddathlu buddugoliaeth Dinas Abertawe yng Nghwpan y Gynghrair, y tro cyntaf i glwb nad yw’n Seisnig ei hennill."),
    url="https://www.channel4.com/news/swansea-city-celebrates-league-cup-win", lang="en")

CITES["g39-leg-wfg4"] = dict(short=("legislation.gov.uk", "legislation.gov.uk"), t="Well-being of Future Generations (Wales) Act 2015, section 4: The well-being goals",
    by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
    note=("The seven well-being goals: a prosperous Wales, a resilient Wales, a healthier Wales, a more equal Wales, a Wales of cohesive communities, a Wales of vibrant culture and thriving Welsh language, and a globally responsible Wales, each with its description.",
          "Y saith nod llesiant: Cymru lewyrchus, Cymru gydnerth, Cymru iachach, Cymru sy’n fwy cyfartal, Cymru o gymunedau cydlynus, Cymru â diwylliant bywiog lle mae’r Gymraeg yn ffynnu, a Chymru sy’n gyfrifol ar lefel fyd-eang, pob un gyda’i ddisgrifiad."),
    url="https://www.legislation.gov.uk/anaw/2015/2/section/4", url_cy="https://www.legislation.gov.uk/anaw/2015/2/section/4/welsh")

CITES["g39-leg-wfg5"] = dict(short=("legislation.gov.uk", "legislation.gov.uk"), t="Well-being of Future Generations (Wales) Act 2015, section 5: The sustainable development principle",
    by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
    note=("A public body is to act so that the needs of the present are met without compromising the ability of future generations to meet their own; to do so it must take account of balancing short-term needs with long-term needs, an integrated approach, involving people with an interest in the goals, acting in collaboration, and using resources to prevent problems occurring or getting worse.",
          "Mae corff cyhoeddus i weithredu fel bod anghenion y presennol yn cael eu diwallu heb beryglu gallu cenedlaethau’r dyfodol i ddiwallu eu hanghenion eu hunain; i wneud hynny rhaid iddo ystyried cydbwyso anghenion tymor byr ag anghenion tymor hir, dull integredig, cynnwys pobl sydd â diddordeb yn y nodau, cydweithio, a defnyddio adnoddau i atal problemau rhag digwydd neu waethygu."),
    url="https://www.legislation.gov.uk/anaw/2015/2/section/5", url_cy="https://www.legislation.gov.uk/anaw/2015/2/section/5/welsh")

CITES["g39-fgc-act"] = dict(short=("Future Generations Commissioner for Wales", "Comisiynydd Cenedlaethau’r Dyfodol Cymru"), t="The Well-being of Future Generations Act (Wales) 2015",
    by=("Future Generations Commissioner for Wales", "Comisiynydd Cenedlaethau’r Dyfodol Cymru"),
    note=("The Act, passed in 2015, sets out seven well-being goals, which listed public bodies must all work to achieve, and five ways of working to help them get there: long-term, integration, involvement, collaboration and prevention; progress is measured against 50 national indicators.",
          "Mae’r Ddeddf, a basiwyd yn 2015, yn gosod saith nod llesiant, y mae’n rhaid i’r cyrff cyhoeddus rhestredig weithio i gyflawni pob un ohonynt, a phum ffordd o weithio i’w helpu i gyrraedd yno: hirdymor, integreiddio, cynnwys, cydweithio ac atal; mesurir cynnydd yn erbyn 50 o ddangosyddion cenedlaethol."),
    url="https://www.futuregenerations.wales/about-us/future-generations-act/", lang="en")

CITES["g39-sky-bale"] = dict(short=("Sky Sports", "Sky Sports"), t="Gareth Bale: Former Wales, Tottenham and Real Madrid forward retires from football aged 33",
    by=("Sky Sports, January 2023", "Sky Sports, Ionawr 2023"),
    note=("Bale played for and captained Wales 111 times, the record for the men’s national team, and scored 41 goals, a men’s record, beating Ian Rush’s 28; he scored in all three group games at Euro 2016, against England, Slovakia and Russia; in Qatar he became the first Wales player to score at a World Cup for 64 years, since Terry Medwin in 1958.",
          "Chwaraeodd Bale dros Gymru, a’i chapteinio, 111 o weithiau, record tîm cenedlaethol y dynion, a sgoriodd 41 o goliau, record i’r dynion, gan guro 28 Ian Rush; sgoriodd ym mhob un o dair gêm y grŵp yn Ewro 2016, yn erbyn Lloegr, Slofacia a Rwsia; yn Qatar ef oedd chwaraewr cyntaf Cymru i sgorio yng Nghwpan y Byd ers 64 mlynedd, ers Terry Medwin yn 1958."),
    url="https://www.skysports.com/football/news/11095/12783201/gareth-bale-former-wales-tottenham-and-real-madrid-forward-retires-from-football-aged-33", lang="en")

CITES["g39-rte-bale"] = dict(short=("RTÉ Sport", "RTÉ Sport"), t="Bale calls time on Wales career after earning 111 caps",
    by=("RTÉ Sport, 9 January 2023", "RTÉ Sport, 9 Ionawr 2023"),
    note=("Bale scored 41 goals in 111 appearances for Wales, the country’s most-capped men’s player; he fired Wales to a first World Cup since 1958 with a deflected winner against Ukraine.",
          "Sgoriodd Bale 41 o goliau mewn 111 o gemau dros Gymru, y chwaraewr gyda’r mwyaf o gapiau i ddynion y wlad; taniodd Gymru i’w Chwpan y Byd cyntaf ers 1958 gydag ergyd a wyrodd i’r rhwyd yn erbyn Wcráin."),
    url="https://www.rte.ie/sport/soccer/2023/0109/1345697-bale-calls-time-on-wales-career-after-earning-111-caps/", lang="en")

CITES["g39-cw-alpe"] = dict(short=("Cycling Weekly", "Cycling Weekly"), t="Geraint Thomas takes stunning win in the yellow jersey atop Alpe d’Huez to extend Tour de France lead",
    by=("Cycling Weekly, July 2018", "Cycling Weekly, Gorffennaf 2018"),
    note=("On stage 12 of the 2018 Tour, from Bourg-St-Maurice to Alpe d’Huez, Thomas, in the yellow jersey, became the first British rider to win a Tour stage on Alpe d’Huez, his second stage win in two days, and stretched his overall lead to 1 minute 39 seconds.",
          "Ar gymal 12 Tour 2018, o Bourg-St-Maurice i Alpe d’Huez, Thomas, yn y crys melyn, oedd y reidiwr Prydeinig cyntaf i ennill cymal o’r Tour ar Alpe d’Huez, ei ail fuddugoliaeth mewn dau ddiwrnod, ac ymestynnodd ei arweiniad i 1 munud 39 eiliad."),
    url="https://www.cyclingweekly.com/news/racing/tour-de-france/brilliant-geraint-thomas-wins-in-the-yellow-jersey-atop-alpe-dhuez-to-extend-tour-de-france-lead-387306", lang="en")

CITES["g39-bbc-gt-home"] = dict(short=("BBC News", "BBC News"), t="Geraint Thomas: Hero’s homecoming for Tour de France winner",
    by=("BBC News, 9 August 2018", "BBC News, 9 Awst 2018"),
    note=("Wales officially welcomed home the Tour de France winner: the First Minister, Carwyn Jones, congratulated him at the Senedd in front of more than 3,000 people in Cardiff Bay, and 8,000 fans lined Cardiff’s streets as he rode with young riders to a stage outside the Castle; he was the first Welshman to win the race.",
          "Croesawodd Cymru enillydd y Tour de France adref yn swyddogol: llongyfarchwyd ef gan y Prif Weinidog, Carwyn Jones, yn y Senedd o flaen mwy na 3,000 o bobl ym Mae Caerdydd, a safodd 8,000 o gefnogwyr ar strydoedd Caerdydd wrth iddo seiclo gyda reidwyr ifanc i lwyfan y tu allan i’r Castell; ef oedd y Cymro cyntaf i ennill y ras."),
    url="https://www.bbc.co.uk/news/uk-wales-45114912", lang="en")

CITES["g39-cw-gt-podium"] = dict(short=("Cycling Weekly", "Cycling Weekly"), t="Geraint Thomas proves doubters wrong with another Tour de France podium: ‘Deep down I knew I could still be good’",
    by=("Cycling Weekly, July 2022", "Cycling Weekly, Gorffennaf 2022"),
    note=("Thomas was about to finish third in the 2022 Tour, becoming only the ninth person in the sport’s history to finish on all three steps of the race’s podium; he had finished second in the 2019 Tour as defending champion; he finished 8 minutes 13 seconds behind the winner, Jonas Vingegaard.",
          "Roedd Thomas ar fin gorffen yn drydydd yn Tour 2022, a dod yn ddim ond y nawfed person yn hanes y gamp i orffen ar bob un o dri gris podiwm y ras; roedd wedi gorffen yn ail yn Tour 2019 fel y pencampwr; gorffennodd 8 munud 13 eiliad y tu ôl i’r enillydd, Jonas Vingegaard."),
    url="https://www.cyclingweekly.com/racing/geraint-thomas-proves-doubters-wrong-with-another-tour-de-france-podium-deep-down-i-knew-i-could-still-be-good", lang="en")

CITES["g39-cn-gt-podium"] = dict(short=("Cyclingnews", "Cyclingnews"), t="Thomas ‘over the moon’ to seal Tour de France podium place",
    by=("Cyclingnews, July 2022", "Cyclingnews, Gorffennaf 2022"),
    note=("Three years after his last Tour podium, second behind his teammate Egan Bernal, Thomas sealed third place in 2022 behind Jonas Vingegaard and Tadej Pogačar, completing a career ‘podium sweep’ after his overall win in 2018.",
          "Dair blynedd wedi’i bodiwm diwethaf yn y Tour, yn ail y tu ôl i’w gyd-aelod Egan Bernal, sicrhaodd Thomas y trydydd safle yn 2022 y tu ôl i Jonas Vingegaard a Tadej Pogačar, gan gwblhau ‘ysgubiad podiwm’ ei yrfa wedi’i fuddugoliaeth yn 2018."),
    url="https://www.cyclingnews.com/news/thomas-over-the-moon-to-seal-tour-de-france-podium-place/", lang="en")

CITES["g39-cadw-abercastle"] = dict(short=("Cadw", "Cadw"), t="Aberystwyth Castle (listed building 10313, Grade I)",
    by=("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
    note=("Grade I, designated 1962; begun by Edmund of Lancaster in 1277 as part of Edward I’s Welsh castle building programme; destroyed in the Welsh revolt of 1282; taken by Glyndŵr in 1403 and recaptured by Henry of Monmouth in 1409; slighted in 1645/6; a concentric lozenge-plan castle, its coursed rubble masonry now ruined.",
          "Gradd I, dynodwyd 1962; dechreuwyd gan Edmwnd o Lancaster yn 1277 yn rhan o raglen adeiladu cestyll Edward I yng Nghymru; dinistriwyd yng ngwrthryfel 1282; cymerwyd gan Lyndŵr yn 1403 ac adenillwyd gan Harri o Fynwy yn 1409; dymchwelwyd yn rhannol yn 1645/6; castell consentrig ar gynllun losin, a’i waith maen bellach yn adfail."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=10313", lang="en")

CITES["g39-coflein-abercastle"] = dict(short=("Coflein", "Coflein"), t="Aberystwyth Castle (NPRN 86)",
    by=("RCAHMW, Coflein", "CBHC, Coflein"),
    note=("By 1636 the castle was largely ruinous, and in 1637 a Royal Mint was established by Thomas Bushell in the castle hall; the castle remains have been much restored and now form part of a public park.",
          "Erbyn 1636 roedd y castell yn adfail i raddau helaeth, ac yn 1637 sefydlodd Thomas Bushell Fathdy Brenhinol yn neuadd y castell; mae olion y castell wedi’u hadfer yn helaeth ac maent bellach yn rhan o barc cyhoeddus."),
    url="https://coflein.gov.uk/en/site/86/")

CITES["g39-bho-mines1693"] = dict(short=("Statutes of the Realm", "Statutes of the Realm"), t="William and Mary, 1693: An Act to prevent Disputes and Controversies concerning Royal Mines (5 & 6 Will. & Mar. c. 6)",
    by=("Statutes of the Realm, vol. 6, British History Online", "Statutes of the Realm, cyf. 6, British History Online"),
    note=("It recites that an Act of the first year of William and Mary had enacted that no mine of tin, copper, iron or lead should be taken to be a royal mine although gold or silver might be extracted from it, but that doubts and great suits had followed; it enacts that the owners of any mine of copper, tin, iron or lead in England or Wales may hold and work it although it be claimed as a royal mine, and that the Crown may have the ore by paying, within thirty days, £16 a ton for copper ore, £9 for lead ore and 40 shillings for tin or iron ore.",
          "Mae’n adrodd bod Deddf o flwyddyn gyntaf William a Mari wedi deddfu na fyddai unrhyw fwynfa dun, copr, haearn na phlwm yn cael ei hystyried yn fwynfa frenhinol er y gellid tynnu aur neu arian ohoni, ond bod amheuon ac achosion mawr wedi dilyn; mae’n deddfu y caiff perchnogion unrhyw fwynfa gopr, tun, haearn neu blwm yng Nghymru neu Loegr ei dal a’i gweithio er yr honnir ei bod yn fwynfa frenhinol, ac y caiff y Goron y mwyn drwy dalu, o fewn deg diwrnod ar hugain, £16 y dunnell am fwyn copr, £9 am fwyn plwm a 40 swllt am fwyn tun neu haearn."),
    url="https://www.british-history.ac.uk/statutes-realm/vol6/pp446-447", lang="en")

CITES["g39-bbc-cermining"] = dict(short=("BBC Mid Wales", "BBC Canolbarth"), t="Ceredigion’s rich mining heritage",
    by=("Peter Claughton and Michael Freeman, BBC Mid Wales, October 2009", "Peter Claughton a Michael Freeman, BBC Canolbarth Cymru, Hydref 2009"),
    note=("Silver drove the growth of mining in the sixteenth and seventeenth centuries; in the late 1630s a mint was set up at Aberystwyth to coin locally mined silver; later in the seventeenth century the Crown’s right to silver-bearing ores was challenged, leading to the ‘Mines Royal’ Acts of 1688 and 1693, which restored mineral rights to the landowner; water drove pumping, winding and ore preparation at most mines.",
          "Arian a yrrodd dwf mwyngloddio yn yr unfed a’r ail ganrif ar bymtheg; ar ddiwedd y 1630au sefydlwyd bathdy yn Aberystwyth i fathu arian a gloddiwyd yn lleol; yn ddiweddarach yn yr ail ganrif ar bymtheg heriwyd hawl y Goron i fwynau a gynhwysai arian, gan arwain at Ddeddfau’r ‘Mwynfeydd Brenhinol’ 1688 a 1693, a adferodd hawliau mwynau i’r tirfeddiannwr; dŵr a yrrai’r pwmpio, y weindio a pharatoi’r mwyn yn y rhan fwyaf o fwynfeydd."),
    url="http://news.bbc.co.uk/local/midwales/hi/people_and_places/history/newsid_8306000/8306501.stm", lang="en")

CITES["g39-dwb-mackworth"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="MACKWORTH, Sir HUMPHREY (1657-1727), industrialist and parliamentarian",
    by=("David Williams, Dictionary of Welsh Biography, National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("He settled at Neath on his marriage in 1686 and developed coal mining there; rich mineral deposits were found in 1690 on the Gogerddan estates, and Sir Carbery Pryse formed a company to work them, which grew in importance in 1693 when the monopoly of the Society of Mines Royal was ended; after Pryse’s death in 1694 Mackworth bought his interests in 1698 for £16,440 and reorganised the enterprise as the Company of Mine Adventurers, chartered in 1704; smelting then grew fast at Neath, between the two sources of ore, Cardiganshire and Cornwall.",
          "Ymsefydlodd yng Nghastell-nedd ar ei briodas yn 1686 a datblygu’r gwaith glo yno; cafwyd mwynau cyfoethog yn 1690 ar ystadau Gogerddan, a ffurfiodd Syr Carbery Pryse gwmni i’w gweithio, a dyfodd mewn pwysigrwydd yn 1693 pan ddaeth monopoli Cymdeithas y Mwynfeydd Brenhinol i ben; wedi marw Pryse yn 1694 prynodd Mackworth ei fuddiannau yn 1698 am £16,440 ac ad-drefnu’r fenter yn Gwmni’r Mentrwyr Mwyn, a gafodd siarter yn 1704; tyfodd y toddi’n gyflym wedyn yng Nghastell-nedd, rhwng dwy ffynhonnell y mwyn, Sir Aberteifi a Chernyw."),
    url="https://biography.wales/article/s-MACK-HUM-1657", url_cy="https://bywgraffiadur.cymru/article/c-MACK-HUM-1657")

CITES["g39-boyns-llywernog"] = dict(short=("NLW Journal, via GENUKI", "Cylchgrawn LlGC, drwy GENUKI"), t="The Mines of Llywernog",
    by=("T. Boyns, National Library of Wales Journal XIX/4 (1976), extracted on GENUKI", "T. Boyns, Cylchgrawn Llyfrgell Genedlaethol Cymru XIX/4 (1976), ar GENUKI"),
    note=("The history of the Llywernog mines begins in the late eighteenth century, after the landowners had won the rights to the minerals on their land, which had lain with the Crown; at Llywernog a small 20-foot wheel could not drain the mine, and a 40-foot waterwheel, which pumped the mine dry and drove a drawing machine and a crusher, was set to work in May 1862; a mining museum opened there in 1974.",
          "Mae hanes mwynfeydd Llywernog yn dechrau ddiwedd y ddeunawfed ganrif, wedi i’r tirfeddianwyr ennill yr hawliau i’r mwynau ar eu tir, a fu gan y Goron; yn Llywernog ni allai olwyn fach 20 troedfedd sychu’r fwynfa, a rhoddwyd olwyn ddŵr 40 troedfedd ar waith ym mis Mai 1862, a bwmpiai’r fwynfa’n sych a gyrru peiriant codi a pheiriant malu; agorodd amgueddfa fwyngloddio yno yn 1974."),
    url="https://www.genuki.org.uk/big/wal/Archives/NLWjournals/Llywernog", lang="en")
