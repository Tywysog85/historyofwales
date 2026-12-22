"""The fuller place pages, monuments of Wales, batch 11, part 21 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled standing stones in Arfon, on and beside the old
Glynllifon estate between Caernarfon and Clynnog: Maen Llwyd in Glynllifon (CN143, listed by Cadw under Clynnog),
the Glynllifon standing stone (CN356, Llandwrog) and the Penbryn Mawr standing stone (CN373, Llanllyfni).
Page id "standing-stones-of-glynllifon", pinned at Maen Llwyd.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night11.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered, so no Coflein cite is given) and old printed accounts read on archive.org:
E. L. Barnwell, 'On Pillar-Stones in Wales', Archaeologia Cambrensis, 4th series, vol. 6 (October 1875), pp. 299-300
and 303-304 (the Glynllifon stone, No. 1 of his plates); W. Wynn Williams, 'The Maen Hir in Glynllivon Park', letter in
the same number, pp. 381-382 (the dig of 7 September 1875); 'List of Early British Remains in Wales', Caernarvonshire
south of the Seiont, Archaeologia Cambrensis, 3rd series, vol. 1 (1855), p. 179; T. L. D. J. P., 'Segontiaci',
Archaeologia Cambrensis, vol. 2 (1847), pp. 102-103; 'Englynion y Bedeu', The Myvyrian Archaiology of Wales (Denbigh,
1870), p. 65, stanzas 2 and 3 with the variant 'Llivon'; Thomas Pennant, Tours in Wales, ed. Rhys (1883), vol. II,
pp. 388 and 391 (the Llyfni, Glynllifon and Cilmin Troed-ddu); Samuel Lewis, Topographical Dictionary of Wales, vol. 2
(1834), 'Llandwrog' and 'Llanllyvni'; F. G. Wynn's note of 1876 (reused key m14-wynn1876); Geiriadur Prifysgol Cymru
for llwyd, glyn, maen hir, pen, bryn and mawr (reused keys m18-gpc-llwyd, m17-gpc-glyn, m16-gpc-maen, m18-gpc-pen,
m18-gpc-bryn, m18-gpc-mawr).
Care taken: Barnwell (9 ft high, 3 ft broad, "close within one of the entrances to Glynllifon Park, between Clynnog and
Carnarvon") and Wynn Williams (9 ft above ground, "within the Park walls", which he calls the Maen Llwyd) describe the
stone Cadw records as Maen Llwyd (2.9 m): Cadw's record names the 1875 dig on the east side. The 1855 list's maen hir
"close to the road-side, just within the park wall" is not named: the page gives its words and says only that they
match the 1875 descriptions. The 1847 writer's "Stele" of Gwaewyr Gurgoffri between the Llifon and the Llyfni is not
tied by him to a named stone: the page gives his words, and that Frederick Wynn in 1875 took Maen Llwyd for that grave.
The Hon. Frederick Wynn of 1875 and the F. G. Wynn who wrote from Glynllifon in 1876 are not said to be one man.
The second line of the Englynion stanza is not translated (its sense is not plain); only the first line is given in
English. Wynn Williams's doubts (an urn of "somewhat of a Roman shape", cremation in the 6th century) are told as his;
Cadw's date for the urn (probably Early Bronze Age) is given in the site's voice. The markings Wynn Williams put down
to weathering are not tied to the slots Cadw records. No dig or find is claimed at CN356 or CN373.
Distances from lat/lon (Cadw points; Dinas Dinlle 53.0814, -4.335, Clynnog 53.022, -4.366, Segontium 53.137, -4.266 from
src/places*.py; Bachwen 53.01891, -4.37525 from file 14): Maen Llwyd to the Glynllifon stone 1.2 miles (NE, 40 deg);
Maen Llwyd to Penbryn Mawr 0.9 mile (E, 99 deg); the Glynllifon stone to Penbryn Mawr 1.1 miles (S, 171 deg); Maen
Llwyd to Dinas Dinlle 1.4 miles (NNW, 338 deg); the Glynllifon stone to Dinas Dinlle 1.4 miles (WNW, 289 deg); Maen
Llwyd to Clynnog 3.3 miles (SSW, 213.5 deg), to Bachwen 3.7 miles (SW, 217 deg), to Segontium 5.7 miles (NNE, 24 deg).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices; never the forbidden word for a minor ruler in the site's own
words. New sources have the prefix m21-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_SCAN = ("scan on the Internet Archive", "sgan ar yr Internet Archive")
_ACBY = ("Archaeologia Cambrensis, journal of the Cambrian Archaeological Association (" + _SCAN[0] + ")",
         "Archaeologia Cambrensis, cylchgrawn Cymdeithas Hynafiaethau Cymru (" + _SCAN[1] + ")")
_ML = "m21-cadw-maenllwyd"
_GS = "m21-cadw-glynllifon"
_PM = "m21-cadw-penbrynmawr"
_ALL3 = _ML + "," + _GS + "," + _PM
_BW = "m21-barnwell1875"
_WW = "m21-williams1875"
_L55 = "m21-list1855"
_SEG = "m21-segontiaci1847"
_MYV = "m21-myv1870"
_PEN = "m21-pennant-glynllifon"
_LLD = "m21-lewis-llandwrog"
_LLL = "m21-lewis-llanllyfni"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_ML] = src(
    "Cadw: CN143", "Cadw: CN143", "Maen Llwyd in Glynllifon, Clynnog, scheduled monument CN143", *_CADW,
    "Cadw’s description: a large standing stone, probably of the Bronze Age, 2.9 m high; its base roughly four-sided, the north and east sides 1.2 m wide, the west 0.9 m and the south 0.65 m; strong striated lines run down the north face, with seven small slots 0.30 m long, 0.75–1 cm wide and 2.0 cm deep running diagonally down the face over a spread of 0.34 m; it stands in parkland once part of the Glynllifon estate; an excavation in 1875 on the east side found evidence of a cremation and fragments of an urn, probably of the Early Bronze Age; further digs in 1931 gave pieces of quartz, charcoal and a few small packing stones.",
    "Disgrifiad Cadw: maen hir mawr, o’r Oes Efydd yn ôl pob tebyg, 2.9 m o uchder; ei fôn yn fras yn bedair ochr, yr ochrau gogleddol a dwyreiniol yn 1.2 m o led, y gorllewinol yn 0.9 m a’r ddeheuol yn 0.65 m; mae llinellau rhychog cryf yn rhedeg i lawr yr wyneb gogleddol, gyda saith hollt fach 0.30 m o hyd, 0.75–1 cm o led a 2.0 cm o ddyfnder yn rhedeg yn groeslinol i lawr yr wyneb dros led o 0.34 m; saif mewn parcdir a fu unwaith yn rhan o stad Glynllifon; cafwyd mewn cloddiad yn 1875 ar yr ochr ddwyreiniol olion amlosgiad a darnau o wrn, o’r Oes Efydd Gynnar yn ôl pob tebyg; rhoddodd cloddiadau pellach yn 1931 ddarnau o gwarts, golosg ac ychydig o gerrig pacio bach.",
    url=_AM + "130412-maen-llwyd-in-glynllifon-clynnog")
CITES[_GS] = src(
    "Cadw: CN356", "Cadw: CN356", "Glynllifon Standing Stone, Llandwrog, scheduled monument CN356", *_CADW,
    "Cadw’s description: an impressive standing stone, probably of the Bronze Age; a large narrow block 2 m high, 0.8 m thick and 0.7 m wide.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg; bloc mawr cul 2 m o uchder, 0.8 m o drwch a 0.7 m o led.",
    url=_AM + "129797-glynllifon-standing-stone-llandwrog")
CITES[_PM] = src(
    "Cadw: CN373", "Cadw: CN373", "Penbryn Mawr Standing Stone, Llanllyfni, scheduled monument CN373", *_CADW,
    "Cadw’s description: an impressive standing stone, probably of the Bronze Age; a tall thin stone tapering to a rounded point, 1.7 m high, 0.5 m thick and 0.4 m wide.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg; maen tal tenau yn meinhau i flaen crwn, 1.7 m o uchder, 0.5 m o drwch a 0.4 m o led.",
    url=_AM + "130972-penbryn-mawr-standing-stone-llanllyfni")
CITES[_BW] = src(
    "Barnwell, Arch. Camb. 1875, pp. 299–300, 303–304", "Barnwell, Arch. Camb. 1875, tt. 299–300, 303–304",
    "E. L. Barnwell, ‘On Pillar-Stones in Wales’, Archaeologia Cambrensis, 4th series, vol. 6 (October 1875), pp. 299–300 and 303–304, with the plate ‘Pillar-Stones.—No. 1’ (list of illustrations: ‘Pillar-Stones.—No. 1. Glyn.’)", *_ACBY,
    "p. 300: ‘The evidence that the maenhir is or was nothing more than a tombstone, or a funeral monument, is so extensive and so conclusive that it is unnecessary to discuss the question.’ pp. 303–304: of the Welsh meini hirion, ‘the first of which stands close within one of the entrances to Glynllifon Park, between Clynnog and Carnarvon. It is hard even to surmise whether this has always been a single pillar or not. There is not the slightest indication of any other stones having existed near it, nor is there a vestige of a tumulus’; ‘It measures 9 ft. in height and 3 ft. in breadth. How far under the soil it extends has not, it is believed, been ascertained. If an opinion, however, may be offered, it has always been a solitary stone, marking a burial-place.’",
    "t. 300: ‘The evidence that the maenhir is or was nothing more than a tombstone, or a funeral monument, is so extensive and so conclusive that it is unnecessary to discuss the question.’ tt. 303–304: am feini hirion Cymru, ‘the first of which stands close within one of the entrances to Glynllifon Park, between Clynnog and Carnarvon. It is hard even to surmise whether this has always been a single pillar or not. There is not the slightest indication of any other stones having existed near it, nor is there a vestige of a tumulus’; ‘It measures 9 ft. in height and 3 ft. in breadth. How far under the soil it extends has not, it is believed, been ascertained. If an opinion, however, may be offered, it has always been a solitary stone, marking a burial-place.’",
    url=_IA + "sim_archaeologia-cambrensis_1875-10_6_24")
CITES[_WW] = src(
    "Wynn Williams, Arch. Camb. 1875, pp. 381–382", "Wynn Williams, Arch. Camb. 1875, tt. 381–382",
    "W. Wynn Williams, ‘The Maen Hir in Glynllivon Park’, letter, Archaeologia Cambrensis, 4th series, vol. 6 (October 1875), Correspondence, pp. 381–382", *_ACBY,
    "The Hon. Frederick Wynn asked him to examine ‘some markings upon the Maen Hir within the Park walls, traditionally said to mark the grave of “Gwydion ab Don”’; he went on Tuesday 7 September; the markings were ‘attributable simply to the weathering of soft places in the stone’; Wynn proposed digging at the foot; ‘The stone, which is 9 feet high above ground, has its sides facing east and west. The east side is nearly flat, and so I fixed upon that side’; a trench about 2 ft deep; ‘at a distance of 3 feet from the stone and 2 feet 6 inches below the surface of the ground the workmen came upon a layer of calcined bone mixed with charred wood’; pieces of the urn, ‘apparently broken by the weight of the soil ages ago’; earth and urn contents sifted, ‘no article either for use or ornament’; urn about 8 in high, 7 in across the mouth, 4½ in across the bottom, ‘not been turned on the lathe, and is without ornamentation’; ‘This is the only instance in these parts, within my experience, of the finding of an interment marked outwardly by a Maen hir for a headstone.’ Wynn later dug on the west side and found nothing; he suggested the grave was that of ‘Guaynuyn Gurgoffri, a Cattraeth hero’, quoting the Englynion y Beddau, ‘Bed Guaynuyn Gurgoffri rhung lluvan a llyfni’; Williams thought it might be neither, as the urn ‘has somewhat of a Roman shape’ and he knew no warrant for cremation among the Britons in the 6th century, ‘when both Gwydion and Guaynuyn flourished’; he calls the stone ‘the Maen Llwyd’.",
    "Gofynnodd yr Anrh. Frederick Wynn iddo archwilio ‘some markings upon the Maen Hir within the Park walls, traditionally said to mark the grave of “Gwydion ab Don”’; aeth yno ddydd Mawrth 7 Medi; roedd y marciau yn ‘attributable simply to the weathering of soft places in the stone’; cynigiodd Wynn gloddio wrth y troed; ‘The stone, which is 9 feet high above ground, has its sides facing east and west. The east side is nearly flat, and so I fixed upon that side’; ffos tua 2 droedfedd o ddyfnder; ‘at a distance of 3 feet from the stone and 2 feet 6 inches below the surface of the ground the workmen came upon a layer of calcined bone mixed with charred wood’; darnau o’r wrn, ‘apparently broken by the weight of the soil ages ago’; nithiwyd y pridd a chynnwys yr wrn, ‘no article either for use or ornament’; yr wrn tua 8 modfedd o uchder, 7 modfedd ar draws y geg, 4½ modfedd ar draws y gwaelod, ‘not been turned on the lathe, and is without ornamentation’; ‘This is the only instance in these parts, within my experience, of the finding of an interment marked outwardly by a Maen hir for a headstone.’ Cloddiodd Wynn wedyn ar yr ochr orllewinol heb gael dim; awgrymodd mai bedd ‘Guaynuyn Gurgoffri, a Cattraeth hero’ ydoedd, gan ddyfynnu Englynion y Beddau, ‘Bed Guaynuyn Gurgoffri rhung lluvan a llyfni’; tybiai Williams efallai nad oedd yn fedd i’r naill na’r llall, gan fod yr wrn ‘has somewhat of a Roman shape’ ac na wyddai am sail i amlosgi ymhlith y Brythoniaid yn y 6ed ganrif, ‘when both Gwydion and Guaynuyn flourished’; mae’n galw’r maen yn ‘the Maen Llwyd’.",
    url=_IA + "sim_archaeologia-cambrensis_1875-10_6_24")
CITES[_L55] = src(
    "Arch. Camb. 1855, p. 179", "Arch. Camb. 1855, t. 179",
    "‘List of Early British Remains in Wales’, Caernarvonshire, south of the Seiont, Archaeologia Cambrensis, 3rd series, vol. 1 (1855), p. 179", *_ACBY,
    "Under ‘Meini Hirion’: ‘Maen-hir,—In Glynllifon Park, six miles and one furlong south-south-west from Caernarvon, close to the road-side, just within the park wall of Lord Newborough.’ The same list gives ‘Maen-hir,—Near the farm of Graianog, three miles south-by-west from Llanllyfni’.",
    "Dan ‘Meini Hirion’: ‘Maen-hir,—In Glynllifon Park, six miles and one furlong south-south-west from Caernarvon, close to the road-side, just within the park wall of Lord Newborough.’ Mae’r un rhestr yn rhoi ‘Maen-hir,—Near the farm of Graianog, three miles south-by-west from Llanllyfni’.",
    url=_IA + "archaeologiacamb1855unse")
CITES[_SEG] = src(
    "T. L. D. J. P., Arch. Camb. 1847, pp. 102–103", "T. L. D. J. P., Arch. Camb. 1847, tt. 102–103",
    "T. L. D. J. P., ‘Segontiaci’, Archaeologia Cambrensis, vol. 2 (1847), pp. 102–103", *_ACBY,
    "Among the graves of heroes found or recorded in the district of Segontium, ‘the graves of Gwydion ap Don, the astronomer, on Morfa Dinlle’, of Gwallawg on the brook Carrog, of Bedwi on Gallt Tryfan, of Mahon son of Madron on the uplands of Nanlle, ‘and of Gwaewyr Gurgoffri, whose monumental Stele still maintains its upright position between the Llifon and Llyffni rivers’.",
    "Ymhlith beddau arwyr a gafwyd neu a gofnodwyd yn ardal Segontium, ‘the graves of Gwydion ap Don, the astronomer, on Morfa Dinlle’, Gwallawg ar lan nant Carrog, Bedwi ar Allt Tryfan, Mahon fab Madron ar ucheldir Nanlle, ‘and of Gwaewyr Gurgoffri, whose monumental Stele still maintains its upright position between the Llifon and Llyffni rivers’.",
    url=_IA + "archaeologiacamb1847unse")
CITES[_MYV] = src(
    "Myvyrian Archaiology, 1870, p. 65", "Myvyrian Archaiology, 1870, t. 65",
    "‘Englynnion y Bedeu’, in The Myvyrian Archaiology of Wales, collected out of ancient manuscripts (Denbigh, 1870), p. 65, stanzas 2 and 3",
    "The Myvyrian Archaiology (" + _SCAN[0] + ")", "The Myvyrian Archaiology (" + _SCAN[1] + ")",
    "Taken from the book of Thomas Williams the physician, compared with William Salisbury’s book, by Ieuan Fardd. Stanza 2: ‘Bed Guaynuyn gurgoffri rhung lluvan a llyfni / Gur oed ef guir y neb ni rodi’, with the variant ‘Llivon’ for lluvan in the notes. Stanza 3: ‘Bed Guydion ap Donn ym Morva Dinllen / Dan vain dyveillion’.",
    "O lyfr Thomas Williams y Meddyg, wedi’i gymharu â llyfr William Salesbury, gan Ieuan Fardd. Pennill 2: ‘Bed Guaynuyn gurgoffri rhung lluvan a llyfni / Gur oed ef guir y neb ni rodi’, a’r darlleniad amrywiol ‘Llivon’ am lluvan yn y nodiadau. Pennill 3: ‘Bed Guydion ap Donn ym Morva Dinllen / Dan vain dyveillion’.",
    url=_IA + "myvyrianarchaiol00jone")
CITES[_PEN] = src(
    "Pennant, Tours in Wales, II, pp. 388, 391", "Pennant, Tours in Wales, II, tt. 388, 391",
    "Thomas Pennant, Tours in Wales, ed. John Rhys (Caernarvon, 1883), vol. II, pp. 388 and 391",
    "Thomas Pennant (" + _SCAN[0] + ")", "Thomas Pennant (" + _SCAN[1] + ")",
    "p. 388: from Clynnog to Caernarfon ‘a continued plain: the mountains recede gradually from the sea’; ‘Cross the Llyfni, a rapid stream flowing out of Llyn Nanlle.’ p. 391: ‘From Dinas I visited Glynllifon, a house built by the late Sir John Wynne, seated near the little river Llifon, issuing from the Cilgwyn mountain. Cilmen Troed-du, or Cilmin with a black foot, one of the fifteen tribes of North Wales, and nephew to Merfyn Frych, prince of Wales, slain in 841, had his residence on this spot. From him are descended the family of the Glynnes, who took their name from the place.’ The family bear ‘a man’s leg’ in their arms; the story that Cilmin’s leg was stained black when, escaping from a demon whose books he had helped a magician to steal, he leapt a brook and his left leg plunged into the water.",
    "t. 388: o Glynnog i Gaernarfon ‘a continued plain: the mountains recede gradually from the sea’; ‘Cross the Llyfni, a rapid stream flowing out of Llyn Nanlle.’ t. 391: ‘From Dinas I visited Glynllifon, a house built by the late Sir John Wynne, seated near the little river Llifon, issuing from the Cilgwyn mountain. Cilmen Troed-du, or Cilmin with a black foot, one of the fifteen tribes of North Wales, and nephew to Merfyn Frych, prince of Wales, slain in 841, had his residence on this spot. From him are descended the family of the Glynnes, who took their name from the place.’ Mae’r teulu’n dwyn ‘a man’s leg’ yn eu harfbais; y stori i goes Cilmin gael ei duo pan neidiodd dros nant, wrth ddianc rhag cythraul y bu’n helpu dewin i ddwyn ei lyfrau, ac i’w goes chwith suddo i’r dŵr.",
    url=_IA + "toursinwales02penn")
CITES[_LLD] = src(
    "Lewis, 1834: Llandwrog", "Lewis, 1834: Llandwrog",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llandwrog’",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish in the hundred of Uchgorvai, 5 miles (S. by W.) from Carnarvon on the road to Pwllheli; in the ninth century the home of Cilmin Troed Du, one of the fifteen tribes of North Wales, from whom descended the Glynnes of Glynllivon, ancestors of Lord Newborough, ‘who has a noble mansion near the spot, deeply embosomed in trees, and commanding extensive views over St. George’s channel, the Menai strait, the Isle of Anglesey, and the country towards Carnarvon’; Morva Dinlle, ‘a sandy marsh with some clay, comprising two thousand five hundred acres’, enclosed under an act of 1806; barracks for the county militia built in the grounds of Glynllivon between 1770 and 1780, called Fort Williamsburg; the parish ‘mountainous in some parts’ and ‘comprehending a considerable portion of sands’; the church dedicated to St Twrog.",
    "Plwyf yng nghwmwd Uwch Gorfai, 5 milltir (i’r de wrth orllewin) o Gaernarfon ar y ffordd i Bwllheli; yn y nawfed ganrif cartref Cilmin Droed-ddu, un o bymtheg llwyth Gwynedd, y disgynnodd Glynniaid Glynllifon ohono, hynafiaid yr Arglwydd Newborough, ‘who has a noble mansion near the spot, deeply embosomed in trees, and commanding extensive views over St. George’s channel, the Menai strait, the Isle of Anglesey, and the country towards Carnarvon’; Morfa Dinlle, ‘a sandy marsh with some clay, comprising two thousand five hundred acres’, a gaewyd dan ddeddf 1806; barics i filisia’r sir a godwyd yn nhiroedd Glynllifon rhwng 1770 a 1780, a elwid Fort Williamsburg; y plwyf yn ‘mountainous in some parts’ ac yn ‘comprehending a considerable portion of sands’; yr eglwys wedi’i chysegru i Sant Twrog.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLL] = src(
    "Lewis, 1834: Llanllyvni", "Lewis, 1834: Llanllyfni",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanllyvni’",
    "Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")",
    "A parish in the hundred of Uwchgorvai, 7 miles (S. by W.) from Carnarvon; ‘The name of this place is derived from its situation on the river Llyvni, which rises in the Nanlle lakes, in the upper part of the parish, and, after a short course, falls into Carnarvon bay’; ‘the lofty mountain of Snowdon, though eight miles distant, is seen with more strikingly romantic beauty from the parsonage-house, in this parish, than from any other point in the county’; beds of slate crossed by veins of copper; a railroad eight miles long from the quarries to the port of Carnarvon ‘for the conveyance of the slates and other mineral produce’; the church dedicated to St Rhedyw, remembered in a well called Fynnon Rhedyw and ‘a stone called Eisteddva Rhedyw’.",
    "Plwyf yng nghwmwd Uwch Gorfai, 7 milltir (i’r de wrth orllewin) o Gaernarfon; ‘The name of this place is derived from its situation on the river Llyvni, which rises in the Nanlle lakes, in the upper part of the parish, and, after a short course, falls into Carnarvon bay’; ‘the lofty mountain of Snowdon, though eight miles distant, is seen with more strikingly romantic beauty from the parsonage-house, in this parish, than from any other point in the county’; gwelyau llechi wedi’u croesi gan wythiennau copr; rheilffordd wyth milltir o hyd o’r chwareli i borthladd Caernarfon ‘for the conveyance of the slates and other mineral produce’; yr eglwys wedi’i chysegru i Sant Rhedyw, a gofir yn Ffynnon Rhedyw ac yn ‘a stone called Eisteddva Rhedyw’.",
    url=_IA + "topographicaldic12lewi")


LONG["standing-stones-of-glynllifon"] = _page([
    ("Between Caernarfon and Clynnog, where the plain of Arfon runs down to Caernarfon Bay, three standing stones stand within little more than a mile of one another, each protected by law. Maen Llwyd, the grey stone, rises to almost three metres in parkland that was once part of the Glynllifon estate. A second stone stands on the Glynllifon side of Llandwrog, and a third, slender and pointed, on Penbryn Mawr in Llanllyfni. At the foot of Maen Llwyd a cremation burial in an urn was found in 1875, a sign that these stones were raised over the dead.[[cite:" + _ALL3 + "," + _WW + "]]",
     "Rhwng Caernarfon a Chlynnog, lle mae gwastadedd Arfon yn rhedeg i lawr at Fae Caernarfon, saif tri maen hir o fewn ychydig dros filltir i’w gilydd, pob un wedi’i warchod gan y gyfraith. Mae Maen Llwyd yn codi i bron dri metr mewn parcdir a fu unwaith yn rhan o stad Glynllifon. Saif ail faen ar ochr Glynllifon i Landwrog, a thrydydd, main a phigfain, ar Benbryn Mawr yn Llanllyfni. Wrth droed Maen Llwyd cafwyd claddedigaeth amlosgi mewn wrn yn 1875, arwydd i’r meini hyn gael eu codi dros y meirw.[[cite:" + _ALL3 + "," + _WW + "]]"),
    ("|| Kind | Three standing stones, one of them marking a cremation burial[[cite:" + _ALL3 + "]]",
     "|| Math | Tri maen hir, un ohonynt yn nodi claddedigaeth amlosgi[[cite:" + _ALL3 + "]]"),
    ("|| Monuments | Maen Llwyd in Glynllifon (CN143); Glynllifon Standing Stone (CN356); Penbryn Mawr Standing Stone (CN373)[[cite:" + _ALL3 + "]]",
     "|| Henebion | Maen Llwyd yng Nglynllifon (CN143); Maen Hir Glynllifon (CN356); Maen Hir Penbryn Mawr (CN373)[[cite:" + _ALL3 + "]]"),
    ("|| Where | Clynnog, Llandwrog and Llanllyfni, between Caernarfon and Clynnog, Arfon[[cite:" + _ALL3 + "]]",
     "|| Ble | Clynnog, Llandwrog a Llanllyfni, rhwng Caernarfon a Chlynnog, Arfon[[cite:" + _ALL3 + "]]"),
    ("|| Date | Probably Bronze Age; the urn at the foot of Maen Llwyd probably Early Bronze Age[[cite:" + _ALL3 + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg; yr wrn wrth droed Maen Llwyd o’r Oes Efydd Gynnar yn ôl pob tebyg[[cite:" + _ALL3 + "]]"),
    ("|| Heights | Maen Llwyd 2.9 m; the Glynllifon stone 2 m; Penbryn Mawr 1.7 m[[cite:" + _ALL3 + "]]",
     "|| Uchder | Maen Llwyd 2.9 m; maen Glynllifon 2 m; Penbryn Mawr 1.7 m[[cite:" + _ALL3 + "]]"),
    ("|| Dug | Maen Llwyd in 1875 and 1931[[cite:" + _ML + "," + _WW + "]]",
     "|| Cloddio | Maen Llwyd yn 1875 a 1931[[cite:" + _ML + "," + _WW + "]]"),
    ("## Where Do the Stones of Glynllifon Stand?",
     "## Ble Mae Meini Glynllifon yn Sefyll?"),
    ("The three stones lie on the low country south of Caernarfon, between two rivers. Thomas Pennant, travelling this way in the eighteenth century, found the road from Clynnog to Caernarfon ‘a continued plain: the mountains recede gradually from the sea’. On the way he crossed the Llyfni, ‘a rapid stream flowing out of Llyn Nanlle’, and he came to Glynllifon, ‘seated near the little river Llifon, issuing from the Cilgwyn mountain’.[[cite:" + _PEN + "]]",
     "Mae’r tri maen ar y tir isel i’r de o Gaernarfon, rhwng dwy afon. Cafodd Thomas Pennant, wrth deithio’r ffordd hon yn y ddeunawfed ganrif, y ffordd o Glynnog i Gaernarfon yn ‘a continued plain: the mountains recede gradually from the sea’. Ar y ffordd croesodd y Llyfni, ‘a rapid stream flowing out of Llyn Nanlle’, a daeth i Lynllifon, ‘seated near the little river Llifon, issuing from the Cilgwyn mountain’.[[cite:" + _PEN + "]]"),
    ("Samuel Lewis, in his Topographical Dictionary of Wales of 1834, wrote that the Llyfni rises in the Nanlle lakes and, ‘after a short course, falls into Carnarvon bay’, and that the parish of Llanllyfni takes its name from the river. From the parsonage there, he added, ‘the lofty mountain of Snowdon, though eight miles distant, is seen with more strikingly romantic beauty’ than from any other point in the county.[[cite:" + _LLL + "]]",
     "Ysgrifennodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1834, fod y Llyfni yn tarddu yn llynnoedd Nanlle ac, ‘after a short course, falls into Carnarvon bay’, a bod plwyf Llanllyfni yn cymryd ei enw o’r afon. O’r persondy yno, ychwanegodd, ‘the lofty mountain of Snowdon, though eight miles distant, is seen with more strikingly romantic beauty’ nag o unrhyw fan arall yn y sir.[[cite:" + _LLL + "]]"),
    ("The stones are close neighbours. The Glynllifon stone stands 1.2 miles north-east of Maen Llwyd, and Penbryn Mawr 0.9 mile east of Maen Llwyd, so that the three make a small triangle, with the Glynllifon stone 1.1 miles north of Penbryn Mawr. The hillfort of Dinas Dinlle, on the edge of the sea, lies 1.4 miles north-north-west of Maen Llwyd, and the church of Beuno at Clynnog Fawr 3.3 miles to the south-south-west. Segontium, the Roman fort at Caernarfon, is 5.7 miles to the north-north-east.[[cite:" + _ALL3 + "]]",
     "Mae’r meini yn gymdogion agos. Saif maen Glynllifon 1.2 milltir i’r gogledd-ddwyrain o Faen Llwyd, a Phenbryn Mawr 0.9 milltir i’r dwyrain o Faen Llwyd, fel bod y tri yn gwneud triongl bach, a maen Glynllifon 1.1 milltir i’r gogledd o Benbryn Mawr. Mae bryngaer Dinas Dinlle, ar ymyl y môr, 1.4 milltir i’r gogledd-ogledd-orllewin o Faen Llwyd, ac eglwys Beuno yng Nghlynnog Fawr 3.3 milltir i’r de-de-orllewin. Mae Segontium, y gaer Rufeinig yng Nghaernarfon, 5.7 milltir i’r gogledd-ogledd-ddwyrain.[[cite:" + _ALL3 + "]]"),
    ("## The Valley of the Llifon",
     "## Glyn y Llifon"),
    ("Glynllifon is a plain Cymraeg (Welsh) name. A glyn is a long narrow hollow between hills, usually with a stream running through it, a glen or wooded valley, and Glynllifon is the glyn of the Llifon, the little river that Pennant saw.[[cite:m17-gpc-glyn," + _PEN + "]]",
     "Enw Cymraeg plaen yw Glynllifon. Pant hir cul rhwng bryniau yw glyn, fel arfer â nant yn rhedeg drwyddo, cwm coediog, a Glynllifon yw glyn y Llifon, yr afon fach a welodd Pennant.[[cite:m17-gpc-glyn," + _PEN + "]]"),
    ("The place is old in the story of Gwynedd. Pennant wrote that Cilmin Troed-ddu, Cilmin of the black foot, ‘one of the fifteen tribes of North Wales, and nephew to Merfyn Frych, prince of Wales, slain in 841, had his residence on this spot’, and that the family of the Glynnes descended from him and took their name from the place. Their arms carried a man’s leg in black, and the story told why: Cilmin had helped a magician steal a demon’s books, and as he fled he leapt a brook that was to be the end of the chase, and his left leg plunged into the water and took its black colour.[[cite:" + _PEN + "]]",
     "Mae’r lle yn hen yn hanes Gwynedd. Ysgrifennodd Pennant fod Cilmin Droed-ddu, ‘one of the fifteen tribes of North Wales, and nephew to Merfyn Frych, prince of Wales, slain in 841, had his residence on this spot’, a bod teulu’r Glynniaid yn disgyn ohono ac wedi cymryd eu henw o’r lle. Roedd coes dyn mewn du ar eu harfbais, ac roedd y stori yn dweud pam: roedd Cilmin wedi helpu dewin i ddwyn llyfrau cythraul, ac wrth ffoi neidiodd dros nant a oedd i fod yn derfyn yr helfa, a suddodd ei goes chwith i’r dŵr a chymryd ei lliw du.[[cite:" + _PEN + "]]"),
    ("Lewis set Cilmin in Llandwrog in the ninth century and named the Glynnes of Glynllifon as ancestors of Lord Newborough, whose house stood ‘deeply embosomed in trees, and commanding extensive views over St. George’s channel, the Menai strait, the Isle of Anglesey, and the country towards Carnarvon’. Between 1770 and 1780 barracks for the county militia were built in the grounds and called Fort Williamsburg. Below the park lay Morfa Dinlle, ‘a sandy marsh with some clay’ of two thousand five hundred acres, enclosed under an act of 1806.[[cite:" + _LLD + "]]",
     "Gosododd Lewis Gilmin yn Llandwrog yn y nawfed ganrif ac enwi Glynniaid Glynllifon yn hynafiaid yr Arglwydd Newborough, y safai ei dŷ ‘deeply embosomed in trees, and commanding extensive views over St. George’s channel, the Menai strait, the Isle of Anglesey, and the country towards Carnarvon’. Rhwng 1770 a 1780 codwyd barics i filisia’r sir yn y tiroedd a’u galw’n Fort Williamsburg. Islaw’r parc roedd Morfa Dinlle, ‘a sandy marsh with some clay’ o ddwy fil a hanner o erwau, a gaewyd dan ddeddf 1806.[[cite:" + _LLD + "]]"),
    ("The stones are far older than any house or family here. Cadw judges all three to be probably of the Bronze Age, the age when the descendants of the first farmers set great single stones upright in the land. Maen Llwyd stood within the walls of the Glynllifon park when the antiquaries came to it in 1875, and the park kept it.[[cite:" + _ALL3 + "," + _BW + "," + _WW + "]]",
     "Mae’r meini yn llawer hŷn nag unrhyw dŷ neu deulu yma. Mae Cadw yn barnu bod y tri o’r Oes Efydd yn ôl pob tebyg, yr oes pan osododd disgynyddion y ffermwyr cyntaf feini mawr unigol yn unionsyth yn y tir. Safai Maen Llwyd o fewn muriau parc Glynllifon pan ddaeth yr hynafiaethwyr ato yn 1875, a chadwodd y parc ef.[[cite:" + _ALL3 + "," + _BW + "," + _WW + "]]"),
    ("## Maen Llwyd: The Grey Stone",
     "## Maen Llwyd: Y Maen Llwyd"),
    ("Maen Llwyd is the largest of the three. Cadw records a stone 2.9 metres high, its base roughly four-sided: the north and east sides 1.2 metres wide, the west side 0.9 metre and the south side 0.65 metre. Strong striated lines run down its north face, and on that face seven small slots, each 0.30 metre long, between 0.75 and 1 centimetre wide and 2 centimetres deep, run diagonally down the stone over a spread of 0.34 metre.[[cite:" + _ML + "]]",
     "Maen Llwyd yw’r mwyaf o’r tri. Mae Cadw yn cofnodi maen 2.9 metr o uchder, a’i fôn yn fras yn bedair ochr: yr ochrau gogleddol a dwyreiniol yn 1.2 metr o led, yr ochr orllewinol yn 0.9 metr a’r ochr ddeheuol yn 0.65 metr. Mae llinellau rhychog cryf yn rhedeg i lawr ei wyneb gogleddol, ac ar yr wyneb hwnnw mae saith hollt fach, pob un yn 0.30 metr o hyd, rhwng 0.75 ac 1 centimetr o led a 2 gentimetr o ddyfnder, yn rhedeg yn groeslinol i lawr y maen dros led o 0.34 metr.[[cite:" + _ML + "]]"),
    ("The name is as plain as the stone. Maen is stone, and llwyd is the Cymraeg colour between black and white, the colour of ash or lead: ‘grey’, ‘pale’, and also ‘russet, brown’. Maen Llwyd is the grey stone. A maen hir, long stone, is the Cymraeg name for every standing stone of this kind.[[cite:m18-gpc-llwyd,m16-gpc-maen]]",
     "Mae’r enw mor blaen â’r maen. Ystyr maen yw carreg, a llwyd yw’r lliw Cymraeg rhwng du a gwyn, lliw lludw neu blwm: ‘grey’, ‘pale’, a hefyd ‘russet, brown’. Maen Llwyd yw’r maen llwyd. Maen hir yw’r enw Cymraeg ar bob maen hir o’r math hwn.[[cite:m18-gpc-llwyd,m16-gpc-maen]]"),
    ("Cadw lists Maen Llwyd under the community of Clynnog and records that it stands in parkland once part of the Glynllifon estate. The antiquaries of the nineteenth century knew it as the stone by the park entrance. E. L. Barnwell, writing on the pillar-stones of Wales in Archaeologia Cambrensis in October 1875, put it ‘close within one of the entrances to Glynllifon Park, between Clynnog and Carnarvon’, and printed a drawing of it as the first of his plates.[[cite:" + _ML + "," + _BW + "]]",
     "Mae Cadw yn rhestru Maen Llwyd dan gymuned Clynnog ac yn cofnodi ei fod yn sefyll mewn parcdir a fu unwaith yn rhan o stad Glynllifon. Roedd hynafiaethwyr y bedwaredd ganrif ar bymtheg yn ei adnabod fel y maen wrth fynedfa’r parc. Gosododd E. L. Barnwell, wrth ysgrifennu am feini hirion Cymru yn Archaeologia Cambrensis ym mis Hydref 1875, ef ‘close within one of the entrances to Glynllifon Park, between Clynnog and Carnarvon’, ac argraffodd lun ohono fel y cyntaf o’i blatiau.[[cite:" + _ML + "," + _BW + "]]"),
    ("Twenty years before, a list of early British remains in Caernarvonshire, printed in the same journal in 1855, had noted a maen hir ‘In Glynllifon Park, six miles and one furlong south-south-west from Caernarvon, close to the road-side, just within the park wall of Lord Newborough’. The list gives the stone no name, but its words match the place where the writers of 1875 found Maen Llwyd, by an entrance and within the park walls.[[cite:" + _L55 + "," + _BW + "," + _WW + "]]",
     "Ugain mlynedd ynghynt, roedd rhestr o olion Brythonig cynnar yn Sir Gaernarfon, a argraffwyd yn yr un cylchgrawn yn 1855, wedi nodi maen hir ‘In Glynllifon Park, six miles and one furlong south-south-west from Caernarvon, close to the road-side, just within the park wall of Lord Newborough’. Nid yw’r rhestr yn rhoi enw i’r maen, ond mae ei geiriau’n cyfateb i’r man lle cafodd awduron 1875 Faen Llwyd, wrth fynedfa ac o fewn muriau’r parc.[[cite:" + _L55 + "," + _BW + "," + _WW + "]]"),
    ("## What Did Barnwell See?",
     "## Beth a Welodd Barnwell?"),
    ("Barnwell measured the stone at 9 feet high and 3 feet broad. He looked for signs of a group and found none: ‘There is not the slightest indication of any other stones having existed near it, nor is there a vestige of a tumulus.’ How deep it went into the ground, he wrote, had not been found. ‘If an opinion, however, may be offered, it has always been a solitary stone, marking a burial-place.’[[cite:" + _BW + "]]",
     "Mesurodd Barnwell y maen yn 9 troedfedd o uchder a 3 troedfedd o led. Chwiliodd am arwyddion o grŵp ac ni chafodd ddim: ‘There is not the slightest indication of any other stones having existed near it, nor is there a vestige of a tumulus.’ Nid oedd neb wedi canfod, ysgrifennodd, pa mor ddwfn yr âi i’r ddaear. ‘If an opinion, however, may be offered, it has always been a solitary stone, marking a burial-place.’[[cite:" + _BW + "]]"),
    ("That was his view of the standing stones of Wales as a whole. At the start of the same paper he wrote: ‘The evidence that the maenhir is or was nothing more than a tombstone, or a funeral monument, is so extensive and so conclusive that it is unnecessary to discuss the question.’ In the same number of the journal, a dig at Glynllifon put that view to the test.[[cite:" + _BW + "]]",
     "Dyna oedd ei farn am feini hirion Cymru i gyd. Ar ddechrau’r un papur ysgrifennodd: ‘The evidence that the maenhir is or was nothing more than a tombstone, or a funeral monument, is so extensive and so conclusive that it is unnecessary to discuss the question.’ Yn yr un rhifyn o’r cylchgrawn, rhoddodd cloddiad yng Nglynllifon y farn honno ar brawf.[[cite:" + _BW + "]]"),
    ("## The Dig of September 1875",
     "## Cloddiad Medi 1875"),
    ("In the same number of Archaeologia Cambrensis, W. Wynn Williams told what happened. The Hon. Frederick Wynn, newly a member of the Cambrian Archaeological Association, had asked him to come over to Glynllifon and examine ‘some markings upon the Maen Hir within the Park walls, traditionally said to mark the grave of “Gwydion ab Don”’. Williams went on Tuesday 7 September 1875, and judged the markings to be ‘attributable simply to the weathering of soft places in the stone’.[[cite:" + _WW + "]]",
     "Yn yr un rhifyn o Archaeologia Cambrensis, adroddodd W. Wynn Williams yr hyn a ddigwyddodd. Roedd yr Anrhydeddus Frederick Wynn, aelod newydd o Gymdeithas Hynafiaethau Cymru, wedi gofyn iddo ddod draw i Lynllifon i archwilio ‘some markings upon the Maen Hir within the Park walls, traditionally said to mark the grave of “Gwydion ab Don”’. Aeth Williams yno ddydd Mawrth 7 Medi 1875, a barnu bod y marciau yn ‘attributable simply to the weathering of soft places in the stone’.[[cite:" + _WW + "]]"),
    ("Wynn then proposed to dig at the foot of the stone, to learn whether anyone had been buried there, and asked where the trench should go. ‘The stone, which is 9 feet high above ground, has its sides facing east and west,’ Williams wrote. ‘The east side is nearly flat, and so I fixed upon that side.’ A trench about 2 feet deep was opened.[[cite:" + _WW + "]]",
     "Cynigiodd Wynn wedyn gloddio wrth droed y maen, i weld a oedd rhywun wedi’i gladdu yno, a gofynnodd ble y dylai’r ffos fynd. ‘The stone, which is 9 feet high above ground, has its sides facing east and west,’ ysgrifennodd Williams. ‘The east side is nearly flat, and so I fixed upon that side.’ Agorwyd ffos tua 2 droedfedd o ddyfnder.[[cite:" + _WW + "]]"),
    ("The find came quickly. ‘At a distance of 3 feet from the stone and 2 feet 6 inches below the surface of the ground the workmen came upon a layer of calcined bone mixed with charred wood.’ Looking closer, they found pieces of the urn that had held the burnt bones, broken, Williams thought, ‘by the weight of the soil ages ago’. They sifted the earth round about and the contents of the urn, and found ‘no article either for use or ornament’.[[cite:" + _WW + "]]",
     "Daeth y darganfyddiad yn fuan. ‘At a distance of 3 feet from the stone and 2 feet 6 inches below the surface of the ground the workmen came upon a layer of calcined bone mixed with charred wood.’ O edrych yn fanylach, cawsant ddarnau o’r wrn a fu’n dal yr esgyrn llosg, wedi’i thorri, tybiai Williams, ‘by the weight of the soil ages ago’. Nithiwyd y pridd o gwmpas a chynnwys yr wrn, ac ni chafwyd ‘no article either for use or ornament’.[[cite:" + _WW + "]]"),
    ("Enough of the rim and the bottom survived to give the urn’s size: about 8 inches high, 7 inches across the mouth and 4½ inches across the bottom. It had ‘not been turned on the lathe’, and carried no decoration. ‘This is the only instance in these parts, within my experience,’ Williams wrote, ‘of the finding of an interment marked outwardly by a Maen hir for a headstone.’ Wynn dug afterwards on the west side of the stone, and found nothing there.[[cite:" + _WW + "]]",
     "Goroesodd digon o’r ymyl a’r gwaelod i roi maint yr wrn: tua 8 modfedd o uchder, 7 modfedd ar draws y geg a 4½ modfedd ar draws y gwaelod. Nid oedd wedi’i throi ar durn, yn ôl Williams, ac nid oedd addurn arni. ‘This is the only instance in these parts, within my experience,’ ysgrifennodd Williams, ‘of the finding of an interment marked outwardly by a Maen hir for a headstone.’ Cloddiodd Wynn wedyn ar ochr orllewinol y maen, ac ni chafodd ddim yno.[[cite:" + _WW + "]]"),
    ("Cadw’s record sets the find in its age: the excavation of 1875 on the east side found evidence of a cremation and fragments of an urn, probably of the Early Bronze Age. Further digs in 1931 gave pieces of quartz, charcoal and a few small packing stones, the stones once set round the foot to hold the pillar firm.[[cite:" + _ML + "]]",
     "Mae cofnod Cadw yn gosod y darganfyddiad yn ei oes: cafodd cloddiad 1875 ar yr ochr ddwyreiniol olion amlosgiad a darnau o wrn, o’r Oes Efydd Gynnar yn ôl pob tebyg. Rhoddodd cloddiadau pellach yn 1931 ddarnau o gwarts, golosg ac ychydig o gerrig pacio bach, y cerrig a osodwyd unwaith o gwmpas y troed i ddal y piler yn gadarn.[[cite:" + _ML + "]]"),
    ("## Whose Grave Is It?",
     "## Bedd Pwy Yw?"),
    ("The people of the district had their own answer before the spade went in. The stone, Williams wrote, was ‘traditionally said to mark the grave of “Gwydion ab Don”’, Gwydion son of Dôn, the enchanter of the Fourth Branch of the Mabinogi, who raised Lleu Llaw Gyffes at Dinas Dinlleu, the hill of Dinas Dinlle, 1.4 miles from the stone.[[cite:" + _WW + ",ddl-guest-math," + _ML + "]]",
     "Roedd gan bobl yr ardal eu hateb eu hunain cyn i’r rhaw fynd i’r pridd. Dywedid, ysgrifennodd Williams, fod y maen ‘traditionally said to mark the grave of “Gwydion ab Don”’, Gwydion fab Dôn, swynwr Pedwaredd Gainc y Mabinogi, a fagodd Leu Llaw Gyffes yn Ninas Dinlleu, bryn Dinas Dinlle, 1.4 milltir o’r maen.[[cite:" + _WW + ",ddl-guest-math," + _ML + "]]"),
    ("The Stanzas of the Graves, Englynion y Beddau, the old Cymraeg verses that name where the heroes lie, place Gwydion’s grave close by. In the text printed in the Myvyrian Archaiology of Wales the third stanza begins ‘Bed Guydion ap Donn ym Morva Dinllen’, the grave of Gwydion son of Dôn in Morfa Dinlle, the marsh below the fort.[[cite:" + _MYV + "]]",
     "Mae Englynion y Beddau, yr hen benillion Cymraeg sy’n enwi lle mae’r arwyr yn gorwedd, yn gosod bedd Gwydion gerllaw. Yn y testun a argraffwyd yn y Myvyrian Archaiology of Wales mae’r trydydd pennill yn dechrau ‘Bed Guydion ap Donn ym Morva Dinllen’, bedd Gwydion fab Dôn ym Morfa Dinlle, y gors islaw’r gaer.[[cite:" + _MYV + "]]"),
    ("Frederick Wynn looked to the stanza before it. The second stanza reads ‘Bed Guaynuyn gurgoffri rhung lluvan a llyfni’, and the notes give ‘Llivon’ for lluvan: the grave of Gwaewyn Gwrgoffri between the Llifon and the Llyfni. Maen Llwyd stands in exactly that country, between the two rivers, and Wynn suggested that the grave was that of ‘Guaynuyn Gurgoffri, a Cattraeth hero’, a hero of Catraeth.[[cite:" + _MYV + "," + _WW + "]]",
     "Edrychodd Frederick Wynn ar y pennill o’i flaen. Mae’r ail bennill yn darllen ‘Bed Guaynuyn gurgoffri rhung lluvan a llyfni’, ac mae’r nodiadau’n rhoi ‘Llivon’ am lluvan: bedd Gwaewyn Gwrgoffri rhwng y Llifon a’r Llyfni. Saif Maen Llwyd yn union yn y wlad honno, rhwng y ddwy afon, ac awgrymodd Wynn mai bedd ‘Guaynuyn Gurgoffri, a Cattraeth hero’ ydoedd, un o arwyr Catraeth.[[cite:" + _MYV + "," + _WW + "]]"),
    ("The link was not new. In 1847 a writer in Archaeologia Cambrensis signing himself T. L. D. J. P., counting the graves of heroes in the country round Segontium, had named ‘the graves of Gwydion ap Don, the astronomer, on Morfa Dinlle’, and ‘of Gwaewyr Gurgoffri, whose monumental Stele still maintains its upright position between the Llifon and Llyffni rivers’.[[cite:" + _SEG + "]]",
     "Nid oedd y cysylltiad yn newydd. Yn 1847 roedd awdur yn Archaeologia Cambrensis a lofnodai T. L. D. J. P., wrth gyfrif beddau arwyr yn y wlad o gwmpas Segontium, wedi enwi ‘the graves of Gwydion ap Don, the astronomer, on Morfa Dinlle’, ac ‘of Gwaewyr Gurgoffri, whose monumental Stele still maintains its upright position between the Llifon and Llyffni rivers’.[[cite:" + _SEG + "]]"),
    ("Williams himself weighed both names against the urn. It was plain and, to his eye, ‘of somewhat of a Roman shape’, and he knew of no warrant for cremation among the Britons in the sixth century, ‘when both Gwydion and Guaynuyn flourished’.[[cite:" + _WW + "]] The urn is now dated, by Cadw, probably to the Early Bronze Age. The burial lies far back in the age of the stone itself, and the names of Gwydion and Gwaewyn show how the Cymry kept the stone in their own story long afterwards: a great grey pillar between two rivers, remembered as the grave of a hero.[[cite:" + _ML + "," + _SEG + "," + _WW + "]]",
     "Pwysodd Williams ei hun y ddau enw yn erbyn yr wrn. Roedd yn blaen ac, i’w lygad ef, ‘of somewhat of a Roman shape’, ac ni wyddai am sail i amlosgi ymhlith y Brythoniaid yn y chweched ganrif, ‘when both Gwydion and Guaynuyn flourished’.[[cite:" + _WW + "]] Mae Cadw bellach yn dyddio’r wrn i’r Oes Efydd Gynnar yn ôl pob tebyg. Mae’r gladdedigaeth ymhell yn ôl yn oes y maen ei hun, ac mae enwau Gwydion a Gwaewyn yn dangos sut y cadwodd y Cymry’r maen yn eu stori eu hunain ymhell wedyn: piler llwyd mawr rhwng dwy afon, a gofiwyd fel bedd arwr.[[cite:" + _ML + "," + _SEG + "," + _WW + "]]"),
    ("Finds went on coming from the ground nearby. A note signed F. G. Wynn and dated at Glynllifon in March 1876 reported that workmen mending a fence at the farm of Bryn Ivan, about two miles east of Clynnog, had found two urns, one set over the other, the inner one ‘standing perfect, and quite full of calcined bones’. The same rite, the burning of the dead and the burial of the ashes in an urn, was found again within a few miles of Maen Llwyd.[[cite:m14-wynn1876]]",
     "Daliodd y tir gerllaw i roi darganfyddiadau. Adroddodd nodyn a lofnodwyd gan F. G. Wynn ac a ddyddiwyd yng Nglynllifon ym mis Mawrth 1876 fod gweithwyr a oedd yn trwsio clawdd ar fferm Bryn Ifan, tua dwy filltir i’r dwyrain o Glynnog, wedi cael dwy wrn, y naill wedi’i gosod dros y llall, a’r un fewnol yn ‘standing perfect, and quite full of calcined bones’. Cafwyd yr un ddefod, llosgi’r meirw a chladdu’r llwch mewn wrn, unwaith eto o fewn ychydig filltiroedd i Faen Llwyd.[[cite:m14-wynn1876]]"),
    ("## The Glynllifon Standing Stone",
     "## Maen Hir Glynllifon"),
    ("The second stone stands 1.2 miles north-east of Maen Llwyd, in the community of Llandwrog, and Cadw calls it simply the Glynllifon standing stone. It is an impressive stone, probably of the Bronze Age: a large narrow block 2 metres high, 0.8 metre thick and 0.7 metre wide.[[cite:" + _GS + "]]",
     "Saif yr ail faen 1.2 milltir i’r gogledd-ddwyrain o Faen Llwyd, yng nghymuned Llandwrog, ac mae Cadw yn ei alw’n syml yn faen hir Glynllifon. Mae’n faen trawiadol, o’r Oes Efydd yn ôl pob tebyg: bloc mawr cul 2 fetr o uchder, 0.8 metr o drwch a 0.7 metr o led.[[cite:" + _GS + "]]"),
    ("Llandwrog is the parish of Saint Twrog, and Lewis set it 5 miles south by west of Caernarfon on the road to Pwllheli, a parish ‘mountainous in some parts’ that took in ‘a considerable portion of sands’ and part of the marsh of Morfa Dinlle.[[cite:" + _LLD + "]] From the Glynllifon stone, Dinas Dinlle lies 1.4 miles to the west-north-west, on the shore where the marsh meets the sea.[[cite:" + _GS + "]]",
     "Llandwrog yw plwyf Sant Twrog, a gosododd Lewis ef 5 milltir i’r de wrth orllewin o Gaernarfon ar y ffordd i Bwllheli, plwyf ‘mountainous in some parts’ a oedd yn cynnwys ‘a considerable portion of sands’ a rhan o gors Morfa Dinlle.[[cite:" + _LLD + "]] O faen Glynllifon, mae Dinas Dinlle 1.4 milltir i’r gorllewin-ogledd-orllewin, ar y lan lle mae’r gors yn cwrdd â’r môr.[[cite:" + _GS + "]]"),
    ("## Penbryn Mawr",
     "## Penbryn Mawr"),
    ("The third stone stands at Penbryn Mawr in Llanllyfni, 0.9 mile east of Maen Llwyd and 1.1 miles south of the Glynllifon stone. Cadw records an impressive stone, probably of the Bronze Age: tall and thin, tapering to a rounded point, 1.7 metres high, 0.5 metre thick and 0.4 metre wide.[[cite:" + _PM + "]]",
     "Saif y trydydd maen ar Benbryn Mawr yn Llanllyfni, 0.9 milltir i’r dwyrain o Faen Llwyd ac 1.1 milltir i’r de o faen Glynllifon. Mae Cadw yn cofnodi maen trawiadol, o’r Oes Efydd yn ôl pob tebyg: tal a thenau, yn meinhau i flaen crwn, 1.7 metr o uchder, 0.5 metr o drwch a 0.4 metr o led.[[cite:" + _PM + "]]"),
    ("The name reads easily in Cymraeg. Pen is a head, and also a top or summit; bryn is a hill, land rising above the land around it; mawr is large. Penbryn Mawr is the great hill-top, or the top of the great hill.[[cite:m18-gpc-pen,m18-gpc-bryn,m18-gpc-mawr]]",
     "Mae’r enw’n hawdd ei ddarllen yn Gymraeg. Ystyr pen yw pen, a hefyd copa neu frig; bryn yw tir sy’n codi’n uwch na’r tir o’i gwmpas; ac ystyr mawr yw mawr. Penbryn Mawr yw pen y bryn mawr.[[cite:m18-gpc-pen,m18-gpc-bryn,m18-gpc-mawr]]"),
    ("Llanllyfni is the parish of Saint Rhedyw. Lewis wrote that the saint’s tomb in the church had been destroyed about fifty years before his time, but that his memory was kept in a well called Ffynnon Rhedyw and in ‘a stone called Eisteddva Rhedyw’, Rhedyw’s seat. The parish lay on beds of slate crossed by veins of copper, and a railroad eight miles long carried its slate and other mineral produce from the quarries to the port of Caernarfon.[[cite:" + _LLL + "]]",
     "Llanllyfni yw plwyf Sant Rhedyw. Ysgrifennodd Lewis fod bedd y sant yn yr eglwys wedi’i ddinistrio tua hanner can mlynedd cyn ei amser ef, ond bod ei gof yn cael ei gadw mewn ffynnon o’r enw Ffynnon Rhedyw ac yn ‘a stone called Eisteddva Rhedyw’, Eisteddfa Rhedyw. Gorweddai’r plwyf ar welyau llechi wedi’u croesi gan wythiennau copr, a chariai rheilffordd wyth milltir o hyd ei llechi a’i mwynau eraill o’r chwareli i borthladd Caernarfon.[[cite:" + _LLL + "]]"),
    ("The same list of 1855 that noted the Glynllifon stone also gave a maen hir ‘Near the farm of Graianog, three miles south-by-west from Llanllyfni’, a sign of how many such stones the old parishes of Arfon held.[[cite:" + _L55 + "]]",
     "Rhoddodd yr un rhestr o 1855 a nododd faen Glynllifon hefyd faen hir ‘Near the farm of Graianog, three miles south-by-west from Llanllyfni’, arwydd o faint o feini o’r fath a oedd yn hen blwyfi Arfon.[[cite:" + _L55 + "]]"),
    ("## Stones Over the Dead",
     "## Meini Dros y Meirw"),
    ("Maen Llwyd gives the key to the whole group. Barnwell held that a maen hir marked a burial-place, and the trench of 1875 found the burnt bones and the broken urn 3 feet from the foot of the stone, on its flat east face. The 1931 digs found quartz and charcoal there too, with the small packing stones round the base.[[cite:" + _BW + "," + _WW + "," + _ML + "]] No dig is recorded at the Glynllifon stone or at Penbryn Mawr, and what lies beneath them is not known.[[cite:" + _GS + "," + _PM + "]]",
     "Maen Llwyd sy’n rhoi’r allwedd i’r grŵp cyfan. Daliai Barnwell fod maen hir yn nodi man claddu, a chafodd ffos 1875 yr esgyrn llosg a’r wrn doredig 3 troedfedd o droed y maen, ar ei wyneb dwyreiniol gwastad. Cafodd cloddiadau 1931 gwarts a golosg yno hefyd, gyda’r cerrig pacio bach o gwmpas y bôn.[[cite:" + _BW + "," + _WW + "," + _ML + "]] Nid oes cloddiad wedi’i gofnodi wrth faen Glynllifon nac wrth Benbryn Mawr, ac ni wyddys beth sydd oddi tanynt.[[cite:" + _GS + "," + _PM + "]]"),
    ("The first farmers left their own monuments on this coast. At Clynnog, 3.7 miles south-west of Maen Llwyd, stands the burial chamber of Bachwen, its capstone marked with 110 cup-marks, one of the tombs of the age before the standing stones.[[cite:m14-cadw-bachwen]] Further north and inland, the burial chamber of Sling at Llandygai and the standing stones of Pentir and Llanrug carry the same story across Arfon.",
     "Gadawodd y ffermwyr cyntaf eu henebion eu hunain ar yr arfordir hwn. Yng Nghlynnog, 3.7 milltir i’r de-orllewin o Faen Llwyd, saif siambr gladdu Bachwen, a’i maen capan wedi’i farcio â 110 o nodau cwpan, un o feddrodau’r oes cyn y meini hirion.[[cite:m14-cadw-bachwen]] Ymhellach i’r gogledd ac i mewn i’r tir, mae siambr gladdu Sling yn Llandygái a meini hirion Pentir a Llanrug yn cario’r un stori ar draws Arfon."),
    ("## Three Stones Between Two Rivers",
     "## Tri Maen Rhwng Dwy Afon"),
    ("Between the Llifon and the Llyfni, on the plain below the hills of Eryri, three stones still stand where they were raised in the Bronze Age. The tallest, Maen Llwyd, was dug in 1875 and gave up the burnt bones and the broken urn of one of the people of that age, laid at its foot. The poets of the Cymry remembered the country as a place of heroes’ graves, Gwydion son of Dôn in Morfa Dinlle and Gwaewyn Gwrgoffri between the Llifon and the Llyfni, and the estate of Glynllifon kept Maen Llwyd within its walls. The grey stone, the narrow block of Llandwrog and the slender pillar of Penbryn Mawr stand together still, the marks of a people who buried their dead on this shore and set great stones over them.[[cite:" + _ALL3 + "," + _WW + "," + _MYV + "]]",
     "Rhwng y Llifon a’r Llyfni, ar y gwastadedd islaw bryniau Eryri, mae tri maen yn dal i sefyll lle’u codwyd yn yr Oes Efydd. Cloddiwyd y talaf, Maen Llwyd, yn 1875, a rhoddodd i fyny esgyrn llosg a wrn doredig un o bobl yr oes honno, a osodwyd wrth ei droed. Cofiodd beirdd y Cymry’r wlad fel lle beddau arwyr, Gwydion fab Dôn ym Morfa Dinlle a Gwaewyn Gwrgoffri rhwng y Llifon a’r Llyfni, a chadwodd stad Glynllifon Faen Llwyd o fewn ei muriau. Mae’r maen llwyd, bloc cul Llandwrog a philer main Penbryn Mawr yn sefyll gyda’i gilydd o hyd, olion pobl a gladdodd eu meirw ar y lan hon a chodi meini mawr drostynt.[[cite:" + _ALL3 + "," + _WW + "," + _MYV + "]]"),
    ("-> place-dinas-dinlle.html | Dinas Dinlle",
     "-> place-dinas-dinlle.html | Dinas Dinlle"),
    ("-> person-gwydion.html | Gwydion Son of Dôn",
     "-> person-gwydion.html | Gwydion fab Dôn"),
    ("-> person-lleu.html | Lleu Llaw Gyffes",
     "-> person-lleu.html | Lleu Llaw Gyffes"),
    ("-> text-graves.html | The Stanzas of the Graves",
     "-> text-graves.html | Englynion y Beddau"),
    ("-> place-clynnog.html | Clynnog Fawr",
     "-> place-clynnog.html | Clynnog Fawr"),
    ("-> town-clynnog-fawr.html | Clynnog Fawr",
     "-> town-clynnog-fawr.html | Clynnog Fawr"),
    ("-> person-beuno.html | Saint Beuno",
     "-> person-beuno.html | Sant Beuno"),
    ("-> place-bachwen-and-the-monuments-of-clynnog.html | Bachwen and the Monuments of Clynnog",
     "-> place-bachwen-and-the-monuments-of-clynnog.html | Bachwen a Henebion Clynnog"),
    ("-> place-sling-and-the-stones-of-arfon.html | Sling and the Standing Stones of Arfon",
     "-> place-sling-and-the-stones-of-arfon.html | Sling a Meini Hirion Arfon"),
    ("-> town-penygroes.html | Penygroes",
     "-> town-penygroes.html | Pen-y-groes"),
    ("-> town-caernarfon.html | Caernarfon",
     "-> town-caernarfon.html | Caernarfon"),
    ("-> place-segontium.html | Segontium",
     "-> place-segontium.html | Segontium"),
    ("-> place-trerceiri.html | Tre’r Ceiri",
     "-> place-trerceiri.html | Tre’r Ceiri"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> story-stones.html | Standing Stones",
     "-> story-stones.html | Meini Hirion"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddau Mawr Carreg Cymru"),
])


PLACES = [
    ("standing-stones-of-glynllifon", "The Standing Stones of Glynllifon and Llanllyfni", "Meini Hirion Glynllifon a Llanllyfni",
     "ancient", 53.06192, -4.32203, "Bronze Age", "stone", "",
     "Three standing stones between Caernarfon and Clynnog: Maen Llwyd in Glynllifon, over a Bronze Age cremation dug in 1875, the Glynllifon stone at Llandwrog and Penbryn Mawr at Llanllyfni.",
     "Tri maen hir rhwng Caernarfon a Chlynnog: Maen Llwyd yng Nglynllifon, dros amlosgiad o’r Oes Efydd a gloddiwyd yn 1875, maen Glynllifon yn Llandwrog a Phenbryn Mawr yn Llanllyfni."),
]

PHOTOS = {
 "standing-stones-of-glynllifon": ("Glynllifon Standing Stone. - geograph.org.uk - 1277011.jpg", "A standing stone in the parkland at Glynllifon, near Llandwrog", "Maen hir ym mharcdir Glynllifon, ger Llandwrog", "Ray West, CC BY-SA 2.0"),
}
