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
    "The lists of Brychan’s children differ from book to book. The shortest names twelve and the longest sixty-three, and most give twenty-four. Many of them, the old lists say, travelled from Brecon to Cornwall and north Devon, and the villages there still carry their names: Morwenna at Morwenstow, Endelienta at St Endellion, Mabyn at St Mabyn, Clether at St Clether, Minver at St Minver, Teath at St Teath, Wenna at St Wenn and Issey at St Issey.[[cite:sa-brychan-wiki,pw-bry-wiki]]",
    "About twenty holy wells in Wales and Cornwall are linked with his children, among them the wells of Cynog, Tudful, Dwynwen, Dogfan, Nectan, Morwenna, Endelienta, Cain, Mabyn and Wenna. People came to them for water, for prayer and for healing, and the wells kept the names of the saints.[[cite:pw-bry-wiki]]",
], cy=[
    "## Y plant yng Nghernyw",
    "Mae rhestrau plant Brychan yn wahanol o lyfr i lyfr. Mae’r byrraf yn enwi deuddeg a’r hiraf drigain a thri, ac mae’r rhan fwyaf yn rhoi pedwar ar hugain. Teithiodd llawer ohonyn nhw, medd yr hen restrau, o Aberhonddu i Gernyw ac i ogledd Dyfnaint, ac mae’r pentrefi yno’n dal i gario’u henwau: Morwenna yn Morwenstow, Endelienta yn St Endellion, Mabyn yn St Mabyn, Clether yn St Clether, Minver yn St Minver, Teath yn St Teath, Wenna yn St Wenn ac Issey yn St Issey.[[cite:sa-brychan-wiki,pw-bry-wiki]]",
    "Mae tua ugain o ffynhonnau sanctaidd yng Nghymru a Chernyw yn gysylltiedig â’i blant, yn eu plith ffynhonnau Cynog, Tudful, Dwynwen, Dogfan, Nectan, Morwenna, Endelienta, Cain, Mabyn a Wenna. Deuai pobl atyn nhw am ddŵr, i weddïo ac am iachâd, a chadwodd y ffynhonnau enwau’r saint.[[cite:pw-bry-wiki]]",
])

GROW["urien-rheged"] = dict(en=[
    "## The land of Rheged",
    "Taliesin calls Urien the ruler of Llwyfenydd, the valley of the Lyvennet in Westmorland, as well as of Rheged and Catraeth. Most scholars place his kingdom across much of today’s Cumbria and into Dumfries and Galloway, with Carlisle as its chief seat, and at times it reached into Yorkshire. The name may live on at Dunragit in Galloway, perhaps ‘the fort of Rheged’.[[cite:ps-rheged-wiki,rm-rheged-wiki]]",
    "In 2012 archaeologists dug at Trusty’s Hill, near Gatehouse of Fleet in Galloway, and read it as a royal centre of Rheged from about the year 600, the age of Urien’s sons and grandsons. The people of those hills spoke Cumbric, close to Old Welsh, and they kept the name the Welsh still give themselves: Cymry lives on in Cumberland and Cumbria.[[cite:ps-rheged-wiki]]",
    "## His kin and his line",
    "Llywarch Hen, the old warrior of the englynion, was Urien’s cousin, the son of his father’s brother Elidir Lydanwyn. Urien’s son Rhun, says the History of the Britons, baptised Edwin of Northumbria, and Rhun’s granddaughter Rhiainfellt married Oswiu, king of Northumbria, probably in 638.[[cite:pxa-cyf-rh,rm-rheged-wiki,ho-hb]]",
], cy=[
    "## Gwlad Rheged",
    "Mae Taliesin yn galw Urien yn deyrn Llwyfenydd, dyffryn afon Lyvennet yn Westmorland, yn ogystal â Rheged a Chatraeth. Mae’r rhan fwyaf o ysgolheigion yn gosod ei deyrnas ar draws llawer o Gumbria heddiw ac i mewn i Dumfries a Galloway, gyda Chaer Liwelydd yn brif lys iddi, ac ar adegau cyrhaeddai i swydd Efrog. Efallai fod yr enw’n byw yn Dunragit yn Galloway, ‘caer Rheged’ o bosib.[[cite:ps-rheged-wiki,rm-rheged-wiki]]",
    "Yn 2012 bu archaeolegwyr yn cloddio yn Trusty’s Hill, ger Gatehouse of Fleet yn Galloway, a’i ddehongli fel canolfan frenhinol i Rheged o tua’r flwyddyn 600, oes meibion ac wyrion Urien. Siaradai pobl y bryniau hynny Gymbreg, yn agos at yr Hen Gymraeg, a chadwon nhw’r enw y mae’r Cymry’n dal i’w roi arnyn nhw’u hunain: mae Cymry yn byw yn yr enwau Cumberland a Cumbria.[[cite:ps-rheged-wiki]]",
    "## Ei geraint a’i linach",
    "Roedd Llywarch Hen, hen ryfelwr yr englynion, yn gefnder i Urien, yn fab i Elidir Lydanwyn, brawd ei dad. Bedyddiodd Rhun, mab Urien, Edwin o Northumbria, medd Hanes y Brythoniaid, a phriododd Rhiainfellt, wyres Rhun, ag Oswiu, brenin Northumbria, yn 638 yn ôl pob tebyg.[[cite:pxa-cyf-rh,rm-rheged-wiki,ho-hb]]",
])
