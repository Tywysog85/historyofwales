"""The fuller place pages, monuments of Wales, batch 35, part 77 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled standing stones of central and western
Carmarthenshire: Llech Ciste Standing Stone, Llanegwad (CM043), Ffos-y-Maen Standing Stone, Llanpumsaint (CM189), and
Maen Gwyn Hir, Llanwinio (CM094). Page id "standing-stones-of-llanegwad-llanpumsaint-and-llanwinio", pinned at
Ffos-y-Maen.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night35.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the Internet Archive:
Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Carmarthenshire' (the rivers), and vol. 2,
'Llanegwad', 'Llanpympsaint' and 'Llanwinio'; S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. II
(1908), pp. 415-416 (Egwad), and vol. III (1911), pp. 225-226 (the Five Saints) and p. 233 (Gwynio); G. Grant Francis,
'The Llanwinio Stone', Archaeologia Cambrensis (1877), pp. 74-75; J. O. Westwood, Lapidarium Walliae, p. 91; A. Hadrian
Allcroft, The Circle and the Cross, vol. 2 (1930), p. 101; the Ministry of Works, List of Ancient Monuments in England
and Wales (1961), pp. 120-122; Geiriadur Prifysgol Cymru for the names.
Reused keys: m50-lewis-llanegwad and m50-cadw-ffynnonnewydd, m50-cadw-meinigwyr (file 50); m06-cadw-llwydion,
m06-cadw-samson, m06-cadw-carnbesi (file 06); m74-cadw-bryneithinog (file 74); cf-cm-lloyd1 (Cantref Mawr) and
cf-gwar-brut (Cantref Gwarthaf); m13-gpc-llech, m16-gpc-maen, m16-gpc-gwyn, m35-gpc-hir.
Care taken: Cadw's "probably" stays for every date; only Llech Ciste and Maen Gwyn Hir are called white quartz, as
their records say; no material is given for Ffos-y-Maen, whose record names none; Llech Ciste is told as leaning,
never as fallen; Ffos-y-Maen "fell" in 1963 in Cadw's own word; the digs of 1963 and 1991 are told only as far as
Cadw's summaries go; no stone is said to be aligned on anything. The Llanwinio Stone is an inscribed stone of the
early Christian centuries, told as part of the parish's story and never as a Bronze Age stone; its readings are left
out, and only the word FILI, which every reader gives, is named. The 1961 list's Llanpumsaint entries are told without
their names, because the scan's letters are unclear. Lewis's "North Wales" for Llanpumsaint is a misprint and is not
repeated. The magician story of Carreg Pumpsaint (Caeo) is left to its own page.
Distances from lat/lon (Cadw: Llech Ciste 51.93364,-4.16246; Ffos-y-Maen 51.93056,-4.30739; Maen Gwyn Hir 51.94193,
-4.56308; file 50: Ffynnon Newydd 51.86876,-4.18822, Meini Gwyr 51.90685,-4.70311; file 06: Cerrig Llwydion
51.96789,-4.36848, Coetan Samson 51.99985,-4.31350, Carn Besi 51.91707,-4.68225; site places: Carmarthen 51.8555,
-4.3053; Dryslwyn 51.862,-4.102; Dinefwr 51.877,-4.018; Abergwili 51.87,-4.28; Whitland 51.818,-4.614; St Clears
51.8180,-4.4990): Llech Ciste to Ffos-y-Maen 6.2 miles W; Ffos-y-Maen to Maen Gwyn Hir 10.9 miles W; Llech Ciste to
Maen Gwyn Hir 17.1 miles W; Llech Ciste 8.1 NE of Carmarthen, 5.6 NNW of Dryslwyn, 7.3 WNW of Dinefwr, 4.6 NNE of
Ffynnon Newydd; Ffos-y-Maen 5.2 N of Carmarthen, 4.3 NNW of Abergwili, 3.7 SE of Cerrig Llwydion, 4.8 S of Coetan
Samson; Maen Gwyn Hir 12.5 WNW of Carmarthen, 6.4 ENE of Meini Gwyr, 5.4 ENE of Carn Besi, 8.8 NNE of Whitland, 9.0
NNW of St Clears.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m77-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWIS1 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834)"
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_LBS = ("S. Baring-Gould and J. Fisher (scan on the Internet Archive)", "S. Baring-Gould a J. Fisher (sgan ar yr Internet Archive)")
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")

_LC = "m77-cadw-llechciste"
_FM = "m77-cadw-ffosymaen"
_MG = "m77-cadw-maengwynhir"
_LCM = "m77-lewis-carmarthenshire"
_LP = "m77-lewis-llanpumsaint"
_LW = "m77-lewis-llanwinio"
_BE = "m77-lbs-egwad"
_B5 = "m77-lbs-pumsaint"
_BG = "m77-lbs-gwynio"
_GF = "m77-francis1877"
_WW = "m77-westwood"
_AC = "m77-allcroft-llanwinio"
_MOW = "m77-mow1961"
_FFOS = "m77-gpc-ffos"
_LE = "m50-lewis-llanegwad"
_LE2 = "m77-lewis-llanegwad"
_FN = "m50-cadw-ffynnonnewydd"
_MGW = "m50-cadw-meinigwyr"
_CL = "m06-cadw-llwydion"
_CS = "m06-cadw-samson"
_CB = "m06-cadw-carnbesi"
_BRE = "m74-cadw-bryneithinog"
_LLOYD = "cf-cm-lloyd1"
_BRUT = "cf-gwar-brut"
_LLECH = "m13-gpc-llech"
_MAEN = "m16-gpc-maen"
_GWYN = "m16-gpc-gwyn"
_HIR = "m35-gpc-hir"
_ALL = _LC + "," + _FM + "," + _MG


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_LC] = src(
    "Cadw: CM043", "Cadw: CM043", "Llech Ciste Standing Stone, Llanegwad, scheduled monument CM043", *_CADW,
    "Cadw’s description: the remains of a white quartz standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and which stands near seeps or springs in a field sloping towards the Goleu Valley. The standing stone is semi-recumbent, now leaning towards the east. It measures 2.3 m in height, 1 by 1 m at the base and is sub-rectangular in section with an irregular pointed tip.",
    "Disgrifiad Cadw: gweddillion maen hir o gwarts gwyn, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), sy’n sefyll ger tarddiannau neu ffynhonnau mewn cae sy’n goleddfu tua Dyffryn Goleu. Mae’r maen hanner ar ei orwedd, ac yn gwyro bellach tua’r dwyrain. Mae’n 2.3 m o uchder, 1 wrth 1 m wrth y bôn, ac yn fras yn betryal ei drawstoriad â blaen pigfain afreolaidd.",
    url=_AM + "130313-llech-ciste-standing-stone-llanegwad")
CITES[_FM] = src(
    "Cadw: CM189", "Cadw: CM189", "Ffos-y-Maen Standing Stone, Llanpumsaint, scheduled monument CM189", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It measures 2.6 m high, 1.3 m wide and 0.8 m deep at the base, is roughly rectangular in cross-section and has an irregular flat top. In 1963 the stone fell and was re-erected; excavation at that time revealed an irregular cobbled area c. 3 to 3.3 m across surrounding the stone socket, as well as a hollow 0.5 m to the north that contained charcoal.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’n 2.6 m o uchder, 1.3 m o led a 0.8 m o ddyfnder wrth y bôn, yn fras yn betryal ei drawstoriad, a’i ben yn wastad afreolaidd. Yn 1963 syrthiodd y maen ac fe’i codwyd eto; datgelodd cloddio bryd hynny ddarn afreolaidd o gerrig crynion tua 3 i 3.3 m ar draws o gwmpas soced y maen, a phant 0.5 m i’r gogledd a oedd yn dal golosg.",
    url=_AM + "129580-ffos-y-maen-standing-stone-llanpumsaint")
CITES[_MG] = src(
    "Cadw: CM094", "Cadw: CM094", "Maen Gwyn Hir, Llanwinio, scheduled monument CM094", *_CADW,
    "Cadw’s description: the remains of a white quartz standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and which now stands in the garden of a house of the same name. The stone was overturned around 1866 to ease ploughing and subsequently became buried. It was re-discovered in 1987, after which excavation in 1991 located the probable original socket, and the stone was then re-erected in that position. It measures 1.4 m high above ground, is 0.8 m wide and 0.3 m deep at the base and has a bluntly pointed top.",
    "Disgrifiad Cadw: gweddillion maen hir o gwarts gwyn, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), sydd bellach yn sefyll yng ngardd tŷ o’r un enw. Dymchwelwyd y maen tua 1866 i hwyluso aredig, ac yna fe’i claddwyd. Fe’i darganfuwyd eto yn 1987, ac wedi hynny daeth cloddio yn 1991 o hyd i’r soced wreiddiol yn ôl pob tebyg, a chodwyd y maen eto yn y safle hwnnw. Mae’n 1.4 m o uchder uwchben y ddaear, 0.8 m o led a 0.3 m o ddyfnder wrth y bôn, a’i flaen yn bŵl ac yn bigfain.",
    url=_AM + "130408-maen-gwyn-hir-llanwinio")
CITES[_LCM] = src(
    "Lewis, 1834, ‘Carmarthenshire’", "Lewis, 1834, ‘Carmarthenshire’", _LEWIS1 + ", ‘Carmarthenshire’", *_LEWIS,
    "The Tywi, ‘running through the centre of the county, collects the great mass of its waters: its chief tributaries from the north are the Gwili, which joins it at Aberguilly; and the Cothi, which rises at Cwm Cothi, near the border of Cardiganshire, and falls into the Towy above the mouth of the Gwili, after a course of about twenty-four miles’.",
    "Mae Tywi, wrth redeg drwy ganol y sir, yn casglu’r rhan fwyaf o’i dyfroedd: ei phrif lednentydd o’r gogledd yw Gwili, sy’n ymuno â hi yn Abergwili, a Chothi, sy’n tarddu yng Nghwm Cothi, ger ffin sir Aberteifi, ac yn llifo i Dywi uwchlaw aber Gwili, ar ôl cwrs o tua phedair milltir ar hugain.",
    url=_IA + "topographicaldic11lewi")
CITES[_LP] = src(
    "Lewis, 1834, ‘Llanpympsaint’", "Lewis, 1834, ‘Llanpympsaint’", _LEWIS2 + ", ‘Llanpympsaint (Llan-y-Pumsaint)’", *_LEWIS,
    "A parish in the hundred of Elvet, county of Carmarthen, 7 miles north of Carmarthen, 548 inhabitants. ‘This parish, the name of which signifies the church of the five saints, is traversed on the east by the turnpike road leading from Carmarthen to Lampeter, and is intersected by the small river Guilly, which has its source in the neighbourhood, and falls into the river Towy at Aberguilly.’ The greater part of the land is enclosed and in a good state of cultivation; ‘the views of the adjacent country are interesting and extensive’. The living was in the patronage of the Vicar of Aberguilly, ‘within which parish this was formerly a chapelry, but separated from it by act of parliament’.",
    "Plwyf yng nghantref (hundred) Elfed, sir Gaerfyrddin, 7 milltir i’r gogledd o Gaerfyrddin, â 548 o drigolion. Mae enw’r plwyf yn golygu eglwys y pum sant; mae’r tyrpeg o Gaerfyrddin i Lanbedr Pont Steffan yn ei groesi ar y dwyrain, ac mae afon fach Gwili, sy’n tarddu yn y gymdogaeth ac yn llifo i Dywi yn Abergwili, yn rhedeg drwyddo. Mae’r rhan fwyaf o’r tir wedi’i gau ac mewn cyflwr da o drin; mae’r golygfeydd o’r wlad gyfagos yn ddiddorol ac yn eang. Roedd y fywoliaeth yn rhodd Ficer Abergwili; capeliaeth yn y plwyf hwnnw oedd hon gynt, ond fe’i gwahanwyd oddi wrtho drwy ddeddf seneddol.",
    url=_IA + "topographicaldic12lewi")
CITES[_LW] = src(
    "Lewis, 1834, ‘Llanwinio’", "Lewis, 1834, ‘Llanwinio’", _LEWIS2 + ", ‘Llanwinio (Llan Wyno)’", *_LEWIS,
    "A parish in the lower division of the hundred of Derllys, county of Carmarthen, 13 miles west-north-west of Carmarthen, 1,024 inhabitants. ‘This parish, which derives its name from the dedication of its church, is situated near the western extremity of the county, on the border of Pembrokeshire, and comprises a large tract of land, of which the greater portion is enclosed and cultivated: it is watered by the small river called Avon Gynin.’ ‘The soil is fertile; and the inhabitants are chiefly employed in agriculture and in the feeding of numerous flocks of sheep. The village is pleasantly situated: an annual fair for sheep is held on the 12th of November.’ ‘The church, dedicated to St. Gwyno, stands near the right bank of the Avon Gynin river.’",
    "Plwyf yn rhaniad isaf cantref (hundred) Derllys, sir Gaerfyrddin, 13 milltir i’r gorllewin-gogledd-orllewin o Gaerfyrddin, â 1,024 o drigolion. Mae’r plwyf yn cael ei enw o gysegriad ei eglwys; saif ger pen gorllewinol y sir, ar ffin Sir Benfro, ac mae’n cynnwys darn mawr o dir, y rhan fwyaf ohono wedi’i gau a’i drin; mae afon fach Cynin yn ei ddyfrhau. Mae’r pridd yn ffrwythlon, ac mae’r trigolion yn gweithio’n bennaf ar y tir ac yn magu diadellau niferus o ddefaid. Mae’r pentref mewn safle dymunol, a chynhelir ffair flynyddol i ddefaid ar 12 Tachwedd. Saif yr eglwys, a gysegrwyd i Sant Gwyno, ger glan dde afon Cynin.",
    url=_IA + "topographicaldic12lewi")
CITES[_LE2] = src(
    "Lewis, 1834, ‘Llanegwad’: the mansion and chapels", "Lewis, 1834, ‘Llanegwad’: y plasty a’r capeli", _LEWIS2 + ", ‘Llanegwad (Llan-Egwad)’", *_LEWIS,
    "At the spot still called ‘Eisteddva-Egwad’ ‘there are the ruins of an ancient and very extensive mansion’; ‘Search was made by N. B. Jones, Esq., within the last few years, for copper-ore, of which a vein was discovered, but it dipped so considerably below the bed of the river, as to render the working of it altogether impracticable’; ‘Near Cothy bridge are the remains of an ancient dilapidated edifice, formerly a chapel of ease to the mother church, but now converted into a stable: there were anciently several other chapels in the parish.’",
    "Yn y llecyn a elwir o hyd yn ‘Eisteddva-Egwad’ mae adfeilion hen blasty helaeth iawn; chwiliodd N. B. Jones, Ysw., am fwyn copr o fewn yr ychydig flynyddoedd diwethaf, a chafwyd gwythïen, ond roedd yn gostwng mor bell islaw gwely’r afon fel na ellid ei gweithio o gwbl; ger pont Cothi mae gweddillion hen adeilad adfeiliedig, a fu gynt yn gapel anwes i’r fam eglwys, ond sydd bellach wedi’i droi’n stabl; roedd sawl capel arall yn y plwyf gynt.",
    url=_IA + "topographicaldic12lewi")
CITES[_BE] = src(
    "Lives of the British Saints II: Egwad", "Lives of the British Saints II: Egwad",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. II (London, 1908), pp. 415–416, ‘S. Egwad, Confessor’", *_LBS,
    "‘Egwad, a son of Cynddilig ab Cenydd ab Gildas, is regarded as the founder of Llanegwad and Llanfynydd, Carmarthenshire, both watered by the Cothi. There is a spot in Llanegwad parish called Eisteddfa Egwad (his Seat), near which he is traditionally supposed to have lived in seclusion as a hermit. Maenor Egwad (his Manor) and Dol Egwad (his Meadow) also occur there. Capel Egwad, in the same parish, is now extinct. His festival day is not known; but Lewis Glyn Cothi, in the fifteenth century, refers to it.’",
    "Ystyrir Egwad, mab Cynddilig ap Cenydd ap Gildas, yn sylfaenydd Llanegwad a Llanfynydd yn Sir Gaerfyrddin, y ddau ar lan Cothi. Mae llecyn ym mhlwyf Llanegwad o’r enw Eisteddfa Egwad, a thraddodiad yw iddo fyw ger yno ar ei ben ei hun fel meudwy. Ceir yno hefyd Faenor Egwad a Dôl Egwad. Mae Capel Egwad, yn yr un plwyf, wedi diflannu. Nid yw dydd ei ŵyl yn hysbys, ond mae Lewys Glyn Cothi, yn y bymthegfed ganrif, yn cyfeirio ati.",
    url=_IA + "livesofbritishsa02bariuoft")
CITES[_B5] = src(
    "Lives of the British Saints III: the Five Saints", "Lives of the British Saints III: y Pum Sant",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. III (London, 1911), pp. 225–226, ‘SS. Gwyn, Gwyno, Gwynoro, Celynin, and Ceitho, Confessors’", *_LBS,
    "The Demetian Calendar, earliest known copy in Cwrtmawr MS 44 (sixteenth century): ‘The Festival of the Five Saints (Y Pumpsaint) is on the Festival of All Saints. These five were brothers, who were born the same time, at one birth, of one woman. Their father was named Cynyr Farfwyn, of the parish of Cynwyl Gaio, in Carmarthenshire; and their names were Gwyn, Gwyno, Gwynoro, Celynin, and Ceitho.’ Additional MS 14,886 (1643–4) has ‘Gwyl Pymsaint’ against 7 January, ‘and this is the festival day which Browne Willis gives for Llanpumpsaint’; in the Book of Llan Dâv they are called ‘Pimp Seint Kair Kaiau’. ‘To the Five Saints is dedicated the church of Llanpumpsaint in Carmarthenshire; also, formerly, a chapel called Pumpsaint, in the parish of Cynwyl Gaio, in the same county. To Ceitho is dedicated Llangeitho, in Cardiganshire.’",
    "Calendr Dyfed, y mae’r copi hynaf hysbys ohono yn llawysgrif Cwrtmawr 44 (yr unfed ganrif ar bymtheg): mae Gŵyl y Pumsaint ar Ŵyl yr Holl Saint; pum brawd oeddent, a aned yr un pryd, ar un enedigaeth, o’r un wraig; Cynyr Farfwyn o blwyf Cynwyl Gaeo yn Sir Gaerfyrddin oedd enw eu tad, a’u henwau oedd Gwyn, Gwyno, Gwynoro, Celynin a Cheitho. Mae gan lawysgrif Additional 14,886 (1643–4) ‘Gwyl Pymsaint’ ar 7 Ionawr, a dyna’r dydd gŵyl a rydd Browne Willis i Lanpumsaint; yn Llyfr Llandaf fe’u gelwir yn ‘Pimp Seint Kair Kaiau’. I’r Pum Sant y cysegrwyd eglwys Llanpumsaint yn Sir Gaerfyrddin, a gynt gapel o’r enw Pumpsaint ym mhlwyf Cynwyl Gaeo yn yr un sir; i Geitho y cysegrwyd Llangeitho yn sir Aberteifi.",
    url=_IA + "livesofbritishsa03bariuoft")
CITES[_BG] = src(
    "Lives of the British Saints III: Gwynio", "Lives of the British Saints III: Gwynio",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. III (London, 1911), p. 233, ‘S. Gwynio, Martyr’", *_LBS,
    "‘In Cardiff MS. 5 (1527), p. 117, there is the following note, in Welsh — “Gwnio of Llanwnio was killed by the Irish (y Gwythel) whilst going to Cil Sant (the Saint’s Retreat), and Ffynnon Gwnio sprang up where his head fell”.’ ‘Llanwynio is a parish in Carmarthenshire, the church of which is dedicated to him, and Cil Sant is about a mile and a half south of the church. The situation of his Holy Well does not appear to be known, but there is a Ffynnon Felan between the church and Cil Sant. Lewis Glyn Cothi mentions “Gwynio Wyn,” Blessed Gwynio.’ Browne Willis gives his festival at Llanwynio on 2 March and on 2 May.",
    "Yn llawysgrif Caerdydd 5 (1527), t. 117, ceir y nodyn hwn yn Gymraeg: lladdwyd Gwnio o Lanwnio gan y Gwyddyl wrth fynd i Gil Sant, a tharddodd Ffynnon Gwnio lle syrthiodd ei ben. Plwyf yn Sir Gaerfyrddin yw Llanwynio, a’i eglwys wedi’i chysegru iddo, ac mae Cil Sant tua milltir a hanner i’r de o’r eglwys. Nid yw safle ei ffynnon sanctaidd yn hysbys, ond mae Ffynnon Felan rhwng yr eglwys a Chil Sant. Mae Lewys Glyn Cothi yn sôn am ‘Gwynio Wyn’, Gwynio fendigaid. Mae Browne Willis yn rhoi ei ŵyl yn Llanwynio ar 2 Mawrth ac ar 2 Mai.",
    url=_IA + "livesofbritishsa03bariuoft")
CITES[_GF] = src(
    "Grant Francis, 1877, ‘The Llanwinio Stone’", "Grant Francis, 1877, ‘The Llanwinio Stone’",
    "G. Grant Francis, ‘The Llanwinio Stone’, letter of 28 October 1876, Archaeologia Cambrensis, fourth series, vol. 8 (1877), pp. 74–75",
    "Archaeologia Cambrensis (scan on the Internet Archive)", "Archaeologia Cambrensis (sgan ar yr Internet Archive)",
    "On the authority of seven named persons, the stone ‘was discovered in 1846, at Llanwinio Carn, when making foundations for a new church’; Grant Francis learnt that ‘the original had been secured by the late Mr. Ab. Adam, and removed to Middleton Hall, where, on going over, I found it stowed away against the wall of some outlying sheds. With the assistance of some labourers it was soon brought out to the light of day’; careful rubbings were made ‘and eventually exhibited in the Hall at Abergavenny’ at the Cambrian Archaeological Association’s meeting of August 1876.",
    "Ar awdurdod saith o bobl a enwir, darganfuwyd y maen yn 1846 yng Ngharn Llanwinio wrth osod sylfeini eglwys newydd; clywodd Grant Francis fod y diweddar Mr Ab. Adam wedi diogelu’r maen gwreiddiol a’i symud i Neuadd Middleton, lle cafodd ef, wrth fynd draw, y maen wedi’i adael yn erbyn mur rhai siediau allan; gyda help rhai gweithwyr fe’i dygwyd yn fuan i olau dydd; gwnaed rhwbiadau gofalus a’u dangos yn y Neuadd yn y Fenni yng nghyfarfod Cymdeithas Hynafiaethau Cambria ym mis Awst 1876.",
    url=_IA + "sim_archaeologia-cambrensis_1877-01_8_29")
CITES[_WW] = src(
    "Westwood, Lapidarium Walliae, p. 91", "Westwood, Lapidarium Walliae, t. 91",
    "J. O. Westwood, Lapidarium Walliae: The Early Inscribed and Sculptured Stones of Wales (Oxford, 1876–1879), p. 91 and plate XLVII, fig. 2, ‘The Llanwinio Stone’",
    "J. O. Westwood (scan on the Internet Archive)", "J. O. Westwood (sgan ar yr Internet Archive)",
    "‘a stone about 4 feet high and 15 inches wide, found in 1846 in digging the foundations of a new church at Llanwinio Carn, and subsequently removed to Middleton Hall near Llandeilo by Mr. Ab. Adam, and which bears on its face an incised cross within an oval and an inscription’; the Latin inscription includes the word FILI; there are Ogham inscriptions on the left and right sides.",
    "maen tua 4 troedfedd o uchder a 15 modfedd o led, a gafwyd yn 1846 wrth gloddio sylfeini eglwys newydd yng Ngharn Llanwinio, ac a symudwyd wedyn gan Mr Ab. Adam i Neuadd Middleton ger Llandeilo; ar ei wyneb mae croes wedi’i naddu o fewn hirgylch, ac arysgrif; mae’r arysgrif Ladin yn cynnwys y gair FILI; mae arysgrifau ogam ar yr ochr chwith a’r ochr dde.",
    url=_IA + "lapidariumwalli00assogoog")
CITES[_AC] = src(
    "Allcroft, 1930, p. 101", "Allcroft, 1930, t. 101",
    "A. Hadrian Allcroft, The Circle and the Cross, vol. 2 (London, 1930), p. 101, quoting the Royal Commission’s Inventory of Carmarthenshire, no. 589",
    "A. Hadrian Allcroft (scan on the Internet Archive)", "A. Hadrian Allcroft (sgan ar yr Internet Archive)",
    "Of Llanwinio one reads ‘that “the churchyard, which is a rough pentagon, suggests the site of an early camp, and the suggestion is strengthened by the proximity of an old cottage named Dan y Gaer (‘below the camp’)”. An early bilingual ogam-stone was found here, with the symbol of the wheeled cross.’",
    "Am Lanwinio darllenir bod y fynwent, sy’n bumochrog arw, yn awgrymu safle hen wersyll, a bod yr awgrym yn cael ei gryfhau gan agosrwydd hen fwthyn o’r enw Dan y Gaer; cafwyd yma faen ogam dwyieithog cynnar, ag arwydd y groes olwynog.",
    url=_IA + "circlecross0002ahad")
CITES[_MOW] = src(
    "Ministry of Works, 1961", "Y Weinyddiaeth Gwaith, 1961",
    "Ministry of Works, List of Ancient Monuments in England and Wales (London, 1961), preface and pp. 120–122: Carmarthenshire",
    "Ministry of Works (scan on the Internet Archive)", "Y Weinyddiaeth Gwaith (sgan ar yr Internet Archive)",
    "The preface: the list ‘includes all monuments in England and Wales listed and remaining under the protection of the Acts on 31st December 1960’. Under Carmarthenshire it names ‘Llanegwad, Llech Ciste standing stones’ and ‘Llanwinio, Maen Gwyn Hir’ among the prehistoric monuments; round barrows and a castle mound under Llanpumsaint; and, among the castles, ‘Llanwinio, Castell-mawr mound and bailey castle’.",
    "Y rhagair: mae’r rhestr yn cynnwys pob heneb yng Nghymru a Lloegr a oedd ar y rhestr ac yn dal dan warchodaeth y Deddfau ar 31 Rhagfyr 1960. O dan Sir Gaerfyrddin mae’n enwi ‘Llanegwad, Llech Ciste standing stones’ a ‘Llanwinio, Maen Gwyn Hir’ ymysg yr henebion cynhanesyddol; crugiau crynion a thomen castell o dan Lanpumsaint; ac, ymysg y cestyll, ‘Llanwinio, Castell-mawr mound and bailey castle’.",
    url=_IA + "in.ernet.dli.2015.117645")
CITES[_FFOS] = src(
    "GPC: ffos", "GPC: ffos", "Geiriadur Prifysgol Cymru, ‘ffos’", *_GPC,
    "ffos, feminine noun, plural ffosydd, borrowed from Latin fossa: ‘ditch, dike, gutter; moat; trench; furrow, groove’.",
    "ffos, enw benywaidd, lluosog ffosydd, benthyg o’r Lladin fossa: ‘Sianel gul a gloddiwyd er mwyn cludo dŵr neu ddreinio tir, clawdd, cwter’.",
    url="https://geiriadur.ac.uk/gpc/servlet?func=entry&id=45998", lang="cy")


# ---------- the page ----------
LONG["standing-stones-of-llanegwad-llanpumsaint-and-llanwinio"] = _page([
    ("Across the heart of Carmarthenshire, from the hills above the Cothi to the western edge of the county by the Pembrokeshire border, three standing stones of the Bronze Age are protected by law, and this page tells them together. Llech Ciste, a leaning pillar of white quartz, stands near springs in the parish of Llanegwad. Ffos-y-Maen, the tallest of the three, stands in Llanpumsaint, the parish of the Five Saints, in the country of the Gwili north of Carmarthen. And Maen Gwyn Hir, the white long stone, stands again in a garden in Llanwinio, more than a century after it was thrown down and buried.[[cite:" + _ALL + "]]",
     "Ar draws calon Sir Gaerfyrddin, o’r bryniau uwchben Cothi hyd at ymyl orllewinol y sir ger ffin Sir Benfro, mae tri maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif Llech Ciste, colofn o gwarts gwyn sy’n gwyro, ger ffynhonnau ym mhlwyf Llanegwad. Saif Ffos-y-Maen, y talaf o’r tri, yn Llanpumsaint, plwyf y Pum Sant, yng ngwlad Gwili i’r gogledd o Gaerfyrddin. A saif Maen Gwyn Hir unwaith eto mewn gardd yn Llanwinio, fwy na chanrif ar ôl iddo gael ei fwrw i lawr a’i gladdu.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the three are short, so I tell them here with their parishes as the old writers described them: Egwad’s parish on the Cothi, the church of the Five Saints on the Gwili, and Gwynio’s church on the Cynin, where a stone carved with a cross and with ogham letters came out of the ground in 1846. Samuel Lewis described these parishes in 1834, and the Lives of the British Saints gathered the stories of their saints.[[cite:" + _ALL + "," + _LE + "," + _LP + "," + _LW + "," + _BE + "," + _B5 + "," + _BG + "]]",
     "Mae cofnodion Cadw am y tri yn fyr, felly rwy’n eu hadrodd yma gyda’u plwyfi fel y disgrifiodd yr hen awduron hwy: plwyf Egwad ar Gothi, eglwys y Pum Sant ar Wili, ac eglwys Gwynio ar Gynin, lle daeth maen â chroes ac ag ogam wedi’u naddu arno allan o’r ddaear yn 1846. Disgrifiodd Samuel Lewis y plwyfi hyn yn 1834, a chasglodd y Lives of the British Saints hanesion eu seintiau.[[cite:" + _ALL + "," + _LE + "," + _LP + "," + _LW + "," + _BE + "," + _B5 + "," + _BG + "]]"),
    ("|| Kind | Three scheduled standing stones, two of them of white quartz[[cite:" + _ALL + "]]",
     "|| Math | Tri maen hir cofrestredig, dau ohonynt o gwarts gwyn[[cite:" + _ALL + "]]"),
    ("|| Monuments | Llech Ciste Standing Stone, Llanegwad (CM043); Ffos-y-Maen Standing Stone, Llanpumsaint (CM189); Maen Gwyn Hir, Llanwinio (CM094)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Llech Ciste, Llanegwad (CM043); Maen Hir Ffos-y-Maen, Llanpumsaint (CM189); Maen Gwyn Hir, Llanwinio (CM094)[[cite:" + _ALL + "]]"),
    ("|| Where | Central and western Carmarthenshire: Llanegwad, Llanpumsaint and Llanwinio, 17.1 miles from end to end[[cite:" + _ALL + "]]",
     "|| Ble | Canol a gorllewin Sir Gaerfyrddin: Llanegwad, Llanpumsaint a Llanwinio, 17.1 milltir o un pen i’r llall[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Ffos-y-Maen, 2.6 metres high[[cite:" + _FM + "]]",
     "|| Talaf | Ffos-y-Maen, 2.6 metr o uchder[[cite:" + _FM + "]]"),
    ("|| Digs | Ffos-y-Maen in 1963; Maen Gwyn Hir in 1991[[cite:" + _FM + "," + _MG + "]]",
     "|| Cloddio | Ffos-y-Maen yn 1963; Maen Gwyn Hir yn 1991[[cite:" + _FM + "," + _MG + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Ministry of Works list (1961); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MOW + "," + _LE + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; rhestr y Weinyddiaeth Gwaith (1961); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MOW + "," + _LE + "]]"),

    ("## Where Are the Standing Stones of Llanegwad, Llanpumsaint and Llanwinio?",
     "## Ble Mae Meini Hirion Llanegwad, Llanpumsaint a Llanwinio?"),
    ("The three stones lie almost on one line from east to west across the county. Llech Ciste is the most easterly, 8.1 miles north-east of Carmarthen. Ffos-y-Maen stands 6.2 miles west of it, 5.2 miles north of Carmarthen. Maen Gwyn Hir lies a further 10.9 miles to the west, 12.5 miles west-north-west of Carmarthen, so that 17.1 miles separate the first stone from the last.[[cite:" + _ALL + "]]",
     "Mae’r tri maen bron ar un llinell o’r dwyrain i’r gorllewin ar draws y sir. Llech Ciste yw’r mwyaf dwyreiniol, 8.1 milltir i’r gogledd-ddwyrain o Gaerfyrddin. Saif Ffos-y-Maen 6.2 milltir i’r gorllewin ohoni, 5.2 milltir i’r gogledd o Gaerfyrddin. Mae Maen Gwyn Hir 10.9 milltir arall i’r gorllewin, 12.5 milltir i’r gorllewin-gogledd-orllewin o Gaerfyrddin, fel bod 17.1 milltir rhwng y maen cyntaf a’r olaf.[[cite:" + _ALL + "]]"),
    ("Each belongs to a different river. Lewis described the Tywi gathering ‘the great mass’ of the county’s waters, with two chief streams from the north: the Cothi, which rises at Cwm Cothi near the border of Cardiganshire and runs about twenty-four miles to the Tywi, and the Gwili, which joins the Tywi at Abergwili. Llanegwad is the parish of the Cothi, Llanpumsaint the parish where the Gwili rises, and Llanwinio, far to the west, is ‘watered by the small river called Avon Gynin’.[[cite:" + _LCM + "," + _LE + "," + _LP + "," + _LW + "]]",
     "Mae pob un yn perthyn i afon wahanol. Disgrifiodd Lewis Dywi yn casglu’r rhan fwyaf o ddyfroedd y sir, a dwy brif nant yn dod iddi o’r gogledd: Cothi, sy’n tarddu yng Nghwm Cothi ger ffin sir Aberteifi ac yn rhedeg tua phedair milltir ar hugain i Dywi, a Gwili, sy’n ymuno â Thywi yn Abergwili. Llanegwad yw plwyf Cothi, Llanpumsaint yw’r plwyf lle mae Gwili’n tarddu, ac mae Llanwinio, ymhell i’r gorllewin, yn cael ei ddyfrhau, chwedl Lewis, gan ‘afon fach o’r enw Cynin’.[[cite:" + _LCM + "," + _LE + "," + _LP + "," + _LW + "]]"),
    ("Other monuments of the same country are told on their own pages. The henge of Ffynnon Newydd in the Tywi valley is 4.6 miles south-south-west of Llech Ciste. The burial chamber of Cerrig Llwydion in Cynwyl Elfed is 3.7 miles north-west of Ffos-y-Maen, and Coetan Samson 4.8 miles to its north. Maen Gwyn Hir stands 6.4 miles east-north-east of the stone circle of Meini Gwyr and 5.4 miles east-north-east of the cromlech of Carn Besi, one of the monuments round Efailwen.[[cite:" + _FN + "," + _CL + "," + _CS + "," + _MGW + "," + _CB + "," + _ALL + "]]",
     "Adroddir henebion eraill yr un wlad ar eu tudalennau eu hunain. Mae hengor Ffynnon Newydd yn nyffryn Tywi 4.6 milltir i’r de-dde-orllewin o Lech Ciste. Mae siambr gladdu Cerrig Llwydion yng Nghynwyl Elfed 3.7 milltir i’r gogledd-orllewin o Ffos-y-Maen, a Choetan Samson 4.8 milltir i’w gogledd. Saif Maen Gwyn Hir 6.4 milltir i’r dwyrain-gogledd-ddwyrain o gylch cerrig Meini Gwŷr a 5.4 milltir i’r dwyrain-gogledd-ddwyrain o gromlech Carn Besi, un o’r henebion o gwmpas Efail-wen.[[cite:" + _FN + "," + _CL + "," + _CS + "," + _MGW + "," + _CB + "," + _ALL + "]]"),

    ("## Llech Ciste in Llanegwad",
     "## Llech Ciste yn Llanegwad"),
    ("Cadw records Llech Ciste as the remains of ‘a white quartz standing stone’, probably of the Bronze Age, c. 2300–800 BC. It ‘stands near seeps or springs in a field sloping towards the Goleu Valley’. The stone is semi-recumbent, leaning now towards the east.[[cite:" + _LC + "]]",
     "Mae Cadw yn cofnodi Llech Ciste fel gweddillion maen hir o gwarts gwyn, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Mae’n sefyll ger tarddiannau neu ffynhonnau mewn cae sy’n goleddfu tua Dyffryn Goleu. Mae’r maen hanner ar ei orwedd, ac yn gwyro bellach tua’r dwyrain.[[cite:" + _LC + "]]"),
    ("It is a massive stone. Cadw gives its height as 2.3 metres, and its base as 1 metre by 1 metre. It is sub-rectangular in section, and it rises to an irregular pointed tip.[[cite:" + _LC + "]]",
     "Maen anferth ydyw. Mae Cadw yn rhoi ei uchder fel 2.3 metr, a’i fôn fel 1 metr wrth 1 metr. Mae’n fras yn betryal ei drawstoriad, ac mae’n codi i flaen pigfain afreolaidd.[[cite:" + _LC + "]]"),
    ("Its name begins with llech, the Cymraeg (Welsh) word for a slab of stone, a flagstone or a great rock. The stone has been protected for a long time: the Ministry of Works list of 1961, which gave every monument under the protection of the Acts on 31 December 1960, already names ‘Llanegwad, Llech Ciste standing stones’.[[cite:" + _LLECH + "," + _MOW + "]]",
     "Mae ei enw’n dechrau â llech, y gair Cymraeg am slab o garreg, carreg balmant neu graig fawr. Mae’r maen wedi’i warchod ers amser maith: mae rhestr y Weinyddiaeth Gwaith yn 1961, a roddai bob heneb dan warchodaeth y Deddfau ar 31 Rhagfyr 1960, eisoes yn enwi ‘Llanegwad, meini hirion Llech Ciste’.[[cite:" + _LLECH + "," + _MOW + "]]"),
    ("Llech Ciste stands 5.6 miles north-north-west of Dryslwyn Castle and 7.3 miles west-north-west of Dinefwr, the two castles of the princes of Deheubarth on their hills above the Tywi. Long before those castles were raised, the people of the Bronze Age had set up their white stone in the hills to the north.[[cite:" + _LC + "]]",
     "Saif Llech Ciste 5.6 milltir i’r gogledd-gogledd-orllewin o Gastell Dryslwyn a 7.3 milltir i’r gorllewin-gogledd-orllewin o Ddinefwr, dau gastell tywysogion Deheubarth ar eu bryniau uwchben Tywi. Ymhell cyn codi’r cestyll hynny, roedd pobl yr Oes Efydd wedi gosod eu maen gwyn yn y bryniau i’r gogledd.[[cite:" + _LC + "]]"),

    ("## The Parish of Egwad",
     "## Plwyf Egwad"),
    ("Llanegwad is the church of Egwad. The Lives of the British Saints names him as a son of Cynddilig ab Cenydd ab Gildas, and as ‘the founder of Llanegwad and Llanfynydd, Carmarthenshire, both watered by the Cothi’. His memory is kept in the names of the parish: Eisteddfa Egwad, his seat, near which he is said to have lived as a hermit; Maenor Egwad, his manor; and Dol Egwad, his meadow. A chapel, Capel Egwad, once stood in the parish too, and the poet Lewis Glyn Cothi refers to his festival in the fifteenth century.[[cite:" + _BE + "]]",
     "Llanegwad yw eglwys Egwad. Mae’r Lives of the British Saints yn ei enwi’n fab i Gynddilig ap Cenydd ap Gildas, ac yn sylfaenydd Llanegwad a Llanfynydd yn Sir Gaerfyrddin, y ddau ar lan Cothi. Cedwir ei gof yn enwau’r plwyf: Eisteddfa Egwad, ei eisteddfa, lle dywedir iddo fyw fel meudwy gerllaw; Maenor Egwad, ei faenor; a Dôl Egwad, ei ddôl. Safai capel, Capel Egwad, yn y plwyf hefyd, ac mae’r bardd Lewys Glyn Cothi yn cyfeirio at ei ŵyl yn y bymthegfed ganrif.[[cite:" + _BE + "]]"),
    ("Lewis gave the same seat of the saint in 1834, ‘the spot still called “Eisteddva-Egwad”’, and described a parish nearly seven miles long from north to south and about four miles wide, ‘intersected by the river Cothy, which falls into the Tywi at this place’. Its lands, he wrote, were ‘fertile and in a good state of cultivation’. Llech Ciste stands in the north of that long parish, north of the village.[[cite:" + _LE + "," + _LC + "]]",
     "Rhoddodd Lewis yr un eisteddfa i’r sant yn 1834, sef y llecyn a elwid o hyd yn ‘Eisteddva-Egwad’, a disgrifiodd blwyf bron i saith milltir o hyd o’r gogledd i’r de a thua phedair milltir o led, ag afon Cothi yn ei groesi ac yn llifo i Dywi yn y fan hon. Roedd ei diroedd, meddai, yn ffrwythlon ac mewn cyflwr da o drin. Saif Llech Ciste yng ngogledd y plwyf hir hwnnw, i’r gogledd o’r pentref.[[cite:" + _LE + "," + _LC + "]]"),
    ("Lewis recorded more of the parish’s past. At Eisteddva-Egwad, he wrote, ‘there are the ruins of an ancient and very extensive mansion’. ‘Near Cothy bridge are the remains of an ancient dilapidated edifice, formerly a chapel of ease to the mother church, but now converted into a stable: there were anciently several other chapels in the parish.’ A few years before he wrote, a search for copper had found a vein in the parish, but it dipped so far below the bed of the river that it could not be worked.[[cite:" + _LE2 + "]]",
     "Cofnododd Lewis ragor o orffennol y plwyf. Yn Eisteddva-Egwad, meddai, mae adfeilion hen blasty helaeth iawn. Ger pont Cothi, meddai wedyn, mae gweddillion hen adeilad adfeiliedig, a fu gynt yn gapel anwes i’r fam eglwys ond sydd bellach wedi’i droi’n stabl, ac roedd sawl capel arall yn y plwyf gynt. Ychydig flynyddoedd cyn iddo ysgrifennu, cafodd chwilio am gopr hyd i wythïen yn y plwyf, ond roedd yn gostwng mor bell islaw gwely’r afon fel na ellid ei gweithio.[[cite:" + _LE2 + "]]"),
    ("The parish lay partly in the hundred of Cathinog and partly in that of Elvet, as Lewis recorded, and those names are older than the county. Catheiniog was one of the seven commotes of Cantref Mawr, the land of St Cathen, with Llangathen, and Cantref Mawr itself, Lloyd wrote, was ‘a stronghold of Welsh independence’. Elfed was a commote of Cantref Gwarthaf, as the list of cantrefs and commotes kept in the Red Book of Hergest records.[[cite:" + _LE + "," + _LLOYD + "," + _BRUT + "]]",
     "Roedd y plwyf yn rhannol yng nghantref (hundred) Cathinog ac yn rhannol yng nghantref Elfed, fel y cofnododd Lewis, ac mae’r enwau hynny’n hŷn na’r sir. Catheiniog oedd un o saith cwmwd y Cantref Mawr, tir Sant Cathen, gyda Llangathen, ac roedd y Cantref Mawr ei hun, meddai Lloyd, yn gadarnle annibyniaeth Gymreig. Cwmwd yn y Cantref Gwarthaf oedd Elfed, fel y cofnoda’r rhestr o gantrefi a chymydau a gedwir yn Llyfr Coch Hergest.[[cite:" + _LE + "," + _LLOYD + "," + _BRUT + "]]"),

    ("## Ffos-y-Maen at Llanpumsaint",
     "## Ffos-y-Maen yn Llanpumsaint"),
    ("Ffos-y-Maen, the pin of this page, is the tallest of the three. Cadw records it as the remains of a standing stone, probably of the Bronze Age, c. 2300–800 BC, 2.6 metres high, 1.3 metres wide and 0.8 metres deep at the base. It is roughly rectangular in cross-section, and its top is irregular and flat.[[cite:" + _FM + "]]",
     "Ffos-y-Maen, pin y dudalen hon, yw’r talaf o’r tri. Mae Cadw yn ei gofnodi fel gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, 2.6 metr o uchder, 1.3 metr o led a 0.8 metr o ddyfnder wrth y bôn. Mae’n fras yn betryal ei drawstoriad, ac mae ei ben yn afreolaidd ac yn wastad.[[cite:" + _FM + "]]"),
    ("In 1963 the stone fell, and it was set up again. That accident opened the ground at its foot, and the excavation made at the time found what lay beneath. Round the socket of the stone was an irregular cobbled area about 3 to 3.3 metres across, and half a metre to the north of the stone was a hollow that held charcoal.[[cite:" + _FM + "]]",
     "Yn 1963 syrthiodd y maen, ac fe’i codwyd eto. Agorodd y ddamwain honno’r tir wrth ei droed, a chafodd y cloddio a wnaed bryd hynny hyd i’r hyn a orweddai oddi tano. O gwmpas soced y maen roedd darn afreolaidd o gerrig crynion tua 3 i 3.3 metr ar draws, a hanner metr i’r gogledd o’r maen roedd pant a oedd yn dal golosg.[[cite:" + _FM + "]]"),
    ("The name joins ffos, a ditch, dike or trench, borrowed into Cymraeg from the Latin fossa, to maen, a stone: the ditch of the stone. Ffos-y-Maen stands 5.2 miles north of Carmarthen and 4.3 miles north-north-west of Abergwili, where the Gwili meets the Tywi.[[cite:" + _FFOS + "," + _MAEN + "," + _FM + "," + _LCM + "]]",
     "Mae’r enw’n cyfuno ffos, sef sianel neu glawdd neu ffos a gloddiwyd, a fenthyciwyd i’r Gymraeg o’r Lladin fossa, â maen: ffos y maen. Saif Ffos-y-Maen 5.2 milltir i’r gogledd o Gaerfyrddin a 4.3 milltir i’r gogledd-gogledd-orllewin o Abergwili, lle mae Gwili’n cwrdd â Thywi.[[cite:" + _FFOS + "," + _MAEN + "," + _FM + "," + _LCM + "]]"),

    ("## The Church of the Five Saints",
     "## Eglwys y Pum Sant"),
    ("Llanpumsaint is the church of the five saints, as Lewis wrote, ‘the name of which signifies the church of the five saints’. In his day it was a parish of 548 people in the hundred of Elvet, 7 miles north of Carmarthen, crossed on the east by the turnpike road from Carmarthen to Lampeter, and ‘intersected by the small river Guilly, which has its source in the neighbourhood, and falls into the river Towy at Aberguilly’. It had once been a chapelry of Abergwili, and was separated from it by act of parliament.[[cite:" + _LP + "]]",
     "Llanpumsaint yw eglwys y pum sant, fel yr ysgrifennodd Lewis, gan ddweud bod yr enw’n golygu eglwys y pum sant. Yn ei ddydd ef roedd yn blwyf o 548 o bobl yng nghantref Elfed, 7 milltir i’r gogledd o Gaerfyrddin, â’r tyrpeg o Gaerfyrddin i Lanbedr Pont Steffan yn ei groesi ar y dwyrain, ac afon fach Gwili, sy’n tarddu yn y gymdogaeth ac yn llifo i Dywi yn Abergwili, yn rhedeg drwyddo. Capeliaeth yn Abergwili fuasai unwaith, ac fe’i gwahanwyd oddi wrthi drwy ddeddf seneddol.[[cite:" + _LP + "]]"),
    ("The five saints are named in the Demetian Calendar, whose earliest known copy is in a manuscript of the sixteenth century. ‘These five were brothers, who were born the same time, at one birth, of one woman’, it says; their father was Cynyr Farfwyn of the parish of Cynwyl Gaio, and their names were Gwyn, Gwyno, Gwynoro, Celynin and Ceitho. Their festival there is on All Saints’ Day, while another manuscript, of 1643–4, gives ‘Gwyl Pymsaint’ on 7 January, the festival day that Browne Willis gave for Llanpumsaint. The Book of Llandaff calls them ‘Pimp Seint Kair Kaiau’.[[cite:" + _B5 + "]]",
     "Enwir y pum sant yng Nghalendr Dyfed, y mae’r copi hynaf hysbys ohono mewn llawysgrif o’r unfed ganrif ar bymtheg. Pum brawd oeddent, meddai, a aned yr un pryd, ar un enedigaeth, o’r un wraig; eu tad oedd Cynyr Farfwyn o blwyf Cynwyl Gaeo, a’u henwau oedd Gwyn, Gwyno, Gwynoro, Celynin a Cheitho. Yno mae eu gŵyl ar Ŵyl yr Holl Saint, ond mae llawysgrif arall, o 1643–4, yn rhoi ‘Gwyl Pymsaint’ ar 7 Ionawr, y dydd gŵyl a roddodd Browne Willis i Lanpumsaint. Mae Llyfr Llandaf yn eu galw’n ‘Pimp Seint Kair Kaiau’.[[cite:" + _B5 + "]]"),
    ("Their churches lie across the old kingdom. To the Five Saints is dedicated the church of Llanpumsaint, and once a chapel called Pumpsaint in the parish of Cynwyl Gaeo, far up the Cothi; to Ceitho alone is dedicated Llangeitho in Ceredigion. Ffos-y-Maen was already ancient in the parish of the Gwili when the five brothers’ church was founded there.[[cite:" + _B5 + "," + _FM + "]]",
     "Mae eu heglwysi ar draws yr hen deyrnas. I’r Pum Sant y cysegrwyd eglwys Llanpumsaint, a gynt gapel o’r enw Pumpsaint ym mhlwyf Cynwyl Gaeo, ymhell i fyny Cothi; i Geitho ei hun y cysegrwyd Llangeitho yng Ngheredigion. Roedd Ffos-y-Maen eisoes yn hen ym mhlwyf Gwili pan sefydlwyd eglwys y pum brawd yno.[[cite:" + _B5 + "," + _FM + "]]"),
    ("The same parish keeps other monuments of the deep past. The Ministry of Works list of 1961 names round barrows under Llanpumsaint among the prehistoric monuments of the county, and a castle mound in the parish among its castles.[[cite:" + _MOW + "]]",
     "Mae’r un plwyf yn cadw henebion eraill o’r gorffennol pell. Mae rhestr y Weinyddiaeth Gwaith yn 1961 yn enwi crugiau crynion o dan Lanpumsaint ymysg henebion cynhanesyddol y sir, a thomen castell yn y plwyf ymysg ei chestyll.[[cite:" + _MOW + "]]"),

    ("## Maen Gwyn Hir at Llanwinio",
     "## Maen Gwyn Hir yn Llanwinio"),
    ("Maen Gwyn Hir has the strangest story of the three. Cadw records it as the remains of ‘a white quartz standing stone’, probably of the Bronze Age, c. 2300–800 BC, which ‘now stands in the garden of a house of the same name’. Around 1866 the stone was overturned to ease ploughing, and in time it became buried in the field.[[cite:" + _MG + "]]",
     "Maen Gwyn Hir sydd â’r hanes rhyfeddaf o’r tri. Mae Cadw yn ei gofnodi fel gweddillion maen hir o gwarts gwyn, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, sydd bellach yn sefyll yng ngardd tŷ o’r un enw. Tua 1866 dymchwelwyd y maen i hwyluso aredig, a chyda’r amser fe’i claddwyd yn y cae.[[cite:" + _MG + "]]"),
    ("The stone was found again in 1987. An excavation in 1991 located what was probably its original socket, and the stone was set up once more in that same position. It now stands 1.4 metres above the ground, 0.8 metres wide and 0.3 metres deep at the base, with a bluntly pointed top.[[cite:" + _MG + "]]",
     "Darganfuwyd y maen eto yn 1987. Daeth cloddio yn 1991 o hyd i’w soced wreiddiol yn ôl pob tebyg, a chodwyd y maen unwaith eto yn yr un safle hwnnw. Mae bellach yn sefyll 1.4 metr uwchben y ddaear, 0.8 metr o led a 0.3 metr o ddyfnder wrth y bôn, a’i flaen yn bŵl ac yn bigfain.[[cite:" + _MG + "]]"),
    ("The name of the stone outlived the stone itself. The Ministry of Works list of 1961 already names ‘Llanwinio, Maen Gwyn Hir’ among the protected monuments of Carmarthenshire, twenty-six years before the stone was found again in 1987. The house kept the name too, and in its garden the stone now stands once more.[[cite:" + _MOW + "," + _MG + "]]",
     "Goroesodd enw’r maen y maen ei hun. Mae rhestr y Weinyddiaeth Gwaith yn 1961 eisoes yn enwi ‘Llanwinio, Maen Gwyn Hir’ ymysg henebion gwarchodedig Sir Gaerfyrddin, chwe blynedd ar hugain cyn i’r maen gael ei ddarganfod eto yn 1987. Cadwodd y tŷ yr enw hefyd, ac yn ei ardd mae’r maen yn sefyll unwaith eto.[[cite:" + _MOW + "," + _MG + "]]"),
    ("The name tells exactly what the stone is: maen, a stone, gwyn, white, and hir, long or tall, the white long stone. White quartz is what Cadw records, and white quartz is what the name remembers. Maen Gwyn Hir stands 8.8 miles north-north-east of Whitland and 9.0 miles north-north-west of St Clears.[[cite:" + _MAEN + "," + _GWYN + "," + _HIR + "," + _MG + "]]",
     "Mae’r enw’n dweud yn union beth yw’r maen: maen, carreg, gwyn, o liw eira neu laeth, a hir, o hyd neu o uchder mawr, y maen gwyn hir. Cwarts gwyn yw’r hyn a gofnoda Cadw, a chwarts gwyn yw’r hyn y mae’r enw’n ei gofio. Saif Maen Gwyn Hir 8.8 milltir i’r gogledd-gogledd-ddwyrain o Hendy-gwyn a 9.0 milltir i’r gogledd-gogledd-orllewin o Sanclêr.[[cite:" + _MAEN + "," + _GWYN + "," + _HIR + "," + _MG + "]]"),

    ("## The Parish of Gwynio",
     "## Plwyf Gwynio"),
    ("Lewis described Llanwinio in 1834 as a parish of 1,024 people, 13 miles west-north-west of Carmarthen, ‘situated near the western extremity of the county, on the border of Pembrokeshire’. ‘The soil is fertile’, he wrote, ‘and the inhabitants are chiefly employed in agriculture and in the feeding of numerous flocks of sheep’, and a fair for sheep was held there every year on 12 November. The church ‘stands near the right bank of the Avon Gynin river’.[[cite:" + _LW + "]]",
     "Disgrifiodd Lewis Lanwinio yn 1834 fel plwyf o 1,024 o bobl, 13 milltir i’r gorllewin-gogledd-orllewin o Gaerfyrddin, ger pen gorllewinol y sir, ar ffin Sir Benfro. Mae’r pridd yn ffrwythlon, meddai, ac mae’r trigolion yn gweithio’n bennaf ar y tir ac yn magu diadellau niferus o ddefaid, a chynhelid ffair ddefaid yno bob blwyddyn ar 12 Tachwedd. Saif yr eglwys ger glan dde afon Cynin.[[cite:" + _LW + "]]"),
    ("Lewis gave the church to ‘St. Gwyno’; the Lives of the British Saints names its saint Gwynio, a martyr. A note in Cymraeg in Cardiff MS 5, written in 1527, tells his death: ‘Gwnio of Llanwnio was killed by the Irish (y Gwythel) whilst going to Cil Sant (the Saint’s Retreat), and Ffynnon Gwnio sprang up where his head fell.’ Cil Sant lies about a mile and a half south of the church, and between them is a well called Ffynnon Felan. The poet Lewis Glyn Cothi named him ‘Gwynio Wyn’, blessed Gwynio.[[cite:" + _LW + "," + _BG + "]]",
     "Rhoddodd Lewis yr eglwys i ‘Sant Gwyno’; mae’r Lives of the British Saints yn enwi ei sant yn Gwynio, merthyr. Mae nodyn Cymraeg yn llawysgrif Caerdydd 5, a ysgrifennwyd yn 1527, yn adrodd ei farwolaeth: lladdwyd Gwnio o Lanwnio gan y Gwyddyl wrth fynd i Gil Sant, a tharddodd Ffynnon Gwnio lle syrthiodd ei ben. Mae Cil Sant tua milltir a hanner i’r de o’r eglwys, a rhyngddynt mae ffynnon o’r enw Ffynnon Felan. Galwodd y bardd Lewys Glyn Cothi ef yn ‘Gwynio Wyn’, Gwynio fendigaid.[[cite:" + _LW + "," + _BG + "]]"),
    ("Llanwinio lay in the hundred of Derllys, and Derllys, like Elfed, was one of the commotes of Cantref Gwarthaf in the list kept in the Red Book of Hergest. The parish has a castle of its own as well: the 1961 list names ‘Llanwinio, Castell-mawr mound and bailey castle’.[[cite:" + _LW + "," + _BRUT + "," + _MOW + "]]",
     "Roedd Llanwinio yng nghantref (hundred) Derllys, ac roedd Derllys, fel Elfed, yn un o gymydau’r Cantref Gwarthaf yn y rhestr a gedwir yn Llyfr Coch Hergest. Mae gan y plwyf ei gastell ei hun hefyd: mae rhestr 1961 yn enwi castell mwnt a beili Castell-mawr yn Llanwinio.[[cite:" + _LW + "," + _BRUT + "," + _MOW + "]]"),

    ("## The Llanwinio Stone",
     "## Maen Llanwinio"),
    ("Llanwinio has a second famous stone, much younger than Maen Gwyn Hir. In 1846, on the authority of seven named witnesses, a stone ‘was discovered … at Llanwinio Carn, when making foundations for a new church’. J. O. Westwood described it as ‘about 4 feet high and 15 inches wide’, bearing on its face ‘an incised cross within an oval and an inscription’, with ogham letters along both its sides. Its Latin line includes the word FILI, ‘son of’.[[cite:" + _GF + "," + _WW + "]]",
     "Mae gan Lanwinio ail faen enwog, llawer iau na Maen Gwyn Hir. Yn 1846, ar awdurdod saith tyst a enwir, darganfuwyd maen yng Ngharn Llanwinio wrth osod sylfeini eglwys newydd. Disgrifiodd J. O. Westwood ef fel maen tua 4 troedfedd o uchder a 15 modfedd o led, â chroes wedi’i naddu o fewn hirgylch ac arysgrif ar ei wyneb, ac ogam ar hyd ei ddwy ochr. Mae ei linell Ladin yn cynnwys y gair FILI, ‘mab’.[[cite:" + _GF + "," + _WW + "]]"),
    ("The stone was taken away from the parish. It ‘had been secured by the late Mr. Ab. Adam, and removed to Middleton Hall’ near Llandeilo, and there G. Grant Francis, President of the Royal Institution of South Wales, found it in 1876 ‘stowed away against the wall of some outlying sheds’. ‘With the assistance of some labourers it was soon brought out to the light of day’, and rubbings of it were shown at the Cambrian Archaeological Association’s meeting at Abergavenny in August 1876.[[cite:" + _GF + "," + _WW + "]]",
     "Aethpwyd â’r maen o’r plwyf. Roedd y diweddar Mr Ab. Adam wedi’i ddiogelu a’i symud i Neuadd Middleton ger Llandeilo, ac yno, yn 1876, cafodd G. Grant Francis, Llywydd Sefydliad Brenhinol De Cymru, ef wedi’i adael yn erbyn mur rhai siediau allan. Gyda help rhai gweithwyr fe’i dygwyd yn fuan i olau dydd, a dangoswyd rhwbiadau ohono yng nghyfarfod Cymdeithas Hynafiaethau Cambria yn y Fenni ym mis Awst 1876.[[cite:" + _GF + "," + _WW + "]]"),
    ("The churchyard where it was found is old ground too. Hadrian Allcroft, quoting the Royal Commission’s Inventory of Carmarthenshire, recorded that the churchyard of Llanwinio ‘is a rough pentagon’, with an old cottage nearby named Dan y Gaer, ‘below the camp’, and wrote that ‘an early bilingual ogam-stone was found here, with the symbol of the wheeled cross’. So the parish of Maen Gwyn Hir holds two great stones of two ages: the white stone of the Bronze Age in its field, and the carved stone of Gwynio’s church.[[cite:" + _AC + "," + _MG + "]]",
     "Mae’r fynwent lle cafwyd y maen yn dir hen hefyd. Cofnododd Hadrian Allcroft, gan ddyfynnu Rhestr Sir Gaerfyrddin y Comisiwn Brenhinol, fod mynwent Llanwinio yn bumochrog arw, gyda hen fwthyn gerllaw o’r enw Dan y Gaer, a bod maen ogam dwyieithog cynnar wedi’i gael yno, ag arwydd y groes olwynog. Felly mae plwyf Maen Gwyn Hir yn dal dau faen mawr o ddwy oes: maen gwyn yr Oes Efydd yn ei gae, a maen naddedig eglwys Gwynio.[[cite:" + _AC + "," + _MG + "]]"),

    ("## Three Stones of the Bronze Age",
     "## Tri Maen o’r Oes Efydd"),
    ("Cadw dates all three stones probably to the Bronze Age, c. 2300–800 BC. They differ in size and in stone. Ffos-y-Maen is the tallest at 2.6 metres; Llech Ciste measures 2.3 metres as it leans; Maen Gwyn Hir stands 1.4 metres above the ground. Two of them, Llech Ciste and Maen Gwyn Hir, are of white quartz, like the white block of Bryn Eithinog beside its ring cairn in the hills of Ceredigion.[[cite:" + _ALL + "," + _BRE + "]]",
     "Mae Cadw yn dyddio’r tri maen i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Maent yn wahanol o ran maint ac o ran carreg. Ffos-y-Maen yw’r talaf, 2.6 metr; mae Llech Ciste yn 2.3 metr fel y mae’n gwyro; saif Maen Gwyn Hir 1.4 metr uwchben y ddaear. Mae dau ohonynt, Llech Ciste a Maen Gwyn Hir, o gwarts gwyn, fel bloc gwyn Bryn Eithinog wrth ymyl ei garnedd gylch ym mryniau Ceredigion.[[cite:" + _ALL + "," + _BRE + "]]"),
    ("Two of them have been dug, and both digs came after an upheaval. When Ffos-y-Maen fell in 1963, the dig found the cobbled area round its socket and the hollow of charcoal. When Maen Gwyn Hir was found again in 1987, the dig of 1991 found its probable original socket, and the stone was put back in it.[[cite:" + _FM + "," + _MG + "]]",
     "Mae dau ohonynt wedi’u cloddio, a daeth y ddau gloddio ar ôl cynnwrf. Pan syrthiodd Ffos-y-Maen yn 1963, cafodd y cloddio hyd i’r darn o gerrig crynion o gwmpas ei soced a’r pant o olosg. Pan ddarganfuwyd Maen Gwyn Hir eto yn 1987, cafodd cloddio 1991 hyd i’w soced wreiddiol debygol, a rhoddwyd y maen yn ôl ynddi.[[cite:" + _FM + "," + _MG + "]]"),

    ("## Three Stones Across Carmarthenshire",
     "## Tri Maen ar Draws Sir Gaerfyrddin"),
    ("From Llech Ciste among its springs in Llanegwad to Maen Gwyn Hir in its garden in Llanwinio, the three stones of this page cross 17.1 miles of Carmarthenshire, from the country of the Cothi, by the Gwili, to the Cynin near the Pembrokeshire border. Llech Ciste still leans, white and massive, on its hillside; Ffos-y-Maen stands again among its cobbles in the parish where the Gwili rises; and Maen Gwyn Hir, thrown down and buried for more than a century, has risen in its own socket once more.[[cite:" + _ALL + "," + _LCM + "]]",
     "O Lech Ciste ymysg ei ffynhonnau yn Llanegwad i Faen Gwyn Hir yn ei ardd yn Llanwinio, mae tri maen y dudalen hon yn croesi 17.1 milltir o Sir Gaerfyrddin, o wlad Cothi, heibio i Wili, at Gynin ger ffin Sir Benfro. Mae Llech Ciste yn dal i wyro, yn wyn ac yn anferth, ar ei lechwedd; saif Ffos-y-Maen eto ymysg ei gerrig crynion yn y plwyf lle mae Gwili’n tarddu; ac mae Maen Gwyn Hir, a fwriwyd i lawr ac a gladdwyd am fwy na chanrif, wedi codi yn ei soced ei hun unwaith eto.[[cite:" + _ALL + "," + _LCM + "]]"),
    ("Round them the parishes have kept the names of every age since: Egwad’s seat, manor and meadow on the Cothi; the church of the five brothers born at one birth; Gwynio’s church on the Cynin, his holy well and the retreat he never reached, and the carved stone found in his churchyard. The three stones were raised long before any of these, and they still stand among the names and stories of the Cymry who have farmed this country ever since.[[cite:" + _BE + "," + _B5 + "," + _BG + "," + _GF + "," + _ALL + "]]",
     "O’u cwmpas mae’r plwyfi wedi cadw enwau pob oes wedyn: eisteddfa, maenor a dôl Egwad ar Gothi; eglwys y pum brawd a aned ar un enedigaeth; eglwys Gwynio ar Gynin, ei ffynnon sanctaidd a’r encil na chyrhaeddodd erioed, a’r maen naddedig a gafwyd yn ei fynwent. Codwyd y tri maen ymhell cyn yr un o’r rhain, ac maent yn dal i sefyll ymysg enwau a hanesion y Cymry sydd wedi ffermio’r wlad hon byth oddi ar hynny.[[cite:" + _BE + "," + _B5 + "," + _BG + "," + _GF + "," + _ALL + "]]"),

    ("-> town-carmarthen.html | The Town of Carmarthen",
     "-> town-carmarthen.html | Tref Caerfyrddin"),
    ("-> place-inscribed-stones-of-cenarth-llanfihangel-ar-arth-and-llanpumsaint.html | Inscribed Stones of Cenarth, Llanfihangel-ar-Arth, Llanpumsaint",
     "-> place-inscribed-stones-of-cenarth-llanfihangel-ar-arth-and-llanpumsaint.html | Cerrig Arysgrifenedig Cenarth, Llanfihangel-ar-Arth, Llanpumsaint"),
    ("-> town-llandeilo.html | The Town of Llandeilo",
     "-> town-llandeilo.html | Tref Llandeilo"),
    ("-> town-llanarthne.html | Llanarthne and Middleton Hall",
     "-> town-llanarthne.html | Llanarthne a Neuadd Middleton"),
    ("-> person-egwad.html | Saint Egwad",
     "-> person-egwad.html | Sant Egwad"),
    ("-> person-gwyn-sant.html | Saint Gwyn of the Five Saints",
     "-> person-gwyn-sant.html | Sant Gwyn, un o’r Pum Sant"),
    ("-> person-gwynio.html | Saint Gwynio of Llanwinio",
     "-> person-gwynio.html | Gwynio Sant, Llanwinio"),
    ("-> place-cantref-mawr.html | The Cantref Mawr",
     "-> place-cantref-mawr.html | Y Cantref Mawr"),
    ("-> place-cantref-gwarthaf.html | The Cantref of Gwarthaf and Efelffre",
     "-> place-cantref-gwarthaf.html | Cantref Gwarthaf ac Efelffre"),
    ("-> place-dryslwyn.html | Dryslwyn Castle",
     "-> place-dryslwyn.html | Castell Dryslwyn"),
    ("-> place-dinefwr.html | Castell Dinefwr, the royal seat of Deheubarth",
     "-> place-dinefwr.html | Castell Dinefwr, sedd frenhinol Deheubarth"),
    ("-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwyr, Castell Garw and Ffynnon Newydd",
     "-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwŷr, Castell Garw a Ffynnon Newydd"),
    ("-> place-stones-of-cynwyl-elfed-and-llangeler.html | The Cromlechs and Standing Stones of Cynwyl Elfed and Llangeler",
     "-> place-stones-of-cynwyl-elfed-and-llangeler.html | Cromlechi a Meini Hirion Cynwyl Elfed a Llangeler"),
    ("-> place-stones-of-efailwen-and-the-taf.html | The Cromlechs and Standing Stones of Efailwen and the Taf",
     "-> place-stones-of-efailwen-and-the-taf.html | Cromlechi a Meini Hirion Efail-wen a’r Taf"),
    ("-> place-standing-stones-of-st-clears-laugharne-and-llangynog.html | The Standing Stones of St Clears, Laugharne and Llangynog",
     "-> place-standing-stones-of-st-clears-laugharne-and-llangynog.html | Meini Hirion Sanclêr, Talacharn a Llangynog"),
    ("-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | The Standing Stones of Tregaron and the Ceredigion Uplands",
     "-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | Meini Hirion Tregaron a Bryniau Ceredigion"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-llanegwad-llanpumsaint-and-llanwinio", "The Standing Stones of Llanegwad, Llanpumsaint and Llanwinio", "Meini Hirion Llanegwad, Llanpumsaint a Llanwinio", "ancient", 51.93056, -4.30739,
     "Bronze Age", "stone", "",
     "Three Bronze Age standing stones across Carmarthenshire: the leaning white quartz pillar of Llech Ciste in Llanegwad, Ffos-y-Maen in Llanpumsaint, and Maen Gwyn Hir in Llanwinio, buried for over a century and set up again in 1991.",
     "Tri maen hir o’r Oes Efydd ar draws Sir Gaerfyrddin: colofn gwarts gwyn Llech Ciste yn Llanegwad sy’n gwyro, Ffos-y-Maen yn Llanpumsaint, a Maen Gwyn Hir yn Llanwinio, a fu’n gladdedig am dros ganrif ac a godwyd eto yn 1991."),
]

PHOTOS = {
 'standing-stones-of-llanegwad-llanpumsaint-and-llanwinio': ('Nant Goleu, Horeb - geograph.org.uk - 6310995.jpg', 'The Nant Goleu at Horeb, the brook of the valley below the Llech Ciste stone', 'Nant Goleu yn Horeb, nant y dyffryn islaw maen Llech Ciste', 'Humphrey Bolton, CC BY-SA 2.0'),
}
