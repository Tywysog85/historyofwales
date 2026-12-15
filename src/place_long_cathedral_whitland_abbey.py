"""Abaty Hendy-gwyn, Whitland Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "whitland-abbey" (a new
place, its line in src/places2.py). The town of Hendy-gwyn and Hywel Dda's White House have their own page,
place-hendygwyn.html (LONG["hendygwyn"], place_long_kings.py), and the town page town-whitland.html.

New sources, prefix wta- (read 15 Dec 2026): the Monastic Wales database entries for Whitland (site 36 and the events of
1258 and 1539); Gerald of Wales's Itinerary (Hoare's translation, Project Gutenberg); Samuel Lewis's Topographical
Dictionary of Wales (1849), Lampeter and Lampeter Velfrey; Mary Curtis, The Antiquities of Laugharne (1880), pp. 235-241,
on archive.org. Keys already in the repo are reused: g76-coflein-whitland, g70-cadw-whitland, lp-hendygwyn-coflein,
td2711a-lloyd2-whitland, td2711a-lloyd2-abbots, f33c-lewis-llangan, g10-mw-whitland, mrg-brut, g07-monastic-strata,
g76-dwb-nanmor, g76-dwb-hywel. House rules (EDITORIAL.md): the Lord Rhys and his house told proudly; never "Celts".
Not used: Lewis's story of an abbot of "Tŷ Gwyn" defending Cadwaladr's castle of Cynfael (the Brut gives Morfran, abbot
of Tywyn, not Whitland)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Lampeter universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd a Llanbed)")

CITES["wta-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Whitland (Abbey), also known as Albalanda, Abaty Hendy-gwyn, Y Ty Gwyn ar Daf",
    _MW_BY[0], _MW_BY[1],
    "Founded by Bernard, bishop of St Davids (1115–1148), and supported by the native Welsh; dedicated to the Virgin Mary; "
    "the first of two houses in Wales colonised direct from Clairvaux; about 1151, after Bernard's death, the community "
    "moved to Whitland; in the late 1160s Rhys ap Gruffudd took over the patronage and added to the endowments, and by "
    "1166 he had confirmed and extended the original grant of Hendy-gwyn ar Daf; daughter houses at Strata Florida (1164), "
    "Strata Marcella (1170) and Cwmhir (1176), and in Ireland at Comber, Co. Down (25 January 1200) and Tracton, Co. Cork "
    "(1224); 1186, Rhys's son Cadwaladr buried there; 1188, Gerald of Wales and Archbishop Baldwin stayed while preaching "
    "the Crusade; abbots from Ireland on their way to the General Chapter at Cîteaux often broke their journey there; 1247, "
    "the abbey invaded by Nicholas, lord of Cemais, Patrick de Chaworth and Stephen Bauzan with a band of knights; 1258, "
    "plundered; 1271, Maredudd ap Rhys Gryg buried at the steps of the high altar; about 1291 the Taxatio put its income at "
    "£43 15s 4d; Edward I stayed there on 5 June 1295; about 1405 the abbot was accused of supporting Glyn Dŵr; about 1440 "
    "Abbot David (1433–43) said war and fire had left revenues that could barely keep him and eight monks; about 1535 the "
    "Valor put its net income at just over £135; little survives, but the church plan was recovered by excavation in "
    "1926, the foundations and piers of the church remain, cloister walls stand in a nineteenth-century walled garden, and "
    "further remains lie to the west; access: private, but the ruins are visible from the road.",
    "Fe’i sefydlwyd gan Bernard, esgob Tyddewi (1115–1148), a châi gefnogaeth y Cymry brodorol; fe’i cysegrwyd i’r Forwyn "
    "Fair; y cyntaf o ddau dŷ yng Nghymru a wladychwyd yn syth o Clairvaux; tua 1151, wedi marw Bernard, symudodd y gymuned "
    "i Hendy-gwyn; ddiwedd y 1160au cymerodd Rhys ap Gruffudd y nawdd ac ychwanegu at y gwaddol, ac erbyn 1166 roedd wedi "
    "cadarnhau ac ehangu’r rhodd wreiddiol o Hendy-gwyn ar Daf; merch-dai yn Ystrad Fflur (1164), Ystrad Marchell (1170) a "
    "Chwm-hir (1176), ac yn Iwerddon yn Comber, Swydd Down (25 Ionawr 1200) a Tracton, Swydd Corc (1224); 1186, claddu "
    "Cadwaladr fab Rhys yno; 1188, arhosodd Gerallt Gymro a’r Archesgob Baldwin yno wrth bregethu’r Groesgad; byddai "
    "abadau o Iwerddon ar eu ffordd i’r Cabidwl Cyffredinol yn Cîteaux yn aml yn torri’u taith yno; 1247, ymosododd "
    "Nicholas, arglwydd Cemais, Patrick de Chaworth a Stephen Bauzan gyda mintai o farchogion ar yr abaty; 1258, ei "
    "ysbeilio; 1271, claddu Maredudd ap Rhys Gryg ar risiau’r allor fawr; tua 1291 rhoes y Taxatio ei incwm yn £43 15s 4c; "
    "arhosodd Edward I yno ar 5 Mehefin 1295; tua 1405 cyhuddwyd yr abad o gefnogi Glyndŵr; tua 1440 dywedodd yr Abad "
    "Dafydd (1433–43) fod rhyfel a thân wedi gadael incwm a prin a gynhaliai ef ac wyth mynach; tua 1535 rhoes y Valor ei "
    "incwm clir ychydig dros £135; ychydig sydd wedi goroesi, ond adferwyd cynllun yr eglwys drwy gloddio yn 1926, erys "
    "sylfeini a philerau’r eglwys, saif muriau’r clwysty mewn gardd furiog o’r bedwaredd ganrif ar bymtheg, ac i’r "
    "gorllewin mae olion porthdy, fe ymddengys; mynediad: preifat, ond gellir gweld yr adfeilion o’r ffordd.",
    url="https://www.monasticwales.org/site/36")

CITES["wta-mw-1258"] = src(
    "Monastic Wales", "Monastic Wales", "Whitland, 1258: Plundered (event record)", _MW_BY[0], _MW_BY[1],
    "Whitland was plundered by royalists on 4 February 1258, and servants of the abbey were killed in the skirmish "
    "(Annales Cambriae, Rolls Series, p. 40; D. H. Williams, The Welsh Cistercians, p. 28).",
    "Ysbeiliwyd Hendy-gwyn gan wŷr y brenin ar 4 Chwefror 1258, a lladdwyd gweision yr abaty yn yr ysgarmes (Annales "
    "Cambriae, cyfres y Rolls, t. 40; D. H. Williams, The Welsh Cistercians, t. 28).",
    url="https://www.monasticwales.org/event/618")

CITES["wta-mw-1539"] = src(
    "Monastic Wales", "Monastic Wales", "Whitland, 1539: Dissolution (event record)", _MW_BY[0], _MW_BY[1],
    "Whitland was dissolved under the Act of Suppression of 1536, but it was refounded in April 1537, Abbot William paying "
    "the large sum of £400 to keep his house in being; John Leland the antiquary visited the abbey at this time; it was "
    "finally closed in February 1539, when five monks were living there.",
    "Diddymwyd Hendy-gwyn dan Ddeddf Diddymu 1536, ond fe’i hailsefydlwyd ym mis Ebrill 1537, a’r Abad Wiliam yn talu’r "
    "swm mawr o £400 i gadw’i dŷ; ymwelodd John Leland yr hynafiaethydd â’r abaty bryd hynny; fe’i caewyd yn derfynol ym "
    "mis Chwefror 1539, pan oedd pum mynach yn byw yno.",
    url="https://www.monasticwales.org/event/173")

CITES["wta-gerald-1188"] = src(
    "Gerald of Wales", "Gerallt Gymro", "The Itinerary through Wales, book I, chapters 10 and 11, and book II, chapter 4, with Hoare's note {75a}",
    "Gerald of Wales, trans. Sir Richard Colt Hoare; Project Gutenberg text", "Gerallt Gymro, cyf. Syr Richard Colt Hoare; testun Project Gutenberg",
    "On the journey from Carmarthen towards the Cistercian monastery called Alba Domus the archbishop's party passed on, "
    "and men were signed with the cross at Alba Domus; at Pont Stephen (Lampeter) the archbishop and archdeacon preached, "
    "with two abbots of the Cistercian order, John of Albadomus and Sisillus of Strata Florida, ‘who faithfully attended "
    "us in those parts, and as far as North Wales’. Hoare's note: Alba Domus was called in Welsh Ty Gwyn ar Daf, the White "
    "House on the river Taf; Wharton's Anglia Sacra records that in 1143 the Cistercian monks now at Alba Landa were "
    "brought into West Wales by Bishop Bernard.",
    "Ar y daith o Gaerfyrddin tua’r fynachlog Sistersaidd a elwid Alba Domus aeth mintai’r archesgob yn ei blaen, a "
    "chymerodd dynion y groes yn Alba Domus; yn Llanbedr Pont Steffan pregethodd yr archesgob a’r archddiacon, gyda dau "
    "abad o’r urdd Sistersaidd, Ioan o Alba Domus a Sisillus o Ystrad Fflur, a fu’n gymdeithion ffyddlon iddynt yn y "
    "parthau hynny a hyd at Ogledd Cymru. Nodyn Hoare: gelwid Alba Domus yn Gymraeg yn Dŷ Gwyn ar Daf; yn ôl Anglia Sacra "
    "Wharton, yn 1143 daethpwyd â’r mynaich Sistersaidd sydd yn awr yn Alba Landa i Orllewin Cymru gan yr Esgob Bernard.",
    url="https://www.gutenberg.org/cache/epub/1148/pg1148.txt")

CITES["wta-lewis-lampeter"] = src(
    "Lewis, 1849", "Lewis, 1849", "Lampeter (Llan-bedr) Pontstephen, and Lampeter-Velvrey, in A Topographical Dictionary of Wales",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online",
    "At Lampeter in 1188 Baldwin, archbishop of Canterbury, Giraldus Cambrensis, John, abbot of Whitland, and Sisillus, "
    "abbot of Strata Florida, in turn preached the Crusade. In Lampeter Velfrey parish, Pembrokeshire, the inn called "
    "Tavern Spite stands on the site of the old ‘Tavarn y Spytty’, a hospice that belonged to Whitland Abbey, on the bank "
    "of the Taf; and Blaengwyddno, now a farmhouse, was the abbey's grange.",
    "Yn Llanbedr Pont Steffan yn 1188 pregethodd Baldwin, archesgob Caergaint, Gerallt Gymro, Ioan, abad Hendy-gwyn, a "
    "Sisillus, abad Ystrad Fflur, y Groesgad yn eu tro. Ym mhlwyf Llanbedr Efelffre, Sir Benfro, saif y dafarn a elwir "
    "Tafarn-sbeit ar safle’r hen ‘Dafarn y Spytty’, ysbyty neu lety a berthynai i Abaty Hendy-gwyn, ar lan Taf; a "
    "Blaengwyddno, sydd bellach yn ffermdy, oedd maenor yr abaty.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

CITES["wta-curtis-1880"] = src(
    "Curtis, 1880", "Curtis, 1880", "The Antiquities of Laugharne, Pendine, and their Neighbourhoods (2nd edn, 1880), pp. 235–241: Whitland Abbey",
    "Mary Curtis (London: R. Clay, Sons and Taylor, 1880); Internet Archive",
    "Mary Curtis (Llundain: R. Clay, Sons and Taylor, 1880); Internet Archive",
    "The abbey, Ty-gwyn ar Daf, dedicated to St Mary, lies in a valley surrounded by majestic trees, in the parish of "
    "Llangan, five miles from St Clears; its few remains show a building that covered more than an acre; Wharton's Anglia "
    "Sacra gives the coming of the Cistercians under Bishop Bernard in 1143; the Hon. W. H. Yelverton built a mansion on "
    "part of the abbey site; in 1837 the pond in the farmyard was cleared and showed the foundations of cloisters, cells, "
    "the bases of clustered pillars of the church and tiles, one with a lamb and cross; King John's charter of 1214 "
    "confirms the abbey's lands, among them Hen Dy-gwyn, Cefn Cynfarchan, Cilgryman (a farm and mill near Llanboidy), "
    "Sinod on the Cardiganshire coast, and the lands that Rhys ap Gruffudd gave and confirmed by his charter: Blaengwyddno "
    "(a grange near Lampeter Velfrey), Rhuddlan (a grange and mill west of Llanybydder), Maenor Grug-whyl in Llanwenog, "
    "Blaen-bedw, Blaen Saith and Esgair Saith in Penbryn, and a ploughland at Porth Bychan, with gifts of Hywel Sais and "
    "Maelgwn, sons of Rhys.",
    "Mae’r abaty, Tŷ Gwyn ar Daf, a gysegrwyd i’r Santes Fair, mewn dyffryn ynghanol coed mawreddog, ym mhlwyf Llan-gan, "
    "bum milltir o Sanclêr; dengys ei ychydig olion adeilad a orchuddiai fwy nag erw; mae Anglia Sacra Wharton yn rhoi "
    "dyfodiad y Sistersiaid dan yr Esgob Bernard yn 1143; cododd yr Anrh. W. H. Yelverton blasty ar ran o safle’r abaty; "
    "yn 1837 gwagiwyd y pwll ar fuarth y fferm a daeth i’r golwg sylfeini clwystrau, celloedd, troedau pileri clwstwr yr "
    "eglwys a theils, un â oen a chroes; mae siarter y Brenin John yn 1214 yn cadarnhau tiroedd yr abaty, yn eu plith Hen "
    "Dŷ Gwyn, Cefn Cynfarchan, Cilgryman (fferm a melin ger Llanboidy), Sinod ar arfordir Ceredigion, a’r tiroedd a roddodd "
    "Rhys ap Gruffudd ac a gadarnhaodd yn ei siarter: Blaengwyddno (maenor ger Llanbedr Efelffre), Rhuddlan (maenor a "
    "melin i’r gorllewin o Lanybydder), Maenor Grug-whyl yn Llanwenog, Blaen-bedw, Blaen Saith ac Esgair Saith ym "
    "Mhenbryn, ac aradr o dir ym Mhorth Bychan, gyda rhoddion Hywel Sais a Maelgwn, meibion Rhys.",
    url="https://archive.org/details/antiquitiesoflau00curt")

CITES["wta-mw-strataflorida"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Strata Florida (Abbey)", _MW_BY[0], _MW_BY[1],
    "Affiliated to Whitland (mother house); daughter houses Llantarnam (founded 1179), Aberconwy (a colony of Strata "
    "Florida monks settled there in 1186) and the nunnery of Llanllŷr; the official foundation date was 1 June 1164, the "
    "house being colonised by monks from Whitland Abbey.",
    "Yn perthyn i Hendy-gwyn (y mam-dŷ); merch-dai Llantarnam (sefydlwyd 1179), Aberconwy (ymsefydlodd trefedigaeth o "
    "fynaich Ystrad Fflur yno yn 1186) a lleiandy Llanllŷr; y dyddiad sefydlu swyddogol oedd 1 Mehefin 1164, a "
    "gwladychwyd y tŷ gan fynaich o Abaty Hendy-gwyn.",
    url="https://www.monasticwales.org/site/32")

LONG["whitland-abbey"] = dict(
    en=[
        "Abaty Hendy-gwyn, Whitland Abbey, lies in a quiet wooded valley a mile north of the town of Whitland, on the little "
        "river Gronw in the far west of Carmarthenshire. It was the first Cistercian house of the Cymry (the Welsh): its monks "
        "came straight from Clairvaux in Burgundy, the abbey of St Bernard himself, and from it the white monks spread through "
        "Wales until nearly every Welsh abbey could trace its family back to this valley.[[cite:wta-mw-site,g76-coflein-whitland,td2711a-lloyd2-whitland]]",
        "|| Founded | 1140, by Bernard, bishop of St Davids[[cite:g70-cadw-whitland,wta-mw-site]]",
        "|| Moved here | About 1151, from Trefgarn[[cite:td2711a-lloyd2-whitland,g76-coflein-whitland]]",
        "|| Mother house | Clairvaux, in Burgundy[[cite:wta-mw-site,lp-hendygwyn-coflein]]",
        "|| Dedicated | To St Mary[[cite:wta-mw-site,f33c-lewis-llangan]]",
        "|| Great patron | The Lord Rhys[[cite:td2711a-lloyd2-whitland,wta-mw-site]]",
        "|| Closed | February 1539[[cite:wta-mw-1539]]",
        "## Bishop Bernard and the Monks of Clairvaux",
        "The Cistercians were the great reforming order of the twelfth century. They had begun at Cîteaux in Burgundy in 1098, "
        "and under St Bernard of Clairvaux they spread across Europe, seeking lonely places far from towns where they could "
        "pray, work with their hands and live by a strict rule. They wore habits of plain undyed wool, and so the people called "
        "them the white monks.[[cite:g78-lloyd2-cistercians]] Tintern, on the Wye, had come first in 1131, founded by a Norman "
        "lord, Walter de Clare of Chepstow.[[cite:g07-cadw-tintern]] The house that would belong to the Cymry began a few years later, "
        "in the west.",
        "Bernard, bishop of St Davids from 1115 to 1148, brought the white monks into his diocese. J. E. Lloyd, the great "
        "historian of medieval Wales, tells that the bishop gave them a place at Trefgarn in Deugleddyf, in the heart of "
        "Pembrokeshire.[[cite:td2711a-lloyd2-whitland]] Cadw gives the founding year as 1140, and the old annals kept by "
        "Wharton record that in 1143 the Cistercian monks who were afterwards at Alba Landa were brought into west Wales by "
        "Bishop Bernard.[[cite:g70-cadw-whitland,wta-gerald-1188]] Whitland was one of only two houses in Wales to be settled "
        "straight from Clairvaux, the mother abbey of St Bernard.[[cite:wta-mw-site,lp-hendygwyn-coflein]]",
        "## The White Moor on the Gronw",
        "Trefgarn was only the first home. After Bishop Bernard died, about 1151, the community moved east to the "
        "neighbourhood of Y Tŷ Gwyn ar Daf, the White House on the Taf, where Hywel Dda had held his famous council in the "
        "tenth century.[[cite:td2711a-lloyd2-whitland,wta-mw-site]] Lloyd points out that the abbey was not built on the banks "
        "of the Taf itself but a mile away, on the river Gronw, and that its true name is Blanchland, Whitland or Alba Landa, "
        "the White Moor. The site and other lands round about were the gift of one John of Torrington.[[cite:td2711a-lloyd2-whitland]] "
        "Coflein records that the monks were certainly on this site by 1151.[[cite:g76-coflein-whitland]]",
        "So the abbey carried two names, and both are still in use. The Latin Alba Landa gave the English name of the town, "
        "Whitland, while the Welsh called the abbey Tŷ Gwyn ar Daf, keeping the memory of Hywel’s White House.[[cite:lp-hendygwyn-coflein,wta-gerald-1188]] "
        "Coflein ties the white land to the monks themselves as well, the men in undyed wool who farmed it.[[cite:lp-hendygwyn-coflein]] "
        "Their church was dedicated to St Mary, as every Cistercian church was.[[cite:wta-mw-site,f33c-lewis-llangan]]",
        "## The Lord Rhys and His Gifts",
        "The abbey was founded by a bishop, but it grew under a prince. In the 1160s Rhys ap Gruffudd, the Lord Rhys, ruler "
        "of Deheubarth, took Whitland under his protection, and by 1166 he had confirmed and enlarged its first grant of land "
        "at Hendy-gwyn ar Daf.[[cite:wta-mw-site]] Lloyd lists his gifts: lands in Ystlwyf and Efelffre, in Emlyn, in "
        "Cantref Mawr and in Ceredigion, among them the rich meadows of Rhuddlan Teifi, which the monks went on to hold "
        "against the canons of Talley.[[cite:td2711a-lloyd2-whitland]]",
        "King John’s charter of 1214, which confirmed everything the monks held, gives a long roll of the places Rhys had "
        "given them. Among them were Blaengwyddno, a grange near Lampeter Velfrey; Rhuddlan, a grange and mill west of "
        "Llanybydder; Maenor Grug-whyl in Llanwenog; Blaen Saith and Esgair Saith in Penbryn on the coast of Ceredigion; "
        "and a ploughland at Porth Bychan. Rhys’s sons Hywel Sais and Maelgwn added gifts of their own.[[cite:wta-curtis-1880]] "
        "The same charter names Cefn Cynfarchan, a little east of Llanfallteg, as part of the abbey’s first endowment.[[cite:wta-curtis-1880,td2711a-lloyd2-abbots]]",
        "Those lands were the monks’ farms. The Cistercians worked them through granges, outlying farms run by lay brothers, "
        "and the hill pastures of Wales suited their sheep and cattle well.[[cite:td2711a-lloyd2-whitland]] On the road west, "
        "where the old way crossed the Taf, the abbey kept a hospice for travellers. Its name lives on in the village of "
        "Tavernspite, from Tafarn y Spytty, the inn of the hospice.[[cite:wta-lewis-lampeter]]",
        "## A Welsh Abbot and a Prince’s Son",
        "Whitland quickly became a Welsh house in spirit. About 1165 it was ruled by a Welshman, Abbot Cynan, whom Gerald of "
        "Wales praised as a good and devout man, and Lloyd saw in this how soon the Cymry had found their place in the "
        "Cistercian world.[[cite:td2711a-lloyd2-whitland]]",
        "The Lord Rhys gave Whitland the highest mark of his trust. His son Maredudd had been blinded as a hostage by Henry II "
        "after the king’s invasion of 1165 was driven back on the Berwyn mountains. Rhys sent him to Whitland, and Maredudd "
        "Ddall, Maredudd the Blind, spent his youth, his manhood and his old age among the monks, dying there as a monk of "
        "Whitland in 1239.[[cite:td2711a-lloyd2-whitland]] Another of Rhys’s sons, Cadwaladr, was buried at the abbey in 1186.[[cite:wta-mw-site]]",
        "## Mother of the Welsh Abbeys",
        "Lloyd calls Whitland the mother house of all the Cistercian foundations of Welsh origin.[[cite:td2711a-lloyd2-whitland]] "
        "Its first daughter was Strata Florida, Ystrad Fflur, in Ceredigion, officially founded on 1 June 1164 with monks from "
        "Whitland. When the Lord Rhys took Cardigan the next year he became Strata Florida’s patron too, and it grew into the "
        "great abbey of his house.[[cite:g07-monastic-strata,wta-mw-site]]",
        "The second daughter went far to the north-east. On 22 July 1170 a colony of Whitland monks settled at Strata "
        "Marcella, Ystrad Marchell, on the Severn near Welshpool, on land given by Owain Cyfeiliog, the poet-prince of southern "
        "Powys.[[cite:td2711a-lloyd2-whitland,wta-mw-site]] A third went to Cwmhir in Maelienydd in 1176.[[cite:wta-mw-site,g78-lloyd2-cistercians]] "
        "Strata Marcella even carried its mother’s name: in the old records it is Alba Domus de Stratmargel, the White House "
        "of Stratmargel, just as Gerald called Whitland itself Alba Domus, the White House on the Taf.[[cite:u0712a-gerald-powys,wta-gerald-1188]]",
        "The daughters had daughters of their own. Strata Florida sent monks to Llantarnam and to Aberconwy, Cwmhir to Cymer, "
        "and Strata Marcella to Valle Crucis, so that Coflein counts Whitland as the mother house of seven other Welsh abbeys.[[cite:wta-mw-strataflorida,g78-lloyd2-cistercians,g76-coflein-whitland]] "
        "On 28 January 1201 it was at the asking of the abbots of Whitland, Strata Florida, Strata Marcella and Cwmhir that "
        "Madog ap Gruffudd of northern Powys settled the monks at Valle Crucis.[[cite:td2711a-lloyd2-whitland]]",
        "The family reached across the sea as well. On 25 January 1200 Whitland founded a daughter house at Comber in County "
        "Down, and in 1224 a second at Tracton in County Cork.[[cite:wta-mw-site,g76-coflein-whitland]] Irish abbots on their "
        "way to the General Chapter of the order at Cîteaux often broke their journey at Whitland, a reminder that this "
        "valley in Carmarthenshire stood on one of the great roads of the Cistercian world.[[cite:wta-mw-site]]",
        "## Gerald and the Archbishop, 1188",
        "In Lent 1188 Baldwin, archbishop of Canterbury, rode through Wales preaching the Third Crusade, with Gerald of Wales "
        "beside him. From Carmarthen they came to the Cistercian monastery that Gerald calls Alba Domus, the White House, and "
        "stayed there, and men took the cross at the abbey before the party went on over the Taf and the Cleddau to "
        "Haverfordwest.[[cite:wta-gerald-1188,wta-mw-site]]",
        "The abbot of Whitland did not stay at home. When the archbishop preached later at Lampeter, John, abbot of Whitland, "
        "preached beside him with Sisillus, abbot of Strata Florida, and Gerald records that the two abbots went faithfully "
        "with them through those parts and as far as north Wales.[[cite:wta-gerald-1188,wta-lewis-lampeter]]",
        "## Abbots in the Service of Wales",
        "Men of Whitland were wanted for high office. When the chapter of St Davids chose a new bishop at the end of the "
        "twelfth century, one of the four names it put forward, beside Gerald’s, was Abbot Peter of Whitland, a man born in "
        "the cathedral city itself.[[cite:td2711a-lloyd2-abbots]]",
        "In 1215 another abbot of Whitland, Cadwgan, became bishop of Bangor. He was the son of a priest famed for his "
        "preaching in Cymraeg (Welsh), and he stood high in the favour of Llywelyn ab Iorwerth. Lloyd judged that what history "
        "has to tell of him is to his credit: in 1234 he bought a shipload of corn in Ireland to feed the poor of his "
        "diocese, and in 1236 he laid down his bishopric to end his days as a monk at Dore.[[cite:td2711a-lloyd2-abbots]]",
        "Whitland also kept the history of Wales. The Cronica de Wallia, a Latin chronicle of Welsh events from 1190 to 1266, "
        "survives in a manuscript of the late thirteenth century now at Exeter Cathedral, and Monastic Wales notes that this "
        "version was compiled at Whitland Abbey.[[cite:g10-mw-whitland]]",
        "## The Wars of the Thirteenth Century",
        "An abbey so close to the princes could not escape their wars. In 1247 Nicholas, lord of Cemais, Patrick de Chaworth "
        "and Stephen Bauzan broke into the abbey with a band of knights.[[cite:wta-mw-site]] On 4 February 1258, in the year "
        "when the Welsh lords were rallying to Llywelyn ap Gruffudd, Whitland was plundered by the king’s men, and servants of "
        "the abbey were killed in the fighting.[[cite:wta-mw-1258]] Cadw records that the abbey was damaged in the wars of "
        "that century.[[cite:g70-cadw-whitland]]",
        "The princes of Deheubarth still chose it for their graves. Maredudd ap Rhys Gryg, grandson of the Lord Rhys and lord "
        "of Dryslwyn, died on 27 July 1271, and the Welsh chronicle records that he was buried at Whitland, ‘in the great "
        "church, on the steps in front of the high altar’.[[cite:mrg-brut,wta-mw-site]]",
        "Three years later the abbots stood up for the Prince of Wales himself. In 1274, when the bishop of St Asaph brought "
        "charges against Llywelyn ap Gruffudd, the abbots of Whitland, Strata Florida, Cwmhir, Strata Marcella, Aberconwy, "
        "Cymer and Valle Crucis joined in his defence and assured the pope that the prince was a prominent and vigorous "
        "champion of their order.[[cite:td2711a-lloyd2-abbots]]",
        "The wars of conquest left their mark. About 1291 the church taxation valued Whitland’s income at only £43 15s 4d, "
        "which Monastic Wales links with the damage of the Edwardian wars, and on 5 June 1295, during the rising of that year, "
        "Edward I himself stayed at the abbey.[[cite:wta-mw-site]]",
        "## Glyndŵr and the Later Abbey",
        "When Owain Glyndŵr rose, Whitland’s abbot was not silent. About 1405 he was accused of being a rebel and of "
        "supporting Glyndŵr.[[cite:wta-mw-site]] The cost of those years was heavy. About 1440 Abbot David, who ruled from "
        "1433 to 1443, reported that war and fire had left the house with revenues that could barely keep him and his eight "
        "monks, and Cadw also records eight monks by 1440.[[cite:wta-mw-site,g70-cadw-whitland]]",
        "Whitland still had friends among the poets. The Dictionary of Welsh Biography names Tŷ Gwyn ar Daf as the resting "
        "place of Dafydd Nanmor, the fifteenth-century poet who sang to the Tudors and to Rhys ap Maredudd of Tywyn.[[cite:g76-dwb-nanmor]] "
        "By the time of the Valor Ecclesiasticus of 1535 the abbey’s net income stood at just over £135.[[cite:wta-mw-site]]",
        "## The Dissolution",
        "The Act of Suppression of 1536 closed the smaller religious houses, and Whitland was among them. Yet the monks did "
        "not give up. In April 1537 the abbey was founded anew, Abbot William paying the great sum of £400 to keep his house "
        "alive. John Leland, the king’s antiquary, visited it in those last years. The reprieve lasted less than two years: "
        "the abbey closed for good in February 1539, when five monks were living there.[[cite:wta-mw-1539]]",
        "Its lands passed to new owners. Samuel Lewis records that in the thirty-sixth year of Henry VIII the site was granted "
        "to Henry Audley and John Cordel.[[cite:f33c-lewis-llangan]] The buildings were taken down after 1536, and Cadw records "
        "that the stone was carried off to be used at Laugharne Castle.[[cite:g70-cadw-whitland]]",
        "## Hywel’s White House",
        "The ground around the abbey was famous long before the monks came. Near here stood Tŷ Gwyn ar Daf, where Hywel Dda "
        "called men from every part of his kingdom to set the law of Wales in order, the law that the Cymry kept for "
        "centuries after.[[cite:g76-dwb-hywel,lp-hendygwyn-coflein]] Samuel Lewis wrote that the king stayed there with his "
        "whole court through Lent, in prayer, while the laws were made.[[cite:f33c-lewis-llangan]] The story of Hywel’s "
        "council and of the town that grew up by the Taf is told on the page for Hendy-gwyn.",
        "## Finding the Abbey Again",
        "For three centuries after the Dissolution little was seen of the abbey above ground. Then in 1837 a pond in the "
        "farmyard that covered part of the site was drained, and the bases of several clustered pillars of the church came to "
        "light, with foundations of the cloisters and cells, a doorway and glazed tiles.[[cite:f33c-lewis-llangan,wta-curtis-1880]] "
        "One tile bore the figure of a lamb with a cross.[[cite:wta-curtis-1880]] Later in the century the Hon. W. H. Yelverton "
        "built a mansion on part of the abbey’s ground.[[cite:wta-curtis-1880]]",
        "In 1926 the Carmarthenshire Antiquarian Society dug on the site and recovered the plan of the church.[[cite:g76-coflein-whitland,wta-mw-site]] "
        "It was a large cross-shaped church with a long nave of eight bays, a building worthy of the mother of the Welsh "
        "abbeys.[[cite:g70-cadw-whitland]]",
        "## Whitland Abbey Today",
        "The remains lie on private land, but they can be seen from the road.[[cite:wta-mw-site]] The stone foundations and "
        "the piers of the church still stand low in the grass, the walls of the cloister ranges are built into a walled "
        "garden of the nineteenth century, and more remains lie to the west.[[cite:g76-coflein-whitland,wta-mw-site]] "
        "Cadw protects them as a listed building, the remains of Whitland Abbey together with the garden walls.[[cite:g70-cadw-whitland]] "
        "In the town a mile to the south, the Hywel Dda Centre and its garden honour the lawgiver king.[[cite:g03-discover-whitland]]",
        "From Trefgarn to the Gronw, from Bishop Bernard to the Lord Rhys, Whitland gave Wales its own Cistercians. Its "
        "monks went out to Strata Florida, Strata Marcella and Cwmhir, its daughters filled the land from Aberconwy to "
        "Llantarnam, its abbots served the princes and its chroniclers kept their story. The church on the Gronw is down to "
        "its foundations now, but the family it began built the great abbeys of Wales, and they still carry its name.",
        "-> place-hendygwyn.html | Hendy-gwyn, where Hywel Dda made the law",
        "-> town-whitland.html | The town of Whitland",
        "-> place-strataflorida.html | Strata Florida, Whitland’s first daughter",
        "-> place-strata-marcella.html | Strata Marcella, the abbey of the princes of Powys",
        "-> place-cwmhir.html | Abbey Cwmhir",
        "-> place-vallecrucis.html | Valle Crucis, a granddaughter of Whitland",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, the abbey’s patron",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, buried before the high altar",
        "-> person-hywel-dda.html | Hywel Dda, the lawgiver",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Abaty Hendy-gwyn mewn cwm coediog tawel filltir i’r gogledd o dref Hendy-gwyn, ar lan afon fechan Gronw ym "
        "mhen pellaf gorllewin Sir Gaerfyrddin. Hwn oedd tŷ Sistersaidd cyntaf y Cymry: daeth ei fynaich yn syth o Clairvaux "
        "ym Mwrgwyn, abaty Sant Bernard ei hun, ac ohono ymledodd y mynaich gwynion drwy Gymru nes y gallai bron pob abaty "
        "Cymreig olrhain ei dras yn ôl i’r cwm hwn.[[cite:wta-mw-site,g76-coflein-whitland,td2711a-lloyd2-whitland]]",
        "|| Sefydlu | 1140, gan Bernard, esgob Tyddewi[[cite:g70-cadw-whitland,wta-mw-site]]",
        "|| Symud yma | Tua 1151, o Drefgarn[[cite:td2711a-lloyd2-whitland,g76-coflein-whitland]]",
        "|| Mam-dŷ | Clairvaux, ym Mwrgwyn[[cite:wta-mw-site,lp-hendygwyn-coflein]]",
        "|| Cysegriad | I’r Santes Fair[[cite:wta-mw-site,f33c-lewis-llangan]]",
        "|| Prif noddwr | Yr Arglwydd Rhys[[cite:td2711a-lloyd2-whitland,wta-mw-site]]",
        "|| Cau | Chwefror 1539[[cite:wta-mw-1539]]",
        "## Yr Esgob Bernard a Mynaich Clairvaux",
        "Y Sistersiaid oedd urdd ddiwygiadol fawr y ddeuddegfed ganrif. Dechreuasant yn Cîteaux ym Mwrgwyn yn 1098, a than "
        "Sant Bernard o Clairvaux ymledasant ar draws Ewrop, gan geisio lleoedd unig ymhell o’r trefi lle gallent weddïo, "
        "gweithio â’u dwylo a byw dan reol lem. Gwisgent abidau o wlân plaen heb ei liwio, ac felly fe’u galwyd gan y bobl yn "
        "fynaich gwynion.[[cite:g78-lloyd2-cistercians]] Daeth Tyndyrn, ar afon Gwy, yn gyntaf yn 1131, wedi’i sefydlu gan "
        "arglwydd Normanaidd, Walter de Clare o Gas-gwent.[[cite:g07-cadw-tintern]] Dechreuodd y tŷ a fyddai’n eiddo i’r Cymry ychydig "
        "flynyddoedd wedyn, yn y gorllewin.",
        "Bernard, esgob Tyddewi o 1115 hyd 1148, a ddaeth â’r mynaich gwynion i’w esgobaeth. Mae J. E. Lloyd, hanesydd mawr "
        "Cymru’r Oesoedd Canol, yn adrodd i’r esgob roi iddynt le yn Nhrefgarn yn Neugleddyf, ynghanol Sir Benfro.[[cite:td2711a-lloyd2-whitland]] "
        "Mae Cadw yn rhoi 1140 yn flwyddyn y sefydlu, ac mae’r hen gofnodion a gadwodd Wharton yn dweud mai yn 1143 y daeth "
        "yr Esgob Bernard â’r mynaich Sistersaidd a fu wedyn yn Alba Landa i orllewin Cymru.[[cite:g70-cadw-whitland,wta-gerald-1188]] "
        "Hendy-gwyn oedd un o ddau dŷ yn unig yng Nghymru a wladychwyd yn syth o Clairvaux, mam-abaty Sant Bernard.[[cite:wta-mw-site,lp-hendygwyn-coflein]]",
        "## Y Rhos Wen ar Lan Gronw",
        "Dim ond y cartref cyntaf oedd Trefgarn. Wedi marw’r Esgob Bernard, tua 1151, symudodd y gymuned i’r dwyrain i "
        "gyffiniau’r Tŷ Gwyn ar Daf, lle cynhaliasai Hywel Dda ei gyngor enwog yn y ddegfed ganrif.[[cite:td2711a-lloyd2-whitland,wta-mw-site]] "
        "Mae Lloyd yn nodi na chodwyd yr abaty ar lannau Taf ei hun ond filltir i ffwrdd, ar afon Gronw, ac mai ei wir enw yw "
        "Blanchland, Whitland neu Alba Landa, y Rhos Wen. Rhodd un John o Torrington oedd y safle a thiroedd eraill o’i "
        "gwmpas.[[cite:td2711a-lloyd2-whitland]] Mae Coflein yn cofnodi bod y mynaich yn sicr ar y safle hwn erbyn 1151.[[cite:g76-coflein-whitland]]",
        "Felly roedd dau enw ar yr abaty, ac mae’r ddau’n dal ar arfer. Rhoddodd yr enw Lladin Alba Landa ei enw Saesneg i’r "
        "dref, Whitland, tra galwai’r Cymry’r abaty yn Dŷ Gwyn ar Daf, gan gadw cof am Dŷ Gwyn Hywel.[[cite:lp-hendygwyn-coflein,wta-gerald-1188]] "
        "Mae Coflein yn cysylltu’r tir gwyn â’r mynaich eu hunain hefyd, y gwŷr mewn gwlân heb ei liwio a ffermiai’r tir.[[cite:lp-hendygwyn-coflein]] "
        "Cysegrwyd eu heglwys i’r Santes Fair, fel pob eglwys Sistersaidd.[[cite:wta-mw-site,f33c-lewis-llangan]]",
        "## Yr Arglwydd Rhys a’i Roddion",
        "Esgob a sefydlodd yr abaty, ond dan dywysog y tyfodd. Yn y 1160au cymerodd Rhys ap Gruffudd, yr Arglwydd Rhys, "
        "rheolwr Deheubarth, Hendy-gwyn dan ei nawdd, ac erbyn 1166 roedd wedi cadarnhau ac ehangu’r rhodd gyntaf o dir yn "
        "Hendy-gwyn ar Daf.[[cite:wta-mw-site]] Mae Lloyd yn rhestru ei roddion: tiroedd yn Ystlwyf ac Efelffre, yn Emlyn, "
        "yn y Cantref Mawr ac yng Ngheredigion, yn eu plith dolydd breision Rhuddlan Teifi, a gadwodd y mynaich yn erbyn "
        "canoniaid Talyllychau.[[cite:td2711a-lloyd2-whitland]]",
        "Mae siarter y Brenin John yn 1214, a gadarnhaodd y cyfan a ddaliai’r mynaich, yn rhoi rhestr hir o’r lleoedd a "
        "roddodd Rhys iddynt. Yn eu plith roedd Blaengwyddno, maenor ger Llanbedr Efelffre; Rhuddlan, maenor a melin i’r "
        "gorllewin o Lanybydder; Maenor Grug-whyl yn Llanwenog; Blaen Saith ac Esgair Saith ym Mhenbryn ar arfordir "
        "Ceredigion; ac aradr o dir ym Mhorth Bychan. Ychwanegodd meibion Rhys, Hywel Sais a Maelgwn, roddion eu hunain.[[cite:wta-curtis-1880]] "
        "Mae’r un siarter yn enwi Cefn Cynfarchan, ychydig i’r dwyrain o Lanfallteg, yn rhan o waddol cyntaf yr abaty.[[cite:wta-curtis-1880,td2711a-lloyd2-abbots]]",
        "Ffermydd y mynaich oedd y tiroedd hynny. Gweithiai’r Sistersiaid hwy drwy faenorau, ffermydd pell a gedwid gan "
        "frodyr lleyg, ac roedd porfeydd mynydd Cymru’n gweddu’n dda i’w defaid a’u gwartheg.[[cite:td2711a-lloyd2-whitland]] "
        "Ar y ffordd i’r gorllewin, lle croesai’r hen lwybr afon Taf, cadwai’r abaty lety i deithwyr. Mae ei enw’n fyw o hyd "
        "ym mhentref Tafarn-sbeit, o Dafarn y Spytty, tafarn yr ysbyty.[[cite:wta-lewis-lampeter]]",
        "## Abad Cymreig a Mab Tywysog",
        "Daeth Hendy-gwyn yn dŷ Cymreig ei ysbryd yn fuan iawn. Tua 1165 Cymro oedd yn ei reoli, yr Abad Cynan, a ganmolwyd "
        "gan Gerallt Gymro fel gŵr da a duwiol, a gwelai Lloyd yn hyn mor fuan y cafodd y Cymry eu lle yn y byd Sistersaidd.[[cite:td2711a-lloyd2-whitland]]",
        "Rhoddodd yr Arglwydd Rhys yr arwydd uchaf o’i ymddiriedaeth i Hendy-gwyn. Roedd ei fab Maredudd wedi’i ddallu’n "
        "wystl gan Harri II wedi i ymosodiad y brenin yn 1165 gael ei yrru’n ôl ar fynyddoedd y Berwyn. Anfonodd Rhys ef i "
        "Hendy-gwyn, a threuliodd Maredudd Ddall ei ieuenctid, ei ganol oed a’i henaint ymysg y mynaich, gan farw yno’n fynach "
        "yn 1239.[[cite:td2711a-lloyd2-whitland]] Claddwyd mab arall i Rys, Cadwaladr, yn yr abaty yn 1186.[[cite:wta-mw-site]]",
        "## Mam Abatai Cymru",
        "Geilw Lloyd Hendy-gwyn yn fam-dŷ pob sefydliad Sistersaidd o darddiad Cymreig.[[cite:td2711a-lloyd2-whitland]] Ei "
        "merch gyntaf oedd Ystrad Fflur yng Ngheredigion, a sefydlwyd yn swyddogol ar 1 Mehefin 1164 gyda mynaich o "
        "Hendy-gwyn. Pan gipiodd yr Arglwydd Rhys Aberteifi y flwyddyn ganlynol daeth yn noddwr Ystrad Fflur hefyd, a thyfodd "
        "yn abaty mawr ei dylwyth.[[cite:g07-monastic-strata,wta-mw-site]]",
        "Aeth yr ail ferch ymhell i’r gogledd-ddwyrain. Ar 22 Gorffennaf 1170 ymsefydlodd trefedigaeth o fynaich Hendy-gwyn "
        "yn Ystrad Marchell, ar lan Hafren ger y Trallwng, ar dir a roddwyd gan Owain Cyfeiliog, tywysog-fardd de Powys.[[cite:td2711a-lloyd2-whitland,wta-mw-site]] "
        "Aeth y drydedd i Gwm-hir ym Maelienydd yn 1176.[[cite:wta-mw-site,g78-lloyd2-cistercians]] "
        "Cariai Ystrad Marchell enw ei mam hyd yn oed: yn yr hen gofnodion Alba Domus de Stratmargel yw hi, Tŷ Gwyn "
        "Stratmargel, yn union fel y galwai Gerallt Hendy-gwyn ei hun yn Alba Domus, y Tŷ Gwyn ar Daf.[[cite:u0712a-gerald-powys,wta-gerald-1188]]",
        "Cafodd y merched ferched eu hunain. Anfonodd Ystrad Fflur fynaich i Lantarnam ac i Aberconwy, Cwm-hir i’r Cymer, ac "
        "Ystrad Marchell i Lyn y Groes, fel bod Coflein yn cyfrif Hendy-gwyn yn fam-dŷ i saith abaty arall yng Nghymru.[[cite:wta-mw-strataflorida,g78-lloyd2-cistercians,g76-coflein-whitland]] "
        "Ar 28 Ionawr 1201, ar gais abadau Hendy-gwyn, Ystrad Fflur, Ystrad Marchell a Chwm-hir y gosododd Madog ap Gruffudd "
        "o ogledd Powys y mynaich yng Nglyn y Groes.[[cite:td2711a-lloyd2-whitland]]",
        "Estynnodd y teulu dros y môr hefyd. Ar 25 Ionawr 1200 sefydlodd Hendy-gwyn ferch-dŷ yn Comber yn Swydd Down, ac yn "
        "1224 un arall yn Tracton yn Swydd Corc.[[cite:wta-mw-site,g76-coflein-whitland]] Byddai abadau o Iwerddon ar eu "
        "ffordd i Gabidwl Cyffredinol yr urdd yn Cîteaux yn aml yn torri’u taith yn Hendy-gwyn, arwydd bod y cwm hwn yn Sir "
        "Gaerfyrddin ar un o ffyrdd mawr y byd Sistersaidd.[[cite:wta-mw-site]]",
        "## Gerallt a’r Archesgob, 1188",
        "Yng Ngrawys 1188 marchogodd Baldwin, archesgob Caergaint, drwy Gymru yn pregethu’r Drydedd Groesgad, a Gerallt "
        "Gymro wrth ei ochr. O Gaerfyrddin daethant at y fynachlog Sistersaidd a eilw Gerallt yn Alba Domus, y Tŷ Gwyn, ac "
        "aros yno, a chymerodd dynion y groes yn yr abaty cyn i’r fintai fynd yn ei blaen dros Daf a Chleddau i Hwlffordd.[[cite:wta-gerald-1188,wta-mw-site]]",
        "Nid arhosodd abad Hendy-gwyn gartref. Pan bregethodd yr archesgob wedyn yn Llanbedr Pont Steffan, pregethodd Ioan, "
        "abad Hendy-gwyn, wrth ei ochr gyda Sisillus, abad Ystrad Fflur, ac mae Gerallt yn cofnodi i’r ddau abad fynd yn "
        "ffyddlon gyda hwy drwy’r parthau hynny a hyd at ogledd Cymru.[[cite:wta-gerald-1188,wta-lewis-lampeter]]",
        "## Abadau yng Ngwasanaeth Cymru",
        "Roedd galw am wŷr Hendy-gwyn i swyddi uchel. Pan ddewisodd cabidwl Tyddewi esgob newydd ddiwedd y ddeuddegfed ganrif, "
        "un o’r pedwar enw a gynigiodd, ochr yn ochr ag enw Gerallt, oedd yr Abad Pedr o Hendy-gwyn, gŵr a aned yn ninas yr "
        "eglwys gadeiriol ei hun.[[cite:td2711a-lloyd2-abbots]]",
        "Yn 1215 daeth abad arall o Hendy-gwyn, Cadwgan, yn esgob Bangor. Mab ydoedd i offeiriad a oedd yn enwog am ei bregethu "
        "Cymraeg, a safai’n uchel yn ffafr Llywelyn ab Iorwerth. Barnai Lloyd fod yr hyn sydd gan hanes i’w ddweud amdano o’i "
        "blaid: yn 1234 prynodd lond llong o ŷd yn Iwerddon i fwydo tlodion ei esgobaeth, ac yn 1236 rhoes y gorau i’w "
        "esgobaeth i dreulio’i ddyddiau olaf yn fynach yn Dore.[[cite:td2711a-lloyd2-abbots]]",
        "Cadwai Hendy-gwyn hanes Cymru hefyd. Mae’r Cronica de Wallia, cronicl Lladin o ddigwyddiadau Cymru o 1190 hyd 1266, "
        "wedi goroesi mewn llawysgrif o ddiwedd y drydedd ganrif ar ddeg sydd bellach yn Eglwys Gadeiriol Caerwysg, ac mae "
        "Monastic Wales yn nodi mai yn Abaty Hendy-gwyn y lluniwyd y fersiwn hwn.[[cite:g10-mw-whitland]]",
        "## Rhyfeloedd y Drydedd Ganrif ar Ddeg",
        "Ni allai abaty mor agos at y tywysogion ddianc rhag eu rhyfeloedd. Yn 1247 torrodd Nicholas, arglwydd Cemais, "
        "Patrick de Chaworth a Stephen Bauzan i mewn i’r abaty gyda mintai o farchogion.[[cite:wta-mw-site]] Ar 4 Chwefror "
        "1258, yn y flwyddyn pan oedd arglwyddi Cymru’n ymgynnull at Lywelyn ap Gruffudd, ysbeiliwyd Hendy-gwyn gan wŷr y "
        "brenin, a lladdwyd gweision yr abaty yn yr ymladd.[[cite:wta-mw-1258]] Mae Cadw yn cofnodi i’r abaty gael ei ddifrodi "
        "yn rhyfeloedd y ganrif honno.[[cite:g70-cadw-whitland]]",
        "Dewisai tywysogion Deheubarth ef o hyd yn fan eu claddu. Bu farw Maredudd ap Rhys Gryg, ŵyr yr Arglwydd Rhys ac "
        "arglwydd Dryslwyn, ar 27 Gorffennaf 1271, ac mae’r Brut yn cofnodi iddo gael ei gladdu yn Hendy-gwyn, ‘yn yr eglwys "
        "fawr, ar y grisiau o flaen yr allor fawr’.[[cite:mrg-brut,wta-mw-site]]",
        "Dair blynedd wedyn safodd yr abadau dros Dywysog Cymru ei hun. Yn 1274, pan ddygodd esgob Llanelwy gyhuddiadau yn "
        "erbyn Llywelyn ap Gruffudd, ymunodd abadau Hendy-gwyn, Ystrad Fflur, Cwm-hir, Ystrad Marchell, Aberconwy, Cymer a "
        "Glyn y Groes i’w amddiffyn, a sicrhau’r pab fod y tywysog yn bencampwr amlwg ac egnïol i’w hurdd.[[cite:td2711a-lloyd2-abbots]]",
        "Gadawodd rhyfeloedd y goresgyniad eu hôl. Tua 1291 prisiodd treth yr eglwys incwm Hendy-gwyn yn ddim ond £43 15s 4c, "
        "ac mae Monastic Wales yn cysylltu hynny â difrod rhyfeloedd Edward, ac ar 5 Mehefin 1295, adeg gwrthryfel y "
        "flwyddyn honno, arhosodd Edward I ei hun yn yr abaty.[[cite:wta-mw-site]]",
        "## Glyndŵr a’r Abaty Diweddar",
        "Pan gododd Owain Glyndŵr, nid oedd abad Hendy-gwyn yn dawel. Tua 1405 cyhuddwyd ef o fod yn wrthryfelwr ac o gefnogi "
        "Glyndŵr.[[cite:wta-mw-site]] Trwm fu cost y blynyddoedd hynny. Tua 1440 adroddodd yr Abad Dafydd, a reolodd o 1433 hyd "
        "1443, fod rhyfel a thân wedi gadael y tŷ ag incwm a prin a gynhaliai ef a’i wyth mynach, ac mae Cadw hefyd yn cofnodi "
        "wyth mynach erbyn 1440.[[cite:wta-mw-site,g70-cadw-whitland]]",
        "Roedd gan Hendy-gwyn gyfeillion ymhlith y beirdd o hyd. Mae’r Bywgraffiadur yn enwi’r Tŷ Gwyn ar Daf yn fan gorffwys "
        "Dafydd Nanmor, bardd y bymthegfed ganrif a ganodd i’r Tuduriaid ac i Rys ap Maredudd o’r Tywyn.[[cite:g76-dwb-nanmor]] "
        "Erbyn y Valor Ecclesiasticus yn 1535 roedd incwm clir yr abaty ychydig dros £135.[[cite:wta-mw-site]]",
        "## Y Diddymu",
        "Caeodd Deddf Diddymu 1536 y tai crefydd llai, ac roedd Hendy-gwyn yn eu plith. Ond nid ildiodd y mynaich. Ym mis "
        "Ebrill 1537 sefydlwyd yr abaty o’r newydd, a’r Abad Wiliam yn talu’r swm mawr o £400 i gadw’i dŷ’n fyw. Ymwelodd John "
        "Leland, hynafiaethydd y brenin, ag ef yn y blynyddoedd olaf hynny. Llai na dwy flynedd y parhaodd y gohiriad: caeodd "
        "yr abaty am byth ym mis Chwefror 1539, pan oedd pum mynach yn byw yno.[[cite:wta-mw-1539]]",
        "Aeth ei diroedd i berchnogion newydd. Mae Samuel Lewis yn cofnodi i’r safle gael ei roi yn y chweched flwyddyn ar "
        "hugain a deg o deyrnasiad Harri VIII i Henry Audley a John Cordel.[[cite:f33c-lewis-llangan]] Tynnwyd yr adeiladau i "
        "lawr wedi 1536, ac mae Cadw yn cofnodi i’r cerrig gael eu cludo i’w defnyddio yng Nghastell Talacharn.[[cite:g70-cadw-whitland]]",
        "## Tŷ Gwyn Hywel",
        "Roedd y tir o amgylch yr abaty’n enwog ymhell cyn i’r mynaich ddod. Gerllaw safai’r Tŷ Gwyn ar Daf, lle galwodd Hywel "
        "Dda wŷr o bob rhan o’i deyrnas i roi trefn ar gyfraith Cymru, y gyfraith a gadwodd y Cymry am ganrifoedd wedyn.[[cite:g76-dwb-hywel,lp-hendygwyn-coflein]] "
        "Ysgrifennodd Samuel Lewis i’r brenin aros yno gyda’i holl lys drwy’r Grawys, mewn gweddi, tra lluniwyd y cyfreithiau.[[cite:f33c-lewis-llangan]] "
        "Adroddir hanes cyngor Hywel a’r dref a dyfodd ar lan Taf ar dudalen Hendy-gwyn.",
        "## Darganfod yr Abaty Eto",
        "Am dair canrif wedi’r Diddymu ychydig o’r abaty a welid uwchlaw’r ddaear. Yna yn 1837 gwagiwyd pwll ar fuarth y fferm a "
        "orchuddiai ran o’r safle, a daeth troedau sawl piler clwstwr o’r eglwys i’r golwg, gyda sylfeini’r clwystrau a’r "
        "celloedd, drws a theils gwydrog.[[cite:f33c-lewis-llangan,wta-curtis-1880]] Roedd llun oen a chroes ar un deilsen.[[cite:wta-curtis-1880]] "
        "Yn ddiweddarach yn y ganrif cododd yr Anrh. W. H. Yelverton blasty ar ran o dir yr abaty.[[cite:wta-curtis-1880]]",
        "Yn 1926 cloddiodd Cymdeithas Hynafiaethol Sir Gaerfyrddin ar y safle ac adfer cynllun yr eglwys.[[cite:g76-coflein-whitland,wta-mw-site]] "
        "Eglwys fawr ar ffurf croes ydoedd, gyda chorff hir o wyth bae, adeilad teilwng o fam abatai Cymru.[[cite:g70-cadw-whitland]]",
        "## Abaty Hendy-gwyn Heddiw",
        "Mae’r olion ar dir preifat, ond gellir eu gweld o’r ffordd.[[cite:wta-mw-site]] Mae sylfeini carreg a philerau’r "
        "eglwys yn dal yn isel yn y glaswellt, mae muriau adeiladau’r clwysty wedi’u cynnwys mewn gardd furiog o’r bedwaredd "
        "ganrif ar bymtheg, ac mae rhagor o olion i’r gorllewin.[[cite:g76-coflein-whitland,wta-mw-site]] "
        "Mae Cadw yn eu diogelu fel adeilad rhestredig, olion Abaty Hendy-gwyn ynghyd â muriau’r ardd.[[cite:g70-cadw-whitland]] "
        "Yn y dref filltir i’r de, mae Canolfan Hywel Dda a’i gardd yn anrhydeddu’r brenin deddfwr.[[cite:g03-discover-whitland]]",
        "O Drefgarn i lan Gronw, o’r Esgob Bernard i’r Arglwydd Rhys, rhoddodd Hendy-gwyn i Gymru ei Sistersiaid ei hun. Aeth ei "
        "fynaich allan i Ystrad Fflur, Ystrad Marchell a Chwm-hir, llanwodd ei merched y wlad o Aberconwy i Lantarnam, "
        "gwasanaethodd ei abadau’r tywysogion a chadwodd ei groniclwyr eu hanes. Dim ond ei sylfeini sydd ar ôl o’r eglwys ar "
        "lan Gronw bellach, ond y teulu a ddechreuodd yma a gododd abatai mawr Cymru, ac maent yn dal i gario’i enw.",
        "-> place-hendygwyn.html | Hendy-gwyn, lle gwnaeth Hywel Dda y gyfraith",
        "-> town-whitland.html | Tref Hendy-gwyn",
        "-> place-strataflorida.html | Ystrad Fflur, merch gyntaf Hendy-gwyn",
        "-> place-strata-marcella.html | Ystrad Marchell, abaty tywysogion Powys",
        "-> place-cwmhir.html | Abaty Cwm-hir",
        "-> place-vallecrucis.html | Glyn y Groes, wyres i Hendy-gwyn",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, noddwr yr abaty",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, a gladdwyd o flaen yr allor fawr",
        "-> person-hywel-dda.html | Hywel Dda, y deddfwr",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
