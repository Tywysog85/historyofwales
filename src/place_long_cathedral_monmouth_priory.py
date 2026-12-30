"""Monmouth Priory, the Benedictine priory of St Mary at Monmouth, Priordy’r Santes Fair, Trefynwy: the ten-minute page,
one of the abbeys (Ifan, 27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format
as src/place_long.py; the place id is "monmouth-priory" (a new place: it still needs its line in src/places2.py, its
card in src/churches.py and a picture in src/pictures.py). The town has its own page, town-monmouth.html; this page tells
the priory, its church of St Mary (now the parish church) and the Priory on Priory Street with Geoffrey's window.

New sources, prefix mmp- (read 30 Dec 2026): Monastic Wales, site 9 (Monmouth) with its event records 48, 49, 50, 52,
53, 54, 359, 360, 361, 526, 527, 528 and 681; Cadw's listed-building reports 2784 (the church of St Mary) and 2323 (the
Priory, Priory Street); William Coxe, An Historical Tour in Monmouthshire (1801), chapter 31, pp. 290–295; Samuel Lewis,
A Topographical Dictionary of England (1848), "Monmouth" (Monmouthshire stands in his England volumes). Earlier keys
reused: cf-guco-dwb-geoffrey, cf-gisc-geoffrey, f11b-guy-vesp, saints-vesp.
Middle way: the founding is given as about 1075–1086 (Cadw c. 1075; Monastic Wales: confirmed by the Conqueror before
his death in 1086). Geoffrey's link with the priory is told as the sources give it: the Dictionary of Welsh Biography
(brought up at Monmouth), Coxe's tradition (born in the town, educated in the monastery, the room shown as his library)
and Lewis (a native who lived many years in the convent). No source could be found tying the Bern manuscript of the
History to Monmouth, so it is left out. The sanctuary killing of 1309 and Prior Evesham's debts are left out."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_CADW_BY = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="

CITES["mmp-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Monmouth (Priory), Benedictine",
    _MW_BY[0], _MW_BY[1],
    "Wihenoc (Guiethenauc), lord of Monmouth, granted the church of St Cadoc and other endowments to the abbey of St "
    "Florent de Saumur (Anjou) to establish an alien priory; during monastic times the nave of the priory church served as "
    "the parish church and was divided from the monks’ choir by a screen; the medieval remains of the priory church are "
    "kept in the parish church of St Mary, rebuilt in the eighteenth century; the conventual buildings were restored with "
    "the help of a Heritage Lottery grant; dedicated to the Blessed Virgin Mary and St Florent; mother house St Florent de "
    "Saumur; owned by the Representative Body of the Church in Wales and a community building.",
    "Rhoddodd Wihenoc (Guiethenauc), arglwydd Trefynwy, eglwys Sant Cadog a gwaddol arall i abaty Sant Florent yn Saumur "
    "(Anjou) i sefydlu priordy estron; yn oes y mynachod roedd corff eglwys y priordy’n eglwys plwyf, wedi’i rannu oddi wrth "
    "gôr y mynachod gan sgrîn; cedwir olion canoloesol eglwys y priordy yn eglwys blwyf y Santes Fair, a ailgodwyd yn y 18fed "
    "ganrif; adferwyd adeiladau’r mynachod gyda grant Loteri Treftadaeth; cysegrwyd i’r Forwyn Fair ac i Sant Florent.",
    url=_MW + "site/9")

CITES["mmp-mw-found"] = src(
    "Monastic Wales: the foundation and dedication", "Monastic Wales: y sefydlu a’r cysegru",
    "Event detail for site: Monmouth, c. 1080: Foundation; 1101: Dedication",
    _MW_BY[0], _MW_BY[1],
    "William the Conqueror confirmed the endowment of the priory before his death in 1086 (event 48). The new church was "
    "completed about 1101 and dedicated by Bishop Hervey of Bangor in the presence of the lords of Abergavenny and Monmouth "
    "(Hamelin de Ballon and William fitz Baderon), Abbot William of St Florent and seven monks of the abbey; Abbot Serlo of "
    "Gloucester also attended with several of his monks, and Theoderic, a monk of Cormeilles (event 50).",
    "Cadarnhaodd Gwilym Goncwerwr waddol y priordy cyn ei farw yn 1086 (digwyddiad 48). Gorffennwyd yr eglwys newydd tua "
    "1101 a’i chysegru gan yr Esgob Hervey o Fangor ym mhresenoldeb arglwyddi’r Fenni a Threfynwy (Hamelin de Ballon a "
    "William fitz Baderon), yr Abad William o Sant Florent a saith o fynaich yr abaty; daeth yr Abad Serlo o Gaerloyw hefyd "
    "gyda rhai o’i fynaich, a Theoderic, mynach o Cormeilles (digwyddiad 50).",
    url=_MW + "event/50")

CITES["mmp-mw-lands"] = src(
    "Monastic Wales: lands and churches", "Monastic Wales: tiroedd ac eglwysi",
    "Event detail for site: Monmouth, 1291: Wealth; 1234: Compensation; c. 1200: Proposal to found a daughter-house",
    _MW_BY[0], _MW_BY[1],
    "Taxatio of 1291: 480 acres of arable land, assized rents of £14 6s 8d and court revenue of 10s; Wihenoc of Monmouth "
    "and William fitz Baderon granted the community seven burgesses in their market; the priory drew pensions from eight "
    "churches and was rector of others: in the diocese of Llandaff Rockfield (£2 10s), Wonastow (£2) and "
    "Llangattock-Vibon-Avel (£5 18s); in the diocese of Worcester Taddington, Stretton Asperton and Longhope; in Hereford "
    "Monmouth, Dixton, Goodrich Castle and Llanrothal; at the end of the thirteenth century its spiritualities were "
    "estimated at £62 19s 2d and its temporalities at £22 19s 6d, just under £86 in all (event 359). In the war between "
    "Henry III and Richard Marshal the monks’ church of St Thomas was burnt, and Henry III granted the prior thirteen oaks "
    "from the Forest of Dean to repair it (event 360). About 1200 Walter de Lacy (died 1241), with the consent of his wife "
    "Margaret, granted St Florent and the priory five carucates of land at ‘Radebanc’ for a daughter house, which was "
    "never founded (event 361).",
    "Taxatio 1291: 480 erw o dir âr, rhenti o £14 6s 8c ac incwm llys o 10s; rhoddodd Wihenoc a William fitz Baderon "
    "saith bwrdais yn eu marchnad i’r gymuned; derbyniai’r priordy bensiynau o wyth eglwys ac roedd yn rheithor eraill: yn "
    "esgobaeth Llandaf Llanoronwy, Llanwarw a Llangatwg Feibion Afel; yn esgobaeth Caerwrangon Taddington, Stretton "
    "Asperton a Longhope; yn Henffordd Trefynwy, Llanddingad, Castell Goodrich a Llanrhyddol; ei eiddo ysbrydol £62 19s 2c, "
    "tymhorol £22 19s 6c, ychydig dan £86. Llosgwyd eglwys Sant Tomos yn rhyfel Harri III a Richard Marshal, a rhoddodd "
    "Harri III dair derwen ar ddeg o Fforest y Ddena i’w hatgyweirio. Tua 1200 rhoddodd Walter de Lacy (m. 1241), gyda "
    "chaniatâd ei wraig Margaret, bum carucad o dir yn ‘Radebanc’ ar gyfer tŷ merch na sefydlwyd erioed.",
    url=_MW + "event/359")

CITES["mmp-mw-hard"] = src(
    "Monastic Wales: hard times and pilgrims", "Monastic Wales: dyddiau caled a phererinion",
    "Event detail for site: Monmouth, 1264: Financial problems; 1279: Indulgences; 1315: Impoverishment; 1398: Papal indulgence",
    _MW_BY[0], _MW_BY[1],
    "In 1264 Geoffrey Moreteau, a capable monk of St Florent, was sent to Monmouth as prior to mend its finances (event "
    "526); in 1279 Bishop Thomas de Cantilupe of Hereford issued an indulgence to all who visited the priory church of St "
    "Mary and prayed there (event 527); about 1315 the abbot of St Florent doubted that he could keep a full convent at "
    "Monmouth (event 528); in 1398 Boniface IX granted an indulgence to pilgrims who visited the priory on great feasts, on "
    "the feast of its dedication and on the feast of the relics, when Prior Thomas said that Monmouth had many saints’ "
    "relics, pieces of the True Cross, the winding sheet and other fragments of Christ’s garments, and relics from the Holy "
    "Sepulchre (event 52).",
    "Yn 1264 anfonwyd Geoffrey Moreteau, mynach galluog o Sant Florent, i Drefynwy’n brior i adfer ei gyllid; yn 1279 "
    "rhoddodd yr Esgob Thomas de Cantilupe o Henffordd faddeueb i bawb a ymwelai ag eglwys y priordy ac a weddïai yno; "
    "tua 1315 amheuai abad Sant Florent a allai gadw cwfaint llawn yn Nhrefynwy; yn 1398 rhoddodd Boniffas IX faddeueb i "
    "bererinion a ymwelai â’r priordy ar y gwyliau mawr, ar ŵyl ei gysegru ac ar ŵyl y creiriau, pan ddywedodd y Prior "
    "Thomas fod gan Drefynwy lawer o greiriau’r saint, darnau o’r Wir Groes, yr amdo a rhannau eraill o wisgoedd Crist, a "
    "chreiriau o’r Bedd Sanctaidd.",
    url=_MW + "event/52")

CITES["mmp-mw-1403"] = src(
    "Monastic Wales: the rising and independence", "Monastic Wales: y gwrthryfel a’r annibyniaeth",
    "Event detail for site: Monmouth, 1403: Destruction; 1415: Independence",
    _MW_BY[0], _MW_BY[1],
    "The priory suffered losses during Owain Glyndŵr’s rising: a number of its tithe holdings in Herefordshire were "
    "destroyed, and on account of the damage the Crown exempted the community from paying taxes (event 53). In 1415 "
    "Monmouth became independent and continued as a denizen priory; like Chepstow, Abergavenny and Goldcliff it became a "
    "native priory with an independent English community (event 54).",
    "Collodd y priordy yn ystod gwrthryfel Owain Glyndŵr: dinistriwyd rhai o’i ddegymau yn Swydd Henffordd, ac oherwydd y "
    "difrod rhyddhaodd y Goron y gymuned rhag talu trethi (digwyddiad 53). Yn 1415 daeth Trefynwy’n annibynnol a pharhau’n "
    "briordy brodorol; fel Cas-gwent, y Fenni a Goldcliff daeth yn briordy gyda chymuned Seisnig annibynnol (digwyddiad 54).",
    url=_MW + "event/53")

CITES["mmp-mw-dissol"] = src(
    "Monastic Wales: the Dissolution", "Monastic Wales: y Diddymu",
    "Event detail for site: Monmouth, c. 1531: Deprivation; c. 1536: Dissolution",
    _MW_BY[0], _MW_BY[1],
    "In November 1531 the priory’s ruinous state was reported and the bishop of Hereford held an inquiry; the prior was "
    "deprived on 16 March 1534 and a new prior appointed (event 681). The exact date of the suppression is not known, but "
    "the house was still functioning at the start of June 1536 and the decision to close it had been taken by the end of "
    "that month; on 21 June Rowland Lee, president of the Council of the Marches, visited and considered using the "
    "priory’s timber and stone to rebuild Monmouth Castle, though in the event they were not used; the community was then "
    "a prior and one monk, with an income of about £56; its goods were sold on 28 February 1537 and the house granted to "
    "Richard Price and Thomas Perry; the church was stripped of lead, the parishioners kept using it, and a wall was built "
    "to close off the east end where the monks’ choir had been (event 49).",
    "Yn Nhachwedd 1531 adroddwyd bod y priordy’n adfeiliedig a chynhaliodd esgob Henffordd ymchwiliad; diswyddwyd y prior ar "
    "16 Mawrth 1534 a phenodi un newydd. Nid yw union ddyddiad y diddymu’n hysbys, ond roedd y tŷ’n dal i weithio ddechrau "
    "Mehefin 1536 a’r penderfyniad i’w gau wedi’i wneud erbyn diwedd y mis; ar 21 Mehefin ymwelodd Rowland Lee, llywydd "
    "Cyngor y Mers, gan ystyried defnyddio coed a cherrig y priordy i ailgodi Castell Trefynwy, ond ni wnaed hynny; prior "
    "ac un mynach oedd yno, gydag incwm o tua £56; gwerthwyd ei nwyddau ar 28 Chwefror 1537 a rhoi’r tŷ i Richard Price a "
    "Thomas Perry; tynnwyd y plwm, daliodd y plwyfolion i ddefnyddio’r eglwys, a chodwyd wal i gau’r pen dwyreiniol lle bu "
    "côr y mynachod.",
    url=_MW + "event/49")

CITES["mmp-cadw-church"] = src(
    "Cadw, listed building 2784", "Cadw, adeilad rhestredig 2784",
    "Church of St Mary, Monmouth (listed building 2784, Grade II*): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Parish church built on the site of the Benedictine priory founded about 1075, consecrated in 1101 and suppressed in "
    "1536; the nave then became the parish church while the choir and other buildings decayed, apart from the prior’s "
    "lodging, which went on as a school; the Romanesque church survives in small part, with the tower of the fourteenth "
    "century; the ruinous body of the church was replaced in 1736–7 by Francis Smith of Warwick in classical style, keeping "
    "the tower and spire; the spire was rebuilt by Nathaniel Wilkinson in 1743 and its top 50 feet again in 1864 by Henry "
    "Hughes of Bristol; galleries by G. V. Maddox in 1824; in 1882 the church was rebuilt within the existing north and "
    "south walls by G. E. Street in a severe Early English Gothic style, at a cost of £6,172, completed after Street’s death "
    "under Richard Creed; built of local sandstone, Old Red for the tower and chancel; inside, a semicircular Norman respond "
    "on the blind west wall is the only visible relic of the first church; the font is made of medieval pieces; four "
    "panels of fine tiles of about 1450 in the baptistery walls; glass by Kempe in eight windows and one of 1938 by Canon "
    "B. F. L. Clarke; memorials to Philip Fisher (1702–76), to Lord Llangattock (died 1911) with a portrait bust by W. "
    "Goscombe John, and to Joseph Price (died 1796), an early work by Sir Richard Westmacott; fourteenth-century bells "
    "recast in 1706 by Abraham Rudhall.",
    "Eglwys blwyf ar safle’r priordy Benedictaidd a sefydlwyd tua 1075, a gysegrwyd yn 1101 ac a ddiddymwyd yn 1536; daeth "
    "corff yr eglwys yn eglwys y plwyf; tŵr o’r 14eg ganrif; ailgodwyd y corff yn 1736–7 gan Francis Smith o Warwick; "
    "ailgodwyd y meindwr gan Nathaniel Wilkinson yn 1743 a’i hanner can troedfedd uchaf yn 1864; ailgodwyd yr eglwys yn 1882 "
    "gan G. E. Street, am £6,172, a’i gorffen dan Richard Creed wedi marw Street; ymateb Normanaidd hanner crwn ar y mur "
    "gorllewinol yw’r unig olion gweladwy o’r eglwys gyntaf; teils cain o tua 1450; gwydr Kempe; cofeb i’r Arglwydd "
    "Llangatwg (m. 1911) â phenddelw gan W. Goscombe John; clychau o’r 14eg ganrif a ailfwriwyd yn 1706; Gradd II*.",
    url=_CADW + "2784")

CITES["mmp-cadw-priory"] = src(
    "Cadw, listed building 2323", "Cadw, adeilad rhestredig 2323",
    "Monmouth Priory, Priory Street (listed building 2323, Grade II*): full report",
    _CADW_BY[0], _CADW_BY[1],
    "Of late fifteenth-century date, built as part of the prior’s lodging of Monmouth Priory, very largely rebuilt in the "
    "mid and late nineteenth century with medieval stonework, though more medieval fabric may survive in place than is "
    "realised; the priory was dissolved in 1536 and the buildings became a house; a private school in 1768, a charity "
    "school from 1805, Monmouth National School from 1814, Priory Street Boys’ School from 1896 to 1973; a youth hostel from "
    "1978; reconstructed in 1856 by Prichard and Seddon, the Llandaff diocesan architects, with more work by Seddon in 1870 "
    "and 1884, and additions by G. E. Halliday in 1906; now a community centre, refitted in 2002; of red sandstone; on the "
    "first floor ‘the important survival of a fine unaltered oriel window, generally known as Geoffrey of Monmouth’s "
    "window’, of six lights with mullions, transoms, cusping and arcaded aprons, on three corbel heads; a drawing of 1815 "
    "shows an archway beneath, which may mean this range was the priory gatehouse; listed Grade II* for the exceptional "
    "interest of the medieval part with its fine oriel window.",
    "O ddiwedd y 15fed ganrif, yn rhan o lety prior Priordy Trefynwy, wedi’i ailgodi’n helaeth yn y 19eg ganrif gyda gwaith "
    "maen canoloesol; diddymwyd y priordy yn 1536 a daeth yn dŷ; ysgol breifat yn 1768, ysgol elusennol o 1805, Ysgol "
    "Genedlaethol Trefynwy o 1814, ysgol fechgyn Priory Street 1896–1973; hostel ieuenctid o 1978; ei ailgodi yn 1856 gan "
    "Prichard a Seddon; canolfan gymunedol bellach; ar y llawr cyntaf ffenestr grog gain heb ei newid, ‘a elwir yn gyffredin "
    "yn ffenestr Sieffre o Fynwy’, o chwe chwarel; dengys llun o 1815 fwa oddi tani, a allai olygu mai porthdy’r priordy "
    "oedd y rhan hon; Gradd II*.",
    url=_CADW + "2323")

CITES["mmp-coxe"] = src(
    "Coxe, 1801", "Coxe, 1801",
    "An Historical Tour in Monmouthshire, chapter 31, pp. 290–295: Monmouth, St Mary’s church, the priory, Geoffrey’s study",
    "William Coxe, An Historical Tour in Monmouthshire (London, 1801), Internet Archive",
    "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801), Internet Archive",
    "Monmouth stands near the meeting of the Wye and Monnow and takes its name from that situation; in Welsh it is "
    "sometimes Aberfyno, more commonly Trefynwy; from the bridge over the Monnow the spire of the church and the remains of "
    "the priory rise above the woods; the church of the priory stood on the site of St Mary’s, partly taken down and rebuilt "
    "about sixty years before; the tower and lower part of the spire are the only remains of the old building; the spire is "
    "nearly 200 feet high; to the north of St Mary’s are the remains of an alien Benedictine priory of black monks, "
    "dedicated to St Mary, founded by Wihenoc, lord of Monmouth, a cell to the monastery of St Florence near Saumur in "
    "Anjou; ‘Tradition still points out a small apartment of the priory as the library of Geoffrey of Monmouth; it bears in "
    "the ceiling and windows remains of former magnificence’, now a school room; ‘we are only informed that he was born in "
    "this town, probably educated in the monastery’, and was consecrated bishop of St Asaph in 1152; his British history was "
    "given to him in the original language by Walter, archdeacon of Oxford.",
    "Saif Trefynwy ger cymer Gwy a Mynwy ac oddi wrth hynny y cymer ei henw; yn Gymraeg weithiau Aberfyno, yn amlach "
    "Trefynwy; o’r bont dros Fynwy cyfyd meindwr yr eglwys ac olion y priordy uwchlaw’r coed; safai eglwys y priordy ar "
    "safle’r Santes Fair; y tŵr a rhan isaf y meindwr yw’r unig olion o’r hen adeilad; mae’r meindwr bron yn 200 troedfedd; "
    "i’r gogledd o’r Santes Fair mae olion priordy estron o fynaich duon Benedictaidd, a sefydlwyd gan Wihenoc, arglwydd "
    "Trefynwy, yn gell i fynachlog Sant Florent ger Saumur yn Anjou; mae traddodiad yn dal i ddangos ystafell fechan yn y "
    "priordy fel llyfrgell Sieffre o Fynwy, a’i nenfwd a’i ffenestri’n cadw olion hen ysblander; ganed ef yn y dref hon, "
    "yn ôl a ddywedir, a’i addysgu yn y fynachlog, a’i gysegru’n esgob Llanelwy yn 1152; rhoddwyd ei hanes Brytanaidd iddo "
    "yn yr iaith wreiddiol gan Walter, archddiacon Rhydychen.",
    url="https://archive.org/stream/historicaltourin00coxe/historicaltourin00coxe_djvu.txt")

CITES["mmp-lewis"] = src(
    "Lewis, 1848", "Lewis, 1848",
    "A Topographical Dictionary of England, ‘Monmouth (St. Mary)’",
    "Samuel Lewis, A Topographical Dictionary of England (London, 1848), British History Online",
    "Samuel Lewis, A Topographical Dictionary of England (Llundain, 1848), British History Online",
    "The town takes its name from its situation at the mouth of the Monnow; William Fitz-Baderon held it in early Norman "
    "times; the castle was the birthplace of Henry V; the church was anciently the church of a Benedictine priory founded "
    "about 1080 by Wihenoc de Monmoe, whose revenue at the Dissolution was £56 1s 11d; the body was rebuilt in 1736, and the "
    "tower is crowned by an elegant spire 210 feet high; ‘A national school is kept in an ancient room with a fine oriel "
    "window, part of the priory of Benedictine monks, said to have been the study of the celebrated Geoffrey of Monmouth, a "
    "native of the town, who resided many years in that convent.’",
    "Cymer y dref ei henw o’i safle wrth aber Mynwy; daliai William Fitz-Baderon hi yn yr oes Normanaidd gynnar; yn y "
    "castell y ganed Harri V; eglwys priordy Benedictaidd oedd yr eglwys gynt, a sefydlwyd tua 1080 gan Wihenoc de Monmoe, "
    "a’i incwm yn y Diddymu oedd £56 1s 11c; ailgodwyd y corff yn 1736, a choronir y tŵr gan feindwr cain 210 troedfedd o "
    "uchder; cedwir ysgol genedlaethol mewn ystafell hynafol â ffenestr grog gain, rhan o briordy’r mynaich Benedictaidd, "
    "y dywedir mai astudfa Sieffre o Fynwy ydoedd, brodor o’r dref a fu’n byw am flynyddoedd lawer yn y cwfaint hwnnw.",
    url="https://www.british-history.ac.uk/topographical-dict/england/pp334-340")


LONG["monmouth-priory"] = dict(
    en=[
        "On Whitecross Street in Monmouth, where the town climbs from the meeting of the Monnow and the Wye, the tall spire "
        "of St Mary’s rises over the roofs. It stands on the site of the Benedictine priory of St Mary, founded by Wihenoc, "
        "lord of Monmouth, as a cell of the abbey of Saint-Florent at Saumur in Anjou. Beside it, on Priory Street, the old "
        "lodging of the priors still keeps the oriel window long known as Geoffrey of Monmouth’s window, and in "
        "this house of monks the great book of the Lives of the Welsh saints was most likely written.[[cite:mmp-mw-site,mmp-cadw-church,mmp-cadw-priory,saints-vesp]]",
        "|| Cymraeg name | Priordy’r Santes Fair, Trefynwy[[cite:mmp-mw-site]]",
        "|| Founded | About 1075–1086, by Wihenoc, lord of Monmouth[[cite:mmp-cadw-church,mmp-mw-found]]",
        "|| Mother house | The abbey of Saint-Florent, Saumur, in Anjou[[cite:mmp-mw-site]]",
        "|| Church dedicated | 1101, by Bishop Hervey of Bangor[[cite:mmp-mw-found]]",
        "|| Closed | 1536, by the king’s order[[cite:mmp-mw-dissol,mmp-cadw-church]]",
        "|| Today | St Mary’s church and the Priory on Priory Street, both Grade II*[[cite:mmp-cadw-church,mmp-cadw-priory]]",
        "## Where the Monnow Meets the Wye",
        "Monmouth takes its name from the river Monnow, Mynwy, which joins the Wye just below the town, and in Cymraeg (Welsh) it is "
        "Trefynwy, the town on the Monnow; William Coxe heard it called Aberfyno too. Coxe found the town ringed by gentle "
        "hills covered from foot to summit with woods and fields, and from the old bridge over the Monnow, he wrote, the "
        "spire of the church and the remains of the priory were almost the only things that rose above the thick mantle of "
        "trees.[[cite:mmp-coxe]] Samuel Lewis set it in a rich vale among wooded hills, and named its castle as the "
        "birthplace of Henry V.[[cite:mmp-lewis]]",
        "The Normans came here early. Monmouth was a border lordship between Gwent and "
        "Herefordshire, its castle held after the Conquest by Wihenoc and then by William fitz "
        "Baderon, who took the name of the town for his own.[[cite:mmp-mw-found,mmp-lewis]] The priory grew up beside the "
        "castle, on the ridge above the Monnow, and from it the priory church looked out over the whole of the little town.",
        "-> town-monmouth.html | Monmouth, the town",
        "-> place-monmouth-castle.html | Monmouth Castle, birthplace of Henry V",
        "## Wihenoc’s Gift to Saint-Florent",
        "Wihenoc, lord of Monmouth, gave the church of St Cadoc in Monmouth and other endowments to the great Benedictine "
        "abbey of Saint-Florent at Saumur, on the Loire in Anjou, so that its monks could found a priory in his town. It "
        "was what the records call an alien priory: a cell of a foreign abbey, whose monks came from France and whose "
        "prior answered to the abbot across the sea.[[cite:mmp-mw-site]] Cadw dates the founding to about 1075, and Monastic "
        "Wales records that William the Conqueror confirmed the gift before his death in 1086.[[cite:mmp-cadw-church,mmp-mw-found]] "
        "The monks first worshipped in Cadoc’s church while their own was being built.[[cite:f11b-guy-vesp]]",
        "Lewis put the "
        "founding at about 1080, by ‘Wihenoc de Monmoe’, and Coxe wrote that Wihenoc’s priory was ‘a cell to the monastery "
        "of St. Florence, near Salmur in Anjou’.[[cite:mmp-lewis,mmp-coxe]] So a house of French monks began its life "
        "in the church of a Welsh saint, and Cadog, the saint of Llancarfan, stayed close to its heart for as long as "
        "the priory lasted.[[cite:mmp-mw-site,f11b-guy-vesp]]",
        "-> person-cadog.html | Cadog of Llancarfan, whose church the monks were given",
        "## The Dedication of 1101",
        "The new church was finished about 1101, and its dedication was a great day for the March. Bishop Hervey of Bangor "
        "consecrated it, in the presence of the lords of Abergavenny and Monmouth, Hamelin de Ballon and William fitz "
        "Baderon. Abbot William of Saint-Florent came from Anjou with seven of his monks; Abbot Serlo of Gloucester came "
        "with several of his, and with them Theoderic, a monk of Cormeilles.[[cite:mmp-mw-found]] Hamelin had founded a "
        "priory of his own at Abergavenny as a cell of St Vincent at Le Mans, and the gathering at Monmouth brought "
        "together the new houses of black monks that were rising along the border of Gwent.[[cite:mmp-mw-found,abp-mw-site]] The church "
        "was dedicated to the Blessed Virgin Mary and to St Florent, the patron of the mother house.[[cite:mmp-mw-site]] ",
        "The lords of Monmouth added to its endowment as the years went by. Wihenoc and William fitz Baderon gave the monks "
        "seven burgesses in their market, so that the priory drew rents and services from the growing town as well as from "
        "its lands and churches.[[cite:mmp-mw-lands]]",
        "-> place-abergavenny-priory.html | St Mary’s Priory, Abergavenny, Hamelin’s house",
        "## Churches, Lands and Burgesses",
        "The king’s Taxatio of 1291 shows the priory at its height. It held 480 acres of arable land, its fixed rents came "
        "to £14 6s 8d, and its courts brought in 10s more. It drew pensions from eight churches and was rector of others: "
        "in the diocese of Llandaff it held Rockfield, Wonastow and Llangattock-Vibon-Avel; in the diocese of Worcester "
        "Taddington, Stretton Asperton and Longhope; and in Hereford, Monmouth itself, Dixton, Goodrich Castle and "
        "Llanrothal.[[cite:mmp-mw-lands]] At the end of the thirteenth century its churches were worth £62 19s 2d and its "
        "lands £22 19s 6d, just under £86 in all, so that, like many houses of the March, the priory lived chiefly from its "
        "churches.[[cite:mmp-mw-lands]] It held the church of Awre in the Forest of Dean as well.[[cite:f11b-guy-vesp]] ",
        "It held, too, the church of St Thomas by the Monnow bridge. In the war between Henry III and Earl Richard Marshal "
        "in 1233 and 1234 that church was burnt, and the king gave the prior thirteen oaks from the Forest of Dean to "
        "repair it.[[cite:mmp-mw-lands]] About 1200 Walter de Lacy, with the consent of his wife Margaret, gave the abbey "
        "of Saint-Florent and the priory five carucates of land at a place called Radebanc for a daughter house, though "
        "that house was never founded.[[cite:mmp-mw-lands]]",
        "## The Book of the Saints of Wales",
        "The greatest treasure the priory ever made is now in the British Library. Cotton Vespasian A. xiv is the largest "
        "collection of Latin Lives of the saints of Wales to survive, written in the last third of the twelfth century by "
        "at least nine scribes, most likely in the Benedictine priory of Monmouth.[[cite:saints-vesp]] In 1953 Silas "
        "Harris found the proof in its calendar: the feast of St Dochelinus, a rare saint honoured at the mother house of "
        "Saint-Florent, and a note of the death of a man of Awre, whose church belonged to the priory.[[cite:f11b-guy-vesp]] "
        "The book holds the oldest Welsh church calendar, and the Lives of Gwynllyw, Cadog, Illtud, Teilo, Dyfrig, Dewi "
        "and Padarn.[[cite:saints-vesp,f11b-guy-vesp]] One scribe, known as A, was the "
        "editor of the whole collection, and his hand, a little old-fashioned beside the others, is read as that of a "
        "senior monk.[[cite:f11b-guy-vesp]]",
        "The Life of Cadog fills five of its fourteen quires, and the reason lay close to home: the priory owned Cadog’s "
        "church in Monmouth, where the monks had first worshipped, and the church of Llangattock-Vibon-Avel nearby.[[cite:f11b-guy-vesp]] "
        "Beside the calendar the book keeps the Vocabularium Cornicum, the fullest text in Old Cornish to survive, which Barry "
        "Lewis traces to Monmouth through the priory’s links with St Kew in Cornwall.[[cite:f11b-guy-vesp]] Kathleen Hughes "
        "argued that the book was made for history, to record whatever traditions of the saints of Wales its makers could "
        "find. So the French monks of Monmouth gathered and kept for all time the stories of the saints of the land around "
        "them, written by hands that learned their Welsh names as they wrote.[[cite:f11b-guy-vesp]]",
        "-> book-vespasian.html | Cotton Vespasian A. xiv, the book of the saints of Wales",
        "## Geoffrey of Monmouth",
        "Monmouth’s most famous son is bound up with its priory. Geoffrey of Monmouth, Sieffre o Fynwy, was born between "
        "1090 and 1100, and the Dictionary of Welsh Biography writes that he was brought up ‘in a Norman-Breton environment "
        "at Monmouth’, in the town where the monks of Anjou had founded their priory a generation before.[[cite:cf-guco-dwb-geoffrey]] "
        "He always called himself ‘of Monmouth’, Galfridus Monemutensis.[[cite:cf-guco-dwb-geoffrey]] Coxe set down "
        "the tradition of the town: that Geoffrey was ‘born in this town’, educated in the monastery, and consecrated "
        "bishop of St Asaph in 1152.[[cite:mmp-coxe]] Samuel Lewis wrote that he was ‘a native of the town, "
        "who resided many years in that convent’.[[cite:mmp-lewis]] So Monmouth remembers the monks of St Mary’s as the first teachers of "
        "the man whose book carried the story of the Britons to every court in Europe.",
        "His History of the Kings of Britain appeared at the beginning of 1136. It told the story of the Britons from the "
        "coming of Brutus to the arrival of the Saxons, and it ‘brought king Arthur into a new and greater fame’; about 200 "
        "copies survive, nearly fifty of them written in the twelfth century, and in Wales it became Brut y Brenhinedd.[[cite:cf-guco-dwb-geoffrey]] "
        "Geoffrey’s love of south-east Wales shines through it. Caerleon on Usk, in his own Gwent, is the most splendid city "
        "in the book, where Arthur holds his high court at Whitsuntide, ‘abounding in wealth above all other cities’, its "
        "palaces roofed in gold.[[cite:cf-gisc-geoffrey]] He was ordained priest at Westminster on 11 February 1152 and "
        "consecrated bishop of St Asaph at Lambeth on 24 February, and the Welsh chronicles record his death in 1155.[[cite:cf-guco-dwb-geoffrey]]",
        "-> person-geoffrey-of-monmouth.html | Geoffrey of Monmouth",
        "-> book-historia.html | The History of the Kings of Britain",
        "## Geoffrey’s Window",
        "The town has never forgotten him. On Priory Street stands the Priory, built in the late fifteenth century as part "
        "of the prior’s lodging, and on its first floor is ‘the important survival of a fine unaltered oriel window, "
        "generally known as Geoffrey of Monmouth’s window’: six lights, with mullions, transoms, cusping and arcaded aprons, "
        "carried on three carved corbel heads.[[cite:mmp-cadw-priory]]",
        "Coxe wrote that tradition pointed out a small room of "
        "the priory as Geoffrey’s library, its ceiling and windows bearing ‘remains of former magnificence’, though the room "
        "itself was later than Geoffrey’s day.[[cite:mmp-coxe]] Lewis called it ‘an ancient room with a fine oriel window … "
        "said to have been the study of the celebrated Geoffrey of Monmouth’.[[cite:mmp-lewis]] A drawing of 1815 shows an "
        "archway under the window, which Cadw connects with a gatehouse of the priory, and Cadw finds the old stonework "
        "on either side of the oriel undisturbed.[[cite:mmp-cadw-priory]] From that window the priors of "
        "Monmouth looked out over the town where Geoffrey was born.[[cite:mmp-coxe]]",
        "## Hard Times and Pilgrims",
        "A cell of a distant abbey was not always easy to keep. In 1264 Saint-Florent sent Geoffrey Moreteau, a capable "
        "monk of the abbey, to be prior and mend the house’s finances, and in 1279 Bishop Thomas de Cantilupe of Hereford "
        "granted an indulgence to all who visited the priory church of St Mary and prayed there.[[cite:mmp-mw-hard]] About "
        "1315 the abbot of Saint-Florent wrote that he could hardly keep a full convent at Monmouth.[[cite:mmp-mw-hard]] Yet "
        "the church drew pilgrims. In 1398 Pope Boniface IX granted an indulgence to all who came on the great feasts, on "
        "the feast of the dedication and on the feast of the relics, and Prior Thomas told the pope that Monmouth kept many "
        "relics of the saints, pieces of the True Cross, the winding sheet and other fragments of Christ’s garments, and "
        "relics from the Holy Sepulchre.[[cite:mmp-mw-hard]]",
        "In the rising of Owain Glyndŵr the priory lost some of its tithes in Herefordshire, and "
        "the Crown freed the monks from taxes on account of the damage.[[cite:mmp-mw-1403]] In 1415, the year of Agincourt, "
        "when the Monmouth-born Henry V was at war with France, the priory broke its tie with Saint-Florent and became an "
        "independent house, as Chepstow, Abergavenny and Goldcliff did, with its own community.[[cite:mmp-mw-1403,mmp-lewis]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Closed by the King",
        "In its last years the priory was poor and its buildings in poor repair, and in November 1531 the bishop of Hereford "
        "held an inquiry into its state; a new prior was appointed in 1534.[[cite:mmp-mw-dissol]] The house was still "
        "at work at the start of June 1536, but by the end of that month the decision to close it had been taken. On 21 "
        "June Rowland Lee, president of the Council of the Marches, came to Monmouth and thought of using the priory’s "
        "timber and stone to rebuild the castle, though in the end they were not used.[[cite:mmp-mw-dissol]] The community "
        "was then a prior and one monk, with an income of about £56; Lewis gives it as £56 1s 11d.[[cite:mmp-mw-dissol,mmp-lewis]] ",
        "The priory was closed by the king in 1536. Its goods were sold on 28 February 1537, and the house was granted to "
        "Richard Price and Thomas Perry. The church was stripped of its lead, but the people of Monmouth kept their part of "
        "it: they went on worshipping in the nave, and a wall was built across the church to close off the east end, where "
        "the monks’ choir had been.[[cite:mmp-mw-dissol,mmp-coxe]]",
        "## St Mary’s Church Rebuilt",
        "The nave had always been the parish church, divided from the monks’ choir by a screen, and so St Mary’s lived on "
        "when the priory was gone.[[cite:mmp-mw-site]] Its tower was built in the fourteenth century, and of the first "
        "church of 1101 only one piece can still be seen: a half-round Norman respond on the blind west wall, its base "
        "showing how the floor level has changed.[[cite:mmp-cadw-church]] By the eighteenth century the old church was very "
        "ruinous, and in 1736–7 Francis Smith of Warwick rebuilt its body in classical style, keeping the tower and spire. "
        "Nathaniel Wilkinson rebuilt the spire in 1743, and its top 50 feet were rebuilt again in 1864.[[cite:mmp-cadw-church]] ",
        "Lewis gave the spire’s height as 210 feet.[[cite:mmp-lewis]] In 1882 G. E. Street rebuilt the church once more, "
        "within the old north and south walls, in a severe Early English Gothic style, at a cost of £6,172; Street died "
        "that year, and Richard Creed saw the work finished.[[cite:mmp-cadw-church]]",
        "The church keeps some fine things. Four panels of tiles of about 1450 are set into the walls of the baptistery, "
        "the font is built from medieval pieces, and the bells of the fourteenth century were recast in 1706 by Abraham "
        "Rudhall. Eight windows have glass by Kempe, and among the memorials are a portrait bust of Lord Llangattock, who "
        "died in 1911, by the Welsh sculptor W. Goscombe John, and an early work by Sir Richard Westmacott.[[cite:mmp-cadw-church]]",
        "## The Priory on Priory Street",
        "The prior’s lodging had a long life after the monks. When the priory was dissolved in 1536 the buildings became a "
        "house. In 1768 it was a private school, from 1805 a charity school, from 1814 Monmouth National School, and from "
        "1896 to 1973 the Priory Street Boys’ School, so that for two centuries the children of Monmouth learned their "
        "lessons under Geoffrey’s window.[[cite:mmp-cadw-priory,mmp-lewis]] It was rebuilt in 1856 by Prichard and Seddon, "
        "architects to the diocese of Llandaff, with more work in 1870 and 1884 and additions by G. E. Halliday in 1906. It "
        "became a youth hostel in 1978, and in 2002 it was refitted as a community centre; Monastic Wales records that "
        "the old buildings were restored with the help of a Heritage Lottery grant.[[cite:mmp-cadw-priory,mmp-mw-site]] "
        "Cadw listed it Grade II* for the exceptional interest of its medieval part, above all the fine oriel window.[[cite:mmp-cadw-priory]]",
        "-> story-william-jones-monmouth-almshouses.html | William Jones and the almshouses of Monmouth",
        "## A Priory of Two Nations",
        "The priory of St Mary at Monmouth was founded by Wihenoc, lord of Monmouth, for the monks of Anjou, and for four and a half "
        "centuries it stood at the meeting of two rivers and two peoples. Its monks began in the church of Cadog, and in "
        "their house the Lives of Cadog, Dewi, Teilo and the other saints of Wales were gathered into the greatest book of "
        "Welsh saints to survive. In the town around it grew up Geoffrey of Monmouth, who gave the story of the Britons to "
        "the world and set Arthur’s court at Caerleon, in Gwent. The monks are gone and their choir is long down, "
        "but the parish still worships where they prayed, and on Priory Street Geoffrey’s window still looks down on the "
        "town he named himself after.[[cite:mmp-mw-site,saints-vesp,cf-guco-dwb-geoffrey,mmp-cadw-priory]]",
        "-> town-monmouth.html | Monmouth, the town",
        "-> place-monmouth-castle.html | Monmouth Castle",
        "-> person-geoffrey-of-monmouth.html | Geoffrey of Monmouth, a son of the town",
        "-> book-historia.html | The History of the Kings of Britain",
        "-> book-vespasian.html | Cotton Vespasian A. xiv, the book of the saints written at Monmouth",
        "-> person-cadog.html | Cadog of Llancarfan",
        "-> person-henry-v.html | Henry V, born at Monmouth Castle",
        "-> place-abergavenny-priory.html | St Mary’s Priory, Abergavenny",
        "-> place-usk-priory.html | Usk Priory, the nuns of St Mary",
        "-> place-tintern.html | Tintern Abbey, down the Wye",
        "-> place-caerleon.html | Caerleon, Arthur’s city in Geoffrey’s History",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Yn Whitecross Street yn Nhrefynwy, lle mae’r dref yn dringo o gymer Mynwy a Gwy, cyfyd meindwr uchel y Santes Fair "
        "dros y toeau. Saif ar safle priordy Benedictaidd y Santes Fair, a sefydlwyd gan Wihenoc, arglwydd Trefynwy, yn gell "
        "i abaty Saint-Florent yn Saumur yn Anjou. Gerllaw, yn Priory Street, mae hen lety’r priorion yn dal i gadw’r ffenestr "
        "grog a adwaenir ers amser maith fel ffenestr Sieffre o Fynwy, ac yn y tŷ mynachod hwn, yn ôl pob tebyg, yr "
        "ysgrifennwyd llyfr mawr Bucheddau saint Cymru.[[cite:mmp-mw-site,mmp-cadw-church,mmp-cadw-priory,saints-vesp]]",
        "|| Enw Saesneg | Monmouth Priory, St Mary’s Priory Church, Monmouth[[cite:mmp-mw-site]]",
        "|| Sefydlwyd | Tua 1075–1086, gan Wihenoc, arglwydd Trefynwy[[cite:mmp-cadw-church,mmp-mw-found]]",
        "|| Mam-dŷ | Abaty Saint-Florent, Saumur, yn Anjou[[cite:mmp-mw-site]]",
        "|| Cysegru’r eglwys | 1101, gan yr Esgob Hervey o Fangor[[cite:mmp-mw-found]]",
        "|| Caewyd | 1536, trwy orchymyn y brenin[[cite:mmp-mw-dissol,mmp-cadw-church]]",
        "|| Heddiw | Eglwys y Santes Fair a’r Priordy yn Priory Street, y ddau’n Radd II*[[cite:mmp-cadw-church,mmp-cadw-priory]]",
        "## Lle mae Mynwy’n Cwrdd â Gwy",
        "Cymer Trefynwy ei henw o afon Mynwy, sy’n ymuno â Gwy ychydig islaw’r dref: y dref ar Fynwy; clywodd William Coxe "
        "ei galw’n Aberfyno hefyd. Cafodd Coxe y dref wedi’i hamgylchynu gan fryniau tyner yn goed a chaeau o’u traed i’w "
        "copa, ac o’r hen bont dros Fynwy, ysgrifennodd, meindwr yr eglwys ac olion y priordy oedd bron yr unig bethau a "
        "godai uwchlaw mantell drwchus y coed.[[cite:mmp-coxe]] Gosododd Samuel Lewis hi mewn dyffryn cyfoethog ymhlith "
        "bryniau coediog, gan enwi ei chastell yn fan geni Harri V.[[cite:mmp-lewis]]",
        "Daeth y Normaniaid yma’n gynnar. "
        "Arglwyddiaeth ar y ffin rhwng Gwent a Swydd Henffordd oedd Trefynwy, a’i chastell yn nwylo "
        "Wihenoc wedi’r Goncwest ac yna William fitz Baderon, a gymerodd enw’r dref yn enw iddo’i hun.[[cite:mmp-mw-found,mmp-lewis]] "
        "Tyfodd y priordy wrth ymyl y castell, ar y grib uwchben Mynwy, ac edrychai eglwys y priordy allan dros y dref fechan "
        "i gyd.",
        "-> town-monmouth.html | Trefynwy, y dref",
        "-> place-monmouth-castle.html | Castell Trefynwy, man geni Harri V",
        "## Rhodd Wihenoc i Saint-Florent",
        "Rhoddodd Wihenoc, arglwydd Trefynwy, eglwys Sant Cadog yn Nhrefynwy a gwaddol arall i abaty Benedictaidd mawr "
        "Saint-Florent yn Saumur, ar lan Loire yn Anjou, er mwyn i’w fynaich sefydlu priordy yn ei dref. Priordy estron "
        "ydoedd, fel y dywed y cofnodion: cell i abaty tramor, a’i fynaich yn dod o Ffrainc a’i brior yn atebol i’r abad dros "
        "y môr.[[cite:mmp-mw-site]] Mae Cadw yn dyddio’r sefydlu i tua 1075, ac mae Monastic Wales yn cofnodi i Wilym "
        "Goncwerwr gadarnhau’r rhodd cyn ei farw yn 1086.[[cite:mmp-cadw-church,mmp-mw-found]] Addolai’r mynaich yn eglwys "
        "Cadog i ddechrau tra codid eu heglwys eu hunain.[[cite:f11b-guy-vesp]]",
        "Rhoddodd Lewis y sefydlu tua 1080, gan "
        "‘Wihenoc de Monmoe’, ac ysgrifennodd Coxe mai cell oedd priordy Wihenoc ‘i fynachlog Sant Florent, ger Saumur yn "
        "Anjou’.[[cite:mmp-lewis,mmp-coxe]] Felly dechreuodd tŷ o fynaich Ffrengig ei oes yn eglwys sant Cymreig, ac arhosodd "
        "Cadog, sant Llancarfan, yn agos at ei galon cyhyd ag y parhaodd y priordy.[[cite:mmp-mw-site,f11b-guy-vesp]]",
        "-> person-cadog.html | Cadog o Lancarfan, y rhoddwyd ei eglwys i’r mynaich",
        "## Cysegru 1101",
        "Gorffennwyd yr eglwys newydd tua 1101, ac roedd ei chysegru’n ddiwrnod mawr i’r Mers. Yr Esgob Hervey o Fangor a’i "
        "cysegrodd, ym mhresenoldeb arglwyddi’r Fenni a Threfynwy, Hamelin de Ballon a William fitz Baderon. Daeth yr Abad "
        "William o Saint-Florent o Anjou gyda saith o’i fynaich; daeth yr Abad Serlo o Gaerloyw gyda rhai o’i fynaich yntau, "
        "a chyda hwy Theoderic, mynach o Cormeilles.[[cite:mmp-mw-found]] Roedd Hamelin wedi sefydlu priordy ei hun yn y Fenni "
        "yn gell i Sant Vincent yn Le Mans, a dygodd y cynulliad yn Nhrefynwy ynghyd dai newydd y mynaich duon a oedd yn "
        "codi ar hyd ffin Gwent.[[cite:mmp-mw-found,abp-mw-site]] Cysegrwyd yr eglwys i’r Forwyn Fair Fendigaid ac i Sant Florent, "
        "nawddsant y fam-dŷ.[[cite:mmp-mw-site]]",
        "Ychwanegodd arglwyddi Trefynwy at ei gwaddol wrth i’r blynyddoedd fynd "
        "heibio. Rhoddodd Wihenoc a William fitz Baderon saith bwrdais yn eu marchnad i’r mynaich, fel y cai’r priordy "
        "renti a gwasanaeth o’r dref a dyfai yn ogystal ag o’i diroedd a’i eglwysi.[[cite:mmp-mw-lands]]",
        "-> place-abergavenny-priory.html | Priordy’r Santes Fair, y Fenni, tŷ Hamelin",
        "## Eglwysi, Tiroedd a Bwrdeisiaid",
        "Mae Taxatio’r brenin yn 1291 yn dangos y priordy ar ei anterth. Daliai 480 erw o dir âr, deuai ei renti sefydlog i "
        "£14 6s 8c, a dygai ei lysoedd 10s yn ychwanegol. Derbyniai bensiynau o wyth eglwys ac roedd yn rheithor eraill: yn "
        "esgobaeth Llandaf daliai Llanoronwy, Llanwarw a Llangatwg Feibion Afel; yn esgobaeth Caerwrangon Taddington, "
        "Stretton Asperton a Longhope; ac yn Henffordd, Trefynwy ei hun, Llanddingad, Castell Goodrich a Llanrhyddol.[[cite:mmp-mw-lands]] "
        "Ar ddiwedd y drydedd ganrif ar ddeg roedd ei eglwysi’n werth £62 19s 2c a’i diroedd £22 19s 6c, ychydig dan £86 "
        "i gyd, fel mai o’i eglwysi y bu’r priordy fyw yn bennaf, fel llawer o dai’r Mers.[[cite:mmp-mw-lands]] Daliai "
        "eglwys Awre yn Fforest y Ddena hefyd.[[cite:f11b-guy-vesp]]",
        "Daliai hefyd eglwys Sant Tomos wrth bont Mynwy. Yn "
        "rhyfel Harri III a’r Iarll Richard Marshal yn 1233 a 1234 llosgwyd yr eglwys honno, a rhoddodd y brenin dair derwen "
        "ar ddeg o Fforest y Ddena i’r prior i’w hatgyweirio.[[cite:mmp-mw-lands]] Tua 1200 rhoddodd Walter de Lacy, gyda "
        "chaniatâd ei wraig Margaret, bum carucad o dir mewn lle o’r enw Radebanc i abaty Saint-Florent a’r priordy ar gyfer "
        "tŷ merch, ond ni sefydlwyd y tŷ hwnnw erioed.[[cite:mmp-mw-lands]]",
        "## Llyfr Saint Cymru",
        "Mae’r trysor mwyaf a wnaeth y priordy erioed bellach yn y Llyfrgell Brydeinig. Cotton Vespasian A. xiv yw’r casgliad "
        "mwyaf o Fucheddau Lladin saint Cymru sydd wedi goroesi, a ysgrifennwyd yn nhraean olaf y ddeuddegfed ganrif gan o "
        "leiaf naw copïydd, ym mhriordy Benedictaidd Trefynwy yn ôl pob tebyg.[[cite:saints-vesp]] Yn 1953 cafodd Silas "
        "Harris y prawf yn ei galendr: gŵyl Sant Dochelinus, sant prin a anrhydeddid yn y fam-dŷ, Saint-Florent, a nodyn am "
        "farw gŵr o Awre, yr oedd ei heglwys yn eiddo i’r priordy.[[cite:f11b-guy-vesp]] Mae’r llyfr yn cadw’r calendr "
        "eglwysig Cymreig hynaf, a Bucheddau Gwynllyw, Cadog, Illtud, Teilo, Dyfrig, Dewi a Phadarn.[[cite:saints-vesp,f11b-guy-vesp]] Un copïydd, a elwir A, oedd golygydd y "
        "casgliad cyfan, a darllenir ei law, ychydig yn hen-ffasiwn wrth ymyl y lleill, fel llaw mynach hŷn.[[cite:f11b-guy-vesp]]",
        "Mae Buchedd Cadog yn llenwi pump o’i bedwar cwir ar ddeg, ac roedd y rheswm yn agos at gartref: roedd y priordy’n "
        "berchen ar eglwys Cadog yn Nhrefynwy, lle bu’r mynaich yn addoli gyntaf, ac eglwys Llangatwg Feibion Afel gerllaw.[[cite:f11b-guy-vesp]] "
        "Wrth ymyl y calendr mae’r llyfr yn cadw’r Vocabularium Cornicum, y testun Hen Gernyweg helaethaf sydd wedi goroesi, "
        "a ddaeth i Drefynwy, yn ôl Barry Lewis, drwy gysylltiadau’r priordy â Sant Kew yng Nghernyw.[[cite:f11b-guy-vesp]] Dadleuodd "
        "Kathleen Hughes mai er mwyn hanes y gwnaed y llyfr, i gofnodi pa draddodiadau bynnag am saint Cymru a gâi ei "
        "wneuthurwyr. Felly casglodd mynaich Ffrengig Trefynwy a chadw am byth hanesion saint y wlad o’u cwmpas, wedi’u "
        "hysgrifennu gan ddwylo a ddysgodd eu henwau Cymraeg wrth ysgrifennu.[[cite:f11b-guy-vesp]]",
        "-> book-vespasian.html | Cotton Vespasian A. xiv, llyfr saint Cymru",
        "## Sieffre o Fynwy",
        "Mae mab enwocaf Trefynwy ynghlwm wrth ei phriordy. Ganed Sieffre o Fynwy rhwng 1090 a 1100, ac mae’r Bywgraffiadur "
        "yn dweud iddo gael ei fagu ‘mewn byd Normanaidd-Llydewig yn Nhrefynwy’, yn y dref lle sefydlodd mynaich Anjou "
        "eu priordy genhedlaeth ynghynt.[[cite:cf-guco-dwb-geoffrey]] Galwai ei hun yn wastad ‘o Fynwy’, "
        "Galfridus Monemutensis.[[cite:cf-guco-dwb-geoffrey]] Cofnododd Coxe draddodiad y dref: i Sieffre gael ei eni ‘yn y "
        "dref hon’ a’i addysgu yn y fynachlog, a’i gysegru’n esgob Llanelwy yn 1152.[[cite:mmp-coxe]] Ysgrifennodd Samuel "
        "Lewis ei fod yn ‘frodor o’r dref, a fu’n byw am flynyddoedd lawer yn y cwfaint hwnnw’.[[cite:mmp-lewis]] Felly "
        "mae Trefynwy’n cofio mynaich y Santes Fair fel athrawon cyntaf y gŵr y cariodd ei lyfr hanes y Brythoniaid i bob llys yn Ewrop.",
        "Ymddangosodd ei Hanes Brenhinoedd Prydain ar ddechrau 1136. Adroddai hanes y Brythoniaid o ddyfodiad Brutus hyd "
        "ddyfodiad y Saeson, a dygodd y Brenin Arthur i fri newydd a mwy; mae tua 200 o gopïau wedi goroesi, bron hanner cant "
        "ohonynt o’r ddeuddegfed ganrif, ac yng Nghymru daeth yn Brut y Brenhinedd.[[cite:cf-guco-dwb-geoffrey]] Mae cariad "
        "Sieffre at dde-ddwyrain Cymru yn disgleirio drwyddo. Caerllion ar Wysg, yn ei Went ei hun, yw’r ddinas wychaf yn y "
        "llyfr, lle mae Arthur yn cynnal ei lys mawr adeg y Sulgwyn, yn gyfoethocach na’r holl ddinasoedd eraill, a’i "
        "phalasau â thoeau aur.[[cite:cf-gisc-geoffrey]] Fe’i hordeiniwyd yn offeiriad yn Westminster ar 11 Chwefror 1152 a’i "
        "gysegru’n esgob Llanelwy yn Lambeth ar 24 Chwefror, ac mae’r croniclau Cymraeg yn cofnodi ei farw yn 1155.[[cite:cf-guco-dwb-geoffrey]]",
        "-> person-geoffrey-of-monmouth.html | Sieffre o Fynwy",
        "-> book-historia.html | Hanes Brenhinoedd Prydain",
        "## Ffenestr Sieffre",
        "Nid anghofiodd y dref ef erioed. Yn Priory Street saif y Priordy, a godwyd ddiwedd y bymthegfed ganrif yn rhan o "
        "lety’r prior, ac ar ei lawr cyntaf mae ffenestr grog gain heb ei newid, ‘a elwir yn gyffredin yn ffenestr Sieffre o "
        "Fynwy’: chwe chwarel, gyda myliynau, croeslathau, cwspio a ffedogau bwaog, ar dri phen corbel cerfiedig.[[cite:mmp-cadw-priory]] ",
        "Ysgrifennodd Coxe fod traddodiad yn dangos ystafell fechan yn y priordy fel llyfrgell Sieffre, a’i nenfwd a’i "
        "ffenestri’n cadw olion hen ysblander, er bod yr ystafell ei hun yn ddiweddarach na dyddiau Sieffre.[[cite:mmp-coxe]] "
        "Galwodd Lewis hi’n ystafell hynafol â ffenestr grog gain, ‘y dywedir mai astudfa’r enwog Sieffre o Fynwy ydoedd’.[[cite:mmp-lewis]] "
        "Dengys llun o 1815 fwa dan y ffenestr, a gysylltir gan Cadw â phorthdy i’r priordy, ac mae Cadw yn cael yr hen waith maen "
        "o boptu’r ffenestr grog heb ei aflonyddu.[[cite:mmp-cadw-priory]] O’r "
        "ffenestr honno edrychai priorion Trefynwy allan dros y dref lle ganed Sieffre.[[cite:mmp-coxe]]",
        "## Dyddiau Caled a Phererinion",
        "Nid hawdd bob amser oedd cadw cell i abaty pell. Yn 1264 anfonodd Saint-Florent Geoffrey Moreteau, mynach galluog "
        "o’r abaty, yn brior i adfer cyllid y tŷ, ac yn 1279 rhoddodd yr Esgob Thomas de Cantilupe o Henffordd faddeueb "
        "i bawb a ymwelai ag eglwys priordy’r Santes Fair ac a weddïai yno.[[cite:mmp-mw-hard]] Tua 1315 ysgrifennodd abad "
        "Saint-Florent mai prin y gallai gadw cwfaint llawn yn Nhrefynwy.[[cite:mmp-mw-hard]] Eto denai’r eglwys bererinion. "
        "Yn 1398 rhoddodd y Pab Boniffas IX faddeueb i bawb a ddeuai ar y gwyliau mawr, ar ŵyl y cysegru ac ar ŵyl y "
        "creiriau, a dywedodd y Prior Thomas wrth y pab fod Trefynwy’n cadw llawer o greiriau’r saint, darnau o’r Wir Groes, "
        "yr amdo a rhannau eraill o wisgoedd Crist, a chreiriau o’r Bedd Sanctaidd.[[cite:mmp-mw-hard]]",
        "Yng ngwrthryfel Owain Glyndŵr collodd y priordy rai o’i ddegymau yn Swydd Henffordd, a "
        "rhyddhaodd y Goron y mynaich rhag trethi oherwydd y difrod.[[cite:mmp-mw-1403]] Yn 1415, blwyddyn Agincourt, pan oedd "
        "Harri V, a anwyd yn Nhrefynwy, yn rhyfela yn Ffrainc, torrodd y priordy ei gysylltiad â Saint-Florent a dod yn dŷ "
        "annibynnol, fel Cas-gwent, y Fenni a Goldcliff, gyda’i gymuned ei hun.[[cite:mmp-mw-1403,mmp-lewis]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "## Caewyd gan y Brenin",
        "Yn ei flynyddoedd olaf roedd y priordy’n dlawd a’i adeiladau mewn cyflwr gwael, ac yn Nhachwedd 1531 cynhaliodd "
        "esgob Henffordd ymchwiliad i’w gyflwr; penodwyd prior newydd yn 1534.[[cite:mmp-mw-dissol]] Roedd y tŷ’n dal i "
        "weithio ddechrau Mehefin 1536, ond erbyn diwedd y mis hwnnw roedd y penderfyniad i’w gau wedi’i wneud. Ar 21 Mehefin "
        "daeth Rowland Lee, llywydd Cyngor y Mers, i Drefynwy gan feddwl defnyddio coed a cherrig y priordy i ailgodi’r "
        "castell, ond yn y diwedd ni wnaed hynny.[[cite:mmp-mw-dissol]] Prior ac un mynach oedd y gymuned bryd hynny, gydag "
        "incwm o tua £56; rhydd Lewis ef yn £56 1s 11c.[[cite:mmp-mw-dissol,mmp-lewis]]",
        "Caewyd y priordy gan y brenin yn 1536. "
        "Gwerthwyd ei nwyddau ar 28 Chwefror 1537, a rhoddwyd y tŷ i Richard Price a Thomas Perry. Tynnwyd y plwm oddi ar yr "
        "eglwys, ond cadwodd pobl Trefynwy eu rhan hwy ohoni: aethant ymlaen i addoli yng nghorff yr eglwys, a chodwyd wal "
        "ar draws yr eglwys i gau’r pen dwyreiniol, lle bu côr y mynaich.[[cite:mmp-mw-dissol,mmp-coxe]]",
        "## Ailgodi Eglwys y Santes Fair",
        "Corff yr eglwys fu eglwys y plwyf erioed, wedi’i rannu oddi wrth gôr y mynaich gan sgrîn, ac felly parhaodd y Santes "
        "Fair pan aeth y priordy.[[cite:mmp-mw-site]] Codwyd ei thŵr yn y bedwaredd ganrif ar ddeg, ac o eglwys gyntaf 1101 "
        "dim ond un darn sydd i’w weld o hyd: ymateb Normanaidd hanner crwn ar y mur gorllewinol dall, a’i waelod yn dangos "
        "sut y newidiodd lefel y llawr.[[cite:mmp-cadw-church]] Erbyn y ddeunawfed ganrif roedd yr hen eglwys yn adfeiliedig "
        "iawn, ac yn 1736–7 ailgododd Francis Smith o Warwick ei chorff mewn arddull glasurol, gan gadw’r tŵr a’r meindwr. "
        "Ailgododd Nathaniel Wilkinson y meindwr yn 1743, ac ailgodwyd ei hanner can troedfedd uchaf eto yn 1864.[[cite:mmp-cadw-church]] ",
        "Rhoddodd Lewis uchder y meindwr yn 210 troedfedd.[[cite:mmp-lewis]] Yn 1882 ailgododd G. E. Street yr eglwys unwaith "
        "eto, o fewn yr hen furiau gogleddol a deheuol, mewn arddull Gothig Seisnig Gynnar lem, am £6,172; bu farw Street y "
        "flwyddyn honno, a gwelodd Richard Creed y gwaith yn cael ei orffen.[[cite:mmp-cadw-church]]",
        "Mae’r eglwys yn cadw rhai pethau cain. Mae pedwar panel o deils o tua 1450 wedi’u gosod ym muriau’r fedyddfa, mae’r "
        "bedyddfaen wedi’i lunio o ddarnau canoloesol, ac ailfwriwyd clychau’r bedwaredd ganrif ar ddeg yn 1706 gan Abraham "
        "Rudhall. Mae gwydr gan Kempe mewn wyth ffenestr, ac ymhlith y cofebau mae penddelw o’r Arglwydd Llangatwg, a fu farw "
        "yn 1911, gan y cerflunydd Cymreig W. Goscombe John, a gwaith cynnar gan Syr Richard Westmacott.[[cite:mmp-cadw-church]]",
        "## Y Priordy yn Priory Street",
        "Cafodd llety’r prior oes hir wedi’r mynaich. Pan ddiddymwyd y priordy yn 1536 daeth yr adeiladau’n dŷ. Yn 1768 roedd "
        "yn ysgol breifat, o 1805 yn ysgol elusennol, o 1814 yn Ysgol Genedlaethol Trefynwy, ac o 1896 hyd 1973 yn ysgol "
        "fechgyn Priory Street, fel y bu plant Trefynwy am ddwy ganrif yn dysgu eu gwersi dan ffenestr Sieffre.[[cite:mmp-cadw-priory,mmp-lewis]] "
        "Fe’i hailgodwyd yn 1856 gan Prichard a Seddon, penseiri esgobaeth Llandaf, gyda rhagor o waith yn 1870 ac "
        "1884 ac ychwanegiadau gan G. E. Halliday yn 1906. Daeth yn hostel ieuenctid yn 1978, ac yn 2002 fe’i hailwampiwyd "
        "yn ganolfan gymunedol; mae Monastic Wales yn cofnodi i’r hen adeiladau gael eu hadfer gyda chymorth grant gan y "
        "Loteri Treftadaeth.[[cite:mmp-cadw-priory,mmp-mw-site]] Rhestrodd Cadw ef yn Radd II* am ddiddordeb eithriadol ei "
        "ran ganoloesol, yn anad dim y ffenestr grog gain.[[cite:mmp-cadw-priory]]",
        "-> story-william-jones-monmouth-almshouses.html | William Jones ac elusendai Trefynwy",
        "## Priordy Dwy Genedl",
        "Sefydlwyd priordy’r Santes Fair yn Nhrefynwy gan Wihenoc, arglwydd Trefynwy, i fynaich Anjou, ac am bedair canrif a hanner "
        "safodd wrth gymer dwy afon a dwy genedl. Dechreuodd ei fynaich yn eglwys Cadog, ac yn eu tŷ hwy y casglwyd Bucheddau "
        "Cadog, Dewi, Teilo a saint eraill Cymru i’r llyfr mwyaf o saint Cymru sydd wedi goroesi. Yn y dref o’i gwmpas y "
        "tyfodd Sieffre o Fynwy, a roddodd hanes y Brythoniaid i’r byd a gosod llys Arthur yng Nghaerllion, yng "
        "Ngwent. Mae’r mynaich wedi mynd a’u côr wedi hen ddymchwel, ond mae’r plwyf yn dal i addoli lle buont yn "
        "gweddïo, ac yn Priory Street mae ffenestr Sieffre’n dal i edrych i lawr ar y dref a roddodd iddo ei enw.[[cite:mmp-mw-site,saints-vesp,cf-guco-dwb-geoffrey,mmp-cadw-priory]]",
        "-> town-monmouth.html | Trefynwy, y dref",
        "-> place-monmouth-castle.html | Castell Trefynwy",
        "-> person-geoffrey-of-monmouth.html | Sieffre o Fynwy, mab y dref",
        "-> book-historia.html | Hanes Brenhinoedd Prydain",
        "-> book-vespasian.html | Cotton Vespasian A. xiv, llyfr y saint a ysgrifennwyd yn Nhrefynwy",
        "-> person-cadog.html | Cadog o Lancarfan",
        "-> person-henry-v.html | Harri V, a anwyd yng Nghastell Trefynwy",
        "-> place-abergavenny-priory.html | Priordy’r Santes Fair, y Fenni",
        "-> place-usk-priory.html | Priordy Brynbuga, lleianod y Santes Fair",
        "-> place-tintern.html | Abaty Tyndyrn, i lawr Gwy",
        "-> place-caerleon.html | Caerllion, dinas Arthur yn Hanes Sieffre",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
