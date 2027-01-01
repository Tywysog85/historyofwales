"""The first Welsh Mormons to leave for America, February 1849: a long read
(story-welsh-mormons-1849.html, /en/long-reads/welsh-mormons-1849, /cy/erthyglau/mormoniaid-cymru-1849).

Read for this page (no Wikipedia): Ronald D. Dennis, The Call of Zion (1987), chapters and translated letters, Religious Studies Center, BYU; Dennis,
The Trial of the Welsh Press, 1849 and the chapter on Dan Jones and John S. Davis; Dennis, Ensign, 1987, and Dialogue, 1985 (the Welsh Indians); Dictionary of
Welsh Biography (Daniel Jones, John Jones, John Parry); Jill Morgan and The Cambrian of 16 February 1849, People's Collection Wales; Church History
Biographical Database; Church News, 1993; Church Historian's Press (Evan Stephens); Welsh Saints Project; Utah Education Network.
Refused or not open, so left alone: Welsh Newspapers Online, Coflein, Idaho Enterprise.
Dan Jones: born 4 August 1810 at Halkyn, died 3 January 1862 (church records, Dennis). The Dictionary of Welsh Biography has Abergele, 1811 and 1861.
"""
from lrkit import PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("wmz-")
_CZ = "https://rsc.byu.edu/call-zion/"
_GZ = _CZ + "gather-zion"
_SL = _CZ + "swansea-liverpool"
_BV = _CZ + "board-buena-vista"
_HA = _CZ + "crossing-hartley"
_NO = _CZ + "buena-vista-constitution-new-orleans-st-louis"
_CH = _CZ + "cholera-missouri-river"
_CB = _CZ + "council-bluffs-off-water-last"
_TR = _CZ + "council-bluffs-salt-lake-city-1849"
_VA = _CZ + "valley"
_LE = _CZ + "appendix-e"
_TW = "https://rsc.byu.edu/trial-welsh-press/1849"
_JD = "https://rsc.byu.edu/trial-welsh-press/dan-jones-john-s-davis"
_EN = "https://www.churchofjesuschrist.org/study/ensign/1987/04/dan-jones-welshman-taking-the-gospel-home?lang=eng"
_DB = "https://biography.wales/article/s-JONE-DAN-1811"
_JJ = "https://biography.wales/article/s-JONE-JOH-1801"
_JP = "https://biography.wales/article/s14-PARR-JOH-1789"
_PM = "https://www.churchofjesuschrist.org/study/ensign/2020/07/eur-eng-local-pages/local-news-007?lang=eng"
_BD = "https://history.churchofjesuschrist.org/chd/individual/dan-jones-1810?lang=eng"
_TB = "https://peoplescollection.wales/sites/default/files/Swansea%20Docks%20the%20Troubadour%20and%20the%20LDS_JMorgan_Jul%202022.pdf"
_CA = "https://peoplescollection.wales/sites/default/files/Cambrian%20newspaper_Items%20relating%20to%20Mormon%20Emigration.pdf"
_JS = "https://www.casgliadywerin.cymru/sites/default/files/John%20Sylvanus%20Davis_Master%20Welsh%20Printer_from%20Ninnau%20to%20PCW.pdf"
_MD = "https://www.churchofjesuschrist.org/study/liahona/2023/04/eur-eng-local-pages/local-news-007?lang=eng"
_SW = "https://rsc.byu.edu/trial-welsh-press-supplements/star-wales"
_WI = "https://www.dialoguejournal.com/articles/captain-dan-jones-and-the-welch-indians/"
_ES = "https://www.churchhistorianspress.org/the-first-fifty-years-of-relief-society/people/evan-stephens"
_CN = "https://www.thechurchnews.com/1993/9/4/23258017/1893-first-choir-out-of-state-tour-singers-compete-at-chicago-fair-have-concerts-in-4-cities"
_WS = "https://welshsaints.byu.edu/about.aspx"
_MW = "https://www.measuringworth.com/datasets/exchangepound/"
_UE = "https://heritage.uen.org/resources/Wc48ee1385df71.shtml"

FIGS = {
    "wmz-dowlais": fig("George Childs Dowlais Ironworks 1840.jpg", "George Childs", PD,
        "The ironworks at Dowlais, above Merthyr Tydfil, painted by George Childs in 1840. Dan Jones made Merthyr the centre of his mission",
        "Gwaith haearn Dowlais, uwchlaw Merthyr Tudful, a beintiwyd gan George Childs yn 1840. Merthyr oedd canolfan cenhadaeth Dan Jones", 1070, 732),
    "wmz-halkyn": fig("Common Land, Halkyn Mountain - geograph.org.uk - 628000.jpg", "Eirian Evans", SA2,
        "Common land on Halkyn Mountain, Flintshire, among the humps and hollows of the old lead workings. Dan Jones was a miner’s son from Halkyn",
        "Tir comin ar Fynydd Helygain, Sir y Fflint, ymhlith twmpathau a phantiau’r hen weithfeydd plwm. Mab i fwynwr o Helygain oedd Dan Jones", 500, 375),
    "wmz-swansea": fig("View of the Copper-works, Swansea, Glamorganshire.jpeg", "Thomas Walmesley, engraved by John Hassell", PD,
        "The copper works at Swansea, about 1800. The emigrants gathered in the town on 13 February 1849 and sailed down the river the next morning",
        "Y gwaith copr yn Abertawe, tua 1800. Yn y dref y daeth yr ymfudwyr ynghyd ar 13 Chwefror 1849, a hwylio i lawr yr afon fore trannoeth", 1000, 779),
}

CITES = dict([
    _src("gz", "Dennis, The Call of Zion, 1", "Dennis, The Call of Zion, 1", "Gather to Zion", "Ronald D. Dennis, The Call of Zion, Religious Studies Center, Brigham Young University, 1987", "Ronald D. Dennis, The Call of Zion, Religious Studies Center, Prifysgol Brigham Young, 1987",
         "The mission in Wales, and the plan to emigrate.", "Y genhadaeth yng Nghymru, a’r cynllun i ymfudo.", _GZ),
    _src("sl", "Dennis, The Call of Zion, 2", "Dennis, The Call of Zion, 2", "From Swansea to Liverpool", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The gathering, the ship and the sailing on 26 February 1849.", "Y cynnull, y llong a’r hwylio ar 26 Chwefror 1849.", _SL),
    _src("bv", "Dennis, The Call of Zion, 3", "Dennis, The Call of Zion, 3", "On Board the Buena Vista", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The passengers, their trades and the fifty days at sea.", "Y teithwyr, eu crefftau a’r hanner can niwrnod ar y môr.", _BV),
    _src("ha", "Dennis, The Call of Zion, 4", "Dennis, The Call of Zion, 4", "The Crossing of the Hartley", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The second ship, with seventy-seven more of the Welsh.", "Yr ail long, a saith deg a saith arall o’r Cymry arni.", _HA),
    _src("no", "Dennis, The Call of Zion, 5", "Dennis, The Call of Zion, 5", "From the Buena Vista to the Constitution: New Orleans to St. Louis", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "Up the Mississippi.", "I fyny’r Mississippi.", _NO),
    _src("ch", "Dennis, The Call of Zion, 6", "Dennis, The Call of Zion, 6", "Cholera on the Missouri River", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The deaths, from Thomas Jeremy’s pocket journal.", "Y marwolaethau, o ddyddiadur poced Thomas Jeremy.", _CH),
    _src("cb", "Dennis, The Call of Zion, 7", "Dennis, The Call of Zion, 7", "Council Bluffs: Off the Water at Last", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The Welsh settlement on the Missouri.", "Yr anheddiad Cymreig ar lan y Missouri.", _CB),
    _src("tr", "Dennis, The Call of Zion, 8", "Dennis, The Call of Zion, 8", "Council Bluffs to Salt Lake City, 1849", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "The wagons, the singing, the snow and the Welsh queen.", "Y wagenni, y canu, yr eira a’r frenhines Gymreig.", _TR),
    _src("va", "Dennis, The Call of Zion, 9", "Dennis, The Call of Zion, 9", "In the Valley", "Ronald D. Dennis, The Call of Zion, 1987", "Ronald D. Dennis, The Call of Zion, 1987",
         "New Wales, and the first Welsh branch.", "Cymru Newydd, a’r gangen Gymraeg gyntaf.", _VA),
    _src("le", "Letters of 1849", "Llythyrau 1849", "Translated Documents", "Letters of Dan Jones, William Phillips and Thomas Jeremy, translated by Ronald D. Dennis, The Call of Zion, 1987", "Llythyrau Dan Jones, William Phillips a Thomas Jeremy, wedi’u cyfieithu i’r Saesneg gan Ronald D. Dennis, The Call of Zion, 1987",
         "The voyage in the words of those who made it.", "Y fordaith yng ngeiriau’r rhai a’i gwnaeth.", _LE),
    _src("tw", "The Trial of the Welsh Press, 1849", "The Trial of the Welsh Press, 1849", "1849", "Ronald D. Dennis, The Trial of the Welsh Press, Religious Studies Center, Brigham Young University", "Ronald D. Dennis, The Trial of the Welsh Press, Religious Studies Center, Prifysgol Brigham Young",
         "The year in dates, and the number of the dead.", "Y flwyddyn fesul dyddiad, a nifer y meirw.", _TW),
    _src("jd", "The Trial of the Welsh Press, the two editors", "The Trial of the Welsh Press, y ddau olygydd", "Dan Jones and John S. Davis", "Ronald D. Dennis, The Trial of the Welsh Press, Religious Studies Center, Brigham Young University", "Ronald D. Dennis, The Trial of the Welsh Press, Religious Studies Center, Prifysgol Brigham Young",
         "The presses at Wrexham and Rhydybont, and the monthly paper.", "Y gweisg yn Wrecsam a Rhydybont, a’r papur misol.", _JD),
    _src("en", "Dennis, Ensign, 1987", "Dennis, Ensign, 1987", "Dan Jones, Welshman: Taking the Gospel Home", "Ronald D. Dennis, Ensign, April 1987", "Ronald D. Dennis, Ensign, Ebrill 1987",
         "The life of the captain, by one of his descendants.", "Bywyd y capten, gan un o’i ddisgynyddion.", _EN),
    _src("db", "Dictionary of Welsh Biography, Daniel Jones", "Y Bywgraffiadur Cymreig, Daniel Jones", "JONES, DANIEL (1811–1861), Mormon missionary", "David Williams, Dictionary of Welsh Biography, National Library of Wales", "David Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "The sailing of 26 February 1849, with 249 Welsh converts.", "Hwylio 26 Chwefror 1849, gyda 249 o Gymry.", _DB),
    _src("jj", "Dictionary of Welsh Biography, John Jones", "Y Bywgraffiadur Cymreig, John Jones", "JONES, JOHN (1801–1856), Independent minister, and controversialist", "Richard Griffith Owen, Dictionary of Welsh Biography, National Library of Wales", "Richard Griffith Owen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Dan’s brother, minister and printer at Rhydybont.", "Brawd Dan, gweinidog ac argraffydd yn Rhydybont.", _JJ),
    _src("jp", "Dictionary of Welsh Biography, John Parry", "Y Bywgraffiadur Cymreig, John Parry", "PARRY, JOHN (1789–1868), stonemason and musician", "Jill Morgan, Dictionary of Welsh Biography, National Library of Wales, 2024", "Jill Morgan, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 2024",
         "The first conductor of the choir.", "Arweinydd cyntaf y côr.", _JP),
    _src("pm", "John Parry, 2020", "John Parry, 2020", "John Parry: Stone Mason, Welshman, First Conductor of the Tabernacle Choir", "The Church of Jesus Christ of Latter-day Saints, July 2020", "Eglwys Iesu Grist o Saint y Dyddiau Diwethaf, Gorffennaf 2020",
         "How the singers learned without printed music.", "Sut y dysgai’r cantorion heb gerddoriaeth brint.", _PM),
    _src("bd", "Church History Biographical Database", "Church History Biographical Database", "Dan Jones", "The Church of Jesus Christ of Latter-day Saints", "Eglwys Iesu Grist o Saint y Dyddiau Diwethaf",
         "His dates and his missions.", "Ei ddyddiadau a’i genadaethau.", _BD),
    _src("tb", "People’s Collection Wales, the Troubadour", "Casgliad y Werin Cymru, y Troubadour", "Swansea Docks, the Troubadour and the Latter Day Saints", "Jill Morgan, People’s Collection Wales, 2022", "Jill Morgan, Casgliad y Werin Cymru, 2022",
         "The families who left, and the steamer that took them.", "Y teuluoedd a ymadawodd, a’r llong ager a’u cludodd.", _TB),
    _src("ca", "The Cambrian, 1849", "The Cambrian, 1849", "Emigration to California. The Latter Day Saints", "The Cambrian, Swansea, 16 February 1849, copied out for People’s Collection Wales", "The Cambrian, Abertawe, 16 Chwefror 1849, wedi’i gopïo ar gyfer Casgliad y Werin Cymru",
         "What the reporter saw in Swansea.", "Yr hyn a welodd y gohebydd yn Abertawe.", _CA),
    _src("js", "People’s Collection Wales, John S. Davis", "Casgliad y Werin Cymru, John S. Davis", "John Sylvanus Davis: ‘Master Welsh Printer’", "Jill Morgan, from Ninnau, People’s Collection Wales", "Jill Morgan, o Ninnau, Casgliad y Werin Cymru",
         "The printer from Carmarthen who took over the press.", "Yr argraffydd o Gaerfyrddin a gymerodd y wasg.", _JS),
    _src("md", "Mary Deer, 2023", "Mary Deer, 2023", "Mary Deer and Llyfr Mormon", "Liahona, April 2023", "Liahona, Ebrill 2023",
         "The young woman who helped with the translation.", "Y ferch ifanc a helpodd gyda’r cyfieithu.", _MD),
    _src("sw", "Seren Cymru, 1852", "Seren Cymru, 1852", "Star of Wales", "Ronald D. Dennis, The Trial of the Welsh Press, supplements", "Ronald D. Dennis, The Trial of the Welsh Press, atodiadau",
         "The review that praised the printing.", "Yr adolygiad a ganmolodd yr argraffu.", _SW),
    _src("wi", "Dialogue, 1985", "Dialogue, 1985", "Captain Dan Jones and the Welch Indians", "Ronald D. Dennis, Dialogue: A Journal of Mormon Thought, volume 18, number 4", "Ronald D. Dennis, Dialogue: A Journal of Mormon Thought, cyfrol 18, rhif 4",
         "His search for the people of Madog.", "Ei ymchwil am bobl Madog.", _WI),
    _src("es", "Church Historian’s Press", "Church Historian’s Press", "Evan Stephens", "The Church Historian’s Press", "The Church Historian’s Press",
         "Born at Pencader; conductor from 1890 to 1916.", "Ganed ym Mhencader; arweinydd o 1890 hyd 1916.", _ES),
    _src("cn", "Church News, 1993", "Church News, 1993", "1893: First choir out-of-state tour", "Church News, 4 September 1993", "Church News, 4 Medi 1993",
         "The choir at the Eisteddfod in Chicago.", "Y côr yn yr Eisteddfod yn Chicago.", _CN),
    _src("ws", "Welsh Saints Project", "Welsh Saints Project", "The Welsh Saints Project", "Center for Family History and Genealogy, Brigham Young University", "Center for Family History and Genealogy, Prifysgol Brigham Young",
         "The emigrants, one by one, and the Welsh in Utah today.", "Yr ymfudwyr, un ac un, a’r Cymry yn Utah heddiw.", _WS),
    _src("ue", "Utah Education Network", "Utah Education Network", "Welch Emigrants, 1849, (Dan Jones)", "Heritage Gateways, Utah Education Network", "Heritage Gateways, Utah Education Network",
         "Where the Welsh settled.", "Lle’r ymsefydlodd y Cymry.", _UE),
    _src("mw", "MeasuringWorth: dollar and pound, 1893", "MeasuringWorth: y ddoler a’r bunt, 1893", "Exchange Rates Between the US Dollar and the British Pound", "MeasuringWorth", "MeasuringWorth",
         "The rate for 1893, 4.86 dollars to the pound.", "Cyfradd 1893, 4.86 doler i’r bunt.", _MW),  # pounds-ok: the exchange rate itself
])

TITLE = "The Welsh Mormons Who Sailed for America in 1849"
TITLE_CY = "Mormoniaid Cymru a hwyliodd i America yn 1849"

P_EN = _own([
    "At about two o’clock on the afternoon of Monday 26 February 1849 two steamers pulled a small sailing ship out of the Waterloo Dock at Liverpool. She was the Buena Vista, and 249 people from Wales were on her deck, singing to the harp. Their friends on the quay had bought oranges, and threw them to the outstretched hands on board until they began to fall short into the water. After that there were only handkerchiefs to be seen. The farewell song was in Cymraeg (Welsh), and crowds followed the ship along the shore to hear it.[[sl,le]]",
    "They were colliers, farmers, blacksmiths, masons, tailors and dressmakers, and they were the first company of Welsh Mormons to leave for the American west. Before the year was out one in five of the Welsh who sailed that spring had died, most of them beside the great rivers, and eighty-four had crossed the plains to the Salt Lake Valley with their singing.[[bv,tw,tr]] Out of that singing came one of the best-known choirs in the world. This is the story of the company, and of the captain from Flintshire who led it.[[jp]]",
    "|| Sailed | Liverpool, 26 February 1849, on the Buena Vista",
    "|| Company | 249 Welsh emigrants; 77 more followed on the Hartley in March",
    "|| Leader | Captain Dan Jones of Halkyn, Flintshire (1810–1862)",
    "|| From | Merthyr Tydfil and the valleys, Carmarthenshire, Kidwelly, Llanelli and Flintshire",
    "|| Route | Swansea, Liverpool, New Orleans, St Louis, Council Bluffs, Salt Lake City",
    "|| Arrived | Salt Lake Valley, 26 October 1849",
    "|| Remembered for | The singers at the heart of the first Tabernacle Choir",
    "## The Captain from Halkyn",
    "Dan Jones was born at Halkyn in Flintshire on 4 August 1810, the sixth of the eight children of Thomas and Ruth Jones. His father was a miner and an elder with the Methodists. At about sixteen the boy went to sea. In January 1837 he married Jane Melling of Denbigh, and before long the two of them were in America. By 1841 he was captain and part owner of a little steamer on the Mississippi, the Ripple. When she struck a rock and sank he set about building another, the Maid of Iowa, and from October 1842 she was working the river under his command.[[en,bd]]",
    "!! wmz-halkyn",
    "It was on the river that he heard of the Mormons, or the Church of Jesus Christ of Latter-day Saints, to give them their own name. Joseph Smith had founded the church some thirteen years earlier, and its city was Nauvoo, on the Illinois bank. A newspaper nearby attacked it so fiercely that Jones began to look into the charges, and decided that they could not all be true. He was baptized in the icy Mississippi on 19 January 1843. In April he brought a boatload of English converts up to Nauvoo, and there he met Joseph Smith, who soon became his friend and his partner in the steamer.[[en,jd]]",
    "On the night of 26 June 1844 the two men lay side by side in an upper room of Carthage Jail, where Smith was a prisoner. Jones remembered that Smith told him in a whisper that he would see Wales again before he died, and do the work that he had been called to do there. In the morning Jones was sent out with a message, and that same day Smith was killed in the jail. By the beginning of 1845 the captain and his wife were on their way home to Wales.[[en,jd,gz]]",
    "## Merthyr Tydfil and the New Faith",
    "The first year was a hard one. He preached around Wrexham and the north, and won two or three people. The south was another matter. William Henshaw had been at Merthyr Tydfil since the beginning of 1843, and though he had no Cymraeg he had gathered nearly five hundred members in Glamorgan and Monmouthshire. In December 1845 Dan Jones was put in charge of the whole of Wales, and he went to live in Merthyr. It was the great iron town, full of people who had left the hill farms to earn a wage, and he could speak to them in their own language.[[gz,en]]",
    "!! wmz-dowlais",
    "There were nearly five hundred converts in 1846, just under a thousand in 1847, and 1,700 in 1848.[[gz]] The chapels fought back with pulpit, pamphlet and lecture. A Baptist minister at Dowlais, W. R. Davies, called the newcomers ‘Latter-day Satanists’, and Jones gave as good as he got.[[sl,en]] ‘The whole towns and works hereabouts, containing over 60,000 people, are actually drunken with infatuation, and rage for or against Mormonism’, he wrote in September 1847. In the last weeks before he left Merthyr his house was attacked almost every night, and friends stood guard while he slept.[[gz]]",
    "## A Press Made of Iron",
    "The Welsh papers printed the attacks and would not print his answers, and so he made a paper of his own. His elder brother John was an Independent minister at Rhydybont, near Llanybydder in Carmarthenshire, and had a printing press in his house beside the chapel. John Jones did not share his brother’s new religion. He printed for him all the same, and when other ministers complained he replied that ‘our press is made of iron and its owner is a free craftsman’. In July 1846 the first number of Prophwyd y Jubili, ‘Prophet of the Jubilee’, came off that press. It was the first periodical that the church had in any language but English.[[jd,en,jj]]",
    "It appeared every month for two and a half years, and with it came a hymn book, a history, a commentary of 288 pages on the scriptures and a stream of pamphlets, all of them in Cymraeg. The type at Rhydybont had been set by a young man from Carmarthen, John S. Davis. He was persuaded by what he set, and was baptized in April 1846.[[en,wi,jd]] He took over the paper when Jones left, named it Udgorn Seion, ‘Zion’s Trumpet’, and moved the press to Merthyr in 1849. There in 1852, with help from Mary Deer, a young woman from Cadoxton, he published Llyfr Mormon, the Book of Mormon in Cymraeg.[[js,md]] A Welsh paper that had not one kind word for its teaching allowed that the printing was clear and the translation ‘fluid and intelligible’.[[sw]]",
    "## ‘When May We Go to Zion?’",
    "The converts believed that they were called to gather together in one place, and they named it Zion. ‘Pa bryd y cawn fyned i Seion?’ they asked, ‘When may we go to Zion?’[[ws]] After Joseph Smith’s death his people had been driven out of Illinois, and since 1847 they had been building a city in the Rocky Mountains under Brigham Young. In February 1848 Dan Jones told his readers that they might prepare to leave in a year’s time. Those who had money were asked to help those who had none.[[gz,ws]]",
    "The passage was £3 12s 6d for everyone above fourteen. For a labourer with a wife and a few children that was more than a third of a year’s wages.[[sl,bv]] Some could go only because of Elizabeth Lewis, who kept the White Lion at Kidwelly. The inn was sold, and she paid the fares of forty people across the ocean, besides taking her own six children.[[tb,bv]] The Baptist paper Seren Gomer had warned that Captain Jones would sail them all to Cuba and sell them as slaves. More than three hundred gave in their names.[[gz]] Most of them went as whole families, but some of the men left wives and children behind in Wales who would not come.[[bv,sl]]",
    "## Swansea, February 1849",
    "On Tuesday 13 February the wagons came into Swansea, loaded with luggage. There were farmers from Brechfa and Llanybydder and working people from Merthyr and the valleys, and hundreds of townsfolk came out to look at them. In the evening Dan Jones spoke at the Trades’ Hall.[[ca,tb]] The reporter of the Cambrian thought their religion a delusion, and said so, but he was struck by the people. They had no fever for gold, he wrote; they meant to live by farming, ‘by helping one another, to reside in peace and harmony’, and to show brotherly love ‘not in name, but in practice’.[[sl]]",
    "!! wmz-swansea",
    "The next morning they went on board the Troubadour, the steam packet that worked between Swansea and Liverpool.[[tb]] As she went down the river they began a hymn. When she passed between the piers the people of Swansea raised a cheer, and the emigrants broke off their singing and cheered back.[[sl]] They were thirty hours on the way, and most of them had never been in a ship before and were very sick. At Liverpool the English members had taken a hall six storeys high where they could all lodge.[[sl,le]]",
    "The Buena Vista was a new American ship, built the year before in Massachusetts, but she was only 141 feet long and could not take them all. Seventy-seven of the Welsh had to wait for another ship, the Hartley, and followed in March.[[sl,ha]] While the rest lay in dock a party of ministers came on board, the great preacher Henry Rees among them, to ask whether the wild stories told in Wales were true. They were assured that they were not, and they wished the company a safe journey and God’s blessing.[[le]]",
    "## Fifty Days at Sea",
    "Dan Jones was at home again on a deck. The company was split into eight sections, each with an elder over it, and every morning two men from each got up before the others to wash the boards. For the first days nearly everyone was ill. He made oatmeal gruel for them, and threatened in fun to rig a pulley and hoist them up into the fresh air.[[sl,bv]] When the sea went down the children played on the deck, and the harp was played in the evening as the sun set, and people danced. On fine days, he wrote, it was ‘almost like Wales in June’. Two women died on the crossing, Sarah Davies, who was sixty, and Eliza Williams, who was seventy-seven.[[bv]]",
    "On 7 April they sighted the Bahamas. Cuba was not far off, and they had a good laugh about the slave market.[[bv,en]] The ship came up to New Orleans on 17 April, after fifty days.[[bv,le]] The hardest part was still to come. There were 1,100 miles of the Mississippi before them and then the whole length of the lower Missouri, and that spring there was cholera in New Orleans and on the river boats.[[no]]",
    "## The Rivers",
    "The Welsh reached St Louis with hardly a loss. But on the day that they landed there a young engineer from Aberdare, Jenkin Williams, died within a few hours, and then Benjamin Francis, a blacksmith from Llanybydder.[[no]] On 2 May they went on board the Highland Mary for the Missouri, and the sickness went with them. Hardly anything was known then about how to treat cholera. Plenty of water would have saved lives, but the sick were told not to drink at all. Nine-year-old Thomas Jeremy crawled from his bunk and drank the water off some oatmeal that was on the stove, and he lived.[[ch]]",
    "His father, a farmer from near Llanybydder who was also named Thomas Jeremy, kept a small pocket journal in Cymraeg. On 6 and 7 May he had to write in it the names of three of his own little daughters.[[ch,tb]] Margaret Francis, the blacksmith’s widow, buried three children in as many days. In that fifteen-day passage there were only three days on which nobody died, and nearly every day the boat was tied up so that graves could be dug on the bank. The cholera killed forty-four of the 249 who had sailed on the Buena Vista. When those who came on the Hartley are counted too, at least sixty-seven of the Welsh died between New Orleans and Council Bluffs.[[ch,tw,no]]",
    "-> story-cholera-in-wales.html | Cholera in Wales, which came to Merthyr that same May",
    "They were put ashore at Council Bluffs on 17 May, and at first nobody would come near them for fear of the disease. Then George A. Smith, one of the leaders of the church, came down to the river and told his people to take them in, and wagons were sent.[[ch,jp]] Many stayed there to earn the price of an outfit. William Morgan of Merthyr took charge of a Welsh-speaking branch, so that those who came after them would find people of their own language to welcome them.[[cb]]",
    "## Singing across the Plains",
    "In the middle of July eighty-four of the Welsh set out with the wagons for the Salt Lake Valley, a thousand miles away.[[tr]] Jones reported that the other camps praised them ‘for their organization, their virtue and their skill, and especially for their singing’. William Morgan, who went with them for the first few days, saw it happen. They had sung only the first part of a verse when the English and the Norwegians put their heads out of their wagons, and by the second part the wagons were empty and everyone was running towards the Welsh. Who had taught them? ‘I said that the hills of Wales were the schoolhouse’, he wrote.[[tr]]",
    "In the first week of October, high in the Rocky Mountains, a snowstorm held them for thirty-six hours, and more than sixty of the cattle in the camps died. All the people lived.[[tr]] Near the end of the road, by the account of Isaac Nash of Kidwelly, Dan Jones called the Welsh together. They had not been treated fairly, he said, and ought to cross the river Jordan and live there as a nation of their own, with Elizabeth Lewis as queen. Every hand but two went up. George A. Smith came over and made peace, and no more was heard of the kingdom, but she was called the ‘Welsh Queen’ for many years. On 26 October 1849, eight months to the day since the oranges at Liverpool, they came down into the valley.[[tr,va]] In Utah Dan Jones, like other leaders of his church at that time, had more than one wife, and Elizabeth Lewis married him there in November 1849.[[en,va,db]]",
    "## New Wales",
    "Brigham Young came out to their camp on the first night, and most of them needed an interpreter to follow what he said. Each family was given an acre and a quarter in the city, and land to farm a few miles to the west. Hardly any of them could have hoped to own land in Wales. Many built their homes close together, and the place was soon called New Wales. With Thomas Jeremy at its head they had a branch of the church where the worship was in Cymraeg, the first of several there for people who spoke other languages than English.[[va]]",
    "The singing had been led by an old man. John Parry of Newmarket in Flintshire, the village now called Trelawnyd, was sixty, a stonemason who had worked on the lighthouse at the Point of Ayr. He was a poet too, and played the harp, the flute and the piano. His wife Mary had died of cholera when they reached Council Bluffs, and he had gone on with his sons. Brigham Young heard the Welsh sing, and asked him to form a choir with them at its heart.[[jp]] The nearest music shop was a thousand miles away, so part of every practice went on learning the words by heart, and many of the singers had little or no English.[[pm]] Parry led the choir until 1854. It grew into the Tabernacle Choir of Salt Lake City.[[jp]]",
    "-> story-point-of-ayr-talacre.html | The Point of Ayr, and the lighthouse where John Parry worked",
    "## The Search for Madog’s People",
    "Dan Jones had one more search to make. For more than twenty years he had longed to find the descendants of Madog ab Owain Gwynedd, the Welsh prince who sailed to America. Soon after he came into the valley he went south with an expedition, asking for them. He came back in February 1850 after about 1,000 miles, and was told that he had been within a hundred miles of their home.[[wi]] He was the first mayor of the town of Manti. In 1852 he went home to Wales for a second mission, and in 1856 he brought another great company over the sea. He died in Utah on 3 January 1862, aged fifty-one.[[en,bd,db]]",
    "-> story-madog.html | Madog ab Owain Gwynedd, who sailed west to America",
    "## A Choir from the Hills",
    "Thousands more followed the road that he had opened.[[ws]] They settled in Salt Lake City, at Willard and Spanish Fork, and in a town in Utah that has the name of Wales.[[ue]] A boy from Pencader, Evan Stephens, crossed with his family in 1866, and in 1890 he was made conductor of the choir that John Parry had begun.[[es]] In 1893 he took 250 of his singers to the great Eisteddfod at the World’s Fair in Chicago, and on 8 September they won the second prize, about £206 (a thousand dollars).[[cn,mw]]",  # pounds-ok: 1893 rate, 4.86 dollars to the pound
    "The Welsh Saints Project at Brigham Young University is now tracing the emigrants one by one, and it began with Ronald Dennis, a descendant of Dan Jones, who put the old Welsh papers and letters into English. It reckons that about one in five of the people of Utah is of Welsh descent.[[ws,pm]] Many of those who sang on the deck of the Buena Vista were laid in the bank of the Missouri, and never saw the valley. But the singing went on without them, over the plains and into a choir that the whole world knows. When strangers on the road asked who had taught it, the answer was the hills of Wales.[[ch,tr,jp]]",
])

P_CY = _own([
    "Tua dau o’r gloch brynhawn Llun, 26 Chwefror 1849, tynnodd dwy long ager long hwyliau fechan allan o Ddoc Waterloo yn Lerpwl. Y Buena Vista oedd hi, ac ar ei bwrdd roedd 249 o bobl o Gymru yn canu i’r delyn. Roedd eu ffrindiau ar y cei wedi prynu orennau, a thaflent hwy at y dwylo estynedig ar y llong nes iddynt ddechrau syrthio’n fyr i’r dŵr. Wedyn nid oedd ond hancesi i’w gweld. Yn Gymraeg yr oedd y gân ffarwél, a dilynodd tyrfaoedd y llong ar hyd y lan i’w chlywed.[[sl,le]]",
    "Glowyr, ffermwyr, gofaint, seiri maen, teilwriaid a gwniadwragedd oeddent, a hwy oedd y cwmni cyntaf o Formoniaid Cymru i adael am orllewin America. Cyn diwedd y flwyddyn roedd un o bob pump o’r Cymry a hwyliodd y gwanwyn hwnnw wedi marw, y rhan fwyaf ar lannau’r afonydd mawr, ac roedd wyth deg a phedwar wedi croesi’r gwastadeddau i Ddyffryn y Llyn Halen dan ganu.[[bv,tw,tr]] O’r canu hwnnw y tyfodd un o gorau enwocaf y byd. Dyma hanes y cwmni, a’r capten o Sir y Fflint a’i harweiniodd.[[jp]]",
    "|| Hwylio | Lerpwl, 26 Chwefror 1849, ar y Buena Vista",
    "|| Y cwmni | 249 o ymfudwyr o Gymru; dilynodd 77 arall ar yr Hartley ym mis Mawrth",
    "|| Arweinydd | Capten Dan Jones o Helygain, Sir y Fflint (1810–1862)",
    "|| O ble | Merthyr Tudful a’r cymoedd, Sir Gaerfyrddin, Cydweli, Llanelli a Sir y Fflint",
    "|| Y daith | Abertawe, Lerpwl, New Orleans, St Louis, Council Bluffs, Salt Lake City",
    "|| Cyrraedd | Dyffryn y Llyn Halen, 26 Hydref 1849",
    "|| Cofir hwy am | Y cantorion a oedd wrth galon Côr y Tabernacl cyntaf",
    "## Y capten o Helygain",
    "Yn Helygain, Sir y Fflint, ar 4 Awst 1810 y ganed Dan Jones, y chweched o wyth plentyn Thomas a Ruth Jones. Mwynwr oedd ei dad, a blaenor gyda’r Methodistiaid. Pan oedd tuag un ar bymtheg aeth y bachgen i’r môr. Yn Ionawr 1837 priododd Jane Melling o Ddinbych, a chyn hir roedd y ddau yn America. Erbyn 1841 ef oedd capten a rhan-berchennog llong ager fach ar y Mississippi, y Ripple. Pan drawodd honno graig a suddo, aeth ati i adeiladu un arall, y Maid of Iowa, ac o Hydref 1842 roedd hi’n gweithio’r afon dan ei ofal.[[en,bd]]",
    "!! wmz-halkyn",
    "Ar yr afon y clywodd am y Mormoniaid, neu Eglwys Iesu Grist o Saint y Dyddiau Diwethaf, a rhoi iddynt eu henw eu hunain. Joseph Smith oedd wedi sefydlu’r eglwys ryw dair blynedd ar ddeg ynghynt, a’i dinas oedd Nauvoo, ar lan Illinois. Ymosodai papur newydd gerllaw arni mor ffyrnig nes i Jones ddechrau chwilio i’r cyhuddiadau, a phenderfynu na allent i gyd fod yn wir. Bedyddiwyd ef yn nŵr rhewllyd y Mississippi ar 19 Ionawr 1843. Ym mis Ebrill daeth â llond llong o Saeson a gawsai dröedigaeth i fyny i Nauvoo, ac yno y cyfarfu â Joseph Smith, a ddaeth yn fuan yn gyfaill iddo ac yn bartner yn y llong.[[en,jd]]",
    "Noson 26 Mehefin 1844 gorweddai’r ddau ochr yn ochr mewn ystafell uchaf yng ngharchar Carthage, lle’r oedd Smith yn garcharor. Cofiai Jones i Smith ddweud wrtho mewn sibrwd y câi weld Cymru eto cyn marw, a gwneud y gwaith y galwyd ef i’w wneud yno. Yn y bore anfonwyd Jones allan â neges, a’r un diwrnod lladdwyd Smith yn y carchar. Erbyn dechrau 1845 roedd y capten a’i wraig ar eu ffordd adref i Gymru.[[en,jd,gz]]",
    "## Merthyr Tudful a’r ffydd newydd",
    "Blwyddyn galed oedd y gyntaf. Pregethodd o gwmpas Wrecsam a’r gogledd, ac enillodd ddau neu dri o bobl. Stori arall oedd y de. Roedd William Henshaw ym Merthyr Tudful ers dechrau 1843, ac er nad oedd ganddo Gymraeg roedd wedi casglu bron bum cant o aelodau ym Morgannwg a Mynwy. Yn Rhagfyr 1845 rhoddwyd Cymru gyfan yng ngofal Dan Jones, ac aeth i fyw i Ferthyr. Hon oedd y dref haearn fawr, yn llawn o bobl a oedd wedi gadael ffermydd y bryniau i ennill cyflog, a gallai siarad â hwy yn eu hiaith eu hunain.[[gz,en]]",
    "!! wmz-dowlais",
    "Cafwyd bron bum cant o ddychweledigion yn 1846, ychydig o dan fil yn 1847, a 1,700 yn 1848.[[gz]] Trawodd y capeli’n ôl â phulpud, pamffled a darlith. ‘Latter-day Satanists’ oedd enw W. R. Davies, gweinidog gyda’r Bedyddwyr yn Nowlais, ar y newydd-ddyfodiaid, a rhoddai Jones gystal ag a gâi.[[sl,en]] Ym Medi 1847 ysgrifennodd fod yr holl drefi a gweithfeydd o gwmpas, a thros 60,000 o bobl ynddynt, wedi meddwi ar y peth, ac yn cynddeiriogi o blaid neu yn erbyn Mormoniaeth. Yn yr wythnosau olaf cyn iddo adael Merthyr ymosodid ar ei dŷ bron bob nos, a safai ffrindiau ar wyliadwriaeth tra cysgai.[[gz]]",
    "## Gwasg wedi’i gwneud o haearn",
    "Argraffai papurau Cymru’r ymosodiadau heb argraffu ei atebion, ac felly gwnaeth ei bapur ei hun. Roedd ei frawd hŷn, John, yn weinidog gyda’r Annibynwyr yn Rhydybont, ger Llanybydder yn Sir Gaerfyrddin, a chanddo wasg argraffu yn ei dŷ wrth ymyl y capel. Nid oedd John Jones o’r un grefydd newydd â’i frawd. Argraffodd iddo yr un fath, a phan gwynodd gweinidogion eraill atebodd mai o haearn y gwnaed y wasg, a bod ei pherchennog yn grefftwr rhydd. Yng Ngorffennaf 1846 daeth rhifyn cyntaf Prophwyd y Jubili o’r wasg honno. Hwn oedd cyfnodolyn cyntaf yr eglwys mewn unrhyw iaith heblaw’r Saesneg.[[jd,en,jj]]",
    "Ymddangosodd bob mis am ddwy flynedd a hanner, a chydag ef daeth llyfr emynau, hanes, esboniad 288 tudalen ar yr ysgrythurau a llif o bamffledi, y cwbl yn Gymraeg. Gŵr ifanc o Gaerfyrddin, John S. Davis, fu’n gosod y teip yn Rhydybont. Cafodd ei argyhoeddi gan yr hyn a osodai, a bedyddiwyd ef yn Ebrill 1846.[[en,wi,jd]] Ef a gymerodd y papur pan ymadawodd Jones, a rhoi’r enw Udgorn Seion arno, a symud y wasg i Ferthyr yn 1849. Yno yn 1852, gyda help Mary Deer, merch ifanc o Langatwg, y cyhoeddodd Llyfr Mormon yn Gymraeg.[[js,md]] Nid oedd gan un papur Cymraeg yr un gair caredig am ei ddysgeidiaeth, ond cyfaddefodd fod yr argraffu’n glir a’r cyfieithiad yn llyfn ac yn ddealladwy.[[sw]]",
    "## ‘Pa bryd y cawn fyned i Seion?’",
    "Credai’r dychweledigion eu bod yn cael eu galw i ymgynnull mewn un lle, a Seion oedd eu henw arno. ‘Pa bryd y cawn fyned i Seion?’ oedd eu cwestiwn.[[ws]] Wedi marw Joseph Smith gyrrwyd ei bobl allan o Illinois, ac ers 1847 roeddent yn codi dinas ym Mynyddoedd y Rockies dan Brigham Young. Yn Chwefror 1848 dywedodd Dan Jones wrth ei ddarllenwyr y caent baratoi i ymadael ymhen blwyddyn. Gofynnid i’r rhai a chanddynt arian helpu’r rhai heb ddim.[[gz,ws]]",
    "£3 12s 6d oedd pris y daith i bawb dros bedair ar ddeg oed. I weithiwr â gwraig ac ychydig blant roedd hynny’n fwy na thraean cyflog blwyddyn.[[sl,bv]] Oherwydd Elizabeth Lewis yn unig y gallai rhai fynd. Hi a gadwai’r White Lion yng Nghydweli. Gwerthwyd y dafarn, a thalodd am gludo deugain o bobl dros y môr, heblaw mynd â’i chwe phlentyn ei hun.[[tb,bv]] Roedd papur y Bedyddwyr, Seren Gomer, wedi rhybuddio yr hwyliai Capten Jones hwy i gyd i Giwba a’u gwerthu’n gaethweision. Rhoddodd mwy na thri chant eu henwau i mewn.[[gz]] Yn deuluoedd cyfan yr aeth y rhan fwyaf, ond gadawodd rhai o’r dynion wragedd a phlant ar ôl yng Nghymru na fynnent ddod.[[bv,sl]]",
    "## Abertawe, Chwefror 1849",
    "Ddydd Mawrth, 13 Chwefror, daeth y wagenni i Abertawe’n llwythog o baciau. Roedd ffermwyr o Frechfa a Llanybydder yno, a gweithwyr o Ferthyr a’r cymoedd, a daeth cannoedd o bobl y dref allan i edrych arnynt. Gyda’r nos siaradodd Dan Jones yn y Trades’ Hall.[[ca,tb]] Twyll oedd eu crefydd ym marn gohebydd y Cambrian, a dywedodd hynny, ond gwnaeth y bobl argraff arno. Nid oedd twymyn yr aur arnynt, meddai; ffermio oedd eu bwriad, a helpu ei gilydd i fyw mewn heddwch a chytgord, a dangos cariad brawdol mewn gweithred ac nid mewn enw.[[sl]]",
    "!! wmz-swansea",
    "Fore trannoeth aethant ar fwrdd y Troubadour, y llong ager a weithiai rhwng Abertawe a Lerpwl.[[tb]] Wrth iddi fynd i lawr yr afon dechreusant ganu emyn. Pan aeth rhwng y pierau cododd pobl Abertawe floedd, a thorrodd yr ymfudwyr eu canu yn ei hanner a bloeddio’n ôl.[[sl]] Buont ddeg awr ar hugain ar y ffordd, ac nid oedd y rhan fwyaf erioed wedi bod ar long o’r blaen, a buont yn sâl iawn. Yn Lerpwl roedd yr aelodau Seisnig wedi cymryd neuadd chwe llawr lle gallent i gyd letya.[[sl,le]]",
    "Llong Americanaidd newydd oedd y Buena Vista, wedi’i hadeiladu’r flwyddyn cynt ym Massachusetts, ond nid oedd ond 141 troedfedd o hyd ac ni allai eu cymryd i gyd. Bu’n rhaid i saith deg a saith o’r Cymry aros am long arall, yr Hartley, a dilyn ym mis Mawrth.[[sl,ha]] Tra gorweddai’r lleill yn y doc daeth nifer o weinidogion ar y bwrdd, a’r pregethwr mawr Henry Rees yn eu plith, i holi a oedd y straeon gwyllt a adroddid yng Nghymru’n wir. Sicrhawyd hwy nad oeddent, a dymunasant daith ddiogel i’r cwmni a bendith Duw.[[le]]",
    "## Hanner can niwrnod ar y môr",
    "Roedd Dan Jones gartref eto ar fwrdd llong. Rhannwyd y cwmni’n wyth adran, a henuriad dros bob un, a phob bore codai dau ddyn o bob adran o flaen y lleill i olchi’r byrddau. Am y dyddiau cyntaf roedd bron pawb yn sâl. Gwnaeth rual blawd ceirch iddynt, a bygythiodd o ran hwyl osod pwli a’u codi i’r awyr iach.[[sl,bv]] Pan dawelodd y môr chwaraeai’r plant ar y bwrdd, a chenid y delyn gyda’r nos wrth i’r haul fachlud, a dawnsiai’r bobl. Ar ddyddiau braf, ysgrifennodd, roedd bron fel Cymru ym mis Mehefin. Bu farw dwy wraig ar y daith, Sarah Davies, a oedd yn drigain oed, ac Eliza Williams, a oedd yn saith deg a saith.[[bv]]",
    "Ar 7 Ebrill gwelsant y Bahamas. Nid oedd Ciwba ymhell, a chawsant hwyl iawn am ben y farchnad gaethweision.[[bv,en]] Cyrhaeddodd y llong New Orleans ar 17 Ebrill, wedi hanner can niwrnod.[[bv,le]] Roedd y rhan galetaf eto i ddod. Roedd 1,100 milltir o’r Mississippi o’u blaen ac wedyn y Missouri isaf ar ei hyd, a’r gwanwyn hwnnw roedd y colera yn New Orleans ac ar longau’r afon.[[no]]",
    "## Yr afonydd",
    "Cyrhaeddodd y Cymry St Louis heb golli fawr neb. Ond ar y diwrnod y glaniasant yno bu farw peiriannydd ifanc o Aberdâr, Jenkin Williams, ymhen ychydig oriau, ac wedyn Benjamin Francis, gof o Lanybydder.[[no]] Ar 2 Mai aethant ar fwrdd yr Highland Mary am y Missouri, ac aeth y clefyd gyda hwy. Ychydig iawn a wyddid y pryd hwnnw am drin y colera. Byddai digon o ddŵr wedi achub bywydau, ond dywedwyd wrth y cleifion am beidio ag yfed o gwbl. Cropiodd Thomas Jeremy, naw oed, o’i wely ac yfed y dŵr oddi ar flawd ceirch a oedd ar y stof, a bu fyw.[[ch]]",
    "Cadwai ei dad, ffermwr o ymyl Llanybydder a Thomas Jeremy arall, ddyddiadur poced bach yn Gymraeg. Ar 6 a 7 Mai bu’n rhaid iddo ysgrifennu ynddo enwau tair o’i ferched bach ei hun.[[ch,tb]] Claddodd Margaret Francis, gweddw’r gof, dri phlentyn mewn cynifer o ddyddiau. Ar y daith honno o bymtheng niwrnod nid oedd ond tri diwrnod heb farwolaeth, a bron bob dydd clymid y llong er mwyn torri beddau ar y lan. Lladdodd y colera bedwar a deugain o’r 249 a hwyliodd ar y Buena Vista. O gyfrif y rhai a ddaeth ar yr Hartley hefyd, bu farw o leiaf chwe deg a saith o’r Cymry rhwng New Orleans a Council Bluffs.[[ch,tw,no]]",
    "-> story-cholera-in-wales.html | Y colera yng Nghymru, a ddaeth i Ferthyr yr un mis Mai",
    "Rhoddwyd hwy ar y lan yn Council Bluffs ar 17 Mai, ac ar y dechrau ni ddôi neb yn agos atynt rhag ofn y clefyd. Yna daeth George A. Smith, un o arweinwyr yr eglwys, i lawr at yr afon a dweud wrth ei bobl am eu cymryd i mewn, ac anfonwyd wagenni.[[ch,jp]] Arhosodd llawer yno i ennill pris wagen ac ychen. William Morgan o Ferthyr a gymerodd ofal cangen Gymraeg, fel y câi’r rhai a ddôi ar eu hôl bobl o’r un iaith i’w croesawu.[[cb]]",
    "## Canu ar draws y gwastadeddau",
    "Ganol Gorffennaf cychwynnodd wyth deg a phedwar o’r Cymry gyda’r wagenni am Ddyffryn y Llyn Halen, fil o filltiroedd i ffwrdd.[[tr]] Adroddodd Jones fod y gwersylloedd eraill yn eu canmol am eu trefn, eu rhinwedd a’u medr, ac yn arbennig am eu canu. Aeth William Morgan gyda hwy am y dyddiau cyntaf, a gwelodd y peth yn digwydd. Dim ond rhan gyntaf pennill a ganwyd cyn i’r Saeson a’r Norwyaid roi eu pennau allan o’u wagenni, ac erbyn yr ail ran roedd y wagenni’n wag a phawb yn rhedeg at y Cymry. Pwy oedd wedi’u dysgu? Atebodd mai bryniau Cymru oedd yr ysgoldy.[[tr]]",
    "Yn wythnos gyntaf Hydref, yn uchel ym Mynyddoedd y Rockies, daliwyd hwy gan storm eira am un awr ar bymtheg ar hugain, a bu farw mwy na thrigain o wartheg y gwersylloedd. Bu’r bobl i gyd fyw.[[tr]] Yn agos at ben y daith, yn ôl hanes Isaac Nash o Gydweli, galwodd Dan Jones y Cymry ynghyd. Nid oeddent wedi cael chwarae teg, meddai, a dylent groesi afon Iorddonen a byw yno’n genedl ar eu pennau eu hunain, ag Elizabeth Lewis yn frenhines. Cododd pob llaw ond dwy. Daeth George A. Smith draw a gwneud heddwch, ac ni fu sôn wedyn am y deyrnas, ond ‘Brenhines y Cymry’ y galwyd hi am flynyddoedd lawer. Ar 26 Hydref 1849, wyth mis i’r diwrnod ers yr orennau yn Lerpwl, daethant i lawr i’r dyffryn.[[tr,va]] Yn Utah roedd gan Dan Jones, fel arweinwyr eraill ei eglwys y pryd hwnnw, fwy nag un wraig, a phriododd Elizabeth Lewis ef yno yn Nhachwedd 1849.[[en,va,db]]",
    "## Cymru Newydd",
    "Daeth Brigham Young allan i’w gwersyll y noson gyntaf, ac roedd ar y rhan fwyaf ohonynt angen cyfieithydd i’w ddilyn. Rhoddwyd erw a chwarter yn y ddinas i bob teulu, a thir i’w ffermio ychydig filltiroedd i’r gorllewin. Prin y gallai’r un ohonynt fod wedi gobeithio bod yn berchen tir yng Nghymru. Cododd llawer eu cartrefi’n agos at ei gilydd, a chyn hir New Wales, Cymru Newydd, oedd enw’r lle. A Thomas Jeremy yn ben arni, roedd ganddynt gangen o’r eglwys a addolai yn Gymraeg, y gyntaf o amryw yno i bobl a siaradai ieithoedd heblaw’r Saesneg.[[va]]",
    "Hen ŵr oedd wedi arwain y canu. Roedd John Parry o Drelawnyd yn Sir y Fflint, neu Newmarket fel y’i gelwid, yn drigain oed, yn saer maen a fu’n gweithio ar oleudy’r Parlwr Du. Roedd yn fardd, a chanai’r delyn, y ffliwt a’r piano. Bu farw ei wraig Mary o’r colera pan gyraeddasant Council Bluffs, ac aeth yntau ymlaen gyda’i feibion. Clywodd Brigham Young y Cymry’n canu, a gofynnodd iddo ffurfio côr a hwy yn galon iddo.[[jp]] Roedd y siop gerddoriaeth agosaf fil o filltiroedd i ffwrdd, felly âi rhan o bob ymarfer ar ddysgu’r geiriau ar y cof, ac ychydig o Saesneg, os dim, oedd gan lawer o’r cantorion.[[pm]] Arweiniodd Parry’r côr hyd 1854. Tyfodd yn Gôr y Tabernacl, Salt Lake City.[[jp]]",
    "-> story-point-of-ayr-talacre.html | Y Parlwr Du, a’r goleudy lle gweithiodd John Parry",
    "## Chwilio am bobl Madog",
    "Roedd gan Dan Jones un ymchwil arall i’w gwneud. Ers mwy nag ugain mlynedd roedd wedi dyheu am ddod o hyd i ddisgynyddion Madog ab Owain Gwynedd, y tywysog o Gymru a hwyliodd i America. Yn fuan wedi iddo ddod i’r dyffryn aeth tua’r de gyda mintai, gan holi amdanynt. Daeth yn ôl yn Chwefror 1850 wedi tua 1,000 o filltiroedd, a dywedwyd wrtho iddo fod o fewn can milltir i’w cartref.[[wi]] Ef oedd maer cyntaf tref Manti. Yn 1852 aeth adref i Gymru ar ail genhadaeth, ac yn 1856 daeth â chwmni mawr arall dros y môr. Bu farw yn Utah ar 3 Ionawr 1862, yn hanner cant ac un oed.[[en,bd,db]]",
    "-> story-madog.html | Madog ab Owain Gwynedd, a hwyliodd i’r gorllewin i America",
    "## Côr o’r bryniau",
    "Dilynodd miloedd yn rhagor y ffordd a agorodd ef.[[ws]] Ymsefydlasant yn Salt Lake City, yn Willard a Spanish Fork, ac mewn tref yn Utah sy’n dwyn yr enw Wales.[[ue]] Croesodd bachgen o Bencader, Evan Stephens, gyda’i deulu yn 1866, ac yn 1890 gwnaed ef yn arweinydd y côr a gychwynnodd John Parry.[[es]] Yn 1893 aeth â 250 o’i gantorion i’r Eisteddfod fawr yn Ffair y Byd yn Chicago, ac ar 8 Medi enillasant yr ail wobr, tua £206 (mil o ddoleri).[[cn,mw]]",  # pounds-ok: 1893 rate, 4.86 dollars to the pound
    "Mae’r Welsh Saints Project ym Mhrifysgol Brigham Young bellach yn olrhain yr ymfudwyr bob yn un, a dechreuodd gyda Ronald Dennis, un o ddisgynyddion Dan Jones, a drodd yr hen bapurau a llythyrau Cymraeg i’r Saesneg. Yn ôl ei amcangyfrif mae tuag un o bob pump o bobl Utah o dras Gymreig.[[ws,pm]] Rhoddwyd llawer o’r rhai a ganai ar fwrdd y Buena Vista i orwedd ar lan y Missouri, ac ni welsant y dyffryn. Ond aeth y canu yn ei flaen hebddynt, dros y gwastadeddau ac i mewn i gôr y mae’r byd i gyd yn ei adnabod. Pan ofynnodd dieithriaid ar y ffordd pwy a’i dysgodd, bryniau Cymru oedd yr ateb.[[ch,tr,jp]]",
])

STORY = dict(id="welsh-mormons-1849", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("story-point-of-ayr-talacre.html", "The Point of Ayr and Talacre", "Y Parlwr Du a Thalacre"), ("story-cholera-in-wales.html", "Cholera in Wales", "Y colera yng Nghymru"),
         ("story-male-voice-choirs.html", "The Male Voice Choirs", "Y corau meibion"), ("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful"),
         ("story-the-welsh-in-liverpool.html", "The Welsh in Liverpool", "Cymry Lerpwl"),
         ("story-halkyn-mountain.html", "Halkyn Mountain", "Mynydd Helygain"), ("town-llanybydder.html", "Llanybydder", "Llanybydder")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 26 February 1849 a ship left Liverpool with 249 Welsh Mormons singing to the harp. Captain Dan Jones of Halkyn led them past cholera on the great rivers and over the plains, and their singers were the heart of the first Tabernacle Choir.",
  sumCy="Ar 26 Chwefror 1849 gadawodd llong Lerpwl a 249 o Formoniaid Cymru arni’n canu i’r delyn. Arweiniodd Capten Dan Jones o Helygain hwy drwy’r colera ar yr afonydd mawr a thros y gwastadeddau, a’u cantorion oedd calon Côr y Tabernacl cyntaf.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"welsh-mormons-1849": dict(cy_slug="mormoniaid-cymru-1849", picture="c:George Childs Dowlais Ironworks 1840.jpg",
    related=["point-of-ayr-talacre", "cholera-in-wales", "male-voice-choirs"], subjects=["modern"], dwb=[],
    refs=[
      (_B, "Ronald D. Dennis", "The Call of Zion: The Story of the First Welsh Mormon Emigration", "Religious Studies Center, Brigham Young University, 1987",
       "The full story, with the passengers and their letters. Free to read.", "Yr hanes llawn, gyda’r teithwyr a’u llythyrau. Am ddim i’w ddarllen.", _GZ),
      (_W, "David Williams", "JONES, DANIEL (1811–1861), Mormon missionary", "Dictionary of Welsh Biography",
       "The captain, from the National Library of Wales.", "Y capten, o Lyfrgell Genedlaethol Cymru.", _DB),
      (_W, "Jill Morgan", "PARRY, JOHN (1789–1868), stonemason and musician", "Dictionary of Welsh Biography, 2024",
       "The first conductor of the choir.", "Arweinydd cyntaf y côr.", _JP),
      (_W, "Jill Morgan", "Swansea Docks, the Troubadour and the Latter Day Saints", "People’s Collection Wales, 2022",
       "The families who gathered at Swansea, with their portraits.", "Y teuluoedd a ddaeth ynghyd yn Abertawe, gyda’u lluniau.", _TB),
      (_O, "Ronald D. Dennis", "Captain Dan Jones and the Welch Indians", "Dialogue, volume 18, number 4, 1985",
       "His search for the people of Madog.", "Ei ymchwil am bobl Madog.", _WI),
      (_W, "Brigham Young University", "The Welsh Saints Project", "Center for Family History and Genealogy",
       "Look up an emigrant by name.", "Chwiliwch am ymfudwr wrth ei enw.", _WS),
    ])}
