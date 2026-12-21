"""Llanllugan and Llanllŷr, the two Cistercian nunneries of medieval Wales: the ten-minute page, one of the abbeys (Ifan,
27 and 28 November 2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py;
the place id is "llanllugan-llanllyr" (a new place, its line in src/places2.py). Strata Marcella and Strata Florida,
the two mother houses, have their own pages; Cydewain, Llanllugan's cantref, is place-cantref-cydewain.html.

New sources, prefix lln- (read 21 Dec 2026): Monastic Wales, sites 37 (Llanllugan), 38 (Llanllŷr) and 40 (Usk) with
their event records; Cadw's listed-building reports 7579 (St Mary's, Llanllugan) and 17446 (the lodge at Llanllyr);
the Royal Commission's Montgomeryshire inventory of 1911, entries 606 and 610 (Internet Archive); Samuel Lewis,
Topographical Dictionary of Wales (1849 edition, British History Online), Llanllugan; S. R. Meyrick, History and
Antiquities of the County of Cardigan (1808), on Llanllear; the CISP record LLLYR/1 (recovered copy) and Westwood's
Lapidarium Walliae (1879) on the Llanllyr stone; Dafydd ap Gwilym's poem to Llanllugan, in R. M. Loomis's
translation (1981, poem 113) and the Welsh text of 1873 (both Internet Archive). Earlier keys copied under lln- names,
as the lead asked: cf-cyde-cpat-llanllugan -> lln-cpat, sp-llorcan-wyddel-lbs -> lln-lbs-llorcan, sp-ursula-llanllyr ->
lln-lbs-llyr.
Middle way: Llanllugan founded between 1170 and 1190 (Monastic Wales, as on the Strata Marcella page; Cadw's and the
Royal Commission's "about 1200" not used); Llanllŷr founded by the Lord Rhys before 1197 (Monastic Wales; no source
found here for "about 1180", so not used). Not used, no source reached: "Cyngor y Bioden" and "Y Lleian" as nun poems
(the 1873 edition prints a "Y Lleian" but its link to Llanllugan was not confirmed); the Lloyd "house" beyond Meyrick's
own account of the Lloyds of Llanllyr."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_CADW_BY = ("Cadw, listed-building full report", "Cadw, adroddiad llawn ar adeilad rhestredig")
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_IA = "https://archive.org/details/"
_LBS = ("Lives of the British Saints", "Lives of the British Saints")
_LBS_BY = ("S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1907–13 (Internet Archive)",
           "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–13 (Internet Archive)")

CITES["lln-mw-llanllugan"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Llanllugan (Abbey), Cistercian; with its event records",
    _MW_BY[0], _MW_BY[1],
    "Founded by Maredudd ap Rhobert (d. 1244), lord of Cedewain, probably between 1170 and 1190, under the care of "
    "Strata Marcella; the only religious house for women in north Wales; dedicated to the Virgin Mary, diocese of St "
    "Asaph; 1239, Bishop Hugh of St Asaph granted the nuns the tithes of Llanfair, and by 1253 they seemingly owned the "
    "whole rectory; 1263, Bishop Anian granted them half the profits of the church of Llanllwchaiarn; c. 1291, the "
    "Taxatio gave 2½ carucates of land and rents worth £1 1s 0d, and the community had only eight cows; 1377, four nuns "
    "and an abbess; 1381, the abbess to pay 14s 10d and four nuns 3s 4d each; c. 1450, Richard of York a generous patron, "
    "perhaps of the stained glass dated 1453; 1530, licence for Katherine Dodd, an Augustinian nun of Limebrook, to move "
    "to Llanllugan to lead ‘a holier life’, observance there being stricter and the life more frugal; c. 1535, net income "
    "about £22, £13 8s 8d from spiritualities and £9 6s 0d from temporalities, chiefly the lands at Llanllugan and the "
    "grange at Ehudan; dissolved under the suppression of 1536, with three nuns, and the site granted to Sir Arthur "
    "Darcy; the former abbey church is the parish church of St Mary, with some of the finest stained glass.",
    "Sefydlwyd gan Faredudd ap Rhobert (bu f. 1244), arglwydd Cedewain, rhwng 1170 a 1190 yn ôl pob tebyg, dan ofal Ystrad "
    "Marchell; yr unig dŷ crefydd i ferched yng ngogledd Cymru; wedi’i gysegru i’r Forwyn Fair, esgobaeth Llanelwy; 1239, "
    "rhoddodd yr Esgob Hywel o Lanelwy ddegwm Llanfair i’r lleianod, ac erbyn 1253 roedd y rheithoraeth gyfan yn eiddo "
    "iddynt; 1263, rhoddodd yr Esgob Anian hanner elw eglwys Llanllwchaearn iddynt; tua 1291, rhoddai’r Taxatio 2½ "
    "carucate o dir a rhenti gwerth £1 1s 0c, ac nid oedd gan y gymuned ond wyth buwch; 1377, pedair lleian ac abades; "
    "1381, yr abades i dalu 14s 10c a phedair lleian 3s 4c yr un; tua 1450, Rhisiart o Efrog yn noddwr hael, efallai i’r "
    "gwydr lliw a ddyddiwyd 1453; 1530, trwydded i Katherine Dodd, lleian Awstinaidd o Limebrook, symud i Lanllugan i fyw "
    "‘bywyd sancteiddiach’, gan fod y rheol yno’n llymach a’r bywyd yn fwy cynnil; tua 1535, incwm clir tua £22, £13 8s 8c "
    "o’r ysbrydolion a £9 6s 0c o’r tymhorolion, yn bennaf y tiroedd yn Llanllugan a’r faenor yn Ehudan; ei diddymu yn "
    "1536, a thair lleian ynddo, a rhoi’r safle i Syr Arthur Darcy; hen eglwys yr abaty yw eglwys blwyf y Santes Fair, â "
    "pheth o’r gwydr lliw gorau.",
    url="https://www.monasticwales.org/site/37")

CITES["lln-mw-llanllyr"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Llanllŷr (Abbey), Cistercian; with its event records",
    _MW_BY[0], _MW_BY[1],
    "Founded before 1197 by the Lord Rhys (Rhys ap Gruffudd, prince of Deheubarth) under the care of Strata Florida, "
    "originally with about sixteen nuns; dedicated to the Virgin Mary, diocese of St Davids; 1284, the nuns awarded 40 "
    "marks for damage in the Edwardian conquest, and one letter of receipt was written for the abbess by John of Caeau, a "
    "monk of Strata Florida, who had not her seal and used the seals of the abbots of Strata Marcella and Valle Crucis; "
    "c. 1291, sixty sheep, 1,200 acres and £7 10s 0d from temporalities; 1299, Queen Margaret acquitted the abbess of a "
    "fine for felling an oak in the royal wood of Killellewresse; c. 1535, net income £57 5s 4d; surveyed 29 September "
    "1536; suppressed 26 February 1537, the abbess Elizabeth Baynham with about eight nuns; no standing remains, the site "
    "taken into gardens and parks and privately owned; grid reference SN 542 560.",
    "Sefydlwyd cyn 1197 gan yr Arglwydd Rhys (Rhys ap Gruffudd, tywysog Deheubarth) dan ofal Ystrad Fflur, gyda thua "
    "un ar bymtheg o leianod ar y dechrau; wedi’i gysegru i’r Forwyn Fair, esgobaeth Tyddewi; 1284, dyfarnu 40 marc i’r "
    "lleianod am ddifrod yng ngoresgyniad Edward, ac ysgrifennwyd un llythyr derbyn dros yr abades gan John o’r Caeau, "
    "mynach o Ystrad Fflur, nad oedd ei sêl ganddo ac a ddefnyddiodd seliau abadau Ystrad Marchell a Glyn y Groes; tua "
    "1291, trigain dafad, 1,200 erw a £7 10s 0c o dymhorolion; 1299, rhyddhaodd y Frenhines Margaret yr abades o ddirwy am "
    "dorri derwen yng nghoedwig frenhinol Killellewresse; tua 1535, incwm clir £57 5s 4c; ei arolygu 29 Medi 1536; ei "
    "ddiddymu 26 Chwefror 1537, a’r abades Elizabeth Baynham a thua wyth lleian yno; dim olion yn sefyll, y safle wedi’i "
    "gymryd i erddi a pharciau ac mewn dwylo preifat; cyfeirnod grid SN 542 560.",
    url="https://www.monasticwales.org/site/38")

CITES["lln-mw-usk"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Usk (Priory), Benedictine",
    _MW_BY[0], _MW_BY[1],
    "Richard de Clare settled Benedictine nuns at Usk before 1135; famed for its shrine of St Radegund and a place of "
    "pilgrimage; five nuns at first, later thirteen; Adam of Usk said that only maidens of noble birth were received, "
    "and several of his relatives took the veil there; 1404, Adam asked the pope for indulgences to bring alms to St "
    "Radegund’s chapel, wasted by war; 1440, Adam of Usk buried at the priory; c. 1535, net income £55; surveyed in June "
    "1536 and dissolved on 29 August 1536, when the prioress Ellen Williams lived there with five other nuns; the nave "
    "and north aisle of the priory church have served as the parish church since, and the gatehouse survives.",
    "Gosododd Richard de Clare leianod Benedictaidd ym Mrynbuga cyn 1135; enwog am gysegrfa Santes Radegund ac yn gyrchfan "
    "pererinion; pump o leianod ar y dechrau, tair ar ddeg wedyn; dywedai Adda o Frynbuga mai dim ond merched o waed "
    "bonheddig a dderbynnid, a chymerodd rhai o’i berthnasau’r wisg yno; 1404, gofynnodd Adda i’r pab am "
    "faddeuebau i ddenu elusen i gapel Radegund, a ddifrodwyd gan ryfel; 1440, claddu Adda o Frynbuga yn y priordy; tua "
    "1535, incwm clir £55; ei arolygu ym Mehefin 1536 a’i ddiddymu ar 29 Awst 1536, pan oedd y briores Ellen Williams yn "
    "byw yno gyda phump o leianod eraill; mae corff ac eil ogleddol eglwys y priordy yn eglwys blwyf byth oddi ar hynny, "
    "ac mae’r porthdy wedi goroesi.",
    url="https://www.monasticwales.org/site/40")

CITES["lln-cadw-church"] = src(
    "Cadw listing", "Rhestru Cadw", "Church of St Mary, Llanllugan (listed building 7579)",
    _CADW_BY[0], _CADW_BY[1],
    "Originally a nunnery church, part of the only pre-Reformation nunnery in north Wales; almost entirely 15th-century, "
    "with blocked doorways on the south and north sides that may have led to the cloister; nave and chancel undivided, "
    "south porch, west bellcote; a medieval roof with arched collar beams and cusped wind braces; stained glass in the "
    "east window showing a crucifixion, a king, an abbess and a Latin inscription, said to be 15th-century and "
    "reassembled in 1891; a small round font of about 1200; £25 awarded for reseating and restoring the church in 1873.",
    "Eglwys lleiandy yn wreiddiol, rhan o’r unig leiandy cyn y Diwygiad yng ngogledd Cymru; bron i gyd o’r 15fed ganrif, "
    "gyda drysau wedi’u cau ar yr ochrau deheuol a gogleddol a allai fod wedi arwain i’r clwysty; corff a changell heb "
    "raniad, porth deheuol, clochdwr gorllewinol; to canoloesol â thrawstiau croes bwaog a breichiau gwynt cwsbiog; gwydr "
    "lliw yn y ffenestr ddwyreiniol yn dangos croeshoeliad, brenin, abades ac arysgrif Ladin, o’r 15fed ganrif yn ôl pob "
    "sôn ac wedi’i ailosod yn 1891; bedyddfaen crwn bychan o tua 1200; dyfarnwyd £25 i ailseddu ac adfer yr eglwys yn 1873.",
    url=_CADW + "7579")

CITES["lln-rcahmw"] = src(
    "Royal Commission, Montgomery, 1911", "Comisiwn Brenhinol, Trefaldwyn, 1911",
    "An Inventory of the Ancient and Historical Monuments of the County of Montgomery (1911), introduction and entries "
    "606 and 610, Llanllugan",
    "Royal Commission on the Ancient and Historical Monuments of Wales and Monmouthshire (Internet Archive)",
    "Comisiwn Brenhinol Henebion Cymru a Mynwy (Internet Archive)",
    "The nuns of St Mary of Llanllugan, the only house of female religious in north Wales, ‘celebrated in the verse of "
    "Dafydd ab Gwilym’; the church a small single-chambered building; the east window, of three lights, early "
    "Perpendicular, with much of its original glass: the Crucifixion in the centre light, fragments of an inscription "
    "‘Orate pro bono …’, and in the lower panel of the left light ‘the hooded figure of an abbess, in an attitude of "
    "prayer’, with a shield of the royal arms on the right; Archdeacon Thomas in 1908 missed the fragment with the date "
    "(M)CCCCLIII; the conventual buildings probably to the south, on a flat space above the little river Rhiw; Tynllan, "
    "a half-timbered house of the first half of the 17th century beside the churchyard, built on the site of part of the "
    "nunnery where the steward transacted the manor’s business.",
    "Lleianod y Santes Fair yn Llanllugan, yr unig dŷ i ferched crefyddol yng ngogledd Cymru, ‘celebrated in the verse of "
    "Dafydd ab Gwilym’; yr eglwys yn adeilad bychan un siambr; y ffenestr ddwyreiniol, dair rhan, Berpendicwlar gynnar, â "
    "llawer o’i gwydr gwreiddiol: y Croeshoeliad yn y rhan ganol, darnau o arysgrif ‘Orate pro bono …’, ac yn y panel "
    "isaf ar y chwith ‘the hooded figure of an abbess, in an attitude of prayer’, â tharian arfau’r brenin ar y dde; "
    "collai’r Archddiacon Thomas yn 1908 y darn â’r dyddiad (M)CCCCLIII; adeiladau’r lleiandy i’r de yn ôl pob tebyg, ar "
    "dir gwastad uwchben afon fach Rhiw; Tynllan, tŷ ffrâm bren o hanner cyntaf yr 17eg ganrif wrth y fynwent, wedi’i "
    "godi ar safle rhan o’r lleiandy lle cynhaliai’r stiward fusnes y faenor.",
    url=_IA + "inventoryofancie00roya")

CITES["lln-lewis"] = src(
    "Lewis, 1849", "Lewis, 1849", "Llanlligan, or Llanllugan, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849 (British History Online)", "Samuel Lewis, Llundain, 1849 (British History Online)",
    "A parish 4 miles south-west of Llanfair; the site of an ancient Cistercian nunnery, to which Bishop Hugh gave the "
    "tithes of Llanfair Caereinion in 1239 and Bishop Anian those of Llanllwchaiarn and Betws; at the Dissolution its "
    "revenue was £22 13s 8d, and the site was granted in the 37th year of Henry VIII to Sir Arthur Darcy; the little "
    "river Rhiw rises close by and falls into the Severn at Berriew.",
    "Plwyf 4 milltir i’r de-orllewin o Lanfair; safle hen leiandy Sistersaidd, y rhoddodd yr Esgob Hywel ddegwm Llanfair "
    "Caereinion iddo yn 1239 a’r Esgob Anian ddegwm Llanllwchaearn a’r Betws; adeg y Diddymu roedd ei incwm yn £22 13s 8c, "
    "a rhoddwyd y safle ym mlwyddyn 37 Harri VIII i Syr Arthur Darcy; mae afon fach Rhiw yn tarddu gerllaw ac yn llifo i "
    "Hafren yn Aberriw.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp69-75")

CITES["lln-cpat"] = src(
    "CPAT, Llanllugan", "CPAT, Llanllugan", "Llanllugan (Historic Settlement Survey, Montgomeryshire)",
    "Clwyd-Powys Archaeological Trust (Heneb archive)", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (archif Heneb)",
    "The name is recorded as Llanlugan in 1239; the Cistercian nunnery was in existence by about 1217, when a charter "
    "granting land around Llanllugan and beyond was drawn up for the lord of Cydewain; in 1377 there were an abbess, four "
    "nuns and a chaplain; it was dissolved in 1536; the church of St Mary holds stained glass including pieces showing an "
    "abbess, claimed as one of the most important collections of Cistercian stained glass.",
    "Cofnodir yr enw fel Llanlugan yn 1239; roedd y lleiandy Sistersaidd yn bod erbyn tua 1217, pan luniwyd siarter yn "
    "rhoi tir o gwmpas Llanllugan a thu hwnt i arglwydd Cedewain; yn 1377 roedd yno abades, pedair lleian a chaplan; fe’i "
    "diddymwyd yn 1536; yn eglwys y Santes Fair mae gwydr lliw gan gynnwys darnau yn dangos abades, a hawliwyd yn un o "
    "gasgliadau pwysicaf gwydr lliw Sistersaidd.",
    url="https://heneb.org.uk/archive/cpat/ycom/mont/llanllugan.pdf")

CITES["lln-lbs-llorcan"] = src(
    _LBS[0], _LBS[1], "The Lives of the British Saints, vol. III, pp. 378–380: S. Llorcan Wyddel, Martyr",
    _LBS_BY[0], _LBS_BY[1],
    "Llanllugan is included among the Tysilio churches by Cynddelw (c. 1150–1200) in Canu Tyssilyaw: ‘Llann a wnaeth ae "
    "lauvaeth lovlen, Llann llugyrn llogaut offerenn’ (a church he raised with his fostering hand, Llanllugyrn, with a "
    "chancel for Mass), the earliest spelling of the name; Llugyrn is the Welsh form of the Irish name Lorcan, meaning "
    "Llorcan Wyddel, the first of six people raised from the dead by St Beuno.",
    "Cynhwysir Llanllugan ymhlith eglwysi Tysilio gan Gynddelw (tua 1150–1200) yn Canu Tysilio: ‘Llann a wnaeth ae "
    "lauvaeth lovlen, Llann llugyrn llogaut offerenn’, y sillafiad cynharaf o’r enw; Llugyrn yw’r ffurf Gymraeg ar yr enw "
    "Gwyddeleg Lorcan, sef Llorcan Wyddel, y cyntaf o chwech a gododd Sant Beuno o farw’n fyw.",
    url="https://archive.org/details/livesofbritishsa03bariuoft")

CITES["lln-lbs-llyr"] = src(
    _LBS[0], _LBS[1], "The Lives of the British Saints, vol. III, pp. 386–387: S. Llyr, Virgin",
    _LBS_BY[0], _LBS_BY[1],
    "There was a Llanllyr near Talsarn in the Vale of Aeron, now spelt Llanllear and kept by a gentleman’s residence; "
    "Leland: ‘a Nunnery of White Nunnes in Cairdiganshire apon the Brook of Ayron. It was a Celle of Stratflur.’",
    "Roedd Llanllŷr ger Talsarn yn Nyffryn Aeron, a sillefir bellach Llanllear ac a gedwir gan blasty; Leland: lleiandy o "
    "leianod gwynion yng Ngheredigion ar lan afon Aeron, a oedd yn gell i Ystrad Fflur.",
    url="https://archive.org/details/livesofbritishsa03bariuoft")

CITES["lln-meyrick"] = src(
    "Meyrick, Cardiganshire, 1808", "Meyrick, Ceredigion, 1808",
    "The History and Antiquities of the County of Cardigan (1808): Llanullear",
    "Samuel Rush Meyrick, London, 1808 (Internet Archive)", "Samuel Rush Meyrick, Llundain, 1808 (Internet Archive)",
    "A retired spot shaded by lofty ash trees and watered by a stream of the Aeron; Leland: ‘Llan Clere, a nunnery of "
    "white nuns, cell to Stratfleur, ten miles from Stratflur, on the highway to Cardigan’; valued at fifty-seven pounds; "
    "a cottage about a mile to the west said to have been its chapel; a body in a lead coffin dug up in the garden a few "
    "years before; after the Dissolution the property of the Lloyds: Hugh Lloyd, third son of Llewelyn Lloyd of Castle "
    "Howel, then his son Morgan Lloyd; Bridget, heiress of the Lloyds, married Richard, Earl of Carbery, who sold it to "
    "Thomas Lloyd of Wernvylig, who gave it to his brother William Lloyd; the last of William’s line sold it to the grandfather of Mr Lewes of Llysnewydd.",
    "Lle tawel dan gysgod ynn tal ac â nant o’r Aeron yn llifo heibio; Leland: lleiandy o leianod gwynion, cell i Ystrad "
    "Fflur, deng milltir o Ystrad Fflur, ar y briffordd i Aberteifi; ei werth yn hanner cant a saith o bunnoedd; dywedid "
    "mai bwthyn tua milltir i’r gorllewin oedd ei gapel; codwyd corff mewn arch blwm o’r ardd ychydig flynyddoedd cynt; "
    "wedi’r Diddymu eiddo’r Llwydiaid: Hugh Lloyd, trydydd mab Llywelyn Lloyd o Gastell Hywel, yna’i fab Morgan Lloyd; "
    "priododd Bridget, aeres y Llwydiaid, Richard, Iarll Carbery, a’i gwerthodd i Thomas Lloyd o Wernfylig; rhoddodd yntau hi i’w frawd William Lloyd; gwerthodd yr "
    "olaf o linach William hi i daid Mr Lewes o Lysnewydd.",
    url=_IA + "b22008913")

CITES["lln-cisp"] = src(
    "CISP: the Llanllyr stone", "CISP: carreg Llanllŷr",
    "CISP database of early inscribed stones: LLLYR/1",
    "University College London (recovered copy)", "Coleg Prifysgol Llundain (copi wedi’i adfer)",
    "Brought from Llanllyr to the Cambrian Archaeological Association’s meeting at Cardigan in 1859, where it had been a "
    "gatepost; split along the shaft of its cross, the other half lost; a ring-cross on the face and another on the edge; "
    "four lines of Latin in round half-uncials, read by Rhys in 1894 and by Nash-Williams as TESQUITUS DITOC MADOMNUAC "
    "OCCON FILIUS ASAITGEN DEDIT, ‘The small waste plot of Ditoc which Occon son of Asaitgen gave to Madomnuac’; "
    "Handley reads the first word as a hermitage or monastery; dated 600–650 by Rhys, 600–899 by Nash-Williams; the stone "
    "stands in an alcove in the garden wall at Llanllyr.",
    "Fe’i dygwyd o Lanllŷr i gyfarfod Cymdeithas Hynafiaethau Cymru yn Aberteifi yn 1859, lle bu’n bostyn llidiart; "
    "holltwyd hi ar hyd coes ei chroes, a chollwyd yr hanner arall; croes gylch ar y wyneb ac un arall ar yr ymyl; pedair "
    "llinell o Ladin mewn llythrennau crynion, a ddarllenwyd gan Rhys yn 1894 a chan Nash-Williams fel TESQUITUS DITOC "
    "MADOMNUAC OCCON FILIUS ASAITGEN DEDIT, ‘Y llain fach o dir gwyllt a roddodd Occon fab Asaitgen i Madomnuac’; "
    "darllena Handley y gair cyntaf fel meudwyfa neu fynachlog; dyddiad 600–650 yn ôl Rhys, 600–899 yn ôl Nash-Williams; "
    "saif y garreg mewn cilfach ym mur yr ardd yn Llanllŷr.",
    url="https://linkedopenogham.github.io/cisp-recovery/cisp/database/stone/lllyr_1.html")

CITES["lln-westwood"] = src(
    "Westwood, Lapidarium Walliae, 1879", "Westwood, Lapidarium Walliae, 1879",
    "Lapidarium Walliae: the early inscribed and sculptured stones of Wales, pp. 134–135: the broken inscribed stone at "
    "Llanllyr",
    "J. O. Westwood, Oxford, 1876–79 (Internet Archive)", "J. O. Westwood, Rhydychen, 1876–79 (Internet Archive)",
    "An inscribed stone 5 feet 8 inches long brought to the temporary museum at Cardigan in 1859 from Llanllear or "
    "Llanllyr, near Llanfihangel Ystrad, used as a gatepost and broken down the centre; visited at Llanllyr House, the "
    "residence of Colonel Lewis, in 1878, lying in a field near the outbuildings; the other part believed built into the "
    "wall of the mansion.",
    "Carreg arysgrifenedig 5 troedfedd 8 modfedd o hyd a ddygwyd i’r amgueddfa dros dro yn Aberteifi yn 1859 o Lanllear "
    "neu Lanllŷr, ger Llanfihangel Ystrad, a fu’n bostyn llidiart ac a dorrwyd i lawr y canol; ymwelwyd â hi ym Mhlas "
    "Llanllŷr, cartref y Cyrnol Lewis, yn 1878, yn gorwedd mewn cae ger yr adeiladau allan; credid bod y rhan arall yn "
    "mur y plas.",
    url=_IA + "lapidariumwalli00assogoog")

CITES["lln-cadw-lodge"] = src(
    "Cadw listing", "Rhestru Cadw", "Lodge at Llanllyr, Llanfihangel Ystrad (listed building 17446)",
    _CADW_BY[0], _CADW_BY[1],
    "An early 19th-century estate lodge, shown on the tithe map of 1843; the house of Llanllyr was first built in the "
    "early 19th century and remodelled and extended in 1872–74.",
    "Porthdy ystâd o ddechrau’r 19eg ganrif, a ddangosir ar fap degwm 1843; codwyd plas Llanllŷr gyntaf ar ddechrau’r "
    "19eg ganrif a’i ailwampio a’i helaethu yn 1872–74.",
    url=_CADW + "17446")

CITES["lln-dg-loomis"] = src(
    "Dafydd ap Gwilym, trans. Loomis", "Dafydd ap Gwilym, cyf. Loomis",
    "Dafydd ap Gwilym: The Poems, poem 113, ‘Sending for a Nun’, with the introduction",
    "Richard Morgan Loomis, Medieval and Renaissance Texts and Studies, Binghamton, 1981 (Internet Archive)",
    "Richard Morgan Loomis, Medieval and Renaissance Texts and Studies, Binghamton, 1981 (Internet Archive)",
    "The poet sends his love-messenger: ‘Of choice form, go to proud / Llanllugan where some white ones are’; ‘Seek in "
    "the church and salute / The great jailer, a girl’s watcher’; ‘Swallows, choir nuns, / All god-sisters / Of "
    "Morfudd, gentle gold-girl’; the introduction: Morfudd is associated in poem 113 with the nuns of the Cistercian "
    "convent of Llanllugan in Powys, who are called her ‘sisters in baptism’.",
    "Mae’r bardd yn anfon ei lattai: ‘dos i Lan falch, / Llugan lle mae rhai lliwgalch’; cais yn y llan ac anerch y "
    "ceidwad mawr; ‘Gwenoliaid cwfeniaid côr; / Chwiorydd bedydd bob un’ i Forfudd; y rhagymadrodd: cysylltir Morfudd yng "
    "ngherdd 113 â lleianod lleiandy Sistersaidd Llanllugan ym Mhowys, a elwir yn ‘chwiorydd bedydd’ iddi.",
    url=_IA + "dafyddapgwilympo00dafyuoft")

CITES["lln-dg-1873"] = src(
    "Barddoniaeth Dafydd ab Gwilym, 1873", "Barddoniaeth Dafydd ab Gwilym, 1873",
    "Barddoniaeth Dafydd ab Gwilym (1873), cywydd XI: ‘Yru llattai i hudo manaches i’r llwyn’",
    "Dafydd ap Gwilym (Internet Archive)", "Dafydd ap Gwilym (Internet Archive)",
    "The Welsh text: ‘Pâr im’ weled merched Mair … Llugan lle mae rhai lliwgalch’, and ‘Gwenoliaid cwfeniaid cor; / "
    "Chwiorydd bedydd bob un’.",
    "Y testun Cymraeg: ‘Pâr im’ weled merched Mair … Llugan lle mae rhai lliwgalch’, a ‘Gwenoliaid cwfeniaid cor; / "
    "Chwiorydd bedydd bob un’.",
    url=_IA + "barddoniaethdafy00dafy")


LONG["llanllugan-llanllyr"] = dict(
    en=[
        "Among the abbeys of the white monks in Wales stood two houses of Cistercian nuns, and both were the gifts of "
        "Welsh lords. Llanllugan, in the hills of Powys, was founded by Maredudd ap Rhobert, "
        "lord of Cydewain, and Llanllyr, by the river Aeron in Ceredigion, by the Lord Rhys, prince of Deheubarth. For "
        "more than three hundred years the nuns of the Cymry (the Welsh) prayed in them, and Llanllugan’s church still "
        "stands, with a fifteenth-century abbess at prayer in its east window.[[cite:lln-mw-llanllugan,lln-mw-llanllyr,lln-rcahmw]]",
        "|| Llanllugan founded | Between 1170 and 1190, by Maredudd ap Rhobert[[cite:lln-mw-llanllugan]]",
        "|| Its mother house | Strata Marcella[[cite:lln-mw-llanllugan]]",
        "|| Llanllyr founded | Before 1197, by the Lord Rhys[[cite:lln-mw-llanllyr]]",
        "|| Its mother house | Strata Florida[[cite:lln-mw-llanllyr]]",
        "|| Dedicated | Both to the Virgin Mary[[cite:lln-mw-llanllugan,lln-mw-llanllyr]]",
        "|| Closed | Llanllugan 1536; Llanllyr 26 February 1537[[cite:lln-mw-llanllugan,lln-mw-llanllyr]]",
        "|| To see | St Mary’s church, Llanllugan; the Llanllyr stone[[cite:lln-cadw-church,lln-cisp]]",
        "## The White Nuns of Wales",
        "The Cistercians came to Wales in the twelfth century, and the Welsh princes took them to their hearts. In Gwynedd, "
        "Powys and Deheubarth the princes gave them land, and in return the monks gave the "
        "princes their prayers, their burial places and their chronicles. Two of the great abbeys, Strata Marcella in Powys "
        "and Strata Florida in Ceredigion, took nuns into their care. The nuns wore the white habit of the order, and "
        "John Leland, the king’s antiquary, still called Llanllyr ‘a Nunnery of White Nunnes’ after the house had "
        "gone.[[cite:lln-mw-llanllugan,lln-mw-llanllyr,lln-lbs-llyr]]",
        "## Llanllugan in Cydewain",
        "Llanllugan lies in the hills of the old cantref of Cydewain, about four miles south-west of Llanfair Caereinion, "
        "close to the spring of the little river Rhiw, which runs east to join the Severn at Berriew.[[cite:lln-lewis]] The "
        "place is old. The poet Cynddelw, in his song to St Tysilio in the twelfth century, named it among Tysilio’s "
        "churches as ‘Llann llugyrn llogaut offerenn’, Llanllugyrn with its chancel for Mass. Llugyrn is the Welsh form of "
        "the Irish name Lorcan, and the church keeps the name of Llorcan Wyddel, Lorcan the Irishman.[[cite:lln-lbs-llorcan]]",
        "The founder of the nunnery was Maredudd ap Rhobert, lord of Cydewain, who died in 1244. He founded it, by "
        "Monastic Wales’s reckoning, between 1170 and 1190, and placed it under the care of the abbey of Strata Marcella, "
        "the Cistercian house of Powys by the Severn near Welshpool.[[cite:lln-mw-llanllugan]] By about 1217 a charter had "
        "been drawn up for the lord of Cydewain granting the nuns land around Llanllugan and beyond, and the name itself "
        "is first written, as Llanlugan, in 1239.[[cite:lln-cpat]] It was dedicated to the Virgin Mary, in the diocese of "
        "St Asaph, and it was the only house of religious women in north Wales.[[cite:lln-mw-llanllugan,lln-cadw-church]]",
        "## The Nuns’ Churches and Tithes",
        "The bishops of St Asaph helped the house to live. In 1239 Bishop Hugh gave the nuns the tithes of Llanfair, and "
        "by 1253 the whole rectory seems to have been theirs. In 1263 Bishop Anian granted them half the profits of the "
        "church of Llanllwchaiarn, by Newtown.[[cite:lln-mw-llanllugan]] The grant of Llanfair was set out with care: it covered the portions of the sons of Sulien and of Morfran ap Mwrog, and the bishop kept back only the share he drew himself as rector of Meifod, until that too should fall vacant.[[cite:lln-mw-llanllugan]] The church of Betws Cedewain, too, belonged to "
        "them.[[cite:lln-lewis]] These churches were the house’s strength, for its own land was small. The Taxatio of "
        "about 1291 found two and a half carucates of land and rents worth £1 1s 0d, and only eight "
        "cows.[[cite:lln-mw-llanllugan]]",
        "It was never a large community. In 1377 there were an abbess, four nuns and a chaplain, and in the poll tax of "
        "1381 the abbess was to pay 14s 10d and each of four nuns 3s 4d.[[cite:lln-cpat,lln-mw-llanllugan]] Its name "
        "stood high all the same. In 1530 a nun named Katherine Dodd asked leave to leave the Augustinian house of "
        "Limebrook, over the border, and move to Llanllugan to lead ‘a holier life’, because the rule there was kept more "
        "strictly and the nuns lived more simply.[[cite:lln-mw-llanllugan]]",
        "The nuns’ estate can still be traced on the map. When the house was closed, the king’s first account of its lands named the townships of the parish as Ehudan, Llan and Cowney, and the Valor shows that the grange at Ehudan was one of the chief sources of the nuns’ own income.[[cite:lln-rcahmw,lln-mw-llanllugan]] The steward ran that estate from a court house beside the church, and the fields beside it were the meadow of that court house.[[cite:lln-rcahmw]]",
        "## The Abbess in the Window",
        "The house had a great friend in the fifteenth century. Richard, duke of York, the father of Edward IV, was a generous patron of Llanllugan, and Monastic Wales links him with its stained "
        "glass.[[cite:lln-mw-llanllugan]] The glass is still there. In the east window of St Mary’s church the "
        "Crucifixion fills the centre light, a shield of the royal arms stands to one side, and in the lower panel of the "
        "left-hand light kneels ‘the hooded figure of an abbess, in an attitude of prayer’.[[cite:lln-rcahmw]] A fragment "
        "with the date MCCCCLIII, 1453, was recorded in the window before 1908, and the words ‘Orate pro bono…’, pray for "
        "the good…, can still be picked out among the pieces.[[cite:lln-rcahmw,lln-mw-llanllugan]] The panes were put "
        "back together in 1891.[[cite:lln-cadw-church]] In 1873, a wooden plaque inside records, £25 was awarded to reseat and restore the church.[[cite:lln-cadw-church]] It is the picture of a Welsh abbess, made in her own lifetime, "
        "kneeling in the church where she prayed.",
        "## St Mary’s Church Today",
        "The nunnery church became the parish church, and so it has survived. Cadw lists it as a well-preserved small "
        "country church that keeps its fifteenth-century character almost untouched: one undivided room for nave and "
        "chancel, a south porch and a simple bellcote at the west end.[[cite:lln-cadw-church]] Its old roof has arched "
        "collar beams with cusped struts and two tiers of cusped wind braces, and the small round font dates from about "
        "1200.[[cite:lln-cadw-church]] Blocked doorways in the south and north walls once led out to the cloister and the "
        "nuns’ buildings, which stood on the flat ground to the south above the Rhiw.[[cite:lln-cadw-church,lln-rcahmw]] "
        "Beside the churchyard, the half-timbered farmhouse of Tynllan, of the early seventeenth century, stands on the "
        "site of part of the nunnery, where the steward once held the manor’s court.[[cite:lln-rcahmw]]",
        "## Dafydd ap Gwilym and Llanllugan",
        "The nuns of Llanllugan have a place in the greatest Welsh poetry of the Middle Ages. The Royal Commission noted "
        "in 1911 that the house was ‘celebrated in the verse of Dafydd ab Gwilym’.[[cite:lln-rcahmw]] In one of his "
        "cywyddau Dafydd sends his love-messenger to the house of Mary’s daughters, ‘Llugan lle mae rhai lliwgalch’, "
        "Llanllugan, where some are lime-white, the white habit of the Cistercian nuns.[[cite:lln-dg-1873,lln-dg-loomis]] "
        "He pictures them in their church and their dormitory and calls them ‘swallows, choir nuns, all god-sisters of "
        "Morfudd’, the woman of his most famous poems.[[cite:lln-dg-loomis]] It is a playful love poem, and it tells us "
        "that in the fourteenth century a poet of Ceredigion knew Llanllugan by name and could expect his hearers to know "
        "it too.",
        "## Llanllyr by the Aeron",
        "The second nunnery stood in the south, in the Vale of Aeron near Talsarn, a quiet place of tall ash trees beside a "
        "stream of the Aeron.[[cite:lln-lbs-llyr,lln-meyrick]] It was founded by the Lord Rhys, Rhys ap Gruffudd, prince "
        "of Deheubarth, before his death in 1197, and placed under the care of Strata Florida, the abbey he had taken "
        "under his own protection in the hills of Ceredigion.[[cite:lln-mw-llanllyr]] Leland described it as a cell of "
        "Strata Florida, ten miles from the mother abbey, on the highway to Cardigan.[[cite:lln-meyrick]] At first it had "
        "about sixteen nuns. Like Llanllugan it was dedicated to the Virgin Mary, and it lay in the diocese of St "
        "Davids.[[cite:lln-mw-llanllyr]]",
        "Llanllyr was the richer of the two. The Taxatio of about 1291 credited it with sixty sheep and 1,200 acres, "
        "worth £7 10s 0d a year.[[cite:lln-mw-llanllyr]] The house suffered in the last war of Welsh independence: in "
        "1284 the nuns were awarded 40 marks for the damage done in the "
        "Edwardian conquest.[[cite:lln-mw-llanllyr]] One of the letters acknowledging that payment was written for the "
        "abbess by John of Caeau, a monk of Strata Florida. He did not have her seal with him, so he sealed it with the "
        "seals of the abbots of Strata Marcella and Valle Crucis, and so three Cistercian houses of Wales stood together on "
        "one small document.[[cite:lln-mw-llanllyr]] In 1299 Queen Margaret, Edward I’s wife, let the abbess off a fine "
        "for felling an oak in the royal wood of Killellewresse.[[cite:lln-mw-llanllyr]]",
        "## The Llanllyr Stone",
        "Llanllyr was a holy place long before the Lord Rhys. In 1859 a broken stone pillar was brought from Llanllyr to "
        "the meeting of the Cambrian Archaeological Association at Cardigan. It had been used as a gatepost and split down "
        "the shaft of its cross, and the other half has never been found.[[cite:lln-westwood,lln-cisp]] On it is a "
        "ring-cross, and beside the cross four lines of Latin in the rounded letters of the early church. Sir John Rhys "
        "read them in 1894, and Nash-Williams agreed:[[cite:lln-cisp]]",
        "> TESQUITUS DITOC MADOMNUAC OCCON FILIUS ASAITGEN DEDIT | The Llanllyr stone",
        "‘The small waste plot of Ditoc, which Occon son of Asaitgen gave to Madomnuac.’ It is the record of a gift of "
        "land to a church, made in the seventh century or soon after. Rhys dated it to about 600–650, and one later "
        "scholar reads the first word as a hermitage, a little monastery.[[cite:lln-cisp]] Six hundred years before the "
        "nuns came, someone gave this ground by the Aeron to God, and the stone still stands at Llanllyr, under an alcove "
        "in the garden wall.[[cite:lln-cisp]]",
        "Reading it took more than thirty years. J. O. Westwood drew it for Archaeologia Cambrensis in 1863 but could not read it, and when the Association visited Llanllyr House, the home of Colonel Lewis, in 1878, the stone was lying in a field near the outbuildings and the members were told that its other half was built into the wall of the house.[[cite:lln-westwood,lln-cisp]] Colonel Lewis then had the stone turned face down for a time, to kill the lichen, and in April 1894 Rhys had the letters washed clean and made out the whole of it except the first line. The word tesquitus is rare: one modern study traces it to the Etymologiae of Isidore of Seville, where it means a rough, wild place, and reads the stone as the gift of a monastery.[[cite:lln-cisp]]",
        "## Other Religious Women of Medieval Wales",
        "The two Cistercian houses were not alone. At Usk, in Gwent, Richard de Clare settled Benedictine nuns before "
        "1135. Their priory of St Mary was famed for its shrine of St Radegund and drew pilgrims; it began with five nuns "
        "and grew to thirteen.[[cite:lln-mw-usk]] The chronicler Adam of Usk wrote that only maidens of noble birth were "
        "received there, and several of his own kinswomen took the veil at Usk. In 1404, when war had wasted St "
        "Radegund’s chapel, Adam asked the pope for indulgences to bring in alms for it, and in 1440 he was buried at the "
        "priory.[[cite:lln-mw-usk]] Usk was surveyed in June 1536 and closed on 29 August that year, when the prioress, "
        "Ellen Williams, lived there with five other nuns. The nave and north aisle of the priory church are still the "
        "parish church of Usk, and its gatehouse stands.[[cite:lln-mw-usk]]",
        "Usk had great patrons. Elizabeth de Burgh, the lady of Clare and founder of Clare College at Cambridge, confirmed its charter in 1330 and left the nuns £6 13s 4d and two cloths of gold, and Edmund Mortimer, earl of March, and Richard, duke of York, the friend of Llanllugan, were patrons too. Archbishop Pecham visited the priory in 1284, and in 1514 William Bakere asked in his will to be buried before the image of ‘Blessed Mary of the Priory’.[[cite:lln-mw-usk]]",
        "## Closed by the King",
        "The king’s Valor Ecclesiasticus of about 1535 put Llanllugan’s net income at about £22, £13 8s 8d of it from its "
        "churches and £9 6s 0d from its lands at Llanllugan and its grange at Ehudan, and Llanllyr’s at £57 5s 4d. Both "
        "were closed by the king’s order with the smaller houses.[[cite:lln-mw-llanllugan,lln-mw-llanllyr]] Llanllugan was "
        "closed in 1536, with three nuns left, and its site was granted to Sir Arthur Darcy.[[cite:lln-mw-llanllugan,lln-lewis]] "
        "Llanllyr was surveyed on 29 September 1536 and closed on 26 February 1537. Its last abbess, Elizabeth Baynham, "
        "had about eight nuns with her.[[cite:lln-mw-llanllyr]]",
        "## The Lloyds of Llanllyr",
        "After the closing, Llanllyr passed to a Welsh family. It became the property of the Lloyds: Hugh Lloyd, third son "
        "of Llewelyn Lloyd of Castle Howel, held it, and after him his son Morgan Lloyd. The heiress Bridget Lloyd married "
        "Richard, Earl of Carbery, who sold the estate to her cousin Thomas Lloyd of Wernvylig, who gave it to his brother "
        "William Lloyd; the last of William’s line sold it to the Lewes family of Llysnewydd.[[cite:lln-meyrick]] Samuel Meyrick, writing in 1808, recorded that a "
        "body in a lead coffin had been dug up in the garden a few years before, and that a cottage about a mile to the "
        "west was said to have been the nuns’ chapel.[[cite:lln-meyrick]] It is told that a covered, paved way once ran from the nunnery to that chapel, along which the nuns walked to pray before the image of a saint kept there.[[cite:lln-meyrick]] The present house was first built in the early "
        "nineteenth century and remodelled in 1872–74, and its lodge stands by the road.[[cite:lln-cadw-lodge]] Nothing of "
        "the nunnery stands above the ground; the site lies within the gardens and park of the house, in private "
        "hands.[[cite:lln-mw-llanllyr]]",
        "Two Welsh lords, a prince of Deheubarth and a lord of Cydewain, gave the women of Wales a share in the life of the "
        "white monks. At Llanllyr the nuns prayed on ground that had been given to God six hundred years before them, and "
        "at Llanllugan they kept so strict a rule that a nun from England asked to join them. Dafydd ap Gwilym sang of "
        "them in their white habits, the bishops of St Asaph and a duke of York stood by them, and the king closed them "
        "within a year of each other. Their buildings are gone, but the church of Llanllugan still stands in its quiet "
        "valley, and the abbess still kneels in its window.",
        "-> place-strata-marcella.html | Strata Marcella, the mother house of Llanllugan",
        "-> place-strataflorida.html | Strata Florida, the mother house of Llanllyr",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, founder of Llanllyr",
        "-> place-cantref-cydewain.html | Cydewain, the cantref of Llanllugan’s founder",
        "-> person-llorcan-wyddel.html | Llorcan Wyddel, whose name Llanllugan keeps",
        "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym, who sang of Llanllugan",
        "-> town-llanfair-caereinion.html | Llanfair Caereinion, whose tithes the nuns held",
        "-> person-adam-of-usk.html | Adam of Usk, buried at the nuns’ priory",
        "-> town-usk.html | Usk, home of the Benedictine nuns",
        "-> story-inscribed.html | The early inscribed stones of Wales, the Llanllyr stone among them",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Ymhlith abatai’r mynaich gwynion yng Nghymru safai dau dŷ o leianod Sistersaidd, a rhoddion arglwyddi Cymreig oedd "
        "y ddau. Sefydlwyd Llanllugan, ym mryniau Powys, gan Faredudd ap Rhobert, arglwydd Cedewain, "
        "a Llanllŷr, ar lan afon Aeron yng Ngheredigion, gan yr Arglwydd Rhys, tywysog Deheubarth. Am fwy na thri chan "
        "mlynedd bu lleianod Cymreig yn gweddïo ynddynt, ac mae eglwys Llanllugan yn dal i sefyll, ag abades o’r bymthegfed "
        "ganrif ar ei gliniau yn ei ffenestr ddwyreiniol.[[cite:lln-mw-llanllugan,lln-mw-llanllyr,lln-rcahmw]]",
        "|| Sefydlu Llanllugan | Rhwng 1170 a 1190, gan Faredudd ap Rhobert[[cite:lln-mw-llanllugan]]",
        "|| Ei fam-dŷ | Ystrad Marchell[[cite:lln-mw-llanllugan]]",
        "|| Sefydlu Llanllŷr | Cyn 1197, gan yr Arglwydd Rhys[[cite:lln-mw-llanllyr]]",
        "|| Ei fam-dŷ | Ystrad Fflur[[cite:lln-mw-llanllyr]]",
        "|| Cysegriad | Y ddau i’r Forwyn Fair[[cite:lln-mw-llanllugan,lln-mw-llanllyr]]",
        "|| Cau | Llanllugan 1536; Llanllŷr 26 Chwefror 1537[[cite:lln-mw-llanllugan,lln-mw-llanllyr]]",
        "|| I’w weld | Eglwys y Santes Fair, Llanllugan; carreg Llanllŷr[[cite:lln-cadw-church,lln-cisp]]",
        "## Lleianod Gwynion Cymru",
        "Daeth y Sistersiaid i Gymru yn y ddeuddegfed ganrif, a chymerodd tywysogion Cymru hwy at eu calon. Yng Ngwynedd, "
        "Powys a Deheubarth rhoddodd y tywysogion dir iddynt, ac yn dâl rhoddodd y mynaich eu "
        "gweddïau, eu mannau claddu a’u cronicl i’r tywysogion. Cymerodd dau o’r abatai mawr, Ystrad Marchell ym Mhowys ac "
        "Ystrad Fflur yng Ngheredigion, leianod dan eu gofal. Gwisgai’r lleianod abid wen yr urdd, ac roedd John Leland, "
        "hynafiaethydd y brenin, yn dal i alw Llanllŷr yn lleiandy o leianod gwynion wedi i’r tŷ "
        "ddiflannu.[[cite:lln-mw-llanllugan,lln-mw-llanllyr,lln-lbs-llyr]]",
        "## Llanllugan yng Nghedewain",
        "Saif Llanllugan ym mryniau hen gantref Cedewain, tua phedair milltir i’r de-orllewin o Lanfair Caereinion, wrth "
        "darddiad afon fach Rhiw, sy’n llifo tua’r dwyrain i ymuno â Hafren yn Aberriw.[[cite:lln-lewis]] Mae’r lle yn hen. "
        "Enwodd y bardd Cynddelw ef, yn ei gân i Sant Tysilio yn y ddeuddegfed ganrif, ymhlith eglwysi Tysilio fel ‘Llann "
        "llugyrn llogaut offerenn’, Llanllugyrn a’i changell i’r offeren. Llugyrn yw’r ffurf Gymraeg ar yr enw Gwyddeleg "
        "Lorcan, ac mae’r eglwys yn cadw enw Llorcan Wyddel.[[cite:lln-lbs-llorcan]]",
        "Sylfaenydd y lleiandy oedd Maredudd ap Rhobert, arglwydd Cedewain, a fu farw yn 1244. Fe’i sefydlodd, yn ôl "
        "cyfrif Monastic Wales, rhwng 1170 a 1190, a’i osod dan ofal abaty Ystrad Marchell, tŷ Sistersaidd Powys ar lan "
        "Hafren ger y Trallwng.[[cite:lln-mw-llanllugan]] Erbyn tua 1217 roedd siarter wedi’i llunio i arglwydd Cedewain yn "
        "rhoi tir o gwmpas Llanllugan a thu hwnt i’r lleianod, ac ysgrifennwyd yr enw ei hun am y tro cyntaf, fel "
        "Llanlugan, yn 1239.[[cite:lln-cpat]] Fe’i cysegrwyd i’r Forwyn Fair, yn esgobaeth Llanelwy, a hwn oedd yr unig dŷ "
        "i ferched crefyddol yng ngogledd Cymru.[[cite:lln-mw-llanllugan,lln-cadw-church]]",
        "## Eglwysi a Degwm y Lleianod",
        "Helpodd esgobion Llanelwy y tŷ i fyw. Yn 1239 rhoddodd yr Esgob Hywel ddegwm Llanfair i’r lleianod, ac erbyn 1253 "
        "mae’n ymddangos bod y rheithoraeth gyfan yn eiddo iddynt. Yn 1263 rhoddodd yr Esgob Anian hanner elw eglwys "
        "Llanllwchaearn, ger y Drenewydd, iddynt.[[cite:lln-mw-llanllugan]] Gosodwyd rhodd Llanfair allan yn ofalus: roedd yn cynnwys cyfrannau meibion Sulien a Morfran ap Mwrog, a chadwodd yr esgob yn ôl ddim ond y gyfran a dynnai ei hun fel rheithor Meifod, hyd nes y deuai honno hefyd yn wag.[[cite:lln-mw-llanllugan]] Perthynai eglwys Betws Cedewain iddynt "
        "hefyd.[[cite:lln-lewis]] Yr eglwysi hyn oedd nerth y tŷ, oherwydd bach oedd ei dir ei hun. Cafodd y Taxatio tua "
        "1291 ddwy carucate a hanner o dir a rhenti gwerth £1 1s 0c, a dim ond wyth buwch.[[cite:lln-mw-llanllugan]]",
        "Nid oedd erioed yn gymuned fawr. Yn 1377 roedd yno abades, pedair lleian a chaplan, ac yn nhreth y pen 1381 roedd "
        "yr abades i dalu 14s 10c a phob un o bedair lleian 3s 4c.[[cite:lln-cpat,lln-mw-llanllugan]] Er hynny roedd ei "
        "enw’n uchel. Yn 1530 gofynnodd lleian o’r enw Katherine Dodd am ganiatâd i adael tŷ Awstinaidd Limebrook, dros y "
        "ffin, a symud i Lanllugan i fyw ‘bywyd sancteiddiach’, am fod y rheol yno’n cael ei chadw’n llymach a’r lleianod "
        "yn byw’n symlach.[[cite:lln-mw-llanllugan]]",
        "Gellir olrhain ystâd y lleianod ar y map o hyd. Pan gaewyd y tŷ, enwodd cyfrif cyntaf y brenin o’i diroedd drefgorddau’r plwyf yn Ehudan, Llan a Chowney, ac mae’r Valor yn dangos bod y faenor yn Ehudan yn un o brif ffynonellau incwm y lleianod eu hunain.[[cite:lln-rcahmw,lln-mw-llanllugan]] Rhedai’r stiward yr ystâd honno o lys wrth ymyl yr eglwys, a’r caeau wrth ei ymyl oedd dôl y llys hwnnw.[[cite:lln-rcahmw]]",
        "## Yr Abades yn y Ffenestr",
        "Roedd gan y tŷ gyfaill mawr yn y bymthegfed ganrif. Roedd Rhisiart, dug Efrog, tad Edward IV, yn noddwr hael i Lanllugan, ac mae Monastic Wales yn ei gysylltu â’i wydr "
        "lliw.[[cite:lln-mw-llanllugan]] Mae’r gwydr yno o hyd. Yn ffenestr ddwyreiniol eglwys y Santes Fair mae’r "
        "Croeshoeliad yn llenwi’r rhan ganol, mae tarian arfau’r brenin ar un ochr, ac yn y panel isaf ar y chwith mae "
        "abades â’i chwfl am ei phen ar ei gliniau mewn gweddi.[[cite:lln-rcahmw]] Cofnodwyd darn â’r dyddiad MCCCCLIII, "
        "1453, yn y ffenestr cyn 1908, ac mae’r geiriau ‘Orate pro bono…’, gweddïwch dros y da…, i’w gweld o hyd ymhlith y "
        "darnau.[[cite:lln-rcahmw,lln-mw-llanllugan]] Rhoddwyd y gwydr yn ôl at ei gilydd yn 1891.[[cite:lln-cadw-church]] Yn 1873, medd plac pren y tu mewn, dyfarnwyd £25 i ailseddu ac adfer yr eglwys.[[cite:lln-cadw-church]] "
        "Dyma lun o abades Gymreig, wedi’i wneud yn ei hoes ei hun, ar ei gliniau yn yr eglwys lle gweddïai.",
        "## Eglwys y Santes Fair Heddiw",
        "Daeth eglwys y lleiandy yn eglwys y plwyf, ac felly y goroesodd. Mae Cadw yn ei rhestru fel eglwys wledig fechan "
        "sydd wedi’i chadw’n dda ac sy’n cadw ei chymeriad o’r bymthegfed ganrif bron heb ei gyffwrdd: un ystafell ddi-dor "
        "i’r corff a’r gangell, porth deheuol a chlochdwr syml yn y pen gorllewinol.[[cite:lln-cadw-church]] Mae gan ei "
        "hen do drawstiau croes bwaog a rhwyllau cwsbiog a dwy res o freichiau gwynt cwsbiog, ac mae’r bedyddfaen crwn "
        "bychan o tua 1200.[[cite:lln-cadw-church]] Arweiniai drysau sydd bellach wedi’u cau yn y muriau deheuol a "
        "gogleddol allan i’r clwysty ac adeiladau’r lleianod, a safai ar y tir gwastad i’r de uwchben afon "
        "Rhiw.[[cite:lln-cadw-church,lln-rcahmw]] Wrth ymyl y fynwent, saif ffermdy ffrâm bren Tynllan, o ddechrau’r "
        "ail ganrif ar bymtheg, ar safle rhan o’r lleiandy, lle cynhaliai’r stiward lys y faenor gynt.[[cite:lln-rcahmw]]",
        "## Dafydd ap Gwilym a Llanllugan",
        "Mae lle i leianod Llanllugan ym marddoniaeth fwyaf Cymru’r Oesoedd Canol. Nododd y Comisiwn Brenhinol yn 1911 fod "
        "y tŷ wedi’i ddathlu ym marddoniaeth Dafydd ap Gwilym.[[cite:lln-rcahmw]] Yn un o’i gywyddau mae Dafydd yn anfon ei "
        "lattai at dŷ merched Mair, ‘Llugan lle mae rhai lliwgalch’, sef abid wen y lleianod "
        "Sistersaidd.[[cite:lln-dg-1873,lln-dg-loomis]] Mae’n eu darlunio yn eu heglwys a’u hundy ac yn eu galw’n "
        "‘Gwenoliaid cwfeniaid côr’, ‘Chwiorydd bedydd bob un’ i Forfudd, gwrthrych ei gerddi enwocaf.[[cite:lln-dg-1873,lln-dg-loomis]] "
        "Cerdd serch chwareus yw hi, ac mae’n dangos bod bardd o Geredigion yn y bedwaredd ganrif ar ddeg yn adnabod "
        "Llanllugan wrth ei enw ac yn disgwyl i’w wrandawyr ei adnabod hefyd.",
        "## Llanllŷr ar Lan Aeron",
        "Safai’r ail leiandy yn y de, yn Nyffryn Aeron ger Talsarn, lle tawel dan ynn tal wrth nant o’r "
        "Aeron.[[cite:lln-lbs-llyr,lln-meyrick]] Fe’i sefydlwyd gan yr Arglwydd Rhys, Rhys ap Gruffudd, tywysog "
        "Deheubarth, cyn ei farw yn 1197, a’i osod dan ofal Ystrad Fflur, yr abaty a gymerodd dan ei nawdd ei hun ym "
        "mryniau Ceredigion.[[cite:lln-mw-llanllyr]] Disgrifiodd Leland ef fel cell i Ystrad Fflur, deng milltir o’r fam "
        "abaty, ar y briffordd i Aberteifi.[[cite:lln-meyrick]] Ar y dechrau roedd yno tua un ar bymtheg o leianod. Fel "
        "Llanllugan fe’i cysegrwyd i’r Forwyn Fair, ac roedd yn esgobaeth Tyddewi.[[cite:lln-mw-llanllyr]]",
        "Llanllŷr oedd y cyfoethocaf o’r ddau. Rhoddai’r Taxatio tua 1291 drigain dafad a 1,200 erw iddo, gwerth £7 10s 0c "
        "y flwyddyn.[[cite:lln-mw-llanllyr]] Dioddefodd y tŷ yn rhyfel olaf annibyniaeth Cymru: yn "
        "1284 dyfarnwyd 40 marc i’r lleianod am y difrod a wnaed yng ngoresgyniad "
        "Edward.[[cite:lln-mw-llanllyr]] Ysgrifennwyd un o’r llythyrau yn cydnabod y tâl hwnnw dros yr abades gan John o’r "
        "Caeau, mynach o Ystrad Fflur. Nid oedd ei sêl hi ganddo, felly seliodd ef â seliau abadau Ystrad Marchell a Glyn y "
        "Groes, ac felly safodd tri thŷ Sistersaidd Cymreig gyda’i gilydd ar un ddogfen fechan.[[cite:lln-mw-llanllyr]] Yn "
        "1299 rhyddhaodd y Frenhines Margaret, gwraig Edward I, yr abades o ddirwy am dorri derwen yng nghoedwig frenhinol "
        "Killellewresse.[[cite:lln-mw-llanllyr]]",
        "## Carreg Llanllŷr",
        "Roedd Llanllŷr yn lle sanctaidd ymhell cyn yr Arglwydd Rhys. Yn 1859 dygwyd piler carreg toredig o Lanllŷr i "
        "gyfarfod Cymdeithas Hynafiaethau Cymru yn Aberteifi. Bu’n bostyn llidiart, a holltwyd hi i lawr coes ei chroes, "
        "ac ni chafwyd yr hanner arall erioed.[[cite:lln-westwood,lln-cisp]] Arni mae croes gylch, ac wrth ochr y groes "
        "bedair llinell o Ladin yn llythrennau crynion yr eglwys gynnar. Darllenodd Syr John Rhŷs hwy yn 1894, a chytunodd "
        "Nash-Williams:[[cite:lln-cisp]]",
        "> TESQUITUS DITOC MADOMNUAC OCCON FILIUS ASAITGEN DEDIT | Carreg Llanllŷr",
        "‘Y llain fach o dir gwyllt, eiddo Ditoc, a roddodd Occon fab Asaitgen i Madomnuac.’ Cofnod o rodd o dir i eglwys "
        "yw hi, a wnaed yn y seithfed ganrif neu’n fuan wedyn. Dyddiodd Rhŷs hi i tua 600–650, ac mae ysgolhaig "
        "diweddarach yn darllen y gair cyntaf fel meudwyfa, mynachlog fechan.[[cite:lln-cisp]] Chwe chan mlynedd cyn i’r "
        "lleianod ddod, rhoddodd rhywun y tir hwn ar lan Aeron i Dduw, ac mae’r garreg yn dal i sefyll yn Llanllŷr, mewn "
        "cilfach ym mur yr ardd.[[cite:lln-cisp]]",
        "Cymerodd ei darllen fwy na deng mlynedd ar hugain. Tynnodd J. O. Westwood ei llun i Archaeologia Cambrensis yn 1863 ond methodd ei darllen, a phan ymwelodd y Gymdeithas â Phlas Llanllŷr, cartref y Cyrnol Lewis, yn 1878, roedd y garreg yn gorwedd mewn cae ger yr adeiladau allan, a dywedwyd wrth yr aelodau fod ei hanner arall yn rhan o fur y plas.[[cite:lln-westwood,lln-cisp]] Yna trodd y Cyrnol Lewis y garreg wyneb i waered am gyfnod, i ladd y cen, ac ym mis Ebrill 1894 golchodd Rhŷs y llythrennau’n lân a darllen y cyfan ond y llinell gyntaf. Gair prin yw tesquitus: mae un astudiaeth ddiweddar yn ei olrhain i Etymologiae Isidore o Sevilla, lle mae’n golygu lle garw, gwyllt, ac yn darllen y garreg fel rhodd o fynachlog.[[cite:lln-cisp]]",
        "## Merched Crefyddol Eraill Cymru’r Oesoedd Canol",
        "Nid oedd y ddau dŷ Sistersaidd ar eu pennau eu hunain. Ym Mrynbuga, yng Ngwent, gosododd Richard de Clare leianod "
        "Benedictaidd cyn 1135. Roedd eu priordy hwy, y Santes Fair, yn enwog am gysegrfa Santes Radegund ac yn denu "
        "pererinion; dechreuodd gyda phump o leianod a thyfu i dair ar ddeg.[[cite:lln-mw-usk]] Ysgrifennodd y "
        "croniclydd Adda o Frynbuga mai dim ond merched o waed bonheddig a dderbynnid yno, a chymerodd sawl un o’i "
        "berthnasau ei hun y wisg ym Mrynbuga. Yn 1404, wedi i ryfel ddifrodi capel Radegund, gofynnodd Adda i’r pab am "
        "faddeuebau i ddenu elusen ato, ac yn 1440 fe’i claddwyd yn y priordy.[[cite:lln-mw-usk]] Arolygwyd Brynbuga ym "
        "Mehefin 1536 a’i gau ar 29 Awst y flwyddyn honno, pan oedd y briores, Ellen Williams, yn byw yno gyda phump o "
        "leianod eraill. Corff ac eil ogleddol eglwys y priordy yw eglwys blwyf Brynbuga o hyd, ac mae ei phorthdy’n "
        "sefyll.[[cite:lln-mw-usk]]",
        "Roedd gan Frynbuga noddwyr mawr. Cadarnhaodd Elizabeth de Burgh, arglwyddes Clare a sylfaenydd Coleg Clare yng Nghaergrawnt, ei siarter yn 1330 a gadael £6 13s 4c a dau frethyn aur i’r lleianod, ac roedd Edmund Mortimer, iarll y Mers, a Rhisiart, dug Efrog, cyfaill Llanllugan, yn noddwyr hefyd. Ymwelodd yr Archesgob Pecham â’r priordy yn 1284, ac yn 1514 gofynnodd William Bakere yn ei ewyllys am gael ei gladdu o flaen delw ‘Mair Fendigaid y Priordy’.[[cite:lln-mw-usk]]",
        "## Eu Cau gan y Brenin",
        "Rhoddodd Valor Ecclesiasticus y brenin, tua 1535, incwm clir Llanllugan yn tua £22, £13 8s 8c ohono o’i eglwysi a "
        "£9 6s 0c o’i diroedd yn Llanllugan a’i faenor yn Ehudan, ac incwm Llanllŷr yn £57 5s 4c. Caewyd y ddau ar orchymyn "
        "y brenin gyda’r tai llai.[[cite:lln-mw-llanllugan,lln-mw-llanllyr]] Caewyd Llanllugan yn 1536, a thair lleian ar "
        "ôl, a rhoddwyd ei safle i Syr Arthur Darcy.[[cite:lln-mw-llanllugan,lln-lewis]] Arolygwyd Llanllŷr ar 29 Medi 1536 "
        "a’i gau ar 26 Chwefror 1537. Roedd gan ei habades olaf, Elizabeth Baynham, tua wyth lleian gyda "
        "hi.[[cite:lln-mw-llanllyr]]",
        "## Llwydiaid Llanllŷr",
        "Wedi’r cau, aeth Llanllŷr i deulu Cymreig. Daeth yn eiddo’r Llwydiaid: Hugh Lloyd, trydydd mab Llywelyn Lloyd o "
        "Gastell Hywel, a’i daliai, ac ar ei ôl ei fab Morgan Lloyd. Priododd yr aeres Bridget Lloyd â Richard, Iarll "
        "Carbery, a werthodd yr ystâd i’w chefnder Thomas Lloyd o Wernfylig, a’i rhoddodd i’w frawd "
        "William Lloyd; gwerthodd yr olaf o linach William hi i deulu Lewes o Lysnewydd.[[cite:lln-meyrick]] Cofnododd Samuel Meyrick, wrth ysgrifennu yn 1808, fod corff mewn arch blwm "
        "wedi’i godi o’r ardd ychydig flynyddoedd ynghynt, a bod sôn mai bwthyn tua milltir i’r gorllewin oedd capel y "
        "lleianod.[[cite:lln-meyrick]] Dywedir bod llwybr palmantog dan do unwaith yn rhedeg o’r lleiandy i’r capel hwnnw, ac ar hyd-ddo y cerddai’r lleianod i weddïo o flaen delw sant a gedwid yno.[[cite:lln-meyrick]] Codwyd y plas presennol gyntaf ar ddechrau’r bedwaredd ganrif ar bymtheg a’i "
        "ailwampio yn 1872–74, ac mae ei borthdy’n sefyll wrth y ffordd.[[cite:lln-cadw-lodge]] Nid oes dim o’r lleiandy "
        "yn sefyll uwchben y ddaear; mae’r safle o fewn gerddi a pharc y plas, mewn dwylo preifat.[[cite:lln-mw-llanllyr]]",
        "Rhoddodd dau arglwydd Cymreig, tywysog Deheubarth ac arglwydd Cedewain, ran i ferched Cymru ym mywyd y mynaich "
        "gwynion. Yn Llanllŷr gweddïai’r lleianod ar dir a roddwyd i Dduw chwe chan mlynedd o’u blaen, ac yn Llanllugan "
        "cadwent reol mor llym nes i leian o Loegr ofyn am gael ymuno â hwy. Canodd Dafydd ap Gwilym iddynt yn eu habidau "
        "gwynion, safodd esgobion Llanelwy a dug Efrog gyda hwy, a chaeodd y brenin hwy o fewn blwyddyn i’w gilydd. Mae eu "
        "hadeiladau wedi mynd, ond mae eglwys Llanllugan yn dal i sefyll yn ei dyffryn tawel, ac mae’r abades yn dal ar ei "
        "gliniau yn ei ffenestr.",
        "-> place-strata-marcella.html | Ystrad Marchell, mam-dŷ Llanllugan",
        "-> place-strataflorida.html | Ystrad Fflur, mam-dŷ Llanllŷr",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, sylfaenydd Llanllŷr",
        "-> place-cantref-cydewain.html | Cedewain, cantref sylfaenydd Llanllugan",
        "-> person-llorcan-wyddel.html | Llorcan Wyddel, y mae Llanllugan yn cadw’i enw",
        "-> person-dafydd-ap-gwilym.html | Dafydd ap Gwilym, a ganodd i Lanllugan",
        "-> town-llanfair-caereinion.html | Llanfair Caereinion, y daliai’r lleianod ei degwm",
        "-> person-adam-of-usk.html | Adda o Frynbuga, a gladdwyd ym mhriordy’r lleianod",
        "-> town-usk.html | Brynbuga, cartref y lleianod Benedictaidd",
        "-> story-inscribed.html | Cerrig arysgrifenedig cynnar Cymru, carreg Llanllŷr yn eu plith",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
