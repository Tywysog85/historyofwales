"""George Auger, the Cardiff Giant: a long read (story-george-auger-cardiff-giant.html, /en/long-reads/george-auger-cardiff-giant,
/cy/erthyglau/george-auger-cardiff-giant).

The certificate and army, census and passport papers were traced by Joanna Keen, Liz Rees and Ted Richards for the Roath Local History Society, 2020, and
their dates are followed where the publicity differs (born 48 Gough Street, 27 December 1881; London by 1884; not taken to America as a baby).
Height: the bills say eight feet and more; his army draft card of 1918 says 7ft 6in. The page says whose figure each one is.
Left out and reported to the coordinator: the way he left the Marines (1895), his 1895 court appearance (no outcome known) and the end of his railway job.
HELD: one paragraph in P_EN and one in P_CY, each under the comment "HOLD: Ifan deciding" (lift both out together; no other line depends on them).
Welsh Newspapers Online, newspapers.com and Papers Past were read as search excerpts only (/tmp/fb/search-excerpts.md): the sites refused the page.
"""
from lrkit import SA3, SA4, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-ga-")
_ROA = "https://roathlocalhistorysociety.org/2020/08/10/captain-george-auger-the-cardiff-giant-tallest-man-on-earth-and-the-jimi-hendrix-connection/"
_TEM = "https://roathlocalhistorysociety.org/2023/06/09/the-street-names-of-temperance-town/"
_E99 = "https://newspapers.library.wales/view/3285304/3285306"
_ENA = "https://newspapers.library.wales/view/4196460/4196463"
_EAD = "https://newspapers.library.wales/view/4196580"
_EIN = "https://newspapers.library.wales/view/4196635/4196638"
_ERE = "https://newspapers.library.wales/view/4196650/4196652/37"
_EWI = "https://newspapers.library.wales/view/4196715/4196719"
_EWA = "https://newspapers.library.wales/view/4198219/4198222"
_NZH = "https://paperspast.natlib.govt.nz/newspapers/NZH19081219.2.45"
_AFF = "https://afflictor.com/?p=35289"
_YOR = "https://historicnewspapers.sc.edu/lccn/sn84026925/1922-12-08/ed-1/seq-3/ocr/"
_PEO = "https://historicnewspapers.sc.edu/lccn/sn92065554/1905-04-13/ed-1/seq-4/ocr/"
_KLE = "https://cartoonresearch.com/index.php/captain-auger-a-giant-mystery/"
_TRA = "https://travsd.wordpress.com/2012/12/27/stars-of-vaudeville-551-george-auger/"
_BLB = "https://britishlistedbuildings.co.uk/300018494-neuadd-y-dref-town-hall-maesteg"
_CAR = "https://andreas-praefcke.de/carthalia/uk/uk_cardiff_empire.htm"
_BOS = "https://www.newspapers.com/newspage/431092346/"

FIGS = {
    "ga-queen": fig("Queen Street, Cardiff (4641724).jpg", "Martin Ridley, National Library of Wales", PD,
        "Queen Street, Cardiff, about 1905. George Auger played the Empire on this street in November 1908",
        "Heol y Frenhines, Caerdydd, tua 1905. Bu George Auger yn chwarae yn yr Empire ar y stryd hon ym mis Tachwedd 1908", 1200, 920),
    "ga-rodney": fig("Rodney Parade Newport 2020.jpg", "COYB01", SA4,
        "Rodney Parade, Newport, in 2020. George Auger led the Wallabies out at Newport in December 1908",
        "Rodney Parade, Casnewydd, yn 2020. Arweiniodd George Auger y Wallabies i’r cae yng Nghasnewydd ym mis Rhagfyr 1908", 4032, 3024),
    "ga-maesteg": fig("Maesteg Town Hall Clock Tower.jpg", "Penscynor", SA3,
        "Maesteg Town Hall, built in 1881. This front is of 1914, five years after Auger played there",
        "Neuadd y Dref, Maesteg, a godwyd yn 1881. O 1914 y daw’r wyneb hwn, bum mlynedd ar ôl i Auger berfformio yno", 1103, 1000),
}

CITES = dict([
    _src("roa", "Roath Local History Society, 2020", "Cymdeithas Hanes Lleol y Rhath, 2020", "Captain George Auger, the Cardiff Giant, tallest man on Earth",
         "Joanna Keen, Liz Rees and Ted Richards, Roath Local History Society, 10 August 2020", "Joanna Keen, Liz Rees a Ted Richards, Cymdeithas Hanes Lleol y Rhath, 10 Awst 2020",
         "The birth certificate, army papers, census and passport form, with the newspapers of 1896 to 1922.", "Y dystysgrif geni, papurau’r fyddin, y cyfrifiad a’r ffurflen basbort, gyda phapurau newydd 1896 i 1922.", _ROA),
    _src("tem", "Roath Local History Society, 2023", "Cymdeithas Hanes Lleol y Rhath, 2023", "The street names of Temperance Town", "Roath Local History Society, 9 June 2023", "Cymdeithas Hanes Lleol y Rhath, 9 Mehefin 2023",
         "Jacob Scott Matthews, the streets, John Gough, and the clearing of the 1930s.", "Jacob Scott Matthews, y strydoedd, John Gough, a chlirio’r 1930au.", _TEM),
    _src("may", "Evening Express, 10 May 1899", "Evening Express, 10 Mai 1899", "William Henry Auger, doorkeeper at the Alhambra", "Evening Express, Cardiff (Welsh Newspapers Online)", "Evening Express, Caerdydd (Papurau Newydd Cymru)",
         "The tallest doorkeeper in London, six feet eleven in his socks, and the small boy opposite.", "Y porthor talaf yn Llundain, chwe throedfedd ac un fodfedd ar ddeg yn ei sanau, a’r bachgen bach gyferbyn.", _E99),
    _src("act", "Evening Express, 5 November 1908", "Evening Express, 5 Tachwedd 1908", "Cardiff Giant as Actor", "Evening Express, Cardiff (Welsh Newspapers Online)", "Evening Express, Caerdydd (Papurau Newydd Cymru)",
         "A native of Cardiff, born near the Great Western Station; author of the libretto.", "Brodor o Gaerdydd, a aned ger gorsaf y Great Western; awdur y libreto.", _ENA),
    _src("adv", "Evening Express, 9 November 1908", "Evening Express, 9 Tachwedd 1908", "Cardiff Empire, Queen Street", "Advertisement, Evening Express (Welsh Newspapers Online)", "Hysbyseb, Evening Express (Papurau Newydd Cymru)",
         "‘Written and Arranged by George Auger’, the tallest actor on earth.", "‘Written and Arranged by George Auger’, yr actor talaf ar y ddaear.", _EAD),
    _src("int", "Evening Express interview, 10 November 1908", "Cyfweliad yr Evening Express, 10 Tachwedd 1908", "Tallest Man in the World", "Evening Express, Cardiff, page 3 (Welsh Newspapers Online)", "Evening Express, Caerdydd, tudalen 3 (Papurau Newydd Cymru)",
         "His own account of his family, with his sister Lucy and his wife in the company, and Mr Rommel.", "Ei hanes ef ei hun am ei deulu, gyda’i chwaer Lucy a’i wraig yn y cwmni, a Mr Rommel.", _EIN),
    _src("rev", "Evening Express review, 10 November 1908", "Adolygiad yr Evening Express, 10 Tachwedd 1908", "Cardiff Empire", "Evening Express, Cardiff (Welsh Newspapers Online)", "Evening Express, Caerdydd (Papurau Newydd Cymru)",
         "First place on the bill, and never a funnier version on the stage.", "Y lle cyntaf ar y rhaglen, ac ni bu fersiwn ddoniolach ar lwyfan.", _ERE),
    _src("wif", "Evening Express, 12 November 1908", "Evening Express, 12 Tachwedd 1908", "Birthday at the Cardiff Empire", "Evening Express, Cardiff, page 4 (Welsh Newspapers Online)", "Evening Express, Caerdydd, tudalen 4 (Papurau Newydd Cymru)",
         "Mrs Auger’s presents over the footlights, and her husband’s thanks to his native town.", "Anrhegion Mrs Auger dros oleuadau’r llwyfan, a diolch ei gŵr i’w dref enedigol.", _EWI),
    _src("wal", "Evening Express, December 1908", "Evening Express, Rhagfyr 1908", "Australia v. Newport", "Evening Express, Cardiff (Welsh Newspapers Online)", "Evening Express, Caerdydd (Papurau Newydd Cymru)",
         "The Wallabies led out by ‘the Giant Auger’; the crowd and Jack Jones.", "‘The Giant Auger’ yn arwain y Wallabies allan; y dorf a Jack Jones.", _EWA),
    _src("nzh", "New Zealand Herald, 19 December 1908", "New Zealand Herald, 19 Rhagfyr 1908", "The Wallabies’ remaining engagements", "New Zealand Herald (Papers Past)", "New Zealand Herald (Papers Past)",
         "The match with Newport on 19 December.", "Y gêm yn erbyn Casnewydd ar 19 Rhagfyr.", _NZH),
    _src("nyt", "New York Times, 1904", "New York Times, 1904", "The Cardiff Giant Arrives in NYC", "New York Times, 1904, quoted on Afflictor.com", "New York Times, 1904, a ddyfynnir ar Afflictor.com",
         "The steamship La Bretagne from Le Havre, Madison Square Garden, and Mrs Auger.", "Y llong La Bretagne o Le Havre, Madison Square Garden, a Mrs Auger.", _AFF),
    _src("wor", "Joseph Van Raalte, New York World, 1922", "Joseph Van Raalte, New York World, 1922", "George Auger Dead", "New York World, reprinted in the Yorkville Enquirer, 8 December 1922", "New York World, a ailargraffwyd yn y Yorkville Enquirer, 8 Rhagfyr 1922",
         "His childhood, school, the stolen overcoat and his wish to make people happy, in his own words.", "Ei blentyndod, yr ysgol, y gôt a ddygwyd a’i awydd i wneud pobl yn hapus, yn ei eiriau ei hun.", _YOR),
    _src("peo", "New York Press, 1905", "New York Press, 1905", "Captain George Auger at the dog show", "New York Press, reprinted in The People, 13 April 1905", "New York Press, a ailargraffwyd yn The People, 13 Ebrill 1905",
         "His handwriting, his common sense and his wit.", "Ei lawysgrifen, ei synnwyr cyffredin a’i ffraethineb.", _PEO),
    _src("kle", "Tom Klein, Cartoon Research", "Tom Klein, Cartoon Research", "Captain Auger, A Giant Mystery", "Tom Klein, Cartoon Research, 20 August 2016", "Tom Klein, Cartoon Research, 20 Awst 2016",
         "Maple Lawn Farm, the ten years of the play, the Harold Lloyd contract, and the script in Los Angeles.", "Maple Lawn Farm, deng mlynedd y ddrama, cytundeb Harold Lloyd, a’r sgript yn Los Angeles.", _KLE),
    _src("tra", "Trav S.D., Travalanche", "Trav S.D., Travalanche", "George Auger, a.k.a. The Cardiff Giant", "Trav S.D., Travalanche, 27 December 2012", "Trav S.D., Travalanche, 27 Rhagfyr 2012",
         "The stone figure of 1869, the vaudeville years and the name of Captain.", "Ffigur carreg 1869, y blynyddoedd vaudeville ac enw’r Capten.", _TRA),
    _src("bos", "Boston Globe, March 1908", "Boston Globe, Mawrth 1908", "Jack the Giant Killer at Boston", "Boston Globe, March 1908 (Newspapers.com)", "Boston Globe, Mawrth 1908 (Newspapers.com)",
         "The duel between the giant and Mr Rommel.", "Yr ornest rhwng y cawr a Mr Rommel.", _BOS),
    _src("blb", "Listed building record, Maesteg", "Cofnod adeilad rhestredig, Maesteg", "Neuadd y Dref (Town Hall), Maesteg", "British Listed Buildings", "British Listed Buildings",
         "Henry Harris’s hall of 1881 over a covered market; the front of 1913–14.", "Neuadd Henry Harris, 1881, uwchben marchnad dan do; wyneb 1913–14.", _BLB),
    _src("car", "Carthalia, Cardiff Empire", "Carthalia, Empire Caerdydd", "Cardiff: Empire Theatre", "Andreas Praefcke, Carthalia", "Andreas Praefcke, Carthalia",
         "The Empire of 1900, by Frank Matcham, with 1,726 seats.", "Empire 1900, gan Frank Matcham, gyda 1,726 o seddau.", _CAR),
])

TITLE = "George Auger: The Cardiff Giant Who Came Home to Full Houses"
TITLE_CY = "George Auger: Cawr Caerdydd a Ddaeth Adref i Dai Llawn"

P_EN = _own([
    "On a Wednesday night in November 1908 a lady was given her birthday presents on the stage of the Empire in Queen Street, Cardiff. They were handed up to her over the footlights: a gold chatelaine for her keys, a big silver travelling clock, and three bouquets. At the second performance there were five baskets of flowers and two more bouquets.[[wif]]",
    "The lady was from Edinburgh. Her husband stepped forward on the stage, and he was the reason they were all there. The bills said that he was the tallest actor on earth.[[adv,roa]] He thanked them, and the Evening Express said that he did it with feeling. He thanked them for the way they had received him ‘on his return to his native town’.[[wif]]",
    "He had been born less than a mile away, over by the station. His name was George Auger, and in New York they called him the Cardiff Giant.",
    "|| Who | George Auger, actor and author, the ‘Cardiff Giant’",
    "|| Born | William Henry Auger, 48 Gough Street, Temperance Town, Cardiff, 27 December 1881",
    "|| Mother’s home | Llanwenarth, near Abergavenny",
    "|| Wrote and played | Jack the Giant Killer, from 1906",
    "|| Welsh season | Cardiff, Newport and Maesteg, 1908–1909",
    "|| Died | New York, 30 November 1922",
    "## Gough Street",
    "Temperance Town was five streets of small houses in front of Cardiff station, on ground that had been won from the river when the Taff was straightened. A nurseryman named Jacob Scott Matthews laid it out about 1860. He was a teetotaller, and he would not have a public house in the place. Gough Street is thought to be named after John Gough, who went about the world making speeches against drink, and made one in Cardiff. Another of the five was Eisteddfod Street, because the Cardiff Eisteddfod of 1858 had been held on that ground.[[tem]]",
    "-> town-cardiff.html | Cardiff, the town he was born in",
    "The birth certificate says that William Henry Auger was born at number 48 on 27 December 1881. His father Henry was a policeman, and had been a corporal in the Coldstream Guards. His mother was Elizabeth Connop, a blacksmith’s daughter from Llanwenarth in the Usk valley, just to the west of Abergavenny. A family record calls her brother James ‘a giant of a man’.[[roa]]",
    "The family did not stay long. By September 1884 they were at Brentford, on the west side of London, and there were moves after that, from one part of the city to another.[[roa]] He never lived in Cardiff again. But Cardiff was the birthplace he gave to the Marines, to the census and to the newspapers.[[roa,act]]",
    "## A Boy Six Feet Tall",
    "He was three years old when they told him that he was too big to sit on his mother’s lap. She was a small woman, a little over five feet. ‘I wanted to cuddle up and play baby,’ he said long afterwards, ‘but I couldn’t.’ When he went to school the other children stood off in the corners and looked at him. ‘I had a kindergarten mind,’ he said, ‘and the frame of a kindergarten teacher.’ Once he hit a boy who was teasing him. ‘Why don’t you hit a feller your own size?’ said the boy, and George never found one.[[wor]]",
    "At twelve he told the Royal Marines that he had been born in 1875, and they believed him. He was five feet eight and a half, and he served for nearly a year.[[roa]]",
    "One day in September 1896 a constable at Notting Hill arrested him for looking suspicious. He was fourteen by then, and six feet six. He explained that he was looking for a bit of string, for his conker, and he offered the constable a toffee. His mother had to come to the court to say how old he was. She told them that he would be going into long trousers soon. The court let him off, and he ran home bowling his hoop.[[roa]]",
    "The Great Western Railway took him for a policeman at Paddington the next year. In the spring of 1899 he went to the Alhambra, the great music hall in Leicester Square, to open the door.[[roa]] The management put a very small boy on the other side of the entrance in the same uniform. The Evening Express in Cardiff heard of it, and sent its readers news of the tallest doorkeeper in London, a Cardiff man, who was six feet eleven in his socks. Apart from his height, it said, he was ‘an absolutely normal human being’.[[may]]",
    # HOLD: Ifan deciding
    "In June 1899 and again in August 1900 he was arrested over arrears of maintenance for a child, and the first time he agreed that the money was owed and his mother paid it.[[roa]]",
    "In the summer of 1900 he married Elizabeth Hearne, from Edinburgh. That Christmas he was on the stage at Ealing, as the giant in Puss in Boots. That is the first time that anyone is found calling him George.[[roa]]",
    "## La Bretagne",
    "There was a story about how he came to join the circus. Barnum and Bailey’s great American show was going through London, and he was the policeman on duty who held it up for the traffic. He shook hands with the giant of the show. Then he looked down at him, and asked him kindly when he expected to grow.[[wor]]",
    "However it was, he and Elizabeth sailed from Le Havre in March 1904 on the steamship La Bretagne. The berth was six feet long, and he crossed the Atlantic with his knees under his chin.[[roa]] ‘He comes from Cardiff, in Wales,’ said the New York Times, and he was to open at Madison Square Garden on the Saturday night.[[nyt]]",
    "Somebody stole his overcoat, at a boarding house. He advertised for it, and said that it was six feet long and would make a good tent.[[wor]] That overcoat did him a good turn. His mother had moved house in London, and his letters no longer found her. In November 1904 a neighbour read about the theft in a newspaper, and told her. ‘Missing Cardiff Giant,’ said the Evening Express, over an interview with her. ‘How Mother Received Good News.’[[roa]]",
    "They gave him a good many names in New York, Goliath and Titan among them.[[peo]] It was the Cardiff Giant that stayed, and there was a joke in it for Americans. In 1869 a stone man ten feet long was said to have been dug up at a place called Cardiff in the state of New York. It was a hoax, and Barnum had put a copy of it on show.[[tra,roa]] That giant was made of stone. This one came from Wales.",
    "In 1905 he went to the dog show in New York nearly every day, as an ordinary visitor. A reporter who met him there noticed his handwriting, and called it ‘classic’. His conversation, the reporter said, was ‘replete with common sense and wit’.[[peo]]",
    "## The Author",
    "In 1906 he left the circus and went into the theatre, with a play of his own.[[tra,roa]] It was called Jack the Giant Killer. He wrote it, he arranged it, and he played the giant.[[adv]]",
    "It is an old story, and the giant in it is a Welsh one.[[kle]] Auger gathered a company of small performers to play against him, and in Mr Ernest Rommel, who was three feet tall and an American, he found a proper comedian for a partner.[[int,roa]] They fought a duel. The laugh was in the way that Rommel went at it, full of swagger, with a man more than twice his height in front of him. The Boston Globe called him ‘a clever comedian’.[[bos]] The play toured America for ten years and more, and the giant lost every time.[[kle]]",
    "In June 1908 they put the whole thing on the Lusitania and brought it over to Liverpool.[[roa]]",
    "## Home to the Empire",
    "‘Cardiff Giant as Actor’ was the heading in the Evening Express on 5 November. He would be at the Empire the next week, and he was a native of Cardiff, born near the Great Western Station.[[act]]",
    "The Empire was a splendid place, only eight years old, with seats for 1,726.[[car]] ‘Premier place’ in the programme went to the Cardiff man on the Monday night, and the paper said that a funnier idea of the old, old story had never been seen on a stage.[[rev]] It was a family business by now. His wife was the Princess. His young sister Lucy was in the company too.[[int]] By Wednesday, the night of the birthday, he was drawing large houses.[[wif]]",
    "!! ga-queen",
    "He sat down with a reporter and told him about himself. Some of it was showman’s talk. He had been born in St Mary Street, he said, and carried off to America when he was ten months old. But then he gave his mother’s name, and it was the right one, Connop. He had family still at Kidwelly, he said, and at Lydney over the border. (Kidwelly was where his uncle lived.)[[roa]] His father had been a soldier. His parents and his seven brothers and sisters were all of the ordinary size, and he was an author by profession.[[int]] St Mary’s was the parish that Gough Street was in.[[roa]]",
    "## With the Wallabies at Newport",
    "The week before Christmas he was at the Newport Empire, and that was the week that the Australians came to play Newport at rugby. They were touring Britain, and the newspapers called them the Wallabies.[[wal,nzh]]",
    "They were late starting on the Saturday, because Jack Jones, one of the Newport centres, had not turned up from Pontypool. There were fourteen or fifteen thousand people waiting. At last the Wallabies came out, and at the head of them, leading them on to the field, was George Auger. There was a great laugh. Then the laugh turned into a cheer, for a long way behind them all, over by the pavilion, somebody had seen Jack Jones, running.[[wal]]",
    "!! ga-rodney",
    "-> town-newport.html | Newport, and its rugby",
    "## The Road to Maesteg",
    "He was still in Wales in the spring. In April 1909 he was playing at Maesteg Town Hall.[[roa]] It had been built in 1881 with a market underneath and the hall on top, for a town that was growing fast.[[blb]]",
    "!! ga-maesteg",
    "-> town-maesteg.html | Maesteg and the Llynfi valley",
    "He had a motor car by then. One Wednesday he was driving down the valley towards Bridgend when he was told of a cyclist lying at the side of the road. The man was bleeding, and he was unconscious. Auger put him in the car and drove him to the doctors’ surgery at Maesteg. Dr Bell Thomas found that he had bad injuries to the head.[[roa]]",
    "He was Herbert Deacon, of 26 Garn Road. Later on Auger took him home in the car. The Glamorgan Gazette gave it a few lines, and called him ‘the Welsh giant’.[[roa]]",
    "He went back to America in June 1909, and that was his home for the rest of his life.[[roa]]",
    "## Maple Lawn Farm",
    "The play ran on for years. In 1910 he was lodging in Washington with Ernest Rommel, and they both told the census that they were actors.[[roa]] By the time of the war he had a farm, Maple Lawn Farm at Bridgeport in Connecticut, where Elizabeth and he had plenty of friends.[[kle]] Lucy made her home in Connecticut too.[[roa]] He became an American citizen in January 1917, and that autumn he went to work in Cuba. In May 1918 he was in a circus at Washington, and the President’s wife, Mrs Woodrow Wilson, came to see it.[[roa]]",
    "In September 1918 he filled in a card for the American army, as every man of his age had to. The bills had been saying eight feet and more for years, but the card was not a bill, and it says seven feet six. In the box for his birthday he put the right day, the one on the certificate from Gough Street.[[roa]]",
    "He was back with Barnum and Bailey by then, and soon that was all one show with Ringling Brothers.[[roa,tra]] He used to walk round the ring beside his friend Jimmy Doll, who was thirty-three inches tall. One day he told a newspaperman, Joseph Van Raalte, what he thought about it. ‘It occurred to me perhaps the best thing I could do was to play the part as best I could,’ he said, ‘and make as many people happy as possible.’[[wor]]",
    "Then the pictures wanted him. Harold Lloyd, the film comedian, had a part for a giant in his picture Why Worry? Auger signed for about £80 a week (three hundred and fifty dollars). The two of them had their photograph taken together, and he and his bulldog, Ringling, were to go to California.[[roa,kle]]",
    "He never went. He died in New York on 30 November 1922, which was Thanksgiving Day, the week before he was to go. He was forty.[[roa]]",
    "A thousand people looked on when his coffin was brought out. The small performers who had worked with him came to the funeral, and so did the dog. He is buried in Woodlawn Cemetery, in the Bronx, and there is no stone.[[roa]] ‘He was a man, every inch of him,’ Van Raalte wrote, ‘and therefore very much of a man.’[[wor]]",
    "## What Is Left",
    "Temperance Town came down in the 1930s. The bus station was there afterwards, and now it is Central Square, with the BBC’s building where Gough Street used to be.[[roa,tem]] In Los Angeles, in the papers of the cartoon maker Walter Lantz, there is a typed script of Jack the Giant Killer, by Captain George Auger.[[kle]] And his brother James had a son, Brian Auger, who is well known as a jazz and rock musician.[[roa]]",
    "People come out of Cardiff station and cross the square to the town, past the place where number 48 stood. A policeman’s boy was born there two days after Christmas, and he grew too big for his mother’s lap, and for school desks, and for the beds on ships. He went a long way from Gough Street. When he came home with a play that he had written himself, Cardiff came to the Empire in large houses to see him, and passed presents for his wife up over the footlights.[[wif]]",
])

P_CY = _own([
    "Un nos Fercher ym mis Tachwedd 1908 cafodd gwraig ei hanrhegion pen-blwydd ar lwyfan yr Empire yn Heol y Frenhines, Caerdydd. Fe’u hestynnwyd iddi dros oleuadau’r llwyfan: cadwyn aur i ddal ei hallweddi, cloc teithio arian mawr, a thri thusw o flodau. Yn yr ail berfformiad daeth pum basgedaid o flodau a dau dusw arall.[[wif]]",
    "O Gaeredin y dôi’r wraig. Camodd ei gŵr ymlaen ar y llwyfan, ac ef oedd y rheswm eu bod i gyd yno. Dywedai’r posteri mai ef oedd yr actor talaf ar y ddaear.[[adv,roa]] Diolchodd iddynt, ac o’r galon, meddai’r Evening Express. Diolchodd iddynt am y croeso a gafodd ar ei ddychweliad i’w dref enedigol.[[wif]]",
    "Lai na milltir i ffwrdd y ganed ef, draw wrth yr orsaf. George Auger oedd ei enw, ac yn Efrog Newydd Cawr Caerdydd y galwent ef.",
    "|| Pwy | George Auger, actor ac awdur, ‘Cawr Caerdydd’",
    "|| Ganed | William Henry Auger, 48 Gough Street, Temperance Town, Caerdydd, 27 Rhagfyr 1881",
    "|| Cartref ei fam | Llanwenarth, ger y Fenni",
    "|| Ysgrifennodd a chwaraeodd | Jack the Giant Killer, o 1906",
    "|| Tymor yng Nghymru | Caerdydd, Casnewydd a Maesteg, 1908–1909",
    "|| Bu farw | Efrog Newydd, 30 Tachwedd 1922",
    "## Gough Street",
    "Pum stryd o dai bach o flaen gorsaf Caerdydd oedd Temperance Town, ar dir a enillwyd oddi ar yr afon pan sythwyd Taf. Dyn meithrinfa blanhigion o’r enw Jacob Scott Matthews a’i cynlluniodd tua 1860. Llwyrymwrthodwr oedd ef, ac ni fynnai dafarn yn y lle. Ar ôl John Gough, credir, yr enwyd Gough Street, gŵr a âi o gwmpas y byd yn areithio yn erbyn y ddiod, ac a wnaeth hynny yng Nghaerdydd. Un arall o’r pump oedd Eisteddfod Street, am mai ar y tir hwnnw y cynhaliwyd Eisteddfod Caerdydd yn 1858.[[tem]]",
    "-> town-cardiff.html | Caerdydd, y dref lle ganed ef",
    "Dywed y dystysgrif geni i William Henry Auger gael ei eni yn rhif 48 ar 27 Rhagfyr 1881. Plismon oedd ei dad Henry, a fu’n gorporal yn y Coldstream Guards. Elizabeth Connop oedd ei fam, merch i of o Lanwenarth yn nyffryn Wysg, ychydig i’r gorllewin o’r Fenni. Mewn cofnod teuluol gelwir ei brawd James yn gawr o ddyn.[[roa]]",
    "Nid arhosodd y teulu’n hir. Erbyn Medi 1884 roeddynt yn Brentford, ar ochr orllewinol Llundain, ac wedyn bu symud o’r naill ran o’r ddinas i’r llall.[[roa]] Ni fu’n byw yng Nghaerdydd byth wedyn. Ond Caerdydd oedd y man geni a roddodd i’r Môr-filwyr, i’r cyfrifiad ac i’r papurau newydd.[[roa,act]]",
    "## Bachgen chwe throedfedd",
    "Tair oed oedd ef pan ddywedwyd wrtho ei fod yn rhy fawr i eistedd ar lin ei fam. Gwraig fach oedd hi, ychydig dros bum troedfedd. Roedd am swatio a chwarae babi, meddai ymhen blynyddoedd, ond ni allai. Pan aeth i’r ysgol safai’r plant eraill draw yn y corneli ac edrych arno. Meddwl plentyn meithrin oedd ganddo, meddai, a chorff athrawes feithrin. Unwaith trawodd fachgen a oedd yn ei bryfocio. Pam na wnei di daro rhywun o’r un maint â thi, meddai’r bachgen, ac ni chafodd George hyd i neb felly erioed.[[wor]]",
    "Yn ddeuddeg oed dywedodd wrth y Môr-filwyr Brenhinol mai yn 1875 y ganed ef, a chredasant ef. Roedd yn bum troedfedd ac wyth modfedd a hanner, a gwasanaethodd am bron i flwyddyn.[[roa]]",
    "Un diwrnod ym mis Medi 1896 fe’i harestiwyd gan gwnstabl yn Notting Hill am edrych yn amheus. Pedair ar ddeg oedd ef erbyn hynny, a chwe throedfedd a chwe modfedd. Eglurodd ei fod yn chwilio am ddarn o linyn, ar gyfer ei goncer, a chynigiodd daffi i’r cwnstabl. Bu’n rhaid i’w fam ddod i’r llys i ddweud beth oedd ei oed. Dywedodd wrthynt y byddai’n mynd i drowsus hir cyn bo hir. Gollyngodd y llys ef yn rhydd, a rhedodd adref gan bowlio’i gylch.[[roa]]",
    "Y flwyddyn wedyn cymerodd y Great Western Railway ef yn blismon yn Paddington. Yng ngwanwyn 1899 aeth i’r Alhambra, y neuadd gerdd fawr yn Leicester Square, i agor y drws.[[roa]] Rhoddodd y rheolwyr fachgen bach iawn yr ochr arall i’r fynedfa yn yr un wisg. Clywodd yr Evening Express yng Nghaerdydd am hynny, ac adroddodd wrth ei ddarllenwyr am y porthor talaf yn Llundain, gŵr o Gaerdydd, a oedd yn chwe throedfedd ac un fodfedd ar ddeg yn ei sanau. Ar wahân i’w daldra, meddai, dyn cwbl gyffredin oedd ef.[[may]]",
    # HOLD: Ifan deciding
    "Ym mis Mehefin 1899 ac eto ym mis Awst 1900 fe’i harestiwyd oherwydd ôl-ddyledion cynhaliaeth plentyn, a’r tro cyntaf cytunodd fod yr arian yn ddyledus ac fe’i talwyd gan ei fam.[[roa]]",
    "Yn haf 1900 priododd Elizabeth Hearne, o Gaeredin. Y Nadolig hwnnw roedd ar y llwyfan yn Ealing, yn gawr yn Puss in Boots. Dyna’r tro cyntaf y ceir neb yn ei alw’n George.[[roa]]",
    "## La Bretagne",
    "Roedd stori am y modd y daeth i ymuno â’r syrcas. Roedd sioe fawr Americanaidd Barnum a Bailey yn mynd drwy Lundain, ac ef oedd y plismon ar ddyletswydd a’i daliodd yn ôl ar gyfer y traffig. Ysgydwodd law â chawr y sioe. Yna edrychodd i lawr arno, a gofyn iddo’n garedig pa bryd y disgwyliai dyfu.[[wor]]",
    "Sut bynnag y bu, hwyliodd ef ac Elizabeth o Le Havre ym mis Mawrth 1904 ar y llong La Bretagne. Chwe throedfedd oedd hyd y gwely, a chroesodd yr Iwerydd â’i bengliniau dan ei ên.[[roa]] O Gaerdydd, yng Nghymru, y mae’n dod, meddai’r New York Times, ac roedd i agor yn Madison Square Garden ar y nos Sadwrn.[[nyt]]",
    "Dygodd rhywun ei gôt fawr, mewn tŷ llety. Hysbysebodd amdani, a dweud ei bod yn chwe throedfedd o hyd ac y gwnâi babell dda.[[wor]] Gwnaeth y gôt honno dro da ag ef. Roedd ei fam wedi symud tŷ yn Llundain, ac nid oedd ei lythyrau’n ei chyrraedd mwyach. Ym mis Tachwedd 1904 darllenodd un o’r cymdogion am y lladrad mewn papur newydd, a dweud wrthi. ‘Missing Cardiff Giant,’ meddai’r Evening Express, uwchben cyfweliad â hi. ‘How Mother Received Good News.’[[roa]]",
    "Rhoesant lawer o enwau arno yn Efrog Newydd, a Goliath a Titan yn eu plith.[[peo]] Cawr Caerdydd a arhosodd, ac roedd jôc ynddo i Americanwyr. Yn 1869 dywedwyd bod dyn carreg deg troedfedd o hyd wedi’i gloddio o’r ddaear mewn lle o’r enw Cardiff yn nhalaith Efrog Newydd. Twyll ydoedd, ac roedd Barnum wedi rhoi copi ohono ar ddangos.[[tra,roa]] O garreg y gwnaed y cawr hwnnw. O Gymru y daeth hwn.",
    "Yn 1905 âi bron bob dydd i’r sioe gŵn yn Efrog Newydd, fel ymwelydd cyffredin. Sylwodd gohebydd a’i cyfarfu yno ar ei lawysgrifen, a’i galw’n glasurol. Roedd ei sgwrs, meddai’r gohebydd, yn llawn synnwyr cyffredin a ffraethineb.[[peo]]",
    "## Yr awdur",
    "Yn 1906 gadawodd y syrcas a mynd i’r theatr, gyda’i ddrama ei hun.[[tra,roa]] Jack the Giant Killer oedd ei henw. Ef a’i hysgrifennodd, ef a’i trefnodd, ac ef a chwaraeai’r cawr.[[adv]]",
    "Hen stori yw hi, a Chymro yw’r cawr ynddi.[[kle]] Casglodd Auger gwmni o berfformwyr bychain i chwarae yn ei erbyn, ac ym Mr Ernest Rommel, Americanwr tair troedfedd o daldra, cafodd gomedïwr go iawn yn bartner.[[int,roa]] Ymladdent ornest. Yn null Rommel o fynd ati yr oedd y chwerthin, yn llawn rhodres, a dyn dros ddwywaith ei daldra o’i flaen. Comedïwr clyfar, meddai’r Boston Globe amdano.[[bos]] Teithiodd y ddrama America am ddeng mlynedd a mwy, a’r cawr a gollai bob tro.[[kle]]",
    "Ym mis Mehefin 1908 rhoesant y cyfan ar y Lusitania a dod ag ef drosodd i Lerpwl.[[roa]]",
    "## Adref i’r Empire",
    "‘Cardiff Giant as Actor’ oedd y pennawd yn yr Evening Express ar 5 Tachwedd. Byddai yn yr Empire yr wythnos wedyn, ac roedd yn frodor o Gaerdydd, wedi’i eni ger gorsaf y Great Western.[[act]]",
    "Lle ysblennydd oedd yr Empire, wyth oed yn unig, a seddau ynddo i 1,726.[[car]] I’r gŵr o Gaerdydd y rhoddwyd y lle cyntaf yn y rhaglen ar y nos Lun, a dywedodd y papur na welwyd erioed syniad doniolach o’r hen, hen stori ar lwyfan.[[rev]] Busnes teuluol oedd hwn erbyn hynny. Ei wraig oedd y Dywysoges. Roedd ei chwaer ifanc Lucy yn y cwmni hefyd.[[int]] Erbyn y nos Fercher, noson y pen-blwydd, roedd yn denu cynulleidfaoedd mawr.[[wif]]",
    "!! ga-queen",
    "Eisteddodd gyda gohebydd ac adrodd ei hanes wrtho. Siarad dyn sioe oedd peth ohono. Yn Heol Eglwys Fair y ganed ef, meddai, ac aethpwyd ag ef i America yn ddeng mis oed. Ond yna rhoddodd enw ei fam, a hwnnw oedd yr un iawn, Connop. Roedd ganddo deulu yng Nghydweli o hyd, meddai, ac yn Lydney dros y ffin. (Yng Nghydweli yr oedd ei ewythr yn byw.)[[roa]] Milwr fu ei dad. Pobl o faint cyffredin oedd ei rieni a’i saith brawd a chwaer i gyd, ac awdur oedd ef wrth ei alwedigaeth.[[int]] Plwyf y Santes Fair oedd y plwyf yr oedd Gough Street ynddo.[[roa]]",
    "## Gyda’r Wallabies yng Nghasnewydd",
    "Yr wythnos cyn y Nadolig roedd yn yr Empire yng Nghasnewydd, a dyna’r wythnos y daeth yr Awstraliaid i chwarae rygbi yn erbyn Casnewydd. Ar daith ym Mhrydain yr oeddynt, a’r Wallabies oedd enw’r papurau arnynt.[[wal,nzh]]",
    "Roeddynt yn hwyr yn dechrau ar y dydd Sadwrn, am nad oedd Jack Jones, un o ganolwyr Casnewydd, wedi cyrraedd o Bont-y-pŵl. Roedd pedair mil ar ddeg neu bymtheng mil o bobl yn aros. O’r diwedd daeth y Wallabies allan, ac ar y blaen, yn eu harwain i’r cae, roedd George Auger. Bu chwerthin mawr. Yna trodd y chwerthin yn floedd o gymeradwyaeth, oherwydd ymhell ar eu hôl i gyd, draw wrth y pafiliwn, roedd rhywun wedi gweld Jack Jones, yn rhedeg.[[wal]]",
    "!! ga-rodney",
    "-> town-newport.html | Casnewydd, a’i rygbi",
    "## Y ffordd i Faesteg",
    "Roedd yn dal yng Nghymru yn y gwanwyn. Ym mis Ebrill 1909 roedd yn perfformio yn Neuadd y Dref, Maesteg.[[roa]] Fe’i codwyd yn 1881 â marchnad oddi tani a’r neuadd uwchben, i dref a dyfai’n gyflym.[[blb]]",
    "!! ga-maesteg",
    "-> town-maesteg.html | Maesteg a Chwm Llynfi",
    "Roedd ganddo gar modur erbyn hynny. Un dydd Mercher roedd yn gyrru i lawr y cwm i gyfeiriad Pen-y-bont pan ddywedwyd wrtho am feiciwr yn gorwedd ar ochr y ffordd. Roedd y dyn yn gwaedu, ac yn anymwybodol. Rhoddodd Auger ef yn y car a’i yrru i feddygfa’r meddygon ym Maesteg. Gwelodd Dr Bell Thomas fod ganddo anafiadau drwg i’w ben.[[roa]]",
    "Herbert Deacon oedd ef, o 26 Garn Road. Yn ddiweddarach aeth Auger ag ef adref yn y car. Rhoddodd y Glamorgan Gazette ychydig linellau i’r peth, a’i alw’n ‘the Welsh giant’.[[roa]]",
    "Aeth yn ôl i America ym mis Mehefin 1909, ac yno y bu ei gartref am weddill ei oes.[[roa]]",
    "## Maple Lawn Farm",
    "Aeth y ddrama yn ei blaen am flynyddoedd. Yn 1910 roedd yn lletya yn Washington gydag Ernest Rommel, a dywedodd y ddau wrth y cyfrifiad mai actorion oeddynt.[[roa]] Erbyn adeg y rhyfel roedd ganddo fferm, Maple Lawn Farm yn Bridgeport, Connecticut, lle’r oedd gan Elizabeth ac yntau ddigon o gyfeillion.[[kle]] Yn Connecticut y gwnaeth Lucy hithau ei chartref.[[roa]] Daeth yn ddinesydd Americanaidd ym mis Ionawr 1917, a’r hydref hwnnw aeth i weithio yng Nghiwba. Ym mis Mai 1918 roedd mewn syrcas yn Washington, a daeth gwraig yr Arlywydd, Mrs Woodrow Wilson, i’w gweld.[[roa]]",
    "Ym mis Medi 1918 llanwodd gerdyn i fyddin America, fel yr oedd yn rhaid i bob dyn o’i oed ei wneud. Wyth troedfedd a mwy a fu ar y posteri ers blynyddoedd, ond nid poster oedd y cerdyn, a saith troedfedd a chwe modfedd sydd arno. Yn y blwch ar gyfer ei ben-blwydd rhoddodd y dyddiad iawn, yr un ar y dystysgrif o Gough Street.[[roa]]",
    "Roedd yn ôl gyda Barnum a Bailey erbyn hynny, a chyn hir roedd honno’n un sioe â Ringling Brothers.[[roa,tra]] Cerddai o amgylch y cylch wrth ochr ei gyfaill Jimmy Doll, a oedd yn dair modfedd ar ddeg ar hugain o daldra. Un diwrnod dywedodd wrth newyddiadurwr, Joseph Van Raalte, beth a feddyliai am y peth. Trawodd ef, meddai, mai’r peth gorau y gallai ei wneud oedd chwarae’r rhan cystal ag y gallai, a gwneud cynifer o bobl yn hapus ag oedd modd.[[wor]]",
    "Yna daeth y ffilmiau i’w geisio. Roedd gan Harold Lloyd, y comedïwr ffilm, ran i gawr yn ei ffilm Why Worry? Arwyddodd Auger am ryw £80 yr wythnos (tri chant a hanner o ddoleri). Tynnwyd llun y ddau gyda’i gilydd, ac roedd ef a’i gi tarw, Ringling, i fynd i Galiffornia.[[roa,kle]]",
    "Nid aeth byth. Bu farw yn Efrog Newydd ar 30 Tachwedd 1922, sef Dydd Diolchgarwch, yr wythnos cyn y daith. Deugain oed oedd ef.[[roa]]",
    "Roedd mil o bobl yn gwylio pan ddaethpwyd â’i arch allan. Daeth y perfformwyr bychain a fu’n gweithio gydag ef i’r angladd, ac felly hefyd y ci. Ym Mynwent Woodlawn, yn y Bronx, y claddwyd ef, ac nid oes carreg.[[roa]] Dyn oedd ef, bob modfedd ohono, ysgrifennodd Van Raalte, ac felly’n gryn dipyn o ddyn.[[wor]]",
    "## Yr hyn sydd ar ôl",
    "Tynnwyd Temperance Town i lawr yn y 1930au. Yr orsaf fysiau fu yno wedyn, a’r Sgwâr Canolog sydd yno bellach, ag adeilad y BBC lle bu Gough Street.[[roa,tem]] Yn Los Angeles, ym mhapurau’r gwneuthurwr cartwnau Walter Lantz, mae sgript deipiedig o Jack the Giant Killer, gan y Capten George Auger.[[kle]] Ac roedd gan ei frawd James fab, Brian Auger, sy’n adnabyddus fel cerddor jazz a roc.[[roa]]",
    "Daw pobl allan o orsaf Caerdydd a chroesi’r sgwâr i’r dref, heibio i’r fan lle safai rhif 48. Yno y ganed mab i blismon ddeuddydd ar ôl y Nadolig, a thyfodd yn rhy fawr i lin ei fam, ac i ddesgiau’r ysgol, ac i’r gwelyau ar longau. Aeth ymhell o Gough Street. Pan ddaeth adref â drama a ysgrifennodd ef ei hun, daeth cynulleidfaoedd mawr o Gaerdydd i’r Empire i’w weld, ac estyn anrhegion i’w wraig dros oleuadau’r llwyfan.[[wif]]",
])

STORY = dict(id="george-auger-cardiff-giant", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-cardiff.html", "Cardiff", "Caerdydd"), ("town-maesteg.html", "Maesteg", "Maesteg"), ("town-newport.html", "Newport", "Casnewydd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="George Auger was born beside Cardiff station in 1881 and became a star of the American circus, then an actor who wrote his own play. In November 1908 he brought it home to Cardiff, led the Wallabies out at Newport, and stopped his car for an injured cyclist near Maesteg.",
  sumCy="Ganed George Auger wrth ymyl gorsaf Caerdydd yn 1881 a daeth yn un o sêr syrcas America, ac yna’n actor a ysgrifennodd ei ddrama ei hun. Ym mis Tachwedd 1908 daeth â hi adref i Gaerdydd, arweiniodd y Wallabies i’r cae yng Nghasnewydd, a stopiodd ei gar i feiciwr a anafwyd ger Maesteg.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"george-auger-cardiff-giant": dict(cy_slug="george-auger-cardiff-giant", picture="c:Queen Street, Cardiff (4641724).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Joanna Keen, Liz Rees and Ted Richards", "Captain George Auger, the Cardiff Giant, tallest man on Earth", "Roath Local History Society, 10 August 2020",
       "The certificate, the census and the army papers.", "Y dystysgrif, y cyfrifiad a phapurau’r fyddin.", _ROA),
      (_O, "Evening Express", "Tallest Man in the World", "Cardiff, 10 November 1908, page 3", "The interview at the Cardiff Empire.", "Y cyfweliad yn Empire Caerdydd.", _EIN),
      (_O, "Evening Express", "Birthday at the Cardiff Empire", "Cardiff, 12 November 1908, page 4", "The presents, and his thanks to his native town.", "Yr anrhegion, a’i ddiolch i’w dref enedigol.", _EWI),
      (_O, "Evening Express", "Australia v. Newport", "Cardiff, December 1908", "George Auger leads out the Wallabies.", "George Auger yn arwain y Wallabies allan.", _EWA),
      (_O, "Evening Express", "William Henry Auger, doorkeeper at the Alhambra", "Cardiff, 10 May 1899", "The tallest doorkeeper in London.", "Y porthor talaf yn Llundain.", _E99),
      (_O, "Joseph Van Raalte", "George Auger Dead", "New York World, reprinted in the Yorkville Enquirer, 8 December 1922", "His life in his own words.", "Ei fywyd yn ei eiriau ei hun.", _YOR),
      (_O, "Tom Klein", "Captain Auger, A Giant Mystery", "Cartoon Research, 20 August 2016", "The play, the farm and the script.", "Y ddrama, y fferm a’r sgript.", _KLE),
      (_O, "Roath Local History Society", "The street names of Temperance Town", "9 June 2023", "The five streets by the station.", "Y pum stryd wrth yr orsaf.", _TEM),
    ])}
