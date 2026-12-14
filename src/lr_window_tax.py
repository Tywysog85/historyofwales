"""The Window Tax and Other Old Taxes in Wales, a ten-minute long read (story-window-tax.html, /en/long-reads/window-tax,
/cy/erthyglau/y-dreth-ffenestri). New topics night 1, 14 December 2026 (brief /mnt/project-files/new-topics/brief.md).

Read for this page (no Wikipedia): Stephen Dowell, A History of Taxation and Taxes in England, vol. III (1884), pp.
165-178 and 186-187 (hearth-money, the window tax, the house duty of 1851) and vol. IV, pp. 296-303 (the glass excise),
both on the Internet Archive; W. E. Oates and R. M. Schwab, 'The Window Tax: A Case Study in Excess Burden', Journal of
Economic Perspectives 29.1 (2015); West Wales Historical Records vol. IX (1920-23): 'Pembrokeshire Hearths in 1670' and
Francis Green, 'Pembrokeshire in By-gone Days'; Historic Hansard, 18 March 1845 (The Window Duties) and 9 April 1850
(Window Tax), with the Hansard member pages for David Morris and Reginald Blewitt; Dictionary of Welsh Biography, David
Price (Dewi Dinorwig); Gwynedd Archives, How to discover the history of your house; the Compulsory Church Rate Abolition
Act 1868 (legislation.gov.uk). Shared keys already on the site: the Felinheli walks leaflet, Cadw on Caer Gai and
Penarth Fawr, the Oxford Companion on Cardiff, St Fagans on Nant Wallter and the Penparcau tollhouse, Lowri Ann Rees,
Hansard 26 March 1844 and People's Collection Wales on Rebecca and the tithe war.
Left out: the saying 'daylight robbery' (no good source ties it to the window tax). Rebecca's Roads is linked, not retold.
House rules (EDITORIAL.md): proud; voice "I"; no feelings; miles; Cymraeg and the Cymry; English place names.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_DOW3 = "https://archive.org/details/historyoftaxatio03doweuoft"
_DOW4 = "https://archive.org/details/historyoftaxatio04doweuoft"
_JEP = "https://www.aeaweb.org/articles?id=10.1257/jep.29.1.163"
_WWHR = "https://archive.org/details/westwaleshistori9192hist"
_H1845 = "https://api.parliament.uk/historic-hansard/commons/1845/mar/18/the-window-duties"
_H1850 = "https://api.parliament.uk/historic-hansard/commons/1850/apr/09/window-tax"
_PRICE = "https://biography.wales/article/s-PRIC-DAV-1804"
_GWY = "https://www.gwynedd.llyw.cymru/en/Residents/Documents-Residents/Libraries-and-archive-documents/guide--how-to-discover-the-history-of-your-house.pdf"
_CRA = "https://www.legislation.gov.uk/ukpga/Vict/31-32/109/contents/enacted"

_K = "lr-nt-wtax-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_DBY = ("Stephen Dowell, London: Longmans, Green, 1884 (in my own words)", "Stephen Dowell, Llundain: Longmans, Green, 1884 (yn fy ngeiriau fy hun)")

CITES = dict([
    _src("hearth", "Dowell, History of Taxation, vol. III, pp. 165–167", "Dowell, History of Taxation, cyf. III, tt. 165–167",
         "A History of Taxation and Taxes in England, vol. III, ch. II, I: The Hearth-Money, 1662–88", *_DBY,
         "Hearth-money, imposed in 1662, was charged on every dwelling and other house in England and Wales at 1s. for every fire-hearth and stove, paid by half-yearly portions by the occupier, not the landlord; the local officer was to enter the house and verify the account; exempt were those excused church and poor rates by poverty, or whose house was worth not more than 20s. a year and who held no land worth 20s. or goods worth £10, almshouses, and any blowing-house, furnace, kiln or private oven; from 1664 the collection was put in the hands of the king’s officers and the tax was farmed; the visits of the ‘chimney-men’ were hated; William III repealed it ‘in order to erect a lasting monument of their Majesties’ goodness in every hearth in the kingdom’; it yielded £170,000 to £200,000 a year.",
         "Gosodwyd treth yr aelwyd yn 1662 ar bob tŷ annedd a thŷ arall yng Nghymru a Lloegr, 1s. am bob aelwyd a stof, i’w thalu bob hanner blwyddyn gan y deiliad, nid y landlord; roedd y swyddog lleol i fynd i mewn i’r tŷ i wirio’r cyfrif; yn rhydd roedd y rhai a esgusodwyd rhag treth yr eglwys a threth y tlodion oherwydd tlodi, neu y nad oedd eu tŷ’n werth mwy nag 20s. y flwyddyn ac nad oedd ganddynt dir gwerth 20s. na nwyddau gwerth £10, elusendai, a phob ffwrnais, odyn a ffwrn breifat; o 1664 rhoddwyd y casglu yn nwylo swyddogion y brenin a gosodwyd y dreth ar ffarm; caseid ymweliadau’r ‘dynion simnai’; diddymodd William III hi ‘er mwyn codi cofeb barhaol i ddaioni eu Mawrhydi ym mhob aelwyd yn y deyrnas’; codai rhwng £170,000 a £200,000 y flwyddyn.",
         _DOW3),
    _src("window", "Dowell, History of Taxation, vol. III, pp. 168–177", "Dowell, History of Taxation, cyf. III, tt. 168–177",
         "A History of Taxation and Taxes in England, vol. III, ch. II, II: The Tax on Windows in Houses, 1696–1851", *_DBY,
         "Imposed in 1696, eight years after hearth-money ended, to pay for the re-coinage of clipped money; charged on every inhabited house in England, including Wales, except cottages not paying church and poor rates: under ten windows 2s., ten to twenty 6s., twenty or more 10s.; people said that ‘after all, they had got little by the swap’; taxpayers stopped up windows and opened them again once the assessor had gone, as they had pulled down chimneys under the hearth-money; in 1747 Pelham recast the tax: 6d. a window for ten to fourteen, 9d. for fifteen to nineteen, 1s. for twenty or more, on top of the 2s., with a penalty of 20s. for every window re-opened without notice; in 1784 Pitt raised it to make up for cutting the tea duty (the Commutation Tax); in the great war the charge rose to £1 for seven windows, £1 13s. for eight, £2 2s. for nine, up to £93 2s. 6d. for 180; in 1817 one glazed window in a farmhouse dairy or cheese-room was let off; in 1823 the duties were halved and three shop windows let off; in 1825 houses with fewer than eight windows were exempted, with a second window for a farmhouse cheese-room; in 1834 farmhouses on farms rented at less than £200 were exempted; judges held that a hole for shooting coal, a cellar grating and four perforated zinc plates were windows; campaigns for repeal in 1845, 1848 and 1850; in the 1850 division the government kept the tax by a majority of only three, which decided its fate; repealed in 1851 by Sir Charles Wood; yield in 1850, £1,708,504.",
         "Gosodwyd yn 1696, wyth mlynedd wedi diwedd treth yr aelwyd, i dalu am ailfathu’r arian a glipiwyd; ar bob tŷ annedd yn Lloegr, gan gynnwys Cymru, ac eithrio bythynnod nad oeddent yn talu treth yr eglwys a’r tlodion: llai na deg ffenestr 2s., deg i ugain 6s., ugain neu fwy 10s.; dywedai pobl mai ‘ychydig a gawsant o’r ffeirio wedi’r cyfan’; caeai trethdalwyr ffenestri a’u hagor eto wedi i’r aseswr fynd, fel y tynasent simneiau i lawr dan dreth yr aelwyd; yn 1747 ail-luniodd Pelham y dreth: 6c. y ffenestr am ddeg i bedair ar ddeg, 9c. am bymtheg i bedair ar bymtheg, 1s. am ugain neu fwy, ar ben y 2s., gyda chosb o 20s. am bob ffenestr a ailagorwyd heb rybudd; yn 1784 cododd Pitt hi i wneud iawn am dorri’r dreth ar de; yn y rhyfel mawr cododd i £1 am saith ffenestr, £1 13s. am wyth, £2 2s. am naw, hyd at £93 2s. 6c. am 180; yn 1817 rhyddhawyd un ffenestr wydr yn llaethdy neu ystafell gaws ffermdy; yn 1823 haneru’r dreth a rhyddhau tair ffenestr siop; yn 1825 rhyddhawyd tai â llai nag wyth ffenestr; yn 1834 rhyddhawyd ffermdai ar ffermydd ar rent o lai na £200; dyfarnodd barnwyr fod twll i saethu glo, gratin seler a phedwar plât sinc tyllog yn ffenestri; ymgyrchoedd i’w diddymu yn 1845, 1848 a 1850; yn rhaniad 1850 cadwodd y llywodraeth y dreth â mwyafrif o dri yn unig, a phenderfynodd hynny ei thynged; diddymwyd yn 1851 gan Syr Charles Wood; incwm 1850, £1,708,504.",
         _DOW3),
    _src("house", "Dowell, History of Taxation, vol. III, pp. 186–187", "Dowell, History of Taxation, cyf. III, tt. 186–187",
         "A History of Taxation and Taxes in England, vol. III, ch. II, III.2: The tax on inhabited houses, 1851–85", *_DBY,
         "The tax on inhabited houses imposed by Sir Charles Wood in 1851, when the window tax was repealed (14 & 15 Vict. c. 36), charged every inhabited house worth a rent of £20 or more; the lower rate, 6d. in the pound, fell on shops, on houses of persons licensed to sell beer, ale, wine or other liquors, and on farmhouses used for husbandry only; all others paid 9d.; it produced about £720,000 in 1853.",
         "Codai’r dreth ar dai annedd a osododd Syr Charles Wood yn 1851, pan ddiddymwyd y dreth ffenestri, ar bob tŷ annedd gwerth rhent o £20 neu fwy; syrthiai’r gyfradd isaf, 6c. y bunt, ar siopau, ar dai rhai a drwyddedwyd i werthu cwrw, gwin neu ddiodydd eraill, ac ar ffermdai at ffermio’n unig; talai pawb arall 9c.; cododd tua £720,000 yn 1853.",
         _DOW3),
    _src("glass", "Dowell, History of Taxation, vol. IV, pp. 296–303", "Dowell, History of Taxation, cyf. IV, tt. 296–303",
         "A History of Taxation and Taxes in England, vol. IV: The tax on glass", *_DBY,
         "A tax on glass wares was imposed in 1695, halved in 1698 and repealed in 1699; Pelham revived it in 1746 to pay for the war and the suppression of the rising of 1745, as a duty on the materials, crown or window glass among them; doubled in 1777; raised in 1794, 1805, 1810 and, enormously, in 1812, when crown glass paid £3 13s. 6d. the hundredweight; in 1835 the duty on crown glass was 200 to 250 per cent of its cost price; Peel selected the tax for repeal in 1845, and it was repealed that year.",
         "Gosodwyd treth ar nwyddau gwydr yn 1695, ei haneru yn 1698 a’i diddymu yn 1699; adferodd Pelham hi yn 1746 i dalu am y rhyfel ac am drechu gwrthryfel 1745, fel toll ar y defnyddiau, gan gynnwys gwydr ffenestr; ei dyblu yn 1777; ei chodi yn 1794, 1805, 1810 ac yn aruthrol yn 1812, pan dalai gwydr ffenestr £3 13s. 6c. y canpwys; yn 1835 roedd y doll ar wydr ffenestr yn 200 i 250 y cant o’i bris cost; dewisodd Peel y dreth i’w diddymu yn 1845, a diddymwyd hi’r flwyddyn honno.",
         _DOW4),
    _src("jep", "Oates and Schwab, The Window Tax (2015)", "Oates a Schwab, The Window Tax (2015)",
         "The Window Tax: A Case Study in Excess Burden", "Wallace E. Oates and Robert M. Schwab, Journal of Economic Perspectives 29.1 (2015), pp. 163–180",
         "Wallace E. Oates a Robert M. Schwab, Journal of Economic Perspectives 29.1 (2015), tt. 163–180",
         "The tax was levied on the occupier, not the owner; the ‘chimney-men’ of the hearth tax had to enter the house, while the ‘window peepers’ could count windows from outside; on the day after Pitt’s Triple Assessment Act of 1797 tripled the rates, thousands of windows were blocked up and ‘Lighten our darkness we beseech thee, O Pitt!’ was chalked on them (House of Commons 1848); M. Dorothy George: when the tax was extended in 1766 to houses with seven windows, the number of houses in England and Wales with exactly seven windows fell by nearly two-thirds; Dickens in 1850: ‘The adage “free as air” has become obsolete by Act of Parliament. Neither air nor light have been free since the imposition of the window-tax.’",
         "Codid y dreth ar y deiliad, nid y perchennog; roedd rhaid i ‘ddynion simnai’ treth yr aelwyd fynd i mewn i’r tŷ, ond gallai’r ‘sbecwyr ffenestri’ gyfrif o’r tu allan; y diwrnod wedi i Ddeddf Asesu Driphlyg Pitt yn 1797 dreblu’r cyfraddau caewyd miloedd o ffenestri ac ysgrifennwyd ‘Lighten our darkness we beseech thee, O Pitt!’ mewn sialc arnynt; M. Dorothy George: pan estynnwyd y dreth yn 1766 i dai â saith ffenestr, syrthiodd nifer y tai yng Nghymru a Lloegr ag union saith ffenestr bron ddwy ran o dair; Dickens yn 1850: nid yw golau nac awyr wedi bod yn rhydd ers gosod y dreth ffenestri.",
         _JEP),
    _src("roll", "West Wales Historical Records, vol. IX: Pembrokeshire Hearths in 1670", "West Wales Historical Records, cyf. IX: Pembrokeshire Hearths in 1670",
         "Pembrokeshire Hearths in 1670", "Historical Society of West Wales, Carmarthen, 1920–23 (transcript of the Exchequer roll)",
         "Cymdeithas Hanes Gorllewin Cymru, Caerfyrddin, 1920–23 (trawsgrifiad o’r rhôl yn y Trysorlys)",
         "A roll among the Lay Subsidies at the Public Record Office gives practically a complete list of the inhabited houses in each parish of Pembrokeshire in 1670, with the names of the householders and the number of hearths in each house, in Roman numerals; the householders of each parish are in two classes, ‘Persons Lyable’ and ‘Paupers Certified’; the roll was examined by the king’s officers and the petty constables of each parish and certified to the Justices at the general sessions in January.",
         "Mae rhôl ymysg y Cymorthdaliadau Lleyg yn y Swyddfa Gofnodion Gyhoeddus yn rhoi rhestr bron yn gyflawn o dai annedd pob plwyf yn Sir Benfro yn 1670, gydag enwau’r deiliaid a nifer yr aelwydydd ym mhob tŷ, mewn rhifolion Rhufeinig; mae deiliaid pob plwyf mewn dau ddosbarth, ‘Persons Lyable’ a ‘Paupers Certified’; archwiliwyd y rhôl gan swyddogion y brenin a chwnstabliaid pob plwyf a’i hardystio i’r Ynadon yn y sesiwn gyffredinol ym mis Ionawr.",
         _WWHR),
    _src("green", "Francis Green, Pembrokeshire in By-gone Days (1920–23)", "Francis Green, Pembrokeshire in By-gone Days (1920–23)",
         "Pembrokeshire in By-gone Days", "Francis Green, West Wales Historical Records, vol. IX, pp. 119–122", "Francis Green, West Wales Historical Records, cyf. IX, tt. 119–122",
         "In the city of St Davids the largest number of hearths, six, was paid for in 1670 by John Owen, clerk, sub-chanter of the cathedral; the bishop’s palace was a ruin; Thomas Hargest, a vicar choral, paid for four; elsewhere Lewis Wogan of Boulston paid for 13 hearths, Sir Herbert Perrott of Haroldston 10, Sir Erasmus Philipps of Picton Castle 10, Sir John Stepney at Prendergast 9, William Scourfield of The Mote 8, Nicholas Lewis of Hean Castle 8; the parish of St Davids had 249 houses in 1670, counted from the roll, including 104 paupers not liable for the tax.",
         "Yn ninas Tyddewi John Owen, clerc, is-gantor yr eglwys gadeiriol, a dalodd am y nifer mwyaf o aelwydydd yn 1670, sef chwech; adfail oedd plas yr esgob; talodd Thomas Hargest, ficer corawl, am bedair; mewn mannau eraill talodd Lewis Wogan o Boulston am 13 aelwyd, Syr Herbert Perrott o Haroldston 10, Syr Erasmus Philipps o Gastell Pictwn 10, Syr John Stepney yn Prendergast 9, William Scourfield o’r Mote 8, Nicholas Lewis o Gastell Hean 8; roedd gan blwyf Tyddewi 249 o dai yn 1670, wedi’u cyfrif o’r rhôl, gan gynnwys 104 o dlodion nad oeddent yn atebol i’r dreth.",
         _WWHR),
    _src("h1845", "Hansard, 18 March 1845", "Hansard, 18 Mawrth 1845", "The Window Duties (HC Deb 18 March 1845 vol 78 cc1054–93)",
         "House of Commons debate (Historic Hansard)", "Dadl Tŷ’r Cyffredin (Historic Hansard)",
         "Lord Duncan moved for a select committee on the window duties and read out cases decided by the judges: William Davies, of Corrys, surcharged for a window in his garret, opened not for light but to let in air for drying skins; Mrs Jane Evans, of Dinas, tollgate-keeper, a widow so poor that she was exempt from poor’s rates, who had opened two more windows, making nine in all: the Commissioners relieved her, but the Judges decided against her; Mr Robert Pritchard, in Wales, surcharged for windows he had stopped up fifteen years before with wood, his outside walls being of stone; after a general re-survey of windows from 1840; the House divided, Ayes 47, Noes 93; D. Morris and R. J. Blewitt among the Ayes.",
         "Cynigiodd yr Arglwydd Duncan bwyllgor dethol ar y dreth ffenestri a darllen achosion a ddyfarnwyd gan y barnwyr: William Davies, o Gorris (‘Corrys’), a godwyd am ffenestr yn ei groglofft, a agorwyd nid er golau ond i adael awyr i mewn i sychu crwyn; Mrs Jane Evans, o Ddinas, ceidwad tollborth, gweddw mor dlawd fel ei bod yn rhydd o dreth y tlodion, a agorodd ddwy ffenestr arall, naw i gyd: rhyddhaodd y Comisiynwyr hi, ond dyfarnodd y Barnwyr yn ei herbyn; Mr Robert Pritchard, yng Nghymru, a godwyd am ffenestri a gaeodd bymtheng mlynedd ynghynt â phren, a’i furiau allanol o garreg; wedi ail-arolwg cyffredinol o’r ffenestri o 1840; rhannodd y Tŷ, 47 o blaid, 93 yn erbyn; D. Morris ac R. J. Blewitt ymysg y rhai o blaid.",
         _H1845),
    _src("h1850", "Hansard, 9 April 1850", "Hansard, 9 Ebrill 1850", "Window Tax (HC Deb 9 April 1850 vol 110 cc68–99)",
         "House of Commons debate (Historic Hansard)", "Dadl Tŷ’r Cyffredin (Historic Hansard)",
         "Viscount Duncan presented petitions praying for the repeal of the window tax and moved its repeal; the House divided, Ayes 77, Noes 80, majority 3; D. Morris among the Ayes.",
         "Cyflwynodd yr Is-iarll Duncan ddeisebau’n gofyn am ddiddymu’r dreth ffenestri a chynnig ei diddymu; rhannodd y Tŷ, 77 o blaid, 80 yn erbyn, mwyafrif o 3; D. Morris ymysg y rhai o blaid.",
         _H1850),
    _src("mps", "Hansard: David Morris; Reginald Blewitt", "Hansard: David Morris; Reginald Blewitt",
         "Historic Hansard, people: Mr David Morris; Mr Reginald Blewitt", "UK Parliament, Historic Hansard (with the History of Parliament Trust)",
         "Senedd y DU, Historic Hansard (gydag Ymddiriedolaeth Hanes y Senedd)",
         "David Morris (died 1864), member for the Carmarthen District of Boroughs from 24 July 1837 to 30 September 1864, born in Carmarthen in 1800, son of William Morris the banker (History of Parliament, members after 1832); Reginald Blewitt (1799–1878), member for the Monmouth District of Boroughs from 24 July 1837 to 1852.",
         "David Morris (bu farw 1864), aelod dros Fwrdeistrefi Caerfyrddin o 24 Gorffennaf 1837 hyd 30 Medi 1864, a aned yng Nghaerfyrddin yn 1800, mab William Morris y bancwr; Reginald Blewitt (1799–1878), aelod dros Fwrdeistrefi Mynwy o 24 Gorffennaf 1837 hyd 1852.",
         "https://api.parliament.uk/historic-hansard/people/mr-david-morris"),
    _src("price", "Dictionary of Welsh Biography: David Price (Dewi Dinorwig)", "Y Bywgraffiadur: David Price (Dewi Dinorwig)",
         "PRICE, DAVID (Dewi Dinorwig; 1804–1874), Congregational minister and writer", "Robert (Bob) Owen, Dictionary of Welsh Biography, National Library of Wales",
         "Robert (Bob) Owen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Born in 1804 in the parish of Llanddeiniolen, Caernarfonshire; ordained on 30 October 1829 at Capel Helyg (Llangybi); minister at Pen-y-bont-fawr, then at Denbigh, where he became known for his radical leanings and published a work advocating exemption for Nonconformists from Church rates; author of Dyddiau y Dreth (Denbigh, 1855); emigrated to the USA in 1857; died in 1874.",
         "Ganed yn 1804 ym mhlwyf Llanddeiniolen, Sir Gaernarfon; ordeiniwyd 30 Hydref 1829 yng Nghapel Helyg (Llangybi); gweinidog ym Mhen-y-bont-fawr, yna yn Ninbych, lle daeth yn adnabyddus am ei radicaliaeth a chyhoeddi gwaith yn dadlau dros ryddhau Anghydffurfwyr rhag treth yr eglwys; awdur Dyddiau y Dreth (Dinbych, 1855); ymfudodd i’r Unol Daleithiau yn 1857; bu farw yn 1874.",
         _PRICE),
    _src("gwynedd", "Gwynedd Archives: the history of your house", "Archifau Gwynedd: hanes eich tŷ",
         "Guide: How to Discover the History of your House", "Gwynedd Archives Service, Gwynedd Council", "Gwasanaeth Archifau Gwynedd, Cyngor Gwynedd",
         "Window Taxation records are available in the Record Office in Llangefni for parishes in Anglesey for the period 1719–1786; Tithe Maps of every parish were drawn up following the Tithe Commutation Act of 1836, with apportionments naming owners, occupiers, acreage and often field names.",
         "Mae cofnodion y Dreth Ffenestri ar gael yn y Swyddfa Gofnodion yn Llangefni ar gyfer plwyfi Môn am y cyfnod 1719–1786; lluniwyd Mapiau Degwm pob plwyf yn dilyn Deddf Cyfnewid y Degwm 1836, gyda rhestrau pennu’n enwi perchnogion, deiliaid, erwau ac yn aml enwau caeau.",
         _GWY),
    _src("cra", "Compulsory Church Rate Abolition Act 1868", "Deddf Diddymu Treth Eglwys Orfodol 1868",
         "Compulsory Church Rate Abolition Act 1868 (31 & 32 Vict. c. 109)", "legislation.gov.uk, The National Archives", "legislation.gov.uk, Yr Archifau Cenedlaethol",
         "The Act of 1868 that ended compulsory church rates.", "Deddf 1868 a roddodd ben ar dreth eglwys orfodol.",
         _CRA),
])

TITLE = "The Window Tax and Other Old Taxes in Wales"
TITLE_CY = "Y Dreth Ffenestri a Hen Drethi Eraill yng Nghymru"

# shared cite keys already in cites.S
_FEL = "[[cite:t10t4b-felinheli-walks]]"
_CAERGAI = "[[cite:d5s-cadwlb-caergai]]"
_PENARTH = "[[cite:d7s-cadw-pennarth-lb]]"
_CDF = "[[cite:fw0712a-oxf-cardiff]]"
_NANT = "[[cite:co-nant-museum]]"
_TOLLHOUSE = "[[cite:rr-tollhouse]]"
_REES = "[[cite:rr-bangor]]"
_LIME = "[[cite:rr-hansard]]"
_PCW = "[[cite:g41-pcw-rebecca]]"
_TITHE = "[[cite:b3l-pcw-tithe]]"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "Walk down Beach Road in Y Felinheli, beside the Menai, and look at the old houses there. Some of them began as workshops where the sails of the slate ships were made and mended, and two of them still show windows filled in with stone. They were blocked up to escape the window tax, which was paid here until 1851." + _FEL + " Those dark squares in a Welsh wall are the marks of a long story: two hundred years in which the state taxed the fire on the hearth, the light at the window, the glass in the frame, the road to market and a tenth of the harvest.",
    "This is the story of those old taxes in Wales, and of how the Cymry (the Welsh) lived with them, argued against them and outlasted them, from the hearth tax of Charles II to the year 1851, when the window tax was swept away.",
    "|| The hearth tax | 1662 to 1689: a shilling for every hearth and stove, twice a year",
    "|| The window tax | 1696 to 1851: charged by the number of windows in a house",
    "|| The glass tax | 1746 to 1845: a duty on the glass itself, window glass included",
    "|| Still to be seen | Blocked windows on Beach Road, Y Felinheli; the Penparcau tollhouse of 1771 at St Fagans",
    "|| How we know | Recorded: the hearth tax rolls, the Acts of Parliament, Hansard and the county record offices",
    "## A Shilling for Every Fire",
    "After the Restoration of 1660 the new king, Charles II, was short of money, and in 1662 Parliament gave him a tax on every dwelling house in England and Wales. It was charged at one shilling for every fire-hearth and stove, paid in two halves through the year by the person who lived in the house, not by the landlord. The poor were let off: anyone excused the church and poor rates by poverty, or whose house was worth no more than twenty shillings a year and who held no land worth twenty shillings and no goods worth ten pounds. Furnaces, kilns and private ovens were free too." + c("hearth"),
    "The tax was hated from the start, because the constable had to come into the house and count the fires. The assessors were known as the ‘chimney-men’. From 1664 the collection was taken over by the king’s own officers and let out to tax farmers, who pressed for every farthing." + c("hearth", "jep") + " The tax brought in between £170,000 and £200,000 a year, until William III and Mary did away with it in 1689 ‘in order to erect a lasting monument of their Majesties’ goodness in every hearth in the kingdom’." + c("hearth"),
    "## Counting the Hearths of Wales",
    "The chimney-men left behind something of great value: lists of almost every householder in Wales, with the number of fires in each house. In Merioneth in 1662 the house of Caer Gai, near Llanuwchllyn, built inside a Roman fort, was counted with ten hearths. Its owner, Captain Rowland Vaughan, poet and translator, had seen it burned by Parliament’s soldiers in August 1645 and had rebuilt it after coming home from Chester Castle." + _CAERGAI + " In Llŷn, John Wynn of Penarth Fawr was taxed for three hearths in 1662." + _PENARTH + " In the south, the hearth tax of the 1660s shows Cardiff as a modest town of some 1,600 people." + _CDF,
    "-> place-caer-gai.html | Caer Gai",
    "-> place-penarth-fawr.html | Penarth Fawr",
    "The fullest Welsh roll is the one for Pembrokeshire in 1670. It lists the householders of every parish in two groups: ‘Persons Lyable’, who paid, and ‘Paupers Certified’, who were too poor to pay. It was checked by the king’s officers and the petty constables of each parish and certified to the justices at the county sessions in January." + c("roll") + " Line after line it reads one hearth, or two.",
    "The great houses stand out among them. Lewis Wogan of Boulston paid for thirteen hearths, Sir Erasmus Philipps of Picton Castle for ten, and Sir John Stepney at Prendergast for nine. In the little city of St Davids, where the bishop’s palace had long been a ruin, the largest house in 1670 had only six hearths, and it belonged to John Owen, sub-chanter of the cathedral. Thomas Hargest, one of the vicars choral, paid for four." + c("green"),
    "-> place-stdavids.html | St Davids",
    "St Davids tells the other side too. The antiquary Francis Green counted 249 houses in the parish in 1670, and 104 of them were ‘paupers’ not liable for the tax at all." + c("green") + " Two homes in every five in the parish of Dewi were too poor to be taxed at all. The roll shows a country of small homes, where a family lived around one hearth, cooked over it and slept beside it.",
    "## The Window Peepers",
    "The relief did not last. William III needed money for his wars and to pay for new coin, because the old silver had been clipped at the edges by forgers. So in 1696, only eight years after the hearth tax ended, a new tax was laid on every inhabited house in England, ‘including Wales’. This time the assessors counted windows. A house with fewer than ten windows paid two shillings a year; one with ten to twenty paid six; one with twenty or more paid ten. Cottages that paid no church or poor rate were left out." + c("window"),
    "Windows had one great advantage for the collector: he could count them from the street. Where the chimney-men had to come inside, the ‘window peepers’ could do their work from outside the wall." + c("jep") + " People soon decided, in a saying of the time, that ‘after all, they had got little by the swap’." + c("window"),
    "They found their own answer. Just as they had pulled down chimneys under the hearth tax, householders now stopped up their windows before the assessor came and opened them again once he had gone. So many did it that the tax brought in less year after year. In 1747 the government recast it: on top of the two shillings, sixpence a window for a house with ten to fourteen windows, ninepence a window for fifteen to nineteen, and a shilling a window for twenty or more, with a fine of twenty shillings for every window opened again without telling the surveyor." + c("window"),
    "## Lighten Our Darkness",
    "Every war raised the tax again. In 1766 it reached houses with seven windows, and the number of houses in England and Wales with exactly seven windows fell by nearly two-thirds." + c("jep") + " In 1784 William Pitt raised it to make up for cutting the duty on tea." + c("window") + " In 1797 his Triple Assessment Act tripled it to pay for the war with France, and the next day thousands of windows were blocked up. On some of the new walls someone chalked a prayer: ‘Lighten our darkness we beseech thee, O Pitt!’" + c("jep"),
    "At its height a house with seven windows paid a pound a year, one with eight paid £1 13s., and one with nine paid £2 2s., climbing step by step to £93 2s. 6d. for a mansion of 180 windows." + c("window") + "",
    "The countryside won some relief. In 1817 one glazed window in a farmhouse dairy or cheese-room was let off the tax. In 1823 the duties were cut by half, and three shop windows on the ground floor were set free. In 1825 every house with fewer than eight windows was freed, and a farmhouse could have a second free window for the cheese-room. In 1834 farmhouses on farms rented at less than £200 a year were exempted." + c("window") + "",
    "## Small Windows in Welsh Walls",
    "The homes of the poor had never held much glass. At St Fagans stands Nant Wallter, a farm labourer’s cottage built about 1770 at Taliaris in Carmarthenshire, with walls of clom, a thatched roof and small windows with no glass at all. The first family known to have lived there, in 1786, was that of Morgan David Morgan, who worked on the Taliaris estate and rented the cottage from it." + _NANT + " A cottage that paid no church or poor rate lay outside the window tax altogether." + c("window"),
    "-> story-cottages.html | Cottages of Wales",
    "In the towns and the ports it was another matter. The sail-makers of Y Felinheli worked by daylight, and a workshop needed light; yet two of their buildings on Beach Road still keep the windows they filled in to pay less." + _FEL + " The records of the tax survive in the county record offices: at Llangefni, the window tax assessments for the parishes of Anglesey run from 1719 to 1786." + c("gwynedd"),
    "-> town-y-felinheli.html | Y Felinheli",
    "## Welsh Cases Before the Judges",
    "From 1840 the government ordered a fresh survey of every window in the kingdom, and the surveyors went hunting. When Lord Duncan rose in the House of Commons on 18 March 1845 to ask for an inquiry into the window duties, he read out cases the judges had decided, and Welsh names stood among them." + c("h1845"),
    "William Davies of Corris, spelt ‘Corrys’ in the report, was charged for a window in his garret. He said he had opened it not for light but to let in air for drying skins; the judges held him liable. Mrs Jane Evans of Dinas, a tollgate-keeper and a widow so poor that she paid no poor rate, had opened two more windows, making nine in all. The local commissioners let her off, but the judges decided against her. And Robert Pritchard, ‘in Wales’, was charged for windows he had stopped up with wood fifteen years before, the outside walls of his house being of stone." + c("h1845"),
    "The House voted the inquiry down by 93 votes to 47. Among the 47 were two members for Welsh seats: David Morris, banker’s son and member for the Carmarthen boroughs, and Reginald Blewitt, member for the Monmouth boroughs." + c("h1845", "mps"),
    "## A Tax on the Glass Itself",
    "Even an honest window cost more because of a second tax. A duty on glass was first laid in 1695 and soon taken off again, but in 1746 the government revived it to pay for its wars, this time as a duty on the materials of glass, window glass among them. It was doubled in 1777 and raised again and again, until in 1812 crown glass for windows paid £3 13s. 6d. for every hundredweight. By 1835 the duty on crown glass came to two or two and a half times what the glass cost to make. Sir Robert Peel ended it in 1845." + c("glass") + " For a hundred years the glass in a Welsh window was taxed twice: once when it was made, and again every year it let in the light.",
    "## Tithes, Church Rates and Tolls",
    "The window tax was only one weight on a Welsh family. In the hard years before Rebecca, the small farmers of the south-west were paying high rents, the tithe, the poor rate and the turnpike tolls, even as poor harvests drove their prices down." + _PCW,
    "The tithe gave a tenth of each year’s produce to the Established Church, paid at first in crops and wool. The Tithe Commutation Act of 1836 turned it into a money payment, and every parish in Wales was mapped field by field to work out who owed what." + c("gwynedd") + _TITHE + " Most Welsh farmers by then worshipped in their own chapels, built and kept from their own pockets, and in the 1880s their refusal to pay became the tithe war." + _TITHE,
    "-> battle-the-tithe-war-mochdre.html | The Tithe War at Mochdre",
    "The church rate, levied on every parish to keep up the parish church, fell on chapel people too, and they argued against it in print. David Price, known as Dewi Dinorwig, was born in 1804 in the parish of Llanddeiniolen, a few miles from Y Felinheli. As a Congregational minister in Denbigh he published a work arguing that Nonconformists should be free of church rates, and in 1855 he printed Dyddiau y Dreth, ‘the days of the tax’." + c("price") + " Compulsory church rates were abolished by Act of Parliament in 1868." + c("cra"),
    "-> town-denbigh.html | Denbigh",
    "Then there were the roads. The turnpike trusts borrowed money from landowners and paid it back from tolls. The tollhouse at Penparcau, outside Aberystwyth, was built in 1771 for £40, four times the cost of a mud and thatch cottage, and David Jones of Dihewid was its first gatekeeper. Farmers carting lime or corn could be charged more than once in a single day, on top of rent, tithe and taxes." + _TOLLHOUSE + " In 1844 Colonel Thomas Wood, member for Brecknockshire, told the Commons that a farmer paid three or four shillings in tolls on a cartload of lime that had cost half a crown: ‘The tolls were most irritating, and were the cause of the late outrages in Wales.’" + _LIME,
    "Those ‘outrages’ were the work of Rebecca. On 13 May 1839 the new tollgate at Efail-wen was pulled down, and over the next five years Rebecca and her daughters broke gate after gate across the south-west until the government reformed the roads." + _REES + " Even in Y Felinheli, when Caernarfon Road was opened in the 1850s, its tollhouse became the most profitable in north Wales." + _FEL,
    "-> story-rebecca-riots.html | Rebecca’s Roads",
    "## The Light Comes Back",
    "By 1850 the window tax had few friends left. Doctors and reformers said it shut light and air out of the homes of the poor, and Charles Dickens wrote that ‘the adage “free as air” has become obsolete by Act of Parliament’." + c("jep") + " On 9 April 1850 Lord Duncan, now Viscount Duncan, presented petitions for repeal and moved that the tax be ended. The government held on by just three votes, 80 to 77, and David Morris of Carmarthen voted again for repeal." + c("h1850") + " A majority of three decided the fate of the tax." + c("window"),
    "In 1851 the Chancellor, Sir Charles Wood, repealed the window tax. In its place came a tax on the value of a house, charged only on houses worth a rent of £20 a year or more. Shops, licensed inns and beerhouses, and farmhouses paid the lower rate of sixpence in the pound; everyone else paid ninepence." + c("house") + " Cottages and small farms worth less than £20 a year paid nothing at all. The window tax had brought in £1,708,504 in its last full year, 1850." + c("window"),
    "## What the Walls Remember",
    "The tax men have gone, but their marks remain. The hearth tax rolls name the families of Wales, parish by parish, more than a century before the first census, and show a nation of small homes gathered round one fire. The dark squares on Beach Road show sail-makers who gave up daylight sooner than pay. The cases read out in the Commons show a tollgate-keeper in Dinas and a skin-drier in Corris standing up for their windows, and Welsh members voting for repeal in 1845 and again in 1850. The people of Wales paid what the law demanded, argued against what was unjust, and in the end saw the window tax, the glass tax, the church rate and the worst of the tolls swept away.",
    "## Further Reading",
    "Stephen Dowell’s A History of Taxation and Taxes in England (1884), volumes III and IV, tells the full story of the hearth tax, the window tax and the glass duty, and is free on the Internet Archive. The Pembrokeshire hearth roll of 1670 is printed in full in West Wales Historical Records, volume IX, beside Francis Green’s essay Pembrokeshire in By-gone Days. The debates of 1845 and 1850 can be read in Historic Hansard. Wallace Oates and Robert Schwab’s The Window Tax: A Case Study in Excess Burden (2015) shows how the tax changed the shape of houses. My long reads Rebecca’s Roads and Cottages of Wales tell of the tollgates and the homes of the poor, and the cottages and the Penparcau tollhouse can be seen at St Fagans.",
]

P_CY = [
    "Cerddwch ar hyd Lan y Môr yn Y Felinheli, wrth y Fenai, ac edrychwch ar yr hen dai yno. Gweithdai oedd rhai ohonynt ar y dechrau, lle gwnaed a thrwsiwyd hwyliau’r llongau llechi, ac mae dau ohonynt yn dal i ddangos ffenestri wedi’u llenwi â cherrig. Caewyd hwy i osgoi’r dreth ffenestri, a delid yma hyd 1851." + _FEL + " Mae’r sgwariau tywyll hynny mewn mur Cymreig yn olion stori hir: dau gan mlynedd pan drethodd y wladwriaeth y tân ar yr aelwyd, y golau yn y ffenestr, y gwydr yn y ffrâm, y ffordd i’r farchnad a degfed ran y cynhaeaf.",
    "Dyma stori’r hen drethi hynny yng Nghymru, a sut y bu i’r Cymry fyw gyda hwy, dadlau yn eu herbyn a’u goroesi, o dreth yr aelwyd Siarl II hyd y flwyddyn 1851 pan ysgubwyd y dreth ffenestri ymaith.",
    "|| Treth yr aelwyd | 1662 hyd 1689: swllt am bob aelwyd a stof, ddwywaith y flwyddyn",
    "|| Y dreth ffenestri | 1696 hyd 1851: yn ôl nifer y ffenestri mewn tŷ",
    "|| Y dreth wydr | 1746 hyd 1845: toll ar y gwydr ei hun, gwydr ffenestr yn eu plith",
    "|| I’w gweld o hyd | Ffenestri wedi’u cau ar Lan y Môr, Y Felinheli; tollty Penparcau o 1771 yn Sain Ffagan",
    "|| Sut y gwyddom | Wedi’i gofnodi: rholiau treth yr aelwyd, Deddfau Seneddol, Hansard a’r swyddfeydd cofnodion sirol",
    "## Swllt am Bob Tân",
    "Wedi’r Adferiad yn 1660 roedd y brenin newydd, Siarl II, yn brin o arian, ac yn 1662 rhoddodd y Senedd iddo dreth ar bob tŷ annedd yng Nghymru a Lloegr. Codid swllt am bob aelwyd a stof, wedi’i dalu mewn dau hanner drwy’r flwyddyn gan y sawl a drigai yn y tŷ, nid gan y landlord. Rhyddhawyd y tlodion: pawb a esgusodwyd rhag treth yr eglwys a threth y tlodion oherwydd tlodi, neu nad oedd eu tŷ’n werth mwy nag ugain swllt y flwyddyn ac nad oedd ganddynt dir gwerth ugain swllt na nwyddau gwerth deg punt. Roedd ffwrneisi, odynau a ffyrnau preifat yn rhydd hefyd." + c("hearth"),
    "Caseid y dreth o’r dechrau, oherwydd roedd rhaid i’r cwnstabl ddod i mewn i’r tŷ i gyfrif y tanau. ‘Dynion y simnai’ oedd yr enw ar yr aseswyr. O 1664 cymerwyd y casglu gan swyddogion y brenin ei hun a’i osod ar ffarm i gasglwyr trethi, a fynnai bob ffyrling." + c("hearth", "jep") + " Codai’r dreth rhwng £170,000 a £200,000 y flwyddyn, nes i William III a Mari ei diddymu yn 1689 ‘er mwyn codi cofeb barhaol i ddaioni eu Mawrhydi ym mhob aelwyd yn y deyrnas’." + c("hearth"),
    "## Cyfrif Aelwydydd Cymru",
    "Gadawodd dynion y simnai rywbeth gwerthfawr ar eu hôl: rhestrau o bron bob deiliad tŷ yng Nghymru, gyda nifer y tanau ym mhob tŷ. Ym Meirionnydd yn 1662 cyfrifwyd plasty Caer Gai, ger Llanuwchllyn, a godwyd y tu mewn i gaer Rufeinig, â deg aelwyd. Roedd ei berchennog, y Capten Rowland Fychan, bardd a chyfieithydd, wedi gweld milwyr y Senedd yn ei losgi ym mis Awst 1645, ac wedi’i ailgodi wedi dod adref o Gastell Caer." + _CAERGAI + " Yn Llŷn, trethwyd John Wynn o Benarth Fawr am dair aelwyd yn 1662." + _PENARTH + " Yn y de, mae treth yr aelwyd yn y 1660au yn dangos Caerdydd yn dref fach o ryw 1,600 o bobl." + _CDF,
    "-> place-caer-gai.html | Caer Gai",
    "-> place-penarth-fawr.html | Penarth Fawr",
    "Y rhôl Gymreig lawnaf yw un Sir Benfro yn 1670. Mae’n rhestru deiliaid pob plwyf mewn dau grŵp: ‘Persons Lyable’, a dalai, a ‘Paupers Certified’, a oedd yn rhy dlawd i dalu. Fe’i harchwiliwyd gan swyddogion y brenin a chwnstabliaid pob plwyf a’i hardystio i’r ynadon yn sesiwn y sir ym mis Ionawr." + c("roll") + " Llinell ar ôl llinell, un aelwyd a ddarllenir, neu ddwy.",
    "Mae’r plastai mawr yn sefyll allan yn eu plith. Talodd Lewis Wogan o Boulston am dair aelwyd ar ddeg, Syr Erasmus Philipps o Gastell Pictwn am ddeg, a Syr John Stepney yn Prendergast am naw. Yn ninas fechan Tyddewi, lle bu plas yr esgob yn adfail ers tro, dim ond chwe aelwyd oedd gan y tŷ mwyaf yn 1670, ac eiddo John Owen, is-gantor yr eglwys gadeiriol, ydoedd. Talodd Thomas Hargest, un o’r ficeriaid corawl, am bedair." + c("green"),
    "-> place-stdavids.html | Tyddewi",
    "Mae Tyddewi’n dangos yr ochr arall hefyd. Cyfrifodd yr hynafiaethydd Francis Green 249 o dai yn y plwyf yn 1670, a 104 ohonynt yn ‘dlodion’ nad oeddent yn atebol i’r dreth o gwbl." + c("green") + " Roedd dau gartref o bob pump ym mhlwyf Dewi yn rhy dlawd i’w trethu o gwbl. Mae’r rhôl yn dangos gwlad o gartrefi bychain, lle trigai teulu o gwmpas un aelwyd, yn coginio drosti ac yn cysgu wrth ei hymyl.",
    "## Y Sbecwyr Ffenestri",
    "Ni pharhaodd y rhyddhad. Roedd ar William III angen arian at ei ryfeloedd ac i dalu am arian newydd, oherwydd roedd ffugwyr wedi clipio ymylon yr hen arian gleision. Felly yn 1696, wyth mlynedd yn unig wedi diwedd treth yr aelwyd, gosodwyd treth newydd ar bob tŷ annedd yn Lloegr, ‘gan gynnwys Cymru’. Y tro hwn cyfrifai’r aseswyr ffenestri. Talai tŷ â llai na deg ffenestr ddau swllt y flwyddyn; tŷ â deg i ugain, chwech; tŷ ag ugain neu fwy, deg. Gadawyd allan fythynnod nad oeddent yn talu treth yr eglwys na’r tlodion." + c("window"),
    "Roedd gan ffenestri un fantais fawr i’r casglwr: gallai eu cyfrif o’r stryd. Lle bu rhaid i ddynion y simnai ddod i mewn, gallai’r ‘sbecwyr ffenestri’ wneud eu gwaith o’r tu allan i’r mur." + c("jep") + " Buan y penderfynodd pobl, yn ôl dywediad y cyfnod, mai ‘ychydig a gawsant o’r ffeirio wedi’r cyfan’." + c("window"),
    "Cawsant eu hateb eu hunain. Fel y tynasent simneiau i lawr dan dreth yr aelwyd, caeai deiliaid tai eu ffenestri yn awr cyn i’r aseswr ddod a’u hagor eto wedi iddo fynd. Gwnaeth cynifer hynny nes i’r dreth godi llai flwyddyn ar ôl blwyddyn. Yn 1747 ail-luniodd y llywodraeth hi: ar ben y ddau swllt, chwecheiniog y ffenestr am dŷ â deg i bedair ar ddeg o ffenestri, naw ceiniog y ffenestr am bymtheg i bedair ar bymtheg, a swllt y ffenestr am ugain neu fwy, gyda dirwy o ugain swllt am bob ffenestr a ailagorwyd heb ddweud wrth y syrfëwr." + c("window"),
    "## Goleua Ein Tywyllwch",
    "Cododd pob rhyfel y dreth eto. Yn 1766 cyrhaeddodd dai â saith ffenestr, a syrthiodd nifer y tai yng Nghymru a Lloegr ag union saith ffenestr bron ddwy ran o dair." + c("jep") + " Yn 1784 cododd William Pitt hi i wneud iawn am dorri’r doll ar de." + c("window") + " Yn 1797 treblodd ei Ddeddf Asesu Driphlyg hi i dalu am y rhyfel â Ffrainc, a thrannoeth caewyd miloedd o ffenestri. Ar rai o’r muriau newydd ysgrifennodd rhywun weddi mewn sialc: ‘Lighten our darkness we beseech thee, O Pitt!’, sef ‘Goleua ein tywyllwch, atolygwn, O Pitt!’" + c("jep"),
    "Ar ei hanterth talai tŷ â saith ffenestr bunt y flwyddyn, un ag wyth £1 13s., ac un â naw £2 2s., gan ddringo gam wrth gam hyd £93 2s. 6c. am blasty o 180 o ffenestri." + c("window") + "",
    "Enillodd cefn gwlad beth rhyddhad. Yn 1817 rhyddhawyd un ffenestr wydr yn llaethdy neu ystafell gaws ffermdy. Yn 1823 haneriwyd y tollau a rhyddhau tair ffenestr siop ar y llawr isaf. Yn 1825 rhyddhawyd pob tŷ â llai nag wyth ffenestr, a gallai ffermdy gael ail ffenestr rydd i’r ystafell gaws. Yn 1834 rhyddhawyd ffermdai ar ffermydd ar rent o lai na £200 y flwyddyn." + c("window") + "",
    "## Ffenestri Bychain mewn Muriau Cymreig",
    "Ni fu llawer o wydr erioed yng nghartrefi’r tlodion. Yn Sain Ffagan saif Nant Wallter, bwthyn gwas fferm a godwyd tua 1770 yn Nhaliaris, Sir Gaerfyrddin, â waliau clom, to gwellt a ffenestri bach heb wydr o gwbl. Y teulu cyntaf y gwyddys iddo fyw yno, yn 1786, oedd teulu Morgan David Morgan, a weithiai ar stad Taliaris ac a rentai’r bwthyn ganddi." + _NANT + " Roedd bwthyn nad oedd yn talu treth yr eglwys na’r tlodion y tu allan i’r dreth ffenestri yn llwyr." + c("window"),
    "-> story-cottages.html | Bythynnod Cymru",
    "Yn y trefi a’r porthladdoedd roedd hi’n wahanol. Gweithiai gwneuthurwyr hwyliau’r Felinheli wrth olau dydd, ac roedd ar weithdy angen golau; eto mae dau o’u hadeiladau ar Lan y Môr yn dal i gadw’r ffenestri a lenwyd ganddynt i dalu llai." + _FEL + " Mae cofnodion y dreth wedi goroesi yn y swyddfeydd cofnodion sirol: yn Llangefni, mae asesiadau’r dreth ffenestri ar gyfer plwyfi Môn yn rhedeg o 1719 hyd 1786." + c("gwynedd"),
    "-> town-y-felinheli.html | Y Felinheli",
    "## Achosion Cymreig Gerbron y Barnwyr",
    "O 1840 gorchmynnodd y llywodraeth arolwg newydd o bob ffenestr yn y deyrnas, ac aeth y syrfewyr i hela. Pan gododd yr Arglwydd Duncan yn Nhŷ’r Cyffredin ar 18 Mawrth 1845 i ofyn am ymchwiliad i’r dreth ffenestri, darllenodd achosion a ddyfarnwyd gan y barnwyr, ac roedd enwau Cymreig yn eu plith." + c("h1845"),
    "Codwyd tâl ar William Davies o Gorris, a sillafwyd ‘Corrys’ yn yr adroddiad, am ffenestr yn ei groglofft. Dywedodd iddo ei hagor nid er mwyn golau ond i adael awyr i mewn i sychu crwyn; dyfarnodd y barnwyr ei fod yn atebol. Roedd Mrs Jane Evans o Ddinas, ceidwad tollborth a gweddw mor dlawd fel nad oedd yn talu treth y tlodion, wedi agor dwy ffenestr arall, naw i gyd. Rhyddhaodd y comisiynwyr lleol hi, ond dyfarnodd y barnwyr yn ei herbyn. A chodwyd tâl ar Robert Pritchard, ‘yng Nghymru’, am ffenestri a gaeodd â phren bymtheng mlynedd ynghynt, a muriau allanol ei dŷ o garreg." + c("h1845"),
    "Gwrthododd y Tŷ yr ymchwiliad o 93 pleidlais i 47. Ymysg y 47 roedd dau aelod dros seddau Cymreig: David Morris, mab bancwr ac aelod dros fwrdeistrefi Caerfyrddin, a Reginald Blewitt, aelod dros fwrdeistrefi Mynwy." + c("h1845", "mps"),
    "## Treth ar y Gwydr ei Hun",
    "Costiai hyd yn oed ffenestr onest fwy oherwydd ail dreth. Gosodwyd toll ar wydr gyntaf yn 1695 a’i thynnu’n fuan wedyn, ond yn 1746 adferodd y llywodraeth hi i dalu am ei rhyfeloedd, y tro hwn fel toll ar ddefnyddiau gwydr, gwydr ffenestr yn eu plith. Fe’i dyblwyd yn 1777 a’i chodi dro ar ôl tro, nes bod gwydr ffenestr yn 1812 yn talu £3 13s. 6c. am bob canpwys. Erbyn 1835 roedd y doll ar wydr ffenestr ddwywaith neu ddwywaith a hanner gymaint â chost gwneud y gwydr. Rhoddodd Syr Robert Peel ben arni yn 1845." + c("glass") + " Am gan mlynedd trethwyd y gwydr mewn ffenestr Gymreig ddwywaith: unwaith pan wnaed ef, ac eto bob blwyddyn y gadawai’r golau i mewn.",
    "## Degwm, Treth yr Eglwys a Thollau",
    "Dim ond un baich ar deulu Cymreig oedd y dreth ffenestri. Yn y blynyddoedd caled cyn Beca, roedd ffermwyr bach y de-orllewin yn talu rhenti uchel, y degwm, treth y tlodion a thollau’r ffyrdd tyrpeg, hyd yn oed wrth i gynaeafau gwael wthio’u prisiau i lawr." + _PCW,
    "Rhoddai’r degwm ddegfed ran o gynnyrch pob blwyddyn i’r Eglwys Wladol, wedi’i dalu ar y dechrau mewn cnydau a gwlân. Trodd Deddf Cyfnewid y Degwm 1836 ef yn daliad mewn arian, a mapiwyd pob plwyf yng Nghymru gae wrth gae i weld pwy oedd yn ddyledus am beth." + c("gwynedd") + _TITHE + " Addolai’r rhan fwyaf o ffermwyr Cymru erbyn hynny yn eu capeli eu hunain, a godwyd ac a gynhelid o’u pocedi eu hunain, ac yn y 1880au trodd eu gwrthod talu yn Rhyfel y Degwm." + _TITHE,
    "-> battle-the-tithe-war-mochdre.html | Rhyfel y Degwm ym Mochdre",
    "Syrthiai treth yr eglwys, a godid ar bob plwyf i gynnal eglwys y plwyf, ar bobl y capel hefyd, a dadleuent yn ei herbyn mewn print. Ganed David Price, a adwaenid fel Dewi Dinorwig, yn 1804 ym mhlwyf Llanddeiniolen, ychydig filltiroedd o’r Felinheli. Fel gweinidog gyda’r Annibynwyr yn Ninbych cyhoeddodd waith yn dadlau y dylai Anghydffurfwyr fod yn rhydd o dreth yr eglwys, ac yn 1855 argraffodd Dyddiau y Dreth." + c("price") + " Diddymwyd treth eglwys orfodol gan Ddeddf Seneddol yn 1868." + c("cra"),
    "-> town-denbigh.html | Dinbych",
    "Yna roedd y ffyrdd. Benthycai’r ymddiriedolaethau tyrpeg arian gan dirfeddianwyr a’i dalu’n ôl o’r tollau. Codwyd tollty Penparcau, y tu allan i Aberystwyth, yn 1771 am £40, pedair gwaith cost bwthyn mwd a gwellt, a David Jones o Ddihewyd oedd ei geidwad cyntaf. Gallai ffermwyr a gludai galch neu ŷd dalu fwy nag unwaith mewn un diwrnod, ar ben rhent, degwm a threthi." + _TOLLHOUSE + " Yn 1844 dywedodd y Cyrnol Thomas Wood, aelod dros Sir Frycheiniog, wrth Dŷ’r Cyffredin fod ffermwr yn talu tri neu bedwar swllt mewn tollau ar lwyth o galch a gostiodd hanner coron: ‘The tolls were most irritating, and were the cause of the late outrages in Wales.’" + _LIME,
    "Gwaith Beca oedd yr ‘helyntion’ hynny. Ar 13 Mai 1839 tynnwyd tollborth newydd Efail-wen i lawr, a thros y pum mlynedd nesaf torrodd Beca a’i merched glwyd ar ôl clwyd ar draws y de-orllewin nes i’r llywodraeth ddiwygio’r ffyrdd." + _REES + " Hyd yn oed yn Y Felinheli, pan agorwyd Ffordd Caernarfon yn y 1850au, ei thollty hi oedd y mwyaf proffidiol yng ngogledd Cymru." + _FEL,
    "-> story-rebecca-riots.html | Ffyrdd Beca",
    "## Daw’r Golau’n Ôl",
    "Erbyn 1850 ychydig o gyfeillion oedd gan y dreth ffenestri. Dywedai meddygon a diwygwyr ei bod yn cau golau ac awyr allan o gartrefi’r tlodion, ac ysgrifennodd Charles Dickens fod yr hen ddywediad ‘mor rhydd â’r awyr’ wedi darfod drwy Ddeddf Seneddol." + c("jep") + " Ar 9 Ebrill 1850 cyflwynodd yr Arglwydd Duncan, yn awr yr Is-iarll Duncan, ddeisebau dros ei diddymu a chynnig rhoi terfyn ar y dreth. Daliodd y llywodraeth ei gafael o dair pleidlais yn unig, 80 i 77, a phleidleisiodd David Morris o Gaerfyrddin eto dros ei diddymu." + c("h1850") + " Mwyafrif o dri a benderfynodd dynged y dreth." + c("window"),
    "Yn 1851 diddymodd y Canghellor, Syr Charles Wood, y dreth ffenestri. Yn ei lle daeth treth ar werth tŷ, a godid dim ond ar dai gwerth rhent o £20 y flwyddyn neu fwy. Talai siopau, tafarnau a thai cwrw trwyddedig, a ffermdai y gyfradd isaf o chwecheiniog y bunt; talai pawb arall naw ceiniog." + c("house") + " Ni thalai bythynnod a ffermydd bychain gwerth llai na £20 y flwyddyn ddim o gwbl. Cododd y dreth ffenestri £1,708,504 yn ei blwyddyn lawn olaf, 1850." + c("window"),
    "## Yr Hyn a Gofia’r Muriau",
    "Mae dynion y dreth wedi mynd, ond mae eu holion yn aros. Mae rholiau treth yr aelwyd yn enwi teuluoedd Cymru, plwyf wrth blwyf, fwy na chanrif cyn y cyfrifiad cyntaf, ac yn dangos cenedl o gartrefi bychain wedi ymgasglu o gwmpas un tân. Mae’r sgwariau tywyll ar Lan y Môr yn dangos gwneuthurwyr hwyliau a roddodd y gorau i olau dydd yn hytrach na thalu. Mae’r achosion a ddarllenwyd yn Nhŷ’r Cyffredin yn dangos ceidwad tollborth yn Ninas a sychwr crwyn yng Nghorris yn sefyll dros eu ffenestri, ac aelodau Cymreig yn pleidleisio dros ddiddymu yn 1845 ac eto yn 1850. Talodd pobl Cymru yr hyn a fynnai’r gyfraith, dadleuasant yn erbyn yr hyn oedd yn anghyfiawn, ac yn y diwedd gwelsant y dreth ffenestri, y dreth wydr, treth yr eglwys a’r gwaethaf o’r tollau yn cael eu hysgubo ymaith.",
    "## Darllen Pellach",
    "Mae A History of Taxation and Taxes in England (1884) Stephen Dowell, cyfrolau III a IV, yn adrodd holl hanes treth yr aelwyd, y dreth ffenestri a’r doll ar wydr, ac mae am ddim ar yr Internet Archive. Argraffwyd rhôl aelwydydd Sir Benfro 1670 yn llawn yn West Wales Historical Records, cyfrol IX, ochr yn ochr ag ysgrif Francis Green, Pembrokeshire in By-gone Days. Gellir darllen dadleuon 1845 a 1850 yn Historic Hansard. Mae The Window Tax: A Case Study in Excess Burden (2015) gan Wallace Oates a Robert Schwab yn dangos sut y newidiodd y dreth siâp tai. Mae fy erthyglau Ffyrdd Beca a Bythynnod Cymru yn adrodd hanes y tollbyrth a chartrefi’r tlodion, a gellir gweld y bythynnod a thollty Penparcau yn Sain Ffagan.",
]

STORY = dict(id="window-tax", era="industrial", art="terrace", mins=12, figs={},
  people=[],
  places=["stdavids", "caer-gai", "penarth-fawr"],
  links=[("town-y-felinheli.html", "Y Felinheli", "Y Felinheli"),
         ("story-rebecca-riots.html", "Rebecca’s Roads", "Ffyrdd Beca"),
         ("story-cottages.html", "Cottages of Wales", "Bythynnod Cymru"),
         ("place-stdavids.html", "St Davids", "Tyddewi"),
         ("place-caer-gai.html", "Caer Gai", "Caer Gai"),
         ("place-penarth-fawr.html", "Penarth Fawr", "Penarth Fawr"),
         ("battle-the-tithe-war-mochdre.html", "The Tithe War at Mochdre", "Rhyfel y Degwm ym Mochdre"),
         ("town-denbigh.html", "Denbigh", "Dinbych"),
         ("story-workhouses-of-wales.html", "Workhouses of Wales", "Tlotai Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Two hundred years of old taxes in Wales: the hearth tax of 1662 and the Pembrokeshire roll of 1670, the window tax of 1696 to 1851 and the blocked windows still seen in Y Felinheli, the glass duty, Welsh cases read out in the Commons in 1845, tithes, church rates and the tolls that roused Rebecca, and the repeal of 1851.",
  sumCy="Dau gan mlynedd o hen drethi yng Nghymru: treth yr aelwyd 1662 a rhôl Sir Benfro 1670, y dreth ffenestri o 1696 hyd 1851 a’r ffenestri caeedig sydd i’w gweld o hyd yn Y Felinheli, y doll ar wydr, achosion Cymreig a ddarllenwyd yn Nhŷ’r Cyffredin yn 1845, y degwm, treth yr eglwys a’r tollau a gododd Beca, a diddymu 1851.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "window-tax": dict(cy_slug="y-dreth-ffenestri", picture="g:place-stfagans",
        related=["rebecca-riots", "cottages", "workhouses-of-wales"],
        subjects=["buildings", "industry"], dwb=[],
        refs=[(_B, "Stephen Dowell", "A History of Taxation and Taxes in England, vols III and IV", "Longmans, Green, London, 1884",
               "The hearth-money, the window tax, the house duty of 1851 and the glass excise, told in full.",
               "Treth yr aelwyd, y dreth ffenestri, treth tai 1851 a’r doll ar wydr, yn llawn.", _DOW3),
              (_B, "Historical Society of West Wales", "West Wales Historical Records, vol. IX", "Carmarthen, 1920–23",
               "The Pembrokeshire hearth roll of 1670 in full, and Francis Green on the houses of St Davids.",
               "Rhôl aelwydydd Sir Benfro 1670 yn llawn, a Francis Green ar dai Tyddewi.", _WWHR),
              (_W, "Wallace E. Oates and Robert M. Schwab", "The Window Tax: A Case Study in Excess Burden", "Journal of Economic Perspectives 29.1, 2015",
               "How the window tax changed the shape of houses, with the rates of 1696 and 1747.",
               "Sut y newidiodd y dreth ffenestri siâp tai, gyda chyfraddau 1696 a 1747.", _JEP),
              (_W, "Historic Hansard", "The Window Duties (18 March 1845); Window Tax (9 April 1850)", "UK Parliament",
               "The Welsh cases read out by Lord Duncan, and the votes for repeal.",
               "Yr achosion Cymreig a ddarllenodd yr Arglwydd Duncan, a’r pleidleisiau dros ddiddymu.", _H1845),
              (_W, "Dictionary of Welsh Biography", "Price, David (Dewi Dinorwig)", "National Library of Wales",
               "The Llanddeiniolen-born minister who wrote against church rates at Denbigh.",
               "Y gweinidog o Landdeiniolen a ysgrifennodd yn erbyn treth yr eglwys yn Ninbych.", _PRICE)]),
}
