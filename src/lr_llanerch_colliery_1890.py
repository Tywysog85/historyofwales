"""The Llanerch Colliery explosion, Abersychan, 6 February 1890: a long read (story-llanerch-colliery-explosion-1890.html,
/en/long-reads/llanerch-colliery-explosion-1890, /cy/erthyglau/tanchwa-glofa-llanerch-1890).

Every source cited here was opened and read; no Wikipedia. The official report itself (J. S. Martin, H.M. Inspector) was not found openly: its words
are used only as D. M. D. Stuart printed them in 1895, and as they were quoted in Hansard. Refused and left alone: Welsh Newspapers Online, Papers Past,
Museum Wales, Coflein, the Open University theses, Welsh Coal Mines. NMRS did not answer.
176 killed: Hansard (29 July 1890), Stuart from the report, the window at Trevethin, and the list of names and ages on Out of the Blue Artifacts, which holds
176 names (the counts on this page, 41 under sixteen, youngest eleven, are my own from that list). The ballad’s 180 was printed before the end.
Time: about ten to nine (surgeon called to the pit at 8.55); the ballad says about half past eight.
Men below: 250, 290 and 300 are all printed; the page says nearly three hundred.
The Government’s counsel is Greene in the Cardiff Times and Green in Hansard. The manager is named for the rescue; Parliament’s remarks on "the manager" name nobody.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-lla-")

_H = "https://api.parliament.uk/historic-hansard/commons/"
_F11 = _H + "1890/feb/11/the-llanerch-colliery-accident"
_F13 = _H + "1890/feb/13/the-llanerch-colliery-explosion"
_M13 = _H + "1890/mar/13/the-mining-accidents-in-wales"
_J29 = _H + "1890/jul/29/the-llanerch-colliery-explosion"
_A12 = _H + "1890/aug/12/class-ii"
_F91 = _H + "1891/feb/17/the-llanerch-colliery-explosion"
_BLUE = "https://outoftheblueartifacts.com/llanerch-colliery/"
_PH = "http://pontypool2.blogspot.com/2015/01/the-llanerch-colliery-disaster-6.html"
_PF = "https://pontypool2.blogspot.com/2015/02"
_BAL = "https://archive.org/details/wg35-2-4675"
_STU = "https://archive.org/details/originandration01stuagoog"
_NOD = "https://gracegritandgumption.wordpress.com/2017/02/06/the-llanerch-colliery-disaster/"
_CAD = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=14870"
_PCW = "https://peoplescollection.wales/collections/511113"

FIGS = {
    "lla-bigpit": fig("Big Pit, Blaenavon - geograph.org.uk - 2872479.jpg", "Chris Andrews", SA2,
        "The winding gear of Big Pit, Blaenavon. At Llanerch the blast threw part of the timber above the shaft down into it",
        "Gêr weindio’r Pwll Mawr, Blaenafon. Yn Llanerch taflodd y chwythiad ran o’r coed uwchben y siafft i lawr iddi", 1280, 958),
    "lla-pontypool": fig("Crane Street, Pontypool - geograph.org.uk - 357790.jpg", "Kev Griffin", SA2,
        "Crane Street, Pontypool. The inquest on the men of Llanerch sat at the Town Hall in Pontypool",
        "Stryd Crane, Pont-y-pŵl. Yn Neuadd y Dref ym Mhont-y-pŵl y cynhaliwyd y cwest ar ddynion Llanerch", 640, 480),
}

CITES = dict([
    _src("blue", "Out of the Blue Artifacts, Llanerch Colliery", "Out of the Blue Artifacts, Glofa Llanerch", "Llanerch Colliery", "Out of the Blue Artifacts, history of the collieries of the district", "Out of the Blue Artifacts, hanes glofeydd y cylch",
         "The colliery from the 1840s to its closing, the 176 names with their ages and homes, the inquest, the fund and the window.",
         "Y lofa o’r 1840au hyd ei chau, y 176 o enwau gyda’u hoed a’u cartrefi, y cwest, y gronfa a’r ffenestr.", _BLUE),
    _src("carol", "Pontypool History, the disaster", "Pontypool History, y drychineb", "The Llanerch Colliery Disaster, 6 February 1890", "Carol Ann Lewis, Pontypool History, 30 January 2015, from the Cardiff Times and the Weekly Mail of February 1890", "Carol Ann Lewis, Pontypool History, 30 Ionawr 2015, o’r Cardiff Times a’r Weekly Mail, Chwefror 1890",
         "The rescue hour by hour, the families, and Henry Hillier’s dream.", "Yr achub awr wrth awr, y teuluoedd, a breuddwyd Henry Hillier.", _PH),
    _src("cambrian", "The Cambrian, 14 February 1890", "The Cambrian, 14 Chwefror 1890", "Llanerch: the funerals", "The Cambrian, printed by Carol Ann Lewis, Pontypool History, February 2015", "The Cambrian, a argraffwyd gan Carol Ann Lewis, Pontypool History, Chwefror 2015",
         "The Monday of the funerals, and the choir at the head of them.", "Dydd Llun yr angladdau, a’r côr ar y blaen.", _PF),
    _src("mulligan", "Cardiff Times, 1 March 1890", "Cardiff Times, 1 Mawrth 1890", "Llanerch Colliery Inquest: Evidence of Dr Mulligan", "Cardiff Times, printed by Carol Ann Lewis, Pontypool History, February 2015", "Cardiff Times, a argraffwyd gan Carol Ann Lewis, Pontypool History, Chwefror 2015",
         "The colliery surgeon’s words to the coroner.", "Geiriau meddyg y lofa wrth y crwner.", _PF),
    _src("ballad", "Ballad sheet, 1890", "Taflen faled, 1890", "Tanchwa Ofnadwy yn Abersychan / Terrible Explosion at Abersychan", "Ballad sheet in Cymraeg and English, 1890, Internet Archive", "Taflen faled yn Gymraeg a Saesneg, 1890, Internet Archive",
         "The news and the verses, sold in both languages before the last of the dead were found.", "Y newyddion a’r penillion, a werthid yn y ddwy iaith cyn cael yr olaf o’r meirw.", _BAL),
    _src("stuart", "D. M. D. Stuart, 1895", "D. M. D. Stuart, 1895", "The Origin and Rationale of Colliery Explosions", "Donald M. D. Stuart, John Wright, Bristol, 1895, pages 93 to 94, 113 and 128 to 130", "Donald M. D. Stuart, John Wright, Bryste, 1895, tudalennau 93 i 94, 113 a 128 i 130",
         "Prints the words of the Inspector’s report on where and how the explosion began.", "Yn argraffu geiriau adroddiad yr Arolygydd ar ble a sut y dechreuodd y danchwa.", _STU),
    _src("noddfa", "Noddfa Baptist Church, Abersychan, 2017", "Eglwys y Bedyddwyr Noddfa, Abersychan, 2017", "The Llanerch colliery disaster", "Grace, Grit and Gumption, the minister of Noddfa, 6 February 2017", "Grace, Grit and Gumption, gweinidog Noddfa, 6 Chwefror 2017",
         "The warning of 1889, the reopening, and the service at the pit head.", "Rhybudd 1889, yr ailagor, a’r gwasanaeth ar ben y pwll.", _NOD),
    _src("cadw", "Cadw, British Ironworks", "Cadw, Gwaith Haearn y British", "Former British Ironworks Office and Foundry Quadrangle", "Cadw, listed building 14870", "Cadw, adeilad rhestredig 14870",
         "The ironworks at The British, 1827 to 1883.", "Y gwaith haearn yn The British, 1827 hyd 1883.", _CAD),
    _src("elevenfeb", "Hansard, 11 February 1890", "Hansard, 11 Chwefror 1890", "The Llanerch Colliery Accident", "House of Commons, vol 341 c42", "Tŷ’r Cyffredin, cyf. 341 c42",
         "Thomas Burt’s question, five days after.", "Cwestiwn Thomas Burt, bum niwrnod wedyn.", _F11),
    _src("thirteenfeb", "Hansard, 13 February 1890", "Hansard, 13 Chwefror 1890", "The Llanerch Colliery Explosion", "House of Commons, vol 341 cc197-8", "Tŷ’r Cyffredin, cyf. 341 cc197-8",
         "One boy still missing.", "Un bachgen ar goll o hyd.", _F13),
    _src("morfa", "Hansard, 13 March 1890", "Hansard, 13 Mawrth 1890", "The Mining Accidents in Wales", "House of Commons, vol 342 cc711-2", "Tŷ’r Cyffredin, cyf. 342 cc711-2",
         "Morfa, and the 87 men lost there.", "Morfa, a’r 87 a gollwyd yno.", _M13),
    _src("july", "Hansard, 29 July 1890", "Hansard, 29 Gorffennaf 1890", "The Llanerch Colliery Explosion", "House of Commons, vol 347 cc1172-3", "Tŷ’r Cyffredin, cyf. 347 cc1172-3",
         "The 176, and why nobody was prosecuted.", "Y 176, a pham na erlyniwyd neb.", _J29),
    _src("august", "Hansard, 12 August 1890", "Hansard, 12 Awst 1890", "Class II: Home Office vote", "House of Commons, debate on the inspection of mines", "Tŷ’r Cyffredin, dadl ar arolygu’r glofeydd",
         "Burt, Pickard and the Home Secretary on Llanerch and its lamps.", "Burt, Pickard a’r Ysgrifennydd Cartref ar Lanerch a’i lampau.", _A12),
    _src("notes", "Hansard, 17 February 1891", "Hansard, 17 Chwefror 1891", "The Llanerch Colliery Explosion", "House of Commons, vol 350 cc840-1", "Tŷ’r Cyffredin, cyf. 350 cc840-1",
         "Pickard asks once more for the evidence to be printed.", "Pickard yn gofyn unwaith eto am argraffu’r dystiolaeth.", _F91),
    _src("gwent", "People’s Collection Wales, Gwent FHS", "Casgliad y Werin Cymru, Gwent FHS", "Llanerch Colliery Explosion 1890", "Gwent Family History Society, People’s Collection Wales", "Cymdeithas Hanes Teuluoedd Gwent, Casgliad y Werin Cymru",
         "Photographs of the graves, and of a Bible given to one family.", "Lluniau o’r beddau, ac o Feibl a roddwyd i un teulu.", _PCW),
])

TITLE = "Llanerch, 1890: The Morning Abersychan Lost 176 Men and Boys"
TITLE_CY = "Llanerch, 1890: Y Bore y Collodd Abersychan 176 o’i Phobl"

P_EN = _own([
    "The surgeon of Llanerch Colliery was called to the pit at five to nine in the morning.[[mulligan]] The explosion had come only a few minutes before. People heard it for miles.[[carol]]",
    "It was Thursday 6 February 1890, on the mountain above Abersychan. Nearly three hundred men and boys had gone down to work.[[carol,ballad]] By the time the last of them was found the dead were 176.[[july,blue]] Forty-one of those were under sixteen.[[blue]]",
    "|| Date | Thursday 6 February 1890, about ten to nine in the morning",
    "|| Place | Llanerch Colliery, near Abersychan and Talywain, in Monmouthshire",
    "|| Lives lost | 176 men and boys",
    "|| Youngest | John Jones of Snatchwood, aged eleven",
    "|| Cause | Firedamp, lit by an open light",
    "|| Remembered | With a service in February, at the pit head",
    "## Cwm-nant-ddu",
    "The pit was older than its name. It was sunk in the 1840s, and for forty years people knew it as Cwm-nant-ddu.[[blue]] There were ironworks in the district too. The British Ironworks had six furnaces, and its buildings were on the grand scale, by the architect Decimus Burton. It shut in 1883.[[cadw]] But the name stayed on the houses, and some of the colliers of Llanerch gave their address as The British.[[blue]]",
    "On New Year’s Day 1887 the colliery was leased to Partridge, Jones and Company of Newport, and it was they who called it Llanerch.[[blue,ballad]] The coal was the Meadow Vein, seven feet six inches thick. There were two shafts, and it was a long walk from the one on the mountain to the one in the valley, about a mile.[[blue]]",
    "There was gas in the pit. An explosion on 25 May 1869 had killed seven men, and there had been smaller ones before and after that.[[blue]] In 1870 and 1871 the colliers heard noises underground that nobody could explain. They were so frightened that they would not go down. The company told them that it was only the rock settling, and then took a haulier to court for slamming a door, and dropped the case.[[blue]]",
    "## A Letter in December",
    "Gas gave another warning in the autumn of 1889. There was an explosion in October, with two casualties.[[noddfa]]",
    "There were locked safety lamps in some parts of Llanerch. In the rest the men did their work by naked lights, with the flame open to the air.[[blue]] If there was gas about, an open flame would set fire to it.[[stuart]]",
    "J. S. Martin was the Government’s Inspector of Mines for the district. On 6 December he advised the company to use safety lamps.[[august]] The managing director considered it. The mine was well ventilated, he said, and the open lights stayed.[[noddfa]]",
    "That was two months to the day before the explosion.",
    "## Seven O’Clock",
    "They came to work that Thursday from every village round about: from Abersychan and Talywain, from Garndiffaith and Pontnewynydd, from Cwmffrwdoer and the Tranch. Thirty-two of the men who died had their homes at Snatchwood.[[blue]] At seven they went down.[[carol]]",
    "Henry Hillier of Snatchwood, who was thirty-one, had slept badly. He dreamt that he was dead and was being carried to his grave, and that the people behind were singing a hymn. He woke his wife. It was only a dream, she told him, and he must be up in the morning. He went to sleep again and had the same dream, and this time he could say two verses of the hymn to her.[[carol]] She told a newspaper about it afterwards. They sang it at his funeral.[[carol]]",
    "Before the men began, the fireman had to go round the workings and look for gas. The fireman was Richard Ashman. By eight o’clock he had finished, and he said that all was well.[[carol]]",
    "## Ten to Nine",
    "The noise was like the firing of a cannon. A great body of black smoke came rushing out of the shaft.[[stuart]] The banksman, who worked at the top of it, was thrown into the air ‘like a stick’.[[carol]] The timbers over the shaft broke, and some of them fell down it, so that there was no way in by that road.[[blue]]",
    "!! lla-bigpit",
    "The women ran up the mountain with their children. One old lady stood on the bank waiting for news. She had left her husband in his bed, for he could not get out of it, and she had three sons in the pit.[[blue]] By night there were hundreds of people there, in the bitter cold, and they did not go home.[[carol]]",
    "Down below, the manager was still alive. Joseph Morgan had been in another part of the same seam. He felt a weight press into his ears, and then a wave of air. He and eleven others ran to the bottom of the shaft, where men were running wildly about. Morgan got them quiet, and got them to search. Those whom they found lying senseless they carried into better air. At last he was able to make a signal to the people on the top.[[carol]]",
    "He was brought up with the others, and he turned round and went down again with the rescuers.[[carol]]",
    "The rescuers had gone in by the other shaft. The roof was still falling. The first man they found was Owen Morgan, half-conscious and only slightly hurt, and by four in the afternoon a hundred and ten had come up alive, although some of those died later.[[carol]] Doctors had come, and ambulances from the other collieries.[[blue]] The lamps of the rescuers still burned, but the air had been poisoned. After-damp is what colliers call it.[[stuart,mulligan]]",
    "Then they came to Cook’s Slope, and found nobody living.[[carol]]",
    "## The Fan Engine House",
    "The dead were laid in the engine house of the fan.[[carol]] They came up a tramful at a time, for there were too many to be brought singly. By five the next morning there were a hundred, and by the Friday night there were 168.[[carol,blue]] Large fires had been lit, so that the men at the shaft could see to work.[[carol]]",
    "One man had been standing at the door for hours, and he kept asking the same thing. Had they found Sam yet? Each time they told him no. Then they called him in. He walked home afterwards in front of the stretcher, to show the bearers the way.[[carol]]",
    "Some families could not be sure, and would not say that a body was theirs.[[carol]] The rescuers brought up a boy of about fifteen who had been on his knees, with the palms of his hands together.[[carol]] They found fathers holding their sons.[[blue]] William Reed had stopped to put his coat on and look for his boy, and they were together. His widow had been married to a miner before that, and he had been killed too, at Abercarn.[[carol]]",
    "Nobody could say how many ought to be there. Some of the men worked for the company and some for contractors, and the contractors’ men were not in the company’s books. And since many had naked lights, the lamp room could not show who was missing.[[blue]] A week afterwards the Home Secretary told the House of Commons that one boy had still not been found.[[thirteenfeb]]",
    "## From One House",
    "The list of the 176 gives their ages, and the streets where they lived. John Jones of Snatchwood was eleven, and William Jones, of the same house, was fourteen. Six more were twelve years old. Seventy were under twenty.[[blue]]",
    "Spencer Brimble was seventeen, Oliver was fifteen and David was twelve, and they were from 16 Cross Street, Garndiffaith. From 11 Top Rank, Pentwyn, went John Wilcox, aged fifty-four, and Samuel and Charles, who were twenty-one and seventeen.[[blue]] The Bridges family of Snatchwood lost a father, three sons and a son-in-law. In River Row at Abersychan there were eighteen dead in thirteen houses.[[carol]]",
    "Five came from Pentwyn Farm: Thomas, George and William Ashman, and William Williams, and another William Williams, who was twelve.[[blue]] Richard Ashman, the fireman who had gone round the pit that morning, came out of it with only a few injuries. He had lost three sons, and his son-in-law, and his grandson.[[carol]]",
    "## Through the Deep Waters",
    "Sixty-five of them were buried on the Monday. It was a beautiful day.[[cambrian]] The coffins were carried down to Broad Street, opposite the police station in Abersychan, and a choir of more than a hundred went to the front, made up of all the choirs together. They walked slowly, and sang what the reporter of The Cambrian called ‘the well known Welsh hymn’. He gave its name in English, ‘In the deep and mighty waters’.[[cambrian]] Thousands of people had come to the valley that day.[[cambrian]]",
    "Other coffins joined them at points along the road. In the end the procession was three-quarters of a mile long, and there were at least fifty coffins in it, each with its own people walking behind.[[cambrian]]",
    "At Pontnewynydd the road divides. The choir went up with some to Noddfa, the Baptist chapel, where the service was partly in English and partly in Cymraeg, and thirteen were buried. The rest went to the old church at Trevethin, over Pontypool, and there thirty-three were laid in the ground. Seven were buried at Penygarn, and others at Ebenezer and Pisgah.[[cambrian]] An old man fell on his knees among the graves and died there.[[blue]]",
    "A ballad was already being sold. It had the news and the verses in Cymraeg, and then the news and the verses in English. ‘’Chydig oriau ’nôl fe’u gwelwyd / Yn llawn bywyd, cysur, hedd,’ it says: a few hours ago they were seen, full of life and comfort and peace.[[ballad]] The English half has the women: ‘To the pit in wildest terror / Wives and children ran with speed.’[[ballad]]",
    "## The Town Hall at Pontypool",
    "The inquest opened on the Saturday. It met again at the Town Hall in Pontypool on 25 February, and it did not finish until 26 March.[[blue]] The Home Secretary sent a barrister, Mr Greene, and two chief inspectors.[[elevenfeb,mulligan]]",
    "!! lla-pontypool",
    "Dr Mulligan of Abersychan had been the colliery’s surgeon for years. He had been at the top of the shaft on the day, and had seen most of the dead come up. He told the coroner that the greater number were killed by the burning and the shock. The bad air alone had killed about twenty-six.[[mulligan]]",
    "The witnesses agreed, nearly all of them, about the place. It was the Horse Windway of No. 4 Level. There was a hollow in the roof there with a little gas in it. Men were at work on some repairs, and they had a naked light.[[stuart]]",
    "Llanerch was not a dusty pit. Even the mines of the Rhondda that were watered to keep the dust down, wrote Martin in his report, were not to be compared with it for damp. But there was some dust in places, he said, and it must have played an important part in carrying the flame along.[[stuart]]",
    "The finding was that the men’s naked lights had caused it. Nobody in charge was held to blame, and nobody was fined.[[carol,noddfa]] By then the pit was at work again. It had opened on 19 February, thirteen days after the explosion.[[carol,noddfa]]",
    "## Questions in Parliament",
    "Two members of the House of Commons would not leave it there. One was Benjamin Pickard, a miner from Yorkshire, and he asked about Llanerch again and again.[[thirteenfeb,july,august]] Would the evidence be printed? Would the manager and the firemen be prosecuted?[[july]] The Home Secretary, Henry Matthews, said no. The barrister who went to the inquest did not think that there was enough evidence, and only a handful of members would want to read the papers.[[july]]",
    "The inquest had not even finished when there was another explosion, at Morfa Colliery near Port Talbot, and eighty-seven were dead there.[[morfa]] So in August the House talked about both. Pickard said that in Llanerch it was ‘the old story’, of gas that nobody had seen to. He had read Martin’s advice about the lamps in the Inspector’s own report. Martin was right, he said, but it should have been a demand.[[august]]",
    "The other was Thomas Burt, the member for Morpeth. He said that owners and managers were answerable for the safety of the men, and that if the men did not want safety lamps, that ought to make no difference.[[august]] Matthews answered for the Government. ‘I do not see that any foresight or inspection would have prevented the calamity,’ he said.[[august]]",
    "Pickard asked once more for the evidence, in February 1891. It was not printed.[[notes]]",
    "At Llanerch itself they had grown stricter. In September 1891 the men were searched as they worked, and four of them had pipes and matches on them. They were fined twenty shillings each. A few days afterwards it was found that a boy had opened his locked lamp, and he had to pay ten.[[blue]]",
    "## Five Shillings a Week",
    "Half of the dead had been married men. It was thought that there were 230 children without a father.[[blue]] The Queen sent her sympathy, and the Lord Mayor of London and the Mayor of Newport opened funds. The company gave £250, and so did J. C. Hanbury of Pontypool Park.[[blue]]",
    "There was help as well from the South Wales and Monmouthshire relief fund, which was run by a provident society. A widow had five shillings a week from it for as long as she did not marry again, and half a crown for every child under thirteen. The cost was put at £27,000.[[blue]]",
    "In November a window was unveiled in the church at Trevethin. It is in memory of 181 colliers. Five were killed in the Glyn Pits on 23 January 1890, and the others at Llanerch fourteen days later. It was the Pontypool Fire Brigade that put it up.[[blue]]",
    "The pit went on. In 1908 Joseph Morgan was its manager, with Blaenserchan as well, and ten years afterwards the two together had more than two thousand men. Llanerch closed soon after the mines were taken over by the nation in 1947.[[blue,noddfa]]",
    "The fund went on for longer. It was wound up in July 1956. There was one left on its books, Mrs Dinah Lewis, and the last of the money was used to buy her an annuity.[[blue]] Sixty-six years had gone by since the explosion.",
    "## Daffodils",
    "The little valley is green now. There is hardly anything to see at Llanerch but the foot of a girder which once held up the wheel over the shaft, and a small memorial.[[noddfa]] The graves are at Trevethin and Noddfa and in the other yards round about, and people have gone to photograph them and to write down what they say. One family has kept the Bible that was given to it in 1890.[[gwent]]",
    "In 2015, a hundred and twenty-five years after the explosion, people began to hold a service at the pit head in February. The minister of Noddfa prays with them, and the children of the district lay daffodils where the shaft was.[[noddfa]] John Jones was eleven. He went down there one Thursday at seven in the morning, with the other men and boys from Snatchwood.",
])

P_CY = _own([
    "Am bum munud i naw y bore y galwyd meddyg Glofa Llanerch at y pwll.[[mulligan]] Ychydig funudau’n unig oedd ers y danchwa. Clywodd pobl hi filltiroedd i ffwrdd.[[carol]]",
    "Dydd Iau 6 Chwefror 1890 oedd hi, ar y mynydd uwchlaw Abersychan. Roedd bron dri chant o ddynion a bechgyn wedi mynd i lawr i weithio.[[carol,ballad]] Erbyn cael yr olaf ohonynt roedd 176 yn farw.[[july,blue]] Roedd pedwar deg un o’r rheini dan un ar bymtheg oed.[[blue]]",
    "|| Dyddiad | Dydd Iau 6 Chwefror 1890, tua deng munud i naw y bore",
    "|| Lle | Glofa Llanerch, ger Abersychan a Thal-y-waun, yn Sir Fynwy",
    "|| Bywydau a gollwyd | 176 o ddynion a bechgyn",
    "|| Yr ieuengaf | John Jones o Snatchwood, un ar ddeg oed",
    "|| Achos | Llosgnwy, a daniwyd gan olau agored",
    "|| Y cofio | Gyda gwasanaeth ym mis Chwefror, ar ben y pwll",
    "## Cwm-nant-ddu",
    "Roedd y pwll yn hŷn na’i enw. Yn y 1840au y suddwyd ef, a Chwm-nant-ddu oedd enw pobl arno am ddeugain mlynedd.[[blue]] Roedd gweithiau haearn yn y cylch hefyd. Roedd chwe ffwrnais gan Waith Haearn y British, a’i adeiladau ar raddfa fawreddog, gan y pensaer Decimus Burton. Caeodd yn 1883.[[cadw]] Ond arhosodd yr enw ar y tai, a The British oedd cyfeiriad rhai o lowyr Llanerch.[[blue]]",
    "Ar Ddydd Calan 1887 cymerodd cwmni Partridge, Jones o Gasnewydd y lofa ar brydles, a hwy a’i galwodd yn Llanerch.[[blue,ballad]] Y Meadow Vein oedd y glo, yn saith troedfedd a chwe modfedd o drwch. Roedd dwy siafft, ac roedd yn dipyn o daith o’r un ar y mynydd i’r un yn y cwm, tua milltir.[[blue]]",
    "Roedd nwy yn y pwll. Lladdwyd saith o ddynion mewn tanchwa ar 25 Mai 1869, a bu rhai llai cyn hynny ac wedyn.[[blue]] Yn 1870 ac 1871 clywodd y glowyr synau dan ddaear na allai neb eu hesbonio. Roedd arnynt gymaint o ofn fel nad aent i lawr. Dywedodd y cwmni wrthynt mai’r graig yn setlo ydoedd, ac yna aeth â halwr i’r llys am gau drws yn glep, a thynnwyd yr achos yn ôl.[[blue]]",
    "## Llythyr ym Mis Rhagfyr",
    "Rhoddodd y nwy rybudd arall yn hydref 1889. Bu tanchwa ym mis Hydref, a dau a ddioddefodd ynddi.[[noddfa]]",
    "Roedd lampau diogelwch dan glo mewn rhai rhannau o Lanerch. Yn y gweddill gweithiai’r dynion wrth oleuadau noeth, a’r fflam yn agored i’r awyr.[[blue]] Os oedd nwy o gwmpas, byddai fflam agored yn ei danio.[[stuart]]",
    "J. S. Martin oedd Arolygydd Glofeydd y Llywodraeth yn y cylch. Ar 6 Rhagfyr cynghorodd y cwmni i ddefnyddio lampau diogelwch.[[august]] Ystyriodd y cyfarwyddwr rheoli’r peth. Roedd digon o awyr yn y pwll, meddai, ac arhosodd y goleuadau agored.[[noddfa]]",
    "Dau fis i’r diwrnod oedd hynny cyn y danchwa.",
    "## Saith o’r Gloch",
    "Daethant i’r gwaith y dydd Iau hwnnw o bob pentref o gwmpas: o Abersychan a Thal-y-waun, o’r Garnddiffaith a Phontnewynydd, o Gwmffrwdoer a’r Tranch. Yn Snatchwood yr oedd cartref tri deg dau o’r dynion a fu farw.[[blue]] Am saith aethant i lawr.[[carol]]",
    "Roedd Henry Hillier o Snatchwood, a oedd yn dri deg un, wedi cysgu’n wael. Breuddwydiodd ei fod wedi marw ac yn cael ei gario i’w fedd, a bod y bobl y tu ôl yn canu emyn. Deffrôdd ei wraig. Dim ond breuddwyd oedd hi, meddai hithau, ac roedd rhaid iddo godi yn y bore. Aeth i gysgu eto a chael yr un freuddwyd, a’r tro hwn gallai adrodd dau bennill o’r emyn wrthi.[[carol]] Hi a ddywedodd yr hanes wrth bapur newydd wedyn. Canwyd yr emyn yn ei angladd.[[carol]]",
    "Cyn i’r dynion ddechrau roedd rhaid i’r taniwr fynd o gwmpas y gweithfeydd i chwilio am nwy. Richard Ashman oedd y taniwr. Erbyn wyth o’r gloch roedd wedi gorffen, a dywedodd fod popeth yn iawn.[[carol]]",
    "## Deng Munud i Naw",
    "Roedd y sŵn fel tanio canon. Rhuthrodd cwmwl mawr o fwg du allan o’r siafft.[[stuart]] Taflwyd y bancsmon, a weithiai ar ei phen, i’r awyr fel ffon.[[carol]] Torrodd y coed uwchben y siafft, a syrthiodd rhai ohonynt i lawr iddi, fel nad oedd ffordd i mewn y ffordd honno.[[blue]]",
    "!! lla-bigpit",
    "Rhedodd y gwragedd i fyny’r mynydd gyda’u plant. Safai un hen wraig ar y banc yn disgwyl am newydd. Roedd wedi gadael ei gŵr yn ei wely, gan na allai godi ohono, ac roedd ganddi dri mab yn y pwll.[[blue]] Erbyn y nos roedd cannoedd o bobl yno, yn yr oerfel garw, ac nid aethant adref.[[carol]]",
    "I lawr yn y pwll roedd y rheolwr yn dal yn fyw. Mewn rhan arall o’r un wythïen yr oedd Joseph Morgan. Teimlodd bwysau’n gwasgu ar ei glustiau, ac yna don o awyr. Rhedodd ef ac un ar ddeg arall i waelod y siafft, lle’r oedd dynion yn rhedeg yn wyllt o gwmpas. Tawelodd Morgan hwy, a’u cael i chwilio. Cariwyd y rhai a gafwyd yn anymwybodol i awyr gwell. O’r diwedd llwyddodd i roi arwydd i’r bobl ar y top.[[carol]]",
    "Daethpwyd ag ef i fyny gyda’r lleill, a throdd ar ei sawdl a mynd i lawr eto gyda’r achubwyr.[[carol]]",
    "Drwy’r siafft arall yr aethai’r achubwyr i mewn. Roedd y to’n dal i syrthio. Y dyn cyntaf a gawsant oedd Owen Morgan, yn hanner ymwybodol a heb fawr o niwed, ac erbyn pedwar y prynhawn roedd cant a deg wedi dod i fyny’n fyw, er i rai o’r rheini farw’n ddiweddarach.[[carol]] Roedd meddygon wedi dod, ac ambiwlansys o’r glofeydd eraill.[[blue]] Roedd lampau’r achubwyr yn dal i losgi, ond roedd yr awyr wedi’i gwenwyno. Ôl-nwy oedd enw’r glowyr arno.[[stuart,mulligan]]",
    "Yna daethant i Cook’s Slope, ac ni chawsant neb yn fyw.[[carol]]",
    "## Tŷ Injan y Ffan",
    "Yn nhŷ injan y ffan y rhoddwyd y meirw i orwedd.[[carol]] Deuent i fyny fesul llond tram, gan fod gormod i’w dwyn fesul un. Erbyn pump y bore wedyn roedd cant, ac erbyn nos Wener roedd 168.[[carol,blue]] Roedd tanau mawr wedi’u cynnau, er mwyn i’r dynion wrth y siafft weld i weithio.[[carol]]",
    "Bu un dyn yn sefyll wrth y drws am oriau, yn gofyn yr un peth o hyd. A oeddent wedi cael Sam eto? Nac oeddent, meddent bob tro. Yna galwyd ef i mewn. Cerddodd adref wedyn o flaen yr elor, i ddangos y ffordd i’r cludwyr.[[carol]]",
    "Ni allai rhai teuluoedd fod yn siŵr, ac ni fynnent ddweud mai eu perthynas hwy oedd corff.[[carol]] Daeth yr achubwyr â bachgen tua phymtheg oed i fyny a fuasai ar ei liniau, a chledrau ei ddwylo ynghyd.[[carol]] Cawsant dadau’n dal eu meibion.[[blue]] Roedd William Reed wedi aros i wisgo’i got a chwilio am ei fachgen, ac roeddent gyda’i gilydd. Buasai ei weddw’n briod â glöwr cyn hynny, a lladdwyd hwnnw hefyd, yn Abercarn.[[carol]]",
    "Ni allai neb ddweud faint a ddylai fod yno. Gweithiai rhai o’r dynion i’r cwmni a rhai i gontractwyr, ac nid oedd dynion y contractwyr yn llyfrau’r cwmni. A chan mai goleuadau noeth oedd gan lawer, ni allai’r ystafell lampau ddangos pwy oedd ar goll.[[blue]] Wythnos yn ddiweddarach dywedodd yr Ysgrifennydd Cartref wrth Dŷ’r Cyffredin fod un bachgen heb ei gael o hyd.[[thirteenfeb]]",
    "## O’r Un Tŷ",
    "Mae rhestr y 176 yn rhoi eu hoed, a’r strydoedd lle’r oeddent yn byw. Un ar ddeg oedd John Jones o Snatchwood, a phedair ar ddeg oedd William Jones, o’r un tŷ. Roedd chwech arall yn ddeuddeg oed. Roedd saith deg dan ugain.[[blue]]",
    "Dwy ar bymtheg oedd Spencer Brimble, pymtheg oedd Oliver a deuddeg oedd David, ac o 16 Cross Street, y Garnddiffaith, y daethent. O 11 Top Rank, Pentwyn, aeth John Wilcox, pum deg pedwar oed, a Samuel a Charles, a oedd yn un ar hugain ac yn ddwy ar bymtheg.[[blue]] Collodd teulu Bridges o Snatchwood dad, tri mab a mab yng nghyfraith. Yn River Row yn Abersychan roedd deunaw yn farw mewn tri thŷ ar ddeg.[[carol]]",
    "Daethai pump o Fferm Pentwyn: Thomas, George a William Ashman, a William Williams, a William Williams arall, a oedd yn ddeuddeg oed.[[blue]] Daeth Richard Ashman, y taniwr a aethai o gwmpas y pwll y bore hwnnw, allan ohono heb fawr o anafiadau. Roedd wedi colli tri mab, a’i fab yng nghyfraith, a’i ŵyr.[[carol]]",
    "## Drwy’r Dyfroedd Mawr",
    "Claddwyd chwe deg pump ohonynt ar y dydd Llun. Roedd yn ddiwrnod braf iawn.[[cambrian]] Cariwyd yr eirch i lawr i Broad Street, gyferbyn â gorsaf yr heddlu yn Abersychan, ac aeth côr o fwy na chant i’r blaen, y corau i gyd yn un. Cerddasant yn araf, a chanu emyn Cymraeg adnabyddus, meddai gohebydd The Cambrian. Yn Saesneg y rhoddodd ei enw, ‘In the deep and mighty waters’.[[cambrian]] Roedd miloedd o bobl wedi dod i’r cwm y diwrnod hwnnw.[[cambrian]]",
    "Ymunodd eirch eraill â hwy mewn mannau ar hyd y ffordd. Yn y diwedd roedd yr orymdaith yn dri chwarter milltir o hyd, ac ynddi o leiaf hanner cant o eirch, a’i phobl ei hun yn cerdded y tu ôl i bob un.[[cambrian]]",
    "Ym Mhontnewynydd mae’r ffordd yn fforchio. Aeth y côr i fyny gyda rhai i Noddfa, capel y Bedyddwyr, lle’r oedd y gwasanaeth yn rhannol yn Saesneg ac yn rhannol yn Gymraeg, a chladdwyd tri ar ddeg yno. Aeth y lleill i hen eglwys Trefddyn, uwchlaw Pont-y-pŵl, ac yno rhoddwyd tri deg tri yn y ddaear. Claddwyd saith ym Mhenygarn, ac eraill yn Ebeneser a Phisgah.[[cambrian]] Syrthiodd hen ŵr ar ei liniau ymysg y beddau a bu farw yno.[[blue]]",
    "Roedd baled ar werth yn barod. Roedd y newyddion a’r penillion arni yn Gymraeg, ac yna’r newyddion a’r penillion yn Saesneg. ‘’Chydig oriau ’nôl fe’u gwelwyd / Yn llawn bywyd, cysur, hedd,’ meddai.[[ballad]] Yn yr hanner Saesneg y mae’r gwragedd: ‘To the pit in wildest terror / Wives and children ran with speed.’[[ballad]]",
    "## Neuadd y Dref ym Mhont-y-pŵl",
    "Agorodd y cwest ar y dydd Sadwrn. Cyfarfu eto yn Neuadd y Dref ym Mhont-y-pŵl ar 25 Chwefror, ac ni ddaeth i ben tan 26 Mawrth.[[blue]] Anfonodd yr Ysgrifennydd Cartref fargyfreithiwr, Mr Greene, a dau brif arolygydd.[[elevenfeb,mulligan]]",
    "!! lla-pontypool",
    "Buasai Dr Mulligan o Abersychan yn feddyg i’r lofa ers blynyddoedd. Roedd ar ben y siafft ar y diwrnod, ac wedi gweld y rhan fwyaf o’r meirw’n dod i fyny. Dywedodd wrth y crwner mai’r llosgi a’r ergyd a laddodd y nifer fwyaf. Tua dau ddeg chwech a laddwyd gan yr awyr ddrwg yn unig.[[mulligan]]",
    "Cytunai’r tystion, bron bob un, ar y fan. Yr Horse Windway yn Lefel Rhif 4 oedd honno. Roedd pant yn y to yno, ac ychydig nwy ynddo. Roedd dynion wrthi’n atgyweirio, ac roedd ganddynt olau noeth.[[stuart]]",
    "Nid pwll llychlyd oedd Llanerch. Roedd pyllau yn y Rhondda lle taenid dŵr i gadw’r llwch i lawr, ond nid oedd y rheini hyd yn oed mor llaith â hon, ysgrifennodd Martin yn ei adroddiad. Ond roedd rhywfaint o lwch mewn mannau, meddai, a rhaid ei fod wedi chwarae rhan bwysig yn cario’r fflam ymlaen.[[stuart]]",
    "Y dyfarniad oedd mai goleuadau noeth y dynion a’i hachosodd. Ni ddaliwyd neb a oedd â gofal yn gyfrifol, ac ni ddirwywyd neb.[[carol,noddfa]] Erbyn hynny roedd y pwll yn gweithio eto. Ar 19 Chwefror yr agorodd, dri diwrnod ar ddeg wedi’r danchwa.[[carol,noddfa]]",
    "## Cwestiynau yn y Senedd",
    "Ni fynnai dau aelod o Dŷ’r Cyffredin adael y peth yn y fan honno. Benjamin Pickard oedd un, glöwr o Swydd Efrog, a gofynnodd am Lanerch dro ar ôl tro.[[thirteenfeb,july,august]] A gâi’r dystiolaeth ei hargraffu? A gâi’r rheolwr a’r tanwyr eu herlyn?[[july]] Na, meddai’r Ysgrifennydd Cartref, Henry Matthews. Nid oedd y bargyfreithiwr a fu yn y cwest yn credu bod digon o dystiolaeth, a dim ond llond llaw o aelodau a fyddai am ddarllen y papurau.[[july]]",
    "Nid oedd y cwest wedi gorffen hyd yn oed pan fu tanchwa arall, yng Nglofa Morfa ger Port Talbot, ac roedd wyth deg saith yn farw yno.[[morfa]] Felly ym mis Awst bu’r Tŷ’n trafod y ddwy. Yr un hen stori oedd hi yn Llanerch, meddai Pickard, sef nwy a esgeuluswyd. Roedd wedi darllen cyngor Martin am y lampau yn adroddiad yr Arolygydd ei hun. Roedd Martin yn iawn, meddai, ond galw amdanynt a ddylai fod wedi’i wneud.[[august]]",
    "Thomas Burt, yr aelod dros Morpeth, oedd y llall. Dywedodd mai’r perchnogion a’r rheolwyr oedd yn atebol am ddiogelwch y dynion, ac os nad oedd y dynion am gael lampau diogelwch, na ddylai hynny wneud gwahaniaeth.[[august]] Matthews a atebodd dros y Llywodraeth. Ni welai ef, meddai, y byddai unrhyw ragwelediad nac arolygu wedi rhwystro’r drychineb.[[august]]",
    "Gofynnodd Pickard am y dystiolaeth unwaith eto, ym mis Chwefror 1891. Ni chafodd ei hargraffu.[[notes]]",
    "Yn Llanerch ei hun roeddent wedi mynd yn llymach. Ym mis Medi 1891 chwiliwyd y dynion wrth eu gwaith, ac roedd gan bedwar ohonynt bibau a matsys. Ugain swllt yr un oedd y ddirwy. Ychydig ddyddiau wedyn gwelwyd bod bachgen wedi agor ei lamp, a honno dan glo, a bu rhaid iddo dalu deg.[[blue]]",
    "## Pum Swllt yr Wythnos",
    "Dynion priod oedd hanner y meirw. Tybid bod 230 o blant heb dad.[[blue]] Anfonodd y Frenhines ei chydymdeimlad, ac agorodd Arglwydd Faer Llundain a Maer Casnewydd gronfeydd. Rhoddodd y cwmni £250, a rhoddodd J. C. Hanbury o Barc Pont-y-pŵl yr un faint.[[blue]]",
    "Cafwyd cymorth hefyd gan gronfa de Cymru a Sir Fynwy, a oedd yng ngofal cymdeithas ddarbodus. Câi gweddw bum swllt yr wythnos ohoni cyhyd ag na phriodai eto, a hanner coron am bob plentyn dan dair ar ddeg. Amcangyfrifwyd y gost yn £27,000.[[blue]]",
    "Ym mis Tachwedd dadorchuddiwyd ffenestr yn eglwys Trefddyn. Er cof am 181 o lowyr y mae. Lladdwyd pump ym Mhyllau’r Glyn ar 23 Ionawr 1890, a’r lleill yn Llanerch bedwar diwrnod ar ddeg yn ddiweddarach. Brigâd Dân Pont-y-pŵl a’i gosododd yno.[[blue]]",
    "Aeth y pwll yn ei flaen. Yn 1908 Joseph Morgan oedd ei reolwr, a Blaenserchan hefyd dan ei ofal, a deng mlynedd wedyn roedd gan y ddau gyda’i gilydd dros ddwy fil o ddynion. Caeodd Llanerch yn fuan wedi i’r glofeydd ddod yn eiddo i’r genedl yn 1947.[[blue,noddfa]]",
    "Aeth y gronfa yn ei blaen yn hwy. Ym mis Gorffennaf 1956 y daeth i ben. Roedd un ar ôl ar ei llyfrau, Mrs Dinah Lewis, a defnyddiwyd yr arian olaf i brynu blwydd-dal iddi.[[blue]] Roedd chwe deg chwe blynedd wedi mynd heibio ers y danchwa.",
    "## Cennin Pedr",
    "Mae’r cwm bach yn las erbyn hyn. Nid oes fawr ddim i’w weld yn Llanerch ond troed trawst haearn a ddaliai’r olwyn uwchben y siafft gynt, a chofeb fechan.[[noddfa]] Yn Nhrefddyn a Noddfa ac yn y mynwentydd eraill o gwmpas y mae’r beddau, a bu pobl yn tynnu eu lluniau ac yn codi’r hyn sydd arnynt. Mae un teulu wedi cadw’r Beibl a roddwyd iddo yn 1890.[[gwent]]",
    "Yn 2015, gant dau ddeg pump o flynyddoedd wedi’r danchwa, dechreuodd pobl gynnal gwasanaeth ar ben y pwll ym mis Chwefror. Bydd gweinidog Noddfa’n gweddïo gyda hwy, a phlant yr ardal yn gosod cennin Pedr lle bu’r siafft.[[noddfa]] Un ar ddeg oedd John Jones. Aeth i lawr yno un dydd Iau am saith y bore, gyda dynion a bechgyn eraill Snatchwood.",
])

STORY = dict(id="llanerch-colliery-explosion-1890", era="industrial", art="pit", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-morfa-colliery-explosion-1870.html", "The Morfa Colliery explosions, Port Talbot", "Tanchwaoedd Glofa Morfa, Port Talbot"),
         ("town-pontypool.html", "Pontypool", "Pont-y-pŵl"), ("place-bigpit.html", "Big Pit", "Y Pwll Mawr"),
         ("story-dinas-colliery-explosion-1879.html", "Dinas, Rhondda, 1879", "Dinas, Rhondda, 1879")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 6 February 1890 an explosion at Llanerch Colliery, near Abersychan, killed 176 men and boys. The youngest was eleven. The inspector had advised safety lamps two months before. The story of the rescue, the hymn at the funerals, and the daffodils at the pit head.",
  sumCy="Ar 6 Chwefror 1890 lladdodd tanchwa yng Nglofa Llanerch, ger Abersychan, 176 o ddynion a bechgyn. Un ar ddeg oed oedd yr ieuengaf. Ddeufis ynghynt roedd yr arolygydd wedi cynghori lampau diogelwch. Hanes yr achub, yr emyn yn yr angladdau, a’r cennin Pedr ar ben y pwll.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"llanerch-colliery-explosion-1890": dict(cy_slug="tanchwa-glofa-llanerch-1890", picture="c:Big Pit, Blaenavon - geograph.org.uk - 2872479.jpg",
    related=["dinas-colliery-explosion-1879"], subjects=["industry"], dwb=[],
    refs=[
      (_O, "House of Commons", "The Llanerch Colliery Explosion", "Hansard, 11 and 13 February and 29 July 1890, and 17 February 1891",
       "The Government’s answers.", "Atebion y Llywodraeth.", _J29),
      (_O, "House of Commons", "Class II: Home Office vote", "Hansard, 12 August 1890",
       "The debate on Llanerch, Morfa and the lamps.", "Y ddadl ar Lanerch, Morfa a’r lampau.", _A12),
      (_O, "Ballad sheet", "Tanchwa Ofnadwy yn Abersychan / Terrible Explosion at Abersychan", "1890, Internet Archive",
       "The verses in both languages.", "Y penillion yn y ddwy iaith.", _BAL),
      (_O, "The Cambrian and the Cardiff Times", "The funerals, and the evidence of Dr Mulligan", "14 February and 1 March 1890, printed on Pontypool History",
       "Two newspaper reports in full.", "Dau adroddiad papur newydd yn llawn.", _PF),
      (_B, "Donald M. D. Stuart", "The Origin and Rationale of Colliery Explosions", "John Wright, Bristol, 1895",
       "Quotes the Inspector’s report at length.", "Yn dyfynnu adroddiad yr Arolygydd yn helaeth.", _STU),
      (_W, "Out of the Blue Artifacts", "Llanerch Colliery", "history of the colliery",
       "The names, ages and homes of the 176.", "Enwau, oedrannau a chartrefi’r 176.", _BLUE),
      (_W, "Carol Ann Lewis", "The Llanerch Colliery Disaster, 6 February 1890", "Pontypool History, 30 January 2015",
       "The rescue, from the newspapers of the week.", "Yr achub, o bapurau’r wythnos honno.", _PH),
      (_W, "Gwent Family History Society", "Llanerch Colliery Explosion 1890", "People’s Collection Wales",
       "Photographs of the graves.", "Lluniau o’r beddau.", _PCW),
    ])}
