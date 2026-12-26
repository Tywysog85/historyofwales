"""Ted (Edward Morgan) Lewis of Machynlleth, baseball pitcher and university president: a long read (story-ted-lewis-machynlleth-baseball.html).

Not the American band leader of the same name.
Read for this page (no Wikipedia): Rory Costello, SABR; Bill Nowlin, SABR, 2025; Mark C. N. Sullivan, UNH Magazine, 2012; History of the University of New Hampshire
1866-1941; Harold Whiting Cary, The University of Massachusetts: A History of One Hundred Years; Nation.Cymru on Utica; MeasuringWorth.
Sources differ: 1898 is 26 wins (both SABR articles, Baseball-Reference and Stats Crew) or 28 (UNH Magazine); he died at midnight on 23 May 1936 (SABR and Baseball-Reference; the New York Times obituary is dated 24 May; the university history has 24 May); he met Frost in
1916 (Costello) or 1917 (Nowlin). UNH Magazine's "first women's dorm" is not used: the university history dates Scott Hall to 1932 as a "new" women's hall.
The UNH archives, the UMass archives and Baseball-Reference refused access and are not cited.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-tl-")
_SABR = "https://sabr.org/bioproj/person/Ted-Lewis/"
_GAME = "https://sabr.org/gamesproj/game/july-27-1901-bostons-ted-lewis-throws-11-innings-of-relief-in-loss-to-white-sox/"
_UNH = "https://unhmagazine.unh.edu/sp12/historypage.html"
_HIST = "https://archive.org/details/historyofunivers1941univ"
_CARY = "https://archive.org/details/universityofmass00cary"
_NAT = "https://nation.cymru/culture/city-with-long-welsh-history-gearing-up-for-north-american-festival-of-wales"
_MW = "https://www.measuringworth.com/datasets/exchangeglobal/"

FIGS = {
    "tl-mach": fig("Central Machynlleth, June 2016.jpg", "Celuici", SA4,
        "The middle of Machynlleth. Ted Lewis was born in the town on Christmas Day 1872 and left it when he was eight",
        "Canol Machynlleth. Ganed Ted Lewis yn y dref ar Ddydd Nadolig 1872, a gadawodd hi’n wyth oed", 1280, 853),
    "tl-street": fig("Machynlleth - geograph.org.uk - 8416251.jpg", "Peter McDermott", SA2,
        "Shops and houses on a wide street in Machynlleth. In 1849 Samuel Lewis praised the wide streets of the town",
        "Siopau a thai ar stryd lydan ym Machynlleth. Yn 1849 canmolodd Samuel Lewis strydoedd llydan y dref", 640, 360),
}

CITES = dict([
    _src("sabr", "Rory Costello, SABR", "Rory Costello, SABR", "Ted Lewis", "Rory Costello, Society for American Baseball Research", "Rory Costello, Society for American Baseball Research",
         "His parents, Utica, the colleges, the Boston years, Frost’s words at the memorial, and his last spring.",
         "Ei rieni, Utica, y colegau, blynyddoedd Boston, geiriau Frost yn y cyfarfod coffa, a’i wanwyn olaf.", _SABR),
    _src("game", "Bill Nowlin, SABR, 2025", "Bill Nowlin, SABR, 2025", "July 27, 1901: Boston’s Ted Lewis throws 11 innings of relief in loss to White Sox",
         "Bill Nowlin, Society for American Baseball Research, 23 July 2025", "Bill Nowlin, Society for American Baseball Research, 23 Gorffennaf 2025",
         "The thirteen innings at Chicago, his wins year by year, and the curveball lesson.", "Y tri batiad ar ddeg yn Chicago, ei fuddugoliaethau fesul blwyddyn, a’r wers ar bêl grom.", _GAME),
    _src("unh", "UNH Magazine, 2012", "UNH Magazine, 2012", "Never on Sunday", "Mark C. N. Sullivan, UNH Magazine, spring 2012", "Mark C. N. Sullivan, UNH Magazine, gwanwyn 2012",
         "The Pitching Professor, the girl who came late, the letters, and Frost on the cushion of air.", "Yr Athro a daflai, y ferch a ddaeth yn hwyr, y llythyrau, a Frost ar y glustog o aer.", _UNH),
    _src("hist", "History of the University of New Hampshire, 1941", "Hanes Prifysgol New Hampshire, 1941", "History of the University of New Hampshire, 1866–1941",
         "University of New Hampshire, Durham, 1941", "Prifysgol New Hampshire, Durham, 1941",
         "His presidency, the Depression, the Lewis Fields, and the clause about Sundays.", "Ei gyfnod yn llywydd, y Dirwasgiad, Caeau Lewis, a’r cymal am y Sul.", _HIST),
    _src("cary", "Harold Whiting Cary, 1962", "Harold Whiting Cary, 1962", "The University of Massachusetts: A History of One Hundred Years", "Harold Whiting Cary, University of Massachusetts, 1962", "Harold Whiting Cary, Prifysgol Massachusetts, 1962",
         "Dean, acting president and president at Amherst, and why he left.", "Deon, llywydd dros dro a llywydd yn Amherst, a pham yr ymadawodd.", _CARY),
    _src("nat", "Nation.Cymru", "Nation.Cymru", "City with long Welsh history gearing up for North American Festival of Wales", "Nation.Cymru", "Nation.Cymru",
         "Utica, its St David’s Society, and the festival held there.", "Utica, ei Chymdeithas Dewi Sant, a’r ŵyl a gynhaliwyd yno.", _NAT),
    _src("mw", "MeasuringWorth", "MeasuringWorth", "Exchange rates between the United States dollar and the pound", "MeasuringWorth", "MeasuringWorth",
         "The average rates for 1893, 1927 and 1935, by which the dollars on this page are turned into pounds.", "Cyfraddau cyfartalog 1893, 1927 a 1935, a ddefnyddiwyd i droi doleri’r dudalen hon yn bunnoedd.", _MW),  # pounds-ok: the exchange rate itself
])

TITLE = "Ted Lewis: From Machynlleth to the First Boston Red Sox"
TITLE_CY = "Ted Lewis: O Fachynlleth i Dîm Cyntaf y Boston Red Sox"

P_EN = _own([
    "At a ball game in Richfield Springs, New York, in the 1890s, the first batter was at his place and the pitcher was facing him. The pitcher was a student. He had promised a young woman called Margaret Williams that he would meet her at the ground and take her to her seat, and she was late. Now he saw her. He dropped the ball, walked off the field and showed her to her place, while everybody waited. His captain thought that he had gone mad. When he came back the crowd gave him a great hand.[[sabr,unh]]",
    "The young man was Edward Morgan Lewis, known as Ted, and he had been born in Machynlleth. Margaret Williams became his wife.[[sabr]] He won ninety-four games as a pitcher in the major leagues of America, and played in the first team of the club that is now the Boston Red Sox. He was president of two colleges.[[sabr,game]] And for twenty years he was a friend of the poet Robert Frost, who said that it had all begun at an eisteddfod.[[sabr]]",
    "|| Who | Edward Morgan Lewis, called Ted",
    "|| Born | Machynlleth, Christmas Day 1872",
    "|| Died | Durham, New Hampshire, at midnight on 23 May 1936, aged 63",
    "|| Pitched for | Boston in the National League, 1896–1900; the Boston Americans, 1901",
    "|| Record | 94 wins and 64 losses",
    "|| President of | Massachusetts Agricultural College, 1926–27; the University of New Hampshire, 1927–36",
    "|| Named after him | The Lewis Fields, Durham, New Hampshire",
    "## Christmas Day in Machynlleth",
    "His parents were John C. Lewis and Jane Davies Lewis.[[sabr]] Machynlleth was then a market town of a little more than two thousand people, in the lower valley of the Dyfi, about ten miles from the sea.[[game]] Samuel Lewis, who described it in 1849, liked its wide streets and its neat houses, and the ring of mountains round it. Flannel was made there, and the weavers worked at home. There was a market every Wednesday.[[cite:f12a-lewis-machynlleth]]",
    "!! tl-street",
    "It was also the place where Owain Glyndŵr held a parliament in 1404, with four men from every cantref in Wales.[[cite:t3pc-brad-mach]] The American who wrote about Ted Lewis for the baseball historians in 2025 gave the town its proper title. It is known, he told his readers, as the Ancient Capital of Wales.[[game]]",
    "!! tl-mach",
    "-> town-machynlleth.html | Machynlleth, where Glyndŵr held his parliament",
    "The boy lived there until he was eight. Then the family went to America.[[sabr]]",
    "## The Banks of the Canal",
    "They settled in Utica, in the state of New York, by the side of the Erie Canal. There was not much money. Ted delivered groceries for the shop on the corner, and earned about a shilling (a quarter of a dollar), and if he broke a bottle of ketchup it came out of his wages. He was a bundle boy in a department store. He was a surveyor’s helper. He borrowed school books, and read them in the evening by the light of a lamp.[[sabr,mw]]",
    "They were not alone there. Utica was a place where the Cymry (the Welsh) had been settling for a long time, and it has not forgotten it. The city still has its Saint David’s Society. The great yearly gathering of the Welsh of North America has been held there five times, with an eisteddfod, and hymn-singing in a church on Washington Street, and a tour of the Welsh chapels in the country round about.[[nat]]",
    "## The Bard Who Came From Wales",
    "One day Ted went with his father to an eisteddfod at Utica. He was still small. We have the story from Robert Frost, who had it from him. The contest was in poetry. A bard had been brought over from Wales to judge it, and he gave his decision, and said the kind things that judges say. Then he asked that the winner, whoever he was, should stand up and let himself be seen.[[sabr]]",
    "‘The little “Ted” Lewis sitting there beside his father,’ Frost said, ‘looked up and saw his father rise as the victor. So poetry to him was prowess from that time on, just as baseball was prowess, as running was prowess. And it was our common ground.’[[sabr]]",
    "-> story-eisteddfod.html | The story of the eisteddfod",
    "Anybody who has been to an eisteddfod will know that moment. The people wait, and look round, and somebody gets up. In this case it was a man who had come over the sea from Machynlleth to look for a living, and his son was sitting next to him.",
    "## Postman, Clerk and Janitor",
    "By saving what he could he put together about £10 (50 dollars), and with that he entered Marietta College, in Ohio. He paid for the rest of it by working as a letter carrier, a hotel clerk and a janitor. In the autumn of 1893 he moved to Williams College, among the hills in the west of Massachusetts.[[sabr,mw]]",
    "He did well there at everything. The students gave a cup each year to the man they thought most of. Lewis had thirty-two votes, and nobody else had more than four.[[sabr]] He was captain of the baseball team in his last year, and in one of his seasons with it Williams beat Yale, Harvard and Princeton.[[hist]] In 1895 he won all eight of his games against the colleges of Amherst and Dartmouth. When Williams met Amherst in 1896 Captain Ted’s photograph was on the front of the card.[[sabr]]",
    "He took his degree that summer. He wanted to go on and take another, and that would cost money.[[unh]] So he signed as a pitcher for Boston, who had the best team in the National League. The pitcher is the man who throws the ball at the batter, and more hangs upon him than upon anybody else in the side.",
    "## Parson Lewis",
    "Professional baseball in the 1890s was a rough trade. There was fighting and cheating, and the players had sharp spikes on their boots and tobacco in their cheeks. Ted Lewis had thought seriously of becoming a minister. He did not drink. He read his Bible every day, and he asked the other men to come with him to prayer meetings.[[sabr,unh]] He would not play on Sundays, and it was written in his contracts that he need not.[[hist]] They called him Parson Lewis.[[unh]]",
    "One might have expected them to laugh at him. ‘Instead,’ said Damon Hall, who had been at college with him, ‘they took him to their hearts.’[[sabr]]",
    "He could pitch, for one thing. In his first season he won only one game and lost four. In 1897 he won twenty-one and lost twelve. In 1898 he won twenty-six and lost eight, which was the best rate of winning in the whole League. Boston finished first in both those years.[[game]] Tim Murnane, who had been a player himself and wrote for the Boston Globe, called him ‘a superb pitcher, with great curves and fine speed, both of which he used with rare judgment’. It was doubtful, Murnane thought, if good, clean sport had ever had a more earnest and successful man in it.[[sabr]]",
    "All this time he was still a student. He took his master’s degree at Williams in June 1899, in a summer in which he won seventeen games for Boston.[[game]] He also coached the baseball team at Harvard, from 1897 to 1901.[[hist]]",
    "## The First Season of the Red Sox",
    "In 1901 a new competition was started, the American League, and it took players from the old one. Boston had a side in it called the Americans. They are the Red Sox now. Lewis went over to them, and so he was the first man born outside North America to play for that club.[[game]]",
    "He won his first match for them on 2 May, 1901, by 23 runs to 12. After it the Globe remarked that he ‘did not pitch gilt-edge ball by any means’.[[game]]",
    "But the game that is remembered is one he lost. On 27 July Boston were playing in Chicago, before a crowd so big that a couple of thousand people had been turned away. The first Boston pitcher gave up five runs before he had got through one innings. They sent for Lewis. Two more runs came through mistakes in the field, and then Chicago could do nothing with him, while Boston crept back, and he made two hits of his own to help them. At seven each they went into extra innings. It was nearly dark when a Chicago man hit the ball a little way along the ground, and the throw went astray under the seats, and he ran all the way round. The game had gone to thirteen innings.[[game]]",
    "Lewis had pitched eleven of them, coming on as a substitute. No substitute has ever pitched more for the Red Sox in a single game. One other man has pitched as many, in 1919, also at Chicago. That was Babe Ruth.[[game]]",
    "In August a crowd of Boston people ran on to the field to get at the umpire, Joe Cantillon, whose decisions they did not like. Lewis helped to rescue him.[[sabr]] In his last game of all he allowed the other side only two hits. ‘Parson Lewis is closing his career in a blaze of glory,’ said the Globe.[[sabr]] He was twenty-eight years old. He left baseball that autumn and went off to New York, to teach elocution at Columbia University.[[sabr]]",
    "## A Leek at North Adams",
    "Before long Williams asked him back, and he taught the art of public speaking there for eight years.[[sabr]] It was a proper trade for a boy out of the eisteddfod. In 1910 the Welsh people of that part of Massachusetts formed a society, and they made him its president. For many years afterwards, wherever he was working, he went back to North Adams on the first of March, to speak to the Welsh on Saint David’s Day, and they waved their leeks at him.[[sabr]]",
    "In the same year he stood for Congress as a Democrat, in a district where Democrats did not win. ‘It may be that I am starting in on this campaign in the ninth inning with the score 9 to 0 against me,’ he said. ‘But if the odds are against me I’ll play the game out.’ He lost by only 736 votes.[[sabr]]",
    "In 1911 he went to teach at the Massachusetts Agricultural College at Amherst.[[sabr]] He was made dean in 1914, and whenever the college was without a president it was Lewis who was asked to take the chair. He took over from the autumn of 1924, and two years after that he was made president in full.[[cary,sabr]] The college was meant to teach farming. He believed, and he said, that its founders had wanted a young farmer to have a wide education too.[[cary]]",
    "It was a hard time to be in charge. Officials of the state had control over what the college bought and what it paid its teachers. Lewis told the trustees that patience had got them nothing. ‘The time has come for plain speaking and action,’ he said. He asked for new buildings, and was given about £7,800 (38,000 dollars) for improvements.[[cary,mw]] In 1927 he resigned, and as he went the college made him an honorary doctor of laws.[[sabr]] It has grown since into the University of Massachusetts, and a hall for its students was given the name of Lewis Hall.[[cary]]",
    "## Common Ground",
    "It was at Amherst, in 1916 or 1917, that he got to know Robert Frost.[[sabr,game]] Frost was newly come to fame then. He was teaching, as Lewis was, and he had once been the best pitcher in his school, and had dreamed of the major leagues.[[game]] Here was a man who had been there. And the man from the major leagues loved verse, and spoke it well. Ted Lewis gave the first reading in public of Frost’s poems.[[sabr,unh]]",
    "Frost asked for something in return. He wanted to be shown how to throw a ball that curves. ‘He let me into the secret of how he could make a ball behave when his arm was just right,’ he wrote long afterwards. ‘It may sound superstitious to the uninitiated, but he could push a cushion of air up ahead of it for it to slide off from any way it pleased.’[[unh]]",
    "They went on throwing a ball to each other in the back yard, and talking about poetry, till both of them were over sixty.[[sabr,unh]]",
    "## New Hampshire",
    "On 1 September 1927 Lewis became president of the University of New Hampshire, at Durham.[[hist]] He had sixteen hundred students. Two years later the great Depression began. The university gave back part of its income to help the state, and for four years its staff had to take less pay. Lewis went through everything it did and made each piece prove its worth. His chief aim was a higher standard of learning, and the university’s own history says that he succeeded. It came through the worst years without cutting what it did for its students.[[hist]]",
    "A graduate school was set up under him.[[sabr]] In his time too the university gained a fine chemistry building, a hospital of its own, and Scott Hall, with rooms for 120 women.[[hist]] He wrote to all sorts of people, and they answered. There are letters in the archives from Franklin D. Roosevelt and Woodrow Wilson, from Admiral Byrd the polar explorer, from Gene Tunney the boxer, and from Connie Mack, who managed the baseball team at Philadelphia.[[sabr,unh]]",
    "What he cared about most, among the buildings, had no roof. It was a great stretch of playing fields: six for football and other games, four for baseball, a running track, twenty tennis courts, and a stadium with more than five thousand seats. The work cost about £44,000 (218,000 dollars), and most of it was done by hand, on purpose, to give wages to as many men as possible in those years when there was no work. Students worked there too in the summer, and part of their pay was set against their fees.[[hist,mw]] The president had once swept floors to keep himself in college.",
    "## The Last Spring",
    "About 1934 his health began to fail. He had cancer. He went on climbing the stairs to his office. In February 1936 he had an operation, and he was well enough in the spring to go and see the first baseball game of the season. The students took heart. New Hampshire won.[[sabr]]",
    "He died at midnight on 23 May, at the age of sixty-three. They buried him three days later at Durham. The governor of the state was one of those who carried the coffin. So was Fred Tenney, who had played beside him for Boston nearly forty years before.[[sabr,unh]]",
    "That afternoon the whole university came together, and Robert Frost stood up and read to them. He read from Tennyson’s ‘In Memoriam’ and he read Walt Whitman’s ‘On the Beach at Night’, because those were the two poems that his friend had liked best. Then he told them about the eisteddfod. He had been afraid, he said, that the story might not be left for him to tell.[[sabr]]",
    "In October the playing fields were given his name. Mrs Lewis was there, and it was broadcast across New England.[[hist]] They are the Lewis Fields still.[[sabr]] Twenty years afterwards Frost was the most famous poet in America, and a magazine sent him to watch a great baseball match and write about it. In it he wrote about Ted Lewis.[[unh]]",
    "When there was trouble Lewis always used to put the same question to the people who worked with him. ‘Well,’ he would say, ‘what can we do to better the situation?’[[sabr]] He had been asking it since he carried groceries by the canal. The answers had taken him from one side of the ocean to the other. But when he told a friend how it all began, he did not speak of a ball ground or a college. He spoke of Welsh people sitting together in Utica, and a bard calling for the winner to stand, and his own father getting to his feet.[[sabr]]",
])

P_CY = _own([
    "Mewn gêm bêl-fas yn Richfield Springs, Efrog Newydd, yn y 1890au, roedd y batiwr cyntaf yn ei le a’r taflwr yn ei wynebu. Myfyriwr oedd y taflwr. Roedd wedi addo i ferch ifanc o’r enw Margaret Williams y byddai’n cwrdd â hi wrth y maes ac yn mynd â hi i’w sedd, ac roedd hi’n hwyr. Yn awr fe’i gwelodd. Gollyngodd y bêl, cerdded oddi ar y cae a’i thywys i’w lle, a phawb yn aros. Tybiai ei gapten ei fod wedi drysu. Pan ddaeth yn ôl cafodd gymeradwyaeth fawr gan y dorf.[[sabr,unh]]",
    "Edward Morgan Lewis oedd y dyn ifanc, Ted i bawb, ac ym Machynlleth y ganed ef. Daeth Margaret Williams yn wraig iddo.[[sabr]] Enillodd naw deg a phedair o gemau yn daflwr ym mhrif gynghreiriau America, a chwarae yn nhîm cyntaf y clwb a elwir heddiw y Boston Red Sox. Bu’n llywydd ar ddau goleg.[[sabr,game]] Ac am ugain mlynedd bu’n gyfaill i’r bardd Robert Frost, a ddywedodd mai mewn eisteddfod y dechreuodd y cyfan.[[sabr]]",
    "|| Pwy | Edward Morgan Lewis, a elwid yn Ted",
    "|| Ganed | Machynlleth, Dydd Nadolig 1872",
    "|| Bu farw | Durham, New Hampshire, ganol nos ar 23 Mai 1936, yn 63 oed",
    "|| Taflwr i | Boston yn y National League, 1896–1900; y Boston Americans, 1901",
    "|| Record | Ennill 94 a cholli 64",
    "|| Llywydd | Coleg Amaethyddol Massachusetts, 1926–27; Prifysgol New Hampshire, 1927–36",
    "|| Enwyd ar ei ôl | Caeau Lewis, Durham, New Hampshire",
    "## Dydd Nadolig ym Machynlleth",
    "John C. Lewis a Jane Davies Lewis oedd ei rieni.[[sabr]] Tref farchnad o ychydig dros ddwy fil o bobl oedd Machynlleth bryd hynny, yn rhan isaf Dyffryn Dyfi, tua deng milltir o’r môr.[[game]] Roedd Samuel Lewis, a’i disgrifiodd yn 1849, yn hoffi ei strydoedd llydan a’i thai taclus, a’r cylch o fynyddoedd o’i chwmpas. Gwneid gwlanen yno, a gweithiai’r gwehyddion gartref. Roedd marchnad bob dydd Mercher.[[cite:f12a-lewis-machynlleth]]",
    "!! tl-street",
    "Yno hefyd y cynhaliodd Owain Glyndŵr senedd yn 1404, a phedwar gŵr o bob cantref yng Nghymru ynddi.[[cite:t3pc-brad-mach]] Rhoddodd yr Americanwr a ysgrifennodd am Ted Lewis i haneswyr pêl-fas yn 2025 ei theitl priodol i’r dref. Fe’i hadwaenir, meddai wrth ei ddarllenwyr, fel Hen Brifddinas Cymru.[[game]]",
    "!! tl-mach",
    "-> town-machynlleth.html | Machynlleth, lle cynhaliodd Glyndŵr ei senedd",
    "Bu’r bachgen yn byw yno nes ei fod yn wyth oed. Yna aeth y teulu i America.[[sabr]]",
    "## Glannau’r Gamlas",
    "Ymgartrefasant yn Utica, yn nhalaith Efrog Newydd, ar lan Camlas Erie. Nid oedd llawer o arian. Cludai Ted nwyddau i’r siop ar y gornel, ac ennill tua swllt (chwarter doler), ac os torrai botel o saws tomato deuai’r gost o’i gyflog. Bu’n fachgen parseli mewn siop fawr. Bu’n was i dirfesurydd. Benthyciai lyfrau ysgol, a’u darllen gyda’r nos wrth olau lamp.[[sabr,mw]]",
    "Nid oeddent ar eu pennau eu hunain yno. Roedd Cymry wedi bod yn ymsefydlu yn Utica ers amser maith, ac nid yw’r lle wedi anghofio hynny. Mae gan y ddinas ei Chymdeithas Dewi Sant o hyd. Cynhaliwyd cyfarfod mawr blynyddol Cymry Gogledd America yno bum gwaith, ac eisteddfod yn rhan ohono, a chymanfa ganu mewn eglwys yn Washington Street, a thaith o amgylch capeli Cymreig y wlad o gwmpas.[[nat]]",
    "## Y Bardd a Ddaeth o Gymru",
    "Un diwrnod aeth Ted gyda’i dad i eisteddfod yn Utica. Un bach oedd ef o hyd. Gan Robert Frost y cawn yr hanes, ac ganddo yntau y cafodd Frost ef. Cystadleuaeth farddoniaeth oedd hi. Daethpwyd â bardd drosodd o Gymru i’w beirniadu, a rhoddodd ei ddyfarniad, a dweud y pethau caredig y mae beirniaid yn eu dweud. Yna gofynnodd i’r enillydd, pwy bynnag ydoedd, sefyll ar ei draed a gadael i bawb ei weld.[[sabr]]",
    "Edrychodd y Ted bach i fyny, meddai Frost, ac yntau’n eistedd wrth ochr ei dad, a gweld ei dad yn codi’n fuddugwr. Camp oedd barddoniaeth iddo o’r diwrnod hwnnw ymlaen, yn union fel yr oedd pêl-fas yn gamp, a rhedeg yn gamp. A dyna’r tir cyffredin rhwng y ddau ohonynt, meddai.[[sabr]]",
    "-> story-eisteddfod.html | Hanes yr eisteddfod",
    "Bydd pawb a fu mewn eisteddfod yn adnabod yr eiliad honno. Mae’r bobl yn aros, ac yn edrych o’u cwmpas, ac mae rhywun yn codi. Y tro hwn, dyn oedd ef a ddaethai dros y môr o Fachynlleth i chwilio am fywoliaeth, ac roedd ei fab yn eistedd wrth ei ymyl.",
    "## Postmon, Clerc a Gofalwr",
    "Drwy gynilo hynny a allai casglodd tua £10 (50 doler), a chyda hynny aeth i Goleg Marietta, yn Ohio. Talodd am y gweddill drwy weithio’n bostmon, yn glerc mewn gwesty ac yn ofalwr adeilad. Yn hydref 1893 symudodd i Goleg Williams, ymhlith y bryniau yng ngorllewin Massachusetts.[[sabr,mw]]",
    "Gwnaeth yn dda ym mhopeth yno. Rhoddai’r myfyrwyr gwpan bob blwyddyn i’r dyn y meddylient fwyaf ohono. Cafodd Lewis 32 o bleidleisiau, ac ni chafodd neb arall fwy na phedair.[[sabr]] Ef oedd capten y tîm pêl-fas yn ei flwyddyn olaf, ac yn un o’i dymhorau gyda’r tîm curodd Williams Yale, Harvard a Princeton.[[hist]] Yn 1895 enillodd bob un o’i wyth gêm yn erbyn colegau Amherst a Dartmouth. Pan gyfarfu Williams ag Amherst yn 1896 llun Capten Ted oedd ar flaen y cerdyn.[[sabr]]",
    "Cafodd ei radd yr haf hwnnw. Roedd am fynd ymlaen i ennill un arall, a byddai hynny’n costio.[[unh]] Felly arwyddodd yn daflwr i Boston, y tîm gorau yn y National League. Y taflwr yw’r dyn sy’n taflu’r bêl at y batiwr, ac mae mwy yn dibynnu arno ef nag ar neb arall yn y tîm.",
    "## Y Person Lewis",
    "Crefft arw oedd pêl-fas proffesiynol yn y 1890au. Roedd ymladd a thwyllo, a phigau miniog ar esgidiau’r chwaraewyr a thybaco yn eu bochau. Roedd Ted Lewis wedi meddwl o ddifrif am fynd yn weinidog. Nid oedd yn yfed. Darllenai ei Feibl bob dydd, a gofynnai i’r dynion eraill ddod gydag ef i gyfarfodydd gweddi.[[sabr,unh]] Ni chwaraeai ar y Sul, ac roedd wedi’i ysgrifennu yn ei gytundebau nad oedd raid iddo.[[hist]] ‘Parson Lewis’ oedd eu henw arno.[[unh]]",
    "Gellid disgwyl iddynt chwerthin am ei ben. Yn lle hynny, meddai Damon Hall, a fuasai yn y coleg gydag ef, cymerasant ef i’w calonnau.[[sabr]]",
    "Gallai daflu, yn un peth. Yn ei dymor cyntaf un gêm yn unig a enillodd, a cholli pedair. Yn 1897 enillodd un ar hugain a cholli deuddeg. Yn 1898 enillodd chwech ar hugain a cholli wyth, y gyfradd orau yn yr holl gynghrair. Boston oedd ar y brig yn y ddwy flynedd hynny.[[game]] Dywedodd Tim Murnane, a fuasai’n chwaraewr ei hun ac a ysgrifennai i’r Boston Globe, ei fod yn daflwr gwych, â phêl grom ragorol a chyflymder da, a’i fod yn defnyddio’r ddau â barn anghyffredin. Amheuai Murnane a fu neb mwy diffuant na mwy llwyddiannus erioed mewn chwaraeon da a glân.[[sabr]]",
    "Myfyriwr oedd ef o hyd drwy hyn i gyd. Cafodd ei radd meistr yn Williams ym Mehefin 1899, mewn haf pan enillodd ddwy gêm ar bymtheg i Boston.[[game]] Bu hefyd yn hyfforddi tîm pêl-fas Harvard, o 1897 hyd 1901.[[hist]]",
    "## Tymor Cyntaf y Red Sox",
    "Yn 1901 dechreuwyd cystadleuaeth newydd, yr American League, a chymerodd chwaraewyr oddi ar yr hen un. Roedd gan Boston dîm ynddi o’r enw yr Americans. Y Red Sox ydynt heddiw. Aeth Lewis atynt, ac felly ef oedd y dyn cyntaf a aned y tu allan i Ogledd America i chwarae i’r clwb hwnnw.[[game]]",
    "Enillodd ei gêm gyntaf iddynt ar 2 Mai 1901, o 23 rhediad i 12. Wedyn sylwodd y Globe nad oedd wedi taflu’n berffaith o bell ffordd.[[game]]",
    "Ond gêm a gollodd yw’r un a gofir. Ar 27 Gorffennaf roedd Boston yn chwarae yn Chicago, gerbron torf mor fawr nes bod rhyw ddwy fil o bobl wedi’u troi ymaith. Ildiodd taflwr cyntaf Boston bum rhediad cyn iddo orffen un batiad. Galwasant am Lewis. Daeth dau rediad arall drwy gamgymeriadau yn y maes, ac yna ni allai Chicago wneud dim ag ef, tra oedd Boston yn cripian yn ôl, a thrawodd yntau’r bêl yn dda ddwywaith i’w helpu. Yn saith yr un aethant i fatiadau ychwanegol. Roedd hi bron yn dywyll pan drawodd un o ddynion Chicago y bêl ychydig ffordd ar hyd y llawr, ac aeth y tafliad ar gyfeiliorn o dan y seddau, a rhedodd yntau’r holl ffordd o amgylch. Roedd y gêm wedi mynd i dri batiad ar ddeg.[[game]]",
    "Roedd Lewis wedi taflu mewn un ar ddeg ohonynt, ac yntau’n eilydd. Nid oes yr un eilydd erioed wedi taflu mewn mwy o fatiadau i’r Red Sox mewn un gêm. Mae un dyn arall wedi taflu mewn cynifer, yn 1919, yn Chicago hefyd. Babe Ruth oedd hwnnw.[[game]]",
    "Ym mis Awst rhedodd tyrfa o bobl Boston i’r cae i gael gafael ar y dyfarnwr, Joe Cantillon, am nad oeddent yn hoffi ei benderfyniadau. Helpodd Lewis i’w achub.[[sabr]] Yn ei gêm olaf un ni adawodd i’r tîm arall daro’r bêl yn llwyddiannus ond dwywaith. Mae’r Person Lewis yn cau ei yrfa mewn fflam o ogoniant, meddai’r Globe.[[sabr]] Wyth ar hugain oed ydoedd. Gadawodd bêl-fas yr hydref hwnnw a mynd i Efrog Newydd, i ddysgu llefaru ym Mhrifysgol Columbia.[[sabr]]",
    "## Cennin yn North Adams",
    "Cyn hir gofynnodd Williams amdano’n ôl, a bu’n dysgu crefft siarad cyhoeddus yno am wyth mlynedd.[[sabr]] Roedd yn waith addas i fachgen o’r eisteddfod. Yn 1910 ffurfiodd Cymry’r rhan honno o Massachusetts gymdeithas, a’i wneud ef yn llywydd arni. Am flynyddoedd lawer wedyn, lle bynnag y gweithiai, âi’n ôl i North Adams ar y cyntaf o Fawrth, i annerch y Cymry ar Ddydd Gŵyl Dewi, a chwifient eu cennin ato.[[sabr]]",
    "Yr un flwyddyn safodd dros y Democratiaid am sedd yn y Gyngres, mewn ardal lle nad oedd Democratiaid yn ennill. Efallai ei fod yn dechrau’r ymgyrch hon yn y nawfed batiad, meddai, a’r sgôr yn 9 i 0 yn ei erbyn, ond byddai’n chwarae’r gêm i’r pen. Dim ond o 736 o bleidleisiau y collodd.[[sabr]]",
    "Yn 1911 aeth i ddysgu yng Ngholeg Amaethyddol Massachusetts yn Amherst.[[sabr]] Gwnaed ef yn ddeon yn 1914, a phryd bynnag y byddai’r coleg heb lywydd, i Lewis y gofynnid gymryd y gadair. Cymerodd yr awenau o hydref 1924, a dwy flynedd wedi hynny gwnaed ef yn llywydd llawn.[[cary,sabr]] Dysgu ffermio oedd diben y coleg. Credai ef, a dywedodd hynny, fod ei sylfaenwyr am i ffermwr ifanc gael addysg eang hefyd.[[cary]]",
    "Roedd yn adeg galed i fod wrth y llyw. Swyddogion y dalaith a reolai’r hyn a brynai’r coleg a’r hyn a dalai i’w athrawon. Dywedodd Lewis wrth yr ymddiriedolwyr nad oedd amynedd wedi ennill dim iddynt. Roedd yn bryd siarad yn blaen a gweithredu, meddai. Gofynnodd am adeiladau newydd, a rhoddwyd iddo tua £7,800 (38,000 o ddoleri) at welliannau.[[cary,mw]] Yn 1927 ymddiswyddodd, ac wrth iddo fynd gwnaeth y coleg ef yn ddoethur anrhydeddus yn y cyfreithiau.[[sabr]] Tyfodd y coleg wedyn yn Brifysgol Massachusetts, a rhoddwyd yr enw Lewis Hall ar neuadd i’w myfyrwyr.[[cary]]",
    "## Tir Cyffredin",
    "Yn Amherst, yn 1916 neu yn 1917, y daeth i adnabod Robert Frost.[[sabr,game]] Newydd ddod yn enwog yr oedd Frost bryd hynny. Athro oedd yntau, fel Lewis, a buasai unwaith yn daflwr gorau ei ysgol, a breuddwydio am y prif gynghreiriau.[[game]] Dyma ddyn a fuasai yno. Ac roedd y dyn o’r prif gynghreiriau yn caru barddoniaeth, ac yn ei llefaru’n dda. Ted Lewis a roddodd y darlleniad cyhoeddus cyntaf o gerddi Frost.[[sabr,unh]]",
    "Gofynnodd Frost am rywbeth yn ôl. Roedd am gael dysgu taflu pêl sy’n troi yn yr awyr. Cafodd wybod gan Lewis, ysgrifennodd ymhen blynyddoedd maith, y gyfrinach sut i wneud i bêl ymddwyn pan fyddai ei fraich yn union iawn. Gallai swnio fel ofergoel i’r sawl na ŵyr, meddai, ond medrai Lewis wthio clustog o aer o’i blaen, iddi lithro oddi arni i ba gyfeiriad bynnag y mynnai.[[unh]]",
    "Daliasant i daflu pêl at ei gilydd yn yr iard gefn, a siarad am farddoniaeth, nes bod y ddau dros eu trigain.[[sabr,unh]]",
    "## New Hampshire",
    "Ar 1 Medi 1927 daeth Lewis yn llywydd Prifysgol New Hampshire, yn Durham.[[hist]] Roedd ganddo un cant ar bymtheg o fyfyrwyr. Ymhen dwy flynedd dechreuodd y Dirwasgiad mawr. Rhoddodd y brifysgol ran o’i hincwm yn ôl i helpu’r dalaith, ac am bedair blynedd bu’n rhaid i’w staff fyw ar lai o gyflog. Aeth Lewis drwy bopeth a wnâi a mynnu bod pob darn yn profi ei werth. Safon uwch o ddysg oedd ei brif nod, a dywed hanes y brifysgol ei hun iddo lwyddo. Daeth drwy’r blynyddoedd gwaethaf heb gwtogi ar yr hyn a wnâi dros ei myfyrwyr.[[hist]]",
    "Sefydlwyd ysgol i raddedigion yn ei gyfnod.[[sabr]] Yn ei amser ef hefyd cafodd y brifysgol adeilad cemeg gwych, ysbyty bach iddi ei hun, a Scott Hall, â lle i 120 o ferched.[[hist]] Ysgrifennai at bob math o bobl, ac atebent. Mae llythyrau yn yr archifau gan Franklin D. Roosevelt a Woodrow Wilson, gan y Llyngesydd Byrd, fforiwr y pegynau, gan Gene Tunney y paffiwr, a chan Connie Mack, rheolwr y tîm pêl-fas yn Philadelphia.[[sabr,unh]]",
    "Roedd yr hyn a oedd agosaf at ei galon, ymhlith yr adeiladau, heb do. Maes chwarae enfawr oedd ef: chwe chae at bêl-droed a gemau eraill, pedwar at bêl-fas, trac rhedeg, ugain cwrt tennis, a stadiwm â mwy na phum mil o seddau. Costiodd y gwaith tua £44,000 (218,000 o ddoleri), ac â llaw y gwnaed y rhan fwyaf ohono, a hynny’n fwriadol, er mwyn rhoi cyflog i gynifer o ddynion ag y gellid yn y blynyddoedd hynny pan nad oedd gwaith. Bu myfyrwyr yn gweithio yno hefyd yn yr haf, a rhan o’u tâl yn mynd at eu ffioedd.[[hist,mw]] Roedd y llywydd wedi sgubo lloriau unwaith i’w gynnal ei hun yn y coleg.",
    "## Y Gwanwyn Olaf",
    "Tua 1934 dechreuodd ei iechyd ballu. Roedd canser arno. Daliodd i ddringo’r grisiau i’w swyddfa. Yn Chwefror 1936 cafodd lawdriniaeth, ac roedd yn ddigon da yn y gwanwyn i fynd i weld gêm bêl-fas gyntaf y tymor. Cododd calonnau’r myfyrwyr. New Hampshire a enillodd.[[sabr]]",
    "Bu farw ganol nos ar 23 Mai, yn dair a thrigain oed. Claddwyd ef dridiau’n ddiweddarach yn Durham. Roedd llywodraethwr y dalaith yn un o’r rhai a gariodd yr arch. Felly hefyd Fred Tenney, a fuasai’n chwarae wrth ei ochr i Boston bron ddeugain mlynedd ynghynt.[[sabr,unh]]",
    "Y prynhawn hwnnw daeth y brifysgol gyfan ynghyd, a safodd Robert Frost ar ei draed a darllen iddynt. Darllenodd o ‘In Memoriam’ Tennyson, a darllenodd ‘On the Beach at Night’ gan Walt Whitman, am mai’r ddwy gerdd hynny oedd orau gan ei gyfaill. Yna adroddodd hanes yr eisteddfod wrthynt. Bu arno ofn, meddai, na fyddai’r stori’n cael ei gadael iddo ef i’w hadrodd.[[sabr]]",
    "Ym mis Hydref rhoddwyd ei enw ar y caeau chwarae. Roedd Mrs Lewis yno, a darlledwyd y cyfan ar draws New England.[[hist]] Caeau Lewis ydynt o hyd.[[sabr]] Ymhen ugain mlynedd Frost oedd bardd enwocaf America, ac anfonodd cylchgrawn ef i wylio gêm bêl-fas fawr ac ysgrifennu amdani. Ynddo ysgrifennodd am Ted Lewis.[[unh]]",
    "Pan fyddai helynt, yr un cwestiwn a ofynnai Lewis bob amser i’r bobl a weithiai gydag ef. Wel, meddai, beth allwn ni ei wneud i wella pethau?[[sabr]] Bu’n ei ofyn er pan gludai nwyddau ar lan y gamlas. Roedd yr atebion wedi mynd ag ef o un ochr i’r cefnfor i’r llall. Ond pan ddywedodd wrth gyfaill sut y dechreuodd y cyfan, nid am faes pêl-fas na choleg y soniodd. Soniodd am Gymry’n eistedd gyda’i gilydd yn Utica, a bardd yn galw ar yr enillydd i sefyll, a’i dad ei hun yn codi ar ei draed.[[sabr]]",
])

STORY = dict(id="ted-lewis-machynlleth-baseball", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-machynlleth.html", "Machynlleth", "Machynlleth"), ("story-eisteddfod.html", "The Eisteddfod", "Yr Eisteddfod")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Ted Lewis was born in Machynlleth on Christmas Day 1872. He won ninety-four games as a baseball pitcher in America, never played on a Sunday, became president of two colleges, and taught the poet Robert Frost to throw a curveball.",
  sumCy="Ganed Ted Lewis ym Machynlleth ar Ddydd Nadolig 1872. Enillodd naw deg a phedair o gemau’n daflwr pêl-fas yn America, ni chwaraeodd erioed ar y Sul, daeth yn llywydd dau goleg, a dysgodd y bardd Robert Frost i daflu pêl grom.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"ted-lewis-machynlleth-baseball": dict(cy_slug="ted-lewis-machynlleth-pel-fas", picture="c:Central Machynlleth, June 2016.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Rory Costello", "Ted Lewis", "Society for American Baseball Research, BioProject",
       "His whole life, with Robert Frost’s words about the eisteddfod.", "Ei fywyd cyfan, gyda geiriau Robert Frost am yr eisteddfod.", _SABR),
      (_O, "Bill Nowlin", "July 27, 1901: Boston’s Ted Lewis throws 11 innings of relief in loss to White Sox", "Society for American Baseball Research, 23 July 2025",
       "The game at Chicago, and his seasons.", "Y gêm yn Chicago, a’i dymhorau.", _GAME),
      (_O, "Mark C. N. Sullivan", "Never on Sunday", "UNH Magazine, spring 2012",
       "Parson Lewis, and the friendship with Frost.", "Parson Lewis, a’r cyfeillgarwch â Frost.", _UNH),
      (_O, "University of New Hampshire", "History of the University of New Hampshire, 1866–1941", "Durham, New Hampshire, 1941",
       "His nine years as president.", "Ei naw mlynedd yn llywydd.", _HIST),
      (_B, "Harold Whiting Cary", "The University of Massachusetts: A History of One Hundred Years", "Amherst, 1962",
       "His years at Amherst.", "Ei flynyddoedd yn Amherst.", _CARY),
      (_W, "Nation.Cymru", "City with long Welsh history gearing up for North American Festival of Wales", "Nation.Cymru",
       "The Welsh of Utica.", "Cymry Utica.", _NAT),
    ])}
