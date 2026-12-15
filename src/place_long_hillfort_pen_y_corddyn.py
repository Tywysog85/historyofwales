"""Pen y Corddyn, Abergele: the great stone-walled hillfort on Pen y Corddyn Mawr above the Afon Dulas, dug by the
Abergele and District Antiquarian Association from 1905 under Willoughby Gardner, with its long walled gate passages,
and the Roman coins and the shrine of Llys Awel at its foot. A ten-minute hillfort page (batch 2 of 15 December 2026,
writer "a"). Same format as src/place_long.py; the place id is "pen-y-corddyn", so the page is place-pen-y-corddyn.html.

Sources read 15 Dec 2026 (prefix pyc-): Coflein (RCAHMW) 303515, read in the browser on the PC; Atlas of Hillforts of
Britain and Ireland WA1167; Harold Hughes, 'Pen-y-Gorddyn or Y Gorddyn Fawr', Archaeologia Cambrensis 6th series 6
(1906), 268-72, full text on the Internet Archive; W. Gardner's presidential address, Archaeologia Cambrensis 81 (1926),
and his Parc y Meirch report, Archaeologia Cambrensis 68 (1913), as Welsh Journals snippets; Proceedings of the
Llandudno and District Field Club 4 (1909-10), 51-56, and the report of the Abergele meeting of 1911, Archaeologia
Cambrensis 6th series 12 (1912), as Welsh Journals snippets; 'Coinage and settlement in Roman Wales', Archaeologia
Cambrensis 132 (1983), snippet; G. Guilbert, Internet Archaeology 48 (2018), sections 2.1 and 2.5; Internet Archaeology 31,
the Roman figurines database, records for Llys Awel; Samuel Lewis, Topographical Dictionary of Wales (1834), Abergele and
Llandulas; Tacitus, Annals XII.32. House rules: no doubt words; miles, feet and acres."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["pyc-coflein"] = src(
    "Coflein 303515", "Coflein 303515", "Pen-y-Corddyn-Mawr, Abergele (NPRN 303515)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), J. Wiles, 22 November 2004",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), J. Wiles, 22 Tachwedd 2004",
    "A massive stone-walled sub-oval enclosure on an isolated hilltop; the tumbled ruins of a massive drystone wall with "
    "elaborately inturned entrances; on all but the north-west side it rests on precipitous craggy slopes; further works "
    "extend the enclosed area to the north-west; roughly excavated in 1905 (Gardner 1910), producing a fragment of Roman "
    "pottery; in 1978, 142 Roman coins were found close by, considered to be two hoards of the third and fourth centuries "
    "(Brewer 1980, Bulletin of the Board of Celtic Studies 28.4, 747-50).",
    "Lloc hirgrwn enfawr â mur cerrig ar ben bryn unig; adfeilion syrthiedig mur sych enfawr gyda mynedfeydd wedi’u troi i "
    "mewn yn gywrain; ar bob ochr ond y gogledd-orllewin mae’n gorffwys ar lethrau creigiog serth; mae gwaith arall yn ymestyn "
    "y lloc tua’r gogledd-orllewin; cloddiwyd yn fras yn 1905 (Gardner 1910), a chafwyd darn o grochenwaith Rhufeinig; yn "
    "1978 cafwyd 142 o ddarnau arian Rhufeinig gerllaw, a ystyrir yn ddau gelc o’r drydedd a’r bedwaredd ganrif (Brewer 1980).",
    url="https://coflein.gov.uk/en/site/303515")

CITES["pyc-atlas"] = src(
    "Atlas of Hillforts WA1167", "Atlas Bryngaerau WA1167", "Pen y Corddyn Mawr, Denbighshire (WA1167)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford and University of Edinburgh",
    "Atlas of Hillforts of Britain and Ireland, Prifysgol Rhydychen a Phrifysgol Caeredin",
    "Also Pen y Gorddyn; a fine, large, stone-built partial contour hillfort commanding the Afon Dulas above the coastal "
    "plain and the sea to the north; slopes moderate to strong on the north and west, very steep or precipitous on the east "
    "and south; main enclosure of about 10 ha and an annexe of 5.3 ha on the north and north-west; the main enclosure "
    "defined by two stone-revetted ramparts about 12 m apart, with outside ditches but no intervening ditch; the annexe a "
    "single wall; selected cuttings, particularly of the north-east gate, by Willoughby Gardner from 1905; three entrances "
    "to the main enclosure (north-east, south, north-west), the north-east and north-west inturned at the heads of natural "
    "gullies and lengthened into passages with inner guard chambers; the south entrance at the top of a very steep slope, "
    "possibly stepped; a postern gate to a spring below on the east, where votive objects were found; possible hut sites "
    "seen from the air; a sherd of Roman pottery from 1905; chance finds of a Roman end-buckle of about AD 370-400 and an "
    "eighth-century pseudo-penannular brooch; Roman votive objects at Llys Awel below; altitude 170 m; tumbled stone "
    "ramparts in generally good condition; north-east entrance damaged in the 1980s; rough pasture, scrub and bare rock; "
    "on the first edition Ordnance Survey map (1875); Scheduled Monument DE008; community of Llanddulas and Rhyd-y-foel.",
    "Hefyd Pen y Gorddyn; bryngaer fawr, gain, o gerrig, yn dilyn rhan o’r cyfuchlin ac yn rheoli Afon Dulas uwchben "
    "gwastadedd yr arfordir a’r môr i’r gogledd; llethrau cymedrol i gryf ar y gogledd a’r gorllewin, serth iawn ar y dwyrain "
    "a’r de; prif loc o tua 10 ha ac atodiad o 5.3 ha ar y gogledd a’r gogledd-orllewin; dau ragfur â wyneb cerrig tua 12 m "
    "ar wahân, gyda ffosydd allanol ond dim ffos rhyngddynt; un mur i’r atodiad; toriadau dethol, yn enwedig o’r porth "
    "gogledd-ddwyreiniol, gan Willoughby Gardner o 1905; tair mynedfa i’r prif loc; y rhai gogledd-ddwyreiniol a "
    "gogledd-orllewinol wedi’u troi i mewn ym mhen ceunentydd naturiol a’u hestyn yn dramwyfeydd â chelloedd gwarchod; y "
    "fynedfa ddeheuol ar ben llethr serth iawn; porth cefn at ffynnon ar y dwyrain, lle cafwyd offrymau; safleoedd cytiau o’r "
    "awyr; darn o grochenwaith Rhufeinig o 1905; bwcl Rhufeinig o tua 370-400 OC a thlws o’r wythfed ganrif; offrymau "
    "Rhufeinig yn Llys Awel islaw; uchder 170 m; rhagfuriau cerrig syrthiedig mewn cyflwr da ar y cyfan; difrodwyd y fynedfa "
    "ogledd-ddwyreiniol yn yr 1980au; ar fap cyntaf yr Arolwg Ordnans (1875); Heneb Gofrestredig DE008.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1167.html")

CITES["pyc-hughes"] = src(
    "Hughes, Arch. Camb. 1906", "Hughes, Arch. Camb. 1906", "Pen-y-Gorddyn or Y Gorddyn Fawr",
    "Harold Hughes, Archaeologia Cambrensis 6th series 6 (1906), 268-72; Internet Archive",
    "Harold Hughes, Archaeologia Cambrensis 6ed gyfres 6 (1906), 268-72; Internet Archive",
    "The Abergele and District Antiquarian Association, with the consent of the Countess of Dundonald, excavated the camp, "
    "about two miles from Llandulas station, in the latter months of 1905; the camp occupies the crown of a limestone hill; "
    "the inner wall follows the crest, with no wall along the precipitous cliff; good dry-built facing and a core of small "
    "loose rubble; widths of 11 ft, 19 ft 6 in and 21 ft; main entrance at the north-east up a natural cwm, the walls curving "
    "inwards into a long narrowing passage a little under 13 ft at its least, with two chambers at its inner end, open to "
    "the passage, possibly guard chambers; two opposed grooves with large holes at their base for posts, built into the wall "
    "as it rose, perhaps for a barrier; north-west entrance with a shorter passage about 9 ft wide and grooves, its "
    "face-masonry very good; south-west entrance 9 ft; apparently a sally-port on the south-east; a few circular depressions "
    "cut with little found; low mounds at the south end with charcoal and calcined bone; finds of pebbles, bones, charcoal "
    "and a hone; Hughes met the secretary W. J. Evans and S. H. Harrison at the camp on 25 November and 2 December; "
    "Willoughby Gardner preparing an exhaustive report.",
    "Cloddiodd Cymdeithas Hynafiaethol Abergele a’r Cylch y gwersyll, gyda chaniatâd Iarlles Dundonald, tua dwy filltir o "
    "orsaf Llanddulas, ym misoedd olaf 1905; saif ar gorun bryn calchfaen; mae’r mur mewnol yn dilyn y grib, heb fur ar hyd y "
    "clogwyn; wyneb sych da a chraidd o rwbel mân rhydd; lled o 11 tr, 19 tr 6 mod a 21 tr; y brif fynedfa yn y "
    "gogledd-ddwyrain i fyny cwm naturiol, tramwyfa hir sy’n culhau i ychydig dan 13 tr, gyda dwy gell ar ei phen mewnol; "
    "dwy rigol gyferbyn â thyllau mawr wrth eu bôn i ddal pyst; mynedfa ogledd-orllewinol fyrrach tua 9 tr o led; mynedfa "
    "dde-orllewinol 9 tr; porth sallio ar y de-ddwyrain; ychydig o bantiau crwn; twmpathau isel â siarcol ac esgyrn wedi’u "
    "llosgi; darganfyddiadau o gerrig mân, esgyrn, siarcol a hogalen; cyfarfu Hughes â W. J. Evans ac S. H. Harrison ar 25 "
    "Tachwedd a 2 Rhagfyr; Willoughby Gardner yn paratoi adroddiad llawn.",
    url="https://archive.org/details/archaeologiacam06moorgoog")

CITES["pyc-gardner26"] = src(
    "Gardner, Arch. Camb. 1926", "Gardner, Arch. Camb. 1926", "The native hill-forts in north Wales and their defences",
    "Willoughby Gardner, presidential address, Archaeologia Cambrensis 81 (1926); Welsh Journals, National Library of Wales",
    "Willoughby Gardner, anerchiad y llywydd, Archaeologia Cambrensis 81 (1926); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Y Corddyn on a flat-topped hill at 550 ft, with natural defences of rocks and precipices for about two-thirds of the "
    "way round the main area and along the east of the annexe; main fort 24 acres, annexe 13, 37 acres in all, the largest "
    "hillfort in north Wales after Pen y Cloddiau, of about 50 acres; a wall-faced rampart with rampart-walks inside, an "
    "outer ditch 30 to 40 ft wide with an earthen counterscarp bank; the south gate at the inner end of a flanked passage, "
    "the north-west a longer flanked passage, the north-east with guard chambers and flanking outworks.",
    "Y Corddyn ar fryn pen-gwastad ar 550 tr, gyda chreigiau a chlogwyni’n amddiffyn tua dwy ran o dair o’r prif loc ac ochr "
    "ddwyreiniol yr atodiad; y brif gaer yn 24 erw, yr atodiad yn 13, 37 erw i gyd, y fryngaer fwyaf yng ngogledd Cymru ar ôl "
    "Pen y Cloddiau, tua 50 erw; rhagfur â wyneb mur a rhodfeydd y tu mewn, ffos allanol 30 i 40 tr o led gyda chlawdd pridd; "
    "y porth deheuol ym mhen mewnol tramwyfa, y gogledd-orllewinol yn dramwyfa hwy, y gogledd-ddwyreiniol â chelloedd gwarchod.",
    url=_WJ + "Corddyn")

CITES["pyc-fieldclub"] = src(
    "Llandudno Field Club 1909-10", "Clwb Maes Llandudno 1909-10", "Excursion to Y Corddyn",
    "Proceedings of the Llandudno and District Field Club 4 (1909-10), 51-56; Welsh Journals, National Library of Wales",
    "Proceedings of the Llandudno and District Field Club 4 (1909-10), 51-56; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The club's visit led by Willoughby Gardner: Y Corddyn stands on the east side of the narrow deep valley of the river "
    "Dulas, on the rocky hill called Pen-y-Corddyn Mawr, of carboniferous limestone; the party climbed from the east behind "
    "Garth Gogo; a broad fighting platform on top of the rampart, probably with a stone parapet; dry masonry facing; no "
    "permanent dwellings found, but the fort was occupied, at any rate by sentinels, as relics in refuse heaps near the gates "
    "show; 'tolerably certain that Y Corddyn was occupied during one of the early centuries A.D.'",
    "Ymweliad y clwb dan arweiniad Willoughby Gardner: saif Y Corddyn ar ochr ddwyreiniol dyffryn cul, dwfn afon Dulas, ar y "
    "bryn creigiog a elwir Pen y Corddyn Mawr, o galchfaen; dringodd y cwmni o’r dwyrain y tu ôl i Garth Gogo; llwyfan "
    "ymladd llydan ar ben y rhagfur, gyda pharapet cerrig mae’n debyg; dim anheddau parhaol, ond gwylwyr wrth y pyrth, fel y "
    "dengys gweddillion mewn tomenni sbwriel; meddiannwyd y gaer yn un o ganrifoedd cynnar Oed Crist.",
    url=_WJ + "Corddyn")

CITES["pyc-cambrians"] = src(
    "Arch. Camb. 1912, Abergele meeting", "Arch. Camb. 1912, cyfarfod Abergele", "Annual meeting at Abergele, 1911",
    "Report of the sixty-fifth annual meeting, Archaeologia Cambrensis 6th series 12 (1912); Welsh Journals, National Library of Wales",
    "Adroddiad y cyfarfod blynyddol, Archaeologia Cambrensis 6ed gyfres 12 (1912); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The members drove to Rhyd y Foel in the Dulas valley, beyond Cefn yr Ogo, and climbed to the fort, where Willoughby "
    "Gardner spoke; a very strongly fortified refuge with no trace of a habitation; refuse heaps by the north-east entrance, "
    "just beyond the gate of timber balks placed one above another in the slots, where the sentinels threw their scraps; "
    "dated to the first century AD, with which Professor Sayce agreed; Gardner's article in Archaeologia Cambrensis 1910, "
    "79-156; a grant of £10 to the Abergele society for further digging.",
    "Gyrrodd yr aelodau i Ryd y Foel yn nyffryn Dulas, y tu hwnt i Gefn yr Ogo, a dringo i’r gaer, lle siaradodd Willoughby "
    "Gardner; lloches gadarn iawn heb ôl annedd; tomenni sbwriel wrth y fynedfa ogledd-ddwyreiniol, y tu hwnt i’r porth o "
    "drawstiau pren a osodwyd y naill ar y llall yn y rhigolau, lle taflai’r gwylwyr eu sbarion; dyddiad yn y ganrif gyntaf "
    "OC, a’r Athro Sayce yn cytuno; erthygl Gardner yn Archaeologia Cambrensis 1910, 79-156; grant o £10 i gymdeithas Abergele.",
    url=_WJ + "Corddyn")

CITES["pyc-parc"] = src(
    "Gardner, Arch. Camb. 1913", "Gardner, Arch. Camb. 1913", "Excavations in the ancient hill fort, Parc y Meirch Wood, Kinmel Park",
    "Willoughby Gardner, Archaeologia Cambrensis 68 (1913); Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 68 (1913); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The Abergele Antiquarian Association, founded in 1905, chose Pen y Corddyn Mawr, the largest fort of the district, for "
    "its first work; the relics were few but showed a temporary occupation by sentinels at the gateways during an early "
    "century AD (report in Archaeologia Cambrensis, January 1910).",
    "Dewisodd Cymdeithas Hynafiaethol Abergele, a sefydlwyd yn 1905, Ben y Corddyn Mawr, caer fwyaf yr ardal, yn waith "
    "cyntaf; prin oedd y creiriau ond dangosent fod gwylwyr wrth y pyrth dros dro mewn canrif gynnar OC.",
    url=_WJ + "Parc+y+Meirch")

CITES["pyc-guilbert"] = src(
    "Guilbert, Internet Archaeology 48", "Guilbert, Internet Archaeology 48",
    "Hillfort excavation and the history of hillfort studies in north Wales",
    "Graeme Guilbert, Internet Archaeology 48 (2018), sections 2.1 and 2.5",
    "Graeme Guilbert, Internet Archaeology 48 (2018), adrannau 2.1 a 2.5",
    "Spade exploration in north-east Wales focused on ramparts, ditches and gateways, as overseen by Gardner, first at Pen y "
    "Corddyn in 1905-9 (Gardner 1910) and then at Dinorben in 1912-22; at Pen y Corddyn Gardner found it 'better in many "
    "ways to entrust the digging to a single workman' (1910, 80); photographs of the entrances under excavation show that "
    "the neat plans published by Hughes (1906) and Gardner (1910) record a clearance of the gateways.",
    "Canolbwyntiodd cloddio yng ngogledd-ddwyrain Cymru ar ragfuriau, ffosydd a phyrth, dan ofal Gardner, yn gyntaf ym Mhen y "
    "Corddyn yn 1905-9 ac yna yn Ninorben yn 1912-22; ym Mhen y Corddyn gwell oedd gan Gardner ymddiried y cloddio i un "
    "gweithiwr; mae ffotograffau o’r mynedfeydd yn dangos mai clirio’r pyrth a gofnodwyd yn y cynlluniau taclus.",
    url="https://intarch.ac.uk/journal/issue48/3/2-1.html")

CITES["pyc-coinage"] = src(
    "Arch. Camb. 1983, Roman coinage", "Arch. Camb. 1983, arian Rhufeinig", "Coinage and settlement in Roman Wales",
    "Archaeologia Cambrensis 132 (1983); Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis 132 (1983); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Claudian asses from Pen-y-Corddyn make it one of only three native settlements in Wales with coinage from before the "
    "Flavian emperors; one as was apparently found with a hoard of the time of Allectus; two hoards from Pen-y-Corddyn "
    "(Brewer 1980); the shrine at Llys Awel near Pen-y-Corddyn also produced coins.",
    "Mae asau Claudius o Ben y Corddyn yn ei gwneud yn un o dri anheddiad brodorol yn unig yng Nghymru ag arian o’r cyfnod "
    "cyn yr ymerawdwyr Fflafaidd; cafwyd un as gyda chelc o gyfnod Allectus; dau gelc o Ben y Corddyn (Brewer 1980); cafwyd "
    "arian hefyd yng nghysegrfa Llys Awel ger Pen y Corddyn.",
    url=_WJ + "Pen-y-Corddyn")

CITES["pyc-llysawel"] = src(
    "Internet Archaeology 31, Llys Awel", "Internet Archaeology 31, Llys Awel", "Roman figurines database: Llys Awel, Llanddulas",
    "Internet Archaeology 31 (2012), database of Roman figurines, records 1175 and 1176",
    "Internet Archaeology 31 (2012), cronfa ddata o ffigurynnau Rhufeinig, cofnodion 1175 a 1176",
    "Found with a metal detector at Llys Awel, Llanddulas, near Pen y Corddyn hillfort, a possible shrine; with them 535 "
    "coins of the first to fourth centuries and three plaques, two of them showing dogs; a figurine of Mercury 88 mm tall, "
    "with his winged cap and purse; a seated dog 52.8 mm tall with open mouth and long tongue; both in the National Museum "
    "of Wales (81.35H/2 and 81.35H/3).",
    "Darganfuwyd â synhwyrydd metel yn Llys Awel, Llanddulas, ger bryngaer Pen y Corddyn, cysegrfa bosibl; gyda hwy 535 o "
    "ddarnau arian o’r ganrif gyntaf i’r bedwaredd a thair plac, dwy yn dangos cŵn; ffiguryn o Fercher, 88 mm o daldra, â’i "
    "gap asgellog a’i bwrs; ci yn eistedd 52.8 mm o daldra, a’i geg ar agor a’i dafod hir; y ddau yn Amgueddfa Genedlaethol Cymru.",
    url="https://intarch.ac.uk/journal/issue31/durham_index.html")

CITES["pyc-lewis"] = src(
    "Lewis, Topographical Dictionary 1834", "Lewis, Topographical Dictionary 1834", "Abergele; Llandulas",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vols I and II; Internet Archive",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1834), cyf. I a II; Internet Archive",
    "Abergele: before the Norman Conquest Harold was met by Gruffydd ap Llewelyn on the plain near Cevn Ogo and driven "
    "back to Rhuddlan; Hugh Lupus, passing the defile of Cevn Ogo, the narrowest pass on this part of the coast, was "
    "attacked by an armed band of Welshmen; Owain Gwynedd fortified himself in the pass against the forces of Henry II "
    "and repulsed them; near the same pass Richard II was surrounded and taken to Flint castle. Llandulas: 3 miles W by "
    "N of Abergele, on the banks of the river Dulas near its mouth; the parish abounds with vast rocks of limestone, "
    "quarried and shipped to Liverpool; a pier of 1822 with a rail-road from the quarries.",
    "Abergele: cyn y Goncwest cyfarfu Gruffudd ap Llywelyn â Harold ar y gwastadedd ger Cefn Ogo a’i yrru’n ôl i Ruddlan; "
    "ymosodwyd ar Hugh Lupus yng nghyfyngle Cefn Ogo, y bwlch culaf ar y rhan hon o’r arfordir; caerodd Owain Gwynedd ei hun "
    "yn y bwlch yn erbyn lluoedd Harri II a’u gyrru’n ôl; ger yr un bwlch daliwyd Rhisiart II. Llanddulas: 3 milltir i’r "
    "gorllewin o Abergele, ar lan afon Dulas; creigiau calchfaen enfawr, a’r garreg yn cael ei chludo i Lerpwl.",
    url="https://archive.org/details/topographicaldic11lewi")

CITES["pyc-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapter 32",
    "Tacitus, translated by A. J. Church and W. J. Brodribb; MIT Internet Classics Archive",
    "Tacitus, cyfieithiad A. J. Church a W. J. Brodribb; MIT Internet Classics Archive",
    "'Then the army was marched against the Cangi; their territory was ravaged, spoil taken everywhere without the enemy "
    "venturing on an engagement'; Ostorius came 'within a little distance of the sea, facing the island Hibernia'.",
    "Gyrrwyd y fyddin wedyn yn erbyn y Cangi; difrodwyd eu tir a chymryd ysbail ym mhobman heb i’r gelyn fentro brwydr; "
    "daeth Ostorius o fewn ychydig bellter i’r môr sy’n wynebu ynys Iwerddon.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")


LONG["pen-y-corddyn"] = dict(
    en=[
        "Above the Afon Dulas, two or three miles west of Abergele, a limestone hill rises out of the woods with grey crags "
        "on its eastern and southern faces. Its name is Pen y Corddyn Mawr, and its whole summit is ringed by the ruins of "
        "a great stone fortress.[[cite:pyc-fieldclub,pyc-coflein]] The Royal Commission describes the tumbled remains of a "
        "massive drystone wall, with elaborately inturned entrances, on an isolated hilltop that rests on precipitous craggy "
        "slopes on every side but the north-west.[[cite:pyc-coflein]] The fort looks north over the coastal plain to the "
        "sea, and it commands the deep, narrow valley of the Dulas below its eastern cliffs.[[cite:pyc-atlas,pyc-fieldclub]]",
        "Pen y Corddyn is among the largest hillforts in north Wales. Willoughby Gardner, who studied the hillforts of the "
        "north for many years, measured its main fort at 24 acres and the annexe beside it at 13 acres, 37 acres "
        "in all, and counted it the largest in north Wales after Penycloddiau on the Clwydian Range.[[cite:pyc-gardner26]] "
        "It was also where Willoughby Gardner began his spade exploration of the walls and gates of the hillforts of north-east Wales, between 1905 and 1909.[[cite:pyc-guilbert]] "
        "Roman coins have come from the hill and from the ground at its foot, and the Romans left a shrine in the fields "
        "below.[[cite:pyc-coflein,pyc-coinage,pyc-llysawel]]",
        "## The Name and the Hill",
        "The fort has several names in the records. It is Pen y Corddyn Mawr, Pen y Gorddyn, and in the older reports Y "
        "Gorddyn Fawr or simply Y Corddyn.[[cite:pyc-atlas,pyc-hughes,pyc-fieldclub]] Harold Hughes, the architect and "
        "antiquary who wrote the first account of the digging in 1906, headed it ‘Pen-y-Gorddyn or Y Gorddyn Fawr’.[[cite:pyc-hughes]] "
        "The hill stands in the old county of Denbighshire, today in Conwy, in the community of Llanddulas and "
        "Rhyd-y-foel.[[cite:pyc-atlas]]",
        "The rock is Carboniferous Limestone, the same grey stone that runs along this coast from the Great Orme to the "
        "Clwydian Range.[[cite:pyc-fieldclub,pyc-hughes]] In 1834 Samuel Lewis wrote that the parish of Llanddulas "
        "‘abounds with vast rocks of limestone’, and that the people were busy quarrying it from the mountains and sending it "
        "to Liverpool, where it was burned for mortar; a pier built in 1822, with a railway from the quarries, let ships load "
        "at every state of the tide.[[cite:pyc-lewis]] The village of Llanddulas lies on the banks of the Dulas, close to "
        "where the river meets the sea, three miles west of Abergele.[[cite:pyc-lewis]]",
        "The hill itself is a natural stronghold. Its slopes are moderate to strong on the north and west, and very steep, "
        "in places sheer, on the east and south.[[cite:pyc-atlas]] Gardner described Y Corddyn as standing on a flat-topped "
        "hill about 550 feet above the sea, with rocks and precipices defending it for about two-thirds of the way round the "
        "main fort and along the east side of the annexe.[[cite:pyc-gardner26]] The builders used these cliffs as part of "
        "their defences, and where the hill fell away in a sheer face they built no wall at all.[[cite:pyc-hughes]]",
        "## How Big Is Pen y Corddyn",
        "The fort is a long oval, about a quarter of a mile from south-east to north-west, laid out along the top of the "
        "hill.[[cite:pyc-atlas]] It has two parts: a main enclosure on the summit, and an annexe joined to it on the north and "
        "north-west, where the ground is gentlest.[[cite:pyc-atlas,pyc-gardner26]]",
        "|| Main fort | 24 acres (Gardner) [[cite:pyc-gardner26]]",
        "|| Annexe | 13 acres (Gardner) [[cite:pyc-gardner26]]",
        "|| Whole fort | 37 acres, second in north Wales only to Penycloddiau [[cite:pyc-gardner26]]",
        "|| Height | about 550 feet above the sea [[cite:pyc-gardner26]]",
        "|| Walls | two stone-faced ramparts around the main fort; one wall around the annexe [[cite:pyc-atlas]]",
        "|| Gates | north-east, north-west and south into the main fort; one into the annexe; a postern on the east [[cite:pyc-atlas]]",
        "## The Great Stone Walls",
        "The walls of Pen y Corddyn are its glory. Around the main fort run two ramparts faced with stone, about forty feet "
        "apart, each with a ditch outside it, but with no ditch between them.[[cite:pyc-atlas]] The annexe was closed by a "
        "single wall.[[cite:pyc-atlas]] Gardner described the main rampart as a wall-faced bank with walks along its inner "
        "side for the defenders, and an outer ditch thirty to forty feet wide with an earthen bank on its far lip.[[cite:pyc-gardner26]]",
        "Harold Hughes saw the inner wall laid bare in 1905. It follows the crest of the hill, and its faces are of good "
        "dry-built masonry, with a core of small, loose rubble packed between them.[[cite:pyc-hughes]] The diggers measured "
        "its thickness at three points: 11 feet, 19 feet 6 inches and 21 feet.[[cite:pyc-hughes]] On a wall of that bulk "
        "there was room for a broad fighting platform along the top, which Gardner believed had a stone parapet on its outer "
        "edge.[[cite:pyc-fieldclub]] Today these walls lie tumbled along the hilltop, but the Atlas of Hillforts counts them "
        "as generally in good condition.[[cite:pyc-atlas]]",
        "## The Gates of Pen y Corddyn",
        "The gates are the finest part of the fort, and they were the main object of the first digging.[[cite:pyc-hughes,pyc-guilbert]] "
        "The main entrance is at the north-east. The path to it climbs a natural cwm, and at its head the great walls curve "
        "inwards to form a long passage that grows narrower as it goes, a little under 13 feet wide at its narrowest.[[cite:pyc-hughes]] "
        "At the inner end of this passage stand two chambers, one on either side, walled on three sides and open towards the "
        "passage; Hughes took them to be guard chambers.[[cite:pyc-hughes]]",
        "Before the chambers, a pair of grooves faces each other across the passage, one in each wall. Their sides are of "
        "well-built masonry, their backs the loose core of the wall, and at the foot of each is a large hole. Hughes saw that "
        "they had held posts, probably of wood, built into the walling as it rose, to carry a barrier across the passage.[[cite:pyc-hughes]] "
        "When the Cambrian Archaeological Association climbed the hill in 1911, Gardner described the gate here as one of "
        "timber balks laid one above another in the slots.[[cite:pyc-cambrians]]",
        "The north-west entrance also runs through a passage, shorter than the one at the north-east, about nine feet wide, "
        "with grooves for posts at its inner end and very good facing stones.[[cite:pyc-hughes]] Both the north-east and "
        "north-west gates sit at the heads of natural gullies, so that anyone coming up to them climbed a narrow way under the "
        "walls.[[cite:pyc-atlas]] The south entrance is at the top of a very steep slope and may have been climbed by steps; "
        "Hughes measured it at nine feet wide.[[cite:pyc-atlas,pyc-hughes]] A small postern gate on the east led down to a "
        "spring below the cliffs, the water supply of the fort.[[cite:pyc-atlas]]",
        "## Who Dug Pen y Corddyn",
        "The Abergele and District Antiquarian Association was founded in 1905, and for its first work it chose Pen y Corddyn "
        "Mawr, the largest fort in the district.[[cite:pyc-parc]] With the consent of the landowner, the Countess of Dundonald, "
        "its members set to work at once, in the last months of 1905.[[cite:pyc-hughes]] The secretary, W. J. Evans, and S. "
        "H. Harrison, who gave much of his time to looking after the work, showed Harold Hughes round the camp on 25 November "
        "and again on 2 December.[[cite:pyc-hughes]]",
        "The digging went on until 1909 under the eye of Willoughby Gardner, who published his full report in Archaeologia "
        "Cambrensis in 1910, a study of nearly eighty pages.[[cite:pyc-guilbert,pyc-cambrians]] He found it ‘better in many "
        "ways to entrust the digging to a single workman’.[[cite:pyc-guilbert]] Graeme Guilbert, writing on the history of "
        "hillfort digging in north Wales, notes that the work at Pen y Corddyn was a clearance of the gateways, and that "
        "Gardner went on from here to his larger excavations at Dinorben from 1912 to 1922.[[cite:pyc-guilbert]] Pen y "
        "Corddyn was where Gardner’s spade exploration of the walls and gates of the hillforts of north-east Wales began.[[cite:pyc-guilbert]]",
        "Inside the walls the diggers found few signs of houses. Trenches cut through a handful of round hollows that looked "
        "like hut sites found little, and Hughes noted how few such hollows there were for so large a camp.[[cite:pyc-hughes]] "
        "At the southern end of the fort low mounds held fragments of charcoal and burnt bone.[[cite:pyc-hughes]] The finds "
        "of the first season were pebbles, bones, charcoal and a whetstone.[[cite:pyc-hughes]] Since then, photographs taken "
        "from the air have shown possible hut sites inside the fort.[[cite:pyc-atlas]]",
        "## The Sentinels at the Gates",
        "The richest finds came from the gates. Near the north-east entrance, just beyond the timber gate, lay heaps of "
        "refuse, and Gardner read them as the scraps thrown down by the sentinels who kept watch there.[[cite:pyc-cambrians]] "
        "He told the Llandudno Field Club that no permanent dwellings had been found, but that the fort was certainly "
        "occupied, at least by sentinels, as the relics in the refuse heaps near the gates showed.[[cite:pyc-fieldclub]] "
        "In his view Pen y Corddyn was a very strongly fortified refuge.[[cite:pyc-cambrians]]",
        "Gardner dated the occupation to the early centuries AD, and to the first century in particular, a judgement with "
        "which Professor A. H. Sayce agreed at the Cambrians’ meeting of 1911.[[cite:pyc-fieldclub,pyc-cambrians]] The "
        "Association voted the Abergele society a grant of £10 for further digging.[[cite:pyc-cambrians]] "
        "When Gardner turned to Parc y Meirch in Kinmel Park, just east of Abergele, he recalled that the relics of Pen y "
        "Corddyn, though few, showed sentinels at the gateways during an early century AD.[[cite:pyc-parc]]",
        "## The Roman Coins",
        "The coins came later. The oldest are bronze asses of the Emperor Claudius, who sent the legions into Britain in AD "
        "43.[[cite:pyc-coinage]] Coins of his reign make Pen y Corddyn one of only three native settlements in Wales that have "
        "given up money from the years before the Flavian emperors, the time when Rome was still fighting to win Wales.[[cite:pyc-coinage]]",
        "In 1978 a further 142 Roman coins were found close to the fort.[[cite:pyc-coflein]] They were judged to be two "
        "hoards, one of the third century and one of the fourth, and were published by Brewer in 1980.[[cite:pyc-coflein,pyc-coinage]] "
        "One of the Claudian coins was found with the hoard of the time of Allectus, who ruled Britain as emperor from AD "
        "293 to 296.[[cite:pyc-coinage]] Other finds from the hill tell the same story of people coming and going in Roman "
        "times: a sherd of Roman pottery from the digging of 1905, and a Roman buckle-end of about AD 370 to 400, found by "
        "chance.[[cite:pyc-atlas,pyc-coflein]] The hill was still visited long after the Romans had gone, for a brooch of the "
        "eighth century was also found there by chance.[[cite:pyc-atlas]]",
        "## The Shrine at Llys Awel",
        "Below the fort, at Llys Awel near Llanddulas, a metal detector brought to light the remains of what seems to have "
        "been a Roman shrine. With 535 coins of the first to the fourth centuries came three small plaques, two of them "
        "showing dogs.[[cite:pyc-llysawel]] There was also a bronze figure of the god Mercury, about three and a half inches "
        "tall, with his winged cap and his purse, and a small bronze dog, about two inches tall, sitting with its mouth open "
        "and its long tongue out.[[cite:pyc-llysawel]] Both are now in the National Museum of Wales.[[cite:pyc-llysawel]]",
        "The study of Roman coins in Wales notes that the shrine at Llys Awel lies near Pen y Corddyn and that it produced "
        "coins of its own.[[cite:pyc-coinage]] The Atlas of Hillforts records that the postern gate on the east side of the "
        "fort leads down to the spring where these offerings were found.[[cite:pyc-atlas]] People of the Roman centuries were "
        "still climbing to the old fort and leaving gifts at the water below it.[[cite:pyc-coinage,pyc-atlas]]",
        "## Rome and the Coast",
        "Tacitus records that in AD 48 the Roman governor Ostorius Scapula marched his army against the Cangi, the people of "
        "north-east Wales, and laid their land waste, and that he came close to the sea that faces Ireland.[[cite:pyc-tacitus]] "
        "This coast, with its line of great hillforts above the plain, lay on his road. The Claudian coins at Pen y Corddyn "
        "come from those first years of the Roman wars in Wales.[[cite:pyc-coinage]]",
        "## The Pass Below the Fort",
        "The fort looks over one of the great roads of Welsh history. Between the hills of Abergele and the sea runs the pass "
        "of Cefn Ogo, which Samuel Lewis called the narrowest pass on this part of the coast.[[cite:pyc-lewis]] In 1911 the "
        "Cambrians drove to Rhyd y Foel in the Dulas valley, beyond Cefn yr Ogo, and climbed to the fort from there; the Field "
        "Club party climbed from the east, behind Garth Gogo.[[cite:pyc-fieldclub,pyc-cambrians]]",
        "Lewis set out the battles fought at this pass. Before the Norman Conquest, Gruffudd ap Llywelyn, king of the Cymry, "
        "met Harold on the plain near Cefn Ogo and drove him back to Rhuddlan.[[cite:pyc-lewis]] In the reign of William the "
        "Conqueror, an armed band of the Cymry held the defile against Hugh Lupus of Chester on his march to Anglesey.[[cite:pyc-lewis]] "
        "In the reign of Henry II, Owain Gwynedd fortified himself in the pass and drove back the forces of the English king, "
        "and near the same place, in 1399, King Richard II was surrounded and taken to Flint Castle.[[cite:pyc-lewis]] Lewis "
        "wrote that the defile of Cefn Ogo had seen as much fighting as any place in Wales.[[cite:pyc-lewis]]",
        "## What Remains",
        "The walls of Pen y Corddyn still lie in long banks of tumbled stone around the hilltop, in rough pasture, scrub and "
        "bare rock.[[cite:pyc-atlas]] The fort is a Scheduled Monument, and it was already drawn on the first edition of the "
        "Ordnance Survey map in 1875.[[cite:pyc-atlas]] The north-east entrance, the great gate that Hughes and Gardner "
        "uncovered, was damaged in the 1980s, but vestiges of its stone walling remain.[[cite:pyc-atlas]] From the top the "
        "view runs north across the coastal plain to the sea, and east over the deep valley of the Dulas.[[cite:pyc-atlas,pyc-fieldclub]]",
        "Along this coast the great hillforts stand in a line: Pen y Corddyn above the Dulas, Dinorben on its limestone "
        "promontory a few miles to the east, and Moel Hiraddug at the northern end of the Clwydian Range beyond the Vale of "
        "Clwyd.[[cite:pyc-gardner26,pyc-guilbert]] Gardner dug the first two in turn, and the lessons he learned at Pen y "
        "Corddyn shaped his work at Dinorben.[[cite:pyc-guilbert]]",
        "## The Fortress Above the Dulas",
        "Pen y Corddyn is a fortress of the Britons built on a grand scale: two great stone walls, up to twenty-one feet thick, "
        "around a hilltop of 37 acres, with long walled passages leading to timber gates and guard chambers.[[cite:pyc-gardner26,pyc-hughes]] "
        "Its people chose a hill whose cliffs did half the work of defence, and they built where the cliffs gave out.[[cite:pyc-hughes,pyc-gardner26]] "
        "Its walls and gates were the first in north-east Wales that Willoughby Gardner explored with the spade, for a society of Abergele people founded "
        "for the purpose in 1905.[[cite:pyc-parc,pyc-guilbert]] Sentinels kept the gates in the early centuries AD, Roman "
        "coins from Claudius to the fourth century reached the hill and the ground below it, and the spring at its foot "
        "became a shrine.[[cite:pyc-fieldclub,pyc-coinage,pyc-llysawel]] Above the pass where Gruffudd ap Llywelyn and Owain "
        "Gwynedd later stood against the kings of England, the walls of Pen y Corddyn still ring the summit above the "
        "Dulas.[[cite:pyc-lewis,pyc-atlas]]",
        "-> place-dinorben.html | Dinorben",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-gwrych-castle.html | Gwrych Castle",
        "-> event-rome-meets-the-deceangli.html | Rome Meets the Deceangli",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Uwchben Afon Dulas, ddwy neu dair milltir i’r gorllewin o Abergele, mae bryn calchfaen yn codi o’r coed, a chlogwyni "
        "llwyd ar ei wynebau dwyreiniol a deheuol. Pen y Corddyn Mawr yw ei enw, ac mae adfeilion caer gerrig fawr yn amgylchynu "
        "ei gopa i gyd.[[cite:pyc-fieldclub,pyc-coflein]] Mae’r Comisiwn Brenhinol yn disgrifio olion syrthiedig mur sych "
        "enfawr, â mynedfeydd wedi’u troi i mewn yn gywrain, ar ben bryn unig sy’n gorffwys ar lethrau creigiog serth ar bob "
        "ochr ond y gogledd-orllewin.[[cite:pyc-coflein]] Mae’r gaer yn edrych i’r gogledd dros wastadedd yr arfordir at y môr, "
        "ac mae’n rheoli dyffryn dwfn, cul y Ddulas islaw ei chlogwyni dwyreiniol.[[cite:pyc-atlas,pyc-fieldclub]]",
        "Mae Pen y Corddyn ymhlith bryngaerau mwyaf gogledd Cymru. Mesurodd Willoughby Gardner, a astudiodd fryngaerau’r "
        "gogledd am flynyddoedd lawer, y brif gaer yn 24 erw a’r atodiad wrth ei hochr yn 13 erw, 37 erw i gyd, a’i chyfrif y fwyaf "
        "yng ngogledd Cymru ar ôl Penycloddiau ar Fryniau Clwyd.[[cite:pyc-gardner26]] Yma hefyd, rhwng 1905 a 1909, y dechreuodd "
        "Willoughby Gardner chwilio muriau a phyrth bryngaerau gogledd-ddwyrain Cymru â’r rhaw.[[cite:pyc-guilbert]] Daeth darnau arian Rhufeinig o’r "
        "bryn ac o’r tir wrth ei droed, a gadawodd y Rhufeiniaid gysegrfa yn y caeau islaw.[[cite:pyc-coflein,pyc-coinage,pyc-llysawel]]",
        "## Yr Enw a’r Bryn",
        "Mae gan y gaer sawl enw yn y cofnodion. Pen y Corddyn Mawr yw hi, Pen y Gorddyn, ac yn yr hen adroddiadau Y Gorddyn "
        "Fawr neu’n syml Y Corddyn.[[cite:pyc-atlas,pyc-hughes,pyc-fieldclub]] Rhoddodd Harold Hughes, y pensaer a’r hynafiaethydd "
        "a ysgrifennodd yr hanes cyntaf o’r cloddio yn 1906, y pennawd ‘Pen-y-Gorddyn or Y Gorddyn Fawr’ arno.[[cite:pyc-hughes]] "
        "Saif y bryn yn hen sir Ddinbych, heddiw yng Nghonwy, yng nghymuned Llanddulas a Rhyd-y-foel.[[cite:pyc-atlas]]",
        "Calchfaen Carbonifferaidd yw’r graig, yr un garreg lwyd sy’n rhedeg ar hyd yr arfordir hwn o’r Gogarth i Fryniau "
        "Clwyd.[[cite:pyc-fieldclub,pyc-hughes]] Yn 1834 ysgrifennodd Samuel Lewis fod plwyf Llanddulas yn llawn creigiau "
        "calchfaen enfawr, a bod y bobl yn brysur yn ei chloddio o’r mynyddoedd a’i hanfon i Lerpwl, lle câi ei llosgi’n forter; "
        "gadawai pier a godwyd yn 1822, gyda rheilffordd o’r chwareli, i longau lwytho ar bob cyflwr o’r llanw.[[cite:pyc-lewis]] "
        "Saif pentref Llanddulas ar lannau’r Ddulas, yn agos at y fan lle mae’r afon yn cwrdd â’r môr, dair milltir i’r "
        "gorllewin o Abergele.[[cite:pyc-lewis]]",
        "Mae’r bryn ei hun yn amddiffynfa naturiol. Mae ei lethrau’n gymedrol i gryf ar y gogledd a’r gorllewin, ac yn serth "
        "iawn, mewn mannau’n syth i lawr, ar y dwyrain a’r de.[[cite:pyc-atlas]] Disgrifiodd Gardner Y Corddyn yn sefyll ar fryn "
        "pen-gwastad tua 550 troedfedd uwchben y môr, gyda chreigiau a chlogwyni’n ei amddiffyn am tua dwy ran o dair o’r ffordd "
        "o amgylch y brif gaer ac ar hyd ochr ddwyreiniol yr atodiad.[[cite:pyc-gardner26]] Defnyddiodd yr adeiladwyr y "
        "clogwyni hyn yn rhan o’u hamddiffynfeydd, a lle disgynnai’r bryn yn wyneb syth ni chodasant fur o gwbl.[[cite:pyc-hughes]]",
        "## Pa Mor Fawr Yw Pen y Corddyn",
        "Mae’r gaer yn hirgrwn hir, tua chwarter milltir o’r de-ddwyrain i’r gogledd-orllewin, wedi’i gosod ar hyd pen y "
        "bryn.[[cite:pyc-atlas]] Mae iddi ddwy ran: prif loc ar y copa, ac atodiad wedi’i gysylltu â hi ar y gogledd a’r "
        "gogledd-orllewin, lle mae’r tir yn fwyaf graddol.[[cite:pyc-atlas,pyc-gardner26]]",
        "|| Y brif gaer | 24 erw (Gardner) [[cite:pyc-gardner26]]",
        "|| Yr atodiad | 13 erw (Gardner) [[cite:pyc-gardner26]]",
        "|| Y gaer gyfan | 37 erw, yn ail yng ngogledd Cymru i Benycloddiau yn unig [[cite:pyc-gardner26]]",
        "|| Uchder | tua 550 troedfedd uwchben y môr [[cite:pyc-gardner26]]",
        "|| Muriau | dau ragfur â wyneb cerrig o amgylch y brif gaer; un mur o amgylch yr atodiad [[cite:pyc-atlas]]",
        "|| Pyrth | gogledd-ddwyrain, gogledd-orllewin a de i’r brif gaer; un i’r atodiad; porth cefn ar y dwyrain [[cite:pyc-atlas]]",
        "## Y Muriau Cerrig Mawr",
        "Y muriau yw gogoniant Pen y Corddyn. O amgylch y brif gaer rhed dau ragfur â wyneb cerrig, tua deugain troedfedd ar "
        "wahân, pob un â ffos y tu allan iddo, ond heb ffos rhyngddynt.[[cite:pyc-atlas]] Caewyd yr atodiad gan un mur.[[cite:pyc-atlas]] "
        "Disgrifiodd Gardner y prif ragfur fel clawdd â wyneb mur a rhodfeydd ar hyd ei ochr fewnol i’r amddiffynwyr, a ffos "
        "allanol deg ar hugain i ddeugain troedfedd o led gyda chlawdd pridd ar ei hymyl pellaf.[[cite:pyc-gardner26]]",
        "Gwelodd Harold Hughes y mur mewnol wedi’i ddinoethi yn 1905. Mae’n dilyn crib y bryn, ac mae ei wynebau o waith "
        "maen sych da, gyda chraidd o rwbel mân, rhydd wedi’i bacio rhyngddynt.[[cite:pyc-hughes]] Mesurodd y cloddwyr ei "
        "drwch mewn tri man: 11 troedfedd, 19 troedfedd 6 modfedd a 21 troedfedd.[[cite:pyc-hughes]] Ar fur mor swmpus roedd "
        "lle i lwyfan ymladd llydan ar hyd y brig, a chredai Gardner fod parapet cerrig ar ei ymyl allanol.[[cite:pyc-fieldclub]] "
        "Heddiw mae’r muriau hyn yn gorwedd yn syrthiedig ar hyd pen y bryn, ond mae’r Atlas of Hillforts yn eu cyfrif mewn "
        "cyflwr da ar y cyfan.[[cite:pyc-atlas]]",
        "## Pyrth Pen y Corddyn",
        "Y pyrth yw rhan orau’r gaer, a hwy oedd prif nod y cloddio cyntaf.[[cite:pyc-hughes,pyc-guilbert]] Mae’r brif fynedfa "
        "yn y gogledd-ddwyrain. Mae’r llwybr ati’n dringo cwm naturiol, ac ar ei ben mae’r muriau mawr yn troi i mewn i ffurfio "
        "tramwyfa hir sy’n culhau wrth fynd, ychydig dan 13 troedfedd o led yn ei man culaf.[[cite:pyc-hughes]] Ym mhen mewnol y "
        "dramwyfa saif dwy gell, un bob ochr, â muriau ar dair ochr ac yn agored tua’r dramwyfa; credai Hughes mai celloedd "
        "gwarchod oeddent.[[cite:pyc-hughes]]",
        "Cyn y celloedd, mae pâr o rigolau’n wynebu ei gilydd ar draws y dramwyfa, un ym mhob mur. Mae eu hochrau o waith maen "
        "da, a’u cefnau’n graidd rhydd y mur, ac wrth droed pob un mae twll mawr. Gwelodd Hughes eu bod wedi dal pyst, o bren "
        "mae’n debyg, a adeiladwyd i’r mur wrth iddo godi, i gynnal rhwystr ar draws y dramwyfa.[[cite:pyc-hughes]] Pan "
        "ddringodd Cymdeithas Hynafiaethau Cymru’r bryn yn 1911, disgrifiodd Gardner y porth yma fel un o drawstiau pren wedi’u "
        "gosod y naill ar ben y llall yn y rhigolau.[[cite:pyc-cambrians]]",
        "Mae’r fynedfa ogledd-orllewinol hefyd yn rhedeg drwy dramwyfa, yn fyrrach na’r un yn y gogledd-ddwyrain, tua naw "
        "troedfedd o led, gyda rhigolau i byst yn ei phen mewnol a cherrig wyneb da iawn.[[cite:pyc-hughes]] Saif pyrth y "
        "gogledd-ddwyrain a’r gogledd-orllewin ym mhen ceunentydd naturiol, fel bod pwy bynnag a ddôi atynt yn dringo ffordd "
        "gul dan y muriau.[[cite:pyc-atlas]] Mae’r fynedfa ddeheuol ar ben llethr serth iawn, ac efallai y’i dringid â grisiau; "
        "mesurodd Hughes hi’n naw troedfedd o led.[[cite:pyc-atlas,pyc-hughes]] Arweiniai porth cefn bach ar y dwyrain i lawr "
        "at ffynnon islaw’r clogwyni, cyflenwad dŵr y gaer.[[cite:pyc-atlas]]",
        "## Pwy a Gloddiodd Ben y Corddyn",
        "Sefydlwyd Cymdeithas Hynafiaethol Abergele a’r Cylch yn 1905, ac yn waith cyntaf dewisodd Ben y Corddyn Mawr, caer "
        "fwyaf yr ardal.[[cite:pyc-parc]] Gyda chaniatâd perchennog y tir, Iarlles Dundonald, aeth ei haelodau ati ar unwaith, ym "
        "misoedd olaf 1905.[[cite:pyc-hughes]] Dangosodd yr ysgrifennydd, W. J. Evans, ac S. H. Harrison, a roddodd lawer o’i "
        "amser i ofalu am y gwaith, y gwersyll i Harold Hughes ar 25 Tachwedd ac eto ar 2 Rhagfyr.[[cite:pyc-hughes]]",
        "Aeth y cloddio ymlaen tan 1909 dan ofal Willoughby Gardner, a gyhoeddodd ei adroddiad llawn yn Archaeologia Cambrensis "
        "yn 1910, astudiaeth o bron i bedwar ugain tudalen.[[cite:pyc-guilbert,pyc-cambrians]] Gwell oedd ganddo, ‘mewn llawer "
        "ffordd’, ymddiried y cloddio i un gweithiwr.[[cite:pyc-guilbert]] Noda Graeme Guilbert, wrth ysgrifennu hanes cloddio "
        "bryngaerau yng ngogledd Cymru, mai clirio’r pyrth oedd y gwaith ym Mhen y Corddyn, ac mai oddi yma yr aeth Gardner "
        "ymlaen at ei gloddio mwy yn Ninorben o 1912 i 1922.[[cite:pyc-guilbert]] Ym Mhen y Corddyn y dechreuodd Gardner chwilio "
        "muriau a phyrth bryngaerau gogledd-ddwyrain Cymru â’r rhaw.[[cite:pyc-guilbert]]",
        "Y tu mewn i’r muriau cafodd y cloddwyr ychydig o olion tai. Prin oedd yr hyn a gafwyd mewn ffosydd a dorrwyd drwy "
        "ddyrnaid o bantiau crwn a edrychai fel safleoedd cytiau, a nododd Hughes mor brin oedd y pantiau hynny i wersyll mor "
        "fawr.[[cite:pyc-hughes]] Ym mhen deheuol y gaer roedd twmpathau isel yn dal darnau o siarcol ac esgyrn wedi’u "
        "llosgi.[[cite:pyc-hughes]] Darganfyddiadau’r tymor cyntaf oedd cerrig mân, esgyrn, siarcol a hogalen.[[cite:pyc-hughes]] "
        "Ers hynny, mae ffotograffau o’r awyr wedi dangos safleoedd cytiau posibl y tu mewn i’r gaer.[[cite:pyc-atlas]]",
        "## Y Gwylwyr Wrth y Pyrth",
        "Daeth y darganfyddiadau cyfoethocaf o’r pyrth. Ger y fynedfa ogledd-ddwyreiniol, y tu hwnt i’r porth pren, roedd "
        "tomenni o sbwriel, a’u darllen a wnaeth Gardner fel y sbarion a daflwyd gan y gwylwyr a gadwai wyliadwriaeth "
        "yno.[[cite:pyc-cambrians]] Dywedodd wrth Glwb Maes Llandudno na chafwyd anheddau parhaol, ond bod pobl yn sicr yn y "
        "gaer, gwylwyr o leiaf, fel y dangosai’r creiriau yn y tomenni sbwriel ger y pyrth.[[cite:pyc-fieldclub]] Yn ei farn ef "
        "roedd Pen y Corddyn yn lloches gadarn iawn.[[cite:pyc-cambrians]]",
        "Dyddiodd Gardner y meddiannu i ganrifoedd cynnar Oed Crist, ac i’r ganrif gyntaf yn arbennig, barn y cytunodd yr Athro "
        "A. H. Sayce â hi yng nghyfarfod y Cambriaid yn 1911.[[cite:pyc-fieldclub,pyc-cambrians]] Pleidleisiodd y Gymdeithas "
        "grant o £10 i gymdeithas Abergele ar gyfer rhagor o gloddio.[[cite:pyc-cambrians]] Pan drodd "
        "Gardner at Barc y Meirch ym Mharc Cinmel, ychydig i’r dwyrain o Abergele, cofiodd fod creiriau Pen y Corddyn, er yn "
        "brin, yn dangos gwylwyr wrth y pyrth mewn canrif gynnar OC.[[cite:pyc-parc]]",
        "## Yr Arian Rhufeinig",
        "Daeth y darnau arian yn ddiweddarach. Y rhai hynaf yw asau efydd yr Ymerawdwr Claudius, a anfonodd y llengoedd i "
        "Brydain yn 43 OC.[[cite:pyc-coinage]] Mae arian ei deyrnasiad yn gwneud Pen y Corddyn yn un o dri anheddiad brodorol "
        "yn unig yng Nghymru a roddodd arian o’r blynyddoedd cyn yr ymerawdwyr Fflafaidd, yr adeg pan oedd Rhufain yn dal i "
        "ymladd i ennill Cymru.[[cite:pyc-coinage]]",
        "Yn 1978 cafwyd 142 o ddarnau arian Rhufeinig eraill yn agos at y gaer.[[cite:pyc-coflein]] Barnwyd eu bod yn ddau "
        "gelc, un o’r drydedd ganrif ac un o’r bedwaredd, a chyhoeddwyd hwy gan Brewer yn 1980.[[cite:pyc-coflein,pyc-coinage]] "
        "Cafwyd un o ddarnau Claudius gyda chelc cyfnod Allectus, a deyrnasodd ar Brydain yn ymerawdwr o 293 i 296 OC.[[cite:pyc-coinage]] "
        "Mae darganfyddiadau eraill o’r bryn yn adrodd yr un stori am bobl yn mynd a dod yn oes y Rhufeiniaid: darn o "
        "grochenwaith Rhufeinig o gloddio 1905, a phen bwcl Rhufeinig o tua 370 i 400 OC, a gafwyd ar hap.[[cite:pyc-atlas,pyc-coflein]] "
        "Roedd pobl yn dal i ddod i’r bryn ymhell ar ôl i’r Rhufeiniaid fynd, oherwydd cafwyd tlws o’r wythfed ganrif yno hefyd "
        "ar hap.[[cite:pyc-atlas]]",
        "## Y Gysegrfa yn Llys Awel",
        "Islaw’r gaer, yn Llys Awel ger Llanddulas, daeth synhwyrydd metel ag olion yr hyn a ymddengys yn gysegrfa Rufeinig i’r "
        "golwg. Gyda 535 o ddarnau arian o’r ganrif gyntaf i’r bedwaredd daeth tair plac fach, dwy ohonynt yn dangos "
        "cŵn.[[cite:pyc-llysawel]] Roedd yno hefyd ffigur efydd o’r duw Mercher, tua thair modfedd a hanner o daldra, â’i gap "
        "asgellog a’i bwrs, a chi bach efydd, tua dwy fodfedd o daldra, yn eistedd a’i geg ar agor a’i dafod hir allan.[[cite:pyc-llysawel]] "
        "Mae’r ddau bellach yn Amgueddfa Genedlaethol Cymru.[[cite:pyc-llysawel]]",
        "Noda’r astudiaeth o arian Rhufeinig yng Nghymru fod cysegrfa Llys Awel yn agos at Ben y Corddyn a’i bod wedi rhoi ei "
        "harian ei hun.[[cite:pyc-coinage]] Mae’r Atlas of Hillforts yn cofnodi bod y porth cefn ar ochr ddwyreiniol y gaer yn "
        "arwain i lawr at y ffynnon lle cafwyd yr offrymau hyn.[[cite:pyc-atlas]] Roedd pobl y canrifoedd Rhufeinig yn dal i "
        "ddringo i’r hen gaer a gadael rhoddion wrth y dŵr islaw iddi.[[cite:pyc-coinage,pyc-atlas]]",
        "## Rhufain a’r Arfordir",
        "Cofnoda Tacitus i’r llywodraethwr Rhufeinig Ostorius Scapula yn 48 OC orymdeithio â’i fyddin yn erbyn y Cangi, pobl "
        "gogledd-ddwyrain Cymru, a difrodi eu tir, ac iddo ddod yn agos at y môr sy’n wynebu Iwerddon.[[cite:pyc-tacitus]] "
        "Roedd yr arfordir hwn, â’i res o fryngaerau mawr uwchben y gwastadedd, ar ei ffordd. Daw darnau arian Claudius ym "
        "Mhen y Corddyn o flynyddoedd cyntaf rhyfeloedd Rhufain yng Nghymru.[[cite:pyc-coinage]]",
        "## Y Bwlch Islaw’r Gaer",
        "Mae’r gaer yn edrych dros un o ffyrdd mawr hanes Cymru. Rhwng bryniau Abergele a’r môr rhed bwlch Cefn Ogo, a "
        "alwodd Samuel Lewis yn fwlch culaf y rhan hon o’r arfordir.[[cite:pyc-lewis]] Yn 1911 gyrrodd y Cambriaid "
        "i Ryd y Foel yn nyffryn Dulas, y tu hwnt i Gefn yr Ogo, a dringo i’r gaer oddi yno; dringodd cwmni’r Clwb Maes o’r dwyrain, y tu ôl i Garth Gogo.[[cite:pyc-fieldclub,pyc-cambrians]]",
        "Rhestrodd Lewis y brwydrau a ymladdwyd yn y bwlch hwn. Cyn y Goncwest Normanaidd, cyfarfu Gruffudd ap Llywelyn, brenin "
        "y Cymry, â Harold ar y gwastadedd ger Cefn Ogo a’i yrru’n ôl i Ruddlan.[[cite:pyc-lewis]] Yn nheyrnasiad Gwilym y "
        "Concwerwr, daliodd mintai arfog o’r Cymry y cyfyngle yn erbyn Hugh Lupus o Gaer ar ei ffordd i Fôn.[[cite:pyc-lewis]] "
        "Yn nheyrnasiad Harri II, caerodd Owain Gwynedd ei hun yn y bwlch a gyrru lluoedd brenin Lloegr yn ôl, a ger yr un "
        "lle, yn 1399, amgylchynwyd y Brenin Rhisiart II a’i ddwyn i Gastell y Fflint.[[cite:pyc-lewis]] Ysgrifennodd Lewis "
        "fod cyfyngle Cefn Ogo wedi gweld cymaint o ymladd ag unrhyw le yng Nghymru.[[cite:pyc-lewis]]",
        "## Beth Sydd Ar Ôl",
        "Mae muriau Pen y Corddyn yn dal i orwedd yn gloddiau hir o gerrig syrthiedig o amgylch pen y bryn, mewn porfa arw, "
        "prysgwydd a chraig noeth.[[cite:pyc-atlas]] Mae’r gaer yn Heneb Gofrestredig, ac roedd eisoes wedi’i thynnu ar "
        "argraffiad cyntaf map yr Arolwg Ordnans yn 1875.[[cite:pyc-atlas]] Difrodwyd y fynedfa ogledd-ddwyreiniol, y porth "
        "mawr a ddadorchuddiodd Hughes a Gardner, yn yr 1980au, ond mae olion ei muriau cerrig yn aros.[[cite:pyc-atlas]] O’r "
        "copa mae’r olygfa’n rhedeg i’r gogledd dros wastadedd yr arfordir at y môr, ac i’r dwyrain dros ddyffryn dwfn y "
        "Ddulas.[[cite:pyc-atlas,pyc-fieldclub]]",
        "Ar hyd yr arfordir hwn saif y bryngaerau mawr mewn rhes: Pen y Corddyn uwchben y Ddulas, Dinorben ar ei phentir "
        "calchfaen ychydig filltiroedd i’r dwyrain, a Moel Hiraddug ym mhen gogleddol Bryniau Clwyd y tu hwnt i Ddyffryn "
        "Clwyd.[[cite:pyc-gardner26,pyc-guilbert]] Cloddiodd Gardner y ddwy gyntaf yn eu tro, a llywiodd yr hyn a ddysgodd "
        "ym Mhen y Corddyn ei waith yn Ninorben.[[cite:pyc-guilbert]]",
        "## Y Gaer Uwchben y Ddulas",
        "Mae Pen y Corddyn yn gaer gan y Brythoniaid a godwyd ar raddfa fawr: dau fur cerrig mawr, hyd at un droedfedd ar hugain "
        "o drwch, o amgylch pen bryn o 37 erw, gyda thramwyfeydd hir â muriau’n arwain at byrth pren a chelloedd gwarchod.[[cite:pyc-gardner26,pyc-hughes]] "
        "Dewisodd ei phobl fryn y gwnâi ei glogwyni hanner gwaith yr amddiffyn, ac adeiladu lle darfyddai’r clogwyni.[[cite:pyc-hughes,pyc-gardner26]] "
        "Ei muriau a’i phyrth hi oedd y cyntaf yng ngogledd-ddwyrain Cymru i Willoughby Gardner eu chwilio â’r rhaw, ar ran cymdeithas o bobl Abergele a "
        "sefydlwyd i’r diben yn 1905.[[cite:pyc-parc,pyc-guilbert]] Cadwai gwylwyr y pyrth yng nghanrifoedd cynnar Oed Crist, "
        "cyrhaeddodd darnau arian Rhufeinig o Claudius hyd y bedwaredd ganrif y bryn a’r tir islaw iddo, a daeth y ffynnon wrth "
        "ei droed yn gysegrfa.[[cite:pyc-fieldclub,pyc-coinage,pyc-llysawel]] Uwchben y bwlch lle safodd Gruffudd ap Llywelyn ac "
        "Owain Gwynedd yn ddiweddarach yn erbyn brenhinoedd Lloegr, mae muriau Pen y Corddyn yn dal i amgylchynu’r copa uwchben "
        "y Ddulas.[[cite:pyc-lewis,pyc-atlas]]",
        "-> place-dinorben.html | Dinorben",
        "-> place-moel-hiraddug.html | Moel Hiraddug",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-gwrych-castle.html | Castell Gwrych",
        "-> event-rome-meets-the-deceangli.html | Rhufain a’r Deceangli",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
