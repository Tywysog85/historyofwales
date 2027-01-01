"""Sir John Houghton of Dyserth, who measured the air from space and led the first three world reports on the climate: a long read
(story-john-houghton-dyserth.html, /en/long-reads/john-houghton-dyserth, /cy/erthyglau/john-houghton-diserth).

Read for this page (no Wikipedia): Fred Taylor’s obituaries in Nature Climate Change and Physics Today, 2020; the Japan Prize citation, 2006; the
Aberystwyth University fellowship speech, 2006; Bangor University, 2010 and 2020 (in Welsh); Cambrian News, 2022; dyserth.com; NASA on Nimbus 4 and its
radiometer; Mahony and Hulme, Minerva, 2016; Margaret Thatcher’s speech of 25 May 1990; Met Office on the storm of 1987; Bulletin of the Atomic
Scientists on Madrid; ENS on Shanghai, 2001; the Nobel Foundation; Houghton’s own Faraday Paper, his Guardian article of 2003 and his talk with Bill
Moyers, 2006; the Baptist Times; Red Cross Red Crescent Climate Centre; Royal Meteorological Society; Learned Society of Wales.
Refused, so left alone: the Royal Society memoir, Oxford alumni and Church Times obituaries, Institute of Physics, New York Times, ipcc.ch, Science Museum.
Born 30 December 1931 (Nature Climate Change; Japan Prize); Physics Today prints 20 December. Nimbus 7: 1978 (Physics Today), 1979 (Nature), so no year.
"""
from lrkit import SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("jhd-")
_NA = "https://www.nature.com/articles/s41558-020-0801-5"
_PT = "https://aip.brightspotcdn.com/PTO.v73.i8.56_1.online.pdf"
_JP = "https://www.japanprize.jp/en/prize_past_2006_prize01.html"
_AB = "https://www.aber.ac.uk/en/news/archive/2006/july/title-77588-en.html"
_BA = "https://bangor.ac.uk/newyddion/archif/enillydd-gwobr-nobel-yn-rhoi-darlith-gyhoeddus-2882"
_BB = "https://bangor.ac.uk/newyddion/archif/syr-john-houghton-43551"
_CN = "https://www.cambrian-news.co.uk/news/service-is-held-for-nobel-winner-sir-john-547980"
_DY = "https://dyserth.com/houghton.html"
_DW = "https://dyserth.com/dyserth%20waterfall.html"
_DQ = "https://dyserth.com/quarrying.html"
_NS = "https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1970-025A"
_NR = "https://nssdc.gsfc.nasa.gov/nmc/experiment/display.action?id=1970-025A-10"
_MH = "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5124040/"
_TH = "https://www.margaretthatcher.org/document/108102"
_ST = "https://www.metoffice.gov.uk/weather/learn-about/weather/case-studies/great-storm"
_MA = "https://thebulletin.org/2025/11/a-climate-scientist-reflects-on-30-years-fighting-the-forces-of-unreason/"
_SH = "https://www.scoop.co.nz/stories/WO0102/S00026/99-nations-accept-evidence-of-rapid-global-warming.htm"
_NP = "https://www.nobelprize.org/prizes/peace/2007/press-release/"
_NL = "https://www.nobelprize.org/prizes/peace/2007/ipcc/lecture/"
_FP = "https://www.faraday.cam.ac.uk/wp-content/uploads/resources/Faraday%20Papers/Faraday%20Paper%205%20Houghton_EN.pdf"
_GU = "https://www.theguardian.com/politics/2003/jul/28/environment.greenpolitics"
_MO = "https://billmoyers.com/?p=196000"
_BT = "https://baptist.org.uk/Articles/574356/Sir_John_Houghton.aspx"
_CC = "https://www.climatecentre.org/?p=579"
_RM = "https://www.rmets.org/news/our-thoughts-tribute-three-our-valued-members"
_LS = "https://www.learnedsociety.wales/sir-john-houghton/"
_BG = "https://www.faraday.cam.ac.uk/churches/church-resources/posts/a-god-big-enough"

FIGS = {
    "jhd-dyserth": fig("Dyserth - geograph.org.uk - 5767053.jpg", "Stephen McKay", SA2,
        "Dyserth, the village near Rhyl where John Houghton was born on 30 December 1931",
        "Diserth, y pentref ger y Rhyl lle ganed John Houghton ar 30 Rhagfyr 1931", 1280, 851),
    "jhd-rhyl": fig("Rhyl Clock Tower - geograph.org.uk - 4958739.jpg", "Jeff Buck", SA2,
        "The Clock Tower at Rhyl. He grew up in the town from the age of two, and went to its grammar school",
        "Tŵr y Cloc yn y Rhyl. Yn y dref hon y magwyd ef o’i ddwyflwydd oed, ac i’w hysgol ramadeg yr aeth", 1280, 853),
    "jhd-aberdyfi": fig("Aberdyfi 1.jpg", "Jrfw51", SA3,
        "Aberdyfi from across the river Dyfi. He moved here for good in 1995",
        "Aberdyfi o’r ochr draw i afon Dyfi. Symudodd yma i fyw yn 1995", 1280, 960),
}

CITES = dict([
    _src("na", "Nature Climate Change, 2020", "Nature Climate Change, 2020", "John T. Houghton", "Fred Taylor, Nature Climate Change, 2020", "Fred Taylor, Nature Climate Change, 2020",
         "His life, by the man who followed him at Oxford.", "Ei fywyd, gan y gŵr a’i dilynodd yn Rhydychen.", _NA),
    _src("pt", "Physics Today, 2020", "Physics Today, 2020", "John Theodore Houghton", "Fredric W. Taylor, Physics Today, August 2020", "Fredric W. Taylor, Physics Today, Awst 2020",
         "The aeroplane, the balloon and the satellites.", "Yr awyren, y balŵn a’r lloerennau.", _PT),
    _src("jp", "Japan Prize, 2006", "Gwobr Japan, 2006", "The 2006 Japan Prize: Sir John Houghton", "The Japan Prize Foundation", "Sefydliad Gwobr Japan",
         "His date of birth, his instruments and what they found.", "Ei ddyddiad geni, ei offer a’r hyn a ddarganfuwyd.", _JP),
    _src("ab", "Aberystwyth University, 2006", "Prifysgol Aberystwyth, 2006", "Sir John Houghton", "Aberystwyth University, 14 July 2006", "Prifysgol Aberystwyth, 14 Gorffennaf 2006",
         "The speech when he was made a Fellow.", "Yr araith pan wnaed ef yn Gymrawd.", _AB),
    _src("ba", "Bangor University, 2010", "Prifysgol Bangor, 2010", "Enillydd Gwobr Nobel yn rhoi Darlith Gyhoeddus", "Bangor University, 12 November 2010 (in Welsh)", "Prifysgol Bangor, 12 Tachwedd 2010",
         "His lecture, the minister’s question, and his chapel at Aberdyfi.", "Ei ddarlith, cwestiwn y gweinidog, a’i eglwys yn Aberdyfi.", _BA, lang="cy"),
    _src("bb", "Bangor University, 2020", "Prifysgol Bangor, 2020", "Syr John Houghton", "Bangor University, 27 April 2020 (in Welsh)", "Prifysgol Bangor, 27 Ebrill 2020",
         "His Honorary Fellowship of 2003.", "Ei Gymrodoriaeth er Anrhydedd yn 2003.", _BB, lang="cy"),
    _src("cn", "Cambrian News, 2022", "Cambrian News, 2022", "Service is held for Nobel winner, Sir John", "Cambrian News, 20 May 2022", "Cambrian News, 20 Mai 2022",
         "Lady Houghton on the house at Aberdyfi, and the service there.", "Y Fonesig Houghton am y tŷ yn Aberdyfi, a’r gwasanaeth yno.", _CN),
    _src("dy", "dyserth.com", "dyserth.com", "Sir John Houghton", "The Dyserth village website", "Gwefan pentref Diserth",
         "Born in the village, brought up in Rhyl, where his father taught.", "Ganed yn y pentref, magwyd yn y Rhyl, lle’r oedd ei dad yn athro.", _DY),
    _src("dw", "Dyserth waterfall", "Rhaeadr Diserth", "Dyserth: Waterfall", "The Dyserth village website", "Gwefan pentref Diserth",
         "The river, the spring and the fall.", "Yr afon, y ffynnon a’r rhaeadr.", _DW),
    _src("dq", "Dyserth quarry", "Chwarel Diserth", "Dyserth: Quarrying", "The Dyserth village website", "Gwefan pentref Diserth",
         "Lead, limestone and the railway.", "Plwm, calchfaen a’r rheilffordd.", _DQ),
    _src("ns", "NASA, Nimbus 4", "NASA, Nimbus 4", "Nimbus 4", "NASA Space Science Data Coordinated Archive", "NASA Space Science Data Coordinated Archive",
         "The satellite, its size and the day it was launched.", "Y lloeren, ei maint a dyddiad ei lansio.", _NS),
    _src("nr", "NASA, the radiometer", "NASA, y radiomedr", "Selective Chopper Radiometer (SCR)", "NASA Space Science Data Coordinated Archive", "NASA Space Science Data Coordinated Archive",
         "How it worked, with Houghton as principal investigator.", "Sut y gweithiai, a Houghton yn brif ymchwilydd.", _NR),
    _src("mh", "Mahony and Hulme, 2016", "Mahony a Hulme, 2016", "Modelling and the Nation: Institutionalising Climate Prediction in the UK, 1988–92", "Martin Mahony and Mike Hulme, Minerva, 2016", "Martin Mahony a Mike Hulme, Minerva, 2016",
         "How the Hadley Centre came to be, from the letters and from Houghton himself.", "Sut y daeth Canolfan Hadley i fod, o’r llythyrau a gan Houghton ei hun.", _MH),
    _src("th", "Margaret Thatcher, 25 May 1990", "Margaret Thatcher, 25 Mai 1990", "Speech opening Hadley Centre for Climate Prediction and Research", "Margaret Thatcher Foundation", "Sefydliad Margaret Thatcher",
         "What she said of the report and its chairman.", "Yr hyn a ddywedodd am yr adroddiad a’i gadeirydd.", _TH),
    _src("st", "Met Office, the storm of 1987", "Y Swyddfa Dywydd, storm 1987", "The Great Storm of 1987", "Met Office", "Y Swyddfa Dywydd",
         "The night, the forecasts and what was put right.", "Y noson, y rhagolygon a’r gwelliannau.", _ST),
    _src("ma", "Bulletin of the Atomic Scientists, 2025", "Bulletin of the Atomic Scientists, 2025", "A climate scientist reflects on 30 years fighting the ‘forces of unreason’", "Bulletin of the Atomic Scientists, November 2025", "Bulletin of the Atomic Scientists, Tachwedd 2025",
         "The twelve words agreed at Madrid in 1995.", "Y deuddeg gair y cytunwyd arnynt ym Madrid yn 1995.", _MA),
    _src("sh", "Environment News Service, 2001", "Environment News Service, 2001", "99 Nations accept Evidence of Rapid Global Warming", "Environment News Service, on Scoop, 2001", "Environment News Service, ar Scoop, 2001",
         "The third report, accepted at Shanghai.", "Y trydydd adroddiad, a dderbyniwyd yn Shanghai.", _SH),
    _src("np", "Nobel Peace Prize, 2007", "Gwobr Heddwch Nobel, 2007", "The Nobel Peace Prize 2007: press release", "The Norwegian Nobel Committee", "Pwyllgor Nobel Norwy",
         "Two equal parts: the panel, and Al Gore.", "Dwy ran gyfartal: y panel, ac Al Gore.", _NP),
    _src("nl", "Nobel Lecture, 2007", "Darlith Nobel, 2007", "Nobel Lecture by R. K. Pachauri, Chairman of the IPCC", "The Nobel Foundation, Oslo, 10 December 2007", "Sefydliad Nobel, Oslo, 10 Rhagfyr 2007",
         "The panel’s lecture, given by its chairman.", "Darlith y panel, gan ei gadeirydd.", _NL),
    _src("fp", "John Houghton, Faraday Paper 5", "John Houghton, Papur Faraday 5", "Why care for the Environment?", "Sir John Houghton, The Faraday Institute for Science and Religion", "Syr John Houghton, The Faraday Institute for Science and Religion",
         "His own words on not cheating on our children, with his posts and dates.", "Ei eiriau ei hun am beidio â thwyllo ein plant, gyda’i swyddi a’u dyddiadau.", _FP),
    _src("gu", "John Houghton, 2003", "John Houghton, 2003", "Global warming is now a weapon of mass destruction", "John Houghton, The Guardian, 28 July 2003", "John Houghton, The Guardian, 28 Gorffennaf 2003",
         "His plea to the world’s leaders.", "Ei apêl at arweinwyr y byd.", _GU),
    _src("mo", "Bill Moyers, 2006", "Bill Moyers, 2006", "Sir John Houghton and Bill Moyers talk about Faith and Reason", "Bill Moyers, recorded in New York, 2006", "Bill Moyers, a recordiwyd yn Efrog Newydd, 2006",
         "Houghton on satellites, the climate and God.", "Houghton am loerennau, yr hinsawdd a Duw.", _MO),
    _src("bt", "Baptist Times, 2020", "Baptist Times, 2020", "Sir John Houghton: 1931–2020", "Martin Hodson, The Baptist Times, 2020", "Martin Hodson, The Baptist Times, 2020",
         "The John Ray Initiative, and the work with the churches.", "Y John Ray Initiative, a’r gwaith gyda’r eglwysi.", _BT),
    _src("cc", "Red Cross Red Crescent Climate Centre", "Canolfan Hinsawdd y Groes Goch", "Sir John Houghton, climate scientist, 1931–2020", "Red Cross Red Crescent Climate Centre, 20 April 2020", "Canolfan Hinsawdd y Groes Goch a’r Cilgant Coch, 20 Ebrill 2020",
         "His words on the surfboard, and his family’s on the sea in Wales.", "Ei eiriau am y bwrdd syrffio, a rhai ei deulu am y môr yng Nghymru.", _CC),
    _src("rm", "Royal Meteorological Society, 2020", "Y Gymdeithas Feteorolegol Frenhinol, 2020", "In our thoughts: a tribute to three of our valued members", "Royal Meteorological Society, 20 April 2020", "Y Gymdeithas Feteorolegol Frenhinol, 20 Ebrill 2020",
         "The boy who wanted to be a scientist, the lecture of 1967 and the honours.", "Y bachgen a fynnai fod yn wyddonydd, darlith 1967 a’r anrhydeddau.", _RM),
    _src("ls", "Learned Society of Wales, 2020", "Cymdeithas Ddysgedig Cymru, 2020", "Sir John Houghton FLSW: In Memoriam", "The Learned Society of Wales, 20 April 2020", "Cymdeithas Ddysgedig Cymru, 20 Ebrill 2020",
         "A founding Fellow, from Dyserth.", "Un o’r Cymrodyr cyntaf, o Ddiserth.", _LS),
    _src("bg", "John Houghton, 1991", "John Houghton, 1991", "A God Big Enough", "Sir John Houghton, from Real Science, Real Faith, 1991, at The Faraday Institute", "Syr John Houghton, o Real Science, Real Faith, 1991, ar wefan The Faraday Institute",
         "A weather forecaster on praying for rain.", "Dyn y tywydd ar weddïo am law.", _BG),
])

TITLE = "John Houghton of Dyserth, Who Warned the World on Climate"
TITLE_CY = "John Houghton o Ddiserth, a rybuddiodd y byd am yr hinsawdd"

P_EN = _own([
    "On the morning of 25 May 1990 a Prime Minister stood up at Bracknell, in Berkshire, to praise a man from Dyserth. Three hundred of the world’s leading scientists had agreed on what was happening to the climate of the Earth, and he had been their chairman. ‘I congratulate you on getting three hundred distinguished scientists to agree on a single report’, said Margaret Thatcher; ‘you must be quite a chairman!’[[th]]",
    "His name was John Houghton. He had already found a way to take the temperature of the air from a satellite, and he was the head of the Meteorological Office. He went on to lead the work on two more great reports. He was born in a village near Rhyl, and when his work was done he came home to Wales to live by the sea.[[na,jp,cn]]",
    "|| Born | Dyserth, 30 December 1931",
    "|| School | Rhyl Grammar School, where his father taught",
    "|| Education | Jesus College, Oxford, from the age of sixteen; first-class degree in Physics, 1951",
    "|| In space | Instruments on the American satellites Nimbus 4, 5, 6 and 7",
    "|| Met Office | Head from 1983 to 1991; the Hadley Centre, 1990",
    "|| Climate panel | Led the science of the first three IPCC reports, 1988–2002",
    "|| Honours | Fellow of the Royal Society, 1972; knighted, 1991; Japan Prize, 2006",
    "|| Died | 15 April 2020, aged 88; buried at Aberdyfi",
    "## Dyserth and Rhyl",
    "John Theodore Houghton was born at Dyserth on 30 December 1931.[[na,jp]] It is a village of stone and water. The River Ffyddion, which is fed from a spring called Ffynnon Asa, drops some seventy feet over a waterfall there and goes on to join the Clwyd. Lead was dug from the hills before the Romans came. The great limestone quarry was at work until the early 1980s. The London and North Western Railway had laid a line up from the coast to fetch the stone away.[[dw,dq]]",
    "!! jhd-dyserth",
    "-> town-dyserth.html | Dyserth, the castle, the church and the village",
    "When he was two the family moved down to Rhyl, on the coast.[[dy]] It was a town that the sea had made. There had been only a few scattered houses until the 1820s, and then people began to come for the smooth sands, which stretch for miles.[[cite:g24-lewis-rhyl]] His father was a teacher at Rhyl Grammar School, and that is where the boy went.[[dy]] He always wanted to be a scientist, he said when he was an old man, and he was very interested in the natural world.[[rm]] When the results of the examinations came out he was rated the top student in the whole of Wales.[[na]]",
    "!! jhd-rhyl",
    "-> town-rhyl.html | Rhyl, the town on the smooth sands",
    "## Sixteen at Jesus College",
    "The marks won him the Meyricke Scholarship at Jesus College, Oxford. That was in 1948, and he was sixteen.[[na]] Hugh Price of Brecon had founded the college in 1571, and it owns the Red Book of Hergest, which is kept at the Bodleian Library.[[cite:g02-dwb-hughprice,bk3-evans-jesus]] Three years later he took his degree in physics, and nobody in his year did better.[[na,pt]]",
    "-> event-jesus-college-oxford.html | Jesus College, Oxford, the Welsh college",
    "Two of the men who lectured to him, Sydney Chapman and Gordon Dobson, had set him thinking about the air. So he stayed on, and joined a small group in the Clarendon Laboratory under Alan Brewer. They wanted to know how heat from the sun and heat from the ground go up and down through the atmosphere. He learned to measure it in a Mosquito, an aeroplane left over from the war, and it was noisy and uncomfortable. Then he did four years of the same work at the Royal Aircraft Establishment at Farnborough, and that counted as his military service.[[na,pt]]",
    "He came back to Oxford as a lecturer. In 1962 Brewer went to Canada, and Houghton was given charge of the group. He was thirty. One of the first things that he did was to change its name, from Meteorology to Atmospheric Physics.[[na]] The Russians had put up Sputnik in 1957, and there were computers now that were strong enough to work out the movements of the air. ‘It’s been like surfing’, he said long afterwards. ‘If you get on the wave at the right time, you come right into the shore.’[[cc]]",
    "## An Eye above the Earth",
    "An aeroplane can only measure the air that it is flying through. A satellite sees the whole Earth. But how can anyone take the temperature of the air from out in space? Houghton worked it out with Desmond Smith, whom he had known at Farnborough and who was now at the University of Reading.[[na]] There is carbon dioxide all through the air, and it gives out heat rays of its own. They would put a little carbon dioxide into a small cell inside the instrument, and use it as a filter. If they changed the pressure in the cell they could choose how deep into the air they were looking.[[pt,nr]] An American, Lewis Kaplan, came over to Oxford for a year, and he and Houghton showed how the readings could be turned into temperatures, layer upon layer.[[pt]]",
    "They called it the Selective Chopper Radiometer. They sent one up under a balloon first, to show the American space agency that a small British team could do such a thing, and then they asked NASA to carry it.[[na,pt]] Fred Taylor, who was a student in the group, went into Houghton’s tiny office and found him reading a telex message more than ten feet long. It had come from the Agency. There was a huge grin on his face.[[na]]",
    "Nimbus 4 went up from California on 8 April 1970. It was about twelve feet tall.[[ns]] The instrument from Oxford and Reading weighed only thirty-four pounds. It told the temperature of the air in six layers, one above another, from the ground or the tops of the clouds to a height of thirty-seven miles.[[nr]] A better one flew on Nimbus 5, and there were others on Nimbus 6 and Nimbus 7. With them the temperature of the air was measured to more than fifty miles up, and nobody had ever done that before.[[jp]] The last of them could find water vapour as well, and the oxides of nitrogen.[[pt]]",
    "Out of that work came maps of the whole atmosphere, in three dimensions. They helped to show that the ozone was being lost and that carbon dioxide was building up.[[ab]] He was elected to the Royal Society in 1972, and from 1976 he was Professor of Atmospheric Physics.[[rm,fp]] In 1967, before any of it had flown, he had given his first lecture on climate change, to the British Association. He spoke of the world growing warmer in time, perhaps by as much as one degree Celsius.[[rm]]",
    "## The Head of the Weather",
    "At the end of the 1970s he took leave from Oxford to be director of the government’s Appleton Laboratory. He drove on the joining of it with another, the Rutherford, to make one great centre for building instruments for space.[[na,pt]] Then in 1983 the Meteorological Office wanted a new head. ‘I must be mad’, he told Fred Taylor, and he took it.[[pt]] The Office had been run by a Welshman before. Graham Sutton of Cwmcarn was at the head of it when the first live forecast was given on television, and he had built its headquarters at Bracknell.[[cite:lr-gs-dwb,lr-gs-met,lr-gs-hom]]",
    "-> story-graham-sutton-weather.html | Graham Sutton of Cwmcarn, who ran the Met Office before him",
    "He had been there four years when, in the night of 15 October 1987, the worst storm for nearly three hundred years struck the south of England. Eighteen people were killed, and about fifteen million trees came down. The forecasters had said several days before that severe weather was coming. But as the time drew near the computers had put it farther out, over the sea to the south. No other weather office in Europe had done better. Afterwards more reports were gathered from ships and aeroplanes, buoys and satellites, and the computer models were improved.[[st]]",
    "## The Report of 1990",
    "In November 1988 the nations sent people to Geneva for the first meeting of a new body, the Intergovernmental Panel on Climate Change. It is known as the IPCC. Houghton went, and he agreed to be chairman of the working group on the science. Four days after the meeting he sent the government a plan for a national effort on climate change. Some people in his own Office thought that their business was tomorrow’s weather and nothing else. ‘We were getting on with it’, he said.[[mh]]",
    "He wanted a new centre at the Met Office to work out what the climate would do. It was to look a hundred years ahead, not a few days.[[mh,th]] They named it after George Hadley, a barrister in the 1730s who had explained the trade winds. The government agreed to pay for it, at £5.7 million a year to begin with.[[mh]] And at the same time he had the report to finish. It was the first full account for the whole world of what greenhouse gases were doing to the climate.[[rm]]",
    "Both of them were ready in the same week. He briefed the Prime Minister on what the scientists had found, and he helped with the speech that she gave at Bracknell on 25 May 1990, when she opened the Hadley Centre.[[mh]] The gases were increasing because of what people do, she said, and the Earth would grow warmer. The report was ‘an authoritative early warning system’.[[th]] Two years afterwards the nations signed the United Nations convention on climate change, and that report had laid the ground for it.[[rm]]",
    "He used to tell of a question that he was asked by one of the Cabinet ministers. When was all this going to happen? Houghton said that they could expect to see some serious effects in twenty or thirty years. Oh, said the minister, that was all right. He would be gone by then. But his children and his grandchildren would not be gone, Houghton said.[[ba]]",
    "## Every Word Agreed",
    "He led the work on the science for fourteen years, first as chairman and then as one of two, and he was lead editor of the Working Group I volumes in the assessments of 1990, 1995 and 2001.[[fp,cc]] It was hard work. More than a hundred national groups had to agree, and there were powerful lobbies that did not want them to. He hated the meetings, and sometimes he came home shattered, but he kept on.[[pt]]",
    "For three days in November 1995 they were at Madrid, over the second report. Late in the evening of the 29th the people from ninety-six countries agreed on twelve words. ‘The balance of evidence suggests a discernible human influence on global climate.’ The scientists of the world had never said that together before.[[ma]] In January 2001 they met at Shanghai for the third. There were ninety-nine governments, and they went through it line by line. It ran to over a thousand pages, with 123 lead authors. This time it said that there was new and stronger evidence, and that most of the warming of the last fifty years was the work of human beings.[[sh]]",
    "He could write for people who were not scientists too. His book Global Warming: The Complete Briefing went into five editions.[[cc,bt]] In 2003 he wrote in the Guardian that he had no hesitation in calling global warming a ‘weapon of mass destruction’. It ‘knows no boundaries’, he said. It might come as a heatwave in one place, and in another as a drought or a flood, and the poorer countries were hit the hardest.[[gu]]",
    "## Who Won the Nobel Prize",
    "The Nobel Peace Prize for 2007 was shared in two equal parts. One half went to Al Gore, who had been Vice-President of the United States. The other half went to the IPCC.[[np]] It was given to the panel as a whole and not to any one person in it. The Nobel Committee said why. For twenty years its reports had been making the thing plain, and thousands of scientists and officials from over a hundred countries had worked on them together.[[np]] The chairman of the panel at that time, Rajendra Pachauri, gave the lecture in the City Hall at Oslo on 10 December.[[nl]]",
    "John Houghton was one of the scientists who accepted the prize on behalf of the panel.[[pt]] He had been there at the beginning, and three of the four great reports that it had made by then had been done with him at the head of the science.[[cc,fp]] The year before, he had been given a prize that was his own. It was the Japan Prize, for his satellites and for his work with the panel, and the Emperor and Empress were there when he received it in Tokyo.[[jp,ab]]",
    "## The Weather and the Prayer",
    "He was born of Baptist parents, and he was a Christian all his life.[[mo,bt]] People who knew that he was the head of the Met Office used to ask him if there was any point in praying for rain. He told them that it was entirely sensible. He also told them that it made no difference to his work, and that he meant to make the very best forecasts that science could. He did not keep the two things in separate boxes. The laws of nature were the same in the farthest star as they were on Earth, he said, and the order in them was the order of God.[[bg]]",
    "So looking after the Earth was a duty. In 1997 he began to gather together scientists who were Christians, and out of that came the John Ray Initiative, which teaches about the environment. He was its first chairman and then its president.[[bt]] What did it mean to live in a way that could last? The simplest answer that he knew was ‘not cheating on our children’. And he added to it: not cheating on our neighbours, and not cheating on the rest of creation.[[fp]]",
    "When people said that he was wasting his time and that the world would never act, he had an answer for them. He was hopeful, he said. He had seen how the scientists of the world would work together, the tools to put it right were there already, and he believed that God was committed to what he had made.[[mo]] Fred Taylor asked him once if it did not make him despair. ‘Absolutely not’, he said. ‘It is a totally solvable problem.’[[na]]",
    "## Home by the Sea",
    "Late in 1989, in the thick of it all, he and his wife Sheila had bought a house at Aberdyfi. They restored it, and in 1995 they moved in for good. After the Met Office it had seemed natural to move back to Wales, she said.[[cn,ab]] He was an elder in the Presbyterian church there.[[ba]] Bangor University made him an Honorary Fellow in 2003, and Aberystwyth made him a Fellow in 2006, with the last words of the speech in Cymraeg (Welsh).[[bb,ab]] When the Learned Society of Wales was formed he was one of its founding Fellows.[[ls]] He went back to Bangor in November 2010, at the age of seventy-eight, to speak on God, science and global warming.[[ba]]",
    "!! jhd-aberdyfi",
    "-> town-aberdyfi.html | Aberdyfi, at the mouth of the Dyfi",
    "He had twenty-two years at Aberdyfi, and his last three just up the coast at Tywyn.[[cn]] He died on 15 April 2020, when he was eighty-eight, and he was buried at Aberdyfi.[[na,cn]] ‘The sea remained with him’, his granddaughter Hannah said.[[cc]] It was the spring of the pandemic, and only a few of the family could be there. So two years later, on 14 May 2022, his old students, the scientists and the neighbours came together for a service of thanks in Neuadd Dyfi. By then the panel’s newest report on the science had been dedicated to his memory.[[cn]]",
    "He was born near one shore of Wales and he lies beside another, and in between he had found a way to look at the whole Earth from above. He learned to measure the air that everyone breathes. Then he got the nations to sit down in one room and agree on what it was telling them. The report that a Prime Minister praised at Bracknell in 1990 was the first of a line, and they are still being written. The question that he had for the minister who would be gone by then is there to be answered still. What about the children?[[na,th,ba]]",
])

P_CY = _own([
    "Ar fore 25 Mai 1990 cododd Prif Weinidog ar ei thraed yn Bracknell, yn Berkshire, i ganmol dyn o Ddiserth. Roedd tri chant o wyddonwyr blaenllaw’r byd wedi cytuno ar yr hyn oedd yn digwydd i hinsawdd y Ddaear, ac ef oedd eu cadeirydd. Llongyfarchodd Margaret Thatcher ef ar gael tri chant o wyddonwyr nodedig i gytuno ar un adroddiad. Rhaid ei fod yn dipyn o gadeirydd, meddai.[[th]]",
    "John Houghton oedd ei enw. Roedd eisoes wedi dod o hyd i ffordd o fesur tymheredd yr aer o loeren, ac ef oedd pennaeth y Swyddfa Dywydd. Aeth ymlaen i arwain y gwaith ar ddau adroddiad mawr arall. Ganed ef mewn pentref ger y Rhyl, a phan oedd ei waith ar ben daeth adref i Gymru i fyw wrth y môr.[[na,jp,cn]]",
    "|| Ganed | Diserth, 30 Rhagfyr 1931",
    "|| Ysgol | Ysgol Ramadeg y Rhyl, lle’r oedd ei dad yn athro",
    "|| Addysg | Coleg Iesu, Rhydychen, o un ar bymtheg oed; gradd dosbarth cyntaf mewn Ffiseg, 1951",
    "|| Yn y gofod | Offer ar y lloerennau Americanaidd Nimbus 4, 5, 6 a 7",
    "|| Y Swyddfa Dywydd | Pennaeth o 1983 hyd 1991; Canolfan Hadley, 1990",
    "|| Y panel hinsawdd | Arwain gwyddoniaeth tri adroddiad cyntaf yr IPCC, 1988–2002",
    "|| Anrhydeddau | Cymrawd o’r Gymdeithas Frenhinol, 1972; urddo’n farchog, 1991; Gwobr Japan, 2006",
    "|| Bu farw | 15 Ebrill 2020, yn 88 oed; claddwyd yn Aberdyfi",
    "## Diserth a’r Rhyl",
    "Ganed John Theodore Houghton yn Niserth ar 30 Rhagfyr 1931.[[na,jp]] Pentref o garreg a dŵr ydyw. Mae afon Ffyddion, sy’n cael dŵr o ffynnon o’r enw Ffynnon Asa, yn disgyn rhyw ddeg troedfedd a thrigain dros raeadr yno ac yn mynd ymlaen i ymuno ag afon Clwyd. Cloddid plwm o’r bryniau cyn i’r Rhufeiniaid ddod. Bu’r chwarel galchfaen fawr ar waith hyd ddechrau’r 1980au. Roedd cwmni rheilffordd y London and North Western wedi gosod lein i fyny o’r arfordir i gludo’r garreg ymaith.[[dw,dq]]",
    "!! jhd-dyserth",
    "-> town-dyserth.html | Diserth, y castell, yr eglwys a’r pentref",
    "Pan oedd yn ddwyflwydd symudodd y teulu i lawr i’r Rhyl, ar yr arfordir.[[dy]] Tref a wnaed gan y môr oedd hi. Dim ond ychydig o dai gwasgaredig oedd yno tan yr 1820au, ac yna dechreuodd pobl ddod am y traethau llyfn, sy’n ymestyn am filltiroedd.[[cite:g24-lewis-rhyl]] Athro yn Ysgol Ramadeg y Rhyl oedd ei dad, ac yno yr aeth y bachgen.[[dy]] Gwyddonydd y mynnai fod erioed, meddai pan oedd yn hen ŵr, ac roedd ganddo ddiddordeb mawr ym myd natur.[[rm]] Pan ddaeth canlyniadau’r arholiadau, ef a gyfrifid yn fyfyriwr gorau Cymru gyfan.[[na]]",
    "!! jhd-rhyl",
    "-> town-rhyl.html | Y Rhyl, y dref ar y traethau llyfn",
    "## Un ar bymtheg oed yng Ngholeg Iesu",
    "Enillodd y marciau iddo Ysgoloriaeth Meyricke yng Ngholeg Iesu, Rhydychen. Yn 1948 oedd hynny, ac un ar bymtheg oed oedd ef.[[na]] Hugh Price o Aberhonddu a sefydlodd y coleg yn 1571, ac mae Llyfr Coch Hergest yn eiddo i’r coleg. Yn Llyfrgell Bodley y cedwir y llawysgrif.[[cite:g02-dwb-hughprice,bk3-evans-jesus]] Dair blynedd wedyn cymerodd ei radd mewn ffiseg, ac ni wnaeth neb yn ei flwyddyn yn well.[[na,pt]]",
    "-> event-jesus-college-oxford.html | Coleg Iesu, Rhydychen, y coleg Cymreig",
    "Roedd dau o’r dynion a ddarlithiai iddo, Sydney Chapman a Gordon Dobson, wedi peri iddo feddwl am yr aer. Felly arhosodd yno, ac ymuno â grŵp bach yn Labordy Clarendon dan Alan Brewer. Eu nod oedd gwybod sut y mae gwres yr haul a gwres y ddaear yn mynd i fyny ac i lawr drwy’r atmosffer. Dysgodd ei fesur mewn Mosquito, awyren dros ben o’r rhyfel, ac un swnllyd ac anghyfforddus oedd hi. Yna gwnaeth bedair blynedd o’r un gwaith yn y Sefydliad Awyrennau Brenhinol yn Farnborough, a chyfrifid hynny’n wasanaeth milwrol iddo.[[na,pt]]",
    "Daeth yn ôl i Rydychen yn ddarlithydd. Yn 1962 aeth Brewer i Ganada, a rhoddwyd y grŵp yng ngofal Houghton. Deg ar hugain oed oedd ef. Un o’r pethau cyntaf a wnaeth oedd newid yr enw, o Feteoroleg i Ffiseg yr Atmosffer.[[na]] Roedd y Rwsiaid wedi anfon Sputnik i fyny yn 1957, ac roedd cyfrifiaduron bellach yn ddigon cryf i weithio allan symudiadau’r aer. Bu fel syrffio, meddai ymhell wedyn. Os ewch ar y don ar yr adeg iawn, fe ddewch yr holl ffordd i’r lan.[[cc]]",
    "## Llygad uwchben y Ddaear",
    "Dim ond yr aer y mae’n hedfan drwyddo y gall awyren ei fesur. Mae lloeren yn gweld yr holl Ddaear. Ond sut y gall neb gymryd tymheredd yr aer o’r gofod? Gweithiodd Houghton y peth allan gyda Desmond Smith, yr oedd wedi’i adnabod yn Farnborough ac a oedd bellach ym Mhrifysgol Reading.[[na]] Mae carbon deuocsid drwy’r aer i gyd, ac mae’n rhoi allan ei belydrau gwres ei hun. Rhoddent ychydig o garbon deuocsid mewn cell fach y tu mewn i’r offeryn, a’i ddefnyddio’n hidlydd. O newid y pwysedd yn y gell gallent ddewis pa mor ddwfn i’r aer yr oeddent yn edrych.[[pt,nr]] Daeth Americanwr, Lewis Kaplan, draw i Rydychen am flwyddyn, a dangosodd ef a Houghton sut y gellid troi’r darlleniadau’n dymereddau, haen ar haen.[[pt]]",
    "Y Selective Chopper Radiometer oedd eu henw arno. Anfonasant un i fyny dan falŵn yn gyntaf, i ddangos i asiantaeth ofod America y gallai tîm bach o Brydain wneud y fath beth, ac yna gofynasant i NASA ei gludo.[[na,pt]] Aeth Fred Taylor, a oedd yn fyfyriwr yn y grŵp, i mewn i swyddfa fechan Houghton a’i gael yn darllen neges telecs dros ddeg troedfedd o hyd. Oddi wrth yr asiantaeth y daethai. Roedd gwên fawr ar ei wyneb.[[na]]",
    "Aeth Nimbus 4 i fyny o Galiffornia ar 8 Ebrill 1970. Roedd tua deuddeg troedfedd o daldra.[[ns]] Pedwar pwys ar ddeg ar hugain yn unig oedd pwysau’r offeryn o Rydychen a Reading. Rhoddai dymheredd yr aer mewn chwe haen, y naill uwchben y llall, o’r ddaear neu o bennau’r cymylau hyd at uchder o 37 milltir.[[nr]] Hedfanodd un gwell ar Nimbus 5, ac roedd eraill ar Nimbus 6 a Nimbus 7. Â’r rhain mesurwyd tymheredd yr aer hyd dros hanner can milltir i fyny, ac nid oedd neb erioed wedi gwneud hynny o’r blaen.[[jp]] Gallai’r olaf ohonynt ganfod anwedd dŵr hefyd, ac ocsidau nitrogen.[[pt]]",
    "O’r gwaith hwnnw y daeth mapiau o’r atmosffer cyfan, mewn tri dimensiwn. Buont yn help i ddangos bod yr osôn yn cael ei golli a bod carbon deuocsid yn cynyddu.[[ab]] Etholwyd ef i’r Gymdeithas Frenhinol yn 1972, ac o 1976 ymlaen ef oedd Athro Ffiseg yr Atmosffer.[[rm,fp]] Yn 1967, cyn i ddim o hyn hedfan, roedd wedi rhoi ei ddarlith gyntaf ar newid hinsawdd, i’r Gymdeithas Brydeinig. Soniodd am y byd yn cynhesu ymhen amser, hyd at un radd Celsius efallai.[[rm]]",
    "## Pennaeth y Tywydd",
    "Ddiwedd yr 1970au cymerodd seibiant o Rydychen i fod yn gyfarwyddwr Labordy Appleton, un o labordai’r llywodraeth. Gyrrodd y gwaith o’i uno ag un arall, y Rutherford, i wneud un ganolfan fawr i godi offer ar gyfer y gofod.[[na,pt]] Yna yn 1983 roedd ar y Swyddfa Dywydd eisiau pennaeth newydd. Rhaid ei fod yn wallgof, meddai wrth Fred Taylor, a derbyniodd y swydd.[[pt]] Bu’r Swyddfa dan ofal Cymro o’r blaen. Graham Sutton o Gwmcarn oedd wrth y llyw pan roddwyd y rhagolwg byw cyntaf ar y teledu, ac ef a gododd ei phencadlys yn Bracknell.[[cite:lr-gs-dwb,lr-gs-met,lr-gs-hom]]",
    "-> story-graham-sutton-weather.html | Graham Sutton o Gwmcarn, a fu’n rhedeg y Swyddfa Dywydd o’i flaen",
    "Roedd wedi bod yno bedair blynedd pan drawyd, yn ystod noson 15 Hydref 1987, dde Lloegr gan y storm waethaf ers bron dri chan mlynedd. Lladdwyd deunaw o bobl, a syrthiodd tua phymtheg miliwn o goed. Roedd y rhagolygwyr wedi dweud rai dyddiau ynghynt fod tywydd garw ar ddod. Ond wrth i’r amser nesáu roedd y cyfrifiaduron wedi’i gosod ymhellach allan, dros y môr i’r de. Nid oedd yr un swyddfa dywydd arall yn Ewrop wedi gwneud yn well. Wedi hynny casglwyd rhagor o adroddiadau gan longau ac awyrennau, bwiau a lloerennau, a gwellwyd y modelau cyfrifiadurol.[[st]]",
    "## Adroddiad 1990",
    "Ym mis Tachwedd 1988 anfonodd y gwledydd bobl i Genefa i gyfarfod cyntaf corff newydd, y Panel Rhynglywodraethol ar Newid Hinsawdd. Fel yr IPCC yr adwaenir ef. Aeth Houghton yno, a chytunodd i fod yn gadeirydd y gweithgor ar y wyddoniaeth. Bedwar diwrnod ar ôl y cyfarfod anfonodd gynllun at y llywodraeth am ymdrech genedlaethol ar newid hinsawdd. Tywydd yfory a dim arall oedd eu busnes, ym marn rhai yn ei Swyddfa ei hun. Bwrw ymlaen â hi yr oeddent hwy, meddai yntau.[[mh]]",
    "Ei nod oedd cael canolfan newydd yn y Swyddfa Dywydd i weithio allan beth a wnâi’r hinsawdd. Can mlynedd ymlaen yr oedd i edrych, nid ychydig ddyddiau.[[mh,th]] Enwyd hi ar ôl George Hadley, bargyfreithiwr yn yr 1730au a oedd wedi esbonio’r gwyntoedd masnach. Cytunodd y llywodraeth i dalu amdani, £5.7 miliwn y flwyddyn i ddechrau.[[mh]] Ac ar yr un pryd roedd ganddo’r adroddiad i’w orffen. Hwnnw oedd y disgrifiad llawn cyntaf i’r byd cyfan o’r hyn yr oedd nwyon tŷ gwydr yn ei wneud i’r hinsawdd.[[rm]]",
    "Daeth y ddau’n barod yn yr un wythnos. Esboniodd i’r Prif Weinidog yr hyn a ganfu’r gwyddonwyr, a bu’n helpu gyda’r araith a roddodd hi yn Bracknell ar 25 Mai 1990, pan agorodd Ganolfan Hadley.[[mh]] Roedd y nwyon yn cynyddu oherwydd yr hyn a wna pobl, meddai, a byddai’r Ddaear yn cynhesu. Galwodd yr adroddiad yn system rhybudd cynnar ag awdurdod iddi.[[th]] Ddwy flynedd wedyn llofnododd y gwledydd gonfensiwn y Cenhedloedd Unedig ar newid hinsawdd, a’r adroddiad hwnnw oedd wedi paratoi’r tir ar ei gyfer.[[rm]]",
    "Byddai’n sôn am gwestiwn a ofynnwyd iddo gan un o weinidogion y Cabinet. Pryd y byddai hyn i gyd yn digwydd? Dywedodd Houghton y gallent ddisgwyl gweld rhai effeithiau difrifol ymhen ugain neu ddeng mlynedd ar hugain. ‘O’, meddai’r gweinidog, ‘mae hynny’n iawn, bydda i wedi mynd erbyn hynny.’ Ond ni fyddai ei blant a’i wyrion wedi mynd, meddai Houghton.[[ba]]",
    "## Cytuno ar bob gair",
    "Bu’n arwain y gwaith ar y wyddoniaeth am bedair blynedd ar ddeg, yn gadeirydd i ddechrau ac yna’n un o ddau, ac ef oedd prif olygydd cyfrolau Gweithgor I yn asesiadau 1990, 1995 a 2001.[[fp,cc]] Gwaith caled ydoedd. Roedd yn rhaid i dros gant o grwpiau cenedlaethol gytuno, ac roedd lobïau grymus a fynnai eu rhwystro. Roedd yn gas ganddo’r cyfarfodydd, ac weithiau dôi adref wedi llwyr ymlâdd, ond daliodd ati.[[pt]]",
    "Am dridiau ym mis Tachwedd 1995 buont ym Madrid, uwchben yr ail adroddiad. Yn hwyr yr hwyr ar y 29ain cytunodd pobl o 96 o wledydd ar ddeuddeg gair Saesneg. Roedd pwysau’r dystiolaeth, meddent, yn awgrymu bod dylanwad dynol i’w ganfod ar hinsawdd y byd. Nid oedd gwyddonwyr y byd erioed wedi dweud hynny gyda’i gilydd o’r blaen.[[ma]] Ym mis Ionawr 2001 daethant ynghyd yn Shanghai ar gyfer y trydydd. Roedd 99 o lywodraethau yno, ac aethant drwyddo linell wrth linell. Roedd yn fwy na mil o dudalennau, gyda 123 o brif awduron. Y tro hwn dywedai fod tystiolaeth newydd a chryfach, ac mai gwaith pobl oedd y rhan fwyaf o gynhesu’r hanner can mlynedd diwethaf.[[sh]]",
    "Gallai ysgrifennu ar gyfer pobl nad oeddent yn wyddonwyr hefyd. Aeth ei lyfr Global Warming: The Complete Briefing i bum argraffiad.[[cc,bt]] Yn 2003 ysgrifennodd yn y Guardian nad oedd yn petruso dim cyn galw cynhesu byd-eang yn arf dinistr torfol. Nid oedd ffiniau iddo, meddai. Gallai ddod yn don o wres mewn un lle, ac mewn lle arall yn sychder neu’n llifogydd, a’r gwledydd tlotaf a drewid galetaf.[[gu]]",
    "## Pwy enillodd Wobr Nobel",
    "Rhannwyd Gwobr Heddwch Nobel 2007 yn ddwy ran gyfartal. Aeth un hanner i Al Gore, a fu’n Is-lywydd yr Unol Daleithiau. Aeth yr hanner arall i’r IPCC.[[np]] I’r panel cyfan y rhoddwyd hi, ac nid i’r un person ynddo. Dywedodd y Pwyllgor Nobel pam. Ers ugain mlynedd bu ei adroddiadau’n gwneud y peth yn eglur, a bu miloedd o wyddonwyr a swyddogion o dros gant o wledydd yn cydweithio arnynt.[[np]] Cadeirydd y panel ar y pryd, Rajendra Pachauri, a draddododd y ddarlith yn Neuadd y Ddinas, Oslo, ar 10 Rhagfyr.[[nl]]",
    "Roedd John Houghton yn un o’r gwyddonwyr a dderbyniodd y wobr ar ran y panel.[[pt]] Bu yno o’r dechrau, ac roedd tri o’r pedwar adroddiad mawr a wnaethai erbyn hynny wedi’u llunio ac yntau’n arwain y wyddoniaeth.[[cc,fp]] Y flwyddyn cynt roedd wedi cael gwobr oedd yn eiddo iddo ef ei hun. Gwobr Japan oedd honno, am ei loerennau ac am ei waith gyda’r panel, ac roedd yr Ymerawdwr a’r Ymerodres yno pan dderbyniodd hi yn Tokyo.[[jp,ab]]",
    "## Y tywydd a’r weddi",
    "Bedyddwyr oedd ei rieni, a bu’n Gristion ar hyd ei oes.[[mo,bt]] Gofynnai pobl a wyddai mai ef oedd pennaeth y Swyddfa Dywydd iddo a oedd unrhyw ddiben gweddïo am law. Dywedai wrthynt fod hynny’n gwbl synhwyrol. Dywedai wrthynt hefyd nad oedd yn newid dim ar ei waith, a’i fod am wneud y rhagolygon gorau oll y gallai gwyddoniaeth eu gwneud. Ni chadwai’r ddau beth mewn blychau ar wahân. Yr un oedd deddfau natur yn y seren bellaf ag ar y Ddaear, meddai, a threfn Duw oedd y drefn oedd ynddynt.[[bg]]",
    "Felly dyletswydd oedd gofalu am y Ddaear. Yn 1997 dechreuodd gasglu ynghyd wyddonwyr oedd yn Gristnogion, ac o hynny y daeth y John Ray Initiative, sy’n addysgu am yr amgylchedd. Ef oedd ei gadeirydd cyntaf ac yna ei lywydd.[[bt]] Beth oedd ystyr byw mewn ffordd a allai barhau? Yr ateb symlaf a wyddai oedd peidio â thwyllo ein plant. Ac ychwanegai ato: peidio â thwyllo ein cymdogion, a pheidio â thwyllo gweddill y greadigaeth.[[fp]]",
    "Pan ddywedai pobl ei fod yn gwastraffu’i amser ac na wnâi’r byd ddim byth, roedd ganddo ateb iddynt. Roedd yn obeithiol, meddai. Roedd wedi gweld sut y gweithiai gwyddonwyr y byd gyda’i gilydd, roedd yr offer i unioni’r peth yno’n barod, a chredai fod Duw wedi ymrwymo i’r hyn a wnaeth.[[mo]] Gofynnodd Fred Taylor iddo unwaith onid oedd yn peri iddo anobeithio. Nac oedd o gwbl, meddai. Problem y gellid ei datrys yn llwyr oedd hi.[[na]]",
    "## Adref wrth y môr",
    "Yn niwedd 1989, yng nghanol y cwbl, roedd ef a’i wraig Sheila wedi prynu tŷ yn Aberdyfi. Adferasant ef, ac yn 1995 symudasant yno i fyw. Ar ôl y Swyddfa Dywydd ymddangosai’n naturiol symud yn ôl i Gymru, meddai hi.[[cn,ab]] Roedd yn henadur yn yr eglwys Bresbyteraidd yno.[[ba]] Gwnaeth Prifysgol Bangor ef yn Gymrawd er Anrhydedd yn 2003, a gwnaeth Aberystwyth ef yn Gymrawd yn 2006, a geiriau olaf yr araith yn Gymraeg.[[bb,ab]] Pan ffurfiwyd Cymdeithas Ddysgedig Cymru roedd yn un o’i Chymrodyr cyntaf.[[ls]] Aeth yn ôl i Fangor ym mis Tachwedd 2010, yn 78 oed, i siarad am Dduw, gwyddoniaeth a chynhesu byd-eang.[[ba]]",
    "!! jhd-aberdyfi",
    "-> town-aberdyfi.html | Aberdyfi, wrth aber afon Dyfi",
    "Cafodd ddwy flynedd ar hugain yn Aberdyfi, a’i dair olaf ychydig i fyny’r arfordir yn Nhywyn.[[cn]] Bu farw ar 15 Ebrill 2020, yn 88 oed, a chladdwyd ef yn Aberdyfi.[[na,cn]] Arhosodd y môr gydag ef, meddai ei wyres Hannah.[[cc]] Gwanwyn y pandemig oedd hi, ac ychydig o’r teulu’n unig a gâi fod yno. Felly ddwy flynedd wedyn, ar 14 Mai 2022, daeth ei hen fyfyrwyr a’r gwyddonwyr a’r cymdogion ynghyd i wasanaeth o ddiolch yn Neuadd Dyfi. Erbyn hynny roedd adroddiad diweddaraf y panel ar y wyddoniaeth wedi’i gyflwyno er cof amdano.[[cn]]",
    "Ger un o lannau Cymru y ganed ef a ger un arall y mae’n gorwedd, a rhwng y ddau roedd wedi dod o hyd i ffordd o edrych ar yr holl Ddaear oddi uchod. Dysgodd sut i fesur yr aer y mae pawb yn ei anadlu. Yna cafodd gan y gwledydd eistedd mewn un ystafell a chytuno ar yr hyn yr oedd yn ei ddweud wrthynt. Yr adroddiad y bu Prif Weinidog yn ei ganmol yn Bracknell yn 1990 oedd y cyntaf o res, ac maent yn dal i gael eu hysgrifennu. Mae’r cwestiwn oedd ganddo i’r gweinidog a fyddai wedi mynd erbyn hynny yn dal i ddisgwyl ateb. Beth am y plant?[[na,th,ba]]",
])

STORY = dict(id="john-houghton-dyserth", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("town-dyserth.html", "Dyserth", "Diserth"), ("event-jesus-college-oxford.html", "Jesus College, Oxford", "Coleg Iesu, Rhydychen"),
         ("story-graham-sutton-weather.html", "Graham Sutton of Cwmcarn", "Graham Sutton o Gwmcarn"), ("topic-science.html", "Science in Wales", "Gwyddoniaeth yng Nghymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="John Houghton was born at Dyserth in 1931. He learned to take the temperature of the air from space, ran the Met Office, and brought the scientists of the world to agree in the first three great reports on the climate. Then he came home to Aberdyfi.",
  sumCy="Yn Niserth yn 1931 y ganed John Houghton. Dysgodd fesur tymheredd yr aer o’r gofod, bu’n bennaeth y Swyddfa Dywydd, a chafodd gan wyddonwyr y byd gytuno yn y tri adroddiad mawr cyntaf ar yr hinsawdd. Yna daeth adref i Aberdyfi.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"john-houghton-dyserth": dict(cy_slug="john-houghton-diserth", picture="c:Dyserth - geograph.org.uk - 5767053.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Fred Taylor", "John T. Houghton", "Nature Climate Change, 2020",
       "His life, by one who worked with him from 1966. Free to read.", "Ei fywyd, gan un a fu’n gweithio gydag ef o 1966. Am ddim i’w ddarllen.", _NA),
      (_O, "Martin Mahony and Mike Hulme", "Modelling and the Nation: Institutionalising Climate Prediction in the UK, 1988–92", "Minerva, 2016",
       "How the Hadley Centre was made.", "Sut y crëwyd Canolfan Hadley.", _MH),
      (_W, "The Japan Prize Foundation", "The 2006 Japan Prize: Sir John Houghton", "Tokyo, 2006",
       "What his instruments did.", "Yr hyn a wnaeth ei offer.", _JP),
      (_W, "NASA", "Selective Chopper Radiometer (SCR), Nimbus 4", "NASA Space Science Data Coordinated Archive",
       "The instrument of 1970.", "Offeryn 1970.", _NR),
      (_O, "Sir John Houghton", "Why care for the Environment?", "Faraday Paper 5, The Faraday Institute for Science and Religion",
       "His own case, in four pages.", "Ei ddadl ei hun, mewn pedair tudalen.", _FP),
      (_W, "The Norwegian Nobel Committee", "The Nobel Peace Prize 2007", "Oslo, 2007",
       "Who won it, and why.", "Pwy a’i henillodd, a pham.", _NP),
      (_W, "Cambrian News", "Service is held for Nobel winner, Sir John", "20 May 2022",
       "Aberdyfi says its thanks.", "Aberdyfi’n dweud diolch.", _CN),
    ])}
