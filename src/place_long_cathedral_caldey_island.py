"""Ynys Bŷr, Caldey Island: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "caldey-island" (a new
place, its line in src/places2.py). The Caldey stone has its place on story-stones.html and story-inscribed.html, and
St Dogmaels, the mother house of the priory, its own page, place-st-dogmaels-abbey.html.

New sources, prefix cld- (read 21 Dec 2026): Monastic Wales, site 19 (Caldey) and its event records; the Life of St
Samson in Thomas Taylor's translation (1925, Internet Archive); The Benedictines of Caldey Island (2nd edition, 1912,
Internet Archive); J. O. Westwood, Lapidarium Walliae (1879), on the Caldey stone; the CISP record CALDY/1 (recovered
copy); Emily Pritchard, The History of St Dogmaels Abbey (1907), with the charter, George Owen and Fenton; Cadw's
listed-building reports 5932 (the priory), 17324 (the abbey), 5933 (St David's church) and 5936 (the lighthouse); the
Caldey Island shop's own pages for the chocolate and the lavender scent. Earlier keys copied under cld- names, as the
lead asked: g28-samson-life is the same text as cld-samson-life (different archive copy), g30-dwb-samson ->
cld-dwb-samson, g08-dwb-illtud -> cld-dwb-illtud, m02-gerald-manorbier -> cld-gerald.
Middle way: the priory was founded about 1113-15 (Monastic Wales); Cadw's 1539 for the closing is not used, Monastic
Wales gives the survey of September 1536 and the suppression of 8 April 1537. The move of the Benedictines to Prinknash
is 1928 (Cadw); the sale to the Cistercians 1926 and their settling 1929 (Monastic Wales). Samson's dates are the
Dictionary of Welsh Biography's (bishop in 521, died 565), not the 1912 book's later ones. Piro's death is given
plainly, without the Life's account of how he fell (nothing negative about the figures of Welsh history)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_CADW_BY = ("Cadw, listed-building full report", "Cadw, adroddiad llawn ar adeilad rhestredig")
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_IA = "https://archive.org/details/"

CITES["cld-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Caldey (Priory), also known as Ynys Pyr; with its event records",
    _MW_BY[0], _MW_BY[1],
    "Tironensian, medieval diocese of St Davids, lordship of Pembroke, daughter of St Dogmaels; founded about 1113x15 by "
    "Geva, the mother of Robert fitz Martin, as a dependency of her son’s foundation of St Dogmaels: Henry I granted the "
    "island to Robert, Robert gave it to his widowed mother and she gave it to St Dogmaels; an earlier monastery on the "
    "island, whose early medieval stones are on display; late 12th century, one or two monks; 1381, Philip Fadir, prior "
    "of Caldy, assessed to pay 6s 8d; July 1504, visitation of St Dogmaels and Caldey held in the chapter house at St "
    "Dogmaels, where Prior Nicholas of Caldey said his house was free of debt and in good order; c. 1535, Valor "
    "Ecclesiasticus income £5 10s 11d, and the priory paid St Dogmaels £2 3s 4d a year; one monk on the eve of the "
    "Dissolution; late September 1536, surveyed; 8 April 1537, suppressed with the lesser houses; by 25 October 1538 the "
    "cell had been leased; monastic life renewed in 1906 by Anglican Benedictines, who became Roman Catholics in 1913 "
    "and in 1926 sold the island to Cistercian monks, settled at Caldey since 1929; the medieval church and buildings "
    "survive as the Church of St Mary and St Illtyd and the ‘Old Priory’, with the Prior’s Tower in the north-east "
    "corner; Caldey Island can be visited by the public.",
    "Tironaidd, esgobaeth ganoloesol Tyddewi, arglwyddiaeth Penfro, merch i Landudoch; sefydlwyd tua 1113x15 gan Geva, "
    "mam Robert fitz Martin, yn gell i sefydliad ei mab yn Llandudoch: rhoddodd Harri I yr ynys i Robert, rhoddodd Robert "
    "hi i’w fam weddw a rhoddodd hithau hi i Landudoch; mynachlog gynharach ar yr ynys, y mae ei cherrig o’r oesoedd "
    "canol cynnar i’w gweld; diwedd y 12fed ganrif, un neu ddau fynach; 1381, Philip Fadir, prior Caldy, i dalu 6s 8c; "
    "Gorffennaf 1504, ymweliad â Llandudoch ac Ynys Bŷr yn nhŷ’r cabidwl yn Llandudoch, lle dywedodd y Prior Nicholas fod "
    "ei dŷ yn ddi-ddyled ac mewn trefn dda; tua 1535, incwm yn y Valor Ecclesiasticus £5 10s 11c, a thalai’r priordy £2 "
    "3s 4c y flwyddyn i Landudoch; un mynach ar drothwy’r Diddymu; diwedd Medi 1536, ei arolygu; 8 Ebrill 1537, ei "
    "ddiddymu gyda’r tai llai; erbyn 25 Hydref 1538 roedd y gell ar brydles; adferwyd bywyd mynachaidd yn 1906 gan "
    "Fenedictiaid Anglicanaidd, a ddaeth yn Gatholigion Rhufeinig yn 1913 ac a werthodd yr ynys yn 1926 i fynaich "
    "Sistersaidd, sydd ar yr ynys er 1929; mae’r eglwys a’r adeiladau canoloesol yn goroesi fel Eglwys Fair ac Illtud a’r "
    "‘Hen Briordy’, gyda Thŵr y Prior yn y gornel ogledd-ddwyreiniol; gall y cyhoedd ymweld ag Ynys Bŷr.",
    url="https://www.monasticwales.org/site/19")

CITES["cld-samson-life"] = src(
    "Life of St Samson, trans. Taylor", "Buchedd Samson, cyf. Taylor",
    "The Life of St. Samson of Dol, translated by Thomas Taylor (SPCK, 1925), chapters XX–XXXVI",
    "Thomas Taylor, from the Latin Life written at Dol (Internet Archive)",
    "Thomas Taylor, o’r Fuchedd Ladin a ysgrifennwyd yn Dol (Internet Archive)",
    "There was, not far from Illtud’s monastery, ‘a certain island recently inhabited by one, an eminent man and holy "
    "priest, Piro by name. In this island I too have been’; Illtud, told in a dream, sent Samson there in peace, and Piro, "
    "‘an old man already advanced in years’, received him ‘as if he had the appearance of an angel of God’; Samson worked "
    "with his hands by day, read the Scriptures by night and never slept in a bed; Bishop Dubricius used to spend almost "
    "the whole of the forty days before Easter in that retreat, and made Samson cellarer; when Piro died, all the men of "
    "the monastery with one accord chose Samson to be abbot, and he held the office not more than a year and a half; "
    "after a journey to Ireland he came back on the second day of sailing to ‘that island in which he had previously "
    "dwelt’, where his father Amon and his uncle Umbraphel were living under the rule.",
    "Roedd, heb fod ymhell o fynachlog Illtud, ‘ynys y bu’n byw arni’n ddiweddar ŵr amlwg ac offeiriad sanctaidd o’r enw "
    "Piro. Ar yr ynys hon y bûm innau hefyd’; anfonodd Illtud, wedi breuddwyd, Samson yno mewn heddwch, a derbyniodd "
    "Piro, ‘hen ŵr mewn gwth o oedran’, ef ‘fel petai ag wyneb angel Duw’; gweithiai Samson â’i ddwylo y dydd, darllenai’r "
    "Ysgrythurau y nos ac ni chysgodd erioed mewn gwely; treuliai’r Esgob Dubricius bron y cyfan o’r deugain niwrnod cyn y "
    "Pasg yn y lloches honno, a gwnaeth Samson yn gellerydd; pan fu farw Piro dewisodd holl wŷr y fynachlog yn unfryd "
    "Samson yn abad, a daliodd y swydd ddim mwy na blwyddyn a hanner; wedi taith i Iwerddon daeth yn ôl ar ail ddydd y "
    "fordaith i’r ‘ynys y bu’n byw arni o’r blaen’, lle roedd ei dad Amon a’i ewythr Umbraphel yn byw dan y rheol.",
    url=_IA + "lifeofstsamsonof00sams")

CITES["cld-dwb-samson"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "SAMSON (c. 485 - 565), abbot and bishop",
    "John Williams James, Dictionary of Welsh Biography, National Library of Wales (1959)",
    "John Williams James, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (1959)",
    "Son of Amwn of Dyfed and Anna of Gwent; taught by Illtud from 490 and ordained by Dyfrig; at Pŷr’s monastery he "
    "succeeded Pŷr as abbot; after a visit to Ireland and a time as a hermit near Stackpole Elidr he was consecrated "
    "bishop in 521, then sailed to Cornwall, where he lived some years at Padstow, Southill and Fowey, and went on to "
    "Brittany, where he spent the rest of his life; he signed the decrees of the Frankish bishops in 556 as ‘Samson "
    "peccator episcopus’, and died on 28 July 565.",
    "Mab Amwn o Ddyfed ac Anna o Went; dysgwyd gan Illtud o 490 ac ordeiniwyd gan Ddyfrig; ym mynachlog Pŷr olynodd Bŷr "
    "yn abad; wedi ymweld ag Iwerddon a byw am gyfnod yn feudwy ger Ystagbwll Elidr fe’i cysegrwyd yn esgob yn 521, ac yna "
    "hwyliodd i Gernyw, lle bu’n byw rai blynyddoedd yn Padstow, Southill a Fowey, a mynd ymlaen i Lydaw, lle treuliodd "
    "weddill ei oes; llofnododd benderfyniadau esgobion y Ffranciaid yn 556 fel ‘Samson peccator episcopus’, a bu farw 28 "
    "Gorffennaf 565.",
    url="https://biography.wales/article/s-SAMS-ON0-0485")

CITES["cld-dwb-illtud"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur",
    "Illtud (c. 475 – c. 525), saint and one of the founders of monachism in Britain",
    "Emrys George Bowen, Dictionary of Welsh Biography, National Library of Wales",
    "Emrys George Bowen, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "The Life of Samson, written at Dol about 610, tells how the young Samson was taken to the school of ‘an illustrious "
    "master of the Britons named Eltut’, ‘the most learned of all the Britons’; later Lives show that the school was at "
    "Llantwit Major and that Gildas, Paul Aurelian and David were also his pupils.",
    "Mae Buchedd Samson, a ysgrifennwyd yn Dol tua 610, yn adrodd sut yr aed â’r Samson ifanc i ysgol ‘athro enwog o’r "
    "Brythoniaid o’r enw Eltut’, ‘y mwyaf dysgedig o’r holl Frythoniaid’; dengys bucheddau diweddarach mai yn Llanilltud "
    "Fawr yr oedd yr ysgol a bod Gildas, Pawl Aurelian a Dewi hefyd yn ddisgyblion iddo.",
    url="https://biography.wales/article/s-ILLT-UD0-0475")

CITES["cld-gerald"] = src(
    "Gerald, Itinerary, I.12", "Gerallt, Hynt, I.12",
    "Giraldus Cambrensis, The Itinerary through Wales, book I, chapter 12, in Sir Richard Colt Hoare’s translation "
    "(Everyman’s Library, 1908), pp. 84–5",
    "Gerallt Gymro (Gerald of Wales), translated by Sir Richard Colt Hoare",
    "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare",
    "‘The castle called Maenor Pyrr, that is, the mansion of Pyrrus, who also possessed the island of Chaldey, which the "
    "Welsh call Inys Pyrr’.",
    "‘The castle called Maenor Pyrr, that is, the mansion of Pyrrus, who also possessed the island of Chaldey, which the "
    "Welsh call Inys Pyrr’ (Maenor Pŷr, plasty Pŷr, a ddaliai hefyd ynys Caldey, a elwir gan y Cymry yn Ynys Bŷr).",
    url=_IA + "itinerarythroug00girauoft")

CITES["cld-benedictines"] = src(
    "The Benedictines of Caldey Island, 1912", "The Benedictines of Caldey Island, 1912",
    "The Benedictines of Caldey Island, 2nd edition (Isle of Caldey, 1912): the history of the community and of the "
    "island, pp. 29–58",
    "The Abbey, Isle of Caldey (Internet Archive)", "Yr Abaty, Ynys Bŷr (Internet Archive)",
    "In October 1900 the Rev. W. Done Bushell, owner of Caldey, offered the Brothers the old rooms and church of the "
    "priory, where they stayed fifteen months before Lord Halifax gave them Painsthorpe in Yorkshire; the contract of "
    "sale of Caldey was signed on 20 July 1906 and the freehold conveyed on 29 September 1906; the community arrived from "
    "Painsthorpe on 18 October 1906; the Life of Paul Aurelian says the island once bore the name of Pyrus and in its "
    "writer’s day was called Llan Iltyd, a name found too in the Breton Life of Gildas; the Breton Lives tell how Gildas, "
    "Paul and Samson guarded Illtud’s corn from the sea-birds; Samson abbot for a year and a half before going to Cornwall "
    "and Brittany; the priory church has a leaning tower at the west end; till 1900 the church was a laundry and a malt "
    "house, and the owner restored the chancel; the village church, a quarter of a mile from the priory, was restored in "
    "1838, its round-headed entrance arch found in 1907, and it was re-dedicated to St David on Sunday 11 November 1908; "
    "the new monastery church was begun in January 1909 and dedicated to St Illtyd at Pentecost 1910, a plain church of "
    "Caldey limestone, whitewashed, with a red-tiled roof; Mr J. Coates Carter the architect of the monastery; the island "
    "about one and three-quarter miles long and two-thirds of a mile broad.",
    "Ym mis Hydref 1900 cynigiodd y Parch. W. Done Bushell, perchennog Ynys Bŷr, hen ystafelloedd ac eglwys y priordy i’r "
    "Brodyr, ac yno y buont am bymtheng mis cyn i’r Arglwydd Halifax roi Painsthorpe yn Swydd Efrog iddynt; llofnodwyd y "
    "cytundeb i werthu’r ynys ar 20 Gorffennaf 1906 a throsglwyddwyd y rhydd-ddaliad ar 29 Medi 1906; cyrhaeddodd y gymuned "
    "o Painsthorpe ar 18 Hydref 1906; dywed Buchedd Pawl Aurelian i’r ynys unwaith ddwyn enw Pyrus a’i bod yn nyddiau’r "
    "awdur yn cael ei galw’n Llan Iltyd, enw a geir hefyd ym Muchedd Lydewig Gildas; adroddai’r Bucheddau Llydewig fel y "
    "gwarchododd Gildas, Pawl a Samson ŷd Illtud rhag adar y môr; Samson yn abad am flwyddyn a hanner cyn mynd i Gernyw a "
    "Llydaw; mae gan eglwys y priordy dŵr gogwyddol yn y pen gorllewinol; hyd 1900 roedd yr eglwys yn olchdy ac yn dŷ brag, "
    "ac adferodd y perchennog y gangell; adferwyd eglwys y pentref, chwarter milltir o’r priordy, yn 1838, cafwyd ei bwa "
    "crwn yn 1907, ac fe’i hailgysegrwyd i Ddewi ddydd Sul 11 Tachwedd 1908; dechreuwyd eglwys newydd y fynachlog ym mis "
    "Ionawr 1909 a’i chysegru i Illtud y Sulgwyn 1910, eglwys blaen o galchfaen Ynys Bŷr, wedi’i gwyngalchu, â tho teils "
    "coch; Mr J. Coates Carter oedd pensaer y fynachlog; yr ynys tua milltir a thri chwarter o hyd a dwy ran o dair o "
    "filltir o led.",
    url=_IA + "benedictinesofca00isle")

CITES["cld-westwood"] = src(
    "Westwood, Lapidarium Walliae, 1879", "Westwood, Lapidarium Walliae, 1879",
    "Lapidarium Walliae: the early inscribed and sculptured stones of Wales, pp. 106–108: the Caldy Island stone",
    "J. O. Westwood, Oxford, 1876–79 (Internet Archive)", "J. O. Westwood, Rhydychen, 1876–79 (Internet Archive)",
    "An inscribed slab dug up in the ruins of the priory, later used as a window-sill, and found in 1810 in Mr Kynaston’s "
    "garden; afterwards built into the wall of the chapel on the suggestion of the Rev. Mr Graves; red sandstone, 5¾ feet "
    "high and 16 inches wide, with a plain Latin cross a foot high; reading ‘Et signo crucis in illam finxi rogo omnibus "
    "ambulantibus ibi exorent pro anima Catuoconi’; Westwood judged it no later than the ninth century and possibly as old "
    "as the seventh; oghams along the edges noticed by H. Longueville Jones and Professor Rhys.",
    "Llechen arysgrifenedig a gloddiwyd o adfeilion y priordy, a ddefnyddiwyd wedyn yn sil ffenestr, ac a gafwyd yn 1810 "
    "yng ngardd Mr Kynaston; fe’i codwyd wedyn i mewn i fur y capel ar awgrym y Parch. Mr Graves; tywodfaen coch, 5¾ "
    "troedfedd o uchder ac 16 modfedd o led, â chroes Ladin blaen droedfedd o uchder; darlleniad ‘Et signo crucis in illam "
    "finxi rogo omnibus ambulantibus ibi exorent pro anima Catuoconi’; barnai Westwood nad oedd yn ddiweddarach na’r nawfed "
    "ganrif ac y gallai fod mor hen â’r seithfed; sylwodd H. Longueville Jones a’r Athro Rhys ar ogam ar hyd yr ymylon.",
    url=_IA + "lapidariumwalli00assogoog")

CITES["cld-cisp"] = src(
    "CISP: the Caldey stone", "CISP: carreg Ynys Bŷr",
    "CISP database of early inscribed stones: CALDY/1",
    "University College London (recovered copy)", "Coleg Prifysgol Llundain (copi wedi’i adfer)",
    "Dug up by workmen in 1810; 1.73 by 0.41 metres; used for a time as a window-lintel, then as a garden seat, and "
    "finally set inside the restored priory chapel (Macalister); a large Latin cross on the face and a smaller cross on "
    "each of the other faces; the ogham, along the angles, read by Nash-Williams as MAGL[IA] DUBR[ACUNAS MAQI] …, ‘(the "
    "stone) of Maglia-Dubracunas, son of …’, dated 400–599; the Latin read ET SINGNO CRUCIS IN ILLAM FINGSI ROGO OMNIBUS "
    "AMMULANTIBUS IBI EXORENT PRO ANIMA CATUOCONI.",
    "Fe’i cloddiwyd gan weithwyr yn 1810; 1.73 wrth 0.41 metr; bu’n lintel ffenestr am gyfnod, yna’n sedd yn yr ardd, ac "
    "o’r diwedd fe’i gosodwyd y tu mewn i gapel y priordy wedi’i adfer (Macalister); croes Ladin fawr ar y wyneb a chroes "
    "lai ar bob wyneb arall; yr ogam, ar hyd yr ymylon, yn ôl darlleniad Nash-Williams MAGL[IA] DUBR[ACUNAS MAQI] …, "
    "‘(carreg) Maglia-Dubracunas, fab …’, o 400–599; y Lladin ET SINGNO CRUCIS IN ILLAM FINGSI ROGO OMNIBUS AMMULANTIBUS "
    "IBI EXORENT PRO ANIMA CATUOCONI.",
    url="https://linkedopenogham.github.io/cisp-recovery/cisp/database/stone/caldy_1.html")

CITES["cld-pritchard"] = src(
    "Pritchard, St Dogmaels Abbey, 1907", "Pritchard, Abaty Llandudoch, 1907",
    "The History of St Dogmaels Abbey, together with her cells, Pill, Caldey and Glascareg, and the mother abbey of Tiron, "
    "pp. 45–47, 168–171",
    "Emily M. Pritchard, London, 1907 (Internet Archive)", "Emily M. Pritchard, Llundain, 1907 (Internet Archive)",
    "Robert fitz Martin’s charter: ‘Likewise to the same Monks my mother has granted the island of Pyr which is now "
    "called by another name Caldey which granted to me by my lord the King I had granted to my mother’, with rights of "
    "fishing, milling, wood and the chase; the name Caldey from the Norse kald, cold, and ey, island; George Owen: the "
    "island ‘a mile long, and halfe as broade’, two miles from the mainland opposite Tenby, purchased at the dissolution "
    "by the Bradshaws and later sold to Walter Philpin of Tenby; its ploughs went with horses, the islanders not daring "
    "to keep oxen for fear of pirates; William of Worcester found about thirty houses on the island; Fenton, crossing "
    "from Tenby with Sir Richard Hoare, found the ancient tower of the priory church ‘crowned with a stone spire’ still "
    "entire and the lower apartments vaulted, and read on the stone in Mr Kynaston’s garden ‘orent pro anim caduocani’, pray for the soul of Cadwgan; "
    "in 1907 the island owned by the Rev. W. D. Bushell, lately a master at Harrow School.",
    "Siarter Robert fitz Martin: ‘Likewise to the same Monks my mother has granted the island of Pyr which is now called "
    "by another name Caldey’, gyda hawliau pysgota, melino, coed a hela; daw’r enw Caldey o’r Norseg kald, oer, ac ey, "
    "ynys; George Owen: yr ynys ‘a mile long, and halfe as broade’, ddwy filltir o’r tir mawr gyferbyn â Dinbych-y-pysgod, "
    "a brynwyd adeg y diddymu gan y Bradshawiaid ac a werthwyd wedyn i Walter Philpin o Ddinbych-y-pysgod; aredig â "
    "cheffylau a wnaent, gan nad oedd yr ynyswyr yn meiddio cadw ychen rhag ofn môr-ladron; cafodd William Worcester tua "
    "deg ar hugain o dai ar yr ynys; cafodd Fenton, a groesodd o Ddinbych-y-pysgod gyda Syr Richard Hoare, hen dŵr eglwys "
    "y priordy ‘crowned with a stone spire’ yn gyfan, a darllenodd ar y garreg yng ngardd Mr Kynaston ‘orent pro anim "
    "caduocani’, gweddïwch dros enaid Cadwgan; yn 1907 perchennog yr ynys oedd y Parch. W. D. Bushell, gynt yn athro yn "
    "Ysgol Harrow.",
    url=_IA + "historyofstdogma00prituoft")

CITES["cld-cadw-priory"] = src(
    "Cadw listing", "Rhestru Cadw", "Caldey Priory, including church and monastery remains (listed building 5932, Grade I)",
    _CADW_BY[0], _CADW_BY[1],
    "Robert Fitzmartin, lord of Cemais, was granted the island in 1113, and his mother Geva founded the priory as a cell "
    "of St Dogmaels; one monk recorded in the late 12th century, four in 1402 and six in 1504; the Bradshaws and the "
    "Philpins successive owners; Thomas Kynaston owner from 1798, who built a new house to the north; sold in 1867 to J. "
    "Hawksley, who revived the island’s farming, and in 1897 to the Rev. W. D. Bushell, who restored the priory (T. S. "
    "Cunningham owner 1894–7); the church had had a malt-kiln in the nave and a laundry in the chancel; Bushell sold the "
    "island in 1906 to the Anglican Benedictines but rented the house and priory until his death in 1917; Neil Ludlow’s "
    "analysis: a 13th-century church, the tower, spire and Prior’s Tower added in the 14th century; the west tower 9 "
    "metres high with a stone spire some 5.4 metres high, leaning to the west; the Caldey stone in the nave; a window of "
    "St Illtyd by Dom Bede Bailey, about 1925; graded I as a small medieval priory still keeping its courtyard plan on the "
    "smallest scale.",
    "Rhoddwyd yr ynys i Robert Fitzmartin, arglwydd Cemais, yn 1113, a sefydlodd ei fam Geva y priordy yn gell i "
    "Landudoch; cofnodir un mynach ddiwedd y 12fed ganrif, pedwar yn 1402 a chwech yn 1504; y Bradshawiaid a’r Philpiniaid "
    "yn berchnogion y naill ar ôl y llall; Thomas Kynaston yn berchennog o 1798, a gododd dŷ newydd i’r gogledd; ei "
    "gwerthu yn 1867 i J. Hawksley, a adfywiodd ffermio’r ynys, ac yn 1897 i’r Parch. W. D. Bushell, a adferodd y priordy "
    "(T. S. Cunningham yn berchennog 1894–7); bu odyn frag yng nghorff yr eglwys a golchdy yn y gangell; gwerthodd Bushell "
    "yr ynys yn 1906 i’r Benedictiaid Anglicanaidd ond rhentu’r tŷ a’r priordy hyd ei farw yn 1917; dadansoddiad Neil "
    "Ludlow: eglwys o’r 13eg ganrif, ychwanegu’r tŵr, y meindwr a Thŵr y Prior yn y 14eg ganrif; y tŵr gorllewinol 9 "
    "metr o uchder â meindwr carreg tua 5.4 metr, yn gogwyddo tua’r gorllewin; carreg Ynys Bŷr yng nghorff yr eglwys; "
    "ffenestr Illtud gan Dom Bede Bailey, tua 1925; Gradd I fel priordy canoloesol bychan sy’n dal i gadw cynllun ei gwrt "
    "ar y raddfa leiaf.",
    url=_CADW + "5932")

CITES["cld-cadw-abbey"] = src(
    "Cadw listing", "Rhestru Cadw", "Caldey Abbey (listed building 17324, Grade II*)",
    _CADW_BY[0], _CADW_BY[1],
    "Abbey built 1910–15 to designs by John Coates Carter of Cardiff for the first community of Anglican monks, "
    "established in 1896 by B. F. Carlyle, who took the name Dom Aelred; the community first came to Caldey in 1901–2, "
    "invited by the owner, the Rev. W. D. Bushell, and bought the island in 1906; a row of cottages built in 1907, the "
    "chapel (the present abbey church) added in 1909–10, the chapter house in 1910, the ranges around a cloister planned "
    "in 1911, work finished about 1915; building stopped in 1913 when the monks were received into the Roman church; "
    "£68,014 17s 10d spent by 1913, including buying the island; the community moved to Prinknash, Gloucestershire, in "
    "1928, and the island was bought by the Reformed Cistercian community of Chimay, Belgium; a fire on 25 September 1940 "
    "gutted the abbey church, restored in 1951; the monastery raised to the status of an abbey in 1959; whitewashed "
    "roughcast walls and red tiled roofs; ‘the most important complex of buildings built in Wales influenced by the Arts "
    "and Crafts movement of the early C20’.",
    "Abaty a godwyd 1910–15 i gynlluniau John Coates Carter o Gaerdydd i’r gymuned gyntaf erioed o fynaich Anglicanaidd, "
    "a sefydlwyd yn 1896 gan B. F. Carlyle, a gymerodd yr enw Dom Aelred; daeth y gymuned i Ynys Bŷr gyntaf yn 1901–2, ar "
    "wahoddiad y perchennog, y Parch. W. D. Bushell, a phrynu’r ynys yn 1906; rhes o fythynnod yn 1907, y capel (eglwys "
    "bresennol yr abaty) yn 1909–10, tŷ’r cabidwl yn 1910, y rhesi o gwmpas clwysty wedi’u cynllunio yn 1911, y gwaith ar "
    "ben tua 1915; peidiodd yr adeiladu yn 1913 pan dderbyniwyd y mynaich i’r eglwys Rufeinig; gwariwyd £68,014 17s 10c "
    "erbyn 1913, gan gynnwys prynu’r ynys; symudodd y gymuned i Prinknash, Swydd Gaerloyw, yn 1928, a phrynwyd yr ynys gan "
    "gymuned Sistersiaid Diwygiedig Chimay, Gwlad Belg; tân ar 25 Medi 1940 a ddifrododd eglwys yr abaty, a adferwyd yn "
    "1951; dyrchafu’r fynachlog yn abaty yn 1959; muriau garw wedi’u gwyngalchu a thoeau teils coch; y casgliad pwysicaf o "
    "adeiladau yng Nghymru dan ddylanwad mudiad y Celfyddydau a Chrefftau ar ddechrau’r 20fed ganrif.",
    url=_CADW + "17324")

CITES["cld-cadw-stdavid"] = src(
    "Cadw listing", "Rhestru Cadw", "Church of Saint David, Caldey Island (listed building 5933, Grade II*)",
    _CADW_BY[0], _CADW_BY[1],
    "Medieval church restored in 1838, 1900 and 1925 according to inscriptions in the porch; its plan of short nave and "
    "short chancel suggests a 12th- or early 13th-century date; the 1925 work by J. Coates Carter; the nave some 9 metres "
    "square with walls some 90 centimetres thick; the west door uncovered in 1907, possibly Norman; stained glass by Dom "
    "Theodore Baily; a big ashlar font by Eric Gill; a rood with the Crucifixion, St Mary and St John carved in "
    "Oberammergau.",
    "Eglwys ganoloesol a adferwyd yn 1838, 1900 a 1925 yn ôl arysgrifau yn y porth; mae cynllun ei chorff byr a’i changell "
    "fer yn awgrymu’r 12fed ganrif neu ddechrau’r 13eg; gwaith 1925 gan J. Coates Carter; y corff tua 9 metr wrth 9 metr a’r "
    "muriau tua 90 centimetr o drwch; y drws gorllewinol a ddatgelwyd yn 1907, Normanaidd o bosibl; gwydr lliw gan Dom "
    "Theodore Baily; bedyddfaen mawr o gerrig nadd gan Eric Gill; crog â’r Croeshoeliad, Mair ac Ioan wedi’u cerfio yn "
    "Oberammergau.",
    url=_CADW + "5933")

CITES["cld-cadw-light"] = src(
    "Cadw listing", "Rhestru Cadw", "Lighthouse with adjoining former keepers’ cottages, Caldey (listed building 5936)",
    _CADW_BY[0], _CADW_BY[1],
    "A painted plaque records ‘Erected A.D. 1828 by the Corporation of Trinity House and light exhibited for the benefit "
    "of navigation, January 26th 1829’; engineered and built by Joseph Nelson of Leeds; the lantern probably a "
    "replacement of 1875.",
    "Cofnoda plac wedi’i baentio iddo gael ei godi yn 1828 gan Gorfforaeth Trinity House a’r golau’n cael ei ddangos er "
    "lles morwyr ar 26 Ionawr 1829; fe’i peiriannwyd a’i godi gan Joseph Nelson o Leeds; mae’r llusern yn un newydd, o "
    "1875 yn ôl pob tebyg.",
    url=_CADW + "5936")

CITES["cld-shop-choc"] = src(
    "Caldey Island shop", "Siop Ynys Bŷr", "Caldey Island chocolate bars",
    "Caldey Island online shop", "Siop ar-lein Ynys Bŷr",
    "Original recipe Abbot’s Kitchen handmade Welsh chocolate, handmade and hand-wrapped in the Chocolate Factory on "
    "Caldey Island.",
    "Siocled Cymreig Abbot’s Kitchen o’r rysáit wreiddiol, wedi’i wneud a’i lapio â llaw yn y Ffatri Siocled ar Ynys Bŷr.",
    url="https://www.caldeyislandonlineshop.com/product/-caldey-island-chocolate-bars/374")

CITES["cld-shop-lavender"] = src(
    "Caldey Island shop", "Siop Ynys Bŷr", "Caldey Island lavender eau de toilette",
    "Caldey Island online shop", "Siop ar-lein Ynys Bŷr",
    "The production of ‘Island Lavender’ has restarted on Caldey Island, to be bought online or in the island shop.",
    "Mae cynhyrchu ‘Island Lavender’ wedi ailddechrau ar Ynys Bŷr, i’w brynu ar-lein neu yn siop yr ynys.",
    url="https://www.caldeyislandonlineshop.com/product/caldey-island-lavender-eau-de-toilette-100ml/566")


LONG["caldey-island"] = dict(
    en=[
        "Caldey Island, called Ynys Bŷr in Cymraeg, lies off Tenby, two miles across the water from the town. It is one of "
        "the holy islands of Wales. Here Pŷr kept his monastery, and here Samson of Dyfed was abbot before he sailed for "
        "Cornwall and Brittany. Monks of Tiron prayed here for four hundred years, a stone carved for the Cymry (the "
        "Welsh) still stands in their church, and monks live and work on the island to this day.[[cite:cld-dwb-samson,cld-mw-site,cld-pritchard]]",
        "|| Cymraeg name | Ynys Bŷr, the island of Pŷr[[cite:cld-gerald,cld-pritchard]]",
        "|| First abbots | Pŷr, then Samson[[cite:cld-dwb-samson,cld-samson-life]]",
        "|| Priory founded | About 1113–15, by Geva, mother of Robert fitz Martin[[cite:cld-mw-site]]",
        "|| Mother house | St Dogmaels Abbey[[cite:cld-mw-site]]",
        "|| Priory closed | 8 April 1537[[cite:cld-mw-site]]",
        "|| Monks again | 1906, Benedictines; Cistercians since 1929[[cite:cld-benedictines,cld-mw-site]]",
        "|| Abbey built | 1910–15, by John Coates Carter[[cite:cld-cadw-abbey]]",
        "## The Island of Pŷr",
        "The island is small: about one and three-quarter miles long and two-thirds of a mile broad, with limestone on the "
        "side that faces Tenby and red sandstone to the south.[[cite:cld-benedictines]] Gerald of Wales, born across the bay "
        "at Manorbier, explained both names together. Manorbier was Maenor Pŷr, the manor of Pŷr, and the same Pŷr, he "
        "wrote, held the island of Caldey, ‘which the Welsh call Inys Pyrr’.[[cite:cld-gerald]] The English name came from "
        "the sea-going Norsemen: kald, cold, and ey, island.[[cite:cld-pritchard]] The Cymraeg name is older, and it keeps "
        "the name of a holy man of the sixth century.",
        "## Samson, Abbot of the Island",
        "The oldest account of Pŷr is in the Life of St Samson, written in Brittany and taken by its author from men who "
        "had known the saint. Samson was the son of Amon of Dyfed and Anna of Gwent, and he was trained in the school of "
        "Illtud at Llantwit Major, ‘the most learned of all the Britons’.[[cite:cld-dwb-samson,cld-dwb-illtud]] The young "
        "monk wanted a stricter life, and the Life tells where he found it. Not far from Illtud’s monastery lay ‘a certain "
        "island recently inhabited by one, an eminent man and holy priest, Piro by name’. Then the writer adds a line of his "
        "own: ‘In this island I too have been.’[[cite:cld-samson-life]]",
        "Illtud, told in a dream to let Samson go where God led him, sent him to the island in peace. Pŷr, ‘an old man "
        "already advanced in years’, received him ‘as if he had the appearance of an angel of God’. On the island Samson "
        "worked with his hands all day and spent the nights reading and writing the Scriptures, and he never slept in a "
        "bed.[[cite:cld-samson-life]]",
        "Dyfrig, the great bishop of the south-east, knew the island well. The Life says that it was his custom to spend "
        "almost the whole of the forty days before Easter in that retreat. There he met Samson, his father and his uncle, "
        "and he made Samson cellarer of the monastery, the keeper of its stores.[[cite:cld-samson-life]] When Pŷr died, "
        "all the men of the monastery with one accord chose Samson to be their abbot. He ruled them for not more than a "
        "year and a half, and the Life says he trained the brothers gently to the rule.[[cite:cld-samson-life]]",
        "From the island Samson went to Ireland, and he came home by sea to ‘that island in which he had previously "
        "dwelt’, where his father Amon and his uncle Umbraphel were now living as monks.[[cite:cld-samson-life]] He was "
        "consecrated bishop in AD 521, then sailed to Cornwall and on to Brittany, where he founded the monastery of Dol. "
        "He signed the decrees of the Frankish bishops in AD 556 as ‘Samson peccator episcopus’, Samson the sinner, bishop, "
        "and he died on 28 July AD 565.[[cite:cld-dwb-samson]] A boy of Dyfed, trained by Illtud and made abbot on Ynys "
        "Bŷr, sat among the bishops of the Franks.",
        "## Illtud and the Breton Lives",
        "Brittany remembered the island too. The Life of Paul Aurelian, another pupil of Illtud, says that the island "
        "once bore the name of Pŷr and that in its writer’s day it was called Llan Illtud, Illtud’s church, a name found "
        "also in the Breton Life of Gildas.[[cite:cld-benedictines]] The Breton Lives tell how three of Illtud’s pupils, "
        "Gildas, Paul and Samson, were set to guard his corn against the sea-birds, and how, in answer to their prayer, "
        "they drove the birds like sheep towards the monastery.[[cite:cld-benedictines]] Three founders of the church of "
        "Brittany stand in that story, and the Cymraeg name of the island stands with them.",
        "## The Caldey Stone",
        "The early monastery left its own record in stone. About 1810 workmen dug up a slab of red sandstone in the "
        "ruins of the priory. It had served as a window-sill and a lintel, and then as a seat in the garden of Thomas "
        "Kynaston, the owner of the island, before it was set inside the restored priory church, where it stands "
        "today.[[cite:cld-westwood,cld-cisp]] It is about 1.7 metres long, and it carries two inscriptions from two "
        "different ages.[[cite:cld-cisp]]",
        "The older is in ogham, the alphabet of strokes cut along the edges of the stone. Nash-Williams read it as "
        "MAGLIA DUBRACUNAS MAQI, ‘(the stone) of Maglia-Dubracunas, son of…’, and dated it to the fifth or sixth "
        "century.[[cite:cld-cisp]] The younger is in Latin, under a plain cross cut on the face of the stone:",
        "> ET SINGNO CRUCIS IN ILLAM FINGSI ROGO OMNIBUS AMMULANTIBUS IBI EXORENT PRO ANIMA CATUOCONI | The Caldey stone",
        "‘And by the sign of the cross which I have fashioned on this stone, I ask all who walk here to pray for the soul "
        "of Catuoconus.’ Catuoconus is Cadwgan. J. O. Westwood, who read every letter from a rubbing, judged the Latin to be "
        "no later than the ninth century and possibly as old as the seventh.[[cite:cld-westwood,cld-cisp]] Richard Fenton, "
        "who crossed from Tenby with Sir Richard Colt Hoare, read the same words on the stone in the garden: pray for the "
        "soul of Cadwgan.[[cite:cld-pritchard]] One stone, cut first for a man with an ogham name and then for a Cymro "
        "with a Latin prayer, carries the early church of Dyfed across several hundred years.",
        "## Geva’s Gift to St Dogmaels",
        "After the Normans came into Dyfed, Henry I granted the island to Robert fitz Martin, lord of Cemais, in 1113. "
        "Robert gave it to his widowed mother, Geva, and she gave it to the abbey her son was founding at St Dogmaels, on "
        "the Teifi.[[cite:cld-cadw-priory,cld-mw-site]] Robert’s own charter confirms the gift in the old name: ‘my mother "
        "has granted the island of Pyr which is now called by another name Caldey’, with the rights of fishing, milling, "
        "wood and the chase.[[cite:cld-pritchard]]",
        "St Dogmaels belonged to the order of Tiron, reformed Benedictines whose mother house stood in France. Geva’s "
        "gift became a priory of St Dogmaels about 1113–15, one of its three daughter houses with Pill on Milford Haven "
        "and Glascarreg in Ireland.[[cite:cld-mw-site]] It was always small. In the late twelfth century there were only "
        "one or two monks; in 1402 there were four, and in 1504 six.[[cite:cld-mw-site,cld-cadw-priory]]",
        "Richard Fenton, who visited in the time of Thomas Kynaston, found the old buildings still standing as part of the house: the ancient tower of the priory church ‘crowned with a stone spire’ was entire, the lower rooms were vaulted, and the kitchen, once the monks’ refectory, had a curious arched roof.[[cite:cld-pritchard]] The Prior’s Tower keeps its vaulted basement, about 4.6 metres square, and the little loopholed turret on its north-east corner was the garderobe.[[cite:cld-cadw-priory]]",
        "## The Old Priory and St Illtud’s Church",
        "The buildings of the Tironian monks still stand around a tiny courtyard, south of the abbey: a church on the "
        "south side, a gatehouse on the west, a range on the east and a small fortified tower at the north-east corner, "
        "the Prior’s Tower.[[cite:cld-cadw-priory,cld-mw-site]] The church was built in the thirteenth century, and in "
        "the fourteenth its west tower and the Prior’s Tower were added.[[cite:cld-cadw-priory]] The tower is 9 metres "
        "high and wears a stone spire about 5.4 metres high, and the spire leans to the west. Cadw lists the whole group "
        "at Grade I, as a small medieval priory that still keeps its courtyard plan on the smallest "
        "scale.[[cite:cld-cadw-priory]] Monastic Wales names the church for St Mary and St Illtud; inside, beside the "
        "Caldey stone, a window by Dom Bede Bailey shows Illtud himself.[[cite:cld-mw-site,cld-cadw-priory]]",
        "The records give glimpses of the priors. In 1381 Philip Fadir, prior of Caldey, was assessed for a tax of 6s 8d. "
        "In July 1504, when the see of St Davids was vacant, the archbishop’s visitors sat in the chapter house at St "
        "Dogmaels, and Prior Nicholas of Caldey told them that his house was free of debt and in good "
        "order.[[cite:cld-mw-site]] William of Worcester, in the fifteenth century, counted about thirty houses on the "
        "island.[[cite:cld-pritchard]]",
        "## Closed by the King",
        "In the king’s survey of about 1535, the Valor Ecclesiasticus, the priory had an income of £5 10s 11d, and it "
        "paid its mother house £2 3s 4d a year. By then there was only one monk on the island. The king’s men surveyed "
        "the priory late in September 1536, and it was closed with the lesser houses on 8 April 1537; by October 1538 it "
        "had been leased.[[cite:cld-mw-site]]",
        "## The Island in Lay Hands",
        "The island passed to the Bradshaw family, who bought St Dogmaels at the dissolution. George Owen of Henllys, "
        "writing of Pembrokeshire in Elizabeth’s reign, described it as about a mile long and half as broad, two miles "
        "from the mainland opposite Tenby, and very fertile. Its ploughs went with horses, he wrote, because the people "
        "dared not keep oxen for fear of pirates. A later John Bradshaw sold it to Walter Philpin of "
        "Tenby.[[cite:cld-pritchard,cld-cadw-priory]] The church became a farmhouse, with a malt-kiln in the nave and a "
        "laundry in the chancel. From 1798 Thomas Kynaston owned the island and built a new house to the north of the "
        "priory, and in 1867 J. Hawksley bought it and revived its farming.[[cite:cld-cadw-priory]]",
        "In 1897 the island was bought by the Rev. W. D. Bushell, lately a master at Harrow School, and he restored the "
        "old priory church.[[cite:cld-cadw-priory,cld-pritchard]] In October 1900 he wrote to a small community of "
        "Anglican Benedictine monks and offered them the old rooms and church of the priory. They stayed fifteen months "
        "before Lord Halifax gave them a home at Painsthorpe in Yorkshire.[[cite:cld-benedictines]]",
        "## Aelred Carlyle and the Benedictines",
        "That community had been founded in 1896 by B. F. Carlyle, who took the name Dom Aelred, as the first community "
        "of Anglican monks ever established.[[cite:cld-cadw-abbey]] At the end of 1905 they heard that Caldey could be "
        "theirs. The contract of sale was signed on 20 July 1906, the island was conveyed to the community on 29 "
        "September 1906, and on 18 October the monks arrived from Painsthorpe.[[cite:cld-benedictines]] After almost four "
        "hundred years, the island had monks again.",
        "They began at once to build. A row of cottages went up in 1907. In January 1909 work began on a chapel, and at "
        "Pentecost 1910 Abbot Aelred dedicated it to St Illtud: a plain church of Caldey limestone, whitewashed, with a "
        "red-tiled roof.[[cite:cld-benedictines,cld-cadw-abbey]] Their architect was John Coates Carter of Cardiff, and "
        "around the church he raised a whole monastery between 1910 and 1915, with a chapter house, an abbot’s house and "
        "a cloister, a refectory under an open timber roof and an octagonal kitchen with a spired lantern.[[cite:cld-cadw-abbey]] "
        "Cadw calls the abbey ‘the most important complex of buildings built in Wales influenced by the Arts and Crafts "
        "movement of the early C20’. It cost £68,014 17s 10d by 1913, including the purchase of the "
        "island.[[cite:cld-cadw-abbey]]",
        "In 1913 the monks were received into the Roman Catholic Church, and building stopped.[[cite:cld-cadw-abbey,cld-mw-site]] "
        "The debts grew. In 1926 the island was sold to Cistercian monks, and in 1928 the Benedictines moved to Prinknash "
        "in Gloucestershire, where some of the Caldey treasures are still kept.[[cite:cld-mw-site,cld-cadw-abbey]]",
        "## The Cistercians of Chimay",
        "The new owners were the Reformed Cistercians of Chimay in Belgium, and their monks settled on the island in "
        "1929.[[cite:cld-cadw-abbey,cld-mw-site]] So the white monks, who had once filled Wales with their abbeys under "
        "the Welsh princes, came back to a Welsh island. On 25 September 1940 a fire gutted the abbey church; it was "
        "restored in 1951, and in 1959 the monastery was raised to the rank of an abbey.[[cite:cld-cadw-abbey]]",
        "## St David’s Church and the Lighthouse",
        "A quarter of a mile from the priory stands the village church. Its short nave and short chancel point to the "
        "twelfth or early thirteenth century, and its walls are some 90 centimetres thick.[[cite:cld-cadw-stdavid,cld-benedictines]] "
        "It was restored in 1838, again in 1900, and in 1925 by Coates Carter. In 1907 the monks uncovered a round-headed "
        "arch at its west door, and on Sunday 11 November 1908 they dedicated the church to St David, the patron saint of "
        "Wales.[[cite:cld-cadw-stdavid,cld-benedictines]] Inside are a great stone font by Eric Gill and windows by Dom "
        "Theodore Baily.[[cite:cld-cadw-stdavid]]",
        "On the high ground to the south stands the lighthouse. A painted plaque records that it was ‘Erected A.D. 1828 by "
        "the Corporation of Trinity House’, and its light first shone on 26 January 1829. It was built by Joseph Nelson of "
        "Leeds.[[cite:cld-cadw-light]]",
        "## Caldey Today",
        "Boats cross from Tenby, and visitors walk the island’s lanes between the white abbey, the village, St David’s "
        "church and the old priory.[[cite:cld-mw-site]] The monks still work for their living. Abbot’s Kitchen chocolate is "
        "made and wrapped by hand in the chocolate factory on the island, and its lavender scent, ‘Island Lavender’, is "
        "made on Caldey again.[[cite:cld-shop-choc,cld-shop-lavender]] In the little church of the old priory, the stone "
        "that asks all who walk there to pray for Catuoconus is still in its place.[[cite:cld-cisp,cld-cadw-priory]]",
        "Few places in Wales have kept their purpose for so long. Pŷr gave the island his name, Samson was abbot there "
        "before he became a bishop of Brittany, and Dyfrig kept his Lent on its shore. The monks of Tiron raised their "
        "small priory and its leaning spire, the king closed it, and the island became a farm. Then the monks came back, "
        "first the Benedictines with their white Arts and Crafts abbey, then the Cistercians, and the bells of Ynys Bŷr "
        "still ring across the water to Tenby.",
        "-> place-st-dogmaels-abbey.html | St Dogmaels Abbey, the mother house of the priory",
        "-> person-samson.html | Samson, abbot of the island and bishop of Dol",
        "-> person-illtud.html | Illtud, Samson’s teacher",
        "-> person-dyfrig.html | Dyfrig, who kept his Lent on the island",
        "-> person-pol.html | Paul Aurelian, Illtud’s pupil",
        "-> person-gildas.html | Gildas, another of Illtud’s pupils",
        "-> story-stones.html | The early inscribed stones of Wales",
        "-> story-inscribed.html | Every inscribed stone, county by county",
        "-> story-brittany.html | Brittany and the saints from Wales",
        "-> place-llanilltud.html | Llantwit Major, Illtud’s school",
        "-> town-tenby.html | Tenby, across the water",
        "-> town-manorbier.html | Manorbier, the manor of Pŷr",
        "-> person-gerallt-gymro.html | Gerald of Wales, who explained the island’s name",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Mae Ynys Bŷr, Caldey yn Saesneg, yn y môr gyferbyn â Dinbych-y-pysgod, ddwy filltir dros y dŵr o’r dref. Mae’n un "
        "o ynysoedd sanctaidd Cymru. Yma y cadwodd Pŷr ei fynachlog, ac yma y bu Samson o Ddyfed yn abad cyn hwylio i Gernyw "
        "a Llydaw. Bu mynaich Tiron yn gweddïo yma am bedwar can mlynedd, mae carreg a gerfiwyd i’r Cymry yn dal i sefyll yn "
        "eu heglwys, ac mae mynaich yn byw ac yn gweithio ar yr ynys hyd heddiw.[[cite:cld-dwb-samson,cld-mw-site,cld-pritchard]]",
        "|| Enw Saesneg | Caldey[[cite:cld-pritchard]]",
        "|| Abadau cyntaf | Pŷr, yna Samson[[cite:cld-dwb-samson,cld-samson-life]]",
        "|| Sefydlu’r priordy | Tua 1113–15, gan Geva, mam Robert fitz Martin[[cite:cld-mw-site]]",
        "|| Mam-dŷ | Abaty Llandudoch[[cite:cld-mw-site]]",
        "|| Cau’r priordy | 8 Ebrill 1537[[cite:cld-mw-site]]",
        "|| Mynaich eto | 1906, Benedictiaid; Sistersiaid er 1929[[cite:cld-benedictines,cld-mw-site]]",
        "|| Codi’r abaty | 1910–15, gan John Coates Carter[[cite:cld-cadw-abbey]]",
        "## Ynys Pŷr",
        "Ynys fechan yw hi: tua milltir a thri chwarter o hyd a dwy ran o dair o filltir o led, â chalchfaen ar yr ochr sy’n "
        "wynebu Dinbych-y-pysgod a thywodfaen coch i’r de.[[cite:cld-benedictines]] Esboniodd Gerallt Gymro, a aned yr ochr "
        "draw i’r bae ym Maenorbŷr, y ddau enw gyda’i gilydd. Maenor Pŷr oedd Maenorbŷr, ac roedd yr un Pŷr, meddai, yn "
        "dal ynys Caldey, ‘a elwir gan y Cymry yn Ynys Bŷr’.[[cite:cld-gerald]] O iaith y Llychlynwyr, morwyr y gogledd, y "
        "daeth yr enw Saesneg: kald, oer, ac ey, ynys.[[cite:cld-pritchard]] Mae’r enw Cymraeg yn hŷn, ac mae’n cadw enw "
        "gŵr sanctaidd o’r chweched ganrif.",
        "## Samson, Abad yr Ynys",
        "Mae’r hanes hynaf am Bŷr ym Muchedd Sant Samson, a ysgrifennwyd yn Llydaw gan awdur a gafodd ei wybodaeth gan "
        "wŷr a adwaenai’r sant. Mab Amon o Ddyfed ac Anna o Went oedd Samson, ac fe’i hyfforddwyd yn ysgol Illtud yn "
        "Llanilltud Fawr, ‘y mwyaf dysgedig o’r holl Frythoniaid’.[[cite:cld-dwb-samson,cld-dwb-illtud]] Roedd y mynach "
        "ifanc am fyw bywyd llymach, ac mae’r Fuchedd yn dweud ble y cafodd ef. Heb fod ymhell o fynachlog Illtud roedd "
        "‘ynys y bu’n byw arni’n ddiweddar ŵr amlwg ac offeiriad sanctaidd o’r enw Piro’. Yna mae’r awdur yn ychwanegu "
        "llinell o’i eiddo’i hun: ‘Ar yr ynys hon y bûm innau hefyd.’[[cite:cld-samson-life]]",
        "Wedi i freuddwyd ddweud wrtho am adael i Samson fynd lle bynnag y’i harweiniai Duw, anfonodd Illtud ef i’r ynys mewn "
        "heddwch. Derbyniodd Pŷr, ‘hen ŵr mewn gwth o oedran’, ef ‘fel petai ag wyneb angel Duw’. Ar yr ynys gweithiai "
        "Samson â’i ddwylo drwy’r dydd a threuliai’r nosau’n darllen ac yn ysgrifennu’r Ysgrythurau, ac ni chysgodd erioed "
        "mewn gwely.[[cite:cld-samson-life]]",
        "Roedd Dyfrig, esgob mawr y de-ddwyrain, yn adnabod yr ynys yn dda. Dywed y Fuchedd mai ei arfer oedd treulio bron y "
        "cyfan o’r deugain niwrnod cyn y Pasg yn y lloches honno. Yno y cyfarfu â Samson, ei dad a’i ewythr, a gwnaeth "
        "Samson yn gellerydd y fynachlog, ceidwad ei storfeydd.[[cite:cld-samson-life]] Pan fu farw Pŷr, dewisodd holl wŷr "
        "y fynachlog yn unfryd Samson yn abad arnynt. Bu’n eu llywodraethu am ddim mwy na blwyddyn a hanner, ac mae’r "
        "Fuchedd yn dweud iddo hyfforddi’r brodyr yn dyner yn y rheol.[[cite:cld-samson-life]]",
        "O’r ynys aeth Samson i Iwerddon, a daeth adref dros y môr i’r ‘ynys y bu’n byw arni o’r blaen’, lle roedd ei dad "
        "Amon a’i ewythr Umbraphel bellach yn byw fel mynaich.[[cite:cld-samson-life]] Fe’i cysegrwyd yn esgob yn 521 OC, "
        "ac yna hwyliodd i Gernyw ac ymlaen i Lydaw, lle sefydlodd fynachlog Dol. Llofnododd benderfyniadau esgobion y "
        "Ffranciaid yn 556 OC fel ‘Samson peccator episcopus’, Samson y pechadur, esgob, a bu farw ar 28 Gorffennaf 565 "
        "OC.[[cite:cld-dwb-samson]] Eisteddodd bachgen o Ddyfed, a hyfforddwyd gan Illtud ac a wnaed yn abad Ynys Bŷr, "
        "ymhlith esgobion y Ffranciaid.",
        "## Illtud a’r Bucheddau Llydewig",
        "Cofiodd Llydaw yr ynys hefyd. Dywed Buchedd Pawl Aurelian, disgybl arall i Illtud, i’r ynys unwaith ddwyn enw Pŷr "
        "a’i bod yn nyddiau’r awdur yn cael ei galw’n Llan Illtud, enw a geir hefyd ym Muchedd Lydewig "
        "Gildas.[[cite:cld-benedictines]] Mae’r Bucheddau Llydewig yn adrodd sut y rhoddwyd tri o ddisgyblion Illtud, "
        "Gildas, Pawl a Samson, i warchod ei ŷd rhag adar y môr, a sut, mewn ateb i’w gweddi, y gyrasant yr adar fel defaid "
        "tua’r fynachlog.[[cite:cld-benedictines]] Mae tri o sylfaenwyr eglwys Llydaw yn y stori honno, ac enw Cymraeg "
        "yr ynys yn sefyll gyda hwy.",
        "## Carreg Ynys Bŷr",
        "Gadawodd y fynachlog gynnar ei chofnod ei hun mewn carreg. Tua 1810 cloddiodd gweithwyr lechen o dywodfaen coch o "
        "adfeilion y priordy. Bu’n sil ffenestr ac yn lintel, ac yna’n sedd yng ngardd Thomas Kynaston, perchennog yr ynys, "
        "cyn ei gosod y tu mewn i eglwys y priordy wedi’i hadfer, lle mae’n sefyll heddiw.[[cite:cld-westwood,cld-cisp]] Mae "
        "tua 1.7 metr o hyd, ac mae arni ddwy arysgrif o ddau gyfnod gwahanol.[[cite:cld-cisp]]",
        "Mae’r hynaf mewn ogam, yr wyddor o linellau byr a dorrwyd ar hyd ymylon y garreg. Darllenodd Nash-Williams hi fel "
        "MAGLIA DUBRACUNAS MAQI, ‘(carreg) Maglia-Dubracunas, fab…’, a’i dyddio i’r bumed neu’r chweched "
        "ganrif.[[cite:cld-cisp]] Mae’r ieuengaf mewn Lladin, dan groes blaen a naddwyd ar wyneb y garreg:",
        "> ET SINGNO CRUCIS IN ILLAM FINGSI ROGO OMNIBUS AMMULANTIBUS IBI EXORENT PRO ANIMA CATUOCONI | Carreg Ynys Bŷr",
        "‘A thrwy arwydd y groes a luniais ar y garreg hon, gofynnaf i bawb sy’n cerdded yma weddïo dros enaid Catuoconus.’ "
        "Cadwgan yw Catuoconus. Barnai J. O. Westwood, a ddarllenodd bob llythyren o rwbiad, nad oedd y Lladin yn "
        "ddiweddarach na’r nawfed ganrif ac y gallai fod mor hen â’r seithfed.[[cite:cld-westwood,cld-cisp]] Darllenodd "
        "Richard Fenton, a groesodd o Ddinbych-y-pysgod gyda Syr Richard Colt Hoare, yr un geiriau ar y garreg yn yr ardd: "
        "gweddïwch dros enaid Cadwgan.[[cite:cld-pritchard]] Mae un garreg, a naddwyd yn gyntaf i ŵr ag enw ogam ac yna i "
        "Gymro â gweddi Ladin, yn cario eglwys gynnar Dyfed ar draws sawl canrif.",
        "## Rhodd Geva i Landudoch",
        "Wedi i’r Normaniaid ddod i Ddyfed, rhoddodd Harri I yr ynys i Robert fitz Martin, arglwydd Cemais, yn 1113. "
        "Rhoddodd Robert hi i’w fam weddw, Geva, a rhoddodd hithau hi i’r abaty yr oedd ei mab yn ei sefydlu yn Llandudoch, "
        "ar lan Teifi.[[cite:cld-cadw-priory,cld-mw-site]] Mae siarter Robert ei hun yn cadarnhau’r rhodd dan yr hen enw: "
        "rhoddodd ei fam i’r mynaich ‘ynys Pyr, a elwir yn awr wrth enw arall, Caldey’, gyda’r hawl i bysgota, i felino, i "
        "goed ac i hela.[[cite:cld-pritchard]]",
        "Perthynai Llandudoch i urdd Tiron, Benedictiaid diwygiedig a’u mam-dŷ yn Ffrainc. Daeth rhodd Geva yn briordy i "
        "Landudoch tua 1113–15, yn un o’i thri merch-dŷ gyda Pill ar Aberdaugleddau a Glascarreg yn "
        "Iwerddon.[[cite:cld-mw-site]] Bach fu erioed. Ddiwedd y ddeuddegfed ganrif nid oedd ond un neu ddau fynach; yn 1402 "
        "roedd pedwar, ac yn 1504 chwech.[[cite:cld-mw-site,cld-cadw-priory]]",
        "Cafodd Richard Fenton, a ymwelodd yn amser Thomas Kynaston, yr hen adeiladau’n dal i sefyll yn rhan o’r tŷ: roedd hen dŵr eglwys y priordy, a’i ‘goron o feindwr carreg’, yn gyfan, roedd yr ystafelloedd isaf yn gromennog, ac roedd gan y gegin, ffreutur y mynaich gynt, do bwaog rhyfedd.[[cite:cld-pritchard]] Mae Tŵr y Prior yn cadw’i seler gromennog, tua 4.6 metr wrth 4.6 metr, a thŷ bach oedd y twred bach â’i saethdyllau ar ei gornel ogledd-ddwyreiniol.[[cite:cld-cadw-priory]]",
        "## Yr Hen Briordy ac Eglwys Illtud",
        "Mae adeiladau mynaich Tiron yn dal i sefyll o gwmpas cwrt bychan, i’r de o’r abaty: eglwys ar yr ochr ddeheuol, "
        "porthdy ar y gorllewin, rhes ar y dwyrain a thŵr bach caerog yn y gornel ogledd-ddwyreiniol, Tŵr y "
        "Prior.[[cite:cld-cadw-priory,cld-mw-site]] Codwyd yr eglwys yn y drydedd ganrif ar ddeg, ac yn y bedwaredd ar ddeg "
        "ychwanegwyd ei thŵr gorllewinol a Thŵr y Prior.[[cite:cld-cadw-priory]] Mae’r tŵr yn 9 metr o uchder ac yn gwisgo "
        "meindwr carreg tua 5.4 metr o uchder, ac mae’r meindwr yn gogwyddo tua’r gorllewin. Mae Cadw yn rhestru’r cyfan yn "
        "Radd I, fel priordy canoloesol bychan sy’n dal i gadw cynllun ei gwrt ar y raddfa leiaf.[[cite:cld-cadw-priory]] "
        "Mae Monastic Wales yn enwi’r eglwys ar ôl Mair ac Illtud; y tu mewn, wrth ymyl carreg Ynys Bŷr, mae ffenestr gan Dom "
        "Bede Bailey yn dangos Illtud ei hun.[[cite:cld-mw-site,cld-cadw-priory]]",
        "Mae’r cofnodion yn rhoi cip ar y priorion. Yn 1381 roedd Philip Fadir, prior Ynys Bŷr, i dalu treth o 6s 8c. Ym "
        "mis Gorffennaf 1504, pan oedd esgobaeth Tyddewi yn wag, eisteddodd ymwelwyr yr archesgob yn nhŷ’r cabidwl yn "
        "Llandudoch, a dywedodd y Prior Nicholas wrthynt fod ei dŷ yn ddi-ddyled ac mewn trefn dda.[[cite:cld-mw-site]] "
        "Cyfrifodd William Worcester, yn y bymthegfed ganrif, tua deg ar hugain o dai ar yr ynys.[[cite:cld-pritchard]]",
        "## Ei Gau gan y Brenin",
        "Yn arolwg y brenin tua 1535, y Valor Ecclesiasticus, roedd incwm y priordy yn £5 10s 11c, a thalai £2 3s 4c y "
        "flwyddyn i’w fam-dŷ. Erbyn hynny nid oedd ond un mynach ar yr ynys. Arolygodd gwŷr y brenin y priordy ddiwedd mis "
        "Medi 1536, ac fe’i caewyd gyda’r tai llai ar 8 Ebrill 1537; erbyn mis Hydref 1538 roedd ar "
        "brydles.[[cite:cld-mw-site]]",
        "## Yr Ynys yn Nwylo Lleygwyr",
        "Aeth yr ynys i deulu Bradshaw, a brynodd Landudoch adeg y diddymu. Disgrifiodd George Owen o Henllys, wrth ysgrifennu "
        "am Sir Benfro yn oes Elisabeth, hi fel tua milltir o hyd a hanner hynny o led, ddwy filltir o’r tir mawr gyferbyn â "
        "Dinbych-y-pysgod, ac yn ffrwythlon iawn. Aredig â cheffylau a wnaent, meddai, am nad oedd y bobl yn meiddio cadw "
        "ychen rhag ofn môr-ladron. Gwerthodd John Bradshaw diweddarach hi i Walter Philpin o "
        "Ddinbych-y-pysgod.[[cite:cld-pritchard,cld-cadw-priory]] Aeth yr eglwys yn ffermdy, ag odyn frag yn y corff a "
        "golchdy yn y gangell. O 1798 Thomas Kynaston oedd biau’r ynys, a chododd dŷ newydd i’r gogledd o’r priordy, ac yn "
        "1867 prynodd J. Hawksley hi ac adfywio’i ffermio.[[cite:cld-cadw-priory]]",
        "Yn 1897 prynwyd yr ynys gan y Parch. W. D. Bushell, a fu’n athro yn Ysgol Harrow, ac adferodd hen eglwys y "
        "priordy.[[cite:cld-cadw-priory,cld-pritchard]] Ym mis Hydref 1900 ysgrifennodd at gymuned fechan o fynaich "
        "Benedictaidd Anglicanaidd a chynnig iddynt hen ystafelloedd ac eglwys y priordy. Arhosasant bymtheng mis cyn i’r "
        "Arglwydd Halifax roi cartref iddynt yn Painsthorpe yn Swydd Efrog.[[cite:cld-benedictines]]",
        "## Aelred Carlyle a’r Benedictiaid",
        "Sefydlwyd y gymuned honno yn 1896 gan B. F. Carlyle, a gymerodd yr enw Dom Aelred, yn gymuned gyntaf erioed o "
        "fynaich Anglicanaidd.[[cite:cld-cadw-abbey]] Ddiwedd 1905 clywsant y gallai Ynys Bŷr fod yn eiddo iddynt. "
        "Llofnodwyd y cytundeb gwerthu ar 20 Gorffennaf 1906, trosglwyddwyd yr ynys i’r gymuned ar 29 Medi 1906, ac ar 18 "
        "Hydref cyrhaeddodd y mynaich o Painsthorpe.[[cite:cld-benedictines]] Wedi bron i bedwar can mlynedd, roedd mynaich ar "
        "yr ynys eto.",
        "Dechreusant adeiladu ar unwaith. Codwyd rhes o fythynnod yn 1907. Ym mis Ionawr 1909 dechreuwyd ar gapel, a’r Sulgwyn "
        "1910 cysegrodd yr Abad Aelred ef i Illtud: eglwys blaen o galchfaen yr ynys, wedi’i gwyngalchu, â tho teils "
        "coch.[[cite:cld-benedictines,cld-cadw-abbey]] Eu pensaer oedd John Coates Carter o Gaerdydd, ac o gwmpas yr eglwys "
        "cododd fynachlog gyfan rhwng 1910 a 1915, gyda thŷ cabidwl, tŷ’r abad a chlwysty, ffreutur dan do pren agored a "
        "chegin wythochrog â llusern bigfain.[[cite:cld-cadw-abbey]] Geilw Cadw yr abaty yn gasgliad pwysicaf Cymru o "
        "adeiladau dan ddylanwad mudiad y Celfyddydau a Chrefftau ar ddechrau’r ugeinfed ganrif. Erbyn 1913 roedd wedi "
        "costio £68,014 17s 10c, gan gynnwys prynu’r ynys.[[cite:cld-cadw-abbey]]",
        "Yn 1913 derbyniwyd y mynaich i’r Eglwys Gatholig Rufeinig, a pheidiodd yr adeiladu.[[cite:cld-cadw-abbey,cld-mw-site]] "
        "Tyfodd y dyledion. Yn 1926 gwerthwyd yr ynys i fynaich Sistersaidd, ac yn 1928 symudodd y Benedictiaid i Prinknash "
        "yn Swydd Gaerloyw, lle cedwir rhai o drysorau Ynys Bŷr o hyd.[[cite:cld-mw-site,cld-cadw-abbey]]",
        "## Sistersiaid Chimay",
        "Y perchnogion newydd oedd Sistersiaid Diwygiedig Chimay yng Ngwlad Belg, ac ymsefydlodd eu mynaich ar yr ynys yn "
        "1929.[[cite:cld-cadw-abbey,cld-mw-site]] Felly daeth y mynaich gwynion, a fu unwaith yn llenwi Cymru â’u habatai dan "
        "nawdd y tywysogion, yn ôl i ynys Gymreig. Ar 25 Medi 1940 difrododd tân eglwys yr abaty; fe’i hadferwyd yn 1951, ac "
        "yn 1959 dyrchafwyd y fynachlog yn abaty.[[cite:cld-cadw-abbey]]",
        "## Eglwys Dewi a’r Goleudy",
        "Chwarter milltir o’r priordy saif eglwys y pentref. Mae ei chorff byr a’i changell fer yn awgrymu’r ddeuddegfed "
        "ganrif neu ddechrau’r drydedd ar ddeg, ac mae ei muriau tua 90 centimetr o drwch.[[cite:cld-cadw-stdavid,cld-benedictines]] "
        "Fe’i hadferwyd yn 1838, eto yn 1900, ac yn 1925 gan Coates Carter. Yn 1907 datgelodd y mynaich fwa crwn wrth ei "
        "drws gorllewinol, ac ar ddydd Sul 11 Tachwedd 1908 cysegrasant yr eglwys i Ddewi, nawddsant "
        "Cymru.[[cite:cld-cadw-stdavid,cld-benedictines]] Y tu mewn mae bedyddfaen carreg mawr gan Eric Gill a ffenestri gan "
        "Dom Theodore Baily.[[cite:cld-cadw-stdavid]]",
        "Ar y tir uchel i’r de saif y goleudy. Cofnoda plac wedi’i baentio iddo gael ei godi yn 1828 gan Gorfforaeth Trinity "
        "House, a disgleiriodd ei olau am y tro cyntaf ar 26 Ionawr 1829. Joseph Nelson o Leeds a’i cododd.[[cite:cld-cadw-light]]",
        "## Ynys Bŷr Heddiw",
        "Mae cychod yn croesi o Ddinbych-y-pysgod, ac mae ymwelwyr yn cerdded lonydd yr ynys rhwng yr abaty gwyn, y pentref, "
        "eglwys Dewi a’r hen briordy.[[cite:cld-mw-site]] Mae’r mynaich yn dal i weithio am eu bywoliaeth. Gwneir siocled "
        "Abbot’s Kitchen a’i lapio â llaw yn y ffatri siocled ar yr ynys, ac mae ei phersawr lafant, ‘Island Lavender’, yn "
        "cael ei wneud ar Ynys Bŷr eto.[[cite:cld-shop-choc,cld-shop-lavender]] Yn eglwys fach yr hen briordy, mae’r garreg "
        "sy’n gofyn i bawb sy’n cerdded yno weddïo dros Catuoconus yn dal yn ei lle.[[cite:cld-cisp,cld-cadw-priory]]",
        "Ychydig o leoedd yng Nghymru sydd wedi cadw’u diben cyhyd. Rhoddodd Pŷr ei enw i’r ynys, bu Samson yn abad yno cyn "
        "dod yn esgob yn Llydaw, a chadwodd Dyfrig ei Garawys ar ei glannau. Cododd mynaich Tiron eu priordy bychan a’i "
        "feindwr gogwyddol, caeodd y brenin ef, ac aeth yr ynys yn fferm. Yna daeth y mynaich yn ôl, y Benedictiaid yn gyntaf "
        "â’u habaty gwyn yn null y Celfyddydau a Chrefftau, yna’r Sistersiaid, ac mae clychau Ynys Bŷr yn dal i ganu dros y "
        "dŵr i Ddinbych-y-pysgod.",
        "-> place-st-dogmaels-abbey.html | Abaty Llandudoch, mam-dŷ’r priordy",
        "-> person-samson.html | Samson, abad yr ynys ac esgob Dol",
        "-> person-illtud.html | Illtud, athro Samson",
        "-> person-dyfrig.html | Dyfrig, a gadwai’r Grawys ar yr ynys",
        "-> person-pol.html | Pawl Aurelian, disgybl Illtud",
        "-> person-gildas.html | Gildas, disgybl arall i Illtud",
        "-> story-stones.html | Cerrig arysgrifenedig cynnar Cymru",
        "-> story-inscribed.html | Pob carreg arysgrifenedig, sir wrth sir",
        "-> story-brittany.html | Llydaw a’r saint o Gymru",
        "-> place-llanilltud.html | Llanilltud Fawr, ysgol Illtud",
        "-> town-tenby.html | Dinbych-y-pysgod, dros y dŵr",
        "-> town-manorbier.html | Maenorbŷr, maenor Pŷr",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a esboniodd enw’r ynys",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
