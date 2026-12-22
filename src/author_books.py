"""The "Books and writings" box on the page of every Welsh author, poet and historian (Ifan, 20 November 2026:
"All welsh authors, mention their books on their pages").

WORKS[person slug] = list of books, each (date, title[, note_en, note_cy[, link]]).
- date: the year it was first printed or written ("1885", "c. 1136", "1838–1849").
- title: as published (never change it); a gloss of a Welsh or Latin title goes in the note.
- link: "library-<id>.html" (read it in the library), "book-<id>.html" or "text-<id>.html" (its page here),
  "ia:<archive.org id>" (the scan), "https://…" (another checked page), or "" (books from 1850 on get Buy links).
The box also picks up, by itself, books whose author line in the reading lists (src/refs.py, src/refs2.py) is the
person's own name, so a book added to a reading list shows up on its author's page too.

Rules: only books that are sure, with the date of first printing. A book that calls the Welsh "Celtic" may be named
here on its author's page (title as published, no praise of the word) but never goes into the library. Geraint H.
Jenkins's books are kept on his own page by their own entry, not here (Ifan, 20 Nov 2026).
"""

# auto-matched reading-list books that belong to someone else with the same name
NOT_AUTO = {"thomas-jones-pencerrig", "gwyn-thomas", "william-jones", "glyn-jones"}

W = {
    # ---- the early writers ----
    "gildas": [("c. 540", "De Excidio et Conquestu Britanniae", "On the Ruin and Conquest of Britain, the oldest history written in Britain by a Briton", "Am Gwymp a Choncwest Prydain, yr hanes hynaf a ysgrifennwyd ym Mhrydain gan Frython")],
    "nennius": [("c. 829", "Historia Brittonum", "The History of the Britons", "Hanes y Brythoniaid", "book-historia.html")],
    "asser": [("893", "Vita Ælfredi regis Angul Saxonum", "The Life of King Alfred, by the Welsh bishop from St Davids", "Buchedd y Brenin Alffred, gan yr esgob o Dyddewi")],
    "rhygyfarch": [("c. 1095", "Vita Sancti David", "The Life of St David, the oldest life of Dewi Sant", "Buchedd Dewi Sant, y fuchedd hynaf", "library-lives-of-the-saints.html"),
                   ("c. 1094", "Planctus", "His lament for Wales under the Normans, in Latin verse", "Ei gwynfan dros Gymru dan y Normaniaid, mewn mydr Lladin")],
    "ieuan-ap-sulien": [("c. 1090", "Carmen de vita et familia Sulgeni", "His Latin poem on the life and family of his father, Bishop Sulien", "Ei gerdd Ladin am fywyd a theulu ei dad, yr Esgob Sulien")],
    "lifris": [("c. 1100", "Vita Sancti Cadoci", "The Life of St Cadog", "Buchedd Sant Cadog", "library-lives-of-the-saints.html")],
    "caradog-llancarfan": [("c. 1130", "Vita Gildae", "The Life of Gildas", "Buchedd Gildas")],
    "geoffrey-of-monmouth": [("c. 1135", "Prophetiae Merlini", "The Prophecies of Merlin", "Proffwydoliaethau Myrddin"),
                             ("c. 1136", "Historia Regum Britanniae", "The History of the Kings of Britain, from Brutus to Cadwaladr", "Hanes Brenhinoedd Prydain, o Brutus hyd Gadwaladr", "book-brut-brenhinedd.html"),
                             ("c. 1150", "Vita Merlini", "The Life of Merlin", "Buchedd Myrddin")],
    "walter-map": [("c. 1181–1193", "De Nugis Curialium", "Courtiers’ Trifles, full of stories of the Welsh", "Mân Bethau’r Llys, yn llawn hanesion am y Cymry")],
    "gerallt-gymro": [("c. 1188", "Topographia Hibernica", "The Topography of Ireland", "Topograffeg Iwerddon"),
                      ("1189", "Expugnatio Hibernica", "The Conquest of Ireland", "Concwest Iwerddon"),
                      ("1191", "Itinerarium Cambriae", "The Journey through Wales, his ride round Wales in 1188", "Y Daith drwy Gymru, ei daith o amgylch Cymru yn 1188"),
                      ("1194", "Descriptio Cambriae", "The Description of Wales, his portrait of the Welsh", "Disgrifiad o Gymru, ei ddarlun o’r Cymry"),
                      ("c. 1208", "De Rebus a se Gestis", "The story of his own life", "Hanes ei fywyd ei hun")],
    "adam-of-usk": [("1377–1421", "Chronicon Adae de Usk", "His chronicle, with Owain Glyndŵr’s rising seen at first hand", "Ei gronicl, gyda gwrthryfel Owain Glyndŵr wedi’i weld â’i lygaid ei hun")],
    "elis-gruffydd": [("c. 1530–1552", "Cronicl Elis Gruffydd", "His great chronicle of the world and of Wales, in Welsh, written in Calais", "Ei gronicl mawr o’r byd ac o Gymru, yn Gymraeg, a ysgrifennwyd yng Nghalais")],
    # ---- the oldest poets and the books that keep them ----
    "aneirin": [("c. 600", "Y Gododdin", "The great poem of the men of Gododdin at Catraeth, kept in the Book of Aneirin", "Cerdd fawr gwŷr y Gododdin yng Nghatraeth, yn Llyfr Aneirin", "book-aneirin.html")],
    "taliesin": [("late 6th century", "The poems of Taliesin", "His poems to Urien Rheged and Owain, kept in the Book of Taliesin", "Ei gerddi i Urien Rheged ac Owain, yn Llyfr Taliesin", "book-taliesin.html")],
    "myrddin": [("late 6th century", "Yr Afallennau and Yr Oianau", "The poems Welsh tradition holds are Myrddin’s, kept in the Black Book of Carmarthen", "Y cerddi y mae traddodiad Cymru yn eu rhoi i Fyrddin, yn Llyfr Du Caerfyrddin", "book-black.html")],
    "meilyr-brydydd": [("1137", "Marwnad Gruffudd ap Cynan", "His elegy for King Gruffudd ap Cynan, kept in the Hendregadredd Manuscript", "Ei farwnad i’r Brenin Gruffudd ap Cynan, yn Llawysgrif Hendregadredd", "book-hendregadredd.html")],
    "hywel-ab-owain": [("c. 1160", "Gorhoffedd Hywel ab Owain Gwynedd", "His poem of delight in Wales and its women", "Ei gerdd o ymffrost yng Nghymru a’i merched", "text-gorhoffedd-hywel.html")],
    "cynddelw": [("c. 1160", "Breintiau Gwŷr Powys", "The Privileges of the Men of Powys", "", "text-breiniau-gwyr-powys.html"),
                 ("1170", "Marwnad Owain Gwynedd", "His elegy for Owain Gwynedd", "Ei farwnad i Owain Gwynedd", "text-cynddelw-marwnad-owain.html")],
    "prydydd-y-moch": [("c. 1173–1220", "His poems to Llywelyn ab Iorwerth", "Kept in the Hendregadredd Manuscript and the Red Book of Hergest", "Yn Llawysgrif Hendregadredd a Llyfr Coch Hergest", "book-hendregadredd.html")],
    "gruffudd-ab-yr-ynad-coch": [("1282", "Marwnad Llywelyn ap Gruffudd", "His elegy for Llywelyn, the last prince, kept in the Red Book of Hergest", "Ei farwnad i Lywelyn, y tywysog olaf, yn Llyfr Coch Hergest", "book-red.html")],
    "dafydd-ap-gwilym": [("1789", "Barddoniaeth Dafydd ab Gwilym", "The first printed book of his poems, made by Owain Myfyr and William Owen Pughe", "Y llyfr printiedig cyntaf o’i gerddi, gwaith Owain Myfyr a William Owen Pughe", "library-barddoniaeth-dafydd-ab-gwilym.html")],
    "lewys-glyn-cothi": [("c. 1470–1490", "His own book of poems", "Written in his own hand, now in the National Library and Jesus College", "Yn ei law ei hun, heddiw yn y Llyfrgell Genedlaethol a Choleg Iesu", "book-lewys-glyn-cothi.html")],
    "gutun-owain": [("c. 1456–1497", "The Black Book of Basingwerk", "Part of it is in his own hand", "Mae rhan ohono yn ei law ei hun", "book-basingwerk.html")],
    "rhydderch-ab-ieuan-llwyd": [("c. 1350", "The White Book of Rhydderch", "The great book of Welsh prose written for him", "Y llyfr mawr o ryddiaith Gymraeg a ysgrifennwyd iddo", "book-white.html")],
    "hopcyn-ap-tomos": [("c. 1382–1410", "The Red Book of Hergest", "Written for him, the largest of the old Welsh books", "Wedi’i ysgrifennu iddo, y mwyaf o’r hen lyfrau Cymraeg", "book-red.html")],
    "hywel-fychan": [("c. 1382–1410", "The Red Book of Hergest", "Most of it is in his hand", "Mae’r rhan fwyaf ohono yn ei law ef", "book-red.html")],
    "hywel-dda": [("c. 940", "Cyfraith Hywel", "The Laws of Hywel Dda, made at Whitland in his name", "Cyfreithiau Hywel Dda, a wnaed yn Hendy-gwyn yn ei enw", "library-cyfraith-hywel.html")],
    "meddygon-myddfai": [("c. 1240", "Meddygon Myddfai", "The book of their cures", "Llyfr eu meddyginiaethau", "library-meddygon-myddfai.html")],
    # ---- the age of print ----
    "john-price": [("1546", "Yny lhyvyr hwnn", "The first book printed in Welsh", "Y llyfr cyntaf a argraffwyd yn Gymraeg", "book-yny.html"),
                   ("1573", "Historiae Brytannicae Defensio", "A Defence of the British History", "Amddiffyniad o’r Hanes Brytanaidd")],
    "william-salesbury": [("1547", "A Dictionary in Englyshe and Welshe", "The first Welsh dictionary", "Y geiriadur Cymraeg cyntaf", "ia:bim_early-english-books-1475-1640_a-dictonary-in-englyshe-_salesbury-william_1547"),
                          ("1547", "Oll synnwyr pen Kembero ygyd", "The Welsh proverbs", "Y diarhebion Cymraeg"),
                          ("1551", "Kynniver llith a ban", "The Bible readings of the prayer book in Welsh", "Darlleniadau’r llyfr gweddi yn Gymraeg"),
                          ("1567", "Testament Newydd", "The Welsh New Testament, with Richard Davies", "Y Testament Newydd Cymraeg, gyda Richard Davies", "book-testament.html")],
    "richard-davies": [("1567", "Testament Newydd", "The Welsh New Testament, with William Salesbury", "Y Testament Newydd Cymraeg, gyda William Salesbury", "book-testament.html"),
                       ("1567", "Epistol at y Cembru", "His letter to the Welsh at the front of the New Testament", "Ei lythyr at y Cymry ar ddechrau’r Testament Newydd")],
    "gruffydd-robert": [("1567", "Dosparth byrr ar y rhann gyntaf i ramadeg cymraeg", "His Welsh grammar, printed in Milan", "Ei ramadeg Cymraeg, a argraffwyd ym Milan")],
    "humphrey-llwyd": [("1559", "Cronica Walliae", "His chronicle of Wales, printed in 1584 as The Historie of Cambria", "Ei gronicl o Gymru, a argraffwyd yn 1584 fel The Historie of Cambria", "library-historie-cambria.html"),
                       ("1572", "Commentarioli Britannicae Descriptionis Fragmentum", "His description of Britain, in Latin", "Ei ddisgrifiad o Brydain, yn Lladin"),
                       ("1573", "Cambriae Typus", "The first printed map of Wales on its own", "Y map printiedig cyntaf o Gymru ar ei phen ei hun")],
    "william-morgan": [("1588", "Y Beibl cyssegr-lan", "The first whole Bible in Welsh", "Y Beibl cyfan cyntaf yn Gymraeg", "book-bible.html"),
                       ("1599", "Llyfr Gweddi Gyffredin", "His Welsh Book of Common Prayer", "Ei Lyfr Gweddi Gyffredin Cymraeg")],
    "sion-dafydd-rhys": [("1592", "Cambrobrytannicae Cymraecaeve Linguae Institutiones et Rudimenta", "His great Welsh grammar, in Latin", "Ei ramadeg Cymraeg mawr, yn Lladin")],
    "john-penry": [("1587", "A Treatise containing the Aequity of an Humble Supplication", "His plea to Queen Elizabeth and Parliament for preachers in Welsh", "Ei ble i’r Frenhines Elisabeth a’r Senedd am bregethwyr yn Gymraeg")],
    "john-davies-mallwyd": [("1620", "Y Beibl Cyssegr-lan", "The revised Welsh Bible, with Bishop Richard Parry", "Y Beibl Cymraeg diwygiedig, gyda’r Esgob Richard Parry"),
                            ("1621", "Antiquae Linguae Britannicae … Rudimenta", "His Welsh grammar", "Ei ramadeg Cymraeg"),
                            ("1632", "Antiquae Linguae Britannicae … Dictionarium Duplex", "His great Welsh–Latin dictionary", "Ei eiriadur mawr Cymraeg–Lladin", "ia:b30321372")],
    "edmwnd-prys": [("1621", "Salmau Cân", "The psalms in Welsh verse, still sung today", "Y salmau ar fydr, a genir o hyd")],
    "rhys-prichard": [("1646–1672", "Canwyll y Cymry", "The Candle of the Welsh, his verse for the ordinary people", "Ei benillion i’r werin", "library-seren-foreu.html")],
    "george-herbert": [("1633", "The Temple", "", "")],
    "henry-vaughan": [("1646", "Poems", "", ""), ("1650", "Silex Scintillans", "", ""), ("1651", "Olor Iscanus", "The Swan of Usk", "Alarch Wysg"), ("1678", "Thalia Rediviva", "", "")],
    "morgan-llwyd": [("1653", "Llyfr y Tri Aderyn", "The Book of the Three Birds", "", ""), ("1653", "Gwaedd Ynghymru yn Wyneb pob Cydwybod", "A Cry in Wales to Every Conscience", "")],
    "ellis-wynne": [("1701", "Rheol Buchedd Sanctaidd", "His Welsh translation of Jeremy Taylor’s Holy Living", "Ei gyfieithiad Cymraeg o Holy Living Jeremy Taylor"),
                    ("1703", "Gweledigaetheu y Bardd Cwsc", "The Visions of the Sleeping Bard", "", "book-bardd-cwsc.html")],
    "william-jones": [("1702", "A New Compendium of the Whole Art of Navigation", "", ""), ("1706", "Synopsis Palmariorum Matheseos", "The book in which the sign π was first used for the circle", "Y llyfr lle defnyddiwyd yr arwydd π gyntaf am y cylch")],
    "theophilus-evans": [("1716", "Drych y Prif Oesoedd", "The Mirror of the First Ages, the best-loved history book in Welsh", "Y llyfr hanes mwyaf annwyl yn y Gymraeg", "ia:bim_eighteenth-century_drych-y-prif-oesoedd-yn-_evans-theophilus_1716"),
                         ("1740", "Drych y Prif Oesoedd (second edition)", "Written again and made larger", "Wedi’i ailysgrifennu a’i helaethu", "book-drych.html")],
    "edward-lhuyd": [("1699", "Lithophylacii Britannici Ichnographia", "His book of the fossils of Britain", "Ei lyfr am ffosiliau Prydain"),
                     ("1707", "Archaeologia Britannica, volume I: Glossography", "His comparison of the languages of Wales, Cornwall, Brittany, Ireland and Scotland", "Ei gymhariaeth o ieithoedd Cymru, Cernyw, Llydaw, Iwerddon a’r Alban", "ia:archaeologiabrit00lhuy")],
    "lewis-morris": [("1735", "Tlysau yr Hen Oesoedd", "Jewels of the Old Ages, the first Welsh magazine", "Y cylchgrawn Cymraeg cyntaf"),
                     ("1748", "Plans of Harbours, Bars, Bays and Roads in St George’s Channel", "His charts of the coast of Wales", "Ei siartiau o arfordir Cymru")],
    "griffith-jones": [("1737–1761", "Welch Piety", "His yearly reports on the circulating schools that taught Wales to read", "Ei adroddiadau blynyddol ar yr ysgolion cylchynol a ddysgodd Gymru i ddarllen")],
    "pantycelyn": [("1744–1747", "Aleluia", "His first hymns", "Ei emynau cyntaf"),
                   ("1751–1754", "Hosanna i Fab Dafydd", "", ""),
                   ("1756", "Golwg ar Deyrnas Crist", "A View of the Kingdom of Christ, his long poem", "Ei gerdd hir"),
                   ("1762", "Môr o Wydr", "A Sea of Glass, hymns", "Emynau"),
                   ("1764", "Bywyd a Marwolaeth Theomemphus", "The Life and Death of Theomemphus", "")],
    "goronwy-owen": [("1763", "Diddanwch Teuluaidd", "The book in which his poems were first printed, with those of the Morris brothers", "Y llyfr lle argraffwyd ei gerddi gyntaf, gyda rhai’r Morrisiaid")],
    "ieuan-fardd": [("1764", "Some Specimens of the Poetry of the Antient Welsh Bards", "The first book to show the old Welsh poets to the world in English", "Y llyfr cyntaf i ddangos yr hen feirdd Cymraeg i’r byd yn Saesneg")],
    "twm-or-nant": [("1787", "Pleser a Gofid", "His interlude of Pleasure and Sorrow", "Ei anterliwt"), ("1789", "Tri Chryfion Byd", "The Three Strong Things of the World, his best-known interlude", "Ei anterliwt fwyaf adnabyddus")],
    "richard-price": [("1758", "A Review of the Principal Questions in Morals", "", ""),
                      ("1771", "Observations on Reversionary Payments", "The book that set life insurance on a sound footing", "Y llyfr a roddodd sail gadarn i yswiriant bywyd"),
                      ("1776", "Observations on the Nature of Civil Liberty", "His defence of the American colonies", "Ei amddiffyniad o drefedigaethau America"),
                      ("1789", "A Discourse on the Love of our Country", "", "")],
    "william-jones-orientalist": [("1771", "A Grammar of the Persian Language", "", ""), ("1772", "Poems, Consisting Chiefly of Translations from the Asiatick Languages", "", "")],
    "thomas-pennant": [("1766", "British Zoology", "", ""), ("1778–1783", "A Tour in Wales", "", "")],
    "bardd-y-brenin": [("1784", "Musical and Poetical Relicks of the Welsh Bards", "The old airs of Wales for the harp and a history of the bards", "Hen alawon Cymru i’r delyn a hanes y beirdd", "ia:bim_eighteenth-century_musical-and-poetical-rel_jones-edward_1784"),
                       ("1802", "The Bardic Museum", "", "")],
    "iolo-morganwg": [("1772", "Dagrau yr Awen", "The Tears of the Muse, his elegy for his teacher Lewis Hopcyn", "Ei farwnad i’w athro Lewis Hopcyn", "library-dagrau-yr-awen.html"),
                      ("1794", "Poems, Lyric and Pastoral", "", "", "library-iolo-poems-1794.html"),
                      ("1801–1807", "The Myvyrian Archaiology of Wales", "With Owain Myfyr and William Owen Pughe", "Gydag Owain Myfyr a William Owen Pughe", "book-myvyrian.html"),
                      ("1812", "Salmau yr Eglwys yn yr Anialwch", "His hymns", "Ei emynau"),
                      ("1829", "Cyfrinach Beirdd Ynys Prydain", "The art of Welsh poetry, from his papers", "Celfyddyd barddoniaeth Gymraeg, o’i bapurau", "ia:cyfrinachbeirdd00willgoog"),
                      ("1848", "Iolo Manuscripts", "From his papers, edited by his son Taliesin", "O’i bapurau, wedi’u golygu gan ei fab Taliesin", "library-iolo-manuscripts.html"),
                      ("1862–1874", "Barddas", "The teaching of the bards, from his papers", "Dysg y beirdd, o’i bapurau", "library-barddas.html")],
    "owain-myfyr": [("1789", "Barddoniaeth Dafydd ab Gwilym", "With William Owen Pughe", "Gyda William Owen Pughe", "library-barddoniaeth-dafydd-ab-gwilym.html"),
                    ("1801–1807", "The Myvyrian Archaiology of Wales", "With Iolo Morganwg and William Owen Pughe", "Gydag Iolo Morganwg a William Owen Pughe", "book-myvyrian.html")],
    "william-owen-pughe": [("1789", "Barddoniaeth Dafydd ab Gwilym", "With Owain Myfyr", "Gydag Owain Myfyr", "library-barddoniaeth-dafydd-ab-gwilym.html"),
                           ("1792", "The Heroic Elegies and Other Pieces of Llywarc Hen", "", ""),
                           ("1801–1807", "The Myvyrian Archaiology of Wales", "With Owain Myfyr and Iolo Morganwg", "Gydag Owain Myfyr ac Iolo Morganwg", "book-myvyrian.html"),
                           ("1803", "A Welsh and English Dictionary", "", "", "ia:b2932662x_0001"),
                           ("1803", "The Cambrian Biography", "", ""),
                           ("1819", "Coll Gwynfa", "His Welsh Paradise Lost", "Ei Paradise Lost Cymraeg")],
    "thomas-charles": [("1805–1811", "Geiriadur Ysgrythyrol", "His Welsh dictionary of the Bible", "Ei eiriadur Beiblaidd", "ia:geiriadurysgryth00char"),
                       ("1807", "Hyfforddwr yn Egwyddorion y Grefydd Gristionogol", "The Instructor, his catechism", "Ei gatecism")],
    "ann-griffiths": [("1806", "Her hymns", "First printed by Thomas Charles, from the memory of her maid Ruth Evans", "Fe’u hargraffwyd gyntaf gan Thomas Charles, o gof ei morwyn Ruth Evans")],
    "carnhuanawc": [("1842", "Hanes Cymru a Chenedl y Cymry", "His history of Wales and the Welsh nation, in Welsh", "Ei hanes Cymru a chenedl y Cymry", "ia:hanescymruachen00pricgoog"),
                    ("1854–1855", "The Literary Remains of the Rev. Thomas Price", "Edited by Jane Williams (Ysgafell)", "Wedi’u golygu gan Jane Williams (Ysgafell)", "ia:literaryremainso01pric")],
    "lady-charlotte-guest": [("1838–1849", "The Mabinogion", "The first English translation of the stories", "Y cyfieithiad Saesneg cyntaf o’r chwedlau", "library-mabinogion.html")],
    "jane-williams-ysgafell": [("1848", "Artegall", "Her answer to the Blue Books", "Ei hateb i’r Llyfrau Gleision"),
                               ("1857", "The Autobiography of Elizabeth Davis", "The life of Betsi Cadwaladr in her own words", "Bywyd Betsi Cadwaladr yn ei geiriau ei hun"),
                               ("1869", "A History of Wales Derived from Authentic Sources", "", "")],
    "betsi-cadwaladr": [("1857", "An Autobiography of Elizabeth Davis, a Balaclava Nurse", "Her life in her own words, edited by Jane Williams (Ysgafell)", "Ei bywyd yn ei geiriau ei hun, wedi’i olygu gan Jane Williams (Ysgafell)")],
    "lady-llanover": [("1867", "The First Principles of Good Cookery", "", "")],
    "ieuan-gwynedd": [("1850–1851", "Y Gymraes", "The magazine for the women of Wales that he edited", "Y cylchgrawn i ferched Cymru a olygodd")],
    "r-w-morgan": [("1857", "The British Kymry, or Britons of Cambria", "", "", "library-british-kymry.html")],
    "ceiriog": [("1860", "Oriau’r Hwyr", "", ""), ("1862", "Oriau’r Bore", "", ""), ("1863", "Cant o Ganeuon", "", ""), ("1868", "Oriau Eraill", "", ""), ("1870", "Oriau’r Haf", "", "")],
    "islwyn": [("1854", "Barddoniaeth", "", ""), ("1867", "Caniadau", "", "")],
    "henry-richard": [("1866", "Letters on the Social and Political Condition of the Principality of Wales", "", "")],
    "thomas-gee": [("1854–1879", "Y Gwyddoniadur Cymreig", "The great Welsh encyclopaedia he published at Denbigh", "Y gwyddoniadur Cymraeg mawr a gyhoeddodd yn Ninbych")],
    "cranogwen": [("1870", "Caniadau Cranogwen", "", ""), ("1879–1891", "Y Frythones", "The magazine for women she edited", "Y cylchgrawn i ferched a olygodd")],
    "amy-dillwyn": [("1880", "The Rebecca Rioter", "", ""), ("1884", "Jill", "", "")],
    "daniel-owen": [("1879", "Offrymau Neillduaeth", "", ""), ("1881", "Y Dreflan", "", ""), ("1885", "Rhys Lewis", "", ""),
                    ("1891", "Profedigaethau Enoc Huws", "", ""), ("1894", "Gwen Tomos", "", ""), ("1895", "Straeon y Pentan", "", "")],
    "alfred-russel-wallace": [("1869", "The Malay Archipelago", "", ""), ("1876", "The Geographical Distribution of Animals", "", ""),
                              ("1880", "Island Life", "", ""), ("1889", "Darwinism", "", "")],
    "william-grove": [("1846", "On the Correlation of Physical Forces", "", "")],
    "henry-morton-stanley": [("1872", "How I Found Livingstone", "", ""), ("1878", "Through the Dark Continent", "", ""), ("1890", "In Darkest Africa", "", "")],
    "john-rhys": [("1877", "Lectures on Welsh Philology", "", ""), ("1900", "The Welsh People", "With David Brynmor-Jones", "Gyda David Brynmor-Jones")],
    "lewis-jones-patagonia": [("1898", "Y Wladfa Gymreig", "His history of the Welsh settlement in Patagonia", "Ei hanes y Wladfa ym Mhatagonia")],
    "om-edwards": [("1888", "Tro yn Llydaw", "", ""), ("1889", "O’r Bala i Geneva", "", ""), ("1891", "Cymru", "The monthly magazine he edited for thirty years", "Y cylchgrawn misol a olygodd am ddeng mlynedd ar hugain"),
                   ("1896", "Cartrefi Cymru", "", ""), ("1901", "Wales", "His history of Wales in the Story of the Nations", "Ei hanes Cymru yng nghyfres Story of the Nations")],
    "emrys-ap-iwan": [("1906–1909", "Homiliau", "His sermons, printed after his death", "Ei bregethau, a argraffwyd wedi’i farw")],
    "robert-owen": [("1813–1814", "A New View of Society", "", ""), ("1836–1844", "The Book of the New Moral World", "", "")],
    "robert-recorde": [("1543", "The Grounde of Artes", "", ""), ("1551", "The Pathway to Knowledg", "", ""), ("1556", "The Castle of Knowledge", "", ""),
                       ("1557", "The Whetstone of Witte", "The book that gave the world the equals sign", "Y llyfr a roddodd yr arwydd hafal i’r byd")],
    "john-dee": [("1564", "Monas Hieroglyphica", "", ""), ("1570", "The Mathematicall Praeface to Euclid", "", ""),
                 ("1577", "General and Rare Memorials Pertayning to the Perfect Arte of Navigation", "The book in which Dee championed a “British Empire”", "Y llyfr lle hyrwyddodd Dee “Ymerodraeth Brydeinig”")],
    "keir-hardie": [("1907", "From Serfdom to Socialism", "", "")],
    # ---- the twentieth century and today ----
    "john-morris-jones": [("1907", "Caniadau", "", ""), ("1913", "A Welsh Grammar, Historical and Comparative", "", ""), ("1925", "Cerdd Dafod", "His great book on the art of Welsh poetry", "Ei lyfr mawr ar gelfyddyd barddoniaeth Gymraeg")],
    "t-gwynn-jones": [("1902", "Ymadawiad Arthur", "The awdl that won him the Chair", "Yr awdl a enillodd y Gadair iddo"), ("1930", "Welsh Folklore and Folk-Custom", "", ""), ("1934", "Caniadau", "", "")],
    "w-h-davies": [("1905", "The Soul’s Destroyer", "", ""), ("1908", "The Autobiography of a Super-Tramp", "", ""), ("1911", "Songs of Joy", "With his poem Leisure", "Gyda’i gerdd Leisure")],
    "j-e-lloyd": [("1911", "A History of Wales from the Earliest Times to the Edwardian Conquest", "", ""), ("1931", "Owen Glendower", "", "")],
    "hedd-wyn": [("1917", "Yr Arwr", "The awdl that won the Black Chair at Birkenhead", "Yr awdl a enillodd y Gadair Ddu ym Mhenbedw")],
    "lloyd-george": [("1933–1936", "War Memoirs", "", "")],
    "t-h-parry-williams": [("1928", "Ysgrifau", "", ""), ("1931", "Cerddi", "", ""), ("1937", "Synfyfyrion", "", "")],
    "r-williams-parry": [("1924", "Yr Haf a Cherddi Eraill", "", ""), ("1952", "Cerddi’r Gaeaf", "", "")],
    "kate-roberts": [("1925", "O Gors y Bryniau", "", ""), ("1936", "Traed mewn Cyffion", "", ""), ("1959", "Te yn y Grug", "", ""),
                     ("1960", "Y Lôn Wen", "", ""), ("1962", "Tywyll Heno", "", "")],
    "saunders-lewis": [("1927", "Williams Pantycelyn", "", ""), ("1932", "Braslun o Hanes Llenyddiaeth Gymraeg", "", ""), ("1937", "Buchedd Garmon", "", ""),
                       ("1948", "Blodeuwedd", "", ""), ("1956", "Siwan", "", ""), ("1958", "Brad", "", ""), ("1962", "Tynged yr Iaith", "", "")],
    "cynan": [("1921", "Telyn y Nos", "", ""), ("1959", "Cerddi Cynan", "", "")],
    "lady-rhondda": [("1933", "This Was My World", "", "")],
    "d-j-williams": [("1936", "Storïau’r Tir Glas", "", ""), ("1953", "Hen Dŷ Ffarm", "", ""), ("1959", "Yn Chwech ar Hugain Oed", "", "")],
    "gwenallt": [("1934", "Plasau’r Brenin", "", ""), ("1939", "Ysgubau’r Awen", "", ""), ("1942", "Cnoi Cil", "", ""), ("1951", "Eples", "", ""), ("1959", "Gwreiddiau", "", "")],
    "t-e-lawrence": [("1926", "Seven Pillars of Wisdom", "", ""), ("1927", "Revolt in the Desert", "", "")],
    "david-jones-artist": [("1937", "In Parenthesis", "", ""), ("1952", "The Anathemata", "", "")],
    "clough-williams-ellis": [("1928", "England and the Octopus", "", "")],
    "iorwerth-peate": [("1940", "The Welsh House", "", ""), ("1972", "Tradition and Folk Life", "", "")],
    "ifor-williams": [("1930", "Pedeir Keinc y Mabinogi", "", ""), ("1935", "Canu Llywarch Hen", "", ""), ("1938", "Canu Aneirin", "", ""),
                      ("1944", "Lectures on Early Welsh Poetry", "", ""), ("1960", "Canu Taliesin", "", "")],
    "rhys-davies": [("1927", "The Withered Root", "", ""), ("1944", "The Black Venus", "", ""), ("1969", "Print of a Hare’s Foot", "", "")],
    "glyn-jones": [("1937", "The Blue Bed", "", ""), ("1956", "The Valley, the City, the Village", "", ""), ("1965", "The Island of Apples", "", ""),
                   ("1968", "The Dragon Has Two Tongues", "", "")],
    "idris-davies": [("1938", "Gwalia Deserta", "", ""), ("1943", "The Angry Summer", "", ""), ("1945", "Tonypandy and Other Poems", "", "")],
    "vernon-watkins": [("1941", "Ballad of the Mari Lwyd", "", ""), ("1945", "The Lamp and the Veil", "", ""), ("1959", "Cypress and Acacia", "", "")],
    "alun-lewis": [("1942", "Raiders’ Dawn", "", ""), ("1942", "The Last Inspection", "", ""), ("1945", "Ha! Ha! Among the Trumpets", "", "")],
    "t-rowland-hughes": [("1943", "O Law i Law", "", ""), ("1944", "William Jones", "", ""), ("1945", "Yr Ogof", "", ""), ("1946", "Chwalfa", "", ""), ("1947", "Y Cychwyn", "", "")],
    "lynette-roberts": [("1944", "Poems", "", ""), ("1951", "Gods with Stainless Ears", "", "")],
    "gwyn-thomas": [("1946", "The Dark Philosophers", "", ""), ("1949", "All Things Betray Thee", "", ""), ("1953", "A Frost on My Frolic", "", ""), ("1962", "The Keep", "His play", "Ei ddrama")],
    "dylan-thomas": [("1934", "18 Poems", "", ""), ("1936", "Twenty-five Poems", "", ""), ("1940", "Portrait of the Artist as a Young Dog", "", ""),
                     ("1946", "Deaths and Entrances", "", ""), ("1952", "Collected Poems 1934–1952", "", ""), ("1954", "Under Milk Wood", "", ""),
                     ("1955", "A Child’s Christmas in Wales", "", "")],
    "aneurin-bevan": [("1952", "In Place of Fear", "", "")],
    "ernest-jones": [("1953–1957", "Sigmund Freud: Life and Work", "", "")],
    "waldo-williams": [("1936", "Cerddi’r Plant", "With E. Llwyd Williams", "Gydag E. Llwyd Williams"), ("1956", "Dail Pren", "", "")],
    "dannie-abse": [("1954", "Ash on a Young Man’s Sleeve", "", "")],
    "r-s-thomas": [("1946", "The Stones of the Field", "", ""), ("1955", "Song at the Year’s Turning", "", ""), ("1966", "Pietà", "", ""),
                   ("1975", "Laboratories of the Spirit", "", ""), ("1985", "Neb", "His life, in Welsh", "Ei hunangofiant")],
    "raymond-williams": [("1958", "Culture and Society", "", ""), ("1960", "Border Country", "", ""), ("1961", "The Long Revolution", "", ""),
                         ("1973", "The Country and the City", "", ""), ("1976", "Keywords", "", ""), ("1989–1990", "People of the Black Mountains", "", "")],
    "bertrand-russell": [("1910–1913", "Principia Mathematica", "With Alfred North Whitehead", "Gydag Alfred North Whitehead"), ("1912", "The Problems of Philosophy", "", ""),
                         ("1945", "A History of Western Philosophy", "", ""), ("1967–1969", "The Autobiography of Bertrand Russell", "", "")],
    "alexander-cordell": [("1959", "Rape of the Fair Country", "", ""), ("1960", "The Hosts of Rebecca", "", ""), ("1969", "Song of the Earth", "", "")],
    "martyn-lloyd-jones": [("1959–1960", "Studies in the Sermon on the Mount", "", ""), ("1971", "Preaching and Preachers", "", "")],
    "caradog-prichard": [("1961", "Un Nos Ola Leuad", "", "")],
    "roald-dahl": [("1961", "James and the Giant Peach", "", ""), ("1964", "Charlie and the Chocolate Factory", "", ""), ("1970", "Fantastic Mr Fox", "", ""),
                   ("1975", "Danny, the Champion of the World", "", ""), ("1982", "The BFG", "", ""), ("1983", "The Witches", "", ""), ("1984", "Boy", "", ""), ("1988", "Matilda", "", "")],
    "jan-morris": [("1958", "Coronation Everest", "", ""), ("1968–1978", "Pax Britannica", "", ""), ("1974", "Conundrum", "", ""), ("1984", "The Matter of Wales", "", "")],
    "gwynfor-evans": [("1971", "Aros Mae", "", "")],
    "gwyn-alf-williams": [("1978", "The Merthyr Rising", "", ""), ("1982", "The Welsh in their History", "", ""), ("1985", "When Was Wales?", "", "")],
    "j-geraint-jenkins": [("1969", "The Welsh Woollen Industry", "", ""), ("1974", "Nets and Coracles", "", ""), ("1976", "Life and Tradition in Rural Wales", "", "")],
    "elaine-morgan": [("1972", "The Descent of Woman", "", ""), ("1982", "The Aquatic Ape", "", "")],
    "kyffin-williams": [("1973", "Across the Straits", "", ""), ("1991", "A Wider Sky", "", "")],
    "t-llew-jones": [("1975", "Tân ar y Comin", "", "")],
    "ken-follett": [("1978", "Eye of the Needle", "", ""), ("1989", "The Pillars of the Earth", "", ""), ("2010", "Fall of Giants", "", "")],
    "gillian-clarke": [("1978", "The Sundial", "", ""), ("1982", "Letter from a Far Country", "", ""), ("1989", "Letting in the Rumour", "", ""), ("2012", "Ice", "", "")],
    "rowan-williams": [("1979", "The Wound of Knowledge", "", "")],
    "geraint-evans": [("1984", "A Knight at the Opera", "", "")],
    "meic-stephens": [("1986", "The Oxford Companion to the Literature of Wales", "The book he edited", "Y llyfr a olygodd")],
    "edward-bowen": [("1987", "Radar Days", "", "")],
    "gwyneth-lewis": [("1990", "Sonedau Redsa", "", ""), ("1995", "Parables & Faxes", "", ""), ("2002", "Sunbathing in the Rain", "", ""), ("2003", "Keeping Mum", "", "")],
    "steve-jones": [("1993", "The Language of the Genes", "", ""), ("1999", "Almost Like a Whale", "", "")],
    "mererid-hopwood": [("2008", "O Ran", "The book that won her the Prose Medal", "Y llyfr a enillodd y Fedal Ryddiaith iddi")],
    "julia-gillard": [("2014", "My Story", "", "")],
}


def _year(d):
    import re
    m = re.search(r"\d{3,4}", d)
    return int(m.group()) if m else 0


def setup(people, refs_lists):
    """people: D.PEOPLE; refs_lists: every reading list's items. Adds the reading-list books found by author name."""
    global NAMES
    NAMES = {p[0]: (p[3], p[4]) for p in people}
    bad = [s for s in W if s not in NAMES]
    if bad:
        print("WARNING: author_books.py has books for people with no page:", bad)
    by_name = {}
    for p in people:
        by_name.setdefault(p[3], []).append(p[0])
    for it in refs_lists:
        if it[0] == "w":
            continue
        for n, slugs in by_name.items():
            a = it[1]
            if len(slugs) == 1 and slugs[0] not in NOT_AUTO and (a == n or a.startswith(n + " (") or a.startswith(n + ",")):
                s = slugs[0]
                have = {_key(b[1]) for b in W.get(s, [])}
                if _key(it[2]) not in have and not any(_key(it[2]).startswith(h) or h.startswith(_key(it[2])) for h in have):
                    W.setdefault(s, []).append((_det_year(it[3]), it[2], it[4], it[5], it[6] if len(it) > 6 and it[6] else ""))


def _key(t):
    import re
    return re.sub(r"[^a-z0-9]+", "", t.lower().split(":")[0].split(" (")[0])


def _det_year(det):
    import re
    m = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", det or "")
    return m.group() if m else ""


NAMES = {}


def box(slug, bi, e, buy=None):
    """The "Books and writings" section for a person page, or ""."""
    books = W.get(slug)
    if not books:
        return ""
    rows = sorted(books, key=lambda b: (_year(b[0]) or 9999))
    lis = ""
    for b in rows:
        date, title = b[0], b[1]
        nen, ncy = (b[2], b[3]) if len(b) > 3 else ("", "")
        link = b[4] if len(b) > 4 else ""
        t = f"<cite>{e(title)}</cite>"
        if link.startswith("ia:"):
            t = f'<a href="https://archive.org/details/{e(link[3:])}" target="_blank" rel="noopener">{t} ↗</a>'
            tag = bi("scan", "sgan")
        elif link.startswith("http"):
            t = f'<a href="{e(link)}" target="_blank" rel="noopener">{t} ↗</a>'
            tag = ""
        elif link:
            t = f'<a href="{link}">{t}</a>'
            tag = bi("in the library", "yn y llyfrgell") if link.startswith("library-") else ""
        else:
            tag = ""
        note = bi(nen, ncy) if nen else ""
        extra = f' <span class="ab-tag">{tag}</span>' if tag else ""
        shop = buy(NAMES.get(slug, ("",))[0], title) if (buy and not link and _year(date) >= 1850) else ""
        lis += (f'<li><span class="ab-y">{e(date)}</span> {t}{extra}' + (f'<span class="ref-n">{note}</span>' if note else "")
                + (shop or "") + "</li>")
    en, cy = NAMES.get(slug, ("", ""))
    head_en, head_cy = f"Books and writings of {en}", f"Llyfrau a gwaith {cy}"
    intro = (f'<p class="refs-i">{bi("Oldest first. A link opens the book here, in the library or as a scan.", "Yr hynaf yn gyntaf. Mae dolen yn agor y llyfr yma, yn y llyfrgell neu fel sgan.")}</p>'
             if any(len(b) > 4 and b[4] and not b[4].startswith("http") for b in rows) or not (buy and all(_year(b[0]) >= 1850 for b in rows)) else
             f'<p class="refs-i">{bi("Oldest first. Buy links go to Amazon and AbeBooks.", "Yr hynaf yn gyntaf. Mae’r dolenni Prynu yn mynd i Amazon ac AbeBooks.")}</p>')
    return (f'<section class="tight author-books" id="books"><div class="wrap"><h2 class="sub-h">{bi(head_en, head_cy)}</h2>'
            f'{intro}'
            f'<ul class="ab-list">{lis}</ul></div></section>')
