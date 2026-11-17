"""More for the industrial age person pages (3-minute pages, Ifan, 17 November 2026): the villages, chapels,
harbours, quarries, railways and great halls of the self-taught scholars, singers, inventors and quarrymen.
Loaded by src/person_long.py."""
from person_long_common import wp

CITES = {}
ADD = {}


# ---------------------------------------------------------------- Dic Aberdaron
CITES["pxi-dic-ab"] = wp("Aberdaron", "Aberdaron",
    "Aberdaron is a former fishing village at the western tip of the Llŷn Peninsula, 14.8 miles west of Pwllheli; a church was founded there in the 6th century by Saint Hywyn, a follower of Saint Cadfan; the present double-naved church, called the Cathedral of Llŷn, was built in 1137 and has a 12th-century Romanesque arched door and a square bell turret; it was extended in 1417, abandoned in 1841, and the congregation returned in 1906; it held the privilege of sanctuary, and in 1094 Gruffudd ap Cynan took refuge there and escaped by boat to Ireland; inside is a display on R. S. Thomas, vicar from 1967 to 1978; Y Gegin Fawr was built in the 13th century as a kitchen where pilgrims could get a meal on their way to Bardsey; pilgrims crossed to the island from Porth Meudwy; in 2021, 70.4 per cent of residents were Welsh speakers.",
    "Hen bentref pysgota ym mhen gorllewinol Penrhyn Llŷn yw Aberdaron, 14.8 milltir i’r gorllewin o Bwllheli; sefydlwyd eglwys yno yn y 6ed ganrif gan Sant Hywyn, un o ddilynwyr Sant Cadfan; codwyd yr eglwys bresennol â dau gorff, a elwir yn Eglwys Gadeiriol Llŷn, yn 1137, ac mae ganddi ddrws bwaog Romanésg o’r 12fed ganrif a chlochdy sgwâr; fe’i helaethwyd yn 1417, fe’i gadawyd yn 1841, a dychwelodd y gynulleidfa yn 1906; roedd ganddi fraint noddfa, ac yn 1094 cafodd Gruffudd ap Cynan loches yno a dianc mewn cwch i Iwerddon; y tu mewn mae arddangosfa am R. S. Thomas, ficer o 1967 hyd 1978; codwyd Y Gegin Fawr yn y 13eg ganrif yn gegin lle câi pererinion bryd o fwyd ar eu ffordd i Enlli; croesai’r pererinion i’r ynys o Borth Meudwy; yn 2021 roedd 70.4 y cant o’r trigolion yn siarad Cymraeg.")
ADD["dic-aberdaron"] = dict(en=[
    "## The Cathedral of Llŷn",
    "The church where Dic was baptised was founded in the sixth century by St Hywyn, a follower of St Cadfan. The present church, with its two naves, was built in 1137 and is called the Cathedral of Llŷn; it has a Romanesque doorway of the twelfth century and a square bell turret. It held the old right of sanctuary, and in 1094 Gruffudd ap Cynan took refuge there before escaping by boat to Ireland. Left empty in 1841, it was used again from 1906.[[cite:pxi-dic-ab,pi-dic-dwb]]",
    "## The pilgrims’ village",
    "Aberdaron lies at the very western tip of Llŷn, and for centuries it was the last stop for pilgrims bound for Ynys Enlli. In the thirteenth century Y Gegin Fawr, the Great Kitchen, was built to give them a meal on their way, and they crossed to the island from the cove of Porth Meudwy. Seven in ten of the people of Aberdaron still speak Welsh.[[cite:pxi-dic-ab]]",
], cy=[
    "## Eglwys Gadeiriol Llŷn",
    "Sefydlwyd yr eglwys lle bedyddiwyd Dic yn y chweched ganrif gan Sant Hywyn, un o ddilynwyr Sant Cadfan. Codwyd yr eglwys bresennol, â’i dau gorff, yn 1137, a gelwir hi’n Eglwys Gadeiriol Llŷn; mae ganddi ddrws Romanésg o’r ddeuddegfed ganrif a chlochdy sgwâr. Roedd ganddi hen fraint noddfa, ac yn 1094 cafodd Gruffudd ap Cynan loches yno cyn dianc mewn cwch i Iwerddon. Fe’i gadawyd yn wag yn 1841, ond fe’i defnyddiwyd eto o 1906 ymlaen.[[cite:pxi-dic-ab,pi-dic-dwb]]",
    "## Pentref y pererinion",
    "Saif Aberdaron ym mhen eithaf gorllewinol Llŷn, ac am ganrifoedd hi oedd arhosfan olaf y pererinion ar eu ffordd i Ynys Enlli. Yn y drydedd ganrif ar ddeg codwyd Y Gegin Fawr i roi pryd o fwyd iddynt ar eu taith, a chroesent i’r ynys o gilfach Porth Meudwy. Mae saith o bob deg o bobl Aberdaron yn siarad Cymraeg o hyd.[[cite:pxi-dic-ab]]",
])

# ---------------------------------------------------------------- Tegid
CITES["pxi-teg-lt"] = wp("Llyn Tegid", "Llyn_Tegid",
    "Llyn Tegid was the largest natural body of water in Wales even before its level was raised by Thomas Telford; it is about 6 km long and up to 42 metres deep; the River Dee flows into and out of it; the gwyniad is a fish unique to the lake; the 3-mile narrow-gauge Bala Lake Railway runs between the town and Llanuwchllyn along its south-eastern shore; Hywel Wyn Owen identifies the Tegid in Llyn Tegid as a personal name.",
    "Llyn Tegid oedd y corff mwyaf o ddŵr naturiol yng Nghymru hyd yn oed cyn i Thomas Telford godi ei lefel; mae tua 6 km o hyd a hyd at 42 metr o ddyfnder; mae afon Dyfrdwy yn llifo i mewn iddo ac allan ohono; pysgodyn sy’n perthyn i’r llyn hwn yn unig yw’r gwyniad; mae Rheilffordd Llyn Tegid, 3 milltir o reilffordd gul, yn rhedeg rhwng y dref a Llanuwchllyn ar hyd ei lan dde-ddwyreiniol; yn ôl Hywel Wyn Owen, enw person yw Tegid yn Llyn Tegid.")
ADD["tegid"] = dict(en=[
    "## Llyn Tegid",
    "The lake that gave John his bardic name was the largest natural body of water in Wales even before Thomas Telford raised its level. It is about six kilometres long and up to 42 metres deep, the River Dee flows in and out of it, and it is the only home of the gwyniad, a fish found nowhere else. The Bala Lake Railway runs three miles along its shore to Llanuwchllyn, and the scholar Hywel Wyn Owen holds that Tegid in its name was once a man’s name.[[cite:pxi-teg-lt]]",
], cy=[
    "## Llyn Tegid",
    "Y llyn a roddodd ei enw barddol i John oedd y corff mwyaf o ddŵr naturiol yng Nghymru hyd yn oed cyn i Thomas Telford godi ei lefel. Mae tua chwe chilometr o hyd a hyd at 42 metr o ddyfnder, mae afon Dyfrdwy yn llifo i mewn iddo ac allan ohono, a dyma unig gartref y gwyniad, pysgodyn na cheir mohono yn unman arall. Mae Rheilffordd Llyn Tegid yn rhedeg dair milltir ar hyd ei lan i Lanuwchllyn, ac yn ôl yr ysgolhaig Hywel Wyn Owen enw dyn oedd Tegid yn enw’r llyn ar un adeg.[[cite:pxi-teg-lt]]",
])

# ---------------------------------------------------------------- Lucy Thomas
CITES["pxi-luc-ab"] = wp("Abercanaid", "Abercanaid",
    "Abercanaid is a village 2.5 miles south of Merthyr town centre, west of Pentrebach across the River Taff; the Glamorganshire Canal, built around 1800, passed along the edge of the village, and the Taff Trail now runs beside its path; Waun Wyllt colliery opened as a level mine in 1824 and was later renamed Abercanaid Colliery; most of the housing was built in 1860 for the collieries; Zion Chapel is the only one of the three chapels of Chapel Street still standing.",
    "Pentref 2.5 milltir i’r de o ganol tref Merthyr yw Abercanaid, i’r gorllewin o Bentre-bach dros afon Taf; rhedai Camlas Morgannwg, a godwyd tua 1800, ar hyd ymyl y pentref, ac mae Llwybr Taf yn awr yn rhedeg ar hyd ei llwybr; agorodd glofa Waun Wyllt yn lefel yn 1824 a’i hailenwi wedyn yn Lofa Abercanaid; codwyd y rhan fwyaf o’r tai yn 1860 i’r glofeydd; capel Seion yw’r unig un o dri chapel Chapel Street sy’n sefyll o hyd.")
ADD["lucy-thomas"] = dict(en=[
    "## Abercanaid",
    "Lucy’s village lies two and a half miles south of Merthyr, across the Taff from Pentrebach. The Glamorganshire Canal, built about 1800, ran along its edge, and the Taff Trail now follows its course. The Waun Wyllt level, opened in 1824, was later renamed Abercanaid Colliery, most of the village’s houses were built in 1860 for the miners, and Zion chapel still stands on Chapel Street.[[cite:pxi-luc-ab]]",
], cy=[
    "## Abercanaid",
    "Saif pentref Lucy ddwy filltir a hanner i’r de o Ferthyr, dros afon Taf o Bentre-bach. Rhedai Camlas Morgannwg, a godwyd tua 1800, ar hyd ei ymyl, ac mae Llwybr Taf yn dilyn ei chwrs heddiw. Ailenwyd lefel Waun Wyllt, a agorwyd yn 1824, yn Lofa Abercanaid yn ddiweddarach, codwyd y rhan fwyaf o dai’r pentref yn 1860 i’r glowyr, ac mae capel Seion yn sefyll o hyd ar Chapel Street.[[cite:pxi-luc-ab]]",
])

# ---------------------------------------------------------------- Twm Carnabwth
CITES["pxi-twm-my"] = wp("Mynachlog-ddu", "Mynachlog-ddu",
    "Mynachlog-ddu sits on a plateau about 200 metres above sea level in the Preseli Hills, between Carn Menyn (365 m) and Foel Dyrch (368 m); Carn Menyn is presumed to be the source of the bluestones of Stonehenge’s inner circle; Bethel is the village’s Baptist meeting house, and a chapel has existed in the village since 1794; the parish church is dedicated to St Dogfael; the poet Waldo Williams attended the village school, where his father was headteacher, from 1911 to 1915, and learned to speak Welsh there, and there is a memorial to him at nearby Rhos Fach.",
    "Saif Mynachlog-ddu ar lwyfandir tua 200 metr uwchlaw’r môr ym Mynyddoedd y Preseli, rhwng Carn Menyn (365 m) a Foel Dyrch (368 m); credir mai Carn Menyn yw ffynhonnell cerrig gleision cylch mewnol Côr y Cewri; Bethel yw tŷ cwrdd y Bedyddwyr yn y pentref, a bu capel yno er 1794; cysegrwyd eglwys y plwyf i Sant Dogfael; bu’r bardd Waldo Williams yn ysgol y pentref, lle’r oedd ei dad yn brifathro, o 1911 hyd 1915, a dysgodd siarad Cymraeg yno, ac mae cofeb iddo gerllaw yn Rhos Fach.")
ADD["twm-carnabwth"] = dict(en=[
    "## Mynachlog-ddu",
    "Twm’s parish lies on a plateau some 200 metres up in the Preseli hills, between Carn Menyn and Foel Dyrch. Carn Menyn is held to be the source of the bluestones of the inner circle at Stonehenge. A chapel has stood in the village since 1794, and Bethel, where Twm worshipped, is its Baptist meeting house, while the parish church is dedicated to St Dogfael.[[cite:pxi-twm-my,pi-twm-dwb]]",
    "## Waldo’s village",
    "In later years the poet Waldo Williams went to the village school at Mynachlog-ddu, where his father was headmaster, from 1911 to 1915, and it was there that he learned to speak Welsh. A memorial to him stands near by at Rhos Fach.[[cite:pxi-twm-my]]",
], cy=[
    "## Mynachlog-ddu",
    "Saif plwyf Twm ar lwyfandir tua 200 metr i fyny ym Mynyddoedd y Preseli, rhwng Carn Menyn a Foel Dyrch. Credir mai o Garn Menyn y daeth cerrig gleision y cylch mewnol yng Nghôr y Cewri. Bu capel yn y pentref er 1794, a Bethel, lle’r addolai Twm, yw tŷ cwrdd y Bedyddwyr yno, a chysegrwyd eglwys y plwyf i Sant Dogfael.[[cite:pxi-twm-my,pi-twm-dwb]]",
    "## Pentref Waldo",
    "Yn ddiweddarach bu’r bardd Waldo Williams yn ysgol y pentref ym Mynachlog-ddu, lle’r oedd ei dad yn brifathro, o 1911 hyd 1915, ac yno y dysgodd siarad Cymraeg. Saif cofeb iddo gerllaw yn Rhos Fach.[[cite:pxi-twm-my]]",
])

# ---------------------------------------------------------------- Mary Dillwyn
CITES["pxi-mdi-pe"] = wp("Penllergare Valley Woods", "Penllergare_Valley_Woods",
    "Penllergare, on the north-west fringe of Swansea, was mainly the creation of John Dillwyn Llewelyn (1810–1882), known for pioneering photography; an orchid house, one of the first purpose-built orchid houses, was built from 1836 in the kitchen gardens; experiments with an electrically powered boat, built before 1848 by John himself, were made on the Lower Lake; an observatory was built around 1851–52 near the mansion and has been repaired and brought back into use; the estate has lakes and waterfalls; the Penllergare Trust was formed in 2000, and the Heritage Lottery Fund gave £2.4 million towards restoring the upper valley; the Llewelyn Bridge was built in 2013.",
    "Gwaith John Dillwyn Llewelyn (1810–1882), arloeswr ffotograffiaeth, oedd Penllergaer yn bennaf, ar gyrion gogledd-orllewin Abertawe; codwyd tŷ tegeirian, un o’r tai cyntaf a godwyd yn unswydd i degeirian, o 1836 ymlaen yn yr ardd lysiau; cynhaliwyd arbrofion â chwch a yrrid gan drydan, a adeiladwyd cyn 1848 gan John ei hun, ar y Llyn Isaf; codwyd arsyllfa tua 1851–52 ger y plasty ac fe’i hatgyweiriwyd a’i hailddefnyddio; mae llynnoedd a rhaeadrau ar yr ystad; ffurfiwyd Ymddiriedolaeth Penllergaer yn 2000, a rhoddodd Cronfa Dreftadaeth y Loteri £2.4 miliwn tuag at adfer y cwm uchaf; codwyd Pont Llewelyn yn 2013.")
ADD["mary-dillwyn"] = dict(en=[
    "## The gardens of Penllergaer",
    "Mary’s home was a place of science and wonder. Her brother John made the estate, with its lakes and waterfalls, on the north-west edge of Swansea. From 1836 he built one of the first orchid houses ever made for the purpose, before 1848 he tried out a boat driven by electricity, built with his own hands, on the Lower Lake, and about 1851–52 he built an observatory near the house.[[cite:pxi-mdi-pe,pi-mdill-wiki]]",
    "## The woods today",
    "Since 2000 the Penllergare Trust has cared for the valley. With £2.4 million from the Heritage Lottery Fund it has restored the upper valley, built the Llewelyn Bridge in 2013 and brought the old observatory back into use.[[cite:pxi-mdi-pe]]",
], cy=[
    "## Gerddi Penllergaer",
    "Lle o wyddoniaeth a rhyfeddod oedd cartref Mary. Ei brawd John a greodd yr ystad, gyda’i llynnoedd a’i rhaeadrau, ar ymyl gogledd-orllewin Abertawe. O 1836 ymlaen cododd un o’r tai tegeirian cyntaf erioed a wnaed yn unswydd, cyn 1848 rhoddodd brawf ar y Llyn Isaf ar gwch a yrrid gan drydan, a adeiladodd â’i ddwylo ei hun, a thua 1851–52 cododd arsyllfa ger y tŷ.[[cite:pxi-mdi-pe,pi-mdill-wiki]]",
    "## Y coed heddiw",
    "Er 2000 mae Ymddiriedolaeth Penllergaer wedi gofalu am y cwm. Gyda £2.4 miliwn gan Gronfa Dreftadaeth y Loteri mae wedi adfer y cwm uchaf, codi Pont Llewelyn yn 2013 a dod â’r hen arsyllfa yn ôl i ddefnydd.[[cite:pxi-mdi-pe]]",
])

# ---------------------------------------------------------------- John Jones the Astronomer
CITES["pxi-jjs-pp"] = wp("Port Penrhyn", "Port_Penrhyn",
    "Port Penrhyn lies just east of Bangor, where the River Cegin meets the Menai Strait; it was the main port for exporting slate from the Penrhyn quarry, the largest slate quarry in the world at the end of the nineteenth century, and the Penrhyn Quarry Railway linked the two; the port was built and later expanded by the Pennant family of Penrhyn Castle; it is still used by coastal vessels of up to about 3,000 tonnes and by fishing boats.",
    "Saif Porth Penrhyn ychydig i’r dwyrain o Fangor, lle mae afon Cegin yn cwrdd ag Afon Menai; dyma brif borthladd allforio llechi chwarel y Penrhyn, chwarel lechi fwyaf y byd ar ddiwedd y bedwaredd ganrif ar bymtheg, ac roedd Rheilffordd Chwarel y Penrhyn yn cysylltu’r ddau; codwyd y porthladd a’i ehangu wedyn gan deulu Pennant o Gastell Penrhyn; fe’i defnyddir o hyd gan longau’r glannau hyd at tua 3,000 tunnell a chan gychod pysgota.")
CITES["pxi-jjs-ll"] = wp("Llanidan", "Llanidan",
    "Llanidan is a parish along the Menai Strait in the south of Anglesey, about 4 miles north-east of Caernarfon across the strait, and includes the village of Brynsiencyn; St Nidan’s is the parish church, and the ruins of an earlier parish church survive; Llanidan Hall is Grade II* listed; near Brynsiencyn is the Anglesey Sea Zoo; field names suggest that the Roman army under Suetonius Paulinus landed here in 60; the population was 1,019 in 2021.",
    "Plwyf ar hyd Afon Menai yn ne Môn yw Llanidan, tua 4 milltir i’r gogledd-ddwyrain o Gaernarfon dros y culfor, ac mae’n cynnwys pentref Brynsiencyn; eglwys Sant Nidan yw eglwys y plwyf, ac mae adfeilion eglwys gynharach wedi goroesi; mae Plas Llanidan yn rhestredig Gradd II*; ger Brynsiencyn mae Sw Môr Môn; awgryma enwau caeau mai yma y glaniodd byddin Rhufain dan Suetonius Paulinus yn 60; roedd 1,019 o bobl yno yn 2021.")
CITES["pxi-jjs-dw"] = wp("Dwyran", "Dwyran",
    "Dwyran is a village on Anglesey in the community of Rhosyr; John Jones the astronomer was born at Bryngwyn Bach, Dwyran; the first prototype Land Rover was built and tested around Dwyran and Newborough in 1947, and the Land Rover designer Maurice Wilks is buried just outside the village.",
    "Pentref ym Môn yng nghymuned Rhosyr yw Dwyran; ganed John Jones y seryddwr ym Mryngwyn Bach, Dwyran; adeiladwyd y Land Rover cyntaf a rhoi prawf arno o gwmpas Dwyran a Niwbwrch yn 1947, ac mae cynllunydd y Land Rover, Maurice Wilks, wedi’i gladdu ychydig y tu allan i’r pentref.")
ADD["john-jones-seryddwr"] = dict(en=[
    "## Llanidan on the Menai",
    "John’s home parish of Llanidan runs along the Menai Strait in the south of Anglesey, across the water from Caernarfon, and takes in the village of Brynsiencyn. Its church is dedicated to St Nidan, and the ruins of an older church still stand. Llanidan Hall is listed Grade II*, and the names of its fields suggest that it was here that the Roman army of Suetonius Paulinus came ashore in the year 60. Near Brynsiencyn today is the Anglesey Sea Zoo.[[cite:pxi-jjs-ll]]",
    "## Dwyran",
    "Bryngwyn Bach stands near Dwyran, a village in the community of Rhosyr. In 1947 the very first Land Rover was built and tried out around Dwyran and Newborough, and its designer, Maurice Wilks, lies buried just outside the village.[[cite:pxi-jjs-dw]]",
    "## Port Penrhyn",
    "The quay where John loaded slate lies just east of Bangor, where the Cegin meets the Menai Strait. Built by the Pennants of Penrhyn Castle, it was the main port for the slate of the Penrhyn quarry, then the largest in the world, brought down by the quarry railway. Coasters and fishing boats still use it today.[[cite:pxi-jjs-pp]]",
], cy=[
    "## Llanidan ar lan y Fenai",
    "Mae plwyf cartref John, Llanidan, yn rhedeg ar hyd Afon Menai yn ne Môn, dros y dŵr o Gaernarfon, ac mae’n cynnwys pentref Brynsiencyn. Cysegrwyd ei eglwys i Sant Nidan, ac mae adfeilion eglwys hŷn yn sefyll o hyd. Mae Plas Llanidan yn rhestredig Gradd II*, ac awgryma enwau ei gaeau mai yma y daeth byddin Rufeinig Suetonius Paulinus i’r lan yn y flwyddyn 60. Ger Brynsiencyn heddiw mae Sw Môr Môn.[[cite:pxi-jjs-ll]]",
    "## Dwyran",
    "Saif Bryngwyn Bach ger Dwyran, pentref yng nghymuned Rhosyr. Yn 1947 adeiladwyd y Land Rover cyntaf oll a rhoi prawf arno o gwmpas Dwyran a Niwbwrch, ac mae ei gynllunydd, Maurice Wilks, wedi’i gladdu ychydig y tu allan i’r pentref.[[cite:pxi-jjs-dw]]",
    "## Porth Penrhyn",
    "Saif y cei lle bu John yn llwytho llechi ychydig i’r dwyrain o Fangor, lle mae afon Cegin yn cwrdd ag Afon Menai. Wedi’i godi gan deulu Pennant o Gastell Penrhyn, dyma brif borthladd llechi chwarel y Penrhyn, chwarel fwyaf y byd ar y pryd, a ddeuai i lawr ar reilffordd y chwarel. Mae llongau’r glannau a chychod pysgota yn ei ddefnyddio o hyd.[[cite:pxi-jjs-pp]]",
])

# ---------------------------------------------------------------- Pryce Pryce-Jones
CITES["pxi-ppj-nt"] = wp("Newtown, Powys", "Newtown,_Powys",
    "Newtown, in Welsh Y Drenewydd, lies on the River Severn; its market charter was granted in 1279; it grew in the 18th and 19th centuries around the textile and flannel industry, and the Cambrian Mills became the largest of the Welsh woollen mills; Robert Owen was born in the town in 1771, and the Robert Owen Museum is in Brisco House, Broad Street; the Royal Welsh Warehouse remains the tallest building in Newtown; the town also has the Newtown Textile Museum and the W H Smith Museum.",
    "Saif y Drenewydd ar afon Hafren; rhoddwyd siarter marchnad iddi yn 1279; tyfodd yn y 18fed a’r 19eg ganrif o gwmpas y diwydiant tecstilau a gwlanen, a daeth Melinau Cambrian yn fwyaf o felinau gwlân Cymru; ganed Robert Owen yn y dref yn 1771, ac mae Amgueddfa Robert Owen yn Nhŷ Brisco, Stryd Lydan; Warws Brenhinol Cymru yw adeilad talaf y Drenewydd o hyd; mae gan y dref hefyd Amgueddfa Wehyddu’r Drenewydd ac Amgueddfa W H Smith.")
ADD["pryce-pryce-jones"] = dict(en=[
    "## Y Drenewydd",
    "Newtown, Y Drenewydd, lies on the River Severn and was granted its market charter in 1279. It grew in the eighteenth and nineteenth centuries on wool and flannel, and its Cambrian Mills became the largest woollen mills in Wales. Robert Owen was born there in 1771 and has a museum in Broad Street, the town keeps a Textile Museum, and the Royal Welsh Warehouse is still the tallest building in Newtown.[[cite:pxi-ppj-nt]]",
], cy=[
    "## Y Drenewydd",
    "Saif y Drenewydd ar afon Hafren a chafodd ei siarter marchnad yn 1279. Tyfodd yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg ar wlân a gwlanen, a daeth ei Melinau Cambrian yn felinau gwlân mwyaf Cymru. Ganed Robert Owen yno yn 1771 ac mae amgueddfa iddo yn Stryd Lydan, mae gan y dref Amgueddfa Wehyddu, a Warws Brenhinol Cymru yw adeilad talaf y Drenewydd o hyd.[[cite:pxi-ppj-nt]]",
])

# ---------------------------------------------------------------- Caradog
CITES["pxi-car-cp"] = wp("The Crystal Palace", "The_Crystal_Palace",
    "Joseph Paxton designed the cast-iron and plate-glass building for the Great Exhibition of 1851 in Hyde Park, and it was completed in thirty-nine weeks; its 293,000 panes of glass were made by Chance Brothers; it was moved to Sydenham Hill and rebuilt in a quite different form, and Queen Victoria reopened it on 10 June 1854; a concert room with over 4,000 seats hosted the Handel Festivals for many years, and the central transept held a Great Organ of 4,500 pipes; on 30 November 1936 a fire destroyed the Palace within hours; the park still contains the Crystal Palace Dinosaurs of 1854.",
    "Cynlluniodd Joseph Paxton yr adeilad haearn bwrw a gwydr ar gyfer Arddangosfa Fawr 1851 yn Hyde Park, a’i gwblhau mewn naw wythnos ar hugain ar ddeg; gwnaed ei 293,000 o gwareli gwydr gan Chance Brothers; fe’i symudwyd i Sydenham Hill a’i ailgodi ar ffurf wahanol iawn, ac ailagorodd y Frenhines Victoria ef ar 10 Mehefin 1854; cynhaliodd neuadd gyngerdd â dros 4,000 o seddau Wyliau Handel am flynyddoedd, ac yn y croes-gorff canol roedd Organ Fawr â 4,500 o bibau; ar 30 Tachwedd 1936 dinistriwyd y Palas gan dân o fewn oriau; mae Deinosoriaid y Palas Grisial o 1854 yn y parc o hyd.")
CITES["pxi-car-tr"] = wp("Trecynon", "Trecynon",
    "Trecynon is a village near Aberdare in the Cynon Valley, which grew after the Llwydcoed ironworks opened in 1800; the earliest building in Trecynon was Hen Dŷ Cwrdd, the oldest Nonconformist chapel in the Cynon Valley, founded in 1751 and rebuilt in 1862; Thomas Evans (Tomos Glyn Cothi) was its minister from 1811 to 1833; it is now a Grade II listed building; Aberdare Park, a Victorian public park, opened in 1869.",
    "Pentref ger Aberdâr yng Nghwm Cynon yw Trecynon, a dyfodd ar ôl i waith haearn Llwydcoed agor yn 1800; yr adeilad cynharaf yn Nhrecynon oedd yr Hen Dŷ Cwrdd, y capel Anghydffurfiol hynaf yng Nghwm Cynon, a sefydlwyd yn 1751 ac a ailgodwyd yn 1862; Thomas Evans (Tomos Glyn Cothi) oedd ei weinidog o 1811 hyd 1833; mae’n adeilad rhestredig Gradd II heddiw; agorodd Parc Aberdâr, parc cyhoeddus o oes Victoria, yn 1869.")
ADD["caradog-griffith-rhys-jones"] = dict(en=[
    "## The Crystal Palace",
    "The great hall where the Côr Mawr sang was Joseph Paxton’s palace of iron and glass, built in only thirty-nine weeks for the Great Exhibition of 1851 in Hyde Park, with 293,000 panes of glass. It was rebuilt in a new form at Sydenham, where Queen Victoria reopened it in 1854. Its concert room seated more than 4,000, it was home to the Handel Festivals, and a Great Organ of 4,500 pipes stood in the central transept. On 30 November 1936 fire destroyed it within hours, though the stone dinosaurs of 1854 still stand in its park.[[cite:pxi-car-cp]]",
    "## Hen Dŷ Cwrdd",
    "His chapel in Trecynon, Hen Dŷ Cwrdd, was the first building in the village and the oldest Nonconformist chapel in the Cynon valley. It was founded in 1751 and rebuilt in 1862, and Tomos Glyn Cothi was its minister from 1811 to 1833.[[cite:pxi-car-tr,pi-carad-dwb]]",
], cy=[
    "## Y Palas Grisial",
    "Y neuadd fawr lle canodd y Côr Mawr oedd palas haearn a gwydr Joseph Paxton, a godwyd mewn naw wythnos ar hugain ar ddeg yn unig ar gyfer Arddangosfa Fawr 1851 yn Hyde Park, gyda 293,000 o gwareli gwydr. Fe’i hailgodwyd ar ffurf newydd yn Sydenham, lle ailagorodd y Frenhines Victoria ef yn 1854. Roedd lle i dros 4,000 yn ei neuadd gyngerdd, yno y cynhelid Gwyliau Handel, a safai Organ Fawr â 4,500 o bibau yn y croes-gorff canol. Ar 30 Tachwedd 1936 dinistriwyd ef gan dân o fewn oriau, er bod deinosoriaid carreg 1854 yn sefyll yn ei barc o hyd.[[cite:pxi-car-cp]]",
    "## Yr Hen Dŷ Cwrdd",
    "Ei gapel yn Nhrecynon, yr Hen Dŷ Cwrdd, oedd yr adeilad cyntaf yn y pentref a’r capel Anghydffurfiol hynaf yng Nghwm Cynon. Fe’i sefydlwyd yn 1751 a’i ailgodi yn 1862, a Thomos Glyn Cothi oedd ei weinidog o 1811 hyd 1833.[[cite:pxi-car-tr,pi-carad-dwb]]",
])

# ---------------------------------------------------------------- Bill Frost
CITES["pxi-fro-sa"] = wp("Saundersfoot", "Saundersfoot",
    "Saundersfoot, near Tenby, is in the Pembrokeshire Coast National Park; coal had been shipped from the beach for centuries, and in 1829 Parliament gave the Saundersfoot Railway and Harbour Company permission to build the harbour, mainly to export anthracite; by 1837 it had five jetties handling coal and iron ore; the harbour now serves pleasure boats and small fishing charters; the village holds a New Year’s Day swim every year, with more than 1,500 taking part in 2016; the parish had 1,226 inhabitants in 1833.",
    "Saif Saundersfoot, ger Dinbych-y-pysgod, ym Mharc Cenedlaethol Arfordir Penfro; bu glo yn cael ei allforio o’r traeth am ganrifoedd, ac yn 1829 rhoddodd y Senedd ganiatâd i Gwmni Rheilffordd a Harbwr Saundersfoot godi’r harbwr, yn bennaf i allforio glo carreg; erbyn 1837 roedd ganddo bum glanfa yn trin glo a mwyn haearn; mae’r harbwr yn awr yn gwasanaethu cychod pleser a chychod pysgota bach; cynhelir nofio Dydd Calan yn y pentref bob blwyddyn, gyda dros 1,500 yn cymryd rhan yn 2016; roedd 1,226 o drigolion yn y plwyf yn 1833.")
CITES["pxi-fro-sr"] = wp("Saundersfoot Railway", "Saundersfoot_Railway",
    "The railway opened on 1 March 1834 as a horse-worked tramroad of 4 ft gauge, running along the coast from Saundersfoot harbour to Wisemans Bridge and on to the Stepaside and Kilgetty collieries, through a series of short tunnels; it carried high-quality anthracite; it finally closed on the eve of the Second World War; the section from Saundersfoot to Wisemans Bridge is now part of the Pembrokeshire Coast Path, and walkers pass through three tunnels on the old line.",
    "Agorodd y rheilffordd ar 1 Mawrth 1834 yn dramffordd 4 troedfedd a weithid gan geffylau, yn rhedeg ar hyd yr arfordir o harbwr Saundersfoot i Wisemans Bridge ac ymlaen i lofeydd Stepaside a Chilgeti, drwy gyfres o dwneli byr; cariai lo carreg o’r ansawdd gorau; caeodd yn derfynol ar drothwy’r Ail Ryfel Byd; mae’r darn o Saundersfoot i Wisemans Bridge yn awr yn rhan o Lwybr Arfordir Penfro, ac mae cerddwyr yn mynd drwy dri thwnnel ar yr hen lein.")
ADD["bill-frost"] = dict(en=[
    "## Saundersfoot harbour",
    "Bill’s village lies near Tenby in the Pembrokeshire Coast National Park. Coal had been shipped from its beach for centuries, and in 1829 Parliament allowed the building of a harbour, mainly to send out the anthracite of the district; by 1837 it had five jetties for coal and iron ore. Today it shelters pleasure boats and fishing trips, and every New Year’s Day hundreds of swimmers plunge into its sea, more than 1,500 of them in 2016.[[cite:pxi-fro-sa]]",
    "## The railway through the cliffs",
    "The Saundersfoot Railway opened on 1 March 1834, a tramroad worked by horses that ran along the coast to Wisemans Bridge and on to the collieries of Stepaside and Kilgetty, through a string of short tunnels in the cliffs. It carried anthracite of the finest quality until it closed on the eve of the Second World War. Its track along the shore is now part of the Pembrokeshire Coast Path, and walkers still pass through three of its tunnels.[[cite:pxi-fro-sr]]",
], cy=[
    "## Harbwr Saundersfoot",
    "Saif pentref Bill ger Dinbych-y-pysgod ym Mharc Cenedlaethol Arfordir Penfro. Bu glo yn cael ei gludo o’i draeth am ganrifoedd, ac yn 1829 caniataodd y Senedd godi harbwr, yn bennaf i anfon glo carreg yr ardal allan; erbyn 1837 roedd ganddo bum glanfa ar gyfer glo a mwyn haearn. Heddiw mae’n gysgod i gychod pleser a theithiau pysgota, a phob Dydd Calan mae cannoedd o nofwyr yn plymio i’w fôr, dros 1,500 ohonynt yn 2016.[[cite:pxi-fro-sa]]",
    "## Y rheilffordd drwy’r clogwyni",
    "Agorodd Rheilffordd Saundersfoot ar 1 Mawrth 1834, tramffordd a weithid gan geffylau a redai ar hyd yr arfordir i Wisemans Bridge ac ymlaen i lofeydd Stepaside a Chilgeti, drwy gyfres o dwneli byr yn y clogwyni. Cariai lo carreg o’r ansawdd gorau nes iddi gau ar drothwy’r Ail Ryfel Byd. Mae ei llwybr ar hyd y glannau yn awr yn rhan o Lwybr Arfordir Penfro, ac mae cerddwyr yn dal i fynd drwy dri o’i thwneli.[[cite:pxi-fro-sr]]",
])

# ---------------------------------------------------------------- Daniel James, Gwyrosydd
CITES["pxi-gwy-bl"] = wp("Blaengarw", "Blaengarw",
    "Blaengarw is the uppermost village in Cwm Garw, the valley of the River Garw, in Bridgend county borough, and its name means the head of the valley; it was a mining village of the South Wales coalfield; Daniel James (Gwyrosydd) composed Calon Lân while working at the Blaengarw pit; the Workmen’s Hall, built in 1893, was bought by the community in 2000 and is still used as a community and entertainment centre; the Blaengarw Time Centre is described as the largest Time Bank in Europe; the film Very Annie Mary (2001) was made there.",
    "Blaengarw yw’r pentref uchaf yng Nghwm Garw, ym mwrdeistref sirol Pen-y-bont ar Ogwr, ac ystyr ei enw yw pen y cwm; pentref glofaol ym maes glo’r De ydoedd; cyfansoddodd Daniel James (Gwyrosydd) Calon Lân tra oedd yn gweithio ym mhwll Blaengarw; prynwyd Neuadd y Gweithwyr, a godwyd yn 1893, gan y gymuned yn 2000 ac fe’i defnyddir o hyd yn ganolfan gymunedol ac adloniant; disgrifir Canolfan Amser Blaengarw fel Banc Amser mwyaf Ewrop; ffilmiwyd Very Annie Mary (2001) yno.")
ADD["daniel-james-gwyrosydd"] = dict(en=[
    "## Blaengarw",
    "Blaengarw, where Calon Lân was most likely written, is the highest village in Cwm Garw, and its name means the head of the valley. It grew as a mining village of the South Wales coalfield. Its Workmen’s Hall, built in 1893, was bought by the people of the village in 2000 and is still their centre for concerts and gatherings, and the Blaengarw Time Centre is counted the largest time bank in Europe.[[cite:pxi-gwy-bl,pi-gwyr-wiki]]",
], cy=[
    "## Blaengarw",
    "Blaengarw, lle mae’n debyg yr ysgrifennwyd Calon Lân, yw’r pentref uchaf yng Nghwm Garw, ac ystyr ei enw yw pen y cwm. Tyfodd yn bentref glofaol ym maes glo’r De. Prynwyd Neuadd y Gweithwyr, a godwyd yn 1893, gan bobl y pentref yn 2000 a dyma eu canolfan i gyngherddau a chynulliadau o hyd, a chyfrifir Canolfan Amser Blaengarw yn fanc amser mwyaf Ewrop.[[cite:pxi-gwy-bl,pi-gwyr-wiki]]",
])

# ---------------------------------------------------------------- Clara Novello Davies
CITES["pxi-cnd-wc"] = wp("World’s Columbian Exposition", "World%27s_Columbian_Exposition",
    "The fair was held in Chicago from 1 May to 30 October 1893 to celebrate the 400th anniversary of Columbus’s arrival in the New World; more than 27 million people attended; the white staff on its buildings gave the fairgrounds the nickname the White City; the original Ferris wheel, 264 feet high with 36 cars, was built for it; forty-six nations took part; its centrepiece was in Jackson Park, and its layout was designed by John Wellborn Root, Daniel Burnham, Frederick Law Olmsted and Charles B. Atwood; an eisteddfod was held at the exposition.",
    "Cynhaliwyd y ffair yn Chicago o 1 Mai hyd 30 Hydref 1893 i ddathlu pedwar can mlwyddiant glaniad Columbus yn y Byd Newydd; daeth dros 27 miliwn o bobl iddi; rhoddodd y plastr gwyn ar ei hadeiladau’r llysenw y Ddinas Wen i’r ffair; codwyd yr olwyn Ferris gyntaf, 264 troedfedd o uchder gyda 36 o gerbydau, ar ei chyfer; cymerodd chwe gwlad a deugain ran; roedd ei chanolbwynt ym Mharc Jackson, a chynlluniwyd hi gan John Wellborn Root, Daniel Burnham, Frederick Law Olmsted a Charles B. Atwood; cynhaliwyd eisteddfod yn yr arddangosfa.")
ADD["clara-novello-davies"] = dict(en=[
    "## The White City",
    "The fair where her choir triumphed was held in Chicago from May to October 1893 to mark four hundred years since Columbus reached the New World. More than 27 million people came to it, forty-six nations took part, and its gleaming white halls earned it the name of the White City. The first Ferris wheel, 264 feet high, was built for it, and an eisteddfod was held there too.[[cite:pxi-cnd-wc]]",
], cy=[
    "## Y Ddinas Wen",
    "Cynhaliwyd y ffair lle cafodd ei chôr fuddugoliaeth yn Chicago o fis Mai hyd fis Hydref 1893 i nodi pedwar can mlynedd ers i Columbus gyrraedd y Byd Newydd. Daeth dros 27 miliwn o bobl iddi, cymerodd chwe gwlad a deugain ran, ac enillodd ei neuaddau gwyn disglair yr enw y Ddinas Wen iddi. Codwyd yr olwyn Ferris gyntaf, 264 troedfedd o uchder, ar ei chyfer, a chynhaliwyd eisteddfod yno hefyd.[[cite:pxi-cnd-wc]]",
])

# ---------------------------------------------------------------- the Stepney brothers
CITES["pxi-ste-ll"] = wp("Llanelli", "Llanelli",
    "Llanelli is Welsh for St Elli’s parish; the town was industrialised in the early 19th century as the global centre for tinplate production, and tinplate works still operate at Trostre; coal was exported through three small docks; the Stepney family and other prominent families helped develop the town; Llanelly House, an early 18th-century Georgian town house, was built for Thomas Stepney in 1714, when he was member for Carmarthenshire; John Wesley stayed there several times, and the town council bought and restored it; Parc Howard museum holds a collection of Llanelly Pottery; the song Sosban Fach is mostly associated with Llanelli RFC, and the Scarlets have played at Parc y Scarlets since 2008; the Millennium Coastal Path runs 13 miles from Loughor to Pembrey.",
    "Ystyr Llanelli yw llan Elli; diwydiannwyd y dref ar ddechrau’r 19eg ganrif yn brif ganolfan y byd i wneud tunplat, ac mae gwaith tunplat yn dal i weithio yn Nhrostre; allforid glo drwy dri doc bach; helpodd teulu Stepney a theuluoedd blaenllaw eraill i ddatblygu’r dref; codwyd Plas Llanelli, tŷ tref Sioraidd o ddechrau’r 18fed ganrif, i Thomas Stepney yn 1714, pan oedd yn aelod dros sir Gaerfyrddin; arhosodd John Wesley yno sawl gwaith, a phrynodd cyngor y dref ef a’i adfer; mae amgueddfa Parc Howard yn cadw casgliad o Grochenwaith Llanelli; cysylltir y gân Sosban Fach yn bennaf â Chlwb Rygbi Llanelli, ac mae’r Scarlets wedi chwarae ym Mharc y Scarlets er 2008; mae Llwybr Arfordir y Mileniwm yn rhedeg 13 milltir o Gasllwchwr i Ben-bre.")
ADD["stepney-davies"] = dict(en=[
    "## Tinopolis",
    "Llanelli, the parish of St Elli, grew in the early nineteenth century into the world’s great centre of tinplate, and tinplate is still made at Trostre today. Coal from the valleys went out through its three small docks. Among the families who built the town were the Stepneys, and Llanelly House, a fine Georgian town house, was built for Thomas Stepney in 1714; John Wesley stayed there more than once, and the town council has restored it.[[cite:pxi-ste-ll]]",
    "## Sosban Fach",
    "The town has its own song, Sosban Fach, sung above all by the supporters of Llanelli’s rugby team, and the Scarlets have played at Parc y Scarlets since 2008. Parc Howard museum keeps a collection of Llanelly Pottery, and the Millennium Coastal Path runs thirteen miles along the shore from Loughor to Pembrey.[[cite:pxi-ste-ll]]",
], cy=[
    "## Tinopolis",
    "Tyfodd Llanelli, llan Elli, ar ddechrau’r bedwaredd ganrif ar bymtheg yn brif ganolfan tunplat y byd, ac mae tunplat yn dal i gael ei wneud yn Nhrostre heddiw. Âi glo’r cymoedd allan drwy ei thri doc bach. Ymhlith y teuluoedd a gododd y dref roedd y Stepneys, a chodwyd Plas Llanelli, tŷ tref Sioraidd hardd, i Thomas Stepney yn 1714; arhosodd John Wesley yno fwy nag unwaith, ac mae cyngor y dref wedi ei adfer.[[cite:pxi-ste-ll]]",
    "## Sosban Fach",
    "Mae gan y dref ei chân ei hun, Sosban Fach, a genir yn anad dim gan gefnogwyr tîm rygbi Llanelli, ac mae’r Scarlets wedi chwarae ym Mharc y Scarlets er 2008. Mae amgueddfa Parc Howard yn cadw casgliad o Grochenwaith Llanelli, ac mae Llwybr Arfordir y Mileniwm yn rhedeg dair milltir ar ddeg ar hyd y glannau o Gasllwchwr i Ben-bre.[[cite:pxi-ste-ll]]",
])

# ---------------------------------------------------------------- Arafon
CITES["pxi-ara-ml"] = wp("Mynydd Llandygai", "Mynydd_Llandygai",
    "Mynydd Llandygái is a small, partly forested hill at the start of the Glyderau ridge, with the village at its base, at the edge of Snowdonia National Park, about 1,000 feet above sea level; the village is known for two parallel rows of semi-detached cottages built in the 19th century for workers at the Penrhyn quarry, first mentioned in the 1841 census; each house had about an acre of land, sufficient to feed the family; Lord Penrhyn laid out a village of 60 cottages close to the quarry; the hill was once named Douglas Hill, and the name was changed in the 1930s because the people did not want to be associated with Douglas, part of the Penrhyn family name; the village has changed little since it was built.",
    "Bryn bychan, rhannol goediog ar ddechrau cefnen y Glyderau yw Mynydd Llandygái, gyda’r pentref wrth ei droed, ar ymyl Parc Cenedlaethol Eryri, tua 1,000 troedfedd uwchlaw’r môr; mae’r pentref yn adnabyddus am ddwy res gyfochrog o fythynnod pâr a godwyd yn y 19eg ganrif i weithwyr chwarel y Penrhyn, a enwir gyntaf yng nghyfrifiad 1841; roedd gan bob tŷ tua erw o dir, digon i fwydo’r teulu; gosododd Arglwydd Penrhyn bentref o 60 o fythynnod yn agos at y chwarel; Douglas Hill oedd enw’r bryn gynt, a newidiwyd yr enw yn y 1930au am nad oedd y trigolion am gael eu cysylltu â Douglas, rhan o gyfenw teulu’r Penrhyn; ychydig a newidiodd y pentref ers ei godi.")
CITES["pxi-ara-be"] = wp("Bethesda, Gwynedd", "Bethesda,_Gwynedd",
    "The town was named after the Bethesda Independent Chapel, built in 1820 and enlarged in 1840; its former name was Glanogwen; Jerusalem Chapel was the biggest of the many chapels built in Bethesda during the age of slate, and it holds a slate memorial to the Penrhyn strike; the Great Strike of 1900–1903 at the Penrhyn quarry is described as the longest industrial dispute in British history; in 2001, 77.5 per cent of the people were Welsh-speaking; the Carneddau bound the town to the east; the population was 4,735 in 2011.",
    "Enwyd y dref ar ôl Capel Annibynnol Bethesda, a godwyd yn 1820 a’i helaethu yn 1840; Glanogwen oedd ei hen enw; capel Jerwsalem oedd y mwyaf o’r capeli niferus a godwyd ym Methesda yn oes y llechi, ac ynddo mae cofeb lechen i streic y Penrhyn; disgrifir Streic Fawr 1900–1903 yn chwarel y Penrhyn fel yr anghydfod diwydiannol hwyaf yn hanes Prydain; yn 2001 roedd 77.5 y cant o’r bobl yn siarad Cymraeg; mae’r Carneddau yn ffin i’r dref i’r dwyrain; roedd 4,735 o bobl yno yn 2011.")
CITES["pxi-ara-pq"] = wp("Penrhyn Quarry", "Penrhyn_Quarry",
    "Penrhyn Quarry was the world’s largest slate quarry at the end of the nineteenth century; its main pit is nearly a mile long and 1,200 feet deep; at its height it was worked by nearly 3,000 quarrymen; it is still Britain’s largest slate quarry, with a workforce now nearer 200; the Velocity zip line flies over an abandoned and partially flooded part of the quarry.",
    "Chwarel y Penrhyn oedd chwarel lechi fwyaf y byd ar ddiwedd y bedwaredd ganrif ar bymtheg; mae ei phrif bwll bron yn filltir o hyd a 1,200 troedfedd o ddyfnder; yn ei hanterth roedd bron i 3,000 o chwarelwyr yn gweithio yno; hi yw chwarel lechi fwyaf Prydain o hyd, gyda tua 200 o weithwyr heddiw; mae’r wifren wib Velocity yn hedfan dros ran wag o’r chwarel sydd wedi’i boddi’n rhannol.")
ADD["arafon"] = dict(en=[
    "## Mynydd Llandygái",
    "Arafon’s village stands about a thousand feet up, at the foot of the hill that begins the long ridge of the Glyderau. It was built in the nineteenth century as two long rows of cottages for the men of the Penrhyn quarry, sixty in all, each with about an acre of land, enough to feed a family. The hill was once called Douglas Hill, after the Douglas-Pennants, but in the 1930s the people chose to drop that name, and the village has changed little since it was built.[[cite:pxi-ara-ml]]",
    "## Bethesda",
    "Below the quarry lies Bethesda, once called Glanogwen, which took its name from the Independent chapel of Bethesda, built in 1820. Jerusalem was the largest of its many chapels, and it holds a slate memorial to the Penrhyn strike, which is counted the longest industrial dispute in British history. The town lies under the Carneddau, and more than three in four of its people spoke Welsh in 2001.[[cite:pxi-ara-be]]",
    "## The great pit",
    "The main pit of the Penrhyn quarry is nearly a mile long and 1,200 feet deep. At its height nearly 3,000 quarrymen worked there. It is still the largest slate quarry in Britain, with some two hundred workers today, and the Velocity zip line now flies over an old flooded corner of the workings.[[cite:pxi-ara-pq]]",
], cy=[
    "## Mynydd Llandygái",
    "Saif pentref Arafon tua mil o droedfeddi i fyny, wrth droed y bryn sy’n dechrau cefnen hir y Glyderau. Fe’i codwyd yn y bedwaredd ganrif ar bymtheg yn ddwy res hir o fythynnod i ddynion chwarel y Penrhyn, trigain i gyd, gyda thua erw o dir i bob un, digon i fwydo teulu. Douglas Hill oedd enw’r bryn gynt, ar ôl y Douglas-Pennants, ond yn y 1930au dewisodd y bobl ollwng yr enw hwnnw, ac ychydig a newidiodd y pentref ers ei godi.[[cite:pxi-ara-ml]]",
    "## Bethesda",
    "O dan y chwarel saif Bethesda, Glanogwen gynt, a gafodd ei henw o gapel Annibynnol Bethesda, a godwyd yn 1820. Jerwsalem oedd y mwyaf o’i chapeli niferus, ac ynddo mae cofeb lechen i streic y Penrhyn, a gyfrifir yr anghydfod diwydiannol hwyaf yn hanes Prydain. Saif y dref o dan y Carneddau, ac roedd mwy na thri o bob pedwar o’i phobl yn siarad Cymraeg yn 2001.[[cite:pxi-ara-be]]",
    "## Y twll mawr",
    "Mae prif bwll chwarel y Penrhyn bron yn filltir o hyd a 1,200 troedfedd o ddyfnder. Yn ei hanterth roedd bron i 3,000 o chwarelwyr yn gweithio yno. Hi yw chwarel lechi fwyaf Prydain o hyd, gyda tua dau gant o weithwyr heddiw, ac mae’r wifren wib Velocity yn hedfan dros hen gornel o’r gweithfeydd sydd dan ddŵr.[[cite:pxi-ara-pq]]",
])

# ---------------------------------------------------------------- Richard Pennant
CITES["pxi-rpe-ra"] = wp("Penrhyn Quarry Railway", "Penrhyn_Quarry_Railway",
    "The railway carried slate from the Penrhyn quarry near Bethesda to Port Penrhyn near Bangor and was around six miles long; construction began on 2 September 1800 under Benjamin Wyatt, and the first slate train ran on 25 June 1801; it was one of the earliest overground narrow gauge railways in the world; it used horses, gravity and three balanced inclines, the longest 220 yards, and the cost of carriage fell from 4 shillings to 1 shilling a ton; a rebuilt line without inclines carried its first steam-hauled train on 3 October 1879; the locomotives Blanche and Linda (1893) were sold to the Ffestiniog Railway, where they still run, and Charles (1882) is preserved; the railway closed on 24 July 1962.",
    "Cariai’r rheilffordd lechi o chwarel y Penrhyn ger Bethesda i Borth Penrhyn ger Bangor ac roedd tua chwe milltir o hyd; dechreuwyd ei hadeiladu ar 2 Medi 1800 dan Benjamin Wyatt, a rhedodd y trên llechi cyntaf ar 25 Mehefin 1801; roedd yn un o’r rheilffyrdd cul cyntaf ar wyneb y tir yn y byd; defnyddiai geffylau, disgyrchiant a thair inclên gytbwys, a’r hwyaf yn 220 llath, a gostyngodd cost cludo o 4 swllt i 1 swllt y dunnell; rhedodd y trên ager cyntaf ar lein newydd heb inclên ar 3 Hydref 1879; gwerthwyd yr injans Blanche a Linda (1893) i Reilffordd Ffestiniog, lle maent yn rhedeg o hyd, a chedwir Charles (1882); caeodd y rheilffordd ar 24 Gorffennaf 1962.")
ADD["richard-pennant"] = dict(en=[
    "## The quarry railway",
    "Building of the Penrhyn Quarry Railway began on 2 September 1800 under Benjamin Wyatt, and the first train of slate ran down on 25 June 1801. The line was about six miles long and used horses, gravity and three inclines, the longest of them 220 yards, and it cut the cost of carrying a ton of slate from four shillings to one. Rebuilt for steam in 1879, it ran until 1962, and two of its engines, Blanche and Linda, of 1893, still work on the Ffestiniog Railway.[[cite:pxi-rpe-ra]]",
], cy=[
    "## Rheilffordd y chwarel",
    "Dechreuwyd codi Rheilffordd Chwarel y Penrhyn ar 2 Medi 1800 dan Benjamin Wyatt, a rhedodd y trên llechi cyntaf i lawr ar 25 Mehefin 1801. Roedd y lein tua chwe milltir o hyd ac yn defnyddio ceffylau, disgyrchiant a thair inclên, a’r hwyaf ohonynt yn 220 llath, a gostyngodd gost cludo tunnell o lechi o bedwar swllt i un. Fe’i hailgodwyd ar gyfer ager yn 1879, a rhedodd hyd 1962, ac mae dwy o’i hinjans, Blanche a Linda, o 1893, yn dal i weithio ar Reilffordd Ffestiniog.[[cite:pxi-rpe-ra]]",
])

# ---------------------------------------------------------------- George Douglas-Pennant
CITES["pxi-gdp-pc"] = wp("Penrhyn Castle", "Penrhyn_Castle",
    "Ednyfed Fychan, seneschal to Llywelyn the Great, was the ancestor who first received the land; in the 15th century his descendant Gwilym ap Griffith built a fortified manor house and chapel at Penrhyn; in the 1780s Samuel Wyatt rebuilt the medieval house as a castellated Gothic castle; from 1822 to 1837 Thomas Hopper rebuilt it for George Hay Dawkins-Pennant as a Neo-Norman castle, generally considered his best work; the Drawing Room is the reconstructed great hall of the medieval house; Queen Victoria and Prince Albert stayed there in 1859, and a one-ton slate bed was made for the visit; Edward Douglas-Pennant assembled most of the art collection, with works by Canaletto and Richard Wilson; the castle passed to the National Trust in 1951; it is Grade I listed, and Cadw calls it one of the most important country houses in Wales.",
    "Ednyfed Fychan, distain Llywelyn Fawr, oedd yr hynafiad a gafodd y tir gyntaf; yn y 15fed ganrif cododd ei ddisgynnydd Gwilym ap Gruffudd faenordy caerog a chapel yn y Penrhyn; yn y 1780au ailgododd Samuel Wyatt yr hen dŷ yn gastell Gothig â bylchfuriau; o 1822 hyd 1837 ailgododd Thomas Hopper ef i George Hay Dawkins-Pennant yn gastell Neo-Normanaidd, a ystyrir ei waith gorau; yr Ystafell Groeso yw neuadd fawr y tŷ canoloesol wedi’i hailgodi; arhosodd y Frenhines Victoria a’r Tywysog Albert yno yn 1859, a gwnaed gwely llechen tunnell o bwysau ar gyfer yr ymweliad; Edward Douglas-Pennant a gasglodd y rhan fwyaf o’r casgliad celf, gyda gweithiau gan Canaletto a Richard Wilson; aeth y castell i’r Ymddiriedolaeth Genedlaethol yn 1951; mae’n rhestredig Gradd I, a geilw Cadw ef yn un o blastai pwysicaf Cymru.")
ADD["george-douglas-pennant"] = dict(en=[
    "## The house of Ednyfed’s heirs",
    "The land at Penrhyn was first granted to Ednyfed Fychan, steward to Llywelyn the Great, and in the fifteenth century his descendant Gwilym ap Gruffudd built a fortified manor house and chapel there. In the 1780s Samuel Wyatt turned the old house into a castle in the Gothic manner, and the great hall of the medieval house survives inside, rebuilt as the Drawing Room.[[cite:pxi-gdp-pc]]",
    "## Hopper’s castle",
    "Between 1822 and 1837 the architect Thomas Hopper rebuilt Penrhyn as a great castle in the Norman style for George Hay Dawkins-Pennant, and it is counted his finest work. Queen Victoria and Prince Albert stayed there in 1859, and a bed of slate weighing a ton was made for the visit. George’s father, Edward, gathered most of its pictures, among them works by Canaletto and the Welsh painter Richard Wilson. The castle passed to the National Trust in 1951, and Cadw counts it among the most important country houses in Wales.[[cite:pxi-gdp-pc,sl-wiki-lordpenrhyn2]]",
], cy=[
    "## Tŷ etifeddion Ednyfed",
    "Rhoddwyd tir y Penrhyn gyntaf i Ednyfed Fychan, distain Llywelyn Fawr, ac yn y bymthegfed ganrif cododd ei ddisgynnydd Gwilym ap Gruffudd faenordy caerog a chapel yno. Yn y 1780au trodd Samuel Wyatt yr hen dŷ yn gastell yn y dull Gothig, ac mae neuadd fawr y tŷ canoloesol wedi goroesi y tu mewn, wedi’i hailgodi fel yr Ystafell Groeso.[[cite:pxi-gdp-pc]]",
    "## Castell Hopper",
    "Rhwng 1822 a 1837 ailgododd y pensaer Thomas Hopper y Penrhyn yn gastell mawr yn y dull Normanaidd i George Hay Dawkins-Pennant, a chyfrifir ef yn waith gorau iddo. Arhosodd y Frenhines Victoria a’r Tywysog Albert yno yn 1859, a gwnaed gwely o lechen yn pwyso tunnell ar gyfer yr ymweliad. Edward, tad George, a gasglodd y rhan fwyaf o’i luniau, yn eu plith weithiau gan Canaletto a’r arlunydd Cymreig Richard Wilson. Aeth y castell i’r Ymddiriedolaeth Genedlaethol yn 1951, ac mae Cadw yn ei gyfrif ymhlith plastai pwysicaf Cymru.[[cite:pxi-gdp-pc,sl-wiki-lordpenrhyn2]]",
])
