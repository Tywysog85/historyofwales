"""Rhys Williams of Clydach, Hollywood character actor and Dai Bando in How Green Was My Valley: a long read
(story-rhys-williams-hollywood-actor.html, /en/long-reads/rhys-williams-hollywood-actor, /cy/erthyglau/rhys-williams-hollywood-actor).
He is not Rhys Williams the rugby player, nor any other of the name on the site.

Read for this page (no Wikipedia): the Internet Broadway Database (his birth and death and every Broadway part, and the pages of the
plays); Playbill; the Mirvish theatre archive, Toronto; Turner Classic Movies (three articles by Frank Miller and one by Margarita
Landazuri); Reel Classics; Time, 24 November 1941; Emanuel Levy; The Movie Database for his film and television parts; the text of
Henry IV, Part 1 and Richard II. Clydach: the site's own sources (Coflein, Swansea Canal Society).
Birthday: 31 December 1897, as the Broadway database gives it (The Movie Database has 30 December).
Left out: the Broadway database calls him a brother of ‘Tom Emlyn Williams’; no second source was found. Nothing was found on his
early years or how he came to America, and the page says nothing about them. TCM gives the set's cost as 110,000 dollars; at 4.03 (pounds-ok: notes for writers)
dollars to the pound that is about £27,000.
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-rw-")
_IB = "https://www.ibdb.com/broadway-cast-staff/rhys-williams-69084"
_H4 = "https://www.ibdb.com/broadway-production/king-henry-iv-part-i-12423"
_HA = "https://www.ibdb.com/broadway-production/hamlet-12388"
_CO = "https://www.ibdb.com/broadway-production/the-corn-is-green-1069"
_HR = "https://playbill.com/production/harriet-henry-millers-theatre-vault-0000013581"
_MI = "https://www.mirvish.com/learn/show-archives/henry-iv-part-one-1937"
_S1 = "http://shakespeare.mit.edu/1henryiv/1henryiv.3.1.html"
_S2 = "http://shakespeare.mit.edu/richardii/richardii.2.4.html"
_TB = "https://www.tcm.com/articles/615405/behind-the-camera-how-green-was-my-valley"
_TT = "https://www.tcm.com/articles/615408/trivia-how-green-was-my-valley-trivia-and-fun-facts-about-how-green-was-my-valley"
_TC = "https://www.tcm.com/articles/21728/the-corn-is-green-1945"
_RE = "https://reelclassics.com/Actors/Rhys/rhys.htm"
_TI = "https://content.time.com/time/subscriber/article/0,33009,801343,00.html"
_LE = "https://emanuellevy.com/?p=690"
_TM = "https://www.themoviedb.org/person/82835-rhys-williams"

FIGS = {
    "rw-poster": fig("How Green Was My Valley (1941 poster - Style A).jpg", "Twentieth Century-Fox", PD,
        "Twentieth Century-Fox’s 1941 poster for How Green Was My Valley, Rhys Williams’s first film",
        "Poster Twentieth Century-Fox yn 1941 ar gyfer How Green Was My Valley, ffilm gyntaf Rhys Williams", 1956, 2936),
    "rw-mond": fig("Mond Nickel Works, Clydach (geograph 4206810).jpg", "Kevin Corcoran", SA2,
        "The Mond at Clydach: this red-brick building now holds the Mond Community Club. The works opened when Rhys Williams was four",
        "Y Mond yng Nghlydach: Clwb Cymunedol y Mond sydd yn yr adeilad brics coch hwn bellach. Agorodd y gwaith pan oedd Rhys Williams yn bedair oed", 3833, 2959),
    "rw-still": fig("How-Green-Was-My-Valley-1941.jpg", "20th Century Fox", PD,
        "The colliery built in the California hills: a scene from How Green Was My Valley, printed in November 1941",
        "Y pwll glo a godwyd ym mryniau California: golygfa o How Green Was My Valley, a argraffwyd yn Nhachwedd 1941", 458, 348),
}

CITES = dict([
    _src("ibdb", "Internet Broadway Database, Rhys Williams", "Internet Broadway Database, Rhys Williams", "Rhys Williams", "The Broadway League, New York", "The Broadway League, Efrog Newydd",
         "Born at Clydach-cwm-Tawe on 31 December 1897, died at Santa Monica on 28 May 1969; every Broadway part, with its dates.",
         "Ganed yng Nghlydach-cwm-Tawe ar 31 Rhagfyr 1897, bu farw yn Santa Monica ar 28 Mai 1969; pob rhan ar Broadway, a’r dyddiadau.", _IB),
    _src("henry", "Internet Broadway Database, King Henry IV, Part I", "Internet Broadway Database, King Henry IV, Part I", "King Henry IV, Part I, 1939", "The Broadway League, New York", "The Broadway League, Efrog Newydd",
         "The St. James Theatre, 74 performances, Maurice Evans as Falstaff, Margaret Webster directing, Rhys Williams as Owen Glendower.",
         "Theatr y St. James, 74 perfformiad, Maurice Evans yn Falstaff, Margaret Webster yn cyfarwyddo, Rhys Williams yn Owen Glendower.", _H4),
    _src("hamlet", "Internet Broadway Database, Hamlet", "Internet Broadway Database, Hamlet", "Hamlet, 1938", "The Broadway League, New York", "The Broadway League, Efrog Newydd",
         "The first staging of the full text in New York; Rhys Williams as the Player King and an Ambassador.",
         "Llwyfaniad cyntaf y testun cyfan yn Efrog Newydd; Rhys Williams yn Frenin y Chwaraewyr ac yn Llysgennad.", _HA),
    _src("corn", "Internet Broadway Database, The Corn Is Green", "Internet Broadway Database, The Corn Is Green", "The Corn Is Green, 1940", "The Broadway League, New York", "The Broadway League, Efrog Newydd",
         "Ethel Barrymore as Miss Moffat; Rhys Williams as John Goronwy Jones and Assistant to the Director.",
         "Ethel Barrymore yn Miss Moffat; Rhys Williams yn John Goronwy Jones ac yn Gynorthwyydd i’r Cyfarwyddwr.", _CO),
    _src("harriet", "Playbill, Harriet", "Playbill, Harriet", "Harriet, 1943", "Playbill, New York", "Playbill, Efrog Newydd",
         "Helen Hayes as Harriet Beecher Stowe, with Rhys Williams as Calvin Stowe.", "Helen Hayes yn Harriet Beecher Stowe, a Rhys Williams yn Calvin Stowe.", _HR),
    _src("mirvish", "Mirvish archive, Henry IV, Part One", "Archif Mirvish, Henry IV, Part One", "Henry IV, Part One, 31 December 1937", "Mirvish Productions, Toronto", "Mirvish Productions, Toronto",
         "One night only at the Royal Alexandra Theatre, during the run of Richard II.", "Un noson yn unig yn Theatr y Royal Alexandra, yn ystod rhediad Richard II.", _MI),
    _src("sone", "Henry IV, Part 1, act 3, scene 1", "Henry IV, Rhan 1, act 3, golygfa 1", "The First Part of King Henry the Fourth", "William Shakespeare, text at the Massachusetts Institute of Technology", "William Shakespeare, testun yn Sefydliad Technoleg Massachusetts",
         "Glendower and Hotspur at Bangor, and the Welsh spoken and sung on the stage.", "Glendower a Hotspur ym Mangor, a’r Gymraeg a siaredir ac a genir ar y llwyfan.", _S1),
    _src("stwo", "Richard II, act 2, scene 4", "Richard II, act 2, golygfa 4", "The Life and Death of Richard the Second", "William Shakespeare, text at the Massachusetts Institute of Technology", "William Shakespeare, testun yn Sefydliad Technoleg Massachusetts",
         "The Welsh Captain tells Salisbury that his countrymen will stay no longer.", "Y Capten Cymreig yn dweud wrth Salisbury nad arhosith ei gydwladwyr ddim hwy.", _S2),
    _src("tcmb", "Turner Classic Movies, Behind the Camera", "Turner Classic Movies, Behind the Camera", "Behind the Camera: How Green Was My Valley", "Frank Miller, 22 April 2013", "Frank Miller, 22 Ebrill 2013",
         "The village in Brent’s Crags modelled on Clydach, the coal, the black paint, and the two recordings of the narration.",
         "Y pentref yn Brent’s Crags ar batrwm Clydach, y glo, y paent du, a dau recordiad y traethu.", _TB),
    _src("tcmt", "Turner Classic Movies, Trivia and quotes", "Turner Classic Movies, ffeithiau a dyfyniadau", "Trivia and Fun Facts About How Green Was My Valley", "Frank Miller, 22 April 2013", "Frank Miller, 22 Ebrill 2013",
         "The only Welsh actor in a featured role; the choir; the top film of 1941 at Fox; Dai Bando’s speech.",
         "Yr unig actor o Gymro mewn rhan amlwg; y côr; prif ffilm Fox yn 1941; araith Dai Bando.", _TT),
    _src("tcmc", "Turner Classic Movies, The Corn Is Green", "Turner Classic Movies, The Corn Is Green", "The Corn Is Green (1945)", "Margarita Landazuri, 28 July 2003", "Margarita Landazuri, 28 Gorffennaf 2003",
         "Emlyn Williams’s play, the Broadway players the studio signed, and the village on the sound stage.",
         "Drama Emlyn Williams, actorion Broadway a gyflogwyd gan y stiwdio, a’r pentref ar y llwyfan sain.", _TC),
    _src("reel", "Reel Classics, Rhys Williams", "Reel Classics, Rhys Williams", "Rhys Williams", "Reel Classics", "Reel Classics",
         "First hired as technical adviser and dialect coach; more than seventy films; five with Greer Garson.",
         "Ei gyflogi gyntaf yn gynghorydd technegol ac yn hyfforddwr acen; dros saith deg o ffilmiau; pump gyda Greer Garson.", _RE),
    _src("time", "Time, 24 November 1941", "Time, 24 Tachwedd 1941", "Cinema: The New Pictures", "Time magazine, New York", "Cylchgrawn Time, Efrog Newydd",
         "The offscreen voice named as Rhys Williams, and the boxing lesson, ‘a masterpiece of comic justice’.",
         "Enwi Rhys Williams fel y llais oddi ar y sgrin, a’r wers focsio, campwaith o gyfiawnder digrif.", _TI),
    _src("levy", "Emanuel Levy, How Green Was My Valley", "Emanuel Levy, How Green Was My Valley", "How Green Was My Valley (1941)", "Emanuel Levy, film historian", "Emanuel Levy, hanesydd ffilm",
         "Philip Dunne’s script from Richard Llewellyn’s novel, and ‘the majesty of plain people’.",
         "Sgript Philip Dunne o nofel Richard Llewellyn, a mawredd pobl gyffredin.", _LE),
    _src("tmdb", "The Movie Database, Rhys Williams", "The Movie Database, Rhys Williams", "Rhys Williams, acting credits", "The Movie Database", "The Movie Database",
         "His film and television parts, year by year, 1941 to 1970.", "Ei rannau ar ffilm a theledu, flwyddyn wrth flwyddyn, 1941 i 1970.", _TM),
])

TITLE = "The Real Welshman of How Green Was My Valley: Rhys Williams"
TITLE_CY = "Cymro Go Iawn How Green Was My Valley: Rhys Williams"

P_EN = _own([
    "In 1941 a film studio wanted a Welsh mining village, and it could not go to Wales to get one, because there was a war on. So it built one in the dry hills behind Malibu, on eighty acres. The carpenters needed something to copy. One of the places they copied was called, in the studio’s spelling, ‘Clyddach-cum Tawe’.[[tcmb]]",
    "One man on the set could have told them how to spell it. He had been born there. Rhys Williams came from Clydach in the Swansea valley, and the studio had hired him to teach its actors how to talk.[[ibdb,reel]] It was full of stars, and hardly any of them was Welsh.[[tcmt]]",
    "Then John Ford, the director, put him in the picture. He gave him the part of Dai Bando, the old prizefighter who goes up to the school to give the master a lesson. Williams was forty-three. He had never been in a film before, and he was in them for the rest of his life.[[reel,tcmt,tmdb]]",
    "|| Who | Rhys Williams, actor",
    "|| Born | 31 December 1897, Clydach, in the Swansea valley",
    "|| Broadway | Shakespeare with Maurice Evans; The Corn Is Green with Ethel Barrymore",
    "|| Best known as | Dai Bando in How Green Was My Valley, 1941",
    "|| Films | More than seventy",
    "|| Died | 28 May 1969, Santa Monica, California",
    "## Clydach on the Tawe",
    "He was born on the last day of 1897.[[ibdb]] The village takes its name from its river, and Thomas Morgan, who wrote on Welsh place-names, read it as the sheltered water.[[cite:t3c-morgan-clydach]] It had been farming country until the Swansea Canal came through a hundred years before, to bring the coal down from the top of the valley. The works came after the canal, and they made a village of it.[[cite:g08-scs-history,g08-coflein-swcanal]] There were forty-two mills and forges and furnaces along the canal that took their power from its water.[[cite:t3c-scs-water]] There was a forge there by 1787, and there were two schools, a British and a National, both built in 1862.[[cite:t3c-pcw-llangiwg]]",
    "When he was four the biggest of them opened. Ludwig Mond had found out how to make nickel pure by turning it into a gas, and the ore was brought across the sea from Canada to have it done at Clydach. Everybody called the place the Mond. It is still working, behind its red-brick front between the canal and the river, with Ludwig Mond’s statue across the road.[[cite:g08-coflein-mond]]",
    "!! rw-mond",
    "-> town-clydach.html | Clydach, the canal and the Mond",
    "The boats still went by on the canal, drawn by horses, all through his boyhood. The trade on it did not stop until 1931.[[cite:g08-coflein-swcanal,rv8-crt-swcanal]] So the man who was to coach the stars came from a real Welsh works village, and that was the very thing that Hollywood was going to want.",
    "## The Captain of the Welshmen",
    "His name is on a Broadway programme for the first time at Christmas 1930, in Alice in Wonderland.[[ibdb]] He turned thirty-three that New Year’s Eve. After that there is nothing on Broadway for six years. Then in February 1937 an English actor called Maurice Evans put on Shakespeare’s Richard II, at the St. James Theatre in New York, and it ran for 133 performances. Rhys Williams was in it from the first night. He helped the stage manager, and he had three small parts. One was a herald and one was a groom. The third was the Captain of a band of Welshmen.[[ibdb]]",
    "It is a short part and a good one. The King has gone to Ireland, and an army is waiting for him in Wales. It has waited ten days, and there is no news. The Captain comes on to say that they are going home. They think that the King is dead. The bay trees in their country have all withered, he says, and there have been meteors.[[stwo]] New York heard it from a man of the Swansea valley, and heard it again when the play came back that autumn, and again in 1940.[[ibdb]]",
    "The company took the play on the road. On the last night of 1937 they were in Toronto, and as the theatre was free of Richard for one evening, they did Henry IV instead, for that night only, and Williams was in it.[[mirvish]] It was his fortieth birthday.",
    "## Owain Glyndŵr on Broadway",
    "In 1938 they did Hamlet, and did the whole of it, every word, which had not been done in New York before. He was the Player King.[[hamlet,ibdb]] Then on 30 January 1939 they brought Henry IV to the St. James. Maurice Evans was Falstaff. Margaret Webster directed it. And the part of Owen Glendower went to Rhys Williams.[[henry]]",
    "This is Shakespeare’s name for Owain Glyndŵr, the last native Prince of Wales, and it is a great part for a Welshman. He says that the front of heaven was full of fiery shapes on the night when he was born. He says that he can call spirits from the vasty deep. Hotspur, who is English and has no patience, asks whether they come when he calls them.[[sone]]",
    "-> person-owain-glyndwr.html | Owain Glyndŵr, the last native Prince of Wales",
    "There is Cymraeg in that scene. Shakespeare did not write it out. The stage directions only say that Glendower speaks to his daughter in Welsh, and that she answers him in the same, and afterwards she sings a Welsh song.[[sone]] Glendower tells the English lords that he can speak their language as well as they can, and that he has put many an English song to the harp.[[sone]] The play ran for seventy-four performances,[[henry]] and Hotspur has a line in it which might have been written about the casting: ‘I think there’s no man speaks better Welsh.’[[sone]]",
    "## Miss Moffat’s Assistant",
    "The next year brought a play about Wales by a Welshman. Emlyn Williams had written The Corn Is Green out of his own boyhood. A schoolmistress opens a school in a poor mining village, and finds a young miner with a brilliant mind, and the two of them set about getting him an education.[[tcmc]] It opened in New York on 26 November 1940. Ethel Barrymore was Miss Moffat, to great acclaim, and it ran until January 1942.[[corn,ibdb,tcmc]]",
    "Rhys Williams was in it twice over. On the stage he was John Goronwy Jones, the shop clerk who helps her with the school.[[corn,reel]] In the programme he is down as Assistant to the Director as well.[[corn]] Herman Shumlin directed, and he had a man from the Swansea valley at his elbow. That was how things stood in 1941, when Hollywood wanted somebody who could teach an accent.",
    "## A Village in the California Hills",
    "How Green Was My Valley was Richard Llewellyn’s novel, and it is about a mining family, the Morgans, and the youngest boy, Huw, who tells the story when he is old.[[levy,time]] Twentieth Century-Fox was making the film. The war in Europe made it impossible to shoot abroad. They chose a place called Brent’s Crags and built the whole thing there, a hilly Welsh village of brick and stone, and the pit with it. It cost about £27,000 (110,000 dollars).[[tcmb,time]]",
    "They brought in blocks of coal that weighed more than a ton apiece. There had to be slag on the hill, so Ford had the hillside painted black.[[tcmb]] The studio said that when the Welsh choir who were to sing in the film first saw it, they went down on their knees and wept.[[tcmt]]",
    "!! rw-still",
    "Walter Pidgeon was the minister. Maureen O’Hara was Angharad, Donald Crisp and Sara Allgood were the father and mother, and Huw was an English boy of thirteen called Roddy McDowall.[[time,reel]] Of all those with a part worth the name, Rhys Williams was the only one from Wales.[[tcmt]] He had been brought in to advise, and to coach them in the way they spoke. He ended up in the cast.[[reel]] There was not much time to get it right once the camera was running. Ford rarely took a shot more than three times, and nearly everything that he took is in the film.[[tcmb]]",
    "## Dai Bando’s Lesson",
    "Huw goes to the National School, and the master, Mr Jonas, mocks him for a dirty little sweep, and later on beats him.[[tcmt]] The Morgans have a friend, Dai Bando, who was a boxing champion in his time. He goes to see Mr Jonas, and takes his crony with him, who is played by Barry Fitzgerald.[[time,reel]]",
    "‘And how would you measure a man who would use a stick on a boy one-third his size?’ asks Dai Bando. ‘Now, you are good in the use of a stick, but boxing is my subject, according to the rules laid down by the good Marquess of Queensberry … And happy I am to pass on my knowledge to you.’[[tcmt]]",
    "Then he passes it on. Time magazine called the drubbing ‘a masterpiece of comic justice’.[[time]] ‘The scene in which he tries to teach Mr. Jonas, the schoolmaster, how to box is not to be missed,’ says Reel Classics.[[reel]] It was his first film, and he had a speech in it that was still being quoted seventy years afterwards.[[tcmt]]",
    "## The Voice of the Valley",
    "He was very nearly the voice of the whole film. Old Huw is never seen. He is heard, remembering. ‘I am packing my belongings in the shawl my mother used to wear when she went to the market,’ he says at the start. ‘And I’m going from my valley.’[[tcmt]] Ford asked Rhys Williams to record it. The pictures were cut to fit his reading.[[tcmb]] That mattered more than usual in this film, because long stretches of it are nearly silent. The people go about the village and the mine, and the voice tells you what it was like.[[time]] When Time reviewed the film in November it gave the unseen voice as his.[[time]]",
    "But Ford had begun to worry. People were going to see Dai Bando knock a schoolmaster about, and they would know the voice. He had it done again, by Irving Pichel, an American actor and director. Only the film was cut already, so Pichel had to keep to the rhythm that Williams had set, line by line.[[tcmb]] The voice on the famous opening is Pichel’s, and the time it keeps is a Clydach man’s. In Britain they heard the man himself. For a while the prints that were sent over still had Rhys Williams on them.[[tcmb]]",
    "!! rw-poster",
    "The film opened on 28 October 1941.[[tcmb]] It took more money than anything else Fox made that year.[[tcmt]] One New York critic praised it for ‘the majesty of plain people’.[[levy]] It was up for ten Academy Awards and won five, and one of them was for Best Picture.[[reel]]",
    "## Seventy Films",
    "After that they knew what to do with him. In 1942 he was in Mrs Miniver, as Horace, the friend of the Minivers and a very particular friend of their maid. That was the Best Picture of its year as well, so he had been in it two years running. It was also the first of five that he made with Greer Garson.[[reel]] He was in Random Harvest, too, that year, and in Gentleman Jim, a picture about another boxer.[[tmdb]]",
    "He went back to New York in between. In the autumn of 1942 he was in The Morning Star, for three weeks, and then he played a ship’s captain in Lifeline, which lasted for eight performances, and from the next March he was in Harriet, which lasted for more than a year.[[ibdb]] Helen Hayes played Harriet Beecher Stowe, who wrote Uncle Tom’s Cabin, and he was her husband, Calvin.[[harriet]] In Chicken Every Sunday, in 1944, he was one of the stars.[[ibdb]] The last time that Broadway saw him was in the spring of 1949, for eleven days, in The Biggest Thief in Town.[[ibdb]]",
    "When Warner Brothers came to film The Corn Is Green, with Bette Davis, they sent for people from the Broadway cast.[[tcmc]] He played Mr Jones again, and again he was the technical adviser.[[reel]] This time they had put the Welsh village indoors. It stood on a sound stage, with roads made out of four hundred cubic yards of plywood covered with earth. There were twenty tons of turf that had to be watered and mown every day. There were a hundred goats too, and somebody had to keep feeding them, or they would have eaten the grass.[[tcmc]]",
    "He was in The Spiral Staircase, and The Farmer’s Daughter, and The Bells of St Mary’s with Bing Crosby and Ingrid Bergman.[[tmdb,reel]] He was Lucilius in the Julius Caesar of 1953. He was a priest in a musical, with Ethel Merman and Marilyn Monroe.[[tmdb,reel]] He was in Westerns, a great many of them: Johnny Guitar, and at sixty-seven The Sons of Katie Elder. He was a constable, an inspector, a judge, a doctor. When television came he went into that, and turned up in Superman and Maverick and Wagon Train, and in six episodes of The Rifleman. In Mission: Impossible, in 1967, he was a prime minister.[[tmdb]]",
    "It was the trade of a character actor, and he followed it in Hollywood for nearly thirty years. The Movie Database has him in eighty films and thirty-five television programmes.[[tmdb]] ‘One of Hollywood’s most authentic Welshmen’ is what Reel Classics calls him.[[reel]]",
    "## The Last Day of the Year",
    "He died at Santa Monica, by the sea, on 28 May 1969. He was seventy-one.[[ibdb]] The last of his films, in which he was a judge, came out the year after.[[tmdb]]",
    "Santa Monica is a few miles along the shore from the hills where they put up a village for the sake of one film. The film is there yet, and in it a schoolmaster with a stick is asked how he would measure a man, by somebody who knows.[[tcmb,tcmt]] The nickel works at Clydach is still running.[[cite:g08-coflein-mond]] A boy who was born beside the Tawe on the last day of 1897 went out and was the Captain of the Welshmen, and Owain Glyndŵr, and Dai Bando, and when Hollywood wanted to sound like Wales, it had to ask him how.",
])

P_CY = _own([
    "Yn 1941 roedd ar stiwdio ffilm eisiau pentref glofaol Cymreig, ac ni allai fynd i Gymru i’w gael, am fod rhyfel. Felly cododd un yn y bryniau sych y tu ôl i Malibu, ar bedwar ugain erw. Roedd ar y seiri angen rhywbeth i’w gopïo. Enw un o’r lleoedd a gopïwyd, yn sillafiad y stiwdio, oedd ‘Clyddach-cum Tawe’.[[tcmb]]",
    "Gallai un dyn ar y set fod wedi dweud wrthynt sut i’w sillafu. Yno y ganed ef. Deuai Rhys Williams o Glydach yng Nghwm Tawe, ac roedd y stiwdio wedi’i gyflogi i ddysgu i’w hactorion sut i siarad.[[ibdb,reel]] Roedd yn llawn sêr, a phrin yr un ohonynt yn Gymro na Chymraes.[[tcmt]]",
    "Yna rhoddodd John Ford, y cyfarwyddwr, ef yn y llun. Rhoddodd iddo ran Dai Bando, yr hen baffiwr sy’n mynd i’r ysgol i roi gwers i’r meistr. Tair a deugain oed oedd Williams. Ni fuasai mewn ffilm erioed o’r blaen, a bu ynddynt weddill ei oes.[[reel,tcmt,tmdb]]",
    "|| Pwy | Rhys Williams, actor",
    "|| Ganed | 31 Rhagfyr 1897, Clydach, Cwm Tawe",
    "|| Broadway | Shakespeare gyda Maurice Evans; The Corn Is Green gydag Ethel Barrymore",
    "|| Rhan enwocaf | Dai Bando yn How Green Was My Valley, 1941",
    "|| Ffilmiau | Dros saith deg",
    "|| Bu farw | 28 Mai 1969, Santa Monica, California",
    "## Clydach ar lan Tawe",
    "Fe’i ganed ar ddiwrnod olaf 1897.[[ibdb]] O’i afon y caiff y pentref ei enw, a’r dŵr cysgodol oedd ei ystyr i Thomas Morgan, a ysgrifennodd ar enwau lleoedd Cymru.[[cite:t3c-morgan-clydach]] Gwlad ffermio ydoedd nes i Gamlas Abertawe ddod drwodd gan mlynedd ynghynt, i ddod â’r glo i lawr o ben ucha’r cwm. Daeth y gweithfeydd ar ôl y gamlas, a nhw a’i gwnaeth yn bentref.[[cite:g08-scs-history,g08-coflein-swcanal]] Roedd dau a deugain o felinau a gefeiliau a ffwrneisi ar hyd y gamlas a gâi eu pŵer o’i dŵr.[[cite:t3c-scs-water]] Roedd gefail yno erbyn 1787, ac roedd dwy ysgol, un Frutanaidd ac un Genedlaethol, y ddwy wedi’u codi yn 1862.[[cite:t3c-pcw-llangiwg]]",
    "Pan oedd yn bedair oed agorodd y mwyaf ohonynt. Roedd Ludwig Mond wedi darganfod sut i buro nicel drwy ei droi’n nwy, a chludid y mwyn dros y môr o Ganada i wneud hynny yng Nghlydach. Y Mond oedd enw pawb ar y lle. Mae’n dal i weithio, y tu ôl i’w ffrynt o frics coch rhwng y gamlas a’r afon, a cherflun Ludwig Mond dros y ffordd.[[cite:g08-coflein-mond]]",
    "!! rw-mond",
    "-> town-clydach.html | Clydach, y gamlas a’r Mond",
    "Âi’r cychod heibio o hyd ar y gamlas, a cheffylau’n eu tynnu, drwy gydol ei fachgendod. Ni pheidiodd y fasnach arni tan 1931.[[cite:g08-coflein-swcanal,rv8-crt-swcanal]] Felly o bentref gwaith Cymreig go iawn y daeth y dyn a oedd i hyfforddi’r sêr, a dyna’r union beth y byddai ar Hollywood ei eisiau.",
    "## Capten y Cymry",
    "Mae ei enw ar raglen yn Broadway am y tro cyntaf adeg Nadolig 1930, yn Alice in Wonderland.[[ibdb]] Trodd yn dair ar ddeg ar hugain oed y Nos Galan honno. Ar ôl hynny nid oes dim ar Broadway am chwe blynedd. Yna ym mis Chwefror 1937 llwyfannodd actor o Sais o’r enw Maurice Evans Richard II Shakespeare, yn Theatr y St. James yn Efrog Newydd, a rhedodd am 133 o berfformiadau. Roedd Rhys Williams ynddi o’r noson gyntaf. Helpai reolwr y llwyfan, ac roedd ganddo dair rhan fach. Herald oedd un a gwas stabl oedd un arall. Y drydedd oedd Capten mintai o Gymry.[[ibdb]]",
    "Rhan fer yw hi ac un dda. Mae’r Brenin wedi mynd i Iwerddon, ac mae byddin yn disgwyl amdano yng Nghymru. Mae wedi disgwyl deng niwrnod, ac nid oes newydd. Daw’r Capten ymlaen i ddweud eu bod yn mynd adref. Maent yn meddwl bod y Brenin wedi marw. Mae’r coed llawryf yn eu gwlad i gyd wedi gwywo, meddai, a bu sêr gwib.[[stwo]] Gan ddyn o Gwm Tawe y clywodd Efrog Newydd hynny, a’i glywed eto pan ddaeth y ddrama’n ôl yr hydref hwnnw, ac eto yn 1940.[[ibdb]]",
    "Aeth y cwmni â’r ddrama ar daith. Ar noson olaf 1937 yn Toronto yr oeddent, a chan fod y theatr yn rhydd o Richard am un noson, gwnaethant Henry IV yn ei lle, am y noson honno’n unig, ac roedd Williams ynddi.[[mirvish]] Dyna ei ben-blwydd yn ddeugain oed.",
    "## Owain Glyndŵr ar Broadway",
    "Yn 1938 gwnaethant Hamlet, a’i gwneud i gyd, bob gair, peth nas gwnaed yn Efrog Newydd o’r blaen. Ef oedd Brenin y Chwaraewyr.[[hamlet,ibdb]] Yna ar 30 Ionawr 1939 daethant â Henry IV i’r St. James. Maurice Evans oedd Falstaff. Margaret Webster a gyfarwyddodd. Ac i Rhys Williams yr aeth rhan Owen Glendower.[[henry]]",
    "Dyma enw Shakespeare ar Owain Glyndŵr, Tywysog brodorol olaf Cymru, ac mae’n rhan fawr i Gymro. Dywed fod wyneb y nef yn llawn o siapiau tanllyd ar y noson y ganed ef. Dywed y gall alw ysbrydion o’r dyfnder mawr. Mae Hotspur, sy’n Sais ac yn ddiamynedd, yn gofyn a ydynt yn dod pan fydd yn galw arnynt.[[sone]]",
    "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog brodorol olaf Cymru",
    "Mae Cymraeg yn yr olygfa honno. Nid ysgrifennodd Shakespeare mohoni. Dim ond dweud a wna’r cyfarwyddiadau llwyfan fod Glendower yn siarad â’i ferch yn Gymraeg, a’i bod hithau’n ei ateb yn yr un iaith, ac wedyn mae’n canu cân Gymraeg.[[sone]] Dywed Glendower wrth yr arglwyddi Seisnig y medr siarad eu hiaith hwy gystal â hwythau, a’i fod wedi gosod llawer cân Saesneg ar y delyn.[[sone]] Rhedodd y ddrama am saith deg pedwar o berfformiadau,[[henry]] ac mae gan Hotspur linell ynddi a allai fod wedi’i hysgrifennu am ddewis yr actor: nad oes neb, yn ei dyb ef, yn siarad gwell Cymraeg.[[sone]]",
    "## Cynorthwyydd Miss Moffat",
    "Y flwyddyn wedyn daeth drama am Gymru gan Gymro. O’i fachgendod ei hun yr oedd Emlyn Williams wedi ysgrifennu The Corn Is Green. Mae athrawes yn agor ysgol mewn pentref glofaol tlawd, ac yn cael hyd i löwr ifanc disglair ei feddwl, ac mae’r ddau’n mynd ati i gael addysg iddo.[[tcmc]] Agorodd yn Efrog Newydd ar 26 Tachwedd 1940. Ethel Barrymore oedd Miss Moffat, a mawr fu’r clod iddi, a rhedodd tan fis Ionawr 1942.[[corn,ibdb,tcmc]]",
    "Roedd Rhys Williams ynddi ddwywaith drosodd. Ar y llwyfan ef oedd John Goronwy Jones, y clerc siop sy’n ei helpu gyda’r ysgol.[[corn,reel]] Yn y rhaglen mae i lawr hefyd yn Gynorthwyydd i’r Cyfarwyddwr.[[corn]] Herman Shumlin a gyfarwyddodd, ac roedd ganddo ddyn o Gwm Tawe wrth ei benelin. Felly yr oedd hi yn 1941, pan oedd ar Hollywood eisiau rhywun a fedrai ddysgu acen.",
    "## Pentref ym Mryniau California",
    "Nofel Richard Llewellyn oedd How Green Was My Valley, ac mae’n sôn am deulu glofaol, y Morganiaid, a’r mab ieuengaf, Huw, sy’n adrodd yr hanes yn hen ŵr.[[levy,time]] Twentieth Century-Fox oedd yn gwneud y ffilm. Oherwydd y rhyfel yn Ewrop ni ellid ffilmio dramor. Dewiswyd lle o’r enw Brent’s Crags a chodi’r cyfan yno, pentref Cymreig bryniog o frics a cherrig, a’r pwll gydag ef. Costiodd tua £27,000 (110,000 o ddoleri).[[tcmb,time]]",
    "Daethant â blociau o lo a bwysai dros dunnell yr un. Rhaid oedd cael gwastraff glo ar y bryn, felly parodd Ford beintio’r llethr yn ddu.[[tcmb]] Dywedodd y stiwdio i’r côr Cymreig a oedd i ganu yn y ffilm fynd ar eu gliniau ac wylo pan welsant ef gyntaf.[[tcmt]]",
    "!! rw-still",
    "Walter Pidgeon oedd y gweinidog. Maureen O’Hara oedd Angharad, Donald Crisp a Sara Allgood oedd y tad a’r fam, a bachgen o Sais tair ar ddeg oed o’r enw Roddy McDowall oedd Huw.[[time,reel]] O bawb a chanddynt ran gwerth sôn amdani, Rhys Williams oedd yr unig un o Gymru.[[tcmt]] Daethpwyd ag ef i mewn i gynghori, ac i’w hyfforddi yn eu ffordd o siarad. Yn y cast y gorffennodd.[[reel]] Nid oedd llawer o amser i’w gael yn iawn unwaith yr oedd y camera’n rhedeg. Anaml y tynnai Ford unrhyw lun fwy na theirgwaith, ac mae bron popeth a dynnodd yn y ffilm.[[tcmb]]",
    "## Gwers Dai Bando",
    "Mae Huw’n mynd i’r Ysgol Genedlaethol, ac mae’r meistr, Mr Jonas, yn ei wawdio’n lanhäwr simneiau bach brwnt, ac yn ddiweddarach yn ei guro.[[tcmt]] Mae gan y Morganiaid ffrind, Dai Bando, a fu’n bencampwr bocsio yn ei ddydd. Mae’n mynd i weld Mr Jonas, ac yn mynd â’i gyfaill gydag ef, a chwaraeir gan Barry Fitzgerald.[[time,reel]]",
    "Mae Dai Bando’n gofyn sut y byddai mesur dyn a ddefnyddiai ffon ar fachgen draean ei faint. Un da â’r ffon yw’r meistr, meddai, ond bocsio yw ei bwnc yntau, yn ôl rheolau’r Ardalydd Queensberry da, a hapus yw ef i drosglwyddo ei wybodaeth.[[tcmt]]",
    "Yna mae’n ei throsglwyddo. Campwaith o gyfiawnder digrif oedd y gurfa i gylchgrawn Time.[[time]] Ni ddylai neb golli’r olygfa lle mae’n ceisio dysgu’r ysgolfeistr sut i focsio, medd Reel Classics.[[reel]] Hon oedd ei ffilm gyntaf, ac roedd ganddo araith ynddi a ddyfynnid o hyd saith deg mlynedd wedyn.[[tcmt]]",
    "## Llais y Cwm",
    "Bu ond y dim iddo fod yn llais i’r ffilm gyfan. Ni welir yr hen Huw byth. Fe’i clywir, yn cofio. Mae’n pacio’i eiddo, meddai ar y dechrau, yn y siôl a wisgai ei fam i fynd i’r farchnad, ac yn gadael ei gwm.[[tcmt]] Gofynnodd Ford i Rhys Williams ei recordio. Torrwyd y lluniau i ffitio’i ddarlleniad ef.[[tcmb]] Roedd hynny’n bwysicach nag arfer yn y ffilm hon, am fod darnau hir ohoni bron yn fud. Mae’r bobl yn mynd o gwmpas y pentref a’r pwll, a’r llais sy’n dweud sut yr oedd hi.[[time]] Pan adolygodd Time y ffilm ym mis Tachwedd rhoddodd y llais anweledig fel ei lais ef.[[time]]",
    "Ond roedd Ford wedi dechrau poeni. Byddai pobl yn gweld Dai Bando’n dyrnu ysgolfeistr, a byddent yn adnabod y llais. Parodd ei wneud eto, gan Irving Pichel, actor a chyfarwyddwr o Americanwr. Ond roedd y ffilm wedi’i thorri eisoes, felly rhaid oedd i Pichel gadw at y rhythm a osodasai Williams, linell wrth linell.[[tcmb]] Llais Pichel sydd ar yr agoriad enwog, ac amseriad dyn o Glydach sydd iddo. Ym Mhrydain clywsant y dyn ei hun. Am gyfnod roedd Rhys Williams o hyd ar y copïau a anfonwyd drosodd.[[tcmb]]",
    "!! rw-poster",
    "Agorodd y ffilm ar 28 Hydref 1941.[[tcmb]] Gwnaeth fwy o arian na dim arall a wnaeth Fox y flwyddyn honno.[[tcmt]] Canmolodd un beirniad yn Efrog Newydd hi am fawredd pobl gyffredin.[[levy]] Roedd yn y ras am ddeg o Wobrau’r Academi ac enillodd bump, a’r Ffilm Orau yn un ohonynt.[[reel]]",
    "## Saith Deg o Ffilmiau",
    "Ar ôl hynny gwyddent beth i’w wneud ag ef. Yn 1942 roedd yn Mrs Miniver, fel Horace, ffrind y Minivers a ffrind arbennig iawn i’w morwyn. Honno oedd Ffilm Orau ei blwyddyn hithau, felly bu ef yn y Ffilm Orau ddwy flynedd yn olynol. Hon hefyd oedd y gyntaf o bump a wnaeth gyda Greer Garson.[[reel]] Roedd yn Random Harvest hefyd y flwyddyn honno, ac yn Gentleman Jim, ffilm am baffiwr arall.[[tmdb]]",
    "Âi’n ôl i Efrog Newydd rhwng y ffilmiau. Yn hydref 1942 roedd yn The Morning Star, am dair wythnos, ac yna chwaraeodd gapten llong yn Lifeline, a barhaodd am wyth perfformiad, ac o’r mis Mawrth wedyn roedd yn Harriet, a barhaodd am dros flwyddyn.[[ibdb]] Helen Hayes oedd Harriet Beecher Stowe, awdur Uncle Tom’s Cabin, ac yntau oedd ei gŵr, Calvin.[[harriet]] Yn Chicken Every Sunday, yn 1944, roedd yn un o’r sêr.[[ibdb]] Y tro olaf i Broadway ei weld oedd gwanwyn 1949, am un diwrnod ar ddeg, yn The Biggest Thief in Town.[[ibdb]]",
    "Pan ddaeth Warner Brothers i ffilmio The Corn Is Green, gyda Bette Davis, anfonasant am bobl o gast Broadway.[[tcmc]] Chwaraeodd ef Mr Jones eto, ac eto ef oedd y cynghorydd technegol.[[reel]] Y tro hwn roeddent wedi rhoi’r pentref Cymreig dan do. Safai ar lwyfan sain, a’i ffyrdd o bedwar can llathen giwbig o bren haenog wedi’i orchuddio â phridd. Roedd ugain tunnell o dyweirch yr oedd yn rhaid eu dyfrio a’u torri bob dydd. Roedd cant o eifr hefyd, a rhaid oedd i rywun ddal i’w bwydo, neu byddent wedi bwyta’r borfa.[[tcmc]]",
    "Roedd yn The Spiral Staircase, ac yn The Farmer’s Daughter, ac yn The Bells of St Mary’s gyda Bing Crosby ac Ingrid Bergman.[[tmdb,reel]] Ef oedd Lucilius yn Julius Caesar 1953. Bu’n offeiriad mewn ffilm gerdd, gydag Ethel Merman a Marilyn Monroe.[[tmdb,reel]] Bu mewn ffilmiau’r Gorllewin Gwyllt, lawer iawn ohonynt: Johnny Guitar, ac yn saith a thrigain The Sons of Katie Elder. Bu’n gwnstabl, yn arolygydd, yn farnwr, yn feddyg. Pan ddaeth teledu aeth i hwnnw, ac ymddangos yn Superman a Maverick a Wagon Train, ac mewn chwe phennod o The Rifleman. Yn Mission: Impossible, yn 1967, bu’n brif weinidog.[[tmdb]]",
    "Crefft yr actor cymeriad oedd hon, a dilynodd hi yn Hollywood am bron ddeng mlynedd ar hugain. Mewn pedwar ugain o ffilmiau a phymtheg ar hugain o raglenni teledu y mae The Movie Database yn ei restru.[[tmdb]] Un o Gymry mwyaf dilys Hollywood yw disgrifiad Reel Classics ohono.[[reel]]",
    "## Diwrnod Olaf y Flwyddyn",
    "Bu farw yn Santa Monica, wrth y môr, ar 28 Mai 1969. Un ar ddeg a thrigain oed oedd ef.[[ibdb]] Daeth yr olaf o’i ffilmiau, ac yntau’n farnwr ynddi, allan y flwyddyn wedyn.[[tmdb]]",
    "Mae Santa Monica ychydig filltiroedd ar hyd y lan o’r bryniau lle codwyd pentref er mwyn un ffilm. Mae’r ffilm yno o hyd, ac ynddi gofynnir i ysgolfeistr â ffon sut y byddai’n mesur dyn, gan rywun a ŵyr.[[tcmb,tcmt]] Mae’r gwaith nicel yng Nghlydach yn dal i redeg.[[cite:g08-coflein-mond]] Aeth bachgen a aned wrth afon Tawe ar ddiwrnod olaf 1897 allan i’r byd a bu’n Gapten y Cymry, ac yn Owain Glyndŵr, ac yn Dai Bando, a phan oedd ar Hollywood eisiau swnio fel Cymru, rhaid oedd gofyn iddo ef sut.",
])

STORY = dict(id="rhys-williams-hollywood-actor", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-clydach.html", "Clydach", "Clydach"), ("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Hollywood built a Welsh village in the California hills in 1941 and modelled it partly on Clydach. The man hired to teach the stars their accents was born in Clydach. Then Rhys Williams was given a part, Dai Bando the prizefighter, and stayed for more than seventy films.",
  sumCy="Cododd Hollywood bentref Cymreig ym mryniau California yn 1941, yn rhannol ar batrwm Clydach. Un o Glydach oedd y dyn a gyflogwyd i ddysgu eu hacen i’r sêr. Yna cafodd Rhys Williams ran, Dai Bando’r paffiwr, ac arhosodd am dros saith deg o ffilmiau.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"rhys-williams-hollywood-actor": dict(cy_slug="rhys-williams-hollywood-actor", picture="c:How Green Was My Valley (1941 poster - Style A).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "The Broadway League", "Rhys Williams", "Internet Broadway Database",
       "His birth, his death and every Broadway part.", "Ei eni, ei farw a phob rhan ar Broadway.", _IB),
      (_O, "The Broadway League", "King Henry IV, Part I, 1939", "Internet Broadway Database",
       "Rhys Williams as Owen Glendower.", "Rhys Williams yn Owen Glendower.", _H4),
      (_O, "The Broadway League", "The Corn Is Green, 1940", "Internet Broadway Database",
       "The first New York cast of Emlyn Williams’s play.", "Cast cyntaf drama Emlyn Williams yn Efrog Newydd.", _CO),
      (_O, "Time", "Cinema: The New Pictures", "24 November 1941",
       "The review of How Green Was My Valley.", "Yr adolygiad o How Green Was My Valley.", _TI),
      (_W, "Frank Miller", "Behind the Camera: How Green Was My Valley", "Turner Classic Movies, 22 April 2013",
       "How the village was built and the narration recorded.", "Sut y codwyd y pentref a recordio’r traethu.", _TB),
      (_W, "Margarita Landazuri", "The Corn Is Green (1945)", "Turner Classic Movies, 28 July 2003",
       "The film of the play.", "Ffilm y ddrama.", _TC),
      (_W, "Reel Classics", "Rhys Williams", "Reel Classics",
       "His work as adviser, coach and actor.", "Ei waith yn gynghorydd, yn hyfforddwr ac yn actor.", _RE),
      (_W, "The Movie Database", "Rhys Williams", "The Movie Database",
       "His films and television parts.", "Ei ffilmiau a’i rannau teledu.", _TM),
    ])}
