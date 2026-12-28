"""William Jones, merchant of Hamburg, founder of the Monmouth almshouses and school: a long read (story-william-jones-monmouth-almshouses.html).

Read for this page (no Wikipedia): W. M. Warlow, A History of the Charities of William Jones, 1899 (the Haberdashers' minutes, the will, the letters patent and the statutes,
printed); the Haberdashers' Company; Victoria County History of Gloucestershire, vol. 5 (Newland); Cadw, listed buildings 2245 and 85053; Haberdashers' Monmouth School;
West Monmouth School; Lewisham Council's Telegraph Hill appraisal; GGAT and Lewis through the site's own cites.
Birthplace: Fuller (1662) and the old board in St Mary's say Monmouth; the Haberdashers and both schools say Newland, about 1545; the VCH "probably a native of Newland". Both given.
Dates: 6,000 pounds given by 5 March 1613; letters patent 19 March 1614; almshouses built summer 1614; school 1615; statutes March 1616 (the 1842 stone says 1616).
Warlow took "Stoad" for Stroud; the Haberdashers' own history gives Stade, on the Elbe, and the page follows that.
"""
from lrkit import BY2, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-wj-")
_WAR = "https://archive.org/details/ahistorychariti00warlgoog"
_HAB = "https://haberdashers.co.uk/article/our-benefactors/"
_VCH = "https://www.british-history.ac.uk/vch/glos/vol5/pp195-231"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2245"
_CADWB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=85053"
_HMS = "https://www.habsmonmouth.org/about-us/our-history/"
_WMS = "https://westmonmouthschool.org.uk/"
_LEW = "https://lewisham.gov.uk/-/media/files/imported/telegraphhillconservationareacharacterappraisal.ashx"

FIGS = {
    "wj-monnow": fig("Monmouth - Monnow Bridge.jpg", "Bob Crowther", BY2,
        "The Monnow Bridge at Monmouth. It was already old when William Jones lived in the town as a boy",
        "Pont Mynwy yn Nhrefynwy. Roedd eisoes yn hen pan oedd William Jones yn byw yn y dref yn fachgen", 1280, 856),
    "wj-newland": fig("William Jones Almshouses, Newland, Forest of Dean - geograph.org.uk - 7380876.jpg", "Ruth Sharville", SA2,
        "The William Jones almshouses at Newland, in the Forest of Dean. They were first built in 1616 and 1617 with the £5,000 that he left to the parish",
        "Elusendai William Jones yn Newland, yn Fforest y Ddena. Codwyd hwy gyntaf yn 1616 a 1617 â’r £5,000 a adawodd i’r plwyf", 640, 480),
}

CITES = dict([
    _src("war", "W. M. Warlow, 1899", "W. M. Warlow, 1899", "A History of the Charities of William Jones", "William Meyler Warlow, Bristol, 1899", "William Meyler Warlow, Bryste, 1899",
         "The minutes of the Haberdashers, the will, the letters patent, the rules, and the story of the school and almshouses to 1898.",
         "Cofnodion yr Haberdashers, yr ewyllys, y breintlythyrau, y rheolau, a hanes yr ysgol a’r elusendai hyd 1898.", _WAR),
    _src("hab", "The Haberdashers’ Company", "Cwmni’r Haberdashers", "Our Original Benefactors: William Jones", "The Haberdashers’ Company, London", "Cwmni’r Haberdashers, Llundain",
         "Born in Newland in 1545; wool and linen at Hamburg and Stade; the richest merchant there.", "Ganed yn Newland yn 1545; gwlân a lliain yn Hamburg a Stade; y marsiandïwr cyfoethocaf yno.", _HAB),
    _src("est", "Estyn, 2026", "Estyn, 2026", "Inspection Report: Haberdashers’ Monmouth School, 2026", "Estyn", "Estyn",
         "The boys’, girls’ and preparatory schools were merged in September 2024.", "Unwyd ysgolion y bechgyn a’r merched a’r ysgol baratoi ym mis Medi 2024.",
         "https://www.estyn.llyw.cymru/app/uploads/2026/03/Inspection-report-Haberdashers-Monmouth-School-2026-1.pdf"),
    _src("vch", "Victoria County History, Gloucestershire", "Victoria County History, Swydd Gaerloyw", "Newland, in A History of the County of Gloucester, volume 5", "Victoria County History, British History Online", "Victoria County History, British History Online",
         "The almshouses and the lecturer at Newland, from 1615 to 1992.", "Yr elusendai a’r darlithydd yn Newland, o 1615 hyd 1992.", _VCH),
    _src("cadw", "Cadw, listed building 2245", "Cadw, adeilad rhestredig 2245", "Jones Almshouses, Monmouth", "Cadw", "Cadw",
         "The almshouses of 1842, their stone, and the change of use in 1961.", "Elusendai 1842, eu carreg, a’r newid defnydd yn 1961.", _CADW),
    _src("cadwb", "Cadw, listed building 85053", "Cadw, adeilad rhestredig 85053", "Block between the Library and the Almshouses, Monmouth", "Cadw", "Cadw",
         "The school buildings of 1864–5 and 1895–6, and the William Jones Room.", "Adeiladau’r ysgol yn 1864–5 a 1895–6, ac Ystafell William Jones.", _CADWB),
    _src("hms", "Haberdashers’ Monmouth School", "Ysgol Haberdashers’ Trefynwy", "Our History", "Haberdashers’ Monmouth School", "Ysgol Haberdashers’ Trefynwy",
         "The founder, the two schools, and the foundation that still helps to pay for them.", "Y sylfaenydd, y ddwy ysgol, a’r sefydliad sy’n dal i helpu i dalu amdanynt.", _HMS),
    _src("wms", "West Monmouth School", "Ysgol Gorllewin Mynwy", "Our School History", "West Monmouth School, Pontypool", "Ysgol Gorllewin Mynwy, Pont-y-pŵl",
         "Opened in 1898 with money from the estate; the portrait in the headteacher’s office.", "Agorwyd yn 1898 ag arian yr ystad; y portread yn swyddfa’r pennaeth.", _WMS),
    _src("lew", "Lewisham Council, Telegraph Hill", "Cyngor Lewisham, Telegraph Hill", "Telegraph Hill Conservation Area Character Appraisal", "London Borough of Lewisham", "Bwrdeistref Lewisham, Llundain",
         "Hatcham from farmland to streets, and why the Haberdashers bought it.", "Hatcham o dir fferm i strydoedd, a pham y prynodd yr Haberdashers ef.", _LEW),
])

TITLE = "William Jones: The Lad With No Money Who Built Monmouth School"
TITLE_CY = "William Jones: Y Llanc Tlawd a Gododd Ysgol Trefynwy"

P_EN = _own([
    "On Friday the fifth of March 1613 the Haberdashers of London, meeting in their hall, were told that a member of the Company had put £6,000 into their hands. He wished them to buy land in the town of Monmouth and to build twenty houses on it for poor people, and to find a preacher. They picked two men to ride there. One was a warden of the Company, Mr Davies, and the other was the clerk, Basil Nicoll. It was to be done, says the minute, ‘with expedition’.[[war]]",
    "Six thousand pounds was more than a labourer could earn in six hundred years. A labourer had sixpence a day.[[war]] The man who had sent it was William Jones, a merchant, who had not lived in Monmouth since he was a lad. When he left, so people in the town used to say, it was because he could not pay a debt of three shillings and fourpence.[[war]]",
    "|| Who | William Jones, merchant, Haberdasher and Merchant Adventurer",
    "|| Born | About 1545, at Newland in the Forest of Dean, or at Monmouth",
    "|| Died | Hamburg, by January 1615",
    "|| Gave to Monmouth | £9,000 for twenty almshouses, a free school and a preacher",
    "|| Gave to Newland | £5,000 for almshouses and a preacher",
    "|| Trustees | The Haberdashers’ Company of London, from 1613",
    "|| Schools from his money | Monmouth, 1615; the girls’ school at Monmouth, 1892; West Monmouth at Pontypool, 1898",
    "## Ten Groats",
    "The first person to write about him was Thomas Fuller, in 1662. Fuller had asked the Recorder of Monmouth, and he was told that Jones was a native of the town, and was ‘forced out’ of it for not being able to pay ten groats. A groat was fourpence. He fled to London, and became a porter there, and after that a merchant’s agent, ‘his brains being better than his back’. ‘How had he been undone,’ Fuller asked, ‘if he had not been undone?’[[war]]",
    "Another account says that he was born four miles away, across the Wye in Gloucestershire, at Newland, in about 1545, and that he was sent into Monmouth to earn his living.[[war,wms]] The Haberdashers say Newland, and so do his schools.[[hab,hms]] The old notice of his gifts in Saint Mary’s Church called him a native of Monmouth, as Fuller did.[[war]] Both places had a share in him, and he left money to both.",
    "He had a Welsh name and Welsh relations. The son of his half-sister was parson of Caerwent. There was a cousin, Morgan Jones, living in Monmouth. The arms on his portrait are those of Sir Morgan ap Meredith, who was lord of Tredegar in the fourteenth century.[[war]]",
    "!! wj-monnow",
    "-> town-monmouth.html | Monmouth, the town in the meeting of the rivers",
    "Monmouth told another story about him for two hundred years. When he was a boy he had a pair of shoes from John King, whose shop was next to the King’s Head, and he left without paying. He came back a rich man in poor clothes, and went into the shop, and asked King if he remembered a lad called Will Jones. King did. He was owed for a pair of shoes, he said, but he believed that the lad was honest, and would have paid if he could. And after that John King had ten pounds a year for life.[[war]] No shoemaker is mentioned in the will, but the town went on telling it.",
    "## Wool for Hamburg",
    "What is certain is that he crossed the North Sea. He belonged to the Merchant Adventurers, who sold cloth to the Germans, and he lived for twenty years in Stade, a port on the Elbe, and afterwards in Hamburg. He dealt in wool and linen.[[hab,war]] Fuller says that he found a sale abroad for Welsh cottons. What had been unsaleable stuff at home, he wrote, became dainties beyond the sea.[[war]] Wales was a country of weavers, and he had found somebody to buy the cloth.",
    "-> story-wool-and-the-looms.html | Wool and the looms of Wales",
    "In 1600 the Haberdashers chose him to wear their livery. It was an honour, and he was so slow to answer that a year later they had to tell the clerk to write and ask whether he wanted it or not. He was in Germany, probably, and busy.[[war]] When he died he was said to be the richest merchant of all those who traded in Hamburg, and there was no bigger city in Germany.[[hab]]",
    "He never married, so far as the will shows.[[war]] He was a Puritan, a man of strong convictions, and he believed that a man who had been given much ought to give it back.[[hab,hms]]",
    "## The Ride to Monmouth",
    "It took four or five days to ride there from London in 1613. Mr Davies and Mr Nicoll came over the hills from the Forest of Dean and crossed the bridge over the Wye. They found a town of about two thousand people, with some of its old walls and gates still standing. The ground on their left as they came in was high and dry, with gardens on it, and it looked over the river to the south and east.[[war]]",
    "They bought it in pieces. There was a house and meadow of Moore Waters for £30, and a barn and garden belonging to a widow, Joanna Cutler, for £20. There was Hugh Mason’s house, and there was a ‘mansion house’ which cost no more than £25. The first four lots came to £100 altogether.[[war]]",
    "Then they sent for bricklayers from London, though nobody wrote down why. The men agreed to be paid by the thousand bricks. All through the summer of 1614 they worked along the side of what is now Almshouse Street, and by Michaelmas twenty small houses stood there in brick, with brick floors. In November the bricklayers, home again, were asking the Company for something extra.[[war]]",
    "Meanwhile King James had put his seal to it. The letters patent are dated 19 March 1614. They say that there shall be in Monmouth for ever an almshouse and a free grammar school, and that both shall carry the name of William Jones.[[war,hab]] The Company sent down to choose the poorest people in the town. They were to choose only eighteen. Mr Jones had written from Hamburg to say that he wished to name the other two himself.[[war]]",
    "He did not live to do it.",
    "## The Will",
    "He had reached Hamburg on the third of February 1614, and taken a lodging in the house of a man called Gorius van Bruell. On the day after Christmas he signed his will there. It has about eighty gifts in it, and they come to more than £40,000.[[war]]",
    "He had not forgotten anyone. There were nephews, nieces and cousins, and their children, some of whom were to have their money at eighteen. There was £500 for his servant, Nicholas Barr. He left £200 to the poor of Stade, where he had lived, and £50 to the orphans of Hamburg, and £50 to the English there who had come down in the world. He left £1,000 to poor preachers. His own funeral was to be ‘comely, and not prodigal’.[[war]]",
    "He left a house in the city of London, and £600, to pay for a preacher there. The sermon was given every Tuesday at noon in a church in Lothbury, and the house grew so valuable that people took to calling the post the Golden Lectureship.[[war]]",
    "Monmouth had £9,000, most of which he had already sent. It was for ‘a Preacher, a Free School, and Almes-houses for twenty poor and old distressed people, as blind and lame’. Newland had £5,000 for its poor and for a preacher. He was afraid that some of his debtors might not pay. If so, he said, everybody’s share was to be cut down, pound by pound, except for the money to Monmouth and a few small gifts. Monmouth must have the whole of it.[[war]]",
    "By the middle of January he was dead.[[war]]",
    "!! wj-newland",
    "The almshouses at Newland went up in 1616 and 1617, in a long low row beside the churchyard. Sixteen old people lived in them, and a lecturer to look after them and to preach.[[vch,war]]",
    "## A Gown at Christmas",
    "The rules for Monmouth were made in March 1616, and that is the year on the stone.[[war,cadw]] The twenty were to be old people, men and women, single, and of honest life, from the town if enough could be found there, or if not from the county. Each had a house to himself, or herself, with a garden behind. Each had half a crown a week, which was as much as a labourer got for five days’ work. Every Christmas there was a new cloth gown, and on the sleeve of it a silver badge. When one of them died the gown and badge were handed on to the next.[[war]]",
    "They were not to get drunk or haunt the alehouses, nor quarrel, and they must go to church together. A first offence cost a week’s money and a second cost a month’s, and it was shared among the others.[[war]]",
    "Some of them lived a very long time. Sarah Price died there in 1791 at a hundred and three. At fifty she had been unable to see without spectacles, but her sight came back to her as she got older. In her last days she could thread the finest needle that was made.[[war]]",
    "## Seven in the Morning",
    "The school opened in 1615. The first headmaster was called John Owen, and the usher, his assistant, was Richard Owen, a student of Jesus College, Oxford, whom the mayor and people of Monmouth had asked for. The preacher was Richard Sedgwick, who had preached to the merchants in Hamburg and came because William Jones had wished it. Twice a year he was to go into the school and examine the boys.[[war]] It was free. The boys came at seven in the morning, clean, and when it was dark they brought their own candles. They worked until eleven, and again after dinner until five. Before they went to dinner they had to turn a piece of the New Testament out of Greek or Latin.[[war]]",
    "One of the ushers, More Pye, kept a diary in 1647, in the troubles of the Civil War. His pupil Charles Herbert went off without leave and came in at bedtime, wet and covered with dirt. The next morning he was out again before Pye was up. On 30 March the townsmen and the soldiers began to pull down the round tower of the castle. And in October, when the new mayor was sworn in, the boys had three afternoons’ holiday.[[war]]",
    "-> battle-the-siege-of-raglan.html | The siege of Raglan, the summer before",
    "## The Farm at New Cross",
    "To keep all this going the Haberdashers had bought land. It was a manor called Hatcham Barnes, south-east of London: 366 acres of fields and woods, for which they paid £7,180. They let it to a farmer for £320 a year.[[war]]",
    "It nearly failed. The Company was made to lend money to the government in the Civil War, and never saw it again. In 1666 its property was burnt in the Great Fire of London. It sold the land that paid for Newland, and the money stopped.[[war]] In 1708 the mayor of Monmouth wrote to London that the old people in the almshouses had had nothing for nine weeks, and must be saved from starving. The case went through the law courts for years. In the end the judges ruled that all the rents of Hatcham belonged to Monmouth. The people of Newland came to terms with the Company, and by 1739 they were having their two shillings a week again.[[war,vch]]",
    "And then London came to Hatcham. A canal was dug across it, and after the canal there were railways. In 1801 there were 734 people living there, and in 1871 there were 17,168.[[lew]] The fields that had been let for £320 a year were bringing in more than £8,000 by 1891.[[war]] It is called New Cross now. There are long streets of houses there, on Telegraph Hill, laid out by the Haberdashers with trees along them.[[lew]] They bought that hill because a man wanted twenty poor people in Monmouth to have a roof and a garden.",
    "## Red Stone",
    "The brick houses lasted for more than two hundred years. The chimneys smoked, and the windows would not open. In 1842 they were taken down and built again in red sandstone, with six doors, five great stacks of chimneys and a stone in the gable with the name of William Jones on it.[[war,cadw]] The school was rebuilt in 1864 and 1865.[[cadwb]]",
    "There was now more money than one school needed. A girls’ school was started in a rented house in Monnow Street on 25 July 1892, and it moved to a fine new building on the Hereford road in 1897.[[war]] The western valleys of the county had their share too. In 1898 a school was opened at Pontypool, on a hill over the town. Its people still call it West Mon, and the portrait of William Jones hangs in the headteacher’s office.[[war,wms]]",
    "-> town-pontypool.html | Pontypool, the town of iron and japanware",
    "In 1961 the old people of Monmouth moved to new almshouses near by, in Whitecross Street, and the school took the red houses for itself.[[cadw]] At Newland the row beside the churchyard was still lived in. There were eleven almspeople there in 1992.[[vch]]",
    "## Still Paying",
    "The foundation in his name still helps to pay for education at Monmouth. In September 2024 the boys’ and girls’ schools were joined as one school for both, Haberdashers’ Monmouth School.[[est]] The Master of the Haberdashers has a seat on its governing committees, and members of the Company come down to visit, as Mr Davies and Mr Nicoll did.[[hms]] The Company reckons that sixty-five thousand boys and girls have been through its schools at Monmouth.[[hab]]",
    "He never saw any of it. He did not see the houses or the school, nor any of the twenty in their gowns. He arranged it by letter, from a lodging in a German port, for a small town between the Monnow and the Wye where he had once been a poor lad. Monmouth had let him go for ten groats, and he sent it nine thousand pounds.",
])

P_CY = _own([
    "Ddydd Gwener y pumed o Fawrth 1613 dywedwyd wrth Haberdashers Llundain, yn eu cyfarfod yn eu neuadd, fod aelod o’r Cwmni wedi rhoi £6,000 yn eu dwylo. Dymunai iddynt brynu tir yn nhref Trefynwy a chodi ugain o dai arno i bobl dlawd, a chael hyd i bregethwr. Dewiswyd dau ddyn i farchogaeth yno. Warden o’r Cwmni, Mr Davies, oedd y naill, a’r clerc, Basil Nicoll, oedd y llall. Roedd i’w wneud ar fyrder, medd y cofnod.[[war]]",
    "Roedd chwe mil o bunnoedd yn fwy nag y gallai labrwr ei ennill mewn chwe chan mlynedd. Chwe cheiniog y dydd a gâi labrwr.[[war]] William Jones a’i hanfonodd, marsiandïwr na fu’n byw yn Nhrefynwy er pan oedd yn llanc. Pan adawodd, yn ôl yr hyn a ddywedid yn y dref, y rheswm oedd na allai dalu dyled o dri swllt a phedair ceiniog.[[war]]",
    "|| Pwy | William Jones, marsiandïwr, Haberdasher a Merchant Adventurer",
    "|| Ganed | Tua 1545, yn Newland yn Fforest y Ddena, neu yn Nhrefynwy",
    "|| Bu farw | Hamburg, erbyn Ionawr 1615",
    "|| Rhodd i Drefynwy | £9,000 at ugain elusendy, ysgol rydd a phregethwr",
    "|| Rhodd i Newland | £5,000 at elusendai a phregethwr",
    "|| Ymddiriedolwyr | Cwmni’r Haberdashers, Llundain, o 1613",
    "|| Ysgolion o’i arian | Trefynwy, 1615; ysgol y merched yn Nhrefynwy, 1892; Gorllewin Mynwy ym Mhont-y-pŵl, 1898",
    "## Deg Grôt",
    "Y cyntaf i ysgrifennu amdano oedd Thomas Fuller, yn 1662. Holodd Fuller Gofiadur Trefynwy, a chael gwybod mai brodor o’r dref oedd Jones, a’i fod wedi’i yrru ohoni am na allai dalu deg grôt. Pedair ceiniog oedd grôt. Ffodd i Lundain, a bod yn borthor yno, ac wedyn yn asiant i farsiandïwr, gan fod ei ymennydd, meddai Fuller, yn well na’i gefn. Oni bai iddo gael ei ddifetha, gofynnodd, oni fyddai wedi’i ddifetha?[[war]]",
    "Dywed hanes arall iddo gael ei eni bedair milltir i ffwrdd, dros afon Gwy yn Swydd Gaerloyw, yn Newland, tua 1545, a’i anfon i Drefynwy i ennill ei fywoliaeth.[[war,wms]] Newland a ddywed yr Haberdashers, a’i ysgolion hefyd.[[hab,hms]] Brodor o Drefynwy y’i galwyd yn yr hen hysbysiad am ei roddion yn Eglwys y Santes Fair, fel y gwnaeth Fuller.[[war]] Roedd gan y ddau le gyfran ynddo, a gadawodd arian i’r ddau.",
    "Enw Cymreig oedd ganddo, a pherthnasau yng Nghymru. Person Caer-went oedd mab ei hanner chwaer. Roedd cefnder iddo, Morgan Jones, yn byw yn Nhrefynwy. Yr arfau ar ei bortread yw rhai Syr Morgan ap Maredudd, arglwydd Tredegar yn y bedwaredd ganrif ar ddeg.[[war]]",
    "!! wj-monnow",
    "-> town-monmouth.html | Trefynwy, y dref yng nghymer yr afonydd",
    "Bu Trefynwy’n adrodd stori arall amdano am ddau gan mlynedd. Pan oedd yn fachgen cafodd bâr o esgidiau gan John King, yr oedd ei siop drws nesaf i’r King’s Head, a gadawodd heb dalu. Daeth yn ôl yn ddyn cyfoethog mewn dillad tlawd, a mynd i’r siop, a gofyn i King a oedd yn cofio llanc o’r enw Will Jones. Oedd. Roedd arno arian iddo am bâr o esgidiau, meddai, ond credai mai llanc gonest ydoedd, ac y byddai wedi talu pe gallai. Ac wedi hynny cafodd John King ddecpunt y flwyddyn am ei oes.[[war]] Nid oes sôn am yr un crydd yn yr ewyllys, ond daliodd y dref i’w hadrodd.",
    "## Gwlân i Hamburg",
    "Yr hyn sy’n sicr yw iddo groesi Môr y Gogledd. Perthynai i’r Merchant Adventurers, a werthai frethyn i’r Almaenwyr, a bu’n byw am ugain mlynedd yn Stade, porthladd ar afon Elbe, ac wedyn yn Hamburg. Gwlân a lliain oedd ei nwyddau.[[hab,war]] Dywed Fuller iddo gael marchnad dramor i frethyn Cymru, y ‘Welsh cottons’. Aeth yr hyn na ellid ei werthu gartref, ysgrifennodd, yn ddanteithion y tu hwnt i’r môr.[[war]] Gwlad o wehyddion oedd Cymru, ac roedd ef wedi dod o hyd i rywun i brynu’r brethyn.",
    "-> story-wool-and-the-looms.html | Gwlân a gwyddiau Cymru",
    "Yn 1600 dewisodd yr Haberdashers ef i wisgo’u lifrai. Roedd yn anrhydedd, a bu mor araf yn ateb nes bod yn rhaid iddynt ddweud wrth y clerc, flwyddyn yn ddiweddarach, am ysgrifennu ato i ofyn a oedd am ei chael ai peidio. Yn yr Almaen yr oedd, mae’n debyg, ac yn brysur.[[war]] Pan fu farw dywedid mai ef oedd y marsiandïwr cyfoethocaf o bawb a fasnachai yn Hamburg, ac nid oedd dinas fwy yn yr Almaen.[[hab]]",
    "Ni phriododd erioed, hyd y dengys yr ewyllys.[[war]] Piwritan oedd ef, dyn cryf ei argyhoeddiad, a chredai y dylai dyn a gafodd lawer roi’n ôl.[[hab,hms]]",
    "## Y Daith i Drefynwy",
    "Pedwar neu bum niwrnod a gymerai i farchogaeth yno o Lundain yn 1613. Daeth Mr Davies a Mr Nicoll dros y bryniau o Fforest y Ddena a chroesi’r bont dros afon Gwy. Cawsant dref o ryw ddwy fil o bobl, a rhai o’i hen furiau a’i phyrth yn dal i sefyll. Roedd y tir ar y chwith wrth ddod i mewn yn uchel ac yn sych, a gerddi arno, ac edrychai dros yr afon tua’r de a’r dwyrain.[[war]]",
    "Prynasant ef fesul darn. Roedd tŷ a dôl Moore Waters am £30, ac ysgubor a gardd gwraig weddw, Joanna Cutler, am £20. Roedd tŷ Hugh Mason, ac roedd ‘mansion house’ na chostiodd ond £25. Daeth y pedwar darn cyntaf i £100 gyda’i gilydd.[[war]]",
    "Yna anfonasant i Lundain am fricwyr, er na chofnododd neb paham. Cytunodd y dynion i gael eu talu fesul mil o frics. Drwy gydol haf 1614 buont wrthi ar hyd ochr y stryd a elwir heddiw yn Almshouse Street, ac erbyn Gŵyl Fihangel safai ugain o dai bychain yno o fric, â lloriau bric. Ym mis Tachwedd roedd y bricwyr, gartref unwaith eto, yn gofyn i’r Cwmni am rywbeth yn ychwanegol.[[war]]",
    "Yn y cyfamser roedd y Brenin Iago wedi rhoi ei sêl arno. Dyddiad y breintlythyrau yw 19 Mawrth 1614. Dywedant y bydd yn Nhrefynwy am byth elusendy ac ysgol ramadeg rydd, ac y bydd y ddau’n dwyn enw William Jones.[[war,hab]] Anfonodd y Cwmni rai i lawr i ddewis pobl dlotaf y dref. Dim ond deunaw yr oeddent i’w dewis. Roedd Mr Jones wedi ysgrifennu o Hamburg i ddweud ei fod am enwi’r ddau arall ei hun.[[war]]",
    "Ni chafodd fyw i wneud hynny.",
    "## Yr Ewyllys",
    "Roedd wedi cyrraedd Hamburg ar y trydydd o Chwefror 1614, a chymryd llety yn nhŷ dyn o’r enw Gorius van Bruell. Y diwrnod wedi’r Nadolig llofnododd ei ewyllys yno. Mae tuag wyth deg o roddion ynddi, a deuant i fwy na £40,000.[[war]]",
    "Nid oedd wedi anghofio neb. Roedd neiaint, nithoedd a chefndryd, a’u plant, a rhai ohonynt i gael eu harian yn ddeunaw oed. Roedd £500 i’w was, Nicholas Barr. Gadawodd £200 i dlodion Stade, lle buasai’n byw, a £50 i blant amddifad Hamburg, a £50 i’r Saeson yno a oedd wedi mynd yn dlawd. Gadawodd £1,000 i bregethwyr tlawd. Roedd ei angladd ei hun i fod yn weddus, ac nid yn wastraffus.[[war]]",
    "Gadawodd dŷ yn ninas Llundain, a £600, i dalu am bregethwr yno. Rhoddid y bregeth am hanner dydd bob dydd Mawrth mewn eglwys yn Lothbury, ac aeth y tŷ mor werthfawr nes i bobl ddechrau galw’r swydd yn ‘Golden Lectureship’, y Ddarlithyddiaeth Aur.[[war]]",
    "Cafodd Trefynwy £9,000, ac roedd wedi anfon y rhan fwyaf ohono’n barod. At bregethwr yr oedd, ac ysgol rydd, ac elusendai i ugain o bobl dlawd, hen a thrallodus, megis deillion a chloffion. Cafodd Newland £5,000 at ei thlodion ac at bregethwr. Ofnai na fyddai rhai o’i ddyledwyr yn talu. Os felly, meddai, roedd cyfran pawb i’w thorri, bunt wrth bunt, ac eithrio’r arian i Drefynwy a rhai rhoddion bychain. Rhaid i Drefynwy gael y cwbl.[[war]]",
    "Erbyn canol Ionawr roedd wedi marw.[[war]]",
    "!! wj-newland",
    "Codwyd yr elusendai yn Newland yn 1616 a 1617, yn rhes hir, isel wrth ochr y fynwent. Roedd un ar bymtheg o hen bobl yn byw ynddynt, a darlithydd i ofalu amdanynt ac i bregethu.[[vch,war]]",
    "## Gŵn Adeg y Nadolig",
    "Gwnaed rheolau Trefynwy ym Mawrth 1616, a dyna’r flwyddyn sydd ar y garreg.[[war,cadw]] Hen bobl oedd yr ugain i fod, yn ddynion a merched, yn sengl ac yn onest eu buchedd, o’r dref os ceid digon yno, ac os na cheid, o’r sir. Câi pob un dŷ iddo’i hun, neu iddi’i hun, a gardd y tu ôl iddo. Câi pob un hanner coron yr wythnos, sef cymaint ag a gâi labrwr am bum niwrnod o waith. Bob Nadolig roedd gŵn brethyn newydd, a bathodyn arian ar ei lawes. Pan fyddai un ohonynt farw âi’r gŵn a’r bathodyn i’r nesaf.[[war]]",
    "Nid oeddent i feddwi na mynychu’r tafarnau, na chweryla, ac roedd yn rhaid iddynt fynd i’r eglwys gyda’i gilydd. Costiai’r drosedd gyntaf arian wythnos a’r ail arian mis, a rhennid ef rhwng y lleill.[[war]]",
    "Bu rhai ohonynt fyw’n hir iawn. Bu Sarah Price farw yno yn 1791 yn gant a thair oed. Yn hanner cant ni allai weld heb sbectol, ond daeth ei golwg yn ôl wrth iddi heneiddio. Yn ei dyddiau olaf gallai roi edau yn y nodwydd feinaf a wneid.[[war]]",
    "## Saith o’r Gloch y Bore",
    "Agorodd yr ysgol yn 1615. John Owen oedd enw’r prifathro cyntaf, a’i gynorthwyydd oedd Richard Owen, myfyriwr o Goleg Iesu, Rhydychen, y gofynnodd maer a phobl Trefynwy amdano. Y pregethwr oedd Richard Sedgwick, a fuasai’n pregethu i’r marsiandïwyr yn Hamburg ac a ddaeth am mai dyna oedd dymuniad William Jones. Ddwywaith y flwyddyn roedd i fynd i’r ysgol a holi’r bechgyn.[[war]] Roedd yn rhad ac am ddim. Deuai’r bechgyn am saith y bore, yn lân, a phan fyddai’n dywyll deuent â’u canhwyllau eu hunain. Gweithient hyd un ar ddeg, ac eto ar ôl cinio hyd bump. Cyn mynd i ginio roedd yn rhaid iddynt gyfieithu darn o’r Testament Newydd o’r Roeg neu’r Lladin.[[war]]",
    "Cadwodd un o’r athrawon cynorthwyol, More Pye, ddyddiadur yn 1647, yn helyntion y Rhyfel Cartref. Aeth ei ddisgybl Charles Herbert allan heb ganiatâd a dod i mewn adeg gwely, yn wlyb ac yn faw drosto. Fore trannoeth roedd allan eto cyn i Pye godi. Ar 30 Mawrth dechreuodd gwŷr y dref a’r milwyr dynnu tŵr crwn y castell i lawr. Ac ym mis Hydref, pan dyngodd y maer newydd ei lw, cafodd y bechgyn dri phrynhawn o wyliau.[[war]]",
    "-> battle-the-siege-of-raglan.html | Gwarchae Rhaglan, yr haf cynt",
    "## Y Fferm yn New Cross",
    "I gynnal hyn oll roedd yr Haberdashers wedi prynu tir. Maenor o’r enw Hatcham Barnes oedd hi, i’r de-ddwyrain o Lundain: 366 erw o gaeau a choed, a thalasant £7,180 amdani. Gosodasant hi i ffermwr am £320 y flwyddyn.[[war]]",
    "Bu bron i’r cyfan fethu. Gorfodwyd y Cwmni i fenthyg arian i’r llywodraeth yn y Rhyfel Cartref, ac ni welodd ef byth eto. Yn 1666 llosgwyd ei eiddo yn Nhân Mawr Llundain. Gwerthodd y tir a dalai am Newland, a daeth yr arian i ben.[[war]] Yn 1708 ysgrifennodd maer Trefynwy i Lundain fod yr hen bobl yn yr elusendai heb gael dim ers naw wythnos, a bod yn rhaid eu hachub rhag newynu. Bu’r achos drwy’r llysoedd am flynyddoedd. Yn y diwedd dyfarnodd y barnwyr mai i Drefynwy y perthynai holl renti Hatcham. Daeth pobl Newland i delerau â’r Cwmni, ac erbyn 1739 roeddent yn cael eu deuswllt yr wythnos unwaith eto.[[war,vch]]",
    "Ac yna daeth Llundain i Hatcham. Torrwyd camlas ar ei thraws, ac ar ôl y gamlas daeth rheilffyrdd. Yn 1801 roedd 734 o bobl yn byw yno, ac yn 1871 roedd 17,168.[[lew]] Roedd y caeau a osodwyd am £320 y flwyddyn yn dwyn mwy na £8,000 i mewn erbyn 1891.[[war]] New Cross yw’r enw arno heddiw. Mae strydoedd hir o dai yno, ar Telegraph Hill, a gynlluniwyd gan yr Haberdashers â choed ar eu hyd.[[lew]] Prynasant y bryn hwnnw am fod dyn am i ugain o dlodion Trefynwy gael to a gardd.",
    "## Carreg Goch",
    "Parhaodd y tai bric am fwy na dau gan mlynedd. Mygai’r simneiau, ac nid agorai’r ffenestri. Yn 1842 tynnwyd hwy i lawr a’u hailgodi mewn tywodfaen coch, â chwe drws, pum corn simnai mawr a charreg yn y talcen ag enw William Jones arni.[[war,cadw]] Ailgodwyd yr ysgol yn 1864 a 1865.[[cadwb]]",
    "Roedd mwy o arian yn awr nag yr oedd ei angen ar un ysgol. Dechreuwyd ysgol i ferched mewn tŷ rhent yn Monnow Street ar 25 Gorffennaf 1892, a symudodd i adeilad newydd hardd ar ffordd Henffordd yn 1897.[[war]] Cafodd cymoedd gorllewinol y sir eu cyfran hefyd. Yn 1898 agorwyd ysgol ym Mhont-y-pŵl, ar fryn uwchlaw’r dref. ‘West Mon’ yw hi i’w phobl o hyd, ac mae portread William Jones ar y wal yn swyddfa’r pennaeth.[[war,wms]]",
    "-> town-pontypool.html | Pont-y-pŵl, tref yr haearn a’r gwaith japan",
    "Yn 1961 symudodd hen bobl Trefynwy i elusendai newydd gerllaw, yn Whitecross Street, a chymerodd yr ysgol y tai cochion iddi ei hun.[[cadw]] Yn Newland roedd pobl yn byw o hyd yn y rhes wrth y fynwent. Roedd un ar ddeg yno yn 1992.[[vch]]",
    "## Yn Dal i Dalu",
    "Mae’r sefydliad yn ei enw yn dal i helpu i dalu am addysg yn Nhrefynwy. Ym mis Medi 2024 unwyd ysgolion y bechgyn a’r merched yn un ysgol i’r ddau, Haberdashers’ Monmouth School.[[est]] Mae gan Feistr yr Haberdashers sedd ar ei phwyllgorau llywodraethu, a daw aelodau’r Cwmni i lawr i ymweld, fel y gwnaeth Mr Davies a Mr Nicoll.[[hms]] Yn ôl amcangyfrif y Cwmni bu pum mil a thrigain o fechgyn a merched drwy ei ysgolion yn Nhrefynwy.[[hab]]",
    "Ni welodd ef ddim o hyn. Ni welodd na’r tai na’r ysgol, na’r un o’r ugain yn eu gynau. Trefnodd y cwbl drwy lythyr, o lety mewn porthladd yn yr Almaen, i dref fechan rhwng Mynwy a Gwy lle buasai unwaith yn llanc tlawd. Roedd Trefynwy wedi gadael iddo fynd am ddeg grôt, ac anfonodd yntau naw mil o bunnoedd iddi.",
])

STORY = dict(id="william-jones-monmouth-almshouses", era="tudor", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-monmouth.html", "Monmouth", "Trefynwy"), ("town-pontypool.html", "Pontypool", "Pont-y-pŵl"),
         ("story-wool-and-the-looms.html", "Wool and the looms", "Gwlân a’r gwyddiau")],
  en=TITLE, cy=TITLE_CY,
  sumEn="A lad left Monmouth, it was said, because he could not pay ten groats. He grew rich selling cloth in Hamburg, and in 1613 he sent £6,000 home. The story of William Jones, his almshouses, his school, and the London farm that paid for them.",
  sumCy="Gadawodd llanc Drefynwy, meddid, am na allai dalu deg grôt. Aeth yn gyfoethog yn gwerthu brethyn yn Hamburg, ac yn 1613 anfonodd £6,000 adref. Hanes William Jones, ei elusendai, ei ysgol, a’r fferm yn Llundain a dalodd amdanynt.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"william-jones-monmouth-almshouses": dict(cy_slug="william-jones-elusendai-trefynwy", picture="c:Monmouth - Monnow Bridge.jpg",
    related=[], subjects=["buildings"], dwb=[],
    refs=[
      (_B, "William Meyler Warlow", "A History of the Charities of William Jones (Founder of the ‘Golden Lectureship’ in London), at Monmouth and Newland", "Bristol, 1899",
       "The Haberdashers’ minutes, the will and the rules, printed in full.", "Cofnodion yr Haberdashers, yr ewyllys a’r rheolau, wedi’u hargraffu’n llawn.", _WAR),
      (_O, "The Haberdashers’ Company", "Our Original Benefactors: William Jones", "haberdashers.co.uk",
       "The merchant of Stade and Hamburg.", "Marsiandïwr Stade a Hamburg.", _HAB),
      (_B, "Victoria County History", "Newland, in A History of the County of Gloucester, volume 5", "Oxford, 1996; British History Online",
       "The almshouses at Newland.", "Yr elusendai yn Newland.", _VCH),
      (_O, "Cadw", "Jones Almshouses (part of Monmouth Boys School)", "Listed building 2245",
       "The almshouses of 1842.", "Elusendai 1842.", _CADW),
      (_O, "Cadw", "Block between the Library and the Almshouses", "Listed building 85053",
       "The school buildings.", "Adeiladau’r ysgol.", _CADWB),
      (_W, "Haberdashers’ Monmouth School", "Our History", "habsmonmouth.org",
       "The schools at Monmouth.", "Yr ysgolion yn Nhrefynwy.", _HMS),
      (_W, "West Monmouth School", "Our School History", "westmonmouthschool.org.uk",
       "The school at Pontypool.", "Yr ysgol ym Mhont-y-pŵl.", _WMS),
      (_O, "London Borough of Lewisham", "Telegraph Hill Conservation Area Character Appraisal", "lewisham.gov.uk",
       "How Hatcham became New Cross.", "Sut y daeth Hatcham yn New Cross.", _LEW),
    ])}
