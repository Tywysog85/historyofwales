"""Dinas Dinorwig, Llanddeiniolen, Arfon: the hill fort on a ridge between Bangor and Caernarfon where an early stone-walled
fort was later wrapped in massive banks of earth and rubble, and whose name the district, the slate quarries and the
port of Dinorwig all took. Place id "dinas-dinorwig", so the page is place-dinas-dinorwig.html (the slate-quarry page is
the separate place "dinorwig"). Hillfort batch 3 (17 December 2026), writer c.

Sources read 17 Dec 2026 (prefix ddw-): Coflein (RCAHMW) record 95283, read in the browser on Ifan's PC; Atlas of
Hillforts record WA1656; Archaeologia Cambrensis 99 (1946), W. Gardner, "Dinorwig hill-fort, Llanddeiniolen" (Welsh
Journals search text of its pages); Archaeologia Cambrensis 1861, 1881, 1894 and 1895 notices; Archaeologia Cambrensis
1938, the bronze spearhead from near Dinas Dinorwic; Archaeologia Cambrensis 148 (1999), the Cae Metta excavations of
R. G. Livens; Cymru 32 (1907), E. Foulkes, "Llys Dinorwig"; Cymru 54 (1918), "Dinorwig"; Y Llenor 11 (1932), "Hen
atgofion"; Tacitus, Agricola 18 (Church and Brodribb, Perseus); roman-britain.co.uk on Dinas Dinorwig.
No excavation of the fort itself has been published, and the page says so plainly. Distances in miles."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"

CITES["ddw-coflein"] = src(
    "Coflein 95283", "Coflein 95283", "Dinas Dinorwig Hillfort (NPRN 95283)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), from the Caernarvonshire Inventory, vol. II, no. 1170",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), o Restr Sir Gaernarfon, cyf. II, rhif 1170",
    "The fort sits on one of the summits of a long ridge running north-east to south-west; on the north-west the ground "
    "falls steeply to a small tributary of the Seiont, and on the south-east less steeply to the marshy valley where the "
    "Cegin rises. An inner wall enclosing about one hectare is surrounded by two massive ramparts of earth and rubble; the "
    "larger of the two entrances through the wall is obstructed by the inner rampart, showing that the ramparts are later "
    "than the wall; the outer rampart has a ditch some 4 m wide for most of its circuit; on the north a wedge-shaped "
    "annexe lies between the outer rampart and the steep slope; one hut is visible inside on the west, as a hollow.",
    "Saif y gaer ar un o gopaon cefnen hir sy’n rhedeg o’r gogledd-ddwyrain i’r de-orllewin; ar y gogledd-orllewin mae’r "
    "tir yn disgyn yn serth at un o ffrydiau’r Seiont, ac ar y de-ddwyrain yn llai serth at y dyffryn corsiog lle tardd "
    "afon Cegin. Mae mur mewnol yn amgáu tua hectar, ac o’i amgylch ddau ragfur anferth o bridd a rwbel; mae’r rhagfur "
    "mewnol yn cau’r fwyaf o’r ddwy fynedfa drwy’r mur, sy’n dangos bod y rhagfuriau’n ddiweddarach na’r mur; mae ffos tua 4 "
    "m o led wrth y rhagfur allanol am y rhan fwyaf o’i gylch; ar y gogledd mae atodiad ar ffurf lletem rhwng y rhagfur "
    "allanol a’r llethr serth; gwelir un cwt y tu mewn ar y gorllewin, yn bant.",
    url="https://coflein.gov.uk/en/site/95283")

CITES["ddw-atlas"] = src(
    "Atlas of Hillforts WA1656", "Atlas of Hillforts WA1656", "Dinas Dinorwig (record WA1656)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford",
    "Atlas Bryngaerau Prydain ac Iwerddon, Prifysgol Rhydychen",
    "Substantial contour fort at 169 m on a long ridge between the headwaters of the Cegin and a stream running to the "
    "Seiont; internal area 1 ha; two phases, from a simple stone-walled enclosure to a massive multivallate fort with "
    "three earth and rubble glacis banks (rare for north Wales), up to 12 m thick and 9 m high, with deep ditches; the "
    "stone rampart about 3.3 m thick with a simple entrance on the east and a smaller one on the west; a possible bronze "
    "spearhead found; no dating evidence. Investigations: RCAHMW 1948-54; Gwynedd Archaeological Trust 1985, 1988, 1991 "
    "and 1996, the defended enclosures survey 2004-5 and an evaluation in 2007; scheduled monument CN017.",
    "Caer gyfuchlin sylweddol ar 169 m ar gefnen hir rhwng blaenau’r Cegin a nant sy’n rhedeg i’r Seiont; arwynebedd "
    "mewnol 1 ha; dau gyfnod, o glostir syml â mur cerrig i gaer aml-glawdd anferth â thri chlawdd llethr o bridd a rwbel "
    "(prin yng ngogledd Cymru), hyd at 12 m o drwch a 9 m o uchder, â ffosydd dwfn; y rhagfur cerrig tua 3.3 m o drwch â "
    "mynedfa syml ar y dwyrain ac un lai ar y gorllewin; pen gwaywffon efydd o bosibl; dim tystiolaeth dyddio. "
    "Ymchwiliadau: CBHC 1948-54; Ymddiriedolaeth Archaeolegol Gwynedd 1985, 1988, 1991 a 1996, arolwg y clostiroedd "
    "amddiffynnol 2004-5 a gwerthusiad yn 2007; heneb gofrestredig CN017.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1656.html")

CITES["ddw-gardner"] = src(
    "Gardner, Arch. Camb. 1946", "Gardner, Arch. Camb. 1946", "Dinorwig hill-fort, Llanddeiniolen, Caernarvonshire",
    "Willoughby Gardner, Archaeologia Cambrensis 99 (1946), Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 99 (1946), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In Llanddeiniolen parish, five miles south-south-west of Bangor and five miles east-north-east of Caernarfon, on a "
    "rocky knob on the plateau between the Menai and the mountains. Name: the country people call it Dinas Dinorwig; "
    "‘Dinas’ is a later reduplication of the old word ‘Din’, a fortified place. The site was chosen for its commanding "
    "position and for a spring 50 yards away on the north side; the views take in nearly the whole of Anglesey with "
    "Holyhead Mountain and its fort of Caer y Twr, the Great Orme 18 miles to the north-east, the Dinas on Penmaenmawr 12 "
    "miles away, Snowdon in full view 8 miles south-south-west and Yr Eifl 18 miles to the south-west. The stone rampart "
    "(Rampart 1) had an outer revetting wall of large boulders and slabs, some still standing; in 1810 Fenton saw it "
    "‘marked by a double line of upright stones set close’; its north-east entrance was blocked by the later Rampart 2, "
    "of earth thrown up about 7 ft on the south-east; the north-west entrance had an elaborate approach like that at Y "
    "Corddyn near Abergele; the annexe on the north probably sheltered cattle near the spring; the fortifications are, "
    "for its size, ‘wide-spreading and of great strength’. The interior has been much cultivated; the one visible hut, "
    "near the north-west entrance, about 90 ft round, was noted by Pennant. No relics are known from inside the fort; "
    "a bronze spearhead of Irish type was found near it, and a coin of Trajan Decius (AD 249-251) somewhere near Dinas "
    "Dinorwig. Leland and Camden left no description; a plan by H. Barber in 1856 shows a modern fence wall; Babington "
    "recorded continued stone-robbing in 1881. Only excavation can give its date. Fig. 1 maps the 21 most important "
    "native hill-forts of Snowdonia and its surroundings with the Roman forts, lettered A to E.",
    "Ym mhlwyf Llanddeiniolen, pum milltir i’r de-dde-orllewin o Fangor a phum milltir i’r dwyrain-gogledd-ddwyrain o "
    "Gaernarfon, ar gnwc creigiog ar y llwyfandir rhwng y Fenai a’r mynyddoedd. Enw: Dinas Dinorwig yw enw pobl y wlad "
    "arni; ailadrodd diweddarach o’r hen air ‘Din’, lle caerog, yw ‘Dinas’. Dewiswyd y safle am ei leoliad uchel ac am "
    "ffynnon 50 llath i ffwrdd ar yr ochr ogleddol; mae’r golygfeydd yn cynnwys bron y cyfan o Fôn â Mynydd Caergybi a’i "
    "gaer Caer y Twr, y Gogarth 18 milltir i’r gogledd-ddwyrain, y Dinas ar Benmaenmawr 12 milltir i ffwrdd, yr Wyddfa’n "
    "llawn golwg 8 milltir i’r de-dde-orllewin a’r Eifl 18 milltir i’r de-orllewin. Roedd gan y rhagfur cerrig (Rhagfur 1) "
    "wal allanol o glogfeini a slabiau mawr, rhai’n sefyll o hyd; yn 1810 gwelodd Fenton ef wedi’i farcio gan res ddwbl o "
    "feini unionsyth yn agos at ei gilydd; caewyd ei fynedfa ogledd-ddwyreiniol gan Ragfur 2 diweddarach, o bridd wedi’i "
    "daflu i fyny tua 7 troedfedd ar y de-ddwyrain; roedd i’r fynedfa ogledd-orllewinol ddull mynd ati cywrain fel yr un "
    "yn Y Corddyn ger Abergele; mae’n debyg i’r atodiad ar y gogledd gysgodi gwartheg ger y ffynnon; mae’r amddiffynfeydd, "
    "o ystyried ei maint, yn ‘llydan ac yn gryf iawn’. Bu llawer o aredig y tu mewn; nododd Pennant yr unig gwt gweladwy, "
    "ger y fynedfa ogledd-orllewinol, tua 90 troedfedd o gwmpas. Ni wyddys am greiriau o’r tu mewn i’r gaer; cafwyd pen "
    "gwaywffon efydd o fath Gwyddelig gerllaw, a darn arian Trajan Decius (249-251 OC) rywle ger Dinas Dinorwig. Ni adawodd "
    "Leland na Camden ddisgrifiad; mae cynllun gan H. Barber yn 1856 yn dangos wal ffens fodern; cofnododd Babington "
    "ddwyn cerrig parhaus yn 1881. Dim ond cloddio a all roi ei dyddiad. Mae ffig. 1 yn mapio’r 21 bryngaer frodorol "
    "bwysicaf yn Eryri a’r cyffiniau gyda’r caerau Rhufeinig, A i E.",
    url=_WJ + "4718179/4740418/310")

CITES["ddw-spear"] = src(
    "Arch. Camb. 1938, spearhead", "Arch. Camb. 1938, pen gwaywffon", "A bronze spear-head from Caernarvonshire",
    "Archaeologia Cambrensis 93 (1938), Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis 93 (1938), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "A bronze spearhead from the neighbourhood of Dinas Dinorwic (Ordnance Survey 6-inch sheet Caernarvonshire XI SE), "
    "205 mm (slightly over 8 inches) long, highly polished since its discovery; Gardner (1946) adds that it was of Irish "
    "type, formerly in the collection of Griffith Ellis of Llanberis, later in the University Museum of Archaeology at "
    "Cambridge, and found on a farm called Fron Chwith.",
    "Pen gwaywffon efydd o gyffiniau Dinas Dinorwig (dalen 6 modfedd yr Arolwg Ordnans, Sir Gaernarfon XI SE), 205 mm "
    "(ychydig dros 8 modfedd) o hyd, wedi’i loywi’n fawr ers ei ddarganfod; ychwanega Gardner (1946) ei fod o fath "
    "Gwyddelig, gynt yng nghasgliad Griffith Ellis o Lanberis, yn ddiweddarach yn Amgueddfa Archaeoleg y Brifysgol yng "
    "Nghaergrawnt, ac iddo gael ei gael ar fferm o’r enw Fron Chwith.",
    url=_WJ + "4718179/4738154/197")

CITES["ddw-archcamb19"] = src(
    "Arch. Camb. 1861, 1881, 1894", "Arch. Camb. 1861, 1881, 1894",
    "Notices of Dinas Dinorwig in the nineteenth-century Archaeologia Cambrensis",
    "Cambrian Archaeological Association, Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru, Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "1861: a writer who visited Dinas Dinorwig, Llys Dinorwig, Dinas Mawr and a ‘Camp’ in 1860 found none of the round "
    "hut foundations seen in other forts, and traced old lanes from Pentir by Dinas Dinorwig along the Seiont to "
    "Segontium, perhaps on the line of a Roman road. 1881 (Church Stretton meeting): at Dinas Dinorwig ‘a well defended "
    "covered way leads to a copious spring just outside of and below the fortress’. 1894: ‘an early British fortified "
    "camp and beacon station in the parish of Llanddeiniolen’, oblong like the hill, its inside about 400 feet long; the "
    "Association’s members stopped there on their excursion of 20 July 1894. 1865: a small walled fort near Llanberis "
    "was the seat of ‘some chieftain of moderate power, inferior greatly to the possessor of such a place as Dinas "
    "Dinorwig’. 1861: the gateways compared with those of Carn Brea in Cornwall. 1881: Babington judged Din Lligwy and "
    "similar Anglesey forts later in build than Dinas Dinorwig, their upright stones bearing a far greater proportion to "
    "the mass of the defences.",
    "1861: ni chafodd awdur a ymwelodd â Dinas Dinorwig, Llys Dinorwig, Dinas Mawr a ‘Gwersyll’ yn 1860 ddim o sylfeini "
    "cytiau crwn caerau eraill, ac olrheiniodd hen lonydd o Bentir heibio i Ddinas Dinorwig ar hyd y Seiont i Segontium, "
    "efallai ar linell ffordd Rufeinig. 1881 (cyfarfod Church Stretton): yn Ninas Dinorwig mae ‘ffordd gudd wedi’i "
    "hamddiffyn yn dda’ yn arwain at ffynnon helaeth ychydig y tu allan i’r gaer ac islaw iddi. 1894: ‘gwersyll caerog "
    "Brythonig cynnar a gorsaf goelcerth ym mhlwyf Llanddeiniolen’, yn hirgul fel y bryn, ei du mewn tua 400 troedfedd o "
    "hyd; arhosodd aelodau’r Gymdeithas yno ar eu gwibdaith ar 20 Gorffennaf 1894. 1865: caer fach â mur ger Llanberis "
    "oedd cartref ‘rhyw bennaeth o rym cymedrol’, llawer is na pherchennog lle fel Dinas Dinorwig. 1861: cymharu’r pyrth "
    "â rhai Carn Brea yng Nghernyw. 1881: barnodd Babington fod Din Lligwy a chaerau tebyg ym Môn yn ddiweddarach eu "
    "hadeiladwaith na Dinas Dinorwig, a’u meini unionsyth yn rhan lawer mwy o’r amddiffynfeydd.",
    url=_WJ + "2919943/3004821/91")

CITES["ddw-livens"] = src(
    "Arch. Camb. 1999, Cae Metta", "Arch. Camb. 1999, Cae Metta",
    "Excavations by R. G. Livens, between 1971 and 1974, on the enclosed hut group near Cae Metta, Llanddeiniolen",
    "Archaeologia Cambrensis 148 (1999), Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis 148 (1999), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Report on R. G. Livens’s excavations of 1971 to 1974 at the enclosed hut group of Cae Metta, with a map (fig. 12) of "
    "Cae Metta and the other settlements around the hill-fort of Dinas Dinorwig; one of the main features of these "
    "enclosures, according to the Royal Commission, is enclosing walls built in straight sections, as at Cae Metta.",
    "Adroddiad ar gloddio R. G. Livens rhwng 1971 a 1974 yng nghlwstwr cytiau caeedig Cae Metta, â map (ffig. 12) o Gae "
    "Metta a’r aneddiadau eraill o amgylch bryngaer Dinas Dinorwig; un o brif nodweddion y clostiroedd hyn, yn ôl y "
    "Comisiwn Brenhinol, yw muriau amgáu wedi’u codi mewn adrannau syth, fel yng Nghae Metta.",
    url=_WJ + "4718179/4752816/81")

CITES["ddw-foulkes"] = src(
    "Foulkes, Cymru 1907", "Foulkes, Cymru 1907", "Llys Dinorwig",
    "Edward Foulkes, Llanberis, Cymru 32 (1907), Welsh Journals, National Library of Wales",
    "Edward Foulkes, Llanberis, Cymru 32 (1907), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Dinorwig today means a small district at the top of Llanddeiniolen parish on the slope of Elidir, and the great "
    "slate quarries of Mr Assheton Smith of the Faenol are called Dinorwig Quarries. The name has been linked with the "
    "Ordovices, the Romans’ name for one of the British tribes, but its meaning is still dark; a quarryman of an earlier "
    "generation would have explained it as ‘din o’r wîg’, a fort a little out of the woods. Of Llys Dinorwig, the "
    "fourteenth-century poets’ ‘Dinorweg’, there remains a length of very thick, strong wall by the farmhouse, older than "
    "the house; tradition holds that it was once a court of Prince Llywelyn, and after him of Sir Gruffudd Llwyd.",
    "Ardal fechan ym mhen uchaf plwyf Llanddeiniolen ar lethr Elidir yw Dinorwig heddiw, a Chwareli Dinorwig y gelwir "
    "chwareli llechi mawr Mr Assheton Smith o’r Faenol. Cysylltwyd yr enw â’r Ordoficiaid, enw’r Rhufeiniaid ar un o’r "
    "llwythau Brythonaidd, ond mae ystyr yr enw’n dywyll o hyd; byddai chwarelwr o oes gynt wedi’i esbonio fel ‘din o’r "
    "wîg’, dinas neu gaer ychydig allan o’r coed. O Lys Dinorwig, ‘Dinorweg’ beirdd y bedwaredd ganrif ar ddeg, erys darn "
    "o fur trwchus, cadarn wrth yr amaethdy, yn hŷn na’r tŷ; yn ôl traddodiad bu unwaith yn llys i’r Tywysog Llywelyn, ac "
    "ar ei ôl i Syr Gruffudd Llwyd.",
    url="https://journals.library.wales/view/1356250/1360815/114", lang="cy")

CITES["ddw-cymru1918"] = src(
    "Cymru 1918, Dinorwig", "Cymru 1918, Dinorwig", "Dinorwig",
    "Cymru 54 (1918), Welsh Journals, National Library of Wales",
    "Cymru 54 (1918), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The Record of Caernarvon describes the township of Dinorwig as a tref gyfrif, a bond township, held by Adda Ddu, "
    "Einion Fychan and others of the king’s bondmen, who paid their rent together. In 1408 lands in Dinorwig formerly "
    "held by Meurig ap Gruffydd ap Tudur were granted for life to an Englishman or Norman named Nicholas Saxton, for two "
    "grey greyhounds every year, at a time when Owain Glyndŵr was at the height of his power. The name Pen y Dinas still "
    "remains, keeping the memory of the old fort.",
    "Mae Record of Caernarvon yn disgrifio tref Dinorwig fel tref gyfrif, a ddelid gan Adda Ddu, Einion Fychan ac eraill o "
    "gaethion y brenin, a dalai eu rhent ar y cyd. Yn 1408 rhoddwyd tiroedd yn Ninorwig, a fu gynt yn nwylo Meurig ap "
    "Gruffydd ap Tudur, am oes i Sais neu Norman o’r enw Nicholas Saxton, am ddau filgi llwyd bob blwyddyn, pan oedd Owain "
    "Glyndŵr yn anterth ei nerth. Erys yr enw Pen y Dinas, yn cadw cof am yr hen ddinas.",
    url="https://journals.library.wales/view/1356250/1367696/46", lang="cy")

CITES["ddw-llenor"] = src(
    "Y Llenor 1932, Hen atgofion", "Y Llenor 1932, Hen atgofion", "Hen atgofion",
    "Y Llenor 11 (1932), Welsh Journals, National Library of Wales",
    "Y Llenor 11 (1932), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The parish church of Llanddeiniolen stands at the foot of the parish beside its oldest settlement, Dinas Dinorwig, "
    "‘one of the largest and most perfect old forts in this part of Wales’, and here was once a bond township; the old "
    "maenor that matches the parish is Dinorwig, and the place now called Dinorwig only took the name by chance in the "
    "nineteenth century; Gwilym Ddu o Arfon sang of Sir Gruffudd Llwyd.",
    "Saif eglwys y plwyf yn Llanddeiniolen ar waelod y plwyf yn ymyl ei sefydliad hynaf, Dinas Dinorwig, ‘un o’r hen "
    "geyrydd mwyaf a pherffeithiaf yn y rhan hon o Gymru’, a bu yma gynt dref daeog; Dinorwig yw’r hen faenor sy’n cyfateb "
    "i’r plwyf, a damwain yn y ganrif ddiwethaf oedd i’r lle a elwir Dinorwig heddiw gael yr enw; canodd Gwilym Ddu o "
    "Arfon am Syr Gruffudd Llwyd.",
    url="https://journals.library.wales/view/1319198/1322029/54", lang="cy")

CITES["ddw-tacitus"] = src(
    "Tacitus, Agricola 18", "Tacitus, Agricola 18", "The Life of Cnaeus Julius Agricola, chapter 18",
    "Tacitus, translated by A. J. Church and W. J. Brodribb (1877), Perseus Digital Library, Tufts University",
    "Tacitus, cyfieithiad A. J. Church a W. J. Brodribb (1877), Perseus Digital Library, Prifysgol Tufts",
    "‘The Ordovices, shortly before Agricola’s arrival, had destroyed nearly the whole of a squadron of allied cavalry "
    "quartered in their territory.’ Agricola gathered veterans and auxiliaries, ‘and as the Ordovices would not venture "
    "to descend into the plain’, led his troops up a hill; he then crossed to Mona.",
    "Ychydig cyn i Agricola gyrraedd, roedd yr Ordoficiaid wedi dinistrio bron y cyfan o adran o wŷr meirch cynghreiriol "
    "a letyai yn eu tiriogaeth. Casglodd Agricola hen filwyr a milwyr cynorthwyol, a chan na fentrai’r Ordoficiaid ddod i "
    "lawr i’r gwastadedd, arweiniodd ei filwyr i fyny bryn; yna croesodd i Fôn.",
    url="https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.02.0081%3Achapter%3D18")

CITES["ddw-rb"] = src(
    "Roman Britain: Dinas Dinorwig", "Roman Britain: Dinas Dinorwig", "Dinas Dinorwig, Iron Age hillfort",
    "roman-britain.co.uk", "roman-britain.co.uk",
    "‘Dinas Dinorwig, Fort of the Ordovices’: thought to have been part of the territory of the Ordovices, and ‘Dinorwig’ "
    "taken to mean ‘Fort of the Ordovices’; the Romans used local slate in building Segontium, and slate from the valley "
    "went into Caernarfon Castle; the enclosed hut groups of Cae Metta lie a little more than half a mile away and "
    "Segontium about four miles.",
    "‘Dinas Dinorwig, caer yr Ordoficiaid’: credir ei bod yn rhan o diriogaeth yr Ordoficiaid, a deellir ‘Dinorwig’ i "
    "olygu ‘caer yr Ordoficiaid’; defnyddiodd y Rhufeiniaid lechi lleol i godi Segontium, ac aeth llechi o’r dyffryn i "
    "Gastell Caernarfon; mae clwstwr cytiau Cae Metta ychydig dros hanner milltir i ffwrdd a Segontium tua phedair milltir.",
    url="https://www.roman-britain.co.uk/places/dinas_dinorwig")

LONG["dinas-dinorwig"] = dict(
    en=[
        "Dinas Dinorwig is a great hill fort on a ridge in Arfon, in the parish of Llanddeiniolen, five miles from Bangor and "
        "five miles from Caernarfon, on the high ground between the Menai Strait and the mountains of Eryri. It is two forts "
        "in one: an older fort with a wall of stone, later wrapped in huge banks of earth and rubble that are rare in north "
        "Wales. Its name has spread far beyond the hill, to the old township and manor of Dinorwig, to the slate quarries on "
        "the slope of Elidir and to Port Dinorwic on the Menai.[[cite:ddw-gardner,ddw-coflein,ddw-atlas,ddw-foulkes]]",
        "|| Where | Llanddeiniolen, Arfon, Gwynedd, between Bangor and Caernarfon[[cite:ddw-gardner]]",
        "|| Height | 169 metres (about 555 feet) above the sea[[cite:ddw-atlas]]",
        "|| Inside | About one hectare, roughly two and a half acres, within the stone wall[[cite:ddw-coflein]]",
        "|| The banks | Three earth and rubble banks, up to 12 metres (40 feet) thick and 9 metres (30 feet) high, with ditches[[cite:ddw-atlas]]",
        "|| Name | Din, a fortified place; long linked with the Ordovices[[cite:ddw-gardner,ddw-foulkes,ddw-rb]]",
        "|| Protected | Scheduled ancient monument CN017[[cite:ddw-atlas]]",
        "-> place-dinorwig.html | Dinorwig slate quarry, which took its name from this district",
        "## A Fort on the Ridge Between the Mountains and the Sea",
        "The fort stands on one of the summits of a long ridge that runs from north-east to south-west. On the north-west the "
        "ground drops steeply to a little stream that runs to the Seiont; on the south-east it falls more gently to the marshy "
        "valley where the Afon Cegin rises. Willoughby Gardner, who surveyed it in the 1940s, wrote that the place was chosen "
        "first for its commanding position and then for its water, a spring some 50 yards away on the north side.[[cite:ddw-coflein,ddw-gardner]]",
        "The views from the ridge are among the widest in Arfon. Gardner listed them point by point: nearly the whole of "
        "Anglesey, with Holyhead Mountain and its fort of Caer y Twr; the Great Orme 18 miles to the north-east; the Dinas "
        "on Penmaenmawr 12 miles away; the mountains of Eryri from east to south, with Yr Wyddfa in full view 8 miles off; "
        "and, 18 miles to the south-west, the three peaks of Yr Eifl. From this one hill the people of Dinas Dinorwig could "
        "see the forts of their neighbours on every side.[[cite:ddw-gardner]]",
        "Gardner set the fort on a map of the twenty-one most important native hill forts of Eryri and its surroundings, "
        "drawn beside the five forts the Romans built among them. On that map Dinorwig stands in the lowland between "
        "the mountains and the Menai, facing the crossing to Anglesey, with Segontium close by to the west and the forts of "
        "the Britons on the heights all around it.[[cite:ddw-gardner]]",
        "In 1894, when the Cambrian Archaeological Association met in the north-west, its journal called the place ‘an "
        "early British fortified camp and beacon station’, and the members stopped there on their excursion to "
        "Llanberis. The church of Llanddeiniolen stands half a mile to the north, and a writer in Y Llenor in "
        "1932 called the fort beside it ‘one of the largest and most perfect old forts in this part of Wales’.[[cite:ddw-archcamb19,ddw-llenor]]",
        "## Two Forts in One",
        "The first fort was built of stone. Its wall, about 3.3 metres (11 feet) thick, ran round the top of the knob and "
        "enclosed about one hectare. It had an outer face of large boulders and slabs, with a core of rubble behind it. When "
        "Richard Fenton came in 1810 the wall was still marked, in his words, ‘by a double line of upright stones set close’. "
        "Most of it has since been robbed for building, but foundation stones of its outer face can still be traced all "
        "round, and near the north end some great stones still stand upright where they were set.[[cite:ddw-atlas,ddw-gardner]]",
        "The stone fort had two gates, a larger one on the east and a smaller one on the west. Then came the great change. "
        "The fort was wrapped in three mighty banks of earth and rubble with ditches between them, the outer ditch about 4 "
        "metres (13 feet) wide for most of its length, with a counterscarp bank beyond. The banks are up to 12 metres thick "
        "and 9 metres high. Banks of this kind, steep sloping glacis ramparts of earth, are rare in north Wales, where most "
        "forts were walled with stone.[[cite:ddw-atlas,ddw-coflein]]",
        "How do we know which came first? The answer lies at the larger gate. The new inner bank runs straight across the "
        "old eastern entrance through the stone wall and blocks it, so the banks must be later than the wall. Gardner "
        "photographed the spot, with the blocked gap between his surveying poles. The western gate was kept and given a "
        "new, carefully planned approach through the banks, like the one at Pen y Corddyn near Abergele, designed so that "
        "attackers would arrive breathless at the foot of the last wall after scaling two slopes in turn.[[cite:ddw-coflein,ddw-gardner,ddw-atlas]]",
        "-> place-pen-y-corddyn.html | Pen y Corddyn, Abergele",
        "On the north, between the outer bank and the steep fall of the hill, lies a wedge-shaped annexe. Gardner judged that "
        "it was made to shelter cattle in times of danger, close to the spring below it. In 1881 a writer in Archaeologia "
        "Cambrensis noted that at Dinas Dinorwig ‘a well defended covered way leads to a copious spring just outside of and "
        "below the fortress’. The builders had planned for a long stay, with water and grazing within the defences. Gardner "
        "summed up the defences as, for the size of the fort, ‘wide-spreading and of great strength’.[[cite:ddw-gardner,ddw-archcamb19,ddw-coflein]]",
        "## What the Antiquaries Saw",
        "No early traveller described the fort whole. Neither John Leland, who passed through the district in the time of "
        "Henry VIII, nor William Camden left an account of it, and by the time the antiquaries came the stone had already "
        "begun to go. Gardner traced the damage through their notes: Fenton’s double line of upright stones in 1810, a "
        "rough plan drawn by H. Barber in 1856 that already showed a modern field wall built across the fort, and a warning "
        "from Charles Babington in 1881 that the robbing of stones was still going on.[[cite:ddw-gardner]]",
        "The writer who walked the district in 1860 listed four old works within two miles of one another: Dinas Dinorwig, "
        "Llys Dinorwig, Dinas Mawr and a camp. He compared the gateways of Dinas Dinorwig with those of Carn "
        "Brea, the great hill fort of Cornwall. A few years later another writer, describing a small walled fort above the "
        "valley of Llanberis, judged it the seat of ‘some chieftain of moderate power, inferior greatly to the possessor of such a "
        "place as Dinas Dinorwig’. To the Victorian antiquaries this was the chief stronghold of the district.[[cite:ddw-archcamb19]]",
        "Babington, writing as president of the Cambrian Archaeological Association in 1881, set Dinas Dinorwig beside the "
        "stone-walled forts of Anglesey such as Din Lligwy and judged those to be later in build, because their upright "
        "stones made up a far greater part of their walls. At Dinas Dinorwig, by contrast, the stone wall was only one part of far "
        "greater defences. Each of these writers saw a different piece of the fort, and "
        "together their notes are the best record of how it looked before so much was lost.[[cite:ddw-archcamb19,ddw-gardner]]",
        "## Who Lived Inside?",
        "The inside of the fort, now under grass, was ploughed for generations, and almost every trace of the houses has gone. Only one "
        "round hut can still be seen, as a hollow near the north-western gate, about 90 feet round on the outside. Thomas "
        "Pennant noted it on his tours in the eighteenth century. A visitor of 1860, writing in Archaeologia Cambrensis the "
        "next year, could find none of the stone hut circles that crowd other forts of Arfon, and a field wall built across "
        "the interior in modern times had taken still more of the stone.[[cite:ddw-gardner,ddw-coflein,ddw-archcamb19]]",
        "No finds are known from inside the fort. A bronze spearhead was found on a farm called Fron Chwith, in the "
        "neighbourhood of the fort: a fine weapon of Irish type, 205 millimetres (slightly over 8 inches) long, which went to "
        "the collection of Griffith Ellis of Llanberis and later to the University Museum of Archaeology at Cambridge. A "
        "Roman coin of the emperor Trajan Decius, who reigned from AD 249 to 251, was also recorded somewhere near the fort. "
        "Neither find can date the fort itself, and the Atlas of Hillforts lists no dating evidence for it.[[cite:ddw-spear,ddw-gardner,ddw-atlas]]",
        "The people who farmed below the fort have left more behind. Just over half a mile away lies the enclosed hut group "
        "of Cae Metta, excavated by R. G. Livens between 1971 and 1974, one of a ring of walled farmsteads around the hill fort "
        "whose enclosures were built in straight sections of wall, which the Royal Commission counted one of the main marks of such farmsteads. Homesteads like these were lived in during the Roman "
        "centuries, and they show that the land around Dinas Dinorwig was settled and farmed while the fort stood above it.[[cite:ddw-livens,ddw-rb]]",
        "## The Fort of the Ordovices?",
        "Gardner explained the name simply. The country people call the hill Dinas Dinorwig, and ‘Dinas’ is a later doubling "
        "of the old word ‘din’, a fortified place, which already begins the name Dinorwig. The rest of the name has long "
        "been read as the name of the Ordovices, the people of north-west Wales whom the Romans named in their histories, "
        "so that Dinorwig is taken to mean ‘the fort of the Ordovices’. Edward Foulkes of Llanberis, writing in Cymru in "
        "1907, noted that link, and added the quarrymen’s own explanation, ‘din o’r wîg’, a fort a little out of the woods.[[cite:ddw-gardner,ddw-rb,ddw-foulkes]]",
        "The Ordovices were the last great power of the north to stand against Rome. Tacitus records that in AD 77 or 78, shortly "
        "before Agricola arrived as governor, they ‘had destroyed nearly the whole of a squadron of allied cavalry quartered "
        "in their territory’. Agricola marched against them though the summer was already past, and because ‘the Ordovices would not venture to "
        "descend into the plain’, he had to lead his troops up into the hills to fight them. Then he crossed to Anglesey. "
        "The ridge of Dinas Dinorwig looks straight across the Menai to that island.[[cite:ddw-tacitus]]",
        "After the conquest the Romans built their fort of Segontium at Caernarfon, about four miles away, and the old lanes "
        "that run from Pentir by Dinas Dinorwig along the Seiont towards Segontium were thought in 1861 to follow the line of "
        "a Roman road. The Romans used local slate in building Segontium, an early beginning for the industry that would one "
        "day carry the name of Dinorwig around the world.[[cite:ddw-archcamb19,ddw-rb]]",
        "-> place-segontium.html | Segontium, the Roman fort at Caernarfon",
        "-> story-wales-against-rome.html | Wales against Rome",
        "## Dinorwig in the Age of the Princes",
        "The fort gave its name to the land around it. In the Middle Ages Dinorwig was a maenor of Arfon, matching the parish "
        "of Llanddeiniolen, and within it lay the township, or tref, of Dinorwig. The Record of Caernarvon, the survey made "
        "for the English crown after 1282, describes it as a tref gyfrif, a bond township, whose bondmen, among them Adda "
        "Ddu and Einion Fychan, paid their rent together. The name Pen y Dinas, the head of the fort, still kept the memory "
        "of the old stronghold on the ridge.[[cite:ddw-llenor,ddw-cymru1918]]",
        "Below the fort stood Llys Dinorwig, which the poets of the fourteenth century called Dinorweg. Foulkes recorded in "
        "1907 that only a length of very thick, strong wall was left of it, beside a farmhouse and older than the house. "
        "Welsh tradition holds that it was once a court of Prince Llywelyn, and afterwards of Sir Gruffudd Llwyd, the knight "
        "of Gwynedd whom the poet Gwilym Ddu o Arfon praised in his verse.[[cite:ddw-foulkes,ddw-llenor]]",
        "During the rising of Owain Glyndŵr the land of Dinorwig changed hands. In 1408, while Owain was at the height of his "
        "power, lands in Dinorwig that had belonged to Meurig ap Gruffydd ap Tudur were granted for life to an incomer named "
        "Nicholas Saxton, who was to pay for them with two grey greyhounds every year. At that time the king’s commands "
        "counted for little in Arfon.[[cite:ddw-cymru1918]]",
        "## The Name That Travelled",
        "In the nineteenth century the name moved up the hill. The district at the top of the parish, on the slope of Elidir "
        "above Llanberis, came to be called Dinorwig, and the vast slate quarries of the Assheton Smith family of the Faenol "
        "became the Dinorwig Quarries, shipping their slate through Port Dinorwic on the Menai. As the writer in Y Llenor put "
        "it, that the name now sits where it does was a chance of the last century; the true Dinorwig was the old maenor "
        "around the fort.[[cite:ddw-foulkes,ddw-llenor]]",
        "## What Is Still to Learn",
        "The Royal Commission surveyed the fort between 1948 and 1954 for its Caernarvonshire inventory, and the Gwynedd "
        "Archaeological Trust has looked at it several times since, with a survey of defended enclosures in 2004 and 2005 "
        "and an evaluation in 2007. Gardner closed his paper of 1946 by saying that the date of the fort, the building of its "
        "later defences and the length of its life could only be learnt by excavation. That remains true: the stone wall "
        "and the great banks still keep their dates to themselves.[[cite:ddw-atlas,ddw-coflein,ddw-gardner]]",
        "Dinas Dinorwig stands on its ridge between Yr Wyddfa and the sea, a stone fort of the Britons made into one of the "
        "mightiest earthworks of Gwynedd. Its builders watched over Arfon and the Menai; its name passed to a maenor of the "
        "princes, to a court of Llywelyn’s tradition, and at last to the quarries that roofed half the world. The ridge "
        "near Llanddeiniolen is where the name of Dinorwig began.[[cite:ddw-gardner,ddw-foulkes,ddw-llenor]]",
        "-> person-deiniol.html | Saint Deiniol, patron of Llanddeiniolen",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Bryngaer fawr ar gefnen yn Arfon yw Dinas Dinorwig, ym mhlwyf Llanddeiniolen, bum milltir o Fangor a phum milltir o "
        "Gaernarfon, ar y tir uchel rhwng y Fenai a mynyddoedd Eryri. Dwy gaer mewn un yw hi: caer hŷn â mur o gerrig, a "
        "lapiwyd yn ddiweddarach mewn cloddiau enfawr o bridd a rwbel sy’n brin yng ngogledd Cymru. Mae ei henw wedi teithio "
        "ymhell y tu hwnt i’r bryn, i hen dref a maenor Dinorwig, i’r chwareli llechi ar lethr Elidir ac i’r Felinheli, Port "
        "Dinorwic, ar y Fenai.[[cite:ddw-gardner,ddw-coflein,ddw-atlas,ddw-foulkes]]",
        "|| Ble | Llanddeiniolen, Arfon, Gwynedd, rhwng Bangor a Chaernarfon[[cite:ddw-gardner]]",
        "|| Uchder | 169 metr (tua 555 troedfedd) uwch y môr[[cite:ddw-atlas]]",
        "|| Y tu mewn | Tua hectar, rhyw ddwy erw a hanner, o fewn y mur cerrig[[cite:ddw-coflein]]",
        "|| Y cloddiau | Tri chlawdd o bridd a rwbel, hyd at 12 metr (40 troedfedd) o drwch a 9 metr (30 troedfedd) o uchder, â ffosydd[[cite:ddw-atlas]]",
        "|| Enw | Din, lle caerog; wedi’i gysylltu ers tro â’r Ordoficiaid[[cite:ddw-gardner,ddw-foulkes,ddw-rb]]",
        "|| Gwarchodaeth | Heneb gofrestredig CN017[[cite:ddw-atlas]]",
        "-> place-dinorwig.html | Chwarel lechi Dinorwig, a gafodd ei henw o’r ardal hon",
        "## Caer ar y Gefnen Rhwng y Mynyddoedd a’r Môr",
        "Saif y gaer ar un o gopaon cefnen hir sy’n rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Ar y gogledd-orllewin mae’r "
        "tir yn disgyn yn serth at nant fechan sy’n rhedeg i’r Seiont; ar y de-ddwyrain mae’n disgyn yn fwy graddol at y "
        "dyffryn corsiog lle tardd afon Cegin. Ysgrifennodd Willoughby Gardner, a’i harolygodd yn y 1940au, i’r lle gael ei "
        "ddewis yn gyntaf am ei leoliad uchel ac yna am ei ddŵr, ffynnon tua 50 llath i ffwrdd ar yr ochr ogleddol.[[cite:ddw-coflein,ddw-gardner]]",
        "Mae’r golygfeydd o’r gefnen ymhlith y lletaf yn Arfon. Rhestrodd Gardner hwy bwynt wrth bwynt: bron y cyfan o Fôn, â "
        "Mynydd Caergybi a’i gaer Caer y Twr; y Gogarth 18 milltir i’r gogledd-ddwyrain; y Dinas ar Benmaenmawr 12 milltir i "
        "ffwrdd; mynyddoedd Eryri o’r dwyrain i’r de, â’r Wyddfa’n llawn golwg 8 milltir i ffwrdd; ac, 18 milltir i’r de-"
        "orllewin, tri chopa’r Eifl. O’r un bryn hwn gallai pobl Dinas Dinorwig weld caerau eu cymdogion ar bob ochr.[[cite:ddw-gardner]]",
        "Gosododd Gardner y gaer ar fap o’r un fryngaer ar hugain frodorol bwysicaf yn Eryri a’r cyffiniau, wedi’i dynnu "
        "ochr yn ochr â’r pum caer a gododd y Rhufeiniaid yn eu plith. Ar y map hwnnw saif Dinorwig yn yr iseldir rhwng y "
        "mynyddoedd a’r Fenai, yn wynebu’r croesiad i Fôn, â Segontium yn agos i’r gorllewin a chaerau’r Brythoniaid ar yr "
        "ucheldir o’i hamgylch.[[cite:ddw-gardner]]",
        "Yn 1894, pan gyfarfu Cymdeithas Hynafiaethau Cymru yn y gogledd-orllewin, galwodd ei chylchgrawn y lle’n "
        "‘wersyll caerog Brythonig cynnar a gorsaf goelcerth’, ac arhosodd yr aelodau yno ar eu gwibdaith i Lanberis. Saif "
        "eglwys Llanddeiniolen hanner milltir i’r gogledd, a galwodd awdur yn Y Llenor yn 1932 y gaer wrth ei hymyl yn ‘un o’r "
        "hen geyrydd mwyaf a pherffeithiaf yn y rhan hon o Gymru’.[[cite:ddw-archcamb19,ddw-llenor]]",
        "## Dwy Gaer Mewn Un",
        "O gerrig y codwyd y gaer gyntaf. Rhedai ei mur, tua 3.3 metr (11 troedfedd) o drwch, o amgylch pen y cnwc gan amgáu "
        "tua hectar. Roedd iddo wyneb allanol o glogfeini a slabiau mawr, a chraidd o rwbel y tu ôl iddo. Pan ddaeth Richard "
        "Fenton yn 1810 roedd y mur yn dal wedi’i farcio, yn ei eiriau ef, gan res ddwbl o feini unionsyth yn agos at ei "
        "gilydd. Dygwyd y rhan fwyaf ohono ers hynny i adeiladu, ond gellir olrhain meini sylfaen ei wyneb allanol yr holl "
        "ffordd o gwmpas, a ger y pen gogleddol mae rhai meini mawr yn dal i sefyll lle y’u gosodwyd.[[cite:ddw-atlas,ddw-gardner]]",
        "Roedd gan y gaer gerrig ddau borth, un mwy ar y dwyrain ac un llai ar y gorllewin. Yna daeth y newid mawr. Lapiwyd y "
        "gaer mewn tri chlawdd nerthol o bridd a rwbel â ffosydd rhyngddynt, y ffos allanol tua 4 metr (13 troedfedd) o led "
        "am y rhan fwyaf o’i hyd, â gwrthglawdd y tu hwnt. Mae’r cloddiau hyd at 12 metr o drwch a 9 metr o uchder. Mae "
        "cloddiau o’r math hwn, rhagfuriau llethr serth o bridd, yn brin yng ngogledd Cymru, lle codwyd muriau cerrig i’r rhan "
        "fwyaf o gaerau.[[cite:ddw-atlas,ddw-coflein]]",
        "Sut y gwyddom pa un a ddaeth gyntaf? Mae’r ateb yn y porth mwyaf. Mae’r clawdd mewnol newydd yn rhedeg yn syth ar "
        "draws yr hen fynedfa ddwyreiniol drwy’r mur cerrig ac yn ei chau, felly rhaid bod y cloddiau’n ddiweddarach na’r mur. "
        "Tynnodd Gardner lun o’r fan, â’r bwlch a gaewyd rhwng ei bolion mesur. Cadwyd y porth gorllewinol a rhoi iddo ffordd "
        "i mewn newydd, wedi’i chynllunio’n ofalus drwy’r cloddiau, fel yr un ym Mhen y Corddyn ger Abergele, fel y byddai "
        "ymosodwyr yn cyrraedd troed y mur olaf allan o wynt ar ôl dringo dau lethr yn eu tro.[[cite:ddw-coflein,ddw-gardner,ddw-atlas]]",
        "-> place-pen-y-corddyn.html | Pen y Corddyn, Abergele",
        "Ar y gogledd, rhwng y clawdd allanol a chwymp serth y bryn, mae atodiad ar ffurf lletem. Barnodd Gardner iddo gael ei "
        "wneud i gysgodi gwartheg ar adegau o berygl, yn agos at y ffynnon islaw. Yn 1881 nododd awdur yn Archaeologia "
        "Cambrensis fod ffordd gudd wedi’i hamddiffyn yn dda yn Ninas Dinorwig yn arwain at ffynnon helaeth ychydig y tu allan "
        "i’r gaer ac islaw iddi. Roedd yr adeiladwyr wedi cynllunio i aros yn hir, â dŵr a phorfa o fewn yr amddiffynfeydd. "
        "Crynhodd Gardner yr amddiffynfeydd fel rhai, o ystyried maint y gaer, ‘llydan ac yn gryf iawn’.[[cite:ddw-gardner,ddw-archcamb19,ddw-coflein]]",
        "## Beth a Welodd yr Hynafiaethwyr",
        "Ni ddisgrifiodd yr un teithiwr cynnar y gaer gyfan. Ni adawodd John Leland, a aeth drwy’r ardal yn amser Harri "
        "VIII, na William Camden hanes amdani, ac erbyn i’r hynafiaethwyr ddod roedd y cerrig eisoes wedi dechrau mynd. "
        "Olrheiniodd Gardner y difrod drwy eu nodiadau: rhes ddwbl Fenton o feini unionsyth yn 1810, cynllun bras a dynnodd H. "
        "Barber yn 1856 a ddangosai eisoes wal gae fodern ar draws y gaer, a rhybudd gan Charles Babington yn 1881 fod dwyn "
        "cerrig yn dal i ddigwydd.[[cite:ddw-gardner]]",
        "Rhestrodd yr awdur a gerddodd yr ardal yn 1860 bedwar hen waith o fewn dwy filltir i’w gilydd: Dinas Dinorwig, Llys "
        "Dinorwig, Dinas Mawr a gwersyll. Cymharodd byrth Dinas Dinorwig â rhai Carn Brea, bryngaer fawr "
        "Cernyw. Ychydig flynyddoedd wedyn barnodd awdur arall, wrth ddisgrifio caer fach â mur uwchben dyffryn Llanberis, mai cartref "
        "rhyw bennaeth o rym cymedrol ydoedd, llawer is na pherchennog lle fel Dinas Dinorwig. I hynafiaethwyr oes Victoria, "
        "hon oedd prif gadarnle’r ardal.[[cite:ddw-archcamb19]]",
        "Gosododd Babington, yn ysgrifennu fel llywydd Cymdeithas Hynafiaethau Cymru yn 1881, Ddinas Dinorwig wrth ochr caerau "
        "muriau cerrig Môn fel Din Lligwy, a barnu bod y rheini’n ddiweddarach eu hadeiladwaith, gan fod eu meini unionsyth "
        "yn rhan lawer mwy o’u muriau. Yn Ninas Dinorwig, mewn cyferbyniad, dim ond un rhan o amddiffynfeydd "
        "llawer mwy oedd y mur cerrig. Gwelodd pob un o’r awduron hyn ddarn gwahanol o’r gaer, a gyda’i gilydd eu nodiadau "
        "yw’r cofnod gorau o’i golwg cyn colli cymaint.[[cite:ddw-archcamb19,ddw-gardner]]",
        "## Pwy a Fu’n Byw y Tu Mewn?",
        "Bu aredig y tu mewn i’r gaer, sydd dan laswellt heddiw, am genedlaethau, ac mae bron pob olion o’r tai wedi mynd. Dim ond un cwt crwn y gellir ei "
        "weld o hyd, yn bant ger y porth gogledd-orllewinol, tua 90 troedfedd o gwmpas ar y tu allan. Nododd Thomas Pennant ef "
        "ar ei deithiau yn y ddeunawfed ganrif. Ni allai ymwelydd yn 1860, a ysgrifennodd yn Archaeologia Cambrensis y "
        "flwyddyn wedyn, gael dim o’r cylchoedd cytiau cerrig sy’n llenwi caerau eraill Arfon, ac roedd wal gae a godwyd ar "
        "draws y tu mewn yn y cyfnod modern wedi mynd â mwy fyth o’r cerrig.[[cite:ddw-gardner,ddw-coflein,ddw-archcamb19]]",
        "Ni wyddys am ddarganfyddiadau o’r tu mewn i’r gaer. Cafwyd pen gwaywffon efydd ar fferm o’r enw Fron Chwith, yng "
        "nghyffiniau’r gaer: arf hardd o fath Gwyddelig, 205 milimetr (ychydig dros 8 modfedd) o hyd, a aeth i gasgliad "
        "Griffith Ellis o Lanberis ac yn ddiweddarach i Amgueddfa Archaeoleg y Brifysgol yng Nghaergrawnt. Cofnodwyd hefyd "
        "ddarn arian Rhufeinig o’r ymerawdwr Trajan Decius, a deyrnasodd o 249 hyd 251 OC, rywle ger y gaer. Ni all yr un o’r "
        "ddau ddyddio’r gaer ei hun, ac nid yw Atlas y Bryngaerau’n rhestru tystiolaeth dyddio iddi.[[cite:ddw-spear,ddw-gardner,ddw-atlas]]",
        "Mae’r bobl a ffermiai islaw’r gaer wedi gadael mwy ar eu hôl. Ychydig dros hanner milltir i ffwrdd mae clwstwr "
        "cytiau caeedig Cae Metta, a gloddiwyd gan R. G. Livens rhwng 1971 a 1974, un o gylch o ffermydd caeedig o amgylch y "
        "fryngaer y codwyd eu clostiroedd mewn adrannau syth o fur, un o brif nodweddion ffermydd o’r fath yn ôl y Comisiwn Brenhinol. Bu pobl yn byw mewn tyddynnod fel hyn yn y canrifoedd "
        "Rhufeinig, ac maent yn dangos bod y tir o amgylch Dinas Dinorwig wedi’i drigo a’i ffermio tra safai’r gaer uwch ei ben.[[cite:ddw-livens,ddw-rb]]",
        "## Caer yr Ordoficiaid?",
        "Esboniodd Gardner yr enw’n syml. Dinas Dinorwig yw enw pobl y wlad ar y bryn, ac ailadrodd diweddarach yw ‘Dinas’ o’r "
        "hen air ‘din’, lle caerog, sydd eisoes yn dechrau’r enw Dinorwig. Darllenwyd gweddill yr enw ers tro fel enw’r "
        "Ordoficiaid, pobl gogledd-orllewin Cymru a enwodd y Rhufeiniaid yn eu hanesion, fel y deellir Dinorwig i olygu "
        "‘caer yr Ordoficiaid’. Nododd Edward Foulkes o Lanberis, yn ysgrifennu yn Cymru yn 1907, y cysylltiad hwnnw, ac "
        "ychwanegu esboniad y chwarelwyr eu hunain, ‘din o’r wîg’, caer ychydig allan o’r coed.[[cite:ddw-gardner,ddw-rb,ddw-foulkes]]",
        "Yr Ordoficiaid oedd grym mawr olaf y gogledd i sefyll yn erbyn Rhufain. Cofnoda Tacitus, yn 77 neu 78 OC, ychydig cyn i "
        "Agricola gyrraedd yn llywodraethwr, iddynt ddinistrio bron y cyfan o adran o wŷr meirch cynghreiriol a letyai yn eu "
        "tiriogaeth. Gorymdeithiodd Agricola yn eu herbyn er bod yr haf eisoes wedi mynd heibio, a chan na fentrai’r Ordoficiaid ddod i lawr i’r "
        "gwastadedd, bu’n rhaid iddo arwain ei filwyr i fyny i’r bryniau i’w hymladd. Yna croesodd i Fôn. Mae cefnen Dinas "
        "Dinorwig yn edrych yn syth ar draws y Fenai at yr ynys honno.[[cite:ddw-tacitus]]",
        "Wedi’r goncwest cododd y Rhufeiniaid eu caer Segontium yng Nghaernarfon, tua phedair milltir i ffwrdd, a thybid yn "
        "1861 fod yr hen lonydd sy’n rhedeg o Bentir heibio i Ddinas Dinorwig ar hyd y Seiont tua Segontium yn dilyn llinell "
        "ffordd Rufeinig. Defnyddiodd y Rhufeiniaid lechi lleol i godi Segontium, dechrau cynnar i’r diwydiant a fyddai un "
        "dydd yn cario enw Dinorwig o amgylch y byd.[[cite:ddw-archcamb19,ddw-rb]]",
        "-> place-segontium.html | Segontium, y gaer Rufeinig yng Nghaernarfon",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain",
        "## Dinorwig yn Oes y Tywysogion",
        "Rhoddodd y gaer ei henw i’r tir o’i chwmpas. Yn yr Oesoedd Canol roedd Dinorwig yn faenor yn Arfon, yn cyfateb i "
        "blwyf Llanddeiniolen, ac ynddi roedd tref Dinorwig. Mae Record of Caernarvon, yr arolwg a wnaed i goron Lloegr wedi "
        "1282, yn ei disgrifio fel tref gyfrif, tref daeog, y talai ei thaeogion, Adda Ddu ac Einion Fychan yn eu plith, eu "
        "rhent ar y cyd. Cadwai’r enw Pen y Dinas gof am yr hen gadarnle ar y gefnen.[[cite:ddw-llenor,ddw-cymru1918]]",
        "Islaw’r gaer safai Llys Dinorwig, a alwai beirdd y bedwaredd ganrif ar ddeg yn Dinorweg. Cofnododd Foulkes yn 1907 "
        "mai dim ond darn o fur trwchus, cadarn oedd ar ôl ohono, wrth ymyl amaethdy ac yn hŷn na’r tŷ. Yn ôl traddodiad "
        "Cymreig bu unwaith yn llys i’r Tywysog Llywelyn, ac wedyn i Syr Gruffudd Llwyd, marchog o Wynedd a ganmolodd y bardd "
        "Gwilym Ddu o Arfon yn ei gerddi.[[cite:ddw-foulkes,ddw-llenor]]",
        "Yn ystod gwrthryfel Owain Glyndŵr newidiodd tir Dinorwig ddwylo. Yn 1408, tra oedd Owain yn anterth ei nerth, "
        "rhoddwyd tiroedd yn Ninorwig a fu’n eiddo i Meurig ap Gruffydd ap Tudur am oes i ddieithryn o’r enw Nicholas Saxton, "
        "a oedd i dalu amdanynt â dau filgi llwyd bob blwyddyn. Bryd hynny prin oedd grym gorchmynion y brenin yn Arfon.[[cite:ddw-cymru1918]]",
        "## Yr Enw a Deithiodd",
        "Yn y bedwaredd ganrif ar bymtheg symudodd yr enw i fyny’r bryn. Daeth yr ardal ym mhen uchaf y plwyf, ar lethr Elidir "
        "uwchben Llanberis, i gael ei galw’n Dinorwig, a daeth chwareli llechi anferth teulu Assheton Smith o’r Faenol yn "
        "Chwareli Dinorwig, yn allforio’u llechi drwy’r Felinheli, Port Dinorwic, ar y Fenai. Fel y dywedodd yr awdur yn Y "
        "Llenor, damwain yn y ganrif ddiwethaf oedd i’r enw eistedd lle y mae heddiw; yr hen faenor o amgylch y gaer oedd y "
        "Dinorwig go iawn.[[cite:ddw-foulkes,ddw-llenor]]",
        "## Beth Sydd Eto i’w Ddysgu",
        "Arolygodd y Comisiwn Brenhinol y gaer rhwng 1948 a 1954 ar gyfer ei restr o henebion Sir Gaernarfon, ac mae "
        "Ymddiriedolaeth Archaeolegol Gwynedd wedi edrych arni sawl gwaith ers hynny, ag arolwg o glostiroedd amddiffynnol yn "
        "2004 a 2005 a gwerthusiad yn 2007. Gorffennodd Gardner ei bapur yn 1946 drwy ddweud mai dim ond drwy gloddio y gellid "
        "dysgu dyddiad y gaer, codi ei hamddiffynfeydd diweddarach a hyd ei hoes. Mae hynny’n wir o hyd: mae’r mur cerrig a’r "
        "cloddiau mawr yn cadw eu dyddiadau iddynt eu hunain.[[cite:ddw-atlas,ddw-coflein,ddw-gardner]]",
        "Saif Dinas Dinorwig ar ei chefnen rhwng yr Wyddfa a’r môr, caer gerrig y Brythoniaid a wnaed yn un o waith pridd "
        "nerthocaf Gwynedd. Gwyliai ei hadeiladwyr dros Arfon a’r Fenai; aeth ei henw i faenor y tywysogion, i lys yn "
        "nhraddodiad Llywelyn, ac yn olaf i’r chwareli a doiodd hanner y byd. Ar y gefnen ger Llanddeiniolen y dechreuodd enw "
        "Dinorwig.[[cite:ddw-gardner,ddw-foulkes,ddw-llenor]]",
        "-> person-deiniol.html | Sant Deiniol, nawddsant Llanddeiniolen",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
