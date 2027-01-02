"""Harry Grindell Matthews of Tor Clawdd: a long read (story-grindell-matthews-tor-clawdd.html, /en/long-reads/grindell-matthews-tor-clawdd,
/cy/erthyglau/grindell-matthews-tor-clawdd). For 24 December 2026 (the sky projector, Christmas Eve 1930).

The first press message by wireless telephone, Newport to Cardiff: The Times obituary (12 September 1941) says he "is also said to have sent" it, with no
year; the Sydney Daily Mirror (27 November 1951) gives 1912, twelve miles, and the Western Mail as the paper; the Gower history blog also gives 1912; the
Frenchay page puts it beside the Hucks flight of September 1911. The page says 1912 and gives the claim to The Times. Western Mail not seen (after 1910
it is not on Welsh Newspapers Online). He was not the first to send speech without wires in Wales: Preece spoke to Flat Holm in the 1890s.
Tor Clawdd: 1934 in five sources (the BBC blog alone has 1938). Not used: diabetes, and the stories that Churchill came, except to say his biographer
found nothing. Trove, Welsh Newspapers Online and Papers Past were read as search excerpts only (/tmp/fb/search-excerpts.md): the site refused the page.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gm-")
_TIM = "http://www.winterbourne.freeuk.com/grindellmatthews.html"
_FRE = "https://www.frenchaymuseumarchives.co.uk/Archives/PagesBiogy/Matthews_HG.htm"
_BBC = "https://www.bbc.co.uk/blogs/waleshistory/2011/02/harry_grindell_matthews_death_ray_inventor.html"
_CLY = "https://clydachheritagecentre.com/the-death-ray-harry-grindell-matthews/"
_GOW = "https://gowerhiddenhistory.blogspot.com/2017/10/126-death-ray-matthews.html"
_HOU = "https://gowerhiddenhistory.blogspot.com/2017/10/129-lady-houston.html"
_PEN = "http://gowerhiddenhistory.blogspot.com/2018/02/142-penller-castell.html"
_FT = "https://rexresearch.com/grinmatth/grmatthews.htm"
_HAN = "https://api.parliament.uk/historic-hansard/commons/1924/may/28/air-service-tests"
_T38 = "https://time.com/archive/6780368/milestones-feb-7-1938/"
_LUM = "https://time.com/archive/6862063/science-luminaphone/"
_MIR = "https://trove.nla.gov.au/newspaper/article/275673040"
_ALB = "https://trove.nla.gov.au/newspaper/article/102334126"
_EE = "https://papuraunewydd.llyfrgell.cymru/view/4211184/4211188/128"
_ELY = "https://www.peoplescollection.wales/items/382862"
_BAR = "https://www.peoplescollection.wales/items/883781"
_ERH = "https://earlyradiohistory.us/1912emv.htm"
_AIR = "https://airminded.org/2009/03/27/the-death-ray-men/"

FIGS = {
    "gm-bungalow": fig("“Dr Death Ray”‘s bungalow laboratory at Tor Clawdd - geograph.org.uk - 6045917.jpg", "Alan Hughes", SA2,
        "Tor Clawdd in 2019: the bungalow that Harry Grindell Matthews built as his home and laboratory",
        "Tor Clawdd yn 2019: y byngalo a gododd Harry Grindell Matthews yn gartref ac yn labordy", 960, 720),
    "gm-gwair": fig("Mynydd y Gwair and Tor Clawdd - geograph.org.uk - 6217677.jpg", "S Dumpleton", SA2,
        "Mynydd y Gwair and Tor Clawdd in 1982, the open moorland north of Swansea",
        "Mynydd y Gwair a Thor Clawdd yn 1982, y rhostir agored i’r gogledd o Abertawe", 960, 639),
    "gm-flatholm": fig("Flat Holm - geograph.org.uk - 2101509.jpg", "M J Richardson", SA2,
        "Flat Holm, the Welsh island in the Bristol Channel, from the air",
        "Ynys Echni, yr ynys Gymreig ym Môr Hafren, o’r awyr", 2048, 1536),
}

CITES = dict([
    _src("times", "The Times, 1914, 1937 and 1941", "The Times, 1914, 1937 ac 1941", "Mr H. Grindell-Matthews: Electrical Research (obituary, 12 September 1941)",
         "The Times, printed on the Winterbourne village site", "The Times, ar wefan pentref Winterbourne",
         "The Cardiff aeroplane of 1911, the Press message from Newport, Buckingham Palace; the company wound up in 1914; the engagement of 1937, ‘of Tor Cloud, Clydach’; the plaque of 2009.",
         "Awyren Caerdydd yn 1911, y neges i’r wasg o Gasnewydd, Palas Buckingham; dirwyn y cwmni i ben yn 1914; dyweddïad 1937, ‘of Tor Cloud, Clydach’; plac 2009.", _TIM),
    _src("fren", "Frenchay Museum", "Amgueddfa Frenchay", "Harry Grindell Matthews of Winterbourne", "Frenchay Museum Archives", "Archifau Amgueddfa Frenchay",
         "Birth, schooling and South Africa; the Hucks flight at Ely; the sky projector at Hampstead.", "Ei eni, ei addysg a De Affrica; ehediad Hucks yn Nhrelái; y taflunydd awyr yn Hampstead.", _FRE),
    _src("bbc", "BBC Wales History, 2011", "BBC Wales History, 2011", "The man who invented the death ray", "Phil Carradice, BBC Wales History, 2 February 2011", "Phil Carradice, BBC Wales History, 2 Chwefror 2011",
         "The Ely flight; the lights and noises at Tor Clawdd; the motorbikes; the troops of 1939; the funeral.", "Ehediad Trelái; y goleuadau a’r synau yn Nhor Clawdd; y beiciau modur; milwyr 1939; yr angladd.", _BBC),
    _src("clyd", "Clydach Heritage Centre", "Canolfan Treftadaeth Clydach", "The Death Ray (Harry Grindell Matthews)", "Clydach Heritage Centre, with Jonathan Foster", "Canolfan Treftadaeth Clydach, gyda Jonathan Foster",
         "Tor Clawdd built in 1934; the fence and the landing strip; what people in the village remembered.", "Codi Tor Clawdd yn 1934; y ffens a’r llain lanio; atgofion pobl y pentref.", _CLY),
    _src("gow", "Gower Hidden History, 2017", "Gower Hidden History, 2017", "126 Death Ray Matthews", "Gower Hidden History, 16 October 2017", "Gower Hidden History, 16 Hydref 2017",
         "The farmhouse lodgings, the Masons Arms, the rooms at Tor Clawdd, Flat Holm, and the ashes.", "Y llety yn y ffermdy, y Masons Arms, ystafelloedd Tor Clawdd, Ynys Echni, a’r llwch.", _GOW),
    _src("hou", "Gower Hidden History on Lady Houston", "Gower Hidden History ar Lady Houston", "129 Lady Houston", "Gower Hidden History, October 2017", "Gower Hidden History, Hydref 2017",
         "Lieutenant-Colonel Etherton’s visits to Tor Clawdd; the flight over Everest in 1933.", "Ymweliadau’r Is-gyrnol Etherton â Thor Clawdd; yr ehediad dros Everest yn 1933.", _HOU),
    _src("pen", "Gower Hidden History on Penlle’r Castell", "Gower Hidden History ar Benlle’r Castell", "142 Penlle’r Castell", "Gower Hidden History, 2 February 2018", "Gower Hidden History, 2 Chwefror 2018",
         "The earthwork castle, 1,213 feet up, the highest point in Gower.", "Y castell pridd, 1,213 troedfedd i fyny, man uchaf Gŵyr.", _PEN),
    _src("ft", "Clarke and Roberts, Fortean Times", "Clarke a Roberts, Fortean Times", "Grindell ‘Death Ray’ Matthews, and Radar and the Death Ray", "David Clarke and Andy Roberts, Fortean Times, October 2003 (copy)", "David Clarke ac Andy Roberts, Fortean Times, Hydref 2003 (copi)",
         "From the government papers: the boat at Richmond Park, the tests of April 1924, the chase to Croydon, the sky projector, Tor Clawdd, the aerial mines and radar.",
         "O bapurau’r llywodraeth: y cwch ym Mharc Richmond, profion Ebrill 1924, y ras i Croydon, y taflunydd awyr, Tor Clawdd, y ffrwydron awyr a radar.", _FT),
    _src("hans", "Hansard, 28 May 1924", "Hansard, 28 Mai 1924", "Air Service Tests", "House of Commons Debates, vol. 174, cc. 421–3", "Dadleuon Tŷ’r Cyffredin, cyf. 174, col. 421–3",
         "Commander Kenworthy’s question on the ray, the answer of Mr Leach, and Lieutenant-Colonel Watts-Morgan.", "Cwestiwn y Comander Kenworthy am y pelydr, ateb Mr Leach, a’r Is-gyrnol Watts-Morgan.", _HAN),
    _src("tdate", "TIME, 7 February 1938", "TIME, 7 Chwefror 1938", "Milestones, Feb. 7, 1938", "TIME magazine", "Cylchgrawn TIME",
         "The wedding in London, and the bridegroom’s hurry back to Clydach and his aerial torpedo.", "Y briodas yn Llundain, a brys y priodfab yn ôl i Glydach ac at ei dorpido awyr.", _T38),
    _src("lum", "TIME, 23 November 1925", "TIME, 23 Tachwedd 1925", "Science: Luminaphone", "TIME magazine", "Cylchgrawn TIME",
         "The organ played by beams of light.", "Yr organ a genid gan belydrau golau.", _LUM),
    _src("mir", "Daily Mirror, Sydney, 1951", "Daily Mirror, Sydney, 1951", "Frustrated Genius Took His Death-Ray Secret to Grave", "Daily Mirror, Sydney, 27 November 1951 (Trove)", "Daily Mirror, Sydney, 27 Tachwedd 1951 (Trove)",
         "The Western Mail message of 1912, sent twelve miles from Newport; the sky projector; Mynydd y Gwair; the steel wires.", "Neges y Western Mail yn 1912, ddeuddeng milltir o Gasnewydd; y taflunydd awyr; Mynydd y Gwair; y gwifrau dur.", _MIR),
    _src("alb", "Albury Banner, 1938", "Albury Banner, 1938", "Is There a Death Ray?", "Albury Banner and Wodonga Express, 4 February 1938 (Trove)", "Albury Banner and Wodonga Express, 4 Chwefror 1938 (Trove)",
         "The laboratory ‘hidden and guarded among the mountains of Wales’.", "Y labordy ‘hidden and guarded among the mountains of Wales’.", _ALB),
    _src("ee", "Evening Express, 16 November 1909", "Evening Express, 16 Tachwedd 1909", "Wireless Telephone", "Evening Express, Cardiff (Welsh Newspapers Online)", "Evening Express, Caerdydd (Papurau Newydd Cymru)",
         "The aerophone shown to reporters in London; a voice through a brick wall; three miles in open country.", "Dangos yr aerophone i ohebwyr yn Llundain; llais drwy wal frics; tair milltir mewn gwlad agored.", _EE),
    _src("ely", "People’s Collection Wales, Ely Racecourse", "Casgliad y Werin, Cae Rasio Trelái", "Flying at Ely Racecourse", "CAER Heritage Project, People’s Collection Wales", "Prosiect Treftadaeth CAER, Casgliad y Werin Cymru",
         "The Cardiff Citizen of 22 September 1911 on Hucks and Matthews, in wind and rain.", "Y Cardiff Citizen, 22 Medi 1911, ar Hucks a Matthews, mewn gwynt a glaw.", _ELY),
    _src("bar", "People’s Collection Wales, Baran Chapel", "Casgliad y Werin, Capel y Baran", "Baran Chapel & Tor Clawdd Bungalow, Mynydd y Gwair", "Carl Ryan and Gareth Hicks, People’s Collection Wales", "Carl Ryan a Gareth Hicks, Casgliad y Werin Cymru",
         "The chapel seen from Tor Clawdd, and its congregation in 1938.", "Y capel o Dor Clawdd, a’i gynulleidfa yn 1938.", _BAR),
    _src("erh", "El Paso Herald, 17 June 1912", "El Paso Herald, 17 Mehefin 1912", "The Electromagnetic Voice", "Garrett P. Serviss, El Paso Herald, on United States Early Radio History", "Garrett P. Serviss, El Paso Herald, ar United States Early Radio History",
         "The aerophone described, with speech sent twelve miles.", "Disgrifio’r aerophone, gyda lleferydd wedi’i anfon ddeuddeng milltir.", _ERH),
    _src("air", "Airminded, 2009", "Airminded, 2009", "The death ray men", "Brett Holman, Airminded, March 2009, with letters from readers", "Brett Holman, Airminded, Mawrth 2009, gyda llythyrau darllenwyr",
         "A family from north of Craig-cefn-parc remembers its neighbour; Wimperis, the ray and radar.", "Teulu o’r gogledd o Graig-cefn-parc yn cofio’u cymydog; Wimperis, y pelydr a radar.", _AIR),
])

TITLE = "Grindell Matthews: The Death Ray Man of a Swansea Mountain"
TITLE_CY = "Grindell Matthews: Dyn y Pelydr Marwol ar Fynydd ger Abertawe"

P_EN = _own([
    "On Christmas Eve 1930 an angel appeared in the clouds over Hampstead Heath, in London. After it came the words ‘A Happy Christmas’, written across the night sky, and then the face of a clock that told the right time.[[ft,fren]]",
    "It was done from the ground, with a beam of light. The man at the machine was fifty years old, and all the world had read about him six years before, when he said that he had made a ray that could stop an aeroplane in the sky.[[ft]]",
    "Within four years of that Christmas he was lodging at a farmhouse on Mynydd y Gwair, north of Swansea, and going down to the Masons Arms at Rhydypandy for his dinner, while the builders put up his new home on the mountain.[[gow]] He called it Tor Clawdd. It was the last and the longest chapter of his work in Wales, but it was not the first.",
    "|| Who | Harry Grindell Matthews (1880–1941), electrical engineer and inventor",
    "|| Born | Winterbourne, Gloucestershire, 17 March 1880",
    "|| Welsh home | Tor Clawdd, above Rhydypandy and Clydach, from 1934",
    "|| In Cardiff | Spoke by wireless to an aeroplane in flight, September 1911",
    "|| Known for | The ‘death ray’ of 1924 and the sky projector of 1930",
    "|| Died | Tor Clawdd, 11 September 1941",
    "## A Voice Over Ely",
    "He was a farmer’s son from Winterbourne, near Bristol. He was apprenticed to a firm of electrical engineers at sixteen. At nineteen he went to the war in South Africa with Baden-Powell’s Constabulary, and was wounded twice, and it was out there that he began to think about sending the human voice without a wire.[[fren,times]]",
    "Telegraph signals were crossing oceans by then, but they were only dots and dashes. Wales knew all about that. Marconi had sent his first message over the sea from Lavernock, near Penarth, in 1897, and William Preece of Caernarfon had talked to the island of Flat Holm from the same shore, with long wires laid out on both sides of the water.[[cite:f15c-fahie-penarth]] Matthews wanted something that a man could pick up and carry.",
    "-> place-lavernock.html | Lavernock Point, where Marconi’s message crossed the sea",
    "He called it the aerophone. In November 1909 the Evening Express of Cardiff told its readers how he had shown it to a room of reporters in London. The voice came to them through a brick wall. In open country, he said, it had carried three miles.[[ee]]",
    "Then he brought it to Cardiff. In September 1911 the airman B. C. Hucks was flying from Ely Racecourse, on the west side of the city, in a Blackburn monoplane. The weather was terrible, all wind and rain. Hucks was seven hundred feet up and going at eighty-five miles an hour when the signals reached him from Matthews on the ground.[[fren,ely]]",
    "The Cardiff Citizen reported it on 22 September as the first time that anybody had spoken by wireless telephone from the ground to an aeroplane.[[ely]] Thirty years later, when The Times came to sum up his life, that was the feat it put first: ‘in 1911 at Cardiff’.[[times]]",
    "## Newport Calling Cardiff",
    "The next one was for the newspapers. In 1912 the Western Mail in Cardiff printed a message that had not come by post, or by telegraph, or along any wire. It had been spoken into Matthews’s apparatus at Newport and heard twelve miles away.[[mir]]",
    "The Times credited him with the first Press message ever sent by radio telephone, from Newport to Cardiff.[[times]] That June a newspaper in Texas was telling its own readers about the aerophone, a small box that anybody could carry, and it gave the range as twelve miles.[[erh]] It is the distance from Newport to Cardiff.",
    "So if you have ever heard a reporter on the radio, speaking from one town to a desk in another, you have heard something that was tried on the south Wales coast before the First World War.",
    "On 4 July 1912 he was at Buckingham Palace. The Court Circular recorded that the Queen had inspected the wireless telephone invented by Mr Grindell Matthews, and he spoke between two motor cars.[[ft,times]] He was photographed with David Lloyd George.[[ft]] Money was another matter. His company, the Grindell-Matthews Wireless Telephone Syndicate, was wound up by the High Court in January 1914.[[times]]",
    "## A Boat Steered by Light",
    "It would be the way of things with him all his life. The idea was good, the show was wonderful, and the business failed.",
    "When the war came the government offered £25,000 to anyone who could find a way to bring down a Zeppelin, or to steer a boat or a machine with nobody in it. Matthews used selenium, which changes when light falls on it. On a pond in Richmond Park, with the Admiralty watching, he steered a launch with nothing but the beam of a searchlight. He had his cheque the next morning.[[ft,gow]] The Admiralty never put the thing to use.[[gow,bbc]]",
    "In September 1921 he filmed Sir Ernest Shackleton, who was about to leave for the Antarctic for the last time, and he put Shackleton’s voice on the same film as his face.[[fren,ft]] The British film companies told him that talking pictures would never catch on.[[ft]] By the time Hollywood knew better, his patents had run out.[[times]] He even built an organ that was played with beams of light.[[lum]]",
    "## The Ray",
    "Then came the ray. In 1923 there were reports of French aeroplanes coming down over Germany, and Matthews told the newspapers that he believed a ray had stopped their engines, and that he had now made one himself.[[ft]]",
    "He showed reporters a motor-cycle engine stopping at fifty feet, and a bowl of gunpowder set alight.[[ft]] With enough power, he said, he could bring down aeroplanes. Six years after the bombing of London, people wanted very much for that to be true. The newspapers called it the death ray, and he was Death Ray Matthews from that day on.",
    "On 26 April 1924 the Army, the Navy and the Air Force went to his laboratory in London. He lit a lamp with the ray, and he stopped a small motor. They were not impressed. Afterwards they asked him to do it again with an engine of theirs, and offered him £1,000 if it worked. He refused.[[ft]]",
    "What followed on 27 May was like something in the pictures. The people who had put money into the ray went to the High Court that morning to stop him selling it. He knew nothing of it, and was on his way to Croydon to catch the aeroplane for Paris. They hired the fastest car they could find and drove after him. They came on to the airfield just in time to see him go.[[ft]]",
    "The next day it was in the House of Commons. ‘We are not in a position to pass judgment on the value of this ray,’ said Mr Leach, for the Air Ministry, ‘because we have not been allowed to make proper tests of it.’ It was Lieutenant-Colonel Watts-Morgan who had the last word. He asked whether the invention could be used to perform an operation on the Opposition.[[hans]]",
    "No death ray was ever proved, by Matthews or by anybody else.[[ft,air]] That year he told the Americans that he would set up a station on an island in the Bristol Channel, and finish the work there in eighteen months.[[ft]] There is a photograph, dated 1925, that is said to show the ray being tried at night on Flat Holm.[[gow]]",
    "!! gm-flatholm",
    "## Writing on the Clouds",
    "He went to America, and worked for Warner Brothers on sound for films.[[times,fren]] When he came home he had the sky projector with him. It was twenty-six feet long, and it looked something like a trench mortar.[[mir]] After the angel over Hampstead he took it to New York, and put the Stars and Stripes on the clouds ten thousand feet above the city.[[ft]]",
    "Nobody could say that this one did not work. It had been seen over London and over New York. He hoped to sell it for advertising, but the buyers did not come, and in 1931 he was facing bankruptcy.[[ft]] He was past fifty. He had made boats obey a lamp, and pictures talk, and clouds tell the time, and he had to begin again.",
    "By 1934 he had found people to back him, and he knew where he wanted to go. He had already done some of his radio experiments in the Swansea area, and he chose the hills above Clydach.[[clyd]]",
    "## Tor Clawdd",
    "Mynydd y Gwair is the high moorland that begins where the lanes above Clydach run out. It is part of Gower, the upland part, a long way from the beaches. The old earthwork of Penlle’r Castell is a few miles up the mountain road, 1,213 feet above the sea and the highest place in all Gower.[[pen,gow]] The view from it goes across the Lliw reservoirs to the Gower peninsula.[[pen]] From Tor Clawdd you can see the chapel of Y Baran, far from any village, and there is a photograph of its congregation standing outside in 1938, when Matthews was their neighbour.[[bar]]",
    "!! gm-gwair",
    "-> town-clydach.html | Clydach, the town below the mountain",
    "On two acres of this he built a large white bungalow. It had six bedrooms, two bathrooms and a laboratory. It had mains electricity and a generator besides, and water from its own well. Round it went a tall electric fence with steel gates.[[gow]] There was barbed wire along the top.[[clyd]] He could fly, and he had a landing strip made on the level ground behind the house.[[gow,clyd,bbc]]",
    "!! gm-bungalow",
    "He kept a housekeeper, and a man who did the garden and the odd jobs. He liked to walk on the mountain by himself.[[gow]] A frequent visitor was the airman Lieutenant-Colonel Etherton, who had organised the first flight over Everest in 1933.[[hou]] The newspapers liked the sound of it all, even on the other side of the world. An Australian paper wrote of a laboratory ‘hidden and guarded among the mountains of Wales’.[[alb]]",
    "## What the Neighbours Saw",
    "The neighbours had known him first as a lodger, and he had been a popular one.[[gow]] Now there was a fence. People saw strange lights in the laboratory at night. They heard noises, and they watched the little aeroplane come in and go out again.[[clyd,bbc]] When he came down to the village he had on a long black coat and a trilby hat, and a patch over one eye. He said that he had lost the sight of it working on the ray.[[clyd,fren]]",
    "It was a mountain road, and cars and motor-cycles broke down on it as they do on any mountain road. ‘Mr Matthews and his machine again,’ people said.[[bbc]] The police came, because somebody had complained that the rays were making people ill.[[ft]] Some in the villages kept well away from him, and called him Dr Death Ray.[[air,clyd]]",
    "Others did not. One family, from north of Craig-cefn-parc, remembered him sitting at the kitchen table, deep in talk with the grandfather of the house. The old man came home from Tor Clawdd one day in great excitement. He told them that he had just watched the cars being stopped.[[air]]",
    "There was a story too that Winston Churchill had come to meet him in secret at the Masons Arms. Jonathan Foster, who wrote the inventor’s life, spoke to many people round Clydach and went through the papers in the National Archives, and he found nothing to support it.[[clyd]] Matthews himself did go there for his dinner.[[gow]]",
    "## Wires in the Sky",
    "What was he doing up there? He was trying to stop the bombers. He was sure that there would be another war with Germany, and that it would come by air.[[mir,ft]]",
    "His plan was to fill the sky over a city with mines. Rockets would carry them up. Each was a length of steel wire with a parachute at one end and a bomb at the other, and they would hang there in the path of the aeroplanes. The government talked it over seriously, and did not take it up.[[mir,ft]] He worked on a way of finding submarines under water. He joined the British Interplanetary Society, and drew up plans for a ‘stratoplane’ that would fly on the edge of space.[[ft]]",
    "He married in the middle of all this. In August 1937 The Times announced that Harry Grindell-Matthews, of ‘Tor Cloud, Clydach’, was to marry Madame Ganna Walska, of Paris, a Polish opera singer and a very rich woman.[[times,gow]] The wedding was in London early in 1938. The bride went on the honeymoon alone. The bridegroom, said TIME magazine, had rushed back to Clydach to perfect an aerial torpedo.[[tdate]]",
    "Meanwhile the ray had done something that nobody expected. One of the men sent to look at it in 1924 was H. E. Wimperis of the Air Ministry. He had not been impressed, but he had not forgotten it. In January 1935 he asked the scientist Robert Watson-Watt whether a death ray could be made. The answer was no. But wireless waves bounced off aeroplanes, Watson-Watt’s assistant said, and perhaps you could find one that way.[[ft,air]] Within weeks they had done it. That was radar.[[ft]]",
    "## September 1941",
    "When the war came there were soldiers at Tor Clawdd for a time, to guard the place.[[bbc]] In February 1941 the bombers came to Swansea for three nights and burned the middle of the town.[[cite:g15-pcw-swanseablitz]] Matthews said that if London had taken up his mines it would have suffered less.[[ft]]",
    "He died suddenly at Tor Clawdd on 11 September 1941, of a heart attack. He was sixty-one.[[gow,bbc]] The Times set out his inventions one by one, from the voice over Cardiff to the pictures ‘on to the ceiling of the sky’.[[times]] Hardly anybody came to the funeral.[[bbc]] He was cremated at Pontypridd, and they brought his ashes home and scattered them at Tor Clawdd.[[gow]]",
    "His birthplace put up a blue plaque to him in 2009.[[times]] At Clydach the heritage centre tells his story, and sells the book.[[clyd]] The bungalow is still up there by the mountain road. The ray never flew, and the mines were never hung in the sky. But an airman in the rain over Ely heard his voice, and a newspaper in Cardiff printed what was said at Newport, and both of those things were done in Wales.",
])

P_CY = _own([
    "Noswyl Nadolig 1930 ymddangosodd angel yn y cymylau uwchben Hampstead Heath, yn Llundain. Ar ei ôl daeth y geiriau ‘A Happy Christmas’, wedi’u hysgrifennu ar draws awyr y nos, ac yna wyneb cloc a ddangosai’r amser iawn.[[ft,fren]]",
    "O’r ddaear y gwnaed hyn, â phelydryn o olau. Hanner cant oed oedd y dyn wrth y peiriant, ac roedd y byd i gyd wedi darllen amdano chwe blynedd ynghynt, pan ddywedodd iddo wneud pelydr a allai atal awyren yn yr awyr.[[ft]]",
    "O fewn pedair blynedd i’r Nadolig hwnnw roedd yn lletya mewn ffermdy ar Fynydd y Gwair, i’r gogledd o Abertawe, ac yn mynd i lawr i’r Masons Arms yn Rhydypandy am ei swper, tra codai’r adeiladwyr ei gartref newydd ar y mynydd.[[gow]] Tor Clawdd oedd ei enw. Dyna bennod olaf a hwyaf ei waith yng Nghymru, ond nid y gyntaf.",
    "|| Pwy | Harry Grindell Matthews (1880–1941), peiriannydd trydan a dyfeisiwr",
    "|| Ganed | Winterbourne, Swydd Gaerloyw, 17 Mawrth 1880",
    "|| Cartref yng Nghymru | Tor Clawdd, uwchlaw Rhydypandy a Chlydach, o 1934",
    "|| Yng Nghaerdydd | Siaradodd drwy’r diwifr ag awyren yn hedfan, Medi 1911",
    "|| Enwog am | ‘Pelydr marwol’ 1924 a thaflunydd awyr 1930",
    "|| Bu farw | Tor Clawdd, 11 Medi 1941",
    "## Llais uwchben Trelái",
    "Mab fferm o Winterbourne, ger Bryste, oedd ef. Yn un ar bymtheg oed fe’i prentisiwyd gyda chwmni o beirianwyr trydan. Yn bedair ar bymtheg aeth i’r rhyfel yn Ne Affrica gyda Chwnstabliaeth Baden-Powell, a chlwyfwyd ef ddwywaith, ac allan yno y dechreuodd feddwl am anfon llais dyn heb wifren.[[fren,times]]",
    "Roedd arwyddion telegraff yn croesi’r cefnforoedd erbyn hynny, ond dim ond dotiau a llinellau oeddynt. Gwyddai Cymru’n iawn am hynny. O Larnog, ger Penarth, yr anfonodd Marconi ei neges gyntaf dros y môr yn 1897, ac roedd William Preece o Gaernarfon wedi siarad ag Ynys Echni o’r un lan, â gwifrau hir wedi’u gosod y ddwy ochr i’r dŵr.[[cite:f15c-fahie-penarth]] Roedd Matthews am gael rhywbeth y gallai dyn ei godi a’i gario.",
    "-> place-lavernock.html | Trwyn Larnog, lle croesodd neges Marconi’r môr",
    "Aerophone oedd ei enw arno. Ym mis Tachwedd 1909 adroddodd yr Evening Express, Caerdydd, sut y dangosodd ef i lond ystafell o ohebwyr yn Llundain. Drwy wal frics y daeth y llais atynt. Mewn gwlad agored, meddai, roedd wedi cario tair milltir.[[ee]]",
    "Yna daeth ag ef i Gaerdydd. Ym mis Medi 1911 roedd yr awyrennwr B. C. Hucks yn hedfan o Gae Rasio Trelái, ar ochr orllewinol y ddinas, mewn awyren un adain Blackburn. Roedd y tywydd yn ofnadwy, yn wynt a glaw i gyd. Roedd Hucks saith gan troedfedd i fyny ac yn mynd bum milltir a phedwar ugain yr awr pan gyrhaeddodd yr arwyddion ef oddi wrth Matthews ar y ddaear.[[fren,ely]]",
    "Adroddodd y Cardiff Citizen ar 22 Medi mai dyma’r tro cyntaf i neb siarad drwy deleffon diwifr o’r ddaear ag awyren.[[ely]] Ddeng mlynedd ar hugain wedyn, pan ddaeth yn bryd i The Times grynhoi ei fywyd, dyna’r gamp a roddodd yn gyntaf: ‘in 1911 at Cardiff’.[[times]]",
    "## Casnewydd yn galw Caerdydd",
    "I’r papurau newydd yr oedd y nesaf. Yn 1912 argraffodd y Western Mail yng Nghaerdydd neges na ddaethai drwy’r post, na thrwy’r telegraff, nac ar hyd unrhyw wifren. Fe’i llefarwyd i mewn i beiriant Matthews yng Nghasnewydd a’i chlywed ddeuddeng milltir i ffwrdd.[[mir]]",
    "Rhoddodd The Times y clod iddo am y neges gyntaf erioed i’r wasg drwy deleffon radio, o Gasnewydd i Gaerdydd.[[times]] Ym mis Mehefin y flwyddyn honno roedd papur newydd yn Texas yn sôn wrth ei ddarllenwyr ei hun am yr aerophone, blwch bach y gallai unrhyw un ei gario, a deuddeng milltir oedd y cyrhaeddiad a roddodd.[[erh]] Dyna’r pellter o Gasnewydd i Gaerdydd.",
    "Felly os clywsoch erioed ohebydd ar y radio, yn siarad o un dref â desg mewn tref arall, clywsoch rywbeth y rhoddwyd cynnig arno ar arfordir de Cymru cyn y Rhyfel Byd Cyntaf.",
    "Ar 4 Gorffennaf 1912 roedd ym Mhalas Buckingham. Cofnododd Cylchlythyr y Llys fod y Frenhines wedi archwilio’r teleffon diwifr a ddyfeisiwyd gan Mr Grindell Matthews, a siaradodd rhwng dau gar modur.[[ft,times]] Tynnwyd ei lun gyda David Lloyd George.[[ft]] Mater arall oedd arian. Dirwynwyd ei gwmni, y Grindell-Matthews Wireless Telephone Syndicate, i ben gan yr Uchel Lys ym mis Ionawr 1914.[[times]]",
    "## Cwch a lywid gan olau",
    "Felly y byddai hi gydag ef ar hyd ei oes. Roedd y syniad yn dda, y sioe yn wych, a’r busnes yn methu.",
    "Pan ddaeth y rhyfel cynigiodd y llywodraeth £25,000 i unrhyw un a gâi hyd i ffordd o ddod â Zeppelin i lawr, neu o lywio cwch neu beiriant heb neb ynddo. Defnyddiodd Matthews seleniwm, sy’n newid pan ddisgyn golau arno. Ar bwll ym Mharc Richmond, a’r Morlys yn gwylio, llywiodd lansh â dim ond pelydryn chwilolau. Cafodd ei siec fore trannoeth.[[ft,gow]] Ni ddefnyddiodd y Morlys y peth erioed.[[gow,bbc]]",
    "Ym mis Medi 1921 ffilmiodd Syr Ernest Shackleton, a oedd ar fin gadael am yr Antarctig am y tro olaf, a rhoddodd lais Shackleton ar yr un ffilm â’i wyneb.[[fren,ft]] Dywedodd cwmnïau ffilm Prydain wrtho na fyddai mynd byth ar luniau llafar.[[ft]] Erbyn i Hollywood ddysgu’n wahanol roedd ei batentau wedi dod i ben.[[times]] Gwnaeth hyd yn oed organ a genid â phelydrau golau.[[lum]]",
    "## Y pelydr",
    "Yna daeth y pelydr. Yn 1923 roedd adroddiadau am awyrennau Ffrengig yn dod i lawr dros yr Almaen, a dywedodd Matthews wrth y papurau ei fod yn credu mai pelydr a ataliodd eu peiriannau, a’i fod yntau bellach wedi gwneud un.[[ft]]",
    "Dangosodd i ohebwyr beiriant beic modur yn stopio o hanner can troedfedd, a phowlen o bowdr gwn yn cael ei thanio.[[ft]] Gyda digon o bŵer, meddai, gallai ddod ag awyrennau i lawr. Chwe blynedd ar ôl bomio Llundain, roedd pobl yn awyddus iawn i hynny fod yn wir. Y death ray, y pelydr marwol, oedd enw’r papurau arno, a Death Ray Matthews fu yntau o’r dydd hwnnw ymlaen.",
    "Ar 26 Ebrill 1924 aeth y Fyddin, y Llynges a’r Awyrlu i’w labordy yn Llundain. Goleuodd lamp â’r pelydr, ac ataliodd fodur bach. Ni wnaeth argraff arnynt. Wedyn gofynasant iddo wneud yr un peth eto ag injan o’u heiddo nhw, a chynnig £1,000 iddo os gweithiai. Gwrthododd.[[ft]]",
    "Roedd yr hyn a ddilynodd ar 27 Mai fel rhywbeth mewn ffilm. Aeth y bobl a roesai arian yn y pelydr i’r Uchel Lys y bore hwnnw i’w atal rhag ei werthu. Ni wyddai ef ddim am hynny, ac roedd ar ei ffordd i Croydon i ddal yr awyren i Baris. Huriasant y car cyflymaf y gallent ei gael a gyrru ar ei ôl. Cyraeddasant y maes awyr mewn pryd i’w weld yn mynd.[[ft]]",
    "Drannoeth roedd y mater yn Nhŷ’r Cyffredin. Ni allent farnu gwerth y pelydr, meddai Mr Leach ar ran y Weinyddiaeth Awyr, gan na chawsent wneud profion iawn arno. Yr Is-gyrnol Watts-Morgan a gafodd y gair olaf. Gofynnodd a ellid defnyddio’r ddyfais i roi llawdriniaeth i’r Wrthblaid.[[hans]]",
    "Ni phrofwyd yr un pelydr marwol erioed, gan Matthews na chan neb arall.[[ft,air]] Y flwyddyn honno dywedodd wrth yr Americanwyr y byddai’n sefydlu gorsaf ar ynys ym Môr Hafren, ac yn gorffen y gwaith yno mewn deunaw mis.[[ft]] Mae ffotograff, a’r dyddiad 1925 arno, y dywedir ei fod yn dangos rhoi prawf ar y pelydr liw nos ar Ynys Echni.[[gow]]",
    "!! gm-flatholm",
    "## Ysgrifennu ar y cymylau",
    "Aeth i America, a gweithio i Warner Brothers ar sain i ffilmiau.[[times,fren]] Pan ddaeth adref roedd y taflunydd awyr ganddo. Roedd yn chwe throedfedd ar hugain o hyd, ac yn edrych yn debyg i fortar ffosydd.[[mir]] Ar ôl yr angel uwchben Hampstead aeth ag ef i Efrog Newydd, a rhoi baner yr Unol Daleithiau ar y cymylau ddeng mil o droedfeddi uwchlaw’r ddinas.[[ft]]",
    "Ni allai neb ddweud nad oedd hwn yn gweithio. Fe’i gwelwyd uwchben Llundain ac uwchben Efrog Newydd. Gobeithiai ei werthu at hysbysebu, ond ni ddaeth y prynwyr, ac yn 1931 roedd yn wynebu methdaliad.[[ft]] Roedd dros ei hanner cant. Roedd wedi peri i gychod ufuddhau i lamp, i luniau siarad ac i gymylau ddweud yr amser, ac roedd yn rhaid iddo ddechrau eto.",
    "Erbyn 1934 roedd wedi cael pobl i’w gefnogi, a gwyddai i ble’r oedd am fynd. Roedd eisoes wedi gwneud rhai o’i arbrofion radio yn ardal Abertawe, a dewisodd y bryniau uwchben Clydach.[[clyd]]",
    "## Tor Clawdd",
    "Mynydd y Gwair yw’r rhostir uchel sy’n dechrau lle daw’r lonydd uwchben Clydach i ben. Rhan o Ŵyr ydyw, y rhan uchel, ymhell o’r traethau. Mae hen gloddwaith Penlle’r Castell ychydig filltiroedd i fyny ffordd y mynydd, 1,213 troedfedd uwchlaw’r môr, y man uchaf yng Ngŵyr gyfan.[[pen,gow]] Mae’r olygfa oddi yno’n ymestyn ar draws cronfeydd Lliw at Benrhyn Gŵyr.[[pen]] O Dor Clawdd gellir gweld Capel y Baran, ymhell o bob pentref, ac mae ffotograff o’i gynulleidfa’n sefyll y tu allan yn 1938, pan oedd Matthews yn gymydog iddynt.[[bar]]",
    "!! gm-gwair",
    "-> town-clydach.html | Clydach, y dref islaw’r mynydd",
    "Ar ddwy erw o’r tir hwn cododd fyngalo mawr gwyn. Roedd ynddo chwe ystafell wely, dwy ystafell ymolchi a labordy. Roedd ganddo drydan o’r prif gyflenwad a generadur hefyd, a dŵr o’i ffynnon ei hun. O’i amgylch aeth ffens drydan uchel â gatiau dur.[[gow]] Roedd weiren bigog ar hyd ei phen.[[clyd]] Gallai hedfan, a gwnaed llain lanio iddo ar y tir gwastad y tu ôl i’r tŷ.[[gow,clyd,bbc]]",
    "!! gm-bungalow",
    "Cadwai wraig cadw tŷ, a dyn a wnâi’r ardd a’r mân orchwylion. Hoffai gerdded y mynydd ar ei ben ei hun.[[gow]] Ymwelydd cyson oedd yr awyrennwr yr Is-gyrnol Etherton, a drefnodd yr ehediad cyntaf dros Everest yn 1933.[[hou]] Roedd y papurau wrth eu bodd â’r hanes, hyd yn oed ym mhen draw’r byd. Ysgrifennodd papur yn Awstralia am labordy cudd, dan warchodaeth, ymysg mynyddoedd Cymru.[[alb]]",
    "## Yr hyn a welodd y cymdogion",
    "Fel lletywr yr adnabu’r cymdogion ef gyntaf, ac un poblogaidd fu hwnnw.[[gow]] Bellach roedd ffens. Gwelai pobl oleuadau rhyfedd yn y labordy liw nos. Clywent synau, a gwylient yr awyren fach yn dod i mewn ac yn mynd allan eto.[[clyd,bbc]] Pan ddôi i lawr i’r pentref gwisgai gôt ddu hir a het trilby, a chlwt dros un llygad. Dywedai iddo golli golwg y llygad hwnnw wrth weithio ar y pelydr.[[clyd,fren]]",
    "Ffordd fynydd oedd hi, a thorrai ceir a beiciau modur i lawr arni fel y gwnânt ar unrhyw ffordd fynydd. Mr Matthews a’i beiriant eto, meddai pobl.[[bbc]] Daeth yr heddlu yno, am fod rhywun wedi cwyno bod y pelydrau’n gwneud pobl yn sâl.[[ft]] Cadwai rhai yn y pentrefi’n ddigon pell oddi wrtho, a Dr Death Ray oedd eu henw arno.[[air,clyd]]",
    "Nid felly eraill. Cofiai un teulu, o’r gogledd o Graig-cefn-parc, amdano’n eistedd wrth fwrdd y gegin, yn ddwfn mewn sgwrs â thad-cu’r tŷ. Daeth yr hen ŵr adref o Dor Clawdd un diwrnod yn llawn cyffro. Dywedodd wrthynt ei fod newydd wylio’r ceir yn cael eu hatal.[[air]]",
    "Roedd stori hefyd fod Winston Churchill wedi dod i’w gyfarfod yn ddirgel yn y Masons Arms. Siaradodd Jonathan Foster, a ysgrifennodd fywyd y dyfeisiwr, â llawer o bobl o gwmpas Clydach ac aeth drwy’r papurau yn yr Archifau Gwladol, ac ni chafodd ddim i’w chefnogi.[[clyd]] Âi Matthews ei hun yno am ei swper.[[gow]]",
    "## Gwifrau yn yr awyr",
    "Beth oedd yn ei wneud i fyny yno? Ceisio atal yr awyrennau bomio. Roedd yn sicr y dôi rhyfel arall â’r Almaen, ac mai drwy’r awyr y dôi.[[mir,ft]]",
    "Ei gynllun oedd llenwi’r awyr uwchben dinas â ffrwydron. Rocedi a’u cariai i fyny. Darn o wifren ddur oedd pob un, â pharasiwt wrth un pen a bom wrth y llall, a byddent yn hongian yno yn llwybr yr awyrennau. Trafododd y llywodraeth y peth o ddifrif, ond ni dderbyniodd ef.[[mir,ft]] Gweithiodd ar ffordd o ganfod llongau tanfor o dan y dŵr. Ymunodd â’r British Interplanetary Society, a lluniodd gynlluniau ar gyfer ‘stratoplane’ a hedfanai ar ymyl y gofod.[[ft]]",
    "Priododd yng nghanol hyn i gyd. Ym mis Awst 1937 cyhoeddodd The Times fod Harry Grindell-Matthews, o ‘Tor Cloud, Clydach’, i briodi Madame Ganna Walska, o Baris, cantores opera o Wlad Pwyl a gwraig gyfoethog iawn.[[times,gow]] Yn Llundain y bu’r briodas, yn gynnar yn 1938. Aeth y briodferch ar y mis mêl ar ei phen ei hun. Roedd y priodfab, meddai cylchgrawn TIME, wedi rhuthro’n ôl i Glydach i berffeithio torpido awyr.[[tdate]]",
    "Yn y cyfamser roedd y pelydr wedi gwneud rhywbeth na ddisgwyliai neb. Un o’r dynion a anfonwyd i’w weld yn 1924 oedd H. E. Wimperis o’r Weinyddiaeth Awyr. Ni wnaeth argraff arno, ond nid anghofiodd ef chwaith. Ym mis Ionawr 1935 gofynnodd i’r gwyddonydd Robert Watson-Watt a ellid gwneud pelydr marwol. Na oedd yr ateb. Ond roedd tonnau radio’n adlamu oddi ar awyrennau, meddai cynorthwyydd Watson-Watt, ac efallai y gellid canfod un felly.[[ft,air]] O fewn wythnosau roeddynt wedi’i wneud. Radar oedd hwnnw.[[ft]]",
    "## Medi 1941",
    "Pan ddaeth y rhyfel bu milwyr yn Nhor Clawdd am gyfnod, i warchod y lle.[[bbc]] Ym mis Chwefror 1941 daeth yr awyrennau bomio i Abertawe am dair noson a llosgi canol y dref.[[cite:g15-pcw-swanseablitz]] Dywedodd Matthews y buasai Llundain wedi dioddef llai pe bai wedi derbyn ei ffrwydron ef.[[ft]]",
    "Bu farw’n sydyn yn Nhor Clawdd ar 11 Medi 1941, o drawiad ar y galon. Un a thrigain oed oedd ef.[[gow,bbc]] Rhestrodd The Times ei ddyfeisiau fesul un, o’r llais uwchben Caerdydd i’r lluniau ar nenfwd yr awyr.[[times]] Prin y daeth neb i’r angladd.[[bbc]] Amlosgwyd ef ym Mhontypridd, a daethpwyd â’i lwch adref a’i wasgaru yn Nhor Clawdd.[[gow]]",
    "Cododd ei fan geni blac glas iddo yn 2009.[[times]] Yng Nghlydach mae’r ganolfan dreftadaeth yn adrodd ei hanes, ac yn gwerthu’r llyfr.[[clyd]] Mae’r byngalo’n dal i fyny yno wrth ffordd y mynydd. Nid aeth y pelydr i’r awyr erioed, ac ni chrogwyd y ffrwydron uwchben yr un ddinas. Ond clywodd awyrennwr yn y glaw uwchben Trelái ei lais, ac argraffodd papur newydd yng Nghaerdydd yr hyn a ddywedwyd yng Nghasnewydd, ac yng Nghymru y gwnaed y ddau beth hynny.",
])

STORY = dict(id="grindell-matthews-tor-clawdd", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-clydach.html", "Clydach", "Clydach"), ("place-lavernock.html", "Lavernock Point", "Trwyn Larnog"), ("town-swansea.html", "Swansea", "Abertawe")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Harry Grindell Matthews spoke by wireless to an aeroplane over Cardiff in 1911, told the world he had a death ray in 1924, and wrote ‘A Happy Christmas’ on the clouds in 1930. From 1934 he worked behind an electric fence at Tor Clawdd, on the mountain above Clydach.",
  sumCy="Siaradodd Harry Grindell Matthews drwy’r diwifr ag awyren uwchben Caerdydd yn 1911, dywedodd wrth y byd fod ganddo belydr marwol yn 1924, ac ysgrifennodd ‘A Happy Christmas’ ar y cymylau yn 1930. O 1934 gweithiai y tu ôl i ffens drydan yn Nhor Clawdd, ar y mynydd uwchben Clydach.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"grindell-matthews-tor-clawdd": dict(cy_slug="grindell-matthews-tor-clawdd",
    picture="c:“Dr Death Ray”‘s bungalow laboratory at Tor Clawdd - geograph.org.uk - 6045917.jpg",
    related=["crwys"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "The Times", "Mr H. Grindell-Matthews: Electrical Research", "obituary, 12 September 1941, printed on the Winterbourne village site",
       "The Cardiff aeroplane and the Press message from Newport.", "Awyren Caerdydd a’r neges i’r wasg o Gasnewydd.", _TIM),
      (_O, "House of Commons", "Air Service Tests", "Hansard, 28 May 1924, vol. 174, cc. 421–3",
       "The government’s answer on the death ray.", "Ateb y llywodraeth ar y pelydr marwol.", _HAN),
      (_O, "Evening Express", "Wireless Telephone", "Cardiff, 16 November 1909",
       "The aerophone shown to reporters.", "Dangos yr aerophone i ohebwyr.", _EE),
      (_O, "TIME", "Milestones", "7 February 1938", "The wedding, and the laboratory at Clydach.", "Y briodas, a’r labordy yng Nghlydach.", _T38),
      (_O, "Daily Mirror", "Frustrated Genius Took His Death-Ray Secret to Grave", "Sydney, 27 November 1951",
       "The Western Mail message of 1912.", "Neges y Western Mail yn 1912.", _MIR),
      (_O, "David Clarke and Andy Roberts", "Grindell ‘Death Ray’ Matthews", "Fortean Times, October 2003",
       "The government papers on the ray, and the years at Tor Clawdd.", "Papurau’r llywodraeth ar y pelydr, a’r blynyddoedd yn Nhor Clawdd.", _FT),
      (_O, "Clydach Heritage Centre", "The Death Ray (Harry Grindell Matthews)", "Clydach",
       "What the village remembered.", "Atgofion y pentref.", _CLY),
      (_O, "Gower Hidden History", "126 Death Ray Matthews", "16 October 2017",
       "The house, the lodgings and the Masons Arms.", "Y tŷ, y llety a’r Masons Arms.", _GOW),
      (_O, "Phil Carradice", "The man who invented the death ray", "BBC Wales History, 2 February 2011",
       "The neighbours and the funeral.", "Y cymdogion a’r angladd.", _BBC),
      (_W, "Jonathan Foster", "The Death Ray: The Secret Life of Harry Grindell Matthews", "Inventive Publishing, 2009",
       "The full life, sold at Clydach Heritage Centre.", "Yr hanes llawn, ar werth yng Nghanolfan Treftadaeth Clydach.", None),
    ])}
