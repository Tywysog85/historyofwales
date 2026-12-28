"""St Mary's Priory, Abergavenny, Priordy'r Santes Fair, y Fenni: the ten-minute page, one of the abbeys (Ifan, 27 and 28
November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id
is "abergavenny-priory" (a new place: it still needs its line in src/places2.py, its card in src/churches.py and a
picture in src/pictures.py). The town has its own page, town-abergavenny.html; this page tells the Benedictine priory
and its church, now the parish church of St Mary.

New sources, prefix abp- (read 28 Dec 2026): Monastic Wales, site 1 (Abergavenny) with its event records 1, 2, 3, 5,
567, 568, 569, 570, 571, 573, 574, 575, 576 and 676; Cadw's listed-building report 2373 (the church of St Mary); William
Coxe, An Historical Tour in Monmouthshire (1801), chapter 19, pp. 182–193; Sir Richard Colt Hoare's note on Hamelin in
his translation of Gerald's Itinerary; the parish's own pages on the monuments, the Jesse, the bells, the Tithe Barn
and the Abergavenny Tapestry (abergavenny.church). Earlier keys reused: t1224f7-pc-angel, t1224f7-lewis-abergavenny,
rg-gg-wat, gl-herbert-dwb, bt3-gam-dwb, g27-dwb-vaughantretower, g09-nct-abg.
Middle way: Sir William ap Thomas's death is given as 1445, as the site's own person page and the Guto'r Glyn edition
have it (Cadw writes 1446). The visitation scandal of 1320 and the rumour of 1343 are left out; the burning of 1404–05
is told plainly, without blame. Richard Herbert of Coldbrook's death after Edgecote is told plainly, as Coxe and the
Dictionary of Welsh Biography give it. The Tithe Barn's age is given as Monastic Wales gives it (medieval)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_CH_BY = ("Abergavenny Ministry Area (the parish of St Mary’s Priory), Church in Wales",
          "Ardal Weinidogaeth y Fenni (plwyf Priordy’r Santes Fair), yr Eglwys yng Nghymru")
_CH = "https://abergavenny.church/"

CITES["abp-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Abergavenny (Priory)",
    _MW_BY[0], _MW_BY[1],
    "Benedictine; Abergavenny takes its name from its situation at the confluence of the Gavenny and the Usk (Gerald of "
    "Wales); founded by Hamelin of Ballon as an alien cell of St Vincent, Le Mans, later raised to conventual status; the "
    "priory church now survives as the parish church of St Mary, which houses one of the finest collections of tombs and "
    "effigies in Wales; little remains of the conventual buildings that stood to the south of the church; a late medieval "
    "tithe barn associated with the priory is now a shop and visitor centre; dedicated to St Mary; medieval diocese of "
    "Llandaff; lordship of Abergavenny; owned by the Representative Body of the Church in Wales. Main events: c. 1291 income "
    "£51 17s 10½d, 241 acres and two mills (event 568); c. 1294 seized by the Crown as an alien priory (event 570); before "
    "1325 John Hastings, the patron, had the French monks replaced with Englishmen (event 569); 1339 the prior kept custody "
    "for a fine of £20 and £8 a year, reduced in 1351 to £6 13s after the Black Death (event 571); c. 1417 Robert Eton, a "
    "monk of Christ Church Canterbury, restored its fortunes (event 574); 1428 Martin V granted an indulgence to those who "
    "visited on the feast of the Exaltation of the Cross and gave alms for the building (event 575); 1441 it became a "
    "denizen priory, with an independent English community (event 5); people of the site include Sir William ap Thomas "
    "(patron) and the de Braose family (burial).",
    "Benedictaidd; cymer y Fenni ei henw o’i safle wrth gymer y Gafenni ac afon Wysg (Gerallt Gymro); sefydlwyd gan Hamelin "
    "de Ballon yn gell estron i Sant Vincent, Le Mans, ac fe’i codwyd wedyn yn gwfaint; erys eglwys y priordy yn eglwys "
    "blwyf y Santes Fair, sy’n cadw un o’r casgliadau gorau o feddrodau a delwau yng Nghymru; ychydig sydd ar ôl o adeiladau’r "
    "mynachod i’r de o’r eglwys; mae ysgubor ddegwm ganoloesol a berthynai i’r priordy yn siop a chanolfan ymwelwyr; "
    "esgobaeth ganoloesol Llandaf. Tua 1291 incwm o £51 17s 10½c, 241 erw a dwy felin; tua 1294 cymerwyd gan y Goron yn "
    "briordy estron; cyn 1325 trefnodd John Hastings, y noddwr, i Saeson gymryd lle’r mynachod Ffrengig; 1339 dirwy o £20 a "
    "£8 y flwyddyn, £6 13s o 1351 wedi’r Pla Du; tua 1417 adferodd Robert Eton, mynach o Christ Church Caergaint, ei ffawd; "
    "1428 maddeueb gan Martin V ar ŵyl Dyrchafael y Groes at drwsio’r adeilad; 1441 daeth yn briordy annibynnol Seisnig.",
    url=_MW + "site/1")

CITES["abp-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu", "Event detail for site: Abergavenny, c. 1100: Foundation; with 1154x89: Change in status, and c. 1204: Contact with mother-house",
    _MW_BY[0], _MW_BY[1],
    "Abergavenny was founded about 1087/1100 by Hamelin of Ballon as an alien cell of St Vincent, Le Mans, of which Hamelin "
    "was a benefactor; he granted the chapel of his castle at Abergavenny and lands to the abbey and placed his charter on "
    "the altar of the abbey church; the endowment included land for the monks' dwellings, gardens, orchards and vineyards, "
    "a bourg, an oven, water for the mill, fishing rights, a church and land for ten ploughs; Hamelin and his brother "
    "Winibald added churches and tithes in Upper Gwent, the church of St Helen and part of a wood, with churches in "
    "England. Event 3: under Henry II the house was raised to conventual status when William de Breos confirmed and "
    "added to his predecessors' gifts; it paid its mother house £5 7s a year. Event 567: after King John's loss of "
    "Normandy, Maine, Anjou and Touraine about 1204, contact with the mother house was impeded.",
    "Sefydlwyd y Fenni tua 1087/1100 gan Hamelin de Ballon yn gell estron i Sant Vincent, Le Mans, yr oedd Hamelin yn "
    "gymwynaswr iddi; rhoddodd gapel ei gastell yn y Fenni a thiroedd i’r abaty a gosod ei siarter ar allor eglwys yr "
    "abaty; roedd y gwaddol yn cynnwys tir i dai’r mynachod, gerddi, perllannau a gwinllannoedd, bwrdeistref, popty, dŵr "
    "i’r felin, hawliau pysgota, eglwys a thir i ddeg aradr; ychwanegodd Hamelin a’i frawd Winibald eglwysi a degymau yng "
    "Ngwent Uwch Coed. Digwyddiad 3: dan Harri II codwyd y tŷ yn gwfaint pan gadarnhaodd William de Breos roddion ei "
    "ragflaenwyr ac ychwanegu atynt; talai £5 7s y flwyddyn i’w fam-dŷ. Digwyddiad 567: wedi i’r Brenin John golli "
    "Normandi tua 1204, rhwystrwyd y cysylltiad â’r fam-dŷ.",
    url=_MW + "event/1")

CITES["abp-mw-1405"] = src(
    "Monastic Wales: the Glyndŵr rising", "Monastic Wales: gwrthryfel Glyndŵr", "Event detail for site: Abergavenny, c. 1405: Destruction",
    _MW_BY[0], _MW_BY[1],
    "Abergavenny was badly hit by Owain Glyn Dŵr's revolt; the priory's buildings were burnt and its books and ornaments "
    "destroyed; as the service books from Le Mans were destroyed the monks received papal permission to celebrate the "
    "Office according to the Use of Sarum; several monks returned to Le Mans, and in 1411 Prior William secured the king's "
    "permission for three monks of Le Mans to join the community.",
    "Trawyd y Fenni’n drwm gan wrthryfel Owain Glyndŵr; llosgwyd adeiladau’r priordy a dinistriwyd ei lyfrau a’i addurniadau; "
    "gan fod llyfrau gwasanaeth Le Mans wedi’u dinistrio cafodd y mynachod ganiatâd y Pab i ddilyn Defod Sarum; aeth rhai "
    "mynachod yn ôl i Le Mans, ac yn 1411 cafodd y Prior William ganiatâd y brenin i dri mynach o Le Mans ymuno â’r gymuned.",
    url=_MW + "event/573")

CITES["abp-mw-dissol"] = src(
    "Monastic Wales: the Dissolution", "Monastic Wales: y Diddymu", "Event detail for site: Abergavenny, 1536: Dissolution; 1534: Act of Supremacy; c. 1535: Wealth",
    _MW_BY[0], _MW_BY[1],
    "The house was surveyed on 7 June and dissolved on 5–6 September 1536; there were then four monks living there with "
    "their prior, William Marley, who was awarded a pension (event 2). On 12 September 1534 the prior, William Marley, "
    "acknowledged the royal supremacy (event 676). On the eve of the Dissolution its income was assessed in the Valor "
    "Ecclesiasticus at £129 (event 576).",
    "Archwiliwyd y tŷ ar 7 Mehefin a’i ddiddymu ar 5–6 Medi 1536; roedd pedwar mynach yn byw yno gyda’u prior, William "
    "Marley, a gafodd bensiwn. Ar 12 Medi 1534 cydnabu’r prior, William Marley, oruchafiaeth y brenin. Ar drothwy’r Diddymu "
    "rhoddodd y Valor Ecclesiasticus ei incwm yn £129.",
    url=_MW + "event/2")

CITES["abp-cadw-church"] = src(
    "Cadw, listed building 2373", "Cadw, adeilad rhestredig 2373", "Church of St Mary, Abergavenny (listed building 2373, Grade I): full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "The church of the Benedictine priory founded in Abergavenny before 1100 by Hamelin de Ballon, lord of Abergavenny and "
    "first builder of the castle; the townspeople were using the nave and north aisle by the fourteenth century, though St "
    "John's remained the parish church until the Dissolution in 1536, when St Mary's became the church of the town and St "
    "John's became the King Henry VIII Grammar School; nothing of the Norman church appears to survive, and the present "
    "building, with most of the tower, dates mainly from the end of the thirteenth to the end of the fourteenth century; "
    "there may well have been major repairs after damage in the Owain Glyndŵr rebellion in 1404; restorations of 1828–9 "
    "(William Whittington), a report by George Gilbert Scott in 1874, Thomas Nicholson of Hereford in 1881–2 (nave, north "
    "aisle, west porch) and E. A. Johnson in 1896 (windows, choir, chancel, chapels); east window 1922; tower restored 1911 "
    "and 1950; the monuments restored 1994–8 by Michael Eastham; built mostly of red sandstone rubble with a crossing tower; "
    "the monastic choir stalls date from the time of Prior Wynchester (1493–1516), restored by Hugh Harrison in 1998; the "
    "font is a Norman bowl reset in 1897; the fifteenth-century Jesse figure is carved in oak with great skill and is an "
    "extreme rarity; the war memorial is by W. D. Caröe; the Herbert Chapel is floored with medieval ledger slabs; "
    "monuments in the main church include Lord Hastings (died 1325), a carved and coloured wooden knight, Eva de Braose, a "
    "mid-thirteenth-century sandstone figure, and Dr David Lewis (died 1584); the Herbert Chapel holds seven monuments of "
    "the early fourteenth to mid-seventeenth century, returned to their medieval arrangement: Sir Lawrence Hastings (died "
    "1348), Sir William de Hastings (died 1348), Sir William (died 1446) and Lady Gwladys (died 1454) ap Thomas, Sir Richard "
    "(died 1469) and Lady Margaret Herbert, Richard Herbert of Ewyas (died 1510), Andrew Powell (died 1631) and his wife, "
    "William Baker (died 1648) and his wife; ‘as fine and varied a group of monuments as can be seen anywhere’; listed for "
    "its outstanding interest as a medieval and Victorian church with a nationally important collection of monuments.",
    "Eglwys y priordy Benedictaidd a sefydlwyd yn y Fenni cyn 1100 gan Hamelin de Ballon, arglwydd y Fenni ac adeiladydd "
    "cyntaf y castell; roedd pobl y dref yn defnyddio corff yr eglwys a’r eil ogleddol erbyn y 14eg ganrif, er mai Sant Ioan "
    "oedd eglwys y plwyf hyd y Diddymu yn 1536, pan ddaeth y Santes Fair yn eglwys y dref a Sant Ioan yn Ysgol Ramadeg y "
    "Brenin Harri VIII; nid oes dim o’r eglwys Normanaidd ar ôl, ac mae’r adeilad presennol yn perthyn yn bennaf i ddiwedd y "
    "13eg hyd ddiwedd y 14eg ganrif; adferiadau 1828–9, 1881–2 ac 1896; adferwyd y cofebau 1994–8; seddau côr o gyfnod y "
    "Prior Wynchester (1493–1516); bedyddfaen Normanaidd; ffigur Jesse o dderw o’r 15fed ganrif, ‘prin dros ben’; cofebau "
    "Hastings, Eva de Braose, Dr David Lewis, Syr William a’r Arglwyddes Gwladys ap Thomas, Syr Richard a’r Arglwyddes "
    "Margaret Herbert, Richard Herbert o Ewias, Andrew Powell a William Baker; casgliad o gofebau o bwys cenedlaethol; Gradd I.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=2373")

CITES["abp-coxe"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 19, pp. 182–193: priory, St Mary's church, Herbert chapel, monuments",
    "William Coxe, An Historical Tour in Monmouthshire (London, 1801), Internet Archive",
    "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801), Internet Archive",
    "Before the Dissolution Abergavenny had two churches, St John's, the parish church, and the chapel of the priory; an "
    "alien priory of Benedictine monks dedicated to the Virgin Mary was founded by Hameline Balun late in the reign of "
    "William the Conqueror or early in that of William Rufus; William de Braose, in King John's reign, gave the tithes of "
    "his castle, of bread, wine, beer, cider, all manner of flesh, fish, salt, honey, wax and tallow, on condition that the "
    "abbot and convent of St Vincent's in Le Mans should pray daily for the souls of Henry I, of William and of Maud his "
    "wife; at the Dissolution the priory had a prior and four monks; William Marley, the prior, received a pension of £9; "
    "the priory's lands included Coed y Prior under the Blorenge and a park on the Deri and Rholben reaching to the foot "
    "of the Sugar Loaf; the church is 172 feet long from east to west; the choir keeps its oak stalls, the prior's seat "
    "topped with a mitre; in the Herbert chapel the alabaster tomb of Sir William ap Thomas and his wife Gladys, parents of "
    "William Herbert, first earl of Pembroke, and of Sir Richard Herbert of Coldbrook: he in full armour, his feet on a "
    "lion; she in a close gown and loose robe, her cushion held by two small angels, two dogs at her feet; twelve small "
    "alabaster figures on each side holding scrolls, and at the east end the Annunciation; Gladys was daughter of Sir David "
    "Gam and widow of Sir Roger Vaughan, who both fell at Agincourt; Sir Richard Herbert of Coldbrook and his wife "
    "Margaret, daughter of Sir Thomas ap Griffith, lie under an alabaster tomb, his head on a sheaf of arrows, his crest; "
    "he was a man of uncommon height and prowess, followed his brother the earl to the battle near Banbury, where, says "
    "Lord Herbert of Cherbury, he passed twice through the enemy's army with his pole-axe, and was taken and put to death; "
    "the earl's will asked for burial in the priory between his father's tomb and the chancel; the richest monument is "
    "that of Sir Richard Herbert of Ewyas, son of William, first earl of Pembroke, with his wife Margaret, daughter of Sir "
    "Matthew Cradock of Swansea, and the Assumption of the Virgin carved behind; Dr David Lewis's tomb in the Lewis chapel "
    "is cut from a single stone, with an anchor for his office as judge of the Admiralty; he died on 27 April 1584 in "
    "London and was buried here on 24 May; in the north aisle of the choir Coxe saw a colossal bearded figure carved from "
    "a single piece of wood, which he took for St Christopher.",
    "Cyn y Diddymu roedd dwy eglwys yn y Fenni, Sant Ioan, eglwys y plwyf, a chapel y priordy; sefydlwyd priordy estron o "
    "fynaich Benedictaidd gan Hameline Balun ddiwedd teyrnasiad Gwilym Goncwerwr neu ddechrau un Gwilym Rufus; rhoddodd "
    "William de Braose, dan y Brenin John, ddegymau ei gastell, o fara, gwin, cwrw, seidr, cig, pysgod, halen, mêl, cŵyr a "
    "gwêr, ar yr amod bod abad Sant Vincent yn Le Mans yn gweddïo bob dydd dros eneidiau Harri I, William a Maud ei wraig; "
    "yn y Diddymu roedd prior a phedwar mynach; cafodd William Marley bensiwn o £9; roedd Coed y Prior dan y Blorens a "
    "pharc ar y Deri a’r Rholben yn eiddo i’r priordy; mae’r eglwys yn 172 troedfedd o hyd; disgrifia feddrodau Syr "
    "William ap Thomas a Gwladys, Syr Richard Herbert o Coldbrook a Syr Richard Herbert o Ewias, bedd Dr David Lewis (m. 27 "
    "Ebrill 1584, claddwyd 24 Mai) a’r ffigur pren mawr a dybiai ef oedd Sant Christoffer.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["abp-hoare-hamelin"] = src(
    "Gerald of Wales, Itinerary (Hoare's notes)", "Gerallt Gymro, Hanes y Daith (nodiadau Hoare)", "The Itinerary through Wales, book I, chapter IV, Hoare's note on Hamelin, p. 46",
    "Gerald of Wales, translated with notes by Sir Richard Colt Hoare (Everyman edition), Internet Archive",
    "Gerallt Gymro, cyfieithiad a nodiadau Syr Richard Colt Hoare (argraffiad Everyman), Internet Archive",
    "Hamelin, son of Dru de Baladun, who came into England with William the Conqueror, was the first lord of Over-Went and "
    "built a castle at Abergavenny; he died in the reign of William Rufus and was buried in the priory which he had "
    "founded at Abergavenny; having no issue, he gave the castle and lands to his nephew Brian de Insula, or Brian de "
    "Wallingford, son of his sister Lucia.",
    "Hamelin, mab Dru de Baladun, a ddaeth i Loegr gyda Gwilym Goncwerwr, oedd arglwydd cyntaf Gwent Uwch Coed ac "
    "adeiladodd gastell yn y Fenni; bu farw dan Gwilym Rufus a’i gladdu yn y priordy a sefydlodd yn y Fenni; heb blant, "
    "rhoddodd y castell a’r tiroedd i’w nai Brian de Insula, neu Brian de Wallingford, mab ei chwaer Lucia.",
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")

CITES["abp-ch-monuments"] = src(
    "St Mary’s Priory: monuments", "Priordy’r Santes Fair: cofebau", "The monuments and artefacts in St Mary’s Priory Church Abergavenny",
    _CH_BY[0], _CH_BY[1],
    "The choir stalls bear the name of Prior Wynchester, with a misericord of the Tudor rose and Prince of Wales feathers "
    "dedicated to Prince Arthur; in the chancel the heart tomb of Eva de Braose, her effigy bearing a shield with the "
    "Cantilupe fleurs-de-lis, the oldest monument in the church; in 1175 her ancestor William de Braose lured three Welsh "
    "princes and other Welsh leaders to their deaths at a feast in Abergavenny Castle, an event shown in the Abergavenny "
    "Tapestry; a small effigy of a Hastings lady, believed to be Margaret, wife of John de Hastings, known as the squirrel "
    "lady; the Herbert Chapel is dedicated to St Benedict; Sir Lawrence de Hastings, lord of Abergavenny, died in 1348 in "
    "the Black Death and fought at Sluys and Crécy; Sir William ap Thomas fought at Agincourt, where Gwladys's father Sir "
    "David Gam and her first husband died, and built the Yellow Tower at Raglan; Sir Richard Herbert and his wife Margaret "
    "lived at Coldbrook; Sir Richard Herbert of Ewyas helped Henry VII after his return to Wales; in the north transept the "
    "great wooden figure of Sir John de Hastings, of about 1325, for many years taken for George de Cantilupe, now "
    "identified as the man who most contributed to the fourteenth-century rebuilding of the priory; it lies on a new tomb "
    "with panelling from his original tomb, which stood in the centre of the choir; cross-legged, his feet on a lion; the "
    "Lewis Chapel (dedicated to St Joseph) takes its name from Dr David Lewis (died 1584), eldest son of Sir Lewis ap John, "
    "vicar of Abergavenny, who took his father's Christian name after the Welsh practice; a Fellow of All Souls in 1541, "
    "one of the founders and first principal of Jesus College, Oxford, judge of the High Court of Admiralty, MP for "
    "Monmouthshire in 1554.",
    "Mae seddau’r côr yn dwyn enw’r Prior Wynchester; yn y gangell mae beddrod calon Eva de Braose, a’i delw’n dwyn tarian "
    "â fleurs-de-lis Cantilupe, y gofeb hynaf yn yr eglwys; yn 1175 denodd William de Braose dri thywysog Cymreig ac "
    "arweinwyr eraill i’w marwolaeth mewn gwledd yng Nghastell y Fenni; delw fach o arglwyddes Hastings, Margaret yn ôl y "
    "gred; cysegrwyd Capel Herbert i Sant Bened; bu farw Syr Lawrence de Hastings yn 1348; ymladdodd Syr William ap Thomas "
    "yn Agincourt; ffigur pren mawr Syr John de Hastings, tua 1325, a dybid gynt mai George de Cantilupe ydoedd; enwir "
    "Capel Lewis (Sant Joseff) ar ôl Dr David Lewis (m. 1584), mab hynaf Syr Lewis ap John, ficer y Fenni, a gymerodd enw "
    "cyntaf ei dad yn null y Cymry; un o sylfaenwyr a phrifathro cyntaf Coleg Iesu, Rhydychen, barnwr y Morlys, AS Sir "
    "Fynwy yn 1554.",
    url=_CH + "monuments-and-artefacts/")

CITES["abp-ch-jesse"] = src(
    "St Mary’s Priory: the Jesse", "Priordy’r Santes Fair: y Jesse", "The monumental 15th century wooden carved figure of Jesse in St Mary’s Priory Church Abergavenny",
    _CH_BY[0], _CH_BY[1],
    "The larger-than-life figure once formed the base of a construction showing the lineage of Christ from Jesse, the "
    "father of King David; Jesse figures in stone and glass are not uncommon, but this is the only one in wood in the "
    "United Kingdom; carved from one solid piece of oak, probably in the fifteenth century, it was once highly coloured; "
    "the tree growing from Jesse's side is estimated to have been between 25 and 30 feet high, and the oak about 400 years "
    "old when felled; the Jesse window by Helen Whittaker of Barley Studios shows Mary and the Christ Child at the top, "
    "with roundels of Gildas, Beuno, Winifred, Padarn, Non and Teilo, and St David, patron saint of Wales, in the lower "
    "central tracery; it was erected in memory of Dean Jeremy Winston. Parish page on St Mary's Priory: the window was "
    "installed and dedicated in 2016; Jeremy Winston was vicar of Abergavenny for 18 years.",
    "Roedd y ffigur mwy na maint bywyd unwaith yn sylfaen i gerfwaith yn dangos llinach Crist o Jesse, tad y Brenin Dafydd; "
    "dyma’r unig ffigur Jesse o bren yn y Deyrnas Unedig; wedi’i gerfio o un darn o dderw, yn y 15fed ganrif yn ôl pob "
    "tebyg, a’i liwio’n llachar gynt; tybir bod y goeden a dyfai o’i ystlys rhwng 25 a 30 troedfedd o uchder; mae ffenestr "
    "Jesse Helen Whittaker yn dangos Gildas, Beuno, Gwenfrewi, Padarn, Non, Teilo a Dewi Sant; fe’i cysegrwyd yn 2016 er "
    "cof am Jeremy Winston, ficer y Fenni am 18 mlynedd.",
    url=_CH + "the-jesse-figure-and-window/")

CITES["abp-ch-barn"] = src(
    "St Mary’s Priory: the Tithe Barn and the Tapestry", "Priordy’r Santes Fair: yr Ysgubor Ddegwm a’r Tapestri", "The Tithe Barn; The Abergavenny Millennium Tapestry",
    _CH_BY[0], _CH_BY[1],
    "The barn stored the tithes paid to the priory's monks by the people of the monastic estate; after the dissolution it "
    "was used as a theatre in the seventeenth century and a discotheque in the twentieth; the church took it back and it "
    "was conserved in 2002; it houses the Abergavenny Millennium Tapestry. The tapestry was designed by Susie Martin and "
    "made by over 60 local volunteers to celebrate the millennium in 2000; the project took some six years, the stitching "
    "three years and ten months; it is 24 feet wide; it was stitched in the Lewis Chapel of St Mary's Priory, with more "
    "than 400 shades of wool, and was designed to celebrate 1,000 years of Abergavenny's history, showing among other "
    "things St Benedict, the priory, the Jesse, Owain Glyndŵr, who took Abergavenny in 1404, Sir Harry Llewellyn and "
    "Foxhunter, Olympic champions in 1952, and the effigy of Margaret, the squirrel lady.",
    "Yn yr ysgubor y cedwid y degwm a dalai pobl yr ystad i fynachod y priordy; wedi’r diddymu bu’n theatr yn yr 17eg "
    "ganrif ac yn ddisgo yn yr 20fed; cadwraeth yn 2002; ynddi mae Tapestri Mileniwm y Fenni, a gynlluniwyd gan Susie "
    "Martin ac a wnaed gan dros 60 o wirfoddolwyr i ddathlu’r mileniwm yn 2000; chwe blynedd o waith, tair blynedd a deg "
    "mis o bwytho; 24 troedfedd o led; pwythwyd yng Nghapel Lewis gyda dros 400 o liwiau gwlân; mae’n dangos Sant Bened, y "
    "priordy, y Jesse, Owain Glyndŵr a gipiodd y Fenni yn 1404, Syr Harry Llewellyn a Foxhunter, a delw Margaret.",
    url=_CH + "abergavenny-millennium-tapestry/")

CITES["abp-ch-visit"] = src(
    "St Mary’s Priory: visiting", "Priordy’r Santes Fair: ymweld", "St Mary’s Priory Church (visitor page)",
    _CH_BY[0], _CH_BY[1],
    "Core opening hours Monday to Saturday, 10am to 2pm; for a special trip, call 01873 858787 to check.",
    "Oriau agor craidd o ddydd Llun i ddydd Sadwrn, 10am i 2pm; am daith arbennig, ffoniwch 01873 858787 i wneud yn siŵr.",
    url=_CH + "churches/st-marys-priory/")

CITES["abp-barn-visit"] = src(
    "St Mary’s Priory: visiting the Tithe Barn", "Priordy’r Santes Fair: ymweld â’r Ysgubor Ddegwm", "The Tithe Barn (visitor page)",
    _CH_BY[0], _CH_BY[1],
    "The Tithe Barn’s own page for visitors, with its opening times and the tapestry exhibition.",
    "Tudalen yr Ysgubor Ddegwm ei hun i ymwelwyr, gyda’i hamseroedd agor ac arddangosfa’r tapestri.",
    url=_CH + "the-tithe-barn/")

CITES["abp-ch-bells"] = src(
    "St Mary’s Priory: the bells", "Priordy’r Santes Fair: y clychau", "The bells of St Mary’s Priory Church Abergavenny",
    _CH_BY[0], _CH_BY[1],
    "At the dissolution of the monasteries the parishioners bought the four bells, weighing 45.5 hundredweight in all, "
    "which hung in the priory church; the medieval bell of the old ring, dated 1308, is kept in the nave and inscribed "
    "‘May the bell of John last many years’, perhaps one of a peal given by John de Hastings, who was responsible for the "
    "first restoration of the priory church; in 1947 a ring of ten bells from Loughborough was hung in thanksgiving for "
    "the end of the Second World War.",
    "Yn niddymu’r mynachlogydd prynodd y plwyfolion y pedair cloch a grogai yn eglwys y priordy, 45.5 canpwys i gyd; "
    "cedwir cloch ganoloesol o 1308 yng nghorff yr eglwys â’r geiriau ‘Boed i gloch John bara flynyddoedd lawer’, rhodd "
    "John de Hastings efallai; yn 1947 crogwyd deg cloch o Loughborough i ddiolch am ddiwedd yr Ail Ryfel Byd.",
    url=_CH + "bells/")

CITES["abp-dwb-pembroke"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "HERBERT family, earls of Pembroke (second creation): William Herbert, 1st earl of Pembroke of the second creation (c. 1501–1570)",
    "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "The eldest son of Sir Richard Herbert (‘Ddu’) of Ewyas, son of William Herbert (died 1469), earl of Pembroke of the "
    "first creation, his mother being the daughter of Sir Matthew Cradock of Swansea, Receiver of Glamorgan.",
    "Mab hynaf Syr Richard Herbert (‘Ddu’) o Ewias, mab William Herbert (m. 1469), iarll Penfro’r greadigaeth gyntaf, a’i "
    "fam yn ferch i Syr Mathew Cradock o Abertawe, Derbynnydd Morgannwg.",
    url="https://biography.wales/article/s-HERB-PEN-1501")


LONG["abergavenny-priory"] = dict(
    en=[
        "St Mary’s Priory stands in the heart of Abergavenny, a stone’s throw from the castle that gave the town its "
        "beginning. Hamelin de Ballon, the first Norman lord of Abergavenny, founded it as a house of Benedictine monks, a "
        "cell of the abbey of St Vincent at Le Mans, and when the monks were gone their great church became the parish "
        "church of the town. It holds one of the finest collections of tombs and effigies in Wales: the lords of "
        "Abergavenny, Sir William ap Thomas and Gwladys, daughter of Dafydd Gam, the Herberts who rose from them, and the "
        "great wooden figure of Jesse.[[cite:abp-mw-site,abp-cadw-church]]",
        "|| Cymraeg name | Priordy’r Santes Fair, y Fenni[[cite:abp-mw-site]]",
        "|| Founded | about 1087–1100, by Hamelin de Ballon[[cite:abp-mw-found,abp-cadw-church]]",
        "|| Order | Benedictine monks, a cell of St Vincent, Le Mans[[cite:abp-mw-site]]",
        "|| Dissolved | 5–6 September 1536[[cite:abp-mw-dissol]]",
        "|| Church today | St Mary’s parish church, Grade I listed[[cite:abp-cadw-church]]",
        "|| Its treasures | The Jesse figure, the Hastings and Herbert tombs[[cite:abp-cadw-church,g09-nct-abg]]",
        "## Where Two Rivers Meet",
        "Abergavenny takes its name from the meeting of the Gavenny and the Usk, as Gerald of Wales explained.[[cite:abp-mw-site]] "
        "This was the Gobannium of the Romans, and the town lies where the mountains end, between the Blorenge, the Sugar "
        "Loaf and the Skirrid.[[cite:t1224f7-lewis-abergavenny,abp-coxe]] It was a natural gate between the valleys of Gwent "
        "and the lands of Brycheiniog, and the Normans who came here at the end of the eleventh century built a castle to "
        "hold it.[[cite:abp-cadw-church]]",
        "Hamelin, son of Dru de Baladun, who came to England with William the Conqueror, was the first lord of the land "
        "of Upper Gwent and built the castle at Abergavenny. He died in the reign of William Rufus and was buried in the "
        "priory he had founded, and, having no children, he left the castle and lands to his nephew Brian de "
        "Wallingford.[[cite:abp-hoare-hamelin]]",
        "## Hamelin’s Gift to Le Mans",
        "Hamelin was a benefactor of the great abbey of St Vincent at Le Mans, in Maine. About 1087 to 1100 he gave the "
        "abbey the chapel of his castle at Abergavenny with lands, and he laid his charter on the altar of the abbey church "
        "to seal the gift. He gave the monks land for their houses, gardens, orchards and vineyards, a small town of their "
        "own, an oven, water for a mill, the right to fish in his waters, a church and land for ten ploughs, so that the new "
        "priory could live from its own resources.[[cite:abp-mw-found]] With his brother Winibald he added churches and "
        "tithes in Upper Gwent, among them the church of St Helen, and churches in England, but the monks always counted "
        "Hamelin their founder.[[cite:abp-mw-found]]",
        "The priory was a cell of a French abbey, and for two centuries its monks came from Le Mans. In the reign of Henry "
        "II William de Braose, lord of Abergavenny, confirmed and enlarged the gifts of the lords before him, so that the "
        "little cell could become a full convent; in return it paid its mother house £5 7s a year.[[cite:abp-mw-found]] A "
        "later William de Braose, in King John’s reign, gave the monks the tithes of everything spent at his castle, of "
        "bread, wine, beer, cider, flesh, fish, salt, honey, wax and tallow, on condition that the monks of St Vincent prayed "
        "every day for the souls of Henry I, of William and of Maud his wife.[[cite:abp-coxe]]",
        "## Castle and Priory",
        "Priory and castle grew up together, and the lords of the castle were the patrons of the monks. They were not easy "
        "neighbours for the Cymry (the Welsh). In 1175 William de Braose drew three Welsh princes and other Welsh leaders "
        "to a feast at the castle and had them killed, a crime the town still remembers.[[cite:abp-ch-monuments]] Gerald of "
        "Wales, who passed through Abergavenny, would not set down all the cruelties of those years, and he told instead "
        "how the sons and grandsons of the dead took the castle back by night seven years later.[[cite:abp-hoare-hamelin]]",
        "The priory itself held 241 acres and two mills about 1291, and most of its income of £51 17s 10½d came from the "
        "churches and tithes it owned.[[cite:abp-mw-site]] After King John lost Normandy and Maine about 1204 the road to "
        "Le Mans grew harder, and when war with France broke out in 1294 the Crown seized the priory as an alien house.[[cite:abp-mw-found,abp-mw-site]] "
        "John de Hastings, lord of Abergavenny and patron, arranged before his death in 1325 for the French monks to be "
        "replaced by Englishmen.[[cite:abp-mw-site]]",
        "## The Lords of Abergavenny in Stone and Wood",
        "Those lords lie in the church still. The oldest monument is the sandstone effigy of Eva de Braose, of the middle "
        "of the thirteenth century; her shield bears the fleurs-de-lis of the Cantilupes, for she was the wife of William "
        "de Cantilupe, and her small tomb is believed to hold her heart.[[cite:abp-cadw-church,abp-ch-monuments,g09-nct-abg]] "
        "Through Eva the lordship passed to the Cantilupes, and on the death of their son George in 1273 it went to his "
        "nephew, John de Hastings.[[cite:abp-ch-monuments,abp-coxe]]",
        "John de Hastings, who died in 1325, did more than anyone to rebuild the priory church in the fourteenth century. "
        "His great carved and coloured wooden effigy lies cross-legged, his feet on a lion; for many years it was taken for "
        "George de Cantilupe, and it now rests on a new tomb built with panels from his original tomb, which once stood in "
        "the middle of the choir.[[cite:abp-cadw-church,abp-ch-monuments]] A bell of 1308, kept in the nave, bears the "
        "words ‘May the bell of John last many years’ and may be one of his gifts.[[cite:abp-ch-bells]] Beside him lie a "
        "small effigy of a Hastings lady, believed to be his wife Margaret, and in the Herbert Chapel Sir Lawrence Hastings "
        "and Sir William de Hastings, both of whom died in 1348; Sir Lawrence fought at Sluys and at Crécy.[[cite:abp-ch-monuments,abp-cadw-church]]",
        "## Fire, Restoration and Independence",
        "The rising of Owain Glyndŵr reached Abergavenny in 1404.[[cite:abp-cadw-church,abp-ch-barn]] The priory buildings "
        "were burnt and its books and ornaments destroyed, and because the service books of Le Mans had gone, the Pope "
        "allowed the monks to sing the Office in the manner of Salisbury. Several monks went home to Le Mans, and in 1411 "
        "Prior William had the king’s leave for three monks from Le Mans to join the community.[[cite:abp-mw-1405]] Cadw "
        "notes that major repairs to the church may well have followed.[[cite:abp-cadw-church]]",
        "About 1417 Robert Eton, a monk of Christ Church, Canterbury, became prior and restored the house’s fortunes, and "
        "in 1428 Pope Martin V granted an indulgence to all who visited the church on the feast of the Exaltation of the "
        "Cross and gave alms for its repair.[[cite:abp-mw-site]] In 1441 Abergavenny became an independent priory with its "
        "own English community.[[cite:abp-mw-site]] The building that stands today, with most of its central tower, belongs "
        "mainly to the years between the end of the thirteenth and the end of the fourteenth century; nothing of Hamelin’s "
        "Norman church survives above ground.[[cite:abp-cadw-church]]",
        "## Sir William ap Thomas and Gwladys",
        "In the middle of the Herbert Chapel lies the alabaster tomb of Sir William ap Thomas of Raglan and his wife "
        "Gwladys.[[cite:abp-coxe,abp-cadw-church]] Sir William fought at Agincourt in 1415, where Gwladys’s father, Dafydd "
        "Gam, and her first husband, Sir Roger Vaughan, both fell. He was knighted in 1426 and was known as the Blue Knight "
        "of Gwent from the colour of his armour; after the French wars he built Raglan Castle.[[cite:t1224f7-pc-angel,abp-coxe]] "
        "As steward of Abergavenny for the Beauchamp lords he kept a house in the town, and he was one of the first patrons "
        "of the poet Guto’r Glyn. He died in 1445 and was buried in the priory church, where his grave may still be "
        "seen.[[cite:rg-gg-wat]]",
        "He lies in full armour, his feet on a lion. Gwladys lies beside him in a close gown and a loose robe, her cushion "
        "held by two small angels and two dogs at her feet, and along the sides of the tomb stand small alabaster figures "
        "holding scrolls, with the Annunciation at the east end.[[cite:abp-coxe]] An alabaster angel of about 1450 that once "
        "belonged to this tomb is kept in Abergavenny Museum.[[cite:t1224f7-pc-angel]] Gwladys died in 1454, and Lewys Glyn "
        "Cothi’s elegy for her calls her ‘the star of Abergavenny’.[[cite:t1224f7-pc-angel]]",
        "Through Gwladys, as J. E. Lloyd wrote, Dafydd Gam was forefather of all the Herberts.[[cite:bt3-gam-dwb]] Her son by "
        "her first marriage, Sir Roger Vaughan, was the first of the Vaughans of Tretower Court.[[cite:g27-dwb-vaughantretower]] "
        "Her sons by Sir William took the name Herbert. The elder, William Herbert, became Earl of Pembroke in 1468, and Guto’r Glyn called on him to be a leader for the whole nation.[[cite:gl-herbert-dwb]]",
        "## The Herberts of Coldbrook and Ewyas",
        "The younger son was Sir Richard Herbert of Coldbrook, whose house stood near Abergavenny. He was a man of great "
        "height and strength, and he stood with his brother for Edward IV in the Wars of the Roses.[[cite:abp-coxe]] In July "
        "1469 the brothers led their army of Welshmen against the earl of Warwick’s forces at Edgecote, near Banbury. Lord "
        "Herbert of Cherbury wrote that Sir Richard passed twice through the enemy’s ranks with his pole-axe. The battle was "
        "lost, the brothers were taken, and both were beheaded.[[cite:abp-coxe,gl-herbert-dwb]] The Welsh poets of the day "
        "mourned the defeat as a calamity for the nation.[[cite:gl-herbert-dwb]]",
        "Sir Richard lies with his wife Margaret, daughter of Sir Thomas ap Gruffudd, under an alabaster tomb beside his "
        "father’s, his head resting on a sheaf of arrows, his crest.[[cite:abp-coxe,abp-cadw-church]] The earl himself asked in "
        "his will to be buried in the priory between his father’s tomb and the chancel, though he was buried at "
        "Tintern.[[cite:abp-coxe]]",
        "The richest tomb of all is that of Sir Richard Herbert of Ewyas, son of the earl, who died in 1510. His effigy lies "
        "in armour in an arched recess, and behind it is carved the Virgin rising to heaven, with Sir Richard and his wife "
        "Margaret, daughter of Sir Matthew Cradock of Swansea, kneeling below with their children.[[cite:abp-coxe,abp-cadw-church]] "
        "He was raised with the young Henry Tudor at Raglan and helped him when he came back to Wales to win the "
        "crown.[[cite:abp-ch-monuments]] His son William Herbert became the first earl of Pembroke of the second creation.[[cite:abp-dwb-pembroke]]",
        "## The Jesse",
        "The greatest treasure of the church is the Jesse, a larger-than-life figure of the father of King David, carved "
        "from a single piece of oak in the fifteenth century.[[cite:abp-ch-jesse,abp-cadw-church]] It was the root of what was "
        "once a great Tree of Jesse showing Christ’s descent from Jesse, and it is a work "
        "unlike anything else in Britain.[[cite:g09-nct-abg]] It is the only wooden Jesse figure in the United Kingdom. The "
        "tree that rose from his side, once brightly painted and crowned with Mary, the Christ Child and Christ in glory, "
        "is thought to have stood 25 to 30 feet high.[[cite:abp-ch-jesse]] Cadw calls it an extreme rarity, carved with great "
        "skill.[[cite:abp-cadw-church]] When William Coxe saw it in 1801 he took the colossal bearded figure for St "
        "Christopher.[[cite:abp-coxe]]",
        "Above the Jesse now shines a window by Helen Whittaker, dedicated in 2016 in memory of Jeremy Winston, vicar of "
        "Abergavenny for eighteen years. Around the Virgin and Child it shows the saints of Wales: Gildas, Beuno, Gwenfrewi, "
        "Padarn, Non and Teilo, with Dewi Sant, patron saint of Wales, at the heart of the tracery.[[cite:abp-ch-jesse]]",
        "## The Dissolution",
        "On 12 September 1534 Prior William Marley accepted the king as head of the Church, and the Valor Ecclesiasticus of "
        "1535 put the priory’s income at £129.[[cite:abp-mw-dissol]] The house was surveyed on 7 June 1536 and dissolved on 5 "
        "and 6 September, when four monks lived there with their prior; William Marley was given a pension of £9.[[cite:abp-mw-dissol,abp-coxe]]",
        "The town kept the church. Until then St John’s had been the parish church, but in 1536 St Mary’s became the "
        "church of Abergavenny, and St John’s became the King Henry VIII Grammar School.[[cite:abp-cadw-church]] The "
        "parishioners bought the four bells of the priory church, 45.5 hundredweight in all.[[cite:abp-ch-bells]] The monks’ "
        "own buildings, to the south of the church, were joined to the nave and made into a house; little of them is left "
        "today.[[cite:abp-coxe,abp-mw-site]]",
        "## Dr David Lewis and the Later Tombs",
        "The church kept gathering monuments. In the Lewis Chapel lies Dr David Lewis, son of Sir Lewis ap John, vicar of "
        "Abergavenny, who took his father’s first name in the Welsh way. He was one of the founders and the first principal "
        "of Jesus College, Oxford, a judge of the High Court of Admiralty and member of parliament for Monmouthshire in "
        "1554.[[cite:abp-ch-monuments]] He died in London on 27 April 1584 and was brought home to be buried on 24 May under "
        "the tomb he had raised in his lifetime, cut from a single stone with an anchor for his office.[[cite:abp-coxe,abp-cadw-church]] "
        "The Herbert Chapel also holds Andrew Powell, who died in 1631, and William Baker, who died in 1648, each with his "
        "wife.[[cite:abp-cadw-church]]",
        "## The Church Restored",
        "The church was restored in 1828–9, when the old arcade of the nave was taken down to make a preaching hall with "
        "galleries; Thomas Nicholson of Hereford rebuilt the nave and north aisle and added the west porch in 1881–2, and E. "
        "A. Johnson restored the choir, chancel and chapels in 1896.[[cite:abp-cadw-church]] The monastic choir stalls date "
        "from the time of Prior Wynchester, between 1493 and 1516, and the font is a Norman bowl.[[cite:abp-cadw-church,abp-ch-monuments]] "
        "Between 1994 and 1998 the tombs of the Herbert Chapel were restored and set back in their medieval places, and "
        "Cadw lists the church at Grade I for its nationally important collection of monuments, ‘as fine and varied a group "
        "of monuments as can be seen anywhere’.[[cite:abp-cadw-church]]",
        "## The Tithe Barn and the Tapestry",
        "Beside the church stands the priory’s medieval tithe barn, where the tenants of the monks brought their tithes.[[cite:abp-mw-site,abp-ch-barn]] "
        "After the Dissolution it served as a theatre in the seventeenth century and even as a discotheque in the "
        "twentieth, until the church took it back and conserved it in 2002.[[cite:abp-ch-barn]]",
        "Today it holds the Abergavenny Tapestry, designed by Susie Martin and stitched by more than sixty local volunteers "
        "to mark the year 2000. The stitching alone took three years and ten months, in the Lewis Chapel of the priory, with "
        "more than four hundred shades of wool, and the finished work is 24 feet wide. It tells a thousand years of the "
        "town’s story, from St Benedict and the founding of the priory to the Jesse, Owain Glyndŵr in 1404, and Sir Harry "
        "Llewellyn and Foxhunter, the Olympic champions of 1952.[[cite:abp-ch-barn]]",
        "The priory church is usually open from 10 am to 2 pm, Monday to Saturday. If you are making a special trip, the "
        "church asks you to call 01873 858787 first. For the tapestry exhibition, check the Tithe Barn’s own visitor "
        "information.[[cite:abp-ch-visit,abp-barn-visit]]",
        "St Mary’s began as the chapel of a Norman castle, given by Hamelin to the monks of Le Mans. It outlived its French "
        "monks, the fire of the Glyndŵr rising and the closing of the monasteries, and it became the church of the town. In "
        "its chapels lie the lords of Abergavenny and the family of Dafydd Gam, the star of Abergavenny beside the Blue "
        "Knight of Gwent, and the sons who carried the name Herbert to an earldom; beneath the new window the Jesse still lies, "
        "and the saints of Wales shine in the glass above him.[[cite:abp-cadw-church,t1224f7-pc-angel,abp-ch-jesse]]",
        "-> town-abergavenny.html | Abergavenny, the town",
        "-> place-abergavenny-castle.html | Abergavenny Castle, Hamelin’s castle beside the priory",
        "-> battle-abergavenny.html | Abergavenny, 1175: Seisyll ap Dyfnwal and the men of Gwent",
        "-> person-william-ap-thomas.html | Sir William ap Thomas, the Blue Knight of Gwent",
        "-> person-dafydd-gam.html | Dafydd Gam, father of Gwladys",
        "-> person-william-herbert.html | William Herbert of Raglan, Earl of Pembroke",
        "-> person-william-herbert-earl-of-pembroke.html | William Herbert, earl of the second creation",
        "-> person-guto-r-glyn.html | Guto’r Glyn, poet of the Herberts",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi, who mourned Gwladys",
        "-> battle-agincourt.html | Agincourt, where Dafydd Gam fell",
        "-> battle-edgecote.html | Edgecote, 1469",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-tretower.html | Tretower, home of the Vaughans",
        "-> place-llanthony.html | Llanthony Priory, up the Vale of Ewyas",
        "-> place-tintern.html | Tintern Abbey, where the earl was buried",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Priordy’r Santes Fair yng nghanol y Fenni, dafliad carreg o’r castell a roddodd ei ddechrau i’r dref. Hamelin "
        "de Ballon, arglwydd Normanaidd cyntaf y Fenni, a’i sefydlodd yn dŷ i fynaich Benedictaidd, yn gell i abaty Sant "
        "Vincent yn Le Mans, a phan aeth y mynaich daeth eu heglwys fawr yn eglwys blwyf y dref. Ynddi mae un o’r casgliadau "
        "gorau o feddrodau a delwau yng Nghymru: arglwyddi’r Fenni, Syr Wiliam ap Thomas a Gwladys, merch Dafydd Gam, yr "
        "Herbertiaid a ddaeth ohonynt, a ffigur pren mawr Jesse.[[cite:abp-mw-site,abp-cadw-church]]",
        "|| Enw Saesneg | St Mary’s Priory, Abergavenny[[cite:abp-mw-site]]",
        "|| Sefydlu | tua 1087–1100, gan Hamelin de Ballon[[cite:abp-mw-found,abp-cadw-church]]",
        "|| Urdd | Mynaich Benedictaidd, cell i Sant Vincent, Le Mans[[cite:abp-mw-site]]",
        "|| Diddymu | 5–6 Medi 1536[[cite:abp-mw-dissol]]",
        "|| Yr eglwys heddiw | Eglwys blwyf y Santes Fair, rhestredig Gradd I[[cite:abp-cadw-church]]",
        "|| Ei thrysorau | Ffigur Jesse, beddrodau’r Hastings a’r Herbertiaid[[cite:abp-cadw-church,g09-nct-abg]]",
        "## Lle mae Dwy Afon yn Cwrdd",
        "Cymer y Fenni ei henw o gymer y Gafenni ac afon Wysg, fel yr eglurodd Gerallt Gymro.[[cite:abp-mw-site]] Hon oedd "
        "Gobannium y Rhufeiniaid, ac mae’r dref yn gorwedd lle daw’r mynyddoedd i ben, rhwng y Blorens, Pen-y-fâl a’r "
        "Ysgyryd.[[cite:t1224f7-lewis-abergavenny,abp-coxe]] Roedd yn borth naturiol rhwng cymoedd Gwent a thiroedd "
        "Brycheiniog, a chododd y Normaniaid a ddaeth yma ddiwedd yr unfed ganrif ar ddeg gastell i’w ddal.[[cite:abp-cadw-church]]",
        "Hamelin, mab Dru de Baladun, a ddaeth i Loegr gyda Gwilym Goncwerwr, oedd arglwydd cyntaf Gwent Uwch Coed, ac ef a "
        "gododd y castell yn y Fenni. Bu farw yn nheyrnasiad Gwilym Rufus a’i gladdu yn y priordy a sefydlodd, a chan nad "
        "oedd ganddo blant, gadawodd y castell a’r tiroedd i’w nai Brian de Wallingford.[[cite:abp-hoare-hamelin]]",
        "## Rhodd Hamelin i Le Mans",
        "Roedd Hamelin yn gymwynaswr i abaty mawr Sant Vincent yn Le Mans, ym Maine. Tua 1087 hyd 1100 rhoddodd i’r abaty "
        "gapel ei gastell yn y Fenni gyda thiroedd, a gosododd ei siarter ar allor eglwys yr abaty i selio’r rhodd. Rhoddodd "
        "i’r mynaich dir i’w tai, eu gerddi, eu perllannau a’u gwinllannoedd, tref fechan iddynt eu hunain, popty, dŵr i "
        "felin, yr hawl i bysgota yn ei ddyfroedd, eglwys a thir i ddeg aradr, fel y gallai’r priordy newydd fyw o’i "
        "adnoddau ei hun.[[cite:abp-mw-found]] Gyda’i frawd Winibald ychwanegodd eglwysi a degymau yng Ngwent Uwch Coed, yn eu "
        "plith eglwys Santes Helen, ac eglwysi yn Lloegr, ond Hamelin a gyfrifai’r mynaich yn sylfaenydd bob amser.[[cite:abp-mw-found]]",
        "Cell i abaty Ffrengig oedd y priordy, ac am ddwy ganrif deuai ei fynaich o Le Mans. Yn nheyrnasiad Harri II "
        "cadarnhaodd William de Braose, arglwydd y Fenni, roddion yr arglwyddi o’i flaen ac ychwanegu atynt, fel y gallai’r "
        "gell fach ddod yn gwfaint llawn; yn gyfnewid talai £5 7s y flwyddyn i’w fam-dŷ.[[cite:abp-mw-found]] Rhoddodd William "
        "de Braose diweddarach, yn nheyrnasiad y Brenin John, ddegwm popeth a dreulid yn ei gastell i’r mynaich, o fara, gwin, "
        "cwrw, seidr, cig, pysgod, halen, mêl, cŵyr a gwêr, ar yr amod bod mynaich Sant Vincent yn gweddïo bob dydd dros "
        "eneidiau Harri I, William a Maud ei wraig.[[cite:abp-coxe]]",
        "## Castell a Phriordy",
        "Tyfodd y priordy a’r castell gyda’i gilydd, ac arglwyddi’r castell oedd noddwyr y mynaich. Nid cymdogion hawdd i’r "
        "Cymry oeddent. Yn 1175 denodd William de Braose dri thywysog Cymreig ac arweinwyr eraill Gwent i wledd yn y castell "
        "a’u lladd, trosedd y mae’r dref yn ei chofio o hyd.[[cite:abp-ch-monuments]] Ni fynnai Gerallt Gymro, a aeth drwy’r "
        "Fenni, gofnodi holl greulonderau’r blynyddoedd hynny, ac adroddodd yn hytrach sut y cipiodd meibion ac wyrion y "
        "meirw y castell yn ôl liw nos saith mlynedd yn ddiweddarach.[[cite:abp-hoare-hamelin]]",
        "Daliai’r priordy ei hun 241 erw a dwy felin tua 1291, a deuai’r rhan fwyaf o’i incwm o £51 17s 10½c o’r eglwysi "
        "a’r degymau a feddai.[[cite:abp-mw-site]] Wedi i’r Brenin John golli Normandi a Maine tua 1204 aeth y ffordd i Le "
        "Mans yn anos, a phan dorrodd rhyfel â Ffrainc yn 1294 cymerodd y Goron y priordy yn dŷ estron.[[cite:abp-mw-found,abp-mw-site]] "
        "Trefnodd John de Hastings, arglwydd y Fenni a noddwr y tŷ, cyn ei farw yn 1325, i Saeson gymryd lle’r mynaich "
        "Ffrengig.[[cite:abp-mw-site]]",
        "## Arglwyddi’r Fenni mewn Carreg a Phren",
        "Mae’r arglwyddi hynny’n gorwedd yn yr eglwys o hyd. Y gofeb hynaf yw delw dywodfaen Eva de Braose, o ganol y "
        "drydedd ganrif ar ddeg; mae fleurs-de-lis y Cantilupe ar ei tharian, gan mai gwraig William de Cantilupe oedd hi, a "
        "chredir bod ei beddrod bach yn dal ei chalon.[[cite:abp-cadw-church,abp-ch-monuments,g09-nct-abg]] Drwy Eva aeth yr "
        "arglwyddiaeth i’r Cantilupe, ac ar farw eu mab George yn 1273 aeth i’w nai, John de Hastings.[[cite:abp-ch-monuments,abp-coxe]]",
        "John de Hastings, a fu farw yn 1325, a wnaeth fwy na neb i ailgodi eglwys y priordy yn y bedwaredd ganrif ar ddeg. "
        "Gorwedd ei ddelw bren fawr, gerfiedig a lliwgar, â’i goesau wedi’u croesi a’i draed ar lew; am flynyddoedd lawer "
        "tybid mai George de Cantilupe ydoedd, ac mae’n gorwedd bellach ar feddrod newydd a godwyd â phaneli o’i feddrod "
        "gwreiddiol, a safai gynt yng nghanol y côr.[[cite:abp-cadw-church,abp-ch-monuments]] Mae cloch o 1308, a gedwir yng "
        "nghorff yr eglwys, yn dwyn y geiriau ‘Boed i gloch John bara flynyddoedd lawer’, ac efallai ei bod yn un o’i "
        "roddion.[[cite:abp-ch-bells]] Gerllaw mae delw fach o arglwyddes o deulu Hastings, ei wraig Margaret yn ôl y gred, ac "
        "yng Nghapel Herbert Syr Lawrence Hastings a Syr William de Hastings, a fu farw ill dau yn 1348; ymladdodd Syr "
        "Lawrence yn Sluys ac yn Crécy.[[cite:abp-ch-monuments,abp-cadw-church]]",
        "## Tân, Adfer ac Annibyniaeth",
        "Cyrhaeddodd gwrthryfel Owain Glyndŵr y Fenni yn 1404.[[cite:abp-cadw-church,abp-ch-barn]] Llosgwyd adeiladau’r "
        "priordy a dinistriwyd ei lyfrau a’i addurniadau, a chan fod llyfrau gwasanaeth Le Mans wedi mynd, caniataodd y Pab "
        "i’r mynaich ganu’r Gwasanaeth yn null Salisbury. Aeth rhai mynaich adref i Le Mans, ac yn 1411 cafodd y Prior "
        "William ganiatâd y brenin i dri mynach o Le Mans ymuno â’r gymuned.[[cite:abp-mw-1405]] Noda Cadw ei bod yn dra "
        "thebyg i waith trwsio mawr ar yr eglwys ddilyn.[[cite:abp-cadw-church]]",
        "Tua 1417 daeth Robert Eton, mynach o Christ Church, Caergaint, yn brior ac adfer ffawd y tŷ, ac yn 1428 rhoddodd y "
        "Pab Martin V faddeueb i bawb a ymwelai â’r eglwys ar ŵyl Dyrchafael y Groes ac a roddai elusen at ei thrwsio.[[cite:abp-mw-site]] "
        "Yn 1441 daeth y Fenni’n briordy annibynnol â’i gymuned Seisnig ei hun.[[cite:abp-mw-site]] Perthyn yr adeilad sy’n "
        "sefyll heddiw, gyda’r rhan fwyaf o’i dŵr canol, yn bennaf i’r blynyddoedd rhwng diwedd y drydedd ganrif ar ddeg a "
        "diwedd y bedwaredd ganrif ar ddeg; nid oes dim o eglwys Normanaidd Hamelin ar ôl uwchben y ddaear.[[cite:abp-cadw-church]]",
        "## Syr Wiliam ap Thomas a Gwladys",
        "Yng nghanol Capel Herbert gorwedd beddrod alabastr Syr Wiliam ap Thomas o Raglan a’i wraig Gwladys.[[cite:abp-coxe,abp-cadw-church]] "
        "Ymladdodd Syr Wiliam yn Agincourt yn 1415, lle syrthiodd tad Gwladys, Dafydd Gam, a’i gŵr cyntaf, Syr Roger Vaughan. "
        "Fe’i hurddwyd yn farchog yn 1426 a’i alw’n Farchog Glas Gwent o liw ei arfwisg; wedi rhyfeloedd Ffrainc cododd "
        "Gastell Rhaglan.[[cite:t1224f7-pc-angel,abp-coxe]] Fel stiward y Fenni i arglwyddi Beauchamp cadwai dŷ yn y dref, ac "
        "roedd yn un o noddwyr cyntaf y bardd Guto’r Glyn. Bu farw yn 1445 a’i gladdu yn eglwys y priordy, lle gellir gweld "
        "ei fedd o hyd.[[cite:rg-gg-wat]]",
        "Gorwedd yntau mewn arfwisg lawn, ei draed ar lew. Gorwedd Gwladys wrth ei ochr mewn gŵn tyn a mantell lac, ei "
        "chlustog yn cael ei dal gan ddau angel bach a dau gi wrth ei thraed, ac ar ochrau’r beddrod saif ffigurau alabastr "
        "bach yn dal sgroliau, gyda’r Cyfarchiad yn y pen dwyreiniol.[[cite:abp-coxe]] Cedwir angel alabastr o tua 1450 a "
        "berthynai gynt i’r beddrod hwn yn Amgueddfa’r Fenni.[[cite:t1224f7-pc-angel]] Bu farw Gwladys yn 1454, ac mae "
        "marwnad Lewys Glyn Cothi iddi yn ei galw’n ‘seren y Fenni’.[[cite:t1224f7-pc-angel]]",
        "Drwy Gwladys, fel yr ysgrifennodd J. E. Lloyd, Dafydd Gam oedd hynafiad yr Herbertiaid i gyd.[[cite:bt3-gam-dwb]] Ei "
        "mab o’i phriodas gyntaf, Syr Roger Vaughan, oedd y cyntaf o Fychaniaid Tretŵr.[[cite:g27-dwb-vaughantretower]] "
        "Cymerodd ei meibion o Syr Wiliam yr enw Herbert. Daeth yr hynaf, William Herbert, yn iarll Penfro yn 1468, a galwodd Guto’r Glyn arno i fod yn arweinydd i’r genedl gyfan.[[cite:gl-herbert-dwb]]",
        "## Herbertiaid Coldbrook ac Ewias",
        "Y mab ieuengaf oedd Syr Richard Herbert o Coldbrook, y safai ei dŷ ger y Fenni. Roedd yn ŵr tal a chryf iawn, a "
        "safodd gyda’i frawd dros Edward IV yn Rhyfeloedd y Rhosynnau.[[cite:abp-coxe]] Ym mis Gorffennaf 1469 arweiniodd y "
        "brodyr eu byddin o Gymry yn erbyn lluoedd iarll Warwick yn Edgecote, ger Banbury. Ysgrifennodd yr Arglwydd Herbert o "
        "Cherbury i Syr Richard fynd ddwywaith drwy rengoedd y gelyn â’i fwyell ryfel. Collwyd y frwydr, daliwyd y brodyr, a "
        "thorrwyd pennau’r ddau.[[cite:abp-coxe,gl-herbert-dwb]] Galarodd beirdd Cymru’r dydd am y gorchfygiad fel trychineb i’r "
        "genedl.[[cite:gl-herbert-dwb]]",
        "Gorwedd Syr Richard gyda’i wraig Margaret, merch Syr Thomas ap Gruffudd, dan feddrod alabastr wrth ymyl un ei dad, ei "
        "ben yn gorffwys ar ysgub o saethau, ei arwydd.[[cite:abp-coxe,abp-cadw-church]] Gofynnodd yr iarll ei hun yn ei "
        "ewyllys am gael ei gladdu yn y priordy rhwng beddrod ei dad a’r gangell, ond yn Nhyndyrn y’i claddwyd.[[cite:abp-coxe]]",
        "Y beddrod cyfoethocaf oll yw un Syr Richard Herbert o Ewias, mab yr iarll, a fu farw yn 1510. Gorwedd ei ddelw mewn "
        "arfwisg mewn cilfach fwaog, a’r tu ôl iddi mae cerfiad o’r Forwyn yn esgyn i’r nef, gyda Syr Richard a’i wraig "
        "Margaret, merch Syr Mathew Cradock o Abertawe, yn penlinio islaw gyda’u plant.[[cite:abp-coxe,abp-cadw-church]] Fe’i "
        "magwyd gyda’r Harri Tudur ifanc yn Rhaglan a’i helpu pan ddaeth yn ôl i Gymru i ennill y goron.[[cite:abp-ch-monuments]] "
        "Daeth ei fab William Herbert yn iarll cyntaf Penfro o’r ail greadigaeth.[[cite:abp-dwb-pembroke]]",
        "## Y Jesse",
        "Trysor mwyaf yr eglwys yw’r Jesse, ffigur mwy na maint bywyd o dad y Brenin Dafydd, wedi’i gerfio o un darn o dderw "
        "yn y bymthegfed ganrif.[[cite:abp-ch-jesse,abp-cadw-church]] Ef oedd "
        "gwreiddyn yr hyn a fu unwaith yn Goeden Jesse fawr yn dangos llinach Crist o Jesse, a gwaith heb ddim tebyg iddo ym "
        "Mhrydain.[[cite:g09-nct-abg]] Dyma’r unig ffigur Jesse o bren yn y Deyrnas Unedig. Credir bod y goeden a godai o’i "
        "ystlys, a liwiwyd yn llachar gynt ac a goronwyd â Mair, y Baban Iesu a Christ mewn gogoniant, rhwng 25 a 30 "
        "troedfedd o uchder.[[cite:abp-ch-jesse]] Geilw Cadw ef yn brin dros ben, wedi’i gerfio’n fedrus iawn.[[cite:abp-cadw-church]] "
        "Pan welodd William Coxe ef yn 1801, tybiodd mai Sant Christoffer oedd y ffigur barfog anferth.[[cite:abp-coxe]]",
        "Uwchben y Jesse bellach mae ffenestr gan Helen Whittaker, a gysegrwyd yn 2016 er cof am Jeremy Winston, ficer y Fenni "
        "am ddeunaw mlynedd. O amgylch y Forwyn a’r Baban mae’n dangos saint Cymru: Gildas, Beuno, Gwenfrewi, Padarn, Non a "
        "Theilo, gyda Dewi Sant, nawddsant Cymru, yng nghanol y rhwyllwaith.[[cite:abp-ch-jesse]]",
        "## Y Diddymu",
        "Ar 12 Medi 1534 derbyniodd y Prior William Marley y brenin yn ben ar yr Eglwys, a rhoddodd y Valor Ecclesiasticus yn "
        "1535 incwm y priordy yn £129.[[cite:abp-mw-dissol]] Archwiliwyd y tŷ ar 7 Mehefin 1536 a’i ddiddymu ar 5 a 6 Medi, pan "
        "oedd pedwar mynach yn byw yno gyda’u prior; cafodd William Marley bensiwn o £9.[[cite:abp-mw-dissol,abp-coxe]]",
        "Cadwodd y dref yr eglwys. Hyd hynny Sant Ioan oedd eglwys y plwyf, ond yn 1536 daeth y Santes Fair yn eglwys y Fenni, "
        "a daeth Sant Ioan yn Ysgol Ramadeg y Brenin Harri VIII.[[cite:abp-cadw-church]] Prynodd y plwyfolion bedair cloch "
        "eglwys y priordy, 45.5 canpwys i gyd.[[cite:abp-ch-bells]] Unwyd adeiladau’r mynaich, i’r de o’r eglwys, â chorff yr "
        "eglwys a’u troi’n dŷ; ychydig ohonynt sydd ar ôl heddiw.[[cite:abp-coxe,abp-mw-site]]",
        "## Dr David Lewis a’r Beddrodau Diweddarach",
        "Parhaodd yr eglwys i gasglu cofebau. Yng Nghapel Lewis gorwedd Dr David Lewis, mab Syr Lewis ap John, ficer y Fenni, "
        "a gymerodd enw cyntaf ei dad yn null y Cymry. Roedd yn un o sylfaenwyr Coleg Iesu, Rhydychen, a’i brifathro cyntaf, "
        "yn farnwr yn Uchel Lys y Morlys ac yn aelod seneddol dros Sir Fynwy yn 1554.[[cite:abp-ch-monuments]] Bu farw yn "
        "Llundain ar 27 Ebrill 1584 a’i ddwyn adref i’w gladdu ar 24 Mai dan y beddrod a gododd yn ei oes, wedi’i naddu o un "
        "garreg ag angor am ei swydd.[[cite:abp-coxe,abp-cadw-church]] Yng Nghapel Herbert hefyd mae Andrew Powell, a fu farw "
        "yn 1631, a William Baker, a fu farw yn 1648, pob un gyda’i wraig.[[cite:abp-cadw-church]]",
        "## Adfer yr Eglwys",
        "Adferwyd yr eglwys yn 1828–9, pan dynnwyd hen arcêd corff yr eglwys i lawr i greu neuadd bregethu ag orielau; "
        "ailgododd Thomas Nicholson o Henffordd gorff yr eglwys a’r eil ogleddol ac ychwanegu’r porth gorllewinol yn 1881–2, "
        "ac adferodd E. A. Johnson y côr, y gangell a’r capeli yn 1896.[[cite:abp-cadw-church]] Mae seddau côr y mynaich yn "
        "perthyn i gyfnod y Prior Wynchester, rhwng 1493 a 1516, ac mae’r bedyddfaen yn bowlen Normanaidd.[[cite:abp-cadw-church,abp-ch-monuments]] "
        "Rhwng 1994 a 1998 adferwyd beddrodau Capel Herbert a’u gosod yn ôl yn eu lleoedd canoloesol, ac mae Cadw yn rhestru’r "
        "eglwys yn Radd I am ei chasgliad o gofebau o bwys cenedlaethol, grŵp mor gain ac amrywiol ag a welir yn unman.[[cite:abp-cadw-church]]",
        "## Yr Ysgubor Ddegwm a’r Tapestri",
        "Wrth ymyl yr eglwys saif ysgubor ddegwm ganoloesol y priordy, lle deuai tenantiaid y mynaich â’u degwm.[[cite:abp-mw-site,abp-ch-barn]] "
        "Wedi’r Diddymu bu’n theatr yn yr ail ganrif ar bymtheg a hyd yn oed yn ddisgo yn yr ugeinfed, nes i’r eglwys ei "
        "chymryd yn ôl a’i diogelu yn 2002.[[cite:abp-ch-barn]]",
        "Heddiw mae’n cadw Tapestri’r Fenni, a gynlluniwyd gan Susie Martin ac a bwythwyd gan dros drigain o wirfoddolwyr lleol "
        "i nodi’r flwyddyn 2000. Cymerodd y pwytho’n unig dair blynedd a deg mis, yng Nghapel Lewis y priordy, gyda dros "
        "bedwar cant o liwiau gwlân, ac mae’r gwaith gorffenedig yn 24 troedfedd o led. Mae’n adrodd mil o flynyddoedd o hanes "
        "y dref, o Sant Bened a sefydlu’r priordy hyd y Jesse, Owain Glyndŵr yn 1404, a Syr Harry Llewellyn a Foxhunter, "
        "pencampwyr Olympaidd 1952.[[cite:abp-ch-barn]]",
        "Mae eglwys y priordy ar agor fel arfer rhwng 10 y bore a 2 y prynhawn, o ddydd Llun i ddydd Sadwrn. Os ydych yn "
        "gwneud taith arbennig, mae’r eglwys yn gofyn ichi ffonio 01873 858787 yn gyntaf. Am arddangosfa’r tapestri, "
        "edrychwch ar wybodaeth yr Ysgubor Ddegwm i ymwelwyr.[[cite:abp-ch-visit,abp-barn-visit]]",
        "Dechreuodd y Santes Fair yn gapel castell Normanaidd, a roddodd Hamelin i fynaich Le Mans. Goroesodd ei mynaich "
        "Ffrengig, tân gwrthryfel Glyndŵr a chau’r mynachlogydd, a daeth yn eglwys y dref. Yn ei chapeli gorwedd arglwyddi’r "
        "Fenni a theulu Dafydd Gam, seren y Fenni wrth ochr Marchog Glas Gwent, a’r meibion a ddygodd yr enw Herbert i "
        "iarllaeth; dan y ffenestr newydd mae’r Jesse’n dal i orwedd, a saint Cymru’n disgleirio yn y gwydr uwch ei ben.[[cite:abp-cadw-church,t1224f7-pc-angel,abp-ch-jesse]]",
        "-> town-abergavenny.html | Y Fenni, y dref",
        "-> place-abergavenny-castle.html | Castell y Fenni, castell Hamelin wrth ymyl y priordy",
        "-> battle-abergavenny.html | Y Fenni, 1175: Seisyll ap Dyfnwal a gwŷr Gwent",
        "-> person-william-ap-thomas.html | Syr Wiliam ap Thomas, Marchog Glas Gwent",
        "-> person-dafydd-gam.html | Dafydd Gam, tad Gwladys",
        "-> person-william-herbert.html | William Herbert o Raglan, iarll Penfro",
        "-> person-william-herbert-earl-of-pembroke.html | William Herbert, iarll yr ail greadigaeth",
        "-> person-guto-r-glyn.html | Guto’r Glyn, bardd yr Herbertiaid",
        "-> person-lewys-glyn-cothi.html | Lewys Glyn Cothi, a alarodd am Gwladys",
        "-> battle-agincourt.html | Agincourt, lle syrthiodd Dafydd Gam",
        "-> battle-edgecote.html | Edgecote, 1469",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> place-tretower.html | Tretŵr, cartref y Fychaniaid",
        "-> place-llanthony.html | Priordy Llanddewi Nant Hodni, i fyny Dyffryn Ewias",
        "-> place-tintern.html | Abaty Tyndyrn, lle claddwyd yr iarll",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
