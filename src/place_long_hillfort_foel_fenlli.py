"""Foel Fenlli, the Clwydian Range: the great hillfort on the summit above Ruthin, named for Benlli, the king of Iâl whose
stronghold, in the Historia Brittonum, shut its gate on St Germanus and was burned by fire from heaven, so that his
servant Cadell became the founder of the royal house of Powys. A ten-minute hillfort page (batch 1 of 14 December 2026,
writer "a"). Same format as src/place_long.py; the place id is "foel-fenlli", so the page is place-foel-fenlli.html.

Sources read 14 Dec 2026 (prefix ffen-): Coflein (RCAHMW) 96522, read in the browser on the PC; Willoughby Gardner,
'The ancient hill fort on Moel Fenlli, Denbighshire', Archaeologia Cambrensis 7th series 1 (1921), 237-52, read as page
snippets on Welsh Journals (no plain text is offered for those pages); the Historia Brittonum, chapters 32-35, in J. A.
Giles's translation (Project Gutenberg 1972); G. Guilbert, Internet Archaeology 48 (2018), sections 2.1 and 2.2, on the
diggings of 1849; J. Forde-Johnston, 'The hill-forts of the Clwyds', Archaeologia Cambrensis 114 (1965), and the note on
a stone hammer from Moel Fenlli, Archaeologia Cambrensis 1884, both as Welsh Journals snippets. House rules: Benlli is a
king (EDITORIAL.md, "Kings are kings"); the Historia Brittonum is an early chronicle, told in its own words; Germanus is
Garmon; no doubt words; miles."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"

CITES["ffen-coflein"] = src(
    "Coflein 96522", "Coflein 96522", "Foel Fenlli Hillfort (NPRN 96522)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), 15 September 2008",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), 15 Medi 2008",
    "A vast 9.8 ha hillfort crowns the summit of Foel Fenlli, overlooking the Vale of Clwyd; roughly 480 m east-west by "
    "74-280 m; its eastern end on the summit and the rest draped across the upper western slopes; two or three lines of great "
    "ramparts and ditches, above headlong slopes except on the east, once crowned by timber-framed breastworks; a single "
    "west-facing entrance, an elaborate inturned structure with outworks; a quarry ditch inside the inner rampart; a 16 m "
    "round cairn of the Bronze Age on the summit and a spring in the hollow below it; as many as 40 circular building "
    "platforms noted by CPAT, which would have carried great thatched roundhouses; a hoard of at least 1,500 late Roman coins "
    "found after a fire in 1816 and more in 1847 (Archaeologia Cambrensis 1847, 108-11); ‘diggings’ in 1849-50 produced Roman "
    "pottery including samian; Iron Age and Roman.",
    "Mae bryngaer enfawr 9.8 ha yn coroni copa Moel Fenlli, yn edrych dros Ddyffryn Clwyd; tua 480 m o’r dwyrain i’r gorllewin "
    "wrth 74-280 m; ei phen dwyreiniol ar y copa a’r gweddill dros y llethrau gorllewinol uchaf; dwy neu dair llinell o "
    "ragfuriau a ffosydd mawr, uwchben llethrau serth ond ar y dwyrain, a chanllawiau â fframwaith pren arnynt ar un adeg; un "
    "fynedfa tua’r gorllewin, adeiladwaith cywrain wedi’i droi i mewn â gwrthgloddiau; ffos chwarel y tu mewn i’r rhagfur "
    "mewnol; carnedd gron 16 m o Oes yr Efydd ar y copa a ffynnon yn y pant islaw; cymaint â 40 o lwyfannau adeiladau crwn a "
    "nodwyd gan YAC-P, a fyddai’n dal tai crwn mawr â tho gwellt; celc o 1,500 o leiaf o ddarnau arian Rhufeinig diweddar a "
    "gafwyd ar ôl tân yn 1816 a rhagor yn 1847 (Archaeologia Cambrensis 1847, 108-11); rhoddodd ‘cloddio’ yn 1849-50 "
    "grochenwaith Rhufeinig gan gynnwys samian; Oes yr Haearn a Rhufeinig.",
    url="https://coflein.gov.uk/en/site/96522")

CITES["ffen-gardner"] = src(
    "Gardner, Arch. Camb. 1921", "Gardner, Arch. Camb. 1921", "The ancient hill fort on Moel Fenlli, Denbighshire",
    "Willoughby Gardner, Archaeologia Cambrensis 7th series vol. 1 (1921), 237-52; Welsh Journals, National Library of Wales",
    "Willoughby Gardner, Archaeologia Cambrensis 7fed gyfres cyf. 1 (1921), 237-52; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Moel Fenlli is an oval hill 1,676 ft high, 2 miles south of Moel Famma, between the passes of Bwlch Pen Barras (1,160 "
    "ft) to the north and Bwlch Crug-glas to the south; ‘fortified with no mean engineering skill’; the upper rampart incurved "
    "either side of the west entrance, approached by a zig-zag roadway; no stone huts visible in the heather, the dwellings "
    "probably of wood or wattle and daub; ‘an excellent water supply’ from a spring near the centre; Camden called it "
    "‘Moi-Venlleh’ with ‘a military fence or rampire, and a very clear spring’; Pennant described it in 1778 and Lewis in "
    "1833; in 1849 Judge Wynne Ffoulkes and the Rev. John Williams (ab Ithel) dug cuttings round the inside of the rampart "
    "and found Roman pottery, Roman glass, objects of iron, brass and lead, hammer stones, whetstones, a palette of soft "
    "stone and flint flakes, with samian including a form 37 bowl dated AD 90-110; Pennant records abundance of denarii in "
    "Llanferres; in July 1816 a heather fire on the hill was followed by finds of coins by the farmer of Bryn Saeson Uchaf on "
    "the north-east side, about a hundred, three-quarters sold and lost; those that reached Joseph Ablett of Llanbedr Hall "
    "(Arch. Camb. 1847, 108-11) include an aureus of Nero (AD 54-68), a denarius probably of Antoninus Pius and coins of the "
    "house of Constantine of AD 330-350 minted at Trier, Lyons and Arles; the gold coin of Nero ‘more likely to have been "
    "dropped by a Roman soldier’ of an early expedition; the hill named for Benlli, ‘a king of Powys (which included Ial) in "
    "the fifth century’; the Historia Brittonum story quoted; the name Moel Fenlli is unique; Llanarmon-yn-Iâl and its well, "
    "Ffynnon Armon, bear the name of Garmon, with an image of Germanus in the church in 1535 and, says Leland about 1540, a "
    "‘greate Pilgremage and Offering to S. Armon’; the grave of ‘Beli son of Benlli Gawr’ in the Englynion y Beddau on "
    "Nerquis mountain; the royal house of Powys descended from Cadell; a late local version, in the poetry of a 16th-century "
    "bard, gives Benlli’s end to St Cynhafal of Llangynhafal; inhabited by a native population from about AD 100, the "
    "occupation ending suddenly about the middle of the fifth century.",
    "Bryn hirgrwn 1,676 troedfedd o uchder yw Moel Fenlli, 2 filltir i’r de o Foel Famau, rhwng bylchau Bwlch Pen Barras (1,160 "
    "troedfedd) i’r gogledd a Bwlch Crug-glas i’r de; wedi’i chaeru â chryn fedr peirianyddol; y rhagfur uchaf wedi’i droi i "
    "mewn o boptu’r fynedfa orllewinol, a ffordd igam-ogam ati; dim cytiau cerrig i’w gweld yn y grug, y tai o bren neu "
    "blethwaith a chlai yn ôl pob tebyg; cyflenwad dŵr rhagorol o ffynnon ger y canol; galwodd Camden hi’n ‘Moi-Venlleh’ â "
    "rhagfur milwrol a ffynnon glir iawn; disgrifiodd Pennant hi yn 1778 a Lewis yn 1833; yn 1849 cloddiodd y Barnwr Wynne "
    "Ffoulkes a’r Parch. John Williams (ab Ithel) o gwmpas tu mewn y rhagfur a chael crochenwaith Rhufeinig, gwydr Rhufeinig, "
    "gwrthrychau haearn, pres a phlwm, cerrig morthwyl, hogfeini, palet o garreg feddal a naddion fflint, â samian gan "
    "gynnwys powlen ffurf 37 o 90-110 OC; cofnoda Pennant ddigonedd o ddenarii yn Llanferres; ym mis Gorffennaf 1816 dilynwyd "
    "tân grug ar y bryn gan ddarganfod darnau arian gan ffermwr Bryn Saeson Uchaf ar yr ochr ogledd-ddwyreiniol, tua chant, "
    "tri chwarter wedi’u gwerthu a’u colli; mae’r rhai a ddaeth i Joseph Ablett o Neuadd Llanbedr (Arch. Camb. 1847, 108-11) yn "
    "cynnwys aureus Nero (54-68 OC), denarius Antoninus Pius yn ôl pob tebyg a darnau teulu Cystennin o 330-350 OC a fathwyd "
    "yn Trier, Lyon ac Arles; darn aur Nero ‘yn fwy tebygol o fod wedi’i ollwng gan filwr Rhufeinig’ ar ymgyrch gynnar; y bryn "
    "wedi’i enwi ar ôl Benlli, brenin Powys (a gynhwysai Iâl) yn y bumed ganrif; dyfynnir stori’r Historia Brittonum; mae’r "
    "enw Moel Fenlli yn unigryw; mae Llanarmon-yn-Iâl a’i ffynnon, Ffynnon Armon, yn dwyn enw Garmon, â delw o Garmon yn yr "
    "eglwys yn 1535 ac, medd Leland tua 1540, bererindod ac offrwm mawr i Sant Armon; bedd ‘Beli fab Benlli Gawr’ yn Englynion "
    "y Beddau ar fynydd Nercwys; tarddodd teulu brenhinol Powys o Gadell; mae fersiwn leol ddiweddar, ym marddoniaeth bardd o’r "
    "16eg ganrif, yn rhoi diwedd Benlli i Sant Cynhafal o Langynhafal; pobl frodorol yn byw yno o tua 100 OC, a’r byw’n dod i "
    "ben yn sydyn tua chanol y bumed ganrif.",
    url=_WJ + "4718179/4729445/268")

CITES["ffen-hb"] = src(
    "Historia Brittonum 32-35", "Historia Brittonum 32-35", "Historia Brittonum (History of the Britons), chapters 32-35",
    "The early chronicle of the Britons, compiled about AD 829-830; translated by J. A. Giles; Project Gutenberg",
    "Cronicl cynnar y Brythoniaid, a luniwyd tua 829-830 OC; cyfieithiad Saesneg J. A. Giles; Project Gutenberg",
    "‘At that time St. Germanus, distinguished for his numerous virtues, came to preach in Britain’; he went to the gate of "
    "the city of a king named Benlli, who answered that ‘although they remained there a year, they should not enter the "
    "city’; one of the king’s servants took them into his house and killed his only calf for them, and Germanus told them "
    "not to break a bone of it, and in the morning it stood alive beside its mother; a man who came out was baptised and "
    "then put to death, for ‘whoever was not at his labour before sun-rising should be beheaded in the citadel’; Germanus "
    "told the servant to bring his family out, and he brought out his nine sons; ‘early in the night, fire fell from heaven, "
    "and burned the city, together with all those who were with the tyrant, so that not one escaped; and that citadel has "
    "never been rebuilt even to this day’; Germanus blessed the servant, ‘a king shall not be wanting of thy seed for ever’; "
    "his name was Catel Drunlue (Cadell Ddyrnllug), ‘from a servant he became a king: all his sons were kings, and from their "
    "offspring the whole country of Powys has been governed to this day’.",
    "‘Bryd hynny daeth Sant Garmon, a oedd yn nodedig am ei rinweddau lu, i bregethu ym Mhrydain’; aeth at borth dinas brenin "
    "o’r enw Benlli, a atebodd na chaent fynd i mewn i’r ddinas er iddynt aros yno flwyddyn; cymerodd un o weision y brenin "
    "hwy i’w dŷ a lladd ei unig lo iddynt, a dywedodd Garmon wrthynt am beidio â thorri asgwrn ohono, a’r bore wedyn safai’n "
    "fyw wrth ochr ei fam; bedyddiwyd gŵr a ddaeth allan a’i ladd wedyn, oherwydd y gyfraith oedd y torrid pen pwy bynnag nad "
    "oedd wrth ei waith cyn codiad haul yn y gaer; dywedodd Garmon wrth y gwas am ddod â’i deulu allan, a daeth â’i naw mab "
    "allan; ‘yn gynnar yn y nos, syrthiodd tân o’r nef, a llosgi’r ddinas, gyda phawb a oedd gyda’r teyrn, fel na ddihangodd "
    "neb; ac ni ailgodwyd y gaer honno hyd y dydd hwn’; bendithiodd Garmon y gwas, ‘ni bydd brenin yn eisiau o’th had byth’; "
    "ei enw oedd Cadell Ddyrnllug, ‘o was daeth yn frenin: brenhinoedd oedd ei feibion i gyd, ac o’u hiliogaeth y llywodraethwyd "
    "holl wlad Powys hyd y dydd hwn’.",
    url="https://www.gutenberg.org/ebooks/1972")

CITES["ffen-guilbert"] = src(
    "Internet Archaeology 48, 2018", "Internet Archaeology 48, 2018", "Historical Excavation and Survey of Hillforts in Wales: some critical issues",
    "Graeme Guilbert, Internet Archaeology 48 (2018), sections 2.1 and 2.2", "Graeme Guilbert, Internet Archaeology 48 (2018), adrannau 2.1 a 2.2",
    "In 1849 Ffoulkes orchestrated ‘diggings’ on three of the six fine hillforts of the Clwydian Range; at Moel Fenlli he made "
    "rudimentary stratigraphical observations, distinguishing the secondary status of an entrance, and claimed a sherd of "
    "‘white pottery’, presumed Roman, ‘just under the rampart’, which should be taken with caution; his fieldwork gave the "
    "first useful plans of these ‘Clwydian camps’, among the earliest made of any hillfort in Wales (Archaeologia Cambrensis "
    "1850, the plan of the ‘ancient camp on Moel Fenlli’); the ‘astute Ffoulkes’ had spotted, but not recorded, platforms "
    "inside Moel Fenlli, half a century before such platforms were recognised elsewhere as the sites of houses.",
    "Yn 1849 trefnodd Ffoulkes ‘gloddio’ ar dair o chwe bryngaer wych Bryniau Clwyd; ym Moel Fenlli gwnaeth sylwadau elfennol ar "
    "yr haenau, gan wahaniaethu mynedfa ddiweddarach, a honnodd ddarn o ‘grochenwaith gwyn’, Rhufeinig yn ôl y dyb, ‘yn union "
    "dan y rhagfur’, y dylid ei dderbyn yn ofalus; rhoddodd ei waith maes y cynlluniau defnyddiol cyntaf o’r ‘gwersylloedd "
    "Clwydaidd’ hyn, ymhlith y cynharaf a wnaed o unrhyw fryngaer yng Nghymru (Archaeologia Cambrensis 1850, cynllun yr ‘hen "
    "wersyll ar Foel Fenlli’); roedd y ‘Ffoulkes craff’ wedi sylwi, ond heb gofnodi, ar lwyfannau y tu mewn i Foel Fenlli, "
    "hanner canrif cyn i lwyfannau o’r fath gael eu hadnabod mewn mannau eraill fel safleoedd tai.",
    url="https://intarch.ac.uk/journal/issue48/3/2-1.html")

CITES["ffen-clwyds"] = src(
    "Forde-Johnston, Arch. Camb. 1965", "Forde-Johnston, Arch. Camb. 1965", "The hill-forts of the Clwyds",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78; Welsh Journals, National Library of Wales",
    "J. Forde-Johnston, Archaeologia Cambrensis 114 (1965), 146-78; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In north-east Wales the Clwydian Range, about twenty miles long from Dyserth to Llandegla, is the setting for ‘a notable "
    "string of hill-forts’; five of the six sites lie in the central eight-mile sector between Moel y Gaer (Bodfari) and Foel "
    "Fenlli; Foel Fenlli stands on the southern side of the Pen-Barras pass, which rises to over 1,100 ft immediately below "
    "the site.",
    "Yng ngogledd-ddwyrain Cymru mae Bryniau Clwyd, tua ugain milltir o hyd o Ddyserth i Landegla, yn gartref i ‘res nodedig o "
    "fryngaerau’; mae pump o’r chwe safle yn y darn canol wyth milltir rhwng Moel y Gaer (Bodfari) a Moel Fenlli; saif Moel "
    "Fenlli ar ochr ddeheuol bwlch Pen Barras, sy’n codi i dros 1,100 troedfedd yn union islaw’r safle.",
    url=_WJ + "4718179/4744556/157")

CITES["ffen-1884"] = src(
    "Arch. Camb. 1884", "Arch. Camb. 1884", "Stone hammer from Moel Fenlli",
    "Archaeologia Cambrensis, fifth series vol. I no. IV, October 1884; Welsh Journals, National Library of Wales",
    "Archaeologia Cambrensis, pumed gyfres cyf. I rhif IV, Hydref 1884; Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "In the excavations, fragments of ‘white Anglo-Roman and red glazed Roman pottery’ were found, with what has been termed a "
    "stone knife and two presumed arrow-heads; a stone hammer dug up in a burial-place near by was in 1850 in the possession "
    "of the Rev. Mr Morris of Ashwell, Hertfordshire; ‘Pennant says Moel Fenlli was one of the posts originally formed by the "
    "Ordovices’.",
    "Yn y cloddio cafwyd darnau o grochenwaith Rhufeinig gwyn a choch gwydrog, gyda’r hyn a alwyd yn gyllell garreg a dau ben "
    "saeth tybiedig; roedd morthwyl carreg a gloddiwyd mewn man claddu gerllaw ym meddiant y Parch. Mr Morris o Ashwell, Swydd "
    "Hertford, yn 1850; ‘dywed Pennant fod Moel Fenlli yn un o’r gwarchodfeydd a ffurfiwyd gyntaf gan yr Ordofigiaid’.",
    url=_WJ + "2919943/3006194/62")


LONG["foel-fenlli"] = dict(
    en=[
        "Foel Fenlli is the great rounded hill that stands over Ruthin on the eastern side of the Vale of Clwyd, high in the "
        "Clwydian Range, and its whole summit is ringed by a vast hillfort: about 24 "
        "acres inside two or three lines of ramparts.[[cite:ffen-coflein,ffen-gardner]] It carries the name of a king. The "
        "hill is Moel Fenlli, Benlli’s hill, and the early chronicle of the Britons tells how Benlli’s stronghold shut its gate "
        "on St Garmon, how fire fell on it in the night, and how a servant who sheltered the saint became the father of the "
        "kings of Powys.[[cite:ffen-hb,ffen-gardner]] This page sets out what the ground and the old writings each tell.",
        "|| Where | The summit of Foel Fenlli, Clwydian Range, about three miles east of Ruthin, Denbighshire[[cite:ffen-coflein,ffen-gardner]]",
        "|| Height | 1,676 feet (511 metres), between the passes of Bwlch Pen Barras and Bwlch Crug-glas[[cite:ffen-gardner]]",
        "|| Size | About 24 acres, some 525 yards from east to west[[cite:ffen-coflein]]",
        "|| Defences | Two or three great ramparts and ditches; one inturned gateway on the west[[cite:ffen-coflein]]",
        "|| Finds | Roman pottery and glass, a gold coin of Nero, late Roman coin hoards[[cite:ffen-gardner,ffen-coflein]]",
        "|| Tradition | The stronghold of King Benlli, burned in the days of St Garmon (Historia Brittonum)[[cite:ffen-hb,ffen-gardner]]",
        "## A Fort Crowning the Range",
        "The Clwydian Range runs for about twenty miles along the eastern edge of the Vale of Clwyd, from Dyserth in the north "
        "to Llandegla in the south, and along its tops stands ‘a notable string of hill-forts’.[[cite:ffen-clwyds]] Five of the "
        "six lie close together in the middle eight miles of the range, from Moel y Gaer above Bodfari to Foel Fenlli at the "
        "southern end.[[cite:ffen-clwyds]] Foel Fenlli is an oval hill two miles south of Moel Famau, the highest of the range. "
        "To its north the road from Ruthin to Mold crosses the hills by Bwlch Pen Barras, at about 1,160 feet, and to its south "
        "lies the pass of Bwlch Crug-glas.[[cite:ffen-gardner,ffen-clwyds]] Whoever held the hill watched both ways across the range.",
        "The fort is large and irregular, about 525 yards from east to west and between 80 and 300 yards across. Its eastern end "
        "sits on the summit itself, and the rest is spread over the gentler slopes below it on the west.[[cite:ffen-coflein]] On "
        "the very top stands a round cairn about 52 feet across, a burial mound of the Bronze Age, so the summit was a sacred "
        "place long before it was a fortress.[[cite:ffen-coflein]]",
        "## Walls Built with Skill",
        "Willoughby Gardner, who described the fort in Archaeologia Cambrensis in 1921, wrote that the hill had "
        "been ‘fortified with no mean engineering skill and knowledge’.[[cite:ffen-gardner]] Two or three lines of great "
        "ramparts and ditches run round it, above steep slopes on every side except the east, where the ground is easier. The "
        "Royal Commission notes that the ramparts would once have been crowned by breastworks framed with timber. Inside the "
        "inner rampart runs a quarry ditch, where the builders dug the earth and stone to raise it.[[cite:ffen-coflein]]",
        "There was one true gateway, on the west.[[cite:ffen-coflein,ffen-gardner]] It was approached by a zig-zag road climbing "
        "the north-western slope to the top of a spur, where it turned east and rose steeply between gaps in the upper and lower "
        "ramparts. The ends of the upper rampart turn inwards on either side of the passage, in the same way as at the "
        "excavated gateways of Pen y Corddyn and Dinorben.[[cite:ffen-gardner]] Other gaps in the ramparts, including the one where "
        "a track enters on the south, are later.[[cite:ffen-gardner]] Within the walls there is a spring near the centre, ‘an "
        "excellent water supply’ for the people of the fort.[[cite:ffen-gardner,ffen-coflein]]",
        "## The Houses on the Hill",
        "No stone huts can be seen in the heather that covers the hill. Gardner judged that the houses had been built of wood "
        "or of wattle and daub, as at Dinorben.[[cite:ffen-gardner]] Their places have now been found. As many as 40 round "
        "platforms have been recorded inside the fort, levelled into the slope, and each would have carried a great round house "
        "with a thatched roof.[[cite:ffen-coflein]] Some of these platforms were seen as long ago as 1849 by the judge William "
        "Wynne Ffoulkes, fully half a century before such platforms at another Welsh hillfort were recognised as the sites of houses.[[cite:ffen-guilbert]]",
        "## Camden, Pennant and the Antiquaries",
        "Foel Fenlli drew the antiquaries early. William Camden, writing in the reign of Elizabeth I, called it ‘Moi-Venlleh’, "
        "at the top of which is ‘a military fence or rampire, and a very clear spring’.[[cite:ffen-gardner]] Thomas Pennant "
        "described it in 1778.[[cite:ffen-gardner]] He held that Moel Fenlli was one of the strongholds first raised by the "
        "Ordovices, the Britons of north Wales, and he gave a Roman meaning to the name of the pass to the south, which he "
        "linked with the march of Agricola.[[cite:ffen-1884,ffen-gardner]] Samuel Lewis described the fort and its finds again in "
        "his Topographical Dictionary of Wales in 1833.[[cite:ffen-gardner]]",
        "## The Diggings of 1849",
        "In 1849 Wynne Ffoulkes and the Rev. John Williams (ab Ithel), the Cymraeg scholar, "
        "dug on three of the six Clwydian forts, and Foel Fenlli was one of them.[[cite:ffen-gardner,ffen-guilbert]] They cut "
        "trenches in the hollows round the inside of the main rampart. ‘At first many trenches were dug without any result’, "
        "Gardner wrote, ‘but later, success crowned their efforts and relics were found in nearly every cutting.’[[cite:ffen-gardner]]",
        "The finds were plentiful: Roman pottery, Roman glass, objects of iron, brass and lead, hammer stones, whetstones, a "
        "palette of soft stone once taken for a knife, and flakes of flint.[[cite:ffen-gardner,ffen-1884]] Among the pottery were "
        "pieces of fine red samian ware, the tableware of the Roman world. Gardner examined them himself, and one, a decorated "
        "bowl showing a running dog, was dated by Professor Bosanquet to AD 90-110.[[cite:ffen-gardner]] Ffoulkes also drew the "
        "first good plan of the fort, one of the earliest plans made of any hillfort in Wales.[[cite:ffen-guilbert]] He claimed "
        "a sherd of ‘white pottery’ from just under the rampart, which he took to show the age of the fort, but a careful modern "
        "review of the old digs warns that a single sherd from so early a dig cannot carry so much weight.[[cite:ffen-guilbert]]",
        "A short note in Archaeologia Cambrensis in 1884 gathered up what was then known of the finds. Beside the Roman ware, "
        "which it describes as fragments of white pottery and of red glazed Roman pottery, the diggers had found what was "
        "called a stone knife and two pieces taken for arrow-heads.[[cite:ffen-1884]] The same note records a stone hammer dug "
        "up in a burial place near the fort, which by 1850 had passed into the hands of the Rev. Mr Morris of Ashwell in "
        "Hertfordshire, far from the hill where it was found.[[cite:ffen-1884]] With the hammer stones, whetstones and flakes "
        "of flint listed by Gardner, these tools show that the record of Foel Fenlli holds the work of stone as well as the "
        "wares of Rome.[[cite:ffen-gardner,ffen-1884]]",
        "## Gold and Silver from the Heather",
        "Coins were found on the hill before any spade went in. Pennant recorded in the eighteenth century that ‘abundance of "
        "denarii’ had been met with in the neighbourhood, especially in the parish of Llanferres.[[cite:ffen-gardner]] Then, in "
        "July 1816, the heather on Foel Fenlli caught fire, and when the ground was bare, coins came to light.[[cite:ffen-gardner,ffen-coflein]] "
        "The farmer of Bryn Saeson Uchaf in Llanferres gathered about a hundred on his sheep walk on the north-east side of the "
        "hill, and three quarters of them were sold and lost.[[cite:ffen-gardner]] The Royal Commission puts the whole hoard at "
        "no fewer than 1,500 late Roman coins, with more found in 1847.[[cite:ffen-coflein]]",
        "The coins that reached Joseph Ablett of Llanbedr Hall were described in Archaeologia Cambrensis in 1847. They included "
        "a gold coin of the emperor Nero, who reigned from AD 54 to 68, a silver denarius probably of Antoninus Pius, and many "
        "small bronze coins of Constantine the Great and his family, struck between about AD 330 and 350 at Trier, Lyons and "
        "Arles.[[cite:ffen-gardner]] Gardner thought the gold coin of Nero, in good condition, was most likely dropped by a soldier "
        "of one of the first Roman armies to march into north Wales.[[cite:ffen-gardner]]",
        "## Who Lived on Foel Fenlli?",
        "Gardner put the evidence together in 1921. The finds of 1849 showed that the fort was ‘certainly inhabited by a "
        "native population’ by about AD 100, and that the people of the hill were using Roman pottery and glass. The coins ran on "
        "into the fourth century.[[cite:ffen-gardner]] The Royal Commission describes Foel Fenlli as a fort of the Iron Age and "
        "the Roman period, one of those hillforts that ‘often remained in use through the Roman period’.[[cite:ffen-coflein]] "
        "So the Britons who built the ramparts were still living on their hill under Rome, three centuries and more after the "
        "conquest. And Gardner believed they lived there longer still, because of the name of the hill.[[cite:ffen-gardner]]",
        "## Benlli and St Garmon",
        "The Historia Brittonum, the early chronicle of the Britons compiled in the ninth century, tells this story. ‘At that "
        "time St. Germanus, distinguished for his numerous virtues, came to preach in Britain.’[[cite:ffen-hb]] Garmon, as the "
        "Cymry call him, went with his companions to the gate of the city of a king named Benlli, to speak with him. The king "
        "sent back a hard answer: ‘although they remained there a year, they should not enter the city’.[[cite:ffen-hb]]",
        "Evening came on, and the saint had nowhere to go. Then one of the king’s servants came out, bowed before him, and took "
        "him and his companions into his own house. He had nothing but one cow and a calf, and he killed the calf to feed his "
        "guests. Garmon told them not to break a single bone of it, and in the morning the calf was found alive, standing by its "
        "mother.[[cite:ffen-hb]] Garmon went to the gate again, and waited all day. The chronicle says it was the law of that "
        "king that ‘whoever was not at his labour before sun-rising should be beheaded in the citadel’.[[cite:ffen-hb]]",
        "That night Garmon told the servant to take everyone he loved out of the walls. He brought out his nine sons, and they "
        "kept watch and prayed in his house. ‘Early in the night, fire fell from heaven, and burned the city, together with "
        "all those who were with the tyrant, so that not one escaped; and that citadel has never been rebuilt even to this "
        "day.’[[cite:ffen-hb]] Next day the servant and his sons were baptised, and Garmon blessed him: ‘a king shall not be "
        "wanting of thy seed for ever’.[[cite:ffen-hb]]",
        "The servant’s name was Cadell Ddyrnllug. ‘From a servant he became a king: all his sons were kings, and from their "
        "offspring the whole country of Powys has been governed to this day.’[[cite:ffen-hb]] In the Historia Brittonum, then, "
        "the burning of Benlli’s stronghold is the beginning of the royal house of Powys.",
        "## Why Foel Fenlli?",
        "The chronicle does not name the hill, but Gardner set out the reasons that tie the story to Foel Fenlli. First, the "
        "name itself: Moel Fenlli, the hill of Benlli, ‘is unique, occurring nowhere else’, and Benlli was remembered as a "
        "king of Powys, which then took in Iâl, the district below the hill, in the fifth century.[[cite:ffen-gardner]] Second, "
        "the next parish, Llanarmon-yn-Iâl, bears Garmon’s own name, with his holy well, Ffynnon Armon. In 1535 there was an "
        "image of Garmon in its church, and about 1540 the antiquary John Leland recorded that there had been a ‘greate "
        "Pilgremage and Offering to S. Armon’ there.[[cite:ffen-gardner]]",
        "Third, the Englynion y Beddau, the old Welsh verses of the graves, place the grave of ‘Beli son of Benlli Gawr’ on "
        "the mountain at Nercwys, not far away. Fourth, the royal house of Powys, whose ancient home was in Iâl, traced its line "
        "to Cadell, just as the chronicle says.[[cite:ffen-gardner]] There is another story of Benlli’s end in the district too, "
        "found in the poetry of a local bard of the sixteenth century, which gives the miracle to St Cynhafal, patron of "
        "Llangynhafal church below the hill.[[cite:ffen-gardner]]",
        "Gardner went further. The coins and pottery showed people living on Foel Fenlli up to the end of the fourth century, and "
        "coins of that age could still be passing from hand to hand fifty years later. He concluded that the life of the fort "
        "came suddenly to an end about the middle of the fifth century, the very age of Garmon and Benlli, and he compared the "
        "fire from heaven with the lightning that burned Deganwy in the ninth century.[[cite:ffen-gardner]] On his reading, the "
        "story in the chronicle and the evidence from the hill meet on the summit of Foel Fenlli.",
        "## Foel Fenlli Today",
        "Foel Fenlli still looks out over the Vale of Clwyd, its great ramparts running round the summit and its single "
        "inturned gateway on the west, with the Bronze Age cairn on the top and the spring in the hollow below it.[[cite:ffen-coflein]] "
        "The heather that hid the coins of 1816 still covers the hill, and under it lie the platforms of the round houses, "
        "as many as forty of them, waiting for the spade.[[cite:ffen-coflein,ffen-gardner]]",
        "Foel Fenlli holds two kinds of history on one summit. The ground tells of Britons who walled the highest hill above Iâl "
        "with real engineering skill, built their round houses inside, and lived on through the centuries of Rome with Roman "
        "dishes on their tables and Roman coins in their purses. The early chronicle tells of King Benlli, the gate that would "
        "not open to St Garmon, the fire in the night, and the servant Cadell, from whom came the kings of Powys. The name on "
        "the hill has kept both stories together for more than fifteen hundred years.",
        "-> person-garmon.html | St Garmon (Germanus)",
        "-> place-eliseg.html | The Pillar of Eliseg and the kings of Powys",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: the planned hillfort",
        "-> place-caerdrewyn.html | Caer Drewyn",
        "-> place-deganwy.html | Deganwy",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | The hillforts of Wales",
    ],
    cy=[
        "Moel Fenlli yw’r bryn crwn mawr sy’n sefyll uwchben Rhuthun ar ochr ddwyreiniol Dyffryn Clwyd, yn uchel ym Mryniau "
        "Clwyd, ac mae ei gopa cyfan wedi’i amgylchu gan fryngaer enfawr: tua 24 erw y tu mewn i ddwy neu dair "
        "llinell o ragfuriau.[[cite:ffen-coflein,ffen-gardner]] Mae’n dwyn enw brenin. Moel Fenlli yw’r bryn, bryn Benlli, ac mae "
        "cronicl cynnar y Brythoniaid yn adrodd sut y caeodd caer Benlli ei phorth ar Sant Garmon, sut y syrthiodd tân arni yn y "
        "nos, a sut y daeth gwas a gysgododd y sant yn dad i frenhinoedd Powys.[[cite:ffen-hb,ffen-gardner]] Mae’r dudalen hon yn "
        "gosod allan yr hyn y mae’r tir a’r hen ysgrifeniadau’n ei ddweud.",
        "|| Ble | Copa Moel Fenlli, Bryniau Clwyd, tua thair milltir i’r dwyrain o Ruthun, Sir Ddinbych[[cite:ffen-coflein,ffen-gardner]]",
        "|| Uchder | 1,676 troedfedd (511 metr), rhwng bylchau Bwlch Pen Barras a Bwlch Crug-glas[[cite:ffen-gardner]]",
        "|| Maint | Tua 24 erw, tua 525 llathen o’r dwyrain i’r gorllewin[[cite:ffen-coflein]]",
        "|| Amddiffynfeydd | Dau neu dri rhagfur a ffos fawr; un porth wedi’i droi i mewn ar y gorllewin[[cite:ffen-coflein]]",
        "|| Darganfyddiadau | Crochenwaith a gwydr Rhufeinig, darn aur Nero, celciau arian Rhufeinig diweddar[[cite:ffen-gardner,ffen-coflein]]",
        "|| Traddodiad | Caer y Brenin Benlli, a losgwyd yn nyddiau Sant Garmon (Historia Brittonum)[[cite:ffen-hb,ffen-gardner]]",
        "## Caer yn Coroni’r Bryniau",
        "Mae Bryniau Clwyd yn rhedeg am tua ugain milltir ar hyd ymyl ddwyreiniol Dyffryn Clwyd, o Ddyserth yn y gogledd i "
        "Landegla yn y de, ac ar hyd eu copaon saif ‘rhes nodedig o fryngaerau’.[[cite:ffen-clwyds]] Mae pump o’r chwech yn agos at "
        "ei gilydd yn wyth milltir ganol y bryniau, o Foel y Gaer uwchben Bodfari i Foel Fenlli yn y pen deheuol.[[cite:ffen-clwyds]] "
        "Bryn hirgrwn yw Moel Fenlli ddwy filltir i’r de o Foel Famau, yr uchaf o’r bryniau. I’r gogledd mae’r ffordd o Ruthun i’r "
        "Wyddgrug yn croesi’r bryniau ym Mwlch Pen Barras, tua 1,160 troedfedd, ac i’r de mae bwlch Bwlch Crug-glas.[[cite:ffen-gardner,ffen-clwyds]] "
        "Gallai pwy bynnag a ddaliai’r bryn wylio’r ddwy ffordd ar draws y bryniau.",
        "Mae’r gaer yn fawr ac yn afreolaidd, tua 525 llathen o’r dwyrain i’r gorllewin a rhwng 80 a 300 llathen ar draws. Mae ei "
        "phen dwyreiniol ar y copa ei hun, a’r gweddill wedi’i daenu dros y llethrau esmwythach islaw ar y gorllewin.[[cite:ffen-coflein]] "
        "Ar y copa un saif carnedd gron tua 52 troedfedd ar draws, crug claddu o Oes yr Efydd, felly roedd y copa’n fan cysegredig "
        "ymhell cyn iddo fod yn gaer.[[cite:ffen-coflein]]",
        "## Muriau a Godwyd yn Fedrus",
        "Ysgrifennodd Willoughby Gardner, a ddisgrifiodd y gaer yn Archaeologia Cambrensis yn 1921, fod y bryn wedi’i gaeru ‘â "
        "chryn fedr a gwybodaeth beirianyddol’.[[cite:ffen-gardner]] Mae dwy neu dair llinell o ragfuriau a ffosydd mawr yn rhedeg "
        "o’i gwmpas, uwchben llethrau serth ar bob ochr ond y dwyrain, lle mae’r tir yn haws. Noda’r Comisiwn Brenhinol y byddai "
        "canllawiau â fframwaith pren wedi coroni’r rhagfuriau ar un adeg. Y tu mewn i’r rhagfur mewnol rhed ffos chwarel, lle "
        "cloddiodd yr adeiladwyr y pridd a’r garreg i’w godi.[[cite:ffen-coflein]]",
        "Roedd un porth go iawn, ar y gorllewin.[[cite:ffen-coflein,ffen-gardner]] Deuid ato ar hyd ffordd igam-ogam yn dringo’r "
        "llethr gogledd-orllewinol i ben sbardun, lle trôi tua’r dwyrain a chodi’n serth rhwng bylchau yn y rhagfuriau uchaf ac "
        "isaf. Mae pennau’r rhagfur uchaf yn troi i mewn o boptu’r dramwyfa, yn yr un modd ag ym mhyrth cloddiedig Pen y Corddyn a "
        "Dinorben.[[cite:ffen-gardner]] Mae bylchau eraill yn y rhagfuriau, gan gynnwys yr un lle mae trac yn dod i mewn ar y de, "
        "yn ddiweddarach.[[cite:ffen-gardner]] Y tu mewn i’r muriau mae ffynnon ger y canol, ‘cyflenwad dŵr rhagorol’ i bobl y "
        "gaer.[[cite:ffen-gardner,ffen-coflein]]",
        "## Y Tai ar y Bryn",
        "Ni ellir gweld cytiau cerrig yn y grug sy’n gorchuddio’r bryn. Barnodd Gardner fod y tai wedi’u codi o bren neu o "
        "blethwaith a chlai, fel yn Ninorben.[[cite:ffen-gardner]] Mae eu safleoedd wedi’u cael erbyn hyn. Cofnodwyd cymaint â 40 "
        "o lwyfannau crwn y tu mewn i’r gaer, wedi’u lefelu i’r llethr, a byddai pob un wedi dal tŷ crwn mawr â tho gwellt.[[cite:ffen-coflein]] "
        "Gwelwyd rhai o’r llwyfannau hyn mor bell yn ôl ag 1849 gan y barnwr William Wynne Ffoulkes, hanner canrif gyfan cyn i "
        "lwyfannau o’r fath ar fryngaer arall yng Nghymru gael eu hadnabod fel safleoedd tai.[[cite:ffen-guilbert]]",
        "## Camden, Pennant a’r Hynafiaethwyr",
        "Denodd Moel Fenlli yr hynafiaethwyr yn gynnar. Galwodd William Camden, yn ysgrifennu yn nheyrnasiad Elisabeth I, hi’n "
        "‘Moi-Venlleh’, ac ar ei phen ‘ragfur milwrol, a ffynnon glir iawn’.[[cite:ffen-gardner]] Disgrifiodd Thomas Pennant hi yn "
        "1778.[[cite:ffen-gardner]] Daliai ef fod Moel Fenlli yn un o’r caerau a godwyd gyntaf gan yr Ordofigiaid, Brythoniaid "
        "gogledd Cymru, a rhoddodd ystyr Rufeinig i enw’r bwlch i’r de, a gysylltai â gorymdaith Agricola.[[cite:ffen-1884,ffen-gardner]] "
        "Disgrifiodd Samuel Lewis y gaer a’i darganfyddiadau eto yn ei Topographical Dictionary of Wales yn 1833.[[cite:ffen-gardner]]",
        "## Cloddio 1849",
        "Yn 1849 cloddiodd Wynne Ffoulkes a’r Parch. John Williams (ab Ithel), yr ysgolhaig Cymraeg, ar dair o chwe chaer Bryniau Clwyd, a Moel Fenlli yn un ohonynt.[[cite:ffen-gardner,ffen-guilbert]] Torasant "
        "ffosydd yn y pantiau o gwmpas tu mewn y prif ragfur. ‘Ar y dechrau cloddiwyd llawer o ffosydd heb ddim canlyniad’, "
        "ysgrifennodd Gardner, ‘ond yn nes ymlaen coronwyd eu hymdrechion â llwyddiant a chafwyd creiriau ym mron pob toriad.’[[cite:ffen-gardner]]",
        "Roedd y darganfyddiadau’n doreithiog: crochenwaith Rhufeinig, gwydr Rhufeinig, gwrthrychau haearn, pres a phlwm, cerrig "
        "morthwyl, hogfeini, palet o garreg feddal a gymerwyd unwaith am gyllell, a naddion fflint.[[cite:ffen-gardner,ffen-1884]] "
        "Ymhlith y crochenwaith roedd darnau o lestri samian coch cain, llestri bwrdd y byd Rhufeinig. Archwiliodd Gardner hwy ei "
        "hun, a dyddiwyd un, powlen addurnedig yn dangos ci’n rhedeg, gan yr Athro Bosanquet i 90-110 OC.[[cite:ffen-gardner]] Lluniodd "
        "Ffoulkes hefyd y cynllun da cyntaf o’r gaer, un o’r cynlluniau cynharaf a wnaed o unrhyw fryngaer yng Nghymru.[[cite:ffen-guilbert]] "
        "Honnodd ddarn o ‘grochenwaith gwyn’ o’r union fan dan y rhagfur, a gymerodd i ddangos oed y gaer, ond mae adolygiad modern "
        "gofalus o’r hen gloddio’n rhybuddio na all un darn o gloddiad mor gynnar gario cymaint o bwys.[[cite:ffen-guilbert]]",
        "Casglodd nodyn byr yn Archaeologia Cambrensis yn 1884 yr hyn a wyddid bryd hynny am y darganfyddiadau. Wrth ochr y "
        "llestri Rhufeinig, a ddisgrifir ganddo fel darnau o grochenwaith gwyn ac o grochenwaith Rhufeinig coch gwydrog, roedd "
        "y cloddwyr wedi cael yr hyn a alwyd yn gyllell garreg a dau ddarn a gymerwyd am bennau saethau.[[cite:ffen-1884]] "
        "Cofnoda’r un nodyn forthwyl carreg a gloddiwyd mewn man claddu ger y gaer, a oedd erbyn 1850 wedi mynd i ddwylo’r "
        "Parch. Mr Morris o Ashwell yn Swydd Hertford, ymhell o’r bryn lle cafwyd ef.[[cite:ffen-1884]] Gyda’r cerrig morthwyl, "
        "yr hogfeini a’r naddion fflint a restrir gan Gardner, mae’r offer hyn yn dangos bod cofnod Moel Fenlli yn dal gwaith "
        "carreg yn ogystal â llestri Rhufain.[[cite:ffen-gardner,ffen-1884]]",
        "## Aur ac Arian o’r Grug",
        "Cafwyd darnau arian ar y bryn cyn i unrhyw raw fynd i mewn. Cofnododd Pennant yn y ddeunawfed ganrif fod ‘digonedd o "
        "ddenarii’ wedi’u cael yn y gymdogaeth, yn enwedig ym mhlwyf Llanferres.[[cite:ffen-gardner]] Yna, ym mis Gorffennaf 1816, aeth "
        "y grug ar Foel Fenlli ar dân, a phan oedd y tir yn noeth, daeth darnau arian i’r golwg.[[cite:ffen-gardner,ffen-coflein]] "
        "Casglodd ffermwr Bryn Saeson Uchaf yn Llanferres tua chant ar ei ddefaid-dir ar ochr ogledd-ddwyreiniol y bryn, a "
        "gwerthwyd tri chwarter ohonynt a’u colli.[[cite:ffen-gardner]] Mae’r Comisiwn Brenhinol yn rhoi’r celc cyfan yn ddim llai na "
        "1,500 o ddarnau arian Rhufeinig diweddar, a rhagor wedi’u cael yn 1847.[[cite:ffen-coflein]]",
        "Disgrifiwyd y darnau a ddaeth i Joseph Ablett o Neuadd Llanbedr yn Archaeologia Cambrensis yn 1847. Roeddent yn cynnwys "
        "darn aur yr ymerawdwr Nero, a deyrnasodd o 54 hyd 68 OC, denarius arian Antoninus Pius yn ôl pob tebyg, a llawer o ddarnau "
        "efydd bach Cystennin Fawr a’i deulu, a drawyd rhwng tua 330 a 350 OC yn Trier, Lyon ac Arles.[[cite:ffen-gardner]] Credai "
        "Gardner mai milwr o un o’r byddinoedd Rhufeinig cyntaf i orymdeithio i ogledd Cymru a ollyngodd ddarn aur Nero, a oedd mewn "
        "cyflwr da.[[cite:ffen-gardner]]",
        "## Pwy a Fu’n Byw ar Foel Fenlli?",
        "Rhoddodd Gardner y dystiolaeth ynghyd yn 1921. Dangosodd darganfyddiadau 1849 fod y gaer ‘yn sicr wedi’i chyfanheddu gan "
        "boblogaeth frodorol’ erbyn tua 100 OC, a bod pobl y bryn yn defnyddio crochenwaith a gwydr Rhufeinig. Âi’r darnau arian "
        "ymlaen i’r bedwaredd ganrif.[[cite:ffen-gardner]] Disgrifia’r Comisiwn Brenhinol Foel Fenlli fel caer o Oes yr Haearn a’r "
        "cyfnod Rhufeinig, un o’r bryngaerau hynny a arhosai ‘yn aml mewn defnydd drwy’r cyfnod Rhufeinig’.[[cite:ffen-coflein]] "
        "Felly roedd y Brythoniaid a gododd y rhagfuriau’n dal i fyw ar eu bryn dan Rufain, dair canrif a mwy wedi’r goresgyniad. "
        "A chredai Gardner iddynt fyw yno’n hwy eto, oherwydd enw’r bryn.[[cite:ffen-gardner]]",
        "## Benlli a Sant Garmon",
        "Mae’r Historia Brittonum, cronicl cynnar y Brythoniaid a luniwyd yn y nawfed ganrif, yn adrodd y stori hon. ‘Bryd hynny "
        "daeth Sant Garmon, a oedd yn nodedig am ei rinweddau lu, i bregethu ym Mhrydain.’[[cite:ffen-hb]] Aeth Garmon, fel y’i "
        "geilw’r Cymry, gyda’i gymdeithion at borth dinas brenin o’r enw Benlli, i siarad ag ef. Anfonodd y brenin ateb caled yn "
        "ôl: na chaent fynd i mewn i’r ddinas ‘er iddynt aros yno flwyddyn’.[[cite:ffen-hb]]",
        "Daeth yr hwyr, ac nid oedd gan y sant unman i fynd. Yna daeth un o weision y brenin allan, ymgrymu o’i flaen, a mynd ag ef "
        "a’i gymdeithion i’w dŷ ei hun. Nid oedd ganddo ddim ond un fuwch a llo, a lladdodd y llo i fwydo’i westeion. Dywedodd Garmon "
        "wrthynt am beidio â thorri’r un asgwrn ohono, a’r bore wedyn cafwyd y llo’n fyw, yn sefyll wrth ochr ei fam.[[cite:ffen-hb]] "
        "Aeth Garmon at y porth eto, ac aros drwy’r dydd. Dywed y cronicl mai cyfraith y brenin hwnnw oedd y torrid pen pwy bynnag "
        "‘nad oedd wrth ei waith cyn codiad haul’ yn y gaer.[[cite:ffen-hb]]",
        "Y noson honno dywedodd Garmon wrth y gwas am fynd â phawb a garai allan o’r muriau. Daeth â’i naw mab allan, a gwyliasant a "
        "gweddïo yn ei dŷ. ‘Yn gynnar yn y nos, syrthiodd tân o’r nef, a llosgi’r ddinas, gyda phawb a oedd gyda’r teyrn, fel na "
        "ddihangodd neb; ac ni ailgodwyd y gaer honno hyd y dydd hwn.’[[cite:ffen-hb]] Drannoeth bedyddiwyd y gwas a’i feibion, a "
        "bendithiodd Garmon ef: ‘ni bydd brenin yn eisiau o’th had byth’.[[cite:ffen-hb]]",
        "Cadell Ddyrnllug oedd enw’r gwas. ‘O was daeth yn frenin: brenhinoedd oedd ei feibion i gyd, ac o’u hiliogaeth y "
        "llywodraethwyd holl wlad Powys hyd y dydd hwn.’[[cite:ffen-hb]] Yn yr Historia Brittonum, felly, llosgi caer Benlli yw "
        "dechrau teulu brenhinol Powys.",
        "## Pam Moel Fenlli?",
        "Nid yw’r cronicl yn enwi’r bryn, ond gosododd Gardner allan y rhesymau sy’n clymu’r stori wrth Foel Fenlli. Yn gyntaf, yr "
        "enw ei hun: mae Moel Fenlli, bryn Benlli, ‘yn unigryw, heb ddigwydd yn unman arall’, a chofid Benlli fel brenin Powys, a "
        "gynhwysai Iâl, yr ardal islaw’r bryn, yn y bumed ganrif.[[cite:ffen-gardner]] Yn ail, mae’r plwyf nesaf, Llanarmon-yn-Iâl, "
        "yn dwyn enw Garmon ei hun, â’i ffynnon sanctaidd, Ffynnon Armon. Yn 1535 roedd delw o Garmon yn ei heglwys, a thua 1540 "
        "cofnododd yr hynafiaethydd John Leland y bu yno ‘greate Pilgremage and Offering to S. Armon’, pererindod ac offrwm mawr i "
        "Sant Armon.[[cite:ffen-gardner]]",
        "Yn drydydd, mae Englynion y Beddau, hen benillion Cymraeg y beddau, yn gosod bedd ‘Beli fab Benlli Gawr’ ar y mynydd yn "
        "Nercwys, heb fod ymhell. Yn bedwerydd, olrheiniai teulu brenhinol Powys, yr oedd ei hen gartref yn Iâl, ei linach i Gadell, "
        "yn union fel y dywed y cronicl.[[cite:ffen-gardner]] Mae stori arall am ddiwedd Benlli yn yr ardal hefyd, ym marddoniaeth "
        "bardd lleol o’r unfed ganrif ar bymtheg, sy’n rhoi’r wyrth i Sant Cynhafal, nawddsant eglwys Llangynhafal islaw’r bryn.[[cite:ffen-gardner]]",
        "Aeth Gardner ymhellach. Dangosai’r darnau arian a’r crochenwaith bobl yn byw ar Foel Fenlli hyd ddiwedd y bedwaredd ganrif, "
        "a gallai darnau o’r oes honno fod yn mynd o law i law hanner can mlynedd yn ddiweddarach. Daeth i’r casgliad i fywyd y gaer "
        "ddod i ben yn sydyn tua chanol y bumed ganrif, union oes Garmon a Benlli, a chymharodd y tân o’r nef â’r fellten a losgodd "
        "Ddegannwy yn y nawfed ganrif.[[cite:ffen-gardner]] Yn ei ddarlleniad ef, mae’r stori yn y cronicl a’r dystiolaeth o’r bryn "
        "yn cwrdd ar gopa Moel Fenlli.",
        "## Moel Fenlli Heddiw",
        "Mae Moel Fenlli’n dal i edrych allan dros Ddyffryn Clwyd, a’i rhagfuriau mawr yn rhedeg o gwmpas y copa a’i hunig "
        "borth wedi’i droi i mewn ar y gorllewin, gyda charnedd Oes yr Efydd ar y copa a’r ffynnon yn y pant islaw.[[cite:ffen-coflein]] "
        "Mae’r grug a guddiai ddarnau arian 1816 yn dal i orchuddio’r bryn, ac oddi tano mae llwyfannau’r tai crwn, cymaint â "
        "deugain ohonynt, yn aros am y rhaw.[[cite:ffen-coflein,ffen-gardner]]",
        "Mae Moel Fenlli yn dal dau fath o hanes ar un copa. Mae’r tir yn sôn am Frythoniaid a gaerodd y bryn uchaf uwchben Iâl â "
        "medr peirianyddol go iawn, a gododd eu tai crwn y tu mewn, ac a fu fyw drwy ganrifoedd Rhufain â llestri Rhufeinig ar eu "
        "byrddau a darnau arian Rhufeinig yn eu pyrsiau. Mae’r cronicl cynnar yn sôn am y Brenin Benlli, y porth na fynnai agor i "
        "Sant Garmon, y tân yn y nos, a’r gwas Cadell, y daeth brenhinoedd Powys ohono. Mae’r enw ar y bryn wedi cadw’r ddwy stori "
        "ynghyd am dros bymtheg can mlynedd.",
        "-> person-garmon.html | Sant Garmon",
        "-> place-eliseg.html | Colofn Eliseg a brenhinoedd Powys",
        "-> place-moel-y-gaer-rhosesmor.html | Moel y Gaer, Rhosesmor: y fryngaer a gynlluniwyd",
        "-> place-caerdrewyn.html | Caer Drewyn",
        "-> place-deganwy.html | Degannwy",
        "-> person-thomas-pennant.html | Thomas Pennant",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
