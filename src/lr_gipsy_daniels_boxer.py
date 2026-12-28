"""Gipsy Daniels of Llanelli, light-heavyweight champion: a long read (story-gipsy-daniels-boxer.html, /en/long-reads/gipsy-daniels-boxer,
/cy/erthyglau/gipsy-daniels-bocsiwr). For 9 February 2027.

Read for this page (no Wikipedia): Welsh Boxers (Welsh Boxing Hall of Fame), Gipsy Daniels and Frank Moody; Welsh Sports Hall of Fame; Boxing News,
Alex Daley, 3 July 2020, and its two older features (The Brit who beat Schmeling; the demise of the boxing booth); Big Red Book on This Is Your Life;
Dictionary of Welsh Biography (Jack Scarrott); People’s Collection Wales (Frank Moody); PBS American Experience; Deutsches Historisches Museum, LeMO;
View from the Mirror (The Ring); The Henson Journals (Bottomley); Greyhound Racing Times; Llanelli Community Heritage.
The sources differ on: the date of birth (all the open ones read give 1903 only; 9 February is on Wikipedia and its copies, from his birth certificate as
printed by Tony Lee, 2009, a book not seen: so the page says 1903); Llanelli or Newport (Llanelli: Welsh Boxers explains the mistake); the number of
contests (158 or 165: the page says about 160); the date of death (28 May 1967 in Boxing News, June elsewhere: the page says 1967); the hall for the Berry
fight (National Sporting Club or Albert Hall: the page says London); the city of the knockout (Berlin in one older feature, Frankfurt in the other four:
Frankfurt); how he lost the British title (stripped, or vacated) and when: Moody held it by the end of 1927 (People’s Collection Wales).
"""
from lrkit import SA2, fig, sources

SA3DE = ("CC BY-SA 3.0 de", "https://creativecommons.org/licenses/by-sa/3.0/de/deed.en")

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gd-")
_WB = "https://welshboxers.com/hall-of-fame/gipsy-daniels/"
_WM = "https://welshboxers.com/hall-of-fame/frank-moody/"
_SH = "https://welsh-sports-hall-of-fame.wales/?p=1286"
_BN = "https://boxingnewsonline.net/features/the-briton-who-knocked-out-max-schmeling/"
_BB = "https://boxingnewsonline.net/features/the-brit-who-beat-schmeling/"
_BO = "https://boxingnewsonline.net/features/yesterdays-heroes-the-demise-of-the-boxing-booth/"
_TL = "https://www.bigredbook.info/freddie_mills.html"
_SC = "https://biography.wales/article/s12-SCAR-JOH-1870"
_PC = "https://www.peoplescollection.wales/items/201"
_PB = "https://www.pbs.org/wgbh/americanexperience/features/fight-max-schmeling-1905-2005/"
_DH = "https://www.dhm.de/lemo/biografie/max-schmeling"
_RI = "https://blackcablondon.net/2013/02/04/from-prayer-to-palestra-the-ring-at-blackfriars"
_HJ = "https://henson.durham.ac.uk/people/person4140"
_GR = "https://greyhoundracingtimes.co.uk/2019/01/01/cardiff-white-city/"
_LL = "https://llanellich.org.uk/files/488-women-in-the-tinplate-industry"

FIGS = {
    "gd-llanelli": fig("Grade II listed Llanelli Town Hall (geograph 3054862).jpg", "Jaggery", SA2,
        "The town hall at Llanelli, the town where Gipsy Daniels was born in 1903", "Neuadd y Dref, Llanelli, y dref lle y ganed Gipsy Daniels yn 1903", 640, 480),
    "gd-schmeling": fig("Bundesarchiv Bild 102-10055, Berlin, Max Schmeling auf dem Centralflughafen.jpg", "Bundesarchiv, Bild 102-10055 / Georg Pahl", SA3DE,
        "Max Schmeling at the airport in Berlin in July 1930, the summer he became champion of the world", "Max Schmeling yn y maes awyr yn Berlin ym mis Gorffennaf 1930, yr haf y daeth yn bencampwr y byd", 500, 331),
}

CITES = dict([
    _src("wb", "Welsh Boxing Hall of Fame, Gipsy Daniels", "Oriel Anfarwolion Bocsio Cymru, Gipsy Daniels", "Gipsy Daniels", "Welsh Boxers (Welsh Boxing Hall of Fame)", "Welsh Boxers (Welsh Boxing Hall of Fame)",
         "Born in Llanelli in 1903, one of 13 children of a Wales rugby forward; Johnston and the curtain rings; the two fights with Schmeling; 15,000 at the Welsh White City.",
         "Ganed yn Llanelli yn 1903, un o 13 o blant blaenwr rygbi Cymru; Johnston a’r modrwyau llenni; y ddwy ornest â Schmeling; 15,000 yn y Welsh White City.", _WB),
    _src("wm", "Welsh Boxing Hall of Fame, Frank Moody", "Oriel Anfarwolion Bocsio Cymru, Frank Moody", "Frank Moody", "Welsh Boxers (Welsh Boxing Hall of Fame)", "Welsh Boxers (Welsh Boxing Hall of Fame)",
         "The Pontypridd Puncher: an early win over Daniels, 52 fights in North America, Harry Greb, and the title that Daniels had held.",
         "Y Pontypridd Puncher: buddugoliaeth gynnar dros Daniels, 52 gornest yng Ngogledd America, Harry Greb, a’r teitl a fu gan Daniels.", _WM),
    _src("sh", "Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru", "‘Gipsy’ Daniels KOs Max Schmeling", "Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru",
         "Frankfurt, Saturday 25 February 1928; his father David Daniel; a career from 1919 to 1938; the Welsh, British and Commonwealth titles.",
         "Frankfurt, dydd Sadwrn 25 Chwefror 1928; ei dad David Daniel; gyrfa o 1919 hyd 1938; teitlau Cymru, Prydain a’r Gymanwlad.", _SH),
    _src("bn", "Boxing News, 3 July 2020", "Boxing News, 3 Gorffennaf 2020", "The Briton who knocked out Max Schmeling", "Alex Daley, Boxing News", "Alex Daley, Boxing News",
         "The name and the photograph in New York, the John Bull Boys, the dates of 1927, the booth, and Plymouth.",
         "Yr enw a’r llun yn Efrog Newydd, y John Bull Boys, dyddiadau 1927, y bwth, a Plymouth.", _BN),
    _src("bb", "Boxing News, The Brit Who Beat Schmeling", "Boxing News, The Brit Who Beat Schmeling", "The Brit who beat Schmeling", "Boxing News", "Boxing News",
         "Schmeling’s record before the fight, the other Germans Daniels knocked out, and the record book that turned the result round.",
         "Record Schmeling cyn yr ornest, yr Almaenwyr eraill a loriwyd gan Daniels, a’r llyfr recordiau a drodd y canlyniad o chwith.", _BB),
    _src("booth", "Boxing News, on the boxing booths", "Boxing News, ar y bythau bocsio", "Yesterday’s Heroes: the demise of the boxing booth", "Boxing News", "Boxing News",
         "How the booths worked, who learned on them, and the ban of 1947.", "Sut y gweithiai’r bythau, pwy a ddysgodd arnynt, a gwaharddiad 1947.", _BO),
    _src("life", "Big Red Book, This Is Your Life", "Big Red Book, This Is Your Life", "Freddie Mills", "Big Red Book, a record of the BBC programme This Is Your Life", "Big Red Book, cofnod o raglen y BBC This Is Your Life",
         "The programme recorded on 17 October 1960, with Gipsy Daniels among the guests.", "Y rhaglen a recordiwyd ar 17 Hydref 1960, a Gipsy Daniels ymhlith y gwesteion.", _TL),
    _src("dwb", "Dictionary of Welsh Biography, Jack Scarrott", "Y Bywgraffiadur Cymreig, Jack Scarrott", "Scarrott, John (‘Jack’) (1870–1947), boxing promoter", "Lawrence Davies, Dictionary of Welsh Biography", "Lawrence Davies, Y Bywgraffiadur Cymreig",
         "The most famous boxing booth in Wales, and the champions who came out of it.", "Bwth bocsio enwocaf Cymru, a’r pencampwyr a ddaeth ohono.", _SC),
    _src("pcw", "People’s Collection Wales, Frank Moody", "Casgliad y Werin Cymru, Frank Moody", "Frank Moody’s boxing gloves, dating from the 1920s", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Moody took the British light-heavyweight title in 1927.", "Enillodd Moody deitl pwysau trwm ysgafn Prydain yn 1927.", _PC),
    _src("pbs", "PBS, American Experience", "PBS, American Experience", "Max Schmeling (1905–2005)", "American Experience, PBS (United States)", "American Experience, PBS (Unol Daleithiau)",
         "Schmeling’s youth, Berlin, his right hand, and the world title of 1930.", "Ieuenctid Schmeling, Berlin, ei law dde, a theitl y byd yn 1930.", _PB),
    _src("dhm", "Deutsches Historisches Museum, Max Schmeling", "Deutsches Historisches Museum, Max Schmeling", "Max Schmeling 1905–2005", "LeMO, Deutsches Historisches Museum, Berlin (in German)", "LeMO, Deutsches Historisches Museum, Berlin (yn Almaeneg)",
         "The dates of his career: Dortmund in 1927, the change of weight in 1928, New York in 1930 and 1938.", "Dyddiadau ei yrfa: Dortmund yn 1927, newid pwysau yn 1928, Efrog Newydd yn 1930 ac 1938.", _DH),
    _src("ring", "View from the Mirror, The Ring at Blackfriars", "View from the Mirror, The Ring yn Blackfriars", "From Prayer to Palestra: The Ring at Blackfriars", "Robert Lordan, View from the Mirror, 2013", "Robert Lordan, View from the Mirror, 2013",
         "The round chapel that became a boxing hall, and Bella Burge who ran it.", "Y capel crwn a ddaeth yn neuadd focsio, a Bella Burge a’i rhedai.", _RI),
    _src("hen", "The Henson Journals, Durham", "The Henson Journals, Durham", "Horatio Bottomley (1860–1933)", "The Henson Journals, Durham Cathedral", "The Henson Journals, Eglwys Gadeiriol Durham",
         "Editor of John Bull and Member of Parliament, imprisoned for fraud in 1922.", "Golygydd John Bull ac Aelod Seneddol, a garcharwyd am dwyll yn 1922.", _HJ),
    _src("grey", "Greyhound Racing Times, Cardiff White City", "Greyhound Racing Times, Cardiff White City", "Cardiff White City", "Greyhound Racing Times, 2019", "Greyhound Racing Times, 2019",
         "The track on reclaimed marshland at Sloper Road, opened in April 1928.", "Y trac ar gors a adferwyd yn Sloper Road, a agorwyd ym mis Ebrill 1928.", _GR),
    _src("lch", "Llanelli Community Heritage", "Treftadaeth Gymunedol Llanelli", "Women in the Tinplate Industry: the Llanelli Workers’ Demonstration of 1890", "Llanelli Community Heritage", "Treftadaeth Gymunedol Llanelli",
         "How Llanelli came to be called Tinopolis, and the work in the tinplate mills.", "Sut y daeth Llanelli i gael ei galw’n Tinopolis, a’r gwaith yn y melinau tunplat.", _LL),
])

TITLE = "Gipsy Daniels: The Llanelli Boxer Who Floored Max Schmeling"
TITLE_CY = "Gipsy Daniels: Y Bocsiwr o Lanelli a Loriodd Max Schmeling"

P_EN = _own([
    "On Saturday 25 February 1928, in a boxing ring at Frankfurt, the bell went for the first round and the champion of Europe rushed out of his corner.[[sh,wb]] His name was Max Schmeling, and in two years’ time he would be champion of the world.[[dhm]]",
    "The man in the other corner was a Welshman from Llanelli. He had lost to Schmeling two months before, and few people thought that he would do any better this time. Schmeling ran straight on to his punch, and went down, and the fight was over.[[wb,bn]]",
    "In a career of twenty-four years only two men ever beat Max Schmeling inside one round. One was Joe Louis. The other was Billy Daniels, who boxed as Gipsy Daniels, and he did it ten years before Louis.[[bn,dhm]]",
    "|| Who | William Daniel, who boxed as Young Daniels, Billy Daniels and Gipsy Daniels",
    "|| Born | Llanelli, 1903, one of thirteen children",
    "|| Father | David John Daniel, forward for Llanelli and Wales",
    "|| Titles | Light-heavyweight champion of Wales, Britain and the Commonwealth",
    "|| Best known for | Knocking out Max Schmeling in the first round, Frankfurt, 25 February 1928",
    "|| Boxed | From 1919 to 1938, about 160 contests",
    "|| Died | Plymouth, 1967, aged sixty-four",
    "## One of Thirteen",
    "Llanelli in 1903 was the town of tinplate. South Wales made it for the world, and Llanelli stood so far to the front of the trade that people called it Tinopolis. The work was hot, dusty and dangerous.[[lch]]",
    "!! gd-llanelli",
    "It was the town of rugby as well, and the Daniel house was a rugby house. The father, David John Daniel, was a forward. He played for Llanelli, and he won eight caps for Wales between 1891 and 1899. In the last of those years he was in the pack at St Helen’s in Swansea when Wales beat England by twenty-six points to three.[[wb,sh]]",
    "-> town-llanelli.html | The story of Llanelli, the town of tin and rugby",
    "He and his wife had thirteen children.[[wb,sh]] One of them, born four years after that great day at Swansea, was William, or Billy. The family’s name was Daniel. The s got on to the end of it somewhere along the way, and it stayed there.[[wb]]",
    "So did a good many other mistakes. Some of the old record books say that he came from Newport, and one report had it that his real name was Daniel Thomas.[[wb,bb]] He was Billy Daniel of Llanelli.[[wb]]",
    "## A School with Canvas Walls",
    "There was a well-worn road into boxing for a Welsh boy, and it led through the fairground. The most famous of the showmen was Jack Scarrott, whose booth, the Pavilion, went all over south Wales. Jim Driscoll boxed on it, and so did Tom Thomas, Johnny Basham and Percy Jones, champions every one, and it was Scarrott who gave Jimmy Wilde his first chance, at about sixteen.[[dwb]]",
    "-> person-jimmy-wilde.html | Jimmy Wilde, the Mighty Atom",
    "The rules were simple. The showman put his boxers on display, and any man in the crowd who fancied his chances could take one on. If he lasted three rounds of a minute and a half he won five pounds. Few of them ever saw it. A booth man might meet ten or fifteen local hard men in a week.[[booth]]",
    "Billy Daniels had his first recorded contest in 1919, when he was sixteen or so. He was Young Daniels then. He won some and he lost some, and he was learning.[[wb,bn]]",
    "The year after, he was picked for something much bigger. Britain had two leading heavyweights, Bombardier Billy Wells and Joe Beckett, and the Frenchman Georges Carpentier had beaten each of them inside a round. It put Horatio Bottomley in a rage. He was a Member of Parliament and the editor of the magazine John Bull, and he had the country searched from end to end for young men who might do better.[[bb,hen]]",
    "They were put into a camp at Herne Bay in Kent, and an Australian writer on boxing, A. G. Hales, whom everybody called Smiler, sorted them out. The good ones were kept and the others went home. Those who were left were the John Bull Boys. Daniels was seventeen, and he was one of them.[[bn]]",
    "It did not last. The scheme fell apart before long, and in 1922 Bottomley himself went to prison for fraud.[[bn,hen]] Of all the boys who had been through the camp, one became a champion, and that was the one from Llanelli.[[bn]]",
    "## The Curtain Rings",
    "In London he boxed at the Ring in Blackfriars Road. It was a strange building for the purpose. A preacher called Rowland Hill had put it up in 1783 as a chapel, and it was round, so it was said, in order that the devil should have no corners to hide in. Since 1910 it had been a boxing hall, with four or five shows a week. Bella Burge ran it, and threw out the drunks herself.[[ring]]",
    "In November 1921 Daniels went in for a competition there against heavyweights, who were a great deal bigger than he was, and went out in the second fight. A few months later there was one for middleweights, and he won it.[[bn]] Then he took ship for New York.",
    "He was nineteen. In October 1922 he walked into the office of Jimmy Johnston, one of the most famous managers in America. Johnston looked at the black hair and the dark eyes. ‘Say, son,’ he said, ‘are you a gypsy?’[[wb,bn]]",
    "Daniels said that he was not. That did not trouble Johnston at all. He took the boy over the road to Woolworths and bought two brass curtain rings and some coloured handkerchiefs. The rings went on his ears, one handkerchief went round his head and another round his neck, and a photographer was sent for.[[wb,bn]] The papers all over America were told that this was the son of a king of the gypsies, who had come from Wales to be heavyweight champion of the world, and they printed it.[[wb,bn]]",
    "It was nonsense, and it worked. Johnston liked to say that he had thought of the name himself. In fact Daniels had been boxing as Gipsy Daniels since 1920, before Johnston ever set eyes on him.[[bn,wb]]",
    "What Johnston could not have bought at Woolworths was the boxing. Daniels had seven contests in New York and won six. Two of them were at Madison Square Garden, one of the most famous boxing rings in the world.[[bn,wb,wm]] In 1923, with that behind him, he came home.[[wb]]",
    "## Two Titles in a Fortnight",
    "For the next four years he boxed whoever was put in front of him. He met middleweights, and men of his own weight, and heavyweights, in Britain and across Europe, and he did not often lose.[[wb,bn]] He was never a heavyweight himself. But he hit like one, and many bigger men found that out.[[bb]]",
    "There was one opponent who mattered more than the rest. Frank Moody of Pontypridd had gone down the pit at eleven, and was the best of seven brothers who all boxed. They called him the Pontypridd Puncher. He too had gone to America, where he had fifty-two fights, and one of them was with Harry Greb, the middleweight champion of the world. ‘It was like fighting a dozen men,’ said Moody, ‘or an octopus with gloves on.’[[wm]]",
    "Moody had beaten Daniels when they were both young.[[wm]] On 11 April 1927 they met again, at the Ring, over twenty rounds, and the light-heavyweight championship of Wales was at stake. Twenty rounds is an hour of fighting. Daniels won it on points.[[bn]]",
    "He gave himself exactly two weeks. On 25 April, in London, he boxed another twenty rounds against Tom Berry, who was the champion of Britain, and beat him on points too.[[bn,bb]] The boy whom Bottomley’s men had picked out at seventeen now held the Welsh title, the British and the Commonwealth.[[sh,bn]]",
    "He did not keep them long. The National Sporting Club in London, which had charge of the British championship, offered him a very small sum to defend it. He turned the money down, and they took the title away.[[bn]] Before the end of the year there was a fight for the empty place, and Frank Moody won it.[[wm,pcw]] So the title went from Llanelli to Pontypridd. Daniels looked for his living abroad.",
    "## The Pride of Germany",
    "Boxing was the great new thing in Germany. When Daniels was a boy hardly anybody there knew of it. By the 1920s crowds went to see it, and a champion was somebody. He was asked out with playwrights and film-makers, actors and racing drivers.[[pbs]]",
    "The brightest name in it was a sailor’s son. Max Schmeling was two years younger than Daniels. As a boy he had seen a film of Jack Dempsey fighting Georges Carpentier, and he had left home to learn how it was done.[[pbs,dhm]] He studied his opponents closely, and he had a very hard right hand.[[pbs]] In June 1927 he won the light-heavyweight championship of Europe at Dortmund, in the first fight that was ever broadcast live on German radio, and before long millions were listening whenever he boxed.[[dhm]]",
    "!! gd-schmeling",
    "By the beginning of 1928 he had boxed thirty-nine times and won thirty-three.[[bb]] The artist George Grosz asked to paint his portrait. He had bought himself evening clothes, and was reading books to make up for what he had not learned at school.[[pbs]]",
    "Daniels boxed him in Berlin in December 1927. It was a hard fight, and Schmeling won it on points.[[bn,bb]]",
    "## One Round at Frankfurt",
    "They were matched again for Frankfurt, two months later.[[wb,bn]] Schmeling was the champion of Europe, on his own ground, against a man whom he had just beaten.",
    "He came out fast.[[wb]] There is not much to tell after that. The punch met him as he came in, and it stunned him, and the first round was the last.[[wb]] Welsh Boxers, the hall of fame of the sport in Wales, calls it the greatest win of Daniels’s life and the most surprising.[[wb]]",
    "Then he went on round Germany. He met Hans Breitensträter and knocked him out in two rounds. He met Hein Domgörgen and knocked him out in two rounds. Germany had six good heavyweights at the time. A visitor who was not even a heavyweight had gone through three of them, and it had taken him five rounds altogether.[[bb]]",
    "You would think that the news would have been shouted from the roofs at home. It was hardly heard. Boxing News called the feat ‘remarkable’,[[bn]] but few people in Britain knew of it, and when a writer looked years afterwards for the fight in the American magazine The Ring he could find no trace of it.[[bb]] Worse was to come. The Everlast record book for 1929, which was the one that the sport went by, had the result the wrong way round. According to that, Max Schmeling had knocked out Gipsy Daniels.[[bb]]",
    "Schmeling moved on. In that same spring he left the light-heavyweights and became champion of Germany among the heavyweights.[[dhm]] He went to New York. On 12 June 1930, at the Yankee Stadium, he won the heavyweight championship of the world, the first German to hold the title.[[pbs,dhm]] It was only then that people in Britain looked back along his record and saw what the man from Llanelli had done, and even then few of them would believe it.[[bb]]",
    "And ten years after Frankfurt, in New York, in June 1938, Joe Louis knocked Schmeling out in a hundred and twenty-four seconds.[[dhm]] Louis was the second man to do it. The first was Daniels.[[bn]]",
    "## Fifteen Thousand at Sloper Road",
    "After Frankfurt things did not go as they should have done. He had fewer fights. He was looking now for the one big punch, and boxing less, and the defeats began to come.[[wb]] When he went back to Germany in 1929 three of their heavyweights beat him on points, one after the other.[[bb]]",
    "But there was still Moody. On 4 August 1930 they met for the third time, at the Welsh White City in Sloper Road, Cardiff, a greyhound track that had been laid out two years earlier on what used to be marsh.[[wb,grey]] Daniels had the championship of Wales to defend. They were both past their best and everybody knew it, and all the same fifteen thousand people came.[[bn,wb]]",
    "They saw a superb fight, and Moody won.[[wb]] Three times those two had met, the man from the tinplate town and the man from the pits, and it was Moody who had the last word.",
    "-> person-tommy-farr.html | Tommy Farr of Tonypandy, who beat Moody and went on to box Joe Louis",
    "Daniels went on for eight years more. When he stopped, in 1938, he had been boxing since he was a boy of sixteen.[[wb,bn,sh]] He had won ninety-seven contests at the least.[[bb]]",
    "## On the Road with a Booth",
    "The boxing halls were not his only living in those later years. Daniels worked the fairgrounds as well, and for many years he toured the west country of England with a travelling booth.[[bn]] There were more than fifty of them on the roads of Britain in those days.[[booth]]",
    "He was the old champion now, and there was a boy on the booths who learned from him. He came from Bournemouth, and had been a gardener and a milkman’s assistant. He was ferocious in the ring and full of fun outside it. Daniels showed him the tricks of the trade.[[bn,wb,life]] The boy’s name was Freddie Mills.",
    "Mills went a long way with it. He won the British title in 1942, and in 1948 he became light-heavyweight champion of the world.[[life]] It was the weight at which Daniels had been champion of Britain twenty-one years before.",
    "The booths did not last. In 1947 the Board of Control forbade licensed boxers to work on them, and one by one they came off the road.[[booth]] Daniels had other work by then. In the war he had moved to Plymouth and gone into the dockyard.[[bn]]",
    "## A Guest of the BBC",
    "On the night of 17 October 1960 Freddie Mills walked into the entrance hall of Earl’s Court in London, thinking that he had a business meeting. Eamonn Andrews of the BBC was waiting for him there with a large red book. ‘No! You’re joking!’ said Mills. ‘My heart’s pounding!’[[life]]",
    "It was This Is Your Life, the popular television programme. His mother was there, and his brother, and his wife. The American whom he had beaten for the championship of the world had been flown over from New York.[[life]] And the BBC had sent for Gipsy Daniels.",
    "He was fifty-seven years old. He sat down in the lights of the BBC Television Theatre with Mills’s first manager, and the two of them told Freddie’s family, and the whole of Britain, about the days on the boxing booths.[[life]] It went out on the second day of January 1961, at half past seven in the evening.[[life]] Six years later he died at Plymouth, at the age of sixty-four.[[bn]]",
    "Things were always being put down wrongly about Gipsy Daniels. His greatest win was in another country, and the record book gave it to the other man. The books had him born in Newport. The newspapers had him the son of a gypsy king.[[bb,wb]]",
    "The truth was better. A boy from a house of thirteen children in Llanelli went to New York at nineteen and won at Madison Square Garden. He was champion of Wales and champion of Britain inside a fortnight. He taught a champion of the world. And on a Saturday in Frankfurt he did, with one punch, what nobody else on earth would do until Joe Louis came along. The Welsh Boxing Hall of Fame has a place for him now, and it has his town right: Billy Daniel, born in Llanelli.[[wb]]",
])

P_CY = _own([
    "Ddydd Sadwrn 25 Chwefror 1928, mewn cylch bocsio yn Frankfurt, canodd y gloch am y rownd gyntaf a rhuthrodd pencampwr Ewrop allan o’i gornel.[[sh,wb]] Max Schmeling oedd ei enw, ac ymhen dwy flynedd byddai’n bencampwr y byd.[[dhm]]",
    "Cymro o Lanelli oedd y dyn yn y gornel arall. Collasai i Schmeling ddeufis ynghynt, ac ychydig a gredai y gwnâi’n well y tro hwn. Rhedodd Schmeling yn syth ar ei ddyrnod, ac aeth i lawr, ac roedd yr ornest ar ben.[[wb,bn]]",
    "Mewn gyrfa o bedair blynedd ar hugain dim ond dau ddyn erioed a gurodd Max Schmeling o fewn un rownd. Joe Louis oedd un. Y llall oedd Billy Daniels, a focsiai dan yr enw Gipsy Daniels, a gwnaeth ef hynny ddeng mlynedd o flaen Louis.[[bn,dhm]]",
    "|| Pwy | William Daniel, a focsiai fel Young Daniels, Billy Daniels a Gipsy Daniels",
    "|| Ganed | Llanelli, 1903, yn un o dri ar ddeg o blant",
    "|| Ei dad | David John Daniel, blaenwr Llanelli a Chymru",
    "|| Teitlau | Pencampwr pwysau trwm ysgafn Cymru, Prydain a’r Gymanwlad",
    "|| Enwog am | Llorio Max Schmeling yn y rownd gyntaf, Frankfurt, 25 Chwefror 1928",
    "|| Bocsiodd | O 1919 hyd 1938, tua 160 o ornestau",
    "|| Bu farw | Plymouth, 1967, yn bedair a thrigain oed",
    "## Un o Dri ar Ddeg",
    "Tref y tunplat oedd Llanelli yn 1903. De Cymru a’i gwnâi i’r byd, a safai Llanelli mor bell ar y blaen yn y fasnach nes i bobl ei galw’n Tinopolis. Gwaith poeth, llychlyd a pheryglus ydoedd.[[lch]]",
    "!! gd-llanelli",
    "Tref rygbi oedd hi hefyd, a thŷ rygbi oedd tŷ’r teulu Daniel. Blaenwr oedd y tad, David John Daniel. Chwaraeai i Lanelli, ac enillodd wyth cap dros Gymru rhwng 1891 ac 1899. Yn yr olaf o’r blynyddoedd hynny roedd yn y pac yn Sain Helen, Abertawe, pan gurodd Cymru Loegr o chwe phwynt ar hugain i dri.[[wb,sh]]",
    "-> town-llanelli.html | Hanes Llanelli, tref y tun a’r rygbi",
    "Cafodd ef a’i wraig dri ar ddeg o blant.[[wb,sh]] Un ohonynt, a aned bedair blynedd ar ôl y diwrnod mawr hwnnw yn Abertawe, oedd William, neu Billy. Daniel oedd cyfenw’r teulu. Aeth yr s ar ei ddiwedd rywle ar hyd y ffordd, ac yno yr arhosodd.[[wb]]",
    "Arhosodd sawl camgymeriad arall hefyd. Dywed rhai o’r hen lyfrau recordiau mai o Gasnewydd y deuai, ac yn ôl un adroddiad Daniel Thomas oedd ei enw iawn.[[wb,bb]] Billy Daniel o Lanelli oedd ef.[[wb]]",
    "## Ysgol â Waliau Cynfas",
    "Roedd llwybr sathredig i fyd bocsio i fachgen o Gymro, a thrwy’r ffair yr âi. Yr enwocaf o’r dynion sioe oedd Jack Scarrott, yr âi ei fwth, y Pavilion, dros dde Cymru i gyd. Bocsiodd Jim Driscoll arno, a Tom Thomas, Johnny Basham a Percy Jones hefyd, pencampwyr bob un, a Scarrott a roddodd ei gyfle cyntaf i Jimmy Wilde, yn un ar bymtheg oed neu’n agos at hynny.[[dwb]]",
    "-> person-jimmy-wilde.html | Jimmy Wilde, y Mighty Atom",
    "Syml oedd y rheolau. Gosodai’r dyn sioe ei focswyr o flaen y dorf, a gallai unrhyw ddyn a hoffai fentro herio un ohonynt. Os parai dair rownd o funud a hanner, enillai bum punt. Ychydig a’i gwelodd erioed. Gallai dyn y bwth gwrdd â deg neu bymtheg o ddynion caled lleol mewn wythnos.[[booth]]",
    "Yn 1919 y cafodd Billy Daniels ei ornest gyntaf ar gofnod, ac yntau’n rhyw un ar bymtheg oed. Young Daniels oedd ef bryd hynny. Enillodd rai a chollodd rai, ac roedd yn dysgu.[[wb,bn]]",
    "Y flwyddyn wedyn fe’i dewiswyd at rywbeth mwy o lawer. Roedd gan Brydain ddau brif focsiwr pwysau trwm, Bombardier Billy Wells a Joe Beckett, ac roedd y Ffrancwr Georges Carpentier wedi curo’r naill a’r llall o fewn rownd. Gwylltiodd hyn Horatio Bottomley. Aelod Seneddol a golygydd y cylchgrawn John Bull oedd ef, a pharodd chwilio’r wlad o ben bwy’i gilydd am ddynion ifanc a allai wneud yn well.[[bb,hen]]",
    "Rhoddwyd hwy mewn gwersyll yn Herne Bay yng Nghaint, ac awdur o Awstralia a ysgrifennai am focsio, A. G. Hales, neu Smiler i bawb, a’u didolodd. Cadwyd y rhai da ac aeth y lleill adref. Y rhai a oedd ar ôl oedd y John Bull Boys. Dwy ar bymtheg oedd Daniels, ac roedd yn un ohonynt.[[bn]]",
    "Ni pharhaodd. Chwalodd y cynllun cyn hir, ac yn 1922 aeth Bottomley ei hun i’r carchar am dwyll.[[bn,hen]] O’r holl fechgyn a fu drwy’r gwersyll, un a ddaeth yn bencampwr, a’r un o Lanelli oedd hwnnw.[[bn]]",
    "## Y Modrwyau Llenni",
    "Yn Llundain bocsiai yn y Ring yn Blackfriars Road. Adeilad rhyfedd at y pwrpas oedd hwnnw. Pregethwr o’r enw Rowland Hill a’i cododd yn 1783 yn gapel, ac un crwn ydoedd, meddid, rhag i’r diafol gael corneli i guddio ynddynt. Er 1910 bu’n neuadd focsio, a phedair neu bum sioe bob wythnos. Bella Burge a’i rhedai, a hi ei hun a daflai’r meddwon allan.[[ring]]",
    "Ym mis Tachwedd 1921 rhoddodd Daniels gynnig ar gystadleuaeth yno yn erbyn dynion pwysau trwm, a oedd gryn dipyn yn fwy nag ef, ac aeth allan yn yr ail ornest. Ychydig fisoedd wedyn roedd un i’r pwysau canol, ac enillodd honno.[[bn]] Yna hwyliodd am Efrog Newydd.",
    "Pedair ar bymtheg oedd ef. Ym mis Hydref 1922 cerddodd i mewn i swyddfa Jimmy Johnston, un o reolwyr enwocaf America. Edrychodd Johnston ar y gwallt du a’r llygaid tywyll. ‘Dwed, fachgen,’ meddai, ‘sipsi wyt ti?’[[wb,bn]]",
    "Nage, meddai Daniels. Ni phoenodd hynny ddim ar Johnston. Aeth â’r bachgen dros y ffordd i Woolworths a phrynu dwy fodrwy lenni bres ac ychydig hancesi lliw. Aeth y modrwyau ar ei glustiau, un hances am ei ben ac un arall am ei wddf, ac anfonwyd am ffotograffydd.[[wb,bn]] Dywedwyd wrth y papurau dros America gyfan mai dyma fab i frenin y sipsiwn, a ddaethai o Gymru i fod yn bencampwr pwysau trwm y byd, ac fe’i hargraffwyd.[[wb,bn]]",
    "Lol oedd y cwbl, ac fe weithiodd. Hoffai Johnston ddweud mai ef ei hun a feddyliodd am yr enw. Mewn gwirionedd buasai Daniels yn bocsio fel Gipsy Daniels er 1920, cyn i Johnston erioed daro llygad arno.[[bn,wb]]",
    "Yr hyn na allasai Johnston ei brynu yn Woolworths oedd y bocsio. Cafodd Daniels saith gornest yn Efrog Newydd ac ennill chwech. Bu dwy ohonynt yn Madison Square Garden, un o gylchoedd bocsio enwocaf y byd.[[bn,wb,wm]] Yn 1923, a hynny y tu ôl iddo, daeth adref.[[wb]]",
    "## Dau Deitl mewn Pythefnos",
    "Am y pedair blynedd nesaf bocsiodd yn erbyn pwy bynnag a roddid o’i flaen. Cyfarfu â dynion pwysau canol, a dynion o’i bwysau ei hun, a dynion pwysau trwm, ym Mhrydain a ledled Ewrop, ac nid yn aml y collai.[[wb,bn]] Ni fu erioed yn bwysau trwm ei hun. Ond fel un felly y trawai, a darganfu llawer dyn mwy hynny.[[bb]]",
    "Roedd un gwrthwynebydd a gyfrifai fwy na’r lleill. Aethai Frank Moody o Bontypridd i lawr y pwll yn un ar ddeg oed, ac ef oedd y gorau o saith brawd a focsiai i gyd. Y Pontypridd Puncher y’i gelwid. Aethai yntau i America, lle y cafodd ddeuddeg gornest a deugain, ac un ohonynt â Harry Greb, pencampwr pwysau canol y byd. Roedd fel ymladd â dwsin o ddynion, meddai Moody, neu ag octopws mewn menig.[[wm]]",
    "Roedd Moody wedi curo Daniels pan oedd y ddau’n ifanc.[[wm]] Ar 11 Ebrill 1927 cyfarfuant eto, yn y Ring, dros ugain rownd, a phencampwriaeth pwysau trwm ysgafn Cymru yn y fantol. Awr o ymladd yw ugain rownd. Daniels a enillodd, ar bwyntiau.[[bn]]",
    "Pythefnos union a roddodd iddo’i hun. Ar 25 Ebrill, yn Llundain, bocsiodd ugain rownd arall yn erbyn Tom Berry, pencampwr Prydain, a’i guro yntau ar bwyntiau.[[bn,bb]] Roedd y bachgen a ddewiswyd gan ddynion Bottomley yn ddwy ar bymtheg bellach yn dal teitl Cymru, teitl Prydain a theitl y Gymanwlad.[[sh,bn]]",
    "Ni chadwodd hwy’n hir. Cynigiodd y National Sporting Club yn Llundain, a ofalai am bencampwriaeth Prydain, swm bach iawn iddo am ei hamddiffyn. Gwrthododd yr arian, ac aethant â’r teitl oddi arno.[[bn]] Cyn diwedd y flwyddyn bu gornest am y lle gwag, a Frank Moody a’i henillodd.[[wm,pcw]] Felly aeth y teitl o Lanelli i Bontypridd. Dramor y chwiliodd Daniels am ei fywoliaeth.",
    "## Balchder yr Almaen",
    "Bocsio oedd y peth mawr newydd yn yr Almaen. Pan oedd Daniels yn fachgen prin y gwyddai neb yno amdano. Erbyn y 1920au âi tyrfaoedd i’w weld, ac roedd pencampwr yn rhywun. Gwahoddid ef allan gyda dramodwyr a gwneuthurwyr ffilmiau, actorion a gyrwyr ceir rasio.[[pbs]]",
    "Mab i forwr oedd yr enw disgleiriaf ynddo. Roedd Max Schmeling ddwy flynedd yn iau na Daniels. Yn fachgen gwelsai ffilm o Jack Dempsey yn ymladd â Georges Carpentier, a gadawsai gartref i ddysgu sut y’i gwneid.[[pbs,dhm]] Astudiai ei wrthwynebwyr yn fanwl, ac roedd ganddo law dde galed iawn.[[pbs]] Ym mis Mehefin 1927 enillodd bencampwriaeth pwysau trwm ysgafn Ewrop yn Dortmund, yn yr ornest gyntaf erioed i gael ei darlledu’n fyw ar radio’r Almaen, a chyn hir gwrandawai miliynau pryd bynnag y bocsiai.[[dhm]]",
    "!! gd-schmeling",
    "Erbyn dechrau 1928 roedd wedi bocsio 39 o weithiau ac ennill 33 ohonynt.[[bb]] Gofynnodd yr arlunydd George Grosz am gael peintio’i bortread. Prynasai ddillad hwyr iddo’i hun, ac roedd yn darllen llyfrau i wneud iawn am yr hyn na ddysgodd yn yr ysgol.[[pbs]]",
    "Bocsiodd Daniels yn ei erbyn yn Berlin ym mis Rhagfyr 1927. Gornest galed oedd hi, a Schmeling a’i henillodd ar bwyntiau.[[bn,bb]]",
    "## Un Rownd yn Frankfurt",
    "Trefnwyd iddynt gwrdd eto yn Frankfurt, ddeufis yn ddiweddarach.[[wb,bn]] Schmeling oedd pencampwr Ewrop, ar ei dir ei hun, yn erbyn dyn yr oedd newydd ei guro.",
    "Daeth allan yn gyflym.[[wb]] Nid oes llawer i’w ddweud ar ôl hynny. Cyfarfu’r ddyrnod ag ef wrth iddo ddod i mewn, a’i syfrdanu, a’r rownd gyntaf oedd yr olaf.[[wb]] Dywed Welsh Boxers, oriel anfarwolion y gamp yng Nghymru, mai hon oedd buddugoliaeth fwyaf bywyd Daniels, a’r un fwyaf annisgwyl.[[wb]]",
    "Yna aeth yn ei flaen o gwmpas yr Almaen. Cyfarfu â Hans Breitensträter a’i lorio mewn dwy rownd. Cyfarfu â Hein Domgörgen a’i lorio mewn dwy rownd. Chwe bocsiwr pwysau trwm da oedd gan yr Almaen ar y pryd. Roedd ymwelydd nad oedd hyd yn oed yn bwysau trwm wedi mynd drwy dri ohonynt, a phum rownd at ei gilydd a gymerodd iddo.[[bb]]",
    "Gellid meddwl y byddai’r newydd wedi’i weiddi o bennau’r tai gartref. Prin y’i clywyd. Camp ryfeddol oedd hi, meddai Boxing News,[[bn]] ond ychydig o bobl Prydain a wyddai amdani, a phan chwiliodd awdur flynyddoedd wedyn am yr ornest yn y cylchgrawn Americanaidd The Ring ni chafodd hyd i ddim o’i hanes.[[bb]] Roedd gwaeth i ddod. Yn llyfr recordiau Everlast am 1929, yr un y dibynnai’r gamp arno, roedd y canlyniad o chwith. Yn ôl hwnnw, Max Schmeling oedd wedi llorio Gipsy Daniels.[[bb]]",
    "Aeth Schmeling yn ei flaen. Yn yr un gwanwyn gadawodd y pwysau trwm ysgafn a dod yn bencampwr pwysau trwm yr Almaen.[[dhm]] Aeth i Efrog Newydd. Ar 12 Mehefin 1930, yn Stadiwm y Yankees, enillodd bencampwriaeth pwysau trwm y byd, yr Almaenwr cyntaf i ddal y teitl.[[pbs,dhm]] Dim ond bryd hynny yr edrychodd pobl Prydain yn ôl ar hyd ei record a gweld beth a wnaethai’r dyn o Lanelli, a hyd yn oed wedyn ychydig ohonynt a gredai’r peth.[[bb]]",
    "A deng mlynedd ar ôl Frankfurt, yn Efrog Newydd, ym mis Mehefin 1938, lloriodd Joe Louis Schmeling mewn cant a phedair ar hugain o eiliadau.[[dhm]] Louis oedd yr ail i’w wneud. Daniels oedd y cyntaf.[[bn]]",
    "## Pymtheng Mil yn Sloper Road",
    "Ar ôl Frankfurt nid aeth pethau fel y dylent. Llai o ornestau a gâi. Chwiliai bellach am yr un ddyrnod fawr, a bocsio llai, a dechreuodd y colledion ddod.[[wb]] Pan aeth yn ôl i’r Almaen yn 1929 fe’i curwyd ar bwyntiau gan dri o’u dynion pwysau trwm, y naill ar ôl y llall.[[bb]]",
    "Ond roedd Moody yno o hyd. Ar 4 Awst 1930 cyfarfuant am y trydydd tro, yn y Welsh White City yn Sloper Road, Caerdydd, trac milgwn a osodwyd ddwy flynedd ynghynt ar yr hyn a fuasai’n gors.[[wb,grey]] Roedd gan Daniels bencampwriaeth Cymru i’w hamddiffyn. Roedd y ddau wedi gweld eu dyddiau gorau a gwyddai pawb hynny, ac er hynny daeth pymtheng mil o bobl.[[bn,wb]]",
    "Gwelsant ornest wych, a Moody a enillodd.[[wb]] Tair gwaith y cyfarfu’r ddau, y dyn o dref y tunplat a’r dyn o’r pyllau, a Moody a gafodd y gair olaf.",
    "-> person-tommy-farr.html | Tommy Farr o Donypandy, a gurodd Moody ac a aeth ymlaen i focsio yn erbyn Joe Louis",
    "Aeth Daniels ymlaen am wyth mlynedd arall. Pan roddodd y gorau iddi, yn 1938, buasai’n bocsio ers pan oedd yn fachgen un ar bymtheg.[[wb,bn,sh]] Roedd wedi ennill 97 o ornestau o leiaf.[[bb]]",
    "## Ar y Ffordd gyda Bwth",
    "Nid y neuaddau bocsio oedd ei unig fywoliaeth yn y blynyddoedd diweddarach hynny. Gweithiai Daniels y ffeiriau hefyd, ac am flynyddoedd lawer teithiodd orllewin Lloegr gyda bwth crwydrol.[[bn]] Roedd mwy na hanner cant ohonynt ar ffyrdd Prydain yn y dyddiau hynny.[[booth]]",
    "Ef oedd yr hen bencampwr yn awr, ac roedd bachgen ar y bythau a ddysgodd ganddo. O Bournemouth y deuai, a buasai’n arddwr ac yn was i ddyn llaeth. Roedd yn ffyrnig yn y cylch ac yn llawn hwyl y tu allan iddo. Dangosodd Daniels driciau’r grefft iddo.[[bn,wb,life]] Freddie Mills oedd enw’r bachgen.",
    "Aeth Mills ymhell â hwy. Enillodd deitl Prydain yn 1942, ac yn 1948 daeth yn bencampwr pwysau trwm ysgafn y byd.[[life]] Dyna’r pwysau y buasai Daniels yn bencampwr Prydain arno un mlynedd ar hugain ynghynt.",
    "Ni pharhaodd y bythau. Yn 1947 gwaharddodd y Bwrdd Rheoli focswyr trwyddedig rhag gweithio arnynt, a daethant oddi ar y ffordd o un i un.[[booth]] Gwaith arall oedd gan Daniels erbyn hynny. Yn ystod y rhyfel symudasai i Plymouth a mynd i iard y llynges.[[bn]]",
    "## Gwestai’r BBC",
    "Ar noson 17 Hydref 1960 cerddodd Freddie Mills i mewn i gyntedd Earl’s Court yn Llundain, gan feddwl bod ganddo gyfarfod busnes. Yno’n ei ddisgwyl roedd Eamonn Andrews o’r BBC, a llyfr mawr coch ganddo. ‘Na! Tynnu coes rwyt ti!’ meddai Mills. ‘Mae fy nghalon i’n curo fel gordd!’[[life]]",
    "This Is Your Life ydoedd, y rhaglen deledu boblogaidd. Roedd ei fam yno, a’i frawd, a’i wraig. Hedfanwyd yr Americanwr a gurasai am bencampwriaeth y byd draw o Efrog Newydd.[[life]] Ac roedd y BBC wedi anfon am Gipsy Daniels.",
    "Dwy flwydd ar bymtheg a deugain oedd ef. Eisteddodd dan oleuadau Theatr Deledu’r BBC gyda rheolwr cyntaf Mills, ac adroddodd y ddau wrth deulu Freddie, a Phrydain gyfan, am y dyddiau ar y bythau bocsio.[[life]] Fe’i darlledwyd ar yr ail o Ionawr 1961, am hanner awr wedi saith yr hwyr.[[life]] Chwe blynedd yn ddiweddarach bu farw yn Plymouth, yn bedair a thrigain oed.[[bn]]",
    "Câi pethau eu cofnodi’n anghywir am Gipsy Daniels o hyd. Mewn gwlad arall y cafodd ei fuddugoliaeth fwyaf, a rhoddodd y llyfr recordiau hi i’r dyn arall. Yng Nghasnewydd y’i ganed, meddai’r llyfrau. Mab i frenin y sipsiwn oedd ef, meddai’r papurau newydd.[[bb,wb]]",
    "Roedd y gwir yn well. Aeth bachgen o dŷ tri ar ddeg o blant yn Llanelli i Efrog Newydd yn bedair ar bymtheg oed ac ennill yn Madison Square Garden. Bu’n bencampwr Cymru ac yn bencampwr Prydain o fewn pythefnos. Dysgodd bencampwr byd. Ac ar ddydd Sadwrn yn Frankfurt gwnaeth, ag un ddyrnod, yr hyn na wnâi neb arall ar y ddaear nes i Joe Louis ddod. Mae lle iddo yn Oriel Anfarwolion Bocsio Cymru bellach, ac mae ei dref yn gywir yno: Billy Daniel, a aned yn Llanelli.[[wb]]",
])

STORY = dict(id="gipsy-daniels-boxer", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-llanelli.html", "Llanelli", "Llanelli"), ("person-jimmy-wilde.html", "Jimmy Wilde", "Jimmy Wilde"), ("person-tommy-farr.html", "Tommy Farr", "Tommy Farr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In February 1928 a boxer from Llanelli knocked out Max Schmeling in one round, ten years before Joe Louis did it. The story of Billy Daniel, son of a Wales rugby forward, whom New York dressed up in curtain rings and called the Gipsy.",
  sumCy="Ym mis Chwefror 1928 lloriodd bocsiwr o Lanelli Max Schmeling mewn un rownd, ddeng mlynedd o flaen Joe Louis. Hanes Billy Daniel, mab i flaenwr rygbi Cymru, a wisgwyd gan Efrog Newydd mewn modrwyau llenni a’i alw’n Gipsy.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"gipsy-daniels-boxer": dict(cy_slug="gipsy-daniels-bocsiwr", picture="c:Grade II listed Llanelli Town Hall (geograph 3054862).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Welsh Boxers", "Gipsy Daniels", "Welsh Boxing Hall of Fame",
       "His family, New York, Frankfurt and the Welsh White City.", "Ei deulu, Efrog Newydd, Frankfurt a’r Welsh White City.", _WB),
      (_O, "Alex Daley", "The Briton who knocked out Max Schmeling", "Boxing News, 3 July 2020",
       "The dates of 1927 and 1928, the booth and Plymouth.", "Dyddiadau 1927 ac 1928, y bwth a Plymouth.", _BN),
      (_O, "Boxing News", "The Brit who beat Schmeling", "Boxing News, features",
       "The three knockouts in Germany and the record book of 1929.", "Y tair buddugoliaeth drwy lorio yn yr Almaen a llyfr recordiau 1929.", _BB),
      (_O, "Welsh Sports Hall of Fame", "‘Gipsy’ Daniels KOs Max Schmeling", "Welsh Sports Hall of Fame",
       "The day and the place, and his father’s caps.", "Y dydd a’r lle, a chapiau ei dad.", _SH),
      (_O, "Welsh Boxers", "Frank Moody", "Welsh Boxing Hall of Fame",
       "His great rival from Pontypridd.", "Ei wrthwynebydd mawr o Bontypridd.", _WM),
      (_O, "Lawrence Davies", "Scarrott, John (‘Jack’) (1870–1947), boxing promoter", "Dictionary of Welsh Biography, 2020",
       "The boxing booths of south Wales.", "Bythau bocsio de Cymru.", _SC),
      (_O, "Deutsches Historisches Museum", "Max Schmeling 1905–2005", "LeMO, Berlin (in German)",
       "The dates of Schmeling’s career.", "Dyddiadau gyrfa Schmeling.", _DH),
      (_O, "American Experience", "Max Schmeling (1905–2005)", "PBS, United States",
       "The rise of the German champion.", "Codiad y pencampwr o’r Almaen.", _PB),
      (_O, "Big Red Book", "Freddie Mills", "a record of This Is Your Life, BBC, 1961",
       "The programme with Gipsy Daniels as a guest.", "Y rhaglen â Gipsy Daniels yn westai.", _TL),
    ])}
