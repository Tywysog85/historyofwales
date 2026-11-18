"""Full pages for the Age of Saints people whose short text is in src/long.py or data.py (3-minute pages, Ifan,
17 November 2026: "Yes, write all 55"). GROW[person id] = the new text, added after the short text. Loaded by
src/person_long.py (grow())."""
from person_long_common import wp

CITES = {}
GROW = {}

# Already three minutes or more: written up as they stand, so that they read like the other person pages.
for _k in ("illtud", "dewi-sant", "arthur"):
    GROW[_k] = dict(en=[], cy=[])

CITES["pw-bry-wiki"] = wp("Brychan", "Brychan",
    "The children of Brychan who settled in Cornwall gave their names to Cornish churches and villages: Adwen at Advent, Cleder at St Clether, Endelient at St Endellion, Mabon at St Mabyn, Menfre at St Minver, Morwenna at Morwenstow, Tethe at St Teath, Wenna at St Wenn and Yse at St Issey; around twenty holy wells in Wales and Cornwall have been linked with Brychan’s children, among them Cynog, Tydfil, Dwynwen, Dogfan, Nectan, Morwenna, Endelienta, Keyne, Mabyn and Wenna; such wells were visited for water, prayer and healing, and many became closely connected with the saints whose names they carried.",
    "Rhoddodd plant Brychan a ymsefydlodd yng Nghernyw eu henwau i eglwysi a phentrefi yno: Adwen yn Advent, Cleder yn St Clether, Endelient yn St Endellion, Mabon yn St Mabyn, Menfre yn St Minver, Morwenna yn Morwenstow, Tethe yn St Teath, Wenna yn St Wenn ac Yse yn St Issey; cysylltwyd tua ugain o ffynhonnau sanctaidd yng Nghymru a Chernyw â phlant Brychan, yn eu plith Cynog, Tudful, Dwynwen, Dogfan, Nectan, Morwenna, Endelienta, Cain, Mabyn a Wenna; deuai pobl at y ffynhonnau am ddŵr, i weddïo ac am iachâd, a daeth llawer ohonyn nhw’n perthyn yn agos i’r saint a roddodd eu henwau iddyn nhw.")

GROW["brychan"] = dict(en=[
    "## The children in Cornwall",
    "The lists of Brychan’s children differ from book to book. The shortest names twelve and the longest sixty-three, and the legend of Saint Nectan, kept at Hartland in north Devon, gives twenty-four, all of whom, it says, became saints and lived as hermits in Devon and Cornwall. The villages there still carry their names: Morwenna at Morwenstow, Endelienta at St Endellion, Mabyn at St Mabyn, Clether at St Clether, Minver at St Minver, Teath at St Teath, Wenna at St Wenn and Issey at St Issey.[[cite:g45-lbs-brychan,g28-bg-brychan,g02-dwb-brychan]]",
    "Their memory lived on in Wales and Cornwall alike. Fifteenth-century glass in the church of St Neot in Cornwall shows Brychan with a lap full of children; places called Llys Brychan, Brychan’s court, lie near Llansoy in Gwent and under Garn Goch in Carmarthenshire; and Dafydd ap Gwilym asked Dwynwen’s help ‘for the sake of the soul of Brychan Yrth with the mighty arms’.[[cite:g45-lbs-brychan,g28-bg-brychan]]",
], cy=[
    "## Y plant yng Nghernyw",
    "Mae rhestrau plant Brychan yn wahanol o lyfr i lyfr. Mae’r byrraf yn enwi deuddeg a’r hiraf drigain a thri, ac mae chwedl Sant Nectan, a gedwid yn Hartland yng ngogledd Dyfnaint, yn rhoi pedwar ar hugain, a phob un ohonyn nhw, meddai, yn sant a fu’n byw fel meudwy yn Nyfnaint a Chernyw. Mae’r pentrefi yno’n dal i gario’u henwau: Morwenna yn Morwenstow, Endelienta yn St Endellion, Mabyn yn St Mabyn, Clether yn St Clether, Minver yn St Minver, Teath yn St Teath, Wenna yn St Wenn ac Issey yn St Issey.[[cite:g45-lbs-brychan,g28-bg-brychan,g02-dwb-brychan]]",
    "Parhaodd y cof amdanyn nhw yng Nghymru a Chernyw fel ei gilydd. Mae gwydr o’r bymthegfed ganrif yn eglwys St Neot yng Nghernyw yn dangos Brychan â’i arffed yn llawn o blant; mae lleoedd o’r enw Llys Brychan ger Llan-soe yng Ngwent a than Garn Goch yn Sir Gaerfyrddin; a gofynnodd Dafydd ap Gwilym am gymorth Dwynwen er mwyn enaid Brychan Yrth, y breichiau cryfion.[[cite:g45-lbs-brychan,g28-bg-brychan]]",
])

GROW["urien-rheged"] = dict(en=[
    "## The land of Rheged",
    "Taliesin calls Urien ‘the ruler of Catraeth’ and the protector of Rheged, and likens him to ‘a wave that governs Llwyfenydd’. Where Rheged lay has long been uncertain: many historians have placed it around Carlisle and Cumbria, but the excavation at Trusty’s Hill now points to Galloway as its heartland.[[cite:g45-mj-spoils,g29-mj-urien-rheged,g45-guard-rheged,g45-oxbow-rheged]]",
    "In 2012 archaeologists dug at Trusty’s Hill, near Gatehouse of Fleet in Galloway. Around the year 600, the age of Urien’s sons and grandsons, its summit was fortified with a timber-laced stone rampart, with a king’s hall, a smith’s workshop working gold, silver, bronze and iron, and carved symbols at the entrance where kings were made; the excavators judge it very likely the royal seat of Rheged. The name the Britons of the North took for themselves, Cymry, is still kept in Cumberland, ‘the land of the Cymry’.[[cite:g45-guard-rheged,g45-oxbow-rheged,g29-lloyd-cymry]]",
    "## His kin and his line",
    "Llywarch Hen, the old warrior of the englynion, was Urien’s cousin, the son of his father’s brother Elidir Lydanwyn. Urien’s son Rhun, says the History of the Britons, baptised Edwin of Northumbria, and Rhun’s granddaughter Rhiainfellt married Oswiu, king of Northumbria.[[cite:ps-llywarch,ho-hb]]",
], cy=[
    "## Gwlad Rheged",
    "Mae Taliesin yn galw Urien yn llyw Catraeth ac yn amddiffynnydd Rheged, ac yn ei gymharu â thon sy’n llywodraethu Llwyfenydd. Bu’n ansicr ers tro ble’r oedd Rheged: gosododd llawer o haneswyr hi o gwmpas Caerliwelydd a Chumbria, ond mae’r cloddio yn Trusty’s Hill bellach yn cyfeirio at Galloway fel ei chalon.[[cite:g45-mj-spoils,g29-mj-urien-rheged,g45-guard-rheged,g45-oxbow-rheged]]",
    "Yn 2012 bu archaeolegwyr yn cloddio yn Trusty’s Hill, ger Gatehouse of Fleet yn Galloway. Tua’r flwyddyn 600, oes meibion ac wyrion Urien, cafodd copa’r bryn ei gaeru â rhagfur carreg wedi’i atgyfnerthu â choed, gyda neuadd brenin, gweithdy gof a weithiai aur, arian, efydd a haearn, a symbolau cerfiedig wrth y fynedfa lle gwneid brenhinoedd; barn y cloddwyr yw mai hwn yn debyg iawn oedd llys brenhinol Rheged. Mae’r enw a gymerodd Brythoniaid y Gogledd arnynt eu hunain, Cymry, yn dal yn fyw yn Cumberland, ‘gwlad y Cymry’.[[cite:g45-guard-rheged,g45-oxbow-rheged,g29-lloyd-cymry]]",
    "## Ei geraint a’i linach",
    "Roedd Llywarch Hen, hen ryfelwr yr englynion, yn gefnder i Urien, yn fab i Elidir Lydanwyn, brawd ei dad. Bedyddiodd Rhun, mab Urien, Edwin o Northumbria, medd Hanes y Brythoniaid, a phriododd Rhiainfellt, wyres Rhun, ag Oswiu, brenin Northumbria.[[cite:ps-llywarch,ho-hb]]",
])
