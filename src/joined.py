"""Thin sections joined into full chapters (Ifan, 29 Dec 2026: "i dont want pages broken up so much ... fix this page and
all other pages like this"). No text is written here: a plan only says which of a page's own sections stand together.

JOIN["<kind>:<key>"] = (n, plan)   n = how many sections the page had, the opening included (it is section 0; each "## "
heading starts the next). plan = [(head, [sections]), ...] in reading order: head is the section whose heading is kept
(usually one of the group), None for the opening. Every section must be used once. The same plan serves English and Cymraeg.
A top-up added later (sections after n) stays at the end under its own heading.
FIX["<kind>:<key>"] = [(old, new), ...]: a few words mended where a sentence has a new neighbour, in either language.
Later plans stand in batch files, src/joined_b*.py (same three tables).
See the sections of a page, numbered:  python3 src/joined.py event "The Penrhyn lockout"
Called at the end of five.weave() (person, event, town, battle) and by place_long.py and welshtexts.py.
"""
# QUOTE["<kind>:<key>"] = [(start of a "> " quote, English lead-in, Cymraeg lead-in), ...]: the set-apart quote goes inside the
# paragraph before it, in quotation marks after its lead-in, with its source mark (three at most stay set apart on a page).
QUOTE = {}
JOIN = {
    # 30 Dec 2026
    "person:morgan-hen": (15, [(None, [0, 1]), (2, [2, 6, 7]), (8, [3, 8]), (9, [9]), (10, [10]), (11, [11]), (12, [12]),
                               (13, [13]), (14, [4, 5, 14])]),
    "person:morgan-mwynfawr": (18, [(None, [0, 1]), (2, [2, 10, 11, 5]), (3, [3, 8, 9]), (12, [12]), (4, [4, 7]),
                                    (13, [6, 13]), (14, [14]), (15, [15, 16]), (17, [17])]),
    "person:hopcyn-ap-tomos": (15, [(None, [0]), (1, [1, 3, 6]), (2, [2, 7, 8]), (9, [9]), (10, [4, 10]), (11, [11]), (12, [12]),
                                    (13, [13, 5, 14])]),
    "event:Wales beat the All Blacks, 1953": (18, [(None, [0, 1]), (10, [9, 10]), (4, [3, 4]), (5, [2, 5, 6, 7, 8]),
                                                   (11, [12, 11, 13]), (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "event:Glyndŵr’s rising": (21, [(None, [0, 1, 4]), (2, [2, 5, 3, 8]), (6, [6, 7]), (11, [11]), (16, [16]), (17, [17]), (18, [18]),
                                    (19, [19]), (20, [20]), (12, [12]), (13, [13, 14, 9]), (15, [15, 10])]),
    "event:The Book of Aneirin": (18, [(None, [0, 1, 2]), (9, [5, 6, 9]), (4, [4]), (8, [8]), (3, [3, 10, 7]), (12, [12, 11]),
                                       (13, [13]), (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "event:Wales and France make a treaty": (26, [(None, [0, 1]), (12, [12, 10, 13]), (1, [7, 9]), (14, [4, 11, 5, 14]), (16, [16, 15]),
                                                  (20, [20]), (21, [21, 22]), (6, [3, 6, 17, 18]), (23, [8, 2, 23]), (25, [24, 19, 25])]),
    "event:Victory at Moel-y-don": (20, [(None, [0, 1, 6, 2, 8, 3]), (4, [4, 10, 7]), (11, [11, 12]), (15, [15]), (16, [16]), (17, [17, 5]),
                                         (13, [9, 13]), (14, [14]), (18, [18, 19])]),
    "event:The Penrhyn lockout": (18, [(None, [0, 1]), (10, [10]), (2, [3, 2, 4]), (5, [5, 6, 8]), (11, [7, 11]), (12, [12]), (9, [9, 13]),
                                       (14, [14]), (15, [15]), (16, [16]), (17, [17])]),
    "text:benfras-mab-duw": (9, [(None, [0]), (1, [1]), (2, [2]), (3, [3, 7]), (4, [4, 5, 6]), (8, [8])]),
    # 31 Dec 2026
    "person:r-w-morgan": (14, [(None, [0]), (1, [1, 2, 3]), (5, [4, 5]), (6, [6, 7]), (10, [10]), (11, [11]), (12, [12]), (8, [8]),
                               (13, [13, 9])]),
    "person:ray-milland": (20, [(None, [0]), (1, [1, 2, 3, 4]), (15, [15]), (16, [16]), (5, [5, 11, 12]), (6, [6, 17]),
                                (18, [18, 13, 7]), (8, [8, 14]), (19, [19, 9]), (10, [10])]),
    "place:castellhenllys": (19, [(None, [0]), (1, [1, 2, 16]), (3, [3]), (4, [4]), (5, [5]), (6, [6]), (7, [7]), (9, [17, 9]),
                                  (10, [10]), (12, [8, 12]), (13, [13]), (14, [14, 11]), (15, [18, 15])]),
    "place:strataflorida": (15, [(None, [0]), (1, [1, 7, 6, 8]), (10, [10]), (11, [11]), (12, [2, 12]), (13, [13]), (9, [14, 9]),
                                 (4, [3, 5, 4])]),
    "event:The Methodist revival": (23, [(None, [0]), (1, [1, 4, 5]), (2, [2, 8, 9]), (15, [15]), (16, [16]), (17, [6, 7, 17, 18]),
                                         (11, [19, 11, 12]), (20, [20]), (13, [13, 21]), (14, [14]), (22, [3, 10, 22])]),
    "place:celyn": (16, [(None, [0]), (10, [1, 10]), (11, [11]), (12, [12]), (13, [13]), (2, [2, 6, 3]), (14, [14]), (7, [7, 8, 9]),
                         (4, [4, 5]), (15, [15])]),
    "place:pentreifan": (16, [(None, [0]), (2, [1, 2, 3, 4, 7]), (8, [8, 9]), (10, [5, 10]), (11, [11]), (12, [12, 6]), (13, [13]),
                              (14, [14]), (15, [15])]),
    "person:elen-luyddog": (15, [(None, [0]), (1, [1, 2]), (9, [9]), (10, [10]), (11, [11]), (12, [12]), (13, [13]), (4, [4, 5]),
                                 (6, [6]), (3, [3, 8]), (14, [7, 14])]),
    "person:isaac-carter": (17, [(None, [0]), (9, [9]), (10, [10]), (13, [13]), (2, [1, 2, 11, 6]), (14, [14]), (15, [3, 15]), (4, [4, 7]),
                                 (12, [12]), (16, [16, 5, 8])]),
    "event:Tinopolis": (20, [(None, [0, 1]), (9, [9, 5]), (13, [13]), (14, [14, 2, 4]), (10, [10, 15, 11]), (6, [6]), (18, [12, 18, 7]),
                             (17, [3, 8, 17]), (19, [16, 19])]),
}
# MOVE["<kind>:<key>"] = [(start of an English paragraph, "before" or "after", start of the English line it goes beside)]:
# the Cymraeg paragraph in the same place moves with it.
MOVE = {
    "event:Glyndŵr’s rising": [("Ruthin takes its name", "after", "On 18 September they fell on Ruthin")],
    "event:Wales beat the All Blacks, 1953": [("The captain that day", "before", "## Cardiff first, 21 November")],
    "text:benfras-mab-duw": [("The awdl sets an order", "before", "## The text on this page")],
    "event:The Penrhyn lockout": [("When the quarry reopened on 11 June 1901", "after", "## Bethesda Before Parliament")],
    "event:Wales and France make a treaty": [("Young was probably behind", "after", "In return he asked the French king"),
                                             ("Owain’s later letter to the French king", "after", "Young was probably behind"),
                                             ("!! seal", "after", "Owain’s later letter to the French king")],
    "event:Victory at Moel-y-don": [("> ‘With a great flow", "after", "The turning tide left the English")],
    "person:morgan-hen": [("Like his great contemporary Hywel Dda", "before", "## Gwlad Morgan")],
    "person:ray-milland": [("Then he stepped behind the camera himself", "after", "## Behind the camera"),
                           ("He directed five films himself", "after", "Then he stepped behind the camera himself"),
                           ("Through all those changes", "before", "In 1974 he told his life story"),
                           ("From his first part in 1929", "after", "Children of the 1970s knew him"),
                           ("Neath never forgot him", "after", "In March 2026"), ("!! holy-neath-abbey", "after", "Neath never forgot him"),
                           ("Away from the cameras", "after", "!! holy-neath-abbey")],
    "person:elen-luyddog": [("Her story has often been tangled", "before", "## Sarn Helen"),
                            ("Her name, Luyddog", "before", "Elen of the Hosts is the first great heroine")],
    "person:isaac-carter": [("When Carter moved to Carmarthen, probably", "after", "About 1725 Carter moved his press"),
                            ("Carter’s craft outlived him", "after", "The church of St Peter, where Carter was buried")],
    "event:Tinopolis": [("Many Llanelli men followed the trade abroad", "after", "The tariff let an American industry"),
                        ("The workers had learned to stand together", "before", "Llanelli people are sometimes called"),
                        ("In 1890 nearly 2,000 tinplate workers", "after", "The workers had learned to stand together")],
}
FIX = {
    "person:r-w-morgan": [
        ("His books have never stopped being read: in 1933", "In 1933"),
        ("Ni pheidiodd neb â darllen ei lyfrau: yn 1933", "Yn 1933"),
        ("ar noswyl 20 Awst 1485", "gyda’r nos ar 20 Awst 1485"),
    ],
    "place:castellhenllys": [
        ("tŷ’r Pennaeth, yn 1999", "y tŷ mawr, yn 1999"),
    ],
    "place:pentreifan": [
        ("He had his own view of why it was raised.", "Owen had his own view of why the stone was raised."),
        ("Roedd ganddo ei farn ei hun pam y codwyd ef.", "Roedd gan Owen ei farn ei hun pam y codwyd y maen."),
        ("George Owen of Henllys did far more", "Owen did far more"), ("Gwnaeth George Owen o Henllys lawer mwy", "Gwnaeth Owen lawer mwy"),
        ("It has long been seen as a tomb", "Pentre Ifan has long been seen as a tomb"),
        ("Ers tro fe’i gwelwyd fel beddrod", "Ers tro gwelwyd Pentre Ifan fel beddrod"),
        (" W. F. Grimes dug here in 1936–37, and further digs in 1958–59 found more side stones and the remains of the cairn.[[cite:g03-coflein-pentreifan,g40-cadw-pentreifan]]", ""),
        (" Bu W. F. Grimes yn cloddio yma yn 1936–37, a chafodd cloddio pellach yn 1958–59 ragor o feini ochr ac olion y garnedd.[[cite:g03-coflein-pentreifan,g40-cadw-pentreifan]]", ""),
        ("before the excavators came.", "before the excavators came. W. F. Grimes dug here in 1936–37, and further digs in 1958–59 found more side stones and the remains of the cairn.[[cite:g03-coflein-pentreifan,g40-cadw-pentreifan]]"),
        ("cyn i’r cloddwyr gyrraedd.", "cyn i’r cloddwyr gyrraedd. Bu W. F. Grimes yn cloddio yma yn 1936–37, a chafodd cloddio pellach yn 1958–59 ragor o feini ochr ac olion y garnedd.[[cite:g03-coflein-pentreifan,g40-cadw-pentreifan]]"),
    ],
    "person:elen-luyddog": [
        ("Her story has often been tangled with that of Helena, mother of the emperor Constantine, for Henry of Huntingdon first made Helena", "Henry of Huntingdon first made Helena"),
        ("Clymwyd ei hanes yn aml wrth hanes Helena, mam yr ymerawdwr Cystennin, oherwydd Henry o Huntingdon a wnaeth", "Henry o Huntingdon a wnaeth"),
        ("The greatest of her roads", "The greatest of Elen’s roads"),
        ("Mae’r fwyaf o’i ffyrdd yn", "Mae’r fwyaf o ffyrdd Elen yn"),
        ("un estyll yn", "un estyllen yn"),
    ],
    "person:ray-milland": [
        ("Then he stepped behind the camera himself", "In the 1950s he stepped behind the camera himself"),
        ("Yna camodd y tu ôl i’r camera ei hun", "Yn y 1950au camodd y tu ôl i’r camera ei hun"),
        ("Before his blue plaque went up on the family home in Dalton Road, the", "Before the plaque went up, the"),
        ("Cyn i’w blac glas fynd ar gartref y teulu yn Heol Dalton, gwahoddwyd", "Cyn gosod y plac, gwahoddwyd"),
        ("The Neath Antiquarian Society, who had put his name forward, recalled", "The Society recalled"),
        ("Cofiodd Cymdeithas Hynafiaethol Castell-nedd, a’i henwebodd, sut", "Cofiodd y Gymdeithas sut"),
        ("Neath Antiquarian Society, who proposed it, recall how proud he was of his roots: ‘I tell them I’m not English. I’m Welsh.’", "It was the Neath Antiquarian Society who proposed it."),
        ("Mae Cymdeithas Hynafiaethol Castell-nedd, a’i cynigiodd, yn cofio mor falch oedd o’i wreiddiau: ‘I tell them I’m not English. I’m Welsh.’", "Cymdeithas Hynafiaethol Castell-nedd a’i cynigiodd."),
        ("Neath remembers the Oscar, but the road to it was a long one, and it went on long after.", "The road to the Oscar was a long one."),
        ("Mae Castell-nedd yn cofio’r Oscar, ond hir fu’r ffordd ato, ac aeth yn ei blaen ymhell wedyn.", "Hir fu’r ffordd at yr Oscar."),
        ("That night The Lost Weekend won four Oscars, among them Best Picture and Best Director for Billy Wilder.", "The film itself was named Best Picture, and Billy Wilder won Best Director."),
        ("Y noson honno enillodd The Lost Weekend bedwar Oscar, yn eu plith y Llun Gorau a’r Cyfarwyddwr Gorau i Billy Wilder.", "Enwyd y ffilm ei hun yn Llun Gorau, ac enillodd Billy Wilder wobr y Cyfarwyddwr Gorau."),
        ("It was the courage of those years that won him the part of his life.", "It was courage that won him the part of his life."),
        ("Gwroldeb y blynyddoedd hynny a enillodd iddo ran ei fywyd.", "Gwroldeb a enillodd iddo ran ei fywyd."),
        ("He went on to star in Golden Earrings with Marlene Dietrich, Fritz Lang’s Ministry of Fear and The Big Clock, and in 1954 he played opposite Grace Kelly in Alfred Hitchcock’s Dial M for Murder.", "He starred too in Golden Earrings with Marlene Dietrich."),
        ("Aeth ymlaen i serennu yn Golden Earrings gyda Marlene Dietrich, Ministry of Fear Fritz Lang a The Big Clock, ac yn 1954 chwaraeodd gyferbyn â Grace Kelly yn Dial M for Murder Alfred Hitchcock.", "Serennodd hefyd yn Golden Earrings gyda Marlene Dietrich."),
        ("He turned director too, with the western A Man Alone in 1955, followed by the film noir Lisbon and the nuclear thriller Panic in Year Zero!, and he starred", "The film noir Lisbon was one of the five, and Panic in Year Zero! was a nuclear thriller. He starred"),
        ("Trodd yn gyfarwyddwr hefyd, gyda’r ffilm gowboi A Man Alone yn 1955, ac wedyn y film noir Lisbon a’r ffilm gyffro niwclear Panic in Year Zero!, a serennodd", "Y film noir Lisbon oedd un o’r pump, a ffilm gyffro niwclear oedd Panic in Year Zero! Serennodd"),
        ("He directed five films himself, from A Man Alone in 1955 to Hostile Witness in 1967, playing a part in each of them.", "In all he directed five films, and he played a part in each of them."),
        ("Cyfarwyddodd bum ffilm ei hun, o A Man Alone yn 1955 hyd Hostile Witness yn 1967, gan chwarae rhan ym mhob un.", "Cyfarwyddodd bum ffilm i gyd, a chwaraeodd ran ym mhob un."),
    ],
    "place:strataflorida": [
        ("own foundation, and he confirmed its lands in a charter of 1184; he also", "own foundation; he also"),
        ("ei hun, a chadarnhaodd ei thiroedd mewn siarter yn 1184; sefydlodd", "ei hun; sefydlodd"),
        ("The abbey was first founded in 1164 by Robert fitz Stephen, with monks from Whitland, and the Lord Rhys soon took over its patronage.", "The first founder, in 1164, was Robert fitz Stephen, with monks from Whitland."),
        ("Sefydlwyd yr abaty gyntaf yn 1164 gan Robert fitz Stephen, gyda mynaich o Hendy-gwyn, a chyn hir cymerodd yr Arglwydd Rhys ei nawdd drosodd.", "Y sylfaenydd cyntaf, yn 1164, oedd Robert fitz Stephen, gyda mynaich o Hendy-gwyn."),
        ("wished to give him the Chair.[[cite:g77-bbc-canrif1916,pm-hwyn-dwb]]", "wished to give him the Chair.[[cite:g77-bbc-canrif1916,pm-hwyn-dwb]] So the abbey that kept the chronicle of the princes, and holds the graves of its princes and its great poet, has never lost its place in the songs of Wales."),
        ("ddymuno rhoi’r Gadair iddo.[[cite:g77-bbc-canrif1916,pm-hwyn-dwb]]", "ddymuno rhoi’r Gadair iddo.[[cite:g77-bbc-canrif1916,pm-hwyn-dwb]] Felly nid yw’r abaty a gadwodd gronicl y tywysogion, ac sy’n dal beddau ei dywysogion a’i fardd mawr, erioed wedi colli ei le yng nghaneuon Cymru."),
    ],
    "event:The Methodist revival": [
        ("To see how that fire first caught", "To see how the fire of the revival first caught"),
        ("I weld sut y cydiodd y tân hwnnw gyntaf", "I weld sut y cydiodd tân y diwygiad gyntaf"),
        (" In 1742 they joined themselves and their societies into an Association.[[cite:pv-harris-dwb]]", ""),
        (" Yn 1742 unasant hwy eu hunain a’u seiadau yn Gymdeithasfa.[[cite:pv-harris-dwb]]", ""),
        ("to gather into Quarterly Associations.[[cite:g12-powys-harris]]", "to gather into Quarterly Associations.[[cite:g12-powys-harris]] In 1742 Harris and Rowland joined themselves and their societies into an Association.[[cite:pv-harris-dwb]]"),
        ("i ymgasglu’n Gymdeithasfaoedd Chwarterol.[[cite:g12-powys-harris]]", "i ymgasglu’n Gymdeithasfaoedd Chwarterol.[[cite:g12-powys-harris]] Yn 1742 unodd Harris a Rowland hwy eu hunain a’u seiadau yn Gymdeithasfa.[[cite:pv-harris-dwb]]"),
        (", with thousands coming to communion on the great Sundays", ""),
        (", gyda miloedd yn dod i’r cymun ar y Suliau mawr", ""),
        ("The greatest Welshman of his age did not rest once the first fire had spread.", "Harris did not rest once the first fire had spread."),
        ("Ni orffwysodd Cymro mwyaf ei oes wedi i’r tân cyntaf ledu.", "Ni orffwysodd Harris wedi i’r tân cyntaf ledu."),
    ],
    "place:celyn": [
        ("communities where Welsh was the only language", "communities where Cymraeg was the only language"),
        ("In those six years the people", "Through those years the people"),
        ("Yn y chwe blynedd hynny gwnaeth", "Drwy’r blynyddoedd hynny gwnaeth"),
        ("On 21 November 1956 all but five members of the community marched through the streets of Liverpool carrying banners against the plan.", "All but five members of the community marched through the streets of Liverpool that November, carrying banners against the plan."),
        ("Ar 21 Tachwedd 1956 gorymdeithiodd pawb ond pump o’r gymuned drwy strydoedd Lerpwl yn cario baneri yn erbyn y cynllun.", "Gorymdeithiodd pawb ond pump o’r gymuned drwy strydoedd Lerpwl y mis Tachwedd hwnnw, yn cario baneri yn erbyn y cynllun."),
    ],
    "person:isaac-carter": [
        ("When Carter moved to Carmarthen, probably to make use of the greater trade of the larger town, his books", "He moved, probably, to make use of the greater trade of the larger town, and his books"),
        ("Pan symudodd Carter i Gaerfyrddin, yn ôl pob tebyg i fanteisio ar fasnach fwy y dref fwy, tyfodd", "Symudodd, yn ôl pob tebyg, i fanteisio ar fasnach fwy y dref fwy, a thyfodd"),
        ("He was not the only printer", "Carter was not the only printer"),
        ("Nid ef oedd yr unig argraffydd", "Nid Carter oedd yr unig argraffydd"),
        ("y wasg a ddaeth Isaac Carter gyntaf i lan Teifi", "y wasg y daeth Isaac Carter â hi gyntaf i lan Teifi"),
        ("Bu Atpar, ysgrifennodd", "Bu Adpar, ysgrifennodd"),
        ("blwyf lle safai Atpar", "blwyf lle safai Adpar"),
        ("Adpar, where the first press stood in 1718, was also called Trefhedyn, in the parish of Llandyfrïog in Cardiganshire, beside Newcastle Emlyn. Owain", "Owain"),
        ("Gelwid Adpar, lle safai’r wasg gyntaf yn 1718, hefyd yn Drefhedyn, ym mhlwyf Llandyfrïog yng Ngheredigion, wrth ymyl Castellnewydd Emlyn. Cipiodd", "Cipiodd"),
        ("The church of St Peter, where Carter was buried on 4 May 1741, is recorded", "St Peter’s church is recorded"),
        ("Cofnodir eglwys San Pedr, lle claddwyd Carter ar 4 Mai 1741, o’r", "Cofnodir eglwys San Pedr o’r"),
    ],
    "event:Tinopolis": [
        ("In 1890 nearly 2,000 tinplate workers marched from People’s Park to Yspitty.[[cite:ib-llanellich]]", ""),
        ("Yn 1890 gorymdeithiodd bron 2,000 o weithwyr tunplat o Barc y Bobl i Yspitty.[[cite:ib-llanellich]]", ""),
        ("marched to Yspitty in September 1890", "marched from People’s Park to Yspitty in September 1890"),
        ("o weithwyr tunplat i Yspitty ym mis Medi 1890", "o weithwyr tunplat o Barc y Bobl i Yspitty ym mis Medi 1890"),
        ("s sold for £5,100 to Sir John Jones Jenkins, later Lord Glantawe.[[cite:t0612a-lch-women]]", "s sold for £5,100 to Sir John Jones Jenkins, later Lord Glantawe.[[cite:t0612a-lch-women]][[cite:ib-llanellich]]"),
        ("0 i Syr John Jones Jenkins, yr Arglwydd Glantawe yn ddiweddarach.[[cite:t0612a-lch-women]]", "0 i Syr John Jones Jenkins, yr Arglwydd Glantawe yn ddiweddarach.[[cite:t0612a-lch-women]][[cite:ib-llanellich]]"),
        ("Behind the proud name lay", "Behind the proud name of Tinopolis lay"),
        ("Y tu ôl i’r enw balch roedd", "Y tu ôl i’r enw balch Tinopolis roedd"),
        ("By the end of the century the tinplate", "By the end of the nineteenth century the tinplate"),
        ("Erbyn diwedd y ganrif gwneuthurwyr", "Erbyn diwedd y bedwaredd ganrif ar bymtheg gwneuthurwyr"),
        ("never let the name go", "never let the name of Tinopolis go"),
        ("gollwng gafael ar yr enw.", "gollwng gafael ar yr enw Tinopolis."),
        ("a didolid, paciwyd ac anfonwyd y platiau", "a didolid, pecid ac anfonid y platiau"),
        ("The tariff let an American industry grow up behind it, and the 1890s brought", "The 1890s brought"),
        ("Gadawodd y doll i ddiwydiant Americanaidd dyfu y tu ôl iddi, a daeth y 1890au â’r don", "Daeth y 1890au â’r don"),
    ],
    "event:Glyndŵr’s rising": [
        ("Fifteen leading men met at his home that day and decided", "Fifteen leading men met at Owain’s home on the day he was proclaimed, and decided"),
        ("Cyfarfu pymtheg o wŷr blaenllaw yn ei gartref y diwrnod hwnnw a phenderfynu", "Cyfarfu pymtheg o wŷr blaenllaw yng nghartref Owain ar ddiwrnod ei gyhoeddi’n Dywysog, a phenderfynu"),
        ("On 18 September they fell on Ruthin", "On 18 September Owain and his men fell on Ruthin"),
        ("Ar 18 Medi ymosodasant ar Ruthun, cartref cymydog a gelyn Owain, yr arglwydd Grey", "Ar 18 Medi ymosododd Owain a’i wŷr ar Ruthun, cartref ei gymydog a’i elyn, yr arglwydd Grey"),
        ("Gruffudd and Philip Hanmer, his brothers-in-law, were", "The two Hanmer brothers were"),
        ("Roedd Gruffudd a Philip Hanmer, ei frodyr-yng-nghyfraith, yn feibion", "Roedd y ddau frawd Hanmer yn feibion"),
        ("Cyfarfuant ym Mhilalé", "Cyfarfuant ym Mhyllalai"),
    ],
    "event:Wales beat the All Blacks, 1953": [
        ("had already been beaten once in Cardiff on that tour, 8–3 by the Cardiff club, and five of Cardiff’s backs were in the Welsh side.", "came to the December match already beaten once in Cardiff."),
        ("It did not go to plan at first.", "It did not go to plan for Wales at first."),
        ("Roedd Crysau Duon Bob Stuart eisoes wedi’u curo unwaith yng Nghaerdydd ar y daith honno, 8–3 gan glwb Caerdydd, ac roedd pump o olwyr Caerdydd yn nhîm Cymru.", "Daeth Crysau Duon Bob Stuart i gêm mis Rhagfyr wedi’u curo unwaith yng Nghaerdydd eisoes."),
        ("Nid aeth pethau yn ôl y bwriad i ddechrau.", "Nid aeth pethau yn ôl y bwriad i Gymru i ddechrau."),
    ],
    "event:The Penrhyn lockout": [
        ("By the spring of 1903 the quarrymen’s cause had reached the floor of the House of Commons.", "The next month the House debated the quarrymen’s cause again."),
        ("Erbyn gwanwyn 1903 roedd achos y chwarelwyr wedi cyrraedd llawr Tŷ’r Cyffredin.", "Y mis canlynol bu’r Tŷ’n trafod achos y chwarelwyr eto."),
    ],
    "event:Wales and France make a treaty": [
        ("The help came. On 22 July", "On 22 July"), ("Daeth y cymorth. Ar 22 Gorffennaf", "Ar 22 Gorffennaf"),
        ("The help the treaty promised came with the summer of 1405. Command", "Command"),
        ("Daeth y cymorth a addawyd yn y cytundeb gyda haf 1405. Rhoddwyd", "Rhoddwyd"),
        ("Young was probably behind", "Gruffudd Young was probably behind"), ("mai Young oedd", "mai Gruffudd Young oedd"),
        ("is still kept among the archives of the French government in Paris.", "is still kept in Paris."),
        ("ymhlith archifau llywodraeth Ffrainc ym Mharis o hyd", "ym Mharis o hyd"),
        ("Charles VI received Owain’s envoys, and the treaty was made", "The treaty was made"),
        ("Croesawodd Siarl VI lysgenhadon Owain, a gwnaed", "Gwnaed"),
        ("at Bened XIII", "at Fenedict XIII"),
        ("a chwech a phedwar ugain o gynrychiolwyr", "ac un ar bymtheg a phedwar ugain o gynrychiolwyr"),
        ("ac ac yntau eisoes â chefnogaeth dawel yr Albanwyr, fod", "a chan fod ganddo eisoes gefnogaeth dawel yr Albanwyr, fod"),
    ],
    "event:Victory at Moel-y-don": [
        ("The victory on the Menai gave strength to the answers that the Welsh sent that November to Archbishop John Peckham, who had come offering terms.",
         "Archbishop John Peckham had come that November offering terms, and the victory on the Menai gave strength to the answers the Welsh sent him."),
        ("Rhoddodd y fuddugoliaeth ar y Fenai nerth i’r atebion a anfonodd y Cymry y mis Tachwedd hwnnw at yr Archesgob John Peckham, a oedd wedi dod i gynnig telerau.",
         "Roedd yr Archesgob John Peckham wedi dod y mis Tachwedd hwnnw i gynnig telerau, a rhoddodd y fuddugoliaeth ar y Fenai nerth i’r atebion a anfonodd y Cymry ato."),
        ("Eto trinia Edward", "Eto triniai Edward"),
    ],
    "person:morgan-hen": [
        ("Ystradyw and Ewias, carried the line on; his son Hywel", "Ystradyw and Ewias, had a son of his own to follow him; Hywel"),
        ("a ddygodd y llinach ymlaen; bu farw ei fab Hywel", "oedd tad Hywel; bu farw Hywel"),
        ("His kingdom passed to the sons", "Morgan’s kingdom passed to the sons"), ("Aeth ei deyrnas i’r", "Aeth teyrnas Morgan i’r"),
    ],
    "person:morgan-mwynfawr": [
        ("## Y Rhoddwr", "## Y Noddwr"), ("Mae ei geraint Arthfael", "Mae ei gâr Arthfael"),
        ("The chariot of Morgan Mwynfawr keeps fine company in the list of the Thirteen Treasures of the Island of Britain, which were in the North.", "The chariot keeps fine company in that list of treasures, which were in the North."),
        ("Mae cerbyd Morgan Mwynfawr mewn cwmni da yn rhestr Tri Thlws ar Ddeg Ynys Prydain, a oedd yn y Gogledd.", "Mae’r cerbyd mewn cwmni da yn y rhestr honno o dlysau, a oedd yn y Gogledd."),
    ],
    "person:hopcyn-ap-tomos": [
        ("was one of the five poets whose awdlau to Hopcyn are in the Red Book, with Dafydd y Coed, Madog Dwygraig, Meurig ab Iorwerth and Ieuan Llwyd ab y Gargam.", "was one of those five poets."),
        ("yn un o’r pum bardd y mae eu hawdlau i Hopcyn yn y Llyfr Coch, gyda Dafydd y Coed, Madog Dwygraig, Meurig ab Iorwerth ac Ieuan Llwyd ab y Gargam.", "yn un o’r pum bardd hynny."),
        ("It was while he lay at Carmarthen that Owain sent for Hopcyn. ", ""), ("Tra oedd yng Nghaerfyrddin yr anfonodd Owain am Hopcyn. ", ""),
    ],
    "event:The Book of Aneirin": [
        ("It was written on vellum by monks", "This is the book written on vellum by monks"), ("Fe’i hysgrifennwyd ar femrwn", "Dyma’r llyfr a ysgrifennwyd ar femrwn"),
        ("yn cael ei chadw yn y Llyfrgell Genedlaethol", "yn cael ei gadw yn y Llyfrgell Genedlaethol"),
        ("Y Gododdin oedd y Brython a drigai", "Y Gododdin oedd y Brythoniaid a drigai"),
        ("yn dangos y bu’r Gymraeg unwaith yn cael ei siarad", "yn dangos i’r Gymraeg unwaith gael ei siarad"),
        ("droi ei thudalennau ar-lein", "droi tudalennau’r llyfr ar-lein"),
    ],
}

def _batches():
    """More plans, a file for each group of pages: src/joined_b*.py, each with its own JOIN, MOVE and FIX."""
    import glob
    import importlib
    import os
    if os.environ.get("JOINED_BASE"):   # to see the pages of the batch files as they were before joining
        return
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(os.path.join(here, "joined_b*.py"))):
        m = importlib.import_module(os.path.basename(f)[:-3])
        for mine, theirs in ((JOIN, m.JOIN), (MOVE, m.MOVE), (FIX, m.FIX)):
            twice = set(mine) & set(theirs)
            if twice:
                raise SystemExit(f"{f}: these pages already have a plan: {sorted(twice)}")
            mine.update(theirs)
        QUOTE.update(getattr(m, "QUOTE", {}))


_batches()


def sections(lines):
    out = [[]]
    for a in lines:
        if a.startswith("## "):
            out.append([])
        out[-1].append(a)
    return out


def _lines(k, lines, n, plan):
    ss = sections(lines)
    if len(ss) < n:
        raise SystemExit(f"src/joined.py: '{k}' has {len(ss)} sections, its plan was made for {n}: look at the page again (python3 src/joined.py)")
    out = []
    for head, group in plan:
        if head is not None:
            out.append(ss[head][0])
        for i in group:
            out += ss[i][1:] if i else ss[0]
    for s in ss[n:]:
        out += s
    return out


def apply(longs, kind, en="en", cy="cy"):
    """longs = the kind's own store of pages, or a list of stores (places have two)."""
    for k, (n, plan) in JOIN.items():
        if not k.startswith(kind + ":"):
            continue
        key = k[len(kind) + 1:]
        used = sorted(i for _h, g in plan for i in g)
        heads = [h for h, _g in plan if h is not None]
        if used != list(range(n)) or len(set(heads)) != len(heads) or not all(0 < h < n for h in heads):
            raise SystemExit(f"src/joined.py: the plan for '{k}' must use each of its {n} sections once, and no heading twice")
        long = next((d for d in (longs if isinstance(longs, list) else [longs]) if key in d), None)
        if long is None:
            raise SystemExit(f"src/joined.py: no {kind} page '{key}'")
        x = {en: _lines(k, long[key][en], n, plan), cy: _lines(k, long[key][cy], n, plan)}
        for what, side, where in MOVE.get(k, []):
            at = [[i for i, a in enumerate(x[en]) if a.startswith(b)] for b in (what, where)]
            if len(x[en]) != len(x[cy]) or [len(a) for a in at] != [1, 1]:
                raise SystemExit(f"src/joined.py: cannot move a paragraph on '{k}': {what[:40]} ({at}, {len(x[en])}/{len(x[cy])} lines)")
            (f,), (t,) = at
            for l in x:
                a = x[l].pop(f)
                x[l].insert(t - (t > f) + (side == "after"), a)
        bad = []
        for old, new in FIX.get(k, []):
            hits = [(l, i) for l in x for i, a in enumerate(x[l]) if old in a]
            if len(hits) != 1:
                bad.append(f"{len(hits)} times: {old[:80]}")
                continue
            l, i = hits[0]
            x[l][i] = x[l][i].replace(old, new)
        if bad:
            raise SystemExit(f"src/joined.py: words to mend on '{k}' not there exactly once:\n  " + "\n  ".join(bad))
        x = {l: [a for a in x[l] if a] for l in x}   # a paragraph mended to "" is gone (its words and source stand in its neighbour)
        long[key] = dict(long[key], **x)
    for k, qs in QUOTE.items():
        if k.startswith(kind + ":"):
            key = k[len(kind) + 1:]
            long = next(d for d in (longs if isinstance(longs, list) else [longs]) if key in d)
            long[key] = dict(long[key], **{l: _inline(k, long[key][l], [(q, lead[n]) for q, *lead in qs]) for n, l in enumerate((en, cy))})


def _inline(k, lines, qs):
    out = list(lines)
    for q, lead in qs:
        at = [i for i, a in enumerate(out) if a.startswith("> " + q)]
        to = at[0] - 1 if at else 0
        while out[to].startswith("> "):   # past a quote that stays set apart
            to -= 1
        if len(at) != 1 or out[to][:2] in ("##", "!!", "||", "->"):
            raise SystemExit(f"src/joined.py: quote on '{k}' not there once after a paragraph: {q}")
        a = out.pop(at[0])
        text, tail = a[2:].split(" | ", 1)
        text = text.strip()
        cite = tail[tail.index("[["):] if "[[" in tail else ""
        out[to] += f" {lead + ' ' if lead else ''}“{text}”{cite}"
    return out


if __name__ == "__main__":
    import importlib
    import re
    import sys
    _k, _key = sys.argv[1:3]
    _m = importlib.import_module({"text": "welshtexts"}.get(_k, _k + "_long"))
    if _k == "person":
        import data
        import long as _l
        _m.grow(lambda k: _l.PEOPLE_LONG.get(k) or data.PEOPLE_EXTRA_LONG.get(k))
    _x = (_m.PAGES if _k == "text" else _m.LONG)[_key]
    _e, _c = (sections(_x[f]) for f in (("pEn", "pCy") if _k == "text" else ("en", "cy")))
    print(f"{_k}:{_key}: {len(_e)} sections in English, {len(_c)} in Cymraeg" + ("" if not f"{_k}:{_key}" in JOIN else " (already joined: these are the joined ones)"))
    for _i, _s in enumerate(_e):
        print(f"\n[{_i}]", *(re.sub(r"\[\[cite:[^]]*\]\]", "§", a) for a in _s), sep="\n")
