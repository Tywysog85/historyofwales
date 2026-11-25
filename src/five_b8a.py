"""Five-minute top-ups, batch b8a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (1911)")
_LLOYD_URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_WCD = ("P. C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993)",
        "P. C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993)")
_WCD_URL = "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000"

# ---------------------------------------------------------------- sources
_c("f8a-lloyd-erging", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, pp. 147–148 and 279–280 (Erging)", _LLOYD,
   ("Erging, known to the English as Archenfield, and Ewias were outlying members of the older Morgannwg; Erging was "
    "bounded by the Wye, the Worm and the Monnow and, though close to the gates of Hereford, was a stronghold of Welsh "
    "customs and ideas as late as the end of the twelfth century; St David had a great church at Much Dewchurch, and a "
    "group of churches along the Wye looked to Dyfrig; the Book of Llandaf shows that sons succeeding their fathers in "
    "church livings was quite the rule in Archenfield, ‘then altogether Welsh’, at the end of the eleventh century.",
    "Roedd Erging, Archenfield i’r Saeson, ac Ewias yn aelodau pellennig o’r hen Forgannwg; ffiniau Erging oedd Gwy, "
    "Worm a Mynwy ac, er mor agos at byrth Henffordd, roedd yn gadarnle arferion a syniadau Cymreig hyd ddiwedd y "
    "ddeuddegfed ganrif; roedd gan Dewi eglwys fawr yn Llanddewi Rhos Ceirion (Much Dewchurch), ac roedd cylch o "
    "eglwysi ar lannau Gwy yn arddel Dyfrig; dengys Llyfr Llandaf mai’r drefn yn Archenfield, ‘yn gwbl Gymreig bryd "
    "hynny’, ar ddiwedd yr unfed ganrif ar ddeg oedd i feibion ddilyn eu tadau mewn bywoliaethau eglwysig."),
   _LLOYD_URL)

_c("f8a-lloyd-915", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, pp. 331–332 and notes 39–45", _LLOYD,
   ("Æthelflæd, daughter of Alfred, led and governed the Mercians with such energy that the Welsh and Irish "
    "chroniclers called her a queen; she repaired the ramparts of Chester and built other forts along her borders, "
    "some probably on the eastern frontier of Mercia, as at Chirbury; Tewdwr ab Elise, king of Brycheiniog, appears "
    "in the Book of Llandaf dealing with Bishop Llibio, who succeeded Cyfeiliog in 927 and died in 929; there is "
    "fairly good evidence that the early bishops of Llandaf exercised authority in Erging.",
    "Arweiniodd a llywodraethodd Æthelflæd, merch Alfred, y Mersiaid mor egnïol nes i groniclwyr Cymru ac Iwerddon ei "
    "galw’n frenhines; adferodd furiau Caer a chododd gaerau eraill ar hyd ei ffiniau, rhai ar ffin ddwyreiniol Mersia "
    "mae’n debyg, fel yn Chirbury; mae Tewdwr ab Elise, brenin Brycheiniog, yn Llyfr Llandaf yn ymwneud â’r Esgob "
    "Llibio, a ddilynodd Gyfeiliog yn 927 ac a fu farw yn 929; mae tystiolaeth go dda fod gan esgobion cynnar Llandaf "
    "awdurdod yn Erging."),
   _LLOYD_URL)

_c("f8a-lloyd-gorfynydd", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, pp. 274–276 and notes 263–267 (Gorfynydd)", _LLOYD,
   ("Morgannwg was reputed a land of seven cantrefs, of which Gorfynydd stretched from the mouth of the Tawe to that "
    "of the Thaw; its name in the Red Book of Hergest may mean the land beyond the mountain, seen from Gower, and other "
    "forms are Gorenydd and Gorwennydd; the cantrefs on the sea had fertile land along the coast, the thickly peopled "
    "‘bro’, and behind it the ‘blaenau’, left to cattle and the hunter; in Gorfynydd were Margam and Llanilltud Fawr, "
    "whose plait-work wheel crosses show a school of skilled stone carvers in the ninth and tenth centuries; a "
    "Llanilltud cross reads ‘In the name of God the Father and the Holy Spirit Houelt set up this cross for the soul of "
    "his father Res’, probably Hywel ap Rhys; Llanilltud may have been a royal burying place, its abbot one of the "
    "three great churchmen of the diocese of Llandaf.",
    "Dywedid bod Morgannwg yn wlad saith cantref, a Gorfynydd yn ymestyn o aber Tawe i aber Ddawan; gall ei enw yn "
    "Llyfr Coch Hergest olygu’r wlad y tu hwnt i’r mynydd, o Ŵyr, a ffurfiau eraill yw Gorenydd a Gorwennydd; roedd "
    "gan y cantrefi ar y môr dir ffrwythlon ar hyd y glannau, y ‘fro’ boblog, a’r ‘blaenau’ y tu ôl iddi i’r gwartheg "
    "a’r heliwr; yng Ngorfynydd roedd Margam a Llanilltud Fawr, y mae eu croesau olwyn plethedig yn dangos ysgol o "
    "seiri maen medrus yn y nawfed a’r ddegfed ganrif; ar groes yn Llanilltud mae ‘Yn enw Duw Dad a’r Ysbryd Glân "
    "cododd Houelt y groes hon dros enaid ei dad Res’, Hywel ap Rhys mae’n debyg; efallai fod Llanilltud yn fan claddu "
    "brenhinol, a’i habad yn un o dri phrif eglwyswr esgobaeth Llandaf."),
   _LLOYD_URL)

_c("f8a-wcd-morganhen", ("Bartrum", "Bartrum"),
   "A Welsh Classical Dictionary, s.v. MORGAN HEN ab OWAIN (d. 974)", _WCD,
   ("He succeeded his father Owain in about 930; his brother Gruffudd was king in Gower and another brother, Cadwgon, "
    "lord of the region of Margam in about 940; he often witnessed English royal grants between 931 and 956, generally "
    "with Hywel Dda; his death is recorded in the Annales Cambriae and the Brut, the corrected date 974; he probably "
    "lived to about 85; the Book of Llandaf names his sons Owain, Idwallon, Cadell and Cynfyn.",
    "Dilynodd ei dad Owain tua 930; roedd ei frawd Gruffudd yn frenin yng Ngŵyr a brawd arall, Cadwgon, yn arglwydd "
    "ardal Margam tua 940; byddai’n aml yn tystio i grantiau brenhinoedd Lloegr rhwng 931 a 956, gyda Hywel Dda gan "
    "amlaf; cofnodir ei farw yn yr Annales Cambriae ac yn y Brut, a’r dyddiad cywir yw 974; mae’n debyg iddo fyw hyd "
    "tua 85 oed; enwa Llyfr Llandaf ei feibion Owain, Idwallon, Cadell a Chynfyn."),
   _WCD_URL)

_c("f8a-wcd-einion", ("Bartrum", "Bartrum"),
   "A Welsh Classical Dictionary, s.v. EINION ab OWAIN ap HYWEL DDA (d. 984) and CADELL ab EINION ab OWAIN", _WCD,
   ("Einion and his father turned on Morgannwg; in 970 and 977 Einion laid waste the plains of Gower; in 983 he was "
    "attacked by Ælfhere, earl of Mercia, and Hywel ab Ieuaf of Gwynedd and repelled them with much slaughter; in 984 "
    "the ‘uchelwyr’ of Gwent slew him; he was father of Edwin, Tewdwr and Cadell, and perhaps of Gwenllian, wife of "
    "Elystan Glodrydd. Cadell ab Einion was the grandfather of Rhys ap Tewdwr.",
    "Trodd Einion a’i dad at Forgannwg; yn 970 a 977 anrheithiodd Einion wastadeddau Gŵyr; yn 983 ymosododd Ælfhere, "
    "iarll Mersia, a Hywel ab Ieuaf o Wynedd arno, a gyrrodd hwy’n ôl â lladdfa fawr; yn 984 lladdwyd ef gan uchelwyr "
    "Gwent; roedd yn dad i Edwin, Tewdwr a Chadell, ac efallai i Wenllian, gwraig Elystan Glodrydd. Cadell ab Einion "
    "oedd taid Rhys ap Tewdwr."),
   _WCD_URL)

_c("f8a-lloyd-einion", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, p. 345", _LLOYD,
   ("In 984 the ‘uchelwyr’ of Gwent fell upon Einion and slew him, standing, no doubt, for the liberties of their own "
    "province; Owain was now growing too old for the labours of a Welsh prince, and his place "
    "was taken by his son Maredudd, who proved his mettle by his conquest of Gwynedd.",
    "Yn 984 ymosododd uchelwyr Gwent ar Einion a’i ladd, i amddiffyn rhyddid eu talaith, meddai Lloyd; roedd Owain "
    "bellach yn rhy hen i lafur tywysog Cymreig, a chymerodd ei fab Maredudd ei le, a ddangosodd ei werth drwy ennill "
    "Gwynedd."),
   _LLOYD_URL)

_c("f8a-lloyd-tywyn", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, pp. 205–206 (note 57) and 251–252", _LLOYD,
   ("Tywyn Meirionydd, the Sandy Plain of Merioneth, where the Dysynni reaches Cardigan Bay, was where Cadfan founded "
    "a notable church; it was inferior to none save the two cathedral churches of North Wales, the mother church of "
    "the commote of Ystumanner, with an abbot in the twelfth century and held by a number of clergy in the days of "
    "Edward I; its poet Llywelyn Fardd sang of ‘Peace and mead borne in vessels / And easy converse exchanged with a "
    "bard’; the cantref was divided by the Dysynni into Talybont and Ystumanner, with a mound at Talybont near "
    "Llanegryn, Ystumanner can be placed at Llanfihangel-y-Pennant, where Castell y Bere stands, history speaks of castles at Cynfael near Tywyn and Cymer near Dolgellau, and Tywyn was the spiritual centre of the district; the poet prayed ‘Prosper may its turf and its corn and its seed’; there was an abbot of Tywyn in 1147, and Cynfael, "
    "scene of the events of that year, is close to Tywyn.",
    "Tywyn Meirionydd, lle mae Dysynni’n cyrraedd Bae Ceredigion, oedd lle sefydlodd Cadfan eglwys nodedig; nid oedd yn "
    "is na’r un eglwys ond dwy eglwys gadeiriol y Gogledd, yn fam-eglwys cwmwd Ystumanner, gydag abad yn y ddeuddegfed "
    "ganrif ac yn nwylo nifer o glerigwyr yn nyddiau Edward I; canodd ei bardd Llywelyn Fardd am heddwch a medd mewn "
    "llestri a sgwrs rwydd â bardd; rhannai Dysynni’r cantref yn Dalybont ac Ystumanner, gyda thomen yn Nhalybont ger "
    "Llanegryn, gellir lleoli Ystumanner yn Llanfihangel-y-Pennant, lle saif Castell y Bere, sonnir am gestyll yng Nghynfael ger Tywyn ac yn y Cymer ger Dolgellau, a gweddïodd y bardd am lwyddiant i’w thywarch, ei hŷd a’i had, a Thywyn oedd canolfan ysbrydol y fro; roedd abad yn Nhywyn yn 1147, ac mae Cynfael, lle digwyddodd "
    "helyntion y flwyddyn honno, yn agos at Dywyn."),
   _LLOYD_URL)

_c("f8a-penguin-sjones", ("Penguin", "Penguin"), "Steve Jones: author biography",
   ("Penguin Books Australia", "Penguin Books Australia"),
   ("Jones is Professor of Genetics at University College London and has worked at universities in the USA, Australia "
    "and Africa; he gave the BBC Reith Lectures in 1991 and presented a BBC television series on human genetics and "
    "evolution in 1996; The Language of the Genes won the 1994 Rhône-Poulenc Science Book Prize and In the Blood was "
    "shortlisted for the 1997 prize; he won the Royal Society’s Faraday Medal for the Public Understanding of Science "
    "in 1997.",
    "Mae Jones yn Athro Geneteg yng Ngholeg y Brifysgol Llundain ac wedi gweithio mewn prifysgolion yn yr Unol "
    "Daleithiau, Awstralia ac Affrica; traddododd Ddarlithoedd Reith y BBC yn 1991 a chyflwynodd gyfres deledu ar "
    "eneteg ac esblygiad dyn yn 1996; enillodd The Language of the Genes Wobr Llyfr Gwyddoniaeth Rhône-Poulenc 1994 a "
    "chyrhaeddodd In the Blood restr fer 1997; enillodd Fedal Faraday y Gymdeithas Frenhinol yn 1997."),
   "https://www.penguin.com.au/authors/steve-jones")

_c("f8a-hachette-sjones", ("Hachette", "Hachette"), "Steve Jones: books by the author",
   ("Hachette UK (Little, Brown and Abacus)", "Hachette UK (Little, Brown ac Abacus)"),
   ("The publisher lists his books Y: The Descent of Men, Darwin’s Island, Coral, The Single Helix (‘a miscellany of a "
    "hundred easy pieces about science’), The Serpent’s Promise (the Bible retold as science), No Need for Geniuses "
    "(Paris at the time of the French Revolution, ‘the world capital of science’) and Here Comes the Sun; Coral opens "
    "with the coral brooch that his sea captain grandfather brought back across the Indian Ocean as a gift for his "
    "wife.",
    "Rhestra’r cyhoeddwr ei lyfrau Y: The Descent of Men, Darwin’s Island, Coral, The Single Helix (cant o ysgrifau "
    "hawdd am wyddoniaeth), The Serpent’s Promise (y Beibl wedi’i ailadrodd fel gwyddoniaeth), No Need for Geniuses "
    "(Paris adeg y Chwyldro Ffrengig, prifddinas gwyddoniaeth y byd) a Here Comes the Sun; mae Coral yn agor â’r tlws "
    "cwrel a ddaeth ei daid, capten llong, yn ôl dros Gefnfor India yn rhodd i’w wraig."),
   "https://www.hachette.co.uk/contributor/steve-jones")

_c("f8a-hachette-coral", ("Hachette", "Hachette"), "Coral: A Pessimist in Paradise",
   ("Steve Jones, Abacus paperback, 3 July 2008 (Hachette UK)", "Steve Jones, clawr papur Abacus, 3 Gorffennaf 2008 (Hachette UK)"),
   ("The book starts from the coral brooch his sea captain grandfather brought back across the Indian Ocean as a gift "
    "for his wife, and follows Darwin and Captain Cook; it takes in the human genome, cloning and hopes of cures for "
    "cancer and inherited disease, the future of oil and the carbon trade, and the links between coral and the weather; "
    "it argues that the reefs, harmed by exploitation and a changing climate, warn that both they and humankind may be "
    "near a point of no return.",
    "Mae’r llyfr yn cychwyn o’r tlws cwrel a ddaeth ei daid, capten llong, yn ôl dros Gefnfor India yn rhodd i’w wraig, "
    "ac yn dilyn Darwin a’r Capten Cook; mae’n trafod y genom dynol, clonio a gobeithion am wellhad i ganser a chlefydau "
    "etifeddol, dyfodol olew a’r fasnach garbon, a’r cysylltiad rhwng cwrel a’r tywydd; dadleua fod y riffiau, wedi’u "
    "niweidio gan or-ddefnydd a hinsawdd sy’n newid, yn rhybuddio y gallant hwy a dynolryw fod yn agos at fan dim troi’n ôl."),
   "https://www.hachette.co.uk/titles/steve-jones/coral/9780349121475/")

_c("f8a-pw-bbcreview", ("Physics World", "Physics World"), "Leading British scientist to scrutinize BBC science coverage",
   ("Physics World, 25 March 2010", "Physics World, 25 Mawrth 2010"),
   ("The BBC Trust, the BBC’s governing body, asked Steve Jones of University College London to lead a review of the "
    "BBC’s science coverage, choosing him for his academic standing, his knowledge of the media and his reputation in "
    "the scientific community; his report was expected in the first half of 2011.",
    "Gofynnodd Ymddiriedolaeth y BBC, corff llywodraethol y BBC, i Steve Jones o Goleg y Brifysgol Llundain arwain "
    "adolygiad o waith gwyddoniaeth y BBC, gan ei ddewis am ei safon academaidd, ei wybodaeth o’r cyfryngau a’i enw "
    "da ymhlith gwyddonwyr; disgwylid ei adroddiad yn hanner cyntaf 2011."),
   "https://physicsworld.com/a/leading-british-scientist-to-s/")

_c("f8a-reg-bbcreview", ("The Register", "The Register"), "BBC science report",
   ("The Register, 21 July 2011", "The Register, 21 Gorffennaf 2011"),
   ("Jones’s report for the BBC Trust found the BBC’s science output ‘of high quality’; monitoring by Imperial "
    "College’s Science Communication Group found no significant factual errors; it recommended a Science Editor and a "
    "regular internal committee, which the Trust said it would endorse.",
    "Cafodd adroddiad Jones i Ymddiriedolaeth y BBC fod gwaith gwyddoniaeth y BBC ‘o safon uchel’; ni chafodd "
    "gwaith monitro Coleg Imperial unrhyw wallau ffeithiol o bwys; argymhellodd Olygydd Gwyddoniaeth a phwyllgor "
    "mewnol cyson, a dywedodd yr Ymddiriedolaeth y byddai’n eu cefnogi."),
   "https://www.theregister.com/2011/07/21/bbc_science_report/")

_c("f8a-pcw-meredith", ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   "Billy Meredith: The First Football Superstar?",
   ("People’s Collection Wales (Gathering the Jewels)", "Casgliad y Werin Cymru (Casglu’r Tlysau)"),
   ("Football was the game of the north: the Football Association of Wales was set up in Wrexham in 1876, the first "
    "Welsh team was drawn from the north-east, the Druids of Ruabon, Wrexham and Oswestry were well represented, and "
    "Wrexham won the first Welsh Cup in 1877–78; Meredith was a pony driver and ‘hutcher’ at Black Park; he worked "
    "underground during the week until 1896, when Manchester City asked him to give up the pit; City won the Second "
    "Division in 1899 and 1903; in 1904 he won a poll of the country’s most popular player run by The Umpire, with a "
    "£10 prize; he took great care over exercise and diet, used herbal remedies, and neither drank nor smoked; he was "
    "a leading figure in the Players’ Union in 1909–10; after retiring he coached Manchester Central.",
    "Pêl-droed oedd gêm y gogledd: sefydlwyd Cymdeithas Bêl-droed Cymru yn Wrecsam yn 1876, daeth tîm cyntaf Cymru "
    "o’r gogledd-ddwyrain, roedd y Derwyddon o Riwabon, Wrecsam a Chroesoswallt yn amlwg, ac enillodd Wrecsam Gwpan "
    "Cymru cyntaf yn 1877–78; bu Meredith yn gyrru merlod ac yn ‘hutcher’ yn y Black Park; gweithiodd dan ddaear yn "
    "ystod yr wythnos hyd 1896, pan ofynnodd Manchester City iddo adael y pwll; enillodd City yr Ail Adran yn 1899 a "
    "1903; yn 1904 enillodd bleidlais The Umpire am chwaraewr mwyaf poblogaidd y wlad, gyda gwobr o £10; gofalai’n "
    "fawr am ymarfer a bwyd, defnyddiai feddyginiaethau llysieuol, ac nid oedd yn yfed nac yn smygu; roedd yn un o "
    "arweinwyr Undeb y Chwaraewyr yn 1909–10; wedi ymddeol bu’n hyfforddi Manchester Central."),
   "https://www.peoplescollection.wales/story/378100")

_c("f8a-bfi-meredith", ("BFI", "BFI"),
   "International Association Match, England v Wales, played at Wrexham, March 11th 1912",
   ("BFI Player (British Film Institute)", "BFI Player (Sefydliad Ffilm Prydain)"),
   ("Five minutes of film with rare close-up action of Billy Meredith, the ‘Prince of Wingers’, called ‘Old Skin’; "
    "the camera stood on the right wing for close shots of the Welsh number 7; Wales lost 2–0 at the Racecourse; he "
    "came from a strongly Methodist family and was teetotal all his life; he played 390 games for Manchester City and "
    "365 for Manchester United, and 48 for Wales with 11 goals, a record at the time; he was a founder member of the "
    "Players’ Union and played himself in the feature film Ball of Fortune (1926).",
    "Pum munud o ffilm gyda lluniau agos prin o Billy Meredith, ‘Tywysog yr Asgellwyr’, a elwid ‘Old Skin’; safai’r "
    "camera ar yr asgell dde i gael lluniau agos o rif 7 Cymru; collodd Cymru 2–0 ar y Cae Ras; daeth o deulu "
    "Methodistaidd cryf ac ni yfodd ddiferyn ar hyd ei oes; chwaraeodd 390 o gemau i Manchester City a 365 i "
    "Manchester United, a 48 i Gymru gydag 11 gôl, record ar y pryd; roedd yn un o sylfaenwyr Undeb y Chwaraewyr a "
    "chwaraeodd ei hun yn y ffilm Ball of Fortune (1926)."),
   "https://player.bfi.org.uk/free/film/watch-international-association-match-england-v-wales-played-at-wrexham-march-11th-1912")

_c("f8a-op-meredith", ("Open Plaques", "Open Plaques"), "Billy Meredith: plaque at Chirk Park",
   ("Open Plaques", "Open Plaques"),
   ("A plaque at Chirk Park honours ‘Chirk born Billy Meredith football’s first superstar, member of Chirk Football "
    "Club’s Welsh Cup Winning Team of 1894 and ‘wing wizard’ for Northwich Victoria, Manchester City, Manchester "
    "United, and Wales’.",
    "Mae plac ym Mharc y Waun yn anrhydeddu Billy Meredith, a aned yn y Waun, seren gyntaf pêl-droed, aelod o dîm "
    "Clwb Pêl-droed y Waun a enillodd Gwpan Cymru yn 1894, a ‘dewin yr asgell’ i Northwich Victoria, Manchester City, "
    "Manchester United a Chymru."),
   "https://openplaques.org/people/27857")

_c("f8a-evans-specimens", ("Evans 1764", "Evans 1764"),
   "Some Specimens of the Poetry of the Antient Welsh Bards (London, 1764): preface, poem I and De Bardis Dissertatio",
   ("Evan Evans, scanned copy at the Internet Archive", "Evan Evans, copi wedi’i sganio yn yr Internet Archive"),
   ("In his preface Evans writes that he had long been convinced that no nation in Europe had greater remains of "
    "ancient and genuine poetry than the Welsh, and so, ‘in honour to my country’, gave a specimen of them in English; "
    "the work was first thought of some years before the name of Ossian was known in England; the works of Taliesin, "
    "Llywarch Hen and Aneirin, of about 560, are hardly understood by the best critics; his poems came from a "
    "manuscript of Dr John Davies, the lexicographer, copied from an old vellum book of the poets from the Conquest "
    "to the death of Llywelyn; he rendered the sense faithfully without too servile a version, and left blanks where "
    "he did not understand, having only one copy; the usual subjects of the bards’ poems were the brave feats of warriors, hospitality and generosity, and elegies on great men, sung to the harp at feasts, as the Greek and Roman writers describe; poem I is Hirlas Owain by Owain Cyfeiliog, prince of Powys, named "
    "from a great drinking horn, made after a battle at Maelor (‘Fill, Cup-bearer, fill with alacrity the horn’); the "
    "Latin De Bardis Dissertatio is dedicated to William Vaughan of Corsygedol, member for Merioneth and president of "
    "the Cymmrodorion Society of London, and quotes the Gododdin of Aneirin and the poems of Cynddelw.",
    "Yn ei ragymadrodd dywed Evans ei fod wedi hen gredu nad oedd gan yr un genedl yn Ewrop well gweddillion o "
    "farddoniaeth hen a dilys na’r Cymry, ac felly, ‘er anrhydedd i’m gwlad’, rhoes sampl ohonynt yn Saesneg; daeth y "
    "syniad rai blynyddoedd cyn i enw Ossian fod yn hysbys yn Lloegr; prin y deellir gwaith Taliesin, Llywarch Hen ac "
    "Aneirin, tua 560, gan y beirniaid gorau; daeth ei gerddi o lawysgrif y Dr John Davies, y geiriadurwr, a gopïwyd o "
    "hen lyfr memrwn o waith y beirdd o’r Goresgyniad hyd farw Llywelyn; rhoes yr ystyr yn ffyddlon heb fod yn rhy "
    "gaeth, a gadawodd fylchau lle na ddeallai, am nad oedd ganddo ond un copi; testunau arferol y beirdd oedd gwrhydri rhyfelwyr, lletygarwch a haelioni, a marwnadau i wŷr mawr, a genid i’r delyn mewn gwleddoedd, fel y disgrifia awduron Groeg a Rhufain; cerdd I yw Hirlas Owain gan Owain "
    "Cyfeiliog, tywysog Powys, a enwyd ar ôl corn yfed mawr, wedi brwydr ym Maelor; mae’r De Bardis Dissertatio "
    "Lladin wedi’i chyflwyno i William Vaughan o Gorsygedol, aelod dros Feirionnydd a llywydd Cymdeithas y "
    "Cymmrodorion yn Llundain, ac mae’n dyfynnu Gododdin Aneirin a cherddi Cynddelw."),
   "https://archive.org/details/somespecimensofp00evan")

_c("f8a-lbs-paul", ("LBS", "LBS"),
   "The Lives of the British Saints, vol. IV, pp. 76–84: S. Paulus Aurelianus",
   ("S. Baring-Gould and J. Fisher (1913)", "S. Baring-Gould a J. Fisher (1913)"),
   ("Before crossing to Armorica Paul went to his sister on the shore of the British sea, in Cornwall: on Penzance "
    "Bay his sister Wulvella had a settlement at Gulval, and near by is the parish of Paul; Wormonoc says the way he "
    "took along the strand was called ‘Paul’s Walk’, and the authors take the story of the pebbles to mean he banked "
    "out the tide, as Illtud had taught him; his sister Sativola was at Exeter, where St Paul’s stood in the British "
    "city. On Ouessant he built a chapel and thirteen huts of turf and stone by a good spring; the port is still "
    "Porz-Pol and the village Lampol; his companions included Toconoc, Decan the deacon, his nephew Joevin, "
    "Tigernomagle and Sithredus the harper; at Lampaul Ploudalmézeau the spring still flows in the churchyard, and the "
    "monks cut menhirs into crosses. His cousin Withur, both of them from Gwent, was copying the Four Gospels on Batz; "
    "the Life tells that the bell Paul had asked of King Mark was found inside a salmon; the bell, still kept, weighs "
    "eight and a half pounds and is seven and a half inches high; Withur gave him the old Roman town, Batz, his Gospels "
    "and the bell Hirglas; Paul carried Withur’s letters to Childebert in Paris with twelve monks and came back a "
    "bishop. In old age he gave his see to his nephew Joevin, who ruled one year, then to Tigernomagle, and later took "
    "up the care of his diocese again.",
    "Cyn croesi i Lydaw aeth Paul at ei chwaer ar lan y môr Prydeinig, yng Nghernyw: ar Fae Penzance roedd gan ei "
    "chwaer Wulvella sefydliad yn Gulval, a gerllaw mae plwyf Paul; dywed Wormonoc mai ‘Llwybr Paul’ oedd enw’r ffordd "
    "a gymerodd ar hyd y traeth, a dehonglir hanes y cerrig mân fel cloddio rhag y llanw, fel y dysgodd Illtud iddo; "
    "roedd ei chwaer Sativola yng Nghaerwysg, lle safai eglwys Sant Pawl yn y ddinas Frythonig. Ar Eusa cododd gapel a "
    "thri chwt ar ddeg o dywyrch a cherrig wrth ffynnon dda; Porz-Pol yw’r porthladd o hyd a Lampol y pentref; ymhlith "
    "ei gymdeithion roedd Toconoc, Decan y diacon, ei nai Joevin, Tigernomagle a Sithredus y telynor; yn Lampaul "
    "Ploudalmézeau mae’r ffynnon yn llifo o hyd yn y fynwent, a cherfiodd y mynaich feini hirion yn groesau. Roedd ei "
    "gefnder Withur, y ddau o Went, yn copïo’r Pedair Efengyl ar Enez Vaz; dywed y Fuchedd i’r gloch a ofynnodd Paul "
    "gan y Brenin March gael ei chanfod mewn eog; mae’r gloch, a gedwir o hyd, yn pwyso wyth pwys a hanner ac yn saith "
    "modfedd a hanner o uchder; rhoes Withur iddo’r hen dref Rufeinig, Enez Vaz, ei Efengylau a’r gloch Hirglas; aeth "
    "Paul â llythyrau Withur at Childebert ym Mharis gyda deuddeg mynach a dod yn ôl yn esgob. Yn ei henaint rhoes ei "
    "esgobaeth i’w nai Joevin, a fu’n llywodraethu am flwyddyn, yna i Tigernomagle, ac wedyn cymerodd ofal ei "
    "esgobaeth yn ôl."),
   "https://archive.org/details/livesofbritishsa04bariuoft")

_c("f8a-www-stepney", ("World Wide Words", "World Wide Words"), "Stepney",
   ("Michael Quinion, World Wide Words (2014)", "Michael Quinion, World Wide Words (2014)"),
   ("Wheels then were often of wood or heavy metal, so a spare was bulky to carry and clumsy to fit, and it was hard "
    "to change a tyre without special tools; a share prospectus of December 1906 said ‘No levers or spanners are "
    "required to fix it’; the firm sold in Britain, Europe and the British Empire, tried the United States in 1907 and "
    "soon withdrew, partly because of local imitators; by August 1906, almost without advertising, they sold 1,000 a month; in a court case of 1911 it was said the wheels were seen on nearly every motor car on the road; Stepney was a London surname from the place, and one of the "
    "family went to south Wales in 1559; that branch became landowners and baronets and developed Llanelli as a port "
    "and industrial centre; they provided the first mayor and paid for the borough’s coat of arms in 1912; the spare "
    "wheel appeared on the borough’s badge, and a blue and yellow chequered pattern on the arms repeated part of the "
    "Stepney arms.",
    "Roedd olwynion bryd hynny’n aml o bren neu fetel trwm, felly roedd olwyn sbâr yn swmpus i’w chario ac yn "
    "lletchwith i’w gosod, ac roedd yn anodd newid teiar heb offer arbennig; dywedai prosbectws cyfranddaliadau "
    "Rhagfyr 1906 nad oedd angen trosolion na sbaneri i’w gosod; gwerthai’r cwmni ym Mhrydain, Ewrop a’r "
    "Ymerodraeth, ceisiodd yr Unol Daleithiau yn 1907 a thynnu’n ôl yn fuan, yn rhannol oherwydd dynwaredwyr lleol; erbyn Awst 1906, bron heb hysbysebu, gwerthent 1,000 y mis; mewn achos llys yn 1911 dywedwyd bod yr olwynion i’w gweld ar bron bob car modur ar y ffordd; "
    "cyfenw o Lundain oedd Stepney, ar ôl y lle, ac aeth un o’r teulu i dde Cymru yn 1559; daeth y gangen honno’n "
    "dirfeddianwyr a barwniaid a datblygu Llanelli’n borthladd a chanolfan ddiwydiannol; rhoesant y maer cyntaf a "
    "thalu am arfbais y fwrdeistref yn 1912; roedd yr olwyn sbâr ar fathodyn y fwrdeistref, ac roedd patrwm sgwarog "
    "glas a melyn ar yr arfbais yn ailadrodd rhan o arfau’r Stepneys."),
   "https://www.worldwidewords.org/qa-ste5.html")

_c("f8a-grace-stepney", ("Grace’s Guide", "Grace’s Guide"), "Stepney Spare Motor Wheel",
   ("Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History"),
   ("Of Stepney Works, Llanelly, and 168 Great Portland Street, London; registered on 25 November 1906 to acquire "
    "patent rights for Great Britain and other countries and the business of Davies Brothers of Llanelly; its "
    "directors in the 1906 prospectus were Walter Budworth Jessop of Humber, Major John Albert Cole, Thomas Morris "
    "Davies and Walter Davies of Stepney Works, and Robert Lee Woods of Lloyds; in 1906 it was making 1,000 wheels a "
    "month with room to double that; in 1913 it advertised a flange wheel; later Stepney Tyres.",
    "O Waith Stepney, Llanelli, a 168 Great Portland Street, Llundain; cofrestrwyd ar 25 Tachwedd 1906 i brynu "
    "hawliau patent ym Mhrydain a gwledydd eraill a busnes Davies Brothers o Lanelli; ei gyfarwyddwyr ym mhrosbectws "
    "1906 oedd Walter Budworth Jessop o Humber, yr Uwchgapten John Albert Cole, Thomas Morris Davies a Walter Davies "
    "o Waith Stepney, a Robert Lee Woods o Lloyds; yn 1906 roedd yn gwneud 1,000 o olwynion y mis gyda lle i ddyblu "
    "hynny; yn 1913 hysbysebai olwyn fflans; wedyn Stepney Tyres."),
   "https://www.gracesguide.co.uk/Stepney_Spare_Motor_Wheel")

_c("f8a-lch-stepney", ("Llanelli Community Heritage", "Treftadaeth Gymunedol Llanelli"), "The Stepney Spare Wheel",
   ("Robert Protheroe Jones, Llanelli Community Heritage (2010)", "Robert Protheroe Jones, Treftadaeth Gymunedol Llanelli (2010)"),
   ("In the early days of motoring a spare wheel system was a significant contribution to the practicality and "
    "success of the new form of transport; the Stepney was only a ‘get you home’ accessory, not suitable for "
    "extended use, but it was widely adopted; the blue plaque at Highfield House, Tyisha, was sponsored by Communities "
    "First Glanmore and Tyisha.",
    "Yn nyddiau cynnar moduro roedd olwyn sbâr yn gyfraniad pwysig at wneud y drafnidiaeth newydd yn ymarferol ac yn "
    "llwyddiant; dim ond ategolyn ‘i’ch cael adref’ oedd y Stepney, nid i’w ddefnyddio’n hir, ond fe’i mabwysiadwyd "
    "yn eang; noddwyd y plac glas ar Highfield House, Tyisha, gan Gymunedau yn Gyntaf Glanmor a Thyisha."),
   "https://llanellich.org.uk/files/40-the-stepney-spare-wheel")

# ---------------------------------------------------------------- the Viking fleet in the Severn, 914
ADD["battle:archenfield914"] = dict(
    en=[
        "## The Land of Ergyng",
        "The land the raiders had come to plunder was one of the most Welsh corners of the south. Ergyng, which the English called Archenfield, lay between the Wye, the Worm and the Monnow. Lloyd counted it, with Ewias, among the outlying parts of the older Morgannwg, and though it lay so close to the gates of Hereford, it kept its Welsh customs and ways of thought as late as the end of the twelfth century.[[cite:f8a-lloyd-erging]]",
        "The saints of Wales were honoured all through it. Saint David had a great church at Much Dewchurch, and a group of churches along the winding banks of the Wye looked to Dyfrig. At the end of the eleventh century, the Book of Llandaf shows, sons still followed their fathers in the church livings of Archenfield, for the district was then altogether Welsh.[[cite:f8a-lloyd-erging]] There is fairly good evidence, Lloyd adds, that the early bishops of Llandaf held authority in Ergyng, which is how Bishop Cyfeiliog came to be there when the fleet arrived.[[cite:f8a-lloyd-915]]",
        "## The Lady of the Mercians",
        "The ransom of Cyfeiliog came in a dangerous time for the kingdoms of Wales. Across the border, Æthelflæd, daughter of Alfred, led and governed the Mercians with such energy that the Welsh and Irish chroniclers called her a queen. She had repaired the old walls of Chester, and she went on to build forts along her borders, some of them, Lloyd thought, on the western edge of Mercia facing Wales, as at Chirbury.[[cite:f8a-lloyd-915]]",
        "In the early summer of 916, a year after the fleet had gone, her army went into Brycheiniog, stormed a royal stronghold near Llyn Syfaddan and took the queen and a number of the court. The king was probably Tewdwr ab Elise.[[cite:g81-lloyd1-llangors]] His court on the lake was the crannog of Llan-gors, a royal site of the kings of Brycheiniog, built of brushwood and boulders inside lines of oak palisade, its timbers felled between AD 889 and 893.[[cite:d1s-mw-palace]]",
        "The same Tewdwr appears in the Book of Llandaf dealing with Bishop Llibio, who followed Cyfeiliog in 927 and died in 929.[[cite:f8a-lloyd-915]] The king whose island court was stormed in 916 and the bishop the Northmen had carried off in 915 belonged to one small world of Welsh kings and churchmen in the south-east.",
        "## A New Generation of Kings",
        "The kings who met these years were a new generation. Of the sons of Rhodri the Great, Merfyn had died in 904, Cadell in 909 or 910 and Anarawd in 916. Idwal the Bald, son of Anarawd, now ruled Gwynedd, and Hywel and Clydog, the sons of Cadell, ruled the south.[[cite:b3c-lloyd-sons-rhodri]] When Anarawd died, the Brut gave him the title he had earned, ‘king of the Britons’.[[cite:b3c-brut-914]]",
        "Hywel had married Elen, daughter of Llywarch ap Hyfaidd, the last of the old kings of Dyfed. When Clydog died, two years after the brothers went to Edward, Seisyllwg and Dyfed together made the kingdom of Deheubarth, from the Dyfi to the Tawe. In 928 Hywel went to Rome, and he alone of all the rulers of medieval Wales was remembered as ‘the Good’.[[cite:dn-lloyd1-hywel]]",
        "So the summer of the fleet stands at a turning point. The men of Ergyng and their neighbours had stood together against the raiders, Edward had bought back their bishop, and within a few years Hywel Dda, the king who spoke for peace and friendship with the English, would rule from the Dyfi to the Tawe.[[cite:b3c-lloyd-914,b3c-lloyd-edgar,dn-lloyd1-hywel]]",
    ],
    cy=[
        "## Gwlad Erging",
        "Roedd y wlad y daeth yr ysbeilwyr i’w hanrheithio yn un o gorneli mwyaf Cymreig y de. Gorweddai Erging, Archenfield i’r Saeson, rhwng Gwy, Worm a Mynwy. Cyfrifai Lloyd hi, gydag Ewias, ymhlith rhannau pellennig yr hen Forgannwg, ac er ei bod mor agos at byrth Henffordd, cadwodd ei harferion a’i ffordd Gymreig o feddwl hyd ddiwedd y ddeuddegfed ganrif.[[cite:f8a-lloyd-erging]]",
        "Câi saint Cymru eu parchu drwyddi draw. Roedd gan Dewi eglwys fawr yn Llanddewi Rhos Ceirion, Much Dewchurch, ac roedd cylch o eglwysi ar hyd glannau troellog Gwy yn arddel Dyfrig. Ar ddiwedd yr unfed ganrif ar ddeg, dengys Llyfr Llandaf, roedd meibion yn dal i ddilyn eu tadau ym mywoliaethau eglwysig Archenfield, oherwydd roedd y fro yn gwbl Gymreig bryd hynny.[[cite:f8a-lloyd-erging]] Mae tystiolaeth go dda, ychwanega Lloyd, fod gan esgobion cynnar Llandaf awdurdod yn Erging, a dyna sut roedd yr Esgob Cyfeiliog yno pan gyrhaeddodd y llynges.[[cite:f8a-lloyd-915]]",
        "## Arglwyddes y Mersiaid",
        "Daeth pridwerth Cyfeiliog mewn cyfnod peryglus i deyrnasoedd Cymru. Dros y ffin, arweiniodd a llywodraethodd Æthelflæd, merch Alfred, y Mersiaid mor egnïol nes i groniclwyr Cymru ac Iwerddon ei galw’n frenhines. Roedd wedi adfer hen furiau Caer, ac aeth ymlaen i godi caerau ar hyd ei ffiniau, rhai ohonynt, ym marn Lloyd, ar ymyl orllewinol Mersia yn wynebu Cymru, fel yn Chirbury.[[cite:f8a-lloyd-915]]",
        "Yn gynnar yn haf 916, flwyddyn wedi i’r llynges fynd, aeth ei byddin i Frycheiniog, ymosod ar gaer frenhinol ger Llyn Syfaddan a chipio’r frenhines a nifer o’r llys. Tewdwr ab Elise oedd y brenin, mae’n debyg.[[cite:g81-lloyd1-llangors]] Ei lys ar y llyn oedd crannog Llan-gors, safle brenhinol brenhinoedd Brycheiniog, wedi’i godi o frigau a meini y tu mewn i resi o balis derw, a’i goed wedi’u cwympo rhwng 889 a 893 OC.[[cite:d1s-mw-palace]]",
        "Mae’r un Tewdwr yn ymddangos yn Llyfr Llandaf yn ymwneud â’r Esgob Llibio, a ddilynodd Gyfeiliog yn 927 ac a fu farw yn 929.[[cite:f8a-lloyd-915]] Roedd y brenin yr ymosodwyd ar ei lys ar yr ynys yn 916 a’r esgob a gipiwyd gan y Llychlynwyr yn 915 yn perthyn i’r un byd bach o frenhinoedd ac eglwyswyr Cymreig yn y de-ddwyrain.",
        "## To newydd o frenhinoedd",
        "Roedd y brenhinoedd a wynebodd y blynyddoedd hyn yn do newydd. O feibion Rhodri Fawr, roedd Merfyn wedi marw yn 904, Cadell yn 909 neu 910 ac Anarawd yn 916. Idwal Foel, mab Anarawd, oedd bellach yn rheoli Gwynedd, a Hywel a Clydog, meibion Cadell, yn rheoli’r de.[[cite:b3c-lloyd-sons-rhodri]] Pan fu farw Anarawd, rhoes y Brut iddo’r teitl a enillodd, ‘brenin y Brytaniaid’.[[cite:b3c-brut-914]]",
        "Roedd Hywel wedi priodi Elen, merch Llywarch ap Hyfaidd, yr olaf o hen frenhinoedd Dyfed. Pan fu farw Clydog, ddwy flynedd wedi i’r brodyr fynd at Edward, daeth Seisyllwg a Dyfed ynghyd yn deyrnas Deheubarth, o Ddyfi i Dawe. Yn 928 aeth Hywel i Rufain, ac ef yn unig o holl reolwyr Cymru’r oesoedd canol a gofiwyd fel ‘y Da’.[[cite:dn-lloyd1-hywel]]",
        "Felly mae haf y llynges yn sefyll ar drobwynt. Roedd gwŷr Erging a’u cymdogion wedi sefyll gyda’i gilydd yn erbyn yr ysbeilwyr, roedd Edward wedi prynu eu hesgob yn ôl, ac ymhen ychydig flynyddoedd byddai Hywel Dda, y brenin a siaradai dros heddwch a chyfeillgarwch â’r Saeson, yn rheoli o Ddyfi i Dawe.[[cite:b3c-lloyd-914,b3c-lloyd-edgar,dn-lloyd1-hywel]]",
    ],
)

# ---------------------------------------------------------------- Owain in Gorwennydd, c. 960
ADD["battle:gorwennydd960"] = dict(
    en=[
        "## The Land Beyond the Tawe",
        "To see what Owain reached for when he crossed the river, it helps to look at the land itself. Morgannwg was said to be a land of seven cantrefs, and Gorfynydd was the westernmost of them, stretching along the coast from the mouth of the Tawe to the mouth of the Thaw. Lloyd thought its name, as the Red Book gives it, might mean the land beyond the mountain, as seen from Gower, and he noted the other forms Gorenydd and Gorwennydd.[[cite:f8a-lloyd-gorfynydd]]",
        "Like the other cantrefs on the sea, it had its fertile strip along the coast and behind it a wide stretch of mountain and forest. The bro, the lowland, was thickly peopled, while the blaenau, the mountain glens, were left to the grazing cattle and the hunter.[[cite:f8a-lloyd-gorfynydd]]",
        "## Margam and Llanilltud",
        "Gorfynydd held two of the great churches of the south: Margam, and Llanilltud Fawr, the rich foundation that kept the traditions of Illtud’s day with dignity. Their wheel crosses, covered with fine plait-work, show that in the ninth and tenth centuries Gorfynydd had a school of stone carvers of real skill, at work in Owain’s own lifetime.[[cite:f8a-lloyd-gorfynydd]]",
        "One cross at Llanilltud speaks in the voice of a king: ‘In the name of God the Father and the Holy Spirit, Houelt set up this cross for the soul of his father Res.’ Lloyd took Houelt to be Hywel ap Rhys of Glywysing, and thought Llanilltud may well have been a royal burying place, for its abbot was one of the three great churchmen of the diocese of Llandaf.[[cite:f8a-lloyd-gorfynydd]]",
        "## The House of Morgan",
        "The land Owain raided belonged to a strong family. Morgan Hen had followed his father Owain ap Hywel in about 930. His brother Gruffudd was king in Gower, and another brother, Cadwgon, was lord of the district of Margam in about 940. Between 931 and 956 Morgan often witnessed the grants of English kings, usually in company with Hywel Dda, the father of the Owain who now crossed the Tawe.[[cite:f8a-wcd-morganhen]]",
        "Morgan’s death is recorded in the Welsh chronicles, the true year being 974, and Bartrum thought he lived to about eighty-five. The Book of Llandaf names his sons as Owain, Idwallon, Cadell and Cynfyn.[[cite:f8a-wcd-morganhen]] His long reign outlasted the raid by fourteen years.",
        "## Einion ab Owain",
        "The push eastward was carried on by Owain’s son Einion. In 970 and again in 977 he laid waste the plains of Gower. In 983 he was attacked by Ælfhere, earl of Mercia, and by Hywel ab Ieuaf of Gwynedd, and drove them back with great slaughter.[[cite:f8a-wcd-einion]]",
        "The next year, 984, the uchelwyr, the noblemen of Gwent, fell on him and killed him. Lloyd saw it as the men of Gwent standing up for the freedom of their own province. Owain was by then too old for the hard labours of a Welsh king, and his place was taken by his son Maredudd, who proved himself by winning Gwynedd.[[cite:f8a-lloyd-einion]]",
        "Einion was the father of Edwin, Tewdwr and Cadell, and perhaps of Gwenllian, the wife of Elystan Glodrydd, and his son Cadell was the grandfather of Rhys ap Tewdwr.[[cite:f8a-wcd-einion]] So the raid over the Tawe in 960 belongs to the story of the house that would give Deheubarth one of its greatest kings, and Morgannwg kept its own kings beside it.",
    ],
    cy=[
        "## Y wlad y tu hwnt i Dawe",
        "I weld beth yr estynnodd Owain amdano wrth groesi’r afon, mae’n help edrych ar y wlad ei hun. Dywedid bod Morgannwg yn wlad saith cantref, a Gorfynydd oedd y mwyaf gorllewinol ohonynt, yn ymestyn ar hyd y glannau o aber Tawe i aber Ddawan. Credai Lloyd y gallai ei enw, fel y mae yn y Llyfr Coch, olygu’r wlad y tu hwnt i’r mynydd, o Ŵyr, a nododd y ffurfiau eraill Gorenydd a Gorwennydd.[[cite:f8a-lloyd-gorfynydd]]",
        "Fel y cantrefi eraill ar y môr, roedd ganddo ei lain ffrwythlon ar hyd y glannau a’r tu ôl iddi ehangder o fynydd a fforest. Roedd y fro yn boblog, a’r blaenau, cymoedd y mynydd, wedi’u gadael i’r gwartheg pori a’r heliwr.[[cite:f8a-lloyd-gorfynydd]]",
        "## Margam a Llanilltud",
        "Yng Ngorfynydd roedd dwy o eglwysi mawr y de: Margam, a Llanilltud Fawr, y sefydliad cyfoethog a gadwai draddodiadau dyddiau Illtud ag urddas. Mae eu croesau olwyn, yn llawn gwaith plethedig cain, yn dangos bod gan Orfynydd yn y nawfed a’r ddegfed ganrif ysgol o seiri maen gwirioneddol fedrus, wrth eu gwaith yn oes Owain ei hun.[[cite:f8a-lloyd-gorfynydd]]",
        "Mae un groes yn Llanilltud yn siarad â llais brenin: ‘Yn enw Duw Dad a’r Ysbryd Glân, cododd Houelt y groes hon dros enaid ei dad Res.’ Credai Lloyd mai Hywel ap Rhys o Glywysing oedd Houelt, ac y gallai Llanilltud fod yn fan claddu brenhinol, oherwydd roedd ei habad yn un o dri phrif eglwyswr esgobaeth Llandaf.[[cite:f8a-lloyd-gorfynydd]]",
        "## Tŷ Morgan",
        "Roedd y wlad a anrheithiodd Owain yn eiddo i deulu cryf. Roedd Morgan Hen wedi dilyn ei dad Owain ap Hywel tua 930. Roedd ei frawd Gruffudd yn frenin yng Ngŵyr, a brawd arall, Cadwgon, yn arglwydd ardal Margam tua 940. Rhwng 931 a 956 byddai Morgan yn aml yn tystio i grantiau brenhinoedd Lloegr, gan amlaf yng nghwmni Hywel Dda, tad yr Owain a groesodd Dawe yn awr.[[cite:f8a-wcd-morganhen]]",
        "Cofnodir marw Morgan yng nghronicl Cymru, a’r flwyddyn gywir yw 974, a chredai Bartrum iddo fyw hyd tua phump a phedwar ugain oed. Enwa Llyfr Llandaf ei feibion yn Owain, Idwallon, Cadell a Chynfyn.[[cite:f8a-wcd-morganhen]] Parhaodd ei deyrnasiad hir bedair blynedd ar ddeg wedi’r cyrch.",
        "## Einion ab Owain",
        "Mab Owain, Einion, a barhaodd y gwthio tua’r dwyrain. Yn 970 ac eto yn 977 anrheithiodd wastadeddau Gŵyr. Yn 983 ymosododd Ælfhere, iarll Mersia, a Hywel ab Ieuaf o Wynedd arno, a gyrrodd hwy’n ôl â lladdfa fawr.[[cite:f8a-wcd-einion]]",
        "Y flwyddyn wedyn, 984, ymosododd uchelwyr Gwent arno a’i ladd. Gwelai Lloyd hyn fel gwŷr Gwent yn sefyll dros ryddid eu talaith eu hunain. Roedd Owain erbyn hynny yn rhy hen i lafur caled brenin Cymreig, a chymerodd ei fab Maredudd ei le, a brofodd ei werth drwy ennill Gwynedd.[[cite:f8a-lloyd-einion]]",
        "Roedd Einion yn dad i Edwin, Tewdwr a Chadell, ac efallai i Wenllian, gwraig Elystan Glodrydd, a’i fab Cadell oedd taid Rhys ap Tewdwr.[[cite:f8a-wcd-einion]] Felly mae’r cyrch dros Dawe yn 960 yn rhan o hanes y tŷ a fyddai’n rhoi i Ddeheubarth un o’i brenhinoedd mwyaf, a chadwodd Morgannwg ei brenhinoedd ei hun wrth ei ochr.",
    ],
)

# ---------------------------------------------------------------- Tywyn raided, c. 963
ADD["battle:tywyn963"] = dict(
    en=[
        "## The Sandy Plain of Meirionydd",
        "The church that outlived the raid stood in one of the few rich lowlands of a mountain cantref. Where the Dysynni spreads out before it is lost in Cardigan Bay lay Tywyn Meirionydd, the Sandy Plain of Meirionydd, where Cadfan founded his church. Lloyd judged that Tywyn was inferior in importance to none but the two cathedral churches of North Wales.[[cite:f8a-lloyd-tywyn]]",
        "It was the mother church of the whole commote of Ystumanner, it had an abbot in the twelfth century, and in the days of Edward I it was still held by a number of clergy. The Dysynni divided the cantref into the two commotes of Talybont and Ystumanner, and while it is not easy to say where its lords had their chief seat, Tywyn was the spiritual centre of the district in the days of its independence.[[cite:f8a-lloyd-tywyn]]",
        "Ystumanner can be placed at Llanfihangel-y-Pennant, where the fortified rock of Castell y Bere stands, and there is a mound at Talybont near Llanegryn, perhaps marking the old seats of the lords of Meirionydd. History speaks too of castles at Cynfael near Tywyn and at Cymer near Dolgellau.[[cite:f8a-lloyd-tywyn]]",
        "## Abbot Morfran and Castell Cynfael",
        "Almost two hundred years after the raid, the church was again caught up in war, this time among the princes of Gwynedd. In 1147 Hywel ab Owain Gwynedd and his brother Cynan came against their uncle Cadwaladr, lord of Meirionydd, and Morfran, abbot of Tywyn, held the castle of Cynfael near the church for Cadwaladr.[[cite:mix5-owen-cadfan,f8a-lloyd-tywyn]] Hywel took Meirionydd and burned Cynfael, and he later sang of his love for the sea-strand of Meirionydd.[[cite:r3a-lloyd2-meirionydd]]",
        "Ann Parry Owen thinks Llywelyn Fardd’s great poem to Cadfan was made soon after, probably at Morfran’s asking, to remind the new lord how much the church meant.[[cite:mix5-owen-cadfan]] It praises Cadfan’s relics, a Gospel Book and a crozier of ever new miracles that stops enemies killing one another, and the abbot who rewarded poets well, for at Tywyn there was ‘peace and mead borne in vessels, and easy converse exchanged with a bard’.[[cite:mix5-owen-cadfan,f8a-lloyd-tywyn]] The poet prayed for the place as well as praising it: ‘Prosper may its turf and its corn and its seed.’[[cite:f8a-lloyd-tywyn]]",
        "Cadfan’s well at Tywyn was known for healing skin ailments, and Dafydd ap Gwilym, two centuries later, swore ‘by the image of Cadfan’.[[cite:mix5-owen-cadfan]]",
        "## Raid After Raid",
        "The raid of 963 was one of many. Holyhead was sacked in 961 and Tywyn in 963, Aberffraw in 968, Penmon in 971 and Clynnog in 978. St Davids was struck in 982, 988 and 999, and in 988 Llanbadarn Fawr, Llandudoch, Llanilltud and Llancarfan were laid waste together.[[cite:b3c-lloyd-searovers]]",
        "The Welsh kings answered as they could. Maredudd ab Owain, who held north and south together from 986 to 999, faced both the English and the Norse with a bold front and, in his dealings with the sea-rovers, redeemed their captives by paying a large ransom.[[cite:b3c-lloyd-maredudd]] For the times, Lloyd judged, he was a man of mark, not undeserving of the title the chronicles gave him, ‘most famous king of the Britons’.[[cite:b3c-lloyd-maredudd]] Through all of it the clas of Tywyn lived on, and the church whose glory Llywelyn Fardd sang still keeps Cadfan’s name and Cadfan’s stone.",
    ],
    cy=[
        "## Tywyn Meirionydd",
        "Safai’r eglwys a oroesodd y cyrch yn un o’r ychydig iseldiroedd cyfoethog mewn cantref mynyddig. Lle mae Dysynni’n ymledu cyn diflannu i Fae Ceredigion roedd Tywyn Meirionydd, lle sefydlodd Cadfan ei eglwys. Barnai Lloyd nad oedd Tywyn yn is o ran pwysigrwydd na’r un eglwys ond dwy eglwys gadeiriol Gogledd Cymru.[[cite:f8a-lloyd-tywyn]]",
        "Hi oedd mam-eglwys cwmwd Ystumanner i gyd, roedd ganddi abad yn y ddeuddegfed ganrif, ac yn nyddiau Edward I roedd yn dal yn nwylo nifer o glerigwyr. Rhannai Dysynni’r cantref yn ddau gwmwd, Talybont ac Ystumanner, ac er nad yw’n hawdd dweud ble roedd prif lys ei arglwyddi, Tywyn oedd canolfan ysbrydol y fro yn nyddiau ei hannibyniaeth.[[cite:f8a-lloyd-tywyn]]",
        "Gellir lleoli Ystumanner yn Llanfihangel-y-Pennant, lle saif craig gaerog Castell y Bere, ac mae tomen yn Nhalybont ger Llanegryn, a allai nodi hen lysoedd arglwyddi Meirionydd. Mae hanes yn sôn hefyd am gestyll yng Nghynfael ger Tywyn ac yn y Cymer ger Dolgellau.[[cite:f8a-lloyd-tywyn]]",
        "## Yr Abad Morfran a Chastell Cynfael",
        "Bron ddau can mlynedd wedi’r cyrch, cafodd yr eglwys ei dal eto mewn rhyfel, y tro hwn rhwng tywysogion Gwynedd. Yn 1147 daeth Hywel ab Owain Gwynedd a’i frawd Cynan yn erbyn eu hewythr Cadwaladr, arglwydd Meirionydd, a daliodd Morfran, abad Tywyn, gastell Cynfael ger yr eglwys dros Gadwaladr.[[cite:mix5-owen-cadfan,f8a-lloyd-tywyn]] Enillodd Hywel Feirionydd a llosgi Cynfael, ac yn ddiweddarach canodd am ei gariad at draeth Meirionydd.[[cite:r3a-lloyd2-meirionydd]]",
        "Cred Ann Parry Owen i gerdd fawr Llywelyn Fardd i Gadfan gael ei llunio’n fuan wedyn, ar gais Morfran mae’n debyg, i atgoffa’r arglwydd newydd gymaint oedd gwerth yr eglwys.[[cite:mix5-owen-cadfan]] Mae’n moli creiriau Cadfan, Llyfr Efengylau a bagl o wyrthiau newydd beunydd sy’n atal gelynion rhag lladd ei gilydd, a’r abad a wobrwyai feirdd yn hael, oherwydd yn Nhywyn roedd heddwch a medd mewn llestri, a sgwrs rwydd â bardd.[[cite:mix5-owen-cadfan,f8a-lloyd-tywyn]] Gweddïodd y bardd dros y lle yn ogystal â’i foli, am lwyddiant i’w thywarch, ei hŷd a’i had.[[cite:f8a-lloyd-tywyn]]",
        "Roedd ffynnon Cadfan yn Nhywyn yn enwog am wella clefydau’r croen, a thyngai Dafydd ap Gwilym, ddwy ganrif yn ddiweddarach, ‘i ddelw Cadfan’.[[cite:mix5-owen-cadfan]]",
        "## Cyrch ar ôl cyrch",
        "Un o lawer oedd cyrch 963. Ysbeiliwyd Caergybi yn 961 a Thywyn yn 963, Aberffraw yn 968, Penmon yn 971 a Chlynnog yn 978. Trawyd Tyddewi yn 982, 988 a 999, ac yn 988 anrheithiwyd Llanbadarn Fawr, Llandudoch, Llanilltud a Llancarfan gyda’i gilydd.[[cite:b3c-lloyd-searovers]]",
        "Atebodd brenhinoedd Cymru orau y gallent. Safodd Maredudd ab Owain, a ddaliodd y gogledd a’r de ynghyd o 986 hyd 999, yn eofn yn erbyn y Saeson a’r Llychlynwyr, ac yn ei ymwneud â’r môr-ladron prynodd eu caethion yn ôl drwy dalu pridwerth mawr.[[cite:b3c-lloyd-maredudd]] Yn ei oes, barnai Lloyd, roedd yn ŵr o bwys, yn haeddu’r teitl a roes y croniclau iddo, ‘brenin enwocaf y Brytaniaid’.[[cite:b3c-lloyd-maredudd]] Drwy’r cyfan bu clas Tywyn fyw, ac mae’r eglwys y canodd Llywelyn Fardd ei gogoniant yn dal i gadw enw Cadfan a maen Cadfan.",
    ],
)

# ---------------------------------------------------------------- Mynachlog-ddu
ADD["town:town-mynachlog-ddu"] = dict(
    en=[
        "## Gors Fawr and the Golden Road",
        "Long before Waldo wrote of the wall of his boyhood, these hills were a place of meeting and of memory. On the common at Mynachlog-ddu stands Gors Fawr, a ring of sixteen stones about 22 metres across, with two taller stones standing apart to the north-east. One idea is that those two stones pointed to the rising of the sun and moon over the Preseli ridge on key days of the year, such as midwinter and midsummer.[[cite:sn-pcnp-gorsfawr]]",
        "Above the village runs the Golden Road, an old way along the top of the ridge said to be some five thousand years old. It passes the Bronze Age cairns of Foel Eryr, Foel Feddau and Carn Bica, the ring of stones called Bedd Arthur, said to be the resting place of King Arthur, and Carn Menyn, traditionally the source of the stone of Stonehenge’s inner ring.[[cite:g44-pcnp-goldenroad]]",
        "The rocks of Carn Menyn have a voice of their own. A study by the Royal College of Art tested thousands of stones on the ridge and found that a high proportion ring when they are struck: ‘they ring just like a bell’, said Paul Devereux, who led the work.[[cite:g44-bbc-ringingrocks]]",
        "## Saint Dogfael",
        "The parish church carries the name of one of the saints of the age of Cunedda. The Welsh genealogies make Dogfael a son of Ithel ap Ceredig ap Cunedda Wledig. No account of his life survives, but his churches show where he worked: almost all are in Pembrokeshire, at Llandudoch on the Teifi, Capel Degwel near by, St Dogwells between Haverfordwest and Fishguard, Meline and Mynachlog-ddu itself.[[cite:ps-dogfael,g62-lbs-dogfael]]",
        "His chief church at Llandudoch became the abbey of St Dogmaels, of the Tironian order of reformed Benedictines, the house that owned this upland grange.[[cite:g62-lbs-dogfael]] Though so little is known of him, the Lives of the British Saints says, ‘he must have been a person of considerable importance in his day’, and his name crossed the sea to Brittany, where he is patron of Saint-Domineuc.[[cite:g62-lbs-dogfael]]",
        "## Why the Gates Fell",
        "The farmers who followed Twm Carnabwth to Efail-wen had hard reasons. Toll-gates stood on small country roads, and it was impossible to travel far without paying, a lot and often: five pence for a horse and cart, nine pence for twelve cattle, five pence for twelve sheep.[[cite:g41-stdavids-rebecca]] The new gates raised the cost of bringing in the lime that farmers needed for their fields.[[cite:rr-pack]]",
        "What began at Efail-wen spread across the south-west. About 250 toll-houses and gates were destroyed, and a government inquiry, reporting in the spring of 1844, led to tighter control of the turnpike trusts of Wales.[[cite:g03-bangor-rebecca]] A change in the law that year eased the burden of the gates, and the riots came to an end.[[cite:g03-pcw-rebecca]]",
        "## Waldo Remembered",
        "Waldo came home to Pembrokeshire in 1950 and taught in its schools and evening classes for the rest of his working life.[[cite:g54-dwb-waldo]] After his death in 1971, the bluestone on Rhos-fach common was unveiled on 20 May 1978 by his niece, Eluned Richards, before a great gathering, and on his birthday, 30 September 2010, a plaque was set beside it to explain it to visitors.[[cite:p5-waldo-stone]] So the stone of the Preseli, the saint of the parish, the gate of Rebecca and the poet’s schoolyard all stand within a few miles of one another, in the high village of the monks’ black grange.",
    ],
    cy=[
        "## Gors Fawr a’r Ffordd Aur",
        "Ymhell cyn i Waldo sôn am fur ei febyd, roedd y bryniau hyn yn fan cyfarfod a chofio. Ar y comin ym Mynachlog-ddu saif Gors Fawr, cylch o un ar bymtheg o feini tua 22 metr ar draws, gyda dau faen talach yn sefyll ar wahân i’r gogledd-ddwyrain. Un syniad yw bod y ddau faen hynny’n pwyntio at godiad yr haul a’r lleuad dros grib y Preseli ar ddyddiau allweddol y flwyddyn, megis canol gaeaf a chanol haf.[[cite:sn-pcnp-gorsfawr]]",
        "Uwchben y pentref mae’r Ffordd Aur, hen ffordd ar hyd pen y grib y dywedir ei bod tua phum mil o flynyddoedd oed. Mae’n mynd heibio i garneddau Oes yr Efydd ar Foel Eryr, Foel Feddau a Charn Bica, y cylch cerrig a elwir Bedd Arthur, y dywedir mai yno y gorwedd y Brenin Arthur, a Charn Menyn, ffynhonnell draddodiadol meini cylch mewnol Côr y Cewri.[[cite:g44-pcnp-goldenroad]]",
        "Mae gan greigiau Carn Menyn eu llais eu hunain. Profodd astudiaeth gan y Coleg Celf Brenhinol filoedd o gerrig ar y grib a chael bod cyfran uchel yn canu wrth eu taro: ‘maen nhw’n canu’n union fel cloch’, meddai Paul Devereux, a arweiniodd y gwaith.[[cite:g44-bbc-ringingrocks]]",
        "## Sant Dogfael",
        "Mae eglwys y plwyf yn dwyn enw un o saint oes Cunedda. Gwna’r achau Cymreig Ddogfael yn fab i Ithel ap Ceredig ap Cunedda Wledig. Nid oes hanes o’i fywyd wedi goroesi, ond mae ei eglwysi’n dangos ble bu’n gweithio: maent bron i gyd yn Sir Benfro, yn Llandudoch ar Deifi, Capel Degwel gerllaw, Llandegwel rhwng Hwlffordd ac Abergwaun, Meline a Mynachlog-ddu ei hun.[[cite:ps-dogfael,g62-lbs-dogfael]]",
        "Daeth ei brif eglwys yn Llandudoch yn abaty Llandudoch, o urdd Tiron o Fenedictiaid diwygiedig, y tŷ a oedd yn berchen ar y faenor fynyddig hon.[[cite:g62-lbs-dogfael]] Er mor brin yw’r hyn a wyddys amdano, dywed Lives of the British Saints fod yn rhaid ei fod yn ŵr o gryn bwys yn ei ddydd, ac aeth ei enw dros y môr i Lydaw, lle mae’n nawddsant Saint-Domineuc.[[cite:g62-lbs-dogfael]]",
        "## Pam y syrthiodd y clwydi",
        "Roedd gan y ffermwyr a ddilynodd Twm Carnabwth i Efail-wen resymau caled. Safai tollbyrth ar ffyrdd bach y wlad, ac roedd yn amhosibl teithio ymhell heb dalu, llawer ac yn aml: pum ceiniog am geffyl a chert, naw ceiniog am ddeuddeg o wartheg, pum ceiniog am ddeuddeg o ddefaid.[[cite:g41-stdavids-rebecca]] Cododd y clwydi newydd gost cludo’r calch yr oedd ei angen ar y ffermwyr i’w caeau.[[cite:rr-pack]]",
        "Lledodd yr hyn a ddechreuodd yn Efail-wen ar draws y de-orllewin. Dinistriwyd tua 250 o dollai a chlwydi, ac arweiniodd ymchwiliad gan y llywodraeth, a adroddodd yng ngwanwyn 1844, at reoli tyrpegau Cymru’n dynnach.[[cite:g03-bangor-rebecca]] Ysgafnhaodd newid yn y gyfraith y flwyddyn honno faich y clwydi, a daeth y terfysgoedd i ben.[[cite:g03-pcw-rebecca]]",
        "## Cofio Waldo",
        "Daeth Waldo adref i Sir Benfro yn 1950 a bu’n dysgu yn ei hysgolion a’i dosbarthiadau nos am weddill ei oes waith.[[cite:g54-dwb-waldo]] Wedi ei farw yn 1971, dadorchuddiwyd y garreg las ar gomin Rhos-fach ar 20 Mai 1978 gan ei nith, Eluned Richards, o flaen torf fawr, ac ar ei ben-blwydd, 30 Medi 2010, gosodwyd plac wrth ei hochr i’w hegluro i ymwelwyr.[[cite:p5-waldo-stone]] Felly mae maen y Preseli, sant y plwyf, clwyd Beca ac iard ysgol y bardd i gyd o fewn ychydig filltiroedd i’w gilydd, ym mhentref uchel maenor ddu’r mynaich.",
    ],
)

# ---------------------------------------------------------------- Steve Jones
ADD["person:steve-jones"] = dict(
    en=[
        "## The Reith Lectures",
        "The boy from Aberystwyth who read his way through the town library grew into one of the great explainers of his time. Before he settled in London he had worked at universities in the United States, Australia and Africa, and in 1991 the BBC chose him to give its Reith Lectures, the most famous lectures on British radio.[[cite:f8a-penguin-sjones]]",
        "His lectures became his book The Language of the Genes, which won the Rhône-Poulenc Science Book Prize in 1994, and his next book, In the Blood, was shortlisted for the same prize in 1997. In 1996 he presented a BBC television series on human genetics and evolution, and in 1997 the Royal Society gave him its Faraday Medal for the public understanding of science.[[cite:f8a-penguin-sjones]]",
        "## Books for Every Reader",
        "He went on writing for readers who were not scientists. Y: The Descent of Men looked at the chromosome that makes men, and Darwin’s Island followed Darwin’s work at home in England, beyond the Origin of Species. The Single Helix gathered a hundred easy pieces about science, and The Serpent’s Promise retold the Bible as science, the first scientific textbook of all, as he put it.[[cite:f8a-hachette-sjones]]",
        "In No Need for Geniuses he turned to Paris in the time of the French Revolution, then the world capital of science, where its scholars laid the foundations of modern physics, chemistry and biology. In Here Comes the Sun he wrote of the star that drives the weather, shapes the land and feeds every living thing.[[cite:f8a-hachette-sjones]]",
        "## Reviewing Science at the BBC",
        "His standing in both science and broadcasting brought him a rare task. In 2010 the BBC Trust, the BBC’s governing body, asked him to lead a review of the corporation’s science coverage, choosing him for his academic record, his knowledge of the media and his reputation among scientists.[[cite:f8a-pw-bbcreview]]",
        "His report, published in July 2011, found the BBC’s science output ‘of high quality’, and monitoring by Imperial College found no significant errors of fact. He recommended a Science Editor and a regular internal committee, and the Trust said it would support both.[[cite:f8a-reg-bbcreview]]",
        "## Following Darwin",
        "Darwin runs through his writing like a thread. Almost Like a Whale retold the Origin of Species chapter by chapter in the light of modern science, Darwin’s Island turned to the work Darwin did at home in England, and his book on coral followed Darwin and Captain Cook across the oceans.[[cite:g59-guardian-whale,f8a-hachette-sjones,f8a-hachette-coral]]",
        "## The Captain’s Coral",
        "For all his years in London, the sea captains of Cardigan Bay stayed with him. His book Coral opens with the coral brooch that his sea captain grandfather brought back across the Indian Ocean as a gift for his wife, which lay beside him as he wrote.[[cite:f8a-hachette-sjones]] The book reaches out from there to the human genome, cloning and the hope of cures for cancer and inherited disease, to oil and the carbon trade and the weather, and it ends with a warning that the damaged reefs, and humankind with them, may be near a point of no return.[[cite:f8a-hachette-coral]] From that one brooch the book travels with Darwin and Captain Cook to the reefs of the world, and it is a fitting picture of the man: a scientist of world rank whose story still starts with the family of mariners on the coast of Ceredigion.",
    ],
    cy=[
        "## Darlithoedd Reith",
        "Tyfodd y bachgen o Aberystwyth a ddarllenodd ei ffordd drwy lyfrgell y dref yn un o egluryddion mawr ei oes. Cyn ymsefydlu yn Llundain roedd wedi gweithio mewn prifysgolion yn yr Unol Daleithiau, Awstralia ac Affrica, ac yn 1991 dewisodd y BBC ef i draddodi ei Darlithoedd Reith, darlithoedd enwocaf radio Prydain.[[cite:f8a-penguin-sjones]]",
        "Daeth ei ddarlithoedd yn llyfr The Language of the Genes, a enillodd Wobr Llyfr Gwyddoniaeth Rhône-Poulenc yn 1994, a chyrhaeddodd ei lyfr nesaf, In the Blood, restr fer yr un wobr yn 1997. Yn 1996 cyflwynodd gyfres deledu i’r BBC ar eneteg ac esblygiad dyn, ac yn 1997 rhoes y Gymdeithas Frenhinol iddo ei Medal Faraday am helpu’r cyhoedd i ddeall gwyddoniaeth.[[cite:f8a-penguin-sjones]]",
        "## Llyfrau i bob darllenydd",
        "Daliodd ati i ysgrifennu i ddarllenwyr nad oeddent yn wyddonwyr. Edrychodd Y: The Descent of Men ar y cromosom sy’n gwneud dynion, a dilynodd Darwin’s Island waith Darwin gartref yn Lloegr, y tu hwnt i’r Origin of Species. Casglodd The Single Helix gant o ysgrifau hawdd am wyddoniaeth, ac ailadroddodd The Serpent’s Promise y Beibl fel gwyddoniaeth, y gwerslyfr gwyddonol cyntaf oll, meddai yntau.[[cite:f8a-hachette-sjones]]",
        "Yn No Need for Geniuses trodd at Baris adeg y Chwyldro Ffrengig, prifddinas gwyddoniaeth y byd bryd hynny, lle gosododd ei hysgolheigion sylfeini ffiseg, cemeg a bioleg heddiw. Yn Here Comes the Sun ysgrifennodd am y seren sy’n gyrru’r tywydd, yn llunio’r tir ac yn bwydo pob peth byw.[[cite:f8a-hachette-sjones]]",
        "## Adolygu gwyddoniaeth y BBC",
        "Daeth ei safle ym myd gwyddoniaeth a darlledu â gorchwyl prin iddo. Yn 2010 gofynnodd Ymddiriedolaeth y BBC, corff llywodraethol y BBC, iddo arwain adolygiad o waith gwyddoniaeth y gorfforaeth, gan ei ddewis am ei record academaidd, ei wybodaeth o’r cyfryngau a’i enw da ymhlith gwyddonwyr.[[cite:f8a-pw-bbcreview]]",
        "Cafodd ei adroddiad, a gyhoeddwyd yng Ngorffennaf 2011, fod gwaith gwyddoniaeth y BBC ‘o safon uchel’, ac ni chafodd gwaith monitro Coleg Imperial unrhyw wallau ffeithiol o bwys. Argymhellodd Olygydd Gwyddoniaeth a phwyllgor mewnol cyson, a dywedodd yr Ymddiriedolaeth y byddai’n cefnogi’r ddau.[[cite:f8a-reg-bbcreview]]",
        "## Dilyn Darwin",
        "Mae Darwin yn rhedeg drwy ei waith fel edau. Ailadroddodd Almost Like a Whale yr Origin of Species bennod wrth bennod yng ngoleuni gwyddoniaeth heddiw, trodd Darwin’s Island at y gwaith a wnaeth Darwin gartref yn Lloegr, a dilynodd ei lyfr ar gwrel Darwin a’r Capten Cook ar draws y cefnforoedd.[[cite:g59-guardian-whale,f8a-hachette-sjones,f8a-hachette-coral]]",
        "## Cwrel y capten",
        "Er ei holl flynyddoedd yn Llundain, arhosodd capteiniaid llongau Bae Ceredigion gydag ef. Mae ei lyfr Coral yn agor â’r tlws cwrel a ddaeth ei daid, capten llong, yn ôl dros Gefnfor India yn rhodd i’w wraig, ac a orweddai wrth ei ochr wrth iddo ysgrifennu.[[cite:f8a-hachette-sjones]] Mae’r llyfr yn estyn oddi yno at y genom dynol, clonio a’r gobaith am wellhad i ganser a chlefydau etifeddol, at olew a’r fasnach garbon a’r tywydd, ac mae’n gorffen â rhybudd y gall y riffiau a niweidiwyd, a dynolryw gyda hwy, fod yn agos at fan dim troi’n ôl.[[cite:f8a-hachette-coral]] O’r un tlws hwnnw mae’r llyfr yn teithio gyda Darwin a’r Capten Cook i riffiau’r byd, ac mae’n ddarlun addas o’r dyn: gwyddonydd o fri byd-eang y mae ei stori’n dal i ddechrau gyda’r teulu o forwyr ar arfordir Ceredigion.",
    ],
)

# ---------------------------------------------------------------- St Dunstan's Classbook
ADD["book:classbook"] = dict(
    en=[
        "## Easter Among the Britons",
        "The Easter tables in the Book of Commoneus were not a dry exercise. Only a generation before, the churches of Wales had changed the way they reckoned Easter. In 768, says the only sure record, ‘Easter was altered among the Britons’, the work of Elfoddw, ‘the man of God’, a scholar who had studied the works of Bede.[[cite:bk3-lloyd-easter]]",
        "Elfoddw lived on for more than forty years after the change and died in 809 as chief bishop in the land of Gwynedd, and Nennius called himself his disciple.[[cite:bk3-lloyd-easter]] The tables of 817 to 835 were drawn up less than ten years after his death, in a school that was still working through the learning he had brought home to Wales.",
        "## Sister Books of the Same Schools",
        "The Classbook is not alone. Lloyd pointed to manuscripts of Ovid, of the poet Juvencus and of Martianus Capella, with many words explained in the Old Welsh of the ninth century, as proof that the studies of the Welsh monks ‘ranged over a fairly wide field’.[[cite:bk3-lloyd-glosses]]",
        "The Juvencus manuscript at Cambridge, a Gospel story in Latin verse, was written in Wales after about 850 by a main scribe who signed in Old Welsh, ‘a prayer for Núadu’, and thirteen later hands added notes in Latin, Old Welsh and Old Irish.[[cite:i6-cudl-juvencus]] In its margins were written the Juvencus Nine and the Juvencus Three, the oldest Welsh poems that survive in any manuscript.[[cite:g30-cul-juvencus]] One of its later scribes hid a Welsh name, Cymelliauc, in a code of Greek letters, and Edward Lhuyd once cut the Juvencus Three out of the margins; the pieces were found among his papers and put back.[[cite:g30-cul-juvencus]] Juvencus himself was a Spanish priest of noble family who turned the four Gospels into Latin verse in the reign of Constantine.[[cite:i6-jerome-juvencus]]",
        "Older still is the Welsh written about 800 in the margins of the Lichfield Gospels, the Book of Saint Chad, while it lay at Teilo’s church, where grants of land were set down in the gospel book itself.[[cite:bk3-huws-five,bk3b-lloyd1-chad]]",
        "## The Computus Fragment",
        "The Easter learning of the Classbook has a Welsh cousin. The Computus Fragment is a short treatise in Old Welsh on how to use two astronomical tables, and Sir Ifor Williams’s study of it is counted the best example of his skill, for it needed a wide knowledge of the language and a clear grasp of the science behind it.[[cite:bk3-ifor-dwb]] It shows that the reckoning of time and the moon could be taught in Welsh, as the Classbook’s own teacher taught weights and measures.",
        "## Three Hundred Quiet Years",
        "Books like these are rare because so few survived. Daniel Huws writes that for more than three hundred years after the Juvencus verses, manuscripts give nothing more substantial in Welsh than short fragments and glosses, until around the middle of the thirteenth century books in Welsh ‘crowd in’, more than fifty of them from about 1250 to 1350.[[cite:bk3-huws-five]]",
        "Wales kept no unbroken libraries, he notes, unless at St Davids, where most of the books seem to have been lost soon after the Reformation, though fine Insular script was still being written at Llanbadarn Fawr about 1100.[[cite:bk3-huws-five]] That is what makes the Book of Commoneus so precious: a Welsh schoolbook that crossed to Glastonbury, passed to Oxford and came through the long quiet centuries with its Welsh words still on the page.",
    ],
    cy=[
        "## Y Pasg ymhlith y Brytaniaid",
        "Nid ymarfer sych oedd tablau’r Pasg yn Llyfr Commoneus. Dim ond cenhedlaeth ynghynt, roedd eglwysi Cymru wedi newid y ffordd y cyfrifent y Pasg. Yn 768, medd yr unig gofnod sicr, ‘newidiwyd y Pasg ymhlith y Brytaniaid’, gwaith Elfoddw, ‘gŵr Duw’, ysgolhaig a astudiodd waith Beda.[[cite:bk3-lloyd-easter]]",
        "Bu Elfoddw fyw am fwy na deugain mlynedd wedi’r newid a bu farw yn 809 yn brif esgob yng ngwlad Gwynedd, a galwai Nennius ei hun yn ddisgybl iddo.[[cite:bk3-lloyd-easter]] Lluniwyd tablau 817 hyd 835 lai na deng mlynedd wedi ei farw, mewn ysgol a oedd yn dal i weithio drwy’r ddysg a ddaeth ef adref i Gymru.",
        "## Chwaer-lyfrau o’r un ysgolion",
        "Nid yw’r Llyfr Dosbarth ar ei ben ei hun. Cyfeiriodd Lloyd at lawysgrifau o Ofydd, o’r bardd Juvencus ac o Martianus Capella, gyda llawer o eiriau wedi’u hegluro yn Hen Gymraeg y nawfed ganrif, yn brawf bod astudiaethau’r mynaich Cymreig yn rhychwantu maes go eang.[[cite:bk3-lloyd-glosses]]",
        "Ysgrifennwyd llawysgrif Juvencus yng Nghaergrawnt, hanes yr Efengyl ar fydr Lladin, yng Nghymru wedi tua 850 gan brif gopïydd a lofnododd yn Hen Gymraeg, ‘gweddi dros Núadu’, ac ychwanegodd tair llaw ar ddeg ddiweddarach nodiadau mewn Lladin, Hen Gymraeg a Hen Wyddeleg.[[cite:i6-cudl-juvencus]] Yn ei hymylon ysgrifennwyd Naw Englyn a Thri Englyn y Juvencus, y cerddi Cymraeg hynaf sydd wedi goroesi mewn unrhyw lawysgrif.[[cite:g30-cul-juvencus]] Cuddiodd un o’i chopïwyr diweddarach enw Cymraeg, Cymelliauc, mewn cod o lythrennau Groeg, a thorrodd Edward Lhuyd Dri Englyn y Juvencus o’r ymylon unwaith; cafwyd y darnau ymhlith ei bapurau a’u rhoi’n ôl.[[cite:g30-cul-juvencus]] Offeiriad o Sbaen o dras fonheddig oedd Juvencus ei hun, a drodd y pedair Efengyl yn fydr Lladin yn nheyrnasiad Cystennin.[[cite:i6-jerome-juvencus]]",
        "Hŷn eto yw’r Gymraeg a ysgrifennwyd tua 800 yn ymylon Efengylau Caerlwytgoed, Llyfr Sant Chad, tra oedd yn eglwys Teilo, lle cofnodwyd grantiau tir yn y llyfr efengylau ei hun.[[cite:bk3-huws-five,bk3b-lloyd1-chad]]",
        "## Y Darn Cyfrifiadol",
        "Mae gan ddysg Pasg y Llyfr Dosbarth gefnder Cymraeg. Traethawd byr mewn Hen Gymraeg ar sut i ddefnyddio dau dabl seryddol yw’r Darn Cyfrifiadol, a chyfrifir astudiaeth Syr Ifor Williams ohono yn enghraifft orau ei ddawn, oherwydd roedd angen gwybodaeth eang o’r iaith a gafael glir ar y wyddoniaeth y tu ôl iddo.[[cite:bk3-ifor-dwb]] Mae’n dangos y gellid dysgu cyfrif amser a’r lleuad yn Gymraeg, fel y dysgodd athro’r Llyfr Dosbarth ei hun bwysau a mesurau.",
        "## Tri chan mlynedd tawel",
        "Mae llyfrau fel y rhain yn brin am mai cyn lleied a oroesodd. Dywed Daniel Huws nad yw llawysgrifau, am fwy na thri chan mlynedd wedi englynion Juvencus, yn rhoi dim mwy sylweddol yn Gymraeg na darnau byr a glosau, nes i lyfrau Cymraeg ‘heidio i mewn’ tua chanol y drydedd ganrif ar ddeg, dros hanner cant ohonynt o tua 1250 hyd 1350.[[cite:bk3-huws-five]]",
        "Ni chadwodd Cymru lyfrgelloedd di-dor, meddai, oni bai yn Nhyddewi, lle collwyd y rhan fwyaf o’r llyfrau, mae’n debyg, yn fuan wedi’r Diwygiad, er bod llawysgrifen Ynysol gain yn dal i gael ei hysgrifennu yn Llanbadarn Fawr tua 1100.[[cite:bk3-huws-five]] Dyna sy’n gwneud Llyfr Commoneus mor werthfawr: llyfr ysgol Cymreig a groesodd i Lastonbury, a aeth i Rydychen ac a ddaeth drwy’r canrifoedd hir tawel â’i eiriau Cymraeg yn dal ar y ddalen.",
    ],
)

# ---------------------------------------------------------------- Billy Meredith
ADD["person:billy-meredith"] = dict(
    en=[
        "## Football Country",
        "Billy Meredith came from the part of Wales where the game first took hold. If rugby was the game of the south at the turn of the twentieth century, football was the game of the north. The Football Association of Wales was set up in Wrexham in 1876, and when Wales played its first international, against Scotland, the team was drawn from the north-east, with the Druids of Ruabon, Wrexham and Oswestry well represented. Wrexham won the first Welsh Cup, in 1877–78.[[cite:f8a-pcw-meredith]]",
        "At Black Park he worked as a pony driver and hutcher, and even after Manchester City signed him he went on working underground during the week, until in 1896 the club asked him to give up the pit and give all his strength to football.[[cite:f8a-pcw-meredith]]",
        "## Ahead of His Time",
        "He looked after himself as few players of his day did. He took great care to exercise and build the right muscles, treated his ailments with herbal remedies, and neither drank nor smoked, unlike most of the men he played with.[[cite:f8a-pcw-meredith]] He came from a strongly Methodist family and kept away from drink all his life, and his friends called him ‘Old Skin’ for his lean, wiry frame.[[cite:f8a-bfi-meredith]]",
        "The crowds loved him. With City he won the Second Division in 1899 and 1903, and in 1904, the year of the Cup, readers of the Manchester paper The Umpire voted him the most popular player in the country by a distance, and he took the £10 prize.[[cite:f8a-pcw-meredith]] In all he played 390 games for Manchester City and 365 for Manchester United.[[cite:f8a-bfi-meredith]]",
        "## The Prince of Wingers on Film",
        "He was one of the first footballers whose play was caught on film. When England came to the Racecourse at Wrexham on 11 March 1912, the camera was set on the right wing so that it could catch Meredith, the Welsh number 7, at close quarters, and the five minutes that survive show him sending in cross after cross. Wales lost that day 2–0.[[cite:f8a-bfi-meredith]]",
        "His 11 goals for Wales were a record at the time, and his fame was such that in 1926 he played himself in a feature film, Ball of Fortune.[[cite:f8a-bfi-meredith]] Of his 48 caps, 20 were won against England, 16 against Ireland and 12 against Scotland,[[cite:pi-bmer-dwb]] and he might have won more, for his clubs often would not release him to play for Wales.[[cite:f8a-pcw-meredith]] His brother Samuel played for Stoke City and won eight caps of his own, and in 1901 Billy married Ellen Negus of Barnsley, with whom he had two daughters.[[cite:pi-bmer-dwb]] He was a leading figure in the young Players’ Union in the season of 1909–10, and after he hung up his boots he coached the short-lived club Manchester Central.[[cite:f8a-pcw-meredith]]",
        "## Remembered in Chirk",
        "The town that made him still honours him. In Chirk Park, where he once played, a plaque honours ‘Chirk born Billy Meredith football’s first superstar, member of Chirk Football Club’s Welsh Cup Winning Team of 1894 and wing wizard for Northwich Victoria, Manchester City, Manchester United, and Wales’.[[cite:f8a-op-meredith]] The pony driver of Black Park is remembered at home as he was across Britain: the first great star of the game, and a Welshman who never stopped playing for Wales.",
    ],
    cy=[
        "## Gwlad y bêl-droed",
        "Daeth Billy Meredith o’r rhan o Gymru lle cydiodd y gêm gyntaf. Os rygbi oedd gêm y de ar droad yr ugeinfed ganrif, pêl-droed oedd gêm y gogledd. Sefydlwyd Cymdeithas Bêl-droed Cymru yn Wrecsam yn 1876, a phan chwaraeodd Cymru ei gêm ryngwladol gyntaf, yn erbyn yr Alban, daeth y tîm o’r gogledd-ddwyrain, gyda’r Derwyddon o Riwabon, Wrecsam a Chroesoswallt yn amlwg. Enillodd Wrecsam Gwpan cyntaf Cymru, yn 1877–78.[[cite:f8a-pcw-meredith]]",
        "Yn y Black Park bu’n gyrru merlod ac yn ‘hutcher’, a hyd yn oed wedi i Manchester City ei arwyddo daliodd i weithio dan ddaear yn ystod yr wythnos, nes i’r clwb ofyn iddo yn 1896 adael y pwll a rhoi ei holl nerth i’r bêl-droed.[[cite:f8a-pcw-meredith]]",
        "## O flaen ei oes",
        "Gofalai amdano’i hun fel na wnâi fawr o chwaraewyr ei ddydd. Rhoddai sylw mawr i ymarfer a magu’r cyhyrau iawn, trinai ei anhwylderau â meddyginiaethau llysieuol, ac nid oedd yn yfed nac yn smygu, yn wahanol i’r rhan fwyaf o’r dynion y chwaraeai gyda hwy.[[cite:f8a-pcw-meredith]] Daeth o deulu Methodistaidd cryf a chadwodd draw oddi wrth y ddiod ar hyd ei oes, a galwai ei ffrindiau ef yn ‘Old Skin’ am ei gorff main, gwydn.[[cite:f8a-bfi-meredith]]",
        "Roedd y torfeydd yn ei garu. Gyda City enillodd yr Ail Adran yn 1899 a 1903, ac yn 1904, blwyddyn y Cwpan, pleidleisiodd darllenwyr papur Manceinion The Umpire mai ef oedd chwaraewr mwyaf poblogaidd y wlad o bell ffordd, a chafodd y wobr o £10.[[cite:f8a-pcw-meredith]] At ei gilydd chwaraeodd 390 o gemau i Manchester City a 365 i Manchester United.[[cite:f8a-bfi-meredith]]",
        "## Tywysog yr Asgellwyr ar ffilm",
        "Roedd yn un o’r pêl-droedwyr cyntaf i’w chwarae gael ei ddal ar ffilm. Pan ddaeth Lloegr i’r Cae Ras yn Wrecsam ar 11 Mawrth 1912, gosodwyd y camera ar yr asgell dde er mwyn dal Meredith, rhif 7 Cymru, yn agos, ac mae’r pum munud sydd wedi goroesi yn ei ddangos yn croesi’r bêl dro ar ôl tro. Collodd Cymru 2–0 y diwrnod hwnnw.[[cite:f8a-bfi-meredith]]",
        "Roedd ei 11 gôl i Gymru yn record ar y pryd, ac roedd mor enwog nes iddo yn 1926 chwarae ei hun mewn ffilm, Ball of Fortune.[[cite:f8a-bfi-meredith]] O’i 48 cap, enillodd 20 yn erbyn Lloegr, 16 yn erbyn Iwerddon a 12 yn erbyn yr Alban,[[cite:pi-bmer-dwb]] a gallai fod wedi ennill mwy, oherwydd yn aml ni fyddai ei glybiau’n ei ryddhau i chwarae dros Gymru.[[cite:f8a-pcw-meredith]] Chwaraeodd ei frawd Samuel i Stoke City ac enillodd wyth cap ei hun, ac yn 1901 priododd Billy ag Ellen Negus o Barnsley, a chawsant ddwy ferch.[[cite:pi-bmer-dwb]] Roedd yn un o arweinwyr Undeb ifanc y Chwaraewyr yn nhymor 1909–10, ac wedi iddo roi’r gorau i chwarae bu’n hyfforddi clwb byrhoedlog Manchester Central.[[cite:f8a-pcw-meredith]]",
        "## Ei gofio yn y Waun",
        "Nid yw’r dref a’i magodd wedi ei anghofio. Ym Mharc y Waun, lle bu’n chwarae unwaith, mae plac yn anrhydeddu Billy Meredith, a aned yn y Waun, seren gyntaf pêl-droed, aelod o dîm Clwb Pêl-droed y Waun a enillodd Gwpan Cymru yn 1894, a dewin yr asgell i Northwich Victoria, Manchester City, Manchester United a Chymru.[[cite:f8a-op-meredith]] Mae gyrrwr merlod y Black Park yn cael ei gofio gartref fel ar draws Prydain: seren fawr gyntaf y gêm, a Chymro na pheidiodd byth â chwarae dros Gymru.",
    ],
)

# ---------------------------------------------------------------- Ieuan Fardd
ADD["person:ieuan-fardd"] = dict(
    en=[
        "## In Honour of His Country",
        "The book that made his name opens with his own reasons, and they are a scholar’s and a patriot’s together. Evan wrote that he had long been convinced that no nation in Europe held greater remains of ancient and genuine poetry than the Welsh, and so, ‘in honour to my country’, he set out to give a specimen of them in English. The work, he said, was first thought of and encouraged some years before the name of Ossian was known in England.[[cite:f8a-evans-specimens]] The bards, he explained, had sung of the brave deeds of warriors in the field, of hospitality and generosity at home, and in elegies on great men, sung to the harp at feasts before a great company of friends and kin, just as the Greek and Roman writers had described them.[[cite:f8a-evans-specimens]]",
        "He was honest about how hard it was. The poems of Taliesin, Llywarch Hen and Aneirin, from about AD 560, were hardly understood even by the best critics in Wales, and the poets of the princes were full of old words found in no dictionary.[[cite:f8a-evans-specimens]]",
        "## The Book Behind the Book",
        "His poems came from a manuscript of Dr John Davies of Mallwyd, the maker of the great dictionary, who had copied them from an old vellum book holding the work of the poets from the Norman Conquest to the death of Llywelyn, the last prince. Evan called it ‘a noble treasure, and very rare to be met with’.[[cite:f8a-evans-specimens]]",
        "He tried, he said, to give the sense of the poets faithfully, without too servile a version and without wandering from the originals, and where he could not understand a line, having only one copy beside him, he left a blank rather than guess.[[cite:f8a-evans-specimens]] That care, and that honesty, were what made the book last.",
        "## Hirlas Owain",
        "The first poem in the book is Hirlas Owain, by Owain Cyfeiliog, prince of Powys, named after the great drinking horn of his hall. It was made after a battle at Maelor, and in it the prince calls on his cup-bearer to honour each of his warriors in turn: ‘Fill, Cup-bearer, fill with alacrity the horn of Rhys, in the generous prince’s hall.’[[cite:f8a-evans-specimens]] So the English reader of 1764 met the poets of the princes first through the voice of a Welsh prince who was a poet himself.",
        "## A Latin Treatise on the Bards",
        "Bound with the translations was his Latin essay on the bards, De Bardis Dissertatio, written so that the learned of all Europe could read it. He dedicated it to William Vaughan of Corsygedol, member of Parliament for Meirionnydd and president of the Cymmrodorion Society of London, and in it he quoted the Gododdin of Aneirin and the poems of Cynddelw Brydydd Mawr.[[cite:f8a-evans-specimens]]",
        "It was the same work he did all his life, in curacy after curacy and library after library: finding the old poems, copying them, and showing the world what Wales had kept.[[cite:pv-ieuan-dwb]] The tall poet of Lledrod did it for his country, and the treasure he saved went on to feed the Myvyrian Archaiology and every Welsh scholar who came after him.",
    ],
    cy=[
        "## Er anrhydedd i’w wlad",
        "Mae’r llyfr a wnaeth ei enw yn agor â’i resymau ei hun, ac maent yn eiddo ysgolhaig a gwladgarwr ynghyd. Ysgrifennodd Ieuan ei fod wedi hen gredu nad oedd gan yr un genedl yn Ewrop well gweddillion o farddoniaeth hen a dilys na’r Cymry, ac felly, ‘er anrhydedd i’m gwlad’, aeth ati i roi sampl ohonynt yn Saesneg. Daeth y syniad, meddai, a’r anogaeth iddo, rai blynyddoedd cyn i enw Ossian fod yn hysbys yn Lloegr.[[cite:f8a-evans-specimens]] Canu a wnâi’r beirdd, eglurodd, am wrhydri rhyfelwyr yn y maes, am letygarwch a haelioni gartref, ac mewn marwnadau i wŷr mawr, a genid i’r delyn mewn gwleddoedd gerbron cwmni mawr o ffrindiau a thylwyth, yn union fel y disgrifiodd awduron Groeg a Rhufain hwy.[[cite:f8a-evans-specimens]]",
        "Roedd yn onest ynghylch mor anodd oedd y gwaith. Prin y deallai hyd yn oed beirniaid gorau Cymru gerddi Taliesin, Llywarch Hen ac Aneirin, o tua 560 OC, ac roedd Beirdd y Tywysogion yn llawn hen eiriau nad oeddent mewn unrhyw eiriadur.[[cite:f8a-evans-specimens]]",
        "## Y llyfr y tu ôl i’r llyfr",
        "Daeth ei gerddi o lawysgrif y Dr John Davies o Fallwyd, awdur y geiriadur mawr, a oedd wedi eu copïo o hen lyfr memrwn yn dal gwaith y beirdd o’r Goresgyniad Normanaidd hyd farw Llywelyn, y tywysog olaf. Galwodd Ieuan ef yn drysor nobl a phrin iawn.[[cite:f8a-evans-specimens]]",
        "Ceisiodd, meddai, roi ystyr y beirdd yn ffyddlon, heb fod yn rhy gaeth a heb grwydro oddi wrth y gwreiddiol, a lle na allai ddeall llinell, ac yntau heb ond un copi wrth law, gadawodd fwlch yn hytrach na dyfalu.[[cite:f8a-evans-specimens]] Y gofal hwnnw, a’r gonestrwydd hwnnw, a wnaeth i’r llyfr bara.",
        "## Hirlas Owain",
        "Y gerdd gyntaf yn y llyfr yw Hirlas Owain, gan Owain Cyfeiliog, tywysog Powys, a enwyd ar ôl corn yfed mawr ei neuadd. Fe’i lluniwyd wedi brwydr ym Maelor, ac ynddi mae’r tywysog yn galw ar ei fenestr i anrhydeddu pob un o’i ryfelwyr yn ei dro, gan ofyn iddo lenwi corn Rhys yn gyflym yn neuadd y tywysog hael.[[cite:f8a-evans-specimens]] Felly cyfarfu darllenydd Saesneg 1764 â Beirdd y Tywysogion gyntaf drwy lais tywysog Cymreig a oedd yn fardd ei hun.",
        "## Traethawd Lladin ar y beirdd",
        "Wedi’i rwymo gyda’r cyfieithiadau roedd ei draethawd Lladin ar y beirdd, De Bardis Dissertatio, wedi’i ysgrifennu er mwyn i ddysgedigion Ewrop gyfan ei ddarllen. Cyflwynodd ef i William Vaughan o Gorsygedol, aelod seneddol Meirionnydd a llywydd Cymdeithas y Cymmrodorion yn Llundain, ac ynddo dyfynnodd Gododdin Aneirin a cherddi Cynddelw Brydydd Mawr.[[cite:f8a-evans-specimens]]",
        "Dyna’r un gwaith a wnaeth ar hyd ei oes, mewn curadiaeth ar ôl curadiaeth a llyfrgell ar ôl llyfrgell: canfod yr hen gerddi, eu copïo, a dangos i’r byd yr hyn a gadwodd Cymru.[[cite:pv-ieuan-dwb]] Gwnaeth Prydydd Hir Lledrod hyn dros ei wlad, ac aeth y trysor a achubodd ymlaen i fwydo’r Myvyrian Archaiology a phob ysgolhaig Cymraeg a ddaeth ar ei ôl.",
    ],
)

# ---------------------------------------------------------------- the Stepney brothers
ADD["person:stepney-davies"] = dict(
    en=[
        "## Why a Spare Was So Hard",
        "To see why the brothers’ idea mattered so much, it helps to picture a car of 1904. Cars were not sold with spare wheels or tyres, and motorists had to find their own. Roads were often very poor, punctures were frequent, and there were few places to mend them far from home. Wheels were often of wood or heavy metal, so a spare was bulky to carry and clumsy to fit, and a tyre was hard to change without special tools.[[cite:f8a-www-stepney]]",
        "The Stepney answered all of that at once. In their share prospectus of December 1906 the brothers could promise: ‘No levers or spanners are required to fix it.’[[cite:f8a-www-stepney]]",
        "## The Company of 1906",
        "The firm the brothers built was a serious business. The Stepney Spare Motor Wheel company was registered on 25 November 1906 to take over the patent rights for Britain and other countries, together with the business of Davies Brothers of Llanelly. It had its works in Llanelli and an office at 168 Great Portland Street in London.[[cite:f8a-grace-stepney]]",
        "Thomas Morris Davies and Walter Davies sat on its board beside Walter Budworth Jessop of the Humber motor company, Major John Albert Cole and Robert Lee Woods of Lloyds. In 1906 the works was already turning out a thousand wheels a month, with room to make twice as many, and in 1913 it was advertising a new flange wheel. In later years the name went on as Stepney Tyres.[[cite:f8a-grace-stepney]]",
        "The wheel sold across Britain, Europe and the Empire. By August 1906, almost without advertising, the brothers were selling a thousand a month, and in a court case of 1911 it was said that Stepney wheels could be seen on nearly every motor car on the road.[[cite:f8a-www-stepney]] The brothers tried the United States in 1907 but soon drew back, partly because local makers copied their design.[[cite:f8a-www-stepney]]",
        "## A Wheel to Get You Home",
        "The Stepney was never meant to be driven on for ever. It was a get-you-home wheel, not made for long use, yet it was taken up far and wide, and Llanelli’s historians count a spare wheel system like it a real part of what made motoring practical and successful in its early days.[[cite:f8a-lch-stepney]] The blue plaque at Highfield House in Tyisha was paid for by the local Communities First partnership of Glanmore and Tyisha.[[cite:f8a-lch-stepney]]",
        "## The Stepneys and the Borough Arms",
        "The name the brothers made famous had come a long way to Llanelli. Stepney began as a London place-name that became a family surname, and one of that family came to south Wales in 1559. The Welsh branch became landowners and baronets and built Llanelli up as a port and an industrial town of coal and tinplate.[[cite:f8a-www-stepney]]",
        "They gave the town its first mayor and paid for the borough’s coat of arms in 1912. A blue and yellow chequered pattern on the arms repeated part of the Stepney family’s own arms, and the spare wheel itself appeared on the borough’s badge.[[cite:f8a-www-stepney]] So a street, a family and a borough all came together in one small wheel, and the ironmongers of Stepney Street gave Llanelli a word that is still spoken on the roads of half the world.",
    ],
    cy=[
        "## Pam roedd olwyn sbâr mor anodd",
        "I weld pam roedd syniad y brodyr mor bwysig, mae’n help dychmygu car yn 1904. Nid oedd ceir yn cael eu gwerthu gydag olwynion na theiars sbâr, a rhaid oedd i yrwyr ddod o hyd i’w rhai eu hunain. Roedd y ffyrdd yn aml yn wael iawn, tyllau’n gyffredin, ac ychydig o lefydd i’w trwsio ymhell o gartref. Roedd olwynion yn aml o bren neu fetel trwm, felly roedd olwyn sbâr yn swmpus i’w chario ac yn lletchwith i’w gosod, ac roedd yn anodd newid teiar heb offer arbennig.[[cite:f8a-www-stepney]]",
        "Atebodd y Stepney hyn i gyd ar unwaith. Yn eu prosbectws cyfranddaliadau yn Rhagfyr 1906 gallai’r brodyr addo nad oedd angen trosolion na sbaneri i’w gosod.[[cite:f8a-www-stepney]]",
        "## Cwmni 1906",
        "Roedd y cwmni a gododd y brodyr yn fusnes o ddifrif. Cofrestrwyd cwmni’r Stepney Spare Motor Wheel ar 25 Tachwedd 1906 i gymryd hawliau’r patent ym Mhrydain a gwledydd eraill, ynghyd â busnes Davies Brothers o Lanelli. Roedd ei waith yn Llanelli a swyddfa ganddo yn 168 Great Portland Street yn Llundain.[[cite:f8a-grace-stepney]]",
        "Eisteddai Thomas Morris Davies a Walter Davies ar ei fwrdd gyda Walter Budworth Jessop o gwmni moduron Humber, yr Uwchgapten John Albert Cole a Robert Lee Woods o Lloyds. Yn 1906 roedd y gwaith eisoes yn gwneud mil o olwynion y mis, gyda lle i wneud dwywaith cymaint, ac yn 1913 roedd yn hysbysebu olwyn fflans newydd. Yn ddiweddarach parhaodd yr enw fel Stepney Tyres.[[cite:f8a-grace-stepney]]",
        "Gwerthai’r olwyn ar draws Prydain, Ewrop a’r Ymerodraeth. Erbyn Awst 1906, bron heb hysbysebu, roedd y brodyr yn gwerthu mil y mis, ac mewn achos llys yn 1911 dywedwyd bod olwynion Stepney i’w gweld ar bron bob car modur ar y ffordd.[[cite:f8a-www-stepney]] Rhoes y brodyr gynnig ar yr Unol Daleithiau yn 1907 ond tynnu’n ôl yn fuan, yn rhannol am fod gwneuthurwyr lleol wedi copïo eu cynllun.[[cite:f8a-www-stepney]]",
        "## Olwyn i’ch cael adref",
        "Ni fwriadwyd erioed i’r Stepney gael ei gyrru am byth. Olwyn i’ch cael adref oedd hi, nid i’w defnyddio’n hir, ac eto fe’i mabwysiadwyd ym mhell ac agos, ac mae haneswyr Llanelli yn cyfrif system olwyn sbâr fel hon yn rhan go iawn o’r hyn a wnaeth foduro’n ymarferol ac yn llwyddiant yn y dyddiau cynnar.[[cite:f8a-lch-stepney]] Talwyd am y plac glas ar Highfield House yn Nhyisha gan bartneriaeth leol Cymunedau yn Gyntaf Glanmor a Thyisha.[[cite:f8a-lch-stepney]]",
        "## Y Stepneys ac arfbais y fwrdeistref",
        "Roedd yr enw a wnaeth y brodyr yn enwog wedi dod yn bell i Lanelli. Dechreuodd Stepney fel enw lle yn Llundain a ddaeth yn gyfenw teulu, a daeth un o’r teulu hwnnw i dde Cymru yn 1559. Daeth y gangen Gymreig yn dirfeddianwyr a barwniaid a chodi Llanelli’n borthladd ac yn dref ddiwydiannol glo a thunplat.[[cite:f8a-www-stepney]]",
        "Rhoesant i’r dref ei maer cyntaf a thalu am arfbais y fwrdeistref yn 1912. Roedd patrwm sgwarog glas a melyn ar yr arfbais yn ailadrodd rhan o arfau teulu’r Stepneys, ac roedd yr olwyn sbâr ei hun ar fathodyn y fwrdeistref.[[cite:f8a-www-stepney]] Felly daeth stryd, teulu a bwrdeistref ynghyd mewn un olwyn fach, a rhoes nwyddwerthwyr Stryd Stepney i Lanelli air a glywir o hyd ar ffyrdd hanner y byd.",
    ],
)

# ---------------------------------------------------------------- Pol (Paul Aurelian)
ADD["person:pol"] = dict(
    en=[
        "## The Road Through Cornwall",
        "Between the hermit’s cell in Wales and the bishop’s chair in Léon lay a long road, and the Life and the churches that bear his name let it be followed step by step. Before crossing to Armorica, Pol went to his sister, who lived on the shore of the British sea, in the far west of Cornwall. On Penzance Bay his sister Wulvella had a settlement at Gulval, and close by is the parish that still bears the name of Paul.[[cite:f8a-lbs-paul]]",
        "Wrmonoc tells that she feared the sea was eating her land, and that Pol had her mark the tide-line with pebbles, which grew into rocks that broke the waves; the way he walked along the strand was called in Wrmonoc’s day ‘Paul’s Walk’. Baring-Gould and Fisher saw in it a real work: Pol banking out the tide, as Illtud had taught his pupils to do on the shores of the Severn. Another sister, Sativola, lived at Exeter, where the church of St Paul stood within the old British city.[[cite:f8a-lbs-paul]]",
        "## Ushant and the Thirteen Huts",
        "On Ouessant, Ushant, he built a chapel and thirteen little huts of turf and stone, choosing the place for its spring of good water and the fertile soil around it. The harbour where he landed is still called Porz-Pol. With him came Toconoc, who was set over the rest, Decan the deacon, his nephew Joevin, Tigernomagle, and among others a harper, Sithredus.[[cite:f8a-lbs-paul]]",
        "On the mainland he founded a monastery at Lampaul Ploudalmézeau, by a spring that still flows in the churchyard among tall trees. The land around was scattered with standing stones of the people of long before, and the monks cut those that were honoured into crosses; several still stand about Lampaul.[[cite:f8a-lbs-paul]]",
        "## Withur and the Bell Hirglas",
        "Pol found his cousin Withur on the island of Batz, finishing a copy of the Four Gospels he had written out with his own hand. The two men were cousins, the Life says, and both came from Gwent. Wrmonoc tells that as Pol spoke of the bell he had once asked of King Mark, a fisherman came in with a salmon, and inside it was the bell.[[cite:f8a-lbs-paul]]",
        "The bell is kept still. It weighs eight and a half pounds and stands seven and a half inches high, and it was given the name Hirglas. With it Withur gave Pol the old Roman town, the island of Batz and his own book of the Gospels. Then he sent Pol with sealed letters to King Childebert in Paris, with twelve monks beside him, and Pol came home a bishop.[[cite:f8a-lbs-paul]]",
        "## The Last Years on Batz",
        "When he was old, Pol gave the care of his monastery and see to his nephew Joevin, who ruled for one year and died, and then to Tigernomagle, and after him he took the care of his diocese back into his own hands.[[cite:f8a-lbs-paul]] He ended his days on Batz, the island of his cousin’s gift, at the age of about a hundred, and his day is kept on 12 March.[[cite:g62-lbs-paul]] From Penychen to Léon, the son of Glamorgan carried the learning of Illtud’s school across the sea, and a town in Brittany has kept his name ever since.",
    ],
    cy=[
        "## Y ffordd drwy Gernyw",
        "Rhwng cell y meudwy yng Nghymru a chadair yr esgob yn Léon roedd ffordd hir, ac mae’r Fuchedd a’r eglwysi sy’n dwyn ei enw yn gadael i ni ei dilyn gam wrth gam. Cyn croesi i Lydaw, aeth Pol at ei chwaer, a oedd yn byw ar lan y môr Prydeinig, ym mhen draw gorllewin Cernyw. Ar Fae Penzance roedd gan ei chwaer Wulvella sefydliad yn Gulval, a gerllaw mae’r plwyf sy’n dal i ddwyn enw Paul.[[cite:f8a-lbs-paul]]",
        "Dywed Wrmonoc ei bod yn ofni bod y môr yn bwyta ei thir, a bod Pol wedi peri iddi nodi llinell y llanw â cherrig mân, a dyfodd yn greigiau a dorrai’r tonnau; galwyd y ffordd a gerddodd ar hyd y traeth yn nyddiau Wrmonoc yn ‘Llwybr Paul’. Gwelai Baring-Gould a Fisher waith go iawn ynddo: Pol yn cloddio rhag y llanw, fel y dysgodd Illtud i’w ddisgyblion ei wneud ar lannau Hafren. Roedd chwaer arall, Sativola, yn byw yng Nghaerwysg, lle safai eglwys Sant Pawl o fewn yr hen ddinas Frythonig.[[cite:f8a-lbs-paul]]",
        "## Eusa a’r tri chwt ar ddeg",
        "Ar Eusa, Ouessant, cododd gapel a thri chwt bach ar ddeg o dywyrch a cherrig, gan ddewis y lle am ei ffynnon o ddŵr da a’r pridd ffrwythlon o’i chwmpas. Porz-Pol yw enw’r harbwr lle glaniodd hyd heddiw. Gydag ef daeth Toconoc, a osodwyd dros y lleill, Decan y diacon, ei nai Joevin, Tigernomagle, ac ymhlith eraill delynor, Sithredus.[[cite:f8a-lbs-paul]]",
        "Ar y tir mawr sefydlodd fynachlog yn Lampaul Ploudalmézeau, wrth ffynnon sy’n dal i lifo yn y fynwent ymhlith coed tal. Roedd y tir o’i chwmpas yn frith o feini hirion y bobl a fu ymhell cynt, a cherfiodd y mynaich y rhai a gâi eu parchu yn groesau; mae sawl un yn sefyll o gwmpas Lampaul o hyd.[[cite:f8a-lbs-paul]]",
        "## Withur a’r gloch Hirglas",
        "Cafodd Pol ei gefnder Withur ar ynys Enez Vaz, yn gorffen copi o’r Pedair Efengyl a ysgrifennodd â’i law ei hun. Roedd y ddau’n gefndryd, medd y Fuchedd, a’r ddau’n hanu o Went. Dywed Wrmonoc, wrth i Pol sôn am y gloch a ofynnodd unwaith gan y Brenin March, i bysgotwr ddod i mewn ag eog, a bod y gloch y tu mewn iddo.[[cite:f8a-lbs-paul]]",
        "Cedwir y gloch o hyd. Mae’n pwyso wyth pwys a hanner ac yn sefyll saith modfedd a hanner o uchder, a rhoddwyd iddi’r enw Hirglas. Gyda hi rhoes Withur i Pol yr hen dref Rufeinig, ynys Enez Vaz a’i lyfr Efengylau ei hun. Yna anfonodd Pol â llythyrau dan sêl at y Brenin Childebert ym Mharis, gyda deuddeg mynach wrth ei ochr, a daeth Pol adref yn esgob.[[cite:f8a-lbs-paul]]",
        "## Y blynyddoedd olaf ar Enez Vaz",
        "Pan oedd yn hen, rhoes Pol ofal ei fynachlog a’i esgobaeth i’w nai Joevin, a fu’n llywodraethu am flwyddyn ac a fu farw, ac yna i Tigernomagle, ac wedi hynny cymerodd ofal ei esgobaeth yn ôl i’w ddwylo ei hun.[[cite:f8a-lbs-paul]] Gorffennodd ei ddyddiau ar Enez Vaz, ynys rhodd ei gefnder, tua chant oed, a chedwir ei ŵyl ar 12 Mawrth.[[cite:g62-lbs-paul]] O Benychen i Léon, cariodd mab Morgannwg ddysg ysgol Illtud dros y môr, ac mae tref yn Llydaw wedi cadw ei enw byth ers hynny.",
    ],
)
