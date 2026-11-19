"""The fuller person page of the long read The Black Ox Bank (src/blackox.py, 19 November 2026): David Jones of
Llandovery, of Blaen-nos, founder of Banc yr Eidion Du in 1799. (His bank's life belongs to the Industrial age; the file
sits with the other pages of the long read.) See src/person_long.py for the format.
Sources read 19 November 2026 through the PC (no Wikipedia; the Dictionary of Welsh Biography has no article on him):
the bx-* chips in src/blackox.py. His birth is 1756 on the town plaque and 1758 on the gatepiers; his death 1839 on the
piers and in the bank's records (1840 on the plaque). Nothing negative about the figures of Welsh history.
"""
from refs2 import ENCYC
from blackox import FIGS as _BF, REFS as _BR

CITES = {}
LONG = {}

_R = {it[1]: it for it in _BR["black-ox-bank"]["items"]}

LONG["david-jones-llandovery"] = dict(
    en=[
        "David Jones of Llandovery was a farmer’s son of the Tywi valley who knew the cattle trade from the inside, and who in 1799 opened the bank that west Wales came to trust above all others: Banc yr Eidion Du, the Black Ox Bank. He began it in the back rooms of an inn, carried it through the years when small banks fell all around, and left it to his grandsons strong enough to last until 1909. His ox is still remembered on the High Street of Llandovery.",
        "|| Born | 1756 or 1758, of Blaen-nos, near Llandovery (the plaque and the gatepiers differ)[[cite:bx-plaque,bx-gatepiers]]",
        "|| Founded | The Black Ox Bank, Llandovery, 1799[[cite:bx-hub,bx-cadw-kingshead]]",
        "|| Office | High Sheriff of Carmarthenshire, in the 1820s[[cite:bx-gatepiers]]",
        "|| Died | 1839, a wealthy man[[cite:bx-hub,bx-gatepiers]]",
        "## A farmer’s son of Blaen-nos",
        "David Jones was the son of a farmer near Llandovery, and he is remembered by the name of his home, Blaen-nos.[[cite:bx-hub,bx-gatepiers]] The memorials do not agree on the year he was born: the plaque that Llandovery Town Council put up outside the bank gives 1756, and the inscription on the gatepiers of the bank he founded gives 1758.[[cite:bx-plaque,bx-gatepiers]]",
        "He grew up in country famous for its black cattle, around a town that was a great meeting place of the Carmarthenshire drovers. Every year they gathered the beasts of the Tywi valley into herds and walked them out of Wales, across England to the markets of London, and came home with the money.[[cite:bx-hub]] A boy of Blaen-nos would have known the drovers’ ways from childhood: the herds of two or three hundred head, the smiths who shod the cattle for the hard roads, and the long walk of some twenty miles a day.[[cite:bx-hht,bx-fuw]]",
        "## A man of the cattle trade",
        "David Jones made the cattle trade his own. The preacher Kilsby Jones, who was born in Llandovery in 1813 and knew the town well, said that he ‘thoroughly understood the business of cattle dealer’, and a historian of the churches of Llandovery, writing in 1911, called him an enterprising farmer.[[cite:bx-roberts]] The town plaque calls him simply ‘y porthmon’, the drover.[[cite:bx-plaque]]",
        "He knew what the drovers carried and what they risked. They bought cattle from the farmers and paid them when they returned, settled debts in London for people at home, and carried money from place to place. Highwaymen haunted the roads, and a drover would carry as little coin as he could.[[cite:bx-hub,bx-roberts]] What the drovers needed was someone at home whom everyone could trust with money.",
        "## A marriage and a bank",
        "David Jones married well. His wife brought with her some ten thousand pounds, a great fortune for the time, and it was this money that he used as the capital of his bank.[[cite:bx-hub]] In 1799 he opened it in the rear wing of the King’s Head, an old inn on the corner of Stone Street and the Market Square at Llandovery, where it stayed for almost fifty years.[[cite:bx-cadw-kingshead]]",
        "!! kings-head",
        "He did something that no one else in Wales had done. R. O. Roberts, the historian of Welsh banking, counted forty-two banking partnerships set up in Wales between 1770 and 1815, nearly all of them by landowners, lawyers, manufacturers and merchants; the bank at Llandovery alone seems to have been founded by a man of the drovers’ trade.[[cite:bx-roberts]] In 1832 the Brecon banker John Parry Wilkins told Parliament of a bank whose partners, ‘originally drovers themselves’, would lend eight or ten thousand pounds at a time to buy cattle, and kept an agent at Barnet, where the cattle were sold, to collect the money; Roberts showed that he almost certainly meant David Jones’s bank.[[cite:bx-roberts]]",
        "## The black ox",
        "Like other country banks, the Llandovery bank printed its own notes, and on each one, at the left, was a black ox of the Tywi valley. The ox gave the bank its name, Banc yr Eidion Du, and became a sign of trust: people in west Wales came to trust David Jones’s notes so well that they looked on the notes of the Bank of England with suspicion.[[cite:bx-hub,bx-bm-llandovery]] The British Museum keeps some twenty of his notes, the earliest a ten-pound note of 1800.[[cite:bx-bm-llandovery]]",
        "Many small banks did not survive those years: in the crash of 1825 some seventy failed across Britain.[[cite:bx-cofgar]] Under David Jones’s care the Black Ox came through every one of those storms, and grew.[[cite:bx-hub]]",
        "## His family",
        "His eldest son, Evan Jones, was born in 1785 and became his partner, and by 1817 the bank traded as David Jones, Evan Jones and Company. Evan died young, in 1820.[[cite:bx-roberts]] The bank passed in the end to David Jones’s three grandsons: John, who ran it at Llandovery; David, who ran the branch at Llandeilo from 1842; and William, at Lampeter.[[cite:bx-hub]] The family kept its feet in the cattle trade, and men of Llandovery still remembered ‘the brothers Jones’ as great cattle dealers and founders of the Black Ox Bank.[[cite:bx-mw-picton]]",
        "## A man of Llandovery",
        "David Jones became one of the leading men of his town and county. The gatepiers of his bank record that he served as High Sheriff of Carmarthenshire in the 1820s.[[cite:bx-gatepiers]] By 1836 he owned the King’s Head itself, where his bank had begun, and in 1843 stables were added to it.[[cite:bx-cadw-kingshead]]",
        "He also owned a tavern in the town called the Black Ox, which had been the Plume of Feathers in 1826. On its site, between about 1836 and 1840, he built the handsome house now called Bank House. Despite its name it was never a bank: after his day it was a boarding school for young ladies, and later a part of Llandovery College.[[cite:bx-cadw-bankhouse]]",
        "In 1839, in his last year, his bank took over Jones, Evans and Company of Lampeter, a bank opened there in 1831, and so the Black Ox crossed into Cardiganshire.[[cite:bx-hub,bx-hub-lampeter]] He died that same year, a wealthy man.[[cite:bx-hub,bx-gatepiers]] The town plaque gives 1840.[[cite:bx-plaque]]",
        "## Remembered",
        "His bank outlived him by seventy years. It moved from the King’s Head to 19 Market Square in 1848, and in 1903 the Evans family, who had inherited it, made Prospect House on the High Street its head office. They set his portrait, in plaster relief, in the wall inside, and on the gatepiers in front they carved his memorial: ‘In memory of David Jones of Blaenos … Founded the Bank 1799’.[[cite:bx-cadw-prospect,bx-gatepiers]]",
        "!! prospect",
        "When Lloyds Bank took over the Black Ox in 1909, it was still one of the largest banks in Carmarthenshire. Lloyds kept his black ox on its local cheques for another twenty years, and his initials are still over the door of the bank at Llandovery.[[cite:bx-hub]] Outside, the blue plaque of the town council tells passers-by in Welsh and English that here, in 1799, the drover David Jones of Blaen-nos founded Banc yr Eidion Du.[[cite:bx-plaque]]",
        "!! plaque",
        "He took the trust that the drovers of the Tywi valley had earned on the roads to England and made it into a bank that served west Wales for a hundred and ten years. The whole story of the bank, and of the Black Sheep Bank of Aberystwyth and Tregaron, is told in my long read The Black Ox Bank.",
    ],
    cy=[
        "Mab fferm o ddyffryn Tywi oedd David Jones o Lanymddyfri, a adwaenai fasnach y gwartheg o’r tu mewn, ac a agorodd yn 1799 y banc yr ymddiriedodd gorllewin Cymru ynddo’n fwy na’r un arall: Banc yr Eidion Du. Dechreuodd ef yn ystafelloedd cefn tafarn, ei gario drwy’r blynyddoedd pan syrthiodd banciau bach o’i gwmpas ym mhob man, a’i adael i’w wyrion yn ddigon cryf i barhau hyd 1909. Cofir ei eidion o hyd ar Stryd Fawr Llanymddyfri.",
        "|| Ganed | 1756 neu 1758, o Flaen-nos, ger Llanymddyfri (mae’r plac a’r pyst giât yn anghytuno)[[cite:bx-plaque,bx-gatepiers]]",
        "|| Sefydlodd | Fanc yr Eidion Du, Llanymddyfri, 1799[[cite:bx-hub,bx-cadw-kingshead]]",
        "|| Swydd | Uchel Siryf sir Gaerfyrddin, yn yr 1820au[[cite:bx-gatepiers]]",
        "|| Bu farw | 1839, yn ddyn cyfoethog[[cite:bx-hub,bx-gatepiers]]",
        "## Mab fferm o Flaen-nos",
        "Mab i ffermwr ger Llanymddyfri oedd David Jones, a chofir ef wrth enw ei gartref, Blaen-nos.[[cite:bx-hub,bx-gatepiers]] Nid yw’r cofebion yn cytuno ar flwyddyn ei eni: mae’r plac a osododd Cyngor Tref Llanymddyfri y tu allan i’r banc yn rhoi 1756, ac mae’r arysgrif ar byst giât y banc a sefydlodd yn rhoi 1758.[[cite:bx-plaque,bx-gatepiers]]",
        "Fe’i magwyd mewn gwlad enwog am ei gwartheg duon, o gwmpas tref a oedd yn fan cyfarfod mawr i borthmyn sir Gaerfyrddin. Bob blwyddyn casglent anifeiliaid dyffryn Tywi’n yrroedd a’u cerdded allan o Gymru, ar draws Lloegr i farchnadoedd Llundain, a dod adref â’r arian.[[cite:bx-hub]] Byddai bachgen o Flaen-nos wedi adnabod ffyrdd y porthmyn o’i blentyndod: y gyrroedd o ddau neu dri chant o anifeiliaid, y gofaint a bedolai’r gwartheg ar gyfer y ffyrdd caled, a’r daith hir o tua ugain milltir y dydd.[[cite:bx-hht,bx-fuw]]",
        "## Gŵr masnach y gwartheg",
        "Gwnaeth David Jones fasnach y gwartheg yn eiddo iddo’i hun. Dywedodd y pregethwr Kilsby Jones, a aned yn Llanymddyfri yn 1813 ac a adwaenai’r dref yn dda, ei fod yn deall busnes y deliwr gwartheg yn drwyadl, a galwodd hanesydd eglwysi Llanymddyfri, yn ysgrifennu yn 1911, ef yn ffermwr mentrus.[[cite:bx-roberts]] Mae plac y dref yn ei alw’n syml yn ‘y porthmon’.[[cite:bx-plaque]]",
        "Gwyddai beth a gariai’r porthmyn a beth a fentrent. Prynent wartheg gan y ffermwyr a’u talu pan ddychwelent, talent ddyledion yn Llundain dros bobl gartref, a chludent arian o le i le. Roedd lladron pen ffordd ar y ffyrdd, a chariai porthmon cyn lleied o arian ag y gallai.[[cite:bx-hub,bx-roberts]] Yr hyn yr oedd ei angen ar y porthmyn oedd rhywun gartref y gallai pawb ymddiried arian iddo.",
        "## Priodas a banc",
        "Priododd David Jones yn dda. Daeth ei wraig â thua deng mil o bunnoedd gyda hi, ffortiwn fawr yn y cyfnod, a’r arian hwn a ddefnyddiodd yn gyfalaf i’w fanc.[[cite:bx-hub]] Yn 1799 agorodd ef yn adain gefn y King’s Head, hen dafarn ar gornel Stryd y Cerrig a Sgwâr y Farchnad yn Llanymddyfri, ac yno y bu am bron i hanner can mlynedd.[[cite:bx-cadw-kingshead]]",
        "!! kings-head",
        "Gwnaeth rywbeth na wnaethai neb arall yng Nghymru. Cyfrifodd R. O. Roberts, hanesydd bancio yng Nghymru, ddwy bartneriaeth a deugain o fanciau a sefydlwyd yng Nghymru rhwng 1770 ac 1815, bron pob un gan dirfeddianwyr, cyfreithwyr, gwneuthurwyr a masnachwyr; mae’n ymddangos mai banc Llanymddyfri yn unig a sefydlwyd gan ŵr o fasnach y porthmyn.[[cite:bx-roberts]] Yn 1832 dywedodd y bancwr John Parry Wilkins o Aberhonddu wrth y Senedd am fanc yr oedd ei bartneriaid, ‘yn borthmyn eu hunain yn wreiddiol’, yn benthyca wyth neu ddeng mil o bunnoedd ar y tro i brynu gwartheg, ac yn cadw asiant yn Barnet, lle gwerthid y gwartheg, i gasglu’r arian; dangosodd Roberts mai banc David Jones a olygai bron yn sicr.[[cite:bx-roberts]]",
        "## Yr eidion du",
        "Fel banciau gwlad eraill, argraffai banc Llanymddyfri ei bapurau ei hun, ac ar bob un, ar y chwith, roedd eidion du o ddyffryn Tywi. Rhoddodd yr eidion ei enw i’r banc, Banc yr Eidion Du, a daeth yn arwydd o ymddiriedaeth: daeth pobl gorllewin Cymru i ymddiried cymaint ym mhapurau David Jones fel yr edrychent ar bapurau Banc Lloegr ag amheuaeth.[[cite:bx-hub,bx-bm-llandovery]] Mae’r Amgueddfa Brydeinig yn cadw tua ugain o’i bapurau, y cynharaf yn bapur deg punt o 1800.[[cite:bx-bm-llandovery]]",
        "Ni oroesodd llawer o fanciau bach y blynyddoedd hynny: yng nghwymp 1825 methodd tua saith deg ar draws Prydain.[[cite:bx-cofgar]] Dan ofal David Jones daeth yr Eidion Du drwy bob un o’r stormydd hynny, a thyfu.[[cite:bx-hub]]",
        "## Ei deulu",
        "Ganed ei fab hynaf, Evan Jones, yn 1785, a daeth yn bartner iddo, ac erbyn 1817 masnachai’r banc dan yr enw David Jones, Evan Jones a’u Cwmni. Bu farw Evan yn ifanc, yn 1820.[[cite:bx-roberts]] Aeth y banc yn y diwedd i dri ŵyr David Jones: John, a’i rhedai yn Llanymddyfri; David, a redai’r gangen yn Llandeilo o 1842; a William, yn Llanbedr Pont Steffan.[[cite:bx-hub]] Cadwodd y teulu ei draed ym masnach y gwartheg, a chofiai gwŷr Llanymddyfri am ‘the brothers Jones’ fel delwyr gwartheg mawr a sylfaenwyr Banc yr Eidion Du.[[cite:bx-mw-picton]]",
        "## Gŵr o Lanymddyfri",
        "Daeth David Jones yn un o wŷr blaenllaw ei dref a’i sir. Mae pyst giât ei fanc yn cofnodi iddo wasanaethu’n Uchel Siryf sir Gaerfyrddin yn yr 1820au.[[cite:bx-gatepiers]] Erbyn 1836 ef oedd perchennog y King’s Head ei hun, lle dechreuodd ei fanc, ac yn 1843 ychwanegwyd stablau ato.[[cite:bx-cadw-kingshead]]",
        "Roedd hefyd yn berchen ar dafarn yn y dref o’r enw y Black Ox, a fu’n Plume of Feathers yn 1826. Ar ei safle, rhwng tua 1836 ac 1840, cododd y tŷ hardd a elwir heddiw yn Bank House. Er gwaethaf ei enw ni fu erioed yn fanc: wedi ei ddydd ef bu’n ysgol breswyl i ferched ifainc, ac yn ddiweddarach yn rhan o Goleg Llanymddyfri.[[cite:bx-cadw-bankhouse]]",
        "Yn 1839, ei flwyddyn olaf, cymerodd ei fanc Jones, Evans a’u Cwmni o Lanbedr Pont Steffan drosodd, banc a agorwyd yno yn 1831, ac felly croesodd yr Eidion Du i sir Aberteifi.[[cite:bx-hub,bx-hub-lampeter]] Bu farw yr un flwyddyn, yn ddyn cyfoethog.[[cite:bx-hub,bx-gatepiers]] Mae plac y dref yn rhoi 1840.[[cite:bx-plaque]]",
        "## Ei gofio",
        "Bu ei fanc fyw am saith deg mlynedd ar ei ôl. Symudodd o’r King’s Head i 19 Sgwâr y Farchnad yn 1848, ac yn 1903 gwnaeth teulu Evans, a’i hetifeddodd, Prospect House ar y Stryd Fawr yn brif swyddfa iddo. Gosodasant ei bortread, yn gerfwedd plastr, yn y mur y tu mewn, ac ar y pyst giât o’i flaen cerfiasant ei goffâd: ‘In memory of David Jones of Blaenos … Founded the Bank 1799’.[[cite:bx-cadw-prospect,bx-gatepiers]]",
        "!! prospect",
        "Pan gymerodd Banc Lloyds yr Eidion Du drosodd yn 1909, roedd yn un o fanciau mwyaf sir Gaerfyrddin o hyd. Cadwodd Lloyds ei eidion du ar ei sieciau lleol am ugain mlynedd arall, ac mae ei lythrennau blaen uwchben drws y banc yn Llanymddyfri o hyd.[[cite:bx-hub]] Y tu allan, mae plac glas cyngor y dref yn dweud wrth y rhai sy’n mynd heibio, yn Gymraeg ac yn Saesneg, mai yma, yn 1799, y sefydlodd y porthmon David Jones o Flaen-nos Fanc yr Eidion Du.[[cite:bx-plaque]]",
        "!! plaque",
        "Cymerodd yr ymddiriedaeth a enillodd porthmyn dyffryn Tywi ar y ffyrdd i Loegr a’i gwneud yn fanc a wasanaethodd orllewin Cymru am gant a deg o flynyddoedd. Adroddir holl hanes y banc, a hanes Banc y Ddafad Ddu Aberystwyth a Thregaron, yn fy stori hir Banc yr Eidion Du.",
    ],
    figs={"kings-head": _BF["kings-head"], "prospect": _BF["prospect"], "plaque": _BF["plaque"]},
    refs=[_R["R. O. Roberts"], _R["Francis Green"], _R["A. T. Arber-Cooke"], _R["Lloyds Banking Group Archives"], ENCYC],
)
