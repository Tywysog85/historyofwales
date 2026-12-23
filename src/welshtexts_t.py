"""The old Welsh texts (src/welshtexts.py), part twenty: the poems of Meilir and Einion, sons of Gwalchmai, of Einion Wan,
Gwgon Brydydd and Seisyll Bryffwrch, in full.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives the poems printed in the Myvyrian after Dafydd Benfras: Meilir ap
Gwalchmai's seven awdlau to God; Einion ap Gwalchmai's elegy for Nest, his awdl to Llywelyn ab Iorwerth and three to God;
Einion Wan's elegies and praise for Madog ap Gruffudd and Llywelyn, his plea to Dafydd and his song to Gruffudd;
Gwgon Brydydd's englynion to Llywelyn; and Seisyll Bryffwrch's elegies for Iorwerth ab Owain and Owain Gwynedd and his
song to the Lord Rhys. In the 1870 printing the song to the Lord Rhys runs on past a running head at a page turn; it is
printed whole here. Same shape and shared sources as src/welshtexts_s.py. Welsh in src/welshtexts_t_text.py.
"""
from person_long_common import src
from poembox import full
from refs import B
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_t_text import FULL

CITES = {
    "gt-dwb-owain": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Owain Gwynedd",
                        "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Owain Gwynedd, king of Gwynedd 1137–1170.",
                        "Bywyd Owain Gwynedd, brenin Gwynedd 1137–1170.", "https://biography.wales/article/s-OWAI-GWY-1100"),
    "gt-dwb-rhys": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Rhys ap Gruffudd, the Lord Rhys",
                       "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of the Lord Rhys of Deheubarth.",
                       "Bywyd yr Arglwydd Rhys o’r Deheubarth.", "https://biography.wales/article/s-RHYS-APG-1132"),
}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_WHO = {
    "god": _w("This poem is for God. The poets of the princes made songs to God as well as to their lords, often as they grew old: "
              "poems of faith and of penance, asking for a place in heaven." + _C,
              "Mae’r gerdd hon i Dduw. Canai Beirdd y Tywysogion i Dduw yn ogystal ag i’w harglwyddi, yn aml wrth heneiddio: cerddi "
              "ffydd a phenyd, yn gofyn am le yn y nef." + _C),
    "nest": _w("The heading names her Nest, daughter of Hywel. The poem calls her the candle of Cadfan’s church, the church of Tywyn by "
               "the Dyfi, and tells of her grave in its churchyard. Nothing more of her is recorded, but the poem shows a lady loved and "
               "honoured in Gwynedd, and it is one of the few poems of its age made for a woman." + _C,
               "Mae’r pennawd yn ei henwi’n Nest, ferch Hywel. Mae’r gerdd yn ei galw’n gannwyll llan Gadfan, eglwys Tywyn ger Dyfi, ac "
               "yn sôn am ei bedd yn y fynwent. Ni chofnodir dim mwy amdani, ond mae’r gerdd yn dangos arglwyddes a garwyd ac a "
               "anrhydeddwyd yng Ngwynedd, ac mae’n un o’r ychydig gerddi o’i hoes a luniwyd i ferch." + _C),
    "llywelyn": _w("Llywelyn ab Iorwerth, Llywelyn the Great, was born in 1173, a grandson of Owain Gwynedd. He won Gwynedd in the 1190s, "
                   "and by 1216 he was lord of almost all Wales. He married Joan, daughter of King John, and died in 1240 at the abbey "
                   "of Aberconwy, where he was buried." + _L + "[[cite:gr-dwb-llywelyn]]",
                   "Ganwyd Llywelyn ab Iorwerth, Llywelyn Fawr, yn 1173, yn ŵyr i Owain Gwynedd. Enillodd Wynedd yn y 1190au, ac erbyn "
                   "1216 roedd yn arglwydd ar bron y cyfan o Gymru. Priododd Siwan, merch y Brenin John, a bu farw yn 1240 yn abaty "
                   "Aberconwy, lle’i claddwyd." + _L + "[[cite:gr-dwb-llywelyn]]"),
    "madog": _w("Madog ap Gruffudd Maelor ruled northern Powys, the land called Powys Fadog after his grandfather Madog ap Maredudd, from "
                "1191 until his death in 1236. In 1201 he founded the Cistercian abbey of Valle Crucis near Llangollen, in the vale the "
                "Welsh called Glyn Egwestl, and he was buried there." + _L,
                "Rheolodd Madog ap Gruffudd Maelor ogledd Powys, y wlad a elwid yn Bowys Fadog ar ôl ei daid Madog ap Maredudd, o 1191 "
                "hyd ei farw yn 1236. Yn 1201 sefydlodd abaty Sistersaidd Glyn y Groes ger Llangollen, yn y glyn a elwid yn Llyn "
                "Egwestl, ac yno y’i claddwyd." + _L),
    "dafydd": _w("Dafydd ap Llywelyn was the son of Llywelyn ab Iorwerth and Joan, daughter of King John. He followed his father as "
                 "prince of Gwynedd in 1240, led the princes of Wales against Henry III in 1245, and died early in 1246. A dadolwch is "
                 "a poem of reconciliation: a poet who had fallen out of favour sang one to win back his lord’s friendship."
                 + _L + "[[cite:gs-dwb-dafydd]]",
                 "Roedd Dafydd ap Llywelyn yn fab i Lywelyn ab Iorwerth a Siwan, merch y Brenin John. Dilynodd ei dad yn dywysog "
                 "Gwynedd yn 1240, arweiniodd dywysogion Cymru yn erbyn Harri III yn 1245, a bu farw yn gynnar yn 1246. Cerdd gymod yw "
                 "dadolwch: canai bardd a gollasai ffafr un er mwyn ennill cyfeillgarwch ei arglwydd yn ôl." + _L + "[[cite:gs-dwb-dafydd]]"),
    "gllywelyn": _w("Gruffudd ap Llywelyn was the eldest son of Llywelyn ab Iorwerth and the father of Llywelyn ap Gruffudd, the last "
                    "prince. He was a hostage of King John from 1211 to 1215, ruled lands of his own in his father’s lifetime, and from "
                    "1241 was held in the Tower of London, where he died in 1244 trying to escape." + _L,
                    "Gruffudd ap Llywelyn oedd mab hynaf Llywelyn ab Iorwerth a thad Llywelyn ap Gruffudd, y tywysog olaf. Bu’n wystl "
                    "i’r Brenin John o 1211 hyd 1215, rheolodd diroedd ei hun yn oes ei dad, ac o 1241 fe’i cadwyd yn Nhŵr Llundain, "
                    "lle bu farw yn 1244 wrth geisio dianc." + _L),
    "iorwerth": _w("Iorwerth ab Owain Gwynedd, called Iorwerth Drwyndwn, was a son of Owain Gwynedd and the father of Llywelyn ab "
                   "Iorwerth, Llywelyn the Great. The poem calls him the lord of Arfon. He died in the years after his father, while "
                   "his son was still a child." + _L,
                   "Roedd Iorwerth ab Owain Gwynedd, a elwid yn Iorwerth Drwyndwn, yn fab i Owain Gwynedd ac yn dad i Lywelyn ab "
                   "Iorwerth, Llywelyn Fawr. Mae’r gerdd yn ei alw’n ‘Rhwyf Arfon’. Bu farw yn y blynyddoedd wedi ei dad, pan oedd ei "
                   "fab yn blentyn o hyd." + _L),
    "owain": _w("Owain Gwynedd, son of Gruffudd ap Cynan, was king of Gwynedd from 1137 until his death in November 1170. He carried "
                "the bounds of Gwynedd east to the Dee, and in 1165 he led the princes of Wales against Henry II, whose great army was "
                "turned back in the Berwyn. He was buried at Bangor." + _L + "[[cite:gt-dwb-owain]]",
                "Roedd Owain Gwynedd, mab Gruffudd ap Cynan, yn frenin Gwynedd o 1137 hyd ei farw ym mis Tachwedd 1170. Estynnodd "
                "ffiniau Gwynedd tua’r dwyrain hyd Ddyfrdwy, ac yn 1165 arweiniodd dywysogion Cymru yn erbyn Harri II, y troes ei "
                "fyddin fawr yn ôl yn y Berwyn. Fe’i claddwyd ym Mangor." + _L + "[[cite:gt-dwb-owain]]"),
    "rhys": _w("Rhys ap Gruffudd, the Lord Rhys, ruled Deheubarth from 1155 until his death in 1197. He won back Ceredigion and Ystrad "
               "Tywi, held his court at Dinefwr and Cardigan, and in 1176 held a great gathering of poets and musicians at Cardigan "
               "castle. In the 1150s and 1160s he fought the Norman lords of the south again and again." + _L + "[[cite:gt-dwb-rhys]]",
               "Rheolodd Rhys ap Gruffudd, yr Arglwydd Rhys, y Deheubarth o 1155 hyd ei farw yn 1197. Enillodd Geredigion ac Ystrad "
               "Tywi yn ôl, cadwodd ei lys yn Ninefwr ac Aberteifi, ac yn 1176 cynhaliodd gynulliad mawr o feirdd a cherddorion yng "
               "nghastell Aberteifi. Yn y 1150au a’r 1160au ymladdodd yn erbyn arglwyddi Normanaidd y de dro ar ôl tro."
               + _L + "[[cite:gt-dwb-rhys]]"),
}

_POETS = {
    "m": ("Meilir ap Gwalchmai", "Meilir ap Gwalchmai",
          "Meilir was a son of Gwalchmai ap Meilyr and a grandson of Meilyr Brydydd, the first of the poets of the princes whose work "
          "survives: three generations of one family of poets from Môn. The poems kept under his name in the old book are all awdlau "
          "to God, full of the faith of his age, the Trinity, Mary and the Judgement." + _C,
          "Roedd Meilir yn fab i Walchmai ap Meilyr ac yn ŵyr i Feilyr Brydydd, y cyntaf o Feirdd y Tywysogion y mae ei waith wedi "
          "goroesi: tair cenhedlaeth o un teulu o feirdd o Fôn. Awdlau i Dduw yw’r cerddi a gadwyd dan ei enw yn yr hen lyfr, yn "
          "llawn ffydd ei oes, y Drindod, Mair a’r Farn." + _C),
    "e": ("Einion ap Gwalchmai", "Einion ap Gwalchmai",
          "Einion was a son of Gwalchmai ap Meilyr and a brother of Meilir, of the family of poets of Môn. He sang in the early 1200s: "
          "an awdl to Llywelyn ab Iorwerth, an elegy for Nest daughter of Hywel, and long poems to God, one of them about carrying the "
          "cross of Christ." + _C,
          "Roedd Einion yn fab i Walchmai ap Meilyr ac yn frawd i Feilir, o deulu beirdd Môn. Canai yn nechrau’r 1200au: awdl i "
          "Lywelyn ab Iorwerth, marwnad i Nest ferch Hywel, a cherddi hir i Dduw, un ohonynt am gario croes Crist." + _C),
    "w": ("Einion Wan", "Einion Wan",
          "Einion Wan sang in the first half of the 1200s, for Madog ap Gruffudd of Powys Fadog and for the house of Gwynedd: "
          "Llywelyn ab Iorwerth and his sons Dafydd and Gruffudd. His elegies for Madog in 1236 and for Llywelyn in 1240 survive, "
          "with praise poems and a plea for reconciliation to Dafydd." + _C,
          "Canai Einion Wan yn hanner cyntaf y 1200au, i Fadog ap Gruffudd o Bowys Fadog ac i dŷ Gwynedd: Llywelyn ab Iorwerth a’i "
          "feibion Dafydd a Gruffudd. Mae ei farwnadau i Fadog yn 1236 ac i Lywelyn yn 1240 wedi goroesi, gyda cherddi mawl a "
          "dadolwch i Ddafydd." + _C),
    "g": ("Gwgon Brydydd", "Gwgon Brydydd",
          "Gwgon Brydydd, Gwgon the poet, is named in the heading of this set of englynion to Llywelyn ab Iorwerth, printed in the "
          "Myvyrian among the poems of Einion Wan. The verses show a poet of Llywelyn’s court who had seen his lord at war." + _C,
          "Enwir Gwgon Brydydd ym mhennawd y gyfres hon o englynion i Lywelyn ab Iorwerth, a argraffwyd yn y Myvyrian ymhlith "
          "cerddi Einion Wan. Mae’r penillion yn dangos bardd o lys Llywelyn a welsai ei arglwydd yn rhyfela." + _C),
    "s": ("Seisyll Bryffwrch", "Seisyll Bryffwrch",
          "Seisyll Bryffwrch sang in the second half of the 1100s, for Owain Gwynedd and his son Iorwerth and for the Lord Rhys of "
          "Deheubarth. The old books also keep the memory of a contest between him and Cynddelw for the place of chief poet at the "
          "court of Madog ap Maredudd of Powys." + _C,
          "Canai Seisyll Bryffwrch yn ail hanner y 1100au, i Owain Gwynedd a’i fab Iorwerth ac i’r Arglwydd Rhys o’r Deheubarth. "
          "Mae’r hen lyfrau hefyd yn cadw cof am ymryson rhyngddo a Chynddelw am le pencerdd yn llys Madog ap Maredudd o Bowys." + _C),
}

_D = {"mei": ("Made between 1170 and 1220", "Fe’i lluniwyd rhwng 1170 a 1220"), "ein": ("Made between 1200 and 1225", "Fe’i lluniwyd rhwng 1200 a 1225"),
      "36": ("Made in 1236", "Fe’i lluniwyd yn 1236"), "mad": ("Made between 1191 and 1236", "Fe’i lluniwyd rhwng 1191 a 1236"),
      "40": ("Made in 1240", "Fe’i lluniwyd yn 1240"), "ll": ("Made between 1200 and 1240", "Fe’i lluniwyd rhwng 1200 a 1240"),
      "daf": ("Made between 1240 and 1246", "Fe’i lluniwyd rhwng 1240 a 1246"), "gr": ("Made between 1215 and 1241", "Fe’i lluniwyd rhwng 1215 a 1241"),
      "iorw": ("Made in the 1170s", "Fe’i lluniwyd yn y 1170au"), "70": ("Made in 1170", "Fe’i lluniwyd yn 1170"),
      "rhys": ("Made between 1155 and 1175", "Fe’i lluniwyd rhwng 1155 a 1175")}

_LL = "Llywelyn ab Iorwerth"
_GOD = ("God", "Duw")
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "meilir-awdl-i-dduw": ("Meilir ap Gwalchmai’s awdl to God: Mary, mother of her Father", "Awdl Meilir ap Gwalchmai i Dduw", "mei", *_GOD, "god", "m",
        "A long awdl of faith and penance: the poet’s labour and journeys over the salt sea, the Trinity, Christ’s baptism, and Mary, mother of her own Father.",
        "Awdl hir o ffydd a phenyd: llafur a theithiau’r bardd dros yr heli, y Drindod, bedydd Crist, a Mair, mam ei Thad ei hun.",
        "‘Kyvarchaf i Dduu’, I greet God, the poem opens, and asks for the gift of a good life. The poet speaks of labour and pain and a body worn out, of journeys over the salt sea, ‘hylau heli’, and of a Welshman far from his own land, ‘Cymro divro’. Then he praises the Trinity, ‘Undec teir person’, three persons in one, high above the archangels, ‘Un duu ynt uynteu a diheu tri’, one God and surely three.",
        "‘Kyvarchaf i Dduu duyuaul ueini’, mae’r gerdd yn agor, gan ofyn am ddawn bywyd da. Mae’r bardd yn sôn am ‘llafur a chur a chorf torri’, am deithiau ‘hylau heli’, ac am ‘Gymro divro’. Yna mae’n moli’r Drindod, ‘Undec teir person / Uch Archegylyon’, ‘Un duu ynt uynteu a diheu tri’.",
        "Christ was baptised by John in the waters, and Mary is praised in a chain of lines beginning ‘Hi’, she: ‘Hi yn vam uy thad’, she is mother of her father, ‘Hi yn uyry heb uad’, a virgin without stain, daughter of her son and sister of God. The twelve apostles believed; the cross and the blood. Then the warning: ‘Melus yu pechaud’, sin is sweet as you chase it, but heavy on the soul, and the cold bed of earth waits for every man. It ends asking mercy ‘Erbyn braud trindaud’, against the Judgement of the Trinity.",
        "Bedyddiwyd Crist gan Ieuan ‘yn dufyr’, a molir Mair mewn cadwyn o linellau’n dechrau â ‘Hi’: ‘Hi yn vam uy thad’, ‘Hi yn uyry heb uad’, ‘Hi yn uerch uy mab’, ‘Hi yn chuaer y duu’. Credodd y ‘Deudec ebostol’; y groes a’r gwaed. Yna’r rhybudd: ‘Melus yu pechaud pan y herlyn’, ond ‘Mor drum yr eneid’, ac mae ‘Guely agklaear daear’ yn aros pob dyn. Mae’n gorffen gan ofyn trugaredd ‘Erbyn braud trindaud trined’.",
        ["gwalchmai-ap-meilyr", "meilyr-brydydd"], "g:trea-red-book"),
    "meilir-awdl-weddi": ("Meilir ap Gwalchmai’s prayer", "Awdyl weddi Meilir ap Gwalchmai", "mei", *_GOD, "god", "m",
        "A prayer in forty lines, running in groups by their first letter: ‘Am bo gan Duu am bo trugared’, may I have God’s mercy.",
        "Gweddi mewn deugain llinell, yn rhedeg yn grwpiau yn ôl eu llythyren gyntaf: ‘Am bo gan Duu am bo trugared’.",
        "‘Am bo gan Duu am bo trugared’, may I be with God and have his mercy: the heading calls it ‘awdyl weddi’, an awdl of prayer. The lines run in groups by their first letter, B, then C, then D, then K. A run beginning ‘Bre-’ asks for the privilege of the land of paradise, ‘Breint gwlat baradwys’, the kingdom of the King of the seas and the stars.",
        "‘Am bo gan Duu am bo trugared’: mae’r pennawd yn ei galw’n ‘awdyl weddi’. Mae’r llinellau’n rhedeg yn grwpiau yn ôl eu llythyren gyntaf, B, yna C, yna D, yna K. Mae rhes yn dechrau â ‘Bre-’ yn gofyn am ‘Breint gwlat baradwys’, teyrnas ‘Brenhin myr a syr’.",
        "Then the poet declares his faith: ‘Cristyawn uyf’, I am a Christian, and asks that Christ, his King, set him free. God is the creator who guides without deceit; may he give his counsel and his love. It ends: ‘Kerennyd Dovyd beunydd am bo’, may I have the love of the Lord every day.",
        "Yna mae’r bardd yn datgan ei ffydd: ‘Cristyawn uyf gan iaun dawn digyffro’, ac yn gofyn i ‘Crist Geli vy ri am rydhao’. Duw yw’r ‘llyuyaudyr creaudyr’ sy’n arwain heb dwyll; boed iddo roi ei gyngor a’i gariad. Mae’n gorffen: ‘Kerennyd Dovyd beunydd am bo’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "meilir-oedaf-oed": ("Meilir ap Gwalchmai’s creed", "Credo Meilir ap Gwalchmai", "mei", *_GOD, "god", "m",
        "An awdl of belief: ‘Ef’, He, made heaven and Adam’s home, one God and three; and line after line begins ‘Cret’, belief.",
        "Awdl o gred: ‘Ef’ a wnaeth y nef ac adef Adda, un Duw a thri; a llinell ar ôl llinell yn dechrau â ‘Cret’.",
        "‘Oedaf oed ymi’, the poem begins, the poet thinking of his own age and life, and of loving God without deceit as the saints love him. Then line after line begins ‘Ef’, He: He made heaven, the home of Adam; He is one God, true and right; He is three; ‘Ef yu’r Tat … Ef yu’r mab’, He is the Father, He is the Son, and the Holy Spirit, bright in his being.",
        "‘Oedaf oed ymi reithaf yni bywyt’, mae’r gerdd yn dechrau, a’r bardd yn meddwl am ei oes a’i fywyd, ac am garu Duw yn ddidwyll fel y câr y seint ef. Yna mae llinell ar ôl llinell yn dechrau ag ‘Ef’: ‘Ef a oruc nef adef Adaf’; ‘Ef yn un Duw’; ‘Ef yn dri’; ‘Ef yu’r Tat … Ef yu’r mab’, ac ‘Ef yn yspryd glan’.",
        "The second half is a creed in verse: line after line begins ‘Cret’ or ‘Credu’, belief. The poet will not hide his belief in Christ the Lord: ‘Crist Argluyd culuyd ac nys celaf’. Let everyone believe in God, the brave Lord of glory. It ends: ‘Crettuyf di vy ri pan vo reittaf’, may I believe in you, my King, when I need it most.",
        "Credo ar gân yw’r ail hanner: mae llinell ar ôl llinell yn dechrau â ‘Cret’ neu ‘Credu’. Ni chuddia’r bardd ei gred: ‘Crist Argluyd culuyd ac nys celaf’. ‘Credet baub i Duu deur naf gogonet’. Mae’n gorffen: ‘Crettuyf di vy ri pan vo reittaf’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "meilir-moliant-i-dduw": ("Meilir ap Gwalchmai’s praise of God: Gabriel and Raphael", "Awdyl moliant Meilir ap Gwalchmai i Dduw", "mei", *_GOD, "god", "m",
        "Praise of God who bought Adam’s children from their pains, and a longing for paradise with Mary, Michael, Gabriel and Raphael.",
        "Mawl i Dduw a brynodd blant Adda o’u poenau, a hiraeth am baradwys gyda Mair, Mihangel, Gabriel a Raffael.",
        "‘Duw Arglwyd erglyu dy volyant’, Lord God, hear your praise: the poem opens with God the giver, Lord of the host of glory, who bought his kin from the pains their sins had earned. Adam’s children shine in the light with God, and before Mary’s face they find joy; Michael leads them by the hand.",
        "‘Duw Arglwyd erglyu dy volyant’: mae’r gerdd yn agor â Duw’r rhoddwr, ‘terwyn torvoed gogonyant’, ‘a brynuys y gerant / O’r poeneu ar pechaut a wnaethant’. Mae ‘Plant Adaf’ yn llewyrchu yn y goleuni gyda Duw, a ‘Rac bron Meir’ y cânt lawenydd; mae ‘mihangel deg’ yn eu harwain.",
        "The poet longs for the same: ‘Parhaus baraduys yu vy chuant’, lasting paradise is my desire. Through the prayer of thousands and hundreds of thousands of the household of heaven, Gabriel and Raphael will number him among them and make his peace. The kings of the kingdom of heaven will keep him in their company, and it ends: they will honour me with one honour.",
        "Mae’r bardd yn hiraethu am yr un peth: ‘Parhaus baraduys yu vy chuant’. ‘O eiryol miloed a milcant o’r teulu’, bydd ‘Gabriel Raphael’ yn ei rifo yn eu plith ac yn ei gymodi. Bydd teyrnedd y nef yn ei gadw yn eu cwmni, ac mae’n gorffen: ‘Un parch vy perchi a vynnant’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "meilir-reen-riedauc": ("Meilir ap Gwalchmai: the King of kings", "Meilir ap Gwalchmai: ‘Reen riedauc’", "mei", *_GOD, "god", "m",
        "A short awdl to the King of kings, asking not to go with the host of the Devil to the place of grief.",
        "Awdl fer i Frenin y brenhinoedd, yn gofyn am beidio â mynd gyda llu Malaen i le’r galar.",
        "‘Reen riedauc’, Lord of lords, the poem opens, and it greets God in Welsh and Latin, ‘Rex’, King, merciful Lord, holy and wise. Then the prayer: ‘Nat elom yn lloc yn lle kyni’, let us not go to the place of grief, with the host of Malaen, the Devil, ‘maledicti’, the cursed.",
        "‘Reen riedauc ruysc kyverthi’, mae’r gerdd yn agor, ac mae’n cyfarch Duw yn Gymraeg ac yn Lladin, ‘Rex’, ‘trugar Argluyd kuluyd Keli’. Yna’r weddi: ‘Nat elom yn lloc yn lle kyni / Yn lluyr llu Malaen maledicti’.",
        "The poet has a great fear of going there, and asks God, ‘Mechdeyrn caeroedd’, high King of the strongholds, not to blame him. The last line, ‘Ir a vo divro yn y divri’, speaks of the man who is far from his land; the next awdl in the old book begins with the same word, ‘Divri’, as if the poet meant them to be read as a chain.",
        "Mae gan y bardd ‘arsuyt maur’ o fynd yno, ac mae’n gofyn i Dduw, ‘Mechdeyrn caeroedd na cheryd di fi’. Mae’r llinell olaf, ‘Ir a vo divro yn y divri’, yn sôn am y dyn sydd ymhell o’i wlad; mae’r awdl nesaf yn yr hen lyfr yn dechrau â’r un gair, ‘Divri’, fel pe bai’r bardd am iddynt gael eu darllen yn gadwyn.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "meilir-divri-divroed": ("Meilir ap Gwalchmai: the gift of paradise", "Meilir ap Gwalchmai: ‘Divri divroed’", "mei", *_GOD, "god", "m",
        "Death is certain; God gave man the sweet gift of paradise, and through man’s wrongs the earth became barren.",
        "Mae angau’n sicr; rhoddodd Duw i ddyn rodd felys paradwys, a thrwy gamweddau dyn aeth y ddaear yn ddiffrwyth.",
        "‘Divri divroed’, the poem begins, picking up the last word of the awdl before it: death is certain, the first and hardest of troubles. God made all things, good and healing herbs, speech and labour, and he made the end that comes to every man.",
        "‘Divri divroed dyhed diheu’, mae’r gerdd yn dechrau, gan godi gair olaf yr awdl o’i blaen: mae angau’n sicr, ‘Kyntaf ae gestung gystud agheu’. Gwnaeth Duw bob peth, ‘lles a llysseneu’, ‘Llyuyd lleveryd a llavuryeu’, a gwnaeth y diwedd a ddaw i bob dyn.",
        "At the beginning God gave us ‘Rod per paraduys’, the sweet gift of paradise, its light lasting and nothing wanting. ‘Gwae a goduy Duu’, woe to whoever angers God. God gave fruit and fair seasons, but the earth was made barren through the wrongs of man. The last word, ‘goreu’, best, begins the next awdl.",
        "Yn y dechrau rhoddodd Duw i ni ‘Rod per paraduys parha goleu’, heb ddim yn eisiau. ‘Gwae a goduy Duu’. Rhoddodd Duw ‘phryt a ffruytheu’, ond ‘Diffruythuyt daear druy garedeu dyn’. Mae’r gair olaf, ‘goreu’, yn dechrau’r awdl nesaf.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "meilir-goreu-guaredret": ("Meilir ap Gwalchmai: do not blame God", "Meilir ap Gwalchmai: ‘Goreu guaredret’", "mei", *_GOD, "god", "m",
        "Ten lines of counsel: when God takes you from this world, your wealth will not hold you back, so do not blame God for taking his own.",
        "Deg llinell o gyngor: pan gymer Duw di o’r byd hwn, ni fydd dy gyfoeth yn dy ddal yn ôl, felly paid â beio Duw am gymryd ei eiddo.",
        "‘Goreu guaredret’, the best of deliverances, the poem begins: God gave you your worth as a man, and the poet gives you counsel without malice. When God wills to take you from this present world, the home where you live, nothing can hold you.",
        "‘Goreu guaredret goreduyn ffau’, mae’r gerdd yn dechrau: ‘Guerth ym rodeist dyn’, ac mae’r bardd yn rhoi ‘gyssul heb gas’. ‘Pan vynno Duu dy divuryau / O dyllest present’.",
        "Though you have bright wealth, it will not draw you back from leaving, nor buy you more time. The last line is the lesson of the three awdlau together: ‘Na cheryd i Duu duyn yi eiddau’, do not blame God for taking what is his.",
        "‘Ket ath vo di golut goleu’, ‘Nath dynnit eldit er i adau’. Y llinell olaf yw gwers y tair awdl ynghyd: ‘Na cheryd i Duu duyn yi eiddau’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "einion-gwalchmai-marwnad-nest": ("Einion ap Gwalchmai’s elegy for Nest", "Marwnad Nest ferch Hywel gan Einion ap Gwalchmai", "ein", "Nest daughter of Hywel", "Nest ferch Hywel", "nest", "e",
        "A May morning by the sea, and a poet who cannot be comforted: the elegy for Nest, the candle of Cadfan’s church.",
        "Bore o Fai ger y môr, a bardd na ellir ei gysuro: y farwnad i Nest, cannwyll llan Gadfan.",
        "‘Amser mei meith dyt’, May time, long days: the poem opens with summer, the woods green, the birds loud, the sea calm. But the waves come in, and the poet’s tears are as salt as the sea. For a gentle maiden he walked by the flood of the Dyfi; ‘Keintum gert y nest kyn noe tregi’, I sang a song to Nest before she died, and now he sings her elegy, ‘Cannwyll Caduan lann’, the candle of Cadfan’s church.",
        "‘Amser mei meith dyt neud ryt roti’: mae’r gerdd yn agor â’r haf, ‘Neud llauar adar neud gwar gweilgi’. Ond daw’r tonnau i mewn, ac mae dagrau’r bardd mor hallt â’r heli: ‘Hallt oet y dagreu’. Er mwyn ‘bun araf’ cerddodd ‘gortwfyr deiui’; ‘Keintum gert y nest kyn noe tregi’, a nawr mae’n canu ei marwnad, ‘Cannwyll Caduan lann’.",
        "Red earth covers her, and the stone of the churchyard; she was the honour of Gwynedd, ‘Gwynet anrydet’. No one living feels grief as the poet does: ‘Yt wyf pryderus ual pryderi’, I am full of care like Pryderi, playing on the name of the hero of the Mabinogi. He prays to God, to Dewi and to ten times as many saints, to Mary and the martyrs, for her soul. ‘Ny bu dyn mor gu gennhyf a hi’, no one was so dear to me as she, and it ends: may heaven be hers, ‘nef boed eiti’.",
        "‘Gweryd rut ae cut wedi tewi’, a ‘maenwet mynwent’; roedd hi’n ‘Gwynet anrydet’. Nid oes neb byw yn teimlo galar fel y bardd: ‘Yt wyf pryderus ual pryderi’, gan chwarae ar enw arwr y Mabinogi. Mae’n gweddïo ar ‘arglwyt culwyt keli’, ar ‘dewi’ a ‘dec kymeint seint’, ar ‘meir ar merthyri’, dros ei henaid. ‘Ny bu dyn mor gu gennhyf a hi’, ac mae’n gorffen: ‘Ny bo ditawl Nest nef boed eiti’.",
        ["gwalchmai-ap-meilyr"], "g:place-menai"),
    "einion-gwalchmai-llywelyn": ("Einion ap Gwalchmai to Llywelyn: a storm in February", "Awdl Einion ap Gwalchmai i Lywelyn ab Iorwerth", "ein", _LL, _LL, "llywelyn", "e",
        "Eighteen hard-sounding lines for Llywelyn: a shield of ivory, a roar like a February gale, a burning of the English.",
        "Deunaw llinell galed eu sain i Lywelyn: tarian o ifori, rhuo fel tymestl Chwefror, llosgi’r Saeson.",
        "‘Yssym ut aryfrut’, I have a lord red with arms, the poem opens, a stay of kings and a full king, a good lord of strongholds. His shield is ‘esgyrn eliphant’, elephant bone, ivory, and it is usual to see it at the front of the fight. ‘Llywelyn llew’, Llywelyn the lion, sets the English alight.",
        "‘Yssym ut aryfrut kystut kedeyrn’, mae’r gerdd yn agor, ‘kyflawn deyrn’, ‘mad mychdeyrn’. Mae ei ysgwyd o ‘esgyrn eliphant’, ac mae’n arferol ei gweld ym mlaen y gad. Mae ‘Llywelyn llew’ yn llosgi’r ‘loegrwys’.",
        "His attack is ‘Twrwf torredwynt mawr mis chwefrawr’, the roar of a great storm wind in February. He is no man to shrink back; the dead lie red in his path, and he has the strength of Hector, ‘echdor’. It ends: ‘Arbennic bennaeth mab maeth medgyrn’, a chief and leader, a son nursed on horns of mead.",
        "Mae ei ymosodiad fel ‘Twrwf torredwynt mawr mis chwefrawr’. Nid yw’n ‘gwr anchwyrn’; mae’r meirw’n gorwedd yn goch ar ei lwybr, ac mae ganddo nerth ‘echdor’. Mae’n gorffen: ‘Arbennic bennaeth mab maeth metgyrn’.",
        ["llywelyn-fawr", "gwalchmai-ap-meilyr"], "g:person-llywelyn-fawr"),
    "einion-gwalchmai-duw-dewin": ("Einion ap Gwalchmai to God: after the songs of the world", "Awdl Einion ap Gwalchmai i Dduw: ‘Duw dewin’", "ein", *_GOD, "god", "e",
        "A long poem of penance by a poet looking back on a life of serving lords and singing the songs of the world, and asking for rest in paradise.",
        "Cerdd hir o benyd gan fardd sy’n edrych yn ôl ar fywyd o wasanaethu arglwyddi a chanu cerddi’r byd, ac yn gofyn am orffwys ym mharadwys.",
        "‘Duw dewin’, God the all-knowing, the poem opens, pour your grace upon me. The poet knows himself: ‘Dryc uab wyf’, I am a bad son, but let God be merciful; tears of penance run down his cheeks before he goes to the grave. Line after line begins ‘Duw am’, God make me: keep me from the cold Judgement and the flood of hell, cleanse my tongue, bring me to my great Father. Christ suffered for the five ages of the world, harrowed hell and rose to heaven.",
        "‘Duw dewin gwertheuin gwyrtheu / Dywallaw atan rann oth radeu’, mae’r gerdd yn agor. Mae’r bardd yn ei adnabod ei hun: ‘Dryc uab wyf’, ond ‘Kyd bwyf drwc byt drugar ditheu’; mae ‘dagreu dadolwch’ yn rhedeg ‘hyd vyg grutyeu’. Mae llinell ar ôl llinell yn dechrau â ‘Duw am’: ‘Duw am gwnel gochel frawt oeruel’, ‘Duw dwc ui atad y mawrdad meu’. Dioddefodd Crist ‘yr pumoes’, ‘Due anreith vffern’ a dringo i’r nef.",
        "Then a long run of lines begins ‘Gwedy’, after: after the lies, after the wars, after serving lords, ‘Gwedy gwasanaeth y pennaetheu’, after the songs of the world, ‘Gwedy … certeu byd’, may I win from God rest in paradise. He names the sea around Enlli, the island of saints, asks Peter not to close the bright gates, and Michael to come for his soul, and calls on Mary, Martin, Matthew, Mark and Luke and on Paul at his death. It ends: ‘Kyn gorwet y met poed meu’, before I lie in the grave, may it be mine.",
        "Yna mae rhes hir o linellau’n dechrau â ‘Gwedy’: wedi’r celwydd, wedi’r rhyfeloedd, ‘Gwedy gwasanaeth y pennaetheu’, ‘Gwedy cardu rwy gwedy certeu byd’, ‘Gorpwyf y gan duw … Goruod gorffowys baradwys’. Mae’n enwi’r ‘Heli yn enlli’, yn gofyn i ‘pedyr’ beidio â chau’r pyrth gloyw, ac i ‘Mihagel’ ddod am ei enaid, ac mae’n galw ar ‘Meir’, ‘Marthin Mattheu / Marcus a lucas’, ac ar ‘Bawl pan del ym agheu’. Mae’n gorffen: ‘Kyn gorwet y met poed meu’.",
        ["gwalchmai-ap-meilyr"], "g:place-enlli"),
    "einion-gwalchmai-peryf-nef": ("Einion ap Gwalchmai to God: be ready for the Judgement", "Awdl Einion ap Gwalchmai i Dduw: ‘Peryf nef’", "ein", *_GOD, "god", "e",
        "Lord of heaven, cleanse my heart: a poem of the Day of Judgement, when every people comes before Jesus, and of Christ who freed the five ages from hell.",
        "Arglwydd nef, pura fy nghalon: cerdd am Ddydd y Farn, pan ddaw pob pobl gerbron Iesu, ac am Grist a ryddhaodd y pum oes o uffern.",
        "‘Peryf nef pura uyg keudawd’, Lord of heaven, cleanse my heart, the poem opens, and let me speak of you truly and sweetly. Dangerous is the day for a man who loves a life of sin. When the three hosts come before Jesus, everyone will come to him, the people of the world, to be judged; the penitent God will take, and the innocent. ‘Gwae ef … ny uo parawd’, woe to him who is not ready.",
        "‘Peryf nef pura uyg keudawd / Par ym duw parablu o honawd’, mae’r gerdd yn agor. ‘Perygyl yw y dyn y diwyrnawd / Pan uo yg caret buchet bechawd’. ‘Pan del rac yessy tri llu trallawd / Pawb a daw ataw’; ‘Ediueiryawc da duw ae kymerawd’. ‘Gwae ef arglwyt nef ny uo parawd’.",
        "Let us do penance and pray, the poet says, before death steals on us like a thief. When Jesus came down, five ages of the world lay captive in the depths of hell, and he set them free. ‘Na chysgwn canwn’, let us not sleep, let us sing, for no good comes of sleeping. He ends lifting his voice to heaven before the Trinity: when my soul leaves my flesh, may I be with the one great God.",
        "‘Gwetiwn gwylwn bytwn barawd’, medd y bardd, cyn i angau ddod fel lleidr. ‘Pan doeth yessu vry oe vrenhindawd / Yt oet pym hoes byd yn gyd gaethnawd / … yg gwaelawd uffern’. ‘Na chysgwn canwn canon arawd / Can nyd o gysgu y daw gwasgawd’. Mae’n gorffen gan godi ei lef ‘rac y drindawd’: ‘Boed ef y bytwyf gwedy bedrawd / Kyd ar vnduw mawr yn y vndawd’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "einion-gwalchmai-adef-nef": ("Einion ap Gwalchmai: lovely is summer, lovelier is God", "Awdl Einion ap Gwalchmai i Dduw: ‘Aduwyn’", "ein", *_GOD, "god", "e",
        "A man of sixty takes the cross of Christ on his shoulder, and sings of all the lovely things of life, and lovelier still, the praise of God.",
        "Gŵr trigain oed yn cymryd croes Crist ar ei ysgwydd, ac yn canu am holl bethau hyfryd bywyd, ac yn hyfrytach fyth, moli Duw.",
        "‘Adef nef’, the home of heaven, the poem opens: hear my prayer, Lord. For his sins the poet will take a sign, ‘Ym dwyn croes yr crist ar uy ysgwyt’, to carry the cross for Christ on my shoulder. Sin is a burden and a blindness; before his face grows pale and the messengers of death come, he wants to be at peace with his Lord. He knows the wear of a man of sixty, ‘dyn trugeinmlwyt’.",
        "‘Adef nef neirthyad oth rad boed rwyt / Erglyw om gweti’, mae’r gerdd yn agor. Am ei bechodau bydd y bardd yn cymryd arwydd: ‘Ym dwyn croes yr crist ar uy ysgwyt’. Mae pechod yn ‘Beich’ ac yn ddallineb; ‘Kyn glassu vyg gwet’ a ‘Kennadeu agheu yn gyuarwyt’, mae am gymod â’i Arglwydd. Mae’n adnabod treul ‘dyn trugeinmlwyt’.",
        "Then come the lines that make this poem loved: line after line begins ‘Aduwyn’, lovely. Lovely is mead and a generous lord’s feast; lovely a long white summer and a fair grove; lovely a horse with a long mane in April; lovely the play of spear and banner, a shield on a brave man’s shoulder, a band of armed men in battle. And then: ‘Aduwynach kynach … Keinuoli keli’, lovelier, sooner, to me, to praise God.",
        "Yna daw’r llinellau sy’n gwneud y gerdd hon yn annwyl: mae llinell ar ôl llinell yn dechrau ag ‘Aduwyn’. ‘Aduwyn met a gwlet gwledic hylwyt’; ‘Aduwyn haf hirwyn kein llwyn canllwyt’; ‘Aduwyn march penhill ebrill ebrwyt’; ‘Aduwyn ym gware gwaew ac arwyt’, ‘ysgwyd ar deur ysgwyt’. Ac yna: ‘Aduwynach kynach kennyf boed rwyt / Keinuoli keli kalonnogrwyt’.",
        ["gwalchmai-ap-meilyr"], "g:trea-red-book"),
    "einion-wan-marwnad-madog": ("Einion Wan’s elegy for Madog ap Gruffudd", "Marwnad Madog ap Gruffudd Maelor gan Einion Wan", "36", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor", "madog", "w",
        "Englynion of mourning for the lord of Powys Fadog, laid to rest in Glyn Egwestl, the vale of his own abbey of Valle Crucis.",
        "Englynion o alar am arglwydd Powys Fadog, a gladdwyd yn Llyn Egwestl, glyn ei abaty ei hun, Glyn y Groes.",
        "‘Neud rhaid am Fadawg’, the poem opens: the death of Madog is a need and a grief to the peoples, the hawk of battles, a proud king. The poet’s heart is an ebbing wave and a broken shield for him. The englynion are chained, each taking up the last word of the one before: ‘brodyr maeth’, ‘Maeth Madawg’; ‘canmlwydd’, ‘Canmlwydd’. Madog was a warrior who should have lived a hundred years, to keep the peace.",
        "‘Neud rhaid am Fadawg trengi ciwdodoedd / Gwalch cadoedd cadrfalch ri’, mae’r gerdd yn agor. Mae calon y bardd yn ‘trai calon donn’. Mae’r englynion wedi’u cadwyno, pob un yn codi gair olaf yr un o’i flaen: ‘brodyr maeth’, ‘Maeth Madawg’; ‘canmlwydd’, ‘Canmlwydd’. Roedd Madog yn ‘Aerwr oreu pei canmlwydd’, ‘I fad gynnhal heddwch’.",
        "He was the lion of battle and the shield of fifteen lands. Now he lies ‘yn llawr llynn Egwestl’, in the ground of Glyn Egwestl, the vale where his abbey of Valle Crucis stands. The poet has lost the most generous of lords, a wolf at the front of the fight. It ends with his name in full, ‘Traws maws Madawg mab Gruffudd’, and the poet’s own grief.",
        "Roedd ‘Ef oedd aerllew arllwybr cad / Ef oedd arlleng pymthengwlad’. Nawr mae’n gorwedd ‘yn llawr llynn Egwestl’, y glyn lle saif ei abaty, Glyn y Groes. Collodd y bardd ‘Hael or rhwy’, ‘Blaidd blaengar’. Mae’n gorffen â’i enw’n llawn, ‘Traws maws Madawg mab Gruffudd’, a galar y bardd ei hun.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "einion-wan-madog": ("Einion Wan to Madog ap Gruffudd: a lord who never says no", "Einion Wan i Fadog ap Gruffudd", "mad", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor", "madog", "w",
        "A chain of englynion praising Madog of Powys, generous to poets and a net for the English.",
        "Cadwyn o englynion yn moli Madog o Bowys, hael wrth y beirdd ac yn rhwyd i’r Saeson.",
        "‘Sef yw teyrnllyw teyrnllaw Fadawg’, this is the king’s hand, Madog, the poem begins, a lord worthy of his kingdom. Poets ask what they will of him, and ‘Nid rhyw i’m ner rhoddi nag’, it is not my lord’s nature to say no. The poet praises him fully, and says the gift of such a lord comes from God.",
        "‘Sef yw teyrnllyw teyrnllaw Fadawg / Par enwawg pair anaw’, mae’r gerdd yn dechrau. Gall y ‘Cerddorion’ ofyn beth a fynnant, a ‘Nid rhyw i’m ner rhoddi nag’. Mae’r bardd yn ei foli’n llawn, ac yn dweud ‘Dawn i’m rhwyf Duw ai rhoddes’.",
        "God gave the poet a lord with a bloody blade, ‘Rhwyd Brynaich’, a net for the English. In Madog’s fighting his host is fierce against the men of England, and he keeps the battle at the steep places. Long live the lord of Powys: ‘Rhwydd glyw tra fo byw Bowys’. It ends: God be with him, and the world is glad while he is in it.",
        "Rhoddodd Duw i’r bardd ‘llyw y llafn waedlif’, ‘Rhwyd Brynaich’. ‘Ynghynnif Madawg’ mae ei lu ‘daerfar ar Loegrwys’, ac ‘Rhwydd y ceidw cad am ddiffwys’. ‘Rhwydd glyw tra fo byw Bowys’. Mae’n gorffen: ‘Ys bo Duw gydag ef’, ‘Rhwyf byd ys hyfryd os ef’.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "einion-wan-marwnad-llywelyn": ("Einion Wan’s elegy for Llywelyn ab Iorwerth: a great flood", "Marwnad Llywelyn ab Iorwerth gan Einion Wan", "40", _LL, _LL, "llywelyn", "w",
        "A great flood has come over the land: the true king of Wales lies in a narrow grave, and the men of Môn have lost a great man.",
        "Daeth dilyw mawr dros y wlad: mae gwir frenin Cymru mewn bedd cul, a gwŷr Môn wedi colli gŵr mawr.",
        "‘Mawr dilyw detyw’, a great flood has come, the poem opens, over a gentle land: ‘Llywelyn llyw dragon’, Llywelyn, lord of warriors, is gone. People’s grief stirs at his loss: he was ‘gwir vrenhin kymry’, the true king of Wales, the guardian of the people. Now he has nothing of Gwynedd ‘Namyn sarn drumein vein vet’, but a narrow grave of stone.",
        "‘Mawr dilyw detyw am dirion vrtyn’, mae’r gerdd yn agor: mae ‘Llywelyn llyw dragon’ wedi mynd. Roedd yn ‘gwir vrenhin kymry’, ‘Kymry wawr warant yr werin’. Nawr nid oes ganddo o Wynedd ‘Namyn sarn drumein vein vet / Namyn seith drudueith droeduet’.",
        "The Son of God has taken him to his kingdom, the Son of Mary without stain. ‘Treis duw dwyn hael o an byd’, it is God’s force that took the generous man from our world, and after it comes sorrow. The poet names him lord of Arberth, son of Iorwerth, of a line of warriors. ‘Gwae ni wynet’, woe to us of Gwynedd, to see the great lord of Môn in the ground. It ends: ‘Pan golles gwyr mon gwr mawr’, when the men of Môn lost a great man.",
        "‘Mab duw ae due yw gyuoeth / Mab mam meir dinam’. ‘Treis duw dwyn hael o an byd / Ac wedy treis duw tristyd’. Mae’r bardd yn ei enwi’n ‘Llywelyn llyw arberth’, ‘Mab diwan eiryan iorwerth’. ‘Gwae ni wynet’, ‘Gweled llawr ar llyw mawr mon’. Mae’n gorffen: ‘Pan golles gwyr mon gwr mawr’.",
        ["llywelyn-fawr"], "g:place-conwy"),
    "einion-wan-llywelyn": ("Einion Wan to Llywelyn: pillar of battle", "Einion Wan i Lywelyn ab Iorwerth", "ll", _LL, _LL, "llywelyn", "w",
        "Englynion of praise: Llywelyn, a pillar in battle, generous as Mordaf, strong as Emrys against the French and the English.",
        "Englynion o fawl: Llywelyn, colofn yn y gad, hael fel Mordaf, cryf fel Emrys yn erbyn y Ffrancod a’r Saeson.",
        "‘Llywelyn gelyn golofyn plymnwyt’, Llywelyn, enemy of his foes, a pillar in battle, the poem opens; he was brought up to the good of poets, and every strong man is kept back before him. God keep Llywelyn, lord of spears. The poet would not be without him: it is good for a poet to be his.",
        "‘Llywelyn gelyn golofyn plymnwyt / Lew ar les beird e magwyt’, mae’r gerdd yn agor; ‘A rac pob cadarn catwyt’. ‘Cadw dduw lywelyn lyw ongyr’. Ni fyddai’r bardd hebddo: ‘Hard e vard vod yth arddelw’.",
        "He has ‘Mordaf rwysc’, the generosity of Mordaf, like a great wave at the rock; he is a fair hawk of kings’ blood, of the line of Merfyn. He is strong as Emrys against the oppression of the French and the English, and the poet has seen him: ‘Llyw glyw glewdrut yth weleis’. England has seen his bonfires. It ends: ‘Llyw kat leidyat lywelyn’, Llywelyn, lord and slayer in battle.",
        "Mae ganddo ‘Mordaf rwysc mawrdon wrth garrec’; mae’n ‘Gwalch gwreid teyrneid tec’, ‘o lin meruynyawn’. Mae’n ‘Emreis wrd / O orddwy franc a seis’, ac mae’r bardd wedi’i weld: ‘Llyw glyw glewdrut yth weleis’. Gwelodd Lloegr ei ‘goelkerth’. Mae’n gorffen: ‘Llyw kat leidyat lywelyn’.",
        ["llywelyn-fawr"], "g:person-llywelyn-fawr"),
    "einion-wan-dadolwch-dafydd": ("Einion Wan’s plea to Dafydd ap Llywelyn", "Dadolwch Einion Wan i Ddafydd ap Llywelyn", "daf", "Dafydd ap Llywelyn", "Dafydd ap Llywelyn", "dafydd", "w",
        "A poem of reconciliation: the poet gives Dafydd counsel on how to be a good lord, and begs him not to hate him or believe false words.",
        "Cerdd gymod: mae’r bardd yn rhoi cyngor i Ddafydd ar sut i fod yn arglwydd da, ac yn erfyn arno beidio â’i gasáu na chredu geiriau gau.",
        "‘Brenhin kywrenhin kywir’, a wise and true king, the poem opens: generous Dafydd, with his claim to the land, called proud by the proud, and named over the land of the three peoples of Britain. Then the poet gives counsel, ‘Kyghor a rotaf y rwyf mon’, I give counsel to the lord of Môn: be generous, be kind to the singers, be a lion and a dragon of battle, like the dragon of Emrys.",
        "‘Brenhin kywrenhin kywir yny dyt / Hael dauyt hawl i tir’, mae’r gerdd yn agor; ‘Beilch ae geilw balch y gelwir’, ‘Ry gelwir ar tir ar teiror prydein’. Yna mae’r bardd yn rhoi cyngor: ‘Kyghor a rotaf y rwyf mon llawryt’: ‘Bid lary bid lawch kertoryon / Bid lew a bid lyw dragon’, ‘dreic emreis’.",
        "Then the plea: ‘Na chassa vi vawr dauyt’, do not hate me, great Dafydd, for the Son of God does not hate. I ask of your generosity; merciful Dafydd, keep me in your shelter. ‘Ac na chred guhuted gam’, and do not believe a false accusation. It is no wrong to praise him and ask for his friendship, and it ends: ‘Kadyr ryd kadw yth uryd urenhin’, strong lord, keep me in your thought, king.",
        "Yna’r ymbil: ‘Na chassa vi vawr dauyt / Ny chassa mab duw dedwyt’. ‘Archaf yt yth laryet’; ‘Trugarawc dauyt’, ‘Cedawl kadw vi yth gysgawd’. ‘Ac na chred guhuted gam’. ‘Nyd cam canmawl … Y erchi kerennhyt’, ac mae’n gorffen: ‘Kadyr ryd kadw yth uryd urenhin’.",
        ["dafydd-ap-llywelyn", "llywelyn-fawr"], "g:place-conwy"),
    "einion-wan-gruffudd": ("Einion Wan to Gruffudd ap Llywelyn: wealth like the sea", "Awdl Einion Wan i Ruffudd ap Llywelyn", "gr", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn", "gllywelyn", "w",
        "Though as much wealth came to Gruffudd as the sea brings to the shore, he would give it all away: praise for the generous son of Llywelyn.",
        "Pe dôi i Ruffudd gymaint o gyfoeth ag a ddwg y môr i’r lan, fe’i rhoddai’r cyfan: mawl i fab hael Llywelyn.",
        "‘Ket del y ruffud … o dda / A ddyglut mor y lan’, though there came to Gruffudd as much wealth as the sea carries to the shore, the poem opens, he would share it out, every night and every day. The poet asks much of his lord and gets it; he would ask twice the number of the stars. Under the stars there is not, and never was, a better man.",
        "‘Ket del y ruffud vud gynnan o dda / A ddyglut mor y lan’, mae’r gerdd yn agor, ‘Peunyd y ryd ac y ran’. Mae’r bardd yn gofyn llawer gan ei arglwydd ac yn ei gael: ‘Deu kymeint rif seithrif ser’. ‘A dan ser ny byd ac ny bu vn well’.",
        "His spear is hard as the iron of a wall; in his armour he goes at the front of the fight like a wolf. He is ‘gelyn y freinc’, the enemy of the French, the generous son of Llywelyn. Whoever has him for a lord will be well rewarded; the poets have an open table. May he live long, a young man in golden clothes. The poem ends, as the old book shows, by going back to its first line.",
        "Mae ei waywffon ‘Vn angert a serlymaen’; yn ei ‘wisc haeamgaen’ ‘A dreid val bleid yn y blaen’. Mae’n ‘gelyn y freinc’, ‘haeluab llywelyn’. ‘Ar lles beird bwrd digudyawc’; ‘Ar llet byt boet hirhoedlawc’, ‘gwas gwisc eurduddet’. Mae’r gerdd yn gorffen, fel y dengys yr hen lyfr, drwy fynd yn ôl at ei llinell gyntaf.",
        ["gruffudd-ap-llywelyn-fawr", "llywelyn-fawr"], "g:trea-llywelyn-seal"),
    "gwgon-brydydd-llywelyn": ("Gwgon Brydydd’s englynion to Llywelyn: the onslaught", "Englynion Gwgon Brydydd i Lywelyn ab Iorwerth", "ll", _LL, _LL, "llywelyn", "g",
        "Five englynion, each beginning ‘Rhuthr a ddug fy llyw’, my lord made an onslaught: an eagle’s rush heard across Wales, and a day at Llangollen.",
        "Pum englyn, pob un yn dechrau ‘Rhuthr a ddug fy llyw’: rhuthr eryr a glywyd drwy Gymru, a diwrnod yn Llangollen.",
        "‘Rhuthr a ddug fy llyw llew diarswyd’, my lord, a fearless lion, made an onslaught, heard across Wales: like the rush of an eagle with a golden shield, like Cynon of the old songs. Each englyn begins with the same words, ‘Rhuthr a ddug’, and the fame of it went over the sea.",
        "‘Rhuthr a ddug fy llyw llew diarswyd / Traws tros Gymry y clywyd / Fal rhuthr ereyr aur ysgwyd’, fel rhuthr ‘Cynon’. Mae pob englyn yn dechrau â’r un geiriau, ‘Rhuthr a ddug’, ac aeth y sôn amdano ‘tra llyr’.",
        "It was a mighty onslaught that broke the strong, the best since the Flood. ‘Rhuthr a ddug nid ffug’, it was no pretence: one day at Llangollen, a weapon whose stroke will be heard of until Judgement Day. The last englyn names the English, ‘Bryneich’, in terror, and ends with the poet’s lord: ‘Angad leiddiad Lywelyn’, Llywelyn, slayer with his own hand.",
        "Roedd yn ‘Rhuthr cadarn cedeirn ddistryw’, ‘or goreu or dilyw’. ‘Rhuthr a ddug nid ffug er ffossawd fy llyw / Llangollen ddiwarnawd’, ‘Arf glyw a glywir hyd frawd’. Mae’r englyn olaf yn enwi’r ‘Bryneich’ mewn braw, ac yn gorffen ag arglwydd y bardd: ‘Angad leiddiad Lywelyn’.",
        ["llywelyn-fawr"], "g:place-llangollen"),
    "seisyll-marwnad-iorwerth": ("Seisyll Bryffwrch’s elegy for Iorwerth ab Owain", "Marwnad Iorwerth ab Owain gan Seisyll Bryffwrch", "iorw", "Iorwerth ab Owain Gwynedd", "Iorwerth ab Owain Gwynedd", "iorwerth", "s",
        "News of grief from south and east: the great son of Owain is dead, and the poets are empty-handed. Iorwerth was the father of Llywelyn the Great.",
        "Newyddion galar o’r de a’r dwyrain: mae mab mawr Owain wedi marw, a’r beirdd yn waglaw. Iorwerth oedd tad Llywelyn Fawr.",
        "‘Chwedl’, news, the poem begins again and again: news of grief, great news, cruel news, ‘Chweddl agarw marw mawrfab Owain’, the hard news of the death of Owain’s great son. It came new in the south and in the east, a blow to Britain. The poets are empty-handed now that their friend is gone.",
        "‘Chwedl am daw dolur ei gofiain’, mae’r gerdd yn dechrau, a ‘Chweddl’ dro ar ôl tro: ‘Chweddl dirfawr’, ‘Chweddl rhybir’, ‘Chweddl agarw marw mawrfab Owain’. Daeth ‘O newydd yn neheu a dwyrain’, ‘yn armes Prydain’. Mae’r beirdd yn ‘Llaw-wag … gwedi car dilain’.",
        "Many remember what he gave; there would be no carrying such gifts from here to Rome. The lord of the court is dead, and his grave is small: a cold garment of earth and stone. The poem ends with his name and his land: ‘Rhwyf Arfon Iorwerth fab Ewain’, the lord of Arfon, Iorwerth son of Owain.",
        "‘Llawer cof canthudd a ddichwain’; ni ellid dwyn y fath roddion ‘Oddyma hyd Rufain’. ‘Canys marw Ior cor cywrain’, ac mae ei fedd yn fach: ‘Oer gywasg gywisg pridd a main’. Mae’r gerdd yn gorffen â’i enw a’i wlad: ‘Rhwyf Arfon Iorwerth fab Ewain’.",
        ["owain-gwynedd", "llywelyn-fawr"], "g:place-aberffraw"),
    "seisyll-marwnad-owain": ("Seisyll Bryffwrch’s elegy for Owain Gwynedd", "Marwnad Owain Gwynedd gan Seisyll Bryffwrch", "70", "Owain Gwynedd", "Owain Gwynedd", "owain", "s",
        "The lament for Owain Gwynedd, wall of Gwynedd and son of Gruffudd: woe to the poets, Wales is torn, and he was the heart of Christmas.",
        "Y galarnad am Owain Gwynedd, mur Gwynedd a mab Gruffudd: gwae’r beirdd, mae Cymru wedi’i rhwygo, ac ef oedd calon y Nadolig.",
        "‘Duw gennyf’, God be with me, the poem opens, four lines beginning with God, before the poet makes ‘Cerdd farwnad i’m rhwyf’, an elegy for my lord. Owain was ‘Mur gwyndyd’, the wall of the men of Gwynedd, ‘Mab Gruffudd’, generous and great. ‘Gwae eirchiaid … Gwae feirdd’, woe to those who came asking, woe to the poets of the world, at his death. After Owain of Môn, the singers are in bondage, the men of Britain in long care, and ‘Neud Cymru cymriw’, Wales is torn apart.",
        "‘Duw gennyf Duw peryf perffaith’, mae’r gerdd yn agor, pedair llinell yn dechrau â Duw, cyn i’r bardd wneud ‘Cerdd farwnad i’mrhwyf’. Roedd Owain yn ‘Mur gwyndyd’, ‘Mab Gruffudd ced fawrfudd’. ‘Gwae eirchiaid’, ‘Gwae feirdd byd a bedydd oi laith’. ‘Gwedi Owein mon’ mae’r cerddorion ‘mor ynt gaith’, ‘Gwyr Prydain ym mhryder hirfaith’, a ‘Neud Cymru cymriw ei chyfiaith’.",
        "The poet sets him beside ‘Arthur’, shining and quick in battle. He remembers a battle by the shore and the sea, three hundred dead, and a foreign host at Ystrad Meurig. Line after line begins ‘Oedd’, he was: a pillar of war, a long castle, wise of mind, the stay of the weak, a lord of poets, the giver of New Year’s gifts, and at the last, ‘Oedd calon calan Nadolig’, he was the heart of Christmas Day.",
        "Mae’r bardd yn ei osod wrth ochr ‘llachar lluchryfig Arthur’. Mae’n cofio brwydr ‘Rhac traeth caer … yn arfod gweilgi’, ‘Rhif trychan celain’, a ‘Bu estrawn i ystrad Meurig’. Mae llinell ar ôl llinell yn dechrau ag ‘Oedd’: ‘Oedd casnar post trydar’, ‘Oedd castell hiriell’, ‘Oedd meidrawl meddwl’, ‘Oedd rwyf eli feirdd’, ‘Oedd rebydd coel rydd celennig’, ac yn olaf, ‘Oedd calon calan Nadolig’.",
        ["owain-gwynedd"], "g:person-owain-gwynedd"),
    "seisyll-arglwydd-rhys": ("Seisyll Bryffwrch’s song to the Lord Rhys: the five earls", "Cân Seisyll Bryffwrch i’r Arglwydd Rhys", "rhys", "the Lord Rhys", "yr Arglwydd Rhys", "rhys", "s",
        "A song in short, ringing lines for Rhys of Deheubarth: camped before the gates of Pembroke, he stood against five earls, and Llansteffan burned.",
        "Cân mewn llinellau byrion, cyrnol i Rys o’r Deheubarth: yn gwersylla o flaen pyrth Penfro, safodd yn erbyn pum iarll, a llosgodd Llansteffan.",
        "‘Duw rym roddwy’, God give me, the poem opens, the gift of skill in song. Then the lines run short and fast, two words and a rhyme, then a longer line: ‘Rhys wrys wrysiad’, Rhys of the fierce attack, lord of battle. He strikes through the host, through the body, in the press of war; hawks in the rout of battle, a feast of corpses for the ravens, England in flight. Long runs repeat a word, ‘A glyw tra glyw / A llyw tra llyw’, lord against lord, town against town, beard against beard, spear against spear, man against man and tower against tower.",
        "‘Duw rym roddwy / Rheiddun arlwy’, mae’r gerdd yn agor. Yna mae’r llinellau’n rhedeg yn fyr a chyflym, dau air ac odl, yna llinell hwy: ‘Rhys wrys wrysiad / Rhyw lyw lychiad gad gywangor’. ‘Gwanai drwy wrys / Gwanai drwy frys Rys rwyf anaw’; ‘Gweilch yn aergrwydr’, ‘Coelfain i frain’, ‘Lloegr ddyludaw’. Mae rhesi hir yn ailadrodd gair: ‘A glyw tra glyw / A llyw tra llyw’, ‘A thref tra thref’, ‘A barf ar farf’, ‘A llafn tra llafn’, ‘A gwr tra gwr / A thwr tra thwr’.",
        "Then the places of the war: ‘Rhag pyrth Penfro yn pebylliaw’, Rhys camped before the gates of Pembroke; the lord of Cemais and the tower of Walter knew his wrath. ‘Rhac pumieirll’, against five earls he was a horseman in the stronghold: the earl of Cornwall, the earl of Bristol, the earl of Gwent, Earl Patrick, and the earl of Clare. Llansteffan burned. It ends with the land he guards: the fair land of Owain, the land of Britain, and Brycheiniog.",
        "Yna lleoedd y rhyfel: ‘Rhag pyrth Penfro yn pebylliaw’; gwelodd ‘rhwyf Kemeis’ a ‘twr Gwallter’ ei lid. ‘Rhac pumieirll taer / Oedd ef yn caer yn gadfarchawg’: ‘Un iarll Cernyw’, ‘Ail iarll Brysteu’, ‘Trydydd iarll gwent’, ‘iarll padrig’, a’r ‘Pumed iarll Clar’. Llosgodd ‘Llan Ystyphan’. Mae’n gorffen â’r wlad y mae’n ei gwarchod: ‘Gwen wlad Ewain / A bro brydain a Brycheiniawg’.",
        ["yr-arglwydd-rhys"], "g:person-yr-arglwydd-rhys"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-sons-of-gwalchmai", "Every poem of the sons of Gwalchmai, Einion Wan and Seisyll Bryffwrch",
           "Pob cerdd gan feibion Gwalchmai, Einion Wan a Seisyll Bryffwrch")]
_PLINK = {"m": [("person-gwalchmai-ap-meilyr.html", "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr"), ("person-meilyr-brydydd.html", "Meilyr Brydydd", "Meilyr Brydydd")],
          "e": [("person-gwalchmai-ap-meilyr.html", "Gwalchmai ap Meilyr", "Gwalchmai ap Meilyr")]}
_WLINK = {"llywelyn": [("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr")],
          "madog": [("person-madog-ap-gruffudd-maelor.html", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor")],
          "dafydd": [("person-dafydd-ap-llywelyn.html", "Dafydd ap Llywelyn", "Dafydd ap Llywelyn")],
          "gllywelyn": [("person-gruffudd-ap-llywelyn-fawr.html", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn")],
          "owain": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd")],
          "iorwerth": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd")],
          "rhys": [("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys")]}
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _dk, _fen, _fcy, _wk, _pk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl, _pic) in _P.items():
    _t = FULL[_id]
    _wh = _WHO[_wk]
    _den, _dcy = _D[_dk]
    _po = _POETS[_pk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _t, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {len(_t)} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[2], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_po[1]}", f"|| I | {_fcy}", f"|| Hyd | {len(_t)} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[3], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _PLINK.get(_pk, []) + _WLINK.get(_wk, []) + _next(_id))

EXTRA = {}
_GBT1 = (B, "J. E. Caerwyn Williams and others (eds.)", "Gwaith Meilyr Brydydd a’i Ddisgynyddion",
         "Cyfres Beirdd y Tywysogion I, University of Wales Press, Cardiff, 1994",
         "The modern edition of the poems of Meilyr Brydydd, his son Gwalchmai and his grandsons Meilir and Einion.",
         "Yr argraffiad modern o gerddi Meilyr Brydydd, ei fab Gwalchmai a’i wyrion Meilir ac Einion.")
_DWB = {"llywelyn": ["llywelyn-fawr"], "madog": ["madog-ap-gruffudd-maelor"], "dafydd": ["dafydd-ap-llywelyn"],
        "gllywelyn": ["gruffudd-ap-llywelyn-fawr"], "owain": ["owain-gwynedd"], "iorwerth": ["owain-gwynedd"], "rhys": ["yr-arglwydd-rhys"]}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL] + ([_GBT1] if v[6] in ("m", "e") else []))
        for _id, v in _P.items()}
