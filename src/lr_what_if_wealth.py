"""What If Wales Had Kept Its Wealth?, a ten-minute long read (story-what-if-wales-kept-its-wealth.html,
/en/long-reads/what-if-wales-kept-its-wealth, /cy/erthyglau/beth-petai-cymru-wedi-cadw-ei-chyfoeth). Written 14 December 2026
for Ifan's question: if Wales had been independent in the industrial age and kept the profits of its coal, iron, copper,
tinplate and slate, would it have been the richest country in the world?

Read for this page (no Wikipedia): Lord Aberconway, The Basic Industries of Great Britain (1927), ch. XVII, the South Wales
and Monmouthshire coalfield (Grace's Guide transcription: 1913 output 56,830,072 tons; large steam coal 12s a ton at the pit
before the war; Cardiff about a quarter of UK exports; 1925 output and exports); the Maddison Project Database 2020
(University of Groningen, mpd2020.xlsx, GDP per head in 2011 dollars and population, 1913 and 2018); Hansard: written answer
of 21 October 1912 (1911 census, Wales with Monmouthshire 2,420,921), 24 May 1901 (export coal duty of 1s a ton),
House of Lords 16 July 1919 (Sankey report: acquisition of royalties; south Wales 16 million tons in 1873, 56 million in
1913); People's Collection Wales, Penrhyn: Slate and Wealth (RCAHMW); Norsk Petroleum (78 per cent marginal tax; the fund
set up in 1990); NBIM (fund above 20,000 billion kroner in 2024). Older site sources reused by key: AGOR, Museum Wales,
Coflein, Cadw, GGAT, Grace's Guide, Heneb, People's Collection Wales, Visit Cardiff, Victorian Society, BBC.
House rules (EDITORIAL.md): proud; the middle way (true, exact, no doubt words); voice "I" with no feelings; a reasoned
"what if", sums shown; 'south Wales' lower case; miles; Cymraeg and the Cymry on the English side.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_ABER = "https://www.gracesguide.co.uk/The_Basic_Industries_of_Great_Britain_by_Aberconway:_Chapter_XVII"
_MPD = "https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2020"
_HAN = "https://api.parliament.uk/historic-hansard/"
_PEN = "https://peoplescollection.wales/node/378103"

_K = "lr-wiw-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_HBY = ("UK Parliament, Hansard", "Senedd y DU, Hansard")

CITES = dict([
    _src("aber", "Aberconway, The Basic Industries of Great Britain, ch. XVII", "Aberconway, The Basic Industries of Great Britain, pen. XVII",
         "The Basic Industries of Great Britain, chapter XVII: the South Wales and Monmouthshire coalfield",
         "Lord Aberconway, London: Ernest Benn, 1927 (transcribed by Grace’s Guide; in my own words)",
         "Arglwydd Aberconway, Llundain: Ernest Benn, 1927 (trawsgrifiad Grace’s Guide; yn fy ngeiriau fy hun)",
         "Output of the coalfield in 1913: 56,830,072 tons (51,996,913 bituminous, 4,833,159 anthracite); 50,176,066 tons in 1925; before the war large steam coal fetched 12s a ton at the pit, against 9s or 9s 6d for the best Midland coal; over the last forty years the dead-weight of merchandise exported from Cardiff was about one-fourth of the exports of the whole United Kingdom, the largest of any port in the world; in 1925 south Wales exported 22,686,691 tons, 44 per cent of the coal exported from the United Kingdom, France, Italy and Spain the largest buyers.",
         "Cynnyrch y maes glo yn 1913: 56,830,072 tunnell (51,996,913 o lo rhwym, 4,833,159 o lo carreg); 50,176,066 tunnell yn 1925; cyn y rhyfel câi glo ager mawr 12 swllt y dunnell ar ben y pwll, yn erbyn 9 swllt neu 9s 6c am lo gorau’r Canolbarth; dros y deugain mlynedd diwethaf roedd pwysau’r nwyddau a allforiwyd o Gaerdydd tua chwarter allforion y Deyrnas Unedig gyfan, y mwyaf o unrhyw borthladd yn y byd; yn 1925 allforiodd de Cymru 22,686,691 tunnell, 44 y cant o’r glo a allforiwyd o’r Deyrnas Unedig, a Ffrainc, yr Eidal a Sbaen y prynwyr mwyaf.",
         _ABER),
    _src("mpd", "Maddison Project Database 2020", "Cronfa Ddata Prosiect Maddison 2020",
         "Maddison Project Database, version 2020 (GDP per head in 2011 dollars, and population)",
         "Jutta Bolt and Jan Luiten van Zanden, Groningen Growth and Development Centre, University of Groningen",
         "Jutta Bolt a Jan Luiten van Zanden, Groningen Growth and Development Centre, Prifysgol Groningen",
         "GDP per head in 1913, in 2011 dollars: United States 10,108; Australia 8,220; United Kingdom 8,212; New Zealand 8,212; Switzerland 8,172; Canada 7,088; Belgium 6,727; Netherlands 6,454; Denmark 6,236; Germany 5,815; France 5,555; Norway 4,415. Population in 1913: United States 97.6 million, Germany 65.1 million, United Kingdom 45.6 million, Norway 2.447 million. In 2018: Norway 84,580, United Kingdom 38,058.",
         "CMC y pen yn 1913, mewn doleri 2011: yr Unol Daleithiau 10,108; Awstralia 8,220; y Deyrnas Unedig 8,212; Seland Newydd 8,212; y Swistir 8,172; Canada 7,088; Gwlad Belg 6,727; yr Iseldiroedd 6,454; Denmarc 6,236; yr Almaen 5,815; Ffrainc 5,555; Norwy 4,415. Poblogaeth yn 1913: yr Unol Daleithiau 97.6 miliwn, yr Almaen 65.1 miliwn, y Deyrnas Unedig 45.6 miliwn, Norwy 2.447 miliwn. Yn 2018: Norwy 84,580, y Deyrnas Unedig 38,058.",
         _MPD),
    _src("pop", "Hansard, 21 October 1912", "Hansard, 21 Hydref 1912",
         "Population, United Kingdom (HC Deb 21 October 1912 vol 42 c1756W)", *_HBY,
         "The census of 1911: Wales, including Monmouthshire, 2,420,921.",
         "Cyfrifiad 1911: Cymru, gan gynnwys Sir Fynwy, 2,420,921.",
         _HAN + "written_answers/1912/oct/21/population-united-kingdom"),
    _src("duty", "Hansard, 16 May 1901", "Hansard, 16 Mai 1901",
         "Coal duty: incidence on different qualities of coal (HC Deb 16 May 1901 vol 94 c252)", *_HBY,
         "Alfred Davies asked about the effect of the tax of one shilling a ton on exported coal, whatever its value, on the cheaper coal of Llanelli; the Chancellor, Sir Michael Hicks Beach, would consider a scheme only if it did not destroy the yield of the duty.",
         "Holodd Alfred Davies am effaith y dreth o swllt y dunnell ar lo a allforid, beth bynnag ei werth, ar lo rhatach Llanelli; byddai’r Canghellor, Syr Michael Hicks Beach, yn ystyried cynllun dim ond os na fyddai’n difetha cynnyrch y doll.",
         _HAN + "commons/1901/may/16/coal-duty-incidence-on-different"),
    _src("lords19", "Hansard (Lords), 16 July 1919", "Hansard (Arglwyddi), 16 Gorffennaf 1919",
         "The coal industry (HL Deb 16 July 1919 vol 35 cc628–90)", "UK Parliament, Hansard, House of Lords", "Senedd y DU, Hansard, Tŷ’r Arglwyddi",
         "Earl Brassey: the Sankey Commission recommended ‘the immediate acquisition of royalties’, with fair compensation to the owners; the output of south Wales rose from 16,000,000 tons in 1873 to 56,000,000 in 1913.",
         "Iarll Brassey: argymhellodd Comisiwn Sankey brynu’r breindaliadau ar unwaith, gydag iawndal teg i’r perchnogion; cododd cynnyrch de Cymru o 16,000,000 tunnell yn 1873 i 56,000,000 yn 1913.",
         _HAN + "lords/1919/jul/16/the-coal-industry"),
    _src("pen", "People’s Collection Wales: Penrhyn, Slate and Wealth", "Casgliad y Werin: Penrhyn, Llechi a Chyfoeth",
         "Penrhyn: Slate and Wealth", "Royal Commission on the Ancient and Historical Monuments of Wales, on People’s Collection Wales",
         "Comisiwn Brenhinol Henebion Cymru, ar Gasgliad y Werin Cymru",
         "Penrhyn Castle built as an expression of the Pennant family’s wealth from slate and from their Jamaican estates; in 1899 the profits of the quarry were twice the value of the estate’s land rents; the Pennants the third biggest landowners in Wales; Penrhyn the largest slate workings in the world.",
         "Codwyd Castell Penrhyn i ddangos cyfoeth teulu Pennant o lechi ac o’u hystadau yn Jamaica; yn 1899 roedd elw’r chwarel ddwywaith gwerth rhenti tir yr ystad; y Pennantiaid oedd y trydydd tirfeddianwyr mwyaf yng Nghymru; Penrhyn yw’r gweithfeydd llechi mwyaf yn y byd.",
         _PEN),
    _src("nptax", "Norsk Petroleum: the petroleum tax", "Norsk Petroleum: treth petrolewm",
         "The petroleum tax", "Norwegian Ministry of Energy and Norwegian Offshore Directorate, Norsk Petroleum",
         "Gweinyddiaeth Ynni Norwy a Chyfarwyddiaeth Alltraeth Norwy, Norsk Petroleum",
         "Ordinary company tax of 22 per cent plus a special tax, for a combined marginal rate of 78 per cent, so that a large share of the value created goes to the state.",
         "Treth gorfforaeth arferol o 22 y cant ynghyd â threth arbennig, cyfradd ffiniol o 78 y cant i gyd, fel bod cyfran fawr o’r gwerth a grëir yn mynd i’r wladwriaeth.",
         "https://www.norskpetroleum.no/en/economy/petroleum-tax/"),
    _src("npfund", "Norsk Petroleum: the state’s revenues", "Norsk Petroleum: incwm y wladwriaeth",
         "The government’s revenues", "Norwegian Ministry of Energy and Norwegian Offshore Directorate, Norsk Petroleum",
         "Gweinyddiaeth Ynni Norwy a Chyfarwyddiaeth Alltraeth Norwy, Norsk Petroleum",
         "Production on the Norwegian continental shelf began in the early 1970s; the Government Pension Fund Global, first called the Government Petroleum Fund, was established in 1990.",
         "Dechreuodd cynhyrchu ar ysgafell gyfandirol Norwy ar ddechrau’r 1970au; sefydlwyd Cronfa Bensiwn Fyd-eang y Llywodraeth, a elwid gyntaf yn Gronfa Petrolewm y Llywodraeth, yn 1990.",
         "https://www.norskpetroleum.no/en/economy/governments-revenues/"),
    _src("nbim", "Norges Bank Investment Management", "Norges Bank Investment Management",
         "The fund’s value", "Norges Bank Investment Management", "Norges Bank Investment Management",
         "The value of the fund passed 20,000 billion kroner in 2024.",
         "Aeth gwerth y gronfa heibio i 20,000 biliwn coron yn 2024.",
         "https://www.nbim.no/"),
])

TITLE = "What If Wales Had Kept Its Wealth? Coal, Iron, Copper and Slate"
TITLE_CY = "Beth petai Cymru wedi cadw ei chyfoeth? Glo, haearn, copr, llechi"


def c(*k):
    return "[[cite:" + ",".join(x if "-" in x else _K + x for x in k) + "]]"


P_EN = [
    "In 1913 the coalfield of south Wales raised 56,830,072 tons of coal." + c("aber") + " Barry was the busiest coal port in the world that year, and Cardiff was not far behind." + c("g08-pcw-barrydocks", "museum-cardiff") + " In the north, Penrhyn and Dinorwig were the two greatest slate quarries on earth. A few generations earlier Merthyr Tydfil had held the largest ironworks in the world, and Swansea had smelted most of the copper of Britain. All of this came out of one small country of about two and a half million people.",
    "So the question is a fair one. If Wales had been a country of its own through the industrial age, and had kept the wealth of its coal, iron, copper, tinplate and slate, would it have been the richest country in the world? This long read sets out the figures, does the sums in the open, and compares Wales with Norway, the small northern country that did keep the wealth of its own ground.",
    "|| The question | If Wales had been independent in the industrial age and kept the wealth of its coal, iron, copper, tinplate and slate, how rich would it have been?",
    "|| The short answer | Very likely among the richest countries in the world for each person, perhaps at the very top in the boom years, though never the largest economy",
    "|| The people | 2,420,921 at the census of 1911, Monmouthshire included",
    "|| The coal | 56,830,072 tons raised in south Wales in 1913; Barry the busiest coal port in the world",
    "|| The country that did | Norway: almost exactly as many people as Wales in 1913, and now one of the richest countries on earth from its oil",
    "|| How we know | Recorded: the census, the coal returns, Hansard, Coflein, Museum Wales and the Maddison Project figures for the economies of the world",
    "## The Coal That Drove the World",
    "The coal of south Wales was not just plentiful. It was the best steam coal in the world. In 1840 the first cargo of Welsh coal sent abroad sailed from Cardiff to Nantes, and in 1851 a report for the Admiralty found that south Wales steam coal was the most suitable for the ships of the Royal Navy." + c("agor-coal") + " It burned hot and clean, with little smoke to give a warship away, and the navies and steamship lines of the world wanted it.",
    "The output grew at a speed that is hard to take in. South Wales raised about 16 million tons in 1873 and 56 million tons in 1913." + c("lords19") + " That year, the peak of the whole industry, some 232,800 men worked in the coalfield." + c("ic-agor-time") + " It was the best paid coal as well as the most wanted: before the First World War large steam coal fetched twelve shillings a ton at the pit, when the best coal of the English Midlands fetched nine shillings or nine and six." + c("aber"),
    "-> story-coal.html | Coal: the Fuel of an Empire, and Its Price",
    "The coal went down the valleys to the sea. In 1839 the second Marquess of Bute opened the West Bute Dock at Cardiff, and dock after dock followed." + c("g08-visitcardiff") + " Cardiff sent out about two million tons of coal in 1862 and 10.7 million tons in 1913, and before 1914 more cargo passed through Cardiff than through London or Liverpool." + c("museum-cardiff") + " Over some forty years Cardiff alone shipped about a quarter, by weight, of all the goods exported from the United Kingdom, more than any other port in the world." + c("aber") + " Barry, opened in 1889, outgrew even Cardiff, and in 1913 it sent out 11 million tons, more than any other port on earth." + c("g08-pcw-barrydocks"),
    "In the Coal Exchange in Mount Stuart Square the price of the world’s coal was set, and there, in 1904, the first cheque for a million pounds was signed." + c("vicsoc-exchange", "pcw-cheque") + " A cheque of that size, in a Welsh town, says plainly where the wealth of the coal trade was made.",
    "!! indu-coal-exchange",
    "## Iron for the Railways of the World",
    "Before coal was king, iron was. Merthyr Tydfil, with its coal, ironstone and limestone side by side, grew into the largest town in Wales between 1800 and 1860." + c("g09-mw-rhydycar") + " Cyfarthfa, founded in 1765, was the largest ironworks in the world by 1806." + c("tc10-heneb-cyfarthfa") + " Then its neighbour Dowlais overtook it. Rails for the Stockton and Darlington Railway were made at Dowlais in 1821, and in the nineteenth century it became the largest ironworks in the world." + c("g12-ggat-dowlais") + " In 1845 it had eighteen blast furnaces and 7,300 workers, and made close to 90,000 tons of iron a year." + c("graces-dowlais"),
    "Welsh iron ran under the trains of many lands. Every mile of rail laid from Merthyr, Dowlais, Blaenavon and Ebbw Vale was wealth taken from Welsh ground and made by Welsh hands, and in the age of the railway there was hardly a product the world wanted more.",
    "!! place-merthyr",
    "-> story-iron-and-tinplate.html | Iron and Tinplate",
    "## Copper, Tinplate and Slate",
    "In the west, Swansea became Copperopolis. In the nineteenth century it was the leading centre in the world for smelting copper ore, and it smelted about nine-tenths of all the copper of the United Kingdom." + c("swansea-copper", "ref-copperopolis") + " The Hafod works of the Vivian family, opened in 1810, was the largest copperworks in the world, and by 1886 Vivian and Sons employed 3,000 people." + c("g13-bbc-hafod2013", "vsb-hafod") + " Ore came in from Cornwall, Chile and Australia, and copper went out to sheathe the hulls of ships across the oceans." + c("vsb-hafod"),
    "!! place-hafod",
    "Around Llanelli and Swansea grew the tinplate works. In the early 1890s south Wales made more than 80 per cent of all the tinplate in the world, and the great buyer was the United States." + c("it-pcw-emigration") + " Every tin can on a shop shelf in America, for a while, was very likely Welsh.",
    "-> story-copperopolis.html | Copperopolis: Wealth, Smoke and the Wider World",
    "In the north the mountains of Gwynedd were made of slate, and the growing towns of the world needed roofs. In 1898 the Welsh slate trade reached its peak, with some 17,000 men making 485,000 tons of slate." + c("g12-mw-slate") + " Penrhyn quarry at Bethesda was the largest and most productive slate quarry in the world, and Dinorwig above Llanberis was second only to it." + c("g12-coflein-penrhyn", "g16-coflein-dinorwic") + " Their slates went by their own railways to the sea and on to the four corners of the world." + c("g12-coflein-penrhyn"),
    "-> story-slate-roofing-the-world.html | How Welsh Slate Roofed the World",
    "## Where the Money Went",
    "So the wealth was real, and it was made in Wales. Where did it go? Part of it stayed. The wages of the colliers, furnacemen, copper men and quarrymen were spent in Wales, and from those wages the people built chapels, schools, institutes and libraries of their own. But the larger share of the profit, the rent and the tax went somewhere else.",
    "Much of the land over the coal and the slate belonged to great estates, and the owner of the minerals took a royalty on every ton raised.  The royalties were so large a question that in 1919 the Sankey Commission on the coal industry recommended that the state should buy them out at once, with fair compensation to the owners." + c("lords19") + " The idea that the wealth under the ground should belong to the nation was not a dream; a royal commission put it before Parliament.",
    "The slate tells the same story. The Pennant family built Penrhyn Castle near Bangor as an expression of the wealth they drew from slate and from their estates in Jamaica, and they were the third biggest landowners in Wales. In 1899 the profits of the quarry alone were twice the value of all the land rents of the estate." + c("pen") + " Those profits went to the family, not to Bethesda.",
    "!! indu-penrhyn-quarry",
    "-> story-penrhyn-dispute.html | The Penrhyn Dispute",
    "Many of the great ironmasters came from outside. The Guests of Dowlais came from Broseley in Shropshire, though Josiah John Guest, who made Dowlais the largest ironworks in the world, was born at Dowlais itself." + c("g12-dwb-guest") + " Shares, dividends and the head offices of many companies sat in London and Bristol.",
    "The taxes went to London too. From April 1901 the government charged a duty of one shilling on every ton of coal sent abroad, whatever its value. Welsh members fought for the cheaper coal of Llanelli, which the flat tax hit hardest, and the Chancellor, Sir Michael Hicks Beach, would change it only so far as it did not harm what the duty brought in." + c("duty") + " The money raised from Welsh coal went into the Treasury of the whole kingdom.",
    "## Counting the Coal",
    "A plain sum shows the size of it. Say every ton raised in 1913 had fetched only ten shillings at the pit, less than the twelve shillings that large steam coal fetched before the war." + c("aber") + " Then the coal of that one year was worth about £28 million. The census of 1911 counted 2,420,921 people in Wales, Monmouthshire included." + c("pop") + " Shared among them, the year’s coal comes to nearly £12 for every man, woman and child in the country, from coal alone, before the iron, steel, tinplate, copper, slate, docks and ships are counted.",
    "That sum is the value of the coal, not the profit. A large part of it was already spent in Wales as wages. What a Welsh state could have kept, on top of the wages, was the part that left: the royalties, the dividends, the dues of the docks and the duty on exports. Even a modest share of that, raised year after year for a small population, is a great deal of money.",
    "!! place-blaenavon",
    "## How Rich Were the Richest Countries in 1913?",
    "Economic historians at the University of Groningen keep the Maddison Project figures, which estimate the income of each country for each person, in dollars of the same value, so that countries and centuries can be set side by side. For 1913 the table is led by the United States, at 10,108 dollars a head. Next come Australia at 8,220, the United Kingdom and New Zealand at 8,212 each, and Switzerland at 8,172. Canada stands at 7,088, Belgium at 6,727, Germany at 5,815, France at 5,555 and Norway at 4,415." + c("mpd"),
    "Wales was inside the United Kingdom, one of the three or four richest countries in the world for each person. Add to that the royalties, profits, dock dues and coal duty that left Wales, and spread them over 2.4 million people, and a free Wales of 1913 would very likely have stood at or near the head of that table, beside the United States.",
    "It could never have been the largest economy. The United States had 97.6 million people in 1913, Germany 65 million and the United Kingdom 45.6 million." + c("mpd") + " A nation of 2.4 million cannot match the total output of a continent. The question that matters is the one people feel in their own homes: how much wealth there is for each person. On that count, Wales had the ground beneath it to stand among the very first.",
    "## Norway: The Country That Kept Its Wealth",
    "There is a real country to compare. In 1913 Norway had 2,447,000 people, almost exactly as many as Wales. It was then a poor country by the standards of western Europe, with an income of 4,415 dollars a head, little more than half of Britain’s." + c("mpd"),
    "Then, from the early 1970s, Norway began to raise oil and gas from under the North Sea." + c("npfund") + " It did what Wales was never able to do. It taxed the companies hard, at a combined rate of 78 per cent on their oil profits, so that a large share of the value went to the state." + c("nptax") + " In 1990 it set up a fund, first called the Government Petroleum Fund, to keep that wealth for the future." + c("npfund") + " By 2024 the fund was worth more than 20,000 billion kroner." + c("nbim") + " In 2018 Norway’s income for each person stood at 84,580 dollars, more than twice the United Kingdom’s 38,058." + c("mpd"),
    "Norway shows that the wealth of a country does not come from the ground alone. It comes from who keeps it. Wales had the coal, and in its day Welsh coal mattered to the world as much as North Sea oil does now. What it did not have was a government of its own to tax it, keep it and save it.",
    "## What a Welsh State Could Have Done",
    "None of this needs any wild guess. Every tool a free Wales would have needed was already in use or already proposed in its own time. A royalty on every ton was already being paid; it only had to go to the nation rather than to an estate, as the Sankey Commission itself proposed in 1919." + c("lords19") + " A duty on exported coal was already being charged in 1901; it only had to go to a Welsh treasury." + c("duty") + " The docks, the Coal Exchange and the ships were already there in Cardiff, Barry, Newport and Swansea.",
    "A fund would have mattered most of all. The coalfield passed its peak in 1913, and by 1925 it was raising 50 million tons." + c("aber") + " The pits would not last for ever, and Norway’s answer, to save the wealth of the ground while it flows, would have carried the wealth of the coal into the years after the pits closed. The valleys that gave the most would have had a share of it waiting for them.",
    "## So, Would Wales Have Been the Richest Country in the World?",
    "In total wealth, no: the United States, Britain and Germany were far larger. For each person, very likely one of the richest, and in the great years of coal, perhaps the richest of all. Wales had the best steam coal in the world, the busiest coal port in the world, the largest ironworks, copperworks and slate quarries in the world, and most of the world’s tinplate, all in a country of fewer than two and a half million people. Norway, with the same number of people and far less to start with, shows what such a country can become when it keeps its own wealth.",
    "The coal, the iron, the copper and the slate were dug, smelted and split by the Cymry (the Welsh), and the work of their hands roofed the towns, drove the ships and laid the rails of the world. The wealth of that work was among the greatest any small nation has ever made. That is the plain answer to the question: Wales was rich enough to have been one of the richest countries on earth, and the proof is in the figures of its own industry.",
    "## Further Reading",
    "Lord Aberconway’s The Basic Industries of Great Britain (1927) gives the figures of the south Wales coalfield year by year, and Grace’s Guide prints the chapter online. The Maddison Project Database of the University of Groningen is free to download and gives the income of every country for each person since long before 1913. Hansard has the debates on the coal duty of 1901 and the Sankey report of 1919. Museum Wales, Coflein and People’s Collection Wales tell the stories of Cardiff, Dowlais, the Hafod and Penrhyn, and Norsk Petroleum explains how Norway taxes and saves its oil.",
]

P_CY = [
    "Yn 1913 cododd maes glo de Cymru 56,830,072 tunnell o lo." + c("aber") + " Y Barri oedd porthladd glo prysuraf y byd y flwyddyn honno, a Chaerdydd heb fod ymhell ar ei ôl." + c("g08-pcw-barrydocks", "museum-cardiff") + " Yn y gogledd, y Penrhyn a Dinorwig oedd y ddwy chwarel lechi fwyaf ar y ddaear. Ychydig genedlaethau ynghynt bu gan Ferthyr Tudful waith haearn mwyaf y byd, ac Abertawe a doddai’r rhan fwyaf o gopr Prydain. Daeth hyn oll o un wlad fach o ryw ddwy filiwn a hanner o bobl.",
    "Felly mae’r cwestiwn yn un teg. Petai Cymru wedi bod yn wlad ar ei phen ei hun drwy’r oes ddiwydiannol, ac wedi cadw cyfoeth ei glo, ei haearn, ei chopr, ei thunplat a’i llechi, ai hi fyddai gwlad gyfoethocaf y byd? Mae’r erthygl hon yn gosod y ffigurau allan, yn gwneud y symiau yn yr agored, ac yn cymharu Cymru â Norwy, y wlad fach ogleddol a gadwodd gyfoeth ei thir ei hun.",
    "|| Y cwestiwn | Petai Cymru’n annibynnol yn yr oes ddiwydiannol ac wedi cadw cyfoeth ei glo, ei haearn, ei chopr, ei thunplat a’i llechi, pa mor gyfoethog fyddai hi?",
    "|| Yr ateb byr | Yn bur debyg ymhlith gwledydd cyfoethocaf y byd i bob person, efallai ar y brig yn y blynyddoedd llewyrchus, er na fyddai byth yr economi fwyaf",
    "|| Y bobl | 2,420,921 yng nghyfrifiad 1911, gan gynnwys Sir Fynwy",
    "|| Y glo | 56,830,072 tunnell wedi’u codi yn ne Cymru yn 1913; y Barri yn borthladd glo prysuraf y byd",
    "|| Y wlad a’i cadwodd | Norwy: bron yn union cymaint o bobl â Chymru yn 1913, ac yn awr un o wledydd cyfoethocaf y ddaear o’i holew",
    "|| Sut y gwyddom | Wedi’i gofnodi: y cyfrifiad, ffigurau’r glo, Hansard, Coflein, Amgueddfa Cymru a ffigurau Prosiect Maddison am economïau’r byd",
    "## Y Glo a Yrrodd y Byd",
    "Nid helaeth yn unig oedd glo de Cymru. Hwn oedd glo ager gorau’r byd. Yn 1840 hwyliodd y llwyth cyntaf o lo Cymru i fynd dramor o Gaerdydd i Nantes, ac yn 1851 barnodd adroddiad i’r Morlys mai glo ager de Cymru oedd y mwyaf addas i longau’r Llynges Frenhinol." + c("agor-coal") + " Llosgai’n boeth ac yn lân, heb fawr o fwg i fradychu llong ryfel, ac roedd llyngesau a llongau ager y byd yn ei chwennych.",
    "Tyfodd y cynnyrch ar gyflymder sy’n anodd ei amgyffred. Cododd de Cymru tua 16 miliwn tunnell yn 1873 a 56 miliwn tunnell yn 1913." + c("lords19") + " Y flwyddyn honno, uchafbwynt y diwydiant i gyd, gweithiai rhyw 232,800 o ddynion yn y maes glo." + c("ic-agor-time") + " Hwn oedd y glo a dalai orau yn ogystal â’r mwyaf ei alw: cyn y Rhyfel Byd Cyntaf câi glo ager mawr ddeuddeg swllt y dunnell ar ben y pwll, pan gâi glo gorau Canolbarth Lloegr naw swllt neu naw a chwech." + c("aber"),
    "-> story-coal.html | Glo: tanwydd ymerodraeth, a’i bris",
    "Aeth y glo i lawr y cymoedd i’r môr. Yn 1839 agorodd ail Ardalydd Bute Doc Gorllewin Bute yng Nghaerdydd, a dilynodd doc ar ôl doc." + c("g08-visitcardiff") + " Anfonodd Caerdydd tua dwy filiwn tunnell o lo allan yn 1862 a 10.7 miliwn tunnell yn 1913, a chyn 1914 âi mwy o gargo drwy Gaerdydd na thrwy Lundain neu Lerpwl." + c("museum-cardiff") + " Dros ryw ddeugain mlynedd anfonodd Caerdydd ei hun tua chwarter, o ran pwysau, o’r holl nwyddau a allforiwyd o’r Deyrnas Unedig, mwy nag unrhyw borthladd arall yn y byd." + c("aber") + " Tyfodd y Barri, a agorwyd yn 1889, yn fwy na Chaerdydd hyd yn oed, ac yn 1913 anfonodd 11 miliwn tunnell allan, mwy nag unrhyw borthladd arall ar y ddaear." + c("g08-pcw-barrydocks"),
    "Yn y Gyfnewidfa Lo yn Sgwâr Mount Stuart y pennid pris glo’r byd, ac yno, yn 1904, y llofnodwyd y siec gyntaf am filiwn o bunnau." + c("vicsoc-exchange", "pcw-cheque") + " Mae siec o’r maint hwnnw, mewn tref yng Nghymru, yn dweud yn blaen ble y gwnaed cyfoeth y fasnach lo.",
    "!! indu-coal-exchange",
    "## Haearn i Reilffyrdd y Byd",
    "Cyn i’r glo fod yn frenin, yr haearn oedd. Tyfodd Merthyr Tudful, a’i glo, ei mwyn haearn a’i chalchfaen ochr yn ochr, yn dref fwyaf Cymru rhwng 1800 a 1860." + c("g09-mw-rhydycar") + " Erbyn 1806 Cyfarthfa, a sefydlwyd yn 1765, oedd gwaith haearn mwyaf y byd." + c("tc10-heneb-cyfarthfa") + " Yna aeth ei chymydog Dowlais heibio iddi. Gwnaed cledrau Rheilffordd Stockton a Darlington yn Nowlais yn 1821, ac yn y bedwaredd ganrif ar bymtheg daeth yn waith haearn mwyaf y byd." + c("g12-ggat-dowlais") + " Yn 1845 roedd ganddo ddeunaw ffwrnais chwyth a 7,300 o weithwyr, a gwnâi bron i 90,000 tunnell o haearn y flwyddyn." + c("graces-dowlais"),
    "Rhedai haearn Cymru dan drenau llawer gwlad. Roedd pob milltir o gledrau a osodwyd o Ferthyr, Dowlais, Blaenafon a Glynebwy yn gyfoeth a godwyd o dir Cymru ac a wnaed gan ddwylo Cymreig, ac yn oes y rheilffordd prin fod dim yr oedd y byd yn ei chwennych yn fwy.",
    "!! place-merthyr",
    "-> story-iron-and-tinplate.html | Haearn a thunplat",
    "## Copr, Tunplat a Llechi",
    "Yn y gorllewin, daeth Abertawe’n Copperopolis. Yn y bedwaredd ganrif ar bymtheg hi oedd prif ganolfan y byd am doddi mwyn copr, a thoddai tua naw rhan o bob deg o holl gopr y Deyrnas Unedig." + c("swansea-copper", "ref-copperopolis") + " Gwaith yr Hafod, eiddo teulu Vivian, a agorwyd yn 1810, oedd gwaith copr mwyaf y byd, ac erbyn 1886 cyflogai Vivian a’i Feibion 3,000 o bobl." + c("g13-bbc-hafod2013", "vsb-hafod") + " Deuai’r mwyn i mewn o Gernyw, Chile ac Awstralia, ac âi’r copr allan i orchuddio cyrff llongau ar draws y moroedd." + c("vsb-hafod"),
    "!! place-hafod",
    "O gwmpas Llanelli ac Abertawe tyfodd y gweithfeydd tunplat. Ar ddechrau’r 1890au gwnâi de Cymru fwy nag 80 y cant o holl dunplat y byd, a’r Unol Daleithiau oedd y prynwr mawr." + c("it-pcw-emigration") + " Am gyfnod, roedd pob tun ar silff siop yn America yn bur debyg o fod yn Gymreig.",
    "-> story-copperopolis.html | Copperopolis: cyfoeth, mwg a’r byd ehangach",
    "Yn y gogledd roedd mynyddoedd Gwynedd wedi’u gwneud o lechfaen, ac roedd ar drefi cynyddol y byd angen toeau. Yn 1898 cyrhaeddodd masnach lechi Cymru ei huchafbwynt, gyda rhyw 17,000 o ddynion yn gwneud 485,000 tunnell o lechi." + c("g12-mw-slate") + " Chwarel y Penrhyn ym Methesda oedd chwarel lechi fwyaf a mwyaf cynhyrchiol y byd, a Dinorwig uwchben Llanberis yn ail iddi’n unig." + c("g12-coflein-penrhyn", "g16-coflein-dinorwic") + " Âi eu llechi ar eu rheilffyrdd eu hunain i’r môr ac ymlaen i bedwar ban byd." + c("g12-coflein-penrhyn"),
    "-> story-slate-roofing-the-world.html | Sut y Toeodd Llechi Cymru’r Byd",
    "## I Ble yr Aeth yr Arian",
    "Felly roedd y cyfoeth yn real, ac fe’i gwnaed yng Nghymru. I ble’r aeth? Arhosodd rhan ohono. Gwariwyd cyflogau’r colierion, y ffwrneiswyr, y gweithwyr copr a’r chwarelwyr yng Nghymru, ac o’r cyflogau hynny cododd y bobl gapeli, ysgolion, neuaddau’r gweithwyr a llyfrgelloedd iddynt eu hunain. Ond âi’r rhan fwyaf o’r elw, y rhent a’r dreth i rywle arall.",
    "Roedd llawer o’r tir uwchben y glo a’r llechi yn perthyn i ystadau mawr, a chymerai perchennog y mwynau freindal ar bob tunnell a godid.  Roedd y breindaliadau’n gwestiwn mor fawr nes i Gomisiwn Sankey ar y diwydiant glo argymell yn 1919 y dylai’r wladwriaeth eu prynu ar unwaith, gydag iawndal teg i’r perchnogion." + c("lords19") + " Nid breuddwyd oedd y syniad y dylai’r cyfoeth dan y ddaear berthyn i’r genedl; rhoddodd comisiwn brenhinol ef gerbron y Senedd.",
    "Mae’r llechi’n adrodd yr un hanes. Cododd teulu Pennant Gastell Penrhyn ger Bangor i ddangos y cyfoeth a dynnent o lechi ac o’u hystadau yn Jamaica, a hwy oedd y trydydd tirfeddianwyr mwyaf yng Nghymru. Yn 1899 roedd elw’r chwarel yn unig ddwywaith gwerth holl renti tir yr ystad." + c("pen") + " I’r teulu yr âi’r elw hwnnw, nid i Fethesda.",
    "!! indu-penrhyn-quarry",
    "-> story-penrhyn-dispute.html | Anghydfod y Penrhyn",
    "Daeth llawer o’r meistri haearn mawr o’r tu allan. Daeth teulu Guest Dowlais o Broseley yn Swydd Amwythig, er mai yn Nowlais ei hun y ganed Josiah John Guest, a wnaeth Dowlais yn waith haearn mwyaf y byd." + c("g12-dwb-guest") + " Roedd cyfranddaliadau, difidendau a phencadlysoedd llawer o’r cwmnïau yn Llundain a Bryste.",
    "I Lundain yr âi’r trethi hefyd. O Ebrill 1901 codai’r llywodraeth doll o swllt ar bob tunnell o lo a anfonid dramor, beth bynnag ei werth. Ymladdodd aelodau Cymru dros lo rhatach Llanelli, a gâi’r ergyd galetaf gan y dreth unffurf, a dim ond i’r graddau na fyddai’n niweidio’r hyn a ddygai’r doll i mewn y newidiai’r Canghellor, Syr Michael Hicks Beach, hi." + c("duty") + " Aeth yr arian a godwyd o lo Cymru i Drysorlys y deyrnas gyfan.",
    "## Cyfrif y Glo",
    "Mae swm syml yn dangos ei faint. Dyweder mai dim ond deg swllt ar ben y pwll a gâi pob tunnell a godwyd yn 1913, llai na’r deuddeg swllt a gâi glo ager mawr cyn y rhyfel." + c("aber") + " Yna roedd glo’r un flwyddyn honno’n werth tua £28 miliwn. Cyfrifodd cyfrifiad 1911 2,420,921 o bobl yng Nghymru, gan gynnwys Sir Fynwy." + c("pop") + " O’i rannu rhyngddynt, daw glo’r flwyddyn i bron i £12 i bob dyn, menyw a phlentyn yn y wlad, o’r glo yn unig, cyn cyfrif yr haearn, y dur, y tunplat, y copr, y llechi, y dociau a’r llongau.",
    "Gwerth y glo yw’r swm hwnnw, nid yr elw. Roedd rhan fawr ohono eisoes yn cael ei gwario yng Nghymru fel cyflogau. Yr hyn y gallai gwladwriaeth Gymreig fod wedi’i gadw, ar ben y cyflogau, oedd y rhan a adawai: y breindaliadau, y difidendau, tollau’r dociau a’r doll ar allforion. Mae hyd yn oed cyfran gymedrol o hynny, a godid flwyddyn ar ôl blwyddyn i boblogaeth fach, yn swm mawr iawn o arian.",
    "!! place-blaenavon",
    "## Pa Mor Gyfoethog Oedd Gwledydd Cyfoethocaf 1913?",
    "Mae haneswyr economaidd Prifysgol Groningen yn cadw ffigurau Prosiect Maddison, sy’n amcangyfrif incwm pob gwlad i bob person, mewn doleri o’r un gwerth, fel y gellir gosod gwledydd a chanrifoedd ochr yn ochr. Ar gyfer 1913 yr Unol Daleithiau sydd ar y blaen, ar 10,108 o ddoleri’r pen. Wedyn daw Awstralia ar 8,220, y Deyrnas Unedig a Seland Newydd ar 8,212 yr un, a’r Swistir ar 8,172. Mae Canada ar 7,088, Gwlad Belg ar 6,727, yr Almaen ar 5,815, Ffrainc ar 5,555 a Norwy ar 4,415." + c("mpd"),
    "Roedd Cymru y tu mewn i’r Deyrnas Unedig, un o’r tair neu bedair gwlad gyfoethocaf yn y byd i bob person. Ychwanegwch at hynny’r breindaliadau, yr elw, tollau’r dociau a’r doll lo a adawai Gymru, a’u taenu dros 2.4 miliwn o bobl, ac yn bur debyg y byddai Cymru rydd 1913 wedi sefyll ar frig y tabl hwnnw neu’n agos ato, ochr yn ochr â’r Unol Daleithiau.",
    "Ni allai byth fod wedi bod yr economi fwyaf. Roedd gan yr Unol Daleithiau 97.6 miliwn o bobl yn 1913, yr Almaen 65 miliwn a’r Deyrnas Unedig 45.6 miliwn." + c("mpd") + " Ni all cenedl o 2.4 miliwn gyfateb i gyfanswm cynnyrch cyfandir. Y cwestiwn sy’n cyfrif yw’r un y mae pobl yn ei deimlo yn eu cartrefi eu hunain: faint o gyfoeth sydd i bob person. Ar y cyfrif hwnnw, roedd gan Gymru’r tir oddi tani i sefyll ymhlith y cyntaf un.",
    "## Norwy: Y Wlad a Gadwodd Ei Chyfoeth",
    "Mae gwlad go iawn i’w chymharu. Yn 1913 roedd gan Norwy 2,447,000 o bobl, bron yn union cymaint â Chymru. Gwlad dlawd oedd hi bryd hynny o’i chymharu â gorllewin Ewrop, gydag incwm o 4,415 o ddoleri’r pen, fawr mwy na hanner incwm Prydain." + c("mpd"),
    "Yna, o ddechrau’r 1970au, dechreuodd Norwy godi olew a nwy o dan Fôr y Gogledd." + c("npfund") + " Gwnaeth yr hyn na allodd Cymru byth ei wneud. Trethodd y cwmnïau’n drwm, ar gyfradd o 78 y cant i gyd ar elw eu holew, fel yr âi cyfran fawr o’r gwerth i’r wladwriaeth." + c("nptax") + " Yn 1990 sefydlodd gronfa, a elwid gyntaf yn Gronfa Petrolewm y Llywodraeth, i gadw’r cyfoeth hwnnw at y dyfodol." + c("npfund") + " Erbyn 2024 roedd y gronfa’n werth mwy nag 20,000 biliwn coron." + c("nbim") + " Yn 2018 roedd incwm Norwy i bob person yn 84,580 o ddoleri, mwy na dwywaith 38,058 y Deyrnas Unedig." + c("mpd"),
    "Mae Norwy’n dangos nad o’r ddaear yn unig y daw cyfoeth gwlad. Daw o bwy sy’n ei gadw. Roedd gan Gymru’r glo, ac yn ei ddydd roedd glo Cymru’n cyfrif i’r byd gymaint ag y mae olew Môr y Gogledd heddiw. Yr hyn nad oedd ganddi oedd llywodraeth ei hun i’w drethu, ei gadw a’i gynilo.",
    "## Beth Allai Gwladwriaeth Gymreig Fod Wedi’i Wneud",
    "Nid oes angen dyfalu’n wyllt o gwbl. Roedd pob arf y byddai ei angen ar Gymru rydd eisoes ar waith neu eisoes wedi’i gynnig yn ei hoes ei hun. Roedd breindal ar bob tunnell eisoes yn cael ei dalu; dim ond mynd i’r genedl yn lle i ystad oedd raid iddo, fel y cynigiodd Comisiwn Sankey ei hun yn 1919." + c("lords19") + " Roedd toll ar lo a allforid eisoes yn cael ei chodi yn 1901; dim ond mynd i drysorlys Cymreig oedd raid iddi." + c("duty") + " Roedd y dociau, y Gyfnewidfa Lo a’r llongau eisoes yno yng Nghaerdydd, y Barri, Casnewydd ac Abertawe.",
    "Cronfa fyddai wedi cyfrif fwyaf oll. Aeth y maes glo heibio i’w uchafbwynt yn 1913, ac erbyn 1925 roedd yn codi 50 miliwn tunnell." + c("aber") + " Ni fyddai’r pyllau’n para am byth, a byddai ateb Norwy, cynilo cyfoeth y ddaear tra bo’n llifo, wedi cario cyfoeth y glo i’r blynyddoedd wedi i’r pyllau gau. Byddai gan y cymoedd a roddodd fwyaf gyfran ohono’n aros amdanynt.",
    "## Felly, Ai Cymru Fyddai Gwlad Gyfoethocaf y Byd?",
    "O ran cyfanswm cyfoeth, na: roedd yr Unol Daleithiau, Prydain a’r Almaen yn llawer mwy. I bob person, yn bur debyg un o’r cyfoethocaf, ac ym mlynyddoedd mawr y glo, efallai’r cyfoethocaf oll. Roedd gan Gymru lo ager gorau’r byd, porthladd glo prysuraf y byd, gweithfeydd haearn, gweithfeydd copr a chwareli llechi mwyaf y byd, a’r rhan fwyaf o dunplat y byd, a’r cwbl mewn gwlad o lai na dwy filiwn a hanner o bobl. Mae Norwy, gyda’r un nifer o bobl a llawer llai i ddechrau, yn dangos beth y gall gwlad o’r fath ddod yn pan fydd yn cadw ei chyfoeth ei hun.",
    "Y Cymry a gloddiodd y glo, a doddodd yr haearn a’r copr ac a holltodd y llechi, a gwaith eu dwylo a doodd drefi, a yrrodd longau ac a osododd gledrau’r byd. Roedd cyfoeth y gwaith hwnnw ymhlith y mwyaf a wnaeth unrhyw genedl fach erioed. Dyna’r ateb plaen i’r cwestiwn: roedd Cymru’n ddigon cyfoethog i fod yn un o wledydd cyfoethocaf y ddaear, ac mae’r prawf yn ffigurau ei diwydiant ei hun.",
    "## Darllen Pellach",
    "Mae The Basic Industries of Great Britain yr Arglwydd Aberconway (1927) yn rhoi ffigurau maes glo de Cymru flwyddyn wrth flwyddyn, ac mae Grace’s Guide yn argraffu’r bennod ar-lein. Mae Cronfa Ddata Prosiect Maddison Prifysgol Groningen am ddim i’w lawrlwytho ac yn rhoi incwm pob gwlad i bob person ers ymhell cyn 1913. Mae gan Hansard y dadleuon am y doll lo yn 1901 ac adroddiad Sankey yn 1919. Mae Amgueddfa Cymru, Coflein a Chasgliad y Werin Cymru yn adrodd hanes Caerdydd, Dowlais, yr Hafod a’r Penrhyn, ac mae Norsk Petroleum yn esbonio sut y mae Norwy’n trethu ac yn cynilo ei holew.",
]

STORY = dict(id="what-if-wales-kept-its-wealth", era="industrial", art="pit", mins=12, figs={},
  people=[],
  places=[],
  links=[("story-coal.html", "Coal: the Fuel of an Empire, and Its Price", "Glo: tanwydd ymerodraeth, a’i bris"),
         ("story-copperopolis.html", "Copperopolis: Wealth, Smoke and the Wider World", "Copperopolis: cyfoeth, mwg a’r byd ehangach"),
         ("story-slate-roofing-the-world.html", "How Welsh Slate Roofed the World", "Sut y Toeodd Llechi Cymru’r Byd"),
         ("story-iron-and-tinplate.html", "Iron and Tinplate", "Haearn a thunplat"),
         ("story-industry.html", "How Wales Moved the World", "Sut y symudodd Cymru’r byd"),
         ("story-penrhyn-dispute.html", "The Penrhyn Dispute", "Anghydfod y Penrhyn"),
         ("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful"),
         ("town-barry.html", "Barry", "Y Barri")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Would Wales have been the richest country in the world if it had been independent in the Industrial Revolution and kept the wealth of its coal, iron, copper, tinplate and slate? The figures for 1913, where the money went, the sums done in the open, and Norway, the country of the same size that kept its oil.",
  sumCy="Ai Cymru fyddai gwlad gyfoethocaf y byd petai’n annibynnol yn y Chwyldro Diwydiannol ac wedi cadw cyfoeth ei glo, ei haearn, ei chopr, ei thunplat a’i llechi? Ffigurau 1913, i ble’r aeth yr arian, y symiau yn yr agored, a Norwy, y wlad o’r un maint a gadwodd ei holew.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "what-if-wales-kept-its-wealth": dict(cy_slug="beth-petai-cymru-wedi-cadw-ei-chyfoeth", picture="g:indu-coal-exchange",
        related=["coal", "copperopolis", "slate-roofing-the-world"],
        subjects=["industry", "modern"], dwb=[],
        refs=[(_B, "Lord Aberconway", "The Basic Industries of Great Britain", "Ernest Benn, London, 1927",
               "The output, prices and exports of the south Wales coalfield, 1913 to 1925.",
               "Cynnyrch, prisiau ac allforion maes glo de Cymru, 1913 hyd 1925.", _ABER),
              (_W, "Jutta Bolt and Jan Luiten van Zanden", "Maddison Project Database 2020", "University of Groningen",
               "Income for each person and population, country by country, 1913 and 2018.",
               "Incwm i bob person a phoblogaeth, gwlad wrth wlad, 1913 a 2018.", _MPD),
              (_W, "Hansard", "The census of 1911 (1912), the export coal duty (1901) and the Sankey report (Lords, 1919)", "UK Parliament",
               "The population of Wales, the shilling a ton on exported coal, and the plan to buy out the royalties.",
               "Poblogaeth Cymru, y swllt y dunnell ar lo a allforid, a’r cynllun i brynu’r breindaliadau.", _HAN + "lords/1919/jul/16/the-coal-industry"),
              (_W, "People’s Collection Wales", "Penrhyn: Slate and Wealth", "Royal Commission on the Ancient and Historical Monuments of Wales",
               "The Pennants’ wealth and the profits of Penrhyn quarry in 1899.",
               "Cyfoeth y Pennantiaid ac elw chwarel y Penrhyn yn 1899.", _PEN),
              (_W, "Amgueddfa Cymru – Museum Wales", "Cardiff: Coal and Shipping Metropolis of the World", "online",
               "Cardiff’s coal exports, 1862 and 1913.", "Allforion glo Caerdydd, 1862 a 1913.",
               "https://museum.wales/articles/1034/Cardiff--Coal-and-Shipping-Metropolis-of-the-World"),
              (_W, "Norsk Petroleum", "The petroleum tax; the government’s revenues", "Norwegian Ministry of Energy",
               "How Norway taxes its oil and set up its fund in 1990.", "Sut y mae Norwy’n trethu ei holew ac y sefydlodd ei chronfa yn 1990.",
               "https://www.norskpetroleum.no/en/economy/petroleum-tax/")]),
}
