"""Andy Powell of Brecon, Wales and Lions number eight: a long read (story-andy-powell-rugby.html,
/en/long-reads/andy-powell-rugby, /cy/erthyglau/andy-powell-rygbi). For 14 February.

A living person: his rugby only. The golf buggy night of 14 February 2010 is one short part (Ifan's choice, 27 December 2026).
Read for this page (no Wikipedia): the Lions site (profile, 2009 and 2011 news), Barbarian FC, sporting-heroes.net (every cap and score),
Rugby World 2009 and 2010, Daily Post 2008, 2010 and 2013, Caerphilly Observer 2010 and 2011, RTE, Irish Times 2011, Sky Sports, Sports Mole,
Mancunian Matters, The Rugby Paper, Rugby365, Brecon & Radnor Express 2019, RugbyPass 2019, Yahoo News (Dale McIntosh), Whitchurch RFC, Nantwich Nub News.
Refused, so left alone: Cardiff Rugby, Planet Rugby, Love Rugby League, Gulf Times, inkl; the WRU pages open empty.
Lions caps: he played five tour matches and no Test. Wales caps: 23, won 13 and lost 10 (sporting-heroes list, counted).
"""
from lrkit import BY2, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("ap-")
_LI = "https://www.lionsrugby.com/en/teams/mens-team/andy-powell-AP415249"
_AD = "https://www.lionsrugby.com/en/news/lions-adds-to-powells-game"
_TW = "https://www.lionsrugby.com/en/news/lions-forced-to-make-two-changes"
_LT = "https://www.lionsrugby.com/en/news/lion-targetting-england"
_BA = "https://www.barbarianfc.co.uk/player/powell-andrew-thomas"
_BB = "https://www.skysports.com/rugby-union/barbarians-vs-new-zealand/37864"
_SH = "https://www.sporting-heroes.net/rugby/wales/andy-powell-2885/welsh-caps-2008-12_a04047"
_NO = "https://www.dailypost.co.uk/sport/rugby-union/wales-star-andy-powell-having-2800978"
_WA = "https://www.dailypost.co.uk/sport/rugby-union/wales-back-row-andy-powell-2750654"
_WI = "https://www.dailypost.co.uk/sport/rugby-union/new-wigan-rugby-league-signing-3001011"
_ED = "https://www.skysports.com/rugby-union/gloucester-vs-cardiff-rugby/34105"
_RN = "https://rugbyworld.com/?p=1918"
_RT = "https://www.rugbyworld.com/?p=1128"
_CO = "https://caerphilly.observer/news/2847/andy-powell-given-15-month-driving-ban-for-m4-golf-buggy/"
_CS = "https://caerphilly.observer/sport/2529/wales-win-thriller-in-cardiff"
_RE = "https://www.rte.ie/sport/six-nations/2010/0302/261717-powella"
_IT = "https://www.irishtimes.com/sport/wales-get-it-done-in-ugly-fashion-1.603668"
_SM = "https://www.sportsmole.co.uk/rugby-union/wigan-warriors/news/powell-completes-wigan-move_81006.html"
_MM = "https://www.mancunianmatters.co.uk/?p=89946"
_SC = "https://www.skysports.com/rugby-league/news/12215/8846899/wigan-warriors-forward-andy-powell-cant-save-south-wales-scorpions-from-defeat"
_ND = "https://skysports.com/rugby-union/news/15188/9344932/rabodirect-pro12-andy-powell-signs-for-newport-gwent-dragons"
_TP = "https://therugbypaper.co.uk/?p=18156"
_RS = "https://rugby365.com/countries/wales/wales-star-powell-retires"
_SR = "https://www.skysports.com/rugby-union/news/12321/10613530/former-lion-andy-powell-retires-at-35-following-knee-injury"
_BO = "https://www.brecon-radnor.co.uk/sport/rugby/brecon-rfc-ready-for-big-day-out-at-the-principality-stadium-81914"
_BT = "https://www.brecon-radnor.co.uk/news/brecon-rugby-club-ready-for-principality-stadium-final-81915"
_BS = "https://www.brecon-radnor.co.uk/news/brecon-celebrate-reaching-first-national-final-in-150-year-history-81776"
_TR = "https://rugbypass.com/news/from-arrest-on-a-golf-buggy-to-police-praise-for-tractor-celebrations-nine-years-later"
_CH = "https://uk.news.yahoo.com/life-chief-cult-hero-finished-171959216.html"
_WH = "https://whitchurchrfc.co.uk/news/new-coach-andy-powell"
_NU = "https://nantwich.nub.news/news/local-sport/andy-powell-proposes-to-take-whitchurch-rugby-club-to-the-next-level-241481"
_PE = "https://pembrokeshire-herald.com/?p=43891"

FIGS = {
    "powell-brecon": fig("Brecon, River Usk - geograph.org.uk - 1983133.jpg", "Keith Salvesen", SA2,
        "The River Usk at Brecon, the town where Andy Powell was born and first played",
        "Afon Wysg yn Aberhonddu, y dref lle ganed Andy Powell a lle chwaraeodd gyntaf", 1280, 960),
    "powell-edf": fig("Gloucester Rugby cardiff blues edf cup april 2009 3.jpg", "elyob", SA2,
        "Cardiff Blues and Gloucester at Twickenham in the EDF Energy Cup final, 18 April 2009. The Blues, Andy Powell’s club, won 50–12",
        "Gleision Caerdydd a Chaerloyw yn Twickenham yn ffeinal Cwpan EDF Energy, 18 Ebrill 2009. Enillodd y Gleision, clwb Andy Powell, 50–12", 500, 375),
    "powell-stadium": fig("Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg", "Peter Broster", BY2,
        "The Millennium Stadium in Cardiff in 2005, where Andy Powell won his first cap in 2008 and his last in 2012, and where Brecon won the Plate in 2019",
        "Stadiwm y Mileniwm yng Nghaerdydd yn 2005, lle enillodd Andy Powell ei gap cyntaf yn 2008 a’i un olaf yn 2012, a lle’r enillodd Aberhonddu’r Plât yn 2019", 1280, 960),
}

CITES = dict([
    _src("li", "British & Irish Lions, Andy Powell", "Llewod Prydain ac Iwerddon, Andy Powell", "Andy Powell, Lion 771", "The British & Irish Lions", "Llewod Prydain ac Iwerddon",
         "His schools, his clubs, his start at centre for Brecon, and five matches on tour.", "Ei ysgolion, ei glybiau, ei ddechrau yn ganolwr i Aberhonddu, a phum gêm ar y daith.", _LI),
    _src("ad", "British & Irish Lions, 2009", "Llewod Prydain ac Iwerddon, 2009", "Lions adds to Powell’s game", "The British & Irish Lions, September 2009", "Llewod Prydain ac Iwerddon, Medi 2009",
         "From Newport to France, Leicester and home; the five tour matches; Dai Young on the player who came back.", "O Gasnewydd i Ffrainc, Caerlŷr ac adref; pum gêm y daith; Dai Young ar y chwaraewr a ddaeth yn ôl.", _AD),
    _src("tw", "British & Irish Lions, tour news, 2009", "Llewod Prydain ac Iwerddon, newyddion y daith, 2009", "Lions forced to make two changes", "The British & Irish Lions, 2009", "Llewod Prydain ac Iwerddon, 2009",
         "The hand injury that kept him out of the first match.", "Yr anaf i’w law a’i cadwodd o’r gêm gyntaf.", _TW),
    _src("lt", "British & Irish Lions, 2011", "Llewod Prydain ac Iwerddon, 2011", "Lion targetting England", "The British & Irish Lions, July 2011", "Llewod Prydain ac Iwerddon, Gorffennaf 2011",
         "Left out of the camp in Poland, and set on a place at the World Cup.", "Ei adael allan o’r gwersyll yng Ngwlad Pwyl, a’i fryd ar le yng Nghwpan y Byd.", _LT),
    _src("ba", "Barbarian FC", "Clwb y Barbariaid", "Andrew Thomas Powell", "Barbarian FC", "Clwb y Barbariaid",
         "Born in Brecon, 23 August 1981; Llandovery College; a replacement against New Zealand.", "Ganed yn Aberhonddu, 23 Awst 1981; Coleg Llanymddyfri; eilydd yn erbyn Seland Newydd.", _BA),
    _src("bb", "Sky Sports, 5 December 2009", "Sky Sports, 5 Rhagfyr 2009", "Barbarians 25–18 New Zealand", "Sky Sports, 5 December 2009", "Sky Sports, 5 Rhagfyr 2009",
         "Habana’s three tries, and the first win over the All Blacks for 36 years.", "Tri chais Habana, a’r fuddugoliaeth gyntaf dros y Crysau Duon ers 36 mlynedd.", _BB),
    _src("sh", "Sporting Heroes, Welsh caps", "Sporting Heroes, capiau Cymru", "Andy Powell, Welsh Caps 2008–12", "George Herringshaw, sporting-heroes.net", "George Herringshaw, sporting-heroes.net",
         "All twenty-three caps, with every score.", "Y tri chap ar hugain, gyda phob sgôr.", _SH),
    _src("no", "Daily Post, November 2008", "Daily Post, Tachwedd 2008", "Wales star Andy Powell having time of his life", "Daily Post, November 2008", "Daily Post, Tachwedd 2008",
         "The four matches of that autumn, in his own words.", "Pedair gêm yr hydref hwnnw, yn ei eiriau ei hun.", _NO),
    _src("wa", "Daily Post, 2010", "Daily Post, 2010", "Wales back row Andy Powell signs for Wasps", "Daily Post, 2010", "Daily Post, 2010",
         "The move from Cardiff to London.", "Y symud o Gaerdydd i Lundain.", _WA),
    _src("wi", "Daily Post, 2013", "Daily Post, 2013", "New Wigan rugby league signing Andy Powell could start out for South Wales Scorpions", "Daily Post, 2013", "Daily Post, 2013",
         "Shaun Wane on what he wanted from him, and the hope of a World Cup match in Cardiff.", "Shaun Wane ar yr hyn a ddisgwyliai ganddo, a’r gobaith am gêm Cwpan y Byd yng Nghaerdydd.", _WI),
    _src("ed", "Sky Sports, April 2009", "Sky Sports, Ebrill 2009", "Blues cruise to Cup glory", "Sky Sports, 18 April 2009", "Sky Sports, 18 Ebrill 2009",
         "Cardiff Blues 50, Gloucester 12.", "Gleision Caerdydd 50, Caerloyw 12.", _ED),
    _src("rn", "Rugby World, 2009", "Rugby World, 2009", "Andy Powell on the Lions tour", "Rugby World", "Rugby World",
         "The front of the bus, the spiders, and a wish to play rugby league.", "Blaen y bws, y corynnod, ac awydd i chwarae rygbi’r gynghrair.", _RN),
    _src("rt", "Rugby World, November 2010", "Rugby World, Tachwedd 2010", "Andy Powell joins Wales squad", "Rugby World, November 2010", "Rugby World, Tachwedd 2010",
         "Back in the Wales squad, with fourteen caps.", "Yn ôl yng ngharfan Cymru, gyda phedwar cap ar ddeg.", _RT),
    _src("co", "Caerphilly Observer, 2 March 2010", "Caerphilly Observer, 2 Mawrth 2010", "Andy Powell given 15 month driving ban for M4 golf buggy", "Richard Gurner, Caerphilly Observer, 2 March 2010", "Richard Gurner, Caerphilly Observer, 2 Mawrth 2010",
         "The court’s sentence, and his apology in full.", "Dedfryd y llys, a’i ymddiheuriad yn llawn.", _CO),
    _src("cs", "Caerphilly Observer, February 2010", "Caerphilly Observer, Chwefror 2010", "Wales win thriller in Cardiff", "Caerphilly Observer, 14 February 2010", "Caerphilly Observer, 14 Chwefror 2010",
         "Ten points behind with three minutes to go.", "Deg pwynt ar ei hôl hi gyda thair munud i fynd.", _CS),
    _src("re", "RTÉ, 2 March 2010", "RTÉ, 2 Mawrth 2010", "Powell banned from driving", "RTÉ, 2 March 2010", "RTÉ, 2 Mawrth 2010",
         "What his lawyer told the court about his regret.", "Yr hyn a ddywedodd ei gyfreithiwr wrth y llys am ei edifeirwch.", _RE),
    _src("it", "The Irish Times, September 2011", "The Irish Times, Medi 2011", "Wales get it done in ugly fashion", "The Irish Times, September 2011", "The Irish Times, Medi 2011",
         "On after nine minutes against Samoa.", "Ar y cae wedi naw munud yn erbyn Samoa.", _IT),
    _src("ft", "The42, 2013", "The42, 2013", "Rugby farewell to the Lions legend", "The42, April 2013", "The42, Ebrill 2013",
         "The tackle on Vermeulen, and the move to Wigan.", "Y dacl ar Vermeulen, a’r symud i Wigan.", "https://the42.ie/881376"),
    _src("od", "RugbyPass, 2021", "RugbyPass, 2021", "On This Day: 15 February 2010", "RugbyPass, 15 February 2021", "RugbyPass, 15 Chwefror 2021",
         "The hours after the match, and the court.", "Yr oriau ar ôl y gêm, a’r llys.", "https://www.rugbypass.com/news/on-this-day-wales-andy-powell-drives-golf-buggy-down-m4"),
    _src("nam", "Caerphilly Observer, September 2011", "Caerphilly Observer, Medi 2011", "Team selection for Wales vs Namibia", "Caerphilly Observer, 24 September 2011", "Caerphilly Observer, 24 Medi 2011",
         "Dan Lydiate’s ankle, and the bench against Namibia.", "Pigwrn Dan Lydiate, a’r fainc yn erbyn Namibia.", "https://caerphilly.observer/sport/293487/team-selection-for-wales-vs-namibia"),
    _src("sm", "Sports Mole, 2013", "Sports Mole, 2013", "Andy Powell completes Wigan Warriors move", "Sports Mole, April 2013", "Sports Mole, Ebrill 2013",
         "The contract, and his words on Wigan and Wales.", "Y cytundeb, a’i eiriau am Wigan a Chymru.", _SM),
    _src("mm", "Mancunian Matters, 2013", "Mancunian Matters, 2013", "Sale Sharks’ Andy Powell to ditch union and join league-leaders Wigan Warriors", "Mancunian Matters, 2013", "Mancunian Matters, 2013",
         "Man of the match against Saracens, and Steve Diamond’s tribute.", "Seren y gêm yn erbyn y Saracens, a theyrnged Steve Diamond.", _MM),
    _src("sc", "Sky Sports, 29 July 2013", "Sky Sports, 29 Gorffennaf 2013", "Wigan Warriors forward Andy Powell can’t save South Wales Scorpions from defeat", "Sky Sports, 29 July 2013", "Sky Sports, 29 Gorffennaf 2013",
         "A Sunday with the Scorpions.", "Dydd Sul gyda’r Scorpions.", _SC),
    _src("nd", "Sky Sports, June 2014", "Sky Sports, Mehefin 2014", "Andy Powell signs for Newport-Gwent Dragons", "Sky Sports, June 2014", "Sky Sports, Mehefin 2014",
         "The neck operation, and the way home.", "Y llawdriniaeth ar ei wddf, a’r ffordd adref.", _ND),
    _src("tp", "The Rugby Paper, August 2014", "The Rugby Paper, Awst 2014", "Powell wants to put Gwent Dragons back on the map", "The Rugby Paper, 24 August 2014", "The Rugby Paper, 24 Awst 2014",
         "Looking back on rugby league, and starting again at Newport.", "Edrych yn ôl ar rygbi’r gynghrair, a dechrau eto yng Nghasnewydd.", _TP),
    _src("rs", "Rugby365, October 2016", "Rugby365, Hydref 2016", "Wales star Powell retires", "Rugby365, October 2016", "Rugby365, Hydref 2016",
         "Merthyr’s chairman on his captain.", "Cadeirydd Merthyr ar ei gapten.", _RS),
    _src("sr", "Sky Sports, October 2016", "Sky Sports, Hydref 2016", "Former Lion Andy Powell retires at 35 following knee injury", "Sky Sports, October 2016", "Sky Sports, Hydref 2016",
         "His farewell to the clubs and the players.", "Ei ffarwél i’r clybiau a’r chwaraewyr.", _SR),
    _src("bo", "Brecon & Radnor Express, April 2019", "Brecon & Radnor Express, Ebrill 2019", "Brecon RFC ready for ‘big day out’ at the Principality Stadium", "Brecon & Radnor Express, April 2019", "Brecon & Radnor Express, Ebrill 2019",
         "The season, the tries, and the coach’s own words.", "Y tymor, y ceisiau, a geiriau’r hyfforddwr ei hun.", _BO),
    _src("bt", "Brecon & Radnor Express, 28 April 2019", "Brecon & Radnor Express, 28 Ebrill 2019", "Brecon Rugby Club ready for Principality Stadium final", "Brecon & Radnor Express, 28 April 2019", "Brecon & Radnor Express, 28 Ebrill 2019",
         "Five coach loads and a white shirt.", "Pump llond bws a chrys gwyn.", _BT),
    _src("bs", "Brecon & Radnor Express, the semi-final, 2019", "Brecon & Radnor Express, y rownd gynderfynol, 2019", "Brecon celebrate reaching first national final in 150-year history", "Brecon & Radnor Express, April 2019", "Brecon & Radnor Express, Ebrill 2019",
         "Brecon 22, Penallta 17.", "Aberhonddu 22, Penallta 17.", _BS),
    _src("tr", "RugbyPass, April 2019", "RugbyPass, Ebrill 2019", "Police praise for tractor celebrations", "RugbyPass, 30 April 2019", "RugbyPass, 30 Ebrill 2019",
         "The final, and the tractor and trailer through the town.", "Y ffeinal, a’r tractor a’r trelar drwy’r dref.", _TR),
    _src("ch", "Yahoo News, Dale McIntosh", "Yahoo News, Dale McIntosh", "The new life of the Chief", "Yahoo News UK", "Yahoo News UK",
         "Brecon’s climb from Division 8 to the Premiership.", "Dringfa Aberhonddu o Adran 8 i’r Uwch Gynghrair.", _CH),
    _src("wh", "Whitchurch RFC, 2024", "Clwb Rygbi Whitchurch, 2024", "New Coach: Andy Powell", "Whitchurch RFC, September 2024", "Clwb Rygbi Whitchurch, Medi 2024",
         "The chance meeting, and the crowd at the first match.", "Y cyfarfod ar hap, a’r dyrfa yn y gêm gyntaf.", _WH),
    _src("nu", "Nantwich Nub News, 2024", "Nantwich Nub News, 2024", "Andy Powell proposes to take Whitchurch Rugby club to the next level", "Alasdair Perry, Nantwich Nub News, 2024", "Alasdair Perry, Nantwich Nub News, 2024",
         "How he coaches, and why.", "Sut mae’n hyfforddi, a pham.", _NU),
    _src("pe", "Pembrokeshire Herald, 2018", "Pembrokeshire Herald, 2018", "An evening with Andy Powell in Neyland", "Pembrokeshire Herald, 2018", "Pembrokeshire Herald, 2018",
         "Ten clubs in rugby union, and two in rugby league.", "Deg clwb yn rygbi’r undeb, a dau yn rygbi’r gynghrair.", _PE),
])

TITLE = "Andy Powell: The Brecon Boy Who Became a Lion at 27"
TITLE_CY = "Andy Powell: Y Bachgen o Aberhonddu a Ddaeth yn Llew yn 27"

P_EN = _own([
    "The champions of the world came to Cardiff on 8 November 2008. South Africa had the World Cup, and Wales had a new number eight. He was twenty-seven. He had played in France and in England and in most corners of south Wales, and nobody had ever picked him for a full international before.[[sh,ba,ad]]",
    "The Wales coach had picked him for the way he carried the ball at people. Wales lost by 20 points to 15. When it was over the man of the match was the new cap from Brecon.[[bo,no,sh]]",
    "Before the month was out Wales beat Australia, and he was in that team too. ‘It’s been the best four weeks of my life really,’ said Andy Powell.[[no]]",
    "|| Born | Brecon, 23 August 1981",
    "|| Schools | Brecon High School and Llandovery College",
    "|| Position | Number eight, and blindside flanker",
    "|| Wales | 23 caps, 2008 to 2012",
    "|| Lions | South Africa, 2009, five matches",
    "|| Clubs | Brecon, Newport, Béziers, Leicester, Scarlets, Cardiff Blues, Wasps, Sale, Newport Gwent Dragons and Merthyr",
    "|| Rugby league | Wigan Warriors and South Wales Scorpions, 2013",
    "|| Coach | Brecon, winners of the National Plate in 2019",
    "## Parc de Pugh",
    "Brecon Rugby Club had 150 years of history behind it by the time it reached a national final. It plays at Parc de Pugh, in red, white and black, and it draws its players from the farms as well as the town.[[bs,bo,ch]] Dale McIntosh of Pontypridd, who came to coach there, turned up to training and saw a John Deere tractor in the car park. One of the boys had driven to training in it, and he had to hurry home afterwards to the farm.[[ch]]",
    "!! powell-brecon",
    "Andrew Thomas Powell was born in the town on 23 August 1981.[[ba]] He was ten when he first played for the club, and he was not a forward then at all. They had him at centre, out among the backs.[[li]] He grew into a man of eighteen stone and moved up among the forwards, but he used to say that he had always had pretty good hands.[[tp]]",
    "-> town-brecon.html | Brecon, the town on the Usk",
    "He went to Brecon High School, and then over the hills to Llandovery College.[[li,ba]] Rugby has deep roots there. Llandovery’s boys played in the first match in Wales under the rules of Rugby School, in 1866, and the school was one of the eleven clubs that founded the Welsh Rugby Union in 1881.[[cite:llc-cambrian,llc-college]] From 1879 it played Christ College, Brecon, and the newspapers used to call that Wales’s own Varsity Match.[[cite:llc-college]]",
    "Fifty men who were taught at Llandovery have played for Wales. Nine of them have toured with the Lions, and he is one of the nine.[[cite:llc-cambrian]]",
    "-> story-llandovery-college.html | Llandovery College, where so many Wales players learned the game",
    "## The Long Way Round",
    "It began very well. He played for Wales at Youth level, and for the under-19s and the under-21s. He went to Newport, to Rodney Parade, where his senior career started, and from there to the Dragons.[[ad,nd]] When Graham Henry was getting the Wales team ready for the Six Nations of 2002 he had the young man from Brecon in his training squad. Powell was twenty.[[ad,ba]]",
    "Then it went quiet. His form left him, and he left Newport. He went to Béziers in the south of France, and to Leicester in England, and he came home to Llanelli to play for the Scarlets.[[ad]] In 2005 he moved again, to Cardiff Blues.[[ad]]",
    "In Cardiff it was his body that let him down. He hurt his shoulders, and lost a good part of two years with them. By the end of the season of 2006 to 2007 he had come close to giving up rugby altogether.[[li,ad]]",
    "He stayed. In 2008 he was fit again, and playing the best rugby of his life for the Blues, in a pack that had Martyn Williams in it.[[li,ed]] The number eight stands at the back of the scrum with the ball at his feet, and picks it up and runs. ‘I’ll start running my hard lines and go for it,’ he said once, when he was asked how he meant to get his place back.[[tp]] One of the matches that got him noticed was a European Cup tie against Gloucester at the Millennium Stadium. The Wales coach, Warren Gatland, liked what he saw.[[bo]]",
    "-> person-leigh-halfpenny.html | Leigh Halfpenny, who won his first cap on the same day",
    "## An Autumn in Cardiff",
    "Leigh Halfpenny of Gorseinon had his first cap that same afternoon against South Africa, on the wing. He was nineteen, and he played for the Blues as well.[[cite:sp-leigh-halfpenny-irishtimes-2008]]",
    "Powell was on the field in all four matches of that autumn. After the Springboks came Canada, and Wales beat them 34–13. New Zealand won 29–9, and he was hard on himself about that one.[[no,sh]] Then it was Australia. Wales had told each other at the start that they had to beat one of the top three teams, and this was the last chance. They won by 21 points to 18.[[no]]",
    "‘It doesn’t get any better than this really,’ he said. He added that his body was starting to ache a little. The next Friday Cardiff had a Heineken Cup match with Biarritz.[[no]]",
    "!! powell-stadium",
    "He kept his place in the new year. In the Six Nations of 2009 Wales beat Scotland at Murrayfield and England in Cardiff, and won in Rome, and he played in all three. They lost in Paris by five points, and he played in that as well.[[sh]]",
    "That April the Blues went to Twickenham for the final of the EDF Energy Cup. They had not won a trophy for nine years. They scored seven tries against Gloucester, and won 50–12.[[ed]] It was the same month that Ian McGeechan read out the names of the men he was taking to South Africa with the British and Irish Lions.[[ad]]",
    "!! powell-edf",
    "## Lion Number 771",
    "There were thirty-seven names on McGeechan’s list, and Andy Powell’s was one of them. He had been an international for five months.[[ad]] Every man who has played for the Lions has a number, in the order in which they first played. His is 771.[[li]]",
    "The great Welshman Gerald Davies was the manager of that tour. It fell to him to give out the news, on the day of the first match, that Powell had hurt his hand in training and could not play.[[tw]] They were staying in little cottages at Rustenburg. Powell shared one with Stephen Jones, the Wales outside-half, and there were spiders all over the ceiling. The two of them lay there telling each other where the spiders were, and got no sleep.[[rn,tw]]",
    "His hand mended. He played against the Golden Lions, the Cheetahs, Western Province, the Southern Kings and the Emerging Springboks. That was five matches, and he started in four of them.[[ad,li]] His tackle on Duane Vermeulen of Western Province was still being shown four years later.[[ft]] The man in front of him for the Test team was Jamie Heaslip of Ireland, and Heaslip kept the place through all three Tests.[[ad,li]]",
    "On long journeys Powell went to the front of the bus and told jokes. He thought that it was part of the job to cheer the boys up.[[rn]] Dai Young, who coached him at Cardiff, had been on three Lions tours himself. He said that Powell felt he had been a bit quiet in the first game or two, but by the end he was pushing hard for a place in the Test side. ‘He’s come back a better player,’ said Young.[[ad]]",
    "He told a magazine something else after that tour. He would like to have a go at rugby league one day. The way he played, he thought it would suit him.[[rn]]",
    "In November Wales played four more matches in Cardiff, and he was in the team for every one. They beat Samoa and Argentina, and lost to New Zealand by seven points and to Australia by more.[[sh]] In December he was at Twickenham in the colours of the Barbarians. They are the club with no ground, who invite a team together from all over the world. New Zealand had not lost to them for thirty-six years. Bryan Habana scored three tries, Powell came on as a replacement, and the Barbarians won 25–18.[[ba,bb]]",
    "## February 2010",
    "On 13 February 2010 Wales were ten points behind Scotland in Cardiff, with three minutes left on the clock. Leigh Halfpenny scored a try, Stephen Jones converted it, and Jones then kicked the penalty that made it 24–24. With the last play of the match Shane Williams went over under the posts. Wales had won 31–24.[[cs]] Powell had played in it. It was his fourteenth cap.[[sh,rt]]",
    "-> person-shane-williams.html | Shane Williams, who scored the try at the end",
    "The team celebrated late. Before dawn on the 14th Powell, who had been drinking, drove a golf buggy from the team’s hotel to a service station on the M4, and he was arrested there. He pleaded guilty at Cardiff Magistrates’ Court on 2 March, and was fined £1,000 and banned from driving for fifteen months. Wales left him out for the rest of that Six Nations. He made a full public apology. He thanked the police for the way they had dealt with him, and he asked young people who looked up to rugby players to note his regret, for he did not excuse drink-driving in any form.[[co,re,od]]",
    "And then he got on with playing rugby.",
    "## The World Cup",
    "In the summer of 2010 he went to London, to play for Wasps. The last big Welsh name they had signed was Rob Howley. ‘All I want to do now is get my head down,’ he said, and he said why: there was a World Cup the year after.[[wa]] By November he was back in the Wales squad.[[rt]] He played against South Africa and New Zealand that month, and against England in February.[[sh]]",
    "In 2011 he moved up to the north of England, to Sale.[[ba]] That July he was left out of a Wales training camp in Poland, and there were three other men in front of him for the number eight’s shirt. He was twenty-nine, and he had never been to a World Cup. ‘I’ve definitely not written off my chances,’ he said. ‘If the chance comes up, I will grab it with two hands.’[[lt]]",
    "The chance came against Argentina in August. Wales won, and when the squad was named he was in it.[[sh,ba]]",
    "So he went to New Zealand. In the second match, against Samoa in Hamilton, Dan Lydiate hurt his ankle after nine minutes, and Powell had to go on for almost the whole game. Samoa led at half-time. Wales won it 17–10.[[it,sh,nam]] He came on against Namibia, and Wales won 81–7, and against Fiji, and Wales won 66–0.[[sh]] They got to the semi-final, and lost it to France by a single point, with fourteen men, after Sam Warburton had been sent off.[[cite:sp-leigh-halfpenny-sky-2011]] A few days later he had one more match, in the play-off for third place against Australia at Auckland. Wales lost 21–18.[[sh]]",
    "-> person-sam-warburton.html | Sam Warburton, the captain in New Zealand",
    "His last cap was on 12 February 2012. It was Scotland again, and Cardiff again, two years all but a day after the other one. He came off the bench, and Wales won 27–13.[[sh]] Five weeks after that the same team beat France, and had the Grand Slam.[[cite:sp-leigh-halfpenny-aljazeera-2012]] He had played for his country twenty-three times, and he had been on the winning side in thirteen of them.[[sh]]",
    "## The Other Rugby",
    "In the first half of his last season with Sale he was hurt. In the second half he helped to get them off the bottom of the table. He was man of the match against Saracens in the semi-final of the LV Cup. ‘Andy’s a good player and has been a good stalwart of Sale,’ said Steve Diamond, Sale’s director of rugby.[[mm]]",
    "Then he did what he had told the magazine that he would like to do. In April 2013 he signed for Wigan Warriors, to play rugby league, for two and a half years.[[sm]] He took a cut in his pay to go there.[[wi]]",
    "It is another game. There are thirteen men and not fifteen, and he had never played it. He knew what Wigan meant, though. ‘They also have a rich history of Welsh connections,’ he said.[[sm]] Billy Boston of Tiger Bay had been the greatest of them.[[cite:sp-billy-boston-rfl-memoriam]] Shaun Wane, the Wigan coach, wanted him at prop, and he did not make it sound complicated. ‘I want them to run hard and whack people.’[[wi,mm]]",
    "-> person-billy-boston.html | Sir Billy Boston, the Cardiff boy who became the hero of Wigan",
    "To learn the trade he was sent back to Wales for a Sunday, to play for the South Wales Scorpions, a club that worked with Wigan. They lost, but their coach said that he was heading in the right direction.[[sc,wi]] He got into Wigan’s first team.[[tp]]",
    "The Rugby League World Cup was coming to Britain that autumn, and Wales were to play their first match, against Italy, at the Millennium Stadium. He wanted to play for his country at both games.[[wi,tp]] In September he hurt his neck, and had to have an operation. That was the end of it. He left Wigan in January.[[nd]] ‘I thoroughly enjoyed the experience and I’m glad I had a go,’ he said.[[tp]]",
    "## Home by Stages",
    "In the summer of 2014 he signed for the Newport Gwent Dragons, and was back where he had started. He remembered the crowd at Newport from the first time.[[nd]] Kingsley Jones, the coach, said that he had the X-factor.[[nd]]",
    "A year later he went to Merthyr, in the second level of the Welsh clubs. They made him captain, and they won promotion to the Premiership.[[rs]] In October 2016 his knee gave out, and he finished. He was thirty-five. ‘Andy had plenty of time for everyone,’ said Peter Morgan, the chairman. ‘He will be sadly missed on the field and off but will always be welcome to our club.’[[rs]]",
    "He had played for ten clubs in rugby union and two in rugby league.[[pe]] He thanked them all, and everybody that he had played with and against. He said that he had made friendships that would last a lifetime.[[sr]]",
    "He used to say that he would never coach Brecon. But he took it on in 2017, and Matthew J. Watkins, who had been a centre for Wales, coached beside him.[[bo,nu]] In their second season Brecon scored 101 tries in nineteen league matches.[[bo]] In the spring of 2019 they beat Penallta at Ebbw Vale by 22 points to 17, and the supporters ran on to the pitch. The club had never been in a national final before. Now it was.[[bs]]",
    "‘It’s not about me, it’s about these boys,’ said the coach.[[bo]]",
    "Five coach loads went down to Cardiff on 28 April, and others found their own way. Many of them were in the white shirts that had been made for the day.[[bt]] The final of the National Plate was in the big stadium where he had won his first cap. Jake Crockett, the full-back, scored three tries. Brecon beat Bonymaen of Swansea by 23 points to 21.[[tr]]",
    "The next afternoon the town came to a standstill. There was no open-topped bus. ‘We will do it proper farmer style,’ the coach had told everybody, and the cup went twice round Brecon on a trailer behind a tractor. People lined the streets, and there was singing in the square. The police sent their congratulations.[[tr]]",
    "The club has gone on climbing. It was in Division 8 when the leagues were set up in the 1990s. Under McIntosh, who came after Powell, it went up and up again until it was in the Premiership of Wales.[[ch]]",
    "In 2024 Powell went to coach Whitchurch, in Shropshire, just over the border. He had met the chairman by chance, and he offered to do it for the love of the game.[[wh]] He told a reporter that he had never been the easiest man to coach himself, and that it helped him now. Everybody is different, he said, and you have to treat each one in his own way.[[nu]]",
    "He was a boy of ten playing centre at Parc de Pugh, and he took the long road from there, through Newport and Béziers and Leicester and Llanelli, before Wales sent for him at twenty-seven. After that came the Lions, and the Barbarians, and a World Cup. Then he went home to Brecon, and the club that had never been in a national final came home with the cup.[[li,ad,ba,tr]]",
])

P_CY = _own([
    "Daeth pencampwyr y byd i Gaerdydd ar 8 Tachwedd 2008. Gan Dde Affrica yr oedd Cwpan y Byd, a chan Gymru roedd wythwr newydd. Saith ar hugain oed oedd ef. Bu’n chwarae yn Ffrainc ac yn Lloegr ac yn y rhan fwyaf o gorneli de Cymru, ac nid oedd neb wedi’i ddewis ar gyfer gêm ryngwladol lawn erioed o’r blaen.[[sh,ba,ad]]",
    "Am y ffordd y cariai’r bêl at bobl y dewisodd hyfforddwr Cymru ef. Colli o 20 pwynt i 15 a wnaeth Cymru. Pan oedd y cyfan drosodd, seren y gêm oedd y cap newydd o Aberhonddu.[[bo,no,sh]]",
    "Cyn diwedd y mis curodd Cymru Awstralia, ac roedd ef yn y tîm hwnnw hefyd. Dyna bedair wythnos orau ei fywyd, meddai Andy Powell.[[no]]",
    "|| Ganed | Aberhonddu, 23 Awst 1981",
    "|| Ysgolion | Ysgol Uwchradd Aberhonddu a Choleg Llanymddyfri",
    "|| Safle | Wythwr, a blaenasgellwr ochr dywyll",
    "|| Cymru | 23 cap, 2008 i 2012",
    "|| Y Llewod | De Affrica, 2009, pum gêm",
    "|| Clybiau | Aberhonddu, Casnewydd, Béziers, Caerlŷr, y Scarlets, Gleision Caerdydd, Wasps, Sale, Dreigiau Casnewydd Gwent a Merthyr",
    "|| Rygbi’r gynghrair | Wigan Warriors a South Wales Scorpions, 2013",
    "|| Hyfforddwr | Aberhonddu, enillwyr y Plât Cenedlaethol yn 2019",
    "## Parc de Pugh",
    "Roedd gan Glwb Rygbi Aberhonddu 150 mlynedd o hanes y tu ôl iddo erbyn iddo gyrraedd ffeinal genedlaethol. Ym Mharc de Pugh y mae’n chwarae, mewn coch, gwyn a du, ac o’r ffermydd yn ogystal ag o’r dref y daw ei chwaraewyr.[[bs,bo,ch]] Cyrhaeddodd Dale McIntosh o Bontypridd, a ddaeth yno i hyfforddi, ar gyfer ymarfer, a gweld tractor John Deere yn y maes parcio. Un o’r bechgyn a yrrodd i’r ymarfer ynddo, a bu’n rhaid iddo frysio adref wedyn i’r fferm.[[ch]]",
    "!! powell-brecon",
    "Yn y dref y ganed Andrew Thomas Powell ar 23 Awst 1981.[[ba]] Deg oed oedd ef pan chwaraeodd i’r clwb gyntaf, ac nid oedd yn flaenwr bryd hynny o gwbl. Yn y canol y rhoddwyd ef, allan ymhlith yr olwyr.[[li]] Tyfodd yn ddyn deunaw stôn a symud i blith y blaenwyr, ond arferai ddweud y bu ganddo ddwylo go dda erioed.[[tp]]",
    "-> town-brecon.html | Aberhonddu, y dref ar lan Wysg",
    "Aeth i Ysgol Uwchradd Aberhonddu, ac yna dros y bryniau i Goleg Llanymddyfri.[[li,ba]] Mae gwreiddiau rygbi’n ddwfn yno. Bechgyn Llanymddyfri a chwaraeodd yn y gêm gyntaf yng Nghymru dan reolau Ysgol Rugby, yn 1866, ac roedd yr ysgol yn un o’r un clwb ar ddeg a sefydlodd Undeb Rygbi Cymru yn 1881.[[cite:llc-cambrian,llc-college]] O 1879 ymlaen chwaraeai yn erbyn Coleg Crist, Aberhonddu, a’r papurau newydd yn arfer galw honno’n ‘Varsity Match’ Cymru ei hun.[[cite:llc-college]]",
    "Mae hanner cant o ddynion a ddysgwyd yn Llanymddyfri wedi chwarae dros Gymru. Bu naw ohonynt ar daith gyda’r Llewod, ac mae ef yn un o’r naw.[[cite:llc-cambrian]]",
    "-> story-llandovery-college.html | Coleg Llanymddyfri, lle dysgodd cynifer o chwaraewyr Cymru’r gêm",
    "## Y Ffordd Hir",
    "Dechreuodd yn dda iawn. Chwaraeodd dros Gymru ar lefel Ieuenctid, a thros y timau dan 19 a dan 21. Aeth i Gasnewydd, i Rodney Parade, lle dechreuodd ei yrfa hŷn, ac oddi yno at y Dreigiau.[[ad,nd]] Pan oedd Graham Henry yn paratoi tîm Cymru ar gyfer Chwe Gwlad 2002 roedd y gŵr ifanc o Aberhonddu yn ei garfan ymarfer. Ugain oed oedd Powell.[[ad,ba]]",
    "Yna aeth yn dawel. Collodd ei ffurf, a gadawodd Gasnewydd. Aeth i Béziers yn ne Ffrainc, ac i Gaerlŷr yn Lloegr, a daeth adref i Lanelli i chwarae i’r Scarlets.[[ad]] Yn 2005 symudodd eto, at Gleision Caerdydd.[[ad]]",
    "Yng Nghaerdydd ei gorff a’i siomodd. Anafodd ei ysgwyddau, a chollodd ran dda o ddwy flynedd o’u herwydd. Erbyn diwedd tymor 2006 i 2007 bu’n agos at roi’r gorau i rygbi’n llwyr.[[li,ad]]",
    "Aros a wnaeth. Yn 2008 roedd yn holliach eto, ac yn chwarae rygbi gorau ei fywyd i’r Gleision, mewn pac yr oedd Martyn Williams ynddo.[[li,ed]] Saif yr wythwr yng nghefn y sgrym a’r bêl wrth ei draed, ac yna ei chodi a rhedeg. Rhedeg ei linellau caled a mynd amdani oedd ei fwriad, meddai unwaith, pan ofynnwyd iddo sut yr enillai ei le yn ôl.[[tp]] Un o’r gemau a dynnodd sylw ato oedd gêm Cwpan Ewrop yn erbyn Caerloyw yn Stadiwm y Mileniwm. Hoffodd hyfforddwr Cymru, Warren Gatland, yr hyn a welodd.[[bo]]",
    "-> person-leigh-halfpenny.html | Leigh Halfpenny, a enillodd ei gap cyntaf ar yr un diwrnod",
    "## Hydref yng Nghaerdydd",
    "Cafodd Leigh Halfpenny o Orseinon ei gap cyntaf ar yr un prynhawn yn erbyn De Affrica, ar yr asgell. Pedair ar bymtheg oed oedd ef, ac i’r Gleision y chwaraeai yntau.[[cite:sp-leigh-halfpenny-irishtimes-2008]]",
    "Bu Powell ar y cae ym mhob un o bedair gêm yr hydref hwnnw. Ar ôl y Springboks daeth Canada, a churodd Cymru hwy 34–13. Seland Newydd a enillodd wedyn, 29–9, a bu’n llym arno’i hun am honno.[[no,sh]] Yna Awstralia. Roedd Cymru wedi dweud wrth ei gilydd ar y dechrau fod yn rhaid curo un o’r tri thîm gorau, a dyma’r cyfle olaf. Enillwyd o 21 pwynt i 18.[[no]]",
    "Nid oedd dim gwell na hyn i’w gael, meddai. Ychwanegodd fod ei gorff yn dechrau gwynio tipyn. Y dydd Gwener wedyn roedd gan Gaerdydd gêm Cwpan Heineken yn erbyn Biarritz.[[no]]",
    "!! powell-stadium",
    "Cadwodd ei le yn y flwyddyn newydd. Ym Mhencampwriaeth y Chwe Gwlad yn 2009 curodd Cymru’r Alban ym Murrayfield a Lloegr yng Nghaerdydd, ac ennill yn Rhufain, a chwaraeodd ef ym mhob un o’r tair. Colli o bum pwynt a wnaethant ym Mharis, a chwaraeodd yn honno hefyd.[[sh]]",
    "Y mis Ebrill hwnnw aeth y Gleision i Twickenham i ffeinal Cwpan EDF Energy. Nid oeddent wedi ennill tlws ers naw mlynedd. Sgoriasant saith cais yn erbyn Caerloyw, ac ennill 50–12.[[ed]] Yn yr un mis y darllenodd Ian McGeechan enwau’r dynion yr oedd am fynd â hwy i Dde Affrica gyda Llewod Prydain ac Iwerddon.[[ad]]",
    "!! powell-edf",
    "## Llew Rhif 771",
    "Roedd dau enw ar bymtheg ar hugain ar restr McGeechan, ac roedd enw Andy Powell yn un ohonynt. Bu’n chwaraewr rhyngwladol ers pum mis.[[ad]] Mae gan bob dyn a chwaraeodd i’r Llewod ei rif, yn y drefn y chwaraeodd pob un gyntaf. 771 yw ei rif ef.[[li]]",
    "Y Cymro mawr Gerald Davies oedd rheolwr y daith honno. Ef a fu’n gorfod rhoi’r newydd, ar ddiwrnod y gêm gyntaf, fod Powell wedi anafu ei law wrth ymarfer ac na allai chwarae.[[tw]] Mewn bythynnod bach yn Rustenburg yr oeddent yn aros. Rhannai Powell un â Stephen Jones, maswr Cymru, ac roedd corynnod dros y nenfwd i gyd. Gorweddai’r ddau yno yn dweud wrth ei gilydd ymhle’r oedd y corynnod, heb gysgu dim.[[rn,tw]]",
    "Gwellodd ei law. Chwaraeodd yn erbyn y Golden Lions, y Cheetahs, Western Province, y Southern Kings a’r Emerging Springboks. Pum gêm oedd hynny, a dechreuodd bedair ohonynt.[[ad,li]] Roedd ei dacl ar Duane Vermeulen o Western Province yn dal i gael ei dangos bedair blynedd yn ddiweddarach.[[ft]] Y dyn o’i flaen am le yn nhîm y profion oedd Jamie Heaslip o Iwerddon, a chadwodd Heaslip y lle drwy’r tri phrawf.[[ad,li]]",
    "Ar deithiau hir âi Powell i flaen y bws a dweud jôcs. Credai fod codi calon y bechgyn yn rhan o’r gwaith.[[rn]] Bu Dai Young, a’i hyfforddai yng Nghaerdydd, ar dair o deithiau’r Llewod ei hun. Dywedodd fod Powell yn teimlo iddo fod braidd yn dawel yn y gêm neu ddwy gyntaf, ond erbyn y diwedd ei fod yn gwthio’n galed am le yn nhîm y profion. Daeth yn ôl yn well chwaraewr, meddai Young.[[ad]]",
    "Dywedodd rywbeth arall wrth gylchgrawn ar ôl y daith honno. Hoffai roi cynnig ar rygbi’r gynghrair ryw ddydd. O gofio sut y chwaraeai, credai y byddai’n ei siwtio.[[rn]]",
    "Ym mis Tachwedd chwaraeodd Cymru bedair gêm arall yng Nghaerdydd, ac roedd ef yn y tîm ar gyfer pob un. Curwyd Samoa a’r Ariannin, a cholli i Seland Newydd o saith pwynt ac i Awstralia o fwy.[[sh]] Ym mis Rhagfyr roedd yn Twickenham yn lliwiau’r Barbariaid. Hwy yw’r clwb heb faes, sy’n gwahodd tîm ynghyd o bob rhan o’r byd. Nid oedd Seland Newydd wedi colli iddynt ers un mlynedd ar bymtheg ar hugain. Sgoriodd Bryan Habana dri chais, daeth Powell ymlaen yn eilydd, ac enillodd y Barbariaid 25–18.[[ba,bb]]",
    "## Chwefror 2010",
    "Ar 13 Chwefror 2010 roedd Cymru ddeg pwynt y tu ôl i’r Alban yng Nghaerdydd, a thair munud ar ôl ar y cloc. Sgoriodd Leigh Halfpenny gais, trosodd Stephen Jones y cais, ac yna ciciodd Jones y gic gosb a ddaeth â Chymru’n gyfartal ar 24–24. Gyda symudiad olaf y gêm croesodd Shane Williams o dan y pyst. Roedd Cymru wedi ennill 31–24.[[cs]] Roedd Powell wedi chwarae ynddi. Hwn oedd ei bedwerydd cap ar ddeg.[[sh,rt]]",
    "-> person-shane-williams.html | Shane Williams, a sgoriodd y cais ar y diwedd",
    "Bu’r tîm yn dathlu’n hwyr. Cyn iddi wawrio ar y 14eg gyrrodd Powell, a fu’n yfed, fygi golff o westy’r tîm i orsaf wasanaethau ar yr M4, ac yno yr arestiwyd ef. Plediodd yn euog yn Llys Ynadon Caerdydd ar 2 Mawrth, a chafodd ddirwy o £1,000 a’i wahardd rhag gyrru am bymtheng mis. Gadawodd Cymru ef allan am weddill y Chwe Gwlad hwnnw. Ymddiheurodd yn llawn ac yn gyhoeddus. Diolchodd i’r heddlu am y ffordd y deliasant ag ef, a gofynnodd i bobl ifanc a edrychai i fyny at chwaraewyr rygbi nodi ei edifeirwch, gan nad oedd yn esgusodi yfed a gyrru mewn unrhyw ffurf.[[co,re,od]]",
    "Ac yna aeth ymlaen â chwarae rygbi.",
    "## Cwpan y Byd",
    "Yn haf 2010 aeth i Lundain, i chwarae i’r Wasps. Rob Howley oedd yr enw mawr olaf o Gymru iddynt ei arwyddo. Y cwbl a ddymunai yn awr, meddai, oedd cadw ei ben i lawr a gweithio, a dywedodd pam: roedd Cwpan y Byd y flwyddyn wedyn.[[wa]] Erbyn mis Tachwedd roedd yn ôl yng ngharfan Cymru.[[rt]] Chwaraeodd yn erbyn De Affrica a Seland Newydd y mis hwnnw, ac yn erbyn Lloegr ym mis Chwefror.[[sh]]",
    "Yn 2011 symudodd i ogledd Lloegr, i Sale.[[ba]] Y mis Gorffennaf hwnnw gadawyd ef allan o wersyll ymarfer Cymru yng Ngwlad Pwyl, ac roedd tri dyn arall o’i flaen am grys yr wythwr. Naw ar hugain oed oedd ef, ac ni fu erioed mewn Cwpan y Byd. Nid oedd wedi rhoi’r gorau i obeithio o gwbl, meddai. Pe dôi’r cyfle, byddai’n cydio ynddo â’i ddwy law.[[lt]]",
    "Daeth y cyfle yn erbyn yr Ariannin ym mis Awst. Enillodd Cymru, a phan enwyd y garfan roedd ef ynddi.[[sh,ba]]",
    "Felly aeth i Seland Newydd. Yn yr ail gêm, yn erbyn Samoa yn Hamilton, anafodd Dan Lydiate ei bigwrn wedi naw munud, a bu’n rhaid i Powell fynd ymlaen am y gêm gyfan bron. Samoa oedd ar y blaen ar yr hanner. Cymru a’i henillodd, 17–10.[[it,sh,nam]] Daeth ymlaen yn erbyn Namibia, ac enillodd Cymru 81–7, ac yn erbyn Ffiji, ac enillodd Cymru 66–0.[[sh]] Cyrhaeddwyd y rownd gynderfynol, a’i cholli i Ffrainc o un pwynt, gyda phedwar dyn ar ddeg, wedi i Sam Warburton gael ei anfon o’r cae.[[cite:sp-leigh-halfpenny-sky-2011]] Ychydig ddyddiau’n ddiweddarach cafodd un gêm arall, yn y gêm am y trydydd safle yn erbyn Awstralia yn Auckland. Collodd Cymru 21–18.[[sh]]",
    "-> person-sam-warburton.html | Sam Warburton, y capten yn Seland Newydd",
    "Ar 12 Chwefror 2012 y cafodd ei gap olaf. Yr Alban oedd hi eto, a Chaerdydd eto, ddwy flynedd namyn diwrnod ar ôl y llall. Daeth oddi ar y fainc, ac enillodd Cymru 27–13.[[sh]] Bum wythnos wedi hynny curodd yr un tîm Ffrainc, ac roedd y Gamp Lawn ganddynt.[[cite:sp-leigh-halfpenny-aljazeera-2012]] Roedd wedi chwarae dros ei wlad dair gwaith ar hugain, ac wedi bod ar yr ochr fuddugol mewn tair ar ddeg ohonynt.[[sh]]",
    "## Y Rygbi Arall",
    "Yn hanner cyntaf ei dymor olaf gyda Sale roedd wedi’i anafu. Yn yr ail hanner helpodd i’w codi o waelod y tabl. Ef oedd seren y gêm yn erbyn y Saracens yn rownd gynderfynol Cwpan LV. Roedd Andy yn chwaraewr da ac wedi bod yn gefn da i Sale, meddai Steve Diamond, cyfarwyddwr rygbi Sale.[[mm]]",
    "Yna gwnaeth yr hyn y dywedodd wrth y cylchgrawn yr hoffai ei wneud. Ym mis Ebrill 2013 arwyddodd i Wigan Warriors, i chwarae rygbi’r gynghrair, am ddwy flynedd a hanner.[[sm]] Derbyniodd lai o gyflog er mwyn mynd yno.[[wi]]",
    "Gêm arall yw hi. Tri ar ddeg sydd mewn tîm ac nid pymtheg, ac nid oedd wedi’i chwarae erioed. Gwyddai beth oedd ystyr Wigan, er hynny. Mae gan y clwb hanes cyfoethog o gysylltiadau â Chymru, meddai.[[sm]] Billy Boston o Tiger Bay oedd y mwyaf ohonynt.[[cite:sp-billy-boston-rfl-memoriam]] Yn brop y dymunai Shaun Wane, hyfforddwr Wigan, ei gael, ac ni wnaeth i’r peth swnio’n gymhleth. Rhedeg yn galed a tharo pobl oedd y cwbl a ofynnai.[[wi,mm]]",
    "-> person-billy-boston.html | Syr Billy Boston, y bachgen o Gaerdydd a ddaeth yn arwr Wigan",
    "I ddysgu’r grefft anfonwyd ef yn ôl i Gymru am ddydd Sul, i chwarae i’r South Wales Scorpions, clwb a weithiai gyda Wigan. Colli a wnaethant, ond dywedodd eu hyfforddwr ei fod yn mynd i’r cyfeiriad iawn.[[sc,wi]] Cyrhaeddodd dîm cyntaf Wigan.[[tp]]",
    "Roedd Cwpan Rygbi’r Gynghrair y Byd yn dod i Brydain yr hydref hwnnw, a Chymru i chwarae ei gêm gyntaf, yn erbyn yr Eidal, yn Stadiwm y Mileniwm. Dymunai chwarae dros ei wlad yn rygbi’r undeb ac yn rygbi’r gynghrair.[[wi,tp]] Ym mis Medi anafodd ei wddf, a bu’n rhaid iddo gael llawdriniaeth. Dyna’i diwedd hi. Gadawodd Wigan ym mis Ionawr.[[nd]] Mwynhaodd y profiad yn fawr, meddai, ac roedd yn falch iddo roi cynnig arni.[[tp]]",
    "## Adref fesul Cam",
    "Yn haf 2014 arwyddodd i Ddreigiau Casnewydd Gwent, ac roedd yn ôl lle dechreuodd. Cofiai’r dyrfa yng Nghasnewydd o’r tro cyntaf.[[nd]] Roedd ganddo’r ‘X-factor’, meddai Kingsley Jones, yr hyfforddwr.[[nd]]",
    "Flwyddyn yn ddiweddarach aeth i Ferthyr, yn ail lefel clybiau Cymru. Gwnaed ef yn gapten, ac enillasant ddyrchafiad i’r Uwch Gynghrair.[[rs]] Ym mis Hydref 2016 aeth ei ben-glin yn drech nag ef, a rhoddodd y gorau iddi. Pymtheg ar hugain oed oedd ef. Roedd gan Andy ddigon o amser i bawb, meddai Peter Morgan, y cadeirydd. Byddai colled fawr ar ei ôl, ar y cae ac oddi arno, a byddai croeso iddo yn y clwb bob amser.[[rs]]",
    "Roedd wedi chwarae i ddeg clwb yn rygbi’r undeb a dau yn rygbi’r gynghrair.[[pe]] Diolchodd iddynt i gyd, ac i bawb y chwaraeodd gyda hwy ac yn eu herbyn. Dywedodd iddo wneud cyfeillion am oes.[[sr]]",
    "Arferai ddweud na fyddai byth yn hyfforddi Aberhonddu. Ond ymgymerodd â’r gwaith yn 2017, a hyfforddai Matthew J. Watkins, a fu’n ganolwr i Gymru, wrth ei ochr.[[bo,nu]] Yn eu hail dymor sgoriodd Aberhonddu 101 o geisiau mewn pedair gêm gynghrair ar bymtheg.[[bo]] Yng ngwanwyn 2019 curasant Benallta yng Nglynebwy o 22 pwynt i 17, a rhedodd y cefnogwyr i’r cae. Ni fu’r clwb erioed mewn ffeinal genedlaethol o’r blaen. Yn awr yr oedd.[[bs]]",
    "Nid amdano ef yr oedd hyn, meddai’r hyfforddwr, ond am y bechgyn.[[bo]]",
    "Aeth pump llond bws i lawr i Gaerdydd ar 28 Ebrill, a daeth eraill o hyd i’w ffordd eu hunain. Roedd llawer ohonynt yn y crysau gwyn a wnaed ar gyfer y diwrnod.[[bt]] Yn y stadiwm fawr lle enillodd ei gap cyntaf yr oedd ffeinal y Plât Cenedlaethol. Sgoriodd Jake Crockett, y cefnwr, dri chais. Curodd Aberhonddu Bonymaen o Abertawe o 23 pwynt i 21.[[tr]]",
    "Y prynhawn wedyn daeth y dref i stop. Nid oedd bws heb do. Yn null y ffermwyr y gwneid hi, meddai’r hyfforddwr wrth bawb, ac aeth y cwpan ddwywaith o gwmpas Aberhonddu ar drelar y tu ôl i dractor. Roedd pobl ar hyd y strydoedd, a chanu yn y sgwâr. Anfonodd yr heddlu eu llongyfarchiadau.[[tr]]",
    "Mae’r clwb wedi dal i ddringo. Yn Adran 8 yr oedd pan sefydlwyd y cynghreiriau yn y 1990au. O dan arweiniad McIntosh, a ddaeth ar ôl Powell, aeth i fyny ac i fyny eto nes ei fod yn Uwch Gynghrair Cymru.[[ch]]",
    "Yn 2024 aeth Powell i hyfforddi Whitchurch, yn Swydd Amwythig, ychydig dros y ffin. Roedd wedi cwrdd â’r cadeirydd ar hap, a chynigiodd wneud y gwaith o gariad at y gêm.[[wh]] Dywedodd wrth ohebydd na fu ef ei hun erioed yn ddyn hawdd ei hyfforddi, a bod hynny’n ei helpu yn awr. Mae pawb yn wahanol, meddai, a rhaid trin pob un yn ei ffordd ei hun.[[nu]]",
    "Bachgen deg oed yn chwarae yn y canol ym Mharc de Pugh oedd ef, a chymerodd y ffordd hir oddi yno, drwy Gasnewydd a Béziers a Chaerlŷr a Llanelli, cyn i Gymru anfon amdano yn saith ar hugain. Wedi hynny daeth y Llewod, a’r Barbariaid, a Chwpan y Byd. Yna aeth adref i Aberhonddu, a daeth y clwb na fu erioed mewn ffeinal genedlaethol adref â’r cwpan.[[li,ad,ba,tr]]",
])

STORY = dict(id="andy-powell-rugby", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-llandovery-college.html", "Llandovery College", "Coleg Llanymddyfri"),
         ("person-leigh-halfpenny.html", "Leigh Halfpenny", "Leigh Halfpenny"), ("town-brecon.html", "Brecon", "Aberhonddu")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Andy Powell started at centre for Brecon at ten, and took the long road through France and England before Wales sent for him at twenty-seven. The whole of his rugby: 23 caps, the Lions of 2009, a World Cup, a season with Wigan, and the day he took Brecon to win the Plate.",
  sumCy="Yn ganolwr i Aberhonddu y dechreuodd Andy Powell yn ddeg oed, ac aeth y ffordd hir drwy Ffrainc a Lloegr cyn i Gymru anfon amdano yn saith ar hugain. Hanes ei rygbi i gyd: 23 cap, Llewod 2009, Cwpan y Byd, tymor gyda Wigan, a’r diwrnod yr enillodd Aberhonddu’r Plât.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"andy-powell-rugby": dict(cy_slug="andy-powell-rygbi", picture="c:Brecon, River Usk - geograph.org.uk - 1983133.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "The British & Irish Lions", "Andy Powell, Lion 771", "lionsrugby.com",
       "His schools, his clubs and his tour.", "Ei ysgolion, ei glybiau a’i daith.", _LI),
      (_O, "The British & Irish Lions", "Lions adds to Powell’s game", "lionsrugby.com, September 2009",
       "The road to the first cap, and the tour.", "Y ffordd i’r cap cyntaf, a’r daith.", _AD),
      (_O, "George Herringshaw", "Andy Powell, Welsh Caps 2008–12", "sporting-heroes.net",
       "Every match for Wales.", "Pob gêm dros Gymru.", _SH),
      (_O, "Barbarian FC", "Andrew Thomas Powell", "barbarianfc.co.uk",
       "His birth, his clubs and the win over New Zealand.", "Ei eni, ei glybiau a’r fuddugoliaeth dros Seland Newydd.", _BA),
      (_O, "Richard Gurner", "Andy Powell given 15 month driving ban for M4 golf buggy", "Caerphilly Observer, 2 March 2010",
       "The court and the apology.", "Y llys a’r ymddiheuriad.", _CO),
      (_O, "Brecon & Radnor Express", "Brecon RFC ready for ‘big day out’ at the Principality Stadium", "April 2019",
       "The Plate season.", "Tymor y Plât.", _BO),
    ])}
