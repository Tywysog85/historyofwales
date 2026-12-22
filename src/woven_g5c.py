"""Woven 10-minute pages (Ifan, 3 December 2026): the event pages Gruffudd ap Cynan rebuilds Gwynedd, Jesus College,
Oxford, John Davies’s dictionary, and National Library and Museum, each rewoven as one story in date order.
Sources read for the weave: The History of Gruffydd ap Cynan (trans. Arthur Jones, 1910); J. E. Lloyd, A History of
Wales, vol. II (1911), pp. 462-473; the Dictionary of Welsh Biography (Gruffudd ap Cynan, Hugh Price, Leoline Jenkins,
Henry Vaughan, John Davies, William Salesbury, William Morgan, Thomas Richards, Robert Vaughan, Sir Herbert Lewis);
the Victoria County History of Oxford, vol. III (Jesus College); Jesus College (About us); Cadw (Penmon; the Church
of St Tydecho, Mallwyd, listed building 4756); the Church in Wales heritage record for Penmon; George Borrow, Wild
Wales (1862); Amgueddfa Cymru (the 1922 opening, the history of St Fagans, the seven museums)."""


def _c(key, short, t, by, note, url):
    return key, dict(short=short, t=t, by=by, note=note, url=url, lang="en")


_LLOYD = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LLOYD_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, Longmans, 1911",
             "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II, Longmans, 1911")

CITES = dict([
    # Gruffudd ap Cynan
    _c("g5c7-hist-gcynan",
       ("History of Gruffydd ap Cynan", "Hanes Gruffudd ap Cynan"),
       "The History of Gruffydd ap Cynan",
       ("Arthur Jones (ed. and trans.), Manchester University Press, 1910; on maryjones.us",
        "Arthur Jones (gol. a chyf.), Gwasg Prifysgol Manceinion, 1910; ar maryjones.us"),
       ("Born in Dublin and reared at Swords, son of Cynan king of Gwynedd and Ragnaillt daughter of Olaf, king of Dublin; "
        "imprisoned at Chester ‘in the worst cell, with fetters upon him’, carried out of the city by Cynwrig Hir; Henry I "
        "granted him Llŷn, Eifionydd, Ardudwy and Arllechwedd with the help of Bishop Hervé; when Henry came against him he "
        "moved his people and cattle into the recesses of Eryri, where ‘they did not suffer a single peril’, and the king made "
        "peace; Gwynedd prospered, people planted woods, orchards and gardens; he built great churches, held great feasts and set "
        "his sons over the distant cantrefs; old and blind, he turned to works of mercy; twenty shillings to Christ Church, Dublin, "
        "the same to the chief churches of Ireland, St Davids and the monasteries of Chester and Shrewsbury, more to Bangor, ten "
        "shillings to Holyhead and the same to Penmon, Clynnog, Enlli, Meifod, Llanarmon and Dinerth; to Angharad half his goods "
        "and the harbour of Abermenai; anointed and blessing his sons, he died at eighty-two and was buried at Bangor ‘in a vault at "
        "the left side of the great altar’, mourned by Welshmen, Irishmen and Danes.",
        "Ganed yn Nulyn a’i fagu yn Swords, yn fab i Gynan brenin Gwynedd a Rhanillt ferch Olaf, brenin Dulyn; carcharwyd yng "
        "Nghaer yn y gell waethaf, mewn llyffetheiriau, a’i gario allan o’r ddinas gan Gynwrig Hir; rhoddodd Harri I iddo Lŷn, "
        "Eifionydd, Ardudwy ac Arllechwedd drwy gymorth yr Esgob Hervé; pan ddaeth Harri yn ei erbyn symudodd ei bobl a’u gwartheg "
        "i gilfachau Eryri, lle na ddioddefasant ddim perygl, a gwnaeth y brenin heddwch; ffynnodd Gwynedd, plannwyd coed, "
        "perllannau a gerddi; cododd eglwysi mawr, cynhaliodd wleddoedd a gosod ei feibion dros y cantrefi pell; yn hen ac yn ddall "
        "trodd at weithredoedd trugaredd; ugain swllt i Eglwys Crist, Dulyn, yr un faint i brif eglwysi Iwerddon, Tyddewi a "
        "mynachlogydd Caer ac Amwythig, mwy i Fangor, deg swllt i Gaergybi a’r un faint i Benmon, Clynnog, Enlli, Meifod, Llanarmon "
        "a Dinerth; i Angharad hanner ei dda a harbwr Abermenai; wedi’i eneinio a bendithio’i feibion bu farw’n ddwy a phedwar ugain "
        "a’i gladdu ym Mangor mewn cromen ar ochr chwith yr allor fawr, a galarodd Cymry, Gwyddelod a Daniaid amdano."),
       "https://maryjones.us/ctexts/gruffydd.html"),
    _c("g5c7-dwb-gcynan",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "GRUFFUDD ap CYNAN (c. 1055 - 1137), king of Gwynedd: the years of exile",
       ("Thomas Parry, Dictionary of Welsh Biography, National Library of Wales, 1959",
        "Thomas Parry, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
       ("Born about 1055; landed at Abermenai in 1075; beaten at Bron-yr-erw near Clynnog and fled to Ireland; returned in 1081, "
        "landing at Porth Clais, and with Rhys ap Tewdwr defeated Trahaearn at Mynydd Carn; captured by the Normans at Rug near "
        "Corwen and taken to Chester, while they built castles at Bangor, Caernarfon and Aberlleiniog; free by 1094, when he took "
        "part in the general rising, in which his harpist Gellan was killed; in 1098 the Normans attacked Gwynedd from Chester and Shrewsbury and he fled to Ireland; in "
        "1099 he returned and was allowed to rule Anglesey.",
        "Ganed tua 1055; glaniodd yn Abermenai yn 1075; fe’i curwyd ym Mron-yr-erw ger Clynnog a ffodd i Iwerddon; dychwelodd yn "
        "1081, gan lanio ym Mhorth Clais, a chyda Rhys ap Tewdwr trechodd Drahaearn ym Mynydd Carn; daliwyd ef gan y Normaniaid yn "
        "y Rug ger Corwen a’i gludo i Gaer, tra codent gestyll ym Mangor, Caernarfon ac Aberlleiniog; roedd yn rhydd erbyn 1094, "
        "pan gymerodd ran yn y gwrthryfel cyffredinol, a lladdwyd ei delynor Gellan; yn 1098 ymosododd y Normaniaid ar Wynedd o Gaer ac Amwythig a ffodd i "
        "Iwerddon; yn 1099 dychwelodd a chael rheoli Môn."),
       "https://biography.wales/article/s-GRUF-APC-1055"),
    _c("g5c7-lloyd-1114",
       ("Lloyd, 1911, pp. 463–467", "Lloyd, 1911, tt. 463–467"),
       "A History of Wales, vol. II, chapter XIII: Gwynedd under Henry I",
       _LLOYD_BY,
       ("From 1100 to 1114 Gruffudd made himself master of the land west of the Conwy; Earl Hugh died in 1101, leaving a son of "
        "seven, so the earldom underwent a long minority; in 1114 the princes of Powys took fright, Maredudd ap Bleddyn making his peace and Owain ap Cadwgan withdrawing to the mountains of the west, but it was Gruffudd who had to dread the king; Henry’s army came in three detachments, the Normans of Deheubarth joining the king at Mur y Castell near "
        "Trawsfynydd after he had come by the old Roman road across the Berwyn, and the third under Alexander I of Scotland and Earl "
        "Richard by the coast road; there was no fighting; Gruffudd paid homage and a heavy fine and lost no territory; he was near "
        "sixty; he married Angharad, the flaxen-haired, about 1095; their daughters Gwenllian, Marared, Rhanillt, Susanna and Annest; "
        "about 1120 the elder sons took the field; in 1121 Henry’s expedition against Powys, when Maredudd ap Bleddyn paid 10,000 "
        "cattle; in 1132 Cadwallon was defeated and slain in Nanheudwy near Llangollen.",
        "O 1100 i 1114 gwnaeth Gruffudd ei hun yn feistr ar y wlad i’r gorllewin o Gonwy; bu farw’r Iarll Hugh yn 1101, gan adael mab "
        "saith oed; yn 1114 dychrynodd tywysogion Powys, Maredudd ap Bleddyn yn gwneud heddwch ac Owain ap Cadwgan yn cilio i fynyddoedd y gorllewin, ond Gruffudd a ddylai ofni’r brenin; daeth byddin Harri mewn tair rhan, Normaniaid Deheubarth yn ymuno â’r brenin ym Mur y Castell ger "
        "Trawsfynydd wedi iddo ddod ar hyd yr hen ffordd Rufeinig dros y Berwyn, a’r drydedd dan Alecsander I o’r Alban a’r Iarll "
        "Richard ar hyd ffordd yr arfordir; ni bu ymladd; talodd Gruffudd wrogaeth a dirwy drom ac ni chollodd dir; roedd yn agos at "
        "drigain; priododd Angharad walltwen tua 1095; eu merched Gwenllian, Marared, Rhanillt, Susanna ac Annest; tua 1120 aeth y "
        "meibion hynaf i’r maes; yn 1121 ymgyrch Harri yn erbyn Powys, pan dalodd Maredudd ap Bleddyn 10,000 o wartheg; yn 1132 "
        "trechwyd a lladdwyd Cadwallon yn Nanheudwy ger Llangollen."),
       _LLOYD),
    _c("g5c7-lloyd-1136",
       ("Lloyd, 1911, pp. 462, 472–473", "Lloyd, 1911, tt. 462, 472–473"),
       "A History of Wales, vol. II, chapter XIII: the great revolt of 1136",
       _LLOYD_BY,
       ("Throughout Henry’s reign Gwynedd had been quietly winning back its old freedom and supremacy, out of ken of all but the acutest observers; Gwynedd, which had least felt Henry’s hand, was the centre of the new movement; the chronicler hailed Owain and Cadwaladr "
        "as ‘two bold lions, virtuous, fearless and wise, who guard the churches and their indwellers, defend the poor and overcome "
        "their enemies’; they respected the property of Llanbadarn and restored the Welsh clergy put out for the monks of Gloucester; "
        "about Michaelmas they came again with Gruffudd ap Rhys, foot soldiers innumerable and many hundreds of well-armed horsemen, "
        "and at Crug Mawr, two miles from Cardigan, won a signal victory, driving their enemies to the Teifi, where the bridge broke; "
        "only the castle held out.",
        "Drwy deyrnasiad Harri bu Gwynedd yn dawel adennill ei hen ryddid a’i goruchafiaeth, o olwg pawb ond y craffaf; Gwynedd, a deimlodd law Harri leiaf, oedd canol y mudiad newydd; croesawodd y croniclydd Owain a Chadwaladr fel dau lew "
        "glew, rhinweddol, di-ofn a doeth, a warchodai’r eglwysi a’u trigolion, a amddiffynnai’r tlodion ac a orchfygai eu "
        "gelynion; parchasant eiddo Llanbadarn ac adfer y clerigwyr Cymreig a fwriwyd allan i wneud lle i fynachod Caerloyw; tua "
        "Gŵyl Fihangel daethant eto gyda Gruffudd ap Rhys, gwŷr traed dirifedi a channoedd lawer o farchogion arfog, ac yng "
        "Nghrug Mawr, ddwy filltir o Aberteifi, enillasant fuddugoliaeth fawr, gan yrru eu gelynion i’r Teifi, lle torrodd y bont; "
        "dim ond y castell a ddaliodd."),
       _LLOYD),
    _c("g5c7-lloyd-death",
       ("Lloyd, 1911, pp. 468–469", "Lloyd, 1911, tt. 468–469"),
       "A History of Wales, vol. II, chapter XIII, notes 25–28: Gruffudd’s bequests and burial",
       _LLOYD_BY,
       ("The churches named in his will: Dublin, St Werburgh’s, St Peter’s Shrewsbury, St Davids, Bangor, Holyhead, Penmon, Clynnog, "
        "Bardsey, Meifod, Llanarmon and Dineirth (Llandrillo in Rhos), most of the Welsh ones ancient mother churches with a clas; "
        "Simeon of Clynnog, archdeacon, ‘gwr addfed o oed a doethineb’, died in 1152; Aber Menai ‘the scene of many of his youthful adventures’; following Welsh custom his realm was shared between Owain and "
        "Cadwaladr; he was buried in the presbytery of Bangor Cathedral, to the left of the high altar; ‘So rested at last a man whose life had been troubled and stormy in no common degree.’",
        "Yr eglwysi a enwir yn ei ewyllys: Dulyn, Sant Werburgh, Sant Pedr Amwythig, Tyddewi, Bangor, Caergybi, Penmon, Clynnog, "
        "Enlli, Meifod, Llanarmon a Dineirth (Llandrillo-yn-Rhos), y rhan fwyaf o’r rhai Cymreig yn hen fameglwysi â chlas; Aber "
        "Menai; Simeon o Glynnog, archddiacon, ‘gwr addfed o oed a doethineb’, a fu farw yn 1152; golygfa llawer o anturiaethau ei ieuenctid; yn ôl arfer Cymru rhannwyd ei deyrnas rhwng Owain a Chadwaladr; "
        "claddwyd ef ym mhresbyteri Eglwys Gadeiriol Bangor, i’r chwith o’r allor fawr; felly y cafodd orffwys o’r diwedd ŵr y bu ei fywyd yn helbulus a thymhestlog y tu hwnt i’r cyffredin."),
       _LLOYD),
    _c("g5c7-cadw-penmon",
       ("Cadw: Penmon", "Cadw: Penmon"),
       "Penmon Priory, Cross and St Seiriol’s Well",
       ("Cadw, Welsh Government, visitor page", "Cadw, Llywodraeth Cymru, tudalen ymwelwyr"),
       ("Penmon’s history goes back to the 6th century, when St Seiriol founded a monastery there; the holy well is thought to date "
        "from that time; the priory buildings mostly date from the 13th century, when it joined the Augustinian order; inside the "
        "church, which still serves the parish, stands a 10th-century cross with a shaft carved with frets and plaits; a 15th-century dovecote stands near the priory.",
        "Mae hanes Penmon yn mynd yn ôl i’r chweched ganrif, pan sefydlodd Sant Seiriol fynachlog yno; credir bod y ffynnon sanctaidd "
        "o’r cyfnod hwnnw; daw adeiladau’r priordy yn bennaf o’r drydedd ganrif ar ddeg, pan ymunodd â’r urdd Awstinaidd; yn yr "
        "eglwys, sy’n dal i wasanaethu’r plwyf, saif croes o’r ddegfed ganrif a’i choes wedi’i cherfio â phlethau; saif colomendy o’r bymthegfed ganrif ger y priordy."),
       "https://cadw.gov.wales/visit/places-to-visit/penmon-priory-cross-and-st-seiriols-well"),
    _c("g5c7-ciw-penmon",
       ("Church in Wales heritage record", "Cofnod treftadaeth yr Eglwys yng Nghymru"),
       "Church Heritage Record: St Seiriol, Penmon",
       ("The Church in Wales, Church Heritage Record", "Yr Eglwys yng Nghymru, Cofnod Treftadaeth Eglwysi"),
       ("The nave is the earliest part of the building, from about 1140, early in Owain Gwynedd’s reign; the central tower and "
        "transepts were added in 1160–70; the eastern arch of the crossing is low and plain, the western arch richly carved.",
        "Corff yr eglwys yw’r rhan gynharaf, o tua 1140, yn gynnar yn nheyrnasiad Owain Gwynedd; ychwanegwyd y tŵr canol a’r "
        "croesfreichiau yn 1160–70; mae bwa dwyreiniol y groesfa’n isel a phlaen, a’r bwa gorllewinol wedi’i gerfio’n gyfoethog."),
       None),   # the old Church Heritage Record system is gone (404, no copy found); kept as a reference without a link (audit 21 Dec 2026)
    # Cadw's own listed-building record for the same church (audit 21 Dec 2026); its note holds only what the Cadw report says.
    _c("g5c7-cadw-penmon-church",
       ("Cadw", "Cadw"),
       "Listed building 5525: Priory Church of St Seiriol, Penmon",
       ("Cadw, full report for listed buildings", "Cadw, adroddiad llawn ar adeiladau rhestredig"),
       ("Grade I, listed 30 January 1968; the oldest part of the present building is the nave, built early in the reign of Owain "
        "Gwynedd, about 1140, and the central tower and transepts were added in 1160–70; of the crossing arches the eastern has square jambs "
        "and a plain impost, while the western has carved capitals and imposts enriched with semicircles, triangles and zigzags.",
        "Gradd I, rhestrwyd 30 Ionawr 1968; y rhan hynaf o’r adeilad presennol yw’r corff, a godwyd yn gynnar yn nheyrnasiad Owain "
        "Gwynedd, tua 1140, ac ychwanegwyd y tŵr canol a’r croesfreichiau yn 1160–70; o fwâu’r groesfa mae gan yr un dwyreiniol ystlysbyst sgwâr "
        "a maen cynnal plaen, a chapanau cerfiedig gan yr un gorllewinol, a’i feini cynnal wedi’u haddurno â hanner cylchoedd, trionglau a phatrwm igam-ogam."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5525"),
    # Jesus College
    _c("g5c7-vch-jesus",
       ("Victoria County History, Oxford", "Victoria County History, Rhydychen"),
       "Jesus College, in A History of the County of Oxford, vol. 3: The University of Oxford (1954), pp. 264–279",
       ("British History Online", "British History Online"),
       ("Principals David Lewes (1571), Griffith Lloyd (1572) and Francis Bevans (1586); Griffith Powell principal 1613; Ann Lloyd, "
        "widow of Griffith Lloyd, gave £100 that began the building of about 1613–20; Thelwall’s letters patent of 1622 raised the "
        "fellows and scholars to sixteen each and allowed endowments up to £600 a year, the statutes close to those of Brasenose; "
        "all the old plate (86 lb) went to Charles I; Sir Leoline Jenkins’s bequest raised the revenue by about £700 a year, his collection rich in canon and civil law came to the library, and ‘Sir Leoline’s Divines’ were paid from 1694; the draft statutes were kept unconfirmed for seven years under John Williams; the Rev. Charles Plummer’s books were given to the college library in 1927; Mansell was ejected on 21 May 1648 and restored in 1660; Lord Herbert of "
        "Cherbury gave about 900 books in 1648 and Mansell nearly 600 in 1649; the library of 1679; the chapel screen of 1693; "
        "between 1758 and 1789, 248 entrants from south Wales and 306 from north Wales; the 1857 ordinances kept half the "
        "fellowships Welsh; services in Welsh from 1879 to 1925; the Meyricke Library of 1865; the first Honorary Fellows of 1877, "
        "John Rhŷs, Lewis Morris and J. R. Green; about 150 manuscripts on loan to the Bodleian since 1886, 61 of the fourteenth "
        "century or earlier.",
        "Prifathrawon David Lewes (1571), Griffith Lloyd (1572) a Francis Bevans (1586); Griffith Powell yn brifathro 1613; rhoddodd "
        "Ann Lloyd, gweddw Griffith Lloyd, £100 a gychwynnodd adeiladu tua 1613–20; cododd llythyrau patent Thelwall yn 1622 y "
        "cymrodyr a’r ysgolorion i un ar bymtheg yr un a chaniatáu gwaddol hyd £600 y flwyddyn, y statudau’n debyg i rai Brasenose; "
        "aeth yr holl hen blât (86 pwys) i Siarl I; cododd cymynrodd Syr Leoline Jenkins yr incwm tua £700 y flwyddyn, daeth ei gasgliad cyfoethog o gyfraith eglwysig a sifil i’r llyfrgell, a thelid ‘Sir Leoline’s Divines’ o 1694; cadwyd y statudau drafft heb eu cadarnhau am saith mlynedd dan John Williams; rhoddwyd llyfrau’r Parch. Charles Plummer i lyfrgell y coleg yn 1927; bwriwyd Mansell allan ar 21 Mai 1648 a’i adfer yn 1660; rhoddodd yr Arglwydd "
        "Herbert o Chirbury tua 900 o lyfrau yn 1648 a Mansell bron 600 yn 1649; llyfrgell 1679; sgrîn y capel 1693; rhwng 1758 a "
        "1789, 248 o’r de a 306 o’r gogledd; cadwodd ordinhadau 1857 hanner y cymrodoriaethau’n Gymreig; gwasanaethau Cymraeg o "
        "1879 hyd 1925; Llyfrgell Meyricke 1865; y Cymrodyr Er Anrhydedd cyntaf yn 1877, John Rhŷs, Lewis Morris a J. R. Green; tua "
        "150 o lawysgrifau ar fenthyg i Bodley er 1886, 61 ohonynt o’r bedwaredd ganrif ar ddeg neu’n gynharach."),
       "https://www.british-history.ac.uk/vch/oxon/vol3/pp264-279"),
    _c("g5c7-dwb-hprice",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "PRICE, HUGH (c. 1495 - 1574), founder of Jesus College, Oxford",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born at Brecon, son of Rhys ap Rhys; doctor of canon law at Oxford in 1526; first prebendary of Rochester from 1541; "
        "treasurer of St Davids in 1571; petitioned the queen; the charter names Elizabeth foundress and Price the ‘original "
        "benefactor’, though his own will treats him as founder; land worth £60 a year; died August 1574, buried in Brecon priory.",
        "Ganed yn Aberhonddu, yn fab i Rys ap Rhys; doethur yn y gyfraith eglwysig yn Rhydychen yn 1526; prebendari cyntaf "
        "Rochester o 1541; trysorydd Tyddewi yn 1571; deisebodd y frenhines; mae’r siarter yn enwi Elisabeth yn sylfaenydd a Price "
        "yn ‘original benefactor’, er bod ei ewyllys yn ei drin ef yn sylfaenydd; tir gwerth £60 y flwyddyn; bu farw Awst 1574, a’i "
        "gladdu ym mhriordy Aberhonddu."),
       "https://biography.wales/article/s-PRIC-HUG-1495"),
    _c("g5c7-dwb-ljenkins",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "JENKINS, Sir LEOLINE (1625 - 1685), principal of Jesus College, statesman",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born at Llantrisant in 1625; Cowbridge School; entered Jesus College in 1641; took up arms for the king, then taught pupils "
        "at Llantrithyd; principal 1661–73; judge of the High Court of Admiralty; chief mediator at the Congress of Nijmegen "
        "(1675–9); Secretary of State 1680–4; died 1 September 1685, buried in the college chapel; paid for the library and left "
        "his estate to the college, and provided for Cowbridge grammar school.",
        "Ganed yn Llantrisant yn 1625; Ysgol y Bont-faen; aeth i Goleg Iesu yn 1641; cododd arfau dros y brenin, yna dysgu "
        "disgyblion yn Llantrithyd; prifathro 1661–73; barnwr Llys y Morlys; prif gyfryngwr Cynhadledd Nijmegen (1675–9); "
        "Ysgrifennydd Gwladol 1680–4; bu farw 1 Medi 1685, a’i gladdu yng nghapel y coleg; talodd am y llyfrgell a gadael ei stad i’r "
        "coleg, a darparu ar gyfer ysgol ramadeg y Bont-faen."),
       "https://biography.wales/article/s-JENK-LEO-1625"),
    _c("g5c7-dwb-vaughan",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "VAUGHAN, HENRY (1621 - 1695), poet, and his twin brother THOMAS",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Henry Vaughan, born in 1621 at Trenewydd (Newton), Brecknock, appears to have gone up to Oxford in 1638 as a member of "
        "Jesus College; his twin Thomas entered Jesus College at the end of 1638 and graduated in 1642; Silex Scintillans was "
        "published in 1650; Henry died on 23 April 1695 and was buried at Llansantffraed.",
        "Ymddengys i Henry Vaughan, a aned yn 1621 yn Nhrenewydd, Brycheiniog, fynd i Rydychen yn 1638 fel aelod o Goleg Iesu; aeth "
        "ei efaill Thomas i Goleg Iesu ddiwedd 1638 a graddio yn 1642; cyhoeddwyd Silex Scintillans yn 1650; bu farw Henry ar 23 "
        "Ebrill 1695 a’i gladdu yn Llansanffraid."),
       "https://biography.wales/article/s-VAUG-HEN-1621"),
    _c("g5c7-jesus-today",
       ("Jesus College, Oxford", "Coleg Iesu, Rhydychen"),
       "About us",
       ("Jesus College, Oxford, website", "Coleg Iesu, Rhydychen, gwefan"),
       ("Founded in 1571 by Elizabeth I at the request of Hugh Price, a Welsh lawyer and clergyman; St David’s Day kept each year to "
        "mark its Welsh origins; the Fellows’ Library holds early printed books; today 356 undergraduates, 370 graduate students, "
        "110 Fellows, and more than 6,400 old members in 84 countries.",
        "Sefydlwyd yn 1571 gan Elisabeth I ar gais Hugh Price, cyfreithiwr a chlerigwr o Gymro; cedwir Gŵyl Ddewi bob blwyddyn i "
        "nodi ei wreiddiau Cymreig; mae Llyfrgell y Cymrodyr yn cadw llyfrau printiedig cynnar; heddiw 356 o israddedigion, 370 o "
        "fyfyrwyr graddedig, 110 o Gymrodyr, a mwy na 6,400 o hen aelodau mewn 84 o wledydd."),
       "https://www.jesus.ox.ac.uk/our-community/about-us"),
    _c("g5c7-dwb-powel",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "POWEL, DAVID (c. 1540 - 1598), cleric and historian",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Son of Hywel ap Dafydd ap Gruffudd of Llantysilio and Bryneglwys; went up to Oxford at sixteen and moved to Jesus College "
        "after its foundation, thought to be its first graduate, on 3 March 1572/3; D.D. 1583; vicar of Ruabon (1570) and of "
        "Meifod (1579); chaplain to Sir Henry Sidney, who in September 1583 asked him to prepare Humphrey Llwyd’s translation of "
        "Brut y Tywysogion for the press; Powel made it a much fuller book, ‘corrected, augmented, and continued’ (1584); in 1585 "
        "he published the first printed text of Gerald of Wales’s Itinerarium Cambriae and Descriptio Cambriae; died early in 1598 "
        "and was buried at Ruabon.",
        "Mab Hywel ap Dafydd ap Gruffudd o Landysilio a Bryneglwys; aeth i Rydychen yn un ar bymtheg a symud i Goleg Iesu wedi’i "
        "sefydlu, a chredir mai ef oedd ei raddedig cyntaf, ar 3 Mawrth 1572/3; D.D. 1583; ficer Rhiwabon (1570) a Meifod (1579); "
        "caplan i Syr Henry Sidney, a ofynnodd iddo ym Medi 1583 baratoi cyfieithiad Humphrey Llwyd o Frut y Tywysogion i’r wasg; "
        "gwnaeth Powel lyfr llawer llawnach ohono (1584); yn 1585 cyhoeddodd y testun printiedig cyntaf o Itinerarium Cambriae a "
        "Descriptio Cambriae Gerallt Gymro; bu farw’n gynnar yn 1598 a’i gladdu yn Rhiwabon."),
       "https://biography.wales/article/s-POWE-DAV-1540"),
    _c("g5c7-dwb-prichard",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "PRICHARD, RHYS (Yr Hen Ficer; 1579? - 1644), cleric and poet",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born about 1579, probably at Llandovery; went to Jesus College at about eighteen; graduated in June 1602; presented to the "
        "living of Llandovery on 6 August 1602; chancellor of St Davids from 14 September 1626; died about December 1644; his verses "
        "were first printed by Stephen Hughes by 1658, with a complete edition in 1681.",
        "Ganed tua 1579, yn Llanymddyfri mae’n debyg; aeth i Goleg Iesu tua deunaw oed; graddiodd ym Mehefin 1602; cyflwynwyd iddo "
        "fywoliaeth Llanymddyfri ar 6 Awst 1602; canghellor Tyddewi o 14 Medi 1626; bu farw tua Rhagfyr 1644; argraffwyd ei benillion "
        "gyntaf gan Stephen Hughes erbyn 1658, gydag argraffiad cyflawn yn 1681."),
       "https://biography.wales/article/s-PRIC-RHY-1579"),
    _c("g5c7-dwb-meyrick",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "MEYRICK, EDMUND (1636 - 1713), cleric and benefactor",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born in 1636 at Garthlwyd, Llandderfel; entered Jesus College in 1656 and became a fellow in 1662; held many livings in west "
        "Wales and became treasurer of St Davids in 1690; in 1708 set up a charity school at Carmarthen, which a codicil to his will "
        "moved to Bala, where it became Bala Grammar School; left considerable property to Jesus College, and his name is still "
        "linked with its scholarships; died at Carmarthen and was buried at St Peter’s church.",
        "Ganed yn 1636 yng Ngarthlwyd, Llandderfel; aeth i Goleg Iesu yn 1656 a daeth yn gymrawd yn 1662; daliodd lawer o "
        "fywiolaethau yn y gorllewin a daeth yn drysorydd Tyddewi yn 1690; yn 1708 sefydlodd ysgol elusennol yng Nghaerfyrddin, a "
        "symudwyd gan atodiad i’w ewyllys i’r Bala, lle daeth yn Ysgol Ramadeg y Bala; gadawodd eiddo sylweddol i Goleg Iesu, ac mae "
        "ei enw’n dal ynghlwm wrth ei ysgoloriaethau; bu farw yng Nghaerfyrddin a’i gladdu yn eglwys San Pedr."),
       "https://biography.wales/article/s-MEYR-EDM-1636"),
    _c("g5c7-dwb-mansell",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "MANSELL, FRANCIS (1579 - 1665), three times principal of Jesus College, Oxford",
       ("R. T. Jenkins, Dictionary of Welsh Biography, National Library of Wales", "R. T. Jenkins, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Of the Mansels of Muddlescombe, Kidwelly; entered Jesus College in November 1607; principal from July 1620; deprived with "
        "the fellows in 1648, he went back to Wales and lived at Llantrithyd Court in Glamorgan; in 1651 he returned to Oxford and was "
        "allowed rooms in the tower above the college gate; resigned in 1661, succeeded by Leoline Jenkins; died at the college on 1 "
        "May 1665 and left all his property to it.",
        "O Fanseliaid Muddlescombe, Cydweli; aeth i Goleg Iesu ym mis Tachwedd 1607; prifathro o Orffennaf 1620; difreiniwyd ef a’r "
        "cymrodyr yn 1648, ac aeth yn ôl i Gymru a byw yn Llys Llantrithyd ym Morgannwg; yn 1651 dychwelodd i Rydychen a chael "
        "ystafelloedd yn y tŵr uwchben porth y coleg; ymddiswyddodd yn 1661, a’i olynu gan Leoline Jenkins; bu farw yn y coleg ar 1 "
        "Mai 1665 a gadael ei holl eiddo iddo."),
       "https://biography.wales/article/s-MANS-FRA-1579"),
    _c("g5c7-dwb-rhys",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "RHŶS, Sir JOHN (1840 - 1915), scholar: his Oxford years",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("His first book, Lectures on Welsh Philology (1877); official fellow and bursar of Jesus College in 1881; with D. "
        "Brynmor-Jones, The Welsh People (1900); a member of Lord Aberdare’s committee on education in Wales (1881), of the commission "
        "on land in Wales (1893) and of the commission on the University of Wales (1907), and chairman of the commission on ancient "
        "monuments in Wales; Privy Councillor in 1911; died on 17 December 1915.",
        "Ei lyfr cyntaf, Lectures on Welsh Philology (1877); cymrawd swyddogol a bwrsar Coleg Iesu yn 1881; gyda D. Brynmor-Jones, "
        "The Welsh People (1900); aelod o bwyllgor yr Arglwydd Aberdâr ar addysg yng Nghymru (1881), o’r comisiwn ar y tir yng "
        "Nghymru (1893) ac o’r comisiwn ar Brifysgol Cymru (1907), a chadeirydd y comisiwn ar henebion Cymru; Cyfrin Gynghorydd yn "
        "1911; bu farw ar 17 Rhagfyr 1915."),
       "https://biography.wales/article/s-RHYS-JOH-1840"),
    _c("g5c7-dwb-trh",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "HUGHES, THOMAS ROWLAND (1903 - 1949), poet and novelist",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born at Llanberis on 17 April 1903; first-class honours in English and Welsh at Bangor in 1925; went to Oxford for a B.Litt.; "
        "lecturer at Coleg Harlech 1930–33; organiser of feature programmes for the BBC in Cardiff from 1935; chaired at the National "
        "Eisteddfod of 1937 (Machynlleth) and of 1940; multiple sclerosis from about 1937; his novels O Law i Law (1943), William "
        "Jones (1944), Yr Ogof (1945), Chwalfa (1946) and Y Cychwyn (1947), each published at Christmas; died 24 October 1949.",
        "Ganed yn Llanberis ar 17 Ebrill 1903; anrhydedd dosbarth cyntaf yn Saesneg a Chymraeg ym Mangor yn 1925; aeth i Rydychen am "
        "radd B.Litt.; darlithydd yng Ngholeg Harlech 1930–33; trefnydd rhaglenni nodwedd y BBC yng Nghaerdydd o 1935; cadeiriwyd yn "
        "Eisteddfod Genedlaethol 1937 (Machynlleth) a 1940; sglerosis ymledol o tua 1937; ei nofelau O Law i Law (1943), William "
        "Jones (1944), Yr Ogof (1945), Chwalfa (1946) ac Y Cychwyn (1947), pob un adeg y Nadolig; bu farw 24 Hydref 1949."),
       "https://biography.wales/article/s2-HUGH-ROW-1903"),
    # John Davies's dictionary
    _c("g5c7-dwb-salesbury",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "SALESBURY, WILLIAM (1520? - 1584?), scholar and translator",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("His dictionary of 1547, A Dictionary in Englyshe and Welshe, made for the instruction of his fellow-countrymen in English, "
        "possibly the first book printed in Welsh; Oll Synnwyr pen Kembero ygyd, about 1547, a collection of Welsh proverbs; most of "
        "the New Testament of 1567, published with the Welsh Book of Common Prayer.",
        "Ei eiriadur yn 1547, A Dictionary in Englyshe and Welshe, i ddysgu Saesneg i’w gyd-wladwyr, y llyfr cyntaf efallai i’w "
        "argraffu yn Gymraeg; Oll Synnwyr pen Kembero ygyd, tua 1547, casgliad o ddiarhebion Cymraeg; y rhan fwyaf o Destament "
        "Newydd 1567, a gyhoeddwyd gyda’r Llyfr Gweddi Gyffredin Cymraeg."),
       "https://biography.wales/article/s-SALE-WIL-1520"),
    _c("g5c7-dwb-wmorgan",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "MORGAN, WILLIAM (1545 - 1604), bishop, translator of the Bible into Welsh",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("His Bible was printed in London in 1588, between September and 20 November, with his Psalms printed separately the same year; ‘His work marks the real beginnings of the literature and Protestantism of modern "
        "Wales’; bishop of Llandaff from 30 June 1595 and of St Asaph from 1601; died 10 September 1604.",
        "Argraffwyd ei Feibl yn Llundain yn 1588, rhwng Medi ac 20 Tachwedd, gyda’i Salmau ar wahân yr un flwyddyn; ei waith yw gwir ddechrau llenyddiaeth a Phrotestaniaeth y Gymru fodern; esgob "
        "Llandaf o 30 Mehefin 1595 a Llanelwy o 1601; bu farw 10 Medi 1604."),
       "https://biography.wales/article/s-MORG-WIL-1545"),
    _c("g5c7-dwb-jdavies",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "DAVIES, JOHN (Dr. John Davies of Mallwyd, c. 1567 - 1644): his early years and livings",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born about 1567; his sisters Jane, Catherine and Gwen; graduated at Oxford on 16 March 1593/4; a letter of his (NLW MS "
        "14529E) speaks of a time he lived near Llandaff, perhaps 1595–1601, when William Morgan was bishop there; the sinecure of "
        "Darowen about 1614, exchanged in 1621 for Llanfor; the prebend of Llannefydd in St Asaph in 1617; much of the credit for the "
        "uniform language of the 1620 Bible is now given to him; for further reading the article names Ceri Davies, Dr John Davies of Mallwyd: Welsh Renaissance Scholar (Cardiff, 2004).",
        "Ganed tua 1567; ei chwiorydd Jane, Catherine a Gwen; graddiodd yn Rhydychen ar 16 Mawrth 1593/4; mae llythyr ganddo (LlGC "
        "MS 14529E) yn sôn am gyfnod pan fu’n byw ger Llandaf, efallai 1595–1601, pan oedd William Morgan yn esgob yno; segurswydd "
        "Darowen tua 1614, a gyfnewidiwyd yn 1621 am Lanfor; prebend Llannefydd yn Llanelwy yn 1617; rhoddir iddo bellach lawer o’r "
        "clod am iaith unffurf Beibl 1620; ar gyfer darllen pellach mae’r erthygl yn enwi Ceri Davies, Dr John Davies of Mallwyd: Welsh Renaissance Scholar (Caerdydd, 2004)."),
       "https://biography.wales/article/s-DAVI-JOH-1567"),
    _c("g5c7-cadw-mallwyd",
       ("Cadw listed building 4756", "Adeilad rhestredig Cadw 4756"),
       "Church of St Tydecho, Mallwyd: Full Report for Listed Buildings",
       ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
       ("The church is dedicated to St Tydecho, a Breton saint related to the early Welsh kings, who trained at Llanilltud Fawr; the weatherboarded timber tower is inscribed SOLI DEO SACRUM ANNI CHRISTI MDCXL; three bells of 1642, 1685 and 1738; a gallery was inserted in the nave in 1764; the "
        "seventeenth-century chancel trusses carved with a unicorn and a lion rampant; a fossil mammoth tusk, found between the church "
        "and the river, hangs in the porch; a white marble memorial to Dr John Davies calls him an ‘able exponent of the language and "
        "antiquities of Britain, laying open its annals’; listed Grade II* partly for its long association with one of the greatest "
        "seventeenth-century Welsh scholars, who ‘carried out a number of beneficial works throughout the parish’.",
        "Mae’r eglwys wedi’i chysegru i Sant Tydecho, sant o Lydaw a oedd yn perthyn i frenhinoedd cynnar Cymru ac a hyfforddwyd yn Llanilltud Fawr; mae’r tŵr pren estyllog yn dwyn yr arysgrif SOLI DEO SACRUM ANNI CHRISTI MDCXL; tair cloch o 1642, 1685 a 1738; gosodwyd oriel yn y corff yn 1764; mae "
        "cyplau’r gangell o’r ail ganrif ar bymtheg wedi’u cerfio ag uncorn a llew; mae ysgithr mamoth ffosil, a gafwyd rhwng yr "
        "eglwys a’r afon, yn y porth; mae cofeb farmor wen i Dr John Davies yn ei alw’n ddehonglwr medrus o iaith a hynafiaethau "
        "Prydain; rhestredig Gradd II* yn rhannol am ei chysylltiad hir ag un o ysgolheigion Cymreig mwyaf yr ail ganrif ar bymtheg, "
        "a wnaeth nifer o weithiau buddiol drwy’r plwyf."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4756"),
    _c("g5c7-dwb-trichards",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "RICHARDS, THOMAS (1710 - 1790), cleric and lexicographer, of Coychurch",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("His Antiquae Linguae Britannicae Thesaurus: being a British, or Welsh-English Dictionary (Bristol, 1753; second edition "
        "1759) set out to put into English the grammar (1621) and the Welsh–Latin dictionary (1632) of Dr John Davies of Mallwyd, "
        "with words added from Edward Lhuyd, the Laws of Hywel Dda and the speech of Glamorgan.",
        "Bwriad ei Antiquae Linguae Britannicae Thesaurus: being a British, or Welsh-English Dictionary (Bryste, 1753; ail argraffiad "
        "1759) oedd troi i’r Saesneg ramadeg (1621) a geiriadur Cymraeg–Lladin (1632) Dr John Davies, Mallwyd, gyda geiriau o waith "
        "Edward Lhuyd, Cyfreithiau Hywel Dda a llafar Morgannwg."),
       "https://biography.wales/article/s-RICH-THO-1710"),
    _c("g5c7-borrow-mallwyd",
       ("Borrow, Wild Wales, 1862", "Borrow, Wild Wales, 1862"),
       "Wild Wales, chapter LXXVI: Mallwyd and its Church",
       ("George Borrow, John Murray, 1862; Project Gutenberg", "George Borrow, John Murray, 1862; Project Gutenberg"),
       ("On 31 October 1854 Borrow saw Mallwyd church, whose pulpit was ‘illustrious from having for many years been occupied by one "
        "of the very celebrated men of Wales, namely Doctor John Davies, author of the great Welsh and Latin dictionary, an "
        "imperishable work’; an immense yew grows in the churchyard; the Arran mountains rise beyond the Dyfi; the parsonage stands about a hundred yards south of the church.",
        "Ar 31 Hydref 1854 gwelodd Borrow eglwys Mallwyd, y bu ei phulpud yn enwog am i un o enwogion mawr Cymru ei lenwi am flynyddoedd, "
        "Doctor John Davies, awdur y geiriadur mawr Cymraeg a Lladin, gwaith anfarwol; mae ywen anferth yn y fynwent; mae mynyddoedd "
        "yr Aran yn codi y tu hwnt i’r Ddyfi; saif y persondy tua chan llath i’r de o’r eglwys."),
       "https://www.gutenberg.org/ebooks/648"),
    _c("g5c7-cadw-minllyn",
       ("Cadw listed building 4759", "Adeilad rhestredig Cadw 4759"),
       "Pont Minllyn: Full Report for Listed Buildings",
       ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
       ("The bridge was erected at the expense of Dr John Davies of Mallwyd, ‘who undertook many works of improvement in the area’; "
        "it crosses the Afon Dyfi a little south-west of the modern A470 bridge, in two segmental spans of rubble on a central pier "
        "with cutwaters; the upper structure is lost and grassed over; listed as ‘an important and early road bridge built by the "
        "famous scholar’, and a scheduled ancient monument (ME094).",
        "Codwyd y bont ar draul Dr John Davies, Mallwyd, a wnaeth lawer o welliannau yn yr ardal; mae’n croesi afon Dyfi ychydig i’r "
        "de-orllewin o bont fodern yr A470, mewn dau fwa rwbel ar biler canol â thorddyfroedd; collwyd y rhan uchaf ac mae glaswellt "
        "drosti; rhestredig fel pont ffordd bwysig a chynnar a godwyd gan yr ysgolhaig enwog, ac yn heneb gofrestredig (ME094)."),
       "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4759"),
    _c("g5c7-dwb-rparry",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "PARRY, RICHARD (1560 - 1623), bishop of St Asaph",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born in 1560, son of John ap Harri of Pwllhalog, Cwm; master of Ruthin free school; dean of Bangor in 1599; consecrated "
        "bishop of St Asaph on 30 December 1604; remembered chiefly for the revised Welsh Bible of 1620 and Prayer Book of 1621, "
        "though his brother-in-law Dr John Davies of Mallwyd did most of the work; married Gwen ferch John ap Rhys Wyn about 1598; "
        "died at Dyserth on 26 September 1623, leaving a pension at Jesus College for a poor scholar of Ruthin.",
        "Ganed yn 1560, yn fab i John ap Harri o Bwllhalog, Cwm; meistr ysgol rydd Rhuthun; deon Bangor yn 1599; cysegrwyd yn esgob "
        "Llanelwy ar 30 Rhagfyr 1604; fe’i cofir yn bennaf am Feibl Cymraeg diwygiedig 1620 a Llyfr Gweddi 1621, er mai ei frawd-yng-"
        "nghyfraith Dr John Davies, Mallwyd, a wnaeth y rhan fwyaf o’r gwaith; priododd Gwen ferch John ap Rhys Wyn tua 1598; bu farw "
        "yn Nyserth ar 26 Medi 1623, gan adael pensiwn yng Ngholeg Iesu i ysgolor tlawd o Ruthun."),
       "https://biography.wales/article/s-PARR-RIC-1560"),
    _c("g5c7-dwb-twiliems",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "WILIEMS, THOMAS (c. 1545 - 1622?), of Trefriw: his life",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born in 1545 or 1546, probably in Arllechwedd Isaf, son of Wiliam ap Thomas ap Gronwy and of Catherine, daughter of "
        "Meredydd Wynn of Gwydir; probably schooled at Gwydir, then Oxford; a Thomas Williams was curate at Trefriw in 1573; medical "
        "adviser to his kinsman Sir John Wynn of Gwydir, and called by John Davies ‘a doctor of note’; he copied the Welsh Laws and a "
        "collection of Welsh proverbs; after his death Sir John Wynn arranged for John Davies to edit his dictionary.",
        "Ganed yn 1545 neu 1546, yn Arllechwedd Isaf mae’n debyg, yn fab i Wiliam ap Thomas ap Gronwy ac i Catherine, merch Meredydd "
        "Wynn o Wydir; addysg yng Ngwydir mae’n debyg, yna Rhydychen; roedd Thomas Williams yn gurad Trefriw yn 1573; cynghorydd "
        "meddygol i’w berthynas Syr John Wynn o Wydir, ac fe’i galwyd gan John Davies yn feddyg o fri; copïodd Gyfreithiau Cymru a "
        "chasgliad o ddiarhebion Cymraeg; wedi’i farw trefnodd Syr John Wynn i John Davies olygu ei eiriadur."),
       "https://biography.wales/article/s-WILI-THO-1545"),
    _c("g5c7-dwb-rvaughancg",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "VAUGHAN, ROWLAND (c. 1590 - 1667), of Caer-gai, translator",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born about 1590, eldest son of John Vaughan and Ellen Nanney of Nannau; his Yr Ymarfer o Dduwioldeb (1630) rendered Lewis "
        "Bayly’s The Practice of Piety, with six englynion in its praise by Gruffydd Phylip printed at the start; he made other "
        "translations of religious works, the last published in 1660; his son Edward became rector of Mallwyd in 1664; died 18 "
        "September 1667.",
        "Ganed tua 1590, mab hynaf John Vaughan ac Ellen Nanney o Nannau; roedd ei Yr Ymarfer o Dduwioldeb (1630) yn trosi The "
        "Practice of Piety Lewis Bayly, gyda chwe englyn o glod gan Ruffydd Phylip ar ei ddechrau; gwnaeth gyfieithiadau eraill o "
        "weithiau crefyddol, yr olaf yn 1660; daeth ei fab Edward yn rheithor Mallwyd yn 1664; bu farw 18 Medi 1667."),
       "https://biography.wales/article/s-VAUG-ROW-1590"),
    _c("g5c7-dwb-goronwy",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "OWEN, GORONWY (1723 - 1769), cleric and poet",
       ("D. Gwenallt Jones, Dictionary of Welsh Biography, National Library of Wales", "D. Gwenallt Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born on New Year’s Day 1723 at Rhos-fawr, Llanfair-mathafarn-eithaf, Anglesey; at Friars School, Bangor, from 1737, where he "
        "became a classical scholar; accepted at Jesus College, Oxford, in 1742; curate of his home parish in 1746 and later of "
        "Oswestry, Walton and Northolt; his cywyddau include Cywydd y Farn Fawr; headmaster of the grammar school at William and Mary "
        "College, Williamsburg, from 1758, then minister of St Andrew’s, Brunswick County, Virginia, where he died in July 1769.",
        "Ganed ar Ddydd Calan 1723 yn Rhos-fawr, Llanfair-mathafarn-eithaf, Môn; yn Ysgol Friars, Bangor, o 1737, lle daeth yn "
        "ysgolhaig clasurol; derbyniwyd i Goleg Iesu, Rhydychen, yn 1742; curad ei blwyf genedigol yn 1746 ac wedyn Croesoswallt, "
        "Walton a Northolt; mae ei gywyddau’n cynnwys Cywydd y Farn Fawr; prifathro ysgol ramadeg Coleg William and Mary, "
        "Williamsburg, o 1758, yna gweinidog St Andrew’s, Swydd Brunswick, Virginia, lle bu farw ym mis Gorffennaf 1769."),
       "https://biography.wales/article/s-OWEN-GOR-1723"),
    # National Library and Museum
    _c("g5c7-dwb-rvaughan",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "VAUGHAN, ROBERT (c. 1592 - 1667), antiquary, of Hengwrt",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Robert Vaughan (c. 1592 – 16 May 1667) gathered at Hengwrt in Merioneth ‘the finest collection of Welsh manuscripts ever assembled by an individual’; it stayed "
        "at Hengwrt until 1859, then passed by the will of Sir Robert Williames Vaughan to W. W. E. Wynne of Peniarth; Sir John "
        "Williams bought the reversion of the Hengwrt-Peniarth library; his own catalogue of his library survives as NLW MS 9095B; one of the deciding factors in setting the National Library "
        "at Aberystwyth.",
        "Casglodd Robert Vaughan (tua 1592 – 16 Mai 1667) yn Hengwrt, Meirionnydd, y casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan unigolyn; arhosodd yn Hengwrt "
        "hyd 1859, yna aeth drwy ewyllys Syr Robert Williames Vaughan i W. W. E. Wynne o Beniarth; prynodd Syr John Williams hawl "
        "olynol ar lyfrgell Hengwrt-Peniarth; mae ei gatalog ei hun o’i lyfrgell wedi goroesi fel LlGC MS 9095B; un o’r ffactorau a benderfynodd osod y Llyfrgell Genedlaethol yn Aberystwyth."),
       "https://biography.wales/article/s-VAUG-ROB-1592"),
    _c("g5c7-dwb-hlewis",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "LEWIS, Sir JOHN HERBERT (1858 - 1933), politician",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born at Mostyn Quay, Flintshire, on 27 December 1858; first chairman of Flintshire County Council in 1889, and he helped to found the intermediate school system in Wales; MP from 1892, a close friend of David Lloyd George and Thomas E. Ellis; Liberal whip in 1905, parliamentary secretary to the Local Government Board in 1909 and to the Board of Education in 1915; GBE 1922, freeman of Aberystwyth, Cymmrodorion gold medal 1927; he "
        "campaigned for Wales to receive its share of the museum grants given to other parts of these islands, which helped win "
        "public grants for a national museum and a national library; charter vice-president of the National Library in 1909 and "
        "president in 1926; he worked to have the Library included in the Copyright Act of 1911; an accident at Aberystwyth in 1925 "
        "ended his public work; died at Penucha, Caerwys, on 10 November 1933.",
        "Ganed ar Gei Mostyn, Sir y Fflint, ar 27 Rhagfyr 1858; cadeirydd cyntaf Cyngor Sir y Fflint yn 1889, a helpodd i sefydlu cyfundrefn yr ysgolion canolradd yng Nghymru; AS o 1892, cyfaill agos i David Lloyd George a Thomas E. Ellis; chwip y Rhyddfrydwyr yn 1905, ysgrifennydd seneddol y Bwrdd Llywodraeth Leol yn 1909 a’r Bwrdd Addysg yn 1915; GBE 1922, rhyddfreiniwr Aberystwyth, medal aur y Cymmrodorion 1927; ymgyrchodd i "
        "Gymru gael ei chyfran o’r grantiau amgueddfa a roddid i rannau eraill o’r ynysoedd hyn, a helpodd i ennill grantiau "
        "cyhoeddus i amgueddfa genedlaethol a llyfrgell genedlaethol; is-lywydd siarter y Llyfrgell Genedlaethol yn 1909 a llywydd "
        "yn 1926; gweithiodd i gynnwys y Llyfrgell yn Neddf Hawlfraint 1911; daeth damwain yn Aberystwyth yn 1925 â’i waith "
        "cyhoeddus i ben; bu farw ym Mhenucha, Caerwys, ar 10 Tachwedd 1933."),
       "https://biography.wales/article/s-LEWI-HER-1858"),
    _c("g5c7-dwb-ballinger",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "BALLINGER, Sir JOHN (1860 - 1933), first librarian of the National Library of Wales",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born at Pontnewynydd on 12 May 1860; at fifteen an assistant at Cardiff Public Library, then librarian of Doncaster, and back "
        "at Cardiff as chief librarian in 1884; with James Ifano Jones he published a catalogue of its Welsh holdings in 1898; he "
        "wrote on Vicar Prichard (1899), the Trefeca press (1905) and The Bible in Wales (1906); the Library opened at Aberystwyth on "
        "1 January 1909; president of the Library Association in 1922; CBE 1920, knighted 1930, Cymmrodorion medal 1932; died at "
        "Hawarden on 8 January 1933.",
        "Ganed ym Mhontnewynydd ar 12 Mai 1860; yn bymtheg oed yn gynorthwyydd yn Llyfrgell Gyhoeddus Caerdydd, yna’n llyfrgellydd "
        "Doncaster, ac yn ôl yng Nghaerdydd yn brif lyfrgellydd yn 1884; gyda James Ifano Jones cyhoeddodd gatalog o’i daliadau "
        "Cymreig yn 1898; ysgrifennodd ar yr Hen Ficer (1899), gwasg Trefeca (1905) a The Bible in Wales (1906); agorodd y Llyfrgell "
        "yn Aberystwyth ar 1 Ionawr 1909; llywydd y Gymdeithas Lyfrgelloedd yn 1922; CBE 1920, marchog 1930, medal y Cymmrodorion "
        "1932; bu farw ym Mhenarlâg ar 8 Ionawr 1933."),
       "https://biography.wales/article/s-BALL-JOH-1860"),
    _c("g5c7-dwb-fox",
       ("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
       "FOX, Sir CYRIL FRED (1882 - 1967), Director of the National Museum of Wales, 1926-48",
       ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       ("Born in 1882; in 1922 he followed R. E. Mortimer Wheeler as Keeper of Archaeology at the National Museum of Wales, and in 1926 "
        "followed him as Director, until 1948; The Personality of Britain (1932); A Find of the Early Iron Age, Anglesey (1946); "
        "Monmouthshire Houses, with Lord Raglan (1951–54); he surveyed Offa’s Dyke; knighted 1935; died at Exeter in January 1967.",
        "Ganed yn 1882; yn 1922 dilynodd R. E. Mortimer Wheeler fel Ceidwad Archaeoleg yn Amgueddfa Genedlaethol Cymru, ac yn 1926 "
        "dilynodd ef fel Cyfarwyddwr, hyd 1948; The Personality of Britain (1932); A Find of the Early Iron Age, Anglesey (1946); "
        "Monmouthshire Houses, gyda’r Arglwydd Raglan (1951–54); arolygodd Glawdd Offa; marchog 1935; bu farw yng Nghaerwysg ym mis "
        "Ionawr 1967."),
       "https://biography.wales/article/s2-FOX0-FRE-1882"),
    _c("g5c7-walescom-seven",
       ("Wales.com", "Wales.com"),
       "Find out what makes each of Wales’ seven national museums so special",
       ("Welsh Government, Wales.com", "Llywodraeth Cymru, Wales.com"),
       ("The National Slate Museum stands at the foot of the old Dinorwig quarry in workshops built in 1870, with ‘the largest "
        "functioning waterwheel in Britain’; the National Wool Museum is in the former Cambrian Mills at Dre-fach Felindre, where "
        "blankets are still woven on power looms; at Big Pit in Blaenavon, within the Blaenavon Industrial Landscape World Heritage Site, visitors go 300 feet underground with former miners as "
        "guides; the National Waterfront Museum in Swansea tells the story of industry and innovation in Wales and received the UK’s first Museum of Sanctuary Award for its welcome to refugees and people seeking asylum; the National Roman "
        "Legion Museum at Caerleon holds ‘the oldest piece of writing in Wales’; St Fagans has 50 historic buildings from across Wales "
        "in 100 acres of parkland, with about 700,000 visitors a year; all seven museums are free to enter, thanks to Welsh Government funding.",
        "Saif Amgueddfa Lechi Cymru wrth droed hen chwarel Dinorwig mewn gweithdai a godwyd yn 1870, gyda’r olwyn ddŵr weithredol fwyaf "
        "ym Mhrydain; mae Amgueddfa Wlân Cymru yn hen Felin Cambrian yn Nre-fach Felindre, lle gwehyddir blancedi o hyd ar wŷdd pŵer; yn "
        "y Pwll Mawr ym Mlaenafon, o fewn Safle Treftadaeth y Byd Tirwedd Ddiwydiannol Blaenafon, mae ymwelwyr yn mynd 300 troedfedd dan ddaear gyda chyn-lowyr yn dywyswyr; mae Amgueddfa "
        "Genedlaethol y Glannau yn Abertawe yn adrodd hanes diwydiant ac arloesi yng Nghymru ac enillodd wobr Amgueddfa Noddfa gyntaf y DU am ei chroeso i ffoaduriaid a cheiswyr lloches; mae gan Amgueddfa Lleng Rufeinig Cymru yng "
        "Nghaerllion y darn hynaf o ysgrifen yng Nghymru; mae gan Sain Ffagan 50 o adeiladau hanesyddol o bob rhan o Gymru mewn 100 erw "
        "o barcdir, gyda thua 700,000 o ymwelwyr y flwyddyn; mae mynediad i’r saith amgueddfa am ddim, diolch i gyllid Llywodraeth Cymru."),
       "https://www.wales.com/about/culture/find-out-what-makes-each-wales-seven-national-museums-so-special"),
    _c("g5c7-mw-1922",
       ("Amgueddfa Cymru blog", "Blog Amgueddfa Cymru"),
       "Opening of the National Museum, October 1922: the first galleries",
       ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
       ("There was no formal ceremony in 1922: the hoardings came down four days before, and the Court of Governors inspected the "
        "building the day before; the Glanely Gallery showed geology, above all Welsh rocks and minerals; a zoology gallery across "
        "the Hall; upstairs the Pyke Thompson Gallery of watercolours and the Welsh ceramics given in 1918 by Wilfred de Winton; oil "
        "paintings from the Menelaus Bequest; the first guidebook a year after the opening; by 1925 the Welsh Bygones galleries "
        "showed a Welsh kitchen and bedroom.",
        "Ni bu seremoni ffurfiol yn 1922: daeth y byrddau i lawr bedwar diwrnod ynghynt, ac archwiliodd Llys y Llywodraethwyr yr "
        "adeilad y diwrnod cynt; dangosai Oriel Glanely ddaeareg, yn anad dim greigiau a mwynau Cymru; oriel söoleg ar draws y "
        "Neuadd; i fyny’r grisiau Oriel Pyke Thompson o ddyfrlliwiau a’r llestri Cymreig a roddodd Wilfred de Winton yn 1918; "
        "paentiadau olew Cymynrodd Menelaus; y llawlyfr cyntaf flwyddyn wedi’r agor; erbyn 1925 dangosai orielau’r Hen Bethau Cymreig "
        "gegin ac ystafell wely Gymreig."),
       "https://museum.wales/blog/2463/Opening-of-the-National-Museum-October-1922/"),
    _c("g5c7-mw-sfhistory",
       ("Amgueddfa Cymru: St Fagans", "Amgueddfa Cymru: Sain Ffagan"),
       "The history of St Fagans National Museum of History",
       ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
       ("Iorwerth Peate led St Fagans from 1948 to 1971 and was fired by the example of the Scandinavian open-air museums; Esgair Moel "
        "woollen mill re-erected in 1951; Penrhiw Chapel opened in 1956 and Cilewent farmhouse in 1959; the Rhyd-y-car ironworkers’ "
        "cottages came from Merthyr Tydfil in 1987; Gwalia Stores opened in 1991 and Oakdale Workmen’s Institute in 1995; St Teilo’s "
        "church was unveiled in 2007 as it would have looked before the Reformation; it is the most popular heritage attraction in "
        "Wales.",
        "Arweiniodd Iorwerth Peate Sain Ffagan o 1948 hyd 1971, wedi’i danio gan esiampl amgueddfeydd awyr agored Llychlyn; ailgodwyd "
        "melin wlân Esgair Moel yn 1951; agorodd Capel Pen-rhiw yn 1956 a ffermdy Cilewent yn 1959; daeth tai gweithwyr haearn "
        "Rhyd-y-car o Ferthyr Tudful yn 1987; agorodd Siop Gwalia yn 1991 a Sefydliad y Gweithwyr Oakdale yn 1995; dadorchuddiwyd "
        "eglwys Sant Teilo yn 2007 fel y byddai cyn y Diwygiad; dyma atyniad treftadaeth mwyaf poblogaidd Cymru."),
       "https://museum.wales/stfagans/stfagans-history/"),
    _c("g5c7-mw-seven",
       ("Amgueddfa Cymru: our museums", "Amgueddfa Cymru: ein hamgueddfeydd"),
       "Our Museums",
       ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
       ("The seven national museums: National Museum Cardiff, St Fagans National Museum of History, the National Waterfront Museum, "
        "Big Pit National Coal Museum, the National Slate Museum, the National Wool Museum and the National Roman Legion Museum.",
        "Y saith amgueddfa genedlaethol: Amgueddfa Genedlaethol Caerdydd, Sain Ffagan Amgueddfa Werin Cymru, Amgueddfa Genedlaethol "
        "y Glannau, Big Pit Amgueddfa Lofaol Cymru, Amgueddfa Lechi Cymru, Amgueddfa Wlân Cymru ac Amgueddfa Lleng Rufeinig Cymru."),
       "https://museum.wales/museums/"),
])

WOVEN = {}

WOVEN["event:Gruffudd ap Cynan rebuilds Gwynedd"] = dict(en=[
    "By 1100 King Gruffudd ap Cynan was home in Gwynedd for good, after years of exile and prison. For the rest of his long life he was left in peace to make his kingdom strong, and Gwynedd grew strong again.[[cite:g07-dwb-gcynan]]",
    "|| King | Gruffudd ap Cynan, born in Dublin",
    "|| Ruled | Until his death in 1137",
    "|| Buried | Bangor Cathedral, beside the high altar",
    "## The Long Road Home",
    "That homecoming had been a long time coming. Gruffudd was born in Dublin about 1055, the son of Cynan, of the old royal line of Gwynedd, and of Rhanillt, daughter of Olaf, king of the Norsemen of Dublin. He was brought up at Swords, a few miles from his mother’s home, and his Life traces both his lines back through long generations of kings.[[cite:g5c7-hist-gcynan,g5c7-dwb-gcynan]]",
    "In 1075 he landed at Abermenai with men from Ireland and won his first victories in Gwynedd, but after a defeat at Bron-yr-erw, near Clynnog, he had to cross the sea again. In 1081 he came back, landing at Porth Clais in Dyfed, and with Rhys ap Tewdwr of Deheubarth he won the battle of Mynydd Carn, which made him king of Gwynedd once more.[[cite:g5c7-dwb-gcynan]]",
    "Soon afterwards the Normans took him at Rug, near Corwen, and carried him to Chester. His Life says he lay there for many years in the worst cell, with fetters upon him, while the Normans built castles at Bangor, Caernarfon and Aberlleiniog. At last a young man named Cynwrig Hir carried him out of the city, and he was free by 1094, when he joined the great rising of the Cymry against Norman power. His own harpist, Gellan, fell in the fighting of that year.[[cite:g5c7-hist-gcynan,g5c7-dwb-gcynan]]",
    "In 1098 the Normans of Chester and Shrewsbury came against Gwynedd with a great army, and Gruffudd had to take ship for Ireland once more. He came home in 1099 and was allowed to rule Anglesey, and from there, year by year, he made himself master of all the land west of the Conwy. Earl Hugh of Chester, his oldest enemy, died in 1101, leaving a boy of seven as earl, so that the earldom passed through a long minority, and Henry I granted Gruffudd the cantrefs of Llŷn, Eifionydd, Ardudwy and Arllechwedd, with the help of Bishop Hervé of Bangor.[[cite:g5c7-dwb-gcynan,g5c7-lloyd-1114,g5c7-hist-gcynan]]",
    "## Henry I in 1114",
    "So strong had Gruffudd grown that in 1114 Henry I invaded Gwynedd with a great army in three bodies. The Normans of Deheubarth joined the king at Mur y Castell, near Trawsfynydd, after Henry himself had come west along the old Roman road over the Berwyn, while the third army, led by Alexander I of Scotland and Earl Richard of Chester, came along the coast road towards the mouth of the Conwy.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] The princes of Powys took fright: Maredudd ap Bleddyn hurried to make his peace with the king, and Owain ap Cadwgan took his people and goods into the mountains of the west. But it was Gruffudd whom the king had really come for.[[cite:g5c7-lloyd-1114]]",
    "Gruffudd did not wait for them in the open. His Life tells how he moved his people and their cattle into the high valleys of Eryri, where they did not suffer a single peril, and how the king, fearing a trap among the mountains, made peace. There was no fighting. Gruffudd paid homage and a heavy fine, but he lost no land.[[cite:g5c7-hist-gcynan,g5c7-lloyd-1114,g04-lloyd-gcynan,g07-dwb-gcynan]]",
    "Seven years later, in 1121, Henry marched again, this time against Powys, and Maredudd ap Bleddyn had to buy peace with ten thousand cattle. Gruffudd kept Gwynedd out of that war, and his kingdom was left untouched.[[cite:g5c7-lloyd-1114]] All through Henry’s reign, Lloyd wrote, Gwynedd was quietly winning back its old freedom and its lead among the lands of Wales, out of sight of all but the sharpest watchers.[[cite:g5c7-lloyd-1136]]",
    "## A Family and a Bishop",
    "Gruffudd was by then close to sixty. About 1095 he had married Angharad, daughter of Owain ab Edwin, whom his Life calls the flaxen-haired. They had three sons, Cadwallon, Owain and Cadwaladr, and five daughters, Gwenllian, Marared, Rhanillt, who bore the name of Gruffudd’s mother, Susanna and Annest.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] Their daughter Susanna married Madog ap Maredudd, prince of Powys, and Gwenllian married Gruffudd ap Rhys of Deheubarth.[[cite:g04-lloyd-gcynan]]",
    "In 1120, after some twenty years of deadlock over the see of Bangor, Gruffudd won the election of a cleric named David as its bishop, and Henry I agreed to the choice.[[cite:g04-lloyd-gcynan]] The present cathedral goes back to the early twelfth century, when it was a church with an eastern apse. Gruffudd was buried there, and so was his son Owain Gwynedd.[[cite:g04-coflein-bangorcath,k3-gcynan-dwb,g04-dwb-owaingwynedd]] Bangor takes its name from the wattle fence, the bangor, that ringed Deiniol’s settlement, and it has been a cathedral city since the twelfth century.[[cite:g04-coflein-bangor]]",
    "!! holy-bangor",
    "## The Sons Who Widened the Realm",
    "Gruffudd’s peace was not a peace of standing still. About 1120 his two elder sons were old enough to take the field in his place, and while the old king kept Gwynedd safe at home, they carried its rule outward, cantref by cantref.[[cite:g5c7-lloyd-1114]] Rhos and Rhufoniog, east of the Conwy, came into their hands first, and in 1123, after the death of Einion ap Cadwgan, who had ruled Meirionnydd for Powys, Cadwallon and Owain led the men of Gwynedd into Meirionnydd and made it part of their father’s kingdom.[[cite:g2c-lloyd-gwynedd]]",
    "In 1124 Dyffryn Clwyd followed Rhos and Rhufoniog. J. E. Lloyd warned that the chronicler of Llanbadarn, who told these years, was a man of Powys and recorded little to the credit of Gwynedd, so the successes of Gruffudd’s sons have to be read from the plain facts of who held what. Those facts speak clearly enough: it was from Meirionnydd that Owain marched out in 1136 against the Normans of Ceredigion.[[cite:g2c-lloyd-gwynedd]]",
    "In 1132 Cadwallon, still pressing eastward, was brought to a stand in the commote of Nanheudwy and fell in a battle against Powys near Llangollen.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] For a while the growth of Gwynedd paused, but before Gruffudd died Meirionnydd, Rhos, Rhufoniog, Dyffryn Clwyd and Ceredigion were all under its rule.[[cite:g07-dwb-gcynan,g07-dwb-owain]]",
    "By the end of Gruffudd’s reign, Lloyd wrote, the work had been done that would make Owain, when he came to the throne, the most powerful of the Welsh princes, and Gwynedd the leading state of Wales.[[cite:g2c-lloyd-gwynedd]]",
    "## Orchards, Gardens and White Churches",
    "Behind the new borders lay a land at peace. The writer of Gruffudd’s Life, at the close of his story, lets us hear, in Lloyd’s phrase, the piping notes of peace and jocund plenty. No longer did people build and sow for a single year, with fear in their hearts that a raider from over the hills might burn hut and harvest at any moment. They planted orchards and laid out gardens, put up fences and dug ditches, and dared to build in stone.[[cite:g2c-lloyd-churches]]",
    "> … made Gwynedd glitter then with limewashed churches like the firmament with stars. | The History of Gruffudd ap Cynan",
    "Gruffudd built churches across Gwynedd. His Life, first written in Latin and kept in Welsh, remembers these years as a time of peace and building. It tells how he held great feasts at his courts, and set his sons over the far cantrefs of the kingdom to guard it against outsiders.[[cite:historia-gruffudd,g07-dwb-gcynan,g5c7-hist-gcynan]]",
    "Above all the people raised stone churches in place of the old timber chapels. Many became known as an Eglwys Wen, a White Church, shining in its coat of limewash, until, as the Life says, the face of Gwynedd glittered with them like the sky with stars. The poet Llywelyn Fardd later described the church of Tywyn in just those colours, as ‘Eglwys wenn wyngalch wynhaed’, a white church made white with whitewash.[[cite:g2c-lloyd-churches]]",
    "Gruffudd himself built great churches on the chief royal manors of his kingdom. None of them survived unchanged through the rebuilding of the later Middle Ages, but Lloyd thought the Norman doorway at Aberffraw, the royal seat of Gwynedd, might well be a relic of his work.[[cite:g2c-lloyd-churches]]",
    "## Penmon, Aberdaron and Tywyn",
    "His example may also have stirred the old religious communities of Gwynedd to renew their own ancient sanctuaries, and so to give the land the Norman churches of Penmon, Aberdaron and Tywyn, which still stand in large measure as they were built.[[cite:g2c-lloyd-churches]]",
    "!! holy-penmon",
    "Penmon’s own story was already old. St Seiriol founded a monastery there in the sixth century, and his holy well beside it is thought to go back to his time. Inside the church, which still serves its parish, stands a great carved stone cross of the tenth century, its shaft cut with frets and plaits.[[cite:g5c7-cadw-penmon]] The nave of the church is dated to about 1140 and its central tower and transepts to 1160–70, so the building rose in the years of Gruffudd’s sons, with a richly carved arch on the western side of the crossing.[[cite:g5c7-ciw-penmon,g5c7-cadw-penmon-church]] In the thirteenth century Penmon became a priory of Augustinian canons, and most of the priory buildings beside the church date from then, with a dovecote of the fifteenth century close by.[[cite:g5c7-cadw-penmon]]",
    "Anyone who visits Penmon today, at the eastern tip of Anglesey, or the church on the shore at Aberdaron, stands in the kind of building that the Life’s writer saw rising across Gwynedd.",
    "## The Poet of Aberffraw",
    "A court at peace was a court full of song. Meilyr Brydydd was the pencerdd, the chief poet, of Gruffudd’s court at Aberffraw, and he is counted the first of the Poets of the Princes. In his elegy for Gruffudd, J. E. Lloyd heard the first voice in Welsh poetry of the reawakening that came with the rise of the princes of Gwynedd. In his own death-bed poem Meilyr asks to be buried on Bardsey.[[cite:pm-meilyr-dwb]]",
    "## The Great Rising of 1136",
    "Gruffudd’s patient work bore its fruit in his last years. When Henry I died at the end of 1135, the Cymry rose across Wales, and Gwynedd, which had felt the king’s hand least of all, was the heart of the rising. In 1136 Owain and Cadwaladr led the men of Gwynedd into Ceredigion and took castle after castle.[[cite:g5c7-lloyd-1136]]",
    "Even the chronicler of Llanbadarn, who had found little to praise in Gwynedd, greeted them with delight, as ‘two bold lions, virtuous, fearless and wise, who guard the churches and their indwellers, defend the poor and overcome their enemies’. They respected the property of Llanbadarn and brought back the Welsh clergy who had been put out to make room for the monks of Gloucester.[[cite:g5c7-lloyd-1136]]",
    "About Michaelmas they came again, with Gruffudd ap Rhys and the princes of mid Wales, foot soldiers beyond counting and many hundreds of armoured horsemen. At Crug Mawr, two miles from Cardigan, they met an army gathered from all Norman south Wales, and won a great victory: they drove their enemies from the field to the River Teifi, where the bridge broke under the fleeing host, and only the castle of Cardigan held out.[[cite:g5c7-lloyd-1136]]",
    "In those last two years, old and blind, Gruffudd could take no part himself in the great campaigns of 1136 and 1137, but Lloyd wrote that the victories of Owain and his young brother Cadwaladr were all the sweeter to him because he knew they rested on his own patient work, in what Lloyd called the day of small things.[[cite:g2c-lloyd-churches]]",
    "## A Peaceful End",
    "His Life tells how, as he grew old and lost the sight of his eyes, Gruffudd turned to works of mercy, and thought of withdrawing to a quiet place to live a religious life. Instead he shared out his goods between his sons and the churches.[[cite:g5c7-hist-gcynan]] He left gifts to many churches, among them twenty shillings to Christ Church Cathedral in Dublin, where he had worshipped as a boy, and the same to the chief churches of Ireland, to St Davids and to the monasteries of Chester and Shrewsbury. Bangor had more, and Holyhead, Penmon, Clynnog, Bardsey, Meifod, Llanarmon and Dineirth ten shillings each, with gifts to priests and to the poor. Most of the Welsh churches he named were ancient mother churches.[[cite:g04-lloyd-gcynan,g5c7-hist-gcynan,g5c7-lloyd-death]]",
    "When Gruffudd died in 1137, old and blind, at about eighty-two, he had the comfort of knowing that he left his sons a wider and richer realm than any he had ruled in his younger years. He made a pious and peaceful end with churchmen of his kingdom and beyond at his bedside: Bishop David of Bangor, the archdeacon of the diocese, Simeon of Clynnog, and the prior of St Werburgh’s in Chester. They anointed him with holy oil, and he blessed his sons.[[cite:g2c-lloyd-churches,g04-lloyd-gcynan,g5c7-hist-gcynan]] Simeon was remembered in the chronicle as a man ripe in years and wisdom, and he lived on until 1152.[[cite:g5c7-lloyd-death]]",
    "To Angharad, who outlived him by twenty-five years, he left half his goods and the profits of the port and ferry of Aber Menai, the scene of many of his youthful adventures.[[cite:g04-lloyd-gcynan,g5c7-hist-gcynan,g5c7-lloyd-death]] He was laid in a vault on the left side of the high altar at Bangor, and Cymry, Irish and Danes mourned him.[[cite:g5c7-hist-gcynan,g5c7-lloyd-death]]",
    "The chronicle called him ‘the king and sovereign and prince and defender and pacifier of all the Welsh’. As Welsh custom required, his kingdom was shared between his sons, and Owain and Cadwaladr carried his work on.[[cite:historia-gruffudd,g07-brut-1137,g07-dwb-gcynan,g5c7-lloyd-death]] ‘So rested at last,’ Lloyd wrote, ‘a man whose life had been troubled and stormy in no common degree.’[[cite:g5c7-lloyd-death]]",
    "## His Life",
    "The History of Gruffudd ap Cynan is the only life of a medieval Welsh prince to survive, a eulogy probably written by a cleric towards the end of the twelfth century. The Welsh text is a translation of a Latin original.[[cite:k3-gcynan-dwb]] That Latin Life was long thought lost, and Paul Russell has edited it, with an English translation beside it.[[cite:g04-uwp-vita]]",
    "Arthur Jones put the Welsh text into English in 1910, and it is from its pages that much of this story comes: the boy of Swords, the prisoner of Chester, the king who hid his people in the mountains and lived to see Gwynedd shine with white churches.[[cite:g5c7-hist-gcynan]]",
], cy=[
    "Erbyn 1100 roedd y brenin Gruffudd ap Cynan adref yng Ngwynedd am byth, wedi blynyddoedd o alltudiaeth a charchar. Am weddill ei oes hir cafodd lonydd i gryfhau ei deyrnas, a thyfodd Gwynedd yn gryf eto.[[cite:g07-dwb-gcynan]]",
    "|| Brenin | Gruffudd ap Cynan, a anwyd yn Nulyn",
    "|| Teyrnasu | Hyd ei farw yn 1137",
    "|| Claddu | Eglwys Gadeiriol Bangor, wrth yr allor fawr",
    "## Y Ffordd Hir Adref",
    "Bu’n hir yn dod, y dychwelyd hwnnw. Ganed Gruffudd yn Nulyn tua 1055, yn fab i Gynan, o hen linach frenhinol Gwynedd, ac i Rhanillt, merch Olaf, brenin Llychlynwyr Dulyn. Fe’i magwyd yn Swords, ychydig filltiroedd o gartref ei fam, ac mae ei Fuchedd yn olrhain ei ddwy linach yn ôl drwy genedlaethau hir o frenhinoedd.[[cite:g5c7-hist-gcynan,g5c7-dwb-gcynan]]",
    "Yn 1075 glaniodd yn Abermenai gyda gwŷr o Iwerddon ac enillodd ei fuddugoliaethau cyntaf yng Ngwynedd, ond wedi colli ym Mron-yr-erw, ger Clynnog, bu’n rhaid iddo groesi’r môr eto. Yn 1081 daeth yn ôl, gan lanio ym Mhorth Clais yn Nyfed, a chyda Rhys ap Tewdwr o Ddeheubarth enillodd frwydr Mynydd Carn, a’i gwnaeth yn frenin Gwynedd unwaith eto.[[cite:g5c7-dwb-gcynan]]",
    "Yn fuan wedyn daliodd y Normaniaid ef yn y Rug, ger Corwen, a’i gludo i Gaer. Dywed ei Fuchedd iddo orwedd yno am flynyddoedd lawer yn y gell waethaf, mewn llyffetheiriau, tra codai’r Normaniaid gestyll ym Mangor, Caernarfon ac Aberlleiniog. O’r diwedd cariodd gŵr ifanc o’r enw Cynwrig Hir ef allan o’r ddinas, ac roedd yn rhydd erbyn 1094, pan ymunodd â gwrthryfel mawr y Cymry yn erbyn grym y Normaniaid. Syrthiodd ei delynor ei hun, Gellan, yn ymladd y flwyddyn honno.[[cite:g5c7-hist-gcynan,g5c7-dwb-gcynan]]",
    "Yn 1098 daeth Normaniaid Caer ac Amwythig yn erbyn Gwynedd â byddin fawr, a bu’n rhaid i Ruffudd hwylio i Iwerddon unwaith eto. Daeth adref yn 1099 a chael rheoli Môn, ac oddi yno, flwyddyn wrth flwyddyn, gwnaeth ei hun yn feistr ar yr holl wlad i’r gorllewin o Gonwy. Bu farw’r Iarll Hugh o Gaer, ei elyn hynaf, yn 1101, gan adael bachgen saith oed yn iarll, fel y bu’r iarllaeth am amser hir dan blentyn, a rhoddodd Harri I gantrefi Llŷn, Eifionydd, Ardudwy ac Arllechwedd i Ruffudd, drwy gymorth yr Esgob Hervé o Fangor.[[cite:g5c7-dwb-gcynan,g5c7-lloyd-1114,g5c7-hist-gcynan]]",
    "## Harri I yn 1114",
    "Mor gryf oedd Gruffudd erbyn hyn nes i Harri I oresgyn Gwynedd yn 1114 â byddin fawr mewn tair rhan. Ymunodd Normaniaid Deheubarth â’r brenin ym Mur y Castell, ger Trawsfynydd, wedi i Harri ei hun ddod tua’r gorllewin ar hyd yr hen ffordd Rufeinig dros y Berwyn, tra daeth y drydedd fyddin, dan arweiniad Alecsander I o’r Alban a’r Iarll Richard o Gaer, ar hyd ffordd yr arfordir tua genau Conwy.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] Dychrynodd tywysogion Powys: brysiodd Maredudd ap Bleddyn i wneud heddwch â’r brenin, ac aeth Owain ap Cadwgan â’i bobl a’i eiddo i fynyddoedd y gorllewin. Ond Gruffudd oedd gwir nod y brenin.[[cite:g5c7-lloyd-1114]]",
    "Nid arhosodd Gruffudd amdanynt ar dir agored. Mae ei Fuchedd yn adrodd sut y symudodd ei bobl a’u gwartheg i gymoedd uchel Eryri, lle na ddioddefasant yr un perygl, a sut y gwnaeth y brenin heddwch, gan ofni magl ymysg y mynyddoedd. Ni bu ymladd. Talodd Gruffudd wrogaeth a dirwy drom, ond ni chollodd ddim tir.[[cite:g5c7-hist-gcynan,g5c7-lloyd-1114,g04-lloyd-gcynan,g07-dwb-gcynan]]",
    "Saith mlynedd yn ddiweddarach, yn 1121, gorymdeithiodd Harri eto, y tro hwn yn erbyn Powys, a bu’n rhaid i Faredudd ap Bleddyn brynu heddwch â deng mil o wartheg. Cadwodd Gruffudd Wynedd allan o’r rhyfel hwnnw, a gadawyd ei deyrnas heb ei chyffwrdd.[[cite:g5c7-lloyd-1114]] Drwy gydol teyrnasiad Harri, ysgrifennodd Lloyd, roedd Gwynedd yn dawel adennill ei hen ryddid a’i blaenoriaeth ymhlith gwledydd Cymru, o olwg pawb ond y gwylwyr craffaf.[[cite:g5c7-lloyd-1136]]",
    "## Teulu ac Esgob",
    "Roedd Gruffudd erbyn hynny’n agos at drigain oed. Tua 1095 roedd wedi priodi Angharad, merch Owain ab Edwin, a eilw ei Fuchedd yn walltwen. Cawsant dri mab, Cadwallon, Owain a Chadwaladr, a phum merch, Gwenllian, Marared, Rhanillt, a ddygai enw mam Gruffudd, Susanna ac Annest.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] Priododd eu merch Susanna â Madog ap Maredudd, tywysog Powys, a phriododd Gwenllian â Gruffudd ap Rhys o Ddeheubarth.[[cite:g04-lloyd-gcynan]]",
    "Yn 1120, wedi tua ugain mlynedd o anghytundeb am esgobaeth Bangor, sicrhaodd Gruffudd ethol clerigwr o’r enw Dafydd yn esgob, a chytunodd Harri I â’r dewis.[[cite:g04-lloyd-gcynan]] Mae’r eglwys gadeiriol bresennol yn mynd yn ôl i ddechrau’r ddeuddegfed ganrif, pan oedd yn eglwys ag apse dwyreiniol. Yno y claddwyd Gruffudd, a’i fab Owain Gwynedd hefyd.[[cite:g04-coflein-bangorcath,k3-gcynan-dwb,g04-dwb-owaingwynedd]] Daw enw Bangor o’r ffens blethwaith, y bangor, a amgylchynai anheddiad Deiniol, a bu’n ddinas eglwys gadeiriol ers y ddeuddegfed ganrif.[[cite:g04-coflein-bangor]]",
    "!! holy-bangor",
    "## Y Meibion a Ledodd y Deyrnas",
    "Nid heddwch sefyll yn llonydd oedd heddwch Gruffudd. Tua 1120 roedd ei ddau fab hynaf yn ddigon hen i fynd i’r maes yn ei le, a thra cadwai’r hen frenin Wynedd yn ddiogel gartref, estynnent ei rheolaeth allan, gantref wrth gantref.[[cite:g5c7-lloyd-1114]] Daeth Rhos a Rhufoniog, i’r dwyrain o Gonwy, i’w dwylo’n gyntaf, ac yn 1123, wedi marw Einion ap Cadwgan, a fu’n rheoli Meirionnydd dros Bowys, arweiniodd Cadwallon ac Owain wŷr Gwynedd i Feirionnydd a’i gwneud yn rhan o deyrnas eu tad.[[cite:g2c-lloyd-gwynedd]]",
    "Yn 1124 dilynodd Dyffryn Clwyd Ros a Rhufoniog. Rhybuddiodd J. E. Lloyd mai gŵr o Bowys oedd croniclydd Llanbadarn, a adroddai hanes y blynyddoedd hyn, ac na chofnodai fawr er clod i Wynedd, felly rhaid darllen llwyddiannau meibion Gruffudd o ffeithiau moel pwy a ddaliai beth. Mae’r ffeithiau hynny’n ddigon eglur: o Feirionnydd y gorymdeithiodd Owain allan yn 1136 yn erbyn Normaniaid Ceredigion.[[cite:g2c-lloyd-gwynedd]]",
    "Yn 1132 ataliwyd Cadwallon, a oedd yn dal i wthio tua’r dwyrain, yng nghwmwd Nanheudwy, a syrthiodd mewn brwydr yn erbyn Powys ger Llangollen.[[cite:g5c7-lloyd-1114,g04-lloyd-gcynan]] Am dro peidiodd Gwynedd â thyfu, ond cyn marw Gruffudd roedd Meirionnydd, Rhos, Rhufoniog, Dyffryn Clwyd a Cheredigion i gyd dan ei hawdurdod.[[cite:g07-dwb-gcynan,g07-dwb-owain]]",
    "Erbyn diwedd teyrnasiad Gruffudd, ysgrifennodd Lloyd, roedd y gwaith wedi’i wneud a fyddai’n gwneud Owain, pan ddaeth i’r orsedd, y cryfaf o dywysogion Cymru, a Gwynedd yn brif wladwriaeth Cymru.[[cite:g2c-lloyd-gwynedd]]",
    "## Perllannau, Gerddi ac Eglwysi Gwyn",
    "Y tu ôl i’r ffiniau newydd roedd gwlad mewn heddwch. Mae awdur Buchedd Gruffudd, ar ddiwedd ei stori, yn gadael inni glywed, yn ymadrodd Lloyd, nodau pibau heddwch a llawnder llawen. Nid adeiladai a heuai pobl mwyach am un flwyddyn yn unig, ag ofn yn eu calonnau y gallai ysbeiliwr dros y bryniau losgi bwthyn a chynhaeaf unrhyw funud. Plannent berllannau a gosod gerddi, codi cloddiau a thorri ffosydd, a mentro adeiladu mewn carreg.[[cite:g2c-lloyd-churches]]",
    "> … a wnaeth i Wynedd ddisgleirio o eglwysi gwyngalchog fel y ffurfafen o sêr. | Hanes Gruffudd ap Cynan",
    "Cododd Gruffudd eglwysi ar draws Gwynedd. Mae ei Fuchedd, a ysgrifennwyd gyntaf mewn Lladin ac a gadwyd yn Gymraeg, yn cofio’r blynyddoedd hyn fel cyfnod o heddwch ac adeiladu. Mae’n adrodd sut y cynhaliai wleddoedd mawr yn ei lysoedd, a gosod ei feibion dros gantrefi pell y deyrnas i’w gwarchod rhag estroniaid.[[cite:historia-gruffudd,g07-dwb-gcynan,g5c7-hist-gcynan]]",
    "Yn anad dim codai’r bobl eglwysi cerrig yn lle’r hen gapeli pren. Daeth llawer i’w hadnabod fel Eglwys Wen, yn disgleirio yn ei gwisg o galch, nes bod wyneb Gwynedd, fel y dywed y Fuchedd, yn pefrio ohonynt fel y ffurfafen o sêr. Disgrifiodd y bardd Llywelyn Fardd eglwys Tywyn yn ddiweddarach yn yr union liwiau hynny, fel ‘Eglwys wenn wyngalch wynhaed’.[[cite:g2c-lloyd-churches]]",
    "Adeiladodd Gruffudd ei hun eglwysi mawr ar brif faenorau brenhinol ei deyrnas. Ni oroesodd yr un ohonynt heb ei newid drwy ailadeiladu’r Oesoedd Canol diweddarach, ond credai Lloyd y gallai’r drws Normanaidd yn Aberffraw, prif lys Gwynedd, yn hawdd fod yn olion o’i waith.[[cite:g2c-lloyd-churches]]",
    "## Penmon, Aberdaron a Thywyn",
    "Efallai hefyd i’w esiampl symbylu hen gymunedau crefyddol Gwynedd i adnewyddu eu llannau hynafol eu hunain, a rhoi felly i’r wlad eglwysi Normanaidd Penmon, Aberdaron a Thywyn, sy’n sefyll o hyd i raddau helaeth fel y’u codwyd.[[cite:g2c-lloyd-churches]]",
    "!! holy-penmon",
    "Roedd hanes Penmon ei hun eisoes yn hen. Sefydlodd Sant Seiriol fynachlog yno yn y chweched ganrif, a chredir bod ei ffynnon sanctaidd gerllaw yn mynd yn ôl i’w amser ef. Yn yr eglwys, sy’n dal i wasanaethu ei phlwyf, saif croes garreg gerfiedig fawr o’r ddegfed ganrif, a’i choes wedi’i thorri â phlethau.[[cite:g5c7-cadw-penmon]] Dyddir corff yr eglwys i tua 1140 a’r tŵr canol a’r croesfreichiau i 1160–70, felly cododd yr adeilad ym mlynyddoedd meibion Gruffudd, gyda bwa wedi’i gerfio’n gyfoethog ar ochr orllewinol y groesfa.[[cite:g5c7-ciw-penmon,g5c7-cadw-penmon-church]] Yn y drydedd ganrif ar ddeg daeth Penmon yn briordy i ganoniaid Awstinaidd, a daw’r rhan fwyaf o adeiladau’r priordy wrth yr eglwys o’r cyfnod hwnnw, gyda cholomendy o’r bymthegfed ganrif gerllaw.[[cite:g5c7-cadw-penmon]]",
    "Mae pwy bynnag sy’n ymweld â Phenmon heddiw, ar benrhyn dwyreiniol Môn, neu â’r eglwys ar lan y môr yn Aberdaron, yn sefyll yn yr union fath o adeilad a welodd awdur y Fuchedd yn codi ar draws Gwynedd.",
    "## Bardd Aberffraw",
    "Llys llawn cân oedd llys mewn heddwch. Meilyr Brydydd oedd pencerdd llys Gruffudd yn Aberffraw, ac fe’i hystyrir y cyntaf o Feirdd y Tywysogion. Yn ei farwnad i Ruffudd, clywodd J. E. Lloyd y llais cyntaf mewn barddoniaeth Gymraeg i’r adfywiad a ddaeth gyda thwf tywysogion Gwynedd. Yn ei farwysgafn ei hun mae Meilyr yn gofyn am gael ei gladdu yn Enlli.[[cite:pm-meilyr-dwb]]",
    "## Gwrthryfel Mawr 1136",
    "Dygodd gwaith amyneddgar Gruffudd ffrwyth yn ei flynyddoedd olaf. Pan fu farw Harri I ddiwedd 1135, cododd y Cymry ar draws Cymru, a Gwynedd, a deimlodd law’r brenin leiaf oll, oedd calon y gwrthryfel. Yn 1136 arweiniodd Owain a Chadwaladr wŷr Gwynedd i Geredigion a chipio castell ar ôl castell.[[cite:g5c7-lloyd-1136]]",
    "Croesawodd hyd yn oed croniclydd Llanbadarn, na chawsai fawr i’w ganmol yng Ngwynedd, hwy yn llawen, fel dau lew glew, rhinweddol, di-ofn a doeth, a warchodai’r eglwysi a’u trigolion, a amddiffynnai’r tlodion ac a orchfygai eu gelynion. Parchasant eiddo Llanbadarn a dod â’r clerigwyr Cymreig yn ôl, a fwriwyd allan i wneud lle i fynachod Caerloyw.[[cite:g5c7-lloyd-1136]]",
    "Tua Gŵyl Fihangel daethant eto, gyda Gruffudd ap Rhys a thywysogion canolbarth Cymru, gwŷr traed dirifedi a channoedd lawer o farchogion arfog. Yng Nghrug Mawr, ddwy filltir o Aberteifi, cyfarfuant â byddin a gasglwyd o holl dde Cymru’r Normaniaid, ac enillasant fuddugoliaeth fawr: gyrasant eu gelynion o’r maes i afon Teifi, lle torrodd y bont dan y llu ar ffo, a dim ond castell Aberteifi a ddaliodd.[[cite:g5c7-lloyd-1136]]",
    "Yn y ddwy flynedd olaf hynny, yn hen ac yn ddall, ni allai Gruffudd gymryd rhan ei hun yn ymgyrchoedd mawr 1136 a 1137, ond ysgrifennodd Lloyd fod buddugoliaethau Owain a’i frawd ifanc Cadwaladr yn felysach fyth iddo am y gwyddai eu bod yn gorffwys ar ei waith amyneddgar ei hun, yn yr hyn a alwodd Lloyd yn ddydd y pethau bychain.[[cite:g2c-lloyd-churches]]",
    "## Diwedd Tangnefeddus",
    "Mae ei Fuchedd yn adrodd sut y trodd Gruffudd, wrth heneiddio a cholli golwg ei lygaid, at weithredoedd trugaredd, a meddwl am encilio i le tawel i fyw bywyd crefyddol. Yn hytrach rhannodd ei dda rhwng ei feibion a’r eglwysi.[[cite:g5c7-hist-gcynan]] Gadawodd roddion i lawer o eglwysi, yn eu plith ugain swllt i Eglwys Gadeiriol Crist yn Nulyn, lle bu’n addoli’n fachgen, a’r un faint i brif eglwysi Iwerddon, i Dyddewi ac i fynachlogydd Caer ac Amwythig. Cafodd Bangor fwy, a Chaergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a Dineirth ddeg swllt yr un, gyda rhoddion i offeiriaid ac i’r tlodion. Hen fameglwysi oedd y rhan fwyaf o’r eglwysi Cymreig a enwodd.[[cite:g04-lloyd-gcynan,g5c7-hist-gcynan,g5c7-lloyd-death]]",
    "Pan fu farw Gruffudd yn 1137, yn hen ac yn ddall, tua dwy a phedwar ugain oed, cafodd y cysur o wybod ei fod yn gadael i’w feibion deyrnas ehangach a chyfoethocach nag unrhyw un a reolodd yn ei flynyddoedd iau. Cafodd ddiwedd duwiol a thangnefeddus â gwŷr eglwysig ei deyrnas a thu hwnt wrth erchwyn ei wely: yr Esgob Dafydd o Fangor, archddiacon yr esgobaeth, Simeon o Glynnog, a phrior Sant Werburgh yng Nghaer. Eneiniasant ef ag olew sanctaidd, a bendithiodd yntau ei feibion.[[cite:g2c-lloyd-churches,g04-lloyd-gcynan,g5c7-hist-gcynan]] Cofiwyd Simeon yn y cronicl fel ‘gŵr addfed o oed a doethineb’, a bu fyw hyd 1152.[[cite:g5c7-lloyd-death]]",
    "I Angharad, a fu fyw bum mlynedd ar hugain ar ei ôl, gadawodd hanner ei dda ac elw porthladd a fferi Aber Menai, golygfa llawer o anturiaethau ei ieuenctid.[[cite:g04-lloyd-gcynan,g5c7-hist-gcynan,g5c7-lloyd-death]] Fe’i rhoddwyd mewn cromen ar ochr chwith yr allor fawr ym Mangor, a galarodd Cymry, Gwyddelod a Daniaid amdano.[[cite:g5c7-hist-gcynan,g5c7-lloyd-death]]",
    "Galwodd y cronicl ef yn frenin a phennaeth a thywysog ac amddiffynnwr a heddychwr holl Gymru. Yn ôl arfer Cymru rhannwyd ei deyrnas rhwng ei feibion, ac aeth Owain a Chadwaladr â’i waith yn ei flaen.[[cite:historia-gruffudd,g07-brut-1137,g07-dwb-gcynan,g5c7-lloyd-death]] Felly, ysgrifennodd Lloyd, y cafodd orffwys o’r diwedd ŵr y bu ei fywyd yn helbulus a thymhestlog y tu hwnt i’r cyffredin.[[cite:g5c7-lloyd-death]]",
    "## Ei Fuchedd",
    "Hanes Gruffudd ap Cynan yw’r unig fuchedd i dywysog Cymreig o’r Oesoedd Canol sydd wedi goroesi, moliant a ysgrifennwyd gan glerigwr tua diwedd y ddeuddegfed ganrif yn ôl pob tebyg. Cyfieithiad o wreiddiol Lladin yw’r testun Cymraeg.[[cite:k3-gcynan-dwb]] Tybid ers tro fod y Fuchedd Ladin honno ar goll, ac mae Paul Russell wedi’i golygu, gyda chyfieithiad Saesneg wrth ei hochr.[[cite:g04-uwp-vita]]",
    "Trodd Arthur Jones y testun Cymraeg i’r Saesneg yn 1910, ac o’i dudalennau y daw llawer o’r stori hon: bachgen Swords, carcharor Caer, y brenin a guddiodd ei bobl yn y mynyddoedd ac a fu fyw i weld Gwynedd yn disgleirio o eglwysi gwyn.[[cite:g5c7-hist-gcynan]]",
])

WOVEN["event:Jesus College, Oxford"] = dict(en=[
    "On 27 June 1571 Queen Elizabeth I gave letters patent for a new college at Oxford, Jesus College. It was founded at the asking of Dr Hugh Price of Brecon, a Welsh lawyer and churchman, who left it a bequest of sixty pounds a year.[[cite:g26-vch-jesus,g02-dwb-hughprice,g26-jesus-about]]",
    "|| Founded | 27 June 1571",
    "|| Founder | Hugh Price of Brecon",
    "|| Known as | The Welsh college",
    "!! price",
    "## Hugh Price of Brecon",
    "The college began with one man’s gift. Hugh Price was a man of Brecon, born there about 1495, the son of Rhys ap Rhys.[[cite:g02-dwb-hughprice,g5c7-dwb-hprice]] He studied at Oxford and took the degree of doctor of canon law in 1526. In 1541 he became the first prebendary of Rochester, a post he held for the rest of his life, and in 1571 he was made treasurer of St Davids Cathedral.[[cite:g5c7-dwb-hprice]]",
    "Late in life he resolved to give his money and his estate to a new college at Oxford, and he petitioned the queen. The charter names Elizabeth as foundress and Price as the ‘original benefactor’, but in his own will Price wrote as the founder, and Wales has always remembered him so.[[cite:g5c7-dwb-hprice]]",
    "## Queen Elizabeth’s Foundation",
    "Queen Elizabeth issued the letters patent on 27 June 1571, at the request of Dr Hugh Price, for a college to be known as ‘Jesus College within the City and University of Oxford of Queen Elizabeth’s foundation’.[[cite:g26-vch-jesus]] It was the first college founded at Oxford after the Reformation, and it stands on Turl Street, in the historic heart of the city.[[cite:g02-dwb-hughprice,g26-jesus-about]] In that same year Price was made treasurer of St Davids, so the founding of his college crowned a long life spent in the service of the Church.[[cite:g5c7-dwb-hprice]]",
    "The letters patent named a principal, eight fellows and eight scholars, and appointed eight commissioners to draw up statutes. They gave the college the site, buildings and property of White Hall.[[cite:g26-vch-jesus]] The first principal was David Lewes, named on the day of foundation; Griffith Lloyd followed him in 1572 and Francis Bevans in 1586.[[cite:g5c7-vch-jesus]]",
    "## Hugh Price’s Gift",
    "The letters patent let the college receive a bequest from Price of £60 a year, which took some twenty-five years to come fully into effect, and part of his gift later helped to finish the south range of the first quadrangle.[[cite:g26-vch-jesus]] He died in August 1574 and was buried in Brecon priory.[[cite:g02-dwb-hughprice]] It was a widow’s gift that set the builders to work: Ann Lloyd, widow of Principal Griffith Lloyd, gave £100, and with it the building of about 1613 to 1620 began. Under Bevans’s successor, John Williams, the draft statutes had lain unconfirmed for seven years, and it was Griffith Powell, principal from 1613, who saw the new buildings rise.[[cite:g5c7-vch-jesus]]",
    "## The Welsh College",
    "Price was a Welsh lawyer and clergyman, and his college was from the first almost wholly Welsh: in its first fifty years 233 men came up from Wales and 70 more from the Welsh border, against 84 Englishmen. From 1571 to 1915 every principal but one came from Wales or was of Welsh descent, and it is still called the Welsh college at Oxford.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
    "Its first graduate is thought to have been David Powel, in 1573, who in 1584 published The Historie of Cambria, the book on which nearly every writer on Welsh history leaned until 1911.[[cite:g24-dwb-powel,powel-1584]] Powel, son of Hywel ap Dafydd ap Gruffudd of Llantysilio and Bryneglwys, had gone up to Oxford at sixteen and moved to the new college soon after it was founded, taking his degree on 3 March 1573 and his doctorate in 1583. He was vicar of Ruabon and of Meifod and chaplain to Sir Henry Sidney, and it was Sidney who, in 1583, asked him to make Humphrey Llwyd’s English version of Brut y Tywysogion ready for the press. Powel made it a far fuller book, and in 1585 he gave the world the first printed text of Gerald of Wales’s Journey through Wales and Description of Wales. He died early in 1598 and was buried at Ruabon.[[cite:g5c7-dwb-powel]]",
    "Powel was the first of a long line of the college’s scholars who shaped the learning of Wales. John Davies of Mallwyd, maker of the great Welsh dictionary of 1632, is said to have spent four years there, and graduated in 1594.[[cite:pt-jdm-dwb]] Rhys Prichard, the vicar of Llandovery whose verses became Canwyll y Cymry, went up to Jesus College at about eighteen.[[cite:k6-prichard-dwb]] He graduated in June 1602, and that August he was made vicar of Llandovery; in 1626 he became chancellor of St Davids, and he died about December 1644. Stephen Hughes first printed his verses by 1658, and brought out a complete edition in 1681.[[cite:g5c7-dwb-prichard]]",
    "## The Second Charter and the Chapel",
    "Eubule Thelwall laid the foundation of the chapel, which was consecrated on 28 May 1621, the year he became principal; in 1622 he won new letters patent from James I, under which the first statutes were signed, and he built the Principal’s Lodgings. He died in October 1630.[[cite:g26-vch-jesus]] The new letters patent raised the fellows and the scholars to sixteen each and let the college hold endowments of up to £600 a year, and its statutes were drawn close to those of Brasenose College.[[cite:g5c7-vch-jesus]]",
    "The first quadrangle grew out of the old buildings of White Hall, and Thelwall finished its south range.[[cite:g26-vch-jesus]]",
    "## Poets, War and a Second Quadrangle",
    "Francis Mansell, who followed Thelwall and was perhaps the greatest of its principals, began a second quadrangle about 1639.[[cite:g26-vch-jesus]] The college of those years trained poets as well as churchmen. Henry Vaughan of Trenewydd in Brecknock, the poet of Silex Scintillans, appears to have gone up to Oxford in 1638 as a member of Jesus College, and his twin brother Thomas entered the college at the end of that year and graduated in 1642.[[cite:g5c7-dwb-vaughan]]",
    "Then came the Civil War. Jesus College gave all its old plate, some 86 pounds of silver, to Charles I, and on 21 May 1648 Mansell was put out of the headship. He came back at the Restoration in 1660.[[cite:g5c7-vch-jesus]] Mansell, of the Mansels of Muddlescombe near Kidwelly, had entered the college in 1607. Put out with the fellows in 1648, he went home to Wales and lived at Llantrithyd Court in Glamorgan, but in 1651 he was allowed back to rooms in the tower above the college gate. He resigned in 1661 in favour of Leoline Jenkins, and when he died in the college on 1 May 1665 he left all his property to it.[[cite:g5c7-dwb-mansell]] Even in those hard years the library grew: Lord Herbert of Cherbury gave about 900 books in 1648, and Mansell nearly 600 more in 1649.[[cite:g5c7-vch-jesus]]",
    "## The Second Founder",
    "One young man of the war years became the college’s greatest benefactor. Leoline Jenkins was born at Llantrisant in 1625, went to school at Cowbridge and entered Jesus College in 1641. He took up arms for the king and afterwards taught pupils at Llantrithyd, before the troubles drove him abroad.[[cite:g5c7-dwb-ljenkins]]",
    "Leoline Jenkins, principal from 1661 to 1673, left all his estate to the college, and he has been called its second founder.[[cite:g26-vch-jesus]] He rose to be judge of the High Court of Admiralty, chief mediator at the peace congress of Nijmegen from 1675 to 1679, and Secretary of State from 1680 to 1684. He paid for the college library, built in 1679, provided for Cowbridge grammar school, and when he died on 1 September 1685 he was buried in the college chapel. His bequest raised the college’s income by some £700 a year, his books, rich in canon and civil law, came to its library, and from 1694 ‘Sir Leoline’s Divines’ were paid from his gift.[[cite:g5c7-dwb-ljenkins,g5c7-vch-jesus]]",
    "## Scholars of North and South",
    "The chapel gained its fine carved screen in 1693, and most of it survives.[[cite:g5c7-vch-jesus]] The second quadrangle, begun by Mansell about 1639, was completed in 1713, after some seventy years.[[cite:g26-vch-jesus]] In that same year died Edmund Meyricke, who left lands in north Wales to keep six scholars and six exhibitioners from the six counties of the north.[[cite:g26-vch-jesus]] Meyricke was born in 1636 at Garthlwyd, Llandderfel, entered Jesus College in 1656 and became a fellow in 1662; he served many parishes of west Wales and became treasurer of St Davids in 1690. In 1708 he set up a charity school at Carmarthen, which a codicil to his will moved to Bala, where it became Bala Grammar School, and his name is still linked to the college’s scholarships.[[cite:g5c7-dwb-meyrick]]",
    "His gift made the northern places the richer, and the young men of all Wales kept coming: between 1758 and 1789 the college took 248 entrants from south Wales and 306 from the north.[[cite:g5c7-vch-jesus]]",
    "## Treasures of Wales",
    "The college owns some of the greatest Welsh manuscripts, the Red Book of Hergest among them. About 150 of its manuscripts have been on loan to the Bodleian Library since 1886, and 61 of them were written in the fourteenth century or earlier.[[cite:g26-vch-jesus,g19-evans-redbook,g5c7-vch-jesus]]",
    "!! trea-red-book",
    "The Red Book of Hergest is the most famous of the college’s Welsh manuscripts, but it is not alone. Jesus College MS 119 is the Book of the Anchorite of Llanddewi Brefi, a small vellum book written in 1346 for Gruffudd ap Llywelyn ap Phylip ap Trahaearn of Cantref Mawr, by the hand of a friend of his, the anchorite at Llanddewi Brefi at that time.[[cite:t3e-anchorite-1346]] It holds Welsh religious writings, the Elucidarium among them, with Gabriel’s message to Mary and St John’s Gospel explained, and it ends with the land of Prester John.[[cite:bk3-evans-jesus]] The book once left the college: Owen Jones and William Owen bought it in 1800, and gave it back in 1806.[[cite:t3e-anchorite-1346]]",
    "Jesus College MS 20, of the early fifteenth century, is a little book of seventy leaves bound in oak boards. It holds Welsh poetry, the Seven Wise Men of Rome, genealogies of the saints and of the Welsh rulers, lists of kings, a map of the world and the opening of Brut y Brenhinedd.[[cite:bk3-evans-jesus,sevensages-j20]] Jesus College MS 22 begins with the roll of the physicians of Myddfai, Rhiwallon and his sons Cadwgan, Gruffudd and Einion, which, it says, every physician should know and keep well.[[cite:bk3-evans-jesus]]",
    "## Cymraeg in the Chapel",
    "The nineteenth century brought great changes to Oxford. Under the ordinances of 1857 half the fellowships were to stay Welsh, and from 1882 the official fellowships were thrown open, though the college kept the right to elect Welsh fellows.[[cite:g5c7-vch-jesus]] Yet the college’s Welsh heart beat stronger, not weaker: from 1879 services were held in Cymraeg in the chapel twice a week, and they went on until 1925. An undergraduate library was set up in 1865 and named after Meyricke, and in 1927 the books of the Reverend Charles Plummer were given to enrich the college’s collection on the languages of Wales and her sister lands.[[cite:g5c7-vch-jesus]]",
    "## From Cwmrheidol to the Principal’s Lodgings",
    "The first man to hold the college’s new chair, Sir John Rhŷs, had come a long way to it. He was born in 1840 at Aberceiro in Cwmrheidol, the son of Hugh Rees, who worked on the farm and kept a few plots of his own, and he went to the British school at Ponterwyd and the Normal College at Bangor.[[cite:pi-rhys-dwb]] He came up to Jesus College with a scholarship in October 1865, took a first, and studied in Paris, Heidelberg, Leipzig and Göttingen.[[cite:pi-rhys-dwb]]",
    "Back in Wales as an inspector of schools from 1871, he studied the inscribed memorial stones of every part of the country, and in 1877 he was appointed to the new chair at Jesus College.[[cite:pi-rhys-dwb]] Its Jesus Professor of Celtic has been based at the college from the start, and in October 1877 Rhŷs became one of its first three Honorary Fellows, beside the poet Lewis Morris and the historian J. R. Green.[[cite:g39-jesus-welsh,g5c7-vch-jesus]] With J. Gwenogvryn Evans he edited the Mabinogion and the Bruts from the Red Book of Hergest, the college’s own treasure.[[cite:pi-rhys-dwb]]",
    "His first book, Lectures on Welsh Philology, came out in 1877, and in 1881 he became an official fellow and bursar of the college. He served Wales on commission after commission: on education in Wales in 1881, on land in Wales in 1893 and on the University of Wales in 1907, and he chaired the commission on the ancient monuments of Wales. With D. Brynmor-Jones he wrote The Welsh People in 1900.[[cite:g5c7-dwb-rhys]]",
    "He was Principal from 1895 until his death in 1915, and was knighted in 1907 and made a Privy Councillor in 1911; he died on 17 December 1915.[[cite:pi-rhys-dwb,g26-vch-jesus,g5c7-dwb-rhys]] In his years the college built new ranges on Ship Street in 1906–8, with the Sir Leoline Jenkins Laboratories for chemistry, which were formally opened on 23 June 1908 and closed in 1947.[[cite:g26-vch-jesus]] In him Hugh Price’s college came full circle: a farm worker’s son from Ceredigion stood at the head of the college founded for the young men of Wales.",
    "## Still the Welsh College",
    "In the twentieth century the novelist T. Rowland Hughes, the quarryman’s son from Llanberis, studied there before he went to teach at Coleg Harlech.[[cite:g54-bbccymru-trh]] Born at Llanberis on 17 April 1903, he had taken a first in English and Welsh at Bangor in 1925 before going on to Oxford. After Coleg Harlech he joined the BBC in Cardiff in 1935, won the chair of the National Eisteddfod in 1937 and again in 1940, and, though struck by multiple sclerosis, wrote a novel each Christmas, from O Law i Law in 1943 to Y Cychwyn in 1947. He died on 24 October 1949.[[cite:g5c7-dwb-trh]] Its old members also include T. E. Lawrence, Harold Wilson, Norman Manley and the writer Francesca Simon.[[cite:g26-jesus-about]]",
    "Its dining hall, chapel and Principal’s Lodgings are still used for the purposes they were built for, and its Fellows’ Library still keeps the early printed books given by generations of benefactors.[[cite:g26-jesus-about,g5c7-jesus-today,g5c7-vch-jesus]] Today the college has some 356 undergraduates, 370 graduate students and 110 fellows, with more than 6,400 old members in 84 countries.[[cite:g5c7-jesus-today]] And every year it keeps St David’s Day to mark its Welsh origins.[[cite:g26-vch-jesus,g26-jesus-about]]",
], cy=[
    "Ar 27 Mehefin 1571 rhoddodd y Frenhines Elisabeth I lythyrau breinio i goleg newydd yn Rhydychen, Coleg Iesu. Fe’i sefydlwyd ar gais Dr Hugh Price o Aberhonddu, cyfreithiwr ac eglwyswr o Gymro, a adawodd gymynrodd o drigain punt y flwyddyn iddo.[[cite:g26-vch-jesus,g02-dwb-hughprice,g26-jesus-about]]",
    "|| Sefydlwyd | 27 Mehefin 1571",
    "|| Sylfaenydd | Hugh Price o Aberhonddu",
    "|| Fe’i gelwir | Coleg y Cymry",
    "!! price",
    "## Hugh Price o Aberhonddu",
    "Dechreuodd y coleg â rhodd un dyn. Gŵr o Aberhonddu oedd Hugh Price, a aned yno tua 1495, yn fab i Rys ap Rhys.[[cite:g02-dwb-hughprice,g5c7-dwb-hprice]] Astudiodd yn Rhydychen a chymryd gradd doethur yn y gyfraith eglwysig yn 1526. Yn 1541 daeth yn brebendari cyntaf Rochester, swydd a ddaliodd weddill ei oes, ac yn 1571 fe’i gwnaed yn drysorydd Eglwys Gadeiriol Tyddewi.[[cite:g5c7-dwb-hprice]]",
    "Yn hwyr yn ei oes penderfynodd roi ei arian a’i stad i goleg newydd yn Rhydychen, a deisebodd y frenhines. Mae’r siarter yn enwi Elisabeth yn sylfaenydd a Price yn ‘original benefactor’, ond yn ei ewyllys ei hun ysgrifennodd Price fel y sylfaenydd, ac felly y cofiodd Cymru ef erioed.[[cite:g5c7-dwb-hprice]]",
    "## Sefydliad y Frenhines Elisabeth",
    "Cyhoeddodd y Frenhines Elisabeth y llythyrau patent ar 27 Mehefin 1571, ar gais Dr Hugh Price, ar gyfer coleg i’w alw’n ‘Jesus College within the City and University of Oxford of Queen Elizabeth’s foundation’.[[cite:g26-vch-jesus]] Hwn oedd y coleg cyntaf a sefydlwyd yn Rhydychen wedi’r Diwygiad Protestannaidd, a saif ar Turl Street, yng nghanol hanesyddol y ddinas.[[cite:g02-dwb-hughprice,g26-jesus-about]] Yr un flwyddyn gwnaed Price yn drysorydd Tyddewi, felly coronodd sefydlu ei goleg oes hir a dreuliwyd yng ngwasanaeth yr Eglwys.[[cite:g5c7-dwb-hprice]]",
    "Enwodd y llythyrau patent brifathro, wyth cymrawd ac wyth ysgolor, a phenodi wyth comisiynydd i lunio statudau. Rhoddasant i’r coleg safle, adeiladau ac eiddo White Hall.[[cite:g26-vch-jesus]] Y prifathro cyntaf oedd David Lewes, a enwyd ar ddydd y sefydlu; dilynodd Griffith Lloyd ef yn 1572 a Francis Bevans yn 1586.[[cite:g5c7-vch-jesus]]",
    "## Rhodd Hugh Price",
    "Caniataodd y llythyrau patent i’r coleg dderbyn cymynrodd gan Price o £60 y flwyddyn, a gymerodd ryw bum mlynedd ar hugain i ddod i rym yn llawn, a helpodd rhan o’i rodd yn ddiweddarach i orffen rhes ddeheuol y cwad cyntaf.[[cite:g26-vch-jesus]] Bu farw ym mis Awst 1574 a’i gladdu ym mhriordy Aberhonddu.[[cite:g02-dwb-hughprice]] Rhodd gweddw a osododd yr adeiladwyr ar waith: rhoddodd Ann Lloyd, gweddw’r Prifathro Griffith Lloyd, £100, ac â hi y dechreuwyd adeiladu tua 1613 i 1620. Dan olynydd Bevans, John Williams, bu’r statudau drafft heb eu cadarnhau am saith mlynedd, a Griffith Powell, prifathro o 1613, a welodd yr adeiladau newydd yn codi.[[cite:g5c7-vch-jesus]]",
    "## Coleg y Cymry",
    "Cyfreithiwr a chlerigwr o Gymro oedd Price, ac roedd ei goleg o’r dechrau bron yn gwbl Gymreig: yn ei hanner can mlynedd cyntaf daeth 233 o Gymru a 70 arall o’r gororau, o’u cymharu ag 84 o Saeson. O 1571 hyd 1915 roedd pob prifathro ond un yn dod o Gymru neu o dras Gymreig, ac fe’i gelwir o hyd yn goleg y Cymry yn Rhydychen.[[cite:g26-vch-jesus,g39-jesus-welsh,g26-jesus-about]]",
    "Credir mai ei raddedig cyntaf oedd David Powel, yn 1573, a gyhoeddodd yn 1584 The Historie of Cambria, y llyfr y pwysai bron pob awdur ar hanes Cymru arno hyd 1911.[[cite:g24-dwb-powel,powel-1584]] Roedd Powel, mab Hywel ap Dafydd ap Gruffudd o Landysilio a Bryneglwys, wedi mynd i Rydychen yn un ar bymtheg a symud i’r coleg newydd yn fuan wedi’i sefydlu, gan raddio ar 3 Mawrth 1573 a chymryd ei ddoethuriaeth yn 1583. Bu’n ficer Rhiwabon a Meifod ac yn gaplan i Syr Henry Sidney, a Sidney a ofynnodd iddo yn 1583 baratoi fersiwn Saesneg Humphrey Llwyd o Frut y Tywysogion i’r wasg. Gwnaeth Powel lyfr llawer llawnach ohono, ac yn 1585 rhoddodd i’r byd y testun printiedig cyntaf o Daith drwy Gymru a Disgrifiad o Gymru Gerallt Gymro. Bu farw’n gynnar yn 1598 a’i gladdu yn Rhiwabon.[[cite:g5c7-dwb-powel]]",
    "Powel oedd y cyntaf o linach hir o ysgolheigion y coleg a luniodd ddysg Cymru. Dywedir i John Davies, Mallwyd, awdur geiriadur Cymraeg mawr 1632, dreulio pedair blynedd yno, a graddiodd yn 1594.[[cite:pt-jdm-dwb]] Aeth Rhys Prichard, ficer Llanymddyfri y daeth ei benillion yn Ganwyll y Cymry, i Goleg Iesu tua deunaw oed.[[cite:k6-prichard-dwb]] Graddiodd ym Mehefin 1602, ac ym mis Awst y flwyddyn honno fe’i gwnaed yn ficer Llanymddyfri; yn 1626 daeth yn ganghellor Tyddewi, a bu farw tua Rhagfyr 1644. Argraffodd Stephen Hughes ei benillion gyntaf erbyn 1658, a chyhoeddi argraffiad cyflawn yn 1681.[[cite:g5c7-dwb-prichard]]",
    "## Yr Ail Siarter a’r Capel",
    "Gosododd Eubule Thelwall sylfaen y capel, a gysegrwyd ar 28 Mai 1621, y flwyddyn y daeth yn brifathro; yn 1622 cafodd lythyrau patent newydd gan Iago I, a than y rheini y llofnodwyd y statudau cyntaf, a chododd Lety’r Prifathro. Bu farw ym mis Hydref 1630.[[cite:g26-vch-jesus]] Cododd y llythyrau patent newydd y cymrodyr a’r ysgolorion i un ar bymtheg yr un a chaniatáu i’r coleg ddal gwaddol hyd at £600 y flwyddyn, a lluniwyd ei statudau’n debyg i rai Coleg Brasenose.[[cite:g5c7-vch-jesus]]",
    "Tyfodd y cwad cyntaf o hen adeiladau White Hall, a gorffennodd Thelwall ei res ddeheuol.[[cite:g26-vch-jesus]]",
    "## Beirdd, Rhyfel ac Ail Gwad",
    "Dechreuodd Francis Mansell, a ddilynodd Thelwall ac a oedd efallai’r mwyaf o’i brifathrawon, ail gwad tua 1639.[[cite:g26-vch-jesus]] Hyfforddai’r coleg yn y blynyddoedd hynny feirdd yn ogystal ag eglwyswyr. Ymddengys i Henry Vaughan o Drenewydd ym Mrycheiniog, bardd Silex Scintillans, fynd i Rydychen yn 1638 fel aelod o Goleg Iesu, ac aeth ei efaill Thomas i’r coleg ddiwedd y flwyddyn honno a graddio yn 1642.[[cite:g5c7-dwb-vaughan]]",
    "Yna daeth y Rhyfel Cartref. Rhoddodd Coleg Iesu ei holl hen blât, tua 86 pwys o arian, i Siarl I, ac ar 21 Mai 1648 bwriwyd Mansell o’r brifathrawiaeth. Daeth yn ôl adeg yr Adferiad yn 1660.[[cite:g5c7-vch-jesus]] Roedd Mansell, o Fanseliaid Muddlescombe ger Cydweli, wedi mynd i’r coleg yn 1607. Wedi’i fwrw allan gyda’r cymrodyr yn 1648, aeth adref i Gymru a byw yn Llys Llantrithyd ym Morgannwg, ond yn 1651 cafodd ddychwelyd i ystafelloedd yn y tŵr uwchben porth y coleg. Ymddiswyddodd yn 1661 o blaid Leoline Jenkins, a phan fu farw yn y coleg ar 1 Mai 1665 gadawodd ei holl eiddo iddo.[[cite:g5c7-dwb-mansell]] Hyd yn oed yn y blynyddoedd caled hynny tyfodd y llyfrgell: rhoddodd yr Arglwydd Herbert o Chirbury tua 900 o lyfrau yn 1648, a Mansell bron 600 arall yn 1649.[[cite:g5c7-vch-jesus]]",
    "## Yr Ail Sylfaenydd",
    "Daeth un llanc o flynyddoedd y rhyfel yn gymwynaswr mwyaf y coleg. Ganed Leoline Jenkins yn Llantrisant yn 1625, aeth i’r ysgol yn y Bont-faen ac i Goleg Iesu yn 1641. Cododd arfau dros y brenin ac wedyn dysgodd ddisgyblion yn Llantrithyd, cyn i’r helyntion ei yrru dros y môr.[[cite:g5c7-dwb-ljenkins]]",
    "Gadawodd Leoline Jenkins, prifathro o 1661 hyd 1673, ei holl stad i’r coleg, ac fe’i galwyd yn ail sylfaenydd iddo.[[cite:g26-vch-jesus]] Cododd i fod yn farnwr Llys y Morlys, yn brif gyfryngwr cynhadledd heddwch Nijmegen o 1675 hyd 1679, ac yn Ysgrifennydd Gwladol o 1680 hyd 1684. Talodd am lyfrgell y coleg, a godwyd yn 1679, darparodd ar gyfer ysgol ramadeg y Bont-faen, a phan fu farw ar 1 Medi 1685 fe’i claddwyd yng nghapel y coleg. Cododd ei gymynrodd incwm y coleg tua £700 y flwyddyn, daeth ei lyfrau, yn gyfoethog mewn cyfraith eglwysig a sifil, i’w lyfrgell, ac o 1694 telid ‘Sir Leoline’s Divines’ o’i rodd.[[cite:g5c7-dwb-ljenkins,g5c7-vch-jesus]]",
    "## Ysgolorion y Gogledd a’r De",
    "Cafodd y capel ei sgrîn gerfiedig gain yn 1693, ac mae’r rhan fwyaf ohoni wedi goroesi.[[cite:g5c7-vch-jesus]] Cwblhawyd yr ail gwad, a ddechreuwyd gan Mansell tua 1639, yn 1713, wedi rhyw saith deg mlynedd.[[cite:g26-vch-jesus]] Yr un flwyddyn bu farw Edmund Meyricke, a adawodd diroedd yng ngogledd Cymru i gynnal chwe ysgolor a chwe arddangoswr o chwe sir y gogledd.[[cite:g26-vch-jesus]] Ganed Meyricke yn 1636 yng Ngarthlwyd, Llandderfel, aeth i Goleg Iesu yn 1656 a daeth yn gymrawd yn 1662; gwasanaethodd lawer o blwyfi yn y gorllewin a daeth yn drysorydd Tyddewi yn 1690. Yn 1708 sefydlodd ysgol elusennol yng Nghaerfyrddin, a symudwyd gan atodiad i’w ewyllys i’r Bala, lle daeth yn Ysgol Ramadeg y Bala, ac mae ei enw’n dal ynghlwm wrth ysgoloriaethau’r coleg.[[cite:g5c7-dwb-meyrick]]",
    "Gwnaeth ei rodd leoedd y gogledd yn gyfoethocach, a daliai gwŷr ifanc Cymru gyfan i ddod: rhwng 1758 a 1789 derbyniodd y coleg 248 o dde Cymru a 306 o’r gogledd.[[cite:g5c7-vch-jesus]]",
    "## Trysorau Cymru",
    "Mae’r coleg yn berchen ar rai o’r llawysgrifau Cymraeg mwyaf, Llyfr Coch Hergest yn eu plith. Mae tua 150 o’i lawysgrifau ar fenthyg yn Llyfrgell Bodley er 1886, ac ysgrifennwyd 61 ohonynt yn y bedwaredd ganrif ar ddeg neu’n gynharach.[[cite:g26-vch-jesus,g19-evans-redbook,g5c7-vch-jesus]]",
    "!! trea-red-book",
    "Llyfr Coch Hergest yw’r enwocaf o lawysgrifau Cymraeg y coleg, ond nid yw ar ei ben ei hun. Coleg Iesu MS 119 yw Llyfr Ancr Llanddewi Brefi, llyfr bach memrwn a ysgrifennwyd yn 1346 i Ruffudd ap Llywelyn ap Phylip ap Trahaearn o’r Cantref Mawr, gan law cyfaill iddo, yr ancr yn Llanddewi Brefi ar y pryd.[[cite:t3e-anchorite-1346]] Mae ynddo ysgrifeniadau crefyddol Cymraeg, yr Elucidarium yn eu plith, gyda chyfarchiad Gabriel i Fair ac esboniad ar Efengyl Ioan, ac mae’n gorffen â gwlad Preutur Siôn.[[cite:bk3-evans-jesus]] Gadawodd y llyfr y coleg unwaith: prynodd Owen Jones a William Owen ef yn 1800, a’i roi’n ôl yn 1806.[[cite:t3e-anchorite-1346]]",
    "Llyfr bach o ddeg dalen a thrigain wedi’i rwymo mewn byrddau derw yw Coleg Iesu MS 20, o ddechrau’r bymthegfed ganrif. Mae ynddo farddoniaeth Gymraeg, Saith Doethon Rhufain, achau’r saint a thywysogion Cymru, rhestrau o frenhinoedd, map o’r byd a dechrau Brut y Brenhinedd.[[cite:bk3-evans-jesus,sevensages-j20]] Mae Coleg Iesu MS 22 yn dechrau â rhestr meddygon Myddfai, Rhiwallon a’i feibion Cadwgan, Gruffudd ac Einion, y dylai pob meddyg, meddai, eu hadnabod a’u cadw’n dda.[[cite:bk3-evans-jesus]]",
    "## Y Gymraeg yn y Capel",
    "Daeth newidiadau mawr i Rydychen yn y bedwaredd ganrif ar bymtheg. Dan ordinhadau 1857 roedd hanner y cymrodoriaethau i aros yn Gymreig, ac o 1882 agorwyd y cymrodoriaethau swyddogol i bawb, er i’r coleg gadw’r hawl i ethol cymrodyr Cymreig.[[cite:g5c7-vch-jesus]] Eto curai calon Gymreig y coleg yn gryfach, nid yn wannach: o 1879 cynhelid gwasanaethau Cymraeg yn y capel ddwywaith yr wythnos, a pharhaent hyd 1925. Sefydlwyd llyfrgell i’r israddedigion yn 1865 a’i henwi ar ôl Meyricke, ac yn 1927 rhoddwyd llyfrau’r Parchedig Charles Plummer i gyfoethogi casgliad y coleg ar ieithoedd Cymru a’i chwaer-wledydd.[[cite:g5c7-vch-jesus]]",
    "## O Gwmrheidol i Lety’r Pennaeth",
    "Roedd y gŵr cyntaf i ddal cadair newydd y coleg, Syr John Rhŷs, wedi dod yn bell iddi. Fe’i ganed yn 1840 yn Aberceiro yng Nghwmrheidol, yn fab i Hugh Rees, a weithiai ar y fferm ac a gadwai ychydig o dir ei hun, ac aeth i’r ysgol Frytanaidd ym Mhonterwyd ac i’r Coleg Normal ym Mangor.[[cite:pi-rhys-dwb]] Aeth i Goleg Iesu ag ysgoloriaeth ym mis Hydref 1865, cafodd radd dosbarth cyntaf, ac astudiodd ym Mharis, Heidelberg, Leipzig a Göttingen.[[cite:pi-rhys-dwb]]",
    "Yn ôl yng Nghymru fel arolygwr ysgolion o 1871, astudiodd feini coffa arysgrifedig pob rhan o’r wlad, ac yn 1877 fe’i penodwyd i’r gadair newydd yng Ngholeg Iesu.[[cite:pi-rhys-dwb]] Bu Athro Celteg Iesu yn y coleg o’r cychwyn, ac ym mis Hydref 1877 daeth Rhŷs yn un o’i dri Chymrawd Er Anrhydedd cyntaf, gyda’r bardd Lewis Morris a’r hanesydd J. R. Green.[[cite:g39-jesus-welsh,g5c7-vch-jesus]] Gyda J. Gwenogvryn Evans golygodd y Mabinogion a’r Brutiau o Lyfr Coch Hergest, trysor y coleg ei hun.[[cite:pi-rhys-dwb]]",
    "Daeth ei lyfr cyntaf, Lectures on Welsh Philology, allan yn 1877, ac yn 1881 daeth yn gymrawd swyddogol ac yn fwrsar y coleg. Gwasanaethodd Gymru ar gomisiwn ar ôl comisiwn: ar addysg yng Nghymru yn 1881, ar y tir yng Nghymru yn 1893 ac ar Brifysgol Cymru yn 1907, a bu’n gadeirydd y comisiwn ar henebion Cymru. Gyda D. Brynmor-Jones ysgrifennodd The Welsh People yn 1900.[[cite:g5c7-dwb-rhys]]",
    "Bu’n Brifathro o 1895 hyd ei farw yn 1915, a’i urddo’n farchog yn 1907 a’i wneud yn Gyfrin Gynghorydd yn 1911; bu farw ar 17 Rhagfyr 1915.[[cite:pi-rhys-dwb,g26-vch-jesus,g5c7-dwb-rhys]] Yn ei flynyddoedd ef cododd y coleg resi newydd ar Ship Street yn 1906–8, gyda Labordai Syr Leoline Jenkins ar gyfer cemeg, a agorwyd yn ffurfiol ar 23 Mehefin 1908 ac a gaewyd yn 1947.[[cite:g26-vch-jesus]] Ynddo ef daeth coleg Hugh Price yn gylch cyflawn: mab gwas fferm o Geredigion yn ben ar y coleg a sefydlwyd i ddynion ifanc Cymru.",
    "## Coleg y Cymry o Hyd",
    "Yn yr ugeinfed ganrif bu’r nofelydd T. Rowland Hughes, mab y chwarelwr o Lanberis, yn astudio yno cyn mynd i ddysgu yng Ngholeg Harlech.[[cite:g54-bbccymru-trh]] Wedi’i eni yn Llanberis ar 17 Ebrill 1903, cafodd radd dosbarth cyntaf yn Saesneg a Chymraeg ym Mangor yn 1925 cyn mynd ymlaen i Rydychen. Wedi Coleg Harlech ymunodd â’r BBC yng Nghaerdydd yn 1935, enillodd gadair yr Eisteddfod Genedlaethol yn 1937 ac eto yn 1940, ac er i sglerosis ymledol ei daro, ysgrifennodd nofel bob Nadolig, o O Law i Law yn 1943 hyd Y Cychwyn yn 1947. Bu farw ar 24 Hydref 1949.[[cite:g5c7-dwb-trh]] Ymhlith ei hen aelodau hefyd mae T. E. Lawrence, Harold Wilson, Norman Manley a’r awdur Francesca Simon.[[cite:g26-jesus-about]]",
    "Mae ei neuadd fwyta, ei gapel a Llety’r Prifathro yn dal i gael eu defnyddio at y dibenion y’u codwyd ar eu cyfer, ac mae Llyfrgell y Cymrodyr yn dal i gadw’r llyfrau printiedig cynnar a roddwyd gan genedlaethau o gymwynaswyr.[[cite:g26-jesus-about,g5c7-jesus-today,g5c7-vch-jesus]] Heddiw mae gan y coleg tua 356 o israddedigion, 370 o fyfyrwyr graddedig a 110 o gymrodyr, gyda mwy na 6,400 o hen aelodau mewn 84 o wledydd.[[cite:g5c7-jesus-today]] A phob blwyddyn ceidw Ddydd Gŵyl Dewi i nodi ei wreiddiau Cymreig.[[cite:g26-vch-jesus,g26-jesus-about]]",
])

WOVEN["event:John Davies’s dictionary"] = dict(en=[
    "In 1632 Dr John Davies of Mallwyd published his great dictionary, Welsh to Latin and Latin to Welsh, the Dictionarium Duplex. It crowned the work of one of the greatest of Welsh scholars.[[cite:pt-jdm-dwb,g27-gtj-rudimenta]]",
    "|| Published | 1632",
    "|| Author | John Davies, rector of Mallwyd",
    "|| Also wrote | A Welsh grammar in Latin, 1621",
    "## Before the Dictionary",
    "When John Davies was born, the printed book in Cymraeg was still young. William Salesbury’s A Dictionary in Englyshe and Welshe, made in 1547 to help his fellow countrymen learn English, was one of the very first books printed in Cymraeg, and about the same time Salesbury gathered the old proverbs of the nation in Oll Synnwyr pen Kembero ygyd. In 1567 came the Welsh New Testament, most of it Salesbury’s own translation, published with the Welsh Book of Common Prayer.[[cite:g5c7-dwb-salesbury]]",
    "Then, in 1588, William Morgan’s whole Bible in Cymraeg came from the press in London, between September and 20 November, with his Psalms printed separately the same year. His work, in the words of the Dictionary of Welsh Biography, marks the real beginnings of the literature of modern Wales, and it gave the language a new range and freedom.[[cite:g5c7-dwb-wmorgan]] The boy from Llanferres would grow up to finish what these men had begun.",
    "## The Weaver’s Son",
    "John Davies was born about 1567 in the parish of Llanferres in Denbighshire, the son of David ap John ap Rees, said to have been a weaver, and of Elizabeth, daughter of Lewis ap David Lloyd. He had three sisters, Jane, Catherine and Gwen.[[cite:pt-jdm-dwb,g5c7-dwb-jdavies]] He is said to have spent four years at Jesus College, Oxford, the Welsh college, and he graduated on 16 March 1594.[[cite:pt-jdm-dwb,g5c7-dwb-jdavies]]",
    "## At Morgan’s Feet",
    "Davies was closely bound to Bishop William Morgan. A letter of his own speaks of a time when he lived near Llandaff, perhaps from 1595 to 1601, the years when Morgan was bishop there, before Morgan moved to St Asaph in 1601. Morgan had been consecrated bishop of Llandaff on 30 June 1595, so in those years the young graduate lived close by the translator himself.[[cite:g5c7-dwb-jdavies,g5c7-dwb-wmorgan]]",
    "!! person-william-morgan",
    "In the preface to his grammar of 1621 Davies called himself an unworthy assistant to the translators of the Bible into Welsh, William Morgan and Richard Parry.[[cite:pt-jdm-dwb]] He had helped Bishop Morgan with the Welsh Book of Common Prayer of 1599.[[cite:g27-gtj-rudimenta]] In the preface to his dictionary he honoured Morgan as the Gamaliel at whose feet he had been brought up.[[cite:pt-jdm-dwb]] Morgan died on 10 September 1604.[[cite:g5c7-dwb-wmorgan]]",
    "## Rector of Mallwyd",
    "In that same year, 1604, Davies became rector of Mallwyd in Merioneth, and there he stayed until his death, forty years on, seldom leaving it.[[cite:pt-jdm-dwb]] He became a bachelor of divinity at Lincoln College, Oxford, in 1608, and a doctor in 1616. He held Llan-ym-Mawddwy from 1614 as well as Mallwyd, and in 1617 he was made a prebendary of St Asaph.[[cite:pt-jdm-dwb]] About 1614 he was also given the living of Darowen, which he gave up in 1621 for that of Llanfor, near Bala.[[cite:g5c7-dwb-jdavies]]",
    "!! mallwyd",
    "About 1609 he married Jane Price of Llwyn Ynn, in the parish of Llanfair Dyffryn Clwyd, a granddaughter of baron Lewis Owen of Dolgellau and sister of the wife of Bishop Richard Parry.[[cite:pt-jdm-dwb,f6a-dwb-jdavies]] So the scholar of Mallwyd was bound by marriage to the bishop whose Bible he was soon to help make.",
    "He did not keep only to his study. The packhorse bridge of Pont Minllyn, which crosses the Dyfi in two stone arches on a pier in midstream near Dinas Mawddwy, was put up at his own expense, one of many works of improvement he carried out in the district. Its upper part has gone and is grassed over, but the arches still stand, and Cadw counts it an important early road bridge built by the famous scholar; it is listed and scheduled as an ancient monument.[[cite:g5c7-cadw-minllyn]]",
    "## The Bible of 1620 and the Grammar of 1621",
    "He is believed to have been the main editor of the revised Welsh Bible of 1620, often called Richard Parry’s Bible, and he was chiefly responsible for it and for the much-loved Book of Common Prayer of 1621. Much of the credit for the even, uniform language of that Bible is now given to him.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb,g5c7-dwb-jdavies]]",
    "Richard Parry, born in 1560, son of John ap Harri of Pwllhalog in the parish of Cwm, had been master of the free school at Ruthin and dean of Bangor, and on 30 December 1604 he was consecrated bishop of St Asaph, in the same year that Davies came to Mallwyd. About 1598 he had married Gwen, daughter of John ap Rhys Wyn, the sister of Davies’s wife. The Bible of 1620 and the Prayer Book of 1621 carry Parry’s name, but the Dictionary of Welsh Biography says that his brother-in-law, Dr John Davies of Mallwyd, did most of the work. Parry died at Dyserth on 26 September 1623, leaving a pension at Jesus College for a poor scholar of Ruthin.[[cite:g5c7-dwb-rparry]]",
    "In 1621 he published a grammar of Welsh written in Latin, Antiquae linguae Britannicae, the ancient British tongue.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb]] His grammar rests on close study of the manuscripts and of the Welsh poets.[[cite:pt-jdm-dwb]] One copy of it, in the Welsh Library at Bangor, carries an englyn in Latin written in it in 1738 by the Anglesey poet Goronwy Owen.[[cite:g27-gtj-rudimenta]] Goronwy, born on New Year’s Day 1723, had been at Friars School in Bangor since 1737, so he wrote it as a boy of fifteen, already a fine classical scholar. He went on to Jesus College, to the great cywyddau that made his name, and at last to Virginia, where he died in 1769.[[cite:g5c7-dwb-goronwy]]",
    "## Thomas Wiliems of Trefriw",
    "The dictionary that followed rested partly on the work of another scholar. Thomas Wiliems of Trefriw, priest, scribe and physician, had made a great Latin–Welsh dictionary, the Thesaurus Linguae Latinae et Cambrobrytannicae, built in the main on the Latin–English dictionary of Thomas Thomas.[[cite:wd-dwb-wiliems]] For each Latin word he gave several Welsh ones, with quotations from the manuscripts he had read, and in 1620 he wrote that gathering the material had taken him fifty years and the writing four.[[cite:wd-dwb-wiliems]]",
    "Wiliems was born in 1545 or 1546 in Arllechwedd Isaf, the son of Wiliam ap Thomas ap Gronwy; his mother Catherine was a daughter of Meredydd Wynn of Gwydir. Probably schooled at Gwydir before he went to Oxford, he was curate at Trefriw by 1573 and physician to his kinsman Sir John Wynn of Gwydir, and Davies himself called him a doctor of note. He copied the Welsh Laws and a collection of Welsh proverbs with his own hand.[[cite:g5c7-dwb-twiliems]]",
    "It filled three closely written quarto volumes, now Peniarth MS 228. Sir John Wynn of Gwydir agreed to see it printed, but Wiliems died, probably in 1622, and his manuscripts passed to Wynn.[[cite:wd-dwb-wiliems]] So it was John Davies, at Sir John Wynn’s asking, who brought the work to the press, shortening it into the Latin–Welsh half of his own book, while the larger work stayed in manuscript.[[cite:wd-dwb-wiliems,f6a-dwb-jdavies,g5c7-dwb-twiliems]]",
    "## Forty Years in the Making",
    "The Welsh–Latin half of the dictionary was his own work, begun in 1593, when he was still a young man at Oxford. For almost forty years he gathered its words from the poets and the old books.[[cite:pt-jdm-dwb]] He did it in a quiet country parish: Mallwyd is a small village where the Dyfi runs below the Aran mountains, with the rectory a short walk from the church and a great yew in the churchyard.[[cite:g5c7-borrow-mallwyd]] Many of the manuscripts that Davies copied, or had copied for him, survive.[[cite:pt-jdm-dwb]]",
    "## The London Merchants",
    "A book of that size cost a great deal to print, and the money came from London. Rowland Heylin, of the Heylin family of Pentreheilyn in Powys, had been apprenticed to a London merchant in 1567, became free of the Ironmongers’ Company in 1584, was twice its master of the Ironmongers’ Company, and in 1624 was chosen alderman and sheriff of the city.[[cite:f6a-dwb-heylin]] With Sir Thomas Myddelton he used his fortune to pay for Welsh books, which came from the London presses in large numbers between 1630 and 1632, and the two of them paid for the dictionary to be printed.[[cite:f6a-dwb-heylin,k6-heylyn-dwb]]",
    "Among those books were Davies’s dictionary, Rowland Vaughan’s Welsh translation of The Practice of Piety, and the Welsh quarto Bible of 1630, bound up with the Prayer Book and the psalms of Edmund Prys.[[cite:f6a-dwb-heylin]] Heylin died in 1631, before the dictionary was out. His own age remembered him as ‘a man of singular goodness’, and his portrait still hangs in Ironmongers’ Hall.[[cite:f6a-dwb-heylin]]",
    "The translator of that Welsh Practice of Piety was a Merioneth neighbour of Davies. Rowland Vaughan of Caer-gai, born about 1590, eldest son of John Vaughan and Ellen Nanney of Nannau, called his book Yr Ymarfer o Dduwioldeb, and the poet Gruffydd Phylip praised it in six englynion printed at its start. He went on translating religious books for thirty years, the last of them published in 1660.[[cite:g5c7-dwb-rvaughancg]]",
    "## The Book of 1632",
    "Davies spent almost a year in London while the book was in the press.[[cite:pt-jdm-dwb]] It came out in 1632 under a proud title: Antiquae Linguae Britannicae et Linguae Latinae Dictionarium Duplex, the double dictionary of the ancient British tongue and of Latin.[[cite:f6a-dwb-jdavies]] It crowned all his work. His grammar and dictionary together laid a firm foundation for the study of the Welsh language.[[cite:pt-jdm-dwb]]",
    "In the same year, 1632, he published his Welsh translation Llyfr y Resolusion, and in 1633 he edited Y Llyfr Plygain a’r Catechisme.[[cite:pt-jdm-dwb]]",
    "## The Church at Mallwyd",
    "While the book went through the press in London, Davies’s parish waited for him at Mallwyd. Its church is dedicated to St Tydecho, and Davies, rector from 1604 to 1644, altered and restored it with what the record calls a ‘benign and influential hand’, adding the north porch and the tower.[[cite:f6a-cadw-mallwyd]] The porch still carries its date, 1641, and the initials G H. The church is built of local slate rubble, with a wide nave and a narrower chancel, and it is listed at Grade II*.[[cite:f6a-cadw-mallwyd]]",
    "His timber tower still bears its Latin dedication, SOLI DEO SACRUM ANNI CHRISTI MDCXL, sacred to God alone in the year of Christ 1640, and the oldest of its three bells was cast in 1642. The roof of the chancel, of his time, is carved with a unicorn and a lion, and in the porch hang the bones of a mammoth, found in the ground between the church and the river.[[cite:g5c7-cadw-mallwyd]] Cadw lists the church partly for its long bond with one of the greatest Welsh scholars of the seventeenth century, who did good works all through the parish.[[cite:g5c7-cadw-mallwyd]]",
    "The saint of the parish belonged to the great age of the saints of Wales. Tydecho, Cadw records, was a Breton related to the early Welsh kings, who trained at Llanilltud Fawr, the oldest centre of learning in Britain.[[cite:g5c7-cadw-mallwyd]] The Lives of the British Saints make him a son of Amwn Ddu, brother to Samson and cousin to Cadfan, with whom he is said to have gone to Bardsey, and the fifteenth-century poet Dafydd Llwyd of Mathafarn sang of him as the guardian of Mawddwy. The parish story says Mallwyd church was built in the vale after warnings from heaven, in place of Llandybo on the mountain.[[cite:sp-tydecho-lbs]]",
    "Tydecho himself is remembered all over Mawddwy, in the churches of Llanymawddwy, Mallwyd, Garthbeibio and Cemmaes, and Mallwyd kept his feast on Easter Monday, though most Welsh calendars give his day as 17 December. Dafydd Llwyd’s poem tells how Maelgwn Gwynedd seized the saint’s oxen and stuck fast to a blue stone until he asked pardon; then he gave the oxen back and granted Tydecho’s land sanctuary for ‘a hundred ages’, for man and beast alike.[[cite:sp-tydecho-lbs]] Later rectors kept the church that Davies had left: a gallery was put into the nave in 1764, and bells of 1685 and 1738 joined his bell of 1642.[[cite:g5c7-cadw-mallwyd]]",
    "## His Last Years",
    "He died on 15 May 1644, at Harlech according to William Maurice of Cefn-y-braich, and on 19 May he was buried at Mallwyd, beside the church he had made new, in the parish where his dictionary was made.[[cite:pt-jdm-dwb,f6a-dwb-jdavies]] His will has been kept to this day.[[cite:g5c7-dwb-jdavies]] The bond between Mallwyd and the Welsh books of 1630 outlived him: in 1664 Rowland Vaughan’s son Edward became rector of Mallwyd, in Davies’s old parish.[[cite:g5c7-dwb-rvaughancg]]",
    "Some of his work came out only after his death: his Articulau in 1664, and his Flores Poetarum Britannicorum, the flowers of the British poets, in 1710.[[cite:pt-jdm-dwb]] Inside the church a white marble memorial honours him as an ‘able exponent of the language and antiquities of Britain, laying open its annals’.[[cite:g5c7-cadw-mallwyd]]",
    "## An Imperishable Work",
    "The dictionary went on working long after its maker was gone. In 1753 Thomas Richards of Coychurch published his Welsh–English dictionary, the Antiquae Linguae Britannicae Thesaurus, which set out to put Davies’s grammar of 1621 and his Welsh–Latin dictionary of 1632 into English, adding words from Edward Lhuyd, from the Laws of Hywel Dda and from the speech of Glamorgan. It went into a second edition in 1759.[[cite:g5c7-dwb-trichards]] Through Richards, the words that Davies gathered at Mallwyd reached a new century of readers.",
    "When George Borrow walked through Mawddwy on 31 October 1854, he stopped at Mallwyd church. Its pulpit, he wrote, was ‘illustrious from having for many years been occupied by one of the very celebrated men of Wales, namely Doctor John Davies, author of the great Welsh and Latin dictionary, an imperishable work’. He saw the great yew in the churchyard and the Aran mountains rising beyond the Dyfi.[[cite:g5c7-borrow-mallwyd]] In 2004 the scholar Ceri Davies told his whole story in a book of its own, Dr John Davies of Mallwyd: Welsh Renaissance Scholar.[[cite:g5c7-dwb-jdavies]] Nearly four hundred years after the dictionary was printed, the study of Cymraeg still rests on the firm foundation that the weaver’s son of Llanferres laid in his quiet parish.[[cite:pt-jdm-dwb]]",
], cy=[
    "Yn 1632 cyhoeddodd Dr John Davies, Mallwyd, ei eiriadur mawr, Cymraeg–Lladin a Lladin–Cymraeg, y Dictionarium Duplex. Coronodd waith un o ysgolheigion mwyaf Cymru.[[cite:pt-jdm-dwb,g27-gtj-rudimenta]]",
    "|| Cyhoeddwyd | 1632",
    "|| Awdur | John Davies, rheithor Mallwyd",
    "|| Ysgrifennodd hefyd | Ramadeg Cymraeg mewn Lladin, 1621",
    "## Cyn y Geiriadur",
    "Pan aned John Davies, roedd y llyfr printiedig Cymraeg yn ifanc o hyd. Roedd A Dictionary in Englyshe and Welshe William Salesbury, a luniwyd yn 1547 i helpu ei gyd-wladwyr i ddysgu Saesneg, ymhlith y llyfrau cyntaf un i’w hargraffu yn Gymraeg, a thua’r un pryd casglodd Salesbury hen ddiarhebion y genedl yn Oll Synnwyr pen Kembero ygyd. Yn 1567 daeth y Testament Newydd Cymraeg, y rhan fwyaf ohono’n gyfieithiad Salesbury ei hun, a gyhoeddwyd gyda’r Llyfr Gweddi Gyffredin Cymraeg.[[cite:g5c7-dwb-salesbury]]",
    "Yna, yn 1588, daeth Beibl cyfan William Morgan yn Gymraeg o’r wasg yn Llundain, rhwng Medi ac 20 Tachwedd, a’i Salmau wedi’u hargraffu ar wahân yr un flwyddyn. Mae ei waith, yng ngeiriau’r Bywgraffiadur, yn wir ddechrau llenyddiaeth y Gymru fodern, a rhoddodd i’r iaith ystod a rhyddid newydd.[[cite:g5c7-dwb-wmorgan]] Byddai’r bachgen o Lanferres yn tyfu i orffen yr hyn a ddechreuodd y gwŷr hyn.",
    "## Mab y Gwehydd",
    "Ganed John Davies tua 1567 ym mhlwyf Llanferres yn Sir Ddinbych, yn fab i David ap John ap Rees, gwehydd yn ôl y sôn, ac i Elizabeth, merch Lewis ap David Lloyd. Roedd ganddo dair chwaer, Jane, Catherine a Gwen.[[cite:pt-jdm-dwb,g5c7-dwb-jdavies]] Dywedir iddo dreulio pedair blynedd yng Ngholeg Iesu, Rhydychen, coleg y Cymry, a graddiodd ar 16 Mawrth 1594.[[cite:pt-jdm-dwb,g5c7-dwb-jdavies]]",
    "## Wrth Draed Morgan",
    "Roedd cysylltiad agos rhwng Davies a’r Esgob William Morgan. Mae llythyr o’i eiddo’n sôn am gyfnod pan fu’n byw ger Llandaf, efallai o 1595 hyd 1601, y blynyddoedd pan oedd Morgan yn esgob yno, cyn i Morgan symud i Lanelwy yn 1601. Roedd Morgan wedi’i gysegru’n esgob Llandaf ar 30 Mehefin 1595, felly yn y blynyddoedd hynny bu’r gŵr gradd ifanc yn byw yn ymyl y cyfieithydd ei hun.[[cite:g5c7-dwb-jdavies,g5c7-dwb-wmorgan]]",
    "!! person-william-morgan",
    "Yn y rhagymadrodd i’w ramadeg yn 1621 galwodd Davies ei hun yn gynorthwyydd annheilwng i gyfieithwyr y Beibl i’r Gymraeg, William Morgan a Richard Parry.[[cite:pt-jdm-dwb]] Roedd wedi helpu’r Esgob Morgan gyda Llyfr Gweddi Gyffredin Cymraeg 1599.[[cite:g27-gtj-rudimenta]] Yn y rhagair i’w eiriadur anrhydeddodd Morgan fel y Gamaliel y’i magwyd wrth ei draed.[[cite:pt-jdm-dwb]] Bu farw Morgan ar 10 Medi 1604.[[cite:g5c7-dwb-wmorgan]]",
    "## Rheithor Mallwyd",
    "Yr un flwyddyn, 1604, daeth Davies yn rheithor Mallwyd ym Meirionnydd, ac yno yr arhosodd hyd ei farw, ddeugain mlynedd yn ddiweddarach, gan anaml adael y lle.[[cite:pt-jdm-dwb]] Daeth yn faglor mewn diwinyddiaeth yng Ngholeg Lincoln, Rhydychen, yn 1608, ac yn ddoethur yn 1616. Daliai Lan-ym-Mawddwy o 1614 yn ogystal â Mallwyd, ac yn 1617 fe’i gwnaed yn brebendari yn Llanelwy.[[cite:pt-jdm-dwb]] Tua 1614 cafodd hefyd fywoliaeth Darowen, a ildiodd yn 1621 am un Llanfor, ger y Bala.[[cite:g5c7-dwb-jdavies]]",
    "!! mallwyd",
    "Tua 1609 priododd Jane Price o Lwyn Ynn, ym mhlwyf Llanfair Dyffryn Clwyd, wyres i’r barwn Lewis Owen o Ddolgellau a chwaer i wraig yr Esgob Richard Parry.[[cite:pt-jdm-dwb,f6a-dwb-jdavies]] Felly roedd ysgolhaig Mallwyd ynghlwm drwy briodas wrth yr esgob y byddai’n helpu i lunio’i Feibl cyn hir.",
    "Nid wrth ei ddesg yn unig y gweithiai. Codwyd pont bynfeirch Pont Minllyn, sy’n croesi’r Ddyfi mewn dau fwa carreg ar biler yng nghanol yr afon ger Dinas Mawddwy, ar ei draul ei hun, un o lawer o welliannau a wnaeth yn yr ardal. Collwyd ei rhan uchaf ac mae glaswellt drosti, ond mae’r bwâu yn sefyll o hyd, ac mae Cadw yn ei chyfrif yn bont ffordd bwysig a chynnar a godwyd gan yr ysgolhaig enwog; mae’n rhestredig ac yn heneb gofrestredig.[[cite:g5c7-cadw-minllyn]]",
    "## Beibl 1620 a Gramadeg 1621",
    "Credir mai ef oedd prif olygydd Beibl Cymraeg diwygiedig 1620, a elwir yn aml yn Feibl Richard Parry, ac ef oedd yn bennaf gyfrifol amdano ac am Lyfr Gweddi Gyffredin 1621, a fu mor boblogaidd. Rhoddir iddo bellach lawer o’r clod am iaith wastad ac unffurf y Beibl hwnnw.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb,g5c7-dwb-jdavies]]",
    "Roedd Richard Parry, a aned yn 1560, yn fab i John ap Harri o Bwllhalog ym mhlwyf Cwm, wedi bod yn feistr ysgol rydd Rhuthun ac yn ddeon Bangor, ac ar 30 Rhagfyr 1604 fe’i cysegrwyd yn esgob Llanelwy, yr un flwyddyn ag y daeth Davies i Fallwyd. Tua 1598 roedd wedi priodi Gwen ferch John ap Rhys Wyn, chwaer gwraig Davies. Mae enw Parry ar Feibl 1620 a Llyfr Gweddi 1621, ond dywed y Bywgraffiadur mai ei frawd-yng-nghyfraith, Dr John Davies, Mallwyd, a wnaeth y rhan fwyaf o’r gwaith. Bu farw Parry yn Nyserth ar 26 Medi 1623, gan adael pensiwn yng Ngholeg Iesu i ysgolor tlawd o Ruthun.[[cite:g5c7-dwb-rparry]]",
    "Yn 1621 cyhoeddodd ramadeg o’r Gymraeg wedi’i ysgrifennu mewn Lladin, Antiquae linguae Britannicae, yr hen iaith Frythoneg.[[cite:pt-jdm-dwb,g27-gtj-rudimenta,k6-parry-dwb]] Mae ei ramadeg yn seiliedig ar astudiaeth fanwl o’r llawysgrifau ac o’r beirdd Cymraeg.[[cite:pt-jdm-dwb]] Mae un copi ohono, yn y Llyfrgell Gymraeg ym Mangor, yn cynnwys englyn yn Lladin a ysgrifennwyd ynddo yn 1738 gan y bardd o Fôn Goronwy Owen.[[cite:g27-gtj-rudimenta]] Roedd Goronwy, a aned ar Ddydd Calan 1723, yn Ysgol Friars ym Mangor er 1737, felly fe’i hysgrifennodd yn fachgen pymtheg oed, ac yntau eisoes yn ysgolhaig clasurol gwych. Aeth ymlaen i Goleg Iesu, i’r cywyddau mawr a wnaeth ei enw, ac yn y diwedd i Virginia, lle bu farw yn 1769.[[cite:g5c7-dwb-goronwy]]",
    "## Thomas Wiliems o Drefriw",
    "Roedd y geiriadur a ddilynodd yn gorffwys yn rhannol ar waith ysgolhaig arall. Roedd Thomas Wiliems o Drefriw, offeiriad, copïwr a meddyg, wedi llunio geiriadur Lladin–Cymraeg mawr, y Thesaurus Linguae Latinae et Cambrobrytannicae, wedi’i seilio’n bennaf ar eiriadur Lladin–Saesneg Thomas Thomas.[[cite:wd-dwb-wiliems]] I bob gair Lladin rhoddai sawl gair Cymraeg, gyda dyfyniadau o’r llawysgrifau a ddarllenasai, ac yn 1620 ysgrifennodd fod casglu’r deunydd wedi cymryd hanner can mlynedd iddo a’r ysgrifennu bedair.[[cite:wd-dwb-wiliems]]",
    "Ganed Wiliems yn 1545 neu 1546 yn Arllechwedd Isaf, yn fab i Wiliam ap Thomas ap Gronwy; roedd ei fam Catherine yn ferch i Feredydd Wynn o Wydir. Wedi’i addysgu yng Ngwydir mae’n debyg cyn mynd i Rydychen, roedd yn gurad Trefriw erbyn 1573 ac yn feddyg i’w berthynas Syr John Wynn o Wydir, a galwodd Davies ei hun ef yn feddyg o fri. Copïodd Gyfreithiau Cymru a chasgliad o ddiarhebion Cymraeg â’i law ei hun.[[cite:g5c7-dwb-twiliems]]",
    "Llanwai dair cyfrol bedwarplyg glòs, sef Peniarth MS 228 heddiw. Cytunodd Syr John Wynn o Wydir i’w weld yn cael ei argraffu, ond bu farw Wiliems, yn 1622 mae’n debyg, ac aeth ei lawysgrifau i Wynn.[[cite:wd-dwb-wiliems]] Felly John Davies, ar gais Syr John Wynn, a ddaeth â’r gwaith i’r wasg, gan ei dalfyrru yn hanner Lladin–Cymraeg ei lyfr ei hun, tra arhosodd y gwaith mwy mewn llawysgrif.[[cite:wd-dwb-wiliems,f6a-dwb-jdavies,g5c7-dwb-twiliems]]",
    "## Deugain Mlynedd o Waith",
    "Ei waith ei hun oedd hanner Cymraeg–Lladin y geiriadur, a ddechreuwyd yn 1593, pan oedd yn ŵr ifanc yn Rhydychen o hyd. Am bron i ddeugain mlynedd casglodd ei eiriau o’r beirdd a’r hen lyfrau.[[cite:pt-jdm-dwb]] Gwnaeth hynny mewn plwyf gwledig tawel: pentref bach yw Mallwyd lle mae’r Ddyfi’n rhedeg islaw mynyddoedd yr Aran, a’r rheithordy dafliad carreg o’r eglwys ac ywen fawr yn y fynwent.[[cite:g5c7-borrow-mallwyd]] Erys nifer o’r llawysgrifau a gopïodd Davies, neu a gopïwyd ar ei ran.[[cite:pt-jdm-dwb]]",
    "## Masnachwyr Llundain",
    "Roedd llyfr o’r maint hwnnw’n costio’n ddrud i’w argraffu, ac o Lundain y daeth yr arian. Roedd Rowland Heylin, o deulu Heylin Pentreheilyn ym Mhowys, wedi’i brentisio i fasnachwr yn Llundain yn 1567, daeth yn rhydd o Gwmni’r Haearnwerthwyr yn 1584, bu ddwywaith yn feistr arno, ac yn 1624 fe’i dewiswyd yn henadur ac yn siryf y ddinas.[[cite:f6a-dwb-heylin]] Gyda Syr Thomas Myddelton defnyddiodd ei gyfoeth i dalu am lyfrau Cymraeg, a ddaeth o weisg Llundain yn niferus rhwng 1630 a 1632, a’r ddau ohonynt a dalodd am argraffu’r geiriadur.[[cite:f6a-dwb-heylin,k6-heylyn-dwb]]",
    "Yn eu plith roedd geiriadur Davies, cyfieithiad Cymraeg Rowland Vaughan o The Practice of Piety, a Beibl Cymraeg pedwarplyg 1630, wedi’i rwymo gyda’r Llyfr Gweddi a salmau Edmwnd Prys.[[cite:f6a-dwb-heylin]] Bu farw Heylin yn 1631, cyn i’r geiriadur ymddangos. Cofiai ei oes ei hun amdano fel ‘gŵr o ddaioni neilltuol’, ac mae ei bortread yn dal i hongian yn Neuadd yr Haearnwerthwyr.[[cite:f6a-dwb-heylin]]",
    "Cymydog i Davies o Feirionnydd oedd cyfieithydd y Practice of Piety Cymraeg hwnnw. Galwodd Rowland Vaughan o Gaer-gai, a aned tua 1590, mab hynaf John Vaughan ac Ellen Nanney o Nannau, ei lyfr yn Yr Ymarfer o Dduwioldeb, a chanmolodd y bardd Gruffydd Phylip ef mewn chwe englyn a argraffwyd ar ei ddechrau. Daliodd i gyfieithu llyfrau crefyddol am ddeng mlynedd ar hugain, a’r olaf ohonynt yn 1660.[[cite:g5c7-dwb-rvaughancg]]",
    "## Llyfr 1632",
    "Treuliodd Davies bron flwyddyn yn Llundain tra oedd y llyfr yn y wasg.[[cite:pt-jdm-dwb]] Daeth allan yn 1632 dan deitl balch: Antiquae Linguae Britannicae et Linguae Latinae Dictionarium Duplex, geiriadur dwbl yr hen iaith Frythoneg a’r Lladin.[[cite:f6a-dwb-jdavies]] Coronodd ei holl waith. Gosododd ei ramadeg a’i eiriadur gyda’i gilydd sylfaen gadarn i astudio’r iaith Gymraeg.[[cite:pt-jdm-dwb]]",
    "Yr un flwyddyn, 1632, cyhoeddodd ei gyfieithiad Cymraeg Llyfr y Resolusion, ac yn 1633 golygodd Y Llyfr Plygain a’r Catechisme.[[cite:pt-jdm-dwb]]",
    "## Yr Eglwys ym Mallwyd",
    "Tra oedd y llyfr yn mynd drwy’r wasg yn Llundain, roedd ei blwyf yn aros amdano ym Mallwyd. Mae’r eglwys wedi’i chysegru i Sant Tydecho, a newidiodd ac adferodd Davies, rheithor o 1604 hyd 1644, hi â’r hyn a eilw’r cofnod yn ‘law garedig a dylanwadol’, gan ychwanegu’r porth gogleddol a’r tŵr.[[cite:f6a-cadw-mallwyd]] Mae’r porth yn dal i ddwyn ei ddyddiad, 1641, a’r llythrennau G H. Codwyd yr eglwys o rwbel llechfaen lleol, gyda chorff llydan a changell gulach, ac mae’n rhestredig Gradd II*.[[cite:f6a-cadw-mallwyd]]",
    "Mae ei dŵr pren yn dal i ddwyn ei gysegriad Lladin, SOLI DEO SACRUM ANNI CHRISTI MDCXL, cysegredig i Dduw yn unig ym mlwyddyn Crist 1640, a bwriwyd yr hynaf o’i dair cloch yn 1642. Mae to’r gangell, o’i gyfnod ef, wedi’i gerfio ag uncorn a llew, ac yn y porth crog esgyrn mamoth, a gafwyd yn y ddaear rhwng yr eglwys a’r afon.[[cite:g5c7-cadw-mallwyd]] Mae Cadw yn rhestru’r eglwys yn rhannol am ei chwlwm hir ag un o ysgolheigion Cymreig mwyaf yr ail ganrif ar bymtheg, a wnaeth weithiau da drwy’r plwyf i gyd.[[cite:g5c7-cadw-mallwyd]]",
    "Perthynai sant y plwyf i oes fawr saint Cymru. Roedd Tydecho, yn ôl cofnod Cadw, yn Llydäwr a oedd yn perthyn i frenhinoedd cynnar Cymru, ac a hyfforddwyd yn Llanilltud Fawr, canolfan ddysg hynaf Prydain.[[cite:g5c7-cadw-mallwyd]] Mae Lives of the British Saints yn ei wneud yn fab i Amwn Ddu, yn frawd i Samson ac yn gefnder i Gadfan, yr aeth gydag ef i Enlli yn ôl y sôn, a chanodd y bardd o’r bymthegfed ganrif Dafydd Llwyd o Fathafarn iddo fel gwarchodwr Mawddwy. Yn ôl stori’r plwyf codwyd eglwys Mallwyd yn y dyffryn wedi rhybuddion o’r nef, yn lle Llandybo ar y mynydd.[[cite:sp-tydecho-lbs]]",
    "Cofir Tydecho ei hun drwy Fawddwy i gyd, yn eglwysi Llanymawddwy, Mallwyd, Garthbeibio a Chemaes, a chadwai Mallwyd ei ŵyl ar Ddydd Llun y Pasg, er bod y rhan fwyaf o galendrau Cymru’n rhoi ei ddydd ar 17 Rhagfyr. Mae cerdd Dafydd Llwyd yn adrodd sut y cipiodd Maelgwn Gwynedd ychen y sant a glynu wrth garreg las nes iddo ofyn maddeuant; yna rhoddodd yr ychen yn ôl a rhoi nawdd i dir Tydecho am gan oes, i ddyn ac anifail fel ei gilydd.[[cite:sp-tydecho-lbs]] Cadwodd rheithoriaid diweddarach yr eglwys a adawodd Davies: gosodwyd oriel yn y corff yn 1764, ac ymunodd clychau 1685 a 1738 â’i gloch ef o 1642.[[cite:g5c7-cadw-mallwyd]]",
    "## Ei Flynyddoedd Olaf",
    "Bu farw ar 15 Mai 1644, yn Harlech yn ôl William Maurice o Gefn-y-braich, ac ar 19 Mai fe’i claddwyd ym Mallwyd, wrth yr eglwys a adnewyddodd, yn y plwyf lle lluniwyd ei eiriadur.[[cite:pt-jdm-dwb,f6a-dwb-jdavies]] Mae ei ewyllys wedi’i chadw hyd heddiw.[[cite:g5c7-dwb-jdavies]] Goroesodd y cwlwm rhwng Mallwyd a llyfrau Cymraeg 1630 ef: yn 1664 daeth Edward, mab Rowland Vaughan, yn rheithor Mallwyd, yn hen blwyf Davies.[[cite:g5c7-dwb-rvaughancg]]",
    "Daeth peth o’i waith allan ar ôl ei farw yn unig: ei Articulau yn 1664, a’i Flores Poetarum Britannicorum, blodau beirdd y Brythoniaid, yn 1710.[[cite:pt-jdm-dwb]] Yn yr eglwys mae cofeb farmor wen yn ei anrhydeddu fel ‘able exponent of the language and antiquities of Britain, laying open its annals’.[[cite:g5c7-cadw-mallwyd]]",
    "## Gwaith Anfarwol",
    "Daliodd y geiriadur i weithio ymhell wedi marw’i awdur. Yn 1753 cyhoeddodd Thomas Richards o Langrallo ei eiriadur Cymraeg–Saesneg, yr Antiquae Linguae Britannicae Thesaurus, a fwriadai droi gramadeg Davies (1621) a’i eiriadur Cymraeg–Lladin (1632) i’r Saesneg, gan ychwanegu geiriau o waith Edward Lhuyd, o Gyfreithiau Hywel Dda ac o lafar Morgannwg. Cafwyd ail argraffiad yn 1759.[[cite:g5c7-dwb-trichards]] Drwy Richards, cyrhaeddodd y geiriau a gasglodd Davies ym Mallwyd ganrif newydd o ddarllenwyr.",
    "Pan gerddodd George Borrow drwy Fawddwy ar 31 Hydref 1854, arhosodd wrth eglwys Mallwyd. Roedd ei phulpud, ysgrifennodd, yn enwog am i un o enwogion mawr Cymru ei lenwi am flynyddoedd lawer, sef Doctor John Davies, awdur y geiriadur mawr Cymraeg a Lladin, gwaith anfarwol. Gwelodd yr ywen fawr yn y fynwent a mynyddoedd yr Aran yn codi y tu hwnt i’r Ddyfi.[[cite:g5c7-borrow-mallwyd]] Yn 2004 adroddodd yr ysgolhaig Ceri Davies ei hanes cyfan mewn llyfr iddo’i hun, Dr John Davies of Mallwyd: Welsh Renaissance Scholar.[[cite:g5c7-dwb-jdavies]] Bron bedwar can mlynedd wedi argraffu’r geiriadur, mae astudio’r Gymraeg yn dal i orffwys ar y sylfaen gadarn a osododd mab y gwehydd o Lanferres yn ei blwyf tawel.[[cite:pt-jdm-dwb]]",
])

WOVEN["event:National Library and Museum"] = dict(en=[
    "On 19 March 1907 royal charters founded the National Library of Wales at Aberystwyth and the National Museum of Wales in Cardiff.[[cite:g33-nlw-about]]",
    "|| Charters | 19 March 1907",
    "|| Library | Aberystwyth, foundation stones 1911",
    "|| Museum | Cathays Park, Cardiff, foundation stone 26 June 1912",
    "|| Museums | Seven national museums across Wales",
    "## Treasures Leaving Wales",
    "The idea was old. Through the eighteenth and nineteenth centuries Wales had watched its precious books and pictures being sold to collectors and museums beyond its borders, and in the late nineteenth century it was decided that Wales should have a national library and a national museum of its own.[[cite:g22-walescom-nlw]]",
    "Some great collections had stayed safe in Welsh hands. In the seventeenth century the antiquary Robert Vaughan gathered at Hengwrt, in Merioneth, what has been called the finest collection of Welsh manuscripts ever made by one man. It stayed at Hengwrt until 1859, when it passed by will to W. W. E. Wynne of Peniarth, and so the Hengwrt and Peniarth manuscripts came together in one great library. Vaughan, who died on 16 May 1667, had even listed his treasures himself, and his own catalogue of them is now in the National Library as NLW MS 9095B.[[cite:g5c7-dwb-rvaughan]]",
    "A serious campaign for a national library had begun as far back as 1873, when a committee started collecting Welsh material at the University College in Aberystwyth.[[cite:g33-nlw-about]]",
    "## Sir John Williams of Gwynfe",
    "The campaign’s greatest friend was Sir John Williams. He was born on 6 November 1840 at Gwynfe in Carmarthenshire, the son of a Congregational minister and farmer, and trained in medicine at Swansea, Glasgow and University College Hospital in London. While he practised at Swansea he began the remarkable library of Welsh books, manuscripts and prints that would one day be the heart of the National Library.[[cite:pi-sjw-dwb]] From 1886 he was a physician to the royal family, and he became a baronet in 1894. He married Mary Hughes of Ynystawe in 1872, and his gifts went far beyond medicine: during the Boer War he led the movement for a Welsh hospital in South Africa, and he was a pioneer of the national campaign in Wales against tuberculosis. He was made KCVO in 1902 and GCVO in 1911, and Glasgow, Aberdeen, Edinburgh and the University of Wales all gave him honorary degrees.[[cite:pi-sjw-dwb]]",
    "Sir John Williams had bought the right to the great Peniarth collection of manuscripts in 1898, meaning to give it to a National Library if the Library came to Aberystwyth.[[cite:pi-sjw-dwb]] That promise was one of the things that decided where the Library would stand.[[cite:g5c7-dwb-rvaughan]] In 1903 he came home to Plas Llanstephan to be closer to the Welsh cultural movements he loved, and he worked hard for the cause, speaking at meetings and writing to the press.[[cite:pi-sjw-dwb]]",
    "## The Campaign in Parliament",
    "In Parliament the cause had a champion of its own. John Herbert Lewis, born at Mostyn Quay in Flintshire on 27 December 1858, first chairman of Flintshire County Council and a member of Parliament from 1892, pressed for Wales to have its share of the grants that Parliament gave to the museums of other parts of these islands. His work helped to win public money for a national museum and a national library for Wales. He had already helped to found the intermediate schools of Wales, and in Parliament he stood beside his close friends David Lloyd George and Thomas E. Ellis. He became a Liberal whip in 1905, and later served in government at the Local Government Board and the Board of Education.[[cite:g5c7-dwb-hlewis]]",
    "In 1905 the government promised the money, and a committee of the Privy Council chose the sites.[[cite:g33-nlw-about]] Cardiff and Aberystwyth fought hard for them. Aberystwyth won the library after a hard contest, partly because a collection was already waiting at its university college, and partly because a local landowner offered the ground, and the museum went to Cardiff.[[cite:g22-walescom-nlw]] The library was paid for in part by ordinary people: more than 100,000 Welsh men and women gave to it.[[cite:g22-walescom-nlw]]",
    "## Two Charters",
    "Both were founded by royal charter on the same day, 19 March 1907; the Library’s charter of incorporation was granted by Edward VII.[[cite:g33-nlw-about,g22-walescom-nlw,g33-gazette-1955]] Sir John Williams was named the first president of the Library. John Ballinger, born at Pontnewynydd in 1860, who as chief librarian of Cardiff from 1884 had made it one of the best public libraries in England and Wales, was appointed the first librarian in 1908, and it flourished greatly under his care.[[cite:pi-sjw-dwb,g22-dwb-ballinger]] Ballinger had started at fifteen as an assistant at Cardiff Public Library and served as librarian of Doncaster before he came home to Cardiff in 1884. There, with James Ifano Jones, he published a catalogue of the library’s Welsh books in 1898, and he went on to write about Vicar Prichard, the Trefeca press and, in 1906, The Bible in Wales.[[cite:g5c7-dwb-ballinger]]",
    "The Library was to open on 1 January 1909, and in that month Sir John Williams handed over the Peniarth manuscripts, his Llanstephan manuscripts and most of his books. He moved to Aberystwyth himself that year.[[cite:g22-dwb-ballinger,pi-sjw-dwb]] Herbert Lewis became the Library’s charter vice-president in 1909, and he worked to have it named in the Copyright Act of 1911. As the legal deposit library of Wales it may claim a copy of any book, map, magazine or newspaper published in Britain and Ireland.[[cite:g5c7-dwb-hlewis,g22-walescom-nlw]]",
    "## The Library on Penglais",
    "King George V and Queen Mary laid the foundation stones of Sidney Kyffin Greenslade’s building on Penglais Hill in 1911.[[cite:g33-gazette-1955,g33-nlw-about,g22-walescom-nlw]] Greenslade was assisted by Reginald Blomfield, and the building rose in stages under Adams, Holden and Pearson; its west and south fronts are faced with Portland stone and Cornish granite.[[cite:g22-coflein-nlw]] The first reading rooms opened in 1916, the central block was opened by George VI in 1937, and the last part of the original design was finished in 1955.[[cite:g22-coflein-nlw,g22-walescom-nlw,g33-gazette-1955]]",
    "!! place-library",
    "Its treasures include the Black Book of Carmarthen, the Book of Taliesin and the White Book of Rhydderch.[[cite:nlw-black,nlw-taliesin,nlw-white]] Today it holds more than six million books.[[cite:g22-walescom-nlw]]",
    "## The Museum in Cathays Park",
    "The museum’s building rose in Cardiff at the same time. King George V laid the foundation stone in Cathays Park on 26 June 1912. Its architects, Smith and Brewer, echoed the dome of City Hall beside it.[[cite:g22-mw-opening,g22-cadw-cityhall,g08-museum-1922]] The war halted the work, but on 28 October 1922 the western part of the Main Hall opened to the public, with Rodin’s The Kiss and Goscombe John’s St John the Baptist among its sculptures.[[cite:g22-mw-opening,g08-museum-1922]]",
    "!! museum",
    "There was no grand ceremony. The hoardings came down four days before, and the governors looked round the day before the doors opened. Visitors found the rocks and minerals of Wales in the Glanely Gallery, a gallery of animals across the hall, and upstairs the watercolours of the Pyke Thompson Gallery and the Welsh china given in 1918 by Wilfred de Winton, with oil paintings from the Menelaus Bequest beyond. The first guidebook followed a year later.[[cite:g5c7-mw-1922]]",
    "## Between the Wars",
    "In the mid-1920s the museum opened its ‘Welsh Bygones’ galleries, with a Welsh farmhouse kitchen and bedroom, and from them grew the collections of St Fagans.[[cite:g22-mw-opening,g22-mw-sfroots,g5c7-mw-1922]] The archaeologist Sir Cyril Fox became Director in 1926.[[cite:g31-nmw-fox]] Fox, born in 1882, had come to the museum in 1922 as Keeper of Archaeology in succession to Mortimer Wheeler, and he followed Wheeler again as Director. He surveyed Offa’s Dyke, wrote The Personality of Britain in 1932, published the great find of the early Iron Age from Anglesey in 1946, and with Lord Raglan described the old houses of Monmouthshire. He was knighted in 1935.[[cite:g5c7-dwb-fox]]",
    "That same year the Library lost its first friend. When Sir John Williams died on 24 May 1926 he left the Library a very large sum of money and the rest of his books.[[cite:pi-sjw-dwb]] Herbert Lewis followed him as president in 1926, though an accident at Aberystwyth the year before had ended his public work; he died at Penucha, Caerwys, on 10 November 1933. He had been made a freeman of Aberystwyth, and in 1927 the Honourable Society of Cymmrodorion gave him its gold medal.[[cite:g5c7-dwb-hlewis]] Sir John Williams had become president of the college at Aberystwyth too, in 1913, so that both the town’s great institutions had known his care.[[cite:pi-sjw-dwb]] John Ballinger retired in 1930, the year he was knighted.[[cite:g22-dwb-ballinger]] He had been president of the Library Association in 1922, the Cymmrodorion gave him their medal in 1932, and he died at Hawarden on 8 January 1933.[[cite:g5c7-dwb-ballinger]]",
    "## Treasures in the Tunnel",
    "In the Second World War Aberystwyth sheltered some of the greatest treasures of Britain from the bombing. A horseshoe-shaped tunnel was blasted into the rock on library land at Grogythan, off Llanbadarn Road. Sir Evan D. Jones first proposed it in 1937; work began in August 1938 and was finished on 30 October 1939, and its heaters and fans ran without a break until 23 May 1945.[[cite:g22-cambrian-tunnel]]",
    "Treasures came from the British Museum, the Ashmolean Museum and Corpus Christi College, Cambridge, among them drawings by Leonardo da Vinci, paintings by Michelangelo and an original Magna Carta of 1215.[[cite:g22-walescom-nlw]] Scott’s journals, the Codex Sinaiticus and letters signed by Drake, Nelson and Raleigh were probably kept there too, with material from ten institutions in all.[[cite:g22-cambrian-tunnel]]",
    "## From Welsh Bygones to St Fagans",
    "The museum found its own builders in the same spirit. In 1927 the young Iorwerth Peate, son and grandson of carpenters of Llanbryn-Mair, was appointed to catalogue the museum’s folk collections, and in 1929 he wrote the Guide to the Collection of Welsh Bygones.[[cite:pm-ipea-dwb]] Born on 27 February 1901 at Glan-llyn, Llanbryn-Mair, he had studied at Aberystwyth under H. J. Fleure and written his master’s thesis on the people of the Dyfi valley, their speech and their lore. In 1936 he became Keeper of the museum’s new Department of Folk Life, and his book The Welsh House, of 1940, broke new ground.[[cite:pm-ipea-dwb]] Sir Cyril Fox, Director from 1926 to 1948, encouraged him to plan a Welsh Folk Museum.[[cite:g31-nmw-fox]] Peate had dreamed of one since his Norwegian friend Alf Sommerfelt, who studied the spoken Cymraeg of Cyfeiliog in the 1920s, told him of the open-air museums of Scandinavia. He meant to do in Wales what had been done at Skansen, near Stockholm: to choose old buildings and raise them again, stone by stone.[[cite:pm-ipea-dwb]]",
    "That dream came true when St Fagans opened its gates on 1 July 1948, the first national open-air museum in the United Kingdom, on land the Earl of Plymouth gave to the nation. The first rebuilt building, the barn from Stryt Lydan, opened in 1951, and Kennixton farmhouse followed in 1955.[[cite:g08-museum-sfhistory]] Peate wanted it to be ‘a “Wales in miniature” where the visitor can wander … from the sixteenth century to the twentieth, from Anglesey to Monmouthshire’.[[cite:lh-countrylife]] On his own fieldwork for The Welsh House he had found the buildings he most wanted to save: Abernodwydd farmhouse from Montgomeryshire, Cilewent from Radnorshire, a longhouse first built in the late fifteenth century, and Llainfadyn, a quarryman’s cottage of 1762.[[cite:lh-countrylife]]",
    "Building after building came to the park. Esgair Moel woollen mill was raised again in 1951, Penrhiw Chapel opened in 1956 and Cilewent farmhouse in 1959. The Rhyd-y-car ironworkers’ cottages came from Merthyr Tydfil in 1987, Gwalia Stores opened in 1991 and Oakdale Workmen’s Institute in 1995, and in 2007 St Teilo’s church was unveiled as it would have looked before the Reformation.[[cite:g5c7-mw-sfhistory]] Peate led St Fagans until 1971, and when he died in 1982 his ashes were laid, as he had asked, at Capel Penrhiw, in the museum he had made. In 1956 he founded the journal Gwerin, and his Diwylliant Gwerin Cymru of 1942 is counted the high point of his writing. He was a poet too, with five books of verse from Y Cawg Aur in 1928 to Cerddi Diweddar in 1982, and he judged at the National Eisteddfod many times. In 1961 he became the first President of the Society for Folk Life Studies, and in 1978 the Cymmrodorion gave him their medal.[[cite:g5c7-mw-sfhistory,pm-ipea-dwb]] In 2019 St Fagans became the first museum in Wales to win the Art Fund’s Museum of the Year prize.[[cite:g76-guardian-gulbenkian]]",
    "## Seven Museums and a Library Still Gathering",
    "Today Amgueddfa Cymru is a family of seven national museums across Wales: National Museum Cardiff, St Fagans National Museum of History, the National Waterfront Museum, Big Pit National Coal Museum, the National Slate Museum, the National Wool Museum and the National Roman Legion Museum.[[cite:g5c7-mw-seven,g33-mw-museums]] St Fagans is the most popular heritage attraction in Wales, and entry to it is free.[[cite:g5c7-mw-sfhistory,g08-museum-stfagans]]",
    "Each of the family tells part of the story of Wales. The National Slate Museum stands at the foot of the old Dinorwig quarry, in workshops built in 1870, with the largest working waterwheel in Britain. The National Wool Museum fills the old Cambrian Mills at Dre-fach Felindre, where blankets are still woven on power looms. At Big Pit in Blaenavon, within the Blaenavon World Heritage Site, visitors go 300 feet underground with former miners as their guides, and the National Roman Legion Museum at Caerleon keeps what is called the oldest piece of writing in Wales, and the National Waterfront Museum in Swansea, which tells of industry and invention in Wales, won the first Museum of Sanctuary award in the United Kingdom for its welcome to refugees. St Fagans now has 50 historic buildings from every part of Wales in 100 acres of parkland, and some 700,000 people visit it each year, and all seven museums are free to enter.[[cite:g5c7-walescom-seven]]",
    "The work that began in 1907 still goes on, and treasures that once left Wales now come home. In 1923, 390,296 women of Wales signed a peace petition said to be seven miles long, which was carried to America in an oak chest. For a century it was kept at the Smithsonian in Washington, and in 2023 it came home to the National Library in Aberystwyth, where the names are being digitised.[[cite:ma-petition-nlw]]",
    "Entry to the Library is free to all.[[cite:g33-nlw-about]] Wales had once watched its books and pictures sold far beyond its borders. Since the two charters of 19 March 1907 it has had a home of its own for them, one on Penglais Hill and one in Cathays Park.",
], cy=[
    "Ar 19 Mawrth 1907 sefydlodd siarteri brenhinol Lyfrgell Genedlaethol Cymru yn Aberystwyth ac Amgueddfa Genedlaethol Cymru yng Nghaerdydd.[[cite:g33-nlw-about]]",
    "|| Siarteri | 19 Mawrth 1907",
    "|| Llyfrgell | Aberystwyth, cerrig sylfaen 1911",
    "|| Amgueddfa | Parc Cathays, Caerdydd, carreg sylfaen 26 Mehefin 1912",
    "|| Amgueddfeydd | Saith amgueddfa genedlaethol ledled Cymru",
    "## Trysorau’n Gadael Cymru",
    "Roedd y syniad yn hen. Drwy’r ddeunawfed a’r bedwaredd ganrif ar bymtheg gwyliodd Cymru ei llyfrau a’i lluniau gwerthfawr yn cael eu gwerthu i gasglwyr ac amgueddfeydd y tu hwnt i’w ffiniau, ac ar ddiwedd y bedwaredd ganrif ar bymtheg penderfynwyd y dylai Cymru gael llyfrgell genedlaethol ac amgueddfa genedlaethol ei hun.[[cite:g22-walescom-nlw]]",
    "Arhosodd rhai casgliadau mawr yn ddiogel mewn dwylo Cymreig. Yn yr ail ganrif ar bymtheg casglodd yr hynafiaethydd Robert Vaughan yn Hengwrt, Meirionnydd, yr hyn a alwyd y casgliad gorau o lawysgrifau Cymraeg a wnaed erioed gan un dyn. Arhosodd yn Hengwrt hyd 1859, pan aeth drwy ewyllys i W. W. E. Wynne o Beniarth, ac felly daeth llawysgrifau Hengwrt a Pheniarth ynghyd mewn un llyfrgell fawr. Roedd Vaughan, a fu farw ar 16 Mai 1667, wedi rhestru ei drysorau ei hun hyd yn oed, ac mae ei gatalog ohonynt yn awr yn y Llyfrgell Genedlaethol fel LlGC MS 9095B.[[cite:g5c7-dwb-rvaughan]]",
    "Roedd ymgyrch o ddifrif dros lyfrgell genedlaethol wedi dechrau mor bell yn ôl ag 1873, pan ddechreuodd pwyllgor gasglu deunydd Cymraeg yng Ngholeg y Brifysgol yn Aberystwyth.[[cite:g33-nlw-about]]",
    "## Syr John Williams o Wynfe",
    "Cyfaill pennaf yr ymgyrch oedd Syr John Williams. Fe’i ganed ar 6 Tachwedd 1840 yng Ngwynfe yn Sir Gaerfyrddin, yn fab i weinidog yr Annibynwyr a ffermwr, a hyfforddodd mewn meddygaeth yn Abertawe, Glasgow ac Ysbyty Coleg y Brifysgol yn Llundain. Tra oedd yn feddyg yn Abertawe dechreuodd y llyfrgell ryfeddol o lyfrau, llawysgrifau a phrintiau Cymreig a fyddai un dydd yn galon y Llyfrgell Genedlaethol.[[cite:pi-sjw-dwb]] O 1886 bu’n feddyg i’r teulu brenhinol, a daeth yn farwnig yn 1894. Priododd Mary Hughes o Ynystawe yn 1872, ac aeth ei roddion ymhell y tu hwnt i feddygaeth: yn ystod Rhyfel y Boer arweiniodd y mudiad dros ysbyty Cymreig yn Ne Affrica, a bu’n arloeswr yr ymgyrch genedlaethol yng Nghymru yn erbyn y diciâu. Fe’i gwnaed yn KCVO yn 1902 ac yn GCVO yn 1911, a rhoddodd Glasgow, Aberdeen, Caeredin a Phrifysgol Cymru i gyd raddau er anrhydedd iddo.[[cite:pi-sjw-dwb]]",
    "Roedd Syr John Williams wedi prynu’r hawl i gasgliad mawr llawysgrifau Peniarth yn 1898, gyda’r bwriad o’i roi i Lyfrgell Genedlaethol pe deuai’r Llyfrgell i Aberystwyth.[[cite:pi-sjw-dwb]] Roedd yr addewid hwnnw’n un o’r pethau a benderfynodd ble y safai’r Llyfrgell.[[cite:g5c7-dwb-rvaughan]] Yn 1903 daeth adref i Blas Llansteffan i fod yn nes at y mudiadau diwylliannol Cymreig a garai, a gweithiodd yn galed dros yr achos, gan siarad mewn cyfarfodydd ac ysgrifennu i’r wasg.[[cite:pi-sjw-dwb]]",
    "## Yr Ymgyrch yn y Senedd",
    "Yn y Senedd roedd gan yr achos ei bencampwr ei hun. Pwysodd John Herbert Lewis, a aned ar Gei Mostyn yn Sir y Fflint ar 27 Rhagfyr 1858, cadeirydd cyntaf Cyngor Sir y Fflint ac aelod seneddol o 1892, i Gymru gael ei chyfran o’r grantiau a roddai’r Senedd i amgueddfeydd rhannau eraill o’r ynysoedd hyn. Helpodd ei waith i ennill arian cyhoeddus i amgueddfa genedlaethol a llyfrgell genedlaethol i Gymru. Roedd eisoes wedi helpu i sefydlu ysgolion canolradd Cymru, ac yn y Senedd safai wrth ochr ei gyfeillion agos David Lloyd George a Thomas E. Ellis. Daeth yn chwip i’r Rhyddfrydwyr yn 1905, ac yn ddiweddarach gwasanaethodd yn y llywodraeth yn y Bwrdd Llywodraeth Leol a’r Bwrdd Addysg.[[cite:g5c7-dwb-hlewis]]",
    "Yn 1905 addawodd y llywodraeth yr arian, a dewisodd pwyllgor o’r Cyfrin Gyngor y safleoedd.[[cite:g33-nlw-about]] Ymladdodd Caerdydd ac Aberystwyth yn galed amdanynt. Enillodd Aberystwyth y llyfrgell wedi brwydr galed, yn rhannol am fod casgliad eisoes yn aros yn ei choleg prifysgol, ac yn rhannol am i dirfeddiannwr lleol gynnig y tir, ac aeth yr amgueddfa i Gaerdydd.[[cite:g22-walescom-nlw]] Talwyd am y llyfrgell yn rhannol gan bobl gyffredin: rhoddodd mwy na 100,000 o Gymry tuag ati.[[cite:g22-walescom-nlw]]",
    "## Dwy Siarter",
    "Sefydlwyd y ddwy drwy siarter frenhinol ar yr un diwrnod, 19 Mawrth 1907; Edward VII a roddodd siarter corffori’r Llyfrgell.[[cite:g33-nlw-about,g22-walescom-nlw,g33-gazette-1955]] Enwyd Syr John Williams yn llywydd cyntaf y Llyfrgell. Penodwyd John Ballinger, a aned ym Mhontnewynydd yn 1860, ac a wnaeth Gaerdydd, fel ei phrif lyfrgellydd o 1884, yn un o lyfrgelloedd cyhoeddus gorau Cymru a Lloegr, yn llyfrgellydd cyntaf yn 1908, a ffynnodd y Llyfrgell yn fawr dan ei ofal.[[cite:pi-sjw-dwb,g22-dwb-ballinger]] Roedd Ballinger wedi dechrau’n bymtheg oed yn gynorthwyydd yn Llyfrgell Gyhoeddus Caerdydd a bu’n llyfrgellydd Doncaster cyn dod adref i Gaerdydd yn 1884. Yno, gyda James Ifano Jones, cyhoeddodd gatalog o lyfrau Cymreig y llyfrgell yn 1898, ac aeth ymlaen i ysgrifennu am yr Hen Ficer, gwasg Trefeca ac, yn 1906, The Bible in Wales.[[cite:g5c7-dwb-ballinger]]",
    "Roedd y Llyfrgell i agor ar 1 Ionawr 1909, ac yn y mis hwnnw trosglwyddodd Syr John Williams lawysgrifau Peniarth, ei lawysgrifau Llansteffan a’r rhan fwyaf o’i lyfrau. Symudodd ef ei hun i Aberystwyth y flwyddyn honno.[[cite:g22-dwb-ballinger,pi-sjw-dwb]] Daeth Herbert Lewis yn is-lywydd siarter y Llyfrgell yn 1909, a gweithiodd i’w henwi yn Neddf Hawlfraint 1911. Fel llyfrgell adnau cyfreithiol Cymru gall hawlio copi o bob llyfr, map, cylchgrawn neu bapur newydd a gyhoeddir ym Mhrydain ac Iwerddon.[[cite:g5c7-dwb-hlewis,g22-walescom-nlw]]",
    "## Y Llyfrgell ar Benglais",
    "Gosododd y Brenin Siôr V a’r Frenhines Mary gerrig sylfaen adeilad Sidney Kyffin Greenslade ar Riw Penglais yn 1911.[[cite:g33-gazette-1955,g33-nlw-about,g22-walescom-nlw]] Cynorthwywyd Greenslade gan Reginald Blomfield, a chododd yr adeilad fesul cam dan Adams, Holden a Pearson; mae ei ffryntiau gorllewinol a deheuol wedi’u hwynebu â charreg Portland a gwenithfaen Cernyw.[[cite:g22-coflein-nlw]] Agorodd yr ystafelloedd darllen cyntaf yn 1916, agorwyd y bloc canol gan Siôr VI yn 1937, a gorffennwyd y rhan olaf o’r cynllun gwreiddiol yn 1955.[[cite:g22-coflein-nlw,g22-walescom-nlw,g33-gazette-1955]]",
    "!! place-library",
    "Ymhlith ei thrysorau mae Llyfr Du Caerfyrddin, Llyfr Taliesin a Llyfr Gwyn Rhydderch.[[cite:nlw-black,nlw-taliesin,nlw-white]] Heddiw mae ganddi fwy na chwe miliwn o lyfrau.[[cite:g22-walescom-nlw]]",
    "## Yr Amgueddfa ym Mharc Cathays",
    "Cododd adeilad yr amgueddfa yng Nghaerdydd yr un pryd. Gosododd y Brenin Siôr V y garreg sylfaen ym Mharc Cathays ar 26 Mehefin 1912. Adleisiodd ei phenseiri, Smith a Brewer, gromen Neuadd y Ddinas wrth ei hochr.[[cite:g22-mw-opening,g22-cadw-cityhall,g08-museum-1922]] Ataliodd y rhyfel y gwaith, ond ar 28 Hydref 1922 agorodd rhan orllewinol y Brif Neuadd i’r cyhoedd, gyda The Kiss gan Rodin a Sant Ioan Fedyddiwr gan Goscombe John ymhlith ei cherfluniau.[[cite:g22-mw-opening,g08-museum-1922]]",
    "!! museum",
    "Ni bu seremoni fawr. Daeth y byrddau i lawr bedwar diwrnod ynghynt, a bu’r llywodraethwyr yn edrych o gwmpas y diwrnod cyn agor y drysau. Cafodd yr ymwelwyr greigiau a mwynau Cymru yn Oriel Glanely, oriel o anifeiliaid ar draws y neuadd, ac i fyny’r grisiau ddyfrlliwiau Oriel Pyke Thompson a’r llestri Cymreig a roddodd Wilfred de Winton yn 1918, gyda phaentiadau olew Cymynrodd Menelaus y tu hwnt. Dilynodd y llawlyfr cyntaf flwyddyn yn ddiweddarach.[[cite:g5c7-mw-1922]]",
    "## Rhwng y Rhyfeloedd",
    "Yng nghanol y 1920au agorodd yr amgueddfa ei horielau ‘Welsh Bygones’, gyda chegin ac ystafell wely ffermdy Gymreig, ac ohonynt hwy y tyfodd casgliadau Sain Ffagan.[[cite:g22-mw-opening,g22-mw-sfroots,g5c7-mw-1922]] Daeth yr archaeolegydd Syr Cyril Fox yn Gyfarwyddwr yn 1926.[[cite:g31-nmw-fox]] Roedd Fox, a aned yn 1882, wedi dod i’r amgueddfa yn 1922 yn Geidwad Archaeoleg yn olynydd i Mortimer Wheeler, a dilynodd Wheeler eto fel Cyfarwyddwr. Arolygodd Glawdd Offa, ysgrifennodd The Personality of Britain yn 1932, cyhoeddodd y darganfyddiad mawr o Oes gynnar yr Haearn o Fôn yn 1946, a chyda’r Arglwydd Raglan disgrifiodd hen dai Sir Fynwy. Fe’i hurddwyd yn farchog yn 1935.[[cite:g5c7-dwb-fox]]",
    "Yr un flwyddyn collodd y Llyfrgell ei chyfaill cyntaf. Pan fu farw Syr John Williams ar 24 Mai 1926 gadawodd swm mawr iawn o arian i’r Llyfrgell a gweddill ei lyfrau.[[cite:pi-sjw-dwb]] Dilynodd Herbert Lewis ef yn llywydd yn 1926, er bod damwain yn Aberystwyth y flwyddyn cynt wedi dod â’i waith cyhoeddus i ben; bu farw ym Mhenucha, Caerwys, ar 10 Tachwedd 1933. Roedd wedi’i wneud yn rhyddfreiniwr Aberystwyth, ac yn 1927 rhoddodd Anrhydeddus Gymdeithas y Cymmrodorion ei medal aur iddo.[[cite:g5c7-dwb-hlewis]] Roedd Syr John Williams wedi dod yn llywydd y coleg yn Aberystwyth hefyd, yn 1913, fel bod dau sefydliad mawr y dref wedi profi ei ofal.[[cite:pi-sjw-dwb]] Ymddeolodd John Ballinger yn 1930, y flwyddyn y’i hurddwyd yn farchog.[[cite:g22-dwb-ballinger]] Bu’n llywydd y Gymdeithas Lyfrgelloedd yn 1922, rhoddodd y Cymmrodorion eu medal iddo yn 1932, a bu farw ym Mhenarlâg ar 8 Ionawr 1933.[[cite:g5c7-dwb-ballinger]]",
    "## Trysorau yn y Twnnel",
    "Yn yr Ail Ryfel Byd cysgododd Aberystwyth rai o drysorau mwyaf Prydain rhag y bomio. Ffrwydrwyd twnnel siâp pedol i’r graig ar dir y llyfrgell yng Ngrogythan, oddi ar Ffordd Llanbadarn. Syr Evan D. Jones a’i cynigiodd gyntaf yn 1937; dechreuwyd y gwaith ym mis Awst 1938 a’i orffen ar 30 Hydref 1939, a rhedodd ei wresogyddion a’i wyntyllau’n ddi-baid hyd 23 Mai 1945.[[cite:g22-cambrian-tunnel]]",
    "Daeth trysorau o’r Amgueddfa Brydeinig, Amgueddfa Ashmolean a Choleg Corpus Christi, Caergrawnt, yn eu plith ddarluniau gan Leonardo da Vinci, paentiadau gan Michelangelo a Magna Carta gwreiddiol o 1215.[[cite:g22-walescom-nlw]] Mae’n debyg fod dyddiaduron Scott, y Codex Sinaiticus a llythyrau wedi’u llofnodi gan Drake, Nelson a Raleigh yno hefyd, gyda deunydd o ddeg sefydliad i gyd.[[cite:g22-cambrian-tunnel]]",
    "## O Hen Bethau Cymreig i Sain Ffagan",
    "Cafodd yr amgueddfa ei hadeiladwyr ei hun yn yr un ysbryd. Yn 1927 penodwyd yr Iorwerth Peate ifanc, mab ac ŵyr i seiri coed Llanbryn-Mair, i gatalogio casgliadau gwerin yr amgueddfa, ac yn 1929 ysgrifennodd y Guide to the Collection of Welsh Bygones.[[cite:pm-ipea-dwb]] Fe’i ganed ar 27 Chwefror 1901 yng Nglan-llyn, Llanbryn-Mair, ac roedd wedi astudio yn Aberystwyth dan H. J. Fleure ac ysgrifennu ei draethawd MA ar bobl dyffryn Dyfi, eu tafodiaith a’u llên gwerin. Yn 1936 daeth yn Geidwad Adran Bywyd Gwerin newydd yr amgueddfa, a thorrodd ei lyfr The Welsh House, yn 1940, dir newydd.[[cite:pm-ipea-dwb]] Anogodd Syr Cyril Fox, Cyfarwyddwr o 1926 hyd 1948, ef i gynllunio Amgueddfa Werin Gymreig.[[cite:g31-nmw-fox]] Roedd Peate wedi breuddwydio am un er pan ddywedodd ei gyfaill o Norwy, Alf Sommerfelt, a astudiodd Gymraeg llafar Cyfeiliog yn y 1920au, wrtho am amgueddfeydd awyr agored Llychlyn. Bwriadai wneud yng Nghymru yr hyn a wnaed yn Skansen, ger Stockholm: dewis hen adeiladau a’u codi eto, garreg wrth garreg.[[cite:pm-ipea-dwb]]",
    "Daeth y freuddwyd honno’n wir pan agorodd Sain Ffagan ei gatiau ar 1 Gorffennaf 1948, yr amgueddfa awyr agored genedlaethol gyntaf yn y Deyrnas Unedig, ar dir a roddodd Iarll Plymouth i’r genedl. Agorodd yr adeilad cyntaf a ailgodwyd, yr ysgubor o Stryt Lydan, yn 1951, a dilynodd ffermdy Kennixton yn 1955.[[cite:g08-museum-sfhistory]] Roedd Peate am iddi fod yn ‘“Gymru fach” lle gall yr ymwelydd grwydro … o’r unfed ganrif ar bymtheg i’r ugeinfed, o Fôn i Fynwy’.[[cite:lh-countrylife]] Yn ei waith maes ei hun ar gyfer The Welsh House roedd wedi canfod yr adeiladau yr oedd fwyaf am eu hachub: ffermdy Abernodwydd o Sir Drefaldwyn, Cilewent o Sir Faesyfed, tŷ hir a godwyd gyntaf ddiwedd y bymthegfed ganrif, a Llainfadyn, bwthyn chwarelwr o 1762.[[cite:lh-countrylife]]",
    "Daeth adeilad ar ôl adeilad i’r parc. Ailgodwyd melin wlân Esgair Moel yn 1951, agorodd Capel Pen-rhiw yn 1956 a ffermdy Cilewent yn 1959. Daeth tai gweithwyr haearn Rhyd-y-car o Ferthyr Tudful yn 1987, agorodd Siop Gwalia yn 1991 a Sefydliad y Gweithwyr Oakdale yn 1995, ac yn 2007 dadorchuddiwyd eglwys Sant Teilo fel y byddai’n edrych cyn y Diwygiad.[[cite:g5c7-mw-sfhistory]] Arweiniodd Peate Sain Ffagan hyd 1971, a phan fu farw yn 1982 rhoddwyd ei lwch, fel y gofynnodd, yng Nghapel Pen-rhiw, yn yr amgueddfa a greodd. Yn 1956 sefydlodd y cylchgrawn Gwerin, ac ystyrir ei Diwylliant Gwerin Cymru, yn 1942, yn binacl ei waith ysgrifennu. Roedd yn fardd hefyd, gyda phum cyfrol o gerddi o Y Cawg Aur yn 1928 hyd Cerddi Diweddar yn 1982, a bu’n beirniadu yn yr Eisteddfod Genedlaethol lawer gwaith. Yn 1961 daeth yn Llywydd cyntaf y Society for Folk Life Studies, ac yn 1978 rhoddodd y Cymmrodorion eu medal iddo.[[cite:g5c7-mw-sfhistory,pm-ipea-dwb]] Yn 2019 Sain Ffagan oedd yr amgueddfa gyntaf yng Nghymru i ennill gwobr Amgueddfa’r Flwyddyn yr Art Fund.[[cite:g76-guardian-gulbenkian]]",
    "## Saith Amgueddfa a Llyfrgell sy’n Dal i Gasglu",
    "Heddiw mae Amgueddfa Cymru yn deulu o saith amgueddfa genedlaethol ledled Cymru: Amgueddfa Genedlaethol Caerdydd, Sain Ffagan Amgueddfa Werin Cymru, Amgueddfa Genedlaethol y Glannau, Big Pit Amgueddfa Lofaol Cymru, Amgueddfa Lechi Cymru, Amgueddfa Wlân Cymru ac Amgueddfa Lleng Rufeinig Cymru.[[cite:g5c7-mw-seven,g33-mw-museums]] Sain Ffagan yw atyniad treftadaeth mwyaf poblogaidd Cymru, ac mae mynediad iddi am ddim.[[cite:g5c7-mw-sfhistory,g08-museum-stfagans]]",
    "Mae pob un o’r teulu’n adrodd rhan o stori Cymru. Saif Amgueddfa Lechi Cymru wrth droed hen chwarel Dinorwig, mewn gweithdai a godwyd yn 1870, gyda’r olwyn ddŵr weithredol fwyaf ym Mhrydain. Mae Amgueddfa Wlân Cymru yn llenwi hen Felin Cambrian yn Nre-fach Felindre, lle gwehyddir blancedi o hyd ar wŷdd pŵer. Yn y Pwll Mawr ym Mlaenafon, o fewn Safle Treftadaeth y Byd Blaenafon, mae ymwelwyr yn mynd 300 troedfedd dan ddaear gyda chyn-lowyr yn dywyswyr, ac mae Amgueddfa Lleng Rufeinig Cymru yng Nghaerllion yn cadw’r hyn a elwir y darn hynaf o ysgrifen yng Nghymru, ac enillodd Amgueddfa Genedlaethol y Glannau yn Abertawe, sy’n adrodd hanes diwydiant a dyfeisgarwch yng Nghymru, wobr Amgueddfa Noddfa gyntaf y Deyrnas Unedig am ei chroeso i ffoaduriaid. Mae gan Sain Ffagan bellach 50 o adeiladau hanesyddol o bob rhan o Gymru mewn 100 erw o barcdir, ac mae tua 700,000 o bobl yn ymweld â hi bob blwyddyn, ac mae mynediad i’r saith amgueddfa am ddim.[[cite:g5c7-walescom-seven]]",
    "Mae’r gwaith a ddechreuodd yn 1907 yn dal i fynd yn ei flaen, ac mae trysorau a adawodd Gymru unwaith yn dod adref yn awr. Yn 1923 llofnododd 390,296 o fenywod Cymru ddeiseb heddwch y dywedir ei bod yn saith milltir o hyd, a gludwyd i America mewn cist dderw. Am ganrif fe’i cadwyd yn y Smithsonian yn Washington, ac yn 2023 daeth adref i’r Llyfrgell Genedlaethol yn Aberystwyth, lle mae’r enwau’n cael eu digideiddio.[[cite:ma-petition-nlw]]",
    "Mae mynediad i’r Llyfrgell am ddim i bawb.[[cite:g33-nlw-about]] Roedd Cymru unwaith wedi gwylio’i llyfrau a’i lluniau’n cael eu gwerthu ymhell y tu hwnt i’w ffiniau. Ers dwy siarter 19 Mawrth 1907 mae ganddi gartref ei hun iddynt, un ar Riw Penglais ac un ym Mharc Cathays.",
])
