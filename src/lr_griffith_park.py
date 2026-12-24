"""Griffith J. Griffith (1850-1919) of Bettws, near Bridgend, who gave Los Angeles Griffith Park: a long read
(story-griffith-park-griffith-j-griffith.html, /en/long-reads/griffith-park-griffith-j-griffith, /cy/erthyglau/griffith-park-griffith-j-griffith).

Two paragraphs in each language are marked "# HOLD: Ifan deciding" (September 1903, and his prison reform work). They stand alone: lift out the
paragraph under each HOLD line, with the cites cdc and cri and their two refs, and the page still reads through. Nothing else on the page, in the
summary, the In Brief box or the FAQ mentions either.

Read for this page (no Wikipedia): J. M. Guinn, Historical and Biographical Record of Los Angeles, 1901; An Illustrated History of Los Angeles
County, 1889; Harris Newmark, Sixty Years in Southern California, 1916; City of Los Angeles Recreation and Parks; Griffith Observatory (history,
and the Griffith exhibit); Hadley Meares for PBS SoCal; UCLA; the city's landmark report on the park, 2008; the park marker; the Pacific Coast
Architecture Database; Cadw; the Dictionary of Welsh Biography; GENUKI; the California Department of Corrections; Crime and Criminals, 1910.
Birth: 4 January 1850 (UCLA, PBS SoCal; the Observatory has 1850). Both histories printed in his lifetime give 1852; the page says so.
Gift: 16 December 1896 (city, Observatory); Guinn has the 17th. Death: 6 July 1919 (Observatory, PCAD); the city's page has the 7th.
The sources disagree on whether the council took his offer of 1912; the page says only that nothing was built in his lifetime.
"""
from lrkit import BY2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gjg-")
_GUI = "https://archive.org/details/historicalbiogra00guin"
_LEW = "https://archive.org/details/illustratedhisto01lewi"
_NEW = "https://archive.org/details/sixtyyearsinsout00newm"
_LAP = "https://www.laparks.org/griffithpark/"
_OBS = "https://griffithobservatory.org/about/observatory-history/history-1896-2002/"
_EXH = "https://griffithobservatory.org/exhibits/w-m-keck-foundation-central-rotunda/griffith-j-griffith-exhibit/"
_PBS = "https://www.pbssocal.org/shows/lost-la/the-complex-life-of-griffith-j-griffith"
_UCL = "https://citystoriesucla.github.io/lyricalmap/article/2019-12-20-f19-01"
_CHC = "https://www.laconservancy.org/wp-content/uploads/2022/11/CHC-2008-2724.pdf"
_MAR = "https://www.hmdb.org/m.asp?m=223802"
_PCA = "https://pcad.lib.washington.edu/building/1378"
_CAD = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=18626"
_BRA = "https://biography.wales/article/s-BRAD-JOH-1706"
_GEN = "https://www.genuki.org.uk/big/wal/GLA/Bettws"
_MW = "https://www.measuringworth.com/datasets/exchangepound/"
_CDC = "https://www.cdcr.ca.gov/insidecdcr/2019/05/23/unlocking-history-las-griffith-park-observatory-bear-name-of-early-1900s-san-quentin-inmate/"
_CRI = "https://archive.org/details/crimecriminals00prisuoft"

FIGS = {
    "gjg-portrait": fig("Griffith J. Griffith.png", "Men of California, ed. Wellington Wolfe, 1901", PD,
        "Griffith J. Griffith in Men of California, 1901, which calls him ‘donor to the city of Los Angeles of Griffith Park’",
        "Griffith J. Griffith yn Men of California, 1901, sy’n ei alw’n rhoddwr Parc Griffith i ddinas Los Angeles", 854, 1080),
    "gjg-river": fig("Los Angeles River at Griffith Park, ca.1898-1910 (CHS-2033).jpg", "California Historical Society, USC Libraries", PD,
        "The Los Angeles River at Griffith Park in the park’s first years, between about 1898 and 1910",
        "Afon Los Angeles ym Mharc Griffith ym mlynyddoedd cyntaf y parc, rhwng tua 1898 a 1910", 4960, 3968),
    "gjg-observatory": fig("Griffith Observatory (18994825184).jpg", "Steven Straiton", BY2,
        "Griffith Observatory, opened on 14 May 1935",
        "Arsyllfa Griffith, a agorwyd ar 14 Mai 1935", 5296, 1776),
}

CITES = dict([
    _src("gui", "Guinn, Record of Los Angeles, 1901", "Guinn, Record of Los Angeles, 1901", "Historical and Biographical Record of Los Angeles and Vicinity",
         "J. M. Guinn, Chicago, 1901, pp. 230–232", "J. M. Guinn, Chicago, 1901, tt. 230–232",
         "His farm home near Bridgend, his parents, his road to California, and the day the deeds were handed over.",
         "Ei gartref ar fferm ger Pen-y-bont, ei rieni, ei ffordd i Galiffornia, a’r dydd y trosglwyddwyd y gweithredoedd.", _GUI),
    _src("lew", "Illustrated History of Los Angeles County, 1889", "Illustrated History of Los Angeles County, 1889", "An Illustrated History of Los Angeles County",
         "Lewis Publishing Company, Chicago, 1889", "Lewis Publishing Company, Chicago, 1889",
         "Benjamin Mowry of Danville, the bank that failed, the mines, and the family brought over from Wales.",
         "Benjamin Mowry o Danville, y banc a fethodd, y mwyngloddiau, a’r teulu a ddaeth drosodd o Gymru.", _LEW),
    _src("new", "Harris Newmark, Sixty Years, 1916", "Harris Newmark, Sixty Years, 1916", "Sixty Years in Southern California, 1853–1913",
         "Harris Newmark, New York, 1916", "Harris Newmark, Efrog Newydd, 1916",
         "The river water of 1884, the Christmas of 1896 and the offer of December 1912, by a merchant of the city.",
         "Dŵr yr afon yn 1884, Nadolig 1896 a chynnig Rhagfyr 1912, gan fasnachwr o’r ddinas.", _NEW),
    _src("lap", "City of Los Angeles, Griffith Park", "Dinas Los Angeles, Parc Griffith", "Griffith Park",
         "City of Los Angeles Department of Recreation and Parks", "Adran Hamdden a Pharciau Dinas Los Angeles",
         "The gift of 16 December 1896, his words, and the park today.", "Rhodd 16 Rhagfyr 1896, ei eiriau, a’r parc heddiw.", _LAP),
    _src("obs", "Griffith Observatory, history", "Arsyllfa Griffith, hanes", "A History of Griffith Observatory 1896–2002",
         "Griffith Observatory, Los Angeles", "Arsyllfa Griffith, Los Angeles",
         "The offer of 1912, the will of 1916, and how the building was made.", "Cynnig 1912, ewyllys 1916, a sut y codwyd yr adeilad.", _OBS),
    _src("exh", "Griffith Observatory, Griffith exhibit", "Arsyllfa Griffith, arddangosfa Griffith", "Griffith J. Griffith Exhibit",
         "Griffith Observatory, Los Angeles", "Arsyllfa Griffith, Los Angeles",
         "The council’s worries of 1896, the telescope on Mount Wilson, and the portrait.", "Pryderon y cyngor yn 1896, y telesgop ar Fynydd Wilson, a’r portread.", _EXH),
    _src("pbs", "Hadley Meares, PBS SoCal, 2019", "Hadley Meares, PBS SoCal, 2019", "The Complex Life of Griffith J. Griffith",
         "Hadley Meares, PBS SoCal, 16 October 2019", "Hadley Meares, PBS SoCal, 16 Hydref 2019",
         "His letter to the council, his languages, the ranch, and his book on parks of 1910.", "Ei lythyr at y cyngor, ei ieithoedd, y ransh, a’i lyfr ar barciau yn 1910.", _PBS),
    _src("ucl", "UCLA, City Stories", "UCLA, City Stories", "Griffith J. Griffith",
         "University of California, Los Angeles, 2019", "Prifysgol Califfornia, Los Angeles, 2019",
         "Born at Bettws on 4 January 1850; Ashland, Pennsylvania; San Francisco in 1873.", "Ganed ym Metws ar 4 Ionawr 1850; Ashland, Pennsylvania; San Francisco yn 1873.", _UCL),
    _src("chc", "City of Los Angeles, landmark report, 2008", "Dinas Los Angeles, adroddiad cofeb, 2008", "Griffith Park, Historic-Cultural Monument application CHC-2008-2724",
         "Los Angeles Department of City Planning, 2008", "Adran Gynllunio Dinas Los Angeles, 2008",
         "The history of the ranch, and how the park grew.", "Hanes y ransh, a sut y tyfodd y parc.", _CHC),
    _src("mar", "Marker at Griffith Park", "Arwydd ym Mharc Griffith", "Griffith Park",
         "Historic-Cultural Monument marker, gift of the Griffith Trust, 1996", "Arwydd cofeb hanesyddol, rhodd Ymddiriedolaeth Griffith, 1996",
         "His words on parks open to everybody.", "Ei eiriau ar barciau sy’n agored i bawb.", _MAR),
    _src("pca", "Pacific Coast Architecture Database", "Pacific Coast Architecture Database", "Greek Theatre, Los Angeles",
         "University of Washington Libraries", "Llyfrgelloedd Prifysgol Washington",
         "Built in 1929–30; first performance 25 September 1930.", "Codwyd yn 1929–30; perfformiad cyntaf 25 Medi 1930.", _PCA),
    _src("cad", "Cadw, Church of St David, Bettws", "Cadw, Eglwys Dewi Sant, Betws", "Church of St David, Bettws",
         "Cadw, listed building report 18626", "Cadw, adroddiad adeilad rhestredig 18626",
         "The hilltop church, the poets of Tir Iarll and the monument to John Bradford.", "Yr eglwys ar y bryn, beirdd Tir Iarll a chofeb John Bradford.", _CAD),
    _src("bra", "Dictionary of Welsh Biography: John Bradford", "Y Bywgraffiadur Cymreig: John Bradford", "Bradford, John (1706–1785)",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "The weaver of Bettws who collected manuscripts and taught Iolo Morganwg.", "Gwehydd Betws a gasglai lawysgrifau ac a ddysgodd Iolo Morganwg.", _BRA),
    _src("gen", "Nicholas Carlisle, 1811, on Bettws", "Nicholas Carlisle, 1811, ar Fetws", "A Topographical Dictionary of the Dominion of Wales",
         "Nicholas Carlisle, London, 1811, on GENUKI", "Nicholas Carlisle, Llundain, 1811, ar GENUKI",
         "Three hundred and six people in 1801, five miles north of Bridgend.", "Tri chant a chwech o bobl yn 1801, bum milltir i’r gogledd o Ben-y-bont.", _GEN),
    _src("mw", "MeasuringWorth: dollar and pound, 1884–1930", "MeasuringWorth: y ddoler a’r bunt, 1884–1930", "Exchange Rates Between the US Dollar and the British Pound",
         "MeasuringWorth", "MeasuringWorth",
         "The rates for 1884, 1912 and 1930: 4.85, 4.87 and 4.86 dollars to the pound.", "Cyfraddau 1884, 1912 a 1930: 4.85, 4.87 a 4.86 doler i’r bunt.", _MW),
    # HOLD: Ifan deciding (these two sources go with the held paragraphs)
    _src("cdc", "California Department of Corrections, 2019", "Adran Gywiriadau Califfornia, 2019", "Unlocking History",
         "California Department of Corrections and Rehabilitation, 23 May 2019", "Adran Gywiriadau ac Adsefydlu Califfornia, 23 Mai 2019",
         "The events of September 1903, the trial, and San Quentin.", "Digwyddiadau Medi 1903, yr achos, a San Quentin.", _CDC),
    _src("cri", "Crime and Criminals, 1910", "Crime and Criminals, 1910", "Crime and Criminals",
         "Prison Reform League, Los Angeles, 1910", "Prison Reform League, Los Angeles, 1910",
         "The League’s book on prisons, with his own chapter.", "Llyfr y Gynghrair ar garchardai, gyda’i bennod ef ei hun.", _CRI),
])

TITLE = "Griffith Park: The Farm Boy from Bettws and His Gift to LA"
TITLE_CY = "Parc Griffith: Bachgen Fferm o Fetws a’i Rodd i Los Angeles"

P_EN = _own([
    "Nine days before Christmas in 1896 a man of forty-six stood up before the City Council of Los Angeles. He had a present for the city. It was a public park of about three thousand acres.[[pbs,lap]]",
    "‘I am impelled to make an offer,’ he told them. It was the duty of anybody who had come by a little wealth, he said, to the community in which he had prospered. He wanted the land kept for ever as a park.[[pbs,gui]]",
    "It was nearly five square miles of mountain, valley and stream.[[gui]] The man’s name was Griffith Jenkins Griffith, and he had been born on a farm near Bridgend.[[gui,ucl]]",
    "|| Who | Griffith Jenkins Griffith",
    "|| Born | 4 January 1850, Bettws, near Bridgend, Glamorgan",
    "|| Went to America | 1865, with an uncle",
    "|| Gave | 3,015 acres to the people of Los Angeles, on 16 December 1896",
    "|| Left money for | The Greek Theatre (1930) and Griffith Observatory (1935)",
    "|| Died | 6 July 1919, Los Angeles",
    "## Five Miles North of Bridgend",
    "Bettws is on a hill between the Llynfi and the Garw, five miles north of Bridgend. In 1801 there were 306 people in the whole parish.[[gen]] The church of St David is on the hilltop, in the middle of the village. It was built in the twelfth century, and it is a listed building of the highest grade.[[cad]]",
    "-> town-bridgend.html | Bridgend, and the three rivers",
    "The country round it is Tir Iarll, the Earl’s Land, and it was famous for poets. Two of them lived in this parish in the fifteenth century, Dafydd Fychan and Llywelyn Goch y Dant.[[cad]] Three hundred years later there was a weaver at Bettws called John Bradford, who collected old manuscripts in Cymraeg (Welsh). One of his pupils was a young stonemason, Edward Williams, who became Iolo Morganwg. Bradford’s memorial in the church is made of painted wood.[[bra,cad]]",
    "The Griffiths had been on their farm for generations. Griffith Morgan Griffith was the father, and Mary Jenkins the mother.[[gui]] He farmed, and he worked in the mines as well.[[pbs]] Griffith was the eldest child, born on 4 January 1850.[[ucl,pbs]] (Two histories of Los Angeles that came out in his lifetime make it 1852.)[[gui,lew]]",
    "He heard about America when he was very small, and he wanted to go.[[lew]] In 1865 an uncle was going, and took him.[[gui,lap]]",
    "## Benjamin Mowry",
    "They went to Pennsylvania, to Ashland first.[[gui,ucl]] Then the boy came to Danville, which was a mining town of twenty thousand people. He was fourteen, says one of the histories, or fifteen, counting from 1850. Either way he had nobody of his own there.[[lew]]",
    "He was lucky. An old man called Benjamin Mowry took him in. Mowry and his wife Jane looked after him as if he were their own, and sent him to school. He finished his education at an institute in New York.[[lew]]",
    "He went to work for a carriage company in Pittsburgh, and after that he was a newspaper man for a few years in Pennsylvania.[[gui,lew]] In 1872 he had several thousand dollars put away, and he went home to Glamorgan to see his parents.[[lew]]",
    "He was there on the farm, having a quiet holiday, when the news reached him. The bank at Pittsburgh had failed. It was the bank of the Odd Fellows, and every penny he had saved was in it.[[lew]]",
    "He was twenty-two. He sailed back to America at once to begin again, and this time he went right across it, to San Francisco.[[lew,gui]]",
    "## The Man Who Read the Rocks",
    "It was 1873, and the great days of the mines. Griffith worked on newspapers in San Francisco, as he had in Pennsylvania.[[lew]] He got a post on the Alta California, the leading paper on that coast, and wrote its reports on the mines.[[gui]]",
    "He went down them to see for himself. He was at the Comstock Lode again and again, looking at the rock and learning what was in it. In a few years he knew so much that mining companies paid him to tell them what a mine was worth.[[lew,gui]] By 1880 he was in charge of fifteen mines on Prospect Mountain in Nevada.[[gui]]",
    "Then he bought mines of his own, and woke one day to find that he was deep in debt. There were five people he owed money to. He called them together and told them the truth. He would not go bankrupt, he said. He would pay them his salary as interest until he could pay the rest. They agreed, and offered to lend him more. In less than a year they had all been paid.[[lew]] He made three fortunes in the mines, says the county history of 1889, and lost two.[[lew]]",
    "He kept the third. It came out of Mexican silver, in Chihuahua.[[lew,obs]] And he put it into land.",
    "## Los Feliz",
    "Los Angeles in 1882 was half a Spanish town, with twelve thousand people in it.[[gui]] To the north, beyond the last streets, was a ranch called Los Feliz. The Crown of Spain had given it to a soldier named Feliz about a hundred years before.[[obs,chc]] In December 1882 Griffith bought what was left of it.[[pbs,obs]] There were over four thousand acres, with five miles of river along the edge, and a mountain at the back.[[lap,gui]]",
    "He kept sheep there, six thousand of them, and a hundred and fifty dairy cows.[[pbs]] A Dr Sketchley leased some of the land for an ostrich farm, and ran a coach to it from the end of the cable-car line, so that the people of the city could come and look at the birds.[[new,pbs]]",
    "The river was worth more than the ranch. Los Angeles is a dry place, and it had been in the courts for years over who owned the water. Griffith owned a share of it. In 1884 he sold that share to the city for about £10,300 (fifty thousand dollars). It was worth four or five times as much.[[lew,new,mw]]",
    "That same year he sent home to Glamorgan. His mother and father came out to him, with five of his brothers and three of his sisters, and he settled them all on the ranch.[[lew]] The family from the farm at Bettws had a valley in California to live in.",
    "In 1887 he married Christina Mesmer of Los Angeles. Her family had come from Alsace-Lorraine, and she had a fortune of her own.[[gui,lew]] She was a fine singer and pianist, said the Los Angeles Times, and she spoke four languages. The bridegroom had three, and one of them was Cymraeg.[[pbs]]",
    "## Fourscore and Ten",
    "He had not forgotten Danville. Times were bad there. Of its twenty thousand people only four thousand were left, and homes were being sold because the taxes on them had not been paid. When he went back to see the town, he found that Benjamin Mowry, who was ninety, was behind with his own.[[lew]]",
    "Griffith went and paid. He came back and put the receipt in the old man’s hand. Then he heard Mowry tell his wife what their boy had done for them, and he had to turn his face away.[[lew]]",
    "The next time he was there, on his wedding journey, they were both dead. He put up a stone over them, of polished granite, eighteen feet high.[[lew]] And when he had a son, the next year, he called him Vandell Mowry.[[gui]]",
    "## A Christmas Present",
    "On a tour of Europe he had looked at the parks. Great cities had great parks, he decided, and Los Angeles, which meant to be a great city, had better have one too.[[exh,obs]] He thought about it for years.[[gui]]",
    "So he came to the council on 16 December 1896. ‘It must be made a place of recreation and rest for the masses,’ he said, ‘a resort for the rank and file, for the plain people.’ He wanted to make Los Angeles ‘a happier, cleaner, and finer city’.[[lap]]",
    "!! gjg-portrait",
    "Rich men usually left such things in their wills. He did not want to wait. ‘I wish to make this gift while I am still in the full vigor of life,’ he said, ‘that I may enjoy with my neighbors its beauties and pleasures.’[[gui]]",
    "The councillors were worried. The land was a mile outside the city. Who would go so far? And who would pay for the roads?[[exh]] But they said yes. It took over a year to survey, and on 5 March 1898 a crowd filled the council chamber to see the deeds handed over.[[gui]]",
    "!! gjg-river",
    "It was the largest piece of land that any city in the world had ever been given for a park, the history of 1901 says, and the only one with a mountain in it.[[gui]] A street in the city was named Griffith Avenue.[[gui]] ‘It was in the Christmas season of 1896,’ wrote the merchant Harris Newmark, that Griffith ‘so generously filled the stocking of Los Angeles’.[[new]]",
    "There was a great sandstone rock in the hills, with a cliff on its north side. It was the place where he liked to take visitors when he showed them the park, and people called it Griffith’s Altar. It is Bee Rock now.[[chc]] He worked for his neighbours in other ways as well. He was an officer of the Citizens’ League, which wanted honest government in the city. In 1897 he went all the way to Washington to speak for the fruit growers of southern California, and he got them what they had asked for.[[gui]]",
    # HOLD: Ifan deciding
    "In September 1903, at a hotel in Santa Monica, he shot his wife. Christina Griffith escaped through a window, and lived, but she lost an eye. She told the court plainly what he had done. In 1904 he was sentenced to two years in prison, and he was sent to San Quentin. She was granted a divorce, and made her home with her sister’s family. She died in 1948.[[cdc,pbs]]",
    # HOLD: Ifan deciding
    "He came out of San Quentin in 1906, and worked for better prisons. He was secretary and treasurer of the Prison Reform League, and wrote a chapter of its book, Crime and Criminals, about what he had seen.[[cdc,cri]] A prisoner should be set free, he wrote, in conditions that gave him ‘at least a fair chance of becoming a useful member of the community’.[[cdc]]",
    "## The Pleasure Ground of the People",
    "A park is no use if nobody can get to it. In 1910 there was still no proper road, and the council said again that it had no money for one. Griffith wrote a small book, Parks, Boulevards and Playgrounds. He put in photographs of people carting away the park’s gravel, and of other people’s horses eating its grass.[[pbs]]",
    "He wrote there what parks are for. ‘They are the pleasure ground of the people,’ he wrote. ‘Nothing conduces more to the public health.’[[pbs]] They should be open to everybody, ‘where neither race, creed nor color could be excluded’.[[mar]] Those words are on the marker at the park today.",
    "He had begun to look up as well. He belonged to a society of people who studied the stars, and he knew the astronomers on Mount Wilson, in the mountains above the city. There he looked through the great telescope. It had a mirror sixty inches across, and there was not a larger one in the world.[[obs,exh]]",
    "‘Man’s sense of values ought to be revised,’ he said when he came away from it. ‘If all mankind could look through that telescope, it would change the world!’[[obs]]",
    "All mankind could not get up Mount Wilson. So on 12 December 1912 he offered the city another Christmas present: about £20,500 (a hundred thousand dollars) to build an observatory in the park.[[obs,new,mw]] It was to have a telescope that anybody could look through for nothing. There would be a hall of science, and a theatre with moving pictures to teach the facts of nature.[[obs]] The next year he promised a Greek theatre too, for plays and music in the open air.[[obs]]",
    "The citizens held a meeting in the City Hall to thank him.[[new]] Then there was argument, and more argument, and nothing was built. In 1916 his health was going. He made a will. In it he left the money for both, and set down exactly what the observatory was to be, and where, and what was to be done in it.[[obs]] He died on 6 July 1919, and did not see one stone of either.[[obs,pca]]",
    "## The Fourteenth of May",
    "The theatre was first. It was built among the hills, in Vermont Canyon, to a design that he had left behind him, and it cost about £42,200 (two hundred and five thousand dollars). The first performance was on 25 September 1930.[[pca,chc,mw]]",
    "For the observatory the trustees went to the best people there were. George Ellery Hale, who had made the telescopes on Mount Wilson, helped with the plan. John Austin and Frederick Ashley were the architects. In March 1933 there was a great earthquake at Long Beach, and they made the walls thicker. The ground was broken on 20 June. Six sculptors made a monument to the great astronomers, to stand beside it.[[obs]]",
    "There was one change. In 1923, four years after Griffith’s death, a machine had been invented that could throw the whole night sky on to the inside of a dome. The trustees asked his family. They agreed that this was nearer to what he had wanted than any cinema, and so Los Angeles had a planetarium, the third in America.[[obs]]",
    "Griffith Observatory was opened on 14 May 1935.[[obs,exh]] It is white, with three domes, on the side of the mountain above the city. By 2002 seventy million people had been.[[obs]]",
    "!! gjg-observatory",
    "That day the trustees gave the building to the city, and the city has kept it ever since. The best telescope that could be bought was put under one of the domes, for the use of anybody who cared to come. It cost nothing to look. That is what he had asked for.[[obs]]",
    "## From Tir Iarll to Los Feliz",
    "The park has grown since 1896. Griffith himself gave a thousand acres more, along the river, and others gave too. It is over 4,200 acres now, with a zoo, a museum, and miles of paths where there is nothing but the hills.[[lap,chc]] Ten million people live in the city and the towns around it.[[exh]]",
    "His portrait is in the entrance hall of the observatory. It was painted after he died, and so the artist was able to put the finished building in behind his shoulder. Next to it is the council’s resolution of 1896, saying that the city would accept the gift.[[exh]] Down at the way in to the park he stands in bronze, fourteen feet high.[[pbs]]",
    "The church is still on its hill at Bettws, above the Llynfi and the Garw, with the painted board to the weaver who collected old manuscripts.[[cad]] A boy went down from there in 1865 with his uncle and very little else. An old man in Danville gave him a home when he had none, and he spent a good part of his life giving things back. The biggest of them has a mountain in it, and the gate is open to everybody.",
])

P_CY = _own([
    "Naw diwrnod cyn Nadolig 1896 safodd gŵr chwech a deugain oed ar ei draed o flaen Cyngor Dinas Los Angeles. Roedd ganddo anrheg i’r ddinas. Parc cyhoeddus o ryw dair mil o erwau oedd hi.[[pbs,lap]]",
    "Fe’i cymhellid i wneud cynnig, meddai wrthynt. Dyma ddyletswydd pawb a ddaethai i feddu ar ychydig gyfoeth, meddai, i’r gymuned y llwyddodd ynddi. Roedd am i’r tir gael ei gadw’n barc am byth.[[pbs,gui]]",
    "Roedd yn agos i bum milltir sgwâr o fynydd, dyffryn a nant.[[gui]] Griffith Jenkins Griffith oedd enw’r gŵr, ac ar fferm ger Pen-y-bont ar Ogwr y ganed ef.[[gui,ucl]]",
    "|| Pwy | Griffith Jenkins Griffith",
    "|| Ganed | 4 Ionawr 1850, Betws, ger Pen-y-bont ar Ogwr, Morgannwg",
    "|| Aeth i America | 1865, gydag ewythr",
    "|| Rhoddodd | 3,015 o erwau i bobl Los Angeles, ar 16 Rhagfyr 1896",
    "|| Gadawodd arian at | Y Theatr Roegaidd (1930) ac Arsyllfa Griffith (1935)",
    "|| Bu farw | 6 Gorffennaf 1919, Los Angeles",
    "## Pum Milltir i’r Gogledd o Ben-y-bont",
    "Ar fryn rhwng afonydd Llynfi a Garw y mae Betws, bum milltir i’r gogledd o Ben-y-bont ar Ogwr. Yn 1801 roedd 306 o bobl yn y plwyf i gyd.[[gen]] Ar ben y bryn, yng nghanol y pentref, y mae eglwys Dewi Sant. Fe’i codwyd yn y ddeuddegfed ganrif, ac mae’n adeilad rhestredig o’r radd uchaf.[[cad]]",
    "-> town-bridgend.html | Pen-y-bont ar Ogwr, a’r tair afon",
    "Tir Iarll yw enw’r wlad o’i gwmpas, ac roedd yn enwog am ei beirdd. Bu dau ohonynt yn byw yn y plwyf hwn yn y bymthegfed ganrif, Dafydd Fychan a Llywelyn Goch y Dant.[[cad]] Dri chan mlynedd wedyn roedd gwehydd ym Metws o’r enw John Bradford, a gasglai hen lawysgrifau Cymraeg. Un o’i ddisgyblion oedd saer maen ifanc, Edward Williams, a ddaeth yn Iolo Morganwg. O bren wedi’i beintio y gwnaed cofeb Bradford yn yr eglwys.[[bra,cad]]",
    "Roedd teulu Griffith ar eu fferm ers cenedlaethau. Griffith Morgan Griffith oedd y tad, a Mary Jenkins y fam.[[gui]] Ffermio a wnâi ef, a gweithio yn y pyllau hefyd.[[pbs]] Griffith oedd y plentyn hynaf, a aned ar 4 Ionawr 1850.[[ucl,pbs]] (1852 sydd mewn dau lyfr ar hanes Los Angeles a ddaeth allan yn ystod ei oes.)[[gui,lew]]",
    "Clywodd am America pan oedd yn fach iawn, ac roedd am fynd.[[lew]] Yn 1865 roedd ewythr yn mynd, ac aeth â’r bachgen gydag ef.[[gui,lap]]",
    "## Benjamin Mowry",
    "I Pennsylvania yr aethant, i Ashland yn gyntaf.[[gui,ucl]] Yna daeth y bachgen i Danville, tref lofaol o ugain mil o bobl. Pedair ar ddeg oedd ef, medd un o’r llyfrau hanes, neu bymtheg, o gyfrif o 1850. Y naill ffordd neu’r llall nid oedd ganddo neb o’i deulu ei hun yno.[[lew]]",
    "Bu’n ffodus. Cymerodd hen ŵr o’r enw Benjamin Mowry ef i’w dŷ. Gofalodd Mowry a’i wraig Jane amdano fel pe bai’n blentyn iddynt, a’i anfon i’r ysgol. Gorffennodd ei addysg mewn sefydliad yn Efrog Newydd.[[lew]]",
    "Aeth i weithio i gwmni cerbydau yn Pittsburgh, ac wedyn bu’n ddyn papur newydd am rai blynyddoedd yn Pennsylvania.[[gui,lew]] Yn 1872 roedd ganddo rai miloedd o ddoleri wrth gefn, ac aeth adref i Forgannwg i weld ei rieni.[[lew]]",
    "Yno ar y fferm yr oedd, yn cael gwyliau tawel, pan ddaeth y newydd ato. Roedd y banc yn Pittsburgh wedi methu. Banc yr Odyddion oedd hwnnw, ac ynddo ef yr oedd pob ceiniog a gynilodd.[[lew]]",
    "Dwy ar hugain oed oedd ef. Hwyliodd yn ôl i America ar unwaith i ddechrau eto, a’r tro hwn aeth yr holl ffordd ar ei thraws, i San Francisco.[[lew,gui]]",
    "## Y Gŵr a Ddarllenai’r Creigiau",
    "1873 oedd hi, a dyddiau mawr y mwyngloddiau. Gweithiai Griffith ar bapurau newydd yn San Francisco, fel yn Pennsylvania gynt.[[lew]] Cafodd swydd ar yr Alta California, prif bapur yr arfordir hwnnw, ac ysgrifennu ei adroddiadau ar y mwyngloddiau.[[gui]]",
    "Aeth i lawr iddynt i weld drosto’i hun. Bu yn y Comstock Lode dro ar ôl tro, yn edrych ar y graig ac yn dysgu beth oedd ynddi. Ymhen ychydig flynyddoedd gwyddai gymaint nes bod cwmnïau’n ei dalu i ddweud wrthynt beth oedd gwerth mwynglawdd.[[lew,gui]] Erbyn 1880 roedd ganddo ofal am bymtheg o fwyngloddiau ar Prospect Mountain yn Nevada.[[gui]]",
    "Yna prynodd fwyngloddiau iddo’i hun, a deffro un diwrnod a chanfod ei fod mewn dyled ddofn. Roedd arno arian i bump o bobl. Galwodd hwy ynghyd a dweud y gwir wrthynt. Ni fynnai fynd yn fethdalwr, meddai. Talai ei gyflog iddynt yn llog nes y gallai dalu’r gweddill. Cytunasant, a chynnig benthyg rhagor iddo. Cyn pen blwyddyn roeddent i gyd wedi’u talu.[[lew]] Gwnaeth dair ffortiwn yn y mwyngloddiau, medd hanes y sir yn 1889, a cholli dwy.[[lew]]",
    "Cadwodd y drydedd. O arian Mecsico y daeth, yn Chihuahua.[[lew,obs]] Ac fe’i rhoddodd mewn tir.",
    "## Los Feliz",
    "Tref hanner Sbaenaidd oedd Los Angeles yn 1882, a deuddeng mil o bobl ynddi.[[gui]] I’r gogledd, y tu hwnt i’r strydoedd olaf, roedd ransh o’r enw Los Feliz. Rhoesai Coron Sbaen ef i filwr o’r enw Feliz ryw gan mlynedd ynghynt.[[obs,chc]] Ym mis Rhagfyr 1882 prynodd Griffith yr hyn oedd ar ôl ohono.[[pbs,obs]] Roedd dros bedair mil o erwau, a phum milltir o afon ar hyd yr ymyl, a mynydd yn y cefn.[[lap,gui]]",
    "Cadwai ddefaid yno, chwe mil ohonynt, a chant a hanner o wartheg godro.[[pbs]] Cymerodd rhyw Dr Sketchley beth o’r tir ar les ar gyfer fferm estrys, a rhedeg coets iddi o ben draw lein y ceir cebl, er mwyn i bobl y ddinas gael dod i edrych ar yr adar.[[new,pbs]]",
    "Roedd yr afon yn werth mwy na’r ransh. Lle sych yw Los Angeles, ac roedd achosion yn y llysoedd ers blynyddoedd ynghylch pwy oedd biau’r dŵr. Griffith oedd biau cyfran ohono. Yn 1884 gwerthodd y gyfran honno i’r ddinas am tua £10,300 (hanner can mil o ddoleri). Roedd yn werth pedair neu bum gwaith cymaint.[[lew,new,mw]]",
    "Yr un flwyddyn anfonodd adref i Forgannwg. Daeth ei fam a’i dad allan ato, gyda phump o’i frodyr a thair o’i chwiorydd, a rhoddodd gartref iddynt i gyd ar y ransh.[[lew]] Roedd gan y teulu o’r fferm ym Metws ddyffryn yng Nghaliffornia i fyw ynddo.",
    "Yn 1887 priododd Christina Mesmer o Los Angeles. O Alsace-Lorraine y daethai ei theulu, ac roedd ganddi ffortiwn ei hun.[[gui,lew]] Roedd yn gantores ac yn bianydd gwych, meddai’r Los Angeles Times, a siaradai bedair iaith. Tair oedd gan y priodfab, a’r Gymraeg yn un ohonynt.[[pbs]]",
    "## Pedwar Ugain a Deg",
    "Nid oedd wedi anghofio Danville. Roedd yn fain yno. O’i hugain mil o bobl dim ond pedair mil oedd ar ôl, a gwerthid cartrefi am nad oedd y trethi arnynt wedi’u talu. Pan aeth yn ôl i weld y dref, canfu fod Benjamin Mowry, a oedd yn ddeg a phedwar ugain, ar ei hôl hi gyda’i drethi yntau.[[lew]]",
    "Aeth Griffith a thalu. Daeth yn ôl a rhoi’r dderbynneb yn llaw’r hen ŵr. Yna clywodd Mowry’n dweud wrth ei wraig beth a wnaethai eu bachgen drostynt, a bu’n rhaid iddo droi ei wyneb draw.[[lew]]",
    "Y tro nesaf y bu yno, ar ei daith briodas, roedd y ddau wedi marw. Cododd garreg uwch eu pennau, o wenithfaen caboledig, ddeunaw troedfedd o uchder.[[lew]] A phan gafodd fab, y flwyddyn wedyn, fe’i galwodd yn Vandell Mowry.[[gui]]",
    "## Anrheg Nadolig",
    "Ar daith yn Ewrop roedd wedi edrych ar y parciau. Parciau mawr oedd gan ddinasoedd mawr, penderfynodd, a gwell i Los Angeles, a’i bryd ar fod yn ddinas fawr, gael un hefyd.[[exh,obs]] Bu’n meddwl am y peth am flynyddoedd.[[gui]]",
    "Felly daeth at y cyngor ar 16 Rhagfyr 1896. Rhaid ei wneud yn lle hamdden a gorffwys i’r lliaws, meddai, yn gyrchfan i’r bobl gyffredin. Roedd am wneud Los Angeles yn ddinas hapusach, lanach a gwell.[[lap]]",
    "!! gjg-portrait",
    "Yn eu hewyllysiau y gadawai gwŷr cyfoethog bethau felly fel arfer. Nid oedd ef am aros. Dymunai roi’r rhodd hon tra oedd eto yn llawn nerth ei ddyddiau, meddai, er mwyn cael mwynhau ei harddwch a’i phleserau gyda’i gymdogion.[[gui]]",
    "Roedd y cynghorwyr yn pryderu. Roedd y tir filltir y tu allan i’r ddinas. Pwy âi mor bell? A phwy a dalai am y ffyrdd?[[exh]] Ond cytuno a wnaethant. Cymerodd dros flwyddyn i fesur y tir, ac ar 5 Mawrth 1898 llanwyd siambr y cyngor gan dyrfa a ddaeth i weld trosglwyddo’r gweithredoedd.[[gui]]",
    "!! gjg-river",
    "Dyna’r darn mwyaf o dir a gawsai unrhyw ddinas yn y byd erioed at barc, medd hanes 1901, a’r unig un â mynydd ynddo.[[gui]] Enwyd stryd yn y ddinas yn Griffith Avenue.[[gui]] Yn nhymor Nadolig 1896, ysgrifennodd y masnachwr Harris Newmark, y llanwodd Griffith hosan Los Angeles mor hael.[[new]]",
    "Roedd craig fawr o dywodfaen yn y bryniau, a chlogwyn ar ei hochr ogleddol. Yno yr hoffai fynd ag ymwelwyr pan ddangosai’r parc iddynt, a Griffith’s Altar, Allor Griffith, y’i gelwid. Bee Rock ydyw bellach.[[chc]] Gweithiai dros ei gymdogion mewn ffyrdd eraill hefyd. Roedd yn swyddog o’r Citizens’ League, a fynnai lywodraeth onest yn y ddinas. Yn 1897 aeth yr holl ffordd i Washington i siarad dros dyfwyr ffrwythau de Califfornia, a chael iddynt yr hyn a ofynasent.[[gui]]",
    # HOLD: Ifan deciding
    "Ym mis Medi 1903, mewn gwesty yn Santa Monica, saethodd ei wraig. Dihangodd Christina Griffith drwy ffenestr, a byw, ond collodd lygad. Dywedodd yn blaen wrth y llys beth a wnaethai. Yn 1904 dedfrydwyd ef i ddwy flynedd o garchar, ac i San Quentin yr anfonwyd ef. Cafodd hi ysgariad, a gwnaeth ei chartref gyda theulu ei chwaer. Bu farw yn 1948.[[cdc,pbs]]",
    # HOLD: Ifan deciding
    "Daeth ef allan o San Quentin yn 1906, a gweithio dros garchardai gwell. Ef oedd ysgrifennydd a thrysorydd y Prison Reform League, ac ysgrifennodd bennod o’i llyfr, Crime and Criminals, am yr hyn a welodd.[[cdc,cri]] Dylid rhyddhau carcharor, ysgrifennodd, dan amodau a roddai iddo o leiaf gyfle teg i ddod yn aelod defnyddiol o’r gymuned.[[cdc]]",
    "## Maes Pleser y Bobl",
    "Nid oes diben i barc os na all neb ei gyrraedd. Yn 1910 nid oedd ffordd iawn iddo o hyd, a dywedodd y cyngor eto nad oedd ganddo arian at un. Ysgrifennodd Griffith lyfr bach, Parks, Boulevards and Playgrounds. Rhoddodd ynddo luniau o bobl yn cario graean y parc ymaith, ac o geffylau pobl eraill yn bwyta ei borfa.[[pbs]]",
    "Ysgrifennodd ynddo beth yw diben parciau. Maes pleser y bobl ydynt, meddai, ac nid oes dim yn gwneud mwy o les i iechyd y cyhoedd.[[pbs]] Dylent fod yn agored i bawb, heb gau neb allan oherwydd hil, cred na lliw.[[mar]] Mae’r geiriau hynny ar yr arwydd yn y parc heddiw.",
    "Roedd wedi dechrau edrych i fyny hefyd. Perthynai i gymdeithas o bobl a astudiai’r sêr, ac adwaenai’r seryddwyr ar Fynydd Wilson, yn y mynyddoedd uwchlaw’r ddinas. Yno edrychodd drwy’r telesgop mawr. Roedd ei ddrych yn drigain modfedd ar draws, ac nid oedd un mwy yn y byd.[[obs,exh]]",
    "Dylai dyn ailystyried beth sydd o werth, meddai pan ddaeth oddi wrtho. Pe gallai’r ddynolryw i gyd edrych drwy’r telesgop hwnnw, byddai’n newid y byd![[obs]]",
    "Ni allai’r ddynolryw i gyd fynd i ben Mynydd Wilson. Felly ar 12 Rhagfyr 1912 cynigiodd anrheg Nadolig arall i’r ddinas: tua £20,500 (can mil o ddoleri) i godi arsyllfa yn y parc.[[obs,new,mw]] Roedd i gael telesgop y câi unrhyw un edrych drwyddo am ddim. Byddai yno neuadd wyddoniaeth, a theatr â lluniau byw i ddysgu ffeithiau natur.[[obs]] Y flwyddyn wedyn addawodd theatr Roegaidd hefyd, at ddramâu a cherddoriaeth yn yr awyr agored.[[obs]]",
    "Cynhaliodd y dinasyddion gyfarfod yn Neuadd y Ddinas i ddiolch iddo.[[new]] Yna bu dadlau, a rhagor o ddadlau, ac ni chodwyd dim. Yn 1916 roedd ei iechyd yn pallu. Gwnaeth ewyllys. Ynddi gadawodd yr arian at y ddwy, a nodi’n union beth oedd yr arsyllfa i fod, ac ymhle, a beth oedd i’w wneud ynddi.[[obs]] Bu farw ar 6 Gorffennaf 1919, heb weld yr un garreg o’r naill na’r llall.[[obs,pca]]",
    "## Y Pedwerydd ar Ddeg o Fai",
    "Y theatr a ddaeth gyntaf. Fe’i codwyd ymysg y bryniau, yng ngheunant Vermont, yn ôl cynllun a adawsai ef ar ei ôl, a chostiodd tua £42,200 (dau gant a phum mil o ddoleri). Ar 25 Medi 1930 y bu’r perfformiad cyntaf.[[pca,chc,mw]]",
    "At yr arsyllfa aeth yr ymddiriedolwyr at y bobl orau a gaed. Helpodd George Ellery Hale, a wnaethai’r telesgopau ar Fynydd Wilson, gyda’r cynllun. John Austin a Frederick Ashley oedd y penseiri. Ym mis Mawrth 1933 bu daeargryn mawr yn Long Beach, a gwnaethant y waliau’n fwy trwchus. Torrwyd y dywarchen gyntaf ar 20 Mehefin. Gwnaeth chwe cherflunydd gofeb i’r seryddwyr mawr, i sefyll wrth ei hymyl.[[obs]]",
    "Bu un newid. Yn 1923, bedair blynedd ar ôl marw Griffith, dyfeisiwyd peiriant a allai daflu holl awyr y nos ar du mewn cromen. Gofynnodd yr ymddiriedolwyr i’w deulu. Cytunasant fod hwn yn nes at yr hyn a fynnai nag unrhyw sinema, ac felly cafodd Los Angeles blanetariwm, y trydydd yn America.[[obs]]",
    "Agorwyd Arsyllfa Griffith ar 14 Mai 1935.[[obs,exh]] Adeilad gwyn ydyw, a thair cromen iddo, ar ochr y mynydd uwchlaw’r ddinas. Erbyn 2002 roedd saith deg miliwn o bobl wedi bod yno.[[obs]]",
    "!! gjg-observatory",
    "Y diwrnod hwnnw rhoddodd yr ymddiriedolwyr yr adeilad i’r ddinas, a’r ddinas sydd wedi’i gadw byth er hynny. Gosodwyd y telesgop gorau y gellid ei brynu dan un o’r cromenni, at ddefnydd pwy bynnag a ddymunai ddod. Ni chostiai ddim i edrych. Dyna a ofynasai ef.[[obs]]",
    "## O Dir Iarll i Los Feliz",
    "Mae’r parc wedi tyfu er 1896. Rhoddodd Griffith ei hun fil o erwau eto, ar hyd yr afon, a rhoddodd eraill hefyd. Mae dros 4,200 o erwau yno bellach, gyda sw, amgueddfa, a milltiroedd o lwybrau lle nad oes dim ond y bryniau.[[lap,chc]] Mae deng miliwn o bobl yn byw yn y ddinas a’r trefi o’i hamgylch.[[exh]]",
    "Yng nghyntedd yr arsyllfa y mae ei bortread. Fe’i peintiwyd ar ôl iddo farw, ac felly gallodd yr artist roi’r adeilad gorffenedig i mewn y tu ôl i’w ysgwydd. Wrth ei ymyl mae penderfyniad y cyngor yn 1896, yn dweud y derbyniai’r ddinas y rhodd.[[exh]] I lawr wrth y ffordd i mewn i’r parc saif mewn efydd, bedair troedfedd ar ddeg o uchder.[[pbs]]",
    "Mae’r eglwys ar ei bryn ym Metws o hyd, uwchlaw afonydd Llynfi a Garw, a’r astell beintiedig i’r gwehydd a gasglai hen lawysgrifau.[[cad]] Aeth bachgen i lawr oddi yno yn 1865 gyda’i ewythr, a fawr ddim arall. Rhoddodd hen ŵr yn Danville gartref iddo pan nad oedd ganddo un, a threuliodd ran dda o’i oes yn rhoi pethau’n ôl. Mae mynydd yn y mwyaf ohonynt, ac mae’r glwyd ar agor i bawb.",
])

STORY = dict(id="griffith-park-griffith-j-griffith", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-bridgend.html", "Bridgend", "Pen-y-bont ar Ogwr"), ("person-iolo-morganwg.html", "Iolo Morganwg", "Iolo Morganwg")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Griffith J. Griffith left a farm at Bettws, near Bridgend, in 1865. At Christmas in 1896 he gave the people of Los Angeles 3,015 acres of mountain and valley for a park, and he left the money for the Greek Theatre and Griffith Observatory.",
  sumCy="Yn 1865 gadawodd Griffith J. Griffith fferm ym Metws, ger Pen-y-bont ar Ogwr. Adeg Nadolig 1896 rhoddodd 3,015 o erwau o fynydd a dyffryn yn barc i bobl Los Angeles, a gadawodd yr arian at y Theatr Roegaidd ac Arsyllfa Griffith.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"griffith-park-griffith-j-griffith": dict(cy_slug="griffith-park-griffith-j-griffith", picture="c:Griffith Observatory (18994825184).jpg",
    related=["kenfig-under-the-sand"], subjects=["modern", "overseas"], dwb=[],
    refs=[
      (_B, "J. M. Guinn", "Historical and Biographical Record of Los Angeles and Vicinity", "Chicago, 1901",
       "His home near Bridgend, his career and the gift.", "Ei gartref ger Pen-y-bont, ei yrfa a’r rhodd.", _GUI),
      (_B, "Lewis Publishing Company", "An Illustrated History of Los Angeles County", "Chicago, 1889",
       "Benjamin Mowry, the mines and the family from Wales.", "Benjamin Mowry, y mwyngloddiau a’r teulu o Gymru.", _LEW),
      (_B, "Harris Newmark", "Sixty Years in Southern California, 1853–1913", "New York, 1916",
       "The water, the park and the observatory, by a neighbour.", "Y dŵr, y parc a’r arsyllfa, gan gymydog.", _NEW),
      (_O, "City of Los Angeles", "Griffith Park", "Department of Recreation and Parks",
       "The gift and the park today.", "Y rhodd a’r parc heddiw.", _LAP),
      (_O, "Griffith Observatory", "A History of Griffith Observatory 1896–2002", "Los Angeles",
       "The will, the plan and the building.", "Yr ewyllys, y cynllun a’r adeilad.", _OBS),
      (_O, "Hadley Meares", "The Complex Life of Griffith J. Griffith", "PBS SoCal, 2019",
       "His letter to the council and his book on parks.", "Ei lythyr at y cyngor a’i lyfr ar barciau.", _PBS),
      (_O, "Cadw", "Church of St David, Bettws", "listed building report 18626",
       "The church and the poets of his home parish.", "Eglwys a beirdd ei blwyf genedigol.", _CAD),
      # HOLD: Ifan deciding (goes with the held paragraphs)
      (_O, "California Department of Corrections and Rehabilitation", "Unlocking History", "23 May 2019",
       "The events of 1903 and San Quentin.", "Digwyddiadau 1903 a San Quentin.", _CDC),
      # HOLD: Ifan deciding (goes with the held paragraphs)
      (_B, "Prison Reform League", "Crime and Criminals", "Los Angeles, 1910",
       "With his chapter on San Quentin.", "Gyda’i bennod ar San Quentin.", _CRI),
    ])}
