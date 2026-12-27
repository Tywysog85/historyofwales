"""Maria Leijerstam, first person to cycle from the edge of Antarctica to the South Pole: a long read
(story-maria-leijerstam-south-pole.html, /en/long-reads/maria-leijerstam-south-pole, /cy/erthyglau/maria-leijerstam-pegwn-y-de). For 27 December.

Living person: only the expedition, the training, the work since, and what Leijerstam has told the press about them. Left out: family, home, health beyond the knee
that is part of the record entry. Read for this page (no Wikipedia): Guinness World Records (two entries), Antarctic Logistics & Expeditions (three posts),
Arctic Trucks, Cycling UK's Cycle magazine, Buzz, Scoop (her own press release), road.cc (two), New Atlas, BikeRadar, Bicycle Retailer, KSL, FM4,
ICE Trikes, NASA Earth Observatory, Visit Bridgend, Burn Series, her own site, Booktopia (publisher's text of the book, not the book itself).
Not opened, so not listed: Love Her Wild (closed to the second check, so its facts came out), BBC and ITV reports, GearJunkie, Bikerumor, The Mary Sue, Business News Wales.
Sources differ: start (17 December, Guinness; others 16 or 18), supplies for Burton (two, ALE; four, Guinness), steepness (15 or 25 per cent).
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-ml-")
_GWR = "https://www.guinnessworldrecords.com/world-records/first-person-to-cycle-to-the-south-pole"
_GWB = "https://www.guinnessworldrecords.com/world-records/385603-fastest-bicycle-ride-to-the-south-pole"
_ALE = "https://antarctic-logistics.com/the-year-of-the-cycle/"
_ALS = "https://antarctic-logistics.com/expedition-update-successes-surprises-routines/"
_ALP = "https://antarctic-logistics.com/richard-parks-south-pole-arrival/"
_CUK = "https://www.cyclinguk.org/sites/default/files/document/migrated/publication/201501033.pdf"
_ATR = "https://arctictrucks.com/blog/cycling-to-the-south-pole/"
_SCP = "https://www.scoop.co.nz/stories/CU1804/S00225/new-zealand-land-of-inspiration.htm"
_BUZ = "https://www.buzzmag.co.uk/maria-leijerstam-adventurer-interview/"
_RCT = "https://road.cc/content/news/100438-maria-leijerstams-south-pole-trike"
_RCF = "https://road.cc/content/news/104976-britains-maria-leijerstram-becomes-first-person-cycle-south-pole"
_NAT = "https://newatlas.com/south-pole-fat-trike/30245/"
_BKR = "https://www.bikeradar.com/news/british-woman-aims-to-be-first-to-cycle-to-south-pole"
_BRN = "https://bicycleretailer.com/retail-news/2013/12/05/retailer-kicks-fat-bike-journey-south-pole"
_KSL = "https://www.ksl.com/article/28978777"
_FMF = "https://fm4v3.orf.at/stories/1765528/index.html"
_ICE = "https://www.icetrikes.co/blog/maria-leijerstam"
_NAS = "https://earthobservatory.nasa.gov/features/Crevasse/crevasse2.php"
_VBR = "https://www.visitbridgend.co.uk/attractions/merthyrmawrwarrennationalnaturereserve-549661"
_BUR = "https://www.burnseries.co.uk/post/the-burn-is-back-and-this-time-it-s-festive"
_BRS = "https://www.burnseries.co.uk/"
_OWN = "https://www.marialeijerstam.com/"
_BOK = "https://booktopia.com.au/cycling-to-the-south-pole-maria-leijerstam/book/9781999872007.html"

FIGS = {
    "ml-cowbridge": fig("Cowbridge High Street.jpg", "Tony Hodge", SA2,
        "The High Street of Cowbridge, in the Vale of Glamorgan, where Maria Leijerstam went to school",
        "Stryd Fawr y Bont-faen, ym Mro Morgannwg, y dref lle bu Maria Leijerstam yn yr ysgol", 640, 431),
    "ml-dunes": fig("Tall dunes at Merthyr Mawr Warren - geograph.org.uk - 1067806.jpg", "eswales", SA2,
        "The tall dunes at Merthyr Mawr Warren, seen from the south-west",
        "Twyni uchel Merthyr Mawr, o’r de-orllewin", 640, 427),
    "ml-pole": fig("Amundsen-scott-south pole station 2007.jpg", "Bill Spindler, U.S. Antarctic Program, National Science Foundation", PD,
        "The South Pole in the summer season of 2007 to 2008: the ceremonial marker, the flags of the first twelve nations of the Antarctic Treaty, and the station behind",
        "Pegwn y De yn nhymor haf 2007 i 2008: y nod seremonïol, baneri deuddeg gwlad gyntaf Cytundeb yr Antarctig, a’r orsaf y tu ôl iddynt", 1280, 960),
}

CITES = dict([
    _src("gwr", "Guinness World Records, first to cycle to the Pole", "Guinness World Records, y cyntaf i seiclo i’r Pegwn", "First person to cycle to the South Pole",
         "Guinness World Records", "Guinness World Records",
         "The start on 17 December 2013, the time, the 396.43 miles, and the change to a supported expedition on day five.",
         "Y cychwyn ar 17 Rhagfyr 2013, yr amser, y 396.43 milltir, a throi’n daith â chymorth ar y pumed dydd.", _GWR),
    _src("gwb", "Guinness World Records, unsupported bicycle ride", "Guinness World Records, taith feic heb gymorth", "Fastest bicycle ride to the South Pole (unassisted, unsupported)",
         "Guinness World Records", "Guinness World Records",
         "Juan Menéndez Granados, 17 January 2014, and Daniel Burton, 21 January.", "Juan Menéndez Granados, 17 Ionawr 2014, a Daniel Burton, 21 Ionawr.", _GWB),
    _src("ale", "Antarctic Logistics & Expeditions, 28 January 2014", "Antarctic Logistics & Expeditions, 28 Ionawr 2014", "The Year of the Cycle",
         "Antarctic Logistics & Expeditions", "Antarctic Logistics & Expeditions",
         "The three cycle expeditions of the season, and what each one did first.", "Tair taith seiclo’r tymor, a’r hyn a wnaeth pob un yn gyntaf.", _ALE),
    _src("als", "Antarctic Logistics & Expeditions, January 2014", "Antarctic Logistics & Expeditions, Ionawr 2014", "Expedition Successes, Surprises & Routines",
         "Antarctic Logistics & Expeditions", "Antarctic Logistics & Expeditions",
         "Richard Parks at the Pole on 4 January 2014, and Parker Liautaud’s walk up the Leverett Glacier.", "Richard Parks wrth y Pegwn ar 4 Ionawr 2014, a thaith gerdded Parker Liautaud i fyny Rhewlif Leverett.", _ALS),
    _src("alp", "Antarctic Logistics & Expeditions, 2 January 2014", "Antarctic Logistics & Expeditions, 2 Ionawr 2014", "Richard Parks – South Pole Arrival",
         "Antarctic Logistics & Expeditions", "Antarctic Logistics & Expeditions",
         "The first Welsh person to ski to the Pole alone, unsupported and unassisted.", "Y Cymro cyntaf i sgïo i’r Pegwn ar ei ben ei hun, heb gymorth.", _ALP),
    _src("cuk", "Cycle, the magazine of Cycling UK", "Cycle, cylchgrawn Cycling UK", "Maria Leijerstam’s Polar Cycle",
         "Interview with Dan Joyce, Cycle", "Cyfweliad â Dan Joyce, Cycle",
         "Siberia, the freezer, the gears, the glacier and the last nine miles, in her own words.", "Siberia, y rhewgell, y gêrs, y rhewlif a’r naw milltir olaf, yn ei geiriau ei hun.", _CUK),
    _src("atr", "Arctic Trucks", "Arctic Trucks", "‘Cycling to the South Pole – A world first record’ book",
         "Arctic Trucks, Iceland", "Arctic Trucks, Gwlad yr Iâ",
         "The account of the men who drove with her: the start, the climb, the tent and the luggage left behind.", "Hanes y dynion a yrrodd gyda hi: y cychwyn, y ddringfa, y babell a’r pac a adawyd.", _ATR),
    _src("scp", "Press release, Scoop, 24 April 2018", "Datganiad i’r wasg, Scoop, 24 Ebrill 2018", "New Zealand – Land of Inspiration",
         "Maria Leijerstam, on Scoop, New Zealand", "Maria Leijerstam, ar Scoop, Seland Newydd",
         "New Zealand in 2010, the three years of training, the avalanches and the slowest hour.", "Seland Newydd yn 2010, y tair blynedd o hyfforddi, yr eirlithradau a’r awr arafaf.", _SCP),
    _src("buz", "Buzz magazine", "Cylchgrawn Buzz", "Maria Leijerstam: Adventurer Interview",
         "Amanda Hunt, Buzz, Wales", "Amanda Hunt, Buzz, Cymru",
         "Aberdare, Cowbridge, coming home, and four years of planning.", "Aberdâr, y Bont-faen, dod adref, a phedair blynedd o gynllunio.", _BUZ),
    _src("rct", "road.cc, 10 December 2013", "road.cc, 10 Rhagfyr 2013", "Maria Leijerstam’s South Pole trike",
         "Mat Brett, road.cc", "Mat Brett, road.cc",
         "Every part of the trike, and who made it.", "Pob rhan o’r treisicl, a phwy a’i gwnaeth.", _RCT),
    _src("rcf", "road.cc, December 2013", "road.cc, Rhagfyr 2013", "Britain’s Maria Leijerstram becomes first person to cycle to South Pole",
         "road.cc", "road.cc",
         "The wait outside the station and the messages sent from the Pole.", "Yr aros y tu allan i’r orsaf a’r negeseuon a anfonwyd o’r Pegwn.", _RCF),
    _src("nat", "New Atlas, 27 December 2013", "New Atlas, 27 Rhagfyr 2013", "World’s first cycle to the South Pole achieved",
         "Ben Coxworth, New Atlas", "Ben Coxworth, New Atlas",
         "The time of arrival, the stable trike and the shorter, harder route.", "Amser cyrraedd, y treisicl sefydlog a’r llwybr byrrach, anos.", _NAT),
    _src("bkr", "BikeRadar, 27 November 2013", "BikeRadar, 27 Tachwedd 2013", "British woman aims to be first to cycle to South Pole",
         "BikeRadar", "BikeRadar",
         "The freezer and the dunes at Merthyr Mawr, before the expedition.", "Y rhewgell a’r twyni ym Merthyr Mawr, cyn y daith.", _BKR),
    _src("brn", "Bicycle Retailer, 5 December 2013", "Bicycle Retailer, 5 Rhagfyr 2013", "Retailer kicks off fat bike journey to the South Pole",
         "Bicycle Retailer and Industry News", "Bicycle Retailer and Industry News",
         "Daniel Burton’s start, and Eric Larsen’s attempt of 2012.", "Cychwyn Daniel Burton, ac ymgais Eric Larsen yn 2012.", _BRN),
    _src("ksl", "KSL, Utah", "KSL, Utah", "Dan Burton: Antarctic pioneer", "KSL, Utah", "KSL, Utah",
         "Burton’s ride, and the case made for it in Utah.", "Taith Burton, a’r ddadl drosti yn Utah.", _KSL),
    _src("fmf", "FM4, ORF, 19 December 2015", "FM4, ORF, 19 Rhagfyr 2015", "Cycling to the South Pole", "Reality Check, FM4, Austrian radio", "Reality Check, FM4, radio Awstria",
         "The wind and the cold, in her own words.", "Y gwynt a’r oerfel, yn ei geiriau ei hun.", _FMF),
    _src("ice", "ICE Trikes, 10 January 2025", "ICE Trikes, 10 Ionawr 2025", "Anniversary South Pole Special Edition Full Fat", "Inspired Cycle Engineering", "Inspired Cycle Engineering",
         "The makers on the Polar Cycle and the two records.", "Y gwneuthurwyr ar y Polar Cycle a’r ddwy record.", _ICE),
    _src("nas", "NASA Earth Observatory", "NASA Earth Observatory", "Beating a Path to the Pole", "NASA Earth Observatory", "NASA Earth Observatory",
         "How the tractor road up the Leverett Glacier was found.", "Sut y cafwyd ffordd y tractorau i fyny Rhewlif Leverett.", _NAS),
    _src("vbr", "Visit Bridgend", "Visit Bridgend", "Merthyr Mawr Warren National Nature Reserve", "Visit Bridgend", "Visit Bridgend",
         "The highest dune in Wales.", "Y twyn uchaf yng Nghymru.", _VBR),
    _src("bur", "The Burn Series", "The Burn Series", "The Burn is back, and this time it’s festive", "The Burn Series, 2025", "The Burn Series, 2025",
         "The races at Llantrithyd Park.", "Y rasys ym Mharc Llantriddyd.", _BUR),
    _src("brs", "The Burn Series, home page", "The Burn Series, tudalen gartref", "Adventure Racing for families", "The Burn Series", "The Burn Series",
         "What an adventure race is, and who it is for.", "Beth yw ras antur, ac i bwy y mae.", _BRS),
    _src("own", "Maria Leijerstam’s own site", "Gwefan Maria Leijerstam ei hun", "First person to Cycle to the South Pole (2013)", "marialeijerstam.com", "marialeijerstam.com",
         "From near-failure at school to a mathematics degree and the ice.", "O fethu bron yn yr ysgol i radd mewn mathemateg a’r iâ.", _OWN),
    _src("bok", "Publisher’s text of the book, 2017", "Testun cyhoeddwr y llyfr, 2017", "Cycling to the South Pole: A World First", "Booktopia, bookseller’s page", "Booktopia, tudalen y llyfrwerthwr",
         "The foreword by Sir Ranulph Fiennes, and Alun Cairns on the welcome home.", "Rhagair Syr Ranulph Fiennes, ac Alun Cairns ar y croeso adref.", _BOK),
])

TITLE = "Maria Leijerstam: First Person to Cycle to the South Pole"
TITLE_CY = "Maria Leijerstam: Y Gyntaf i Seiclo i Begwn y De"

P_EN = _own([
    "About midnight, by the clocks at home in Wales, Maria Leijerstam was two and a half miles from the South Pole and was not allowed to go any nearer. An aeroplane was about to take off. She had to stop where she was, on three fat wheels, and wait for leave to cross the last of the snow.[[rcf]]",
    "At one in the morning, on 27 December 2013, she rode in.[[rcf,nat]] She had started from the edge of the continent with 396 miles in front of her, and had crossed them in 10 days, 14 hours and 56 minutes.[[gwr]] People had walked to the Pole, and skied there, and driven. Nobody had ever cycled the whole way from the edge.[[gwr,atr]]",
    "|| Who | Maria Leijerstam, born in Aberdare, at school in Cowbridge",
    "|| The record | First person to cycle to the South Pole from the edge of Antarctica",
    "|| Arrived | 27 December 2013",
    "|| Time | 10 days, 14 hours and 56 minutes",
    "|| Distance | 396 miles, from the Ross Ice Shelf by the Leverett Glacier",
    "|| The machine | The Polar Cycle, a three-wheeler made by ICE of Falmouth",
    "## Home to Wales",
    "She was born in Aberdare and went to school in Cowbridge, in the Vale of Glamorgan.[[buz]] On her own account she came near to failing there, and then went on to take a degree in mathematics.[[own]] At university she joined the Officer Training Corps and found that she liked hard outdoor sport: triathlons, Ironman races, and runs longer than a marathon. In 2007 she ran the Marathon des Sables, which is 156 miles across the Sahara.[[cuk]]",
    "-> town-cowbridge.html | Cowbridge, the old market town of the Vale",
    "!! ml-cowbridge",
    "She was away from Wales for about fifteen years. What brought her back was New Zealand.[[buz]] In 2010 she cycled the length of it, from Cape Reinga at the top to Bluff at the bottom, and stopped on the way for two races.[[scp]] She saw that sport there was a way of life for old and young. Wales had the sea on one side and the mountains half an hour off on the other, and she decided to go home and start a business that would do the same.[[buz,scp]]",
    "The other idea came on the same ride. She was fit, she was on a bicycle, and she had always been drawn to Antarctica. Could a person cycle to the South Pole? She looked into it. Nobody had done it.[[scp,cuk]]",
    "## Fifty Falls in a Day",
    "It took her four years. She did not buy a place on somebody else’s expedition, as most people do who go to the Pole. She arranged the whole thing herself, across Antarctica and back.[[buz]] In November 2012 she went to a firm in Iceland, Arctic Trucks, to ask for its support.[[atr]] At the end of November 2013, with the start only weeks away, she was still looking for sponsors.[[bkr]] And she knew by then that others had the same plan.[[atr]]",
    "First she had to find out what the ice does to a cyclist. In Siberia there is a race called the Black Ice Race, some 400 miles along the frozen top of Lake Baikal. She was the first woman to take part in it, and she came second.[[cuk]]",
    "She had ridden an ordinary bicycle with two wheels. In one day the wind blew it from under her more than fifty times. ‘I knew Antarctica’s wind would be worse,’ she said.[[cuk]]",
    "So two wheels would not do. She thought of stabilisers. She thought of a pair of skis at the front. She talked to people in Iceland who drive trucks across Antarctica, and they told her that the snow there is packed so hard that a wheel does very well on it, so long as the tyre is wide and the air in it is right.[[cuk]] In the end she drew up her idea of a machine that would sit low, out of the wind, and could not fall over, and took it to a firm in Cornwall.[[cuk,rct]]",
    "## The Polar Cycle",
    "The firm was Inspired Cycle Engineering, or ICE, of Falmouth. They make recumbent tricycles, where the rider leans back in a seat with the pedals out in front.[[rct,nat]] They started from one of their own, the Sprint, and by the time they had finished with it, New Atlas reckoned, it was worth eleven times as much as the one in the shop.[[nat]]",
    "The frame and the seat they left much as they were. Everything behind the seat was new, brazed by hand in the workshop from aircraft-grade steel. There were two wheels in front and one behind, and tyres almost five inches across, so as not to sink. Leijerstam put spikes in the back one herself.[[rct,cuk]]",
    "The gears were the clever part. The bottom one was about half as high as the lowest on a mountain bike, so that she could keep the pedals going round up a very steep hill with a heavy load.[[cuk,rct]] It took three mountain bike chains joined end to end to go round it all. There was a brake for parking too, to stop the thing being blown away in the night.[[rct]]",
    "Then she had to make herself strong enough to drive it. She trained in Norway and Iceland as well as Siberia. She pedalled for a day in an industrial freezer, at 20 degrees below zero. Some mornings she got up and rode for three or four hours with nothing to eat or drink.[[cuk,bkr]]",
    "And she went to the beach. Merthyr Mawr, at the mouth of the Ogmore, has the highest sand dune in Wales, and she trained there.[[bkr,vbr]] Soft sand is very like snow. Before she left she got the Polar Cycle to the top of one of the dunes, with fourteen stone of weight loaded on it. ‘It shows my legs are getting stronger,’ she told BikeRadar.[[bkr]]",
    "!! ml-dunes",
    "## Down the Road She Would Ride",
    "She was not the only one. Eric Larsen, an American who knew the ice well, had set out by bicycle in 2012 and had to turn round, because he was going too slowly for the food he had.[[brn]] Helen Skelton of Blue Peter had travelled 466 miles to the Pole, partly on a bicycle and partly on skis and behind a kite.[[atr]] Nobody had yet cycled all the way in from the edge.[[atr]]",
    "Now two men were ahead of her. Daniel Burton had a bicycle shop in Utah. Juan Menéndez Granados was from Spain. Each was alone, on a bicycle with fat tyres, and they had both started from Hercules Inlet, on another side of the continent, on a route of some 700 miles.[[gwb,ale,ksl]] Burton had been going since 2 December.[[ksl]]",
    "Leijerstam had chosen another way, shorter and much steeper.[[scp,nat]] It meant that she saw the end of her journey first. An aeroplane put her down at the South Pole itself, already feeling the height. Two men from the Icelandic firm Arctic Trucks, Emil Grímsson and Torfi Jóhannsson, were there with two trucks, and they drove her for nineteen hours down to the Ross Ice Shelf, by the road that she would have to ride back.[[atr]]",
    "It is a real road, of a sort. Every summer a train of American tractors brings fuel over the ice to the station at the Pole, and it goes up through the mountains by the Leverett Glacier, which was picked because it is small, has few crevasses and is not too steep for a tractor.[[ale,nas]] The tractors press the snow down hard. That was why she wanted it.[[ale]]",
    "They camped, and she slept. Then she got on, and turned the pedals.[[atr]]",
    "## The Leverett Glacier",
    "At first it went beautifully. It was fine, and the track was hard, and down on the ice shelf the temperature was about 15 degrees below zero, which she thought very pleasant.[[atr,fmf]] She meant to do it without help. The trucks kept within reach and took pictures, but she carried all her own food and her tent, and wanted to be left to herself.[[atr,gwr]]",
    "Then came the mountains. The Transantarctic range stands right across the way, and to get over it she had to climb nearly 10,000 feet in 56 miles.[[cuk]] The wind had blown the glacier almost bare, and the spikes in her tyre bit into the ice. She had 121 pounds of baggage on the back. In places it was as steep as one in four.[[cuk]]",
    "She did not get off and pull. She cycled every inch, and where the pedals stuck she took hold of the front tyres and pushed them round with her hands.[[ale,cuk,atr]] At times she was moving at about 220 yards an hour. At one point the wheels took twelve seconds to go round once.[[scp]] Once she had to leave some of the load behind, climb on without it, and come back down for it.[[atr]]",
    "There were crevasses in the ice, and all day long there were avalanches coming down off the mountains.[[scp]] In the evening, when she was tired and hungry, she had to put up her tent in a gale and cook dried food on a very small stove.[[scp]] The next day she did it again. She was riding for up to seventeen hours at a time and sleeping for four or five.[[cuk]]",
    "Captain Scott had come through the same mountains by the Beardmore Glacier and Roald Amundsen by the Axel Heiberg, both on this side of the continent.[[scp,cuk]] There was a Welshman with Scott. He was Edgar Evans of Rhossili on Gower, who stood at the Pole on 17 January 1912 and died on the way back. Their expedition, on the Terra Nova, had set off from Cardiff docks in June 1910, and businessmen of the city had raised much of the support for it.[[cite:g08-dwb-edgar]]",
    "-> person-edgar-evans.html | Edgar Evans of Rhossili, who went to the Pole with Scott",
    "## Day Five",
    "She got to the top. After that it is almost flat, and it ought to have been easier.[[cuk]] It was worse. There was loose snow lying on the track, and a machine with three wheels has to cut three tracks through it. She stopped again and again to let air out of the tyres or put it back, with a tiny pump. It was a great deal colder, below minus 40 in the wind.[[atr,fmf]]",
    "The wind in Antarctica blows outward from the Pole, so that everybody who goes there has it in the face. She had it for ten days, lightly on some and very hard on most.[[fmf]] The height made her ill. And there was something wrong with her right knee, which had been strained on the climb and was swelling.[[cuk,scp]]",
    "There was an aeroplane to catch, and there were the two men. She kept asking the drivers how far they had got.[[scp,atr]] On the fifth day she made up her mind.[[gwr]] When Grímsson and Jóhannsson woke up in the morning her tent was down and she had gone. Her luggage was still there on the snow.[[atr]]",
    "So from that day it was a supported expedition, and the record says so.[[gwr]] The trucks carried her food and her camp. Now and then, when her feet were very cold, she got into one of them to warm them.[[atr]] Then she went on again, on her own three wheels.[[ale,rcf]] ‘She was in pain but said little about it,’ the drivers remembered, ‘and just continued and continued.’[[atr]]",
    "She had her Christmas on the plateau.[[scp]] On Boxing Day, in the evening by the clocks at home, she saw the Pole, nine miles off across the snow. Those nine miles took her between four and five hours.[[cuk]]",
    "!! ml-pole",
    "‘First person in the world to cycle the entire way to the South Pole,’ she wrote, when she had been let through. She had pedalled every metre. They showed her round the station and stamped her passport.[[rcf]] She had cried already, further back, and had already told herself that she had made it. What she thought when she arrived was, ‘Now I’m here, now what?’[[cuk]]",
    "## What the Record Is",
    "Three people cycled to the South Pole that Antarctic summer, and each of them did something that had not been done before. The company that runs the camp at Union Glacier called it the Year of the Cycle.[[ale]]",
    "Maria Leijerstam was the first. She was the first person to cycle to the Pole from the edge of the Antarctic continent, on three wheels, by the short steep route, with trucks beside her and with help from the fifth day.[[ale,gwr]]",
    "Juan Menéndez Granados arrived three weeks later, on 17 January 2014, after 46 days. He had taken no help and no supplies from anybody, and that was a first as well. When the snow was too soft for the bicycle he put on skis and pulled it behind him on his sledge.[[gwb,ale]] Daniel Burton came in on 21 January, after 51 days. He had food brought to him along the way, and where he could not ride he pushed.[[gwb,ale]] KSL, in Utah, called him the first explorer to truly ride a bicycle there.[[ksl]]",
    "The long route was 700 miles of loose snow, with ridges on it six feet high.[[gwb,ale]] Nobody had flattened it for them. They were very brave men, and none of the three takes anything away from the others. But one of them got there first.",
    "Hers was also the fastest journey from the coast to the Pole that anybody had made by the strength of the body alone.[[cuk,atr]] No skier had done it in under 18 days.[[cuk]] When ICE wrote about it in January 2025, eleven years afterwards, both her records were still standing.[[ice]]",
    "It was a good season for Wales. Eight days after her, on 4 January 2014, Richard Parks came to the Pole on skis. He had travelled 715 miles in under thirty days, and he was the first Welsh person to do it alone and with no help at all.[[als,alp]]",
    "## A Different Way to Travel",
    "She came home to be welcomed by the Prime Minister, David Cameron, and by Alun Cairns, who was afterwards Secretary of State for Wales.[[bok]] ITV had filmed the expedition for a documentary.[[rcf,bkr]] In 2016, when Wales had its Year of Adventure, she was one of the ambassadors.[[buz]]",
    "Her book came out in 2017. It is called Cycling to the South Pole: A World First, and Sir Ranulph Fiennes wrote the foreword.[[bok]] People always ask why she did it. Others had walked there and skied there, she says. She wanted hers to be a smart expedition, and to show that a cycle was a proven way for a person to cross Antarctica by their own strength.[[scp]]",
    "The firm at Falmouth still makes a trike with fat tyres, and thousands of people ride them, on beaches and forest tracks and in the snow. For the anniversary they brought out a special one, with her signature on the badge.[[ice]]",
    "And the business that she came home for is still going. The races are called the Burn Series, and they are for families as much as for athletes: running, cycling, finding the way, and very likely mud.[[buz,brs]] In December 2025 there was one at Llantrithyd Park in the Vale of Glamorgan, a few miles from Cowbridge.[[bur]]",
    "It is the sort of thing that she saw in New Zealand in 2010 and thought that Wales should have. She had gone there for a long bicycle ride, and she came back with two plans. One was to get people in Wales out of doors. The other took her up a glacier with her hands on the wheels, and in at the South Pole at one o’clock in the morning, ahead of everybody.",
])

P_CY = _own([
    "Tua hanner nos, yn ôl y clociau gartref yng Nghymru, roedd Maria Leijerstam ddwy filltir a hanner o Begwn y De, ac ni châi fynd gam yn nes. Roedd awyren ar fin codi. Bu’n rhaid iddi aros yn y fan, ar dair olwyn dew, a disgwyl am ganiatâd i groesi’r darn olaf o eira.[[rcf]]",
    "Am un o’r gloch y bore, ar 27 Rhagfyr 2013, seiclodd i mewn.[[rcf,nat]] Roedd wedi cychwyn o ymyl y cyfandir a 396 milltir o’i blaen, ac wedi’u croesi mewn 10 diwrnod, 14 awr a 56 munud.[[gwr]] Roedd pobl wedi cerdded i’r Pegwn, ac wedi sgïo a gyrru yno. Nid oedd neb erioed wedi seiclo’r holl ffordd o’r ymyl.[[gwr,atr]]",
    "|| Pwy | Maria Leijerstam, a aned yn Aberdâr ac a fu yn yr ysgol yn y Bont-faen",
    "|| Y record | Y person cyntaf i seiclo i Begwn y De o ymyl yr Antarctig",
    "|| Cyrraedd | 27 Rhagfyr 2013",
    "|| Amser | 10 diwrnod, 14 awr a 56 munud",
    "|| Pellter | 396 milltir, o Silff Iâ Ross dros Rewlif Leverett",
    "|| Y peiriant | Y Polar Cycle, treisicl a wnaed gan ICE o Falmouth",
    "## Adref i Gymru",
    "Yn Aberdâr y ganed hi, ac aeth i’r ysgol yn y Bont-faen, ym Mro Morgannwg.[[buz]] Bu bron iddi fethu yno, yn ôl ei hanes ei hun, ond aeth yn ei blaen i gael gradd mewn mathemateg.[[own]] Yn y brifysgol ymunodd â Chorfflu Hyfforddi’r Swyddogion, a chael blas ar chwaraeon caled yn yr awyr agored: triathlonau, rasys Ironman, a rhedeg ymhellach na marathon. Yn 2007 rhedodd y Marathon des Sables, 156 milltir ar draws y Sahara.[[cuk]]",
    "-> town-cowbridge.html | Y Bont-faen, hen dref farchnad y Fro",
    "!! ml-cowbridge",
    "Bu i ffwrdd o Gymru am ryw bymtheng mlynedd. Seland Newydd a ddaeth â hi’n ôl.[[buz]] Yn 2010 seiclodd ar ei hyd, o Cape Reinga yn y pen uchaf i Bluff yn y gwaelod, gan aros ar y ffordd am ddwy ras.[[scp]] Gwelodd fod chwaraeon yno’n ffordd o fyw i hen ac ifanc. Roedd gan Gymru’r môr ar un ochr a’r mynyddoedd hanner awr i ffwrdd ar y llall, a phenderfynodd fynd adref a chychwyn busnes a wnâi’r un peth.[[buz,scp]]",
    "Ar yr un daith y daeth y syniad arall. Roedd hi’n heini, roedd hi ar gefn beic, a bu’r Antarctig yn ei denu erioed. A allai rhywun seiclo i Begwn y De? Aeth i chwilio. Nid oedd neb wedi gwneud.[[scp,cuk]]",
    "## Cwympo Hanner Canwaith mewn Diwrnod",
    "Cymerodd bedair blynedd iddi. Ni phrynodd le ar daith rhywun arall, fel y gwna’r rhan fwyaf sy’n mynd i’r Pegwn. Trefnodd y cwbl ei hun, ar draws yr Antarctig ac yn ôl.[[buz]] Ym mis Tachwedd 2012 aeth at gwmni yng Ngwlad yr Iâ, Arctic Trucks, i ofyn am ei gefnogaeth.[[atr]] Ddiwedd Tachwedd 2013, a’r cychwyn ychydig wythnosau i ffwrdd, roedd hi’n dal i chwilio am noddwyr.[[bkr]] A gwyddai erbyn hynny fod gan eraill yr un cynllun.[[atr]]",
    "Yn gyntaf roedd yn rhaid dysgu beth a wna’r iâ i seiclwr. Yn Siberia mae ras o’r enw y Black Ice Race, ryw 400 milltir ar hyd wyneb rhewedig Llyn Baikal. Hi oedd y fenyw gyntaf i gymryd rhan ynddi, a daeth yn ail.[[cuk]]",
    "Beic cyffredin â dwy olwyn oedd ganddi. Mewn un diwrnod chwythodd y gwynt ef oddi tani fwy na hanner canwaith. Gwyddai, meddai hi, y byddai gwynt yr Antarctig yn waeth.[[cuk]]",
    "Felly ni wnâi dwy olwyn mo’r tro. Meddyliodd am olwynion bach bob ochr. Meddyliodd am bâr o sgïau yn y blaen. Siaradodd â phobl yng Ngwlad yr Iâ sy’n gyrru tryciau ar draws yr Antarctig, a dywedasant wrthi fod yr eira yno wedi’i wasgu mor galed nes bod olwyn yn mynd yn dda iawn arno, dim ond i’r teiar fod yn llydan a’r aer ynddo’n iawn.[[cuk]] Yn y diwedd lluniodd syniad am beiriant a eisteddai’n isel, o afael y gwynt, ac na allai gwympo, ac aeth ag ef at gwmni yng Nghernyw.[[cuk,rct]]",
    "## Y Polar Cycle",
    "Inspired Cycle Engineering, neu ICE, o Falmouth oedd y cwmni. Gwneud treisiclau gorweddol y maent, lle mae’r seiclwr yn pwyso’n ôl mewn sedd a’r pedalau allan o’i flaen.[[rct,nat]] Dechreuasant gydag un o’u rhai eu hunain, y Sprint, ac erbyn iddynt orffen, ym marn New Atlas, roedd yn werth un ar ddeg gwaith cymaint â’r un yn y siop.[[nat]]",
    "Gadawsant y ffrâm a’r sedd fwy neu lai fel yr oeddent. Roedd popeth y tu ôl i’r sedd yn newydd, wedi’i bresyddu â llaw yn y gweithdy o ddur o safon awyrennau. Roedd dwy olwyn yn y blaen ac un y tu ôl, a theiars bron bum modfedd ar draws, rhag suddo. Leijerstam ei hun a roddodd bigau yn yr un ôl.[[rct,cuk]]",
    "Y gêrs oedd y rhan glyfar. Roedd yr isaf ryw hanner mor uchel â’r isaf ar feic mynydd, fel y gallai gadw’r pedalau i droi i fyny rhiw serth iawn a llwyth trwm ganddi.[[cuk,rct]] Roedd angen tair cadwyn beic mynydd, wedi’u cydio ben wrth ben, i fynd o’i gwmpas i gyd. Roedd brêc parcio hefyd, rhag i’r peth gael ei chwythu i ffwrdd yn y nos.[[rct]]",
    "Yna roedd yn rhaid iddi ei gwneud ei hun yn ddigon cryf i’w yrru. Bu’n hyfforddi yn Norwy a Gwlad yr Iâ yn ogystal â Siberia. Pedalodd am ddiwrnod mewn rhewgell ddiwydiannol, ar 20 gradd o dan y rhewbwynt. Ambell fore codai a seiclo am dair neu bedair awr heb ddim i’w fwyta na’i yfed.[[cuk,bkr]]",
    "Ac aeth i’r traeth. Ym Merthyr Mawr, wrth aber afon Ogwr, y mae’r twyn tywod uchaf yng Nghymru, ac yno y bu’n hyfforddi.[[bkr,vbr]] Mae tywod meddal yn debyg iawn i eira. Cyn iddi adael cafodd y Polar Cycle i ben un o’r twyni, a phedair stôn ar ddeg o bwysau wedi’u llwytho arno. Roedd yn dangos, meddai hi wrth BikeRadar, fod ei choesau’n cryfhau.[[bkr]]",
    "!! ml-dunes",
    "## I Lawr y Ffordd y Byddai’n ei Seiclo",
    "Nid hi oedd yr unig un. Yn 2012 roedd Eric Larsen, Americanwr a adwaenai’r iâ’n dda, wedi cychwyn ar feic ac wedi gorfod troi’n ôl, am ei fod yn mynd yn rhy araf i’r bwyd oedd ganddo.[[brn]] Roedd Helen Skelton o Blue Peter wedi teithio 466 milltir i’r Pegwn, yn rhannol ar feic ac yn rhannol ar sgïau a thu ôl i farcud.[[atr]] Nid oedd neb eto wedi seiclo’r holl ffordd i mewn o’r ymyl.[[atr]]",
    "Bellach roedd dau ddyn o’i blaen. Roedd gan Daniel Burton siop feiciau yn Utah. O Sbaen y deuai Juan Menéndez Granados. Roedd y ddau ar eu pennau eu hunain, ar feiciau â theiars tew, ac wedi cychwyn o Hercules Inlet, ar ochr arall i’r cyfandir, ar lwybr o ryw 700 milltir.[[gwb,ale,ksl]] Bu Burton wrthi ers 2 Rhagfyr.[[ksl]]",
    "Roedd Leijerstam wedi dewis ffordd arall, un fyrrach a llawer mwy serth.[[scp,nat]] Golygai hynny iddi weld pen y daith yn gyntaf. Gollyngodd awyren hi wrth Begwn y De ei hun, a’r uchder eisoes yn dweud arni. Yno’n disgwyl gyda dau dryc roedd dau ddyn o’r cwmni Arctic Trucks o Wlad yr Iâ, Emil Grímsson a Torfi Jóhannsson, a gyrasant hi am bedair awr ar bymtheg i lawr at Silff Iâ Ross, ar hyd y ffordd y byddai’n rhaid iddi ei seiclo’n ôl.[[atr]]",
    "Mae’n ffordd go iawn, o fath. Bob haf daw rhes o dractorau Americanaidd â thanwydd dros yr iâ i’r orsaf wrth y Pegwn, ac ânt i fyny drwy’r mynyddoedd dros Rewlif Leverett, a ddewiswyd am ei fod yn fach, heb lawer o agennau ynddo, ac nid yn rhy serth i dractor.[[ale,nas]] Mae’r tractorau’n gwasgu’r eira’n galed. Dyna pam yr oedd hi am ei gael.[[ale]]",
    "Codasant wersyll, a chysgodd hithau. Yna aeth i’r sedd, a throi’r pedalau.[[atr]]",
    "## Rhewlif Leverett",
    "Aeth yn hyfryd ar y dechrau. Roedd hi’n braf, a’r trac yn galed, ac i lawr ar y silff iâ roedd y tymheredd tua 15 gradd o dan y rhewbwynt, a oedd yn ddymunol iawn yn ei barn hi.[[atr,fmf]] Ei bwriad oedd ei wneud heb gymorth. Cadwai’r tryciau o fewn cyrraedd a thynnu lluniau, ond hi a gariai ei holl fwyd a’i phabell, ac roedd am gael llonydd.[[atr,gwr]]",
    "Yna daeth y mynyddoedd. Saif cadwyn y Mynyddoedd Trawsantarctig yn union ar draws y ffordd, ac i fynd drostynt roedd yn rhaid iddi ddringo bron 10,000 o droedfeddi mewn 56 milltir.[[cuk]] Roedd y gwynt wedi chwythu’r rhewlif bron yn foel, a chydiai’r pigau yn ei theiar yn yr iâ. Roedd ganddi 121 pwys o baciau ar y cefn. Mewn mannau roedd mor serth ag un mewn pedwar.[[cuk]]",
    "Ni ddisgynnodd oddi ar y treisicl i’w dynnu. Seiclodd bob modfedd, a lle’r âi’r pedalau’n sownd cydiai yn y teiars blaen a’u gwthio rownd â’i dwylo.[[ale,cuk,atr]] Ar brydiau ryw 220 llath yr awr oedd ei chyflymder. Ar un adeg cymerai’r olwynion ddeuddeg eiliad i droi unwaith.[[scp]] Unwaith bu’n rhaid iddi adael peth o’r llwyth, dringo ymlaen hebddo, a dod yn ôl i lawr i’w nôl.[[atr]]",
    "Roedd agennau yn yr iâ, a thrwy’r dydd deuai eirlithradau i lawr o’r mynyddoedd.[[scp]] Gyda’r nos, a hithau’n flinedig ac yn llwglyd, roedd yn rhaid codi’r babell mewn storm o wynt a choginio bwyd sych ar stof fach iawn.[[scp]] Trannoeth gwnâi’r cwbl eto. Roedd yn seiclo am hyd at ddwy awr ar bymtheg ar y tro ac yn cysgu am bedair neu bump.[[cuk]]",
    "Drwy’r un mynyddoedd y daethai’r Capten Scott, dros Rewlif Beardmore, a Roald Amundsen dros yr Axel Heiberg, y ddau o’r ochr hon i’r cyfandir.[[scp,cuk]] Roedd Cymro gyda Scott. Edgar Evans o Rosili ar Benrhyn Gŵyr oedd hwnnw, a safodd wrth y Pegwn ar 17 Ionawr 1912 ac a fu farw ar y ffordd yn ôl. O ddociau Caerdydd y cychwynnodd eu taith, ar y Terra Nova, ym mis Mehefin 1910, a gwŷr busnes y ddinas a gododd lawer o’r gefnogaeth iddi.[[cite:g08-dwb-edgar]]",
    "-> person-edgar-evans.html | Edgar Evans o Rosili, a aeth i’r Pegwn gyda Scott",
    "## Y Pumed Dydd",
    "Cyrhaeddodd y copa. Mae bron yn wastad wedyn, a dylasai fod yn haws.[[cuk]] Gwaeth ydoedd. Roedd eira rhydd yn gorwedd ar y trac, a rhaid i beiriant tair olwyn dorri tair rhych drwyddo. Arhosai dro ar ôl tro i ollwng aer o’r teiars neu ei roi’n ôl, â phwmp pitw bach. Roedd hi’n llawer oerach, islaw 40 gradd o dan y rhewbwynt yn y gwynt.[[atr,fmf]]",
    "Tuag allan o’r Pegwn y mae’r gwynt yn chwythu yn yr Antarctig, felly yn ei wyneb y mae i bawb sy’n mynd yno. Cafodd hithau ef am ddeng niwrnod, yn ysgafn ar rai ac yn gryf iawn ar y rhan fwyaf.[[fmf]] Gwnaeth yr uchder hi’n sâl. Ac roedd rhywbeth o’i le ar ei phen-glin de, a gafodd ei ysigo ar y ddringfa ac a oedd yn chwyddo.[[cuk,scp]]",
    "Roedd awyren i’w dal, ac roedd y ddau ddyn. Holai hi’r gyrwyr o hyd pa mor bell yr oedd y ddau wedi cyrraedd.[[scp,atr]] Ar y pumed dydd gwnaeth ei meddwl i fyny.[[gwr]] Pan ddeffrôdd Grímsson a Jóhannsson yn y bore roedd ei phabell i lawr a hithau wedi mynd. Roedd ei phaciau yno o hyd ar yr eira.[[atr]]",
    "Felly o’r diwrnod hwnnw ymlaen taith â chymorth oedd hi, a dywed y record hynny.[[gwr]] Y tryciau a gariai ei bwyd a’i gwersyll. Yn awr ac yn y man, a’i thraed yn oer iawn, âi i mewn i un ohonynt i’w cynhesu.[[atr]] Yna âi yn ei blaen eto, ar ei thair olwyn ei hun.[[ale,rcf]] Roedd mewn poen ond ni ddywedai fawr ddim am y peth, meddai’r gyrwyr wedyn, dim ond dal ati a dal ati.[[atr]]",
    "Ar y llwyfandir y cafodd ei Nadolig.[[scp]] Ar Ŵyl San Steffan, gyda’r hwyr yn ôl y clociau gartref, gwelodd y Pegwn, naw milltir i ffwrdd dros yr eira. Cymerodd y naw milltir hynny rhwng pedair a phum awr iddi.[[cuk]]",
    "!! ml-pole",
    "Ysgrifennodd, wedi iddi gael mynd drwodd, mai hi oedd y person cyntaf yn y byd i seiclo’r holl ffordd i Begwn y De. Roedd wedi pedalu pob metr. Aethant â hi o gwmpas yr orsaf a stampio’i phasbort.[[rcf]] Roedd wedi crio’n barod, ymhellach yn ôl, ac wedi dweud wrthi’i hun yn barod ei bod wedi llwyddo. Yr hyn a feddyliodd wedi cyrraedd oedd: dyma fi yma, beth nawr?[[cuk]]",
    "## Beth Yw’r Record",
    "Seiclodd tri pherson i Begwn y De yr haf hwnnw yn yr Antarctig, a gwnaeth pob un rywbeth na wnaed o’r blaen. Galwodd y cwmni sy’n cadw’r gwersyll wrth Union Glacier hi’n Flwyddyn y Beic.[[ale]]",
    "Maria Leijerstam oedd y gyntaf. Hi oedd y person cyntaf i seiclo i’r Pegwn o ymyl cyfandir yr Antarctig, ar dair olwyn, ar hyd y llwybr byr a serth, a thryciau wrth ei hochr a chymorth o’r pumed dydd.[[ale,gwr]]",
    "Cyrhaeddodd Juan Menéndez Granados dair wythnos yn ddiweddarach, ar 17 Ionawr 2014, wedi 46 diwrnod. Ni chymerasai na chymorth na nwyddau gan neb, ac roedd hynny’n gamp gyntaf hefyd. Pan oedd yr eira’n rhy feddal i’r beic gwisgai sgïau a’i dynnu y tu ôl iddo ar ei sled.[[gwb,ale]] Daeth Daniel Burton i mewn ar 21 Ionawr, wedi 51 diwrnod. Cafodd fwyd wedi’i ddwyn ato ar hyd y ffordd, a lle na allai seiclo gwthiai.[[gwb,ale]] Galwodd KSL, yn Utah, ef y fforiwr cyntaf i fynd yno ar gefn beic mewn gwirionedd.[[ksl]]",
    "Saith can milltir o eira rhydd oedd y llwybr hir, a chribau chwe throedfedd o uchder arno.[[gwb,ale]] Nid oedd neb wedi’i wastatáu iddynt. Dynion dewr iawn oeddent, ac nid yw’r un o’r tri yn tynnu dim oddi wrth y lleill. Ond un ohonynt a gyrhaeddodd gyntaf.",
    "Ei thaith hi hefyd oedd yr un gyflymaf a wnaethai neb o’r arfordir i’r Pegwn drwy nerth y corff yn unig.[[cuk,atr]] Nid oedd yr un sgïwr wedi’i gwneud mewn llai na 18 diwrnod.[[cuk]] Pan ysgrifennodd ICE am y peth ym mis Ionawr 2025, un mlynedd ar ddeg wedyn, roedd ei dwy record yn dal i sefyll.[[ice]]",
    "Bu’n dymor da i Gymru. Wyth diwrnod ar ei hôl, ar 4 Ionawr 2014, daeth Richard Parks at y Pegwn ar sgïau. Roedd wedi teithio 715 milltir mewn llai na deng niwrnod ar hugain, ac ef oedd y Cymro cyntaf i’w wneud ar ei ben ei hun a heb ddim cymorth o gwbl.[[als,alp]]",
    "## Ffordd Wahanol o Deithio",
    "Daeth adref i gael ei chroesawu gan y Prif Weinidog, David Cameron, a chan Alun Cairns, a fu wedyn yn Ysgrifennydd Gwladol Cymru.[[bok]] Roedd ITV wedi ffilmio’r daith ar gyfer rhaglen ddogfen.[[rcf,bkr]] Yn 2016, pan gafodd Cymru ei Blwyddyn Antur, roedd hi’n un o’r llysgenhadon.[[buz]]",
    "Yn 2017 y daeth ei llyfr allan. Cycling to the South Pole: A World First yw ei enw, a Syr Ranulph Fiennes a ysgrifennodd y rhagair.[[bok]] Mae pobl yn gofyn o hyd pam y gwnaeth hyn. Roedd eraill wedi cerdded a sgïo yno, meddai hi. Roedd am i’w thaith hi fod yn un glyfar, a dangos bod seiclo’n ffordd brofedig i berson groesi’r Antarctig drwy ei nerth ei hun.[[scp]]",
    "Mae’r cwmni yn Falmouth yn dal i wneud treisicl â theiars tew, ac mae miloedd o bobl yn eu reidio, ar draethau a llwybrau coedwig ac yn yr eira. At y pen-blwydd daethant ag un arbennig allan, a’i llofnod hi ar y bathodyn.[[ice]]",
    "Ac mae’r busnes y daeth adref o’i blegid yn dal i fynd. Y Burn Series yw enw’r rasys, ac maent i deuluoedd lawn cymaint ag i athletwyr: rhedeg, seiclo, cael hyd i’r ffordd, a mwd yn fwy na thebyg.[[buz,brs]] Ym mis Rhagfyr 2025 cynhaliwyd un ym Mharc Llantriddyd ym Mro Morgannwg, ychydig filltiroedd o’r Bont-faen.[[bur]]",
    "Dyma’r math o beth a welodd yn Seland Newydd yn 2010 a meddwl y dylai Cymru ei gael. Aethai yno am daith feic hir, a daeth yn ôl â dau gynllun. Cael pobl Cymru allan i’r awyr agored oedd un. Aeth y llall â hi i fyny rhewlif a’i dwylo ar yr olwynion, ac i mewn i Begwn y De am un o’r gloch y bore, ar y blaen i bawb.",
])

STORY = dict(id="maria-leijerstam-south-pole", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-cowbridge.html", "Cowbridge", "Y Bont-faen"), ("person-edgar-evans.html", "Edgar Evans", "Edgar Evans"), ("town-aberdare.html", "Aberdare", "Aberdâr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 27 December 2013 Maria Leijerstam, born in Aberdare and schooled in Cowbridge, rode a three-wheeled cycle in at the South Pole. How she crossed 396 miles of ice in under eleven days, ahead of two men who had started before her.",
  sumCy="Ar 27 Rhagfyr 2013 seiclodd Maria Leijerstam, a aned yn Aberdâr ac a fu yn yr ysgol yn y Bont-faen, i mewn i Begwn y De ar dair olwyn. Sut y croesodd 396 milltir o iâ mewn llai nag un diwrnod ar ddeg, o flaen dau ddyn a gychwynnodd o’i blaen.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"maria-leijerstam-south-pole": dict(cy_slug="maria-leijerstam-pegwn-y-de", picture="c:Amundsen-scott-south pole station 2007.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Guinness World Records", "First person to cycle to the South Pole", "Guinness World Records",
       "The record itself: dates, distance, time and day five.", "Y record ei hun: dyddiadau, pellter, amser a’r pumed dydd.", _GWR),
      (_O, "Guinness World Records", "Fastest bicycle ride to the South Pole (unassisted, unsupported)", "Guinness World Records",
       "The rides of Menéndez Granados and Burton.", "Teithiau Menéndez Granados a Burton.", _GWB),
      (_O, "Antarctic Logistics & Expeditions", "The Year of the Cycle", "28 January 2014",
       "All three expeditions side by side.", "Y tair taith ochr yn ochr.", _ALE),
      (_O, "Arctic Trucks", "‘Cycling to the South Pole – A world first record’ book", "Arctic Trucks, Iceland",
       "The drivers’ account.", "Hanes y gyrwyr.", _ATR),
      (_O, "Dan Joyce", "Maria Leijerstam’s Polar Cycle", "Cycle, the magazine of Cycling UK",
       "The training, the trike and the ride, in her own words.", "Yr hyfforddi, y treisicl a’r daith, yn ei geiriau ei hun.", _CUK),
      (_O, "Mat Brett", "Maria Leijerstam’s South Pole trike", "road.cc, 10 December 2013",
       "How the Polar Cycle was built.", "Sut y gwnaed y Polar Cycle.", _RCT),
      (_O, "Amanda Hunt", "Maria Leijerstam: Adventurer Interview", "Buzz",
       "Aberdare, Cowbridge and coming home.", "Aberdâr, y Bont-faen a dod adref.", _BUZ),
      (_O, "Maria Leijerstam", "New Zealand – Land of Inspiration", "press release, Scoop, 24 April 2018",
       "The idea, the climb and the plateau.", "Y syniad, y ddringfa a’r llwyfandir.", _SCP),
    ])}
