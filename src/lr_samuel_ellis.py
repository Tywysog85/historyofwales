"""Samuel Ellis, Ellis Island and the Welsh who came through it: a long read (story-samuel-ellis-ellis-island.html,
/en/long-reads/samuel-ellis-ellis-island, /cy/erthyglau/samuel-ellis-ynys-ellis). For 20 January 2027.

20 January is the day in 1785 when he advertised the island. It is not his birthday.
His Welsh birth: People’s Collection Wales calls him ‘a Welshman’. The American papers read for this page do not give a birthplace.
Wrexham was taken out at the second check, 26 December 2026: no page naming it could be opened and read.
Fort Gibson: the Park Service dates the name to 1813, but Colonel James Gibson was wounded at Fort Erie in September 1814, so no year is given.
Purchase: 18 November 1774 (the Ellis Island Library’s chronology, 1994, revised 2001); Unrau has only ‘by 1785’.
Read for this page (no Wikipedia): the National Park Service chronologies; Harlan D. Unrau, Historic Resource Study: Ellis Island, vols 1 and 2;
the government’s legal opinion on the island, 1963; New Jersey v. New York, 523 U.S. 767; Ronald L. Lewis, Iron Artisans; James J. Davis, The Iron
Puddler; the US Department of Labor; the Miller Center; People’s Collection Wales; MeasuringWorth.
Thomas Lloyd: the deed is to ‘Thomas Lloyd’ (legal opinion) or ‘Thomas and Patience Lloyd’ (Park Service); Glenn and the New York State Museum both
marry Patience Story, widow, to him, and Glenn makes him Thomas Lloyd of Dolobran. The island then went to Enoch Story, her son’s name.
The 52,848 is for every port of the United States, 1899 to 1931, not for Ellis Island alone.
"""
from lrkit import PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-sel-")
_NPS = "https://www.nps.gov/elis/learn/historyculture/ellis-island-chronology.htm"
_EAR = "https://www.nps.gov/elis/learn/historyculture/places_colonial_early_american.htm"
_LIB = "http://www.schundler.net/Ellis%20Island%20Chronology%20Timeline.pdf"
_LEG = "https://npshistory.com/publications/stli/ellis-island-legal-status.pdf"
_UN1 = "https://npshistory.com/publications/stli/hrs-v1.pdf"
_UN2 = "https://npshistory.com/publications/stli/hrs-v2.pdf"
_SCT = "https://tile.loc.gov/storage-services/service/ll/usrep/usrep523/usrep523767/usrep523767.pdf"
_PCW = "https://www.peoplescollection.wales/content/working-abroad-welsh-emigration"
_LEW = "https://upittpress.org/wp-content/uploads/2023/03/9780822947622exr.pdf"
_PUD = "https://www.gutenberg.org/ebooks/1297"
_STO = "https://exhibitions.nysm.nysed.gov/albany/bios/s/rostory.html"
_GLE = "https://archive.org/details/cu31924010481723"
_DOL = "https://www.dol.gov/general/aboutdol/history/davis"
_MIL = "https://millercenter.org/president/harding/essays/davis-1921-james-secretary-of-labor"
_MW = "https://www.measuringworth.com/datasets/exchangepound/"

FIGS = {
    "sel-station": fig("Immigrant Landing Station, N.Y. LCCN97502077.jpg", "A. Loeffler, Library of Congress", PD,
        "The immigration station on Ellis Island in 1905, with ferries at the landing stage",
        "Yr orsaf fewnfudo ar Ynys Ellis yn 1905, a fferïau wrth y lanfa", 932, 725),
    "sel-tredegar": fig("Tredegar Clock and Former Town Hall - geograph.org.uk - 5487889.jpg", "Chris Andrews", SA2,
        "Tredegar town clock. James J. Davis, born in the town in 1873, had charge of America’s immigration stations from 1921",
        "Cloc tref Tredegar. James J. Davis, a aned yn y dref yn 1873, a ofalai am orsafoedd mewnfudo America o 1921", 1280, 960),
}

CITES = dict([
    _src("nps", "National Park Service, chronology", "Gwasanaeth y Parciau Cenedlaethol, cronoleg", "Ellis Island Chronology", "US National Park Service", "Gwasanaeth Parciau Cenedlaethol yr Unol Daleithiau",
         "The owners and names of the island, the pirate, the advertisement of 20 January 1785, the will, the fort, the powder and the opening of 1892.",
         "Perchnogion ac enwau’r ynys, y môr-leidr, hysbyseb 20 Ionawr 1785, yr ewyllys, y gaer, y powdwr ac agoriad 1892.", _NPS),
    _src("ear", "National Park Service, early New York", "Gwasanaeth y Parciau, Efrog Newydd gynnar", "Colonial and Early American New York", "US National Park Service", "Gwasanaeth Parciau Cenedlaethol yr Unol Daleithiau",
         "Samuel Ellis, ‘a New York merchant’, and the words ‘That pleasant situated island’ from his notice.",
         "Samuel Ellis, ‘a New York merchant’, a’r geiriau ‘That pleasant situated island’ o’i hysbysiad.", _EAR),
    _src("lib", "Ellis Island Library, timeline", "Llyfrgell Ynys Ellis, llinell amser", "Ellis Island: Chronology Timeline (1674–2001)", "Barry Moreno, Ellis Island Library, 1994, revised 2001", "Barry Moreno, Llyfrgell Ynys Ellis, 1994, diwygiwyd 2001",
         "Ellis of 1 Greenwich Street bought the island on 18 November 1774; the museum opened on 10 September 1990.",
         "Prynodd Ellis, o 1 Greenwich Street, yr ynys ar 18 Tachwedd 1774; agorodd yr amgueddfa ar 10 Medi 1990.", _LIB),
    _src("leg", "Ellis Island: Its Legal Status, 1963", "Ellis Island: Its Legal Status, 1963", "Ellis Island: Its Legal Status", "Opinion for the US government, 11 February 1963", "Barn gyfreithiol i lywodraeth yr Unol Daleithiau, 11 Chwefror 1963",
         "The three Oyster Islands, the names Kioshk and Gull Island, the deeds, the words of the will and the three daughters, each with its reference in the records.",
         "Y tair Ynys Wystrys, yr enwau Kioshk a Gull Island, y gweithredoedd, geiriau’r ewyllys a’r tair merch, pob un â’i chyfeirnod yn y cofnodion.", _LEG),
    _src("cac", "National Park Service, Castle Clinton", "Gwasanaeth y Parciau, Castle Clinton", "Castle Clinton: The Aquarium Era", "US National Park Service", "Gwasanaeth Parciau Cenedlaethol yr Unol Daleithiau",
         "Castle Garden closed as the landing place in 1890, and the work moved to the Barge Office while Ellis Island was being built.",
         "Caeodd Castle Garden fel glanfa yn 1890, a symudodd y gwaith i’r Barge Office tra codid Ynys Ellis.", "https://www.nps.gov/cacl/learn/historyculture/aquarium-era.htm"),
    _src("una", "Unrau, Ellis Island, volume 1", "Unrau, Ellis Island, cyfrol 1", "Historic Resource Study (Historical Component): Ellis Island, volume 1", "Harlan D. Unrau, National Park Service, 1984", "Harlan D. Unrau, Gwasanaeth y Parciau Cenedlaethol, 1984",
         "The short history of the island, the stations of 1892 and 1900, the record day of 17 April 1907, the literacy test, and the tables of arrivals by people, pp. 190–191.",
         "Hanes byr yr ynys, gorsafoedd 1892 a 1900, diwrnod mawr 17 Ebrill 1907, y prawf darllen, a thablau’r rhai a gyrhaeddodd fesul pobl, tt. 190–191.", _UN1),
    _src("unb", "Unrau, Ellis Island, volume 2", "Unrau, Ellis Island, cyfrol 2", "Historic Resource Study (Historical Component): Ellis Island, volume 2", "Harlan D. Unrau, National Park Service, 1984", "Harlan D. Unrau, Gwasanaeth y Parciau Cenedlaethol, 1984",
         "Papers of the time: the doctors, the chalk marks, the railway room, and the letter of 1921 about the ‘Kissing Post’.",
         "Papurau’r cyfnod: y meddygon, y marciau sialc, ystafell y rheilffordd, a llythyr 1921 am y ‘Kissing Post’.", _UN2),
    _src("sct", "US Supreme Court, 1998", "Goruchaf Lys UDA, 1998", "New Jersey v. New York, 523 U.S. 767", "Supreme Court of the United States, 1998", "Goruchaf Lys yr Unol Daleithiau, 1998",
         "‘The eponymous Samuel Ellis’, his heirs the last private owners, and the 24.5 acres of made ground.",
         "‘The eponymous Samuel Ellis’, ei etifeddion yn berchnogion preifat olaf, a’r 24.5 erw o dir gwneud.", _SCT),
    _src("pcw", "People’s Collection Wales", "Casgliad y Werin Cymru", "Working Abroad: Welsh emigration", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "Calls Samuel Ellis ‘a Welshman who owned an inn there in the 18th century’.",
         "Yn galw Samuel Ellis yn ‘a Welshman who owned an inn there in the 18th century’.", _PCW),
    _src("lew", "Ronald L. Lewis, Iron Artisans", "Ronald L. Lewis, Iron Artisans", "Iron Artisans: Welsh Immigrants and the American Age of Steel, chapter 1", "Ronald L. Lewis, University of Pittsburgh Press, 2023", "Ronald L. Lewis, Gwasg Prifysgol Pittsburgh, 2023",
         "How many went, what work they did, where they settled, and why more did not go.",
         "Faint a aeth, pa waith a wnaent, ble yr ymsefydlasant, a pham nad aeth mwy.", _LEW),
    _src("pud", "James J. Davis, The Iron Puddler", "James J. Davis, The Iron Puddler", "The Iron Puddler: My Life in the Rolling Mills and What Came of It", "James J. Davis, 1922; Project Gutenberg", "James J. Davis, 1922; Project Gutenberg",
         "Tredegar, the singing, the feather beds, Castle Garden in April 1881, and the family he let in.",
         "Tredegar, y canu, y gwelyau plu, Castle Garden yn Ebrill 1881, a’r teulu a adawodd i mewn.", _PUD),
    _src("sto", "New York State Museum, Robert Story", "Amgueddfa Talaith Efrog Newydd, Robert Story", "Robert Story", "Stefan Bielinski, New York State Museum", "Stefan Bielinski, Amgueddfa Talaith Efrog Newydd",
         "Patience Story, widow, and her children Enoch and Mercy; her marriage to Thomas Lloyd at Flushing, 27th of the 10th month, 1684.",
         "Patience Story, gweddw, a’i phlant Enoch a Mercy; ei phriodas â Thomas Lloyd yn Flushing, 27ain o’r 10fed mis, 1684.", _STO),
    _src("gle", "Glenn, Merion in the Welsh Tract", "Glenn, Merion in the Welsh Tract", "Merion in the Welsh Tract, pp. 341–342", "Thomas Allen Glenn, Norristown, 1896", "Thomas Allen Glenn, Norristown, 1896",
         "Thomas Lloyd of Dolobran married first Mary Jones of Welshpool and second Patience, widow of Robert Story.",
         "Priododd Thomas Lloyd, Dolobran, yn gyntaf Mary Jones o’r Trallwng ac yn ail Patience, gweddw Robert Story.", _GLE),
    _src("dol", "US Department of Labor", "Adran Lafur yr Unol Daleithiau", "Hall of Secretaries: James J. Davis", "US Department of Labor", "Adran Lafur yr Unol Daleithiau",
         "Immigration was the main business of his time; the only Secretary to serve three presidents.",
         "Mewnfudo oedd prif waith ei gyfnod; yr unig Ysgrifennydd i wasanaethu tri arlywydd.", _DOL),
    _src("mil", "Miller Center, James J. Davis", "Canolfan Miller, James J. Davis", "James J. Davis (1921–1923)", "Miller Center, University of Virginia", "Canolfan Miller, Prifysgol Virginia",
         "Born in Wales on 27 October 1873; at work in the mills at eleven; Secretary until 1930, then senator.",
         "Ganed yng Nghymru ar 27 Hydref 1873; yn gweithio yn y melinau yn un ar ddeg; Ysgrifennydd hyd 1930, yna seneddwr.", _MIL),
    _src("mw", "MeasuringWorth", "MeasuringWorth", "Dollar–pound exchange rate from 1791", "MeasuringWorth", "MeasuringWorth",
         "The rates for 1808, 1890, 1892 and 1900: 4.63, 4.86, 4.87 and 4.86 dollars to the pound.", "Cyfraddau 1808, 1890, 1892 a 1900: 4.63, 4.86, 4.87 a 4.86 doler i’r bunt.", _MW),  # pounds-ok: the exchange rate itself
])

TITLE = "Samuel Ellis and Ellis Island: The Welsh at America’s Gate"
TITLE_CY = "Samuel Ellis ac Ynys Ellis: Y Cymry wrth Borth America"

P_EN = _own([
    "On 20 January 1785 the readers of Loudon’s New York Packet could have bought an island. ‘That pleasant situated island,’ said the notice. It lay in the harbour, off the New Jersey shore, and the man who wanted to sell it was a merchant named Samuel Ellis.[[nps,ear]]",
    "Nobody would have it. He kept it until he died, and his name stayed on it afterwards.[[ear,leg]] More than twelve million people were to cross the sea and land there, and tens of thousands of the Cymry (the Welsh) came to America in the same years.[[una]]",
    "People’s Collection Wales calls him a Welshman who owned an inn on the island.[[pcw]] So the best-known gate into America carries a Welshman’s name.",
    "|| Who | Samuel Ellis, merchant of New York, who died in 1794",
    "|| From | Wales, says People’s Collection Wales",
    "|| Home | 1 Greenwich Street, Manhattan",
    "|| Bought the island | 18 November 1774",
    "|| An earlier owner | Thomas Lloyd of Dolobran, Montgomeryshire, 1686",
    "|| Tried to sell it | 20 January 1785",
    "|| Immigration station | 1 January 1892 to November 1954",
    "|| Welsh people let into America | 52,848 from 1899 to 1931, at all ports",
    "## Three Acres and a Bed of Oysters",
    "The island was about three acres when he had it.[[una,leg]] The Mohegan people had called it Kioshk, or Gull Island. The Dutch bought it from them in 1630. It was one of three Oyster Islands in the bay, and because it was the second in size it was Little Oyster Island.[[leg]]",
    "In the 1670s the governor, Sir Edmund Andros, gave it to Captain William Dyre, who collected the customs and was afterwards mayor of New York. So it was Dyre’s Island.[[nps]]",
    "On 23 April 1686 he sold it to Thomas and Patience Lloyd.[[nps,leg]] Patience was the widow of Robert Story, a merchant of New York, and she had married Thomas Lloyd on Long Island in December 1684.[[sto,gle]] He was one of the Lloyds of Dolobran, in Montgomeryshire. He had been eight years a prisoner at Welshpool for being a Quaker, and had brought his family to Pennsylvania in 1683. By the time that he bought the island he was president of the council there, and he was afterwards deputy governor for William Penn.[[gle]][[cite:wt-dwb-lloyd]]",
    "So there is one Welsh owner whose birth and family nobody need argue about, and he had the place almost ninety years before Samuel Ellis. He passed it on to Enoch and Mary Story, and Enoch was the name of Patience’s own son.[[leg,sto]] By 1730 it was called Bucking Island.[[nps]]",
    "In 1765 a pirate named Anderson was hanged there, and others after him. The place was called Gibbet Island for a time.[[nps]] It is not a name that an owner would have chosen.",
    "## What the Papers Say about Samuel Ellis",
    "Samuel Ellis, of 1 Greenwich Street, Manhattan, bought the island on 18 November 1774. That is the date given by the library on Ellis Island itself.[[lib]] The Revolution began the next year. When it was over he put his notice in the newspaper, and there were no takers.[[lib,ear]]",
    "The next paper is his will. He died in 1794, and he left ‘Oyster Island, commonly known by the name Ellis’s Island’ to a child that was not yet born. It was to go to the baby of his daughter Catherine Westervelt, ‘should it be a son’.[[leg]] The boy must be called Samuel Ellis.[[nps,lib]]",
    "It was a boy, and Catherine gave him the name. But little Samuel died very young.[[nps,leg]] The island passed to other hands in the family, and in 1806 a grandson, Samuel Ellis Ryerson, made it over by deed to a man named John A. Berry. The old man had two other daughters, Elizabeth Ryerson and Rachel Cooder, and that deed names them both.[[leg]]",
    "So there is a street and a number, a purchase, a notice, a will, three daughters and two boys called after him. It is a good deal to know about a merchant of that time. The American papers set out by the government’s own lawyers and historians say nothing of where he was born.[[leg,una]]",
    "In Wales he is counted as one of our own, and People’s Collection Wales says it in so many words: ‘a Welshman’.[[pcw]] The town or parish that he came from is still to be found. A baptism in a register, a ship’s list or a letter home would give its name.",
    "The surname is at home in Wales. Rowland Ellis of Bryn Mawr, near Dolgellau, carried it to Pennsylvania in the year that Thomas Lloyd bought the island.[[cite:k6-rellis-dwb]]",
    "## Guns and Gunpowder",
    "In the year that Samuel Ellis died there was fear of war with France and with Britain. New York threw up banks of earth on his island to defend the harbour.[[una]] The work had been going on for four years when Ebenezer Stevens, who had charge of it, pointed out that the island still belonged to the Ellis family.[[nps]]",
    "It was put right in 1808. The State of New York took the island from the heirs and passed it to the United States for about £2,160 (10,000 dollars).[[nps,una,mw]] They built a battery of twenty guns, a magazine and a barracks. It was named Fort Gibson, after Colonel James Gibson, who was fatally wounded at Fort Erie in the War of 1812.[[ear,nps]] The garrison never fired at an enemy.[[nps]]",
    "After that the navy kept its gunpowder there. The people of New York and Jersey City did not care for that. There were complaints in the newspapers in 1868, and in 1876, and in 1889.[[nps]] In 1890 Congress had the powder taken away, and voted about £15,400 (75,000 dollars) to get the island ready for a different use.[[nps,una,mw]]",
    "## The Gate Opens",
    "Until then people coming to New York had landed at Castle Garden, on the tip of Manhattan. It was run by the State, and it was not big enough.[[una]] In 1890 the government of the United States took over the work, and it wanted an island, where people could be counted and looked at before they went ashore. While the new station was being built, they were seen at the Barge Office, at the tip of Manhattan.[[cac]]",
    "The station was opened on 1 January 1892. The first through was Annie Moore, from Ireland.[[nps,una]] It was built of wood, and had cost about £103,000 (500,000 dollars).[[una,mw]] On 15 June 1897 it burned down. Everybody was got out alive, but most of the old records of immigrants, going back to 1855, were burnt.[[una]]",
    "The work went back to the Barge Office while they built again,[[nps]] in brick and limestone, for about £309,000 (1,500,000 dollars). The new station took its first 2,251 people on 17 December 1900.[[una,mw]] It is the one that everybody knows from the photographs, with its four towers.",
    "!! sel-station",
    "It was meant to deal with half a million a year. In 1907 it had 1,004,756. The busiest day of all was 17 April that year, when 11,747 people went through.[[una]] That is as if the whole of a Welsh town had landed in a day. In the same year 195,540 were kept back on the island for a time.[[una]]",
    "The island had to grow to hold them. They went on filling in round its shore for forty-two years, and added twenty-four and a half acres to Samuel Ellis’s three.[[sct]]",
    "## Up the Stairs",
    "Passengers with money, in the first and second class, were seen on board and went straight ashore in Manhattan. It was the steerage that went to the island.[[una]]",
    "They came up a stairway, and at the top a man stamped their cards. Then they walked in line between iron rails while the doctors watched them. One looked at the scalp and the way a person walked. Another looked for lameness, or weakness, or a rupture. If he was not satisfied he made a mark on the coat with chalk. At the end of the rail stood the man who turned back the eyelids, to look for the eye disease called trachoma.[[unb]]",
    "Those with no chalk on them turned one way, and those with chalk turned the other.[[unb]]",
    "Upstairs was the great hall, 200 feet long and 100 wide, with a roof 56 feet up.[[una]] There the inspector sat with the ship’s list in front of him. It gave the name, the age and the trade, and whether the person was married, and could read and write.[[una]] Most of the workers from Wales had a trade that America wanted, and friends or relations waiting for them.[[lew]]",
    "From 1917 nearly everybody over sixteen had to show that they could read. It might be in any language, and the test was no more than forty easy words.[[una]] Cymraeg would do as well as English.",
    "Then it was down to the railway room, where the train tickets were sold.[[unb]] On the ground floor too, in the part where people were let go, there was a spot that everyone called the Kissing Post.[[unb]]",
    "## How Many Were Welsh",
    "The clerks began to write down each person’s people, as well as country, in the summer of 1898. ‘Welsh’ had a line of its own. In the first year there were 1,359. In 1907 there were 2,754. By the summer of 1931 the total was 52,848.[[una]] That is for every port in the United States, and about three out of four immigrants in the years of the station came by way of Ellis Island.[[una]]",
    "It is a small figure beside the millions from Italy and from eastern Europe. Fewer of the Cymry went, for their numbers, than of the English, the Scots or the Irish.[[lew]] The reason was at home. In the second half of the nineteenth century the pits, the ironworks and the tinplate works of south Wales grew so fast that they drew people in by the tens of thousands, and a man from the farms who wanted a wage could find one without crossing the sea.[[lew]]",
    "Two out of three of the Welsh workers who did cross the sea were skilled men or had a profession. Three out of four of the Welsh workers whose trade is known were in coal or in iron and steel. Seven out of ten of the ironworkers and tinplaters went back to the trade they had left.[[lew]] They knew where they were going, too. An uncle was there already, or a cousin, or a friend. There were Welsh neighbours waiting in Scranton and Wilkes-Barre, in Pittsburgh and in Youngstown.[[lew]]",
    "A man from Wales went to see them. David Davies, who edited daily papers in Cardiff and Swansea, went round the American mill towns in 1897 and 1898, and he reckoned that there were seven thousand Welshmen in the works. The true figure for the steel trade was more than ten thousand, Ronald Lewis thinks, and with their wives and children they came to forty thousand or more.[[lew]]",
    "William Davey was born in Briton Ferry and went out as a boy. He remembered that his parents’ house at McKeesport, in Pennsylvania, was ‘the rendezvous for all those who came from Wales looking for a job’.[[lew]]",
    "-> story-welsh-presidents.html | The presidents of America with Welsh roots",
    "## The Feather Beds",
    "One of the Welsh children who came into New York would one day have charge of the whole gate.",
    "He was James Davis, born at Tredegar on 27 October 1873.[[pud,mil]] He joined a singing society when he was six. The whole land of Wales echoes, he wrote, ‘with the folk songs of a people who sing because they must’.[[pud]] His father went ahead to America to earn the passage money. In April 1881 his mother followed, with six children, in the steerage.[[pud]]",
    "!! sel-tredegar",
    "She sold the bedsteads and the furniture, but she took the feather beds. She had been years saving for them. They landed at Castle Garden, and were passed, and were put out on the dock. The feather beds had been stolen, and the money with them.[[pud]]",
    "She had six hungry children and nothing to buy food with. Then two of the boys got lost in the traffic. For two days she walked the streets and asked at the police stations, and she found them in the end in a home for lost children. A policeman had already asked if he could keep the little one with the curls. A man from the old country lent her the money for the hotel. And after all that she stood on Broadway, and looked at the fine buildings, and said: ‘This is the place for my boys.’[[pud]]",
    "James was at work before the month was out, and in the iron mills at eleven.[[pud,mil]] In 1921 President Harding made him Secretary of Labor, and the immigration stations of the United States came under his department.[[dol,mil]]",
    "He went to see them. They kept to the letter of the law, he thought, and wanted some kindness as well.[[pud]] That year Congress passed the first law to limit the numbers from each country in Europe, and it was his duty to carry it out.[[una]] He held the post for nine years, under three presidents.[[dol,mil]]",
    "One day he heard of a father and mother and four small children who were to be sent back over some point of the rules. They were already on the ship. He had been one of such a family himself, he said, at that same port, forty years before. He wrote the order, and they were taken off just before she sailed. He told the mother that the baby in her arms might be Secretary of Labor in forty years’ time.[[pud]]",
    "-> town-tredegar.html | Tredegar and its people",
    "## After the Crowds",
    "The island had come through a good deal by then. On 30 July 1916 a store of explosives at Black Tom Wharf, close by, was blown up by German agents, and the buildings on Ellis Island were badly damaged. The great hall was given a new arched ceiling of tiles and a red tiled floor. In 1918 and 1919 the army and navy filled the place with sick and wounded men.[[una]]",
    "The great days ended in 1924, when people began to be examined before they left home. The station went on as a place to hold those whose papers were in doubt, and it was closed for good in November 1954.[[una]] The government tried to sell the island, and once more nobody would give the price.[[leg]] Samuel Ellis could have told them.",
    "In 1965 President Johnson joined it to the Statue of Liberty as a national monument.[[una]] The great hall was mended, and opened as a museum on 10 September 1990.[[lib]] Then New York and New Jersey went to law about whose it was. In 1998 the Supreme Court gave the new ground to New Jersey and left the old three acres with New York. In setting out the story the judges had to begin with the Oyster Islands, and with the man they called ‘the eponymous Samuel Ellis’.[[sct]]",
    "So there is a line on the map today round the piece of land that he bought in 1774. You could walk across it in a minute or two. He wanted to be rid of it, and then he wanted a grandson to have it, so long as the boy kept the name.",
    "The boy did not live, but the name did. It is on the museum and in the reports of the Supreme Court, and in the family story of millions of Americans, some of them from Tredegar and Briton Ferry. It was a merchant’s surname, put on three acres of ground among the oyster beds. If a parish register in Wales has him in it, one line of ink will be enough to bring Samuel Ellis home.",
])

P_CY = _own([
    "Ar 20 Ionawr 1785 gallai darllenwyr y Loudon’s New York Packet fod wedi prynu ynys. Ynys ddymunol ei safle, meddai’r hysbysiad. Yn yr harbwr yr oedd, oddi ar lan New Jersey, a’r gŵr a fynnai ei gwerthu oedd masnachwr o’r enw Samuel Ellis.[[nps,ear]]",
    "Ni fynnai neb mohoni. Cadwodd hi nes iddo farw, ac arhosodd ei enw arni wedyn.[[ear,leg]] Byddai mwy na deuddeg miliwn o bobl yn croesi’r môr ac yn glanio yno, a daeth degau o filoedd o Gymry i America yn yr un blynyddoedd.[[una]]",
    "Cymro a oedd yn berchen tafarn ar yr ynys yw ef yn ôl Casgliad y Werin Cymru.[[pcw]] Felly enw Cymro sydd ar y porth enwocaf i America.",
    "|| Pwy | Samuel Ellis, masnachwr yn Efrog Newydd, a fu farw yn 1794",
    "|| O ble | Cymru, yn ôl Casgliad y Werin Cymru",
    "|| Cartref | 1 Greenwich Street, Manhattan",
    "|| Prynodd yr ynys | 18 Tachwedd 1774",
    "|| Perchennog cynharach | Thomas Lloyd o Ddolobran, Sir Drefaldwyn, 1686",
    "|| Ceisiodd ei gwerthu | 20 Ionawr 1785",
    "|| Gorsaf fewnfudo | 1 Ionawr 1892 hyd Dachwedd 1954",
    "|| Cymry a dderbyniwyd i America | 52,848 o 1899 hyd 1931, ym mhob porthladd",
    "## Tair Erw a Gwely o Wystrys",
    "Tua thair erw oedd yr ynys pan oedd ef yn berchen arni.[[una,leg]] Kioshk, neu Ynys y Gwylanod, oedd enw’r bobl Mohegan arni. Prynodd yr Iseldirwyr hi ganddynt yn 1630. Roedd yn un o dair Ynys Wystrys yn y bae, a chan mai hi oedd yr ail o ran maint, Ynys Wystrys Fach oedd hi.[[leg]]",
    "Yn y 1670au rhoddodd y llywodraethwr, Syr Edmund Andros, hi i’r Capten William Dyre, a gasglai’r tollau ac a fu wedyn yn faer Efrog Newydd. Felly Ynys Dyre oedd hi.[[nps]]",
    "Ar 23 Ebrill 1686 gwerthodd ef hi i Thomas a Patience Lloyd.[[nps,leg]] Gweddw Robert Story, masnachwr yn Efrog Newydd, oedd Patience, a phriododd Thomas Lloyd ar Long Island yn Rhagfyr 1684.[[sto,gle]] Un o Lwydiaid Dolobran, yn Sir Drefaldwyn, oedd ef. Bu’n garcharor yn y Trallwng am wyth mlynedd am fod yn Grynwr, a daethai â’i deulu i Bennsylvania yn 1683. Erbyn iddo brynu’r ynys roedd yn llywydd y cyngor yno, a bu wedyn yn ddirprwy lywodraethwr dros William Penn.[[gle]][[cite:wt-dwb-lloyd]]",
    "Felly dyma un perchennog o Gymro nad oes raid i neb ddadlau am ei eni na’i deulu, a bu’r lle ganddo bron i naw deg o flynyddoedd cyn Samuel Ellis. Trosglwyddodd hi i Enoch a Mary Story, ac Enoch oedd enw mab Patience ei hun.[[leg,sto]] Erbyn 1730 Bucking Island oedd ei henw.[[nps]]",
    "Yn 1765 crogwyd môr-leidr o’r enw Anderson yno, ac eraill ar ei ôl. Ynys y Crocbren oedd enw’r lle am gyfnod.[[nps]] Nid enw y byddai perchennog wedi’i ddewis mohono.",
    "## Yr Hyn a Ddywed y Papurau am Samuel Ellis",
    "Prynodd Samuel Ellis, o 1 Greenwich Street, Manhattan, yr ynys ar 18 Tachwedd 1774. Dyna’r dyddiad a rydd y llyfrgell ar Ynys Ellis ei hun.[[lib]] Y flwyddyn wedyn dechreuodd y Chwyldro. Wedi iddo ddod i ben rhoddodd ei hysbysiad yn y papur newydd, ac ni ddaeth yr un prynwr.[[lib,ear]]",
    "Ei ewyllys yw’r papur nesaf. Bu farw yn 1794, a gadawodd Ynys yr Wystrys, a adwaenid yn gyffredin fel Ynys Ellis, i blentyn nad oedd eto wedi’i eni. Âi i faban ei ferch Catherine Westervelt, os mab a fyddai.[[leg]] Rhaid oedd galw’r bachgen yn Samuel Ellis.[[nps,lib]]",
    "Bachgen ydoedd, a rhoddodd Catherine yr enw iddo. Ond bu farw Samuel bach yn ifanc iawn.[[nps,leg]] Aeth yr ynys i ddwylo eraill yn y teulu, ac yn 1806 trosglwyddodd ŵyr, Samuel Ellis Ryerson, hi drwy weithred i ddyn o’r enw John A. Berry. Roedd gan yr hen ŵr ddwy ferch arall, Elizabeth Ryerson a Rachel Cooder, ac mae’r weithred honno’n enwi’r ddwy.[[leg]]",
    "Felly mae gennym stryd a rhif, pryniant, hysbysiad, ewyllys, tair merch a dau fachgen a enwyd ar ei ôl. Mae’n gryn dipyn i’w wybod am fasnachwr o’r oes honno. Nid yw’r papurau Americanaidd a osodwyd allan gan gyfreithwyr a haneswyr y llywodraeth ei hun yn dweud dim am ei fan geni.[[leg,una]]",
    "Yng Nghymru cyfrifir ef yn un ohonom ni, a dywed Casgliad y Werin Cymru hynny’n blaen: Cymro oedd ef.[[pcw]] Mae’r dref neu’r plwyf y daeth ohono eto i’w ganfod. Byddai bedydd mewn cofrestr, rhestr llong neu lythyr adref yn rhoi’r enw.",
    "Mae’r cyfenw’n gartrefol yng Nghymru. Aeth Rowland Ellis o’r Bryn Mawr, ger Dolgellau, ag ef i Bennsylvania yn y flwyddyn y prynodd Thomas Lloyd yr ynys.[[cite:k6-rellis-dwb]]",
    "## Gynnau a Phowdwr",
    "Yn y flwyddyn y bu farw Samuel Ellis roedd ofn rhyfel â Ffrainc ac â Phrydain. Cododd Efrog Newydd gloddiau pridd ar ei ynys i amddiffyn yr harbwr.[[una]] Roedd y gwaith wedi bod ar droed am bedair blynedd pan sylwodd Ebenezer Stevens, a ofalai amdano, mai teulu Ellis oedd yn dal yn berchen ar yr ynys.[[nps]]",
    "Unionwyd pethau yn 1808. Cymerodd Talaith Efrog Newydd yr ynys oddi ar yr etifeddion a’i throsglwyddo i’r Unol Daleithiau am tua £2,160 (10,000 o ddoleri).[[nps,una,mw]] Codasant fatri o ugain gwn, ystorfa bowdwr a barics. Enwyd y lle’n Fort Gibson, ar ôl y Cyrnol James Gibson, a glwyfwyd yn angheuol yn Fort Erie yn Rhyfel 1812.[[ear,nps]] Ni saethodd y garsiwn at yr un gelyn.[[nps]]",
    "Wedi hynny cadwai’r llynges ei phowdwr gwn yno. Nid oedd hynny wrth fodd pobl Efrog Newydd a Jersey City. Bu cwyno yn y papurau newydd yn 1868, ac yn 1876, ac yn 1889.[[nps]] Yn 1890 parodd y Gyngres symud y powdwr, a phleidleisio tua £15,400 (75,000 o ddoleri) i baratoi’r ynys at ddefnydd gwahanol.[[nps,una,mw]]",
    "## Agor y Porth",
    "Hyd hynny, yn Castle Garden, ar drwyn Manhattan, y glaniai pobl a ddôi i Efrog Newydd. Y Dalaith a’i rhedai, ac nid oedd yn ddigon mawr.[[una]] Yn 1890 cymerodd llywodraeth yr Unol Daleithiau’r gwaith drosodd, ac roedd arni eisiau ynys, lle gellid cyfrif pobl ac edrych arnynt cyn iddynt fynd i’r lan. Tra oedd yr orsaf newydd yn cael ei chodi, yn y Barge Office, ar drwyn Manhattan, y gwelid hwy.[[cac]]",
    "Agorwyd yr orsaf ar 1 Ionawr 1892. Y gyntaf drwodd oedd Annie Moore, o Iwerddon.[[nps,una]] O bren y codwyd hi, a chostiodd tua £103,000 (500,000 o ddoleri).[[una,mw]] Ar 15 Mehefin 1897 llosgodd i’r llawr. Cafwyd pawb allan yn fyw, ond llosgwyd y rhan fwyaf o hen gofnodion y mewnfudwyr, yn ôl hyd 1855.[[una]]",
    "Aeth y gwaith yn ôl i’r Barge Office tra codent eto,[[nps]] mewn brics a chalchfaen, am tua £309,000 (1,500,000 o ddoleri). Derbyniodd yr orsaf newydd ei 2,251 cyntaf ar 17 Rhagfyr 1900.[[una,mw]] Hon yw’r un y mae pawb yn ei hadnabod o’r ffotograffau, â’i phedwar tŵr.",
    "!! sel-station",
    "Ei bwriad oedd delio â hanner miliwn y flwyddyn. Yn 1907 cafodd 1,004,756. Y diwrnod prysuraf oll oedd 17 Ebrill y flwyddyn honno, pan aeth 11,747 o bobl drwodd.[[una]] Mae hynny fel petai tref gyfan yng Nghymru wedi glanio mewn diwrnod. Yn yr un flwyddyn cadwyd 195,540 yn ôl ar yr ynys am gyfnod.[[una]]",
    "Rhaid oedd i’r ynys dyfu i’w dal. Buont yn llenwi o amgylch ei glannau am ddwy flynedd a deugain, ac ychwanegasant pedair erw ar hugain a hanner at dair erw Samuel Ellis.[[sct]]",
    "## I Fyny’r Grisiau",
    "Ar fwrdd y llong y gwelid y teithwyr ag arian, yn y dosbarth cyntaf a’r ail, ac aent hwy’n syth i’r lan ym Manhattan. Teithwyr y dosbarth rhataf a âi i’r ynys.[[una]]",
    "Deuent i fyny grisiau, ac ar y brig stampiai dyn eu cardiau. Yna cerddent yn rhes rhwng rheiliau haearn tra gwyliai’r meddygon hwy. Edrychai un ar groen y pen a’r ffordd y cerddai rhywun. Chwiliai un arall am gloffni, neu wendid, neu dorllengig. Os nad oedd yn fodlon rhoddai farc ar y gôt â sialc. Ym mhen draw’r rheilen safai’r dyn a drôi’r amrannau’n ôl, i chwilio am y clefyd llygaid a elwir yn trachoma.[[unb]]",
    "Trôi’r rhai heb sialc arnynt un ffordd, a’r rhai â sialc y ffordd arall.[[unb]]",
    "I fyny’r grisiau roedd y neuadd fawr, 200 troedfedd o hyd a 100 o led, a’i tho 56 troedfedd uwchben.[[una]] Yno eisteddai’r arolygydd a rhestr y llong o’i flaen. Rhoddai honno’r enw, yr oedran a’r grefft, ac a oedd y person yn briod, ac yn gallu darllen ac ysgrifennu.[[una]] Roedd gan y rhan fwyaf o’r gweithwyr o Gymru grefft yr oedd ar America ei heisiau, a chyfeillion neu berthnasau’n eu disgwyl.[[lew]]",
    "O 1917 rhaid oedd i bron bawb dros un ar bymtheg oed ddangos eu bod yn gallu darllen. Gallai fod mewn unrhyw iaith, ac nid oedd y prawf yn fwy na deugain o eiriau hawdd.[[una]] Gwnâi’r Gymraeg y tro lawn cystal â’r Saesneg.",
    "Yna i lawr â hwy i ystafell y rheilffordd, lle gwerthid tocynnau’r trên.[[unb]] Ar y llawr isaf hefyd, yn y rhan lle gollyngid pobl yn rhydd, roedd man a alwai pawb yn Bostyn y Cusanu.[[unb]]",
    "## Faint Oedd yn Gymry",
    "Yn haf 1898 y dechreuodd y clercod nodi pobl pob un, yn ogystal â’i wlad. Roedd gan ‘Welsh’ ei llinell ei hun. Yn y flwyddyn gyntaf roedd 1,359. Yn 1907 roedd 2,754. Erbyn haf 1931 y cyfanswm oedd 52,848.[[una]] Mae hynny am bob porthladd yn yr Unol Daleithiau, a thrwy Ynys Ellis y daeth tua thri o bob pedwar mewnfudwr ym mlynyddoedd yr orsaf.[[una]]",
    "Ffigur bach ydyw wrth ochr y miliynau o’r Eidal ac o ddwyrain Ewrop. Aeth llai o Gymry, o ystyried eu nifer, nag o Saeson, Albanwyr neu Wyddelod.[[lew]] Gartref yr oedd y rheswm. Yn ail hanner y bedwaredd ganrif ar bymtheg tyfodd pyllau glo a gweithfeydd haearn a thunplat y de mor gyflym nes tynnu pobl i mewn wrth y degau o filoedd, a gallai dyn o’r ffermydd a fynnai gyflog gael un heb groesi’r môr.[[lew]]",
    "Roedd dau o bob tri o’r gweithwyr o Gymru a groesodd y môr yn grefftwyr neu â phroffesiwn. Mewn glo neu mewn haearn a dur yr oedd tri o bob pedwar o’r gweithwyr o Gymru y gwyddys eu crefft. Aeth saith o bob deg o’r gweithwyr haearn a thunplat yn ôl at y grefft a adawsant.[[lew]] Gwyddent i ble’r oeddent yn mynd hefyd. Roedd ewythr yno’n barod, neu gefnder, neu gyfaill. Roedd cymdogion o Gymru’n disgwyl yn Scranton a Wilkes-Barre, yn Pittsburgh ac yn Youngstown.[[lew]]",
    "Aeth dyn o Gymru i’w gweld. Teithiodd David Davies, golygydd papurau dyddiol yng Nghaerdydd ac Abertawe, o amgylch trefi melin America yn 1897 a 1898, a barnai fod saith mil o Gymry yn y gweithfeydd. Roedd y gwir ffigur yn y diwydiant dur yn fwy na deng mil, ym marn Ronald Lewis, a chyda’u gwragedd a’u plant deuent i ddeugain mil neu fwy.[[lew]]",
    "Yn Llansawel y ganed William Davey, ac aeth allan yn fachgen. Cofiai mai tŷ ei rieni yn McKeesport, Pennsylvania, oedd man cyfarfod pawb a ddôi o Gymru i chwilio am waith.[[lew]]",
    "-> story-welsh-presidents.html | Arlywyddion America o dras Gymreig",
    "## Y Gwelyau Plu",
    "Byddai un o’r plant o Gymru a ddaeth i mewn i Efrog Newydd yn gofalu ryw ddydd am y porth i gyd.",
    "James Davis oedd ef, a aned yn Nhredegar ar 27 Hydref 1873.[[pud,mil]] Ymunodd â chymdeithas ganu pan oedd yn chwech. Mae Cymru gyfan, ysgrifennodd, yn atseinio gan ganeuon gwerin pobl sy’n canu am fod rhaid iddynt.[[pud]] Aeth ei dad o’u blaen i America i ennill arian y fordaith. Yn Ebrill 1881 dilynodd ei fam, a chwech o blant, yn y dosbarth rhataf.[[pud]]",
    "!! sel-tredegar",
    "Gwerthodd fframiau’r gwelyau a’r dodrefn, ond aeth â’r gwelyau plu gyda hi. Buasai flynyddoedd yn cynilo amdanynt. Glaniasant yn Castle Garden, a chael eu derbyn, a’u rhoi allan ar y cei. Roedd y gwelyau plu wedi’u dwyn, a’r arian gyda hwy.[[pud]]",
    "Roedd ganddi chwech o blant llwglyd a dim i brynu bwyd. Yna aeth dau o’r bechgyn ar goll yn y traffig. Am ddeuddydd cerddodd y strydoedd a holi yng ngorsafoedd yr heddlu, a chafodd hyd iddynt yn y diwedd mewn cartref i blant ar goll. Roedd plismon eisoes wedi gofyn a gâi gadw’r un bach â’r cyrls. Benthycodd dyn o’r hen wlad arian y gwesty iddi. Ac wedi hynny i gyd safodd ar Broadway, ac edrych ar yr adeiladau gwych, a dweud mai dyma’r lle i’w bechgyn hi.[[pud]]",
    "Roedd James wrth ei waith cyn i’r mis ddod i ben, ac yn y melinau haearn yn un ar ddeg.[[pud,mil]] Yn 1921 gwnaeth yr Arlywydd Harding ef yn Ysgrifennydd Llafur, a daeth gorsafoedd mewnfudo’r Unol Daleithiau o dan ei adran.[[dol,mil]]",
    "Aeth i’w gweld. Cadwent at lythyren y ddeddf, yn ei farn ef, ac roedd angen rhywfaint o garedigrwydd hefyd.[[pud]] Y flwyddyn honno pasiodd y Gyngres y ddeddf gyntaf i gyfyngu ar y niferoedd o bob gwlad yn Ewrop, a’i ddyletswydd ef oedd ei gweithredu.[[una]] Bu yn y swydd am naw mlynedd, o dan dri arlywydd.[[dol,mil]]",
    "Un diwrnod clywodd am dad a mam a phedwar o blant bach a oedd i’w hanfon yn ôl oherwydd rhyw bwynt yn y rheolau. Roeddent eisoes ar y llong. Buasai yntau’n un o deulu o’r fath, meddai, yn yr un porthladd, ddeugain mlynedd ynghynt. Ysgrifennodd y gorchymyn, a thynnwyd hwy oddi arni ychydig cyn iddi hwylio. Dywedodd wrth y fam y gallai’r baban yn ei breichiau fod yn Ysgrifennydd Llafur ymhen deugain mlynedd.[[pud]]",
    "-> town-tredegar.html | Tredegar a’i phobl",
    "## Wedi’r Tyrfaoedd",
    "Roedd yr ynys wedi dod drwy gryn dipyn erbyn hynny. Ar 30 Gorffennaf 1916 chwythwyd stôr o ffrwydron i fyny gan asiantau’r Almaen yng Nglanfa Black Tom gerllaw, a difrodwyd yr adeiladau ar Ynys Ellis yn ddrwg. Cafodd y neuadd fawr nenfwd bwaog newydd o deils a llawr teils coch. Yn 1918 a 1919 llanwodd y fyddin a’r llynges y lle â dynion claf a chlwyfedig.[[una]]",
    "Daeth y dyddiau mawr i ben yn 1924, pan ddechreuwyd archwilio pobl cyn iddynt adael cartref. Daliodd yr orsaf i fynd yn lle i gadw’r rhai yr oedd amheuaeth am eu papurau, a chaewyd hi am byth yn Nhachwedd 1954.[[una]] Ceisiodd y llywodraeth werthu’r ynys, ac unwaith eto ni roddai neb y pris.[[leg]] Gallai Samuel Ellis fod wedi dweud wrthynt.",
    "Yn 1965 cysylltodd yr Arlywydd Johnson hi â’r Cerflun Rhyddid yn heneb genedlaethol.[[una]] Trwsiwyd y neuadd fawr, a’i hagor yn amgueddfa ar 10 Medi 1990.[[lib]] Yna aeth Efrog Newydd a New Jersey i gyfraith ynglŷn â phwy oedd biau hi. Yn 1998 rhoddodd y Goruchaf Lys y tir newydd i New Jersey a gadael yr hen dair erw gydag Efrog Newydd. Wrth adrodd yr hanes bu raid i’r barnwyr ddechrau gyda’r Ynysoedd Wystrys, a chyda’r gŵr a roddodd ei enw i’r lle, Samuel Ellis.[[sct]]",
    "Felly mae llinell ar y map heddiw o amgylch y darn tir a brynodd yn 1774. Gallech gerdded ar ei draws mewn munud neu ddau. Roedd am gael gwared arno, ac yna roedd am i ŵyr ei gael, ar yr amod bod y bachgen yn cadw’r enw.",
    "Ni fu’r bachgen fyw, ond fe fu’r enw. Mae ar yr amgueddfa ac yn adroddiadau’r Goruchaf Lys, ac yn hanes teuluol miliynau o Americanwyr, a rhai ohonynt o Dredegar a Llansawel. Cyfenw masnachwr ydoedd, wedi’i roi ar dair erw o dir ymhlith y gwelyau wystrys. Os yw ef yn un o gofrestri plwyf Cymru, bydd un llinell o inc yn ddigon i ddod â Samuel Ellis adref.",
])

STORY = dict(id="samuel-ellis-ellis-island", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-tredegar.html", "Tredegar", "Tredegar"),
         ("story-welsh-presidents.html", "The presidents of America with Welsh roots", "Arlywyddion America o dras Gymreig")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Samuel Ellis tried to sell his island in New York harbour on 20 January 1785, and nobody would buy it. What the papers say of him, the Welsh Quaker who owned it before him, and the Welsh who followed.",
  sumCy="Ceisiodd Samuel Ellis werthu ei ynys yn harbwr Efrog Newydd ar 20 Ionawr 1785, ac ni fynnai neb ei phrynu. Yr hyn a ddywed y papurau amdano, y Crynwr o Gymro a oedd yn berchen arni o’i flaen, a’r Cymry a ddaeth wedyn.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"samuel-ellis-ellis-island": dict(cy_slug="samuel-ellis-ynys-ellis", picture="c:Immigrant Landing Station, N.Y. LCCN97502077.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "US National Park Service", "Ellis Island Chronology", "Statue of Liberty National Monument",
       "The island’s owners and names, and the notice of 1785.", "Perchnogion ac enwau’r ynys, a hysbysiad 1785.", _NPS),
      (_O, "US government", "Ellis Island: Its Legal Status", "legal opinion, 11 February 1963",
       "The deeds and the will.", "Y gweithredoedd a’r ewyllys.", _LEG),
      (_O, "Harlan D. Unrau", "Historic Resource Study (Historical Component): Ellis Island", "National Park Service, 1984",
       "The fullest history of the station, with the tables of arrivals.", "Hanes llawnaf yr orsaf, gyda’r tablau.", _UN1),
      (_O, "Supreme Court of the United States", "New Jersey v. New York, 523 U.S. 767", "1998",
       "The old island and the new ground.", "Yr hen ynys a’r tir newydd.", _SCT),
      (_O, "James J. Davis", "The Iron Puddler", "Indianapolis, 1922",
       "Tredegar, the voyage and the lost feather beds, in his own words.", "Tredegar, y fordaith a’r gwelyau plu coll, yn ei eiriau ei hun.", _PUD),
      (_O, "People’s Collection Wales", "Working Abroad: Welsh emigration", "National Library of Wales and partners",
       "Samuel Ellis, ‘a Welshman’.", "Samuel Ellis, ‘a Welshman’, Cymro.", _PCW),
      (_B, "Ronald L. Lewis", "Iron Artisans: Welsh Immigrants and the American Age of Steel", "University of Pittsburgh Press, 2023",
       "Who went, and why.", "Pwy a aeth, a pham.", _LEW),
    ])}
