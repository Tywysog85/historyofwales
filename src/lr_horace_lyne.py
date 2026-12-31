"""Horace Lyne of Newport (31 December 1860 to 1 May 1949), forward, fire chief and President of the Welsh Rugby Union: a long read
(story-horace-lyne-newport.html, /en/long-reads/horace-lyne-newport, /cy/erthyglau/horace-lyne-casnewydd).

Read for this page (no Wikipedia): Dictionary of Welsh Biography (Gareth W. Williams); Noonans, 8 December 2021, lot 127, his medals, with C. Hallett’s history of the
Newport Fire Brigade; F. Marshall (ed.), Football: The Rugby Union Game, 1892 (Internet Archive), with his picture, the match reports and the story of the Board;
Newport RFC’s season summaries for 1877 to 1884, its short history and its page on the Memorial Gates; Newport Past, South Wales Argus, 27 May 1896;
Raeburn Place Foundation; World Rugby; WRU, list of presidents; Dragons RFC on Rodney Parade; this site’s own cites for Gould, 1905, the Grand Slams and 1935.
Refused or not open, so left alone: Papers Past, Welsh Newspapers, Museum Wales image library, World Rugby Museum, British Listed Buildings.
Caps: DWB says six, Noonans says five; the page gives both. He became President in 1906, so he was NOT President when Wales beat New Zealand in December 1905.
DWB says that he served the Board ‘without a break’ from 1887 to 1938, but Wales was out of the Board in 1897–98 (Gould); the page gives the years only.
"""
from lrkit import PD, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("hly-")
_DW = "https://biography.wales/article/s2-LYNE-SAM-1860"
_NO = "https://www.noonans.co.uk/auctions/archive/past-catalogues/610/catalogue/411047/"
_MA = "https://archive.org/details/footballrugbyuni00marsrich"
_CL = "https://blackandambers.co.uk/519-2"
_S = "https://blackandambers.co.uk/?p="
_GA = "https://www.blackandambers.co.uk/?p=6470"
_NP = "https://newportpast.com/nfs/y90t99/y1896.htm"
_RP = "https://www.raeburnplacefoundation.org/rugby-beginnings/interactive-timeline/international-rugby-football-board-now-world-rugby-established"
_WR = "https://www.world.rugby/organisation/about-us/history"
_WU = "https://wru.wales/about-the-wru/"
_DR = "https://dragonsrfc.wales/rodneyparade-history.html"
_CLUB = ("Newport RFC (blackandambers.co.uk)", "Clwb Rygbi Casnewydd (blackandambers.co.uk)")

FIGS = {
    "hly-rodney": fig("Rodney Parade Newport 2020.jpg", "COYB01", SA4,
        "Rodney Parade, Newport, in 2020. Horace Lyne played on this side of the Usk from 1878 and was chairman of the club here for fifty-five years",
        "Rodney Parade, Casnewydd, yn 2020. Chwaraeodd Horace Lyne ar y lan hon i afon Wysg o 1878, a bu’n gadeirydd y clwb yma am bymtheng mlynedd a deugain", 1280, 960),
    "hly-team": fig("Wales team for the Original All Blacks match December 1905 - cropped.jpg", "A. and G. Taylor, Cardiff", PD,
        "The Wales team that beat New Zealand on 16 December 1905. Lyne became President of the Union in the year that followed",
        "Tîm Cymru a gurodd Seland Newydd ar 16 Rhagfyr 1905. Daeth Lyne yn Llywydd yr Undeb yn y flwyddyn a ddilynodd", 1280, 778),
}

CITES = dict([
    _src("dw", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "LYNE, HORACE SAMPSON (1860 – 1949), president of the Welsh Rugby Union, 1906–1947", "Gareth W. Williams, Dictionary of Welsh Biography", "Gareth W. Williams, Y Bywgraffiadur Cymreig",
         "His life, his rugby and his public work in Newport.", "Ei fywyd, ei rygbi a’i waith cyhoeddus yng Nghasnewydd.", _DW),
    _src("no", "Noonans, 2021", "Noonans, 2021", "Orders, Decorations, Medals and Militaria, lot 127", "Noonans Mayfair, 8 December 2021", "Noonans Mayfair, 8 Rhagfyr 2021",
         "His medals and his life, with the brigade secretary’s history of Newport Fire Brigade.", "Ei fedalau a’i fywyd, gyda hanes Brigâd Dân Casnewydd gan ei hysgrifennydd.", _NO),
    _src("ma", "Marshall, 1892", "Marshall, 1892", "Football: The Rugby Union Game", "F. Marshall (editor), London, 1892 (Internet Archive)", "F. Marshall (golygydd), Llundain, 1892 (Internet Archive)",
         "Lyne as player and legislator, the match reports, and the quarrel that made the Board.", "Lyne yn chwaraewr ac yn ddeddfwr, adroddiadau’r gemau, a’r ffrae a greodd y Bwrdd.", _MA),
    _src("cl", "Newport RFC, history", "Clwb Rygbi Casnewydd, hanes", "A Brief History of Newport RFC", *_CLUB,
         "The brewery meeting, the four unbeaten seasons and Blackheath.", "Y cyfarfod yn y bragdy, y pedwar tymor diguro a Blackheath.", _CL),
    _src("s78", "Newport RFC, 1878–79", "Clwb Rygbi Casnewydd, 1878–79", "1878/79 Season Summary", *_CLUB,
         "The season in which nobody scored against Newport.", "Y tymor na sgoriodd neb yn erbyn Casnewydd.", _S + "214"),
    _src("s79", "Newport RFC, 1879–80", "Clwb Rygbi Casnewydd, 1879–80", "1879/80 Season Summary", *_CLUB,
         "The defeat by Blackheath, and Lyne among the forwards.", "Y golled i Blackheath, a Lyne ymhlith y blaenwyr.", _S + "217"),
    _src("s80", "Newport RFC, 1880–81", "Clwb Rygbi Casnewydd, 1880–81", "1880/81 Season Summary", *_CLUB,
         "The founding of the Union and the first match for Wales.", "Sefydlu’r Undeb a gêm gyntaf Cymru.", _S + "220"),
    _src("s82", "Newport RFC, 1882–83", "Clwb Rygbi Casnewydd, 1882–83", "1882/83 Season Summary", *_CLUB,
         "The cup, the special train and young Arthur Gould.", "Y cwpan, y trên arbennig ac Arthur Gould yn ifanc.", _S + "226"),
    _src("s83", "Newport RFC, 1883–84", "Clwb Rygbi Casnewydd, 1883–84", "1883/84 Season Summary", *_CLUB,
         "Lyne’s season as captain.", "Tymor Lyne yn gapten.", _S + "229"),
    _src("ga", "Newport RFC, the gates", "Clwb Rygbi Casnewydd, y pyrth", "The Memorial Gates: Lest We Forget", *_CLUB,
         "The gates of 1923 and the 86 names.", "Pyrth 1923 a’r 86 o enwau.", _GA),
    _src("np", "South Wales Argus, 1896", "South Wales Argus, 1896", "Great Fire at Newport", "South Wales Argus, 27 May 1896, on Newport Past", "South Wales Argus, 27 Mai 1896, ar Newport Past",
         "The burning of the Victoria Theatre.", "Llosgi Theatr Victoria.", _NP),
    _src("rp", "Raeburn Place Foundation", "Raeburn Place Foundation", "1886: International Rugby Football Board established", "Raeburn Place Foundation, Edinburgh", "Raeburn Place Foundation, Caeredin",
         "The dispute of 1884 as Scotland remembers it.", "Dadl 1884 fel y cofir hi yn yr Alban.", _RP),
    _src("wr", "World Rugby", "World Rugby", "History", "World Rugby", "World Rugby",
         "The Board from 1886 to today.", "Y Bwrdd o 1886 hyd heddiw.", _WR),
    _src("wu", "Welsh Rugby Union", "Undeb Rygbi Cymru", "About the WRU: presidents", "Welsh Rugby Union", "Undeb Rygbi Cymru",
         "The list of presidents since 1881.", "Rhestr y llywyddion ers 1881.", _WU),
    _src("dr", "Dragons RFC", "Dragons RFC", "Rodney Parade: history", "Dragons RFC", "Dragons RFC",
         "The ground from 1877 to today.", "Y cae o 1877 hyd heddiw.", _DR),
])

TITLE = "Horace Lyne of Newport, Who Led Welsh Rugby for 41 Years"
TITLE_CY = "Horace Lyne o Gasnewydd, Llywydd rygbi Cymru am 41 mlynedd"

P_EN = _own([
    "Shortly before one o’clock on a May morning in 1896 the alarm went up in Newport that the Victoria Theatre was on fire. A constable ran for the brigade. When they came, with the hose-carts and the escapes and the steamer, the whole of the roof was alight, and there was so little water in the mains that the jets could not reach half the height of the building. The theatre could not be saved. The South Wales Argus gave the name of the man in charge of the firemen that night. He was Captain Horace Lyne.[[np]]",
    "He was a solicitor by day. He had been a forward, too, and had played for Wales, and he already had a seat on the board that settled the laws of rugby between the nations. He would keep it for half a century. In 1906 he became President of the Welsh Rugby Union, and he was President until 1947. Nobody else has ever held that office for so long. He was fire chief of Newport for most of those years as well.[[dw,no,ma,wu]]",
    "|| Born | Newport, 31 December 1860",
    "|| Work | Solicitor",
    "|| Newport | Played from 1878; captain 1883–84; chairman of Newport Athletic Club 1894–1949",
    "|| Wales | Forward, 1883–85",
    "|| International Board | 1887–1938",
    "|| Newport Fire Brigade | From 1884; its chief from 1886 to 1934",
    "|| President of the WRU | 1906–47",
    "|| Honours | MBE 1918; King’s Police Medal 1932; Freedom of Newport 1934",
    "|| Died | Newport, 1 May 1949, aged 88",
    "## The Mayor’s Son",
    "Horace Sampson Lyne was born in Newport on the last day of 1860. His father, Charles Lyne, had been mayor of the town four years before, and he would be mayor again in 1884. The boy was sent away to school in Plymouth and then to the Royal Naval College at Keyham. But he did not go to sea. He came home to Newport and the law, and at eighteen he was playing rugby for the town.[[dw,no]]",
    "The club was only a few years older than his football. In September 1874 some of the young men of a cricket club, and the brewer Thomas Phillips’s sons among them, had met at the Dock Road Brewery to start a football club. They meant to play the other game, with the round ball, but there was hardly anybody near to play it with, and so they took up rugby. They began on the marshes. In 1877 Lord Tredegar let them have a piece of ground on the east bank of the Usk, and that was the beginning of Rodney Parade.[[cl,dr]]",
    "!! hly-rodney",
    "## Not One Try Against Them",
    "He could not have chosen a better winter to begin. In 1878–79 Newport did not lose a match, and more than that, nobody scored against them at all, not a goal and not a try. They scored 25 goals and 50 tries themselves. Lyne is named among the ten men who played in nearly every game. One of the matches with Cardiff, on 16 December 1878, was played by electric light, the first that had been seen in Wales, and it played tricks on everyone. Charles Newman made as if to pass the ball to George Rosser, and Cardiff went tearing off after Rosser. When they looked round, Newman was leaning against the post. He had already put the ball down.[[s78]]",
    "The lesson came the next autumn. Newport had gone four seasons without being beaten, and they invited Blackheath down, the most famous club in England. Blackheath won by four goals and eight tries to nothing. It was a dreadful beating, and the club still calls it a blessing in disguise, for from that day Newport set out to learn. Lyne had played at full-back when he first came into the team, but he is among the forwards in the list for that season, and it was as a forward that he made his name.[[s79,no,cl]]",
    "The Welsh Rugby Union grew out of the same defeat, in a way. A town club had found out how good the English were, and somebody had to put a whole country together to meet them. The somebody was Newport’s own secretary, Richard Mullock. He picked the first Wales team, which was heavily beaten at Blackheath in February 1881, and the next month eleven clubs met at the Castle Hotel in Neath and made a Union of it. Newport was one of the eleven.[[cl,s80]]",
    "-> event-the-welsh-rugby-union.html | The founding of the Welsh Rugby Union",
    "## A Forward for Wales",
    "In the season of 1882–83 Lyne went into the Welsh pack himself, and he played for his country in that season and the two that followed it. The Dictionary of Welsh Biography gives him six caps, and other lists make it five.[[ma,dw,no]] He had an eye for a player too. He heard from his brother, who was at a naval college, of a Ruabon man called Charles Taylor who was wonderfully clever with his feet. Taylor was asked to turn out for a scratch Welsh side at Oxford. He got the only two tries that were scored against the University, and he was chosen for Wales at once.[[ma]] It was a good winter for Newport as well. They won the South Wales Challenge Cup at Swansea before eight thousand people, and four hundred of their own had gone down with them on a special train.[[s82]]",
    "Lyne and Taylor were both in the team that met England on 5 January 1884, at Leeds. The ground was heavy, and a book of the time says that the Welshmen seemed to like the wet. Wales lost by a goal and two tries to a goal, but they had ‘fairly put the Englishmen on their mettle’, and they were delighted with the fight that they had made of it.[[ma]] That same winter Lyne was captain of Newport. They won sixteen matches and lost two. One of the two was the final of the South Wales Challenge Cup, at Neath before five thousand people, and Llanelli beat them, although Newport had beaten Llanelli twice already that season.[[s83]] Wales met Scotland at Rodney Parade in 1884, and it was the first time that an international match had been played there.[[dr]]",
    "Seven of the fifteen for the first match of 1885, against England at Swansea, came from Newport or had learned their football there. At full-back was a lad called Arthur Gould, in the red jersey for the first time. In the pack was Horace Lyne, near the end of his playing days.[[ma]] A few weeks later he was the referee when England met Ireland.[[no]] He was married that year, and he gave up playing. He was twenty-four.[[ma]]",
    "-> person-arthur-gould.html | Arthur Gould of Newport, the first star of Welsh rugby",
    "## The Quarrel over One Try",
    "In 1884, when England played Scotland, a Scotsman knocked the ball back with his hand. An Englishman picked it up, and England scored a try. The Scots said that to knock it back was against the laws. The English said that it was not, and that in any case the Scots could not gain by breaking a law themselves. Behind the argument there was a bigger one. Who had the right to say what the laws of rugby were? England thought that it belonged to the Rugby Football Union, which was the oldest. The Scots wanted somebody neutral. Letters went back and forth, nothing was settled, and in 1885 the two countries did not play each other at all.[[ma,rp]]",
    "It was the secretary of the Irish Union who found the way out. He proposed that all the Unions should meet and talk. In February 1886 they came together in Dublin, and Scotland gave up the match on condition that there should be an International Board, with members from all four countries, to settle such things in future.[[ma]] Ireland, Scotland and Wales made the Board. England stayed outside it. When the English changed the scoring on their own in the autumn of that year, the quarrel broke out again, and for two seasons, 1888 and 1889, the other three played one another and none of them played England.[[wr,ma]]",
    "Horace Lyne was one of the men who spoke for Wales on that Board from the time when it was made, and the Dictionary of Welsh Biography calls him one of its founders.[[dw,ma]] He was twenty-six when he took his seat in 1887. England was still outside. In the end it went to two arbitrators, Lord Kingsburgh and Major Marindin. By their award of April 1890 England came in with six seats, and Wales, Scotland and Ireland had two each. International matches would be played under one code of laws. When the new Board met in Manchester that November the long quarrel was over.[[ma]]",
    "## Captain of the Brigade",
    "He had found something else to do by then. Until 1884 fires in Newport had been left to the police. That year the mayor called the townspeople together, and they voted to raise a volunteer brigade. There were twenty firemen, a captain and two lieutenants, and one of the lieutenants was Lyne. The Corporation gave them £50 and what it had in the way of appliances, which was two manual pumps, a hose reel and a lot of old leather hose, most of it in a bad state. The hydrants in the town were of several patterns, and the hose did not fit all of them. If there was a fire at night, a policeman went round the firemen’s houses to wake them. Then they had to find a horse.[[no]]",
    "The first steam engine was bought in 1885, and the next year he was made captain. He was in charge when the new fire station was opened in 1896, and when the brigade had its own horses, which were so well trained that they went to their places by themselves when the alarm was given. People in Newport were still talking about those horses many years later. In 1912 the first motor engine came, and two years after that the horses were gone. When he retired in 1934 he had been with the brigade for fifty years. The King’s Police Medal had come to him two years before, and he was made Honorary Chief Officer, so that they could go on asking his advice.[[no]]",
    "## Nine Men of Newport",
    "The good years began for Welsh rugby in 1893. Newport had gone through the whole of the season before without a defeat, playing four three-quarters, and nine of the Welsh team that beat England that January were Newport men. Wales won the Triple Crown for the first time, with Arthur Gould as captain.[[cite:sp-ag-ee-interview,sp-ag-cdl-death,sp-ag-wr]] Lyne had already sat for three years on the Match Committee of the Union, and he was one of its vice-presidents.[[ma]] In 1894 he became chairman of Newport Athletic Club, and he never gave that up as long as he lived.[[no]]",
    "Four years on the people of Wales wanted to give Gould a present, and what they gave him was the house that he lived in. The International Board said that to take it would make a professional of him. The Welsh Union would not give way, and it withdrew from the Board, the same Board that it had helped to found. Gould had his house, at a great banquet in Newport on Easter Monday 1897. Wales went back the next year.[[cite:sp-ag-echo-pres,sp-ag-cole]] So far as the Board was concerned Horace Lyne still had forty years ahead of him.[[dw]]",
    "## Forty-One Years",
    "On 16 December 1905 Wales beat the All Blacks at Cardiff by a try to nothing. New Zealand lost no other match on that tour.[[cite:g22-wru-tarw]] In 1906 Sir John Llewellyn stood down after twenty-one years as President, and Horace Lyne was put in his place.[[wu]] He was forty-five. So he took over the only team in the world that had beaten those New Zealanders. In 1908 Wales beat England, Scotland, France and Ireland in the one season and had their first Grand Slam, and they won it again in 1909 and in 1911.[[cite:g22-wru-gs]]",
    "!! hly-team",
    "-> event-the-first-grand-slam.html | The first Grand Slam, 1908",
    "-> event-wales-beat-the-all-blacks.html | The day Wales beat the All Blacks, 1905",
    "He did not do it alone. Walter Rees was with him, and between them, in the words of the Dictionary of Welsh Biography, they ‘steered the rugby affairs of Wales throughout the first half of the 20th century’.[[dw]] They had two wars to bring it through. In the first of them Newport had no Chief Constable, and Lyne was Chief Officer of the Reserve Constabulary from 1914 to 1918, with the fire brigade to look after as well. He was made an MBE for it in January 1918.[[no]]",
    "When it was over there were men missing at Rodney Parade. The club put up a pair of gates to their memory, with eighty-six names in bronze on the pillars, and Lord Tredegar unveiled them on 5 September 1923. Lyne was chairman then. They are a listed monument now, as the way in to one of the most important sporting grounds in Wales.[[ga,no]] The season that had ended that spring was a proud one. Newport had played it from end to end without losing a match.[[cl]]",
    "## The Freedom of the Town",
    "Newport gave him the freedom of the town in 1934, the year in which he left the fire brigade. Four years later, when he was seventy-seven, he took on something new. He was made Chancellor of the See of Monmouth, the lawyer of the diocese, and he sat on the Governing Body of the Church in Wales too.[[dw,no]] In December 1935, while he was President, Wales played New Zealand at Cardiff again. They were two points behind with three minutes to go, and they won it, 13–12, by a try that was scored almost in the corner.[[cite:nz26-pp1935]]",
    "-> town-newport.html | Newport, the town on the Usk",
    "He came off the International Board in 1938, fifty-one years after he had taken his seat. He was President of the Union for nine years more, through another war, and he stood down in 1947 at the age of eighty-six. Sir David Rocyn Jones followed him. After Sir David there was a new President nearly every year for a long time, and nobody has come anywhere near his forty-one.[[dw,no,wu]]",
    "Horace Lyne died in Newport on 1 May 1949. He was still chairman of the club that he had joined at eighteen.[[dw,no]] That same year New Zealand, South Africa and Australia were given their places on the Board that three small nations had set up in 1886, and today, under the name of World Rugby, it has 134 unions in it.[[wr]] It began because nobody could agree about one try. A young solicitor from Newport was there from the start to speak for Wales, and he stayed until the thing was settled, and then for nearly fifty years more, and if the bell rang for a fire he went to that as well.",
])

P_CY = _own([
    "Ychydig cyn un o’r gloch ar fore ym mis Mai 1896 codwyd y larwm yng Nghasnewydd fod Theatr Victoria ar dân. Rhedodd cwnstabl i nôl y frigâd. Pan ddaethant, â’r certi pibellau a’r ysgolion dianc a’r injan ager, roedd y to i gyd yn wenfflam, a chyn lleied o ddŵr yn y prif bibellau fel na allai’r chwistrelli gyrraedd hanner uchder yr adeilad. Ni ellid achub y theatr. Rhoddodd y South Wales Argus enw’r dyn a oedd yn gofalu am y dynion tân y noson honno. Y Capten Horace Lyne oedd ef.[[np]]",
    "Cyfreithiwr oedd ef wrth ei waith bob dydd. Bu’n flaenwr hefyd, ac wedi chwarae dros Gymru, ac roedd ganddo eisoes sedd ar y bwrdd a benderfynai ddeddfau rygbi rhwng y cenhedloedd. Cadwai hi am hanner canrif. Yn 1906 daeth yn Llywydd Undeb Rygbi Cymru, a bu’n Llywydd hyd 1947. Ni ddaliodd neb arall y swydd honno gyhyd erioed. Ef oedd pennaeth tân Casnewydd am y rhan fwyaf o’r blynyddoedd hynny hefyd.[[dw,no,ma,wu]]",
    "|| Ganed | Casnewydd, 31 Rhagfyr 1860",
    "|| Gwaith | Cyfreithiwr",
    "|| Casnewydd | Chwaraeodd o 1878; capten 1883–84; cadeirydd Clwb Athletau Casnewydd 1894–1949",
    "|| Cymru | Blaenwr, 1883–85",
    "|| Y Bwrdd Rhyngwladol | 1887–1938",
    "|| Brigâd Dân Casnewydd | O 1884; ei phennaeth o 1886 hyd 1934",
    "|| Llywydd yr Undeb | 1906–47",
    "|| Anrhydeddau | MBE 1918; Medal Heddlu’r Brenin 1932; Rhyddfraint Casnewydd 1934",
    "|| Bu farw | Casnewydd, 1 Mai 1949, yn 88 oed",
    "## Mab y maer",
    "Ganed Horace Sampson Lyne yng Nghasnewydd ar ddydd olaf 1860. Bu ei dad, Charles Lyne, yn faer y dref bedair blynedd ynghynt, a byddai’n faer eto yn 1884. Anfonwyd y bachgen i ffwrdd i’r ysgol yn Plymouth ac yna i’r Coleg Morwrol Brenhinol yn Keyham. Ond nid aeth i’r môr. Daeth adref i Gasnewydd ac at y gyfraith, ac yn ddeunaw oed roedd yn chwarae rygbi dros y dref.[[dw,no]]",
    "Ychydig flynyddoedd yn hŷn na’i rygbi ef oedd y clwb. Ym mis Medi 1874 roedd rhai o wŷr ifanc clwb criced, a meibion y bragwr Thomas Phillips yn eu plith, wedi cyfarfod ym Mragdy Dock Road i gychwyn clwb pêl-droed. Y gêm arall oedd ganddynt mewn golwg, â’r bêl gron, ond nid oedd bron neb yn agos i’w chwarae yn eu herbyn, ac felly troesant at rygbi. Ar y morfa y dechreuasant. Yn 1877 gadawodd yr Arglwydd Tredegar iddynt gael darn o dir ar lan ddwyreiniol afon Wysg, a dyna gychwyn Rodney Parade.[[cl,dr]]",
    "!! hly-rodney",
    "## Dim un cais yn eu herbyn",
    "Ni allai fod wedi dewis gwell gaeaf i ddechrau. Yn 1878–79 ni chollodd Casnewydd yr un gêm, ac yn fwy na hynny ni sgoriodd neb yn eu herbyn o gwbl, na gôl na chais. Sgoriasant 25 gôl a 50 cais eu hunain. Enwir Lyne ymhlith y deg a chwaraeodd ym mron pob gêm. Chwaraewyd un o’r gemau â Chaerdydd, ar 16 Rhagfyr 1878, dan olau trydan, y cyntaf a welwyd yng Nghymru, a chwaraeodd hwnnw driciau â phawb. Cymerodd Charles Newman arno basio’r bêl i George Rosser, a rhuthrodd Caerdydd ar ôl Rosser. Pan edrychasant yn ôl, roedd Newman yn pwyso ar y postyn. Roedd wedi rhoi’r bêl i lawr yn barod.[[s78]]",
    "Yr hydref wedyn y daeth y wers. Roedd Casnewydd wedi mynd bedwar tymor heb eu curo, a gwahoddasant Blackheath i lawr, clwb enwocaf Lloegr. Enillodd Blackheath o bedair gôl ac wyth cais i ddim. Crasfa ofnadwy oedd hi, ac mae’r clwb yn dal i’w galw’n fendith gudd, oherwydd o’r dydd hwnnw aeth Casnewydd ati i ddysgu. Yn gefnwr y chwaraeodd Lyne pan ddaeth i’r tîm gyntaf, ond ymhlith y blaenwyr y mae ar restr y tymor hwnnw, ac fel blaenwr y gwnaeth ei enw.[[s79,no,cl]]",
    "O’r un golled, mewn ffordd, y tyfodd Undeb Rygbi Cymru. Roedd clwb tref wedi darganfod mor dda oedd y Saeson, ac roedd yn rhaid i rywun roi gwlad gyfan at ei gilydd i’w hwynebu. Ysgrifennydd Casnewydd ei hun, Richard Mullock, oedd y rhywun hwnnw. Ef a ddewisodd dîm cyntaf Cymru, a gurwyd yn drwm yn Blackheath ym mis Chwefror 1881, a’r mis wedyn cyfarfu un clwb ar ddeg yng Ngwesty’r Castell yng Nghastell-nedd a gwneud Undeb ohoni. Roedd Casnewydd yn un o’r un ar ddeg.[[cl,s80]]",
    "-> event-the-welsh-rugby-union.html | Sefydlu Undeb Rygbi Cymru",
    "## Blaenwr dros Gymru",
    "Yn nhymor 1882–83 aeth Lyne ei hun i bac Cymru, a chwaraeodd dros ei wlad y tymor hwnnw a’r ddau a’i dilynodd. Chwe chap a rydd y Bywgraffiadur Cymreig iddo, a phump sydd ar restrau eraill.[[ma,dw,no]] Roedd ganddo lygad am chwaraewr hefyd. Clywodd gan ei frawd, a oedd mewn coleg morwrol, am ddyn o Riwabon o’r enw Charles Taylor a oedd yn rhyfeddol o fedrus â’i draed. Gofynnwyd i Taylor chwarae i dîm Cymreig a gasglwyd ynghyd i fynd i Rydychen. Ef a gafodd yr unig ddau gais a sgoriwyd yn erbyn y Brifysgol, a dewiswyd ef dros Gymru ar unwaith.[[ma]] Bu’n aeaf da i Gasnewydd hefyd. Enillasant Gwpan Her De Cymru yn Abertawe o flaen wyth mil o bobl, ac roedd pedwar cant o’u pobl eu hunain wedi mynd i lawr gyda hwy ar drên arbennig.[[s82]]",
    "Roedd Lyne a Taylor ill dau yn y tîm a gyfarfu â Lloegr ar 5 Ionawr 1884, yn Leeds. Roedd y tir yn drwm, a dywed llyfr o’r cyfnod fod y Cymry i’w gweld yn hoffi’r gwlyb. Collodd Cymru o gôl a dau gais i gôl, ond roeddent wedi gwneud i’r Saeson ymdrechu o ddifrif, ac roeddent wrth eu bodd â’r frwydr a roesant.[[ma]] Yr un gaeaf Lyne oedd capten Casnewydd. Enillasant un gêm ar bymtheg a cholli dwy. Un o’r ddwy oedd rownd derfynol Cwpan Her De Cymru, yng Nghastell-nedd o flaen pum mil o bobl, a Llanelli a’u curodd, er i Gasnewydd guro Llanelli ddwywaith eisoes y tymor hwnnw.[[s83]] Cyfarfu Cymru â’r Alban ar Rodney Parade yn 1884, a dyna’r tro cyntaf i gêm ryngwladol gael ei chwarae yno.[[dr]]",
    "Roedd saith o’r pymtheg ar gyfer gêm gyntaf 1885, yn erbyn Lloegr yn Abertawe, yn dod o Gasnewydd neu wedi dysgu eu rygbi yno. Yn gefnwr roedd llanc o’r enw Arthur Gould, yn y crys coch am y tro cyntaf. Yn y pac roedd Horace Lyne, yn agos at ddiwedd ei ddyddiau chwarae.[[ma]] Ychydig wythnosau wedyn ef oedd y dyfarnwr pan gyfarfu Lloegr ag Iwerddon.[[no]] Priododd y flwyddyn honno, a rhoddodd y gorau i chwarae. Pedair ar hugain oed oedd ef.[[ma]]",
    "-> person-arthur-gould.html | Arthur Gould o Gasnewydd, seren gyntaf rygbi Cymru",
    "## Y ffrae am un cais",
    "Yn 1884, pan chwaraeodd Lloegr yr Alban, trawodd un o’r Albanwyr y bêl yn ôl â’i law. Cododd Sais hi, a sgoriodd Lloegr gais. Dywedodd yr Albanwyr fod taro’r bêl yn ôl yn erbyn y deddfau. Dywedodd y Saeson nad oedd, ac na allai’r Albanwyr beth bynnag elwa o dorri deddf eu hunain. Y tu ôl i’r ddadl roedd un fwy. Pwy oedd â’r hawl i ddweud beth oedd deddfau rygbi? Barnai Lloegr mai i Undeb Rygbi Lloegr y perthynai, am mai hwnnw oedd yr hynaf. Roedd ar yr Albanwyr eisiau rhywun niwtral. Aeth llythyrau yn ôl ac ymlaen, ni setlwyd dim, ac yn 1885 ni chwaraeodd y ddwy wlad ei gilydd o gwbl.[[ma,rp]]",
    "Ysgrifennydd Undeb Iwerddon a gafodd hyd i’r ffordd allan. Cynigiodd fod yr Undebau i gyd yn cyfarfod i siarad. Ym mis Chwefror 1886 daethant ynghyd yn Nulyn, ac ildiodd yr Alban y gêm ar yr amod y byddai Bwrdd Rhyngwladol, ag aelodau o’r pedair gwlad, i setlo pethau o’r fath o hynny ymlaen.[[ma]] Iwerddon, yr Alban a Chymru a wnaeth y Bwrdd. Arhosodd Lloegr y tu allan iddo. Pan newidiodd y Saeson y sgorio ar eu pen eu hunain yn hydref y flwyddyn honno, torrodd y ffrae allan eto, ac am ddau dymor, 1888 ac 1889, chwaraeodd y tair arall ei gilydd ac ni chwaraeodd yr un ohonynt Loegr.[[wr,ma]]",
    "Roedd Horace Lyne yn un o’r dynion a siaradai dros Gymru ar y Bwrdd hwnnw o adeg ei greu, a geilw’r Bywgraffiadur Cymreig ef yn un o’i sylfaenwyr.[[dw,ma]] Chwech ar hugain oed oedd ef pan gymerodd ei sedd yn 1887. Roedd Lloegr y tu allan o hyd. Yn y diwedd aeth y mater at ddau gymrodeddwr, yr Arglwydd Kingsburgh a’r Uwch-gapten Marindin. Yn ôl eu dyfarniad yn Ebrill 1890 daeth Lloegr i mewn â chwe sedd, ac roedd gan Gymru, yr Alban ac Iwerddon ddwy yr un. Dan un casgliad o ddeddfau y chwaraeid gemau rhyngwladol. Pan gyfarfu’r Bwrdd newydd ym Manceinion y mis Tachwedd hwnnw roedd y ffrae hir ar ben.[[ma]]",
    "## Capten y frigâd",
    "Roedd wedi cael rhywbeth arall i’w wneud erbyn hynny. Hyd 1884 yr heddlu a ofalai am danau yng Nghasnewydd. Y flwyddyn honno galwodd y maer bobl y dref ynghyd, a phleidleisiasant dros godi brigâd o wirfoddolwyr. Roedd ugain o ddynion tân, capten a dau is-gapten, a Lyne oedd un o’r is-gapteiniaid. Rhoddodd y Gorfforaeth £50 iddynt a hynny o offer a oedd ganddi, sef dau bwmp llaw, rîl bibell a llawer o hen bibellau lledr, y rhan fwyaf mewn cyflwr gwael. Roedd sawl patrwm o hydrant yn y dref, ac nid oedd y bibell yn ffitio pob un. Os oedd tân yn y nos, âi plismon o gwmpas tai’r dynion tân i’w deffro. Yna roedd yn rhaid iddynt gael gafael ar geffyl.[[no]]",
    "Prynwyd yr injan ager gyntaf yn 1885, a’r flwyddyn wedyn gwnaed ef yn gapten. Ef oedd â gofal pan ddaeth gorsaf dân newydd 1896, a phan ddaeth ceffylau’r frigâd ei hun, a oedd wedi’u hyfforddi mor dda fel yr aent i’w lle ohonynt eu hunain pan ganai’r larwm. Roedd pobl Casnewydd yn dal i sôn am y ceffylau hynny flynyddoedd lawer wedyn. Yn 1912 daeth yr injan fodur gyntaf, a dwy flynedd ar ôl hynny roedd y ceffylau wedi mynd. Pan ymddeolodd yn 1934 roedd wedi bod gyda’r frigâd am hanner can mlynedd. Roedd Medal Heddlu’r Brenin wedi dod iddo ddwy flynedd ynghynt, a gwnaed ef yn Brif Swyddog Mygedol, fel y gallent ddal i ofyn ei gyngor.[[no]]",
    "## Naw o Gasnewydd",
    "Yn 1893 y dechreuodd y blynyddoedd da i rygbi Cymru. Roedd Casnewydd wedi mynd drwy’r tymor cynt ar ei hyd heb golli, gan chwarae pedwar trichwarter, a gwŷr Casnewydd oedd naw o’r tîm Cymru a gurodd Loegr y mis Ionawr hwnnw. Enillodd Cymru’r Goron Driphlyg am y tro cyntaf, ag Arthur Gould yn gapten.[[cite:sp-ag-ee-interview,sp-ag-cdl-death,sp-ag-wr]] Roedd Lyne eisoes wedi eistedd am dair blynedd ar Bwyllgor Gemau’r Undeb, ac roedd yn un o’i is-lywyddion.[[ma]] Yn 1894 daeth yn gadeirydd Clwb Athletau Casnewydd, ac ni roddodd y gorau i hynny tra bu byw.[[no]]",
    "Ymhen pedair blynedd roedd ar bobl Cymru eisiau rhoi anrheg i Gould, a’r hyn a roesant iddo oedd y tŷ yr oedd yn byw ynddo. Dywedodd y Bwrdd Rhyngwladol y byddai ei dderbyn yn ei wneud yn chwaraewr proffesiynol. Ni fynnai Undeb Cymru ildio, a thynnodd allan o’r Bwrdd, yr union Fwrdd yr oedd wedi helpu i’w sefydlu. Cafodd Gould ei dŷ, mewn gwledd fawr yng Nghasnewydd ar Lun y Pasg 1897. Aeth Cymru yn ôl y flwyddyn wedyn.[[cite:sp-ag-echo-pres,sp-ag-cole]] O ran y Bwrdd roedd gan Horace Lyne ddeugain mlynedd o’i flaen o hyd.[[dw]]",
    "## Un mlynedd a deugain",
    "Ar 16 Rhagfyr 1905 curodd Cymru’r Crysau Duon yng Nghaerdydd o gais i ddim. Ni chollodd Seland Newydd yr un gêm arall ar y daith honno.[[cite:g22-wru-tarw]] Yn 1906 rhoddodd Syr John Llewellyn y gorau iddi wedi un mlynedd ar hugain yn Llywydd, a rhoddwyd Horace Lyne yn ei le.[[wu]] Pump a deugain oed oedd ef. Felly cafodd dan ei ofal yr unig dîm yn y byd a oedd wedi curo’r Selandwyr Newydd hynny. Yn 1908 curodd Cymru Loegr, yr Alban, Ffrainc ac Iwerddon yn yr un tymor a chael eu Camp Lawn gyntaf, ac enillasant hi eto yn 1909 ac yn 1911.[[cite:g22-wru-gs]]",
    "!! hly-team",
    "-> event-the-first-grand-slam.html | Y Gamp Lawn gyntaf, 1908",
    "-> event-wales-beat-the-all-blacks.html | Y diwrnod y curodd Cymru’r Crysau Duon, 1905",
    "Nid ar ei ben ei hun y gwnaeth hynny. Roedd Walter Rees gydag ef, a rhyngddynt, medd y Bywgraffiadur Cymreig, llywiodd y ddau faterion rygbi Cymru drwy gydol hanner cyntaf yr ugeinfed ganrif.[[dw]] Roedd ganddynt ddau ryfel i ddod â’r gêm drwyddynt. Yn y cyntaf nid oedd gan Gasnewydd Brif Gwnstabl, a Lyne oedd Prif Swyddog yr Heddlu Wrth Gefn o 1914 hyd 1918, a’r frigâd dân i ofalu amdani hefyd. Gwnaed ef yn MBE am hynny ym mis Ionawr 1918.[[no]]",
    "Pan oedd y rhyfel ar ben roedd dynion ar goll o Rodney Parade. Cododd y clwb bâr o byrth er cof amdanynt, â chwech a phedwar ugain o enwau mewn efydd ar y pileri, a dadorchuddiodd yr Arglwydd Tredegar hwy ar 5 Medi 1923. Lyne oedd y cadeirydd bryd hynny. Maent yn gofeb restredig erbyn hyn, yn fynedfa i un o feysydd chwarae pwysicaf Cymru.[[ga,no]] Roedd y tymor a ddaethai i ben y gwanwyn hwnnw yn un balch. Roedd Casnewydd wedi’i chwarae o’r dechrau i’r diwedd heb golli gêm.[[cl]]",
    "## Rhyddfraint y dref",
    "Rhoddodd Casnewydd ryddfraint y dref iddo yn 1934, y flwyddyn y gadawodd y frigâd dân. Bedair blynedd wedyn, ac yntau’n ddwy ar bymtheg a thrigain, ymgymerodd â rhywbeth newydd. Gwnaed ef yn Ganghellor Esgobaeth Mynwy, sef cyfreithiwr yr esgobaeth, ac eisteddai ar Gorff Llywodraethol yr Eglwys yng Nghymru hefyd.[[dw,no]] Ym mis Rhagfyr 1935, ac yntau’n Llywydd, chwaraeodd Cymru Seland Newydd yng Nghaerdydd eto. Roeddent ddau bwynt ar ei hôl hi â thri munud i fynd, ac enillasant, 13–12, â chais a sgoriwyd bron yn y gornel.[[cite:nz26-pp1935]]",
    "-> town-newport.html | Casnewydd, y dref ar afon Wysg",
    "Daeth oddi ar y Bwrdd Rhyngwladol yn 1938, un mlynedd ar ddeg a deugain wedi iddo gymryd ei sedd. Bu’n Llywydd yr Undeb am naw mlynedd arall, drwy ryfel arall, ac ymddeolodd yn 1947 yn chwech a phedwar ugain oed. Syr David Rocyn Jones a’i dilynodd. Ar ôl Syr David bu Llywydd newydd bron bob blwyddyn am amser maith, ac nid oes neb wedi dod yn agos at ei un mlynedd a deugain ef.[[dw,no,wu]]",
    "Bu farw Horace Lyne yng Nghasnewydd ar 1 Mai 1949. Roedd yn dal yn gadeirydd y clwb yr ymunodd ag ef yn ddeunaw oed.[[dw,no]] Yr un flwyddyn cafodd Seland Newydd, De Affrica ac Awstralia eu lle ar y Bwrdd a sefydlwyd gan dair cenedl fach yn 1886, a heddiw, dan yr enw World Rugby, mae 134 o undebau ynddo.[[wr]] Dechreuodd am na allai neb gytuno am un cais. Roedd cyfreithiwr ifanc o Gasnewydd yno o’r cychwyn i siarad dros Gymru, ac arhosodd nes setlo’r peth, ac yna am yn agos i hanner can mlynedd arall, ac os canai’r gloch am dân âi at hwnnw hefyd.",
])

STORY = dict(id="horace-lyne-newport", era="modern", art="book", mins=11, figs=FIGS, people=["arthur-gould"], places=[],
  links=[("event-the-welsh-rugby-union.html", "The Welsh Rugby Union", "Undeb Rygbi Cymru"), ("person-arthur-gould.html", "Arthur Gould of Newport", "Arthur Gould o Gasnewydd"),
         ("event-the-first-grand-slam.html", "The first Grand Slam", "Y Gamp Lawn gyntaf"), ("town-newport.html", "Newport", "Casnewydd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Horace Lyne of Newport played for Wales in the 1880s, spoke for Wales on the International Board for half a century and was President of the Welsh Rugby Union from 1906 to 1947. He was captain of the town’s fire brigade as well.",
  sumCy="Chwaraeodd Horace Lyne o Gasnewydd dros Gymru yn y 1880au, siaradodd dros Gymru ar y Bwrdd Rhyngwladol am hanner canrif a bu’n Llywydd Undeb Rygbi Cymru o 1906 hyd 1947. Ef oedd capten brigâd dân y dref hefyd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"horace-lyne-newport": dict(cy_slug="horace-lyne-casnewydd", picture="c:Rodney Parade Newport 2020.jpg",
    related=[], subjects=["modern"], dwb=["s2-LYNE-SAM-1860"],
    refs=[
      (_W, "Gareth W. Williams", "LYNE, HORACE SAMPSON (1860 – 1949)", "Dictionary of Welsh Biography",
       "His life in brief, by the historian of the Union.", "Ei fywyd yn gryno, gan hanesydd yr Undeb.", _DW),
      (_B, "F. Marshall (editor)", "Football: The Rugby Union Game", "London, 1892",
       "Has his picture, and the story of the Board as it was happening. Free to read.", "Mae’n cynnwys ei lun, a hanes y Bwrdd fel yr oedd yn digwydd. Am ddim i’w ddarllen.", _MA),
      (_W, "Noonans Mayfair", "The medals of Horace Sampson Lyne", "8 December 2021, lot 127",
       "Has a history of Newport Fire Brigade by its secretary.", "Mae’n cynnwys hanes Brigâd Dân Casnewydd gan ei hysgrifennydd.", _NO),
      (_W, "Newport RFC", "1883/84 Season Summary", "blackandambers.co.uk",
       "His season as captain.", "Ei dymor yn gapten.", _S + "229"),
      (_W, "World Rugby", "History", "Dublin",
       "The Board that he helped to found.", "Y Bwrdd y bu’n helpu i’w sefydlu.", _WR),
      (_W, "Welsh Rugby Union", "About the WRU", "Cardiff",
       "The list of presidents.", "Rhestr y llywyddion.", _WU),
    ])}
