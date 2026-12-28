"""John Graham Chambers of Llanelli, who wrote the Queensberry Rules of boxing: a long read (story-john-graham-chambers.html,
/en/long-reads/john-graham-chambers, /cy/erthyglau/john-graham-chambers-rheolau-bocsio). For 12 February, his birthday.

Read for this page (no Wikipedia): Dictionary of National Biography, vol. 10 (1887); Dictionary of Welsh Biography on the Chambers family;
Montague Shearman, Athletics and Football (Badminton Library, 1887); W. B. Woodgate, Boating (Badminton Library, 1888); Treherne and Goldie,
Record of the University Boat Race (new edition, 1884); Arthur Mee, Llanelly Parish Church (1888); Encyclopaedia Britannica, 1911, Pugilism and Webb;
World Boxing Association; British Boxing News; Royal Museums Greenwich on Webb; Llanelly House; Cadw.
Refused, so left alone: Sporting Landmarks, Llanelli Community Heritage, Welsh Newspapers Online, National Library archives, Papers Past,
British Newspaper Archive blog, Coflein.
Sources differ: the rules are put at 1863, 1865 or 1867: the page says published in 1867. British Boxing News puts the first championships of
1867 at Lillie Bridge, which the club opened in 1869 (DNB, Shearman): the page gives no place. Britannica has half a minute between rounds, the
WBA and British Boxing News one minute: the page says one. The DNB says he died aged 39; from its own dates he was 40. Hafod was bought in 1853
(Dictionary of Welsh Biography) or after the sale of October 1855 (Early Tourists in Wales): the page says the 1850s.
"""
from lrkit import PD, CC0, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("jg-")
_DNB = "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Chambers,_John_Graham"
_DWB = "https://biography.wales/article/s-CHAM-WIL-1774"
_SH = "https://archive.org/details/athleticsfootbal00shea"
_WO = "https://archive.org/details/boating02woodgoog"
_REC = "https://archive.org/details/recorduniversit00goldgoog"
_LPC = "https://archive.org/details/llanellyparishch00meea"
_EB = "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Pugilism"
_EBW = "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Webb,_Matthew"
_WBA = "https://wbaboxing.com/boxing-news/160-years-of-the-queensberry-rules"
_BBN = "https://britishboxingnews.co.uk/blogs/the-birth-of-modern-boxing"
_RMG = "https://www.rmg.co.uk/stories/ocean/library-archive/captain-matthew-webb-1848-1883-first-person-swim-channel"
_LH = "https://www.llanelly-house.org.uk/history"

FIGS = {
    "chambers-hafod": fig("Hafod House (1131119).jpg", "J. C. Stadler after John Smith", CC0,
        "Hafod, near Cwmystwyth, in 1809, in an aquatint by J. C. Stadler. John Graham Chambers’s father bought the estate in the 1850s",
        "Yr Hafod, ger Cwmystwyth, yn 1809, mewn acwatint gan J. C. Stadler. Prynodd tad John Graham Chambers yr ystad yn y 1850au", 1280, 868),
    "chambers-welsh": fig("Freddie Welsh 1914.png", "Unknown photographer", PD,
        "Freddie Welsh of Pontypridd, on the left, in a newspaper of 1914, the year he became lightweight champion of the world",
        "Freddie Welsh o Bontypridd, ar y chwith, mewn papur newydd yn 1914, y flwyddyn y daeth yn bencampwr pwysau ysgafn y byd", 612, 780),
}

CITES = dict([
    _src("dnb", "Dictionary of National Biography, 1887", "Dictionary of National Biography, 1887", "Chambers, John Graham (1843–1883), athlete and editor", "George Clement Boase, Dictionary of National Biography, vol. 10, 1887", "George Clement Boase, Dictionary of National Biography, cyf. 10, 1887",
         "His life, written four years after he died: Eton, Cambridge, the walking, the clubs, Webb, the newspaper and the funeral.", "Ei fywyd, a ysgrifennwyd bedair blynedd ar ôl ei farw: Eton, Caergrawnt, y cerdded, y clybiau, Webb, y papur newydd a’r angladd.", _DNB),
    _src("dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "CHAMBERS, WILLIAM (1774–1855), industrialist and public figure, and his family", "David Williams, Dictionary of Welsh Biography, 1959", "David Williams, Y Bywgraffiadur Cymreig",
         "The grandfather, the father and the son: the Stepney estate, the pottery, Mynydd Sylen, Hafod and the rowing blue.", "Y taid, y tad a’r mab: ystad y Stepneys, y crochendy, Mynydd Sylen, yr Hafod a’r glas rhwyfo.", _DWB),
    _src("sh", "Shearman, Athletics and Football, 1887", "Shearman, Athletics and Football, 1887", "Athletics and Football", "Montague Shearman, The Badminton Library, London, 1887, with an introduction by Sir Richard Webster", "Montague Shearman, The Badminton Library, Llundain, 1887, gyda rhagair gan Syr Richard Webster",
         "The first walking championship, the Amateur Athletic Club and the meeting at Oxford in 1880.", "Y bencampwriaeth gerdded gyntaf, yr Amateur Athletic Club a’r cyfarfod yn Rhydychen yn 1880.", _SH),
    _src("wo", "Woodgate, Boating", "Woodgate, Boating", "Boating", "W. B. Woodgate, The Badminton Library, London", "W. B. Woodgate, The Badminton Library, Llundain",
         "The Thames regattas, the new laws of boat-racing and the Cambridge sculls.", "Regatas Tafwys, deddfau newydd rasio cychod a sgwlio Caergrawnt.", _WO),
    _src("rec", "Record of the University Boat Race, 1884", "Record of the University Boat Race, 1884", "Record of the University Boat Race, 1829–1883", "G. G. T. Treherne and J. H. D. Goldie, London, 1884", "G. G. T. Treherne a J. H. D. Goldie, Llundain, 1884",
         "The races of 1862 and 1863, the four Cambridge wins, the sliding seats, and the two flags on his coffin.", "Rasys 1862 a 1863, pedair buddugoliaeth Caergrawnt, y seddau llithro, a’r ddwy faner ar ei arch.", _REC),
    _src("lpc", "Llanelly Parish Church, 1888", "Llanelly Parish Church, 1888", "Llanelly Parish Church: its history and records", "Arthur Mee, Llanelly, 1888", "Arthur Mee, Llanelli, 1888",
         "The dinner in the hall of Llanelly House, and the family in the registers.", "Y cinio yn neuadd Plas Llanelli, a’r teulu yn y cofrestri.", _LPC),
    _src("eb", "Encyclopaedia Britannica, 1911", "Encyclopaedia Britannica, 1911", "Pugilism", "Encyclopaedia Britannica, 11th edition, 1911", "Encyclopaedia Britannica, 11eg argraffiad, 1911",
         "The club of 1866, the rules, and the cups of 1867.", "Clwb 1866, y rheolau, a chwpanau 1867.", _EB),
    _src("ebw", "Encyclopaedia Britannica, 1911, Webb", "Encyclopaedia Britannica, 1911, Webb", "Webb, Matthew", "Encyclopaedia Britannica, 11th edition, 1911", "Encyclopaedia Britannica, 11eg argraffiad, 1911",
         "The swims of 1875.", "Nofiadau 1875.", _EBW),
    _src("wba", "World Boxing Association, 2025", "World Boxing Association, 2025", "160 Years of the Queensberry Rules: The Code That Shaped Boxing History", "World Boxing Association, 24 April 2025", "World Boxing Association, 24 Ebrill 2025",
         "The twelve rules, the five that are still in use, and Chambers as their author.", "Y deuddeg rheol, y pump sy’n dal mewn grym, a Chambers yn awdur arnynt.", _WBA),
    _src("bbn", "British Boxing News", "British Boxing News", "The birth of modern boxing", "British Boxing News", "British Boxing News",
         "The rules of 1867, the first championships, and the fight of 1892.", "Rheolau 1867, y pencampwriaethau cyntaf, a gornest 1892.", _BBN),
    _src("rmg", "Royal Museums Greenwich, 2020", "Royal Museums Greenwich, 2020", "Captain Matthew Webb (1848–1883): the first person to swim the Channel", "Stawell Heard, Royal Museums Greenwich, 2020", "Stawell Heard, Royal Museums Greenwich, 2020",
         "The swim hour by hour, from the ale to the sands of Calais.", "Y nofiad awr wrth awr, o’r cwrw i draeth Calais.", _RMG),
    _src("lh", "Llanelly House", "Plas Llanelli", "Our History", "Llanelly House Heritage Trust", "Ymddiriedolaeth Treftadaeth Plas Llanelli",
         "The house of 1714, and its restoration.", "Tŷ 1714, a’i adfer.", _LH),
])

TITLE = "The Llanelli Man Who Wrote Boxing’s Queensberry Rules"
TITLE_CY = "Y Gŵr o Lanelli a Luniodd Reolau Queensberry"

P_EN = _own([
    "A boxer goes down. The other man walks away to a corner, and the referee begins to count. If the boxer is up before ten, they box on. The round lasts three minutes, and after it there is a minute’s rest.[[wba]]",
    "Everybody knows that much, even people who have never watched a fight. They may know as well that it comes from the Queensberry Rules. But the Marquess of Queensberry only lent his name to them. The man who wrote them was born in Llanelli, and he was John Graham Chambers.[[wba,bbn]]",
    "Boxing was only a corner of what he did. He was a champion walker and he rowed for Cambridge. He started a club that gave athletics its first championships, he helped the first man ever to swim the Channel, and he edited a weekly paper. He was forty when he died.[[dnb,sh]]",
    "|| Born | Llanelli, 12 February 1843",
    "|| Parents | William Chambers of Llanelly House, and Joanna Trant Payne",
    "|| Educated | France, Eton, and Trinity College, Cambridge",
    "|| Rowed | For Cambridge in the Boat Races of 1862 and 1863",
    "|| Champion | Seven miles walk, 1866, in 59 minutes 32 seconds",
    "|| Best known for | The Queensberry Rules of boxing, published in 1867",
    "|| Died | London, 4 March 1883, aged 40",
    "## Llanelly House",
    "Llanelly House stands beside the parish church. It was built in 1714 for Sir Thomas Stepney, with seven stone urns along the roof, and it is one of the finest town houses of its age in Wales.[[cite:u0712b-cadw-llanellyhouse]][[dwb]]",
    "The Stepneys left it, and it stood deserted for sixty years.[[dwb]] Then came one of the strangest wills in the history of Carmarthenshire. Sir John Stepney passed over his own brother, and left the estate to six men who were no relations of his, one after another. One after another the others died. In 1824 everything came to William Chambers, a gentleman from Kent.[[dwb]]",
    "He moved in, and he and his son, who was William Chambers too, set about the town. They spent £10,000 on founding the South Wales Pottery.[[dwb]] When the parish church had been repaired and was opened again, the bishop and the clergy sat down to dinner in the ‘ancient wainscoted hall’ of Llanelly House, as the guests of the younger William’s wife.[[lpc]]",
    "She was Joanna Trant Payne, the daughter of a captain in the Royal Navy. They had married in 1835.[[dnb,dwb]] They lost a baby son, Patrick, in 1842.[[lpc]] John Graham was born on 12 February 1843.[[dnb,dwb]]",
    "## The Summer of Rebecca",
    "He was six months old when Rebecca came to Llanelli. All over west Wales that year the country people were breaking the tollgates that took their pennies. On 25 August 1843 more than three thousand people climbed Mynydd Sylen, above the town, to draw up a petition to the Queen. They chose a chairman, and it was the baby’s father.[[cite:v23d7-evans-sylen]][[dwb]]",
    "William Chambers the younger was a magistrate, and he was also a reformer, one of the founders of the Llanelly Reform Society.[[dwb]] He stood with the people over the tolls. He would not stand with them over breaking the law. Twelve nights later he was out with the soldiers when the gates at Pontarddulais were attacked, and he helped to take the leaders. The rioters made him suffer for it afterwards.[[dwb]]",
    "-> story-rebecca-riots.html | The Rebecca Riots, gate by gate",
    "He went on working for the town. When Llanelli got its first Board of Health in 1850, in place of the few burgesses who had run things to suit themselves, he was the first chairman.[[dwb]] And in the 1850s he bought one of the most beautiful estates in Wales. It was Hafod, in the hills of Cardiganshire, where Thomas Johnes had planted his forests.[[dwb]][[cite:hfd-et-chron]]",
    "!! chambers-hafod",
    "-> story-hafod-uchtryd.html | Hafod, the paradise that Thomas Johnes made",
    "So John Graham Chambers was a boy of two great houses. He was sent to school in France, and then, in 1856, to Eton.[[dnb]]",
    "## Oar and Foot",
    "At Eton he was hardly ever still, on the water or off it.[[dnb]] In 1861 he went up to Trinity College, Cambridge. He was one of the best oarsmen and scullers of his day, and he was the best walker in the university.[[dnb,sh]]",
    "Walking was a sport then, and a hard one. One foot had to be on the ground all the time, and there were judges to see that nobody broke into a run.[[sh]]",
    "He was picked for the Boat Race in his first year. It was not a good time to row for Cambridge. In April 1862 the steamers crowded up behind the boats, and their wash dragged at the Cambridge crew, and Oxford won by half a minute. He rowed again in 1863, and Oxford won again.[[rec]] But that year the Colquhoun Sculls were his, the prize for the best single sculler in Cambridge.[[dnb,wo]] They made him president of the boat club.[[dwb]]",
    "He took his degree in 1865 and came home to bad news. His father was in trouble over money.[[dnb]] The old man at Llanelly House had died in 1855, and the Stepney heirs had gone to law for the estate and won it back.[[dwb]] Hafod went too in the end.[[dwb]][[cite:hfd-et-chron]] There was no fortune waiting for John Graham Chambers. He went to London to earn his living with a pen.[[dnb]]",
    "## Seven Miles within the Hour",
    "He was twenty-two, and he wrote about the things that he knew, for the Standard and other papers.[[dnb]] And he looked about him at the state of sport.",
    "Running and walking for money was an old trade, and it had a bad name. Races were sold, and everybody knew it.[[sh]] Some young men from the universities wanted a ground of their own and a competition that was straight. At the beginning of 1866 they formed the Amateur Athletic Club, and Chambers was the founder.[[dnb,sh]]",
    "That spring they held a championship meeting, the first of a long line.[[sh]] There was a walking race of seven miles. The founder entered it himself. He was round in 59 minutes and 32 seconds, and that made him the first walking champion of all.[[dnb,sh]]",
    "He tried again in 1867. He was well behind for five miles, and then he began to gain. With half a mile left he caught the two in front. ‘The shouts were tremendous,’ said the reporter. Chambers and T. H. Farnworth came up the straight neck and neck, and Farnworth had it by a foot. People who were there said that by then neither of them was walking at all, and that the prize should have gone to the third man.[[sh]]",
    "In 1869 the club opened its own ground at Lillie Bridge in west London, with a track of cinders, and it became the home of athletics in Britain.[[dnb,sh]]",
    "It was not open to everybody. The club was for ‘gentlemen amateurs’. A man who worked with his hands was shut out of the championships, even if he had never run for a penny. The runners of the north of England would not have it, and that quarrel went on for years.[[sh]]",
    "## Twelve Rules",
    "Boxing had a worse name still. Men fought with bare fists, under the old rules of the London prize ring, until one of them could not go on. As late as 1889 John L. Sullivan and Jake Kilrain fought seventy-five rounds like that, for more than two hours.[[wba]]",
    "Chambers sat down and wrote something different. It came to twelve rules, and there is not much more in them than would fill a page.[[wba]]",
    "They were to box in a ring twenty-four feet across. There was to be no wrestling and no hugging. A round was to be three minutes, with a minute between. A man who went down had ten seconds to get up again without help, and the other man had to go back to his corner until he did. If he could not do it, he had lost. A man hanging helpless on the ropes, with his feet off the ground, counted as down. So did a man on one knee, and nobody was to hit him while he was there. No one but the boxers was allowed in the ring while they were boxing.[[wba]]",
    "And they were to wear gloves. They had to be gloves of a fair size, and new, and of the best quality.[[wba]]",
    "It changed what a fight was. Under the old rules strength and stubbornness could do it. With the wrestling gone, and a rest after every round, a man could move and think and box.[[bbn]] It was still a hard and dangerous sport, but there was a clock on it now, and a hand held up to stop it.",
    "## The Name on the Rules",
    "The rules came out in 1867 under the patronage of John Sholto Douglas, ninth Marquess of Queensberry, a Scottish nobleman who backed the new way of boxing.[[bbn]] He gave cups that year for the amateur championships, one for each of the weights.[[eb]] So people called them after him, and they have done it ever since.",
    "The man from Llanelli was given little of the credit. When the Dictionary of National Biography printed his life in 1887, it had room for billiards and for bicycles, and it did not say a word about boxing.[[dnb]] The Encyclopaedia Britannica did remember him in 1911, and got his name wrong. It called him John C. Chambers.[[eb]]",
    "It took the fighting men a long time to come round. But in 1892 James J. Corbett beat John L. Sullivan at New Orleans in twenty-one rounds, with gloves on, and he was the first heavyweight champion of the world under the Queensberry Rules.[[bbn]]",
    "After that the rules came home. Wales has been one of the great boxing countries of the world, and its champions were made under the rules of a man from Llanelli. Freddie Welsh of Pontypridd won the lightweight championship of the world in 1914.[[cite:pm-fwel-dwb]] Jimmy Wilde of Tylorstown, who weighed less than eight stone, won the flyweight championship of the world in 1916.[[cite:pm-jwil-dwb]]",
    "!! chambers-welsh",
    "-> person-freddie-welsh.html | Freddie Welsh of Pontypridd, champion of the world",
    "-> person-jimmy-wilde.html | Jimmy Wilde, the Mighty Atom",
    "## Everybody’s Umpire",
    "He could not see a game without wanting to put it in order. In 1870 he helped to draw up the rules for the first billiards championship. In 1871 he put a bicycle race into the athletics at Lillie Bridge.[[dnb]]",
    "The boatmen of the Thames rowed for a living, and their old regattas had died out. He and his friends gave their own money and their own time to start them again in 1868. The first one brought out a new man from the Tyne, James Renforth, who electrified the river. The regattas ran for nine seasons.[[wo]] In 1872 the rules of boat racing were written afresh, so that crews could no longer win a race by crossing in front of the other boat and claiming a foul. Chambers was ‘the leading spirit’ of that, wrote W. B. Woodgate, who had rowed against him.[[wo]]",
    "And Cambridge wanted him back. He took charge of the crew in 1871, and Cambridge won. He had them the year after, when they rowed through a snowstorm, and in 1873, when both boats used sliding seats for the first time, and in 1874. They won all four.[[dnb,rec]] The man who had lost twice in the boat never lost from the bank in those years.",
    "## The Man in the Channel",
    "In 1871 he became editor of Land and Water, the weekly paper that the naturalist Frank Buckland had started, and he kept the post for the rest of his life.[[dnb]] Four years later he was helping a merchant seaman from Shropshire who wanted to swim to France. The seaman’s name was Matthew Webb.[[dnb,rmg]]",
    "Nobody had ever done it. Webb tried in 1875, and failed. On 24 August he tried again. They rubbed him with porpoise grease, and a little before one in the afternoon he dived off the Admiralty Pier at Dover, with boats beside him.[[rmg]] John Graham Chambers was one of those who saw him through it, and the Dictionary of National Biography says that he ‘greatly assisted’ him.[[dnb]]",
    "Webb drank a cup of ale in the water, and later on some beef tea. A jellyfish stung him in the dark. At dawn France was so close that it looked as if he could touch it, and then the tide turned and carried him along the coast. It was 10.41 in the morning when his feet touched the sand at Calais.[[rmg]] He had been swimming for twenty-one hours and three-quarters.[[ebw]] It was thirty-six years before anybody did it again.[[rmg]]",
    "## The Two Flags",
    "His old club was failing by then. The London runners had gone to another ground, and the quarrel over who might call himself an amateur had split the sport in two.[[sh]] In April 1880 all the sides met at Oxford to settle it. Twenty-seven men were there. Chambers came for his club, and there was a Welsh club in the room too, for R. Mullock had come from Newport. They formed the Amateur Athletic Association that day.[[sh]] The rule that kept working men out was dropped.[[sh]] Chambers handed over the championship cups that his club had looked after since the beginning.[[dnb]]",
    "He had not been well for a long time. He went on working just the same. He umpired his last race in September 1882.[[dnb]] On 4 March 1883 he died suddenly at his house in Earl’s Court. It was three weeks after his fortieth birthday.[[dnb]]",
    "The Boat Race was to be rowed in a few days. The two presidents, of Oxford and of Cambridge, each sent the flag of his club, and the two flags were laid over the coffin together. Old rowing men went with it to Brompton Cemetery.[[rec]] People had liked him. It was not only for what he could do, says the Dictionary, but because he was straightforward and kind.[[dnb]]",
    "Four years later Sir Richard Webster, who had run in the first days of the university sports, looked back over the whole of it. He wrote that Chambers, by his ‘untiring energy and foresight’, had probably done more for athletics than anybody else in modern times.[[sh]]",
    "Llanelly House was restored early in this century and officially reopened in 2014. Check the house’s current opening dates and book ahead for a guided tour.[[lh]] A son was born to that family in the year of Rebecca, when his father was trying to keep the law and be fair to the people at the same time. The son spent his life at much the same work. He took rough things, a race, a fight, a river full of boats, and he gave them rules that treated both sides alike. A Scottish lord has his name on the best of them. But every time a referee lifts his hand and starts to count, he is keeping time for John Graham Chambers of Llanelli.[[dwb,dnb,wba]]",
])

P_CY = _own([
    "Mae bocsiwr yn mynd i lawr. Mae’r dyn arall yn cerdded i ffwrdd i gornel, a’r dyfarnwr yn dechrau cyfrif. Os yw’r bocsiwr ar ei draed cyn deg, ânt ymlaen. Tair munud yw’r rownd, a cheir munud o orffwys ar ei hôl.[[wba]]",
    "Gŵyr pawb gymaint â hynny, hyd yn oed rhai na wyliodd ornest erioed. Efallai y gwyddant hefyd mai o Reolau Queensberry y daw. Ond dim ond rhoi benthyg ei enw iddynt a wnaeth Ardalydd Queensberry. Yn Llanelli y ganed y gŵr a’u hysgrifennodd, a John Graham Chambers oedd ef.[[wba,bbn]]",
    "Cornel yn unig o’i waith oedd bocsio. Roedd yn bencampwr ar gerdded, a rhwyfodd dros Gaergrawnt. Sefydlodd glwb a roddodd i athletau ei bencampwriaethau cyntaf, helpodd y dyn cyntaf erioed i nofio’r Sianel, a golygodd bapur wythnosol. Deugain oed oedd ef pan fu farw.[[dnb,sh]]",
    "|| Ganed | Llanelli, 12 Chwefror 1843",
    "|| Rhieni | William Chambers o Blas Llanelli, a Joanna Trant Payne",
    "|| Addysg | Ffrainc, Eton, a Choleg y Drindod, Caergrawnt",
    "|| Rhwyfodd | Dros Gaergrawnt yn Ras Gychod 1862 a 1863",
    "|| Pencampwr | Cerdded saith milltir, 1866, mewn 59 munud 32 eiliad",
    "|| Yn fwyaf adnabyddus am | Reolau Queensberry ym myd bocsio, a gyhoeddwyd yn 1867",
    "|| Bu farw | Llundain, 4 Mawrth 1883, yn 40 oed",
    "## Plas Llanelli",
    "Saif Plas Llanelli wrth ymyl eglwys y plwyf. Fe’i codwyd yn 1714 i Syr Thomas Stepney, gyda saith wrn carreg ar hyd y to, ac mae’n un o dai tref gwychaf ei oes yng Nghymru.[[cite:u0712b-cadw-llanellyhouse]][[dwb]]",
    "Gadawodd y Stepneys ef, a bu’n wag am drigain mlynedd.[[dwb]] Yna daeth un o’r ewyllysiau rhyfeddaf yn hanes Sir Gaerfyrddin. Aeth Syr John Stepney heibio i’w frawd ei hun, a gadael yr ystad i chwe dyn nad oeddent yn perthyn dim iddo, y naill ar ôl y llall. Y naill ar ôl y llall bu farw’r lleill. Yn 1824 daeth y cyfan i William Chambers, gŵr bonheddig o Gaint.[[dwb]]",
    "Symudodd i mewn, ac aeth ef a’i fab, a oedd yntau’n William Chambers, ati i weithio dros y dref. Gwariasant £10,000 ar sefydlu Crochendy De Cymru.[[dwb]] Pan oedd eglwys y plwyf wedi’i thrwsio a’i hailagor, eisteddodd yr esgob a’r clerigwyr i ginio yn hen neuadd banelog Plas Llanelli, yn westeion i wraig y William iau.[[lpc]]",
    "Joanna Trant Payne oedd hi, merch i gapten yn y Llynges Frenhinol. Priodasant yn 1835.[[dnb,dwb]] Collasant fab bach, Patrick, yn 1842.[[lpc]] Ganed John Graham ar 12 Chwefror 1843.[[dnb,dwb]]",
    "## Haf Beca",
    "Chwe mis oed oedd ef pan ddaeth Beca i Lanelli. Ledled y gorllewin y flwyddyn honno roedd pobl cefn gwlad yn torri’r clwydi a âi â’u ceiniogau. Ar 25 Awst 1843 dringodd mwy na thair mil o bobl Fynydd Sylen, uwchben y dref, i lunio deiseb i’r Frenhines. Dewisasant gadeirydd, a thad y baban oedd hwnnw.[[cite:v23d7-evans-sylen]][[dwb]]",
    "Ynad oedd y William Chambers iau, ac roedd hefyd yn ddiwygiwr, un o sylfaenwyr Cymdeithas Ddiwygio Llanelli.[[dwb]] Safodd gyda’r bobl ynghylch y tollau. Ni safai gyda hwy ynghylch torri’r gyfraith. Ddeuddeng noson yn ddiweddarach roedd allan gyda’r milwyr pan ymosodwyd ar y clwydi ym Mhontarddulais, a helpodd i ddal yr arweinwyr. Gwnaeth y terfysgwyr iddo ddioddef am hynny wedyn.[[dwb]]",
    "-> story-rebecca-riots.html | Terfysgoedd Beca, glwyd wrth glwyd",
    "Daliodd i weithio dros y dref. Pan gafodd Llanelli ei Bwrdd Iechyd cyntaf yn 1850, yn lle’r ychydig fwrdeisiaid a fuasai’n rhedeg pethau i’w plesio eu hunain, ef oedd y cadeirydd cyntaf.[[dwb]] Ac yn y 1850au prynodd un o ystadau harddaf Cymru. Yr Hafod oedd honno, ym mryniau Ceredigion, lle’r oedd Thomas Johnes wedi plannu ei goedwigoedd.[[dwb]][[cite:hfd-et-chron]]",
    "!! chambers-hafod",
    "-> story-hafod-uchtryd.html | Yr Hafod, y baradwys a wnaeth Thomas Johnes",
    "Felly bachgen dau dŷ mawr oedd John Graham Chambers. Anfonwyd ef i’r ysgol yn Ffrainc, ac yna, yn 1856, i Eton.[[dnb]]",
    "## Rhwyf a Throed",
    "Yn Eton prin y byddai byth yn llonydd, ar y dŵr nac oddi arno.[[dnb]] Yn 1861 aeth i Goleg y Drindod, Caergrawnt. Roedd yn un o rwyfwyr a sgwlwyr gorau ei ddydd, ac ef oedd cerddwr gorau’r brifysgol.[[dnb,sh]]",
    "Camp oedd cerdded bryd hynny, ac un galed. Rhaid oedd i un droed fod ar y ddaear drwy’r amser, ac roedd beirniaid i ofalu nad âi neb i redeg.[[sh]]",
    "Dewiswyd ef i’r Ras Gychod yn ei flwyddyn gyntaf. Nid oedd yn adeg dda i rwyfo dros Gaergrawnt. Ym mis Ebrill 1862 gwasgodd yr agerlongau i fyny y tu ôl i’r cychod, a thynnodd eu tonnau ar griw Caergrawnt, ac enillodd Rhydychen o hanner munud. Rhwyfodd eto yn 1863, ac enillodd Rhydychen eto.[[rec]] Ond y flwyddyn honno ef a enillodd y Colquhoun Sculls, y wobr i sgwliwr unigol gorau Caergrawnt.[[dnb,wo]] Gwnaethant ef yn llywydd y clwb rhwyfo.[[dwb]]",
    "Cymerodd ei radd yn 1865 a dod adref at newyddion drwg. Roedd ei dad mewn trafferth gydag arian.[[dnb]] Bu farw’r hen ŵr ym Mhlas Llanelli yn 1855, ac aeth etifeddion y Stepneys i gyfraith am yr ystad a’i hennill yn ôl.[[dwb]] Aeth yr Hafod hefyd yn y diwedd.[[dwb]][[cite:hfd-et-chron]] Nid oedd ffortiwn yn aros am John Graham Chambers. Aeth i Lundain i ennill ei fywoliaeth â’i ysgrifbin.[[dnb]]",
    "## Saith Milltir o fewn yr Awr",
    "Dwy ar hugain oed oedd ef, ac ysgrifennai am y pethau a wyddai, i’r Standard ac i bapurau eraill.[[dnb]] Ac edrychodd o’i gwmpas ar gyflwr chwaraeon.",
    "Hen grefft oedd rhedeg a cherdded am arian, ac roedd iddi enw drwg. Gwerthid rasys, a gwyddai pawb hynny.[[sh]] Roedd ar rai gwŷr ifanc o’r prifysgolion eisiau eu maes eu hunain a chystadleuaeth onest. Ar ddechrau 1866 ffurfiasant yr Amateur Athletic Club, a Chambers oedd y sylfaenydd.[[dnb,sh]]",
    "Y gwanwyn hwnnw cynhaliasant gyfarfod y pencampwriaethau, y cyntaf o res hir.[[sh]] Roedd yno ras gerdded saith milltir. Rhoddodd y sylfaenydd ei enw i lawr ei hun. Aeth o’i chwmpas mewn 59 munud a 32 eiliad, a hynny a’i gwnaeth yn bencampwr cerdded cyntaf un.[[dnb,sh]]",
    "Rhoddodd gynnig arall arni yn 1867. Roedd ymhell ar ôl am bum milltir, ac yna dechreuodd ennill tir. Gyda hanner milltir ar ôl daliodd y ddau ar y blaen. Roedd y gweiddi’n aruthrol, meddai’r gohebydd. Daeth Chambers a T. H. Farnworth i fyny’r darn syth ysgwydd wrth ysgwydd, a Farnworth a’i cafodd hi o droedfedd. Dywedodd rhai a oedd yno nad oedd y naill na’r llall yn cerdded o gwbl erbyn hynny, ac mai’r trydydd dyn a ddylai fod wedi cael y wobr.[[sh]]",
    "Yn 1869 agorodd y clwb ei faes ei hun yn Lillie Bridge yng ngorllewin Llundain, gyda thrac o ludw, a daeth yn gartref i athletau ym Mhrydain.[[dnb,sh]]",
    "Nid oedd yn agored i bawb. Clwb i foneddigion o amaturiaid ydoedd. Caewyd dyn a weithiai â’i ddwylo allan o’r pencampwriaethau, hyd yn oed os na redodd erioed am geiniog. Ni fynnai rhedwyr gogledd Lloegr dderbyn hynny, a pharhaodd y ffrae honno am flynyddoedd.[[sh]]",
    "## Deuddeg Rheol",
    "Roedd enw gwaeth fyth i focsio. Ymladdai dynion â dyrnau noeth, o dan hen reolau’r cylch yn Llundain, nes i un ohonynt fethu mynd ymlaen. Mor ddiweddar â 1889 ymladdodd John L. Sullivan a Jake Kilrain bymtheg rownd a thrigain felly, am fwy na dwyawr.[[wba]]",
    "Eisteddodd Chambers i lawr ac ysgrifennu rhywbeth gwahanol. Deuddeg rheol oedd, ac nid oes fawr mwy ynddynt nag a lanwai dudalen.[[wba]]",
    "Roeddent i focsio mewn cylch pedair troedfedd ar hugain ar draws. Nid oedd dim reslo i fod, na chofleidio. Tair munud oedd rownd i fod, a munud rhyngddynt. Câi dyn a âi i lawr ddeg eiliad i godi eto heb gymorth, ac roedd rhaid i’r dyn arall fynd yn ôl i’w gornel nes iddo wneud. Os na allai, roedd wedi colli. Cyfrifid dyn a oedd yn hongian yn ddiymadferth ar y rhaffau, a’i draed oddi ar y llawr, fel un a oedd i lawr. Felly hefyd ddyn ar un ben-glin, ac nid oedd neb i’w daro tra oedd yno. Ni châi neb ond y bocswyr fod yn y cylch tra oeddent yn bocsio.[[wba]]",
    "Ac roeddent i wisgo menig. Rhaid oedd iddynt fod yn fenig o faint teg, ac yn newydd, ac o’r ansawdd gorau.[[wba]]",
    "Newidiodd hynny beth oedd gornest. O dan yr hen reolau gallai cryfder ac ystyfnigrwydd wneud y tro. Heb y reslo, a chyda gorffwys ar ôl pob rownd, gallai dyn symud a meddwl a bocsio.[[bbn]] Roedd yn dal yn gamp galed a pheryglus, ond roedd cloc arni bellach, a llaw i’w hatal.",
    "## Yr Enw ar y Rheolau",
    "Daeth y rheolau allan yn 1867 dan nawdd John Sholto Douglas, nawfed Ardalydd Queensberry, uchelwr o’r Alban a gefnogai’r dull newydd o focsio.[[bbn]] Rhoddodd gwpanau y flwyddyn honno i’r pencampwriaethau amatur, un i bob un o’r pwysau.[[eb]] Felly galwodd pobl hwy ar ei ôl ef, ac felly y mae byth er hynny.",
    "Ychydig o’r clod a gafodd y gŵr o Lanelli. Pan argraffodd y Dictionary of National Biography ei fywyd yn 1887, roedd ynddo le i filiards ac i feiciau, ac ni ddywedodd air am focsio.[[dnb]] Cofiodd yr Encyclopaedia Britannica amdano yn 1911, a chael ei enw’n anghywir. John C. Chambers oedd ef yno.[[eb]]",
    "Cymerodd amser hir i’r ymladdwyr ddod i’w derbyn. Ond yn 1892 curodd James J. Corbett John L. Sullivan yn New Orleans mewn un rownd ar hugain, a menig am eu dwylo, ac ef oedd pencampwr pwysau trwm cyntaf y byd o dan Reolau Queensberry.[[bbn]]",
    "Wedi hynny daeth y rheolau adref. Bu Cymru’n un o wledydd bocsio mawr y byd, ac o dan reolau gŵr o Lanelli y gwnaed ei phencampwyr. Enillodd Freddie Welsh o Bontypridd bencampwriaeth pwysau ysgafn y byd yn 1914.[[cite:pm-fwel-dwb]] Jimmy Wilde o Tylorstown, a bwysai lai nag wyth stôn, a enillodd bencampwriaeth pwysau pryf y byd yn 1916.[[cite:pm-jwil-dwb]]",
    "!! chambers-welsh",
    "-> person-freddie-welsh.html | Freddie Welsh o Bontypridd, pencampwr y byd",
    "-> person-jimmy-wilde.html | Jimmy Wilde, y Mighty Atom",
    "## Dyfarnwr i Bawb",
    "Ni allai weld gêm heb fod eisiau rhoi trefn arni. Yn 1870 helpodd i lunio’r rheolau ar gyfer y bencampwriaeth filiards gyntaf. Yn 1871 rhoddodd ras feiciau yn yr athletau yn Lillie Bridge.[[dnb]]",
    "Rhwyfai cychwyr Tafwys am eu bywoliaeth, ac roedd eu hen regatas wedi darfod. Rhoddodd ef a’i ffrindiau eu harian eu hunain a’u hamser eu hunain i’w hailgychwyn yn 1868. Daeth y gyntaf â dyn newydd o afon Tyne i’r golwg, James Renforth, a wefreiddiodd yr afon. Parhaodd y regatas am naw tymor.[[wo]] Yn 1872 ysgrifennwyd rheolau rasio cychod o’r newydd, fel na allai criw mwyach ennill ras drwy groesi o flaen y cwch arall a hawlio trosedd. Chambers oedd prif ysbryd hynny, yn ôl W. B. Woodgate, a rwyfodd yn ei erbyn.[[wo]]",
    "Ac roedd ar Gaergrawnt ei eisiau’n ôl. Cymerodd ofal y criw yn 1871, ac enillodd Caergrawnt. Ef oedd yn gofalu amdanynt y flwyddyn wedyn, pan rwyfasant drwy storm eira, ac yn 1873, pan ddefnyddiodd y ddau gwch seddau llithro am y tro cyntaf, ac yn 1874. Enillasant y pedair.[[dnb,rec]] Ni chollodd y gŵr a gollodd ddwywaith yn y cwch yr un ras o’r lan yn y blynyddoedd hynny.",
    "## Y Dyn yn y Sianel",
    "Yn 1871 daeth yn olygydd Land and Water, y papur wythnosol a gychwynnwyd gan y naturiaethwr Frank Buckland, a chadwodd y swydd am weddill ei oes.[[dnb]] Bedair blynedd yn ddiweddarach roedd yn helpu morwr masnach o Sir Amwythig a oedd am nofio i Ffrainc. Matthew Webb oedd enw’r morwr.[[dnb,rmg]]",
    "Nid oedd neb erioed wedi gwneud hynny. Rhoddodd Webb gynnig arni yn 1875, a methu. Ar 24 Awst rhoddodd gynnig arall. Rhwbiwyd ef â saim llamhidydd, ac ychydig cyn un y prynhawn plymiodd oddi ar yr Admiralty Pier yn Nofr, a chychod wrth ei ochr.[[rmg]] Roedd John Graham Chambers yn un o’r rhai a’i gwelodd drwyddi, a dywed y Dictionary of National Biography iddo fod o gymorth mawr iddo.[[dnb]]",
    "Yfodd Webb gwpanaid o gwrw yn y dŵr, ac yn ddiweddarach ychydig o de cig eidion. Pigodd slefren fôr ef yn y tywyllwch. Gyda’r wawr roedd Ffrainc mor agos nes edrych fel pe gallai ei chyffwrdd, ac yna trodd y llanw a’i gario ar hyd yr arfordir. Roedd yn 10.41 y bore pan gyffyrddodd ei draed â’r tywod yn Calais.[[rmg]] Bu’n nofio am un awr ar hugain a thri chwarter.[[ebw]] Aeth un mlynedd ar bymtheg ar hugain heibio cyn i neb ei wneud eto.[[rmg]]",
    "## Y Ddwy Faner",
    "Roedd ei hen glwb yn dirywio erbyn hynny. Aethai rhedwyr Llundain i faes arall, ac roedd y ffrae ynghylch pwy a gâi ei alw ei hun yn amatur wedi hollti’r gamp yn ddwy.[[sh]] Ym mis Ebrill 1880 cyfarfu pob ochr yn Rhydychen i’w setlo. Roedd saith dyn ar hugain yno. Daeth Chambers dros ei glwb, ac roedd clwb o Gymru yn yr ystafell hefyd, oherwydd daethai R. Mullock o Gasnewydd. Ffurfiasant yr Amateur Athletic Association y diwrnod hwnnw.[[sh]] Gollyngwyd y rheol a gadwai weithwyr allan.[[sh]] Trosglwyddodd Chambers gwpanau’r pencampwriaethau, y bu ei glwb yn gofalu amdanynt o’r dechrau.[[dnb]]",
    "Ni fuasai’n iach ers amser maith. Daliodd i weithio yr un fath. Bu’n dyfarnu ei ras olaf ym mis Medi 1882.[[dnb]] Ar 4 Mawrth 1883 bu farw’n sydyn yn ei dŷ yn Earl’s Court. Tair wythnos oedd ers ei ben-blwydd yn ddeugain.[[dnb]]",
    "Roedd y Ras Gychod i’w rhwyfo ymhen ychydig ddyddiau. Anfonodd y ddau lywydd, un Rhydychen ac un Caergrawnt, faner ei glwb bob un, a gosodwyd y ddwy faner dros yr arch gyda’i gilydd. Aeth hen rwyfwyr gyda hi i fynwent Brompton.[[rec]] Roedd pobl yn hoff ohono. Nid am yr hyn a allai ei wneud yn unig, meddai’r Dictionary, ond am ei fod yn ddidwyll ac yn garedig.[[dnb]]",
    "Bedair blynedd yn ddiweddarach edrychodd Syr Richard Webster, a fu’n rhedeg yn nyddiau cynnar athletau’r prifysgolion, yn ôl dros y cyfan. Ysgrifennodd fod Chambers, drwy ei egni diflino a’i weledigaeth, wedi gwneud mwy dros athletau yn yr oes honno na neb arall, mae’n debyg.[[sh]]",
    "Adferwyd Plas Llanelli ar ddechrau’r ganrif hon ac fe’i hailagorwyd yn swyddogol yn 2014. Gwiriwch ddyddiadau agor y tŷ ac archebwch ymlaen llaw os hoffech fynd ar daith dywys.[[lh]] Ganed mab i’r teulu hwnnw ym mlwyddyn Beca, pan oedd ei dad yn ceisio cadw’r gyfraith a bod yn deg â’r bobl yr un pryd. Treuliodd y mab ei oes ar waith digon tebyg. Cymerodd bethau garw, ras, gornest, afon yn llawn cychod, a rhoddodd iddynt reolau a drinai’r ddwy ochr yr un fath. Enw arglwydd o’r Alban sydd ar y gorau ohonynt. Ond bob tro y cwyd dyfarnwr ei law a dechrau cyfrif, mae’n cadw’r amser i John Graham Chambers o Lanelli.[[dwb,dnb,wba]]",
])

STORY = dict(id="john-graham-chambers", era="industrial", art="book", mins=11, figs=FIGS, people=["freddie-welsh", "jimmy-wilde"], places=[],
  links=[("person-freddie-welsh.html", "Freddie Welsh", "Freddie Welsh"), ("town-llanelli.html", "Llanelli", "Llanelli")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Three-minute rounds, a count of ten, and gloves: the rules of modern boxing carry the name of the Marquess of Queensberry, but John Graham Chambers of Llanelli wrote them. He was a champion walker, he coached Cambridge to four wins, and he helped Captain Webb to swim the Channel.",
  sumCy="Rowndiau tair munud, cyfrif i ddeg, a menig: enw Ardalydd Queensberry sydd ar reolau bocsio heddiw, ond John Graham Chambers o Lanelli a’u hysgrifennodd. Roedd yn bencampwr ar gerdded, hyfforddodd Gaergrawnt i bedair buddugoliaeth, a helpodd y Capten Webb i nofio’r Sianel.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"john-graham-chambers": dict(cy_slug="john-graham-chambers-rheolau-bocsio", picture="c:Hafod House (1131119).jpg",
    related=[], subjects=["modern"], dwb=["s-CHAM-WIL-1774"],
    refs=[
      (_O, "George Clement Boase", "Chambers, John Graham (1843–1883)", "Dictionary of National Biography, vol. 10, 1887",
       "His life.", "Ei fywyd.", _DNB),
      (_O, "David Williams", "CHAMBERS, WILLIAM (1774–1855), and his family", "Dictionary of Welsh Biography",
       "The family at Llanelly House and Hafod.", "Y teulu ym Mhlas Llanelli a’r Hafod.", _DWB),
      (_B, "Montague Shearman", "Athletics and Football", "The Badminton Library, London, 1887",
       "The Amateur Athletic Club from the inside.", "Yr Amateur Athletic Club o’r tu mewn.", _SH),
      (_B, "W. B. Woodgate", "Boating", "The Badminton Library, London",
       "The Thames regattas and the laws of boat-racing.", "Regatas Tafwys a deddfau rasio cychod.", _WO),
      (_B, "G. G. T. Treherne and J. H. D. Goldie", "Record of the University Boat Race, 1829–1883", "London, 1884",
       "The races, and the two flags.", "Y rasys, a’r ddwy faner.", _REC),
      (_O, "World Boxing Association", "160 Years of the Queensberry Rules", "wbaboxing.com, 24 April 2025",
       "The twelve rules.", "Y deuddeg rheol.", _WBA),
    ])}
