"""The Dinas Colliery explosion, 13 January 1879: a long read
(story-dinas-colliery-explosion-1879.html, /en/long-reads/dinas-colliery-explosion-1879, /cy/erthyglau/tanchwa-glofa-dinas-1879).

No Wikipedia. Every source cited here was opened and read. Museum Wales, NMRS and Welsh Newspapers Online refused the cloud and are not used.
Gareth Harris's book prints the newspaper reports of 1879 to 1884 and the Government report on the inquest at length; most of the page stands on those.
Not the explosion of 1 January 1844 at the same colliery (12 dead), which is named here only as the earlier one.
Sources that disagree, and what the page does:
- The time: about twenty to eleven (press), about half past ten (Wheelhouse's report): half past ten.
- Fatherless children: 120, 123, 130 and 131 are all printed; the page gives the 130 of the relief committee's own circular.
- The pit managers censured by the jury are not named on the page.
"""
from lrkit import SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-dce-")

FIGS = {
    "dce-trealaw": fig("Cemetery at Trealaw - geograph.org.uk - 6530608.jpg", "Alan Hughes", SA2,
        "The cemetery on the hillside at Trealaw, across the valley from Dinas, where many of the men were laid to rest",
        "Y fynwent ar y llethr yn Nhrealaw, ar draws y cwm o Ddinas, lle rhoddwyd llawer o’r dynion i orffwys", 640, 480),
    "dce-porth": fig("Confluence of the Rhondda Fach and Rhondda Fawr, Porth - geograph.org.uk - 5032911.jpg", "John Lord", SA2,
        "The two Rhondda rivers meet at Porth, below Dinas. Tynewydd Colliery stood where they join",
        "Mae’r ddwy afon Rhondda yn cwrdd yn y Porth, islaw Dinas. Safai Glofa Tynewydd lle maent yn uno", 1280, 897),
}

_HAR = "https://peoplescollection.wales/sites/default/files/The%20Dinas%20Colliery%20explosions.pdf"
_TYN = "https://www.peoplescollection.wales/sites/default/files/The%20Tynewydd%20Colliery%20Tragedy%20of%201877.pdf"
_FEB = "https://api.parliament.uk/historic-hansard/commons/1879/feb/18/mines-regulation-act-1872-the-dinas-mine"
_JUN = "https://api.parliament.uk/historic-hansard/commons/1879/jun/13/coal-mines-the-dinas-colliery-explosion"
_JUL = "https://api.parliament.uk/historic-hansard/commons/1879/jul/04/coal-mines-dinas-colliery-explosion"
_VC = "https://victoriacrossonline.co.uk/?p=26730"
_COF = "https://biography.wales/article/s-COFF-WAL-1784"
_GG = "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_Main.htm"

CITES = dict([
    _src("harris", "Gareth Harris, 2012", "Gareth Harris, 2012", "The Dinas Colliery Explosions and the Heroics of Daniel Thomas", "Gareth F. Harris, Coalopolis Publishing, on People’s Collection Wales", "Gareth F. Harris, Coalopolis Publishing, ar Gasgliad y Werin Cymru", "The newspaper reports of 1879 to 1884 in full, and the names of the 63.", "Adroddiadau papur newydd 1879 hyd 1884 yn llawn, ac enwau’r 63.", _HAR),
    _src("report", "Report on the inquest, July 1879", "Adroddiad ar y cwest, Gorffennaf 1879", "Dinas Colliery Explosion: Report of Mr Wheelhouse QC", "Presented to Parliament, July 1879; printed in Gareth Harris’s book", "A gyflwynwyd i’r Senedd, Gorffennaf 1879; wedi ei argraffu yn llyfr Gareth Harris", "The number below ground, who was at the inquest, and where its author disagreed with the jury.", "Y nifer dan ddaear, pwy oedd yn y cwest, a lle’r oedd ei awdur yn anghytuno â’r rheithgor.", _HAR),
    _src("feb", "Hansard, 18 February 1879", "Hansard, 18 Chwefror 1879", "Mines Regulation Act, 1872: The Dinas Mine", "House of Commons, vol 243 cc1403-4", "Tŷ’r Cyffredin, cyf. 243 cc1403-4", "Alexander Macdonald’s first question, five weeks after the explosion.", "Cwestiwn cyntaf Alexander Macdonald, bum wythnos wedi’r danchwa.", _FEB),
    _src("jun", "Hansard, 13 June 1879", "Hansard, 13 Mehefin 1879", "Coal Mines: The Dinas Colliery Explosion", "House of Commons, vol 246 cc1811-2", "Tŷ’r Cyffredin, cyf. 246 cc1811-2", "The verdict, the time limit, and the Bill the Home Secretary promised.", "Y rheithfarn, y terfyn amser, a’r Mesur a addawodd yr Ysgrifennydd Cartref.", _JUN),
    _src("jul", "Hansard, 4 July 1879", "Hansard, 4 Gorffennaf 1879", "Coal Mines: Dinas Colliery Explosion", "House of Commons, vol 247 c1417", "Tŷ’r Cyffredin, cyf. 247 c1417", "The widows’ appeal to the Home Secretary.", "Apêl y gweddwon at yr Ysgrifennydd Cartref.", _JUL),
    _src("medal", "Daniel Thomas, Albert Medal", "Daniel Thomas, Medal Albert", "Daniel Thomas AM", "victoriacrossonline.co.uk", "victoriacrossonline.co.uk", "His life, his medal, and the day he took the lease of Dinas.", "Ei fywyd, ei fedal, a’r diwrnod y cymerodd brydles Dinas.", _VC),
    _src("tyn", "Gareth Harris, Tynewydd", "Gareth Harris, Tynewydd", "The Tynewydd Colliery Tragedy of 1877", "Gareth F. Harris, on People’s Collection Wales", "Gareth F. Harris, ar Gasgliad y Werin Cymru", "Tynewydd, where the two rivers join, and Coffin’s line down the valley.", "Tynewydd, lle mae’r ddwy afon yn uno, a llinell Coffin i lawr y cwm.", _TYN),
    _src("coffin", "Dictionary of Welsh Biography, Walter Coffin", "Y Bywgraffiadur Cymreig, Walter Coffin", "Coffin, Walter (1784–1867), colliery pioneer", "R. T. Jenkins, Dictionary of Welsh Biography, 1959", "R. T. Jenkins, Y Bywgraffiadur Cymreig, 1959", "The farm at Dinas and the first coal there.", "Y fferm yn Ninas a’r glo cyntaf yno.", _COF),
    _src("ggat", "Glamorgan-Gwent Archaeological Trust, the Rhondda", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, y Rhondda", "Historic Landscape Characterisation: The Rhondda", "Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent", "The large cemetery at Trealaw, for the valleys round about.", "Y fynwent fawr yn Nhrealaw, ar gyfer y cymoedd o’i chwmpas.", _GG),
])

TITLE = "Dinas, Rhondda, 1879: The Night Shift That Never Came Home"
TITLE_CY = "Dinas, Rhondda, 1879: Y Sifft Nos na Ddaeth Adref"

P_EN = _own([
    "Fog lay over Dinas on the evening of Monday 13 January 1879. At the top of the Middle Pit the men of the night shift stood round the fires, smoking and talking, with their lamps lit in their hands. At six o’clock they went down.[[harris]]",
    "At about half past ten the pit exploded. Sixty-three men and boys were below.[[report]] None of them came home alive. It took five years to bring out the dead, and five of the men are there still.[[harris]]",
    "|| Date | Monday 13 January 1879, about half past ten at night",
    "|| Place | The Middle Pit, Dinas Colliery, Rhondda Fawr",
    "|| Lives lost | 63 men and boys",
    "|| Left behind | 46 widows and 130 children",
    "|| Last body found | 21 January 1884",
    "## The Oldest Pit Village in the Rhondda",
    "Dinas was where the pits of the Rhondda began. Walter Coffin, a tanner’s son from Bridgend, came to the valley looking for oak bark and became interested in coal. In 1806 he bought Dinas farm.[[coffin]] In 1812 he sank a shaft there, forty yards deep. It was the first deep mine in the Rhondda.[[harris]]",
    "The old farm names had already told people what was in the ground. Graig Ddu is the black rock, and Lled-ar-ddu the space on the black. Before Coffin’s time people came from all over the valley with packhorses to fetch coal here for their hearths.[[harris]]",
    "There were few people in the valley to do the work. Colliers came from the farms round about and from the older coalfields, a great many of them from Llansamlet near Swansea. At first they slept in wooden sheds. Later there were rows of small stone houses, with one door, and beds for the family and the lodgers upstairs. By 1841 Coffin owned fifty-two of them. There was no running water.[[harris]]",
    "It was a village of Cymraeg. “Not a word of English was ever heard about the roads or in the cottages,” one newspaper writer remembered. The exception was the school, up a flight of steps behind the public house called Tavern-y-Garreg. There the Welsh Not went from hand to hand, and the boy who held it at the end of the day was punished for speaking his own language.[[harris]]",
    "The people had their own places too. Ebenezer and Soar, the two chapels, were built in the 1830s. In winter a miner rarely saw daylight except on a Sunday.[[harris]]",
    "The pit had hurt Dinas before. On New Year’s Day 1844 an explosion killed twelve men and boys.[[harris]] The coal of the older workings was house coal. In about 1869 a new shaft was sunk to reach the steam coal, 420 yards down. It was good coal, and the seam was full of gas. By 1879 the colliery raised about six hundred tons a day.[[harris]]",
    "## Six O’Clock",
    "That Monday the day men had worked longer than usual. An old collier’s widow at Porth was to be buried on the Wednesday, and they wanted to finish early that day to walk in her funeral. So they cut more coal on the Monday, and came up at six as the night men went down.[[harris]]",
    "The night shift did not cut coal. They were the repairers, who made the roads safe for the morning. There were timbermen to prop the roof, hauliers with their horses, and labourers for the heavy work. William Lloyd was in charge of them, a practical man of thirty-six who knew every part of the pit.[[harris]]",
    "The list of their names shows how close they lived. Many came from a few rows of houses: Concrete Cottages, White Rock Row, Balaclava Terrace, Storehouse. There were three brothers called Jenkins, William, David and John. There was a father, Octavius Wheadon, and his son Charles. The youngest on the list, Evan Jenkins, a haulier, was sixteen.[[harris]]",
    "Another man that night worked by himself. William Morgan had come home from the mines of Australia not long before. He was looking after a pumping engine in an old seam, eighty yards down the side of the shaft. He sat on a box near his lamp and read a paper. Then he heard a loud report. The air doors beside him blew down, and one of them threw him several yards.[[harris]]",
    "## Half Past Ten",
    "The blast came up the shaft with smoke and coal dust and shook the cottages. People ran from their beds to the pit, some of them half dressed.[[harris]] An iron cap of about half a ton had been blown up into the frame above the shaft, and hung there over the opening. The signal wires were broken.[[harris]]",
    "While the men at the top were wondering what to do, they heard a voice from the shaft. Someone looked over and shouted, and an answer came. It was William Morgan.[[harris]]",
    "The iron cap was made fast. In the small hours four men stepped into the cage: John Webb, David Williams, Thomas Griffiths and John Ace. Each carried a Davy lamp. Three hundred yards down the bad air left by the explosion overcame David Williams, and he fell into the arms of the man beside him. The others were close to falling. They signalled to be drawn up, and on the way they stopped at the old seam and brought William Morgan out with them. He was the only man to come up alive.[[harris]]",
    "Other men tried by the second shaft, three hundred yards down the valley. Daniel Thomas was among them, a colliery owner not quite thirty years old, who had been born in Dinas. The way through was blocked with stone and broken timber.[[harris,medal]]",
    "## The Valley Comes to Dinas",
    "It rained all day on the Tuesday. The neighbouring collieries stopped work, and the early trains brought miners from the other villages, and then the wives and mothers of the men.[[harris]] The crowd stood behind the barriers and watched the wheel turn. A small boy in a torn straw hat had climbed up to look at the place “where father was”.[[harris]]",
    "!! dce-porth",
    "People knew what could be done, because they had seen it done. Less than two years before, water had burst into Tynewydd Colliery at Porth, a mile away, where the two Rhondda rivers join.[[tyn]] The rescuers cut through thirty-eight yards of coal, and brought out the last five men alive after more than a week.[[medal,harris]] William Lloyd had been one of those honoured for that rescue. Daniel Thomas had won the Albert Medal there.[[harris,medal]] Now Lloyd was below, and Thomas was trying to get to him.",
    "But at Dinas both ways into the pit were closed, and there was gas behind the stone. On the Wednesday five men went down the shaft with one hand on the cage and the other on a lamp, since the guide rods were hanging loose. After 408 yards they found the bottom filled with fallen rock.[[harris]] Nobody could be alive beyond it. The forty-four horses in the stables had gone with the men.[[harris]]",
    "## Forty-Six Widows",
    "Someone asked the newspapers three days later why her husband was not on the list. Nobody had known that Charles Meade was in the pit until his wife said so. It took days to settle the list, and the number in the end was sixty-three.[[harris]]",
    "The relief committee counted 46 widows and 130 children.[[harris]] Samuel Prior of Coedymeibion left a wife and six children, and the eldest was ten.[[harris]] William Lloyd’s wife had a baby the day after he was killed. A reporter found her five weeks later, sitting weak by the fire with her other children about her knees.[[harris]]",
    "There was no miners’ fund to help them. The men of South Wales had been asked to start one and had voted against it. They were to pay in all the money, and the managers were to have control of it, and they did not trust that.[[harris]]",
    "So a committee was made up in Dinas, and its ministers went from door to door. Colonel Hunt, the owner of the colliery, gave £50 for the first needs and clothes for the children. The committee thought that £10,000 was wanted.[[harris]] Trade was bad all over Britain that winter, and people had already given large sums after the explosion at Abercarn. The Lord Mayor of London’s appeal brought in £857 after its costs were paid.[[harris]] A year later the fund was giving each widow five shillings a week and each child half a crown.[[harris]]",
    "## The First Coffin",
    "The searchers cleared the shaft by hand. The walls had to be propped as they went, for tons of stone were still falling.[[harris]] More than six weeks passed. On Friday 28 February they found a man near the bottom of the shaft, among broken trams.[[harris]]",
    "A coffin wrapped in canvas was carried across the yard, and the women who were waiting cried out when they saw what it was. They were wives and daughters, twenty or more of them, and every one had come in case it was hers. It went down the shaft with men standing round it, and half an hour later it was drawn up.[[harris]]",
    "It was John Griffiths, whose work was at the bottom of the shaft. They knew him by his brown ribbed trousers, which his wife had described. William Jenkins was found the next day. The two were buried at Tonyrefail on the Sunday, with hundreds of people there.[[harris]]",
    "In May they reached the lamp room, forty yards from the shaft. There lay William Lloyd and Thomas Watkins, the two firemen who had charge of the shift. They were known by their clothes and their watches.[[harris]]",
    "## The Butchers’ Arms",
    "The inquest opened on 1 March in the Butchers’ Arms at Penygraig, before the coroner, E. B. Reece. Most of the jury knew pit work themselves.[[harris]] William Abraham, the miners’ leader whom Wales knew as Mabon, sat there for the families and the miners’ union. The Home Secretary sent a lawyer, Mr Wheelhouse, to watch for the Government.[[report]]",
    "The question was where the gas had come from. Had it burst suddenly out of the coal, or had it been gathering for weeks in a badly aired heading? The witnesses spoke for days, in April and again in June.[[harris]]",
    "The jury gave its verdict on 5 June. They found that the explosion was accidental, and that gas had burst out suddenly in or near a place called Morris’s heading. But they had something else to say. A few months before, the certificate of the colliery’s manager had been suspended, and he had been kept on with much of his old power. The jury strongly censured the company for that.[[harris]]",
    "Mr Wheelhouse did not agree with them about the gas. He wrote that the evidence proved “most convincingly” that it had been left to gather, and that it could have been prevented to a large extent, “if not wholly”.[[report]] The Government’s inspector for the district, Thomas Wales, said the same in his yearly report. If proper care had been taken, he wrote, the calamity would not have happened.[[harris]]",
    "Alexander Macdonald, a miners’ MP, put the case of Dinas to the House of Commons in February, June and July.[[feb,jun,jul]] In June the Home Secretary, Assheton Cross, told him that nobody could now be charged under the Act. The inquest had gone on for so long that the time allowed by law had run out. To stop that from happening again he promised a short Bill, so that he could order an inquiry into a mining accident himself.[[jun]]",
    "## White Blinds",
    "All this time nearly sixty men were still below. That spring word went round that coal would be raised before the dead were brought up, and about a hundred women gathered at the pit. One of them, with a baby in her arms, declared that she would throw in the first man who dared to bring up a tram of coal before her husband’s body was got out.[[harris]]",
    "The widows wrote to the Home Secretary as well, and in July Macdonald asked in the House of Commons about their complaint that the search was so slow.[[jul]] In August the white blinds were still down in their windows, where passengers on the Rhondda trains could see them.[[harris]] Most of the widows went to work at the harvest that summer on the farms of the colliery.[[harris]]",
    "## Daniel Bach",
    "Skilled managers tried to open the workings and could not do it.[[medal]] Then, on 1 May 1881, Daniel Thomas took the lease of the colliery.[[medal]] People in Dinas called him Daniel Bach, little Daniel. A friend once spoke to him about the risks he ran for others. “How can I stand aside when the men are in danger?” he said.[[harris]]",
    "He could have driven his road past the falls to the coal and left the dead where they were. He dug for them, and paid for the work himself.[[harris]] On a stormy night in July 1882 his men brought up their first two, William Cross and Isaac Martin. People stood round the fires in the rain. Nobody spoke, and the only sounds were the engine and the storm.[[harris]]",
    "In the autumn his men came to the place where many of the shift had been at work. On Sunday 5 November 1882 ten coffins covered with flowers were carried down the valley to the cemetery at Trealaw, on ground that Thomas had chosen. About six thousand people followed, and sang as they walked. The hymn was a well-known one in Cymraeg about crossing the deep waters. After Porth it poured with rain, and they went on.[[harris]]",
    "!! dce-trealaw",
    "Ten more were found in October 1883. Many of their jackets were still hanging where they had put them when they began their work. Robert Chubb and Thomas Rees, brothers-in-law, lay hand in hand. Thomas Rees had been at Dinas for one week, and the watch in his pocket was whole.[[harris]] Wild flowers were laid on the coffins in the engine house, and one old father brought a wreath of them for his son.[[harris]]",
    "The last man was brought out on 21 January 1884, five years and eight days after the explosion. People thought that he was Jehu Hawkins, a labourer, because he wore the boots of a Wiltshire farm. Five were never found.[[harris]]",
    "## The Stone at Trealaw",
    "Six days later there was an explosion at the Naval Colliery in Penygraig, close to Dinas. Daniel Thomas went down to look for the men, and the bad air killed him. He was thirty-five.[[medal,harris]]",
    "People had been collecting money to thank him for what he had done at Dinas. They used it to raise a monument in Sicilian marble, on the plot at Trealaw that he had picked for the men. Lord Aberdare unveiled it on 2 October 1884. It says that through his skill and valour he recovered the bodies of forty-nine of the sixty-three.[[harris]]",
    "The Dinas pits closed in 1893.[[harris]] Today the cemetery at Trealaw serves the villages round about,[[ggat]] and there is a memorial on the site of the colliery.[[harris]] When the foundations of the Pen Dinas flats were dug in the late 1960s, the workmen found a coal tram that nobody had seen since the pits were closed.[[harris]]",
    "On 13 January 2004, a hundred and twenty-five years to the day, there was a service in the cemetery. Two great-grandsons of Robert Chubb were there.[[harris]] He was thirty, he lived in White Rock Row, and he had four children.[[harris]] He had gone down with the others at six o’clock, to make the road safe for the men who would come in the morning.",
    "-> town-porth.html | Porth, where the two Rhonddas meet",
])

P_CY = _own([
    "Roedd niwl dros Ddinas nos Lun 13 Ionawr 1879. Ar ben y Pwll Canol safai dynion y sifft nos o gwmpas y tanau, yn smygu ac yn sgwrsio, a’u lampau ynghyn yn eu dwylo. Am chwech o’r gloch aethant i lawr.[[harris]]",
    "Tua hanner awr wedi deg bu tanchwa yn y pwll. Roedd chwe deg tri o ddynion a bechgyn i lawr yno.[[report]] Ni ddaeth yr un ohonynt adref yn fyw. Cymerodd bum mlynedd i ddod â’r meirw allan, ac mae pump o’r dynion yno o hyd.[[harris]]",
    "|| Dyddiad | Nos Lun 13 Ionawr 1879, tua hanner awr wedi deg",
    "|| Lle | Y Pwll Canol, Glofa Dinas, Rhondda Fawr",
    "|| Bywydau a gollwyd | 63 o ddynion a bechgyn",
    "|| A adawyd ar ôl | 46 o weddwon a 130 o blant",
    "|| Y corff olaf | 21 Ionawr 1884",
    "## Pentref Glo Hynaf y Rhondda",
    "Yn Ninas y dechreuodd pyllau’r Rhondda. Daeth Walter Coffin, mab i farcer o Ben-y-bont ar Ogwr, i’r cwm i chwilio am risgl derw, a magu diddordeb mewn glo. Yn 1806 prynodd fferm Dinas.[[coffin]] Yn 1812 suddodd siafft yno, ddeugain llath o ddyfnder. Hwn oedd pwll dwfn cyntaf y Rhondda.[[harris]]",
    "Roedd hen enwau’r ffermydd eisoes wedi dweud beth oedd yn y ddaear. Dyna’r Graig Ddu, a Lled-ar-ddu wedyn, y lled ar y du. Cyn amser Coffin deuai pobl o bob rhan o’r cwm gyda’u ceffylau pwn i nôl glo yma i’w haelwydydd.[[harris]]",
    "Ychydig o bobl oedd yn y cwm i wneud y gwaith. Daeth glowyr o’r ffermydd cyfagos ac o’r meysydd glo hŷn, llawer iawn ohonynt o Lansamlet ger Abertawe. Mewn siediau pren y cysgent ar y dechrau. Yn ddiweddarach roedd rhesi o dai bach o garreg, ag un drws, a gwelyau i’r teulu a’r lletywyr i fyny’r grisiau. Erbyn 1841 roedd pum deg dau ohonynt yn eiddo i Coffin. Nid oedd dŵr yn y tai.[[harris]]",
    "Pentref Cymraeg oedd hwn. “Not a word of English was ever heard about the roads or in the cottages,” cofiai un gohebydd papur newydd: ni chlywid gair o Saesneg ar y ffyrdd nac yn y bythynnod. Yr eithriad oedd yr ysgol, i fyny rhes o risiau y tu ôl i dafarn o’r enw Tavern-y-Garreg. Yno âi’r Welsh Not o law i law, a châi’r bachgen a’i daliai ar ddiwedd y dydd ei gosbi am siarad ei iaith ei hun.[[harris]]",
    "Roedd gan y bobl eu lleoedd eu hunain hefyd. Yn y 1830au y codwyd y ddau gapel, Ebeneser a Soar. Yn y gaeaf anaml y gwelai glöwr olau dydd ond ar y Sul.[[harris]]",
    "Roedd y pwll wedi brifo Dinas o’r blaen. Ar Ddydd Calan 1844 lladdodd tanchwa ddeuddeg o ddynion a bechgyn.[[harris]] Glo tai oedd glo’r hen weithfeydd. Tua 1869 suddwyd siafft newydd i gyrraedd y glo ager, 420 llath i lawr. Roedd yn lo da, ac roedd y wythïen yn llawn nwy. Erbyn 1879 codai’r lofa tua chwe chan tunnell y dydd.[[harris]]",
    "## Chwech o’r Gloch",
    "Y dydd Llun hwnnw roedd dynion y dydd wedi gweithio’n hwy nag arfer. Roedd gweddw hen löwr yn y Porth i’w chladdu ar y dydd Mercher, ac roeddent am orffen yn gynnar y diwrnod hwnnw i gerdded yn ei hangladd. Felly torasant ragor o lo ar y dydd Llun, a dod i fyny am chwech wrth i ddynion y nos fynd i lawr.[[harris]]",
    "Nid torri glo a wnâi’r sifft nos. Hwy oedd yr atgyweirwyr, a wnâi’r ffyrdd yn ddiogel erbyn y bore. Roedd coedwyr i gynnal y to, halwyr gyda’u ceffylau, a labrwyr at y gwaith trwm. William Lloyd oedd yn gofalu amdanynt, dyn ymarferol tri deg chwech oed a adwaenai bob rhan o’r pwll.[[harris]]",
    "Dengys y rhestr o’u henwau mor agos at ei gilydd yr oeddent yn byw. Deuai llawer o ychydig resi o dai: Concrete Cottages, White Rock Row, Balaclava Terrace, Storehouse. Roedd yno dri brawd o’r enw Jenkins, William, David a John. Roedd yno dad, Octavius Wheadon, a’i fab Charles. Un ar bymtheg oed oedd yr ieuengaf ar y rhestr, Evan Jenkins, halwr.[[harris]]",
    "Roedd dyn arall yn gweithio ar ei ben ei hun y noson honno. Ychydig cyn hynny y daethai William Morgan adref o fwyngloddiau Awstralia. Gofalai am injan bwmpio mewn hen wythïen, wyth deg llath i lawr ochr y siafft. Eisteddai ar focs wrth ei lamp yn darllen papur. Yna clywodd ergyd uchel. Chwythwyd y drysau aer yn ei ymyl i lawr, a thaflwyd ef lathenni gan un ohonynt.[[harris]]",
    "## Hanner Awr Wedi Deg",
    "Daeth y chwythiad i fyny’r siafft gyda mwg a llwch glo ac ysgwyd y bythynnod. Rhedodd pobl o’u gwelyau at y pwll, rhai ohonynt heb orffen gwisgo.[[harris]] Roedd caead haearn o tua hanner tunnell wedi ei chwythu i fyny i’r ffrâm uwchben y siafft, ac yno y crogai dros y geg. Roedd gwifrau’r arwyddion wedi torri.[[harris]]",
    "Tra oedd y dynion ar yr wyneb yn meddwl beth i’w wneud, clywsant lais o’r siafft. Edrychodd rhywun dros yr ymyl a gweiddi, a daeth ateb. William Morgan oedd yno.[[harris]]",
    "Gwnaed y caead haearn yn ddiogel. Yn yr oriau mân camodd pedwar dyn i’r caets: John Webb, David Williams, Thomas Griffiths a John Ace. Roedd lamp Davy gan bob un. Dri chan llath i lawr trechwyd David Williams gan yr aer drwg a adawodd y danchwa, a syrthiodd i freichiau’r dyn wrth ei ochr. Roedd y lleill bron â syrthio hefyd. Rhoesant arwydd i’w tynnu i fyny, ac ar y ffordd arosasant wrth yr hen wythïen a dod â William Morgan allan gyda hwy. Ef oedd yr unig ddyn i ddod i fyny’n fyw.[[harris]]",
    "Rhoddodd dynion eraill gynnig ar yr ail siafft, dri chan llath i lawr y cwm. Yn eu plith roedd Daniel Thomas, perchennog glofa nad oedd eto’n ddeg ar hugain oed, a aned yn Ninas. Roedd y ffordd drwodd wedi ei chau gan gerrig a choed drylliedig.[[harris,medal]]",
    "## Y Cwm yn Dod i Ddinas",
    "Bu’n glawio drwy’r dydd Mawrth. Peidiodd y gwaith yn y glofeydd cyfagos, a daeth y trenau cynnar â glowyr o’r pentrefi eraill, ac yna wragedd a mamau’r dynion.[[harris]] Safai’r dyrfa y tu ôl i’r rhwystrau yn gwylio’r olwyn yn troi. Roedd bachgen bach mewn het wellt rwygedig wedi dringo i fyny i weld y fan lle’r oedd ei dad, “where father was”.[[harris]]",
    "!! dce-porth",
    "Gwyddai’r bobl beth oedd yn bosibl, am eu bod wedi ei weld. Lai na dwy flynedd ynghynt roedd dŵr wedi torri i mewn i Lofa Tynewydd yn y Porth, filltir i ffwrdd, lle mae dwy afon Rhondda yn uno.[[tyn]] Torrodd yr achubwyr drwy dri deg wyth llath o lo, a dod â’r pum dyn olaf allan yn fyw wedi mwy nag wythnos.[[medal,harris]] Roedd William Lloyd yn un o’r rhai a anrhydeddwyd am yr achub hwnnw. Yno yr enillodd Daniel Thomas Fedal Albert.[[harris,medal]] Yn awr roedd Lloyd dan ddaear, a Thomas yn ceisio’i gyrraedd.",
    "Ond yn Ninas roedd y ddwy ffordd i mewn i’r pwll ar gau, ac roedd nwy y tu ôl i’r cerrig. Ar y dydd Mercher aeth pum dyn i lawr y siafft ag un llaw ar y caets a’r llall ar lamp, gan fod y rhodenni tywys yn hongian yn rhydd. Wedi 408 llath cawsant y gwaelod yn llawn o graig a syrthiasai.[[harris]] Ni allai neb fod yn fyw y tu hwnt iddi. Roedd y pedwar deg pedwar o geffylau yn y stablau wedi mynd gyda’r dynion.[[harris]]",
    "## Pedwar Deg Chwech o Weddwon",
    "Dridiau’n ddiweddarach gofynnodd gwraig i’r papurau newydd pam nad oedd ei gŵr ar y rhestr. Ni wyddai neb fod Charles Meade yn y pwll nes iddi hi ddweud. Cymerodd ddyddiau i gael y rhestr yn gywir, a chwe deg tri oedd y rhif yn y diwedd.[[harris]]",
    "Cyfrifodd y pwyllgor cymorth 46 o weddwon a 130 o blant.[[harris]] Gadawodd Samuel Prior o Goedymeibion wraig a chwech o blant, a’r hynaf yn ddeg oed.[[harris]] Ganed baban i wraig William Lloyd y diwrnod wedi iddo gael ei ladd. Bum wythnos yn ddiweddarach daeth gohebydd o hyd iddi yn eistedd yn wan wrth y tân, a’i phlant eraill o gwmpas ei gliniau.[[harris]]",
    "Nid oedd cronfa’r glowyr i’w helpu. Gofynnwyd i ddynion de Cymru ddechrau un, ac roeddent wedi pleidleisio yn erbyn. Hwy oedd i dalu’r arian i gyd i mewn, a’r rheolwyr oedd i’w reoli, ac nid oeddent yn ymddiried yn hynny.[[harris]]",
    "Felly ffurfiwyd pwyllgor yn Ninas, ac aeth ei weinidogion o ddrws i ddrws. Rhoddodd y Cyrnol Hunt, perchennog y lofa, £50 at yr anghenion cyntaf, a dillad i’r plant. Barnai’r pwyllgor fod angen £10,000.[[harris]] Roedd masnach yn wael ledled Prydain y gaeaf hwnnw, ac roedd pobl eisoes wedi rhoi symiau mawr wedi’r danchwa yn Abercarn. Daeth apêl Arglwydd Faer Llundain ag £857 i mewn wedi talu’r costau.[[harris]] Flwyddyn yn ddiweddarach rhoddai’r gronfa bum swllt yr wythnos i bob gweddw a hanner coron i bob plentyn.[[harris]]",
    "## Yr Arch Gyntaf",
    "Cliriodd y chwilwyr y siafft â’u dwylo. Rhaid oedd cynnal y muriau wrth fynd, gan fod tunelli o gerrig yn dal i syrthio.[[harris]] Aeth mwy na chwe wythnos heibio. Ddydd Gwener 28 Chwefror cawsant ddyn yn ymyl gwaelod y siafft, ymhlith tramiau drylliedig.[[harris]]",
    "Cludwyd arch wedi ei lapio mewn cynfas ar draws yr iard, a gwaeddodd y gwragedd a oedd yn disgwyl pan welsant beth ydoedd. Gwragedd a merched oeddent, ugain neu fwy ohonynt, a phob un wedi dod rhag ofn mai ei dyn hi oedd yno. Aeth i lawr y siafft a dynion yn sefyll o’i chwmpas, a hanner awr yn ddiweddarach tynnwyd hi i fyny.[[harris]]",
    "John Griffiths ydoedd, a weithiai ar waelod y siafft. Adnabuwyd ef wrth ei drowsus brown rhesog, yr oedd ei wraig wedi ei ddisgrifio. Cafwyd William Jenkins drannoeth. Claddwyd y ddau yn Nhonyrefail ar y Sul, a channoedd o bobl yno.[[harris]]",
    "Ym mis Mai cyraeddasant ystafell y lampau, ddeugain llath o’r siafft. Yno y gorweddai William Lloyd a Thomas Watkins, y ddau daniwr a ofalai am y sifft. Adnabuwyd hwy wrth eu dillad a’u horiorau.[[harris]]",
    "## Y Butchers’ Arms",
    "Agorodd y cwest ar 1 Mawrth yn y Butchers’ Arms ym Mhen-y-graig, gerbron y crwner, E. B. Reece. Gwyddai’r rhan fwyaf o’r rheithgor am waith pwll drostynt eu hunain.[[harris]] Eisteddai William Abraham, arweinydd y glowyr a adwaenai Cymru fel Mabon, yno dros y teuluoedd ac undeb y glowyr. Anfonodd yr Ysgrifennydd Cartref gyfreithiwr, Mr Wheelhouse, i wylio ar ran y Llywodraeth.[[report]]",
    "O ble y daethai’r nwy oedd y cwestiwn. A oedd wedi torri allan yn sydyn o’r glo, ynteu wedi bod yn crynhoi ers wythnosau mewn talcen heb ddigon o awyr? Bu’r tystion yn siarad am ddyddiau, ym mis Ebrill ac eto ym mis Mehefin.[[harris]]",
    "Rhoddodd y rheithgor ei ddyfarniad ar 5 Mehefin. Barnasant mai damwain oedd y danchwa, a bod nwy wedi torri allan yn sydyn yn neu’n agos at le o’r enw talcen Morris. Ond roedd ganddynt rywbeth arall i’w ddweud. Ychydig fisoedd ynghynt roedd tystysgrif rheolwr y lofa wedi ei hatal, a chadwyd ef yno â llawer o’i hen awdurdod. Beirniadodd y rheithgor y cwmni’n llym am hynny.[[harris]]",
    "Nid oedd Mr Wheelhouse yn cytuno â hwy am y nwy. Ysgrifennodd fod y dystiolaeth yn profi’n argyhoeddiadol iawn mai wedi ei adael i grynhoi yr oedd, ac y gellid bod wedi ei atal i raddau helaeth, “if not wholly”, os nad yn llwyr.[[report]] Dywedodd arolygydd y Llywodraeth dros y dosbarth, Thomas Wales, yr un peth yn ei adroddiad blynyddol. Pe bai gofal priodol wedi ei gymryd, meddai, ni fuasai’r trychineb wedi digwydd.[[harris]]",
    "Dygodd Alexander Macdonald, AS y glowyr, achos Dinas gerbron Tŷ’r Cyffredin ym mis Chwefror, Mehefin a Gorffennaf.[[feb,jun,jul]] Ym mis Mehefin dywedodd yr Ysgrifennydd Cartref, Assheton Cross, wrtho na ellid cyhuddo neb o dan y Ddeddf bellach. Roedd y cwest wedi para cyhyd nes bod yr amser a ganiatâi’r gyfraith wedi dod i ben. Rhag i hynny ddigwydd eto addawodd Fesur byr, fel y gallai ef ei hun orchymyn ymchwiliad i ddamwain mewn pwll.[[jun]]",
    "## Bleindiau Gwyn",
    "Drwy hyn i gyd roedd bron drigain o ddynion yn dal dan ddaear. Y gwanwyn hwnnw aeth y si ar led y codid glo cyn dod â’r meirw i fyny, a daeth tua chant o wragedd ynghyd wrth y pwll. Datganodd un ohonynt, a baban yn ei breichiau, y taflai i mewn y dyn cyntaf a feiddiai ddod â thram o lo i fyny cyn cael corff ei gŵr allan.[[harris]]",
    "Ysgrifennodd y gweddwon at yr Ysgrifennydd Cartref hefyd, ac ym mis Gorffennaf holodd Macdonald yn Nhŷ’r Cyffredin am eu cwyn fod y chwilio mor araf.[[jul]] Ym mis Awst roedd y bleindiau gwyn i lawr o hyd yn eu ffenestri, lle gallai teithwyr ar drenau’r Rhondda eu gweld.[[harris]] Aeth y rhan fwyaf o’r gweddwon i weithio ar y cynhaeaf yr haf hwnnw ar ffermydd y lofa.[[harris]]",
    "## Daniel Bach",
    "Rhoddodd rheolwyr medrus gynnig ar agor y gweithfeydd, a methu.[[medal]] Yna, ar 1 Mai 1881, cymerodd Daniel Thomas brydles y lofa.[[medal]] Daniel Bach oedd ef i bobl Dinas. Soniodd cyfaill wrtho unwaith am y peryglon yr âi iddynt er mwyn eraill. “How can I stand aside when the men are in danger?” meddai: sut y gallaf sefyll o’r neilltu pan yw’r dynion mewn perygl?[[harris]]",
    "Gallai fod wedi gyrru ei ffordd heibio i’r cwympiadau at y glo a gadael y meirw lle’r oeddent. Cloddiodd amdanynt, a thalu am y gwaith ei hun.[[harris]] Ar noson stormus ym mis Gorffennaf 1882 daeth ei ddynion ef â’u dau gyntaf i fyny, William Cross ac Isaac Martin. Safai pobl o gwmpas y tanau yn y glaw. Ni ddywedodd neb air, a’r unig synau oedd yr injan a’r storm.[[harris]]",
    "Yn yr hydref daeth ei ddynion i’r fan lle bu llawer o’r sifft wrth eu gwaith. Ddydd Sul 5 Tachwedd 1882 cludwyd deg arch dan flodau i lawr y cwm i’r fynwent yn Nhrealaw, i dir yr oedd Thomas wedi ei ddewis. Dilynodd tua chwe mil o bobl, gan ganu wrth gerdded. Emyn Cymraeg adnabyddus am groesi’r dyfroedd dyfnion oedd yr emyn. Wedi’r Porth daeth yn law trwm, ac aethant yn eu blaen.[[harris]]",
    "!! dce-trealaw",
    "Cafwyd deg arall ym mis Hydref 1883. Roedd llawer o’u siacedi’n dal i hongian lle rhoesant hwy wrth ddechrau ar eu gwaith. Gorweddai Robert Chubb a Thomas Rees, dau frawd yng nghyfraith, law yn llaw. Wythnos y bu Thomas Rees yn Ninas, ac roedd yr oriawr yn ei boced yn gyfan.[[harris]] Rhoddwyd blodau gwyllt ar yr eirch yn nhŷ’r injan, a daeth un hen dad â thorch ohonynt i’w fab.[[harris]]",
    "Daethpwyd â’r dyn olaf allan ar 21 Ionawr 1884, bum mlynedd ac wyth niwrnod wedi’r danchwa. Credid mai Jehu Hawkins, labrwr, ydoedd, am ei fod yn gwisgo esgidiau fferm o Wiltshire. Ni chafwyd byth hyd i bump ohonynt.[[harris]]",
    "## Y Garreg yn Nhrealaw",
    "Chwe diwrnod yn ddiweddarach bu tanchwa yng Nglofa’r Naval ym Mhen-y-graig, yn ymyl Dinas. Aeth Daniel Thomas i lawr i chwilio am y dynion, a lladdwyd ef gan yr aer drwg. Tri deg pump oed ydoedd.[[medal,harris]]",
    "Bu pobl yn casglu arian i ddiolch iddo am yr hyn a wnaethai yn Ninas. Defnyddiasant yr arian i godi cofeb o farmor Sisili, ar y llain yn Nhrealaw a ddewisodd ef i’r dynion. Dadorchuddiwyd hi gan yr Arglwydd Aberdâr ar 2 Hydref 1884. Dywed iddo drwy ei fedr a’i ddewrder ddod o hyd i gyrff pedwar deg naw o’r chwe deg tri.[[harris]]",
    "Caeodd pyllau Dinas yn 1893.[[harris]] Heddiw mae’r fynwent yn Nhrealaw’n gwasanaethu’r pentrefi o’i chwmpas,[[ggat]] ac mae cofeb ar safle’r lofa.[[harris]] Pan dorrwyd sylfeini fflatiau Pen Dinas ddiwedd y 1960au, cafodd y gweithwyr dram glo nad oedd neb wedi ei weld er pan gaewyd y pyllau.[[harris]]",
    "Ar 13 Ionawr 2004, gant dau ddeg pump o flynyddoedd i’r diwrnod, bu gwasanaeth yn y fynwent. Roedd dau o orwyrion Robert Chubb yno.[[harris]] Deg ar hugain oed oedd ef, yn byw yn White Rock Row, ac yn dad i bedwar o blant.[[harris]] Aethai i lawr gyda’r lleill am chwech o’r gloch, i wneud y ffordd yn ddiogel i’r dynion a ddeuai yn y bore.",
    "-> town-porth.html | Y Porth, lle mae’r ddwy Rondda’n cwrdd",
])

STORY = dict(id="dinas-colliery-explosion-1879", era="industrial", art="pit", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-lower-duffryn-colliery-explosion-1858.html", "The Lower Duffryn Colliery explosion, 1858", "Tanchwa Glofa Lower Duffryn, 1858"),
         ("story-pentre-colliery-explosion-1871.html", "The Pentre Colliery explosion, 1871", "Tanchwa Glofa Pentre, 1871"),
         ("story-morfa-colliery-explosion-1870.html", "The Morfa Colliery explosions, Port Talbot", "Tanchwaoedd Glofa Morfa, Port Talbot"),
         ("story-llanerch-colliery-explosion-1890.html", "The Llanerch Colliery explosion, 1890", "Tanchwa Glofa Llanerch, 1890"),
         ("town-porth.html", "Porth", "Y Porth"), ("story-coal.html", "Coal and the Valleys", "Glo a’r Cymoedd"), ("event-senghenydd.html", "Senghenydd, 1913", "Senghennydd, 1913"), ("town-tonypandy.html", "Tonypandy", "Tonypandy")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 13 January 1879 an explosion at Dinas Colliery in the Rhondda killed 63 men and boys of the night shift. The story of the village, the wives who would not let them be forgotten, and Daniel Thomas, who spent his own money to bring the dead home.",
  sumCy="Ar 13 Ionawr 1879 lladdodd tanchwa yng Nglofa Dinas yn y Rhondda 63 o ddynion a bechgyn y sifft nos. Hanes y pentref, y gwragedd na adawodd iddynt gael eu hanghofio, a Daniel Thomas, a wariodd ei arian ei hun i ddod â’r meirw adref.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"dinas-colliery-explosion-1879": dict(cy_slug="tanchwa-glofa-dinas-1879", picture="c:Cemetery at Trealaw - geograph.org.uk - 6530608.jpg",
    related=[], subjects=["industry"], dwb=[],
    refs=[
      (_O, "Gareth F. Harris", "The Dinas Colliery Explosions and the Heroics of Daniel Thomas", "Coalopolis Publishing, 2012, on People’s Collection Wales", "The newspaper reports of 1879 to 1884 in full, and the names of the 63.", "Adroddiadau papur newydd 1879 hyd 1884 yn llawn, ac enwau’r 63.", _HAR),
      (_O, "Mr Wheelhouse QC", "Dinas Colliery Explosion: Report on the Inquest", "Presented to Parliament, July 1879; printed in Gareth Harris’s book", "The number below ground, who was at the inquest, and where its author disagreed with the jury.", "Y nifer dan ddaear, pwy oedd yn y cwest, a lle’r oedd ei awdur yn anghytuno â’r rheithgor.", _HAR),
      (_O, "House of Commons", "Mines Regulation Act, 1872: The Dinas Mine", "Hansard, 18 February 1879, vol 243 cc1403-4", "Alexander Macdonald’s first question, five weeks after the explosion.", "Cwestiwn cyntaf Alexander Macdonald, bum wythnos wedi’r danchwa.", _FEB),
      (_O, "House of Commons", "Coal Mines: The Dinas Colliery Explosion", "Hansard, 13 June 1879, vol 246 cc1811-2", "The verdict, the time limit, and the Bill the Home Secretary promised.", "Y rheithfarn, y terfyn amser, a’r Mesur a addawodd yr Ysgrifennydd Cartref.", _JUN),
      (_O, "House of Commons", "Coal Mines: Dinas Colliery Explosion", "Hansard, 4 July 1879, vol 247 c1417", "The widows’ appeal to the Home Secretary.", "Apêl y gweddwon at yr Ysgrifennydd Cartref.", _JUL),
      (_O, "victoriacrossonline.co.uk", "Daniel Thomas AM", "Albert Medal holders", "His life, his medal, and the day he took the lease of Dinas.", "Ei fywyd, ei fedal, a’r diwrnod y cymerodd brydles Dinas.", _VC),
      (_O, "R. T. Jenkins", "Coffin, Walter (1784–1867), colliery pioneer", "Dictionary of Welsh Biography, 1959", "The farm at Dinas and the first coal there.", "Y fferm yn Ninas a’r glo cyntaf yno.", _COF),
      (_O, "Glamorgan-Gwent Archaeological Trust", "Historic Landscape Characterisation: The Rhondda", "Glamorgan-Gwent Archaeological Trust", "The large cemetery at Trealaw, for the valleys round about.", "Y fynwent fawr yn Nhrealaw, ar gyfer y cymoedd o’i chwmpas.", _GG),
      (_O, "Gareth F. Harris", "The Tynewydd Colliery Tragedy of 1877", "People’s Collection Wales", "Tynewydd, where the two rivers join, and Coffin’s line down the valley.", "Tynewydd, lle mae’r ddwy afon yn uno, a llinell Coffin i lawr y cwm.", _TYN),
    ])}
