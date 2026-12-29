"""Geraint Watkins of Abertridwr, rock and roll pianist: a long read (story-geraint-watkins-pianist.html,
/en/long-reads/geraint-watkins-pianist, /cy/erthyglau/geraint-watkins-pianydd). For 5 February 2027.

He is living: only his public work is used, and what he has said about music in published interviews. Left out on purpose: his family,
money, drinking stories from the podcast, and the illness of a band mate beyond the year of his death.
Every source cited here was opened and read; no Wikipedia. Not opened, so not used: Elmore Magazine, Exclaim, MusicBrainz and 64 Parishes (refused).
Birthday: the page says February 1951 only. The full date was found only on a page that copies Wikipedia. "February 1951" and Abertridwr in
Rockabillyville, 1951 and Abertridwr in Americana UK, Abertridwr in Maxazine. (Swansea is given as his birthplace only on Wikipedia and its copies.)
First album: 1979 in the label's notes and the 2018 interview; 1977 and 1978 are also printed. The page follows the label.
The podcast transcript is made by machine and mishears names; it is paraphrased, not quoted.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gwa-")
_OGL = ("OGL v1.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/")

_AM = "https://americana-uk.com/?p=93224"
_RU = "https://americana-uk.com/?p=39791"
_KEY = "https://lastmusic.co.uk/artists/geraint-watkins"
_ROB = "https://lastmusic.co.uk/albums/rush-of-blood"
_NEWS = "https://lastmusic.co.uk/labelnews/geraint-watkins"
_POD = "https://www.buzzsprout.com/605989/8674328-geraint-watkins-talks-balham-alligators-with-malcolm-mills"
_JL = "https://justlistentothis.co.uk/interviews/geraint-watkins-keys-to-the-highway/"
_RBV = "http://rockabillyville.blogspot.com/2009/01/geraint-watkins-celtic-cajun.html"
_NAT = "https://nation.cymru/feature/iconic-welsh-album-celebrates-50th-anniversary-with-special-re-release/"
_MCR = "https://www.the-paulmccartney-project.com/album/run-devil-run/"
_ERI = "https://whereseric.com/tour/1985-66/"
_SHA = "https://tims.blackcat.nl/messages/shakin_stevens.htm"
_BED = "https://wegottickets.com/event/519128"
_FOL = "https://folking.com/tag/aide-memoire/"
_LTW = "https://louderthanwar.com/nick-lowe-the-road-to-the-brentford-trilogy-and-beyond/"
_SHE = "https://shepherdexpress.com/music/concert-reviews/nick-lowe-w-geraint-watkins-pabst-theater"
_GC = "https://garthcartwright.substack.com/p/back-to-the-old-school-pub-r-and"
_MAX = "https://maxazine.nl/2023/04/12/geraint-watkins-aide-memoire"
_FES = "https://www.festivalinfo.nl/recensie/12751/Aide-Memoire/Geraint-Watkins/"
_NPS = "https://www.nps.gov/jela/learn/historyculture/from-acadian-to-cajun.htm"
_MOON = "https://tickets.halfmoon.co.uk/events/fb12b6d8-fb6d-48c6-8b33-475d27ed3c85"
_ANN = "https://www.annarbor.com/entertainment/nick-lowe-review"
_GEN = "https://www.genuki.org.uk/big/wal/GLA/Eglwysilan/Abertridwr"

FIGS = {
    "gwa-garden": fig("The Welsh National and Universal Mining Memorial Garden, from High St, Senghenydd - geograph.org.uk - 5560704.jpg", "John Lord", SA2,
        "The mining memorial garden at Senghenydd, the next village to Abertridwr in the Aber Valley",
        "Yr ardd goffa lofaol yn Senghennydd, y pentref nesaf at Abertridwr yng Nghwm Aber", 1280, 960),
    "gwa-caerphilly": fig("Caerphilly aerial.jpg", "Cadw", _OGL,
        "Caerphilly from the air, with its castle and lakes. Geraint Watkins bought his first LP in the town",
        "Caerffili o’r awyr, gyda’r castell a’i lynnoedd. Yn y dref hon y prynodd Geraint Watkins ei record hir gyntaf", 1280, 823),
}

CITES = dict([
    _src("amer", "Americana UK, The Balham Alligators", "Americana UK, The Balham Alligators", "Whatever Happened to… The Balham Alligators", "Rick Bayles, Americana UK", "Rick Bayles, Americana UK",
         "Born at Abertridwr in 1951; the night at the Hare and Hounds, the £400, the records and the two lives of the band.",
         "Ganed yn Abertridwr yn 1951; y noson yn yr Hare and Hounds, y £400, y recordiau a dau fywyd y band.", _AM),
    _src("blood", "Americana UK, Rush of Blood", "Americana UK, Rush of Blood", "Geraint Watkins “Rush of Blood”", "Dave Clarke, Americana UK, 2019", "Dave Clarke, Americana UK, 2019",
         "The album song by song, with the line about Tiger Bay.", "Yr albwm gân wrth gân, gyda’r llinell am Tiger Bay.", _RU),
    _src("key", "The Last Music Company, Key Man", "The Last Music Company, Key Man", "Geraint Watkins: Key Man", "The Last Music Company, his record label", "The Last Music Company, ei label recordiau",
         "Portsmouth, Gary Rickard, Red Beans and Rice, Balham, and the Mosquitoes as of 2026.",
         "Portsmouth, Gary Rickard, Red Beans and Rice, Balham, a’r Mosquitoes fel y maent yn 2026.", _KEY),
    _src("rob", "The Last Music Company, Rush of Blood", "The Last Music Company, Rush of Blood", "Rush of Blood", "The Last Music Company, album page", "The Last Music Company, tudalen yr albwm",
         "What Bob Dylan and Nick Lowe have said of him.", "Yr hyn a ddywedodd Bob Dylan a Nick Lowe amdano.", _ROB),
    _src("news", "Malcolm Mills, 2021", "Malcolm Mills, 2021", "Geraint Watkins", "Malcolm Mills, The Last Music Company, 26 February 2021", "Malcolm Mills, The Last Music Company, 26 Chwefror 2021",
         "The convertible, Secret Love and the Welsh Nightingale.", "Y car to agored, Secret Love a’r Eos Gymreig.", _NEWS),
    _src("pod", "The Last Music Podcast, 2021", "The Last Music Podcast, 2021", "Geraint Watkins Talks Balham Alligators with Malcolm Mills", "The Last Music Podcast, 11 June 2021, with a transcript", "The Last Music Podcast, 11 Mehefin 2021, gyda thrawsgrifiad",
         "His own account of Cardiff, London, the Be Stiff tour and the Alligators.", "Ei hanes ganddo ef ei hun: Caerdydd, Llundain, taith Be Stiff a’r Alligators.", _POD),
    _src("jl", "Just Listen To This, 2018", "Just Listen To This, 2018", "Geraint Watkins: Keys to the Highway", "Interview with Pete Sargeant, 27 November 2018", "Cyfweliad â Pete Sargeant, 27 Tachwedd 2018",
         "The first LP, Ray Charles, Fats Domino, Top of the Pops and the organ on the radio.", "Y record hir gyntaf, Ray Charles, Fats Domino, Top of the Pops a’r organ ar y radio.", _JL),
    _src("rbv", "Rockabillyville, 2009", "Rockabillyville, 2009", "Geraint Watkins: The Celtic Cajun", "Rockabillyville, 23 January 2009", "Rockabillyville, 23 Ionawr 2009",
         "His full name, the month of his birth, the Welsh-language bands, and a list of records to look for.", "Ei enw’n llawn, mis ei eni, y bandiau Cymraeg, a rhestr o recordiau i chwilio amdanynt.", _RBV),
    _src("jarman", "Nation.Cymru, 2026", "Nation.Cymru, 2026", "Iconic Welsh album celebrates 50th anniversary with special re-release", "Nation.Cymru, 2026", "Nation.Cymru, 2026",
         "The making of Gobaith Mawr y Ganrif and who played on it.", "Gwneud Gobaith Mawr y Ganrif a phwy oedd yn chwarae arno.", _NAT),
    _src("run", "The Paul McCartney Project, Run Devil Run", "The Paul McCartney Project, Run Devil Run", "Run Devil Run", "The Paul McCartney Project", "The Paul McCartney Project",
         "The players and the dates of every session.", "Y chwaraewyr a dyddiadau pob sesiwn.", _MCR),
    _src("perkins", "Where’s Eric!, 21 October 1985", "Where’s Eric!, 21 Hydref 1985", "Eric Clapton with Carl Perkins, Others, Limehouse Television Studios, London", "Where’s Eric!, concert record", "Where’s Eric!, cofnod cyngerdd",
         "Everybody who played at the filming.", "Pawb a oedd yn chwarae yn y ffilmio.", _ERI),
    _src("shaky", "This Is My Story, Shakin’ Stevens", "This Is My Story, Shakin’ Stevens", "Shakin’ Stevens", "Dik de Heer, This Is My Story, May 2014", "Dik de Heer, This Is My Story, Mai 2014",
         "The musicians on the records and how high they went.", "Y cerddorion ar y recordiau a pha mor uchel yr aethant.", _SHA),
    _src("bed", "The Bedford, Balham, 2021", "The Bedford, Balham, 2021", "Geraint Watkins and His Band", "Concert notes, The Bedford, Balham, 14 November 2021", "Nodiadau cyngerdd, The Bedford, Balham, 14 Tachwedd 2021",
         "The first album in 1979, and the long list of those he has played with.", "Yr albwm cyntaf yn 1979, a’r rhestr hir o’r rhai y bu’n chwarae gyda hwy.", _BED),
    _src("folk", "Folking.com, Aide-mémoire", "Folking.com, Aide-mémoire", "Aide-mémoire", "Album review, Folking.com, 2023", "Adolygiad albwm, Folking.com, 2023",
         "Forty-one songs from 1977 to 2019, album by album.", "Pedwar deg un o ganeuon o 1977 hyd 2019, albwm wrth albwm.", _FOL),
    _src("ltw", "Louder Than War, Nick Lowe", "Louder Than War, Nick Lowe", "Nick Lowe: The Road to the Brentford Trilogy and Beyond", "Louder Than War", "Louder Than War",
         "Nick Lowe’s piano player for twenty years, and the concert in Bilbao.", "Pianydd Nick Lowe am ugain mlynedd, a’r cyngerdd yn Bilbao.", _LTW),
    _src("milw", "Shepherd Express, Milwaukee", "Shepherd Express, Milwaukee", "Nick Lowe w/ Geraint Watkins @ The Pabst Theater", "Concert review, Shepherd Express", "Adolygiad cyngerdd, Shepherd Express",
         "The encore for the opening act, and the wave of the hand.", "Yr encôr i’r act agoriadol, a’r arwydd â’r llaw.", _SHE),
    _src("ivy", "Garth Cartwright, 2026", "Garth Cartwright, 2026", "Back to the Old School: Pub R&B", "Garth Cartwright, Yakety Yak, 14 October 2026", "Garth Cartwright, Yakety Yak, 14 Hydref 2026",
         "The night with Little George Sueref at the Ivy House.", "Y noson gyda Little George Sueref yn yr Ivy House.", _GC),
    _src("moon", "Half Moon, Putney, 2023", "Half Moon, Putney, 2023", "Geraint Watkins & The Mosquitos", "Concert notes, Half Moon, Putney, 10 May 2023", "Nodiadau cyngerdd, Half Moon, Putney, 10 Mai 2023",
         "Back on the stage in Putney with his own band.", "Yn ôl ar y llwyfan yn Putney gyda’i fand ei hun.", _MOON),
    _src("annarbor", "Nick Lowe at the Ark, Ann Arbor", "Nick Lowe yn yr Ark, Ann Arbor", "Nick Lowe strikes a chord with eclectic performance at The Ark", "Concert review and readers’ letters, AnnArbor.com", "Adolygiad cyngerdd a llythyrau darllenwyr, AnnArbor.com",
         "The opening set, and a listener who wanted more of it.", "Y set agoriadol, a gwrandawr a oedd am gael mwy ohoni.", _ANN),
    _src("maxa", "Maxazine, 2023", "Maxazine, 2023", "Geraint Watkins: Aide-mémoire", "Eric Campfens, Maxazine, 12 April 2023 (in Dutch)", "Eric Campfens, Maxazine, 12 Ebrill 2023 (yn Iseldireg)",
         "Born in Abertridwr; more than fifty years of work.", "Ganed yn Abertridwr; dros hanner can mlynedd o waith.", _MAX),
    _src("fest", "Festivalinfo, 2023", "Festivalinfo, 2023", "Geraint Watkins: Aide-Memoire", "Karst Jaarsma, Festivalinfo (in Dutch)", "Karst Jaarsma, Festivalinfo (yn Iseldireg)",
         "The song Heaven Only Knows.", "Y gân Heaven Only Knows.", _FES),
    _src("cajun", "US National Park Service", "Gwasanaeth Parciau Cenedlaethol UDA", "From Acadian to Cajun", "Jean Lafitte National Historical Park and Preserve", "Parc Hanesyddol Cenedlaethol Jean Lafitte",
         "How the French of Acadia came to Louisiana.", "Sut y daeth Ffrancwyr Acadia i Louisiana.", _NPS),
    _src("genuki", "GENUKI, Abertridwr", "GENUKI, Abertridwr", "Abertridwr in the Parish of Eglwysilan", "GENUKI", "GENUKI",
         "The Workmen’s Institute and its library.", "Sefydliad y Gweithwyr a’i lyfrgell.", _GEN),
])

TITLE = "Geraint Watkins: Abertridwr’s Piano Man, Praised by Bob Dylan"
TITLE_CY = "Geraint Watkins: Pianydd Abertridwr a Blesiodd Bob Dylan"

P_EN = _own([
    "Bob Dylan used to have a radio programme, Theme Time Radio Hour. He played whatever he liked on it, and twice he played a record by a man from the Aber Valley. ‘Geraint Watkins,’ he told his listeners, ‘is my favourite English piano player.’[[rob]]",
    "It was high praise, and one word of it was wrong. Geraint Watkins comes from Abertridwr.[[amer,maxa]]",
    "Many people who do not know the name have heard the piano. He is on Shakin’ Stevens’s number ones, on a rock and roll album by Paul McCartney, and on the records and the stages of Nick Lowe, Van Morrison, Dave Edmunds and Bill Wyman.[[jl,run,key]] In between he has sung his own songs, led a Cajun band that filled the pubs of London, and gone on playing in pubs himself.[[folk,amer,ivy]]",
    "|| Who | Geraint Watkins, pianist, organist, accordionist, singer and songwriter",
    "|| Born | February 1951, Abertridwr",
    "|| Bands | Red Beans and Rice, Juice on the Loose, the Balham Alligators, the Mosquitoes",
    "|| Played with | Shakin’ Stevens, Dave Edmunds, Nick Lowe, Van Morrison, Paul McCartney, Carl Perkins",
    "|| His own albums | From Geraint Watkins and the Dominators (1979) to Rush of Blood (2019)",
    "## A Village with a Hall",
    "Geraint Meurig Vaughan Watkins was born in February 1951.[[rbv]] Abertridwr is a pit village near Caerphilly, close under Senghenydd at the top end of the Aber Valley. A heritage trail of six miles goes round the two places now, past the rows of terraced houses and the churchyard of St Ilan, where many of the Senghenydd miners lie.[[cite:g22-aber-trail]]",
    "!! gwa-garden",
    "-> town-senghenydd.html | Senghenydd, the next village up the valley",
    "The colliers of Abertridwr had made a place of their own for books and company. It was the Windsor Colliery Workmen’s Institute, Library and Hall, and the library in it was begun in 1911.[[genuki]]",
    "The first LP he ever bought was Please Please Me, by the Beatles, and he bought it in Caerphilly. All the tracks on it are favourites, he says.[[jl]]",
    "!! gwa-caerphilly",
    "Then there was Ray Charles. Asked for the best piano opening on any record, Watkins chose Mess Around. When he first heard it, he says, ‘it knocked my socks off and still does’.[[jl]] He has the same regard for Fats Domino. Asked by an interviewer which of Domino’s records people ought to hear, he answered: ‘Any one. All great.’[[jl]]",
    "You can still hear Domino in him. When he plays Johnny B. Goode, by Chuck Berry, the piano goes along in that rhythm.[[fest]] He has been making music for a living for more than fifty years.[[maxa]]",
    "## The Great Hope of the Century",
    "He left Wales to go to art college in Portsmouth. The friend he made there was Gary Rickard, who played the guitar. When college was over Rickard was in Cardiff, and Watkins came back to join him.[[key,pod]]",
    "In the early 1970s he played in Welsh-language bands.[[rbv]] And in 1976 he was called in as a guest on a record that is still talked of. Geraint Jarman, poet and singer, was making his first album for the Sain label. It was called Gobaith Mawr y Ganrif, the great hope of the century, and it was recorded in two days at the Stacey Road studio in Cardiff and mixed in ten hours.[[jarman]]",
    "Tich Gwilym played the electric guitar. Bethan Miles played the violin and the viola, and Geraint Watkins the piano and the accordion. There was rock on that record, and reggae, and songs of the streets of a modern city, and nobody had put those together in Cymraeg before.[[jarman]] Sain brought it out again in 2026, on vinyl, for its fiftieth birthday.[[jarman]]",
    "His other work was with Tommy Riley, whom he has called the rock and roll guru of Cardiff.[[pod]] Riley’s band was Red Beans and Rice, and it was one of the hottest in the city. They used to go up to London to play in the pubs, and people there liked them very much.[[key]] Before long Watkins was living in London himself, in Balham.[[key]]",
    "## In at the Pub Door",
    "The pubs of London had a music of their own in the 1970s. It was called pub rock, and it was a return to plain things, by players who were tired of long and solemn records.[[key]] Watkins joined a band called Juice on the Loose. Another pianist, Diz Watson, was in it already, so he played the accordion.[[pod]]",
    "In 1978 Stiff Records sent its singers round the country together on a tour called Be Stiff Route 78. Watkins went as pianist to Micky Jupp. Lene Lovich and Wreckless Eric were on the same bill.[[key,pod]]",
    "He got a record of his own out of it soon afterwards. Geraint Watkins and the Dominators came out in 1979 on the Vertigo label. Andy Fairweather Low was the producer.[[bed,key]]",
    "## Green Door",
    "Stuart Colman played the bass, produced records, and had a radio programme called It’s Rock ’n’ Roll. Watkins had made a session for it.[[rbv]] Colman was now making records with a singer from Ely, in Cardiff. This was Michael Barratt, who went by the name of Shakin’ Stevens, and Watkins became the pianist.[[shaky,key]]",
    "This Ole House came out in 1981 and went to the top of the charts. Green Door did the same.[[shaky]] The piano on both is Geraint Watkins.[[jl]] Then came Oh Julie, another number one, and one writer has called it almost a Cajun record, thanks to his accordion.[[shaky,rbv]] So Cardiff and the Aber Valley went to number one together three times in two years.[[shaky,jl,rbv]]",
    "He went on Top of the Pops once with the singer. After that, he says, ‘they decided he looked better on his own!’[[jl]]",
    "-> person-shakin-stevens.html | Shakin’ Stevens, the singer from Ely",
    "Dave Edmunds was another Welshman with a love of the old records, and there were not many that he produced without calling on Watkins. When Edmunds was producing the Fabulous Thunderbirds he had him flown out to Texas to play on it.[[rbv]]",
    "On 21 October 1985 Edmunds was musical director at a television studio at Limehouse in London. Carl Perkins was the man they had come to play with, and round him were George Harrison, Ringo Starr and Eric Clapton. The man at the piano was Geraint Watkins. Blue Suede Shoes was one of the encores.[[perkins]] There were guitars on every side, about ten of them, and one admirer has pointed out that you can still hear the piano rolling along in the middle.[[rbv]]",
    "## The Balham Alligators",
    "Diz Watson had a band of his own by then, Diz and the Doormen, with a regular night at the Hare and Hounds in Islington. One night in 1983 he could not come, and he asked Watkins to sit in for him. The bass player was a stand-in too, a man called Robin McKidd. They put a couple of Cajun songs in, and the room liked them.[[amer]]",
    "Cajun is the music of the French country people of Louisiana. Their forefathers had been farmers in Acadia, which is now Nova Scotia. In 1755 the British turned them out of their homes and put them on ships. Some of them found their way at last to the bayous west of New Orleans. Their French changed there, and so did their music and their food, but they have held on to all three.[[cajun]]",
    "You need a fiddle for it, and an accordion, and a guitar. McKidd had begun to learn the fiddle. Watkins had the accordion.[[amer]] There was another good thing about an accordion. He could take it to work on the bus.[[pod]]",
    "Over a drink at the bar they agreed to start a band.[[amer]] Gary Rickard, his friend from Portsmouth, came in on guitar, with Arthur Kitchener on bass and Kieran O’Connor on drums, and they called themselves the Balham Alligators.[[amer,key]]",
    "Their first record was paid for by Mrs Thatcher’s Government, which was giving small grants to people out of work to help them to set up in business. Kitchener got one, of £400, and the business that he set up was a record company, with one record. They pressed five hundred copies and sold them wherever they played.[[amer,pod]] The first album was recorded with the crowd roaring at the Half Moon in Putney.[[amer,pod]] Watkins was back on that stage, with a band of his own, in May 2023.[[moon]]",
    "They filled the pubs of London.[[amer]] They played at folk festivals as well, because a band with a fiddle and an accordion could be called a folk band, and they were loud enough to finish off a Saturday night.[[pod]] Nobody ever quite knew what would happen. The players would argue on the stage about which song came next.[[amer]] ‘On a good night we were unbeatable, we’d pull the house down,’ says Watkins. ‘On a bad night we’d be utterly terrible. There didn’t seem to be anything in-between.’[[amer]]",
    "Kieran O’Connor died in 1991, and the band stopped.[[amer]] But people would not leave off asking for it. After four years it began again, with a new bass player and a new drummer, and made two more albums, Gateway to the South and Cajun Dance Party.[[amer]] There were five in all.[[pod]] The best Cajun band that Britain has had, one critic has called them.[[amer]]",
    "## Nick Lowe’s Piano Player",
    "Nick Lowe had made his name with punk and new wave. In the 1990s he turned to slower and gentler songs, and looked for musicians who understood them. Watkins became his piano player, and still was twenty years later.[[ltw]]",
    "He played the organ on those records too. Watkins had the radio on one day when a record began with an organ. What a great sound, he thought, and why could he never get a sound like that? ‘Of course it was me,’ he said. ‘It was a Nick Lowe record.’[[jl]]",
    "When they toured, Watkins often went on first by himself. He did it at Bilbao, in the Basque Country, and in cities in America.[[ltw,milw,annarbor]] In Milwaukee he sat down alone at the piano, in the manner of Fats Domino, and sang his own songs. The audience called him back for an encore, a thing that does not often happen to the one who goes on first. When he spoke between the songs, wrote the reviewer, they found that he was very Welsh indeed. Later in the evening, when they clapped his solos, he would wave them away with his hand.[[milw]] At Ann Arbor in Michigan one of the audience wrote that it would have been no great matter if the star had stayed at home, so long as it meant more of Geraint.[[annarbor]]",
    "Nick Lowe has tried to describe what he does. He called him ‘the missing link’ between Paolo Conte, the Italian singer at the piano, and Howlin’ Wolf, the singer of the blues.[[rob]]",
    "-> story-terry-williams-drummer.html | Terry Williams, the Swansea drummer who played with Lowe and Edmunds",
    "## Studio Two, Abbey Road",
    "In March 1999 Paul McCartney wanted to play the songs that he had loved as a boy. He booked a studio at Abbey Road, and asked for players he could rely on, who would take things easily. David Gilmour of Pink Floyd came to play the guitar. Pete Wingfield and Geraint Watkins came for the piano.[[run]]",
    "The Welshman is on three of the songs. He played on Lonesome Town on 3 March, on All Shook Up on 4 May and on Try Not to Cry on the day after.[[run]] The album is called Run Devil Run, and it came out that October.[[run]] So the boy who had bought Please Please Me at Caerphilly played with the man who sang on it.",
    "The list goes on: Van Morrison, Bill Wyman’s Rhythm Kings, Tom Jones, Mark Knopfler, Rory Gallagher, Dr Feelgood, the Stray Cats, Roger Daltrey, Status Quo.[[key,ivy]] Once he shared a dressing room with Professor Longhair, the great pianist of New Orleans, and was too much in awe of him to say a word.[[jl]]",
    "## Where to Hear Him",
    "One lover of the old rock and roll has made a list of the records to look for. On Dave Edmunds’s Run Rudolph Run, it says, Watkins is to Edmunds what Johnnie Johnson was to Chuck Berry. On Both Wheels Left the Ground, by the Welsh band Crazy Cavan and the Rhythm Rockers, he pounds the piano like Jerry Lee Lewis. He is there on Look at That Cadillac by the Stray Cats, and with Willie and the Poor Boys he does the singing himself, on Saturday Night.[[rbv]] He has even recorded with Normaal, a band from the Netherlands.[[maxa]]",
    "## Songs of His Own",
    "All this time he was writing. Watkins Bold as Love came out in 1997, with Nick Lowe on bass. Then there were Dial W for Watkins, In a Bad Mood, Moustique and Rush of Blood. They go from swing to ska and from New Orleans to the Beach Boys, and nearly all the songs are his.[[folk,maxa]] ‘They’re all romantic and all lively,’ he says of them. ‘I don’t know why.’[[jl]]",
    "Malcolm Mills, who puts out his records, remembers driving about London in an old convertible with the Alligators’ version of Secret Love turned up as loud as it would go. He and his friend had a name for the singer. They called him the Welsh Nightingale, a bird not commonly seen, but easily known by its song.[[news]]",
    "Rush of Blood was made in 2019 with Simon Ratcliffe of the dance group Basement Jaxx.[[rob]] There are happy days on Tiger Bay in one of the songs.[[blood]] Another, Heaven Only Knows, is about dementia, and it has been played more than a million times.[[fest,folk]]",
    "In 2023 forty-one tracks from his career were gathered on two discs under the name of Aide-mémoire, a thing to help you remember. Most were songs he had written himself.[[folk,maxa]]",
    "## Whatever Key You Want",
    "One night in October 2026 a writer called Garth Cartwright got on his bicycle and went to the Ivy House at Nunhead in south London. It is a pub that belongs to the people of the district, who bought it to save it from being turned into flats. There were six musicians on the stage that night, and the two who led them were Welsh.[[ivy]]",
    "Little George Sueref, who was born in Cardiff, had his harmonica. Geraint Watkins had his accordion. Cartwright had never seen the two of them on a stage together before. Near the start Watkins asked: ‘What key?’ ‘Whatever key you want,’ said George. They finished with You Never Can Tell, by Chuck Berry, and all ages were there.[[ivy]]",
    "That is his band now, the Mosquitoes, and he sings with it, and plays the keyboards and the accordion.[[key]] He was seventy-five that year. He has stood behind a good many famous people, and when they clapped him he waved it away. But there was a village in the Aber Valley with a hall and a library, and an LP bought in Caerphilly, and a record by Ray Charles. Bob Dylan knew a good piano player when he heard one. He had only got the country wrong.",
])

P_CY = _own([
    "Bu gan Bob Dylan raglen radio, Theme Time Radio Hour. Chwaraeai beth bynnag a fynnai arni, a dwywaith chwaraeodd record gan ddyn o Gwm Aber. Geraint Watkins, meddai wrth ei wrandawyr, oedd ei hoff bianydd ‘Seisnig’.[[rob]]",
    "Canmoliaeth uchel oedd hon, ac roedd un gair ohoni’n anghywir. O Abertridwr y daw Geraint Watkins.[[amer,maxa]]",
    "Mae llawer nad ydynt yn gwybod yr enw wedi clywed y piano. Mae ar recordiau rhif un Shakin’ Stevens, ar albwm roc a rôl gan Paul McCartney, ac ar recordiau a llwyfannau Nick Lowe, Van Morrison, Dave Edmunds a Bill Wyman.[[jl,run,key]] Rhwng y rheini canodd ei ganeuon ei hun, arweiniodd fand Cajun a lanwai dafarnau Llundain, a daliodd yntau i chwarae mewn tafarnau.[[folk,amer,ivy]]",
    "|| Pwy | Geraint Watkins, pianydd, organydd, acordionydd, canwr a chyfansoddwr caneuon",
    "|| Ganed | Chwefror 1951, Abertridwr",
    "|| Bandiau | Red Beans and Rice, Juice on the Loose, y Balham Alligators, y Mosquitoes",
    "|| Bu’n chwarae gyda | Shakin’ Stevens, Dave Edmunds, Nick Lowe, Van Morrison, Paul McCartney, Carl Perkins",
    "|| Ei albymau ei hun | O Geraint Watkins and the Dominators (1979) hyd Rush of Blood (2019)",
    "## Pentref â Neuadd",
    "Ganed Geraint Meurig Vaughan Watkins ym mis Chwefror 1951.[[rbv]] Pentref glofaol ger Caerffili yw Abertridwr, yn ymyl Senghennydd ym mhen uchaf Cwm Aber. Mae llwybr treftadaeth chwe milltir yn mynd o gwmpas y ddau le erbyn hyn, heibio i’r rhesi o dai teras a mynwent Sant Ilan, lle mae llawer o lowyr Senghennydd yn gorwedd.[[cite:g22-aber-trail]]",
    "!! gwa-garden",
    "-> town-senghenydd.html | Senghennydd, y pentref nesaf i fyny’r cwm",
    "Roedd glowyr Abertridwr wedi gwneud lle iddynt eu hunain at lyfrau a chwmni. Sefydliad, Llyfrgell a Neuadd Gweithwyr Glofa Windsor oedd hwnnw, ac yn 1911 y dechreuwyd y llyfrgell ynddo.[[genuki]]",
    "Y record hir gyntaf iddo ei phrynu erioed oedd Please Please Me, gan y Beatles, ac yng Nghaerffili y prynodd hi. Mae pob trac arni’n ffefryn, meddai.[[jl]]",
    "!! gwa-caerphilly",
    "Yna dyna Ray Charles. Pan ofynnwyd iddo am yr agoriad gorau ar y piano ar unrhyw record, dewisodd Watkins Mess Around. Fe’i syfrdanwyd pan glywodd hi gyntaf, meddai, ac felly y mae o hyd.[[jl]] Mae ganddo’r un parch at Fats Domino. Pan ofynnodd holwr iddo pa un o recordiau Domino y dylai pobl ei chlywed, atebodd fod unrhyw un yn gwneud y tro, gan eu bod i gyd yn wych.[[jl]]",
    "Mae Domino i’w glywed ynddo o hyd. Pan fydd yn chwarae Johnny B. Goode, gan Chuck Berry, yn y rhythm hwnnw yr â’r piano.[[fest]] Bu’n ennill ei fywoliaeth drwy gerddoriaeth am dros hanner can mlynedd.[[maxa]]",
    "## Gobaith Mawr y Ganrif",
    "Gadawodd Gymru i fynd i goleg celf yn Portsmouth. Y ffrind a wnaeth yno oedd Gary Rickard, a ganai’r gitâr. Wedi dyddiau coleg roedd Rickard yng Nghaerdydd, a daeth Watkins yn ôl i ymuno ag ef.[[key,pod]]",
    "Yn y 1970au cynnar bu’n chwarae mewn bandiau Cymraeg.[[rbv]] Ac yn 1976 galwyd arno’n westai ar record y mae sôn amdani o hyd. Roedd Geraint Jarman, bardd a chanwr, yn gwneud ei albwm cyntaf i label Sain. Gobaith Mawr y Ganrif oedd ei enw, a recordiwyd ef mewn deuddydd yn stiwdio Stacey Road yng Nghaerdydd a’i gymysgu mewn deng awr.[[jarman]]",
    "Tich Gwilym oedd ar y gitâr drydan. Canai Bethan Miles y ffidil a’r fiola, a Geraint Watkins y piano a’r acordion. Roedd roc ar y record honno, a reggae, a chaneuon am strydoedd dinas fodern, ac nid oedd neb wedi rhoi’r rheini at ei gilydd yn Gymraeg o’r blaen.[[jarman]] Daeth Sain â hi allan eto yn 2026, ar feinyl, i ddathlu’r hanner cant.[[jarman]]",
    "Gyda Tommy Riley yr oedd ei waith arall, gŵr y mae wedi ei alw’n guru roc a rôl Caerdydd.[[pod]] Red Beans and Rice oedd enw band Riley, ac roedd yn un o’r rhai poethaf yn y ddinas. Aent i fyny i Lundain i chwarae yn y tafarnau, ac roedd pobl yno’n hoff iawn ohonynt.[[key]] Cyn hir roedd Watkins ei hun yn byw yn Llundain, yn Balham.[[key]]",
    "## I Mewn drwy Ddrws y Dafarn",
    "Yn y 1970au roedd gan dafarnau Llundain eu cerddoriaeth eu hunain. Pub rock y’i gelwid, ac yn ôl at bethau plaen yr âi, gan chwaraewyr a oedd wedi blino ar recordiau hir a difrifol.[[key]] Ymunodd Watkins â band o’r enw Juice on the Loose. Roedd pianydd arall ynddo’n barod, Diz Watson, felly’r acordion a ganai yntau.[[pod]]",
    "Yn 1978 anfonodd Stiff Records ei gantorion o gwmpas y wlad gyda’i gilydd ar daith o’r enw Be Stiff Route 78. Aeth Watkins yn bianydd i Micky Jupp. Roedd Lene Lovich a Wreckless Eric ar yr un daith.[[key,pod]]",
    "Cafodd record o’i eiddo’i hun yn fuan wedyn. Yn 1979 y daeth Geraint Watkins and the Dominators allan ar label Vertigo. Andy Fairweather Low oedd y cynhyrchydd.[[bed,key]]",
    "## Green Door",
    "Chwaraeai Stuart Colman y bas, cynhyrchai recordiau, ac roedd ganddo raglen radio o’r enw It’s Rock ’n’ Roll. Roedd Watkins wedi gwneud sesiwn iddi.[[rbv]] Yn awr roedd Colman yn gwneud recordiau gyda chanwr o Drelái, yng Nghaerdydd. Michael Barratt oedd hwn, a adwaenid wrth yr enw Shakin’ Stevens, a daeth Watkins yn bianydd iddynt.[[shaky,key]]",
    "Daeth This Ole House allan yn 1981 a mynd i ben y siartiau. Felly hefyd Green Door.[[shaky]] Geraint Watkins sydd ar y piano ar y ddwy.[[jl]] Yna daeth Oh Julie, rhif un arall, a galwodd un awdur hi bron yn record Cajun, diolch i’w acordion ef.[[shaky,rbv]] Felly aeth Caerdydd a Chwm Aber i rif un gyda’i gilydd dair gwaith mewn dwy flynedd.[[shaky,jl,rbv]]",
    "Bu ar Top of the Pops unwaith gyda’r canwr. Wedi hynny, meddai, penderfynwyd bod hwnnw’n edrych yn well ar ei ben ei hun.[[jl]]",
    "-> person-shakin-stevens.html | Shakin’ Stevens, y canwr o Drelái",
    "Cymro arall a garai’r hen recordiau oedd Dave Edmunds, ac nid oedd llawer a gynhyrchai heb alw ar Watkins. Pan oedd Edmunds yn cynhyrchu’r Fabulous Thunderbirds trefnodd iddo hedfan i Texas i chwarae arni.[[rbv]]",
    "Ar 21 Hydref 1985 Edmunds oedd y cyfarwyddwr cerdd mewn stiwdio deledu yn Limehouse yn Llundain. Gyda Carl Perkins yr oeddent wedi dod i chwarae, ac o’i gwmpas roedd George Harrison, Ringo Starr ac Eric Clapton. Y dyn wrth y piano oedd Geraint Watkins. Roedd Blue Suede Shoes yn un o’r encôrs.[[perkins]] Roedd gitarau ar bob llaw, tua deg ohonynt, ac fel y dywedodd un o’i edmygwyr, gallwch glywed y piano’n rowlio yn ei flaen yn y canol o hyd.[[rbv]]",
    "## Y Balham Alligators",
    "Roedd gan Diz Watson ei fand ei hun erbyn hynny, Diz and the Doormen, a noson reolaidd yn yr Hare and Hounds yn Islington. Un noson yn 1983 ni allai ddod, a gofynnodd i Watkins eistedd i mewn yn ei le. Un wrth gefn oedd y chwaraewr bas hefyd, dyn o’r enw Robin McKidd. Rhoesant ambell gân Cajun i mewn, ac roedd yr ystafell wrth ei bodd.[[amer]]",
    "Cerddoriaeth gwerin wledig Ffrengig Louisiana yw Cajun. Ffermwyr yn Acadia, sef Nova Scotia heddiw, oedd eu cyndadau. Yn 1755 trodd y Prydeinwyr hwy allan o’u cartrefi a’u rhoi ar longau. Cafodd rhai ohonynt eu ffordd o’r diwedd i’r corsydd i’r gorllewin o New Orleans. Newidiodd eu Ffrangeg yno, a’u cerddoriaeth a’u bwyd hefyd, ond maent wedi dal eu gafael ar y tri.[[cajun]]",
    "Rhaid cael ffidil ati, ac acordion, a gitâr. Roedd McKidd wedi dechrau dysgu’r ffidil. Roedd yr acordion gan Watkins.[[amer]] Roedd peth da arall am acordion. Gallai fynd ag ef i’r gwaith ar y bws.[[pod]]",
    "Dros ddiod wrth y bar cytunasant i gychwyn band.[[amer]] Daeth Gary Rickard, ei ffrind o Portsmouth, i mewn ar y gitâr, gydag Arthur Kitchener ar y bas a Kieran O’Connor ar y drymiau, a galwasant eu hunain y Balham Alligators.[[amer,key]]",
    "Llywodraeth Mrs Thatcher a dalodd am eu record gyntaf. Roedd yn rhoi grantiau bach i bobl ddi-waith i’w helpu i gychwyn busnes. Cafodd Kitchener un, o £400, a’r busnes a gychwynnodd oedd cwmni recordiau, ag un record. Gwasgwyd pum cant o gopïau a’u gwerthu lle bynnag y chwaraeent.[[amer,pod]] Recordiwyd yr albwm cyntaf yn yr Half Moon yn Putney, a’r dorf yn rhuo.[[amer,pod]] Roedd Watkins yn ôl ar y llwyfan hwnnw, gyda’i fand ei hun, ym mis Mai 2023.[[moon]]",
    "Llanwent dafarnau Llundain.[[amer]] Chwaraeent mewn gwyliau gwerin hefyd, oherwydd gellid galw band â ffidil ac acordion yn fand gwerin, ac roeddent yn ddigon swnllyd i gloi nos Sadwrn.[[pod]] Ni wyddai neb yn iawn beth a ddigwyddai. Dadleuai’r chwaraewyr ar y llwyfan pa gân a ddôi nesaf.[[amer]] Ar noson dda nid oedd eu curo, meddai Watkins, a byddent yn codi’r to. Ar noson wael byddent yn ofnadwy. Nid oedd dim yn y canol.[[amer]]",
    "Bu farw Kieran O’Connor yn 1991, a daeth y band i ben.[[amer]] Ond ni pheidiai pobl â gofyn amdano. Ymhen pedair blynedd cychwynnodd eto, gyda chwaraewr bas newydd a drymiwr newydd, a gwnaeth ddau albwm arall, Gateway to the South a Cajun Dance Party.[[amer]] Roedd pump i gyd.[[pod]] Y band Cajun gorau a fu gan Brydain, yn ôl un beirniad.[[amer]]",
    "## Pianydd Nick Lowe",
    "Gyda phync a’r don newydd y gwnaeth Nick Lowe ei enw. Yn y 1990au trodd at ganeuon arafach a thynerach, a chwilio am gerddorion a’u deallai. Daeth Watkins yn bianydd iddo, ac roedd yno o hyd ymhen ugain mlynedd.[[ltw]]",
    "Canai’r organ ar y recordiau hynny hefyd. Roedd y radio ymlaen gan Watkins un diwrnod pan ddechreuodd record ag organ. Dyna sain wych, meddyliodd, a pham na allai ef byth gael sain felly? Ef ei hun ydoedd, wrth gwrs, meddai. Record gan Nick Lowe oedd hi.[[jl]]",
    "Pan aent ar daith, Watkins yn aml a âi ymlaen gyntaf, ar ei ben ei hun. Gwnaeth hynny yn Bilbao, yng Ngwlad y Basg, ac mewn dinasoedd yn America.[[ltw,milw,annarbor]] Ym Milwaukee eisteddodd wrth y piano ar ei ben ei hun, yn null Fats Domino, a chanu ei ganeuon. Galwodd y gynulleidfa ef yn ôl am encôr, peth nad yw’n digwydd yn aml i’r un sy’n mynd ymlaen gyntaf. Pan siaradai rhwng y caneuon, ysgrifennodd yr adolygydd, gwelsant ei fod yn Gymro i’r carn. Yn nes ymlaen, pan gurent ddwylo i’w unawdau, codai ei law i’w tewi.[[milw]] Yn Ann Arbor, Michigan, ysgrifennodd un o’r gynulleidfa na fuasai fawr o wahaniaeth pe bai’r seren wedi aros gartref, ond cael mwy o Geraint.[[annarbor]]",
    "Mae Nick Lowe wedi ceisio disgrifio’r hyn y mae’n ei wneud. Ef, meddai, yw’r ddolen goll rhwng Paolo Conte, y canwr o’r Eidal wrth ei biano, a Howlin’ Wolf, canwr y blŵs.[[rob]]",
    "-> story-terry-williams-drummer.html | Terry Williams, y drymiwr o Abertawe a fu’n chwarae gyda Lowe ac Edmunds",
    "## Stiwdio Dau, Abbey Road",
    "Ym mis Mawrth 1999 roedd Paul McCartney am chwarae’r caneuon a garai’n fachgen. Llogodd stiwdio yn Abbey Road, a gofynnodd am chwaraewyr y gallai ddibynnu arnynt ac a gymerai bethau’n hamddenol. Daeth David Gilmour o Pink Floyd i ganu’r gitâr. Daeth Pete Wingfield a Geraint Watkins at y piano.[[run]]",
    "Mae’r Cymro ar dair o’r caneuon. Chwaraeodd ar Lonesome Town ar 3 Mawrth, ar All Shook Up ar 4 Mai ac ar Try Not to Cry drannoeth.[[run]] Run Devil Run yw enw’r albwm, a daeth allan ym mis Hydref y flwyddyn honno.[[run]] Felly bu’r bachgen a brynodd Please Please Me yng Nghaerffili’n chwarae gyda’r dyn a ganai arni.",
    "Mae’r rhestr yn mynd ymlaen: Van Morrison, Rhythm Kings Bill Wyman, Tom Jones, Mark Knopfler, Rory Gallagher, Dr Feelgood, y Stray Cats, Roger Daltrey, Status Quo.[[key,ivy]] Unwaith bu’n rhannu ystafell wisgo â Professor Longhair, pianydd mawr New Orleans, ac roedd arno ormod o barchedig ofn i ddweud gair.[[jl]]",
    "## Ble i’w Glywed",
    "Mae un sy’n caru’r hen roc a rôl wedi gwneud rhestr o’r recordiau i chwilio amdanynt. Ar Run Rudolph Run gan Dave Edmunds, meddir yno, mae Watkins i Edmunds fel yr oedd Johnnie Johnson i Chuck Berry. Ar Both Wheels Left the Ground, gan y band o Gymru Crazy Cavan and the Rhythm Rockers, mae’n dyrnu’r piano fel Jerry Lee Lewis. Mae yno ar Look at That Cadillac gan y Stray Cats, a chyda Willie and the Poor Boys ef ei hun sy’n canu, ar Saturday Night.[[rbv]] Mae hyd yn oed wedi recordio gyda Normaal, band o’r Iseldiroedd.[[maxa]]",
    "## Ei Ganeuon Ei Hun",
    "Ar hyd yr amser hwn roedd yn cyfansoddi. Daeth Watkins Bold as Love allan yn 1997, a Nick Lowe ar y bas. Yna daeth Dial W for Watkins, In a Bad Mood, Moustique a Rush of Blood. Ânt o swing i ska ac o New Orleans i’r Beach Boys, ac ef biau bron pob un o’r caneuon.[[folk,maxa]] Maent i gyd yn rhamantus ac i gyd yn fywiog, meddai amdanynt, ac ni ŵyr pam.[[jl]]",
    "Mae Malcolm Mills, sy’n cyhoeddi ei recordiau, yn cofio gyrru o gwmpas Llundain mewn hen gar to agored a fersiwn yr Alligators o Secret Love mor uchel ag yr âi. Roedd ganddo ef a’i gyfaill enw ar y canwr. Yr Eos Gymreig oedd hwnnw, aderyn na welir mohono’n aml, ond un hawdd ei adnabod wrth ei gân.[[news]]",
    "Gwnaed Rush of Blood yn 2019 gyda Simon Ratcliffe o’r grŵp dawns Basement Jaxx.[[rob]] Mae dyddiau hapus yn Tiger Bay yn un o’r caneuon.[[blood]] Am ddementia y mae un arall, Heaven Only Knows, a chafodd ei chwarae dros filiwn o weithiau.[[fest,folk]]",
    "Yn 2023 casglwyd pedwar deg un o draciau o’i yrfa ar ddwy ddisg dan yr enw Aide-mémoire, sef rhywbeth i’ch helpu i gofio. Ysgrifennodd ef ei hun y rhan fwyaf o’r caneuon.[[folk,maxa]]",
    "## Pa Gywair Bynnag a Fynni",
    "Un noson ym mis Hydref 2026 aeth awdur o’r enw Garth Cartwright ar gefn ei feic i’r Ivy House yn Nunhead yn ne Llundain. Tafarn ydyw sy’n eiddo i bobl yr ardal, a’i prynodd i’w hachub rhag cael ei throi’n fflatiau. Roedd chwe cherddor ar y llwyfan y noson honno, a Chymry oedd y ddau a’u harweiniai.[[ivy]]",
    "Roedd gan Little George Sueref, a aned yng Nghaerdydd, ei organ geg. Roedd gan Geraint Watkins ei acordion. Ni welsai Cartwright y ddau ar lwyfan gyda’i gilydd erioed o’r blaen. Yn agos i’r dechrau gofynnodd Watkins ym mha gywair yr oedd y gân. Pa gywair bynnag a fynni di, atebodd George. Cloesant â You Never Can Tell, gan Chuck Berry, ac roedd pobl o bob oed yno.[[ivy]]",
    "Dyna ei fand erbyn hyn, y Mosquitoes, ac mae’n canu gydag ef, ac yn chwarae’r allweddellau a’r acordion.[[key]] Roedd yn saith deg pump y flwyddyn honno. Safodd y tu ôl i lawer iawn o enwogion, a phan gurent ddwylo iddo codai ei law i’w tewi. Ond bu pentref yng Nghwm Aber â neuadd a llyfrgell, a record hir a brynwyd yng Nghaerffili, a record gan Ray Charles. Gwyddai Bob Dylan beth oedd pianydd da pan glywai un. Y wlad yn unig oedd yn anghywir ganddo.",
])

STORY = dict(id="geraint-watkins-pianist", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-caerphilly.html", "Caerphilly", "Caerffili"), ("town-senghenydd.html", "Senghenydd", "Senghennydd"),
         ("person-shakin-stevens.html", "Shakin’ Stevens", "Shakin’ Stevens")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Geraint Watkins of Abertridwr played on Shakin’ Stevens’s number ones, with Paul McCartney at Abbey Road and with Nick Lowe for twenty years. Bob Dylan called him his favourite English piano player. The story of a Welsh rock and roll pianist.",
  sumCy="Bu Geraint Watkins o Abertridwr yn chwarae ar recordiau rhif un Shakin’ Stevens, gyda Paul McCartney yn Abbey Road a chyda Nick Lowe am ugain mlynedd. Ei hoff bianydd ‘Seisnig’, meddai Bob Dylan amdano. Hanes pianydd roc a rôl o Gymro.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"geraint-watkins-pianist": dict(cy_slug="geraint-watkins-pianydd", picture="c:Caerphilly aerial.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Pete Sargeant", "Geraint Watkins: Keys to the Highway", "Just Listen To This, 27 November 2018",
       "His own words on the records he heard first.", "Ei eiriau ei hun am y recordiau a glywodd gyntaf.", _JL),
      (_O, "The Last Music Podcast", "Geraint Watkins Talks Balham Alligators with Malcolm Mills", "11 June 2021",
       "Cardiff, London and the band, as he remembers them.", "Caerdydd, Llundain a’r band, fel y mae’n eu cofio.", _POD),
      (_O, "The Last Music Company", "Geraint Watkins: Key Man", "artist page, 2026",
       "His career, from his record label.", "Ei yrfa, gan ei label recordiau.", _KEY),
      (_O, "Nation.Cymru", "Iconic Welsh album celebrates 50th anniversary with special re-release", "2026",
       "Who played on Gobaith Mawr y Ganrif.", "Pwy oedd yn chwarae ar Gobaith Mawr y Ganrif.", _NAT),
      (_W, "Rick Bayles", "Whatever Happened to… The Balham Alligators", "Americana UK",
       "The history of the band.", "Hanes y band.", _AM),
      (_W, "Garth Cartwright", "Back to the Old School: Pub R&B", "Yakety Yak, 14 October 2026",
       "The Ivy House, with Little George Sueref.", "Yr Ivy House, gyda Little George Sueref.", _GC),
      (_W, "The Paul McCartney Project", "Run Devil Run", "album page",
       "The sessions at Abbey Road, day by day.", "Y sesiynau yn Abbey Road, ddydd wrth ddydd.", _MCR),
      (_W, "Rockabillyville", "Geraint Watkins: The Celtic Cajun", "23 January 2009",
       "Records on which to hear him.", "Recordiau i’w glywed arnynt.", _RBV),
    ])}
