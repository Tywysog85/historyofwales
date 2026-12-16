"""The Scotch Cattle, a ten-minute long read (story-scotch-cattle.html, /en/long-reads/scotch-cattle,
/cy/erthyglau/y-teirw-scotch). New topics night run, 15 December 2026.

Read for this page (no Wikipedia):
  Ness Edwards, The Industrial Revolution in South Wales (Labour Publishing Company, London, 1924), full text on the
    Internet Archive: pp. 38-40 (truck), 67-68 (1829 onward), 94-100 (the Scotch Cattle, 1832-1835, the Abergavenny
    meeting of 4 May 1832, the notice of 19 April 1832 from Lord Bute's papers, Dowlais 1833, the Rumney Inn 1834,
    the union document of 1834). The OCR prints "1882" for February 1832.
  Charles Wilkins, The History of the Iron, Steel, Tinplate and Other Trades of Wales (Merthyr, 1903), pp. 177-180,
    full text on the Internet Archive: the old inhabitant's account of the herds, the bull, the rule on strangers;
    the thirteen-week strike, cavalry at Tredegar, ringleaders before the Pontypool magistrates.
  Northern Mine Research Society, "The Industrial Background of Tredegar" (information supplied by Ray Lawrence):
    first appearance in the thirteen-week strike of 1822; Edward Morgan hanged 1835; flare-ups until about 1858.
  Ivor Wilks, South Wales and the Rising of 1839 (1984); David J. V. Jones, "The Scotch Cattle and their Black Domain",
    Welsh History Review 5 (1971); People and Protest: Wales 1815-1880 (1988, section E by David J. V. Jones): these
    three are loan-only scans, read through the Internet Archive full-text search excerpts only (28 October 1834 at
    Argoed; Joan Thomas and Edward Morgan both wounded; 9,000 'faithful children' claimed in 1834; the Tarw Scotch;
    hanged 6 April 1835 before a large crowd; Morgan's own statement that he did not fire the gun).
  The Merthyr Guardian, 11 April 1835, "Execution of Edward Morgan" (Welsh Newspapers Online; the site refuses this
    container, read through the catalogue text in search results only: Edward Morgan, 32, indicted for the wilful
    murder of Joan Thomas in Bedwellty parish; the surgeon's evidence could not be opened, so it is not used; checker, 15 Dec 2026).
  Already on the site and reused: OpenLearn glossary (nty-ou), Cynon Valley History Society (nty-cvhs), People's
    Collection Wales on the strike of 1816 (nty-pcw-1816), Eynon on Llanelly Hill 1823 (bk-clydach-ironworks-eynon9),
    the Truck Act 1831 (bk-truck-system-act1831), DWB Zephaniah Williams (b3i-dwb-zephaniah).
Notes where the sources differ:
  - First appearance: 1822 (NMRS, Wilks's period) against February 1832 at Nantyglo (Cynon Valley historians). The page
    gives 1822 for the first herds and 1832 as the first appearance of the great campaign at Nantyglo.
  - Edward Morgan's age: 32 at the trial (Merthyr Guardian); a modern list gives 29. The page gives no age.
  - No name origin is given as fact: the sources disagree, and the page says so.
House rules: told from the side of the working Cymry, no condemnation words, no glamorising; nothing negative about
named Welsh figures; "I" without feelings; miles; English place names on the English page.
"""
_B, _W = "b", "w"  # same as refs.B, W

_K = "lr-nt-scotch-"

_NESS = "https://archive.org/details/industrialrevolu0000ness"
_WILK = "https://archive.org/details/historyofironste00wilkrich"
_NMRS = "https://nmrs.org.uk/mines-map/coal-mining-in-the-british-isles/swales/tredegar/the-industrial-background-of-tredegar/"
_WILKS = "https://archive.org/details/southwalesrising0000wilk"
_WHR = "https://archive.org/details/bwb_KU-603-123"
_PP = "https://archive.org/details/peopleprotestwal0000unse"
_MG = "https://newspapers.library.wales/view/3631595/3631598/20/"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_NBY = ("Ness Edwards, London: Labour Publishing Company, 1924 (in my own words)",
        "Ness Edwards, Llundain: Labour Publishing Company, 1924 (yn fy ngeiriau fy hun)")
_NT = "The Industrial Revolution in South Wales"

CITES = dict([
    _src("truck", "Edwards, Industrial Revolution in South Wales, pp. 38–40, 67–68", "Edwards, Industrial Revolution in South Wales, tt. 38–40, 67–68",
         _NT + ", pp. 38–40 (the truck system) and 67–68 (political currents, 1829–1832)", *_NBY,
         "The masters set up provision shops because the new towns had no shopkeepers; a newcomer asked for a ‘sub’, then was allowed to trade at the company’s shop with the price taken from his wages, later for rent and drink too; prices there were higher than in the market towns; from the revolt of 1816 to about 1830 there were few strikes, but in the depression of 1826 wages were cut and truck made harsher; from 1829 a long depression brought wage cuts, dismissals and short time, and a contemporary wrote that truck was ‘supposed to have been at the foundation of all the disturbances between master and man’ in the Monmouthshire mining district ‘for the last twenty years’.",
         "Agorodd y meistri siopau bwyd am nad oedd siopwyr yn y trefi newydd; gofynnai newydd-ddyfodiad am ‘sub’, yna câi brynu yn siop y cwmni a thynnid y pris o’i gyflog, yn ddiweddarach am rent a diod hefyd; roedd y prisiau’n uwch nag yn nhrefi’r farchnad; o wrthryfel 1816 hyd tua 1830 ychydig o streiciau a fu, ond yn nirwasgiad 1826 torrwyd cyflogau a gwnaed y tryc yn llymach; o 1829 daeth dirwasgiad hir â thoriadau cyflog, diswyddo a gweithio rhan-amser, ac ysgrifennodd un ar y pryd y credid mai’r tryc oedd ‘sylfaen pob helynt rhwng meistr a gwas’ yn ardal lofaol Sir Fynwy ‘am yr ugain mlynedd diwethaf’.",
         _NESS),
    _src("1832", "Edwards, Industrial Revolution in South Wales, pp. 94–97", "Edwards, Industrial Revolution in South Wales, tt. 94–97",
         _NT + ", pp. 94–97: the Scotch Cattle, February to May 1832", *_NBY,
         "The movement drew on the men of the Union Clubs; each works and pit had its own lodge, meeting in the back room of an inn or on the mountain; in February 1832 Messrs Russell and Brown proposed, before the Truck Act came into force, to cut wages 5 to 6 per cent while lowering shop prices 10 to 15 per cent; the men struck and demanded an end to truck under the Act of October 1831; after a fortnight strike-breakers were brought in; a bull’s head was painted in red on their doors as the warning sign; on the night of 17 February 150 to 200 men met at the Cornish Pit, turned their coats and blackened their faces, and went behind a man blowing a horn to the cottages of two marked men; troops were called in; on Sunday 8 April they crossed the mountain to Abersychan to the house of a man working at Nantyglo; a reward of £15 brought no information; on 20 April the commanding officer reported to Lord Melbourne that the truck system was responsible; on 4 May a meeting of employers at Abergavenny resolved that the abuses of truck, and especially the non-payment of wages in money, were ‘among the principal causes’; a notice in Welsh among Lord Bute’s papers, dated ‘Hoarfrost Castle’, 19 April 1832, warned ‘the second and last time’.",
         "Tynnai’r mudiad ar ddynion y Clybiau Undeb; roedd gan bob gwaith a phwll ei gyfrinfa ei hun, yn cyfarfod yn ystafell gefn tafarn neu ar y mynydd; yn Chwefror 1832 cynigiodd Russell a Brown, cyn i Ddeddf y Tryc ddod i rym, dorri cyflogau 5 i 6 y cant gan ostwng prisiau’r siop 10 i 15 y cant; aeth y dynion ar streic a mynnu diwedd y tryc dan Ddeddf Hydref 1831; wedi pythefnos daethpwyd â thorwyr streic i mewn; peintiwyd pen tarw mewn coch ar eu drysau yn arwydd rhybudd; ar noson 17 Chwefror cyfarfu 150 i 200 o ddynion wrth y Cornish Pit, troi eu cotiau a duo eu hwynebau, a mynd y tu ôl i ddyn yn canu corn at fythynnod dau ddyn; galwyd milwyr; ddydd Sul 8 Ebrill aethant dros y mynydd i Abersychan at dŷ dyn a weithiai yn Nant-y-glo; ni ddaeth gwobr o £15 ag unrhyw wybodaeth; ar 20 Ebrill adroddodd y swyddog wrth yr Arglwydd Melbourne mai’r tryc oedd yn gyfrifol; ar 4 Mai penderfynodd cyfarfod o gyflogwyr yn y Fenni fod camddefnydd y tryc, ac yn enwedig peidio â thalu cyflog mewn arian, ‘ymhlith y prif achosion’; rhybuddiai hysbysiad Cymraeg ym mhapurau’r Arglwydd Bute, dyddiedig 19 Ebrill 1832, ‘yr ail waith a’r olaf’.",
         _NESS),
    _src("1833", "Edwards, Industrial Revolution in South Wales, pp. 97–100", "Edwards, Industrial Revolution in South Wales, tt. 97–100",
         _NT + ", pp. 97–100: Blaenycwm 1832, Dowlais 1833, the Rumney Inn and the unions, 1834–1835", *_NBY,
         "The Monmouthshire Merlin of 12 May 1832 reported about 200 men at Blaenycwm colliery, about three miles from Pontypool, and wrote that the men were determined to be paid weekly in the coin of the realm and not to be made to deal in their employers’ shops; with more soldiers, a revival of trade and the easing or ending of truck in places, they were hardly seen for a year; on the night of 2 May 1833 men from the Monmouthshire side went to Dowlais to the homes of men who would not join the call for higher wages; there was trouble at Rhymney too; in April to June 1834 a meeting of magistrates of Glamorgan, Monmouthshire and Brecknockshire at the Rumney Inn, with the vicar the Rev. William Powell in the chair, raised subscriptions, and larger rewards were offered for the ‘Bulls’, without result; the Union Clubs joined Robert Owen’s Grand National Consolidated Trades Union, and the ironmasters then required every man to sign a declaration giving up the unions; through the winter of 1834 and in 1835 the Cattle were seen again, until better trade and wages ended them.",
         "Adroddodd y Monmouthshire Merlin ar 12 Mai 1832 am tua 200 o ddynion wrth lofa Blaen-y-cwm, tua thair milltir o Bont-y-pŵl, gan ddweud fod y dynion yn benderfynol o gael eu talu bob wythnos yn arian y deyrnas, nid eu gorfodi i brynu yn siopau eu meistri; gyda mwy o filwyr, adfywiad masnach a llacio neu ddiddymu’r tryc mewn mannau, prin y gwelwyd hwy am flwyddyn; ar noson 2 Mai 1833 aeth dynion o ochr Sir Fynwy i Ddowlais at gartrefi dynion na ymunai â’r cais am gyflog uwch; bu helynt yn Rhymni hefyd; rhwng Ebrill a Mehefin 1834 cododd cyfarfod o ynadon Morgannwg, Mynwy a Brycheiniog yn y Rumney Inn, gyda’r ficer y Parch. William Powell yn y gadair, danysgrifiadau, a chynigiwyd gwobrau mwy am y ‘Teirw’, yn ofer; ymunodd y Clybiau Undeb ag Undeb Llafur Cenedlaethol Mawr Robert Owen, a mynnodd y meistri haearn wedyn i bob dyn arwyddo datganiad yn gwadu’r undebau; drwy aeaf 1834 ac yn 1835 gwelwyd y Teirw eto, nes i well masnach a chyflogau ddod â hwy i ben.",
         _NESS),
    _src("wilkins", "Wilkins, Iron, Steel, Tinplate Trades of Wales, pp. 177–180", "Wilkins, Iron, Steel, Tinplate Trades of Wales, tt. 177–180",
         "The History of the Iron, Steel, Tinplate and Other Trades of Wales, pp. 177–180 (Tredegar)", "Charles Wilkins, Merthyr Tydfil: Joseph Williams, 1903 (in my own words)", "Charles Wilkins, Merthyr Tudful: Joseph Williams, 1903 (yn fy ngeiriau fy hun)",
         "Wilkins places the beginnings of the Scotch Cattle in the war years; an old inhabitant remembered that the very word that they were coming that night ‘put me into a fever’; the bands were enrolled privately in most of the iron towns to keep up wages; one rule was that no stranger should be taught mining without the society’s leave; every herd had a bull as leader; the band of one town was sent to another (Merthyr to Tredegar, Tredegar to Hirwaun); faces were blackened and the skin and horns of a cow worn, with great bellowing; in a thirteen-week strike at Tredegar cavalry were stationed in the town and the ringleaders were taken before the magistrates at Pontypool.",
         "Rhydd Wilkins ddechrau’r Teirw Scotch ym mlynyddoedd y rhyfel; cofiai hen drigolyn fod y gair yn unig eu bod yn dod y noson honno’n ei roi ‘mewn twymyn’; ymrestrid y mintai’n ddirgel yn y rhan fwyaf o’r trefi haearn i gynnal cyflogau; un rheol oedd na ddysgid i ddieithryn fwyngloddio heb ganiatâd y gymdeithas; roedd tarw’n arwain pob gyr; anfonid mintai un dref i un arall (Merthyr i Dredegar, Tredegar i Hirwaun); duid wynebau a gwisgo croen a chyrn buwch, gyda brefu mawr; mewn streic dair wythnos ar ddeg yn Nhredegar gosodwyd gwŷr meirch yn y dref a dygwyd yr arweinwyr gerbron ynadon Pont-y-pŵl.",
         _WILK),
    _src("nmrs", "NMRS: The Industrial Background of Tredegar", "NMRS: The Industrial Background of Tredegar",
         "The Industrial Background of Tredegar", "Northern Mine Research Society (information supplied by Ray Lawrence)", "Northern Mine Research Society (gwybodaeth gan Ray Lawrence)",
         "The Scotch Cattle seem first to have appeared in 1822, during a thirteen-week strike of that year; Edward Morgan was hanged at Monmouth in 1835; from 1835 the rise of trade unions, Chartism and the growth of the iron trade ended their activity, though flare-ups continued until about 1858; truck was still reported at Ebbw Vale as late as 1871.",
         "Ymddengys i’r Teirw Scotch ymddangos gyntaf yn 1822, yn ystod streic dair wythnos ar ddeg y flwyddyn honno; crogwyd Edward Morgan yn Nhrefynwy yn 1835; o 1835 daeth twf yr undebau, Siartiaeth a masnach haearn â’u gwaith i ben, er i fflamau godi hyd tua 1858; adroddid am y tryc yng Nglynebwy mor ddiweddar ag 1871.",
         _NMRS),
    _src("wilks", "Wilks, South Wales and the Rising of 1839", "Wilks, South Wales and the Rising of 1839",
         "South Wales and the Rising of 1839: Class Struggle as Armed Struggle", "Ivor Wilks, Croom Helm, 1984 (read through Internet Archive full-text search excerpts)", "Ivor Wilks, Croom Helm, 1984 (darllenwyd drwy ddarnau chwilio testun yr Internet Archive)",
         "In 1834 the Scotch Cattle claimed to have 9,000 ‘faithful children’; on 28 October 1834 two ‘scotchings’ were carried out in Argoed; in the course of the operation the gun of one of the assailants burst, and it wounded Joan Thomas, the wife of a strike-breaking collier, and Edward Morgan, a member of the herd; Joan Thomas died several days later.",
         "Yn 1834 hawliai’r Teirw Scotch fod ganddynt 9,000 o ‘blant ffyddlon’; ar 28 Hydref 1834 cafwyd dau ymweliad yn Argoed; yn ystod yr ymosodiad ffrwydrodd gwn un o’r ymosodwyr, a chlwyfodd Joan Thomas, gwraig glöwr a dorrai’r streic, ac Edward Morgan, aelod o’r gyr; bu farw Joan Thomas rai dyddiau wedyn.",
         _WILKS),
    _src("djvj", "D. J. V. Jones, ‘The Scotch Cattle and their Black Domain’", "D. J. V. Jones, ‘The Scotch Cattle and their Black Domain’",
         "‘The Scotch Cattle and their Black Domain’, Welsh History Review 5 (1971)", "David J. V. Jones (read through Internet Archive full-text search excerpts)", "David J. V. Jones (darllenwyd drwy ddarnau chwilio testun yr Internet Archive)",
         "The ‘Black Domain’ of the article’s title is the iron and coal country of Monmouthshire where the Cattle held sway for almost a generation; their leader, the Tarw Scotch (Scotch Bull), sent warnings before a visit; when the Argoed colliers did not stand together in the spring strike of 1834, the Tarw Scotch came to them; the miner was hanged at Monmouth gaol on 6 April 1835 in the presence of a large crowd.",
         "‘Black Domain’ (y Parth Du) teitl yr erthygl yw gwlad haearn a glo Sir Fynwy lle bu’r Teirw’n teyrnasu am bron i genhedlaeth; anfonai eu harweinydd, y Tarw Scotch, rybuddion cyn ymweliad; pan na safodd glowyr Argoed gyda’i gilydd yn streic gwanwyn 1834 daeth y Tarw Scotch atynt; crogwyd y glöwr yng ngharchar Trefynwy ar 6 Ebrill 1835 gerbron tyrfa fawr.",
         _WHR),
    _src("pp", "People and Protest: Wales 1815–1880, section E", "People and Protest: Wales 1815–1880, adran E",
         "People and Protest: Wales 1815–1880, section E: Scotch Cattle and Chartism", "Ed. Trevor Herbert and Gareth Elwyn Jones, University of Wales Press, 1988; section by David J. V. Jones (read through Internet Archive full-text search excerpts)", "Gol. Trevor Herbert a Gareth Elwyn Jones, Gwasg Prifysgol Cymru, 1988; adran gan David J. V. Jones (darllenwyd drwy ddarnau chwilio testun yr Internet Archive)",
         "The documents of the trial for the murder of Joan Thomas, in the parish of Bedwellty, in a Scotch Cattle attack; in his own account Edward Morgan said that he did not fire the gun by which Joan Thomas was killed, being about twenty yards away.",
         "Dogfennau’r achos am lofruddiaeth Joan Thomas, ym mhlwyf Bedwellte, mewn ymosodiad gan y Teirw Scotch; yn ei hanes ei hun dywedodd Edward Morgan nad ef a daniodd y gwn a laddodd Joan Thomas, gan ei fod tua ugain llath i ffwrdd.",
         _PP),
    _src("mg1835", "Merthyr Guardian, 11 April 1835", "Merthyr Guardian, 11 Ebrill 1835",
         "‘Execution of Edward Morgan’, The Glamorgan, Monmouth and Brecon Gazette and Merthyr Guardian, 11 April 1835", "Welsh Newspapers Online, National Library of Wales", "Papurau Newydd Cymru Arlein, Llyfrgell Genedlaethol Cymru",
         "At the Monmouth Assizes Edward Morgan was indicted for the wilful murder of Joan Thomas in the parish of Bedwellty.",
         "Ym Mrawdlys Trefynwy cyhuddwyd Edward Morgan o lofruddio Joan Thomas ym mhlwyf Bedwellte.",
         _MG),
    _src("ocl", "Oxford Companion to the Literature of Wales: Scotch Cattle", "Cydymaith i Lenyddiaeth Cymru: Scotch Cattle",
         "The Oxford Companion to the Literature of Wales, ‘Scotch Cattle’", "Ed. Meic Stephens, Oxford University Press, 1986 (read through Internet Archive full-text search excerpts)", "Gol. Meic Stephens, Gwasg Prifysgol Rhydychen, 1986 (darllenwyd drwy ddarnau chwilio testun yr Internet Archive)",
         "The leader, known as Tarw Scotch (‘Scotch Bull’), whose identity was never revealed; the members ‘scotched’ their victims.",
         "Yr arweinydd, a adwaenid fel y Tarw Scotch, na ddatgelwyd pwy ydoedd erioed; ‘scotsiai’ yr aelodau eu hysglyfaeth.",
         "https://archive.org/details/oxfordcompaniont00meic"),
])

TITLE = "The Scotch Cattle"
TITLE_CY = "Y Teirw Scotch"

# cite keys already on the site
_OU = "[[cite:nty-ou]]"
_CVHS = "[[cite:nty-cvhs]]"
_1816 = "[[cite:nty-pcw-1816]]"
_EY = "[[cite:bk-clydach-ironworks-eynon9]]"
_ACT = "[[cite:bk-truck-system-act1831]]"
_ZW = "[[cite:b3i-dwb-zephaniah]]"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "On the night of 17 February 1832, in the hills at Nantyglo, the silence was broken by a horn. Out of the dark came between 150 and 200 men with blackened faces and their coats turned inside out, following the man with the horn to the cottages of two men who had broken their strike." + c("1832") + " By morning everyone in the valley knew where the Scotch Cattle had been, and why.",
    "The Scotch Cattle were the secret unions of the colliers and ironworkers of the Monmouthshire valleys, in the years when a union in the open could cost a man his work. For more than ten years, from the strike of 1822 to the hanging at Monmouth in 1835, they kept up wages, fought the company shop and stood against the men who broke their strikes. This is their story, told from the side of the working Cymry (the Welsh) who made them.",
    "|| Who they were | Secret unions of colliers and ironworkers in the iron country of Monmouthshire and the edge of Glamorgan",
    "|| When | From the strike of 1822 to about 1835, with a few later flare-ups",
    "|| Where | The heads of the valleys: Tredegar, Ebbw Vale, Nantyglo, Blaina, Rhymney, Argoed, Abersychan and Pontypool",
    "|| What they fought | Wage cuts, payment in goods at the company shop, and strike-breakers",
    "|| How we know | Recorded: Home Office papers, the Monmouthshire Merlin and Merthyr Guardian, the warning notices themselves and the memories of old inhabitants",
    "## The Iron Country",
    "The heads of the Monmouthshire valleys had been open moorland, with a scatter of farms and a few small works. Within a generation they became one of the great iron districts of the world. Furnaces stood at Tredegar and Sirhowy, Ebbw Vale and Beaufort, Nantyglo, Blaina and Coalbrookvale, Rhymney and Blaenavon, and every furnace needed coal and ironstone dug from the hills around it. Men and women came in their thousands from the farms of Wales to work them, and the hills were Welsh-speaking: around 1800 the service in the parish church of Aberystruth, the parish of Nantyglo and Blaina, was always in Cymraeg (Welsh).[[cite:nty-davies]]",
    "The towns grew faster than anything to serve them. There were no shopkeepers in the new places, no markets, no banks, and the masters were the only people with the money to set up shops. So the ironmaster built the houses, opened the shop and paid the wages, and in hard times he could squeeze the workers at all three points." + c("truck"),
    "-> story-iron-and-tinplate.html | Iron and Tinplate",
    "## Paid in the Company Shop",
    "The heart of the workers’ grievance was the truck system. A newcomer to the works had no savings, so after a few days he asked for a ‘sub’, an advance on his wages, and was given a note to buy food at the company shop. Soon the notes were dropped and the shop simply kept an account, taking what was owed out of his pay. Later the same account took his rent and his beer. The prices in the company shop were higher than in the market towns, and a man who was paid only once a month could end every pay day in debt to his master." + c("truck"),
    "The workers knew exactly what this meant. A writer of the time put it plainly: truck was thought to lie at the foundation of all the trouble between master and man in the mining district of Monmouthshire for twenty years, and to be the cause of the secret societies and unions bound by oath." + c("truck") + " Parliament passed the Truck Act on 15 October 1831, ordering that the wages of workmen in the iron trade and in the coal and ironstone mines be paid in the current coin of the realm." + _ACT + " In the hills the law was one thing and the company shop was another, and long after 1831 truck was still reported at Ebbw Vale, as late as 1871." + c("nmrs"),
    "-> story-truck-system.html | The Truck System",
    "## The Strikes of 1816 and 1822",
    "Hard times came with the end of the wars with France. In 1816 wages were cut while the price of food rose sharply, and the strike began at the Tredegar ironworks. Groups of men marched west towards Merthyr Tydfil and stopped every furnace on the way. Soldiers were sent, but the ironmasters agreed not to cut wages any further." + _1816 + " The workers had learned that they could stop a whole district if they stood together.",
    "From 1816 to about 1830 there were few strikes, and those small ones, but whenever trade fell the wages were cut and the shop made harder." + c("truck") + " The Scotch Cattle seem first to have appeared in 1822, in a strike that lasted thirteen weeks." + c("nmrs") + " Charles Wilkins, who wrote the history of the Welsh iron trade in 1903, tells how the colliers stayed out so long that the ironworkers were idle the whole time. Cavalry were stationed at Tredegar, and the men taken as leaders were brought before the magistrates at Pontypool and sent to prison. When the masters cut wages without notice and the men struck without notice, the magistrates told the men that if their employers had broken the law they should have sued them, not done the same." + c("wilkins"),
    "## The Herd and the Bull",
    "The Scotch Cattle were not one society with a headquarters and a list of members. Each works and each pit had its own lodge, and the men met in the back room of an inn or in a quiet place on the mountain. Only men who could be trusted were let in." + c("1832") + " Together they formed a herd, and each herd had a leader called the Bull, y Tarw. The leader was known as Tarw Scotch, the Scotch Bull, and his name was never given away." + c("djvj", "ocl"),
    "Their way of working was the same in every valley. A man who broke a strike, or worked for less than the agreed rate, first received a warning. If he ignored it, the herd came for him by night. They blackened their faces, turned their coats, and some wore the skin and horns of a cow. They came with horns blowing and with a great lowing and bellowing, so that the whole street knew who had been visited and why. At the house they broke the windows and the furniture; the purpose was that the strike-breaker could not go on working against his neighbours." + c("1832", "wilkins") + _OU,
    "One rule was especially wise. The herd that punished a man was usually brought from another valley, so that the men of Merthyr might be sent to Tredegar and the men of Tredegar to Hirwaun. No one could name a face he did not know. The Cattle also guarded the trade itself: no stranger was to be taught mining without the leave of the society, so that the masters could not flood the pits with cheap labour and drive down the rate." + c("wilkins"),
    "Why ‘Scotch Cattle’? Nobody knows for certain, and the old writers give different answers. What is certain is the word the valleys made from it: a night visit from the herd was ‘a scotching’." + c("wilks"),
    "## A Notice in Two Languages",
    "The warning notices were the Cattle’s voice. In 1823 the colliers of Llanelly Hill, above the Clydach gorge, struck for nine weeks, from May to August, because the machine that weighed their coal had been moved about two miles from the coal face, and coal fell from the trams all the way there. They were paid by the weight that reached the machine. Several men were sent to prison at Brecon for combining together. A Scotch Cattle notice to the hill, dated 17 July 1823 and written in a mixture of Cymraeg and English, is one of the very few of its kind to survive. The colliers were proved right in the end. The Coal Mines Regulation Act 1887 came into force on 1 January 1888, and where pay depended on output its general rule was to weigh the coal as near the pit mouth as was reasonably practicable." + _EY,
    "-> story-clydach-ironworks.html | The Clydach Ironworks",
    "The notices came from the Bull. They warned the men who had broken a strike, and promised a visit if they did not stop." + c("djvj") + " That the Cattle wrote in Cymraeg tells us whose movement this was: it belonged to the Welsh-speaking colliers of the hills, writing in their own language to their own neighbours.",
    "## Nantyglo, the Winter of 1832",
    "The most famous campaign of the Scotch Cattle began at Nantyglo in February 1832. The Cynon Valley historians write that the movement first appeared there after a new round of wage cuts, and that its aim was to keep up the wages and the conditions of the workers." + _CVHS,
    "Ness Edwards, writing his history of industrial south Wales in 1924, told the story from the Home Office papers and the Monmouthshire Merlin. Messrs Russell and Brown, masters of the Blaina works, proposed to cut wages by 5 to 6 per cent before the new Truck Act came into force, offering in return to pay cash two or three times a week and to lower the prices in their shop by 10 to 15 per cent. The workers would not accept it. They struck, and demanded that truck be ended as the Act of October 1831 required." + c("1832"),
    "After a fortnight strike-breakers were brought in, and the warning sign of the Scotch Cattle appeared: a bull’s head painted in red on the doors of their houses. On the night of 17 February between 150 and 200 men met at a place called the Cornish Pit. They turned their coats and blackened their faces, and behind a man blowing a horn they went to the cottages of two of the strike-breakers, broke the windows and the furniture, and beat the men inside." + c("1832"),
    "The soldiers were called in, but they could not stop the visits. On Sunday 8 April the Cattle crossed the mountain in the dark to Abersychan, to the house of a man who had been working at Nantyglo. A reward of £15 was offered, a large sum in those days, and no one came forward to claim it." + c("1832") + " The whole community stood behind its own.",
    "-> story-nantyglo-round-towers.html | The Round Towers of Nantyglo",
    "## What the Masters Admitted",
    "The government sent cavalry to replace the foot soldiers, and on 20 April 1832 their commanding officer reported to Lord Melbourne, the Home Secretary, that the truck system was responsible for the riots. With Melbourne’s leave a meeting of the employers and others was held at Abergavenny on 4 May. Its first resolution said that the abuses of truck, and above all the failure to pay the workmen in money, had been among the principal causes of the ‘Scotch Cattle system’." + c("1832") + " The masters themselves had put in writing the grievance that the Cattle had been fighting.",
    "The Cattle were not waiting for them. A notice found among Lord Bute’s papers that spring, written in Cymraeg and addressed to the colliers who had turned against their fellows, was dated 19 April 1832 from a place it called, in the English translation, ‘Hoarfrost Castle’. It warned them for ‘the second and last time’ and threatened their lives." + c("1832") + " In those same days about 200 men visited the Blaenycwm colliery, about three miles from Pontypool. The Monmouthshire Merlin of 12 May admitted that hardly a colliery in the hills had escaped, and gave the reason in its own words: the men were determined to be paid weekly in the current coin of the realm, and would no longer be made to deal in the shops of their employers." + c("1833"),
    "-> story-merthyr-rising.html | The Merthyr Rising",
    "## Dowlais, Rhymney and the Rumney Inn",
    "More soldiers, a revival of trade, and the easing or ending of truck at several works brought a year of quiet. Then in May 1833 the colliers and ironworkers of Dowlais gave notice that they wanted higher wages. Some men at the Bute works would not join them, and on the night of 2 May the Cattle came over from the Monmouthshire side and visited their homes. There was trouble at Rhymney soon after." + c("1833"),
    "In the spring of 1834 the herds were out again, from April to June, in one small wage dispute after another. The magistrates of Glamorgan, Monmouthshire and Brecknockshire met together at the Rumney Inn, with the vicar, the Rev. William Powell, in the chair, and raised money to put the Cattle down. Larger rewards were offered for the ‘Bulls’. None of them brought a name." + c("1833") + " That same year the Scotch Cattle claimed to have 9,000 ‘faithful children’ in the hills." + c("wilks", "nmrs"),
    "## The Union Clubs and the Document",
    "In 1834 the men tried the open road. The old Union Clubs were set up again and joined to Robert Owen’s Grand National Consolidated Trades Union, the great union of that year. The ironmasters answered by requiring every workman to sign a declaration that he had nothing to do with any union, and furnaces were blown out at two great works while the men refused." + c("1833") + " Where the open union was put down, the secret one came back, and through the winter of 1834 and into 1835 the Cattle were seen again." + c("1833")
    + " Ness Edwards saw the two as one movement: the Scotch Cattle were the Union Club driven underground." + c("1833"),
    "## Argoed, 1834",
    "When the colliers of Argoed did not stand together in the spring strike of 1834, the Tarw Scotch came to them." + c("djvj") + " On 28 October 1834 two visits were made in Argoed. In the course of one of them the gun of one of the herd burst, and it wounded two people: Joan Thomas, the wife of a collier who had broken the strike, and Edward Morgan, one of the herd. Joan Thomas died several days later." + c("wilks") + " She had been hit above the elbow." + c("djvj"),
    "The authorities, who had offered reward after reward in vain, now had a wounded man. Edward Morgan was a collier." + c("djvj") + " At the Monmouth Assizes in the spring of 1835 he was tried for the wilful murder of Joan Thomas in the parish of Bedwellty." + c("pp", "mg1835") + " In his own account he said that he had not fired the gun that killed her, and that he was about twenty yards away when it was fired." + c("pp"),
    "## Monmouth, 6 April 1835",
    "Edward Morgan was found guilty, and on 6 April 1835 he was hanged at Monmouth gaol in front of a large crowd." + c("djvj") + " The hanging was meant as a warning to the whole district. From 1835 the rise of the trade unions, the coming of Chartism and the growth of the iron trade brought the work of the Scotch Cattle to an end, though there were flare-ups in the hills until about 1858." + c("nmrs"),
    "The magistrates had their sentence, but the herds had never been betrayed. In more than a decade of night visits, through rewards and soldiers, the colliers of the hills had kept the names of their Bulls to themselves. No Tarw Scotch was ever named." + c("ocl"),
    "## From the Herd to the Charter",
    "Four years after the hanging at Monmouth the same valleys rose again, this time in the open and with a political aim. The People’s Charter asked for a vote for every man, and in the hills its meetings were held in the inns. Zephaniah Williams, a native of Argoed, was a master collier at Blaina, where he kept the Royal Oak Inn and the Working Men’s Association met at his house. On the night of 3 November 1839 he led the column that gathered near Nantyglo for the march on Newport." + _ZW,
    "Many of the men who marched to the Westgate Hotel came from the same hills where the Cattle’s horns had sounded. Historians have long written the two movements together: David J. V. Jones gave his chapter of the history of Welsh protest the title ‘Scotch Cattle and Chartism’." + c("pp") + " The herd had taught the hills how to keep a secret, how to stand together and how to move by night across the valleys; the Charter gave those same men a cause that went beyond the price of bread at the company shop.",
    "-> battle-the-newport-rising.html | The Newport Rising, 1839",
    "-> person-zephaniah-williams.html | Zephaniah Williams",
    "## What the Scotch Cattle Left",
    "The Scotch Cattle belonged to a time when the law gave a collier almost nothing. He had no vote, no union his master would allow, and no shop but his master’s. The men of the heads of the valleys built their own law instead, in their own language, and for more than ten years they held their wages up with it. Even the masters at Abergavenny in 1832 wrote down that the company shop was a principal cause of the trouble, and by 1850 a visitor to Merthyr Tydfil and Dowlais found that truck there had long since been abolished.[[cite:bk-truck-system-l10,bk-truck-system-l3]] The horns on the mountain at Nantyglo, the red bull’s head on a door and a notice signed Tarw Scotch belong to the first chapter of the story of the organised workers of Wales, written by the colliers of Monmouthshire themselves.",
    "## Further Reading",
    "Ness Edwards, The Industrial Revolution in South Wales (1924), tells the story of 1832 to 1835 from the Home Office papers and the local newspapers, and is free on the Internet Archive. Charles Wilkins, The History of the Iron, Steel, Tinplate and Other Trades of Wales (1903), keeps an old inhabitant’s memory of the herds. David J. V. Jones, ‘The Scotch Cattle and their Black Domain’, in the Welsh History Review for 1971, is the fullest study, and his Before Rebecca (1973) has a chapter on them. Ivor Wilks, South Wales and the Rising of 1839 (1984), follows them into the Chartist years. People and Protest: Wales 1815–1880 (1988) prints the documents. The reports of the 1835 trial are in the Merthyr Guardian and the Monmouthshire Merlin on Welsh Newspapers Online.",
]

P_CY = [
    "Ar noson 17 Chwefror 1832, yn y bryniau yn Nant-y-glo, torrwyd ar y tawelwch gan sŵn corn. O’r tywyllwch daeth rhwng 150 a 200 o ddynion â’u hwynebau wedi’u duo a’u cotiau wedi’u troi y tu chwith allan, yn dilyn y dyn â’r corn at fythynnod dau ddyn a dorrasai eu streic." + c("1832") + " Erbyn y bore gwyddai pawb yn y cwm ble bu’r Teirw Scotch, a pham.",
    "Y Teirw Scotch oedd undebau cudd glowyr a gweithwyr haearn cymoedd Sir Fynwy, yn y blynyddoedd pan allai undeb agored gostio ei waith i ddyn. Am fwy na deng mlynedd, o streic 1822 hyd y crogi yn Nhrefynwy yn 1835, buont yn cynnal cyflogau, yn ymladd siop y cwmni ac yn sefyll yn erbyn y dynion a dorrai eu streiciau. Dyma eu hanes, wedi’i adrodd o ochr y gweithwyr Cymreig a’u creodd.",
    "|| Pwy oeddent | Undebau cudd glowyr a gweithwyr haearn yng ngwlad haearn Sir Fynwy ac ymyl Morgannwg",
    "|| Pryd | O streic 1822 hyd tua 1835, gydag ambell fflam yn ddiweddarach",
    "|| Ble | Blaenau’r cymoedd: Tredegar, Glynebwy, Nant-y-glo, y Blaenau (Blaina), Rhymni, Argoed, Abersychan a Phont-y-pŵl",
    "|| Beth a ymladdent | Torri cyflogau, talu mewn nwyddau yn siop y cwmni, a thorwyr streic",
    "|| Sut y gwyddom | Wedi’i gofnodi: papurau’r Swyddfa Gartref, y Monmouthshire Merlin a’r Merthyr Guardian, y rhybuddion eu hunain ac atgofion hen drigolion",
    "## Gwlad yr Haearn",
    "Rhostir agored fu blaenau cymoedd Sir Fynwy, gyda chlwstwr o ffermydd ac ambell waith bychan. O fewn cenhedlaeth daethant yn un o ardaloedd haearn mawr y byd. Safai ffwrneisi yn Nhredegar a Sirhywi, Glynebwy a Chendl, Nant-y-glo, y Blaenau a Coalbrookvale, Rhymni a Blaenafon, ac roedd angen glo a mwyn haearn o’r bryniau o’u cwmpas ar bob ffwrnais. Daeth dynion a merched yn eu miloedd o ffermydd Cymru i’w gweithio, a Chymraeg oedd iaith y bryniau: tua 1800 roedd y gwasanaeth yn eglwys blwyf Aberystruth, plwyf Nant-y-glo a’r Blaenau, bob amser yn Gymraeg.[[cite:nty-davies]]",
    "Tyfodd y trefi’n gyflymach na dim a allai eu gwasanaethu. Nid oedd siopwyr yn y lleoedd newydd, na marchnadoedd na banciau, a’r meistri oedd yr unig rai â’r arian i agor siopau. Felly codai’r meistr haearn y tai, agorai’r siop a thalai’r cyflog, ac mewn amser caled gallai wasgu’r gweithwyr ar y tri phwynt." + c("truck"),
    "-> story-iron-and-tinplate.html | Haearn a Thunplat",
    "## Talu yn Siop y Cwmni",
    "Wrth galon cwyn y gweithwyr roedd y system dryc. Nid oedd gan newydd-ddyfodiad i’r gwaith geiniog wrth gefn, felly wedi ychydig ddyddiau gofynnai am ‘sub’, blaendal ar ei gyflog, a châi nodyn i brynu bwyd yn siop y cwmni. Cyn hir rhoddwyd heibio’r nodiadau a chadwai’r siop gyfrif, gan dynnu’r ddyled o’i gyflog. Yn ddiweddarach cymerai’r un cyfrif ei rent a’i gwrw. Roedd prisiau siop y cwmni’n uwch nag yn nhrefi’r farchnad, a gallai dyn a delid unwaith y mis orffen pob diwrnod cyflog mewn dyled i’w feistr." + c("truck"),
    "Gwyddai’r gweithwyr yn union beth oedd ystyr hyn. Dywedodd un awdur ar y pryd yn blaen y credid mai’r tryc oedd sylfaen pob helynt rhwng meistr a gwas yn ardal lofaol Sir Fynwy ers ugain mlynedd, ac mai ef oedd achos y cymdeithasau cudd a’r undebau ar lw." + c("truck") + " Pasiodd y Senedd Ddeddf y Tryc ar 15 Hydref 1831, gan orchymyn talu cyflogau gweithwyr y fasnach haearn a’r pyllau glo a mwyn haearn yn arian cyfredol y deyrnas." + _ACT + " Yn y bryniau peth arall oedd y gyfraith a pheth arall siop y cwmni, ac ymhell wedi 1831 adroddid am y tryc yng Nglynebwy, mor ddiweddar ag 1871." + c("nmrs"),
    "-> story-truck-system.html | Y System Dryc",
    "## Streiciau 1816 a 1822",
    "Daeth amser caled gyda diwedd y rhyfeloedd yn erbyn Ffrainc. Yn 1816 torrwyd cyflogau tra codai pris bwyd yn sydyn, a dechreuodd y streic yng ngwaith haearn Tredegar. Gorymdeithiodd mintai o ddynion tua’r gorllewin i gyfeiriad Merthyr Tudful gan atal pob ffwrnais ar y ffordd. Anfonwyd milwyr, ond cytunodd y meistri haearn i beidio â thorri cyflogau ymhellach." + _1816 + " Dysgasai’r gweithwyr y gallent atal ardal gyfan pe safent gyda’i gilydd.",
    "O 1816 hyd tua 1830 ychydig o streiciau a fu, a’r rheini’n rhai bach, ond bob tro y syrthiai masnach torrid y cyflogau a gwneid y siop yn llymach." + c("truck") + " Ymddengys i’r Teirw Scotch ymddangos gyntaf yn 1822, mewn streic a barodd dair wythnos ar ddeg." + c("nmrs") + " Mae Charles Wilkins, a ysgrifennodd hanes masnach haearn Cymru yn 1903, yn adrodd i’r glowyr aros allan mor hir nes bod y gweithwyr haearn yn segur drwy’r cyfan. Gosodwyd gwŷr meirch yn Nhredegar, a dygwyd y dynion a gymerwyd yn arweinwyr gerbron ynadon Pont-y-pŵl a’u hanfon i garchar. Pan dorrai’r meistri gyflogau heb rybudd ac yr âi’r dynion ar streic heb rybudd, dywedodd yr ynadon wrth y dynion y dylent fod wedi erlyn eu meistri pe baent wedi torri’r gyfraith, nid gwneud yr un peth." + c("wilkins"),
    "## Y Gyr a’r Tarw",
    "Nid un gymdeithas â phencadlys a rhestr aelodau oedd y Teirw Scotch. Roedd gan bob gwaith a phob pwll ei gyfrinfa ei hun, a chyfarfyddai’r dynion yn ystafell gefn tafarn neu mewn lle tawel ar y mynydd. Dim ond dynion y gellid ymddiried ynddynt a gâi ymuno." + c("1832") + " Gyda’i gilydd ffurfient gyr, ac roedd gan bob gyr arweinydd a elwid y Tarw. Adwaenid yr arweinydd fel y Tarw Scotch, ac ni ddatgelwyd ei enw erioed." + c("djvj", "ocl"),
    "Yr un oedd eu ffordd ym mhob cwm. Câi dyn a dorrai streic, neu a weithiai am lai na’r gyfradd a gytunwyd, rybudd yn gyntaf. Os anwybyddai ef, deuai’r gyr amdano liw nos. Duent eu hwynebau, troent eu cotiau, a gwisgai rhai groen a chyrn buwch. Deuent gan ganu cyrn a chyda brefu a rhuo mawr, fel y gwyddai’r stryd gyfan pwy a gafodd ymweliad a pham. Yn y tŷ torrent y ffenestri a’r celfi; y nod oedd na allai’r torrwr streic barhau i weithio yn erbyn ei gymdogion." + c("1832", "wilkins") + _OU,
    "Roedd un rheol yn arbennig o ddoeth. Fel arfer deuid â’r gyr a gosbai ddyn o gwm arall, fel yr anfonid dynion Merthyr i Dredegar a dynion Tredegar i Hirwaun. Ni allai neb enwi wyneb nad adwaenai. Gwarchodai’r Teirw’r grefft ei hun hefyd: ni ddysgid i ddieithryn fwyngloddio heb ganiatâd y gymdeithas, fel na allai’r meistri lenwi’r pyllau â llafur rhad a gwthio’r gyfradd i lawr." + c("wilkins"),
    "Pam ‘Scotch Cattle’? Nid oes neb yn gwybod i sicrwydd, ac mae’r hen awduron yn rhoi atebion gwahanol. Yr hyn sy’n sicr yw’r gair a wnaeth y cymoedd ohono: ‘scotching’ oedd ymweliad nos gan y gyr." + c("wilks"),
    "## Rhybudd mewn Dwy Iaith",
    "Y rhybuddion oedd llais y Teirw. Yn 1823 bu glowyr Bryn Llanelli, uwchben ceunant Clydach, ar streic am naw wythnos, o fis Mai hyd fis Awst, am fod y peiriant a bwysai eu glo wedi’i symud tua dwy filltir o’r ffas, a syrthiai glo o’r dramiau yr holl ffordd yno. Fe’u telid yn ôl y pwysau a gyrhaeddai’r peiriant. Anfonwyd sawl dyn i garchar yn Aberhonddu am uno â’i gilydd. Mae rhybudd gan y Teirw Scotch i’r bryn, dyddiedig 17 Gorffennaf 1823, mewn cymysgedd o Gymraeg a Saesneg, yn un o’r ychydig iawn o’i fath a oroesodd. Profwyd y glowyr yn gywir yn y diwedd. Daeth Deddf Rheoli Pyllau Glo 1887 i rym ar 1 Ionawr 1888, a phan oedd y tâl yn dibynnu ar faint y cynnyrch, ei rheol gyffredinol oedd pwyso’r glo mor agos at geg y pwll ag oedd yn rhesymol ymarferol." + _EY,
    "-> story-clydach-ironworks.html | Gwaith Haearn Clydach",
    "O’r Tarw y deuai’r rhybuddion. Rhybuddient y dynion a dorrodd streic, ac addo ymweliad os na roddent y gorau iddi." + c("djvj") + " Mae’r ffaith i’r Teirw ysgrifennu yn Gymraeg yn dweud wrthym mudiad pwy oedd hwn: perthynai i lowyr Cymraeg y bryniau, yn ysgrifennu yn eu hiaith eu hunain at eu cymdogion eu hunain.",
    "## Nant-y-glo, Gaeaf 1832",
    "Dechreuodd ymgyrch enwocaf y Teirw Scotch yn Nant-y-glo yn Chwefror 1832. Ysgrifenna haneswyr Cwm Cynon i’r mudiad ymddangos yno gyntaf wedi rownd newydd o dorri cyflogau, ac mai cadw cyflogau ac amodau’r gweithwyr oedd ei nod." + _CVHS,
    "Adroddodd Ness Edwards yr hanes yn ei hanes o ddiwydiant de Cymru yn 1924, o bapurau’r Swyddfa Gartref a’r Monmouthshire Merlin. Cynigiodd Russell a Brown, meistri gwaith y Blaenau, dorri cyflogau 5 i 6 y cant cyn i Ddeddf y Tryc newydd ddod i rym, gan addo yn gyfnewid dalu arian ddwy neu dair gwaith yr wythnos a gostwng prisiau eu siop 10 i 15 y cant. Ni dderbyniai’r gweithwyr hynny. Aethant ar streic, a mynnu dod â’r tryc i ben fel y gorchmynnai Deddf Hydref 1831." + c("1832"),
    "Wedi pythefnos daethpwyd â thorwyr streic i mewn, ac ymddangosodd arwydd rhybudd y Teirw Scotch: pen tarw wedi’i beintio mewn coch ar ddrysau eu tai. Ar noson 17 Chwefror cyfarfu rhwng 150 a 200 o ddynion mewn lle a elwid y Cornish Pit. Troesant eu cotiau a duo eu hwynebau, a thu ôl i ddyn yn canu corn aethant at fythynnod dau o’r torwyr streic, torri’r ffenestri a’r celfi, a churo’r dynion oddi mewn." + c("1832"),
    "Galwyd y milwyr, ond ni allent atal yr ymweliadau. Ddydd Sul 8 Ebrill croesodd y Teirw’r mynydd yn y tywyllwch i Abersychan, at dŷ dyn a fu’n gweithio yn Nant-y-glo. Cynigiwyd gwobr o £15, swm mawr yn y dyddiau hynny, ac ni ddaeth neb ymlaen i’w hawlio." + c("1832") + " Safai’r gymuned gyfan y tu ôl i’w phobl ei hun.",
    "-> story-nantyglo-round-towers.html | Tyrau Crwn Nant-y-glo",
    "## Yr Hyn a Gyfaddefodd y Meistri",
    "Anfonodd y llywodraeth wŷr meirch yn lle’r milwyr traed, ac ar 20 Ebrill 1832 adroddodd eu swyddog wrth yr Arglwydd Melbourne, yr Ysgrifennydd Cartref, mai’r system dryc oedd yn gyfrifol am y terfysgoedd. Gyda chaniatâd Melbourne cynhaliwyd cyfarfod o’r cyflogwyr ac eraill yn y Fenni ar 4 Mai. Dywedai ei benderfyniad cyntaf mai camddefnydd y tryc, ac yn anad dim peidio â thalu’r gweithwyr mewn arian, oedd ymhlith prif achosion ‘system y Teirw Scotch’." + c("1832") + " Roedd y meistri eu hunain wedi rhoi ar bapur y gŵyn y buasai’r Teirw’n ymladd drosti.",
    "Nid oedd y Teirw’n aros amdanynt. Roedd hysbysiad a gafwyd ymhlith papurau’r Arglwydd Bute y gwanwyn hwnnw, yn Gymraeg ac wedi’i gyfeirio at y glowyr a droesai yn erbyn eu cyd-weithwyr, wedi’i ddyddio 19 Ebrill 1832 o le a alwyd, yn y cyfieithiad Saesneg, ‘Hoarfrost Castle’. Rhybuddiai hwy ‘yr ail waith a’r olaf’ a bygwth eu bywydau." + c("1832") + " Yn yr un dyddiau ymwelodd tua 200 o ddynion â glofa Blaen-y-cwm, tua thair milltir o Bont-y-pŵl. Cyfaddefodd y Monmouthshire Merlin ar 12 Mai mai prin fod glofa yn y bryniau wedi dianc, a rhoddodd y rheswm yn ei eiriau ei hun: roedd y dynion yn benderfynol o gael eu talu bob wythnos yn arian cyfredol y deyrnas, ac na chaent eu gorfodi mwyach i brynu yn siopau eu meistri." + c("1833"),
    "-> story-merthyr-rising.html | Gwrthryfel Merthyr",
    "## Dowlais, Rhymni a’r Rumney Inn",
    "Daeth mwy o filwyr, adfywiad masnach, a llacio neu ddiddymu’r tryc mewn sawl gwaith â blwyddyn o dawelwch. Yna ym Mai 1833 rhoddodd glowyr a gweithwyr haearn Dowlais rybudd eu bod am gael cyflog uwch. Ni ymunai rhai dynion yng ngwaith Bute â hwy, ac ar noson 2 Mai daeth y Teirw drosodd o ochr Sir Fynwy ac ymweld â’u cartrefi. Bu helynt yn Rhymni yn fuan wedyn." + c("1833"),
    "Yng ngwanwyn 1834 roedd y gyrroedd allan eto, o Ebrill hyd Fehefin, mewn un anghydfod cyflog bach ar ôl y llall. Cyfarfu ynadon Morgannwg, Mynwy a Brycheiniog gyda’i gilydd yn y Rumney Inn, gyda’r ficer, y Parch. William Powell, yn y gadair, a chodi arian i roi taw ar y Teirw. Cynigiwyd gwobrau mwy am y ‘Teirw’. Ni ddaeth enw’r un ohonynt." + c("1833") + " Yr un flwyddyn hawliai’r Teirw Scotch fod ganddynt 9,000 o ‘blant ffyddlon’ yn y bryniau." + c("wilks", "nmrs"),
    "## Y Clybiau Undeb a’r Ddogfen",
    "Yn 1834 rhoddodd y dynion gynnig ar y ffordd agored. Ailsefydlwyd yr hen Glybiau Undeb a’u huno ag Undeb Llafur Cenedlaethol Mawr Robert Owen, undeb mawr y flwyddyn honno. Atebodd y meistri haearn drwy fynnu i bob gweithiwr arwyddo datganiad nad oedd a wnelo ddim ag unrhyw undeb, a diffoddwyd ffwrneisi mewn dau waith mawr tra gwrthodai’r dynion." + c("1833") + " Lle rhoddwyd taw ar yr undeb agored, daeth yr un cudd yn ôl, a thrwy aeaf 1834 ac i mewn i 1835 gwelwyd y Teirw eto." + c("1833")
    + " Gwelai Ness Edwards y ddau’n un mudiad: y Clwb Undeb wedi’i yrru dan ddaear oedd y Teirw Scotch." + c("1833"),
    "## Argoed, 1834",
    "Pan na safodd glowyr Argoed gyda’i gilydd yn streic gwanwyn 1834, daeth y Tarw Scotch atynt." + c("djvj") + " Ar 28 Hydref 1834 cafwyd dau ymweliad yn Argoed. Yn ystod un ohonynt ffrwydrodd gwn un o’r gyr, a chlwyfodd ddau: Joan Thomas, gwraig glöwr a dorrasai’r streic, ac Edward Morgan, un o’r gyr. Bu farw Joan Thomas rai dyddiau wedyn." + c("wilks") + " Fe’i trawyd uwchben y penelin." + c("djvj"),
    "Bellach roedd gan yr awdurdodau, a gynigiasai wobr ar ôl gwobr yn ofer, ddyn wedi’i glwyfo. Glöwr oedd Edward Morgan." + c("djvj") + " Ym Mrawdlys Trefynwy yng ngwanwyn 1835 fe’i profwyd am lofruddio Joan Thomas ym mhlwyf Bedwellte." + c("pp", "mg1835") + " Yn ei hanes ei hun dywedodd nad ef a daniodd y gwn a’i lladdodd, a’i fod tua ugain llath i ffwrdd pan daniwyd ef." + c("pp"),
    "## Trefynwy, 6 Ebrill 1835",
    "Cafwyd Edward Morgan yn euog, ac ar 6 Ebrill 1835 fe’i crogwyd yng ngharchar Trefynwy gerbron tyrfa fawr." + c("djvj") + " Bwriadwyd y crogi’n rhybudd i’r ardal gyfan. O 1835 daeth twf yr undebau, dyfodiad Siartiaeth a thwf masnach haearn â gwaith y Teirw Scotch i ben, er bod fflamau’n codi yn y bryniau hyd tua 1858." + c("nmrs"),
    "Cafodd yr ynadon eu dedfryd, ond ni fradychwyd y gyrroedd erioed. Mewn mwy na degawd o ymweliadau nos, er gwaethaf gwobrau a milwyr, cadwodd glowyr y bryniau enwau eu Teirw iddynt eu hunain. Ni enwyd yr un Tarw Scotch erioed." + c("ocl"),
    "## O’r Gyr i’r Siarter",
    "Bedair blynedd wedi’r crogi yn Nhrefynwy cododd yr un cymoedd eto, y tro hwn yn agored a chyda nod gwleidyddol. Gofynnai Siarter y Bobl am bleidlais i bob dyn, ac yn y bryniau cynhelid ei chyfarfodydd yn y tafarnau. Roedd Zephaniah Williams, brodor o Argoed, yn feistr-löwr yn y Blaenau, lle cadwai’r Royal Oak a lle cyfarfyddai Cymdeithas y Gweithwyr yn ei dŷ. Ar noson 3 Tachwedd 1839 arweiniodd y fintai a gyfarfu ger Nant-y-glo i orymdeithio ar Gasnewydd." + _ZW,
    "Deuai llawer o’r dynion a orymdeithiodd at Westy’r Westgate o’r un bryniau lle canasai cyrn y Teirw. Mae haneswyr wedi ysgrifennu am y ddau fudiad gyda’i gilydd ers tro: rhoddodd David J. V. Jones y teitl ‘Scotch Cattle and Chartism’ i’w bennod yn hanes protest yng Nghymru." + c("pp") + " Dysgasai’r gyr i’r bryniau sut i gadw cyfrinach, sut i sefyll gyda’i gilydd a sut i symud liw nos ar draws y cymoedd; rhoddodd y Siarter achos i’r un dynion a âi y tu hwnt i bris bara yn siop y cwmni.",
    "-> battle-the-newport-rising.html | Gwrthryfel Casnewydd, 1839",
    "-> person-zephaniah-williams.html | Zephaniah Williams",
    "## Yr Hyn a Adawodd y Teirw",
    "Perthynai’r Teirw Scotch i gyfnod pan roddai’r gyfraith bron ddim i’r glöwr. Nid oedd ganddo bleidlais, nac undeb a ganiatâi ei feistr, na siop ond siop ei feistr. Adeiladodd dynion blaenau’r cymoedd eu cyfraith eu hunain yn lle hynny, yn eu hiaith eu hunain, ac am fwy na deng mlynedd cynaliasant eu cyflogau â hi. Ysgrifennodd hyd yn oed y meistri yn y Fenni yn 1832 mai siop y cwmni oedd un o brif achosion yr helynt, ac erbyn 1850 cafodd ymwelydd â Merthyr Tudful a Dowlais fod y tryc yno wedi’i ddiddymu ers tro.[[cite:bk-truck-system-l10,bk-truck-system-l3]] Perthyn y cyrn ar y mynydd yn Nant-y-glo, pen y tarw coch ar ddrws a rhybudd wedi’i lofnodi gan y Tarw Scotch i bennod gyntaf hanes gweithwyr trefnedig Cymru, a ysgrifennwyd gan lowyr Sir Fynwy eu hunain.",
    "## Darllen Pellach",
    "Mae The Industrial Revolution in South Wales Ness Edwards (1924) yn adrodd hanes 1832 hyd 1835 o bapurau’r Swyddfa Gartref a’r papurau newydd lleol, ac mae am ddim ar yr Internet Archive. Mae The History of the Iron, Steel, Tinplate and Other Trades of Wales Charles Wilkins (1903) yn cadw atgof hen drigolyn am y gyrroedd. ‘The Scotch Cattle and their Black Domain’ David J. V. Jones, yng Nghylchgrawn Hanes Cymru 1971, yw’r astudiaeth lawnaf, ac mae gan ei Before Rebecca (1973) bennod arnynt. Mae South Wales and the Rising of 1839 Ivor Wilks (1984) yn eu dilyn i flynyddoedd y Siartwyr. Mae People and Protest: Wales 1815–1880 (1988) yn argraffu’r dogfennau. Mae adroddiadau achos 1835 yn y Merthyr Guardian a’r Monmouthshire Merlin ar Bapurau Newydd Cymru Arlein.",
]

STORY = dict(id="scotch-cattle", era="industrial", art="pit", mins=12, figs={},
  people=["zephaniah-williams", "john-frost"],
  places=[],
  links=[("story-nantyglo-round-towers.html", "The Round Towers of Nantyglo", "Tyrau Crwn Nant-y-glo"),
         ("story-truck-system.html", "The Truck System", "Y System Dryc"),
         ("story-clydach-ironworks.html", "The Clydach Ironworks", "Gwaith Haearn Clydach"),
         ("story-merthyr-rising.html", "The Merthyr Rising", "Gwrthryfel Merthyr"),
         ("battle-the-newport-rising.html", "The Newport Rising, 1839", "Gwrthryfel Casnewydd, 1839"),
         ("story-rebecca-riots.html", "The Rebecca Riots", "Terfysgoedd Beca"),
         ("person-zephaniah-williams.html", "Zephaniah Williams", "Zephaniah Williams"),
         ("person-john-frost.html", "John Frost", "John Frost"),
         ("town-tredegar.html", "Tredegar", "Tredegar"),
         ("town-ebbw-vale.html", "Ebbw Vale", "Glynebwy"),
         ("town-rhymney.html", "Rhymney", "Rhymni"),
         ("town-pontypool.html", "Pontypool", "Pont-y-pŵl")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The secret night-time unions of the colliers and ironworkers of the Monmouthshire valleys, about 1822 to 1835: the company shop and the wage cuts they fought, the Herd and the Bull, blackened faces, horns and lowing, warning notices signed Tarw Scotch, the Nantyglo campaign of 1832, the death of Joan Thomas at Argoed in 1834, the hanging of Edward Morgan at Monmouth in 1835, and the road from the herds to the Chartist march on Newport in 1839.",
  sumCy="Undebau cudd liw nos glowyr a gweithwyr haearn cymoedd Sir Fynwy, tua 1822 hyd 1835: siop y cwmni a’r toriadau cyflog a ymladdent, y Gyr a’r Tarw, wynebau wedi’u duo, cyrn a brefu, rhybuddion wedi’u llofnodi gan y Tarw Scotch, ymgyrch Nant-y-glo yn 1832, marwolaeth Joan Thomas yn Argoed yn 1834, crogi Edward Morgan yn Nhrefynwy yn 1835, a’r ffordd o’r gyrroedd i orymdaith y Siartwyr ar Gasnewydd yn 1839.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "scotch-cattle": dict(cy_slug="y-teirw-scotch", picture="c:Round Tower at Nantyglo - geograph.org.uk - 3363256.jpg",
        related=["nantyglo-round-towers", "truck-system", "merthyr-rising"],
        subjects=["industry"], dwb=[],
        refs=[(_B, "Ness Edwards", "The Industrial Revolution in South Wales", "Labour Publishing Company, London, 1924",
               "The Scotch Cattle from 1832 to 1835, told from the Home Office papers and the local newspapers.",
               "Y Teirw Scotch o 1832 hyd 1835, o bapurau’r Swyddfa Gartref a’r papurau newydd lleol.", _NESS),
              (_B, "Charles Wilkins", "The History of the Iron, Steel, Tinplate and Other Trades of Wales", "Joseph Williams, Merthyr Tydfil, 1903",
               "Tredegar’s works and an old inhabitant’s memory of the herds.", "Gwaith Tredegar ac atgof hen drigolyn am y gyrroedd.", _WILK),
              (_B, "David J. V. Jones", "The Scotch Cattle and their Black Domain", "Welsh History Review 5, 1971",
               "The fullest study of the Cattle, their notices and their Bull.", "Yr astudiaeth lawnaf o’r Teirw, eu rhybuddion a’u Tarw.", _WHR),
              (_B, "Ivor Wilks", "South Wales and the Rising of 1839", "Croom Helm, London, 1984",
               "From the Scotch Cattle to the Chartist rising, with the events at Argoed in 1834.",
               "O’r Teirw Scotch i wrthryfel y Siartwyr, gyda digwyddiadau Argoed yn 1834.", _WILKS),
              (_W, "Welsh Newspapers Online", "The Merthyr Guardian, 11 April 1835: ‘Execution of Edward Morgan’", "National Library of Wales",
               "The report of the trial and hanging at Monmouth.", "Adroddiad yr achos a’r crogi yn Nhrefynwy.", _MG)]),
}
