"""Castell Carreg Cennen: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Carreg Cennen set (the place, Owain Glyndwr at Carreg Cennen in 1403, Rhys Gryg) are all kept here, prefix cc-.
Every source was opened and read before it went in. Kings are kings and princes are princes (EDITORIAL.md)."""
from person_long_common import src

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"
_ELLIS = _ARCH + "originalletters01elli/originalletters01elli_djvu.txt"
_ELLIS_BY = ("Henry Ellis (ed.), Original Letters Illustrative of English History, second series, vol. I (London: Harding "
             "and Lepard, 1827); British Library, MS Cotton Cleopatra F. III; Internet Archive",
             "Henry Ellis (gol.), Original Letters Illustrative of English History, ail gyfres, cyf. I (Llundain: Harding "
             "and Lepard, 1827); y Llyfrgell Brydeinig, LlS Cotton Cleopatra F. III; Internet Archive")


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


CITES["cc-brut-1248"] = _s(
    "Brut y Tywysogion, 1248", "Brut y Tywysogion, 1248",
    "Brut y Tywysogion, or The Chronicle of the Princes, the year 1248, pp. 334–335",
    "John Williams ab Ithel (ed. and trans.), Rolls Series (London: Longman, 1860); Internet Archive",
    "John Williams ab Ithel (gol. a chyf.), Rolls Series (Llundain: Longman, 1860); Internet Archive",
    ("The Welsh text reads ‘y cauas Rys Vychan ab Rys Mechyll gastell Karrec Kennen drachefyn a rodassei y vam yn dwyllodrus "
     "ym meddyant y Ffreinc o gas ar y mab’; in Williams ab Ithel’s English: ‘Rhys the Little, son of Rhys Mechyll, obtained "
     "the castle of Carreg Cennen back again, which his mother had deceitfully given into the possession of the French, from "
     "hatred towards her son’. Under 1244 the same chronicle records the death of Rhys Mechyll, son of Rhys the Hoarse, son of "
     "the Lord Rhys (p. 331).",
     "Mae’r testun Cymraeg yn darllen ‘y cauas Rys Vychan ab Rys Mechyll gastell Karrec Kennen drachefyn a rodassei y vam yn "
     "dwyllodrus ym meddyant y Ffreinc o gas ar y mab’; yn Saesneg Williams ab Ithel: ‘Rhys the Little, son of Rhys Mechyll, "
     "obtained the castle of Carreg Cennen back again …’. Dan 1244 mae’r un cronicl yn cofnodi marw Rhys Mechyll, mab Rhys "
     "Gryg, mab yr Arglwydd Rhys (t. 331)."),
    url=_ARCH + "brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt")

CITES["cc-brut-rhysgryg"] = _s(
    "Brut y Tywysogion, 1860", "Brut y Tywysogion, 1860",
    "Brut y Tywysogion, or The Chronicle of the Princes, the years 1213–1234, pp. 275–323",
    "John Williams ab Ithel (ed. and trans.), Rolls Series (London: Longman, 1860); Internet Archive",
    "John Williams ab Ithel (gol. a chyf.), Rolls Series (Llundain: Longman, 1860); Internet Archive",
    ("Rhys ‘the Hoarse’ in the chronicle: in 1213 he refused to share a single acre with his nephew young Rhys, was overpowered "
     "in battle, strengthened Dinefwr with men and arms, which young Rhys took with engines and ladders save one tower, and "
     "retired with his wife, sons and household to his brother Maelgwn (pp. 275–277); in 1215 he was freed from the king’s "
     "prison after giving his son and two other hostages; in 1217 Llywelyn had entrusted the castle of Senghenydd to him, and "
     "he destroyed Senghenydd and all the castles of Gower; in 1219 ‘Rhys the Hoarse married the daughter of the earl of "
     "Clare’ (p. 303); in 1223, before Kidwelly, he warned the Welsh to guard against the burgesses and urged them to keep to "
     "the woods (p. 309); in 1227 he was taken at Llanarthne by his son Rhys and freed for the castle of Llandovery (p. 317); "
     "in the war of 1233–4 he joined Maelgwn the Little and Owain ap Gruffudd before Carmarthen, which they fought for three "
     "months, building a bridge over the Tywi, and ‘that year Rhys the Hoarse died at Llandeilo the Great, and was buried in "
     "Menevia, near the grave of his father’ (p. 323).",
     "Rhys Gryg yn y cronicl: yn 1213 gwrthododd rannu un erw â’i nai Rhys Ieuanc, fe’i trechwyd mewn brwydr, cryfhaodd "
     "Ddinefwr â gwŷr ac arfau, a gipiwyd gan Rys Ieuanc â pheiriannau ac ysgolion oddieithr un tŵr, ac aeth â’i wraig, ei "
     "feibion a’i deulu at ei frawd Maelgwn (tt. 275–277); yn 1215 fe’i rhyddhawyd o garchar y brenin wedi rhoi ei fab a dau "
     "wystl arall; yn 1217 roedd Llywelyn wedi ymddiried castell Senghennydd iddo, a dinistriodd Senghennydd a holl gestyll "
     "Gŵyr; yn 1219 priododd ferch iarll Clare (t. 303); yn 1223, o flaen Cydweli, rhybuddiodd y Cymry rhag y bwrdeisiaid ac "
     "annog iddynt gadw i’r coed (t. 309); yn 1227 daliwyd ef yn Llanarthne gan ei fab Rhys a’i ryddhau am gastell "
     "Llanymddyfri (t. 317); yn rhyfel 1233–4 ymunodd â Maelgwn Fychan ac Owain ap Gruffudd o flaen Caerfyrddin, gan ymladd "
     "amdani am dri mis a chodi pont dros Dywi, a’r flwyddyn honno bu farw Rhys Gryg yn Llandeilo Fawr a’i gladdu ym Mynyw "
     "ger bedd ei dad (t. 323)."),
    url=_ARCH + "brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt")

CITES["cc-lloyd2-cennen"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 710 n. and pp. 718–719",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("Lloyd reads the chronicle for 1248 as recording ‘the recovery by Rhys of his castle of Carreg Cennen (in Iscennen), "
     "treacherously handed over by his mother to the French’ (p. 710 n.); in December 1256 Llywelyn ap Gruffudd’s march drove "
     "Rhys Fychan from Dinefwr and Carreg Cennen, and his uncle Maredudd ap Rhys Gryg, restored by Llywelyn, gained the whole "
     "of the Great and the Little Cantref; before that, Lloyd works out from the Charter Rolls, Rhys had held Is Cennen with "
     "Maenor Deilo, Mabudryd and Mabelfyw (p. 719 and n.).",
     "Mae Lloyd yn darllen cronicl 1248 fel cofnod o adennill gan Rys ei gastell Carreg Cennen (yn Is Cennen), a roddwyd yn "
     "dwyllodrus gan ei fam i’r ‘Ffrancod’ (t. 710 n.); ym mis Rhagfyr 1256 gyrrodd ymdaith Llywelyn ap Gruffudd Rys Fychan o "
     "Ddinefwr a Charreg Cennen, ac enillodd ei ewythr Maredudd ap Rhys Gryg, wedi’i adfer gan Lywelyn, y Cantref Mawr a’r "
     "Cantref Bychan i gyd; cyn hynny, yn ôl Lloyd o Roliau’r Siarteri, daliai Rhys Is Cennen gyda Maenor Deilo, Mabudryd a "
     "Mabelfyw (t. 719 a n.)."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["cc-lloyd2-rhysgryg"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 577–581, 619–622, 633–641, 646–652, "
    "657–663, 674–675 and 680",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("Rhys, son of the Lord Rhys and Gwenllian of Powys, was ‘distinguished from his father as “Rhys Fychan” (the Less), or, "
     "more commonly, “Rhys Gryg” (the Hoarse)’, and Lloyd quotes Prydydd y Moch: ‘Rys uychan y gal want … Rys gryc y galwant "
     "… Nyd Rys gryc yn kynnyc kameu’; he usually acted with his eldest brother Gruffudd; in 1195 he and his young brother "
     "Maredudd, by an understanding with the men of Cantref Mawr and Cantref Bychan, took Dinefwr and Llandovery, and their "
     "father held them for a time at Ystrad Meurig (pp. 577–581); in 1204 a compact with his nephews gave him Cantref Mawr "
     "(p. 619); in 1210 he took Llandovery (p. 634); in 1211 he and Maelgwn passed ‘from the royalist to the patriotic side’, "
     "forced the garrison at Aberystwyth to yield and burnt John’s new castle (pp. 636–637); in 1212 he set fire to Swansea "
     "(p. 638); in 1213 he was beaten near Llandeilo, lost Dinefwr and Llandovery and was imprisoned in Carmarthen castle "
     "(pp. 640–641); freed in June 1215 (p. 646), he rode with Llywelyn that December, when ‘the whole chieftaincy of Wales’ "
     "followed him to battle, and at Aberdyfi in 1216 received Cantref Mawr and Cantref Bychan, with Cydweli and Carnwyllion "
     "(pp. 648–649); in 1217 Llywelyn left him to guard the mouth of the Tawe (p. 652); in 1220 Llywelyn persuaded him to give "
     "up Kidwelly, Carnwyllion, Widigada and Gower (p. 659); in 1223 he made peace with Henry III at Montgomery beside Llywelyn "
     "(p. 663); in 1231 he joined Maelgwn the Younger and Owain ap Gruffudd in burning Cardigan to the castle gates (p. 675); "
     "in 1234 ‘the veteran Rhys Gryg was mortally wounded and died not long afterwards at Llandeilo Fawr’ (p. 680).",
     "Roedd Rhys, mab yr Arglwydd Rhys a Gwenllian o Bowys, yn cael ei alw’n ‘Rhys Fychan’ neu, yn amlach, ‘Rhys Gryg’, a "
     "dyfynna Lloyd Brydydd y Moch: ‘Rys uychan y gal want … Rys gryc y galwant … Nyd Rys gryc yn kynnyc kameu’; gweithredai "
     "fel arfer gyda’i frawd hynaf Gruffudd; yn 1195 cipiodd ef a’i frawd ifanc Maredudd Ddinefwr a Llanymddyfri drwy gytundeb "
     "â gwŷr y Cantref Mawr a’r Cantref Bychan, a chadwodd eu tad hwy am gyfnod yn Ystrad Meurig (tt. 577–581); yn 1204 rhoddodd "
     "cytundeb â’i neiaint y Cantref Mawr iddo (t. 619); yn 1210 cipiodd Lanymddyfri (t. 634); yn 1211 trodd ef a Maelgwn at "
     "achos eu gwlad, gorfodi gwarchodlu Aberystwyth i ildio a llosgi castell newydd John (tt. 636–637); yn 1212 rhoddodd "
     "Abertawe ar dân (t. 638); yn 1213 fe’i trechwyd ger Llandeilo, collodd Ddinefwr a Llanymddyfri a’i garcharu yng "
     "nghastell Caerfyrddin (tt. 640–641); wedi’i ryddhau ym Mehefin 1215 (t. 646), marchogodd gyda Llywelyn y Rhagfyr hwnnw, "
     "ac yn Aberdyfi yn 1216 cafodd y Cantref Mawr a’r Cantref Bychan, gyda Chydweli a Charnwyllion (tt. 648–649); yn 1217 "
     "gadawodd Llywelyn ef i warchod aber Tawe (t. 652); yn 1220 perswadiodd Llywelyn ef i ildio Cydweli, Carnwyllion, "
     "Widigada a Gŵyr (t. 659); yn 1223 gwnaeth heddwch â Harri III yn Nhrefaldwyn gyda Llywelyn (t. 663); yn 1231 ymunodd â "
     "Maelgwn Fychan ac Owain ap Gruffudd i losgi Aberteifi hyd byrth y castell (t. 675); yn 1234 clwyfwyd yr hen filwr yn "
     "farwol a bu farw cyn hir yn Llandeilo Fawr (t. 680)."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["cc-morris-caercynan"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, pp. 125–126, 146–147, 200–201, 269–270 and 310–311",
    "J. E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "J. E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("Morris calls the castle Caercynan, ‘locally called “Castell Cennen”’; in 1277 Pain de Chaworth ‘penetrated into the "
     "wilder country to the east and occupied the castle of Caercynan’ by the first week of June, £285 was issued at once for "
     "the repair of Dinefwr and Caercynan, and John Penrhys, a tenant of William de Braose of Gower, was made custodian "
     "(pp. 125–126); from 1280 Bogo de Knoville had the custody of the castles, Caercynan among them, and Dinefwr became ‘the "
     "new strategic centre on the Towy, with Caercynan inland to the east’ (pp. 146–147); in 1283 de Braose’s tenants in Gower "
     "‘migrated to the royal lands of Caercynan, declaring that they would live under the king rather than under a lord "
     "marcher’ (pp. 200–201); in the peace establishment of about 1299–1300 ‘Caercynan is not mentioned at all’ (p. 270); "
     "‘at a distance no one can tell which is castle and which is rock’: it stands on a limestone crag on a spur jutting out "
     "into a valley, with a clear view so that surprise would be impossible, ‘designed purely for defence, as a last refuge if "
     "both Dryslwyn and Dynevor fell’, compact and four-square, with a sheer fall of some 300 feet on the far side (p. 311).",
     "Geilw Morris y castell yn Caercynan, ‘a elwir yn lleol yn Castell Cennen’; yn 1277 treiddiodd Pain de Chaworth i’r wlad "
     "wylltach i’r dwyrain a meddiannu castell Caercynan erbyn wythnos gyntaf Mehefin, rhoddwyd £285 ar unwaith i drwsio "
     "Dinefwr a Chaercynan, a gwnaed John Penrhys, un o denantiaid William de Braose yng Ngŵyr, yn geidwad (tt. 125–126); o "
     "1280 roedd gan Bogo de Knoville ofal y cestyll, Caercynan yn eu plith (tt. 146–147); yn 1283 symudodd tenantiaid de "
     "Braose yng Ngŵyr i diroedd y brenin yng Nghaercynan, gan ddweud y byddai’n well ganddynt fyw dan y brenin na dan "
     "arglwydd y Mers (tt. 200–201); yn nhrefn heddwch tua 1299–1300 ‘nid enwir Caercynan o gwbl’ (t. 270); ‘o bell ni all neb "
     "ddweud pa un yw’r castell a pha un yw’r graig’: saif ar graig galchfaen ar sbardun yn ymwthio i’r dyffryn, ‘wedi’i "
     "gynllunio i amddiffyn yn unig, yn noddfa olaf pe syrthiai Dryslwyn a Dinefwr’, gyda chwymp serth o ryw 300 troedfedd "
     "(t. 311)."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["cc-cadw-lb"] = _s(
    "Cadw, listed building 20923", "Cadw, adeilad rhestredig 20923",
    "Carreg Cennen Castle (listed building 20923, Grade I): history and description",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    ("Ruins of a large castle with Welsh origins, rebuilt after 1283 by John Giffard of Brimpsfield and his son John; the elder "
     "Giffard held it until 1299, except that the crown took it over in 1287–9 during the rising of Rhys ap Maredudd; John "
     "Giffard II was executed in 1321 for his part in the rising against Hugh Despenser, who then held it; in 1340 it was "
     "granted to Henry, later Duke of Lancaster, and passed with the Lancaster estates to the crown on the accession of Henry "
     "IV; most of the building probably came after 1287 and before 1321, following Edward I’s innovations; repairs of 1369 "
     "suggest it was then very neglected; the first written record, 1248; driven out in 1257, lost to Edward I in 1277, "
     "captured by Llywelyn ap Gruffudd’s forces in 1282 and lost again in 1283; taken by Owain Glyndŵr in 1403, when the walls "
     "were said to have been ‘completely destroyed’; Lancastrian in the Wars of the Roses and so rendered unusable by the "
     "Yorkists in 1462; Earl Cawdor (1817–98) restored several wall walks and openings; a square inner ward with a north "
     "gatehouse of two half-octagonal towers with spurred bases, three storeys high, a round north-west tower, a rounded "
     "north-east tower vaulted at ground floor and a chapel tower in the centre of the east side, the chapel reached by a mural "
     "stair from the hall; kitchen, hall and solar along the east side; the south and west sides rise sheer from the cliff; "
     "the barbican approach is by steps with drawbridges to a square tower and a drawbridge over the ditch; a vaulted passage "
     "runs from the south-east corner to the cave below; a lime-kiln survives in the outer ward; ‘one of the outstanding "
     "castles of Britain’.",
     "Adfeilion castell mawr o darddiad Cymreig, a ailgodwyd wedi 1283 gan John Giffard o Brimpsfield a’i fab John; daliodd "
     "y Giffard hynaf ef hyd 1299, ond i’r goron ei gymryd yn 1287–9 yng ngwrthryfel Rhys ap Maredudd; dienyddiwyd John "
     "Giffard II yn 1321 am ei ran yn y gwrthryfel yn erbyn Hugh Despenser, a’i daliodd wedyn; yn 1340 fe’i rhoddwyd i Harri, "
     "Dug Lancaster yn ddiweddarach, ac aeth gydag ystadau Lancaster i’r goron pan esgynnodd Harri IV; codwyd y rhan fwyaf "
     "rhwng 1287 a 1321 yn ôl pob tebyg, yn null arloesol Edward I; mae atgyweiriadau 1369 yn awgrymu esgeulustod mawr; y "
     "cofnod cyntaf, 1248; cipiwyd gan luoedd Llywelyn ap Gruffudd yn 1282; cipiwyd gan Owain Glyndŵr yn 1403, a dywedwyd bod "
     "y muriau wedi’u ‘dinistrio’n llwyr’; Lancastraidd yn Rhyfeloedd y Rhosynnau ac felly fe’i gwnaed yn ddiwerth gan yr "
     "Iorciaid yn 1462; adferodd Iarll Cawdor (1817–98) sawl rhodfa fur; ward fewnol sgwâr gyda phorthdy gogleddol o ddau "
     "dŵr hanner-wythochrog, tŵr crwn yn y gogledd-orllewin, tŵr crwn yn y gogledd-ddwyrain a thŵr capel yng nghanol yr ochr "
     "ddwyreiniol; cegin, neuadd a solar ar yr ochr ddwyreiniol; mae’r ochrau deheuol a gorllewinol yn codi’n serth o’r "
     "clogwyn; barbican â grisiau a phontydd codi; rhodfa fwaog o’r gornel dde-ddwyreiniol i’r ogof islaw; odyn galch yn y "
     "ward allanol; ‘un o gestyll rhagorol Prydain’."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=20923")

CITES["cc-ccc-castle"] = _s(
    "Carreg Cennen Castle & Farm", "Castell a Fferm Carreg Cennen",
    "The Castle", "Carreg Cennen Castle & Farm, Trapp, Llandeilo (the family who own the castle)",
    "Castell a Fferm Carreg Cennen, Trap, Llandeilo (y teulu sy’n berchen ar y castell)",
    ("A cache of Roman coins and four prehistoric skeletons have been found at the site; the Welsh princes of Deheubarth built "
     "the first castle, probably the Lord Rhys in the late 12th century, and what remains dates from Edward I’s period; old "
     "accounts place the first fortress in the time of Urien Rheged, lord of Iskennen, and his son Owain, knights in the "
     "reign of King Arthur, and stories tell of a warrior asleep beneath the castle, awaiting a call from the Welsh; the walk up "
     "from the farmyard takes 10–15 minutes; the barbican was a series of bridges over deep pits, with sharp turns right and "
     "left; the gatehouse had a drawbridge, two portcullises and machicolations and served as the keep; in the inner ward are "
     "baking ovens and two cisterns; the east wing held the north-east tower, kitchen, hall with a central hearth, chapel "
     "tower and the lord’s two rooms; at the south-east corner steps lead down past a postern into a damp limestone cave, "
     "where torches are needed; the passage was lined with stone and vaulted, with pigeon holes forming a dovecote, and the "
     "outer mouth of the fissure was blocked; much of the interior was ruined by demolition in 1462; after the Yorkist victory "
     "of 1461 the castle was destroyed the following spring; later owners were Sir Rhys ap Thomas, the Vaughans of Golden "
     "Grove and the Earls of Cawdor; in 1932 it was placed in the guardianship of the Office of Works; in the 1960s it passed "
     "to Gwilim Morris and family of Castell Farm, and it is privately owned and maintained by Cadw.",
     "Cafwyd celc o ddarnau arian Rhufeinig a phedwar sgerbwd cynhanesyddol ar y safle; tywysogion Cymreig Deheubarth a gododd "
     "y castell cyntaf, yr Arglwydd Rhys ar ddiwedd y 12fed ganrif yn ôl pob tebyg, ac mae’r hyn sy’n weddill o gyfnod Edward I; "
     "mae hen hanesion yn rhoi’r gaer gyntaf yng nghyfnod Urien Rheged, arglwydd Is Cennen, a’i fab Owain, marchogion yn "
     "nheyrnasiad y Brenin Arthur, a sonnir am ryfelwr yn cysgu dan y castell yn disgwyl galwad gan y Cymry; mae’r daith i "
     "fyny o’r buarth yn cymryd 10–15 munud; cyfres o bontydd dros byllau dwfn oedd y barbican; roedd gan y porthdy bont godi, "
     "dau borthcwlis a pheiriannau taflu, a gwasanaethai fel gorthwr; mae grisiau yn y gornel dde-ddwyreiniol yn arwain heibio "
     "i ddrws cefn i ogof galchfaen laith, lle mae angen tortsh; leiniwyd y rhodfa â cherrig a’i chromennu, gyda thyllau "
     "colomennod; difethwyd llawer o’r tu mewn wrth ei ddymchwel yn 1462; yn ddiweddarach bu’n eiddo i Syr Rhys ap Thomas, "
     "Fychaniaid y Gelli Aur ac Ieirll Cawdor; yn 1932 aeth i ofal y Swyddfa Weithfeydd; yn y 1960au aeth i Gwilim Morris a’i "
     "deulu o Fferm y Castell, ac mae’n eiddo preifat a Cadw yn ei gynnal."),
    url="https://www.carregcennencastle.com/the-castle")

CITES["cc-archcamb-1858"] = _s(
    "Archaeologia Cambrensis, 1858", "Archaeologia Cambrensis, 1858",
    "‘Castell Carreg Cennen. No. II. Architectural account’, Archaeologia Cambrensis, third series, vol. IV (January 1858), "
    "pp. 10–15",
    "Cambrian Archaeological Association (London: J. Russell Smith, 1858); Internet Archive",
    "Cymdeithas Hynafiaethau Cymru (Llundain: J. Russell Smith, 1858); Internet Archive",
    ("The castle stands on the highest part of an outlying hill of carboniferous limestone, with a precipice of nearly 100 "
     "feet to the south; a look-out could be kept up and down the Cennen valley and across into the vale of the Towy as far as "
     "Carmarthen, and ‘nothing but a blockade, producing famine, could bring about the surrender of such a fortress’; a cavern "
     "within the hill supplied water at its lower end, reached by a passage partly built and partly cut through the rock; the "
     "1248 chronicle entry proves a notable stronghold here in the mid-13th century; the details of arches, windows and "
     "mouldings and the octagonal gate towers are of the very end of the 13th century or the start of the 14th, ‘all of the "
     "Caernarvon character’; it forms almost a square, 87 feet by 80, with its main entrance to the north between two "
     "octagonal towers with spur buttresses, two sets of portcullis grooves, a kitchen with its oven, a chapel in the upper "
     "storey of a square tower with the foundation of its altar and its piscina, and the principal apartments at the south-east "
     "corner with two-light windows identical in detail with windows at Caernarfon; a narrow doorway leads down by many steps "
     "to the cavern, the passage loopholed for light, ‘not for defence’, and where it turns down into the rock is ‘the abode of "
     "the pigeons’, with square holes cut in the solid rock; ‘it was all a Keep’; the parapet stands on corbels ‘of the true "
     "South Welsh type’.",
     "Saif y castell ar ran uchaf bryn ar wahân o galchfaen carbonifferaidd, gyda dibyn o bron i 100 troedfedd i’r de; gellid "
     "gwylio i fyny ac i lawr dyffryn Cennen a draw i ddyffryn Tywi hyd Gaerfyrddin, ac ‘ni allai dim ond gwarchae a newyn’ "
     "orfodi’r gaer i ildio; rhoddai ogof yn y bryn ddŵr yn ei phen isaf, a gyrhaeddid ar hyd rhodfa wedi’i hadeiladu’n rhannol "
     "a’i thorri’n rhannol drwy’r graig; mae manylion y bwâu, y ffenestri a’r tyrau porth wythochrog o ddiwedd y 13eg ganrif "
     "neu ddechrau’r 14eg, ‘o natur Caernarfon’; mae bron yn sgwâr, 87 troedfedd wrth 80, gyda’r brif fynedfa i’r gogledd rhwng "
     "dau dŵr wythochrog, dwy set o rychau porthcwlis, cegin â’i ffwrn, capel yn llawr uchaf tŵr sgwâr gyda sylfaen yr allor "
     "a’r piscina, a’r prif ystafelloedd yn y gornel dde-ddwyreiniol gyda ffenestri yr un fath â rhai Caernarfon; arwain drws "
     "cul i lawr ar hyd llawer o risiau i’r ogof, a’r rhodfa â thyllau i oleuo, ‘nid i amddiffyn’, a lle mae’n troi i lawr i’r "
     "graig mae ‘cartref y colomennod’; ‘gorthwr oedd y cyfan’; saif y canllaw ar gorbelau ‘o’r math gwir Ddeheuol’."),
    url="https://archive.org/details/sim_archaeologia-cambrensis_1858-01_4_13")

CITES["cc-lewis-llandeilo"] = _s(
    "Lewis, 1849", "Lewis, 1849",
    "‘Llandilo-Vawr’, in A Topographical Dictionary of Wales",
    "Samuel Lewis (London: S. Lewis and Co., 1849); British History Online",
    "Samuel Lewis (Llundain: S. Lewis and Co., 1849); British History Online",
    ("Carreg Cennen stands on the summit of an isolated rock nearly a hundred yards high, at the foot of which flows the Cennen, "
     "‘whence it derives its name’; its building is ascribed by some to a prince named Goronw and by others ‘to Urien Reged, "
     "the remote ancestor of the house of Dynevor, whose ancient territories extended from the river Neath … to the river "
     "Towy’; Roman coins are continually found, and a stone hatchet has been found close by; the castle is finely seen from "
     "Llandybie; a narrow arched passage leads down to a gallery cut in the rock, about fifty yards long, three to twelve feet "
     "wide and four to ten feet high, lit at intervals by openings cut out through the rock, and at its lower end a basin "
     "holding not more than two gallons, into which the water trickles from the roof; from the summit there is ‘an extensive "
     "and almost boundless prospect’; in the south-east of the parish is Llygad Llwchwr, where the Loughor issues from a "
     "limestone rock.",
     "Saif Carreg Cennen ar ben craig unig bron i gan llath o uchder, ac afon Cennen yn llifo wrth ei throed, ‘ac oddi wrthi y "
     "caiff ei henw’; priodolir ei chodi gan rai i bennaeth o’r enw Goronw a chan eraill ‘i Urien Reged, hynafiad pell tŷ "
     "Dinefwr, yr ymestynnai ei diroedd o afon Nedd … hyd afon Tywi’; cafwyd darnau arian Rhufeinig dro ar ôl tro, a bwyell "
     "garreg gerllaw; mae rhodfa gul fwaog yn arwain i lawr at oriel wedi’i thorri yn y graig, tua hanner can llath o hyd, tair "
     "i ddeuddeg troedfedd o led a phedair i ddeg o uchder, wedi’i goleuo gan agoriadau drwy’r graig, ac yn ei phen isaf basn "
     "sy’n dal dim mwy na dau alwyn, lle diferu’r dŵr o’r to; o’r copa ceir ‘golygfa eang a bron yn ddiderfyn’; yn ne-ddwyrain "
     "y plwyf mae Llygad Llwchwr, lle daw afon Llwchwr allan o graig galchfaen."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp524-536")

CITES["cc-lewis-trecastle"] = _s(
    "Lewis, 1849", "Lewis, 1849",
    "‘Trêcastle’ (the hamlet in Iscennen), in A Topographical Dictionary of Wales",
    "Samuel Lewis (London: S. Lewis and Co., 1849); British History Online",
    "Samuel Lewis (Llundain: S. Lewis and Co., 1849); British History Online",
    ("The picturesque and romantic remains of Carreg Cennen Castle stand on a perpendicular isolated rock nearly 300 feet above "
     "the Cennen; the views take in the Vale of the Towy on the right, the vale of Llangyndeyrn in front and the vale of "
     "Llandybie and part of that of Loughor on the left; ‘it is said to have been erected by Urien Rheged, lord of Iscennen, a "
     "knight of King Arthur’s round table’; ‘the chief circumstance in its authentic history is its capture from the English "
     "by Rhŷs Vychan’; Roman coins, among them some of the Emperor Domitian, are continually found at the foot of the rock.",
     "Saif olion darluniadwy a rhamantus Castell Carreg Cennen ar graig unig serth bron i 300 troedfedd uwchben afon Cennen; "
     "gwelir Dyffryn Tywi ar y dde, dyffryn Llangyndeyrn o’r blaen a dyffryn Llandybïe a rhan o un Llwchwr ar y chwith; "
     "‘dywedir iddo gael ei godi gan Urien Rheged, arglwydd Is Cennen, un o farchogion Bord Gron y Brenin Arthur’; ei gipio oddi "
     "ar y Saeson gan Rys Fychan yw prif ddigwyddiad ei hanes; cafwyd darnau arian Rhufeinig, rhai o’r Ymerawdwr Domitian yn "
     "eu plith, wrth droed y graig dro ar ôl tro."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp396-405")

CITES["cc-ellis-skydmore"] = _s(
    "Skydmore’s letter, 1403", "Llythyr Skydmore, 1403",
    "Letter VII: John Skydmore to John Fairforde, Receiver of Brecknock, written at Carreg Cennen, 5 July [1403], pp. 19–20",
    _ELLIS_BY[0], _ELLIS_BY[1],
    ("‘Worschipful Sir, y recomand me to yow; and for as meche as y may nouzt spare no man from this place awey fro me, to "
     "certefie neyther the King ne my lord the Prynce of the myschefs of this Countrees abouute, ne no man may pas by no wey "
     "hennes, y pray yow … that ye certefie hem how al Kermerdyn schire, Kedewely, Carnwaltham, and Yskenyn ben sworyn to Oweyn "
     "yesterday, and he lay to nyzt was yn the Castel of Drosselan, with Rees ap Gruffuth; and ther y was and spake with hym "
     "upon truys, and prayed of a saufconduyt under his seal to send home my wif and hir moder and thair mayne, but he wolde "
     "none graunte me; and on this day he is aboute the towne of Kermerdyn, and ther thenkith to abide til he may have the "
     "Towne and the Castel; and his purpos ys from thennes into Penbroke schire, for he halt hym siker of al the Castell and "
     "Townes in Kedewelly, Gowerslonde, and Glamorgan, for the same cuntrees have undertake the seges of hem til thei ben "
     "wonnen’; he asks Fairforde to write to Sir Hugh Waterton and others to stir the king to come ‘in al hast’, ‘for y drede "
     "full sore ther be to fewe trewe men in hem’; ‘Written at the Castel of Carreckenen the v. day of Juil. … John Skydmore’; "
     "Ellis glosses Carreckenen as Carreg Cennen and ‘mayne’ as company or train.",
     "Llythyr John Skydmore o Garreg Cennen, 5 Gorffennaf [1403], yn ei Saesneg ei hun: ni all hepgor yr un dyn o’r lle i "
     "hysbysu’r brenin na’r tywysog, ‘ne no man may pas by no wey hennes’; mae Sir Gaerfyrddin, Cydweli, Carnwyllion ac Is "
     "Cennen ‘ben sworyn to Oweyn yesterday’; cysgodd Owain y noson honno yng nghastell Dryslwyn gyda Rhys ap Gruffudd; yno "
     "siaradodd Skydmore ag ef dan gadoediad a gofyn am lythyr diogel dan ei sêl i anfon adref ei wraig, ei mam a’u teulu, "
     "‘but he wolde none graunte me’; heddiw mae Owain o gwmpas tref Caerfyrddin ac yn bwriadu aros nes cael y dref a’r "
     "castell, ac oddi yno i Sir Benfro, oherwydd mae’n sicr o gestyll a threfi Cydweli, Gŵyr a Morgannwg, gan fod y gwledydd "
     "hynny wedi ymgymryd â’u gwarchae nes eu hennill; ‘Written at the Castel of Carreckenen the v. day of Juil’."),
    url=_ELLIS)

CITES["cc-ellis-hanard"] = _s(
    "Hanard’s letters, 1403", "Llythyrau Hanard, 1403",
    "Letters IV and V: Jankyn Hanard, constable of Dinefwr, to the Receiver of Brecknock, [July 1403], pp. 13–16",
    _ELLIS_BY[0], _ELLIS_BY[1],
    ("The first letter: Owain Glyndŵr, Henry Dwn, Rhys Ddu, Rhys ap Gruffudd ap Llywelyn and Rhys Gethin have won the town "
     "of Carmarthen, and the constable Wigmore has yielded up its castle; more than fifty men of the town were killed; they "
     "are bound for Kidwelly; ‘a Seche ys y ordeynyd at the Castell that i kepe, and that ys grot peril for me’; ‘thai han y "
     "mad har avow that thei well al gat haue ous dede th’yn’; Jenkyn ap Llywelyn has yielded Emlyn ‘wyth fru wyll’, and "
     "William Gwyn, Thomas ap David ap Gruffudd ‘and moni gentils bun yn person wyth Oweyn’; ‘Y wryt at Dynevour, yn hast and yn "
     "dred’, on the feast of St Thomas the Martyr. The second: Owain turned against the Baron of Carew, lodged at St Clears and "
     "‘destruid al the Contre about’, spent Tuesday in treaty and lodged that night at Laugharne; ‘everych hous is full aboute "
     "ous of her pultre, and zet wyn and hony ynow in the Contre, and whet and ben’; Owain means to have Dinefwr, ‘for that was "
     "the chef plas in old tyme’; his muster on Monday was, by their own count, ‘viij. Mill. and xij.xx spers, such as they "
     "wer’ (8,240).",
     "Y llythyr cyntaf: mae Owain Glyndŵr, Henry Dwn, Rhys Ddu, Rhys ap Gruffudd ap Llywelyn a Rhys Gethin wedi ennill tref "
     "Caerfyrddin, ac mae’r cwnstabl Wigmor wedi ildio’r castell; lladdwyd dros hanner cant o wŷr y dref; maent ar eu ffordd "
     "i Gydweli; mae gwarchae wedi’i ordeinio ar y castell y mae’n ei gadw, ‘and that ys grot peril for me’; mae Jenkyn ap "
     "Llywelyn wedi ildio Emlyn o’i wirfodd, ac mae llawer o’r bonedd gydag Owain; ‘Y wryt at Dynevour, yn hast and yn dred’. "
     "Yr ail: trodd Owain yn erbyn Barwn Caeriw, lletyodd yn Sanclêr, treuliodd ddydd Mawrth mewn trafodaeth a lletya’r nos "
     "yn Nhalacharn; mae pob tŷ yn llawn dofednod, a gwin a mêl, gwenith a ffa yn y wlad; mae Owain am gael Dinefwr, ‘for that "
     "was the chef plas in old tyme’; ei lu ddydd Llun oedd, yn ôl eu cyfrif eu hunain, 8,240 o waywffyn."),
    url=_ELLIS)

CITES["cc-ellis-kyngeston"] = _s(
    "Kyngeston to the king, 1403", "Kyngeston at y brenin, 1403",
    "Letter VI: Richard Kyngeston, archdeacon of Hereford, to King Henry IV, Hereford, 8 July [1403], pp. 17–19",
    _ELLIS_BY[0], _ELLIS_BY[1],
    ("Letters are coming from Wales day by day by which ‘the whole country is lost, if you do not go there as quick as "
     "possible’; it would be a great disgrace to lose ‘a country which your noble ancestors have won’; ‘I send to your Highness "
     "the copy of a Letter which came from John Scudamore this morning’; in the English postscript: ‘on Fryday last Kermerdyn "
     "town is taken and brent, and the Castell zolden be Ro. Wygmor, and the Castell Emelyn is y zoldin’; ‘Writen in ryght gret "
     "haste on Sunday’.",
     "Daw llythyrau o Gymru bob dydd sy’n dangos bod ‘y wlad gyfan ar goll’ oni ddaw’r brenin ar frys; byddai’n warth colli "
     "gwlad a enillodd ei hynafiaid; ‘anfonaf at eich Mawrhydi gopi o lythyr a ddaeth oddi wrth John Scudamore y bore yma’; yn "
     "yr ôl-nodyn Saesneg: ddydd Gwener diwethaf cymerwyd a llosgwyd tref Caerfyrddin, ildiwyd y castell gan Ro. Wigmor, ac "
     "ildiwyd castell Emlyn; ysgrifennwyd ‘in ryght gret haste on Sunday’."),
    url=_ELLIS)

CITES["cc-ellis-caerleon"] = _s(
    "The Caerleon letter, 1403", "Llythyr Caerllion, 1403",
    "Letter VIII: the Mayor and Burgesses of Caerleon to those of Monmouth, [July 1403], pp. 21–23",
    _ELLIS_BY[0], _ELLIS_BY[1],
    ("Letters from the captain of Kidwelly told of a day of battle set between the Baron of Carew and Owain Glyndŵr for 12 "
     "July; the night before, Owain meant to withdraw ‘to the Hull’ and sent seven hundred of his men to search the ways, and "
     "they met the baron’s men and were slain; while Owain was in the town of Carmarthen he sent for Hopkyn ap Thomas of "
     "Gower, whom he held ‘maister of Brut’, to tell him what should befall him, and Hopkyn told him that he would be taken "
     "within a short time, between Carmarthen and Gower, under a black banner. Ellis explains ‘master of Brut’ as skilled in the "
     "prophecies of Merlin in the Brut of Geoffrey of Monmouth.",
     "Roedd llythyrau capten Cydweli yn sôn am ddydd brwydr rhwng Barwn Caeriw ac Owain Glyndŵr ar 12 Gorffennaf; y noson "
     "cynt bwriadai Owain gilio ‘to the Hull’ ac anfonodd saith gant o’i wŷr i chwilio’r ffyrdd, a chyfarfu’r rheini â gwŷr y "
     "barwn a’u lladd; tra oedd Owain yn nhref Caerfyrddin anfonodd am Hopcyn ap Tomas o Ŵyr, a ddaliai’n ‘feistr ar y Brut’, i "
     "ddweud beth a ddeuai iddo, ac atebodd Hopcyn y câi ei ddal cyn hir, rhwng Caerfyrddin a Gŵyr, dan faner ddu. Eglura Ellis "
     "mai gwybodaeth o broffwydoliaethau Myrddin ym Mrut Sieffre o Fynwy yw ‘meistr ar y Brut’."),
    url=_ELLIS)

CITES["cc-hingeston"] = _s(
    "Hingeston, 1860", "Hingeston, 1860",
    "Royal and Historical Letters during the Reign of Henry the Fourth, vol. I, preface, pp. xxvii–xxviii",
    "F. C. Hingeston (ed.), Rolls Series (London: Longman, 1860); Internet Archive",
    "F. C. Hingeston (gol.), Rolls Series (Llundain: Longman, 1860); Internet Archive",
    ("On 7 July 1403, ‘the crisis becoming still more serious’, John Faireford, Receiver of Brecon, wrote to the king and "
     "enclosed the letter he had received from John Skidmore, which ‘was written at the Castel of Carreckennen the v. day of "
     "Juil’; Faireford added that Brecon was threatened and that ruin could no longer be averted unless he were reinforced, "
     "and wrote again the same night after a second letter from Jenkin Hanard of Dinefwr; Hingeston notes that men writing in "
     "such danger ‘should not always state minute facts with literal accuracy’.",
     "Ar 7 Gorffennaf 1403, ‘a’r argyfwng yn gwaethygu’, ysgrifennodd John Faireford, Derbynnydd Aberhonddu, at y brenin gan "
     "amgáu’r llythyr a gafodd gan John Skidmore, a ysgrifennwyd ‘at the Castel of Carreckennen the v. day of Juil’; "
     "ychwanegodd Faireford fod Aberhonddu dan fygythiad ac na ellid osgoi dinistr heb ragor o wŷr, ac ysgrifennodd eto’r "
     "noson honno wedi ail lythyr gan Jenkin Hanard o Ddinefwr."),
    url=_ARCH + "royalhistoricall01hing/royalhistoricall01hing_djvu.txt")

CITES["cc-wylie"] = _s(
    "Wylie, 1884", "Wylie, 1884",
    "History of England under Henry the Fourth, vol. I, pp. 345–347, 374–375 and 377–378",
    "J. H. Wylie (London: Longmans, Green, 1884); Internet Archive",
    "J. H. Wylie (Llundain: Longmans, Green, 1884); Internet Archive",
    ("After Llandovery Owain ‘surrounded the rock fortress of Carrick Cennin. John Skydmere, who had had the custody of the "
     "castle since May 2nd of the previous year, wrote on July 5th that “no man may pas by no wey hennes”’; that night Owain "
     "slept in Dryslwyn, and on Friday 6 July Carmarthen was taken (pp. 345–346); Henry IV came by Hereford and Devynock and "
     "was at Carmarthen by 24 September, where he tried to restore English authority, ordered the walls repaired and left the "
     "Earl of Somerset with a garrison for a month (pp. 374–375); the Duke of York’s command in South Wales, dated from 29 "
     "November 1403 for three years, included the castles of Carmarthen, Cardigan, Lampeter, Dinefwr, Dryslwyn, Newcastle "
     "Emlyn, Kidwelly ‘and Carrick Cennin (or Kaier Kenn)’, with 250 men-at-arms and 780 longbowmen (p. 377).",
     "Wedi Llanymddyfri amgylchynodd Owain gaer graig ‘Carrick Cennin’; roedd gan John Skydmere ofal y castell ers 2 Mai y "
     "flwyddyn flaenorol, ac ysgrifennodd ar 5 Gorffennaf ‘no man may pas by no wey hennes’; y noson honno cysgodd Owain yn "
     "Nryslwyn, ac ar ddydd Gwener 6 Gorffennaf cipiwyd Caerfyrddin (tt. 345–346); daeth Harri IV i Gaerfyrddin erbyn 24 "
     "Medi, ceisio adfer awdurdod Lloegr a gadael Iarll Somerset yno gyda gwarchodlu am fis (tt. 374–375); roedd gorchymyn "
     "Dug Efrog yn Ne Cymru, o 29 Tachwedd 1403 am dair blynedd, yn cynnwys cestyll Caerfyrddin, Aberteifi, Llanbedr, Dinefwr, "
     "Dryslwyn, Castellnewydd Emlyn, Cydweli a ‘Carrick Cennin (neu Kaier Kenn)’ (t. 377)."),
    url=_ARCH + "historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["cc-evans-skydmore"] = _s(
    "Evans, 1915", "Evans, 1915",
    "Wales and the Wars of the Roses, pp. 43–44 and 95",
    "H. T. Evans (Cambridge: Cambridge University Press, 1915); Internet Archive",
    "H. T. Evans (Caergrawnt: Gwasg Prifysgol Caergrawnt, 1915); Internet Archive",
    ("At Agincourt in 1415 ‘Sir John Skydmore of Herefordshire had with him four men-at-arms and twelve foot-archers’ and "
     "afterwards stayed to garrison Harfleur; ‘Sir John Skydmore of Kenchurch had married the daughter of Owen Glyndwr’ "
     "(pp. 43–44 and n.); Maud, a daughter of Gruffudd ap Nicolas, was the wife of ‘the consistent Lancastrian, Sir John "
     "Skydmore of Herefordshire, who held Pembroke castle for Jasper Tudor against Herbert a few years later’ (p. 95).",
     "Yn Agincourt yn 1415 roedd gan Syr John Skydmore o Swydd Henffordd bedwar gŵr arfog a deuddeg o saethwyr bwa hir ar droed, ac arhosodd "
     "wedyn i warchod Harfleur; ‘roedd Syr John Skydmore o Gaintsiwrch wedi priodi merch Owain Glyndŵr’ (tt. 43–44 a n.); "
     "roedd Mawd, merch Gruffudd ap Nicolas, yn wraig i’r Lancastriad cyson Syr John Skydmore o Swydd Henffordd, a ddaliodd "
     "gastell Penfro dros Siasbar Tudur yn erbyn Herbert rai blynyddoedd wedyn (t. 95)."),
    url=_ARCH + "cu31924028052441/cu31924028052441_djvu.txt")

CITES["cc-bradley-1403"] = _s(
    "Bradley, 1901", "Bradley, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter VI, pp. 185–194",
    "A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
    "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive",
    ("In May 1403 the Prince of Wales wrote from Shrewsbury that he had burned Owain’s ‘principal mansion’ at Sycharth and a "
     "lodge in his park at Glyndyfrdwy; Owain moved south about that time, and the constable of Dinefwr wrote that he held "
     "the country with 8,240 spears at his back, with Rhys Gethin, ‘the victor of Pilleth’, Henry Dwn, Rhys Ddu and Rhys ap "
     "Gruffudd ap Llywelyn beside him; Owain halted on 9 July at St Clears and opened talks with Carew, and seven hundred men "
     "sent forward were cut off; he then made his headquarters for several days in Carmarthen; the letters of that summer, "
     "‘which anyone may read to-day’, show that ‘no name in the minds of men ever seems to approach that of the dread chief, "
     "who was the life and organiser of every movement’; John Faireford, Receiver of Brecon, wrote urgently to Hereford that "
     "all the gentry of Carmarthenshire had risen.",
     "Ym mis Mai 1403 ysgrifennodd Tywysog Cymru o Amwythig iddo losgi ‘prif blasty’ Owain yn Sycharth a phorthordy yn ei "
     "barc yng Nglyndyfrdwy; tua’r adeg honno symudodd Owain i’r de, ac ysgrifennodd cwnstabl Dinefwr ei fod yn dal y wlad â "
     "8,240 o waywffyn y tu ôl iddo, gyda Rhys Gethin, ‘buddugwr Pilleth’, Henry Dwn, Rhys Ddu a Rhys ap Gruffudd ap "
     "Llywelyn wrth ei ochr; arhosodd Owain ar 9 Gorffennaf yn Sanclêr ac agor trafodaeth â Chaeriw, a lladdwyd saith gant o "
     "wŷr a anfonwyd ymlaen; wedyn gwnaeth ei bencadlys am rai dyddiau yng Nghaerfyrddin; dengys llythyrau’r haf hwnnw nad "
     "oedd ‘yr un enw ym meddyliau dynion yn dod yn agos at enw’r pennaeth ofnadwy, a oedd yn fywyd ac yn drefnydd pob "
     "symudiad’; ysgrifennodd John Faireford, Derbynnydd Aberhonddu, ar frys i Henffordd fod holl fonedd Sir Gaerfyrddin "
     "wedi codi."),
    url=_ARCH + "owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

CITES["cc-bradley-alice"] = _s(
    "Bradley, 1901", "Bradley, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, chapter XI, pp. 303–306",
    "A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
    "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive",
    ("Monnington and Kentchurch both claim to have sheltered Owain in his last years; at Kentchurch Court, ‘where his daughter "
     "Alice Scudamore lived with her husband, and which still belongs to the family, a tower of the building is even yet "
     "cherished as the lodging of the fallen chieftain’; above the Court a chase climbs Garway Hill, with oaks and yews of "  # chieftain-ok (quote)
     "great age, and across the Monnow stands Grosmont; a few years after Owain’s death Parliament, ‘softening towards his "
     "memory’, passed a law for the benefit of his heirs, and Alice Scudamore made an effort to recover Glyndyfrdwy and "
     "Sycharth.",
     "Mae Monnington a Chaintsiwrch ill dau’n honni iddynt gysgodi Owain yn ei flynyddoedd olaf; yn Llys Caintsiwrch, lle "
     "trigai ei ferch Alys Scudamore gyda’i gŵr, ac sy’n dal yn eiddo i’r teulu, mae tŵr yn dal i gael ei drysori fel llety’r "
     "pennaeth; uwchben y llys mae tir hela yn dringo Bryn Garway, gyda derw ac ywen hen iawn, a thros afon Mynwy saif y "
     "Grysmwnt; ychydig flynyddoedd wedi marw Owain pasiodd y Senedd, ‘gan dyneru tuag at ei goffadwriaeth’, gyfraith er budd "
     "ei etifeddion, a cheisiodd Alys Scudamore adennill Glyndyfrdwy a Sycharth."),
    url=_ARCH + "owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

CITES["cc-cadw-visit"] = _s(
    "Cadw", "Cadw",
    "Castell Carreg Cennen: visitor information",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    ("A jointly managed site, not staffed by Cadw, with its own website for opening times and prices; officially the most "
     "romantic ruin in Wales, as voted by readers of Countryfile magazine; on a great limestone crag nearly 300 ft (90 m) above "
     "the River Cennen, dominating the skyline for miles around, with views over the Carmarthenshire countryside; probably "
     "built by Edward I’s baron John Giffard at the end of the 13th century; visitors enter an elaborate barbican overlooked by "
     "twin towers and explore the natural cave and the vaulted passage cut into the cliff face; postcode SA19 6UA, with a car "
     "park, gift shop and refreshments.",
     "Safle a reolir ar y cyd, heb staff Cadw, gyda’i wefan ei hun am amseroedd agor a phrisiau; yn swyddogol yr adfail mwyaf "
     "rhamantus yng Nghymru, yn ôl pleidlais darllenwyr cylchgrawn Countryfile; ar graig galchfaen fawr bron i 300 troedfedd "
     "(90 m) uwchben afon Cennen, yn tra-arglwyddiaethu ar y gorwel am filltiroedd; codwyd gan John Giffard, barwn Edward I, "
     "ar ddiwedd y 13eg ganrif yn ôl pob tebyg; barbican cywrain dan gysgod dau dŵr, ogof naturiol a rhodfa fwaog wedi’i "
     "thorri i’r clogwyn; cod post SA19 6UA, gyda maes parcio, siop a lluniaeth."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-carreg-cennen")

LONG["carregcennen"] = dict(
    en=[
        "Castell Carreg Cennen stands on the edge of a limestone crag nearly 90 metres above the River Cennen, a few miles south-east of Llandeilo, and from far off you cannot tell where the rock ends and the walls begin. A castle of the princes of Deheubarth stood here first. The Welsh won it back again and again, Owain Glyndŵr came against it in 1403, and it was pulled apart in the Wars of the Roses. Cadw counts it ‘one of the outstanding castles of Britain’.[[cite:cc-cadw-lb,cc-morris-caercynan,g77-cadw-cennen]]",
        "|| Commote | Is Cennen, in the Cantref Bychan of Deheubarth[[cite:g03-cadw-carregcennen,cc-lloyd2-cennen]]",
        "|| First recorded | 1248, when Rhys Fychan won it back[[cite:cc-brut-1248]]",
        "|| Present castle | Built after 1283, mostly before 1321[[cite:cc-cadw-lb]]",
        "|| Below the castle | A cave, reached by a vaulted passage in the cliff[[cite:cc-cadw-lb,cc-lewis-llandeilo]]",
        "|| Glyndŵr | Besieged in July 1403[[cite:cc-ellis-skydmore,cc-wylie]]",
        "|| Care | Privately owned, looked after by Cadw[[cite:cc-ccc-castle,cc-cadw-visit]]",
        "## The rock above the Cennen",
        "Everything at Carreg Cennen begins with the rock. It is an outlying hill of limestone, and on its south side the cliff drops sheer to the valley floor. J. E. Morris, the historian of Edward I’s wars, wrote that ‘at a distance no one can tell which is castle and which is rock’. The castle sits four-square on the crag, on a spur that juts out into the valley, so that a watchman could see up and down it and along the hills on either side. Surprise, Morris thought, was impossible.[[cite:cc-morris-caercynan,cc-archcamb-1858]]",
        "The view is the reason the place mattered. From the walls the eye runs up and down the Cennen valley and north across the ridge into the vale of the Tywi, as far as Carmarthen. Samuel Lewis, in 1849, described ‘an extensive and almost boundless prospect’, with the Tywi valley on one side and the valleys of Llandybïe and the Llwchwr on the other. Not far away the River Llwchwr bursts out of the limestone at Llygad Llwchwr, the eye of the Llwchwr.[[cite:cc-archcamb-1858,cc-lewis-llandeilo,cc-lewis-trecastle]]",
        "A place like this was almost impossible to storm. The writer of the architectural account in Archaeologia Cambrensis in 1858 thought that, in ordinary war, ‘nothing but a blockade, producing famine, could bring about the surrender of such a fortress’. As we shall see, the Welsh took it more than once all the same.[[cite:cc-archcamb-1858]]",
        "## People before the castle",
        "The rock was used long before anyone built on it. Inside the hill is a natural cave, and in the stalagmite of that cave ancient human remains have been found. The family who own the castle today say that four prehistoric skeletons have come from the site. A stone axe was found close by in the nineteenth century, a tool from the age before metal.[[cite:g03-coflein-carregcennen,cc-ccc-castle,cc-lewis-llandeilo]]",
        "Romans, or Britons who used Roman money, came here too. Roman coins have been picked up again and again in the scree beneath the cave’s mouth and at the foot of the rock, among them coins of the Emperor Domitian, and a hoard of Roman coins has been found at the castle itself.[[cite:g03-coflein-carregcennen,cc-lewis-trecastle,cc-ccc-castle]]",
        "## Urien and Owain",
        "Welsh tradition gives the castle a far older founder. Lewis wrote in 1849 that it was said to have been raised by Urien Rheged, lord of Is Cennen and a knight of King Arthur’s Round Table, and that Urien was held to be the distant ancestor of the house of Dinefwr, whose lands ran from the Nedd to the Tywi. The castle’s own account puts Urien’s son Owain beside him, both knights in the days of King Arthur.[[cite:cc-lewis-trecastle,cc-lewis-llandeilo,cc-ccc-castle]]",
        "It is told, too, that a warrior sleeps under the castle, deep in the rock, waiting for the Welsh to call him. Some say he is one of those knights, and some say he is Arthur himself.[[cite:cc-ccc-castle]]",
        "-> person-urien-rheged.html | Urien Rheged, king of the Old North",
        "## A castle of the princes of Deheubarth",
        "In the Middle Ages Carreg Cennen was the centre of the Welsh commote of Is Cennen, part of the Cantref Bychan, and in the twelfth and thirteenth centuries it belonged to the inheritance of the princes of Deheubarth, the Lord Rhys and his descendants. The first castle on the rock was built by those Welsh princes, probably by the Lord Rhys himself in the later twelfth century.[[cite:g03-cadw-carregcennen,cc-lloyd2-cennen,cc-ccc-castle]]",
        "Morris saw a pattern in it. Carreg Cennen, Dinefwr and Dryslwyn watch one another across the Tywi country, and he was sure the three ‘must have been designed by one man, or by the members of one family’. He thought Carreg Cennen was meant purely for defence, the last refuge of the house if both Dryslwyn and Dinefwr fell.[[cite:dn-morris-three,cc-morris-caercynan]]",
        "The Lord Rhys’s son Rhys Gryg was given the Great and the Little Cantref by Llywelyn the Great at Aberdyfi in 1216, and Is Cennen with them. His sons and grandsons held these lands after him, and they did not always agree about how to share them.[[cite:cc-lloyd2-rhysgryg,g05-dwb-rhysgryg,cc-lloyd2-cennen]]",
        "-> person-rhys-gryg.html | Rhys Gryg, son of the Lord Rhys",
        "## 1248: Rhys Fychan wins back his castle",
        "The castle first appears in writing in 1248. That year, says Brut y Tywysogion, ‘Rhys the Little, son of Rhys Mechyll, obtained the castle of Carreg Cennen back again’. The chronicle adds that his mother had given it into the hands of the Normans, out of enmity to her son. Rhys Fychan was the grandson of Rhys Gryg, and his father Rhys Mechyll had died four years before.[[cite:cc-brut-1248,cc-lloyd2-cennen]]",
        "> Rhys the Little, son of Rhys Mechyll, obtained the castle of Carreg Cennen back again. | Brut y Tywysogion, 1248",
        "Lewis, writing six hundred years later, called that capture ‘the chief circumstance in its authentic history’. It shows that a strong Welsh castle stood on the rock by the middle of the thirteenth century, and that its lord was a prince of the line of Dinefwr.[[cite:cc-lewis-trecastle,cc-archcamb-1858]]",
        "## 1256 and 1257",
        "Eight years later the castle changed hands within the family. In December 1256 Llywelyn ap Gruffudd came south, and Rhys Fychan lost Dinefwr and Carreg Cennen. Llywelyn gave them to Rhys’s uncle Maredudd ap Rhys Gryg, who now held the whole of the Great and the Little Cantref.[[cite:cc-lloyd2-cennen,b3g-lloyd-1257]]",
        "The next summer a royal army marched up the Tywi to put Rhys back, and Maredudd ap Rhys Gryg and Maredudd ab Owain destroyed it at Coed Llathen and Cymerau, one of the greatest Welsh victories of the age.[[cite:b3g-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "## 1277: the king’s castle",
        "Twenty years on, the war of 1277 brought Edward I’s armies into the south. His commander, Pain de Chaworth, came up the Tywi to Dinefwr, and from there, Morris writes, he ‘penetrated into the wilder country to the east and occupied the castle of Caercynan’, his name for Carreg Cennen. By the first week of June it was taken.[[cite:cc-morris-caercynan,dn-morris-1277]]",
        "The new owners spent money on it at once: £285 was issued for the repair of Dinefwr and Carreg Cennen together, and John Penrhys, a tenant of William de Braose of Gower, was made its keeper. From 1280 it was one of the royal castles in the care of the justiciar Bogo de Knoville.[[cite:cc-morris-caercynan]]",
        "## 1282: the sons of Rhys Fychan",
        "The Welsh did not wait long. On the eve of Palm Sunday 1282 Dafydd ap Gruffudd took Hawarden, and in the days after, by plan, the leaders of the south rose with him. On 26 March Dafydd, with Gruffudd and Llywelyn, sons of Rhys Fychan and lords of Is Cennen, took Llandovery and Carreg Cennen.[[cite:b3g-morris-1282a,b3g-lloyd-1282]]",
        "Morris thought their plan a sound one. They pulled down these castles, symbols of subjection, instead of shutting themselves up inside them to be starved. The English tried to win Carreg Cennen back, and in June an army under the Earl of Gloucester marched out of Dinefwr towards it. For a week his men raided round about, and fifty foot soldiers and some workmen were set to hold the ruins.[[cite:b3g-morris-1282a,b3g-morris-llandeilo]]",
        "On the way back to Dinefwr, loaded with plunder and without scouts, the army was caught by the Welsh coming down from the hills at Llandeilo Fawr, and the son of William de Valence was among the knights killed. For six weeks afterwards, Morris wrote, the English in the south were almost paralysed.[[cite:b3g-morris-llandeilo]]",
        "-> battle-llandeilo-fawr.html | Llandeilo Fawr, 1282",
        "Cadw’s record says the castle was lost again in 1283. Even then the people of the country had something to say. In 1283 the tenants of William de Braose in Gower moved onto the royal lands of Carreg Cennen, saying that they would rather live under the king than under a lord of the March.[[cite:cc-cadw-lb,cc-morris-caercynan]]",
        "## 1287: Rhys ap Maredudd",
        "The last prince of the line to take Carreg Cennen was Rhys ap Maredudd of Dryslwyn, great-grandson of the Lord Rhys. When he rose on 8 June 1287 he overran Is Cennen, drove John Giffard back to Builth, and seized Dinefwr, Carreg Cennen and Llandovery. The crown held the castle itself from 1287 to 1289, while Rhys’s rising was put down.[[cite:dn-morris-1287,g19-dwb-rhysapm,cc-cadw-lb]]",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd, 1287",
        "## The castle of about 1300",
        "The castle you climb to today was built after those wars. Is Cennen had passed to John Giffard of Brimpsfield in Gloucestershire, one of Edward I’s barons, and Giffard and his son, also John, pulled down the Welsh castle and rebuilt it. Cadw thinks most of the work was done between 1287 and 1321, following the new ideas of Edward I’s castles in Wales.[[cite:cc-cadw-lb,cc-cadw-visit,cc-ccc-castle]]",
        "It is a compact castle, almost square, about 87 feet by 80, with its back to the cliff. On the south and west the walls rise straight from the precipice. The main gate faces north, between two towers with spurred bases, and the writer of 1858 found its windows and mouldings ‘all of the Caernarvon character’. There is a round tower at the north-west corner and a rounded one at the north-east.[[cite:cc-archcamb-1858,cc-cadw-lb]]",
        "Along the east side stood the rooms of the household: the kitchen with its oven, the hall above the cellars, and a stair from the hall up to the chapel in a square tower, where the foundation of the altar and the piscina can still be seen. The lord’s own rooms were in the south-east corner, the only part with windows looking out over the valley.[[cite:cc-archcamb-1858,cc-cadw-lb,cc-ccc-castle]]",
        "The way in was made as hard as possible. Visitors still climb a barbican of steps and bridges over deep pits, turning sharply right and left under the walls, before they reach the drawbridge, the two portcullises and the gate. Beyond the inner ward lay an outer ward for stables and workshops, where a lime-kiln still stands. The castle is so tight on its rock that the writer of 1858 thought it had no keep at all: ‘it was all a Keep’.[[cite:cc-ccc-castle,cc-cadw-lb,cc-archcamb-1858]]",
        "The Giffards did not keep it long. The younger John Giffard was executed in 1321 after the rising against Hugh Despenser, who held the castle next. In 1340 it was granted to Henry, later Duke of Lancaster, and it came to the crown with the rest of the Lancaster lands when Henry IV took the throne. Repairs recorded in 1369 suggest it had already been badly neglected.[[cite:cc-cadw-lb]]",
        "## The passage to the cave",
        "The strangest thing at Carreg Cennen is under your feet. From the south-east corner of the inner ward a narrow door leads down many steps into a passage built along the face of the cliff. It is lit by small openings cut through the rock, ‘for light, not for defence’, and then it turns away from the light and runs down into the hill.[[cite:cc-cadw-lb,cc-archcamb-1858]]",
        "Lewis measured the gallery at about fifty yards long, between three and twelve feet wide and four to ten feet high. At its far end, he wrote, there was a small basin that held no more than two gallons, filled by water dripping from the roof. Along the way are rows of small square holes cut in the wall, which the writer of 1858 called ‘the abode of the pigeons’, a dovecote for the castle’s table.[[cite:cc-lewis-llandeilo,cc-archcamb-1858,cc-ccc-castle]]",
        "Why the builders went to such trouble is still argued. The water may have been the reason, though there is very little of it. Or they may have lined and blocked the cave so that no enemy could use it to creep in or to undermine the walls above. Today you need a torch to go to the end, where the passage opens into the natural cave.[[cite:cc-ccc-castle,cc-cadw-visit]]",
        "## Owain Glyndŵr, July 1403",
        "In the summer of 1403 the war came back to the Tywi valley. On 2 July the Welsh of Carmarthenshire rose for Owain Glyndŵr and surrounded Dinefwr; Owain took Llandovery and burned Llandeilo, and then, as J. H. Wylie wrote, he ‘surrounded the rock fortress of Carrick Cennin’. The Owain Glyndŵr Society’s timeline puts him before Carreg Cennen with eight hundred men on 5 July.[[cite:b3h-wylie-1403,cc-wylie,gl-ogs-1403]]",
        "That same day the keeper, John Skydmore, wrote a letter from inside the walls, and the original still survives among the Cotton manuscripts. He could not spare a single man to carry news, he wrote, ‘ne no man may pas by no wey hennes’. All Carmarthenshire, Kidwelly, Carnwyllion and Is Cennen had sworn to Owain the day before. Skydmore had spoken with Owain at Dryslwyn under a truce and asked for a safe conduct to send home his wife, her mother and their household, but Owain would not grant it.[[cite:cc-ellis-skydmore,cc-hingeston]]",
        "> No man may pas by no wey hennes. | John Skydmore, at Carreg Cennen, 5 July 1403",
        "Within a day Carmarthen had fallen to Owain. Cadw’s record says that Carreg Cennen was taken as well, and that its walls were said to have been ‘completely destroyed’. By the end of November it was one of the castles put under the command of the Duke of York in South Wales.[[cite:cc-ellis-kyngeston,cc-cadw-lb,cc-wylie]]",
        "-> event-owain-glyndwr-at-carreg-cennen.html | Owain Glyndŵr at Carreg Cennen, 1403",
        "## Lancaster and York",
        "Half a century later Carreg Cennen was in the hands of the greatest Welshman in the south. In 1454 and 1455 the castle was repaired and garrisoned on the command of Gruffudd ap Nicolas, the leading figure of the principality of South Wales, who had been judge over the poets at the great eisteddfod of Carmarthen a few years before. His daughter Maud married Sir John Skydmore of Herefordshire, who bore the same name as the keeper of 1403.[[cite:g20-dwb-gapn,cc-evans-skydmore]]",
        "In the Wars of the Roses the castle stood for the house of Lancaster. Jasper Tudor, uncle of the young Henry Tudor, took the constableship of Carreg Cennen, Carmarthen and Aberystwyth into his own hands. After the Yorkist victory of 1461 the castle was thought too great a danger to be left standing, and in 1462 the Yorkists made it unusable.[[cite:pb-evans-jasper,cc-cadw-lb,cc-ccc-castle]]",
        "-> event-the-carmarthen-eisteddfod.html | The Carmarthen eisteddfod",
        "The demolition did most of its damage inside, and that is why the inner ward is so ruined while the outer face of the walls still looks strong. Even as a ruin the castle was a prize. Later owners included Sir Rhys ap Thomas, the chief Welsh supporter of Henry Tudor, then the Vaughans of Golden Grove, and through them the Earls Cawdor.[[cite:cc-ccc-castle,g26-dwb-rhys]]",
        "## Saved and visited",
        "In the nineteenth century Earl Cawdor began to save what was left, restoring several of the wall walks and repairing many of the openings. In 1932 the castle was placed in the guardianship of the Office of Works, and in the 1960s it passed with Castell Farm below it to the Morris family. It is still privately owned by the farming family, and Cadw looks after the walls.[[cite:cc-cadw-lb,cc-ccc-castle]]",
        "Painters found it long before the crowds did. J. M. W. Turner drew the castle on its crag in 1798 and gave it much attention in his sketchbooks; his rich, sombre colours tie it to the idea of the Sublime.[[cite:g03-tate-turner-cennen]]",
        "Today you leave the car by the farm, where pedigree Longhorn cattle graze, and walk up the hill in ten or fifteen minutes. There are tea rooms and a craft shop at the farm. Readers of Countryfile magazine have voted Carreg Cennen the most romantic ruin in Wales, and since 2024 Cadw has used its Welsh name, Castell Carreg Cennen, in English as well as Welsh.[[cite:g73-ccc-farm,cc-ccc-castle,cc-cadw-visit,g77-gov-cadwnames]]",
        "Bring a torch. When you have crossed the barbican and stood in the ruined hall, go down the steps at the south-east corner into the dark passage. At the bottom, in the cave under the castle, you stand where the oldest human remains on the rock were found, under the rock where Welsh tradition says a warrior still sleeps.[[cite:cc-ccc-castle,g03-coflein-carregcennen]]",
        "## More on Carreg Cennen",
        "-> event-owain-glyndwr-at-carreg-cennen.html | Owain Glyndŵr at Carreg Cennen, 1403",
        "-> person-rhys-gryg.html | Rhys Gryg, lord of the Great Cantref",
        "-> place-dinefwr.html | Castell Dinefwr, the seat of the south",
        "-> place-dryslwyn.html | Castell Dryslwyn, the third castle of the Tywi",
    ],
    cy=[
        "Saif Castell Carreg Cennen ar ymyl craig galchfaen bron i 90 metr uwchben afon Cennen, ychydig filltiroedd i’r de-ddwyrain o Landeilo, ac o bell ni allwch ddweud ble mae’r graig yn gorffen a’r muriau’n dechrau. Castell tywysogion Deheubarth a safai yma gyntaf. Enillodd y Cymry ef yn ôl dro ar ôl tro, daeth Owain Glyndŵr yn ei erbyn yn 1403, a thynnwyd ef yn ddarnau yn Rhyfeloedd y Rhosynnau. Mae Cadw yn ei gyfrif yn ‘un o gestyll rhagorol Prydain’.[[cite:cc-cadw-lb,cc-morris-caercynan,g77-cadw-cennen]]",
        "|| Cwmwd | Is Cennen, yng Nghantref Bychan Deheubarth[[cite:g03-cadw-carregcennen,cc-lloyd2-cennen]]",
        "|| Cofnod cyntaf | 1248, pan enillodd Rhys Fychan ef yn ôl[[cite:cc-brut-1248]]",
        "|| Y castell presennol | Codwyd wedi 1283, y rhan fwyaf cyn 1321[[cite:cc-cadw-lb]]",
        "|| Dan y castell | Ogof, a gyrhaeddir ar hyd rhodfa fwaog yn y clogwyn[[cite:cc-cadw-lb,cc-lewis-llandeilo]]",
        "|| Glyndŵr | Gwarchae, Gorffennaf 1403[[cite:cc-ellis-skydmore,cc-wylie]]",
        "|| Gofal | Eiddo preifat, yng ngofal Cadw[[cite:cc-ccc-castle,cc-cadw-visit]]",
        "## Y graig uwchben y Cennen",
        "Mae popeth yng Ngharreg Cennen yn dechrau gyda’r graig. Bryn calchfaen ar ei ben ei hun ydyw, ac ar ei ochr ddeheuol mae’r clogwyn yn disgyn yn syth i lawr y dyffryn. Ysgrifennodd J. E. Morris, hanesydd rhyfeloedd Edward I, ‘na all neb o bell ddweud pa un yw’r castell a pha un yw’r graig’. Mae’r castell yn sgwâr ar y graig, ar sbardun sy’n ymwthio i’r dyffryn, fel y gallai gwyliwr weld i fyny ac i lawr y dyffryn ac ar hyd y bryniau o boptu. Roedd yn amhosibl dal y castell yn ddiarwybod, ym marn Morris.[[cite:cc-morris-caercynan,cc-archcamb-1858]]",
        "Yr olygfa sy’n egluro pam roedd y lle mor bwysig. O’r muriau mae’r llygad yn rhedeg i fyny ac i lawr dyffryn Cennen a thua’r gogledd dros y grib i Ddyffryn Tywi, mor bell â Chaerfyrddin. Yn 1849 disgrifiodd Samuel Lewis ‘olygfa eang a bron yn ddiderfyn’, gyda Dyffryn Tywi ar un ochr a dyffrynnoedd Llandybïe a Llwchwr ar y llall. Heb fod ymhell mae afon Llwchwr yn byrlymu allan o’r calchfaen yn Llygad Llwchwr.[[cite:cc-archcamb-1858,cc-lewis-llandeilo,cc-lewis-trecastle]]",
        "Roedd lle fel hwn bron yn amhosibl ei gipio drwy ymosod. Credai awdur yr adroddiad ar y bensaernïaeth yn Archaeologia Cambrensis yn 1858 na allai dim, mewn rhyfel cyffredin, ond gwarchae a newyn orfodi’r fath gaer i ildio. Fel y cawn weld, cipiodd y Cymry hi fwy nag unwaith er hynny.[[cite:cc-archcamb-1858]]",
        "## Pobl cyn y castell",
        "Defnyddiwyd y graig ymhell cyn i neb godi dim arni. Y tu mewn i’r bryn mae ogof naturiol, ac yn stalagmid yr ogof honno cafwyd olion dynol hynafol. Dywed y teulu sy’n berchen ar y castell heddiw fod pedwar sgerbwd cynhanesyddol wedi dod o’r safle. Cafwyd bwyell garreg gerllaw yn y bedwaredd ganrif ar bymtheg, offeryn o’r oes cyn metel.[[cite:g03-coflein-carregcennen,cc-ccc-castle,cc-lewis-llandeilo]]",
        "Daeth Rhufeiniaid yma hefyd, neu Frythoniaid a ddefnyddiai arian Rhufain. Codwyd darnau arian Rhufeinig dro ar ôl tro o’r sgri dan geg yr ogof ac wrth droed y graig, gan gynnwys rhai o oes yr Ymerawdwr Domitian, a chafwyd celc o ddarnau arian Rhufeinig yn y castell ei hun.[[cite:g03-coflein-carregcennen,cc-lewis-trecastle,cc-ccc-castle]]",
        "## Urien ac Owain",
        "Mae traddodiad Cymru yn rhoi i’r castell sylfaenydd llawer hŷn. Ysgrifennodd Lewis yn 1849 y dywedid iddo gael ei godi gan Urien Rheged, arglwydd Is Cennen ac un o farchogion Bord Gron y Brenin Arthur, a bod Urien yn cael ei ystyried yn hynafiad pell tŷ Dinefwr, yr ymestynnai ei diroedd o afon Nedd hyd afon Tywi. Mae hanes y castell ei hun yn rhoi Owain, mab Urien, wrth ei ochr, y ddau’n farchogion yn nyddiau’r Brenin Arthur.[[cite:cc-lewis-trecastle,cc-lewis-llandeilo,cc-ccc-castle]]",
        "Dywedir hefyd fod rhyfelwr yn cysgu dan y castell, yn ddwfn yn y graig, yn disgwyl i’r Cymry ei alw. Dywed rhai mai un o’r marchogion hynny ydyw, a rhai mai Arthur ei hun.[[cite:cc-ccc-castle]]",
        "-> person-urien-rheged.html | Urien Rheged, brenin yr Hen Ogledd",
        "## Castell tywysogion Deheubarth",
        "Yn yr Oesoedd Canol Carreg Cennen oedd canolfan cwmwd Cymreig Is Cennen, rhan o’r Cantref Bychan, ac yn y ddeuddegfed a’r drydedd ganrif ar ddeg roedd yn rhan o etifeddiaeth tywysogion Deheubarth, yr Arglwydd Rhys a’i ddisgynyddion. Y tywysogion Cymreig hynny a gododd y castell cyntaf ar y graig, yr Arglwydd Rhys ei hun yn ail hanner y ddeuddegfed ganrif yn ôl pob tebyg.[[cite:g03-cadw-carregcennen,cc-lloyd2-cennen,cc-ccc-castle]]",
        "Gwelodd Morris batrwm yn hyn. Mae Carreg Cennen, Dinefwr a Dryslwyn yn gwylio’i gilydd ar draws gwlad Tywi, ac roedd yn sicr ‘mai un dyn, neu aelodau un teulu’ a gynlluniodd y tri. Credai mai i amddiffyn yn unig y bwriadwyd Carreg Cennen, yn noddfa olaf i’r tŷ pe syrthiai Dryslwyn a Dinefwr ill dau.[[cite:dn-morris-three,cc-morris-caercynan]]",
        "Rhoddodd Llywelyn Fawr y Cantref Mawr a’r Cantref Bychan i Rys Gryg, mab yr Arglwydd Rhys, yn Aberdyfi yn 1216, ac Is Cennen gyda hwy. Daliodd ei feibion a’i wyrion y tiroedd hyn ar ei ôl, ac nid oeddent bob amser yn gytûn ynghylch sut i’w rhannu.[[cite:cc-lloyd2-rhysgryg,g05-dwb-rhysgryg,cc-lloyd2-cennen]]",
        "-> person-rhys-gryg.html | Rhys Gryg, mab yr Arglwydd Rhys",
        "## 1248: Rhys Fychan yn ennill ei gastell yn ôl",
        "Mae’r castell yn ymddangos gyntaf mewn ysgrifen yn 1248. Y flwyddyn honno, medd Brut y Tywysogion, ‘y cauas Rys Vychan ab Rys Mechyll gastell Karrec Kennen drachefyn’. Ychwanega’r cronicl fod ei fam wedi ei roi ym meddiant y Normaniaid o gas ar ei mab. Roedd Rhys Fychan yn ŵyr i Rys Gryg, ac roedd ei dad Rhys Mechyll wedi marw bedair blynedd ynghynt.[[cite:cc-brut-1248,cc-lloyd2-cennen]]",
        "> Y cauas Rys Vychan ab Rys Mechyll gastell Karrec Kennen drachefyn. | Brut y Tywysogion, 1248",
        "Chwe chan mlynedd yn ddiweddarach galwodd Lewis y cipio hwnnw’n brif ddigwyddiad hanes dilys y castell. Mae’n dangos bod castell Cymreig cryf ar y graig erbyn canol y drydedd ganrif ar ddeg, a bod ei arglwydd yn dywysog o linach Dinefwr.[[cite:cc-lewis-trecastle,cc-archcamb-1858]]",
        "## 1256 a 1257",
        "Wyth mlynedd yn ddiweddarach newidiodd y castell ddwylo o fewn y teulu. Ym mis Rhagfyr 1256 daeth Llywelyn ap Gruffudd i’r de, a chollodd Rhys Fychan Ddinefwr a Charreg Cennen. Rhoddodd Llywelyn hwy i ewythr Rhys, Maredudd ap Rhys Gryg, a ddaliai yn awr y Cantref Mawr a’r Cantref Bychan i gyd.[[cite:cc-lloyd2-cennen,b3g-lloyd-1257]]",
        "Yr haf canlynol ymdeithiodd byddin y brenin i fyny Dyffryn Tywi i adfer Rhys, a dinistriodd Maredudd ap Rhys Gryg a Maredudd ab Owain hi yng Nghoed Llathen a Chymerau, un o fuddugoliaethau mwyaf y Cymry yn yr oes honno.[[cite:b3g-lloyd-1257]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "## 1277: castell y brenin",
        "Ugain mlynedd wedyn daeth rhyfel 1277 â byddinoedd Edward I i’r de. Daeth ei gadlywydd, Pain de Chaworth, i fyny Dyffryn Tywi i Ddinefwr, ac oddi yno, medd Morris, treiddiodd ‘i’r wlad wylltach i’r dwyrain a meddiannu castell Caercynan’, ei enw ef ar Garreg Cennen. Erbyn wythnos gyntaf Mehefin roedd wedi’i gipio.[[cite:cc-morris-caercynan,dn-morris-1277]]",
        "Gwariodd y perchnogion newydd arno ar unwaith: rhoddwyd £285 i drwsio Dinefwr a Charreg Cennen gyda’i gilydd, a gwnaed John Penrhys, un o denantiaid William de Braose yng Ngŵyr, yn geidwad arno. O 1280 roedd yn un o gestyll y brenin dan ofal yr ustus Bogo de Knoville.[[cite:cc-morris-caercynan]]",
        "## 1282: meibion Rhys Fychan",
        "Ni fu’r Cymry’n hir cyn taro’n ôl. Ar noswyl Sul y Blodau 1282 cipiodd Dafydd ap Gruffudd Benarlâg, ac yn y dyddiau wedyn, yn ôl y cynllun, cododd arweinwyr y de gydag ef. Ar 26 Mawrth cipiodd Dafydd, gyda Gruffudd a Llywelyn, meibion Rhys Fychan ac arglwyddi Is Cennen, Lanymddyfri a Charreg Cennen.[[cite:b3g-morris-1282a,b3g-lloyd-1282]]",
        "Barnai Morris fod eu cynllun yn un call. Tynnwyd y cestyll hyn i lawr, symbolau’r darostyngiad, yn lle cau eu hunain ynddynt i gael eu newynu. Ceisiodd y Saeson ennill Carreg Cennen yn ôl, ac ym mis Mehefin ymdeithiodd byddin dan Iarll Caerloyw allan o Ddinefwr tuag ato. Am wythnos bu ei wŷr yn anrheithio’r cylch, a gosodwyd hanner cant o wŷr traed a rhai gweithwyr i ddal yr adfeilion.[[cite:b3g-morris-1282a,b3g-morris-llandeilo]]",
        "Ar y ffordd yn ôl i Ddinefwr, yn llwythog o ysbail a heb sgowtiaid, daliwyd y fyddin gan y Cymry’n disgyn o’r bryniau yn Llandeilo Fawr, a lladdwyd mab William de Valence ymhlith y marchogion. Am chwe wythnos wedyn, medd Morris, roedd y Saeson yn y de bron wedi’u parlysu.[[cite:b3g-morris-llandeilo]]",
        "-> battle-llandeilo-fawr.html | Llandeilo Fawr, 1282",
        "Yn ôl cofnod Cadw collwyd y castell eto yn 1283. Hyd yn oed wedyn roedd gan bobl y wlad rywbeth i’w ddweud. Yn 1283 symudodd tenantiaid William de Braose yng Ngŵyr i diroedd y brenin yng Ngharreg Cennen, gan ddweud y byddai’n well ganddynt fyw dan y brenin na dan arglwydd y Mers.[[cite:cc-cadw-lb,cc-morris-caercynan]]",
        "## 1287: Rhys ap Maredudd",
        "Y tywysog olaf o’r llinach i gipio Carreg Cennen oedd Rhys ap Maredudd o Ddryslwyn, gor-ŵyr yr Arglwydd Rhys. Pan gododd ar 8 Mehefin 1287 goresgynnodd Is Cennen, gyrru John Giffard yn ôl i Lanfair-ym-Muallt, a chipio Dinefwr, Carreg Cennen a Llanymddyfri. Daliodd y goron y castell ei hun o 1287 hyd 1289, tra rhoddid terfyn ar wrthryfel Rhys.[[cite:dn-morris-1287,g19-dwb-rhysapm,cc-cadw-lb]]",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd, 1287",
        "## Y castell tua 1300",
        "Codwyd y castell y dringwch ato heddiw wedi’r rhyfeloedd hynny. Roedd Is Cennen wedi mynd i John Giffard o Brimpsfield yn Swydd Gaerloyw, un o farwniaid Edward I, a thynnodd Giffard a’i fab, John hefyd, y castell Cymreig i lawr a’i ailgodi. Cred Cadw i’r rhan fwyaf o’r gwaith gael ei wneud rhwng 1287 a 1321, yn dilyn syniadau newydd cestyll Edward I yng Nghymru.[[cite:cc-cadw-lb,cc-cadw-visit,cc-ccc-castle]]",
        "Castell cryno ydyw, bron yn sgwâr, tua 87 troedfedd wrth 80, a’i gefn at y clogwyn. Ar y de a’r gorllewin mae’r muriau’n codi’n syth o’r dibyn. Mae’r prif borth yn wynebu’r gogledd, rhwng dau dŵr â sylfeini sbardunog, a chafodd awdur 1858 fod ei ffenestri a’i fowldinau ‘o natur Caernarfon’ i gyd. Mae tŵr crwn yn y gornel ogledd-orllewinol ac un crwn arall yn y gogledd-ddwyrain.[[cite:cc-archcamb-1858,cc-cadw-lb]]",
        "Ar hyd yr ochr ddwyreiniol safai ystafelloedd y llys: y gegin â’i ffwrn, y neuadd uwchben y selerau, a grisiau o’r neuadd i fyny i’r capel mewn tŵr sgwâr, lle gellir gweld sylfaen yr allor a’r piscina o hyd. Roedd ystafelloedd yr arglwydd ei hun yn y gornel dde-ddwyreiniol, yr unig ran â ffenestri’n edrych allan dros y dyffryn.[[cite:cc-archcamb-1858,cc-cadw-lb,cc-ccc-castle]]",
        "Gwnaed y ffordd i mewn mor anodd ag y bo modd. Mae ymwelwyr yn dal i ddringo barbican o risiau a phontydd dros byllau dwfn, gan droi’n siarp i’r dde ac i’r chwith dan y muriau, cyn cyrraedd y bont godi, y ddau borthcwlis a’r porth. Y tu hwnt i’r ward fewnol roedd ward allanol i’r stablau a’r gweithdai, lle saif odyn galch o hyd. Mae’r castell mor glòs ar ei graig nes i awdur 1858 gredu nad oedd ganddo orthwr o gwbl: ‘gorthwr oedd y cyfan’.[[cite:cc-ccc-castle,cc-cadw-lb,cc-archcamb-1858]]",
        "Ni chadwodd y Giffardiaid ef yn hir. Dienyddiwyd y John Giffard ieuengaf yn 1321 wedi’r gwrthryfel yn erbyn Hugh Despenser, a ddaliodd y castell nesaf. Yn 1340 fe’i rhoddwyd i Harri, Dug Lancaster yn ddiweddarach, a daeth i’r goron gyda gweddill tiroedd Lancaster pan gipiodd Harri IV yr orsedd. Mae atgyweiriadau a gofnodwyd yn 1369 yn awgrymu ei fod eisoes wedi’i esgeuluso’n ddrwg.[[cite:cc-cadw-lb]]",
        "## Y rhodfa i’r ogof",
        "Mae’r peth rhyfeddaf yng Ngharreg Cennen dan eich traed. O gornel dde-ddwyreiniol y ward fewnol mae drws cul yn arwain i lawr llawer o risiau i rodfa a godwyd ar hyd wyneb y clogwyn. Fe’i goleuir gan agoriadau bach wedi’u torri drwy’r graig, ‘i oleuo, nid i amddiffyn’, ac yna mae’n troi oddi wrth y golau ac yn rhedeg i lawr i’r bryn.[[cite:cc-cadw-lb,cc-archcamb-1858]]",
        "Mesurodd Lewis yr oriel yn tua hanner can llath o hyd, rhwng tair a deuddeg troedfedd o led a phedair i ddeg troedfedd o uchder. Yn ei phen pellaf, meddai, roedd basn bach a ddaliai ddim mwy na dau alwyn, wedi’i lenwi gan ddŵr yn diferu o’r to. Ar hyd y ffordd mae rhesi o dyllau sgwâr bach wedi’u torri yn y mur, a alwodd awdur 1858 yn ‘gartref y colomennod’, colomendy i fwrdd y castell.[[cite:cc-lewis-llandeilo,cc-archcamb-1858,cc-ccc-castle]]",
        "Mae dadlau o hyd pam yr aeth yr adeiladwyr i’r fath drafferth. Efallai mai’r dŵr oedd y rheswm, er mai ychydig iawn sydd ohono. Neu efallai iddynt leinio a chau’r ogof fel na allai gelyn ei defnyddio i sleifio i mewn neu i danseilio’r muriau uwchben. Heddiw mae angen tortsh i fynd i’r pen draw, lle mae’r rhodfa’n agor i’r ogof naturiol.[[cite:cc-ccc-castle,cc-cadw-visit]]",
        "## Owain Glyndŵr, Gorffennaf 1403",
        "Yn haf 1403 daeth y rhyfel yn ôl i Ddyffryn Tywi. Ar 2 Gorffennaf cododd Cymry Sir Gaerfyrddin dros Owain Glyndŵr ac amgylchynu Dinefwr; cipiodd Owain Lanymddyfri a llosgi Llandeilo, ac yna, fel yr ysgrifennodd J. H. Wylie, amgylchynodd ‘gaer graig Carrick Cennin’. Yn ôl llinell amser Cymdeithas Owain Glyndŵr roedd o flaen Carreg Cennen gydag wyth gant o wŷr ar 5 Gorffennaf.[[cite:b3h-wylie-1403,cc-wylie,gl-ogs-1403]]",
        "Yr un diwrnod ysgrifennodd y ceidwad, John Skydmore, lythyr o’r tu mewn i’r muriau, ac mae’r gwreiddiol wedi goroesi ymhlith llawysgrifau Cotton. Ni allai hepgor yr un dyn i gario’r newydd, meddai, ‘ne no man may pas by no wey hennes’. Roedd Sir Gaerfyrddin i gyd, Cydweli, Carnwyllion ac Is Cennen wedi tyngu i Owain y diwrnod cynt. Roedd Skydmore wedi siarad ag Owain yn Nryslwyn dan gadoediad a gofyn am lythyr diogel i anfon adref ei wraig, ei mam a’u teulu, ond ni chaniatâi Owain hynny.[[cite:cc-ellis-skydmore,cc-hingeston]]",
        "> No man may pas by no wey hennes (ni all neb fynd heibio o’r fan hon ar unrhyw ffordd). | John Skydmore, yng Ngharreg Cennen, 5 Gorffennaf 1403",
        "O fewn diwrnod roedd Caerfyrddin wedi syrthio i Owain. Yn ôl cofnod Cadw cipiwyd Carreg Cennen hefyd, a dywedwyd bod ei muriau wedi’u ‘dinistrio’n llwyr’. Erbyn diwedd Tachwedd roedd yn un o’r cestyll a roddwyd dan awdurdod Dug Efrog yn Ne Cymru.[[cite:cc-ellis-kyngeston,cc-cadw-lb,cc-wylie]]",
        "-> event-owain-glyndwr-at-carreg-cennen.html | Owain Glyndŵr yng Ngharreg Cennen, 1403",
        "## Lancaster ac Efrog",
        "Hanner canrif yn ddiweddarach roedd Carreg Cennen yn nwylo’r Cymro mwyaf yn y de. Yn 1454 a 1455 trwsiwyd y castell a gosodwyd garsiwn ynddo ar orchymyn Gruffudd ap Nicolas, ffigur blaenaf tywysogaeth De Cymru, a fu’n farnwr dros y beirdd yn eisteddfod fawr Caerfyrddin ychydig flynyddoedd ynghynt. Priododd ei ferch Mawd â Syr John Skydmore o Swydd Henffordd, a ddygai’r un enw â cheidwad 1403.[[cite:g20-dwb-gapn,cc-evans-skydmore]]",
        "Yn Rhyfeloedd y Rhosynnau safodd y castell dros dŷ Lancaster. Cymerodd Siasbar Tudur, ewythr yr ifanc Harri Tudur, gwnstabliaeth Carreg Cennen, Caerfyrddin ac Aberystwyth i’w ddwylo’i hun. Wedi buddugoliaeth yr Iorciaid yn 1461 barnwyd bod y castell yn ormod o berygl i’w adael yn sefyll, ac yn 1462 gwnaeth yr Iorciaid ef yn ddiwerth.[[cite:pb-evans-jasper,cc-cadw-lb,cc-ccc-castle]]",
        "-> event-the-carmarthen-eisteddfod.html | Eisteddfod Caerfyrddin",
        "Gwnaeth y dymchwel y rhan fwyaf o’i ddifrod y tu mewn, a dyna pam mae’r ward fewnol mor adfeiliedig tra bo wyneb allanol y muriau’n edrych yn gadarn o hyd. Hyd yn oed yn adfail roedd y castell yn wobr. Ymhlith ei berchnogion diweddarach roedd Syr Rhys ap Thomas, prif gefnogwr Cymreig Harri Tudur, yna Fychaniaid y Gelli Aur, a thrwyddynt hwy Ieirll Cawdor.[[cite:cc-ccc-castle,g26-dwb-rhys]]",
        "## Ei achub a’i weld",
        "Yn y bedwaredd ganrif ar bymtheg dechreuodd Iarll Cawdor achub yr hyn oedd ar ôl, gan adfer sawl rhodfa fur a thrwsio llawer o’r agoriadau. Yn 1932 rhoddwyd y castell yng ngofal y Swyddfa Weithfeydd, ac yn y 1960au aeth gyda Fferm y Castell islaw i deulu Morris. Mae’n dal yn eiddo preifat i’r teulu ffermio, a Cadw sy’n gofalu am y muriau.[[cite:cc-cadw-lb,cc-ccc-castle]]",
        "Darganfu’r arlunwyr ef ymhell cyn y torfeydd. Tynnodd J. M. W. Turner lun o’r castell ar ei graig yn 1798 a rhoi llawer o sylw iddo yn ei lyfrau brasluniau; mae ei liwiau cyfoethog, prudd yn ei glymu wrth syniad yr Aruchel.[[cite:g03-tate-turner-cennen]]",
        "Heddiw rydych yn gadael y car wrth y fferm, lle mae gwartheg Hirgorn pedigri yn pori, ac yn cerdded i fyny’r bryn mewn deg neu bymtheg munud. Mae ystafelloedd te a siop grefftau ar y fferm. Pleidleisiodd darllenwyr cylchgrawn Countryfile mai Carreg Cennen yw’r adfail mwyaf rhamantus yng Nghymru, ac ers 2024 mae Cadw yn defnyddio’i enw Cymraeg, Castell Carreg Cennen, yn Saesneg yn ogystal ag yn Gymraeg.[[cite:g73-ccc-farm,cc-ccc-castle,cc-cadw-visit,g77-gov-cadwnames]]",
        "Dewch â thortsh. Wedi croesi’r barbican a sefyll yn y neuadd adfeiliedig, ewch i lawr y grisiau yn y gornel dde-ddwyreiniol i’r rhodfa dywyll. Ar y gwaelod, yn yr ogof dan y castell, rydych yn sefyll lle cafwyd yr olion dynol hynaf ar y graig, dan y graig lle mae traddodiad Cymru’n dweud bod rhyfelwr yn cysgu o hyd.[[cite:cc-ccc-castle,g03-coflein-carregcennen]]",
        "## Rhagor am Garreg Cennen",
        "-> event-owain-glyndwr-at-carreg-cennen.html | Owain Glyndŵr yng Ngharreg Cennen, 1403",
        "-> person-rhys-gryg.html | Rhys Gryg, arglwydd y Cantref Mawr",
        "-> place-dinefwr.html | Castell Dinefwr, llys y de",
        "-> place-dryslwyn.html | Castell Dryslwyn, trydydd castell Tywi",
    ],
)
