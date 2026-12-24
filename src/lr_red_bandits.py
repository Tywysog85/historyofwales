"""The Red Bandits of Mawddwy, Gwylliaid Cochion Mawddwy: a long read
(story-red-bandits-of-mawddwy.html, /en/long-reads/red-bandits-of-mawddwy, /cy/erthyglau/gwylliaid-cochion-mawddwy).

Read for this page (no Wikipedia): Robert Vaughan of Hengwrt's account of the killing (great-grandson of the Baron; printed by T. A. Glenn,
Welsh Founders of Pennsylvania, copied at thesignsofthetimes.com.au); Pennant, Tours in Wales ii, 222–229; Sir John Wynn, History of the Gwydir
Family, pp. 62–63; the Act of 1535 (Bowen, Statutes of Wales); J. E. Lloyd in the DNB; the Dictionary of Welsh Biography (Lewis Owen, Robert Vaughan,
John Davies); Yorke, Royal Tribes, 1887; Archaeologia Cambrensis 1854, pp. 119–121; Elias Owen, Welsh Folk-Lore; Cymru Fu; Borrow, Wild Wales;
Cadw 4757 (Brigands Inn); the Dinas Mawddwy walks page (Cwm Dugoed).
Dates: killed 12 October 1555 (DWB); the DNB has the 11th, Vaughan "about alhallowtide". Christmas Eve 1554: Elias Owen, and Owen was sheriff in 1554–5;
the 1534 of a letter in Arch. Camb. 1854 is a slip. Vaughan, the nearest witness, has him on his way home from the assizes; Pennant has him going.
The four names are from the Dinas Mawddwy page only.
"""
from lrkit import PD, SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gwm-")
_VAU = "https://thesignsofthetimes.com.au/44/693069.htm"
_PEN = "https://archive.org/details/toursinwales02penn"
_GWY = "https://archive.org/details/historyofgwydirf00wynn"
_STA = "https://archive.org/details/statutesofwales00wale"
_DNB = "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Owen,_Lewis_(d.1555)"
_DWB = "https://biography.wales/article/s-OWEN-LEW-1555"
_DWV = "https://biography.wales/article/s-VAUG-ROB-1592"
_DWD = "https://biography.wales/article/s-DAVI-JOH-1567"
_YOR = "https://archive.org/details/cu31924028051765"
_ARC = "https://archive.org/details/sim_archaeologia-cambrensis_1854-04_5_18"
_EOW = "https://www.gutenberg.org/ebooks/20096"
_CAD = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4757"
_BOR = "https://www.gutenberg.org/ebooks/648"
_CFU = "https://archive.org/details/cymrufuyncynwysh00foul"
_WAL = "https://dinasmawddwy.co.uk/walks/dugoed-a-clywedog/"

FIGS = {
    "gwm-llanymawddwy": fig("Llanymawddwy Church - 2007-08-27.jpg", "Voice of Clam", PD,
        "The church of Saint Tydecho at Llanymawddwy, in the long valley of Mawddwy",
        "Eglwys Tydecho Sant yn Llanymawddwy, yn nyffryn hir Mawddwy", 1280, 960),
    "gwm-gwydir": fig("Castell Gwydir Castle, Llanrwst, Cymru (Wales) 10.jpg", "Llywelyn2000", SA4,
        "Gwydir, near Llanrwst, the home of John Wynn ap Maredudd, who rode with Baron Owen",
        "Gwydir, ger Llanrwst, cartref John Wynn ap Maredudd, a farchogodd gyda’r Barwn Owen", 1280, 960),
    "gwm-mallwyd": fig("St Tydechos Church, Mallwyd (geograph 2406369).jpg", "Bill Boaden", SA2,
        "Saint Tydecho’s Church, Mallwyd, below the valley of the Dugoed",
        "Eglwys Tydecho Sant, Mallwyd, islaw cwm y Dugoed", 3872, 2592),
}

CITES = dict([
    _src("vau", "Robert Vaughan of Hengwrt", "Robert Vaughan o’r Hengwrt", "The murder of Baron Lewis Owen",
         "Robert Vaughan (c. 1592–1667), printed in T. A. Glenn, Welsh Founders of Pennsylvania, pp. 50–51",
         "Robert Vaughan (tua 1592–1667), argraffwyd yn T. A. Glenn, Welsh Founders of Pennsylvania, tt. 50–51",
         "The killing told by the Baron’s own great-grandson: the errand, the felled trees, the arrows and the thirty wounds.",
         "Hanes y lladd gan or-ŵyr y Barwn ei hun: y neges, y coed a gwympwyd, y saethau a’r deg clwyf ar hugain.", _VAU),
    _src("pen", "Pennant, Tours in Wales", "Pennant, Tours in Wales", "Tours in Wales, vol. ii, pp. 219–229",
         "Thomas Pennant, ed. John Rhys, Caernarvon, 1883", "Thomas Pennant, gol. John Rhys, Caernarfon, 1883",
         "Dinas Mawddwy and its great fetter, the bandits, the Christmas Eve raid, the scythes in the chimneys and the compact at the pass.",
         "Dinas Mawddwy a’i llyffethair fawr, y gwylliaid, cyrch Noswyl Nadolig, y pladuriau yn y simneiau a’r cytundeb ar y bwlch.", _PEN),
    _src("gwy", "Sir John Wynn, Gwydir Family", "Syr John Wynn, Gwydir Family", "The History of the Gwydir Family, pp. 62–63",
         "Sir John Wynn of Gwydir (1553–1627), Oswestry, 1878", "Syr John Wynn o Wydir (1553–1627), Croesoswallt, 1878",
         "The five-pound custom by which a killer’s friends could buy him free, used in Mawddwy too.",
         "Yr arfer pum punt a adawai i gyfeillion lleiddiad brynu ei ryddid, ym Mawddwy hefyd.", _GWY),
    _src("sta", "The Act of 1535", "Deddf 1535", "27 Henry VIII, c. 26, in The Statutes of Wales",
         "ed. Ivor Bowen, London, 1908", "gol. Ivor Bowen, Llundain, 1908",
         "Why the Marcher lordships were ended, and the clause that joined ‘Mouthway’ to Merioneth.",
         "Pam y daeth arglwyddiaethau’r Mers i ben, a’r cymal a gysylltodd ‘Mouthway’ â Meirionnydd.", _STA),
    _src("dnb", "J. E. Lloyd on Lewis Owen", "J. E. Lloyd ar Lewis Owen", "Owen, Lewis (d. 1555)",
         "John Edward Lloyd, Dictionary of National Biography, vol. 42, 1895", "John Edward Lloyd, Dictionary of National Biography, cyf. 42, 1895",
         "His offices, his house at Dolgellau, the raid, his death and his eleven children.",
         "Ei swyddi, ei dŷ yn Nolgellau, y cyrch, ei farw a’i un plentyn ar ddeg.", _DNB),
    _src("dwb", "Dictionary of Welsh Biography: Lewis Owen", "Y Bywgraffiadur Cymreig: Lewis Owen", "Owen, Lewis (‘Baron Owen’; died 1555), judge",
         "R. T. Jenkins, Dictionary of Welsh Biography", "R. T. Jenkins, Y Bywgraffiadur Cymreig",
         "Sheriff in 1545–6 and 1554–5, killed on 12 October 1555, and the families that came from him.",
         "Siryf yn 1545–6 ac 1554–5, lladdwyd ar 12 Hydref 1555, a’r teuluoedd a ddaeth ohono.", _DWB),
    _src("dwv", "Dictionary of Welsh Biography: Robert Vaughan", "Y Bywgraffiadur Cymreig: Robert Vaughan", "Vaughan, Robert (1592?–1667), antiquary",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "The great library of Hengwrt, and his descent from Baron Owen.", "Llyfrgell fawr yr Hengwrt, a’i ddisgyniad o’r Barwn Owen.", _DWV),
    _src("dwd", "Dictionary of Welsh Biography: John Davies", "Y Bywgraffiadur Cymreig: John Davies", "Davies, John (c. 1567–1644), of Mallwyd",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "The rector of Mallwyd, who married a granddaughter of Baron Owen.", "Rheithor Mallwyd, a briododd wyres i’r Barwn Owen.", _DWD),
    _src("yor", "Yorke, Royal Tribes of Wales", "Yorke, Royal Tribes of Wales", "The Royal Tribes of Wales, pp. 113–114",
         "Philip Yorke, ed. Richard Williams, Liverpool, 1887", "Philip Yorke, gol. Richard Williams, Lerpwl, 1887",
         "John Wynn ap Maredudd, grandfather of Sir John, and what became of the Baron’s house.",
         "John Wynn ap Maredudd, taid Syr John, a hynt tŷ’r Barwn.", _YOR),
    _src("arc", "Archaeologia Cambrensis, 1854", "Archaeologia Cambrensis, 1854", "On the permanence of races in this country",
         "Archaeologia Cambrensis, April 1854, pp. 119–121", "Archaeologia Cambrensis, Ebrill 1854, tt. 119–121",
         "Letters from Montgomeryshire: the scythes still in the chimneys, and a family of the bandits’ blood at Llangurig.",
         "Llythyrau o sir Drefaldwyn: y pladuriau yn y simneiau o hyd, a theulu o waed y gwylliaid yn Llangurig.", _ARC),
    _src("eow", "Elias Owen, Welsh Folk-Lore", "Elias Owen, Welsh Folk-Lore", "Welsh Folk-Lore, pp. 25–26",
         "Elias Owen, Oswestry and Wrexham, 1896", "Elias Owen, Croesoswallt a Wrecsam, 1896",
         "Christmas Eve 1554, the mother’s words in Cymraeg, and the vicar who knew the spot.",
         "Noswyl Nadolig 1554, geiriau’r fam yn Gymraeg, a’r ficer a wyddai’r fan.", _EOW),
    _src("bor", "George Borrow, Wild Wales", "George Borrow, Wild Wales", "Wild Wales",
         "George Borrow, London, 1862; his journey of 1854", "George Borrow, Llundain, 1862; ei daith yn 1854",
         "The old man on the road, the eagle and the red-haired robbers.", "Yr hen ŵr ar y ffordd, yr eryr a’r lladron gwallt coch.", _BOR),
    _src("cfu", "Cymru Fu", "Cymru Fu", "Cymru Fu: ‘Gwylliaid Cochion Mawddwy’ and ‘Y Crochan Coel’",
         "Hughes and Son, Wrexham, 1862–64", "Hughes a’i Fab, Wrecsam, 1862–64",
         "The story in Cymraeg, and the poet Nicander reading it to his family.", "Yr hanes yn Gymraeg, a’r bardd Nicander yn ei ddarllen i’w deulu.", _CFU, lang="cy"),
    _src("cad", "Cadw, Brigands Inn", "Cadw, Brigands Inn", "Brigands Inn, Mallwyd",
         "Cadw, listed building report 4757", "Cadw, adroddiad adeilad rhestredig 4757",
         "The old coaching inn at Mallwyd and its names.", "Hen dafarn y goets fawr ym Mallwyd a’i henwau.", _CAD),
    _src("wal", "Dinas Mawddwy, Cwm Dugoed walk", "Dinas Mawddwy, taith Cwm Dugoed", "Cwm Dugoed and Clywedog Path",
         "The community of Dinas Mawddwy, walks and trails", "Cymuned Dinas Mawddwy, teithiau cerdded",
         "The places on the ground, four of the men by name, and what the valley remembers.",
         "Y lleoedd ar y tir, pedwar o’r gwŷr wrth eu henwau, a’r hyn y mae’r cwm yn ei gofio.", _WAL),
])

TITLE = "The Red Bandits of Mawddwy and the Christmas Eve Raid"
TITLE_CY = "Gwylliaid Cochion Mawddwy a Chyrch Noswyl Nadolig"

_T = [
 ("On Christmas Eve 1554 armed men went up into the dark woods above Mallwyd.[[eow]] They were led by a judge from Dolgellau and a squire from Gwydir, and before the night was out they had more than eighty prisoners.[[pen]] Less than ten months later the judge rode home through the same woods. Long trees lay across the road.[[vau]]",
  "Ar Noswyl Nadolig 1554 aeth gwŷr arfog i fyny i’r coed tywyll uwchben Mallwyd.[[eow]] Barnwr o Ddolgellau ac uchelwr o Wydir oedd yn eu harwain, a chyn i’r nos ddod i ben roedd ganddynt dros bedwar ugain o garcharorion.[[pen]] Lai na deng mis yn ddiweddarach marchogodd y barnwr adref drwy’r un coed. Roedd coed hirion ar draws y ffordd.[[vau]]"),
 ("The men who had felled them were the Gwylliaid Cochion Mawddwy, the Red Bandits of Mawddwy. They are among the most famous outlaws in Wales, and the fields and farms around Mallwyd still keep their story.",
  "Gwylliaid Cochion Mawddwy oedd y gwŷr a’u cwympodd. Maent ymhlith herwyr enwocaf Cymru, ac mae’r caeau a’r ffermydd o gwmpas Mallwyd yn dal i gadw eu hanes."),
 ("## A Country Behind the Mountains", "## Gwlad y Tu Ôl i’r Mynyddoedd"),
 ("Mawddwy is the country at the head of the River Dyfi, under the Aran mountains. In the 18th century Thomas Pennant came down into it over a high pass and found a valley seven or eight miles long, so narrow that it scarcely had room for a meadow at the bottom. The hills were green to the top. The people brought their peat down from the heights on sledges, going in front to hold the load back.[[pen]]",
  "Mawddwy yw’r wlad ym mlaenau afon Dyfi, dan fynyddoedd yr Aran. Yn y 18fed ganrif daeth Thomas Pennant i lawr iddi dros fwlch uchel a chael dyffryn saith neu wyth milltir o hyd, mor gul fel mai prin roedd lle i ddôl ar ei waelod. Roedd y bryniau’n las hyd eu copaon. Dôi’r bobl â’u mawn i lawr o’r uchelderau ar geir llusg, gan fynd o’u blaen i ddal y llwyth yn ôl.[[pen]]"),
 ("!! gwm-llanymawddwy", "!! gwm-llanymawddwy"),
 ("The valley’s church belongs to Saint Tydecho, who lived there on the bare stones and worked the land. When Maelgwn Gwynedd took his oxen, the poet Dafydd Llwyd of Mathafarn sang, wild stags were seen next day drawing the saint’s plough, and a grey wolf came behind them with the harrow.[[pen]] An old verse said that only three things ever came out of black Mawddwy that nobody could stop: hateful men, blue earth for marking sheep, and rain.[[pen]]",
  "Eglwys Tydecho Sant yw eglwys y dyffryn. Bu’n byw yno ar y cerrig moel ac yn trin y tir. Pan aeth Maelgwn Gwynedd â’i ychen, canodd y bardd Dafydd Llwyd o Fathafarn, gwelwyd ceirw gwyllt drannoeth yn tynnu aradr y sant, a blaidd llwyd yn dod ar eu hôl â’r oged.[[pen]] Yn ôl hen bennill, dim ond tri pheth a ddôi allan o Fawddwy ddu na allai neb eu rhwystro: dynion atgas, pridd glas i nodi defaid, a glaw.[[pen]]"),
 ("It had been a lordship of its own since the days of the princes of Powys. A son of Gruffudd ap Gwenwynwyn held it, and it came down through his granddaughter to English families and at last to the Myttons.[[pen]] Its little capital, Dinas Mawddwy, had one street, but it also had a mayor, aldermen and a recorder, and it kept its own stocks, its own whipping post and a great iron fetter, the feg fawr.[[pen]]",
  "Bu’n arglwyddiaeth ar ei phen ei hun er dyddiau tywysogion Powys. Mab i Ruffudd ap Gwenwynwyn a’i daliai, a daeth i lawr drwy ei wyres ef i deuluoedd o Loegr ac yn y diwedd i’r Myttoniaid.[[pen]] Un stryd oedd gan ei phrifddinas fach, Dinas Mawddwy, ond roedd ganddi hefyd faer, henaduriaid a chofiadur, a chadwai ei chyffion ei hun, ei phost chwipio ei hun a llyffethair haearn fawr, y ‘feg fawr’.[[pen]]"),
 ("So the king’s sheriff had no business there. Mawddwy was a lordship of the March, and in the March each lord kept his own law.[[sta]] Sir John Wynn of Gwydir, who was born in 1553, described how that law worked for a man taken for murder. It was lawful for the offender’s friends, ‘whosoever they were’, to bring five pounds to the lord and have him acquitted, so long as it was not treason. ‘A damnable custome’, he called it, and he said that it was used in Mawddwy too.[[gwy]]",
  "Felly nid oedd gan siryf y brenin ddim i’w wneud yno. Arglwyddiaeth yn y Mers oedd Mawddwy, ac yn y Mers cadwai pob arglwydd ei gyfraith ei hun.[[sta]] Disgrifiodd Syr John Wynn o Wydir, a aned yn 1553, sut y gweithiai’r gyfraith honno i ddyn a ddaliwyd am lofruddiaeth. Câi cyfeillion y troseddwr, pwy bynnag oeddent, ddod â phum punt i’r arglwydd a’i gael yn rhydd, cyhyd ag nad oedd yn achos o frad. Arfer felltigedig, meddai, a dywedodd ei bod ar waith ym Mawddwy hefyd.[[gwy]]"),
 ("## After Glyndŵr", "## Wedi Glyndŵr"),
 ("The trouble went back to the wars. When the rising of Owain Glyndŵr was over, harsh laws were laid on the Cymry, and many men had lost everything they had. The people of these mountains tried to mend it themselves. Six years after the fighting, Pennant says, the leading men of the district met on Bwlch yr Oerddrws, the cold pass between Dinas Mawddwy and Dolgellau, and swore a compact with one another. Every man was to have back the goods or the land that had been forced from him, without going to law.[[pen]]",
  "I’r rhyfeloedd yr âi’r helynt yn ôl. Pan ddaeth gwrthryfel Owain Glyndŵr i ben gosodwyd deddfau llym ar y Cymry, ac roedd llawer gŵr wedi colli’r cwbl oedd ganddo. Ceisiodd pobl y mynyddoedd hyn unioni pethau eu hunain. Chwe blynedd wedi’r ymladd, medd Pennant, cyfarfu gwŷr pennaf yr ardal ar Fwlch yr Oerddrws, y bwlch oer rhwng Dinas Mawddwy a Dolgellau, a thyngu cytundeb â’i gilydd. Roedd pob dyn i gael yn ôl yr eiddo neu’r tir a gymerwyd oddi arno drwy drais, heb fynd i gyfraith.[[pen]]"),
 ("They even agreed what things were worth. A cow was ten shillings, a ewe sixteen pence and her milk twopence, and an arrow sixpence. There was no judge and no gaol behind it. A man who broke his word lost the help of all the others.[[pen]]",
  "Cytunasant hyd yn oed ar werth pethau. Deg swllt oedd buwch, un geiniog ar bymtheg oedd dafad a dwy geiniog ei llaeth, a chwe cheiniog oedd saeth. Nid oedd na barnwr na charchar y tu ôl i’r peth. Collai’r sawl a dorrai ei air gymorth pawb arall.[[pen]]"),
 ("The valley of the Dugoed remembers it another way. There it is said that when Owain’s war was lost, some of the men of Mawddwy would not bend the knee to the king’s officers, and they went to live in the great woods.[[wal]] Others joined them after the wars of York and Lancaster, when the country was full of men with no home to go back to.[[pen]]",
  "Mae cwm y Dugoed yn ei gofio mewn ffordd arall. Yno dywedir, pan gollwyd rhyfel Owain, na fynnai rhai o wŷr Mawddwy blygu glin i swyddogion y brenin, ac iddynt fynd i fyw i’r coed mawr.[[wal]] Ymunodd eraill â hwy wedi rhyfeloedd Efrog a Lancastr, pan oedd y wlad yn llawn o ddynion heb gartref i ddychwelyd iddo.[[pen]]"),
 ("They had shelter over the hills as well. At Ysbyty Ifan, to the north, the Knights of St John had once held the right of sanctuary. After Glyndŵr’s rising the village became a hiding place for outlaws, and the National Trust, which looks after the estate today, counts the red bandits of Mawddwy among them.[[cite:gsb-nt-ysbyty]] Sir John Wynn wrote that no place within twenty miles of it was safe from their raids.[[cite:gsb-wynn-gwydir]]",
  "Roedd ganddynt loches dros y bryniau. Yn Ysbyty Ifan, tua’r gogledd, bu gan Farchogion Sant Ioan hawl noddfa gynt. Wedi gwrthryfel Glyndŵr aeth y pentref yn guddfan i herwyr, ac mae’r Ymddiriedolaeth Genedlaethol, sy’n gofalu am yr ystad heddiw, yn cyfrif Gwylliaid Cochion Mawddwy yn eu plith.[[cite:gsb-nt-ysbyty]] Ysgrifennodd Syr John Wynn nad oedd unman o fewn ugain milltir i’r lle yn ddiogel rhag eu cyrchoedd.[[cite:gsb-wynn-gwydir]]"),
 ("## Scythes in the Chimneys", "## Pladuriau yn y Simneiau"),
 ("Dugoed means the dark wood, or black wood. It ran along the valley east of Mallwyd, on the way to Welshpool, with a few smallholdings in the clearings.[[wal]] The band were called after it as well: Gwylliaid y Dugoed. They came down in the middle of the day, took whole herds of cattle and drove them from one county to the next.[[pen]]",
  "Coed tywyll, neu goed duon, yw ystyr Dugoed. Ymestynnai ar hyd y cwm i’r dwyrain o Fallwyd, ar y ffordd i’r Trallwng, gydag ambell dyddyn yn y llennyrch.[[wal]] Wrth yr enw hwnnw hefyd yr adwaenid y fintai: Gwylliaid y Dugoed. Deuent i lawr ganol dydd, cymryd gyrroedd cyfain o wartheg a’u gyrru o’r naill sir i’r llall.[[pen]]"),
 ("People were so afraid of them that travellers for Shrewsbury left the road and went over the mountain tops. At night there was the chimney to think of. The farmers set scythes inside it, so that nobody could come down that way while the house slept. Pennant was told that some were still there in his day.[[pen]] They were still being shown in cottages at Cemaes in 1854.[[arc]] More were found in the great chimney of Dugoed Mawr, an old farmhouse in the middle of the bandits’ country, where the poet Ifan Tudur Owen lived about fifty years after the raid.[[wal]]",
  "Cymaint oedd yr ofn nes bod teithwyr am Amwythig yn gadael y ffordd ac yn mynd dros bennau’r mynyddoedd. Gyda’r nos roedd y simnai i feddwl amdani. Gosodai’r ffermwyr bladuriau y tu mewn iddi, rhag i neb ddod i lawr y ffordd honno tra cysgai’r teulu. Dywedwyd wrth Pennant fod rhai yno o hyd yn ei ddydd ef.[[pen]] Roeddent yn dal i gael eu dangos mewn bythynnod yng Nghemaes yn 1854.[[arc]] Cafwyd rhagor yn simnai fawr Dugoed Mawr, hen ffermdy yng nghanol gwlad y gwylliaid, lle roedd y bardd Ifan Tudur Owen yn byw ryw hanner can mlynedd wedi’r cyrch.[[wal]]"),
 ("They were called red for their hair. A letter printed in 1854 has them tall, strong men with red hair, who spoke Cymraeg, chose their own leader, kept to themselves, and never missed with an arrow.[[arc]] On the farm of Braichllwyd they tell of one of them lying in the sun while the family across the valley made hay. The maid carried out a whole cheese for the dinner, and he put an arrow through it from the other side.[[wal]]",
  "Am eu gwallt y’u gelwid yn gochion. Mewn llythyr a argraffwyd yn 1854 maent yn ddynion tal, cryf a gwallt coch ganddynt, yn siarad Cymraeg, yn dewis eu harweinydd eu hunain, yn cadw iddynt eu hunain, a byth yn methu â saeth.[[arc]] Ar fferm Braichllwyd sonnir am un ohonynt yn gorwedd yn yr haul tra oedd y teulu dros y cwm yn lladd gwair. Daeth y forwyn â chosyn cyfan allan at ginio, a gyrrodd yntau saeth drwyddo o’r ochr draw.[[wal]]"),
 ("## Baron Owen", "## Y Barwn Owen"),
 ("In 1535 Parliament put an end to the lordships of the March. The Act complained that murderers and thieves had made ‘their Refuge from Lordship to Lordship’ and gone without punishment. One clause dealt with Mawddwy by name. ‘The Lordship Town and Parish of Mouthway’ was to be joined to the county of Merioneth for ever.[[sta]] From then on the law in the dark wood was the business of the sheriff at Dolgellau.",
  "Yn 1535 rhoddodd y Senedd ddiwedd ar arglwyddiaethau’r Mers. Cwynai’r Ddeddf fod llofruddion a lladron wedi ffoi am loches o’r naill arglwyddiaeth i’r llall a mynd heb gosb. Roedd un cymal yn enwi Mawddwy. Roedd arglwyddiaeth, tref a phlwyf ‘Mouthway’ i’w cysylltu â sir Feirionnydd am byth.[[sta]] O hynny ymlaen busnes y siryf yn Nolgellau oedd y gyfraith yn y coed tywyll."),
 ("Lewis Owen was a Dolgellau man, the son of Owen ap Hywel ap Llywelyn of Llwyn. He was vice-chamberlain of north Wales and a baron, which means a judge, of the king’s exchequer at Caernarfon, and so everybody called him y Barwn Owen. He sat in Parliament for Merioneth. He lived in the town, at Cwrt Plas-yn-dre, with his wife Margaret Puleston and their seven sons and four daughters.[[dnb]] He had been sheriff once already, in 1545. In 1554 he was chosen again.[[dwb]]",
  "Gŵr o Ddolgellau oedd Lewis Owen, mab Owen ap Hywel ap Llywelyn o’r Llwyn. Roedd yn is-siambrlen gogledd Cymru ac yn farwn, sef barnwr, yn siecr y brenin yng Nghaernarfon, ac felly y Barwn Owen oedd ef i bawb. Eisteddodd yn y Senedd dros Feirionnydd. Yn y dref yr oedd yn byw, yng Nghwrt Plas-yn-dre, gyda’i wraig Margaret Puleston a’u saith mab a’u pedair merch.[[dnb]] Bu’n siryf unwaith eisoes, yn 1545. Yn 1554 fe’i dewiswyd eto.[[dwb]]"),
 ("He was given a commission to bring peace to the country, together with John Wynn ap Maredudd of Gwydir, in the Conwy valley.[[pen]] John Wynn was the grandfather of the Sir John who wrote the family’s history.[[yor]] Both were men of the new order. The old families of north Wales were now its judges, its sheriffs and its members of Parliament.",
  "Rhoddwyd comisiwn iddo i ddod â heddwch i’r wlad, ynghyd â John Wynn ap Maredudd o Wydir, yn nyffryn Conwy.[[pen]] John Wynn oedd taid y Syr John a ysgrifennodd hanes y teulu.[[yor]] Gwŷr y drefn newydd oedd y ddau. Hen deuluoedd y gogledd bellach oedd ei barnwyr, ei siryfion a’i haelodau seneddol."),
 ("!! gwm-gwydir", "!! gwm-gwydir"),
 ("## Christmas Eve", "## Noswyl Nadolig"),
 ("The two men raised a body of strong men, and they chose Christmas Eve. They took more than eighty, held a court on them there and then, and punished them, as Pennant puts it, ‘according to their deserts’.[[pen,eow]] The valley says that they were hanged at Collfryn, a small hill among the trees.[[wal]]",
  "Cododd y ddau fintai o wŷr cryfion, a dewis Noswyl Nadolig. Daliasant dros bedwar ugain, cynnal llys arnynt yn y fan a’r lle, a’u cosbi, medd Pennant, yn ôl eu haeddiant.[[pen,eow]] Yn y cwm dywedir mai yng Nghollfryn y crogwyd hwy, bryn bach ymhlith y coed.[[wal]]"),
 ("A woman came to the Baron that night. Two of her sons were among the prisoners, and she begged him for the life of one. He refused. Then she bared her breast and told him that it had nursed other sons, who would wash their hands in his blood.[[pen,eow]] In Cymraeg her words were handed down like this:",
  "Daeth gwraig at y Barwn y noson honno. Roedd dau o’i meibion ymhlith y carcharorion, ac ymbiliodd arno am fywyd un ohonynt. Gwrthododd. Yna dinoethodd ei bron a dweud wrtho iddi fagu meibion eraill, a olchai eu dwylo yn ei waed.[[pen,eow]] Fel hyn y cadwyd ei geiriau:"),
 ("‘Y bronau melynion hyn a fagasant y rhai a ddialant waed fy mab, ac a olchant eu dwylaw yn ngwaed calon llofrudd eu brawd.’ These yellow breasts have nursed those who will avenge my son’s blood, and will wash their hands in the heart’s blood of their brother’s murderer.[[eow]]",
  "‘Y bronau melynion hyn a fagasant y rhai a ddialant waed fy mab, ac a olchant eu dwylaw yn ngwaed calon llofrudd eu brawd.’[[eow]]"),
 ("## The Baron’s Gate", "## Llidiart y Barwn"),
 ("The next October the Baron had to go to the assizes in Montgomeryshire. He had family business on the way. He wanted to treat with the lord of Mawddwy about a marriage between his eldest son, John, and the lord’s daughter.[[vau]] He took his son-in-law with him, John Lloyd of Ceiswyn, and some servants.",
  "Ym mis Hydref y flwyddyn wedyn roedd yn rhaid i’r Barwn fynd i’r brawdlys yn sir Drefaldwyn. Roedd ganddo fusnes teuluol ar y ffordd. Roedd am drafod ag arglwydd Mawddwy briodas rhwng ei fab hynaf, John, a merch yr arglwydd.[[vau]] Aeth â’i fab-yng-nghyfraith gydag ef, John Lloyd o Geiswyn, a rhai gweision."),
 ("The fullest early account comes from the family itself. Robert Vaughan of Hengwrt was the Baron’s great-grandson, born about 1592, less than forty years after that day.[[vau,dwv]] The Baron was on his way home. In the thick woods of Mawddwy ‘a damned crew of thieves & outlawes’ had cut down long trees to cross the way, and when he came up to them ‘they lett flie att him a shower of arrowes’.[[vau]]",
  "O’r teulu ei hun y daw’r hanes cynnar llawnaf. Gor-ŵyr y Barwn oedd Robert Vaughan o’r Hengwrt, a aned tua 1592, lai na deugain mlynedd wedi’r diwrnod hwnnw.[[vau,dwv]] Roedd y Barwn ar ei ffordd adref. Yng nghoed tewion Mawddwy roedd criw o ladron a herwyr wedi cwympo coed hirion ar draws y ffordd, a phan ddaeth atynt gollyngasant gawod o saethau ato.[[vau]]"),
 ("One struck him in the face. He pulled it out with his hand and broke it. Then they came at him with bills and javelins. The servants had run at the first arrows, and only John Lloyd stayed. He fought for his father-in-law until the Baron fell. When they found the body it had more than thirty wounds.[[vau]]",
  "Trawodd un ef yn ei wyneb. Tynnodd hi allan â’i law a’i thorri. Yna ymosodasant arno â bilwgau a gwaywffyn. Roedd y gweision wedi ffoi gyda’r saethau cyntaf, a dim ond John Lloyd a arhosodd. Ymladdodd dros ei dad-yng-nghyfraith nes i’r Barwn syrthio. Pan gafwyd y corff roedd arno dros ddeg clwyf ar hugain.[[vau]]"),
 ("It was 12 October 1555.[[dwb]] The bandits had gone some way off, people said, when the brothers remembered what their mother had promised. They turned back, and washed their hands in the Baron’s blood.[[eow]]",
  "12 Hydref 1555 oedd hi.[[dwb]] Roedd y gwylliaid wedi mynd gryn bellter, meddai’r bobl, pan gofiodd y brodyr beth a addawodd eu mam. Troesant yn eu holau, a golchi eu dwylo yng ngwaed y Barwn.[[eow]]"),
 ("The place has been Llidiart y Barwn, the Baron’s Gate, ever since. It is in the valley of the Dugoed east of Mallwyd, beside the Welshpool road, between the trees and the stream called Nant yr Ehedydd. On the mountain opposite is Ffridd y Groes, the pasture of the cross, named for the same day.[[wal]] In the 19th century D. James, the vicar of Garthbeibio over the county border, could still take a visitor to the very spot.[[eow]]",
  "Llidiart y Barwn fu enw’r lle byth er hynny. Yng nghwm y Dugoed y mae, i’r dwyrain o Fallwyd, ger ffordd y Trallwng, rhwng y coed a Nant yr Ehedydd. Ar y mynydd gyferbyn y mae Ffridd y Groes, a enwyd i gofio’r un diwrnod.[[wal]] Yn y 19eg ganrif gallai D. James, ficer Garthbeibio dros ffin y sir, ddal i fynd ag ymwelydd at yr union fan.[[eow]]"),
 ("## The End of the Gwylliaid", "## Diwedd y Gwylliaid"),
 ("The law came back in strength. Most of the men were caught and put to death, and the few who got away left the country and never came home.[[vau]] Dinas Mawddwy keeps four of the names: John Goch ap Gruffudd ap Huw and Dafydd Gwyn ap Gruffudd ap Huw, Robert ap Rhys ap Hywel, and Siencyn ab Einion. The village says that they were small gentry, not the scum of society. Those who had hidden them were taken too, and one of them was a woman with child.[[wal]]",
  "Daeth y gyfraith yn ôl yn ei nerth. Daliwyd y rhan fwyaf o’r gwŷr a’u rhoi i farwolaeth, a gadawodd yr ychydig a ddihangodd y wlad heb ddod adref byth.[[vau]] Mae Dinas Mawddwy’n cadw pedwar o’r enwau: John Goch ap Gruffudd ap Huw a Dafydd Gwyn ap Gruffudd ap Huw, Robert ap Rhys ap Hywel, a Siencyn ab Einion. Mân uchelwyr oeddent, medd y pentref, nid gwehilion cymdeithas. Daliwyd y rhai a’u cuddiodd hefyd, ac roedd un ohonynt yn wraig feichiog.[[wal]]"),
 ("‘With the losse of his life,’ wrote Robert Vaughan, ‘he purchased peace & quietnes to his countrey.’[[vau]]",
  "Drwy golli ei fywyd, ysgrifennodd Robert Vaughan, prynodd heddwch a thawelwch i’w wlad.[[vau]]"),
 ("Not all of the blood was lost. Some of the women were pitied by the farmers and taken in, and one of them married. In 1854 a man wrote of her descendants at Bwlchygarreg, Llangurig. He had known the old man of the family well, and never heard a word against his honesty. They did not like to be teased, he said, about the ‘Red Blood’.[[arc]]",
  "Ni chollwyd y gwaed i gyd. Tosturiodd y ffermwyr wrth rai o’r gwragedd a’u cymryd i mewn, a phriododd un ohonynt. Yn 1854 ysgrifennodd dyn am ei disgynyddion ym Mwlchygarreg, Llangurig. Roedd wedi adnabod hen ŵr y teulu yn dda, ac ni chlywodd air erioed yn erbyn ei onestrwydd. Nid oeddent yn hoffi cael eu pryfocio, meddai, am y ‘Gwaed Coch’.[[arc]]"),
 ("## What Came of the Baron’s House", "## Yr Hyn a Ddaeth o Dŷ’r Barwn"),
 ("A great many of the later gentry of Merioneth came from the Baron’s children: the Owens of Peniarth, the Vaughans of Hengwrt and the Quaker Owens of Dolserau among them.[[dwb,dnb]] Robert Vaughan, who wrote down how he died, went on to gather at Hengwrt the finest collection of Welsh manuscripts ever made by one man. In 1905 Sir John Williams secured it for Aberystwyth, and that was one of the reasons why the National Library of Wales was set up there.[[dwv]]",
  "O blant y Barwn y daeth llawer iawn o foneddigion diweddarach Meirionnydd, yn eu plith Oweniaid Peniarth, Fychaniaid yr Hengwrt ac Oweniaid Dolserau, y Crynwyr.[[dwb,dnb]] Aeth Robert Vaughan, a gofnododd sut y bu farw, ymlaen i gasglu yn yr Hengwrt y casgliad gorau o lawysgrifau Cymreig a wnaed erioed gan un gŵr. Yn 1905 sicrhaodd Syr John Williams ef i Aberystwyth, ac roedd hynny’n un o’r rhesymau dros sefydlu Llyfrgell Genedlaethol Cymru yno.[[dwv]]"),
 ("One granddaughter went to live a short way down the valley from the place. She was Jane Price, and about 1609 she married the rector of Mallwyd, Dr John Davies. He lived there for forty years. The care he took over the language is seen in the Bible in Cymraeg of 1620, and at Mallwyd he made his grammar and his great dictionary of 1632.[[dwd]]",
  "Aeth un wyres i fyw ychydig i lawr y cwm o’r fan. Jane Price oedd hi, a thua 1609 priododd reithor Mallwyd, y Dr John Davies. Bu’n byw yno am ddeugain mlynedd. Gwelir ei ofal dros yr iaith ym Meibl Cymraeg 1620, ac ym Mallwyd y lluniodd ei ramadeg a’i eiriadur mawr, a gyhoeddwyd yn 1632.[[dwd]]"),
 ("!! gwm-mallwyd", "!! gwm-mallwyd"),
 ("The Baron’s own house at Dolgellau, Cwrt Plas-yn-dre, was long shown to visitors as Owain Glyndŵr’s parliament house. It stood until the 19th century, when Pryce Jones bought the materials and it was built up again at Newtown.[[yor,dnb]]",
  "Dangoswyd tŷ’r Barwn ei hun yn Nolgellau, Cwrt Plas-yn-dre, i ymwelwyr am amser maith fel senedd-dy Owain Glyndŵr. Safodd tan y 19eg ganrif, pan brynodd Pryce Jones y defnyddiau ac yr ailgodwyd ef yn y Drenewydd.[[yor,dnb]]"),
 ("## Mawddwy Remembers", "## Mae Mawddwy’n Cofio"),
 ("When George Borrow walked through in 1854 he asked an old man on the road what had become of the red-haired robbers of Mawddwy. ‘Oh, dead, hung,’ the old man said. ‘Lived long time ago; long before eagle left Tap Nyth.’ He had already told Borrow that there were no thieves there now, ‘but what come from England’.[[bor]]",
  "Pan gerddodd George Borrow drwy’r fro yn 1854 gofynnodd i hen ŵr ar y ffordd beth a ddaeth o ladron gwallt coch Mawddwy. Wedi marw, wedi’u crogi, meddai’r hen ŵr; roeddent yn byw amser maith yn ôl, ymhell cyn i’r eryr adael Tap Nyth. Roedd eisoes wedi dweud wrth Borrow nad oedd lladron yno bellach, ond y rhai a ddôi o Loegr.[[bor]]"),
 ("The fields remember too. One at Braichllwyd is Cae Ann, called after a maid at Gelliddolen farm who was killed by an arrow as she walked home from the road. High up at the head of the Clywedog valley two small stones mark a grave. A century and a half ago people said that a man named Gwilym lay there, and that the Gwylliaid had killed him.[[wal]]",
  "Mae’r caeau’n cofio hefyd. Cae Ann yw un ym Mraichllwyd, ar ôl morwyn fferm Gelliddolen, a laddwyd â saeth wrth gerdded adref o’r ffordd. Yn uchel ym mlaen cwm Clywedog mae dwy garreg fach yn nodi bedd. Ganrif a hanner yn ôl dywedai’r bobl mai gŵr o’r enw Gwilym a orweddai yno, ac mai’r Gwylliaid a’i lladdodd.[[wal]]"),
 ("The story was told by the fire as well. It was printed in Cymraeg in Cymru Fu, and the poet Nicander wrote of reading the book aloud to his family on many an afternoon. He had the old oak chair on one side of the peat fire. His wife sat on the other, knitting a stocking, and the children were on three-legged stools round the little table, all listening to Glyndŵr, Robin Ddu the wizard and the Gwylliaid Cochion.[[cfu]]",
  "Adroddid yr hanes wrth y tân hefyd. Fe’i hargraffwyd yn Gymraeg yn Cymru Fu, ac ysgrifennodd y bardd Nicander am ddarllen y llyfr yn uchel i’w deulu ar lawer prynhawn. Yr hen gadair dderw un ochr i’r tân mawn oedd ei le ef. Eisteddai ei wraig yr ochr arall yn gwau hosan, a’r plant ar stolion trithroed o gwmpas y bwrdd bach, oll yn gwrando ar hanes Glyndŵr, Robin Ddu Ddewin a’r Gwylliaid Cochion.[[cfu]]"),
 ("The old coaching inn at Mallwyd has had several names. In the early 20th century it was the Peniarth Arms, and Peniarth was a home of the Baron’s own descendants. Now it is the Brigands Inn, after the men who killed him.[[cad,dwb]] A path of thirteen miles starts from its door. It goes past Collfryn and down to the Dugoed, and Llidiart y Barwn is across the valley.[[wal]] The great dark wood that hid the Gwylliaid is long gone, but the farms still have its name: Dugoed Mawr, Dugoed Bach and Dugoed Isaf.[[arc,wal]] The Baron’s name is still on the gate where Lewis Owen pulled the arrow from his face and bought the valley its peace.",
  "Bu sawl enw ar hen dafarn y goets fawr ym Mallwyd. Y Peniarth Arms oedd hi ar ddechrau’r 20fed ganrif, a chartref i ddisgynyddion y Barwn ei hun oedd Peniarth. Y Brigands Inn yw hi bellach, ar ôl y gwŷr a’i lladdodd.[[cad,dwb]] O’i drws mae llwybr o dair milltir ar ddeg yn cychwyn. Â heibio i Gollfryn ac i lawr i’r Dugoed, ac mae Llidiart y Barwn yr ochr draw i’r cwm.[[wal]] Diflannodd y coed mawr tywyll a guddiai’r Gwylliaid ers amser maith, ond mae’r enw ar y ffermydd o hyd: Dugoed Mawr, Dugoed Bach a Dugoed Isaf.[[arc,wal]] Ac mae enw’r Barwn ar y llidiart lle tynnodd Lewis Owen y saeth o’i wyneb, a rhoi i’r cwm ei heddwch."),
]

P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="red-bandits-of-mawddwy", era="tudor", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-dolgellau.html", "Dolgellau, the Baron’s town", "Dolgellau, tref y Barwn"),
         ("person-john-davies-mallwyd.html", "Dr John Davies of Mallwyd", "Y Dr John Davies, Mallwyd"),
         ("person-robert-vaughan-hengwrt.html", "Robert Vaughan of Hengwrt", "Robert Vaughan o Hengwrt")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On Christmas Eve 1554 Baron Lewis Owen of Dolgellau seized more than eighty outlaws in the woods of Mawddwy. In October 1555 the Gwylliaid Cochion, the Red Bandits, felled trees across his road home.",
  sumCy="Ar Noswyl Nadolig 1554 daliodd y Barwn Lewis Owen o Ddolgellau dros bedwar ugain o herwyr yng nghoed Mawddwy. Ym mis Hydref 1555 cwympodd y Gwylliaid Cochion goed ar draws ei ffordd adref.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"red-bandits-of-mawddwy": dict(cy_slug="gwylliaid-cochion-mawddwy", picture="c:St Tydechos Church, Mallwyd (geograph 2406369).jpg",
    related=["llanegryn-and-its-rood-screen", "welsh-christmas-customs"], subjects=["war"], dwb=["s-OWEN-LEW-1555"],
    refs=[
      (_W, "R. T. Jenkins", "Owen, Lewis (‘Baron Owen’; died 1555), judge", "Dictionary of Welsh Biography",
       "His offices, the date of his death and his descendants.", "Ei swyddi, dyddiad ei farw a’i ddisgynyddion.", _DWB),
      (_W, "John Edward Lloyd", "Owen, Lewis (d. 1555)", "Dictionary of National Biography, vol. 42, 1895",
       "The raid, the killing and the family.", "Y cyrch, y lladd a’r teulu.", _DNB),
      (_B, "Thomas Pennant", "Tours in Wales, vol. ii", "ed. John Rhys, Caernarvon, 1883",
       "Mawddwy, the bandits and the scythes in the chimneys.", "Mawddwy, y gwylliaid a’r pladuriau yn y simneiau.", _PEN),
      (_B, "Sir John Wynn", "The History of the Gwydir Family", "Oswestry, 1878",
       "The old customs of the March, by a grandson of John Wynn ap Maredudd.", "Hen arferion y Mers, gan ŵyr i John Wynn ap Maredudd.", _GWY),
      (_B, "Ivor Bowen (ed.)", "The Statutes of Wales", "London, 1908",
       "The Act that joined Mawddwy to Merioneth.", "Y Ddeddf a gysylltodd Fawddwy â Meirionnydd.", _STA),
      (_B, "Elias Owen", "Welsh Folk-Lore", "Oswestry and Wrexham, 1896",
       "The mother’s words, and the memory of the place.", "Geiriau’r fam, a’r cof am y fan.", _EOW),
      (_O, "Dinas Mawddwy", "Cwm Dugoed and Clywedog Path", "community walks page",
       "The places to see today.", "Y lleoedd i’w gweld heddiw.", _WAL),
    ])}
