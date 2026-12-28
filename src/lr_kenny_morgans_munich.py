"""Kenny Morgans of Swansea, the last man found at Munich: a long read (story-kenny-morgans-munich.html, /en/long-reads/kenny-morgans-munich,
/cy/erthyglau/kenny-morgans-munich). For 6 February.

Read for this page (no Wikipedia): Sky Sports, 4 February 2008 (his own words); Swansea Museum, 2022, quoting Mario Risoli's When Pelé Broke Our Hearts;
Malcolm Wyatt, 20 November 2012; Daily Post, two pieces; mufcinfo.com's list of all 23 games; the Board of Trade report on the crash (CAP 318, 1969),
paragraphs 13-19 and 186-190; Irish Times; Huffington Post; AP in the Observer-Reporter; the FA's list of Youth Cup finals; Swansea City; LFChistory;
Yahoo News, 6 February 2025. Refused, so not used and not listed: manutd.com, 11v11, swans100, BBC On This Day.
Sources differ: he was found five hours after the crash (Sky, and his own 'at 8 or 9') or six (Wyatt, Daily Post): 'about five hours' here. Huffington Post
says he played four more times for United and later for Notts County: the match list shows thirteen, and it was Newport County. Wyatt says that he played
in the 1964 semi-final; he is not in the eleven that beat Liverpool, and no line-up of the semi-final was found, so the page does not say either way.
His wife and sons are named only in Wikipedia: left out.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-km-")
_SKY = "https://www.skysports.com/football/news/3107840/survivors-bear-the-scars"
_MUS = "http://www.swanseamuseum.co.uk/1958-world-cup/"
_WYA = "https://writewyattuk.com/2012/11/20/kennys-death-put-bitter-rivalries-into-context/"
_DP = "https://www.dailypost.co.uk/sport/football/football-news/farewell-kenny-morgans-welsh-busby-2646862"
_JM = "https://www.dailypost.co.uk/news/local-news/rhondda-born-football-coach-jimmy-murphys-2705137"
_MUF = "https://www.mufcinfo.com/manupag/a-z_player_archive/a-z_player_archive_pages/player_profile_sql.php?sel_surname=morgans_kenneth"
_CAP = "https://www.gov.uk/aaib-reports/g-alzu-c-a-p-318-6-february-1958"
_YAH = "https://sg.news.yahoo.com/munich-air-disaster-plane-crash-145314429.html"
_IRT = "https://www.irishtimes.com/sport/munich-air-crash-survivor-morgans-dies-1.553951"
_HUF = "https://www.huffingtonpost.co.uk/2012/11/19/kenny-morgans-dies_n_2157141.html"
_OBS = "https://www.observer-reporter.com/news/2012/nov/19/former-united-player-dies-at/"
_FA = "https://www.thefa.com/competitions/fa-youth-cup/winners-finals-list"
_SWA = "https://www.swanseacity.com/news/classic-seasons-1963-64"
_LFC = "https://www.lfchistory.net/games/220"

FIGS = {
    "morgans-swansea": fig("P.3. Swansea City Centre 2012.jpg", "Numero007", SA4,
        "Swansea and its bay in 2012: Kenny Morgans was born here and came home here", "Abertawe a’i bae yn 2012: yma y ganed Kenny Morgans ac yma y daeth adref", 1063, 708),
    "morgans-ninian": fig("Ninian Park Cardiff.jpg", "Steve Chapple", SA2,
        "Ninian Park, Cardiff, where Jimmy Murphy’s Wales beat Israel on 5 February 1958, the day that Morgans played in Belgrade",
        "Parc Ninian, Caerdydd, lle curodd Cymru Jimmy Murphy Israel ar 5 Chwefror 1958, y diwrnod y chwaraeodd Morgans yn Belgrade", 640, 479),
    "morgans-trafford": fig("Old Trafford - geograph.org.uk - 3893530.jpg", "Andy Stephenson", SA2,
        "Old Trafford from the air in 2014", "Old Trafford o’r awyr yn 2014", 720, 540),
}

CITES = dict([
    _src("sky", "Sky Sports, 4 February 2008", "Sky Sports, 4 Chwefror 2008", "Survivors bear the scars", "Sky Sports", "Sky Sports",
         "Kenny Morgans on the crash, the hospital, Wembley and the match with Milan, in his own words.", "Kenny Morgans ar y ddamwain, yr ysbyty, Wembley a’r gêm yn erbyn Milan, yn ei eiriau ei hun.", _SKY),
    _src("mus", "Swansea Museum, 2022", "Amgueddfa Abertawe, 2022", "1958 World Cup", "Swansea Museum, quoting Mario Risoli, When Pelé Broke Our Hearts (1998)", "Amgueddfa Abertawe, yn dyfynnu Mario Risoli, When Pelé Broke Our Hearts (1998)",
         "The Swansea players of 1958, and how Morgans missed the World Cup.", "Chwaraewyr Abertawe yn 1958, a sut y collodd Morgans Gwpan y Byd.", _MUS),
    _src("wya", "Malcolm Wyatt, 20 November 2012", "Malcolm Wyatt, 20 Tachwedd 2012", "Kenny’s death put bitter rivalries into context", "Malcolm Wyatt, writewyattuk.com, with Andrew Taylor, historian of Newport County", "Malcolm Wyatt, writewyattuk.com, gydag Andrew Taylor, hanesydd Newport County",
         "The whole career, with the voices of people who saw him play.", "Yr yrfa gyfan, gyda lleisiau pobl a’i gwelodd yn chwarae.", _WYA),
    _src("dp", "Daily Post, Farewell to Kenny Morgans", "Daily Post, ffarwél i Kenny Morgans", "Farewell to Kenny Morgans, the Welsh Busby Babe", "Daily Post, North Wales Live", "Daily Post, North Wales Live",
         "The youngest player on the plane, and his life afterwards.", "Y chwaraewr ieuengaf ar yr awyren, a’i fywyd wedyn.", _DP),
    _src("jm", "Daily Post, Jimmy Murphy", "Daily Post, Jimmy Murphy", "Rhondda-born football coach Jimmy Murphy’s time with Manchester United", "Dave Edwards, Daily Post, North Wales Live", "Dave Edwards, Daily Post, North Wales Live",
         "Murphy at Bari, at Old Trafford, and in charge after the crash.", "Murphy yn Bari, yn Old Trafford, ac wrth y llyw wedi’r ddamwain.", _JM),
    _src("muf", "mufcinfo.com, all matches played", "mufcinfo.com, pob gêm a chwaraeodd", "Kenny Morgans, Manchester United career record", "Mark Graham, mufcinfo.com", "Mark Graham, mufcinfo.com",
         "His birthday, his signing and transfer, and each of his 23 games with scores and scorers.", "Ei ben-blwydd, ei arwyddo a’i drosglwyddo, a phob un o’i 23 gêm gyda’r sgoriau.", _MUF),
    _src("cap", "Board of Trade, 1969", "Y Bwrdd Masnach, 1969", "Report of the Second Independent Review of the accident to Elizabethan aircraft G-ALZU at Munich (C.A.P. 318)", "E. S. Fay, A. R. Collar and J. R. Jeffrey, HMSO, 1969", "E. S. Fay, A. R. Collar a J. R. Jeffrey, HMSO, 1969",
         "The official times of the three attempts, the last run, and the cause: slush on the runway.", "Amseroedd swyddogol y tri chynnig, y rhediad olaf, a’r achos: slwtsh ar y rhedfa.", _CAP),
    _src("yah", "Yahoo News, 6 February 2025", "Yahoo News, 6 Chwefror 2025", "Munich Air Disaster: The plane crash that killed Manchester United players and staff in 1958", "Yahoo News", "Yahoo News",
         "The dead, Harry Gregg’s rescues, and the remembrance each February.", "Y meirw, y rhai a achubodd Harry Gregg, a’r cofio bob mis Chwefror.", _YAH),
    _src("irt", "The Irish Times, November 2012", "The Irish Times, Tachwedd 2012", "Munich air crash survivor Morgans dies", "The Irish Times", "The Irish Times",
         "Born in Swansea, joined United in 1955.", "Ganed yn Abertawe, ymunodd ag United yn 1955.", _IRT),
    _src("huf", "HuffPost UK, 19 November 2012", "HuffPost UK, 19 Tachwedd 2012", "Kenny Morgans, Manchester United Munich Air Disaster Survivor, Dies", "HuffPost UK", "HuffPost UK",
         "The anniversary of 2008, and the welcome at Swansea with Bobby Charlton.", "Pen blwydd 2008, a’r croeso yn Abertawe gyda Bobby Charlton.", _HUF),
    _src("obs", "Associated Press, 19 November 2012", "Associated Press, 19 Tachwedd 2012", "Former United player dies at 73", "Associated Press, in the Observer-Reporter", "Associated Press, yn yr Observer-Reporter",
         "Swansea in 1961, Newport County in 1964, retired three years later.", "Abertawe yn 1961, Newport County yn 1964, ymddeol dair blynedd wedyn.", _OBS),
    _src("fa", "The FA, Youth Cup finals", "Yr FA, rowndiau terfynol y Cwpan Ieuenctid", "FA Youth Cup winners and finals list", "The Football Association", "The Football Association",
         "United 8–2 West Ham in 1957, the fifth win in a row.", "United 8–2 West Ham yn 1957, y pumed tro o’r bron.", _FA),
    _src("swa", "Swansea City, 2017", "Clwb Dinas Abertawe, 2017", "Classic Seasons: 1963–64", "Swansea City AFC", "Clwb Pêl-droed Dinas Abertawe",
         "The great cup run of 1964.", "Rhediad mawr y cwpan yn 1964.", _SWA),
    _src("lfc", "LFChistory, 29 February 1964", "LFChistory, 29 Chwefror 1964", "Liverpool 1–2 Swansea Town, FA Cup sixth round", "LFChistory.net", "LFChistory.net",
         "The two teams at Anfield.", "Y ddau dîm yn Anfield.", _LFC),
])

TITLE = "Kenny Morgans: The Swansea Winger Found Last at Munich"
TITLE_CY = "Kenny Morgans o Abertawe: yr Olaf i’w Ganfod ym Munich"

P_EN = _own([
    "They had stopped looking. It was eight or nine o’clock at night, and there was snow on the ground at Munich airport. The aeroplane had crashed soon after four. The search had been called off.[[sky,cap,irt]]",
    "Two German newspapermen went back to the wreck to look for something. In the tail, in among the luggage, they found a boy.[[sky]] He was unconscious and very cold. He had on a new Italian suit.[[dp,wya]]",
    "It was Kenny Morgans of Swansea, who played on the right wing for Manchester United. He was eighteen, the youngest player on the plane, and he was the last to be brought out of it alive.[[sky,dp]]",
    "|| Born | Swansea, 16 March 1939",
    "|| Position | Outside right",
    "|| Manchester United | 23 games, 1957 to 1961",
    "|| Munich | 6 February 1958: the last survivor found",
    "|| Then | Swansea Town, 1961 to 1964, and Newport County, 1964 to 1967",
    "|| Died | 18 November 2012, aged 73",
    "## The Football Town",
    "There was something about Swansea in those years. John Charles, Ivor Allchurch, Cliff Jones, Terry Medwin and Jack Kelsey all came from there, and when Wales went to the World Cup in 1958 all five of them were in the party. Medwin put it down to the beach. After the war there was not much for boys to do, he said, so they played football on the sand all day long. ‘In a way, we had our own Copacabana.’[[mus]]",
    "!! morgans-swansea",
    "Kenneth Godfrey Morgans was a few years younger than they were.[[muf]] He was small and very fast. ‘A full-back could have five yards on me and I’d still beat him,’ he said.[[mus]] He played for the Welsh schoolboys, and in January 1955, when he was fifteen and just out of school, Manchester United took him on.[[wya,muf]]",
    "-> town-swansea.html | Swansea, the city by the bay",
    "There was another Welshman at Old Trafford. Jimmy Murphy was soon to be the assistant manager, and he was from the Rhondda. He had played the organ in church at Treorchy when he was a boy. Matt Busby had heard him give a team talk to some soldiers at Bari in Italy in 1945, with his arms going like a Baptist preacher’s, and had offered him a job.[[jm]]",
    "Between them they were bringing up a team out of boys. They came to be called the Busby Babes.[[jm]] The Football Association had started a cup for youth teams in 1953, and United won it every year for the first five. In 1957 they beat West Ham in the final by eight goals to two over two legs.[[fa]] The captain was Kenny Morgans.[[dp]]",
    "## Seven Weeks",
    "On 21 December 1957 Busby put him in the first team, at home to Leicester City. United won 4–0. On Christmas Day they beat Luton 3–0.[[muf]] Busby was freshening up his side, and the boy stayed in it.[[wya]]",
    "He played ten games in under seven weeks, and in those ten games Manchester United were not beaten once. They knocked Workington and Ipswich out of the FA Cup. They put seven past Bolton, and Bobby Charlton had three of them. They beat Red Star of Belgrade at Old Trafford in the European Cup.[[muf]]",
    "He was in digs, with Duncan Edwards and Tommy Taylor only a few doors away. Every morning the boy from Swansea called for them on the way to training. ‘I got to know them like brothers,’ he said.[[sky]]",
    "On the first day of February they went to Arsenal. United were three up by half-time. Arsenal pulled all three back in about three minutes, and United went and scored two more. It ended 5–4.[[muf]] It was the last time that team played in England.[[dp]]",
    "Four days after that they were in Belgrade, for the second match with Red Star. United had three goals inside thirty-one minutes. Red Star scored three in the second half.[[muf]] A draw was enough. They were through to the semi-final of the European Cup.[[dp]]",
    "On the same day, 5 February 1958, Wales were playing Israel at Ninian Park in Cardiff for a place in the World Cup. Ivor Allchurch and Cliff Jones of Swansea scored, and Wales were through too.[[cite:g15-bbc-wc-israel,g15-bbc-cliffjones]] Jimmy Murphy was the manager of Wales as well as Busby’s right hand.[[jm]] That was why he was in Cardiff. It was why he was not on the plane.[[cite:g1c-wshof-murphy]]",
    "!! morgans-ninian",
    "-> event-wales-at-the-world-cup.html | Wales at the World Cup, 1958",
    "## The Afternoon at Munich",
    "There were forty-four people on board when they left Belgrade the next day: the team, the staff, the newspapermen, and some others. They came down at Munich for petrol at seventeen minutes past two. It was snowing. There was slush on the runway.[[cap]]",
    "Morgans had been playing cards on the way, with Bill Foulkes, David Pegg and Albert Scanlon.[[sky]]",
    "At half past three they tried to take off, but the power of the engines was rising and falling, and the pilots put on the brakes. Four minutes later they tried again and stopped again. The passengers were sent back into the building, and after a short time they were called out once more.[[cap]]",
    "The cards had been put away. ‘On the third time it was quiet,’ said Morgans. Some of the players had changed seats, and gone to sit at the back. ‘So it seemed as if something was going to happen.’ He sat by a window.[[sky]]",
    "At three minutes past four the aeroplane started down the runway for the third time. It never left the ground. Fifty-four seconds later the radio went dead. It had run off the end of the runway, broken through the fence and hit a house and some trees. One wing was torn away. The body of the plane broke in two behind the wings, and the front part slid on for another two hundred yards.[[cap]]",
    "Morgans remembered going very fast, and hitting the fence.[[sky]]",
    "Harry Gregg, the goalkeeper, went back into the burning plane twice. He brought out a baby and her mother, and he dragged Bobby Charlton and Dennis Viollet clear.[[yah]] Twenty-three people died, and eight of them were Manchester United players. Tommy Taylor was one. So was the captain, Roger Byrne.[[jm,yah]]",
    "The boy from Swansea had been thrown into the luggage hold. He lay there for about five hours in the cold.[[wya,sky]]",
    "It took eleven years to settle whose fault it was. The first German inquiry put it down to ice on the wings, and Captain James Thain was blamed. In March 1969 a British inquiry, the fourth, found that the slush on the runway had done it, by slowing the plane down, and that he was not to blame.[[cap,yah]]",
    "## Sunday Morning",
    "The crash was on a Thursday. Morgans woke up on the Sunday. Scanlon was there, and Charlton, and Ray Wood, and he supposed that all the others were in the next room.[[sky]]",
    "It was the Rechts der Isar hospital, and Professor Georg Maurer was in charge of it. ‘Then the professor of the hospital came and sat by me,’ said Morgans, ‘and told me the players that had died.’[[sky]]",
    "Duncan Edwards was still alive. He died fifteen days after the crash.[[yah]]",
    "Morgans came home by train, with Dennis Viollet. They had been told that they would not play again until the next season.[[sky]] He went to Swansea and had a week with his family.[[wya]]",
    "Jimmy Murphy had flown out to Munich the moment he heard. Busby lay there so ill that he had been given the last rites, and he whispered to Murphy to keep the flag flying. Murphy did.[[jm]] Two weeks after the crash he put out a side with seven reserves in it, and Gregg and Foulkes, who had been on the plane, and two men he had signed in a hurry, and they beat Sheffield Wednesday in the Cup.[[jm]] But he was short of players, and of wingers most of all. He called at the family’s house in Swansea.[[sky]]",
    "## Wembley and Milan",
    "On 5 April, a little over eight weeks after the crash, Kenny Morgans ran out at Old Trafford again, against Preston.[[muf]] He had had his nineteenth birthday three weeks before. The doctors had wanted him to rest for a year.[[mus]] He played seven league games in nineteen days, and United won one of them.[[muf]]",
    "!! morgans-trafford",
    "‘I felt dreadful,’ he said. ‘I wasn’t fit, but because there weren’t enough players I had to play.’ He had gone from eleven stone to nine. He had headaches, and they lasted for two years, and he had bad dreams about the crash. ‘I lost that couple of yards pace. I just lost it.’[[mus]]",
    "United got to the Cup Final. On the Friday night he was told that he was in the team, and he was over the moon. ‘I thought that I could play my heart out for the players that had died,’ he said. Then, as they were walking round the pitch at Wembley, Murphy came up and told him that he was not going to play him after all. He thought that the ground, and the great day itself, would be too heavy for him.[[sky]]",
    "Bolton won it.[[sky]] Five days later United met Milan at Old Trafford in the semi-final of the European Cup, and Murphy put Morgans in. Dennis Viollet, who had come home on the train with him, scored one goal, and Ernie Taylor scored another from the penalty spot ten minutes from the end. United won 2–1, though Milan won the second match in Italy.[[sky,muf]] Morgans was the best man on the field that night.[[sky,wya]]",
    "Murphy sent for him afterwards. He said that he was sorry about Wembley, and that Morgans would have won the game for him.[[sky]]",
    "There was one more thing to lose. The men who picked the Welsh team had come down to two names for the last place in the party for Sweden, and Morgans was one of them. They had meant to have a look at him in the Cup Final. When he did not play, they took Ron Hewitt of Cardiff.[[mus]] Jimmy Murphy took Wales as far as the last eight, and it needed a goal from Pelé to beat them.[[cite:g15-bbc-cliffjones]] ‘In a way, I wasn’t surprised to be left out,’ said Morgans. ‘I’m sure the crash took it out of me.’[[mus]]",
    "## The Boys",
    "He played twice in the league that autumn, and then not again for more than two years.[[muf]]",
    "His body had mended almost at once. David Meek, who wrote about United for the Manchester Evening News, thought that he had come back too soon. ‘Back then terms such as post-traumatic stress hadn’t been invented,’ he said, ‘though that’s clearly what he’d been suffering from.’[[wya]]",
    "Morgans put it more simply. ‘I missed the boys so much,’ he said. ‘I tried, but the players were not the same and that upset me.’ John Docherty, who had been at Old Trafford in the middle of the fifties, said that he was only a kid, and that ‘the impetus of his career had been halted brutally’.[[dp]]",
    "## Home to the Vetch",
    "United picked him twice more, in February 1961. The next month Swansea Town paid £3,000 for him, and he came home.[[muf]] He played fifty-four times in three seasons and scored eight goals.[[wya]]",
    "Swansea had some famous days while he was there. In February 1964 they went to Liverpool in the sixth round of the FA Cup, when Liverpool were on their way to being champions, and beat them 2–1 on their own ground.[[swa]] Morgans was not in the eleven that day.[[lfc]] Preston put them out in the semi-final, in the mud at Villa Park.[[swa]]",
    "That year he went along the coast to Newport County.[[obs]] At Somerton Park, under Billy Lucas, he began to enjoy his football again. They called him Ken Morgan there. He played 141 games and scored 46 goals, which is a great many for a winger.[[wya]]",
    "‘He was too good for Newport,’ said Ron Jones, who used to go and watch. ‘Someone would pass him the ball and you couldn’t see him any more – he was that fast!’[[wya]]",
    "-> town-newport.html | Newport, the city on the Usk",
    "He gave up in 1967, and he was only twenty-eight.[[wya]] He managed Cwmbran Town and played for them, and kept a public house in Pontypool. After that he was a ship’s chandler, selling stores to the merchant ships.[[wya,dp]] Newport County have him in their Hall of Fame.[[wya]]",
    "## Fifty Years On",
    "In 1968, ten years after Munich, Manchester United won the European Cup. Bobby Charlton was in the team, and Bill Foulkes, who had played cards with Kenny on the way home from Belgrade. They were the only two who had been on the plane. Foulkes said that it was in his mind that day that they had lived. ‘Now we’ve got to do it,’ he thought.[[sky]] Morgans was asked to the party at the team’s hotel.[[dp]]",
    "He was asked to tell the story many times over the years, and he told it.[[wya]] He told it to Sky Sports in 2008, when fifty years had gone by. He had the last line-up of the team in his lounge at home. ‘That must have been the best side in the world,’ he said.[[sky]] He was at Old Trafford when the club marked the anniversary that year.[[huf]]",
    "Swansea was proud of him too. In his last years he was a guest at the club’s centenary dinner, where the historian Peter Stead found him ‘charming and eloquent as ever’.[[wya]] In the season before he died Swansea City paraded two old Busby Babes together. One was Sir Bobby Charlton. The other was their own.[[huf]]",
    "He was taken ill on a Saturday evening in November 2012 and died in hospital, in the city where he was born. He was seventy-three.[[dp,obs,muf]]",
    "On the sixth of February people stand under the clock at Old Trafford, which has the date on it, and others gather in Munich.[[yah]] They remember eight players who never came home. Kenny Morgans did come home, by train, and played again before he was fit to because he was asked to, and was the best man on the field against Milan.[[sky,mus]] For three months he had called every morning for Duncan Edwards and Tommy Taylor, and fifty years afterwards he still had the team in his lounge.[[sky]]",
])

P_CY = _own([
    "Roeddent wedi rhoi’r gorau i chwilio. Wyth neu naw o’r gloch y nos oedd hi, ac roedd eira ar lawr ym maes awyr Munich. Yn fuan wedi pedwar y bu’r ddamwain. Roedd y chwilio wedi’i alw i ben.[[sky,cap,irt]]",
    "Aeth dau ŵr papur newydd o’r Almaen yn ôl at yr awyren i chwilio am rywbeth. Yn y gynffon, ynghanol y bagiau, cawsant hyd i fachgen.[[sky]] Roedd yn anymwybodol ac yn oer iawn. Siwt newydd o’r Eidal oedd amdano.[[dp,wya]]",
    "Kenny Morgans o Abertawe ydoedd, a chwaraeai ar yr asgell dde i Manchester United. Roedd yn ddeunaw oed, y chwaraewr ieuengaf ar yr awyren, ac ef oedd yr olaf i’w dynnu ohoni’n fyw.[[sky,dp]]",
    "|| Ganed | Abertawe, 16 Mawrth 1939",
    "|| Safle | Asgellwr de",
    "|| Manchester United | 23 gêm, 1957 i 1961",
    "|| Munich | 6 Chwefror 1958: yr olaf i’w ganfod yn fyw",
    "|| Wedyn | Tref Abertawe, 1961 i 1964, a Newport County, 1964 i 1967",
    "|| Bu farw | 18 Tachwedd 2012, yn 73 oed",
    "## Tref y Bêl-droed",
    "Roedd rhywbeth ynghylch Abertawe yn y blynyddoedd hynny. Oddi yno y daeth John Charles, Ivor Allchurch, Cliff Jones, Terry Medwin a Jack Kelsey, a phan aeth Cymru i Gwpan y Byd yn 1958 roedd y pump yn y garfan. Y traeth oedd yn gyfrifol, ym marn Medwin. Nid oedd llawer i fechgyn ei wneud ar ôl y rhyfel, meddai, felly chwaraeent bêl-droed ar y tywod drwy’r dydd. Roedd ganddynt eu Copacabana eu hunain, mewn ffordd.[[mus]]",
    "!! morgans-swansea",
    "Ychydig flynyddoedd yn iau na hwy oedd Kenneth Godfrey Morgans.[[muf]] Un bach oedd ef, a chyflym iawn. Gallai cefnwr gael pum llath o fantais arno, meddai, a byddai’n dal i’w guro.[[mus]] Chwaraeodd dros fechgyn ysgol Cymru, ac ym mis Ionawr 1955, yn bymtheg oed a newydd adael yr ysgol, cymerodd Manchester United ef.[[wya,muf]]",
    "-> town-swansea.html | Abertawe, y ddinas ger y bae",
    "Roedd Cymro arall yn Old Trafford. Jimmy Murphy oedd hwnnw, a oedd ar fin dod yn is-reolwr, ac o’r Rhondda y dôi. Bu’n canu’r organ mewn eglwys yn Nhreorci pan oedd yn fachgen. Clywsai Matt Busby ef yn annerch tîm o filwyr yn Bari yn yr Eidal yn 1945, a’i freichiau’n chwifio fel rhai pregethwr gyda’r Bedyddwyr, a chynigiodd swydd iddo.[[jm]]",
    "Rhyngddynt roeddent yn magu tîm o fechgyn. Daethpwyd i’w galw’n Busby Babes.[[jm]] Cychwynnodd y Gymdeithas Bêl-droed gwpan i dimau ieuenctid yn 1953, ac United a’i henillodd bob un o’r pum mlynedd cyntaf. Yn 1957 curasant West Ham yn y rownd derfynol o wyth gôl i ddwy dros ddau gymal.[[fa]] Y capten oedd Kenny Morgans.[[dp]]",
    "## Saith Wythnos",
    "Ar 21 Rhagfyr 1957 rhoes Busby ef yn y tîm cyntaf, gartref yn erbyn Leicester City. Enillodd United 4–0. Ddydd Nadolig curasant Luton 3–0.[[muf]] Adnewyddu ei dîm yr oedd Busby, ac arhosodd y bachgen ynddo.[[wya]]",
    "Chwaraeodd ddeg gêm mewn llai na saith wythnos, ac yn y deg gêm hynny ni churwyd Manchester United unwaith. Bwriasant Workington ac Ipswich allan o Gwpan FA Lloegr. Rhoesant saith heibio i Bolton, a Bobby Charlton a gafodd dair ohonynt. Curasant Red Star Belgrade yn Old Trafford yng Nghwpan Ewrop.[[muf]]",
    "Mewn llety yr oedd, a Duncan Edwards a Tommy Taylor ychydig ddrysau i ffwrdd. Bob bore galwai’r bachgen o Abertawe amdanynt ar y ffordd i ymarfer. Daeth i’w hadnabod fel brodyr, meddai.[[sky]]",
    "Ar y dydd cyntaf o Chwefror aethant i Arsenal. Roedd United dair ar y blaen erbyn yr egwyl. Tynnodd Arsenal y tair yn ôl mewn rhyw dri munud, ac aeth United a sgorio dwy arall. 5–4 oedd hi ar y diwedd.[[muf]] Dyna’r tro olaf i’r tîm hwnnw chwarae yn Lloegr.[[dp]]",
    "Bedwar diwrnod wedyn roeddent yn Belgrade, ar gyfer yr ail gêm yn erbyn Red Star. Cafodd United dair gôl mewn un munud ar ddeg ar hugain. Sgoriodd Red Star dair yn yr ail hanner.[[muf]] Roedd gêm gyfartal yn ddigon. Roeddent drwodd i rownd gynderfynol Cwpan Ewrop.[[dp]]",
    "Ar yr un diwrnod, 5 Chwefror 1958, roedd Cymru’n chwarae Israel ym Mharc Ninian, Caerdydd, am le yng Nghwpan y Byd. Ivor Allchurch a Cliff Jones o Abertawe a sgoriodd, ac roedd Cymru drwodd hefyd.[[cite:g15-bbc-wc-israel,g15-bbc-cliffjones]] Rheolwr Cymru oedd Jimmy Murphy yn ogystal â bod yn llaw dde i Busby.[[jm]] Dyna pam yr oedd yng Nghaerdydd. Dyna pam nad oedd ar yr awyren.[[cite:g1c-wshof-murphy]]",
    "!! morgans-ninian",
    "-> event-wales-at-the-world-cup.html | Cymru yng Nghwpan y Byd, 1958",
    "## Y Prynhawn ym Munich",
    "Roedd pedwar a deugain o bobl ar yr awyren pan adawsant Belgrade drannoeth: y tîm, y staff, gwŷr y papurau, a rhai eraill. Daethant i lawr ym Munich i gael petrol am ddau funud ar bymtheg wedi dau. Roedd hi’n bwrw eira. Roedd slwtsh ar y rhedfa.[[cap]]",
    "Bu Morgans yn chwarae cardiau ar y ffordd, gyda Bill Foulkes, David Pegg ac Albert Scanlon.[[sky]]",
    "Am hanner awr wedi tri ceisiasant godi, ond codi a gostwng yr oedd pŵer y peiriannau, a rhoes y peilotiaid y brêc ymlaen. Bedwar munud wedyn ceisiasant eto a stopio eto. Anfonwyd y teithwyr yn ôl i’r adeilad, ac ar ôl ychydig amser galwyd hwy allan unwaith yn rhagor.[[cap]]",
    "Roedd y cardiau wedi’u cadw. Tawel oedd hi’r trydydd tro, meddai Morgans. Roedd rhai o’r chwaraewyr wedi newid seddau, ac wedi mynd i eistedd yn y cefn. Roedd fel petai rhywbeth ar fin digwydd. Eisteddodd ef wrth ffenestr.[[sky]]",
    "Am dri munud wedi pedwar cychwynnodd yr awyren i lawr y rhedfa am y trydydd tro. Ni adawodd y ddaear. Bedair eiliad ar ddeg a deugain wedyn tawodd y radio. Roedd wedi rhedeg i’r pen a thros yr ymyl, wedi torri drwy’r ffens a tharo tŷ a choed. Rhwygwyd un adain ymaith. Torrodd corff yr awyren yn ddau y tu ôl i’r adenydd, a llithrodd y rhan flaen ymlaen am ddau canllath arall.[[cap]]",
    "Cofiai Morgans fynd yn gyflym iawn, a tharo’r ffens.[[sky]]",
    "Aeth Harry Gregg, y golwr, yn ôl ddwywaith i’r awyren ar dân. Daeth â baban a’i mam allan, a llusgodd Bobby Charlton a Dennis Viollet yn rhydd.[[yah]] Bu farw tri ar hugain o bobl, ac roedd wyth ohonynt yn chwaraewyr Manchester United. Tommy Taylor oedd un. Un arall oedd y capten, Roger Byrne.[[jm,yah]]",
    "Taflwyd y bachgen o Abertawe i’r howld bagiau. Gorweddodd yno am ryw bum awr yn yr oerfel.[[wya,sky]]",
    "Cymerodd un mlynedd ar ddeg i benderfynu ar bwy yr oedd y bai. Rhew ar yr adenydd oedd yr achos yn ôl yr ymchwiliad cyntaf yn yr Almaen, a chafodd y Capten James Thain ei feio. Ym mis Mawrth 1969 barnodd ymchwiliad ym Mhrydain, y pedwerydd, mai’r slwtsh ar y rhedfa a’i gwnaeth, drwy arafu’r awyren, ac nad ar y capten yr oedd y bai.[[cap,yah]]",
    "## Bore Sul",
    "Ar ddydd Iau y bu’r ddamwain. Ar y Sul y deffrodd Morgans. Roedd Scanlon yno, a Charlton, a Ray Wood, a thybiai fod y lleill i gyd yn yr ystafell nesaf.[[sky]]",
    "Ysbyty Rechts der Isar oedd hwnnw, a’r Athro Georg Maurer oedd yn ei ofal. Yna daeth yr athro ac eistedd wrth ei ymyl, meddai Morgans, a dweud wrtho pa chwaraewyr a fu farw.[[sky]]",
    "Roedd Duncan Edwards yn fyw o hyd. Bu farw bymtheng niwrnod wedi’r ddamwain.[[yah]]",
    "Ar y trên y daeth Morgans adref, gyda Dennis Viollet. Dywedwyd wrthynt na fyddent yn chwarae eto tan y tymor nesaf.[[sky]] Aeth i Abertawe a chael wythnos gyda’i deulu.[[wya]]",
    "Hedfanasai Jimmy Murphy i Munich y foment y clywodd. Gorweddai Busby yno mor wael nes ei fod wedi cael y sacrament olaf, a sibrydodd wrth Murphy am gadw’r faner i chwifio. Gwnaeth Murphy hynny.[[jm]] Bythefnos wedi’r ddamwain rhoes dîm ar y cae ac ynddo saith o’r ail dîm, a Gregg a Foulkes, a fu ar yr awyren, a dau ddyn a arwyddwyd ar frys, a churo Sheffield Wednesday yn y cwpan a wnaethant.[[jm]] Ond roedd yn brin o chwaraewyr, ac o asgellwyr yn anad neb. Galwodd yn nhŷ’r teulu yn Abertawe.[[sky]]",
    "## Wembley a Milan",
    "Ar 5 Ebrill, ychydig dros wyth wythnos wedi’r ddamwain, rhedodd Kenny Morgans allan yn Old Trafford eto, yn erbyn Preston.[[muf]] Dair wythnos ynghynt y cafodd ei ben-blwydd yn bedair ar bymtheg. Blwyddyn o orffwys a gynghorai’r meddygon.[[mus]] Chwaraeodd saith gêm gynghrair mewn pedwar diwrnod ar bymtheg, ac un o’r rheini a enillodd United.[[muf]]",
    "!! morgans-trafford",
    "Teimlai’n ofnadwy, meddai. Nid oedd yn ffit, ond nid oedd digon o chwaraewyr, felly bu’n rhaid iddo chwarae. Roedd wedi mynd o un stôn ar ddeg i naw. Roedd ganddo gur pen, a barhaodd am ddwy flynedd, a châi hunllefau am y ddamwain. Collasai’r cwpl o lathenni hynny o gyflymder, meddai. Roeddent wedi mynd.[[mus]]",
    "Cyrhaeddodd United rownd derfynol Cwpan FA Lloegr. Nos Wener dywedwyd wrtho ei fod yn y tîm, ac roedd wrth ei fodd. Tybiai y gallai chwarae â’i holl galon dros y rhai a fu farw. Yna, a hwythau’n cerdded o gwmpas y cae yn Wembley, daeth Murphy ato a dweud nad oedd am ei chwarae wedi’r cwbl. Byddai’r tir, a’r diwrnod mawr ei hun, yn rhy drwm iddo, yn ei farn ef.[[sky]]",
    "Bolton a’i henillodd.[[sky]] Bum niwrnod wedyn cyfarfu United â Milan yn Old Trafford yn rownd gynderfynol Cwpan Ewrop, a rhoes Murphy Morgans yn y tîm. Dennis Viollet, a ddaethai adref ar y trên gydag ef, a sgoriodd un gôl, ac Ernie Taylor y llall o’r smotyn ddeng munud o’r diwedd. Enillodd United 2–1, er mai Milan a enillodd yr ail gêm yn yr Eidal.[[sky,muf]] Morgans oedd y dyn gorau ar y cae y noson honno.[[sky,wya]]",
    "Anfonodd Murphy amdano wedyn. Dywedodd ei bod yn ddrwg ganddo am Wembley, ac y byddai Morgans wedi ennill y gêm iddo.[[sky]]",
    "Roedd un peth arall i’w golli. Roedd y rhai a ddewisai dîm Cymru wedi dod i lawr at ddau enw am y lle olaf yn y garfan i Sweden, a Morgans oedd un ohonynt. Bwriadent gael golwg arno yn rownd derfynol y cwpan. Pan na chwaraeodd, aethant â Ron Hewitt o Gaerdydd.[[mus]] Aeth Jimmy Murphy â Chymru i’r wyth olaf, a bu’n rhaid cael gôl gan Pelé i’w curo.[[cite:g15-bbc-cliffjones]] Ni synnwyd Morgans, mewn ffordd, o gael ei adael allan. Roedd yn siŵr, meddai, fod y ddamwain wedi dweud arno.[[mus]]",
    "## Y Bechgyn",
    "Chwaraeodd ddwywaith yn y gynghrair yr hydref hwnnw, ac yna ddim eto am dros ddwy flynedd.[[muf]]",
    "Mendiodd ei gorff bron ar unwaith. Barn David Meek, a ysgrifennai am United i’r Manchester Evening News, oedd ei fod wedi dod yn ôl yn rhy fuan. Nid oedd termau fel straen wedi trawma wedi’u dyfeisio bryd hynny, meddai, ond roedd yn amlwg mai dyna oedd arno.[[wya]]",
    "Symlach oedd geiriau Morgans. Gwelai eisiau’r bechgyn gymaint, meddai. Ceisiodd, ond nid yr un oedd y chwaraewyr, a gofidiai am hynny. Dim ond llanc oedd ef, meddai John Docherty, a fu yn Old Trafford yng nghanol y pumdegau, a torrwyd ar draws ei yrfa yn greulon a hithau ar gynnydd.[[dp]]",
    "## Adref i’r Vetch",
    "Dewisodd United ef ddwywaith eto, ym mis Chwefror 1961. Y mis wedyn talodd Tref Abertawe £3,000 amdano, a daeth adref.[[muf]] Chwaraeodd bedair gwaith ar ddeg a deugain mewn tri thymor a sgorio wyth gôl.[[wya]]",
    "Cafodd Abertawe rai dyddiau enwog tra oedd ef yno. Ym mis Chwefror 1964 aethant i Lerpwl yn chweched rownd Cwpan FA Lloegr, a Lerpwl ar eu ffordd i fod yn bencampwyr, a’u curo 2–1 ar eu tir eu hunain.[[swa]] Nid oedd Morgans yn yr un ar ddeg y diwrnod hwnnw.[[lfc]] Preston a’u trechodd yn y rownd gynderfynol, yn y mwd yn Villa Park.[[swa]]",
    "Y flwyddyn honno aeth ar hyd yr arfordir at Newport County.[[obs]] Ym Mharc Somerton, dan Billy Lucas, dechreuodd fwynhau ei bêl-droed eto. Ken Morgan oedd ei enw yno. Chwaraeodd 141 o gemau a sgorio 46 o goliau, sy’n llawer iawn i asgellwr.[[wya]]",
    "Roedd yn rhy dda i Gasnewydd, meddai Ron Jones, a arferai fynd i wylio. Pasiai rhywun y bêl iddo ac ni allech ei weld mwyach, gan mor gyflym oedd ef.[[wya]]",
    "-> town-newport.html | Casnewydd, y ddinas ar afon Wysg",
    "Rhoes y gorau iddi yn 1967, ac nid oedd ond wyth ar hugain oed.[[wya]] Bu’n rheoli Tref Cwmbrân ac yn chwarae iddynt, ac yn cadw tafarn ym Mhont-y-pŵl. Wedi hynny bu’n gwerthu nwyddau i’r llongau masnach.[[wya,dp]] Mae yn Oriel Anfarwolion Newport County.[[wya]]",
    "## Hanner Can Mlynedd yn Ddiweddarach",
    "Yn 1968, ddeng mlynedd ar ôl Munich, enillodd Manchester United Gwpan Ewrop. Roedd Bobby Charlton yn y tîm, a Bill Foulkes, a fu’n chwarae cardiau gyda Kenny ar y ffordd adref o Belgrade. Hwy oedd yr unig ddau a fu ar yr awyren. Roedd ym meddwl Foulkes y diwrnod hwnnw, meddai, eu bod wedi cael byw, a bod yn rhaid iddynt ei gwneud hi bellach.[[sky]] Gwahoddwyd Morgans i’r parti yng ngwesty’r tîm.[[dp]]",
    "Gofynnwyd iddo adrodd yr hanes lawer gwaith dros y blynyddoedd, a gwnaeth hynny.[[wya]] Adroddodd ef wrth Sky Sports yn 2008, a hanner can mlynedd wedi mynd. Roedd y tîm olaf hwnnw ganddo yn ei lolfa gartref. Rhaid mai hwnnw oedd y tîm gorau yn y byd, meddai.[[sky]] Roedd yn Old Trafford pan nododd y clwb y pen blwydd y flwyddyn honno.[[huf]]",
    "Roedd Abertawe’n falch ohono hefyd. Yn ei flynyddoedd olaf bu’n westai yng nghinio canmlwyddiant y clwb, a’r hanesydd Peter Stead yn ei gael mor swynol a huawdl ag erioed.[[wya]] Yn y tymor cyn iddo farw cyflwynodd Dinas Abertawe ddau hen Busby Babe gyda’i gilydd i’r dorf. Syr Bobby Charlton oedd un. Eu gŵr hwy eu hunain oedd y llall.[[huf]]",
    "Trawyd ef yn wael ar nos Sadwrn ym mis Tachwedd 2012 a bu farw yn yr ysbyty, yn y ddinas lle y’i ganed. Tair ar ddeg a thrigain oed oedd ef.[[dp,obs,muf]]",
    "Ar y chweched o Chwefror saif pobl dan y cloc yn Old Trafford, sydd â’r dyddiad arno, ac ymgasgla eraill ym Munich.[[yah]] Cofiant wyth chwaraewr na ddaethant byth adref. Fe ddaeth Kenny Morgans adref, ar y trên, a chwarae eto cyn ei fod yn ffit am fod gofyn iddo, ac ef oedd y dyn gorau ar y cae yn erbyn Milan.[[sky,mus]] Am dri mis galwasai bob bore am Duncan Edwards a Tommy Taylor, a hanner can mlynedd wedyn roedd y tîm ganddo o hyd yn ei lolfa.[[sky]]",
])

STORY = dict(id="kenny-morgans-munich", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-gipsy-daniels-boxer.html", "Gipsy Daniels of Llanelli", "Gipsy Daniels o Lanelli"),
         ("event-wales-at-the-world-cup.html", "Wales at the World Cup, 1958", "Cymru yng Nghwpan y Byd, 1958"), ("town-swansea.html", "Swansea", "Abertawe")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Kenny Morgans of Swansea was eighteen, and had played ten games for Manchester United without losing one, when the team’s aeroplane crashed at Munich on 6 February 1958. He was found about five hours later. The story of the youngest of the Busby Babes, and of his long road home.",
  sumCy="Roedd Kenny Morgans o Abertawe yn ddeunaw oed, ac wedi chwarae deg gêm i Manchester United heb golli’r un, pan ddaeth awyren y tîm i lawr ym Munich ar 6 Chwefror 1958. Cafwyd hyd iddo ryw bum awr wedyn. Hanes yr ieuengaf o’r Busby Babes, a’i ffordd hir adref.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"kenny-morgans-munich": dict(cy_slug="kenny-morgans-munich", picture="c:P.3. Swansea City Centre 2012.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Sky Sports", "Survivors bear the scars", "4 February 2008",
       "His own account.", "Ei hanes ganddo ef ei hun.", _SKY),
      (_O, "Swansea Museum", "1958 World Cup", "Swansea, 2022",
       "Swansea’s footballers, and the World Cup he missed.", "Pêl-droedwyr Abertawe, a’r Cwpan Byd a gollodd.", _MUS),
      (_O, "Malcolm Wyatt", "Kenny’s death put bitter rivalries into context", "writewyattuk.com, 20 November 2012",
       "His life, and his years at Newport.", "Ei fywyd, a’i flynyddoedd yng Nghasnewydd.", _WYA),
      (_O, "Board of Trade", "Report of the Second Independent Review of the accident at Munich on 6 February 1958 (C.A.P. 318)", "HMSO, London, 1969",
       "The official account of the crash and its cause.", "Yr adroddiad swyddogol ar y ddamwain a’i hachos.", _CAP),
      (_O, "Daily Post", "Farewell to Kenny Morgans, the Welsh Busby Babe", "North Wales Live",
       "What he said in 2008.", "Yr hyn a ddywedodd yn 2008.", _DP),
      (_O, "Mark Graham", "Kenny Morgans, career record", "mufcinfo.com",
       "All his games for United.", "Ei holl gemau i United.", _MUF),
    ])}
