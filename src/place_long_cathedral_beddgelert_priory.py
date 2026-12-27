"""Beddgelert Priory: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the cathedrals,
abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "beddgelert-priory" (a new place,
its line in src/places2.py). The village has its own page, town-beddgelert.html, and the hound its own,
legend-gelert.html; this page tells the house of canons and the church of St Mary.

New sources, prefix bdg- (read 25 Dec 2026): Monastic Wales, site 42 (Beddgelert) with its event records 193, 194,
196, 406, 407, 409, 410, 411, 700, 701, 725, 727, 730, 731, 732 and 784, and its article 18 on the remnants of the
priory; Cadw's listed-building report 3689 (the parish church of St Mary); Samuel Lewis, A Topographical Dictionary of
Wales (1849), ‘Bethgelart’, on British History Online. Earlier keys copied under bdg- names, as the lead asked:
g44-cadw-gelert -> bdg-cadw-grave, g44-lbs-celert -> bdg-lbs-celert, g25-hpn-bekelert -> bdg-hpn,
lg3-wcd-celert -> bdg-wcd-celert, t1222m7-dwb-rhysgoch -> bdg-dwb-rhysgoch.
Middle way: Gerald of Wales's house of clerics ‘at the foot of the mountain of Eryri’ (Speculum Ecclesiae, about 1220)
is Beddgelert, as Monastic Wales and Cadw both take it; his hermits of Ynys Lannog are on place-ynys-seiriol.html.
The Dissolution follows Monastic Wales (custody May 1535, dissolved January 1536, then Chertsey and Bisham); Lewis's
revenue of £69 3s 8d is not used, Monastic Wales's Valor figure of £70 3s 8d is. The fire of 1283 is told as Monastic
Wales tells it (during Edward I's campaign; Bishop Anian called it accidental); Cadw adds that the church itself was
probably unharmed. The forged charter of 1350 and the visitation remarks of about 1400 are left out (nothing negative
about the figures of Welsh history); the hound story is told as Beddgelert tells it, beside the saint Celert of the
older name, as legend-gelert.html does."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"

CITES["bdg-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Beddgelert (Priory), also known as Bethkelert, Bekelert, ‘the priory of the Valley St Mary of Snowdon’",
    _MW_BY[0], _MW_BY[1],
    "Augustinian Canons, medieval diocese of Bangor, lordship of Gwynedd, dedicated to Mary; founded by or in association "
    "with the princes of Gwynedd on an early medieval religious site; became Augustinian before 1240, probably between 1210 "
    "and 1230, under the patronage of Llywelyn ab Iorwerth; recruitment and patronage drawn mainly from the locality; the "
    "foundation documents were destroyed in a fire of 1283; before 1240 Llywelyn the Great gave the land of Cynddelw Llwyd "
    "of Pennant; 1246–1255 Owain ap Gruffudd gave land in Anglesey; 1258 the prior witnessed, with the prior of Penmon and "
    "the abbots of Bardsey and Aberconwy, Llywelyn ap Gruffudd’s charter pledging protection to Maredudd ap Rhys; 1379 the "
    "prior to pay 10s on estates in the diocese of Bangor assessed at £20 a year, and the two canons, John Lloyt and Eignon "
    "ap Meur’, 4d each; 1399 Boniface IX granted an indulgence for the repair of the priory buildings; 1509 and 1510 the "
    "prior fined 10s and 11s for not attending the Augustinian general chapter, with the priors of Penmon and St Tudwal’s "
    "and the abbot of Bardsey; the people of the site include Dafydd ap Llywelyn and Llywelyn ap Gruffudd as benefactors; "
    "the bibliography lists C. Stevens, ‘Cywydd i ofyn march i Ddafydd Conwy, prior of Beddgelert’ (1976); public access to "
    "the parish church of St Mary, owned by the Representative Body of the Church in Wales.",
    "Canoniaid Awstinaidd, esgobaeth ganoloesol Bangor, arglwyddiaeth Gwynedd, wedi’i gysegru i Fair; sefydlwyd gan "
    "dywysogion Gwynedd neu gyda hwy ar safle crefyddol o’r Oesoedd Canol cynnar; daeth yn Awstinaidd cyn 1240, rhwng 1210 "
    "a 1230 yn ôl pob tebyg, dan nawdd Llywelyn ab Iorwerth; deuai’r canoniaid a’r noddwyr o’r fro gan mwyaf; dinistriwyd y "
    "dogfennau sefydlu mewn tân yn 1283; cyn 1240 rhoddodd Llywelyn Fawr dir Cynddelw Llwyd o Bennant; 1246–1255 rhoddodd "
    "Owain ap Gruffudd dir ym Môn; 1258 tystiodd y prior, gyda phrior Penmon ac abadau Enlli ac Aberconwy, i siarter "
    "Llywelyn ap Gruffudd yn addo nawdd i Faredudd ap Rhys; 1379 y prior i dalu 10s ar ystadau yn esgobaeth Bangor a "
    "brisiwyd yn £20 y flwyddyn, a’r ddau ganon, John Lloyt ac Eignon ap Meur’, 4c yr un; 1399 rhoddodd Boniffas IX "
    "faddeuant at drwsio adeiladau’r priordy; 1509 a 1510 dirwywyd y prior 10s ac 11s am beidio â mynd i gabidwl "
    "cyffredinol yr Awstiniaid, gyda phriorion Penmon ac Ynys Tudwal ac abad Enlli; ymhlith pobl y safle mae Dafydd ap "
    "Llywelyn a Llywelyn ap Gruffudd yn gymwynaswyr; mae’r llyfryddiaeth yn rhestru C. Stevens, ‘Cywydd i ofyn march i "
    "Ddafydd Conwy, prior of Beddgelert’ (1976); gall y cyhoedd fynd i eglwys blwyf y Santes Fair, eiddo Corff "
    "Cynrychiolwyr yr Eglwys yng Nghymru.",
    url=_MW + "site/42")

CITES["bdg-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu", "Event detail for site: Beddgelert, c. 1200: Foundation",
    _MW_BY[0], _MW_BY[1],
    "Founded by or in association with the princes of Gwynedd on an early medieval religious site, probably 1210x30, "
    "perhaps by Llywelyn ap Iorwerth, to replace an earlier religious community that had occupied the site since the "
    "sixth century; the arrival of the Cistercians at Aberconwy may have prompted these men to accept the Augustinian rule; "
    "the new community took on the landed resources of the older house. Gerald of Wales, Speculum Ecclesiae, about 1220: ‘In "
    "Gwynedd … there was a religious house of clerics at the foot of the mountain of Eryri, commonly called the Mountain of "
    "Snows … Here there were clerics devoted to the service of God and living in a holy manner and in common, after the "
    "example of the Apostles. They were not bound to any order of monks or canons but were celibates or culdees, who served "
    "God and were given to abstinence, continence and renowned for their charity and hospitality.’",
    "Sefydlwyd gan dywysogion Gwynedd neu gyda hwy ar safle crefyddol o’r Oesoedd Canol cynnar, rhwng 1210 a 1230 yn ôl pob "
    "tebyg, gan Lywelyn ab Iorwerth efallai, yn lle cymuned grefyddol a fu ar y safle er y chweched ganrif; efallai mai "
    "dyfodiad y Sistersiaid i Aberconwy a barodd i’r gwŷr hyn dderbyn rheol Awstin; cymerodd y gymuned newydd diroedd yr hen "
    "dŷ. Gerallt Gymro, Speculum Ecclesiae, tua 1220: ‘Yng Ngwynedd … roedd tŷ crefyddol o glerigwyr wrth droed mynydd "
    "Eryri, a elwir yn gyffredin Mynydd yr Eira … Yma roedd clerigwyr wedi’u cyflwyno i wasanaeth Duw, yn byw yn sanctaidd "
    "ac yn gyffredin, ar esiampl yr Apostolion. Nid oeddent yn rhwym wrth unrhyw urdd o fynaich na chanoniaid, ond roeddent "
    "yn ddibriod neu’n culdees, yn gwasanaethu Duw, yn ymroi i ymatal a diweirdeb, ac yn enwog am eu cariad a’u "
    "lletygarwch.’",
    url=_MW + "event/193")

CITES["bdg-mw-1269"] = src(
    "Monastic Wales: exchange of 1269", "Monastic Wales: cyfnewid 1269", "Event detail for site: Beddgelert, 11 March 1269: Exchange of lands; with the events of 1281 and 1289",
    _MW_BY[0], _MW_BY[1],
    "At Caernarfon on 11 March 1269 Llywelyn ap Gruffudd, lately recognised as prince of Wales by the English Crown, made "
    "an exchange with the prior and convent, who with the consent of Bishop Anian of Bangor quitclaimed ‘all the land of the "
    "church of Dolwyddelan beyond the ditch of the meadow adjacent to the said township’ and other lands, in return for ‘all "
    "the land, cultivated and uncultivated, with meadows, woods and pastures [within the bounds of] the old bridge over the "
    "Ferlas to the hill called Yr Wylfa, and thence to the summit of the mountain Moel Ehedog…’, lands nearer the priory "
    "(event 410). In December 1281 a covenant was made at the priory on Llywelyn ap Gruffudd’s behalf, about £100 owed to him "
    "by Gruffudd ab Edyn (event 784). Lands in Pennant Gwernogan had been granted by Dafydd ap Llywelyn (died 1246) (event 731).",
    "Yng Nghaernarfon ar 11 Mawrth 1269 gwnaeth Llywelyn ap Gruffudd, a gydnabuwyd yn ddiweddar yn dywysog Cymru gan Goron "
    "Lloegr, gyfnewid â’r prior a’r gymuned, a ildiodd, gyda chaniatâd yr Esgob Anian o Fangor, ‘holl dir eglwys "
    "Dolwyddelan y tu hwnt i ffos y ddôl wrth y drefgordd honno’ a thiroedd eraill, yn gyfnewid am ‘yr holl dir, wedi’i "
    "drin a heb ei drin, â dolydd, coedydd a phorfeydd [o fewn terfynau] yr hen bont dros y Ferlas hyd y bryn a elwir yr "
    "Wylfa, ac oddi yno i gopa mynydd Moel Ehedog…’, tiroedd yn nes at y priordy (digwyddiad 410). Ym mis Rhagfyr 1281 "
    "gwnaed cyfamod yn y priordy ar ran Llywelyn ap Gruffudd, am £100 oedd yn ddyledus iddo gan Ruffudd ab Edyn (digwyddiad "
    "784). Rhoddwyd tiroedd ym Mhennant Gwernogan gan Ddafydd ap Llywelyn (bu farw 1246) (digwyddiad 731).",
    url=_MW + "event/410")

CITES["bdg-mw-gifts"] = src(
    "Monastic Wales: the princes’ gifts", "Monastic Wales: rhoddion y tywysogion", "Event detail for site: Beddgelert, before 1240 and 1246–1255: Patronage",
    _MW_BY[0], _MW_BY[1],
    "Before 1240 Llywelyn the Great gave the community the land of Cynddelw Llwyd of Pennant, seemingly in the free "
    "township of Pennant, Eifionydd (event 730). Between 1246 and 1255 Owain ap Gruffudd gave the community land in "
    "Anglesey: the hamlet of Berw Isaf (Menai) and the township of Tre’r-beirdd (event 732).",
    "Cyn 1240 rhoddodd Llywelyn Fawr i’r gymuned dir Cynddelw Llwyd o Bennant, yn nhrefgordd rydd Pennant, Eifionydd, mae’n "
    "debyg (digwyddiad 730). Rhwng 1246 a 1255 rhoddodd Owain ap Gruffudd dir ym Môn i’r gymuned: treflan Berw Isaf (Menai) "
    "a threfgordd Tre’r-beirdd (digwyddiad 732).",
    url=_MW + "event/730")

CITES["bdg-mw-1291"] = src(
    "Monastic Wales: wealth in 1291", "Monastic Wales: cyfoeth yn 1291", "Event detail for site: Beddgelert, c. 1291: Wealth; with c. 1535: Wealth",
    _MW_BY[0], _MW_BY[1],
    "The Taxatio Ecclesiastica assessed the priory’s revenues at £7 4s 2d, all from temporalities; the prior had three "
    "granges with lands, a share in the mills and the produce of bees, and the priory had twenty-two sheep and fifty cows "
    "(event 700). About 1535 the Valor Ecclesiasticus assessed the income at £70 3s 8d, £62 17s 0d of it from spiritualities "
    "and £7 6s 8d from temporalities (event 701).",
    "Prisiodd y Taxatio Ecclesiastica incwm y priordy yn £7 4s 2c, y cyfan o diroedd; roedd gan y prior dair maenor â "
    "thiroedd, cyfran yn y melinau a chynnyrch gwenyn, ac roedd gan y priordy ddwy ddafad ar hugain a hanner cant o "
    "wartheg (digwyddiad 700). Tua 1535 prisiodd y Valor Ecclesiasticus yr incwm yn £70 3s 8c, £62 17s 0c ohono o’r degymau "
    "a’r eglwysi a £7 6s 8c o diroedd (digwyddiad 701).",
    url=_MW + "event/700")

CITES["bdg-mw-fire"] = src(
    "Monastic Wales: the fire of 1283", "Monastic Wales: tân 1283", "Event detail for site: Beddgelert, 1283: Fire; with 1284 (Nov): Compensation, and 1286",
    _MW_BY[0], _MW_BY[1],
    "The priory was damaged by fire during Edward I’s campaign of 1283, and its early records were destroyed; the following "
    "year Bishop Anian of Bangor asked for alms to repair the priory, which he said had ‘accidentally’ been damaged by fire; "
    "in November 1284 the prior acknowledged receipt of £50 awarded by Edward I for damage in the war of 1282–83 (events 409, "
    "411). From about 1286 the house was called ‘the priory of the Valley St Mary of Snowdon’, as Bishop Anian called it in "
    "April 1286, when he issued an inspeximus of the priory’s charters and granted a remission of forty days’ penance to all who had given "
    "alms or helped the community (events 196, 725).",
    "Difrodwyd y priordy gan dân yn ystod ymgyrch Edward I yn 1283, a dinistriwyd ei gofnodion cynnar; y flwyddyn ganlynol "
    "gofynnodd yr Esgob Anian o Fangor am elusen i drwsio’r priordy, a ddifrodwyd gan dân ‘yn ddamweiniol’, meddai; ym mis "
    "Tachwedd 1284 cydnabu’r prior iddo dderbyn £50 a ddyfarnwyd gan Edward I am ddifrod rhyfel 1282–83 (digwyddiadau 409, "
    "411). O tua 1286 gelwid y tŷ yn ‘briordy Dyffryn y Santes Fair yn Eryri’, fel y’i galwodd yr Esgob Anian ym mis Ebrill "
    "1286, pan gadarnhaodd siarteri’r priordy a maddau deugain diwrnod o benyd i bawb a roddodd elusen neu a helpodd y gymuned "
    "(digwyddiadau 196, 725).",
    url=_MW + "event/409")

CITES["bdg-mw-glyndwr"] = src(
    "Monastic Wales: Owain Glyndŵr and the fire of 1432", "Monastic Wales: Owain Glyndŵr a thân 1432", "Event detail for site: Beddgelert, c. 1406: Glyn Dŵr rebellion; with 1432: Petition for help following fire",
    _MW_BY[0], _MW_BY[1],
    "About 1406 the prior of Beddgelert, Matheus, was among those who supported Owain Glyndŵr, and was outlawed by Henry IV "
    "(event 406). In 1432 the prior asked the pope for help in repairing the church, damaged by fire; Eugenius IV (1431–47) "
    "granted a relaxation of three years and penance to those who gave alms for the repair of the buildings (event 407).",
    "Tua 1406 roedd prior Beddgelert, Matheus, ymhlith cefnogwyr Owain Glyndŵr, a chyhoeddwyd ef yn herwr gan Harri IV "
    "(digwyddiad 406). Yn 1432 gofynnodd y prior i’r pab am gymorth i drwsio’r eglwys, a ddifrodwyd gan dân; rhoddodd "
    "Eugenius IV (1431–47) lacio tair blynedd o benyd i’r rhai a roddai elusen at drwsio’r adeiladau (digwyddiad 407).",
    url=_MW + "event/406")

CITES["bdg-mw-dissol"] = src(
    "Monastic Wales: the Dissolution", "Monastic Wales: y Diddymu", "Event detail for site: Beddgelert, 1536: Dissolution",
    _MW_BY[0], _MW_BY[1],
    "At the Suppression there were three canons and nine ‘religious men’ at the house; the priory was taken into royal "
    "custody in May 1535 and after its dissolution in January 1536 it was granted to Chertsey Abbey; when Chertsey was "
    "suppressed two years later Beddgelert was granted to the Benedictine abbey of Bisham in Berkshire, which held it until "
    "it too was dissolved in 1538; the lands were granted to Anne of Cleves in 1540, as part of her settlement from Henry "
    "VIII, and later reverted to the Crown and passed to local gentry families.",
    "Adeg y Diddymu roedd tri chanon a naw o ‘wŷr crefyddol’ yn y tŷ; cymerwyd y priordy i ddwylo’r brenin ym mis Mai 1535, "
    "ac wedi’i ddiddymu ym mis Ionawr 1536 fe’i rhoddwyd i Abaty Chertsey; pan ddiddymwyd Chertsey ddwy flynedd yn "
    "ddiweddarach rhoddwyd Beddgelert i abaty Benedictaidd Bisham yn Berkshire, a’i daliodd nes ei ddiddymu yntau yn 1538; "
    "rhoddwyd y tiroedd i Anne o Cleves yn 1540, yn rhan o’i setliad gan Harri VIII, ac wedyn aethant yn ôl i’r Goron ac i "
    "deuluoedd bonedd lleol.",
    url=_MW + "event/194")

CITES["bdg-mw-remains"] = src(
    "Monastic Wales: remnants of the priory", "Monastic Wales: olion y priordy", "Remnants of Beddgelert Priory (article 18)",
    _MW_BY[0], _MW_BY[1],
    "No claustral buildings survive, but the parish church of St Mary incorporates medieval work of the mid-thirteenth "
    "century; an early medieval clas is thought to have occupied the site before, ‘making Beddgelert one of the oldest "
    "religious foundations in the country’; the church was repaired in the mid-fifteenth century after a fire and restored "
    "in the nineteenth and twentieth centuries; the triple lancets of the chancel east wall are striking for this part of "
    "Snowdonia, and the two arches into the north transept are unusual for the area with their ‘unexpected refinement with "
    "their deep mouldings’ (Cooper); the north wall of the transept is built on the original north wall.",
    "Nid oes dim o adeiladau’r clwysty’n aros, ond mae eglwys blwyf y Santes Fair yn cynnwys gwaith canoloesol o ganol y "
    "drydedd ganrif ar ddeg; credir bod clas o’r Oesoedd Canol cynnar ar y safle o’r blaen, ‘gan wneud Beddgelert yn un o "
    "sefydliadau crefyddol hynaf y wlad’; trwsiwyd yr eglwys ganol y bymthegfed ganrif wedi tân, a’i hadfer yn y "
    "bedwaredd ganrif ar bymtheg a’r ugeinfed; mae’r tair ffenestr fain yn wal ddwyreiniol y gangell yn drawiadol yn y rhan "
    "hon o Eryri, ac mae’r ddau fwa i’r transept gogleddol yn anarferol yn yr ardal â’u ‘coethder annisgwyl a’u mowldinau "
    "dyfnion’ (Cooper); codwyd wal ogleddol y transept ar yr hen wal ogleddol.",
    url=_MW + "article/18")

CITES["bdg-cadw-church"] = src(
    "Cadw: Parish Church of St Mary, Beddgelert", "Cadw: Eglwys Blwyf y Santes Fair, Beddgelert",
    "Parish Church of St Mary, Beddgelert (listed building 3689, Grade II*, designated 14 December 1961)",
    "Cadw, listed-building full report", "Cadw, adroddiad llawn ar adeilad rhestredig",
    "Site of a presumed clas and traditionally regarded as one of the oldest religious foundations in Wales; mentioned by "
    "Giraldus Cambrensis about 1216, it became an Augustinian house soon afterwards; some damage by burning in the Edwardian "
    "wars, though the church itself was probably unaffected; rebuilding, probably of the conventual buildings, after Bishop "
    "Anian’s appeal of 1286; buildings again ruined by fire about 1432; by the Dissolution it belonged to the newly founded "
    "Benedictine abbey of Bisham in Berkshire. Restored about 1830, when the south nave wall was rebuilt, the north chapel "
    "pulled down, and the fine medieval glass and carved woodwork, both noted by Pennant, sold to pay for the work; restored "
    "again in 1880, with a new north chapel; chancel refitted in 1921 by the Rev. Parry with a new rood screen; a final "
    "restoration in 1929 cost £1,000. The surviving medieval fabric is largely of about 1220–30, with some earlier, probably "
    "twelfth-century masonry at the north-west corner; a ‘fine early English triple lancet group of unusual height’ in the "
    "east wall; a fine early thirteenth-century two-bay arcade with clustered shafts between the nave and the north chapel; "
    "a small font bowl of polished slate, possibly medieval, later inscribed in ‘runic/bardic characters’ with the date "
    "1882; a carved oak relief to Evan Lloyd of Hafod Lwyfog, died 1678, with the arms of Owain Gwynedd; listed for its "
    "origins as a medieval Augustinian priory church with good thirteenth-century fabric.",
    "Safle clas tybiedig, a ystyrir yn draddodiadol yn un o sefydliadau crefyddol hynaf Cymru; soniodd Giraldus Cambrensis "
    "amdano tua 1216, a daeth yn dŷ Awstinaidd yn fuan wedyn; peth difrod gan dân yn rhyfeloedd Edward, er nad effeithiwyd "
    "ar yr eglwys ei hun mae’n debyg; ailadeiladu, ar adeiladau’r canoniaid mae’n debyg, wedi apêl yr Esgob Anian yn 1286; "
    "difethwyd yr adeiladau eto gan dân tua 1432; erbyn y Diddymu perthynai i abaty Benedictaidd newydd Bisham yn "
    "Berkshire. Fe’i hadferwyd tua 1830, pan ailgodwyd wal ddeheuol corff yr eglwys, tynnu’r capel gogleddol i lawr, a "
    "gwerthu’r gwydr canoloesol gwych a’r gwaith coed cerfiedig, y sylwodd Pennant arnynt, i dalu am y gwaith; ei hadfer "
    "eto yn 1880, â chapel gogleddol newydd; ailddodrefnwyd y gangell yn 1921 gan y Parch. Parry â chroglen newydd; costiodd "
    "yr adfer olaf yn 1929 £1,000. O tua 1220–30 y daw’r rhan fwyaf o’r gwaith canoloesol, gyda pheth gwaith cynharach, o’r "
    "ddeuddegfed ganrif mae’n debyg, yn y gornel ogledd-orllewinol; grŵp gwych o dair ffenestr fain Seisnig gynnar, o "
    "‘uchder anarferol’, yn y wal ddwyreiniol; arcêd ddeufwa wych o ddechrau’r drydedd ganrif ar ddeg â cholofnau "
    "clystyrog rhwng corff yr eglwys a’r capel gogleddol; powlen fedyddfaen fechan o lechfaen caboledig, ganoloesol efallai, "
    "a arysgrifwyd wedyn â ‘llythrennau rhedegog/barddol’ a’r dyddiad 1882; cerfwaith derw er cof am Evan Lloyd o Hafod "
    "Lwyfog, a fu farw yn 1678, ag arfau Owain Gwynedd; rhestrwyd am ei tharddiad yn eglwys priordy Awstinaidd canoloesol "
    "â gwaith da o’r drydedd ganrif ar ddeg.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=3689")

CITES["bdg-lewis"] = src(
    "Lewis, Topographical Dictionary: Bethgelart", "Lewis, Topographical Dictionary: Beddgelert", "‘Bethgelart (Bedd-Gelert)’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), on British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), ar British History Online",
    "The parish, anciently called Llan-Ybor, contained a priory which some writers said Llywelyn the Great founded about "
    "1198 in thanks for the saving of his infant son by his greyhound Gelert; Mr Rowlands traced the house to a period long "
    "before, prior to the reign of Owain Gwynedd, from whom it received an endowment of lands, augmented by Llywelyn; nearly "
    "destroyed by fire about 1283, it was repaired by Edward I, assisted by Anian, Bishop of Bangor, who granted indulgences "
    "to all who gave to the rebuilding, and in his edicts described it as, after Bardsey and Bangor Is-coed, the oldest "
    "religious house in the principality; Henry VIII annexed it to the abbey of Chertsey and then gave it to Bisham Abbey in "
    "Berkshire; the parish church is taken to be the conventual church, and foundations of the monastic buildings have been "
    "found on its south side; the lands in Caernarfonshire were granted by Edward VI in the second year of his reign to "
    "Robert and Henry Bodvel; the parish covers 26,716 acres and reaches to the summit of Snowdon; the village stands where "
    "the Glaslyn and the Colwyn meet; on the shore of Llyn Gwynant are the ruins of a small chapel, Capel Nant Gwynant, that "
    "belonged to Beddgelert.",
    "Roedd yn y plwyf, a elwid gynt yn Llan-Ybor, briordy y dywedai rhai awduron i Lywelyn Fawr ei sefydlu tua 1198 o "
    "ddiolch am achub ei fab bychan gan ei filgi Gelert; olrheiniodd Mr Rowlands y tŷ i gyfnod ymhell cyn hynny, cyn "
    "teyrnasiad Owain Gwynedd, a roddodd diroedd iddo, a ychwanegwyd atynt gan Lywelyn; bu bron i dân ei ddinistrio tua "
    "1283, a’i drwsio gan Edward I, gyda chymorth Anian, Esgob Bangor, a roddodd faddeuebau i bawb a gyfrannai at ei "
    "ailgodi, a’i ddisgrifio yn ei orchmynion fel y tŷ crefyddol hynaf yn y dywysogaeth ar ôl Enlli a Bangor Is-coed; "
    "cysylltodd Harri VIII ef ag abaty Chertsey ac wedyn ei roi i Abaty Bisham yn Berkshire; ystyrir eglwys y plwyf yn "
    "eglwys y priordy, a chafwyd sylfeini adeiladau’r mynaich ar ei hochr ddeheuol; rhoddwyd y tiroedd yn sir Gaernarfon "
    "gan Edward VI yn ail flwyddyn ei deyrnasiad i Robert a Henry Bodvel; mae’r plwyf yn 26,716 erw ac yn cyrraedd copa’r "
    "Wyddfa; saif y pentref lle mae Glaslyn a Cholwyn yn cwrdd; ar lan Llyn Gwynant mae adfeilion capel bach, Capel Nant "
    "Gwynant, a berthynai i Feddgelert.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp68-81")

CITES["bdg-cadw-grave"] = src(
    "Cadw: Gelert’s Grave", "Cadw: Bedd Gelert", "Gelert’s Grave, Beddgelert (listed building 20925, Grade II)",
    "Cadw, listed-building full report, designated 25 November 1998", "Cadw, adroddiad llawn ar adeilad rhestredig, dynodwyd 25 Tachwedd 1998",
    "Gelert’s Grave, in a field about 350 m south-west of St Mary’s Church, was raised about 1802 by David Pritchard, "
    "first tenant-manager of the Beddgelert Hotel (now the Royal Goat Hotel), who made Llywelyn Fawr the hound’s master and "
    "made the story widely known; a natural boulder between two upright stones, with two slate tablets telling the story in "
    "Welsh and English; listed for its place in the early history of tourism in Wales.",
    "Codwyd Bedd Gelert, mewn cae tua 350 m i’r de-orllewin o Eglwys y Santes Fair, tua 1802 gan David Pritchard, "
    "tenant-reolwr cyntaf Gwesty Beddgelert (y Royal Goat heddiw), a wnaeth Lywelyn Fawr yn feistr ar y ci a lledaenu’r "
    "stori; clogfaen naturiol rhwng dau faen unionsyth, a dwy lechen o’i flaen yn adrodd y stori yn Gymraeg ac yn Saesneg; "
    "fe’i rhestrwyd am ei le yn hanes cynnar twristiaeth yng Nghymru.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=20925")

CITES["bdg-lbs-celert"] = src(
    "Lives of the British Saints: Celer", "Lives of the British Saints: Celer", "The Lives of the British Saints, vol. II: S. Celer, Martyr",
    "S. Baring-Gould and John Fisher (London, 1908); Internet Archive", "S. Baring-Gould a John Fisher (Llundain, 1908); Internet Archive",
    "Under the form Celert the saint is entered as patron of Llangeler and Bedd Gelert by Lewis Morris in his alphabetical "
    "Bonedd, compiled in 1760; medieval spellings include Beth Kellarth and Beth Kelert; an older form of the hound story, in "
    "Additional MS 19,713 of 1592, says that Princess Joan, wife of Llywelyn ab Iorwerth, brought the noble staghound with "
    "her from England, and that it was wounded in the chase and buried here; the later form is familiar through Spencer’s "
    "ballad, written and published in 1800; the earliest known allusion is in the Warwick Roll of John Rows, before 1485, "
    "where a cradle with a greyhound is a crest given for Wales.",
    "Dan y ffurf Celert rhestrir y sant yn nawddsant Llangeler a Beddgelert gan Lewis Morris yn ei Fonedd yn nhrefn yr "
    "wyddor, a luniwyd yn 1760; ymhlith y ffurfiau canoloesol mae Beth Kellarth a Beth Kelert; mae ffurf hŷn ar stori’r ci, "
    "yn llawysgrif Additional 19,713 o 1592, yn dweud i’r Dywysoges Siwan, gwraig Llywelyn ab Iorwerth, ddod â’r milgi "
    "hela gyda hi o Loegr, ac iddo gael ei glwyfo yn yr helfa a’i gladdu yma; daeth y ffurf ddiweddarach yn gyfarwydd drwy "
    "faled Spencer, a ysgrifennwyd ac a gyhoeddwyd yn 1800; mae’r cyfeiriad cynharaf hysbys yn Rhòl Warwick John Rows, cyn "
    "1485, lle mae crud gyda milgi yn arfbais a roddir i Gymru.",
    url="https://archive.org/stream/livesofbritishsa02bariuoft/livesofbritishsa02bariuoft_djvu.txt")

CITES["bdg-hpn"] = src(
    "Historic Place Names: Bekelert", "Enwau Lleoedd Hanesyddol: Bekelert", "Bekelert – recorded name (Beddgelert)",
    "List of Historic Place Names of Wales, RCAHMW", "Rhestr o Enwau Lleoedd Hanesyddol Cymru, CBHC",
    "The form Bekelert, for Beddgelert in Caernarfonshire, is recorded in 1258, from Littere Wallie.",
    "Cofnodir y ffurf Bekelert, am Feddgelert yn sir Gaernarfon, yn 1258, o Littere Wallie.",
    url="https://historicplacenames.rcahmw.gov.uk/placenames/recordedname/dc524023-1a5e-4756-a462-17ab19448994")

CITES["bdg-wcd-celert"] = src(
    "A Welsh Classical Dictionary: Celert", "A Welsh Classical Dictionary: Celert", "A Welsh Classical Dictionary: Celert",
    "P. C. Bartrum, National Library of Wales, 1993", "P. C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993",
    "In a charter of the abbey of Beddgelert of the time of Llywelyn the Great the place is called ‘Beth Kellarth’ (John "
    "Rhys); Edward Jones, Musical and Poetical Relicks of the Welsh Bards (1784), p. 40, quoted a stanza: ‘Buried is the "
    "skilful Cylart / In the borders of Eifionydd; / A dinner ready for his huntsman / He would produce on the day of the "
    "stag-hunt.’",
    "Mewn siarter o abaty Beddgelert o oes Llywelyn Fawr gelwir y lle yn ‘Beth Kellarth’ (John Rhŷs); dyfynnodd Edward "
    "Jones, Musical and Poetical Relicks of the Welsh Bards (1784), t. 40, bennill: claddwyd y medrus Gylart yng "
    "nghyffiniau Eifionydd; byddai’n darparu cinio parod i’w heliwr ar ddydd hela’r carw.",
    url="https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

CITES["bdg-dwb-rhysgoch"] = src(
    "Dictionary of Welsh Biography: Rhys Goch Eryri", "Y Bywgraffiadur: Rhys Goch Eryri", "Rhys Goch Eryri (fl. 1385–1448), poet",
    "Ifor Williams, Dictionary of Welsh Biography, National Library of Wales", "Ifor Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "His period of activity as a bard ranges from about 1385 to 1448; he was buried at Beddgelert; by tradition he lived at "
    "Hafod Garegog, and his own references to Snowdonia confirm that his home was there; he called the poet Gruffudd Llwyd "
    "his ‘athro’ (teacher) and sang his elegy.",
    "Rhwng tua 1385 ac 1448 y bu’n canu; fe’i claddwyd ym Meddgelert; yn ôl traddodiad trigai yn Hafod Garegog, ac mae ei "
    "gyfeiriadau ei hun at Eryri yn cadarnhau mai yno roedd ei gartref; galwai’r bardd Gruffudd Llwyd yn ‘athro’ a chanodd "
    "ei farwnad.",
    url="https://biography.wales/article/s-RHYS-GOC-1400")


LONG["beddgelert-priory"] = dict(
    en=[
        "Beddgelert Priory stood where the Glaslyn and the Colwyn meet, at the foot of Yr Wyddfa in the heart of Eryri. A "
        "community of clerics served God here long before the canons came, and Bishop Anian of Bangor counted it among the "
        "oldest religious houses in Wales. Under Llywelyn the Great it became a priory of Augustinian canons, the princes of "
        "Gwynedd gave it land from the mountains to Anglesey, and its church of St Mary still serves the village, with the "
        "tall lancet windows and the carved arcade that the canons built.[[cite:bdg-mw-site,bdg-lewis,bdg-cadw-church]]",
        "|| Cymraeg name | Priordy Beddgelert; in the Middle Ages also ‘the priory of the Valley of St Mary of Snowdon’[[cite:bdg-mw-site,bdg-mw-fire]]",
        "|| Earlier house | A clas of clerics living in common, described by Gerald of Wales[[cite:bdg-mw-found,bdg-cadw-church]]",
        "|| Became Augustinian | Before 1240, under Llywelyn the Great[[cite:bdg-mw-site]]",
        "|| Fire | 1283, in the war of 1282–83[[cite:bdg-mw-fire]]",
        "|| Dissolved | January 1536, then given to Chertsey and Bisham[[cite:bdg-mw-dissol]]",
        "|| Church today | St Mary’s, Grade II* listed, its medieval work largely of about 1220–30[[cite:bdg-cadw-church]]",
        "## A House at the Foot of Eryri",
        "The parish of Beddgelert is one of the largest in Wales. Samuel Lewis gave its area as 26,716 acres, chiefly pasture and "
        "mountain sheepwalk, reaching to the summit of Yr Wyddfa and taking in Moel Hebog, Mynydd Mawr and part of Moel "
        "Siabod.[[cite:bdg-lewis]] The village lies in the middle of it, where two rivers join, on the road that runs down "
        "Nant Gwynant from the high passes towards the sea. Lewis wrote that the parish was anciently called Llan-Ybor, and on "
        "the shore of Llyn Gwynant he found the ruins of a small chapel, Capel Nant Gwynant, that belonged to "
        "Beddgelert.[[cite:bdg-lewis]] A house of prayer in such a place served the shepherds of the valleys and the travellers "
        "who crossed the mountains of Gwynedd.",
        "## Gerald’s Clerics of the Mountain",
        "The first written account of the community comes from Gerald of Wales. In his Speculum Ecclesiae, written about "
        "1220, he described a religious house in Gwynedd ‘at the foot of the mountain of Eryri, commonly called the Mountain "
        "of Snows’. Here, he wrote, ‘there were clerics devoted to the service of God and living in a holy manner and in "
        "common, after the example of the Apostles’. They belonged to no order of monks or canons. They were celibates, "
        "‘given to abstinence, continence and renowned for their charity and hospitality’.[[cite:bdg-mw-found]] Monastic "
        "Wales and Cadw both take Gerald’s house of clerics to be Beddgelert.[[cite:bdg-mw-found,bdg-cadw-church]]",
        "This was a clas, one of the old mother churches of Wales, where a community of clerics kept the services and held "
        "land in common. Monastic Wales records that a religious community had occupied the site since the sixth century, "
        "and calls Beddgelert ‘one of the oldest religious foundations in the country’.[[cite:bdg-mw-found,bdg-mw-remains]] "
        "Cadw says the same: it is ‘traditionally regarded as one of the oldest religious foundations in "
        "Wales’.[[cite:bdg-cadw-church]] Lewis recorded that Mr Rowlands, an earlier writer, traced the house back before "
        "the reign of Owain Gwynedd, and that Owain endowed it with lands which Llywelyn the Great later "
        "increased.[[cite:bdg-lewis]] Bishop Anian of Bangor, writing in the 1280s, went further still: after Bardsey and "
        "Bangor Is-coed, he called it the oldest religious house in all the principality.[[cite:bdg-lewis]]",
        "## The Name of the Village",
        "Beddgelert means the grave of Gelert. The name is first written down as Bekelert in 1258, and a charter of the time "
        "of Llywelyn the Great calls the place Beth Kellarth.[[cite:bdg-hpn,bdg-wcd-celert]] In 1760 Lewis Morris, in his "
        "list of the saints of Wales, entered Celert as the patron saint of Beddgelert and of Llangeler in the south, and an "
        "old stanza printed in 1784 tells of ‘the skilful Cylart’ buried ‘in the borders of "
        "Eifionydd’.[[cite:bdg-lbs-celert,bdg-wcd-celert]]",
        "The village tells the story of Gelert the hound. Llywelyn the Great went hunting and left his faithful greyhound at "
        "home. When he came back the hound ran to meet him with blood on its jaws, and the cradle of his infant son lay "
        "overturned. Llywelyn drew his sword and struck the hound dead, and only then found his son safe beneath the cradle, "
        "beside a wolf that Gelert had killed. Lewis wrote in 1849 that some writers made the priory itself Llywelyn’s "
        "thank-offering for his son’s life, built near the grave of the hound.[[cite:bdg-lewis]] An older form, written "
        "down in 1592, says the hound was a noble staghound that Princess Joan brought from England, wounded in the chase and "
        "buried here.[[cite:bdg-lbs-celert]] About 1802 David Pritchard, the first keeper of the Beddgelert Hotel, set up "
        "the grave in the meadow south-west of the church, a boulder between two upright stones with slate tablets telling "
        "the story in Cymraeg (Welsh) and English.[[cite:bdg-cadw-grave]] The full story has its own page on this site.",
        "## Canons of St Augustine",
        "In the early thirteenth century the old community took a new form. Monastic Wales dates the change to before 1240, "
        "most likely between 1210 and 1230, when the house was under the patronage of Llywelyn ab Iorwerth, prince of "
        "Gwynedd.[[cite:bdg-mw-site,bdg-mw-found]] The clerics took the rule of St Augustine and became canons regular, "
        "priests who lived together under a rule and served the parish churches in their care. Monastic Wales suggests that "
        "the arrival of the white monks at Aberconwy, Llywelyn’s great Cistercian abbey, may have moved the men of Beddgelert "
        "to take a rule of their own, and that the new priory kept all the lands of the old "
        "clas.[[cite:bdg-mw-found]]",
        "The same change came to the other old churches of Gwynedd in the thirteenth century. Penmon and Ynys Seiriol, Bardsey and "
        "Beddgelert all became houses of canons under the princes of Gwynedd, so that the ancient communities of the princes’ land "
        "lived on inside the new orders of the Church.[[cite:bdg-mw-site]] The canons of Beddgelert came mainly from the "
        "district round about, and the priory kept a strong local character to the end.[[cite:bdg-mw-site]] Its church was "
        "dedicated to Mary.[[cite:bdg-mw-site]]",
        "## The Gifts of the Princes",
        "Little is known of the early grants, because the priory’s charters were burned in 1283. The princes’ gifts that are "
        "known reach across all Gwynedd. Before 1240 Llywelyn the Great gave the canons the land of Cynddelw Llwyd of "
        "Pennant, in the free township of Pennant in Eifionydd.[[cite:bdg-mw-gifts]] His son Dafydd ap Llywelyn, prince of "
        "Gwynedd until 1246, gave them land in Pennant Gwernogan.[[cite:bdg-mw-1269]] Between 1246 and 1255 Owain ap "
        "Gruffudd, the brother of Llywelyn ap Gruffudd, gave them land across the Menai in Anglesey: the hamlet of Berw "
        "Isaf and the township of Tre’r-beirdd.[[cite:bdg-mw-gifts]]",
        "## Llywelyn ap Gruffudd and the Priory",
        "Llywelyn ap Gruffudd, the last prince of Wales of the old line, made the priory part of the business of his "
        "principality. In 1258 the prior of Beddgelert stood beside the prior of Penmon and the abbots of Bardsey and "
        "Aberconwy as witness to Llywelyn’s charter promising his protection to Maredudd ap Rhys of the south in return for "
        "his homage.[[cite:bdg-mw-site]] The name of the place in that year is the Bekelert of the oldest record.[[cite:bdg-hpn]]",
        "On 11 March 1269, at Caernarfon, Llywelyn made an exchange of lands with the prior and convent. He had lately been "
        "recognised as prince of Wales by the English Crown. With the consent of Bishop Anian of Bangor the canons gave up "
        "‘all the land of the church of Dolwyddelan’ and other distant lands, and in return Llywelyn gave them ‘all the land, "
        "cultivated and uncultivated, with meadows, woods and pastures’ from ‘the old bridge over the Ferlas to the hill "
        "called Yr Wylfa, and thence to the summit of the mountain Moel Ehedog’.[[cite:bdg-mw-1269]] The prince gathered the "
        "canons’ lands closer around their house. In December 1281 a covenant was made at the priory on Llywelyn’s behalf, "
        "about £100 owed to him by Gruffudd ab Edyn.[[cite:bdg-mw-1269]] The prince’s men did his business in the canons’ "
        "house within a year of the last war.",
        "## Granges, Bees and Cattle",
        "The Taxation of Pope Nicholas, about 1291, shows the priory at work. The prior had three granges with their lands, a "
        "share in the mills and the produce of the bees, and the priory kept twenty-two sheep and fifty cows. Its income from "
        "land was put at £7 4s 2d.[[cite:bdg-mw-1291]] This was a house of the mountains, living by cattle on the valley "
        "pastures and by the honey of the hill flowers. In 1379, when the clergy paid a poll tax, the priory’s estates in the "
        "diocese of Bangor were valued at £20 a year, and the prior paid 10s and his two canons, John Lloyt and Eignon ap "
        "Meur’, 4d each.[[cite:bdg-mw-site]] Lewis noted that the foundations of the canons’ buildings had been found more "
        "than once on the south side of the church.[[cite:bdg-lewis]]",
        "## The Fire of 1283",
        "The war of 1282–83 reached Eryri itself, and in 1283, during Edward I’s campaign, fire swept through the priory. Its "
        "charters and records were destroyed, which is why its early history is so hard to tell.[[cite:bdg-mw-fire]] Bishop "
        "Anian of Bangor said the fire had been an accident. In November 1284 the prior acknowledged £50 from the king for the "
        "damage of the war, and in April 1286 Anian issued an inspeximus confirming the priory’s charters and granted a "
        "remission of forty days’ penance to everyone who gave alms or other help to the canons.[[cite:bdg-mw-fire]] In his letter he called the "
        "house ‘the priory of the Valley of St Mary of Snowdon’, the name it bore from then on.[[cite:bdg-mw-fire]]",
        "Cadw judges that the church itself was probably unharmed, and that the rebuilding after Anian’s appeal was of the "
        "canons’ own buildings around it.[[cite:bdg-cadw-church]] Lewis, writing in 1849, put it more simply: the priory "
        "‘was repaired by Edward I., assisted by Anianus, Bishop of Bangor’.[[cite:bdg-lewis]]",
        "## For Owain Glyndŵr",
        "When Owain Glyndŵr rose for Wales, Beddgelert stood with him. About 1406 the prior, Matheus, was among Owain’s "
        "supporters, and Henry IV declared him an outlaw.[[cite:bdg-mw-glyndwr]] The priory paid for its loyalty in hard "
        "years afterwards. In 1399 Pope Boniface IX had already granted an indulgence to all who gave alms to repair its "
        "buildings, and in 1432 a second fire damaged the church. The prior turned to Rome again, and Pope Eugenius IV "
        "granted a relaxation of three years’ penance to all who gave to the "
        "repairs.[[cite:bdg-mw-site,bdg-mw-glyndwr]]",
        "The valley was a home of poetry in these years. Rhys Goch Eryri, the poet of Eryri, who sang from about 1385 to "
        "1448 and lived by tradition at Hafod Garegog in Nanmor, was buried at Beddgelert.[[cite:bdg-dwb-rhysgoch]] One of "
        "the last priors, Dafydd Conwy, was the subject of a cywydd asking him for the gift of a stallion. In 1509 the prior was "
        "fined 10s, and in 1510 11s, for missing the general chapter of his order, as were the priors of Penmon and St "
        "Tudwal’s and the abbot of Bardsey.[[cite:bdg-mw-site]] About 1535 the king’s Valor Ecclesiasticus put the priory’s "
        "income at £70 3s 8d. All but £7 6s 8d of it came from its churches and tithes, the spiritual income of a house "
        "that served the parishes of the mountains.[[cite:bdg-mw-1291]]",
        "## The Dissolution",
        "The end came early. The king’s officers took the priory into royal custody in May 1535, and it was dissolved in "
        "January 1536. There were then three canons and nine ‘religious men’ in the house.[[cite:bdg-mw-dissol]] Henry VIII "
        "granted it to the Benedictine abbey of Chertsey in Surrey. When Chertsey closed two years later, Beddgelert passed "
        "with it to the abbey of Bisham in Berkshire, newly founded by the king, until Bisham was dissolved in "
        "1538.[[cite:bdg-mw-dissol,bdg-lewis]] In 1540 the priory’s lands were given to Anne of Cleves as part of her "
        "settlement from Henry VIII, and later they passed to the families of the district.[[cite:bdg-mw-dissol]] Lewis "
        "recorded that Edward VI, in the second year of his reign, granted all the priory’s lands in Caernarfonshire to "
        "Robert and Henry Bodvel.[[cite:bdg-lewis]]",
        "## St Mary’s Church Today",
        "The canons’ church survived them and became the parish church of St Mary. Cadw dates most of its medieval fabric to "
        "about 1220–30, the years when the house became Augustinian, with some older masonry, probably of the twelfth century, "
        "at its north-west corner.[[cite:bdg-cadw-church]] The east wall of the chancel holds the priory’s finest work: a "
        "group of three tall lancet windows of gritstone, ‘of unusual height’, striking for this part of "
        "Eryri.[[cite:bdg-cadw-church,bdg-mw-remains]] On the north side of the nave a two-bay arcade of the early thirteenth "
        "century opens into the north chapel. Its pier and responds are clustered shafts with Early English capitals, and "
        "its arches have deep mouldings of ‘unexpected refinement’ for the "
        "district.[[cite:bdg-cadw-church,bdg-mw-remains]] The north wall of the chapel stands on the foundations of the "
        "original wall.[[cite:bdg-mw-remains]] In the west wall, above the porch, the blocked arch of a Romanesque window "
        "can still be seen.[[cite:bdg-cadw-church]]",
        "The church has known several restorations. About 1830 the south wall of the nave was rebuilt and the north chapel "
        "pulled down, and the fine medieval glass and carved woodwork that Thomas Pennant had seen were sold to pay for the "
        "work. A second restoration in 1880 opened the arcade again and built a new north chapel. In 1921 the Rev. Parry "
        "refitted the chancel with a new rood screen, and a last restoration in 1929 cost "
        "£1,000.[[cite:bdg-cadw-church]] The church is listed Grade II* for its origins as a medieval priory church and its "
        "good thirteenth-century work.[[cite:bdg-cadw-church]]",
        "Inside are smaller treasures. At the west end is a little font bowl of polished slate, perhaps medieval, later cut "
        "with bardic letters and the date 1882. On the south wall of the nave hangs a carved oak panel to Evan Lloyd of "
        "Hafod Lwyfog, who died in 1678, bearing the arms of Owain Gwynedd, the prince whom Lewis named as an early benefactor "
        "of the house.[[cite:bdg-cadw-church,bdg-lewis]] The east window’s glass, with scenes of the Passion in roundels, "
        "remembers James Wyatt of Bryn Gwynant.[[cite:bdg-cadw-church]]",
        "## The Priory in the Village",
        "The priory has no ruins of cloister or hall to show, and needs none. Its church stands in its walled churchyard at "
        "the end of a lane in the middle of the village, and the meeting of the rivers, the bridge and the mountains around "
        "are the same that Gerald’s clerics knew.[[cite:bdg-cadw-church,bdg-mw-remains]] The church is open to visitors, "
        "and Gelert’s grave lies a short walk away across the meadow by the Glaslyn.[[cite:bdg-mw-site,bdg-cadw-grave]]",
        "Few houses of prayer in Wales have so long a story. A community of clerics kept the services here at the foot of "
        "Eryri before the age of the princes, and Gerald praised them for their charity. Llywelyn the Great made them canons "
        "of St Augustine, his son and grandsons gave them land from Eifionydd to Anglesey, and Llywelyn ap Gruffudd did his "
        "business in their house. They rebuilt after the fire of 1283, their prior stood with Owain Glyndŵr, and when the "
        "king closed the priory its church passed to the parish. The tall east windows of the canons still light St Mary’s, "
        "and the village still bears the name of the grave of Gelert.",
        "-> town-beddgelert.html | Beddgelert, the village",
        "-> legend-gelert.html | Gelert, the hound of Llywelyn",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, patron of the priory",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, who gave land in Pennant Gwernogan",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, who exchanged lands with the canons",
        "-> person-owain-gwynedd.html | Owain Gwynedd, an early benefactor",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, whom Prior Matheus supported",
        "-> person-gerallt-gymro.html | Gerald of Wales, who described the clerics of Eryri",
        "-> place-dinasemrys.html | Dinas Emrys, up the valley",
        "-> place-aberconwy-abbey.html | Aberconwy Abbey, Llywelyn’s Cistercian house",
        "-> place-enlli.html | Bardsey, one of the two houses Anian placed before Beddgelert",
        "-> place-penmon.html | Penmon, another clas that became a priory",
        "-> place-ynys-seiriol.html | Ynys Seiriol (Puffin Island), the twin house of Penmon",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Safai Priordy Beddgelert lle mae Glaslyn a Cholwyn yn cwrdd, wrth droed yr Wyddfa yng nghanol Eryri. Bu cymuned o "
        "glerigwyr yn gwasanaethu Duw yma ymhell cyn dyfod y canoniaid, a chyfrifai’r Esgob Anian o Fangor ef ymhlith tai "
        "crefyddol hynaf Cymru. Dan Lywelyn Fawr daeth yn briordy o ganoniaid Awstinaidd, rhoddodd tywysogion Gwynedd dir "
        "iddo o’r mynyddoedd hyd Fôn, ac mae ei eglwys, y Santes Fair, yn dal i wasanaethu’r pentref, â’r ffenestri meinion "
        "tal a’r arcêd gerfiedig a gododd y canoniaid.[[cite:bdg-mw-site,bdg-lewis,bdg-cadw-church]]",
        "|| Enw arall | ‘Priordy Dyffryn y Santes Fair yn Eryri’ yn yr Oesoedd Canol[[cite:bdg-mw-site,bdg-mw-fire]]",
        "|| Y tŷ cynharach | Clas o glerigwyr yn byw yn gyffredin, a ddisgrifiwyd gan Gerallt Gymro[[cite:bdg-mw-found,bdg-cadw-church]]",
        "|| Troi’n Awstinaidd | Cyn 1240, dan Lywelyn Fawr[[cite:bdg-mw-site]]",
        "|| Tân | 1283, yn rhyfel 1282–83[[cite:bdg-mw-fire]]",
        "|| Diddymu | Ionawr 1536, yna i Chertsey a Bisham[[cite:bdg-mw-dissol]]",
        "|| Yr eglwys heddiw | Y Santes Fair, rhestredig Gradd II*, ei gwaith canoloesol o tua 1220–30 gan mwyaf[[cite:bdg-cadw-church]]",
        "## Tŷ wrth Droed Eryri",
        "Mae plwyf Beddgelert ymhlith y mwyaf yng Nghymru. Yn ôl Samuel Lewis roedd ei arwynebedd yn 26,716 erw, yn borfa a thir pori defaid ar y mynydd gan mwyaf, yn "
        "cyrraedd copa’r Wyddfa ac yn cynnwys Moel Hebog, Mynydd Mawr a rhan o Foel Siabod.[[cite:bdg-lewis]] Saif y pentref "
        "yn ei ganol, lle mae dwy afon yn uno, ar y ffordd sy’n dod i lawr Nant Gwynant o’r bylchau uchel tua’r môr. "
        "Ysgrifennodd Lewis mai Llan-Ybor oedd hen enw’r plwyf, ac ar lan Llyn Gwynant cafodd adfeilion capel bach, Capel Nant "
        "Gwynant, a berthynai i Feddgelert.[[cite:bdg-lewis]] Gwasanaethai tŷ gweddi mewn lle fel hwn fugeiliaid y cymoedd a’r "
        "teithwyr a groesai fynyddoedd Gwynedd.",
        "## Clerigwyr y Mynydd yn ôl Gerallt",
        "Daw’r hanes ysgrifenedig cyntaf am y gymuned gan Gerallt Gymro. Yn ei Speculum Ecclesiae, a ysgrifennwyd tua 1220, "
        "disgrifiodd dŷ crefyddol yng Ngwynedd ‘wrth droed mynydd Eryri, a elwir yn gyffredin Mynydd yr Eira’. Yma, meddai, "
        "‘roedd clerigwyr wedi’u cyflwyno i wasanaeth Duw, yn byw yn sanctaidd ac yn gyffredin, ar esiampl yr Apostolion’. Nid "
        "oeddent yn perthyn i unrhyw urdd o fynaich na chanoniaid. Gwŷr dibriod oeddent, ‘yn ymroi i ymatal a diweirdeb, ac "
        "yn enwog am eu cariad a’u lletygarwch’.[[cite:bdg-mw-found]] Mae Monastic Wales a Cadw ill dau yn deall mai "
        "Beddgelert yw tŷ clerigwyr Gerallt.[[cite:bdg-mw-found,bdg-cadw-church]]",
        "Clas oedd hwn, un o hen fam-eglwysi Cymru, lle cadwai cymuned o glerigwyr y gwasanaethau a dal tir yn gyffredin. "
        "Cofnoda Monastic Wales fod cymuned grefyddol ar y safle er y chweched ganrif, a geilw Beddgelert yn ‘un o sefydliadau "
        "crefyddol hynaf y wlad’.[[cite:bdg-mw-found,bdg-mw-remains]] Dywed Cadw yr un peth: fe’i hystyrir yn draddodiadol yn "
        "un o sefydliadau crefyddol hynaf Cymru.[[cite:bdg-cadw-church]] Cofnododd Lewis fod Mr Rowlands, awdur cynharach, wedi "
        "olrhain y tŷ yn ôl cyn teyrnasiad Owain Gwynedd, ac i Owain roi tiroedd iddo a ychwanegodd Llywelyn Fawr atynt "
        "wedyn.[[cite:bdg-lewis]] Aeth yr Esgob Anian o Fangor, yn ysgrifennu yn yr 1280au, ymhellach eto: ar ôl Enlli a "
        "Bangor Is-coed, fe’i galwodd y tŷ crefyddol hynaf yn yr holl dywysogaeth.[[cite:bdg-lewis]]",
        "## Enw’r Pentref",
        "Ystyr Beddgelert yw bedd Gelert. Ysgrifennwyd yr enw gyntaf fel Bekelert yn 1258, ac mae siarter o oes Llywelyn Fawr "
        "yn galw’r lle yn Beth Kellarth.[[cite:bdg-hpn,bdg-wcd-celert]] Yn 1760 rhestrodd Lewis Morris, yn ei restr o saint "
        "Cymru, Gelert yn nawddsant Beddgelert a Llangeler yn y de, ac mae hen bennill a argraffwyd yn 1784 yn sôn am y "
        "medrus Gylart a gladdwyd yng nghyffiniau Eifionydd.[[cite:bdg-lbs-celert,bdg-wcd-celert]]",
        "Mae’r pentref yn adrodd stori Gelert y ci. Aeth Llywelyn Fawr i hela a gadael ei filgi ffyddlon gartref. Pan ddaeth "
        "yn ôl rhedodd y ci i’w gyfarfod â gwaed ar ei safn, ac roedd crud ei fab bychan wedi’i ddymchwel. Tynnodd Llywelyn ei "
        "gleddyf a lladd y ci, a dim ond wedyn y cafodd ei fab yn ddiogel dan y crud, wrth ymyl blaidd a laddwyd gan Gelert. "
        "Ysgrifennodd Lewis yn 1849 fod rhai awduron yn gwneud y priordy ei hun yn offrwm diolch Llywelyn am fywyd ei fab, wedi’i "
        "godi ger bedd y ci.[[cite:bdg-lewis]] Mae ffurf hŷn, a ysgrifennwyd yn 1592, yn dweud mai milgi hela ceirw a ddaeth "
        "Siwan gyda hi o Loegr oedd y ci, a’i glwyfo yn yr helfa a’i gladdu yma.[[cite:bdg-lbs-celert]] Tua 1802 gosododd "
        "David Pritchard, ceidwad cyntaf Gwesty Beddgelert, y bedd yn y ddôl i’r de-orllewin o’r eglwys, maen mawr rhwng dwy "
        "garreg unionsyth a llechi’n adrodd y stori yn Gymraeg ac yn Saesneg.[[cite:bdg-cadw-grave]] Mae’r stori lawn ar ei "
        "thudalen ei hun ar y wefan hon.",
        "## Canoniaid Awstin",
        "Ar ddechrau’r drydedd ganrif ar ddeg cymerodd yr hen gymuned wedd newydd. Dyddia Monastic Wales y newid i’r cyfnod cyn "
        "1240, rhwng 1210 a 1230 yn fwyaf tebyg, pan oedd y tŷ dan nawdd Llywelyn ab Iorwerth, tywysog "
        "Gwynedd.[[cite:bdg-mw-site,bdg-mw-found]] Derbyniodd y clerigwyr reol Awstin Sant a dod yn ganoniaid rheolaidd, "
        "offeiriaid a oedd yn byw gyda’i gilydd dan reol ac a wasanaethai’r eglwysi plwyf yn eu gofal. Awgryma Monastic Wales mai "
        "dyfodiad y mynaich gwynion i Aberconwy, abaty Sistersaidd mawr Llywelyn, a barodd i wŷr Beddgelert dderbyn rheol eu "
        "hunain, ac i’r priordy newydd gadw holl diroedd yr hen glas.[[cite:bdg-mw-found]]",
        "Daeth yr un newid i hen eglwysi eraill Gwynedd yn y drydedd ganrif ar ddeg. Daeth Penmon ac Ynys Seiriol, Enlli a Beddgelert "
        "oll yn dai canoniaid dan dywysogion Gwynedd, fel y bu i hen gymunedau gwlad y tywysogion fyw ymlaen o fewn urddau "
        "newydd yr Eglwys.[[cite:bdg-mw-site]] O’r fro o gwmpas y deuai canoniaid Beddgelert gan mwyaf, a chadwodd y priordy "
        "ei gymeriad lleol hyd y diwedd.[[cite:bdg-mw-site]] Cysegrwyd ei eglwys i Fair.[[cite:bdg-mw-site]]",
        "## Rhoddion y Tywysogion",
        "Ychydig a wyddys am y rhoddion cynnar, am i siarteri’r priordy gael eu llosgi yn 1283. Mae’r rhoddion hysbys yn "
        "ymestyn ar draws Gwynedd gyfan. Cyn 1240 rhoddodd Llywelyn Fawr i’r canoniaid dir Cynddelw Llwyd o Bennant, yn "
        "nhrefgordd rydd Pennant yn Eifionydd.[[cite:bdg-mw-gifts]] Rhoddodd ei fab, Dafydd ap Llywelyn, tywysog Gwynedd hyd "
        "1246, dir iddynt ym Mhennant Gwernogan.[[cite:bdg-mw-1269]] Rhwng 1246 a 1255 rhoddodd Owain ap Gruffudd, brawd hŷn "
        "Llywelyn ap Gruffudd, dir iddynt dros y Fenai ym Môn: treflan Berw Isaf a threfgordd Tre’r-beirdd.[[cite:bdg-mw-gifts]]",
        "## Llywelyn ap Gruffudd a’r Priordy",
        "Gwnaeth Llywelyn ap Gruffudd, tywysog olaf Cymru o’r hen linach, y priordy yn rhan o waith ei dywysogaeth. Yn 1258 "
        "safodd prior Beddgelert gyda phrior Penmon ac abadau Enlli ac Aberconwy yn dyst i siarter Llywelyn yn addo ei nawdd i "
        "Faredudd ap Rhys o’r de yn gyfnewid am ei wrogaeth.[[cite:bdg-mw-site]] Bekelert y cofnod hynaf yw enw’r lle yn y "
        "flwyddyn honno.[[cite:bdg-hpn]]",
        "Ar 11 Mawrth 1269, yng Nghaernarfon, gwnaeth Llywelyn gyfnewid tiroedd â’r prior a’r gymuned. Roedd newydd gael ei "
        "gydnabod yn dywysog Cymru gan Goron Lloegr. Gyda chaniatâd yr Esgob Anian o Fangor ildiodd y canoniaid ‘holl dir eglwys "
        "Dolwyddelan’ a thiroedd pell eraill, ac yn gyfnewid rhoddodd Llywelyn iddynt ‘yr holl dir, wedi’i drin a heb ei drin, "
        "â dolydd, coedydd a phorfeydd’ o’r ‘hen bont dros y Ferlas hyd y bryn a elwir yr Wylfa, ac oddi yno i gopa mynydd Moel "
        "Ehedog’.[[cite:bdg-mw-1269]] Casglodd y tywysog diroedd y canoniaid yn nes at eu tŷ. Ym mis Rhagfyr 1281 gwnaed "
        "cyfamod yn y priordy ar ran Llywelyn, am £100 oedd yn ddyledus iddo gan Ruffudd ab Edyn.[[cite:bdg-mw-1269]] Gwnâi "
        "gwŷr y tywysog ei waith yn nhŷ’r canoniaid o fewn blwyddyn i’r rhyfel olaf.",
        "## Maenorau, Gwenyn a Gwartheg",
        "Mae Trethiad y Pab Nicholas, tua 1291, yn dangos y priordy wrth ei waith. Roedd gan y prior dair maenor â’u tiroedd, "
        "cyfran yn y melinau a chynnyrch y gwenyn, a chadwai’r priordy ddwy ddafad ar hugain a hanner cant o wartheg. Rhoddwyd "
        "ei incwm o dir yn £7 4s 2c.[[cite:bdg-mw-1291]] Tŷ’r mynyddoedd oedd hwn, yn byw ar wartheg ar borfeydd y cymoedd ac ar "
        "fêl blodau’r bryniau. Yn 1379, pan dalodd y clerigwyr dreth y pen, prisiwyd ystadau’r priordy yn esgobaeth Bangor yn "
        "£20 y flwyddyn, a thalodd y prior 10s a’i ddau ganon, John Lloyt ac Eignon ap Meur’, 4c yr un.[[cite:bdg-mw-site]] "
        "Nododd Lewis fod sylfeini adeiladau’r canoniaid wedi’u canfod fwy nag unwaith ar ochr ddeheuol yr "
        "eglwys.[[cite:bdg-lewis]]",
        "## Tân 1283",
        "Cyrhaeddodd rhyfel 1282–83 Eryri ei hun, ac yn 1283, yn ystod ymgyrch Edward I, ysgubodd tân drwy’r priordy. "
        "Dinistriwyd ei siarteri a’i gofnodion, a dyna pam y mae ei hanes cynnar mor anodd ei adrodd.[[cite:bdg-mw-fire]] "
        "Dywedodd yr Esgob Anian o Fangor mai damwain oedd y tân. Ym mis Tachwedd 1284 cydnabu’r prior £50 gan y brenin am "
        "ddifrod y rhyfel, ac ym mis Ebrill 1286 cadarnhaodd Anian siarteri’r priordy a maddau deugain diwrnod o benyd i bawb a "
        "roddai elusen neu gymorth arall i’r canoniaid.[[cite:bdg-mw-fire]] Yn ei lythyr galwodd y tŷ yn ‘briordy Dyffryn y "
        "Santes Fair yn Eryri’, yr enw a ddygai o hynny ymlaen.[[cite:bdg-mw-fire]]",
        "Barn Cadw yw na niweidiwyd yr eglwys ei hun, mae’n debyg, ac mai adeiladau’r canoniaid o’i chwmpas a ailgodwyd wedi "
        "apêl Anian.[[cite:bdg-cadw-church]] Dywedodd Lewis, yn 1849, yn symlach: trwsiwyd y priordy gan Edward I, gyda "
        "chymorth Anian, Esgob Bangor.[[cite:bdg-lewis]]",
        "## Dros Owain Glyndŵr",
        "Pan gododd Owain Glyndŵr dros Gymru, safodd Beddgelert gydag ef. Tua 1406 roedd y prior, Matheus, ymhlith cefnogwyr "
        "Owain, a chyhoeddodd Harri IV ef yn herwr.[[cite:bdg-mw-glyndwr]] Talodd y priordy am ei deyrngarwch mewn blynyddoedd "
        "caled wedyn. Yn 1399 roedd y Pab Boniffas IX eisoes wedi rhoi maddeuant i bawb a roddai elusen at drwsio’i "
        "adeiladau, ac yn 1432 difrododd ail dân yr eglwys. Trodd y prior at Rufain eto, a rhoddodd y Pab Eugenius IV lacio tair "
        "blynedd o benyd i bawb a roddai at y gwaith trwsio.[[cite:bdg-mw-site,bdg-mw-glyndwr]]",
        "Cartref barddoniaeth oedd y dyffryn yn y blynyddoedd hyn. Claddwyd Rhys Goch Eryri, bardd Eryri, a ganai o tua 1385 "
        "hyd 1448 ac a drigai yn ôl traddodiad yn Hafod Garegog yn Nanmor, ym Meddgelert.[[cite:bdg-dwb-rhysgoch]] Canwyd "
        "cywydd i un o’r priorion olaf, Dafydd Conwy, i ofyn march ganddo. Yn 1509 dirwywyd y prior 10s, ac yn 1510 11s, am "
        "golli cabidwl cyffredinol ei urdd, fel priorion Penmon ac Ynys Tudwal ac abad Enlli.[[cite:bdg-mw-site]] Tua 1535 "
        "rhoddodd Valor Ecclesiasticus y brenin incwm y priordy yn £70 3s 8c. Deuai’r cyfan ond £7 6s 8c o’i eglwysi a’i "
        "ddegymau, incwm ysbrydol tŷ a wasanaethai blwyfi’r mynyddoedd.[[cite:bdg-mw-1291]]",
        "## Y Diddymu",
        "Daeth y diwedd yn gynnar. Cymerodd swyddogion y brenin y priordy i’w ddwylo ym mis Mai 1535, ac fe’i diddymwyd ym mis "
        "Ionawr 1536. Roedd tri chanon a naw o ‘wŷr crefyddol’ yn y tŷ bryd hynny.[[cite:bdg-mw-dissol]] Rhoddodd Harri VIII ef "
        "i abaty Benedictaidd Chertsey yn Surrey. Pan gaewyd Chertsey ddwy flynedd yn ddiweddarach, aeth Beddgelert gydag ef i "
        "abaty Bisham yn Berkshire, a sefydlwyd o’r newydd gan y brenin, nes diddymu Bisham yn "
        "1538.[[cite:bdg-mw-dissol,bdg-lewis]] Yn 1540 rhoddwyd tiroedd y priordy i Anne o Cleves yn rhan o’i setliad gan Harri "
        "VIII, ac wedyn aethant i deuluoedd y fro.[[cite:bdg-mw-dissol]] Cofnododd Lewis i Edward VI, yn ail flwyddyn ei "
        "deyrnasiad, roi holl diroedd y priordy yn sir Gaernarfon i Robert a Henry Bodvel.[[cite:bdg-lewis]]",
        "## Eglwys y Santes Fair Heddiw",
        "Goroesodd eglwys y canoniaid hwy a dod yn eglwys blwyf y Santes Fair. Dyddia Cadw y rhan fwyaf o’i gwaith canoloesol i "
        "tua 1220–30, y blynyddoedd pan ddaeth y tŷ yn Awstinaidd, gyda pheth gwaith hŷn, o’r ddeuddegfed ganrif mae’n debyg, "
        "yn ei chornel ogledd-orllewinol.[[cite:bdg-cadw-church]] Yn wal ddwyreiniol y gangell mae gwaith gorau’r priordy: tair "
        "ffenestr fain dal o garreg grut, ‘o uchder anarferol’, yn drawiadol yn y rhan hon o "
        "Eryri.[[cite:bdg-cadw-church,bdg-mw-remains]] Ar ochr ogleddol corff yr eglwys mae arcêd ddeufwa o ddechrau’r "
        "drydedd ganrif ar ddeg yn agor i’r capel gogleddol. Colofnau clystyrog â phennau Seisnig Cynnar sydd i’w philer a’i "
        "hymylon, ac mae gan ei bwâu fowldinau dyfnion o ‘goethder annisgwyl’ yn yr ardal.[[cite:bdg-cadw-church,bdg-mw-remains]] "
        "Saif wal ogleddol y capel ar sylfeini’r wal wreiddiol.[[cite:bdg-mw-remains]] Yn y wal orllewinol, uwchben y porth, "
        "gellir gweld bwa caeedig ffenestr Romanésg o hyd.[[cite:bdg-cadw-church]]",
        "Mae’r eglwys wedi’i hadfer sawl gwaith. Tua 1830 ailgodwyd wal ddeheuol corff yr eglwys a thynnu’r capel gogleddol i "
        "lawr, a gwerthwyd y gwydr canoloesol gwych a’r gwaith coed cerfiedig a welodd Thomas Pennant i dalu am y gwaith. "
        "Agorodd ail adferiad yn 1880 yr arcêd eto a chodi capel gogleddol newydd. Yn 1921 ailddodrefnodd y Parch. Parry y "
        "gangell â chroglen newydd, a chostiodd adferiad olaf yn 1929 £1,000.[[cite:bdg-cadw-church]] Mae’r eglwys wedi’i "
        "rhestru’n Radd II* am ei tharddiad yn eglwys priordy canoloesol ac am ei gwaith da o’r drydedd ganrif ar "
        "ddeg.[[cite:bdg-cadw-church]]",
        "Y tu mewn mae trysorau llai. Yn y pen gorllewinol mae powlen fedyddfaen fach o lechfaen caboledig, ganoloesol efallai, "
        "a gafodd ei thorri wedyn â llythrennau barddol a’r dyddiad 1882. Ar wal ddeheuol corff yr eglwys mae panel derw "
        "cerfiedig er cof am Evan Lloyd o Hafod Lwyfog, a fu farw yn 1678, yn dwyn arfau Owain Gwynedd, y tywysog a enwodd "
        "Lewis yn un o noddwyr cynnar y tŷ.[[cite:bdg-cadw-church,bdg-lewis]] Mae gwydr y ffenestr ddwyreiniol, â golygfeydd "
        "o’r Dioddefaint mewn cylchoedd, yn cofio James Wyatt o Fryn Gwynant.[[cite:bdg-cadw-church]]",
        "## Y Priordy yn y Pentref",
        "Nid oes gan y priordy adfeilion clwysty na neuadd i’w dangos, ac nid oes arno eu hangen. Saif ei eglwys yn ei mynwent "
        "gaerog ar ben lôn yng nghanol y pentref, ac mae cymer yr afonydd, y bont a’r mynyddoedd o gwmpas yr un rhai ag a "
        "adwaenai clerigwyr Gerallt.[[cite:bdg-cadw-church,bdg-mw-remains]] Mae’r eglwys ar agor i ymwelwyr, ac mae bedd Gelert "
        "dafliad carreg i ffwrdd dros y ddôl ger Glaslyn.[[cite:bdg-mw-site,bdg-cadw-grave]]",
        "Ychydig o dai gweddi yng Nghymru sydd â hanes mor hir. Cadwai cymuned o glerigwyr y gwasanaethau yma wrth droed Eryri "
        "cyn oes y tywysogion, a chanmolodd Gerallt hwy am eu cariad. Gwnaeth Llywelyn Fawr hwy’n ganoniaid Awstin, rhoddodd ei "
        "fab a’i wyrion dir iddynt o Eifionydd hyd Fôn, a gwnâi Llywelyn ap Gruffudd ei waith yn eu tŷ. Ailgodasant wedi tân "
        "1283, safodd eu prior gydag Owain Glyndŵr, a phan gaeodd y brenin y priordy aeth ei eglwys i’r plwyf. Mae ffenestri "
        "dwyreiniol tal y canoniaid yn dal i oleuo’r Santes Fair, ac mae’r pentref yn dal i ddwyn enw bedd Gelert.",
        "-> town-beddgelert.html | Beddgelert, y pentref",
        "-> legend-gelert.html | Gelert, ci Llywelyn",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, noddwr y priordy",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, a roddodd dir ym Mhennant Gwernogan",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, a gyfnewidiodd diroedd â’r canoniaid",
        "-> person-owain-gwynedd.html | Owain Gwynedd, noddwr cynnar",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, a gefnogwyd gan y Prior Matheus",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a ddisgrifiodd glerigwyr Eryri",
        "-> place-dinasemrys.html | Dinas Emrys, i fyny’r dyffryn",
        "-> place-aberconwy-abbey.html | Abaty Aberconwy, tŷ Sistersaidd Llywelyn",
        "-> place-enlli.html | Enlli, un o’r ddau dŷ a osododd Anian o flaen Beddgelert",
        "-> place-penmon.html | Penmon, clas arall a ddaeth yn briordy",
        "-> place-ynys-seiriol.html | Ynys Seiriol, tŷ gefell Penmon",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
