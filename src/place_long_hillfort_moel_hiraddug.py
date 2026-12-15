"""Moel Hiraddug, Dyserth: the great stone-walled hillfort at the northern end of the Clwydian Range, where the bronze
fittings of a shield and a plaque with a three-armed whirl were found in making a road for the iron miners in 1872, and
where the limestone quarry has taken the northern third of the fort, dug in rescue from 1954 to 1980. A ten-minute
hillfort page (batch 2 of 15 December 2026, writer "a"). Same format as src/place_long.py; the place id is
"moel-hiraddug", so the page is place-moel-hiraddug.html.

Sources read 15 Dec 2026 (prefix mhd-): Coflein (RCAHMW) 95092, read in the browser on the PC; Atlas of Hillforts of
Britain and Ireland WA1154; Amgueddfa Cymru collection records 32.175/1-4 (electrotypes of the 1872 finds); W. J. Hemp,
'A La Tène shield from Moel Hiraddug, Flintshire', Archaeologia Cambrensis 83 (1928), 253-84, C. Houlder, 'Rescue
excavations at Moel Hiraddug I', Flintshire Historical Society Journal 19 (1961), 1-20, K. S. Brassil and others, 'Rescue
excavations at Moel Hiraddug between 1960 and 1980', ibid. 30 (1981-2), 13-88, J. Forde-Johnston, 'The hill-forts of the
Clwyds', Archaeologia Cambrensis 114 (1965), and 'Flintshire in Domesday Book', Flintshire Historical Society vol. 11,
all as Welsh Journals snippets; G. Guilbert, Internet Archaeology 48 (2018); Thomas Pennant, Tours in Wales vol. II (1883
ed.); Samuel Lewis, Topographical Dictionary of Wales (1834) vol. I, Cwm; P. C. Bartrum, A Welsh Classical Dictionary
(1993). House rules: no 'Celtic' (the art is named La Tène); no doubt words; miles, feet and acres."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["mhd-coflein"] = src(
    "Coflein 95092", "Coflein 95092", "Moel Hiraddug Camp (NPRN 95092)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), John Wiles, 2 January 2008",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), John Wiles, 2 Ionawr 2008",
    "Crowning the isolated hill are traces of 'a titanic stone walled fortress', the northern part of which, with the hill "
    "itself, has been obliterated by limestone quarrying; late Iron Age metalwork including shield fittings found in making "
    "a road to a mine on the summit in 1872; excavations ahead of quarrying 1954-1980, mostly on the ramparts; about 12 ha, "
    "roughly 450 m north-south by 200 m; denuded and tumbled stone walls 4.0-6.0 m wide, of rubble between stone block "
    "revetments; a single wall on the precipitous west, up to three walls with ditches and a counterscarp bank on the "
    "east; the inner wall turning in to form an outer enclosure 70-75 m across; the inner or main enclosure 7.5 ha, 60-90 m "
    "wide at the south end on the summit ridge and up to 175 m wide to the north; entrances to the main enclosure from the "
    "outer, two in the short south side with complex outworks, and in the north and east; traces of perhaps at least 50 "
    "roundhouses; post-built structures plotted from grass marks; few finds point to occupation in the fourth century BC "
    "and radiocarbon dates suggest construction at least a century earlier; the outer circuit perhaps an original 10.5 ha "
    "fort to which the inner was added; the 1872 metalwork probably of the first century BC/AD, showing the fort remained a "
    "significant feature in the landscape.",
    "Ar ben y bryn unig mae olion ‘caer anferth â muriau cerrig’, a dilewyd ei rhan ogleddol, gyda’r bryn ei hun, gan chwarel "
    "galchfaen; cafwyd gwaith metel o Oes yr Haearn ddiweddar gan gynnwys addurniadau tarian wrth wneud ffordd at fwynglawdd ar "
    "y copa yn 1872; cloddio cyn y chwarel 1954-1980, ar y rhagfuriau yn bennaf; tua 12 ha, tua 450 m o’r gogledd i’r de wrth "
    "200 m; muriau cerrig wedi’u herydu a’u chwalu 4.0-6.0 m o led, o rwbel rhwng wynebau o flociau cerrig; un mur ar y "
    "gorllewin serth, hyd at dri mur â ffosydd a gwrthglawdd ar y dwyrain; y mur mewnol yn troi i mewn i ffurfio amgaead "
    "allanol 70-75 m ar draws; yr amgaead mewnol neu brif amgaead yn 7.5 ha, 60-90 m o led yn y pen deheuol ar y grib ac hyd at "
    "175 m i’r gogledd; mynedfeydd i’r prif amgaead o’r allanol, dwy yn yr ochr ddeheuol fer â gwrthgloddiau cymhleth, ac yn y "
    "gogledd a’r dwyrain; olion efallai o leiaf 50 o dai crwn; adeiladau ar byst wedi’u plotio o olion yn y glaswellt; "
    "ychydig o ddarganfyddiadau’n dangos byw yno yn y bedwaredd ganrif CC a dyddiadau radiocarbon yn awgrymu codi ganrif yn "
    "gynharach o leiaf; y cylch allanol efallai’n gaer wreiddiol 10.5 ha, ac ychwanegwyd yr un mewnol; gwaith metel 1872 o’r "
    "ganrif gyntaf CC/OC yn ôl pob tebyg, yn dangos bod y gaer yn dal yn nodwedd bwysig yn y tirwedd.",
    url="https://coflein.gov.uk/en/site/95092")

CITES["mhd-atlas"] = src(
    "Atlas of Hillforts WA1154", "Atlas Bryngaerau WA1154", "Moel Hiraddug (WA1154)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford and University of Edinburgh",
    "Atlas of Hillforts of Britain and Ireland, Prifysgol Rhydychen a Phrifysgol Caeredin",
    "A complex, large and isolated contour hillfort on a prominent Carboniferous Limestone outcrop at the northern "
    "extremity of the Clwydian Range, above the coastal plain and the sea at Dyserth; altitude 265 m; about 450 m by 200 m, "
    "10.5 ha; about one-third quarried away, with rescue excavations 1954-80 (Brassil et al. 1982); ramparts of stone rubble "
    "between stone block revetments; four possible entrances, complex, with guard chambers; once perhaps at least 50 "
    "roundhouses; four-post huts in groups, possible zoning as at Moel y Gaer, Rhosesmor; a hoard of metalwork found in "
    "making a road to a mine on the summit in 1872, including swords, plaques and a shield-boss, the first two lost, the "
    "last surviving in the Powysland Museum at Welshpool; excavation found a fine bronze early La Tène bow brooch and an "
    "openwork iron disc harness mount, with items of antler, bone, stone, flint and chert; finds point to occupation in the "
    "fourth century BC and radiocarbon dates to the sixth and fifth centuries BC; a stream about a third of a mile outside the fort.",
    "Bryngaer gyfuchlin gymhleth, fawr ac unig ar frigiad amlwg o Galchfaen Carbonifferaidd ym mhen gogleddol Bryniau Clwyd, "
    "uwchben gwastadedd yr arfordir a’r môr yn Nyserth; uchder 265 m; tua 450 m wrth 200 m, 10.5 ha; tua thraean wedi’i "
    "chwarelu ymaith, â chloddio achub 1954-80 (Brassil ac eraill 1982); rhagfuriau o rwbel cerrig rhwng wynebau o flociau "
    "cerrig; pedair mynedfa bosibl, cymhleth, â chelloedd gwarchod; efallai o leiaf 50 o dai crwn ar un adeg; cytiau pedwar-"
    "postyn mewn grwpiau, rhannu’n ardaloedd efallai fel ym Moel y Gaer, Rhosesmor; celc o waith metel a gafwyd wrth wneud "
    "ffordd at fwynglawdd ar y copa yn 1872, gan gynnwys cleddyfau, platiau a both tarian, y ddau gyntaf ar goll, a’r olaf yn "
    "Amgueddfa Powysland yn y Trallwng; cafwyd yn y cloddio dlws bwa efydd cain o’r La Tène cynnar a disg haearn agored o "
    "harnais ceffyl, gydag eitemau o gorn carw, asgwrn, carreg, fflint a chert; mae’r darganfyddiadau’n dangos byw yno yn y "
    "bedwaredd ganrif CC a’r dyddiadau radiocarbon yn y chweched a’r bumed ganrif CC; nant tua thraean milltir y tu allan i’r gaer.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1154.html")

CITES["mhd-museum"] = src(
    "Amgueddfa Cymru 32.175", "Amgueddfa Cymru 32.175", "Electrotypes of the Moel Hiraddug shield fittings and plaques (32.175/1-4)",
    "Amgueddfa Cymru - Museum Wales, Collections Online, Archaeology and Numismatics",
    "Amgueddfa Cymru, Casgliadau Ar-lein, Archaeoleg a Nwmismateg",
    "Chance finds from Moel Hiraddug, 'found with fragments of iron \"swords\" (now lost) under rubble collapsed from the "
    "outer face of the innermost rampart of the hillfort'; electrotypes donated 23 April 1932: 32.175/1, a thin copper-alloy "
    "covering for a spindle-shaped shield boss, 460 mm long, with a central raised boss and three raised lines radiating on "
    "each side; 32.175/2, a pelta-shaped plate 500 mm long, one of a pair flanking the boss cover, with rivet holes round its "
    "edge; 32.175/3, a square plate 162 by 152 mm with traces of tinning, a moulded edge and a central roundel holding an "
    "embossed triskele, perforated at the centre and corners for fixing; 32.175/4, a triangular plate with hollow sides and a "
    "central hole within a raised circular moulding, 96 mm long.",
    "Darganfyddiadau ar hap o Foel Hiraddug, ‘a gafwyd gyda darnau o “gleddyfau” haearn (ar goll bellach) dan rwbel a syrthiodd "
    "o wyneb allanol rhagfur mewnol y fryngaer’; electroteipiau a roddwyd 23 Ebrill 1932: 32.175/1, gorchudd tenau o aloi copr "
    "i both tarian siâp gwerthyd, 460 mm o hyd, â both canolog uchel a thair llinell uchel yn ymledu bob ochr; 32.175/2, plât "
    "siâp pelta 500 mm o hyd, un o bâr bob ochr i orchudd y both, â thyllau rhybedion o gwmpas ei ymyl; 32.175/3, plât sgwâr 162 "
    "wrth 152 mm ag olion tunio, ymyl wedi’i fowldio a chylch canolog yn dal treiscel boglynnog, â thyllau yn y canol a’r "
    "corneli i’w osod; 32.175/4, plât trionglog ag ochrau ceugrwm a thwll canolog o fewn mowldin crwn uchel, 96 mm o hyd.",
    url="https://museum.wales/collections/online/object/34a335f8-85d2-333f-8b4f-32c435762841")

CITES["mhd-hemp"] = src(
    "Hemp, Arch. Camb. 1928", "Hemp, Arch. Camb. 1928", "A La Tène shield from Moel Hiraddug, Flintshire",
    "W. J. Hemp, Archaeologia Cambrensis 83 (7th series vol. 8, 1928), 253-84; Welsh Journals, National Library of Wales",
    "W. J. Hemp, Archaeologia Cambrensis 83 (7fed gyfres cyf. 8, 1928), 253-84; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Stone-walled forts crown several summits of the line of hills bounding the eastern side of the Vale of Clwyd, 'and the "
    "most northerly of the series is that on Moel Hiraddug'; 'Hiraddug' an ancient name, Raduch in Domesday and Yraduck in a "
    "charter to St Werburgh's, Chester, dated 1093; the hill falls steeply to the west; mining had gone on on the hill for "
    "many years, and 'in the year 1872 a new road was made into the interior to enable carts to carry away the iron ore'; "
    "the account in the Montgomeryshire Collections records the objects found in making this road, and a memoir of the "
    "Geological Survey places the site '30 yards east of the Nickel and Cobalt mine'; the road carried in through the "
    "inmost and main line of the defences by a breach; a reconstruction of the shield, with the boss sheath, crescent "
    "plates, rectangular and three-cornered plates; compared with the shields of Witham, Grimthorpe and Battersea.",
    "Mae caerau â muriau cerrig yn coroni sawl copa ar y llinell o fryniau sy’n ffinio ochr ddwyreiniol Dyffryn Clwyd, a’r fwyaf "
    "gogleddol o’r gyfres yw honno ar Foel Hiraddug; mae ‘Hiraddug’ yn hen enw, Raduch yn Llyfr Domesday ac Yraduck mewn siarter "
    "i Sant Werburgh, Caer, dyddiedig 1093; mae’r bryn yn disgyn yn serth i’r gorllewin; bu mwyngloddio ar y bryn ers blynyddoedd "
    "lawer, ac yn 1872 gwnaed ffordd newydd i’r tu mewn i alluogi troliau i gludo’r mwyn haearn ymaith; cofnoda’r hanes yn y "
    "Montgomeryshire Collections y gwrthrychau a gafwyd wrth wneud y ffordd, a gosoda cofiant yr Arolwg Daearegol y safle ‘30 "
    "llath i’r dwyrain o’r mwynglawdd Nicel a Chobalt’; aeth y ffordd i mewn drwy linell fewnol a phennaf yr amddiffynfeydd "
    "drwy fwlch; ailgread o’r darian, â gwain y both, platiau cilgant, platiau petryal a thrionglog; cymharu â tharianau "
    "Witham, Grimthorpe a Battersea.",
    url=_WJ + "%22La+T%C3%A8ne+shield+from+Moel+Hiraddug%22")

CITES["mhd-houlder"] = src(
    "Houlder, Flints. Hist. Soc. 1961", "Houlder, Cymd. Hanes Sir y Fflint 1961", "Rescue excavations at Moel Hiraddug, I: excavations in 1954-55",
    "Christopher Houlder, Flintshire Historical Society Journal 19 (1961), 1-20; Welsh Journals, National Library of Wales",
    "Christopher Houlder, Cylchgrawn Cymdeithas Hanes Sir y Fflint 19 (1961), 1-20; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "'Owing to the threatened mutilation of the Iron Age hillfort on Moel Hiraddug by the extension of the Dyserth limestone "
    "quarries, a rescue excavation was conducted by the Ministry of Works from July 25th to August 21st 1954, and from June "
    "6th to 18th 1955. Eight labourers were employed'; only the northern part of the hill scheduled for quarrying, "
    "'threatening about one third of the area within the defences'; at least two periods of construction, with both the top "
    "and the bottom of the steep south end fortified and a third line crossing it half-way up; few definite stone huts, but "
    "certain circles on the east slope of the ridge; the only definite hut examined (Site D) on the ridge at 740 ft O.D.; "
    "the north-west gateway excavated more fully in the milder weather of 1955; the shield site of 1872 re-examined, where "
    "fragments of a La Tène shield and other metal objects were found during the making of a road through the defences for "
    "the removal of iron ore; Hemp quoted, placing the shield 'within the period of La Tène II, say the second century B.C. on "
    "continental dating, but possibly later in a spot so remote from the continent as Moel Hiraddug'.",
    "Oherwydd bygythiad i fryngaer Oes yr Haearn ar Foel Hiraddug gan estyn chwareli calchfaen Dyserth, cynhaliwyd cloddio achub "
    "gan y Weinyddiaeth Gwaith o 25 Gorffennaf i 21 Awst 1954, ac o 6 i 18 Mehefin 1955, ag wyth gweithiwr; dim ond rhan ogleddol "
    "y bryn a glustnodwyd i’w chwarelu, gan fygwth tua thraean o’r tir o fewn yr amddiffynfeydd; o leiaf ddau gyfnod adeiladu, â "
    "phen a gwaelod pen deheuol serth y bryn wedi’u cadarnhau a thrydedd linell yn ei groesi hanner ffordd i fyny; ychydig o "
    "gytiau cerrig pendant, ond rhai cylchoedd ar lethr dwyreiniol y grib; yr unig gwt pendant a archwiliwyd (Safle D) ar y grib "
    "ar 740 troedfedd; cloddiwyd y porth gogledd-orllewinol yn llawnach yn nhywydd mwynach 1955; ailarchwiliwyd safle tarian "
    "1872; dyfynnir Hemp, a osodai’r darian yng nghyfnod La Tène II, tua’r ail ganrif CC yn ôl dyddio’r cyfandir, ond yn "
    "ddiweddarach efallai mewn man mor bell o’r cyfandir â Moel Hiraddug.",
    url=_WJ + "Hiraddug+quarry+excavation")

CITES["mhd-council"] = src(
    "Flints. Hist. Soc., Report of the Council, 1965", "Cymd. Hanes Sir y Fflint, Adroddiad y Cyngor, 1965", "Report of the Council",
    "Flintshire Historical Society Publications 22 (1965-6); Welsh Journals, National Library of Wales",
    "Cyhoeddiadau Cymdeithas Hanes Sir y Fflint 22 (1965-6); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "The Society's yearly report on the rescue digging at Moel Hiraddug ahead of the quarry, naming the help of boys from Rydal School.",
    "Adroddiad blynyddol y Gymdeithas ar y cloddio achub ar Foel Hiraddug o flaen y chwarel, yn enwi help bechgyn o Ysgol Rydal.",
    url="https://journals.library.wales/view/1256711/1259571/12",
)

CITES["mhd-brassil"] = src(
    "Brassil et al., Flints. Hist. Soc. 1982", "Brassil ac eraill, Cymd. Hanes Sir y Fflint 1982", "Rescue excavations at Moel Hiraddug between 1960 and 1980",
    "K. S. Brassil, G. C. Guilbert, R. G. Livens, W. H. Stead and M. Bevan-Evans, Flintshire Historical Society Journal 30 (1981-2), 13-88; Welsh Journals, National Library of Wales",
    "K. S. Brassil, G. C. Guilbert, R. G. Livens, W. H. Stead ac M. Bevan-Evans, Cylchgrawn Cymdeithas Hanes Sir y Fflint 30 (1981-2), 13-88; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Further rescue work followed the southerly advance of the quarry face: M. Bevan-Evans, Flintshire County Archivist, dug "
    "intermittently from 1960 to 1967, with W. H. Stead of Dyserth from 1960 to 1964, and R. G. Livens in 1961; the "
    "Flintshire Historical Society provided most of the voluntary help in the 1960s; the 'East Grid' behind the inner "
    "rampart south of the 1872 road; in 1962 'over fifty house-floors were planned'; recessed platforms mainly on the eastern "
    "flank of the ridge; grass marks of four-post buildings recognised by Dr J. L. Davies in 1971 and excavated in 1971-2, "
    "'the identification of four-posters without excavation is extremely rare, and is perhaps the most remarkable feature of "
    "Moel Hiraddug'; Davies stripped the Main Inner Gateway over four summer seasons; in 1979-80 Brassil and Guilbert dug the "
    "middle and outer ramparts, ditches and counterscarp bank, the sole surviving part of the northern third, when a "
    "revised scheme of quarrying was proposed; artefacts and radiocarbon dates affirm an early Iron Age phase, in contrast "
    "with the 1872 hoard of bronze shield fittings and a square bronze plate; a bronze La Tène I brooch; unwrought pieces of "
    "bronze perhaps evidence of metalworking; few objects closely matched at Dinorben; no evidence of occupation after the "
    "Roman Conquest, 'worthy of remark in view of the frequency with which Romano-British occupation is attested by "
    "excavation on the sites of hillforts in north Wales'.",
    "Dilynodd rhagor o waith achub ymlediad wyneb y chwarel tua’r de: cloddiodd M. Bevan-Evans, Archifydd Sir y Fflint, o bryd i’w "
    "gilydd o 1960 i 1967, gyda W. H. Stead o Ddyserth o 1960 i 1964, ac R. G. Livens yn 1961; rhoddodd Cymdeithas Hanes Sir y "
    "Fflint y rhan fwyaf o’r help gwirfoddol yn y 1960au; y ‘Grid Dwyreiniol’ y tu ôl i’r rhagfur mewnol i’r de o ffordd 1872; yn "
    "1962 cynlluniwyd dros hanner cant o loriau tai; llwyfannau wedi’u torri yn bennaf ar ochr ddwyreiniol y grib; olion "
    "adeiladau pedwar-postyn yn y glaswellt a adnabuwyd gan Dr J. L. Davies yn 1971 ac a gloddiwyd yn 1971-2, peth prin iawn, a "
    "nodwedd fwyaf nodedig Moel Hiraddug efallai; dadorchuddiodd Davies y Prif Borth Mewnol dros bedwar haf; yn 1979-80 cloddiodd "
    "Brassil a Guilbert y rhagfuriau canol ac allanol, y ffosydd a’r gwrthglawdd, yr unig ran o’r traean gogleddol a oroesai, pan "
    "gynigiwyd cynllun chwarela newydd; mae arteffactau a dyddiadau radiocarbon yn cadarnhau cyfnod Oes yr Haearn gynnar, yn "
    "wahanol i gelc 1872; tlws efydd La Tène I; darnau o efydd heb eu gweithio’n arwydd o waith metel efallai; dim tystiolaeth "
    "o fyw yno ar ôl y Goresgyniad Rhufeinig, peth hynod o gofio mor aml y ceir byw Rhufeinig-Brydeinig mewn bryngaerau yn y "
    "gogledd.",
    url=_WJ + "Hiraddug+Davies+excavation+1960s+ridge")

CITES["mhd-guilbert"] = src(
    "Guilbert, Internet Archaeology 48", "Guilbert, Internet Archaeology 48", "Historical Excavation and Survey of Hillforts in Wales: some critical issues",
    "Graeme Guilbert, Internet Archaeology 48 (2018), section 2.5 and Box 2",
    "Graeme Guilbert, Internet Archaeology 48 (2018), adran 2.5 a Blwch 2",
    "The North-West Gateway at Moel Hiraddug exposed by Houlder in 1954-5 fully enough to show only two postholes; the Main "
    "Inner Gateway later excavated by J. L. Davies; the similarity of its sequence, a plain stone-lined gate passage "
    "eventually supplanted by one with a pair of guard chambers behind the gate, to the entrance excavated by Gardner at "
    "Dinorben, barely six miles east of Dinorben across the Vale of Clwyd.",
    "Dadorchuddiwyd Porth Gogledd-orllewinol Moel Hiraddug gan Houlder yn 1954-5 yn ddigon llawn i ddangos dau dwll postyn yn "
    "unig; cloddiwyd y Prif Borth Mewnol wedyn gan J. L. Davies; tebygrwydd ei ddilyniant, tramwyfa borth syml â cherrig yn ei "
    "leinio a ddisodlwyd gan un â phâr o gelloedd gwarchod y tu ôl i’r porth, i’r fynedfa a gloddiodd Gardner yn Ninorben, prin "
    "chwe milltir i’r dwyrain dros Ddyffryn Clwyd.",
    url="https://doi.org/10.11141/ia.48.3")

CITES["mhd-clwyds"] = src(
    "Forde-Johnston, Arch. Camb. 1965", "Forde-Johnston, Arch. Camb. 1965", "The hill-forts of the Clwyds",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78 (Moel Hiraddug, 172-8); Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78 (Moel Hiraddug, 172-8); Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Of the Clwydian forts, 'chronological evidence based on excavation is thus confined to Moel Hiraddug and even there it "
    "is far from complete'; Houlder's rescue excavations of 1954 and 1955; later excavations under Bevan-Evans still in progress.",
    "O gaerau Bryniau Clwyd, mae tystiolaeth amseru ar sail cloddio wedi’i chyfyngu i Foel Hiraddug, a hyd yn oed yno mae ymhell "
    "o fod yn gyflawn; cloddio achub Houlder yn 1954 a 1955; cloddio diweddarach dan Bevan-Evans yn dal ar droed.",
    url=_WJ + "Hiraddug+quarry+excavation")

CITES["mhd-domesday"] = src(
    "Flintshire in Domesday Book", "Sir y Fflint yn Llyfr Domesday", "Flintshire in Domesday Book",
    "Flintshire Historical Society Publications vol. 11; Welsh Journals, National Library of Wales",
    "Cyhoeddiadau Cymdeithas Hanes Sir y Fflint cyf. 11; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "'In Raduch et Peugdeslion est terra i carucae. Ibi est in dominio cum iii uillanis. Valet x solidos': in RADUCH "
    "['Hiraddug'] and Pengdeslion there is land for one plough, in demesne, with three villeins, worth ten shillings.",
    "Yn RADUCH [Hiraddug] a Phengdeslion mae tir i un aradr, yn y demên, gyda thri thaeog, gwerth deg swllt.",
    url=_WJ + "Hiraddug+Raduch+Domesday")

CITES["mhd-pennant"] = src(
    "Pennant, Tours in Wales II", "Pennant, Tours in Wales II", "Tours in Wales, vol. II: Moel Hiraddug; Tremeirchion",
    "Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778-83), vol. II, pp. 61, 114-15 and the Tremeirchion section; Internet Archive",
    "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778-83), cyf. II, tt. 61, 114-15 ac adran Tremeirchion; Internet Archive",
    "'Moel Hiraddug, a British post, on a very steep and rocky hill, with an immense agger of loose stones on the accessible "
    "part', south of Dyserth castle and the next to it in the chain; on the east side and at a place called Marian 'long deep "
    "trenches, out of which minerals have been dug', the ore, by its fragments and colour, iron; on the summit, in the parish "
    "of Cwm, a great bed of beautiful red spar; the first of the chain of posts, about two or three miles from the sea; at "
    "Tremeirchion the image in priestly vestments of 'Dafydd Ddu, or the black, of Hiraddug', inscribed Hic jacet David ap "
    "Roderic ap Madog, vicar of the place, dignitary of St Asaph, 'prophet and poet', who 'had a great concern in regulating "
    "our prosody', flourishing in 1340.",
    "Moel Hiraddug, amddiffynfa Frythonig ar fryn serth a chreigiog iawn, â rhagfur aruthrol o gerrig rhydd ar y rhan y gellir ei "
    "dringo, i’r de o gastell Dyserth a’r nesaf ato yn y gadwyn; ar yr ochr ddwyreiniol ac mewn man a elwir Marian ffosydd hir "
    "dwfn y cloddiwyd mwynau ohonynt, haearn yn ôl lliw’r rwbel; ar y copa, ym mhlwyf Cwm, gwely mawr o spar coch hardd; y "
    "cyntaf yn y gadwyn o amddiffynfeydd, tua dwy neu dair milltir o’r môr; yn Nhremeirchion delw mewn gwisg offeiriad o ‘Ddafydd "
    "Ddu o Hiraddug’, â’r arysgrif Hic jacet David ap Roderic ap Madog, ficer y lle, urddolyn Llanelwy, proffwyd a bardd, a fu â "
    "rhan fawr yn rheoleiddio ein cerdd dafod, yn ei flodau yn 1340.",
    url="https://archive.org/details/toursinwales02penn")

CITES["mhd-lewis"] = src(
    "Lewis, Topographical Dictionary 1834", "Lewis, Topographical Dictionary 1834", "A Topographical Dictionary of Wales, vol. I: Cwm",
    "Samuel Lewis (London: S. Lewis and Co., 1834); Internet Archive",
    "Samuel Lewis (Llundain: S. Lewis and Co., 1834); Internet Archive",
    "'According to tradition, the renowned Welsh prophet and bard, Davydd Ddu of Hiraddug, so called from a mountain of that "
    "name above the church, was buried under one of the walls of the church, in fulfilment of his own prediction, that he "
    "should neither be buried in or out of it.'",
    "Yn ôl traddodiad, claddwyd y proffwyd a’r bardd enwog Dafydd Ddu o Hiraddug, a elwid felly ar ôl mynydd o’r enw hwnnw "
    "uwchben yr eglwys, dan un o furiau’r eglwys, i gyflawni ei broffwydoliaeth ei hun na châi ei gladdu na thu mewn na thu allan iddi.",
    url="https://archive.org/details/topographicaldic11lewi")

CITES["mhd-wcd"] = src(
    "Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary", "A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000",
    "Peter C. Bartrum (Aberystwyth: National Library of Wales, 1993), s.v. Custennin Ddu ap Iago, Caradog ap Meirion and Caradog Freichfras; Internet Archive",
    "Peter C. Bartrum (Aberystwyth: Llyfrgell Genedlaethol Cymru, 1993), d.g. Custennin Ddu ap Iago, Caradog ap Meirion a Charadog Freichfras; Internet Archive",
    "Custennin Ddu ap Iago (d. 980): Brut y Tywysogion says he fell at the battle called Gwaith Hirbarwch or Hirbarth; the "
    "genealogical tract ABT 7e calls him Custennin Ddu ap Iago ab Idwal Foel 'and says that he was slain at Gwaith Hiraddug'. "
    "Buchedd Collen says that a Caradog Freichfras broke his arm at the battle of Hiraddug, so that it grew larger than the "
    "other; Bartrum thinks this Caradog may be Caradog ap Meirion, king of Gwynedd; 'Moel Hiraddug is about 2 1/2 miles from Rhuddlan'.",
    "Custennin Ddu ap Iago (bu farw 980): dywed Brut y Tywysogion iddo syrthio yn y frwydr a elwir Gwaith Hirbarwch neu Hirbarth; "
    "mae’r traethawd achau ABT 7e yn ei alw’n Custennin Ddu ap Iago ab Idwal Foel ac yn dweud iddo gael ei ladd yng Ngwaith "
    "Hiraddug. Dywed Buchedd Collen i Garadog Freichfras dorri ei fraich ym mrwydr Hiraddug, nes iddi dyfu’n fwy na’r llall; "
    "tybia Bartrum mai Caradog ap Meirion, brenin Gwynedd, yw’r Caradog hwn efallai; mae Moel Hiraddug tua 2½ milltir o Ruddlan.",
    url="https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

LONG["moel-hiraddug"] = dict(
    en=[
        "Moel Hiraddug is the rocky limestone hill at the northern end of the Clwydian Range, above Dyserth and the coastal "
        "plain, and on its summit stood ‘a titanic stone walled fortress’ of the Britons.[[cite:mhd-coflein,mhd-atlas]] In "
        "1872, when the iron miners cut a road into the fort, they found the bronze fittings of a war shield and a square "
        "plate bearing a three-armed whirl, some of the finest metalwork of the Iron Age in Wales.[[cite:mhd-hemp,mhd-museum]] "
        "Eighty years later the limestone quarry began to eat into the hill, and for a quarter of a century archaeologists "
        "dug ahead of it to save what they could.[[cite:mhd-houlder,mhd-brassil]] About a third of the fort has gone, but "
        "what was learned there is still the backbone of what is known of the forts of the range.[[cite:mhd-atlas,mhd-clwyds]] "
        "This page tells its story.",
        "|| Where | Moel Hiraddug, above Dyserth and Cwm, at the northern end of the Clwydian Range[[cite:mhd-atlas,mhd-pennant]]",
        "|| Height | About 870 feet (265 metres)[[cite:mhd-atlas]]",
        "|| Size | About 490 by 220 yards; about 30 acres within the outer walls[[cite:mhd-coflein]]",
        "|| Walls | Stone rubble between faces of stone blocks, 13 to 20 feet wide; up to three lines on the east[[cite:mhd-coflein]]",
        "|| Famous find | Bronze shield fittings and a plaque with a three-armed whirl, found in 1872[[cite:mhd-hemp,mhd-museum]]",
        "|| Digs | 1954-55, 1960-67, 1971-72 and later, 1979-80, ahead of the quarry[[cite:mhd-houlder,mhd-brassil]]",
        "## The Last Fort of the Chain",
        "The Clwydian Range ends in the north at Moel Hiraddug, two or three miles from the sea.[[cite:mhd-pennant]] Stone-walled "
        "forts crown several summits along the eastern side of the Vale of Clwyd, and W. J. Hemp, who wrote the first full "
        "study of the hill in 1928, noted that ‘the most northerly of the series is that on Moel Hiraddug’.[[cite:mhd-hemp]] "
        "Pennant counted it the first post of the chain that defended the country.[[cite:mhd-pennant]] It stands alone on an "
        "outcrop of Carboniferous Limestone, above the plain of the coast and the sea, with Dyserth at its foot.[[cite:mhd-atlas]] ",
        "The name is old. Hiraddug appears as Raduch in Domesday Book and as Yraduck in a charter to the abbey of St Werburgh "
        "at Chester dated 1093.[[cite:mhd-hemp]] Domesday records that ‘in Raduch and Pengdeslion there is land for one plough’, "
        "kept in demesne with three villeins, worth ten shillings.[[cite:mhd-domesday]] The hill falls steeply to the west and "
        "on that side needed little defence.[[cite:mhd-hemp]]",
        "## A Titanic Fortress of Stone",
        "Thomas Pennant saw ‘a British post, on a very steep and rocky hill, with an immense agger of loose stones on the "
        "accessible part’.[[cite:mhd-pennant]] The Royal Commission describes the fort in the same spirit: the denuded and "
        "tumbled ruins of stone walls 13 to 20 feet wide, built of rubble packed between faces of stone blocks.[[cite:mhd-coflein]] "
        "On the precipitous west a single wall was enough. On the east, where the slopes are gentler and broken, there are up "
        "to three walls, with ditches and a bank beyond the outermost ditch.[[cite:mhd-coflein]]",
        "Before the quarry, the fort ran about 490 yards from north to south and 220 yards across, and covered about 30 "
        "acres.[[cite:mhd-coflein]] It is really two enclosures. The inner or main enclosure, about 18 acres, is only 65 to 100 "
        "yards wide at the south end, where it holds the summit ridge, but it widened to about 190 yards on the falling ground "
        "to the north. Further south the inner wall turns in, leaving an outer enclosure about 80 yards across between it and "
        "the outer wall.[[cite:mhd-coflein]] The Royal Commission suggests that the outer circuit was the first fort, of about "
        "26 acres, and that the inner enclosure was added later.[[cite:mhd-coflein]]",
        "Christopher Houlder, who dug there in 1954 and 1955, saw signs of at least two periods of building, each with its "
        "own answer to the problem of defence. At the steep south end of the hill both the top and the bottom were "
        "fortified, and a third line crossed the slope half-way up.[[cite:mhd-houlder]] There are several gates: one from the "
        "outer enclosure into the main one, two in the short south side guarded by complex outworks, and others on the north "
        "and east.[[cite:mhd-coflein]] The Atlas of Hillforts counts four possible entrances, complex, with guard chambers.[[cite:mhd-atlas]]",
        "## Iron Ore and Red Spar",
        "Men were digging into the hill long before the quarry. Pennant saw on the east side, and at a place called Marian, "
        "‘long deep trenches, out of which minerals have been dug’, and judged from the fragments and the colour of the "
        "rubbish that the ore was iron. On the summit he found ‘a great bed of beautiful red spar’, tinged, he thought, by the "
        "ore.[[cite:mhd-pennant]] Hemp wrote that mining had gone on on the hill for many years.[[cite:mhd-hemp]] There was a "
        "nickel and cobalt mine on the summit itself.[[cite:mhd-hemp,mhd-coflein]]",
        "## The Road of 1872",
        "In 1872 a new road was made into the interior of the fort ‘to enable carts to carry away the iron ore’.[[cite:mhd-hemp]] "
        "It was driven through the innermost and main line of the defences by a breach.[[cite:mhd-hemp]] The account in the "
        "Montgomeryshire Collections records that a group of metal objects was found in the course of making this road, and a "
        "memoir of the Geological Survey placed the spot ‘30 yards east of the Nickel and Cobalt mine’.[[cite:mhd-hemp]]",
        "The objects lay under rubble that had fallen from the outer face of the innermost rampart.[[cite:mhd-museum]] There "
        "were iron swords, which are now lost, plates of bronze, and the bronze fittings of a shield.[[cite:mhd-museum,mhd-atlas]] "
        "The originals of what survives are kept in the Powysland Museum at Welshpool, and in 1932 casts of them in copper, made "
        "by electrotype, were given to the National Museum of Wales.[[cite:mhd-atlas,mhd-museum]]",
        "## The Shield and the Plaque",
        "The shield was of the long La Tène kind carried by the warriors of Iron Age Britain. Its wooden board, now gone, had a "
        "spindle-shaped boss at the centre, and over the boss lay a thin bronze cover about eighteen inches long, with a raised "
        "round boss in the middle and three raised lines spreading out on each side.[[cite:mhd-museum]] On either side of the "
        "boss cover was a curved plate in the shape of a pelta, about twenty inches long, fixed to the board by many rivets "
        "round its edge.[[cite:mhd-museum]]",
        "The finest piece is a square plate, about six inches each way, with traces of tinning that once made it shine like "
        "silver. Within its moulded border is a round panel holding an embossed triskele, the three-armed whirl of the La "
        "Tène artists.[[cite:mhd-museum]] Holes at the centre and corners show where it was fixed. With it came a small "
        "three-cornered plate with hollow sides, about four inches long.[[cite:mhd-museum,mhd-hemp]]",
        "In 1928 Hemp published the whole find in Archaeologia Cambrensis, with a drawing of the shield as it may have looked, "
        "and set it beside the great shields from the river Witham, from Grimthorpe in Yorkshire and from the Thames at "
        "Battersea.[[cite:mhd-hemp]] He placed it ‘within the period of La Tène II, say the second century B.C. on continental "
        "dating, but possibly later in a spot so remote from the continent as Moel Hiraddug’.[[cite:mhd-houlder]] The Royal "
        "Commission now dates the metalwork to the first century BC or AD.[[cite:mhd-coflein]] Either way, it is the work of "
        "skilled bronze-smiths of the Britons, and it puts Moel Hiraddug among the great finds of La Tène art in Wales.",
        "Whether the shield was a warrior’s, an offering, or metal laid by for re-use, the finders of 1872 left no record of "
        "how it lay. Houlder dug at the spot in 1954, clearing the debris back to the extent of the 1872 cutting, in the hope "
        "of finding more of the metal; he found none, but the layers let him read something of how the hoard had come to be "
        "there.[[cite:mhd-houlder]] The Royal Commission judges that, whatever its purpose, it shows the fort ‘remained a "
        "significant feature in the landscape’ late in the Iron Age.[[cite:mhd-coflein]]",
        "## The Quarry Comes",
        "In the 1950s the limestone quarries of Dyserth reached the hill. The northern part of the fort was set aside for "
        "quarrying, ‘threatening about one third of the area within the defences’, and the Ministry of Works sent Christopher "
        "Houlder to dig ahead of it, from 25 July to 21 August 1954 and from 6 to 18 June 1955, with eight labourers.[[cite:mhd-houlder]] "
        "He cut through the ramparts, examined the shield site, and in the milder weather of 1955 uncovered the north-west "
        "gateway.[[cite:mhd-houlder]] He found few stone huts, but there were hut circles on the eastern slope of the ridge, and "
        "he dug the one certain hut on the crest, at about 740 feet.[[cite:mhd-houlder]]",
        "The quarry face kept moving south. From 1960 to 1967 Michael Bevan-Evans, the Flintshire County Archivist, dug when "
        "he could, working with W. H. Stead of Dyserth from 1960 to 1964, while R. G. Livens dug a hut in 1961.[[cite:mhd-brassil]] "
        "Most of the help in those years came from volunteers of the Flintshire Historical Society.[[cite:mhd-brassil]] In 1962 "
        "alone over fifty house floors were planned.[[cite:mhd-brassil]] In 1965 the diggers struggled to keep up with the "
        "advance of the quarry, and boys from Rydal School came to help.[[cite:mhd-council]]",
        "In 1971 Dr J. L. Davies noticed marks in the grass that showed the plans of buildings standing on four posts, and dug "
        "them in 1971 and 1972. The excavators called this perhaps the most remarkable feature of Moel Hiraddug, for such "
        "buildings are very rarely seen without digging.[[cite:mhd-brassil]] Davies also stripped the Main Inner Gateway over "
        "four summers.[[cite:mhd-brassil]] The last rescue came in 1979 and 1980, when a new scheme of quarrying threatened the "
        "only surviving part of the northern third, and K. S. Brassil and G. C. Guilbert dug the middle and outer ramparts, "
        "their ditches and the outer bank.[[cite:mhd-brassil]] The report on all of this work was published by the Flintshire "
        "Historical Society in 1982.[[cite:mhd-brassil]]",
        "## Houses, Gates and Grass Marks",
        "Inside the walls there were once at least fifty roundhouses.[[cite:mhd-coflein]] Many stood on level platforms cut "
        "into the eastern side of the ridge, in both enclosures.[[cite:mhd-brassil]] Others were built on four posts, set out "
        "in groups, and the Atlas of Hillforts notes that the different kinds of building may have stood in different parts "
        "of the fort, as at Moel y Gaer, Rhosesmor.[[cite:mhd-atlas]]",
        "The gates were rebuilt more than once. Davies found that the Main Inner Gateway began as a plain passage lined with "
        "stone, and was later replaced by one with a pair of guard chambers behind the gate.[[cite:mhd-guilbert]] Graeme "
        "Guilbert pointed out that Willoughby Gardner found the same sequence at the gate of Dinorben, about six miles to the "
        "west across the Vale of Clwyd, and in 1979 he wrote a study of the guard-chamber gates of the two forts together.[[cite:mhd-guilbert]] ",
        "## How Old Is the Fort",
        "For many years Moel Hiraddug was the only fort on the range dated by excavation. Forde-Johnston wrote in 1965 that "
        "‘chronological evidence based on excavation is thus confined to Moel Hiraddug and even there it is far from "
        "complete’.[[cite:mhd-clwyds]] The rescue digs supplied more. A bronze brooch of the early La Tène style, and "
        "radiocarbon dates, show a phase early in the Iron Age.[[cite:mhd-brassil]] The few finds point to people living there "
        "in the fourth century BC, and the radiocarbon dates suggest the fortress was built at least a century before, in the "
        "sixth or fifth century BC.[[cite:mhd-coflein,mhd-atlas]]",
        "The finds of the digs were modest but telling: the bronze brooch, an openwork iron disc from a horse’s harness, "
        "pieces of bronze that may be the waste of metalworking on the hill, a quernstone, and objects of antler, bone, stone, "
        "flint and chert.[[cite:mhd-brassil,mhd-atlas]] Few of them match the finds from Dinorben across the Vale, which "
        "suggests that the two forts were used in different ways, or at different times.[[cite:mhd-brassil]] The excavators "
        "also remarked that they found no sign of people living in the fort after the Roman conquest, although so many hillforts "
        "of north Wales were lived in during Roman times.[[cite:mhd-brassil]]",
        "## Hiraddug in the Memory of Wales",
        "The name of the hill lived on in the history of Wales. In 980 Custennin Ddu, son of Iago ab Idwal Foel, fought "
        "for Gwynedd with Godfrey son of Harold and his Norsemen at his side. Brut y Tywysogion says he fell "
        "in the battle called Hirbarth, but a Welsh genealogical tract says that he was slain at Gwaith Hiraddug, the battle "
        "of Hiraddug.[[cite:mhd-wcd]] The Life of St Collen tells that Caradog Freichfras broke his arm at the battle of "
        "Hiraddug, so that it grew thicker than the other.[[cite:mhd-wcd]] Bartrum notes that Moel Hiraddug is about two and a "
        "half miles from Rhuddlan.[[cite:mhd-wcd]]",
        "In the fourteenth century the hill gave its name to a poet. Dafydd Ddu of Hiraddug, vicar of Tremeirchion and a "
        "dignitary of St Asaph, was remembered as a prophet and poet who ‘had a great concern in regulating our prosody’, the "
        "rules of Welsh strict-metre verse; he flourished about 1340.[[cite:mhd-pennant]] His tomb in Tremeirchion church shows "
        "him in priestly robes, with the words Hic jacet David ap Roderic ap Madog.[[cite:mhd-pennant]] Another tradition, kept "
        "at Cwm below the hill, says that he foretold he would be buried neither inside the church nor out of it, and so was "
        "laid under one of its walls.[[cite:mhd-lewis]] Samuel Lewis wrote that he was called ‘of Hiraddug’ from the mountain "
        "above Cwm church.[[cite:mhd-lewis]]",
        "## What Remains",
        "The northern third of the fort, and the northern part of the hill itself, are gone into the quarry.[[cite:mhd-coflein,mhd-atlas]] "
        "The southern part still stands, its tumbled walls lying across the summit ridge above Dyserth and Cwm, in rough grass "
        "and bare rock.[[cite:mhd-atlas]] A stream runs about a third of a mile outside the fort.[[cite:mhd-atlas]] From the "
        "ramparts the view runs west over the mouth of the Vale of Clwyd to Rhuddlan and Dinorben, and north to the sea.[[cite:mhd-wcd,mhd-guilbert]]",
        "## The Fort at the End of the Range",
        "Moel Hiraddug was a great stone fortress of the Britons, built by the sixth or fifth century BC and lived in during "
        "the fourth, with walls up to twenty feet thick, fifty houses and more, gates rebuilt with guard rooms, and a "
        "metalworker’s skill on the hill.[[cite:mhd-coflein,mhd-atlas,mhd-brassil]] Late in the Iron Age a shield and plaques of "
        "bronze, worked with the triskele, lay under its innermost wall, to be found by the iron miners of 1872.[[cite:mhd-hemp,mhd-museum]] "
        "Its name passed into Domesday Book, into the memory of a battle of 980, and into the name of the poet Dafydd Ddu.[[cite:mhd-domesday,mhd-wcd,mhd-pennant]] "
        "The quarry has taken much of it, but the patient work of the rescue diggers of 1954 to 1980 means that the fort at "
        "the end of the Clwydian Range is better known than almost any other on the hills, and its shield is still one of "
        "the treasures of Wales.[[cite:mhd-houlder,mhd-brassil,mhd-clwyds]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-pen-y-corddyn.html | Pen y Corddyn",
        "-> place-dinorben.html | Dinorben",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor",
        "-> place-dyserth-castle.html | Dyserth Castle",
        "-> place-rhuddlan.html | Rhuddlan Castle",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Moel Hiraddug yw’r bryn calchfaen creigiog ym mhen gogleddol Bryniau Clwyd, uwchben Dyserth a gwastadedd yr arfordir, ac "
        "ar ei gopa safai ‘caer anferth â muriau cerrig’ y Brythoniaid.[[cite:mhd-coflein,mhd-atlas]] Yn 1872, pan dorrodd y "
        "mwynwyr haearn ffordd i mewn i’r gaer, cawsant addurniadau efydd tarian ryfel a phlât sgwâr yn dwyn chwyrlïad tair "
        "braich, peth o waith metel gorau Oes yr Haearn yng Nghymru.[[cite:mhd-hemp,mhd-museum]] Bedwar ugain mlynedd wedyn "
        "dechreuodd y chwarel galchfaen fwyta i’r bryn, ac am chwarter canrif bu archaeolegwyr yn cloddio o’i blaen i achub yr hyn "
        "a allent.[[cite:mhd-houlder,mhd-brassil]] Mae tua thraean o’r gaer wedi mynd, ond yr hyn a ddysgwyd yno yw asgwrn cefn yr "
        "hyn a wyddys am gaerau’r bryniau o hyd.[[cite:mhd-atlas,mhd-clwyds]] Mae’r dudalen hon yn adrodd ei hanes.",
        "|| Ble | Moel Hiraddug, uwchben Dyserth a Chwm, ym mhen gogleddol Bryniau Clwyd[[cite:mhd-atlas,mhd-pennant]]",
        "|| Uchder | Tua 870 troedfedd (265 metr)[[cite:mhd-atlas]]",
        "|| Maint | Tua 490 wrth 220 llath; tua 30 erw o fewn y muriau allanol[[cite:mhd-coflein]]",
        "|| Muriau | Rwbel cerrig rhwng wynebau o flociau cerrig, 13 i 20 troedfedd o led; hyd at dair llinell ar y dwyrain[[cite:mhd-coflein]]",
        "|| Darganfyddiad enwog | Addurniadau efydd tarian a phlac â chwyrlïad tair braich, a gafwyd yn 1872[[cite:mhd-hemp,mhd-museum]]",
        "|| Cloddio | 1954-55, 1960-67, 1971-72 ac wedyn, 1979-80, o flaen y chwarel[[cite:mhd-houlder,mhd-brassil]]",
        "## Caer Olaf y Gadwyn",
        "Daw Bryniau Clwyd i ben yn y gogledd ym Moel Hiraddug, ddwy neu dair milltir o’r môr.[[cite:mhd-pennant]] Mae caerau â "
        "muriau cerrig yn coroni sawl copa ar hyd ochr ddwyreiniol Dyffryn Clwyd, a nododd W. J. Hemp, a ysgrifennodd yr astudiaeth "
        "lawn gyntaf o’r bryn yn 1928, mai ‘y fwyaf gogleddol o’r gyfres yw honno ar Foel Hiraddug’.[[cite:mhd-hemp]] Cyfrifai Pennant "
        "hi’n amddiffynfa gyntaf y gadwyn a warchodai’r wlad.[[cite:mhd-pennant]] Saif ar ei phen ei hun ar frigiad o Galchfaen "
        "Carbonifferaidd, uwchben gwastadedd yr arfordir a’r môr, a Dyserth wrth ei throed.[[cite:mhd-atlas]]",
        "Mae’r enw’n hen. Ymddengys Hiraddug fel Raduch yn Llyfr Domesday ac fel Yraduck mewn siarter i abaty Sant Werburgh yng "
        "Nghaer dyddiedig 1093.[[cite:mhd-hemp]] Cofnoda Domesday fod ‘yn Raduch a Phengdeslion dir i un aradr’, yn y demên gyda "
        "thri thaeog, gwerth deg swllt.[[cite:mhd-domesday]] Mae’r bryn yn disgyn yn serth i’r gorllewin ac nid oedd angen fawr o "
        "amddiffyn ar yr ochr honno.[[cite:mhd-hemp]]",
        "## Caer Anferth o Gerrig",
        "Gwelodd Thomas Pennant ‘amddiffynfa Frythonig, ar fryn serth a chreigiog iawn, â rhagfur aruthrol o gerrig rhydd ar y rhan "
        "y gellir ei dringo’.[[cite:mhd-pennant]] Mae’r Comisiwn Brenhinol yn disgrifio’r gaer yn yr un ysbryd: adfeilion muriau "
        "cerrig wedi’u herydu a’u chwalu, 13 i 20 troedfedd o led, o rwbel wedi’i bacio rhwng wynebau o flociau cerrig.[[cite:mhd-coflein]] "
        "Ar y gorllewin serth roedd un mur yn ddigon. Ar y dwyrain, lle mae’r llethrau’n fwynach ac yn doredig, mae hyd at dri mur, "
        "â ffosydd a chlawdd y tu hwnt i’r ffos bellaf.[[cite:mhd-coflein]]",
        "Cyn y chwarel, rhedai’r gaer tua 490 llath o’r gogledd i’r de a 220 llath ar draws, gan orchuddio tua 30 erw.[[cite:mhd-coflein]] "
        "Dau amgaead ydyw mewn gwirionedd. Mae’r amgaead mewnol neu’r prif amgaead, tua 18 erw, yn ddim ond 65 i 100 llath o led yn "
        "y pen deheuol, lle mae’n dal crib y copa, ond lledai i tua 190 llath ar y tir sy’n disgyn i’r gogledd. Ymhellach i’r de mae’r "
        "mur mewnol yn troi i mewn, gan adael amgaead allanol tua 80 llath ar draws rhyngddo a’r mur allanol.[[cite:mhd-coflein]] Mae’r "
        "Comisiwn Brenhinol yn awgrymu mai’r cylch allanol oedd y gaer gyntaf, o tua 26 erw, ac mai’n ddiweddarach yr ychwanegwyd yr "
        "amgaead mewnol.[[cite:mhd-coflein]]",
        "Gwelodd Christopher Houlder, a gloddiodd yno yn 1954 a 1955, arwyddion o ddau gyfnod adeiladu o leiaf, a phob un â’i ateb "
        "ei hun i broblem amddiffyn. Ym mhen deheuol serth y bryn cadarnhawyd y pen a’r gwaelod, a chroesai trydedd linell y llethr "
        "hanner ffordd i fyny.[[cite:mhd-houlder]] Mae sawl porth: un o’r amgaead allanol i’r prif un, dau yn yr ochr ddeheuol fer "
        "wedi’u gwarchod gan wrthgloddiau cymhleth, ac eraill ar y gogledd a’r dwyrain.[[cite:mhd-coflein]] Mae Atlas y Bryngaerau’n "
        "cyfrif pedair mynedfa bosibl, cymhleth, â chelloedd gwarchod.[[cite:mhd-atlas]]",
        "## Mwyn Haearn a Spar Coch",
        "Roedd dynion yn cloddio i’r bryn ymhell cyn y chwarel. Gwelodd Pennant ar yr ochr ddwyreiniol, ac mewn man a elwir Marian, "
        "‘ffosydd hir dwfn, y cloddiwyd mwynau ohonynt’, a barnodd o’r darnau a lliw’r rwbel mai haearn oedd y mwyn. Ar y copa cafodd "
        "‘wely mawr o spar coch hardd’, wedi’i liwio, tybiai, gan y mwyn.[[cite:mhd-pennant]] Ysgrifennodd Hemp fod mwyngloddio wedi "
        "bod ar y bryn ers blynyddoedd lawer.[[cite:mhd-hemp]] Roedd mwynglawdd nicel a chobalt ar y copa ei hun.[[cite:mhd-hemp,mhd-coflein]]",
        "## Ffordd 1872",
        "Yn 1872 gwnaed ffordd newydd i mewn i’r gaer ‘i alluogi troliau i gludo’r mwyn haearn ymaith’.[[cite:mhd-hemp]] Fe’i "
        "gyrrwyd drwy linell fewnol a phennaf yr amddiffynfeydd drwy fwlch.[[cite:mhd-hemp]] Cofnoda’r hanes yn y Montgomeryshire "
        "Collections i gasgliad o wrthrychau metel gael ei ddarganfod wrth wneud y ffordd hon, a gosododd cofiant yr Arolwg Daearegol "
        "y fan ‘30 llath i’r dwyrain o’r mwynglawdd Nicel a Chobalt’.[[cite:mhd-hemp]]",
        "Gorweddai’r gwrthrychau dan rwbel a syrthiodd o wyneb allanol y rhagfur mewnol.[[cite:mhd-museum]] Roedd cleddyfau haearn, "
        "sydd ar goll bellach, platiau efydd, ac addurniadau efydd tarian.[[cite:mhd-museum,mhd-atlas]] Cedwir gwreiddiol yr hyn sydd "
        "wedi goroesi yn Amgueddfa Powysland yn y Trallwng, ac yn 1932 rhoddwyd copïau ohonynt mewn copr, wedi’u gwneud drwy "
        "electroteip, i Amgueddfa Genedlaethol Cymru.[[cite:mhd-atlas,mhd-museum]]",
        "## Y Darian a’r Plac",
        "Roedd y darian o’r math La Tène hir a gariai rhyfelwyr Prydain yn Oes yr Haearn. Roedd gan ei bwrdd pren, sydd wedi mynd, "
        "both siâp gwerthyd yn y canol, a thros y both gorweddai gorchudd efydd tenau tua deunaw modfedd o hyd, â both crwn uchel yn y "
        "canol a thair llinell uchel yn ymledu bob ochr.[[cite:mhd-museum]] Bob ochr i orchudd y both roedd plât crwm ar ffurf pelta, "
        "tua ugain modfedd o hyd, wedi’i osod ar y bwrdd â llawer o rybedion o gwmpas ei ymyl.[[cite:mhd-museum]]",
        "Y darn gorau yw plât sgwâr, tua chwe modfedd bob ffordd, ag olion tunio a’i gwnâi unwaith i sgleinio fel arian. O fewn ei "
        "ymyl wedi’i fowldio mae panel crwn yn dal treiscel boglynnog, chwyrlïad tair braich artistiaid La Tène.[[cite:mhd-museum]] "
        "Mae tyllau yn y canol a’r corneli’n dangos lle y’i gosodwyd. Gydag ef daeth plât bach trionglog ag ochrau ceugrwm, tua "
        "phedair modfedd o hyd.[[cite:mhd-museum,mhd-hemp]]",
        "Yn 1928 cyhoeddodd Hemp y darganfyddiad cyfan yn Archaeologia Cambrensis, â llun o’r darian fel y gallai fod wedi edrych, "
        "a’i gosod wrth ochr y tarianau mawr o afon Witham, o Grimthorpe yn Swydd Efrog ac o afon Tafwys yn Battersea.[[cite:mhd-hemp]] "
        "Fe’i gosododd ‘yng nghyfnod La Tène II, tua’r ail ganrif CC yn ôl dyddio’r cyfandir, ond yn ddiweddarach efallai mewn man mor "
        "bell o’r cyfandir â Moel Hiraddug’.[[cite:mhd-houlder]] Mae’r Comisiwn Brenhinol bellach yn dyddio’r gwaith metel i’r ganrif "
        "gyntaf CC neu OC.[[cite:mhd-coflein]] Y naill ffordd neu’r llall, gwaith gofaint efydd medrus y Brythoniaid ydyw, ac mae’n "
        "gosod Moel Hiraddug ymhlith darganfyddiadau mawr celfyddyd La Tène yng Nghymru.",
        "Ai tarian rhyfelwr, offrwm, neu fetel a gadwyd i’w ailddefnyddio oedd hi, ni adawodd darganfyddwyr 1872 gofnod o’r modd y "
        "gorweddai. Cloddiodd Houlder yn y fan yn 1954, gan glirio’r rwbel yn ôl at faint toriad 1872, yn y gobaith o gael rhagor o’r "
        "metel; ni chafodd ddim, ond gadawodd yr haenau iddo ddarllen rhywfaint am sut y daeth y celc i fod yno.[[cite:mhd-houlder]] "
        "Barn y Comisiwn Brenhinol yw ei fod, beth bynnag oedd ei ddiben, yn dangos bod y gaer ‘yn dal yn nodwedd bwysig yn y "
        "tirwedd’ yn hwyr yn Oes yr Haearn.[[cite:mhd-coflein]]",
        "## Daw’r Chwarel",
        "Yn y 1950au cyrhaeddodd chwareli calchfaen Dyserth y bryn. Neilltuwyd rhan ogleddol y gaer i’w chwarelu, ‘gan fygwth tua "
        "thraean o’r tir o fewn yr amddiffynfeydd’, ac anfonodd y Weinyddiaeth Gwaith Christopher Houlder i gloddio o’i blaen, o 25 "
        "Gorffennaf i 21 Awst 1954 ac o 6 i 18 Mehefin 1955, ag wyth gweithiwr.[[cite:mhd-houlder]] Torrodd drwy’r rhagfuriau, "
        "archwiliodd safle’r darian, ac yn nhywydd mwynach 1955 dadorchuddiodd y porth gogledd-orllewinol.[[cite:mhd-houlder]] Ychydig "
        "o gytiau cerrig a gafodd, ond roedd cylchoedd cytiau ar lethr dwyreiniol y grib, a chloddiodd yr unig gwt sicr ar y grib, ar "
        "tua 740 troedfedd.[[cite:mhd-houlder]]",
        "Daliai wyneb y chwarel i symud tua’r de. O 1960 i 1967 cloddiodd Michael Bevan-Evans, Archifydd Sir y Fflint, pan allai, gan "
        "weithio gyda W. H. Stead o Ddyserth o 1960 i 1964, tra cloddiodd R. G. Livens gwt yn 1961.[[cite:mhd-brassil]] Daeth y rhan "
        "fwyaf o’r help yn y blynyddoedd hynny gan wirfoddolwyr Cymdeithas Hanes Sir y Fflint.[[cite:mhd-brassil]] Yn 1962 yn unig "
        "cynlluniwyd dros hanner cant o loriau tai.[[cite:mhd-brassil]] Yn 1965 cafodd y cloddwyr drafferth i gadw i fyny â’r chwarel, "
        "a daeth bechgyn o Ysgol Rydal i helpu.[[cite:mhd-council]]",
        "Yn 1971 sylwodd Dr J. L. Davies ar olion yn y glaswellt a ddangosai gynlluniau adeiladau’n sefyll ar bedwar postyn, a’u "
        "cloddio yn 1971 a 1972. Galwodd y cloddwyr hyn efallai’n nodwedd fwyaf nodedig Moel Hiraddug, gan mai anaml iawn y gwelir "
        "adeiladau o’r fath heb gloddio.[[cite:mhd-brassil]] Dadorchuddiodd Davies hefyd y Prif Borth Mewnol dros bedwar haf.[[cite:mhd-brassil]] "
        "Daeth yr achub olaf yn 1979 a 1980, pan fygythiodd cynllun chwarela newydd yr unig ran o’r traean gogleddol a oroesai, a "
        "chloddiodd K. S. Brassil a G. C. Guilbert y rhagfuriau canol ac allanol, eu ffosydd a’r clawdd allanol.[[cite:mhd-brassil]] "
        "Cyhoeddwyd yr adroddiad ar yr holl waith hwn gan Gymdeithas Hanes Sir y Fflint yn 1982.[[cite:mhd-brassil]]",
        "## Tai, Pyrth ac Olion yn y Glaswellt",
        "O fewn y muriau roedd o leiaf hanner cant o dai crwn ar un adeg.[[cite:mhd-coflein]] Safai llawer ar lwyfannau gwastad wedi’u "
        "torri i ochr ddwyreiniol y grib, yn y ddau amgaead.[[cite:mhd-brassil]] Codwyd eraill ar bedwar postyn, wedi’u gosod mewn "
        "grwpiau, ac mae Atlas y Bryngaerau’n nodi y gallai’r gwahanol fathau o adeilad fod wedi sefyll mewn gwahanol rannau o’r "
        "gaer, fel ym Moel y Gaer, Rhosesmor.[[cite:mhd-atlas]]",
        "Ailgodwyd y pyrth fwy nag unwaith. Cafodd Davies fod y Prif Borth Mewnol wedi dechrau fel tramwyfa syml â cherrig yn ei "
        "leinio, ac wedi’i ddisodli’n ddiweddarach gan un â phâr o gelloedd gwarchod y tu ôl i’r porth.[[cite:mhd-guilbert]] Nododd "
        "Graeme Guilbert i Willoughby Gardner gael yr un dilyniant ym mhorth Dinorben, tua chwe milltir i’r gorllewin dros Ddyffryn "
        "Clwyd, ac yn 1979 ysgrifennodd astudiaeth o byrth celloedd gwarchod y ddwy gaer gyda’i gilydd.[[cite:mhd-guilbert]]",
        "## Pa Mor Hen Yw’r Gaer",
        "Am flynyddoedd lawer Moel Hiraddug oedd yr unig gaer ar y bryniau a ddyddiwyd drwy gloddio. Ysgrifennodd Forde-Johnston yn "
        "1965 fod ‘tystiolaeth amseru ar sail cloddio felly wedi’i chyfyngu i Foel Hiraddug, a hyd yn oed yno mae ymhell o fod yn "
        "gyflawn’.[[cite:mhd-clwyds]] Rhoddodd y cloddio achub ragor. Mae tlws efydd o arddull La Tène gynnar, a dyddiadau "
        "radiocarbon, yn dangos cyfnod yn gynnar yn Oes yr Haearn.[[cite:mhd-brassil]] Mae’r ychydig ddarganfyddiadau’n dangos pobl "
        "yn byw yno yn y bedwaredd ganrif CC, ac mae’r dyddiadau radiocarbon yn awgrymu i’r gaer gael ei chodi ganrif o leiaf ynghynt, "
        "yn y chweched neu’r bumed ganrif CC.[[cite:mhd-coflein,mhd-atlas]]",
        "Roedd darganfyddiadau’r cloddio’n gymedrol ond yn dweud llawer: y tlws efydd, disg haearn agored o harnais ceffyl, darnau o "
        "efydd a allai fod yn wastraff gwaith metel ar y bryn, maen melin, a gwrthrychau o gorn carw, asgwrn, carreg, fflint a chert.[[cite:mhd-brassil,mhd-atlas]] "
        "Ychydig ohonynt sy’n cyfateb i ddarganfyddiadau Dinorben dros y Dyffryn, sy’n awgrymu i’r ddwy gaer gael eu defnyddio mewn "
        "ffyrdd gwahanol, neu ar adegau gwahanol.[[cite:mhd-brassil]] Nododd y cloddwyr hefyd na chawsant arwydd o bobl yn byw yn y "
        "gaer ar ôl y goresgyniad Rhufeinig, er bod cymaint o fryngaerau’r gogledd wedi’u preswylio yn oes y Rhufeiniaid.[[cite:mhd-brassil]]",
        "## Hiraddug yng Nghof Cymru",
        "Bu enw’r bryn fyw yn hanes Cymru. Yn 980 aeth Custennin Ddu, mab Iago ab Idwal Foel, i ymladd am Wynedd gyda Godfrey fab Harold a’i "
        "Lychlynwyr wrth ei ochr. Dywed Brut y Tywysogion iddo syrthio yn y frwydr a elwir Hirbarth, ond dywed traethawd achau "
        "Cymraeg iddo gael ei ladd yng Ngwaith Hiraddug, brwydr Hiraddug.[[cite:mhd-wcd]] Mae Buchedd Collen yn adrodd i Garadog "
        "Freichfras dorri ei fraich ym mrwydr Hiraddug, nes iddi dyfu’n dewach na’r llall.[[cite:mhd-wcd]] Noda Bartrum fod Moel "
        "Hiraddug tua dwy filltir a hanner o Ruddlan.[[cite:mhd-wcd]]",
        "Yn y bedwaredd ganrif ar ddeg rhoddodd y bryn ei enw i fardd. Cofid Dafydd Ddu o Hiraddug, ficer Tremeirchion ac urddolyn "
        "yn Llanelwy, fel proffwyd a bardd a fu â ‘rhan fawr yn rheoleiddio ein cerdd dafod’, rheolau’r mesurau caeth; roedd yn ei "
        "flodau tua 1340.[[cite:mhd-pennant]] Mae ei feddrod yn eglwys Tremeirchion yn ei ddangos mewn gwisg offeiriad, â’r geiriau "
        "Hic jacet David ap Roderic ap Madog.[[cite:mhd-pennant]] Dywed traddodiad arall, a gadwyd yng Nghwm islaw’r bryn, iddo "
        "broffwydo na châi ei gladdu na thu mewn i’r eglwys na thu allan iddi, ac felly y’i rhoddwyd dan un o’i muriau.[[cite:mhd-lewis]] "
        "Ysgrifennodd Samuel Lewis iddo gael ei alw’n ‘o Hiraddug’ ar ôl y mynydd uwchben eglwys Cwm.[[cite:mhd-lewis]]",
        "## Yr Hyn Sy’n Aros",
        "Mae traean gogleddol y gaer, a rhan ogleddol y bryn ei hun, wedi mynd i’r chwarel.[[cite:mhd-coflein,mhd-atlas]] Mae’r rhan "
        "ddeheuol yn dal i sefyll, a’i muriau chwaledig yn gorwedd ar draws y grib uwchben Dyserth a Chwm, mewn glaswellt garw a "
        "chraig noeth.[[cite:mhd-atlas]] Mae nant yn rhedeg tua thraean milltir y tu allan i’r gaer.[[cite:mhd-atlas]] O’r rhagfuriau "
        "mae’r olygfa’n rhedeg i’r gorllewin dros geg Dyffryn Clwyd i Ruddlan a Dinorben, ac i’r gogledd at y môr.[[cite:mhd-wcd,mhd-guilbert]]",
        "## Y Gaer ym Mhen y Bryniau",
        "Caer gerrig fawr y Brythoniaid oedd Moel Hiraddug, a godwyd erbyn y chweched neu’r bumed ganrif CC ac y bu pobl yn byw ynddi "
        "yn y bedwaredd, â muriau hyd at ugain troedfedd o drwch, hanner cant o dai a rhagor, pyrth a ailgodwyd ag ystafelloedd "
        "gwarchod, a medr gweithiwr metel ar y bryn.[[cite:mhd-coflein,mhd-atlas,mhd-brassil]] Yn hwyr yn Oes yr Haearn gorweddai "
        "tarian a phlaciau efydd, wedi’u gweithio â’r treiscel, dan ei mur mewnol, i’w cael gan fwynwyr haearn 1872.[[cite:mhd-hemp,mhd-museum]] "
        "Aeth ei henw i Lyfr Domesday, i gof brwydr yn 980, ac i enw’r bardd Dafydd Ddu.[[cite:mhd-domesday,mhd-wcd,mhd-pennant]] Mae’r "
        "chwarel wedi cymryd llawer ohoni, ond mae gwaith amyneddgar cloddwyr achub 1954 i 1980 yn golygu bod y gaer ym mhen Bryniau "
        "Clwyd yn fwy hysbys na bron unrhyw un arall ar y bryniau, a’i tharian yn dal yn un o drysorau Cymru.[[cite:mhd-houlder,mhd-brassil,mhd-clwyds]]",
        "-> place-moel-arthur.html | Moel Arthur",
        "-> place-penycloddiau.html | Penycloddiau",
        "-> place-pen-y-corddyn.html | Pen y Corddyn",
        "-> place-dinorben.html | Dinorben",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor",
        "-> place-dyserth-castle.html | Castell Dyserth",
        "-> place-rhuddlan.html | Castell Rhuddlan",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
