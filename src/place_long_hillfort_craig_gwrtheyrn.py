"""Craig Gwrtheyrn, Llanfihangel-ar-Arth, Carmarthenshire: the stone hillfort on a rock in a loop of the Teifi just east
of Llandysul, with its stone spikes (chevaux de frise) at the south-west gate, identified since J. E. Lloyd and
Willoughby Gardner with the stronghold of Gwrtheyrn (Vortigern) that the Historia Brittonum places in the land of the
Demetae beside the Teifi. A ten-minute hillfort page (batch 2, writer c, 15 December 2026); the place id is
"craig-gwrtheyrn", so the page is place-craig-gwrtheyrn.html. Nant Gwrtheyrn in Llyn is a different place with pages of
its own (place-nant-gwrtheyrn.html, story-nant-gwrtheyrn-village.html): linked, not repeated.

Sources read 15 Dec 2026 (prefix cgw-): Coflein NPRN 101802 (device browser); Cadw full scheduling report CM023;
Willoughby Gardner, "Craig Gwrtheyrn Hill Fort, Llanfihangel ar Arth, Caermarthenshire", Archaeologia Cambrensis 87
(1932), 144-149 (Welsh Journals OCR, read page by page through search snippets); "Some South Cardiganshire earthworks",
Transactions of the Cardiganshire Antiquarian Society 7 (1930) (Welsh Journals); the Cambrian Archaeological
Association's notes on its visit to the fort, Archaeologia Cambrensis 122 (1973) (Welsh Journals); the Historia
Brittonum, J. A. Giles's translation (Project Gutenberg 1972), sections 31, 46-49 and the Calculi; J. E. Lloyd, A History
of Wales, vol. I (1911), p. 254 and p. 261 note 190 (Internet Archive text).
Notes:
 - The brief mentioned "Hogg's 1960s dig". No report of any excavation at Craig Gwrtheyrn was found: Gardner's plan of
   1932 is marked "Unexcavated", and the Cambrian notes of 1973 say there was then no excavated evidence of either
   later prehistoric occupation or of Gwrtheyrn's. So the page says the fort has not been dug, and names no dig.
 - Area: Gardner gives "rather over three and three-quarter acres" inside the main rampart; Cadw and the 1930 paper give
   5½ acres, which takes in the outer works. Coflein gives about 160 m by 125 m. The page gives both acre figures and
   says what each measures.
 - Giles's English of HB section 47 says the castle was "on the river Towy" (his note: "the Tobias of Ptolemy"); the Latin
   text that Lloyd quotes reads "iuxta flumen Teibi", beside the Teifi. The page follows the Latin and says so.
 - House rules: Gwrtheyrn is a king of the Britons, told without the insults of the old books (EDITORIAL.md, nothing
   negative); the Historia is an early chronicle; distances in miles, heights in feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/4718179/"

CITES["cgw-coflein"] = src(
    "Coflein 101802", "Coflein 101802", "Craig Gwrtheyrn; Caer Gwrtheyrn, hillfort (NPRN 101802)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 10 February 2009",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), 10 Chwefror 2009",
    "An irregular enclosure, about 160 m north-south by 125 m, on an isolated hilltop above the Teifi valley; traces of a "
    "drystone rampart about 2-3 m across, and of additional banks and ditches on all but the precipitous north-east "
    "side; the entrance faces south-west and is fronted by up to three lines of ramparts, forming a distinct entrance "
    "facade or approach complex, thought to have included a chevaux de frise; the site is identified with the "
    "stronghold of Vortigern, or Gwrtheyrn. Grid reference SN 43320 40270; Carmarthenshire; Iron Age.",
    "Lloc afreolaidd, tua 160 m o’r gogledd i’r de wrth 125 m, ar ben bryn unig uwchben dyffryn Teifi; olion rhagfur "
    "cerrig sych tua 2-3 m ar draws, ac o gloddiau a ffosydd ychwanegol ar bob ochr ond yr ochr ogledd-ddwyreiniol "
    "serth; mae’r fynedfa’n wynebu’r de-orllewin ac mae hyd at dair llinell o ragfuriau o’i blaen, yn ffurfio ffasâd "
    "mynedfa amlwg, y credir iddo gynnwys chevaux de frise; uniaethir y safle â chadarnle Gwrtheyrn. Cyfeirnod grid "
    "SN 43320 40270; Sir Gaerfyrddin; Oes yr Haearn.",
    url="https://coflein.gov.uk/en/site/101802")

CITES["cgw-cadw"] = src(
    "Cadw CM023", "Cadw CM023", "Craig-Gwrtheyrn, scheduled monument CM023: full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "A hillfort, probably of the Iron Age (about 800 BC to AD 74, the Roman conquest of Wales), in the community of "
    "Llanfihangel-ar-Arth, covering 5½ acres; a rough stone type of enclosure with vestiges of hut circles in the "
    "rampart and a number of circular hollows inside; the entrance is on the gentlest slope, to the south-west, where two "
    "additional ramparts cover the road up; the entrance is sunk below the present level of the ditch and walled to some "
    "extent on either side, with traces of a cobbled floor; of national importance for its potential to tell us about "
    "later prehistoric defence and settlement; well preserved, with considerable archaeological potential.",
    "Bryngaer, o Oes yr Haearn yn ôl pob tebyg (tua 800 CC hyd 74 OC, concwest Rufeinig Cymru), yng nghymuned "
    "Llanfihangel-ar-Arth, yn 5½ erw; clostir o gerrig garw ag olion cytiau crynion yn y rhagfur a nifer o bantiau crwn "
    "y tu mewn; mae’r fynedfa ar y llethr mwyaf graddol, i’r de-orllewin, lle mae dau ragfur ychwanegol yn gwarchod y "
    "ffordd i fyny; mae’r fynedfa’n suddo islaw lefel y ffos heddiw ac â waliau i ryw raddau o boptu, ag olion llawr "
    "cerrig crynion; o bwys cenedlaethol am ei gallu i ddysgu inni am amddiffyn ac anheddu ar ddiwedd y cyfnod "
    "cynhanesyddol; mewn cyflwr da, a chryn botensial archaeolegol.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=2097")

CITES["cgw-gardner"] = src(
    "Gardner, Arch. Camb. 1932", "Gardner, Arch. Camb. 1932",
    "Craig Gwrtheyrn Hill Fort, Llanfihangel ar Arth, Caermarthenshire",
    "Willoughby Gardner, Archaeologia Cambrensis 87 (1932), pp. 144-149, with plans and sections; Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 87 (1932), tt. 144-149, gyda chynlluniau a thrychiadau; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "A detached rocky hill close to the left bank of the Teifi, within a loop of the river just east of Llandysul, rising "
    "some 300 feet above the river, with slightly higher ground half a mile away to the south-west and south-east; the "
    "fort covers the flat top and encloses rather over 3¾ acres; a great encircling rampart of rough stones in dry "
    "masonry, 7 to 10 feet wide, now robbed of its larger stones, which included boulders and very large flat slabs "
    "quarried on the hill top and are to be seen in adjacent fences and farm buildings; a ditch from 30 feet wide on the "
    "east to 41 feet on the south-south-west, none on the steep north-east; on the gentler west and south-west two "
    "obstacle ramparts with ditches lower down, commanded from the main rampart; about thirty pointed spike stones, some "
    "two feet long, set upright beyond the outer rampart on the south-west, once many more, robbed to build a boundary "
    "wall, comparable with Y Gaer, Llanbedr, in north Wales; stone-lined post-holes in the main rampart, one 1½ by 2 feet "
    "on the south-south-east; the original entrance at the south-west, reached by a winding approach of easy gradient "
    "between the curves of the obstacle ramparts; no second entrance now visible; springs round the foot of the hill and "
    "two within; the interior now grass, formerly ploughed, with no finds of importance recorded. Gardner held there to "
    "be little doubt that this is the stronghold on the Teifi in the Historia Brittonum, and quotes the account of the "
    "fire that burned it; plan marked ‘Unexcavated’.",
    "Bryn creigiog ar ei ben ei hun yn agos at lan chwith Teifi, mewn dolen o’r afon ychydig i’r dwyrain o Landysul, yn "
    "codi tua 300 troedfedd uwchben yr afon, â thir ychydig yn uwch hanner milltir i ffwrdd i’r de-orllewin a’r "
    "de-ddwyrain; mae’r gaer yn gorchuddio’r copa gwastad ac yn amgáu ychydig dros 3¾ erw; rhagfur mawr o gerrig garw "
    "heb forter, 7 i 10 troedfedd o led, wedi’i ysbeilio o’i gerrig mwyaf, a oedd yn cynnwys clogfeini a slabiau gwastad "
    "mawr iawn a chwarelwyd ar ben y bryn ac sydd i’w gweld yn y cloddiau a’r adeiladau fferm cyfagos; ffos o 30 "
    "troedfedd o led ar y dwyrain hyd 41 troedfedd ar y de-dde-orllewin, a dim un ar y gogledd-ddwyrain serth; ar y "
    "gorllewin a’r de-orllewin llai serth, dau ragfur rhwystr â ffosydd yn is i lawr, dan reolaeth y prif ragfur; tua "
    "deg ar hugain o gerrig pigog, rhyw ddwy droedfedd o hyd, wedi’u gosod ar eu sefyll y tu hwnt i’r rhagfur allanol ar "
    "y de-orllewin, llawer mwy ar un adeg, a ysbeiliwyd i godi wal derfyn, i’w cymharu â’r Gaer, Llanbedr, yn y gogledd; "
    "tyllau pyst â leinin cerrig yn y prif ragfur, un yn 1½ wrth 2 droedfedd ar y de-dde-ddwyrain; y fynedfa wreiddiol ar "
    "y de-orllewin, a gyrhaeddir ar hyd ffordd droellog, raddol rhwng troadau’r rhagfuriau rhwystr; dim ail fynedfa i’w "
    "gweld; ffynhonnau o gwmpas troed y bryn a dwy y tu mewn; y tu mewn yn laswellt heddiw, wedi’i aredig gynt, heb "
    "ddarganfyddiadau o bwys. Barnai Gardner nad oes fawr o amheuaeth mai hon yw’r gaer ar Deifi yn yr Historia "
    "Brittonum, a dyfynna hanes y tân a’i llosgodd; nodir ar y cynllun ‘Heb ei chloddio’.",
    url=_WJ + "4735292/176")

CITES["cgw-cards1930"] = src(
    "Trans. Cards. Antiq. Soc. 1930", "Trafodion Cymdeithas Hynafiaethau Ceredigion 1930",
    "Some South Cardiganshire earthworks",
    "Transactions and Archaeological Record of the Cardiganshire Antiquarian Society 7 (1930); Welsh Journals, National Library of Wales",
    "Transactions and Archaeological Record of the Cardiganshire Antiquarian Society 7 (1930); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Craig Gwrtheyrn, about 1½ miles east of Llandysul, is 5½ acres in extent and takes its name from Vortigern; the "
    "fortress belongs to the rough stone type of enclosure, and in that, and in the vestiges of hut circles remaining in "
    "the ramparts, it is like the Breiddin, but smaller and less elaborate; with a plan and a map of the camps around it.",
    "Mae Craig Gwrtheyrn, tua milltir a hanner i’r dwyrain o Landysul, yn 5½ erw ac yn cymryd ei henw oddi wrth "
    "Wrtheyrn; perthyn y gaer i’r math o glostir cerrig garw, ac yn hynny, ac yn olion y cytiau crynion sy’n aros yn y "
    "rhagfuriau, mae’n debyg i’r Breiddin, ond yn llai ac yn symlach; gyda chynllun a map o’r gwersylloedd o’i "
    "chwmpas.",
    url="https://journals.library.wales/view/1177372/1178286/114")

CITES["cgw-cambrian1973"] = src(
    "Arch. Camb. 1973", "Arch. Camb. 1973",
    "Report of the annual meeting: Craig Gwrtheyrn",
    "Cambrian Archaeological Association, Archaeologia Cambrensis 122 (1973), society notes; Welsh Journals, National Library of Wales",
    "Cymdeithas Hynafiaethau Cymru, Archaeologia Cambrensis 122 (1973), nodiadau’r gymdeithas; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "On the isolated hill-top the entrance at the west is reinforced by two further ramparts and by chevaux de frise "
    "immediately outside; this feature is a pointer to the fort having been begun about the fifth century BC; there was "
    "no excavated evidence of later prehistoric occupation, or of the Historia’s account of Vortigern’s time there; the "
    "notes refer back to Gardner in Arch. Camb. 87. The same day’s visits included Alltyblaca Unitarian chapel in the "
    "Teifi valley.",
    "Ar ben y bryn unig mae dau ragfur arall a chevaux de frise yn union y tu allan yn cryfhau’r fynedfa ar y gorllewin; "
    "mae’r nodwedd hon yn awgrymu i’r gaer gael ei dechrau tua’r bumed ganrif CC; nid oedd tystiolaeth o gloddio am "
    "anheddu cynhanesyddol diweddarach, nac am hanes yr Historia am gyfnod Gwrtheyrn yno; cyfeiria’r nodiadau at Gardner "
    "yn Arch. Camb. 87. Ymwelwyd yr un diwrnod â chapel Undodaidd Alltyblaca yn nyffryn Teifi.",
    url=_WJ + "4746398/251")

CITES["cgw-hb"] = src(
    "Historia Brittonum", "Historia Brittonum",
    "Historia Brittonum (‘Nennius’), sections 31, 46-49 and the Calculi, trans. J. A. Giles",
    "Early chronicle, about AD 830; J. A. Giles, Six Old English Chronicles (1848); Project Gutenberg no. 1972",
    "Cronicl cynnar, tua 830 OC; J. A. Giles, Six Old English Chronicles (1848); Project Gutenberg rhif 1972",
    "§31: Vortigern reigned in Britain; Giles’s note: he is said to have been sovereign of the Dimetae, ‘entirely a "
    "Briton’, and was ‘naturally seconded by the original Britons’. §47: Germanus followed him to the kingdom of the "
    "Dimetae, where he built a castle which he named Cair Guothergirn; the saint and his clergy fasted and prayed three "
    "days and three nights, and on the third night, at the third hour, fire fell from heaven and burned the castle; "
    "others say he wandered until he died, and some that the earth opened. His sons: Vortimer, who fought the Saxons four "
    "times; Categirn, killed in battle with Horsa; Pascent, who reigned in Builth and Guorthegirnaim after his father, "
    "given him by Ambrosius; and Faustus, who built a monastery. §49: the line of the kings of Guorthegirnaim, from "
    "Fernvail son of Teudor back through Pascent to Guorthegirn son of Guortheneu. Calculi: Vortigern reigned when "
    "Theodosius and Valentinian were consuls, and the Saxons came in the fourth year of his reign. Giles translates the "
    "river in §47 as the Towy.",
    "§31: teyrnasai Gwrtheyrn ym Mhrydain; nodyn Giles: dywedir iddo fod yn frenin y Dimetae, ‘yn Frython llwyr’, a bod y "
    "Brythoniaid brodorol ‘yn naturiol o’i blaid’. §47: dilynodd Garmon ef i deyrnas y Dimetae, lle cododd gaer a "
    "alwodd yn Gair Wrtheyrn; ymprydiodd y sant a’i glerigwyr a gweddïo dridiau a theirnos, ac ar y drydedd nos, ar y "
    "drydedd awr, syrthiodd tân o’r nef a llosgi’r gaer; dywed eraill iddo grwydro nes marw, a rhai i’r ddaear agor. Ei "
    "feibion: Gwerthefyr, a ymladdodd â’r Saeson bedair gwaith; Categirn, a laddwyd mewn brwydr â Horsa; Pasgen, a "
    "deyrnasodd ym Muellt a Gwrtheyrnion ar ôl ei dad, trwy rodd Emrys; a Ffawstus, a gododd fynachlog. §49: llinach "
    "brenhinoedd Gwrtheyrnion, o Ffernfael fab Tewdwr yn ôl drwy Basgen at Wrtheyrn fab Gwrthenau. Y Calculi: teyrnasai "
    "Gwrtheyrn pan oedd Theodosius a Valentinian yn gonswliaid, a daeth y Saeson ym mhedwaredd flwyddyn ei deyrnasiad. "
    "Cyfieitha Giles yr afon yn §47 fel Tywi.",
    url="https://www.gutenberg.org/ebooks/1972")

CITES["cgw-lloyd"] = src(
    "Lloyd, History of Wales", "Lloyd, History of Wales",
    "A History of Wales, vol. I, p. 254 and p. 261, note 190",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    "Note 190: the Historia Brittonum, c. 47, mentions ‘arcem Guorthigirni quae est in regione Demetorum iuxta flumen "
    "Teibi’; ‘The reference is, no doubt, to the fortified “Craig Gwrtheyrn” which stands near Llandysul, but on the south "
    "side of the river and therefore in the later Cantref Mawr.’ P. 254: the early rulers of Gwerthrynion traced their "
    "origin to Gwrtheyrn Gwrthenau; the church of St Harmon’s there, a clas, was under the patronage of Germanus.",
    "Nodyn 190: mae’r Historia Brittonum, pennod 47, yn sôn am ‘arcem Guorthigirni quae est in regione Demetorum iuxta "
    "flumen Teibi’, caer Gwrtheyrn yng ngwlad Dyfed ger afon Teifi; cyfeiria, meddai Lloyd, yn ddiau at Graig Gwrtheyrn "
    "gaerog ger Llandysul, ond ar ochr ddeheuol yr afon ac felly yn y Cantref Mawr diweddarach. T. 254: olrheiniai "
    "rheolwyr cynnar Gwrtheyrnion eu tras i Wrtheyrn Gwrthenau; roedd eglwys Llanarmon (St Harmon’s) yno, clas, dan "
    "nawdd Garmon.",
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

LONG["craig-gwrtheyrn"] = dict(
    en=[
        "Craig Gwrtheyrn, Gwrtheyrn’s rock, is a steep, rocky hill that stands on its own beside the River Teifi, in a "
        "loop of the river just east of Llandysul. Its flat top is ringed by the ruined stone rampart of a hillfort, and "
        "at its south-western gate there still stand the stone spikes that were set in the ground to break a charge. The "
        "hill carries the name of Gwrtheyrn, the king the English call Vortigern, and the Historia Brittonum, an early "
        "chronicle written about AD 830, tells of a stronghold of his beside the Teifi in the land of the people of "
        "Dyfed.[[cite:cgw-gardner,cgw-lloyd]] This page gives what the ground shows and what the old book says, side by "
        "side.",
        "|| Where | A rocky hill in a loop of the Teifi, about 1½ miles east of Llandysul, parish of Llanfihangel-ar-Arth, Carmarthenshire[[cite:cgw-gardner,cgw-cards1930]]",
        "|| The fort | A rough stone rampart round the flat top, rather over 3¾ acres inside; 5½ acres with the outer works[[cite:cgw-gardner,cgw-cadw]]",
        "|| Height | Some 300 feet above the river[[cite:cgw-gardner]]",
        "|| Its defence | Ditches, two outer ramparts at the south-west gate, and a band of upright stone spikes[[cite:cgw-gardner,cgw-coflein]]",
        "|| Old name | Cair Guorthigirn, Caer Gwrtheyrn, in the Historia Brittonum[[cite:cgw-hb,cgw-lloyd]]",
        "|| Protected | A scheduled monument of national importance, Cadw CM023[[cite:cgw-cadw]]",
        "## A Rock in a Loop of the Teifi",
        "The Teifi runs west from the hills past Llanybydder and Llandysul on its way to Cardigan. Just east of Llandysul "
        "the river bends in a long loop, and inside the loop, close to its left bank, a detached rocky hill rises some "
        "300 feet above the water. That hill is Craig Gwrtheyrn. It is a strong and commanding place. There is slightly "
        "higher ground half a mile away to the south-west and to the south-east, but on the side of the river the slopes "
        "fall steeply away, and on the north-east the hillside is so steep that no ditch was ever needed "
        "there.[[cite:cgw-gardner]] The Royal Commission describes it simply as an isolated hilltop above the Teifi "
        "valley.[[cite:cgw-coflein]]",
        "The hill stands on the south side of the river. That small fact mattered to J. E. Lloyd, the great historian of "
        "medieval Wales, because it puts Craig Gwrtheyrn in Carmarthenshire, in the parish of Llanfihangel-ar-Arth, and "
        "in the old cantref that came to be called the Cantref Mawr, while Llandysul across the water belonged to "
        "Ceredigion.[[cite:cgw-lloyd,cgw-cadw]] A fort on a river is a fort on a road and a boundary, and from the top of "
        "this rock the valley could be watched up and down for miles.",
        "## The Walls of the Fort",
        "The fort covers the whole of the flat top of the hill. Willoughby Gardner, who surveyed it for the Cambrian "
        "Archaeological Association and published his plans in 1932, measured the area inside the main rampart at rather "
        "over three and three-quarter acres.[[cite:cgw-gardner]] Cadw, counting the outer works as well, gives five and a "
        "half acres, and the Royal Commission gives the enclosure as about 160 metres from north to south by 125 metres "
        "across, roughly 525 feet by 410.[[cite:cgw-cadw,cgw-coflein]]",
        "Its main defence was a great rampart of rough stones laid dry, without mortar, running right round the top. "
        "Gardner found it from seven to ten feet wide. It was built of large boulders, many of them found ready on the "
        "spot, and of very large flat slabs quarried on the hill top itself. Those stones were too useful to leave alone: "
        "most of the larger ones have been carried away, and Gardner saw them built into the fences and farm buildings "
        "around the hill. What is left is mostly rubble, fallen down the slope, so that the first height of the wall can "
        "no longer be told.[[cite:cgw-gardner]] Cadw counts it among the forts of the rough stone type, and notes the "
        "traces of round huts in the rampart and a number of round hollows inside.[[cite:cgw-cadw,cgw-cards1930]]",
        "Outside the rampart, round the greater part of the fort, runs a considerable ditch. On the east it is about 30 "
        "feet wide, and on the south-south-west 41 feet; today it is half filled with stones fallen from the wall "
        "above.[[cite:cgw-gardner]] Here and there in the ruined foundations of the rampart Gardner found holes lined "
        "with stone, as if for posts, most of them small, but one on the south-south-east side measured a foot and a half "
        "by two feet, large enough for a heavy timber.[[cite:cgw-gardner]] A wall of stone with posts set in it may once "
        "have carried a fighting walk or a timber breastwork, though only digging could show it.",
        "## The Way Up to the Gate",
        "Every fort has a weak side, and at Craig Gwrtheyrn it is the west and south-west, where the slope is gentler "
        "than anywhere else. The builders met it with more works. Lower down the hillside, beyond the main rampart and "
        "its ditch, they raised two further ramparts, each with its own ditch. Because these stood below the main wall, "
        "anyone caught between them could be struck from the rampart above.[[cite:cgw-gardner]]",
        "The gate itself was cut through the main rampart on the south-west. It was reached by a winding approach that "
        "climbed at an easy slope between the curves of the outer ramparts, so that anyone coming up had to walk a long "
        "way under the wall before reaching the gate.[[cite:cgw-gardner]] Cadw describes the road up as sunk below the "
        "present level of the ditch and walled to some extent on both sides, with traces of a cobbled floor, and the Royal "
        "Commission speaks of up to three lines of rampart in front of the entrance, making a distinct entrance front, an "
        "approach built to impress as well as to defend.[[cite:cgw-cadw,cgw-coflein]] No second gate can now be seen. For "
        "water there were good springs round the foot of the hill, and two more inside the walls that ran at some seasons, "
        "one in the centre and one just within the eastern rampart.[[cite:cgw-gardner]]",
        "## The Stone Spikes",
        "The most striking thing at Craig Gwrtheyrn lies outside the gate. On the south-west side, beyond the outer "
        "rampart, Gardner recorded the remains of a chevaux de frise: a band of more or less pointed stones, some two "
        "feet long, set upright in the ground. About thirty of these spike stones were still in place when he drew them, "
        "and there were once many more, reaching as far as the gap in the approach to the gate, until they were taken to "
        "build a boundary wall that runs up the slope there.[[cite:cgw-gardner]]",
        "A field of upright stones like this was a hard thing to cross at speed. A man running at the gate had to pick "
        "his way between the spikes, and a horse could not charge through them at all, all the while under the eyes and "
        "the slings of the defenders on the walls above. Gardner set the spikes beside those at Y Gaer, Llanbedr, in the "
        "Conwy valley, one of the very few other forts in Wales where such stones survive.[[cite:cgw-gardner]] The Royal "
        "Commission counts the spikes as part of the entrance works.[[cite:cgw-coflein]]",
        "## When Was It Built?",
        "No one has yet dug Craig Gwrtheyrn. Gardner’s plans of 1932 are marked ‘unexcavated’, the inside of the fort is "
        "grass that was once ploughed, and no finds of any importance had been recorded from it.[[cite:cgw-gardner]] Cadw "
        "dates it, by its form, to the Iron Age, the long age from about 800 BC to the Roman conquest of Wales in AD "
        "74.[[cite:cgw-cadw]] When the Cambrian Archaeological Association climbed the hill in 1973, the stone spikes "
        "were taken as a pointer that the fort was begun about the fifth century BC.[[cite:cgw-cambrian1973]]",
        "So the walls are the work of the Britons of this part of Wales, the people the Romans knew as the Demetae, long "
        "before any king of the fifth century AD. A paper on the earthworks of south Cardiganshire in 1930 set it beside "
        "the Breiddin in Powys, another fort of the rough stone type with the remains of round huts in its walls, though "
        "smaller and plainer than that great fort.[[cite:cgw-cards1930]] Because it has never been dug, Cadw judges that "
        "it still holds a great deal of evidence for how it was built, when, and how it was used.[[cite:cgw-cadw]]",
        "-> place-breiddin.html | The Breiddin, the great stone fort on the border",
        "## Gwrtheyrn, King of the Britons",
        "The man whose name the rock carries ruled in Britain in the years after the Roman legions had gone. The Historia "
        "Brittonum says that Gwrtheyrn reigned in Britain when Theodosius and Valentinian were consuls of Rome, the year AD "
        "425, and that in the fourth year of his reign the Saxons came.[[cite:cgw-hb]] In his day, it says, the Britons "
        "had cause to fear the inroads of the Scots and Picts from the north, and it was against them that he took "
        "Hengist and Horsa and their men into his service.[[cite:cgw-hb,cgw-gardner]]",
        "The Historia’s English translator, J. A. Giles, added a note that matters for this hill. Gwrtheyrn, he wrote, is "
        "said to have been king of the Dimetae, the people of Dyfed. He was ‘entirely a Briton’, and the native Britons "
        "stood with him, while his rival Ambrosius, half a Roman by descent, took the Roman side.[[cite:cgw-hb]] Whatever "
        "else was later said of him, in that note he is a king of the Britons of the west, holding the old ways of his "
        "people against the pull of Rome.",
        "## Caer Gwrtheyrn Beside the Teifi",
        "In section 47 the Historia tells how Gwrtheyrn went into the kingdom of the Dimetae, and there built a castle of "
        "his own and named it after himself, Cair Guorthigirn, Caer Gwrtheyrn.[[cite:cgw-hb]] The Latin, as J. E. Lloyd "
        "quotes it, places this ‘arcem Guorthigirni’ ‘in regione Demetorum iuxta flumen Teibi’: the stronghold of Gwrtheyrn "
        "in the land of the Demetae, beside the river Teifi. Giles’s English has the Tywi instead.[[cite:cgw-lloyd,cgw-hb]]",
        "Lloyd had no doubt where it was. ‘The reference is, no doubt,’ he wrote in 1911, ‘to the fortified Craig "
        "Gwrtheyrn which stands near Llandysul.’[[cite:cgw-lloyd]] Gardner, writing his survey in 1932, came to the same "
        "view: there was, he said, little doubt that the stronghold on the banks of the Teifi was the hill fort he had "
        "just described. He left open only whether Gwrtheyrn built it new or strengthened a fortress already old, and he "
        "noted that the hill ‘still bears his name’, Craig Gwrtheyrn being the modern form of "
        "Guorthigirn.[[cite:cgw-gardner]] The Royal Commission’s record today says the same in plain words: the site is "
        "identified with the stronghold of Gwrtheyrn.[[cite:cgw-coflein]]",
        "## The Fire From Heaven",
        "The Historia tells the end of the castle as it found it written in the Life of Saint Germanus, Garmon in "
        "Cymraeg. Germanus followed Gwrtheyrn into Dyfed, and with his clergy he fasted and prayed to the Lord for three "
        "days and three nights. On the third night, at the third hour, fire fell suddenly from heaven and burned the "
        "castle, and the king, his wives and all who lived there with him died in it.[[cite:cgw-hb]]",
        "The Historia itself gives other accounts beside this one. Some said that the king left the castle and wandered "
        "until the end of his life, and some that the earth opened on the night of the fire, since no remains were found "
        "the next morning.[[cite:cgw-hb]] Gardner read the fire as lightning, and pointed out that the old books tell of "
        "lightning striking other hill strongholds of Wales too, such as the fort on Moel Fenlli and the rock of Deganwy, "
        "where hall roofs of timber and thatch on an open summit would have burned fast.[[cite:cgw-gardner]]",
        "Here the evidence needs to be read carefully. The Historia is an early chronicle, and it records what was told "
        "of Gwrtheyrn in the ninth century. The stones of Craig Gwrtheyrn have never been dug, so nothing yet shows "
        "whether people lived on the hill in the fifth century AD, and the Cambrian visitors of 1973 noted exactly that: "
        "there was as yet no excavated evidence for the time of Gwrtheyrn on the hill.[[cite:cgw-cambrian1973]] What the "
        "chronicle, the place name and the ruined walls agree on is the stronghold of a king of the Britons beside the "
        "Teifi, and a hill that has carried his name ever since.",
        "-> person-gwrtheyrn.html | Gwrtheyrn, king of the Britons",
        "-> person-garmon.html | Garmon (Germanus)",
        "## His Sons and the Land That Kept His Name",
        "Gwrtheyrn did not vanish without heirs. The Historia names his sons: Gwerthefyr (Vortimer), who fought the "
        "Saxons four times and drove them back; Categirn, who fell in the same battle as Horsa; Pascent, who reigned "
        "after his father in Builth and in the land called Guorthegirnaim, which Ambrosius, ‘the great king among the "
        "kings of Britain’, granted him; and Faustus, who built a large monastery.[[cite:cgw-hb]] Its next section gives "
        "the line of the kings of that land, from Fernvail son of Teudor back, father by father, to Pascent and to "
        "Gwrtheyrn himself, son of Guortheneu.[[cite:cgw-hb]]",
        "That land is Gwrtheyrnion, between the Wye and the hills of mid Wales, around Rhayader. Lloyd found that its "
        "early rulers traced their line to Gwrtheyrn Gwrthenau, and that its church at St Harmon’s, an old clas, was "
        "dedicated to Germanus, Garmon.[[cite:cgw-lloyd]] So the king of the Teifi rock is remembered in a whole "
        "district of Wales, as well as in a hill in Dyfed.",
        "-> person-gwrthefyr.html | Gwerthefyr (Vortimer), son of Gwrtheyrn",
        "## The Other Places of Gwrtheyrn",
        "Craig Gwrtheyrn is not the only place in Wales that keeps his name or his story. In the north, the Historia sets the "
        "meeting of the king and the boy Ambrosius on a summit in the mountains of Eryri, taken to be Dinas Emrys above "
        "Beddgelert, and Gardner pointed to the excavations made there by Major Breese, published in 1930.[[cite:cgw-hb,cgw-gardner]] In "
        "Llŷn, a deep valley under Yr Eifl is called Nant Gwrtheyrn, Gwrtheyrn’s valley, which has a page of its own on "
        "this site. Each place keeps one part of the same memory, and the rock on the Teifi keeps the part that the "
        "Historia ties to Dyfed.",
        "-> place-dinasemrys.html | Dinas Emrys, the fortress of Ambrosius",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn, Gwrtheyrn’s valley in Llŷn",
        "## How the Fort Has Fared",
        "The great danger to Craig Gwrtheyrn has never been war but good building stone. Gardner watched its rampart in "
        "the fences and farm buildings of the neighbourhood, and its spikes in a boundary wall.[[cite:cgw-gardner]] Yet "
        "the plan of the fort has come through: the ring of rubble round the top, the ditches, the outer ramparts at the "
        "gate, the sunken road with its walls and cobbles, and a band of the stone spikes still standing.[[cite:cgw-cadw,cgw-coflein]] "
        "The site is in good condition, and it is protected by law as a scheduled monument of national "
        "importance.[[cite:cgw-cadw]] It stands on farmland, so it is best seen from the public roads and paths around "
        "the hill.",
        "-> story-hillforts.html | The hill forts of Wales",
        "## The Rock and the King",
        "Put the evidence together and the story of the hill is clear. In the Iron Age, perhaps from about the fifth "
        "century BC, the Britons of the Teifi valley ringed this rock with a wall of great stones, cut ditches round it, "
        "built two more ramparts at its gentle side and planted a field of stone spikes before the gate.[[cite:cgw-cadw,cgw-cambrian1973]] "
        "Some thirteen centuries later, an early chronicle of the Britons told of a king, a Briton through and through, "
        "who made his own stronghold beside the Teifi in the land of Dyfed, and the hill still carries his "
        "name.[[cite:cgw-hb,cgw-lloyd]] The spade has not yet tested how the two stories meet. Until it does, Craig "
        "Gwrtheyrn stands above the river as it has for more than two thousand years: one of the best kept stone forts "
        "of west Wales, and the rock that Wales has called after Gwrtheyrn, king of the Britons.",
    ],
    cy=[
        "Bryn serth, creigiog yw Craig Gwrtheyrn, sy’n sefyll ar ei ben ei hun wrth afon Teifi, mewn dolen o’r afon "
        "ychydig i’r dwyrain o Landysul. Mae rhagfur cerrig adfeiliedig bryngaer yn amgylchynu ei gopa gwastad, ac wrth ei "
        "phorth de-orllewinol saif o hyd y pigau cerrig a osodwyd yn y ddaear i dorri rhuthr. Mae’r bryn yn dwyn enw "
        "Gwrtheyrn, y brenin a eilw’r Saeson yn Vortigern, ac mae’r Historia Brittonum, cronicl cynnar a ysgrifennwyd tua "
        "830 OC, yn sôn am gadarnle iddo ger Teifi yng ngwlad pobl Dyfed.[[cite:cgw-gardner,cgw-lloyd]] Mae’r dudalen hon "
        "yn rhoi’r hyn a ddengys y tir a’r hyn a ddywed yr hen lyfr, ochr yn ochr.",
        "|| Ble | Bryn creigiog mewn dolen o Deifi, tua milltir a hanner i’r dwyrain o Landysul, plwyf Llanfihangel-ar-Arth, Sir Gaerfyrddin[[cite:cgw-gardner,cgw-cards1930]]",
        "|| Y gaer | Rhagfur o gerrig garw o gwmpas y copa gwastad, ychydig dros 3¾ erw y tu mewn; 5½ erw gyda’r gweithfeydd allanol[[cite:cgw-gardner,cgw-cadw]]",
        "|| Uchder | Tua 300 troedfedd uwchben yr afon[[cite:cgw-gardner]]",
        "|| Ei hamddiffyn | Ffosydd, dau ragfur allanol wrth y porth de-orllewinol, a band o bigau cerrig ar eu sefyll[[cite:cgw-gardner,cgw-coflein]]",
        "|| Hen enw | Cair Guorthigirn, Caer Gwrtheyrn, yn yr Historia Brittonum[[cite:cgw-hb,cgw-lloyd]]",
        "|| Gwarchodaeth | Heneb gofrestredig o bwys cenedlaethol, Cadw CM023[[cite:cgw-cadw]]",
        "## Craig mewn Dolen o Deifi",
        "Llifa Teifi tua’r gorllewin o’r bryniau heibio i Lanybydder a Llandysul ar ei ffordd i Aberteifi. Ychydig i’r "
        "dwyrain o Landysul mae’r afon yn troi mewn dolen hir, ac o fewn y ddolen, yn agos at ei glan chwith, mae bryn "
        "creigiog ar ei ben ei hun yn codi tua 300 troedfedd uwchben y dŵr. Y bryn hwnnw yw Craig Gwrtheyrn. Mae’n lle "
        "cryf sy’n rheoli’r wlad o’i gwmpas. Mae tir ychydig yn uwch hanner milltir i ffwrdd i’r de-orllewin ac i’r "
        "de-ddwyrain, ond ar ochr yr afon mae’r llethrau’n disgyn yn serth, ac ar y gogledd-ddwyrain mae’r llethr mor serth "
        "fel na fu angen ffos yno erioed.[[cite:cgw-gardner]] Mae’r Comisiwn Brenhinol yn ei ddisgrifio’n syml fel copa "
        "unig uwchben dyffryn Teifi.[[cite:cgw-coflein]]",
        "Saif y bryn ar ochr ddeheuol yr afon. Roedd y ffaith fach honno’n bwysig i J. E. Lloyd, hanesydd mawr Cymru’r "
        "Oesoedd Canol, am ei bod yn gosod Craig Gwrtheyrn yn Sir Gaerfyrddin, ym mhlwyf Llanfihangel-ar-Arth, ac yn yr "
        "hen gantref a alwyd wedyn y Cantref Mawr, tra perthynai Llandysul dros y dŵr i Geredigion.[[cite:cgw-lloyd,cgw-cadw]] "
        "Mae caer ar afon yn gaer ar ffordd ac ar ffin, ac o ben y graig hon gellid gwylio’r dyffryn i fyny ac i lawr am "
        "filltiroedd.",
        "## Muriau’r Gaer",
        "Mae’r gaer yn gorchuddio copa gwastad y bryn i gyd. Mesurodd Willoughby Gardner, a’i harolygodd ar ran Cymdeithas "
        "Hynafiaethau Cymru ac a gyhoeddodd ei gynlluniau yn 1932, y tir y tu mewn i’r prif ragfur yn ychydig dros dair "
        "erw a thri chwarter.[[cite:cgw-gardner]] Mae Cadw, gan gyfrif y gweithfeydd allanol hefyd, yn rhoi pum erw a "
        "hanner, a’r Comisiwn Brenhinol yn rhoi’r lloc fel tua 160 metr o’r gogledd i’r de wrth 125 metr ar draws, tua 525 "
        "troedfedd wrth 410.[[cite:cgw-cadw,cgw-coflein]]",
        "Ei phrif amddiffyn oedd rhagfur mawr o gerrig garw wedi’u gosod yn sych, heb forter, yn rhedeg yr holl ffordd o "
        "gwmpas y copa. Cafodd Gardner ef rhwng saith a deg troedfedd o led. Fe’i codwyd o glogfeini mawr, llawer ohonynt "
        "yn barod ar y fan, ac o slabiau gwastad mawr iawn a chwarelwyd ar ben y bryn ei hun. Roedd y cerrig hynny’n rhy "
        "ddefnyddiol i’w gadael: cariwyd y rhan fwyaf o’r rhai mwyaf ymaith, a gwelodd Gardner hwy wedi’u codi yn y "
        "cloddiau a’r adeiladau fferm o gwmpas y bryn. Rwbel yw’r hyn sydd ar ôl gan mwyaf, wedi syrthio i lawr y llethr, "
        "fel na ellir dweud mwyach beth oedd uchder cyntaf y mur.[[cite:cgw-gardner]] Mae Cadw yn ei chyfrif ymhlith "
        "caerau’r math cerrig garw, ac yn nodi olion cytiau crynion yn y rhagfur a nifer o bantiau crwn y tu "
        "mewn.[[cite:cgw-cadw,cgw-cards1930]]",
        "Y tu allan i’r rhagfur, o gwmpas y rhan fwyaf o’r gaer, mae ffos sylweddol. Ar y dwyrain mae tua 30 troedfedd o "
        "led, ac ar y de-dde-orllewin 41 troedfedd; heddiw mae hanner llawn o gerrig a syrthiodd o’r mur "
        "uwchben.[[cite:cgw-gardner]] Yma ac acw yn sylfeini adfeiliedig y rhagfur cafodd Gardner dyllau â leinin cerrig, "
        "fel pe bai i byst, y rhan fwyaf yn fach, ond roedd un ar yr ochr dde-dde-ddwyreiniol yn droedfedd a hanner wrth "
        "ddwy droedfedd, digon mawr i bren trwm.[[cite:cgw-gardner]] Efallai i fur cerrig â physt ynddo gario llwybr "
        "ymladd neu ganllaw pren unwaith, er mai cloddio’n unig a allai ddangos hynny.",
        "## Y Ffordd i Fyny at y Porth",
        "Mae gan bob caer ochr wan, ac yng Nghraig Gwrtheyrn y gorllewin a’r de-orllewin yw honno, lle mae’r llethr yn "
        "fwy graddol nag yn unman arall. Atebodd yr adeiladwyr hi â rhagor o waith. Yn is i lawr y llethr, y tu hwnt i’r "
        "prif ragfur a’i ffos, codasant ddau ragfur arall, pob un â’i ffos ei hun. Gan eu bod islaw’r prif fur, gellid taro "
        "unrhyw un a ddaliwyd rhyngddynt o’r rhagfur uwchben.[[cite:cgw-gardner]]",
        "Torrwyd y porth ei hun drwy’r prif ragfur ar y de-orllewin. Fe’i cyrhaeddid ar hyd ffordd droellog a ddringai’n "
        "raddol rhwng troadau’r rhagfuriau allanol, fel bod rhaid i unrhyw un a ddeuai i fyny gerdded ffordd hir dan y mur "
        "cyn cyrraedd y porth.[[cite:cgw-gardner]] Mae Cadw yn disgrifio’r ffordd i fyny fel un wedi suddo islaw lefel y "
        "ffos heddiw ac â waliau i ryw raddau ar y ddwy ochr, ag olion llawr cerrig crynion, ac mae’r Comisiwn Brenhinol yn "
        "sôn am hyd at dair llinell o ragfur o flaen y fynedfa, yn gwneud ffrynt mynedfa amlwg, ffordd i mewn a godwyd i "
        "greu argraff yn ogystal ag i amddiffyn.[[cite:cgw-cadw,cgw-coflein]] Ni ellir gweld ail borth bellach. Am ddŵr "
        "roedd ffynhonnau da o gwmpas troed y bryn, a dwy arall y tu mewn i’r muriau a redai ar rai adegau o’r flwyddyn, un "
        "yn y canol ac un ychydig y tu mewn i’r rhagfur dwyreiniol.[[cite:cgw-gardner]]",
        "## Y Pigau Cerrig",
        "Mae’r peth mwyaf trawiadol yng Nghraig Gwrtheyrn y tu allan i’r porth. Ar yr ochr dde-orllewinol, y tu hwnt i’r "
        "rhagfur allanol, cofnododd Gardner weddillion chevaux de frise: band o gerrig fwy neu lai pigfain, rhyw ddwy "
        "droedfedd o hyd, wedi’u gosod ar eu sefyll yn y ddaear. Roedd tua deg ar hugain o’r cerrig pigog hyn yn eu lle o "
        "hyd pan dynnodd eu llun, ac roedd llawer mwy unwaith, yn ymestyn cyn belled â’r bwlch yn y ffordd at y porth, nes "
        "eu cymryd i godi wal derfyn sy’n rhedeg i fyny’r llethr yno.[[cite:cgw-gardner]]",
        "Roedd cae o gerrig ar eu sefyll fel hyn yn beth anodd ei groesi ar frys. Rhaid i ddyn a redai at y porth bigo’i "
        "ffordd rhwng y pigau, ac ni allai ceffyl ruthro drwyddynt o gwbl, a hynny i gyd dan lygaid a ffyn tafl yr "
        "amddiffynwyr ar y muriau uwchben. Gosododd Gardner y pigau wrth ochr y rhai yn y Gaer, Llanbedr, yn nyffryn Conwy, "
        "un o’r ychydig iawn o gaerau eraill yng Nghymru lle mae cerrig o’r fath wedi goroesi.[[cite:cgw-gardner]] Mae’r "
        "Comisiwn Brenhinol yn cyfrif y pigau yn rhan o waith y fynedfa.[[cite:cgw-coflein]]",
        "## Pryd y’i Codwyd?",
        "Nid oes neb wedi cloddio Craig Gwrtheyrn eto. Mae cynlluniau Gardner o 1932 yn ei nodi ‘heb ei chloddio’, glaswellt a "
        "aredig unwaith yw tu mewn y gaer, ac ni chofnodwyd unrhyw ddarganfyddiadau o bwys ohoni.[[cite:cgw-gardner]] Mae "
        "Cadw yn ei dyddio, o’i ffurf, i Oes yr Haearn, yr oes hir o tua 800 CC hyd goncwest Rufeinig Cymru yn 74 "
        "OC.[[cite:cgw-cadw]] Pan ddringodd Cymdeithas Hynafiaethau Cymru’r bryn yn 1973, cymerwyd y pigau cerrig yn "
        "arwydd i’r gaer gael ei dechrau tua’r bumed ganrif CC.[[cite:cgw-cambrian1973]]",
        "Felly gwaith Brythoniaid y rhan hon o Gymru yw’r muriau, y bobl a adwaenai’r Rhufeiniaid fel y Demetae, ymhell "
        "cyn unrhyw frenin o’r bumed ganrif OC. Gosododd papur ar wrthgloddiau de Ceredigion yn 1930 hi wrth ochr y "
        "Breiddin ym Mhowys, caer arall o’r math cerrig garw ag olion cytiau crynion yn ei muriau, er yn llai ac yn "
        "symlach na’r gaer fawr honno.[[cite:cgw-cards1930]] Gan na chloddiwyd hi erioed, barna Cadw ei bod yn dal llawer "
        "iawn o dystiolaeth am sut y’i codwyd, pryd, a sut y’i defnyddiwyd.[[cite:cgw-cadw]]",
        "-> place-breiddin.html | Y Breiddin, y gaer gerrig fawr ar y ffin",
        "## Gwrtheyrn, Brenin y Brythoniaid",
        "Teyrnasai’r gŵr y mae’r graig yn dwyn ei enw ym Mhrydain yn y blynyddoedd wedi i’r llengoedd Rhufeinig fynd. "
        "Dywed yr Historia Brittonum i Wrtheyrn deyrnasu ym Mhrydain pan oedd Theodosius a Valentinian yn gonswliaid "
        "Rhufain, blwyddyn 425 OC, ac i’r Saeson ddod ym mhedwaredd flwyddyn ei deyrnasiad.[[cite:cgw-hb]] Yn ei ddydd, "
        "meddai, roedd gan y Brythoniaid achos i ofni cyrchoedd y Sgotiaid a’r Pictiaid o’r gogledd, ac yn eu herbyn hwy "
        "y cymerodd Hengist a Horsa a’u gwŷr i’w wasanaeth.[[cite:cgw-hb,cgw-gardner]]",
        "Ychwanegodd cyfieithydd Saesneg yr Historia, J. A. Giles, nodyn sy’n bwysig i’r bryn hwn. Dywedir, meddai, i "
        "Wrtheyrn fod yn frenin y Dimetae, pobl Dyfed. Roedd ‘yn Frython llwyr’, a safai’r Brythoniaid brodorol gydag ef, "
        "tra cymerai ei wrthwynebydd Emrys, hanner Rhufeiniwr o dras, ochr Rhufain.[[cite:cgw-hb]] Beth bynnag a "
        "ddywedwyd amdano wedyn, yn y nodyn hwnnw brenin Brythoniaid y gorllewin ydyw, yn dal hen ffyrdd ei bobl yn erbyn "
        "tynfa Rhufain.",
        "## Caer Gwrtheyrn ger Teifi",
        "Ym mhennod 47 mae’r Historia yn adrodd sut yr aeth Gwrtheyrn i deyrnas y Dimetae, a chodi yno gaer iddo’i hun a’i "
        "henwi ar ei ôl ei hun, Cair Guorthigirn, Caer Gwrtheyrn.[[cite:cgw-hb]] Mae’r Lladin, fel y dyfynna J. E. Lloyd "
        "ef, yn gosod yr ‘arcem Guorthigirni’ hon ‘in regione Demetorum iuxta flumen Teibi’: cadarnle Gwrtheyrn yng ngwlad "
        "y Demetae, ger afon Teifi. Mae Saesneg Giles yn rhoi Tywi yn ei lle.[[cite:cgw-lloyd,cgw-hb]]",
        "Nid oedd gan Lloyd amheuaeth ble roedd hi. Cyfeiria, meddai yn 1911, ‘yn ddiau’ at Graig Gwrtheyrn gaerog sy’n "
        "sefyll ger Llandysul.[[cite:cgw-lloyd]] Daeth Gardner, wrth ysgrifennu ei arolwg yn 1932, i’r un farn: nid oedd "
        "fawr o amheuaeth, meddai, mai’r gaer ar lannau Teifi oedd y fryngaer yr oedd newydd ei disgrifio. Gadawodd yn "
        "agored yn unig ai Gwrtheyrn a’i cododd o’r newydd ynteu cryfhau caer a oedd eisoes yn hen, a nododd fod y bryn "
        "‘yn dal i ddwyn ei enw’, Craig Gwrtheyrn yn ffurf ddiweddar ar Guorthigirn.[[cite:cgw-gardner]] Mae cofnod y "
        "Comisiwn Brenhinol heddiw yn dweud yr un peth mewn geiriau plaen: uniaethir y safle â chadarnle "
        "Gwrtheyrn.[[cite:cgw-coflein]]",
        "## Y Tân o’r Nef",
        "Mae’r Historia yn adrodd diwedd y gaer fel y cafodd ef wedi’i ysgrifennu ym Muchedd Sant Germanus, Garmon yn "
        "Gymraeg. Dilynodd Garmon Wrtheyrn i Ddyfed, a chyda’i glerigwyr ymprydiodd a gweddïodd ar yr Arglwydd am dridiau "
        "a theirnos. Ar y drydedd nos, ar y drydedd awr, syrthiodd tân yn sydyn o’r nef a llosgi’r gaer, a bu farw’r "
        "brenin, ei wragedd a phawb a oedd yn byw yno gydag ef ynddi.[[cite:cgw-hb]]",
        "Mae’r Historia ei hun yn rhoi hanesion eraill wrth ochr hwn. Dywedai rhai i’r brenin adael y gaer a chrwydro hyd "
        "ddiwedd ei oes, a rhai i’r ddaear agor ar noson y tân, gan na chafwyd dim olion fore trannoeth.[[cite:cgw-hb]] "
        "Darllenodd Gardner y tân fel mellten, a nododd fod yr hen lyfrau’n sôn am fellt yn taro cadarnleoedd eraill ar "
        "fryniau Cymru hefyd, megis y gaer ar Foel Fenlli a chraig Degannwy, lle byddai toeau neuaddau o bren a gwellt ar "
        "gopa agored wedi llosgi’n gyflym.[[cite:cgw-gardner]]",
        "Yma rhaid darllen y dystiolaeth yn ofalus. Cronicl cynnar yw’r Historia, ac mae’n cofnodi’r hyn a adroddid am "
        "Wrtheyrn yn y nawfed ganrif. Ni chloddiwyd cerrig Craig Gwrtheyrn erioed, felly nid oes dim eto’n dangos a fu "
        "pobl yn byw ar y bryn yn y bumed ganrif OC, a nododd ymwelwyr Cymdeithas Hynafiaethau Cymru yn 1973 yr union beth "
        "hwnnw: nid oedd tystiolaeth o gloddio eto am gyfnod Gwrtheyrn ar y bryn.[[cite:cgw-cambrian1973]] Yr hyn y mae’r "
        "cronicl, yr enw lle a’r muriau adfeiliedig yn cytuno arno yw cadarnle brenin y Brythoniaid ger Teifi, a bryn sydd "
        "wedi dwyn ei enw byth ers hynny.",
        "-> person-gwrtheyrn.html | Gwrtheyrn, brenin y Brythoniaid",
        "-> person-garmon.html | Garmon (Germanus)",
        "## Ei Feibion a’r Wlad a Gadwodd ei Enw",
        "Ni ddiflannodd Gwrtheyrn heb etifeddion. Mae’r Historia yn enwi ei feibion: Gwerthefyr, a ymladdodd â’r Saeson "
        "bedair gwaith a’u gyrru’n ôl; Categirn, a syrthiodd yn yr un frwydr â Horsa; Pasgen, a deyrnasodd ar ôl ei dad ym "
        "Muellt ac yn y wlad a elwir Gwrtheyrnion, a roddodd Emrys, ‘y brenin mawr ymhlith brenhinoedd Prydain’, iddo; a "
        "Ffawstus, a gododd fynachlog fawr.[[cite:cgw-hb]] Mae ei bennod nesaf yn rhoi llinach brenhinoedd y wlad honno, o "
        "Ffernfael fab Tewdwr yn ôl, o dad i dad, at Basgen ac at Wrtheyrn ei hun, mab Gwrthenau.[[cite:cgw-hb]]",
        "Y wlad honno yw Gwrtheyrnion, rhwng Gwy a bryniau canolbarth Cymru, o gwmpas Rhaeadr Gwy. Cafodd Lloyd fod ei "
        "rheolwyr cynnar yn olrhain eu llinach i Wrtheyrn Gwrthenau, a bod ei heglwys yn Llanarmon (St Harmon’s), hen "
        "glas, wedi’i chysegru i Garmon.[[cite:cgw-lloyd]] Felly cofir brenin craig Teifi mewn ardal gyfan o Gymru, yn "
        "ogystal ag mewn bryn yn Nyfed.",
        "-> person-gwrthefyr.html | Gwerthefyr, mab Gwrtheyrn",
        "## Mannau Eraill Gwrtheyrn",
        "Nid Craig Gwrtheyrn yw’r unig le yng Nghymru sy’n cadw ei enw neu ei hanes. Yn y gogledd, mae’r Historia yn gosod "
        "cyfarfod y brenin a’r bachgen Emrys ar gopa ym mynyddoedd Eryri, y cymerir mai Dinas Emrys uwchben Beddgelert ydyw, "
        "a chyfeiriodd Gardner at y cloddio a wnaeth yr Uwchgapten Breese yno, a gyhoeddwyd yn 1930.[[cite:cgw-hb,cgw-gardner]] Yn Llŷn, gelwir "
        "cwm dwfn dan yr Eifl yn Nant Gwrtheyrn, ac mae iddo dudalen ei hun ar y wefan hon. Mae pob lle’n cadw un rhan o’r "
        "un cof, a’r graig ar Deifi’n cadw’r rhan y mae’r Historia yn ei chlymu wrth Ddyfed.",
        "-> place-dinasemrys.html | Dinas Emrys, caer Emrys",
        "-> place-nant-gwrtheyrn.html | Nant Gwrtheyrn yn Llŷn",
        "## Hynt y Gaer",
        "Nid rhyfel fu’r perygl mawr i Graig Gwrtheyrn erioed ond cerrig adeiladu da. Gwelodd Gardner ei rhagfur yng "
        "nghloddiau ac adeiladau fferm yr ardal, a’i phigau mewn wal derfyn.[[cite:cgw-gardner]] Eto mae cynllun y gaer "
        "wedi goroesi: y cylch o rwbel o gwmpas y copa, y ffosydd, y rhagfuriau allanol wrth y porth, y ffordd suddedig â’i "
        "waliau a’i cherrig crynion, a band o’r pigau cerrig yn dal i sefyll.[[cite:cgw-cadw,cgw-coflein]] Mae’r safle "
        "mewn cyflwr da, ac fe’i gwarchodir gan y gyfraith fel heneb gofrestredig o bwys cenedlaethol.[[cite:cgw-cadw]] "
        "Saif ar dir fferm, felly mae orau ei gweld o’r ffyrdd a’r llwybrau cyhoeddus o gwmpas y bryn.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "## Y Graig a’r Brenin",
        "Rhowch y dystiolaeth ynghyd ac mae hanes y bryn yn glir. Yn Oes yr Haearn, efallai o tua’r bumed ganrif CC, "
        "amgylchynodd Brythoniaid dyffryn Teifi y graig hon â mur o gerrig mawr, torri ffosydd o’i chwmpas, codi dau "
        "ragfur arall ar ei hochr raddol a phlannu cae o bigau cerrig o flaen y porth.[[cite:cgw-cadw,cgw-cambrian1973]] "
        "Rhyw dair canrif ar ddeg yn ddiweddarach, adroddodd cronicl cynnar y Brythoniaid am frenin, Brython drwyddo "
        "draw, a gododd ei gadarnle ei hun ger Teifi yng ngwlad Dyfed, ac mae’r bryn yn dal i ddwyn ei "
        "enw.[[cite:cgw-hb,cgw-lloyd]] Nid yw’r rhaw wedi profi eto sut y mae’r ddwy stori’n cwrdd. Hyd nes y gwna, saif "
        "Craig Gwrtheyrn uwchben yr afon fel y gwnaeth ers dros ddwy fil o flynyddoedd: un o gaerau cerrig gorau gorllewin "
        "Cymru, a’r graig a alwodd Cymru ar ôl Gwrtheyrn, brenin y Brythoniaid.",
    ],
)
