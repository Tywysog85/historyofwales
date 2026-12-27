"""Christian Bale, born in Haverfordwest, and the films of Pembrokeshire: a long read (story-christian-bale-haverfordwest.html,
/en/long-reads/christian-bale-haverfordwest, /cy/erthyglau/christian-bale-haverfordwest). For 30 January 2027.

He is living: only his birthplace, his work and what he has said of both in interviews are used. A line in which he calls himself English is on
many websites with no interview named, so it is not used; his 2019 words on his accent (Press Association) are. Left out on purpose: his family life, his parents' marriage, his wife and children, quarrels and complaints in the press.
Read for this page (no Wikipedia): Yahoo News UK, 24 January 2019 (his own words); The Talks, 12 September 2013; Slashfilm on his GQ interview, 2022;
North Wales Live (three reports); Encyclopedia.com (Contemporary Theatre, Film and Television); Famous Welsh; WOSU SoundReels; JWFan;
Looper and Study Breaks on Howl; the two National Park authorities; People's Collection Wales on William Haggar; Nation.Cymru; Pembrokeshire County
Council; Cinema Treasures; Herald.Wales; Swansea University on Rhys Ifans; the Local Government Act 1972, schedule 4.
Not used: which hospital or street he was born in (no source found); a claim on fan sites that Suo Gan was chosen because of his birthplace.
"""
from lrkit import SA2, SA3, PD, fig, sources

_O, _W = "p", "w"
_src, _own = sources("lr-cb-")
_YH = "https://uk.news.yahoo.com/christian-bale-confusing-people-british-accent-102100007.html"
_TK = "https://the-talks.com/interview/christian-bale/"
_SL = "https://www.slashfilm.com/1066241/working-with-steven-spielberg-on-empire-of-the-sun-skewed-christian-bales-idea-of-what-filmmaking-was"
_DP = "https://www.dailypost.co.uk/news/north-wales-news/certain-mid-atlantic-lilt-christian-bales-2826140"
_OS = "https://www.dailypost.co.uk/news/local-news/welsh-born-actor-christian-bale-snatches-2703380"
_BC = "https://www.dailypost.co.uk/news/local-news/batman-returns-brecon-beacons-2689919"
_EN = "https://www.encyclopedia.com/education/news-wires-white-papers-and-books/bale-christian-1974"
_FW = "https://www.famouswelsh.com/our-icons/actors/77-christian-bale"
_WO = "https://www.wosu.org/podcast/classical-101-podcasts/2019-08-19/soundreels-childrens-choirs-and-eternal-childhood-in-empire-of-the-sun"
_JW = "https://jwfan.com/?p=3315"
_LO = "https://www.looper.com/1289479/howls-moving-castle-how-closely-does-studio-ghiblis-film-follow-book"
_SB = "https://studybreaks.com/culture/reads/howls-moving-castle-film-and-book-differences"
_WJ = "https://www.encyclopedia.com/children/academic-and-educational-journals/wynne-jones-diana-1934"
_BB = "https://beacons-npa.gov.uk/?p=33368"
_PC = "https://pembrokeshirecoast.wales/about-the-national-park/facts-and-figures/films-in-the-park"
_HG = "https://www.peoplescollection.wales/items/2004996"
_MD = "https://nation.cymru/culture/when-hollywood-came-to-wales-moby-dick-memories-celebrated-70-years-on/"
_SC = "https://nation.cymru/feature/sea-cadets-who-beat-hollywood-stars-in-moby-dick-race-recall-unlikely-victory/"
_PA = "https://newsroom.pembrokeshire.gov.uk/news/new-lease-of-life-for-town-cinema"
_CT = "https://www.cinematreasures.org/theaters/22971"
_CO = "https://cinematreasures.org/theaters/65695"
_HE = "https://www.herald.wales/?p=107652"
_RI = "https://www.swansea.ac.uk/centenary2020/century-of-inspiring-people/rhys-ifans/"
_LG = "https://www.legislation.gov.uk/ukpga/1972/70/schedule/4/1991-02-01"
_GG = "https://goldenglobes.com/person/christian-bale/"

FIGS = {
    "cb-castle": fig("Haverfordwest Castle - geograph.org.uk - 7013874.jpg", "Colin Smith", SA2,
        "Haverfordwest Castle, above the town where Christian Bale was born", "Castell Hwlffordd, uwchben y dref lle y ganed Christian Bale", 1280, 960),
    "cb-fishguard": fig("Fishguard Harbour.JPG", "Tim A Lee", PD,
        "The old harbour at Fishguard, where Moby Dick was filmed in 1954 and Under Milk Wood in 1971", "Yr hen harbwr yn Abergwaun, lle y ffilmiwyd Moby Dick yn 1954 ac Under Milk Wood yn 1971", 1024, 768),
    "cb-pembroke": fig("Pembroke Castle - June 2011.jpg", "JKMMX", SA3,
        "Pembroke Castle, seen in The Lion in Winter and Jabberwocky", "Castell Penfro, a welir yn The Lion in Winter a Jabberwocky", 1280, 798),
}

CITES = dict([
    _src("yahoo", "Yahoo News UK, 24 January 2019", "Yahoo News UK, 24 Ionawr 2019", "Christian Bale: I like confusing people with my British accent", "Yahoo News UK, from an interview with the Press Association", "Yahoo News UK, o gyfweliad â’r Press Association",
         "His own words on his accent, his birthplace and the lack of work in England.", "Ei eiriau ei hun am ei acen, ei fan geni a’r diffyg gwaith yn Lloegr.", _YH),
    _src("talks", "The Talks, 12 September 2013", "The Talks, 12 Medi 2013", "Christian Bale: I like being responsible for myself", "The Talks, interview", "The Talks, cyfweliad",
         "Moving from town to town, his father’s motto, Spielberg, and what acting is for him.", "Symud o dref i dref, arwyddair ei dad, Spielberg, a beth yw actio iddo ef.", _TK),
    _src("slash", "Slashfilm, October 2022", "Slashfilm, Hydref 2022", "Working With Steven Spielberg on Empire of the Sun", "Slashfilm, quoting his video interview with GQ", "Slashfilm, yn dyfynnu ei gyfweliad fideo â GQ",
         "The runway in the marsh and the ten thousand extras.", "Y rhedfa yn y gors a’r deng mil o ecstras.", _SL),
    _src("dpost", "North Wales Live, profile", "North Wales Live, portread", "A certain mid-Atlantic lilt", "North Wales Live (Daily Post)", "North Wales Live (Daily Post)",
         "Born in Haverfordwest to English parents; left at two; ‘Wales still lays claim to him’.", "Ganed yn Hwlffordd i rieni o Saeson; gadawodd yn ddwyflwydd oed; Cymru’n dal i’w hawlio.", _DP),
    _src("oscar", "North Wales Live, the Oscar", "North Wales Live, yr Oscar", "Welsh-born actor Christian Bale snatches Best Supporting Actor Oscar", "North Wales Live (Daily Post)", "North Wales Live (Daily Post)",
         "The Academy Award for The Fighter.", "Gwobr yr Academi am The Fighter.", _OS),
    _src("cave", "North Wales Live, the Batcave", "North Wales Live, y Batcave", "Batman returns to the Brecon Beacons", "North Wales Live (Daily Post)", "North Wales Live (Daily Post)",
         "Two days’ filming at Henrhyd Falls for The Dark Knight Rises.", "Dau ddiwrnod o ffilmio yn Sgwd Henrhyd ar gyfer The Dark Knight Rises.", _BC),
    _src("ency", "Encyclopedia.com", "Encyclopedia.com", "Bale, Christian 1974–", "Contemporary Theatre, Film and Television", "Contemporary Theatre, Film and Television",
         "Date and place of birth, and the list of his films to 2005.", "Dyddiad a man geni, a rhestr ei ffilmiau hyd 2005.", _EN),
    _src("famous", "Famous Welsh", "Famous Welsh", "Christian Bale, actor born in Haverfordwest", "famouswelsh.com", "famouswelsh.com",
         "The family left when he was two; school in Bournemouth; The Machinist and Batman.", "Gadawodd y teulu pan oedd yn ddwyflwydd oed; ysgol yn Bournemouth; The Machinist a Batman.", _FW),
    _src("globes", "Golden Globes", "Golden Globes", "Christian Bale", "Golden Globes", "Golden Globes",
         "Born in Pembrokeshire; chosen by Spielberg at thirteen; his chief films.", "Ganed yn Sir Benfro; dewiswyd gan Spielberg yn dair ar ddeg; ei brif ffilmiau.", _GG),
    _src("wosu", "WOSU, SoundReels", "WOSU, SoundReels", "Children’s Choirs and Eternal Childhood in Empire of the Sun", "WOSU Public Media, Ohio, 19 August 2019", "WOSU Public Media, Ohio, 19 Awst 2019",
         "Where Suo Gân is heard in the film, and what it means there.", "Ble y clywir Suo Gân yn y ffilm, a’i hystyr yno.", _WO),
    _src("jwfan", "JWFan", "JWFan", "Empire of the Sun (1987): album review", "JWFan", "JWFan",
         "James Rainbird and the Ambrosian Junior Choir.", "James Rainbird a’r Ambrosian Junior Choir.", _JW),
    _src("looper", "Looper", "Looper", "Howl’s Moving Castle: how closely does the film follow the book?", "Looper", "Looper",
         "Bale as the voice of Howl; Howell Jenkins of Wales in the book.", "Bale yn llais Howl; Howell Jenkins o Gymru yn y llyfr.", _LO),
    _src("breaks", "Study Breaks", "Study Breaks", "Howl’s Moving Castle: film and book differences", "Study Breaks", "Study Breaks",
         "Howell Jenkins, his rugby and his family in Wales.", "Howell Jenkins, ei rygbi a’i deulu yng Nghymru.", _SB),
    _src("dwj", "Encyclopedia.com, Diana Wynne Jones", "Encyclopedia.com, Diana Wynne Jones", "Wynne Jones, Diana 1934–", "Encyclopedia.com", "Encyclopedia.com",
         "Sent to her father’s parents in Wales at the start of the war.", "Ei hanfon at rieni ei thad yng Nghymru ar ddechrau’r rhyfel.", _WJ),
    _src("npa", "Bannau Brycheiniog National Park", "Parc Cenedlaethol Bannau Brycheiniog", "National Park walk to Batman’s lair gets major facelift", "Bannau Brycheiniog National Park Authority", "Awdurdod Parc Cenedlaethol Bannau Brycheiniog",
         "Henrhyd Falls, 88 feet, the tallest waterfall in south Wales.", "Sgwd Henrhyd, 88 troedfedd, y rhaeadr dalaf yn ne Cymru.", _BB),
    _src("park", "Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro", "Films and TV Series in the Park", "Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro",
         "The list of films and where each was made.", "Rhestr y ffilmiau a ble y gwnaed pob un.", _PC),
    _src("haggar", "People’s Collection Wales", "Casgliad y Werin Cymru", "The Hollywood of Pembrokeshire", "Rita Singer, People’s Collection Wales, 2022", "Rita Singer, Casgliad y Werin Cymru, 2022",
         "William Haggar’s films at Pembroke Dock in 1905, and the family’s cinemas.", "Ffilmiau William Haggar yn Noc Penfro yn 1905, a sinemâu’r teulu.", _HG),
    _src("moby", "Nation.Cymru on Moby Dick", "Nation.Cymru ar Moby Dick", "When Hollywood came to Wales: Moby Dick memories celebrated 70 years on", "Nation.Cymru, 2026", "Nation.Cymru, 2026",
         "The filming of 1954 at Fishguard and Goodwick.", "Ffilmio 1954 yn Abergwaun ac Wdig.", _MD),
    _src("cadets", "Nation.Cymru on the sea cadets", "Nation.Cymru ar y cadetiaid môr", "Sea Cadets who beat Hollywood stars in Moby Dick race", "Nation.Cymru, 2026", "Nation.Cymru, 2026",
         "The race of September 1954, told by Huw Lewis and Gareth Rees.", "Ras Medi 1954, yng ngeiriau Huw Lewis a Gareth Rees.", _SC),
    _src("palace", "Pembrokeshire County Council", "Cyngor Sir Penfro", "New lease of life for town cinema", "Pembrokeshire County Council", "Cyngor Sir Penfro",
         "The Palace Cinema, once the Corn Exchange, opened in 1913.", "Sinema’r Palace, y Gyfnewidfa Ŷd gynt, a agorwyd yn 1913.", _PA),
    _src("ctpal", "Cinema Treasures, the Palace", "Cinema Treasures, y Palace", "Palace Cinema, Haverfordwest", "Cinema Treasures", "Cinema Treasures",
         "The three cinemas of the town.", "Tair sinema’r dref.", _CT),
    _src("ctcou", "Cinema Treasures, the County", "Cinema Treasures, y County", "County Theatre, Haverfordwest", "Cinema Treasures", "Cinema Treasures",
         "Opened by the mayor on 25 February 1935.", "Agorwyd gan y maer ar 25 Chwefror 1935.", _CO),
    _src("herald", "Herald.Wales", "Herald.Wales", "Iconic Palace Cinema, Haverfordwest, set to re-open in time for Easter", "Herald.Wales", "Herald.Wales",
         "The first film of 28 July 1913.", "Ffilm gyntaf 28 Gorffennaf 1913.", _HE),
    _src("ifans", "Swansea University, Rhys Ifans", "Prifysgol Abertawe, Rhys Ifans", "Rhys Ifans", "Swansea University, A Century of Inspiring People", "Prifysgol Abertawe, Canrif o Bobl Ysbrydoledig",
         "Born in Haverfordwest on 22 July 1967; brought up at Ruthin.", "Ganed yn Hwlffordd ar 22 Gorffennaf 1967; magwyd yn Rhuthun.", _RI),
    _src("lga", "Local Government Act 1972", "Deddf Llywodraeth Leol 1972", "Local Government Act 1972, Schedule 4", "legislation.gov.uk", "legislation.gov.uk",
         "Pembrokeshire, Carmarthenshire and Cardiganshire made one county.", "Gwneud Sir Benfro, Sir Gaerfyrddin a Sir Aberteifi yn un sir.", _LG),
])

TITLE = "Christian Bale: Born in Haverfordwest, a County of Films"
TITLE_CY = "Christian Bale: Ganed yn Hwlffordd, yn Sir y Ffilmiau"

_T = [
    ("In the first minutes of a very big film a boy stands up in a choir in Shanghai, in English school uniform, and sings by himself. It is 1941. The words that he sings are not English and they are not Chinese. ‘Suo gân,’ he sings: a lullaby, in Cymraeg.[[wosu]]",
     "Ym munudau cyntaf ffilm fawr iawn mae bachgen yn sefyll mewn côr yn Shanghai, mewn gwisg ysgol Seisnig, ac yn canu ar ei ben ei hun. 1941 yw hi. Nid Saesneg yw’r geiriau y mae’n eu canu, ac nid Tsieinëeg. ‘Suo gân,’ mae’n canu: hwiangerdd, yn Gymraeg.[[wosu]]"),
    ("The film was Empire of the Sun, and Steven Spielberg made it in 1987. The voice on the record belongs to a boy called James Rainbird, with the Ambrosian Junior Choir behind him.[[jwfan]] The face was that of Christian Bale. He was thirteen, and he had been born in Haverfordwest.[[globes,ency]]",
     "Empire of the Sun oedd y ffilm, a Steven Spielberg a’i gwnaeth yn 1987. Llais bachgen o’r enw James Rainbird sydd ar y record, a’r Ambrosian Junior Choir y tu ôl iddo.[[jwfan]] Wyneb Christian Bale oedd yr wyneb. Roedd yn dair ar ddeg oed, ac yn Hwlffordd y ganed ef.[[globes,ency]]"),
    ("|| Who | Christian Bale, film actor", "|| Pwy | Christian Bale, actor ffilm"),
    ("|| Born | 30 January 1974, in Haverfordwest, Pembrokeshire", "|| Ganed | 30 Ionawr 1974, yn Hwlffordd, Sir Benfro"),
    ("|| Left Wales | At two years old", "|| Gadael Cymru | Yn ddwyflwydd oed"),
    ("|| First great part | Jim in Empire of the Sun, 1987", "|| Rhan fawr gyntaf | Jim yn Empire of the Sun, 1987"),
    ("|| Best known as | Batman, in three films from 2005 to 2012", "|| Enwocaf fel | Batman, mewn tair ffilm rhwng 2005 a 2012"),
    ("|| Academy Award | Best Supporting Actor, for The Fighter", "|| Gwobr yr Academi | Yr Actor Cynorthwyol Gorau, am The Fighter"),
    ("## The Thirtieth of January", "## Y Degfed ar Hugain o Ionawr"),
    ("Haverfordwest climbs up a hill from the Western Cleddau. The castle is on its rock over the river, and High Street goes up steeply to St Mary’s at the top.[[cite:f17c-lewis-haverfordwest]] Llywelyn the Great came to its gates twice.[[cite:t3pb-lloyd2-rhos]] In Samuel Lewis’s time, when the ships went out from the quay with oats and butter, it was the only town in Great Britain with a lord lieutenant all to itself.[[cite:f17c-lewis-haverfordwest]]",
     "Dringo rhiw o lan afon Cleddau Wen y mae Hwlffordd. Mae’r castell ar ei graig uwchben yr afon, a’r Stryd Fawr yn codi’n serth at Eglwys y Santes Fair ar y brig.[[cite:f17c-lewis-haverfordwest]] Daeth Llywelyn Fawr at ei phyrth ddwywaith.[[cite:t3pb-lloyd2-rhos]] Yn nyddiau Samuel Lewis, pan âi’r llongau o’r cei â cheirch a menyn, hi oedd yr unig dref ym Mhrydain Fawr ag arglwydd raglaw iddi ei hun.[[cite:f17c-lewis-haverfordwest]]"),
    ("!! cb-castle", "!! cb-castle"),
    ("-> town-haverfordwest.html | Haverfordwest, the county town on the Cleddau", "-> town-haverfordwest.html | Hwlffordd, y dref sirol ar lan Cleddau"),
    ("Christian Bale was born there on 30 January 1974.[[ency]] His father was a pilot and his mother had been a dancer and a circus clown, and both of them were English.[[ency,talks,dpost]] He was the youngest of four children.[[dpost]]",
     "Yno y ganed Christian Bale ar 30 Ionawr 1974.[[ency]] Peilot oedd ei dad, a buasai ei fam yn ddawnswraig ac yn glown mewn syrcas, a Saeson oedd y ddau.[[ency,talks,dpost]] Ef oedd yr ieuengaf o bedwar o blant.[[dpost]]"),
    ("He was only just in time to be a Pembrokeshire man by law. That year the old county councils of Wales were done away with, and Pembrokeshire, Carmarthenshire and Cardiganshire were put together to make one large new county, called Dyfed.[[lga]]",
     "O drwch blewyn yr oedd yn un o Sir Benfro yn ôl y gyfraith. Y flwyddyn honno diddymwyd hen gynghorau sir Cymru, a rhoddwyd Sir Benfro, Sir Gaerfyrddin a Sir Aberteifi at ei gilydd i wneud un sir fawr newydd, o’r enw Dyfed.[[lga]]"),
    ("When he was two the family went away.[[dpost,famous]] He grew up in Portugal and in several places in England, and went to school in Bournemouth.[[ency,famous]]",
     "Pan oedd yn ddwyflwydd oed aeth y teulu i ffwrdd.[[dpost,famous]] Ym Mhortiwgal ac mewn sawl lle yn Lloegr y tyfodd i fyny, ac yn Bournemouth yr aeth i’r ysgol.[[ency,famous]]"),
    ("## ‘Yes, I Was Born in Wales’", "## ‘Do, Fe’m Ganed yng Nghymru’"),
    ("He has never made more of it than it was, and Wales has been just as straight about it. ‘Wales still lays claim to him,’ said the Daily Post, and in the same few lines it told its readers that both his parents were English, that he left when he was just two, and that there was never a hint of an accent.[[dpost]]",
     "Ni wnaeth erioed fwy o’r peth nag ydoedd, a bu Cymru hithau yr un mor onest. Mae Cymru’n dal i’w hawlio, meddai’r Daily Post, ac yn yr un ychydig linellau dywedodd wrth ei ddarllenwyr mai Saeson oedd ei ddau riant, iddo adael pan nad oedd ond dwyflwydd oed, ac na fu ganddo erioed arlliw o acen.[[dpost]]"),
    ("Then in January 2019 he won a Golden Globe for playing Dick Cheney, the American vice-president, in the film Vice. He went up on the stage and thanked everybody in his own voice, and a good many of the people who were watching were astonished. They had taken him for an American.[[yahoo]]",
     "Yna, ym mis Ionawr 2019, enillodd Golden Globe am chwarae Dick Cheney, is-arlywydd America, yn y ffilm Vice. Aeth i fyny i’r llwyfan a diolch i bawb yn ei lais ei hun, a synnwyd llawer iawn o’r rhai a oedd yn gwylio. Americanwr oedd ef yn eu tyb hwy.[[yahoo]]"),
    ("That was his own doing. When he was a young actor, he said, nobody in England would hire him. There was work in the United States, but it was all ‘billowing sleeve and vest period thing with floppy hair’, and he wanted more than that. So he set out to make people believe that he was American, and he kept the accent up in interviews.[[yahoo]]",
     "Ei waith ef ei hun oedd hynny. Pan oedd yn actor ifanc, meddai, ni wnâi neb yn Lloegr ei gyflogi. Roedd gwaith yn yr Unol Daleithiau, ond gwisgoedd llaes a gwallt llipa hen gyfnod oedd y cyfan, ac roedd arno eisiau mwy na hynny. Felly aeth ati i wneud i bobl gredu mai Americanwr ydoedd, a chadwai’r acen mewn cyfweliadau.[[yahoo]]"),
    ("But the people who looked him up after the prize had found the word Haverfordwest, and they jumped to the wrong answer. ‘A lot of them got it very wrong,’ he said, ‘and they go, “listen to his Welsh accent”. Yes, I was born in Wales but I don’t think I’ve got any ring of Welsh in my accent at all.’[[yahoo]]",
     "Ond roedd y bobl a chwiliodd amdano wedi’r wobr wedi gweld y gair Hwlffordd, a neidio at yr ateb anghywir. Methodd llawer ohonynt yn llwyr, meddai, a sôn am ei acen Gymreig. Do, fe’i ganed yng Nghymru, ond ni chredai fod dim tinc Cymreig yn ei acen o gwbl.[[yahoo]]"),
    ("## The Pictures in Haverfordwest", "## Y Pictiwrs yn Hwlffordd"),
    ("The town where he was born had been going to the pictures for sixty years. The Corn Exchange, in Upper Market Street, was built about 1847. On 28 July 1913 it opened as a cinema with a film called Zuma, Queen of the Gypsies.[[herald]] There was a stage as well, thirty-three feet deep, with six dressing rooms.[[ctpal]]",
     "Buasai’r dref lle y ganed ef yn mynd i’r pictiwrs ers trigain mlynedd. Tua 1847 y codwyd y Gyfnewidfa Ŷd, yn Stryd y Farchnad Uchaf. Ar 28 Gorffennaf 1913 agorodd yn sinema gyda ffilm o’r enw Zuma, Queen of the Gypsies.[[herald]] Roedd llwyfan yno hefyd, tair troedfedd ar ddeg ar hugain o ddyfnder, a chwe ystafell wisgo.[[ctpal]]"),
    ("The Cinema de Luxe came in 1920. Then on a Monday in February 1935 the mayor, Alderman J. W. Hammond, opened the County Theatre, a very large place with a dance hall over the entrance. They had pantomimes there at Christmas right up to the 1960s. It closed some time in the 1970s and was pulled down.[[ctpal,ctcou]]",
     "Yn 1920 daeth y Cinema de Luxe. Yna, ar ddydd Llun ym mis Chwefror 1935, agorodd y maer, yr Henadur J. W. Hammond, y County Theatre, lle mawr iawn a neuadd ddawns uwchben y fynedfa. Bu pantomeimiau yno adeg y Nadolig hyd at y 1960au. Caeodd rywbryd yn y 1970au a’i dynnu i lawr.[[ctpal,ctcou]]"),
    ("The Palace is still there. It has been rained out and shut and opened again, and when its lease came to an end a new tenant took it on, the third generation of a family who run old cinemas.[[herald,ctpal]] It is a listed building, and it is the county council that lets it. A town of that size with a picture house more than a century old has something to be proud of.[[palace]]",
     "Mae’r Palace yno o hyd. Daeth y glaw i mewn iddo, caewyd ef ac agorwyd ef drachefn, a phan ddaeth ei brydles i ben cymerodd tenant newydd ef, y drydedd genhedlaeth o deulu sy’n rhedeg hen sinemâu.[[herald,ctpal]] Mae’n adeilad rhestredig, a’r cyngor sir sy’n ei osod. Gall tref o’r maint hwnnw ymfalchïo mewn tŷ pictiwrs sydd dros ganrif oed.[[palace]]"),
    ("## The Hollywood of Pembroke Dock", "## Hollywood Doc Penfro"),
    ("When Bale was born the county had been making films for nearly seventy years. The man who began it was William Haggar, a travelling showman with a large family and a theatre that went about with him. Eight of his children lived to grow up, and all of them acted. In 1898 he got himself a projector, and before long he was making his own films to show on it.[[haggar]]",
     "Pan aned Bale buasai’r sir yn gwneud ffilmiau ers bron i ddeng mlynedd a thrigain. William Haggar a’i cychwynnodd, dyn sioe teithiol â theulu mawr a theatr a âi o le i le gydag ef. Tyfodd wyth o’i blant i oed, ac actiai pob un ohonynt. Yn 1898 cafodd daflunydd, a chyn hir roedd yn gwneud ei ffilmiau ei hun i’w dangos arno.[[haggar]]"),
    ("In the summer of 1905 he brought them all to Pembroke Dock to make The Life of Charles Peace, about a burglar and murderer whom everybody had heard of. His son Walter, who was twenty-two, played Peace. A lady in the town lent her house to be burgled. The station master lent a train. The people of Pembroke Dock turned out to be the crowd, and there was filming at the railway station, in Hawkstone Road and along Birdcage Walk. A dummy was thrown from the moving train, but Walter did the rest himself, and in the hanging scene at the end he very nearly died in earnest.[[haggar]]",
     "Yn haf 1905 daeth â hwy i gyd i Ddoc Penfro i wneud The Life of Charles Peace, am leidr a llofrudd y clywsai pawb amdano. Ei fab Walter, a oedd yn ddwy ar hugain, a chwaraeodd Peace. Rhoddodd gwraig o’r dref fenthyg ei thŷ i ladrata ohono. Rhoddodd y gorsaf-feistr fenthyg trên. Pobl Doc Penfro oedd y dorf, a bu ffilmio yn yr orsaf, yn Hawkstone Road ac ar hyd Birdcage Walk. Dymi a daflwyd o’r trên wrth iddo symud, ond Walter a wnaeth y gweddill ei hun, ac yng ngolygfa’r crogi ar y diwedd bu ond y dim iddo farw o ddifrif.[[haggar]]"),
    ("It is the oldest British story film that survives.[[haggar]] The Haggars stayed in the county and went into the cinema trade. The Haggar’s in Pembroke, which William’s son opened in the early 1930s, did not close until 1984.[[haggar]]",
     "Hi yw’r ffilm stori Brydeinig hynaf sydd wedi goroesi.[[haggar]] Arhosodd teulu Haggar yn y sir a mynd i fusnes y sinema. Ni chaeodd Haggar’s ym Mhenfro, a agorodd mab William ar ddechrau’r 1930au, tan 1984.[[haggar]]"),
    ("-> town-pembroke-dock.html | Pembroke Dock, from the royal dockyard to the flying boats", "-> town-pembroke-dock.html | Doc Penfro, o’r iard longau frenhinol i’r cychod hedfan"),
    ("## A Whale at Fishguard", "## Morfil yn Abergwaun"),
    ("In 1954 Hollywood itself came. John Huston brought Gregory Peck to Fishguard and Goodwick to make Moby Dick, one of the most expensive films of its time. Peck was Captain Ahab.[[moby]]",
     "Yn 1954 daeth Hollywood ei hun. Daeth John Huston â Gregory Peck i Abergwaun ac Wdig i wneud Moby Dick, un o ffilmiau drutaf ei chyfnod. Peck oedd Capten Ahab.[[moby]]"),
    ("The men of the film thought it would be good publicity to row a race against the local boys. So in September that year five sea cadets, who were about seventeen or eighteen, lined up against a crew of stuntmen with Peck for their captain, one of them a former wrestler. The course was a mile and a half. Hundreds came down to watch, and there was money on it. The cadets won.[[cadets,moby]]",
     "Tybiai gwŷr y ffilm y byddai rhwyfo ras yn erbyn bechgyn y fro yn gyhoeddusrwydd da. Felly ym mis Medi’r flwyddyn honno safodd pum cadét môr, tua dwy ar bymtheg neu ddeunaw oed, yn erbyn criw o styntwyr a Peck yn gapten arnynt, ac un ohonynt yn gyn-reslwr. Milltir a hanner oedd y cwrs. Daeth cannoedd i lawr i wylio, ac roedd arian ar y peth. Y cadetiaid a enillodd.[[cadets,moby]]"),
    ("There was an evening afterwards at the yacht club to give out the prize. Huston gave Peck a big parcel, and when Peck opened it there was a lump of whale blubber inside. He threw it across the room at Huston. Gareth Rees, one of the winning crew, told that story seventy years later, and Huw Lewis, who had been stroke, remembered the race ‘like it was yesterday’.[[cadets]]",
     "Bu noson wedyn yn y clwb hwylio i gyflwyno’r wobr. Rhoddodd Huston barsel mawr i Peck, a phan agorodd Peck ef roedd talp o fraster morfil y tu mewn. Taflodd ef ar draws yr ystafell at Huston. Gareth Rees, un o’r criw buddugol, a adroddodd yr hanes hwnnw ddeng mlynedd a thrigain yn ddiweddarach, a chofiai Huw Lewis, strôc y cwch, y ras fel ddoe.[[cadets]]"),
    ("!! cb-fishguard", "!! cb-fishguard"),
    ("Seventeen years after the whale, Richard Burton came to the same harbour with Elizabeth Taylor and Peter O’Toole. They turned Lower Town into Llareggub for Dylan Thomas’s Under Milk Wood, and dozens of Fishguard people were in it.[[cite:g70-bbc-solvamilkwood,g35-fhw-milkwood]]",
     "Ddwy flynedd ar bymtheg wedi’r morfil daeth Richard Burton i’r un harbwr gydag Elizabeth Taylor a Peter O’Toole. Troesant y Cwm yn Llareggub ar gyfer Under Milk Wood Dylan Thomas, ac roedd dwsinau o bobl Abergwaun ynddi.[[cite:g70-bbc-solvamilkwood,g35-fhw-milkwood]]"),
    ("-> event-under-milk-wood.html | Under Milk Wood, the play for voices", "-> event-under-milk-wood.html | Under Milk Wood, y ddrama i leisiau"),
    ("O’Toole knew the county already. He and Anthony Hopkins had been at Pembroke Castle and on the sands at Marloes for The Lion in Winter in 1968. Jabberwocky was made at the same castle in 1977. Since then Robin Hood and Harry Potter have both been to Freshwater West, and Snow White and the Huntsman to Marloes. The Edge of Love, about Dylan Thomas, was at Tenby, Third Star at Barafundle, and Me Before You at Pembroke.[[park]]",
     "Roedd O’Toole yn adnabod y sir eisoes. Buasai ef ac Anthony Hopkins yng Nghastell Penfro ac ar y traeth ym Marloes ar gyfer The Lion in Winter yn 1968. Yn yr un castell y gwnaed Jabberwocky yn 1977. Ers hynny bu Robin Hood a Harry Potter ill dau yn Freshwater West, a Snow White and the Huntsman ym Marloes. Yn Ninbych-y-pysgod y bu The Edge of Love, am Dylan Thomas, a Third Star yn Barafundle, a Me Before You ym Mhenfro.[[park]]"),
    ("!! cb-pembroke", "!! cb-pembroke"),
    ("## Ten Thousand Extras", "## Deng Mil o Ecstras"),
    ("By 1987 the boy from Haverfordwest had been in a cereal advertisement and a couple of things on television.[[ency]] Then Spielberg chose him to carry the whole of Empire of the Sun. He is Jim, who loses his parents in the crowd when the Japanese army marches into Shanghai, and has to grow up in a prison camp.[[wosu,slash]]",
     "Erbyn 1987 buasai’r bachgen o Hwlffordd mewn hysbyseb rawnfwyd ac mewn un neu ddau o bethau ar y teledu.[[ency]] Yna dewisodd Spielberg ef i gario Empire of the Sun i gyd. Ef yw Jim, sy’n colli ei rieni yn y dorf pan ddaw byddin Japan i mewn i Shanghai, ac yn gorfod tyfu i fyny mewn gwersyll carcharorion.[[wosu,slash]]"),
    ("The lullaby comes back. Jim stands at the wire and salutes the young Japanese pilots who are about to fly, and he sings Suo Gân over their own song. It is a mother’s song to her child, and he is a child who has lost his mother.[[wosu]] It has gone round the world with the film.",
     "Daw’r hwiangerdd yn ei hôl. Saif Jim wrth y weiren a saliwtio’r peilotiaid ifanc o Japan sydd ar fin hedfan, ac mae’n canu Suo Gân dros eu cân hwy. Cân mam i’w phlentyn ydyw, a phlentyn wedi colli ei fam yw yntau.[[wosu]] Aeth o amgylch y byd gyda’r ffilm."),
    ("He had no notion of how big it all was. They built a runway in the middle of a marsh, he said long afterwards, and a pagoda, and half a stadium, and in China there were ten thousand extras. He supposed that every film was like that. ‘It wasn’t until later when I was on much smaller films, I went, “Oh yeah, oh, that was a big one.”’ Children and animals are the best actors, he thinks, because they do not care what comes of it. He was only in the moment, doing it, and it never entered his mind that there would be a real film at the end.[[slash]]",
     "Nid oedd ganddo syniad mor fawr oedd y cyfan. Codasant redfa yng nghanol cors, meddai ymhen blynyddoedd, a phagoda, a hanner stadiwm, ac yn Tsieina roedd deng mil o ecstras. Tybiodd fod pob ffilm felly. Ni sylweddolodd nes dod i weithio ar ffilmiau llawer llai mai un fawr oedd honno. Plant ac anifeiliaid yw’r actorion gorau, yn ei farn ef, am nad oes ots ganddynt beth a ddaw o’r peth. Byw yn y foment yr oedd ef, ac ni ddaeth i’w feddwl y byddai ffilm go iawn ar y diwedd.[[slash]]"),
    ("Being known at thirteen was another thing. ‘You should be completely anonymous’ at that age, he told an interviewer in 2013, and he would not advise it for anybody. It almost finished him with acting, and it was years before his heart was in it again.[[talks]]",
     "Peth arall oedd bod yn adnabyddus yn dair ar ddeg. Dylai rhywun fod yn gwbl ddi-enw yn yr oed hwnnw, meddai wrth holwr yn 2013, ac ni chynghorai neb i’w wneud. Bu bron iddo roi’r gorau i actio o’i herwydd, a blynyddoedd a aeth heibio cyn bod ei galon yn y gwaith eto.[[talks]]"),
    ("## Other People’s Shoes", "## Esgidiau Pobl Eraill"),
    ("What keeps him at it is a thing that he learned as a small boy. ‘Growing up I moved around a great deal,’ he said. He met all sorts of people, and in one town after another he tried to fit in very quickly. ‘I’ve just always had a real enjoyment of putting myself into other people’s shoes.’[[talks]]",
     "Yr hyn sy’n ei gadw wrthi yw rhywbeth a ddysgodd yn fachgen bach. Symudai o le i le o hyd wrth dyfu i fyny, meddai. Cwrddai â phobl o bob math, ac mewn un dref ar ôl y llall ceisiai ffitio i mewn yn gyflym iawn. Bu wrth ei fodd erioed, meddai, yn ei roi ei hun yn esgidiau pobl eraill.[[talks]]"),
    ("His father had a motto: ‘being boring is a sin’. It did not matter if you made a mess of a thing, so long as it was something different. Bale says that he is not in the work for the attention. As himself he cannot stand it, but when he is acting he can do anything. He does not feel like a movie star, and he is not much of a movie buff either.[[talks]]",
     "Roedd gan ei dad arwyddair: pechod yw bod yn ddiflas. Nid oedd wahaniaeth os gwnâi rhywun lanast o rywbeth, cyhyd â’i fod yn rhywbeth gwahanol. Nid er mwyn y sylw y mae Bale yn y gwaith, meddai. Fel ef ei hun ni all ei oddef, ond pan fydd yn actio gall wneud unrhyw beth. Nid yw’n teimlo fel seren ffilmiau, ac nid yw’n fawr o ffilmgarwr chwaith.[[talks]]"),
    ("He was Falstaff’s boy in Henry V when he was fifteen, and Laurie in Little Women. Then came American Psycho, in 2000.[[ency]] For The Machinist, in 2004, he lost a dramatic amount of weight. Then he had to be Bruce Wayne, and he put it on again.[[famous]] He has been Batman three times, Moses once, and an American vice-president.[[globes,yahoo]] In 2011 he won the Academy Award for The Fighter, in which he plays Dicky Eklund, a boxing trainer. Eklund was in the audience, and Bale called down to him from the stage: ‘Mate, you’re the best.’[[oscar]]",
     "Gwas Falstaff oedd ef yn Henry V, yn bymtheg oed, a Laurie yn Little Women. Yna daeth American Psycho, yn 2000.[[ency]] Ar gyfer The Machinist, yn 2004, collodd lawer iawn o bwysau. Yna roedd yn rhaid iddo fod yn Bruce Wayne, a magodd y pwysau’n ôl.[[famous]] Bu’n Batman deirgwaith, yn Moses unwaith, ac yn is-arlywydd America.[[globes,yahoo]] Yn 2011 enillodd Wobr yr Academi am The Fighter, lle mae’n chwarae Dicky Eklund, hyfforddwr bocsio. Roedd Eklund yn y gynulleidfa, a galwodd Bale arno o’r llwyfan mai ef oedd y gorau.[[oscar]]"),
    ("## Howell Jenkins", "## Howell Jenkins"),
    ("So he never played a Welshman; or that is what most people would say. There is one, and he is in disguise.",
     "Felly ni chwaraeodd Gymro erioed; neu dyna a ddywedai’r rhan fwyaf o bobl. Mae un, ac mae mewn cuddwisg."),
    ("When the Japanese film Howl’s Moving Castle was put into English, Bale was the voice of Howl, the vain young wizard whose castle walks about the hills on legs.[[ency,looper]] The film does not say where Howl is from. The book does. Diana Wynne Jones wrote it in 1986, and the black door of her castle opens on Wales. The great Howl turns out to be Howell Jenkins, who studied for a doctorate and plays rugby. He takes his friends home to see his family, and nobody there is very much impressed by him.[[looper,breaks]]",
     "Pan roddwyd y ffilm o Japan, Howl’s Moving Castle, yn Saesneg, Bale oedd llais Howl, y dewin ifanc balch y mae ei gastell yn cerdded y bryniau ar goesau.[[ency,looper]] Nid yw’r ffilm yn dweud o ble y daw Howl. Mae’r llyfr yn dweud. Diana Wynne Jones a’i hysgrifennodd yn 1986, ac mae drws du ei chastell yn agor ar Gymru. Neb llai na Howell Jenkins yw’r Howl mawr, a fu’n astudio am ddoethuriaeth ac sy’n chwarae rygbi. Mae’n mynd â’i ffrindiau adref i weld ei deulu, ac nid oes neb yno’n rhyfeddu rhyw lawer ato.[[looper,breaks]]"),
    ("Wynne Jones was born in London, but her father’s people were in Wales, and when the war came she was sent to them. She was five.[[dwj]] When she was past fifty, and wanted a home for her wizard, she gave him one there.",
     "Yn Llundain y ganed Wynne Jones, ond yng Nghymru yr oedd teulu ei thad, a phan ddaeth y rhyfel anfonwyd hi atynt. Pump oed oedd hi.[[dwj]] A hithau dros ei hanner cant, ac arni eisiau cartref i’w dewin, yno y rhoddodd un iddo."),
    ("## Behind the Waterfall", "## Y Tu Ôl i’r Rhaeadr"),
    ("And Batman lives in Wales. When Christopher Nolan wanted a front door for the Batcave in The Dark Knight Rises, he took it at Henrhyd Falls, near Coelbren, on the southern edge of Bannau Brycheiniog. The stream goes over a ledge and drops 88 feet, the highest fall in south Wales, and there is a path that takes you round behind the water. The crew were there for two days.[[cave,npa]]",
     "Ac yng Nghymru y mae Batman yn byw. Pan oedd ar Christopher Nolan eisiau drws ffrynt i’r Batcave yn The Dark Knight Rises, yn Sgwd Henrhyd y cafodd ef, ger Coelbren, ar ymyl ddeheuol Bannau Brycheiniog. Â’r nant dros silff o graig a disgyn 88 troedfedd, y cwymp uchaf yn ne Cymru, ac mae llwybr sy’n mynd â chi o amgylch y tu ôl i’r dŵr. Bu’r criw yno am ddau ddiwrnod.[[cave,npa]]"),
    ("The falls belong to the National Trust. Film lovers walk there now to find the cave, and the National Park has put new steps, gates and a boardwalk on the path along the Nant Llech.[[npa]] The Daily Post was pleased with the whole business. A man from the west of Wales had the title role already, it said, and now the films’ ‘Welsh credentials have been further boosted’.[[cave]]",
     "Yr Ymddiriedolaeth Genedlaethol biau’r sgwd. Bydd rhai sy’n hoff o ffilmiau yn cerdded yno bellach i weld yr ogof, a gosododd y Parc Cenedlaethol risiau, gatiau a llwybr pren newydd ar hyd Nant Llech.[[npa]] Roedd y Daily Post wrth ei fodd â’r holl beth. Dyn o orllewin Cymru oedd yn y brif ran eisoes, meddai, a bellach roedd y ffilmiau’n fwy Cymreig fyth.[[cave]]"),
    ("## The Other One", "## Y Llall"),
    ("Six and a half years before Christian Bale, another actor was born in the same town. Rhys Ifans came into the world there on 22 July 1967. He did not stay there either; but his family went north, to Ruthin, and Cymraeg is his first language.[[ifans]]",
     "Chwe blynedd a hanner cyn Christian Bale ganed actor arall yn yr un dref. Yno y daeth Rhys Ifans i’r byd ar 22 Gorffennaf 1967. Nid arhosodd yntau yno chwaith; ond i’r gogledd yr aeth ei deulu ef, i Ruthun, a’r Gymraeg yw ei iaith gyntaf.[[ifans]]"),
    ("He was in Twin Town and Notting Hill. He was the Lizard, too, in The Amazing Spider-Man, so that one small town by the Cleddau has given the comics both a hero and a villain.[[ifans]] When a new Under Milk Wood was made at Solva, on the coast by St Davids, it was Ifans who spoke Burton’s lines.[[cite:g70-bbc-solvamilkwood]][[park]]",
     "Bu yn Twin Town a Notting Hill. Ef oedd y Fadfall hefyd, yn The Amazing Spider-Man, fel bod un dref fach ar lan Cleddau wedi rhoi arwr a dihiryn i’r comics.[[ifans]] Pan wnaed Under Milk Wood newydd yn Solfach, ar yr arfordir ger Tyddewi, Ifans a lefarodd linellau Burton.[[cite:g70-bbc-solvamilkwood]][[park]]"),
    ("The two of them show what a birthplace is, and what it is not. One took his language and his country with him from the cradle. The other was carried out of Wales before he could remember it, and he does not pretend otherwise. Haverfordwest can be proud of both.",
     "Dengys y ddau beth yw man geni, a beth nad ydyw. Aeth un â’i iaith a’i wlad gydag ef o’r crud. Cludwyd y llall o Gymru cyn y gallai ei chofio, ac nid yw’n honni fel arall. Gall Hwlffordd ymfalchïo yn y ddau."),
    ("## Suo Gân Again", "## Suo Gân Eto"),
    ("Below the castle the Cleddau still goes out with the tide past the old quays, and further up the hill the old Corn Exchange is still a picture house. The county that gave Walter Haggar a train and Gregory Peck a beating goes on lending its beaches to anyone with a camera.",
     "Islaw’r castell mae afon Cleddau’n dal i fynd allan gyda’r llanw heibio i’r hen geiau, ac yn uwch i fyny’r rhiw mae’r hen Gyfnewidfa Ŷd yn dal yn dŷ pictiwrs. Mae’r sir a roddodd drên i Walter Haggar a chweir i Gregory Peck yn dal i roi benthyg ei thraethau i unrhyw un â chamera."),
    ("A boy was born there one January and was gone in two years. He makes no claim on Wales, and Wales need make no great claim on him. But when the time came for him to stand up in front of the whole world for the first time and open his mouth, what they gave him to sing was a Welsh cradle song.",
     "Ganed bachgen yno un mis Ionawr, ac ymhen dwy flynedd roedd wedi mynd. Nid yw’n hawlio dim ar Gymru, ac nid oes raid i Gymru hawlio llawer arno yntau. Ond pan ddaeth yn amser iddo sefyll o flaen y byd i gyd am y tro cyntaf ac agor ei geg, yr hyn a roddwyd iddo i’w ganu oedd hwiangerdd Gymraeg."),
]
P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="christian-bale-haverfordwest", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-haverfordwest.html", "Haverfordwest", "Hwlffordd"), ("town-fishguard.html", "Fishguard", "Abergwaun"),
         ("town-pembroke-dock.html", "Pembroke Dock", "Doc Penfro"), ("event-under-milk-wood.html", "Under Milk Wood", "Under Milk Wood")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Christian Bale was born in Haverfordwest on 30 January 1974, to English parents, and left Wales at two. The story of his birthplace and his films, of the Welsh lullaby in the film that made him known, and of a county where films have been made since 1905.",
  sumCy="Yn Hwlffordd y ganed Christian Bale ar 30 Ionawr 1974. Saeson oedd ei rieni, a gadawodd Gymru yn ddwyflwydd oed. Hanes ei fan geni a’i ffilmiau, yr hwiangerdd Gymraeg yn y ffilm a’i gwnaeth yn adnabyddus, a sir lle y bu gwneud ffilmiau er 1905.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"christian-bale-haverfordwest": dict(cy_slug="christian-bale-haverfordwest", picture="c:Castle Square, Haverfordwest.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Yahoo News UK", "Christian Bale: I like confusing people with my British accent", "24 January 2019",
       "His own words on Wales and his accent.", "Ei eiriau ei hun am Gymru a’i acen.", _YH),
      (_O, "The Talks", "Christian Bale: I like being responsible for myself", "12 September 2013",
       "His childhood moves, his father and Spielberg.", "Symud yn blentyn, ei dad a Spielberg.", _TK),
      (_O, "Rita Singer", "The Hollywood of Pembrokeshire", "People’s Collection Wales, 2022",
       "William Haggar at Pembroke Dock.", "William Haggar yn Noc Penfro.", _HG),
      (_O, "Pembrokeshire Coast National Park Authority", "Films and TV Series in the Park", "pembrokeshirecoast.wales",
       "Where each film was made.", "Ble y gwnaed pob ffilm.", _PC),
      (_O, "Nation.Cymru", "Sea Cadets who beat Hollywood stars in Moby Dick race recall unlikely victory", "2026",
       "The race at Fishguard in 1954.", "Y ras yn Abergwaun yn 1954.", _SC),
      (_O, "Bannau Brycheiniog National Park Authority", "National Park walk to Batman’s lair gets major facelift", "beacons-npa.gov.uk",
       "Henrhyd Falls and the Batcave.", "Sgwd Henrhyd a’r Batcave.", _BB),
      (_W, "Contemporary Theatre, Film and Television", "Bale, Christian 1974–", "Encyclopedia.com",
       "His birth and his films to 2005.", "Ei eni a’i ffilmiau hyd 2005.", _EN),
      (_W, "WOSU Public Media", "SoundReels: Children’s Choirs and Eternal Childhood in Empire of the Sun", "19 August 2019",
       "Suo Gân in the film.", "Suo Gân yn y ffilm.", _WO),
    ])}
