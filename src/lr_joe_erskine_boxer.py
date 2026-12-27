"""Joe Erskine of Tiger Bay, British and Empire heavyweight champion: a long read (story-joe-erskine-boxer.html,
/en/long-reads/joe-erskine-boxer, /cy/erthyglau/joe-erskine-bocsiwr). For 26 January, his birthday.

Read for this page (no Wikipedia, and no record site copied from it): Boxing News, 23 December 2020 (Alex Daley) and its list of
British heavyweight fights; welshboxers.com on Erskine, Richardson, Williams and Cuthbert Taylor; Jamie Clubb, 1 November 2023 (the 1959 fight round
by round); Boxing247, 2006 and 2010; Hunter Boxing; JO Sports (the programmes of 1956 and 1958); James Edyrn on Johansson; dmboxing on
Billy Walker; Rugby Paper and RugbyPass (Billy Boston); Leamington Observer (the colour bar); Byline Times (Tiger Bay); Welsh Sports Hall of
Fame, roll of honour.
Refused, so left alone: BoxRec, boxinghistory.org.uk, British Pathe, Papers Past, Chronicling America, Hansard, the National Library's Tiger Bay
page, The Free Library, BBC.
Sources differ: Boxing247 has him taking the Empire title from Cooper in September 1957; Boxing News and Clubb have Joe Bygraves holding it (he had
beaten Cooper for it that year), and Erskine taking it from him in November: the page follows them. The day he died is given as 2 or
18 February 1990: the page says February 1990.
"""
from lrkit import PD, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("je-")
_BN = "https://boxingnewsonline.net/features/joe-erskine-too-small-to-be-great/"
_BNC = "https://boxingnewsonline.net/features/clash-of-the-giants-11-key-british-heavyweight-fights/"
_WB = "https://welshboxers.com/hall-of-fame/joe-erskine/"
_DR = "https://welshboxers.com/hall-of-fame/dick-richardson/"
_JW = "https://welshboxers.com/hall-of-fame/johnny-williams/"
_CT = "https://welshboxers.com/hall-of-fame/cuthbert-taylor/"
_CL = "https://www.clubbchimera.com/post/our-enry-done-good-was-robinson-robbed-diary-entry-1"
_LUM = "https://boxing247.com/weblog/archives/128509"
_CHU = "https://boxing247.com/weblog/archives/110300"
_HB = "https://hunterboxing.net/2017/06/03/number-177-joe-erskine/"
_JO = "https://www.josportsinc.com/products/erskine-joe-johnny-williams-brian-london-trevor-snell-official-program-1956"
_JOJ = "https://www.josportsinc.com/products/johansson-ingemar-joe-erskine-official-program-1958"
_ED = "https://jamesedyrn.wordpress.com/tag/1952-olympic-games/"
_DM = "https://dmboxing.com/billy-walker/"
_TRP = "https://www.therugbypaper.co.uk/features/featured-post/37471/jackson-column-high-time-cardiff-put-up-a-statue-of-billy-boston/"
_RP = "https://www.rugbypass.com/news/dual-code-legend-and-welsh-sporting-icon-sir-billy-boston-dies-aged-92/"
_LEA = "https://leamingtonobserver.co.uk/news/national-honour-for-colour-bar-breaking-boxing-brothers/"
_BYL = "https://bylinetimes.com/2020/08/05/lost-cities-how-cardiffs-thriving-multicultural-hub-was-crushed/"
_HOF = "https://welsh-sports-hall-of-fame.wales/roll-of-honour/"

FIGS = {
    "erskine-maindy": fig("Maindy Pool & Cycle Track.jpg", "Seth Whales", PD,
        "Maindy, Cardiff, with its pool and cycle track. In Maindy Stadium Joe Erskine beat Dick Richardson and then Johnny Williams in the summer of 1956",
        "Maendy, Caerdydd, gyda’i bwll a’i drac seiclo. Yn Stadiwm Maendy y curodd Joe Erskine Dick Richardson ac yna Johnny Williams yn haf 1956", 1280, 960),
    "erskine-docks": fig("Coal Exchange, Butetown, January 2021 01.jpg", "No Swan So Fine", SA4,
        "The Coal Exchange in Mount Stuart Square, Butetown, in 2021. Joe Erskine grew up in this part of Cardiff",
        "Y Gyfnewidfa Lo yn Sgwâr Mount Stuart, Butetown, yn 2021. Yn y rhan hon o Gaerdydd y magwyd Joe Erskine", 1280, 960),
    "erskine-boston": fig("Cardiff Bay Rugby Codebreakers (3).jpg", "Sionk", SA4,
        "The Rugby Codebreakers statue in Cardiff Bay. Billy Boston, one of the three, lived in the same street as Joe Erskine",
        "Cerflun y Torwyr Côd ym Mae Caerdydd. Yn yr un stryd â Joe Erskine y trigai Billy Boston, un o’r tri", 500, 667),
}

CITES = dict([
    _src("bn", "Boxing News, 2020", "Boxing News, 2020", "Joe Erskine: too small to be great", "Alex Daley, Boxing News, 23 December 2020", "Alex Daley, Boxing News, 23 Rhagfyr 2020",
         "His parents, his amateur titles, the British and Empire championships, and what Angelo Dundee said of him.", "Ei rieni, ei deitlau amatur, pencampwriaethau Prydain a’r Ymerodraeth, a barn Angelo Dundee amdano.", _BN),
    _src("bnc", "Boxing News, British heavyweight fights", "Boxing News, gornestau pwysau trwm Prydain", "Clash of the giants: 11 key British heavyweight fights", "Boxing News", "Boxing News",
         "Cooper and Erskine: the cards, the eight fights, and Cooper’s own words.", "Cooper ac Erskine: y cardiau, yr wyth gornest, a geiriau Cooper ei hun.", _BNC),
    _src("wb", "Welsh boxers, Joe Erskine", "Welsh boxers, Joe Erskine", "Joe Erskine", "welshboxers.com, Welsh Boxing Hall of Fame", "welshboxers.com, Welsh Boxing Hall of Fame",
         "The whole career, from Tiger Bay to the crowds at his funeral.", "Yr yrfa gyfan, o Tiger Bay i’r tyrfaoedd yn ei angladd.", _WB),
    _src("dr", "Welsh boxers, Dick Richardson", "Welsh boxers, Dick Richardson", "Dick Richardson", "welshboxers.com, Welsh Boxing Hall of Fame", "welshboxers.com, Welsh Boxing Hall of Fame",
         "The Newport heavyweight, and the fight before 35,000 people in 1956.", "Y bocsiwr pwysau trwm o Gasnewydd, a’r ornest o flaen 35,000 o bobl yn 1956.", _DR),
    _src("jw", "Welsh boxers, Johnny Williams", "Welsh boxers, Johnny Williams", "Johnny Williams", "welshboxers.com, Welsh Boxing Hall of Fame", "welshboxers.com, Welsh Boxing Hall of Fame",
         "The champion from Barmouth, and the title fight in the rain.", "Y pencampwr o’r Bermo, a’r ornest yn y glaw am y teitl.", _JW),
    _src("ct", "Welsh boxers, Cuthbert Taylor", "Welsh boxers, Cuthbert Taylor", "Cuthbert Taylor", "welshboxers.com, Welsh Boxing Hall of Fame", "welshboxers.com, Welsh Boxing Hall of Fame",
         "The Merthyr boxer whom the colour bar kept from a British title.", "Y bocsiwr o Ferthyr a gadwyd rhag teitl Prydeinig gan y gwaharddiad lliw.", _CT),
    _src("cl", "Jamie Clubb, 2023", "Jamie Clubb, 2023", "Our ’Enry Done Good and Was Robinson Robbed?", "Jamie Clubb, clubbchimera.com, 1 November 2023", "Jamie Clubb, clubbchimera.com, 1 Tachwedd 2023",
         "Both men’s careers, and the fight of 17 November 1959 round by round from the film.", "Gyrfaoedd y ddau, a gornest 17 Tachwedd 1959 fesul rownd o’r ffilm.", _CL),
    _src("lum", "Boxing247, 2010", "Boxing247, 2010", "The Luminaries of Welsh Boxing History: Part Two", "Pavel Yakovlev, Boxing247, 8 June 2010", "Pavel Yakovlev, Boxing247, 8 Mehefin 2010",
         "Among the ten best heavyweights in the world, and the last years of his career.", "Ymhlith y deg gorau yn y byd, a blynyddoedd olaf ei yrfa.", _LUM),
    _src("chu", "Boxing247, 2006", "Boxing247, 2006", "George Chuvalo v Joe Erskine, October 2nd, 1961: The Greatest Win of Erskine’s Career", "James Slater, Boxing247, 4 October 2006", "James Slater, Boxing247, 4 Hydref 2006",
         "The night in Toronto, and what it cost Chuvalo.", "Y noson yn Toronto, a’r hyn a gostiodd i Chuvalo.", _CHU),
    _src("hb", "Hunter Boxing, 2017", "Hunter Boxing, 2017", "The 200 Greatest Heavyweights: Joe Erskine", "Hunter Boxing, 3 June 2017", "Hunter Boxing, 3 Mehefin 2017",
         "His date of birth, his size, his record and his style.", "Ei ddyddiad geni, ei faint, ei record a’i arddull.", _HB),
    _src("jo", "JO Sports, programme of 1956", "JO Sports, rhaglen 1956", "Joe Erskine v Johnny Williams, official programme, 27 August 1956", "JO Sports Inc.", "JO Sports Inc.",
         "The date and the place, and the first British heavyweight title fight in Cardiff.", "Y dyddiad a’r lle, a’r ornest gyntaf yng Nghaerdydd am deitl pwysau trwm Prydain.", _JO),
    _src("joj", "JO Sports, programme of 1958", "JO Sports, rhaglen 1958", "Ingemar Johansson v Joe Erskine, official programme, 21 February 1958", "JO Sports Inc.", "JO Sports Inc.",
         "The European title fight.", "Yr ornest am deitl Ewrop.", _JOJ),
    _src("ed", "James Edyrn", "James Edyrn", "Ingemar Johansson", "James Edyrn, jamesedyrn.wordpress.com", "James Edyrn, jamesedyrn.wordpress.com",
         "Johansson’s fights at Gothenburg on his way to the championship of the world.", "Gornestau Johansson yn Gothenburg ar ei ffordd i bencampwriaeth y byd.", _ED),
    _src("dm", "dmboxing.com, Billy Walker", "dmboxing.com, Billy Walker", "Billy Walker", "Jim Amato, dmboxing.com", "Jim Amato, dmboxing.com",
         "The Blond Bomber, and the last man whom Erskine boxed.", "Y ‘Blond Bomber’, y dyn olaf i Erskine ei wynebu.", _DM),
    _src("trp", "The Rugby Paper", "The Rugby Paper", "High time Cardiff put up a statue of Billy Boston", "Peter Jackson, The Rugby Paper", "Peter Jackson, The Rugby Paper",
         "Erskine at fly-half and Boston at centre in the Cardiff schools’ team.", "Erskine yn faswr a Boston yn ganolwr yn nhîm ysgolion Caerdydd.", _TRP),
    _src("rp", "RugbyPass, 2026", "RugbyPass, 2026", "Dual-code legend and Welsh sporting icon Sir Billy Boston dies, aged 92", "RugbyPass", "RugbyPass",
         "The two neighbours of Angelina Street.", "Y ddau gymydog o Angelina Street.", _RP),
    _src("lea", "The Leamington Observer", "The Leamington Observer", "National honour for ‘colour bar’ breaking boxing brothers", "The Leamington Observer", "The Leamington Observer",
         "The colour bar in British boxing, lifted in 1948, and Dick Turpin’s title.", "Y gwaharddiad lliw ym mocsio Prydain, a godwyd yn 1948, a theitl Dick Turpin.", _LEA),
    _src("byl", "Byline Times, 2020", "Byline Times, 2020", "Lost Cities: How Cardiff’s Thriving Multicultural Hub Was Crushed", "Byline Times, 5 August 2020", "Byline Times, 5 Awst 2020",
         "Tiger Bay in the memory of its people, and the forty-five streets that were pulled down.", "Tiger Bay yng nghof ei phobl, a’r pum stryd a deugain a dynnwyd i lawr.", _BYL),
    _src("hof", "Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru", "Roll of Honour", "Welsh Sports Hall of Fame", "Welsh Sports Hall of Fame",
         "Joe Erskine, induction number 202.", "Joe Erskine, rhif 202 ar y rhestr.", _HOF),
])

TITLE = "Joe Erskine: The Tiger Bay Boy Who Beat Henry Cooper Twice"
TITLE_CY = "Joe Erskine o Tiger Bay, a Gurodd Henry Cooper Ddwywaith"

P_EN = _own([
    "It poured with rain on Maindy Stadium in Cardiff on 27 August 1956, and the crowd that had come to see the boxing was drenched.[[jo,wb]] In the ring were two Welshmen, and they were boxing for the heavyweight championship of Britain. It had never happened before.[[bn]]",
    "One of them came from Barmouth, and had been champion already.[[jw]] The other was twenty-two. He came from the docks at the bottom of the town, and his name was Joe Erskine.[[wb]]",
    "It went the whole fifteen rounds. When it was over the boy from Tiger Bay was champion of Britain.[[jo,wb]]",
    "|| Born | Tiger Bay, Cardiff, 26 January 1934",
    "|| Parents | A Welsh mother and a Jamaican father",
    "|| Height and weight | 5 feet 11 inches, about fourteen stone",
    "|| Titles | British heavyweight champion, 1956 to 1958, and Empire champion, 1957 to 1958",
    "|| Record | 54 professional fights, 45 won, 8 lost, 1 drawn, 1954 to 1964",
    "|| Died | February 1990, aged 56",
    "## Angelina Street",
    "Butetown is the part of Cardiff that lies by the docks. The sailors called it Tiger Bay. They came in on the coal ships from every coast in the world, and a good many of them stayed. The first mosque in Wales was there, put up by Somali seamen, close to the Greek church.[[byl]]",
    "It was poor, and it had a bad name in other parts of the town. The people who lived there did not know the place that they read about. ‘Everybody helped each other out if they were in trouble,’ said Richard Cordle, who was born there. ‘It was like one big extended family.’ Neil Sinclair, who wrote its history, remembered what his mother used to say. She said that the League of Nations could learn a thing or two from Tiger Bay.[[byl]]",
    "!! erskine-docks",
    "Joe Erskine was born there on 26 January 1934.[[hb,cl]] His mother was Welsh and his father was from Jamaica.[[bn]] There was boxing in the family. His father had fought in the booths, the tents that went round with the fairs, where a man took on whoever came up out of the crowd.[[wb]]",
    "They lived in Angelina Street, and so did the Bostons. Billy Boston was six months younger than Joe.[[wb,trp]] The two boys played rugby together for the Cardiff schools. Joe was the fly-half and Billy was outside him in the centre, and that team beat everybody.[[trp,rp]]",
    "So out of one school side, and out of one street, came the champion heavyweight of Britain and a wing who scored 571 tries at rugby league and was made a knight for it.[[cite:sp-billy-boston-rfl-memoriam,sp-billy-boston-sky-knight]]",
    "!! erskine-boston",
    "-> person-billy-boston.html | Sir Billy Boston, the boy from the same street",
    "Paul Robeson came to Tiger Bay in 1949, when Joe Erskine was a boy there of fifteen. An uncle of his by marriage lived in Loudoun Square. A crowd gathered outside the house to see the great Black American singer.[[cite:pr-sw-tiger]]",
    "## A Door that had been Shut",
    "Joe gave up the rugby and kept to the boxing. He went to the Victoria Park club, and won one schoolboy title after another.[[rp,bn]]",
    "A few years earlier it could not have led him very far. Until 1948 there was a colour bar in British boxing. A man who was not white could fight for his living, but he could not fight for a British title. Dick Turpin of Leamington was the first to win one when the bar was lifted.[[lea]] It came too late for Cuthbert Taylor of Merthyr. He was good enough to box the best in the world, and he never got a chance at the title of his own country.[[ct]]",
    "Joe Erskine was fourteen years old in 1948. The door was open when he got to it.[[lea,hb]]",
    "In 1953, at nineteen, he won the ABA championship, and that made him the amateur heavyweight champion of Britain.[[bn,wb]] He won one tournament after another in the forces as well.[[lum]]",
    "It was the time of National Service, and there was a young Londoner in the Army who boxed too. They used to play cards together. He had met Erskine in the ring for the first time in the semi-final of the ABA championships of 1952. They boxed three times as amateurs, and Erskine won two. The Londoner’s name was Henry Cooper.[[bnc,cl]]",
    "## Thirty Fights",
    "Erskine turned professional in March 1954. Benny Jacobs managed him and Freddie Elvin trained him.[[cl,wb]] In his first ten months he had fifteen fights, and won fourteen, and drew the other.[[cl]]",
    "He was small for a heavyweight. He was not made to stand in front of big men and trade punches with them. He had quick hands and quick feet, and he won by moving and thinking, and by not being there when the punch came.[[hb,cl]] A writer in Boxing Monthly called him ‘probably one of the finest technicians in British heavyweight history’.[[lum]]",
    "One of the men he outpointed was Uber Bacilieri of Italy, who had stopped Henry Cooper earlier that year. On 15 November 1955 he met Cooper himself again, for money this time, over ten rounds. The winner would be next in line for the championship. Erskine won on points.[[cl,bn]] The Boxing Writers’ Club named him the best young boxer of the year.[[bn]]",
    "-> person-jim-driscoll.html | Jim Driscoll, the Cardiff master who came before him",
    "Then he had to get past Newport. Dick Richardson was the same age as Erskine, and four inches taller, and he hit much harder. He was a milkman’s son from Maesglas. He had been a plasterer, and he had ridden a motorcycle round the wall of death in a circus.[[dr]]",
    "They met in May 1956 at Maindy Stadium, and about 35,000 people came to see it.[[bn,wb]] In the fifth round Richardson knocked him down. Nobody had ever done that before. Erskine got up, and went back to his boxing, and at the end he was a long way ahead.[[wb]] There are people who say that it was the best heavyweight fight ever seen in Wales. The man he beat that day was no small thing either. Four years later Dick Richardson was the champion of Europe.[[dr]]",
    "!! erskine-maindy",
    "## Two Welshmen for the Title",
    "Don Cockell had given up the British championship, and the place was empty.[[bn]] Three months after the Richardson fight Erskine was back at Maindy to box Johnny Williams for it.[[wb]]",
    "Williams was twenty-nine. He was born in Barmouth, and he had been brought up in Rugby, where he had learned to use his fists in the school playground. He was in the boxing booths at ten. He too was a clever boxer who often gave weight away. In 1952 he had won the British and the Empire titles, and seven months later he had lost them both.[[jw]]",
    "It was north Wales against south Wales, and it was the first British heavyweight title fight ever held in Wales.[[jw,wb]] The people came in their thousands and sat in the rain. The older man and the younger one boxed for fifteen rounds, and Erskine had it on points.[[jw,wb,jo]] Williams fought once more after that, and then he gave it up and farmed near Rugby.[[jw]]",
    "Erskine was champion of Britain, and he had been a professional for two and a half years. He had not lost once.[[cl,wb]]",
    "It could not last for ever. In February 1957 he went to Earls Court to meet Nino Valdes of Cuba, one of the best heavyweights in the world.[[bn,hb]] Valdes knocked him down after thirty seconds, and it was all over in the first round. It was his thirty-first fight.[[hb]]",
    "## Two Belts",
    "Some boxers never get over a night like that. Three months later Erskine was in the ring again, and winning.[[hb]] In September he defended his title against Henry Cooper, and beat him on points for the second time.[[bn,cl]]",
    "In November he fought for the championship of the British Empire. Joe Bygraves held it. He was born in Kingston in Jamaica, the country of Erskine’s father, and had come to Britain at fifteen. He had knocked out Cooper that same year. Erskine outboxed him, and now he had both titles.[[bn,cl]]",
    "That left Europe, and there was more than Europe in it. Ingemar Johansson of Sweden was the champion, and nobody had ever beaten him. Erskine was promised that if he won he would fight Floyd Patterson for the championship of the world.[[bn,hb]]",
    "They met at Gothenburg, Johansson’s own city, on 21 February 1958.[[joj,ed]] The Swede was bigger, and he was a tremendous puncher. Erskine boxed on, round after round. He was still there in the thirteenth, and he was taking so much that his own corner stopped it.[[bn,hb,lum]] Three fights after that, Johansson took the world title from Patterson.[[bn]]",
    "In June 1958 Erskine lost both his belts to Brian London, in eight rounds. His skin cut easily, and it let him down that night, as it did on others.[[wb,lum]]",
    "## The Man in the Other Corner",
    "He had lost three times in sixteen months. But in February 1959 the American Willie Pastrano came to Wembley, and he was ranked with the best in the world.[[lum,wb]] There was a boy from Merthyr on the same bill, in his first fight as a professional. He was Howard Winstone.[[cite:v18c7-bvb-pro]]",
    "Erskine outclassed Pastrano over ten rounds.[[wb,cl]] It was one of the best wins of his life. Pastrano went on to be light-heavyweight champion of the world.[[bn,wb]] In his corner was Angelo Dundee, who was later the trainer of Muhammad Ali.[[wb,hb]] Dundee did not forget it. He wrote in his book that Erskine would have beaten the world if only he had been a bigger man with a harder punch.[[bn]]",
    "Erskine beat Dick Richardson a second time that summer.[[cl,bn]] And then there was Cooper again. By now it was Cooper who held the titles, for he had taken them from London, and it was Erskine who wanted them.[[cl]]",
    "The hall at Earls Court had 18,000 seats, and every one was sold.[[cl]] It was 17 November 1959. In the first round Erskine stumbled and touched the floor, and as he was getting up Cooper hit him with the left hook. The referee let it go. At the end of the fifth Cooper hit him again, right on the bell or just after it, and Benny Jacobs came up out of the corner in a fury to complain.[[cl,wb]]",
    "Erskine shook his head clear and went on. He circled and jabbed, with a cut over his eye, and Cooper came after him.[[cl]] In the twelfth he was down, and up, and down, and up again. The last left hook threw him across the bottom rope, and he lay there on his back, bent like a bow.[[cl,wb]] There were five seconds left in the round.[[cl]]",
    "Harry Carpenter was describing it for the BBC. ‘He’s arched there like a bow over the bottom ropes,’ he said.[[wb]] Cooper had a picture of his own for it. He had left him, he said, ‘arched backwards over the bottom rope like a giant violin bow’.[[bnc]] It is the most famous of all their fights, and there is film of it still.[[wb,cl]] That December The Ring, the great boxing magazine of New York, put Erskine ninth among the heavyweights of the world.[[lum]]",
    "Benny Jacobs would not let that punch at the bell rest, and it got Erskine another fight. In March 1961 Cooper’s left jab cut his face so badly that he could not go on after the fifth round. In 1962 they met for the last time, and the cuts stopped him again, in the ninth.[[bnc,wb,lum]] That made eight fights between them, counting the ones when they were boys in vests, and four to each.[[bnc,chu]] Cooper came to be one of the best-loved boxers that Britain has had.[[cl]] He said that if Erskine had only punched his weight, he would have been heavyweight champion of the world.[[bnc]]",
    "## Toronto",
    "There was one more great night, between the last two of those fights with Cooper, and it was a long way from Cardiff. George Chuvalo of Toronto was twenty-four, and as hard as nails. In more than ninety fights nobody ever knocked him off his feet. If he won his next one, he was to box Floyd Patterson for the world title. They sent for Joe Erskine to be the man he beat.[[chu,wb]]",
    "It was 2 October 1961. Chuvalo could not find him. Erskine was never where the punch was going, and it drove Chuvalo wild. He started to use his head. In the fifth round the referee had seen enough, and disqualified him.[[wb,chu]]",
    "Somebody else got the fight with Patterson.[[chu]]",
    "## The Last Bell",
    "In 1963 he went to Germany and lost to Karl Mildenberger, one of the best in Europe. He was still good enough to beat most of the young men who were coming up at home. He outpointed Jack Bodell, and Johnny Prescott after him.[[bn,lum]] In October 1964 he met Billy Walker of London, the Blond Bomber, whom the crowds adored.[[lum,dm,hb]] The judging went to Walker, and there were a good many who did not agree with it.[[lum]] It was Erskine’s last fight. He was thirty.[[hb,lum]]",
    "He had boxed fifty-four times in ten years, and won forty-five.[[hb]] For three years, from 1958 to 1960, The Ring had him among the ten best heavyweights in the world.[[lum]] He did it at a weight that would put him in a different class today. There is a division now for men of up to fourteen stone four, between the light-heavyweights and the big men, and it would have fitted Joe Erskine like a glove. It was made in the late 1970s, long after he had stopped.[[bn]]",
    "The Tiger Bay that he came from went as well. From the early 1960s the council pulled it down. Forty-five streets of old houses were lost, and two blocks of flats, sixteen storeys high, went up in Loudoun Square.[[byl]]",
    "The years after boxing brought him personal troubles and money troubles, but Cardiff never stopped loving him.[[wb]] Joe Erskine died in February 1990, at fifty-six.[[hb,wb]] There were great crowds at his funeral.[[wb]] He is in the Welsh Sports Hall of Fame today, number 202 on the roll.[[hof]]",
    "He was a dock-side boy with a father from Jamaica and a mother from Wales, and he was too small for the work that he chose. He beat Henry Cooper twice, and Richardson twice, and Williams in the rain, and Willie Pastrano, and he brought the heavyweight title of Britain home to Tiger Bay.[[bn,wb]] Angelo Dundee and Henry Cooper both said the same thing about him. The only thing that Joe Erskine did not have was a heavier punch.[[bn,bnc]]",
])

P_CY = _own([
    "Roedd hi’n arllwys y glaw ar Stadiwm Maendy yng Nghaerdydd ar 27 Awst 1956, a gwlychwyd hyd at y croen y dyrfa a ddaethai i weld y bocsio.[[jo,wb]] Yn y cylch roedd dau Gymro, ac roeddent yn bocsio am bencampwriaeth pwysau trwm Prydain. Nid oedd wedi digwydd erioed o’r blaen.[[bn]]",
    "O’r Bermo y dôi’r naill, a bu’n bencampwr eisoes.[[jw]] Dwy ar hugain oed oedd y llall. O’r dociau yng ngwaelod y dref y dôi ef, a’i enw oedd Joe Erskine.[[wb]]",
    "Aeth i’r pen, bymtheg rownd. Pan oedd drosodd roedd y bachgen o Tiger Bay yn bencampwr Prydain.[[jo,wb]]",
    "|| Ganed | Tiger Bay, Caerdydd, 26 Ionawr 1934",
    "|| Rhieni | Mam o Gymraes a thad o Jamaica",
    "|| Taldra a phwysau | 5 troedfedd 11 modfedd, tua phedair stôn ar ddeg",
    "|| Teitlau | Pencampwr pwysau trwm Prydain, 1956 i 1958, a’r Ymerodraeth, 1957 i 1958",
    "|| Record | 54 gornest broffesiynol, ennill 45, colli 8, 1 gyfartal, 1954 i 1964",
    "|| Bu farw | Chwefror 1990, yn 56 oed",
    "## Angelina Street",
    "Butetown yw’r rhan o Gaerdydd sydd wrth y dociau. Tiger Bay oedd enw’r morwyr arni. Daethant i mewn ar y llongau glo o bob arfordir yn y byd, ac arhosodd llawer ohonynt. Yno yr oedd y mosg cyntaf yng Nghymru, a godwyd gan forwyr o Somalia, yn agos at eglwys y Groegiaid.[[byl]]",
    "Lle tlawd ydoedd, ac roedd iddo enw drwg mewn rhannau eraill o’r dref. Nid oedd y bobl a drigai yno yn adnabod y lle y darllenent amdano. Byddai pawb yn helpu ei gilydd mewn trafferth, meddai Richard Cordle, a aned yno, fel un teulu mawr. Cofiai Neil Sinclair, a ysgrifennodd hanes y lle, beth a ddywedai ei fam. Gallai Cynghrair y Cenhedloedd ddysgu peth neu ddau gan Tiger Bay, meddai hi.[[byl]]",
    "!! erskine-docks",
    "Yno y ganed Joe Erskine ar 26 Ionawr 1934.[[hb,cl]] Cymraes oedd ei fam, ac o Jamaica y dôi ei dad.[[bn]] Roedd bocsio yn y teulu. Bu ei dad yn ymladd yn y bythau, y pebyll a deithiai gyda’r ffeiriau, lle byddai dyn yn wynebu pwy bynnag a ddôi o’r dyrfa.[[wb]]",
    "Yn Angelina Street yr oeddent yn byw, a’r teulu Boston hefyd. Roedd Billy Boston chwe mis yn iau na Joe.[[wb,trp]] Chwaraeai’r ddau fachgen rygbi gyda’i gilydd i ysgolion Caerdydd. Joe oedd y maswr a Billy y tu allan iddo yn y canol, a churodd y tîm hwnnw bawb.[[trp,rp]]",
    "Felly o un tîm ysgol, ac o un stryd, y daeth pencampwr pwysau trwm Prydain ac asgellwr a sgoriodd 571 cais yn rygbi’r gynghrair ac a wnaed yn farchog am hynny.[[cite:sp-billy-boston-rfl-memoriam,sp-billy-boston-sky-knight]]",
    "!! erskine-boston",
    "-> person-billy-boston.html | Syr Billy Boston, y bachgen o’r un stryd",
    "Daeth Paul Robeson i Tiger Bay yn 1949, pan oedd Joe Erskine yn fachgen pymtheg oed yno. Yn Loudoun Square y trigai ewythr iddo drwy briodas. Ymgasglodd tyrfa y tu allan i’r tŷ i weld y canwr Du mawr o America.[[cite:pr-sw-tiger]]",
    "## Drws a Fu ar Gau",
    "Rhoddodd Joe’r gorau i’r rygbi a chadw at y bocsio. Aeth i glwb Victoria Park, ac enillodd un teitl bechgyn ysgol ar ôl y llall.[[rp,bn]]",
    "Ychydig flynyddoedd ynghynt ni allai hynny fod wedi mynd ag ef ymhell. Hyd 1948 roedd gwaharddiad lliw ym mocsio Prydain. Gallai dyn nad oedd yn wyn ymladd am ei fywoliaeth, ond ni châi ymladd am deitl Prydeinig. Dick Turpin o Leamington oedd y cyntaf i ennill un pan godwyd y gwaharddiad.[[lea]] Daeth yn rhy hwyr i Cuthbert Taylor o Ferthyr. Roedd ef yn ddigon da i focsio goreuon y byd, ac ni chafodd gyfle erioed am deitl ei wlad ei hun.[[ct]]",
    "Pedair ar ddeg oed oedd Joe Erskine yn 1948. Roedd y drws ar agor pan gyrhaeddodd ef.[[lea,hb]]",
    "Yn 1953, yn bedair ar bymtheg oed, enillodd bencampwriaeth yr ABA, a’i gwnâi’n bencampwr pwysau trwm amatur Prydain.[[bn,wb]] Enillodd un twrnamaint ar ôl y llall yn y lluoedd arfog hefyd.[[lum]]",
    "Cyfnod y Gwasanaeth Cenedlaethol oedd hi, ac roedd Llundeiniwr ifanc yn y Fyddin a oedd yntau’n bocsio. Byddent yn chwarae cardiau gyda’i gilydd. Yn rownd gynderfynol pencampwriaethau’r ABA yn 1952 y cyfarfu ag Erskine yn y cylch am y tro cyntaf. Deirgwaith y bu’r ddau’n bocsio fel amaturiaid, ac Erskine a enillodd ddwy. Henry Cooper oedd enw’r Llundeiniwr.[[bnc,cl]]",
    "## Deg Gornest ar Hugain",
    "Trodd Erskine yn broffesiynol ym mis Mawrth 1954. Benny Jacobs oedd ei reolwr a Freddie Elvin ei hyfforddwr.[[cl,wb]] Yn ei ddeg mis cyntaf cafodd bymtheg gornest. Enillodd bedair ar ddeg, a chyfartal oedd y llall.[[cl]]",
    "Un bach oedd ef i’r pwysau trwm. Nid un i sefyll o flaen dynion mawr a chyfnewid ergydion â hwy oedd ef. Roedd ganddo ddwylo cyflym a thraed cyflym, ac enillai drwy symud a meddwl, a thrwy beidio â bod yno pan ddôi’r ergyd.[[hb,cl]] Yn ôl Boxing Monthly roedd yn un o’r technegwyr gorau yn holl hanes pwysau trwm Prydain, mae’n debyg.[[lum]]",
    "Un o’r rhai a gurodd ar bwyntiau oedd Uber Bacilieri o’r Eidal, a oedd wedi atal Henry Cooper yn gynharach y flwyddyn honno. Ar 15 Tachwedd 1955 cyfarfu â Cooper ei hun eto, am arian y tro hwn, dros ddeg rownd. Yr enillydd fyddai’r nesaf yn y rhes am y bencampwriaeth. Enillodd Erskine ar bwyntiau.[[cl,bn]] Enwodd Clwb yr Ysgrifenwyr Bocsio ef yn focsiwr ifanc gorau’r flwyddyn.[[bn]]",
    "-> person-jim-driscoll.html | Jim Driscoll, y meistr o Gaerdydd a ddaeth o’i flaen",
    "Yna bu raid iddo fynd heibio i Gasnewydd. Roedd Dick Richardson yr un oed ag Erskine, ac yn dalach o bedair modfedd, ac yn taro’n galetach o lawer. Mab i ddyn llaeth o’r Maes-glas oedd ef. Bu’n blastrwr, ac yn gyrru beic modur o amgylch wal angau mewn syrcas.[[dr]]",
    "Cyfarfuant ym mis Mai 1956 yn Stadiwm Maendy, a daeth tua 35,000 o bobl i weld.[[bn,wb]] Yn y bumed rownd lloriodd Richardson ef. Nid oedd neb wedi gwneud hynny erioed. Cododd Erskine, ac aeth yn ôl at ei focsio, ac ar y diwedd roedd ymhell ar y blaen.[[wb]] Mae rhai’n dweud mai honno oedd yr ornest bwysau trwm orau a welwyd erioed yng Nghymru. Nid rhywun-rhywun oedd y dyn a gurodd y diwrnod hwnnw chwaith. Bedair blynedd wedyn roedd Dick Richardson yn bencampwr Ewrop.[[dr]]",
    "!! erskine-maindy",
    "## Dau Gymro am y Teitl",
    "Roedd Don Cockell wedi ildio pencampwriaeth Prydain, ac roedd y lle’n wag.[[bn]] Dri mis ar ôl gornest Richardson roedd Erskine yn ôl ym Maendy i focsio Johnny Williams amdani.[[wb]]",
    "Naw ar hugain oedd Williams. Yn y Bermo y’i ganed, ac yn Rugby y’i magwyd, ac yno y dysgodd ddefnyddio’i ddyrnau ar iard yr ysgol. Roedd yn y bythau bocsio yn ddeg oed. Bocsiwr clyfar oedd yntau, yn aml yn ysgafnach na’r dyn arall. Yn 1952 enillodd deitlau Prydain a’r Ymerodraeth, a saith mis wedyn collodd y ddau.[[jw]]",
    "Y gogledd yn erbyn y de oedd hi, a hon oedd yr ornest gyntaf erioed yng Nghymru am deitl pwysau trwm Prydain.[[jw,wb]] Daeth y bobl yn eu miloedd ac eistedd yn y glaw. Bu’r hynaf a’r ieuengaf yn bocsio am bymtheg rownd, ac Erskine a’i cafodd ar bwyntiau.[[jw,wb,jo]] Unwaith yn rhagor yr ymladdodd Williams wedi hynny, ac yna rhoes y gorau iddi a ffermio ger Rugby.[[jw]]",
    "Roedd Erskine yn bencampwr Prydain, ac yntau’n broffesiynol ers dwy flynedd a hanner. Nid oedd wedi colli unwaith.[[cl,wb]]",
    "Ni allai bara am byth. Ym mis Chwefror 1957 aeth i Earls Court i wynebu Nino Valdes o Giwba, un o’r goreuon yn y byd.[[bn,hb]] Lloriodd Valdes ef ar ôl hanner munud, ac roedd y cyfan drosodd yn y rownd gyntaf. Hon oedd ei unfed ornest ar ddeg ar hugain.[[hb]]",
    "## Dau Wregys",
    "Nid yw rhai bocswyr byth yn dod dros noson felly. Dri mis wedyn roedd Erskine yn y cylch eto, ac yn ennill.[[hb]] Ym mis Medi amddiffynnodd ei deitl yn erbyn Henry Cooper, a’i guro ar bwyntiau am yr ail dro.[[bn,cl]]",
    "Ym mis Tachwedd ymladdodd am bencampwriaeth yr Ymerodraeth Brydeinig. Joe Bygraves oedd yn ei dal. Yn Kingston, Jamaica, y ganed ef, gwlad tad Erskine, a daethai i Brydain yn bymtheg oed. Roedd wedi llorio Cooper yr un flwyddyn. Bocsiodd Erskine yn well nag ef, a bellach roedd y ddau deitl ganddo.[[bn,cl]]",
    "Ewrop oedd ar ôl, ac roedd mwy nag Ewrop ynddi. Ingemar Johansson o Sweden oedd y pencampwr, ac nid oedd neb wedi’i guro erioed. Addawyd i Erskine, pe bai’n ennill, y câi ymladd Floyd Patterson am bencampwriaeth y byd.[[bn,hb]]",
    "Yn Gothenburg, dinas Johansson ei hun, y cyfarfu’r ddau, ar 21 Chwefror 1958.[[joj,ed]] Roedd y Swediad yn fwy, ac yn drawwr aruthrol. Daliodd Erskine ati, rownd ar ôl rownd. Roedd yno o hyd yn y drydedd ar ddeg, ac yn cael y fath gurfa nes i’w gornel ei hun roi terfyn arni.[[bn,hb,lum]] Dair gornest wedi hynny, cipiodd Johansson deitl y byd oddi ar Patterson.[[bn]]",
    "Ym mis Mehefin 1958 collodd Erskine ei ddau wregys i Brian London, mewn wyth rownd. Croen a dorrai’n hawdd oedd ganddo, a siomodd hwnnw ef y noson honno, fel ar nosweithiau eraill.[[wb,lum]]",
    "## Y Dyn yn y Gornel Arall",
    "Roedd wedi colli deirgwaith mewn un mis ar bymtheg. Ond ym mis Chwefror 1959 daeth yr Americanwr Willie Pastrano i Wembley, un a gyfrifid ymhlith goreuon y byd.[[lum,wb]] Ar yr un rhaglen roedd bachgen o Ferthyr, yn ei ornest broffesiynol gyntaf. Howard Winstone oedd hwnnw.[[cite:v18c7-bvb-pro]]",
    "Roedd Erskine mewn dosbarth gwahanol i Pastrano dros ddeg rownd.[[wb,cl]] Hon oedd un o fuddugoliaethau gorau ei fywyd. Aeth Pastrano ymlaen i fod yn bencampwr pwysau godrwm y byd.[[bn,wb]] Yn ei gornel roedd Angelo Dundee, hyfforddwr Muhammad Ali yn ddiweddarach.[[wb,hb]] Nid anghofiodd Dundee. Ysgrifennodd yn ei lyfr y byddai Erskine wedi curo’r byd pe bai’n ddyn mwy ac yn taro’n galetach.[[bn]]",
    "Curodd Erskine Dick Richardson am yr ail dro yr haf hwnnw.[[cl,bn]] Ac yna dyna Cooper eto. Cooper a ddaliai’r teitlau erbyn hyn, wedi’u cipio oddi ar London, ac Erskine a’u ceisiai.[[cl]]",
    "Roedd 18,000 o seddau yn y neuadd yn Earls Court, a gwerthwyd pob un.[[cl]] 17 Tachwedd 1959 oedd hi. Yn y rownd gyntaf baglodd Erskine a chyffwrdd â’r llawr, ac wrth iddo godi trawodd Cooper ef â’r bachiad chwith. Gadawodd y dyfarnwr i hynny fynd. Ar ddiwedd y bumed trawodd Cooper ef eto, ar y gloch neu’n union wedyn, a daeth Benny Jacobs o’r gornel yn gynddeiriog i gwyno.[[cl,wb]]",
    "Ysgydwodd Erskine ei ben yn glir a mynd ymlaen. Cylchai a phwniai â’i law chwith, a briw uwchben ei lygad, a Cooper yn dod ar ei ôl.[[cl]] Yn y ddeuddegfed roedd ar lawr, ac ar ei draed, ac ar lawr, ac ar ei draed eto. Taflodd y bachiad chwith olaf ef ar draws y rhaff isaf, a gorweddai yno ar ei gefn, wedi’i blygu fel bwa.[[cl,wb]] Roedd pum eiliad ar ôl yn y rownd.[[cl]]",
    "Harry Carpenter oedd yn disgrifio’r ornest i’r BBC. Roedd yn gorwedd yno fel bwa dros y rhaffau isaf, meddai.[[wb]] Roedd gan Cooper ei ddarlun ei hun. Roedd wedi’i adael, meddai, yn plygu’n ôl dros y rhaff isaf fel bwa ffidil anferth.[[bnc]] Hon yw’r enwocaf o’u holl ornestau, ac mae ffilm ohoni o hyd.[[wb,cl]] Y mis Rhagfyr hwnnw rhoes The Ring, cylchgrawn bocsio mawr Efrog Newydd, Erskine yn nawfed ymhlith bocswyr pwysau trwm y byd.[[lum]]",
    "Ni adawodd Benny Jacobs i’r ergyd honno ar y gloch fynd yn angof, a chafodd Erskine ornest arall o’i herwydd. Ym mis Mawrth 1961 torrodd llaw chwith Cooper ei wyneb mor ddrwg fel na allai fynd ymlaen ar ôl y bumed rownd. Yn 1962 cyfarfuant am y tro olaf, a’r briwiau a’i hataliodd eto, yn y nawfed.[[bnc,wb,lum]] Dyna wyth gornest rhyngddynt, o gyfrif y rhai pan oeddent yn fechgyn mewn festiau, a phedair yr un.[[bnc,chu]] Daeth Cooper yn un o focswyr anwylaf Prydain.[[cl]] Dywedodd ef y byddai Erskine, pe bai ond yn taro yn ôl ei bwysau, wedi bod yn bencampwr pwysau trwm y byd.[[bnc]]",
    "## Toronto",
    "Bu un noson fawr arall, rhwng y ddwy ornest olaf â Cooper, ac yn bell o Gaerdydd. Pedair ar hugain oedd George Chuvalo o Toronto, ac yn galed fel haearn. Mewn mwy na naw deg gornest ni thrawodd neb ef oddi ar ei draed erioed. Pe bai’n ennill ei un nesaf, câi focsio Floyd Patterson am deitl y byd. Anfonwyd am Joe Erskine i fod y dyn y byddai’n ei guro.[[chu,wb]]",
    "2 Hydref 1961 oedd hi. Ni allai Chuvalo gael gafael arno. Nid oedd Erskine byth lle’r âi’r ergyd, a gyrrodd hynny Chuvalo yn wyllt. Dechreuodd ddefnyddio’i ben. Yn y bumed rownd roedd y dyfarnwr wedi gweld digon, a diarddelodd ef.[[wb,chu]]",
    "Rhywun arall a gafodd yr ornest gyda Patterson.[[chu]]",
    "## Y Gloch Olaf",
    "Yn 1963 aeth i’r Almaen a cholli i Karl Mildenberger, un o oreuon Ewrop. Roedd yn dal yn ddigon da i guro’r rhan fwyaf o’r dynion ifanc a oedd yn codi gartref. Curodd Jack Bodell ar bwyntiau, a Johnny Prescott ar ei ôl.[[bn,lum]] Ym mis Hydref 1964 wynebodd Billy Walker o Lundain, y ‘Blond Bomber’, un a addolid gan y tyrfaoedd.[[lum,dm,hb]] I Walker y rhoddwyd hi, ac roedd llawer yn anghytuno.[[lum]] Honno oedd gornest olaf Erskine. Deg ar hugain oed oedd ef.[[hb,lum]]",
    "Roedd wedi bocsio bedair gwaith a hanner cant mewn deng mlynedd, ac ennill pump a deugain.[[hb]] Am dair blynedd, o 1958 i 1960, roedd The Ring yn ei roi ymhlith y deg gorau yn y byd ar y pwysau trwm.[[lum]] Gwnaeth hynny ar bwysau a’i rhoddai mewn dosbarth gwahanol heddiw. Mae adran bellach i ddynion hyd at bedair stôn ar ddeg a phedwar pwys, rhwng y pwysau godrwm a’r dynion mawr, a buasai’n ffitio Joe Erskine fel maneg. Ddiwedd y 1970au y crëwyd hi, ymhell ar ôl iddo orffen.[[bn]]",
    "Aeth y Tiger Bay y daeth ohoni hefyd. O ddechrau’r 1960au tynnodd y cyngor hi i lawr. Collwyd pum stryd a deugain o hen dai, a chododd dau floc o fflatiau, un llawr ar bymtheg o uchder, yn Loudoun Square.[[byl]]",
    "Daeth trafferthion personol a thrafferthion arian i’w ran wedi’r bocsio, ond ni pheidiodd Caerdydd â’i garu.[[wb]] Bu farw Joe Erskine ym mis Chwefror 1990, yn hanner cant a chwech.[[hb,wb]] Roedd tyrfaoedd mawr yn ei angladd.[[wb]] Mae yn Oriel Anfarwolion Chwaraeon Cymru heddiw, rhif 202 ar y rhestr.[[hof]]",
    "Bachgen o lan y dociau oedd ef, a’i dad o Jamaica a’i fam o Gymru, ac roedd yn rhy fach i’r gwaith a ddewisodd. Curodd Henry Cooper ddwywaith, a Richardson ddwywaith, a Williams yn y glaw, a Willie Pastrano, a daeth â theitl pwysau trwm Prydain adref i Tiger Bay.[[bn,wb]] Dywedodd Angelo Dundee a Henry Cooper yr un peth amdano. Yr unig beth nad oedd gan Joe Erskine oedd ergyd drymach.[[bn,bnc]]",
])

STORY = dict(id="joe-erskine-boxer", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-john-graham-chambers.html", "John Graham Chambers, who wrote the Queensberry Rules", "John Graham Chambers, awdur Rheolau Queensberry"),
         ("person-billy-boston.html", "Billy Boston", "Billy Boston"), ("town-cardiff.html", "Cardiff", "Caerdydd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On a wet night in August 1956 two Welshmen boxed for the heavyweight title of Britain, and Joe Erskine of Tiger Bay won it. His father was from Jamaica and his mother was Welsh. The story of the clever boxer from Angelina Street who beat Henry Cooper twice.",
  sumCy="Ar noson wlyb ym mis Awst 1956 bu dau Gymro’n bocsio am deitl pwysau trwm Prydain, a Joe Erskine o Tiger Bay a enillodd. O Jamaica y dôi ei dad, a Chymraes oedd ei fam. Hanes y bocsiwr clyfar o Angelina Street a gurodd Henry Cooper ddwywaith.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"joe-erskine-boxer": dict(cy_slug="joe-erskine-bocsiwr", picture="c:Maindy Pool & Cycle Track.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Alex Daley", "Joe Erskine: too small to be great", "Boxing News, 23 December 2020",
       "His life in the ring.", "Ei fywyd yn y cylch.", _BN),
      (_O, "Welsh boxers", "Joe Erskine", "welshboxers.com",
       "The career, with a list of books.", "Yr yrfa, gyda rhestr o lyfrau.", _WB),
      (_O, "Jamie Clubb", "Our ’Enry Done Good and Was Robinson Robbed?", "clubbchimera.com, 1 November 2023",
       "The 1959 fight, round by round.", "Gornest 1959, fesul rownd.", _CL),
      (_O, "Boxing News", "Clash of the giants: 11 key British heavyweight fights", "boxingnewsonline.net",
       "Cooper and Erskine.", "Cooper ac Erskine.", _BNC),
      (_O, "James Slater", "George Chuvalo v Joe Erskine", "Boxing247, 4 October 2006",
       "The night in Toronto.", "Y noson yn Toronto.", _CHU),
      (_O, "Byline Times", "Lost Cities: How Cardiff’s Thriving Multicultural Hub Was Crushed", "5 August 2020",
       "Tiger Bay and its people.", "Tiger Bay a’i phobl.", _BYL),
    ])}
