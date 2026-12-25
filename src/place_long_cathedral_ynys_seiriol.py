"""Ynys Seiriol, Puffin Island: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "ynys-seiriol" (a new
place, its line in src/places2.py). Penmon, the twin house on the shore, has its own page, place-penmon.html, and is
only linked here, not retold.

New sources, prefix ysr- (read 25 Dec 2026): Monastic Wales, site 47 (Puffin Island) with its events 218, 219 and 724,
and site 46 (Penmon); Harold Hughes, ‘Ynys Seiriol’, Archaeologia Cambrensis, 6th series, vol. 1 (April 1901),
pp. 85–108 (Internet Archive); Gerald of Wales, Itinerary through Wales, Hoare's translation (Everyman, Internet
Archive), book II, chapter 7; Samuel Lewis, A Topographical Dictionary of Wales (1849), ‘Penmon’, on British History
Online; Cadw's listed-building report 5529 (the former telegraph station). Earlier keys copied under ysr- names, as the
lead asked: g62-lbs-seiriol -> ysr-lbs-seiriol, g62-lbs-cybi-clorach -> ysr-lbs-cybi, cf-rhs-dwb-seiriol ->
ysr-dwb-seiriol, t3a-wcd-seiriol -> ysr-wcd-seiriol, dv-gough -> ysr-ac, ps-maelgwn -> ysr-dwb-maelgwn,
cf-rhs-lloyd-v2 -> ysr-lloyd2 (only the pages about the island), g79-coflein-ynysseiriol -> ysr-coflein,
g74-dp-puffin -> ysr-dp-puffin. The Wikipedia key pg-puffin-wiki is not used.
Middle way: the signal staff of 1826 is Lewis's date; Cadw gives 1827 for the first working of the Holyhead–Liverpool
line and 1841 for the station house that stands today, so all three are told. The tower is dated to the first half of
the twelfth century (Hughes; Coflein ‘twelfth-century’). Maelgwn's burial on the island is told as tradition, as the
site tells it elsewhere (person-maelgwn-gwynedd, place-penmon). The allegations against Prior Gervase in 1303 are left
out (nothing negative about the figures of Welsh history)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"

CITES["ysr-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Puffin Island (Priory), also known as Priestholme, Ynys Seiriol, Ynys Lannog; with events 218 and 219",
    _MW_BY[0], _MW_BY[1],
    "Augustinian Canons, medieval diocese of Bangor, lordship of Gwynedd, twin establishment of Penmon; a religious "
    "community settled on the island in the sixth century and probably became Augustinian in the early thirteenth century, "
    "at the same time as Penmon; Gerald of Wales says that whenever there was strife in the community a plague of mice "
    "devoured the food; the church and buildings stood within an oval early medieval walled enclosure about 80–100 metres "
    "across; the church had a short nave, a chancel (later overlain by a cottage), a south transept and a small central "
    "tower; excavations in 1896 uncovered a small early chancel which may predate the tower, the later chancel being "
    "thirteenth-century; a range of buildings stood north-west of the church along the enclosure wall, and human bones "
    "found north-east of the church suggest a cemetery there. In 1221 Llywelyn the Great issued a charter confirming the "
    "canons of Puffin Island in possession of Penmon with all its appurtenances as far as the township of Trecastell, free "
    "for ever from all secular service, reconfirmed by Dafydd in 1229 and 1238 and in 1247 by Llywelyn ap Gruffudd and "
    "Owain ap Gruffudd (event 218). The house was dissolved at some date between 25 February and 13 June 1537 (event 219). "
    "Access: private.",
    "Canoniaid Awstinaidd, esgobaeth ganoloesol Bangor, arglwyddiaeth Gwynedd, tŷ gefell Penmon; ymsefydlodd cymuned "
    "grefyddol ar yr ynys yn y chweched ganrif, a daeth yn Awstinaidd ar ddechrau’r drydedd ganrif ar ddeg yn ôl pob "
    "tebyg, yr un pryd â Phenmon; dywed Gerallt Gymro fod pla o lygod yn bwyta’r bwyd pryd bynnag y codai cynnen yn y "
    "gymuned; safai’r eglwys a’r adeiladau o fewn lloc hirgrwn â mur o’r Oesoedd Canol cynnar, tua 80–100 metr ar ei "
    "draws; roedd gan yr eglwys gorff byr, cangell (a orchuddiwyd wedyn gan fwthyn), transept deheuol a thŵr canol bach; "
    "cafodd cloddio yn 1896 gangell gynnar fechan a all fod yn hŷn na’r tŵr, a’r gangell ddiweddarach o’r drydedd ganrif "
    "ar ddeg; safai rhes o adeiladau i’r gogledd-orllewin o’r eglwys ar hyd mur y lloc, a cheir awgrym o fynwent i’r "
    "gogledd-ddwyrain lle cafwyd esgyrn dynol. Yn 1221 rhoddodd Llywelyn Fawr siarter yn cadarnhau Penmon a’i holl "
    "berthynasau hyd drefgordd Trecastell i ganoniaid yr ynys, yn rhydd am byth o bob gwasanaeth bydol; fe’i "
    "hailgadarnhawyd gan Ddafydd yn 1229 a 1238 ac yn 1247 gan Lywelyn ap Gruffudd ac Owain ap Gruffudd (digwyddiad 218). "
    "Diddymwyd y tŷ rywbryd rhwng 25 Chwefror a 13 Mehefin 1537 (digwyddiad 219). Mynediad: preifat.",
    url=_MW + "site/47")

CITES["ysr-mw-penmon"] = src(
    "Monastic Wales: Penmon", "Monastic Wales: Penmon", "Site details: Penmon (Priory)",
    _MW_BY[0], _MW_BY[1],
    "Augustinian from the early thirteenth century, when canons replaced the community of secular clerks; affiliated to "
    "Puffin Island as its twin establishment; 1221, the canons of Puffin Island acquired an onshore site at Penmon; 1229 "
    "and 1238, Dafydd ap Llywelyn confirmed his father’s charter; 1247, further confirmations by Llywelyn ap Gruffudd and his "
    "brother Owain; 1258, the prior of Penmon witnessed Llywelyn’s charter to Maredudd ap Rhys with the prior of "
    "Beddgelert and the abbots of Bardsey and Aberconwy; 1282, the priory suffered in the Edwardian wars and was burned, "
    "and the community received £46 compensation; c. 1535, Valor Ecclesiasticus income just over £40.",
    "Awstinaidd o ddechrau’r drydedd ganrif ar ddeg, pan ddaeth canoniaid yn lle’r gymuned o glerigwyr seciwlar; yn "
    "gefell i Ynys Seiriol; 1221, cafodd canoniaid yr ynys safle ar y lan ym Mhenmon; 1229 a 1238, cadarnhaodd Dafydd ap "
    "Llywelyn siarter ei dad; 1247, cadarnhad pellach gan Lywelyn ap Gruffudd a’i frawd Owain; 1258, tystiodd prior Penmon "
    "i siarter Llywelyn i Faredudd ap Rhys gyda phrior Beddgelert ac abadau Enlli ac Aberconwy; 1282, dioddefodd y "
    "priordy yn rhyfeloedd Edward a’i losgi, a chafodd y gymuned £46 o iawndal; tua 1535, incwm yn y Valor Ecclesiasticus "
    "ychydig dros £40.",
    url=_MW + "site/46")

CITES["ysr-hughes"] = src(
    "Hughes, ‘Ynys Seiriol’, 1901", "Hughes, ‘Ynys Seiriol’, 1901",
    "‘Ynys Seiriol’, Archaeologia Cambrensis, 6th series, vol. 1, part 2 (April 1901), pp. 85–108",
    "Harold Hughes, Cambrian Archaeological Association (Internet Archive)", "Harold Hughes, Cymdeithas Hynafiaethau Cymru (Internet Archive)",
    "A limestone rock off the south-east tip of Anglesey, separated by a deep channel, known as the Isle of Glannauc, "
    "Priestholm, Puffin Island and Ynys Seiriol; about three-quarters of a mile long by about 360 yards wide at high tide; "
    "the summit, 193 ft, at the south-west end; the only buildings an old tower with a cottage on its south side, and at the "
    "east end the former telegraph station of the Liverpool Dock Board, now a biological station under Dr P. J. White, "
    "Professor of Zoology at the University College of North Wales; with leave from Sir Richard Bulkeley, Hughes and White "
    "excavated from 1896. In 629 Cadwallon was blockaded on the island: ‘Obsessio Catguollaun regis in insula Glannauc’ "
    "(Annales Cambriae). Brut y Tywysogion, 968: ‘Macht ab Harallt’ came to Anglesey and laid waste Penmon, ‘which "
    "previously was the fairest spot in all Anglesey’. Gerald, 1188: hermits living by the labour of their hands; mice; Ynys "
    "Lenach, the Ecclesiastical Island; no woman enters. Charters recited in an inspeximus of 23 Edward I: Llywelyn to the "
    "canons of the Isle of Glannauch, 1221; David, 1229 (‘done in the Isle of Glannauc’); Llywelyn, ‘Prince of Aberffraw, "
    "Lord of Snowdon’, to the prior and canons ‘serving God and the Blessed Mary therein’, 1237; David, 1238; Llywelyn son of "
    "Gruffudd, 1247; Owain son of Gruffudd, confirming the gifts of Llywelyn, David ‘and L. our brother’, 1247. In the "
    "fourteenth century ‘the convent of Prestholm’; 4 June 1414, election of Thomas de Trenthin to ‘the Priory of St. "
    "Seiriol, of the Order of St. Augustine’; 1524, ‘John Godffrey, Prior of St. Seiriol, Prestholme, alias Penmon’; the "
    "property stayed with the Crown, leased, till 1564, when Queen Elizabeth sold it to J. Moore, with the note of 29 April "
    "1564: ‘what nombre of acres the premisses conteyne I knowe not, nor of what compase the saide Ilelande is’; 1775: ‘much "
    "frequented in summer, as having great plenty of sea-fowls and rabbits’. The tower, the only ancient building above "
    "ground, measures inside 8 ft 5 in by 8 ft 3 in; round-headed arches east and west into the sanctuary and nave; two "
    "stages divided by a string-course, belfry-lights in the upper stage; a steep stone roof of rough rubble built on "
    "wooden centering; no staircase; ‘might date from the first half of the twelfth century’. East of the tower a small "
    "chamber, 5 ft each way, of rough unmortared rubble, the original eastern arm of the church, with a pointed roof and a "
    "curved stone ceiling, recalling early buildings in Ireland; in it, laid on the rock with feet to the east, the skeleton "
    "of a man in the later stage of middle life, ‘no ordinary personage’; in the débris, bones of dog, rabbit, ox, sheep, "
    "pig, rat, chough and puffin.",
    "Craig galchfaen oddi ar benrhyn de-ddwyreiniol Môn, a sianel ddofn rhyngddi a’r ynys, a adwaenir fel Ynys Glannauc, "
    "Priestholm, Puffin Island ac Ynys Seiriol; tua thri chwarter milltir o hyd a thua 360 llath o led ar benllanw; y copa, "
    "193 troedfedd, yn y pen de-orllewinol; yr unig adeiladau yw hen dŵr â bwthyn ar ei ochr ddeheuol, ac yn y pen "
    "dwyreiniol hen orsaf delegraff Bwrdd Dociau Lerpwl, yn awr yn orsaf fioleg dan Dr P. J. White, Athro Söoleg Coleg "
    "Prifysgol Gogledd Cymru; gyda chaniatâd Syr Richard Bulkeley, bu Hughes a White yn cloddio o 1896. Yn 629 gwarchaewyd "
    "ar Gadwallon ar yr ynys: ‘Obsessio Catguollaun regis in insula Glannauc’ (Annales Cambriae). Brut y Tywysogion, 968: "
    "daeth ‘Macht ab Harallt’ i Fôn a diffeithio Penmon, ‘lle y doedd deccaf cyn no hynny yn holl ynys Fôn’. Gerallt, 1188: "
    "meudwyaid yn byw ar lafur eu dwylo; llygod; Ynys Lenach, yr Ynys Eglwysig; ni ddaw gwraig iddi. Siarteri a "
    "adroddwyd mewn cadarnhad o 23 Edward I: Llywelyn i ganoniaid Ynys Glannauch, 1221; Dafydd, 1229 (‘a wnaed yn Ynys "
    "Glannauc’); Llywelyn, ‘Tywysog Aberffraw, Arglwydd Eryri’, i’r prior a’r canoniaid ‘sy’n gwasanaethu Duw a’r "
    "Fendigaid Fair yno’, 1237; Dafydd, 1238; Llywelyn ap Gruffudd, 1247; Owain ap Gruffudd, yn cadarnhau rhoddion "
    "Llywelyn, Dafydd ‘a Ll. ein brawd’, 1247. Yn y bedwaredd ganrif ar ddeg ‘cwfaint Prestholm’; 4 Mehefin 1414, ethol "
    "Thomas de Trenthin i ‘Briordy Sant Seiriol, o Urdd Sant Awstin’; 1524, ‘John Godffrey, Prior Sant Seiriol, Prestholme, "
    "alias Penmon’; arhosodd yr eiddo gyda’r Goron, ar brydles, hyd 1564, pan werthodd y Frenhines Elisabeth ef i J. Moore, "
    "gyda nodyn 29 Ebrill 1564 nad oedd yr ysgrifennwr yn gwybod sawl erw oedd ynddo na maint yr ynys; 1775: llawer yn "
    "mynd yno yn yr haf am fod yno ddigon o adar môr a chwningod. Mae’r tŵr, yr unig hen adeilad uwch y ddaear, yn mesur "
    "8 tr 5 mod wrth 8 tr 3 mod y tu mewn; bwâu crwn i’r dwyrain a’r gorllewin i’r cysegr a chorff yr eglwys; dau lawr "
    "wedi’u rhannu gan linyn-gwrs, ffenestri clychau yn y llawr uchaf; to cerrig serth o rwbel garw a godwyd ar fframwaith "
    "pren; dim grisiau; ‘gall ddyddio o hanner cyntaf y ddeuddegfed ganrif’. I’r dwyrain o’r tŵr siambr fach, 5 troedfedd "
    "bob ffordd, o rwbel garw heb forter, sef braich ddwyreiniol wreiddiol yr eglwys, â tho pigfain a nenfwd carreg crwm, yn "
    "debyg i adeiladau cynnar Iwerddon; ynddi, ar y graig â’i draed tua’r dwyrain, sgerbwd gŵr yng nghyfnod olaf canol oed, "
    "‘dim person cyffredin’; yn y rwbel, esgyrn ci, cwningen, ych, dafad, mochyn, llygoden fawr, brân goesgoch a phâl.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1901-04_1_part-2")

CITES["ysr-gerald"] = src(
    "Gerald of Wales, Itinerary, II.7", "Gerallt Gymro, Hanes y Daith, II.7",
    "The Itinerary through Wales, book II, chapter 7 (translated by Sir Richard Colt Hoare), p. 123",
    "Giraldus Cambrensis, Everyman’s Library (Internet Archive)", "Giraldus Cambrensis, Everyman’s Library (Internet Archive)",
    "‘There is a small island, almost adjoining to Anglesey, which is inhabited by hermits, living by manual labour, and "
    "serving God. It is remarkable that when, by the influence of human passions, any discord arises among them, all their "
    "provisions are devoured and infected by a species of small mice, with which the island abounds; but when the discord "
    "ceases, they are no longer molested … This island is called in Welsh, Ynys Lenach, or the ecclesiastical island, "
    "because many bodies of saints are deposited there, and no woman is suffered to enter it.’ Hoare’s note: Ynys Lenach, "
    "now Priestholme Island, bore also the title of Ynys Seiriol, from a saint who lived on it in the sixth century, and is "
    "named by Dugdale and Pennant as Insula Glannauch.",
    "‘Mae ynys fechan, bron yn cyffwrdd â Môn, lle mae meudwyaid yn byw, yn byw ar lafur eu dwylo ac yn gwasanaethu Duw. "
    "Rhyfedd yw, pan gyfyd anghydfod yn eu plith drwy ddylanwad nwydau dynol, fod eu holl fwyd yn cael ei ddifa a’i "
    "lygru gan fath o lygod bychain, y mae’r ynys yn llawn ohonynt; ond pan ddaw’r anghydfod i ben, ni phoenir hwy mwyach "
    "… Gelwir yr ynys hon yn Gymraeg yn Ynys Lenach, neu’r ynys eglwysig, am fod cyrff llawer o saint wedi’u rhoi i "
    "orwedd yno, ac ni oddefir i’r un wraig fynd iddi.’ Nodyn Hoare: Ynys Lenach, Priestholme yn awr, a elwid hefyd yn "
    "Ynys Seiriol, ar ôl sant a fu’n byw arni yn y chweched ganrif, ac a enwir gan Dugdale a Pennant yn Insula Glannauch.",
    url="https://archive.org/details/itinerarythroug00girauoft")

CITES["ysr-lewis"] = src(
    "Lewis, Topographical Dictionary: Penmon", "Lewis, Topographical Dictionary: Penmon", "‘Penmon’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), on British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), ar British History Online",
    "Within the parish is the small extra-parochial island of Priestholme, anciently called Ynys Seiriol, and now commonly "
    "Puffin Island, from the number of puffins that frequent it; originally a place of devotional retirement, where St "
    "Seiriol is said to have had a hermitage, which afterwards became a cell to Penmon; the brethren were styled ‘Canonici "
    "de Insulâ Glannauch’; on the island are the remains of the church tower, serving as a landmark, the foundations of "
    "other buildings, and a hut lived in by the family of a man who attends a signal staff, erected here in 1826, in "
    "connexion with Llandudno on the east and Llaneilian on the west, a link in the telegraph between Liverpool and "
    "Holyhead; Penmon and the country round were laid waste by the Danes in 969; Maelgwn Gwynedd, Prince of North Wales, "
    "the original founder of the ancient priory, is said to have been buried in Priestholme.",
    "O fewn y plwyf mae ynys fach Priestholme, y tu allan i bob plwyf, a elwid gynt yn Ynys Seiriol, ac yn awr yn gyffredin "
    "yn Puffin Island, o nifer y palod sy’n mynd yno; lle encilio defosiynol oedd hi’n wreiddiol, lle dywedir bod gan Seiriol "
    "feudwyfa, a ddaeth wedyn yn gell i Benmon; gelwid y brodyr yn ‘Canonici de Insulâ Glannauch’; ar yr ynys mae olion tŵr "
    "yr eglwys, sy’n nod tir, sylfeini adeiladau eraill, a chwt lle mae teulu gŵr sy’n gofalu am bolyn signal, a godwyd yma "
    "yn 1826, mewn cysylltiad â Llandudno i’r dwyrain a Llaneilian i’r gorllewin, yn ddolen yn y telegraff rhwng Lerpwl a "
    "Chaergybi; diffeithiwyd Penmon a’r wlad o gwmpas gan y Daniaid yn 969; dywedir i Faelgwn Gwynedd, Tywysog Gogledd "
    "Cymru, sylfaenydd gwreiddiol yr hen briordy, gael ei gladdu yn Priestholme.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp308-318")

CITES["ysr-cadw-telegraph"] = src(
    "Cadw: Former Telegraph Station, Puffin Island", "Cadw: Hen Orsaf Delegraff, Ynys Seiriol",
    "Former Telegraph Station, Puffin Island (listed building 5529, Grade II, designated 30 January 1968)",
    "Cadw, listed-building full report", "Cadw, adroddiad llawn ar adeilad rhestredig",
    "At the north-east end of the small island of Priestholm, or Puffin Island; a former telegraph station built in 1841, "
    "one of the original stations on the Holyhead to Liverpool telegraph, which first operated in 1827; the 1841 census "
    "records James Adams, a signalman from Cornwall, living at the station with his wife and two young children; the "
    "Adams family occupied it until the 1860s, and in 1871 ‘Puffin Island House’ was unoccupied; in 1887 the station was "
    "converted from a Dock Board observatory to a biological station; now derelict; single storey, of brick and stone, with "
    "a central chimney and a wing to the north; listed as one of a series of stations linking the north Wales coast from "
    "Liverpool to Holyhead.",
    "Ym mhen gogledd-ddwyreiniol ynys fach Priestholm, neu Ynys Seiriol; hen orsaf delegraff a godwyd yn 1841, un o "
    "orsafoedd gwreiddiol telegraff Caergybi i Lerpwl, a weithiodd gyntaf yn 1827; mae cyfrifiad 1841 yn cofnodi James "
    "Adams, signalwr o Gernyw, yn byw yn yr orsaf gyda’i wraig a dau o blant bach; bu teulu Adams yno hyd yr 1860au, ac yn "
    "1871 roedd ‘Puffin Island House’ yn wag; yn 1887 troes yr orsaf o arsyllfa’r Bwrdd Dociau yn orsaf fioleg; adfail yn "
    "awr; un llawr, o frics a cherrig, â simnai ganol ac adain i’r gogledd; rhestrwyd yn un o gyfres o orsafoedd a gysylltai "
    "arfordir gogledd Cymru o Lerpwl i Gaergybi.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5529")

CITES["ysr-lbs-seiriol"] = src(
    "Lives of the British Saints: Seiriol", "Lives of the British Saints: Seiriol",
    "The Lives of the British Saints, vol. IV, pp. 177–180: S. Seiriol, Abbot, Confessor",
    "S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1907–1913 (Internet Archive)",
    "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913 (Internet Archive)",
    "Seiriol was the son of Owain Danwyn ab Einion Yrth ab Cunedda Wledig and brother of Einion Frenin and Meirion, known "
    "in Anglesey as Seiriol Wyn, the Fair; by a document in the Iolo MSS Einion Frenin of Llŷn founded a cor at Penmon and "
    "set his brother over it; he used to retire to Ynys Seiriol, Puffin Island, where are the ruins of a church of Seiriol, "
    "and there Maelgwn Gwynedd was buried in 547; its first name was Ynys Lannog, in Norse Priestholm, and later Puffin "
    "Island; Sir John Wynn of Gwydir tells of his hermitage and chapel at Penmaen-mawr and the ledge called Clipyn Seiriol; "
    "Seiriol and Cybi were bosom friends; his festival is 1 February in Peniarth MS 186; to Maelgwn is ascribed the "
    "foundation of both Penmon and Caer Gybi.",
    "Roedd Seiriol yn fab i Owain Danwyn ab Einion Yrth ab Cunedda Wledig ac yn frawd i Einion Frenin a Meirion, ac fe’i "
    "gelwir ym Môn yn Seiriol Wyn; yn ôl dogfen yn Llawysgrifau Iolo sefydlodd Einion Frenin o Lŷn gôr ym Mhenmon a "
    "gosod ei frawd yn ben arno; arferai encilio i Ynys Seiriol, lle mae adfeilion eglwys Seiriol, ac yno y claddwyd "
    "Maelgwn Gwynedd yn 547; ei henw cyntaf oedd Ynys Lannog, Priestholm yn Norseg, ac wedyn Puffin Island; mae Syr John "
    "Wynn o Wydir yn sôn am ei feudwyfa a’i gapel ym Mhenmaen-mawr a’r silff a elwir Clipyn Seiriol; roedd Seiriol a Chybi "
    "yn gyfeillion mynwesol; ei ŵyl yw 1 Chwefror yn Peniarth 186; priodolir i Faelgwn sefydlu Penmon a Chaer Gybi.",
    url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

CITES["ysr-lbs-cybi"] = src(
    "Lives of the British Saints: Cybi", "Lives of the British Saints: Cybi",
    "The Lives of the British Saints, vol. II, p. 209: S. Cybi, Abbot, Confessor",
    "S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1907–1913 (Internet Archive)",
    "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913 (Internet Archive)",
    "A tradition still current in Anglesey says that Cybi and Seiriol used to meet at midday at the wells of Clorach, in "
    "the parish of Llandyfrydog, about midway between Holyhead and Penmon; Cybi, walking east in the morning and west in the "
    "afternoon, had the sun always in his face and became tanned, while Seiriol, with his back to the sun, kept his fair "
    "complexion, so that they are called Seiriol Wyn (the Fair) and Cybi Felyn (the Tawny); Ffynnon Gybi was filled up "
    "about 1840, but Ffynnon Seiriol still flows; Matthew Arnold wrote of the two saints in his sonnet East and West, and "
    "John Morris-Jones has a sonnet on them in his Caniadau.",
    "Mae traddodiad sy’n fyw o hyd ym Môn yn dweud y byddai Cybi a Seiriol yn cyfarfod ganol dydd wrth ffynhonnau Clorach, "
    "ym mhlwyf Llandyfrydog, tua hanner ffordd rhwng Caergybi a Phenmon; roedd yr haul bob amser yn wyneb Cybi, a gerddai "
    "tua’r dwyrain yn y bore a thua’r gorllewin yn y prynhawn, a melynodd ei groen, tra cadwodd Seiriol, â’i gefn at yr "
    "haul, ei wedd olau, fel y’u gelwir yn Seiriol Wyn a Chybi Felyn; llanwyd Ffynnon Gybi tua 1840, ond mae Ffynnon "
    "Seiriol yn llifo o hyd; ysgrifennodd Matthew Arnold am y ddau sant yn ei soned East and West, ac mae gan John "
    "Morris-Jones soned arnynt yn ei Caniadau.",
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt")

CITES["ysr-dwb-seiriol"] = src(
    "Dictionary of Welsh Biography: Seiriol", "Y Bywgraffiadur: Seiriol", "SEIRIOL (c. 500–c. 550), founder and first abbot of Penmon church",
    "J. W. James, Dictionary of Welsh Biography (1959)", "J. W. James, Y Bywgraffiadur Cymreig (1959)",
    "Son of Owain Danwyn ab Einion Yrth ap Cunedda Wledig, second cousin and contemporary of Maelgwn Gwynedd; by Anglesey "
    "tradition a great friend of St Cybi; the chief saint of the Dindaethwy district of Anglesey and of Penmaenmawr; his "
    "feast in the earliest calendars was 1 February.",
    "Mab Owain Danwyn ab Einion Yrth ap Cunedda Wledig, cyfyrder a chyfoeswr i Faelgwn Gwynedd; yn ôl traddodiad Môn yn "
    "gyfaill mawr i Gybi Sant; prif sant ardal Dindaethwy ym Môn a Phenmaen-mawr; ei ŵyl yn y calendrau cynharaf oedd 1 "
    "Chwefror.",
    url="https://biography.wales/article/s-SEIR-IOL-0500")

CITES["ysr-wcd-seiriol"] = src(
    "Bartrum, Welsh Classical Dictionary: Seiriol", "Bartrum, Welsh Classical Dictionary: Seiriol", "SEIRIOL",
    "Peter C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993)",
    "Peter C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993)",
    "Seiriol is the saint of Penmon; according to NLW MS 820 (about 1625), said to be an account by Sir John Wynn of Gwydir, "
    "he had a pavement made on which he might walk dry from his church at Priestholm to his chapel at Penmaenmawr, and he cut "
    "a passage through the rock from Dwygyfylchi to Llanfairfechan, which ‘is the kinges highway’.",
    "Seiriol yw sant Penmon; yn ôl llawysgrif LlGC 820 (tua 1625), y dywedir ei bod yn adroddiad gan Syr John Wynn o Wydir, "
    "parodd wneud palmant er mwyn cerdded yn sych o’i eglwys ar Ynys Seiriol i’w gapel ym Mhenmaenmawr, a thorrodd fwlch "
    "drwy’r graig o Ddwygyfylchi i Lanfairfechan, sef ‘the kinges highway’.",
    url="https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt#from=2250000")

CITES["ysr-ac"] = src(
    "Gough-Cooper, Annales Cambriae, 2012", "Gough-Cooper, Annales Cambriae, 2012",
    "Annales Cambriae, from Saint Patrick to AD 682: Texts A, B and C in Parallel",
    "Henry Gough-Cooper, The Heroic Age 15 (2012)", "Henry Gough-Cooper, The Heroic Age 15 (2012)",
    "Text A (Harley 3859), year 103 (AD 547): ‘Mortalitas magna in qua pausat mailcun rex genedotae’, the great mortality "
    "in which Maelgwn, king of Gwynedd, sleeps; Text B adds in Welsh ‘hir hun wailgun en llis Ros’, the long sleep of "
    "Maelgwn in the court of Rhos.",
    "Testun A (Harley 3859), blwyddyn 103 (547 OC): ‘Mortalitas magna in qua pausat mailcun rex genedotae’, y farwolaeth "
    "fawr y mae Maelgwn, brenin Gwynedd, yn huno ynddi; mae testun B yn ychwanegu yn Gymraeg ‘hir hun wailgun en llis Ros’, "
    "hir hun Maelgwn yn llys Rhos.",
    url="https://www.heroicage.org/issues/15/gough-cooper.php")

CITES["ysr-dwb-maelgwn"] = src(
    "Dictionary of Welsh Biography: Maelgwn Gwynedd", "Y Bywgraffiadur: Maelgwn Gwynedd", "Maelgwn Gwynedd (died c. 547), king of Gwynedd and monk",
    "William Hopkin Davies, Dictionary of Welsh Biography, National Library of Wales",
    "William Hopkin Davies, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "Son of Cadwallon Lawhir and great-grandson of Cunedda Wledig, he ruled Gwynedd in the second quarter of the sixth "
    "century, a kingdom taking in most of north-west Wales with Anglesey; tall, excelling most rulers of his day in power, "
    "an able military leader, generous by nature; traditions tell of many privileges he gave to religious centres; by an "
    "old Welsh saying he fell into his ‘long sleep in the court of Rhos’; he died in a great plague about 547.",
    "Mab Cadwallon Lawhir a gor-ŵyr Cunedda Wledig; teyrnasodd ar Wynedd yn ail chwarter y chweched ganrif, teyrnas a "
    "gynhwysai’r rhan fwyaf o ogledd-orllewin Cymru gyda Môn; tal, yn rhagori ar y rhan fwyaf o reolwyr ei oes mewn grym, "
    "arweinydd milwrol galluog, hael wrth natur; mae traddodiadau’n sôn am y breintiau lawer a roddodd i ganolfannau "
    "crefyddol; yn ôl hen ddywediad Cymraeg syrthiodd i’w ‘hir hun yn llys Rhos’; bu farw mewn pla mawr tua 547.",
    url="https://biography.wales/article/s-MAEL-GWY-0547")

CITES["ysr-dwb-cadwallon"] = src(
    "Dictionary of Welsh Biography: Cadwallon", "Y Bywgraffiadur: Cadwallon", "CADWALLON (died 633), prince",
    "J. E. Lloyd, Dictionary of Welsh Biography (1959)", "J. E. Lloyd, Y Bywgraffiadur Cymreig (1959)",
    "Son of Cadfan; Edwin’s advance along the coast of north Wales and conquest of Anglesey drove him into exile, "
    "‘probably, as tradition avers, in Ireland, with a faithful body of retainers’; a narrow escape from capture on "
    "Priestholm (Lloyd dates it 631); with Penda he invaded Deira and on 12 October defeated and slew Edwin at "
    "Heathfield, ‘known to Welsh tradition as Meigen’.",
    "Mab Cadfan; gyrrodd ymdaith Edwin ar hyd arfordir y gogledd a’i oresgyniad o Fôn ef i alltudiaeth, i Iwerddon yn ôl "
    "pob tebyg, gyda mintai ffyddlon; dihangodd o drwch blewyn rhag ei ddal ar Ynys Seiriol (631 yn ôl Lloyd); gyda Phenda "
    "ymosododd ar Ddeifr a lladd Edwin yn Heathfield, Meigen yn nhraddodiad Cymru, ar 12 Hydref.",
    url="https://biography.wales/article/s-CADW-APC-0591")

CITES["ysr-bede"] = src(
    "Bede, Ecclesiastical History, II.20", "Beda, Hanes Eglwysig, II.20",
    "Bede’s Ecclesiastical History of England, book II, chapter 20 (translated by A. M. Sellar, 1907)",
    "Bede; Project Gutenberg", "Beda; Project Gutenberg",
    "Caedwalla (Cadwallon), king of the Britons, rose against Edwin, supported by Penda of the Mercians; ‘A great battle "
    "being fought in the plain that is called Haethfelth, Edwin was killed on the 12th of October, in the year of our Lord "
    "633, being then forty-eight years of age.’",
    "Cododd Caedwalla (Cadwallon), brenin y Brythoniaid, yn erbyn Edwin, gyda chefnogaeth Penda o Fersia; mewn brwydr fawr "
    "ar y gwastadedd a elwir Haethfelth lladdwyd Edwin ar 12 Hydref yn y flwyddyn 633, yn wyth a deugain oed.",
    url="https://www.gutenberg.org/ebooks/38326")

CITES["ysr-lloyd2"] = src(
    "Lloyd, History of Wales, vol. 2", "Lloyd, History of Wales, cyf. 2", "A History of Wales, vol. 2",
    "J. E. Lloyd, A History of Wales (1911), vol. 2, pp. 408–410 and 689", "J. E. Lloyd, A History of Wales (1911), cyf. 2, tt. 408–410 a 689",
    "pp. 408–410: in 1098 the fleet of Magnus Barefoot, king of Norway, appeared off Priestholm, and Hugh, Earl of "
    "Shrewsbury, fell on the Anglesey shore pierced through the eye by an arrow; p. 689: Llywelyn befriended the canons of "
    "Priestholm, an ancient clas, and secured them the church and manor of Penmon (charters of 15 October 1221 and 10 "
    "April 1237, confirmed by David in 1229 and 1238).",
    "tt. 408–410: yn 1098 ymddangosodd llynges Magnus Droednoeth, brenin Norwy, oddi ar Ynys Lannog, a syrthiodd Hugh, "
    "Iarll Amwythig, ar draeth Môn â saeth drwy ei lygad; t. 689: bu Llywelyn yn gyfaill i ganoniaid Ynys Lannog, hen glas, "
    "a sicrhaodd iddynt eglwys a maenor Penmon (siarteri 15 Hydref 1221 a 10 Ebrill 1237, a gadarnhawyd gan Ddafydd yn "
    "1229 a 1238).",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["ysr-coflein"] = src(
    "Coflein: Ynys Seiriol", "Coflein: Ynys Seiriol", "Cell of Penmon Priory on Priestholm Island, Puffin Island or Ynys Seiriol, NPRN 527",
    "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
    "Comisiwn Brenhinol Henebion Cymru, Coflein",
    "Puffin Island is a Site of Special Scientific Interest, home to at least ten kinds of seabird, among them puffins, "
    "guillemots, razorbills, kittiwakes and shags; the monastery on Priestholm is thought to be an early medieval "
    "foundation, linked with Penmon Priory, to which the prior of Priestholm moved after 1237; within an oval walled "
    "enclosure about 80 m long stand the remains of a church, notably its twelfth-century central tower with a low "
    "pyramidal stone roof, and of other monastic buildings; digs in 1896 found a small early chancel, perhaps older than "
    "the tower.",
    "Mae Ynys Seiriol yn Safle o Ddiddordeb Gwyddonol Arbennig, cartref o leiaf deg math o aderyn môr, yn eu plith palod, "
    "gwylogod, llursod, gwylanod coesddu a mulfrain gwyrdd; credir bod y fynachlog ar yr ynys yn sefydliad o’r Oesoedd "
    "Canol cynnar, ynghlwm wrth Briordy Penmon, y symudodd prior yr ynys iddo wedi 1237; o fewn lloc hirgrwn â mur tua 80 m "
    "o hyd saif olion eglwys, yn enwedig ei thŵr canol o’r ddeuddegfed ganrif â tho cerrig isel pyramidaidd, ac adeiladau "
    "mynachaidd eraill; cafodd cloddio yn 1896 gangell gynnar fechan, hŷn na’r tŵr efallai.",
    url="https://www.coflein.gov.uk/en/site/527/details")

CITES["ysr-dp-puffin"] = src(
    "North Wales Live, 2018", "North Wales Live, 2018",
    "How Puffin Island’s bird population is fighting back from effects of invasion of shipwreck’s four-legged stowaways 200 years ago",
    "North Wales Live (Daily Post), 11 September 2018", "North Wales Live (Daily Post), 11 Medi 2018",
    "At its peak more than 50,000 puffins lived on the island, until brown rats from a shipwreck of 1816 all but wiped out "
    "the seabirds; in 1998 the Countryside Council for Wales and the RSPB stepped in to clear the rats, gone by 1999, and "
    "since then guillemots, razorbills and, slowly, puffins have increased.",
    "Ar ei anterth roedd dros 50,000 o balod yn byw ar yr ynys, nes i lygod mawr o longddrylliad yn 1816 bron â difa’r "
    "adar môr; yn 1998 camodd Cyngor Cefn Gwlad Cymru a’r RSPB i mewn i glirio’r llygod mawr, a oedd wedi mynd erbyn 1999, "
    "ac ers hynny mae’r gwylogod, y llursod ac, yn araf, y palod wedi cynyddu.",
    url="https://www.dailypost.co.uk/news/north-wales-news/how-puffin-islands-bird-population-15139692")


LONG["ynys-seiriol"] = dict(
    en=[
        "Ynys Seiriol (Puffin Island) lies off Penmon, at the eastern tip of Anglesey, across a deep sound from the shore. "
        "Seiriol, the saint of Penmon, went out to this rock to pray in the sixth century, and a community of holy men lived on "
        "it for a thousand years after him. Tradition makes it the resting place of Maelgwn Gwynedd, Gerald of Wales called it "
        "the island of the saints, and the canons of Llywelyn the Great held Penmon in its name. The tower of its "
        "twelfth-century church still stands in the middle of the island, among the burrows of the "
        "seabirds.[[cite:ysr-mw-site,ysr-lbs-seiriol,ysr-gerald,ysr-hughes]]",
        "|| Names | Ynys Lannog, Ynys Seiriol, Priestholm, Puffin Island[[cite:ysr-hughes,ysr-lbs-seiriol]]",
        "|| Founder | Seiriol, son of Owain Danwyn, in the 6th century[[cite:ysr-dwb-seiriol,ysr-mw-site]]",
        "|| Size | About three-quarters of a mile long and 360 yards wide[[cite:ysr-hughes]]",
        "|| Church tower | First half of the 12th century[[cite:ysr-hughes,ysr-coflein]]",
        "|| Canons | Augustinian; charters of the princes, 1221–1247[[cite:ysr-mw-site,ysr-hughes]]",
        "|| Closed | Between 25 February and 13 June 1537[[cite:ysr-mw-site]]",
        "|| Telegraph | Signal staff 1826; station house 1841[[cite:ysr-lewis,ysr-cadw-telegraph]]",
        "## An Island of Many Names",
        "The island is a limestone rock about three-quarters of a mile long and 360 yards wide at high tide, rising to 193 feet "
        "at its south-west end. There is one safe landing place, a beach in the south-west sheltered by a spit of rock, and "
        "from it a grass path climbs the length of the island past the old tower, along the line the monks "
        "walked.[[cite:ysr-hughes]]",
        "It has carried four names, and each tells part of its story. To the Cymry (the Welsh) it was first Ynys Lannog, the "
        "island of Glannog, and the oldest chronicles call it insula Glannauc. Later it became Ynys Seiriol, after the saint "
        "whose church stood there. The Norsemen who sailed these waters called it Priestholm, the island of the priests, and "
        "last of all, from the birds that crowded its slopes, it became Puffin Island.[[cite:ysr-lbs-seiriol,ysr-hughes,ysr-lewis]] "
        "Gerald of Wales knew yet another name, Ynys Lenach, ‘the ecclesiastical island’.[[cite:ysr-gerald]]",
        "## Seiriol, Son of Owain Danwyn",
        "Seiriol lived from about 500 to about 550. He was the son of Owain Danwyn ab Einion Yrth ap Cunedda "
        "Wledig, and a second cousin of Maelgwn Gwynedd, the great king of his day.[[cite:ysr-dwb-seiriol]] By tradition "
        "his brother Einion Frenin, king of Llŷn, founded a community at Penmon and set Seiriol over it, and Seiriol became "
        "the chief saint of Dindaethwy in Anglesey and of Penmaenmawr across the water. His feast in the earliest calendars "
        "was 1 February.[[cite:ysr-lbs-seiriol,ysr-dwb-seiriol]]",
        "Penmon was his church, but the island was his retreat. He used to withdraw there to pray, and the island took "
        "his name.[[cite:ysr-lbs-seiriol]] Sir John Wynn of Gwydir, writing about 1625, told how Seiriol "
        "also kept a hermitage and chapel on Penmaenmawr, where a ledge is still called Clipyn Seiriol, and how he made a "
        "pavement so that he could walk dry-shod from his church on the island to his chapel on the mountain, and cut a way "
        "through the rock from Dwygyfylchi to Llanfairfechan which became ‘the kinges "
        "highway’.[[cite:ysr-lbs-seiriol,ysr-wcd-seiriol]]",
        "## Seiriol Wyn and Cybi Felyn",
        "Seiriol’s dearest friend was Cybi, the saint of Holyhead at the other end of Anglesey. A tradition still told in "
        "Anglesey says that the two used to meet at midday at the wells of Clorach, in the parish of Llandyfrydog, about "
        "halfway between their churches. Cybi walked east in the morning and west in the afternoon, with the sun always in "
        "his face, and grew brown, while Seiriol walked with his back to the sun and kept his fair skin. So Anglesey has "
        "called them ever since Seiriol Wyn, Seiriol the Fair, and Cybi Felyn, Cybi the "
        "Tawny.[[cite:ysr-lbs-cybi,ysr-dwb-seiriol]] Ffynnon Seiriol at Clorach was still flowing in the early twentieth century, and Matthew Arnold and John "
        "Morris-Jones both wrote sonnets on the two friends.[[cite:ysr-lbs-cybi]]",
        "## The Resting Place of Maelgwn Gwynedd",
        "Maelgwn Gwynedd ruled Gwynedd in the second quarter of the sixth century, a kingdom that took in most of north-west "
        "Wales with Anglesey. He was tall and generous, more powerful than most rulers of his age, and many churches remembered "
        "the privileges he gave them.[[cite:ysr-dwb-maelgwn]] Tradition gives him the founding of both Penmon and Caer Gybi, "
        "the churches of the two friends, and Lewis in 1849 called him ‘the original founder of the ancient "
        "priory’.[[cite:ysr-lbs-seiriol,ysr-lewis]]",
        "The Annales Cambriae record his death under AD 547: ‘Mortalitas magna in qua pausat mailcun rex genedotae’, the "
        "great mortality in which Maelgwn, king of Gwynedd, sleeps. A Welsh line in another copy calls it ‘hir hun wailgun "
        "en llis Ros’, the long sleep of Maelgwn in the court of Rhos.[[cite:ysr-ac,ysr-dwb-maelgwn]] Tradition holds that "
        "the king was carried to the island of his kinsman Seiriol and buried there.[[cite:ysr-lbs-seiriol,ysr-lewis]] The "
        "greatest king of the age of the saints lies, by the memory of Anglesey, among the saints of Ynys Seiriol.",
        "## Cadwallon on Ynys Lannog",
        "The island entered the chronicles again in the next century. When Edwin of Northumbria invaded Gwynedd, Cadwallon "
        "ap Cadfan, king of Gwynedd, held out on the little island, and the Annales Cambriae record under the year AD 629: ‘Obsessio "
        "Catguollaun regis in insula Glannauc’, the siege of King Cadwallon on the island of Glannauc.[[cite:ysr-hughes]] "
        "Cadwallon escaped into exile, and came back with Penda of Mercia to defeat and kill Edwin on 12 October AD 633.[[cite:ysr-dwb-cadwallon,ysr-bede]] The rock off Penmon sheltered the king who "
        "would become the scourge of Northumbria.",
        "## The Long Ships",
        "The sea that protected the island also brought raiders. The Brut records that in AD 968 Macht son of Harald came to "
        "Anglesey and laid waste Penmon, ‘which previously was the fairest spot in all Anglesey’.[[cite:ysr-hughes]] Lewis "
        "gives the Danish ravaging of Penmon and the country round in AD 969.[[cite:ysr-lewis]] More than a century later, in "
        "1098, the fleet of Magnus Barefoot, king of Norway, came into sight off Priestholm, and in the fight on the Anglesey "
        "shore Hugh, Earl of Shrewsbury, fell with an arrow through his eye.[[cite:ysr-lloyd2]]",
        "## Gerald’s Island of the Saints",
        "In 1188 Gerald of Wales crossed Anglesey with Archbishop Baldwin, and he wrote down what he learned of the island. "
        "‘There is a small island, almost adjoining to Anglesey,’ he wrote, ‘which is inhabited by hermits, living by manual "
        "labour, and serving God.’ Whenever discord arose among them, he was told, all their food was eaten and spoiled by "
        "small mice, with which the island abounded, and when the discord ended the mice left them in peace. Gerald added that "
        "even the apostles had disputed among themselves, ‘yet virtue is often made perfect by "
        "infirmity’.[[cite:ysr-gerald]]",
        "Then he gave the island’s name: ‘This island is called in Welsh, Ynys Lenach, or the ecclesiastical island, "
        "because many bodies of saints are deposited there, and no woman is suffered to enter "
        "it.’[[cite:ysr-gerald,ysr-hughes]] Six hundred years after Seiriol, the island was still a place of hermits, a "
        "burial ground of holy men, and a community that lived by the work of its own hands.",
        "## The Canons of the Isle of Glannauc",
        "Under Llywelyn the Great the old community took the rule of St Augustine, at the same time as its twin house of "
        "Penmon on the shore.[[cite:ysr-mw-site,ysr-mw-penmon]] J. E. Lloyd wrote that Llywelyn befriended the canons of "
        "Priestholm, ‘an ancient clas’, and secured them the church and manor of Penmon.[[cite:ysr-lloyd2]] His charter of "
        "1221, given to ‘the Canons of the Isle of Glannauch’, confirmed them in possession of Penmon with all that belonged "
        "to it as far as the township of Trecastell, ‘free for ever from all secular service’.[[cite:ysr-mw-site,ysr-hughes]]",
        "The princes renewed the gift again and again. Llywelyn’s son Dafydd confirmed it in 1229, in a charter ‘done in the "
        "Isle of Glannauc’ itself, and again in 1238. In 1237 Llywelyn, ‘Prince of Aberffraw, Lord of Snowdon’, gave a "
        "charter to the prior and canons ‘serving God and the Blessed Mary therein’. In 1247 his grandsons Llywelyn ap "
        "Gruffudd and Owain ap Gruffudd each confirmed the gifts of their forebears.[[cite:ysr-hughes,ysr-mw-site]] After "
        "1237 the prior moved to Penmon, but the canons kept the island’s name for centuries.[[cite:ysr-coflein]] In the "
        "fourteenth century they were ‘the convent of Prestholm’. On 4 June 1414 Thomas de Trenthin was confirmed as prior "
        "of ‘the Priory of St. Seiriol, of the Order of St. Augustine’, and in 1524 John Godffrey signed as ‘Prior of St. "
        "Seiriol, Prestholme, alias Penmon’.[[cite:ysr-hughes]]",
        "The canons of Seiriol stood close to the princes of Gwynedd. In 1258 the prior of Penmon was one of the four heads "
        "of houses, with the prior of Beddgelert and the abbots of Bardsey and Aberconwy, who witnessed Llywelyn ap "
        "Gruffudd’s charter promising his protection to Maredudd ap Rhys of the south in return for his "
        "homage.[[cite:ysr-mw-penmon]] They shared the fortunes of Gwynedd too. In 1282, in the last war of the princes, the "
        "priory was burned, and afterwards the canons received £46 in compensation.[[cite:ysr-mw-penmon]] By the time of the "
        "king’s Valor Ecclesiasticus, about 1535, its income was just over £40 a year, for the canons of the island had never "
        "been rich in anything but their saints.[[cite:ysr-mw-penmon]] Their island and their mainland house were twins to "
        "the end, and Harold Hughes judged that any deed naming the one took in the other.[[cite:ysr-mw-site,ysr-hughes]]",
        "## The Church on the Island",
        "The church and the monks’ buildings stood inside an oval walled enclosure about 80 to 100 metres across, in the "
        "middle of the island.[[cite:ysr-mw-site,ysr-coflein]] The church had a short nave, a chancel, a south transept and a "
        "small central tower, and a range of buildings ran along the enclosure wall to the north-west. Human bones found "
        "north-east of the church mark its burial ground.[[cite:ysr-mw-site]]",
        "The tower is the only part that still stands to its full height, and it is a remarkable building. Inside it measures "
        "only 8 feet 5 inches by 8 feet 3 inches. Round-headed arches of rough limestone opened east into the sanctuary and "
        "west into the nave. A string-course divides it into two stages, with belfry openings in the upper stage, and it is "
        "capped by a steep roof of stone rubble, built on wooden boards whose marks can still be seen inside. There was no "
        "staircase, and the bells were reached by ladder. Harold Hughes, who studied it closely, dated it to the first half "
        "of the twelfth century.[[cite:ysr-hughes,ysr-coflein]]",
        "From 1896 Hughes and Professor P. J. White of the University College of North Wales dug around the tower, with the "
        "leave of Sir Richard Bulkeley.[[cite:ysr-hughes]] East of the tower they found the first chancel of the church: a "
        "tiny chamber only 5 feet square, of rough stones laid without mortar, which had a sharply pointed roof and a curved "
        "stone ceiling. Hughes compared it with the early stone churches of Ireland. On its floor, laid on the bare rock "
        "with his feet to the east, lay the skeleton of a man of strong build in the later years of middle life. Hughes "
        "judged from the place of the grave that he was ‘no ordinary personage’.[[cite:ysr-hughes]] A larger chancel "
        "replaced the little chamber in the thirteenth century.[[cite:ysr-mw-site]]",
        "## After the Canons",
        "The priory was closed with the smaller religious houses between 25 February and 13 June "
        "1537.[[cite:ysr-mw-site]] The Crown kept the island and leased it until 1564, when Queen Elizabeth sold it to J. "
        "Moore. The officer who drew up the sale wrote on 29 April 1564 that he did not know ‘what nombre of acres the "
        "premisses conteyne … nor of what compase the saide Ilelande is’.[[cite:ysr-hughes]] By 1775 the island was ‘much "
        "frequented in summer, as having great plenty of sea-fowls and rabbits’, and the rubble round the tower holds bones "
        "of rabbit, sheep, chough and puffin, with clay pipes from the reign of Elizabeth "
        "onwards.[[cite:ysr-hughes]]",
        "## The Telegraph Station",
        "In the age of sail the island found a new use. The deep sound between Penmon and the island was the common passage "
        "for ships to and from Beaumaris, and a chain of signal stations was built along the coast of north Wales to pass "
        "messages between Holyhead and Liverpool.[[cite:ysr-lewis,ysr-cadw-telegraph]] "
        "Lewis records that a signal staff was set up on the island in 1826, with Llandudno in sight to the east and "
        "Llaneilian to the west, a link in the telegraph between Liverpool and Holyhead.[[cite:ysr-lewis]] Cadw dates the "
        "first working of the line to 1827.[[cite:ysr-cadw-telegraph]]",
        "The station house that stands at the north-east end of the island was built in 1841. The census of that year found "
        "James Adams, a signalman from Cornwall, living there with his wife and two young children, and his family kept the "
        "station until the 1860s. By 1871 ‘Puffin Island House’ stood empty. In 1887 the old Dock Board observatory became a "
        "biological station for the study of the life of the sea, and it was from "
        "there that Hughes and White dug the church.[[cite:ysr-cadw-telegraph,ysr-hughes]] The station is listed Grade II "
        "as one of the chain that linked the coast from Liverpool to Holyhead.[[cite:ysr-cadw-telegraph]]",
        "## Puffins and Rats",
        "The puffins that gave the island its English name once lived there in vast numbers, more than 50,000 at their peak. "
        "Then brown rats came ashore from a shipwreck in 1816 and all but wiped out the seabirds. In 1998 the Countryside "
        "Council for Wales and the RSPB set out to clear the rats, and by 1999 they were gone. Since then guillemots, "
        "razorbills and, slowly, puffins have returned.[[cite:ysr-dp-puffin]] Today the island is a Site of Special "
        "Scientific Interest, home to at least ten kinds of seabird, among them puffins, guillemots, razorbills, kittiwakes "
        "and shags.[[cite:ysr-coflein]]",
        "## Seen from Penmon",
        "The island is privately owned and has no public landing, but it is in full view from Penmon Point, beyond the "
        "priory church, the well and the cross of Seiriol’s mainland house.[[cite:ysr-mw-site,ysr-lewis]] From there the "
        "square tower can be seen on the skyline, as Lewis noted it in 1849, a landmark at the northern entrance to the "
        "Menai.[[cite:ysr-lewis]]",
        "Few islands of Wales hold so much in so small a space. Seiriol prayed here, and the memory of Anglesey keeps his "
        "friendship with Cybi in the names of the two saints. Maelgwn Gwynedd, by tradition, sleeps here, Cadwallon held out "
        "here against Edwin, and Gerald found its hermits still at their work. Llywelyn the Great and his heirs gave Penmon "
        "to its canons, whose twelfth-century tower still stands over the graves of the saints. The signalmen and the "
        "scientists came after them, and the puffins are coming back to Ynys Seiriol.",
        "-> place-penmon.html | Penmon, Seiriol’s church on the shore",
        "-> person-seiriol.html | Seiriol, saint of Penmon",
        "-> person-cybi.html | Cybi, Seiriol’s friend at Holyhead",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, buried on the island by tradition",
        "-> event-maelgwn-and-the-yellow-plague.html | Maelgwn and the great mortality of AD 547",
        "-> person-einion-frenin.html | Einion Frenin, who set Seiriol over Penmon",
        "-> person-cadwallon.html | Cadwallon ap Cadfan, besieged on the island",
        "-> person-gerallt-gymro.html | Gerald of Wales, who wrote of its hermits",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, patron of the canons",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, who confirmed their charters",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, who confirmed them in 1247",
        "-> place-caergybi.html | Caer Gybi, Cybi’s fort",
        "-> town-penmaenmawr.html | Penmaenmawr, where Seiriol had his chapel",
        "-> town-beaumaris.html | Beaumaris, across the bay",
        "-> place-beddgelert-priory.html | Beddgelert Priory, another clas of Gwynedd",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Mae Ynys Seiriol oddi ar Benmon, ym mhen dwyreiniol Môn, dros swnt dwfn o’r lan. Aeth Seiriol, sant Penmon, allan i’r "
        "graig hon i weddïo yn y chweched ganrif, a bu cymuned o wŷr sanctaidd yn byw arni am fil o flynyddoedd ar ei ôl. Mae "
        "traddodiad yn ei gwneud yn orweddfan Maelgwn Gwynedd, galwodd Gerallt Gymro hi’n ynys y saint, a daliodd canoniaid "
        "Llywelyn Fawr Benmon yn ei henw. Mae tŵr ei heglwys o’r ddeuddegfed ganrif yn dal i sefyll yng nghanol yr ynys, ymhlith "
        "tyllau’r adar môr.[[cite:ysr-mw-site,ysr-lbs-seiriol,ysr-gerald,ysr-hughes]]",
        "|| Enwau | Ynys Lannog, Ynys Seiriol, Priestholm, Puffin Island[[cite:ysr-hughes,ysr-lbs-seiriol]]",
        "|| Sylfaenydd | Seiriol fab Owain Danwyn, yn y 6ed ganrif[[cite:ysr-dwb-seiriol,ysr-mw-site]]",
        "|| Maint | Tua thri chwarter milltir o hyd a 360 llath o led[[cite:ysr-hughes]]",
        "|| Tŵr yr eglwys | Hanner cyntaf y 12fed ganrif[[cite:ysr-hughes,ysr-coflein]]",
        "|| Canoniaid | Awstinaidd; siarteri’r tywysogion, 1221–1247[[cite:ysr-mw-site,ysr-hughes]]",
        "|| Cau | Rhwng 25 Chwefror a 13 Mehefin 1537[[cite:ysr-mw-site]]",
        "|| Telegraff | Polyn signal 1826; tŷ’r orsaf 1841[[cite:ysr-lewis,ysr-cadw-telegraph]]",
        "## Ynys y Llawer Enw",
        "Craig galchfaen yw’r ynys, tua thri chwarter milltir o hyd a 360 llath o led ar benllanw, yn codi i 193 troedfedd yn ei "
        "phen de-orllewinol. Un man glanio diogel sydd, traeth yn y de-orllewin a gysgodir gan fraich o graig, ac oddi yno "
        "mae llwybr glas yn dringo ar hyd yr ynys heibio i’r hen dŵr, ar y llwybr a gerddai’r mynaich.[[cite:ysr-hughes]]",
        "Bu iddi bedwar enw, ac mae pob un yn adrodd rhan o’i hanes. I’r Cymry Ynys Lannog oedd hi gyntaf, ynys Glannog, ac mae’r "
        "croniclau hynaf yn ei galw’n insula Glannauc. Wedyn daeth yn Ynys Seiriol, ar ôl y sant y safai ei eglwys yno. Galwodd "
        "y Llychlynwyr a hwyliai’r moroedd hyn hi’n Priestholm, ynys yr offeiriaid, ac yn olaf oll, o’r adar a lenwai ei "
        "llethrau, daeth yn Puffin Island yn Saesneg.[[cite:ysr-lbs-seiriol,ysr-hughes,ysr-lewis]] Gwyddai Gerallt Gymro am "
        "enw arall eto, Ynys Lenach, ‘yr ynys eglwysig’.[[cite:ysr-gerald]]",
        "## Seiriol fab Owain Danwyn",
        "Bu Seiriol fyw o tua 500 hyd tua 550. Roedd yn fab i Owain Danwyn ab Einion Yrth ap Cunedda Wledig, ac yn "
        "gyfyrder i Faelgwn Gwynedd, brenin mawr ei oes.[[cite:ysr-dwb-seiriol]] Yn ôl traddodiad sefydlodd ei frawd Einion "
        "Frenin, brenin Llŷn, gymuned ym Mhenmon a gosod Seiriol yn ben arni, a daeth Seiriol yn brif sant Dindaethwy ym Môn a "
        "Phenmaen-mawr dros y dŵr. Ei ŵyl yn y calendrau cynharaf oedd 1 Chwefror.[[cite:ysr-lbs-seiriol,ysr-dwb-seiriol]]",
        "Penmon oedd ei eglwys, ond yr ynys oedd ei encilfa. Arferai fynd yno i weddïo, a chymerodd yr ynys ei "
        "enw.[[cite:ysr-lbs-seiriol]] Adroddodd Syr John Wynn o Wydir, tua 1625, fod gan Seiriol hefyd feudwyfa a chapel "
        "ar Benmaen-mawr, lle gelwir silff yn Glipyn Seiriol o hyd, iddo wneud palmant er mwyn cerdded yn sych o’i eglwys ar yr "
        "ynys i’w gapel ar y mynydd, ac iddo dorri ffordd drwy’r graig o Ddwygyfylchi i Lanfairfechan a ddaeth yn ‘the kinges "
        "highway’.[[cite:ysr-lbs-seiriol,ysr-wcd-seiriol]]",
        "## Seiriol Wyn a Chybi Felyn",
        "Cyfaill pennaf Seiriol oedd Cybi, sant Caergybi ym mhen arall Môn. Dywed traddodiad sy’n fyw ym Môn o hyd y byddai’r "
        "ddau’n cyfarfod ganol dydd wrth ffynhonnau Clorach, ym mhlwyf Llandyfrydog, tua hanner ffordd rhwng eu heglwysi. "
        "Cerddai Cybi tua’r dwyrain yn y bore a thua’r gorllewin yn y prynhawn, â’r haul bob amser yn ei wyneb, a melynodd ei "
        "groen, tra cerddai Seiriol â’i gefn at yr haul a chadw ei wedd olau. Felly y’u galwodd Môn byth wedyn yn Seiriol Wyn "
        "a Chybi Felyn.[[cite:ysr-lbs-cybi,ysr-dwb-seiriol]] Roedd Ffynnon Seiriol yng Nghlorach yn dal i lifo ar ddechrau’r ugeinfed ganrif, ac ysgrifennodd "
        "Matthew Arnold a John Morris-Jones ill dau sonedau i’r ddau gyfaill.[[cite:ysr-lbs-cybi]]",
        "## Gorweddfan Maelgwn Gwynedd",
        "Teyrnasodd Maelgwn Gwynedd ar Wynedd yn ail chwarter y chweched ganrif, teyrnas a gynhwysai’r rhan fwyaf o "
        "ogledd-orllewin Cymru gyda Môn. Roedd yn dal ac yn hael, yn rhagori ar y rhan fwyaf o reolwyr ei oes mewn grym, a chofiai llawer o eglwysi y "
        "breintiau a roddodd iddynt.[[cite:ysr-dwb-maelgwn]] Mae traddodiad yn priodoli iddo sefydlu Penmon a Chaer Gybi, "
        "eglwysi’r ddau gyfaill, a galwodd Lewis ef yn 1849 yn sylfaenydd gwreiddiol yr hen briordy.[[cite:ysr-lbs-seiriol,ysr-lewis]]",
        "Mae’r Annales Cambriae yn cofnodi ei farw dan 547 OC: ‘Mortalitas magna in qua pausat mailcun rex genedotae’, y "
        "farwolaeth fawr y mae Maelgwn, brenin Gwynedd, yn huno ynddi. Mae llinell Gymraeg mewn copi arall yn ei galw’n ‘hir "
        "hun wailgun en llis Ros’, hir hun Maelgwn yn llys Rhos.[[cite:ysr-ac,ysr-dwb-maelgwn]] Yn ôl traddodiad cludwyd y "
        "brenin i ynys ei gâr Seiriol a’i gladdu yno.[[cite:ysr-lbs-seiriol,ysr-lewis]] Mae brenin mwyaf oes y saint yn "
        "gorwedd, yng nghof Môn, ymhlith saint Ynys Seiriol.",
        "## Cadwallon ar Ynys Lannog",
        "Daeth yr ynys i’r croniclau eto yn y ganrif nesaf. Pan oresgynnodd Edwin o Northumbria Wynedd, daliodd Cadwallon ap "
        "Cadfan, brenin Gwynedd, ei dir ar yr ynys fach, ac mae’r Annales Cambriae yn cofnodi dan 629 OC: ‘Obsessio "
        "Catguollaun regis in insula Glannauc’, gwarchae’r Brenin Cadwallon ar ynys Glannauc.[[cite:ysr-hughes]] Dihangodd "
        "Cadwallon i alltudiaeth, a dod yn ôl gyda Phenda o Mersia i drechu a lladd Edwin ar 12 Hydref 633 OC.[[cite:ysr-dwb-cadwallon,ysr-bede]] Cysgododd y graig oddi ar Benmon y brenin a fyddai’n ffrewyll "
        "Northumbria.",
        "## Y Llongau Hir",
        "Daeth y môr a warchodai’r ynys â lladron hefyd. Mae’r Brut yn cofnodi i Macht ab Harallt ddod i Fôn yn 968 OC a "
        "diffeithio Penmon, ‘lle y doedd deccaf cyn no hynny yn holl ynys Fôn’.[[cite:ysr-hughes]] Rhydd Lewis ddiffeithio "
        "Penmon a’r wlad o gwmpas gan y Daniaid yn 969 OC.[[cite:ysr-lewis]] Dros ganrif yn ddiweddarach, yn 1098, daeth "
        "llynges Magnus Droednoeth, brenin Norwy, i’r golwg oddi ar Ynys Lannog, ac yn yr ymladd ar draeth Môn syrthiodd Hugh, "
        "Iarll Amwythig, â saeth drwy ei lygad.[[cite:ysr-lloyd2]]",
        "## Ynys y Saint yn ôl Gerallt",
        "Yn 1188 croesodd Gerallt Gymro Fôn gyda’r Archesgob Baldwin, ac ysgrifennodd yr hyn a glywodd am yr ynys. ‘Mae ynys "
        "fechan, bron yn cyffwrdd â Môn,’ meddai, ‘lle mae meudwyaid yn byw, yn byw ar lafur eu dwylo ac yn gwasanaethu Duw.’ "
        "Pryd bynnag y codai anghydfod yn eu plith, dywedwyd wrtho, câi eu holl fwyd ei fwyta a’i ddifetha gan lygod bychain, y "
        "byddai’r ynys yn llawn ohonynt, a phan ddeuai’r anghydfod i ben gadawai’r llygod lonydd iddynt. Ychwanegodd Gerallt "
        "fod hyd yn oed yr apostolion wedi dadlau â’i gilydd, ac eto mai mewn gwendid y perffeithir rhinwedd "
        "yn aml.[[cite:ysr-gerald]]",
        "Yna rhoddodd enw’r ynys: ‘Gelwir yr ynys hon yn Gymraeg yn Ynys Lenach, neu’r ynys eglwysig, am fod cyrff llawer o "
        "saint wedi’u rhoi i orwedd yno, ac ni oddefir i’r un wraig fynd iddi.’[[cite:ysr-gerald,ysr-hughes]] Chwe chan "
        "mlynedd wedi Seiriol, roedd yr ynys yn dal yn gartref meudwyaid, yn gladdfa gwŷr sanctaidd, ac yn gymuned a fyw ar "
        "waith ei dwylo ei hun.",
        "## Canoniaid Ynys Glannauc",
        "Dan Lywelyn Fawr derbyniodd yr hen gymuned reol Awstin Sant, yr un pryd â’i thŷ gefell ym Mhenmon ar y "
        "lan.[[cite:ysr-mw-site,ysr-mw-penmon]] Ysgrifennodd J. E. Lloyd i Lywelyn fod yn gyfaill i ganoniaid Ynys Lannog, "
        "‘hen glas’, a sicrhau iddynt eglwys a maenor Penmon.[[cite:ysr-lloyd2]] Cadarnhaodd ei siarter yn 1221, a roddwyd i "
        "‘Ganoniaid Ynys Glannauch’, Benmon iddynt gyda phopeth a berthynai iddo hyd drefgordd Trecastell, ‘yn rhydd am byth o "
        "bob gwasanaeth bydol’.[[cite:ysr-mw-site,ysr-hughes]]",
        "Adnewyddodd y tywysogion y rhodd dro ar ôl tro. Cadarnhaodd Dafydd fab Llywelyn hi yn 1229, mewn siarter ‘a wnaed yn "
        "Ynys Glannauc’ ei hun, ac eto yn 1238. Yn 1237 rhoddodd Llywelyn, ‘Tywysog Aberffraw, Arglwydd Eryri’, siarter i’r "
        "prior a’r canoniaid ‘sy’n gwasanaethu Duw a’r Fendigaid Fair yno’. Yn 1247 cadarnhaodd ei wyrion, Llywelyn ap Gruffudd "
        "ac Owain ap Gruffudd, bob un roddion eu hynafiaid.[[cite:ysr-hughes,ysr-mw-site]] Wedi 1237 symudodd y prior i Benmon, "
        "ond cadwodd y canoniaid enw’r ynys am ganrifoedd.[[cite:ysr-coflein]] Yn y bedwaredd ganrif ar ddeg ‘cwfaint "
        "Prestholm’ oeddent. Ar 4 Mehefin 1414 cadarnhawyd Thomas de Trenthin yn brior ‘Priordy Sant Seiriol, o Urdd Sant "
        "Awstin’, ac yn 1524 llofnododd John Godffrey fel ‘Prior Sant Seiriol, Prestholme, alias Penmon’.[[cite:ysr-hughes]]",
        "Safai canoniaid Seiriol yn agos at dywysogion Gwynedd. Yn 1258 roedd prior Penmon yn un o bedwar pen tŷ crefyddol, "
        "gyda phrior Beddgelert ac abadau Enlli ac Aberconwy, a dystiodd i siarter Llywelyn ap Gruffudd yn addo ei nawdd i "
        "Faredudd ap Rhys o’r de yn gyfnewid am ei wrogaeth.[[cite:ysr-mw-penmon]] Rhannent ffawd Gwynedd hefyd. Yn 1282, "
        "yn rhyfel olaf y tywysogion, llosgwyd y priordy, a chafodd y canoniaid £46 o iawndal wedyn.[[cite:ysr-mw-penmon]] "
        "Erbyn Valor Ecclesiasticus y brenin, tua 1535, roedd ei incwm ychydig dros £40 y flwyddyn, oherwydd ni bu canoniaid "
        "yr ynys erioed yn gyfoethog ond yn eu saint.[[cite:ysr-mw-penmon]] Bu’r ynys a’r tŷ ar y tir mawr yn efeilliaid hyd y "
        "diwedd, a barnai Harold Hughes fod pob gweithred a enwai’r naill yn cynnwys y llall.[[cite:ysr-mw-site,ysr-hughes]]",
        "## Yr Eglwys ar yr Ynys",
        "Safai’r eglwys ac adeiladau’r mynaich o fewn lloc hirgrwn â mur, tua 80 i 100 metr ar ei draws, yng nghanol yr "
        "ynys.[[cite:ysr-mw-site,ysr-coflein]] Roedd gan yr eglwys gorff byr, cangell, transept deheuol a thŵr canol bach, a "
        "rhedai rhes o adeiladau ar hyd mur y lloc i’r gogledd-orllewin. Mae esgyrn dynol a gafwyd i’r gogledd-ddwyrain o’r "
        "eglwys yn nodi ei mynwent.[[cite:ysr-mw-site]]",
        "Y tŵr yw’r unig ran sy’n dal i sefyll i’w llawn uchder, ac mae’n adeilad hynod. Y tu mewn nid yw ond 8 troedfedd 5 "
        "modfedd wrth 8 troedfedd 3 modfedd. Agorai bwâu crwn o galchfaen garw i’r dwyrain i’r cysegr ac i’r gorllewin i "
        "gorff yr eglwys. Mae llinyn-gwrs yn ei rannu’n ddau lawr, â ffenestri clychau yn y llawr uchaf, ac mae to serth o "
        "rwbel carreg ar ei ben, a godwyd ar estyll pren y gellir gweld eu hôl y tu mewn o hyd. Nid oedd grisiau, a chyrhaeddid "
        "y clychau ag ysgol. Dyddiodd Harold Hughes, a’i hastudiodd yn fanwl, ef i hanner cyntaf y ddeuddegfed "
        "ganrif.[[cite:ysr-hughes,ysr-coflein]]",
        "O 1896 bu Hughes a’r Athro P. J. White o Goleg Prifysgol Gogledd Cymru yn cloddio o gwmpas y tŵr, gyda chaniatâd Syr "
        "Richard Bulkeley.[[cite:ysr-hughes]] I’r dwyrain o’r tŵr cawsant gangell gyntaf yr eglwys: siambr fach, dim ond 5 "
        "troedfedd sgwâr, o gerrig garw heb forter, a fu â tho pigfain a nenfwd carreg crwm. Cymharodd Hughes hi ag eglwysi "
        "carreg cynnar Iwerddon. Ar ei llawr, ar y graig noeth â’i draed tua’r dwyrain, gorweddai sgerbwd gŵr cryf yn "
        "mlynyddoedd olaf canol oed. Barnodd Hughes o le’r bedd nad person cyffredin mohono.[[cite:ysr-hughes]] Daeth "
        "cangell fwy yn lle’r siambr fach yn y drydedd ganrif ar ddeg.[[cite:ysr-mw-site]]",
        "## Wedi’r Canoniaid",
        "Caewyd y priordy gyda’r tai crefyddol llai rhwng 25 Chwefror a 13 Mehefin 1537.[[cite:ysr-mw-site]] Cadwodd y Goron "
        "yr ynys a’i gosod ar brydles hyd 1564, pan werthodd y Frenhines Elisabeth hi i J. Moore. Ysgrifennodd y swyddog a "
        "baratôdd y gwerthiant ar 29 Ebrill 1564 nad oedd yn gwybod sawl erw oedd yn yr eiddo na pha mor fawr oedd yr "
        "ynys.[[cite:ysr-hughes]] Erbyn 1775 roedd llawer yn mynd i’r ynys yn yr haf am fod yno ddigon o adar môr a "
        "chwningod, ac mae’r rwbel o gwmpas y tŵr yn cadw esgyrn cwningen, dafad, brân goesgoch a phâl, gyda phibellau clai o "
        "oes Elisabeth ymlaen.[[cite:ysr-hughes]]",
        "## Yr Orsaf Delegraff",
        "Yn oes y llongau hwyliau cafodd yr ynys waith newydd. Y swnt dwfn rhwng Penmon a’r ynys oedd llwybr arferol y llongau i "
        "Fiwmares ac oddi yno, a chodwyd cadwyn o orsafoedd signal ar hyd arfordir gogledd Cymru i gludo negeseuon rhwng "
        "Caergybi a Lerpwl.[[cite:ysr-lewis,ysr-cadw-telegraph]] Cofnoda Lewis i "
        "bolyn signal gael ei godi ar yr ynys yn 1826, â Llandudno yn y golwg i’r dwyrain a Llaneilian i’r gorllewin, yn ddolen "
        "yn y telegraff rhwng Lerpwl a Chaergybi.[[cite:ysr-lewis]] Dyddia Cadw waith cyntaf y lein i 1827.[[cite:ysr-cadw-telegraph]]",
        "Codwyd tŷ’r orsaf sy’n sefyll ym mhen gogledd-ddwyreiniol yr ynys yn 1841. Cafodd cyfrifiad y flwyddyn honno James "
        "Adams, signalwr o Gernyw, yn byw yno gyda’i wraig a dau o blant bach, a chadwodd ei deulu’r orsaf hyd yr 1860au. Erbyn "
        "1871 roedd ‘Puffin Island House’ yn wag. Yn 1887 trodd hen arsyllfa’r Bwrdd Dociau yn orsaf fioleg i astudio "
        "bywyd y môr, ac oddi yno y cloddiodd Hughes a White yr "
        "eglwys.[[cite:ysr-cadw-telegraph,ysr-hughes]] Mae’r orsaf wedi’i rhestru’n Radd II yn un o’r gadwyn a gysylltai’r "
        "arfordir o Lerpwl i Gaergybi.[[cite:ysr-cadw-telegraph]]",
        "## Palod a Llygod Mawr",
        "Bu’r palod a roddodd i’r ynys ei henw Saesneg yn byw yno’n heidiau mawr, dros 50,000 ar eu hanterth. Yna daeth llygod "
        "mawr i’r lan o longddrylliad yn 1816 a bron â difa’r adar môr. Yn 1998 aeth Cyngor Cefn Gwlad Cymru a’r RSPB ati i "
        "glirio’r llygod mawr, ac erbyn 1999 roeddent wedi mynd. Ers hynny mae’r gwylogod, y llursod ac, yn araf, y palod wedi "
        "dychwelyd.[[cite:ysr-dp-puffin]] Heddiw mae’r ynys yn Safle o Ddiddordeb Gwyddonol Arbennig, yn gartref i o leiaf deg "
        "math o aderyn môr, yn eu plith palod, gwylogod, llursod, gwylanod coesddu a mulfrain gwyrdd.[[cite:ysr-coflein]]",
        "## O Benmon",
        "Mae’r ynys mewn dwylo preifat ac nid oes glanfa gyhoeddus, ond mae i’w gweld yn llawn o Drwyn Penmon, y tu hwnt i eglwys y "
        "priordy, ffynnon a chroes tŷ Seiriol ar y tir mawr.[[cite:ysr-mw-site,ysr-lewis]] Oddi yno gellir gweld y tŵr sgwâr "
        "ar y gorwel, fel y nododd Lewis ef yn 1849, yn nod tir wrth fynedfa ogleddol y Fenai.[[cite:ysr-lewis]]",
        "Ychydig o ynysoedd Cymru sy’n dal cymaint mewn lle mor fach. Bu Seiriol yn gweddïo yma, ac mae cof Môn yn cadw ei "
        "gyfeillgarwch â Chybi yn enwau’r ddau sant. Mae Maelgwn Gwynedd, yn ôl traddodiad, yn huno yma, daliodd Cadwallon ei "
        "dir yma yn erbyn Edwin, a chafodd Gerallt ei meudwyaid yn dal wrth eu gwaith. Rhoddodd Llywelyn Fawr a’i etifeddion "
        "Benmon i’w chanoniaid, ac mae eu tŵr o’r ddeuddegfed ganrif yn dal i sefyll uwch beddau’r saint. Daeth y signalwyr a’r "
        "gwyddonwyr ar eu hôl, ac mae’r palod yn dychwelyd i Ynys Seiriol.",
        "-> place-penmon.html | Penmon, eglwys Seiriol ar y lan",
        "-> person-seiriol.html | Seiriol, sant Penmon",
        "-> person-cybi.html | Cybi, cyfaill Seiriol yng Nghaergybi",
        "-> person-maelgwn-gwynedd.html | Maelgwn Gwynedd, a gladdwyd ar yr ynys yn ôl traddodiad",
        "-> event-maelgwn-and-the-yellow-plague.html | Maelgwn a marwolaeth fawr 547 OC",
        "-> person-einion-frenin.html | Einion Frenin, a osododd Seiriol yn ben ar Benmon",
        "-> person-cadwallon.html | Cadwallon ap Cadfan, y gwarchaewyd arno ar yr ynys",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a ysgrifennodd am ei meudwyaid",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, noddwr y canoniaid",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, a gadarnhaodd eu siarteri",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, a’u cadarnhaodd yn 1247",
        "-> place-caergybi.html | Caergybi, caer Cybi",
        "-> town-penmaenmawr.html | Penmaen-mawr, lle’r oedd capel Seiriol",
        "-> town-beaumaris.html | Biwmares, dros y bae",
        "-> place-beddgelert-priory.html | Priordy Beddgelert, clas arall yng Ngwynedd",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
