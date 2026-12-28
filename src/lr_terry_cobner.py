"""Terry Cobner of Blaenavon, captain of Pontypool for ten seasons, Wales flanker and Lion: a long read
(story-terry-cobner-pontypool-captain.html, /en/long-reads/terry-cobner-pontypool-captain, /cy/erthyglau/terry-cobner-pontypool-captain).
A living person: his public work only, nothing about his family.

Read for this page (no Wikipedia): the Welsh Rugby Union (his election as president, 2023; his retirement, 2004; the under-18s, 2004;
the obituary of Ray Prosser, 2020; About the WRU); the British & Irish Lions (his page, Pontypool RFC, J.J. Williams at Christchurch,
Bobby Windsor); the Barbarians; ESPN (Huw Richards on 1977); The Rugby Paper (the Christchurch photograph; 1977; the Pontypool front row; the club book);
Rugby World (Graham Price); Sporting Heroes; People's Collection Wales. Blaenavon, Ken Jones and Pontypool: the site's own sources.
Birthday: 10 January 1946 (Barbarians); aged 77 in autumn 2023 (WRU).
Dates that differ: the captaincy is 1969 to 1979 (Barbarians, Sporting Heroes) or 1970 to 1979 (WRU). All agree on ten seasons, except the
People's Collection, which says nine; the page says ten, from 1969. The match in Brisbane is his last for Wales (WRU), not his last but one (Barbarians).
"""
from lrkit import BY2, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-cob-")
_WP = "https://www.wru.wales/2023/10/three-impressive-new-board-members/"
_WR = "https://www.wru.wales/2004/07/terry-cobner-wru-director-of-rugby-retires/"
_WU = "https://www.wru.wales/2004/11/wales-under-18s-news/"
_PR = "https://www.wru.wales/2020/11/welsh-rugby-mourns-the-loss-of-pontypool-legend-ray-prosser/"
_WA = "https://www.wru.wales/about-the-wru/"
_BA = "https://www.barbarianfc.co.uk/player/cobner-terence-john/"
_LI = "https://www.lionsrugby.com/en/teams/mens-team/terry-cobner-TC156144"
_LP = "https://www.lionsrugby.com/en/news/your-club-your-lions-pontypool-rfc"
_LJ = "https://www.lionsrugby.com/en/news/on-this-day-jj-williams-score-paves-the-way-for-1977-lions-win-in-christchurch"
_LW = "https://www.lionsrugby.com/en/news/lions-legend-bobby-windsor"
_ES = "https://www.espn.com/rugby/story/_/id/19435824/injuries-intolerable-hope-1977-british-irish-lions-tour-new-zealand-series-defeat-all-blacks"
_RP = "https://www.therugbypaper.co.uk/features/342128/hard-man-terry-lays-down-the-law-to-lions/"
_R7 = "https://www.therugbypaper.co.uk/all/columnists/brendan-gallagher/27927/brendan-gallagher-remembers-the-1977-lions-tour/"
_RF = "https://www.therugbypaper.co.uk/latest-news/443563/when-the-pontypool-front-row-became-a-hit/"
_RB = "https://www.therugbypaper.co.uk/latest-news/12305/catch-and-get-a-piece-of-welsh-rugby-history/"
_RW = "https://www.rugbyworld.com/rugby-positions/tightheads/graham-price-66460"
_SH = "https://www.sporting-heroes.net/rugby/wales/terry-cobner-4096/international-rugby-union-caps-for-wales_a02676/default.aspx"
_PC = "https://www.peoplescollection.wales/items/18800"

FIGS = {
    "cob-pit": fig("Big Pit, Blaenavon - geograph.org.uk - 2872479.jpg", "Chris Andrews", SA2,
        "Big Pit at Blaenavon, the town at the head of the valley where Terry Cobner was born",
        "Y Pwll Mawr ym Mlaenafon, y dref ym mlaen y cwm lle ganed Terry Cobner", 1280, 958),
    "cob-park": fig("Pontypool Park rugby ground.jpg", "Jaggery", SA2,
        "The rugby ground at Pontypool Park, where Terry Cobner was captain for ten seasons",
        "Y maes rygbi ym Mharc Pont-y-pŵl, lle bu Terry Cobner yn gapten am ddeg tymor", 500, 345),
    "cob-arms": fig("Arms Park and National Stadium in 1972.jpg", "Bettsy1970", BY2,
        "Cardiff Arms Park and the National Stadium in 1972, two years before he won his first cap in Cardiff",
        "Parc yr Arfau a’r Stadiwm Genedlaethol yn 1972, ddwy flynedd cyn iddo ennill ei gap cyntaf yng Nghaerdydd", 500, 326),
}

CITES = dict([
    _src("pres", "Welsh Rugby Union, 2023", "Undeb Rygbi Cymru, 2023", "Three impressive new Board members (with About Terry Cobner)", "Welsh Rugby Union, October 2023", "Undeb Rygbi Cymru, Hydref 2023",
         "Born in Blaenavon; the schools cap of 1964, the try on his first appearance, Madeley, Walsall, Abersychan and Llantarnam; elected unopposed as the Union’s 51st president.",
         "Ganed ym Mlaenafon; cap yr ysgolion yn 1964, y cais ar ei ymddangosiad cyntaf, Madeley, Walsall, Abersychan a Llantarnam; ei ethol yn ddiwrthwynebiad yn llywydd rhif 51 yr Undeb.", _WP),
    _src("retire", "Welsh Rugby Union, 2004", "Undeb Rygbi Cymru, 2004", "Terry Cobner, WRU Director of Rugby, retires", "Welsh Rugby Union, July 2004", "Undeb Rygbi Cymru, Gorffennaf 2004",
         "His eight years as the first director of rugby, in his words and those of the chairman, David Pickering.", "Ei wyth mlynedd yn gyfarwyddwr rygbi cyntaf, yn ei eiriau ef a geiriau’r cadeirydd, David Pickering.", _WR),
    _src("youth", "Welsh Rugby Union, Under-18s", "Undeb Rygbi Cymru, Dan 18", "Wales Under 18s news", "Welsh Rugby Union, November 2004", "Undeb Rygbi Cymru, Tachwedd 2004",
         "His return as team manager of the Under-18s.", "Ei ddychweliad yn rheolwr y tîm dan 18.", _WU),
    _src("pross", "Welsh Rugby Union, 2020", "Undeb Rygbi Cymru, 2020", "Welsh rugby mourns the loss of Pontypool legend Ray Prosser", "Welsh Rugby Union, November 2020", "Undeb Rygbi Cymru, Tachwedd 2020",
         "The life of the coach, and what he said about his captain.", "Bywyd yr hyfforddwr, a’r hyn a ddywedodd am ei gapten.", _PR),
    _src("about", "Welsh Rugby Union, presidents", "Undeb Rygbi Cymru, llywyddion", "About the WRU", "Welsh Rugby Union", "Undeb Rygbi Cymru",
         "President from November 2023.", "Llywydd o fis Tachwedd 2023.", _WA),
    _src("baa", "The Barbarians", "Y Barbariaid", "Terence John Cobner", "Barbarian F.C.", "Barbarian F.C.",
         "Born on 10 January 1946; West Mon and Madeley; the matches against touring sides; eleven games for the Lions.", "Ganed ar 10 Ionawr 1946; Gorllewin Mynwy a Madeley; y gemau yn erbyn timau ar daith; un gêm ar ddeg i’r Llewod.", _BA),
    _src("lion", "British & Irish Lions, Terry Cobner", "Y Llewod, Terry Cobner", "Terry Cobner, Lion number 529", "The British & Irish Lions", "Y Llewod",
         "Pack leader in 1977, and ‘easily’ the greatest pack he played in.", "Arweinydd y blaenwyr yn 1977, a’r blaenwyr gorau iddo chwarae gyda hwy.", _LI),
    _src("club", "British & Irish Lions, Pontypool RFC", "Y Llewod, Clwb Pont-y-pŵl", "Your Club Your Lions: Pontypool RFC", "The British & Irish Lions", "Y Llewod",
         "The front row, the fitness, and the 118 tries in 419 games.", "Y rheng flaen, y ffitrwydd, a’r 118 o geisiau mewn 419 o gemau.", _LP),
    _src("alone", "British & Irish Lions, Christchurch 1977", "Y Llewod, Christchurch 1977", "On this day: JJ Williams score paves the way for 1977 Lions’ win in Christchurch", "The British & Irish Lions", "Y Llewod",
         "Gordon Brown’s memory of what Terry Cobner said to the team.", "Atgof Gordon Brown o’r hyn a ddywedodd Terry Cobner wrth y tîm.", _LJ),
    _src("duke", "British & Irish Lions, Bobby Windsor", "Y Llewod, Bobby Windsor", "Lions Legend: Bobby Windsor", "The British & Irish Lions", "Y Llewod",
         "The four Pontypool men of 1977.", "Y pedwar gŵr o Bont-y-pŵl yn 1977.", _LW),
    _src("espn", "ESPN, 2017", "ESPN, 2017", "Injuries, intolerable hope and the 1977 Lions tour of New Zealand", "Huw Richards, ESPN", "Huw Richards, ESPN",
         "How he was put in charge of the forwards after the first Test.", "Sut y rhoddwyd gofal y blaenwyr iddo wedi’r prawf cyntaf.", _ES),
    _src("half", "The Rugby Paper, the photograph", "The Rugby Paper, y llun", "Hard-man Terry lays down the law to Lions", "The Rugby Paper", "The Rugby Paper",
         "The photograph of half-time at Christchurch, 9 July 1977.", "Y llun o hanner amser yn Christchurch, 9 Gorffennaf 1977.", _RP),
    _src("tour", "The Rugby Paper, 1977", "The Rugby Paper, 1977", "Brendan Gallagher remembers the 1977 Lions tour", "Brendan Gallagher, The Rugby Paper", "Brendan Gallagher, The Rugby Paper",
         "The rain, the tour without a forwards coach, and the last Test.", "Y glaw, y daith heb hyfforddwr blaenwyr, a’r prawf olaf.", _R7),
    _src("row", "The Rugby Paper, the front row", "The Rugby Paper, y rheng flaen", "When the Pontypool front row became a hit", "The Rugby Paper, January 2025", "The Rugby Paper, Ionawr 2025",
         "The trial of 4 January 1975 and the match in Paris.", "Gêm brawf 4 Ionawr 1975 a’r gêm ym Mharis.", _RF),
    _src("book", "The Rugby Paper, the club book", "The Rugby Paper, llyfr y clwb", "Catch (and get) a piece of Welsh rugby history", "The Rugby Paper, 2013", "The Rugby Paper, 2013",
         "The book on Pontypool RFC to which he contributed, and the club’s things at Pontypool Museum.", "Y llyfr am Glwb Pont-y-pŵl y cyfrannodd ato, a phethau’r clwb yn Amgueddfa Pont-y-pŵl.", _RB),
    _src("price", "Rugby World, Graham Price", "Rugby World, Graham Price", "Rugby’s Greatest: Graham Price", "Rugby World", "Rugby World",
         "The captain on his young prop.", "Y capten ar ei brop ifanc.", _RW),
    _src("hero", "Sporting Heroes", "Sporting Heroes", "Terry Cobner", "John Lovell, Sporting Heroes", "John Lovell, Sporting Heroes",
         "How he played, the match against Argentina, and the tour of 1978.", "Sut y chwaraeai, y gêm yn erbyn yr Ariannin, a thaith 1978.", _SH),
    _src("card", "People’s Collection Wales", "Casgliad y Werin Cymru", "Terry Cobner by Dorrien", "People’s Collection Wales, from Carmarthenshire Archives", "Casgliad y Werin Cymru, o Archifau Sir Gaerfyrddin",
         "A caricature of him, kept in an archive.", "Gwawdlun ohono, a gedwir mewn archif.", _PC),
])

TITLE = "Terry Cobner: The Captain Who Took Pontypool From the Bottom"
TITLE_CY = "Terry Cobner: Y Capten a Gododd Bont-y-pŵl o’r Gwaelod"

_T = [
    ("There is a photograph of half-time at Christchurch, in New Zealand, on 9 July 1977. A ring of men are listening. They are Lions, and some of the strongest forwards of their time: Gordon Brown is there, bending over, and Derek Quinnell, and Bill Beaumont is just coming into the picture. One man is talking. His right finger is jabbing at them and his left fist is shut, and he is looking Fran Cotton of England straight in the eye. Nobody else is saying anything.[[half]]",
     "Mae llun o hanner amser yn Christchurch, yn Seland Newydd, ar 9 Gorffennaf 1977. Mae cylch o ddynion yn gwrando. Llewod ydynt, a rhai o flaenwyr cryfaf eu hoes: mae Gordon Brown yno, yn plygu drosodd, a Derek Quinnell, ac mae Bill Beaumont ar fin dod i’r llun. Mae un dyn yn siarad. Mae ei fys de yn pwnio tuag atynt a’i ddwrn chwith ynghau, ac mae’n edrych i fyw llygaid Fran Cotton o Loegr. Nid oes neb arall yn dweud dim.[[half]]"),
    ("The man was Terry Cobner, a schoolteacher from Blaenavon.[[half,pres]] He was not the captain of the Lions. But he had been a captain at Pontypool for a long time, and they listened.",
     "Terry Cobner oedd y dyn, athro ysgol o Flaenafon.[[half,pres]] Nid ef oedd capten y Llewod. Ond bu’n gapten ym Mhont-y-pŵl ers amser maith, a gwrandawsant."),
    ("|| Who | Terry Cobner, flanker, captain, teacher", "|| Pwy | Terry Cobner, blaenasgellwr, capten, athro"),
    ("|| Born | 10 January 1946, in Blaenavon", "|| Ganed | 10 Ionawr 1946, ym Mlaenafon"),
    ("|| Club | Pontypool: ten seasons as captain, 419 games, 118 tries", "|| Clwb | Pont-y-pŵl: deg tymor yn gapten, 419 o gemau, 118 o geisiau"),
    ("|| Wales | 19 caps, 1974 to 1978; Grand Slams in 1976 and 1978", "|| Cymru | 19 cap, 1974 i 1978; Camp Lawn yn 1976 ac 1978"),
    ("|| Lions | New Zealand, 1977: three Tests, leader of the forwards", "|| Y Llewod | Seland Newydd, 1977: tri phrawf, arweinydd y blaenwyr"),
    ("|| Afterwards | First director of rugby of the Welsh Rugby Union, and later its president", "|| Wedyn | Cyfarwyddwr rygbi cyntaf Undeb Rygbi Cymru, a’i lywydd yn ddiweddarach"),
    ("## The Town at the Top", "## Y Dref ar y Brig"),
    ("Blaenavon is the last town in the valley. The Afon Lwyd begins there, and the land is high and open, and even the lowest street is 300 metres above the sea. The ironworks came in 1789, with its furnaces built back into the hillside so that they could be filled from the top.[[cite:g72-ggat-blaenavon]] Iron was made there until 1902.[[cite:g76-cadw-blaenavon]] There was coal too, and the winding gear of Big Pit is still standing. The miners who take visitors down today go 90 metres.[[cite:g72-mw-bigpittour]]",
     "Blaenafon yw’r dref olaf yn y cwm. Yno y mae’r Afon Lwyd yn cychwyn, ac mae’r tir yn uchel ac yn agored, a hyd yn oed y stryd isaf 300 metr uwchlaw’r môr. Yn 1789 y daeth y gwaith haearn, a’i ffwrneisi wedi’u codi yn y llethr fel y gellid eu llenwi o’r pen.[[cite:g72-ggat-blaenavon]] Gwnaed haearn yno hyd 1902.[[cite:g76-cadw-blaenavon]] Roedd glo yno hefyd, ac mae gêr weindio’r Pwll Mawr yn sefyll o hyd. Mae’r glowyr sy’n mynd ag ymwelwyr i lawr heddiw yn mynd 90 metr.[[cite:g72-mw-bigpittour]]"),
    ("!! cob-pit", "!! cob-pit"),
    ("-> place-bigpit.html | Big Pit, the coal mine that became a museum", "-> place-bigpit.html | Y Pwll Mawr, y lofa a aeth yn amgueddfa"),
    ("Terence John Cobner was born there on 10 January 1946.[[baa,pres]] The town had a hero already. His name was Ken Jones, and he had started with the Blaenavon side.[[cite:g09-bbc-kenjones]] He went to West Mon school, and was captain of its team. In 1948 he ran the last leg of the relay in the London Olympics and came home with a silver medal, and in 1953, when Terry Cobner was seven years old, he scored the try that beat the All Blacks.[[cite:g15-whof-kenjones]] Terry Cobner went to West Mon as well.[[baa]]",
     "Yno y ganed Terence John Cobner ar 10 Ionawr 1946.[[baa,pres]] Roedd gan y dref arwr eisoes. Ken Jones oedd ei enw, a chyda thîm Blaenafon y dechreuodd.[[cite:g09-bbc-kenjones]] Aeth i ysgol Gorllewin Mynwy, a bu’n gapten ar ei thîm. Yn 1948 rhedodd gymal olaf y ras gyfnewid yng Ngemau Olympaidd Llundain a dod adref â medal arian, ac yn 1953, a Terry Cobner yn saith oed, sgoriodd y cais a gurodd y Crysau Duon.[[cite:g15-whof-kenjones]] I ysgol Gorllewin Mynwy yr aeth Terry Cobner hefyd.[[baa]]"),
    ("In 1964 he was given a Welsh Schools cap.[[pres]] He went to Madeley College in Staffordshire to learn to teach physical education, and he played for Walsall there, and for the county.[[pres]] He taught in Staffordshire for a time, and when South Africa came to Coventry in 1970 he played against them for the West Midlands.[[baa]] It would have been easy to stay in England. But he took a post at Abersychan, which is in his own valley, and after that he taught for ten years at Llantarnam.[[pres]] And on Saturdays he played for Pontypool.",
     "Yn 1964 cafodd gap Ysgolion Cymru.[[pres]] Aeth i Goleg Madeley yn swydd Stafford i ddysgu bod yn athro addysg gorfforol, a chwaraeodd i Walsall yno, ac i’r sir.[[pres]] Bu’n dysgu yn swydd Stafford am gyfnod, a phan ddaeth De Affrica i Coventry yn 1970 chwaraeodd yn eu herbyn dros Orllewin Canolbarth Lloegr.[[baa]] Hawdd fuasai aros yn Lloegr. Ond cymerodd swydd yn Abersychan, sydd yn ei gwm ei hun, ac wedyn bu’n dysgu am ddeng mlynedd yn Llantarnam.[[pres]] Ac ar y Sadwrn chwaraeai i Bont-y-pŵl."),
    ("## Bottom of the Table", "## Gwaelod y Tabl"),
    ("Pontypool is an old iron town, and the first iron mill in the world to roll by water power was built there in 1700.[[cite:g09-coflein-pontypool]] It is an old rugby town as well. When eleven clubs met in the Castle Hotel at Neath in 1881 to found the Welsh Rugby Union, Pontypool was one of them.[[cite:t3c-wru-about]] And in 1959 it had been the best side in Wales.[[pross]]",
     "Hen dref haearn yw Pont-y-pŵl, ac yno yn 1700 y codwyd y felin gyntaf yn y byd i rolio haearn â nerth dŵr.[[cite:g09-coflein-pontypool]] Mae’n hen dref rygbi hefyd. Pan gyfarfu un ar ddeg o glybiau yng Ngwesty’r Castell yng Nghastell-nedd yn 1881 i sefydlu Undeb Rygbi Cymru, roedd Pont-y-pŵl yn un ohonynt.[[cite:t3c-wru-about]] Ac yn 1959 hwy oedd y tîm gorau yng Nghymru.[[pross]]"),
    ("That did not last. The season before Terry Cobner joined, they came bottom. The Western Mail printed a table of the clubs, and there was Pontypool, under everybody.[[pres]] In 1969 they made two changes. They asked Ray Prosser to be the coach, and they made Terry Cobner the captain.[[club,baa]]",
     "Ni pharhaodd hynny. Y tymor cyn i Terry Cobner ymuno, daethant yn olaf. Argraffai’r Western Mail dabl o’r clybiau, a dyna lle’r oedd Pont-y-pŵl, o dan bawb.[[pres]] Yn 1969 gwnaethant ddau newid. Gofynasant i Ray Prosser fod yn hyfforddwr, a gwnaethant Terry Cobner yn gapten.[[club,baa]]"),
    ("!! cob-park", "!! cob-park"),
    ("-> town-pontypool.html | Pontypool, the town of iron, tinplate and the front row", "-> town-pontypool.html | Pont-y-pŵl, tref yr haearn, y tunplat a’r rheng flaen"),
    ("Prosser was a Pontypool man who had been taken to the Park by his father and his grandfather when he was a toddler. He had 22 caps, and he had gone to New Zealand with the Lions in 1959.[[pross]] He thought that he was a good player until he got there. ‘New Zealand taught me that the game is, and will always be, run and ruled by forwards,’ he said. He brought that home with him and kept it for ten years. The other thing he believed in was running. Rugby, by his arithmetic, was 80% fitness, 10% luck and 10% ability, and so his men had to ‘train, train and train’.[[pross]] Bobby Windsor, the hooker, reckoned that they were twice as fit as nine out of ten of the players they met.[[club]]",
     "Gŵr o Bont-y-pŵl oedd Prosser, ac aethai ei dad a’i dad-cu ag ef i’r Parc pan oedd yn blentyn bach. Roedd ganddo 22 o gapiau, a buasai yn Seland Newydd gyda’r Llewod yn 1959.[[pross]] Tybiai ei fod yn chwaraewr da nes cyrraedd yno. Dysgodd Seland Newydd iddo, meddai, mai blaenwyr sy’n rhedeg ac yn rheoli’r gêm, ac mai felly y bydd hi byth. Daeth â hynny adref gydag ef a’i gadw am ddeng mlynedd. Rhedeg oedd y peth arall y credai ynddo. Yn ôl ei rifyddeg ef roedd rygbi yn 80% ffitrwydd, 10% lwc a 10% dawn, ac felly rhaid oedd i’w ddynion hyfforddi, hyfforddi a hyfforddi.[[pross]] Barnai Bobby Windsor, y bachwr, eu bod ddwywaith mor ffit â naw o bob deg o’r chwaraewyr a gyfarfyddent.[[club]]"),
    ("Every coach needs somebody on the field who sees what he sees. ‘When I came back to the club I had the luck to meet up with Terry Cobner,’ Prosser said. ‘We settled in together after a year or two.’ People gave Prosser the credit for that great pack all his life, and he gave it away again. ‘I didn’t make the Pontypool pack. Terry Cobner created the atmosphere when he came here as captain,’ he said. ‘He’s a kindly man, a humble man and a great player. He got us off the ground and I just tried to help him.’ And if there had been medals to give out, he said, and only one man to have them, it would have been him.[[pross]]",
     "Mae ar bob hyfforddwr angen rhywun ar y cae sy’n gweld yr hyn a wêl yntau. Pan ddaeth yn ôl i’r clwb cafodd y lwc o gwrdd â Terry Cobner, meddai Prosser, a daethant i ddeall ei gilydd ymhen blwyddyn neu ddwy. Cafodd Prosser y clod am y blaenwyr mawr hynny ar hyd ei oes, a rhoddai’r clod ymaith drachefn. Nid ef a wnaeth flaenwyr Pont-y-pŵl, meddai. Terry Cobner a greodd yr awyrgylch pan ddaeth yno’n gapten. Dyn caredig a gostyngedig oedd ef, a chwaraewr mawr. Ef a’u cododd oddi ar y llawr, a cheisio’i helpu a wnaeth Prosser. A phe bai medalau i’w rhannu, meddai, a dim ond un dyn i’w cael, ef fyddai hwnnw.[[pross]]"),
    ("## The Champions", "## Y Pencampwyr"),
    ("They went up the table and they won it.[[pres]] The Welsh Rugby Union says today that they were turned from the also-rans of Welsh rugby into the most feared and most successful side in Britain, and that he was one of the guiding lights of it.[[retire]] When Prosser was asked about his tactics he said that they had two: up, and under.[[pross]] That was a joke, and a useful one, because it kept other people from looking for the rest.",
     "Dringasant y tabl a’i ennill.[[pres]] Dywed Undeb Rygbi Cymru heddiw iddynt droi o fod yn un o glybiau bach rygbi Cymru yn dîm mwyaf brawychus a mwyaf llwyddiannus Prydain, a’i fod ef yn un o’r goleuadau a’u tywysodd.[[retire]] Pan holwyd Prosser am ei dactegau dywedodd fod ganddynt ddwy: i fyny, ac odani.[[pross]] Jôc oedd honno, ac un ddefnyddiol, am ei bod yn cadw pobl eraill rhag chwilio am y gweddill."),
    ("A flanker’s work is to be first. When the ball is loose on the ground he has to be there before the others, and when a man runs at his side he has to stop him. Terry Cobner was quick and hard, and he was thinking all the time, so that he often ran the match from the back of the scrum or the lineout.[[hero]] And he scored. Forwards were not expected to, much, in those days. He played 419 games for Pontypool and he scored 118 tries.[[club]]",
     "Gwaith blaenasgellwr yw bod yn gyntaf. Pan fo’r bêl yn rhydd ar y llawr rhaid iddo fod yno o flaen y lleill, a phan redo dyn at ei dîm rhaid iddo’i atal. Roedd Terry Cobner yn gyflym ac yn galed, ac roedd yn meddwl drwy’r amser, fel mai ef yn aml a reolai’r gêm o gefn y sgrym neu’r lein.[[hero]] Ac fe sgoriai. Ni ddisgwylid hynny gan flaenwyr ryw lawer yn y dyddiau hynny. Chwaraeodd 419 o gemau i Bont-y-pŵl a sgorio 118 o geisiau.[[club]]"),
    ("In front of him were three men whom everybody knows. Charlie Faulkner, Bobby Windsor and Graham Price first played together for the club on 5 September 1973, and Max Boyce put them into a song, as the Viet Gwent.[[club]] Price was the youngest, and he had come into the side at eighteen, against props who were two or three stone heavier.[[price]] ‘Pricey worked like a dog in training and ran like a stag in games,’ his captain said. ‘He had this huge resolve, an incredible single-mindedness and sense of purpose.’[[price]] It was the same with them, Windsor says, whether the match was for the club, or for Wales, or for the Lions.[[club]]",
     "O’i flaen roedd tri dyn y mae pawb yn eu hadnabod. Ar 5 Medi 1973 y chwaraeodd Charlie Faulkner, Bobby Windsor a Graham Price gyda’i gilydd i’r clwb gyntaf, a rhoddodd Max Boyce hwy mewn cân, dan yr enw’r Viet Gwent.[[club]] Price oedd yr ieuengaf, a daethai i’r tîm yn ddeunaw oed, yn erbyn propiau a oedd ddwy neu dair stôn yn drymach.[[price]] Gweithiai fel ci wrth hyfforddi, meddai ei gapten, a rhedai fel carw mewn gemau. Roedd ei benderfyniad yn anferth, a’i feddwl ar un peth yn unig.[[price]] Yr un fath oedd hi iddynt, meddai Windsor, pa un ai i’r clwb, i Gymru neu i’r Llewod y byddent yn chwarae.[[club]]"),
    ("-> person-max-boyce.html | Max Boyce, who sang about the Pontypool front row", "-> person-max-boyce.html | Max Boyce, a ganodd am reng flaen Pont-y-pŵl"),
    ("He was captain for ten seasons running.[[baa,pres,hero]] The players were not paid. On Monday morning they went back to work, and he went back to his class. No one has been captain of Pontypool for so long.[[club]]",
     "Bu’n gapten am ddeg tymor yn olynol.[[baa,pres,hero]] Nid oedd y chwaraewyr yn cael eu talu. Fore Llun aent yn ôl i’w gwaith, ac âi yntau’n ôl i’w ddosbarth. Ni bu neb yn gapten ar Bont-y-pŵl cyhyd.[[club]]"),
    ("## Wales, at Last", "## Cymru, o’r Diwedd"),
    ("Wales took their time about it. He had played for the under-25s against Fiji in 1970.[[pres]] He had played for Gwent against the All Blacks in 1972, and for East Wales against Australia in 1973.[[baa]] Then on 19 January 1974 they gave him a jersey against Scotland in Cardiff. He was 28 years old, and he had just had his birthday. Wales won 6–0. There was one try in the match, and he scored it. In the same year he was captain of East Wales against Tonga.[[pres,hero,baa]]",
     "Cymerodd Cymru eu hamser. Chwaraeasai i’r tîm dan 25 yn erbyn Ffiji yn 1970.[[pres]] Chwaraeasai i Went yn erbyn y Crysau Duon yn 1972, ac i Ddwyrain Cymru yn erbyn Awstralia yn 1973.[[baa]] Yna ar 19 Ionawr 1974 rhoesant grys iddo yn erbyn yr Alban yng Nghaerdydd. Roedd yn 28 oed, a newydd gael ei ben-blwydd. Enillodd Cymru 6–0. Un cais a fu yn y gêm, ac ef a’i sgoriodd. Yn yr un flwyddyn bu’n gapten ar Ddwyrain Cymru yn erbyn Tonga.[[pres,hero,baa]]"),
    ("!! cob-arms", "!! cob-arms"),
    ("A year later, on 4 January 1975, there was a trial match at the Arms Park, the Probables against the Possibles. The three Pontypool men were in the front row for the Probables, and the Probables won 44–6. So for the match in Paris on 18 January the selectors picked all three of them. No club had ever given Wales its whole front row before. They picked Terry Cobner behind them, and that made four Pontypool forwards out of eight. Wales scored five tries in Paris. Price got one of them, in his first match, from about seventy yards.[[row]] They were champions that year.[[row]]",
     "Flwyddyn yn ddiweddarach, ar 4 Ionawr 1975, bu gêm brawf ar Barc yr Arfau, y Tebygolion yn erbyn y Posibiliadau. Y tri o Bont-y-pŵl oedd rheng flaen y Tebygolion, ac enillodd y Tebygolion 44–6. Felly ar gyfer y gêm ym Mharis ar 18 Ionawr dewisodd y dewiswyr y tri ohonynt. Nid oedd yr un clwb erioed wedi rhoi ei rheng flaen gyfan i Gymru o’r blaen. Dewiswyd Terry Cobner y tu ôl iddynt, a dyna bedwar blaenwr o Bont-y-pŵl allan o wyth. Sgoriodd Cymru bum cais ym Mharis. Cafodd Price un ohonynt, yn ei gêm gyntaf, o ryw ddeg llath a thrigain.[[row]] Hwy oedd y pencampwyr y flwyddyn honno.[[row]]"),
    ("In 1976 they won every match, against England at Twickenham and Scotland in Cardiff and Ireland in Dublin, and last of all against France in Cardiff, by 19–13. That is a Grand Slam.[[lion,cite-seventysix]] In 1978 they did it again.[[lion,cite-seventyeight]] He won two Grand Slams and three Triple Crowns, and all of it in 19 matches.[[pres,retire]]",
     "Yn 1976 enillasant bob gêm, yn erbyn Lloegr yn Twickenham a’r Alban yng Nghaerdydd ac Iwerddon yn Nulyn, ac yn olaf oll yn erbyn Ffrainc yng Nghaerdydd, o 19–13. Camp Lawn yw peth felly.[[lion,cite-seventysix]] Yn 1978 gwnaethant yr un peth eto.[[lion,cite-seventyeight]] Enillodd ddwy Gamp Lawn a thair Coron Driphlyg, a’r cyfan mewn 19 o gemau.[[pres,retire]]"),
    ("-> story-grand-slam-years-1970s.html | The Grand Slam years: Wales in the 1970s", "-> story-grand-slam-years-1970s.html | Blynyddoedd y Gamp Lawn: Cymru yn yr 1970au"),
    ("The captain in 1976 was Mervyn Davies, and that spring illness ended his playing days. Terry Cobner took the team out against Argentina in his place, and Wales won.[[hero]] Then he was hurt, and did not play when the championship began, and Phil Bennett was captain instead.[[hero,espn]]",
     "Mervyn Davies oedd y capten yn 1976, a’r gwanwyn hwnnw rhoddodd salwch ben ar ei ddyddiau chwarae. Terry Cobner a arweiniodd y tîm yn ei le yn erbyn yr Ariannin, ac enillodd Cymru.[[hero]] Yna cafodd anaf, ac ni chwaraeodd pan ddechreuodd y bencampwriaeth, a Phil Bennett fu’n gapten yn lle hynny.[[hero,espn]]"),
    ("-> person-mervyn-davies.html | Mervyn Davies, captain of the 1976 Grand Slam", "-> person-mervyn-davies.html | Mervyn Davies, capten Camp Lawn 1976"),
    ("## It Rained Twice", "## Bu’n Glawio Ddwywaith"),
    ("In the summer of 1977 the Lions went to New Zealand. There were four Pontypool men with them, Faulkner, Windsor, Price and Cobner, and no other club had so many.[[duke]] He scored two tries in the first match, against Wairarapa-Bush, and another against Wellington.[[lion]] But it was a wet winter, the wettest that anyone there could remember.[[tour]] In some weeks, said Peter Wheeler, the English hooker, it only rained twice: once for three days, and then again for four.[[half,espn]]",
     "Yn haf 1977 aeth y Llewod i Seland Newydd. Roedd pedwar o Bont-y-pŵl gyda hwy, Faulkner, Windsor, Price a Cobner, ac nid oedd gan yr un clwb arall gynifer.[[duke]] Sgoriodd ddau gais yn y gêm gyntaf, yn erbyn Wairarapa-Bush, ac un arall yn erbyn Wellington.[[lion]] Ond gaeaf gwlyb oedd hi, y gwlypaf y gallai neb yno ei gofio.[[tour]] Ambell wythnos, meddai Peter Wheeler, bachwr Lloegr, dim ond dwywaith y bu’n glawio: unwaith am dridiau, ac wedyn am bedwar diwrnod.[[half,espn]]"),
    ("New Zealand won the first Test, 16–12. And the Lions had come all that way without a coach for the forwards.[[tour]] So one evening several of the forwards got together in the bar and talked about what was going wrong. What came of it was that Terry Cobner was put in charge of them. He was given a place on the tour committee. Phil Bennett, the captain, called him ‘the unofficial skipper of the side’.[[espn]]",
     "Seland Newydd a enillodd y prawf cyntaf, 16–12. Ac roedd y Llewod wedi dod yr holl ffordd heb hyfforddwr i’r blaenwyr.[[tour]] Felly un noson daeth nifer o’r blaenwyr at ei gilydd yn y bar i drafod beth oedd o’i le. Canlyniad hynny oedd rhoi Terry Cobner yn ofalwr arnynt. Cafodd le ar bwyllgor y daith. Galwodd Phil Bennett, y capten, ef yn gapten answyddogol y tîm.[[espn]]"),
    ("He made a plan, and it was a Pontypool plan. The forwards would win it.[[hero]] Before the second Test, at Christchurch, he spoke to the team. Gordon Brown was in the room, a great Scottish forward who had been with the Lions in 1971 and in 1974, and must have heard a good many speeches. He remembered this one. It was about people in Wales, sitting up in the night beside the wireless.[[alone]]",
     "Lluniodd gynllun, a chynllun Pont-y-pŵl ydoedd. Y blaenwyr fyddai’n ennill y gêm.[[hero]] Cyn yr ail brawf, yn Christchurch, siaradodd â’r tîm. Roedd Gordon Brown yn yr ystafell, blaenwr mawr o’r Alban a fuasai gyda’r Llewod yn 1971 ac yn 1974, a rhaid ei fod wedi clywed llawer araith. Cofiodd hon. Sôn yr oedd hi am bobl yng Nghymru, ar eu traed yn y nos wrth y radio.[[alone]]"),
    ("‘You are not alone,’ Terry Cobner told them, ‘because at three in the morning the lights will be going on in the villages [and] towns of the valleys, and they will be listening on their radios and willing you on, and they will be with you every inch of the way. So remember, when you are out there on that pitch, you are not alone.’[[alone]]",
     "Nid oeddent ar eu pennau eu hunain, meddai Terry Cobner wrthynt, oherwydd am dri o’r gloch y bore byddai’r goleuadau’n cael eu cynnau yn y pentrefi ac yn nhrefi’r cymoedd, a byddai’r bobl yn gwrando ar eu setiau radio ac yn eu cymell ymlaen, a byddent gyda hwy bob modfedd o’r ffordd. Felly cofiwch, meddai, pan fyddwch allan ar y cae yna, nad ydych ar eich pennau eich hunain.[[alone]]"),
    ("J. J. Williams of Llanelli scored the try, and Phil Bennett kicked three penalties. The Lions won 13–9.[[half,alone]] It was at half-time in that match that the photograph was taken.",
     "J. J. Williams o Lanelli a sgoriodd y cais, a chiciodd Phil Bennett dair cic gosb. Enillodd y Llewod 13–9.[[half,alone]] Yn ystod hanner amser y gêm honno y tynnwyd y llun."),
    ("They did not win the series. New Zealand won at Dunedin, and he was injured before the last Test and could not play in it. But the forwards kept on as he had shown them. In that last match the All Blacks at one point put only three men into the scrum, which was the fewest that the law allowed, so as to get away from the Lions’ eight. New Zealand got home by 10–9, in injury time.[[espn,half,tour]] He had played in eleven matches, and three of the Tests, and been captain in three of the others.[[baa]] It was ‘easily’ the greatest pack he ever played with, he says, and helping to make it was one of the best things that he did.[[lion]]",
     "Nid enillasant y gyfres. Seland Newydd a enillodd yn Dunedin, ac anafwyd ef cyn y prawf olaf ac ni allai chwarae ynddo. Ond daliodd y blaenwyr ati fel y dangosodd iddynt. Yn y gêm olaf honno, ar un adeg, dim ond tri dyn a roes y Crysau Duon yn y sgrym, sef y nifer lleiaf a ganiatâi’r gyfraith, er mwyn osgoi wyth y Llewod. O 10–9 yr aeth Seland Newydd â hi, yn yr amser am anafiadau.[[espn,half,tour]] Chwaraesai ef mewn un gêm ar ddeg, a thri o’r profion, a bod yn gapten mewn tair o’r lleill.[[baa]] Hwy oedd y blaenwyr gorau o ddigon iddo chwarae gyda hwy erioed, meddai, ac roedd helpu i’w llunio yn un o’r pethau gorau a wnaeth.[[lion]]"),
    ("In 1978, after the second Grand Slam, Wales went to Australia, and he was the captain. He led them out in Brisbane on 11 June, and that was his nineteenth cap and his last.[[pres,hero]] He went on for a while with Pontypool. He had been fourteen years a player there by the end.[[half,pres]]",
     "Yn 1978, wedi’r ail Gamp Lawn, aeth Cymru i Awstralia, ac ef oedd y capten. Arweiniodd hwy i’r cae yn Brisbane ar 11 Mehefin, a dyna’i bedwerydd cap ar bymtheg a’i olaf.[[pres,hero]] Daliodd ati am dipyn gyda Phont-y-pŵl. Bu’n chwaraewr yno am bedair blynedd ar ddeg erbyn y diwedd.[[half,pres]]"),
    ("## Back to School", "## Yn Ôl i’r Ysgol"),
    ("What he had begun went on after him. By the time Ray Prosser stopped, in 1987, Pontypool had been champions of Wales five times, and had won the merit table seven times, and the Welsh cup in 1983.[[club,pross]] Jeff Squire and Eddie Butler had both come up through that pack, and both were captains of Wales.[[club,cite-squire]] They all learned it in the same park.",
     "Aeth yr hyn a gychwynnodd yn ei flaen ar ei ôl. Erbyn i Ray Prosser roi’r gorau iddi, yn 1987, buasai Pont-y-pŵl yn bencampwyr Cymru bum gwaith, ac wedi ennill y tabl teilyngdod saith gwaith, a chwpan Cymru yn 1983.[[club,pross]] Daethai Jeff Squire ac Eddie Butler ill dau drwy’r blaenwyr hynny, a bu’r ddau’n gapteiniaid Cymru.[[club,cite-squire]] Yn yr un parc y dysgasant i gyd."),
    ("He helped to coach Wales, and in the 1980s he helped to pick the side.[[pres,hero]] Then he went to teach at Oundle School, in England, and a good many people in Wales thought that they had lost him.[[retire]]",
     "Helpodd i hyfforddi Cymru, ac yn yr 1980au helpodd i ddewis y tîm.[[pres,hero]] Yna aeth i ddysgu i Ysgol Oundle, yn Lloegr, a thybiai llawer yng Nghymru eu bod wedi’i golli.[[retire]]"),
    ("In 1996 they got him back. Rugby had just begun to pay its players, and everything was changing, and the Welsh Rugby Union wanted a director of rugby. They had never had one.[[retire]] He began at the bottom again. He gave the coaches a proper training, and set out a path by which a child with a ball might find the way up from a village team to the national one, and drew up the academies, and sent development officers all over Wales.[[retire]] He did it for eight years. ‘I’m fiercely proud of Welsh rugby,’ he said when he left, in 2004, ‘and I’m proud of the contribution I have made to the game that has given me so much in my life.’[[retire]] The chairman, David Pickering, said that it was up there with the greatest in the 123 years of the Union.[[retire]]",
     "Yn 1996 cawsant ef yn ôl. Roedd rygbi newydd ddechrau talu ei chwaraewyr, a phopeth yn newid, ac roedd ar Undeb Rygbi Cymru eisiau cyfarwyddwr rygbi. Ni bu ganddynt un erioed.[[retire]] Dechreuodd o’r gwaelod eto. Rhoddodd hyfforddiant iawn i’r hyfforddwyr, a gosod llwybr i blentyn â phêl gael dringo o dîm pentref i’r tîm cenedlaethol, a llunio’r academïau, ac anfon swyddogion datblygu i bob rhan o Gymru.[[retire]] Gwnaeth hynny am wyth mlynedd. Roedd yn eithriadol falch o rygbi Cymru, meddai wrth ymadael yn 2004, ac yn falch o’i gyfraniad i’r gêm a roddodd gymaint iddo yn ei fywyd.[[retire]] Dywedodd y cadeirydd, David Pickering, fod y cyfraniad hwnnw ymhlith y mwyaf yn 123 o flynyddoedd yr Undeb.[[retire]]"),
    ("He did not stay away very long. That same autumn he was manager of the Wales under-18s. ‘I always felt I could give something back,’ he said, ‘and this age-group is particularly close to my heart.’[[youth]] He was a schoolmaster, after all.",
     "Ni chadwodd draw yn hir iawn. Yr hydref hwnnw roedd yn rheolwr ar dîm Cymru dan 18. Credai erioed y gallai roi rhywbeth yn ôl, meddai, ac roedd yr oedran hwnnw’n agos iawn at ei galon.[[youth]] Athro ysgol ydoedd, wedi’r cyfan."),
    ("In 2023 the clubs of Wales had to choose a president, to follow Gerald Davies. They chose Terry Cobner, and no one stood against him. He was 77. He was the fifty-first president of the Union, and only the ninth who had played for Wales.[[pres,about]]",
     "Yn 2023 roedd yn rhaid i glybiau Cymru ddewis llywydd, i ddilyn Gerald Davies. Dewisasant Terry Cobner, ac ni safodd neb yn ei erbyn. Roedd yn 77 oed. Ef oedd llywydd rhif 51 yr Undeb, a dim ond y nawfed a chwaraeasai dros Gymru.[[pres,about]]"),
    ("-> person-gerald-davies.html | Gerald Davies, wing, writer and president", "-> person-gerald-davies.html | Gerald Davies, asgellwr, awdur a llywydd"),
    ("The trophies of the 1970s are in Pontypool Museum, with the old photographs and the programmes, thousands of things altogether.[[book]] There is a caricature of him in an archive in Carmarthenshire.[[card]] And the pitch is where it was, in the park, with the trees behind it. He was born at the top of the valley and he did his work a little lower down. In Christchurch he told the Lions about the lights going on in the houses. He did not have to make it up. He knew the houses.",
     "Mae tlysau’r 1970au yn Amgueddfa Pont-y-pŵl, gyda’r hen luniau a’r rhaglenni, miloedd o bethau i gyd.[[book]] Mae gwawdlun ohono mewn archif yn sir Gaerfyrddin.[[card]] Ac mae’r cae lle’r oedd, yn y parc, a’r coed y tu ôl iddo. Ar ben y cwm y ganed ef, ac ychydig yn is i lawr y gwnaeth ei waith. Yn Christchurch soniodd wrth y Llewod am y goleuadau’n cael eu cynnau yn y tai. Nid oedd raid iddo ddyfeisio hynny. Roedd yn adnabod y tai."),
]
_GS = "bk-grand-slam-years-1970s-"


def _fix(rows):
    """Own keys and the site's Grand Slam keys stand in one mark: [[lion,cite-seventysix]]."""
    out = []
    for x in rows:
        for mark, key in (("cite-seventysix", _GS + "y1976"), ("cite-seventyeight", _GS + "y1978")):
            x = x.replace("[[lion," + mark + "]]", "[[cite:lr-cob-lion," + key + "]]")
        out.append(x.replace("[[club,cite-squire]]", "[[club,squad]]"))
    return _own(out)


CITES.update([_src("squad", "British & Irish Lions, Ray Prosser", "Y Llewod, Ray Prosser", "Lions and Pontypool legend Ray Prosser dies aged 93", "The British & Irish Lions, 2020", "Y Llewod, 2020",
    "Terry Cobner, Jeff Squire and Eddie Butler, all three of them captains of Wales and Lions.", "Terry Cobner, Jeff Squire ac Eddie Butler, y tri’n gapteiniaid Cymru ac yn Llewod.",
    "https://www.lionsrugby.com/en/news/lions-and-pontypool-legend-ray-prosser-dies-aged-93")])

P_EN = _fix([a for a, b in _T])
P_CY = _fix([b for a, b in _T])

STORY = dict(id="terry-cobner-pontypool-captain", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-pontypool.html", "Pontypool", "Pont-y-pŵl"), ("town-blaenavon.html", "Blaenavon", "Blaenafon"),
         ("story-grand-slam-years-1970s.html", "The Grand Slam years", "Blynyddoedd y Gamp Lawn")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Pontypool had come bottom when Terry Cobner, a schoolteacher from Blaenavon, joined them. He was captain for ten seasons and they became champions of Wales. He won two Grand Slams, and in 1977 he told the Lions in New Zealand that they were not alone.",
  sumCy="Roedd Pont-y-pŵl wedi dod yn olaf pan ymunodd Terry Cobner, athro ysgol o Flaenafon, â hwy. Bu’n gapten am ddeg tymor a daethant yn bencampwyr Cymru. Enillodd ddwy Gamp Lawn, ac yn 1977 dywedodd wrth y Llewod nad oeddent ar eu pennau eu hunain.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"terry-cobner-pontypool-captain": dict(cy_slug="terry-cobner-pontypool-captain", picture="c:Pontypool Park rugby ground.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Welsh Rugby Union", "Terry Cobner, WRU Director of Rugby, retires", "July 2004",
       "His own words on eight years of work.", "Ei eiriau ei hun am wyth mlynedd o waith.", _WR),
      (_O, "Welsh Rugby Union", "Welsh rugby mourns the loss of Pontypool legend Ray Prosser", "November 2020",
       "The coach on his captain.", "Yr hyfforddwr ar ei gapten.", _PR),
      (_O, "The British & Irish Lions", "On this day: JJ Williams score paves the way for 1977 Lions’ win in Christchurch", "Lions website",
       "The words that he spoke at Christchurch.", "Y geiriau a lefarodd yn Christchurch.", _LJ),
      (_O, "Welsh Rugby Union", "About Terry Cobner", "October 2023",
       "His life, on his election as president.", "Ei fywyd, adeg ei ethol yn llywydd.", _WP),
      (_W, "Huw Richards", "Injuries, intolerable hope and the 1977 Lions tour of New Zealand", "ESPN, 2017",
       "The tour, match by match.", "Y daith, gêm wrth gêm.", _ES),
      (_W, "The Rugby Paper", "Hard-man Terry lays down the law to Lions", "The Rugby Paper",
       "The photograph and its story.", "Y llun a’i hanes.", _RP),
      (_W, "Barbarian F.C.", "Terence John Cobner", "Barbarian F.C.",
       "His matches against the touring sides.", "Ei gemau yn erbyn y timau ar daith.", _BA),
      (_B, "Nick Bishop and Alun Carter", "The Good, the Bad and the Ugly: The Rise and Fall of Pontypool RFC", "Mainstream, 2013",
       "The history of the club, with his help.", "Hanes y clwb, gyda’i gymorth ef.", None),
    ])}
