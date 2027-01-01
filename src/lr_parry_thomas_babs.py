"""J. G. Parry Thomas and his car Babs at Pendine, 3 March 1927: a long read (story-parry-thomas-babs-pendine.html,
/en/long-reads/parry-thomas-babs-pendine, /cy/erthyglau/parry-thomas-babs-pentywyn). For 3 March.

Read for this page (no Wikipedia): Motor Sport, November and December 1941, June 1968, May 1969, August 1973, April 1977, May 1978, February 1995,
April 1999 and August 2009; Octane, September 2016; the engineers' obituaries of 1927 on Grace's Guide, and its page on Pendine Sands; the Herald;
Elmbridge Hundred; the Irish Times, 2005; the BFI's note to the film of the digging, 1969; Beaulieu; Nation.Cymru, 2022; the Herald, 2024.
Refused or down, so left alone: Papers Past, Carmarthenshire County Council, Art Fund, ITV, Coflein.
Born on 6 April: 1885 on his gravestone and in Motor Sport, 1884 in one obituary, by his age in the census of 1911 and in the BFI's note.
Brought up at Bwlch-y-cibau, where his father was vicar (Motor Sport went there in 1978); Oswestry was his school. The Herald has the family at Oswestry.
How he died is told in one plain sentence, on purpose. The record of 28 April 1926 is 171.02 in Motor Sport of 1941 and 1995, 171.09 in others.
"""
from lrkit import PD, SA2, SA4, fig, sources

_O, _B = "p", "b"
_src, _own = sources("ptb-")
_MS = "https://www.motorsportmagazine.com/archive/"
_L1 = _MS + "article/november-1941/12/the-life-story-of-parry-thomas/"
_L2 = _MS + "article/december-1941/14/the-life-story-of-parry-thomas-2/"
_68 = _MS + "page/june-1968/35"
_69 = _MS + "article/may-1969/19/matters-of-moment-may-1969/"
_73 = _MS + "article/august-1973/44/veteran-edwardian-vintage-221/"
_77 = _MS + "page/april-1977/43"
_78 = _MS + "article/may-1978/56/parry-thomas-day/"
_OC = "https://octane-magazine.com/articles/babs-returns-to-pendine-sands"
_GG = "https://www.gracesguide.co.uk/John_Godfrey_Parry_Thomas"
_BF = "https://player.bfi.org.uk/free/film/watch-babs-recovery-1927-1969-1969-online"

FIGS = {
    "ptb-babs": fig("(John Godfrey) Parry Thomas (sur Thomas spéciale, Babs) (CNews) - btv1b531555176.jpg", "Agence Rol, Bibliothèque nationale de France", PD,
        "Parry Thomas at the wheel of Babs, in the Fair Isle pullover that the crowds knew him by",
        "Parry Thomas wrth lyw Babs, yn y bwlofer Fair Isle yr adwaenai’r torfeydd ef wrtho", 1222, 888),
    "ptb-pendine": fig("Morfa Bychan, Pendine - geograph.org.uk - 2312530.jpg", "Alan Richards", SA2,
        "Morfa Bychan, the next bay to Pendine, on the shore of Carmarthen Bay",
        "Morfa Bychan, y bae nesaf at Bentywyn, ar lan Bae Caerfyrddin", 500, 375),
    "ptb-wrexham": fig("Wrexham City Centre (cropped).jpg", "Populimedia", SA4,
        "The middle of Wrexham, the city where Parry Thomas was born, a curate’s son",
        "Canol Wrecsam, y ddinas lle ganed Parry Thomas, yn fab i gurad", 1280, 963),
    "ptb-capel": fig("Ty Hyll, The Ugly House, Capel Curig - geograph.org.uk - 6725742.jpg", "Paul Farmer", SA2,
        "Tŷ Hyll, near Capel Curig. Babs was put together again in a workshop in this district of Eryri",
        "Tŷ Hyll, ger Capel Curig. Mewn gweithdy yn yr ardal hon o Eryri y rhoddwyd Babs wrth ei gilydd eto", 1137, 1000),
}


def _ms(key, when, when_cy, t, en, cy, url):
    return _src(key, "Motor Sport, " + when, "Motor Sport, " + when_cy, t, "Motor Sport, " + when, "Motor Sport, " + when_cy, en, cy, url)


CITES = dict([
    _ms("lifea", "November 1941", "Tachwedd 1941", "The Life Story of Parry-Thomas",
        "His years at Leyland, told by F. Sumner, who worked beside him.", "Ei flynyddoedd yn Leyland, gan F. Sumner, a weithiai wrth ei ochr.", _L1),
    _ms("lifeb", "December 1941", "Rhagfyr 1941", "The Life Story of Parry-Thomas, part 2",
        "Brooklands, the name of the car, the records of April 1926 and the last run.", "Brooklands, enw’r car, recordiau Ebrill 1926 a’r rhediad olaf.", _L2),
    _ms("aero", "February 1995", "Chwefror 1995", "AIR: Parry Thomas’s Aero-Engine",
        "His family, his training and his work in the First World War.", "Ei deulu, ei hyfforddiant a’i waith yn y Rhyfel Byd Cyntaf.", "https://motorsportmagazine.com/archive/article/february-1995/65/air-parry-thomass-aero-engine"),
    _ms("idol", "April 1999", "Ebrill 1999", "Parry Thomas, Track Idol",
        "His races and his driving at Brooklands, by Bill Boddy.", "Ei rasys a’i yrru yn Brooklands, gan Bill Boddy.", _MS + "article/april-1999/166/bill-boddy-29/"),
    _ms("day", "May 1978", "Mai 1978", "A ‘Parry Thomas’ Day",
        "The vicarage at Bwlch-y-cibau, the school at Oswestry, and the nephew who gave leave to dig.", "Y ficerdy ym Mwlch-y-cibau, yr ysgol yng Nghroesoswallt, a’r nai a roddodd ganiatâd i gloddio.", _78),
    _ms("boddy", "August 2009", "Awst 2009", "Bill Boddy",
        "The price of the Leyland Eight, the quarrel at Pendine, and the children’s cot.", "Pris y Leyland Eight, y ffrae ym Mhentywyn, a’r gwely i blant.", _MS + "article/august-2009/137/bill-boddy-2/"),
    _ms("argue", "June 1968", "Mehefin 1968", "The ‘Babs’ Controversy",
        "Should the car be dug up? The two sides at Pendine in 1968.", "A ddylid codi’r car? Y ddwy ochr ym Mhentywyn yn 1968.", _68),
    _ms("dug", "May 1969", "Mai 1969", "Matters of Moment, May 1969",
        "The digging, who came to watch, and the state of the car.", "Y cloddio, pwy a ddaeth i wylio, a chyflwr y car.", _69),
    _ms("mona", "August 1973", "Awst 1973", "Veteran – Edwardian – Vintage",
        "The first run of the mended car, on Anglesey, 24 June 1973.", "Rhediad cyntaf y car wedi’i drwsio, ar Ynys Môn, 24 Mehefin 1973.", _73),
    _ms("back", "April 1977", "Ebrill 1977", "‘Babs’ Returns to Pendine",
        "Fifty years to the day: Babs on the sands again, 3 March 1977.", "Hanner canrif i’r diwrnod: Babs ar y tywod eto, 3 Mawrth 1977.", _77),
    _src("oct", "Octane, 2016", "Octane, 2016", "Babs Returns to Pendine Sands", "Mark Dixon, Octane, September 2016", "Mark Dixon, Octane, Medi 2016",
         "Geraint Owen on his father’s work, the engine from New York, and the run of 2016.", "Geraint Owen am waith ei dad, y peiriant o Efrog Newydd, a rhediad 2016.", _OC),
    _src("obit", "Obituaries of 1927", "Ysgrifau coffa 1927", "John Godfrey Parry Thomas", "Engineering, 11 March 1927, and the Institution of Automobile Engineers, on Grace’s Guide", "Engineering, 11 Mawrth 1927, a’r Institution of Automobile Engineers, ar Grace’s Guide",
         "What his fellow engineers wrote of him when he died.", "Yr hyn a ysgrifennodd ei gyd-beirianwyr amdano pan fu farw.", _GG),
    _src("sands", "Grace’s Guide, Pendine Sands", "Grace’s Guide, Traeth Pentywyn", "Pendine Sands", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "The seven miles of beach, the records, and the flight of 1933.", "Y saith milltir o draeth, y recordiau, a’r hediad yn 1933.", "https://www.gracesguide.co.uk/Pendine_Sands"),
    _src("times", "The Irish Times, 2005", "The Irish Times, 2005", "On Pendine’s Sands", "Bob Montgomery, The Irish Times, 21 September 2005", "Bob Montgomery, The Irish Times, 21 Medi 2005",
         "The race for the record between Campbell, Segrave and Parry Thomas.", "Y ras am y record rhwng Campbell, Segrave a Parry Thomas.", "https://www.irishtimes.com/life-and-style/motors/pastimperfect-1.495398"),
    _src("herald", "The Herald", "The Herald", "J. G. Parry-Thomas and Pendine", "The Herald, herald.wales", "The Herald, herald.wales",
         "The pocket money at Oswestry, the price of the car at Olympia, and the words on the gravestone.", "Yr arian poced yng Nghroesoswallt, pris y car yn Olympia, a’r geiriau ar y garreg fedd.", "https://herald.wales/?p=68790"),
    _src("elm", "Elmbridge Hundred", "Elmbridge Hundred", "John Godfrey Parry Thomas", "The Elmbridge Hundred", "The Elmbridge Hundred",
         "His life at Brooklands, his jersey, the hospital beds and the funeral.", "Ei fywyd yn Brooklands, ei siersi, y gwelyau ysbyty a’r angladd.", "https://people.elmbridgehundred.org.uk/biographies/john-parry-thomas/"),
    _src("bfi", "British Film Institute", "British Film Institute", "Babs: Recovery 1927–1969", "BFI Player, film of 1969", "BFI Player, ffilm o 1969",
         "The Army’s colour film of the raising of the car, and the trophy of 1999.", "Ffilm liw’r Fyddin o godi’r car, a’r tlws yn 1999.", _BF),
    _src("beau", "National Motor Museum, Beaulieu", "National Motor Museum, Beaulieu", "Count’s Record-Breaking Babs Joins Chitty Exhibition", "Beaulieu", "Beaulieu",
         "The Count’s four cars, and Chitty Chitty Bang Bang.", "Pedwar car y Cownt, a Chitty Chitty Bang Bang.", "https://www.beaulieu.co.uk/news/counts-record-breaking-babs-joins-chitty-exhibition/"),
    _src("nation", "Nation.Cymru, 2022", "Nation.Cymru, 2022", "Late-Running Museum of Land Speed Set to Open Next Spring", "Nation.Cymru", "Nation.Cymru",
         "The new museum on the sea front at Pendine.", "Yr amgueddfa newydd ar lan y môr ym Mhentywyn.", "https://nation.cymru/news/late-running-museum-of-land-speed-set-to-open-next-spring"),
    _src("caban", "The Herald, 2024", "The Herald, 2024", "Caban and the Museum of Land Speed", "The Herald, herald.wales, 2024", "The Herald, herald.wales, 2024",
         "The museum opened in May 2023.", "Agorwyd yr amgueddfa ym mis Mai 2023.", "https://herald.wales/?p=141415"),
])

TITLE = "Parry Thomas and Babs: The Welsh Record-Breaker of Pendine"
TITLE_CY = "Parry Thomas a Babs: Y Cymro a Dorrodd Record y Byd"

_T = [
    ("In the last week of April 1926 the fastest man on land was a vicar’s son from Wrexham, and the place where he won that name was a beach in Wales. His name was John Godfrey Parry Thomas. He was an engineer by trade, and the car he drove was an old one that he had bought second-hand and rebuilt. He called her Babs. On Pendine Sands, in Carmarthenshire, she carried him at more than 170 miles an hour. Less than a year later, on Thursday 3 March 1927, he lost his life in her on the same sands, trying to win the record back.[[lifeb,times,back]]",
     "Yn wythnos olaf Ebrill 1926 mab i ficer o Wrecsam oedd y dyn cyflymaf ar dir, ac ar draeth yng Nghymru yr enillodd yr enw hwnnw. John Godfrey Parry Thomas oedd ei enw. Peiriannydd ydoedd wrth ei grefft, a hen gar a brynodd yn ail-law ac a ailadeiladodd oedd yr un a yrrai. Babs oedd ei enw arni. Ar Draeth Pentywyn, yn Sir Gaerfyrddin, aeth hi ag ef yn gynt na 170 milltir yr awr. Lai na blwyddyn yn ddiweddarach, ddydd Iau 3 Mawrth 1927, collodd ei fywyd ynddi ar yr un tywod, wrth geisio ennill y record yn ôl.[[lifeb,times,back]]"),
    ("His friends buried the car in the dunes, and there she stayed for forty-two years. Then a Welsh lecturer from Eryri dug her up, took her home to Capel Curig and made her run again.[[oct,dug]] This is the story of the man, the beach and the machine.",
     "Claddodd ei gyfeillion y car yn y twyni, ac yno y bu am ddwy flynedd a deugain. Yna cododd darlithydd o Eryri hi o’r tywod, mynd â hi adref i Gapel Curig a gwneud iddi redeg eto.[[oct,dug]] Dyma hanes y dyn, y traeth a’r peiriant."),
    ("|| Born | 6 April 1885, in Wrexham (some records give 1884)", "|| Ganed | 6 Ebrill 1885, yn Wrecsam (1884 mewn rhai cofnodion)"),
    ("|| Brought up | Bwlch-y-cibau, Montgomeryshire", "|| Magwyd | Bwlch-y-cibau, Sir Drefaldwyn"),
    ("|| Work | Chief Engineer of Leyland Motors", "|| Gwaith | Prif Beiriannydd Leyland Motors"),
    ("|| The world record | 171.02 miles an hour, Pendine, 28 April 1926", "|| Record y byd | 171.02 milltir yr awr, Pentywyn, 28 Ebrill 1926"),
    ("|| Died | 3 March 1927, at Pendine", "|| Bu farw | 3 Mawrth 1927, ym Mhentywyn"),
    ("|| Babs | Raised from the sand in 1969, run again in 1973", "|| Babs | Codwyd o’r tywod yn 1969, rhedodd eto yn 1973"),

    ("## A Vicar’s Son from Wrexham", "## Mab i Ficer o Wrecsam"),
    ("He was born in Wrexham on 6 April. His gravestone says 1885, though some records make him a year older.[[herald,obit]] His father, the Rev. J. W. Thomas, was a curate in the town, and there were two sons and three daughters. In 1888, when the boy was three, the family moved into Montgomeryshire, where his father became vicar of Bwlch-y-cibau. They lived in a plain house up a drive beside the church, and that was his home until he went to college fourteen years later.[[aero,day]] When a writer from Motor Sport knocked at the door in 1978 to ask about it, the lad who answered knew without being told that ‘Parry Thomas, the racing driver’ had grown up there.[[day]]",
     "Ganed ef yn Wrecsam ar 6 Ebrill. 1885 sydd ar ei garreg fedd, er bod rhai cofnodion yn ei wneud flwyddyn yn hŷn.[[herald,obit]] Curad yn y dref oedd ei dad, y Parch. J. W. Thomas, ac roedd yno ddau fab a thair merch. Yn 1888, a’r bachgen yn dair oed, symudodd y teulu i Sir Drefaldwyn, lle daeth ei dad yn ficer Bwlch-y-cibau. Roeddent yn byw mewn tŷ plaen i fyny lôn wrth ymyl yr eglwys, a dyna ei gartref nes iddo fynd i’r coleg bedair blynedd ar ddeg yn ddiweddarach.[[aero,day]] Pan gurodd un o ysgrifenwyr Motor Sport ar y drws yn 1978 i holi am y lle, gwyddai’r llanc a atebodd, heb i neb ddweud wrtho, mai yno y magwyd ‘Parry Thomas, y gyrrwr rasio’.[[day]]"),
    ("!! ptb-wrexham", "!! ptb-wrexham"),
    ("He went over the border to Oswestry School, most likely as a boarder, since it was too far to travel every day.[[day]] One story of him there has lasted. He had sixpence a week in pocket money, and he raffled it, at a penny a ticket, to as many boys as would buy.[[herald]] His parents hoped for the Army or the Church. He chose engines. In 1902 he began to study electrical engineering at the City and Guilds college in London, and after that he learned the work with his hands, in the shops of Siemens Brothers and of Clayton and Shuttleworth.[[aero,obit]]",
     "Aeth dros y ffin i Ysgol Croesoswallt, yn lletywr yno yn ôl pob tebyg, gan ei bod yn rhy bell i deithio bob dydd.[[day]] Mae un hanes amdano yno wedi para. Chwe cheiniog yr wythnos a gâi yn arian poced, a byddai’n eu rafflo, am geiniog y tocyn, i gynifer o fechgyn ag a brynai.[[herald]] Y Fyddin neu’r Eglwys oedd gobaith ei rieni. Peiriannau a ddewisodd ef. Yn 1902 dechreuodd astudio peirianneg drydanol yng ngholeg y City and Guilds yn Llundain, ac wedi hynny dysgodd y gwaith â’i ddwylo, yng ngweithdai Siemens Brothers a Clayton and Shuttleworth.[[aero,obit]]"),
    ("-> town-wrexham.html | Wrexham, from market town to city", "-> town-wrexham.html | Wrecsam, o dref farchnad i ddinas"),

    ("## The Engineer Who Could Not Drive", "## Y Peiriannydd Na Allai Yrru"),
    ("In 1907 he set up for himself. He had thought of a way to drive a motor vehicle partly by electricity, without the crash and jerk of the gears of that time, and the Thomas transmission was tried in cars, in a London bus, in trams and in railcars.[[aero,herald,lifeb]] It brought him to Leyland Motors in Lancashire, who built some of the railcars for him. When the First World War came he sat on the Munitions Inventions Board, and Leyland asked him to take charge of a new engine for aeroplanes. He put their design aside and drew a better one of his own, shaped like a cross. The men who worked with him remembered how he would test every part day and night, and travel to his meetings in London after dark so that he could sleep on the train.[[lifea,aero]]",
     "Yn 1907 dechreuodd ei fusnes ei hun. Roedd wedi meddwl am ffordd i yrru cerbyd modur yn rhannol â thrydan, heb glec a phlwc gerau’r cyfnod, a rhoddwyd cynnig ar drosglwyddiad Thomas mewn ceir, mewn bws yn Llundain, mewn tramiau ac mewn cerbydau rheilffordd.[[aero,herald,lifeb]] Dyna a aeth ag ef at Leyland Motors yn Swydd Gaerhirfryn, a adeiladodd rai o’r cerbydau rheilffordd iddo. Pan ddaeth y Rhyfel Byd Cyntaf bu’n aelod o’r Munitions Inventions Board, y bwrdd dyfeisiadau arfau, a gofynnodd Leyland iddo ofalu am beiriant newydd i awyrennau. Rhoddodd eu cynllun hwy o’r neilltu a thynnu un gwell o’i waith ei hun, ar ffurf croes. Cofiai’r dynion a weithiai gydag ef fel y byddai’n profi pob darn ddydd a nos, ac yn teithio i’w gyfarfodydd yn Llundain wedi iddi nosi er mwyn cysgu ar y trên.[[lifea,aero]]"),
    ("He became Chief Engineer of Leyland in 1917.[[aero]] And yet one of those men believed that when Thomas first came to the works he could not drive a car. He was taken out to practise on six-ton lorries.[[lifea]] Once the war was over he designed the Leyland Eight, a car meant to be better than a Rolls-Royce, and at the London motor show of 1920 people called it the Lion of Olympia. A touring model cost £2,700, and very few were sold.[[aero,boddy,herald]] But it was fast, and he took to high speed, said one of his men, ‘as a duck takes to water’. For a wager he left Euston at the same moment as the north-bound express and was in Preston, 212 miles away, before the train.[[lifea]]",
     "Daeth yn Brif Beiriannydd Leyland yn 1917.[[aero]] Ac eto credai un o’r dynion hynny na allai Thomas yrru car pan ddaeth i’r gwaith gyntaf. Aed ag ef allan i ymarfer ar lorïau chwe thunnell.[[lifea]] Wedi’r rhyfel cynlluniodd y Leyland Eight, car a oedd i fod yn well na Rolls-Royce, ac yn sioe foduron Llundain yn 1920 galwai pobl ef yn Llew Olympia. Costiai’r model teithio £2,700, ac ychydig iawn a werthwyd.[[aero,boddy,herald]] Ond roedd yn gyflym, a chymerodd Thomas at gyflymder, meddai un o’i ddynion, fel hwyaden at ddŵr. I ennill bet gadawodd Euston yr un eiliad â’r trên cyflym tua’r gogledd, a chyrhaeddodd Preston, 212 o filltiroedd i ffwrdd, o flaen y trên.[[lifea]]"),

    ("## The Idol of Brooklands", "## Arwr Brooklands"),
    ("He left Leyland on good terms, with some of his own cars and a store of spare parts, and went to live at Brooklands in Surrey, the great banked race track. His home was actually inside it, in a building called The Hermitage, with his workshop close by.[[elm,herald,boddy]] From 1922 to 1926 nobody won more races there. One count gives him thirty-eight wins in less than five seasons. In 1925 he took the big white Leyland-Thomas round the track at 129.36 miles an hour, a lap record that stood for years.[[idol,lifea,lifeb]] He could work out the most difficult designs in his head, and then explain them clearly to the draughtsmen and the makers.[[elm]]",
     "Gadawodd Leyland ar delerau da, gyda rhai o’i geir ei hun a stôr o ddarnau sbâr, ac aeth i fyw i Brooklands yn Surrey, y trac rasio mawr â’r ochrau serth. Y tu mewn i’r trac ei hun yr oedd ei gartref, mewn adeilad o’r enw The Hermitage, a’i weithdy gerllaw.[[elm,herald,boddy]] Rhwng 1922 a 1926 nid enillodd neb fwy o rasys yno. Yn ôl un cyfrif enillodd dri deg wyth o rasys mewn llai na phum tymor. Yn 1925 aeth â’r Leyland-Thomas mawr gwyn o amgylch y trac ar 129.36 milltir yr awr, record a safodd am flynyddoedd.[[idol,lifea,lifeb]] Gallai weithio’r cynlluniau anoddaf allan yn ei ben, ac yna eu hesbonio’n glir i’r dylunwyr a’r gwneuthurwyr.[[elm]]"),
    ("The crowd knew him by his jersey. He wore a Fair Isle pullover and a leather helmet, in baggy trousers that made him look like a farmer. He was a big, quiet man who did not find company easy, but those who knew him spoke of his charm and his humour.[[idol,elm]] Children took to him at once. They came to his workshop, and he paid, without telling people, for beds in the children’s hospitals at Great Ormond Street and the Belgrave. That was found out only after his death.[[lifeb,elm]] The magazines called him the Welsh wizard, and the big Welshman.[[idol]]",
     "Wrth ei siersi yr adwaenai’r dorf ef. Gwisgai bwlofer Fair Isle a helmed ledr, a throwsus llac a wnâi iddo edrych fel ffermwr. Dyn mawr, tawel ydoedd, heb fod yn gartrefol iawn mewn cwmni, ond soniai’r rhai a’i hadwaenai am ei swyn a’i hiwmor.[[idol,elm]] Cymerai plant ato ar unwaith. Deuent i’w weithdy, a thalai yntau, heb ddweud wrth bobl, am welyau yn ysbytai plant Great Ormond Street a Belgrave. Dim ond wedi ei farw y daeth hynny i’r amlwg.[[lifeb,elm]] Dewin Cymru, a’r Cymro mawr, oedd enwau’r cylchgronau arno.[[idol]]"),
    ("!! ptb-babs", "!! ptb-babs"),

    ("## Seven Miles of Sand", "## Saith Milltir o Dywod"),
    ("By the 1920s cars had outgrown the roads and the tracks. To travel at 150 miles an hour a driver needed miles of something hard, flat and straight, and Wales had it. Pendine Sands run for seven miles along Carmarthen Bay, from Gilman Point to the sands of Laugharne.[[sands]] When the tide has gone out the beach is firm enough to drive on. Motorcycles and cars were already racing there. On 25 September 1924 Malcolm Campbell brought his Sunbeam and raised the world’s land speed record to 146.16 miles an hour. The next summer he raised it past 150.[[times,sands]]",
     "Erbyn y 1920au roedd ceir wedi mynd yn rhy gyflym i’r ffyrdd a’r traciau. I deithio ar 150 milltir yr awr roedd ar yrrwr angen milltiroedd o rywbeth caled, gwastad a syth, ac roedd hynny gan Gymru. Rhed Traeth Pentywyn am saith milltir ar hyd Bae Caerfyrddin, o Drwyn Gilman hyd at draeth Talacharn.[[sands]] Wedi i’r llanw fynd allan mae’r tywod yn ddigon cadarn i yrru arno. Roedd beiciau modur a cheir eisoes yn rasio yno. Ar 25 Medi 1924 daeth Malcolm Campbell â’i Sunbeam a chodi record cyflymder tir y byd i 146.16 milltir yr awr. Yr haf wedyn aeth â hi heibio i 150.[[times,sands]]"),
    ("!! ptb-pendine", "!! ptb-pendine"),
    ("The record-breakers stayed at the Beach Hotel and kept their cars in a shed in its yard.[[argue,back]] Everything hung on the weather and the state of the sand, and a driver might wait for days before he could run at all. From September 1924 to February 1927 Campbell and Parry Thomas carried the record of the world back and forth between them on that one beach, with a single interruption, when Henry Segrave took it on the sands of Southport in the spring of 1926.[[times,lifeb]]",
     "Yng Ngwesty’r Beach yr arhosai’r gyrwyr, a chedwid eu ceir mewn sied yn yr iard.[[argue,back]] Dibynnai popeth ar y tywydd ac ar gyflwr y tywod, a gallai gyrrwr aros am ddyddiau cyn cael rhedeg o gwbl. Rhwng Medi 1924 a Chwefror 1927 cipiodd Campbell a Parry Thomas record y byd y naill oddi ar y llall ar yr un traeth hwnnw, gydag un toriad yn unig, pan aeth Henry Segrave â hi ar draeth Southport yng ngwanwyn 1926.[[times,lifeb]]"),
    ("-> town-laugharne.html | Laugharne, at the other end of the sands", "-> town-laugharne.html | Talacharn, ym mhen arall y tywod"),

    ("## A Name in Chalk", "## Enw mewn Sialc"),
    ("Babs had begun life in 1923 as the Higham Special. Count Louis Zborowski, a rich young racing man, had built her round an American aeroplane engine of 27 litres. She was the last of his four monsters, and the first three were called Chitty Bang Bang, the cars that gave Ian Fleming the name for his story.[[beau]] The Count was killed in a race in Italy in 1924, and Thomas bought the car from his estate for £125.[[beau,back]] Others were spending thousands on their machines. He thought that no special car was needed. When it was finished Babs was said to have cost him about £900.[[lifeb]]",
     "Fel yr Higham Special y dechreuodd Babs ei hoes, yn 1923. Roedd y Cownt Louis Zborowski, rasiwr ifanc cyfoethog, wedi ei hadeiladu o amgylch peiriant awyren Americanaidd o 27 litr. Hi oedd yr olaf o’i bedwar anghenfil, a Chitty Bang Bang oedd enw’r tri chyntaf, y ceir a roddodd i Ian Fleming enw ei stori.[[beau]] Lladdwyd y Cownt mewn ras yn yr Eidal yn 1924, a phrynodd Thomas y car o’i ystad am £125.[[beau,back]] Roedd eraill yn gwario miloedd ar eu peiriannau. Barnai ef nad oedd angen car arbennig. Pan orffennwyd hi dywedid i Babs gostio tua £900 iddo.[[lifeb]]"),
    ("He gave her a new body, a sloping radiator, a long pointed tail and better pistons. One day, while the huge engine was standing out of the car, a mechanic chalked a name on it for a joke, and the name stuck.[[lifeb,oct,beau]] She was 20 feet long, and she drove her back wheels by chains, like a bicycle, as cars had done twenty years before.[[dug,idol]] In October 1925 he brought her to Pendine for the first time, but the beach was waterlogged, and he had to take her home again without a run.[[times]]",
     "Rhoddodd iddi gorff newydd, rheiddiadur ar oledd, cynffon hir bigfain a phistonau gwell. Un diwrnod, a’r peiriant enfawr yn sefyll y tu allan i’r car, sialciodd mecanydd enw arno o ran hwyl, a glynodd yr enw.[[lifeb,oct,beau]] Roedd yn 20 troedfedd o hyd, a chadwyni, fel rhai beic, a yrrai ei holwynion ôl, fel yr oedd ceir ugain mlynedd ynghynt.[[dug,idol]] Ym mis Hydref 1925 daeth â hi i Bentywyn am y tro cyntaf, ond roedd y traeth dan ddŵr, a bu’n rhaid iddo fynd â hi adref heb redeg o gwbl.[[times]]"),

    ("## Two Days in April", "## Dau Ddiwrnod yn Ebrill"),
    ("He was back in the last week of April 1926. Segrave’s record then stood at 152.33 miles an hour.[[times]] Records of this kind were timed over a measured distance in both directions, and the average was taken. On 27 April Babs did 169 miles an hour. In one day a second-hand car had added 17 miles an hour to the best that anyone in the world had done.[[lifeb,times]] Most men would have gone home. Thomas brought her out again the following day, although a shock absorber came loose in the middle of a run, and did better still: 170.624 over the mile, and 171.02 over the shorter course.[[lifeb,times]]",
     "Yr oedd yn ôl yn wythnos olaf Ebrill 1926. Ar 152.33 milltir yr awr y safai record Segrave bryd hynny.[[times]] Dros bellter wedi’i fesur, i’r ddau gyfeiriad, yr amserid recordiau o’r fath, gan gymryd y cyfartaledd. Ar 27 Ebrill gwnaeth Babs 169 milltir yr awr. Mewn un diwrnod roedd car ail-law wedi ychwanegu 17 milltir yr awr at y gorau a wnaethai neb yn y byd.[[lifeb,times]] Byddai’r rhan fwyaf wedi mynd adref. Daeth Thomas â hi allan eto drannoeth, er i siocleddfwr ddod yn rhydd ar ganol rhediad, a gwnaeth yn well fyth: 170.624 dros y filltir, a 171.02 dros y cwrs byrrach.[[lifeb,times]]"),
    ("Campbell sent his congratulations.[[herald]] For the rest of that year a Welshman, in a car built out of old parts, on a beach in Wales, was the fastest driver that the world had known. In May there was a General Strike, and he took a turn at driving a London bus.[[elm]] Then he went back to Brooklands and took more records there with Babs and the Leyland. It was his best season, and his last full one.[[lifeb,herald]]",
     "Anfonodd Campbell ei longyfarchiadau.[[herald]] Am weddill y flwyddyn honno Cymro, mewn car wedi ei wneud o hen ddarnau, ar draeth yng Nghymru, oedd y gyrrwr cyflymaf a welsai’r byd. Ym mis Mai bu Streic Gyffredinol, a chymerodd yntau ei dro yn gyrru bws yn Llundain.[[elm]] Yna aeth yn ôl i Brooklands a chipio rhagor o recordiau yno gyda Babs a’r Leyland. Dyna ei dymor gorau, a’i dymor llawn olaf.[[lifeb,herald]]"),

    ("## The Third of March 1927", "## Y Trydydd o Fawrth 1927"),
    ("On 4 February 1927 Malcolm Campbell came to Pendine with a new car, the Bluebird, and took the record at a little over 174 miles an hour. Segrave, it was known, was about to sail for America with a Sunbeam of a thousand horsepower.[[times,bfi]] If Thomas meant to have the record again he had to be quick. He had made Babs narrower and covered her chains. He drove down from Brooklands with influenza on him, stopped to dine in Oxford, and came to the hotel in the small hours of Tuesday 1 March.[[lifeb,back]]",
     "Ar 4 Chwefror 1927 daeth Malcolm Campbell i Bentywyn â char newydd, y Bluebird, a chymryd y record ar ychydig dros 174 milltir yr awr. Gwyddid bod Segrave ar fin hwylio i America â Sunbeam o fil o farchnerth.[[times,bfi]] Os oedd Thomas am gael y record yn ôl roedd yn rhaid iddo frysio. Roedd wedi culhau Babs a gorchuddio ei chadwyni. Gyrrodd i lawr o Brooklands a’r ffliw arno, arhosodd i giniawa yn Rhydychen, a chyrhaeddodd y gwesty yn oriau mân bore Mawrth 1 Mawrth.[[lifeb,back]]"),
    ("On the Thursday he would wait no longer. The sand was poor, and on the first runs the timing gear failed. He turned and came back along the beach. Near the end of the measured mile, at something like 170 miles an hour, the car skidded and rolled over, and he was killed at once. He was the first driver to lose his life in an attempt on the land speed record.[[lifeb,oct,elm,obit]] It was thought then that a driving chain had broken. His friend Reid Railton believed that a back wheel gave way first.[[oct,times]] The engineers’ own paper asked for care before anybody settled on a cause, and it has never been settled.[[obit,oct]]",
     "Ddydd Iau ni fynnai aros rhagor. Roedd y tywod yn wael, ac yn y rhediadau cyntaf methodd yr offer amseru. Trodd a dod yn ôl ar hyd y traeth. Yn ymyl diwedd y filltir fesuredig, ar ryw 170 milltir yr awr, llithrodd y car a throi drosodd, a lladdwyd ef ar unwaith. Ef oedd y gyrrwr cyntaf i golli ei fywyd wrth geisio record cyflymder tir.[[lifeb,oct,elm,obit]] Tybid ar y pryd mai cadwyn yrru a dorrodd. Credai ei gyfaill Reid Railton mai olwyn ôl a roddodd gyntaf.[[oct,times]] Gofynnodd papur y peirianwyr am bwyll cyn i neb benderfynu ar achos, ac ni phenderfynwyd hyd heddiw.[[obit,oct]]"),
    ("They took him back to The Hermitage, and a few days later to the churchyard of St Mary’s in Byfleet, near the track. Six vehicles were needed to carry the flowers.[[elm]] The Autocar opened a fund in his memory, and children sent postal orders to it. The money gave a cot to the hospital at Great Ormond Street.[[lifeb,boddy]] On his stone are the words, ‘Life is eternal and love is immortal’.[[herald]] Before the month was out Segrave had passed 200 miles an hour in Florida. Nobody set the world’s record at Pendine again.[[times,sands]]",
     "Aed ag ef yn ôl i The Hermitage, ac ymhen ychydig ddyddiau i fynwent Eglwys Fair yn Byfleet, ger y trac. Roedd angen chwe cherbyd i gario’r blodau.[[elm]] Agorodd yr Autocar gronfa er cof amdano, ac anfonai plant archebion post iddi. Rhoddodd yr arian wely bach i’r ysbyty yn Great Ormond Street.[[lifeb,boddy]] Ar ei garreg mae geiriau sy’n dweud bod bywyd yn dragwyddol a chariad yn anfarwol.[[herald]] Cyn diwedd y mis roedd Segrave wedi mynd heibio i 200 milltir yr awr yn Florida. Ni osododd neb record y byd ym Mhentywyn wedyn.[[times,sands]]"),

    ("## Forty-Two Years in the Dunes", "## Dwy Flynedd a Deugain yn y Twyni"),
    ("The car was left at Pendine. His friends broke the dials with a hammer, so that nobody should make a show of them, and after the inquest she was towed behind the dunes and tipped upside down into a hole.[[mona,argue,oct]] The beach went on with its life. In 1933 Amy Johnson and Jim Mollison took off from it to fly to New York.[[sands]] In the Second World War the Army took the sands for a firing range, buildings went up over the place where Babs lay, and a book about Thomas said that she would never be disturbed.[[argue,herald,oct]]",
     "Gadawyd y car ym Mhentywyn. Torrodd ei gyfeillion y deialau â morthwyl, rhag i neb wneud sioe ohonynt, ac wedi’r cwest tynnwyd hi y tu ôl i’r twyni a’i throi â’i phen i waered i dwll.[[mona,argue,oct]] Aeth y traeth ymlaen â’i fywyd. Yn 1933 cododd Amy Johnson a Jim Mollison oddi arno i hedfan i Efrog Newydd.[[sands]] Yn yr Ail Ryfel Byd cymerodd y Fyddin y tywod yn faes tanio, codwyd adeiladau dros y fan lle gorweddai Babs, a dywedodd llyfr am Thomas na tharfid arni byth.[[argue,herald,oct]]"),
    ("Owen Wyn Owen did not agree. He taught engineering at the technical college in Bangor, lived at Capel Curig and mended old cars. Everything that Thomas had driven seemed to have vanished, and he thought that the man ought to be remembered.[[bfi,oct,dug]] When he asked for leave to dig, in the 1960s, Pendine split down the middle. One inn had a petition on the bar for raising the car and the hotel had one against it, and a visiting editor signed both.[[argue,boddy]] The Army had to be won over, and so did the family. A nephew, who was also named John Godfrey, gave his consent.[[day]]",
     "Nid oedd Owen Wyn Owen yn cytuno. Dysgai beirianneg yn y coleg technegol ym Mangor, roedd yn byw yng Nghapel Curig ac yn trwsio hen geir. Roedd popeth a yrrodd Thomas fel petai wedi diflannu, a barnai y dylid cofio’r dyn.[[bfi,oct,dug]] Pan ofynnodd am ganiatâd i gloddio, yn y 1960au, holltodd Pentywyn yn ei hanner. Roedd deiseb ar far un dafarn o blaid codi’r car ac un yn y gwesty yn erbyn, a llofnododd golygydd a oedd ar ymweliad y ddwy.[[argue,boddy]] Roedd yn rhaid ennill y Fyddin, a’r teulu hefyd. Nai i Thomas, John Godfrey arall o ran enw, a roddodd ei gydsyniad.[[day]]"),
    ("The digging was done in the spring of 1969, with the Lord Lieutenant, the Press, a party of schoolchildren and the police looking on. The Army filmed it in colour. The hole kept filling with water, and up out of it, rusty and dripping, came Babs.[[dug,bfi,oct]] She was in better order than anyone had expected. The aluminium of her body had rotted away and in doing so had saved the steel beneath.[[oct]] She went north on a trailer behind a Land Rover. She was not his own car, Owen said. She must stay in Wales.[[dug]]",
     "Gwnaed y cloddio yng ngwanwyn 1969, a’r Arglwydd Raglaw, y Wasg, criw o blant ysgol a’r heddlu yn gwylio. Ffilmiodd y Fyddin y cyfan mewn lliw. Llenwai’r twll â dŵr o hyd, ac ohono, yn rhydlyd ac yn diferu, y daeth Babs.[[dug,bfi,oct]] Roedd mewn gwell cyflwr nag y disgwyliai neb. Roedd alwminiwm ei chorff wedi pydru, ac wrth wneud hynny wedi achub y dur oddi tano.[[oct]] Aeth i’r gogledd ar ôl-gerbyd y tu ôl i Land Rover. Nid ei gar ef oedd hi, meddai Owen. Yng Nghymru yr oedd yn rhaid iddi aros.[[dug]]"),

    ("## Atgyfodwr Babs", "## Atgyfodwr Babs"),
    ("It was the work of years. Everyone wanted to help. British firms cast a new gearbox case, mended the radiator and made new dials. She was fitted with cylinders from a tank’s engine to begin with.[[oct,mona]] On 24 June 1973, on the RAF airfield at Mona in Anglesey, some two hundred people watched Owen let in the clutch. Flames came out of the front, the great engine caught, and Babs went off down the runway at sixty miles an hour. It was her first run before a crowd since the third of March 1927.[[mona]] After that she had an aeroplane engine again. A harbour pilot in New York had the right kind in his shed, out of an old police boat, and it crossed the Atlantic as luggage on the liner QE2.[[oct,back]]",
     "Gwaith blynyddoedd ydoedd. Roedd pawb am helpu. Castiodd cwmnïau ym Mhrydain gasyn gerbocs newydd, trwsio’r rheiddiadur a gwneud deialau. Silindrau o beiriant tanc a roddwyd ynddi i ddechrau.[[oct,mona]] Ar 24 Mehefin 1973, ar faes awyr yr RAF ym Mona, Ynys Môn, gwyliodd rhyw ddau gant o bobl Owen yn gollwng y cydiwr. Daeth fflamau o’r tu blaen, cydiodd y peiriant mawr, ac i ffwrdd â Babs i lawr y rhedfa ar drigain milltir yr awr. Dyna ei rhediad cyntaf o flaen torf er y trydydd o Fawrth 1927.[[mona]] Wedi hynny cafodd beiriant awyren eto. Roedd un o’r math iawn gan beilot harbwr yn Efrog Newydd yn ei sied, o hen gwch heddlu, a chroesodd Fôr Iwerydd fel bagiau ar y llong QE2.[[oct,back]]"),
    ("!! ptb-capel", "!! ptb-capel"),
    ("On 3 March 1977, fifty years to the day, he brought her home to Pendine. The schools were given a holiday. Old people who had helped to bury her came to see her, and so did Thomas’s niece.[[back]] The body was finished in the early 1980s.[[oct]] In 1999 the Welsh motoring writers gave Owen Wyn Owen their Tom Pryce Trophy, and had two words of Cymraeg cut on it: Atgyfodwr Babs, the man who raised Babs from the dead.[[bfi]] His son Geraint has driven her since, and ran her on the beach again in 2016, ninety years after the records.[[oct]]",
     "Ar 3 Mawrth 1977, hanner can mlynedd i’r diwrnod, daeth â hi adref i Bentywyn. Cafodd yr ysgolion wyliau. Daeth hen bobl a fu’n helpu i’w chladdu i’w gweld, a nith Thomas hefyd.[[back]] Gorffennwyd y corff ar ddechrau’r 1980au.[[oct]] Yn 1999 rhoddodd ysgrifenwyr moduro Cymru Dlws Tom Pryce i Owen Wyn Owen, a dau air wedi’u torri arno: Atgyfodwr Babs.[[bfi]] Ei fab Geraint sydd wedi ei gyrru ers hynny, a rhedodd hi ar y traeth eto yn 2016, ddeng mlynedd a phedwar ugain wedi’r recordiau.[[oct]]"),
    ("A new Museum of Land Speed opened on the front at Pendine in May 2023, in place of the older Museum of Speed where Babs was shown for years.[[caban,nation,beau]] The tide still comes in over the seven miles and wipes them clean. John Godfrey Parry Thomas was never rich, and he beat the rich with his head and his hands. He held the record of the whole world for nine months and won it on Welsh ground, and the car that he made out of another man’s leavings has come up out of that ground and goes still.[[lifeb,oct,times]]",
     "Agorodd Amgueddfa Cyflymder Tir newydd ar lan y môr ym Mhentywyn ym mis Mai 2023, yn lle’r Amgueddfa Cyflymder hŷn lle dangosid Babs am flynyddoedd.[[caban,nation,beau]] Daw’r llanw i mewn o hyd dros y saith milltir a’u golchi’n lân. Ni bu John Godfrey Parry Thomas erioed yn gyfoethog, a churodd y cyfoethog â’i ben a’i ddwylo. Bu record y byd cyfan ganddo am naw mis, a’i hennill ar dir Cymru, ac mae’r car a wnaeth o’r hyn a adawodd dyn arall wedi codi o’r tir hwnnw ac yn mynd o hyd.[[lifeb,oct,times]]"),
]

P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="parry-thomas-babs-pendine", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-wrexham.html", "Wrexham", "Wrecsam"), ("town-laugharne.html", "Laugharne", "Talacharn"),
         ("story-chaz-davies-racer.html", "Chaz Davies, racer", "Chaz Davies, rasiwr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In April 1926 a vicar’s son from Wrexham became the fastest driver in the world, on Pendine Sands, in a second-hand car called Babs. The life of J. G. Parry Thomas, his records, his last run on 3 March 1927, and how Owen Wyn Owen of Capel Curig dug the car out of the dunes and made her run again.",
  sumCy="Ym mis Ebrill 1926 daeth mab i ficer o Wrecsam yn yrrwr cyflymaf y byd, ar Draeth Pentywyn, mewn car ail-law o’r enw Babs. Bywyd J. G. Parry Thomas, ei recordiau, ei rediad olaf ar 3 Mawrth 1927, a sut y cododd Owen Wyn Owen o Gapel Curig y car o’r twyni a gwneud iddi redeg eto.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"parry-thomas-babs-pendine": dict(cy_slug="parry-thomas-babs-pentywyn", picture="c:(John Godfrey) Parry Thomas (sur Thomas spéciale, Babs) (CNews) - btv1b531555176.jpg",
    related=["chaz-davies-racer", "sea-empress-oil-spill-1996"], subjects=["modern", "industry"], dwb=[],
    refs=[
      (_O, "Motor Sport", "The Life Story of Parry-Thomas", "November and December 1941",
       "His life, told by the men who worked with him.", "Ei fywyd, gan y dynion a weithiai gydag ef.", _L2),
      (_O, "Motor Sport", "Matters of Moment", "May 1969",
       "The raising of Babs.", "Codi Babs.", _69),
      (_O, "Motor Sport", "‘Babs’ Returns to Pendine", "April 1977",
       "Fifty years to the day.", "Hanner canrif i’r diwrnod.", _77),
      (_O, "Motor Sport", "A ‘Parry Thomas’ Day", "May 1978",
       "Bwlch-y-cibau, Oswestry and Capel Curig.", "Bwlch-y-cibau, Croesoswallt a Chapel Curig.", _78),
      (_O, "Mark Dixon", "Babs Returns to Pendine Sands", "Octane, September 2016",
       "The fullest account of the rebuilding.", "Yr hanes llawnaf am yr ailadeiladu.", _OC),
      (_O, "Engineering and the Institution of Automobile Engineers", "John Godfrey Parry Thomas", "Obituaries of 1927, on Grace’s Guide",
       "Written in the month he died.", "Wedi eu hysgrifennu’r mis y bu farw.", _GG),
      (_O, "British Film Institute", "Babs: Recovery 1927–1969", "BFI Player",
       "The film of the digging, free to watch.", "Ffilm y cloddio, yn rhad i’w gwylio.", _BF),
    ])}
