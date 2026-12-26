"""Fireman Sam (Sam Tân): a long read (story-fireman-sam-tan-wales.html). Written 26 December 2026.

The characters and pictures of the show are in copyright: the pictures here are of places only.
Read for this page (no Wikipedia): BBC News, November 2017 (30 years) and 1 November 2022 (S4C at 40); BBC News, 2017 (John Sparkes); Robin Seavill's theatre
programme, 1995; WICI, the film and media encyclopaedia of the Coleg Cymraeg Cenedlaethol (full credits); Ceidiog, 2012 (Nia Ceidiog); Rob Lee's interview, 2019;
Daily Post, 23 March 2007 and 2015; AnimationXpress, 2022; East Bristol Auctions, 2023; Spitalfields Life, 2014; Greenbelt; Pontypridd Town Council.
FIRST BROADCAST: the page gives 1 November 1987 on S4C (BBC News, 2022) and 17 November 1987 for the BBC (WICI). BBC News, 2017, puts 17 November on S4C, which is
the BBC's own date. WICI gives December 1985 for the Welsh and the Daily Post (2007) 1985 to 1986, but BBC News has S4C only choosing the series in 1985, and no
listing or archive record for 1985 was found. 26 December 1985 is not used.
Voices: WICI's credits give Gareth Lewis as the voice in Cymraeg in series 1 to 4. No source gives John Ogwen, so that name is not on the page.
Left out: the number of films (33 or 34), the price paid in 2001 (£1.6m or £16m), Dave Gingell's dates.
"""
from lrkit import SA2, SA3, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-fsam-")
_B30 = "https://www.bbc.co.uk/news/uk-wales-41762714"
_B40 = "https://www.bbc.com/news/uk-wales-63414736"
_BJS = "https://www.bbc.co.uk/news/uk-wales-39719084"
_BST = "https://www.bbc.co.uk/news/uk-wales-56011789"
_SEA = "https://www.robinseavill.com/articles-proscenium-theatre-publications/an-everyday-story-of-the-hero-next-door-of-a-tour-guide-grpbn"
_WICI = "https://wici.porth.ac.uk/index.php/Sam_T%C3%A2n"
_CEI = "https://ceidiog.com/pr/news/s4c-is-a-national-treasure/"
_LEE = "https://margaretlossl.com/2019/10/07/introducing-rob-lee-author-painter-musician-cartoonist-extraordinaire-click-to-read-the-facinating-story-of-the-co-creator-of-fireman-sam-turned-thriller-writer/"
_DP = "https://www.dailypost.co.uk/news/north-wales-news/s4c-sell-off-fireman-sam-2878643"
_DPL = "https://www.dailypost.co.uk/news/thanks-os-popular-pobol-y-8875524"
_AX = "https://animationxpress.com/?p=1571159"
_SALE = "https://www.the-saleroom.com/en-gb/auction-catalogues/east-bristol-auctions/catalogue-id-sreas10883/lot-c75e3cb0-8c97-4334-8d35-b0d5011bbabd"
_SPI = "https://spitalfieldslife.com/2014/01/08/at-britains-oldest-fire-station/"
_GRE = "https://www.greenbelt.org.uk/artists/mal-pope/"
_PTC = "https://pontypriddtowncouncil.gov.uk/history-of-pontpridd"

FIGS = {
    "fs-bridge": fig("The Old Bridge, Pontypridd.jpg", "Varitek", SA3,
        "The Old Bridge at Pontypridd, built by William Edwards in 1756. Pontypridd gave the first half of its name to Pontypandy",
        "Yr Hen Bont ym Mhontypridd, a godwyd gan William Edwards yn 1756. Pontypridd a roddodd hanner cyntaf ei henw i Bontypandy", 1280, 850),
    "fs-tonypandy": fig("Tonypandy Square in 2007.jpg", "Kenneth Rees", SA2,
        "The square at Tonypandy in 2007. The Rhondda town gave Pontypandy the end of its name",
        "Y sgwâr yn Nhonypandy yn 2007. Y dref hon yn y Rhondda a roddodd ei ddiwedd i enw Pontypandy", 640, 480),
    "fs-s4c": fig("Canolfan S4C Yr Egin (cropped).jpg", "Rhodri ap Dyfrig", SA4,
        "Yr Egin in Carmarthen, the home of S4C today. The channel ordered Sam Tân and showed him first",
        "Yr Egin yng Nghaerfyrddin, cartref S4C heddiw. Y sianel a archebodd Sam Tân a’i ddangos gyntaf", 1168, 1000),
}

CITES = dict([
    _src("bbc30", "BBC News, 2017", "BBC News, 2017", "Fireman Sam at 30: Prince George’s favourite cartoon celebrates", "BBC News, Wales, November 2017", "BBC News, Cymru, Tachwedd 2017",
         "Dave Jones, Mike Young, Rob Lee and Nia Ceidiog tell how Sam was made: the figurine in the post, the quiff, Pontypandy, Norman Price and the rest; 155 countries and 36 languages.",
         "Dave Jones, Mike Young, Rob Lee a Nia Ceidiog yn adrodd sut y gwnaed Sam: y ffigwr yn y post, y cudyn gwallt, Pontypandy, Norman Price a’r lleill; 155 o wledydd a 36 o ieithoedd.", _B30),
    _src("bbc40", "BBC News, 2022", "BBC News, 2022", "S4C: Birthplace of SuperTed and Fireman Sam turns 40", "BBC News, Wales, 1 November 2022", "BBC News, Cymru, 1 Tachwedd 2022",
         "Fireman Sam first appeared on S4C on 1 November 1987 as Sam Tân; Mal Pope was paid £250 for singing the theme tune.",
         "Ymddangosodd Sam Tân gyntaf ar S4C ar 1 Tachwedd 1987; £250 a gafodd Mal Pope am ganu’r gân.", _B40),
    _src("seavill", "Robin Seavill, 1995", "Robin Seavill, 1995", "An Everyday Story of the Hero Next Door", "Robin Seavill, programme for Fireman Sam Saves the Day!, Sadler’s Wells Theatre, 1995", "Robin Seavill, rhaglen Fireman Sam Saves the Day!, Theatr Sadler’s Wells, 1995",
         "The two Daves of Clerkenwell, their mugs, badges and bendy rubber fireman, Rob Lee in 1984, and John Alderton, the first choice.",
         "Dau Dave Clerkenwell, eu mygiau, eu bathodynnau a’u dyn tân rwber, Rob Lee yn 1984, a John Alderton, y dewis cyntaf.", _SEA),
    _src("wici", "WICI, Coleg Cymraeg Cenedlaethol", "WICI, Coleg Cymraeg Cenedlaethol", "Sam Tân", "WICI, the online encyclopaedia of the Coleg Cymraeg Cenedlaethol", "WICI, gwyddoniadur ar-lein y Coleg Cymraeg Cenedlaethol",
         "The credits, series by series: Bumper Films at Weston-super-Mare, Siriol in Cardiff, the writers, voices, music and model makers; the English version from 17 November 1987; computer animation from 2008.",
         "Y credydau, fesul cyfres: Bumper Films yn Weston-super-Mare, Siriol yng Nghaerdydd, yr awduron, y lleisiau, y gerddoriaeth a’r modelwyr; y fersiwn Saesneg o 17 Tachwedd 1987; animeiddio cyfrifiadurol o 2008.", _WICI, "cy"),
    _src("ceidiog", "Ceidiog, 2012", "Ceidiog, 2012", "S4C is a national treasure", "Ceidiog, 31 October 2012", "Ceidiog, 31 Hydref 2012",
         "Nia Ceidiog on the first night of S4C, and on being asked to write Sam Tân in both languages.",
         "Nia Ceidiog am noson gyntaf S4C, ac am gael cais i ysgrifennu Sam Tân yn y ddwy iaith.", _CEI),
    _src("lee", "Rob Lee, 2019", "Rob Lee, 2019", "Introducing, Rob Lee, author, painter, musician, cartoonist extraordinaire", "M. A. Lossl, interview, 7 October 2019", "M. A. Lossl, cyfweliad, 7 Hydref 2019",
         "The two BAFTA nominations in one year, and the letter from Kensington Palace.", "Y ddau enwebiad BAFTA mewn un flwyddyn, a’r llythyr o Balas Kensington.", _LEE),
    _src("dpost", "Daily Post, 2007", "Daily Post, 2007", "S4C sell off Fireman Sam", "Daily Post, 23 March 2007", "Daily Post, 23 Mawrth 2007",
         "S4C sells its share to HIT Entertainment and keeps all the rights in Cymraeg.", "S4C yn gwerthu ei chyfran i HIT Entertainment ac yn cadw pob hawl yn y Gymraeg.", _DP),
    _src("lewis", "Daily Post, 2015", "Daily Post, 2015", "Gareth Lewis and Meic Pierce of Pobol y Cwm", "Daily Post, 2015", "Daily Post, 2015",
         "Gareth Lewis began as a radio actor at Bangor in 1970 and played Meic Pierce from 1975.", "Dechreuodd Gareth Lewis yn actor radio ym Mangor yn 1970, a chwaraeodd Meic Pierce o 1975.", _DPL),
    _src("sparkes", "BBC News, 2017 (John Sparkes)", "BBC News, 2017 (John Sparkes)", "Peppa Pig: Comedian John Sparkes behind cartoon voices", "Peter Shuttleworth, BBC Wales News, 8 June 2017", "Peter Shuttleworth, BBC Wales News, 8 Mehefin 2017",
         "John Sparkes was Sam, Elvis Cridlington, Station Officer Steele and Norman Price.", "John Sparkes oedd Sam, Elvis Cridlington, Station Officer Steele a Norman Price.", _BJS),
    _src("animx", "AnimationXpress, 2022", "AnimationXpress, 2022", "WildBrain and Mattel renew ‘Fireman Sam’ and ‘Polly Pocket’ for new seasons", "AnimationXpress, 2022", "AnimationXpress, 2022",
         "Seasons 14 and 15, made at Vancouver, and the channels that bought them.", "Cyfresi 14 a 15, a wnaed yn Vancouver, a’r sianeli a’u prynodd.", _AX),
    _src("sale", "East Bristol Auctions, 2023", "East Bristol Auctions, 2023", "Fireman Sam (1987-1994): original screen used Jupiter fire engine", "East Bristol Auctions, lot 1, December 2023", "East Bristol Auctions, eitem 1, Rhagfyr 2023",
         "One of the two Jupiters believed to have been made for the first four series, in balsa wood and plastic, found at Calon TV.",
         "Un o’r ddwy Jupiter y credir iddynt gael eu gwneud i’r pedair cyfres gyntaf, o bren balsa a phlastig, a ganfuwyd yn Calon TV.", _SALE),
    _src("superted", "BBC News, 2021", "BBC News, 2021", "Cartoon SuperTed set for new animation series", "BBC News, Wales, 2021", "BBC News, Cymru, 2021",
         "Mike Young on the bedtime stories in Cardiff that became SuperTed.", "Mike Young am y straeon amser gwely yng Nghaerdydd a dyfodd yn SuperTed.", _BST),
    _src("spital", "Spitalfields Life, 2014", "Spitalfields Life, 2014", "At Britain’s Oldest Fire Station", "Spitalfields Life, 8 January 2014", "Spitalfields Life, 8 Ionawr 2014",
         "Clerkenwell Fire Station, 1872 to 9 January 2014.", "Gorsaf dân Clerkenwell, 1872 hyd 9 Ionawr 2014.", _SPI),
    _src("pope", "Greenbelt", "Greenbelt", "Mal Pope", "Greenbelt festival", "Gŵyl Greenbelt",
         "Mal Pope of Brynhyfryd, Swansea: John Peel, Elton John’s record label, and the Fireman Sam tune.", "Mal Pope o Frynhyfryd, Abertawe: John Peel, label recordiau Elton John, a chân Fireman Sam.", _GRE),
    _src("ponty", "Pontypridd Town Council", "Cyngor Tref Pontypridd", "History of Pontypridd", "Pontypridd Town Council", "Cyngor Tref Pontypridd",
         "The name of the town, and William Edwards’s bridge of 1756.", "Enw’r dref, a phont William Edwards o 1756.", _PTC),
])

TITLE = "Fireman Sam: How Wales Gave the World Sam Tân of Pontypandy"
TITLE_CY = "Sam Tân: Sut y Rhoddodd Cymru Arwr Pontypandy i’r Byd"

P_EN = _own([
    "A heavy little parcel came through the post to a man who made cartoons. Inside it was a model of a fireman, and the sender had cast it himself. ‘It was quite heavy,’ he said long afterwards, ‘so he couldn’t throw it away.’ It stood on the cartoon man’s desk for some weeks, and it stayed in his mind. Then he picked up the telephone.[[bbc30]]",
    "The man who sent the parcel was a London fireman. The man who opened it was Mike Young, who had given Wales SuperTed.[[bbc30]] Between them, and with an artist from Cardiff, a writer from Wrexham and a new television channel, they made a hero with a uniform, a quiff and a home in the south Wales valleys. In English he is called Fireman Sam. But Cymraeg (Welsh) had him first, and in Cymraeg he is Sam Tân.[[bbc40]]",
    "|| In Cymraeg | Sam Tân",
    "|| The idea | Dave Jones and Dave Gingell, firemen at Clerkenwell in London",
    "|| Characters and stories | Rob Lee of Cardiff",
    "|| Scripts, in both languages | Nia Ceidiog of Wrexham",
    "|| Made by | Bumper Films, Weston-super-Mare, for S4C and the BBC",
    "|| First shown | S4C, 1 November 1987, in Cymraeg; BBC, 17 November 1987, in English",
    "|| First voices | Gareth Lewis in Cymraeg, John Alderton in English",
    "|| Home | Pontypandy, from Pontypridd, Tonypandy and Pontypool",
    "## The Bendy Fireman of Clerkenwell",
    "Clerkenwell Fire Station stood on a corner of Rosebery Avenue, a tall house of red brick with a tower. Engines had gone out from it since 1872. When it closed, in January 2014, it was the oldest working fire station in Britain.[[spital]]",
    "In the early 1980s Dave Jones was there, in White Watch.[[bbc30]] He and another officer, Dave Gingell, had a small business of their own. They sold things to do with the fire service: mugs, badges, model engines. Among them was a bendy rubber fireman, and he was called Sam.[[seavill]]",
    "He had been given his name at bedtime. Dave Jones had four children, and he used to make up stories for them about a fireman. It was his eldest, Paula, who was ten, who said that the fireman was Sam. ‘I don’t know why she came up with Sam,’ said her father, ‘but it just sounded right.’[[bbc30]]",
    "There was a serious side to it. Those were the years of the riots in the cities, when the emergency services themselves came under attack, and the two Daves wanted people to think well again of the men on the engines. A small rubber man could do that, they thought. He looked honest and he looked brave, and he looked like somebody from down the road. They meant to put him in some simple colouring books.[[seavill]]",
    "## A Voice on the Radio",
    "Dave Jones was going home from work one day with the radio on. John Dunn had a guest on his programme on Radio 2, and the guest was talking about a teddy bear. It was Mike Young, and the bear was SuperTed. Jones rang the BBC, and asked how he could get hold of him.[[bbc30]] That is when the heavy parcel went into the post.",
    "SuperTed had begun at a bedside too, for a small boy in Cardiff who was afraid of the dark.[[superted]] He was on the air on the first night of S4C in 1982. By 1985 the channel was looking for something to come after him, and here was a fireman standing on a desk.[[bbc30]][[cite:g16-bbc-s4c40]] The man at S4C who ordered cartoons was Chris Grace. He had ordered SuperTed, and he ordered this.[[cite:lr-cart-bcc]]",
    "-> story-cartoons-made-in-wales.html | SuperTed, Sam Tân and Wil Cwac Cwac: the cartoons made in Wales",
    "Young did one thing more. He took the two firemen to see Rob Lee.[[seavill]]",
    "## A Quiff and a Village",
    "Rob Lee was an artist in Cardiff, a ‘real Cardiff boy’. He had drawn for the comics, and then he had drawn SuperTed for the books.[[bbc30]] In 1984 he put Sam down on paper, much as he is today.[[seavill]] He had been taught that a good cartoon character can be known by his outline alone, in black and white, as Mickey Mouse can. So he gave Sam a quiff.[[bbc30]]",
    "A fireman must have somewhere to put fires out. The first thought was to have him live nowhere in particular, in a green part of England like Postman Pat’s, as that might please the BBC. Rob Lee did not agree. He wanted it in the valleys of south Wales, for their warmth. A friend of his had just made a cartoon about monsters in a Scottish loch, and it had done very well, so why not Wales? He got his way.[[bbc30]]",
    "The valleys had been drawn before for a joke, and drawn well, by Gren of the South Wales Echo. Lee admired him. He put in the hills and the valleys, and a lovely old bridge, and made of them all a caricature of south Wales, done by somebody who came from there.[[bbc30]]",
    "Then it needed a name. He took Pontypridd and Tonypandy and Pontypool, and shook them together, and got Pontypandy. ‘You can’t get more distinctive Welsh than that,’ he said.[[bbc30]]",
    "!! fs-bridge",
    "All three are real, and there is history in every one. Pontypridd is named from a bridge beside an earthen house. Its Old Bridge, which William Edwards built over the Taff in 1756, was at that time the longest stone arch of a single span in the world.[[ponty]] Tonypandy is where the miners of the Cambrian Combine stood out in 1910 and 1911 for a fair wage.[[cite:g22-rct-tonypandy]] There could hardly be better stock for a village to come from.",
    "-> town-pontypridd.html | Pontypridd, the town of the bridge and the anthem",
    "!! fs-tonypandy",
    "-> town-tonypandy.html | Tonypandy and the courage of the Rhondda",
    "## The People of Pontypandy",
    "Sam is nearly perfect. He knows right from wrong, and he knows how to mend a pump. Rob Lee saw that this would not do by itself. ‘We didn’t want everyone saccharine,’ he said. ‘We need a bit of mischief.’ So into the village came a boy of seven with a paper round, whose name was Norman Price.[[bbc30]]",
    "Norman had his looks from Dennis the Menace. His mother, Dilys, who keeps the shop, and who can be heard calling his name from one end of the valley to the other, was modelled on Hilda Ogden of Coronation Street.[[bbc30]] In the fire station there is Station Officer Steele, who has a good deal in him of Captain Mainwaring from Dad’s Army. There is Elvis Cridlington, with the sideburns.[[bbc30]]",
    "Trevor Evans drives the bus. He is in the brigade as well, and that was Dave Jones’s doing. There ought to be four on an engine, he said, and they had only three. ‘You certainly know why the buses are late in Pontypandy,’ said Rob Lee. ‘Because Trevor was up a ladder somewhere!’[[bbc30]]",
    "There are the twins, Sarah and James, who are Sam’s niece and nephew. And there is Bella Lasagne, who keeps the café.[[bbc30]] ‘Everybody in Wales, especially in the south Wales valleys, will know a character like Bella,’ said the woman who wrote her words.[[bbc30]]",
    "That makes nine, and they were the whole of the first cast. Something goes wrong, the bell rings, and Sam comes. The makers wanted people to be fond of the village, and they also wanted a serious message about fire safety behind the fun.[[bbc30]] It was a cartoon with a job to do.",
    "## Written Twice",
    "Her name is Nia Ceidiog. She was brought up at Wrexham, Bwlchgwyn and Coedpoeth, a headteacher’s daughter, and when she was a student she was one of the hundreds who campaigned for a television channel in Cymraeg. It came, and she was on it on the very first night, 1 November 1982, acting in a comedy. The year after that she was an announcer for S4C in Cardiff, and she had begun to write stories for children.[[ceidiog]]",
    "‘They were looking for someone to write the series,’ she said, ‘and I was asked if I would like to write the Welsh and English versions of Sam Tân.’[[ceidiog]] She wrote both. Neither is a translation done afterwards by a stranger. From the start there was a Sam who spoke Cymraeg and a Sam who spoke English, and S4C and the BBC made the series together.[[ceidiog,wici]]",
    "She had a six-year-old boy of her own at the time. He was always on wheels, on a skateboard or roller skates, or taking his bicycle off a ramp that he had built himself. She said that he gave her some ideas for Norman Price.[[bbc30,ceidiog]]",
    "## Two Men at Weston",
    "Weston-super-Mare is across the Bristol Channel from Cardiff. It was there that Pontypandy was built.[[wici]] The firm was Bumper Films, and it was run by John Walker and Ian Frampton. Walker directed and animated the films. Frampton made the puppets, with Alison Johnston. Others built the sets, and Brian Anderson made the vehicles.[[wici]]",
    "They worked by stop-motion. The puppet is moved by a hair, and a picture is taken, then it is moved again. When the pictures are run together he walks. It took a month to make one episode, and an episode lasted ten minutes.[[bbc30,wici]]",
    "The fire engine had a name, Jupiter. Two models of her are believed to have been made. The smaller, for driving shots, was about fourteen inches long, of balsa wood and plastic, with rubber wheels made specially for her. She had seat belts, and she had electric lights that really lit, worked by switches on the roof.[[sale]]",
    "## The Bell Rings",
    "It had taken nearly five years to get from the idea to the screen.[[bbc30]] On 1 November 1987, when S4C was five years old to the day, Sam Tân appeared.[[bbc40]] The children who saw him first were the children of Wales, and they heard him in Cymraeg. On 17 November he was on the BBC, in English.[[wici]]",
    "!! fs-s4c",
    "-> event-s4c-goes-on-air.html | The night S4C went on the air",
    "The voice in Cymraeg was Gareth Lewis’s.[[wici]] He had started as a radio actor at Bangor in 1970, and people knew him already as Meic Pierce of Pobol y Cwm, a part he played for forty years.[[lewis]] In English it was John Alderton. The makers had wanted him before anyone else, and he said yes, so they never had to think of a second name.[[seavill]] He told the story and he did all the voices as well.[[cite:lr-cart-sam]]",
    "And there was the song. The tune is by Ben Heneghan and Ian Lawson and the words by Robin Lyons.[[wici]] The singer was Mal Pope of Brynhyfryd in Swansea. In the early 1970s he had sent a tape to John Peel, and been signed by Elton John’s record company.[[pope]] For singing about Sam he was paid once, and it was £250.[[bbc40]]",
    "The series was put up for a BAFTA, in the same year as The Shoe People, which was also Rob Lee’s. Neither won. He and his wife had a very good evening among the film stars.[[lee]]",
    "## A New Engine",
    "Four series were made at Weston, and the last of them came out in 1994.[[wici,sale]] In 1995 there was a musical, Fireman Sam Saves the Day!, at Sadler’s Wells in London. It was a homecoming, for the theatre is in Rosebery Avenue, and so was the fire station.[[seavill]] By then he was known in thirty countries, and he was going round the real fire stations to promote fire safety.[[seavill]]",
    "In 2003 work began on him again, and now it was in Cardiff, at Siriol, the studio that had made SuperTed. Robin Lyons, who had written the words of the song, wrote the scripts. They were still puppets, with some help from the computer.[[wici]] In the English version John Sparkes of Swansea was Sam, and Elvis, and Station Officer Steele, and Norman Price too.[[sparkes]]",
    "-> story-john-sparkes-comedian.html | John Sparkes, the man of many voices",
    "S4C had a partner in Sam by then, HIT Entertainment, the owners of Bob the Builder and Thomas the Tank Engine. In March 2007 it sold them its share. The money, said S4C’s chief executive, would help to pay for more children’s programmes in Cymraeg. The channel would go on showing Sam, and it did not sell quite everything: it kept all the rights in Cymraeg.[[dpost]]",
    "Since 2008 he has been drawn wholly by computer.[[wici,bbc30]] The village has moved as well. From the sixth series on Pontypandy is beside the sea.[[wici]] The brigade goes to the rescue at sea and in the air now, as well as on land, and there is an airport.[[animx]] In the computer films Richard Elfyn is one of the voices in Cymraeg.[[wici]]",
    "## Feuerwehrmann, Pompier, Sam Tân",
    "By 2017 he was being shown in 155 countries and in 36 languages.[[bbc30]] ‘It’s the biggest ever brand to come out of Wales,’ said Mike Young, who by that time was an animator in Hollywood with an Emmy and a BAFTA to his name.[[bbc30]] Two more series, of twenty-six films each, were ordered from a studio in Vancouver in 2022. Channels in Australia, Israel, Poland, Norway, Germany, Ireland, Italy and France were buying the latest films that year.[[animx]]",
    "One of his admirers lived in Kensington Palace. In April 2017 Prince William was asked on Radio 1 what was watched at home, and he said that Fireman Sam had ‘taken an awful lot of interest’. Rob Lee drew a cartoon of Sam and sent it to Prince George, and had a kind letter back. For Sam’s thirtieth birthday that year there was a special film, with a small royal visitor in it: The Prince in Pontypandy.[[bbc30,lee]]",
    "The old Jupiter turned up too. When Bumper Films had finished with her she had been given to the Cardiff studio, to help them design the new one, and then she was lost sight of. For a long time she was thought to be gone for good. The studio found her, and she was sent to be auctioned at Bristol in December 2023. She had lost a door, her front bumper and her wing mirrors, which is not surprising in a fire engine with so many calls behind her. But most of the lights still worked, when they were joined to a battery.[[sale]]",
    "The two Daves had only wanted a few colouring books. What they got was a village, with a shop, a café and a bus that is always late, and children in Germany and Norway and Australia grow up knowing their way about it. It is a Welsh village, wherever it is shown. S4C sold the films to the world and kept the words in Cymraeg for the children of Wales, and when the bell rings for them the man who puts on his helmet is still called Sam Tân.[[dpost]]",
])

P_CY = _own([
    "Daeth parsel bach trwm drwy’r post at ddyn a wnâi gartwnau. Ynddo roedd model o ddyn tân, a’r anfonwr ei hun wedi’i gastio. Roedd yn drwm iawn, meddai ymhen blynyddoedd, felly ni allai neb ei daflu. Bu’n sefyll ar ddesg y dyn cartwnau am rai wythnosau, ac arhosodd yn ei feddwl. Yna cododd y ffôn.[[bbc30]]",
    "Dyn tân o Lundain a anfonodd y parsel. Y dyn a’i hagorodd oedd Mike Young, a roddodd SuperTed i Gymru.[[bbc30]] Rhyngddynt, a chydag artist o Gaerdydd, awdur o Wrecsam a sianel deledu newydd, gwnaethant arwr â lifrai, cudyn gwallt uchel a chartref yng nghymoedd y de. Fireman Sam yw ei enw yn Saesneg. Ond y Gymraeg a’i cafodd gyntaf, ac yn Gymraeg Sam Tân yw ef.[[bbc40]]",
    "|| Yn Saesneg | Fireman Sam",
    "|| Y syniad | Dave Jones a Dave Gingell, dynion tân yn Clerkenwell yn Llundain",
    "|| Cymeriadau a straeon | Rob Lee o Gaerdydd",
    "|| Sgriptiau, yn y ddwy iaith | Nia Ceidiog o Wrecsam",
    "|| Gwnaed gan | Bumper Films, Weston-super-Mare, i S4C a’r BBC",
    "|| Dangoswyd gyntaf | S4C, 1 Tachwedd 1987, yn Gymraeg; BBC, 17 Tachwedd 1987, yn Saesneg",
    "|| Y lleisiau cyntaf | Gareth Lewis yn Gymraeg, John Alderton yn Saesneg",
    "|| Cartref | Pontypandy, o Bontypridd, Tonypandy a Phont-y-pŵl",
    "## Dyn Tân Rwber Clerkenwell",
    "Safai gorsaf dân Clerkenwell ar gornel yn Rosebery Avenue, tŷ uchel o frics coch â thŵr. Bu’r injans yn mynd allan ohoni er 1872. Pan gaeodd, ym mis Ionawr 2014, hi oedd yr orsaf dân hynaf ym Mhrydain a oedd yn dal i weithio.[[spital]]",
    "Yn y 1980au cynnar roedd Dave Jones yno, yn y White Watch.[[bbc30]] Roedd ganddo ef a swyddog arall, Dave Gingell, eu busnes bach eu hunain. Gwerthent bethau’n ymwneud â’r gwasanaeth tân: mygiau, bathodynnau, modelau o injans. Yn eu plith roedd dyn tân rwber y gellid ei blygu, a Sam oedd ei enw.[[seavill]]",
    "Amser gwely y cafodd ei enw. Roedd gan Dave Jones bedwar o blant, a byddai’n dyfeisio straeon iddynt am ddyn tân. Yr hynaf, Paula, a oedd yn ddeg oed, a ddywedodd mai Sam oedd y dyn tân. Ni wyddai ei thad pam y meddyliodd am Sam, meddai, ond roedd yn swnio’n iawn.[[bbc30]]",
    "Roedd ochr ddifrifol i’r peth. Dyna flynyddoedd y terfysgoedd yn y dinasoedd, pan ymosodid ar y gwasanaethau brys eu hunain, ac roedd y ddau Dave am i bobl feddwl yn dda eto am y dynion ar yr injans. Gallai dyn bach rwber wneud hynny, yn eu barn hwy. Edrychai’n onest ac edrychai’n ddewr, ac edrychai fel rhywun o’r stryd nesaf. Eu bwriad oedd ei roi mewn llyfrau lliwio syml.[[seavill]]",
    "## Llais ar y Radio",
    "Roedd Dave Jones yn mynd adref o’r gwaith un diwrnod a’r radio ymlaen. Roedd gan John Dunn westai ar ei raglen ar Radio 2, a sôn am dedi bêr yr oedd y gwestai. Mike Young oedd ef, a SuperTed oedd yr arth. Ffoniodd Jones y BBC, a holi sut y gallai gael gafael arno.[[bbc30]] Dyna pryd yr aeth y parsel trwm i’r post.",
    "Wrth erchwyn gwely y dechreuodd SuperTed hefyd, i fachgen bach yng Nghaerdydd a oedd ag ofn y tywyllwch.[[superted]] Roedd ar yr awyr ar noson gyntaf S4C yn 1982. Erbyn 1985 roedd y sianel yn chwilio am rywbeth i ddod ar ei ôl, a dyma ddyn tân yn sefyll ar ddesg.[[bbc30]][[cite:g16-bbc-s4c40]] Chris Grace oedd y dyn yn S4C a archebai gartwnau. Ef a archebodd SuperTed, ac archebodd hwn.[[cite:lr-cart-bcc]]",
    "-> story-cartoons-made-in-wales.html | SuperTed, Sam Tân a Wil Cwac Cwac: y cartwnau a wnaed yng Nghymru",
    "Gwnaeth Young un peth arall. Aeth â’r ddau ddyn tân i weld Rob Lee.[[seavill]]",
    "## Cudyn Gwallt a Phentref",
    "Artist yng Nghaerdydd oedd Rob Lee, un o fechgyn y ddinas go iawn. Roedd wedi darlunio i’r comics, ac wedyn wedi darlunio llyfrau SuperTed.[[bbc30]] Yn 1984 rhoddodd Sam ar bapur, yn debyg iawn i’r hyn yw ef heddiw.[[seavill]] Roedd wedi dysgu y gellir adnabod cymeriad cartŵn da wrth ei amlinell yn unig, mewn du a gwyn, fel y gellir adnabod Mickey Mouse. Felly rhoddodd gudyn gwallt uchel i Sam.[[bbc30]]",
    "Rhaid i ddyn tân gael rhywle i ddiffodd tanau. Y bwriad cyntaf oedd ei gael i fyw heb fod yn unman arbennig, mewn darn gwyrdd o Loegr fel un Postman Pat, gan y gallai hynny blesio’r BBC. Ni chytunai Rob Lee. Yng nghymoedd y de yr oedd ef am ei gael, am eu cynhesrwydd. Roedd cyfaill iddo newydd wneud cartŵn am angenfilod mewn llyn yn yr Alban, a hwnnw wedi llwyddo’n dda iawn, felly pam nad Cymru? Cafodd ei ffordd.[[bbc30]]",
    "Roedd y cymoedd wedi cael eu darlunio o’r blaen er mwyn hwyl, a’u darlunio’n dda, gan Gren o’r South Wales Echo. Roedd Lee yn ei edmygu. Rhoddodd y bryniau a’r cymoedd i mewn, a hen bont hardd, a gwneud ohonynt i gyd gartŵn o’r de, o law rhywun a ddôi oddi yno.[[bbc30]]",
    "Yna roedd arno angen enw. Cymerodd Bontypridd a Thonypandy a Phont-y-pŵl, a’u hysgwyd gyda’i gilydd, a chael Pontypandy. Ni ellid cael dim mwy Cymreig ei sŵn na hynny, meddai.[[bbc30]]",
    "!! fs-bridge",
    "Mae’r tair yn drefi go iawn, ac mae hanes ym mhob un. O bont wrth ymyl tŷ pridd y cafodd Pontypridd ei henw. Yr Hen Bont yno, a gododd William Edwards dros afon Taf yn 1756, oedd y bwa carreg un rhychwant hiraf yn y byd ar y pryd.[[ponty]] Yn Nhonypandy y safodd glowyr y Cambrian Combine yn 1910 a 1911 dros gyflog teg.[[cite:g22-rct-tonypandy]] Prin y gallai pentref ddod o well tras.",
    "-> town-pontypridd.html | Pontypridd, tref y bont a’r anthem",
    "!! fs-tonypandy",
    "-> town-tonypandy.html | Tonypandy a dewrder y Rhondda",
    "## Pobl Pontypandy",
    "Mae Sam bron yn berffaith. Gŵyr beth sy’n iawn a beth sydd ddim, a gŵyr sut i drwsio pwmp. Gwelodd Rob Lee na wnâi hynny mo’r tro ar ei ben ei hun. Nid oeddent am i bawb fod yn rhy felys, meddai, ac roedd angen tipyn o ddireidi. Felly daeth bachgen saith oed â rownd bapur i’r pentref, a Norman Price oedd ei enw.[[bbc30]]",
    "Gan Dennis the Menace y cafodd Norman ei wedd. Hilda Ogden o Coronation Street oedd y patrwm i’w fam, Dilys, sy’n cadw’r siop, ac a glywir yn galw ei enw o un pen i’r cwm i’r llall.[[bbc30]] Yn yr orsaf dân mae Station Officer Steele, sydd â chryn dipyn o Captain Mainwaring o Dad’s Army ynddo. Mae Elvis Cridlington yno, â’i locsyn clust.[[bbc30]]",
    "Trevor Evans sy’n gyrru’r bws. Mae yn y frigâd hefyd, ac i Dave Jones y mae’r diolch am hynny. Dylai fod pedwar ar injan, meddai, a dim ond tri oedd ganddynt. Gwyddoch yn iawn pam y mae’r bysiau’n hwyr ym Mhontypandy, meddai Rob Lee: am fod Trevor i fyny ysgol yn rhywle.[[bbc30]]",
    "Mae’r efeilliaid, Sarah a James, yn nith a nai i Sam. Ac mae Bella Lasagne, sy’n cadw’r caffi.[[bbc30]] Bydd pawb yng Nghymru, ac yng nghymoedd y de yn arbennig, yn adnabod rhywun fel Bella, meddai’r fenyw a ysgrifennodd ei geiriau.[[bbc30]]",
    "Dyna naw, a dyna’r cast cyntaf i gyd. Mae rhywbeth yn mynd o’i le, mae’r gloch yn canu, a daw Sam. Roedd y gwneuthurwyr am i bobl fod yn hoff o’r pentref, ac roeddent hefyd am gael neges ddifrifol am ddiogelwch tân y tu ôl i’r hwyl.[[bbc30]] Cartŵn â gwaith i’w wneud oedd hwn.",
    "## Ei Ysgrifennu Ddwywaith",
    "Nia Ceidiog yw ei henw. Yn Wrecsam, Bwlch-gwyn a Choed-poeth y’i magwyd, yn ferch i brifathro, a phan oedd yn fyfyrwraig roedd yn un o’r cannoedd a ymgyrchodd dros sianel deledu Gymraeg. Daeth y sianel, ac roedd hithau arni ar y noson gyntaf un, 1 Tachwedd 1982, yn actio mewn comedi. Y flwyddyn wedyn roedd yn gyhoeddwraig rhaglenni i S4C yng Nghaerdydd, ac wedi dechrau ysgrifennu straeon i blant.[[ceidiog]]",
    "Roeddent yn chwilio am rywun i ysgrifennu’r gyfres, meddai, a gofynnwyd iddi a hoffai ysgrifennu fersiynau Cymraeg a Saesneg Sam Tân.[[ceidiog]] Ysgrifennodd y ddau. Nid cyfieithiad gan ddieithryn wedi’r digwydd yw’r naill na’r llall. O’r dechrau roedd Sam a siaradai Gymraeg a Sam a siaradai Saesneg, ac S4C a’r BBC a wnaeth y gyfres gyda’i gilydd.[[ceidiog,wici]]",
    "Roedd ganddi fachgen chwech oed ei hun ar y pryd. Roedd ar olwynion o hyd, ar fwrdd sglefrio neu esgidiau rholio, neu’n mynd â’i feic oddi ar ramp a gododd ei hun. Ef, meddai, a roddodd rai syniadau iddi am Norman Price.[[bbc30,ceidiog]]",
    "## Dau Ddyn yn Weston",
    "Dros Fôr Hafren o Gaerdydd y mae Weston-super-Mare. Yno yr adeiladwyd Pontypandy.[[wici]] Bumper Films oedd y cwmni, a John Walker ac Ian Frampton oedd yn ei redeg. Walker a gyfarwyddai’r ffilmiau a’u hanimeiddio. Frampton a wnâi’r pypedau, gydag Alison Johnston. Eraill a godai’r setiau, a Brian Anderson a wnâi’r cerbydau.[[wici]]",
    "Drwy ddull stop-symud y gweithient. Symudir y pyped drwch blewyn a thynnu llun, yna ei symud eto. Pan redir y lluniau gyda’i gilydd mae’n cerdded. Cymerai fis i wneud un bennod, a deng munud oedd hyd pennod.[[bbc30,wici]]",
    "Roedd gan yr injan dân enw, Jupiter. Credir i ddau fodel ohoni gael eu gwneud. Roedd y lleiaf, ar gyfer y lluniau gyrru, tua phedair modfedd ar ddeg o hyd, o bren balsa a phlastig, ag olwynion rwber wedi’u gwneud yn arbennig iddi. Roedd ganddi wregysau diogelwch, ac roedd ganddi oleuadau trydan a oleuai go iawn, â switshis ar y to.[[sale]]",
    "## Y Gloch yn Canu",
    "Cymerodd bron bum mlynedd i fynd o’r syniad i’r sgrin.[[bbc30]] Ar 1 Tachwedd 1987, a S4C yn bum mlwydd oed i’r diwrnod, ymddangosodd Sam Tân.[[bbc40]] Plant Cymru oedd y plant a’i gwelodd gyntaf, ac yn Gymraeg y clywsant ef. Ar 17 Tachwedd roedd ar y BBC, yn Saesneg.[[wici]]",
    "!! fs-s4c",
    "-> event-s4c-goes-on-air.html | Y noson yr aeth S4C ar yr awyr",
    "Gareth Lewis oedd y llais Cymraeg.[[wici]] Yn actor radio ym Mangor y dechreuodd yn 1970, ac roedd pobl yn ei adnabod eisoes fel Meic Pierce yn Pobol y Cwm, rhan a chwaraeodd am ddeugain mlynedd.[[lewis]] Yn Saesneg John Alderton oedd y llais. Ef oedd dewis cyntaf y gwneuthurwyr, a chytunodd, felly ni fu raid iddynt feddwl am ail enw.[[seavill]] Ef a adroddai’r stori ac ef a wnâi’r lleisiau i gyd hefyd.[[cite:lr-cart-sam]]",
    "Ac roedd y gân. Ben Heneghan ac Ian Lawson biau’r dôn, a Robin Lyons y geiriau.[[wici]] Y canwr oedd Mal Pope o Frynhyfryd yn Abertawe. Yn y 1970au cynnar roedd wedi anfon tâp at John Peel, a chael ei arwyddo gan gwmni recordiau Elton John.[[pope]] Unwaith y talwyd ef am ganu am Sam, a £250 oedd y tâl.[[bbc40]]",
    "Cafodd y gyfres ei henwebu am BAFTA, yn yr un flwyddyn â The Shoe People, un arall o eiddo Rob Lee. Nid enillodd y naill na’r llall. Cafodd ef a’i wraig noson dda iawn ymhlith sêr y ffilmiau.[[lee]]",
    "## Injan Newydd",
    "Gwnaed pedair cyfres yn Weston, a daeth yr olaf ohonynt allan yn 1994.[[wici,sale]] Yn 1995 bu sioe gerdd, Fireman Sam Saves the Day!, yn Sadler’s Wells yn Llundain. Dod adref oedd hynny, gan mai yn Rosebery Avenue y mae’r theatr, ac yno yr oedd yr orsaf dân.[[seavill]] Erbyn hynny roedd yn adnabyddus mewn deg ar hugain o wledydd, ac yn mynd o amgylch y gorsafoedd tân go iawn i hybu diogelwch tân.[[seavill]]",
    "Yn 2003 dechreuwyd gweithio arno eto, ac yng Nghaerdydd y tro hwn, yn Siriol, y stiwdio a wnaeth SuperTed. Robin Lyons, a ysgrifennodd eiriau’r gân, a ysgrifennodd y sgriptiau. Pypedau oeddent o hyd, gyda pheth help gan y cyfrifiadur.[[wici]] Yn y fersiwn Saesneg John Sparkes o Abertawe oedd Sam, ac Elvis, a Station Officer Steele, a Norman Price hefyd.[[sparkes]]",
    "-> story-john-sparkes-comedian.html | John Sparkes, dyn y lleisiau lu",
    "Roedd gan S4C bartner yn Sam erbyn hynny, sef HIT Entertainment, perchnogion Bob the Builder a Thomas the Tank Engine. Ym mis Mawrth 2007 gwerthodd ei chyfran iddynt. Byddai’r arian, meddai prif weithredwr S4C, yn helpu i dalu am ragor o raglenni Cymraeg i blant. Byddai’r sianel yn dal i ddangos Sam, ac ni werthodd bopeth yn hollol: cadwodd bob hawl yn y Gymraeg.[[dpost]]",
    "Er 2008 â chyfrifiadur yn unig y’i gwneir.[[wici,bbc30]] Mae’r pentref wedi symud hefyd. O’r chweched gyfres ymlaen mae Pontypandy ar lan y môr.[[wici]] Bydd y frigâd yn achub ar y môr ac yn yr awyr bellach, yn ogystal ag ar dir, ac mae maes awyr yno.[[animx]] Yn y ffilmiau cyfrifiadurol mae Richard Elfyn yn un o’r lleisiau Cymraeg.[[wici]]",
    "## Feuerwehrmann, Pompier, Sam Tân",
    "Erbyn 2017 fe’i dangosid mewn 155 o wledydd ac mewn 36 o ieithoedd.[[bbc30]] Dyma’r brand mwyaf erioed i ddod o Gymru, meddai Mike Young, a oedd erbyn hynny’n animeiddiwr yn Hollywood ag Emmy a BAFTA i’w enw.[[bbc30]] Archebwyd dwy gyfres arall, o chwe ffilm ar hugain yr un, gan stiwdio yn Vancouver yn 2022. Roedd sianeli yn Awstralia, Israel, Gwlad Pwyl, Norwy, yr Almaen, Iwerddon, yr Eidal a Ffrainc yn prynu’r ffilmiau diweddaraf y flwyddyn honno.[[animx]]",
    "Ym Mhalas Kensington yr oedd un o’i edmygwyr yn byw. Ym mis Ebrill 2017 gofynnwyd i’r Tywysog William ar Radio 1 beth a wylid gartref, a dywedodd fod Fireman Sam wedi ennyn cryn ddiddordeb. Tynnodd Rob Lee gartŵn o Sam a’i anfon at y Tywysog George, a chafodd lythyr caredig yn ôl. Ar ben-blwydd Sam yn ddeg ar hugain y flwyddyn honno bu ffilm arbennig, ag ymwelydd brenhinol bach ynddi: The Prince in Pontypandy.[[bbc30,lee]]",
    "Daeth yr hen Jupiter i’r golwg hefyd. Wedi i Bumper Films orffen â hi fe’i rhoddwyd i’r stiwdio yng Nghaerdydd, i’w helpu i gynllunio’r un newydd, ac wedyn aeth ar goll. Am amser hir credid ei bod wedi mynd am byth. Daeth y stiwdio o hyd iddi, ac anfonwyd hi i’w gwerthu mewn ocsiwn ym Mryste ym mis Rhagfyr 2023. Roedd wedi colli drws, ei bympar blaen a’i drychau ochr, ac nid yw hynny’n syndod mewn injan dân a atebodd gynifer o alwadau. Ond roedd y rhan fwyaf o’r goleuadau’n dal i weithio, o’u cysylltu â batri.[[sale]]",
    "Dim ond ychydig lyfrau lliwio yr oedd y ddau Dave wedi’u ceisio. Yr hyn a gawsant oedd pentref, â siop, caffi a bws sydd bob amser yn hwyr, ac mae plant yn yr Almaen a Norwy ac Awstralia yn tyfu i fyny’n gwybod eu ffordd o’i gwmpas. Pentref Cymreig ydyw, ble bynnag y’i dangosir. Gwerthodd S4C y ffilmiau i’r byd a chadw’r geiriau Cymraeg i blant Cymru, a phan gân y gloch iddynt hwy, Sam Tân o hyd yw enw’r dyn sy’n gwisgo’i helmed.[[dpost]]",
])

STORY = dict(id="fireman-sam-tan-wales", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-owen-edwards-s4c.html", "Owen Edwards, the first Director of S4C", "Owen Edwards, cyfarwyddwr cyntaf S4C"),
         ("story-cartoons-made-in-wales.html", "The cartoons made in Wales", "Y cartwnau a wnaed yng Nghymru"),
         ("story-john-sparkes-comedian.html", "John Sparkes", "John Sparkes"),
         ("event-s4c-goes-on-air.html", "S4C goes on the air", "S4C yn mynd ar yr awyr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Two London firemen had a bendy rubber fireman called Sam. A Cardiff artist gave him a quiff and a village, a Wrexham writer gave him words in two languages, and S4C put him on the air in 1987. This is how Sam Tân of Pontypandy went round the world.",
  sumCy="Roedd gan ddau ddyn tân o Lundain ddyn tân rwber o’r enw Sam. Rhoddodd artist o Gaerdydd gudyn gwallt a phentref iddo, rhoddodd awdur o Wrecsam eiriau iddo mewn dwy iaith, a rhoddodd S4C ef ar yr awyr yn 1987. Dyma sut yr aeth Sam Tân o Bontypandy o amgylch y byd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"fireman-sam-tan-wales": dict(cy_slug="sam-tan-pontypandy", picture="c:The Old Bridge, Pontypridd.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "BBC News", "Fireman Sam at 30: Prince George’s favourite cartoon celebrates", "November 2017",
       "The makers tell the story themselves.", "Y gwneuthurwyr eu hunain yn adrodd y stori.", _B30),
      (_O, "BBC News", "S4C: Birthplace of SuperTed and Fireman Sam turns 40", "1 November 2022",
       "The first showing on S4C.", "Y dangosiad cyntaf ar S4C.", _B40),
      (_O, "Robin Seavill", "An Everyday Story of the Hero Next Door", "Sadler’s Wells Theatre programme, 1995",
       "Clerkenwell and the bendy rubber fireman.", "Clerkenwell a’r dyn tân rwber.", _SEA),
      (_O, "WICI, Coleg Cymraeg Cenedlaethol", "Sam Tân", "Online encyclopaedia",
       "The full credits of every series to 2014.", "Credydau llawn pob cyfres hyd 2014.", _WICI),
      (_O, "Ceidiog", "S4C is a national treasure", "31 October 2012",
       "Nia Ceidiog on writing Sam Tân.", "Nia Ceidiog am ysgrifennu Sam Tân.", _CEI),
      (_O, "M. A. Lossl", "Introducing, Rob Lee", "Interview, 7 October 2019",
       "The BAFTA night and the royal letter.", "Noson y BAFTA a’r llythyr brenhinol.", _LEE),
      (_O, "Daily Post", "S4C sell off Fireman Sam", "23 March 2007",
       "The sale to HIT Entertainment.", "Y gwerthiant i HIT Entertainment.", _DP),
      (_O, "Peter Shuttleworth", "Peppa Pig: Comedian John Sparkes behind cartoon voices", "BBC Wales News, 8 June 2017",
       "The later voices in English.", "Y lleisiau Saesneg diweddarach.", _BJS),
      (_O, "AnimationXpress", "WildBrain and Mattel renew ‘Fireman Sam’", "2022",
       "The newest series, and where it is shown.", "Y gyfres ddiweddaraf, a ble y’i dangosir.", _AX),
      (_O, "East Bristol Auctions", "Fireman Sam: original screen used Jupiter fire engine", "Lot 1, December 2023",
       "The old fire engine is found.", "Dod o hyd i’r hen injan dân.", _SALE),
      (_O, "Spitalfields Life", "At Britain’s Oldest Fire Station", "8 January 2014",
       "Clerkenwell Fire Station.", "Gorsaf dân Clerkenwell.", _SPI),
      (_O, "Pontypridd Town Council", "History of Pontypridd", "Town history",
       "The Old Bridge of 1756.", "Hen Bont 1756.", _PTC),
    ])}
