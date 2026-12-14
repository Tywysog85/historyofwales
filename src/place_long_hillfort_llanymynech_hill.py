"""Llanymynech Hill, Powys and Shropshire: one of the largest hillforts in Britain, on the limestone hill where the
Vyrnwy, the Tanat and the Cain reach the Severn plain, with the copper mine called the Ogof inside it. A ten-minute
hillfort page (batch 1 of 14 December 2026, writer "a"). Same format as src/place_long.py; the place id is
"llanymynech-hill", so the page is place-llanymynech-hill.html.

Sources read 14 Dec 2026 (prefix llyh-): Coflein (RCAHMW) 92487 Llanymynech Hillfort, 307004 the Ogof (updated by
T. Driver, November 2026, from Timberlake et al., Archaeology in Wales 61, 2021), 306866 Offa's Dyke and 306986 Abertanat,
read in the browser on the PC; the Atlas of Hillforts record WA0071; CPAT's Powys Metal Mines Survey pages for
Llanymynech (HER 23483) and Llanymynech Ogof (HER 30), on the Heneb archive; and, as page snippets on Welsh Journals:
C. R. Musson and J. P. Northover, 'Llanymynech Hillfort, Powys and Shropshire: observations on construction work, 1981',
Montgomeryshire Collections 77 (1989); C. Fox and W. J. Hemp, 'Two unrecorded hill forts on Llanymynech Hill ... and their
relation to Offa's Dyke', Archaeologia Cambrensis 1926; the parish account of Llanymynech in the Cambrian Register, 1795;
'A sketch of Roman Powysland', Montgomeryshire Collections 42; 'The Bronze Age in Montgomeryshire, part II',
Montgomeryshire Collections 43; Elias Owen's Montgomeryshire folklore of the Ogo, quoted in Bye-gones, February 1896.
House rules: the Britons, never Celts; miles; the Ogof's fairy and harper stories told as what is told on the hill."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_WJ = "https://journals.library.wales/view/"

CITES["llyh-coflein"] = src(
    "Coflein 92487", "Coflein 92487", "Llanymynech Hillfort (NPRN 92487), with Offa’s Dyke (306866) and Abertanat (306986)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); J. Wiles, 2002; R. J. Silvester, CPAT, 2010",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); J. Wiles, 2002; R. J. Silvester, YAC-P, 2010",
    "The southern part of Llanymynech Hill, a roughly oval area about 1,100 m north-east to south-west by 634 m, is marked "
    "out by multiple ramparts and ditches on the north and east, and elsewhere by a single rampart above steep slopes and "
    "crags; small excavations show activity from at least the 4th century BC; the Ogof mine has produced much Romano-British "
    "material; the west and south-west ramparts were taken into the line of Offa’s Dyke; at Abertanat in the Tanat valley "
    "cropmarks photographed in 1976 were dug over several seasons to 1991, with post-holes of barrack-like blocks inside a "
    "small enclosure, but no material of unequivocal Roman date.",
    "Mae rhan ddeheuol Bryn Llanymynech, ardal hirgron tua 1,100 m o’r gogledd-ddwyrain i’r de-orllewin wrth 634 m, wedi’i "
    "nodi gan sawl rhagfur a ffos ar y gogledd a’r dwyrain, ac mewn mannau eraill gan un rhagfur uwchben llethrau serth a "
    "chlogwyni; mae cloddiadau bach yn dangos gweithgarwch o’r 4edd ganrif CC o leiaf; mae mwynglawdd yr Ogof wedi rhoi "
    "llawer o ddeunydd Rhufeinig-Brydeinig; cymerwyd y rhagfuriau gorllewinol a de-orllewinol i linell Clawdd Offa; yn "
    "Abertanat yn nyffryn Tanad cloddiwyd olion cnydau a dynnwyd o’r awyr yn 1976 dros sawl tymor hyd 1991, â thyllau pyst "
    "blociau tebyg i farics y tu mewn i loc bach, ond dim deunydd sy’n bendant Rufeinig.",
    url=_COF + "92487")

CITES["llyh-ogof"] = src(
    "Coflein 307004", "Coflein 307004", "Ogof, Llanymynech Hill: Late Iron Age, Roman and early medieval copper-zinc mine (NPRN 307004)",
    "RCAHMW, 2002; updated by Dr Toby Driver, RCAHMW, November 2026, from S. Timberlake and others, Archaeology in Wales 61 (2021), 71-82",
    "CBHC, 2002; diweddarwyd gan Dr Toby Driver, CBHC, Tachwedd 2026, o S. Timberlake ac eraill, Archaeology in Wales 61 (2021), 71-82",
    "Much Romano-British material has been met in the copper workings, chambers, galleries and shafts, including coin hoards "
    "and burials of the 2nd-4th centuries AD; the 1981 work on the defences showed metalworking from a local source from "
    "about 200 BC; the Early Mines Research Group’s survey of September 2021 and its radiocarbon dates give Middle-Late Iron "
    "Age mining in the Mandible Chamber and early medieval reworking of the Entrance Passage; the Ogof lies ‘within the "
    "bounds of the largest Iron Age hillfort in Wales’ and since the end of the 18th century at least was called a ‘Roman’ "
    "mine; ‘there is nothing to suggest that any of the Roman material is associated with mining’; the Romans reused an "
    "existing mine for burial, domestic purposes and hoarding, as ‘underground places were sometimes foci for ritual and "
    "secretive activity’.",
    "Cafwyd llawer o ddeunydd Rhufeinig-Brydeinig yn y gweithfeydd copr, siambrau, orielau a siafftiau, gan gynnwys celciau "
    "arian a chladdedigaethau o’r 2il i’r 4edd ganrif OC; dangosodd gwaith 1981 ar yr amddiffynfeydd waith metel o ffynhonnell "
    "leol o tua 200 CC; mae arolwg Grŵp Ymchwil y Mwyngloddiau Cynnar ym Medi 2021 a’i ddyddiadau radiocarbon yn rhoi "
    "mwyngloddio yng nghanol neu ddiwedd Oes yr Haearn yn Siambr yr Ên ac ailweithio yn yr oesoedd canol cynnar yn y Dramwyfa "
    "Fynediad; mae’r Ogof ‘o fewn ffiniau’r fryngaer fwyaf o Oes yr Haearn yng Nghymru’ ac ers diwedd y 18fed ganrif o leiaf "
    "fe’i galwyd yn fwynglawdd ‘Rhufeinig’; nid oes dim yn awgrymu bod y deunydd Rhufeinig yn gysylltiedig â mwyngloddio; "
    "ailddefnyddiodd y Rhufeiniaid hen fwynglawdd i gladdu, i fyw ac i guddio celciau, gan fod lleoedd tanddaearol weithiau’n "
    "ganolfannau defod a chyfrinach.",
    url=_COF + "307004")

CITES["llyh-atlas"] = src(
    "Atlas of Hillforts WA0071", "Atlas Bryngaerau WA0071", "Llanymynech Hill, Montgomeryshire (Atlas of Hillforts of Britain and Ireland, record WA0071)",
    "Gary Lock and Ian Ralston, University of Oxford, 2024", "Gary Lock ac Ian Ralston, Prifysgol Rhydychen, 2024",
    "Very large contour hillfort, at about 57 ha one of the largest in Britain, straddling the England-Wales border where the "
    "Vyrnwy, Tanat and Cain reach the Severn plain; altitude 200 m; a low single rampart on the south and west, later taken "
    "into Offa’s Dyke; on the north and east about 300 m of double and in places triple ramparts; an inturned entrance near "
    "the middle of the north rampart and another on the north-east; an important source of copper, zinc and lead ores from "
    "the Iron Age to the Roman period; the 1981 pipe trench gave a hearth and pit with radiocarbon dates of 162 BC-AD 53 and "
    "363-119 BC; ores probably mined for bronze from the later Bronze Age; a hoard of 33 coins of 30 BC-AD 161 from the "
    "Ogof; a spring on the site; folklore connections with Caratacus; a golf course in the interior.",
    "Bryngaer gyfuchlin fawr iawn, tua 57 ha, un o’r mwyaf ym Mhrydain, ar draws y ffin rhwng Cymru a Lloegr lle mae "
    "Efyrnwy, Tanad a Chain yn cyrraedd gwastadedd Hafren; uchder 200 m; un rhagfur isel ar y de a’r gorllewin, a gymerwyd "
    "wedyn i Glawdd Offa; ar y gogledd a’r dwyrain tua 300 m o ragfuriau dwbl ac weithiau triphlyg; mynedfa wedi’i throi i "
    "mewn tua chanol y rhagfur gogleddol ac un arall ar y gogledd-ddwyrain; ffynhonnell bwysig o fwynau copr, sinc a "
    "phlwm o Oes yr Haearn i’r cyfnod Rhufeinig; rhoddodd ffos bibell 1981 aelwyd a phwll â dyddiadau radiocarbon 162 CC-53 "
    "OC a 363-119 CC; mwynau a gloddiwyd yn ôl pob tebyg ar gyfer efydd o ddiwedd Oes yr Efydd; celc o 33 darn arian o 30 "
    "CC-161 OC o’r Ogof; ffynnon ar y safle; cysylltiad llên gwerin â Charadog; cwrs golff y tu mewn.",
    url="https://hillforts.arch.ox.ac.uk/records/WA0071.html")

CITES["llyh-musson"] = src(
    "Musson and Northover, Mont. Coll. 1989", "Musson a Northover, Mont. Coll. 1989", "Llanymynech Hillfort, Powys and Shropshire: observations on construction work, 1981",
    "C. R. Musson and J. P. Northover, Montgomeryshire Collections 77 (1989), 15-26; Welsh Journals, National Library of Wales",
    "C. R. Musson a J. P. Northover, Montgomeryshire Collections 77 (1989), 15-26; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Observations in March and April 1981 on the pipe trench for a new reservoir, which ran about north-east under the "
    "approach road to the golf club; an inturned entrance on the north side, cut off by later banks and ditches, and a second "
    "inturned entrance noted by Fox and Hemp in 1926 about 350 m away on the north-east; the hill ‘a well-known source of "
    "copper, lead and zinc’; a bowl-hearth and a pit with vitrified material and small fragments of corroded copper alloy; "
    "radiocarbon dates CAR-534, 2020±70 BP (162 BC-AD 53), and CAR-535, 2170±70 BP (363-119 BC), showing the hillfort "
    "existed before about the late 2nd century BC; Northover’s analysis points to a crucible-based process with crude local "
    "copper rich in zinc; a piece of very similar copper from Iron Age levels at Maiden Castle, Dorset; metal waste from "
    "Croft Ambrey may be of the Llanymynech type.",
    "Sylwadau ym Mawrth ac Ebrill 1981 ar y ffos bibell ar gyfer cronfa ddŵr newydd, a redai tua’r gogledd-ddwyrain dan y "
    "ffordd at y clwb golff; mynedfa wedi’i throi i mewn ar yr ochr ogleddol, wedi’i thorri ymaith gan gloddiau a ffosydd "
    "diweddarach, ac ail fynedfa a nodwyd gan Fox a Hemp yn 1926 tua 350 m i ffwrdd ar y gogledd-ddwyrain; y bryn yn "
    "‘ffynhonnell adnabyddus o gopr, plwm a sinc’; aelwyd bowlen a phwll â deunydd gwydrog a darnau bach o aloi copr wedi "
    "rhydu; dyddiadau radiocarbon CAR-534, 2020±70 BP (162 CC-53 OC), a CAR-535, 2170±70 BP (363-119 CC), sy’n dangos bod y "
    "gaer yn bod cyn tua diwedd yr 2il ganrif CC; mae dadansoddiad Northover yn awgrymu proses mewn crwsibl â chopr lleol "
    "crai cyfoethog mewn sinc; darn o gopr tebyg iawn o haenau Oes yr Haearn ym Maiden Castle, Dorset; efallai fod gwastraff "
    "metel o Croft Ambrey o fath Llanymynech.",
    url=_WJ + "1264487/1270185/16")

CITES["llyh-foxhemp"] = src(
    "Fox and Hemp, Arch. Camb. 1926", "Fox a Hemp, Arch. Camb. 1926", "Two unrecorded hill forts on Llanymynech Hill, Montgomeryshire, and Blodwell Rock, Shropshire, and their relation to Offa’s Dyke",
    "Cyril Fox and W. J. Hemp, Archaeologia Cambrensis 81 (1926), 395-400; Welsh Journals, National Library of Wales",
    "Cyril Fox a W. J. Hemp, Archaeologia Cambrensis 81 (1926), 395-400; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Llanymynech Hill stands close to where the Tanat, the Cain and the Vyrnwy leave their valleys and enter the Shropshire "
    "plain, within five miles of the Vyrnwy’s meeting with the Severn; the only earthworks the surveyors had recognised as a "
    "camp were the triple banks across the dip on the north; the bank along the western edge of the plateau is known as "
    "Offa’s Dyke; the boundary between England and Wales on the north and east coincides almost exactly with ‘what was "
    "unquestionably the inner line of the defences’; the Dyke seems to have clung to the line of the cliff on the south-west "
    "and left the hill halfway along its southern face; the fort encloses an area of 140 acres; on Blodwell Rock, the "
    "northern outlier, an outwork of a single bank and ditch runs for 300 yards parallel to the sheer western cliff, its ends "
    "turned back to the scarp; the Dyke, coming up Llynclys Hill, ends 600 yards from the northern edge of the Blodwell Rock "
    "outwork.",
    "Saif Bryn Llanymynech yn agos at y man lle mae Tanad, Cain ac Efyrnwy yn gadael eu dyffrynnoedd ac yn cyrraedd "
    "gwastadedd Amwythig, o fewn pum milltir i gymer Efyrnwy a Hafren; yr unig glawdd a adnabu’r arolygwyr fel gwersyll "
    "oedd y cloddiau triphlyg ar draws y pant ar y gogledd; gelwir y clawdd ar hyd ymyl orllewinol y llwyfandir yn Glawdd "
    "Offa; mae’r ffin rhwng Cymru a Lloegr ar y gogledd a’r dwyrain yn cyd-fynd bron yn union â’r hyn a oedd yn ddiau’n "
    "llinell fewnol yr amddiffynfeydd; ymddengys i’r Clawdd lynu wrth linell y clogwyn ar y de-orllewin a gadael y bryn "
    "hanner ffordd ar hyd ei wyneb deheuol; mae’r gaer yn amgáu 140 erw; ar Graig Blodwel, y "
    "darn gogleddol, mae gwrthglawdd o un clawdd a ffos yn rhedeg am 300 llathen yn gyfochrog â’r clogwyn gorllewinol serth, "
    "a’i bennau wedi’u troi’n ôl at y llethr; mae’r Clawdd, wrth ddod i fyny Bryn Llynclys, yn dod i ben 600 llathen o ymyl "
    "ogleddol gwrthglawdd Craig Blodwel.",
    url=_WJ + "4718179/4732184/446")

CITES["llyh-cpat"] = src(
    "CPAT, Powys Metal Mines Survey", "YAC-P, Arolwg Mwyngloddiau Metel Powys", "Llanymynech (HER 23483) and Llanymynech Ogof (HER 30)",
    "Mark Walters and Pat Frost, Clwyd-Powys Archaeological Trust, 1992-93; Heneb archive",
    "Mark Walters a Pat Frost, Ymddiriedolaeth Archaeolegol Clwyd-Powys, 1992-93; archif Heneb",
    "Carboniferous limestone with veins of lead and copper ores, mainly cerussite and malachite; at least ten shafts were "
    "visible before the golf course was landscaped, with the Pit Series, the Winze Series and the Ogof workings; bole-hill "
    "smelters and spoil heaps were reported on the hilltop; the 1981 CPAT excavation just inside the eastern defences found "
    "metalworking hearths for reworking smelted local copper ores, dated to the 2nd and/or 1st centuries BC; the Ogof is "
    "entered by a cavernous entrance from which narrow galleries run to small chambers, with calcited stacks of waste, some "
    "thought Roman; a shaft was sunk in 1823 to the central Shaft Chamber; the Early Mines Research Group visited on 16 March "
    "1992 and judged the mine to have features of Roman and perhaps immediately pre-Roman origin.",
    "Calchfaen Carbonifferaidd â gwythiennau o fwynau plwm a chopr, yn bennaf cerwsit a malachit; roedd o leiaf ddeg siafft "
    "i’w gweld cyn tirlunio’r cwrs golff, â Chyfres y Pydewau, Cyfres y Winsh a gweithfeydd yr Ogof; adroddwyd am ffwrneisi "
    "toddi ‘bole hill’ a thomenni rwbel ar ben y bryn; cafodd cloddiad YAC-P yn 1981 ychydig y tu mewn i’r amddiffynfeydd "
    "dwyreiniol aelwydydd gwaith metel ar gyfer ailweithio mwynau copr lleol a doddwyd, wedi’u dyddio i’r 2il a/neu’r ganrif "
    "1af CC; eir i’r Ogof drwy fynedfa fel ogof fawr y rhed orielau cul ohoni i siambrau bach, â phentyrrau o wastraff wedi "
    "calchio, rhai’n Rufeinig yn ôl y dyb; suddwyd siafft yn 1823 i’r Siambr Siafft yn y canol; ymwelodd Grŵp Ymchwil y "
    "Mwyngloddiau Cynnar ar 16 Mawrth 1992 a barnu bod nodweddion Rhufeinig ac efallai cyn-Rufeinig i’r mwynglawdd.",
    url="https://heneb.org.uk/archive/cpat/projects/longer/mines/30.htm")

CITES["llyh-register"] = src(
    "Cambrian Register, 1795", "Cambrian Register, 1795", "Llanymynech parish: statistical account, section VIII, Mineralogy",
    "The Cambrian Register for 1795; Welsh Journals, National Library of Wales", "The Cambrian Register am 1795; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "An insulated hill in the north-west of the parish, lofty and almost perpendicular at its western end; the cave is ‘now "
    "called the Ogo’, about which the peasantry ‘abound with fairy legends’; about forty years before, miners in search of "
    "more copper found in its recesses several skeletons, with culinary utensils, a fire place and a small hatchet, and a "
    "number of Roman coins, Antoninus and Faustina among them; one skeleton had a bracelet of glass beads around his left "
    "wrist and a battle-axe by his side; the writer could find only one glass bead and one copper coin left; ‘the Romans "
    "followed this vein of copper, from the Ogo, the whole length of the hill towards the east’.",
    "Bryn ar ei ben ei hun yng ngogledd-orllewin y plwyf, yn uchel a bron yn syth i lawr ar ei ben gorllewinol; gelwir yr "
    "ogof ‘yn awr yr Ogo’, ac mae gan y werin lu o chwedlau tylwyth teg amdani; tua deugain mlynedd ynghynt cafodd mwynwyr a "
    "chwiliai am ragor o gopr sawl ysgerbwd yn ei chilfachau, gyda llestri coginio, lle tân a bwyell fach, a nifer o "
    "ddarnau arian Rhufeinig, Antoninus a Faustina yn eu plith; roedd breichled o fwclis gwydr am arddwrn chwith un ysgerbwd "
    "a bwyell ryfel wrth ei ochr; ni allai’r awdur gael ond un glain gwydr ac un darn arian copr ar ôl; ‘dilynodd y "
    "Rhufeiniaid y wythïen gopr hon, o’r Ogo, hyd y bryn i gyd tua’r dwyrain’.",
    url=_WJ + "2867877/2886559/287")

CITES["llyh-byegones"] = src(
    "Bye-gones, February 1896", "Bye-gones, Chwefror 1896", "Llanymynech Hill: the Ogo-hole and the harpist who was lost in the Ogo",
    "Elias Owen, ‘Montgomeryshire Folk-lore’, quoted in Bye-gones, 5 February 1896; Welsh Journals, National Library of Wales",
    "Elias Owen, ‘Montgomeryshire Folk-lore’, a ddyfynnwyd yn Bye-gones, 5 Chwefror 1896; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "There was, and the writer believed still is, a tradition of a passage under the ground joining the Ogo-hole, the Lion "
    "Inn and the church of Llanymynech; a harpist went into the Ogo, and the people above heard his harp out of the earth "
    "and took up the tune he played, but he never came out, lost in the endless windings; a correspondent in March 1896 adds "
    "that the Ogo ‘has long been noted’ as the home of the fairies.",
    "Roedd, a chredai’r awdur ei fod o hyd, draddodiad am dramwyfa dan ddaear yn cysylltu’r Ogo, tafarn y Lion ac eglwys "
    "Llanymynech; aeth telynor i’r Ogo, a chlywodd y bobl uwchben ei delyn o’r ddaear a chodi’r dôn a ganai, ond ni ddaeth "
    "allan fyth, ar goll yn y troeon diddiwedd; ychwanega gohebydd ym Mawrth 1896 fod yr Ogo wedi bod yn enwog ers tro fel "
    "cartref y tylwyth teg.",
    url=_WJ + "2092910/2098453/2")

CITES["llyh-wales"] = src(
    "Wales, July 1896", "Wales, Gorffennaf 1896", "Notes on Llanymynech: the old copper mine in the Ogo",
    "Wales (1894-97), vol. III no. 27, July 1896; Welsh Journals, National Library of Wales",
    "Wales (1894-97), cyf. III rhif 27, Gorffennaf 1896; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In the rocks of Llanymynech is an old copper mine, worked some forty years before by Mr Walter Eddy of Vron, who sold "
    "about 500 tons of ore from the workings, ‘which are in an ancient Ogo’; during the work several coins of the reign of "
    "Vespasian were found, and in cutting a trench at the base of the cave Mr Eddy found two human skeletons with a bronze "
    "object.",
    "Yng nghreigiau Llanymynech mae hen fwynglawdd copr, a weithiwyd tua deugain mlynedd ynghynt gan Mr Walter Eddy o’r "
    "Fron, a werthodd tua 500 tunnell o fwyn o’r gweithfeydd, ‘sydd mewn hen Ogo’; yn ystod y gwaith cafwyd sawl darn arian "
    "o deyrnasiad Vespasian, ac wrth dorri ffos wrth droed yr ogof cafodd Mr Eddy ddau ysgerbwd dynol gyda gwrthrych efydd.",
    url=_WJ + "2187889/2189236/6")

CITES["llyh-powysland"] = src(
    "Montgomeryshire Collections 42 and 43", "Montgomeryshire Collections 42 a 43", "A sketch of Roman Powysland; The Bronze Age in Montgomeryshire, part II",
    "Montgomeryshire Collections 42 and 43; Welsh Journals, National Library of Wales", "Montgomeryshire Collections 42 a 43; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "At the copper mines of Llanymynech old smelting hearths and ore-pits have long been observed, with deep shafts and "
    "passages; coin hoards found around them, now lost, seem to go down to the 4th century, and two or perhaps three hoards "
    "found near the mines long ago held coins of the family of Constantine, Constantius II (AD 337-361) the latest emperor "
    "recorded; Clawdd Coch near Llanymynech, long claimed as the Roman Mediolanum, had then ‘not one scrap of "
    "evidence’ for a Roman station or town; a socketed and looped bronze axe was found near the Ogo, three feet below the surface, with two skeletons "
    "lying on their backs side by side (Montgomeryshire Collections III, 1870).",
    "Ym mwyngloddiau copr Llanymynech gwelwyd ers tro hen aelwydydd toddi a phyllau mwyn, gyda siafftiau a thramwyfeydd "
    "dwfn; ymddengys fod celciau arian a gafwyd o’u cwmpas, sydd ar goll erbyn hyn, yn cyrraedd y 4edd ganrif, a daliai dau "
    "neu dri chelc a gafwyd ger y mwyngloddiau ers talwm ddarnau o deulu Cystennin, Constantius II (337-361 OC) yr "
    "ymerawdwr diweddaraf a gofnodwyd; nid oedd bryd hynny ‘yr un briwsionyn o dystiolaeth’ fod gorsaf neu dref "
    "Rufeinig yng Nghlawdd Coch ger Llanymynech, a hawliwyd ers tro fel Mediolanum y Rhufeiniaid; cafwyd bwyell efydd soced â dolen ger yr Ogo, dair troedfedd dan yr wyneb, gyda dau "
    "ysgerbwd yn gorwedd ar eu cefnau ochr yn ochr (Montgomeryshire Collections III, 1870).",
    url=_WJ + "1238716/1242188/159")


LONG["llanymynech-hill"] = dict(
    en=[
        "Llanymynech Hill is a great block of limestone on the border, where the rivers Vyrnwy, Tanat and Cain come out of the "
        "hills of Powys and meet the Shropshire plain. On its southern half lies a hillfort of about 140 acres, one of the "
        "largest in Britain and the largest of the Iron Age in Wales.[[cite:llyh-atlas,llyh-ogof]] Inside its walls is the "
        "Ogof, a cave of winding passages first cut by copper miners of the Iron Age. The border between Wales and "
        "England runs along the fort’s own rampart, Offa’s Dyke runs along its western edge, and the mine has kept skeletons, "
        "coins and stories for more than two thousand years.",
        "|| Where | Llanymynech Hill, on the border of Powys and Shropshire, above the village of Llanymynech[[cite:llyh-atlas]]",
        "|| Size | About 140 acres, some 1,200 by 700 yards, one of the largest hillforts in Britain[[cite:llyh-atlas,llyh-coflein]]",
        "|| Defences | Two or three ramparts on the north and east; one rampart above the crags elsewhere[[cite:llyh-coflein,llyh-atlas]]",
        "|| Dated | In being before about the late 2nd century BC; activity from at least the 4th century BC[[cite:llyh-musson,llyh-coflein]]",
        "|| The mine | The Ogof: copper mined in the Iron Age, used by the Romans, worked again in the early Middle Ages[[cite:llyh-ogof]]",
        "|| The border | The Wales-England boundary follows the inner rampart; Offa’s Dyke takes in the western rampart[[cite:llyh-foxhemp,llyh-coflein]]",
        "## A Hill of Copper",
        "What made Llanymynech special was the rock itself. The limestone of the hill is laced with veins of copper and lead "
        "ore, mostly the green malachite and the white lead ore called cerussite, with zinc mixed through it.[[cite:llyh-cpat,llyh-musson]] "
        "Copper was the metal of bronze, and bronze made the tools, weapons and ornaments of the Britons for well over a "
        "thousand years. The Atlas of Hillforts notes that the ores of the hill were probably mined for bronze from the later "
        "Bronze Age onwards, and that Llanymynech was an important source of copper, zinc and lead from the Iron Age into the "
        "Roman period.[[cite:llyh-atlas]]",
        "The marks of that work were once everywhere on the hilltop. Before the golf course was laid out, at least ten shafts "
        "could be seen, with many shallow pits and mounds of spoil, and old reports speak of small smelting hearths and heaps "
        "of waste on the top of the hill.[[cite:llyh-cpat]] The miners followed the veins underground in three main sets of "
        "workings. One of them is the Ogof.[[cite:llyh-cpat]]",
        "## The Walls of the Fort",
        "The fort takes in the whole southern half of the hill, an oval about 1,200 yards from north-east to south-west and "
        "700 yards across.[[cite:llyh-coflein]] On the south and west the hill falls away in steep slopes and crags, and there "
        "a single low rampart was enough. On the north and east, where the ground is easier, the Britons built two and in places "
        "three ramparts with ditches, for about 330 yards.[[cite:llyh-atlas]] Near the middle of the north side was a gateway "
        "with its rampart ends turned inwards to make a passage, and another gateway of the same kind stood on the north-east, "
        "about 380 yards away.[[cite:llyh-musson]] A spring rises inside the walls.[[cite:llyh-atlas]]",
        "For all its size, the fort was hardly known until the 1920s. The Ordnance Survey had marked only the triple banks "
        "across the dip on the north as a camp. In 1926 Cyril Fox and W. J. Hemp walked the hill and showed that the boundary "
        "between England and Wales on the north and east follows, almost exactly, ‘what was unquestionably the inner line of "
        "the defences’.[[cite:llyh-foxhemp]] The border of the two countries had been laid along the rampart of a British fort.",
        "## Who Built the Fort, and When?",
        "Much of the hill has been changed by quarrying, houses and the golf course, so the fort has never had a great dig. "
        "Its date comes from watching and recording whenever the ground was opened.[[cite:llyh-atlas]] The most important "
        "chance came in March and April 1981, when a trench for the pipes of a new reservoir was cut north-eastwards under the "
        "road to the golf club, through the defences on the east.[[cite:llyh-musson]] Christopher Musson recorded what it showed: "
        "the inner bank, built of loose limestone rubble with a straight face at the back, and behind it a hearth shaped like a "
        "bowl and a pit nearby.[[cite:llyh-musson,llyh-atlas]]",
        "Charcoal from the two gave radiocarbon dates. The pit came out at between 363 and 119 BC, and the hearth at between "
        "162 BC and AD 53.[[cite:llyh-musson]] These dates show that the fort was already standing before about the late "
        "second century BC.[[cite:llyh-musson]] The Royal Commission adds that small digs inside the fort point to activity from "
        "at least the fourth century BC.[[cite:llyh-coflein]] The builders were the Britons of the Severn borderland, the people "
        "who held these hills before Rome.",
        "## Copper Smiths of the Iron Age",
        "The hearth and the pit were not for cooking. In them lay pieces of glassy slag, bubbled on top, and small fragments of "
        "corroded copper alloy, most of all on the very bottom.[[cite:llyh-musson]] The metallurgist Peter Northover studied them. "
        "He found the signs of a process carried out in crucibles with copper or copper alloys, using crude copper made from the "
        "ores of Llanymynech itself, rich in zinc.[[cite:llyh-musson]] The trust that recorded the mines put it simply: these were "
        "metalworking hearths for reworking the smelted copper of the hill, in the second or first century BC.[[cite:llyh-cpat]]",
        "Llanymynech copper has a mark of its own, a pattern of arsenic and zinc among its impurities, and Northover traced "
        "metal with that pattern far from the hill. A piece of copper of very similar make had come from Iron Age levels at "
        "Maiden Castle in Dorset, and metal waste from the hillfort of Croft Ambrey in Herefordshire looked to be of the same "
        "kind.[[cite:llyh-musson]] The zinc in the ore even raised the possibility that brass, the golden alloy of copper and zinc, "
        "was being made here, although the evidence was not certain.[[cite:llyh-musson,llyh-atlas]] Either way, the smiths of "
        "Llanymynech were working a metal from their own hill that travelled through Britain.",
        "## The Ogof",
        "The Ogof, the cave, lies inside the fort. Its entrance is a cavern, and from it narrow galleries wind away to small "
        "chambers, cut by hand along the veins of ore. Many of the earliest narrow workings were widened later, and piles of "
        "waste rock stacked by the miners have turned to stone with time.[[cite:llyh-cpat]] A shaft was sunk into the middle of "
        "the workings in 1823, when the miners came back for more copper.[[cite:llyh-cpat]]",
        "For two hundred years the Ogof was called a Roman mine.[[cite:llyh-ogof]] When the Early Mines Research Group visited "
        "it in March 1992, they found no proof of a prehistoric mine, but thought it had the marks of a Roman and perhaps "
        "immediately pre-Roman working.[[cite:llyh-cpat]] Then, in September 2021, the same group cut small sections through the "
        "floor of the entrance passages and dated the charcoal in them. The dates showed mining in the Middle to Late Iron Age "
        "in the part called the Mandible Chamber, and the reworking of parts of the entrance passage in the early Middle Ages.[[cite:llyh-ogof]]",
        "So the Ogof was first a mine of the Britons, worked in the centuries when the fort stood above it. The study of 2021 "
        "found no sign that the Romans mined it at all.[[cite:llyh-ogof]]",
        "## The Miners Come Back",
        "The copper of the hill was never forgotten. In the middle of the nineteenth century the old mine was worked again by "
        "Walter Eddy of Vron, who sold about 500 tons of ore from workings that lay, as a writer in the magazine Wales put it "
        "in 1896, ‘in an ancient Ogo’.[[cite:llyh-wales]] As his men cleared the passages they found coins of the reign of the "
        "emperor Vespasian, and when they cut a trench at the foot of the cave they came upon two human skeletons with a "
        "bronze object beside them.[[cite:llyh-wales]]",
        "Those later miners left their own mark. Besides the Ogof there are two other main sets of workings under the hill, "
        "the Pit Series and the Winze Series, joined by long levels, and a tunnel runs between the two great quarries. An adit "
        "is said to open in the face of the western cliff, where it can be reached only on ropes.[[cite:llyh-cpat]] Under the "
        "golf course and the fort, the hill is honeycombed with more than two thousand years of digging for its metal.",
        "## Skeletons, Coins and a Battle-Axe",
        "What the Romans did with the Ogof was something else. Its passages have given up Roman coin hoards and burials of the "
        "second to fourth centuries AD.[[cite:llyh-ogof]] One hoard held 33 coins dating from 30 BC to AD 161.[[cite:llyh-atlas]] "
        "Other hoards found near the mines long ago ran down to the family of Constantine, with coins as late as Constantius II, "
        "who reigned from AD 337 to 361.[[cite:llyh-powysland]] The scholars of 2021 read all this as the reuse of an old mine "
        "for burial, for living and for hiding treasure, noting that underground places in Roman Britain were sometimes chosen "
        "for ritual and secret purposes.[[cite:llyh-ogof]]",
        "The oldest account of these finds was written in 1795, in a description of the parish in the Cambrian Register. About "
        "forty years before, it says, miners looking for more copper had found several skeletons in the recesses of the cave, "
        "lying in their natural order. Near them were cooking pots, a fireplace and a small hatchet, and Roman coins of Antoninus "
        "and Faustina. One of the dead wore a bracelet of glass beads on his left wrist and had a battle-axe by his side.[[cite:llyh-register]] "
        "By 1795 only one glass bead and one copper coin could still be found in the parish.[[cite:llyh-register]] Another find, "
        "made by miners cutting a trench near the Ogo, was a bronze axe lying three feet down beside two skeletons laid side by "
        "side.[[cite:llyh-powysland]]",
        "## The Harper in the Ogo",
        "A cave like this gathers stories, and the Ogof has many. The writer of 1795 said that the people around the hill "
        "‘abound with fairy legends’ about it, and a hundred years later it was still said that the Ogo ‘has long been noted’ "
        "as the home of the fairies.[[cite:llyh-register,llyh-byegones]] It was told, too, that a passage ran under the ground "
        "from the Ogo-hole to the Lion Inn and to the church of Llanymynech.[[cite:llyh-byegones]]",
        "The best-known story is the harper’s. The folklorist Elias Owen heard it as a boy. A harper went into the Ogo with his "
        "harp, and the people above the ground listened, and out of the earth came the sound of his playing. They heard the tune "
        "and sang it with him, and when they stopped, the harp stopped too. But the harper never came out. He was lost, it is "
        "told, in the endless windings of the mine.[[cite:llyh-byegones]] The Atlas of Hillforts adds that the hill has its own "
        "links with Caradog in the folklore of the border, like so many of the strong hills of this country.[[cite:llyh-atlas]]",
        "## Offa’s Dyke and the Border",
        "Long after the fort was empty, the hill became a frontier. When the great bank called Offa’s Dyke was built along the "
        "edge of Powys, its makers took the fort’s low rampart on the west and south-west into their line.[[cite:llyh-coflein,llyh-atlas]] "
        "Fox and Hemp traced it along the edge of the cliff on the south-west, leaving the hill halfway along its southern "
        "face.[[cite:llyh-foxhemp]] Today the Offa’s Dyke Path follows the same edge, and the national boundary still runs "
        "round the inner rampart on the north and east, so that the fort lies partly in Powys and partly in Shropshire.[[cite:llyh-atlas]]",
        "Fox and Hemp found a second work on the same hill. On Blodwell Rock, the northern end of the limestone, a single bank "
        "and ditch runs for 300 yards beside the sheer western cliff, with its ends turned back to meet the edge, an outwork "
        "cutting off the last of the high ground.[[cite:llyh-foxhemp]] North of it, the Dyke comes up Llynclys Hill along "
        "the western scarp and stops 600 yards short of the outwork, and no trace of a bank fills the gap. The cliffs and the "
        "old British defences of the hill did the work there instead.[[cite:llyh-foxhemp]]",
        "Down in the Tanat valley below, cropmarks photographed from the air in 1976 led to several seasons of digging at "
        "Abertanat. Inside a small enclosure the diggers found the post-holes of long buildings laid out like barracks, but no "
        "find of certain Roman date, and the questions there are still open.[[cite:llyh-coflein]] The Royal Commission links the "
        "hillfort with Roman military works in the valley at Abertanat and Clawdd Coch.[[cite:llyh-coflein]] Clawdd Coch had "
        "long been claimed as Mediolanum, a Roman town of the old road books, though a writer in the Montgomeryshire "
        "Collections in the 1930s found ‘not one scrap of evidence’ for a Roman station there in his day.[[cite:llyh-powysland]]",
        "## Llanymynech Hill Today",
        "Quarrying cut deep into the hill in later centuries, and a golf course now covers much of the "
        "interior, with houses and gardens on the north-east.[[cite:llyh-atlas]] Yet the ramparts on the north and east can still "
        "be followed, public paths cross the hill, and the Offa’s Dyke Path runs along its western cliffs.[[cite:llyh-atlas]] The "
        "Ogof lies within the fort, its entrance among the old workings of the hilltop.[[cite:llyh-cpat]]",
        "Llanymynech Hill tells the story of the Britons as workers of metal. On this border hill they raised one of the "
        "largest forts in Britain, dug copper from the rock beneath their own walls, and melted it in hearths whose metal "
        "reached as far as Dorset. Rome came and used their mine as a tomb and a treasury, the border of two countries was "
        "laid along their rampart, and the people of the hill kept the memory of the place in stories of fairies and a lost "
        "harper. The rock that made it rich is still there, and so are the walls.",
        "-> story-hillforts.html | The hillforts of Wales",
        "-> story-copper-kingdom.html | The Copper Kingdom",
        "-> place-orme.html | The Great Orme copper mines",
        "-> place-offasdyke.html | Offa’s Dyke",
        "-> place-breiddin.html | The Breiddin: the hillfort above the Severn",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: the planned hillfort",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
    ],
    cy=[
        "Bloc mawr o galchfaen ar y ffin yw Bryn Llanymynech, lle mae afonydd Efyrnwy, Tanad a Chain yn dod allan o fryniau "
        "Powys ac yn cwrdd â gwastadedd Amwythig. Ar ei hanner deheuol mae bryngaer o tua 140 erw, un o’r mwyaf ym Mhrydain a’r "
        "fwyaf o Oes yr Haearn yng Nghymru.[[cite:llyh-atlas,llyh-ogof]] Y tu mewn i’w muriau mae’r Ogof, ogof o dramwyfeydd "
        "troellog a dorrwyd gyntaf gan fwynwyr copr Oes yr Haearn. Mae’r ffin rhwng Cymru a Lloegr yn rhedeg ar hyd rhagfur y gaer ei "
        "hun, mae Clawdd Offa’n rhedeg ar hyd ei hymyl orllewinol, ac mae’r mwynglawdd wedi cadw ysgerbydau, darnau arian a "
        "storïau am dros ddwy fil o flynyddoedd.",
        "|| Ble | Bryn Llanymynech, ar y ffin rhwng Powys a Swydd Amwythig, uwchben pentref Llanymynech[[cite:llyh-atlas]]",
        "|| Maint | Tua 140 erw, tua 1,200 wrth 700 llathen, un o fryngaerau mwyaf Prydain[[cite:llyh-atlas,llyh-coflein]]",
        "|| Amddiffynfeydd | Dau neu dri rhagfur ar y gogledd a’r dwyrain; un rhagfur uwchben y clogwyni mewn mannau eraill[[cite:llyh-coflein,llyh-atlas]]",
        "|| Dyddiad | Yn bod cyn tua diwedd yr 2il ganrif CC; gweithgarwch o’r 4edd ganrif CC o leiaf[[cite:llyh-musson,llyh-coflein]]",
        "|| Y mwynglawdd | Yr Ogof: copr a gloddiwyd yn Oes yr Haearn, a ddefnyddiwyd gan y Rhufeiniaid, a weithiwyd eto yn yr oesoedd canol cynnar[[cite:llyh-ogof]]",
        "|| Y ffin | Mae’r ffin rhwng Cymru a Lloegr yn dilyn y rhagfur mewnol; mae Clawdd Offa’n cynnwys y rhagfur gorllewinol[[cite:llyh-foxhemp,llyh-coflein]]",
        "## Bryn o Gopr",
        "Y graig ei hun a wnâi Lanymynech yn arbennig. Mae calchfaen y bryn yn llawn gwythiennau o fwyn copr a phlwm, yn bennaf "
        "y malachit gwyrdd a’r mwyn plwm gwyn a elwir cerwsit, â sinc drwyddo.[[cite:llyh-cpat,llyh-musson]] Copr oedd metel yr "
        "efydd, ac efydd a wnâi offer, arfau ac addurniadau’r Brythoniaid am ymhell dros fil o flynyddoedd. Noda Atlas y "
        "Bryngaerau fod mwynau’r bryn wedi’u cloddio ar gyfer efydd yn ôl pob tebyg o ddiwedd Oes yr Efydd ymlaen, a bod "
        "Llanymynech yn ffynhonnell bwysig o gopr, sinc a phlwm o Oes yr Haearn hyd y cyfnod Rhufeinig.[[cite:llyh-atlas]]",
        "Roedd ôl y gwaith hwnnw ym mhob man ar ben y bryn ar un adeg. Cyn gosod y cwrs golff, gellid gweld o leiaf ddeg siafft, "
        "gyda llawer o byllau bas a thomenni rwbel, ac mae hen adroddiadau’n sôn am aelwydydd toddi bach a phentyrrau o wastraff "
        "ar ben y bryn.[[cite:llyh-cpat]] Dilynodd y mwynwyr y gwythiennau dan ddaear mewn tair prif set o weithfeydd. Un "
        "ohonynt yw’r Ogof.[[cite:llyh-cpat]]",
        "## Muriau’r Gaer",
        "Mae’r gaer yn cynnwys holl hanner deheuol y bryn, hirgrwn tua 1,200 llathen o’r gogledd-ddwyrain i’r de-orllewin a 700 "
        "llathen ar draws.[[cite:llyh-coflein]] Ar y de a’r gorllewin mae’r bryn yn disgyn yn llethrau serth a chlogwyni, ac yno "
        "roedd un rhagfur isel yn ddigon. Ar y gogledd a’r dwyrain, lle mae’r tir yn haws, cododd y Brythoniaid ddau ac mewn "
        "mannau dri rhagfur â ffosydd, am tua 330 llathen.[[cite:llyh-atlas]] Tua chanol yr ochr ogleddol roedd porth a phennau’r "
        "rhagfur wedi’u troi i mewn i wneud tramwyfa, a safai porth arall o’r un math ar y gogledd-ddwyrain, tua 380 llathen i "
        "ffwrdd.[[cite:llyh-musson]] Mae ffynnon yn tarddu y tu mewn i’r muriau.[[cite:llyh-atlas]]",
        "Er ei maint, prin yr oedd y gaer yn hysbys tan y 1920au. Dim ond y cloddiau triphlyg ar draws y pant ar y gogledd a "
        "nodasai’r Arolwg Ordnans fel gwersyll. Yn 1926 cerddodd Cyril Fox a W. J. Hemp y bryn a dangos bod y ffin rhwng Lloegr a "
        "Chymru ar y gogledd a’r dwyrain yn dilyn, bron yn union, yr hyn a oedd ‘yn ddiau’n llinell fewnol yr "
        "amddiffynfeydd’.[[cite:llyh-foxhemp]] Roedd ffin y ddwy wlad wedi’i gosod ar hyd rhagfur caer Frythonig.",
        "## Pwy a Gododd y Gaer, a Phryd?",
        "Mae llawer o’r bryn wedi’i newid gan chwareli, tai a’r cwrs golff, felly ni chafodd y gaer gloddiad mawr erioed. Daw ei "
        "dyddiad o wylio a chofnodi bob tro yr agorwyd y tir.[[cite:llyh-atlas]] Daeth y cyfle pwysicaf ym Mawrth ac Ebrill 1981, "
        "pan dorrwyd ffos ar gyfer pibellau cronfa ddŵr newydd tua’r gogledd-ddwyrain dan y ffordd at y clwb golff, drwy’r "
        "amddiffynfeydd ar y dwyrain.[[cite:llyh-musson]] Cofnododd Christopher Musson yr hyn a ddangosodd: y clawdd mewnol, o "
        "rwbel calchfaen rhydd ag wyneb syth yn y cefn, a thu ôl iddo aelwyd ar ffurf powlen a phwll gerllaw.[[cite:llyh-musson,llyh-atlas]]",
        "Rhoddodd siarcol o’r ddau ddyddiadau radiocarbon. Daeth y pwll allan rhwng 363 a 119 CC, a’r aelwyd rhwng 162 CC a 53 "
        "OC.[[cite:llyh-musson]] Mae’r dyddiadau hyn yn dangos bod y gaer eisoes yn sefyll cyn tua diwedd yr ail ganrif CC.[[cite:llyh-musson]] "
        "Ychwanega’r Comisiwn Brenhinol fod cloddiadau bach y tu mewn i’r gaer yn awgrymu gweithgarwch o’r bedwaredd ganrif CC o "
        "leiaf.[[cite:llyh-coflein]] Yr adeiladwyr oedd Brythoniaid gororau Hafren, y bobl a ddaliai’r bryniau hyn cyn Rhufain.",
        "## Gofaint Copr Oes yr Haearn",
        "Nid i goginio yr oedd yr aelwyd a’r pwll. Ynddynt roedd darnau o slag gwydrog, yn fyrlymog ar eu pennau, a darnau bach o "
        "aloi copr wedi rhydu, yn fwyaf oll ar y gwaelod un.[[cite:llyh-musson]] Astudiodd y metelegydd Peter Northover hwy. Cafodd "
        "arwyddion proses a wnaed mewn crwsiblau â chopr neu aloion copr, gan ddefnyddio copr crai a wnaed o fwynau Llanymynech ei "
        "hun, yn gyfoethog mewn sinc.[[cite:llyh-musson]] Fe’i rhoddwyd yn syml gan yr ymddiriedolaeth a gofnododd y mwyngloddiau: "
        "aelwydydd gwaith metel oedd y rhain i ailweithio copr tawdd y bryn, yn yr ail ganrif neu’r ganrif gyntaf CC.[[cite:llyh-cpat]]",
        "Mae nod ei hun ar gopr Llanymynech, patrwm o arsenig a sinc ymhlith ei amhureddau, ac olrheiniodd Northover fetel â’r "
        "patrwm hwnnw ymhell o’r bryn. Roedd darn o gopr o wneuthuriad tebyg iawn wedi dod o haenau Oes yr Haearn ym Maiden "
        "Castle yn Dorset, ac ymddangosai gwastraff metel o fryngaer Croft Ambrey yn Swydd Henffordd o’r un math.[[cite:llyh-musson]] "
        "Cododd y sinc yn y mwyn hyd yn oed y posibilrwydd fod pres, aloi euraid copr a sinc, yn cael ei wneud yma, er nad oedd y "
        "dystiolaeth yn sicr.[[cite:llyh-musson,llyh-atlas]] Y naill ffordd neu’r llall, roedd gofaint Llanymynech yn gweithio metel "
        "o’u bryn eu hunain a deithiai drwy Brydain.",
        "## Yr Ogof",
        "Mae’r Ogof y tu mewn i’r gaer. Ogof fawr yw ei mynedfa, ac ohoni mae orielau cul yn troelli i siambrau bach, wedi’u torri "
        "â llaw ar hyd gwythiennau’r mwyn. Lledwyd llawer o’r gweithfeydd cul cynharaf yn ddiweddarach, ac mae pentyrrau o graig "
        "wastraff a osodwyd gan y mwynwyr wedi troi’n garreg gydag amser.[[cite:llyh-cpat]] Suddwyd siafft i ganol y gweithfeydd "
        "yn 1823, pan ddaeth y mwynwyr yn ôl am ragor o gopr.[[cite:llyh-cpat]]",
        "Am ddau gan mlynedd galwyd yr Ogof yn fwynglawdd Rhufeinig.[[cite:llyh-ogof]] Pan ymwelodd Grŵp Ymchwil y Mwyngloddiau "
        "Cynnar â hi ym Mawrth 1992, ni chawsant brawf o fwynglawdd cynhanesyddol, ond credent fod iddi nodweddion gwaith "
        "Rhufeinig ac efallai’n union cyn-Rufeinig.[[cite:llyh-cpat]] Yna, ym Medi 2021, torrodd yr un grŵp adrannau bach drwy "
        "lawr y tramwyfeydd mynediad a dyddio’r siarcol ynddynt. Dangosodd y dyddiadau fwyngloddio yng nghanol neu ddiwedd Oes yr "
        "Haearn yn y rhan a elwir Siambr yr Ên (Mandible Chamber), ac ailweithio rhannau o’r dramwyfa fynediad yn yr oesoedd "
        "canol cynnar.[[cite:llyh-ogof]]",
        "Felly mwynglawdd y Brythoniaid oedd yr Ogof yn gyntaf, a weithiwyd yn y canrifoedd pan safai’r gaer uwch ei ben. Ni chafodd "
        "astudiaeth 2021 unrhyw arwydd i’r Rhufeiniaid ei gloddio o gwbl.[[cite:llyh-ogof]]",
        "## Y Mwynwyr yn Dod yn Ôl",
        "Nid anghofiwyd copr y bryn erioed. Yng nghanol y bedwaredd ganrif ar bymtheg gweithiwyd yr hen fwynglawdd eto gan "
        "Walter Eddy o’r Fron, a werthodd tua 500 tunnell o fwyn o weithfeydd a oedd, fel y dywedodd awdur yn y cylchgrawn "
        "Wales yn 1896, ‘mewn hen Ogo’.[[cite:llyh-wales]] Wrth i’w ddynion glirio’r tramwyfeydd cawsant ddarnau arian o "
        "deyrnasiad yr ymerawdwr Vespasian, a phan dorasant ffos wrth droed yr ogof daethant ar draws dau ysgerbwd dynol â "
        "gwrthrych efydd wrth eu hymyl.[[cite:llyh-wales]]",
        "Gadawodd y mwynwyr diweddarach hynny eu hôl eu hunain. Heblaw’r Ogof mae dwy brif set arall o weithfeydd dan y bryn, "
        "Cyfres y Pydewau a Chyfres y Winsh, wedi’u cysylltu gan lefelau hir, ac mae twnnel yn rhedeg rhwng y ddwy chwarel "
        "fawr. Dywedir bod lefel yn agor yn wyneb y clogwyn gorllewinol, lle na ellir ei chyrraedd ond ar raffau.[[cite:llyh-cpat]] "
        "Dan y cwrs golff a’r gaer, mae’r bryn fel crwybr wedi dros ddwy fil o flynyddoedd o gloddio am ei fetel.",
        "## Ysgerbydau, Darnau Arian a Bwyell Ryfel",
        "Peth arall oedd yr hyn a wnaeth y Rhufeiniaid â’r Ogof. Mae ei thramwyfeydd wedi rhoi celciau arian Rhufeinig a "
        "chladdedigaethau o’r ail i’r bedwaredd ganrif OC.[[cite:llyh-ogof]] Daliai un celc 33 darn arian o 30 CC hyd 161 OC.[[cite:llyh-atlas]] "
        "Cyrhaeddai celciau eraill a gafwyd ger y mwyngloddiau ers talwm deulu Cystennin, â darnau mor ddiweddar â Constantius II, "
        "a deyrnasodd o 337 hyd 361 OC.[[cite:llyh-powysland]] Darllenodd ysgolheigion 2021 hyn oll fel ailddefnyddio hen fwynglawdd "
        "i gladdu, i fyw ac i guddio trysor, gan nodi y dewisid lleoedd tanddaearol ym Mhrydain Rufeinig weithiau at ddibenion "
        "defod a chyfrinach.[[cite:llyh-ogof]]",
        "Ysgrifennwyd yr hanes hynaf am y darganfyddiadau hyn yn 1795, mewn disgrifiad o’r plwyf yn y Cambrian Register. Tua "
        "deugain mlynedd ynghynt, meddai, roedd mwynwyr a chwiliai am ragor o gopr wedi cael sawl ysgerbwd yng nghilfachau’r ogof, "
        "yn gorwedd yn eu trefn naturiol. Wrth eu hymyl roedd potiau coginio, lle tân a bwyell fach, a darnau arian Rhufeinig "
        "Antoninus a Faustina. Gwisgai un o’r meirw freichled o fwclis gwydr am ei arddwrn chwith ac roedd bwyell ryfel wrth ei "
        "ochr.[[cite:llyh-register]] Erbyn 1795 dim ond un glain gwydr ac un darn arian copr y gellid eu cael o hyd yn y plwyf.[[cite:llyh-register]] "
        "Darganfyddiad arall, a wnaed gan fwynwyr yn torri ffos ger yr Ogo, oedd bwyell efydd yn gorwedd dair troedfedd i lawr wrth "
        "ymyl dau ysgerbwd a osodwyd ochr yn ochr.[[cite:llyh-powysland]]",
        "## Y Telynor yn yr Ogo",
        "Mae ogof fel hon yn casglu storïau, ac mae gan yr Ogof lawer. Dywedodd awdur 1795 fod gan y bobl o gwmpas y bryn lu o "
        "chwedlau tylwyth teg amdani, a chan mlynedd yn ddiweddarach dywedid o hyd fod yr Ogo wedi bod yn enwog ers tro fel "
        "cartref y tylwyth teg.[[cite:llyh-register,llyh-byegones]] Dywedid hefyd fod tramwyfa’n rhedeg dan y ddaear o’r Ogo at "
        "dafarn y Lion ac at eglwys Llanymynech.[[cite:llyh-byegones]]",
        "Stori’r telynor yw’r enwocaf. Clywodd y llên-gwerinwr Elias Owen hi’n fachgen. Aeth telynor i’r Ogo â’i delyn, a "
        "gwrandawodd y bobl uwchben y ddaear, ac o’r ddaear daeth sŵn ei ganu. Clywsant y dôn a’i chanu gydag ef, a phan "
        "dawsant hwy, tawodd y delyn hefyd. Ond ni ddaeth y telynor allan fyth. Aeth ar goll, meddir, yn nhroeon diddiwedd y "
        "mwynglawdd.[[cite:llyh-byegones]] Ychwanega Atlas y Bryngaerau fod gan y bryn ei gysylltiad ei hun â Charadog yn llên "
        "gwerin y gororau, fel cynifer o fryniau cryf y wlad hon.[[cite:llyh-atlas]]",
        "## Clawdd Offa a’r Ffin",
        "Ymhell wedi i’r gaer wagio, aeth y bryn yn ffin. Pan godwyd y clawdd mawr a elwir Clawdd Offa ar hyd ymyl Powys, "
        "cymerodd ei wneuthurwyr ragfur isel y gaer ar y gorllewin a’r de-orllewin i’w llinell.[[cite:llyh-coflein,llyh-atlas]] "
        "Olrheiniodd Fox a Hemp ef ar hyd ymyl y clogwyn ar y de-orllewin, yn gadael y bryn hanner ffordd ar hyd ei wyneb "
        "deheuol.[[cite:llyh-foxhemp]] Heddiw mae Llwybr Clawdd Offa’n dilyn yr un ymyl, ac mae’r ffin genedlaethol yn dal i redeg "
        "o gwmpas y rhagfur mewnol ar y gogledd a’r dwyrain, fel bod y gaer yn rhannol ym Mhowys ac yn rhannol yn Swydd Amwythig.[[cite:llyh-atlas]]",
        "Cafodd Fox a Hemp ail waith ar yr un bryn. Ar Graig Blodwel, pen gogleddol y calchfaen, mae un clawdd a ffos yn rhedeg "
        "am 300 llathen wrth ochr y clogwyn gorllewinol serth, a’u pennau wedi’u troi’n ôl i gwrdd â’r ymyl, gwrthglawdd sy’n "
        "torri ymaith y darn olaf o’r tir uchel.[[cite:llyh-foxhemp]] I’r gogledd ohono, daw’r Clawdd i fyny Bryn Llynclys ar "
        "hyd y llethr gorllewinol a dod i ben 600 llathen cyn cyrraedd y gwrthglawdd, ac nid oes ôl clawdd yn llenwi’r bwlch. "
        "Y clogwyni a hen amddiffynfeydd Brythonig y bryn a wnâi’r gwaith yno yn lle hynny.[[cite:llyh-foxhemp]]",
        "I lawr yn nyffryn Tanad islaw, arweiniodd olion cnydau a dynnwyd o’r awyr yn 1976 at sawl tymor o gloddio yn Abertanat. "
        "Y tu mewn i loc bach cafodd y cloddwyr dyllau pyst adeiladau hir wedi’u gosod fel barics, ond dim darganfyddiad sy’n "
        "sicr Rufeinig, ac mae’r cwestiynau yno’n dal yn agored.[[cite:llyh-coflein]] Mae’r Comisiwn Brenhinol yn cysylltu’r "
        "fryngaer â gwaith milwrol Rhufeinig yn y dyffryn yn Abertanat a Chlawdd Coch.[[cite:llyh-coflein]] Hawliwyd Clawdd Coch ers "
        "tro fel Mediolanum, tref Rufeinig yr hen lyfrau ffyrdd, er na chafodd awdur yn y Montgomeryshire Collections yn y "
        "1930au ‘yr un briwsionyn o dystiolaeth’ am orsaf Rufeinig yno yn ei ddydd ef.[[cite:llyh-powysland]]",
        "## Bryn Llanymynech Heddiw",
        "Torrodd chwareli’n ddwfn i’r bryn yn y canrifoedd diweddarach, ac mae cwrs golff yn gorchuddio llawer o’r "
        "tu mewn erbyn hyn, â thai a gerddi ar y gogledd-ddwyrain.[[cite:llyh-atlas]] Eto gellir dilyn y rhagfuriau ar y gogledd a’r "
        "dwyrain o hyd, mae llwybrau cyhoeddus yn croesi’r bryn, ac mae Llwybr Clawdd Offa’n rhedeg ar hyd ei glogwyni "
        "gorllewinol.[[cite:llyh-atlas]] Mae’r Ogof y tu mewn i’r gaer, a’i "
        "mynedfa ymhlith hen weithfeydd pen y bryn.[[cite:llyh-cpat]]",
        "Mae Bryn Llanymynech yn adrodd stori’r Brythoniaid fel gweithwyr metel. Ar y bryn ffin hwn codasant un o gaerau mwyaf "
        "Prydain, cloddio copr o’r graig o dan eu muriau eu hunain, a’i doddi mewn aelwydydd y cyrhaeddodd eu metel cyn belled â "
        "Dorset. Daeth Rhufain a defnyddio’u mwynglawdd fel bedd a thrysorfa, gosodwyd ffin dwy wlad ar hyd eu rhagfur, a "
        "chadwodd pobl y bryn gof am y lle mewn storïau am y tylwyth teg a thelynor coll. Mae’r graig a’i gwnaeth yn gyfoethog yno "
        "o hyd, a’r muriau hefyd.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-copper-kingdom.html | Teyrnas y Copr",
        "-> place-orme.html | Mwyngloddiau copr y Gogarth",
        "-> place-offasdyke.html | Clawdd Offa",
        "-> place-breiddin.html | Y Breiddin: y fryngaer uwchben Hafren",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: y fryngaer a gynlluniwyd",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
    ],
)
